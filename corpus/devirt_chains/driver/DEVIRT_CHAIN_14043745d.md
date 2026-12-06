# Devirtualized pseudocode — chain driver_14043745d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043745d` |
| seed | `0xef34659a5c5865cd` |
| insns_emulated | `3576` |
| expected_insns | `886` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a50` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 879 |
| raw mem_writes | 6290 |
| stmts after lifting | 2071 |
| constant-only writes before fold | 899 |
| constant-only writes after fold  | 899 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 430 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a52
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3406)
    t2 = zext<?>(v3409)
    t3 = zext<?>(v3480)
    t4 = (v3493 >> 0x18)
    t5 = zext<?>(v3518)
    t6 = zext<?>(v3526)
    t7 = (v3534 >> 0x19)
    t8 = zext<?>(v3552)
    t9 = zext<?>(v3555)
   t10 = zext<?>(v3607)
   t11 = zext<?>(v3631)
   t12 = (v3623 << 0x19)
   t13 = (v3527 | v3639)
   t14 = (v3030 >> 0x31)
   t15 = (v3676 >> 0x32)
   t16 = concat(0x0, (((~(v3726) & ~(v3730)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3765)
   t18 = zext<?>(v3844)
   t19 = zext<?>(v3853)
   t20 = (v3870 & v3646)
   t21 = (v3862 << 0x32)
   t22 = (v3872 | v3879)
   t23 = (v3916 - v3908)
   t24 = (v3926 + v3918)
   t25 = (v3945 - v3955)
   t26 = (v3967 + v3959)
   t27 = (v3955 + v3908)
   t28 = (v3985 + v3977)
   t29 = (v3987 + v3995)
   t30 = (v4022 ^ v4018)
   t31 = (v4024 * v4018)
   t32 = (v4035 >> 0x3c)
   t33 = (v4044 >> 0x20)
   t34 = (v4046 >> (zext<64>(extract<7:0>(v4037)) & 0x3f))
   t35 = (v4062 ^ v4060)
   t36 = (v4066 * v4060)
   t37 = (v4077 >> 0x3c)
   t38 = (v4086 >> 0x20)
   t39 = (v4088 >> (zext<64>(extract<7:0>(v4079)) & 0x3f))
   t40 = (v4053 ^ v4031)
   t41 = (v4102 * v4018)
   t42 = (v4095 ^ v4073)
   t43 = (v4113 * v4060)
   t44 = (v4120 ^ v4109)
   t45 = (v4131 + v4124)
   t46 = (v4143 ^ v4141)
   t47 = (v4145 * v4141)
   t48 = (v4156 >> 0x3c)
   t49 = (v4165 >> 0x20)
   t50 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t51 = (v4174 ^ v4152)
   t52 = (v4181 * v4141)
   t53 = (v4188 ^ v4109)
   t54 = (v4199 ^ v4192)
   t55 = (v4210 ^ v4208)
   t56 = (v4212 * v4208)
   t57 = (v4223 >> 0x3c)
   t58 = (v4232 >> 0x20)
   t59 = (v4234 >> (zext<64>(extract<7:0>(v4225)) & 0x3f))
   t60 = (v4241 ^ v4219)
   t61 = (v4248 * v4208)
   t62 = (v4255 ^ v4109)
   t63 = (v4266 ^ v4259)
   t64 = (v4268 | v4201)
   t65 = concat(0x0, ((v4287 == 1) ? 0x1 : 0x0))
   t66 = (v4293 ^ v4291)
   t67 = (v4295 * v4291)
   t68 = (v4306 >> 0x3c)
   t69 = (v4315 >> 0x20)
   t70 = (v4317 >> (zext<64>(extract<7:0>(v4308)) & 0x3f))
   t71 = (v4324 ^ v4302)
   t72 = (v4331 * v4291)
   t73 = (v4338 ^ v4109)
   t74 = concat(0x0, ((v4357 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4363)
   t76 = (v4388 ^ v4384)
   t77 = (v4390 * v4384)
   t78 = (v4401 >> 0x3c)
   t79 = (v4410 >> 0x20)
   t80 = (v4412 >> (zext<64>(extract<7:0>(v4403)) & 0x3f))
   t81 = (v4428 ^ v4426)
   t82 = (v4432 * v4426)
   t83 = (v4443 >> 0x3c)
   t84 = (v4452 >> 0x20)
   t85 = (v4454 >> (zext<64>(extract<7:0>(v4445)) & 0x3f))
   t86 = (v4419 ^ v4397)
   t87 = (v4468 * v4384)
   t88 = (v4461 ^ v4439)
   t89 = (v4479 * v4426)
   t90 = (v4486 ^ v4475)
   t91 = (v4497 ^ v4490)
   t92 = (v4508 ^ v4506)
   t93 = (v4510 * v4506)
   t94 = (v4521 >> 0x3c)
   t95 = (v4530 >> 0x20)
   t96 = (v4532 >> (zext<64>(extract<7:0>(v4523)) & 0x3f))
   t97 = (v4539 ^ v4517)
   t98 = (v4546 * v4506)
   t99 = (v4553 ^ v4475)
  t100 = (v4564 ^ v4557)
  t101 = (v4133 * v4371)
  t102 = (v4614 - v4573)
  t103 = (v4566 | v4499)
  t104 = concat(0x5b58c1, ((v4633 == 1) ? 0x1 : 0x0))
  t105 = (v4639 ^ v4637)
  t106 = (v4641 * v4637)
  t107 = (v4652 >> 0x3c)
  t108 = (v4661 >> 0x20)
  t109 = (v4663 >> (zext<64>(extract<7:0>(v4654)) & 0x3f))
  t110 = (v4670 ^ v4648)
  t111 = (v4677 * v4637)
  t112 = concat(0x0, (0x1 & ((v4633 == 1) ? 0x1 : 0x0)))
  t113 = (v4684 ^ v4475)
  t114 = concat(0x0, ((v4719 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v4726)
  t116 = (v4731 ^ v4729)
  t117 = (v4733 * v4729)
  t118 = (v4744 >> 0x3c)
  t119 = (v4753 >> 0x20)
  t120 = (v4755 >> (zext<64>(extract<7:0>(v4746)) & 0x3f))
  t121 = zext<?>(v4769)
  t122 = (v4762 ^ v4740)
  t123 = (v4788 * v4729)
  t124 = (v4795 ^ v4475)
  t125 = (v4624 + v4573)
  t126 = (v4825 - v4817)
  t127 = (v4835 + v4827)
  t128 = (v4837 * v4770)
  t129 = (v4845 + v4817)
  t130 = (v4861 ^ v4857)
  t131 = (v4863 * v4857)
  t132 = (v4874 >> 0x3c)
  t133 = (v4883 >> 0x20)
  t134 = (v4885 >> (zext<64>(extract<7:0>(v4876)) & 0x3f))
  t135 = (v4892 ^ v4870)
  t136 = (v4908 ^ v4906)
  t137 = (v4910 * v4906)
  t138 = (v4921 >> 0x3c)
  t139 = (v4930 >> 0x20)
  t140 = (v4932 >> (zext<64>(extract<7:0>(v4923)) & 0x3f))
  t141 = (v4899 * v4857)
  t142 = (v4939 ^ v4917)
  t143 = (v4950 * v4906)
  t144 = (v4957 ^ v4946)
  t145 = (v4970 ^ v4968)
  t146 = (v4974 * v4968)
  t147 = (v4985 >> 0x3c)
  t148 = (v4994 >> 0x20)
  t149 = (v4996 >> (zext<64>(extract<7:0>(v4987)) & 0x3f))
  t150 = (v5010 ^ v4961)
  t151 = (v5003 ^ v4981)
  t152 = (v5032 * v4968)
  t153 = (v5039 ^ v4946)
  t154 = (v5050 ^ v5043)
  t155 = (v5074 ^ v5072)
  t156 = (v5078 * v5072)
  t157 = (v5089 >> 0x3c)
  t158 = (v5098 >> 0x20)
  t159 = (v5100 >> (zext<64>(extract<7:0>(v5091)) & 0x3f))
  t160 = (v5107 ^ v5085)
  t161 = (v5114 * v5072)
  t162 = (v5121 ^ v4946)
  t163 = (v5132 ^ v5125)
  t164 = (v5176 - v4849)
  t165 = (v5203 | v5019)
  t166 = (v5205 | v5141)
  t167 = concat(0x0, ((v5217 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v5223)
  t169 = (v5246 ^ v5244)
  t170 = (v5248 * v5244)
  t171 = (v5259 >> 0x3c)
  t172 = (v5268 >> 0x20)
  t173 = (v5270 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
  t174 = (v5277 ^ v5255)
  t175 = (v5284 * v5244)
  t176 = (v5291 ^ v4946)
  t177 = (v5313 - v4849)
  t178 = (v5315 - v5199)
  t179 = (v5331 + v5323)
  t180 = (v5333 * v5231)
  t181 = (v5199 + v5528)
  t182 = (v5543 + v4849)
  t183 = (v5553 - v5545)
  t184 = concat(extract<63:8>(v5231), 0x0)
  t185 = (v5742 - v4849)
  t186 = (v5744 - v5199)
  t187 = (v5752 - v5528)
  t188 = (v5760 - v5576)
  t189 = (v5776 + v5768)
  t190 = (v5545 + v2792)
  t191 = (v5786 + v5576)
  t192 = (v5794 + v5806)
  t193 = zext<?>(v5837)
  t194 = zext<?>(v5840)
  t195 = zext<?>(v5848)
  t196 = zext<?>(v5859)
  t197 = zext<?>(v5864)
  t198 = zext<?>(v5872)
  t199 = zext<?>(v5881)
  t200 = zext<?>(v5884)
  t201 = zext<?>(v5893)
  t202 = (v5901 >> 0x1e)
  t203 = (v5910 >> 0x1d)
  t204 = zext<?>(v5919)
  t205 = concat(0x0, ((v5936 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, (((~(v5953) & ~(v5957)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v5978)
  t208 = zext<?>(v5989)
  t209 = zext<?>(v5994)
  t210 = zext<?>(v6002)
  t211 = zext<?>(v6011)
  t212 = zext<?>(v6020)
  t213 = (v6012 << 0x1e)
  t214 = (v5894 | v6028)
  t215 = (v6042 >> 0x3c)
  t216 = (v5835 >> 0x3b)
  t217 = concat(extract<63:8>(v6051), (extract<7:0>(v6051) & 0xe))
  t218 = concat(extract<63:8>(v5979), ((v6070 == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, (((v5936 == 1) ? 0x1 : 0x0) & ((v6070 == 1) ? 0x1 : 0x0)))
  t220 = concat(extract<63:8>(v5979), ((v6083 == 1) ? 0x1 : 0x0))
  t221 = concat(extract<63:8>(v5979), (((v6083 == 1) ? 0x1 : 0x0) | (((v5936 == 1) ? 0x1 : 0x0) & ((v6070 == 1) ? 0x1 : 0x0))))
  t222 = concat(extract<63:8>(v6021), (((~(v6100) & ~(v6104)) == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v6108)
  t224 = concat(extract<63:8>(v6109), ((v6115 == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, ((((~(v5953) & ~(v5957)) == 1) ? 0x1 : 0x0) & ((v6115 == 1) ? 0x1 : 0x0)))
  t226 = concat(0x0, (((((~(v5953) & ~(v5957)) == 1) ? 0x1 : 0x0) & ((v6115 == 1) ? 0x1 : 0x0)) | (((~(v6100) & ~(v6104)) == 1) ? 0x1 : 0x0)))
  t227 = concat(0x0, ((((((~(v5953) & ~(v5957)) == 1) ? 0x1 : 0x0) & ((v6115 == 1) ? 0x1 : 0x0)) | (((~(v6100) & ~(v6104)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6051) & 0xe)))
  t228 = concat(extract<63:8>(v5979), ((((v6083 == 1) ? 0x1 : 0x0) | (((v5936 == 1) ? 0x1 : 0x0) & ((v6070 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6044)))
  t229 = (v6148 & v6035)
  t230 = concat(0x0, ~(((((((~(v5953) & ~(v5957)) == 1) ? 0x1 : 0x0) & ((v6115 == 1) ? 0x1 : 0x0)) | (((~(v6100) & ~(v6104)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6051) & 0xe))))
  t231 = concat(0x0, (~(((((((~(v5953) & ~(v5957)) == 1) ? 0x1 : 0x0) & ((v6115 == 1) ? 0x1 : 0x0)) | (((~(v6100) & ~(v6104)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6051) & 0xe))) + ((((v6083 == 1) ? 0x1 : 0x0) | (((v5936 == 1) ? 0x1 : 0x0) & ((v6070 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6044))))
  t232 = zext<?>(v6168)
  t233 = (v6169 << 0x3c)
  t234 = (v6150 | v6171)
  t235 = (v6185 | v4770)
  t236 = (v6205 | v6187)
  t237 = (v6225 - v6178)
  t238 = (v6235 * v6207)
  t239 = (v6178 + v6237)
  t240 = (v6249 | v5186)
  t241 = (v6258 - v6241)
  t242 = (v6260 * v6251)
  t243 = -(v6241)
  t244 = (v6241 + v6268)
  t245 = (v6302 - v6268)
  t246 = (v6268 + v6237)
  t247 = (v6227 - v6326)
  t248 = (v6310 + v6342)
  t249 = (v6334 - v6342)
  t250 = (v6385 - v6387)
  t251 = concat(extract<63:8>(v5965), 0xb2)
  t252 = (v6463 & v6461)
  t253 = (v6451 & v6461)
  t254 = (v6440 >> 0x28)
  t255 = zext<?>(v6495)
  t256 = zext<?>(v6511)
  t257 = zext<?>(v6535)
  t258 = (v6536 << 0x28)
  t259 = (v6558 - v6551)
  t260 = (v6580 | v5012)
  t261 = concat(extract<63:8>(v6472), 0x0)
  t262 = zext<?>(v6598)
  t263 = (v6582 | v5052)
  t264 = concat(0x7fff001fee, ((v6606 == 0) ? 0x1 : 0x0))
  t265 = (v6660 - v6658)
  t266 = (v6681 * v6662)
  t267 = (v6658 + v6683)
  t268 = (v6708 - v6698)
  t269 = (v6723 + v6715)
  t270 = (v6725 * v6251)
  t271 = (v6739 * v6747)
  t272 = (v6753 + v6749)
  t273 = concat(0x7fff001fee, (((v6606 == 0) ? 0x1 : 0x0) & 0xb2))
  t274 = -(v6698)
  t275 = (v6783 - v6733)
  t276 = (v6749 - v6763)
  t277 = (v6813 + v6805)
  t278 = (v6815 * v6823)
  t279 = (v6805 - v6825)
  t280 = (v6837 + v6829)
  t281 = concat(0x0, (0x1 | (((v6606 == 0) ? 0x1 : 0x0) & 0xb2)))
  t282 = zext<?>(v6861)
  t283 = -(v6875)
  t284 = (v6877 * v6866)
  t285 = (v6885 + v6875)
  t286 = (v6698 + v6733)
  t287 = (v6733 + v6683)
  t288 = (v6926 - v6918)
  t289 = (v6910 + v6801)
  t290 = (v6928 - v6801)
  t291 = (v7000 + v5295)
  t292 = (v7008 * v6823)
  t293 = (v6990 - v7016)
  t294 = (v7028 + v7020)
  t295 = (v7030 + v5735)
  t296 = (v7016 + v6979)
  t297 = (v7054 + v7046)
  t298 = (v7087 + v4799)
  t299 = (v7089 * v4770)
  t300 = (v7115 + v7097)
  t301 = (v7142 * v6747)
  t302 = (v6829 - v6847)
  t303 = (v7148 + v7156)
  t304 = (v7158 + 0x9928b)
  t305 = (v7144 + v7101)
  t306 = (v7172 + v6763)
  t307 = (v7180 + v6825)
  t308 = (v7188 + v6847)
  t309 = (v7212 + v7204)
  t310 = (v7214 + v5816)
  t311 = (v7398 * v7396)
  t312 = (v7404 >> 0x20)
  t313 = (v7413 >> 0x3c)
  t314 = (v7406 >> (zext<64>(extract<7:0>(v7415)) & 0x3f))
  t315 = (v7422 ^ v7400)
  t316 = (v7431 * v7396)
  t317 = (v7438 ^ v7392)
  t318 = (v7394 << 0x30)
  t319 = (v7449 | v7288)
  t320 = (v7463 * v7442)
  t321 = -(v7465)
  t322 = (v7481 * v7442)
  t323 = (v7487 ^ v7392)
  t324 = (v7489 ^ v7483)
  t325 = (v7503 * v7442)
  t326 = (v7509 - v7505)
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
  t411 = extract<63:56>(v2805)
  t412 = extract<55:48>(v2805)
  t413 = extract<47:40>(v2805)
  t414 = extract<39:32>(v2805)
  t415 = extract<31:24>(v2805)
  t416 = extract<23:16>(v2805)
  t417 = extract<15:8>(v2805)
  t418 = extract<63:56>(v2972)
  t419 = extract<55:48>(v2972)
  t420 = extract<47:40>(v2972)
  t421 = extract<39:32>(v2972)
  t422 = extract<31:24>(v2972)
  t423 = extract<23:16>(v2972)
  t424 = extract<15:8>(v2972)
  t425 = extract<63:56>(v2987)
  t426 = extract<55:48>(v2987)
  t427 = extract<47:40>(v2987)
  t428 = extract<39:32>(v2987)
  t429 = extract<31:24>(v2987)
  t430 = extract<23:16>(v2987)
  t431 = extract<15:8>(v2987)
  t432 = extract<63:56>(v3000)
  t433 = extract<55:48>(v3000)
  t434 = extract<47:40>(v3000)
  t435 = extract<39:32>(v3000)
  t436 = extract<31:24>(v3000)
  t437 = extract<23:16>(v3000)
  t438 = extract<15:8>(v3000)
  t439 = extract<63:56>(v3015)
  t440 = extract<55:48>(v3015)
  t441 = extract<47:40>(v3015)
  t442 = extract<39:32>(v3015)
  t443 = extract<31:24>(v3015)
  t444 = extract<23:16>(v3015)
  t445 = extract<15:8>(v3015)
  t446 = extract<63:56>(v3032)
  t447 = extract<55:48>(v3032)
  t448 = extract<47:40>(v3032)
  t449 = extract<39:32>(v3032)
  t450 = extract<31:24>(v3032)
  t451 = extract<23:16>(v3032)
  t452 = extract<15:8>(v3032)
  t453 = extract<63:56>(v3045)
  t454 = extract<55:48>(v3045)
  t455 = extract<47:40>(v3045)
  t456 = extract<39:32>(v3045)
  t457 = extract<31:24>(v3045)
  t458 = extract<23:16>(v3045)
  t459 = extract<15:8>(v3045)
  t460 = extract<63:56>(v3058)
  t461 = extract<55:48>(v3058)
  t462 = extract<47:40>(v3058)
  t463 = extract<39:32>(v3058)
  t464 = extract<31:24>(v3058)
  t465 = extract<23:16>(v3058)
  t466 = extract<15:8>(v3058)
  t467 = extract<63:56>(v3071)
  t468 = extract<55:48>(v3071)
  t469 = extract<47:40>(v3071)
  t470 = extract<39:32>(v3071)
  t471 = extract<31:24>(v3071)
  t472 = extract<23:16>(v3071)
  t473 = extract<15:8>(v3071)
  t474 = extract<31:0>(v3030)
  t475 = (v3406 & 0x1ffffff)
  t476 = (v3480 & 0x1ffffff)
  t477 = extract<31:0>(v3536)
  t478 = (extract<31:0>(v3536) & 0x1ffffff)
  t479 = (v3552 & 0x1ffffff)
  t480 = (0x1ffffff & v3552)
  t481 = (v3555 - v3607)
  t482 = extract<31:0>(v3732)
  t483 = extract<31:0>(v3699)
  t484 = (v3844 + v3765)
  t485 = extract<63:56>(v3886)
  t486 = extract<55:48>(v3886)
  t487 = extract<47:40>(v3886)
  t488 = extract<39:32>(v3886)
  t489 = extract<31:24>(v3886)
  t490 = extract<23:16>(v3886)
  t491 = extract<15:8>(v3886)
  t492 = extract<63:56>(v3999)
  t493 = extract<55:48>(v3999)
  t494 = extract<47:40>(v3999)
  t495 = extract<39:32>(v3999)
  t496 = extract<31:24>(v3999)
  t497 = extract<23:16>(v3999)
  t498 = extract<15:8>(v3999)
  t499 = (v4342 - v4349)
  t500 = (extract<31:0>(v4361) & extract<31:0>(v4289))
  t501 = extract<63:56>(v4364)
  t502 = extract<55:48>(v4364)
  t503 = extract<47:40>(v4364)
  t504 = extract<39:32>(v4364)
  t505 = extract<31:24>(v4363)
  t506 = extract<23:16>(v4363)
  t507 = extract<15:8>(v4363)
  t508 = (v4697 - v4704)
  t509 = (0x1 & ((v4633 == 1) ? 0x1 : 0x0))
  t510 = zext<?>(v4725)
  t511 = (extract<31:0>(v4723) & v4726)
  t512 = extract<63:56>(v4770)
  t513 = extract<55:48>(v4770)
  t514 = extract<47:40>(v4770)
  t515 = extract<39:32>(v4770)
  t516 = extract<31:24>(v4769)
  t517 = extract<23:16>(v4769)
  t518 = extract<15:8>(v4769)
  t519 = extract<63:56>(v4799)
  t520 = extract<55:48>(v4799)
  t521 = extract<47:40>(v4799)
  t522 = extract<39:32>(v4799)
  t523 = extract<31:24>(v4799)
  t524 = extract<23:16>(v4799)
  t525 = extract<15:8>(v4799)
  t526 = extract<63:56>(v5012)
  t527 = extract<55:48>(v5012)
  t528 = extract<47:40>(v5012)
  t529 = extract<39:32>(v5012)
  t530 = extract<31:24>(v5012)
  t531 = extract<23:16>(v5012)
  t532 = extract<15:8>(v5012)
  t533 = extract<63:56>(v5052)
  t534 = extract<55:48>(v5052)
  t535 = extract<47:40>(v5052)
  t536 = extract<39:32>(v5052)
  t537 = extract<31:24>(v5052)
  t538 = extract<23:16>(v5052)
  t539 = extract<15:8>(v5052)
  t540 = extract<63:56>(v5134)
  t541 = extract<55:48>(v5134)
  t542 = extract<47:40>(v5134)
  t543 = extract<39:32>(v5134)
  t544 = extract<31:24>(v5134)
  t545 = extract<23:16>(v5134)
  t546 = extract<15:8>(v5134)
  t547 = (extract<31:0>(v5221) & 0x1)
  t548 = extract<63:56>(v5224)
  t549 = extract<55:48>(v5224)
  t550 = extract<47:40>(v5224)
  t551 = extract<39:32>(v5224)
  t552 = extract<31:24>(v5223)
  t553 = extract<23:16>(v5223)
  t554 = extract<15:8>(v5223)
  t555 = extract<63:56>(v5295)
  t556 = extract<55:48>(v5295)
  t557 = extract<47:40>(v5295)
  t558 = extract<39:32>(v5295)
  t559 = extract<31:24>(v5295)
  t560 = extract<23:16>(v5295)
  t561 = extract<15:8>(v5295)
  t562 = extract<63:56>(v5816)
  t563 = extract<55:48>(v5816)
  t564 = extract<47:40>(v5816)
  t565 = extract<39:32>(v5816)
  t566 = extract<31:24>(v5816)
  t567 = extract<23:16>(v5816)
  t568 = extract<15:8>(v5816)
  t569 = extract<31:0>(v5835)
  t570 = (v5837 & 0xcdf8f56)
  t571 = (v5840 + v5840)
  t572 = extract<31:0>((v5835 + v5857))
  t573 = (v5859 & 0x3fffffff)
  t574 = -(v5848)
  t575 = extract<31:0>((v5835 + v5873))
  t576 = (v5881 + 0x2cdf8f56)
  t577 = (v5884 & 0x3fffffff)
  t578 = (extract<31:0>(v5912) & 0x9db3eff)
  t579 = (v5864 - 0x2cdf8f56)
  t580 = (v5893 - v5864)
  t581 = extract<63:56>(v5965)
  t582 = extract<55:48>(v5965)
  t583 = extract<47:40>(v5965)
  t584 = extract<39:32>(v5965)
  t585 = extract<31:24>(v5965)
  t586 = extract<23:16>(v5965)
  t587 = extract<15:8>(v5965)
  t588 = (extract<31:0>(v5903) + extract<31:0>(v5942))
  t589 = extract<31:0>((v5979 + v5987))
  t590 = (v5989 & 0x3fffffff)
  t591 = (v5989 - v5919)
  t592 = (v6002 - extract<31:0>(v5959))
  t593 = (0x3fffffff & v6011)
  t594 = (v5978 & 0x3fffffff)
  t595 = (v5994 - 0x4ed9f7f)
  t596 = (v6020 - v5994)
  t597 = (v5919 + extract<31:0>(v5959))
  t598 = (~(((((((~(v5953) & ~(v5957)) == 1) ? 0x1 : 0x0) & ((v6115 == 1) ? 0x1 : 0x0)) | (((~(v6100) & ~(v6104)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6051) & 0xe))) + ((((v6083 == 1) ? 0x1 : 0x0) | (((v5936 == 1) ? 0x1 : 0x0) & ((v6070 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6044)))
  t599 = zext<?>(v6167)
  t600 = extract<63:56>(v6187)
  t601 = extract<55:48>(v6187)
  t602 = extract<47:40>(v6187)
  t603 = extract<39:32>(v6187)
  t604 = extract<31:24>(v6187)
  t605 = extract<23:16>(v6187)
  t606 = extract<15:8>(v6187)
  t607 = extract<63:56>(v6207)
  t608 = extract<55:48>(v6207)
  t609 = extract<47:40>(v6207)
  t610 = extract<39:32>(v6207)
  t611 = extract<31:24>(v6207)
  t612 = extract<23:16>(v6207)
  t613 = extract<15:8>(v6207)
  t614 = extract<31:0>(v6479)
  t615 = (v6472 - v6465)
  t616 = (extract<31:0>(v6479) + zext<?>(v6505))
  t617 = (v6511 - (v6495 + zext<?>(v6529)))
  t618 = extract<31:0>(v6591)
  t619 = extract<63:56>(v6610)
  t620 = extract<55:48>(v6610)
  t621 = extract<47:40>(v6610)
  t622 = extract<39:32>(v6610)
  t623 = extract<31:24>(v6610)
  t624 = extract<23:16>(v6610)
  t625 = extract<15:8>(v6610)
  t626 = extract<63:56>(v6377)
  t627 = extract<55:48>(v6377)
  t628 = extract<47:40>(v6377)
  t629 = extract<39:32>(v6377)
  t630 = extract<31:24>(v6377)
  t631 = extract<23:16>(v6377)
  t632 = extract<15:8>(v6377)
  t633 = extract<63:56>(v6428)
  t634 = extract<55:48>(v6428)
  t635 = extract<47:40>(v6428)
  t636 = extract<39:32>(v6428)
  t637 = extract<31:24>(v6428)
  t638 = extract<23:16>(v6428)
  t639 = extract<15:8>(v6428)
  t640 = extract<63:56>(v6572)
  t641 = extract<55:48>(v6572)
  t642 = extract<47:40>(v6572)
  t643 = extract<39:32>(v6572)
  t644 = extract<31:24>(v6572)
  t645 = extract<23:16>(v6572)
  t646 = extract<15:8>(v6572)
  t647 = extract<63:56>(v6662)
  t648 = extract<55:48>(v6662)
  t649 = extract<47:40>(v6662)
  t650 = extract<39:32>(v6662)
  t651 = extract<31:24>(v6662)
  t652 = extract<23:16>(v6662)
  t653 = extract<15:8>(v6662)
  t654 = extract<63:56>(v6683)
  t655 = extract<55:48>(v6683)
  t656 = extract<47:40>(v6683)
  t657 = extract<39:32>(v6683)
  t658 = extract<31:24>(v6683)
  t659 = extract<23:16>(v6683)
  t660 = extract<15:8>(v6683)
  t661 = (0x1 | (((v6606 == 0) ? 0x1 : 0x0) & 0xb2))
  t662 = zext<?>(v6860)
  t663 = extract<63:56>(v6889)
  t664 = extract<55:48>(v6889)
  t665 = extract<47:40>(v6889)
  t666 = extract<39:32>(v6889)
  t667 = extract<31:24>(v6889)
  t668 = extract<23:16>(v6889)
  t669 = extract<15:8>(v6889)
  t670 = extract<63:56>(v6956)
  t671 = extract<55:48>(v6956)
  t672 = extract<47:40>(v6956)
  t673 = extract<39:32>(v6956)
  t674 = extract<31:24>(v6956)
  t675 = extract<23:16>(v6956)
  t676 = extract<15:8>(v6956)
  t677 = extract<63:56>(v7068)
  t678 = extract<55:48>(v7068)
  t679 = extract<47:40>(v7068)
  t680 = extract<39:32>(v7068)
  t681 = extract<31:24>(v7068)
  t682 = extract<23:16>(v7068)
  t683 = extract<15:8>(v7068)
  t684 = extract<63:56>(v7123)
  t685 = extract<55:48>(v7123)
  t686 = extract<47:40>(v7123)
  t687 = extract<39:32>(v7123)
  t688 = extract<31:24>(v7123)
  t689 = extract<23:16>(v7123)
  t690 = extract<15:8>(v7123)
  t691 = extract<63:56>(v7270)
  t692 = extract<55:48>(v7270)
  t693 = extract<47:40>(v7270)
  t694 = extract<39:32>(v7270)
  t695 = extract<31:24>(v7270)
  t696 = extract<23:16>(v7270)
  t697 = extract<15:8>(v7270)
  t698 = extract<63:56>(v7278)
  t699 = extract<55:48>(v7278)
  t700 = extract<47:40>(v7278)
  t701 = extract<39:32>(v7278)
  t702 = extract<31:24>(v7278)
  t703 = extract<23:16>(v7278)
  t704 = extract<15:8>(v7278)
  t705 = extract<63:56>(v7310)
  t706 = extract<55:48>(v7310)
  t707 = extract<47:40>(v7310)
  t708 = extract<39:32>(v7310)
  t709 = extract<31:24>(v7310)
  t710 = extract<23:16>(v7310)
  t711 = extract<15:8>(v7310)
  t712 = extract<63:56>(v7308)
  t713 = extract<55:48>(v7308)
  t714 = extract<47:40>(v7308)
  t715 = extract<39:32>(v7308)
  t716 = extract<31:24>(v7308)
  t717 = extract<23:16>(v7308)
  t718 = extract<15:8>(v7308)
  t719 = extract<7:0>(v7456)
  t720 = (0x2 * extract<7:0>(v7456))
  t721 = (0x3 * extract<7:0>(v7456))
  t722 = (0x4 * extract<7:0>(v7456))
  t723 = (0x5 * extract<7:0>(v7456))
  t724 = (0x6 * extract<7:0>(v7456))
  t725 = (0x7 * extract<7:0>(v7456))
  t726 = (0x8 * extract<7:0>(v7456))
  t727 = (0x9 * extract<7:0>(v7456))
  t728 = (0xa * extract<7:0>(v7456))
  t729 = (0xb * extract<7:0>(v7456))
  t730 = (0xc * extract<7:0>(v7456))
  t731 = (0xd * extract<7:0>(v7456))
  t732 = (0xe * extract<7:0>(v7456))
  t733 = (0xf * extract<7:0>(v7456))
  t734 = (0x10 * extract<7:0>(v7456))
  t735 = (0x11 * extract<7:0>(v7456))
  t736 = (0x12 * extract<7:0>(v7456))
  t737 = (0x13 * extract<7:0>(v7456))
  t738 = (0x14 * extract<7:0>(v7456))
  t739 = (0x15 * extract<7:0>(v7456))
  t740 = (0x16 * extract<7:0>(v7456))
  t741 = (0x17 * extract<7:0>(v7456))
  t742 = (0x18 * extract<7:0>(v7456))
  t743 = (0x19 * extract<7:0>(v7456))
  t744 = (0x1a * extract<7:0>(v7456))
  t745 = (0x1b * extract<7:0>(v7456))
  t746 = (0x1c * extract<7:0>(v7456))
  t747 = (0x1d * extract<7:0>(v7456))
  t748 = (0x1e * extract<7:0>(v7456))
  t749 = (0x1f * extract<7:0>(v7456))
  t750 = (0x20 * extract<7:0>(v7456))
  t751 = (0x21 * extract<7:0>(v7456))
  t752 = (0x22 * extract<7:0>(v7456))
  t753 = (0x23 * extract<7:0>(v7456))
  t754 = (0x24 * extract<7:0>(v7456))
  t755 = (0x25 * extract<7:0>(v7456))
  t756 = (0x26 * extract<7:0>(v7456))
  t757 = (0x27 * extract<7:0>(v7456))
  t758 = (0x28 * extract<7:0>(v7456))
  t759 = (0x29 * extract<7:0>(v7456))
  t760 = (0x2a * extract<7:0>(v7456))
  t761 = (0x2b * extract<7:0>(v7456))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142bd208a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423a3476: mov rbp, rsp
    rbp = v2770;

    // 0x1423a3480: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1423a3488: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1423a3494: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1423a34a0: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1423a34cb: mov r8, rcx
    r8 = v2864;

    // 0x1423a34f5: imul rsi, r8
    rsi = v2897;

    // 0x1423a3516: imul rdi, r8
    rdi = v2928;

    // 0x1423a351a: mov r10, r8
    r10 = v2866;

    // 0x1423a353b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1423a354c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1423a3555: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1423a3561: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1423a3569: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1423a3578: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1423a3580: mov r14, qword ptr [r12 + 0xf8]
    r14 = v2053;

    // 0x1423a3588: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1423a3597: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x1423a35a6: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1423a35b5: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1423a35f4: imul rdi, rsi
    rdi = v3143;

    // 0x1423a3640: imul rdx, rsi
    rdx = v3226;

    // 0x1423a366a: imul rsi, r10
    rsi = v3265;

    // 0x1423a3682: mov rsi, r8
    rsi = v3028;

    // 0x1423a3685: mov rax, r8
    rax = v3028;

    // 0x1423a3691: mov rdi, rax
    rdi = v3332;

    // 0x1423a3694: mov rcx, rdx
    rcx = v3333;

    // 0x1423a36a8: mov rax, r8
    rax = v3028;

    // 0x1423a36b9: mov r8, rax
    r8 = v3381;

    // 0x1423a36bc: mov r9, rdx
    r9 = v3382;

    // 0x1423a36c3: mov rax, rsi
    rax = v3314;

    // 0x1423a36cf: mov r10d, r14d
    r10 = t1;

    // 0x1423a36d2: and r10d, r11d
    r10 = t2;

    // 0x1423a36d5: add rax, r8
    rax = v3386;

    // 0x1423a36e4: add rax, rdi
    rax = v3337;

    // 0x1423a36f1: lea ecx, [rax + r14]
    rcx = t3;

    // 0x1423a36f5: mov ebx, ecx
    rbx = t3;

    // 0x1423a36f7: sub ecx, esi
    rcx = t3;

    // 0x1423a36f9: mov rsi, r14
    rsi = v3030;

    // 0x1423a36fc: shr rsi, 0x18
    rsi = t4;

    // 0x1423a3700: mov rdi, rax
    rdi = v3447;

    // 0x1423a3709: and ebx, r11d
    rbx = t5;

    // 0x1423a370c: and ecx, r11d
    rcx = t6;

    // 0x1423a370f: mov rsi, r14
    rsi = v3030;

    // 0x1423a3712: shr rsi, 0x19
    rsi = t7;

    // 0x1423a3716: mov r8, rax
    r8 = v3447;

    // 0x1423a371d: lea r9d, [r8 + rsi]
    r9 = t8;

    // 0x1423a3721: and esi, r11d
    rsi = t9;

    // 0x1423a3737: add r9d, r13d
    r9 = t8;

    // 0x1423a373a: mov ebx, r9d
    rbx = t8;

    // 0x1423a373d: and ebx, r11d
    rbx = t10;

    // 0x1423a3740: sub r9d, edi
    r9 = t8;

    // 0x1423a3743: sub r9d, r10d
    r9 = t8;

    // 0x1423a3746: and r11d, r9d
    r11 = t11;

    // 0x1423a3749: shl r9, 0x19
    r9 = t12;

    // 0x1423a374d: or rcx, r9
    rcx = t13;

    // 0x1423a3753: mov r9, rax
    r9 = v3447;

    // 0x1423a375d: mov rdx, r14
    rdx = v3030;

    // 0x1423a3760: shr r14, 0x31
    r14 = t14;

    // 0x1423a376b: shr rdx, 0x32
    rdx = t15;

    // 0x1423a3778: seta r12b
    r12 = t16;

    // 0x1423a378e: or eax, r12d
    rax = t17;

    // 0x1423a37b2: add r9d, edx
    r9 = t18;

    // 0x1423a37b5: add r9d, eax
    r9 = t19;

    // 0x1423a37b8: sub r9d, ebx
    r9 = t19;

    // 0x1423a37c5: and rdx, rcx
    rdx = t20;

    // 0x1423a37c8: shl r9, 0x32
    r9 = t21;

    // 0x1423a37cc: or rdx, r9
    rdx = t22;

    // 0x1423a37d6: mov rax, qword ptr [rbp - 0x78]
    rax = v2818;

    // 0x1423a37da: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3343;

    // 0x1423a37e1: mov rcx, rdx
    rcx = v3886;

    // 0x1423a37e4: sub rcx, rax
    rcx = t23;

    // 0x1423a37f1: add rdx, rcx
    rdx = t24;

    // 0x1423a3804: mov r12, qword ptr [rbp - 0x20]
    r12 = v3186;

    // 0x1423a3808: imul rdx, r12
    rdx = v3928;

    // 0x1423a380c: sub rcx, rdx
    rcx = t25;

    // 0x1423a3819: add rsi, rcx
    rsi = t26;

    // 0x1423a381c: add rdx, rax
    rdx = t27;

    // 0x1423a3829: add rax, rdx
    rax = t28;

    // 0x1423a382c: imul rsi, qword ptr [rbp - 0x18]
    rsi = v3969;

    // 0x1423a3831: add rax, rsi
    rax = t29;

    // 0x1423a3845: mov r9, qword ptr [rbp - 0x60]
    r9 = v2987;

    // 0x1423a3849: mov rsi, r9
    rsi = v4020;

    // 0x1423a384c: xor rsi, rax
    rsi = t30;

    // 0x1423a384f: imul rsi, rax
    rsi = t31;

    // 0x1423a3853: mov rcx, rsi
    rcx = v4031;

    // 0x1423a3856: shr rcx, 0x3c
    rcx = t32;

    // 0x1423a385a: mov rdx, rsi
    rdx = v4031;

    // 0x1423a385d: shr rdx, 0x20
    rdx = t33;

    // 0x1423a3861: shr rdx, cl
    rdx = t34;

    // 0x1423a386e: mov r8, r9
    r8 = v4020;

    // 0x1423a3871: mov r10, r9
    r10 = v4020;

    // 0x1423a3874: xor r8, rdi
    r8 = t35;

    // 0x1423a3877: imul r8, rdi
    r8 = t36;

    // 0x1423a387b: mov rcx, r8
    rcx = v4073;

    // 0x1423a387e: shr rcx, 0x3c
    rcx = t37;

    // 0x1423a3882: mov r9, r8
    r9 = v4073;

    // 0x1423a3885: shr r9, 0x20
    r9 = t38;

    // 0x1423a3889: shr r9, cl
    r9 = t39;

    // 0x1423a388c: xor rdx, rsi
    rdx = t40;

    // 0x1423a388f: imul rdx, rax
    rdx = t41;

    // 0x1423a3893: xor r9, r8
    r9 = t42;

    // 0x1423a3896: imul r9, rdi
    r9 = t43;

    // 0x1423a389a: xor r9, rdx
    r9 = t44;

    // 0x1423a38a7: add rax, r9
    rax = t45;

    // 0x1423a38b4: mov rdi, r10
    rdi = v4064;

    // 0x1423a38b7: xor rdi, rsi
    rdi = t46;

    // 0x1423a38ba: imul rdi, rsi
    rdi = t47;

    // 0x1423a38be: mov rcx, rdi
    rcx = v4152;

    // 0x1423a38c1: shr rcx, 0x3c
    rcx = t48;

    // 0x1423a38c5: mov r8, rdi
    r8 = v4152;

    // 0x1423a38c8: shr r8, 0x20
    r8 = t49;

    // 0x1423a38cc: shr r8, cl
    r8 = t50;

    // 0x1423a38cf: xor r8, rdi
    r8 = t51;

    // 0x1423a38d2: imul r8, rsi
    r8 = t52;

    // 0x1423a38d6: xor r8, rdx
    r8 = t53;

    // 0x1423a38e3: xor rdi, r8
    rdi = t54;

    // 0x1423a38f0: mov r8, r10
    r8 = v4064;

    // 0x1423a38f3: xor r8, rsi
    r8 = t55;

    // 0x1423a38f6: imul r8, rsi
    r8 = t56;

    // 0x1423a38fa: mov rcx, r8
    rcx = v4219;

    // 0x1423a38fd: shr rcx, 0x3c
    rcx = t57;

    // 0x1423a3901: mov r9, r8
    r9 = v4219;

    // 0x1423a3904: shr r9, 0x20
    r9 = t58;

    // 0x1423a3908: shr r9, cl
    r9 = t59;

    // 0x1423a390b: xor r9, r8
    r9 = t60;

    // 0x1423a390e: imul r9, rsi
    r9 = t61;

    // 0x1423a3912: xor r9, rdx
    r9 = t62;

    // 0x1423a391f: xor rcx, r9
    rcx = t63;

    // 0x1423a3924: or rcx, rdi
    rcx = t64;

    // 0x1423a3927: sete sil
    rsi = t65;

    // 0x1423a3935: mov r8, r10
    r8 = v4064;

    // 0x1423a3938: xor r8, rdi
    r8 = t66;

    // 0x1423a393b: imul r8, rdi
    r8 = t67;

    // 0x1423a393f: mov rcx, r8
    rcx = v4302;

    // 0x1423a3942: shr rcx, 0x3c
    rcx = t68;

    // 0x1423a3946: mov r9, r8
    r9 = v4302;

    // 0x1423a3949: shr r9, 0x20
    r9 = t69;

    // 0x1423a394d: shr r9, cl
    r9 = t70;

    // 0x1423a3950: xor r9, r8
    r9 = t71;

    // 0x1423a3953: imul r9, rdi
    r9 = t72;

    // 0x1423a3957: xor r9, rdx
    r9 = t73;

    // 0x1423a396c: sete cl
    rcx = t74;

    // 0x1423a396f: and ecx, esi
    rcx = t75;

    // 0x1423a3971: mov rbx, rcx
    rbx = v4364;

    // 0x1423a3982: mov r10, qword ptr [rbp - 0x30]
    r10 = v3071;

    // 0x1423a3986: mov rdi, r10
    rdi = v4386;

    // 0x1423a3989: xor rdi, rsi
    rdi = t76;

    // 0x1423a398c: imul rdi, rsi
    rdi = t77;

    // 0x1423a3990: mov rcx, rdi
    rcx = v4397;

    // 0x1423a3993: shr rcx, 0x3c
    rcx = t78;

    // 0x1423a3997: mov rdx, rdi
    rdx = v4397;

    // 0x1423a399a: shr rdx, 0x20
    rdx = t79;

    // 0x1423a399e: shr rdx, cl
    rdx = t80;

    // 0x1423a39ab: mov r9, r10
    r9 = v4386;

    // 0x1423a39ae: mov r11, r10
    r11 = v4386;

    // 0x1423a39b1: xor r9, r8
    r9 = t81;

    // 0x1423a39b4: imul r9, r8
    r9 = t82;

    // 0x1423a39b8: mov rcx, r9
    rcx = v4439;

    // 0x1423a39bb: shr rcx, 0x3c
    rcx = t83;

    // 0x1423a39bf: mov r10, r9
    r10 = v4439;

    // 0x1423a39c2: shr r10, 0x20
    r10 = t84;

    // 0x1423a39c6: shr r10, cl
    r10 = t85;

    // 0x1423a39c9: xor rdx, rdi
    rdx = t86;

    // 0x1423a39cc: imul rdx, rsi
    rdx = t87;

    // 0x1423a39d0: xor r10, r9
    r10 = t88;

    // 0x1423a39d3: imul r10, r8
    r10 = t89;

    // 0x1423a39d7: xor r10, rdx
    r10 = t90;

    // 0x1423a39e4: xor rdi, r10
    rdi = t91;

    // 0x1423a39f1: mov r8, r11
    r8 = v4430;

    // 0x1423a39f4: xor r8, rsi
    r8 = t92;

    // 0x1423a39f7: imul r8, rsi
    r8 = t93;

    // 0x1423a39fb: mov rcx, r8
    rcx = v4517;

    // 0x1423a39fe: shr rcx, 0x3c
    rcx = t94;

    // 0x1423a3a02: mov r9, r8
    r9 = v4517;

    // 0x1423a3a05: shr r9, 0x20
    r9 = t95;

    // 0x1423a3a09: shr r9, cl
    r9 = t96;

    // 0x1423a3a0c: xor r9, r8
    r9 = t97;

    // 0x1423a3a0f: imul r9, rsi
    r9 = t98;

    // 0x1423a3a13: xor r9, rdx
    r9 = t99;

    // 0x1423a3a20: xor rcx, r9
    rcx = t100;

    // 0x1423a3a23: imul rax, rbx
    rax = t101;

    // 0x1423a3a27: mov r13, r15
    r13 = v2831;

    // 0x1423a3a36: mov r10, qword ptr [rbp - 0x28]
    r10 = v3112;

    // 0x1423a3a4b: sub rsi, rax
    rsi = t102;

    // 0x1423a3a4e: imul rsi, r8
    rsi = v4616;

    // 0x1423a3a52: or rcx, rdi
    rcx = t103;

    // 0x1423a3a55: sete bl
    rbx = t104;

    // 0x1423a3a62: mov r8, r11
    r8 = v4430;

    // 0x1423a3a65: xor r8, rdi
    r8 = t105;

    // 0x1423a3a68: imul r8, rdi
    r8 = t106;

    // 0x1423a3a6c: mov rcx, r8
    rcx = v4648;

    // 0x1423a3a6f: shr rcx, 0x3c
    rcx = t107;

    // 0x1423a3a73: mov r9, r8
    r9 = v4648;

    // 0x1423a3a76: shr r9, 0x20
    r9 = t108;

    // 0x1423a3a7a: shr r9, cl
    r9 = t109;

    // 0x1423a3a7d: xor r9, r8
    r9 = t110;

    // 0x1423a3a80: imul r9, rdi
    r9 = t111;

    // 0x1423a3a84: mov r8, r10
    r8 = v4594;

    // 0x1423a3a87: and r8b, bl
    r8 = t112;

    // 0x1423a3a8a: xor r9, rdx
    r9 = t113;

    // 0x1423a3a9c: sete dil
    rdi = t114;

    // 0x1423a3aa0: mov r10, rdi
    r10 = v4721;

    // 0x1423a3aa3: movzx edi, r8b
    rdi = t115;

    // 0x1423a3ab1: mov r9, r11
    r9 = v4430;

    // 0x1423a3ab4: xor r9, r8
    r9 = t116;

    // 0x1423a3ab7: imul r9, r8
    r9 = t117;

    // 0x1423a3abb: mov rcx, r9
    rcx = v4740;

    // 0x1423a3abe: shr rcx, 0x3c
    rcx = t118;

    // 0x1423a3ac2: mov r11, r9
    r11 = v4740;

    // 0x1423a3ac5: shr r11, 0x20
    r11 = t119;

    // 0x1423a3ac9: shr r11, cl
    r11 = t120;

    // 0x1423a3acc: and r10d, edi
    r10 = t121;

    // 0x1423a3ad3: xor r11, r9
    r11 = t122;

    // 0x1423a3ad6: imul r11, r8
    r11 = t123;

    // 0x1423a3ada: xor r11, rdx
    r11 = t124;

    // 0x1423a3ae4: add rsi, rax
    rsi = t125;

    // 0x1423a3ae7: mov rax, r11
    rax = v4799;

    // 0x1423a3aea: sub rax, rsi
    rax = t126;

    // 0x1423a3af7: add r14, rax
    r14 = t127;

    // 0x1423a3afa: imul r14, r10
    r14 = t128;

    // 0x1423a3afe: add r14, rsi
    r14 = t129;

    // 0x1423a3b0b: mov r10, qword ptr [rbp - 0x58]
    r10 = v3000;

    // 0x1423a3b0f: mov rsi, r10
    rsi = v4859;

    // 0x1423a3b12: xor rsi, rdx
    rsi = t130;

    // 0x1423a3b15: imul rsi, rdx
    rsi = t131;

    // 0x1423a3b19: mov rcx, rsi
    rcx = v4870;

    // 0x1423a3b1c: shr rcx, 0x3c
    rcx = t132;

    // 0x1423a3b20: mov rax, rsi
    rax = v4870;

    // 0x1423a3b23: shr rax, 0x20
    rax = t133;

    // 0x1423a3b27: shr rax, cl
    rax = t134;

    // 0x1423a3b2a: xor rax, rsi
    rax = t135;

    // 0x1423a3b37: mov r9, r10
    r9 = v4859;

    // 0x1423a3b3a: xor r9, rdi
    r9 = t136;

    // 0x1423a3b3d: imul r9, rdi
    r9 = t137;

    // 0x1423a3b41: mov rcx, r9
    rcx = v4917;

    // 0x1423a3b44: shr rcx, 0x3c
    rcx = t138;

    // 0x1423a3b48: mov rsi, r9
    rsi = v4917;

    // 0x1423a3b4b: shr rsi, 0x20
    rsi = t139;

    // 0x1423a3b4f: shr rsi, cl
    rsi = t140;

    // 0x1423a3b52: imul rax, rdx
    rax = t141;

    // 0x1423a3b56: xor rsi, r9
    rsi = t142;

    // 0x1423a3b59: imul rsi, rdi
    rsi = t143;

    // 0x1423a3b5d: xor rsi, rax
    rsi = t144;

    // 0x1423a3b6a: mov rdi, r10
    rdi = v4859;

    // 0x1423a3b6d: mov r8, r10
    r8 = v4859;

    // 0x1423a3b70: xor rdi, rdx
    rdi = t145;

    // 0x1423a3b73: imul rdi, rdx
    rdi = t146;

    // 0x1423a3b77: mov rcx, rdi
    rcx = v4981;

    // 0x1423a3b7a: shr rcx, 0x3c
    rcx = t147;

    // 0x1423a3b7e: mov r9, rdi
    r9 = v4981;

    // 0x1423a3b81: shr r9, 0x20
    r9 = t148;

    // 0x1423a3b85: shr r9, cl
    r9 = t149;

    // 0x1423a3b92: xor rcx, rsi
    rcx = t150;

    // 0x1423a3b95: mov r10, rcx
    r10 = v5012;

    // 0x1423a3b9f: xor r9, rdi
    r9 = t151;

    // 0x1423a3ba2: imul r9, rdx
    r9 = t152;

    // 0x1423a3ba6: xor r9, rax
    r9 = t153;

    // 0x1423a3bb3: xor rcx, r9
    rcx = t154;

    // 0x1423a3bb6: mov r9, rcx
    r9 = v5052;

    // 0x1423a3bca: mov rsi, r8
    rsi = v4972;

    // 0x1423a3bcd: mov r11, r8
    r11 = v4972;

    // 0x1423a3bd0: xor rsi, rdx
    rsi = t155;

    // 0x1423a3bd3: imul rsi, rdx
    rsi = t156;

    // 0x1423a3bd7: mov rcx, rsi
    rcx = v5085;

    // 0x1423a3bda: shr rcx, 0x3c
    rcx = t157;

    // 0x1423a3bde: mov rdi, rsi
    rdi = v5085;

    // 0x1423a3be1: shr rdi, 0x20
    rdi = t158;

    // 0x1423a3be5: shr rdi, cl
    rdi = t159;

    // 0x1423a3be8: xor rdi, rsi
    rdi = t160;

    // 0x1423a3beb: imul rdi, rdx
    rdi = t161;

    // 0x1423a3bef: xor rdi, rax
    rdi = t162;

    // 0x1423a3bfc: xor rcx, rdi
    rcx = t163;

    // 0x1423a3bff: mov rsi, rcx
    rsi = v5134;

    // 0x1423a3c09: mov rdx, r12
    rdx = v3953;

    // 0x1423a3c1f: sub r8, r14
    r8 = t164;

    // 0x1423a3c29: imul r8, rcx
    r8 = v5178;

    // 0x1423a3c2d: mov rcx, r9
    rcx = v5059;

    // 0x1423a3c30: or rcx, r10
    rcx = t165;

    // 0x1423a3c33: or rcx, rsi
    rcx = t166;

    // 0x1423a3c3b: sete cl
    rcx = t167;

    // 0x1423a3c3e: and ecx, edx
    rcx = t168;

    // 0x1423a3c40: mov r15, rcx
    r15 = v5224;

    // 0x1423a3c51: mov rsi, r11
    rsi = v5076;

    // 0x1423a3c54: xor rsi, rdx
    rsi = t169;

    // 0x1423a3c57: imul rsi, rdx
    rsi = t170;

    // 0x1423a3c5b: mov rcx, rsi
    rcx = v5255;

    // 0x1423a3c5e: shr rcx, 0x3c
    rcx = t171;

    // 0x1423a3c62: mov r9, rsi
    r9 = v5255;

    // 0x1423a3c65: shr r9, 0x20
    r9 = t172;

    // 0x1423a3c69: shr r9, cl
    r9 = t173;

    // 0x1423a3c6c: xor r9, rsi
    r9 = t174;

    // 0x1423a3c6f: imul r9, rdx
    r9 = t175;

    // 0x1423a3c73: xor r9, rax
    r9 = t176;

    // 0x1423a3c7d: mov rax, r9
    rax = v5295;

    // 0x1423a3c80: sub rax, r14
    rax = t177;

    // 0x1423a3c83: sub rax, r8
    rax = t178;

    // 0x1423a3c90: add rdi, rax
    rdi = t179;

    // 0x1423a3c9d: mov r12, qword ptr [rbp - 0x68]
    r12 = v3084;

    // 0x1423a3ca1: mov r10, r12
    r10 = v5343;

    // 0x1423a3ca4: xor r10, r9
    r10 = v5341;

    // 0x1423a3cab: mov rcx, r10
    rcx = v5354;

    // 0x1423a3cb2: mov rdx, r10
    rdx = v5354;

    // 0x1423a3cc6: mov rbx, r12
    rbx = v5343;

    // 0x1423a3cc9: xor rbx, r11
    rbx = v5383;

    // 0x1423a3cd0: mov rcx, rbx
    rcx = v5394;

    // 0x1423a3cd7: mov rax, rbx
    rax = v5394;

    // 0x1423a3d09: mov r10, r12
    r10 = v5343;

    // 0x1423a3d0c: xor r10, rdx
    r10 = v5461;

    // 0x1423a3d13: mov rcx, r10
    rcx = v5472;

    // 0x1423a3d1a: mov r11, r10
    r11 = v5472;

    // 0x1423a3d3b: imul rdi, r15
    rdi = t180;

    // 0x1423a3d3f: mov r10, qword ptr [rbp - 0x18]
    r10 = v2866;

    // 0x1423a3d49: lea rsi, [r8 + rdi]
    rsi = t181;

    // 0x1423a3d4d: add rsi, r14
    rsi = t182;

    // 0x1423a3d5a: sub rdx, rsi
    rdx = t183;

    // 0x1423a3d65: imul rdx, r11
    rdx = v5555;

    // 0x1423a3d6c: sete r15b
    r15 = t184;

    // 0x1423a3d70: and r15b, r10b
    r15 = t184;

    // 0x1423a3d7d: mov rbx, r12
    rbx = v5343;

    // 0x1423a3d80: mov r10, r12
    r10 = v5343;

    // 0x1423a3d83: xor r10, r9
    r10 = v5596;

    // 0x1423a3d8a: mov rcx, r10
    rcx = v5609;

    // 0x1423a3d91: mov r11, r10
    r11 = v5609;

    // 0x1423a3dc3: mov r11, rbx
    r11 = v5598;

    // 0x1423a3dc6: xor r11, r9
    r11 = v5675;

    // 0x1423a3dcd: mov rcx, r11
    rcx = v5686;

    // 0x1423a3dd4: mov r13, r11
    r13 = v5686;

    // 0x1423a3def: mov rax, r13
    rax = v5735;

    // 0x1423a3df2: sub rax, r14
    rax = t185;

    // 0x1423a3df5: sub rax, r8
    rax = t186;

    // 0x1423a3df8: sub rax, rdi
    rax = t187;

    // 0x1423a3dfb: sub rax, rdx
    rax = t188;

    // 0x1423a3e08: add rcx, rax
    rcx = t189;

    // 0x1423a3e0b: add rsi, qword ptr [rbp - 0x80]
    rsi = t190;

    // 0x1423a3e0f: add rsi, rdx
    rsi = t191;

    // 0x1423a3e20: add rsi, rax
    rsi = t192;

    // 0x1423a3e23: add rsi, rcx
    rsi = v5808;

    // 0x1423a3e2a: mov r10, qword ptr [rbp - 0x58]
    r10 = v3000;

    // 0x1423a3e2e: mov eax, r10d
    rax = t193;

    // 0x1423a3e31: and eax, 0xcdf8f56
    rax = t194;

    // 0x1423a3e36: add eax, eax
    rax = t195;

    // 0x1423a3e3d: lea r11d, [r10 + rcx]
    r11 = t196;

    // 0x1423a3e46: and r11d, edx
    r11 = t197;

    // 0x1423a3e49: neg eax
    rax = t198;

    // 0x1423a3e4b: lea r9d, [r10 + rax]
    r9 = t199;

    // 0x1423a3e4f: add r9d, 0x2cdf8f56
    r9 = t200;

    // 0x1423a3e56: and r9d, edx
    r9 = t201;

    // 0x1423a3e59: mov r8, r10
    r8 = v5835;

    // 0x1423a3e5c: shr r8, 0x1e
    r8 = t202;

    // 0x1423a3e60: mov rsi, r10
    rsi = v5835;

    // 0x1423a3e63: shr rsi, 0x1d
    rsi = t203;

    // 0x1423a3e67: and esi, 0x9db3eff
    rsi = t204;

    // 0x1423a3e72: setb dil
    rdi = t205;

    // 0x1423a3e7b: seta cl
    rcx = t206;

    // 0x1423a3e88: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3293;

    // 0x1423a3e8f: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3999;

    // 0x1423a3e9a: add r8d, edi
    r8 = t207;

    // 0x1423a3ea3: lea eax, [r8 + r11]
    rax = t208;

    // 0x1423a3ea7: mov r15d, eax
    r15 = t208;

    // 0x1423a3eaa: and r15d, edx
    r15 = t209;

    // 0x1423a3ead: sub eax, esi
    rax = t210;

    // 0x1423a3eaf: sub eax, ecx
    rax = t211;

    // 0x1423a3eb1: and edx, eax
    rdx = t212;

    // 0x1423a3eb3: shl rax, 0x1e
    rax = t213;

    // 0x1423a3eb7: or r9, rax
    r9 = t214;

    // 0x1423a3eba: mov rax, r10
    rax = v5835;

    // 0x1423a3ebd: shr rax, 0x3c
    rax = t215;

    // 0x1423a3ec1: shr r10, 0x3b
    r10 = t216;

    // 0x1423a3ec5: and r10b, 0xe
    r10 = t217;

    // 0x1423a3ed0: sete r8b
    r8 = t218;

    // 0x1423a3ed4: and dil, r8b
    rdi = t219;

    // 0x1423a3eda: setb r8b
    r8 = t220;

    // 0x1423a3ede: or r8b, dil
    r8 = t221;

    // 0x1423a3ee4: seta dl
    rdx = t222;

    // 0x1423a3ee7: add esi, ecx
    rsi = t223;

    // 0x1423a3ee9: sete sil
    rsi = t224;

    // 0x1423a3eed: and cl, sil
    rcx = t225;

    // 0x1423a3ef0: or cl, dl
    rcx = t226;

    // 0x1423a3ef2: or cl, r10b
    rcx = t227;

    // 0x1423a3ef5: add r8b, al
    r8 = t228;

    // 0x1423a3f02: and rdx, r9
    rdx = t229;

    // 0x1423a3f05: not cl
    rcx = t230;

    // 0x1423a3f07: add cl, r8b
    rcx = t231;

    // 0x1423a3f0a: movzx eax, cl
    rax = t232;

    // 0x1423a3f0d: shl rax, 0x3c
    rax = t233;

    // 0x1423a3f11: or rdx, rax
    rdx = t234;

    // 0x1423a3f14: mov rax, qword ptr [rbp - 0x38]
    rax = v4596;

    // 0x1423a3f18: or rax, qword ptr [rbp - 0x28]
    rax = t235;

    // 0x1423a3f20: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4364;

    // 0x1423a3f24: or rcx, rax
    rcx = t236;

    // 0x1423a3f2b: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2805;

    // 0x1423a3f32: sub r11, rdx
    r11 = t237;

    // 0x1423a3f35: mov rsi, r11
    rsi = v6227;

    // 0x1423a3f38: imul rsi, rcx
    rsi = t238;

    // 0x1423a3f3c: add rdx, rsi
    rdx = t239;

    // 0x1423a3f3f: mov r10, qword ptr [rbp - 0x20]
    r10 = v5224;

    // 0x1423a3f43: or r10, qword ptr [rbp - 0x50]
    r10 = t240;

    // 0x1423a3f47: mov rax, qword ptr [rbp - 0xd0]
    rax = v3032;

    // 0x1423a3f4e: sub rax, rdx
    rax = t241;

    // 0x1423a3f51: imul rax, r10
    rax = t242;

    // 0x1423a3f55: mov r14, qword ptr [rbp - 0x40]
    r14 = v2831;

    // 0x1423a3f62: mov r8, qword ptr [rbp - 0x68]
    r8 = v3084;

    // 0x1423a3f66: mov rdi, r8
    rdi = v6291;

    // 0x1423a3f6c: sub rdi, rdx
    rdi = t243;

    // 0x1423a3f6f: add rdx, rax
    rdx = t244;

    // 0x1423a3f72: sub rdi, rax
    rdi = t245;

    // 0x1423a3f75: add rax, rsi
    rax = t246;

    // 0x1423a3f78: sub r11, rax
    r11 = t247;

    // 0x1423a3f7b: imul rdi, qword ptr [rbp - 0x48]
    rdi = v6318;

    // 0x1423a3f80: add rdx, rdi
    rdx = t248;

    // 0x1423a3f83: sub r11, rdi
    r11 = t249;

    // 0x1423a3f91: add r11, rdx
    r11 = v6346;

    // 0x1423a3f94: mov r15, qword ptr [rbp - 0xe0]
    r15 = v2972;

    // 0x1423a3f9b: mov rax, qword ptr [rbp - 0xd8]
    rax = v3045;

    // 0x1423a3fa2: sub r15, rax
    r15 = t250;

    // 0x1423a3fa8: mov bl, byte ptr [rbp - 1]
    rbx = t251;

    // 0x1423a3fb3: or rcx, r12
    rcx = v5717;

    // 0x1423a3fba: add r15, rax
    r15 = v6387;

    // 0x1423a3fbd: mov r12, r8
    r12 = v6291;

    // 0x1423a3fc0: mov rdx, r8
    rdx = v6291;

    // 0x1423a3fc3: mov rax, qword ptr [rbp - 0x60]
    rax = v2987;

    // 0x1423a3fc7: or rdx, rax
    rdx = v6440;

    // 0x1423a3fca: lea rsi, [r8 + rax]
    rsi = v6440;

    // 0x1423a3fce: mov rdi, rsi
    rdi = v6449;

    // 0x1423a3fde: mov r8, rax
    r8 = v6440;

    // 0x1423a3fe1: and r8, rdx
    r8 = t252;

    // 0x1423a3fe4: and rdi, rdx
    rdi = t253;

    // 0x1423a3fe7: shr rax, 0x28
    rax = t254;

    // 0x1423a3ff2: or r9d, eax
    r9 = t255;

    // 0x1423a3ff8: adc r12d, eax
    r12 = t256;

    // 0x1423a4001: sbb r12d, r9d
    r12 = t257;

    // 0x1423a4004: shl r12, 0x28
    r12 = t258;

    // 0x1423a4008: or r12, rsi
    r12 = v6544;

    // 0x1423a400b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3015;

    // 0x1423a4012: sub rdx, r12
    rdx = t259;

    // 0x1423a4019: add rdx, r12
    rdx = v6551;

    // 0x1423a401c: mov rax, qword ptr [rbp - 0x90]
    rax = v5134;

    // 0x1423a4023: or rax, qword ptr [rbp - 0x98]
    rax = t260;

    // 0x1423a402a: mov dil, byte ptr [rbp - 2]
    rdi = t261;

    // 0x1423a402e: or bl, dil
    rbx = t251;

    // 0x1423a4031: mov r8d, ebx
    r8 = t262;

    // 0x1423a4034: or rax, qword ptr [rbp - 0xa0]
    rax = t263;

    // 0x1423a403b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x1423a403f: mov rax, qword ptr [rbp - 0x18]
    rax = v5816;

    // 0x1423a4055: setne cl
    rcx = t264;

    // 0x1423a4058: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3058;

    // 0x1423a405f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3071;

    // 0x1423a4063: sub rdx, r15
    rdx = t265;

    // 0x1423a406a: mov rax, qword ptr [rbp - 0x10]
    rax = v6207;

    // 0x1423a406e: imul rax, rdx
    rax = t266;

    // 0x1423a4076: add r15, rax
    r15 = t267;

    // 0x1423a4086: sub rsi, r15
    rsi = t268;

    // 0x1423a4093: add rdx, rsi
    rdx = t269;

    // 0x1423a4096: imul rdx, r10
    rdx = t270;

    // 0x1423a40ab: mov r12, qword ptr [rbp - 0x38]
    r12 = v6187;

    // 0x1423a40af: imul rbx, r12
    rbx = t271;

    // 0x1423a40bd: add r11, rbx
    r11 = t272;

    // 0x1423a40c0: imul r11, qword ptr [rbp - 0x50]
    r11 = v6755;

    // 0x1423a40c5: or cl, dil
    rcx = t264;

    // 0x1423a40c8: and cl, r8b
    rcx = t273;

    // 0x1423a40cb: mov r9, qword ptr [rbp - 0x108]
    r9 = v3097;

    // 0x1423a40d2: sub r9, r15
    r9 = t274;

    // 0x1423a40d5: sub r9, rdx
    r9 = t275;

    // 0x1423a40d8: mov rax, qword ptr [rbp - 0x48]
    rax = v5563;

    // 0x1423a40dc: imul r9, rax
    r9 = v6791;

    // 0x1423a40e0: sub rbx, r11
    rbx = t276;

    // 0x1423a40ed: add rsi, rbx
    rsi = t277;

    // 0x1423a40f0: mov r14, qword ptr [rbp - 0x20]
    r14 = v5224;

    // 0x1423a40f4: imul rsi, r14
    rsi = t278;

    // 0x1423a40f8: sub rbx, rsi
    rbx = t279;

    // 0x1423a4105: add rdi, rbx
    rdi = t280;

    // 0x1423a4108: imul rdi, rax
    rdi = v6839;

    // 0x1423a410f: or r8b, cl
    r8 = t281;

    // 0x1423a4112: movzx ecx, r8b
    rcx = t282;

    // 0x1423a4116: mov r10, qword ptr [rbp - 0x88]
    r10 = v5717;

    // 0x1423a411d: or rcx, r10
    rcx = v6862;

    // 0x1423a4120: mov r8, qword ptr [rbp - 0x100]
    r8 = v3028;

    // 0x1423a4127: mov rax, qword ptr [rbp - 0xc8]
    rax = v3886;

    // 0x1423a412e: sub r8, rax
    r8 = t283;

    // 0x1423a4131: imul r8, rcx
    r8 = t284;

    // 0x1423a4135: add r8, rax
    r8 = t285;

    // 0x1423a4138: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x1423a4143: add r15, rdx
    r15 = t286;

    // 0x1423a4146: add rdx, qword ptr [rbp - 0x10]
    rdx = t287;

    // 0x1423a414a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6662;

    // 0x1423a414e: sub rcx, rdx
    rcx = t288;

    // 0x1423a4151: add r15, r9
    r15 = t289;

    // 0x1423a4154: sub rcx, r9
    rcx = t290;

    // 0x1423a415b: add rcx, r15
    rcx = v6936;

    // 0x1423a4165: mov r15, rax
    r15 = v6897;

    // 0x1423a4176: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x1423a417a: mov rdx, rax
    rdx = v6986;

    // 0x1423a418d: add r8, qword ptr [rbp - 0xa8]
    r8 = t291;

    // 0x1423a4194: imul r8, r14
    r8 = t292;

    // 0x1423a4198: sub rdx, r8
    rdx = t293;

    // 0x1423a41a5: add r9, rdx
    r9 = t294;

    // 0x1423a41a8: add r9, r13
    r9 = t295;

    // 0x1423a41ab: add r8, rcx
    r8 = t296;

    // 0x1423a41b8: add rcx, r8
    rcx = t297;

    // 0x1423a41bf: add rcx, r9
    rcx = v7056;

    // 0x1423a41d3: add rcx, qword ptr [rbp - 0xb8]
    rcx = t298;

    // 0x1423a41da: imul rcx, qword ptr [rbp - 0x28]
    rcx = t299;

    // 0x1423a41df: mov r8, qword ptr [rbp - 0x78]
    r8 = v2818;

    // 0x1423a41e3: mov r9, rax
    r9 = v6986;

    // 0x1423a41f6: add rdx, rcx
    rdx = t300;

    // 0x1423a420a: imul rcx, r12
    rcx = t301;

    // 0x1423a420e: sub rbx, rdi
    rbx = t302;

    // 0x1423a421b: lea rdx, [rbx + rax]
    rdx = t303;

    // 0x1423a421f: add rdx, 0x9928b
    rdx = t304;

    // 0x1423a422a: add rcx, r8
    rcx = t305;

    // 0x1423a422d: add rcx, r11
    rcx = t306;

    // 0x1423a4230: add rcx, rsi
    rcx = t307;

    // 0x1423a4233: add rcx, rdi
    rcx = t308;

    // 0x1423a4236: add rcx, rdx
    rcx = v7196;

    // 0x1423a4243: add rax, rcx
    rax = t309;

    // 0x1423a4246: add rax, qword ptr [rbp - 0x18]
    rax = t310;

    // 0x1423a424a: mov r12, r15
    r12 = v6975;

    // 0x1423a4254: pop rbp
    rbp = v2057;

    // 0x140397cce: mov rsp, r12
    rsp = v7230;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6377;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6428;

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
    r9 = v6572;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6889;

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
    rdx = v6956;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7264;

    // 0x14014ff7b: mov rax, rcx
    rax = v7258;

    // 0x14014ff88: mov r10, rsi
    r10 = v7392;

    // 0x14014ff8b: imul r10, r8
    r10 = t311;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7400;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t312;

    // 0x14014ff96: mov rcx, r10
    rcx = v7400;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t313;

    // 0x14014ff9d: shr rbx, cl
    rbx = t314;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7314;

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
    rdx = v7456;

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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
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

    // 0x140437474: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142bd209b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142bd20ac: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423a3475: push rbp
    *(uint8_t*)0x7fff001fee37 = t383;
    *(uint8_t*)0x7fff001fee36 = t384;
    *(uint8_t*)0x7fff001fee35 = t385;
    *(uint8_t*)0x7fff001fee34 = t386;
    *(uint8_t*)0x7fff001fee33 = t387;
    *(uint8_t*)0x7fff001fee32 = t388;
    *(uint8_t*)0x7fff001fee31 = t389;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423a3484: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x2e;
    *(uint8_t*)0x7fff001fedb6 = 0xaf;
    *(uint8_t*)0x7fff001fedb5 = 0x46;
    *(uint8_t*)0x7fff001fedb4 = 0xfd;
    *(uint8_t*)0x7fff001fedb3 = 0xc9;
    *(uint8_t*)0x7fff001fedb2 = 0x9;
    *(uint8_t*)0x7fff001fedb1 = 0xe3;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1423a348d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t411;
    *(uint8_t*)0x7fff001fed4e = t412;
    *(uint8_t*)0x7fff001fed4d = t413;
    *(uint8_t*)0x7fff001fed4c = t414;
    *(uint8_t*)0x7fff001fed4b = t415;
    *(uint8_t*)0x7fff001fed4a = t416;
    *(uint8_t*)0x7fff001fed49 = t417;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x1423a349c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x1423a34b2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1513f33da6b86a45;

    // 0x1423a34b5: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1423a34c5: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1513f33da6b86a46;

    // 0x1423a351d: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2866;

    // 0x1423a3538: cmp r15, rax
    *(bytes<0>*)<sym> = 0xad00f9ff267a7a2e;

    // 0x1423a3540: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t418;
    *(uint8_t*)0x7fff001fed56 = t419;
    *(uint8_t*)0x7fff001fed55 = t420;
    *(uint8_t*)0x7fff001fed54 = t421;
    *(uint8_t*)0x7fff001fed53 = t422;
    *(uint8_t*)0x7fff001fed52 = t423;
    *(uint8_t*)0x7fff001fed51 = t424;
    *(uint64_t*)0x7fff001fed50 = v2972;

    // 0x1423a3551: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t425;
    *(uint8_t*)0x7fff001fedd6 = t426;
    *(uint8_t*)0x7fff001fedd5 = t427;
    *(uint8_t*)0x7fff001fedd4 = t428;
    *(uint8_t*)0x7fff001fedd3 = t429;
    *(uint8_t*)0x7fff001fedd2 = t430;
    *(uint8_t*)0x7fff001fedd1 = t431;
    *(uint64_t*)0x7fff001fedd0 = v2987;

    // 0x1423a355d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t432;
    *(uint8_t*)0x7fff001fedde = t433;
    *(uint8_t*)0x7fff001feddd = t434;
    *(uint8_t*)0x7fff001feddc = t435;
    *(uint8_t*)0x7fff001feddb = t436;
    *(uint8_t*)0x7fff001fedda = t437;
    *(uint8_t*)0x7fff001fedd9 = t438;
    *(uint64_t*)0x7fff001fedd8 = v3000;

    // 0x1423a3571: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t439;
    *(uint8_t*)0x7fff001fed46 = t440;
    *(uint8_t*)0x7fff001fed45 = t441;
    *(uint8_t*)0x7fff001fed44 = t442;
    *(uint8_t*)0x7fff001fed43 = t443;
    *(uint8_t*)0x7fff001fed42 = t444;
    *(uint8_t*)0x7fff001fed41 = t445;
    *(uint64_t*)0x7fff001fed40 = v3015;

    // 0x1423a3590: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t446;
    *(uint8_t*)0x7fff001fed66 = t447;
    *(uint8_t*)0x7fff001fed65 = t448;
    *(uint8_t*)0x7fff001fed64 = t449;
    *(uint8_t*)0x7fff001fed63 = t450;
    *(uint8_t*)0x7fff001fed62 = t451;
    *(uint8_t*)0x7fff001fed61 = t452;
    *(uint64_t*)0x7fff001fed60 = v3032;

    // 0x1423a359f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t453;
    *(uint8_t*)0x7fff001fed5e = t454;
    *(uint8_t*)0x7fff001fed5d = t455;
    *(uint8_t*)0x7fff001fed5c = t456;
    *(uint8_t*)0x7fff001fed5b = t457;
    *(uint8_t*)0x7fff001fed5a = t458;
    *(uint8_t*)0x7fff001fed59 = t459;
    *(uint64_t*)0x7fff001fed58 = v3045;

    // 0x1423a35ae: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t460;
    *(uint8_t*)0x7fff001fed3e = t461;
    *(uint8_t*)0x7fff001fed3d = t462;
    *(uint8_t*)0x7fff001fed3c = t463;
    *(uint8_t*)0x7fff001fed3b = t464;
    *(uint8_t*)0x7fff001fed3a = t465;
    *(uint8_t*)0x7fff001fed39 = t466;
    *(uint64_t*)0x7fff001fed38 = v3058;

    // 0x1423a35bd: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t467;
    *(uint8_t*)0x7fff001fee06 = t468;
    *(uint8_t*)0x7fff001fee05 = t469;
    *(uint8_t*)0x7fff001fee04 = t470;
    *(uint8_t*)0x7fff001fee03 = t471;
    *(uint8_t*)0x7fff001fee02 = t472;
    *(uint8_t*)0x7fff001fee01 = t473;
    *(uint64_t*)0x7fff001fee00 = v3071;

    // 0x1423a35c5: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3084;

    // 0x1423a35cd: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3097;

    // 0x1423a35dd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3112;

    // 0x1423a3602: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x75e269054574431d;

    // 0x1423a3605: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1423a3615: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x75e269054574431e;

    // 0x1423a361c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3186;

    // 0x1423a3671: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xb3;
    *(uint8_t*)0x7fff001fed76 = 0x6b;
    *(uint8_t*)0x7fff001fed75 = 0x7d;
    *(uint8_t*)0x7fff001fed74 = 0x3b;
    *(uint8_t*)0x7fff001fed73 = 0xea;
    *(uint8_t*)0x7fff001fed72 = 0x2;
    *(uint8_t*)0x7fff001fed71 = 0x2a;
    *(uint64_t*)0x7fff001fed70 = v3293;

    // 0x1423a36a4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3343;

    // 0x1423a36ab: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3028;

    // 0x1423a36cf: mov r10d, r14d
    *(bytes<0>*)<sym> = t474;

    // 0x1423a36d2: and r10d, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x1423a36f1: lea ecx, [rax + r14]
    *(bytes<0>*)<sym> = t474;

    // 0x1423a3709: and ebx, r11d
    *(bytes<0>*)<sym> = t476;

    // 0x1423a370c: and ecx, r11d
    *(bytes<0>*)<sym> = t476;

    // 0x1423a371d: lea r9d, [r8 + rsi]
    *(bytes<0>*)<sym> = t477;

    // 0x1423a3721: and esi, r11d
    *(bytes<0>*)<sym> = t478;

    // 0x1423a3727: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423a3731: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423a373d: and ebx, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x1423a3746: and r11d, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x1423a376f: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1423a3776: cmp esi, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x1423a3781: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423a378e: or eax, r12d
    *(bytes<0>*)<sym> = t482;

    // 0x1423a3793: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423a37a1: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423a37b2: add r9d, edx
    *(bytes<0>*)<sym> = t483;

    // 0x1423a37b5: add r9d, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1423a37cf: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t485;
    *(uint8_t*)0x7fff001fed6e = t486;
    *(uint8_t*)0x7fff001fed6d = t487;
    *(uint8_t*)0x7fff001fed6c = t488;
    *(uint8_t*)0x7fff001fed6b = t489;
    *(uint8_t*)0x7fff001fed6a = t490;
    *(uint8_t*)0x7fff001fed69 = t491;
    *(uint64_t*)0x7fff001fed68 = v3886;

    // 0x1423a3834: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t492;
    *(uint8_t*)0x7fff001fed86 = t493;
    *(uint8_t*)0x7fff001fed85 = t494;
    *(uint8_t*)0x7fff001fed84 = t495;
    *(uint8_t*)0x7fff001fed83 = t496;
    *(uint8_t*)0x7fff001fed82 = t497;
    *(uint8_t*)0x7fff001fed81 = t498;
    *(uint64_t*)0x7fff001fed80 = v3999;

    // 0x1423a3964: cmp r9, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x1423a396f: and ecx, esi
    *(bytes<0>*)<sym> = t500;

    // 0x1423a3974: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t501;
    *(uint8_t*)0x7fff001fee26 = t502;
    *(uint8_t*)0x7fff001fee25 = t503;
    *(uint8_t*)0x7fff001fee24 = t504;
    *(uint8_t*)0x7fff001fee23 = t505;
    *(uint8_t*)0x7fff001fee22 = t506;
    *(uint8_t*)0x7fff001fee21 = t507;
    *(uint64_t*)0x7fff001fee20 = v4364;

    // 0x1423a3a30: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xb2;

    // 0x1423a3a3d: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4596;

    // 0x1423a3a99: cmp r9, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x1423a3aa3: movzx edi, r8b
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x1423a3acc: and r10d, edi
    *(bytes<0>*)<sym> = t511;

    // 0x1423a3acf: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t512;
    *(uint8_t*)0x7fff001fee0e = t513;
    *(uint8_t*)0x7fff001fee0d = t514;
    *(uint8_t*)0x7fff001fee0c = t515;
    *(uint8_t*)0x7fff001fee0b = t516;
    *(uint8_t*)0x7fff001fee0a = t517;
    *(uint8_t*)0x7fff001fee09 = t518;
    *(uint64_t*)0x7fff001fee08 = v4770;

    // 0x1423a3add: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t519;
    *(uint8_t*)0x7fff001fed7e = t520;
    *(uint8_t*)0x7fff001fed7d = t521;
    *(uint8_t*)0x7fff001fed7c = t522;
    *(uint8_t*)0x7fff001fed7b = t523;
    *(uint8_t*)0x7fff001fed7a = t524;
    *(uint8_t*)0x7fff001fed79 = t525;
    *(uint64_t*)0x7fff001fed78 = v4799;

    // 0x1423a3b98: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t526;
    *(uint8_t*)0x7fff001fed9e = t527;
    *(uint8_t*)0x7fff001fed9d = t528;
    *(uint8_t*)0x7fff001fed9c = t529;
    *(uint8_t*)0x7fff001fed9b = t530;
    *(uint8_t*)0x7fff001fed9a = t531;
    *(uint8_t*)0x7fff001fed99 = t532;
    *(uint64_t*)0x7fff001fed98 = v5012;

    // 0x1423a3bb9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t533;
    *(uint8_t*)0x7fff001fed96 = t534;
    *(uint8_t*)0x7fff001fed95 = t535;
    *(uint8_t*)0x7fff001fed94 = t536;
    *(uint8_t*)0x7fff001fed93 = t537;
    *(uint8_t*)0x7fff001fed92 = t538;
    *(uint8_t*)0x7fff001fed91 = t539;
    *(uint64_t*)0x7fff001fed90 = v5052;

    // 0x1423a3c02: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t540;
    *(uint8_t*)0x7fff001feda6 = t541;
    *(uint8_t*)0x7fff001feda5 = t542;
    *(uint8_t*)0x7fff001feda4 = t543;
    *(uint8_t*)0x7fff001feda3 = t544;
    *(uint8_t*)0x7fff001feda2 = t545;
    *(uint8_t*)0x7fff001feda1 = t546;
    *(uint64_t*)0x7fff001feda0 = v5134;

    // 0x1423a3c11: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0xc4;
    *(uint8_t*)0x7fff001fedf6 = 0xa6;
    *(uint8_t*)0x7fff001fedf5 = 0xfd;
    *(uint8_t*)0x7fff001fedf4 = 0xbd;
    *(uint8_t*)0x7fff001fedf3 = 0x5b;
    *(uint8_t*)0x7fff001fedf2 = 0x58;
    *(uint8_t*)0x7fff001fedf1 = 0xc1;
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x1423a3c25: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5186;

    // 0x1423a3c3e: and ecx, edx
    *(bytes<0>*)<sym> = t547;

    // 0x1423a3c43: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t548;
    *(uint8_t*)0x7fff001fee16 = t549;
    *(uint8_t*)0x7fff001fee15 = t550;
    *(uint8_t*)0x7fff001fee14 = t551;
    *(uint8_t*)0x7fff001fee13 = t552;
    *(uint8_t*)0x7fff001fee12 = t553;
    *(uint8_t*)0x7fff001fee11 = t554;
    *(uint64_t*)0x7fff001fee10 = v5224;

    // 0x1423a3c76: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t555;
    *(uint8_t*)0x7fff001fed8e = t556;
    *(uint8_t*)0x7fff001fed8d = t557;
    *(uint8_t*)0x7fff001fed8c = t558;
    *(uint8_t*)0x7fff001fed8b = t559;
    *(uint8_t*)0x7fff001fed8a = t560;
    *(uint8_t*)0x7fff001fed89 = t561;
    *(uint64_t*)0x7fff001fed88 = v5295;

    // 0x1423a3d61: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5563;

    // 0x1423a3db2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb90da41ebe7cd03d;

    // 0x1423a3e26: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t562;
    *(uint8_t*)0x7fff001fee1e = t563;
    *(uint8_t*)0x7fff001fee1d = t564;
    *(uint8_t*)0x7fff001fee1c = t565;
    *(uint8_t*)0x7fff001fee1b = t566;
    *(uint8_t*)0x7fff001fee1a = t567;
    *(uint8_t*)0x7fff001fee19 = t568;
    *(uint64_t*)0x7fff001fee18 = v5816;

    // 0x1423a3e2e: mov eax, r10d
    *(bytes<0>*)<sym> = t569;

    // 0x1423a3e31: and eax, 0xcdf8f56
    *(bytes<0>*)<sym> = t570;

    // 0x1423a3e36: add eax, eax
    *(bytes<0>*)<sym> = t571;

    // 0x1423a3e3d: lea r11d, [r10 + rcx]
    *(bytes<0>*)<sym> = t572;

    // 0x1423a3e46: and r11d, edx
    *(bytes<0>*)<sym> = t573;

    // 0x1423a3e49: neg eax
    *(bytes<0>*)<sym> = t574;

    // 0x1423a3e4b: lea r9d, [r10 + rax]
    *(bytes<0>*)<sym> = t575;

    // 0x1423a3e4f: add r9d, 0x2cdf8f56
    *(bytes<0>*)<sym> = t576;

    // 0x1423a3e56: and r9d, edx
    *(bytes<0>*)<sym> = t577;

    // 0x1423a3e67: and esi, 0x9db3eff
    *(bytes<0>*)<sym> = t578;

    // 0x1423a3e6f: cmp r11d, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x1423a3e78: cmp r9d, r11d
    *(bytes<0>*)<sym> = t580;

    // 0x1423a3e96: mov qword ptr [rax + r11], rbx
    *(uint8_t*)0x7fff001ff00f = t581;
    *(uint8_t*)0x7fff001ff00e = t582;
    *(uint8_t*)0x7fff001ff00d = t583;
    *(uint8_t*)0x7fff001ff00c = t584;
    *(uint8_t*)0x7fff001ff00b = t585;
    *(uint8_t*)0x7fff001ff00a = t586;
    *(uint8_t*)0x7fff001ff009 = t587;
    *(uint64_t*)0x7fff001ff008 = v5965;

    // 0x1423a3e9a: add r8d, edi
    *(bytes<0>*)<sym> = t588;

    // 0x1423a3ea3: lea eax, [r8 + r11]
    *(bytes<0>*)<sym> = t589;

    // 0x1423a3eaa: and r15d, edx
    *(bytes<0>*)<sym> = t590;

    // 0x1423a3ead: sub eax, esi
    *(bytes<0>*)<sym> = t591;

    // 0x1423a3eaf: sub eax, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x1423a3eb1: and edx, eax
    *(bytes<0>*)<sym> = t593;

    // 0x1423a3ec9: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t594;

    // 0x1423a3ed7: cmp r15d, r11d
    *(bytes<0>*)<sym> = t595;

    // 0x1423a3ee1: cmp edx, r15d
    *(bytes<0>*)<sym> = t596;

    // 0x1423a3ee7: add esi, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x1423a3f0a: movzx eax, cl
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x1423a3f1c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t600;
    *(uint8_t*)0x7fff001fedfe = t601;
    *(uint8_t*)0x7fff001fedfd = t602;
    *(uint8_t*)0x7fff001fedfc = t603;
    *(uint8_t*)0x7fff001fedfb = t604;
    *(uint8_t*)0x7fff001fedfa = t605;
    *(uint8_t*)0x7fff001fedf9 = t606;
    *(uint64_t*)0x7fff001fedf8 = v6187;

    // 0x1423a3f27: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t607;
    *(uint8_t*)0x7fff001fee26 = t608;
    *(uint8_t*)0x7fff001fee25 = t609;
    *(uint8_t*)0x7fff001fee24 = t610;
    *(uint8_t*)0x7fff001fee23 = t611;
    *(uint8_t*)0x7fff001fee22 = t612;
    *(uint8_t*)0x7fff001fee21 = t613;
    *(uint64_t*)0x7fff001fee20 = v6207;

    // 0x1423a3f86: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5717;

    // 0x1423a3ff2: or r9d, eax
    *(bytes<0>*)<sym> = t614;

    // 0x1423a3ff5: cmp rdi, r8
    *(bytes<0>*)<sym> = t615;

    // 0x1423a3ff8: adc r12d, eax
    *(bytes<0>*)<sym> = t616;

    // 0x1423a3ffe: cmp rdi, rsi
    *(bytes<0>*)<sym> = v6472;

    // 0x1423a4001: sbb r12d, r9d
    *(bytes<0>*)<sym> = t617;

    // 0x1423a4031: mov r8d, ebx
    *(bytes<0>*)<sym> = t618;

    // 0x1423a4043: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t619;
    *(uint8_t*)0x7fff001fee46 = t620;
    *(uint8_t*)0x7fff001fee45 = t621;
    *(uint8_t*)0x7fff001fee44 = t622;
    *(uint8_t*)0x7fff001fee43 = t623;
    *(uint8_t*)0x7fff001fee42 = t624;
    *(uint8_t*)0x7fff001fee41 = t625;
    *(uint64_t*)0x7fff001fee40 = v6610;

    // 0x1423a4046: mov qword ptr [rcx + 8], r11
    *(uint8_t*)0x7fff001fee4f = t626;
    *(uint8_t*)0x7fff001fee4e = t627;
    *(uint8_t*)0x7fff001fee4d = t628;
    *(uint8_t*)0x7fff001fee4c = t629;
    *(uint8_t*)0x7fff001fee4b = t630;
    *(uint8_t*)0x7fff001fee4a = t631;
    *(uint8_t*)0x7fff001fee49 = t632;
    *(uint64_t*)0x7fff001fee48 = v6377;

    // 0x1423a404a: mov qword ptr [rcx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t633;
    *(uint8_t*)0x7fff001fee76 = t634;
    *(uint8_t*)0x7fff001fee75 = t635;
    *(uint8_t*)0x7fff001fee74 = t636;
    *(uint8_t*)0x7fff001fee73 = t637;
    *(uint8_t*)0x7fff001fee72 = t638;
    *(uint8_t*)0x7fff001fee71 = t639;
    *(uint64_t*)0x7fff001fee70 = v6428;

    // 0x1423a404e: mov qword ptr [rcx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t640;
    *(uint8_t*)0x7fff001fef2e = t641;
    *(uint8_t*)0x7fff001fef2d = t642;
    *(uint8_t*)0x7fff001fef2c = t643;
    *(uint8_t*)0x7fff001fef2b = t644;
    *(uint8_t*)0x7fff001fef2a = t645;
    *(uint8_t*)0x7fff001fef29 = t646;
    *(uint64_t*)0x7fff001fef28 = v6572;

    // 0x1423a4066: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t647;
    *(uint8_t*)0x7fff001fee06 = t648;
    *(uint8_t*)0x7fff001fee05 = t649;
    *(uint8_t*)0x7fff001fee04 = t650;
    *(uint8_t*)0x7fff001fee03 = t651;
    *(uint8_t*)0x7fff001fee02 = t652;
    *(uint8_t*)0x7fff001fee01 = t653;
    *(uint64_t*)0x7fff001fee00 = v6662;

    // 0x1423a4072: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t654;
    *(uint8_t*)0x7fff001fee26 = t655;
    *(uint8_t*)0x7fff001fee25 = t656;
    *(uint8_t*)0x7fff001fee24 = t657;
    *(uint8_t*)0x7fff001fee23 = t658;
    *(uint8_t*)0x7fff001fee22 = t659;
    *(uint8_t*)0x7fff001fee21 = t660;
    *(uint64_t*)0x7fff001fee20 = v6683;

    // 0x1423a4112: movzx ecx, r8b
    *(bytes<0>*)<sym> = t661;
    *(bytes<0>*)<sym> = t662;

    // 0x1423a413c: mov qword ptr [rax + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t663;
    *(uint8_t*)0x7fff001fef36 = t664;
    *(uint8_t*)0x7fff001fef35 = t665;
    *(uint8_t*)0x7fff001fef34 = t666;
    *(uint8_t*)0x7fff001fef33 = t667;
    *(uint8_t*)0x7fff001fef32 = t668;
    *(uint8_t*)0x7fff001fef31 = t669;
    *(uint64_t*)0x7fff001fef30 = v6889;

    // 0x1423a415e: mov qword ptr [rax + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t670;
    *(uint8_t*)0x7fff001fefb6 = t671;
    *(uint8_t*)0x7fff001fefb5 = t672;
    *(uint8_t*)0x7fff001fefb4 = t673;
    *(uint8_t*)0x7fff001fefb3 = t674;
    *(uint8_t*)0x7fff001fefb2 = t675;
    *(uint8_t*)0x7fff001fefb1 = t676;
    *(uint64_t*)0x7fff001fefb0 = v6956;

    // 0x1423a41c2: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t677;
    *(uint8_t*)0x7fff001fefde = t678;
    *(uint8_t*)0x7fff001fefdd = t679;
    *(uint8_t*)0x7fff001fefdc = t680;
    *(uint8_t*)0x7fff001fefdb = t681;
    *(uint8_t*)0x7fff001fefda = t682;
    *(uint8_t*)0x7fff001fefd9 = t683;
    *(uint64_t*)0x7fff001fefd8 = v7068;

    // 0x1423a41f9: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t684;
    *(uint8_t*)0x7fff001fefe6 = t685;
    *(uint8_t*)0x7fff001fefe5 = t686;
    *(uint8_t*)0x7fff001fefe4 = t687;
    *(uint8_t*)0x7fff001fefe3 = t688;
    *(uint8_t*)0x7fff001fefe2 = t689;
    *(uint8_t*)0x7fff001fefe1 = t690;
    *(uint64_t*)0x7fff001fefe0 = v7123;

    // 0x140397cd1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x140397cd6;

    // 0x140397cde: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x7c;
    *(uint64_t*)0x7fff001feff8 = 0x140397ce2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t691;
    *(uint8_t*)0x7fff001feff6 = t692;
    *(uint8_t*)0x7fff001feff5 = t693;
    *(uint8_t*)0x7fff001feff4 = t694;
    *(uint8_t*)0x7fff001feff3 = t695;
    *(uint8_t*)0x7fff001feff2 = t696;
    *(uint8_t*)0x7fff001feff1 = t697;
    *(uint64_t*)0x7fff001feff0 = v7270;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t698;
    *(uint8_t*)0x7fff001fefee = t699;
    *(uint8_t*)0x7fff001fefed = t700;
    *(uint8_t*)0x7fff001fefec = t701;
    *(uint8_t*)0x7fff001fefeb = t702;
    *(uint8_t*)0x7fff001fefea = t703;
    *(uint8_t*)0x7fff001fefe9 = t704;
    *(uint64_t*)0x7fff001fefe8 = v7278;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t705;
    *(uint8_t*)0x7fff001fefe6 = t706;
    *(uint8_t*)0x7fff001fefe5 = t707;
    *(uint8_t*)0x7fff001fefe4 = t708;
    *(uint8_t*)0x7fff001fefe3 = t709;
    *(uint8_t*)0x7fff001fefe2 = t710;
    *(uint8_t*)0x7fff001fefe1 = t711;
    *(uint64_t*)0x7fff001fefe0 = v7310;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t712;
    *(uint8_t*)0x7fff001fefde = t713;
    *(uint8_t*)0x7fff001fefdd = t714;
    *(uint8_t*)0x7fff001fefdc = t715;
    *(uint8_t*)0x7fff001fefdb = t716;
    *(uint8_t*)0x7fff001fefda = t717;
    *(uint8_t*)0x7fff001fefd9 = t718;
    *(uint64_t*)0x7fff001fefd8 = v7308;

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
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;
```
