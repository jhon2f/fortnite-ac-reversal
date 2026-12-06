# Devirtualized pseudocode — chain driver_1403daad5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403daad5` |
| seed | `0x1826c4e5c28f0cdb` |
| insns_emulated | `4000` |
| expected_insns | `1083` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cf140` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1056 |
| raw mem_writes | 6870 |
| stmts after lifting | 7926 |
| constant-only writes before fold | 6899 |
| constant-only writes after fold  | 6899 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6305 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cf142
```

## CSE common sub-expressions

```
    t1 = (v2830 + v2805)
    t2 = -(v2837)
    t3 = (v2850 + v2782)
    t4 = (v2858 + 0xfffffffffffffec8)
    t5 = (v2874 + v2866)
    t6 = (v3211 - v3209)
    t7 = (v3213 + v2830)
    t8 = (v3231 + v3223)
    t9 = (v3233 + v3205)
   t10 = zext<?>(v3382)
   t11 = zext<?>(v3385)
   t12 = (v4169 ^ v4167)
   t13 = (v4171 * v4167)
   t14 = (v4182 >> 0x3c)
   t15 = (v4191 >> 0x20)
   t16 = (v4193 >> (zext<64>(extract<7:0>(v4184)) & 0x3f))
   t17 = (v4209 ^ v4207)
   t18 = (v4211 * v4207)
   t19 = (v4222 >> 0x3c)
   t20 = (v4231 >> 0x20)
   t21 = (v4233 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
   t22 = (v4200 ^ v4178)
   t23 = (v4247 * v4167)
   t24 = (v4240 ^ v4218)
   t25 = (v4258 * v4207)
   t26 = (v4271 ^ v4269)
   t27 = (v4273 * v4269)
   t28 = (v4284 >> 0x3c)
   t29 = (v4293 >> 0x20)
   t30 = (v4295 >> (zext<64>(extract<7:0>(v4286)) & 0x3f))
   t31 = (v4302 ^ v4280)
   t32 = (v4309 * v4269)
   t33 = (v4316 ^ v4265)
   t34 = (v4329 ^ v4327)
   t35 = (v4331 * v4327)
   t36 = (v4342 >> 0x3c)
   t37 = (v4351 >> 0x20)
   t38 = (v4353 >> (zext<64>(extract<7:0>(v4344)) & 0x3f))
   t39 = (v4367 ^ v4320)
   t40 = (v4360 ^ v4338)
   t41 = (v4376 * v4327)
   t42 = (v4383 ^ v4265)
   t43 = (v4394 ^ v4387)
   t44 = (v4254 ^ v4265)
   t45 = (v4421 + v4403)
   t46 = (v4396 | v4369)
   t47 = concat(0x0, ((v4443 == 1) ? 0x1 : 0x0))
   t48 = (v3634 ^ v4447)
   t49 = (v4449 * v4447)
   t50 = (v4460 >> 0x3c)
   t51 = (v4469 >> 0x20)
   t52 = (v4471 >> (zext<64>(extract<7:0>(v4462)) & 0x3f))
   t53 = (v4478 ^ v4456)
   t54 = (v4485 * v4447)
   t55 = (v4492 ^ v4265)
   t56 = concat(0x0, ((v4511 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4517)
   t58 = (v4542 ^ v4538)
   t59 = (v4544 * v4538)
   t60 = (v4555 >> 0x3c)
   t61 = (v4564 >> 0x20)
   t62 = (v4566 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
   t63 = (v4573 ^ v4551)
   t64 = (v4589 ^ v4587)
   t65 = (v4591 * v4587)
   t66 = (v4602 >> 0x3c)
   t67 = (v4611 >> 0x20)
   t68 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
   t69 = (v4580 * v4538)
   t70 = (v4620 ^ v4598)
   t71 = (v4631 * v4587)
   t72 = (v4627 ^ v4638)
   t73 = (v4651 ^ v4649)
   t74 = (v4653 * v4649)
   t75 = (v4664 >> 0x3c)
   t76 = (v4673 >> 0x20)
   t77 = (v4675 >> (zext<64>(extract<7:0>(v4666)) & 0x3f))
   t78 = (v4689 ^ v4642)
   t79 = (v4682 ^ v4660)
   t80 = (v4698 * v4649)
   t81 = (v4705 ^ v4638)
   t82 = (v4716 ^ v4709)
   t83 = (v4718 | v4691)
   t84 = (v4734 ^ v4732)
   t85 = (v4738 * v4732)
   t86 = (v4749 >> 0x3c)
   t87 = (v4758 >> 0x20)
   t88 = (v4760 >> (zext<64>(extract<7:0>(v4751)) & 0x3f))
   t89 = (v4767 ^ v4745)
   t90 = (v4774 * v4732)
   t91 = (v4781 ^ v4638)
   t92 = (v4792 ^ v4785)
   t93 = (v4423 * v4525)
   t94 = (v4816 - v4801)
   t95 = (v4794 | v4725)
   t96 = concat(0x0, ((v4855 == 1) ? 0x1 : 0x0))
   t97 = (v4865 ^ v4863)
   t98 = (v4867 * v4863)
   t99 = (v4878 >> 0x3c)
  t100 = (v4887 >> 0x20)
  t101 = (v4889 >> (zext<64>(extract<7:0>(v4880)) & 0x3f))
  t102 = (v4896 ^ v4874)
  t103 = (v4903 * v4863)
  t104 = (v4910 ^ v4638)
  t105 = (v4940 - v4932)
  t106 = (v4950 + v4942)
  t107 = zext<?>(v5012)
  t108 = zext<?>(v5015)
  t109 = zext<?>(v5018)
  t110 = (v5027 - v4992)
  t111 = (v5050 + v5042)
  t112 = (v5090 - v4982)
  t113 = (v5082 * v5029)
  t114 = (v5166 + v5172)
  t115 = concat(0x0, ((v5192 == 0) ? 0x1 : 0x0))
  t116 = (v5199 ^ v5197)
  t117 = (v5201 * v5197)
  t118 = (v5212 >> 0x3c)
  t119 = (v5221 >> 0x20)
  t120 = (v5223 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
  t121 = (v5230 ^ v5208)
  t122 = (v5252 * v5197)
  t123 = (v5265 ^ v5263)
  t124 = (v5267 * v5263)
  t125 = (v5278 >> 0x3c)
  t126 = (v5287 >> 0x20)
  t127 = (v5289 >> (zext<64>(extract<7:0>(v5280)) & 0x3f))
  t128 = (v5296 ^ v5274)
  t129 = (v5303 * v5263)
  t130 = (v5310 ^ v5259)
  t131 = (v5323 ^ v5321)
  t132 = (v5325 * v5321)
  t133 = (v5336 >> 0x3c)
  t134 = (v5345 >> 0x20)
  t135 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
  t136 = (v5361 ^ v5314)
  t137 = (v5354 ^ v5332)
  t138 = (v5370 * v5321)
  t139 = (v5377 ^ v5259)
  t140 = (v5013 ^ v5388)
  t141 = (v5390 * v5388)
  t142 = (v5401 >> 0x3c)
  t143 = (v5410 >> 0x20)
  t144 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
  t145 = (v5426 ^ v5381)
  t146 = (v5428 | v5363)
  t147 = (v5419 ^ v5397)
  t148 = (v5442 * v5388)
  t149 = (v5449 ^ v5259)
  t150 = (v5460 ^ v5453)
  t151 = (v5462 | v5435)
  t152 = concat(0x0, ((v5481 == 0) ? 0x1 : 0x0))
  t153 = zext<?>(v5485)
  t154 = (v5486 * v5052)
  t155 = (v4992 + v5493)
  t156 = zext<?>(v5527)
  t157 = zext<?>(v5530)
  t158 = zext<?>(v5546)
  t159 = zext<?>(v5554)
  t160 = zext<?>(v5561)
  t161 = zext<?>(v5570)
  t162 = zext<?>(v5579)
  t163 = (v5631 - v4982)
  t164 = (v5746 - v4982)
  t165 = (v5772 + v5764)
  t166 = (v6188 - v4982)
  t167 = (v6224 + v6216)
  t168 = (v4982 + v3595)
  t169 = (v6266 + v6258)
  t170 = (v6671 * v5508)
  t171 = (v6673 - v6677)
  t172 = (v6687 + v6679)
  t173 = (v5172 - v6677)
  t174 = (v6697 + v5493)
  t175 = -(v6719)
  t176 = zext<?>(v6837)
  t177 = (v6845 * v6838)
  t178 = (v6847 - v6851)
  t179 = (v6838 - v6865)
  t180 = zext<?>(v6938)
  t181 = (v6943 | v6941)
  t182 = -(v6945)
  t183 = (v6952 + v6939)
  t184 = (v6960 + 0x7ffffff)
  t185 = (v6939 + v6941)
  t186 = concat(0x0, ((v6993 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7009)
  t188 = (v7010 << 0x24)
  t189 = (v6968 & v6897)
  t190 = (v7025 - v6865)
  t191 = (v7032 + v7018)
  t192 = (v7119 - v7121)
  t193 = (v7131 + v7123)
  t194 = concat(extract<63:8>(v7123), 0x1)
  t195 = concat(0x0, ((v4855 == 0) ? 0x1 : 0x0))
  t196 = concat(0x0, (((v4855 == 0) ? 0x1 : 0x0) | 0x1))
  t197 = concat(extract<63:8>(v7152), ~(extract<7:0>(v5579)))
  t198 = concat(extract<63:8>(v7152), (~(extract<7:0>(v5579)) | 0x1))
  t199 = zext<?>(v7164)
  t200 = zext<?>(v7168)
  t201 = zext<?>(v7171)
  t202 = (v7188 * v7133)
  t203 = (v7195 + v7199)
  t204 = (v7328 * v7330)
  t205 = (v7332 - v7336)
  t206 = (v7330 - v7336)
  t207 = (v7450 - v7443)
  t208 = (v7452 + v7460)
  t209 = (v7501 & v6897)
  t210 = (v7531 >> 0x24)
  t211 = zext<?>(v7559)
  t212 = zext<?>(v7587)
  t213 = (v7609 << 0x24)
  t214 = (v7617 | v7503)
  t215 = (v7633 + v7452)
  t216 = (v7631 >> 0x3b)
  t217 = (v7668 * v3701)
  t218 = (v7661 + v7643)
  t219 = (v7670 + v7643)
  t220 = (v7818 + v7820)
  t221 = (v7824 - v7822)
  t222 = (v7840 + v7818)
  t223 = (v7854 - v7848)
  t224 = (v7866 + v7856)
  t225 = (v7886 - v7850)
  t226 = (v7906 + v7904)
  t227 = (v6181 - v7850)
  t228 = (v7944 + v7936)
  t229 = (v7978 + v7970)
  t230 = (v8011 * v8013)
  t231 = (v8015 + v7852)
  t232 = (v8031 + v4914)
  t233 = (v8140 * v8013)
  t234 = (v8146 + v8142)
  t235 = (v8168 + v8160)
  t236 = (v8190 + v8182)
  t237 = (v8212 + v8204)
  t238 = (v8234 + v8226)
  t239 = (v8256 + v8248)
  t240 = (v8310 + v6291)
  t241 = (v8326 + v8318)
  t242 = extract<63:56>(v2048)
  t243 = extract<55:48>(v2048)
  t244 = extract<47:40>(v2048)
  t245 = extract<39:32>(v2048)
  t246 = extract<31:24>(v2048)
  t247 = extract<23:16>(v2048)
  t248 = extract<15:8>(v2048)
  t249 = extract<63:56>(v2050)
  t250 = extract<55:48>(v2050)
  t251 = extract<47:40>(v2050)
  t252 = extract<39:32>(v2050)
  t253 = extract<31:24>(v2050)
  t254 = extract<23:16>(v2050)
  t255 = extract<15:8>(v2050)
  t256 = extract<63:56>(v2054)
  t257 = extract<55:48>(v2054)
  t258 = extract<47:40>(v2054)
  t259 = extract<39:32>(v2054)
  t260 = extract<31:24>(v2054)
  t261 = extract<23:16>(v2054)
  t262 = extract<15:8>(v2054)
  t263 = extract<63:56>(v2058)
  t264 = extract<55:48>(v2058)
  t265 = extract<47:40>(v2058)
  t266 = extract<39:32>(v2058)
  t267 = extract<31:24>(v2058)
  t268 = extract<23:16>(v2058)
  t269 = extract<15:8>(v2058)
  t270 = extract<63:56>(v2056)
  t271 = extract<55:48>(v2056)
  t272 = extract<47:40>(v2056)
  t273 = extract<39:32>(v2056)
  t274 = extract<31:24>(v2056)
  t275 = extract<23:16>(v2056)
  t276 = extract<15:8>(v2056)
  t277 = extract<63:56>(v2051)
  t278 = extract<55:48>(v2051)
  t279 = extract<47:40>(v2051)
  t280 = extract<39:32>(v2051)
  t281 = extract<31:24>(v2051)
  t282 = extract<23:16>(v2051)
  t283 = extract<15:8>(v2051)
  t284 = extract<63:56>(v2053)
  t285 = extract<55:48>(v2053)
  t286 = extract<47:40>(v2053)
  t287 = extract<39:32>(v2053)
  t288 = extract<31:24>(v2053)
  t289 = extract<23:16>(v2053)
  t290 = extract<15:8>(v2053)
  t291 = extract<63:56>(v2055)
  t292 = extract<55:48>(v2055)
  t293 = extract<47:40>(v2055)
  t294 = extract<39:32>(v2055)
  t295 = extract<31:24>(v2055)
  t296 = extract<23:16>(v2055)
  t297 = extract<15:8>(v2055)
  t298 = extract<63:56>(v2057)
  t299 = extract<55:48>(v2057)
  t300 = extract<47:40>(v2057)
  t301 = extract<39:32>(v2057)
  t302 = extract<31:24>(v2057)
  t303 = extract<23:16>(v2057)
  t304 = extract<15:8>(v2057)
  t305 = extract<63:56>(v2403)
  t306 = extract<55:48>(v2403)
  t307 = extract<47:40>(v2403)
  t308 = extract<39:32>(v2403)
  t309 = extract<31:24>(v2403)
  t310 = extract<23:16>(v2403)
  t311 = extract<15:8>(v2403)
  t312 = extract<63:56>(v2059)
  t313 = extract<55:48>(v2059)
  t314 = extract<47:40>(v2059)
  t315 = extract<39:32>(v2059)
  t316 = extract<31:24>(v2059)
  t317 = extract<23:16>(v2059)
  t318 = extract<15:8>(v2059)
  t319 = extract<63:56>(v2049)
  t320 = extract<55:48>(v2049)
  t321 = extract<47:40>(v2049)
  t322 = extract<39:32>(v2049)
  t323 = extract<31:24>(v2049)
  t324 = extract<23:16>(v2049)
  t325 = extract<15:8>(v2049)
  t326 = extract<63:56>(v2805)
  t327 = extract<55:48>(v2805)
  t328 = extract<47:40>(v2805)
  t329 = extract<39:32>(v2805)
  t330 = extract<31:24>(v2805)
  t331 = extract<23:16>(v2805)
  t332 = extract<15:8>(v2805)
  t333 = extract<31:0>(v2055)
  t334 = (v3382 * 0x3901fe39)
  t335 = extract<63:56>(v3386)
  t336 = extract<55:48>(v3386)
  t337 = extract<47:40>(v3386)
  t338 = extract<39:32>(v3386)
  t339 = extract<31:24>(v3385)
  t340 = extract<23:16>(v3385)
  t341 = extract<15:8>(v3385)
  t342 = extract<63:56>(v3608)
  t343 = extract<55:48>(v3608)
  t344 = extract<47:40>(v3608)
  t345 = extract<39:32>(v3608)
  t346 = extract<31:24>(v3608)
  t347 = extract<23:16>(v3608)
  t348 = extract<15:8>(v3608)
  t349 = extract<63:56>(v3621)
  t350 = extract<55:48>(v3621)
  t351 = extract<47:40>(v3621)
  t352 = extract<39:32>(v3621)
  t353 = extract<31:24>(v3621)
  t354 = extract<23:16>(v3621)
  t355 = extract<15:8>(v3621)
  t356 = extract<63:56>(v3636)
  t357 = extract<55:48>(v3636)
  t358 = extract<47:40>(v3636)
  t359 = extract<39:32>(v3636)
  t360 = extract<31:24>(v3636)
  t361 = extract<23:16>(v3636)
  t362 = extract<15:8>(v3636)
  t363 = extract<63:56>(v3662)
  t364 = extract<55:48>(v3662)
  t365 = extract<47:40>(v3662)
  t366 = extract<39:32>(v3662)
  t367 = extract<31:24>(v3662)
  t368 = extract<23:16>(v3662)
  t369 = extract<15:8>(v3662)
  t370 = extract<63:56>(v3675)
  t371 = extract<55:48>(v3675)
  t372 = extract<47:40>(v3675)
  t373 = extract<39:32>(v3675)
  t374 = extract<31:24>(v3675)
  t375 = extract<23:16>(v3675)
  t376 = extract<15:8>(v3675)
  t377 = extract<63:56>(v3701)
  t378 = extract<55:48>(v3701)
  t379 = extract<47:40>(v3701)
  t380 = extract<39:32>(v3701)
  t381 = extract<31:24>(v3701)
  t382 = extract<23:16>(v3701)
  t383 = extract<15:8>(v3701)
  t384 = extract<63:56>(v4403)
  t385 = extract<55:48>(v4403)
  t386 = extract<47:40>(v4403)
  t387 = extract<39:32>(v4403)
  t388 = extract<31:24>(v4403)
  t389 = extract<23:16>(v4403)
  t390 = extract<15:8>(v4403)
  t391 = (v4496 - v4503)
  t392 = (extract<31:0>(v4515) & extract<31:0>(v4445))
  t393 = extract<63:56>(v4518)
  t394 = extract<55:48>(v4518)
  t395 = extract<47:40>(v4518)
  t396 = extract<39:32>(v4518)
  t397 = extract<31:24>(v4517)
  t398 = extract<23:16>(v4517)
  t399 = extract<15:8>(v4517)
  t400 = ((v4855 == 0) ? 0x1 : 0x0)
  t401 = extract<63:56>(v4914)
  t402 = extract<55:48>(v4914)
  t403 = extract<47:40>(v4914)
  t404 = extract<39:32>(v4914)
  t405 = extract<31:24>(v4914)
  t406 = extract<23:16>(v4914)
  t407 = extract<15:8>(v4914)
  t408 = extract<31:0>((v5008 + v5010))
  t409 = extract<31:0>((v5001 + v5013))
  t410 = (v5015 + 0xe724244b)
  t411 = extract<63:56>(v5019)
  t412 = extract<55:48>(v5019)
  t413 = extract<47:40>(v5019)
  t414 = extract<39:32>(v5019)
  t415 = extract<31:24>(v5018)
  t416 = extract<23:16>(v5018)
  t417 = extract<15:8>(v5018)
  t418 = extract<63:56>(v5052)
  t419 = extract<55:48>(v5052)
  t420 = extract<47:40>(v5052)
  t421 = extract<39:32>(v5052)
  t422 = extract<31:24>(v5052)
  t423 = extract<23:16>(v5052)
  t424 = extract<15:8>(v5052)
  t425 = extract<63:56>(v5092)
  t426 = extract<55:48>(v5092)
  t427 = extract<47:40>(v5092)
  t428 = extract<39:32>(v5092)
  t429 = extract<31:24>(v5092)
  t430 = extract<23:16>(v5092)
  t431 = extract<15:8>(v5092)
  t432 = (extract<31:0>(v5195) & extract<31:0>(v5483))
  t433 = extract<63:56>(v5493)
  t434 = extract<55:48>(v5493)
  t435 = extract<47:40>(v5493)
  t436 = extract<39:32>(v5493)
  t437 = extract<31:24>(v5493)
  t438 = extract<23:16>(v5493)
  t439 = extract<15:8>(v5493)
  t440 = extract<63:56>(v5508)
  t441 = extract<55:48>(v5508)
  t442 = extract<47:40>(v5508)
  t443 = extract<39:32>(v5508)
  t444 = extract<31:24>(v5508)
  t445 = extract<23:16>(v5508)
  t446 = extract<15:8>(v5508)
  t447 = extract<31:0>((v5508 + v5159))
  t448 = (v5527 + 0x240d47c5)
  t449 = extract<31:24>(v5530)
  t450 = extract<23:16>(v5530)
  t451 = extract<15:8>(v5530)
  t452 = (0xb70305c6 & v5530)
  t453 = (v5546 * 0x3901fe39)
  t454 = (0xcb35d675 + v5554)
  t455 = (v5561 + 0xffc830b2)
  t456 = (v5570 >> 0x1f)
  t457 = extract<31:24>(v5579)
  t458 = extract<23:16>(v5579)
  t459 = extract<15:8>(v5579)
  t460 = extract<63:56>(v6291)
  t461 = extract<55:48>(v6291)
  t462 = extract<47:40>(v6291)
  t463 = extract<39:32>(v6291)
  t464 = extract<31:24>(v6291)
  t465 = extract<23:16>(v6291)
  t466 = extract<15:8>(v6291)
  t467 = extract<63:56>(v6801)
  t468 = extract<55:48>(v6801)
  t469 = extract<47:40>(v6801)
  t470 = extract<39:32>(v6801)
  t471 = extract<31:24>(v6801)
  t472 = extract<23:16>(v6801)
  t473 = extract<15:8>(v6801)
  t474 = (0xc502f98a & v5530)
  t475 = extract<63:56>(v6919)
  t476 = extract<55:48>(v6919)
  t477 = extract<47:40>(v6919)
  t478 = extract<39:32>(v6919)
  t479 = extract<31:24>(v6919)
  t480 = extract<23:16>(v6919)
  t481 = extract<15:8>(v6919)
  t482 = extract<31:0>(v6919)
  t483 = (v6976 - v6941)
  t484 = (v6976 - v6968)
  t485 = (extract<31:0>(v6999) - zext<?>(v7003))
  t486 = extract<63:56>(v7098)
  t487 = extract<55:48>(v7098)
  t488 = extract<47:40>(v7098)
  t489 = extract<39:32>(v7098)
  t490 = extract<31:24>(v7098)
  t491 = extract<23:16>(v7098)
  t492 = extract<15:8>(v7098)
  t493 = (~(extract<7:0>(v5579)) | 0x1)
  t494 = zext<?>(v7163)
  t495 = (((v4855 == 0) ? 0x1 : 0x0) | 0x1)
  t496 = zext<?>(v7167)
  t497 = (v7164 & v7168)
  t498 = extract<63:56>(v7400)
  t499 = extract<55:48>(v7400)
  t500 = extract<47:40>(v7400)
  t501 = extract<39:32>(v7400)
  t502 = extract<31:24>(v7400)
  t503 = extract<23:16>(v7400)
  t504 = extract<15:8>(v7400)
  t505 = (extract<31:0>(v7533) + zext<?>(v7553))
  t506 = ((v7559 + 0xffffffff) + 0x1)
  t507 = extract<63:56>(v7201)
  t508 = extract<55:48>(v7201)
  t509 = extract<47:40>(v7201)
  t510 = extract<39:32>(v7201)
  t511 = extract<31:24>(v7201)
  t512 = extract<23:16>(v7201)
  t513 = extract<15:8>(v7201)
  t514 = extract<63:56>(v7992)
  t515 = extract<55:48>(v7992)
  t516 = extract<47:40>(v7992)
  t517 = extract<39:32>(v7992)
  t518 = extract<31:24>(v7992)
  t519 = extract<23:16>(v7992)
  t520 = extract<15:8>(v7992)
  t521 = extract<63:56>(v8382)
  t522 = extract<55:48>(v8382)
  t523 = extract<47:40>(v8382)
  t524 = extract<39:32>(v8382)
  t525 = extract<31:24>(v8382)
  t526 = extract<23:16>(v8382)
  t527 = extract<15:8>(v8382)
  t528 = extract<63:56>(v8414)
  t529 = extract<55:48>(v8414)
  t530 = extract<47:40>(v8414)
  t531 = extract<39:32>(v8414)
  t532 = extract<31:24>(v8414)
  t533 = extract<23:16>(v8414)
  t534 = extract<15:8>(v8414)
  t535 = extract<63:56>(v8412)
  t536 = extract<55:48>(v8412)
  t537 = extract<47:40>(v8412)
  t538 = extract<39:32>(v8412)
  t539 = extract<31:24>(v8412)
  t540 = extract<23:16>(v8412)
  t541 = extract<15:8>(v8412)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e38a9d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404c8749: mov rbp, rsp
    rbp = v2770;

    // 0x1404c8753: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1404c8762: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x1404c876a: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1404c8791: lea rcx, [rax + r11]
    rcx = t1;

    // 0x1404c879c: neg rcx
    rcx = t2;

    // 0x1404c879f: add rcx, rbp
    rcx = t3;

    // 0x1404c87a2: add rcx, -0x138
    rcx = t4;

    // 0x1404c87b3: add rdx, rcx
    rdx = t5;

    // 0x1404c87c4: mov r8, rcx
    r8 = v2884;

    // 0x1404c87c7: mov r14, rcx
    r14 = v2884;

    // 0x1404c87ca: xor r8, rdi
    r8 = v2886;

    // 0x1404c87d1: mov rcx, r8
    rcx = v2899;

    // 0x1404c87d8: mov rsi, r8
    rsi = v2899;

    // 0x1404c87ec: mov r10, r14
    r10 = v2890;

    // 0x1404c87ef: xor r10, r9
    r10 = v2928;

    // 0x1404c87f6: mov rcx, r10
    rcx = v2939;

    // 0x1404c87fd: mov r15, r10
    r15 = v2939;

    // 0x1404c8804: shr r15, cl
    r15 = v2954;

    // 0x1404c8833: mov r8, r14
    r8 = v2890;

    // 0x1404c8836: xor r8, rsi
    r8 = v3006;

    // 0x1404c883d: mov rcx, r8
    rcx = v3028;

    // 0x1404c8844: mov r9, r8
    r9 = v3028;

    // 0x1404c886b: or rcx, rdi
    rcx = v2999;

    // 0x1404c887c: mov r8, r14
    r8 = v2890;

    // 0x1404c887f: xor r8, rdi
    r8 = v3111;

    // 0x1404c8886: mov rcx, r8
    rcx = v3122;

    // 0x1404c888d: mov r9, r8
    r9 = v3122;

    // 0x1404c88ae: mov r15, r12
    r15 = v2673;

    // 0x1404c88b8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1404c88cd: imul rdx, r12
    rdx = v2876;

    // 0x1404c88d8: mov rsi, r11
    rsi = v2805;

    // 0x1404c88db: sub rsi, rdi
    rsi = t6;

    // 0x1404c88de: mov r11, rdi
    r11 = v3209;

    // 0x1404c88e1: add rsi, rax
    rsi = t7;

    // 0x1404c88ee: add rdi, rsi
    rdi = t8;

    // 0x1404c88f1: add rdi, rdx
    rdi = t9;

    // 0x1404c890b: mov rdx, rsi
    rdx = v3260;

    // 0x1404c891e: mov r9, rcx
    r9 = v3192;

    // 0x1404c8921: mov r14, rcx
    r14 = v3192;

    // 0x1404c8924: mov rcx, r11
    rcx = v3221;

    // 0x1404c893a: imul r8, r12
    r8 = v3280;

    // 0x1404c895d: mov edx, dword ptr [r15 + 0x100]
    rdx = t10;

    // 0x1404c8964: imul edx, eax
    rdx = t11;

    // 0x1404c89a5: mov rdx, rcx
    rdx = v3292;

    // 0x1404c89ab: mov rcx, r14
    rcx = v3290;

    // 0x1404c89ae: mov r10, rdx
    r10 = v3460;

    // 0x1404c89ce: mov r14, rsi
    r14 = v3260;

    // 0x1404c89e8: sub r10, rax
    r10 = v3523;

    // 0x1404c89f8: imul r15, r12
    r15 = v3511;

    // 0x1404c8a02: mov r15, rcx
    r15 = v3468;

    // 0x1404c8a05: add rbx, rax
    rbx = v3561;

    // 0x1404c8a08: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2826;

    // 0x1404c8a10: add rbx, r14
    rbx = v3571;

    // 0x1404c8a13: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1404c8a1a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1404c8a25: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1404c8a2e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1404c8a3a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1404c8a3f: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1404c8a4e: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1404c8a5d: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x1404c8a6c: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x1404c8a8a: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1404c8ace: mov r10, rsi
    r10 = v3260;

    // 0x1404c8af1: mov r12, qword ptr [rbp - 0x20]
    r12 = v3198;

    // 0x1404c8af5: imul r11, r12
    r11 = v3767;

    // 0x1404c8b10: sub r9, rdi
    r9 = v3835;

    // 0x1404c8b2a: lea rbx, [r9 + rdi]
    rbx = v3860;

    // 0x1404c8b5c: or rbx, rdi
    rbx = v3928;

    // 0x1404c8ba5: sub r8, rdi
    r8 = v4011;

    // 0x1404c8bb5: imul r9, r12
    r9 = v3999;

    // 0x1404c8bbf: add r11, rdi
    r11 = v4049;

    // 0x1404c8bc2: mov rdx, rcx
    rdx = v3579;

    // 0x1404c8bc9: add r11, rsi
    r11 = v4057;

    // 0x1404c8c0e: add rsi, rdi
    rsi = v4136;

    // 0x1404c8c22: mov rdi, rax
    rdi = v3634;

    // 0x1404c8c25: xor rdi, rsi
    rdi = t12;

    // 0x1404c8c28: imul rdi, rsi
    rdi = t13;

    // 0x1404c8c2c: mov rcx, rdi
    rcx = v4178;

    // 0x1404c8c2f: shr rcx, 0x3c
    rcx = t14;

    // 0x1404c8c33: mov r11, rdi
    r11 = v4178;

    // 0x1404c8c36: shr r11, 0x20
    r11 = t15;

    // 0x1404c8c3a: shr r11, cl
    r11 = t16;

    // 0x1404c8c47: mov rbx, rax
    rbx = v3634;

    // 0x1404c8c4a: xor rbx, r9
    rbx = t17;

    // 0x1404c8c4d: imul rbx, r9
    rbx = t18;

    // 0x1404c8c51: mov rcx, rbx
    rcx = v4218;

    // 0x1404c8c54: shr rcx, 0x3c
    rcx = t19;

    // 0x1404c8c58: mov r8, rbx
    r8 = v4218;

    // 0x1404c8c5b: shr r8, 0x20
    r8 = t20;

    // 0x1404c8c5f: shr r8, cl
    r8 = t21;

    // 0x1404c8c62: xor r11, rdi
    r11 = t22;

    // 0x1404c8c65: imul r11, rsi
    r11 = t23;

    // 0x1404c8c69: xor r8, rbx
    r8 = t24;

    // 0x1404c8c6c: imul r8, r9
    r8 = t25;

    // 0x1404c8c7a: mov r9, rax
    r9 = v3634;

    // 0x1404c8c7d: xor r9, rdi
    r9 = t26;

    // 0x1404c8c80: imul r9, rdi
    r9 = t27;

    // 0x1404c8c84: mov rcx, r9
    rcx = v4280;

    // 0x1404c8c87: shr rcx, 0x3c
    rcx = t28;

    // 0x1404c8c8b: mov rsi, r9
    rsi = v4280;

    // 0x1404c8c8e: shr rsi, 0x20
    rsi = t29;

    // 0x1404c8c92: shr rsi, cl
    rsi = t30;

    // 0x1404c8c95: xor rsi, r9
    rsi = t31;

    // 0x1404c8c98: imul rsi, rdi
    rsi = t32;

    // 0x1404c8c9c: xor rsi, r8
    rsi = t33;

    // 0x1404c8ca9: mov r9, rax
    r9 = v3634;

    // 0x1404c8cac: xor r9, rdi
    r9 = t34;

    // 0x1404c8caf: imul r9, rdi
    r9 = t35;

    // 0x1404c8cb3: mov rcx, r9
    rcx = v4338;

    // 0x1404c8cb6: shr rcx, 0x3c
    rcx = t36;

    // 0x1404c8cba: mov rbx, r9
    rbx = v4338;

    // 0x1404c8cbd: shr rbx, 0x20
    rbx = t37;

    // 0x1404c8cc1: shr rbx, cl
    rbx = t38;

    // 0x1404c8cce: xor rcx, rsi
    rcx = t39;

    // 0x1404c8cd1: xor rbx, r9
    rbx = t40;

    // 0x1404c8cd4: imul rbx, rdi
    rbx = t41;

    // 0x1404c8cd8: xor rbx, r8
    rbx = t42;

    // 0x1404c8ce5: xor r9, rbx
    r9 = t43;

    // 0x1404c8ce8: xor r11, r8
    r11 = t44;

    // 0x1404c8cfc: add rsi, r11
    rsi = t45;

    // 0x1404c8d01: or r9, rcx
    r9 = t46;

    // 0x1404c8d04: sete dil
    rdi = t47;

    // 0x1404c8d12: xor rax, r9
    rax = t48;

    // 0x1404c8d15: imul rax, r9
    rax = t49;

    // 0x1404c8d19: mov rcx, rax
    rcx = v4456;

    // 0x1404c8d1c: shr rcx, 0x3c
    rcx = t50;

    // 0x1404c8d20: mov rbx, rax
    rbx = v4456;

    // 0x1404c8d23: shr rbx, 0x20
    rbx = t51;

    // 0x1404c8d27: shr rbx, cl
    rbx = t52;

    // 0x1404c8d2a: xor rbx, rax
    rbx = t53;

    // 0x1404c8d2d: imul rbx, r9
    rbx = t54;

    // 0x1404c8d31: xor rbx, r8
    rbx = t55;

    // 0x1404c8d46: sete al
    rax = t56;

    // 0x1404c8d49: and eax, edi
    rax = t57;

    // 0x1404c8d4b: mov r14, rax
    r14 = v4518;

    // 0x1404c8d5f: mov r11, qword ptr [rbp - 0x98]
    r11 = v3636;

    // 0x1404c8d66: mov rax, r11
    rax = v4540;

    // 0x1404c8d69: xor rax, r8
    rax = t58;

    // 0x1404c8d6c: imul rax, r8
    rax = t59;

    // 0x1404c8d70: mov rcx, rax
    rcx = v4551;

    // 0x1404c8d73: shr rcx, 0x3c
    rcx = t60;

    // 0x1404c8d77: mov rdi, rax
    rdi = v4551;

    // 0x1404c8d7a: shr rdi, 0x20
    rdi = t61;

    // 0x1404c8d7e: shr rdi, cl
    rdi = t62;

    // 0x1404c8d81: xor rdi, rax
    rdi = t63;

    // 0x1404c8d8e: mov rbx, r11
    rbx = v4540;

    // 0x1404c8d91: xor rbx, r9
    rbx = t64;

    // 0x1404c8d94: imul rbx, r9
    rbx = t65;

    // 0x1404c8d98: mov rcx, rbx
    rcx = v4598;

    // 0x1404c8d9b: shr rcx, 0x3c
    rcx = t66;

    // 0x1404c8d9f: mov rax, rbx
    rax = v4598;

    // 0x1404c8da2: shr rax, 0x20
    rax = t67;

    // 0x1404c8da6: shr rax, cl
    rax = t68;

    // 0x1404c8da9: imul rdi, r8
    rdi = t69;

    // 0x1404c8dad: xor rax, rbx
    rax = t70;

    // 0x1404c8db0: imul rax, r9
    rax = t71;

    // 0x1404c8db4: xor rdi, rax
    rdi = t72;

    // 0x1404c8dc1: mov r9, r11
    r9 = v4540;

    // 0x1404c8dc4: xor r9, r8
    r9 = t73;

    // 0x1404c8dc7: imul r9, r8
    r9 = t74;

    // 0x1404c8dcb: mov rcx, r9
    rcx = v4660;

    // 0x1404c8dce: shr rcx, 0x3c
    rcx = t75;

    // 0x1404c8dd2: mov rbx, r9
    rbx = v4660;

    // 0x1404c8dd5: shr rbx, 0x20
    rbx = t76;

    // 0x1404c8dd9: shr rbx, cl
    rbx = t77;

    // 0x1404c8de6: xor rcx, rdi
    rcx = t78;

    // 0x1404c8de9: xor rbx, r9
    rbx = t79;

    // 0x1404c8dec: imul rbx, r8
    rbx = t80;

    // 0x1404c8df0: xor rbx, rax
    rbx = t81;

    // 0x1404c8dfd: xor rdi, rbx
    rdi = t82;

    // 0x1404c8e00: or rdi, rcx
    rdi = t83;

    // 0x1404c8e0d: mov r9, r11
    r9 = v4540;

    // 0x1404c8e10: mov r15, r11
    r15 = v4540;

    // 0x1404c8e13: xor r9, r8
    r9 = t84;

    // 0x1404c8e16: imul r9, r8
    r9 = t85;

    // 0x1404c8e1a: mov rcx, r9
    rcx = v4745;

    // 0x1404c8e1d: shr rcx, 0x3c
    rcx = t86;

    // 0x1404c8e21: mov rbx, r9
    rbx = v4745;

    // 0x1404c8e24: shr rbx, 0x20
    rbx = t87;

    // 0x1404c8e28: shr rbx, cl
    rbx = t88;

    // 0x1404c8e2b: xor rbx, r9
    rbx = t89;

    // 0x1404c8e2e: imul rbx, r8
    rbx = t90;

    // 0x1404c8e32: xor rbx, rax
    rbx = t91;

    // 0x1404c8e3f: xor rcx, rbx
    rcx = t92;

    // 0x1404c8e42: imul rsi, r14
    rsi = t93;

    // 0x1404c8e46: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3445;

    // 0x1404c8e59: sub r8, rsi
    r8 = t94;

    // 0x1404c8e6b: or rcx, rdi
    rcx = t95;

    // 0x1404c8e6e: sete r11b
    r11 = t96;

    // 0x1404c8e80: mov r9, r15
    r9 = v4736;

    // 0x1404c8e83: xor r9, rdi
    r9 = t97;

    // 0x1404c8e86: imul r9, rdi
    r9 = t98;

    // 0x1404c8e8a: mov rcx, r9
    rcx = v4874;

    // 0x1404c8e8d: shr rcx, 0x3c
    rcx = t99;

    // 0x1404c8e91: mov rbx, r9
    rbx = v4874;

    // 0x1404c8e94: shr rbx, 0x20
    rbx = t100;

    // 0x1404c8e98: shr rbx, cl
    rbx = t101;

    // 0x1404c8e9b: xor rbx, r9
    rbx = t102;

    // 0x1404c8e9e: imul rbx, rdi
    rbx = t103;

    // 0x1404c8ea2: xor rbx, rax
    rbx = t104;

    // 0x1404c8eac: add r8, rsi
    r8 = v4801;

    // 0x1404c8eaf: mov rax, rbx
    rax = v4914;

    // 0x1404c8eb2: sub rax, r8
    rax = t105;

    // 0x1404c8ebf: add r9, rax
    r9 = t106;

    // 0x1404c8ed0: add r9, r8
    r9 = v4932;

    // 0x1404c8ee8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3675;

    // 0x1404c8eef: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3386;

    // 0x1404c8ef3: lea edi, [rcx + rdx]
    rdi = t107;

    // 0x1404c8ef6: lea ecx, [rax + rdi]
    rcx = t108;

    // 0x1404c8ef9: add ecx, 0xe724244b
    rcx = t109;

    // 0x1404c8eff: mov rax, rcx
    rax = v5019;

    // 0x1404c8f02: mov rdx, rcx
    rdx = v5019;

    // 0x1404c8f0c: sub rax, r15
    rax = t110;

    // 0x1404c8f19: add rcx, rax
    rcx = t111;

    // 0x1404c8f44: sub rax, r9
    rax = t112;

    // 0x1404c8f73: imul rcx, rdx
    rcx = t113;

    // 0x1404c8f87: add rcx, r8
    rcx = t114;

    // 0x1404c8f8a: setns r12b
    r12 = t115;

    // 0x1404c8f98: mov rax, rdi
    rax = v5013;

    // 0x1404c8f9b: xor rax, rbx
    rax = t116;

    // 0x1404c8f9e: imul rax, rbx
    rax = t117;

    // 0x1404c8fa2: mov rcx, rax
    rcx = v5208;

    // 0x1404c8fa5: shr rcx, 0x3c
    rcx = t118;

    // 0x1404c8fa9: mov rdx, rax
    rdx = v5208;

    // 0x1404c8fac: shr rdx, 0x20
    rdx = t119;

    // 0x1404c8fb0: shr rdx, cl
    rdx = t120;

    // 0x1404c8fb3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3935;

    // 0x1404c8fc2: xor rdx, rax
    rdx = t121;

    // 0x1404c8fc5: imul rdx, rbx
    rdx = t122;

    // 0x1404c8fd3: mov r10, rdi
    r10 = v5013;

    // 0x1404c8fd6: xor r10, rax
    r10 = t123;

    // 0x1404c8fd9: imul r10, rax
    r10 = t124;

    // 0x1404c8fdd: mov rcx, r10
    rcx = v5274;

    // 0x1404c8fe0: shr rcx, 0x3c
    rcx = t125;

    // 0x1404c8fe4: mov rbx, r10
    rbx = v5274;

    // 0x1404c8fe7: shr rbx, 0x20
    rbx = t126;

    // 0x1404c8feb: shr rbx, cl
    rbx = t127;

    // 0x1404c8fee: xor rbx, r10
    rbx = t128;

    // 0x1404c8ff1: imul rbx, rax
    rbx = t129;

    // 0x1404c8ff5: xor rbx, rdx
    rbx = t130;

    // 0x1404c9002: mov rsi, rdi
    rsi = v5013;

    // 0x1404c9005: xor rsi, r11
    rsi = t131;

    // 0x1404c9008: imul rsi, r11
    rsi = t132;

    // 0x1404c900c: mov rcx, rsi
    rcx = v5332;

    // 0x1404c900f: shr rcx, 0x3c
    rcx = t133;

    // 0x1404c9013: mov r10, rsi
    r10 = v5332;

    // 0x1404c9016: shr r10, 0x20
    r10 = t134;

    // 0x1404c901a: shr r10, cl
    r10 = t135;

    // 0x1404c9027: xor rax, rbx
    rax = t136;

    // 0x1404c902a: xor r10, rsi
    r10 = t137;

    // 0x1404c902d: imul r10, r11
    r10 = t138;

    // 0x1404c9031: xor r10, rdx
    r10 = t139;

    // 0x1404c903e: xor rdi, rsi
    rdi = t140;

    // 0x1404c9041: imul rdi, rsi
    rdi = t141;

    // 0x1404c9045: mov rcx, rdi
    rcx = v5397;

    // 0x1404c9048: shr rcx, 0x3c
    rcx = t142;

    // 0x1404c904c: mov r11, rdi
    r11 = v5397;

    // 0x1404c904f: shr r11, 0x20
    r11 = t143;

    // 0x1404c9053: shr r11, cl
    r11 = t144;

    // 0x1404c9060: xor rcx, r10
    rcx = t145;

    // 0x1404c9063: or rcx, rax
    rcx = t146;

    // 0x1404c9066: xor r11, rdi
    r11 = t147;

    // 0x1404c9069: imul r11, rsi
    r11 = t148;

    // 0x1404c906d: xor r11, rdx
    r11 = t149;

    // 0x1404c907a: xor rax, r11
    rax = t150;

    // 0x1404c907f: or rax, rcx
    rax = t151;

    // 0x1404c9082: setne dl
    rdx = t152;

    // 0x1404c9085: and r12d, edx
    r12 = t153;

    // 0x1404c9088: imul r12, qword ptr [rbp - 0x58]
    r12 = t154;

    // 0x1404c9094: add r15, r12
    r15 = t155;

    // 0x1404c909e: lea eax, [r15 + r13]
    rax = t156;

    // 0x1404c90a2: add eax, 0x240d47c5
    rax = t157;

    // 0x1404c90aa: and r14d, eax
    r14 = t158;

    // 0x1404c90ad: imul r14d, dword ptr [rbp - 0x40]
    r14 = t159;

    // 0x1404c90b2: mov rax, qword ptr [rbp - 0x60]
    rax = v5124;

    // 0x1404c90b6: add eax, r14d
    rax = t160;

    // 0x1404c90b9: add eax, 0xffc830b2
    rax = t161;

    // 0x1404c90be: shr eax, 0x1f
    rax = t162;

    // 0x1404c90cb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5092;

    // 0x1404c90d3: mov rdi, rcx
    rdi = v5614;

    // 0x1404c90e4: sub r15, r9
    r15 = t163;

    // 0x1404c90e7: sub r15, rcx
    r15 = v5633;

    // 0x1404c90f4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2890;

    // 0x1404c90f8: xor rdx, rax
    rdx = v5649;

    // 0x1404c90ff: mov rcx, rdx
    rcx = v5660;

    // 0x1404c9106: mov rsi, rdx
    rsi = v5660;

    // 0x1404c911f: mov r11, qword ptr [rbp - 0x28]
    r11 = v2826;

    // 0x1404c9134: mov rax, rsi
    rax = v5700;

    // 0x1404c9137: sub rax, r9
    rax = t164;

    // 0x1404c913a: sub rax, rdi
    rax = v5748;

    // 0x1404c913d: sub rax, r15
    rax = v5756;

    // 0x1404c914a: add r13, rax
    r13 = t165;

    // 0x1404c9157: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3716;

    // 0x1404c915e: mov r14, rbx
    r14 = v5784;

    // 0x1404c9161: xor r14, rdx
    r14 = v5782;

    // 0x1404c9168: mov rcx, r14
    rcx = v5795;

    // 0x1404c916f: mov r10, r14
    r10 = v5795;

    // 0x1404c9183: mov rdi, rbx
    rdi = v5784;

    // 0x1404c9186: xor rdi, rsi
    rdi = v5824;

    // 0x1404c918d: mov rcx, rdi
    rcx = v5835;

    // 0x1404c9194: mov rax, rdi
    rax = v5835;

    // 0x1404c91ac: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3198;

    // 0x1404c91b0: mov rsi, r11
    rsi = v5718;

    // 0x1404c91de: mov rdi, rbx
    rdi = v5784;

    // 0x1404c91e1: xor rdi, rsi
    rdi = v5945;

    // 0x1404c91e8: mov rcx, rdi
    rcx = v5956;

    // 0x1404c91ef: mov r11, rdi
    r11 = v5956;

    // 0x1404c9221: mov rdi, rbx
    rdi = v5784;

    // 0x1404c9224: mov rsi, rbx
    rsi = v5784;

    // 0x1404c9227: xor rdi, r12
    rdi = v6022;

    // 0x1404c922e: mov rcx, rdi
    rcx = v6035;

    // 0x1404c9235: mov r11, rdi
    r11 = v6035;

    // 0x1404c9249: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4071;

    // 0x1404c924d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4148;

    // 0x1404c927e: xor rsi, r11
    rsi = v6118;

    // 0x1404c9285: mov rcx, rsi
    rcx = v6127;

    // 0x1404c928c: mov r14, rsi
    r14 = v6127;

    // 0x1404c92a5: mov rax, r14
    rax = v6181;

    // 0x1404c92a8: sub rax, r9
    rax = t166;

    // 0x1404c92ab: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5614;

    // 0x1404c92af: sub rax, rdx
    rax = v6190;

    // 0x1404c92b2: sub rax, r15
    rax = v6200;

    // 0x1404c92b5: sub rax, r13
    rax = v6208;

    // 0x1404c92c2: add rcx, rax
    rcx = t167;

    // 0x1404c92c5: add r9, qword ptr [rbp - 0xc0]
    r9 = t168;

    // 0x1404c92cc: add r9, rdx
    r9 = v6234;

    // 0x1404c92cf: add r9, r15
    r9 = v6242;

    // 0x1404c92d2: add r9, r13
    r9 = v6250;

    // 0x1404c92df: add r13, r9
    r13 = t169;

    // 0x1404c92ea: add r13, rcx
    r13 = v6268;

    // 0x1404c92f1: mov r15, qword ptr [rbp - 0x78]
    r15 = v3608;

    // 0x1404c92f5: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3744;

    // 0x1404c92fc: sub r15, r12
    r15 = v6310;

    // 0x1404c92ff: mov rcx, r15
    rcx = v6314;

    // 0x1404c9311: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x1404c932d: mov rax, rsi
    rax = v6352;

    // 0x1404c9330: sub rax, r12
    rax = v6371;

    // 0x1404c9333: sub rax, rcx
    rax = v6373;

    // 0x1404c9336: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5594;

    // 0x1404c933a: or rsi, qword ptr [rbp - 0xb0]
    rsi = v4960;

    // 0x1404c9349: add rax, rcx
    rax = v6324;

    // 0x1404c9359: add rcx, rcx
    rcx = v6423;

    // 0x1404c9366: add r9, r12
    r9 = v6438;

    // 0x1404c9369: mov rsi, r9
    rsi = v6440;

    // 0x1404c936c: sub r9, rcx
    r9 = v6440;

    // 0x1404c9377: mov r10, r12
    r10 = v6312;

    // 0x1404c938a: mov rdi, r12
    rdi = v6312;

    // 0x1404c93bc: mov rsi, r15
    rsi = v6314;

    // 0x1404c93bf: sub rsi, rax
    rsi = v6579;

    // 0x1404c93c5: sub rdi, rdx
    rdi = v6589;

    // 0x1404c93c8: mov r15, qword ptr [rbp - 0x38]
    r15 = v5729;

    // 0x1404c93d0: add rdx, rdi
    rdx = v6606;

    // 0x1404c93d3: sub rsi, rdi
    rsi = v6581;

    // 0x1404c93d6: mov rcx, rbx
    rcx = v6163;

    // 0x1404c93d9: or rcx, qword ptr [rbp - 0x20]
    rcx = v5890;

    // 0x1404c93e1: add rsi, rdx
    rsi = v6610;

    // 0x1404c93e4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x1404c93fc: imul rax, qword ptr [rbp - 0xd0]
    rax = t170;

    // 0x1404c9404: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3621;

    // 0x1404c940b: sub rax, rsi
    rax = t171;

    // 0x1404c9418: add rdx, rax
    rdx = t172;

    // 0x1404c941b: sub r8, rsi
    r8 = t173;

    // 0x1404c941e: add r8, qword ptr [rbp - 0xd8]
    r8 = t174;

    // 0x1404c9425: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4826;

    // 0x1404c942d: lea rax, [rdx + rsi]
    rax = v6677;

    // 0x1404c9431: sub r8, rdx
    r8 = v6705;

    // 0x1404c9434: mov r9, qword ptr [rbp - 0x18]
    r9 = v6391;

    // 0x1404c943c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3729;

    // 0x1404c9440: sub rsi, rax
    rsi = t175;

    // 0x1404c9443: add rax, r8
    rax = v6719;

    // 0x1404c9446: sub rsi, r8
    rsi = v6737;

    // 0x1404c9449: add r8, rdx
    r8 = v6715;

    // 0x1404c9450: add rax, rsi
    rax = v6745;

    // 0x1404c9453: add r8, rsi
    r8 = v6769;

    // 0x1404c945d: add r8, rax
    r8 = v6773;

    // 0x1404c9464: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x1404c9474: and edx, dword ptr [rbp - 0x58]
    rdx = t176;

    // 0x1404c9481: imul rsi, rdx
    rsi = t177;

    // 0x1404c9485: mov r11, qword ptr [rbp - 0x88]
    r11 = v3662;

    // 0x1404c948c: sub rsi, r11
    rsi = t178;

    // 0x1404c9493: add r11, rsi
    r11 = v6851;

    // 0x1404c9496: sub rdx, r11
    rdx = t179;

    // 0x1404c949d: mov rax, qword ptr [rbp - 0x90]
    rax = v3716;

    // 0x1404c94a4: mov rdi, rax
    rdi = v6885;

    // 0x1404c94be: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3636;

    // 0x1404c94c5: sub rdi, rax
    rdi = v6917;

    // 0x1404c94cc: mov edi, edi
    rdi = t180;

    // 0x1404c94d4: mov rax, rdi
    rax = v6939;

    // 0x1404c94d7: or rax, r8
    rax = t181;

    // 0x1404c94da: neg rax
    rax = t182;

    // 0x1404c94dd: add rax, rdi
    rax = t183;

    // 0x1404c94e0: add rax, 0x7ffffff
    rax = t184;

    // 0x1404c94e6: add rdi, r8
    rdi = t185;

    // 0x1404c94ef: setb r9b
    r9 = t186;

    // 0x1404c94f6: sbb r9d, 0
    r9 = t187;

    // 0x1404c94fa: shl r9, 0x24
    r9 = t188;

    // 0x1404c94fe: and rax, rbx
    rax = t189;

    // 0x1404c9501: sub rax, r11
    rax = t190;

    // 0x1404c9504: add rax, r9
    rax = t191;

    // 0x1404c9507: lea rdi, [r11 + rdx]
    rdi = v6865;

    // 0x1404c950b: sub rax, rdx
    rax = v7040;

    // 0x1404c950e: add rdx, rsi
    rdx = v6861;

    // 0x1404c9515: add rdi, rax
    rdi = v7048;

    // 0x1404c9518: add rdx, rax
    rdx = v7066;

    // 0x1404c9522: add rdx, rdi
    rdx = v7070;

    // 0x1404c952c: mov r9, r10
    r9 = v6647;

    // 0x1404c952f: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2805;

    // 0x1404c9536: mov r13, qword ptr [rbp - 0x68]
    r13 = v6332;

    // 0x1404c953a: sub rdx, r13
    rdx = t192;

    // 0x1404c9547: add rax, rdx
    rax = t193;

    // 0x1404c954a: mov dl, byte ptr [rbp - 2]
    rdx = t194;

    // 0x1404c954d: mov sil, byte ptr [rbp - 1]
    rsi = t195;

    // 0x1404c9551: or sil, dl
    rsi = t196;

    // 0x1404c9554: mov edi, dword ptr [rbp - 0x60]
    rdi = t162;

    // 0x1404c9557: not dil
    rdi = t197;

    // 0x1404c955a: or dil, dl
    rdi = t198;

    // 0x1404c955d: movzx r12d, dil
    r12 = t199;

    // 0x1404c9561: movzx edx, sil
    rdx = t200;

    // 0x1404c9565: and r12d, edx
    r12 = t201;

    // 0x1404c9568: mov r8, r15
    r8 = v6604;

    // 0x1404c956b: or rcx, r15
    rcx = v6604;

    // 0x1404c956e: or r12, rcx
    r12 = v7172;

    // 0x1404c9571: imul r12, rax
    r12 = t202;

    // 0x1404c9575: mov r15, qword ptr [rbp - 0x78]
    r15 = v6352;

    // 0x1404c9579: add r12, r15
    r12 = t203;

    // 0x1404c957c: mov rsi, qword ptr [rbp - 0x130]
    rsi = v2792;

    // 0x1404c9583: sub r15, rsi
    r15 = v7199;

    // 0x1404c9586: mov r10, qword ptr [rbp - 0x18]
    r10 = v6391;

    // 0x1404c9592: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3935;

    // 0x1404c9596: sub rdi, rax
    rdi = v7227;

    // 0x1404c959d: add rax, rdi
    rax = v7237;

    // 0x1404c95a0: add rdi, r15
    rdi = v7221;

    // 0x1404c95b1: sub rdx, rdi
    rdx = v7259;

    // 0x1404c95b4: mov rsi, rdi
    rsi = v7249;

    // 0x1404c95bf: add rax, rsi
    rax = v7281;

    // 0x1404c95c2: sub rdx, rsi
    rdx = v7263;

    // 0x1404c95c5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6163;

    // 0x1404c95cd: add rdx, rax
    rdx = v7285;

    // 0x1404c95d0: mov r15, r9
    r15 = v7117;

    // 0x1404c95e4: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5019;

    // 0x1404c95eb: imul rax, rsi
    rax = t204;

    // 0x1404c95ef: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3675;

    // 0x1404c95f6: sub rax, rdx
    rax = t205;

    // 0x1404c95f9: mov r8, qword ptr [rbp - 0x50]
    r8 = v4826;

    // 0x1404c9601: sub rsi, rdx
    rsi = t206;

    // 0x1404c9604: sub rsi, rax
    rsi = v7352;

    // 0x1404c960b: add rsi, rax
    rsi = v7348;

    // 0x1404c960e: add rdx, rsi
    rdx = v7336;

    // 0x1404c9618: add rsi, rdx
    rsi = v7380;

    // 0x1404c962c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3688;

    // 0x1404c963b: add rax, rcx
    rax = v7421;

    // 0x1404c9648: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2807;

    // 0x1404c964f: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3701;

    // 0x1404c9656: sub r11, r9
    r11 = t207;

    // 0x1404c9663: lea rdi, [r11 + rdx]
    rdi = t208;

    // 0x1404c966b: lea r8, [r9 + rdi]
    r8 = v7443;

    // 0x1404c9673: mov rcx, r13
    rcx = v7121;

    // 0x1404c9686: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6919;

    // 0x1404c968a: and rcx, rbx
    rcx = t209;

    // 0x1404c9699: mov r13, qword ptr [rbp - 0x98]
    r13 = v3636;

    // 0x1404c96a0: shr r13, 0x24
    r13 = t210;

    // 0x1404c96a4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3716;

    // 0x1404c96af: mov r10, qword ptr [rbp - 0x88]
    r10 = v6899;

    // 0x1404c96b9: adc r13d, 0
    r13 = t211;

    // 0x1404c96c8: adc r13d, -1
    r13 = t212;

    // 0x1404c96d3: mov r12, r15
    r12 = v7315;

    // 0x1404c96d6: sub r13d, esi
    r13 = t212;

    // 0x1404c96d9: shl r13, 0x24
    r13 = t213;

    // 0x1404c96dd: or r13, rcx
    r13 = t214;

    // 0x1404c96e0: mov r10, r13
    r10 = v7624;

    // 0x1404c96e3: sub rdx, rdi
    rdx = v7460;

    // 0x1404c96e6: mov rdi, rdx
    rdi = v7633;

    // 0x1404c96ec: add rdx, r11
    rdx = t215;

    // 0x1404c96f1: shr r10, cl
    r10 = t216;

    // 0x1404c96fe: imul rax, qword ptr [rbp - 0xb8]
    rax = t217;

    // 0x1404c9706: add r10, rdi
    r10 = t218;

    // 0x1404c9709: add rax, rdi
    rax = t219;

    // 0x1404c970c: sub r10, r8
    r10 = v7674;

    // 0x1404c970f: sub rdx, r8
    rdx = v7651;

    // 0x1404c9712: sub rax, r8
    rax = v7682;

    // 0x1404c9715: add r8, qword ptr [rbp - 0x48]
    r8 = v7468;

    // 0x1404c9719: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5729;

    // 0x1404c9721: sub rdx, r10
    rdx = v7698;

    // 0x1404c9724: sub rax, r10
    rax = v7706;

    // 0x1404c9727: add r8, r10
    r8 = v7714;

    // 0x1404c972a: mov r11, qword ptr [rbp - 0x20]
    r11 = v5890;

    // 0x1404c9732: sub rax, rdx
    rax = v7736;

    // 0x1404c9735: add r8, rdx
    r8 = v7744;

    // 0x1404c9745: mov r15, qword ptr [rbp - 0x28]
    r15 = v6163;

    // 0x1404c974d: add rcx, rax
    rcx = v7776;

    // 0x1404c9766: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3595;

    // 0x1404c976d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4403;

    // 0x1404c9774: lea rcx, [r8 + rdi]
    rcx = t220;

    // 0x1404c9782: sub rax, rcx
    rax = t221;

    // 0x1404c9785: mov r13, qword ptr [rbp - 0x50]
    r13 = v4826;

    // 0x1404c978d: add rdi, rax
    rdi = v7820;

    // 0x1404c9790: lea rdx, [rdi + r8]
    rdx = t222;

    // 0x1404c9794: mov r10, rdi
    r10 = v7840;

    // 0x1404c9797: mov r9, qword ptr [rbp - 0x120]
    r9 = v3649;

    // 0x1404c979e: mov rdi, r9
    rdi = v7852;

    // 0x1404c97a1: sub rdi, rdx
    rdi = t223;

    // 0x1404c97b1: add rdx, rdi
    rdx = t224;

    // 0x1404c97b9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5700;

    // 0x1404c97bd: sub rsi, r10
    rsi = t225;

    // 0x1404c97c0: sub rsi, rdx
    rsi = v7888;

    // 0x1404c97c3: mov rdi, rsi
    rdi = v7896;

    // 0x1404c97d0: add rsi, rdi
    rsi = t226;

    // 0x1404c97d3: sub r14, r10
    r14 = t227;

    // 0x1404c97da: sub r14, rdx
    r14 = v7916;

    // 0x1404c97dd: sub r14, rsi
    r14 = v7928;

    // 0x1404c97ea: add rdi, r14
    rdi = t228;

    // 0x1404c97ed: add rax, rcx
    rax = v7822;

    // 0x1404c97f0: add rax, rdx
    rax = v7954;

    // 0x1404c97f3: add rax, rsi
    rax = v7962;

    // 0x1404c9800: add rcx, rax
    rcx = t229;

    // 0x1404c9807: add rcx, rdi
    rcx = v7980;

    // 0x1404c981c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4518;

    // 0x1404c9823: imul rax, rdi
    rax = t230;

    // 0x1404c9827: add rax, r9
    rax = t231;

    // 0x1404c983b: add rdx, qword ptr [rbp - 0x108]
    rdx = t232;

    // 0x1404c9842: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4960;

    // 0x1404c984d: sub rcx, rdx
    rcx = v8027;

    // 0x1404c9867: add rcx, rdx
    rcx = v8071;

    // 0x1404c986a: mov r10, qword ptr [rbp - 0x40]
    r10 = v5594;

    // 0x1404c9872: add rcx, rsi
    rcx = v8073;

    // 0x1404c98ae: imul rcx, rdi
    rcx = t233;

    // 0x1404c98bc: add rdx, rcx
    rdx = t234;

    // 0x1404c98c3: sub rcx, rdx
    rcx = v8142;

    // 0x1404c98d0: add rsi, rcx
    rsi = t235;

    // 0x1404c98d7: sub rcx, rsi
    rcx = v8160;

    // 0x1404c98e4: add rdi, rcx
    rdi = t236;

    // 0x1404c98eb: sub rcx, rdi
    rcx = v8182;

    // 0x1404c98f8: add r8, rcx
    r8 = t237;

    // 0x1404c98ff: sub rcx, r8
    rcx = v8204;

    // 0x1404c990c: add r9, rcx
    r9 = t238;

    // 0x1404c9913: sub rcx, r9
    rcx = v8226;

    // 0x1404c9920: add r10, rcx
    r10 = t239;

    // 0x1404c9927: add rax, rdx
    rax = v8019;

    // 0x1404c992a: add rax, rsi
    rax = v8270;

    // 0x1404c992d: add rax, rdi
    rax = v8278;

    // 0x1404c9930: add rax, r8
    rax = v8286;

    // 0x1404c9933: add rax, r9
    rax = v8294;

    // 0x1404c9936: add rax, r10
    rax = v8302;

    // 0x1404c9939: add rax, qword ptr [rbp - 0x10]
    rax = t240;

    // 0x1404c9947: add rcx, rax
    rcx = t241;

    // 0x1404c9951: pop rbp
    rbp = v2057;

    // 0x140445bef: mov rsp, r12
    rsp = v7607;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6639;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6801;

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
    r9 = v7098;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7307;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7400;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7431;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7201;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7790;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8418;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8362;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8362;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8492;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8492;

    // 0x1401b08ad: xor rbx, rdx
    rbx = v8514;

    // 0x1401b08b4: xor rbx, rdi
    rbx = v8528;

    // 0x1401b08cf: xor rcx, rdi
    rcx = v8545;

    // 0x1401b08d2: xor rcx, rax
    rcx = v8547;

    // 0x1401b08ed: xor r8, rax
    r8 = v8567;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x0;

    // 0x1401b0905: sub r9, rax
    r9 = v8582;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t242;
    *(uint8_t*)0x7fff001fee4e = t243;
    *(uint8_t*)0x7fff001fee4d = t244;
    *(uint8_t*)0x7fff001fee4c = t245;
    *(uint8_t*)0x7fff001fee4b = t246;
    *(uint8_t*)0x7fff001fee4a = t247;
    *(uint8_t*)0x7fff001fee49 = t248;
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
    *(uint8_t*)0x7fff001fee77 = t249;
    *(uint8_t*)0x7fff001fee76 = t250;
    *(uint8_t*)0x7fff001fee75 = t251;
    *(uint8_t*)0x7fff001fee74 = t252;
    *(uint8_t*)0x7fff001fee73 = t253;
    *(uint8_t*)0x7fff001fee72 = t254;
    *(uint8_t*)0x7fff001fee71 = t255;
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
    *(uint8_t*)0x7fff001fee97 = t256;
    *(uint8_t*)0x7fff001fee96 = t257;
    *(uint8_t*)0x7fff001fee95 = t258;
    *(uint8_t*)0x7fff001fee94 = t259;
    *(uint8_t*)0x7fff001fee93 = t260;
    *(uint8_t*)0x7fff001fee92 = t261;
    *(uint8_t*)0x7fff001fee91 = t262;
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
    *(uint8_t*)0x7fff001feecf = t263;
    *(uint8_t*)0x7fff001feece = t264;
    *(uint8_t*)0x7fff001feecd = t265;
    *(uint8_t*)0x7fff001feecc = t266;
    *(uint8_t*)0x7fff001feecb = t267;
    *(uint8_t*)0x7fff001feeca = t268;
    *(uint8_t*)0x7fff001feec9 = t269;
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
    *(uint8_t*)0x7fff001fee27 = t270;
    *(uint8_t*)0x7fff001fee26 = t271;
    *(uint8_t*)0x7fff001fee25 = t272;
    *(uint8_t*)0x7fff001fee24 = t273;
    *(uint8_t*)0x7fff001fee23 = t274;
    *(uint8_t*)0x7fff001fee22 = t275;
    *(uint8_t*)0x7fff001fee21 = t276;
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
    *(uint8_t*)0x7fff001fef2f = t277;
    *(uint8_t*)0x7fff001fef2e = t278;
    *(uint8_t*)0x7fff001fef2d = t279;
    *(uint8_t*)0x7fff001fef2c = t280;
    *(uint8_t*)0x7fff001fef2b = t281;
    *(uint8_t*)0x7fff001fef2a = t282;
    *(uint8_t*)0x7fff001fef29 = t283;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t284;
    *(uint8_t*)0x7fff001fef3e = t285;
    *(uint8_t*)0x7fff001fef3d = t286;
    *(uint8_t*)0x7fff001fef3c = t287;
    *(uint8_t*)0x7fff001fef3b = t288;
    *(uint8_t*)0x7fff001fef3a = t289;
    *(uint8_t*)0x7fff001fef39 = t290;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t291;
    *(uint8_t*)0x7fff001fef46 = t292;
    *(uint8_t*)0x7fff001fef45 = t293;
    *(uint8_t*)0x7fff001fef44 = t294;
    *(uint8_t*)0x7fff001fef43 = t295;
    *(uint8_t*)0x7fff001fef42 = t296;
    *(uint8_t*)0x7fff001fef41 = t297;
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
    *(uint8_t*)0x7fff001fef67 = t298;
    *(uint8_t*)0x7fff001fef66 = t299;
    *(uint8_t*)0x7fff001fef65 = t300;
    *(uint8_t*)0x7fff001fef64 = t301;
    *(uint8_t*)0x7fff001fef63 = t302;
    *(uint8_t*)0x7fff001fef62 = t303;
    *(uint8_t*)0x7fff001fef61 = t304;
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
    *(uint8_t*)0x7fff001fef97 = t305;
    *(uint8_t*)0x7fff001fef96 = t306;
    *(uint8_t*)0x7fff001fef95 = t307;
    *(uint8_t*)0x7fff001fef94 = t308;
    *(uint8_t*)0x7fff001fef93 = t309;
    *(uint8_t*)0x7fff001fef92 = t310;
    *(uint8_t*)0x7fff001fef91 = t311;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t312;
    *(uint8_t*)0x7fff001fef9e = t313;
    *(uint8_t*)0x7fff001fef9d = t314;
    *(uint8_t*)0x7fff001fef9c = t315;
    *(uint8_t*)0x7fff001fef9b = t316;
    *(uint8_t*)0x7fff001fef9a = t317;
    *(uint8_t*)0x7fff001fef99 = t318;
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
    *(uint8_t*)0x7fff001fefb7 = t319;
    *(uint8_t*)0x7fff001fefb6 = t320;
    *(uint8_t*)0x7fff001fefb5 = t321;
    *(uint8_t*)0x7fff001fefb4 = t322;
    *(uint8_t*)0x7fff001fefb3 = t323;
    *(uint8_t*)0x7fff001fefb2 = t324;
    *(uint8_t*)0x7fff001fefb1 = t325;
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

    // 0x1403daaec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e38aae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e38abf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404c8748: push rbp
    *(uint8_t*)0x7fff001fee37 = t298;
    *(uint8_t*)0x7fff001fee36 = t299;
    *(uint8_t*)0x7fff001fee35 = t300;
    *(uint8_t*)0x7fff001fee34 = t301;
    *(uint8_t*)0x7fff001fee33 = t302;
    *(uint8_t*)0x7fff001fee32 = t303;
    *(uint8_t*)0x7fff001fee31 = t304;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404c875b: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x1404c877e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x51e3b8281accaf0a;

    // 0x1404c8795: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t326;
    *(uint8_t*)0x7fff001fed0e = t327;
    *(uint8_t*)0x7fff001fed0d = t328;
    *(uint8_t*)0x7fff001fed0c = t329;
    *(uint8_t*)0x7fff001fed0b = t330;
    *(uint8_t*)0x7fff001fed0a = t331;
    *(uint8_t*)0x7fff001fed09 = t332;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x1404c882f: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2890;

    // 0x1404c8858: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2986;

    // 0x1404c88ab: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404c88b1: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1404c893e: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3198;

    // 0x1404c8945: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2826;

    // 0x1404c895a: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x3901fe39;

    // 0x1404c895d: mov edx, dword ptr [r15 + 0x100]
    *(bytes<0>*)<sym> = t333;

    // 0x1404c8964: imul edx, eax
    *(bytes<0>*)<sym> = t334;

    // 0x1404c8967: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
    *(uint64_t*)0x7fff001fee20 = v3386;

    // 0x1404c8986: cmp r13, rax
    *(bytes<0>*)<sym> = 0xac56bf441d4a4691;

    // 0x1404c8989: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1404c899a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xac56bf441d4a4692;

    // 0x1404c89a1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3445;

    // 0x1404c8a1e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x27;
    *(uint8_t*)0x7fff001fed76 = 0x1e;
    *(uint8_t*)0x7fff001fed75 = 0xb2;
    *(uint8_t*)0x7fff001fed74 = 0xac;
    *(uint8_t*)0x7fff001fed73 = 0xe3;
    *(uint8_t*)0x7fff001fed72 = 0x57;
    *(uint8_t*)0x7fff001fed71 = 0x21;
    *(uint64_t*)0x7fff001fed70 = v3595;

    // 0x1404c8a2a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t342;
    *(uint8_t*)0x7fff001fedbe = t343;
    *(uint8_t*)0x7fff001fedbd = t344;
    *(uint8_t*)0x7fff001fedbc = t345;
    *(uint8_t*)0x7fff001fedbb = t346;
    *(uint8_t*)0x7fff001fedba = t347;
    *(uint8_t*)0x7fff001fedb9 = t348;
    *(uint64_t*)0x7fff001fedb8 = v3608;

    // 0x1404c8a33: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t349;
    *(uint8_t*)0x7fff001fed3e = t350;
    *(uint8_t*)0x7fff001fed3d = t351;
    *(uint8_t*)0x7fff001fed3c = t352;
    *(uint8_t*)0x7fff001fed3b = t353;
    *(uint8_t*)0x7fff001fed3a = t354;
    *(uint8_t*)0x7fff001fed39 = t355;
    *(uint64_t*)0x7fff001fed38 = v3621;

    // 0x1404c8a47: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t356;
    *(uint8_t*)0x7fff001fed9e = t357;
    *(uint8_t*)0x7fff001fed9d = t358;
    *(uint8_t*)0x7fff001fed9c = t359;
    *(uint8_t*)0x7fff001fed9b = t360;
    *(uint8_t*)0x7fff001fed9a = t361;
    *(uint8_t*)0x7fff001fed99 = t362;
    *(uint64_t*)0x7fff001fed98 = v3636;

    // 0x1404c8a56: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3649;

    // 0x1404c8a65: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t363;
    *(uint8_t*)0x7fff001fedae = t364;
    *(uint8_t*)0x7fff001fedad = t365;
    *(uint8_t*)0x7fff001fedac = t366;
    *(uint8_t*)0x7fff001fedab = t367;
    *(uint8_t*)0x7fff001fedaa = t368;
    *(uint8_t*)0x7fff001feda9 = t369;
    *(uint64_t*)0x7fff001feda8 = v3662;

    // 0x1404c8a74: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t370;
    *(uint8_t*)0x7fff001fed8e = t371;
    *(uint8_t*)0x7fff001fed8d = t372;
    *(uint8_t*)0x7fff001fed8c = t373;
    *(uint8_t*)0x7fff001fed8b = t374;
    *(uint8_t*)0x7fff001fed8a = t375;
    *(uint8_t*)0x7fff001fed89 = t376;
    *(uint64_t*)0x7fff001fed88 = v3675;

    // 0x1404c8a83: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3688;

    // 0x1404c8a92: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t377;
    *(uint8_t*)0x7fff001fed7e = t378;
    *(uint8_t*)0x7fff001fed7d = t379;
    *(uint8_t*)0x7fff001fed7c = t380;
    *(uint8_t*)0x7fff001fed7b = t381;
    *(uint8_t*)0x7fff001fed7a = t382;
    *(uint8_t*)0x7fff001fed79 = t383;
    *(uint64_t*)0x7fff001fed78 = v3701;

    // 0x1404c8aa4: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3716;

    // 0x1404c8aaf: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3729;

    // 0x1404c8afc: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3744;

    // 0x1404c8b3e: cmp r9, r11
    *(bytes<0>*)<sym> = 0x3c6a682a;

    // 0x1404c8b45: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x3fffffff;

    // 0x1404c8b5f: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3935;

    // 0x1404c8bcc: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4071;

    // 0x1404c8c11: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0x8;
    *(uint64_t*)0x7fff001fed50 = v4148;

    // 0x1404c8ceb: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t384;
    *(uint8_t*)0x7fff001fed26 = t385;
    *(uint8_t*)0x7fff001fed25 = t386;
    *(uint8_t*)0x7fff001fed24 = t387;
    *(uint8_t*)0x7fff001fed23 = t388;
    *(uint8_t*)0x7fff001fed22 = t389;
    *(uint8_t*)0x7fff001fed21 = t390;
    *(uint64_t*)0x7fff001fed20 = v4403;

    // 0x1404c8d3e: cmp rbx, rax
    *(bytes<0>*)<sym> = t391;

    // 0x1404c8d49: and eax, edi
    *(bytes<0>*)<sym> = t392;

    // 0x1404c8d4e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t393;
    *(uint8_t*)0x7fff001fed36 = t394;
    *(uint8_t*)0x7fff001fed35 = t395;
    *(uint8_t*)0x7fff001fed34 = t396;
    *(uint8_t*)0x7fff001fed33 = t397;
    *(uint8_t*)0x7fff001fed32 = t398;
    *(uint8_t*)0x7fff001fed31 = t399;
    *(uint64_t*)0x7fff001fed30 = v4518;

    // 0x1404c8e60: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4826;

    // 0x1404c8e72: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t400;
    *(uint8_t*)0x7fff001fee2f = t400;

    // 0x1404c8ea5: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t401;
    *(uint8_t*)0x7fff001fed2e = t402;
    *(uint8_t*)0x7fff001fed2d = t403;
    *(uint8_t*)0x7fff001fed2c = t404;
    *(uint8_t*)0x7fff001fed2b = t405;
    *(uint8_t*)0x7fff001fed2a = t406;
    *(uint8_t*)0x7fff001fed29 = t407;
    *(uint64_t*)0x7fff001fed28 = v4914;

    // 0x1404c8ec5: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4960;

    // 0x1404c8ef3: lea edi, [rcx + rdx]
    *(bytes<0>*)<sym> = t408;

    // 0x1404c8ef6: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t409;

    // 0x1404c8ef9: add ecx, 0xe724244b
    *(bytes<0>*)<sym> = t410;

    // 0x1404c8f05: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t411;
    *(uint8_t*)0x7fff001fed4e = t412;
    *(uint8_t*)0x7fff001fed4d = t413;
    *(uint8_t*)0x7fff001fed4c = t414;
    *(uint8_t*)0x7fff001fed4b = t415;
    *(uint8_t*)0x7fff001fed4a = t416;
    *(uint8_t*)0x7fff001fed49 = t417;
    *(uint64_t*)0x7fff001fed48 = v5019;

    // 0x1404c8f1c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t418;
    *(uint8_t*)0x7fff001fedde = t419;
    *(uint8_t*)0x7fff001feddd = t420;
    *(uint8_t*)0x7fff001feddc = t421;
    *(uint8_t*)0x7fff001feddb = t422;
    *(uint8_t*)0x7fff001fedda = t423;
    *(uint8_t*)0x7fff001fedd9 = t424;
    *(uint64_t*)0x7fff001fedd8 = v5052;

    // 0x1404c8f47: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
    *(uint64_t*)0x7fff001fee20 = v5092;

    // 0x1404c8f4b: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x28;
    *(uint8_t*)0x7fff001fee06 = 0x9c;
    *(uint8_t*)0x7fff001fee05 = 0x55;
    *(uint8_t*)0x7fff001fee04 = 0x9e;
    *(uint8_t*)0x7fff001fee03 = 0x2;
    *(uint8_t*)0x7fff001fee02 = 0xae;
    *(uint8_t*)0x7fff001fee01 = 0x56;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x1404c8f57: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5124;

    // 0x1404c8fbe: mov qword ptr [r10 + rsi], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x3c;
    *(uint8_t*)0x7fff001fed6a = 0x6a;
    *(uint8_t*)0x7fff001fed69 = 0x68;
    *(uint64_t*)0x7fff001fed68 = v5237;

    // 0x1404c9085: and r12d, edx
    *(bytes<0>*)<sym> = t432;

    // 0x1404c908d: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = t433;
    *(uint8_t*)0x7fff001fed5e = t434;
    *(uint8_t*)0x7fff001fed5d = t435;
    *(uint8_t*)0x7fff001fed5c = t436;
    *(uint8_t*)0x7fff001fed5b = t437;
    *(uint8_t*)0x7fff001fed5a = t438;
    *(uint8_t*)0x7fff001fed59 = t439;
    *(uint64_t*)0x7fff001fed58 = v5493;

    // 0x1404c9097: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t440;
    *(uint8_t*)0x7fff001fed66 = t441;
    *(uint8_t*)0x7fff001fed65 = t442;
    *(uint8_t*)0x7fff001fed64 = t443;
    *(uint8_t*)0x7fff001fed63 = t444;
    *(uint8_t*)0x7fff001fed62 = t445;
    *(uint8_t*)0x7fff001fed61 = t446;
    *(uint64_t*)0x7fff001fed60 = v5508;

    // 0x1404c909e: lea eax, [r15 + r13]
    *(bytes<0>*)<sym> = t447;

    // 0x1404c90a2: add eax, 0x240d47c5
    *(bytes<0>*)<sym> = t448;

    // 0x1404c90a7: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = t449;
    *(uint8_t*)0x7fff001fedda = t450;
    *(uint8_t*)0x7fff001fedd9 = t451;
    *(uint32_t*)0x7fff001fedd8 = v5530;

    // 0x1404c90aa: and r14d, eax
    *(bytes<0>*)<sym> = t452;

    // 0x1404c90ad: imul r14d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t453;

    // 0x1404c90b6: add eax, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x1404c90b9: add eax, 0xffc830b2
    *(bytes<0>*)<sym> = t455;

    // 0x1404c90be: shr eax, 0x1f
    *(bytes<0>*)<sym> = t456;

    // 0x1404c90c1: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t457;
    *(uint8_t*)0x7fff001fedd2 = t458;
    *(uint8_t*)0x7fff001fedd1 = t459;
    *(uint32_t*)0x7fff001fedd0 = v5579;

    // 0x1404c90c7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5594;

    // 0x1404c90d6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5614;

    // 0x1404c911b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x9c;
    *(uint8_t*)0x7fff001fedc6 = 0xbd;
    *(uint8_t*)0x7fff001fedc5 = 0x6d;
    *(uint8_t*)0x7fff001fedc4 = 0xf2;
    *(uint8_t*)0x7fff001fedc3 = 0x9c;
    *(uint8_t*)0x7fff001fedc2 = 0xc0;
    *(uint8_t*)0x7fff001fedc1 = 0xcf;
    *(uint64_t*)0x7fff001fedc0 = v5700;

    // 0x1404c912c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5729;

    // 0x1404c91b5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5890;

    // 0x1404c91cc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x93fcb87007ec678b;

    // 0x1404c9210: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9f85e6b9509c09c5;

    // 0x1404c9254: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v6068;

    // 0x1404c926e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1852668b13240bda;

    // 0x1404c92e6: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6163;

    // 0x1404c92ed: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t460;
    *(uint8_t*)0x7fff001fee26 = t461;
    *(uint8_t*)0x7fff001fee25 = t462;
    *(uint8_t*)0x7fff001fee24 = t463;
    *(uint8_t*)0x7fff001fee23 = t464;
    *(uint8_t*)0x7fff001fee22 = t465;
    *(uint8_t*)0x7fff001fee21 = t466;
    *(uint64_t*)0x7fff001fee20 = v6291;

    // 0x1404c9318: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xad;
    *(uint8_t*)0x7fff001fedce = 0x76;
    *(uint8_t*)0x7fff001fedcd = 0x62;
    *(uint8_t*)0x7fff001fedcc = 0x40;
    *(uint8_t*)0x7fff001fedcb = 0x2e;
    *(uint8_t*)0x7fff001fedca = 0xbb;
    *(uint8_t*)0x7fff001fedc9 = 0x98;
    *(uint64_t*)0x7fff001fedc8 = v6332;

    // 0x1404c9329: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x73;
    *(uint8_t*)0x7fff001fedbe = 0x4c;
    *(uint8_t*)0x7fff001fedbd = 0xae;
    *(uint8_t*)0x7fff001fedbc = 0xf3;
    *(uint8_t*)0x7fff001fedbb = 0x49;
    *(uint8_t*)0x7fff001fedba = 0x1;
    *(uint8_t*)0x7fff001fedb9 = 0xfa;
    *(uint64_t*)0x7fff001fedb8 = v6352;

    // 0x1404c9341: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6391;

    // 0x1404c93a0: cmp rsi, r10
    *(bytes<0>*)<sym> = v6486;

    // 0x1404c93a9: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404c93eb: mov qword ptr [r10], r13
    *(uint8_t*)0x7fff001fee47 = t460;
    *(uint8_t*)0x7fff001fee46 = t461;
    *(uint8_t*)0x7fff001fee45 = t462;
    *(uint8_t*)0x7fff001fee44 = t463;
    *(uint8_t*)0x7fff001fee43 = t464;
    *(uint8_t*)0x7fff001fee42 = t465;
    *(uint8_t*)0x7fff001fee41 = t466;
    *(uint64_t*)0x7fff001fee40 = v6291;

    // 0x1404c93ee: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6639;

    // 0x1404c9460: mov qword ptr [r10 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t467;
    *(uint8_t*)0x7fff001fee76 = t468;
    *(uint8_t*)0x7fff001fee75 = t469;
    *(uint8_t*)0x7fff001fee74 = t470;
    *(uint8_t*)0x7fff001fee73 = t471;
    *(uint8_t*)0x7fff001fee72 = t472;
    *(uint8_t*)0x7fff001fee71 = t473;
    *(uint64_t*)0x7fff001fee70 = v6801;

    // 0x1404c9474: and edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t474;

    // 0x1404c94b7: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6899;

    // 0x1404c94c8: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t475;
    *(uint8_t*)0x7fff001fedb6 = t476;
    *(uint8_t*)0x7fff001fedb5 = t477;
    *(uint8_t*)0x7fff001fedb4 = t478;
    *(uint8_t*)0x7fff001fedb3 = t479;
    *(uint8_t*)0x7fff001fedb2 = t480;
    *(uint8_t*)0x7fff001fedb1 = t481;
    *(uint64_t*)0x7fff001fedb0 = v6919;

    // 0x1404c94cc: mov edi, edi
    *(bytes<0>*)<sym> = t482;

    // 0x1404c94ec: cmp rdi, r8
    *(bytes<0>*)<sym> = t483;

    // 0x1404c94f3: cmp rdi, rax
    *(bytes<0>*)<sym> = t484;

    // 0x1404c94f6: sbb r9d, 0
    *(bytes<0>*)<sym> = t485;

    // 0x1404c9525: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t486;
    *(uint8_t*)0x7fff001fef2e = t487;
    *(uint8_t*)0x7fff001fef2d = t488;
    *(uint8_t*)0x7fff001fef2c = t489;
    *(uint8_t*)0x7fff001fef2b = t490;
    *(uint8_t*)0x7fff001fef2a = t491;
    *(uint8_t*)0x7fff001fef29 = t492;
    *(uint64_t*)0x7fff001fef28 = v7098;

    // 0x1404c955d: movzx r12d, dil
    *(bytes<0>*)<sym> = t493;
    *(bytes<0>*)<sym> = t494;

    // 0x1404c9561: movzx edx, sil
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x1404c9565: and r12d, edx
    *(bytes<0>*)<sym> = t497;

    // 0x1404c95d3: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7307;

    // 0x1404c961b: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t498;
    *(uint8_t*)0x7fff001fef3e = t499;
    *(uint8_t*)0x7fff001fef3d = t500;
    *(uint8_t*)0x7fff001fef3c = t501;
    *(uint8_t*)0x7fff001fef3b = t502;
    *(uint8_t*)0x7fff001fef3a = t503;
    *(uint8_t*)0x7fff001fef39 = t504;
    *(uint64_t*)0x7fff001fef38 = v7400;

    // 0x1404c966f: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x82;
    *(uint8_t*)0x7fff001fedee = 0x85;
    *(uint8_t*)0x7fff001feded = 0xb7;
    *(uint8_t*)0x7fff001fedec = 0xeb;
    *(uint8_t*)0x7fff001fedeb = 0x82;
    *(uint8_t*)0x7fff001fedea = 0xad;
    *(uint8_t*)0x7fff001fede9 = 0x4e;
    *(uint64_t*)0x7fff001fede8 = v7468;

    // 0x1404c96b6: cmp rcx, r10
    *(bytes<0>*)<sym> = v7503;

    // 0x1404c96b9: adc r13d, 0
    *(bytes<0>*)<sym> = t505;

    // 0x1404c96bd: mov qword ptr [r15 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7431;

    // 0x1404c96c4: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1404c96c8: adc r13d, -1
    *(bytes<0>*)<sym> = t506;

    // 0x1404c96cc: mov qword ptr [r15 + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t507;
    *(uint8_t*)0x7fff001fef96 = t508;
    *(uint8_t*)0x7fff001fef95 = t509;
    *(uint8_t*)0x7fff001fef94 = t510;
    *(uint8_t*)0x7fff001fef93 = t511;
    *(uint8_t*)0x7fff001fef92 = t512;
    *(uint8_t*)0x7fff001fef91 = t513;
    *(uint64_t*)0x7fff001fef90 = v7201;

    // 0x1404c9750: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x10;
    *(uint64_t*)0x7fff001fefb0 = v7790;

    // 0x1404c980a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t514;
    *(uint8_t*)0x7fff001fefde = t515;
    *(uint8_t*)0x7fff001fefdd = t516;
    *(uint8_t*)0x7fff001fefdc = t517;
    *(uint8_t*)0x7fff001fefdb = t518;
    *(uint8_t*)0x7fff001fefda = t519;
    *(uint8_t*)0x7fff001fefd9 = t520;
    *(uint64_t*)0x7fff001fefd8 = v7992;

    // 0x1404c9875: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8087;

    // 0x1404c9887: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8106;

    // 0x1404c989c: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8121;

    // 0x140445bf2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x140445bf7;

    // 0x140445bff: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = 0x140445c03;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t521;
    *(uint8_t*)0x7fff001feff6 = t522;
    *(uint8_t*)0x7fff001feff5 = t523;
    *(uint8_t*)0x7fff001feff4 = t524;
    *(uint8_t*)0x7fff001feff3 = t525;
    *(uint8_t*)0x7fff001feff2 = t526;
    *(uint8_t*)0x7fff001feff1 = t527;
    *(uint64_t*)0x7fff001feff0 = v8382;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t528;
    *(uint8_t*)0x7fff001fefee = t529;
    *(uint8_t*)0x7fff001fefed = t530;
    *(uint8_t*)0x7fff001fefec = t531;
    *(uint8_t*)0x7fff001fefeb = t532;
    *(uint8_t*)0x7fff001fefea = t533;
    *(uint8_t*)0x7fff001fefe9 = t534;
    *(uint64_t*)0x7fff001fefe8 = v8414;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t535;
    *(uint8_t*)0x7fff001fefe6 = t536;
    *(uint8_t*)0x7fff001fefe5 = t537;
    *(uint8_t*)0x7fff001fefe4 = t538;
    *(uint8_t*)0x7fff001fefe3 = t539;
    *(uint8_t*)0x7fff001fefe2 = t540;
    *(uint8_t*)0x7fff001fefe1 = t541;
    *(uint64_t*)0x7fff001fefe0 = v8412;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cf140: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
