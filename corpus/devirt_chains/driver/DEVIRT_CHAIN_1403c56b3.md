# Devirtualized pseudocode — chain driver_1403c56b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c56b3` |
| seed | `0x12f292f95f797f98` |
| insns_emulated | `3367` |
| expected_insns | `866` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xde58d16003fdee30` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 860 |
| raw mem_writes | 5903 |
| stmts after lifting | 2031 |
| constant-only writes before fold | 1142 |
| constant-only writes after fold  | 1142 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 562 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0xde58d16003fddb60
   rcx = 0xea54b9366ba425e6
   rdx = 0xa90d9c777f4c710c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xde58d16003fdee32
```

## CSE common sub-expressions

```
    t1 = (v3559 + v3540)
    t2 = (v3580 + v3540)
    t3 = (v3866 ^ v3864)
    t4 = (v3868 * v3864)
    t5 = (v3879 >> 0x3c)
    t6 = (v3907 >> 0x4)
    t7 = zext<?>(v3918)
    t8 = (v3911 >> (zext<64>(extract<7:0>(v3881)) & 0x3f))
    t9 = (v3921 ^ v3875)
   t10 = (v3937 ^ v3935)
   t11 = (v3939 * v3935)
   t12 = (v3950 >> 0x3c)
   t13 = (v3959 >> 0x4)
   t14 = zext<?>(v3970)
   t15 = (v3963 >> (zext<64>(extract<7:0>(v3952)) & 0x3f))
   t16 = (v3928 * v3864)
   t17 = (v3973 ^ v3946)
   t18 = (v3984 * v3935)
   t19 = (v3991 ^ v3980)
   t20 = (v4004 ^ v4002)
   t21 = (v4006 * v4002)
   t22 = (v4017 >> 0x3c)
   t23 = (v4026 >> 0x4)
   t24 = zext<?>(v4037)
   t25 = (v4030 >> (zext<64>(extract<7:0>(v4019)) & 0x3f))
   t26 = (v4047 ^ v3995)
   t27 = (v4040 ^ v4013)
   t28 = (v4056 * v4002)
   t29 = (v4063 ^ v3980)
   t30 = (v4074 ^ v4067)
   t31 = (v4076 | v4049)
   t32 = concat(0x0, ((v4130 == 1) ? 0x1 : 0x0))
   t33 = (v4143 ^ v4141)
   t34 = (v4145 * v4141)
   t35 = (v4156 >> 0x3c)
   t36 = (v4165 >> 0x4)
   t37 = zext<?>(v4176)
   t38 = (v4169 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t39 = (v4179 ^ v4152)
   t40 = (v4186 * v4141)
   t41 = (v4193 ^ v3980)
   t42 = concat(0x0, ((v4219 == 1) ? 0x1 : 0x0))
   t43 = (v3745 ^ v4225)
   t44 = (v4227 * v4225)
   t45 = (v4238 >> 0x3c)
   t46 = (v4247 >> 0x4)
   t47 = zext<?>(v4258)
   t48 = (v4251 >> (zext<64>(extract<7:0>(v4240)) & 0x3f))
   t49 = (v4261 ^ v4234)
   t50 = (v4288 * v4225)
   t51 = (v4295 ^ v3980)
   t52 = (v4335 + v4327)
   t53 = (v4349 ^ v4345)
   t54 = (v4351 * v4345)
   t55 = (v4362 >> 0x3c)
   t56 = (v4388 >> 0x20)
   t57 = zext<?>(v4399)
   t58 = (v4392 >> (zext<64>(extract<7:0>(v4364)) & 0x3f))
   t59 = (v4402 ^ v4358)
   t60 = (v4421 * v4345)
   t61 = (v4434 ^ v4432)
   t62 = (v4438 * v4432)
   t63 = (v4449 >> 0x3c)
   t64 = (v4458 >> 0x20)
   t65 = zext<?>(v4469)
   t66 = (v4462 >> (zext<64>(extract<7:0>(v4451)) & 0x3f))
   t67 = (v4472 ^ v4445)
   t68 = (v4479 * v4432)
   t69 = (v4486 ^ v4428)
   t70 = (v4497 ^ v4490)
   t71 = (v4521 ^ v4519)
   t72 = (v4523 * v4519)
   t73 = (v4534 >> 0x3c)
   t74 = (v4543 >> 0x20)
   t75 = zext<?>(v4554)
   t76 = (v4547 >> (zext<64>(extract<7:0>(v4536)) & 0x3f))
   t77 = (v4557 ^ v4530)
   t78 = (v4564 * v4519)
   t79 = (v4571 ^ v4428)
   t80 = (v4582 ^ v4575)
   t81 = (v4642 | v4584)
   t82 = concat(extract<63:8>(v4530), ((v4649 == 1) ? 0x1 : 0x0))
   t83 = (v4657 ^ v4653)
   t84 = (v4659 * v4653)
   t85 = (v4670 >> 0x3c)
   t86 = (v4679 >> 0x20)
   t87 = zext<?>(v4690)
   t88 = (v4683 >> (zext<64>(extract<7:0>(v4672)) & 0x3f))
   t89 = concat(extract<63:8>(v4530), 0x0)
   t90 = (v4693 ^ v4666)
   t91 = (v4707 * v4653)
   t92 = (v4714 ^ v4428)
   t93 = (v4725 ^ v4718)
   t94 = concat(0x0, ((v4739 == 1) ? 0x1 : 0x0))
   t95 = (v4758 ^ v4756)
   t96 = (v4760 * v4756)
   t97 = (v4771 >> 0x3c)
   t98 = (v4780 >> 0x20)
   t99 = zext<?>(v4791)
  t100 = (v4784 >> (zext<64>(extract<7:0>(v4773)) & 0x3f))
  t101 = (v4794 ^ v4767)
  t102 = (v4821 * v4756)
  t103 = (v4828 ^ v4428)
  t104 = (v4920 + v4847)
  t105 = (v5731 - v5661)
  t106 = zext<?>(v6006)
  t107 = zext<?>(v6009)
  t108 = zext<?>(v6017)
  t109 = zext<?>(v6026)
  t110 = zext<?>(v6031)
  t111 = zext<?>(v6039)
  t112 = zext<?>(v6048)
  t113 = zext<?>(v6051)
  t114 = zext<?>(v6060)
  t115 = (v6068 >> 0x1a)
  t116 = (v6077 >> 0x19)
  t117 = zext<?>(v6086)
  t118 = concat(0x0, ((v6103 == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, (((~(v6120) & ~(v6124)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v6128)
  t121 = zext<?>(v6139)
  t122 = zext<?>(v6144)
  t123 = zext<?>(v6152)
  t124 = zext<?>(v6161)
  t125 = zext<?>(v6170)
  t126 = (v6162 << 0x1a)
  t127 = (v6061 | v6178)
  t128 = (v6192 >> 0x34)
  t129 = (v6201 >> 0x33)
  t130 = zext<?>(v6210)
  t131 = concat(0x0, ((v6227 == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, ((v6247 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6251)
  t134 = zext<?>(v6259)
  t135 = zext<?>(v6267)
  t136 = zext<?>(v6275)
  t137 = concat(0x0, ((v6296 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v6300)
  t139 = concat(0x0, (((~(v6317) & ~(v6321)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v6325)
  t141 = zext<?>(v6333)
  t142 = zext<?>(v6342)
  t143 = zext<?>(v6351)
  t144 = (v6360 & v6185)
  t145 = zext<?>(v6369)
  t146 = (v6370 << 0x34)
  t147 = (v6362 | v6378)
  t148 = (v6392 | v4499)
  t149 = concat(extract<63:8>(v6145), 0x1)
  t150 = (v6394 | v4584)
  t151 = concat(0x7fff001ff0, ((v6421 == 0) ? 0x1 : 0x0))
  t152 = concat(0x7fff001ff0, (((v6421 == 0) ? 0x1 : 0x0) | 0x1))
  t153 = concat(0x7fff001ff0, ((((v6421 == 0) ? 0x1 : 0x0) | 0x1) & 0x6f))
  t154 = zext<?>(v6479)
  t155 = (v6489 - v6385)
  t156 = (v6491 * v6482)
  t157 = (v6499 + v6385)
  t158 = (v6533 ^ v6004)
  t159 = (v6584 - v6541)
  t160 = (v6611 - v6541)
  t161 = (v6870 - v6856)
  t162 = (v6890 + v6888)
  t163 = (v7197 * v7195)
  t164 = (v7203 >> 0x20)
  t165 = (v7212 >> 0x3c)
  t166 = (v7205 >> (zext<64>(extract<7:0>(v7214)) & 0x3f))
  t167 = (v7221 ^ v7199)
  t168 = (v7228 * v7195)
  t169 = (v7235 ^ v7111)
  t170 = (v7259 * v7239)
  t171 = (v7265 ^ v7111)
  t172 = (v7267 ^ v7261)
  t173 = (v7239 * v7193)
  t174 = (v7285 - v7281)
  t175 = extract<63:56>(v2048)
  t176 = extract<55:48>(v2048)
  t177 = extract<47:40>(v2048)
  t178 = extract<39:32>(v2048)
  t179 = extract<31:24>(v2048)
  t180 = extract<23:16>(v2048)
  t181 = extract<15:8>(v2048)
  t182 = extract<63:56>(v2050)
  t183 = extract<55:48>(v2050)
  t184 = extract<47:40>(v2050)
  t185 = extract<39:32>(v2050)
  t186 = extract<31:24>(v2050)
  t187 = extract<23:16>(v2050)
  t188 = extract<15:8>(v2050)
  t189 = extract<63:56>(v2054)
  t190 = extract<55:48>(v2054)
  t191 = extract<47:40>(v2054)
  t192 = extract<39:32>(v2054)
  t193 = extract<31:24>(v2054)
  t194 = extract<23:16>(v2054)
  t195 = extract<15:8>(v2054)
  t196 = extract<63:56>(v2058)
  t197 = extract<55:48>(v2058)
  t198 = extract<47:40>(v2058)
  t199 = extract<39:32>(v2058)
  t200 = extract<31:24>(v2058)
  t201 = extract<23:16>(v2058)
  t202 = extract<15:8>(v2058)
  t203 = extract<63:56>(v2056)
  t204 = extract<55:48>(v2056)
  t205 = extract<47:40>(v2056)
  t206 = extract<39:32>(v2056)
  t207 = extract<31:24>(v2056)
  t208 = extract<23:16>(v2056)
  t209 = extract<15:8>(v2056)
  t210 = extract<63:56>(v2051)
  t211 = extract<55:48>(v2051)
  t212 = extract<47:40>(v2051)
  t213 = extract<39:32>(v2051)
  t214 = extract<31:24>(v2051)
  t215 = extract<23:16>(v2051)
  t216 = extract<15:8>(v2051)
  t217 = extract<63:56>(v2053)
  t218 = extract<55:48>(v2053)
  t219 = extract<47:40>(v2053)
  t220 = extract<39:32>(v2053)
  t221 = extract<31:24>(v2053)
  t222 = extract<23:16>(v2053)
  t223 = extract<15:8>(v2053)
  t224 = extract<63:56>(v2055)
  t225 = extract<55:48>(v2055)
  t226 = extract<47:40>(v2055)
  t227 = extract<39:32>(v2055)
  t228 = extract<31:24>(v2055)
  t229 = extract<23:16>(v2055)
  t230 = extract<15:8>(v2055)
  t231 = extract<63:56>(v2057)
  t232 = extract<55:48>(v2057)
  t233 = extract<47:40>(v2057)
  t234 = extract<39:32>(v2057)
  t235 = extract<31:24>(v2057)
  t236 = extract<23:16>(v2057)
  t237 = extract<15:8>(v2057)
  t238 = extract<63:56>(v2403)
  t239 = extract<55:48>(v2403)
  t240 = extract<47:40>(v2403)
  t241 = extract<39:32>(v2403)
  t242 = extract<31:24>(v2403)
  t243 = extract<23:16>(v2403)
  t244 = extract<15:8>(v2403)
  t245 = extract<63:56>(v2059)
  t246 = extract<55:48>(v2059)
  t247 = extract<47:40>(v2059)
  t248 = extract<39:32>(v2059)
  t249 = extract<31:24>(v2059)
  t250 = extract<23:16>(v2059)
  t251 = extract<15:8>(v2059)
  t252 = extract<63:56>(v2049)
  t253 = extract<55:48>(v2049)
  t254 = extract<47:40>(v2049)
  t255 = extract<39:32>(v2049)
  t256 = extract<31:24>(v2049)
  t257 = extract<23:16>(v2049)
  t258 = extract<15:8>(v2049)
  t259 = extract<63:56>(v3561)
  t260 = extract<55:48>(v3561)
  t261 = extract<47:40>(v3561)
  t262 = extract<39:32>(v3561)
  t263 = extract<31:24>(v3561)
  t264 = extract<23:16>(v3561)
  t265 = extract<15:8>(v3561)
  t266 = extract<63:56>(v3582)
  t267 = extract<55:48>(v3582)
  t268 = extract<47:40>(v3582)
  t269 = extract<39:32>(v3582)
  t270 = extract<31:24>(v3582)
  t271 = extract<23:16>(v3582)
  t272 = extract<15:8>(v3582)
  t273 = extract<63:56>(v3732)
  t274 = extract<55:48>(v3732)
  t275 = extract<47:40>(v3732)
  t276 = extract<39:32>(v3732)
  t277 = extract<31:24>(v3732)
  t278 = extract<23:16>(v3732)
  t279 = extract<15:8>(v3732)
  t280 = extract<63:56>(v3747)
  t281 = extract<55:48>(v3747)
  t282 = extract<47:40>(v3747)
  t283 = extract<39:32>(v3747)
  t284 = extract<31:24>(v3747)
  t285 = extract<23:16>(v3747)
  t286 = extract<15:8>(v3747)
  t287 = extract<63:56>(v3760)
  t288 = extract<55:48>(v3760)
  t289 = extract<47:40>(v3760)
  t290 = extract<39:32>(v3760)
  t291 = extract<31:24>(v3760)
  t292 = extract<23:16>(v3760)
  t293 = extract<15:8>(v3760)
  t294 = extract<63:56>(v3773)
  t295 = extract<55:48>(v3773)
  t296 = extract<47:40>(v3773)
  t297 = extract<39:32>(v3773)
  t298 = extract<31:24>(v3773)
  t299 = extract<23:16>(v3773)
  t300 = extract<15:8>(v3773)
  t301 = extract<63:56>(v3786)
  t302 = extract<55:48>(v3786)
  t303 = extract<47:40>(v3786)
  t304 = extract<39:32>(v3786)
  t305 = extract<31:24>(v3786)
  t306 = extract<23:16>(v3786)
  t307 = extract<15:8>(v3786)
  t308 = extract<31:0>(v3881)
  t309 = extract<31:0>(v3952)
  t310 = extract<31:0>(v4019)
  t311 = extract<31:0>(v4158)
  t312 = (v4197 - v4204)
  t313 = extract<31:0>(v4240)
  t314 = extract<63:56>(v4299)
  t315 = extract<55:48>(v4299)
  t316 = extract<47:40>(v4299)
  t317 = extract<39:32>(v4299)
  t318 = extract<31:24>(v4299)
  t319 = extract<23:16>(v4299)
  t320 = extract<15:8>(v4299)
  t321 = extract<31:0>(v4364)
  t322 = extract<31:0>(v4451)
  t323 = extract<63:56>(v4499)
  t324 = extract<55:48>(v4499)
  t325 = extract<47:40>(v4499)
  t326 = extract<39:32>(v4499)
  t327 = extract<31:24>(v4499)
  t328 = extract<23:16>(v4499)
  t329 = extract<15:8>(v4499)
  t330 = extract<31:0>(v4536)
  t331 = extract<63:56>(v4584)
  t332 = extract<55:48>(v4584)
  t333 = extract<47:40>(v4584)
  t334 = extract<39:32>(v4584)
  t335 = extract<31:24>(v4584)
  t336 = extract<23:16>(v4584)
  t337 = extract<15:8>(v4584)
  t338 = extract<31:0>(v4672)
  t339 = extract<63:56>(v4734)
  t340 = extract<55:48>(v4734)
  t341 = extract<47:40>(v4734)
  t342 = extract<39:32>(v4734)
  t343 = extract<31:24>(v4734)
  t344 = extract<23:16>(v4734)
  t345 = extract<15:8>(v4734)
  t346 = extract<31:0>(v4773)
  t347 = extract<31:0>(v6004)
  t348 = (v6006 & 0x7a1dfb)
  t349 = (v6009 + v6009)
  t350 = extract<31:0>((v6004 + v6002))
  t351 = (v6026 & 0x3ffffff)
  t352 = -(v6017)
  t353 = extract<31:0>((v6004 + v6040))
  t354 = (v6048 + 0x7a1dfb)
  t355 = (v6051 & 0x3ffffff)
  t356 = (extract<31:0>(v6079) & 0x1bca75a)
  t357 = (v6031 - 0x7a1dfb)
  t358 = (v6060 - v6031)
  t359 = (extract<31:0>(v6070) + extract<31:0>(v6109))
  t360 = extract<31:0>((v6129 + v6137))
  t361 = (v6139 & 0x3ffffff)
  t362 = (v6139 - v6086)
  t363 = (v6152 - extract<31:0>(v6126))
  t364 = (0x3ffffff & v6161)
  t365 = (extract<31:0>(v6203) & 0x63b)
  t366 = (v6144 - 0x2de53ad)
  t367 = (v6128 & 0x3ffffff)
  t368 = (extract<31:0>(v6249) & extract<31:0>(v6109))
  t369 = (v6251 | extract<31:0>(v6233))
  t370 = (v6086 | extract<31:0>(v6126))
  t371 = -(v6267)
  t372 = (v6275 & 0x3ffffff)
  t373 = (extract<31:0>(v6298) & extract<31:0>(v6126))
  t374 = (v6170 - v6144)
  t375 = (extract<31:0>(v6323) | v6300)
  t376 = (v6325 + v6210)
  t377 = (v6259 + extract<31:0>(v6194))
  t378 = (v6342 - v6333)
  t379 = (v6351 + 0xb1d)
  t380 = ((((v6421 == 0) ? 0x1 : 0x0) | 0x1) & 0x6f)
  t381 = zext<?>(v6478)
  t382 = extract<63:56>(v6503)
  t383 = extract<55:48>(v6503)
  t384 = extract<47:40>(v6503)
  t385 = extract<39:32>(v6503)
  t386 = extract<31:24>(v6503)
  t387 = extract<23:16>(v6503)
  t388 = extract<15:8>(v6503)
  t389 = extract<63:56>(v6586)
  t390 = extract<55:48>(v6586)
  t391 = extract<47:40>(v6586)
  t392 = extract<39:32>(v6586)
  t393 = extract<31:24>(v6586)
  t394 = extract<23:16>(v6586)
  t395 = extract<15:8>(v6586)
  t396 = extract<63:56>(v6833)
  t397 = extract<55:48>(v6833)
  t398 = extract<47:40>(v6833)
  t399 = extract<39:32>(v6833)
  t400 = extract<31:24>(v6833)
  t401 = extract<23:16>(v6833)
  t402 = extract<15:8>(v6833)
  t403 = extract<63:56>(v7067)
  t404 = extract<55:48>(v7067)
  t405 = extract<47:40>(v7067)
  t406 = extract<39:32>(v7067)
  t407 = extract<31:24>(v7067)
  t408 = extract<23:16>(v7067)
  t409 = extract<15:8>(v7067)
  t410 = extract<63:56>(v7075)
  t411 = extract<55:48>(v7075)
  t412 = extract<47:40>(v7075)
  t413 = extract<39:32>(v7075)
  t414 = extract<31:24>(v7075)
  t415 = extract<23:16>(v7075)
  t416 = extract<15:8>(v7075)
  t417 = extract<63:56>(v7107)
  t418 = extract<55:48>(v7107)
  t419 = extract<47:40>(v7107)
  t420 = extract<39:32>(v7107)
  t421 = extract<31:24>(v7107)
  t422 = extract<23:16>(v7107)
  t423 = extract<15:8>(v7107)
  t424 = extract<63:56>(v7105)
  t425 = extract<55:48>(v7105)
  t426 = extract<47:40>(v7105)
  t427 = extract<39:32>(v7105)
  t428 = extract<31:24>(v7105)
  t429 = extract<23:16>(v7105)
  t430 = extract<15:8>(v7105)
  t431 = extract<7:0>(v7287)
  t432 = (0x2 * extract<7:0>(v7287))
  t433 = (0x3 * extract<7:0>(v7287))
  t434 = (0x4 * extract<7:0>(v7287))
  t435 = (0x5 * extract<7:0>(v7287))
  t436 = (0x6 * extract<7:0>(v7287))
  t437 = (0x7 * extract<7:0>(v7287))
  t438 = (0x8 * extract<7:0>(v7287))
  t439 = (0x9 * extract<7:0>(v7287))
  t440 = (0xa * extract<7:0>(v7287))
  t441 = (0xb * extract<7:0>(v7287))
  t442 = (0xc * extract<7:0>(v7287))
  t443 = (0xd * extract<7:0>(v7287))
  t444 = (0xe * extract<7:0>(v7287))
  t445 = (0xf * extract<7:0>(v7287))
  t446 = (0x10 * extract<7:0>(v7287))
  t447 = (0x11 * extract<7:0>(v7287))
  t448 = (0x12 * extract<7:0>(v7287))
  t449 = (0x13 * extract<7:0>(v7287))
  t450 = (0x14 * extract<7:0>(v7287))
  t451 = (0x15 * extract<7:0>(v7287))
  t452 = (0x16 * extract<7:0>(v7287))
  t453 = (0x17 * extract<7:0>(v7287))
  t454 = (0x18 * extract<7:0>(v7287))
  t455 = (0x19 * extract<7:0>(v7287))
  t456 = (0x1a * extract<7:0>(v7287))
  t457 = (0x1b * extract<7:0>(v7287))
  t458 = (0x1c * extract<7:0>(v7287))
  t459 = (0x1d * extract<7:0>(v7287))
  t460 = (0x1e * extract<7:0>(v7287))
  t461 = (0x1f * extract<7:0>(v7287))
  t462 = (0x20 * extract<7:0>(v7287))
  t463 = (0x21 * extract<7:0>(v7287))
  t464 = (0x22 * extract<7:0>(v7287))
  t465 = (0x23 * extract<7:0>(v7287))
  t466 = (0x24 * extract<7:0>(v7287))
  t467 = (0x25 * extract<7:0>(v7287))
  t468 = (0x26 * extract<7:0>(v7287))
  t469 = (0x27 * extract<7:0>(v7287))
  t470 = (0x28 * extract<7:0>(v7287))
  t471 = (0x29 * extract<7:0>(v7287))
  t472 = (0x2a * extract<7:0>(v7287))
  t473 = (0x2b * extract<7:0>(v7287))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14237a4d7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409f4e66: mov rbp, rsp
    rbp = v2783;

    // 0x1409f4e70: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1409f4e78: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1409f4eb0: mov r9, rdi
    r9 = v2847;

    // 0x1409f4ec1: mov rdi, rdx
    rdi = v2864;

    // 0x1409f4ed4: mov rdi, rsi
    rdi = v2884;

    // 0x1409f4f00: mov r11, r10
    r11 = v2929;

    // 0x1409f4f13: sub r9, rdi
    r9 = v2942;

    // 0x1409f4f27: mov r15, r11
    r15 = v2931;

    // 0x1409f4f42: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1409f4f51: sub rsi, rdi
    rsi = v2884;

    // 0x1409f4f54: sub rsi, r10
    rsi = v3017;

    // 0x1409f4f5e: add r8, rdi
    r8 = v3037;

    // 0x1409f4f61: add r8, r10
    r8 = v3045;

    // 0x1409f4f64: add r8, rsi
    r8 = v3053;

    // 0x1409f4f81: mov r10, rbx
    r10 = v2807;

    // 0x1409f4fac: add r13, r9
    r13 = v3132;

    // 0x1409f4fbf: mov rdi, rsi
    rdi = v3150;

    // 0x1409f4fd5: imul rcx, rsi
    rcx = v3169;

    // 0x1409f4ff4: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1409f500d: mov rsi, rbx
    rsi = v3237;

    // 0x1409f5010: xor rsi, rdi
    rsi = v3258;

    // 0x1409f5017: mov rdx, rsi
    rdx = v3269;

    // 0x1409f5025: mov r10, rsi
    r10 = v3269;

    // 0x1409f502f: shr r10, cl
    r10 = v3303;

    // 0x1409f503f: mov r9, rbx
    r9 = v3237;

    // 0x1409f5042: xor r9, rsi
    r9 = v3326;

    // 0x1409f5049: mov rdx, r9
    rdx = v3337;

    // 0x1409f5050: mov r14, r9
    r14 = v3337;

    // 0x1409f506b: mov r15, rbx
    r15 = v3237;

    // 0x1409f506e: xor r15, r11
    r15 = v3374;

    // 0x1409f5075: mov rdx, r15
    rdx = v3385;

    // 0x1409f507c: mov rdi, r15
    rdi = v3385;

    // 0x1409f50a8: mov r9, rbx
    r9 = v3237;

    // 0x1409f50ab: xor r9, rsi
    r9 = v3447;

    // 0x1409f50b2: mov rdx, r9
    rdx = v3469;

    // 0x1409f50b9: mov r11, r9
    r11 = v3469;

    // 0x1409f50ff: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1409f5104: add rsi, rdi
    rsi = t1;

    // 0x1409f510e: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1409f5116: add rsi, rdi
    rsi = t2;

    // 0x1409f5120: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1409f515c: xor rbx, r9
    rbx = v3666;

    // 0x1409f5163: mov rdx, rbx
    rdx = v3675;

    // 0x1409f516a: mov r15, rbx
    r15 = v3675;

    // 0x1409f517b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409f5183: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409f518c: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x1409f5191: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1409f519d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1409f51ac: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1409f51bb: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1409f51f6: mov r14, rax
    r14 = v3844;

    // 0x1409f5207: mov r9, r11
    r9 = v3745;

    // 0x1409f520a: xor r9, rsi
    r9 = t3;

    // 0x1409f520d: imul r9, rsi
    r9 = t4;

    // 0x1409f5211: mov rdx, r9
    rdx = v3875;

    // 0x1409f5214: shr rdx, 0x3c
    rdx = t5;

    // 0x1409f5218: mov r12, qword ptr [rbp - 0x48]
    r12 = v2807;

    // 0x1409f5223: mov r8, r9
    r8 = v3875;

    // 0x1409f5228: shr r8, cl
    r8 = t6;

    // 0x1409f522b: mov ecx, edx
    rcx = t7;

    // 0x1409f522d: shr r8, cl
    r8 = t8;

    // 0x1409f5230: xor r8, r9
    r8 = t9;

    // 0x1409f523d: mov rbx, r11
    rbx = v3745;

    // 0x1409f5240: xor rbx, r10
    rbx = t10;

    // 0x1409f5243: imul rbx, r10
    rbx = t11;

    // 0x1409f5247: mov rdx, rbx
    rdx = v3946;

    // 0x1409f524a: shr rdx, 0x3c
    rdx = t12;

    // 0x1409f524e: mov r9, rbx
    r9 = v3946;

    // 0x1409f5253: shr r9, cl
    r9 = t13;

    // 0x1409f5256: mov ecx, edx
    rcx = t14;

    // 0x1409f5258: shr r9, cl
    r9 = t15;

    // 0x1409f525b: imul r8, rsi
    r8 = t16;

    // 0x1409f525f: xor r9, rbx
    r9 = t17;

    // 0x1409f5262: imul r9, r10
    r9 = t18;

    // 0x1409f5266: xor r9, r8
    r9 = t19;

    // 0x1409f5273: mov r10, r11
    r10 = v3745;

    // 0x1409f5276: xor r10, rsi
    r10 = t20;

    // 0x1409f5279: imul r10, rsi
    r10 = t21;

    // 0x1409f527d: mov rdx, r10
    rdx = v4013;

    // 0x1409f5280: shr rdx, 0x3c
    rdx = t22;

    // 0x1409f5284: mov rbx, r10
    rbx = v4013;

    // 0x1409f5289: shr rbx, cl
    rbx = t23;

    // 0x1409f528c: mov ecx, edx
    rcx = t24;

    // 0x1409f528e: shr rbx, cl
    rbx = t25;

    // 0x1409f529b: xor rcx, r9
    rcx = t26;

    // 0x1409f529e: xor rbx, r10
    rbx = t27;

    // 0x1409f52a1: imul rbx, rsi
    rbx = t28;

    // 0x1409f52a5: xor rbx, r8
    rbx = t29;

    // 0x1409f52b2: xor rdx, rbx
    rdx = t30;

    // 0x1409f52b9: mov r10, qword ptr [rbp - 0x28]
    r10 = v2847;

    // 0x1409f52cd: sub rsi, rdi
    rsi = v4098;

    // 0x1409f52dc: or rdx, rcx
    rdx = t31;

    // 0x1409f52df: sete r9b
    r9 = t32;

    // 0x1409f52f0: mov rbx, r11
    rbx = v3745;

    // 0x1409f52f3: xor rbx, r10
    rbx = t33;

    // 0x1409f52f6: imul rbx, r10
    rbx = t34;

    // 0x1409f52fa: mov rdx, rbx
    rdx = v4152;

    // 0x1409f52fd: shr rdx, 0x3c
    rdx = t35;

    // 0x1409f5301: mov r14, rbx
    r14 = v4152;

    // 0x1409f5306: shr r14, cl
    r14 = t36;

    // 0x1409f5309: mov ecx, edx
    rcx = t37;

    // 0x1409f530b: shr r14, cl
    r14 = t38;

    // 0x1409f530e: xor r14, rbx
    r14 = t39;

    // 0x1409f5311: imul r14, r10
    r14 = t40;

    // 0x1409f5315: xor r14, r8
    r14 = t41;

    // 0x1409f5327: sete dl
    rdx = t42;

    // 0x1409f532a: mov r14, rdx
    r14 = v4221;

    // 0x1409f5337: xor r11, r10
    r11 = t43;

    // 0x1409f533a: imul r11, r10
    r11 = t44;

    // 0x1409f533e: mov rdx, r11
    rdx = v4234;

    // 0x1409f5341: shr rdx, 0x3c
    rdx = t45;

    // 0x1409f5345: mov rbx, r11
    rbx = v4234;

    // 0x1409f534a: shr rbx, cl
    rbx = t46;

    // 0x1409f534d: mov ecx, edx
    rcx = t47;

    // 0x1409f534f: shr rbx, cl
    rbx = t48;

    // 0x1409f535d: xor rbx, r11
    rbx = t49;

    // 0x1409f5360: imul rbx, r10
    rbx = t50;

    // 0x1409f5364: xor rbx, r8
    rbx = t51;

    // 0x1409f536e: add rsi, rdi
    rsi = v4083;

    // 0x1409f5371: mov rax, rbx
    rax = v4299;

    // 0x1409f5374: sub rax, rsi
    rax = v4325;

    // 0x1409f5381: add r10, rax
    r10 = t52;

    // 0x1409f538e: mov r11, qword ptr [rbp - 0x68]
    r11 = v3747;

    // 0x1409f5392: mov r9, r11
    r9 = v4347;

    // 0x1409f5395: xor r9, rdi
    r9 = t53;

    // 0x1409f5398: imul r9, rdi
    r9 = t54;

    // 0x1409f539c: mov rdx, r9
    rdx = v4358;

    // 0x1409f539f: shr rdx, 0x3c
    rdx = t55;

    // 0x1409f53aa: mov r8, r9
    r8 = v4358;

    // 0x1409f53af: shr r8, cl
    r8 = t56;

    // 0x1409f53b2: mov ecx, edx
    rcx = t57;

    // 0x1409f53b4: shr r8, cl
    r8 = t58;

    // 0x1409f53bb: add r10, rsi
    r10 = v4317;

    // 0x1409f53be: xor r8, r9
    r8 = t59;

    // 0x1409f53c1: imul r8, rdi
    r8 = t60;

    // 0x1409f53cf: mov rdi, r11
    rdi = v4347;

    // 0x1409f53d2: mov rbx, r11
    rbx = v4347;

    // 0x1409f53d5: xor rdi, rsi
    rdi = t61;

    // 0x1409f53d8: imul rdi, rsi
    rdi = t62;

    // 0x1409f53dc: mov rdx, rdi
    rdx = v4445;

    // 0x1409f53df: shr rdx, 0x3c
    rdx = t63;

    // 0x1409f53e3: mov r9, rdi
    r9 = v4445;

    // 0x1409f53e8: shr r9, cl
    r9 = t64;

    // 0x1409f53eb: mov ecx, edx
    rcx = t65;

    // 0x1409f53ed: shr r9, cl
    r9 = t66;

    // 0x1409f53f0: xor r9, rdi
    r9 = t67;

    // 0x1409f53f3: imul r9, rsi
    r9 = t68;

    // 0x1409f53f7: xor r9, r8
    r9 = t69;

    // 0x1409f5404: xor rcx, r9
    rcx = t70;

    // 0x1409f5407: mov r11, rcx
    r11 = v4499;

    // 0x1409f541b: mov rdi, rbx
    rdi = v4436;

    // 0x1409f541e: xor rdi, rsi
    rdi = t71;

    // 0x1409f5421: imul rdi, rsi
    rdi = t72;

    // 0x1409f5425: mov rdx, rdi
    rdx = v4530;

    // 0x1409f5428: shr rdx, 0x3c
    rdx = t73;

    // 0x1409f542c: mov r9, rdi
    r9 = v4530;

    // 0x1409f5431: shr r9, cl
    r9 = t74;

    // 0x1409f5434: mov ecx, edx
    rcx = t75;

    // 0x1409f5436: shr r9, cl
    r9 = t76;

    // 0x1409f5439: xor r9, rdi
    r9 = t77;

    // 0x1409f543c: imul r9, rsi
    r9 = t78;

    // 0x1409f5440: xor r9, r8
    r9 = t79;

    // 0x1409f544d: xor rdx, r9
    rdx = t80;

    // 0x1409f545a: mov r13, r12
    r13 = v3888;

    // 0x1409f545d: mov r15, qword ptr [rbp - 0x10]
    r15 = v2972;

    // 0x1409f546e: sub r9, r10
    r9 = v4615;

    // 0x1409f547c: mov rcx, r11
    rcx = v4506;

    // 0x1409f547f: or rcx, rdx
    rcx = t81;

    // 0x1409f5482: sete dil
    rdi = t82;

    // 0x1409f5490: mov r14, rbx
    r14 = v4436;

    // 0x1409f5493: mov r11, rbx
    r11 = v4436;

    // 0x1409f5496: xor r11, rsi
    r11 = t83;

    // 0x1409f5499: imul r11, rsi
    r11 = t84;

    // 0x1409f549d: mov rdx, r11
    rdx = v4666;

    // 0x1409f54a0: shr rdx, 0x3c
    rdx = t85;

    // 0x1409f54a4: mov rbx, r11
    rbx = v4666;

    // 0x1409f54a9: shr rbx, cl
    rbx = t86;

    // 0x1409f54ac: mov ecx, edx
    rcx = t87;

    // 0x1409f54ae: shr rbx, cl
    rbx = t88;

    // 0x1409f54b1: and dil, r15b
    rdi = t89;

    // 0x1409f54b4: xor rbx, r11
    rbx = t90;

    // 0x1409f54b7: imul rbx, rsi
    rbx = t91;

    // 0x1409f54bb: xor rbx, r8
    rbx = t92;

    // 0x1409f54ca: xor rdx, rbx
    rdx = t93;

    // 0x1409f54d4: sete cl
    rcx = t94;

    // 0x1409f54d7: mov r15, rcx
    r15 = v4752;

    // 0x1409f54e4: mov rbx, r14
    rbx = v4655;

    // 0x1409f54e7: xor rbx, r11
    rbx = t95;

    // 0x1409f54ea: imul rbx, r11
    rbx = t96;

    // 0x1409f54ee: mov rdx, rbx
    rdx = v4767;

    // 0x1409f54f1: shr rdx, 0x3c
    rdx = t97;

    // 0x1409f54f5: mov rsi, rbx
    rsi = v4767;

    // 0x1409f54fa: shr rsi, cl
    rsi = t98;

    // 0x1409f54fd: mov ecx, edx
    rcx = t99;

    // 0x1409f54ff: shr rsi, cl
    rsi = t100;

    // 0x1409f550d: xor rsi, rbx
    rsi = t101;

    // 0x1409f5510: imul rsi, r11
    rsi = t102;

    // 0x1409f5514: xor rsi, r8
    rsi = t103;

    // 0x1409f5517: sub rsi, r10
    rsi = v4832;

    // 0x1409f551a: sub rsi, r9
    rsi = v4839;

    // 0x1409f5527: mov r12, qword ptr [rbp - 0x38]
    r12 = v3237;

    // 0x1409f552b: mov r11, r12
    r11 = v4857;

    // 0x1409f552e: xor r11, rdi
    r11 = v4855;

    // 0x1409f5535: mov rdx, r11
    rdx = v4868;

    // 0x1409f553c: mov r14, r13
    r14 = v4604;

    // 0x1409f5546: mov r8, r11
    r8 = v4868;

    // 0x1409f555d: add r13, rsi
    r13 = t104;

    // 0x1409f5571: mov r11, r12
    r11 = v4857;

    // 0x1409f5574: xor r11, rsi
    r11 = v4941;

    // 0x1409f557b: mov rdx, r11
    rdx = v4952;

    // 0x1409f5582: mov rdi, r11
    rdi = v4952;

    // 0x1409f558c: shr rdi, cl
    rdi = v4969;

    // 0x1409f55b0: mov r8, r12
    r8 = v4857;

    // 0x1409f55b3: xor r8, rsi
    r8 = v5012;

    // 0x1409f55ba: mov rdx, r8
    rdx = v5023;

    // 0x1409f55c1: mov rbx, r8
    rbx = v5023;

    // 0x1409f55ec: mov r14, qword ptr [rbp - 0x18]
    r14 = v2991;

    // 0x1409f55f7: add rsi, r10
    rsi = v4413;

    // 0x1409f5604: sub r8, rsi
    r8 = v5108;

    // 0x1409f5628: mov r15, r12
    r15 = v4857;

    // 0x1409f562b: xor r15, r11
    r15 = v5151;

    // 0x1409f5632: mov rdx, r15
    rdx = v5162;

    // 0x1409f5639: mov r14, r15
    r14 = v5162;

    // 0x1409f566a: mov r15, rdx
    r15 = v5229;

    // 0x1409f5677: mov rbx, r12
    rbx = v4857;

    // 0x1409f567a: xor rbx, r11
    rbx = v5238;

    // 0x1409f5681: mov rdx, rbx
    rdx = v5249;

    // 0x1409f5688: mov r14, rbx
    r14 = v5249;

    // 0x1409f569f: sub r14, r10
    r14 = v5293;

    // 0x1409f56a2: sub r14, r9
    r14 = v5300;

    // 0x1409f56a5: sub r14, r13
    r14 = v5308;

    // 0x1409f56a8: sub r14, r8
    r14 = v5316;

    // 0x1409f56b8: add rsi, qword ptr [rbp - 0x80]
    rsi = v3719;

    // 0x1409f56bc: add rsi, r8
    rsi = v5342;

    // 0x1409f56d0: add rcx, rax
    rcx = v5360;

    // 0x1409f56e1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3239;

    // 0x1409f570d: mov rax, r12
    rax = v5423;

    // 0x1409f5713: mov rdi, rax
    rdi = v5434;

    // 0x1409f5729: mov rax, rcx
    rax = v5399;

    // 0x1409f5731: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3540;

    // 0x1409f5738: add r8, r9
    r8 = v5470;

    // 0x1409f573f: add rax, rdi
    rax = v5439;

    // 0x1409f574e: lea rsi, [rax + rcx]
    rsi = v5507;

    // 0x1409f5755: add rcx, rcx
    rcx = v5511;

    // 0x1409f5758: mov rdi, rsi
    rdi = v5509;

    // 0x1409f575b: sub rsi, rcx
    rsi = v5509;

    // 0x1409f5761: mov rcx, rax
    rcx = v5491;

    // 0x1409f5774: mov r8, rax
    r8 = v5491;

    // 0x1409f57a8: mov r12, qword ptr [rbp - 0x10]
    r12 = v4803;

    // 0x1409f57ac: or r12, qword ptr [rbp - 0x30]
    r12 = v4625;

    // 0x1409f57ba: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2807;

    // 0x1409f57d5: mov r8, r15
    r8 = v5236;

    // 0x1409f57d8: or r8, qword ptr [rbp - 0x90]
    r8 = v5118;

    // 0x1409f57df: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3844;

    // 0x1409f57e3: or rdx, qword ptr [rbp - 0x50]
    rdx = v4108;

    // 0x1409f57e7: or rdx, qword ptr [rbp - 0x28]
    rdx = v4270;

    // 0x1409f57eb: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3732;

    // 0x1409f57ef: sub rbx, rcx
    rbx = t105;

    // 0x1409f57f2: mov rax, rdx
    rax = v5724;

    // 0x1409f57f5: mov r10, rdx
    r10 = v5724;

    // 0x1409f5802: mov r11, rdi
    r11 = v5679;

    // 0x1409f5816: add rcx, rax
    rcx = v5661;

    // 0x1409f5819: sub rdx, rax
    rdx = v5786;

    // 0x1409f581c: sub rbx, rax
    rbx = v5733;

    // 0x1409f5827: add rcx, rdx
    rcx = v5794;

    // 0x1409f582a: sub rbx, rdx
    rbx = v5810;

    // 0x1409f5831: add rbx, rcx
    rbx = v5833;

    // 0x1409f5859: mov rdx, r10
    rdx = v5743;

    // 0x1409f585c: mov rax, qword ptr [rbp - 0xb8]
    rax = v3561;

    // 0x1409f5867: sub rsi, rdx
    rsi = v5896;

    // 0x1409f586e: sub rax, rdx
    rax = v5927;

    // 0x1409f5871: sub rax, rsi
    rax = v5945;

    // 0x1409f5874: add rdx, rcx
    rdx = v5906;

    // 0x1409f5877: add rdx, rsi
    rdx = v5961;

    // 0x1409f587e: mov rbx, r8
    rbx = v5708;

    // 0x1409f5885: add rdx, rax
    rdx = v5969;

    // 0x1409f588d: mov r15, qword ptr [rbp - 0x68]
    r15 = v3747;

    // 0x1409f5891: mov ecx, r15d
    rcx = t106;

    // 0x1409f5894: and ecx, eax
    rcx = t107;

    // 0x1409f5896: add ecx, ecx
    rcx = t108;

    // 0x1409f5898: lea esi, [r15 + rax]
    rsi = t109;

    // 0x1409f58a1: and esi, edi
    rsi = t110;

    // 0x1409f58a3: neg ecx
    rcx = t111;

    // 0x1409f58a5: lea r11d, [r15 + rcx]
    r11 = t112;

    // 0x1409f58a9: add r11d, 0x7a1dfb
    r11 = t113;

    // 0x1409f58b0: and r11d, edi
    r11 = t114;

    // 0x1409f58b3: mov r14, r15
    r14 = v6004;

    // 0x1409f58b6: shr r14, 0x1a
    r14 = t115;

    // 0x1409f58ba: mov r8, r15
    r8 = v6004;

    // 0x1409f58bd: shr r8, 0x19
    r8 = t116;

    // 0x1409f58c1: and r8d, 0x1bca75a
    r8 = t117;

    // 0x1409f58cd: setb r13b
    r13 = t118;

    // 0x1409f58d7: seta r9b
    r9 = t119;

    // 0x1409f58db: add r14d, r13d
    r14 = t120;

    // 0x1409f58e3: lea ecx, [r14 + rax]
    rcx = t121;

    // 0x1409f58e7: mov esi, ecx
    rsi = t121;

    // 0x1409f58e9: and esi, edi
    rsi = t122;

    // 0x1409f58eb: sub ecx, r8d
    rcx = t123;

    // 0x1409f58ee: sub ecx, r9d
    rcx = t124;

    // 0x1409f58f1: and edi, ecx
    rdi = t125;

    // 0x1409f58f3: shl rcx, 0x1a
    rcx = t126;

    // 0x1409f58f7: or r11, rcx
    r11 = t127;

    // 0x1409f58fa: mov r10, r15
    r10 = v6004;

    // 0x1409f58fd: shr r10, 0x34
    r10 = t128;

    // 0x1409f5901: mov rcx, r15
    rcx = v6004;

    // 0x1409f5904: shr rcx, 0x33
    rcx = t129;

    // 0x1409f5908: and ecx, 0x63b
    rcx = t130;

    // 0x1409f5913: setb r12b
    r12 = t131;

    // 0x1409f5920: sete al
    rax = t132;

    // 0x1409f5923: and eax, r13d
    rax = t133;

    // 0x1409f5926: or eax, r12d
    rax = t134;

    // 0x1409f5929: or r8d, r9d
    r8 = t135;

    // 0x1409f592c: neg r8d
    r8 = t136;

    // 0x1409f5939: sete r14b
    r14 = t137;

    // 0x1409f593d: and r14d, r9d
    r14 = t138;

    // 0x1409f5945: seta r8b
    r8 = t139;

    // 0x1409f5949: or r8d, r14d
    r8 = t140;

    // 0x1409f594c: add r8d, ecx
    r8 = t141;

    // 0x1409f594f: add eax, r10d
    rax = t142;

    // 0x1409f5952: sub eax, r8d
    rax = t143;

    // 0x1409f595f: and rcx, r11
    rcx = t144;

    // 0x1409f5962: add eax, 0xb1d
    rax = t145;

    // 0x1409f5967: shl rax, 0x34
    rax = t146;

    // 0x1409f596b: or rcx, rax
    rcx = t147;

    // 0x1409f596e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4734;

    // 0x1409f5975: or rdi, qword ptr [rbp - 0xa0]
    rdi = t148;

    // 0x1409f597c: mov r8, qword ptr [rbp - 0x48]
    r8 = v2807;

    // 0x1409f5985: mov sil, byte ptr [rbp - 1]
    rsi = t149;

    // 0x1409f598c: or rdi, qword ptr [rbp - 0xa8]
    rdi = t150;

    // 0x1409f5993: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1409f5997: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5372;

    // 0x1409f599f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5853;

    // 0x1409f59ad: setne dl
    rdx = t151;

    // 0x1409f59b0: or dl, sil
    rdx = t152;

    // 0x1409f59b3: and dl, al
    rdx = t153;

    // 0x1409f59b5: movzx eax, dl
    rax = t154;

    // 0x1409f59b8: or rax, rbx
    rax = v6480;

    // 0x1409f59bb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3760;

    // 0x1409f59c2: sub rdx, rcx
    rdx = t155;

    // 0x1409f59c5: imul rdx, rax
    rdx = t156;

    // 0x1409f59c9: add rdx, rcx
    rdx = t157;

    // 0x1409f59ee: xor r12, r15
    r12 = t158;

    // 0x1409f59fb: mov rax, qword ptr [rbp - 0x70]
    rax = v3844;

    // 0x1409f5a11: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3582;

    // 0x1409f5a1c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5472;

    // 0x1409f5a20: sub rbx, rax
    rbx = v6568;

    // 0x1409f5a23: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4108;

    // 0x1409f5a2b: mov r8, qword ptr [rbp - 0x60]
    r8 = v3786;

    // 0x1409f5a2f: sub r8, r12
    r8 = t159;

    // 0x1409f5a36: mov r13, qword ptr [rbp - 0x38]
    r13 = v5724;

    // 0x1409f5a3e: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3773;

    // 0x1409f5a45: sub r11, r12
    r11 = t160;

    // 0x1409f5a48: sub r11, r13
    r11 = v6613;

    // 0x1409f5a4b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5670;

    // 0x1409f5a5d: add r8, rdi
    r8 = v6635;

    // 0x1409f5a64: sub rdi, r8
    rdi = v6558;

    // 0x1409f5a71: add r9, rdi
    r9 = v6657;

    // 0x1409f5a74: mov r15, qword ptr [rbp - 0x28]
    r15 = v4270;

    // 0x1409f5a7c: sub rdi, r9
    rdi = v6649;

    // 0x1409f5a89: add r14, rdi
    r14 = v6681;

    // 0x1409f5a90: or rcx, r15
    rcx = v6667;

    // 0x1409f5a93: sub r10, rax
    r10 = v6562;

    // 0x1409f5a96: sub r10, rbx
    r10 = v6702;

    // 0x1409f5a9d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3603;

    // 0x1409f5aa4: sub rcx, rax
    rcx = v6722;

    // 0x1409f5aa7: add rax, qword ptr [rbp - 0x20]
    rax = v5906;

    // 0x1409f5aab: sub rcx, rbx
    rcx = v6724;

    // 0x1409f5aae: add rax, rbx
    rax = v6732;

    // 0x1409f5ab1: sub rcx, r10
    rcx = v6740;

    // 0x1409f5ab4: add rax, r10
    rax = v6748;

    // 0x1409f5ab7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5708;

    // 0x1409f5abf: add rax, rcx
    rax = v6764;

    // 0x1409f5ac2: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x1409f5acd: lea rax, [r12 + r13]
    rax = v6541;

    // 0x1409f5ad1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6586;

    // 0x1409f5ad5: sub rcx, r13
    rcx = v6801;

    // 0x1409f5ad8: add rax, r11
    rax = v6799;

    // 0x1409f5adb: sub rcx, r11
    rcx = v6803;

    // 0x1409f5ae2: mov r11, rdx
    r11 = v6772;

    // 0x1409f5ae5: add rcx, rax
    rcx = v6811;

    // 0x1409f5aef: mov r12, r10
    r12 = v6786;

    // 0x1409f5afc: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3622;

    // 0x1409f5b0b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4299;

    // 0x1409f5b12: sub rcx, rdx
    rcx = t161;

    // 0x1409f5b15: sub rcx, rax
    rcx = v6872;

    // 0x1409f5b18: mov r10, rcx
    r10 = v6880;

    // 0x1409f5b25: add rcx, r10
    rcx = t162;

    // 0x1409f5b30: add rdx, rax
    rdx = v6904;

    // 0x1409f5b40: add rax, rcx
    rax = v6922;

    // 0x1409f5b4b: sub rdi, r14
    rdi = v6673;

    // 0x1409f5b58: add rax, rdi
    rax = v6957;

    // 0x1409f5b5f: add rsi, qword ptr [rbp - 0x88]
    rsi = v3004;

    // 0x1409f5b66: add rsi, r8
    rsi = v6971;

    // 0x1409f5b69: add rsi, r9
    rsi = v6979;

    // 0x1409f5b6c: add rsi, r14
    rsi = v6987;

    // 0x1409f5b6f: add rsi, rax
    rsi = v6995;

    // 0x1409f5b8a: pop rbp
    rbp = v2057;

    // 0x14045daba: mov rsp, r12
    rsp = v6852;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6438;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5994;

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
    r9 = v6503;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6778;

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
    rdx = v6833;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140189539: mov rsi, r8
    rsi = v7061;

    // 0x14018953c: mov rax, rcx
    rax = v7055;

    // 0x14018953f: movabs r8, 0xf6e2c89b40812ee7
    r8 = 0xf6e2c89b40812ee7;

    // 0x140189549: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140189553: mov r10, rdx
    r10 = v7111;

    // 0x140189556: imul r10, r9
    r10 = t163;

    // 0x14018955a: mov rbx, r10
    rbx = v7199;

    // 0x14018955d: shr rbx, 0x20
    rbx = t164;

    // 0x140189561: mov rcx, r10
    rcx = v7199;

    // 0x140189564: shr rcx, 0x3c
    rcx = t165;

    // 0x140189568: shr rbx, cl
    rbx = t166;

    // 0x14018956b: xor rbx, r10
    rbx = t167;

    // 0x14018956e: imul rbx, r9
    rbx = t168;

    // 0x140189572: xor rbx, rdx
    rbx = t169;

    // 0x140189578: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14018958b: imul rax, rbx
    rax = t170;

    // 0x140189599: xor rdi, rdx
    rdi = t171;

    // 0x14018959c: xor rdi, rax
    rdi = t172;

    // 0x14018959f: imul rbx, r8
    rbx = t173;

    // 0x1401895aa: sub rax, rbx
    rax = t174;

    // 0x1401895ad: mov rcx, rdi
    rcx = v7274;

    // 0x1401895b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t175;
    *(uint8_t*)0x7fff001fee4e = t176;
    *(uint8_t*)0x7fff001fee4d = t177;
    *(uint8_t*)0x7fff001fee4c = t178;
    *(uint8_t*)0x7fff001fee4b = t179;
    *(uint8_t*)0x7fff001fee4a = t180;
    *(uint8_t*)0x7fff001fee49 = t181;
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
    *(uint8_t*)0x7fff001fee77 = t182;
    *(uint8_t*)0x7fff001fee76 = t183;
    *(uint8_t*)0x7fff001fee75 = t184;
    *(uint8_t*)0x7fff001fee74 = t185;
    *(uint8_t*)0x7fff001fee73 = t186;
    *(uint8_t*)0x7fff001fee72 = t187;
    *(uint8_t*)0x7fff001fee71 = t188;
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
    *(uint8_t*)0x7fff001fee97 = t189;
    *(uint8_t*)0x7fff001fee96 = t190;
    *(uint8_t*)0x7fff001fee95 = t191;
    *(uint8_t*)0x7fff001fee94 = t192;
    *(uint8_t*)0x7fff001fee93 = t193;
    *(uint8_t*)0x7fff001fee92 = t194;
    *(uint8_t*)0x7fff001fee91 = t195;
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
    *(uint8_t*)0x7fff001feecf = t196;
    *(uint8_t*)0x7fff001feece = t197;
    *(uint8_t*)0x7fff001feecd = t198;
    *(uint8_t*)0x7fff001feecc = t199;
    *(uint8_t*)0x7fff001feecb = t200;
    *(uint8_t*)0x7fff001feeca = t201;
    *(uint8_t*)0x7fff001feec9 = t202;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t203;
    *(uint8_t*)0x7fff001fee26 = t204;
    *(uint8_t*)0x7fff001fee25 = t205;
    *(uint8_t*)0x7fff001fee24 = t206;
    *(uint8_t*)0x7fff001fee23 = t207;
    *(uint8_t*)0x7fff001fee22 = t208;
    *(uint8_t*)0x7fff001fee21 = t209;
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
    *(uint8_t*)0x7fff001fef2f = t210;
    *(uint8_t*)0x7fff001fef2e = t211;
    *(uint8_t*)0x7fff001fef2d = t212;
    *(uint8_t*)0x7fff001fef2c = t213;
    *(uint8_t*)0x7fff001fef2b = t214;
    *(uint8_t*)0x7fff001fef2a = t215;
    *(uint8_t*)0x7fff001fef29 = t216;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t217;
    *(uint8_t*)0x7fff001fef3e = t218;
    *(uint8_t*)0x7fff001fef3d = t219;
    *(uint8_t*)0x7fff001fef3c = t220;
    *(uint8_t*)0x7fff001fef3b = t221;
    *(uint8_t*)0x7fff001fef3a = t222;
    *(uint8_t*)0x7fff001fef39 = t223;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t224;
    *(uint8_t*)0x7fff001fef46 = t225;
    *(uint8_t*)0x7fff001fef45 = t226;
    *(uint8_t*)0x7fff001fef44 = t227;
    *(uint8_t*)0x7fff001fef43 = t228;
    *(uint8_t*)0x7fff001fef42 = t229;
    *(uint8_t*)0x7fff001fef41 = t230;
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
    *(uint8_t*)0x7fff001fef67 = t231;
    *(uint8_t*)0x7fff001fef66 = t232;
    *(uint8_t*)0x7fff001fef65 = t233;
    *(uint8_t*)0x7fff001fef64 = t234;
    *(uint8_t*)0x7fff001fef63 = t235;
    *(uint8_t*)0x7fff001fef62 = t236;
    *(uint8_t*)0x7fff001fef61 = t237;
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
    *(uint8_t*)0x7fff001fef97 = t238;
    *(uint8_t*)0x7fff001fef96 = t239;
    *(uint8_t*)0x7fff001fef95 = t240;
    *(uint8_t*)0x7fff001fef94 = t241;
    *(uint8_t*)0x7fff001fef93 = t242;
    *(uint8_t*)0x7fff001fef92 = t243;
    *(uint8_t*)0x7fff001fef91 = t244;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t245;
    *(uint8_t*)0x7fff001fef9e = t246;
    *(uint8_t*)0x7fff001fef9d = t247;
    *(uint8_t*)0x7fff001fef9c = t248;
    *(uint8_t*)0x7fff001fef9b = t249;
    *(uint8_t*)0x7fff001fef9a = t250;
    *(uint8_t*)0x7fff001fef99 = t251;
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
    *(uint8_t*)0x7fff001fefb7 = t252;
    *(uint8_t*)0x7fff001fefb6 = t253;
    *(uint8_t*)0x7fff001fefb5 = t254;
    *(uint8_t*)0x7fff001fefb4 = t255;
    *(uint8_t*)0x7fff001fefb3 = t256;
    *(uint8_t*)0x7fff001fefb2 = t257;
    *(uint8_t*)0x7fff001fefb1 = t258;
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

    // 0x1403c56ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14237a4e8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14237a4f6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14237a50b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1409f4e65: push rbp
    *(uint8_t*)0x7fff001fee37 = t231;
    *(uint8_t*)0x7fff001fee36 = t232;
    *(uint8_t*)0x7fff001fee35 = t233;
    *(uint8_t*)0x7fff001fee34 = t234;
    *(uint8_t*)0x7fff001fee33 = t235;
    *(uint8_t*)0x7fff001fee32 = t236;
    *(uint8_t*)0x7fff001fee31 = t237;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409f4e97: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe810f2553da2f343;

    // 0x1409f4ea9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xe810f2553da2f344;

    // 0x1409f4eb3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2847;

    // 0x1409f4ee5: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x6f9b0ecbf612b595;

    // 0x1409f4ee8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1409f4ef9: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x6f9b0ecbf612b596;

    // 0x1409f4f37: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x5a0d5a93cb52f0c4;

    // 0x1409f4f3e: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2991;

    // 0x1409f4f4a: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3004;

    // 0x1409f4f94: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2972;

    // 0x1409f4fe6: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x1d;
    *(uint8_t*)0x7fff001fedee = 0x5c;
    *(uint8_t*)0x7fff001feded = 0xee;
    *(uint8_t*)0x7fff001fedec = 0x1e;
    *(uint8_t*)0x7fff001fedeb = 0x12;
    *(uint8_t*)0x7fff001fedea = 0x61;
    *(uint8_t*)0x7fff001fede9 = 0xd9;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1409f4fed: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3210;

    // 0x1409f4fff: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3239;

    // 0x1409f50a4: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3237;

    // 0x1409f50f8: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0x80;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0xe0;
    *(uint8_t*)0x7fff001fed81 = 0xf;
    *(uint64_t*)0x7fff001fed80 = v3540;

    // 0x1409f5107: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t259;
    *(uint8_t*)0x7fff001fed7e = t260;
    *(uint8_t*)0x7fff001fed7d = t261;
    *(uint8_t*)0x7fff001fed7c = t262;
    *(uint8_t*)0x7fff001fed7b = t263;
    *(uint8_t*)0x7fff001fed7a = t264;
    *(uint8_t*)0x7fff001fed79 = t265;
    *(uint64_t*)0x7fff001fed78 = v3561;

    // 0x1409f5119: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t266;
    *(uint8_t*)0x7fff001fed5e = t267;
    *(uint8_t*)0x7fff001fed5d = t268;
    *(uint8_t*)0x7fff001fed5c = t269;
    *(uint8_t*)0x7fff001fed5b = t270;
    *(uint8_t*)0x7fff001fed5a = t271;
    *(uint8_t*)0x7fff001fed59 = t272;
    *(uint64_t*)0x7fff001fed58 = v3582;

    // 0x1409f512b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x23;
    *(uint8_t*)0x7fff001fed56 = 0x2e;
    *(uint8_t*)0x7fff001fed55 = 0x80;
    *(uint8_t*)0x7fff001fed54 = 0x73;
    *(uint8_t*)0x7fff001fed53 = 0x56;
    *(uint8_t*)0x7fff001fed52 = 0x35;
    *(uint8_t*)0x7fff001fed51 = 0x1a;
    *(uint64_t*)0x7fff001fed50 = v3603;

    // 0x1409f5135: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0xbe;
    *(uint8_t*)0x7fff001fed4e = 0xf5;
    *(uint8_t*)0x7fff001fed4d = 0x8;
    *(uint8_t*)0x7fff001fed4c = 0x18;
    *(uint8_t*)0x7fff001fed4b = 0xe2;
    *(uint8_t*)0x7fff001fed4a = 0x7e;
    *(uint8_t*)0x7fff001fed49 = 0xbf;
    *(uint64_t*)0x7fff001fed48 = v3622;

    // 0x1409f5177: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1409f517f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x44;
    *(uint8_t*)0x7fff001fedb6 = 0x3a;
    *(uint8_t*)0x7fff001fedb5 = 0x11;
    *(uint8_t*)0x7fff001fedb4 = 0x5d;
    *(uint8_t*)0x7fff001fedb3 = 0x84;
    *(uint8_t*)0x7fff001fedb2 = 0x82;
    *(uint8_t*)0x7fff001fedb1 = 0x99;
    *(uint64_t*)0x7fff001fedb0 = v3719;

    // 0x1409f5188: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t273;
    *(uint8_t*)0x7fff001fedde = t274;
    *(uint8_t*)0x7fff001feddd = t275;
    *(uint8_t*)0x7fff001feddc = t276;
    *(uint8_t*)0x7fff001feddb = t277;
    *(uint8_t*)0x7fff001fedda = t278;
    *(uint8_t*)0x7fff001fedd9 = t279;
    *(uint64_t*)0x7fff001fedd8 = v3732;

    // 0x1409f5199: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t280;
    *(uint8_t*)0x7fff001fedce = t281;
    *(uint8_t*)0x7fff001fedcd = t282;
    *(uint8_t*)0x7fff001fedcc = t283;
    *(uint8_t*)0x7fff001fedcb = t284;
    *(uint8_t*)0x7fff001fedca = t285;
    *(uint8_t*)0x7fff001fedc9 = t286;
    *(uint64_t*)0x7fff001fedc8 = v3747;

    // 0x1409f51a5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t287;
    *(uint8_t*)0x7fff001fed6e = t288;
    *(uint8_t*)0x7fff001fed6d = t289;
    *(uint8_t*)0x7fff001fed6c = t290;
    *(uint8_t*)0x7fff001fed6b = t291;
    *(uint8_t*)0x7fff001fed6a = t292;
    *(uint8_t*)0x7fff001fed69 = t293;
    *(uint64_t*)0x7fff001fed68 = v3760;

    // 0x1409f51b4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t294;
    *(uint8_t*)0x7fff001fed66 = t295;
    *(uint8_t*)0x7fff001fed65 = t296;
    *(uint8_t*)0x7fff001fed64 = t297;
    *(uint8_t*)0x7fff001fed63 = t298;
    *(uint8_t*)0x7fff001fed62 = t299;
    *(uint8_t*)0x7fff001fed61 = t300;
    *(uint64_t*)0x7fff001fed60 = v3773;

    // 0x1409f51c3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t301;
    *(uint8_t*)0x7fff001fedd6 = t302;
    *(uint8_t*)0x7fff001fedd5 = t303;
    *(uint8_t*)0x7fff001fedd4 = t304;
    *(uint8_t*)0x7fff001fedd3 = t305;
    *(uint8_t*)0x7fff001fedd2 = t306;
    *(uint8_t*)0x7fff001fedd1 = t307;
    *(uint64_t*)0x7fff001fedd0 = v3786;

    // 0x1409f51d1: mov qword ptr [rax + r8], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x18;
    *(uint8_t*)0x7fff001ff009 = 0x95;
    *(uint64_t*)0x7fff001ff008 = v3140;

    // 0x1409f51e9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x591e78fc4f9e5e8;

    // 0x1409f51f9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3844;

    // 0x1409f522b: mov ecx, edx
    *(bytes<0>*)<sym> = t308;

    // 0x1409f5256: mov ecx, edx
    *(bytes<0>*)<sym> = t309;

    // 0x1409f528c: mov ecx, edx
    *(bytes<0>*)<sym> = t310;

    // 0x1409f52d4: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4108;

    // 0x1409f5309: mov ecx, edx
    *(bytes<0>*)<sym> = t311;

    // 0x1409f5324: cmp r14, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x1409f534d: mov ecx, edx
    *(bytes<0>*)<sym> = t313;

    // 0x1409f5359: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4270;

    // 0x1409f5367: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t314;
    *(uint8_t*)0x7fff001fed76 = t315;
    *(uint8_t*)0x7fff001fed75 = t316;
    *(uint8_t*)0x7fff001fed74 = t317;
    *(uint8_t*)0x7fff001fed73 = t318;
    *(uint8_t*)0x7fff001fed72 = t319;
    *(uint8_t*)0x7fff001fed71 = t320;
    *(uint64_t*)0x7fff001fed70 = v4299;

    // 0x1409f53b2: mov ecx, edx
    *(bytes<0>*)<sym> = t321;

    // 0x1409f53eb: mov ecx, edx
    *(bytes<0>*)<sym> = t322;

    // 0x1409f540a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t323;
    *(uint8_t*)0x7fff001fed96 = t324;
    *(uint8_t*)0x7fff001fed95 = t325;
    *(uint8_t*)0x7fff001fed94 = t326;
    *(uint8_t*)0x7fff001fed93 = t327;
    *(uint8_t*)0x7fff001fed92 = t328;
    *(uint8_t*)0x7fff001fed91 = t329;
    *(uint64_t*)0x7fff001fed90 = v4499;

    // 0x1409f5434: mov ecx, edx
    *(bytes<0>*)<sym> = t330;

    // 0x1409f5450: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t331;
    *(uint8_t*)0x7fff001fed8e = t332;
    *(uint8_t*)0x7fff001fed8d = t333;
    *(uint8_t*)0x7fff001fed8c = t334;
    *(uint8_t*)0x7fff001fed8b = t335;
    *(uint8_t*)0x7fff001fed8a = t336;
    *(uint8_t*)0x7fff001fed89 = t337;
    *(uint64_t*)0x7fff001fed88 = v4584;

    // 0x1409f5474: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4625;

    // 0x1409f54ac: mov ecx, edx
    *(bytes<0>*)<sym> = t338;

    // 0x1409f54cd: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t339;
    *(uint8_t*)0x7fff001fed9e = t340;
    *(uint8_t*)0x7fff001fed9d = t341;
    *(uint8_t*)0x7fff001fed9c = t342;
    *(uint8_t*)0x7fff001fed9b = t343;
    *(uint8_t*)0x7fff001fed9a = t344;
    *(uint8_t*)0x7fff001fed99 = t345;
    *(uint64_t*)0x7fff001fed98 = v4734;

    // 0x1409f54fd: mov ecx, edx
    *(bytes<0>*)<sym> = t346;

    // 0x1409f5509: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4803;

    // 0x1409f560a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5118;

    // 0x1409f565a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4e718ddce13d896;

    // 0x1409f56d3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xca;
    *(uint8_t*)0x7fff001fee1e = 0xb7;
    *(uint8_t*)0x7fff001fee1d = 0xee;
    *(uint8_t*)0x7fff001fee1c = 0xca;
    *(uint8_t*)0x7fff001fee1b = 0xbf;
    *(uint8_t*)0x7fff001fee1a = 0xd7;
    *(uint8_t*)0x7fff001fee19 = 0x1b;
    *(uint64_t*)0x7fff001fee18 = v5372;

    // 0x1409f573b: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0xff;
    *(uint8_t*)0x7fff001fedf6 = 0xff;
    *(uint8_t*)0x7fff001fedf5 = 0x80;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0xff;
    *(uint8_t*)0x7fff001fedf2 = 0xe0;
    *(uint8_t*)0x7fff001fedf1 = 0xf;
    *(uint64_t*)0x7fff001fedf0 = v5472;

    // 0x1409f578b: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409f5793: cmp rdi, r8
    *(bytes<0>*)<sym> = v5570;

    // 0x1409f57f8: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5724;

    // 0x1409f581f: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5670;

    // 0x1409f5834: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0xe7;
    *(uint8_t*)0x7fff001fedde = 0x69;
    *(uint8_t*)0x7fff001feddd = 0x3c;
    *(uint8_t*)0x7fff001feddc = 0xb9;
    *(uint8_t*)0x7fff001feddb = 0x6b;
    *(uint8_t*)0x7fff001fedda = 0xf5;
    *(uint8_t*)0x7fff001fedd9 = 0x6f;
    *(uint64_t*)0x7fff001fedd8 = v5853;

    // 0x1409f5855: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v5906;

    // 0x1409f5881: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5708;

    // 0x1409f5891: mov ecx, r15d
    *(bytes<0>*)<sym> = t347;

    // 0x1409f5894: and ecx, eax
    *(bytes<0>*)<sym> = t348;

    // 0x1409f5896: add ecx, ecx
    *(bytes<0>*)<sym> = t349;

    // 0x1409f5898: lea esi, [r15 + rax]
    *(bytes<0>*)<sym> = t350;

    // 0x1409f58a1: and esi, edi
    *(bytes<0>*)<sym> = t351;

    // 0x1409f58a3: neg ecx
    *(bytes<0>*)<sym> = t352;

    // 0x1409f58a5: lea r11d, [r15 + rcx]
    *(bytes<0>*)<sym> = t353;

    // 0x1409f58a9: add r11d, 0x7a1dfb
    *(bytes<0>*)<sym> = t354;

    // 0x1409f58b0: and r11d, edi
    *(bytes<0>*)<sym> = t355;

    // 0x1409f58c1: and r8d, 0x1bca75a
    *(bytes<0>*)<sym> = t356;

    // 0x1409f58cb: cmp esi, eax
    *(bytes<0>*)<sym> = t357;

    // 0x1409f58d4: cmp r11d, esi
    *(bytes<0>*)<sym> = t358;

    // 0x1409f58db: add r14d, r13d
    *(bytes<0>*)<sym> = t359;

    // 0x1409f58e3: lea ecx, [r14 + rax]
    *(bytes<0>*)<sym> = t360;

    // 0x1409f58e9: and esi, edi
    *(bytes<0>*)<sym> = t361;

    // 0x1409f58eb: sub ecx, r8d
    *(bytes<0>*)<sym> = t362;

    // 0x1409f58ee: sub ecx, r9d
    *(bytes<0>*)<sym> = t363;

    // 0x1409f58f1: and edi, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x1409f5908: and ecx, 0x63b
    *(bytes<0>*)<sym> = t365;

    // 0x1409f5911: cmp esi, eax
    *(bytes<0>*)<sym> = t366;

    // 0x1409f5919: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = t367;

    // 0x1409f5923: and eax, r13d
    *(bytes<0>*)<sym> = t368;

    // 0x1409f5926: or eax, r12d
    *(bytes<0>*)<sym> = t369;

    // 0x1409f5929: or r8d, r9d
    *(bytes<0>*)<sym> = t370;

    // 0x1409f592c: neg r8d
    *(bytes<0>*)<sym> = t371;

    // 0x1409f5932: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t372;

    // 0x1409f593d: and r14d, r9d
    *(bytes<0>*)<sym> = t373;

    // 0x1409f5943: cmp edi, esi
    *(bytes<0>*)<sym> = t374;

    // 0x1409f5949: or r8d, r14d
    *(bytes<0>*)<sym> = t375;

    // 0x1409f594c: add r8d, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x1409f594f: add eax, r10d
    *(bytes<0>*)<sym> = t377;

    // 0x1409f5952: sub eax, r8d
    *(bytes<0>*)<sym> = t378;

    // 0x1409f5962: add eax, 0xb1d
    *(bytes<0>*)<sym> = t379;

    // 0x1409f599b: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0xca;
    *(uint8_t*)0x7fff001fee46 = 0xb7;
    *(uint8_t*)0x7fff001fee45 = 0xee;
    *(uint8_t*)0x7fff001fee44 = 0xca;
    *(uint8_t*)0x7fff001fee43 = 0xbf;
    *(uint8_t*)0x7fff001fee42 = 0xd7;
    *(uint8_t*)0x7fff001fee41 = 0x1b;
    *(uint64_t*)0x7fff001fee40 = v6425;

    // 0x1409f59a3: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0xe7;
    *(uint8_t*)0x7fff001fee4e = 0x69;
    *(uint8_t*)0x7fff001fee4d = 0x3c;
    *(uint8_t*)0x7fff001fee4c = 0xb9;
    *(uint8_t*)0x7fff001fee4b = 0x6b;
    *(uint8_t*)0x7fff001fee4a = 0xf5;
    *(uint8_t*)0x7fff001fee49 = 0x6f;
    *(uint64_t*)0x7fff001fee48 = v6438;

    // 0x1409f59a8: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v5994;

    // 0x1409f59b5: movzx eax, dl
    *(bytes<0>*)<sym> = t380;
    *(bytes<0>*)<sym> = t381;

    // 0x1409f59cc: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t382;
    *(uint8_t*)0x7fff001fef2e = t383;
    *(uint8_t*)0x7fff001fef2d = t384;
    *(uint8_t*)0x7fff001fef2c = t385;
    *(uint8_t*)0x7fff001fef2b = t386;
    *(uint8_t*)0x7fff001fef2a = t387;
    *(uint8_t*)0x7fff001fef29 = t388;
    *(uint64_t*)0x7fff001fef28 = v6503;

    // 0x1409f5a32: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t389;
    *(uint8_t*)0x7fff001fedd6 = t390;
    *(uint8_t*)0x7fff001fedd5 = t391;
    *(uint8_t*)0x7fff001fedd4 = t392;
    *(uint8_t*)0x7fff001fedd3 = t393;
    *(uint8_t*)0x7fff001fedd2 = t394;
    *(uint8_t*)0x7fff001fedd1 = t395;
    *(uint64_t*)0x7fff001fedd0 = v6586;

    // 0x1409f5ac6: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v6778;

    // 0x1409f5ae8: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
    *(uint64_t*)0x7fff001fefb0 = v6833;

    // 0x1409f5b43: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6930;

    // 0x14045dabd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x14045dac2;

    // 0x14045daca: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x14045dace;

    // 0x140189530: push r14
    *(uint8_t*)0x7fff001feff7 = t403;
    *(uint8_t*)0x7fff001feff6 = t404;
    *(uint8_t*)0x7fff001feff5 = t405;
    *(uint8_t*)0x7fff001feff4 = t406;
    *(uint8_t*)0x7fff001feff3 = t407;
    *(uint8_t*)0x7fff001feff2 = t408;
    *(uint8_t*)0x7fff001feff1 = t409;
    *(uint64_t*)0x7fff001feff0 = v7067;

    // 0x140189532: push rsi
    *(uint8_t*)0x7fff001fefef = t410;
    *(uint8_t*)0x7fff001fefee = t411;
    *(uint8_t*)0x7fff001fefed = t412;
    *(uint8_t*)0x7fff001fefec = t413;
    *(uint8_t*)0x7fff001fefeb = t414;
    *(uint8_t*)0x7fff001fefea = t415;
    *(uint8_t*)0x7fff001fefe9 = t416;
    *(uint64_t*)0x7fff001fefe8 = v7075;

    // 0x140189533: push rdi
    *(uint8_t*)0x7fff001fefe7 = t417;
    *(uint8_t*)0x7fff001fefe6 = t418;
    *(uint8_t*)0x7fff001fefe5 = t419;
    *(uint8_t*)0x7fff001fefe4 = t420;
    *(uint8_t*)0x7fff001fefe3 = t421;
    *(uint8_t*)0x7fff001fefe2 = t422;
    *(uint8_t*)0x7fff001fefe1 = t423;
    *(uint64_t*)0x7fff001fefe0 = v7107;

    // 0x140189534: push rbx
    *(uint8_t*)0x7fff001fefdf = t424;
    *(uint8_t*)0x7fff001fefde = t425;
    *(uint8_t*)0x7fff001fefdd = t426;
    *(uint8_t*)0x7fff001fefdc = t427;
    *(uint8_t*)0x7fff001fefdb = t428;
    *(uint8_t*)0x7fff001fefda = t429;
    *(uint8_t*)0x7fff001fefd9 = t430;
    *(uint64_t*)0x7fff001fefd8 = v7105;

    // 0x140189575: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff057 = 0xe7;
    *(uint8_t*)0x7fff001ff056 = 0x69;
    *(uint8_t*)0x7fff001ff055 = 0x3c;
    *(uint8_t*)0x7fff001ff054 = 0xb9;
    *(uint8_t*)0x7fff001ff053 = 0x6b;
    *(uint8_t*)0x7fff001ff052 = 0xf5;
    *(uint8_t*)0x7fff001ff051 = 0x6f;
    *(uint64_t*)0x7fff001ff050 = v7191;

    // 0x1401895b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x18;
    *(uint8_t*)0x7fff001fefa9 = 0x95;
    *(uint64_t*)0x7fff001fefa8 = 0x1401895b2;

    // 0xde58d16003fddb60: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t431;
    *(uint8_t*)0xde58d16003fddb60 = t431;

    // 0xde58d16003fddb62: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t432;
    *(uint8_t*)0xde58d16003fddb60 = t432;

    // 0xde58d16003fddb64: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t433;
    *(uint8_t*)0xde58d16003fddb60 = t433;

    // 0xde58d16003fddb66: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t434;
    *(uint8_t*)0xde58d16003fddb60 = t434;

    // 0xde58d16003fddb68: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t435;
    *(uint8_t*)0xde58d16003fddb60 = t435;

    // 0xde58d16003fddb6a: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t436;
    *(uint8_t*)0xde58d16003fddb60 = t436;

    // 0xde58d16003fddb6c: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t437;
    *(uint8_t*)0xde58d16003fddb60 = t437;

    // 0xde58d16003fddb6e: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t438;
    *(uint8_t*)0xde58d16003fddb60 = t438;

    // 0xde58d16003fddb70: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t439;
    *(uint8_t*)0xde58d16003fddb60 = t439;

    // 0xde58d16003fddb72: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t440;
    *(uint8_t*)0xde58d16003fddb60 = t440;

    // 0xde58d16003fddb74: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t441;
    *(uint8_t*)0xde58d16003fddb60 = t441;

    // 0xde58d16003fddb76: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t442;
    *(uint8_t*)0xde58d16003fddb60 = t442;

    // 0xde58d16003fddb78: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t443;
    *(uint8_t*)0xde58d16003fddb60 = t443;

    // 0xde58d16003fddb7a: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t444;
    *(uint8_t*)0xde58d16003fddb60 = t444;

    // 0xde58d16003fddb7c: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t445;
    *(uint8_t*)0xde58d16003fddb60 = t445;

    // 0xde58d16003fddb7e: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t446;
    *(uint8_t*)0xde58d16003fddb60 = t446;

    // 0xde58d16003fddb80: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t447;
    *(uint8_t*)0xde58d16003fddb60 = t447;

    // 0xde58d16003fddb82: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t448;
    *(uint8_t*)0xde58d16003fddb60 = t448;

    // 0xde58d16003fddb84: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t449;
    *(uint8_t*)0xde58d16003fddb60 = t449;

    // 0xde58d16003fddb86: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t450;
    *(uint8_t*)0xde58d16003fddb60 = t450;

    // 0xde58d16003fddb88: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t451;
    *(uint8_t*)0xde58d16003fddb60 = t451;

    // 0xde58d16003fddb8a: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t452;
    *(uint8_t*)0xde58d16003fddb60 = t452;

    // 0xde58d16003fddb8c: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t453;
    *(uint8_t*)0xde58d16003fddb60 = t453;

    // 0xde58d16003fddb8e: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t454;
    *(uint8_t*)0xde58d16003fddb60 = t454;

    // 0xde58d16003fddb90: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t455;
    *(uint8_t*)0xde58d16003fddb60 = t455;

    // 0xde58d16003fddb92: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t456;
    *(uint8_t*)0xde58d16003fddb60 = t456;

    // 0xde58d16003fddb94: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t457;
    *(uint8_t*)0xde58d16003fddb60 = t457;

    // 0xde58d16003fddb96: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t458;
    *(uint8_t*)0xde58d16003fddb60 = t458;

    // 0xde58d16003fddb98: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t459;
    *(uint8_t*)0xde58d16003fddb60 = t459;

    // 0xde58d16003fddb9a: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t460;
    *(uint8_t*)0xde58d16003fddb60 = t460;

    // 0xde58d16003fddb9c: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t461;
    *(uint8_t*)0xde58d16003fddb60 = t461;

    // 0xde58d16003fddb9e: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t462;
    *(uint8_t*)0xde58d16003fddb60 = t462;

    // 0xde58d16003fddba0: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t463;
    *(uint8_t*)0xde58d16003fddb60 = t463;

    // 0xde58d16003fddba2: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t464;
    *(uint8_t*)0xde58d16003fddb60 = t464;

    // 0xde58d16003fddba4: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t465;
    *(uint8_t*)0xde58d16003fddb60 = t465;

    // 0xde58d16003fddba6: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t466;
    *(uint8_t*)0xde58d16003fddb60 = t466;

    // 0xde58d16003fddba8: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t467;
    *(uint8_t*)0xde58d16003fddb60 = t467;

    // 0xde58d16003fddbaa: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t468;
    *(uint8_t*)0xde58d16003fddb60 = t468;

    // 0xde58d16003fddbac: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t469;
    *(uint8_t*)0xde58d16003fddb60 = t469;

    // 0xde58d16003fddbae: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t470;
    *(uint8_t*)0xde58d16003fddb60 = t470;

    // 0xde58d16003fddbb0: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t471;
    *(uint8_t*)0xde58d16003fddb60 = t471;

    // 0xde58d16003fddbb2: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t472;
    *(uint8_t*)0xde58d16003fddb60 = t472;

    // 0xde58d16003fddbb4: add byte ptr [rax], al
    *(uint8_t*)0xde58d16003fddb60 = t473;
    *(uint8_t*)0xde58d16003fddb60 = t473;
```
