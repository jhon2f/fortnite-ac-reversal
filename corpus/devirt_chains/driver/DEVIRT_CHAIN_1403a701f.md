# Devirtualized pseudocode — chain driver_1403a701f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a701f` |
| seed | `0x1f83bad0ecfdcd9c` |
| insns_emulated | `2802` |
| expected_insns | `659` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x374b16a2ceab4fae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 629 |
| raw mem_writes | 5091 |
| stmts after lifting | 1642 |
| constant-only writes before fold | 811 |
| constant-only writes after fold  | 811 |
| byte-stores coalesced | 85 |
| stmts killed by DCE | 337 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x374b16a2ceab3f6c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x374b16a2ceab4fb0
```

## CSE common sub-expressions

```
    t1 = (v3726 ^ v3724)
    t2 = (v3730 * v3724)
    t3 = (v3741 >> 0x3c)
    t4 = (v3750 >> 0x20)
    t5 = (v3752 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
    t6 = (v3768 ^ v3766)
    t7 = (v3770 * v3766)
    t8 = (v3781 >> 0x3c)
    t9 = (v3790 >> 0x20)
   t10 = (v3792 >> (zext<64>(extract<7:0>(v3783)) & 0x3f))
   t11 = (v3759 ^ v3737)
   t12 = (v3806 * v3724)
   t13 = (v3799 ^ v3777)
   t14 = (v3817 * v3766)
   t15 = (v3813 ^ v3824)
   t16 = (v3835 + v3828)
   t17 = (v3847 ^ v3845)
   t18 = (v3849 * v3845)
   t19 = (v3860 >> 0x3c)
   t20 = (v3869 >> 0x20)
   t21 = (v3871 >> (zext<64>(extract<7:0>(v3862)) & 0x3f))
   t22 = (v3878 ^ v3856)
   t23 = (v3885 * v3845)
   t24 = (v3892 ^ v3824)
   t25 = (v3903 ^ v3896)
   t26 = (v3914 ^ v3912)
   t27 = (v3927 * v3912)
   t28 = (v3938 >> 0x3c)
   t29 = (v3947 >> 0x20)
   t30 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
   t31 = (v3956 ^ v3934)
   t32 = (v3963 * v3912)
   t33 = (v3970 ^ v3824)
   t34 = (v3981 ^ v3974)
   t35 = (v3983 | v3905)
   t36 = concat(0x0, ((v4002 == 1) ? 0x1 : 0x0))
   t37 = (v4008 ^ v4006)
   t38 = (v4010 * v4006)
   t39 = (v4021 >> 0x3c)
   t40 = (v4030 >> 0x20)
   t41 = (v4032 >> (zext<64>(extract<7:0>(v4023)) & 0x3f))
   t42 = (v4039 ^ v4017)
   t43 = (v4046 * v4006)
   t44 = (v4053 ^ v3824)
   t45 = concat(0x0, ((v4079 == 1) ? 0x1 : 0x0))
   t46 = (v4096 * v4083)
   t47 = (v4104 ^ v4102)
   t48 = (v4108 * v4102)
   t49 = (v4119 >> 0x3c)
   t50 = (v4128 >> 0x20)
   t51 = (v4130 >> (zext<64>(extract<7:0>(v4121)) & 0x3f))
   t52 = zext<?>(v4144)
   t53 = (v4145 * v3837)
   t54 = (v4137 ^ v4115)
   t55 = (v4156 * v4102)
   t56 = (v4169 ^ v4167)
   t57 = (v4173 * v4167)
   t58 = (v4184 >> 0x3c)
   t59 = (v4193 >> 0x20)
   t60 = (v4195 >> (zext<64>(extract<7:0>(v4186)) & 0x3f))
   t61 = (v4202 ^ v4180)
   t62 = (v4209 * v4167)
   t63 = (v4163 ^ v4216)
   t64 = (v4106 ^ v4227)
   t65 = (v4240 * v4227)
   t66 = (v4251 >> 0x3c)
   t67 = (v4260 >> 0x20)
   t68 = (v4262 >> (zext<64>(extract<7:0>(v4253)) & 0x3f))
   t69 = (v4276 ^ v4220)
   t70 = (v4269 ^ v4247)
   t71 = (v4285 * v4227)
   t72 = (v4292 ^ v4216)
   t73 = (v4305 ^ v4303)
   t74 = (v4307 * v4303)
   t75 = (v4318 >> 0x3c)
   t76 = (v4327 >> 0x20)
   t77 = (v4329 >> (zext<64>(extract<7:0>(v4320)) & 0x3f))
   t78 = (v4343 ^ v4296)
   t79 = (v4336 ^ v4314)
   t80 = (v4352 * v4303)
   t81 = (v4363 + v4152)
   t82 = (v4359 ^ v4216)
   t83 = (v4391 ^ v4384)
   t84 = concat(0x0, ((v4405 == 1) ? 0x1 : 0x0))
   t85 = (v4417 ^ v4415)
   t86 = (v4421 * v4415)
   t87 = (v4432 >> 0x3c)
   t88 = (v4441 >> 0x20)
   t89 = (v4443 >> (zext<64>(extract<7:0>(v4434)) & 0x3f))
   t90 = (v4450 ^ v4428)
   t91 = (v4457 * v4415)
   t92 = (v4470 ^ v4468)
   t93 = (v4474 * v4468)
   t94 = (v4485 >> 0x3c)
   t95 = (v4494 >> 0x20)
   t96 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
   t97 = (v4503 ^ v4481)
   t98 = (v4510 * v4468)
   t99 = (v4464 ^ v4517)
  t100 = (v4528 ^ v4521)
  t101 = (v4419 ^ v4537)
  t102 = (v4550 * v4537)
  t103 = (v4561 >> 0x3c)
  t104 = (v4570 >> 0x20)
  t105 = (v4572 >> (zext<64>(extract<7:0>(v4563)) & 0x3f))
  t106 = (v4579 ^ v4557)
  t107 = (v4586 * v4537)
  t108 = (v4593 ^ v4517)
  t109 = (v4606 ^ v4604)
  t110 = (v4608 * v4604)
  t111 = (v4619 >> 0x3c)
  t112 = (v4628 >> 0x20)
  t113 = (v4630 >> (zext<64>(extract<7:0>(v4621)) & 0x3f))
  t114 = (v4644 ^ v4597)
  t115 = (v4646 | v4530)
  t116 = (v4637 ^ v4615)
  t117 = (v4660 * v4604)
  t118 = (v4667 ^ v4517)
  t119 = (v4678 ^ v4671)
  t120 = (v4680 | v4653)
  t121 = concat(0x0, ((v4705 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v4711)
  t123 = (v4345 | v4278)
  t124 = (v4736 | v4734)
  t125 = (v4400 | v4721)
  t126 = concat(extract<63:8>(v4751), ((v4798 == 0) ? 0x1 : 0x0))
  t127 = concat(extract<63:8>(v4751), (((v4798 == 0) ? 0x1 : 0x0) & 0xd8))
  t128 = zext<?>(v4817)
  t129 = (v4818 | v4758)
  t130 = (v4838 * v4820)
  t131 = (v4844 + v4840)
  t132 = (v4846 * v2053)
  t133 = (v4880 - v4152)
  t134 = (v4882 + 0x79ca6)
  t135 = concat(0x0, ((v4920 == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, (0x1 & ((v4920 == 1) ? 0x1 : 0x0)))
  t137 = zext<?>(v4932)
  t138 = (v4939 ^ v4935)
  t139 = (v4941 * v4935)
  t140 = (v4952 >> 0x3c)
  t141 = (v4961 >> 0x20)
  t142 = (v4963 >> (zext<64>(extract<7:0>(v4954)) & 0x3f))
  t143 = zext<?>(v4977)
  t144 = (v4970 ^ v4948)
  t145 = (v4985 * v4935)
  t146 = (v4992 ^ v4216)
  t147 = (v4152 + v4898)
  t148 = (v4996 - v5003)
  t149 = (v5019 + v5011)
  t150 = (v5021 * v4978)
  t151 = (v5044 - v5003)
  t152 = (v5046 - v5029)
  t153 = (v5064 ^ v5062)
  t154 = (v5066 * v5062)
  t155 = (v5077 >> 0x3c)
  t156 = (v5086 >> 0x20)
  t157 = (v5088 >> (zext<64>(extract<7:0>(v5079)) & 0x3f))
  t158 = (v5095 ^ v5073)
  t159 = (v5102 * v5062)
  t160 = (v5109 ^ v4517)
  t161 = (v5113 - v5003)
  t162 = (v5120 - v5029)
  t163 = (v5132 - v5128)
  t164 = (v5148 + v5140)
  t165 = (v4898 + v4365)
  t166 = (v5158 + v5029)
  t167 = (v5166 + v5128)
  t168 = (v5182 + v5174)
  t169 = (v5150 * v4738)
  t170 = (v5184 + v5192)
  t171 = zext<?>(v5219)
  t172 = zext<?>(v5222)
  t173 = zext<?>(v5230)
  t174 = zext<?>(v5239)
  t175 = zext<?>(v5244)
  t176 = (v5253 >> 0x1e)
  t177 = (v5262 >> 0x1e)
  t178 = zext<?>(v5271)
  t179 = (v4978 | v4902)
  t180 = zext<?>(v5299)
  t181 = zext<?>(v5302)
  t182 = zext<?>(v5310)
  t183 = zext<?>(v5318)
  t184 = (v5326 >> 0x1f)
  t185 = (v5335 >> 0x1f)
  t186 = zext<?>(v5344)
  t187 = zext<?>(v5347)
  t188 = zext<?>(v5355)
  t189 = concat(0x0, (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, (((~(v5390) & ~(v5394)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v5430)
  t192 = zext<?>(v5441)
  t193 = zext<?>(v5449)
  t194 = zext<?>(v5458)
  t195 = zext<?>(v5467)
  t196 = (v5459 << 0x1f)
  t197 = (v5319 | v5475)
  t198 = (v5217 >> 0x3d)
  t199 = (v4937 >> 0x3d)
  t200 = zext<?>(v5507)
  t201 = (v5489 >> 0x3e)
  t202 = (v5498 >> 0x3e)
  t203 = concat(extract<63:8>(v5348), (((~(v5531) & ~(v5535)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v5539)
  t205 = concat(extract<63:8>(v5540), ((v5553 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, ((((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0) & ((v5553 == 1) ? 0x1 : 0x0)))
  t207 = concat(0x0, (((((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0) & ((v5553 == 1) ? 0x1 : 0x0)) | (((~(v5531) & ~(v5535)) == 1) ? 0x1 : 0x0)))
  t208 = concat(extract<63:8>(v5468), (((~(v5573) & ~(v5577)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v5581)
  t210 = zext<?>(v5590)
  t211 = concat(extract<63:8>(v5348), ((v5604 == 1) ? 0x1 : 0x0))
  t212 = concat(0x0, ((((~(v5390) & ~(v5394)) == 1) ? 0x1 : 0x0) & ((v5604 == 1) ? 0x1 : 0x0)))
  t213 = concat(0x0, (((((~(v5390) & ~(v5394)) == 1) ? 0x1 : 0x0) & ((v5604 == 1) ? 0x1 : 0x0)) | (((~(v5573) & ~(v5577)) == 1) ? 0x1 : 0x0)))
  t214 = concat(0x0, ((((((~(v5390) & ~(v5394)) == 1) ? 0x1 : 0x0) & ((v5604 == 1) ? 0x1 : 0x0)) | (((~(v5573) & ~(v5577)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5507)))
  t215 = concat(extract<63:8>(v5522), (extract<7:0>(v5522) + extract<7:0>(v5515)))
  t216 = concat(extract<63:8>(v5522), ((extract<7:0>(v5522) + extract<7:0>(v5515)) + (((((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0) & ((v5553 == 1) ? 0x1 : 0x0)) | (((~(v5531) & ~(v5535)) == 1) ? 0x1 : 0x0))))
  t217 = concat(extract<63:8>(v5522), (((extract<7:0>(v5522) + extract<7:0>(v5515)) + (((((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0) & ((v5553 == 1) ? 0x1 : 0x0)) | (((~(v5531) & ~(v5535)) == 1) ? 0x1 : 0x0))) - ((((((~(v5390) & ~(v5394)) == 1) ? 0x1 : 0x0) & ((v5604 == 1) ? 0x1 : 0x0)) | (((~(v5573) & ~(v5577)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5507))))
  t218 = (v5654 & v5482)
  t219 = zext<?>(v5664)
  t220 = (v5665 << 0x3e)
  t221 = (v5656 | v5667)
  t222 = (v5681 - v5674)
  t223 = (v5683 * v5691)
  t224 = (v5693 + v5674)
  t225 = (v5674 - v5707)
  t226 = (v5709 * v5279)
  t227 = (v5721 - v5707)
  t228 = (v5707 + v5717)
  t229 = (v5723 - v5717)
  t230 = (v5739 * v5747)
  t231 = (v5749 + v5731)
  t232 = (v5791 * v5747)
  t233 = (v5411 - v5846)
  t234 = (v5848 * v5691)
  t235 = (v5856 + v5846)
  t236 = (v5913 + v4365)
  t237 = (v5956 * v4978)
  t238 = (v5950 - v5964)
  t239 = (v5976 + v5968)
  t240 = (v5968 - v5986)
  t241 = (v6000 + v5998)
  t242 = (v6002 * v4719)
  t243 = (v6014 + v5964)
  t244 = (v6022 + v5986)
  t245 = (v6030 + v6010)
  t246 = (v6046 + v6038)
  t247 = (v6048 + v5763)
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
  t332 = extract<63:56>(v3728)
  t333 = extract<55:48>(v3728)
  t334 = extract<47:40>(v3728)
  t335 = extract<39:32>(v3728)
  t336 = extract<31:24>(v3728)
  t337 = extract<23:16>(v3728)
  t338 = extract<15:8>(v3728)
  t339 = (v4057 - v4064)
  t340 = extract<63:56>(v4083)
  t341 = extract<55:48>(v4083)
  t342 = extract<47:40>(v4083)
  t343 = extract<39:32>(v4083)
  t344 = extract<31:24>(v4083)
  t345 = extract<23:16>(v4083)
  t346 = extract<15:8>(v4083)
  t347 = (extract<31:0>(v4081) & extract<31:0>(v4004))
  t348 = extract<63:56>(v4106)
  t349 = extract<55:48>(v4106)
  t350 = extract<47:40>(v4106)
  t351 = extract<39:32>(v4106)
  t352 = extract<31:24>(v4106)
  t353 = extract<23:16>(v4106)
  t354 = extract<15:8>(v4106)
  t355 = extract<63:56>(v4365)
  t356 = extract<55:48>(v4365)
  t357 = extract<47:40>(v4365)
  t358 = extract<39:32>(v4365)
  t359 = extract<31:24>(v4365)
  t360 = extract<23:16>(v4365)
  t361 = extract<15:8>(v4365)
  t362 = extract<63:56>(v4419)
  t363 = extract<55:48>(v4419)
  t364 = extract<47:40>(v4419)
  t365 = extract<39:32>(v4419)
  t366 = extract<31:24>(v4419)
  t367 = extract<23:16>(v4419)
  t368 = extract<15:8>(v4419)
  t369 = (extract<31:0>(v4709) & 0x1)
  t370 = extract<63:56>(v4719)
  t371 = extract<55:48>(v4719)
  t372 = extract<47:40>(v4719)
  t373 = extract<39:32>(v4719)
  t374 = extract<31:24>(v4711)
  t375 = extract<23:16>(v4711)
  t376 = extract<15:8>(v4711)
  t377 = extract<63:56>(v4751)
  t378 = extract<55:48>(v4751)
  t379 = extract<47:40>(v4751)
  t380 = extract<39:32>(v4751)
  t381 = extract<31:24>(v4751)
  t382 = extract<23:16>(v4751)
  t383 = extract<15:8>(v4751)
  t384 = (((v4798 == 0) ? 0x1 : 0x0) & 0xd8)
  t385 = zext<?>(v4816)
  t386 = extract<63:56>(v4820)
  t387 = extract<55:48>(v4820)
  t388 = extract<47:40>(v4820)
  t389 = extract<39:32>(v4820)
  t390 = extract<31:24>(v4820)
  t391 = extract<23:16>(v4820)
  t392 = extract<15:8>(v4820)
  t393 = extract<63:56>(v4854)
  t394 = extract<55:48>(v4854)
  t395 = extract<47:40>(v4854)
  t396 = extract<39:32>(v4854)
  t397 = extract<31:24>(v4854)
  t398 = extract<23:16>(v4854)
  t399 = extract<15:8>(v4854)
  t400 = (0x1 & ((v4920 == 1) ? 0x1 : 0x0))
  t401 = zext<?>(v4931)
  t402 = (extract<31:0>(v4409) & v4932)
  t403 = extract<63:56>(v4978)
  t404 = extract<55:48>(v4978)
  t405 = extract<47:40>(v4978)
  t406 = extract<39:32>(v4978)
  t407 = extract<31:24>(v4977)
  t408 = extract<23:16>(v4977)
  t409 = extract<15:8>(v4977)
  t410 = extract<63:56>(v5196)
  t411 = extract<55:48>(v5196)
  t412 = extract<47:40>(v5196)
  t413 = extract<39:32>(v5196)
  t414 = extract<31:24>(v5196)
  t415 = extract<23:16>(v5196)
  t416 = extract<15:8>(v5196)
  t417 = extract<31:0>(v4937)
  t418 = (v5219 & extract<31:0>(v5217))
  t419 = (v5222 + v5222)
  t420 = extract<31:0>((v4937 + v5217))
  t421 = (v5239 - v5230)
  t422 = (extract<31:0>(v5255) & extract<31:0>(v5264))
  t423 = extract<63:56>(v5279)
  t424 = extract<55:48>(v5279)
  t425 = extract<47:40>(v5279)
  t426 = extract<39:32>(v5279)
  t427 = extract<31:24>(v5279)
  t428 = extract<23:16>(v5279)
  t429 = extract<15:8>(v5279)
  t430 = (v5299 & 0x7fffffff)
  t431 = (v5239 & 0x7fffffff)
  t432 = (v5244 & 0x7fffffff)
  t433 = extract<31:0>(v5337)
  t434 = (v5344 & 0x7fffffff)
  t435 = (extract<31:0>(v5337) + extract<31:0>(v5328))
  t436 = (v5302 - v5310)
  t437 = (v5318 - v5310)
  t438 = (v5355 + extract<31:0>(v5379))
  t439 = (v5430 & 0x7fffffff)
  t440 = (v5430 - v5271)
  t441 = (v5449 - extract<31:0>(v5396))
  t442 = (0x7fffffff & v5458)
  t443 = (extract<31:0>(v5491) & extract<31:0>(v5500))
  t444 = (v5347 - v5441)
  t445 = (extract<31:0>(v5328) + extract<31:0>(v5379))
  t446 = (v5539 & 0x7fffffff)
  t447 = (v5467 - v5441)
  t448 = (v5271 + extract<31:0>(v5396))
  t449 = -(v5581)
  t450 = (v5590 & 0x7fffffff)
  t451 = (((extract<7:0>(v5522) + extract<7:0>(v5515)) + (((((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0) & ((v5553 == 1) ? 0x1 : 0x0)) | (((~(v5531) & ~(v5535)) == 1) ? 0x1 : 0x0))) - ((((((~(v5390) & ~(v5394)) == 1) ? 0x1 : 0x0) & ((v5604 == 1) ? 0x1 : 0x0)) | (((~(v5573) & ~(v5577)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5507)))
  t452 = zext<?>(v5663)
  t453 = extract<63:56>(v5763)
  t454 = extract<55:48>(v5763)
  t455 = extract<47:40>(v5763)
  t456 = extract<39:32>(v5763)
  t457 = extract<31:24>(v5763)
  t458 = extract<23:16>(v5763)
  t459 = extract<15:8>(v5763)
  t460 = extract<63:56>(v5753)
  t461 = extract<55:48>(v5753)
  t462 = extract<47:40>(v5753)
  t463 = extract<39:32>(v5753)
  t464 = extract<31:24>(v5753)
  t465 = extract<23:16>(v5753)
  t466 = extract<15:8>(v5753)
  t467 = extract<63:56>(v5803)
  t468 = extract<55:48>(v5803)
  t469 = extract<47:40>(v5803)
  t470 = extract<39:32>(v5803)
  t471 = extract<31:24>(v5803)
  t472 = extract<23:16>(v5803)
  t473 = extract<15:8>(v5803)
  t474 = extract<63:56>(v5822)
  t475 = extract<55:48>(v5822)
  t476 = extract<47:40>(v5822)
  t477 = extract<39:32>(v5822)
  t478 = extract<31:24>(v5822)
  t479 = extract<23:16>(v5822)
  t480 = extract<15:8>(v5822)
  t481 = extract<63:56>(v5705)
  t482 = extract<55:48>(v5705)
  t483 = extract<47:40>(v5705)
  t484 = extract<39:32>(v5705)
  t485 = extract<31:24>(v5705)
  t486 = extract<23:16>(v5705)
  t487 = extract<15:8>(v5705)
  t488 = extract<63:56>(v5860)
  t489 = extract<55:48>(v5860)
  t490 = extract<47:40>(v5860)
  t491 = extract<39:32>(v5860)
  t492 = extract<31:24>(v5860)
  t493 = extract<23:16>(v5860)
  t494 = extract<15:8>(v5860)
  t495 = extract<63:56>(v5921)
  t496 = extract<55:48>(v5921)
  t497 = extract<47:40>(v5921)
  t498 = extract<39:32>(v5921)
  t499 = extract<31:24>(v5921)
  t500 = extract<23:16>(v5921)
  t501 = extract<15:8>(v5921)
  t502 = extract<7:0>(v6122)
  t503 = (0x2 * extract<7:0>(v6122))
  t504 = (0x3 * extract<7:0>(v6122))
  t505 = (0x4 * extract<7:0>(v6122))
  t506 = (0x5 * extract<7:0>(v6122))
  t507 = (0x6 * extract<7:0>(v6122))
  t508 = (0x7 * extract<7:0>(v6122))
  t509 = (0x8 * extract<7:0>(v6122))
  t510 = (0x9 * extract<7:0>(v6122))
  t511 = (0xa * extract<7:0>(v6122))
  t512 = (0xb * extract<7:0>(v6122))
  t513 = (0xc * extract<7:0>(v6122))
  t514 = (0xd * extract<7:0>(v6122))
  t515 = (0xe * extract<7:0>(v6122))
  t516 = (0xf * extract<7:0>(v6122))
  t517 = (0x10 * extract<7:0>(v6122))
  t518 = (0x11 * extract<7:0>(v6122))
  t519 = (0x12 * extract<7:0>(v6122))
  t520 = (0x13 * extract<7:0>(v6122))
  t521 = (0x14 * extract<7:0>(v6122))
  t522 = (0x15 * extract<7:0>(v6122))
  t523 = (0x16 * extract<7:0>(v6122))
  t524 = (0x17 * extract<7:0>(v6122))
  t525 = (0x18 * extract<7:0>(v6122))
  t526 = (0x19 * extract<7:0>(v6122))
  t527 = (0x1a * extract<7:0>(v6122))
  t528 = (0x1b * extract<7:0>(v6122))
  t529 = (0x1c * extract<7:0>(v6122))
  t530 = (0x1d * extract<7:0>(v6122))
  t531 = (0x1e * extract<7:0>(v6122))
  t532 = (0x1f * extract<7:0>(v6122))
  t533 = (0x20 * extract<7:0>(v6122))
  t534 = (0x21 * extract<7:0>(v6122))
  t535 = (0x22 * extract<7:0>(v6122))
  t536 = (0x23 * extract<7:0>(v6122))
  t537 = (0x24 * extract<7:0>(v6122))
  t538 = (0x25 * extract<7:0>(v6122))
  t539 = (0x26 * extract<7:0>(v6122))
  t540 = (0x27 * extract<7:0>(v6122))
  t541 = (0x28 * extract<7:0>(v6122))
  t542 = (0x29 * extract<7:0>(v6122))
  t543 = (0x2a * extract<7:0>(v6122))
  t544 = (0x2b * extract<7:0>(v6122))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d54b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141082d81: mov rbp, rsp
    rbp = v2770;

    // 0x141082d8b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141082d93: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141082dc3: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141082df2: imul rdx, rsi
    rdx = v2871;

    // 0x141082e13: mov r8, rdi
    r8 = v2919;

    // 0x141082e27: mov r10, r9
    r10 = v2794;

    // 0x141082e41: mov rdi, rax
    rdi = v2974;

    // 0x141082e4d: mov rbx, r13
    rbx = v2840;

    // 0x141082e5a: mov rdx, r9
    rdx = v3006;

    // 0x141082e6f: mov rcx, r14
    rcx = v3033;

    // 0x141082e81: add rcx, rax
    rcx = v3046;

    // 0x141082e84: mov r11, rcx
    r11 = v3061;

    // 0x141082e87: add rcx, rdx
    rcx = v3012;

    // 0x141082e8a: imul rdi, r8
    rdi = v2982;

    // 0x141082ede: mov r8, rdx
    r8 = v3123;

    // 0x141082f5b: mov rax, qword ptr [rbp - 0x40]
    rax = v2840;

    // 0x141082f6f: mov r9, rdx
    r9 = v3123;

    // 0x141082fbc: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2673;

    // 0x141082fc0: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x141082ff7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3096;

    // 0x141082ffe: mov rax, rdx
    rax = v3641;

    // 0x14108301e: mov rdx, qword ptr [rbx + 8]
    rdx = v2048;

    // 0x141083022: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3681;

    // 0x14108303b: mov rdi, rdx
    rdi = v3699;

    // 0x14108303e: mov r10, rdx
    r10 = v3699;

    // 0x141083041: xor rdi, rax
    rdi = t1;

    // 0x141083044: imul rdi, rax
    rdi = t2;

    // 0x141083048: mov rcx, rdi
    rcx = v3737;

    // 0x14108304b: shr rcx, 0x3c
    rcx = t3;

    // 0x14108304f: mov rsi, rdi
    rsi = v3737;

    // 0x141083052: shr rsi, 0x20
    rsi = t4;

    // 0x141083056: shr rsi, cl
    rsi = t5;

    // 0x141083063: mov r9, rdx
    r9 = v3699;

    // 0x141083066: xor r9, r8
    r9 = t6;

    // 0x141083069: imul r9, r8
    r9 = t7;

    // 0x14108306d: mov rcx, r9
    rcx = v3777;

    // 0x141083070: shr rcx, 0x3c
    rcx = t8;

    // 0x141083074: mov rdx, r9
    rdx = v3777;

    // 0x141083077: shr rdx, 0x20
    rdx = t9;

    // 0x14108307b: shr rdx, cl
    rdx = t10;

    // 0x14108307e: xor rsi, rdi
    rsi = t11;

    // 0x141083081: imul rsi, rax
    rsi = t12;

    // 0x141083085: xor rdx, r9
    rdx = t13;

    // 0x141083088: imul rdx, r8
    rdx = t14;

    // 0x14108308c: xor rsi, rdx
    rsi = t15;

    // 0x141083099: add rax, rsi
    rax = t16;

    // 0x1410830a6: mov rdi, r10
    rdi = v3728;

    // 0x1410830a9: xor rdi, rsi
    rdi = t17;

    // 0x1410830ac: imul rdi, rsi
    rdi = t18;

    // 0x1410830b0: mov rcx, rdi
    rcx = v3856;

    // 0x1410830b3: shr rcx, 0x3c
    rcx = t19;

    // 0x1410830b7: mov r8, rdi
    r8 = v3856;

    // 0x1410830ba: shr r8, 0x20
    r8 = t20;

    // 0x1410830be: shr r8, cl
    r8 = t21;

    // 0x1410830c1: xor r8, rdi
    r8 = t22;

    // 0x1410830c4: imul r8, rsi
    r8 = t23;

    // 0x1410830c8: xor r8, rdx
    r8 = t24;

    // 0x1410830d5: xor rsi, r8
    rsi = t25;

    // 0x1410830e2: mov r8, r10
    r8 = v3728;

    // 0x1410830ec: xor r8, rdi
    r8 = t26;

    // 0x1410830ef: imul r8, rdi
    r8 = t27;

    // 0x1410830f3: mov rcx, r8
    rcx = v3934;

    // 0x1410830f6: shr rcx, 0x3c
    rcx = t28;

    // 0x1410830fa: mov r9, r8
    r9 = v3934;

    // 0x1410830fd: shr r9, 0x20
    r9 = t29;

    // 0x141083101: shr r9, cl
    r9 = t30;

    // 0x141083104: xor r9, r8
    r9 = t31;

    // 0x141083107: imul r9, rdi
    r9 = t32;

    // 0x14108310b: xor r9, rdx
    r9 = t33;

    // 0x141083118: xor rcx, r9
    rcx = t34;

    // 0x14108311d: or rcx, rsi
    rcx = t35;

    // 0x141083120: sete dil
    rdi = t36;

    // 0x14108312e: mov r8, r10
    r8 = v3728;

    // 0x141083131: xor r8, rsi
    r8 = t37;

    // 0x141083134: imul r8, rsi
    r8 = t38;

    // 0x141083138: mov rcx, r8
    rcx = v4017;

    // 0x14108313b: shr rcx, 0x3c
    rcx = t39;

    // 0x14108313f: mov r9, r8
    r9 = v4017;

    // 0x141083142: shr r9, 0x20
    r9 = t40;

    // 0x141083146: shr r9, cl
    r9 = t41;

    // 0x141083149: xor r9, r8
    r9 = t42;

    // 0x14108314c: imul r9, rsi
    r9 = t43;

    // 0x141083150: xor r9, rdx
    r9 = t44;

    // 0x141083162: sete sil
    rsi = t45;

    // 0x141083166: mov rcx, qword ptr [rbx + 0x100]
    rcx = v2055;

    // 0x14108317e: imul r8, rcx
    r8 = t46;

    // 0x14108318c: mov r9, r8
    r9 = v4098;

    // 0x14108318f: mov r10, r8
    r10 = v4098;

    // 0x141083192: xor r9, rdx
    r9 = t47;

    // 0x141083195: imul r9, rdx
    r9 = t48;

    // 0x141083199: mov rcx, r9
    rcx = v4115;

    // 0x14108319c: shr rcx, 0x3c
    rcx = t49;

    // 0x1410831a0: mov r8, r9
    r8 = v4115;

    // 0x1410831a3: shr r8, 0x20
    r8 = t50;

    // 0x1410831a7: shr r8, cl
    r8 = t51;

    // 0x1410831aa: and esi, edi
    rsi = t52;

    // 0x1410831ac: imul rsi, rax
    rsi = t53;

    // 0x1410831b0: xor r8, r9
    r8 = t54;

    // 0x1410831b3: imul r8, rdx
    r8 = t55;

    // 0x1410831c1: mov rdi, r10
    rdi = v4106;

    // 0x1410831c4: mov r11, r10
    r11 = v4106;

    // 0x1410831c7: xor rdi, rax
    rdi = t56;

    // 0x1410831ca: imul rdi, rax
    rdi = t57;

    // 0x1410831ce: mov rcx, rdi
    rcx = v4180;

    // 0x1410831d1: shr rcx, 0x3c
    rcx = t58;

    // 0x1410831d5: mov rdx, rdi
    rdx = v4180;

    // 0x1410831d8: shr rdx, 0x20
    rdx = t59;

    // 0x1410831dc: shr rdx, cl
    rdx = t60;

    // 0x1410831df: xor rdx, rdi
    rdx = t61;

    // 0x1410831e2: imul rdx, rax
    rdx = t62;

    // 0x1410831e6: xor r8, rdx
    r8 = t63;

    // 0x1410831f7: xor r10, r9
    r10 = t64;

    // 0x1410831fa: imul r10, r9
    r10 = t65;

    // 0x1410831fe: mov rcx, r10
    rcx = v4247;

    // 0x141083201: shr rcx, 0x3c
    rcx = t66;

    // 0x141083205: mov rax, r10
    rax = v4247;

    // 0x141083208: shr rax, 0x20
    rax = t67;

    // 0x14108320c: shr rax, cl
    rax = t68;

    // 0x141083219: xor rdi, r8
    rdi = t69;

    // 0x14108321c: xor rax, r10
    rax = t70;

    // 0x14108321f: imul rax, r9
    rax = t71;

    // 0x141083223: xor rax, rdx
    rax = t72;

    // 0x141083230: mov r10, r11
    r10 = v4171;

    // 0x141083233: xor r10, r8
    r10 = t73;

    // 0x141083236: imul r10, r8
    r10 = t74;

    // 0x14108323a: mov rcx, r10
    rcx = v4314;

    // 0x14108323d: shr rcx, 0x3c
    rcx = t75;

    // 0x141083241: mov r11, r10
    r11 = v4314;

    // 0x141083244: shr r11, 0x20
    r11 = t76;

    // 0x141083248: shr r11, cl
    r11 = t77;

    // 0x141083255: xor r9, rax
    r9 = t78;

    // 0x141083258: xor r11, r10
    r11 = t79;

    // 0x14108325b: imul r11, r8
    r11 = t80;

    // 0x14108325f: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x141083262: add rcx, rsi
    rcx = t81;

    // 0x141083269: xor r11, rdx
    r11 = t82;

    // 0x141083278: xor r8, r11
    r8 = t83;

    // 0x14108327b: sete cl
    rcx = t84;

    // 0x14108327e: mov r13, rcx
    r13 = v4407;

    // 0x141083281: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x141083285: mov r12, rbx
    r12 = v3584;

    // 0x141083292: mov r10, rcx
    r10 = v4411;

    // 0x141083295: mov r14, rcx
    r14 = v4411;

    // 0x141083298: xor r10, rax
    r10 = t85;

    // 0x14108329b: imul r10, rax
    r10 = t86;

    // 0x14108329f: mov rcx, r10
    rcx = v4428;

    // 0x1410832a2: shr rcx, 0x3c
    rcx = t87;

    // 0x1410832a6: mov r11, r10
    r11 = v4428;

    // 0x1410832a9: shr r11, 0x20
    r11 = t88;

    // 0x1410832ad: shr r11, cl
    r11 = t89;

    // 0x1410832b0: xor r11, r10
    r11 = t90;

    // 0x1410832b3: imul r11, rax
    r11 = t91;

    // 0x1410832c1: mov rbx, r14
    rbx = v4419;

    // 0x1410832c4: mov r15, r14
    r15 = v4419;

    // 0x1410832c7: xor rbx, r10
    rbx = t92;

    // 0x1410832ca: imul rbx, r10
    rbx = t93;

    // 0x1410832ce: mov rcx, rbx
    rcx = v4481;

    // 0x1410832d1: shr rcx, 0x3c
    rcx = t94;

    // 0x1410832d5: mov rax, rbx
    rax = v4481;

    // 0x1410832d8: shr rax, 0x20
    rax = t95;

    // 0x1410832dc: shr rax, cl
    rax = t96;

    // 0x1410832df: xor rax, rbx
    rax = t97;

    // 0x1410832e2: imul rax, r10
    rax = t98;

    // 0x1410832e6: xor r11, rax
    r11 = t99;

    // 0x1410832f3: xor r10, r11
    r10 = t100;

    // 0x141083304: xor r14, rbx
    r14 = t101;

    // 0x141083307: imul r14, rbx
    r14 = t102;

    // 0x14108330b: mov rcx, r14
    rcx = v4557;

    // 0x14108330e: shr rcx, 0x3c
    rcx = t103;

    // 0x141083312: mov r11, r14
    r11 = v4557;

    // 0x141083315: shr r11, 0x20
    r11 = t104;

    // 0x141083319: shr r11, cl
    r11 = t105;

    // 0x14108331c: xor r11, r14
    r11 = t106;

    // 0x14108331f: imul r11, rbx
    r11 = t107;

    // 0x141083323: xor r11, rax
    r11 = t108;

    // 0x141083330: mov r14, r15
    r14 = v4472;

    // 0x141083333: xor r14, rbx
    r14 = t109;

    // 0x141083336: imul r14, rbx
    r14 = t110;

    // 0x14108333a: mov rcx, r14
    rcx = v4615;

    // 0x14108333d: shr rcx, 0x3c
    rcx = t111;

    // 0x141083341: mov r15, r14
    r15 = v4615;

    // 0x141083344: shr r15, 0x20
    r15 = t112;

    // 0x141083348: shr r15, cl
    r15 = t113;

    // 0x141083355: xor rcx, r11
    rcx = t114;

    // 0x141083358: or rcx, r10
    rcx = t115;

    // 0x14108335b: xor r15, r14
    r15 = t116;

    // 0x14108335e: imul r15, rbx
    r15 = t117;

    // 0x141083362: xor r15, rax
    r15 = t118;

    // 0x14108336f: xor r10, r15
    r10 = t119;

    // 0x141083372: mov r14, qword ptr [rbp - 0x10]
    r14 = v2919;

    // 0x141083379: mov r11, qword ptr [rbp - 0x38]
    r11 = v2794;

    // 0x141083380: or r10, rcx
    r10 = t120;

    // 0x141083388: sete cl
    rcx = t121;

    // 0x14108338b: and ecx, r14d
    rcx = t122;

    // 0x14108338e: mov r10, rcx
    r10 = v4712;

    // 0x141083391: or r9, rdi
    r9 = t123;

    // 0x141083397: mov r15, r11
    r15 = v4691;

    // 0x14108339f: mov rbx, r10
    rbx = v4719;

    // 0x1410833a2: mov r11, r10
    r11 = v4719;

    // 0x1410833a9: or rbx, rdi
    rbx = t124;

    // 0x1410833ac: mov r10, rbx
    r10 = v4751;

    // 0x1410833b3: mov r14, rdi
    r14 = v4734;

    // 0x1410833c1: or r8, r9
    r8 = t125;

    // 0x1410833c4: setne bl
    rbx = t126;

    // 0x1410833c7: or bl, dil
    rbx = t126;

    // 0x1410833ca: and bl, cl
    rbx = t127;

    // 0x1410833cc: movzx edi, bl
    rdi = t128;

    // 0x1410833cf: or rdi, r10
    rdi = t129;

    // 0x1410833e0: imul rcx, rdi
    rcx = t130;

    // 0x1410833ee: add rdi, rcx
    rdi = t131;

    // 0x1410833f1: imul rdi, qword ptr [r12 + 0xf8]
    rdi = t132;

    // 0x141083401: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2827;

    // 0x141083411: sub rbx, rsi
    rbx = t133;

    // 0x141083414: add rbx, 0x79ca6
    rbx = t134;

    // 0x14108341b: imul rbx, rcx
    rbx = v4890;

    // 0x14108341f: mov r15, rcx
    r15 = v4873;

    // 0x141083429: sete cl
    rcx = t135;

    // 0x14108342c: and dil, cl
    rdi = t136;

    // 0x14108342f: movzx edi, dil
    rdi = t137;

    // 0x14108343d: mov r12, qword ptr [rbp - 0x68]
    r12 = v4106;

    // 0x141083441: mov r9, r12
    r9 = v4937;

    // 0x141083444: xor r9, r8
    r9 = t138;

    // 0x141083447: imul r9, r8
    r9 = t139;

    // 0x14108344b: mov rcx, r9
    rcx = v4948;

    // 0x14108344e: shr rcx, 0x3c
    rcx = t140;

    // 0x141083452: mov r10, r9
    r10 = v4948;

    // 0x141083455: shr r10, 0x20
    r10 = t141;

    // 0x141083459: shr r10, cl
    r10 = t142;

    // 0x14108345c: and r13d, edi
    r13 = t143;

    // 0x14108345f: xor r10, r9
    r10 = t144;

    // 0x141083462: imul r10, r8
    r10 = t145;

    // 0x141083466: xor r10, rdx
    r10 = t146;

    // 0x141083469: add rsi, rbx
    rsi = t147;

    // 0x14108346c: sub r10, rsi
    r10 = t148;

    // 0x141083479: add rdx, r10
    rdx = t149;

    // 0x14108347c: imul rdx, r13
    rdx = t150;

    // 0x14108348e: sub rdi, rsi
    rdi = t151;

    // 0x141083491: sub rdi, rdx
    rdi = t152;

    // 0x14108349e: mov r9, qword ptr [rbp - 8]
    r9 = v4419;

    // 0x1410834a2: xor r9, r8
    r9 = t153;

    // 0x1410834a5: imul r9, r8
    r9 = t154;

    // 0x1410834a9: mov rcx, r9
    rcx = v5073;

    // 0x1410834ac: shr rcx, 0x3c
    rcx = t155;

    // 0x1410834b0: mov r10, r9
    r10 = v5073;

    // 0x1410834b3: shr r10, 0x20
    r10 = t156;

    // 0x1410834b7: shr r10, cl
    r10 = t157;

    // 0x1410834ba: xor r10, r9
    r10 = t158;

    // 0x1410834bd: imul r10, r8
    r10 = t159;

    // 0x1410834c1: xor r10, rax
    r10 = t160;

    // 0x1410834c4: sub r10, rsi
    r10 = t161;

    // 0x1410834c7: imul rdi, r14
    rdi = v5054;

    // 0x1410834cb: sub r10, rdx
    r10 = t162;

    // 0x1410834ce: sub r10, rdi
    r10 = t163;

    // 0x1410834db: add rax, r10
    rax = t164;

    // 0x1410834de: add rbx, qword ptr [rbp - 0x18]
    rbx = t165;

    // 0x1410834e2: add rbx, rdx
    rbx = t166;

    // 0x1410834e5: add rbx, rdi
    rbx = t167;

    // 0x1410834f2: add rcx, rbx
    rcx = t168;

    // 0x1410834f5: imul rax, r11
    rax = t169;

    // 0x1410834f9: add rcx, rax
    rcx = t170;

    // 0x141083500: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2673;

    // 0x141083504: mov r8, qword ptr [rdi + 0x150]
    r8 = v2403;

    // 0x14108350b: mov eax, r12d
    rax = t171;

    // 0x14108350e: and eax, r8d
    rax = t172;

    // 0x141083511: add eax, eax
    rax = t173;

    // 0x141083513: lea r11d, [r12 + r8]
    r11 = t174;

    // 0x141083517: mov r10d, r11d
    r10 = t174;

    // 0x14108351a: sub r11d, eax
    r11 = t175;

    // 0x14108351d: mov r9, r8
    r9 = v5217;

    // 0x141083520: shr r9, 0x1e
    r9 = t176;

    // 0x141083524: mov rax, r12
    rax = v4937;

    // 0x141083527: shr rax, 0x1e
    rax = t177;

    // 0x14108352b: and r9d, eax
    r9 = t178;

    // 0x14108352e: or r13, r15
    r13 = t179;

    // 0x14108353a: mov eax, r12d
    rax = t180;

    // 0x14108353d: and eax, edx
    rax = t181;

    // 0x14108353f: and r10d, edx
    r10 = t182;

    // 0x141083542: and r11d, edx
    r11 = t183;

    // 0x141083545: mov rsi, r8
    rsi = v5217;

    // 0x141083548: shr rsi, 0x1f
    rsi = t184;

    // 0x14108354c: mov r14, r12
    r14 = v4937;

    // 0x14108354f: shr r14, 0x1f
    r14 = t185;

    // 0x141083553: mov ebx, r14d
    rbx = t186;

    // 0x141083556: and ebx, edx
    rbx = t187;

    // 0x141083558: add r14d, esi
    r14 = t188;

    // 0x141083560: seta cl
    rcx = t189;

    // 0x141083568: seta al
    rax = t190;

    // 0x141083573: mov r15, qword ptr [rdi + 0x170]
    r15 = v2049;

    // 0x14108357a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2883;

    // 0x141083581: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3079;

    // 0x141083588: mov r13, qword ptr [rbp - 0x90]
    r13 = v3705;

    // 0x141083593: add r14d, ecx
    r14 = t191;

    // 0x141083596: mov edi, r14d
    rdi = t191;

    // 0x141083599: and edi, edx
    rdi = t192;

    // 0x14108359b: sub r14d, r9d
    r14 = t193;

    // 0x14108359e: sub r14d, eax
    r14 = t194;

    // 0x1410835a1: and edx, r14d
    rdx = t195;

    // 0x1410835a4: shl r14, 0x1f
    r14 = t196;

    // 0x1410835a8: or r11, r14
    r11 = t197;

    // 0x1410835ab: mov r10, r8
    r10 = v5217;

    // 0x1410835ae: shr r8, 0x3d
    r8 = t198;

    // 0x1410835b2: mov r14, r12
    r14 = v4937;

    // 0x1410835b5: shr r12, 0x3d
    r12 = t199;

    // 0x1410835b9: and r8d, r12d
    r8 = t200;

    // 0x1410835bc: shr r10, 0x3e
    r10 = t201;

    // 0x1410835c0: shr r14, 0x3e
    r14 = t202;

    // 0x1410835c6: seta bl
    rbx = t203;

    // 0x1410835c9: add esi, ecx
    rsi = t204;

    // 0x1410835d1: sete sil
    rsi = t205;

    // 0x1410835d5: and cl, sil
    rcx = t206;

    // 0x1410835d8: or cl, bl
    rcx = t207;

    // 0x1410835dc: seta dl
    rdx = t208;

    // 0x1410835df: add r9d, eax
    r9 = t209;

    // 0x1410835e2: neg r9d
    r9 = t210;

    // 0x1410835ec: sete bl
    rbx = t211;

    // 0x1410835ef: and al, bl
    rax = t212;

    // 0x1410835f1: or al, dl
    rax = t213;

    // 0x1410835f3: add al, r8b
    rax = t214;

    // 0x1410835f6: add r14b, r10b
    r14 = t215;

    // 0x1410835f9: add r14b, cl
    r14 = t216;

    // 0x1410835fc: sub r14b, al
    r14 = t217;

    // 0x141083609: and rax, r11
    rax = t218;

    // 0x14108360c: movzx ecx, r14b
    rcx = t219;

    // 0x141083610: shl rcx, 0x3e
    rcx = t220;

    // 0x141083614: or rax, rcx
    rax = t221;

    // 0x141083617: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4083;

    // 0x14108361e: sub rcx, rax
    rcx = t222;

    // 0x141083621: mov r9, qword ptr [rbp - 0x20]
    r9 = v4820;

    // 0x141083625: imul rcx, r9
    rcx = t223;

    // 0x141083629: add rcx, rax
    rcx = t224;

    // 0x14108362c: mov rdx, rcx
    rdx = v5697;

    // 0x14108362f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3728;

    // 0x141083636: sub rax, rcx
    rax = t225;

    // 0x141083639: imul rax, qword ptr [rbp - 0x50]
    rax = t226;

    // 0x14108363e: mov rsi, qword ptr [rbp - 8]
    rsi = v4419;

    // 0x141083642: sub rsi, rcx
    rsi = t227;

    // 0x141083645: add rcx, rax
    rcx = t228;

    // 0x141083648: sub rsi, rax
    rsi = t229;

    // 0x14108364b: mov r8, qword ptr [rbp - 0x80]
    r8 = v4751;

    // 0x14108364f: imul rsi, r8
    rsi = t230;

    // 0x141083653: add rsi, rcx
    rsi = t231;

    // 0x141083656: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x14108365a: mov r10, qword ptr [rbp - 0x28]
    r10 = v5196;

    // 0x141083667: mov rax, qword ptr [rbp - 0x40]
    rax = v2840;

    // 0x14108366b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3641;

    // 0x141083672: sub rcx, rax
    rcx = v5789;

    // 0x141083675: imul rcx, r8
    rcx = t232;

    // 0x141083679: add rcx, rax
    rcx = v5799;

    // 0x141083684: mov rax, qword ptr [rbp - 0x10]
    rax = v4854;

    // 0x141083698: mov rax, qword ptr [rbp - 0x48]
    rax = v5398;

    // 0x14108369c: sub r15, rax
    r15 = t233;

    // 0x14108369f: imul r15, r9
    r15 = t234;

    // 0x1410836a3: add r15, rax
    r15 = t235;

    // 0x1410836db: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3586;

    // 0x1410836e5: add rax, qword ptr [rbp - 0x18]
    rax = t236;

    // 0x1410836fb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4873;

    // 0x1410836ff: imul rax, rsi
    rax = v5940;

    // 0x14108370d: imul rsi, rcx
    rsi = v5948;

    // 0x14108371e: imul rcx, qword ptr [rbp - 0x60]
    rcx = t237;

    // 0x141083723: sub rsi, rcx
    rsi = t238;

    // 0x141083730: add rdx, rsi
    rdx = t239;

    // 0x141083733: imul rdx, qword ptr [rbp - 0x78]
    rdx = v5978;

    // 0x141083738: sub rsi, rdx
    rsi = t240;

    // 0x14108373b: mov r9, rsi
    r9 = v5990;

    // 0x141083748: add rsi, r9
    rsi = t241;

    // 0x14108374b: imul rsi, qword ptr [rbp - 0x70]
    rsi = t242;

    // 0x141083753: add rax, rcx
    rax = t243;

    // 0x141083756: add rax, rdx
    rax = t244;

    // 0x141083759: add rax, rsi
    rax = t245;

    // 0x141083766: add rcx, rax
    rcx = t246;

    // 0x141083769: add rcx, r10
    rcx = t247;

    // 0x141083773: pop rbp
    rbp = v2057;

    // 0x1403e2ece: mov rsp, r12
    rsp = v5761;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5753;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rax = v5803;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5822;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5705;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5860;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e2ede: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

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

    // 0x1403a7036: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d54c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d54d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141082d80: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141082da5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x93c0bdd4ab69b17b;

    // 0x141082db8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x93c0bdd4ab69b17c;

    // 0x141082dbf: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x141082df9: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x39;
    *(uint8_t*)0x7fff001fed7e = 0xc3;
    *(uint8_t*)0x7fff001fed7d = 0x16;
    *(uint8_t*)0x7fff001fed7c = 0x34;
    *(uint8_t*)0x7fff001fed7b = 0x15;
    *(uint8_t*)0x7fff001fed7a = 0x4a;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v2883;

    // 0x141082e0c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3af6ae41fd56d9c;

    // 0x141082e16: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2919;

    // 0x141082e2a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xc8;
    *(uint8_t*)0x7fff001fedfe = 0xf0;
    *(uint8_t*)0x7fff001fedfd = 0x15;
    *(uint8_t*)0x7fff001fedfc = 0x15;
    *(uint8_t*)0x7fff001fedfb = 0x7c;
    *(uint8_t*)0x7fff001fedfa = 0x29;
    *(uint8_t*)0x7fff001fedf9 = 0x35;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x141082e49: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2840;

    // 0x141082e7d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3046;

    // 0x141082e8e: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xc6;
    *(uint8_t*)0x7fff001fed86 = 0x3d;
    *(uint8_t*)0x7fff001fed85 = 0x69;
    *(uint8_t*)0x7fff001fed84 = 0xca;
    *(uint8_t*)0x7fff001fed83 = 0xea;
    *(uint8_t*)0x7fff001fed82 = 0xd5;
    *(uint8_t*)0x7fff001fed81 = 0x5;
    *(uint64_t*)0x7fff001fed80 = v3079;

    // 0x141082ea2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3096;

    // 0x141082eef: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x141082ef6: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082f00: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082f24: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082f36: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082f78: cmp qword ptr [rbp - 8], r11
    *(bytes<0>*)<sym> = v3046;

    // 0x141082f83: cmp r11, rdx
    *(bytes<0>*)<sym> = v3116;

    // 0x141082fa3: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082faf: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082fc7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3586;

    // 0x141082ff0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x37;
    *(uint8_t*)0x7fff001fed96 = 0x4b;
    *(uint8_t*)0x7fff001fed95 = 0x16;
    *(uint8_t*)0x7fff001fed94 = 0xa2;
    *(uint8_t*)0x7fff001fed93 = 0xce;
    *(uint8_t*)0x7fff001fed92 = 0xab;
    *(uint8_t*)0x7fff001fed91 = 0x3f;
    *(uint64_t*)0x7fff001fed90 = v3641;

    // 0x14108302a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x37;
    *(uint8_t*)0x7fff001feda6 = 0x4b;
    *(uint8_t*)0x7fff001feda5 = 0x16;
    *(uint8_t*)0x7fff001feda4 = 0xa2;
    *(uint8_t*)0x7fff001feda3 = 0xce;
    *(uint8_t*)0x7fff001feda2 = 0xab;
    *(uint8_t*)0x7fff001feda1 = 0x3f;
    *(uint64_t*)0x7fff001feda0 = v3705;

    // 0x1410830e5: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t332;
    *(uint8_t*)0x7fff001fed9e = t333;
    *(uint8_t*)0x7fff001fed9d = t334;
    *(uint8_t*)0x7fff001fed9c = t335;
    *(uint8_t*)0x7fff001fed9b = t336;
    *(uint8_t*)0x7fff001fed9a = t337;
    *(uint8_t*)0x7fff001fed99 = t338;
    *(uint64_t*)0x7fff001fed98 = v3728;

    // 0x14108315f: cmp r9, rcx
    *(bytes<0>*)<sym> = t339;

    // 0x14108316d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t340;
    *(uint8_t*)0x7fff001fedae = t341;
    *(uint8_t*)0x7fff001fedad = t342;
    *(uint8_t*)0x7fff001fedac = t343;
    *(uint8_t*)0x7fff001fedab = t344;
    *(uint8_t*)0x7fff001fedaa = t345;
    *(uint8_t*)0x7fff001feda9 = t346;
    *(uint64_t*)0x7fff001feda8 = v4083;

    // 0x1410831aa: and esi, edi
    *(bytes<0>*)<sym> = t347;

    // 0x1410831f3: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t348;
    *(uint8_t*)0x7fff001fedce = t349;
    *(uint8_t*)0x7fff001fedcd = t350;
    *(uint8_t*)0x7fff001fedcc = t351;
    *(uint8_t*)0x7fff001fedcb = t352;
    *(uint8_t*)0x7fff001fedca = t353;
    *(uint8_t*)0x7fff001fedc9 = t354;
    *(uint64_t*)0x7fff001fedc8 = v4106;

    // 0x141083265: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t355;
    *(uint8_t*)0x7fff001fee1e = t356;
    *(uint8_t*)0x7fff001fee1d = t357;
    *(uint8_t*)0x7fff001fee1c = t358;
    *(uint8_t*)0x7fff001fee1b = t359;
    *(uint8_t*)0x7fff001fee1a = t360;
    *(uint8_t*)0x7fff001fee19 = t361;
    *(uint64_t*)0x7fff001fee18 = v4365;

    // 0x141083300: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t362;
    *(uint8_t*)0x7fff001fee2e = t363;
    *(uint8_t*)0x7fff001fee2d = t364;
    *(uint8_t*)0x7fff001fee2c = t365;
    *(uint8_t*)0x7fff001fee2b = t366;
    *(uint8_t*)0x7fff001fee2a = t367;
    *(uint8_t*)0x7fff001fee29 = t368;
    *(uint64_t*)0x7fff001fee28 = v4419;

    // 0x14108338b: and ecx, r14d
    *(bytes<0>*)<sym> = t369;

    // 0x1410833a5: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t370;
    *(uint8_t*)0x7fff001fedc6 = t371;
    *(uint8_t*)0x7fff001fedc5 = t372;
    *(uint8_t*)0x7fff001fedc4 = t373;
    *(uint8_t*)0x7fff001fedc3 = t374;
    *(uint8_t*)0x7fff001fedc2 = t375;
    *(uint8_t*)0x7fff001fedc1 = t376;
    *(uint64_t*)0x7fff001fedc0 = v4719;

    // 0x1410833af: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t377;
    *(uint8_t*)0x7fff001fedb6 = t378;
    *(uint8_t*)0x7fff001fedb5 = t379;
    *(uint8_t*)0x7fff001fedb4 = t380;
    *(uint8_t*)0x7fff001fedb3 = t381;
    *(uint8_t*)0x7fff001fedb2 = t382;
    *(uint8_t*)0x7fff001fedb1 = t383;
    *(uint64_t*)0x7fff001fedb0 = v4751;

    // 0x1410833b6: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4734;

    // 0x1410833cc: movzx edi, bl
    *(bytes<0>*)<sym> = t384;
    *(bytes<0>*)<sym> = t385;

    // 0x1410833d2: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t386;
    *(uint8_t*)0x7fff001fee16 = t387;
    *(uint8_t*)0x7fff001fee15 = t388;
    *(uint8_t*)0x7fff001fee14 = t389;
    *(uint8_t*)0x7fff001fee13 = t390;
    *(uint8_t*)0x7fff001fee12 = t391;
    *(uint8_t*)0x7fff001fee11 = t392;
    *(uint64_t*)0x7fff001fee10 = v4820;

    // 0x1410833fa: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
    *(uint64_t*)0x7fff001fee20 = v4854;

    // 0x141083422: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4873;

    // 0x141083426: test r9, r9
    *(bytes<0>*)<sym> = v4721;

    // 0x14108342f: movzx edi, dil
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x14108345c: and r13d, edi
    *(bytes<0>*)<sym> = t402;

    // 0x141083480: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t403;
    *(uint8_t*)0x7fff001fedd6 = t404;
    *(uint8_t*)0x7fff001fedd5 = t405;
    *(uint8_t*)0x7fff001fedd4 = t406;
    *(uint8_t*)0x7fff001fedd3 = t407;
    *(uint8_t*)0x7fff001fedd2 = t408;
    *(uint8_t*)0x7fff001fedd1 = t409;
    *(uint64_t*)0x7fff001fedd0 = v4978;

    // 0x1410834fc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t410;
    *(uint8_t*)0x7fff001fee0e = t411;
    *(uint8_t*)0x7fff001fee0d = t412;
    *(uint8_t*)0x7fff001fee0c = t413;
    *(uint8_t*)0x7fff001fee0b = t414;
    *(uint8_t*)0x7fff001fee0a = t415;
    *(uint8_t*)0x7fff001fee09 = t416;
    *(uint64_t*)0x7fff001fee08 = v5196;

    // 0x14108350b: mov eax, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x14108350e: and eax, r8d
    *(bytes<0>*)<sym> = t418;

    // 0x141083511: add eax, eax
    *(bytes<0>*)<sym> = t419;

    // 0x141083513: lea r11d, [r12 + r8]
    *(bytes<0>*)<sym> = t420;

    // 0x14108351a: sub r11d, eax
    *(bytes<0>*)<sym> = t421;

    // 0x14108352b: and r9d, eax
    *(bytes<0>*)<sym> = t422;

    // 0x141083531: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t423;
    *(uint8_t*)0x7fff001fede6 = t424;
    *(uint8_t*)0x7fff001fede5 = t425;
    *(uint8_t*)0x7fff001fede4 = t426;
    *(uint8_t*)0x7fff001fede3 = t427;
    *(uint8_t*)0x7fff001fede2 = t428;
    *(uint8_t*)0x7fff001fede1 = t429;
    *(uint64_t*)0x7fff001fede0 = v5279;

    // 0x14108353a: mov eax, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x14108353d: and eax, edx
    *(bytes<0>*)<sym> = t430;

    // 0x14108353f: and r10d, edx
    *(bytes<0>*)<sym> = t431;

    // 0x141083542: and r11d, edx
    *(bytes<0>*)<sym> = t432;

    // 0x141083553: mov ebx, r14d
    *(bytes<0>*)<sym> = t433;

    // 0x141083556: and ebx, edx
    *(bytes<0>*)<sym> = t434;

    // 0x141083558: add r14d, esi
    *(bytes<0>*)<sym> = t435;

    // 0x14108355d: cmp eax, r10d
    *(bytes<0>*)<sym> = t436;

    // 0x141083565: cmp r11d, r10d
    *(bytes<0>*)<sym> = t437;

    // 0x14108356f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v5398;

    // 0x14108358f: mov qword ptr [r10 + rdi], r13
    *(uint8_t*)0x7fff001ff00f = 0x37;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x16;
    *(uint8_t*)0x7fff001ff00c = 0xa2;
    *(uint8_t*)0x7fff001ff00b = 0xce;
    *(uint8_t*)0x7fff001ff00a = 0xab;
    *(uint8_t*)0x7fff001ff009 = 0x3f;
    *(uint64_t*)0x7fff001ff008 = v5417;

    // 0x141083593: add r14d, ecx
    *(bytes<0>*)<sym> = t438;

    // 0x141083599: and edi, edx
    *(bytes<0>*)<sym> = t439;

    // 0x14108359b: sub r14d, r9d
    *(bytes<0>*)<sym> = t440;

    // 0x14108359e: sub r14d, eax
    *(bytes<0>*)<sym> = t441;

    // 0x1410835a1: and edx, r14d
    *(bytes<0>*)<sym> = t442;

    // 0x1410835b9: and r8d, r12d
    *(bytes<0>*)<sym> = t443;

    // 0x1410835c4: cmp ebx, edi
    *(bytes<0>*)<sym> = t444;

    // 0x1410835c9: add esi, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x1410835cb: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t446;

    // 0x1410835da: cmp edx, edi
    *(bytes<0>*)<sym> = t447;

    // 0x1410835df: add r9d, eax
    *(bytes<0>*)<sym> = t448;

    // 0x1410835e2: neg r9d
    *(bytes<0>*)<sym> = t449;

    // 0x1410835e5: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t450;

    // 0x14108360c: movzx ecx, r14b
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x14108365e: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t453;
    *(uint8_t*)0x7fff001fee46 = t454;
    *(uint8_t*)0x7fff001fee45 = t455;
    *(uint8_t*)0x7fff001fee44 = t456;
    *(uint8_t*)0x7fff001fee43 = t457;
    *(uint8_t*)0x7fff001fee42 = t458;
    *(uint8_t*)0x7fff001fee41 = t459;
    *(uint64_t*)0x7fff001fee40 = v5763;

    // 0x141083662: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t460;
    *(uint8_t*)0x7fff001fee4e = t461;
    *(uint8_t*)0x7fff001fee4d = t462;
    *(uint8_t*)0x7fff001fee4c = t463;
    *(uint8_t*)0x7fff001fee4b = t464;
    *(uint8_t*)0x7fff001fee4a = t465;
    *(uint8_t*)0x7fff001fee49 = t466;
    *(uint64_t*)0x7fff001fee48 = v5753;

    // 0x14108367c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t467;
    *(uint8_t*)0x7fff001fef36 = t468;
    *(uint8_t*)0x7fff001fef35 = t469;
    *(uint8_t*)0x7fff001fef34 = t470;
    *(uint8_t*)0x7fff001fef33 = t471;
    *(uint8_t*)0x7fff001fef32 = t472;
    *(uint8_t*)0x7fff001fef31 = t473;
    *(uint64_t*)0x7fff001fef30 = v5803;

    // 0x141083688: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t474;
    *(uint8_t*)0x7fff001fef3e = t475;
    *(uint8_t*)0x7fff001fef3d = t476;
    *(uint8_t*)0x7fff001fef3c = t477;
    *(uint8_t*)0x7fff001fef3b = t478;
    *(uint8_t*)0x7fff001fef3a = t479;
    *(uint8_t*)0x7fff001fef39 = t480;
    *(uint64_t*)0x7fff001fef38 = v5822;

    // 0x141083690: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t481;
    *(uint8_t*)0x7fff001fef46 = t482;
    *(uint8_t*)0x7fff001fef45 = t483;
    *(uint8_t*)0x7fff001fef44 = t484;
    *(uint8_t*)0x7fff001fef43 = t485;
    *(uint8_t*)0x7fff001fef42 = t486;
    *(uint8_t*)0x7fff001fef41 = t487;
    *(uint64_t*)0x7fff001fef40 = v5705;

    // 0x1410836a6: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t488;
    *(uint8_t*)0x7fff001fefb6 = t489;
    *(uint8_t*)0x7fff001fefb5 = t490;
    *(uint8_t*)0x7fff001fefb4 = t491;
    *(uint8_t*)0x7fff001fefb3 = t492;
    *(uint8_t*)0x7fff001fefb2 = t493;
    *(uint8_t*)0x7fff001fefb1 = t494;
    *(uint64_t*)0x7fff001fefb0 = v5860;

    // 0x1410836c9: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x7c;
    *(uint8_t*)0x7fff001fefde = 0x3b;
    *(uint8_t*)0x7fff001fefdd = 0x18;
    *(uint8_t*)0x7fff001fefdc = 0x5a;
    *(uint8_t*)0x7fff001fefdb = 0x52;
    *(uint8_t*)0x7fff001fefda = 0xe1;
    *(uint8_t*)0x7fff001fefd9 = 0xce;
    *(uint64_t*)0x7fff001fefd8 = v5890;

    // 0x1410836e9: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t495;
    *(uint8_t*)0x7fff001fefe6 = t496;
    *(uint8_t*)0x7fff001fefe5 = t497;
    *(uint8_t*)0x7fff001fefe4 = t498;
    *(uint8_t*)0x7fff001fefe3 = t499;
    *(uint8_t*)0x7fff001fefe2 = t500;
    *(uint8_t*)0x7fff001fefe1 = t501;
    *(uint64_t*)0x7fff001fefe0 = v5921;

    // 0x1403e2ed1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x1403e2ed6;

    // 0x1403e2ede: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = 0x1403e2ee2;

    // 0x374b16a2ceab3f6c: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t502;
    *(uint8_t*)0x374b16a2ceab3f6c = t502;

    // 0x374b16a2ceab3f6e: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t503;
    *(uint8_t*)0x374b16a2ceab3f6c = t503;

    // 0x374b16a2ceab3f70: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t504;
    *(uint8_t*)0x374b16a2ceab3f6c = t504;

    // 0x374b16a2ceab3f72: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t505;
    *(uint8_t*)0x374b16a2ceab3f6c = t505;

    // 0x374b16a2ceab3f74: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t506;
    *(uint8_t*)0x374b16a2ceab3f6c = t506;

    // 0x374b16a2ceab3f76: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t507;
    *(uint8_t*)0x374b16a2ceab3f6c = t507;

    // 0x374b16a2ceab3f78: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t508;
    *(uint8_t*)0x374b16a2ceab3f6c = t508;

    // 0x374b16a2ceab3f7a: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t509;
    *(uint8_t*)0x374b16a2ceab3f6c = t509;

    // 0x374b16a2ceab3f7c: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t510;
    *(uint8_t*)0x374b16a2ceab3f6c = t510;

    // 0x374b16a2ceab3f7e: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t511;
    *(uint8_t*)0x374b16a2ceab3f6c = t511;

    // 0x374b16a2ceab3f80: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t512;
    *(uint8_t*)0x374b16a2ceab3f6c = t512;

    // 0x374b16a2ceab3f82: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t513;
    *(uint8_t*)0x374b16a2ceab3f6c = t513;

    // 0x374b16a2ceab3f84: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t514;
    *(uint8_t*)0x374b16a2ceab3f6c = t514;

    // 0x374b16a2ceab3f86: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t515;
    *(uint8_t*)0x374b16a2ceab3f6c = t515;

    // 0x374b16a2ceab3f88: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t516;
    *(uint8_t*)0x374b16a2ceab3f6c = t516;

    // 0x374b16a2ceab3f8a: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t517;
    *(uint8_t*)0x374b16a2ceab3f6c = t517;

    // 0x374b16a2ceab3f8c: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t518;
    *(uint8_t*)0x374b16a2ceab3f6c = t518;

    // 0x374b16a2ceab3f8e: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t519;
    *(uint8_t*)0x374b16a2ceab3f6c = t519;

    // 0x374b16a2ceab3f90: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t520;
    *(uint8_t*)0x374b16a2ceab3f6c = t520;

    // 0x374b16a2ceab3f92: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t521;
    *(uint8_t*)0x374b16a2ceab3f6c = t521;

    // 0x374b16a2ceab3f94: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t522;
    *(uint8_t*)0x374b16a2ceab3f6c = t522;

    // 0x374b16a2ceab3f96: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t523;
    *(uint8_t*)0x374b16a2ceab3f6c = t523;

    // 0x374b16a2ceab3f98: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t524;
    *(uint8_t*)0x374b16a2ceab3f6c = t524;

    // 0x374b16a2ceab3f9a: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t525;
    *(uint8_t*)0x374b16a2ceab3f6c = t525;

    // 0x374b16a2ceab3f9c: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t526;
    *(uint8_t*)0x374b16a2ceab3f6c = t526;

    // 0x374b16a2ceab3f9e: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t527;
    *(uint8_t*)0x374b16a2ceab3f6c = t527;

    // 0x374b16a2ceab3fa0: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t528;
    *(uint8_t*)0x374b16a2ceab3f6c = t528;

    // 0x374b16a2ceab3fa2: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t529;
    *(uint8_t*)0x374b16a2ceab3f6c = t529;

    // 0x374b16a2ceab3fa4: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t530;
    *(uint8_t*)0x374b16a2ceab3f6c = t530;

    // 0x374b16a2ceab3fa6: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t531;
    *(uint8_t*)0x374b16a2ceab3f6c = t531;

    // 0x374b16a2ceab3fa8: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t532;
    *(uint8_t*)0x374b16a2ceab3f6c = t532;

    // 0x374b16a2ceab3faa: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t533;
    *(uint8_t*)0x374b16a2ceab3f6c = t533;

    // 0x374b16a2ceab3fac: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t534;
    *(uint8_t*)0x374b16a2ceab3f6c = t534;

    // 0x374b16a2ceab3fae: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t535;
    *(uint8_t*)0x374b16a2ceab3f6c = t535;

    // 0x374b16a2ceab3fb0: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t536;
    *(uint8_t*)0x374b16a2ceab3f6c = t536;

    // 0x374b16a2ceab3fb2: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t537;
    *(uint8_t*)0x374b16a2ceab3f6c = t537;

    // 0x374b16a2ceab3fb4: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t538;
    *(uint8_t*)0x374b16a2ceab3f6c = t538;

    // 0x374b16a2ceab3fb6: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t539;
    *(uint8_t*)0x374b16a2ceab3f6c = t539;

    // 0x374b16a2ceab3fb8: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t540;
    *(uint8_t*)0x374b16a2ceab3f6c = t540;

    // 0x374b16a2ceab3fba: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t541;
    *(uint8_t*)0x374b16a2ceab3f6c = t541;

    // 0x374b16a2ceab3fbc: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t542;
    *(uint8_t*)0x374b16a2ceab3f6c = t542;

    // 0x374b16a2ceab3fbe: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t543;
    *(uint8_t*)0x374b16a2ceab3f6c = t543;

    // 0x374b16a2ceab3fc0: add byte ptr [rax], al
    *(uint8_t*)0x374b16a2ceab3f6c = t544;
    *(uint8_t*)0x374b16a2ceab3f6c = t544;
```
