# Devirtualized pseudocode — chain driver_14044af12

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044af12` |
| seed | `0xf129e2fd051b5dd2` |
| insns_emulated | `1020` |
| expected_insns | `876` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 893 |
| raw mem_writes | 1435 |
| stmts after lifting | 2328 |
| constant-only writes before fold | 1340 |
| constant-only writes after fold  | 1340 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 716 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2928 ^ v2926)
    t2 = (v2932 * v2926)
    t3 = (v2943 >> 0x3c)
    t4 = (v2952 >> 0x20)
    t5 = (v2954 >> (zext<64>(extract<7:0>(v2945)) & 0x3f))
    t6 = (v2961 ^ v2939)
    t7 = (v2977 ^ v2975)
    t8 = (v2979 * v2975)
    t9 = (v2990 >> 0x3c)
   t10 = (v2999 >> 0x20)
   t11 = (v3001 >> (zext<64>(extract<7:0>(v2992)) & 0x3f))
   t12 = (v2968 * v2926)
   t13 = (v3008 ^ v2986)
   t14 = (v3019 * v2975)
   t15 = (v3026 ^ v3015)
   t16 = (v3039 ^ v3037)
   t17 = (v3052 * v3037)
   t18 = (v3063 >> 0x3c)
   t19 = (v3072 >> 0x20)
   t20 = (v3074 >> (zext<64>(extract<7:0>(v3065)) & 0x3f))
   t21 = (v3088 ^ v3030)
   t22 = (v3081 ^ v3059)
   t23 = (v3097 * v3037)
   t24 = (v3104 ^ v3015)
   t25 = (v3126 ^ v3108)
   t26 = (v3128 | v3090)
   t27 = (v3144 ^ v3142)
   t28 = (v3146 * v3142)
   t29 = (v3157 >> 0x3c)
   t30 = (v3166 >> 0x20)
   t31 = (v3168 >> (zext<64>(extract<7:0>(v3159)) & 0x3f))
   t32 = (v3175 ^ v3153)
   t33 = (v3182 * v3142)
   t34 = (v3189 ^ v3015)
   t35 = (v3200 ^ v3193)
   t36 = (v3202 | v3135)
   t37 = concat(0x0, ((v3214 == 1) ? 0x1 : 0x0))
   t38 = (v3324 + v3471)
   t39 = zext<?>(v4013)
   t40 = zext<?>(v4016)
   t41 = (v4024 >> 0x1d)
   t42 = concat(0x0, ((v4042 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4050)
   t44 = (v4059 << 0x1d)
   t45 = (v4061 | v4017)
   t46 = (v4011 >> 0x3a)
   t47 = concat(extract<63:8>(v4017), ((v4087 == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, (((v4042 == 1) ? 0x1 : 0x0) & ((v4087 == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, ((((v4042 == 1) ? 0x1 : 0x0) & ((v4087 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075)))
   t50 = (v4106 & v4068)
   t51 = (v4123 + v4108)
   t52 = zext<?>(v4140)
   t53 = (v4141 << 0x3a)
   t54 = (v4131 + v4143)
   t55 = (v4150 - v4005)
   t56 = (v4166 + v4158)
   t57 = (v4387 ^ v4383)
   t58 = (v4389 * v4383)
   t59 = (v4400 >> 0x3c)
   t60 = (v4409 >> 0x20)
   t61 = (v4411 >> (zext<64>(extract<7:0>(v4402)) & 0x3f))
   t62 = (v4427 ^ v4425)
   t63 = (v4431 * v4425)
   t64 = (v4442 >> 0x3c)
   t65 = (v4451 >> 0x20)
   t66 = (v4453 >> (zext<64>(extract<7:0>(v4444)) & 0x3f))
   t67 = (v4418 ^ v4396)
   t68 = (v4467 * v4383)
   t69 = (v4460 ^ v4438)
   t70 = (v4478 * v4425)
   t71 = (v4491 ^ v4489)
   t72 = (v4493 * v4489)
   t73 = (v4504 >> 0x3c)
   t74 = (v4513 >> 0x20)
   t75 = (v4515 >> (zext<64>(extract<7:0>(v4506)) & 0x3f))
   t76 = (v4522 ^ v4500)
   t77 = (v4529 * v4489)
   t78 = (v4536 ^ v4485)
   t79 = (v4549 ^ v4547)
   t80 = (v4551 * v4547)
   t81 = (v4562 >> 0x3c)
   t82 = (v4571 >> 0x20)
   t83 = (v4573 >> (zext<64>(extract<7:0>(v4564)) & 0x3f))
   t84 = (v4587 ^ v4540)
   t85 = (v4580 ^ v4558)
   t86 = (v4596 * v4547)
   t87 = (v4603 ^ v4485)
   t88 = (v4614 ^ v4607)
   t89 = (v4474 ^ v4485)
   t90 = (v4641 + v4623)
   t91 = (v4616 | v4589)
   t92 = concat(0x0, ((v4663 == 1) ? 0x1 : 0x0))
   t93 = (v4669 ^ v4667)
   t94 = (v4671 * v4667)
   t95 = (v4682 >> 0x3c)
   t96 = (v4691 >> 0x20)
   t97 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t98 = (v4700 ^ v4678)
   t99 = (v4707 * v4667)
  t100 = (v4714 ^ v4485)
  t101 = concat(0x0, ((v4733 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v4739)
  t103 = (v4764 ^ v4760)
  t104 = (v4766 * v4760)
  t105 = (v4777 >> 0x3c)
  t106 = (v4786 >> 0x20)
  t107 = (v4788 >> (zext<64>(extract<7:0>(v4779)) & 0x3f))
  t108 = (v4804 ^ v4802)
  t109 = (v4808 * v4802)
  t110 = (v4819 >> 0x3c)
  t111 = (v4828 >> 0x20)
  t112 = (v4830 >> (zext<64>(extract<7:0>(v4821)) & 0x3f))
  t113 = (v4795 ^ v4773)
  t114 = (v4844 * v4760)
  t115 = (v4837 ^ v4815)
  t116 = (v4855 * v4802)
  t117 = (v4862 ^ v4851)
  t118 = (v4873 ^ v4866)
  t119 = (v4884 ^ v4882)
  t120 = (v4886 * v4882)
  t121 = (v4897 >> 0x3c)
  t122 = (v4906 >> 0x20)
  t123 = (v4908 >> (zext<64>(extract<7:0>(v4899)) & 0x3f))
  t124 = (v4915 ^ v4893)
  t125 = (v4922 * v4882)
  t126 = (v4929 ^ v4851)
  t127 = (v4940 ^ v4933)
  t128 = (v4951 ^ v4949)
  t129 = (v4953 * v4949)
  t130 = (v4964 >> 0x3c)
  t131 = (v4973 >> 0x20)
  t132 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
  t133 = (v4942 | v4875)
  t134 = (v4982 ^ v4960)
  t135 = (v4996 * v4949)
  t136 = (v5003 ^ v4851)
  t137 = (v5014 ^ v5007)
  t138 = (v4643 * v4747)
  t139 = (v5038 - v5023)
  t140 = (v5016 | v4989)
  t141 = concat(0x0, ((v5070 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v5080)
  t143 = (v5103 ^ v5101)
  t144 = (v5107 * v5101)
  t145 = (v5118 >> 0x3c)
  t146 = (v5127 >> 0x20)
  t147 = (v5129 >> (zext<64>(extract<7:0>(v5120)) & 0x3f))
  t148 = (v5136 ^ v5114)
  t149 = (v5143 * v5101)
  t150 = (v5150 ^ v4851)
  t151 = (v5061 + v5023)
  t152 = (v5154 - v5161)
  t153 = (v5177 + v5169)
  t154 = (v5179 * v5088)
  t155 = (v5187 + v5161)
  t156 = (v5404 - v5191)
  t157 = (v5610 - v5191)
  t158 = (v5612 - v5427)
  t159 = (v5628 + v5620)
  t160 = (v5642 + v5191)
  t161 = (v5652 - v5644)
  t162 = (v5664 ^ v5662)
  t163 = (v5666 * v5662)
  t164 = (v5677 >> 0x3c)
  t165 = (v5686 >> 0x20)
  t166 = (v5688 >> (zext<64>(extract<7:0>(v5679)) & 0x3f))
  t167 = (v5695 ^ v5673)
  t168 = (v5702 * v5662)
  t169 = (v5709 ^ v3015)
  t170 = (v5713 - v5191)
  t171 = (v5746 - v5427)
  t172 = (v5778 + v5770)
  t173 = (v5191 + v3218)
  t174 = (v5788 + v5427)
  t175 = zext<?>(v5834)
  t176 = zext<?>(v5837)
  t177 = zext<?>(v5845)
  t178 = zext<?>(v5854)
  t179 = zext<?>(v5859)
  t180 = zext<?>(v5867)
  t181 = zext<?>(v5876)
  t182 = zext<?>(v5879)
  t183 = zext<?>(v5888)
  t184 = (v5896 >> 0x18)
  t185 = (v5905 >> 0x17)
  t186 = zext<?>(v5916)
  t187 = concat(0x0, ((v5933 == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, (((~(v5950) & ~(v5954)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v5958)
  t190 = zext<?>(v5969)
  t191 = zext<?>(v5974)
  t192 = zext<?>(v5982)
  t193 = zext<?>(v5991)
  t194 = zext<?>(v6002)
  t195 = (v5992 << 0x18)
  t196 = (v6010 | v5889)
  t197 = (v6026 >> 0x30)
  t198 = (v6024 >> 0x2f)
  t199 = zext<?>(v6042)
  t200 = concat(0x0, ((v6062 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6066)
  t202 = concat(0x0, ((v6083 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6091)
  t204 = zext<?>(v6106)
  t205 = concat(0x0, ((v6113 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v6117)
  t207 = concat(0x0, (((~(v6134) & ~(v6138)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v6159)
  t209 = zext<?>(v6167)
  t210 = zext<?>(v6175)
  t211 = zext<?>(v6184)
  t212 = (v6193 & v6017)
  t213 = zext<?>(v6202)
  t214 = (v6203 << 0x30)
  t215 = (v6195 | v6211)
  t216 = (v6225 | v5048)
  t217 = (v6234 | v6236)
  t218 = (v5603 - v4623)
  t219 = (v6326 + v6318)
  t220 = (v6336 + v5824)
  t221 = (v6338 + 0x35db7)
  t222 = (v6359 * v4740)
  t223 = (v6365 + v6361)
  t224 = (v6367 * v6227)
  t225 = (v6361 - v6377)
  t226 = (v6392 + v6400)
  t227 = (v6392 - v6404)
  t228 = (v6336 + v6419)
  t229 = (v6460 + v6452)
  t230 = (v6476 + v6400)
  t231 = (v6578 - v6218)
  t232 = (v6588 * v6375)
  t233 = (v6570 - v6218)
  t234 = (v6596 - v6590)
  t235 = (v6612 + v6604)
  t236 = (v6590 + v6218)
  t237 = (v6580 - v6590)
  t238 = (v6622 + v6632)
  t239 = (v6624 - v6632)
  t240 = (v6700 + v6702)
  t241 = (v6712 * v6704)
  t242 = (v6718 + v6702)
  t243 = (v6720 - v6714)
  t244 = (v6704 - v6714)
  t245 = (v6740 - v6736)
  t246 = (v6714 + v6692)
  t247 = (v6756 + v6736)
  t248 = (v6795 * v6543)
  t249 = (v6797 + v3734)
  t250 = (v6543 * v3490)
  t251 = (v6863 + v6692)
  t252 = (v6939 + v6702)
  t253 = (v6594 * v6941)
  t254 = (v6949 - v6957)
  t255 = (v6941 - v6957)
  t256 = (v6973 - v6969)
  t257 = (v6957 + v6692)
  t258 = (v6993 + v6969)
  t259 = (v7089 - v7081)
  t260 = (v7081 + v3218)
  t261 = (v7111 + v7103)
  t262 = (v7140 * v4740)
  t263 = (v7142 + v3283)
  t264 = (v7146 + v6377)
  t265 = (v7154 + v6404)
  t266 = (v7194 + v7186)
  t267 = (v7196 + v6340)
  t268 = (v7296 * v7511)
  t269 = (v7517 >> 0x20)
  t270 = (v7526 >> 0x3c)
  t271 = (v7519 >> (zext<64>(extract<7:0>(v7528)) & 0x3f))
  t272 = (v7535 ^ v7513)
  t273 = (v7544 * v7511)
  t274 = (v7551 ^ v7507)
  t275 = (v7562 * v7555)
  t276 = (v7568 ^ v7564)
  t277 = concat(extract<63:8>(v7570), 0x0)
  t278 = concat(extract<63:8>(v7570), 0x8)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v2403)
  t343 = extract<55:48>(v2403)
  t344 = extract<47:40>(v2403)
  t345 = extract<39:32>(v2403)
  t346 = extract<31:24>(v2403)
  t347 = extract<23:16>(v2403)
  t348 = extract<15:8>(v2403)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v2930)
  t364 = extract<55:48>(v2930)
  t365 = extract<47:40>(v2930)
  t366 = extract<39:32>(v2930)
  t367 = extract<31:24>(v2930)
  t368 = extract<23:16>(v2930)
  t369 = extract<15:8>(v2930)
  t370 = extract<63:56>(v3015)
  t371 = extract<55:48>(v3015)
  t372 = extract<47:40>(v3015)
  t373 = extract<39:32>(v3015)
  t374 = extract<31:24>(v3015)
  t375 = extract<23:16>(v3015)
  t376 = extract<15:8>(v3015)
  t377 = extract<63:56>(v3231)
  t378 = extract<55:48>(v3231)
  t379 = extract<47:40>(v3231)
  t380 = extract<39:32>(v3231)
  t381 = extract<31:24>(v3231)
  t382 = extract<23:16>(v3231)
  t383 = extract<15:8>(v3231)
  t384 = extract<63:56>(v3244)
  t385 = extract<55:48>(v3244)
  t386 = extract<47:40>(v3244)
  t387 = extract<39:32>(v3244)
  t388 = extract<31:24>(v3244)
  t389 = extract<23:16>(v3244)
  t390 = extract<15:8>(v3244)
  t391 = extract<63:56>(v3257)
  t392 = extract<55:48>(v3257)
  t393 = extract<47:40>(v3257)
  t394 = extract<39:32>(v3257)
  t395 = extract<31:24>(v3257)
  t396 = extract<23:16>(v3257)
  t397 = extract<15:8>(v3257)
  t398 = extract<63:56>(v3298)
  t399 = extract<55:48>(v3298)
  t400 = extract<47:40>(v3298)
  t401 = extract<39:32>(v3298)
  t402 = extract<31:24>(v3298)
  t403 = extract<23:16>(v3298)
  t404 = extract<15:8>(v3298)
  t405 = extract<63:56>(v3490)
  t406 = extract<55:48>(v3490)
  t407 = extract<47:40>(v3490)
  t408 = extract<39:32>(v3490)
  t409 = extract<31:24>(v3490)
  t410 = extract<23:16>(v3490)
  t411 = extract<15:8>(v3490)
  t412 = extract<63:56>(v3773)
  t413 = extract<55:48>(v3773)
  t414 = extract<47:40>(v3773)
  t415 = extract<39:32>(v3773)
  t416 = extract<31:24>(v3773)
  t417 = extract<23:16>(v3773)
  t418 = extract<15:8>(v3773)
  t419 = extract<31:0>((v4011 + v4009))
  t420 = (v4013 & 0x1fffffff)
  t421 = (v4016 - 0x208)
  t422 = (extract<31:0>(v4026) + extract<31:0>(v4048))
  t423 = (v4050 & 0x1fffffff)
  t424 = ((((v4042 == 1) ? 0x1 : 0x0) & ((v4087 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4075))
  t425 = zext<?>(v4139)
  t426 = extract<63:56>(v4623)
  t427 = extract<55:48>(v4623)
  t428 = extract<47:40>(v4623)
  t429 = extract<39:32>(v4623)
  t430 = extract<31:24>(v4623)
  t431 = extract<23:16>(v4623)
  t432 = extract<15:8>(v4623)
  t433 = (v4718 - v4725)
  t434 = (extract<31:0>(v4737) & extract<31:0>(v4665))
  t435 = extract<63:56>(v4740)
  t436 = extract<55:48>(v4740)
  t437 = extract<47:40>(v4740)
  t438 = extract<39:32>(v4740)
  t439 = extract<31:24>(v4739)
  t440 = extract<23:16>(v4739)
  t441 = extract<15:8>(v4739)
  t442 = (extract<31:0>(v5078) & 0x1)
  t443 = extract<63:56>(v5081)
  t444 = extract<55:48>(v5081)
  t445 = extract<47:40>(v5081)
  t446 = extract<39:32>(v5081)
  t447 = extract<31:24>(v5080)
  t448 = extract<23:16>(v5080)
  t449 = extract<15:8>(v5080)
  t450 = extract<31:0>(v5832)
  t451 = (v5834 & 0xa06e9)
  t452 = (v5837 + v5837)
  t453 = extract<31:0>((0xffffffffff8a06e9 + v5832))
  t454 = (v5854 & 0xffffff)
  t455 = -(v5845)
  t456 = extract<31:0>((v5832 + v5868))
  t457 = (v5876 + 0xff8a06e9)
  t458 = (v5879 & 0xffffff)
  t459 = (extract<31:0>(v5909) & 0x15125d)
  t460 = (v5859 - 0x8a06e9)
  t461 = (v5888 - v5859)
  t462 = (extract<31:0>(v5898) + extract<31:0>(v5939))
  t463 = extract<31:0>((v5959 + v5967))
  t464 = (v5969 & 0xffffff)
  t465 = (v5969 - v5916)
  t466 = (v5982 - extract<31:0>(v5956))
  t467 = (v5991 & 0xffffff)
  t468 = (extract<31:0>(v6035) & 0x1cfa6)
  t469 = (v5958 & 0xffffff)
  t470 = (extract<31:0>(v6064) & extract<31:0>(v5939))
  t471 = (v5974 - 0xa892e)
  t472 = (extract<31:0>(v6089) | v6066)
  t473 = (v5916 + extract<31:0>(v5956))
  t474 = (extract<31:0>(v6115) & extract<31:0>(v5956))
  t475 = (v6002 - v5974)
  t476 = (extract<31:0>(v6140) | v6117)
  t477 = (v6159 | v6042)
  t478 = (v6091 + extract<31:0>(v6028))
  t479 = (v6175 - v6167)
  t480 = (v6184 + 0xffffe7d3)
  t481 = extract<63:56>(v6340)
  t482 = extract<55:48>(v6340)
  t483 = extract<47:40>(v6340)
  t484 = extract<39:32>(v6340)
  t485 = extract<31:24>(v6340)
  t486 = extract<23:16>(v6340)
  t487 = extract<15:8>(v6340)
  t488 = extract<63:56>(v6377)
  t489 = extract<55:48>(v6377)
  t490 = extract<47:40>(v6377)
  t491 = extract<39:32>(v6377)
  t492 = extract<31:24>(v6377)
  t493 = extract<23:16>(v6377)
  t494 = extract<15:8>(v6377)
  t495 = extract<63:56>(v6404)
  t496 = extract<55:48>(v6404)
  t497 = extract<47:40>(v6404)
  t498 = extract<39:32>(v6404)
  t499 = extract<31:24>(v6404)
  t500 = extract<23:16>(v6404)
  t501 = extract<15:8>(v6404)
  t502 = extract<63:56>(v6666)
  t503 = extract<55:48>(v6666)
  t504 = extract<47:40>(v6666)
  t505 = extract<39:32>(v6666)
  t506 = extract<31:24>(v6666)
  t507 = extract<23:16>(v6666)
  t508 = extract<15:8>(v6666)
  t509 = extract<63:56>(v6656)
  t510 = extract<55:48>(v6656)
  t511 = extract<47:40>(v6656)
  t512 = extract<39:32>(v6656)
  t513 = extract<31:24>(v6656)
  t514 = extract<23:16>(v6656)
  t515 = extract<15:8>(v6656)
  t516 = extract<63:56>(v6776)
  t517 = extract<55:48>(v6776)
  t518 = extract<47:40>(v6776)
  t519 = extract<39:32>(v6776)
  t520 = extract<31:24>(v6776)
  t521 = extract<23:16>(v6776)
  t522 = extract<15:8>(v6776)
  t523 = extract<63:56>(v6801)
  t524 = extract<55:48>(v6801)
  t525 = extract<47:40>(v6801)
  t526 = extract<39:32>(v6801)
  t527 = extract<31:24>(v6801)
  t528 = extract<23:16>(v6801)
  t529 = extract<15:8>(v6801)
  t530 = extract<63:56>(v6867)
  t531 = extract<55:48>(v6867)
  t532 = extract<47:40>(v6867)
  t533 = extract<39:32>(v6867)
  t534 = extract<31:24>(v6867)
  t535 = extract<23:16>(v6867)
  t536 = extract<15:8>(v6867)
  t537 = extract<63:56>(v7009)
  t538 = extract<55:48>(v7009)
  t539 = extract<47:40>(v7009)
  t540 = extract<39:32>(v7009)
  t541 = extract<31:24>(v7009)
  t542 = extract<23:16>(v7009)
  t543 = extract<15:8>(v7009)
  t544 = extract<63:56>(v7121)
  t545 = extract<55:48>(v7121)
  t546 = extract<47:40>(v7121)
  t547 = extract<39:32>(v7121)
  t548 = extract<31:24>(v7121)
  t549 = extract<23:16>(v7121)
  t550 = extract<15:8>(v7121)
  t551 = extract<63:56>(v7276)
  t552 = extract<55:48>(v7276)
  t553 = extract<47:40>(v7276)
  t554 = extract<39:32>(v7276)
  t555 = extract<31:24>(v7276)
  t556 = extract<23:16>(v7276)
  t557 = extract<15:8>(v7276)
  t558 = extract<63:56>(v7252)
  t559 = extract<55:48>(v7252)
  t560 = extract<47:40>(v7252)
  t561 = extract<39:32>(v7252)
  t562 = extract<31:24>(v7252)
  t563 = extract<23:16>(v7252)
  t564 = extract<15:8>(v7252)
  t565 = extract<63:56>(v7274)
  t566 = extract<55:48>(v7274)
  t567 = extract<47:40>(v7274)
  t568 = extract<39:32>(v7274)
  t569 = extract<31:24>(v7274)
  t570 = extract<23:16>(v7274)
  t571 = extract<15:8>(v7274)
  t572 = extract<63:56>(v7260)
  t573 = extract<55:48>(v7260)
  t574 = extract<47:40>(v7260)
  t575 = extract<39:32>(v7260)
  t576 = extract<31:24>(v7260)
  t577 = extract<23:16>(v7260)
  t578 = extract<15:8>(v7260)
  t579 = extract<63:56>(v7292)
  t580 = extract<55:48>(v7292)
  t581 = extract<47:40>(v7292)
  t582 = extract<39:32>(v7292)
  t583 = extract<31:24>(v7292)
  t584 = extract<23:16>(v7292)
  t585 = extract<15:8>(v7292)
  t586 = extract<63:56>(v7290)
  t587 = extract<55:48>(v7290)
  t588 = extract<47:40>(v7290)
  t589 = extract<39:32>(v7290)
  t590 = extract<31:24>(v7290)
  t591 = extract<23:16>(v7290)
  t592 = extract<15:8>(v7290)
  t593 = (v7570 - 0x40)
  t594 = (v7570 - 0x320)
  t595 = extract<63:56>(v7509)
  t596 = extract<55:48>(v7509)
  t597 = extract<47:40>(v7509)
  t598 = extract<39:32>(v7509)
  t599 = extract<31:24>(v7509)
  t600 = extract<23:16>(v7509)
  t601 = extract<15:8>(v7509)
  t602 = extract<63:56>(v7570)
  t603 = extract<55:48>(v7570)
  t604 = extract<47:40>(v7570)
  t605 = extract<39:32>(v7570)
  t606 = extract<31:24>(v7570)
  t607 = extract<23:16>(v7570)
  t608 = extract<15:8>(v7570)
  t609 = extract<63:56>(v7507)
  t610 = extract<55:48>(v7507)
  t611 = extract<47:40>(v7507)
  t612 = extract<39:32>(v7507)
  t613 = extract<31:24>(v7507)
  t614 = extract<23:16>(v7507)
  t615 = extract<15:8>(v7507)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424920a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14105419f: mov rbp, rsp
    rbp = v2770;

    // 0x1410541a9: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1410541b5: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1410541ce: mov r15, rax
    r15 = v2816;

    // 0x1410541ea: add rdx, rax
    rdx = v2830;

    // 0x141054203: imul rdx, rax
    rdx = v2832;

    // 0x141054241: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141054257: mov r11, rcx
    r11 = v2922;

    // 0x14105425a: mov r8, rcx
    r8 = v2922;

    // 0x14105425d: xor r11, r9
    r11 = t1;

    // 0x141054260: imul r11, r9
    r11 = t2;

    // 0x141054264: mov rcx, r11
    rcx = v2939;

    // 0x141054267: shr rcx, 0x3c
    rcx = t3;

    // 0x14105426b: mov rax, r11
    rax = v2939;

    // 0x14105426e: shr rax, 0x20
    rax = t4;

    // 0x141054272: shr rax, cl
    rax = t5;

    // 0x141054275: xor rax, r11
    rax = t6;

    // 0x141054282: mov r14, r8
    r14 = v2930;

    // 0x141054285: xor r14, rbx
    r14 = t7;

    // 0x141054288: imul r14, rbx
    r14 = t8;

    // 0x14105428c: mov rcx, r14
    rcx = v2986;

    // 0x14105428f: shr rcx, 0x3c
    rcx = t9;

    // 0x141054293: mov r11, r14
    r11 = v2986;

    // 0x141054296: shr r11, 0x20
    r11 = t10;

    // 0x14105429a: shr r11, cl
    r11 = t11;

    // 0x14105429d: imul rax, r9
    rax = t12;

    // 0x1410542a1: xor r11, r14
    r11 = t13;

    // 0x1410542a4: imul r11, rbx
    r11 = t14;

    // 0x1410542a8: xor r11, rax
    r11 = t15;

    // 0x1410542b5: mov rbx, r8
    rbx = v2930;

    // 0x1410542bc: xor rbx, r9
    rbx = t16;

    // 0x1410542bf: imul rbx, r9
    rbx = t17;

    // 0x1410542c3: mov rcx, rbx
    rcx = v3059;

    // 0x1410542c6: shr rcx, 0x3c
    rcx = t18;

    // 0x1410542ca: mov r14, rbx
    r14 = v3059;

    // 0x1410542cd: shr r14, 0x20
    r14 = t19;

    // 0x1410542d1: shr r14, cl
    r14 = t20;

    // 0x1410542de: xor rcx, r11
    rcx = t21;

    // 0x1410542e1: xor r14, rbx
    r14 = t22;

    // 0x1410542e4: imul r14, r9
    r14 = t23;

    // 0x1410542e8: xor r14, rax
    r14 = t24;

    // 0x1410542f9: xor r9, r14
    r9 = t25;

    // 0x1410542fc: or r9, rcx
    r9 = t26;

    // 0x141054309: mov rbx, r8
    rbx = v2930;

    // 0x14105430c: xor rbx, r11
    rbx = t27;

    // 0x14105430f: imul rbx, r11
    rbx = t28;

    // 0x141054313: mov rcx, rbx
    rcx = v3153;

    // 0x141054316: shr rcx, 0x3c
    rcx = t29;

    // 0x14105431a: mov r14, rbx
    r14 = v3153;

    // 0x14105431d: shr r14, 0x20
    r14 = t30;

    // 0x141054321: shr r14, cl
    r14 = t31;

    // 0x141054324: xor r14, rbx
    r14 = t32;

    // 0x141054327: imul r14, r11
    r14 = t33;

    // 0x14105432b: xor r14, rax
    r14 = t34;

    // 0x141054338: xor rcx, r14
    rcx = t35;

    // 0x14105433b: or rcx, r9
    rcx = t36;

    // 0x14105433e: mov rax, r12
    rax = v2673;

    // 0x141054341: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14105434c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141054358: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141054361: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14105436a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141054376: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2390;

    // 0x14105438c: mov r8, qword ptr [rax + 0x170]
    r8 = v2049;

    // 0x1410543a5: mov rbx, qword ptr [rax + 0x158]
    rbx = v2059;

    // 0x1410543d6: sete al
    rax = t37;

    // 0x1410543dc: mov r10, rdi
    r10 = v2924;

    // 0x1410543f3: or rdx, rax
    rdx = v3411;

    // 0x141054400: imul rsi, rdx
    rsi = v3425;

    // 0x14105440e: imul rdi, rdx
    rdi = v3431;

    // 0x14105441c: imul r9, rdx
    r9 = v3437;

    // 0x14105442a: imul r11, rdx
    r11 = v3443;

    // 0x141054456: add rbx, rdx
    rbx = t38;

    // 0x141054495: mov rbx, rdx
    rbx = v3553;

    // 0x1410544c7: mov rsi, r11
    rsi = v3604;

    // 0x1410544e1: mov rax, qword ptr [rbp - 8]
    rax = v2857;

    // 0x1410544e5: imul rdi, rax
    rdi = v3637;

    // 0x141054517: mov r12, qword ptr [rbp - 0x80]
    r12 = v3270;

    // 0x14105454c: imul r9, rax
    r9 = v3724;

    // 0x141054550: mov r15, rax
    r15 = v3645;

    // 0x141054563: mov r9, qword ptr [rbp - 0x50]
    r9 = v3298;

    // 0x1410545cf: add rdx, rdi
    rdx = v3856;

    // 0x141054624: mov r12, r15
    r12 = v3753;

    // 0x141054627: imul r10, r15
    r10 = v3956;

    // 0x14105463b: imul rdi, r8
    rdi = v3997;

    // 0x141054644: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3257;

    // 0x141054648: lea r11d, [rcx + rax]
    r11 = t39;

    // 0x14105464c: and r11d, 0x1fffffff
    r11 = t40;

    // 0x141054653: mov r14, rcx
    r14 = v4011;

    // 0x141054656: shr r14, 0x1d
    r14 = t41;

    // 0x14105465f: setb bl
    rbx = t42;

    // 0x141054662: add r14d, ebx
    r14 = t43;

    // 0x141054665: mov rax, r14
    rax = v4051;

    // 0x141054668: shl rax, 0x1d
    rax = t44;

    // 0x14105466c: or rax, r11
    rax = t45;

    // 0x14105466f: shr rcx, 0x3a
    rcx = t46;

    // 0x14105467a: sete r11b
    r11 = t47;

    // 0x14105467e: and bl, r11b
    rbx = t48;

    // 0x141054681: add bl, cl
    rbx = t49;

    // 0x14105468d: and rcx, rax
    rcx = t50;

    // 0x141054696: add rsi, rcx
    rsi = t51;

    // 0x141054699: movzx eax, bl
    rax = t52;

    // 0x14105469c: shl rax, 0x3a
    rax = t53;

    // 0x1410546a0: add rsi, rax
    rsi = t54;

    // 0x1410546a3: sub rsi, rdi
    rsi = t55;

    // 0x1410546b0: add rax, rsi
    rax = t56;

    // 0x1410546ba: mov r15, qword ptr [rbp - 0x28]
    r15 = v2924;

    // 0x1410546c2: add r10, rax
    r10 = v4184;

    // 0x1410546f3: imul rcx, r12
    rcx = v4245;

    // 0x141054717: imul rsi, r8
    rsi = v4284;

    // 0x14105471b: mov rax, qword ptr [rbp - 0x20]
    rax = v2792;

    // 0x141054722: mov r9, qword ptr [rbp - 0x78]
    r9 = v3283;

    // 0x141054750: add rax, rdi
    rax = v4352;

    // 0x141054761: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3244;

    // 0x141054765: mov rsi, rdi
    rsi = v4385;

    // 0x141054768: xor rsi, rax
    rsi = t57;

    // 0x14105476b: imul rsi, rax
    rsi = t58;

    // 0x14105476f: mov rcx, rsi
    rcx = v4396;

    // 0x141054772: shr rcx, 0x3c
    rcx = t59;

    // 0x141054776: mov r10, rsi
    r10 = v4396;

    // 0x141054779: shr r10, 0x20
    r10 = t60;

    // 0x14105477d: shr r10, cl
    r10 = t61;

    // 0x14105478a: mov r11, rdi
    r11 = v4385;

    // 0x14105478d: mov rbx, rdi
    rbx = v4385;

    // 0x141054790: xor r11, r9
    r11 = t62;

    // 0x141054793: imul r11, r9
    r11 = t63;

    // 0x141054797: mov rcx, r11
    rcx = v4438;

    // 0x14105479a: shr rcx, 0x3c
    rcx = t64;

    // 0x14105479e: mov rdi, r11
    rdi = v4438;

    // 0x1410547a1: shr rdi, 0x20
    rdi = t65;

    // 0x1410547a5: shr rdi, cl
    rdi = t66;

    // 0x1410547a8: xor r10, rsi
    r10 = t67;

    // 0x1410547ab: imul r10, rax
    r10 = t68;

    // 0x1410547af: xor rdi, r11
    rdi = t69;

    // 0x1410547b2: imul rdi, r9
    rdi = t70;

    // 0x1410547c0: mov rsi, rbx
    rsi = v4429;

    // 0x1410547c3: xor rsi, rax
    rsi = t71;

    // 0x1410547c6: imul rsi, rax
    rsi = t72;

    // 0x1410547ca: mov rcx, rsi
    rcx = v4500;

    // 0x1410547cd: shr rcx, 0x3c
    rcx = t73;

    // 0x1410547d1: mov r9, rsi
    r9 = v4500;

    // 0x1410547d4: shr r9, 0x20
    r9 = t74;

    // 0x1410547d8: shr r9, cl
    r9 = t75;

    // 0x1410547db: xor r9, rsi
    r9 = t76;

    // 0x1410547de: imul r9, rax
    r9 = t77;

    // 0x1410547e2: xor r9, rdi
    r9 = t78;

    // 0x1410547ef: mov rsi, rbx
    rsi = v4429;

    // 0x1410547f2: xor rsi, rax
    rsi = t79;

    // 0x1410547f5: imul rsi, rax
    rsi = t80;

    // 0x1410547f9: mov rcx, rsi
    rcx = v4558;

    // 0x1410547fc: shr rcx, 0x3c
    rcx = t81;

    // 0x141054800: mov r11, rsi
    r11 = v4558;

    // 0x141054803: shr r11, 0x20
    r11 = t82;

    // 0x141054807: shr r11, cl
    r11 = t83;

    // 0x141054814: xor rcx, r9
    rcx = t84;

    // 0x141054817: xor r11, rsi
    r11 = t85;

    // 0x14105481a: imul r11, rax
    r11 = t86;

    // 0x14105481e: xor r11, rdi
    r11 = t87;

    // 0x14105482b: xor r9, r11
    r9 = t88;

    // 0x14105482e: xor r10, rdi
    r10 = t89;

    // 0x14105483f: add rsi, r10
    rsi = t90;

    // 0x141054844: or r9, rcx
    r9 = t91;

    // 0x141054847: sete al
    rax = t92;

    // 0x141054854: mov r11, rbx
    r11 = v4429;

    // 0x141054857: xor r11, r9
    r11 = t93;

    // 0x14105485a: imul r11, r9
    r11 = t94;

    // 0x14105485e: mov rcx, r11
    rcx = v4678;

    // 0x141054861: shr rcx, 0x3c
    rcx = t95;

    // 0x141054865: mov rbx, r11
    rbx = v4678;

    // 0x141054868: shr rbx, 0x20
    rbx = t96;

    // 0x14105486c: shr rbx, cl
    rbx = t97;

    // 0x14105486f: xor rbx, r11
    rbx = t98;

    // 0x141054872: imul rbx, r9
    rbx = t99;

    // 0x141054876: xor rbx, rdi
    rbx = t100;

    // 0x14105488b: sete cl
    rcx = t101;

    // 0x14105488e: and ecx, eax
    rcx = t102;

    // 0x141054890: mov r10, rcx
    r10 = v4740;

    // 0x1410548a1: mov r14, qword ptr [rbp - 0x58]
    r14 = v2930;

    // 0x1410548a5: mov r9, r14
    r9 = v4762;

    // 0x1410548a8: xor r9, rax
    r9 = t103;

    // 0x1410548ab: imul r9, rax
    r9 = t104;

    // 0x1410548af: mov rcx, r9
    rcx = v4773;

    // 0x1410548b2: shr rcx, 0x3c
    rcx = t105;

    // 0x1410548b6: mov rdi, r9
    rdi = v4773;

    // 0x1410548b9: shr rdi, 0x20
    rdi = t106;

    // 0x1410548bd: shr rdi, cl
    rdi = t107;

    // 0x1410548ca: mov rbx, r14
    rbx = v4762;

    // 0x1410548cd: mov r12, r14
    r12 = v4762;

    // 0x1410548d0: xor rbx, r11
    rbx = t108;

    // 0x1410548d3: imul rbx, r11
    rbx = t109;

    // 0x1410548d7: mov rcx, rbx
    rcx = v4815;

    // 0x1410548da: shr rcx, 0x3c
    rcx = t110;

    // 0x1410548de: mov r14, rbx
    r14 = v4815;

    // 0x1410548e1: shr r14, 0x20
    r14 = t111;

    // 0x1410548e5: shr r14, cl
    r14 = t112;

    // 0x1410548e8: xor rdi, r9
    rdi = t113;

    // 0x1410548eb: imul rdi, rax
    rdi = t114;

    // 0x1410548ef: xor r14, rbx
    r14 = t115;

    // 0x1410548f2: imul r14, r11
    r14 = t116;

    // 0x1410548f6: xor r14, rdi
    r14 = t117;

    // 0x141054903: xor r9, r14
    r9 = t118;

    // 0x141054910: mov r11, r12
    r11 = v4806;

    // 0x141054913: xor r11, rax
    r11 = t119;

    // 0x141054916: imul r11, rax
    r11 = t120;

    // 0x14105491a: mov rcx, r11
    rcx = v4893;

    // 0x14105491d: shr rcx, 0x3c
    rcx = t121;

    // 0x141054921: mov rbx, r11
    rbx = v4893;

    // 0x141054924: shr rbx, 0x20
    rbx = t122;

    // 0x141054928: shr rbx, cl
    rbx = t123;

    // 0x14105492b: xor rbx, r11
    rbx = t124;

    // 0x14105492e: imul rbx, rax
    rbx = t125;

    // 0x141054932: xor rbx, rdi
    rbx = t126;

    // 0x14105493f: xor r11, rbx
    r11 = t127;

    // 0x14105494c: mov rbx, r12
    rbx = v4806;

    // 0x14105494f: xor rbx, rax
    rbx = t128;

    // 0x141054952: imul rbx, rax
    rbx = t129;

    // 0x141054956: mov rcx, rbx
    rcx = v4960;

    // 0x141054959: shr rcx, 0x3c
    rcx = t130;

    // 0x14105495d: mov r14, rbx
    r14 = v4960;

    // 0x141054960: shr r14, 0x20
    r14 = t131;

    // 0x141054964: shr r14, cl
    r14 = t132;

    // 0x141054967: or r11, r9
    r11 = t133;

    // 0x14105496a: xor r14, rbx
    r14 = t134;

    // 0x14105496d: imul r14, rax
    r14 = t135;

    // 0x141054971: xor r14, rdi
    r14 = t136;

    // 0x14105497e: xor rax, r14
    rax = t137;

    // 0x141054981: imul rsi, r10
    rsi = t138;

    // 0x141054985: mov r10, qword ptr [rbp - 8]
    r10 = v2857;

    // 0x141054999: sub r9, rsi
    r9 = t139;

    // 0x1410549a3: imul r9, rcx
    r9 = v5040;

    // 0x1410549a7: or rax, r11
    rax = t140;

    // 0x1410549bd: sete al
    rax = t141;

    // 0x1410549c0: and eax, r10d
    rax = t142;

    // 0x1410549c3: mov r10, rax
    r10 = v5081;

    // 0x1410549d4: mov rdx, r12
    rdx = v4806;

    // 0x1410549d7: mov r14, r12
    r14 = v4806;

    // 0x1410549da: xor rdx, rax
    rdx = t143;

    // 0x1410549dd: imul rdx, rax
    rdx = t144;

    // 0x1410549e1: mov rcx, rdx
    rcx = v5114;

    // 0x1410549e4: shr rcx, 0x3c
    rcx = t145;

    // 0x1410549e8: mov r11, rdx
    r11 = v5114;

    // 0x1410549eb: shr r11, 0x20
    r11 = t146;

    // 0x1410549ef: shr r11, cl
    r11 = t147;

    // 0x1410549f2: xor r11, rdx
    r11 = t148;

    // 0x1410549f5: imul r11, rax
    r11 = t149;

    // 0x1410549f9: xor r11, rdi
    r11 = t150;

    // 0x1410549fc: add r9, rsi
    r9 = t151;

    // 0x1410549ff: sub r11, r9
    r11 = t152;

    // 0x141054a0c: add r12, r11
    r12 = t153;

    // 0x141054a0f: imul r12, r10
    r12 = t154;

    // 0x141054a13: add r12, r9
    r12 = t155;

    // 0x141054a20: mov rdx, rbx
    rdx = v5074;

    // 0x141054a23: xor rdx, rax
    rdx = v5199;

    // 0x141054a2a: mov rcx, rdx
    rcx = v5210;

    // 0x141054a31: mov rdi, rdx
    rdi = v5210;

    // 0x141054a45: mov r9, rbx
    r9 = v5074;

    // 0x141054a48: xor r9, rsi
    r9 = v5239;

    // 0x141054a4f: mov rcx, r9
    rcx = v5250;

    // 0x141054a56: mov r11, r9
    r11 = v5250;

    // 0x141054a88: mov rsi, rbx
    rsi = v5074;

    // 0x141054a8b: xor rsi, rdx
    rsi = v5317;

    // 0x141054a92: mov rcx, rsi
    rcx = v5328;

    // 0x141054a99: mov r9, rsi
    r9 = v5328;

    // 0x141054ad1: sub rsi, r12
    rsi = t156;

    // 0x141054ade: imul rsi, rdx
    rsi = v5406;

    // 0x141054af2: mov r9, rbx
    r9 = v5074;

    // 0x141054afc: xor r9, rdx
    r9 = v5440;

    // 0x141054b03: mov rcx, r9
    rcx = v5462;

    // 0x141054b0a: mov r11, r9
    r11 = v5462;

    // 0x141054b3b: mov r8, rcx
    r8 = v5532;

    // 0x141054b4f: mov r9, rbx
    r9 = v5074;

    // 0x141054b52: xor r9, rax
    r9 = v5552;

    // 0x141054b59: mov rcx, r9
    rcx = v5563;

    // 0x141054b60: mov rdx, r9
    rdx = v5563;

    // 0x141054b74: mov rax, rdx
    rax = v5603;

    // 0x141054b77: sub rax, r12
    rax = t157;

    // 0x141054b7a: sub rax, rsi
    rax = t158;

    // 0x141054b87: add rdi, rax
    rdi = t159;

    // 0x141054b8e: lea rax, [rsi + rdi]
    rax = v5427;

    // 0x141054b92: add rax, r12
    rax = t160;

    // 0x141054b9f: sub r9, rax
    r9 = t161;

    // 0x141054bac: mov r11, r14
    r11 = v5105;

    // 0x141054baf: xor r11, rax
    r11 = t162;

    // 0x141054bb2: imul r11, rax
    r11 = t163;

    // 0x141054bb6: mov rcx, r11
    rcx = v5673;

    // 0x141054bb9: shr rcx, 0x3c
    rcx = t164;

    // 0x141054bbd: mov rbx, r11
    rbx = v5673;

    // 0x141054bc0: shr rbx, 0x20
    rbx = t165;

    // 0x141054bc4: shr rbx, cl
    rbx = t166;

    // 0x141054bc7: xor rbx, r11
    rbx = t167;

    // 0x141054bca: imul rbx, rax
    rbx = t168;

    // 0x141054bce: xor rbx, qword ptr [rbp - 0x10]
    rbx = t169;

    // 0x141054bd2: mov rax, r15
    rax = v4192;

    // 0x141054be3: sub rbx, r12
    rbx = t170;

    // 0x141054be6: sub rbx, rsi
    rbx = t171;

    // 0x141054be9: sub rbx, r9
    rbx = v5754;

    // 0x141054bec: sub rbx, rdi
    rbx = v5762;

    // 0x141054bf9: add rax, rbx
    rax = t172;

    // 0x141054bfc: add r12, qword ptr [rbp - 0x90]
    r12 = t173;

    // 0x141054c03: add r12, rsi
    r12 = t174;

    // 0x141054c06: add r12, rdi
    r12 = v5796;

    // 0x141054c09: add r12, r9
    r12 = v5804;

    // 0x141054c14: add r12, rax
    r12 = v5812;

    // 0x141054c17: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3298;

    // 0x141054c1b: mov eax, edi
    rax = t175;

    // 0x141054c1d: and eax, 0xa06e9
    rax = t176;

    // 0x141054c22: add eax, eax
    rax = t177;

    // 0x141054c24: lea ecx, [rdi - 0x75f917]
    rcx = t178;

    // 0x141054c30: and ecx, r11d
    rcx = t179;

    // 0x141054c33: neg eax
    rax = t180;

    // 0x141054c35: lea r14d, [rdi + rax]
    r14 = t181;

    // 0x141054c39: add r14d, 0xff8a06e9
    r14 = t182;

    // 0x141054c40: and r14d, r11d
    r14 = t183;

    // 0x141054c43: mov r9, rdi
    r9 = v5832;

    // 0x141054c46: shr r9, 0x18
    r9 = t184;

    // 0x141054c4a: mov rsi, rdi
    rsi = v5832;

    // 0x141054c4d: mov rax, rdi
    rax = v5832;

    // 0x141054c50: shr rsi, 0x17
    rsi = t185;

    // 0x141054c54: and esi, 0x15125d
    rsi = t186;

    // 0x141054c63: setb r10b
    r10 = t187;

    // 0x141054c6c: seta dil
    rdi = t188;

    // 0x141054c70: add r9d, r10d
    r9 = t189;

    // 0x141054c79: lea ecx, [r9 + r8]
    rcx = t190;

    // 0x141054c7d: mov ebx, ecx
    rbx = t190;

    // 0x141054c7f: and ebx, r11d
    rbx = t191;

    // 0x141054c82: sub ecx, esi
    rcx = t192;

    // 0x141054c84: sub ecx, edi
    rcx = t193;

    // 0x141054c86: mov r15d, ecx
    r15 = t193;

    // 0x141054c89: and r15d, r11d
    r15 = t194;

    // 0x141054c8c: shl rcx, 0x18
    rcx = t195;

    // 0x141054c90: or rcx, r14
    rcx = t196;

    // 0x141054c93: mov r14, rax
    r14 = v5907;

    // 0x141054c96: mov r11, rax
    r11 = v5907;

    // 0x141054c99: shr r11, 0x30
    r11 = t197;

    // 0x141054c9d: shr r14, 0x2f
    r14 = t198;

    // 0x141054ca1: and r14d, 0x1cfa6
    r14 = t199;

    // 0x141054cb1: sete al
    rax = t200;

    // 0x141054cb4: and eax, r10d
    rax = t201;

    // 0x141054cbd: setb r9b
    r9 = t202;

    // 0x141054cc1: or r9d, eax
    r9 = t203;

    // 0x141054cc6: add esi, edi
    rsi = t204;

    // 0x141054cc8: sete al
    rax = t205;

    // 0x141054ccb: and eax, edi
    rax = t206;

    // 0x141054cd2: seta sil
    rsi = t207;

    // 0x141054ce0: mov r8, qword ptr [rbp - 0x48]
    r8 = v4198;

    // 0x141054ce4: mov r10, qword ptr [rbp - 0x40]
    r10 = v4364;

    // 0x141054cec: or esi, eax
    rsi = t208;

    // 0x141054cee: or esi, r14d
    rsi = t209;

    // 0x141054cf1: add r9d, r11d
    r9 = t210;

    // 0x141054cf4: sub r9d, esi
    r9 = t211;

    // 0x141054d01: and r15, rcx
    r15 = t212;

    // 0x141054d04: add r9d, 0xffffe7d3
    r9 = t213;

    // 0x141054d0b: shl r9, 0x30
    r9 = t214;

    // 0x141054d0f: or r15, r9
    r15 = t215;

    // 0x141054d12: mov r13, qword ptr [rbp - 0x30]
    r13 = v5081;

    // 0x141054d16: or r13, qword ptr [rbp - 0x38]
    r13 = t216;

    // 0x141054d1a: mov rcx, r13
    rcx = v6227;

    // 0x141054d1d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5414;

    // 0x141054d24: or rcx, r8
    rcx = t217;

    // 0x141054d27: mov r14, rcx
    r14 = v6238;

    // 0x141054d2a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5532;

    // 0x141054d31: or rcx, rdi
    rcx = v6238;

    // 0x141054d34: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2792;

    // 0x141054d5c: add r9, rcx
    r9 = v6275;

    // 0x141054d6d: add rsi, rcx
    rsi = v6275;

    // 0x141054d74: sub rdx, qword ptr [rbp - 0x18]
    rdx = t218;

    // 0x141054d82: add r11, rdx
    r11 = t219;

    // 0x141054d8f: lea rax, [r10 + r12]
    rax = t220;

    // 0x141054d93: add rax, 0x35db7
    rax = t221;

    // 0x141054da7: imul rsi, qword ptr [rbp - 0x60]
    rsi = t222;

    // 0x141054db6: add rcx, rsi
    rcx = t223;

    // 0x141054db9: mov rax, r13
    rax = v6227;

    // 0x141054dbc: imul rcx, r13
    rcx = t224;

    // 0x141054dc4: sub rsi, rcx
    rsi = t225;

    // 0x141054dd1: lea r12, [rsi + rdx]
    r12 = t226;

    // 0x141054dd5: imul r12, r8
    r12 = v6402;

    // 0x141054ddd: sub rsi, r12
    rsi = t227;

    // 0x141054de0: add r10, rsi
    r10 = t228;

    // 0x141054de3: mov r12, rdi
    r12 = v6247;

    // 0x141054dee: sub rsi, r10
    rsi = v6419;

    // 0x141054dfb: add rbx, rsi
    rbx = t229;

    // 0x141054dfe: mov r13, qword ptr [rbp - 8]
    r13 = v5729;

    // 0x141054e06: sub rsi, rbx
    rsi = v6452;

    // 0x141054e09: add rsi, rdx
    rsi = t230;

    // 0x141054e14: mov r10, qword ptr [rbp - 0x20]
    r10 = v6299;

    // 0x141054e18: sub r10, r9
    r10 = v6507;

    // 0x141054e1b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3391;

    // 0x141054e2a: or rdi, r13
    rdi = v6470;

    // 0x141054e2d: or r14, rdi
    r14 = v6245;

    // 0x141054e30: mov r13, r12
    r13 = v6435;

    // 0x141054e33: or r14, r12
    r14 = v6534;

    // 0x141054e3a: or r13, r8
    r13 = v6236;

    // 0x141054e52: mov r12, qword ptr [rbp - 0x120]
    r12 = v3231;

    // 0x141054e59: sub r12, r15
    r12 = t231;

    // 0x141054e5c: mov rcx, r12
    rcx = v6580;

    // 0x141054e5f: imul rcx, rax
    rcx = t232;

    // 0x141054e63: mov r8, rax
    r8 = v6375;

    // 0x141054e66: sub rdx, r15
    rdx = t233;

    // 0x141054e69: sub rdx, rcx
    rdx = t234;

    // 0x141054e76: add rax, rdx
    rax = t235;

    // 0x141054e79: lea rdx, [rcx + r15]
    rdx = t236;

    // 0x141054e7d: sub r12, rcx
    r12 = t237;

    // 0x141054e80: imul rax, r13
    rax = v6614;

    // 0x141054e84: add rdx, rax
    rdx = t238;

    // 0x141054e87: sub r12, rax
    r12 = t239;

    // 0x141054e8e: add r12, rdx
    r12 = v6636;

    // 0x141054e91: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3216;

    // 0x141054e98: mov rax, qword ptr [rbp - 0x10]
    rax = v6340;

    // 0x141054eb4: mov r12, qword ptr [rbp - 0x68]
    r12 = v3244;

    // 0x141054eb8: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3471;

    // 0x141054ebf: add r12, rcx
    r12 = t240;

    // 0x141054ec2: mov rax, r8
    rax = v6594;

    // 0x141054ec5: imul rax, r12
    rax = t241;

    // 0x141054ec9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2930;

    // 0x141054ecd: add rdx, rcx
    rdx = t242;

    // 0x141054ed0: sub rdx, rax
    rdx = t243;

    // 0x141054ed3: imul rdx, r13
    rdx = v6728;

    // 0x141054ed7: sub r12, rax
    r12 = t244;

    // 0x141054eda: sub r12, rdx
    r12 = t245;

    // 0x141054edd: add rax, r15
    rax = t246;

    // 0x141054ee0: add rax, rdx
    rax = t247;

    // 0x141054ee7: add rax, r12
    rax = v6764;

    // 0x141054eee: mov rax, qword ptr [rbp - 0xc8]
    rax = v3933;

    // 0x141054ef5: imul rax, r14
    rax = t248;

    // 0x141054ef9: add rax, qword ptr [rbp - 0x70]
    rax = t249;

    // 0x141054f0e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6258;

    // 0x141054f16: add rdx, qword ptr [rbp - 0xe0]
    rdx = v2820;

    // 0x141054f1d: add rdx, qword ptr [rbp - 0x28]
    rdx = v6492;

    // 0x141054f21: add r10, rdx
    r10 = v6836;

    // 0x141054f2b: imul r14, qword ptr [rbp - 0x110]
    r14 = t250;

    // 0x141054f33: add r14, r15
    r14 = t251;

    // 0x141054f3d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3285;

    // 0x141054f44: mov r10, qword ptr [rbp - 0x108]
    r10 = v3576;

    // 0x141054f4f: mov rax, qword ptr [rbp - 0xd0]
    rax = v3553;

    // 0x141054f59: add rdx, r10
    rdx = v6890;

    // 0x141054f5c: add rdx, qword ptr [rbp - 0xd8]
    rdx = v3786;

    // 0x141054f71: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3298;

    // 0x141054f75: add rdx, rcx
    rdx = t252;

    // 0x141054f78: add rcx, qword ptr [rbp - 0xb8]
    rcx = v6702;

    // 0x141054f7f: imul r8, rdx
    r8 = t253;

    // 0x141054f83: sub rcx, r8
    rcx = t254;

    // 0x141054f86: imul rcx, r13
    rcx = v6961;

    // 0x141054f8a: sub rdx, r8
    rdx = t255;

    // 0x141054f8d: sub rdx, rcx
    rdx = t256;

    // 0x141054f94: add r8, r15
    r8 = t257;

    // 0x141054f97: add r8, rcx
    r8 = t258;

    // 0x141054f9a: add r8, rdx
    r8 = v7001;

    // 0x141054fa4: mov rax, qword ptr [rbp - 0xe8]
    rax = v3511;

    // 0x141054fab: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3311;

    // 0x141054fb5: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3532;

    // 0x141054fc0: add rdx, rdi
    rdx = v7039;

    // 0x141054fc3: add rdx, qword ptr [rbp - 0x100]
    rdx = v3801;

    // 0x141054fd8: add r11, qword ptr [rbp - 0x18]
    r11 = v4623;

    // 0x141054fe6: sub rax, r11
    rax = t259;

    // 0x141054fee: add r11, qword ptr [rbp - 0x90]
    r11 = t260;

    // 0x141054fff: add rdx, r11
    rdx = t261;

    // 0x141055002: add rdx, rax
    rdx = v7113;

    // 0x141055016: imul rax, qword ptr [rbp - 0x60]
    rax = t262;

    // 0x14105501b: add rax, qword ptr [rbp - 0x78]
    rax = t263;

    // 0x14105501f: add rax, qword ptr [rbp - 0x30]
    rax = t264;

    // 0x141055023: add rax, qword ptr [rbp - 0x40]
    rax = t265;

    // 0x141055027: add rax, qword ptr [rbp - 0x38]
    rax = v7162;

    // 0x14105502b: add rax, rbx
    rax = v7170;

    // 0x14105502e: add rax, rsi
    rax = v7178;

    // 0x14105503b: add rcx, rax
    rcx = t266;

    // 0x14105503e: add rcx, qword ptr [rbp - 0x10]
    rcx = t267;

    // 0x141055042: mov r12, r9
    r12 = v6664;

    // 0x14105504c: pop rbp
    rbp = v2057;

    // 0x1403d3bb5: mov rsp, r12
    rsp = v7212;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6656;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6776;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    rax = v6844;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6867;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7009;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v7246;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v7296;

    // 0x14001ac30: mov rdi, rcx
    rdi = v7240;

    // 0x14001ac3d: imul rdx, rax
    rdx = t268;

    // 0x14001ac41: mov r15, rdx
    r15 = v7513;

    // 0x14001ac44: shr r15, 0x20
    r15 = t269;

    // 0x14001ac48: mov rcx, rdx
    rcx = v7513;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t270;

    // 0x14001ac4f: shr r15, cl
    r15 = t271;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t272;

    // 0x14001ac5f: imul r15, rax
    r15 = t273;

    // 0x14001ac63: xor r15, rbx
    r15 = t274;

    // 0x14001ac70: imul rax, r15
    rax = t275;

    // 0x14001ac7e: xor r8, rax
    r8 = t276;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v7584;

    // 0x14027c200: mov rax, rcx
    rax = v7586;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t277;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t278;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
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
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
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
    *(uint8_t*)0x7fff001fef2f = t314;
    *(uint8_t*)0x7fff001fef2e = t315;
    *(uint8_t*)0x7fff001fef2d = t316;
    *(uint8_t*)0x7fff001fef2c = t317;
    *(uint8_t*)0x7fff001fef2b = t318;
    *(uint8_t*)0x7fff001fef2a = t319;
    *(uint8_t*)0x7fff001fef29 = t320;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t321;
    *(uint8_t*)0x7fff001fef3e = t322;
    *(uint8_t*)0x7fff001fef3d = t323;
    *(uint8_t*)0x7fff001fef3c = t324;
    *(uint8_t*)0x7fff001fef3b = t325;
    *(uint8_t*)0x7fff001fef3a = t326;
    *(uint8_t*)0x7fff001fef39 = t327;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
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
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t342;
    *(uint8_t*)0x7fff001fef96 = t343;
    *(uint8_t*)0x7fff001fef95 = t344;
    *(uint8_t*)0x7fff001fef94 = t345;
    *(uint8_t*)0x7fff001fef93 = t346;
    *(uint8_t*)0x7fff001fef92 = t347;
    *(uint8_t*)0x7fff001fef91 = t348;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14044af29: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424920b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424920c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14105419e: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410541b1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x1410541f9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6473fd82f5c2a2c4;

    // 0x1410541ff: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2857;

    // 0x14105422b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf19207676b5b2969;

    // 0x14105423e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf19207676b5b296a;

    // 0x1410542b8: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t363;
    *(uint8_t*)0x7fff001fedde = t364;
    *(uint8_t*)0x7fff001feddd = t365;
    *(uint8_t*)0x7fff001feddc = t366;
    *(uint8_t*)0x7fff001feddb = t367;
    *(uint8_t*)0x7fff001fedda = t368;
    *(uint8_t*)0x7fff001fedd9 = t369;
    *(uint64_t*)0x7fff001fedd8 = v2930;

    // 0x1410542eb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t370;
    *(uint8_t*)0x7fff001fee26 = t371;
    *(uint8_t*)0x7fff001fee25 = t372;
    *(uint8_t*)0x7fff001fee24 = t373;
    *(uint8_t*)0x7fff001fee23 = t374;
    *(uint8_t*)0x7fff001fee22 = t375;
    *(uint8_t*)0x7fff001fee21 = t376;
    *(uint64_t*)0x7fff001fee20 = v3015;

    // 0x141054345: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x88;
    *(uint8_t*)0x7fff001feda6 = 0x78;
    *(uint8_t*)0x7fff001feda5 = 0x65;
    *(uint8_t*)0x7fff001feda4 = 0x3a;
    *(uint8_t*)0x7fff001feda3 = 0x84;
    *(uint8_t*)0x7fff001feda2 = 0xae;
    *(uint8_t*)0x7fff001feda1 = 0x96;
    *(uint64_t*)0x7fff001feda0 = v3218;

    // 0x141054351: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t377;
    *(uint8_t*)0x7fff001fed16 = t378;
    *(uint8_t*)0x7fff001fed15 = t379;
    *(uint8_t*)0x7fff001fed14 = t380;
    *(uint8_t*)0x7fff001fed13 = t381;
    *(uint8_t*)0x7fff001fed12 = t382;
    *(uint8_t*)0x7fff001fed11 = t383;
    *(uint64_t*)0x7fff001fed10 = v3231;

    // 0x14105435d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t384;
    *(uint8_t*)0x7fff001fedce = t385;
    *(uint8_t*)0x7fff001fedcd = t386;
    *(uint8_t*)0x7fff001fedcc = t387;
    *(uint8_t*)0x7fff001fedcb = t388;
    *(uint8_t*)0x7fff001fedca = t389;
    *(uint8_t*)0x7fff001fedc9 = t390;
    *(uint64_t*)0x7fff001fedc8 = v3244;

    // 0x141054366: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t391;
    *(uint8_t*)0x7fff001fee1e = t392;
    *(uint8_t*)0x7fff001fee1d = t393;
    *(uint8_t*)0x7fff001fee1c = t394;
    *(uint8_t*)0x7fff001fee1b = t395;
    *(uint8_t*)0x7fff001fee1a = t396;
    *(uint8_t*)0x7fff001fee19 = t397;
    *(uint64_t*)0x7fff001fee18 = v3257;

    // 0x141054372: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3270;

    // 0x141054385: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3285;

    // 0x141054393: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t398;
    *(uint8_t*)0x7fff001fede6 = t399;
    *(uint8_t*)0x7fff001fede5 = t400;
    *(uint8_t*)0x7fff001fede4 = t401;
    *(uint8_t*)0x7fff001fede3 = t402;
    *(uint8_t*)0x7fff001fede2 = t403;
    *(uint8_t*)0x7fff001fede1 = t404;
    *(uint64_t*)0x7fff001fede0 = v3298;

    // 0x14105439e: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3311;

    // 0x1410543ac: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3216;

    // 0x1410543c1: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2820;

    // 0x1410543c8: mov qword ptr [rdx + r15], rsi
    *(uint64_t*)0x7fff001fed98 = v2885;

    // 0x1410543df: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2924;

    // 0x1410543e6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3391;

    // 0x14105443b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xae;
    *(uint8_t*)0x7fff001fed46 = 0xe0;
    *(uint8_t*)0x7fff001fed45 = 0xf9;
    *(uint8_t*)0x7fff001fed44 = 0x5a;
    *(uint8_t*)0x7fff001fed43 = 0x94;
    *(uint8_t*)0x7fff001fed42 = 0x40;
    *(uint8_t*)0x7fff001fed41 = 0x77;
    *(uint64_t*)0x7fff001fed40 = v3451;

    // 0x14105444f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x62;
    *(uint8_t*)0x7fff001fed3e = 0x6f;
    *(uint8_t*)0x7fff001fed3d = 0xb3;
    *(uint8_t*)0x7fff001fed3c = 0x5e;
    *(uint8_t*)0x7fff001fed3b = 0x24;
    *(uint8_t*)0x7fff001fed3a = 0x64;
    *(uint8_t*)0x7fff001fed39 = 0x5c;
    *(uint64_t*)0x7fff001fed38 = v3471;

    // 0x141054459: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t405;
    *(uint8_t*)0x7fff001fed26 = t406;
    *(uint8_t*)0x7fff001fed25 = t407;
    *(uint8_t*)0x7fff001fed24 = t408;
    *(uint8_t*)0x7fff001fed23 = t409;
    *(uint8_t*)0x7fff001fed22 = t410;
    *(uint8_t*)0x7fff001fed21 = t411;
    *(uint64_t*)0x7fff001fed20 = v3490;

    // 0x14105446d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3511;

    // 0x141054481: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3532;

    // 0x141054498: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3553;

    // 0x1410544ac: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3576;

    // 0x1410544ca: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3283;

    // 0x1410544f9: mov qword ptr [rsi + rdx], r15
    *(uint64_t*)0x7fff001fed98 = v2820;

    // 0x141054548: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xe0;
    *(uint8_t*)0x7fff001fedc6 = 0xf3;
    *(uint8_t*)0x7fff001fedc5 = 0x70;
    *(uint8_t*)0x7fff001fedc4 = 0x8c;
    *(uint8_t*)0x7fff001fedc3 = 0xa7;
    *(uint8_t*)0x7fff001fedc2 = 0x6f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3734;

    // 0x141054567: mov qword ptr [rdi + rdx], r9
    *(uint8_t*)0x7fff001fed9f = t412;
    *(uint8_t*)0x7fff001fed9e = t413;
    *(uint8_t*)0x7fff001fed9d = t414;
    *(uint8_t*)0x7fff001fed9c = t415;
    *(uint8_t*)0x7fff001fed9b = t416;
    *(uint8_t*)0x7fff001fed9a = t417;
    *(uint8_t*)0x7fff001fed99 = t418;
    *(uint64_t*)0x7fff001fed98 = v3773;

    // 0x14105456f: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3786;

    // 0x14105457a: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3801;

    // 0x14105459b: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x243a4c337ddfa7a8;

    // 0x1410545ac: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x243a4c337ddfa7a7;

    // 0x141054607: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x1f;
    *(uint8_t*)0x7fff001fed6e = 0xd;
    *(uint8_t*)0x7fff001fed6d = 0xf;
    *(uint8_t*)0x7fff001fed6c = 0x72;
    *(uint8_t*)0x7fff001fed6b = 0x58;
    *(uint8_t*)0x7fff001fed6a = 0xb0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3933;

    // 0x141054648: lea r11d, [rcx + rax]
    *(bytes<0>*)<sym> = t419;

    // 0x14105464c: and r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t420;

    // 0x14105465c: cmp r11d, eax
    *(bytes<0>*)<sym> = t421;

    // 0x141054662: add r14d, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x141054673: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = t423;

    // 0x141054699: movzx eax, bl
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x1410546c5: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4198;

    // 0x141054753: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4364;

    // 0x141054831: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t426;
    *(uint8_t*)0x7fff001fee1e = t427;
    *(uint8_t*)0x7fff001fee1d = t428;
    *(uint8_t*)0x7fff001fee1c = t429;
    *(uint8_t*)0x7fff001fee1b = t430;
    *(uint8_t*)0x7fff001fee1a = t431;
    *(uint8_t*)0x7fff001fee19 = t432;
    *(uint64_t*)0x7fff001fee18 = v4623;

    // 0x141054883: cmp rbx, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x14105488e: and ecx, eax
    *(bytes<0>*)<sym> = t434;

    // 0x141054893: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t435;
    *(uint8_t*)0x7fff001fedd6 = t436;
    *(uint8_t*)0x7fff001fedd5 = t437;
    *(uint8_t*)0x7fff001fedd4 = t438;
    *(uint8_t*)0x7fff001fedd3 = t439;
    *(uint8_t*)0x7fff001fedd2 = t440;
    *(uint8_t*)0x7fff001fedd1 = t441;
    *(uint64_t*)0x7fff001fedd0 = v4740;

    // 0x14105499f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5048;

    // 0x1410549c0: and eax, r10d
    *(bytes<0>*)<sym> = t442;

    // 0x1410549c6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t443;
    *(uint8_t*)0x7fff001fee06 = t444;
    *(uint8_t*)0x7fff001fee05 = t445;
    *(uint8_t*)0x7fff001fee04 = t446;
    *(uint8_t*)0x7fff001fee03 = t447;
    *(uint8_t*)0x7fff001fee02 = t448;
    *(uint8_t*)0x7fff001fee01 = t449;
    *(uint64_t*)0x7fff001fee00 = v5081;

    // 0x141054abd: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xa9;
    *(uint8_t*)0x7fff001fed86 = 0x9b;
    *(uint8_t*)0x7fff001fed85 = 0xb9;
    *(uint8_t*)0x7fff001fed84 = 0xf7;
    *(uint8_t*)0x7fff001fed83 = 0xac;
    *(uint8_t*)0x7fff001fed82 = 0xf5;
    *(uint8_t*)0x7fff001fed81 = 0xcb;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x141054ad7: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5414;

    // 0x141054af5: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5074;

    // 0x141054b2b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf426022f718978c5;

    // 0x141054b3e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5532;

    // 0x141054bdb: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5729;

    // 0x141054c1b: mov eax, edi
    *(bytes<0>*)<sym> = t450;

    // 0x141054c1d: and eax, 0xa06e9
    *(bytes<0>*)<sym> = t451;

    // 0x141054c22: add eax, eax
    *(bytes<0>*)<sym> = t452;

    // 0x141054c24: lea ecx, [rdi - 0x75f917]
    *(bytes<0>*)<sym> = t453;

    // 0x141054c30: and ecx, r11d
    *(bytes<0>*)<sym> = t454;

    // 0x141054c33: neg eax
    *(bytes<0>*)<sym> = t455;

    // 0x141054c35: lea r14d, [rdi + rax]
    *(bytes<0>*)<sym> = t456;

    // 0x141054c39: add r14d, 0xff8a06e9
    *(bytes<0>*)<sym> = t457;

    // 0x141054c40: and r14d, r11d
    *(bytes<0>*)<sym> = t458;

    // 0x141054c54: and esi, 0x15125d
    *(bytes<0>*)<sym> = t459;

    // 0x141054c5d: cmp ecx, 0x8a06e9
    *(bytes<0>*)<sym> = t460;

    // 0x141054c69: cmp r14d, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x141054c70: add r9d, r10d
    *(bytes<0>*)<sym> = t462;

    // 0x141054c79: lea ecx, [r9 + r8]
    *(bytes<0>*)<sym> = t463;

    // 0x141054c7f: and ebx, r11d
    *(bytes<0>*)<sym> = t464;

    // 0x141054c82: sub ecx, esi
    *(bytes<0>*)<sym> = t465;

    // 0x141054c84: sub ecx, edi
    *(bytes<0>*)<sym> = t466;

    // 0x141054c89: and r15d, r11d
    *(bytes<0>*)<sym> = t467;

    // 0x141054ca1: and r14d, 0x1cfa6
    *(bytes<0>*)<sym> = t468;

    // 0x141054caa: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t469;

    // 0x141054cb4: and eax, r10d
    *(bytes<0>*)<sym> = t470;

    // 0x141054cba: cmp ebx, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x141054cc1: or r9d, eax
    *(bytes<0>*)<sym> = t472;

    // 0x141054cc6: add esi, edi
    *(bytes<0>*)<sym> = t473;

    // 0x141054ccb: and eax, edi
    *(bytes<0>*)<sym> = t474;

    // 0x141054ccf: cmp r15d, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x141054ce8: mov qword ptr [rdi + r8], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v6146;

    // 0x141054cec: or esi, eax
    *(bytes<0>*)<sym> = t476;

    // 0x141054cee: or esi, r14d
    *(bytes<0>*)<sym> = t477;

    // 0x141054cf1: add r9d, r11d
    *(bytes<0>*)<sym> = t478;

    // 0x141054cf4: sub r9d, esi
    *(bytes<0>*)<sym> = t479;

    // 0x141054d04: add r9d, 0xffffe7d3
    *(bytes<0>*)<sym> = t480;

    // 0x141054d3c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6258;

    // 0x141054d70: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6299;

    // 0x141054d99: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t481;
    *(uint8_t*)0x7fff001fee26 = t482;
    *(uint8_t*)0x7fff001fee25 = t483;
    *(uint8_t*)0x7fff001fee24 = t484;
    *(uint8_t*)0x7fff001fee23 = t485;
    *(uint8_t*)0x7fff001fee22 = t486;
    *(uint8_t*)0x7fff001fee21 = t487;
    *(uint64_t*)0x7fff001fee20 = v6340;

    // 0x141054dc0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t488;
    *(uint8_t*)0x7fff001fee06 = t489;
    *(uint8_t*)0x7fff001fee05 = t490;
    *(uint8_t*)0x7fff001fee04 = t491;
    *(uint8_t*)0x7fff001fee03 = t492;
    *(uint8_t*)0x7fff001fee02 = t493;
    *(uint8_t*)0x7fff001fee01 = t494;
    *(uint64_t*)0x7fff001fee00 = v6377;

    // 0x141054dd9: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t495;
    *(uint8_t*)0x7fff001fedf6 = t496;
    *(uint8_t*)0x7fff001fedf5 = t497;
    *(uint8_t*)0x7fff001fedf4 = t498;
    *(uint8_t*)0x7fff001fedf3 = t499;
    *(uint8_t*)0x7fff001fedf2 = t500;
    *(uint8_t*)0x7fff001fedf1 = t501;
    *(uint64_t*)0x7fff001fedf0 = v6404;

    // 0x141054dea: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6437;

    // 0x141054e10: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6492;

    // 0x141054e9c: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t502;
    *(uint8_t*)0x7fff001fee46 = t503;
    *(uint8_t*)0x7fff001fee45 = t504;
    *(uint8_t*)0x7fff001fee44 = t505;
    *(uint8_t*)0x7fff001fee43 = t506;
    *(uint8_t*)0x7fff001fee42 = t507;
    *(uint8_t*)0x7fff001fee41 = t508;
    *(uint64_t*)0x7fff001fee40 = v6666;

    // 0x141054e9f: mov qword ptr [r9 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t509;
    *(uint8_t*)0x7fff001fee4e = t510;
    *(uint8_t*)0x7fff001fee4d = t511;
    *(uint8_t*)0x7fff001fee4c = t512;
    *(uint8_t*)0x7fff001fee4b = t513;
    *(uint8_t*)0x7fff001fee4a = t514;
    *(uint8_t*)0x7fff001fee49 = t515;
    *(uint64_t*)0x7fff001fee48 = v6656;

    // 0x141054eea: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t516;
    *(uint8_t*)0x7fff001fee76 = t517;
    *(uint8_t*)0x7fff001fee75 = t518;
    *(uint8_t*)0x7fff001fee74 = t519;
    *(uint8_t*)0x7fff001fee73 = t520;
    *(uint8_t*)0x7fff001fee72 = t521;
    *(uint8_t*)0x7fff001fee71 = t522;
    *(uint64_t*)0x7fff001fee70 = v6776;

    // 0x141054efd: mov qword ptr [r9 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t523;
    *(uint8_t*)0x7fff001feeee = t524;
    *(uint8_t*)0x7fff001feeed = t525;
    *(uint8_t*)0x7fff001feeec = t526;
    *(uint8_t*)0x7fff001feeeb = t527;
    *(uint8_t*)0x7fff001feeea = t528;
    *(uint8_t*)0x7fff001feee9 = t529;
    *(uint64_t*)0x7fff001feee8 = v6801;

    // 0x141054f24: mov qword ptr [r9 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6844;

    // 0x141054f36: mov qword ptr [r9 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t530;
    *(uint8_t*)0x7fff001fef9e = t531;
    *(uint8_t*)0x7fff001fef9d = t532;
    *(uint8_t*)0x7fff001fef9c = t533;
    *(uint8_t*)0x7fff001fef9b = t534;
    *(uint8_t*)0x7fff001fef9a = t535;
    *(uint8_t*)0x7fff001fef99 = t536;
    *(uint64_t*)0x7fff001fef98 = v6867;

    // 0x141054f63: mov qword ptr [r9 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v6909;

    // 0x141054f6a: mov qword ptr [r9 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v6896;

    // 0x141054f9d: mov qword ptr [r9 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t537;
    *(uint8_t*)0x7fff001fefb6 = t538;
    *(uint8_t*)0x7fff001fefb5 = t539;
    *(uint8_t*)0x7fff001fefb4 = t540;
    *(uint8_t*)0x7fff001fefb3 = t541;
    *(uint8_t*)0x7fff001fefb2 = t542;
    *(uint8_t*)0x7fff001fefb1 = t543;
    *(uint64_t*)0x7fff001fefb0 = v7009;

    // 0x141054fca: mov qword ptr [r9 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v7051;

    // 0x141054fd1: mov qword ptr [r9 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7032;

    // 0x141055005: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t544;
    *(uint8_t*)0x7fff001fefde = t545;
    *(uint8_t*)0x7fff001fefdd = t546;
    *(uint8_t*)0x7fff001fefdc = t547;
    *(uint8_t*)0x7fff001fefdb = t548;
    *(uint8_t*)0x7fff001fefda = t549;
    *(uint8_t*)0x7fff001fefd9 = t550;
    *(uint64_t*)0x7fff001fefd8 = v7121;

    // 0x1403d3bb8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x1403d3bbd;

    // 0x1403d3bc5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x1403d3bc9;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t551;
    *(uint8_t*)0x7fff001feff6 = t552;
    *(uint8_t*)0x7fff001feff5 = t553;
    *(uint8_t*)0x7fff001feff4 = t554;
    *(uint8_t*)0x7fff001feff3 = t555;
    *(uint8_t*)0x7fff001feff2 = t556;
    *(uint8_t*)0x7fff001feff1 = t557;
    *(uint64_t*)0x7fff001feff0 = v7276;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t558;
    *(uint8_t*)0x7fff001fefee = t559;
    *(uint8_t*)0x7fff001fefed = t560;
    *(uint8_t*)0x7fff001fefec = t561;
    *(uint8_t*)0x7fff001fefeb = t562;
    *(uint8_t*)0x7fff001fefea = t563;
    *(uint8_t*)0x7fff001fefe9 = t564;
    *(uint64_t*)0x7fff001fefe8 = v7252;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t565;
    *(uint8_t*)0x7fff001fefe6 = t566;
    *(uint8_t*)0x7fff001fefe5 = t567;
    *(uint8_t*)0x7fff001fefe4 = t568;
    *(uint8_t*)0x7fff001fefe3 = t569;
    *(uint8_t*)0x7fff001fefe2 = t570;
    *(uint8_t*)0x7fff001fefe1 = t571;
    *(uint64_t*)0x7fff001fefe0 = v7274;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7250;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t572;
    *(uint8_t*)0x7fff001fefd6 = t573;
    *(uint8_t*)0x7fff001fefd5 = t574;
    *(uint8_t*)0x7fff001fefd4 = t575;
    *(uint8_t*)0x7fff001fefd3 = t576;
    *(uint8_t*)0x7fff001fefd2 = t577;
    *(uint8_t*)0x7fff001fefd1 = t578;
    *(uint64_t*)0x7fff001fefd0 = v7260;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t579;
    *(uint8_t*)0x7fff001fefce = t580;
    *(uint8_t*)0x7fff001fefcd = t581;
    *(uint8_t*)0x7fff001fefcc = t582;
    *(uint8_t*)0x7fff001fefcb = t583;
    *(uint8_t*)0x7fff001fefca = t584;
    *(uint8_t*)0x7fff001fefc9 = t585;
    *(uint64_t*)0x7fff001fefc8 = v7292;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t586;
    *(uint8_t*)0x7fff001fefc6 = t587;
    *(uint8_t*)0x7fff001fefc5 = t588;
    *(uint8_t*)0x7fff001fefc4 = t589;
    *(uint8_t*)0x7fff001fefc3 = t590;
    *(uint8_t*)0x7fff001fefc2 = t591;
    *(uint8_t*)0x7fff001fefc1 = t592;
    *(uint64_t*)0x7fff001fefc0 = v7290;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t593;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t594;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t595;
    *(uint8_t*)0x7fff001fee96 = t596;
    *(uint8_t*)0x7fff001fee95 = t597;
    *(uint8_t*)0x7fff001fee94 = t598;
    *(uint8_t*)0x7fff001fee93 = t599;
    *(uint8_t*)0x7fff001fee92 = t600;
    *(uint8_t*)0x7fff001fee91 = t601;
    *(uint64_t*)0x7fff001fee90 = v7509;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v7611;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t602;
    *(uint8_t*)0x7fff001fee7e = t603;
    *(uint8_t*)0x7fff001fee7d = t604;
    *(uint8_t*)0x7fff001fee7c = t605;
    *(uint8_t*)0x7fff001fee7b = t606;
    *(uint8_t*)0x7fff001fee7a = t607;
    *(uint8_t*)0x7fff001fee79 = t608;
    *(uint64_t*)0x7fff001fee78 = v7570;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7613;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v7586;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v7607;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t609;
    *(uint8_t*)0x7fff001fee26 = t610;
    *(uint8_t*)0x7fff001fee25 = t611;
    *(uint8_t*)0x7fff001fee24 = t612;
    *(uint8_t*)0x7fff001fee23 = t613;
    *(uint8_t*)0x7fff001fee22 = t614;
    *(uint8_t*)0x7fff001fee21 = t615;
    *(uint64_t*)0x7fff001fee20 = v7507;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
