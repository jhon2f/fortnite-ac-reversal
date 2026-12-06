# Devirtualized pseudocode — chain bdll_1803a9844

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a9844` |
| seed | `0x81aa1c93a2b95ad` |
| insns_emulated | `3243` |
| expected_insns | `836` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x37cd79789aa9ed40` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 843 |
| raw mem_writes | 5774 |
| stmts after lifting | 2119 |
| constant-only writes before fold | 1223 |
| constant-only writes after fold  | 1223 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x37cd79789aa9db5a
   rcx = 0x5835a1d3a6ea00ce
   rdx = 0x9c39b314798f2a34
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x37cd79789aa9ed42
```

## CSE common sub-expressions

```
    t1 = (v2815 - v2813)
    t2 = (v2922 - v2813)
    t3 = (v2915 + v2924)
    t4 = (v2948 + v2940)
    t5 = (v2817 - v3123)
    t6 = (v3138 + v3130)
    t7 = (v3150 + v2924)
    t8 = (v3157 - v3123)
    t9 = (v3185 + v3177)
   t10 = (v3123 + v2813)
   t11 = concat(extract<63:8>(v2055), 0x0)
   t12 = (v3797 ^ v3795)
   t13 = (v3799 * v3795)
   t14 = (v3810 >> 0x3c)
   t15 = (v3819 >> 0x20)
   t16 = (v3821 >> (zext<64>(extract<7:0>(v3812)) & 0x3f))
   t17 = (v3828 ^ v3806)
   t18 = (v3835 * v3795)
   t19 = (v3848 ^ v3846)
   t20 = (v3850 * v3846)
   t21 = (v3861 >> 0x3c)
   t22 = (v3870 >> 0x20)
   t23 = (v3872 >> (zext<64>(extract<7:0>(v3863)) & 0x3f))
   t24 = (v3879 ^ v3857)
   t25 = (v3886 * v3846)
   t26 = (v3842 ^ v3893)
   t27 = (v3904 ^ v3897)
   t28 = (v3915 ^ v3913)
   t29 = (v3917 * v3913)
   t30 = (v3928 >> 0x3c)
   t31 = (v3937 >> 0x20)
   t32 = (v3939 >> (zext<64>(extract<7:0>(v3930)) & 0x3f))
   t33 = (v3946 ^ v3924)
   t34 = (v3953 * v3913)
   t35 = (v3960 ^ v3893)
   t36 = (v3973 ^ v3971)
   t37 = (v3986 * v3971)
   t38 = (v3997 >> 0x3c)
   t39 = (v4017 >> 0x20)
   t40 = (v4019 >> (zext<64>(extract<7:0>(v3999)) & 0x3f))
   t41 = (v4033 ^ v3964)
   t42 = (v4035 | v3906)
   t43 = (v4026 ^ v3993)
   t44 = (v4049 * v3971)
   t45 = (v4056 ^ v3893)
   t46 = (v4067 ^ v4060)
   t47 = (v4069 | v4042)
   t48 = concat(0x0, ((v4126 == 1) ? 0x1 : 0x0))
   t49 = (v3793 ^ v4132)
   t50 = (v4134 * v4132)
   t51 = (v4145 >> 0x3c)
   t52 = (v4154 >> 0x20)
   t53 = (v4156 >> (zext<64>(extract<7:0>(v4147)) & 0x3f))
   t54 = (v4163 ^ v4141)
   t55 = (v4188 * v4132)
   t56 = (v4195 ^ v3893)
   t57 = (v4235 + v4227)
   t58 = (v4281 ^ v4279)
   t59 = (v4283 * v4279)
   t60 = (v4294 >> 0x3c)
   t61 = (v4303 >> 0x20)
   t62 = (v4305 >> (zext<64>(extract<7:0>(v4296)) & 0x3f))
   t63 = (v4312 ^ v4290)
   t64 = (v4327 * v4279)
   t65 = (v4340 ^ v4338)
   t66 = (v4342 * v4338)
   t67 = (v4353 >> 0x3c)
   t68 = (v4362 >> 0x20)
   t69 = (v4364 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t70 = (v4371 ^ v4349)
   t71 = (v4378 * v4338)
   t72 = (v4385 ^ v4334)
   t73 = concat(0x29313655b6abde, ((v4451 == 1) ? 0x1 : 0x0))
   t74 = (v4461 ^ v4459)
   t75 = (v4463 * v4459)
   t76 = (v4474 >> 0x3c)
   t77 = (v4483 >> 0x20)
   t78 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t79 = (v4492 ^ v4470)
   t80 = (v4499 * v4459)
   t81 = (v4506 ^ v4334)
   t82 = concat(0x0, ((v4525 == 1) ? 0x1 : 0x0))
   t83 = (v4535 ^ v4533)
   t84 = (v4537 * v4533)
   t85 = (v4548 >> 0x3c)
   t86 = (v4557 >> 0x20)
   t87 = (v4559 >> (zext<64>(extract<7:0>(v4550)) & 0x3f))
   t88 = (v4566 ^ v4544)
   t89 = (v4573 * v4533)
   t90 = (v4580 ^ v4334)
   t91 = concat(0x0, ((v4599 == 1) ? 0x1 : 0x0))
   t92 = (v4628 ^ v4626)
   t93 = (v4630 * v4626)
   t94 = (v4641 >> 0x3c)
   t95 = (v4650 >> 0x20)
   t96 = (v4652 >> (zext<64>(extract<7:0>(v4643)) & 0x3f))
   t97 = (v4773 ^ v4637)
   t98 = (v4775 * v4626)
   t99 = (v4782 ^ v4334)
  t100 = (v4835 ^ v4833)
  t101 = (v4837 * v4833)
  t102 = (v4848 >> 0x3c)
  t103 = (v4857 >> 0x20)
  t104 = (v4859 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
  t105 = (v4873 + v4825)
  t106 = (v4866 ^ v4844)
  t107 = (v4883 * v4833)
  t108 = (v4896 ^ v4894)
  t109 = (v4898 * v4894)
  t110 = (v4909 >> 0x3c)
  t111 = (v4918 >> 0x20)
  t112 = (v4920 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
  t113 = (v4927 ^ v4905)
  t114 = (v4934 * v4894)
  t115 = zext<?>(v4945)
  t116 = concat(extract<63:8>(v4946), (((v4525 == 1) ? 0x1 : 0x0) & ((v4451 == 1) ? 0x1 : 0x0)))
  t117 = concat(extract<63:8>(v4946), ((((v4525 == 1) ? 0x1 : 0x0) & ((v4451 == 1) ? 0x1 : 0x0)) & ((v4599 == 1) ? 0x1 : 0x0)))
  t118 = zext<?>(v4963)
  t119 = (v4890 ^ v4941)
  t120 = concat(0x0, ((v5070 == 1) ? 0x1 : 0x0))
  t121 = (v5080 ^ v5078)
  t122 = (v5082 * v5078)
  t123 = (v5093 >> 0x3c)
  t124 = (v5102 >> 0x20)
  t125 = (v5104 >> (zext<64>(extract<7:0>(v5095)) & 0x3f))
  t126 = (v5111 ^ v5089)
  t127 = (v5118 * v5078)
  t128 = (v5125 ^ v4941)
  t129 = concat(0x0, ((v5151 == 1) ? 0x1 : 0x0))
  t130 = (v5168 ^ v5166)
  t131 = (v5170 * v5166)
  t132 = (v5181 >> 0x3c)
  t133 = (v5190 >> 0x20)
  t134 = (v5192 >> (zext<64>(extract<7:0>(v5183)) & 0x3f))
  t135 = (v5199 ^ v5177)
  t136 = (v5223 * v5166)
  t137 = concat(0x0, (((v5070 == 1) ? 0x1 : 0x0) & ((v5151 == 1) ? 0x1 : 0x0)))
  t138 = (v5230 ^ v4941)
  t139 = concat(0x0, ((v5263 == 1) ? 0x1 : 0x0))
  t140 = (v5285 - v4722)
  t141 = (v5357 ^ v5359)
  t142 = (v5361 * v5359)
  t143 = (v5372 >> 0x3c)
  t144 = (v5381 >> 0x20)
  t145 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
  t146 = (v5390 ^ v5368)
  t147 = (v5397 * v5359)
  t148 = (v5404 ^ v4941)
  t149 = (v5449 + v5441)
  t150 = (v5644 ^ v5695)
  t151 = (v5704 - v5697)
  t152 = (v5695 - v5697)
  t153 = concat(0x0, (((v4525 == 1) ? 0x1 : 0x0) & ((v4599 == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, ((((v4525 == 1) ? 0x1 : 0x0) & ((v4599 == 1) ? 0x1 : 0x0)) & ((v4451 == 1) ? 0x1 : 0x0)))
  t155 = zext<?>(v5981)
  t156 = zext<?>(v6018)
  t157 = concat(extract<63:8>(v6019), (((v5263 == 1) ? 0x1 : 0x0) & ((v5070 == 1) ? 0x1 : 0x0)))
  t158 = concat(extract<63:8>(v6019), 0x0)
  t159 = (v6297 + v5408)
  t160 = (v6353 + v6345)
  t161 = (v6563 - v6555)
  t162 = (v6573 + v6565)
  t163 = (v6617 - v6555)
  t164 = (v6647 + v6639)
  t165 = (v7164 * v7162)
  t166 = (v7170 >> 0x20)
  t167 = (v7179 >> 0x3c)
  t168 = (v7172 >> (zext<64>(extract<7:0>(v7181)) & 0x3f))
  t169 = (v7188 ^ v7166)
  t170 = (v7195 * v7162)
  t171 = (v7202 ^ v7004)
  t172 = (v7230 * v7206)
  t173 = (v7236 ^ v7004)
  t174 = (v7238 ^ v7232)
  t175 = (v7252 * v7206)
  t176 = (v7258 ^ v7254)
  t177 = (v7206 * v7160)
  t178 = (v7297 - v7293)
  t179 = extract<63:56>(v2059)
  t180 = extract<55:48>(v2059)
  t181 = extract<47:40>(v2059)
  t182 = extract<39:32>(v2059)
  t183 = extract<31:24>(v2059)
  t184 = extract<23:16>(v2059)
  t185 = extract<15:8>(v2059)
  t186 = extract<63:56>(v2050)
  t187 = extract<55:48>(v2050)
  t188 = extract<47:40>(v2050)
  t189 = extract<39:32>(v2050)
  t190 = extract<31:24>(v2050)
  t191 = extract<23:16>(v2050)
  t192 = extract<15:8>(v2050)
  t193 = extract<63:56>(v2056)
  t194 = extract<55:48>(v2056)
  t195 = extract<47:40>(v2056)
  t196 = extract<39:32>(v2056)
  t197 = extract<31:24>(v2056)
  t198 = extract<23:16>(v2056)
  t199 = extract<15:8>(v2056)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2049)
  t208 = extract<55:48>(v2049)
  t209 = extract<47:40>(v2049)
  t210 = extract<39:32>(v2049)
  t211 = extract<31:24>(v2049)
  t212 = extract<23:16>(v2049)
  t213 = extract<15:8>(v2049)
  t214 = extract<63:56>(v2055)
  t215 = extract<55:48>(v2055)
  t216 = extract<47:40>(v2055)
  t217 = extract<39:32>(v2055)
  t218 = extract<31:24>(v2055)
  t219 = extract<23:16>(v2055)
  t220 = extract<15:8>(v2055)
  t221 = extract<63:56>(v2054)
  t222 = extract<55:48>(v2054)
  t223 = extract<47:40>(v2054)
  t224 = extract<39:32>(v2054)
  t225 = extract<31:24>(v2054)
  t226 = extract<23:16>(v2054)
  t227 = extract<15:8>(v2054)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2247)
  t236 = extract<55:48>(v2247)
  t237 = extract<47:40>(v2247)
  t238 = extract<39:32>(v2247)
  t239 = extract<31:24>(v2247)
  t240 = extract<23:16>(v2247)
  t241 = extract<15:8>(v2247)
  t242 = extract<63:56>(v2058)
  t243 = extract<55:48>(v2058)
  t244 = extract<47:40>(v2058)
  t245 = extract<39:32>(v2058)
  t246 = extract<31:24>(v2058)
  t247 = extract<23:16>(v2058)
  t248 = extract<15:8>(v2058)
  t249 = extract<63:56>(v2053)
  t250 = extract<55:48>(v2053)
  t251 = extract<47:40>(v2053)
  t252 = extract<39:32>(v2053)
  t253 = extract<31:24>(v2053)
  t254 = extract<23:16>(v2053)
  t255 = extract<15:8>(v2053)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v3226)
  t264 = extract<55:48>(v3226)
  t265 = extract<47:40>(v3226)
  t266 = extract<39:32>(v3226)
  t267 = extract<31:24>(v3226)
  t268 = extract<23:16>(v3226)
  t269 = extract<15:8>(v3226)
  t270 = extract<63:56>(v3793)
  t271 = extract<55:48>(v3793)
  t272 = extract<47:40>(v3793)
  t273 = extract<39:32>(v3793)
  t274 = extract<31:24>(v3793)
  t275 = extract<23:16>(v3793)
  t276 = extract<15:8>(v3793)
  t277 = extract<63:56>(v4199)
  t278 = extract<55:48>(v4199)
  t279 = extract<47:40>(v4199)
  t280 = extract<39:32>(v4199)
  t281 = extract<31:24>(v4199)
  t282 = extract<23:16>(v4199)
  t283 = extract<15:8>(v4199)
  t284 = (v4436 - v4443)
  t285 = ((v4451 == 1) ? 0x1 : 0x0)
  t286 = (v4510 - v4517)
  t287 = ((v4525 == 1) ? 0x1 : 0x0)
  t288 = (v4584 - v4591)
  t289 = extract<63:56>(v2813)
  t290 = extract<55:48>(v2813)
  t291 = extract<47:40>(v2813)
  t292 = extract<39:32>(v2813)
  t293 = extract<31:24>(v2813)
  t294 = extract<23:16>(v2813)
  t295 = extract<15:8>(v2813)
  t296 = ((v4599 == 1) ? 0x1 : 0x0)
  t297 = extract<63:56>(v4696)
  t298 = extract<55:48>(v4696)
  t299 = extract<47:40>(v4696)
  t300 = extract<39:32>(v4696)
  t301 = extract<31:24>(v4696)
  t302 = extract<23:16>(v4696)
  t303 = extract<15:8>(v4696)
  t304 = extract<63:56>(v4709)
  t305 = extract<55:48>(v4709)
  t306 = extract<47:40>(v4709)
  t307 = extract<39:32>(v4709)
  t308 = extract<31:24>(v4709)
  t309 = extract<23:16>(v4709)
  t310 = extract<15:8>(v4709)
  t311 = extract<63:56>(v4786)
  t312 = extract<55:48>(v4786)
  t313 = extract<47:40>(v4786)
  t314 = extract<39:32>(v4786)
  t315 = extract<31:24>(v4786)
  t316 = extract<23:16>(v4786)
  t317 = extract<15:8>(v4786)
  t318 = extract<31:0>(v4527)
  t319 = ((((v4525 == 1) ? 0x1 : 0x0) & ((v4451 == 1) ? 0x1 : 0x0)) & ((v4599 == 1) ? 0x1 : 0x0))
  t320 = zext<?>(v4962)
  t321 = (v5055 - v5062)
  t322 = ((v5070 == 1) ? 0x1 : 0x0)
  t323 = (v5129 - v5136)
  t324 = (v5248 - v5255)
  t325 = extract<31:0>(v5267)
  t326 = extract<63:56>(v5566)
  t327 = extract<55:48>(v5566)
  t328 = extract<47:40>(v5566)
  t329 = extract<39:32>(v5566)
  t330 = extract<31:24>(v5566)
  t331 = extract<23:16>(v5566)
  t332 = extract<15:8>(v5566)
  t333 = extract<63:56>(v5349)
  t334 = extract<55:48>(v5349)
  t335 = extract<47:40>(v5349)
  t336 = extract<39:32>(v5349)
  t337 = extract<31:24>(v5349)
  t338 = extract<23:16>(v5349)
  t339 = extract<15:8>(v5349)
  t340 = extract<63:56>(v5718)
  t341 = extract<55:48>(v5718)
  t342 = extract<47:40>(v5718)
  t343 = extract<39:32>(v5718)
  t344 = extract<31:24>(v5718)
  t345 = extract<23:16>(v5718)
  t346 = extract<15:8>(v5718)
  t347 = extract<63:56>(v5749)
  t348 = extract<55:48>(v5749)
  t349 = extract<47:40>(v5749)
  t350 = extract<39:32>(v5749)
  t351 = extract<31:24>(v5749)
  t352 = extract<23:16>(v5749)
  t353 = extract<15:8>(v5749)
  t354 = ((((v4525 == 1) ? 0x1 : 0x0) & ((v4599 == 1) ? 0x1 : 0x0)) & ((v4451 == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v5980)
  t356 = extract<63:56>(v7010)
  t357 = extract<55:48>(v7010)
  t358 = extract<47:40>(v7010)
  t359 = extract<39:32>(v7010)
  t360 = extract<31:24>(v7010)
  t361 = extract<23:16>(v7010)
  t362 = extract<15:8>(v7010)
  t363 = extract<63:56>(v7014)
  t364 = extract<55:48>(v7014)
  t365 = extract<47:40>(v7014)
  t366 = extract<39:32>(v7014)
  t367 = extract<31:24>(v7014)
  t368 = extract<23:16>(v7014)
  t369 = extract<15:8>(v7014)
  t370 = extract<63:56>(v7034)
  t371 = extract<55:48>(v7034)
  t372 = extract<47:40>(v7034)
  t373 = extract<39:32>(v7034)
  t374 = extract<31:24>(v7034)
  t375 = extract<23:16>(v7034)
  t376 = extract<15:8>(v7034)
  t377 = extract<63:56>(v7030)
  t378 = extract<55:48>(v7030)
  t379 = extract<47:40>(v7030)
  t380 = extract<39:32>(v7030)
  t381 = extract<31:24>(v7030)
  t382 = extract<23:16>(v7030)
  t383 = extract<15:8>(v7030)
  t384 = extract<63:56>(v6988)
  t385 = extract<55:48>(v6988)
  t386 = extract<47:40>(v6988)
  t387 = extract<39:32>(v6988)
  t388 = extract<31:24>(v6988)
  t389 = extract<23:16>(v6988)
  t390 = extract<15:8>(v6988)
  t391 = extract<63:56>(v7022)
  t392 = extract<55:48>(v7022)
  t393 = extract<47:40>(v7022)
  t394 = extract<39:32>(v7022)
  t395 = extract<31:24>(v7022)
  t396 = extract<23:16>(v7022)
  t397 = extract<15:8>(v7022)
  t398 = extract<7:0>(v7299)
  t399 = (0x2 * extract<7:0>(v7299))
  t400 = (0x3 * extract<7:0>(v7299))
  t401 = (0x4 * extract<7:0>(v7299))
  t402 = (0x5 * extract<7:0>(v7299))
  t403 = (0x6 * extract<7:0>(v7299))
  t404 = (0x7 * extract<7:0>(v7299))
  t405 = (0x8 * extract<7:0>(v7299))
  t406 = (0x9 * extract<7:0>(v7299))
  t407 = (0xa * extract<7:0>(v7299))
  t408 = (0xb * extract<7:0>(v7299))
  t409 = (0xc * extract<7:0>(v7299))
  t410 = (0xd * extract<7:0>(v7299))
  t411 = (0xe * extract<7:0>(v7299))
  t412 = (0xf * extract<7:0>(v7299))
  t413 = (0x10 * extract<7:0>(v7299))
  t414 = (0x11 * extract<7:0>(v7299))
  t415 = (0x12 * extract<7:0>(v7299))
  t416 = (0x13 * extract<7:0>(v7299))
  t417 = (0x14 * extract<7:0>(v7299))
  t418 = (0x15 * extract<7:0>(v7299))
  t419 = (0x16 * extract<7:0>(v7299))
  t420 = (0x17 * extract<7:0>(v7299))
  t421 = (0x18 * extract<7:0>(v7299))
  t422 = (0x19 * extract<7:0>(v7299))
  t423 = (0x1a * extract<7:0>(v7299))
  t424 = (0x1b * extract<7:0>(v7299))
  t425 = (0x1c * extract<7:0>(v7299))
  t426 = (0x1d * extract<7:0>(v7299))
  t427 = (0x1e * extract<7:0>(v7299))
  t428 = (0x1f * extract<7:0>(v7299))
  t429 = (0x20 * extract<7:0>(v7299))
  t430 = (0x21 * extract<7:0>(v7299))
  t431 = (0x22 * extract<7:0>(v7299))
  t432 = (0x23 * extract<7:0>(v7299))
  t433 = (0x24 * extract<7:0>(v7299))
  t434 = (0x25 * extract<7:0>(v7299))
  t435 = (0x26 * extract<7:0>(v7299))
  t436 = (0x27 * extract<7:0>(v7299))
  t437 = (0x28 * extract<7:0>(v7299))
  t438 = (0x29 * extract<7:0>(v7299))
  t439 = (0x2a * extract<7:0>(v7299))
  t440 = (0x2b * extract<7:0>(v7299))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f1e822: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d331f0: mov rbp, rsp
    rbp = v2791;

    // 0x180d331fa: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x180d33206: sub rax, r13
    rax = t1;

    // 0x180d33209: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2752;

    // 0x180d33225: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180d33234: mov rcx, r9
    rcx = v2844;

    // 0x180d3323b: mov rdi, rcx
    rdi = v2861;

    // 0x180d33265: mov rbx, rdx
    rbx = v2909;

    // 0x180d33275: mov rcx, r8
    rcx = v2846;

    // 0x180d33278: sub rcx, r13
    rcx = t2;

    // 0x180d3327b: add rdx, rcx
    rdx = t3;

    // 0x180d3327e: sub rdx, rdi
    rdx = v2932;

    // 0x180d3328b: add rdi, rdx
    rdi = t4;

    // 0x180d332d3: add rdi, r10
    rdi = v2984;

    // 0x180d3330d: add rdi, r11
    rdi = v3054;

    // 0x180d33324: sub rax, rdi
    rax = t5;

    // 0x180d33331: add rdx, rax
    rdx = t6;

    // 0x180d33341: add rax, rcx
    rax = t7;

    // 0x180d33348: sub rax, rdi
    rax = t8;

    // 0x180d3334b: sub rax, rdx
    rax = v3169;

    // 0x180d33358: add rcx, rax
    rcx = t9;

    // 0x180d3335b: add rdi, r13
    rdi = t10;

    // 0x180d3335e: add rdi, rdx
    rdi = v3195;

    // 0x180d33369: add rdi, rcx
    rdi = v3203;

    // 0x180d3338a: mov r8, rsi
    r8 = v2825;

    // 0x180d333ae: mov rdi, rcx
    rdi = v3296;

    // 0x180d333b5: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180d333c7: mov r11, rcx
    r11 = v3310;

    // 0x180d333ca: mov rbx, rcx
    rbx = v3310;

    // 0x180d333cd: xor r11, rax
    r11 = v3312;

    // 0x180d333d4: mov rcx, r11
    rcx = v3325;

    // 0x180d333db: mov rdx, r11
    rdx = v3325;

    // 0x180d333e5: add rdi, rsi
    rdi = v3306;

    // 0x180d333fd: mov rsi, rbx
    rsi = v3316;

    // 0x180d33400: mov rdi, rbx
    rdi = v3316;

    // 0x180d33403: xor rsi, rax
    rsi = v3384;

    // 0x180d3340a: mov rcx, rsi
    rcx = v3397;

    // 0x180d33411: mov r11, rsi
    r11 = v3397;

    // 0x180d3341e: mov r14, r11
    r14 = v3426;

    // 0x180d3342b: mov r11, rbx
    r11 = v3316;

    // 0x180d3342e: xor r11, rsi
    r11 = v3435;

    // 0x180d33435: mov rcx, r11
    rcx = v3446;

    // 0x180d3343c: mov rbx, r11
    rbx = v3446;

    // 0x180d33478: add rcx, rax
    rcx = v3527;

    // 0x180d334a9: sete r15b
    r15 = t11;

    // 0x180d334c2: mov r11, rdi
    r11 = v3388;

    // 0x180d334c5: xor r11, rsi
    r11 = v3599;

    // 0x180d334cc: mov rcx, r11
    rcx = v3621;

    // 0x180d334d3: mov rbx, r11
    rbx = v3621;

    // 0x180d334fa: mov r14, rsi
    r14 = v3685;

    // 0x180d3350e: xor rdi, rsi
    rdi = v3700;

    // 0x180d33515: mov rcx, rdi
    rcx = v3709;

    // 0x180d3351c: mov rbx, rdi
    rbx = v3709;

    // 0x180d3354e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180d33560: mov r11, rax
    r11 = v3793;

    // 0x180d33563: xor r11, rsi
    r11 = t12;

    // 0x180d33566: imul r11, rsi
    r11 = t13;

    // 0x180d3356a: mov rcx, r11
    rcx = v3806;

    // 0x180d3356d: shr rcx, 0x3c
    rcx = t14;

    // 0x180d33571: mov rbx, r11
    rbx = v3806;

    // 0x180d33574: shr rbx, 0x20
    rbx = t15;

    // 0x180d33578: shr rbx, cl
    rbx = t16;

    // 0x180d3357b: xor rbx, r11
    rbx = t17;

    // 0x180d3357e: imul rbx, rsi
    rbx = t18;

    // 0x180d3358c: mov r14, rax
    r14 = v3793;

    // 0x180d3358f: xor r14, r11
    r14 = t19;

    // 0x180d33592: imul r14, r11
    r14 = t20;

    // 0x180d33596: mov rcx, r14
    rcx = v3857;

    // 0x180d33599: shr rcx, 0x3c
    rcx = t21;

    // 0x180d3359d: mov rsi, r14
    rsi = v3857;

    // 0x180d335a0: shr rsi, 0x20
    rsi = t22;

    // 0x180d335a4: shr rsi, cl
    rsi = t23;

    // 0x180d335a7: xor rsi, r14
    rsi = t24;

    // 0x180d335aa: imul rsi, r11
    rsi = t25;

    // 0x180d335ae: xor rbx, rsi
    rbx = t26;

    // 0x180d335bb: xor r11, rbx
    r11 = t27;

    // 0x180d335c8: mov r15, rax
    r15 = v3793;

    // 0x180d335cb: xor r15, r14
    r15 = t28;

    // 0x180d335ce: imul r15, r14
    r15 = t29;

    // 0x180d335d2: mov rcx, r15
    rcx = v3924;

    // 0x180d335d5: shr rcx, 0x3c
    rcx = t30;

    // 0x180d335d9: mov rbx, r15
    rbx = v3924;

    // 0x180d335dc: shr rbx, 0x20
    rbx = t31;

    // 0x180d335e0: shr rbx, cl
    rbx = t32;

    // 0x180d335e3: xor rbx, r15
    rbx = t33;

    // 0x180d335e6: imul rbx, r14
    rbx = t34;

    // 0x180d335ea: xor rbx, rsi
    rbx = t35;

    // 0x180d335f7: mov r15, rax
    r15 = v3793;

    // 0x180d33601: xor r15, r14
    r15 = t36;

    // 0x180d33604: imul r15, r14
    r15 = t37;

    // 0x180d33608: mov rcx, r15
    rcx = v3993;

    // 0x180d3360b: shr rcx, 0x3c
    rcx = t38;

    // 0x180d33613: mov r12, r15
    r12 = v3993;

    // 0x180d33616: shr r12, 0x20
    r12 = t39;

    // 0x180d3361a: shr r12, cl
    r12 = t40;

    // 0x180d33627: xor rcx, rbx
    rcx = t41;

    // 0x180d3362a: or rcx, r11
    rcx = t42;

    // 0x180d3362d: xor r12, r15
    r12 = t43;

    // 0x180d33630: imul r12, r14
    r12 = t44;

    // 0x180d33634: xor r12, rsi
    r12 = t45;

    // 0x180d33641: xor r11, r12
    r11 = t46;

    // 0x180d3365b: sub rdx, r8
    rdx = v4100;

    // 0x180d33665: or r11, rcx
    r11 = t47;

    // 0x180d33668: sete bl
    rbx = t48;

    // 0x180d3366b: mov r14, rbx
    r14 = v4128;

    // 0x180d33678: xor rax, r11
    rax = t49;

    // 0x180d3367b: imul rax, r11
    rax = t50;

    // 0x180d3367f: mov rcx, rax
    rcx = v4141;

    // 0x180d33682: shr rcx, 0x3c
    rcx = t51;

    // 0x180d33686: mov r15, rax
    r15 = v4141;

    // 0x180d33689: shr r15, 0x20
    r15 = t52;

    // 0x180d3368d: shr r15, cl
    r15 = t53;

    // 0x180d3369a: xor r15, rax
    r15 = t54;

    // 0x180d3369d: imul r15, r11
    r15 = t55;

    // 0x180d336a1: xor r15, rsi
    r15 = t56;

    // 0x180d336ab: add rdx, r8
    rdx = v4096;

    // 0x180d336ae: mov rax, r15
    rax = v4199;

    // 0x180d336b1: sub rax, rdx
    rax = v4225;

    // 0x180d336be: add r12, rax
    r12 = t57;

    // 0x180d336d1: mov r11, qword ptr [rbp - 0x48]
    r11 = v2825;

    // 0x180d336ea: mov r9, r13
    r9 = v2813;

    // 0x180d336ed: xor r9, rsi
    r9 = t58;

    // 0x180d336f0: imul r9, rsi
    r9 = t59;

    // 0x180d336f4: mov rcx, r9
    rcx = v4290;

    // 0x180d336f7: shr rcx, 0x3c
    rcx = t60;

    // 0x180d336fb: mov rax, r9
    rax = v4290;

    // 0x180d336fe: shr rax, 0x20
    rax = t61;

    // 0x180d33702: shr rax, cl
    rax = t62;

    // 0x180d33705: add r12, rdx
    r12 = v4217;

    // 0x180d33708: xor rax, r9
    rax = t63;

    // 0x180d3370b: imul rax, rsi
    rax = t64;

    // 0x180d33719: mov rsi, r13
    rsi = v2813;

    // 0x180d3371c: xor rsi, rdx
    rsi = t65;

    // 0x180d3371f: imul rsi, rdx
    rsi = t66;

    // 0x180d33723: mov rcx, rsi
    rcx = v4349;

    // 0x180d33726: shr rcx, 0x3c
    rcx = t67;

    // 0x180d3372a: mov r9, rsi
    r9 = v4349;

    // 0x180d3372d: shr r9, 0x20
    r9 = t68;

    // 0x180d33731: shr r9, cl
    r9 = t69;

    // 0x180d33734: xor r9, rsi
    r9 = t70;

    // 0x180d33737: imul r9, rdx
    r9 = t71;

    // 0x180d3374b: sub rdx, r12
    rdx = v4398;

    // 0x180d3375d: xor r9, rax
    r9 = t72;

    // 0x180d3376d: sete r11b
    r11 = t73;

    // 0x180d3377f: mov rsi, r13
    rsi = v2813;

    // 0x180d33782: xor rsi, rdx
    rsi = t74;

    // 0x180d33785: imul rsi, rdx
    rsi = t75;

    // 0x180d33789: mov rcx, rsi
    rcx = v4470;

    // 0x180d3378c: shr rcx, 0x3c
    rcx = t76;

    // 0x180d33790: mov r9, rsi
    r9 = v4470;

    // 0x180d33793: shr r9, 0x20
    r9 = t77;

    // 0x180d33797: shr r9, cl
    r9 = t78;

    // 0x180d3379a: xor r9, rsi
    r9 = t79;

    // 0x180d3379d: imul r9, rdx
    r9 = t80;

    // 0x180d337a1: xor r9, rax
    r9 = t81;

    // 0x180d337b1: sete r14b
    r14 = t82;

    // 0x180d337c3: mov rsi, r13
    rsi = v2813;

    // 0x180d337c6: xor rsi, rdx
    rsi = t83;

    // 0x180d337c9: imul rsi, rdx
    rsi = t84;

    // 0x180d337cd: mov rcx, rsi
    rcx = v4544;

    // 0x180d337d0: shr rcx, 0x3c
    rcx = t85;

    // 0x180d337d4: mov r9, rsi
    r9 = v4544;

    // 0x180d337d7: shr r9, 0x20
    r9 = t86;

    // 0x180d337db: shr r9, cl
    r9 = t87;

    // 0x180d337de: xor r9, rsi
    r9 = t88;

    // 0x180d337e1: imul r9, rdx
    r9 = t89;

    // 0x180d337e5: xor r9, rax
    r9 = t90;

    // 0x180d33806: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2861;

    // 0x180d3380a: lea rdx, [rdx + r13]
    rdx = v2813;

    // 0x180d3380e: sete bl
    rbx = t91;

    // 0x180d3381e: mov rdi, r13
    rdi = v2813;

    // 0x180d33821: xor rdi, rsi
    rdi = t92;

    // 0x180d33824: imul rdi, rsi
    rdi = t93;

    // 0x180d33828: mov rcx, rdi
    rcx = v4637;

    // 0x180d3382b: shr rcx, 0x3c
    rcx = t94;

    // 0x180d3382f: mov r9, rdi
    r9 = v4637;

    // 0x180d33832: shr r9, 0x20
    r9 = t95;

    // 0x180d33836: shr r9, cl
    r9 = t96;

    // 0x180d3383d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x180d33841: mov r8, qword ptr [rcx]
    r8 = v2710;

    // 0x180d33848: mov r8, qword ptr [rcx + 0x50]
    r8 = v2234;

    // 0x180d33853: mov r8, qword ptr [rcx + 0x78]
    r8 = v2048;

    // 0x180d3385e: mov r8, qword ptr [rcx + 0xa0]
    r8 = v2055;

    // 0x180d3386c: mov r10, qword ptr [rcx + 0x120]
    r10 = v2058;

    // 0x180d33893: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2958;

    // 0x180d3389c: mov rdx, r9
    rdx = v4659;

    // 0x180d3389f: xor rdx, rdi
    rdx = t97;

    // 0x180d338a2: imul rdx, rsi
    rdx = t98;

    // 0x180d338a6: xor rdx, rax
    rdx = t99;

    // 0x180d338b7: sub rdx, r12
    rdx = v4786;

    // 0x180d338ba: mov r9, qword ptr [rbp - 0x20]
    r9 = v4421;

    // 0x180d338be: sub rdx, r9
    rdx = v4815;

    // 0x180d338cb: mov rdi, r10
    rdi = v4722;

    // 0x180d338ce: xor rdi, rsi
    rdi = t100;

    // 0x180d338d1: imul rdi, rsi
    rdi = t101;

    // 0x180d338d5: mov rcx, rdi
    rcx = v4844;

    // 0x180d338d8: shr rcx, 0x3c
    rcx = t102;

    // 0x180d338dc: mov rax, rdi
    rax = v4844;

    // 0x180d338df: shr rax, 0x20
    rax = t103;

    // 0x180d338e3: shr rax, cl
    rax = t104;

    // 0x180d338f0: add r8, rdx
    r8 = t105;

    // 0x180d338f3: xor rax, rdi
    rax = t106;

    // 0x180d338f6: imul rax, rsi
    rax = t107;

    // 0x180d33904: mov rdi, r10
    rdi = v4722;

    // 0x180d33907: xor rdi, rdx
    rdi = t108;

    // 0x180d3390a: imul rdi, rdx
    rdi = t109;

    // 0x180d3390e: mov rcx, rdi
    rcx = v4905;

    // 0x180d33911: shr rcx, 0x3c
    rcx = t110;

    // 0x180d33915: mov rsi, rdi
    rsi = v4905;

    // 0x180d33918: shr rsi, 0x20
    rsi = t111;

    // 0x180d3391c: shr rsi, cl
    rsi = t112;

    // 0x180d3391f: xor rsi, rdi
    rsi = t113;

    // 0x180d33922: imul rsi, rdx
    rsi = t114;

    // 0x180d33926: mov ecx, r14d
    rcx = t115;

    // 0x180d33929: and cl, r11b
    rcx = t116;

    // 0x180d3392c: and cl, bl
    rcx = t117;

    // 0x180d3392e: movzx ecx, cl
    rcx = t118;

    // 0x180d33938: mov rdx, r8
    rdx = v4875;

    // 0x180d33946: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2825;

    // 0x180d3394a: mov r8, qword ptr [rbp - 0x78]
    r8 = v2911;

    // 0x180d33951: add r9, rdx
    r9 = v4986;

    // 0x180d33954: add r9, r12
    r9 = v4319;

    // 0x180d33961: sub r14, r9
    r14 = v5028;

    // 0x180d3396f: xor rax, rsi
    rax = t119;

    // 0x180d3397f: sete r12b
    r12 = t120;

    // 0x180d33991: mov rdx, r10
    rdx = v4722;

    // 0x180d33994: xor rdx, rax
    rdx = t121;

    // 0x180d33997: imul rdx, rax
    rdx = t122;

    // 0x180d3399b: mov rcx, rdx
    rcx = v5089;

    // 0x180d3399e: shr rcx, 0x3c
    rcx = t123;

    // 0x180d339a2: mov r15, rdx
    r15 = v5089;

    // 0x180d339a5: shr r15, 0x20
    r15 = t124;

    // 0x180d339a9: shr r15, cl
    r15 = t125;

    // 0x180d339ac: xor r15, rdx
    r15 = t126;

    // 0x180d339af: imul r15, rax
    r15 = t127;

    // 0x180d339b3: xor r15, rsi
    r15 = t128;

    // 0x180d339c5: sete dil
    rdi = t129;

    // 0x180d339da: mov r15, r10
    r15 = v4722;

    // 0x180d339dd: xor r15, rax
    r15 = t130;

    // 0x180d339e0: imul r15, rax
    r15 = t131;

    // 0x180d339e4: mov rcx, r15
    rcx = v5177;

    // 0x180d339e7: shr rcx, 0x3c
    rcx = t132;

    // 0x180d339eb: mov rdx, r15
    rdx = v5177;

    // 0x180d339ee: shr rdx, 0x20
    rdx = t133;

    // 0x180d339f2: shr rdx, cl
    rdx = t134;

    // 0x180d339ff: mov r11, qword ptr [rbp - 0x40]
    r11 = v3226;

    // 0x180d33a03: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3354;

    // 0x180d33a0b: xor rdx, r15
    rdx = t135;

    // 0x180d33a0e: imul rdx, rax
    rdx = t136;

    // 0x180d33a12: and r12b, dil
    r12 = t137;

    // 0x180d33a18: xor rdx, rsi
    rdx = t138;

    // 0x180d33a2d: sete cl
    rcx = t139;

    // 0x180d33a3a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4696;

    // 0x180d33a41: sub r15, r10
    r15 = t140;

    // 0x180d33a44: mov rax, qword ptr [rbp - 0x80]
    rax = v4408;

    // 0x180d33a48: or rax, qword ptr [rbp - 0x50]
    rax = v3492;

    // 0x180d33a4c: or rax, qword ptr [rbp - 0x28]
    rax = v4966;

    // 0x180d33a50: or rax, qword ptr [rbp - 0x88]
    rax = v4170;

    // 0x180d33a57: mov r12, qword ptr [rbp - 0x10]
    r12 = v5038;

    // 0x180d33a5b: mov rdx, r12
    rdx = v5318;

    // 0x180d33a5e: or rdx, r11
    rdx = v5278;

    // 0x180d33a61: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4078;

    // 0x180d33a65: or rdx, rbx
    rdx = v5329;

    // 0x180d33a68: or rdx, rax
    rdx = v5311;

    // 0x180d33a6f: add r15, r10
    r15 = v4722;

    // 0x180d33a72: mov r8, r10
    r8 = v4722;

    // 0x180d33a7f: xor r8, rdi
    r8 = t141;

    // 0x180d33a82: imul r8, rdi
    r8 = t142;

    // 0x180d33a86: mov rcx, r8
    rcx = v5368;

    // 0x180d33a89: shr rcx, 0x3c
    rcx = t143;

    // 0x180d33a8d: mov r10, r8
    r10 = v5368;

    // 0x180d33a90: shr r10, 0x20
    r10 = t144;

    // 0x180d33a94: shr r10, cl
    r10 = t145;

    // 0x180d33a97: xor r10, r8
    r10 = t146;

    // 0x180d33a9a: imul r10, rdi
    r10 = t147;

    // 0x180d33a9e: xor r10, rsi
    r10 = t148;

    // 0x180d33aa1: mov rcx, r10
    rcx = v5408;

    // 0x180d33aa4: sub rcx, qword ptr [rbp - 0x90]
    rcx = v5415;

    // 0x180d33aab: sub rcx, qword ptr [rbp - 0x20]
    rcx = v5417;

    // 0x180d33aaf: sub rcx, qword ptr [rbp - 0x98]
    rcx = v5425;

    // 0x180d33ab6: sub rcx, r14
    rcx = v5433;

    // 0x180d33ac3: add rsi, rcx
    rsi = t149;

    // 0x180d33ac6: add r9, qword ptr [rbp - 0x30]
    r9 = v4670;

    // 0x180d33aca: add r9, r14
    r9 = v5459;

    // 0x180d33ade: add rcx, rsi
    rcx = v5477;

    // 0x180d33ae1: mov r8, rcx
    r8 = v5489;

    // 0x180d33ae8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2825;

    // 0x180d33af9: or rcx, r11
    rcx = v5525;

    // 0x180d33b0a: imul rsi, rcx
    rsi = v5550;

    // 0x180d33b1b: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v2813;

    // 0x180d33b23: mov r14, qword ptr [rbp - 0x60]
    r14 = v2673;

    // 0x180d33b3f: mov r15, rdi
    r15 = v5510;

    // 0x180d33b42: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3388;

    // 0x180d33b7b: or rax, rbx
    rax = v5329;

    // 0x180d33b82: sub rdi, rax
    rdi = v5652;

    // 0x180d33b85: sub rcx, rax
    rcx = v5628;

    // 0x180d33b88: add rax, r8
    rax = v5644;

    // 0x180d33b8b: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4709;

    // 0x180d33b92: xor r8, r9
    r8 = t150;

    // 0x180d33b95: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3793;

    // 0x180d33b9c: sub rsi, r8
    rsi = t151;

    // 0x180d33ba3: add rsi, r8
    rsi = v5697;

    // 0x180d33bad: sub r9, r8
    r9 = t152;

    // 0x180d33bb4: add r9, r8
    r9 = v5697;

    // 0x180d33bcf: sub rcx, rdx
    rcx = v5679;

    // 0x180d33bd2: add rax, rdx
    rax = v5687;

    // 0x180d33bd9: add rax, rcx
    rax = v5790;

    // 0x180d33be3: mov r11, qword ptr [rbp - 0x108]
    r11 = v2984;

    // 0x180d33bea: mov rcx, r11
    rcx = v5821;

    // 0x180d33bed: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4726;

    // 0x180d33bf4: add rcx, rdx
    rcx = v5825;

    // 0x180d33bf7: mov r12, qword ptr [rbp - 0x100]
    r12 = v3005;

    // 0x180d33bfe: mov rdi, r12
    rdi = v5835;

    // 0x180d33c0d: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3685;

    // 0x180d33c27: or rax, rbx
    rax = v5876;

    // 0x180d33c49: mov rsi, rax
    rsi = v5897;

    // 0x180d33c4c: add r13, rdx
    r13 = v5898;

    // 0x180d33c52: mov rax, r9
    rax = v5860;

    // 0x180d33c5d: add rsi, r11
    rsi = v5902;

    // 0x180d33c60: adc r13, r12
    r13 = v5912;

    // 0x180d33c63: sub rsi, rax
    rsi = v5930;

    // 0x180d33c66: mov r11, rax
    r11 = v5926;

    // 0x180d33c69: sbb r13, r9
    r13 = v5938;

    // 0x180d33c6c: mov al, byte ptr [rbp - 3]
    rax = t82;

    // 0x180d33c6f: and al, byte ptr [rbp - 2]
    rax = t153;

    // 0x180d33c72: and al, byte ptr [rbp - 4]
    rax = t154;

    // 0x180d33c75: movzx eax, al
    rax = t155;

    // 0x180d33c7d: mov r8, qword ptr [rbp - 0x78]
    r8 = v2911;

    // 0x180d33c8c: mov edx, dword ptr [rbp - 0x40]
    rdx = t156;

    // 0x180d33c8f: and dl, byte ptr [rbp - 1]
    rdx = t157;

    // 0x180d33c92: and dl, r8b
    rdx = t158;

    // 0x180d33c98: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5153;

    // 0x180d33ca2: mov r15, qword ptr [rbp - 0x88]
    r15 = v4170;

    // 0x180d33caf: mov rdx, r8
    rdx = v6055;

    // 0x180d33cb2: mov r8, qword ptr [rbp - 0x50]
    r8 = v3492;

    // 0x180d33cbe: sub rcx, r11
    rcx = v5827;

    // 0x180d33cc1: sbb rdi, r9
    rdi = v5839;

    // 0x180d33cc4: sub rcx, rsi
    rcx = v6074;

    // 0x180d33cc7: sbb rdi, r13
    rdi = v6082;

    // 0x180d33cce: mov rax, rcx
    rax = v6090;

    // 0x180d33cd4: add rdx, rdi
    rdx = v6106;

    // 0x180d33cd7: add r11, qword ptr [rbp - 0x128]
    r11 = v3054;

    // 0x180d33ce5: add r11, rsi
    r11 = v6070;

    // 0x180d33ceb: add r11, rax
    r11 = v6112;

    // 0x180d33cff: mov r13, r14
    r13 = v5570;

    // 0x180d33d1a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4739;

    // 0x180d33d21: add rsi, rcx
    rsi = v6207;

    // 0x180d33d24: mov rdx, rsi
    rdx = v6215;

    // 0x180d33d27: mov r12, rsi
    r12 = v6215;

    // 0x180d33d2e: mov rdi, r15
    rdi = v6046;

    // 0x180d33d31: mov rsi, rbx
    rsi = v5876;

    // 0x180d33d34: sub rsi, rdx
    rsi = v6233;

    // 0x180d33d37: add rax, rcx
    rax = v6203;

    // 0x180d33d3d: mov r9, qword ptr [rbp - 0x80]
    r9 = v4408;

    // 0x180d33d45: add rax, rdx
    rax = v6227;

    // 0x180d33d48: sub r12, rax
    r12 = v6225;

    // 0x180d33d4b: mov r14, qword ptr [rbp - 0x28]
    r14 = v4966;

    // 0x180d33d53: mov r11, qword ptr [rbp - 0x30]
    r11 = v4670;

    // 0x180d33d57: add rcx, r11
    rcx = v6287;

    // 0x180d33d5a: sub rcx, rax
    rcx = v6289;

    // 0x180d33d5d: mov rdx, rcx
    rdx = v6297;

    // 0x180d33d60: sub rdx, r12
    rdx = v6305;

    // 0x180d33d70: add rcx, r10
    rcx = t159;

    // 0x180d33d78: sub rcx, r12
    rcx = v6325;

    // 0x180d33d7b: sub rcx, rsi
    rcx = v6337;

    // 0x180d33d88: add rdx, rcx
    rdx = t160;

    // 0x180d33d99: add rax, rcx
    rax = v6365;

    // 0x180d33d9c: add rax, r12
    rax = v6283;

    // 0x180d33d9f: add rax, rsi
    rax = v6333;

    // 0x180d33dac: add rcx, rax
    rcx = v6393;

    // 0x180d33daf: mov r15, qword ptr [rbp - 0x38]
    r15 = v5278;

    // 0x180d33db7: add rcx, rdx
    rcx = v6395;

    // 0x180d33dcb: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3529;

    // 0x180d33dd5: mov rcx, rdx
    rcx = v6432;

    // 0x180d33ddc: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3512;

    // 0x180d33de3: sub rsi, rcx
    rsi = v6446;

    // 0x180d33de6: add rsi, rax
    rsi = v6428;

    // 0x180d33df7: sub rdx, rcx
    rdx = v6432;

    // 0x180d33dfa: add rcx, rax
    rcx = v6466;

    // 0x180d33e01: sub rdx, rsi
    rdx = v6470;

    // 0x180d33e04: add rcx, rsi
    rcx = v6486;

    // 0x180d33e11: add rax, rcx
    rax = v6506;

    // 0x180d33e18: add rax, rdx
    rax = v6508;

    // 0x180d33e2c: mov rax, qword ptr [rbp - 0x120]
    rax = v3548;

    // 0x180d33e3a: add rcx, rax
    rcx = v6541;

    // 0x180d33e3d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4199;

    // 0x180d33e44: sub rdx, rcx
    rdx = t161;

    // 0x180d33e51: add rax, rdx
    rax = t162;

    // 0x180d33e58: mov r10, r11
    r10 = v6287;

    // 0x180d33e62: sub rbx, rax
    rbx = v6591;

    // 0x180d33e72: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4786;

    // 0x180d33e79: sub r11, rcx
    r11 = t163;

    // 0x180d33e80: sub r11, rax
    r11 = v6619;

    // 0x180d33e83: sub r11, rsi
    r11 = v6631;

    // 0x180d33e90: add rcx, r11
    rcx = t164;

    // 0x180d33e93: add rax, rdx
    rax = v6589;

    // 0x180d33e96: add rax, rsi
    rax = v6657;

    // 0x180d33eaa: add rdx, rcx
    rdx = v6675;

    // 0x180d33ead: mov r12, r13
    r12 = v6195;

    // 0x180d33ec2: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4683;

    // 0x180d33ec9: mov rcx, r10
    rcx = v6587;

    // 0x180d33eed: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4078;

    // 0x180d33eff: add rax, rcx
    rax = v6760;

    // 0x180d33f06: sub rcx, rax
    rcx = v6756;

    // 0x180d33f13: add rdx, rcx
    rdx = v6782;

    // 0x180d33f1a: sub rcx, rdx
    rcx = v6774;

    // 0x180d33f27: add rdi, rcx
    rdi = v6804;

    // 0x180d33f3c: sub rcx, rdi
    rcx = v6796;

    // 0x180d33f3f: add r8, rcx
    r8 = v6818;

    // 0x180d33f46: sub rcx, r8
    rcx = v6824;

    // 0x180d33f53: add r9, rcx
    r9 = v6852;

    // 0x180d33f5b: sub rcx, r9
    rcx = v6844;

    // 0x180d33f68: add r10, rcx
    r10 = v6874;

    // 0x180d33f6f: add rsi, r11
    rsi = v6719;

    // 0x180d33f72: add rsi, rax
    rsi = v6888;

    // 0x180d33f75: add rsi, rdx
    rsi = v6896;

    // 0x180d33f78: add rsi, rdi
    rsi = v6904;

    // 0x180d33f7b: add rsi, r8
    rsi = v6912;

    // 0x180d33f7e: add rsi, r9
    rsi = v6920;

    // 0x180d33f81: add rsi, r10
    rsi = v6928;

    // 0x180d33f9c: pop rbp
    rbp = v2057;

    // 0x1803c2017: mov rsp, r12
    rsp = v6695;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5566;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5349;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5718;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5749;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5802;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d77f: mov rsi, rcx
    rsi = v7002;

    // 0x18006d796: mov r8, rdx
    r8 = v7004;

    // 0x18006d799: imul r8, rax
    r8 = t165;

    // 0x18006d79d: mov r15, r8
    r15 = v7166;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t166;

    // 0x18006d7a4: mov rcx, r8
    rcx = v7166;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t167;

    // 0x18006d7ab: shr r15, cl
    r15 = t168;

    // 0x18006d7ae: xor r15, r8
    r15 = t169;

    // 0x18006d7b1: imul r15, rax
    r15 = t170;

    // 0x18006d7b5: xor r15, rdx
    r15 = t171;

    // 0x18006d7d3: imul rax, r15
    rax = t172;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t173;

    // 0x18006d7e4: xor rdi, rax
    rdi = t174;

    // 0x18006d7f1: imul rax, r15
    rax = t175;

    // 0x18006d7ff: xor rbx, rax
    rbx = t176;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t177;

    // 0x18006d855: sub rax, r15
    rax = t178;

    // 0x18006d858: mov rcx, rdi
    rcx = v7245;

    // 0x18006d85b: mov rdx, rbx
    rdx = v7260;

    // 0x18006d862: pop rbx
    rbx = v7022;

    // 0x18006d863: pop rdi
    rdi = v6988;

    // 0x18006d864: pop rsi
    rsi = v7030;

    // 0x18006d865: pop r12
    r12 = v7024;

    // 0x18006d867: pop r13
    r13 = v7034;

    // 0x18006d869: pop r14
    r14 = v7014;

    // 0x18006d86b: pop r15
    r15 = v7010;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t186;
    *(uint8_t*)0x7fff001fee7e = t187;
    *(uint8_t*)0x7fff001fee7d = t188;
    *(uint8_t*)0x7fff001fee7c = t189;
    *(uint8_t*)0x7fff001fee7b = t190;
    *(uint8_t*)0x7fff001fee7a = t191;
    *(uint8_t*)0x7fff001fee79 = t192;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t193;
    *(uint8_t*)0x7fff001fee26 = t194;
    *(uint8_t*)0x7fff001fee25 = t195;
    *(uint8_t*)0x7fff001fee24 = t196;
    *(uint8_t*)0x7fff001fee23 = t197;
    *(uint8_t*)0x7fff001fee22 = t198;
    *(uint8_t*)0x7fff001fee21 = t199;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t200;
    *(uint8_t*)0x7fff001feebe = t201;
    *(uint8_t*)0x7fff001feebd = t202;
    *(uint8_t*)0x7fff001feebc = t203;
    *(uint8_t*)0x7fff001feebb = t204;
    *(uint8_t*)0x7fff001feeba = t205;
    *(uint8_t*)0x7fff001feeb9 = t206;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t207;
    *(uint8_t*)0x7fff001feec6 = t208;
    *(uint8_t*)0x7fff001feec5 = t209;
    *(uint8_t*)0x7fff001feec4 = t210;
    *(uint8_t*)0x7fff001feec3 = t211;
    *(uint8_t*)0x7fff001feec2 = t212;
    *(uint8_t*)0x7fff001feec1 = t213;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t214;
    *(uint8_t*)0x7fff001feee6 = t215;
    *(uint8_t*)0x7fff001feee5 = t216;
    *(uint8_t*)0x7fff001feee4 = t217;
    *(uint8_t*)0x7fff001feee3 = t218;
    *(uint8_t*)0x7fff001feee2 = t219;
    *(uint8_t*)0x7fff001feee1 = t220;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t221;
    *(uint8_t*)0x7fff001feefe = t222;
    *(uint8_t*)0x7fff001feefd = t223;
    *(uint8_t*)0x7fff001feefc = t224;
    *(uint8_t*)0x7fff001feefb = t225;
    *(uint8_t*)0x7fff001feefa = t226;
    *(uint8_t*)0x7fff001feef9 = t227;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t228;
    *(uint8_t*)0x7fff001fef0e = t229;
    *(uint8_t*)0x7fff001fef0d = t230;
    *(uint8_t*)0x7fff001fef0c = t231;
    *(uint8_t*)0x7fff001fef0b = t232;
    *(uint8_t*)0x7fff001fef0a = t233;
    *(uint8_t*)0x7fff001fef09 = t234;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t235;
    *(uint8_t*)0x7fff001fef36 = t236;
    *(uint8_t*)0x7fff001fef35 = t237;
    *(uint8_t*)0x7fff001fef34 = t238;
    *(uint8_t*)0x7fff001fef33 = t239;
    *(uint8_t*)0x7fff001fef32 = t240;
    *(uint8_t*)0x7fff001fef31 = t241;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t242;
    *(uint8_t*)0x7fff001fef66 = t243;
    *(uint8_t*)0x7fff001fef65 = t244;
    *(uint8_t*)0x7fff001fef64 = t245;
    *(uint8_t*)0x7fff001fef63 = t246;
    *(uint8_t*)0x7fff001fef62 = t247;
    *(uint8_t*)0x7fff001fef61 = t248;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t249;
    *(uint8_t*)0x7fff001fef7e = t250;
    *(uint8_t*)0x7fff001fef7d = t251;
    *(uint8_t*)0x7fff001fef7c = t252;
    *(uint8_t*)0x7fff001fef7b = t253;
    *(uint8_t*)0x7fff001fef7a = t254;
    *(uint8_t*)0x7fff001fef79 = t255;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t256;
    *(uint8_t*)0x7fff001fefbe = t257;
    *(uint8_t*)0x7fff001fefbd = t258;
    *(uint8_t*)0x7fff001fefbc = t259;
    *(uint8_t*)0x7fff001fefbb = t260;
    *(uint8_t*)0x7fff001fefba = t261;
    *(uint8_t*)0x7fff001fefb9 = t262;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a985b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f1e833: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f1e83e: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xe0b8130c56c810f1b30660395475e583;

    // 0x180f1e854: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180d331ef: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d3321e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe93093210fd6470c;

    // 0x180d3322d: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2846;

    // 0x180d3323e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2861;

    // 0x180d3324c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc57632efc25394fb;

    // 0x180d3324f: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x180d3325f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc57632efc25394fc;

    // 0x180d33292: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2958;

    // 0x180d332b0: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2984;

    // 0x180d332c4: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3005;

    // 0x180d332f6: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3054;

    // 0x180d33306: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3075;

    // 0x180d33310: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3094;

    // 0x180d33361: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2911;

    // 0x180d3336c: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t263;
    *(uint8_t*)0x7fff001fedf6 = t264;
    *(uint8_t*)0x7fff001fedf5 = t265;
    *(uint8_t*)0x7fff001fedf4 = t266;
    *(uint8_t*)0x7fff001fedf3 = t267;
    *(uint8_t*)0x7fff001fedf2 = t268;
    *(uint8_t*)0x7fff001fedf1 = t269;
    *(uint64_t*)0x7fff001fedf0 = v3226;

    // 0x180d3338d: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x29;
    *(uint8_t*)0x7fff001fedee = 0x31;
    *(uint8_t*)0x7fff001feded = 0x36;
    *(uint8_t*)0x7fff001fedec = 0x55;
    *(uint8_t*)0x7fff001fedeb = 0xb6;
    *(uint8_t*)0x7fff001fedea = 0xab;
    *(uint8_t*)0x7fff001fede9 = 0xde;
    *(uint64_t*)0x7fff001fede8 = v2825;

    // 0x180d333e8: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3354;

    // 0x180d33457: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3492;

    // 0x180d33469: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3512;

    // 0x180d3347b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xe0;
    *(uint8_t*)0x7fff001fed26 = 0xb8;
    *(uint8_t*)0x7fff001fed25 = 0x13;
    *(uint8_t*)0x7fff001fed24 = 0xc;
    *(uint8_t*)0x7fff001fed23 = 0x56;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0x10;
    *(uint64_t*)0x7fff001fed20 = v3529;

    // 0x180d33485: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x2f;
    *(uint8_t*)0x7fff001fed16 = 0xd8;
    *(uint8_t*)0x7fff001fed15 = 0x5d;
    *(uint8_t*)0x7fff001fed14 = 0x50;
    *(uint8_t*)0x7fff001fed13 = 0x49;
    *(uint8_t*)0x7fff001fed12 = 0x79;
    *(uint8_t*)0x7fff001fed11 = 0x20;
    *(uint64_t*)0x7fff001fed10 = v3548;

    // 0x180d334a6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc8ae124637d8b7f4;

    // 0x180d334ad: mov byte ptr [rbp - 5], r15b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180d334bb: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3388;

    // 0x180d334f3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x88c5fcb8604cb198;

    // 0x180d334fd: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3685;

    // 0x180d33542: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe9e9227d6c043d5;

    // 0x180d3354b: mov dword ptr [rbp - 0x54], esi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x180d335fa: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t270;
    *(uint8_t*)0x7fff001fed6e = t271;
    *(uint8_t*)0x7fff001fed6d = t272;
    *(uint8_t*)0x7fff001fed6c = t273;
    *(uint8_t*)0x7fff001fed6b = t274;
    *(uint8_t*)0x7fff001fed6a = t275;
    *(uint8_t*)0x7fff001fed69 = t276;
    *(uint64_t*)0x7fff001fed68 = v3793;

    // 0x180d3360f: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x180d33649: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4078;

    // 0x180d33693: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4170;

    // 0x180d336a4: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t277;
    *(uint8_t*)0x7fff001fed46 = t278;
    *(uint8_t*)0x7fff001fed45 = t279;
    *(uint8_t*)0x7fff001fed44 = t280;
    *(uint8_t*)0x7fff001fed43 = t281;
    *(uint8_t*)0x7fff001fed42 = t282;
    *(uint8_t*)0x7fff001fed41 = t283;
    *(uint64_t*)0x7fff001fed40 = v4199;

    // 0x180d336d5: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe40f7a07f3c40442;

    // 0x180d336dd: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x180d33751: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4408;

    // 0x180d33759: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4421;

    // 0x180d3376a: cmp r9, rcx
    *(bytes<0>*)<sym> = t284;

    // 0x180d33771: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = t285;
    *(uint8_t*)0x7fff001fee2c = t285;

    // 0x180d337ae: cmp r9, rcx
    *(bytes<0>*)<sym> = t286;

    // 0x180d337b5: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t287;
    *(uint8_t*)0x7fff001fee2d = t287;

    // 0x180d337f2: cmp r9, rcx
    *(bytes<0>*)<sym> = t288;

    // 0x180d337ff: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t289;
    *(uint8_t*)0x7fff001fed8e = t290;
    *(uint8_t*)0x7fff001fed8d = t291;
    *(uint8_t*)0x7fff001fed8c = t292;
    *(uint8_t*)0x7fff001fed8b = t293;
    *(uint8_t*)0x7fff001fed8a = t294;
    *(uint8_t*)0x7fff001fed89 = t295;
    *(uint64_t*)0x7fff001fed88 = v2813;

    // 0x180d33811: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t296;
    *(uint8_t*)0x7fff001fee2e = t296;

    // 0x180d33844: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x91;
    *(uint8_t*)0x7fff001fee06 = 0x79;
    *(uint8_t*)0x7fff001fee05 = 0xdc;
    *(uint8_t*)0x7fff001fee04 = 0x6b;
    *(uint8_t*)0x7fff001fee03 = 0xa5;
    *(uint8_t*)0x7fff001fee02 = 0xc1;
    *(uint8_t*)0x7fff001fee01 = 0x21;
    *(uint64_t*)0x7fff001fee00 = v4670;

    // 0x180d3384c: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v4683;

    // 0x180d33857: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t297;
    *(uint8_t*)0x7fff001fed96 = t298;
    *(uint8_t*)0x7fff001fed95 = t299;
    *(uint8_t*)0x7fff001fed94 = t300;
    *(uint8_t*)0x7fff001fed93 = t301;
    *(uint8_t*)0x7fff001fed92 = t302;
    *(uint8_t*)0x7fff001fed91 = t303;
    *(uint64_t*)0x7fff001fed90 = v4696;

    // 0x180d33865: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t304;
    *(uint8_t*)0x7fff001fed7e = t305;
    *(uint8_t*)0x7fff001fed7d = t306;
    *(uint8_t*)0x7fff001fed7c = t307;
    *(uint8_t*)0x7fff001fed7b = t308;
    *(uint8_t*)0x7fff001fed7a = t309;
    *(uint8_t*)0x7fff001fed79 = t310;
    *(uint64_t*)0x7fff001fed78 = v4709;

    // 0x180d33881: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4726;

    // 0x180d3388f: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0xb3;
    *(uint8_t*)0x7fff001fedce = 0x6;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x39;
    *(uint8_t*)0x7fff001fedcb = 0x54;
    *(uint8_t*)0x7fff001fedca = 0x75;
    *(uint8_t*)0x7fff001fedc9 = 0xe5;
    *(uint64_t*)0x7fff001fedc8 = v4739;

    // 0x180d33897: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x180d338a9: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t311;
    *(uint8_t*)0x7fff001fed66 = t312;
    *(uint8_t*)0x7fff001fed65 = t313;
    *(uint8_t*)0x7fff001fed64 = t314;
    *(uint8_t*)0x7fff001fed63 = t315;
    *(uint8_t*)0x7fff001fed62 = t316;
    *(uint8_t*)0x7fff001fed61 = t317;
    *(uint64_t*)0x7fff001fed60 = v4786;

    // 0x180d338b0: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4319;

    // 0x180d33926: mov ecx, r14d
    *(bytes<0>*)<sym> = t318;

    // 0x180d3392e: movzx ecx, cl
    *(bytes<0>*)<sym> = t319;
    *(bytes<0>*)<sym> = t320;

    // 0x180d33934: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4966;

    // 0x180d3393f: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4986;

    // 0x180d33967: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5038;

    // 0x180d3397c: cmp rax, rcx
    *(bytes<0>*)<sym> = t321;

    // 0x180d33983: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t322;
    *(uint8_t*)0x7fff001fee2f = t322;

    // 0x180d339c2: cmp r15, rax
    *(bytes<0>*)<sym> = t323;

    // 0x180d339c9: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5153;

    // 0x180d33a07: mov qword ptr [rcx + r11], rbx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v5210;

    // 0x180d33a25: cmp rdx, rcx
    *(bytes<0>*)<sym> = t324;

    // 0x180d33a30: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t325;

    // 0x180d33ae4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x1e;
    *(uint8_t*)0x7fff001fee16 = 0x96;
    *(uint8_t*)0x7fff001fee15 = 0xa6;
    *(uint8_t*)0x7fff001fee14 = 0x58;
    *(uint8_t*)0x7fff001fee13 = 0x22;
    *(uint8_t*)0x7fff001fee12 = 0x2e;
    *(uint8_t*)0x7fff001fee11 = 0xfe;
    *(uint64_t*)0x7fff001fee10 = v5489;

    // 0x180d33afc: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5278;

    // 0x180d33b27: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = 0x1e;
    *(uint8_t*)0x7fff001fee46 = 0x96;
    *(uint8_t*)0x7fff001fee45 = 0xa6;
    *(uint8_t*)0x7fff001fee44 = 0x58;
    *(uint8_t*)0x7fff001fee43 = 0x22;
    *(uint8_t*)0x7fff001fee42 = 0x2e;
    *(uint8_t*)0x7fff001fee41 = 0xfe;
    *(uint64_t*)0x7fff001fee40 = v5497;

    // 0x180d33b2a: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
    *(uint64_t*)0x7fff001fee48 = v5566;

    // 0x180d33b2e: mov qword ptr [r14 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t333;
    *(uint8_t*)0x7fff001feebe = t334;
    *(uint8_t*)0x7fff001feebd = t335;
    *(uint8_t*)0x7fff001feebc = t336;
    *(uint8_t*)0x7fff001feebb = t337;
    *(uint8_t*)0x7fff001feeba = t338;
    *(uint8_t*)0x7fff001feeb9 = t339;
    *(uint64_t*)0x7fff001feeb8 = v5349;

    // 0x180d33ba6: mov qword ptr [r14 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t340;
    *(uint8_t*)0x7fff001feec6 = t341;
    *(uint8_t*)0x7fff001feec5 = t342;
    *(uint8_t*)0x7fff001feec4 = t343;
    *(uint8_t*)0x7fff001feec3 = t344;
    *(uint8_t*)0x7fff001feec2 = t345;
    *(uint8_t*)0x7fff001feec1 = t346;
    *(uint64_t*)0x7fff001feec0 = v5718;

    // 0x180d33bb7: mov qword ptr [r14 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t347;
    *(uint8_t*)0x7fff001feee6 = t348;
    *(uint8_t*)0x7fff001feee5 = t349;
    *(uint8_t*)0x7fff001feee4 = t350;
    *(uint8_t*)0x7fff001feee3 = t351;
    *(uint8_t*)0x7fff001feee2 = t352;
    *(uint8_t*)0x7fff001feee1 = t353;
    *(uint64_t*)0x7fff001feee0 = v5749;

    // 0x180d33bdc: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0xbb;
    *(uint8_t*)0x7fff001fefb6 = 0xc2;
    *(uint8_t*)0x7fff001fefb5 = 0x24;
    *(uint8_t*)0x7fff001fefb4 = 0x36;
    *(uint8_t*)0x7fff001fefb3 = 0x56;
    *(uint8_t*)0x7fff001fefb2 = 0x74;
    *(uint8_t*)0x7fff001fefb1 = 0xc;
    *(uint64_t*)0x7fff001fefb0 = v5802;

    // 0x180d33c75: movzx eax, al
    *(bytes<0>*)<sym> = t354;
    *(bytes<0>*)<sym> = t355;

    // 0x180d33c8c: mov edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t325;

    // 0x180d33cf1: mov qword ptr [r14 + 0x180], r11
    *(uint64_t*)0x7fff001fefc0 = v6157;

    // 0x180d33cf8: mov qword ptr [r14 + 0x188], r9
    *(uint64_t*)0x7fff001fefc8 = v6165;

    // 0x180d33dba: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6409;

    // 0x180d33e1b: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6520;

    // 0x180d33eb0: mov qword ptr [r13 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v6687;

    // 0x180d33edc: mov qword ptr [r13 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v6733;

    // 0x1803c201a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x1803c201f;

    // 0x1803c2027: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x1803c202c;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t356;
    *(uint8_t*)0x7fff001feff6 = t357;
    *(uint8_t*)0x7fff001feff5 = t358;
    *(uint8_t*)0x7fff001feff4 = t359;
    *(uint8_t*)0x7fff001feff3 = t360;
    *(uint8_t*)0x7fff001feff2 = t361;
    *(uint8_t*)0x7fff001feff1 = t362;
    *(uint64_t*)0x7fff001feff0 = v7010;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t363;
    *(uint8_t*)0x7fff001fefee = t364;
    *(uint8_t*)0x7fff001fefed = t365;
    *(uint8_t*)0x7fff001fefec = t366;
    *(uint8_t*)0x7fff001fefeb = t367;
    *(uint8_t*)0x7fff001fefea = t368;
    *(uint8_t*)0x7fff001fefe9 = t369;
    *(uint64_t*)0x7fff001fefe8 = v7014;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t370;
    *(uint8_t*)0x7fff001fefe6 = t371;
    *(uint8_t*)0x7fff001fefe5 = t372;
    *(uint8_t*)0x7fff001fefe4 = t373;
    *(uint8_t*)0x7fff001fefe3 = t374;
    *(uint8_t*)0x7fff001fefe2 = t375;
    *(uint8_t*)0x7fff001fefe1 = t376;
    *(uint64_t*)0x7fff001fefe0 = v7034;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7024;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t377;
    *(uint8_t*)0x7fff001fefd6 = t378;
    *(uint8_t*)0x7fff001fefd5 = t379;
    *(uint8_t*)0x7fff001fefd4 = t380;
    *(uint8_t*)0x7fff001fefd3 = t381;
    *(uint8_t*)0x7fff001fefd2 = t382;
    *(uint8_t*)0x7fff001fefd1 = t383;
    *(uint64_t*)0x7fff001fefd0 = v7030;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = t384;
    *(uint8_t*)0x7fff001fefce = t385;
    *(uint8_t*)0x7fff001fefcd = t386;
    *(uint8_t*)0x7fff001fefcc = t387;
    *(uint8_t*)0x7fff001fefcb = t388;
    *(uint8_t*)0x7fff001fefca = t389;
    *(uint8_t*)0x7fff001fefc9 = t390;
    *(uint64_t*)0x7fff001fefc8 = v6988;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t391;
    *(uint8_t*)0x7fff001fefc6 = t392;
    *(uint8_t*)0x7fff001fefc5 = t393;
    *(uint8_t*)0x7fff001fefc4 = t394;
    *(uint8_t*)0x7fff001fefc3 = t395;
    *(uint8_t*)0x7fff001fefc2 = t396;
    *(uint8_t*)0x7fff001fefc1 = t397;
    *(uint64_t*)0x7fff001fefc0 = v7022;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x37cd79789aa9db5a: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t398;
    *(uint8_t*)0x37cd79789aa9db5a = t398;

    // 0x37cd79789aa9db5c: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t399;
    *(uint8_t*)0x37cd79789aa9db5a = t399;

    // 0x37cd79789aa9db5e: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t400;
    *(uint8_t*)0x37cd79789aa9db5a = t400;

    // 0x37cd79789aa9db60: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t401;
    *(uint8_t*)0x37cd79789aa9db5a = t401;

    // 0x37cd79789aa9db62: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t402;
    *(uint8_t*)0x37cd79789aa9db5a = t402;

    // 0x37cd79789aa9db64: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t403;
    *(uint8_t*)0x37cd79789aa9db5a = t403;

    // 0x37cd79789aa9db66: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t404;
    *(uint8_t*)0x37cd79789aa9db5a = t404;

    // 0x37cd79789aa9db68: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t405;
    *(uint8_t*)0x37cd79789aa9db5a = t405;

    // 0x37cd79789aa9db6a: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t406;
    *(uint8_t*)0x37cd79789aa9db5a = t406;

    // 0x37cd79789aa9db6c: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t407;
    *(uint8_t*)0x37cd79789aa9db5a = t407;

    // 0x37cd79789aa9db6e: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t408;
    *(uint8_t*)0x37cd79789aa9db5a = t408;

    // 0x37cd79789aa9db70: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t409;
    *(uint8_t*)0x37cd79789aa9db5a = t409;

    // 0x37cd79789aa9db72: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t410;
    *(uint8_t*)0x37cd79789aa9db5a = t410;

    // 0x37cd79789aa9db74: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t411;
    *(uint8_t*)0x37cd79789aa9db5a = t411;

    // 0x37cd79789aa9db76: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t412;
    *(uint8_t*)0x37cd79789aa9db5a = t412;

    // 0x37cd79789aa9db78: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t413;
    *(uint8_t*)0x37cd79789aa9db5a = t413;

    // 0x37cd79789aa9db7a: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t414;
    *(uint8_t*)0x37cd79789aa9db5a = t414;

    // 0x37cd79789aa9db7c: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t415;
    *(uint8_t*)0x37cd79789aa9db5a = t415;

    // 0x37cd79789aa9db7e: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t416;
    *(uint8_t*)0x37cd79789aa9db5a = t416;

    // 0x37cd79789aa9db80: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t417;
    *(uint8_t*)0x37cd79789aa9db5a = t417;

    // 0x37cd79789aa9db82: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t418;
    *(uint8_t*)0x37cd79789aa9db5a = t418;

    // 0x37cd79789aa9db84: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t419;
    *(uint8_t*)0x37cd79789aa9db5a = t419;

    // 0x37cd79789aa9db86: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t420;
    *(uint8_t*)0x37cd79789aa9db5a = t420;

    // 0x37cd79789aa9db88: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t421;
    *(uint8_t*)0x37cd79789aa9db5a = t421;

    // 0x37cd79789aa9db8a: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t422;
    *(uint8_t*)0x37cd79789aa9db5a = t422;

    // 0x37cd79789aa9db8c: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t423;
    *(uint8_t*)0x37cd79789aa9db5a = t423;

    // 0x37cd79789aa9db8e: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t424;
    *(uint8_t*)0x37cd79789aa9db5a = t424;

    // 0x37cd79789aa9db90: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t425;
    *(uint8_t*)0x37cd79789aa9db5a = t425;

    // 0x37cd79789aa9db92: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t426;
    *(uint8_t*)0x37cd79789aa9db5a = t426;

    // 0x37cd79789aa9db94: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t427;
    *(uint8_t*)0x37cd79789aa9db5a = t427;

    // 0x37cd79789aa9db96: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t428;
    *(uint8_t*)0x37cd79789aa9db5a = t428;

    // 0x37cd79789aa9db98: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t429;
    *(uint8_t*)0x37cd79789aa9db5a = t429;

    // 0x37cd79789aa9db9a: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t430;
    *(uint8_t*)0x37cd79789aa9db5a = t430;

    // 0x37cd79789aa9db9c: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t431;
    *(uint8_t*)0x37cd79789aa9db5a = t431;

    // 0x37cd79789aa9db9e: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t432;
    *(uint8_t*)0x37cd79789aa9db5a = t432;

    // 0x37cd79789aa9dba0: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t433;
    *(uint8_t*)0x37cd79789aa9db5a = t433;

    // 0x37cd79789aa9dba2: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t434;
    *(uint8_t*)0x37cd79789aa9db5a = t434;

    // 0x37cd79789aa9dba4: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t435;
    *(uint8_t*)0x37cd79789aa9db5a = t435;

    // 0x37cd79789aa9dba6: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t436;
    *(uint8_t*)0x37cd79789aa9db5a = t436;

    // 0x37cd79789aa9dba8: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t437;
    *(uint8_t*)0x37cd79789aa9db5a = t437;

    // 0x37cd79789aa9dbaa: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t438;
    *(uint8_t*)0x37cd79789aa9db5a = t438;

    // 0x37cd79789aa9dbac: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t439;
    *(uint8_t*)0x37cd79789aa9db5a = t439;

    // 0x37cd79789aa9dbae: add byte ptr [rax], al
    *(uint8_t*)0x37cd79789aa9db5a = t440;
    *(uint8_t*)0x37cd79789aa9db5a = t440;
```
