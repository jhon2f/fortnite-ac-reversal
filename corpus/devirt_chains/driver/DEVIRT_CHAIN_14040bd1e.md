# Devirtualized pseudocode — chain driver_14040bd1e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040bd1e` |
| seed | `0xad8966fe732fe43e` |
| insns_emulated | `3425` |
| expected_insns | `774` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4942c9ebb2af4485` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 747 |
| raw mem_writes | 6107 |
| stmts after lifting | 1760 |
| constant-only writes before fold | 947 |
| constant-only writes after fold  | 947 |
| byte-stores coalesced | 86 |
| stmts killed by DCE | 452 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x4942c9ebb2af304b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4942c9ebb2af4487
```

## CSE common sub-expressions

```
    t1 = (v2890 + v2871)
    t2 = (v3792 ^ v3790)
    t3 = (v3794 * v3790)
    t4 = (v3805 >> 0x3c)
    t5 = (v3814 >> 0x20)
    t6 = (v3816 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
    t7 = (v3832 ^ v3830)
    t8 = (v3834 * v3830)
    t9 = (v3845 >> 0x3c)
   t10 = (v3854 >> 0x20)
   t11 = (v3856 >> (zext<64>(extract<7:0>(v3847)) & 0x3f))
   t12 = (v3823 ^ v3801)
   t13 = (v3870 * v3790)
   t14 = (v3863 ^ v3841)
   t15 = (v3881 * v3830)
   t16 = (v3894 ^ v3892)
   t17 = (v3896 * v3892)
   t18 = (v3907 >> 0x3c)
   t19 = (v3916 >> 0x20)
   t20 = (v3918 >> (zext<64>(extract<7:0>(v3909)) & 0x3f))
   t21 = (v3925 ^ v3903)
   t22 = (v3932 * v3892)
   t23 = (v3939 ^ v3877)
   t24 = (v3952 ^ v3950)
   t25 = (v3954 * v3950)
   t26 = (v3965 >> 0x3c)
   t27 = (v3974 >> 0x20)
   t28 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t29 = (v3990 ^ v3943)
   t30 = (v3983 ^ v3961)
   t31 = (v3999 * v3950)
   t32 = (v4006 ^ v3877)
   t33 = (v4017 ^ v4010)
   t34 = (v3888 ^ v3877)
   t35 = (v4044 + v4026)
   t36 = (v4019 | v3992)
   t37 = concat(0x0, ((v4066 == 1) ? 0x1 : 0x0))
   t38 = (v3100 ^ v4070)
   t39 = (v4072 * v4070)
   t40 = (v4083 >> 0x3c)
   t41 = (v4092 >> 0x20)
   t42 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t43 = (v4101 ^ v4079)
   t44 = (v4108 * v4070)
   t45 = (v4115 ^ v3877)
   t46 = concat(0x0, ((v4134 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4140)
   t48 = (v4165 ^ v4161)
   t49 = (v4167 * v4161)
   t50 = (v4178 >> 0x3c)
   t51 = (v4187 >> 0x20)
   t52 = (v4189 >> (zext<64>(extract<7:0>(v4180)) & 0x3f))
   t53 = (v4196 ^ v4174)
   t54 = (v4212 ^ v4210)
   t55 = (v4214 * v4210)
   t56 = (v4225 >> 0x3c)
   t57 = (v4234 >> 0x20)
   t58 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t59 = (v4203 * v4161)
   t60 = (v4243 ^ v4221)
   t61 = (v4254 * v4210)
   t62 = (v4261 ^ v4250)
   t63 = (v4274 ^ v4272)
   t64 = (v4276 * v4272)
   t65 = (v4287 >> 0x3c)
   t66 = (v4296 >> 0x20)
   t67 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t68 = (v4312 ^ v4265)
   t69 = (v4305 ^ v4283)
   t70 = (v4321 * v4272)
   t71 = (v4328 ^ v4250)
   t72 = (v4339 ^ v4332)
   t73 = (v4046 * v4148)
   t74 = (v4374 - v4348)
   t75 = (v4341 | v4314)
   t76 = concat(0x0, ((v4393 == 1) ? 0x1 : 0x0))
   t77 = (v4399 ^ v4397)
   t78 = (v4401 * v4397)
   t79 = (v4412 >> 0x3c)
   t80 = (v4421 >> 0x20)
   t81 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t82 = (v4430 ^ v4408)
   t83 = (v4450 * v4397)
   t84 = concat(0x0, (0x1 & ((v4393 == 1) ? 0x1 : 0x0)))
   t85 = (v4457 ^ v4250)
   t86 = concat(0x0, ((v4485 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4492)
   t88 = zext<?>(v4495)
   t89 = (v4518 ^ v4516)
   t90 = (v4520 * v4516)
   t91 = (v4531 >> 0x3c)
   t92 = (v4540 >> 0x20)
   t93 = (v4542 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
   t94 = (v4549 ^ v4527)
   t95 = (v4556 * v4516)
   t96 = (v4563 ^ v4250)
   t97 = (v4384 + v4348)
   t98 = (v4567 - v4574)
   t99 = (v4590 + v4582)
  t100 = (v4592 * v4503)
  t101 = (v4600 + v4574)
  t102 = (v4812 - v4604)
  t103 = (v5007 - v4604)
  t104 = (v5072 + v5022)
  t105 = (v5326 - v5318)
  t106 = (v5422 - v4604)
  t107 = (v5461 + v5453)
  t108 = (v5318 + v3061)
  t109 = (v5512 & v4163)
  t110 = (v5514 + v5514)
  t111 = (v5529 + v4163)
  t112 = (v5531 - v5521)
  t113 = (v5533 & v5543)
  t114 = (v5552 >> 0x2a)
  t115 = (v5561 >> 0x29)
  t116 = zext<?>(v5572)
  t117 = zext<?>(v5588)
  t118 = (v5535 & v5543)
  t119 = zext<?>(v5612)
  t120 = zext<?>(v5621)
  t121 = (v5622 << 0x2a)
  t122 = (v5630 | v5597)
  t123 = (v5644 - v5637)
  t124 = (v5654 * v5658)
  t125 = (v5666 | v5668)
  t126 = (v5688 + v5563)
  t127 = (v5698 - v5637)
  t128 = (v5724 | v5658)
  t129 = (v5742 | v5733)
  t130 = (v5749 * v5700)
  t131 = (v5700 - v5660)
  t132 = (v5760 * v5670)
  t133 = (v5768 + v5660)
  t134 = (v5656 - v5772)
  t135 = -(v5772)
  t136 = (v5772 + v5637)
  t137 = (v5816 - v5637)
  t138 = (v5504 + v5866)
  t139 = (v5868 + 0xa5d2a)
  t140 = (v5922 - v5915)
  t141 = (v5932 - v5915)
  t142 = (v5950 | v5664)
  t143 = (v5924 * v5952)
  t144 = (v5934 - v5961)
  t145 = (v5942 + v5961)
  t146 = (v5981 + v5973)
  t147 = (v5756 + v5637)
  t148 = (v6048 & v6058)
  t149 = (v6037 >> 0x27)
  t150 = zext<?>(v6092)
  t151 = zext<?>(v6108)
  t152 = zext<?>(v6132)
  t153 = (v6133 << 0x27)
  t154 = -(v6148)
  t155 = (v6150 + v6141)
  t156 = (v6218 * v6220)
  t157 = (v6191 + v6222)
  t158 = (v6234 - v6226)
  t159 = (v6236 + v6208)
  t160 = (v6244 * v5670)
  t161 = (v6210 - v6222)
  t162 = (v6256 - v6252)
  t163 = (v6252 + v6226)
  t164 = (v6291 + v6283)
  t165 = (v6322 - v6320)
  t166 = (v6324 * v5952)
  t167 = (v6320 + v6332)
  t168 = (v6338 - v6332)
  t169 = (v6385 - v6387)
  t170 = (v6387 + v3061)
  t171 = (v6407 + v6405)
  t172 = (v6442 * v6220)
  t173 = (v6448 * v6220)
  t174 = (v6454 + v6450)
  t175 = (v6450 - v6464)
  t176 = (v6476 + v6468)
  t177 = (v6478 * v5959)
  t178 = (v6468 - v6486)
  t179 = (v5866 + v6490)
  t180 = (v6510 + v6518)
  t181 = (v6534 + v6526)
  t182 = (v6548 + v6518)
  t183 = (v6444 + v2815)
  t184 = (v6568 + v6464)
  t185 = (v6576 + v6486)
  t186 = (v6624 + v6616)
  t187 = (v6626 + v5870)
  t188 = extract<63:56>(v2048)
  t189 = extract<55:48>(v2048)
  t190 = extract<47:40>(v2048)
  t191 = extract<39:32>(v2048)
  t192 = extract<31:24>(v2048)
  t193 = extract<23:16>(v2048)
  t194 = extract<15:8>(v2048)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2051)
  t224 = extract<55:48>(v2051)
  t225 = extract<47:40>(v2051)
  t226 = extract<39:32>(v2051)
  t227 = extract<31:24>(v2051)
  t228 = extract<23:16>(v2051)
  t229 = extract<15:8>(v2051)
  t230 = extract<63:56>(v2053)
  t231 = extract<55:48>(v2053)
  t232 = extract<47:40>(v2053)
  t233 = extract<39:32>(v2053)
  t234 = extract<31:24>(v2053)
  t235 = extract<23:16>(v2053)
  t236 = extract<15:8>(v2053)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2057)
  t245 = extract<55:48>(v2057)
  t246 = extract<47:40>(v2057)
  t247 = extract<39:32>(v2057)
  t248 = extract<31:24>(v2057)
  t249 = extract<23:16>(v2057)
  t250 = extract<15:8>(v2057)
  t251 = extract<63:56>(v2403)
  t252 = extract<55:48>(v2403)
  t253 = extract<47:40>(v2403)
  t254 = extract<39:32>(v2403)
  t255 = extract<31:24>(v2403)
  t256 = extract<23:16>(v2403)
  t257 = extract<15:8>(v2403)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v2892)
  t273 = extract<55:48>(v2892)
  t274 = extract<47:40>(v2892)
  t275 = extract<39:32>(v2892)
  t276 = extract<31:24>(v2892)
  t277 = extract<23:16>(v2892)
  t278 = extract<15:8>(v2892)
  t279 = extract<63:56>(v3074)
  t280 = extract<55:48>(v3074)
  t281 = extract<47:40>(v3074)
  t282 = extract<39:32>(v3074)
  t283 = extract<31:24>(v3074)
  t284 = extract<23:16>(v3074)
  t285 = extract<15:8>(v3074)
  t286 = extract<63:56>(v3102)
  t287 = extract<55:48>(v3102)
  t288 = extract<47:40>(v3102)
  t289 = extract<39:32>(v3102)
  t290 = extract<31:24>(v3102)
  t291 = extract<23:16>(v3102)
  t292 = extract<15:8>(v3102)
  t293 = extract<63:56>(v3115)
  t294 = extract<55:48>(v3115)
  t295 = extract<47:40>(v3115)
  t296 = extract<39:32>(v3115)
  t297 = extract<31:24>(v3115)
  t298 = extract<23:16>(v3115)
  t299 = extract<15:8>(v3115)
  t300 = extract<63:56>(v3130)
  t301 = extract<55:48>(v3130)
  t302 = extract<47:40>(v3130)
  t303 = extract<39:32>(v3130)
  t304 = extract<31:24>(v3130)
  t305 = extract<23:16>(v3130)
  t306 = extract<15:8>(v3130)
  t307 = extract<63:56>(v3143)
  t308 = extract<55:48>(v3143)
  t309 = extract<47:40>(v3143)
  t310 = extract<39:32>(v3143)
  t311 = extract<31:24>(v3143)
  t312 = extract<23:16>(v3143)
  t313 = extract<15:8>(v3143)
  t314 = extract<63:56>(v4026)
  t315 = extract<55:48>(v4026)
  t316 = extract<47:40>(v4026)
  t317 = extract<39:32>(v4026)
  t318 = extract<31:24>(v4026)
  t319 = extract<23:16>(v4026)
  t320 = extract<15:8>(v4026)
  t321 = (v4119 - v4126)
  t322 = (extract<31:0>(v4138) & extract<31:0>(v4068))
  t323 = extract<63:56>(v4141)
  t324 = extract<55:48>(v4141)
  t325 = extract<47:40>(v4141)
  t326 = extract<39:32>(v4141)
  t327 = extract<31:24>(v4140)
  t328 = extract<23:16>(v4140)
  t329 = extract<15:8>(v4140)
  t330 = (v4470 - v4477)
  t331 = (0x1 & ((v4393 == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v4491)
  t333 = (extract<31:0>(v4489) & v4492)
  t334 = extract<63:56>(v4496)
  t335 = extract<55:48>(v4496)
  t336 = extract<47:40>(v4496)
  t337 = extract<39:32>(v4496)
  t338 = extract<31:24>(v4495)
  t339 = extract<23:16>(v4495)
  t340 = extract<15:8>(v4495)
  t341 = (extract<31:0>(v5565) & 0xf5857)
  t342 = (v5545 - v5529)
  t343 = (extract<31:0>(v5554) + zext<?>(v5582))
  t344 = (v5545 - v5597)
  t345 = (v5588 - (v5572 + zext<?>(v5606)))
  t346 = (v5612 + 0x27ac2b)
  t347 = extract<63:56>(v5670)
  t348 = extract<55:48>(v5670)
  t349 = extract<47:40>(v5670)
  t350 = extract<39:32>(v5670)
  t351 = extract<31:24>(v5670)
  t352 = extract<23:16>(v5670)
  t353 = extract<15:8>(v5670)
  t354 = extract<63:56>(v5870)
  t355 = extract<55:48>(v5870)
  t356 = extract<47:40>(v5870)
  t357 = extract<39:32>(v5870)
  t358 = extract<31:24>(v5870)
  t359 = extract<23:16>(v5870)
  t360 = extract<15:8>(v5870)
  t361 = extract<63:56>(v5858)
  t362 = extract<55:48>(v5858)
  t363 = extract<47:40>(v5858)
  t364 = extract<39:32>(v5858)
  t365 = extract<31:24>(v5858)
  t366 = extract<23:16>(v5858)
  t367 = extract<15:8>(v5858)
  t368 = extract<63:56>(v5995)
  t369 = extract<55:48>(v5995)
  t370 = extract<47:40>(v5995)
  t371 = extract<39:32>(v5995)
  t372 = extract<31:24>(v5995)
  t373 = extract<23:16>(v5995)
  t374 = extract<15:8>(v5995)
  t375 = extract<63:56>(v6014)
  t376 = extract<55:48>(v6014)
  t377 = extract<47:40>(v6014)
  t378 = extract<39:32>(v6014)
  t379 = extract<31:24>(v6014)
  t380 = extract<23:16>(v6014)
  t381 = extract<15:8>(v6014)
  t382 = extract<31:0>(v6076)
  t383 = (extract<31:0>(v6076) + zext<?>(v6102))
  t384 = (v6108 - (v6092 + zext<?>(v6126)))
  t385 = extract<63:56>(v6170)
  t386 = extract<55:48>(v6170)
  t387 = extract<47:40>(v6170)
  t388 = extract<39:32>(v6170)
  t389 = extract<31:24>(v6170)
  t390 = extract<23:16>(v6170)
  t391 = extract<15:8>(v6170)
  t392 = extract<63:56>(v6301)
  t393 = extract<55:48>(v6301)
  t394 = extract<47:40>(v6301)
  t395 = extract<39:32>(v6301)
  t396 = extract<31:24>(v6301)
  t397 = extract<23:16>(v6301)
  t398 = extract<15:8>(v6301)
  t399 = extract<63:56>(v6366)
  t400 = extract<55:48>(v6366)
  t401 = extract<47:40>(v6366)
  t402 = extract<39:32>(v6366)
  t403 = extract<31:24>(v6366)
  t404 = extract<23:16>(v6366)
  t405 = extract<15:8>(v6366)
  t406 = extract<63:56>(v6423)
  t407 = extract<55:48>(v6423)
  t408 = extract<47:40>(v6423)
  t409 = extract<39:32>(v6423)
  t410 = extract<31:24>(v6423)
  t411 = extract<23:16>(v6423)
  t412 = extract<15:8>(v6423)
  t413 = extract<7:0>(v6700)
  t414 = (0x2 * extract<7:0>(v6700))
  t415 = (0x3 * extract<7:0>(v6700))
  t416 = (0x4 * extract<7:0>(v6700))
  t417 = (0x5 * extract<7:0>(v6700))
  t418 = (0x6 * extract<7:0>(v6700))
  t419 = (0x7 * extract<7:0>(v6700))
  t420 = (0x8 * extract<7:0>(v6700))
  t421 = (0x9 * extract<7:0>(v6700))
  t422 = (0xa * extract<7:0>(v6700))
  t423 = (0xb * extract<7:0>(v6700))
  t424 = (0xc * extract<7:0>(v6700))
  t425 = (0xd * extract<7:0>(v6700))
  t426 = (0xe * extract<7:0>(v6700))
  t427 = (0xf * extract<7:0>(v6700))
  t428 = (0x10 * extract<7:0>(v6700))
  t429 = (0x11 * extract<7:0>(v6700))
  t430 = (0x12 * extract<7:0>(v6700))
  t431 = (0x13 * extract<7:0>(v6700))
  t432 = (0x14 * extract<7:0>(v6700))
  t433 = (0x15 * extract<7:0>(v6700))
  t434 = (0x16 * extract<7:0>(v6700))
  t435 = (0x17 * extract<7:0>(v6700))
  t436 = (0x18 * extract<7:0>(v6700))
  t437 = (0x19 * extract<7:0>(v6700))
  t438 = (0x1a * extract<7:0>(v6700))
  t439 = (0x1b * extract<7:0>(v6700))
  t440 = (0x1c * extract<7:0>(v6700))
  t441 = (0x1d * extract<7:0>(v6700))
  t442 = (0x1e * extract<7:0>(v6700))
  t443 = (0x1f * extract<7:0>(v6700))
  t444 = (0x20 * extract<7:0>(v6700))
  t445 = (0x21 * extract<7:0>(v6700))
  t446 = (0x22 * extract<7:0>(v6700))
  t447 = (0x23 * extract<7:0>(v6700))
  t448 = (0x24 * extract<7:0>(v6700))
  t449 = (0x25 * extract<7:0>(v6700))
  t450 = (0x26 * extract<7:0>(v6700))
  t451 = (0x27 * extract<7:0>(v6700))
  t452 = (0x28 * extract<7:0>(v6700))
  t453 = (0x29 * extract<7:0>(v6700))
  t454 = (0x2a * extract<7:0>(v6700))
  t455 = (0x2b * extract<7:0>(v6700))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14288130d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400e47f5: mov rbp, rsp
    rbp = v2770;

    // 0x1400e47ff: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1400e4807: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1400e4823: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1400e486b: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1400e4870: add rdi, rdx
    rdi = t1;

    // 0x1400e48dd: imul r15, r10
    r15 = v3000;

    // 0x1400e48fe: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1400e4906: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1400e4918: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x1400e491d: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1400e4929: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1400e4938: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1400e4940: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1400e494f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1400e499f: sub rax, rcx
    rax = v3232;

    // 0x1400e49b2: add r15, rcx
    r15 = v3258;

    // 0x1400e49bd: add r15, rdx
    r15 = v3266;

    // 0x1400e49c5: mov r8, rdi
    r8 = v3128;

    // 0x1400e49c8: mov r10, rdi
    r10 = v3128;

    // 0x1400e49d5: mov r12, rdi
    r12 = v3128;

    // 0x1400e49ea: mov rcx, rsi
    rcx = v3348;

    // 0x1400e49f8: mov rax, rdx
    rax = v3361;

    // 0x1400e4a06: add rax, rbx
    rax = v3374;

    // 0x1400e4a09: mov r14, rax
    r14 = v3378;

    // 0x1400e4a0c: add rax, rcx
    rax = v3354;

    // 0x1400e4a2c: add rcx, rcx
    rcx = v3414;

    // 0x1400e4a39: add rax, rdi
    rax = v3429;

    // 0x1400e4a3c: mov rdi, rax
    rdi = v3431;

    // 0x1400e4a3f: sub rax, rcx
    rax = v3431;

    // 0x1400e4a77: mov r8, qword ptr [rbp - 0x30]
    r8 = v2794;

    // 0x1400e4a8b: mov r12, r9
    r12 = v3405;

    // 0x1400e4ae4: mov rax, qword ptr [rbp - 0x70]
    rax = v2815;

    // 0x1400e4aeb: mov rcx, r12
    rcx = v3669;

    // 0x1400e4b0b: mov r12, r8
    r12 = v3516;

    // 0x1400e4b11: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2968;

    // 0x1400e4b15: imul rsi, rbx
    rsi = v3709;

    // 0x1400e4b3d: add rax, rdx
    rax = v3770;

    // 0x1400e4b4a: mov rsi, r11
    rsi = v3100;

    // 0x1400e4b4d: xor rsi, rdx
    rsi = t2;

    // 0x1400e4b50: imul rsi, rdx
    rsi = t3;

    // 0x1400e4b54: mov rcx, rsi
    rcx = v3801;

    // 0x1400e4b57: shr rcx, 0x3c
    rcx = t4;

    // 0x1400e4b5b: mov r14, rsi
    r14 = v3801;

    // 0x1400e4b5e: shr r14, 0x20
    r14 = t5;

    // 0x1400e4b62: shr r14, cl
    r14 = t6;

    // 0x1400e4b6f: mov r9, r11
    r9 = v3100;

    // 0x1400e4b72: xor r9, rdi
    r9 = t7;

    // 0x1400e4b75: imul r9, rdi
    r9 = t8;

    // 0x1400e4b79: mov rcx, r9
    rcx = v3841;

    // 0x1400e4b7c: shr rcx, 0x3c
    rcx = t9;

    // 0x1400e4b80: mov r10, r9
    r10 = v3841;

    // 0x1400e4b83: shr r10, 0x20
    r10 = t10;

    // 0x1400e4b87: shr r10, cl
    r10 = t11;

    // 0x1400e4b8a: xor r14, rsi
    r14 = t12;

    // 0x1400e4b8d: imul r14, rdx
    r14 = t13;

    // 0x1400e4b91: xor r10, r9
    r10 = t14;

    // 0x1400e4b94: imul r10, rdi
    r10 = t15;

    // 0x1400e4ba2: mov rdi, r11
    rdi = v3100;

    // 0x1400e4ba5: xor rdi, rsi
    rdi = t16;

    // 0x1400e4ba8: imul rdi, rsi
    rdi = t17;

    // 0x1400e4bac: mov rcx, rdi
    rcx = v3903;

    // 0x1400e4baf: shr rcx, 0x3c
    rcx = t18;

    // 0x1400e4bb3: mov rdx, rdi
    rdx = v3903;

    // 0x1400e4bb6: shr rdx, 0x20
    rdx = t19;

    // 0x1400e4bba: shr rdx, cl
    rdx = t20;

    // 0x1400e4bbd: xor rdx, rdi
    rdx = t21;

    // 0x1400e4bc0: imul rdx, rsi
    rdx = t22;

    // 0x1400e4bc4: xor rdx, r14
    rdx = t23;

    // 0x1400e4bd1: mov rdi, r11
    rdi = v3100;

    // 0x1400e4bd4: xor rdi, rsi
    rdi = t24;

    // 0x1400e4bd7: imul rdi, rsi
    rdi = t25;

    // 0x1400e4bdb: mov rcx, rdi
    rcx = v3961;

    // 0x1400e4bde: shr rcx, 0x3c
    rcx = t26;

    // 0x1400e4be2: mov r9, rdi
    r9 = v3961;

    // 0x1400e4be5: shr r9, 0x20
    r9 = t27;

    // 0x1400e4be9: shr r9, cl
    r9 = t28;

    // 0x1400e4bf6: xor rcx, rdx
    rcx = t29;

    // 0x1400e4bf9: xor r9, rdi
    r9 = t30;

    // 0x1400e4bfc: imul r9, rsi
    r9 = t31;

    // 0x1400e4c00: xor r9, r14
    r9 = t32;

    // 0x1400e4c0d: xor rdi, r9
    rdi = t33;

    // 0x1400e4c10: xor r10, r14
    r10 = t34;

    // 0x1400e4c24: add rdx, r10
    rdx = t35;

    // 0x1400e4c29: or rdi, rcx
    rdi = t36;

    // 0x1400e4c2c: sete sil
    rsi = t37;

    // 0x1400e4c3a: xor r11, rdi
    r11 = t38;

    // 0x1400e4c3d: imul r11, rdi
    r11 = t39;

    // 0x1400e4c41: mov rcx, r11
    rcx = v4079;

    // 0x1400e4c44: shr rcx, 0x3c
    rcx = t40;

    // 0x1400e4c48: mov r9, r11
    r9 = v4079;

    // 0x1400e4c4b: shr r9, 0x20
    r9 = t41;

    // 0x1400e4c4f: shr r9, cl
    r9 = t42;

    // 0x1400e4c52: xor r9, r11
    r9 = t43;

    // 0x1400e4c55: imul r9, rdi
    r9 = t44;

    // 0x1400e4c59: xor r9, r14
    r9 = t45;

    // 0x1400e4c6e: sete cl
    rcx = t46;

    // 0x1400e4c71: and ecx, esi
    rcx = t47;

    // 0x1400e4c73: mov r11, rcx
    r11 = v4141;

    // 0x1400e4c84: mov r13, qword ptr [rbp - 0x78]
    r13 = v3102;

    // 0x1400e4c88: mov r8, r13
    r8 = v4163;

    // 0x1400e4c8b: xor r8, rdi
    r8 = t48;

    // 0x1400e4c8e: imul r8, rdi
    r8 = t49;

    // 0x1400e4c92: mov rcx, r8
    rcx = v4174;

    // 0x1400e4c95: shr rcx, 0x3c
    rcx = t50;

    // 0x1400e4c99: mov rsi, r8
    rsi = v4174;

    // 0x1400e4c9c: shr rsi, 0x20
    rsi = t51;

    // 0x1400e4ca0: shr rsi, cl
    rsi = t52;

    // 0x1400e4ca3: xor rsi, r8
    rsi = t53;

    // 0x1400e4cb0: mov r9, r13
    r9 = v4163;

    // 0x1400e4cb3: xor r9, r8
    r9 = t54;

    // 0x1400e4cb6: imul r9, r8
    r9 = t55;

    // 0x1400e4cba: mov rcx, r9
    rcx = v4221;

    // 0x1400e4cbd: shr rcx, 0x3c
    rcx = t56;

    // 0x1400e4cc1: mov r10, r9
    r10 = v4221;

    // 0x1400e4cc4: shr r10, 0x20
    r10 = t57;

    // 0x1400e4cc8: shr r10, cl
    r10 = t58;

    // 0x1400e4ccb: imul rsi, rdi
    rsi = t59;

    // 0x1400e4ccf: xor r10, r9
    r10 = t60;

    // 0x1400e4cd2: imul r10, r8
    r10 = t61;

    // 0x1400e4cd6: xor r10, rsi
    r10 = t62;

    // 0x1400e4ce3: mov r8, r13
    r8 = v4163;

    // 0x1400e4ce6: xor r8, rdi
    r8 = t63;

    // 0x1400e4ce9: imul r8, rdi
    r8 = t64;

    // 0x1400e4ced: mov rcx, r8
    rcx = v4283;

    // 0x1400e4cf0: shr rcx, 0x3c
    rcx = t65;

    // 0x1400e4cf4: mov r9, r8
    r9 = v4283;

    // 0x1400e4cf7: shr r9, 0x20
    r9 = t66;

    // 0x1400e4cfb: shr r9, cl
    r9 = t67;

    // 0x1400e4d08: xor rcx, r10
    rcx = t68;

    // 0x1400e4d0b: xor r9, r8
    r9 = t69;

    // 0x1400e4d0e: imul r9, rdi
    r9 = t70;

    // 0x1400e4d12: xor r9, rsi
    r9 = t71;

    // 0x1400e4d1f: xor rdi, r9
    rdi = t72;

    // 0x1400e4d22: imul rdx, r11
    rdx = t73;

    // 0x1400e4d29: mov r10, rbx
    r10 = v3736;

    // 0x1400e4d3d: sub r11, rdx
    r11 = t74;

    // 0x1400e4d40: imul r11, r8
    r11 = v4376;

    // 0x1400e4d44: or rdi, rcx
    rdi = t75;

    // 0x1400e4d47: sete bl
    rbx = t76;

    // 0x1400e4d54: mov r8, r13
    r8 = v4163;

    // 0x1400e4d57: xor r8, rdi
    r8 = t77;

    // 0x1400e4d5a: imul r8, rdi
    r8 = t78;

    // 0x1400e4d5e: mov rcx, r8
    rcx = v4408;

    // 0x1400e4d61: shr rcx, 0x3c
    rcx = t79;

    // 0x1400e4d65: mov r9, r8
    r9 = v4408;

    // 0x1400e4d68: shr r9, 0x20
    r9 = t80;

    // 0x1400e4d6c: shr r9, cl
    r9 = t81;

    // 0x1400e4d7d: xor r9, r8
    r9 = t82;

    // 0x1400e4d80: imul r9, rdi
    r9 = t83;

    // 0x1400e4d84: mov rdi, r10
    rdi = v4354;

    // 0x1400e4d87: and dil, bl
    rdi = t84;

    // 0x1400e4d8a: xor r9, rsi
    r9 = t85;

    // 0x1400e4d9f: sete cl
    rcx = t86;

    // 0x1400e4da2: movzx eax, dil
    rax = t87;

    // 0x1400e4da6: and ecx, eax
    rcx = t88;

    // 0x1400e4da8: mov r9, rcx
    r9 = v4496;

    // 0x1400e4db9: mov rdi, r13
    rdi = v4163;

    // 0x1400e4dbc: xor rdi, rax
    rdi = t89;

    // 0x1400e4dbf: imul rdi, rax
    rdi = t90;

    // 0x1400e4dc3: mov rcx, rdi
    rcx = v4527;

    // 0x1400e4dc6: shr rcx, 0x3c
    rcx = t91;

    // 0x1400e4dca: mov r8, rdi
    r8 = v4527;

    // 0x1400e4dcd: shr r8, 0x20
    r8 = t92;

    // 0x1400e4dd1: shr r8, cl
    r8 = t93;

    // 0x1400e4dd4: xor r8, rdi
    r8 = t94;

    // 0x1400e4dd7: imul r8, rax
    r8 = t95;

    // 0x1400e4ddb: xor r8, rsi
    r8 = t96;

    // 0x1400e4dde: add r11, rdx
    r11 = t97;

    // 0x1400e4de1: sub r8, r11
    r8 = t98;

    // 0x1400e4dee: add r14, r8
    r14 = t99;

    // 0x1400e4df1: imul r14, r9
    r14 = t100;

    // 0x1400e4df5: add r14, r11
    r14 = t101;

    // 0x1400e4e02: mov r10, qword ptr [rbp - 0x40]
    r10 = v3128;

    // 0x1400e4e06: mov rdi, r10
    rdi = v4614;

    // 0x1400e4e09: xor rdi, rsi
    rdi = v4612;

    // 0x1400e4e10: mov rcx, rdi
    rcx = v4625;

    // 0x1400e4e17: mov rdx, rdi
    rdx = v4625;

    // 0x1400e4e2b: mov r9, r10
    r9 = v4614;

    // 0x1400e4e2e: mov r15, r10
    r15 = v4614;

    // 0x1400e4e31: xor r9, r8
    r9 = v4654;

    // 0x1400e4e38: mov rcx, r9
    rcx = v4667;

    // 0x1400e4e3f: mov r10, r9
    r10 = v4667;

    // 0x1400e4e71: mov r8, r15
    r8 = v4658;

    // 0x1400e4e74: xor r8, rdi
    r8 = v4734;

    // 0x1400e4e7b: mov rcx, r8
    rcx = v4745;

    // 0x1400e4e82: mov r9, r8
    r9 = v4745;

    // 0x1400e4ea6: mov r11, qword ptr [rbp - 0x10]
    r11 = v3040;

    // 0x1400e4eb7: sub rdi, r14
    rdi = t102;

    // 0x1400e4ed7: mov r9, r15
    r9 = v4658;

    // 0x1400e4eda: xor r9, rsi
    r9 = v4848;

    // 0x1400e4ee1: mov rcx, r9
    rcx = v4859;

    // 0x1400e4ee8: mov r10, r9
    r10 = v4859;

    // 0x1400e4f12: mov r11, rsi
    r11 = v4930;

    // 0x1400e4f1f: mov r10, r15
    r10 = v4658;

    // 0x1400e4f22: xor r10, r9
    r10 = v4934;

    // 0x1400e4f29: mov rcx, r10
    rcx = v4945;

    // 0x1400e4f30: mov rsi, r10
    rsi = v4945;

    // 0x1400e4f41: mov rbx, r11
    rbx = v4976;

    // 0x1400e4f52: sub rsi, r14
    rsi = t103;

    // 0x1400e4f55: sub rsi, rdi
    rsi = v5014;

    // 0x1400e4f62: mov rax, qword ptr [rbp - 0x58]
    rax = v3087;

    // 0x1400e4f66: mov r9, rax
    r9 = v5032;

    // 0x1400e4f70: mov rcx, r9
    rcx = v5043;

    // 0x1400e4f77: mov r15, r9
    r15 = v5043;

    // 0x1400e4f8b: add r8, rsi
    r8 = t104;

    // 0x1400e4f9f: mov rsi, rax
    rsi = v5032;

    // 0x1400e4fa9: mov rcx, rsi
    rcx = v5104;

    // 0x1400e4fb0: mov r9, rsi
    r9 = v5104;

    // 0x1400e4fb7: shr r9, cl
    r9 = v5119;

    // 0x1400e4fdb: mov r10, rax
    r10 = v5032;

    // 0x1400e4fe5: mov rcx, r10
    rcx = v5171;

    // 0x1400e4fec: mov rsi, r10
    rsi = v5171;

    // 0x1400e500a: mov r10, rax
    r10 = v5032;

    // 0x1400e5014: mov rcx, r10
    rcx = v5229;

    // 0x1400e501b: mov r11, r10
    r11 = v5229;

    // 0x1400e5050: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2813;

    // 0x1400e505d: add r12, r14
    r12 = v4604;

    // 0x1400e506a: sub rdx, r12
    rdx = t105;

    // 0x1400e5086: mov rsi, rcx
    rsi = v5364;

    // 0x1400e509a: mov rcx, rax
    rcx = v5382;

    // 0x1400e50a1: mov r11, rax
    r11 = v5382;

    // 0x1400e50a8: shr r11, cl
    r11 = v5397;

    // 0x1400e50b5: sub r11, r14
    r11 = t106;

    // 0x1400e50b8: sub r11, rdi
    r11 = v5429;

    // 0x1400e50bb: sub r11, r8
    r11 = v5437;

    // 0x1400e50be: sub r11, rdx
    r11 = v5445;

    // 0x1400e50cb: add rax, r11
    rax = t107;

    // 0x1400e50ce: add r12, qword ptr [rbp - 0x68]
    r12 = t108;

    // 0x1400e50d2: add r12, rdx
    r12 = v5471;

    // 0x1400e50d9: mov r11, rsi
    r11 = v5371;

    // 0x1400e50e0: add r12, rax
    r12 = v5479;

    // 0x1400e50ed: and rax, r13
    rax = t109;

    // 0x1400e50f0: add rax, rax
    rax = t110;

    // 0x1400e50fd: lea rcx, [rdx + r13]
    rcx = t111;

    // 0x1400e5101: mov rdi, rcx
    rdi = v5531;

    // 0x1400e5104: sub rcx, rax
    rcx = t112;

    // 0x1400e5111: and rdi, r8
    rdi = t113;

    // 0x1400e5114: mov rsi, r13
    rsi = v4163;

    // 0x1400e5117: shr rsi, 0x2a
    rsi = t114;

    // 0x1400e511b: mov r9, r13
    r9 = v4163;

    // 0x1400e511e: mov rax, r13
    rax = v4163;

    // 0x1400e5121: shr r9, 0x29
    r9 = t115;

    // 0x1400e5125: and r9d, 0xf5857
    r9 = t116;

    // 0x1400e512f: adc esi, 0
    rsi = t117;

    // 0x1400e5132: and rcx, r8
    rcx = t118;

    // 0x1400e5138: sbb esi, r9d
    rsi = t119;

    // 0x1400e513b: add esi, 0x27ac2b
    rsi = t120;

    // 0x1400e5141: shl rsi, 0x2a
    rsi = t121;

    // 0x1400e5145: or rsi, rcx
    rsi = t122;

    // 0x1400e5148: mov rdx, qword ptr [rbp - 8]
    rdx = v3074;

    // 0x1400e514c: sub rdx, rsi
    rdx = t123;

    // 0x1400e514f: mov rcx, rdx
    rcx = v5646;

    // 0x1400e5152: mov r13, rdx
    r13 = v5646;

    // 0x1400e5155: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4141;

    // 0x1400e5159: imul rcx, rdi
    rcx = t124;

    // 0x1400e515d: mov r10, qword ptr [rbp - 0x80]
    r10 = v4496;

    // 0x1400e5161: mov rdx, r10
    rdx = v5664;

    // 0x1400e5164: mov r9, qword ptr [rbp - 0x48]
    r9 = v4356;

    // 0x1400e5168: or rdx, r9
    rdx = t125;

    // 0x1400e516f: mov r14, qword ptr [rbp - 0x28]
    r14 = v2871;

    // 0x1400e5173: add r14, rax
    r14 = t126;

    // 0x1400e5176: mov r8, rax
    r8 = v5563;

    // 0x1400e5179: sub r8, rsi
    r8 = t127;

    // 0x1400e517c: mov r15, qword ptr [rbp - 0x38]
    r15 = v4976;

    // 0x1400e5180: or r15, qword ptr [rbp - 0x18]
    r15 = v4822;

    // 0x1400e5184: or r11, qword ptr [rbp - 0x10]
    r11 = v5336;

    // 0x1400e5188: mov rdx, r9
    rdx = v5668;

    // 0x1400e518b: or rdx, rdi
    rdx = t128;

    // 0x1400e518e: or rdx, r15
    rdx = v5726;

    // 0x1400e5191: mov rdi, r11
    rdi = v5717;

    // 0x1400e5194: or rdi, r10
    rdi = v5664;

    // 0x1400e5197: or rdi, rdx
    rdi = t129;

    // 0x1400e519a: imul rdi, r8
    rdi = t130;

    // 0x1400e519e: sub r8, rcx
    r8 = t131;

    // 0x1400e51a1: imul r8, qword ptr [rbp - 8]
    r8 = t132;

    // 0x1400e51a6: add r8, rcx
    r8 = t133;

    // 0x1400e51a9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2794;

    // 0x1400e51b5: mov r9, qword ptr [rbp - 0x60]
    r9 = v3156;

    // 0x1400e51bc: sub r13, r8
    r13 = t134;

    // 0x1400e51bf: sub r9, r8
    r9 = t135;

    // 0x1400e51c2: lea rcx, [r8 + rsi]
    rcx = t136;

    // 0x1400e51ca: add rcx, r13
    rcx = v5824;

    // 0x1400e51cd: sub r9, rsi
    r9 = t137;

    // 0x1400e51d0: sub r9, r13
    r9 = v5838;

    // 0x1400e51d7: add r9, rcx
    r9 = v5830;

    // 0x1400e51e4: lea rax, [r12 + r13]
    rax = t138;

    // 0x1400e51e8: add rax, 0xa5d2a
    rax = t139;

    // 0x1400e51f2: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x1400e520f: mov rax, qword ptr [rbp - 0xb0]
    rax = v2892;

    // 0x1400e5216: sub rax, r9
    rax = t140;

    // 0x1400e5219: mov rcx, r14
    rcx = v5690;

    // 0x1400e521c: sub rcx, r9
    rcx = t141;

    // 0x1400e5226: mov r8, rdx
    r8 = v5733;

    // 0x1400e5229: or r8, r10
    r8 = t142;

    // 0x1400e522c: mov r14, r10
    r14 = v5664;

    // 0x1400e522f: imul rax, r8
    rax = t143;

    // 0x1400e5233: sub rcx, rax
    rcx = t144;

    // 0x1400e5236: add r9, rax
    r9 = t145;

    // 0x1400e5243: add rdx, r9
    rdx = t146;

    // 0x1400e524a: add rdx, rcx
    rdx = v5983;

    // 0x1400e5252: add rdi, rsi
    rdi = t147;

    // 0x1400e525d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3156;

    // 0x1400e5261: mov rdx, rsi
    rdx = v6033;

    // 0x1400e5264: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3130;

    // 0x1400e526b: or rdx, r10
    rdx = v6037;

    // 0x1400e526e: lea rax, [rsi + r10]
    rax = v6037;

    // 0x1400e5272: mov rdi, rax
    rdi = v6046;

    // 0x1400e5282: mov r9, rsi
    r9 = v6033;

    // 0x1400e5288: and rdi, rdx
    rdi = t148;

    // 0x1400e528b: shr r10, 0x27
    r10 = t149;

    // 0x1400e5295: or ecx, r10d
    rcx = t150;

    // 0x1400e529b: adc esi, r10d
    rsi = t151;

    // 0x1400e52a4: sbb esi, ecx
    rsi = t152;

    // 0x1400e52a6: shl rsi, 0x27
    rsi = t153;

    // 0x1400e52aa: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3115;

    // 0x1400e52b1: sub rax, rcx
    rax = t154;

    // 0x1400e52b4: add rax, rsi
    rax = t155;

    // 0x1400e52bb: add rax, rcx
    rax = v6148;

    // 0x1400e52d3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3128;

    // 0x1400e52e7: mov rdx, rdi
    rdx = v6210;

    // 0x1400e52ea: mov r9, qword ptr [rbp - 0x50]
    r9 = v4141;

    // 0x1400e52ee: imul rdx, r9
    rdx = t156;

    // 0x1400e52f2: add rax, rdx
    rax = t157;

    // 0x1400e52f5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3669;

    // 0x1400e52fc: sub rsi, rax
    rsi = t158;

    // 0x1400e52ff: add rsi, rcx
    rsi = t159;

    // 0x1400e5302: imul rsi, qword ptr [rbp - 8]
    rsi = t160;

    // 0x1400e5307: sub rdi, rdx
    rdi = t161;

    // 0x1400e530a: or r15, r11
    r15 = v5717;

    // 0x1400e530d: sub rdi, rsi
    rdi = t162;

    // 0x1400e5314: add rsi, rax
    rsi = t163;

    // 0x1400e5321: add rax, rsi
    rax = t164;

    // 0x1400e5324: add rax, rdi
    rax = v6293;

    // 0x1400e532f: mov rax, qword ptr [rbp - 0x58]
    rax = v3087;

    // 0x1400e5333: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3143;

    // 0x1400e533a: sub rdx, rax
    rdx = t165;

    // 0x1400e533d: imul rdx, r8
    rdx = t166;

    // 0x1400e5341: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3169;

    // 0x1400e534b: add rax, rdx
    rax = t167;

    // 0x1400e534e: sub rcx, rdx
    rcx = t168;

    // 0x1400e5355: add rcx, rax
    rcx = v6346;

    // 0x1400e536a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4026;

    // 0x1400e5371: sub rax, rcx
    rax = t169;

    // 0x1400e5374: add rcx, qword ptr [rbp - 0x68]
    rcx = t170;

    // 0x1400e5378: mov rdx, rcx
    rdx = v6397;

    // 0x1400e5385: add rcx, rdx
    rcx = t171;

    // 0x1400e5388: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4822;

    // 0x1400e5390: add rcx, rax
    rcx = v6409;

    // 0x1400e53a5: imul rax, r9
    rax = t172;

    // 0x1400e53b3: imul rcx, r9
    rcx = t173;

    // 0x1400e53c1: add rdx, rcx
    rdx = t174;

    // 0x1400e53c4: imul rdx, qword ptr [rbp - 0x48]
    rdx = v6456;

    // 0x1400e53c9: sub rcx, rdx
    rcx = t175;

    // 0x1400e53d6: add rdi, rcx
    rdi = t176;

    // 0x1400e53d9: imul rdi, r14
    rdi = t177;

    // 0x1400e53dd: sub rcx, rdi
    rcx = t178;

    // 0x1400e53e0: add r13, rcx
    r13 = t179;

    // 0x1400e53e7: sub rcx, r13
    rcx = v6490;

    // 0x1400e53f4: lea r9, [rcx + rsi]
    r9 = t180;

    // 0x1400e53fd: sub rcx, r9
    rcx = v6510;

    // 0x1400e540a: add r10, rcx
    r10 = t181;

    // 0x1400e5412: sub rcx, r10
    rcx = v6526;

    // 0x1400e5415: add rcx, rsi
    rcx = t182;

    // 0x1400e541d: add rax, qword ptr [rbp - 0x70]
    rax = t183;

    // 0x1400e5421: add rax, rdx
    rax = t184;

    // 0x1400e5424: add rax, rdi
    rax = t185;

    // 0x1400e5427: add rax, r13
    rax = v6584;

    // 0x1400e542a: add rax, r9
    rax = v6592;

    // 0x1400e542d: add rax, r10
    rax = v6600;

    // 0x1400e5430: add rax, rcx
    rax = v6608;

    // 0x1400e543d: add rcx, rax
    rcx = t186;

    // 0x1400e5440: add rcx, qword ptr [rbp - 0x28]
    rcx = t187;

    // 0x1400e544b: pop rbp
    rbp = v2057;

    // 0x14042ba03: mov rsp, r12
    rsp = v5889;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5858;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5995;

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
    rsi = v6014;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6170;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6301;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6366;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042ba13: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t188;
    *(uint8_t*)0x7fff001fee4e = t189;
    *(uint8_t*)0x7fff001fee4d = t190;
    *(uint8_t*)0x7fff001fee4c = t191;
    *(uint8_t*)0x7fff001fee4b = t192;
    *(uint8_t*)0x7fff001fee4a = t193;
    *(uint8_t*)0x7fff001fee49 = t194;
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
    *(uint8_t*)0x7fff001fee77 = t195;
    *(uint8_t*)0x7fff001fee76 = t196;
    *(uint8_t*)0x7fff001fee75 = t197;
    *(uint8_t*)0x7fff001fee74 = t198;
    *(uint8_t*)0x7fff001fee73 = t199;
    *(uint8_t*)0x7fff001fee72 = t200;
    *(uint8_t*)0x7fff001fee71 = t201;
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
    *(uint8_t*)0x7fff001fee97 = t202;
    *(uint8_t*)0x7fff001fee96 = t203;
    *(uint8_t*)0x7fff001fee95 = t204;
    *(uint8_t*)0x7fff001fee94 = t205;
    *(uint8_t*)0x7fff001fee93 = t206;
    *(uint8_t*)0x7fff001fee92 = t207;
    *(uint8_t*)0x7fff001fee91 = t208;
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
    *(uint8_t*)0x7fff001feecf = t209;
    *(uint8_t*)0x7fff001feece = t210;
    *(uint8_t*)0x7fff001feecd = t211;
    *(uint8_t*)0x7fff001feecc = t212;
    *(uint8_t*)0x7fff001feecb = t213;
    *(uint8_t*)0x7fff001feeca = t214;
    *(uint8_t*)0x7fff001feec9 = t215;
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
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001fef2f = t223;
    *(uint8_t*)0x7fff001fef2e = t224;
    *(uint8_t*)0x7fff001fef2d = t225;
    *(uint8_t*)0x7fff001fef2c = t226;
    *(uint8_t*)0x7fff001fef2b = t227;
    *(uint8_t*)0x7fff001fef2a = t228;
    *(uint8_t*)0x7fff001fef29 = t229;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t230;
    *(uint8_t*)0x7fff001fef3e = t231;
    *(uint8_t*)0x7fff001fef3d = t232;
    *(uint8_t*)0x7fff001fef3c = t233;
    *(uint8_t*)0x7fff001fef3b = t234;
    *(uint8_t*)0x7fff001fef3a = t235;
    *(uint8_t*)0x7fff001fef39 = t236;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t237;
    *(uint8_t*)0x7fff001fef46 = t238;
    *(uint8_t*)0x7fff001fef45 = t239;
    *(uint8_t*)0x7fff001fef44 = t240;
    *(uint8_t*)0x7fff001fef43 = t241;
    *(uint8_t*)0x7fff001fef42 = t242;
    *(uint8_t*)0x7fff001fef41 = t243;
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
    *(uint8_t*)0x7fff001fef67 = t244;
    *(uint8_t*)0x7fff001fef66 = t245;
    *(uint8_t*)0x7fff001fef65 = t246;
    *(uint8_t*)0x7fff001fef64 = t247;
    *(uint8_t*)0x7fff001fef63 = t248;
    *(uint8_t*)0x7fff001fef62 = t249;
    *(uint8_t*)0x7fff001fef61 = t250;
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
    *(uint8_t*)0x7fff001fef97 = t251;
    *(uint8_t*)0x7fff001fef96 = t252;
    *(uint8_t*)0x7fff001fef95 = t253;
    *(uint8_t*)0x7fff001fef94 = t254;
    *(uint8_t*)0x7fff001fef93 = t255;
    *(uint8_t*)0x7fff001fef92 = t256;
    *(uint8_t*)0x7fff001fef91 = t257;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t258;
    *(uint8_t*)0x7fff001fef9e = t259;
    *(uint8_t*)0x7fff001fef9d = t260;
    *(uint8_t*)0x7fff001fef9c = t261;
    *(uint8_t*)0x7fff001fef9b = t262;
    *(uint8_t*)0x7fff001fef9a = t263;
    *(uint8_t*)0x7fff001fef99 = t264;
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
    *(uint8_t*)0x7fff001fefb7 = t265;
    *(uint8_t*)0x7fff001fefb6 = t266;
    *(uint8_t*)0x7fff001fefb5 = t267;
    *(uint8_t*)0x7fff001fefb4 = t268;
    *(uint8_t*)0x7fff001fefb3 = t269;
    *(uint8_t*)0x7fff001fefb2 = t270;
    *(uint8_t*)0x7fff001fefb1 = t271;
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

    // 0x14040bd35: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14288131e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14288132f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1400e47f4: push rbp
    *(uint8_t*)0x7fff001fee37 = t244;
    *(uint8_t*)0x7fff001fee36 = t245;
    *(uint8_t*)0x7fff001fee35 = t246;
    *(uint8_t*)0x7fff001fee34 = t247;
    *(uint8_t*)0x7fff001fee33 = t248;
    *(uint8_t*)0x7fff001fee32 = t249;
    *(uint8_t*)0x7fff001fee31 = t250;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400e481c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9187f9e18036ea88;

    // 0x1400e482b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2815;

    // 0x1400e4867: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2871;

    // 0x1400e4873: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t272;
    *(uint8_t*)0x7fff001fed86 = t273;
    *(uint8_t*)0x7fff001fed85 = t274;
    *(uint8_t*)0x7fff001fed84 = t275;
    *(uint8_t*)0x7fff001fed83 = t276;
    *(uint8_t*)0x7fff001fed82 = t277;
    *(uint8_t*)0x7fff001fed81 = t278;
    *(uint64_t*)0x7fff001fed80 = v2892;

    // 0x1400e48b5: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x29f2daabd424d06c;

    // 0x1400e48bc: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2968;

    // 0x1400e48ed: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xbf9ebbbbb5f6e9c0;

    // 0x1400e48f0: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x6e;
    *(uint8_t*)0x7fff001fee06 = 0x62;
    *(uint8_t*)0x7fff001fee05 = 0x51;
    *(uint8_t*)0x7fff001fee04 = 0xc;
    *(uint8_t*)0x7fff001fee03 = 0xf9;
    *(uint8_t*)0x7fff001fee02 = 0x1e;
    *(uint8_t*)0x7fff001fee01 = 0x6a;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1400e48f7: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3040;

    // 0x1400e4902: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x54;
    *(uint8_t*)0x7fff001fedce = 0xf;
    *(uint8_t*)0x7fff001fedcd = 0x25;
    *(uint8_t*)0x7fff001fedcc = 0x7f;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x2e;
    *(uint8_t*)0x7fff001fedc9 = 0x78;
    *(uint64_t*)0x7fff001fedc8 = v3061;

    // 0x1400e490b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t279;
    *(uint8_t*)0x7fff001fee2e = t280;
    *(uint8_t*)0x7fff001fee2d = t281;
    *(uint8_t*)0x7fff001fee2c = t282;
    *(uint8_t*)0x7fff001fee2b = t283;
    *(uint8_t*)0x7fff001fee2a = t284;
    *(uint8_t*)0x7fff001fee29 = t285;
    *(uint64_t*)0x7fff001fee28 = v3074;

    // 0x1400e4914: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3087;

    // 0x1400e4925: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t286;
    *(uint8_t*)0x7fff001fedbe = t287;
    *(uint8_t*)0x7fff001fedbd = t288;
    *(uint8_t*)0x7fff001fedbc = t289;
    *(uint8_t*)0x7fff001fedbb = t290;
    *(uint8_t*)0x7fff001fedba = t291;
    *(uint8_t*)0x7fff001fedb9 = t292;
    *(uint64_t*)0x7fff001fedb8 = v3102;

    // 0x1400e4931: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t293;
    *(uint8_t*)0x7fff001fed7e = t294;
    *(uint8_t*)0x7fff001fed7d = t295;
    *(uint8_t*)0x7fff001fed7c = t296;
    *(uint8_t*)0x7fff001fed7b = t297;
    *(uint8_t*)0x7fff001fed7a = t298;
    *(uint8_t*)0x7fff001fed79 = t299;
    *(uint64_t*)0x7fff001fed78 = v3115;

    // 0x1400e4948: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t300;
    *(uint8_t*)0x7fff001fed8e = t301;
    *(uint8_t*)0x7fff001fed8d = t302;
    *(uint8_t*)0x7fff001fed8c = t303;
    *(uint8_t*)0x7fff001fed8b = t304;
    *(uint8_t*)0x7fff001fed8a = t305;
    *(uint8_t*)0x7fff001fed89 = t306;
    *(uint64_t*)0x7fff001fed88 = v3130;

    // 0x1400e4957: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t307;
    *(uint8_t*)0x7fff001fed76 = t308;
    *(uint8_t*)0x7fff001fed75 = t309;
    *(uint8_t*)0x7fff001fed74 = t310;
    *(uint8_t*)0x7fff001fed73 = t311;
    *(uint8_t*)0x7fff001fed72 = t312;
    *(uint8_t*)0x7fff001fed71 = t313;
    *(uint64_t*)0x7fff001fed70 = v3143;

    // 0x1400e4962: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3156;

    // 0x1400e496a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3169;

    // 0x1400e4974: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1400e49b9: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2813;

    // 0x1400e49ce: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1400e49d8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3128;

    // 0x1400e4a94: cmp rbx, r14
    *(bytes<0>*)<sym> = v3374;

    // 0x1400e4a9b: cmp r9, r14
    *(bytes<0>*)<sym> = v3405;

    // 0x1400e4ac0: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e4ac9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e4add: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x49;
    *(uint8_t*)0x7fff001feda6 = 0x42;
    *(uint8_t*)0x7fff001feda5 = 0xc9;
    *(uint8_t*)0x7fff001feda4 = 0xeb;
    *(uint8_t*)0x7fff001feda3 = 0xb2;
    *(uint8_t*)0x7fff001feda2 = 0xaf;
    *(uint8_t*)0x7fff001feda1 = 0x30;
    *(uint64_t*)0x7fff001feda0 = v3669;

    // 0x1400e4c13: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t314;
    *(uint8_t*)0x7fff001fedae = t315;
    *(uint8_t*)0x7fff001fedad = t316;
    *(uint8_t*)0x7fff001fedac = t317;
    *(uint8_t*)0x7fff001fedab = t318;
    *(uint8_t*)0x7fff001fedaa = t319;
    *(uint8_t*)0x7fff001feda9 = t320;
    *(uint64_t*)0x7fff001feda8 = v4026;

    // 0x1400e4c66: cmp r9, rcx
    *(bytes<0>*)<sym> = t321;

    // 0x1400e4c71: and ecx, esi
    *(bytes<0>*)<sym> = t322;

    // 0x1400e4c76: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t323;
    *(uint8_t*)0x7fff001fede6 = t324;
    *(uint8_t*)0x7fff001fede5 = t325;
    *(uint8_t*)0x7fff001fede4 = t326;
    *(uint8_t*)0x7fff001fede3 = t327;
    *(uint8_t*)0x7fff001fede2 = t328;
    *(uint8_t*)0x7fff001fede1 = t329;
    *(uint64_t*)0x7fff001fede0 = v4141;

    // 0x1400e4d2f: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4356;

    // 0x1400e4d79: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0x49;
    *(uint8_t*)0x7fff001ff00e = 0x42;
    *(uint8_t*)0x7fff001ff00d = 0xc9;
    *(uint8_t*)0x7fff001ff00c = 0xeb;
    *(uint8_t*)0x7fff001ff00b = 0xb2;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0x30;
    *(uint64_t*)0x7fff001ff008 = v3782;

    // 0x1400e4d97: cmp r9, rax
    *(bytes<0>*)<sym> = t330;

    // 0x1400e4da2: movzx eax, dil
    *(bytes<0>*)<sym> = t331;
    *(bytes<0>*)<sym> = t332;

    // 0x1400e4da6: and ecx, eax
    *(bytes<0>*)<sym> = t333;

    // 0x1400e4dab: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t334;
    *(uint8_t*)0x7fff001fedb6 = t335;
    *(uint8_t*)0x7fff001fedb5 = t336;
    *(uint8_t*)0x7fff001fedb4 = t337;
    *(uint8_t*)0x7fff001fedb3 = t338;
    *(uint8_t*)0x7fff001fedb2 = t339;
    *(uint8_t*)0x7fff001fedb1 = t340;
    *(uint64_t*)0x7fff001fedb0 = v4496;

    // 0x1400e4ebe: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4822;

    // 0x1400e4f0b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x24ed527af693ee05;

    // 0x1400e4f44: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4976;

    // 0x1400e5071: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5336;

    // 0x1400e50dc: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5371;

    // 0x1400e5125: and r9d, 0xf5857
    *(bytes<0>*)<sym> = t341;

    // 0x1400e512c: cmp rdi, rdx
    *(bytes<0>*)<sym> = t342;

    // 0x1400e512f: adc esi, 0
    *(bytes<0>*)<sym> = t343;

    // 0x1400e5135: cmp rdi, rcx
    *(bytes<0>*)<sym> = t344;

    // 0x1400e5138: sbb esi, r9d
    *(bytes<0>*)<sym> = t345;

    // 0x1400e513b: add esi, 0x27ac2b
    *(bytes<0>*)<sym> = t346;

    // 0x1400e516b: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t347;
    *(uint8_t*)0x7fff001fee2e = t348;
    *(uint8_t*)0x7fff001fee2d = t349;
    *(uint8_t*)0x7fff001fee2c = t350;
    *(uint8_t*)0x7fff001fee2b = t351;
    *(uint8_t*)0x7fff001fee2a = t352;
    *(uint8_t*)0x7fff001fee29 = t353;
    *(uint64_t*)0x7fff001fee28 = v5670;

    // 0x1400e51ee: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t354;
    *(uint8_t*)0x7fff001fee0e = t355;
    *(uint8_t*)0x7fff001fee0d = t356;
    *(uint8_t*)0x7fff001fee0c = t357;
    *(uint8_t*)0x7fff001fee0b = t358;
    *(uint8_t*)0x7fff001fee0a = t359;
    *(uint8_t*)0x7fff001fee09 = t360;
    *(uint64_t*)0x7fff001fee08 = v5870;

    // 0x1400e51f9: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t354;
    *(uint8_t*)0x7fff001fee46 = t355;
    *(uint8_t*)0x7fff001fee45 = t356;
    *(uint8_t*)0x7fff001fee44 = t357;
    *(uint8_t*)0x7fff001fee43 = t358;
    *(uint8_t*)0x7fff001fee42 = t359;
    *(uint8_t*)0x7fff001fee41 = t360;
    *(uint64_t*)0x7fff001fee40 = v5870;

    // 0x1400e51fd: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
    *(uint64_t*)0x7fff001fee48 = v5858;

    // 0x1400e524d: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t368;
    *(uint8_t*)0x7fff001fee76 = t369;
    *(uint8_t*)0x7fff001fee75 = t370;
    *(uint8_t*)0x7fff001fee74 = t371;
    *(uint8_t*)0x7fff001fee73 = t372;
    *(uint8_t*)0x7fff001fee72 = t373;
    *(uint8_t*)0x7fff001fee71 = t374;
    *(uint64_t*)0x7fff001fee70 = v5995;

    // 0x1400e5255: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t375;
    *(uint8_t*)0x7fff001feece = t376;
    *(uint8_t*)0x7fff001feecd = t377;
    *(uint8_t*)0x7fff001feecc = t378;
    *(uint8_t*)0x7fff001feecb = t379;
    *(uint8_t*)0x7fff001feeca = t380;
    *(uint8_t*)0x7fff001feec9 = t381;
    *(uint64_t*)0x7fff001feec8 = v6014;

    // 0x1400e5295: or ecx, r10d
    *(bytes<0>*)<sym> = t382;

    // 0x1400e5298: cmp rdi, r9
    *(bytes<0>*)<sym> = v6069;

    // 0x1400e529b: adc esi, r10d
    *(bytes<0>*)<sym> = t383;

    // 0x1400e52a1: cmp rdi, rax
    *(bytes<0>*)<sym> = v6069;

    // 0x1400e52a4: sbb esi, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x1400e52be: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t385;
    *(uint8_t*)0x7fff001fef2e = t386;
    *(uint8_t*)0x7fff001fef2d = t387;
    *(uint8_t*)0x7fff001fef2c = t388;
    *(uint8_t*)0x7fff001fef2b = t389;
    *(uint8_t*)0x7fff001fef2a = t390;
    *(uint8_t*)0x7fff001fef29 = t391;
    *(uint64_t*)0x7fff001fef28 = v6170;

    // 0x1400e5327: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t392;
    *(uint8_t*)0x7fff001fef36 = t393;
    *(uint8_t*)0x7fff001fef35 = t394;
    *(uint8_t*)0x7fff001fef34 = t395;
    *(uint8_t*)0x7fff001fef33 = t396;
    *(uint8_t*)0x7fff001fef32 = t397;
    *(uint8_t*)0x7fff001fef31 = t398;
    *(uint64_t*)0x7fff001fef30 = v6301;

    // 0x1400e5358: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t399;
    *(uint8_t*)0x7fff001fefb6 = t400;
    *(uint8_t*)0x7fff001fefb5 = t401;
    *(uint8_t*)0x7fff001fefb4 = t402;
    *(uint8_t*)0x7fff001fefb3 = t403;
    *(uint8_t*)0x7fff001fefb2 = t404;
    *(uint8_t*)0x7fff001fefb1 = t405;
    *(uint64_t*)0x7fff001fefb0 = v6366;

    // 0x1400e5393: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t406;
    *(uint8_t*)0x7fff001fefde = t407;
    *(uint8_t*)0x7fff001fefdd = t408;
    *(uint8_t*)0x7fff001fefdc = t409;
    *(uint8_t*)0x7fff001fefdb = t410;
    *(uint8_t*)0x7fff001fefda = t411;
    *(uint8_t*)0x7fff001fefd9 = t412;
    *(uint64_t*)0x7fff001fefd8 = v6423;

    // 0x14042ba06: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x14042ba0b;

    // 0x14042ba13: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x14042ba17;

    // 0x4942c9ebb2af304b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t413;
    *(uint8_t*)0x4942c9ebb2af304b = t413;

    // 0x4942c9ebb2af304d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t414;
    *(uint8_t*)0x4942c9ebb2af304b = t414;

    // 0x4942c9ebb2af304f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t415;
    *(uint8_t*)0x4942c9ebb2af304b = t415;

    // 0x4942c9ebb2af3051: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t416;
    *(uint8_t*)0x4942c9ebb2af304b = t416;

    // 0x4942c9ebb2af3053: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t417;
    *(uint8_t*)0x4942c9ebb2af304b = t417;

    // 0x4942c9ebb2af3055: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t418;
    *(uint8_t*)0x4942c9ebb2af304b = t418;

    // 0x4942c9ebb2af3057: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t419;
    *(uint8_t*)0x4942c9ebb2af304b = t419;

    // 0x4942c9ebb2af3059: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t420;
    *(uint8_t*)0x4942c9ebb2af304b = t420;

    // 0x4942c9ebb2af305b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t421;
    *(uint8_t*)0x4942c9ebb2af304b = t421;

    // 0x4942c9ebb2af305d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t422;
    *(uint8_t*)0x4942c9ebb2af304b = t422;

    // 0x4942c9ebb2af305f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t423;
    *(uint8_t*)0x4942c9ebb2af304b = t423;

    // 0x4942c9ebb2af3061: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t424;
    *(uint8_t*)0x4942c9ebb2af304b = t424;

    // 0x4942c9ebb2af3063: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t425;
    *(uint8_t*)0x4942c9ebb2af304b = t425;

    // 0x4942c9ebb2af3065: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t426;
    *(uint8_t*)0x4942c9ebb2af304b = t426;

    // 0x4942c9ebb2af3067: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t427;
    *(uint8_t*)0x4942c9ebb2af304b = t427;

    // 0x4942c9ebb2af3069: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t428;
    *(uint8_t*)0x4942c9ebb2af304b = t428;

    // 0x4942c9ebb2af306b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t429;
    *(uint8_t*)0x4942c9ebb2af304b = t429;

    // 0x4942c9ebb2af306d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t430;
    *(uint8_t*)0x4942c9ebb2af304b = t430;

    // 0x4942c9ebb2af306f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t431;
    *(uint8_t*)0x4942c9ebb2af304b = t431;

    // 0x4942c9ebb2af3071: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t432;
    *(uint8_t*)0x4942c9ebb2af304b = t432;

    // 0x4942c9ebb2af3073: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t433;
    *(uint8_t*)0x4942c9ebb2af304b = t433;

    // 0x4942c9ebb2af3075: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t434;
    *(uint8_t*)0x4942c9ebb2af304b = t434;

    // 0x4942c9ebb2af3077: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t435;
    *(uint8_t*)0x4942c9ebb2af304b = t435;

    // 0x4942c9ebb2af3079: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t436;
    *(uint8_t*)0x4942c9ebb2af304b = t436;

    // 0x4942c9ebb2af307b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t437;
    *(uint8_t*)0x4942c9ebb2af304b = t437;

    // 0x4942c9ebb2af307d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t438;
    *(uint8_t*)0x4942c9ebb2af304b = t438;

    // 0x4942c9ebb2af307f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t439;
    *(uint8_t*)0x4942c9ebb2af304b = t439;

    // 0x4942c9ebb2af3081: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t440;
    *(uint8_t*)0x4942c9ebb2af304b = t440;

    // 0x4942c9ebb2af3083: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t441;
    *(uint8_t*)0x4942c9ebb2af304b = t441;

    // 0x4942c9ebb2af3085: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t442;
    *(uint8_t*)0x4942c9ebb2af304b = t442;

    // 0x4942c9ebb2af3087: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t443;
    *(uint8_t*)0x4942c9ebb2af304b = t443;

    // 0x4942c9ebb2af3089: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t444;
    *(uint8_t*)0x4942c9ebb2af304b = t444;

    // 0x4942c9ebb2af308b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t445;
    *(uint8_t*)0x4942c9ebb2af304b = t445;

    // 0x4942c9ebb2af308d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t446;
    *(uint8_t*)0x4942c9ebb2af304b = t446;

    // 0x4942c9ebb2af308f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t447;
    *(uint8_t*)0x4942c9ebb2af304b = t447;

    // 0x4942c9ebb2af3091: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t448;
    *(uint8_t*)0x4942c9ebb2af304b = t448;

    // 0x4942c9ebb2af3093: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t449;
    *(uint8_t*)0x4942c9ebb2af304b = t449;

    // 0x4942c9ebb2af3095: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t450;
    *(uint8_t*)0x4942c9ebb2af304b = t450;

    // 0x4942c9ebb2af3097: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t451;
    *(uint8_t*)0x4942c9ebb2af304b = t451;

    // 0x4942c9ebb2af3099: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t452;
    *(uint8_t*)0x4942c9ebb2af304b = t452;

    // 0x4942c9ebb2af309b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t453;
    *(uint8_t*)0x4942c9ebb2af304b = t453;

    // 0x4942c9ebb2af309d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t454;
    *(uint8_t*)0x4942c9ebb2af304b = t454;

    // 0x4942c9ebb2af309f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t455;
    *(uint8_t*)0x4942c9ebb2af304b = t455;
```
