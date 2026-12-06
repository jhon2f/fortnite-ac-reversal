# Devirtualized pseudocode — chain driver_1404836c9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404836c9` |
| seed | `0x35901a13a704015f` |
| insns_emulated | `3351` |
| expected_insns | `680` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7b89eda3e3922a16` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 647 |
| raw mem_writes | 6236 |
| stmts after lifting | 1749 |
| constant-only writes before fold | 900 |
| constant-only writes after fold  | 900 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 377 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x7b89eda3e39215b4
   rcx = 0x4
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7b89eda3e3922a18
```

## CSE common sub-expressions

```
    t1 = (v4023 ^ v4019)
    t2 = (v4025 * v4019)
    t3 = (v4036 >> 0x3c)
    t4 = (v4045 >> 0x20)
    t5 = (v4047 >> (zext<64>(extract<7:0>(v4038)) & 0x3f))
    t6 = (v4054 ^ v4032)
    t7 = (v4070 ^ v4068)
    t8 = (v4072 * v4068)
    t9 = (v4083 >> 0x3c)
   t10 = (v4092 >> 0x20)
   t11 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t12 = (v4061 * v4019)
   t13 = (v4101 ^ v4079)
   t14 = (v4112 * v4068)
   t15 = (v4119 ^ v4108)
   t16 = (v4132 ^ v4130)
   t17 = (v4136 * v4130)
   t18 = (v4147 >> 0x3c)
   t19 = (v4156 >> 0x20)
   t20 = (v4158 >> (zext<64>(extract<7:0>(v4149)) & 0x3f))
   t21 = (v4172 + v4123)
   t22 = (v4165 ^ v4143)
   t23 = (v4182 * v4130)
   t24 = (v4189 ^ v4108)
   t25 = (v4200 ^ v4193)
   t26 = (v4211 ^ v4209)
   t27 = (v4213 * v4209)
   t28 = (v4224 >> 0x3c)
   t29 = (v4233 >> 0x20)
   t30 = (v4235 >> (zext<64>(extract<7:0>(v4226)) & 0x3f))
   t31 = (v4242 ^ v4220)
   t32 = (v4249 * v4209)
   t33 = (v4256 ^ v4108)
   t34 = (v4267 ^ v4260)
   t35 = (v4269 | v4202)
   t36 = concat(0x0, ((v4288 == 1) ? 0x1 : 0x0))
   t37 = (v4294 ^ v4292)
   t38 = (v4296 * v4292)
   t39 = (v4307 >> 0x3c)
   t40 = (v4316 >> 0x20)
   t41 = (v4318 >> (zext<64>(extract<7:0>(v4309)) & 0x3f))
   t42 = (v4325 ^ v4303)
   t43 = (v4347 * v4292)
   t44 = (v4354 ^ v4108)
   t45 = concat(0x0, ((v4380 == 1) ? 0x1 : 0x0))
   t46 = (v4388 ^ v4384)
   t47 = (v4390 * v4384)
   t48 = (v4401 >> 0x3c)
   t49 = (v4410 >> 0x20)
   t50 = (v4412 >> (zext<64>(extract<7:0>(v4403)) & 0x3f))
   t51 = zext<?>(v4426)
   t52 = (v4427 * v4174)
   t53 = (v4419 ^ v4397)
   t54 = (v4438 * v4384)
   t55 = (v4449 ^ v4451)
   t56 = (v4453 * v4451)
   t57 = (v4464 >> 0x3c)
   t58 = (v4473 >> 0x20)
   t59 = (v4475 >> (zext<64>(extract<7:0>(v4466)) & 0x3f))
   t60 = (v4482 ^ v4460)
   t61 = (v4489 * v4451)
   t62 = (v4445 ^ v4496)
   t63 = (v4507 ^ v4509)
   t64 = (v4511 * v4509)
   t65 = (v4522 >> 0x3c)
   t66 = (v4531 >> 0x20)
   t67 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t68 = (v4547 ^ v4500)
   t69 = (v4540 ^ v4518)
   t70 = (v4569 * v4509)
   t71 = (v4576 ^ v4496)
   t72 = (v4587 ^ v4580)
   t73 = (v4627 - v4434)
   t74 = (v4629 + 0x7013c)
   t75 = (v4649 | v4589)
   t76 = concat(extract<63:8>(v4556), ((v4656 == 1) ? 0x1 : 0x0))
   t77 = (v4660 ^ v4662)
   t78 = (v4664 * v4662)
   t79 = (v4675 >> 0x3c)
   t80 = (v4684 >> 0x20)
   t81 = (v4686 >> (zext<64>(extract<7:0>(v4677)) & 0x3f))
   t82 = (v4693 ^ v4671)
   t83 = (v4700 * v4662)
   t84 = concat(0x0, (0x1 & ((v4656 == 1) ? 0x1 : 0x0)))
   t85 = (v4707 ^ v4496)
   t86 = (v4725 ^ v4718)
   t87 = concat(0x0, ((v4739 == 1) ? 0x1 : 0x0))
   t88 = (v4756 ^ v4758)
   t89 = (v4760 * v4758)
   t90 = (v4771 >> 0x3c)
   t91 = (v4780 >> 0x20)
   t92 = (v4782 >> (zext<64>(extract<7:0>(v4773)) & 0x3f))
   t93 = zext<?>(v4797)
   t94 = zext<?>(v4800)
   t95 = (v4789 ^ v4767)
   t96 = (v4819 * v4758)
   t97 = (v4826 ^ v4496)
   t98 = (v4837 + v4434)
   t99 = (v4434 + v4645)
  t100 = (v4830 - v4858)
  t101 = (v4874 + v4866)
  t102 = (v4876 * v4801)
  t103 = (v4892 ^ v4888)
  t104 = (v4894 * v4888)
  t105 = (v4905 >> 0x3c)
  t106 = (v4914 >> 0x20)
  t107 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
  t108 = (v4930 - v4858)
  t109 = (v4932 - v4884)
  t110 = (v4923 ^ v4901)
  t111 = (v4948 * v4888)
  t112 = (v4961 ^ v4959)
  t113 = (v4963 * v4959)
  t114 = (v4974 >> 0x3c)
  t115 = (v4983 >> 0x20)
  t116 = (v4985 >> (zext<64>(extract<7:0>(v4976)) & 0x3f))
  t117 = (v4992 ^ v4970)
  t118 = (v4999 * v4959)
  t119 = (v5006 ^ v4955)
  t120 = (v5019 ^ v5017)
  t121 = (v5021 * v5017)
  t122 = (v5032 >> 0x3c)
  t123 = (v5041 >> 0x20)
  t124 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
  t125 = (v5057 ^ v5010)
  t126 = (v5050 ^ v5028)
  t127 = (v5066 * v5017)
  t128 = (v5073 ^ v4955)
  t129 = (v5084 ^ v5077)
  t130 = (v5086 | v5059)
  t131 = concat(0x8e652a65aad6e6, ((v5126 == 1) ? 0x1 : 0x0))
  t132 = (v5132 ^ v5130)
  t133 = (v5134 * v5130)
  t134 = (v5145 >> 0x3c)
  t135 = (v5154 >> 0x20)
  t136 = (v5156 >> (zext<64>(extract<7:0>(v5147)) & 0x3f))
  t137 = concat(0x8e652a65aad6e6, (((v5126 == 1) ? 0x1 : 0x0) & 0x1))
  t138 = (v5163 ^ v5141)
  t139 = (v5177 * v5130)
  t140 = (v5184 ^ v4955)
  t141 = concat(0x0, ((v5210 == 1) ? 0x1 : 0x0))
  t142 = (v5216 ^ v5214)
  t143 = (v5218 * v5214)
  t144 = (v5229 >> 0x3c)
  t145 = (v5238 >> 0x20)
  t146 = (v5240 >> (zext<64>(extract<7:0>(v5231)) & 0x3f))
  t147 = zext<?>(v5255)
  t148 = zext<?>(v5258)
  t149 = (v5247 ^ v5225)
  t150 = (v5266 * v5214)
  t151 = (v5273 ^ v4955)
  t152 = (v5284 - v4858)
  t153 = (v5286 - v4884)
  t154 = (v5294 - v5106)
  t155 = (v5310 + v5302)
  t156 = (v4645 + v4839)
  t157 = (v5320 + v4884)
  t158 = (v5328 + v5106)
  t159 = (v5344 + v5336)
  t160 = (v5312 * v5259)
  t161 = (v5346 + v5354)
  t162 = (v5381 - v5388)
  t163 = (v5398 + v5390)
  t164 = (v5408 | v5104)
  t165 = (v5400 * v5410)
  t166 = (v5417 + v5388)
  t167 = zext<?>(v5429)
  t168 = (v5430 - v5432)
  t169 = (v5434 * v5410)
  t170 = (v5442 + v5432)
  t171 = (v5454 | v4589)
  t172 = (v5465 - v5467)
  t173 = (v5456 | v4549)
  t174 = concat(extract<63:8>(v5421), ((v5495 == 0) ? 0x1 : 0x0))
  t175 = concat(extract<63:8>(v5421), (((v5495 == 0) ? 0x1 : 0x0) & 0x5c))
  t176 = zext<?>(v5589)
  t177 = (v5590 | v5410)
  t178 = (v5592 * v5469)
  t179 = (v5599 + v5467)
  t180 = (v5622 | v4609)
  t181 = (v5631 | v5410)
  t182 = (v5640 * v5633)
  t183 = (v5642 + v3094)
  t184 = (v5665 - v5667)
  t185 = (v5669 * v5410)
  t186 = (v5677 + v5667)
  t187 = (v5748 * v5410)
  t188 = (v5785 * v5633)
  t189 = (v5818 * v5633)
  t190 = zext<?>(v5849)
  t191 = (v5850 - v5852)
  t192 = (v5854 * v5410)
  t193 = (v5862 + v5852)
  t194 = (v5277 + v2805)
  t195 = (v5903 + v5895)
  t196 = (v5905 * v5259)
  t197 = (v5970 + v4839)
  t198 = (v5997 * v5624)
  t199 = (v5624 * v6003)
  t200 = (v6009 + v6005)
  t201 = (v6005 - v6019)
  t202 = (v6033 + v6031)
  t203 = (v6035 * v5259)
  t204 = (v5999 + v5968)
  t205 = (v6047 + v6019)
  t206 = (v6055 + v6043)
  t207 = (v6071 + v6063)
  t208 = (v6073 + v5358)
  t209 = extract<63:56>(v2048)
  t210 = extract<55:48>(v2048)
  t211 = extract<47:40>(v2048)
  t212 = extract<39:32>(v2048)
  t213 = extract<31:24>(v2048)
  t214 = extract<23:16>(v2048)
  t215 = extract<15:8>(v2048)
  t216 = extract<63:56>(v2050)
  t217 = extract<55:48>(v2050)
  t218 = extract<47:40>(v2050)
  t219 = extract<39:32>(v2050)
  t220 = extract<31:24>(v2050)
  t221 = extract<23:16>(v2050)
  t222 = extract<15:8>(v2050)
  t223 = extract<63:56>(v2054)
  t224 = extract<55:48>(v2054)
  t225 = extract<47:40>(v2054)
  t226 = extract<39:32>(v2054)
  t227 = extract<31:24>(v2054)
  t228 = extract<23:16>(v2054)
  t229 = extract<15:8>(v2054)
  t230 = extract<63:56>(v2058)
  t231 = extract<55:48>(v2058)
  t232 = extract<47:40>(v2058)
  t233 = extract<39:32>(v2058)
  t234 = extract<31:24>(v2058)
  t235 = extract<23:16>(v2058)
  t236 = extract<15:8>(v2058)
  t237 = extract<63:56>(v2056)
  t238 = extract<55:48>(v2056)
  t239 = extract<47:40>(v2056)
  t240 = extract<39:32>(v2056)
  t241 = extract<31:24>(v2056)
  t242 = extract<23:16>(v2056)
  t243 = extract<15:8>(v2056)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2053)
  t252 = extract<55:48>(v2053)
  t253 = extract<47:40>(v2053)
  t254 = extract<39:32>(v2053)
  t255 = extract<31:24>(v2053)
  t256 = extract<23:16>(v2053)
  t257 = extract<15:8>(v2053)
  t258 = extract<63:56>(v2055)
  t259 = extract<55:48>(v2055)
  t260 = extract<47:40>(v2055)
  t261 = extract<39:32>(v2055)
  t262 = extract<31:24>(v2055)
  t263 = extract<23:16>(v2055)
  t264 = extract<15:8>(v2055)
  t265 = extract<63:56>(v2057)
  t266 = extract<55:48>(v2057)
  t267 = extract<47:40>(v2057)
  t268 = extract<39:32>(v2057)
  t269 = extract<31:24>(v2057)
  t270 = extract<23:16>(v2057)
  t271 = extract<15:8>(v2057)
  t272 = extract<63:56>(v2403)
  t273 = extract<55:48>(v2403)
  t274 = extract<47:40>(v2403)
  t275 = extract<39:32>(v2403)
  t276 = extract<31:24>(v2403)
  t277 = extract<23:16>(v2403)
  t278 = extract<15:8>(v2403)
  t279 = extract<63:56>(v2059)
  t280 = extract<55:48>(v2059)
  t281 = extract<47:40>(v2059)
  t282 = extract<39:32>(v2059)
  t283 = extract<31:24>(v2059)
  t284 = extract<23:16>(v2059)
  t285 = extract<15:8>(v2059)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v2818)
  t294 = extract<55:48>(v2818)
  t295 = extract<47:40>(v2818)
  t296 = extract<39:32>(v2818)
  t297 = extract<31:24>(v2818)
  t298 = extract<23:16>(v2818)
  t299 = extract<15:8>(v2818)
  t300 = extract<63:56>(v2831)
  t301 = extract<55:48>(v2831)
  t302 = extract<47:40>(v2831)
  t303 = extract<39:32>(v2831)
  t304 = extract<31:24>(v2831)
  t305 = extract<23:16>(v2831)
  t306 = extract<15:8>(v2831)
  t307 = extract<63:56>(v2844)
  t308 = extract<55:48>(v2844)
  t309 = extract<47:40>(v2844)
  t310 = extract<39:32>(v2844)
  t311 = extract<31:24>(v2844)
  t312 = extract<23:16>(v2844)
  t313 = extract<15:8>(v2844)
  t314 = extract<63:56>(v2957)
  t315 = extract<55:48>(v2957)
  t316 = extract<47:40>(v2957)
  t317 = extract<39:32>(v2957)
  t318 = extract<31:24>(v2957)
  t319 = extract<23:16>(v2957)
  t320 = extract<15:8>(v2957)
  t321 = extract<63:56>(v2972)
  t322 = extract<55:48>(v2972)
  t323 = extract<47:40>(v2972)
  t324 = extract<39:32>(v2972)
  t325 = extract<31:24>(v2972)
  t326 = extract<23:16>(v2972)
  t327 = extract<15:8>(v2972)
  t328 = extract<63:56>(v2985)
  t329 = extract<55:48>(v2985)
  t330 = extract<47:40>(v2985)
  t331 = extract<39:32>(v2985)
  t332 = extract<31:24>(v2985)
  t333 = extract<23:16>(v2985)
  t334 = extract<15:8>(v2985)
  t335 = extract<63:56>(v2998)
  t336 = extract<55:48>(v2998)
  t337 = extract<47:40>(v2998)
  t338 = extract<39:32>(v2998)
  t339 = extract<31:24>(v2998)
  t340 = extract<23:16>(v2998)
  t341 = extract<15:8>(v2998)
  t342 = (v4358 - v4365)
  t343 = (extract<31:0>(v4382) & extract<31:0>(v4290))
  t344 = extract<63:56>(v4549)
  t345 = extract<55:48>(v4549)
  t346 = extract<47:40>(v4549)
  t347 = extract<39:32>(v4549)
  t348 = extract<31:24>(v4549)
  t349 = extract<23:16>(v4549)
  t350 = extract<15:8>(v4549)
  t351 = extract<63:56>(v4589)
  t352 = extract<55:48>(v4589)
  t353 = extract<47:40>(v4589)
  t354 = extract<39:32>(v4589)
  t355 = extract<31:24>(v4589)
  t356 = extract<23:16>(v4589)
  t357 = extract<15:8>(v4589)
  t358 = extract<63:56>(v4734)
  t359 = extract<55:48>(v4734)
  t360 = extract<47:40>(v4734)
  t361 = extract<39:32>(v4734)
  t362 = extract<31:24>(v4734)
  t363 = extract<23:16>(v4734)
  t364 = extract<15:8>(v4734)
  t365 = (0x1 & ((v4656 == 1) ? 0x1 : 0x0))
  t366 = zext<?>(v4796)
  t367 = (extract<31:0>(v4754) & v4797)
  t368 = extract<63:56>(v4801)
  t369 = extract<55:48>(v4801)
  t370 = extract<47:40>(v4801)
  t371 = extract<39:32>(v4801)
  t372 = extract<31:24>(v4800)
  t373 = extract<23:16>(v4800)
  t374 = extract<15:8>(v4800)
  t375 = extract<63:56>(v4839)
  t376 = extract<55:48>(v4839)
  t377 = extract<47:40>(v4839)
  t378 = extract<39:32>(v4839)
  t379 = extract<31:24>(v4839)
  t380 = extract<23:16>(v4839)
  t381 = extract<15:8>(v4839)
  t382 = (v5188 - v5195)
  t383 = (((v5126 == 1) ? 0x1 : 0x0) & 0x1)
  t384 = zext<?>(v5254)
  t385 = (extract<31:0>(v5212) & v5255)
  t386 = extract<63:56>(v5358)
  t387 = extract<55:48>(v5358)
  t388 = extract<47:40>(v5358)
  t389 = extract<39:32>(v5358)
  t390 = extract<31:24>(v5358)
  t391 = extract<23:16>(v5358)
  t392 = extract<15:8>(v5358)
  t393 = extract<31:0>(v4890)
  t394 = extract<63:56>(v5366)
  t395 = extract<55:48>(v5366)
  t396 = extract<47:40>(v5366)
  t397 = extract<39:32>(v5366)
  t398 = extract<31:24>(v5366)
  t399 = extract<23:16>(v5366)
  t400 = extract<15:8>(v5366)
  t401 = extract<63:56>(v5421)
  t402 = extract<55:48>(v5421)
  t403 = extract<47:40>(v5421)
  t404 = extract<39:32>(v5421)
  t405 = extract<31:24>(v5421)
  t406 = extract<23:16>(v5421)
  t407 = extract<15:8>(v5421)
  t408 = extract<63:56>(v5446)
  t409 = extract<55:48>(v5446)
  t410 = extract<47:40>(v5446)
  t411 = extract<39:32>(v5446)
  t412 = extract<31:24>(v5446)
  t413 = extract<23:16>(v5446)
  t414 = extract<15:8>(v5446)
  t415 = (((v5495 == 0) ? 0x1 : 0x0) & 0x5c)
  t416 = zext<?>(v5588)
  t417 = extract<63:56>(v5603)
  t418 = extract<55:48>(v5603)
  t419 = extract<47:40>(v5603)
  t420 = extract<39:32>(v5603)
  t421 = extract<31:24>(v5603)
  t422 = extract<23:16>(v5603)
  t423 = extract<15:8>(v5603)
  t424 = extract<63:56>(v5646)
  t425 = extract<55:48>(v5646)
  t426 = extract<47:40>(v5646)
  t427 = extract<39:32>(v5646)
  t428 = extract<31:24>(v5646)
  t429 = extract<23:16>(v5646)
  t430 = extract<15:8>(v5646)
  t431 = extract<63:56>(v5681)
  t432 = extract<55:48>(v5681)
  t433 = extract<47:40>(v5681)
  t434 = extract<39:32>(v5681)
  t435 = extract<31:24>(v5681)
  t436 = extract<23:16>(v5681)
  t437 = extract<15:8>(v5681)
  t438 = extract<63:56>(v5760)
  t439 = extract<55:48>(v5760)
  t440 = extract<47:40>(v5760)
  t441 = extract<39:32>(v5760)
  t442 = extract<31:24>(v5760)
  t443 = extract<23:16>(v5760)
  t444 = extract<15:8>(v5760)
  t445 = extract<63:56>(v5797)
  t446 = extract<55:48>(v5797)
  t447 = extract<47:40>(v5797)
  t448 = extract<39:32>(v5797)
  t449 = extract<31:24>(v5797)
  t450 = extract<23:16>(v5797)
  t451 = extract<15:8>(v5797)
  t452 = extract<63:56>(v5830)
  t453 = extract<55:48>(v5830)
  t454 = extract<47:40>(v5830)
  t455 = extract<39:32>(v5830)
  t456 = extract<31:24>(v5830)
  t457 = extract<23:16>(v5830)
  t458 = extract<15:8>(v5830)
  t459 = extract<31:0>(v5779)
  t460 = extract<63:56>(v5866)
  t461 = extract<55:48>(v5866)
  t462 = extract<47:40>(v5866)
  t463 = extract<39:32>(v5866)
  t464 = extract<31:24>(v5866)
  t465 = extract<23:16>(v5866)
  t466 = extract<15:8>(v5866)
  t467 = extract<63:56>(v5917)
  t468 = extract<55:48>(v5917)
  t469 = extract<47:40>(v5917)
  t470 = extract<39:32>(v5917)
  t471 = extract<31:24>(v5917)
  t472 = extract<23:16>(v5917)
  t473 = extract<15:8>(v5917)
  t474 = extract<63:56>(v5978)
  t475 = extract<55:48>(v5978)
  t476 = extract<47:40>(v5978)
  t477 = extract<39:32>(v5978)
  t478 = extract<31:24>(v5978)
  t479 = extract<23:16>(v5978)
  t480 = extract<15:8>(v5978)
  t481 = extract<7:0>(v6149)
  t482 = (0x2 * extract<7:0>(v6149))
  t483 = (0x3 * extract<7:0>(v6149))
  t484 = (0x4 * extract<7:0>(v6149))
  t485 = (0x5 * extract<7:0>(v6149))
  t486 = (0x6 * extract<7:0>(v6149))
  t487 = (0x7 * extract<7:0>(v6149))
  t488 = (0x8 * extract<7:0>(v6149))
  t489 = (0x9 * extract<7:0>(v6149))
  t490 = (0xa * extract<7:0>(v6149))
  t491 = (0xb * extract<7:0>(v6149))
  t492 = (0xc * extract<7:0>(v6149))
  t493 = (0xd * extract<7:0>(v6149))
  t494 = (0xe * extract<7:0>(v6149))
  t495 = (0xf * extract<7:0>(v6149))
  t496 = (0x10 * extract<7:0>(v6149))
  t497 = (0x11 * extract<7:0>(v6149))
  t498 = (0x12 * extract<7:0>(v6149))
  t499 = (0x13 * extract<7:0>(v6149))
  t500 = (0x14 * extract<7:0>(v6149))
  t501 = (0x15 * extract<7:0>(v6149))
  t502 = (0x16 * extract<7:0>(v6149))
  t503 = (0x17 * extract<7:0>(v6149))
  t504 = (0x18 * extract<7:0>(v6149))
  t505 = (0x19 * extract<7:0>(v6149))
  t506 = (0x1a * extract<7:0>(v6149))
  t507 = (0x1b * extract<7:0>(v6149))
  t508 = (0x1c * extract<7:0>(v6149))
  t509 = (0x1d * extract<7:0>(v6149))
  t510 = (0x1e * extract<7:0>(v6149))
  t511 = (0x1f * extract<7:0>(v6149))
  t512 = (0x20 * extract<7:0>(v6149))
  t513 = (0x21 * extract<7:0>(v6149))
  t514 = (0x22 * extract<7:0>(v6149))
  t515 = (0x23 * extract<7:0>(v6149))
  t516 = (0x24 * extract<7:0>(v6149))
  t517 = (0x25 * extract<7:0>(v6149))
  t518 = (0x26 * extract<7:0>(v6149))
  t519 = (0x27 * extract<7:0>(v6149))
  t520 = (0x28 * extract<7:0>(v6149))
  t521 = (0x29 * extract<7:0>(v6149))
  t522 = (0x2a * extract<7:0>(v6149))
  t523 = (0x2b * extract<7:0>(v6149))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e647f0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140728b04: mov rbp, rsp
    rbp = v2783;

    // 0x140728b0e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140728b16: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140728b1f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140728b28: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140728b37: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140728b3f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140728b4e: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x140728b68: mov rdi, rcx
    rdi = v2891;

    // 0x140728b7f: mov rcx, r8
    rcx = v2857;

    // 0x140728b95: imul rdx, rdi
    rdx = v2926;

    // 0x140728b99: mov r10, rdi
    r10 = v2893;

    // 0x140728ba9: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140728bb8: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140728bc0: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140728bcc: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140728bd8: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140728be7: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x140728bfa: mov rdx, r11
    rdx = v2904;

    // 0x140728c1a: imul rbx, r10
    rbx = v3052;

    // 0x140728c41: mov r11, rax
    r11 = v3094;

    // 0x140728c78: mov rsi, rcx
    rsi = v3151;

    // 0x140728c94: mov rcx, r15
    rcx = v3174;

    // 0x140728cb2: imul rdx, rsi
    rdx = v3194;

    // 0x140728ce3: imul rcx, r10
    rcx = v3267;

    // 0x140728cee: mov r8, r9
    r8 = v2970;

    // 0x140728cf8: mov rdi, r9
    rdi = v2970;

    // 0x140728d09: mov rax, rdi
    rax = v3329;

    // 0x140728d0f: mov rsi, rax
    rsi = v3340;

    // 0x140728d12: mov r9, rdx
    r9 = v3341;

    // 0x140728d15: add r9, rdi
    r9 = v3329;

    // 0x140728d20: add r9, rax
    r9 = v3359;

    // 0x140728d30: mov rdi, rax
    rdi = v3371;

    // 0x140728d37: sub rdi, rax
    rdi = v3380;

    // 0x140728d47: mov rcx, rax
    rcx = v3397;

    // 0x140728d4a: mov r10, rdx
    r10 = v3398;

    // 0x140728d4d: add r10, rdi
    r10 = v3387;

    // 0x140728d61: add rcx, rsi
    rcx = v3345;

    // 0x140728d94: mov rsi, rcx
    rsi = v3434;

    // 0x140728da1: mov rax, rcx
    rax = v3434;

    // 0x140728de7: mov rdx, rcx
    rdx = v3434;

    // 0x140728e3d: mov rax, rcx
    rax = v3773;

    // 0x140728e40: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3416;

    // 0x140728e61: imul rcx, qword ptr [rbp - 0x20]
    rcx = v3805;

    // 0x140728e73: mov r14, qword ptr [rbp - 0x40]
    r14 = v2872;

    // 0x140728e7a: mov rcx, r15
    rcx = v3174;

    // 0x140728e8d: mov r13, qword ptr [rbp - 0x28]
    r13 = v3151;

    // 0x140728e91: imul rdx, r13
    rdx = v3858;

    // 0x140728e95: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3094;

    // 0x140728eb0: mov rcx, r15
    rcx = v3174;

    // 0x140728ec3: imul rdx, r13
    rdx = v3922;

    // 0x140728ef1: imul rcx, r13
    rcx = v3980;

    // 0x140728f0c: mov r10, qword ptr [rbp - 0x18]
    r10 = v2818;

    // 0x140728f10: mov rdi, r10
    rdi = v4021;

    // 0x140728f13: xor rdi, rsi
    rdi = t1;

    // 0x140728f16: imul rdi, rsi
    rdi = t2;

    // 0x140728f1a: mov rcx, rdi
    rcx = v4032;

    // 0x140728f1d: shr rcx, 0x3c
    rcx = t3;

    // 0x140728f21: mov rdx, rdi
    rdx = v4032;

    // 0x140728f24: shr rdx, 0x20
    rdx = t4;

    // 0x140728f28: shr rdx, cl
    rdx = t5;

    // 0x140728f2b: xor rdx, rdi
    rdx = t6;

    // 0x140728f38: mov r9, r10
    r9 = v4021;

    // 0x140728f3b: xor r9, r8
    r9 = t7;

    // 0x140728f3e: imul r9, r8
    r9 = t8;

    // 0x140728f42: mov rcx, r9
    rcx = v4079;

    // 0x140728f45: shr rcx, 0x3c
    rcx = t9;

    // 0x140728f49: mov rdi, r9
    rdi = v4079;

    // 0x140728f4c: shr rdi, 0x20
    rdi = t10;

    // 0x140728f50: shr rdi, cl
    rdi = t11;

    // 0x140728f53: imul rdx, rsi
    rdx = t12;

    // 0x140728f57: xor rdi, r9
    rdi = t13;

    // 0x140728f5a: imul rdi, r8
    rdi = t14;

    // 0x140728f5e: xor rdi, rdx
    rdi = t15;

    // 0x140728f6b: mov r9, r10
    r9 = v4021;

    // 0x140728f6e: mov r11, r10
    r11 = v4021;

    // 0x140728f71: xor r9, r8
    r9 = t16;

    // 0x140728f74: imul r9, r8
    r9 = t17;

    // 0x140728f78: mov rcx, r9
    rcx = v4143;

    // 0x140728f7b: shr rcx, 0x3c
    rcx = t18;

    // 0x140728f7f: mov r10, r9
    r10 = v4143;

    // 0x140728f82: shr r10, 0x20
    r10 = t19;

    // 0x140728f86: shr r10, cl
    r10 = t20;

    // 0x140728f93: add rsi, rdi
    rsi = t21;

    // 0x140728f96: xor r10, r9
    r10 = t22;

    // 0x140728f99: imul r10, r8
    r10 = t23;

    // 0x140728f9d: xor r10, rdx
    r10 = t24;

    // 0x140728faa: xor r8, r10
    r8 = t25;

    // 0x140728fb7: mov r9, r11
    r9 = v4134;

    // 0x140728fba: xor r9, rdi
    r9 = t26;

    // 0x140728fbd: imul r9, rdi
    r9 = t27;

    // 0x140728fc1: mov rcx, r9
    rcx = v4220;

    // 0x140728fc4: shr rcx, 0x3c
    rcx = t28;

    // 0x140728fc8: mov r10, r9
    r10 = v4220;

    // 0x140728fcb: shr r10, 0x20
    r10 = t29;

    // 0x140728fcf: shr r10, cl
    r10 = t30;

    // 0x140728fd2: xor r10, r9
    r10 = t31;

    // 0x140728fd5: imul r10, rdi
    r10 = t32;

    // 0x140728fd9: xor r10, rdx
    r10 = t33;

    // 0x140728fe6: xor rcx, r10
    rcx = t34;

    // 0x140728feb: or rcx, r8
    rcx = t35;

    // 0x140728fee: sete dil
    rdi = t36;

    // 0x140728ffc: mov r9, r11
    r9 = v4134;

    // 0x140728fff: xor r9, r8
    r9 = t37;

    // 0x140729002: imul r9, r8
    r9 = t38;

    // 0x140729006: mov rcx, r9
    rcx = v4303;

    // 0x140729009: shr rcx, 0x3c
    rcx = t39;

    // 0x14072900d: mov r11, r9
    r11 = v4303;

    // 0x140729010: shr r11, 0x20
    r11 = t40;

    // 0x140729014: shr r11, cl
    r11 = t41;

    // 0x140729021: mov r10, qword ptr [rbp - 0x10]
    r10 = v3295;

    // 0x140729029: xor r11, r9
    r11 = t42;

    // 0x14072902c: imul r11, r8
    r11 = t43;

    // 0x140729030: xor r11, rdx
    r11 = t44;

    // 0x140729042: sete bl
    rbx = t45;

    // 0x14072904f: mov r9, qword ptr [rbp - 0x48]
    r9 = v2972;

    // 0x140729053: mov r8, r9
    r8 = v4386;

    // 0x140729056: xor r8, rax
    r8 = t46;

    // 0x140729059: imul r8, rax
    r8 = t47;

    // 0x14072905d: mov rcx, r8
    rcx = v4397;

    // 0x140729060: shr rcx, 0x3c
    rcx = t48;

    // 0x140729064: mov rdx, r8
    rdx = v4397;

    // 0x140729067: shr rdx, 0x20
    rdx = t49;

    // 0x14072906b: shr rdx, cl
    rdx = t50;

    // 0x14072906e: and ebx, edi
    rbx = t51;

    // 0x140729070: imul rbx, rsi
    rbx = t52;

    // 0x140729074: xor rdx, r8
    rdx = t53;

    // 0x140729077: imul rdx, rax
    rdx = t54;

    // 0x14072907b: mov rsi, r9
    rsi = v4386;

    // 0x140729088: xor rsi, rdi
    rsi = t55;

    // 0x14072908b: imul rsi, rdi
    rsi = t56;

    // 0x14072908f: mov rcx, rsi
    rcx = v4460;

    // 0x140729092: shr rcx, 0x3c
    rcx = t57;

    // 0x140729096: mov rax, rsi
    rax = v4460;

    // 0x140729099: shr rax, 0x20
    rax = t58;

    // 0x14072909d: shr rax, cl
    rax = t59;

    // 0x1407290a0: xor rax, rsi
    rax = t60;

    // 0x1407290a3: imul rax, rdi
    rax = t61;

    // 0x1407290a7: xor rdx, rax
    rdx = t62;

    // 0x1407290aa: mov rsi, r9
    rsi = v4386;

    // 0x1407290b7: xor rsi, rdi
    rsi = t63;

    // 0x1407290ba: imul rsi, rdi
    rsi = t64;

    // 0x1407290be: mov rcx, rsi
    rcx = v4518;

    // 0x1407290c1: shr rcx, 0x3c
    rcx = t65;

    // 0x1407290c5: mov r8, rsi
    r8 = v4518;

    // 0x1407290c8: shr r8, 0x20
    r8 = t66;

    // 0x1407290cc: shr r8, cl
    r8 = t67;

    // 0x1407290d9: xor rcx, rdx
    rcx = t68;

    // 0x1407290dc: mov rdx, rcx
    rdx = v4549;

    // 0x1407290e3: xor r8, rsi
    r8 = t69;

    // 0x1407290e6: imul r8, rdi
    r8 = t70;

    // 0x1407290ea: xor r8, rax
    r8 = t71;

    // 0x1407290f7: xor rsi, r8
    rsi = t72;

    // 0x140729115: sub r8, rbx
    r8 = t73;

    // 0x140729118: add r8, 0x7013c
    r8 = t74;

    // 0x14072911f: imul r8, rcx
    r8 = v4637;

    // 0x140729123: mov rcx, rdx
    rcx = v4556;

    // 0x140729126: or rcx, rsi
    rcx = t75;

    // 0x140729129: sete dl
    rdx = t76;

    // 0x14072912c: mov rdi, r9
    rdi = v4386;

    // 0x140729139: xor rdi, rsi
    rdi = t77;

    // 0x14072913c: imul rdi, rsi
    rdi = t78;

    // 0x140729140: mov rcx, rdi
    rcx = v4671;

    // 0x140729143: shr rcx, 0x3c
    rcx = t79;

    // 0x140729147: mov r12, rdi
    r12 = v4671;

    // 0x14072914a: shr r12, 0x20
    r12 = t80;

    // 0x14072914e: shr r12, cl
    r12 = t81;

    // 0x140729151: xor r12, rdi
    r12 = t82;

    // 0x140729154: imul r12, rsi
    r12 = t83;

    // 0x140729158: and r13b, dl
    r13 = t84;

    // 0x14072915b: xor r12, rax
    r12 = t85;

    // 0x14072916a: xor rdx, r12
    rdx = t86;

    // 0x140729171: sete cl
    rcx = t87;

    // 0x140729174: mov rsi, rcx
    rsi = v4752;

    // 0x140729177: mov rdx, r9
    rdx = v4386;

    // 0x140729184: xor rdx, rdi
    rdx = t88;

    // 0x140729187: imul rdx, rdi
    rdx = t89;

    // 0x14072918b: mov rcx, rdx
    rcx = v4767;

    // 0x14072918e: shr rcx, 0x3c
    rcx = t90;

    // 0x140729192: mov r12, rdx
    r12 = v4767;

    // 0x140729195: shr r12, 0x20
    r12 = t91;

    // 0x140729199: shr r12, cl
    r12 = t92;

    // 0x14072919c: movzx ecx, r13b
    rcx = t93;

    // 0x1407291a0: and esi, ecx
    rsi = t94;

    // 0x1407291a6: xor r12, rdx
    r12 = t95;

    // 0x1407291a9: imul r12, rdi
    r12 = t96;

    // 0x1407291ad: xor r12, rax
    r12 = t97;

    // 0x1407291b0: mov rax, qword ptr [rbp - 0x60]
    rax = v2805;

    // 0x1407291b4: add rax, rbx
    rax = t98;

    // 0x1407291bb: add rbx, r8
    rbx = t99;

    // 0x1407291be: sub r12, rbx
    r12 = t100;

    // 0x1407291cb: add r11, r12
    r11 = t101;

    // 0x1407291ce: imul r11, rsi
    r11 = t102;

    // 0x1407291dc: mov r9, qword ptr [rbp - 0x58]
    r9 = v2985;

    // 0x1407291e0: mov r12, r9
    r12 = v4890;

    // 0x1407291e3: xor r12, rdx
    r12 = t103;

    // 0x1407291e6: imul r12, rdx
    r12 = t104;

    // 0x1407291ea: mov rcx, r12
    rcx = v4901;

    // 0x1407291ed: shr rcx, 0x3c
    rcx = t105;

    // 0x1407291f1: mov rsi, r12
    rsi = v4901;

    // 0x1407291f4: shr rsi, 0x20
    rsi = t106;

    // 0x1407291f8: shr rsi, cl
    rsi = t107;

    // 0x140729205: sub r10, rbx
    r10 = t108;

    // 0x140729208: sub r10, r11
    r10 = t109;

    // 0x14072920b: xor rsi, r12
    rsi = t110;

    // 0x14072920e: imul rsi, rdx
    rsi = t111;

    // 0x14072921c: mov r13, r9
    r13 = v4890;

    // 0x14072921f: xor r13, r12
    r13 = t112;

    // 0x140729222: imul r13, r12
    r13 = t113;

    // 0x140729226: mov rcx, r13
    rcx = v4970;

    // 0x140729229: shr rcx, 0x3c
    rcx = t114;

    // 0x14072922d: mov rdx, r13
    rdx = v4970;

    // 0x140729230: shr rdx, 0x20
    rdx = t115;

    // 0x140729234: shr rdx, cl
    rdx = t116;

    // 0x140729237: xor rdx, r13
    rdx = t117;

    // 0x14072923a: imul rdx, r12
    rdx = t118;

    // 0x14072923e: xor rdx, rsi
    rdx = t119;

    // 0x14072924b: mov rax, r9
    rax = v4890;

    // 0x14072924e: xor rax, r12
    rax = t120;

    // 0x140729251: imul rax, r12
    rax = t121;

    // 0x140729255: mov rcx, rax
    rcx = v5028;

    // 0x140729258: shr rcx, 0x3c
    rcx = t122;

    // 0x14072925c: mov r13, rax
    r13 = v5028;

    // 0x14072925f: shr r13, 0x20
    r13 = t123;

    // 0x140729263: shr r13, cl
    r13 = t124;

    // 0x140729270: xor rcx, rdx
    rcx = t125;

    // 0x140729273: xor r13, rax
    r13 = t126;

    // 0x140729276: imul r13, r12
    r13 = t127;

    // 0x14072927a: xor r13, rsi
    r13 = t128;

    // 0x140729287: xor rax, r13
    rax = t129;

    // 0x14072928d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2938;

    // 0x140729298: imul r10, r15
    r10 = v4940;

    // 0x1407292a0: or rax, rcx
    rax = t130;

    // 0x1407292a3: sete r12b
    r12 = t131;

    // 0x1407292b1: mov r13, r9
    r13 = v4890;

    // 0x1407292b4: xor r13, rax
    r13 = t132;

    // 0x1407292b7: imul r13, rax
    r13 = t133;

    // 0x1407292bb: mov rcx, r13
    rcx = v5141;

    // 0x1407292be: shr rcx, 0x3c
    rcx = t134;

    // 0x1407292c2: mov rdx, r13
    rdx = v5141;

    // 0x1407292c5: shr rdx, 0x20
    rdx = t135;

    // 0x1407292c9: shr rdx, cl
    rdx = t136;

    // 0x1407292cc: and r12b, dil
    r12 = t137;

    // 0x1407292cf: xor rdx, r13
    rdx = t138;

    // 0x1407292d2: imul rdx, rax
    rdx = t139;

    // 0x1407292d6: xor rdx, rsi
    rdx = t140;

    // 0x1407292e9: sete r13b
    r13 = t141;

    // 0x1407292f7: mov rdx, r9
    rdx = v4890;

    // 0x1407292fa: xor rdx, rdi
    rdx = t142;

    // 0x1407292fd: imul rdx, rdi
    rdx = t143;

    // 0x140729301: mov rcx, rdx
    rcx = v5225;

    // 0x140729304: shr rcx, 0x3c
    rcx = t144;

    // 0x140729308: mov rax, rdx
    rax = v5225;

    // 0x14072930b: shr rax, 0x20
    rax = t145;

    // 0x14072930f: shr rax, cl
    rax = t146;

    // 0x140729312: movzx ecx, r12b
    rcx = t147;

    // 0x140729316: and r13d, ecx
    r13 = t148;

    // 0x140729319: xor rax, rdx
    rax = t149;

    // 0x14072931c: imul rax, rdi
    rax = t150;

    // 0x140729320: xor rax, rsi
    rax = t151;

    // 0x140729323: mov rcx, rax
    rcx = v5277;

    // 0x140729326: sub rcx, rbx
    rcx = t152;

    // 0x140729329: sub rcx, r11
    rcx = t153;

    // 0x14072932c: sub rcx, r10
    rcx = t154;

    // 0x140729339: add rdx, rcx
    rdx = t155;

    // 0x14072933c: add r8, qword ptr [rbp - 0x10]
    r8 = t156;

    // 0x140729340: add r8, r11
    r8 = t157;

    // 0x140729343: add r8, r10
    r8 = t158;

    // 0x140729350: add rcx, r8
    rcx = t159;

    // 0x140729353: imul rdx, r13
    rdx = t160;

    // 0x140729357: add rcx, rdx
    rcx = t161;

    // 0x14072935a: mov r8, rcx
    r8 = v5358;

    // 0x14072936e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2818;

    // 0x140729372: sub rdx, rcx
    rdx = t162;

    // 0x14072937f: add r10, rdx
    r10 = t163;

    // 0x140729382: mov rdx, r13
    rdx = v5259;

    // 0x140729385: or rdx, r15
    rdx = t164;

    // 0x140729388: imul r10, rdx
    r10 = t165;

    // 0x14072938c: add r10, rcx
    r10 = t166;

    // 0x14072938f: mov r12d, r9d
    r12 = t167;

    // 0x140729392: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2831;

    // 0x140729396: sub r12, rcx
    r12 = t168;

    // 0x140729399: imul r12, rdx
    r12 = t169;

    // 0x14072939d: add r12, rcx
    r12 = t170;

    // 0x1407293a0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4734;

    // 0x1407293a4: or rsi, qword ptr [rbp - 0x70]
    rsi = t171;

    // 0x1407293a8: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2844;

    // 0x1407293af: mov r9, r15
    r9 = v5463;

    // 0x1407293b2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3011;

    // 0x1407293b9: sub r9, rcx
    r9 = t172;

    // 0x1407293c8: or rsi, qword ptr [rbp - 0x80]
    rsi = t173;

    // 0x1407293d6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3882;

    // 0x1407293ec: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3942;

    // 0x140729401: mov r11, qword ptr [rbp - 0x90]
    r11 = v4000;

    // 0x140729410: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x140729422: setne r10b
    r10 = t174;

    // 0x140729426: or r10b, r14b
    r10 = t174;

    // 0x140729429: and r10b, bl
    r10 = t175;

    // 0x14072942c: movzx r10d, r10b
    r10 = t176;

    // 0x140729430: or r10, rdx
    r10 = t177;

    // 0x140729433: imul r10, r9
    r10 = t178;

    // 0x140729437: add r10, rcx
    r10 = t179;

    // 0x140729441: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4801;

    // 0x140729445: or rsi, qword ptr [rbp - 0x88]
    rsi = t180;

    // 0x14072944c: mov r10, rsi
    r10 = v5624;

    // 0x14072944f: or r10, rdx
    r10 = t181;

    // 0x140729452: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3202;

    // 0x140729459: imul r9, r10
    r9 = t182;

    // 0x14072945d: add r9, qword ptr [rbp - 0x50]
    r9 = t183;

    // 0x140729468: mov r9, r15
    r9 = v5463;

    // 0x14072946b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2957;

    // 0x140729472: sub r9, rcx
    r9 = t184;

    // 0x140729475: imul r9, rdx
    r9 = t185;

    // 0x140729479: add r9, rcx
    r9 = t186;

    // 0x140729491: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2970;

    // 0x14072949c: mov r14, rsi
    r14 = v5624;

    // 0x1407294b5: add r12, rbx
    r12 = v5706;

    // 0x1407294c0: add r14, r15
    r14 = v5732;

    // 0x1407294c3: add r14, qword ptr [rbp - 0xa0]
    r14 = v3773;

    // 0x1407294ca: imul r14, rdx
    r14 = t187;

    // 0x1407294ce: add r14, r12
    r14 = v5756;

    // 0x1407294d8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2972;

    // 0x1407294dc: mov r9, rcx
    r9 = v5779;

    // 0x1407294df: mov r8, qword ptr [rbp - 0x38]
    r8 = v5501;

    // 0x1407294e3: sub r9, r8
    r9 = v5781;

    // 0x1407294e6: imul r9, r10
    r9 = t188;

    // 0x1407294ea: add r9, r8
    r9 = v5793;

    // 0x1407294f4: mov r8, qword ptr [rbp - 0x58]
    r8 = v2985;

    // 0x1407294f8: sub r8, rdi
    r8 = v5816;

    // 0x1407294fb: imul r8, r10
    r8 = t189;

    // 0x1407294ff: add r8, rdi
    r8 = v5826;

    // 0x140729509: mov edi, ecx
    rdi = t190;

    // 0x14072950b: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2998;

    // 0x140729512: sub rdi, r8
    rdi = t191;

    // 0x140729515: imul rdi, rdx
    rdi = t192;

    // 0x140729519: add rdi, r8
    rdi = t193;

    // 0x140729523: add rax, qword ptr [rbp - 0x60]
    rax = t194;

    // 0x140729527: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5524;

    // 0x14072952b: sub rax, rcx
    rax = v5885;

    // 0x140729538: add rdx, rax
    rdx = t195;

    // 0x14072953b: imul rdx, r13
    rdx = t196;

    // 0x14072953f: add rdx, rcx
    rdx = v5913;

    // 0x140729575: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2859;

    // 0x14072957f: add rax, qword ptr [rbp - 0x10]
    rax = t197;

    // 0x140729594: imul rax, rsi
    rax = t198;

    // 0x1407295a2: imul rsi, rcx
    rsi = t199;

    // 0x1407295b0: add rdx, rsi
    rdx = t200;

    // 0x1407295b3: imul rdx, qword ptr [rbp - 0x68]
    rdx = v6011;

    // 0x1407295b8: sub rsi, rdx
    rsi = t201;

    // 0x1407295bb: mov rcx, rsi
    rcx = v6023;

    // 0x1407295c8: add rsi, rcx
    rsi = t202;

    // 0x1407295cb: imul rsi, r13
    rsi = t203;

    // 0x1407295cf: add rax, rdi
    rax = t204;

    // 0x1407295d2: add rax, rdx
    rax = t205;

    // 0x1407295d5: add rax, rsi
    rax = t206;

    // 0x1407295e2: add rdx, rax
    rdx = t207;

    // 0x1407295e5: add rdx, qword ptr [rbp - 0x20]
    rdx = t208;

    // 0x1407295e9: mov r12, r11
    r12 = v5537;

    // 0x1407295f3: pop rbp
    rbp = v2057;

    // 0x14041027b: mov rsp, r12
    rsp = v6089;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5421;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5446;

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
    rsi = v5603;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5681;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5760;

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
    rbx = v5797;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5830;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5866;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041028b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t209;
    *(uint8_t*)0x7fff001fee4e = t210;
    *(uint8_t*)0x7fff001fee4d = t211;
    *(uint8_t*)0x7fff001fee4c = t212;
    *(uint8_t*)0x7fff001fee4b = t213;
    *(uint8_t*)0x7fff001fee4a = t214;
    *(uint8_t*)0x7fff001fee49 = t215;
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
    *(uint8_t*)0x7fff001fee77 = t216;
    *(uint8_t*)0x7fff001fee76 = t217;
    *(uint8_t*)0x7fff001fee75 = t218;
    *(uint8_t*)0x7fff001fee74 = t219;
    *(uint8_t*)0x7fff001fee73 = t220;
    *(uint8_t*)0x7fff001fee72 = t221;
    *(uint8_t*)0x7fff001fee71 = t222;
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
    *(uint8_t*)0x7fff001fee97 = t223;
    *(uint8_t*)0x7fff001fee96 = t224;
    *(uint8_t*)0x7fff001fee95 = t225;
    *(uint8_t*)0x7fff001fee94 = t226;
    *(uint8_t*)0x7fff001fee93 = t227;
    *(uint8_t*)0x7fff001fee92 = t228;
    *(uint8_t*)0x7fff001fee91 = t229;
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
    *(uint8_t*)0x7fff001feecf = t230;
    *(uint8_t*)0x7fff001feece = t231;
    *(uint8_t*)0x7fff001feecd = t232;
    *(uint8_t*)0x7fff001feecc = t233;
    *(uint8_t*)0x7fff001feecb = t234;
    *(uint8_t*)0x7fff001feeca = t235;
    *(uint8_t*)0x7fff001feec9 = t236;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t237;
    *(uint8_t*)0x7fff001fee26 = t238;
    *(uint8_t*)0x7fff001fee25 = t239;
    *(uint8_t*)0x7fff001fee24 = t240;
    *(uint8_t*)0x7fff001fee23 = t241;
    *(uint8_t*)0x7fff001fee22 = t242;
    *(uint8_t*)0x7fff001fee21 = t243;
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
    *(uint8_t*)0x7fff001fef2f = t244;
    *(uint8_t*)0x7fff001fef2e = t245;
    *(uint8_t*)0x7fff001fef2d = t246;
    *(uint8_t*)0x7fff001fef2c = t247;
    *(uint8_t*)0x7fff001fef2b = t248;
    *(uint8_t*)0x7fff001fef2a = t249;
    *(uint8_t*)0x7fff001fef29 = t250;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t251;
    *(uint8_t*)0x7fff001fef3e = t252;
    *(uint8_t*)0x7fff001fef3d = t253;
    *(uint8_t*)0x7fff001fef3c = t254;
    *(uint8_t*)0x7fff001fef3b = t255;
    *(uint8_t*)0x7fff001fef3a = t256;
    *(uint8_t*)0x7fff001fef39 = t257;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t258;
    *(uint8_t*)0x7fff001fef46 = t259;
    *(uint8_t*)0x7fff001fef45 = t260;
    *(uint8_t*)0x7fff001fef44 = t261;
    *(uint8_t*)0x7fff001fef43 = t262;
    *(uint8_t*)0x7fff001fef42 = t263;
    *(uint8_t*)0x7fff001fef41 = t264;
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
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
    *(uint8_t*)0x7fff001fef97 = t272;
    *(uint8_t*)0x7fff001fef96 = t273;
    *(uint8_t*)0x7fff001fef95 = t274;
    *(uint8_t*)0x7fff001fef94 = t275;
    *(uint8_t*)0x7fff001fef93 = t276;
    *(uint8_t*)0x7fff001fef92 = t277;
    *(uint8_t*)0x7fff001fef91 = t278;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t279;
    *(uint8_t*)0x7fff001fef9e = t280;
    *(uint8_t*)0x7fff001fef9d = t281;
    *(uint8_t*)0x7fff001fef9c = t282;
    *(uint8_t*)0x7fff001fef9b = t283;
    *(uint8_t*)0x7fff001fef9a = t284;
    *(uint8_t*)0x7fff001fef99 = t285;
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
    *(uint8_t*)0x7fff001fefb7 = t286;
    *(uint8_t*)0x7fff001fefb6 = t287;
    *(uint8_t*)0x7fff001fefb5 = t288;
    *(uint8_t*)0x7fff001fefb4 = t289;
    *(uint8_t*)0x7fff001fefb3 = t290;
    *(uint8_t*)0x7fff001fefb2 = t291;
    *(uint8_t*)0x7fff001fefb1 = t292;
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

    // 0x1404836e0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e64801: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e6480f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141e64824: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140728b03: push rbp
    *(uint8_t*)0x7fff001fee37 = t265;
    *(uint8_t*)0x7fff001fee36 = t266;
    *(uint8_t*)0x7fff001fee35 = t267;
    *(uint8_t*)0x7fff001fee34 = t268;
    *(uint8_t*)0x7fff001fee33 = t269;
    *(uint8_t*)0x7fff001fee32 = t270;
    *(uint8_t*)0x7fff001fee31 = t271;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140728b12: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xeb;
    *(uint8_t*)0x7fff001fedd6 = 0x49;
    *(uint8_t*)0x7fff001fedd5 = 0x71;
    *(uint8_t*)0x7fff001fedd4 = 0x42;
    *(uint8_t*)0x7fff001fedd3 = 0xae;
    *(uint8_t*)0x7fff001fedd2 = 0x5;
    *(uint8_t*)0x7fff001fedd1 = 0xf3;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x140728b1b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t293;
    *(uint8_t*)0x7fff001fee1e = t294;
    *(uint8_t*)0x7fff001fee1d = t295;
    *(uint8_t*)0x7fff001fee1c = t296;
    *(uint8_t*)0x7fff001fee1b = t297;
    *(uint8_t*)0x7fff001fee1a = t298;
    *(uint8_t*)0x7fff001fee19 = t299;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x140728b24: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t300;
    *(uint8_t*)0x7fff001fedfe = t301;
    *(uint8_t*)0x7fff001fedfd = t302;
    *(uint8_t*)0x7fff001fedfc = t303;
    *(uint8_t*)0x7fff001fedfb = t304;
    *(uint8_t*)0x7fff001fedfa = t305;
    *(uint8_t*)0x7fff001fedf9 = t306;
    *(uint64_t*)0x7fff001fedf8 = v2831;

    // 0x140728b30: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t307;
    *(uint8_t*)0x7fff001fed6e = t308;
    *(uint8_t*)0x7fff001fed6d = t309;
    *(uint8_t*)0x7fff001fed6c = t310;
    *(uint8_t*)0x7fff001fed6b = t311;
    *(uint8_t*)0x7fff001fed6a = t312;
    *(uint8_t*)0x7fff001fed69 = t313;
    *(uint64_t*)0x7fff001fed68 = v2844;

    // 0x140728b47: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v2859;

    // 0x140728b62: cmp r13, rax
    *(bytes<0>*)<sym> = 0x11864857283ad476;

    // 0x140728bb1: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t314;
    *(uint8_t*)0x7fff001fed66 = t315;
    *(uint8_t*)0x7fff001fed65 = t316;
    *(uint8_t*)0x7fff001fed64 = t317;
    *(uint8_t*)0x7fff001fed63 = t318;
    *(uint8_t*)0x7fff001fed62 = t319;
    *(uint8_t*)0x7fff001fed61 = t320;
    *(uint64_t*)0x7fff001fed60 = v2957;

    // 0x140728bc8: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t321;
    *(uint8_t*)0x7fff001fedee = t322;
    *(uint8_t*)0x7fff001feded = t323;
    *(uint8_t*)0x7fff001fedec = t324;
    *(uint8_t*)0x7fff001fedeb = t325;
    *(uint8_t*)0x7fff001fedea = t326;
    *(uint8_t*)0x7fff001fede9 = t327;
    *(uint64_t*)0x7fff001fede8 = v2972;

    // 0x140728bd4: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t328;
    *(uint8_t*)0x7fff001fedde = t329;
    *(uint8_t*)0x7fff001feddd = t330;
    *(uint8_t*)0x7fff001feddc = t331;
    *(uint8_t*)0x7fff001feddb = t332;
    *(uint8_t*)0x7fff001fedda = t333;
    *(uint8_t*)0x7fff001fedd9 = t334;
    *(uint64_t*)0x7fff001fedd8 = v2985;

    // 0x140728be0: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t335;
    *(uint8_t*)0x7fff001fed5e = t336;
    *(uint8_t*)0x7fff001fed5d = t337;
    *(uint8_t*)0x7fff001fed5c = t338;
    *(uint8_t*)0x7fff001fed5b = t339;
    *(uint8_t*)0x7fff001fed5a = t340;
    *(uint8_t*)0x7fff001fed59 = t341;
    *(uint64_t*)0x7fff001fed58 = v2998;

    // 0x140728bef: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x7f;
    *(uint8_t*)0x7fff001fed76 = 0x6a;
    *(uint8_t*)0x7fff001fed75 = 0x87;
    *(uint8_t*)0x7fff001fed74 = 0x37;
    *(uint8_t*)0x7fff001fed73 = 0xf7;
    *(uint8_t*)0x7fff001fed72 = 0xc6;
    *(uint8_t*)0x7fff001fed71 = 0x33;
    *(uint64_t*)0x7fff001fed70 = v3011;

    // 0x140728bf6: mov dword ptr [rdx + r11], eax
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x4;
    *(uint32_t*)0x7fff001ff028 = 0x4;

    // 0x140728c1e: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2938;

    // 0x140728c44: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x3e;
    *(uint8_t*)0x7fff001fede6 = 0xcd;
    *(uint8_t*)0x7fff001fede5 = 0x4f;
    *(uint8_t*)0x7fff001fede4 = 0xfc;
    *(uint8_t*)0x7fff001fede3 = 0x3;
    *(uint8_t*)0x7fff001fede2 = 0x7c;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v3094;

    // 0x140728c5f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7cefed7f503f62ff;

    // 0x140728c62: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140728c72: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7cefed7f503f6300;

    // 0x140728c7b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3151;

    // 0x140728cab: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xc1;
    *(uint8_t*)0x7fff001fed7e = 0x33;
    *(uint8_t*)0x7fff001fed7d = 0x30;
    *(uint8_t*)0x7fff001fed7c = 0x2;
    *(uint8_t*)0x7fff001fed7b = 0xfc;
    *(uint8_t*)0x7fff001fed7a = 0xa3;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3202;

    // 0x140728cc3: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0xfb;
    *(uint8_t*)0x7fff001fedf6 = 0x75;
    *(uint8_t*)0x7fff001fedf5 = 0x22;
    *(uint8_t*)0x7fff001fedf4 = 0x8c;
    *(uint8_t*)0x7fff001fedf3 = 0xdd;
    *(uint8_t*)0x7fff001fedf2 = 0xd8;
    *(uint8_t*)0x7fff001fedf1 = 0x9c;
    *(uint64_t*)0x7fff001fedf0 = v2872;

    // 0x140728cea: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3295;

    // 0x140728cf1: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2970;

    // 0x140728d5d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3416;

    // 0x140728dad: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140728db7: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140728dc5: mov dword ptr [rbx + r13], r14d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x140728dc9: cmp edx, edi
    *(bytes<0>*)<sym> = 0x639215b4;

    // 0x140728df2: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140728dfc: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140728e11: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x7713db47;

    // 0x140728e36: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x7b;
    *(uint8_t*)0x7fff001fed96 = 0x89;
    *(uint8_t*)0x7fff001fed95 = 0xed;
    *(uint8_t*)0x7fff001fed94 = 0xa3;
    *(uint8_t*)0x7fff001fed93 = 0xe3;
    *(uint8_t*)0x7fff001fed92 = 0x92;
    *(uint8_t*)0x7fff001fed91 = 0x15;
    *(uint64_t*)0x7fff001fed90 = v3773;

    // 0x140728e9f: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x52;
    *(uint8_t*)0x7fff001fee06 = 0xb7;
    *(uint8_t*)0x7fff001fee05 = 0xb9;
    *(uint8_t*)0x7fff001fee04 = 0xba;
    *(uint8_t*)0x7fff001fee03 = 0x69;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0x21;
    *(uint64_t*)0x7fff001fee00 = v3882;

    // 0x140728ecd: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xa4;
    *(uint8_t*)0x7fff001fed9e = 0x1a;
    *(uint8_t*)0x7fff001fed9d = 0x4b;
    *(uint8_t*)0x7fff001fed9c = 0xc4;
    *(uint8_t*)0x7fff001fed9b = 0x1;
    *(uint8_t*)0x7fff001fed9a = 0xd1;
    *(uint8_t*)0x7fff001fed99 = 0x86;
    *(uint64_t*)0x7fff001fed98 = v3942;

    // 0x140728efb: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xd9;
    *(uint8_t*)0x7fff001feda6 = 0x5b;
    *(uint8_t*)0x7fff001feda5 = 0x1e;
    *(uint8_t*)0x7fff001feda4 = 0x99;
    *(uint8_t*)0x7fff001feda3 = 0xba;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v4000;

    // 0x140729025: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001ff00f = 0x7b;
    *(uint8_t*)0x7fff001ff00e = 0x89;
    *(uint8_t*)0x7fff001ff00d = 0xed;
    *(uint8_t*)0x7fff001ff00c = 0xa3;
    *(uint8_t*)0x7fff001ff00b = 0xe3;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x15;
    *(uint64_t*)0x7fff001ff008 = v3827;

    // 0x14072903f: cmp r11, rax
    *(bytes<0>*)<sym> = t342;

    // 0x14072906e: and ebx, edi
    *(bytes<0>*)<sym> = t343;

    // 0x1407290df: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t344;
    *(uint8_t*)0x7fff001fedb6 = t345;
    *(uint8_t*)0x7fff001fedb5 = t346;
    *(uint8_t*)0x7fff001fedb4 = t347;
    *(uint8_t*)0x7fff001fedb3 = t348;
    *(uint8_t*)0x7fff001fedb2 = t349;
    *(uint8_t*)0x7fff001fedb1 = t350;
    *(uint64_t*)0x7fff001fedb0 = v4549;

    // 0x1407290fa: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t351;
    *(uint8_t*)0x7fff001fedc6 = t352;
    *(uint8_t*)0x7fff001fedc5 = t353;
    *(uint8_t*)0x7fff001fedc4 = t354;
    *(uint8_t*)0x7fff001fedc3 = t355;
    *(uint8_t*)0x7fff001fedc2 = t356;
    *(uint8_t*)0x7fff001fedc1 = t357;
    *(uint64_t*)0x7fff001fedc0 = v4589;

    // 0x140729104: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4609;

    // 0x14072916d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t358;
    *(uint8_t*)0x7fff001fee0e = t359;
    *(uint8_t*)0x7fff001fee0d = t360;
    *(uint8_t*)0x7fff001fee0c = t361;
    *(uint8_t*)0x7fff001fee0b = t362;
    *(uint8_t*)0x7fff001fee0a = t363;
    *(uint8_t*)0x7fff001fee09 = t364;
    *(uint64_t*)0x7fff001fee08 = v4734;

    // 0x14072919c: movzx ecx, r13b
    *(bytes<0>*)<sym> = t365;
    *(bytes<0>*)<sym> = t366;

    // 0x1407291a0: and esi, ecx
    *(bytes<0>*)<sym> = t367;

    // 0x1407291a2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t368;
    *(uint8_t*)0x7fff001fedbe = t369;
    *(uint8_t*)0x7fff001fedbd = t370;
    *(uint8_t*)0x7fff001fedbc = t371;
    *(uint8_t*)0x7fff001fedbb = t372;
    *(uint8_t*)0x7fff001fedba = t373;
    *(uint8_t*)0x7fff001fedb9 = t374;
    *(uint64_t*)0x7fff001fedb8 = v4801;

    // 0x1407291b7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t375;
    *(uint8_t*)0x7fff001fee26 = t376;
    *(uint8_t*)0x7fff001fee25 = t377;
    *(uint8_t*)0x7fff001fee24 = t378;
    *(uint8_t*)0x7fff001fee23 = t379;
    *(uint8_t*)0x7fff001fee22 = t380;
    *(uint8_t*)0x7fff001fee21 = t381;
    *(uint64_t*)0x7fff001fee20 = v4839;

    // 0x14072929c: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5104;

    // 0x1407292e6: cmp rdx, rax
    *(bytes<0>*)<sym> = t382;

    // 0x140729312: movzx ecx, r12b
    *(bytes<0>*)<sym> = t383;
    *(bytes<0>*)<sym> = t384;

    // 0x140729316: and r13d, ecx
    *(bytes<0>*)<sym> = t385;

    // 0x14072935d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t386;
    *(uint8_t*)0x7fff001fee16 = t387;
    *(uint8_t*)0x7fff001fee15 = t388;
    *(uint8_t*)0x7fff001fee14 = t389;
    *(uint8_t*)0x7fff001fee13 = t390;
    *(uint8_t*)0x7fff001fee12 = t391;
    *(uint8_t*)0x7fff001fee11 = t392;
    *(uint64_t*)0x7fff001fee10 = v5358;

    // 0x14072938f: mov r12d, r9d
    *(bytes<0>*)<sym> = t393;

    // 0x1407293de: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5501;

    // 0x14072940c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5524;

    // 0x140729417: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001fee47 = t394;
    *(uint8_t*)0x7fff001fee46 = t395;
    *(uint8_t*)0x7fff001fee45 = t396;
    *(uint8_t*)0x7fff001fee44 = t397;
    *(uint8_t*)0x7fff001fee43 = t398;
    *(uint8_t*)0x7fff001fee42 = t399;
    *(uint8_t*)0x7fff001fee41 = t400;
    *(uint64_t*)0x7fff001fee40 = v5366;

    // 0x14072941a: mov qword ptr [r11 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t401;
    *(uint8_t*)0x7fff001fee4e = t402;
    *(uint8_t*)0x7fff001fee4d = t403;
    *(uint8_t*)0x7fff001fee4c = t404;
    *(uint8_t*)0x7fff001fee4b = t405;
    *(uint8_t*)0x7fff001fee4a = t406;
    *(uint8_t*)0x7fff001fee49 = t407;
    *(uint64_t*)0x7fff001fee48 = v5421;

    // 0x14072941e: mov qword ptr [r11 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t408;
    *(uint8_t*)0x7fff001fee76 = t409;
    *(uint8_t*)0x7fff001fee75 = t410;
    *(uint8_t*)0x7fff001fee74 = t411;
    *(uint8_t*)0x7fff001fee73 = t412;
    *(uint8_t*)0x7fff001fee72 = t413;
    *(uint8_t*)0x7fff001fee71 = t414;
    *(uint64_t*)0x7fff001fee70 = v5446;

    // 0x14072942c: movzx r10d, r10b
    *(bytes<0>*)<sym> = t415;
    *(bytes<0>*)<sym> = t416;

    // 0x14072943a: mov qword ptr [r11 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t417;
    *(uint8_t*)0x7fff001feece = t418;
    *(uint8_t*)0x7fff001feecd = t419;
    *(uint8_t*)0x7fff001feecc = t420;
    *(uint8_t*)0x7fff001feecb = t421;
    *(uint8_t*)0x7fff001feeca = t422;
    *(uint8_t*)0x7fff001feec9 = t423;
    *(uint64_t*)0x7fff001feec8 = v5603;

    // 0x140729461: mov qword ptr [r11 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t424;
    *(uint8_t*)0x7fff001feeee = t425;
    *(uint8_t*)0x7fff001feeed = t426;
    *(uint8_t*)0x7fff001feeec = t427;
    *(uint8_t*)0x7fff001feeeb = t428;
    *(uint8_t*)0x7fff001feeea = t429;
    *(uint8_t*)0x7fff001feee9 = t430;
    *(uint64_t*)0x7fff001feee8 = v5646;

    // 0x14072947c: mov qword ptr [r11 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t431;
    *(uint8_t*)0x7fff001fef2e = t432;
    *(uint8_t*)0x7fff001fef2d = t433;
    *(uint8_t*)0x7fff001fef2c = t434;
    *(uint8_t*)0x7fff001fef2b = t435;
    *(uint8_t*)0x7fff001fef2a = t436;
    *(uint8_t*)0x7fff001fef29 = t437;
    *(uint64_t*)0x7fff001fef28 = v5681;

    // 0x1407294d1: mov qword ptr [r11 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t438;
    *(uint8_t*)0x7fff001fef36 = t439;
    *(uint8_t*)0x7fff001fef35 = t440;
    *(uint8_t*)0x7fff001fef34 = t441;
    *(uint8_t*)0x7fff001fef33 = t442;
    *(uint8_t*)0x7fff001fef32 = t443;
    *(uint8_t*)0x7fff001fef31 = t444;
    *(uint64_t*)0x7fff001fef30 = v5760;

    // 0x1407294ed: mov qword ptr [r11 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t445;
    *(uint8_t*)0x7fff001fef96 = t446;
    *(uint8_t*)0x7fff001fef95 = t447;
    *(uint8_t*)0x7fff001fef94 = t448;
    *(uint8_t*)0x7fff001fef93 = t449;
    *(uint8_t*)0x7fff001fef92 = t450;
    *(uint8_t*)0x7fff001fef91 = t451;
    *(uint64_t*)0x7fff001fef90 = v5797;

    // 0x140729502: mov qword ptr [r11 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t452;
    *(uint8_t*)0x7fff001fef9e = t453;
    *(uint8_t*)0x7fff001fef9d = t454;
    *(uint8_t*)0x7fff001fef9c = t455;
    *(uint8_t*)0x7fff001fef9b = t456;
    *(uint8_t*)0x7fff001fef9a = t457;
    *(uint8_t*)0x7fff001fef99 = t458;
    *(uint64_t*)0x7fff001fef98 = v5830;

    // 0x140729509: mov edi, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x14072951c: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t460;
    *(uint8_t*)0x7fff001fefb6 = t461;
    *(uint8_t*)0x7fff001fefb5 = t462;
    *(uint8_t*)0x7fff001fefb4 = t463;
    *(uint8_t*)0x7fff001fefb3 = t464;
    *(uint8_t*)0x7fff001fefb2 = t465;
    *(uint8_t*)0x7fff001fefb1 = t466;
    *(uint64_t*)0x7fff001fefb0 = v5866;

    // 0x140729542: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t467;
    *(uint8_t*)0x7fff001fefde = t468;
    *(uint8_t*)0x7fff001fefdd = t469;
    *(uint8_t*)0x7fff001fefdc = t470;
    *(uint8_t*)0x7fff001fefdb = t471;
    *(uint8_t*)0x7fff001fefda = t472;
    *(uint8_t*)0x7fff001fefd9 = t473;
    *(uint64_t*)0x7fff001fefd8 = v5917;

    // 0x140729564: mov qword ptr [r11 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xac;
    *(uint8_t*)0x7fff001fefe6 = 0xca;
    *(uint8_t*)0x7fff001fefe5 = 0x9e;
    *(uint8_t*)0x7fff001fefe4 = 0xf3;
    *(uint8_t*)0x7fff001fefe3 = 0x45;
    *(uint8_t*)0x7fff001fefe2 = 0xca;
    *(uint8_t*)0x7fff001fefe1 = 0xa9;
    *(uint64_t*)0x7fff001fefe0 = v5947;

    // 0x140729583: mov qword ptr [r11 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t474;
    *(uint8_t*)0x7fff001fefee = t475;
    *(uint8_t*)0x7fff001fefed = t476;
    *(uint8_t*)0x7fff001fefec = t477;
    *(uint8_t*)0x7fff001fefeb = t478;
    *(uint8_t*)0x7fff001fefea = t479;
    *(uint8_t*)0x7fff001fefe9 = t480;
    *(uint64_t*)0x7fff001fefe8 = v5978;

    // 0x14041027e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x140410283;

    // 0x14041028b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x14041028f;

    // 0x7b89eda3e39215b4: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t481;
    *(uint8_t*)0x7b89eda3e39215b4 = t481;

    // 0x7b89eda3e39215b6: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t482;
    *(uint8_t*)0x7b89eda3e39215b4 = t482;

    // 0x7b89eda3e39215b8: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t483;
    *(uint8_t*)0x7b89eda3e39215b4 = t483;

    // 0x7b89eda3e39215ba: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t484;
    *(uint8_t*)0x7b89eda3e39215b4 = t484;

    // 0x7b89eda3e39215bc: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t485;
    *(uint8_t*)0x7b89eda3e39215b4 = t485;

    // 0x7b89eda3e39215be: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t486;
    *(uint8_t*)0x7b89eda3e39215b4 = t486;

    // 0x7b89eda3e39215c0: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t487;
    *(uint8_t*)0x7b89eda3e39215b4 = t487;

    // 0x7b89eda3e39215c2: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t488;
    *(uint8_t*)0x7b89eda3e39215b4 = t488;

    // 0x7b89eda3e39215c4: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t489;
    *(uint8_t*)0x7b89eda3e39215b4 = t489;

    // 0x7b89eda3e39215c6: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t490;
    *(uint8_t*)0x7b89eda3e39215b4 = t490;

    // 0x7b89eda3e39215c8: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t491;
    *(uint8_t*)0x7b89eda3e39215b4 = t491;

    // 0x7b89eda3e39215ca: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t492;
    *(uint8_t*)0x7b89eda3e39215b4 = t492;

    // 0x7b89eda3e39215cc: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t493;
    *(uint8_t*)0x7b89eda3e39215b4 = t493;

    // 0x7b89eda3e39215ce: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t494;
    *(uint8_t*)0x7b89eda3e39215b4 = t494;

    // 0x7b89eda3e39215d0: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t495;
    *(uint8_t*)0x7b89eda3e39215b4 = t495;

    // 0x7b89eda3e39215d2: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t496;
    *(uint8_t*)0x7b89eda3e39215b4 = t496;

    // 0x7b89eda3e39215d4: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t497;
    *(uint8_t*)0x7b89eda3e39215b4 = t497;

    // 0x7b89eda3e39215d6: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t498;
    *(uint8_t*)0x7b89eda3e39215b4 = t498;

    // 0x7b89eda3e39215d8: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t499;
    *(uint8_t*)0x7b89eda3e39215b4 = t499;

    // 0x7b89eda3e39215da: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t500;
    *(uint8_t*)0x7b89eda3e39215b4 = t500;

    // 0x7b89eda3e39215dc: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t501;
    *(uint8_t*)0x7b89eda3e39215b4 = t501;

    // 0x7b89eda3e39215de: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t502;
    *(uint8_t*)0x7b89eda3e39215b4 = t502;

    // 0x7b89eda3e39215e0: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t503;
    *(uint8_t*)0x7b89eda3e39215b4 = t503;

    // 0x7b89eda3e39215e2: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t504;
    *(uint8_t*)0x7b89eda3e39215b4 = t504;

    // 0x7b89eda3e39215e4: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t505;
    *(uint8_t*)0x7b89eda3e39215b4 = t505;

    // 0x7b89eda3e39215e6: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t506;
    *(uint8_t*)0x7b89eda3e39215b4 = t506;

    // 0x7b89eda3e39215e8: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t507;
    *(uint8_t*)0x7b89eda3e39215b4 = t507;

    // 0x7b89eda3e39215ea: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t508;
    *(uint8_t*)0x7b89eda3e39215b4 = t508;

    // 0x7b89eda3e39215ec: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t509;
    *(uint8_t*)0x7b89eda3e39215b4 = t509;

    // 0x7b89eda3e39215ee: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t510;
    *(uint8_t*)0x7b89eda3e39215b4 = t510;

    // 0x7b89eda3e39215f0: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t511;
    *(uint8_t*)0x7b89eda3e39215b4 = t511;

    // 0x7b89eda3e39215f2: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t512;
    *(uint8_t*)0x7b89eda3e39215b4 = t512;

    // 0x7b89eda3e39215f4: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t513;
    *(uint8_t*)0x7b89eda3e39215b4 = t513;

    // 0x7b89eda3e39215f6: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t514;
    *(uint8_t*)0x7b89eda3e39215b4 = t514;

    // 0x7b89eda3e39215f8: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t515;
    *(uint8_t*)0x7b89eda3e39215b4 = t515;

    // 0x7b89eda3e39215fa: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t516;
    *(uint8_t*)0x7b89eda3e39215b4 = t516;

    // 0x7b89eda3e39215fc: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t517;
    *(uint8_t*)0x7b89eda3e39215b4 = t517;

    // 0x7b89eda3e39215fe: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t518;
    *(uint8_t*)0x7b89eda3e39215b4 = t518;

    // 0x7b89eda3e3921600: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t519;
    *(uint8_t*)0x7b89eda3e39215b4 = t519;

    // 0x7b89eda3e3921602: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t520;
    *(uint8_t*)0x7b89eda3e39215b4 = t520;

    // 0x7b89eda3e3921604: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t521;
    *(uint8_t*)0x7b89eda3e39215b4 = t521;

    // 0x7b89eda3e3921606: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t522;
    *(uint8_t*)0x7b89eda3e39215b4 = t522;

    // 0x7b89eda3e3921608: add byte ptr [rax], al
    *(uint8_t*)0x7b89eda3e39215b4 = t523;
    *(uint8_t*)0x7b89eda3e39215b4 = t523;
```
