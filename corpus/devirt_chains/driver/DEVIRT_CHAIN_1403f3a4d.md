# Devirtualized pseudocode — chain driver_1403f3a4d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f3a4d` |
| seed | `0xbbffcf31845902eb` |
| insns_emulated | `4000` |
| expected_insns | `2189` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ce89c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2047 |
| raw mem_writes | 5568 |
| stmts after lifting | 4261 |
| constant-only writes before fold | 2529 |
| constant-only writes after fold  | 2529 |
| byte-stores coalesced | 215 |
| stmts killed by DCE | 1821 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ce89e
```

## CSE common sub-expressions

```
    t1 = (v4121 ^ v4119)
    t2 = (v4123 * v4119)
    t3 = (v4134 >> 0x3c)
    t4 = (v4143 >> 0x20)
    t5 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
    t6 = (v4152 ^ v4130)
    t7 = (v4168 ^ v4166)
    t8 = (v4170 * v4166)
    t9 = (v4181 >> 0x3c)
   t10 = (v4190 >> 0x20)
   t11 = (v4192 >> (zext<64>(extract<7:0>(v4183)) & 0x3f))
   t12 = (v4159 * v4119)
   t13 = (v4199 ^ v4177)
   t14 = (v4210 * v4166)
   t15 = (v4217 ^ v4206)
   t16 = (v4230 ^ v4228)
   t17 = (v4232 * v4228)
   t18 = (v4243 >> 0x3c)
   t19 = (v4252 >> 0x20)
   t20 = (v4254 >> (zext<64>(extract<7:0>(v4245)) & 0x3f))
   t21 = (v4268 ^ v4221)
   t22 = (v4261 ^ v4239)
   t23 = (v4277 * v4228)
   t24 = (v4284 ^ v4206)
   t25 = (v4295 ^ v4288)
   t26 = (v4297 | v4270)
   t27 = (v4117 ^ v4311)
   t28 = (v4313 * v4311)
   t29 = (v4324 >> 0x3c)
   t30 = (v4333 >> 0x20)
   t31 = (v4335 >> (zext<64>(extract<7:0>(v4326)) & 0x3f))
   t32 = (v4342 ^ v4320)
   t33 = (v4349 * v4311)
   t34 = (v4356 ^ v4206)
   t35 = (v4367 ^ v4360)
   t36 = (v4369 | v4304)
   t37 = concat(0x0, ((v4428 == 0) ? 0x1 : 0x0))
   t38 = (v4452 * v4439)
   t39 = (v4458 >> 0x34)
   t40 = (v4467 >> 0x20)
   t41 = zext<?>(v4489)
   t42 = zext<?>(v4496)
   t43 = concat(extract<63:16>(v4460), (extract<15:0>(v4460) + zext<?>(v4506)))
   t44 = zext<?>(v4520)
   t45 = zext<?>(v4528)
   t46 = zext<?>(v4536)
   t47 = (v4454 >> 0x3f)
   t48 = zext<?>(v4551)
   t49 = concat(extract<63:8>(v4552), (extract<7:0>(v4544) ^ extract<7:0>(v4536)))
   t50 = concat(extract<63:8>(v4552), ((extract<7:0>(v4544) ^ extract<7:0>(v4536)) & extract<7:0>(v4544)))
   t51 = concat(extract<63:8>(v4552), (((extract<7:0>(v4544) ^ extract<7:0>(v4536)) & extract<7:0>(v4544)) ^ extract<7:0>(v4536)))
   t52 = (v4581 ^ v4577)
   t53 = (v4583 * v4577)
   t54 = (v4594 >> 0x3c)
   t55 = (v4603 >> 0x20)
   t56 = (v4605 >> (zext<64>(extract<7:0>(v4596)) & 0x3f))
   t57 = (v4612 ^ v4590)
   t58 = (v4628 ^ v4626)
   t59 = (v4630 * v4626)
   t60 = (v4641 >> 0x3c)
   t61 = (v4650 >> 0x20)
   t62 = (v4652 >> (zext<64>(extract<7:0>(v4643)) & 0x3f))
   t63 = (v4619 * v4577)
   t64 = (v4659 ^ v4637)
   t65 = (v4670 * v4626)
   t66 = (v4666 ^ v4677)
   t67 = (v4690 ^ v4688)
   t68 = (v4703 * v4688)
   t69 = (v4714 >> 0x3c)
   t70 = (v4723 >> 0x20)
   t71 = (v4725 >> (zext<64>(extract<7:0>(v4716)) & 0x3f))
   t72 = (v4739 ^ v4681)
   t73 = (v4732 ^ v4710)
   t74 = (v4748 * v4688)
   t75 = (v4755 ^ v4677)
   t76 = (v4766 ^ v4759)
   t77 = (v4768 | v4741)
   t78 = (v4579 ^ v4782)
   t79 = (v4784 * v4782)
   t80 = (v4795 >> 0x3c)
   t81 = (v4804 >> 0x20)
   t82 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t83 = (v4813 ^ v4791)
   t84 = (v4820 * v4782)
   t85 = (v4827 ^ v4677)
   t86 = (v4838 ^ v4831)
   t87 = (v4840 | v4775)
   t88 = concat(extract<63:8>(v4552), ~((((extract<7:0>(v4544) ^ extract<7:0>(v4536)) & extract<7:0>(v4544)) ^ extract<7:0>(v4536))))
   t89 = concat(extract<63:8>(v4775), ((v4852 == 0) ? 0x1 : 0x0))
   t90 = concat(extract<63:8>(v4775), (((v4852 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4544) ^ extract<7:0>(v4536)) & extract<7:0>(v4544)) ^ extract<7:0>(v4536)))))
   t91 = zext<?>(v4865)
   t92 = concat(extract<63:8>(v4866), (extract<7:0>(v4544) ^ (((v4852 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4544) ^ extract<7:0>(v4536)) & extract<7:0>(v4544)) ^ extract<7:0>(v4536))))))
   t93 = concat(extract<63:8>(v4866), ((extract<7:0>(v4544) ^ (((v4852 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4544) ^ extract<7:0>(v4536)) & extract<7:0>(v4544)) ^ extract<7:0>(v4536))))) & extract<7:0>(v4544)))
   t94 = concat(extract<63:8>(v4866), (((extract<7:0>(v4544) ^ (((v4852 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4544) ^ extract<7:0>(v4536)) & extract<7:0>(v4544)) ^ extract<7:0>(v4536))))) & extract<7:0>(v4544)) ^ (((v4852 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4544) ^ extract<7:0>(v4536)) & extract<7:0>(v4544)) ^ extract<7:0>(v4536))))))
   t95 = zext<?>(v4890)
   t96 = (v6973 - v6966)
   t97 = zext<?>(v6987)
   t98 = (v6988 + v6977)
   t99 = zext<?>(v6992)
  t100 = (v6990 - v6993)
  t101 = (v6975 & v7010)
  t102 = (v6985 & v7010)
  t103 = (v7000 & v7010)
  t104 = (v7049 >> 0x23)
  t105 = zext<?>(v7058)
  t106 = concat(0x0, (((~(v7077) & ~(v7081)) == 1) ? 0x1 : 0x0))
  t107 = concat(0x0, (((~(v7094) & ~(v7098)) == 1) ? 0x1 : 0x0))
  t108 = (v7002 & v7010)
  t109 = zext<?>(v7117)
  t110 = zext<?>(v7126)
  t111 = zext<?>(v7143)
  t112 = zext<?>(v7152)
  t113 = (v7153 << 0x23)
  t114 = (v7102 - v7168)
  t115 = (v7170 + v7161)
  t116 = (v7186 + 0x1)
  t117 = zext<?>(v7195)
  t118 = zext<?>(v7198)
  t119 = zext<?>(v7206)
  t120 = (v7214 << 0x22)
  t121 = zext<?>(v7223)
  t122 = zext<?>(v7226)
  t123 = (v7227 << 0x20)
  t124 = (v7234 | v7216)
  t125 = zext<?>(v7248)
  t126 = zext<?>(v7256)
  t127 = zext<?>(v7264)
  t128 = zext<?>(v7278)
  t129 = (v7241 | v7279)
  t130 = zext<?>(v7288)
  t131 = (v7281 & v7010)
  t132 = zext<?>(v7311)
  t133 = (v7312 << 0x23)
  t134 = (v7296 - v7168)
  t135 = (v7337 + v7320)
  t136 = (v7415 * v7417)
  t137 = (v7443 * v7439)
  t138 = (v7445 + v7419)
  t139 = (v7439 * v7413)
  t140 = (v7461 * v7417)
  t141 = (v7463 + v7457)
  t142 = (v7475 * v7417)
  t143 = (v7477 + v7457)
  t144 = (v7852 - v7850)
  t145 = (v7870 - v7850)
  t146 = (v7893 + v7885)
  t147 = (v7943 * v5078)
  t148 = (v7951 >> 0x11)
  t149 = (v7960 & v7953)
  t150 = -(v7971)
  t151 = zext<?>(v8006)
  t152 = (v7962 | v8007)
  t153 = (v7949 >> 0x33)
  t154 = concat(0x0, (((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v8047)
  t156 = (v8056 << 0x22)
  t157 = (v8058 | v8014)
  t158 = (v8072 & v8065)
  t159 = (v8065 + v7945)
  t160 = (v7945 + v8065)
  t161 = (v8083 + 0x10)
  t162 = (v7945 >> 0x23)
  t163 = zext<?>(v8100)
  t164 = zext<?>(v8108)
  t165 = (v8081 & v8117)
  t166 = concat(0x0, (((~(v8135) & ~(v8139)) == 1) ? 0x1 : 0x0))
  t167 = (v8085 & v8117)
  t168 = zext<?>(v8256)
  t169 = (v8257 << 0x23)
  t170 = (v8241 - v7996)
  t171 = (v8283 + v8276)
  t172 = (v8376 + v8368)
  t173 = (v8368 + v4454)
  t174 = (v8408 - v8404)
  t175 = (v8404 + v8356)
  t176 = (v8436 + v8428)
  t177 = (v9261 * v9259)
  t178 = (v9276 + v2050)
  t179 = (v10044 * v9263)
  t180 = (v10057 ^ v10055)
  t181 = (v10061 * v10055)
  t182 = (v10072 >> 0x3c)
  t183 = (v10081 >> 0x20)
  t184 = (v10083 >> (zext<64>(extract<7:0>(v10074)) & 0x3f))
  t185 = (v10090 ^ v10068)
  t186 = (v10108 ^ v10104)
  t187 = (v10110 * v10104)
  t188 = (v10121 >> 0x3c)
  t189 = (v10130 >> 0x20)
  t190 = (v10132 >> (zext<64>(extract<7:0>(v10123)) & 0x3f))
  t191 = (v10097 * v10055)
  t192 = (v10139 ^ v10117)
  t193 = (v10150 * v10104)
  t194 = (v10146 ^ v10157)
  t195 = (v10170 ^ v10168)
  t196 = (v10183 * v10168)
  t197 = (v10194 >> 0x3c)
  t198 = (v10203 >> 0x20)
  t199 = (v10205 >> (zext<64>(extract<7:0>(v10196)) & 0x3f))
  t200 = (v10219 ^ v10161)
  t201 = (v10212 ^ v10190)
  t202 = (v10239 * v10168)
  t203 = (v10246 ^ v10157)
  t204 = (v10257 ^ v10250)
  t205 = (v10106 ^ v10279)
  t206 = (v10281 * v10279)
  t207 = (v10292 >> 0x3c)
  t208 = (v10301 >> 0x20)
  t209 = (v10303 >> (zext<64>(extract<7:0>(v10294)) & 0x3f))
  t210 = (v10310 ^ v10288)
  t211 = (v10317 * v10279)
  t212 = (v10324 ^ v10157)
  t213 = (v10335 ^ v10328)
  t214 = (v10471 | v10221)
  t215 = (v10473 | v10344)
  t216 = concat(0x0, ((v10485 == 1) ? 0x1 : 0x0))
  t217 = (v11273 ^ v11271)
  t218 = (v11275 * v11271)
  t219 = (v11286 >> 0x3c)
  t220 = (v11295 >> 0x20)
  t221 = (v11297 >> (zext<64>(extract<7:0>(v11288)) & 0x3f))
  t222 = (v11304 ^ v11282)
  t223 = (v11311 * v11271)
  t224 = (v11318 ^ v10157)
  t225 = (v11376 + v11368)
  t226 = (v12397 * v9471)
  t227 = (v12404 - v12419)
  t228 = (v12443 - v12435)
  t229 = (v12461 - v12435)
  t230 = (v12640 + v10106)
  t231 = (v12687 * v12689)
  t232 = (v12695 * v12689)
  t233 = (v12691 + v12701)
  t234 = (v12697 + v12701)
  t235 = (v12822 * v12818)
  t236 = (v12866 - v12856)
  t237 = (v12983 * v12864)
  t238 = (v13019 - v13017)
  t239 = concat(extract<63:8>(v13017), 0x1)
  t240 = (v13135 - v13117)
  t241 = (v13256 | v10259)
  t242 = (v13258 | v10221)
  t243 = concat(extract<63:8>(v13363), ((v13270 == 0) ? 0x1 : 0x0))
  t244 = concat(extract<63:8>(v13363), (((v13270 == 0) ? 0x1 : 0x0) | 0x1))
  t245 = concat(0x0, (0x3 & (((v13270 == 0) ? 0x1 : 0x0) | 0x1)))
  t246 = zext<?>(v13428)
  t247 = (v13431 * v13438)
  t248 = (v13446 * v13440)
  t249 = (v13448 + v12404)
  t250 = (v13438 * v13444)
  t251 = (v13460 + v10832)
  t252 = (v13440 * v13472)
  t253 = (v13474 + v13464)
  t254 = (v13531 * v13511)
  t255 = (v13557 - v13511)
  t256 = (v13627 & v13614)
  t257 = (v13117 >> 0x24)
  t258 = zext<?>(v13669)
  t259 = (v13670 << 0x24)
  t260 = (v13629 + v13687)
  t261 = (v13695 + v13678)
  t262 = (v13711 * v9135)
  t263 = (v13722 * v13724)
  t264 = (v13726 + v13687)
  t265 = (v13718 + v13687)
  t266 = (v13687 + v13724)
  t267 = (v13879 - v13877)
  t268 = (v13889 + v13881)
  t269 = (v14393 * v14391)
  t270 = (v14399 >> 0x20)
  t271 = (v14408 >> 0x3c)
  t272 = (v14401 >> (zext<64>(extract<7:0>(v14410)) & 0x3f))
  t273 = (v14417 ^ v14395)
  t274 = (v14424 * v14391)
  t275 = (v14431 ^ v14389)
  t276 = (v14442 * v14435)
  t277 = (v14448 ^ v14389)
  t278 = (v14450 ^ v14444)
  t279 = (v14464 * v14435)
  t280 = (v14470 ^ v14466)
  t281 = (v14479 * v14435)
  t282 = (v14485 - v14481)
  t283 = extract<63:56>(v2048)
  t284 = extract<55:48>(v2048)
  t285 = extract<47:40>(v2048)
  t286 = extract<39:32>(v2048)
  t287 = extract<31:24>(v2048)
  t288 = extract<23:16>(v2048)
  t289 = extract<15:8>(v2048)
  t290 = extract<63:56>(v2050)
  t291 = extract<55:48>(v2050)
  t292 = extract<47:40>(v2050)
  t293 = extract<39:32>(v2050)
  t294 = extract<31:24>(v2050)
  t295 = extract<23:16>(v2050)
  t296 = extract<15:8>(v2050)
  t297 = extract<63:56>(v2054)
  t298 = extract<55:48>(v2054)
  t299 = extract<47:40>(v2054)
  t300 = extract<39:32>(v2054)
  t301 = extract<31:24>(v2054)
  t302 = extract<23:16>(v2054)
  t303 = extract<15:8>(v2054)
  t304 = extract<63:56>(v2058)
  t305 = extract<55:48>(v2058)
  t306 = extract<47:40>(v2058)
  t307 = extract<39:32>(v2058)
  t308 = extract<31:24>(v2058)
  t309 = extract<23:16>(v2058)
  t310 = extract<15:8>(v2058)
  t311 = extract<63:56>(v2056)
  t312 = extract<55:48>(v2056)
  t313 = extract<47:40>(v2056)
  t314 = extract<39:32>(v2056)
  t315 = extract<31:24>(v2056)
  t316 = extract<23:16>(v2056)
  t317 = extract<15:8>(v2056)
  t318 = extract<63:56>(v2051)
  t319 = extract<55:48>(v2051)
  t320 = extract<47:40>(v2051)
  t321 = extract<39:32>(v2051)
  t322 = extract<31:24>(v2051)
  t323 = extract<23:16>(v2051)
  t324 = extract<15:8>(v2051)
  t325 = extract<63:56>(v2053)
  t326 = extract<55:48>(v2053)
  t327 = extract<47:40>(v2053)
  t328 = extract<39:32>(v2053)
  t329 = extract<31:24>(v2053)
  t330 = extract<23:16>(v2053)
  t331 = extract<15:8>(v2053)
  t332 = extract<63:56>(v2055)
  t333 = extract<55:48>(v2055)
  t334 = extract<47:40>(v2055)
  t335 = extract<39:32>(v2055)
  t336 = extract<31:24>(v2055)
  t337 = extract<23:16>(v2055)
  t338 = extract<15:8>(v2055)
  t339 = extract<63:56>(v2057)
  t340 = extract<55:48>(v2057)
  t341 = extract<47:40>(v2057)
  t342 = extract<39:32>(v2057)
  t343 = extract<31:24>(v2057)
  t344 = extract<23:16>(v2057)
  t345 = extract<15:8>(v2057)
  t346 = extract<63:56>(v2403)
  t347 = extract<55:48>(v2403)
  t348 = extract<47:40>(v2403)
  t349 = extract<39:32>(v2403)
  t350 = extract<31:24>(v2403)
  t351 = extract<23:16>(v2403)
  t352 = extract<15:8>(v2403)
  t353 = extract<63:56>(v2059)
  t354 = extract<55:48>(v2059)
  t355 = extract<47:40>(v2059)
  t356 = extract<39:32>(v2059)
  t357 = extract<31:24>(v2059)
  t358 = extract<23:16>(v2059)
  t359 = extract<15:8>(v2059)
  t360 = extract<63:56>(v2049)
  t361 = extract<55:48>(v2049)
  t362 = extract<47:40>(v2049)
  t363 = extract<39:32>(v2049)
  t364 = extract<31:24>(v2049)
  t365 = extract<23:16>(v2049)
  t366 = extract<15:8>(v2049)
  t367 = extract<63:56>(v4439)
  t368 = extract<55:48>(v4439)
  t369 = extract<47:40>(v4439)
  t370 = extract<39:32>(v4439)
  t371 = extract<31:24>(v4439)
  t372 = extract<23:16>(v4439)
  t373 = extract<15:8>(v4439)
  t374 = extract<63:56>(v4454)
  t375 = extract<55:48>(v4454)
  t376 = extract<47:40>(v4454)
  t377 = extract<39:32>(v4454)
  t378 = extract<31:24>(v4454)
  t379 = extract<23:16>(v4454)
  t380 = extract<15:8>(v4454)
  t381 = extract<31:0>((v4480 + v4487))
  t382 = (v4489 & 0xfffff)
  t383 = (v4496 - 0xffff9)
  t384 = (extract<31:0>(v4512) - 0x1)
  t385 = (v4520 >> 0xb)
  t386 = (v4528 & 0x1)
  t387 = extract<31:0>(v4544)
  t388 = extract<63:56>(v4579)
  t389 = extract<55:48>(v4579)
  t390 = extract<47:40>(v4579)
  t391 = extract<39:32>(v4579)
  t392 = extract<31:24>(v4579)
  t393 = extract<23:16>(v4579)
  t394 = extract<15:8>(v4579)
  t395 = (((extract<7:0>(v4544) ^ (((v4852 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4544) ^ extract<7:0>(v4536)) & extract<7:0>(v4544)) ^ extract<7:0>(v4536))))) & extract<7:0>(v4544)) ^ (((v4852 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4544) ^ extract<7:0>(v4536)) & extract<7:0>(v4544)) ^ extract<7:0>(v4536)))))
  t396 = zext<?>(v4889)
  t397 = extract<63:56>(v5037)
  t398 = extract<55:48>(v5037)
  t399 = extract<47:40>(v5037)
  t400 = extract<39:32>(v5037)
  t401 = extract<31:24>(v5037)
  t402 = extract<23:16>(v5037)
  t403 = extract<15:8>(v5037)
  t404 = extract<63:56>(v5065)
  t405 = extract<55:48>(v5065)
  t406 = extract<47:40>(v5065)
  t407 = extract<39:32>(v5065)
  t408 = extract<31:24>(v5065)
  t409 = extract<23:16>(v5065)
  t410 = extract<15:8>(v5065)
  t411 = extract<63:56>(v5078)
  t412 = extract<55:48>(v5078)
  t413 = extract<47:40>(v5078)
  t414 = extract<39:32>(v5078)
  t415 = extract<31:24>(v5078)
  t416 = extract<23:16>(v5078)
  t417 = extract<15:8>(v5078)
  t418 = extract<63:56>(v5104)
  t419 = extract<55:48>(v5104)
  t420 = extract<47:40>(v5104)
  t421 = extract<39:32>(v5104)
  t422 = extract<31:24>(v5104)
  t423 = extract<23:16>(v5104)
  t424 = extract<15:8>(v5104)
  t425 = extract<63:56>(v5130)
  t426 = extract<55:48>(v5130)
  t427 = extract<47:40>(v5130)
  t428 = extract<39:32>(v5130)
  t429 = extract<31:24>(v5130)
  t430 = extract<23:16>(v5130)
  t431 = extract<15:8>(v5130)
  t432 = extract<63:56>(v5143)
  t433 = extract<55:48>(v5143)
  t434 = extract<47:40>(v5143)
  t435 = extract<39:32>(v5143)
  t436 = extract<31:24>(v5143)
  t437 = extract<23:16>(v5143)
  t438 = extract<15:8>(v5143)
  t439 = extract<31:0>((0x1 + v6960))
  t440 = (extract<31:0>(v6977) & v6987)
  t441 = extract<31:0>(v7051)
  t442 = -(v7021)
  t443 = (v7028 - v7021)
  t444 = (v7035 - v7102)
  t445 = ((extract<31:0>(v7100) + v7058) + zext<?>(v7111))
  t446 = (v7035 - v7028)
  t447 = ((v7126 + extract<31:0>(v7083)) + zext<?>(v7137))
  t448 = (v7143 - v7117)
  t449 = extract<31:0>(v7188)
  t450 = (v7195 & 0x1fffc)
  t451 = (v7198 >> 0x2)
  t452 = (extract<31:0>(v7188) & 0x3)
  t453 = (v7223 >> 0x2)
  t454 = (v7248 & 0x3fff8000)
  t455 = (v7206 | v7256)
  t456 = extract<31:0>(v6960)
  t457 = (v7264 >> 0x1)
  t458 = (v7296 - v7279)
  t459 = (v7288 + zext<?>(v7305))
  t460 = (extract<31:0>(v8004) << 0xf)
  t461 = (v8021 - v8014)
  t462 = (extract<31:0>(v8045) + extract<31:0>(v8023))
  t463 = (v8047 >> 0x1)
  t464 = (v8100 + extract<31:0>(v8093))
  t465 = (v8074 - v8119)
  t466 = extract<63:56>(v7385)
  t467 = extract<55:48>(v7385)
  t468 = extract<47:40>(v7385)
  t469 = extract<39:32>(v7385)
  t470 = extract<31:24>(v7385)
  t471 = extract<23:16>(v7385)
  t472 = extract<15:8>(v7385)
  t473 = extract<63:56>(v8180)
  t474 = extract<55:48>(v8180)
  t475 = extract<47:40>(v8180)
  t476 = extract<39:32>(v8180)
  t477 = extract<31:24>(v8180)
  t478 = extract<23:16>(v8180)
  t479 = extract<15:8>(v8180)
  t480 = extract<63:56>(v7553)
  t481 = extract<55:48>(v7553)
  t482 = extract<47:40>(v7553)
  t483 = extract<39:32>(v7553)
  t484 = extract<31:24>(v7553)
  t485 = extract<23:16>(v7553)
  t486 = extract<15:8>(v7553)
  t487 = extract<63:56>(v7808)
  t488 = extract<55:48>(v7808)
  t489 = extract<47:40>(v7808)
  t490 = extract<39:32>(v7808)
  t491 = extract<31:24>(v7808)
  t492 = extract<23:16>(v7808)
  t493 = extract<15:8>(v7808)
  t494 = (v8241 - 0x10)
  t495 = ((extract<31:0>(v8239) + v8108) + zext<?>(v8250))
  t496 = extract<63:56>(v7935)
  t497 = extract<55:48>(v7935)
  t498 = extract<47:40>(v7935)
  t499 = extract<39:32>(v7935)
  t500 = extract<31:24>(v7935)
  t501 = extract<23:16>(v7935)
  t502 = extract<15:8>(v7935)
  t503 = extract<63:56>(v8333)
  t504 = extract<55:48>(v8333)
  t505 = extract<47:40>(v8333)
  t506 = extract<39:32>(v8333)
  t507 = extract<31:24>(v8333)
  t508 = extract<23:16>(v8333)
  t509 = extract<15:8>(v8333)
  t510 = extract<63:56>(v8446)
  t511 = extract<55:48>(v8446)
  t512 = extract<47:40>(v8446)
  t513 = extract<39:32>(v8446)
  t514 = extract<31:24>(v8446)
  t515 = extract<23:16>(v8446)
  t516 = extract<15:8>(v8446)
  t517 = extract<63:56>(v9108)
  t518 = extract<55:48>(v9108)
  t519 = extract<47:40>(v9108)
  t520 = extract<39:32>(v9108)
  t521 = extract<31:24>(v9108)
  t522 = extract<23:16>(v9108)
  t523 = extract<15:8>(v9108)
  t524 = extract<63:56>(v9135)
  t525 = extract<55:48>(v9135)
  t526 = extract<47:40>(v9135)
  t527 = extract<39:32>(v9135)
  t528 = extract<31:24>(v9135)
  t529 = extract<23:16>(v9135)
  t530 = extract<15:8>(v9135)
  t531 = extract<63:56>(v9280)
  t532 = extract<55:48>(v9280)
  t533 = extract<47:40>(v9280)
  t534 = extract<39:32>(v9280)
  t535 = extract<31:24>(v9280)
  t536 = extract<23:16>(v9280)
  t537 = extract<15:8>(v9280)
  t538 = extract<63:56>(v9365)
  t539 = extract<55:48>(v9365)
  t540 = extract<47:40>(v9365)
  t541 = extract<39:32>(v9365)
  t542 = extract<31:24>(v9365)
  t543 = extract<23:16>(v9365)
  t544 = extract<15:8>(v9365)
  t545 = extract<63:56>(v9391)
  t546 = extract<55:48>(v9391)
  t547 = extract<47:40>(v9391)
  t548 = extract<39:32>(v9391)
  t549 = extract<31:24>(v9391)
  t550 = extract<23:16>(v9391)
  t551 = extract<15:8>(v9391)
  t552 = extract<63:56>(v9419)
  t553 = extract<55:48>(v9419)
  t554 = extract<47:40>(v9419)
  t555 = extract<39:32>(v9419)
  t556 = extract<31:24>(v9419)
  t557 = extract<23:16>(v9419)
  t558 = extract<15:8>(v9419)
  t559 = extract<63:56>(v9432)
  t560 = extract<55:48>(v9432)
  t561 = extract<47:40>(v9432)
  t562 = extract<39:32>(v9432)
  t563 = extract<31:24>(v9432)
  t564 = extract<23:16>(v9432)
  t565 = extract<15:8>(v9432)
  t566 = extract<63:56>(v9445)
  t567 = extract<55:48>(v9445)
  t568 = extract<47:40>(v9445)
  t569 = extract<39:32>(v9445)
  t570 = extract<31:24>(v9445)
  t571 = extract<23:16>(v9445)
  t572 = extract<15:8>(v9445)
  t573 = extract<63:56>(v9471)
  t574 = extract<55:48>(v9471)
  t575 = extract<47:40>(v9471)
  t576 = extract<39:32>(v9471)
  t577 = extract<31:24>(v9471)
  t578 = extract<23:16>(v9471)
  t579 = extract<15:8>(v9471)
  t580 = extract<63:56>(v9484)
  t581 = extract<55:48>(v9484)
  t582 = extract<47:40>(v9484)
  t583 = extract<39:32>(v9484)
  t584 = extract<31:24>(v9484)
  t585 = extract<23:16>(v9484)
  t586 = extract<15:8>(v9484)
  t587 = extract<63:56>(v9497)
  t588 = extract<55:48>(v9497)
  t589 = extract<47:40>(v9497)
  t590 = extract<39:32>(v9497)
  t591 = extract<31:24>(v9497)
  t592 = extract<23:16>(v9497)
  t593 = extract<15:8>(v9497)
  t594 = extract<63:56>(v10106)
  t595 = extract<55:48>(v10106)
  t596 = extract<47:40>(v10106)
  t597 = extract<39:32>(v10106)
  t598 = extract<31:24>(v10106)
  t599 = extract<23:16>(v10106)
  t600 = extract<15:8>(v10106)
  t601 = extract<63:56>(v10221)
  t602 = extract<55:48>(v10221)
  t603 = extract<47:40>(v10221)
  t604 = extract<39:32>(v10221)
  t605 = extract<31:24>(v10221)
  t606 = extract<23:16>(v10221)
  t607 = extract<15:8>(v10221)
  t608 = extract<63:56>(v10259)
  t609 = extract<55:48>(v10259)
  t610 = extract<47:40>(v10259)
  t611 = extract<39:32>(v10259)
  t612 = extract<31:24>(v10259)
  t613 = extract<23:16>(v10259)
  t614 = extract<15:8>(v10259)
  t615 = extract<63:56>(v10337)
  t616 = extract<55:48>(v10337)
  t617 = extract<47:40>(v10337)
  t618 = extract<39:32>(v10337)
  t619 = extract<31:24>(v10337)
  t620 = extract<23:16>(v10337)
  t621 = extract<15:8>(v10337)
  t622 = extract<63:56>(v11322)
  t623 = extract<55:48>(v11322)
  t624 = extract<47:40>(v11322)
  t625 = extract<39:32>(v11322)
  t626 = extract<31:24>(v11322)
  t627 = extract<23:16>(v11322)
  t628 = extract<15:8>(v11322)
  t629 = extract<63:56>(v12404)
  t630 = extract<55:48>(v12404)
  t631 = extract<47:40>(v12404)
  t632 = extract<39:32>(v12404)
  t633 = extract<31:24>(v12404)
  t634 = extract<23:16>(v12404)
  t635 = extract<15:8>(v12404)
  t636 = extract<63:56>(v12560)
  t637 = extract<55:48>(v12560)
  t638 = extract<47:40>(v12560)
  t639 = extract<39:32>(v12560)
  t640 = extract<31:24>(v12560)
  t641 = extract<23:16>(v12560)
  t642 = extract<15:8>(v12560)
  t643 = extract<63:56>(v12880)
  t644 = extract<55:48>(v12880)
  t645 = extract<47:40>(v12880)
  t646 = extract<39:32>(v12880)
  t647 = extract<31:24>(v12880)
  t648 = extract<23:16>(v12880)
  t649 = extract<15:8>(v12880)
  t650 = extract<63:56>(v13033)
  t651 = extract<55:48>(v13033)
  t652 = extract<47:40>(v13033)
  t653 = extract<39:32>(v13033)
  t654 = extract<31:24>(v13033)
  t655 = extract<23:16>(v13033)
  t656 = extract<15:8>(v13033)
  t657 = extract<63:56>(v13291)
  t658 = extract<55:48>(v13291)
  t659 = extract<47:40>(v13291)
  t660 = extract<39:32>(v13291)
  t661 = extract<31:24>(v13291)
  t662 = extract<23:16>(v13291)
  t663 = extract<15:8>(v13291)
  t664 = extract<63:56>(v12644)
  t665 = extract<55:48>(v12644)
  t666 = extract<47:40>(v12644)
  t667 = extract<39:32>(v12644)
  t668 = extract<31:24>(v12644)
  t669 = extract<23:16>(v12644)
  t670 = extract<15:8>(v12644)
  t671 = extract<63:56>(v13339)
  t672 = extract<55:48>(v13339)
  t673 = extract<47:40>(v13339)
  t674 = extract<39:32>(v13339)
  t675 = extract<31:24>(v13339)
  t676 = extract<23:16>(v13339)
  t677 = extract<15:8>(v13339)
  t678 = extract<63:56>(v13363)
  t679 = extract<55:48>(v13363)
  t680 = extract<47:40>(v13363)
  t681 = extract<39:32>(v13363)
  t682 = extract<31:24>(v13363)
  t683 = extract<23:16>(v13363)
  t684 = extract<15:8>(v13363)
  t685 = extract<63:56>(v13111)
  t686 = extract<55:48>(v13111)
  t687 = extract<47:40>(v13111)
  t688 = extract<39:32>(v13111)
  t689 = extract<31:24>(v13111)
  t690 = extract<23:16>(v13111)
  t691 = extract<15:8>(v13111)
  t692 = extract<63:56>(v13165)
  t693 = extract<55:48>(v13165)
  t694 = extract<47:40>(v13165)
  t695 = extract<39:32>(v13165)
  t696 = extract<31:24>(v13165)
  t697 = extract<23:16>(v13165)
  t698 = extract<15:8>(v13165)
  t699 = (0x3 & (((v13270 == 0) ? 0x1 : 0x0) | 0x1))
  t700 = zext<?>(v13427)
  t701 = extract<63:56>(v13490)
  t702 = extract<55:48>(v13490)
  t703 = extract<47:40>(v13490)
  t704 = extract<39:32>(v13490)
  t705 = extract<31:24>(v13490)
  t706 = extract<23:16>(v13490)
  t707 = extract<15:8>(v13490)
  t708 = extract<63:56>(v13595)
  t709 = extract<55:48>(v13595)
  t710 = extract<47:40>(v13595)
  t711 = extract<39:32>(v13595)
  t712 = extract<31:24>(v13595)
  t713 = extract<23:16>(v13595)
  t714 = extract<15:8>(v13595)
  t715 = (extract<31:0>(v13647) + zext<?>(v13663))
  t716 = extract<63:56>(v14285)
  t717 = extract<55:48>(v14285)
  t718 = extract<47:40>(v14285)
  t719 = extract<39:32>(v14285)
  t720 = extract<31:24>(v14285)
  t721 = extract<23:16>(v14285)
  t722 = extract<15:8>(v14285)
  t723 = extract<63:56>(v14317)
  t724 = extract<55:48>(v14317)
  t725 = extract<47:40>(v14317)
  t726 = extract<39:32>(v14317)
  t727 = extract<31:24>(v14317)
  t728 = extract<23:16>(v14317)
  t729 = extract<15:8>(v14317)
  t730 = extract<63:56>(v14315)
  t731 = extract<55:48>(v14315)
  t732 = extract<47:40>(v14315)
  t733 = extract<39:32>(v14315)
  t734 = extract<31:24>(v14315)
  t735 = extract<23:16>(v14315)
  t736 = extract<15:8>(v14315)
  t737 = extract<7:0>(v14481)
  t738 = (0x2 * extract<7:0>(v14481))
  t739 = (0x3 * extract<7:0>(v14481))
  t740 = (0x4 * extract<7:0>(v14481))
  t741 = (0x5 * extract<7:0>(v14481))
  t742 = (0x6 * extract<7:0>(v14481))
  t743 = (0x7 * extract<7:0>(v14481))
  t744 = (0x8 * extract<7:0>(v14481))
  t745 = (0x9 * extract<7:0>(v14481))
  t746 = (0xa * extract<7:0>(v14481))
  t747 = (0xb * extract<7:0>(v14481))
  t748 = (0xc * extract<7:0>(v14481))
  t749 = (0xd * extract<7:0>(v14481))
  t750 = (0xe * extract<7:0>(v14481))
  t751 = (0xf * extract<7:0>(v14481))
  t752 = (0x10 * extract<7:0>(v14481))
  t753 = (0x11 * extract<7:0>(v14481))
  t754 = (0x12 * extract<7:0>(v14481))
  t755 = (0x13 * extract<7:0>(v14481))
  t756 = (0x14 * extract<7:0>(v14481))
  t757 = (0x15 * extract<7:0>(v14481))
  t758 = (0x16 * extract<7:0>(v14481))
  t759 = (0x17 * extract<7:0>(v14481))
  t760 = (0x18 * extract<7:0>(v14481))
  t761 = (0x19 * extract<7:0>(v14481))
  t762 = (0x1a * extract<7:0>(v14481))
  t763 = (0x1b * extract<7:0>(v14481))
  t764 = (0x1c * extract<7:0>(v14481))
  t765 = (0x1d * extract<7:0>(v14481))
  t766 = (0x1e * extract<7:0>(v14481))
  t767 = (0x1f * extract<7:0>(v14481))
  t768 = (0x20 * extract<7:0>(v14481))
  t769 = (0x21 * extract<7:0>(v14481))
  t770 = (0x22 * extract<7:0>(v14481))
  t771 = (0x23 * extract<7:0>(v14481))
  t772 = (0x24 * extract<7:0>(v14481))
  t773 = (0x25 * extract<7:0>(v14481))
  t774 = (0x26 * extract<7:0>(v14481))
  t775 = (0x27 * extract<7:0>(v14481))
  t776 = (0x28 * extract<7:0>(v14481))
  t777 = (0x29 * extract<7:0>(v14481))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140065be2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a1ac70: mov rbp, rsp
    rbp = v2770;

    // 0x142a1ac7a: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142a1ac82: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x142a1ac8a: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142a1aca9: mov r15, rcx
    r15 = v2809;

    // 0x142a1acc7: mov rsi, rbx
    rsi = v2794;

    // 0x142a1acca: xor rsi, rdx
    rsi = v2840;

    // 0x142a1acd1: mov rcx, rsi
    rcx = v2851;

    // 0x142a1acd8: mov rdi, rsi
    rdi = v2851;

    // 0x142a1ace5: mov r9, rdi
    r9 = v2880;

    // 0x142a1acf2: mov rdi, rbx
    rdi = v2794;

    // 0x142a1acf5: xor rdi, rsi
    rdi = v2889;

    // 0x142a1acfc: mov rcx, rdi
    rcx = v2900;

    // 0x142a1ad03: mov r8, rdi
    r8 = v2900;

    // 0x142a1ad3e: mov rdi, rbx
    rdi = v2794;

    // 0x142a1ad41: xor rdi, rdx
    rdi = v2980;

    // 0x142a1ad48: mov rcx, rdi
    rcx = v2991;

    // 0x142a1ad4f: mov r8, rdi
    r8 = v2991;

    // 0x142a1ad82: or rcx, rsi
    rcx = v2960;

    // 0x142a1ad92: mov rdi, rbx
    rdi = v2794;

    // 0x142a1ad95: xor rdi, rsi
    rdi = v3094;

    // 0x142a1ad9c: mov rcx, rdi
    rcx = v3105;

    // 0x142a1ada3: mov r8, rdi
    r8 = v3105;

    // 0x142a1ade3: imul rsi, rcx
    rsi = v3204;

    // 0x142a1ae3c: imul r14, rdx
    r14 = v3317;

    // 0x142a1ae74: mov r10, rcx
    r10 = v3411;

    // 0x142a1ae8f: mov rsi, rax
    rsi = v3417;

    // 0x142a1ae92: mov r8, rax
    r8 = v3417;

    // 0x142a1ae95: xor rsi, rdx
    rsi = v3421;

    // 0x142a1ae9c: mov rcx, rsi
    rcx = v3434;

    // 0x142a1aea3: mov rax, rsi
    rax = v3434;

    // 0x142a1aeb7: mov r11, r8
    r11 = v3425;

    // 0x142a1aeba: xor r11, rdi
    r11 = v3463;

    // 0x142a1aec1: mov rcx, r11
    rcx = v3474;

    // 0x142a1aec8: mov r9, r11
    r9 = v3474;

    // 0x142a1aefe: mov rsi, r8
    rsi = v3425;

    // 0x142a1af01: xor rsi, rax
    rsi = v3541;

    // 0x142a1af08: mov rcx, rsi
    rcx = v3563;

    // 0x142a1af0f: mov rdi, rsi
    rdi = v3563;

    // 0x142a1af39: or rcx, rdx
    rcx = v3534;

    // 0x142a1af49: mov rsi, r8
    rsi = v3425;

    // 0x142a1af4c: xor rsi, rdx
    rsi = v3646;

    // 0x142a1af53: mov rcx, rsi
    rcx = v3657;

    // 0x142a1af5a: mov rdi, rsi
    rdi = v3657;

    // 0x142a1af85: mov r9, rcx
    r9 = v3718;

    // 0x142a1af99: mov rdx, rbx
    rdx = v2794;

    // 0x142a1af9c: xor rdx, rax
    rdx = v3738;

    // 0x142a1afa3: mov rcx, rdx
    rcx = v3749;

    // 0x142a1afaa: mov rsi, rdx
    rsi = v3749;

    // 0x142a1afb7: mov r8, rsi
    r8 = v3778;

    // 0x142a1afc4: mov rsi, rbx
    rsi = v2794;

    // 0x142a1afc7: xor rsi, rdx
    rsi = v3787;

    // 0x142a1afce: mov rcx, rsi
    rcx = v3798;

    // 0x142a1afd5: mov rdi, rsi
    rdi = v3798;

    // 0x142a1b01b: mov rdx, rbx
    rdx = v2794;

    // 0x142a1b01e: xor rdx, rax
    rdx = v3889;

    // 0x142a1b025: mov rcx, rdx
    rcx = v3911;

    // 0x142a1b02c: mov rsi, rdx
    rsi = v3911;

    // 0x142a1b068: mov rdx, rbx
    rdx = v2794;

    // 0x142a1b06b: xor rdx, rax
    rdx = v4009;

    // 0x142a1b072: mov rcx, rdx
    rcx = v4020;

    // 0x142a1b079: mov rsi, rdx
    rsi = v4020;

    // 0x142a1b0ac: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x142a1b0be: mov rdi, rax
    rdi = v4117;

    // 0x142a1b0c1: xor rdi, rsi
    rdi = t1;

    // 0x142a1b0c4: imul rdi, rsi
    rdi = t2;

    // 0x142a1b0c8: mov rcx, rdi
    rcx = v4130;

    // 0x142a1b0cb: shr rcx, 0x3c
    rcx = t3;

    // 0x142a1b0cf: mov rdx, rdi
    rdx = v4130;

    // 0x142a1b0d2: shr rdx, 0x20
    rdx = t4;

    // 0x142a1b0d6: shr rdx, cl
    rdx = t5;

    // 0x142a1b0d9: xor rdx, rdi
    rdx = t6;

    // 0x142a1b0e6: mov r14, rax
    r14 = v4117;

    // 0x142a1b0e9: xor r14, rbx
    r14 = t7;

    // 0x142a1b0ec: imul r14, rbx
    r14 = t8;

    // 0x142a1b0f0: mov rcx, r14
    rcx = v4177;

    // 0x142a1b0f3: shr rcx, 0x3c
    rcx = t9;

    // 0x142a1b0f7: mov rdi, r14
    rdi = v4177;

    // 0x142a1b0fa: shr rdi, 0x20
    rdi = t10;

    // 0x142a1b0fe: shr rdi, cl
    rdi = t11;

    // 0x142a1b101: imul rdx, rsi
    rdx = t12;

    // 0x142a1b105: xor rdi, r14
    rdi = t13;

    // 0x142a1b108: imul rdi, rbx
    rdi = t14;

    // 0x142a1b10c: xor rdi, rdx
    rdi = t15;

    // 0x142a1b119: mov rbx, rax
    rbx = v4117;

    // 0x142a1b11c: xor rbx, rsi
    rbx = t16;

    // 0x142a1b11f: imul rbx, rsi
    rbx = t17;

    // 0x142a1b123: mov rcx, rbx
    rcx = v4239;

    // 0x142a1b126: shr rcx, 0x3c
    rcx = t18;

    // 0x142a1b12a: mov r14, rbx
    r14 = v4239;

    // 0x142a1b12d: shr r14, 0x20
    r14 = t19;

    // 0x142a1b131: shr r14, cl
    r14 = t20;

    // 0x142a1b13e: xor rcx, rdi
    rcx = t21;

    // 0x142a1b141: xor r14, rbx
    r14 = t22;

    // 0x142a1b144: imul r14, rsi
    r14 = t23;

    // 0x142a1b148: xor r14, rdx
    r14 = t24;

    // 0x142a1b155: xor rsi, r14
    rsi = t25;

    // 0x142a1b158: or rsi, rcx
    rsi = t26;

    // 0x142a1b165: xor rax, rdi
    rax = t27;

    // 0x142a1b168: imul rax, rdi
    rax = t28;

    // 0x142a1b16c: mov rcx, rax
    rcx = v4320;

    // 0x142a1b16f: shr rcx, 0x3c
    rcx = t29;

    // 0x142a1b173: mov rbx, rax
    rbx = v4320;

    // 0x142a1b176: shr rbx, 0x20
    rbx = t30;

    // 0x142a1b17a: shr rbx, cl
    rbx = t31;

    // 0x142a1b17d: xor rbx, rax
    rbx = t32;

    // 0x142a1b180: imul rbx, rdi
    rbx = t33;

    // 0x142a1b184: xor rbx, rdx
    rbx = t34;

    // 0x142a1b191: xor rax, rbx
    rax = t35;

    // 0x142a1b194: mov rdx, r10
    rdx = v3413;

    // 0x142a1b1ae: or rax, rsi
    rax = t36;

    // 0x142a1b1b1: setne r9b
    r9 = t37;

    // 0x142a1b1b8: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142a1b1d1: imul r8, rax
    r8 = t38;

    // 0x142a1b1d5: mov rax, r8
    rax = v4454;

    // 0x142a1b1d8: shr rax, 0x34
    rax = t39;

    // 0x142a1b1dc: mov rsi, r8
    rsi = v4454;

    // 0x142a1b1e6: shr rsi, 0x20
    rsi = t40;

    // 0x142a1b1ef: lea edx, [rsi + rcx]
    rdx = t41;

    // 0x142a1b1f2: mov rdi, rsi
    rdi = v4480;

    // 0x142a1b1fa: and edx, esi
    rdx = t42;

    // 0x142a1b1fe: adc ax, 0
    rax = t43;

    // 0x142a1b202: dec eax
    rax = t44;

    // 0x142a1b204: shr eax, 0xb
    rax = t45;

    // 0x142a1b207: and eax, 1
    rax = t46;

    // 0x142a1b20a: shr r8, 0x3f
    r8 = t47;

    // 0x142a1b20e: mov ebx, r8d
    rbx = t48;

    // 0x142a1b211: xor bl, al
    rbx = t49;

    // 0x142a1b213: and bl, r8b
    rbx = t50;

    // 0x142a1b216: xor bl, al
    rbx = t51;

    // 0x142a1b218: mov r11, r12
    r11 = v2673;

    // 0x142a1b225: mov rsi, rdi
    rsi = v4492;

    // 0x142a1b228: mov rax, rdi
    rax = v4492;

    // 0x142a1b22b: xor rax, r12
    rax = t52;

    // 0x142a1b22e: imul rax, r12
    rax = t53;

    // 0x142a1b232: mov rcx, rax
    rcx = v4590;

    // 0x142a1b235: shr rcx, 0x3c
    rcx = t54;

    // 0x142a1b239: mov r14, rax
    r14 = v4590;

    // 0x142a1b23c: shr r14, 0x20
    r14 = t55;

    // 0x142a1b240: shr r14, cl
    r14 = t56;

    // 0x142a1b243: xor r14, rax
    r14 = t57;

    // 0x142a1b250: mov rax, rsi
    rax = v4579;

    // 0x142a1b253: xor rax, rdi
    rax = t58;

    // 0x142a1b256: imul rax, rdi
    rax = t59;

    // 0x142a1b25a: mov rcx, rax
    rcx = v4637;

    // 0x142a1b25d: shr rcx, 0x3c
    rcx = t60;

    // 0x142a1b261: mov rdx, rax
    rdx = v4637;

    // 0x142a1b264: shr rdx, 0x20
    rdx = t61;

    // 0x142a1b268: shr rdx, cl
    rdx = t62;

    // 0x142a1b26b: imul r14, r12
    r14 = t63;

    // 0x142a1b26f: xor rdx, rax
    rdx = t64;

    // 0x142a1b272: imul rdx, rdi
    rdx = t65;

    // 0x142a1b276: xor r14, rdx
    r14 = t66;

    // 0x142a1b283: mov rdi, rsi
    rdi = v4579;

    // 0x142a1b28d: xor rdi, rax
    rdi = t67;

    // 0x142a1b290: imul rdi, rax
    rdi = t68;

    // 0x142a1b294: mov rcx, rdi
    rcx = v4710;

    // 0x142a1b297: shr rcx, 0x3c
    rcx = t69;

    // 0x142a1b29b: mov r12, rdi
    r12 = v4710;

    // 0x142a1b29e: shr r12, 0x20
    r12 = t70;

    // 0x142a1b2a2: shr r12, cl
    r12 = t71;

    // 0x142a1b2af: xor rcx, r14
    rcx = t72;

    // 0x142a1b2b2: xor r12, rdi
    r12 = t73;

    // 0x142a1b2b5: imul r12, rax
    r12 = t74;

    // 0x142a1b2b9: xor r12, rdx
    r12 = t75;

    // 0x142a1b2c6: xor rax, r12
    rax = t76;

    // 0x142a1b2c9: or rax, rcx
    rax = t77;

    // 0x142a1b2d6: xor rsi, rdi
    rsi = t78;

    // 0x142a1b2d9: imul rsi, rdi
    rsi = t79;

    // 0x142a1b2dd: mov rcx, rsi
    rcx = v4791;

    // 0x142a1b2e0: shr rcx, 0x3c
    rcx = t80;

    // 0x142a1b2e4: mov r12, rsi
    r12 = v4791;

    // 0x142a1b2e7: shr r12, 0x20
    r12 = t81;

    // 0x142a1b2eb: shr r12, cl
    r12 = t82;

    // 0x142a1b2ee: xor r12, rsi
    r12 = t83;

    // 0x142a1b2f1: imul r12, rdi
    r12 = t84;

    // 0x142a1b2f5: xor r12, rdx
    r12 = t85;

    // 0x142a1b302: xor rcx, r12
    rcx = t86;

    // 0x142a1b305: or rcx, rax
    rcx = t87;

    // 0x142a1b308: not bl
    rbx = t88;

    // 0x142a1b30a: setne al
    rax = t89;

    // 0x142a1b30d: and al, bl
    rax = t90;

    // 0x142a1b30f: mov ecx, r8d
    rcx = t91;

    // 0x142a1b312: xor cl, al
    rcx = t92;

    // 0x142a1b314: and cl, r8b
    rcx = t93;

    // 0x142a1b317: xor cl, al
    rcx = t94;

    // 0x142a1b319: movzx eax, cl
    rax = t95;

    // 0x142a1b331: or r15, rcx
    r15 = v4911;

    // 0x142a1b334: or r15, qword ptr [rbp - 0x50]
    r15 = v3996;

    // 0x142a1b33c: or r15, qword ptr [rbp - 0x48]
    r15 = v4938;

    // 0x142a1b340: mov rcx, rax
    rcx = v4893;

    // 0x142a1b343: or rcx, qword ptr [rbp - 0x38]
    rcx = v4398;

    // 0x142a1b34e: or r15, rcx
    r15 = v4945;

    // 0x142a1b35b: imul rax, r15
    rax = v4979;

    // 0x142a1b376: imul rax, r15
    rax = v4995;

    // 0x142a1b39a: imul rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x142a1b3a6: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x142a1b3ad: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x142a1b3b8: mov rax, qword ptr [r11 + 0x88]
    rax = v2058;

    // 0x142a1b3c3: mov r9, qword ptr [r11 + 0xc0]
    r9 = v2390;

    // 0x142a1b3d1: mov rax, qword ptr [r11 + 0xf8]
    rax = v2053;

    // 0x142a1b3ea: mov rax, qword ptr [r11 + 0x150]
    rax = v2403;

    // 0x142a1b3f8: mov rax, qword ptr [r11 + 0x158]
    rax = v2059;

    // 0x142a1b406: mov rax, qword ptr [rbp - 0x70]
    rax = v3325;

    // 0x142a1b40a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3340;

    // 0x142a1b421: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2796;

    // 0x142a1b435: mov r11, qword ptr [rbp - 0x18]
    r11 = v2809;

    // 0x142a1b43d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3186;

    // 0x142a1b441: imul rdx, rdi
    rdx = v5192;

    // 0x142a1b44b: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2792;

    // 0x142a1b458: mov r14, qword ptr [rbp - 0x20]
    r14 = v3246;

    // 0x142a1b45c: imul rcx, r14
    rcx = v5208;

    // 0x142a1b4ae: imul r11, rdi
    r11 = v5315;

    // 0x142a1b4b2: mov r9, rdi
    r9 = v5194;

    // 0x142a1b4be: imul r13, r14
    r13 = v5345;

    // 0x142a1b4cf: mov r8, qword ptr [rbp - 8]
    r8 = v3280;

    // 0x142a1b4d7: mov r8, qword ptr [rcx + rax]
    r8 = v5367;

    // 0x142a1b4e5: mov rax, rdi
    rax = v5390;

    // 0x142a1b4eb: imul rax, r9
    rax = v5394;

    // 0x142a1b4f6: mov rcx, r10
    rcx = v5406;

    // 0x142a1b502: imul rcx, r14
    rcx = v5418;

    // 0x142a1b51b: add rax, rdi
    rax = v5390;

    // 0x142a1b51e: imul rax, qword ptr [rbp - 0xe8]
    rax = v5446;

    // 0x142a1b529: add rsi, qword ptr [rbp - 0x10]
    rsi = v5458;

    // 0x142a1b53e: mov rsi, qword ptr [rsi + rdx]
    rsi = v5367;

    // 0x142a1b546: mov rax, rdi
    rax = v5390;

    // 0x142a1b54c: imul rax, r9
    rax = v5517;

    // 0x142a1b550: mov rdx, r10
    rdx = v5406;

    // 0x142a1b560: imul rdx, r14
    rdx = v5539;

    // 0x142a1b682: mov rax, qword ptr [rbp - 8]
    rax = v5547;

    // 0x142a1b686: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5566;

    // 0x142a1b697: mov rsi, r8
    rsi = v5380;

    // 0x142a1b6a1: mov rcx, rsi
    rcx = v6087;

    // 0x142a1b6a8: mov rdx, rsi
    rdx = v6087;

    // 0x142a1b6af: shr rdx, cl
    rdx = v6102;

    // 0x142a1b6bc: mov r9, r8
    r9 = v5380;

    // 0x142a1b6c6: mov rcx, r9
    rcx = v6127;

    // 0x142a1b6cd: mov r10, r9
    r10 = v6127;

    // 0x142a1b6ef: mov rsi, r8
    rsi = v5380;

    // 0x142a1b6f9: mov rcx, rsi
    rcx = v6189;

    // 0x142a1b700: mov rdi, rsi
    rdi = v6189;

    // 0x142a1b71e: mov rsi, r8
    rsi = v5380;

    // 0x142a1b728: mov rcx, rsi
    rcx = v6247;

    // 0x142a1b72f: mov r9, rsi
    r9 = v6247;

    // 0x142a1b78a: mov rcx, r8
    rcx = v6365;

    // 0x142a1b791: mov r9, r8
    r9 = v6365;

    // 0x142a1b7bc: mov r8, rcx
    r8 = v6426;

    // 0x142a1b7cd: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2794;

    // 0x142a1b7d4: mov rdx, r9
    rdx = v6448;

    // 0x142a1b7d7: xor rdx, rax
    rdx = v6446;

    // 0x142a1b7de: mov rcx, rdx
    rcx = v6459;

    // 0x142a1b7e5: mov rdi, rdx
    rdi = v6459;

    // 0x142a1b802: mov rcx, rdi
    rcx = v6499;

    // 0x142a1b805: sub rcx, rsi
    rcx = v6521;

    // 0x142a1b815: imul rax, qword ptr [rbp - 0x30]
    rax = v6533;

    // 0x142a1b81a: add rax, rsi
    rax = v6541;

    // 0x142a1b81d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2796;

    // 0x142a1b821: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3246;

    // 0x142a1b838: imul rdx, rcx
    rdx = v6577;

    // 0x142a1b83c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3978;

    // 0x142a1b851: mov r8, qword ptr [rbp - 0x60]
    r8 = v4091;

    // 0x142a1b866: mov rdi, r9
    rdi = v6448;

    // 0x142a1b869: xor rdi, rsi
    rdi = v6629;

    // 0x142a1b870: mov rcx, rdi
    rcx = v6640;

    // 0x142a1b877: mov r9, rdi
    r9 = v6640;

    // 0x142a1b893: mov rcx, r9
    rcx = v6680;

    // 0x142a1b8ad: lea r9, [rdx + rsi]
    r9 = v6585;

    // 0x142a1b8cb: mov r8, qword ptr [rbp - 0x10]
    r8 = v3425;

    // 0x142a1b8cf: xor r8, rdi
    r8 = v6750;

    // 0x142a1b8d6: mov rcx, r8
    rcx = v6761;

    // 0x142a1b8dd: mov r10, r8
    r10 = v6761;

    // 0x142a1b8fc: mov rcx, r10
    rcx = v6801;

    // 0x142a1b905: sub rcx, rsi
    rcx = v6829;

    // 0x142a1b908: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4911;

    // 0x142a1b913: sub rcx, rbx
    rcx = v6837;

    // 0x142a1b923: mov r13, qword ptr [rbp - 0x38]
    r13 = v4398;

    // 0x142a1b92b: sub rcx, rdx
    rcx = v6851;

    // 0x142a1b942: add rax, rbx
    rax = v6901;

    // 0x142a1b945: add rax, rdx
    rax = v6909;

    // 0x142a1b955: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4893;

    // 0x142a1b960: add rcx, rsi
    rcx = v6927;

    // 0x142a1b967: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4454;

    // 0x142a1b96e: mov rax, r10
    rax = v6960;

    // 0x142a1b971: mov r9, qword ptr [rbp - 0x48]
    r9 = v5117;

    // 0x142a1b975: or rax, r9
    rax = v6962;

    // 0x142a1b978: lea rdi, [r10 + r9]
    rdi = v6960;

    // 0x142a1b97c: mov rdx, rdi
    rdx = v6973;

    // 0x142a1b97f: sub rdi, rax
    rdi = t96;

    // 0x142a1b982: mov rcx, rdi
    rcx = v6977;

    // 0x142a1b985: lea esi, [r10 + 1]
    rsi = t97;

    // 0x142a1b989: lea rax, [rsi + rdi]
    rax = t98;

    // 0x142a1b98d: and edi, esi
    rdi = t99;

    // 0x142a1b98f: mov rsi, rax
    rsi = v6990;

    // 0x142a1b992: sub rax, rdi
    rax = t100;

    // 0x142a1b99f: mov r8, r9
    r8 = v6964;

    // 0x142a1b9a5: and rdx, r12
    rdx = t101;

    // 0x142a1b9a8: and rcx, r12
    rcx = t102;

    // 0x142a1b9ab: and rsi, r12
    rsi = t103;

    // 0x142a1b9b2: mov rdi, r10
    rdi = v6960;

    // 0x142a1b9b5: shr rdi, 0x23
    rdi = t104;

    // 0x142a1b9b9: mov ebx, edi
    rbx = t105;

    // 0x142a1b9bb: or ebx, r9d
    rbx = t105;

    // 0x142a1b9c4: seta r14b
    r14 = t106;

    // 0x142a1b9ce: seta r8b
    r8 = t107;

    // 0x142a1b9d2: and rax, r12
    rax = t108;

    // 0x142a1b9d8: adc r8d, ebx
    r8 = t109;

    // 0x142a1b9db: add edi, r9d
    rdi = t110;

    // 0x142a1b9e1: adc edi, r14d
    rdi = t111;

    // 0x142a1b9e4: sub edi, r8d
    rdi = t112;

    // 0x142a1b9e7: shl rdi, 0x23
    rdi = t113;

    // 0x142a1b9eb: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5065;

    // 0x142a1b9f2: sub rax, r8
    rax = t114;

    // 0x142a1b9f5: add rax, rdi
    rax = t115;

    // 0x142a1b9f8: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4579;

    // 0x142a1b9ff: inc rbx
    rbx = t116;

    // 0x142a1ba02: mov ecx, ebx
    rcx = t117;

    // 0x142a1ba04: and ecx, 0x1fffc
    rcx = t118;

    // 0x142a1ba0a: shr ecx, 2
    rcx = t119;

    // 0x142a1ba0d: mov rdx, rcx
    rdx = v7207;

    // 0x142a1ba10: shl rdx, 0x22
    rdx = t120;

    // 0x142a1ba14: mov esi, ebx
    rsi = t121;

    // 0x142a1ba16: and ebx, 3
    rbx = t122;

    // 0x142a1ba19: shl rbx, 0x20
    rbx = t123;

    // 0x142a1ba1d: or rbx, rdx
    rbx = t124;

    // 0x142a1ba20: shr esi, 2
    rsi = t125;

    // 0x142a1ba23: and esi, 0x3fff8000
    rsi = t126;

    // 0x142a1ba29: or ecx, esi
    rcx = t127;

    // 0x142a1ba2b: mov r9, r15
    r9 = v6845;

    // 0x142a1ba32: mov edx, r10d
    rdx = t128;

    // 0x142a1ba35: or rbx, rdx
    rbx = t129;

    // 0x142a1ba38: shr ecx, 1
    rcx = t130;

    // 0x142a1ba3a: and rbx, r12
    rbx = t131;

    // 0x142a1ba40: adc ecx, 0
    rcx = t132;

    // 0x142a1ba43: shl rcx, 0x23
    rcx = t133;

    // 0x142a1ba47: mov rdx, r8
    rdx = v7168;

    // 0x142a1ba4a: sub rbx, r8
    rbx = t134;

    // 0x142a1ba4d: sub rbx, rax
    rbx = v7329;

    // 0x142a1ba50: add rbx, rcx
    rbx = t135;

    // 0x142a1ba57: add rbx, rax
    rbx = v7274;

    // 0x142a1ba5a: add rdx, rbx
    rdx = v7327;

    // 0x142a1ba64: add rbx, rdx
    rbx = v7365;

    // 0x142a1ba67: mov rax, qword ptr [rbp - 0xc8]
    rax = v3169;

    // 0x142a1ba6e: or rax, qword ptr [rbp - 0x98]
    rax = v2967;

    // 0x142a1ba8a: mov r10, qword ptr [rbp - 0x50]
    r10 = v5078;

    // 0x142a1ba8e: imul rdx, r10
    rdx = t136;

    // 0x142a1ba92: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6557;

    // 0x142a1ba96: or rsi, qword ptr [rbp - 0xe0]
    rsi = v7423;

    // 0x142a1ba9d: or rsi, rax
    rsi = v7425;

    // 0x142a1baa0: imul rsi, r10
    rsi = v7417;

    // 0x142a1baae: imul rax, rsi
    rax = t137;

    // 0x142a1bab2: add rax, rdx
    rax = t138;

    // 0x142a1bab5: imul rsi, rcx
    rsi = t139;

    // 0x142a1bac3: imul rcx, r10
    rcx = t140;

    // 0x142a1bac7: add rcx, rsi
    rcx = t141;

    // 0x142a1bad4: imul r15, r10
    r15 = t142;

    // 0x142a1bad8: add r15, rsi
    r15 = t143;

    // 0x142a1badb: mov r14, qword ptr [rbp - 0x60]
    r14 = v6611;

    // 0x142a1bae3: add rax, rcx
    rax = v7449;

    // 0x142a1bae6: sub r15, rcx
    r15 = v7481;

    // 0x142a1bae9: or r13, r9
    r13 = v7272;

    // 0x142a1baf3: mov r9, r11
    r9 = v6935;

    // 0x142a1baf6: or r9, r13
    r9 = v7511;

    // 0x142a1bb01: add r15, rax
    r15 = v7495;

    // 0x142a1bb0e: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2792;

    // 0x142a1bb19: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2794;

    // 0x142a1bb20: lea rsi, [r12 + rax]
    rsi = v7565;

    // 0x142a1bb32: mov r10, qword ptr [rbp - 8]
    r10 = v6426;

    // 0x142a1bb3a: sub rdx, rcx
    rdx = v7573;

    // 0x142a1bb51: add rcx, rsi
    rcx = v7609;

    // 0x142a1bb62: add rsi, rax
    rsi = v7591;

    // 0x142a1bb65: mov r11, qword ptr [rbp - 0x30]
    r11 = v3186;

    // 0x142a1bb69: imul rsi, r11
    rsi = v7627;

    // 0x142a1bb70: add rax, qword ptr [rbp - 0x10]
    rax = v7591;

    // 0x142a1bb7a: mov r13, r14
    r13 = v7489;

    // 0x142a1bb7d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6557;

    // 0x142a1bb81: or r13, rdi
    r13 = v7675;

    // 0x142a1bb88: sub rax, rdx
    rax = v7657;

    // 0x142a1bb8b: add rcx, rdx
    rcx = v7665;

    // 0x142a1bb9f: add rdx, rax
    rdx = v7714;

    // 0x142a1bba6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7395;

    // 0x142a1bbad: or rcx, qword ptr [rbp - 0xe0]
    rcx = v3065;

    // 0x142a1bbb4: mov r8, qword ptr [rbp - 0x100]
    r8 = v5104;

    // 0x142a1bbbb: sub r8, r12
    r8 = v7746;

    // 0x142a1bbbe: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4911;

    // 0x142a1bbc5: or rdi, rdx
    rdi = v7675;

    // 0x142a1bbc8: or rcx, rdi
    rcx = v7758;

    // 0x142a1bbcb: mov r9, rdi
    r9 = v7758;

    // 0x142a1bbd1: or r9, r14
    r9 = v7774;

    // 0x142a1bbd4: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4954;

    // 0x142a1bbdb: or r9, rdi
    r9 = v7781;

    // 0x142a1bbde: or r9, r10
    r9 = v7790;

    // 0x142a1bbe1: imul r9, r8
    r9 = v7748;

    // 0x142a1bbe5: add r9, r12
    r9 = v7804;

    // 0x142a1bbe8: or rcx, r14
    rcx = v7765;

    // 0x142a1bbeb: or rcx, rdi
    rcx = v7816;

    // 0x142a1bbf8: imul rax, rcx
    rax = v7830;

    // 0x142a1bc0e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5130;

    // 0x142a1bc15: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5502;

    // 0x142a1bc19: sub rsi, rcx
    rsi = t144;

    // 0x142a1bc20: mov r8, rdx
    r8 = v7756;

    // 0x142a1bc31: sub rax, rcx
    rax = t145;

    // 0x142a1bc34: sub rax, rsi
    rax = v7877;

    // 0x142a1bc41: add rdx, rax
    rdx = t146;

    // 0x142a1bc49: add rdx, rsi
    rdx = v7862;

    // 0x142a1bc4c: add rcx, rdx
    rcx = v7850;

    // 0x142a1bc5a: add rdx, rcx
    rdx = v7915;

    // 0x142a1bc67: imul rdi, qword ptr [rbp - 0x50]
    rdi = t147;

    // 0x142a1bc6c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4454;

    // 0x142a1bc73: mov rcx, rsi
    rcx = v7949;

    // 0x142a1bc76: shr rcx, 0x11
    rcx = t148;

    // 0x142a1bc84: and rax, rcx
    rax = t149;

    // 0x142a1bc87: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3425;

    // 0x142a1bc8b: mov r11, qword ptr [rbp - 0x118]
    r11 = v5143;

    // 0x142a1bc92: sub rcx, r11
    rcx = t150;

    // 0x142a1bc9d: add r11, rcx
    r11 = v7971;

    // 0x142a1bca0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4579;

    // 0x142a1bca7: shl ecx, 0xf
    rcx = t151;

    // 0x142a1bcaa: or rax, rcx
    rax = t152;

    // 0x142a1bcad: mov r8, rcx
    r8 = v8007;

    // 0x142a1bcb0: shr rsi, 0x33
    rsi = t153;

    // 0x142a1bcb9: seta cl
    rcx = t154;

    // 0x142a1bcbc: add ecx, esi
    rcx = t155;

    // 0x142a1bcbe: mov rsi, rcx
    rsi = v8048;

    // 0x142a1bcc1: shl rsi, 0x22
    rsi = t156;

    // 0x142a1bcc5: or rsi, rax
    rsi = t157;

    // 0x142a1bcd2: and r10, rsi
    r10 = t158;

    // 0x142a1bcd5: lea r8, [rsi + rdi]
    r8 = t159;

    // 0x142a1bcd9: lea rax, [rdi + rsi]
    rax = t160;

    // 0x142a1bcdd: add rax, 0x10
    rax = t161;

    // 0x142a1bce1: shr rdi, 0x23
    rdi = t162;

    // 0x142a1bce5: shr ecx, 1
    rcx = t163;

    // 0x142a1bce7: add ecx, edi
    rcx = t164;

    // 0x142a1bcf3: and r8, r12
    r8 = t165;

    // 0x142a1bcfb: mov r10, qword ptr [rbp - 0x120]
    r10 = v4575;

    // 0x142a1bd02: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6941;

    // 0x142a1bd0d: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5001;

    // 0x142a1bd18: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5037;

    // 0x142a1bd2a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7718;

    // 0x142a1bd43: seta sil
    rsi = t166;

    // 0x142a1bd47: and rax, r12
    rax = t167;

    // 0x142a1bd4e: adc esi, ecx
    rsi = t168;

    // 0x142a1bd57: shl rsi, 0x23
    rsi = t169;

    // 0x142a1bd5b: sub rax, r11
    rax = t170;

    // 0x142a1bd5e: add rax, rsi
    rax = t171;

    // 0x142a1bd66: add r11, rax
    r11 = v7996;

    // 0x142a1bd69: add rax, qword ptr [rbp - 0x10]
    rax = v7981;

    // 0x142a1bd70: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4893;

    // 0x142a1bd7b: add rax, r11
    rax = v8303;

    // 0x142a1bd8f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2792;

    // 0x142a1bdb5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4439;

    // 0x142a1bdbc: add rcx, rdx
    rcx = t172;

    // 0x142a1bdbf: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3186;

    // 0x142a1bdc6: mov r14, qword ptr [rbp - 8]
    r14 = v6426;

    // 0x142a1bdca: or r13, r14
    r13 = v8388;

    // 0x142a1bdcd: imul r13, rcx
    r13 = v8378;

    // 0x142a1bdd1: add rdx, qword ptr [rbp - 0xb8]
    rdx = t173;

    // 0x142a1bdd8: sub rdx, r13
    rdx = t174;

    // 0x142a1bde0: add r13, rax
    r13 = t175;

    // 0x142a1bded: add rax, r13
    rax = t176;

    // 0x142a1bdf0: add rax, rdx
    rax = v8438;

    // 0x142a1be0c: mov r11, qword ptr [rbp - 0x58]
    r11 = v5052;

    // 0x142a1be10: lea rdx, [r11 + rcx]
    rdx = v8479;

    // 0x142a1be21: imul rax, rsi
    rax = v8485;

    // 0x142a1be25: add rcx, rax
    rcx = v8493;

    // 0x142a1be46: mov rbx, qword ptr [rbp - 0x138]
    rbx = v5091;

    // 0x142a1be4d: mov rdx, rbx
    rdx = v8532;

    // 0x142a1be53: mov r8, rdx
    r8 = v8536;

    // 0x142a1be5c: mov r13, qword ptr [rbp - 0x28]
    r13 = v6557;

    // 0x142a1be60: imul rdi, r13
    rdi = v8524;

    // 0x142a1be74: mov r9, qword ptr [rbp - 0x60]
    r9 = v6611;

    // 0x142a1be7f: sub r8, rcx
    r8 = v8592;

    // 0x142a1be8f: mov r8, qword ptr [rbp - 0x90]
    r8 = v6801;

    // 0x142a1be9c: mov r12, qword ptr [rbp - 0x98]
    r12 = v7511;

    // 0x142a1bea7: sub rdx, rcx
    rdx = v8628;

    // 0x142a1beaa: sub rdx, rsi
    rdx = v8642;

    // 0x142a1beba: add rcx, rax
    rcx = v8568;

    // 0x142a1bebd: add rcx, rsi
    rcx = v8668;

    // 0x142a1bed1: add rax, rdi
    rax = v8686;

    // 0x142a1bee9: add rax, rbx
    rax = v8532;

    // 0x142a1befa: add rdx, rbx
    rdx = v8532;

    // 0x142a1bf18: sub rdx, rcx
    rdx = v8767;

    // 0x142a1bf3b: add rcx, rdx
    rcx = v8799;

    // 0x142a1bf48: add rdx, rcx
    rdx = v8811;

    // 0x142a1bf4b: add rdx, rsi
    rdx = v8813;

    // 0x142a1bf6d: add rdx, rcx
    rdx = v8846;

    // 0x142a1bf77: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6499;

    // 0x142a1bf7b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6680;

    // 0x142a1bf95: mov rsi, rdx
    rsi = v8889;

    // 0x142a1bfa9: add rdx, rcx
    rdx = v8901;

    // 0x142a1bfcb: add rdx, rcx
    rdx = v8938;

    // 0x142a1bfce: imul rdx, qword ptr [rbp - 0x30]
    rdx = v8940;

    // 0x142a1bfe3: imul rsi, r13
    rsi = v8962;

    // 0x142a1bffb: sub rcx, rdi
    rcx = v8974;

    // 0x142a1c00f: sub rcx, r8
    rcx = v8996;

    // 0x142a1c029: add rax, rdi
    rax = v9048;

    // 0x142a1c02c: add rax, r8
    rax = v9056;

    // 0x142a1c02f: add rax, r9
    rax = v9064;

    // 0x142a1c043: mov r12, r10
    r12 = v8141;

    // 0x142a1c04d: pop rbp
    rbp = v2057;

    // 0x1404d6ded: mov rbp, rsp
    rbp = v9113;

    // 0x1404d6df7: mov r9, qword ptr [r12 + 0x88]
    r9 = v7553;

    // 0x1404d6dff: mov r15, qword ptr [r12 + 0x198]
    r15 = v8698;

    // 0x1404d6e3a: mov rdi, rdx
    rdi = v9184;

    // 0x1404d6e3d: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1404d6e68: mov rsi, rax
    rsi = v9223;

    // 0x1404d6e6b: mov r13, rax
    r13 = v9223;

    // 0x1404d6e7e: imul rax, rdx
    rax = v9239;

    // 0x1404d6e8f: mov rcx, r9
    rcx = v9135;

    // 0x1404d6e92: mov rbx, r9
    rbx = v9135;

    // 0x1404d6e99: imul rcx, rdx
    rcx = t177;

    // 0x1404d6e9d: add rcx, qword ptr [r12 + 0x30]
    rcx = t178;

    // 0x1404d6ee2: mov rdx, qword ptr [r12]
    rdx = v8143;

    // 0x1404d6eed: mov rdx, qword ptr [r12 + 8]
    rdx = v7385;

    // 0x1404d6ef6: mov rdx, qword ptr [r12 + 0x48]
    rdx = v8167;

    // 0x1404d6eff: mov rdx, qword ptr [r12 + 0x50]
    rdx = v8180;

    // 0x1404d6f0b: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1404d6f13: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v8204;

    // 0x1404d6f22: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v7808;

    // 0x1404d6f31: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1404d6f40: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1404d6f5e: mov rdx, qword ptr [r12 + 0x150]
    rdx = v7935;

    // 0x1404d6f6d: mov rdx, qword ptr [r12 + 0x158]
    rdx = v8333;

    // 0x1404d6f7c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8446;

    // 0x1404d6f95: mov rax, qword ptr [rdx + rax]
    rax = v2792;

    // 0x1404d6fc2: add rax, rcx
    rax = v9301;

    // 0x1404d6ffa: sub rcx, rdx
    rcx = v9626;

    // 0x1404d700d: add rax, rdx
    rax = v9652;

    // 0x1404d7014: add rax, rsi
    rax = v9660;

    // 0x1404d7045: add rcx, rdx
    rcx = v9682;

    // 0x1404d7080: sub rdx, rsi
    rdx = v9768;

    // 0x1404d7096: add rcx, rsi
    rcx = v9813;

    // 0x1404d70aa: add rdx, r10
    rdx = v9831;

    // 0x1404d70db: mov r12, rcx
    r12 = v9891;

    // 0x1404d716b: imul rax, rbx
    rax = t179;

    // 0x1404d7179: mov rdx, rax
    rdx = v10051;

    // 0x1404d717c: mov r9, rax
    r9 = v10051;

    // 0x1404d717f: xor rdx, rsi
    rdx = t180;

    // 0x1404d7182: imul rdx, rsi
    rdx = t181;

    // 0x1404d7186: mov rcx, rdx
    rcx = v10068;

    // 0x1404d7189: shr rcx, 0x3c
    rcx = t182;

    // 0x1404d718d: mov rax, rdx
    rax = v10068;

    // 0x1404d7190: shr rax, 0x20
    rax = t183;

    // 0x1404d7194: shr rax, cl
    rax = t184;

    // 0x1404d7197: xor rax, rdx
    rax = t185;

    // 0x1404d71a4: mov rdx, r9
    rdx = v10059;

    // 0x1404d71a7: mov r13, r9
    r13 = v10059;

    // 0x1404d71aa: xor r13, rbx
    r13 = t186;

    // 0x1404d71ad: imul r13, rbx
    r13 = t187;

    // 0x1404d71b1: mov rcx, r13
    rcx = v10117;

    // 0x1404d71b4: shr rcx, 0x3c
    rcx = t188;

    // 0x1404d71b8: mov r9, r13
    r9 = v10117;

    // 0x1404d71bb: shr r9, 0x20
    r9 = t189;

    // 0x1404d71bf: shr r9, cl
    r9 = t190;

    // 0x1404d71c2: imul rax, rsi
    rax = t191;

    // 0x1404d71c6: xor r9, r13
    r9 = t192;

    // 0x1404d71c9: imul r9, rbx
    r9 = t193;

    // 0x1404d71cd: xor rax, r9
    rax = t194;

    // 0x1404d71da: mov rbx, rdx
    rbx = v10106;

    // 0x1404d71e4: xor rbx, rsi
    rbx = t195;

    // 0x1404d71e7: imul rbx, rsi
    rbx = t196;

    // 0x1404d71eb: mov rcx, rbx
    rcx = v10190;

    // 0x1404d71ee: shr rcx, 0x3c
    rcx = t197;

    // 0x1404d71f2: mov r13, rbx
    r13 = v10190;

    // 0x1404d71f5: shr r13, 0x20
    r13 = t198;

    // 0x1404d71f9: shr r13, cl
    r13 = t199;

    // 0x1404d7206: xor rdi, rax
    rdi = t200;

    // 0x1404d7210: xor r13, rbx
    r13 = t201;

    // 0x1404d7213: imul r13, rsi
    r13 = t202;

    // 0x1404d7217: xor r13, r9
    r13 = t203;

    // 0x1404d7224: xor rax, r13
    rax = t204;

    // 0x1404d7227: mov r10, rax
    r10 = v10259;

    // 0x1404d723b: xor rdx, rax
    rdx = t205;

    // 0x1404d723e: imul rdx, rax
    rdx = t206;

    // 0x1404d7242: mov rcx, rdx
    rcx = v10288;

    // 0x1404d7245: shr rcx, 0x3c
    rcx = t207;

    // 0x1404d7249: mov rbx, rdx
    rbx = v10288;

    // 0x1404d724c: shr rbx, 0x20
    rbx = t208;

    // 0x1404d7250: shr rbx, cl
    rbx = t209;

    // 0x1404d7253: xor rbx, rdx
    rbx = t210;

    // 0x1404d7256: imul rbx, rax
    rbx = t211;

    // 0x1404d725a: xor rbx, r9
    rbx = t212;

    // 0x1404d7267: xor rax, rbx
    rax = t213;

    // 0x1404d726a: mov rcx, rax
    rcx = v10337;

    // 0x1404d7280: mov rax, qword ptr [rbp - 0x20]
    rax = v9920;

    // 0x1404d728c: mov rax, qword ptr [rbp - 0x18]
    rax = v9958;

    // 0x1404d7298: mov rax, qword ptr [rbp - 0x10]
    rax = v9996;

    // 0x1404d72af: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9339;

    // 0x1404d72b9: mov rax, r10
    rax = v10266;

    // 0x1404d72bc: or rax, rdi
    rax = t214;

    // 0x1404d72bf: or rax, rcx
    rax = t215;

    // 0x1404d72c7: sete al
    rax = t216;

    // 0x1404d7331: mov r11, qword ptr [rbp - 0x80]
    r11 = v9378;

    // 0x1404d7335: mov r8, r11
    r8 = v10592;

    // 0x1404d733f: mov rcx, r8
    rcx = v10603;

    // 0x1404d7346: mov rsi, r8
    rsi = v10603;

    // 0x1404d735a: mov rax, r11
    rax = v10592;

    // 0x1404d7364: mov rcx, rax
    rcx = v10643;

    // 0x1404d736b: mov rdx, rax
    rdx = v10643;

    // 0x1404d738d: mov r8, r11
    r8 = v10592;

    // 0x1404d7397: mov rcx, r8
    rcx = v10705;

    // 0x1404d739e: mov rdi, r8
    rdi = v10705;

    // 0x1404d73bc: mov r8, r11
    r8 = v10592;

    // 0x1404d73c6: mov rcx, r8
    rcx = v10763;

    // 0x1404d73cd: mov rbx, r8
    rbx = v10763;

    // 0x1404d7402: mov r8, qword ptr [rbp - 0x40]
    r8 = v10368;

    // 0x1404d7406: mov r8, qword ptr [r8 + rax]
    r8 = v2792;

    // 0x1404d740e: mov r8, qword ptr [rbp - 0x20]
    r8 = v10385;

    // 0x1404d7412: mov r8, qword ptr [r8 + rax]
    r8 = v2792;

    // 0x1404d741d: mov r8, qword ptr [rbp - 0x18]
    r8 = v10402;

    // 0x1404d7421: mov r8, qword ptr [r8 + rax]
    r8 = v2792;

    // 0x1404d742c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10491;

    // 0x1404d7430: mov r8, qword ptr [rbp - 0x50]
    r8 = v10453;

    // 0x1404d7434: or rbx, r8
    rbx = v10877;

    // 0x1404d743e: mov r14, rbx
    r14 = v10879;

    // 0x1404d7465: mov r14, qword ptr [rbp - 0x10]
    r14 = v10419;

    // 0x1404d7469: mov r14, qword ptr [r14 + rax]
    r14 = v2792;

    // 0x1404d746d: add r14, rbx
    r14 = v10940;

    // 0x1404d7474: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10434;

    // 0x1404d7478: mov rbx, qword ptr [rbx + rax]
    rbx = v2792;

    // 0x1404d7480: mov r14, qword ptr [rbp - 0x60]
    r14 = v9165;

    // 0x1404d7488: mov rbx, qword ptr [r13 + rax]
    rbx = v2792;

    // 0x1404d7491: mov rbx, rax
    rbx = v10828;

    // 0x1404d749c: mov r13, r14
    r13 = v10976;

    // 0x1404d74e3: add rax, r12
    rax = v11064;

    // 0x1404d74f1: mov r14, r8
    r14 = v10877;

    // 0x1404d74f4: sub r12, rax
    r12 = v11064;

    // 0x1404d74fe: mov rax, qword ptr [r10 + rbx]
    rax = v2792;

    // 0x1404d753c: mov rcx, r11
    rcx = v11190;

    // 0x1404d7543: mov r8, r11
    r8 = v11190;

    // 0x1404d756e: mov rsi, rax
    rsi = v11251;

    // 0x1404d7582: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10106;

    // 0x1404d7589: xor rdx, rax
    rdx = t217;

    // 0x1404d758c: imul rdx, rax
    rdx = t218;

    // 0x1404d7590: mov rcx, rdx
    rcx = v11282;

    // 0x1404d7593: shr rcx, 0x3c
    rcx = t219;

    // 0x1404d7597: mov rdi, rdx
    rdi = v11282;

    // 0x1404d759a: shr rdi, 0x20
    rdi = t220;

    // 0x1404d759e: shr rdi, cl
    rdi = t221;

    // 0x1404d75a1: xor rdi, rdx
    rdi = t222;

    // 0x1404d75a4: imul rdi, rax
    rdi = t223;

    // 0x1404d75a8: xor rdi, r9
    rdi = t224;

    // 0x1404d75ab: mov rcx, rdi
    rcx = v11322;

    // 0x1404d75c3: sub rax, r10
    rax = v11346;

    // 0x1404d75ca: add rax, r10
    rax = v11342;

    // 0x1404d75cd: sub rcx, rax
    rcx = v11329;

    // 0x1404d75da: add r11, rcx
    r11 = t225;

    // 0x1404d75e7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9512;

    // 0x1404d75eb: mov rsi, rdi
    rsi = v11388;

    // 0x1404d75f5: mov rcx, rsi
    rcx = v11399;

    // 0x1404d75fc: mov r10, rsi
    r10 = v11399;

    // 0x1404d760b: add r11, rax
    r11 = v11360;

    // 0x1404d761f: mov rsi, rdi
    rsi = v11388;

    // 0x1404d7629: mov rcx, rsi
    rcx = v11462;

    // 0x1404d7630: mov rax, rsi
    rax = v11462;

    // 0x1404d764e: mov rsi, rdi
    rsi = v11388;

    // 0x1404d7651: mov r9, rdi
    r9 = v11388;

    // 0x1404d765b: mov rcx, rsi
    rcx = v11522;

    // 0x1404d7662: mov r8, rsi
    r8 = v11522;

    // 0x1404d769b: mov r8, r15
    r8 = v9137;

    // 0x1404d76a5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9186;

    // 0x1404d76b6: sub r14, r11
    r14 = v11624;

    // 0x1404d76db: mov rbx, r9
    rbx = v11513;

    // 0x1404d76de: mov rsi, r9
    rsi = v11513;

    // 0x1404d76e8: mov rcx, rsi
    rcx = v11684;

    // 0x1404d76ef: mov r9, rsi
    r9 = v11684;

    // 0x1404d771f: mov rdi, rax
    rdi = v11765;

    // 0x1404d772c: mov r9, rbx
    r9 = v11673;

    // 0x1404d7736: mov rcx, r9
    rcx = v11780;

    // 0x1404d773d: mov rax, r9
    rax = v11780;

    // 0x1404d774c: mov r12, rdi
    r12 = v11811;

    // 0x1404d775d: sub rax, r11
    rax = v11842;

    // 0x1404d7760: sub rax, r14
    rax = v11849;

    // 0x1404d776d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10832;

    // 0x1404d7771: mov r9, rdi
    r9 = v11867;

    // 0x1404d777b: mov rcx, r9
    rcx = v11878;

    // 0x1404d7782: mov rdx, r9
    rdx = v11878;

    // 0x1404d77aa: mov r9, rdi
    r9 = v11867;

    // 0x1404d77ad: mov rax, rdi
    rax = v11867;

    // 0x1404d77b7: mov rcx, r9
    rcx = v11941;

    // 0x1404d77be: mov rdi, r9
    rdi = v11941;

    // 0x1404d77e9: mov rsi, rax
    rsi = v11932;

    // 0x1404d77ec: mov r15, rax
    r15 = v11932;

    // 0x1404d77f6: mov rcx, rsi
    rcx = v12010;

    // 0x1404d77fd: mov r9, rsi
    r9 = v12010;

    // 0x1404d782c: add rdx, r11
    rdx = v11432;

    // 0x1404d7839: sub rsi, rdx
    rsi = v12089;

    // 0x1404d7858: mov rax, r15
    rax = v12001;

    // 0x1404d785b: mov r12, r15
    r12 = v12001;

    // 0x1404d7865: mov rcx, rax
    rcx = v12138;

    // 0x1404d786c: mov r15, rax
    r15 = v12138;

    // 0x1404d7895: mov r15, rcx
    r15 = v12209;

    // 0x1404d78a2: mov rax, r12
    rax = v12129;

    // 0x1404d78ac: mov rcx, rax
    rcx = v12224;

    // 0x1404d78b3: mov r12, qword ptr [rbp - 0x110]
    r12 = v9098;

    // 0x1404d78ba: mov r9, rax
    r9 = v12224;

    // 0x1404d78d8: sub r9, r11
    r9 = v12275;

    // 0x1404d78db: sub r9, r14
    r9 = v12293;

    // 0x1404d78de: sub r9, r10
    r9 = v12301;

    // 0x1404d78e1: sub r9, rsi
    r9 = v12309;

    // 0x1404d78f1: add rdx, qword ptr [rbp - 0xa8]
    rdx = v9352;

    // 0x1404d78f8: add rdx, rsi
    rdx = v12335;

    // 0x1404d7913: add rax, rcx
    rax = v12353;

    // 0x1404d7927: imul rax, qword ptr [rbp - 0xa0]
    rax = t226;

    // 0x1404d7936: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9484;

    // 0x1404d793d: sub rax, rcx
    rax = t227;

    // 0x1404d7940: mov r8, qword ptr [rbp - 0x50]
    r8 = v10453;

    // 0x1404d7948: add rax, rcx
    rax = v12419;

    // 0x1404d794b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9365;

    // 0x1404d794f: sub rsi, rax
    rsi = t228;

    // 0x1404d7952: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10491;

    // 0x1404d7956: mov rcx, rdx
    rcx = v12453;

    // 0x1404d795d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9512;

    // 0x1404d7961: sub rdi, rax
    rdi = t229;

    // 0x1404d7964: add rax, rcx
    rax = v12435;

    // 0x1404d7967: sub rdi, rcx
    rdi = v12463;

    // 0x1404d796a: sub rsi, rcx
    rsi = v12445;

    // 0x1404d796d: mov rcx, rdi
    rcx = v12479;

    // 0x1404d7970: mov r9, qword ptr [rbp - 0x38]
    r9 = v11634;

    // 0x1404d7978: add rax, rcx
    rax = v12471;

    // 0x1404d797b: mov rdi, rcx
    rdi = v12499;

    // 0x1404d797e: mov rcx, rsi
    rcx = v12487;

    // 0x1404d7981: sub rcx, rdi
    rcx = v12513;

    // 0x1404d7984: mov rsi, qword ptr [rbp - 0x58]
    rsi = v12099;

    // 0x1404d7988: or rsi, r15
    rsi = v12257;

    // 0x1404d798b: mov rdi, rsi
    rdi = v12525;

    // 0x1404d798e: mov r13, rsi
    r13 = v12525;

    // 0x1404d7991: mov r14, qword ptr [rbp - 0x40]
    r14 = v11811;

    // 0x1404d7995: or rdi, r14
    rdi = v12536;

    // 0x1404d79a0: add rcx, rax
    rcx = v12503;

    // 0x1404d79bb: or r10, r9
    r10 = v12603;

    // 0x1404d79be: or r10, rdx
    r10 = v12610;

    // 0x1404d79c1: mov rdi, rdx
    rdi = v12453;

    // 0x1404d79c4: or r10, rsi
    r10 = v12617;

    // 0x1404d79c7: or r10, r14
    r10 = v12626;

    // 0x1404d79ca: imul r10, qword ptr [rbp - 0x178]
    r10 = v9280;

    // 0x1404d79d2: add r10, qword ptr [rbp - 0x88]
    r10 = t230;

    // 0x1404d79d9: mov rax, qword ptr [rbp - 0x80]
    rax = v9378;

    // 0x1404d79dd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10963;

    // 0x1404d79e8: add rcx, rax
    rcx = v12652;

    // 0x1404d79f9: mov rax, qword ptr [rbp - 0x170]
    rax = v9391;

    // 0x1404d7a00: imul rcx, rax
    rcx = t231;

    // 0x1404d7a0e: imul rdx, rax
    rdx = t232;

    // 0x1404d7a12: mov rax, qword ptr [rbp - 0xe0]
    rax = v11097;

    // 0x1404d7a19: add rcx, rax
    rcx = t233;

    // 0x1404d7a1c: add rdx, rax
    rdx = t234;

    // 0x1404d7a1f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v11080;

    // 0x1404d7a26: add rsi, qword ptr [rbp - 0xf8]
    rsi = v11020;

    // 0x1404d7a31: mov r11, rdi
    r11 = v12624;

    // 0x1404d7a34: sub rdx, rcx
    rdx = v12711;

    // 0x1404d7a37: mov rax, qword ptr [rbp - 0xf0]
    rax = v11118;

    // 0x1404d7a3e: sub rax, rcx
    rax = v12743;

    // 0x1404d7a41: add rsi, rcx
    rsi = v12721;

    // 0x1404d7a44: or r14, r9
    r14 = v12497;

    // 0x1404d7a4b: sub rax, rdx
    rax = v12745;

    // 0x1404d7a4e: add rsi, rdx
    rsi = v12753;

    // 0x1404d7a62: add rcx, rax
    rcx = v12790;

    // 0x1404d7a6f: mov rsi, qword ptr [rbp - 0x100]
    rsi = v10899;

    // 0x1404d7a84: mov rax, qword ptr [rbp - 0x68]
    rax = v9135;

    // 0x1404d7a88: mov rdx, rax
    rdx = v12820;

    // 0x1404d7a8b: imul rdx, rdi
    rdx = t235;

    // 0x1404d7a8f: add rdx, qword ptr [rbp - 0x108]
    rdx = v12824;

    // 0x1404d7a96: add rsi, rax
    rsi = v12820;

    // 0x1404d7a9d: add rsi, rdx
    rsi = v12836;

    // 0x1404d7aa0: add rdx, rax
    rdx = v12820;

    // 0x1404d7aa3: mov r9, rax
    r9 = v12820;

    // 0x1404d7aa6: mov rax, qword ptr [rbp - 0x18]
    rax = v10942;

    // 0x1404d7aaa: sub rax, rdx
    rax = t236;

    // 0x1404d7ab1: add rax, rsi
    rax = v12848;

    // 0x1404d7ab8: mov rdx, r8
    rdx = v12429;

    // 0x1404d7abb: mov rax, qword ptr [rbp - 0x98]
    rax = v9406;

    // 0x1404d7ae2: add r8, rax
    r8 = v12901;

    // 0x1404d7af3: add rdx, rsi
    rdx = v12915;

    // 0x1404d7afa: add r8, rdx
    r8 = v12941;

    // 0x1404d7afd: sub rsi, rdx
    rsi = v12915;

    // 0x1404d7b00: mov rdx, r14
    rdx = v12761;

    // 0x1404d7b07: add r8, rdx
    r8 = v12963;

    // 0x1404d7b0a: add rdx, rax
    rdx = v12901;

    // 0x1404d7b17: imul r11, r9
    r11 = t237;

    // 0x1404d7b1b: add r11, rsi
    r11 = v12985;

    // 0x1404d7b1e: sub r11, rdx
    r11 = v12989;

    // 0x1404d7b25: add r11, r8
    r11 = v12967;

    // 0x1404d7b28: mov rax, qword ptr [rbp - 0x180]
    rax = v9419;

    // 0x1404d7b2f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10982;

    // 0x1404d7b33: sub rdx, rax
    rdx = t238;

    // 0x1404d7b3a: add rdx, rax
    rdx = v13017;

    // 0x1404d7b41: mov al, byte ptr [rbp - 3]
    rax = t239;

    // 0x1404d7b46: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v11747;

    // 0x1404d7b5e: or rdx, r13
    rdx = v13086;

    // 0x1404d7b6b: imul r8, rdx
    r8 = v13095;

    // 0x1404d7b7c: imul rsi, qword ptr [rbp - 0x188]
    rsi = v9432;

    // 0x1404d7b84: mov rdx, r14
    rdx = v12761;

    // 0x1404d7b87: mov r15, qword ptr [rbp - 0x190]
    r15 = v9445;

    // 0x1404d7bae: mov rax, qword ptr [rbp - 0x118]
    rax = v10847;

    // 0x1404d7bb5: sub rax, r15
    rax = t240;

    // 0x1404d7bb8: add r8, rax
    r8 = v13137;

    // 0x1404d7bbb: add r9, r15
    r9 = v13117;

    // 0x1404d7bc2: add r8, r9
    r8 = v13153;

    // 0x1404d7bc5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10453;

    // 0x1404d7bc9: mov rbx, qword ptr [rbp - 0x198]
    rbx = v9458;

    // 0x1404d7be2: add r9, rbx
    r9 = v13175;

    // 0x1404d7c01: add rax, rbx
    rax = v13203;

    // 0x1404d7c09: add r9, rax
    r9 = v13215;

    // 0x1404d7c0c: sub rbx, rax
    rbx = v13203;

    // 0x1404d7c0f: mov rax, qword ptr [rbp - 0x30]
    rax = v12538;

    // 0x1404d7c13: or rax, qword ptr [rbp - 0x38]
    rax = v11634;

    // 0x1404d7c1b: add rbx, r9
    rbx = v13219;

    // 0x1404d7c1e: mov rax, qword ptr [rbp - 0x158]
    rax = v10337;

    // 0x1404d7c25: or rax, qword ptr [rbp - 0x160]
    rax = t241;

    // 0x1404d7c2c: or rax, qword ptr [rbp - 0x168]
    rax = t242;

    // 0x1404d7c33: mov rax, qword ptr [rbp - 0x120]
    rax = v11001;

    // 0x1404d7c41: mov rdx, qword ptr [rax + rdx]
    rdx = v2792;

    // 0x1404d7c45: mov rax, qword ptr [rbp - 0x48]
    rax = v12376;

    // 0x1404d7c4d: mov rax, qword ptr [rbp - 0x70]
    rax = v12560;

    // 0x1404d7c5b: mov rax, qword ptr [rbp - 0x10]
    rax = v12668;

    // 0x1404d7c69: mov rax, qword ptr [rbp - 0x18]
    rax = v12880;

    // 0x1404d7c7d: mov rax, qword ptr [rbp - 0x20]
    rax = v13033;

    // 0x1404d7ca1: setne al
    rax = t243;

    // 0x1404d7ca4: or al, byte ptr [rbp - 1]
    rax = t244;

    // 0x1404d7ca7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12590;

    // 0x1404d7cab: and cl, al
    rcx = t245;

    // 0x1404d7cad: movzx eax, cl
    rax = t246;

    // 0x1404d7cb0: or rax, r14
    rax = v13429;

    // 0x1404d7cb3: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9471;

    // 0x1404d7cba: imul rax, r8
    rax = t247;

    // 0x1404d7ccc: imul rsi, rax
    rsi = t248;

    // 0x1404d7cd0: add rsi, qword ptr [rbp - 0xb8]
    rsi = t249;

    // 0x1404d7cd7: imul r8, rcx
    r8 = t250;

    // 0x1404d7cdb: add r8, qword ptr [rbp - 0x78]
    r8 = t251;

    // 0x1404d7ce9: imul rax, rcx
    rax = t252;

    // 0x1404d7ced: add rax, r8
    rax = t253;

    // 0x1404d7cf4: add rax, rsi
    rax = v13452;

    // 0x1404d7cff: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10879;

    // 0x1404d7d06: mov r9, qword ptr [rbp - 0x90]
    r9 = v9484;

    // 0x1404d7d1f: mov rsi, rcx
    rsi = v13513;

    // 0x1404d7d3a: imul rsi, r9
    rsi = t254;

    // 0x1404d7d3e: add rsi, rcx
    rsi = v13533;

    // 0x1404d7d45: add rax, r9
    rax = v13511;

    // 0x1404d7d48: mov r8, qword ptr [rbp - 0x140]
    r8 = v10862;

    // 0x1404d7d4f: sub r8, r9
    r8 = t255;

    // 0x1404d7d52: add r8, rcx
    r8 = v13559;

    // 0x1404d7d55: add rax, rsi
    rax = v13549;

    // 0x1404d7d58: sub r8, rsi
    r8 = v13567;

    // 0x1404d7d5f: add r8, rax
    r8 = v13575;

    // 0x1404d7d74: mov r8, qword ptr [rbp - 0x130]
    r8 = v11047;

    // 0x1404d7d7b: mov rsi, r8
    rsi = v13616;

    // 0x1404d7d81: lea rax, [r15 + r8]
    rax = v13117;

    // 0x1404d7d85: and rax, rcx
    rax = t256;

    // 0x1404d7d92: mov r10, qword ptr [rbp - 0xd8]
    r10 = v9137;

    // 0x1404d7d9c: shr r15, 0x24
    r15 = t257;

    // 0x1404d7da7: adc r8d, r15d
    r8 = t258;

    // 0x1404d7daa: shl r8, 0x24
    r8 = t259;

    // 0x1404d7dbb: add rax, rsi
    rax = t260;

    // 0x1404d7dbe: add rax, r8
    rax = t261;

    // 0x1404d7dc4: imul rdi, qword ptr [rbp - 0x68]
    rdi = t262;

    // 0x1404d7dd3: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v9497;

    // 0x1404d7dda: imul r8, r9
    r8 = t263;

    // 0x1404d7dde: add r8, rsi
    r8 = t264;

    // 0x1404d7de1: add rdi, rsi
    rdi = t265;

    // 0x1404d7de4: add rsi, r9
    rsi = t266;

    // 0x1404d7de7: mov r11, qword ptr [rbp - 0x50]
    r11 = v10453;

    // 0x1404d7def: sub r8, rax
    r8 = v13730;

    // 0x1404d7df2: mov r9, qword ptr [rbp - 0x28]
    r9 = v10491;

    // 0x1404d7dfa: sub rdi, rax
    rdi = v13738;

    // 0x1404d7dfd: sub rdi, r8
    rdi = v13774;

    // 0x1404d7e00: mov rbx, qword ptr [rbp - 0x38]
    rbx = v11634;

    // 0x1404d7e08: sub rsi, rax
    rsi = v13746;

    // 0x1404d7e0b: sub rsi, r8
    rsi = v13796;

    // 0x1404d7e0e: sub rsi, rdi
    rsi = v13804;

    // 0x1404d7e16: add rax, rcx
    rax = v13640;

    // 0x1404d7e19: add rax, r8
    rax = v13824;

    // 0x1404d7e1c: add rax, rdi
    rax = v13832;

    // 0x1404d7e2c: add rcx, rsi
    rcx = v13850;

    // 0x1404d7e37: mov rcx, qword ptr [rbp - 0x150]
    rcx = v11137;

    // 0x1404d7e3e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v11322;

    // 0x1404d7e45: sub rsi, rcx
    rsi = t267;

    // 0x1404d7e52: add rax, rsi
    rax = t268;

    // 0x1404d7e59: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9352;

    // 0x1404d7e63: add rcx, rax
    rcx = v13905;

    // 0x1404d7e69: mov r8, rcx
    r8 = v13913;

    // 0x1404d7e8a: add rcx, rax
    rcx = v13943;

    // 0x1404d7ecd: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v9404;

    // 0x1404d7ee4: add rcx, rax
    rcx = v14030;

    // 0x1404d7ef9: mov rcx, qword ptr [rbp - 0x148]
    rcx = v11251;

    // 0x1404d7f1c: add rcx, rdx
    rcx = v14071;

    // 0x1404d7f23: sub rdx, rcx
    rdx = v14067;

    // 0x1404d7f30: add rsi, rdx
    rsi = v14093;

    // 0x1404d7f37: sub rdx, rsi
    rdx = v14085;

    // 0x1404d7f44: add rdi, rdx
    rdi = v14115;

    // 0x1404d7f4b: sub rdx, rdi
    rdx = v14107;

    // 0x1404d7f58: add r8, rdx
    r8 = v14137;

    // 0x1404d7f60: sub rdx, r8
    rdx = v14129;

    // 0x1404d7f6d: add r9, rdx
    r9 = v14159;

    // 0x1404d7f74: add rax, r10
    rax = v14018;

    // 0x1404d7f77: add rax, rcx
    rax = v14173;

    // 0x1404d7f7a: add rax, rsi
    rax = v14181;

    // 0x1404d7f7d: add rax, rdi
    rax = v14189;

    // 0x1404d7f80: add rax, r8
    rax = v14197;

    // 0x1404d7f83: add rax, r9
    rax = v14205;

    // 0x1404d7f9e: pop rbp
    rbp = v9108;

    // 0x140412469: mov rsp, r12
    rsp = v12237;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13291;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12644;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13315;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12802;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13339;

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
    rax = v13009;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13363;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13111;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7846;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13165;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13248;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13490;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13595;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13858;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14321;

    // 0x1401b0888: mov rdi, rcx
    rdi = v14265;

    // 0x1401b0895: mov rdx, rcx
    rdx = v14265;

    // 0x1401b0898: imul rdx, rax
    rdx = t269;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14395;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t270;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14395;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t271;

    // 0x1401b08aa: shr rbx, cl
    rbx = t272;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t273;

    // 0x1401b08b0: imul rbx, rax
    rbx = t274;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t275;

    // 0x1401b08c1: imul rax, rbx
    rax = t276;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t277;

    // 0x1401b08d2: xor rcx, rax
    rcx = t278;

    // 0x1401b08df: imul rax, rbx
    rax = t279;

    // 0x1401b08ed: xor r8, rax
    r8 = t280;

    // 0x1401b08fa: imul rax, rbx
    rax = t281;

    // 0x1401b0905: sub r9, rax
    r9 = t282;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t283;
    *(uint8_t*)0x7fff001fee4e = t284;
    *(uint8_t*)0x7fff001fee4d = t285;
    *(uint8_t*)0x7fff001fee4c = t286;
    *(uint8_t*)0x7fff001fee4b = t287;
    *(uint8_t*)0x7fff001fee4a = t288;
    *(uint8_t*)0x7fff001fee49 = t289;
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
    *(uint8_t*)0x7fff001fee77 = t290;
    *(uint8_t*)0x7fff001fee76 = t291;
    *(uint8_t*)0x7fff001fee75 = t292;
    *(uint8_t*)0x7fff001fee74 = t293;
    *(uint8_t*)0x7fff001fee73 = t294;
    *(uint8_t*)0x7fff001fee72 = t295;
    *(uint8_t*)0x7fff001fee71 = t296;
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
    *(uint8_t*)0x7fff001fee97 = t297;
    *(uint8_t*)0x7fff001fee96 = t298;
    *(uint8_t*)0x7fff001fee95 = t299;
    *(uint8_t*)0x7fff001fee94 = t300;
    *(uint8_t*)0x7fff001fee93 = t301;
    *(uint8_t*)0x7fff001fee92 = t302;
    *(uint8_t*)0x7fff001fee91 = t303;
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
    *(uint8_t*)0x7fff001feecf = t304;
    *(uint8_t*)0x7fff001feece = t305;
    *(uint8_t*)0x7fff001feecd = t306;
    *(uint8_t*)0x7fff001feecc = t307;
    *(uint8_t*)0x7fff001feecb = t308;
    *(uint8_t*)0x7fff001feeca = t309;
    *(uint8_t*)0x7fff001feec9 = t310;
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
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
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
    *(uint8_t*)0x7fff001fef2f = t318;
    *(uint8_t*)0x7fff001fef2e = t319;
    *(uint8_t*)0x7fff001fef2d = t320;
    *(uint8_t*)0x7fff001fef2c = t321;
    *(uint8_t*)0x7fff001fef2b = t322;
    *(uint8_t*)0x7fff001fef2a = t323;
    *(uint8_t*)0x7fff001fef29 = t324;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t325;
    *(uint8_t*)0x7fff001fef3e = t326;
    *(uint8_t*)0x7fff001fef3d = t327;
    *(uint8_t*)0x7fff001fef3c = t328;
    *(uint8_t*)0x7fff001fef3b = t329;
    *(uint8_t*)0x7fff001fef3a = t330;
    *(uint8_t*)0x7fff001fef39 = t331;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t332;
    *(uint8_t*)0x7fff001fef46 = t333;
    *(uint8_t*)0x7fff001fef45 = t334;
    *(uint8_t*)0x7fff001fef44 = t335;
    *(uint8_t*)0x7fff001fef43 = t336;
    *(uint8_t*)0x7fff001fef42 = t337;
    *(uint8_t*)0x7fff001fef41 = t338;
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
    *(uint8_t*)0x7fff001fef67 = t339;
    *(uint8_t*)0x7fff001fef66 = t340;
    *(uint8_t*)0x7fff001fef65 = t341;
    *(uint8_t*)0x7fff001fef64 = t342;
    *(uint8_t*)0x7fff001fef63 = t343;
    *(uint8_t*)0x7fff001fef62 = t344;
    *(uint8_t*)0x7fff001fef61 = t345;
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
    *(uint8_t*)0x7fff001fef97 = t346;
    *(uint8_t*)0x7fff001fef96 = t347;
    *(uint8_t*)0x7fff001fef95 = t348;
    *(uint8_t*)0x7fff001fef94 = t349;
    *(uint8_t*)0x7fff001fef93 = t350;
    *(uint8_t*)0x7fff001fef92 = t351;
    *(uint8_t*)0x7fff001fef91 = t352;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t353;
    *(uint8_t*)0x7fff001fef9e = t354;
    *(uint8_t*)0x7fff001fef9d = t355;
    *(uint8_t*)0x7fff001fef9c = t356;
    *(uint8_t*)0x7fff001fef9b = t357;
    *(uint8_t*)0x7fff001fef9a = t358;
    *(uint8_t*)0x7fff001fef99 = t359;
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
    *(uint8_t*)0x7fff001fefb7 = t360;
    *(uint8_t*)0x7fff001fefb6 = t361;
    *(uint8_t*)0x7fff001fefb5 = t362;
    *(uint8_t*)0x7fff001fefb4 = t363;
    *(uint8_t*)0x7fff001fefb3 = t364;
    *(uint8_t*)0x7fff001fefb2 = t365;
    *(uint8_t*)0x7fff001fefb1 = t366;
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

    // 0x1403f3a64: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140065bf3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140065c04: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a1ac6f: push rbp
    *(uint8_t*)0x7fff001fee37 = t339;
    *(uint8_t*)0x7fff001fee36 = t340;
    *(uint8_t*)0x7fff001fee35 = t341;
    *(uint8_t*)0x7fff001fee34 = t342;
    *(uint8_t*)0x7fff001fee33 = t343;
    *(uint8_t*)0x7fff001fee32 = t344;
    *(uint8_t*)0x7fff001fee31 = t345;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a1acac: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2809;

    // 0x142a1ad2d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2967;

    // 0x142a1ad63: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2929;

    // 0x142a1ad79: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3065;

    // 0x142a1adc3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a1adca: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3169;

    // 0x142a1addb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3186;

    // 0x142a1adf4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3082cf0432427d1;

    // 0x142a1ae07: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3082cf0432427d2;

    // 0x142a1ae0d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3246;

    // 0x142a1ae1b: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x142a1ae28: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3280;

    // 0x142a1ae40: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3325;

    // 0x142a1ae47: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3340;

    // 0x142a1ae4b: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x142a1ae5c: mov dword ptr [rbp - 0xcc], eax
    *(uint32_t*)0x7fff001fed64 = 0x8b6d97a;

    // 0x142a1ae6e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xff8e860bfa3ff688;

    // 0x142a1aefa: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3425;

    // 0x142a1af23: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3521;

    // 0x142a1af78: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a1af88: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3718;

    // 0x142a1affc: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3858;

    // 0x142a1b006: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3876;

    // 0x142a1b014: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x142a1b03d: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3827;

    // 0x142a1b053: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3978;

    // 0x142a1b05a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3996;

    // 0x142a1b09b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xddb39677168243d5;

    // 0x142a1b0a1: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4091;

    // 0x142a1b0a8: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4104;

    // 0x142a1b197: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v3413;

    // 0x142a1b1a7: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4398;

    // 0x142a1b1c0: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t367;
    *(uint8_t*)0x7fff001fecf6 = t368;
    *(uint8_t*)0x7fff001fecf5 = t369;
    *(uint8_t*)0x7fff001fecf4 = t370;
    *(uint8_t*)0x7fff001fecf3 = t371;
    *(uint8_t*)0x7fff001fecf2 = t372;
    *(uint8_t*)0x7fff001fecf1 = t373;
    *(uint64_t*)0x7fff001fecf0 = v4439;

    // 0x142a1b1df: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t374;
    *(uint8_t*)0x7fff001fed7e = t375;
    *(uint8_t*)0x7fff001fed7d = t376;
    *(uint8_t*)0x7fff001fed7c = t377;
    *(uint8_t*)0x7fff001fed7b = t378;
    *(uint8_t*)0x7fff001fed7a = t379;
    *(uint8_t*)0x7fff001fed79 = t380;
    *(uint64_t*)0x7fff001fed78 = v4454;

    // 0x142a1b1ef: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t381;

    // 0x142a1b1fa: and edx, esi
    *(bytes<0>*)<sym> = t382;

    // 0x142a1b1fc: cmp edx, ecx
    *(bytes<0>*)<sym> = t383;

    // 0x142a1b202: dec eax
    *(bytes<0>*)<sym> = t384;

    // 0x142a1b204: shr eax, 0xb
    *(bytes<0>*)<sym> = t385;

    // 0x142a1b207: and eax, 1
    *(bytes<0>*)<sym> = t386;

    // 0x142a1b20e: mov ebx, r8d
    *(bytes<0>*)<sym> = t387;

    // 0x142a1b286: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t388;
    *(uint8_t*)0x7fff001fed5e = t389;
    *(uint8_t*)0x7fff001fed5d = t390;
    *(uint8_t*)0x7fff001fed5c = t391;
    *(uint8_t*)0x7fff001fed5b = t392;
    *(uint8_t*)0x7fff001fed5a = t393;
    *(uint8_t*)0x7fff001fed59 = t394;
    *(uint64_t*)0x7fff001fed58 = v4579;

    // 0x142a1b30f: mov ecx, r8d
    *(bytes<0>*)<sym> = t387;

    // 0x142a1b319: movzx eax, cl
    *(bytes<0>*)<sym> = t395;
    *(bytes<0>*)<sym> = t396;

    // 0x142a1b31f: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4893;

    // 0x142a1b32a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4911;

    // 0x142a1b347: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4954;

    // 0x142a1b37f: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v5001;

    // 0x142a1b393: mov qword ptr [rbp - 0x120], r11
    *(uint64_t*)0x7fff001fed10 = v4575;

    // 0x142a1b39f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t397;
    *(uint8_t*)0x7fff001fed0e = t398;
    *(uint8_t*)0x7fff001fed0d = t399;
    *(uint8_t*)0x7fff001fed0c = t400;
    *(uint8_t*)0x7fff001fed0b = t401;
    *(uint8_t*)0x7fff001fed0a = t402;
    *(uint8_t*)0x7fff001fed09 = t403;
    *(uint64_t*)0x7fff001fed08 = v5037;

    // 0x142a1b3a9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5052;

    // 0x142a1b3b1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t404;
    *(uint8_t*)0x7fff001fed3e = t405;
    *(uint8_t*)0x7fff001fed3d = t406;
    *(uint8_t*)0x7fff001fed3c = t407;
    *(uint8_t*)0x7fff001fed3b = t408;
    *(uint8_t*)0x7fff001fed3a = t409;
    *(uint8_t*)0x7fff001fed39 = t410;
    *(uint64_t*)0x7fff001fed38 = v5065;

    // 0x142a1b3bf: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t411;
    *(uint8_t*)0x7fff001fede6 = t412;
    *(uint8_t*)0x7fff001fede5 = t413;
    *(uint8_t*)0x7fff001fede4 = t414;
    *(uint8_t*)0x7fff001fede3 = t415;
    *(uint8_t*)0x7fff001fede2 = t416;
    *(uint8_t*)0x7fff001fede1 = t417;
    *(uint64_t*)0x7fff001fede0 = v5078;

    // 0x142a1b3ca: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v5091;

    // 0x142a1b3d8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t418;
    *(uint8_t*)0x7fff001fed36 = t419;
    *(uint8_t*)0x7fff001fed35 = t420;
    *(uint8_t*)0x7fff001fed34 = t421;
    *(uint8_t*)0x7fff001fed33 = t422;
    *(uint8_t*)0x7fff001fed32 = t423;
    *(uint8_t*)0x7fff001fed31 = t424;
    *(uint64_t*)0x7fff001fed30 = v5104;

    // 0x142a1b3e6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5117;

    // 0x142a1b3f1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t425;
    *(uint8_t*)0x7fff001fed2e = t426;
    *(uint8_t*)0x7fff001fed2d = t427;
    *(uint8_t*)0x7fff001fed2c = t428;
    *(uint8_t*)0x7fff001fed2b = t429;
    *(uint8_t*)0x7fff001fed2a = t430;
    *(uint8_t*)0x7fff001fed29 = t431;
    *(uint64_t*)0x7fff001fed28 = v5130;

    // 0x142a1b3ff: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t432;
    *(uint8_t*)0x7fff001fed1e = t433;
    *(uint8_t*)0x7fff001fed1d = t434;
    *(uint8_t*)0x7fff001fed1c = t435;
    *(uint8_t*)0x7fff001fed1b = t436;
    *(uint8_t*)0x7fff001fed1a = t437;
    *(uint8_t*)0x7fff001fed19 = t438;
    *(uint64_t*)0x7fff001fed18 = v5143;

    // 0x142a1b48a: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fece0 = v5267;

    // 0x142a1b4d3: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fece0 = v5367;

    // 0x142a1b542: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5502;

    // 0x142a1b55c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5547;

    // 0x142a1b564: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5566;

    // 0x142a1b5ac: cmp ax, si
    *(bytes<0>*)<sym> = 0xa0;

    // 0x142a1b5b3: cmp si, dx
    *(bytes<0>*)<sym> = 0xfdb0;

    // 0x142a1b5f5: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x3fd;

    // 0x142a1b608: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0xfffd;

    // 0x142a1b613: cmp r11w, r15w
    *(bytes<0>*)<sym> = 0xfe92;

    // 0x142a1b64a: cmp r15w, bx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x142a1b665: cmp bx, dx
    *(bytes<0>*)<sym> = 0x216;

    // 0x142a1b68a: mov dword ptr [rcx + rax], esi
    *(uint32_t*)0x7fff001fece0 = 0x29f3c20e;

    // 0x142a1b760: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v6312;

    // 0x142a1b7af: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc0f4eaad57df42f7;

    // 0x142a1b7bf: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6426;

    // 0x142a1b7fa: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6499;

    // 0x142a1b827: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6557;

    // 0x142a1b858: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6611;

    // 0x142a1b88c: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v6680;

    // 0x142a1b8f5: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v6801;

    // 0x142a1b963: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6941;

    // 0x142a1b985: lea esi, [r10 + 1]
    *(bytes<0>*)<sym> = t439;

    // 0x142a1b98d: and edi, esi
    *(bytes<0>*)<sym> = t440;

    // 0x142a1b9b9: mov ebx, edi
    *(bytes<0>*)<sym> = t441;

    // 0x142a1b9c1: cmp r8, rdx
    *(bytes<0>*)<sym> = t442;

    // 0x142a1b9cb: cmp rcx, rdx
    *(bytes<0>*)<sym> = t443;

    // 0x142a1b9d5: cmp rsi, rax
    *(bytes<0>*)<sym> = t444;

    // 0x142a1b9d8: adc r8d, ebx
    *(bytes<0>*)<sym> = t445;

    // 0x142a1b9db: add edi, r9d
    *(bytes<0>*)<sym> = t441;

    // 0x142a1b9de: cmp rsi, rcx
    *(bytes<0>*)<sym> = t446;

    // 0x142a1b9e1: adc edi, r14d
    *(bytes<0>*)<sym> = t447;

    // 0x142a1b9e4: sub edi, r8d
    *(bytes<0>*)<sym> = t448;

    // 0x142a1ba02: mov ecx, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x142a1ba04: and ecx, 0x1fffc
    *(bytes<0>*)<sym> = t450;

    // 0x142a1ba0a: shr ecx, 2
    *(bytes<0>*)<sym> = t451;

    // 0x142a1ba14: mov esi, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x142a1ba16: and ebx, 3
    *(bytes<0>*)<sym> = t452;

    // 0x142a1ba20: shr esi, 2
    *(bytes<0>*)<sym> = t453;

    // 0x142a1ba23: and esi, 0x3fff8000
    *(bytes<0>*)<sym> = t454;

    // 0x142a1ba29: or ecx, esi
    *(bytes<0>*)<sym> = t455;

    // 0x142a1ba32: mov edx, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x142a1ba38: shr ecx, 1
    *(bytes<0>*)<sym> = t457;

    // 0x142a1ba3d: cmp rbx, rdx
    *(bytes<0>*)<sym> = t458;

    // 0x142a1ba40: adc ecx, 0
    *(bytes<0>*)<sym> = t459;

    // 0x142a1ba75: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v7395;

    // 0x142a1baec: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v7511;

    // 0x142a1bafd: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v7531;

    // 0x142a1bba2: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7718;

    // 0x142a1bc99: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7981;

    // 0x142a1bca7: shl ecx, 0xf
    *(bytes<0>*)<sym> = t460;

    // 0x142a1bcb6: cmp r8, rax
    *(bytes<0>*)<sym> = t461;

    // 0x142a1bcbc: add ecx, esi
    *(bytes<0>*)<sym> = t462;

    // 0x142a1bce5: shr ecx, 1
    *(bytes<0>*)<sym> = t463;

    // 0x142a1bce7: add ecx, edi
    *(bytes<0>*)<sym> = t464;

    // 0x142a1bcf8: cmp r10, r8
    *(bytes<0>*)<sym> = t465;

    // 0x142a1bd06: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fee40 = v8143;

    // 0x142a1bd09: mov qword ptr [r10 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t466;
    *(uint8_t*)0x7fff001fee4e = t467;
    *(uint8_t*)0x7fff001fee4d = t468;
    *(uint8_t*)0x7fff001fee4c = t469;
    *(uint8_t*)0x7fff001fee4b = t470;
    *(uint8_t*)0x7fff001fee4a = t471;
    *(uint8_t*)0x7fff001fee49 = t472;
    *(uint64_t*)0x7fff001fee48 = v7385;

    // 0x142a1bd14: mov qword ptr [r10 + 0x48], rdi
    *(uint64_t*)0x7fff001fee88 = v8167;

    // 0x142a1bd1f: mov qword ptr [r10 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t473;
    *(uint8_t*)0x7fff001fee96 = t474;
    *(uint8_t*)0x7fff001fee95 = t475;
    *(uint8_t*)0x7fff001fee94 = t476;
    *(uint8_t*)0x7fff001fee93 = t477;
    *(uint8_t*)0x7fff001fee92 = t478;
    *(uint8_t*)0x7fff001fee91 = t479;
    *(uint64_t*)0x7fff001fee90 = v8180;

    // 0x142a1bd23: mov qword ptr [r10 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t480;
    *(uint8_t*)0x7fff001feece = t481;
    *(uint8_t*)0x7fff001feecd = t482;
    *(uint8_t*)0x7fff001feecc = t483;
    *(uint8_t*)0x7fff001feecb = t484;
    *(uint8_t*)0x7fff001feeca = t485;
    *(uint8_t*)0x7fff001feec9 = t486;
    *(uint64_t*)0x7fff001feec8 = v7553;

    // 0x142a1bd2e: mov qword ptr [r10 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v8204;

    // 0x142a1bd35: mov qword ptr [r10 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t487;
    *(uint8_t*)0x7fff001fef3e = t488;
    *(uint8_t*)0x7fff001fef3d = t489;
    *(uint8_t*)0x7fff001fef3c = t490;
    *(uint8_t*)0x7fff001fef3b = t491;
    *(uint8_t*)0x7fff001fef3a = t492;
    *(uint8_t*)0x7fff001fef39 = t493;
    *(uint64_t*)0x7fff001fef38 = v7808;

    // 0x142a1bd3c: mov qword ptr [r10 + 0x108], r14
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7846;

    // 0x142a1bd4a: cmp rax, 0x10
    *(bytes<0>*)<sym> = t494;

    // 0x142a1bd4e: adc esi, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x142a1bd50: mov qword ptr [r10 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t496;
    *(uint8_t*)0x7fff001fef96 = t497;
    *(uint8_t*)0x7fff001fef95 = t498;
    *(uint8_t*)0x7fff001fef94 = t499;
    *(uint8_t*)0x7fff001fef93 = t500;
    *(uint8_t*)0x7fff001fef92 = t501;
    *(uint8_t*)0x7fff001fef91 = t502;
    *(uint64_t*)0x7fff001fef90 = v7935;

    // 0x142a1bd7e: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t503;
    *(uint8_t*)0x7fff001fef9e = t504;
    *(uint8_t*)0x7fff001fef9d = t505;
    *(uint8_t*)0x7fff001fef9c = t506;
    *(uint8_t*)0x7fff001fef9b = t507;
    *(uint8_t*)0x7fff001fef9a = t508;
    *(uint8_t*)0x7fff001fef99 = t509;
    *(uint64_t*)0x7fff001fef98 = v8333;

    // 0x142a1bdf3: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v8446;

    // 0x142a1bed4: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8698;

    // 0x142a1bf4e: mov qword ptr [r10 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8821;

    // 0x142a1bf70: mov qword ptr [r10 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8848;

    // 0x142a1bfac: mov qword ptr [r10 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v8913;

    // 0x1404d6dec: push rbp
    *(uint8_t*)0x7fff001fee37 = t517;
    *(uint8_t*)0x7fff001fee36 = t518;
    *(uint8_t*)0x7fff001fee35 = t519;
    *(uint8_t*)0x7fff001fee34 = t520;
    *(uint8_t*)0x7fff001fee33 = t521;
    *(uint8_t*)0x7fff001fee32 = t522;
    *(uint8_t*)0x7fff001fee31 = t523;
    *(uint64_t*)0x7fff001fee30 = v9108;

    // 0x1404d6e21: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1e32e9eba018cdcc;

    // 0x1404d6e34: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4e78932c903ecb60;

    // 0x1404d6e4f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4e78932c903ecb5f;

    // 0x1404d6e55: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1404d6e95: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t524;
    *(uint8_t*)0x7fff001fedce = t525;
    *(uint8_t*)0x7fff001fedcd = t526;
    *(uint8_t*)0x7fff001fedcc = t527;
    *(uint8_t*)0x7fff001fedcb = t528;
    *(uint8_t*)0x7fff001fedca = t529;
    *(uint8_t*)0x7fff001fedc9 = t530;
    *(uint64_t*)0x7fff001fedc8 = v9135;

    // 0x1404d6ea2: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t531;
    *(uint8_t*)0x7fff001fecbe = t532;
    *(uint8_t*)0x7fff001fecbd = t533;
    *(uint8_t*)0x7fff001fecbc = t534;
    *(uint8_t*)0x7fff001fecbb = t535;
    *(uint8_t*)0x7fff001fecba = t536;
    *(uint8_t*)0x7fff001fecb9 = t537;
    *(uint64_t*)0x7fff001fecb8 = v9280;

    // 0x1404d6ec0: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf8256970b030c5bd;

    // 0x1404d6ec3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1404d6ed4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf8256970b030c5be;

    // 0x1404d6edb: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v9098;

    // 0x1404d6ee6: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xb9;
    *(uint8_t*)0x7fff001fed8e = 0xda;
    *(uint8_t*)0x7fff001fed8d = 0x8f;
    *(uint8_t*)0x7fff001fed8c = 0x4e;
    *(uint8_t*)0x7fff001fed8b = 0xf0;
    *(uint8_t*)0x7fff001fed8a = 0xf;
    *(uint8_t*)0x7fff001fed89 = 0xd7;
    *(uint64_t*)0x7fff001fed88 = v9352;

    // 0x1404d6ef2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t538;
    *(uint8_t*)0x7fff001fedc6 = t539;
    *(uint8_t*)0x7fff001fedc5 = t540;
    *(uint8_t*)0x7fff001fedc4 = t541;
    *(uint8_t*)0x7fff001fedc3 = t542;
    *(uint8_t*)0x7fff001fedc2 = t543;
    *(uint8_t*)0x7fff001fedc1 = t544;
    *(uint64_t*)0x7fff001fedc0 = v9365;

    // 0x1404d6efb: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v9378;

    // 0x1404d6f04: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t545;
    *(uint8_t*)0x7fff001fecc6 = t546;
    *(uint8_t*)0x7fff001fecc5 = t547;
    *(uint8_t*)0x7fff001fecc4 = t548;
    *(uint8_t*)0x7fff001fecc3 = t549;
    *(uint8_t*)0x7fff001fecc2 = t550;
    *(uint8_t*)0x7fff001fecc1 = t551;
    *(uint64_t*)0x7fff001fecc0 = v9391;

    // 0x1404d6f1b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9406;

    // 0x1404d6f2a: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t552;
    *(uint8_t*)0x7fff001fecb6 = t553;
    *(uint8_t*)0x7fff001fecb5 = t554;
    *(uint8_t*)0x7fff001fecb4 = t555;
    *(uint8_t*)0x7fff001fecb3 = t556;
    *(uint8_t*)0x7fff001fecb2 = t557;
    *(uint8_t*)0x7fff001fecb1 = t558;
    *(uint64_t*)0x7fff001fecb0 = v9419;

    // 0x1404d6f39: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t559;
    *(uint8_t*)0x7fff001fecae = t560;
    *(uint8_t*)0x7fff001fecad = t561;
    *(uint8_t*)0x7fff001fecac = t562;
    *(uint8_t*)0x7fff001fecab = t563;
    *(uint8_t*)0x7fff001fecaa = t564;
    *(uint8_t*)0x7fff001feca9 = t565;
    *(uint64_t*)0x7fff001feca8 = v9432;

    // 0x1404d6f48: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t566;
    *(uint8_t*)0x7fff001feca6 = t567;
    *(uint8_t*)0x7fff001feca5 = t568;
    *(uint8_t*)0x7fff001feca4 = t569;
    *(uint8_t*)0x7fff001feca3 = t570;
    *(uint8_t*)0x7fff001feca2 = t571;
    *(uint8_t*)0x7fff001feca1 = t572;
    *(uint64_t*)0x7fff001feca0 = v9445;

    // 0x1404d6f57: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9458;

    // 0x1404d6f66: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t573;
    *(uint8_t*)0x7fff001fed96 = t574;
    *(uint8_t*)0x7fff001fed95 = t575;
    *(uint8_t*)0x7fff001fed94 = t576;
    *(uint8_t*)0x7fff001fed93 = t577;
    *(uint8_t*)0x7fff001fed92 = t578;
    *(uint8_t*)0x7fff001fed91 = t579;
    *(uint64_t*)0x7fff001fed90 = v9471;

    // 0x1404d6f75: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t580;
    *(uint8_t*)0x7fff001feda6 = t581;
    *(uint8_t*)0x7fff001feda5 = t582;
    *(uint8_t*)0x7fff001feda4 = t583;
    *(uint8_t*)0x7fff001feda3 = t584;
    *(uint8_t*)0x7fff001feda2 = t585;
    *(uint8_t*)0x7fff001feda1 = t586;
    *(uint64_t*)0x7fff001feda0 = v9484;

    // 0x1404d6f84: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t587;
    *(uint8_t*)0x7fff001fec8e = t588;
    *(uint8_t*)0x7fff001fec8d = t589;
    *(uint8_t*)0x7fff001fec8c = t590;
    *(uint8_t*)0x7fff001fec8b = t591;
    *(uint8_t*)0x7fff001fec8a = t592;
    *(uint8_t*)0x7fff001fec89 = t593;
    *(uint64_t*)0x7fff001fec88 = v9497;

    // 0x1404d6f99: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9512;

    // 0x1404d6fbe: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9339;

    // 0x1404d6fe2: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v9186;

    // 0x1404d7079: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v9404;

    // 0x1404d70b7: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v9843;

    // 0x1404d70fb: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9920;

    // 0x1404d711c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9958;

    // 0x1404d713d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9996;

    // 0x1404d71dd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t594;
    *(uint8_t*)0x7fff001fedae = t595;
    *(uint8_t*)0x7fff001fedad = t596;
    *(uint8_t*)0x7fff001fedac = t597;
    *(uint8_t*)0x7fff001fedab = t598;
    *(uint8_t*)0x7fff001fedaa = t599;
    *(uint8_t*)0x7fff001feda9 = t600;
    *(uint64_t*)0x7fff001feda8 = v10106;

    // 0x1404d7209: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t601;
    *(uint8_t*)0x7fff001fecce = t602;
    *(uint8_t*)0x7fff001feccd = t603;
    *(uint8_t*)0x7fff001feccc = t604;
    *(uint8_t*)0x7fff001feccb = t605;
    *(uint8_t*)0x7fff001fecca = t606;
    *(uint8_t*)0x7fff001fecc9 = t607;
    *(uint64_t*)0x7fff001fecc8 = v10221;

    // 0x1404d722a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t608;
    *(uint8_t*)0x7fff001fecd6 = t609;
    *(uint8_t*)0x7fff001fecd5 = t610;
    *(uint8_t*)0x7fff001fecd4 = t611;
    *(uint8_t*)0x7fff001fecd3 = t612;
    *(uint8_t*)0x7fff001fecd2 = t613;
    *(uint8_t*)0x7fff001fecd1 = t614;
    *(uint64_t*)0x7fff001fecd0 = v10259;

    // 0x1404d726d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t615;
    *(uint8_t*)0x7fff001fecde = t616;
    *(uint8_t*)0x7fff001fecdd = t617;
    *(uint8_t*)0x7fff001fecdc = t618;
    *(uint8_t*)0x7fff001fecdb = t619;
    *(uint8_t*)0x7fff001fecda = t620;
    *(uint8_t*)0x7fff001fecd9 = t621;
    *(uint64_t*)0x7fff001fecd8 = v10337;

    // 0x1404d7274: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v9165;

    // 0x1404d727c: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v10368;

    // 0x1404d7288: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10385;

    // 0x1404d7294: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10402;

    // 0x1404d72a0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10419;

    // 0x1404d72a8: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v10434;

    // 0x1404d72b5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10453;

    // 0x1404d72cc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10491;

    // 0x1404d740a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v10832;

    // 0x1404d7416: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v10847;

    // 0x1404d7425: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v10862;

    // 0x1404d7437: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10879;

    // 0x1404d7446: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10899;

    // 0x1404d745e: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10923;

    // 0x1404d7470: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v10942;

    // 0x1404d747c: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v10963;

    // 0x1404d748d: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v10982;

    // 0x1404d749f: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11001;

    // 0x1404d74b3: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x8e;
    *(uint8_t*)0x7fff001fed3e = 0xf7;
    *(uint8_t*)0x7fff001fed3d = 0xf0;
    *(uint8_t*)0x7fff001fed3c = 0x36;
    *(uint8_t*)0x7fff001fed3b = 0x14;
    *(uint8_t*)0x7fff001fed3a = 0x1e;
    *(uint8_t*)0x7fff001fed39 = 0x47;
    *(uint64_t*)0x7fff001fed38 = v11020;

    // 0x1404d74cf: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11047;

    // 0x1404d74ea: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11080;

    // 0x1404d74f7: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0xaa;
    *(uint8_t*)0x7fff001fed56 = 0x7c;
    *(uint8_t*)0x7fff001fed55 = 0xd6;
    *(uint8_t*)0x7fff001fed54 = 0x45;
    *(uint8_t*)0x7fff001fed53 = 0xfe;
    *(uint8_t*)0x7fff001fed52 = 0x54;
    *(uint8_t*)0x7fff001fed51 = 0xd1;
    *(uint64_t*)0x7fff001fed50 = v11097;

    // 0x1404d7505: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xaa;
    *(uint8_t*)0x7fff001fed46 = 0x7d;
    *(uint8_t*)0x7fff001fed45 = 0x56;
    *(uint8_t*)0x7fff001fed44 = 0x44;
    *(uint8_t*)0x7fff001fed43 = 0xfe;
    *(uint8_t*)0x7fff001fed42 = 0x74;
    *(uint8_t*)0x7fff001fed41 = 0xc1;
    *(uint64_t*)0x7fff001fed40 = v11118;

    // 0x1404d750f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xa7;
    *(uint8_t*)0x7fff001fece6 = 0x7;
    *(uint8_t*)0x7fff001fece5 = 0x50;
    *(uint8_t*)0x7fff001fece4 = 0xe2;
    *(uint8_t*)0x7fff001fece3 = 0xbf;
    *(uint8_t*)0x7fff001fece2 = 0x34;
    *(uint8_t*)0x7fff001fece1 = 0x9;
    *(uint64_t*)0x7fff001fece0 = v11137;

    // 0x1404d7561: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4bc9de5f309e651a;

    // 0x1404d7571: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11251;

    // 0x1404d75ae: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t622;
    *(uint8_t*)0x7fff001fecfe = t623;
    *(uint8_t*)0x7fff001fecfd = t624;
    *(uint8_t*)0x7fff001fecfc = t625;
    *(uint8_t*)0x7fff001fecfb = t626;
    *(uint8_t*)0x7fff001fecfa = t627;
    *(uint8_t*)0x7fff001fecf9 = t628;
    *(uint64_t*)0x7fff001fecf8 = v11322;

    // 0x1404d7695: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x2;

    // 0x1404d769e: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0xd;
    *(uint8_t*)0x7fff001fed5e = 0x1d;
    *(uint8_t*)0x7fff001fed5d = 0x41;
    *(uint8_t*)0x7fff001fed5c = 0x4d;
    *(uint8_t*)0x7fff001fed5b = 0x4c;
    *(uint8_t*)0x7fff001fed5a = 0x9b;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v9137;

    // 0x1404d76bc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11634;

    // 0x1404d76c7: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xbe;
    *(uint8_t*)0x7fff001fed6e = 0x7e;
    *(uint8_t*)0x7fff001fed6d = 0xb3;
    *(uint8_t*)0x7fff001fed6c = 0xbd;
    *(uint8_t*)0x7fff001fed6b = 0xdb;
    *(uint8_t*)0x7fff001fed6a = 0xd7;
    *(uint8_t*)0x7fff001fed69 = 0x9f;
    *(uint64_t*)0x7fff001fed68 = v11651;

    // 0x1404d7715: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x81;
    *(uint8_t*)0x7fff001fed76 = 0x38;
    *(uint8_t*)0x7fff001fed75 = 0xe8;
    *(uint8_t*)0x7fff001fed74 = 0x5e;
    *(uint8_t*)0x7fff001fed73 = 0x19;
    *(uint8_t*)0x7fff001fed72 = 0x5f;
    *(uint8_t*)0x7fff001fed71 = 0x91;
    *(uint64_t*)0x7fff001fed70 = v11747;

    // 0x1404d774f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11811;

    // 0x1404d7840: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v12099;

    // 0x1404d788f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x13bb586642c34ccb;

    // 0x1404d78d4: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x70;
    *(uint8_t*)0x7fff001fedd6 = 0x4d;
    *(uint8_t*)0x7fff001fedd5 = 0xc7;
    *(uint8_t*)0x7fff001fedd4 = 0xf2;
    *(uint8_t*)0x7fff001fedd3 = 0xa4;
    *(uint8_t*)0x7fff001fedd2 = 0xf6;
    *(uint8_t*)0x7fff001fedd1 = 0xba;
    *(uint64_t*)0x7fff001fedd0 = v12275;

    // 0x1404d790c: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12257;

    // 0x1404d7916: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xbe;
    *(uint8_t*)0x7fff001fedee = 0x6a;
    *(uint8_t*)0x7fff001feded = 0xb;
    *(uint8_t*)0x7fff001fedec = 0x5b;
    *(uint8_t*)0x7fff001fedeb = 0xb9;
    *(uint8_t*)0x7fff001fedea = 0x83;
    *(uint8_t*)0x7fff001fede9 = 0x52;
    *(uint64_t*)0x7fff001fede8 = v12376;

    // 0x1404d792f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t629;
    *(uint8_t*)0x7fff001fed7e = t630;
    *(uint8_t*)0x7fff001fed7d = t631;
    *(uint8_t*)0x7fff001fed7c = t632;
    *(uint8_t*)0x7fff001fed7b = t633;
    *(uint8_t*)0x7fff001fed7a = t634;
    *(uint8_t*)0x7fff001fed79 = t635;
    *(uint64_t*)0x7fff001fed78 = v12404;

    // 0x1404d7998: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12538;

    // 0x1404d79a3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t636;
    *(uint8_t*)0x7fff001fedc6 = t637;
    *(uint8_t*)0x7fff001fedc5 = t638;
    *(uint8_t*)0x7fff001fedc4 = t639;
    *(uint8_t*)0x7fff001fedc3 = t640;
    *(uint8_t*)0x7fff001fedc2 = t641;
    *(uint8_t*)0x7fff001fedc1 = t642;
    *(uint64_t*)0x7fff001fedc0 = v12560;

    // 0x1404d79b3: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12590;

    // 0x1404d79eb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v12668;

    // 0x1404d7ab4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t643;
    *(uint8_t*)0x7fff001fee1e = t644;
    *(uint8_t*)0x7fff001fee1d = t645;
    *(uint8_t*)0x7fff001fee1c = t646;
    *(uint8_t*)0x7fff001fee1b = t647;
    *(uint8_t*)0x7fff001fee1a = t648;
    *(uint8_t*)0x7fff001fee19 = t649;
    *(uint64_t*)0x7fff001fee18 = v12880;

    // 0x1404d7b3d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t650;
    *(uint8_t*)0x7fff001fee16 = t651;
    *(uint8_t*)0x7fff001fee15 = t652;
    *(uint8_t*)0x7fff001fee14 = t653;
    *(uint8_t*)0x7fff001fee13 = t654;
    *(uint8_t*)0x7fff001fee12 = t655;
    *(uint8_t*)0x7fff001fee11 = t656;
    *(uint64_t*)0x7fff001fee10 = v13033;

    // 0x1404d7c49: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xbe;
    *(uint8_t*)0x7fff001fee46 = 0x6a;
    *(uint8_t*)0x7fff001fee45 = 0xb;
    *(uint8_t*)0x7fff001fee44 = 0x5b;
    *(uint8_t*)0x7fff001fee43 = 0xb9;
    *(uint8_t*)0x7fff001fee42 = 0x83;
    *(uint8_t*)0x7fff001fee41 = 0x52;
    *(uint64_t*)0x7fff001fee40 = v13278;

    // 0x1404d7c51: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t657;
    *(uint8_t*)0x7fff001fee4e = t658;
    *(uint8_t*)0x7fff001fee4d = t659;
    *(uint8_t*)0x7fff001fee4c = t660;
    *(uint8_t*)0x7fff001fee4b = t661;
    *(uint8_t*)0x7fff001fee4a = t662;
    *(uint8_t*)0x7fff001fee49 = t663;
    *(uint64_t*)0x7fff001fee48 = v13291;

    // 0x1404d7c56: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t664;
    *(uint8_t*)0x7fff001fee76 = t665;
    *(uint8_t*)0x7fff001fee75 = t666;
    *(uint8_t*)0x7fff001fee74 = t667;
    *(uint8_t*)0x7fff001fee73 = t668;
    *(uint8_t*)0x7fff001fee72 = t669;
    *(uint8_t*)0x7fff001fee71 = t670;
    *(uint64_t*)0x7fff001fee70 = v12644;

    // 0x1404d7c5f: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v13315;

    // 0x1404d7c64: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x55;
    *(uint8_t*)0x7fff001fee96 = 0x83;
    *(uint8_t*)0x7fff001fee95 = 0x29;
    *(uint8_t*)0x7fff001fee94 = 0xba;
    *(uint8_t*)0x7fff001fee93 = 0x1;
    *(uint8_t*)0x7fff001fee92 = 0xab;
    *(uint8_t*)0x7fff001fee91 = 0x2e;
    *(uint64_t*)0x7fff001fee90 = v12802;

    // 0x1404d7c6d: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t671;
    *(uint8_t*)0x7fff001feece = t672;
    *(uint8_t*)0x7fff001feecd = t673;
    *(uint8_t*)0x7fff001feecc = t674;
    *(uint8_t*)0x7fff001feecb = t675;
    *(uint8_t*)0x7fff001feeca = t676;
    *(uint8_t*)0x7fff001feec9 = t677;
    *(uint64_t*)0x7fff001feec8 = v13339;

    // 0x1404d7c75: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13009;

    // 0x1404d7c81: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t678;
    *(uint8_t*)0x7fff001fef3e = t679;
    *(uint8_t*)0x7fff001fef3d = t680;
    *(uint8_t*)0x7fff001fef3c = t681;
    *(uint8_t*)0x7fff001fef3b = t682;
    *(uint8_t*)0x7fff001fef3a = t683;
    *(uint8_t*)0x7fff001fef39 = t684;
    *(uint64_t*)0x7fff001fef38 = v13363;

    // 0x1404d7c89: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t685;
    *(uint8_t*)0x7fff001fef46 = t686;
    *(uint8_t*)0x7fff001fef45 = t687;
    *(uint8_t*)0x7fff001fef44 = t688;
    *(uint8_t*)0x7fff001fef43 = t689;
    *(uint8_t*)0x7fff001fef42 = t690;
    *(uint8_t*)0x7fff001fef41 = t691;
    *(uint64_t*)0x7fff001fef40 = v13111;

    // 0x1404d7c91: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t692;
    *(uint8_t*)0x7fff001fef66 = t693;
    *(uint8_t*)0x7fff001fef65 = t694;
    *(uint8_t*)0x7fff001fef64 = t695;
    *(uint8_t*)0x7fff001fef63 = t696;
    *(uint8_t*)0x7fff001fef62 = t697;
    *(uint8_t*)0x7fff001fef61 = t698;
    *(uint64_t*)0x7fff001fef60 = v13165;

    // 0x1404d7c99: mov qword ptr [r12 + 0x128], rbx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13248;

    // 0x1404d7cad: movzx eax, cl
    *(bytes<0>*)<sym> = t699;
    *(bytes<0>*)<sym> = t700;

    // 0x1404d7cf7: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t701;
    *(uint8_t*)0x7fff001fef96 = t702;
    *(uint8_t*)0x7fff001fef95 = t703;
    *(uint8_t*)0x7fff001fef94 = t704;
    *(uint8_t*)0x7fff001fef93 = t705;
    *(uint8_t*)0x7fff001fef92 = t706;
    *(uint8_t*)0x7fff001fef91 = t707;
    *(uint64_t*)0x7fff001fef90 = v13490;

    // 0x1404d7d62: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t708;
    *(uint8_t*)0x7fff001fef9e = t709;
    *(uint8_t*)0x7fff001fef9d = t710;
    *(uint8_t*)0x7fff001fef9c = t711;
    *(uint8_t*)0x7fff001fef9b = t712;
    *(uint8_t*)0x7fff001fef9a = t713;
    *(uint8_t*)0x7fff001fef99 = t714;
    *(uint64_t*)0x7fff001fef98 = v13595;

    // 0x1404d7da4: cmp rax, rsi
    *(bytes<0>*)<sym> = v13629;

    // 0x1404d7da7: adc r8d, r15d
    *(bytes<0>*)<sym> = t715;

    // 0x1404d7e2f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x2a;
    *(uint64_t*)0x7fff001fefb0 = v13858;

    // 0x1404d7e8d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x8f;
    *(uint8_t*)0x7fff001fefde = 0xc;
    *(uint8_t*)0x7fff001fefdd = 0x72;
    *(uint8_t*)0x7fff001fefdc = 0x22;
    *(uint8_t*)0x7fff001fefdb = 0x9e;
    *(uint8_t*)0x7fff001fefda = 0x8;
    *(uint8_t*)0x7fff001fefd9 = 0xad;
    *(uint64_t*)0x7fff001fefd8 = v13955;

    // 0x1404d7eaf: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13985;

    // 0x1404d7ee7: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v14038;

    // 0x14041246c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x140412471;

    // 0x140412479: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x14041247d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t716;
    *(uint8_t*)0x7fff001feff6 = t717;
    *(uint8_t*)0x7fff001feff5 = t718;
    *(uint8_t*)0x7fff001feff4 = t719;
    *(uint8_t*)0x7fff001feff3 = t720;
    *(uint8_t*)0x7fff001feff2 = t721;
    *(uint8_t*)0x7fff001feff1 = t722;
    *(uint64_t*)0x7fff001feff0 = v14285;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t723;
    *(uint8_t*)0x7fff001fefee = t724;
    *(uint8_t*)0x7fff001fefed = t725;
    *(uint8_t*)0x7fff001fefec = t726;
    *(uint8_t*)0x7fff001fefeb = t727;
    *(uint8_t*)0x7fff001fefea = t728;
    *(uint8_t*)0x7fff001fefe9 = t729;
    *(uint64_t*)0x7fff001fefe8 = v14317;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t730;
    *(uint8_t*)0x7fff001fefe6 = t731;
    *(uint8_t*)0x7fff001fefe5 = t732;
    *(uint8_t*)0x7fff001fefe4 = t733;
    *(uint8_t*)0x7fff001fefe3 = t734;
    *(uint8_t*)0x7fff001fefe2 = t735;
    *(uint8_t*)0x7fff001fefe1 = t736;
    *(uint64_t*)0x7fff001fefe0 = v14315;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;
```
