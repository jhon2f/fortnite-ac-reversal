# Devirtualized pseudocode — chain driver_1403cf8d3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cf8d3` |
| seed | `0x7308c3e292a4ee11` |
| insns_emulated | `3540` |
| expected_insns | `1038` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb30f1d6ba086c9ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1003 |
| raw mem_writes | 6052 |
| stmts after lifting | 2317 |
| constant-only writes before fold | 1117 |
| constant-only writes after fold  | 1117 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 555 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0xf3a266eba8effba0
   rcx = 0xe1e5a55f288b6875
   rdx = 0xb30f1d6ba086b6f8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xb30f1d6ba086c9d0
```

## CSE common sub-expressions

```
    t1 = (v3858 ^ v3856)
    t2 = (v3862 * v3856)
    t3 = (v3873 >> 0x3c)
    t4 = (v3882 >> 0x20)
    t5 = (v3884 >> (zext<64>(extract<7:0>(v3875)) & 0x3f))
    t6 = (v3891 ^ v3869)
    t7 = (v3917 * v3856)
    t8 = (v3930 ^ v3928)
    t9 = (v3932 * v3928)
   t10 = (v3943 >> 0x3c)
   t11 = (v3952 >> 0x20)
   t12 = (v3954 >> (zext<64>(extract<7:0>(v3945)) & 0x3f))
   t13 = (v3961 ^ v3939)
   t14 = (v3968 * v3928)
   t15 = (v3975 ^ v3924)
   t16 = (v3986 + v3979)
   t17 = (v3998 ^ v3996)
   t18 = (v4000 * v3996)
   t19 = (v4011 >> 0x3c)
   t20 = (v4020 >> 0x20)
   t21 = (v4022 >> (zext<64>(extract<7:0>(v4013)) & 0x3f))
   t22 = (v4029 ^ v4007)
   t23 = (v4036 * v3996)
   t24 = (v4043 ^ v3924)
   t25 = (v4056 ^ v4054)
   t26 = (v4058 * v4054)
   t27 = (v4069 >> 0x3c)
   t28 = (v4078 >> 0x20)
   t29 = (v4080 >> (zext<64>(extract<7:0>(v4071)) & 0x3f))
   t30 = (v4094 ^ v4047)
   t31 = (v4087 ^ v4065)
   t32 = (v4103 * v4054)
   t33 = (v4110 ^ v3924)
   t34 = (v4121 ^ v4114)
   t35 = (v4123 | v4096)
   t36 = concat(0x0, ((v4175 == 1) ? 0x1 : 0x0))
   t37 = (v4181 ^ v4179)
   t38 = (v4183 * v4179)
   t39 = (v4194 >> 0x3c)
   t40 = (v4203 >> 0x20)
   t41 = (v4205 >> (zext<64>(extract<7:0>(v4196)) & 0x3f))
   t42 = (v4212 ^ v4190)
   t43 = (v4219 * v4179)
   t44 = (v4226 ^ v3924)
   t45 = concat(0x0, ((v4245 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4417)
   t47 = (v4440 ^ v4438)
   t48 = (v4442 * v4438)
   t49 = (v4453 >> 0x3c)
   t50 = (v4462 >> 0x20)
   t51 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
   t52 = (v4480 ^ v4478)
   t53 = (v4482 * v4478)
   t54 = (v4493 >> 0x3c)
   t55 = (v4502 >> 0x20)
   t56 = (v4504 >> (zext<64>(extract<7:0>(v4495)) & 0x3f))
   t57 = (v4471 ^ v4449)
   t58 = (v4518 * v4438)
   t59 = (v4511 ^ v4489)
   t60 = (v4529 * v4478)
   t61 = (v4525 ^ v4536)
   t62 = (v4547 ^ v4540)
   t63 = (v4571 ^ v4569)
   t64 = (v4573 * v4569)
   t65 = (v4584 >> 0x3c)
   t66 = (v4593 >> 0x20)
   t67 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t68 = (v4602 ^ v4580)
   t69 = (v4609 * v4569)
   t70 = (v4616 ^ v4536)
   t71 = (v4627 ^ v4620)
   t72 = (v4651 ^ v4649)
   t73 = (v4664 * v4649)
   t74 = (v4675 >> 0x3c)
   t75 = (v4684 >> 0x20)
   t76 = (v4686 >> (zext<64>(extract<7:0>(v4677)) & 0x3f))
   t77 = (v4693 ^ v4671)
   t78 = (v4700 * v4649)
   t79 = (v4707 ^ v4536)
   t80 = (v4718 ^ v4711)
   t81 = (v3988 * v4425)
   t82 = (v4768 - v4740)
   t83 = (v4782 | v4556)
   t84 = (v4784 | v4727)
   t85 = concat(0x0, ((v4803 == 1) ? 0x1 : 0x0))
   t86 = (v4811 ^ v4809)
   t87 = (v4813 * v4809)
   t88 = (v4824 >> 0x3c)
   t89 = (v4833 >> 0x20)
   t90 = (v4835 >> (zext<64>(extract<7:0>(v4826)) & 0x3f))
   t91 = (v4842 ^ v4820)
   t92 = (v4871 * v4809)
   t93 = (v4878 ^ v4536)
   t94 = (v4882 - v4889)
   t95 = (v4905 + v4897)
   t96 = (v5127 - v4919)
   t97 = (v5351 - v4919)
   t98 = (v5371 ^ v5369)
   t99 = (v5373 * v5369)
  t100 = (v5384 >> 0x3c)
  t101 = (v5393 >> 0x20)
  t102 = (v5395 >> (zext<64>(extract<7:0>(v5386)) & 0x3f))
  t103 = (v5409 + v5361)
  t104 = (v5402 ^ v5380)
  t105 = (v5419 * v5369)
  t106 = (v5432 ^ v5430)
  t107 = (v5434 * v5430)
  t108 = (v5445 >> 0x3c)
  t109 = (v5454 >> 0x20)
  t110 = (v5456 >> (zext<64>(extract<7:0>(v5447)) & 0x3f))
  t111 = (v5463 ^ v5441)
  t112 = (v5470 * v5430)
  t113 = (v5477 ^ v5426)
  t114 = (v5488 ^ v5481)
  t115 = (v5499 ^ v5497)
  t116 = (v5501 * v5497)
  t117 = (v5512 >> 0x3c)
  t118 = (v5521 >> 0x20)
  t119 = (v5523 >> (zext<64>(extract<7:0>(v5514)) & 0x3f))
  t120 = (v5530 ^ v5508)
  t121 = (v5537 * v5497)
  t122 = (v5544 ^ v5426)
  t123 = (v5555 ^ v5548)
  t124 = (v5589 - v5581)
  t125 = (v5557 | v5490)
  t126 = concat(0xb54dd2, ((v5621 == 1) ? 0x1 : 0x0))
  t127 = (v5627 ^ v5625)
  t128 = (v5629 * v5625)
  t129 = (v5640 >> 0x3c)
  t130 = (v5649 >> 0x20)
  t131 = (v5651 >> (zext<64>(extract<7:0>(v5642)) & 0x3f))
  t132 = (v5658 ^ v5636)
  t133 = (v5672 * v5625)
  t134 = (v5679 ^ v5426)
  t135 = concat(0x0, ((v5705 == 1) ? 0x1 : 0x0))
  t136 = (v5711 ^ v5709)
  t137 = (v5713 * v5709)
  t138 = (v5724 >> 0x3c)
  t139 = (v5733 >> 0x20)
  t140 = (v5735 >> (zext<64>(extract<7:0>(v5726)) & 0x3f))
  t141 = (v5742 ^ v5720)
  t142 = (v5758 * v5709)
  t143 = (v5765 ^ v5426)
  t144 = (v5769 - v4919)
  t145 = (v5808 + v5800)
  t146 = (v5581 + v4249)
  t147 = (v5834 + v5826)
  t148 = zext<?>(v5916)
  t149 = -(v5917)
  t150 = -(v5947)
  t151 = (v5993 * v5995)
  t152 = (v5997 - v5947)
  t153 = (v5995 - v5947)
  t154 = (v6116 >> 0x4)
  t155 = (v4353 - v6118)
  t156 = (v6186 - v6118)
  t157 = (v6235 | v4629)
  t158 = (v6237 | v4549)
  t159 = concat(extract<63:8>(v6269), ((v6274 == 0) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v6269), (((v6274 == 0) ? 0x1 : 0x0) | 0x1))
  t161 = concat(extract<63:8>(v6269), ((((v6274 == 0) ? 0x1 : 0x0) | 0x1) & 0x3d))
  t162 = zext<?>(v6293)
  t163 = (v6314 * v6296)
  t164 = (v6339 - v6118)
  t165 = zext<?>(v6390)
  t166 = zext<?>(v6398)
  t167 = zext<?>(v6411)
  t168 = zext<?>(v6416)
  t169 = zext<?>(v6424)
  t170 = (v6450 >> 0x18)
  t171 = zext<?>(v6459)
  t172 = zext<?>(v6462)
  t173 = zext<?>(v6470)
  t174 = zext<?>(v6473)
  t175 = concat(0x0, (((~(v6507) & ~(v6511)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v6525)
  t177 = zext<?>(v6541)
  t178 = zext<?>(v6550)
  t179 = (v6542 << 0x18)
  t180 = (v6388 >> 0x30)
  t181 = zext<?>(v6588)
  t182 = concat(0x0, (((~(v6677) & ~(v6681)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6685)
  t184 = zext<?>(v6694)
  t185 = concat(0x0, ((v6715 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6719)
  t187 = zext<?>(v6727)
  t188 = zext<?>(v6735)
  t189 = zext<?>(v6744)
  t190 = zext<?>(v6749)
  t191 = zext<?>(v6766)
  t192 = (v6565 & v6775)
  t193 = (v6767 << 0x30)
  t194 = (v6777 | v6784)
  t195 = (v6798 - v6791)
  t196 = (v6800 * v6808)
  t197 = (v6810 + v6791)
  t198 = (v6928 * v6808)
  t199 = zext<?>(v6963)
  t200 = zext<?>(v6966)
  t201 = zext<?>(v6976)
  t202 = zext<?>(v6979)
  t203 = zext<?>(v6987)
  t204 = zext<?>(v6996)
  t205 = zext<?>(v7005)
  t206 = zext<?>(v7013)
  t207 = zext<?>(v7022)
  t208 = zext<?>(v7025)
  t209 = zext<?>(v7034)
  t210 = (v7042 >> 0x19)
  t211 = zext<?>(v7051)
  t212 = zext<?>(v7054)
  t213 = (v7062 >> 0x18)
  t214 = zext<?>(v7071)
  t215 = zext<?>(v7074)
  t216 = concat(0x0, (((~(v7091) & ~(v7095)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v7107)
  t218 = zext<?>(v7110)
  t219 = zext<?>(v7121)
  t220 = zext<?>(v7130)
  t221 = (v7131 << 0x19)
  t222 = (v7035 | v7141)
  t223 = zext<?>(v7155)
  t224 = (v7163 >> 0x32)
  t225 = (v7172 >> 0x31)
  t226 = zext<?>(v7192)
  t227 = zext<?>(v7195)
  t228 = zext<?>(v7203)
  t229 = concat(0x0, (((~(v7220) & ~(v7224)) == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v7228)
  t231 = zext<?>(v7236)
  t232 = concat(0x0, ((v7257 == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v7261)
  t234 = zext<?>(v7269)
  t235 = zext<?>(v7277)
  t236 = zext<?>(v7293)
  t237 = concat(extract<63:16>(v7294), (extract<15:0>(v7165) + zext<?>(v7287)))
  t238 = zext<?>(v7304)
  t239 = zext<?>(v7313)
  t240 = (v7314 << 0x32)
  t241 = (v7148 & v7329)
  t242 = (v7331 | v7322)
  t243 = -(v7338)
  t244 = zext<?>(v7369)
  t245 = zext<?>(v7372)
  t246 = zext<?>(v7380)
  t247 = zext<?>(v7389)
  t248 = zext<?>(v7398)
  t249 = zext<?>(v7407)
  t250 = zext<?>(v7416)
  t251 = zext<?>(v7419)
  t252 = zext<?>(v7427)
  t253 = zext<?>(v7435)
  t254 = concat(0x0, ((v7452 == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, (((~(v7469) & ~(v7473)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v7477)
  t257 = zext<?>(v7488)
  t258 = zext<?>(v7493)
  t259 = zext<?>(v7501)
  t260 = zext<?>(v7510)
  t261 = zext<?>(v7519)
  t262 = (v7511 << 0x19)
  t263 = (v7428 | v7527)
  t264 = zext<?>(v7543)
  t265 = concat(0x0, ((v7563 == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v7567)
  t267 = concat(0x0, ((v7584 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v7592)
  t269 = zext<?>(v7600)
  t270 = zext<?>(v7608)
  t271 = concat(0x0, ((v7629 == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v7633)
  t273 = concat(0x0, (((~(v7650) & ~(v7654)) == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v7762)
  t275 = zext<?>(v7770)
  t276 = zext<?>(v7778)
  t277 = zext<?>(v7787)
  t278 = (v7534 & v7329)
  t279 = zext<?>(v7803)
  t280 = (v7804 << 0x32)
  t281 = (v7796 - v7359)
  t282 = (v7819 + v7812)
  t283 = (v7839 * v7841)
  t284 = (v7843 - v7359)
  t285 = (v7841 - v7359)
  t286 = (v7983 * v7985)
  t287 = (v7991 * v7985)
  t288 = (v7997 + v7993)
  t289 = (v8019 + v8011)
  t290 = (v8041 + v8033)
  t291 = (v8063 + v8055)
  t292 = (v8085 + v8077)
  t293 = (v8107 + v8099)
  t294 = (v7987 + v3373)
  t295 = (v8177 + v8169)
  t296 = (v8179 + v7658)
  t297 = (v8337 * v8335)
  t298 = (v8343 >> 0x20)
  t299 = (v8352 >> 0x3c)
  t300 = (v8345 >> (zext<64>(extract<7:0>(v8354)) & 0x3f))
  t301 = (v8361 ^ v8339)
  t302 = (v8368 * v8335)
  t303 = (v8375 ^ v8279)
  t304 = (v8229 << 0x4)
  t305 = (v8386 | v8333)
  t306 = concat(extract<63:8>(v8273), 0x0)
  t307 = (v8404 * v8379)
  t308 = (v8410 ^ v8279)
  t309 = (v8412 ^ v8406)
  t310 = (v8426 * v8379)
  t311 = (v8432 - v8428)
  t312 = extract<63:56>(v2048)
  t313 = extract<55:48>(v2048)
  t314 = extract<47:40>(v2048)
  t315 = extract<39:32>(v2048)
  t316 = extract<31:24>(v2048)
  t317 = extract<23:16>(v2048)
  t318 = extract<15:8>(v2048)
  t319 = extract<63:56>(v2050)
  t320 = extract<55:48>(v2050)
  t321 = extract<47:40>(v2050)
  t322 = extract<39:32>(v2050)
  t323 = extract<31:24>(v2050)
  t324 = extract<23:16>(v2050)
  t325 = extract<15:8>(v2050)
  t326 = extract<63:56>(v2054)
  t327 = extract<55:48>(v2054)
  t328 = extract<47:40>(v2054)
  t329 = extract<39:32>(v2054)
  t330 = extract<31:24>(v2054)
  t331 = extract<23:16>(v2054)
  t332 = extract<15:8>(v2054)
  t333 = extract<63:56>(v2058)
  t334 = extract<55:48>(v2058)
  t335 = extract<47:40>(v2058)
  t336 = extract<39:32>(v2058)
  t337 = extract<31:24>(v2058)
  t338 = extract<23:16>(v2058)
  t339 = extract<15:8>(v2058)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2053)
  t355 = extract<55:48>(v2053)
  t356 = extract<47:40>(v2053)
  t357 = extract<39:32>(v2053)
  t358 = extract<31:24>(v2053)
  t359 = extract<23:16>(v2053)
  t360 = extract<15:8>(v2053)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2057)
  t369 = extract<55:48>(v2057)
  t370 = extract<47:40>(v2057)
  t371 = extract<39:32>(v2057)
  t372 = extract<31:24>(v2057)
  t373 = extract<23:16>(v2057)
  t374 = extract<15:8>(v2057)
  t375 = extract<63:56>(v2403)
  t376 = extract<55:48>(v2403)
  t377 = extract<47:40>(v2403)
  t378 = extract<39:32>(v2403)
  t379 = extract<31:24>(v2403)
  t380 = extract<23:16>(v2403)
  t381 = extract<15:8>(v2403)
  t382 = extract<63:56>(v2059)
  t383 = extract<55:48>(v2059)
  t384 = extract<47:40>(v2059)
  t385 = extract<39:32>(v2059)
  t386 = extract<31:24>(v2059)
  t387 = extract<23:16>(v2059)
  t388 = extract<15:8>(v2059)
  t389 = extract<63:56>(v2049)
  t390 = extract<55:48>(v2049)
  t391 = extract<47:40>(v2049)
  t392 = extract<39:32>(v2049)
  t393 = extract<31:24>(v2049)
  t394 = extract<23:16>(v2049)
  t395 = extract<15:8>(v2049)
  t396 = (v4230 - v4237)
  t397 = extract<63:56>(v4262)
  t398 = extract<55:48>(v4262)
  t399 = extract<47:40>(v4262)
  t400 = extract<39:32>(v4262)
  t401 = extract<31:24>(v4262)
  t402 = extract<23:16>(v4262)
  t403 = extract<15:8>(v4262)
  t404 = extract<63:56>(v4275)
  t405 = extract<55:48>(v4275)
  t406 = extract<47:40>(v4275)
  t407 = extract<39:32>(v4275)
  t408 = extract<31:24>(v4275)
  t409 = extract<23:16>(v4275)
  t410 = extract<15:8>(v4275)
  t411 = extract<63:56>(v4301)
  t412 = extract<55:48>(v4301)
  t413 = extract<47:40>(v4301)
  t414 = extract<39:32>(v4301)
  t415 = extract<31:24>(v4301)
  t416 = extract<23:16>(v4301)
  t417 = extract<15:8>(v4301)
  t418 = extract<63:56>(v4314)
  t419 = extract<55:48>(v4314)
  t420 = extract<47:40>(v4314)
  t421 = extract<39:32>(v4314)
  t422 = extract<31:24>(v4314)
  t423 = extract<23:16>(v4314)
  t424 = extract<15:8>(v4314)
  t425 = extract<63:56>(v4327)
  t426 = extract<55:48>(v4327)
  t427 = extract<47:40>(v4327)
  t428 = extract<39:32>(v4327)
  t429 = extract<31:24>(v4327)
  t430 = extract<23:16>(v4327)
  t431 = extract<15:8>(v4327)
  t432 = extract<63:56>(v4340)
  t433 = extract<55:48>(v4340)
  t434 = extract<47:40>(v4340)
  t435 = extract<39:32>(v4340)
  t436 = extract<31:24>(v4340)
  t437 = extract<23:16>(v4340)
  t438 = extract<15:8>(v4340)
  t439 = extract<63:56>(v4355)
  t440 = extract<55:48>(v4355)
  t441 = extract<47:40>(v4355)
  t442 = extract<39:32>(v4355)
  t443 = extract<31:24>(v4355)
  t444 = extract<23:16>(v4355)
  t445 = extract<15:8>(v4355)
  t446 = (extract<31:0>(v4415) & extract<31:0>(v4177))
  t447 = extract<63:56>(v4418)
  t448 = extract<55:48>(v4418)
  t449 = extract<47:40>(v4418)
  t450 = extract<39:32>(v4418)
  t451 = extract<31:24>(v4417)
  t452 = extract<23:16>(v4417)
  t453 = extract<15:8>(v4417)
  t454 = extract<63:56>(v4549)
  t455 = extract<55:48>(v4549)
  t456 = extract<47:40>(v4549)
  t457 = extract<39:32>(v4549)
  t458 = extract<31:24>(v4549)
  t459 = extract<23:16>(v4549)
  t460 = extract<15:8>(v4549)
  t461 = extract<63:56>(v4629)
  t462 = extract<55:48>(v4629)
  t463 = extract<47:40>(v4629)
  t464 = extract<39:32>(v4629)
  t465 = extract<31:24>(v4629)
  t466 = extract<23:16>(v4629)
  t467 = extract<15:8>(v4629)
  t468 = extract<63:56>(v3860)
  t469 = extract<55:48>(v3860)
  t470 = extract<47:40>(v3860)
  t471 = extract<39:32>(v3860)
  t472 = extract<31:24>(v3860)
  t473 = extract<23:16>(v3860)
  t474 = extract<15:8>(v3860)
  t475 = extract<63:56>(v4720)
  t476 = extract<55:48>(v4720)
  t477 = extract<47:40>(v4720)
  t478 = extract<39:32>(v4720)
  t479 = extract<31:24>(v4720)
  t480 = extract<23:16>(v4720)
  t481 = extract<15:8>(v4720)
  t482 = (v5683 - v5690)
  t483 = extract<63:56>(v5848)
  t484 = extract<55:48>(v5848)
  t485 = extract<47:40>(v5848)
  t486 = extract<39:32>(v5848)
  t487 = extract<31:24>(v5848)
  t488 = extract<23:16>(v5848)
  t489 = extract<15:8>(v5848)
  t490 = (0xf & extract<31:0>(v5914))
  t491 = extract<63:56>(v6078)
  t492 = extract<55:48>(v6078)
  t493 = extract<47:40>(v6078)
  t494 = extract<39:32>(v6078)
  t495 = extract<31:24>(v5916)
  t496 = extract<23:16>(v5916)
  t497 = extract<15:8>(v5916)
  t498 = extract<63:56>(v6216)
  t499 = extract<55:48>(v6216)
  t500 = extract<47:40>(v6216)
  t501 = extract<39:32>(v6216)
  t502 = extract<31:24>(v6216)
  t503 = extract<23:16>(v6216)
  t504 = extract<15:8>(v6216)
  t505 = ((((v6274 == 0) ? 0x1 : 0x0) | 0x1) & 0x3d)
  t506 = zext<?>(v6292)
  t507 = extract<63:56>(v6296)
  t508 = extract<55:48>(v6296)
  t509 = extract<47:40>(v6296)
  t510 = extract<39:32>(v6296)
  t511 = extract<31:24>(v6293)
  t512 = extract<23:16>(v6293)
  t513 = extract<15:8>(v6293)
  t514 = extract<63:56>(v6320)
  t515 = extract<55:48>(v6320)
  t516 = extract<47:40>(v6320)
  t517 = extract<39:32>(v6320)
  t518 = extract<31:24>(v6320)
  t519 = extract<23:16>(v6320)
  t520 = extract<15:8>(v6320)
  t521 = extract<63:56>(v6367)
  t522 = extract<55:48>(v6367)
  t523 = extract<47:40>(v6367)
  t524 = extract<39:32>(v6367)
  t525 = extract<31:24>(v6367)
  t526 = extract<23:16>(v6367)
  t527 = extract<15:8>(v6367)
  t528 = extract<31:0>(v6388)
  t529 = (v6411 & 0xffffff)
  t530 = (v6398 & 0xffffff)
  t531 = extract<31:0>(v6452)
  t532 = (v6459 & 0xffffff)
  t533 = -(v6424)
  t534 = (v6470 & 0xffffff)
  t535 = -(extract<31:0>(v6513))
  t536 = (0xffffff & v6541)
  t537 = extract<31:0>(v6579)
  t538 = (v6550 - v6525)
  t539 = (v6473 + extract<31:0>(v6513))
  t540 = -(v6685)
  t541 = (v6694 & 0xffffff)
  t542 = (extract<31:0>(v6717) & extract<31:0>(v6513))
  t543 = (v6719 | extract<31:0>(v6683))
  t544 = (v6727 + v6588)
  t545 = (v6735 * 0xb54d9fcb)
  t546 = (v6749 + v6744)
  t547 = extract<63:56>(v6814)
  t548 = extract<55:48>(v6814)
  t549 = extract<47:40>(v6814)
  t550 = extract<39:32>(v6814)
  t551 = extract<31:24>(v6814)
  t552 = extract<23:16>(v6814)
  t553 = extract<15:8>(v6814)
  t554 = extract<63:56>(v6940)
  t555 = extract<55:48>(v6940)
  t556 = extract<47:40>(v6940)
  t557 = extract<39:32>(v6940)
  t558 = extract<31:24>(v6940)
  t559 = extract<23:16>(v6940)
  t560 = extract<15:8>(v6940)
  t561 = extract<31:0>(v6961)
  t562 = (v6963 & 0x1ffffff)
  t563 = (v6976 & 0xf1e256)
  t564 = (v6979 + v6979)
  t565 = (0xf1e256 + extract<31:0>(v6961))
  t566 = (v6996 & 0x1ffffff)
  t567 = -(v6987)
  t568 = extract<31:0>((v6961 + v7014))
  t569 = (v7022 + 0xf1e256)
  t570 = (v7025 & 0x1ffffff)
  t571 = extract<31:0>(v7044)
  t572 = (v7051 & 0x1ffffff)
  t573 = extract<31:0>(v7064)
  t574 = (v7071 & 0x1de54cc)
  t575 = (v7034 - v7005)
  t576 = (v7005 - v6966)
  t577 = ((v7107 + 0xef2a66) + zext<?>(v7101))
  t578 = (v7110 - v7074)
  t579 = (v7121 - extract<31:0>(v7097))
  t580 = (v7130 & 0x1ffffff)
  t581 = extract<63:56>(v7174)
  t582 = extract<55:48>(v7174)
  t583 = extract<47:40>(v7174)
  t584 = extract<39:32>(v7174)
  t585 = extract<31:24>(v7174)
  t586 = extract<23:16>(v7174)
  t587 = extract<15:8>(v7174)
  t588 = extract<31:0>(v7174)
  t589 = (v7192 & 0x1af4)
  t590 = (v7110 & 0x1ffffff)
  t591 = (v7155 - v7203)
  t592 = (v7074 | extract<31:0>(v7097))
  t593 = -(v7228)
  t594 = (v7236 & 0x1ffffff)
  t595 = (extract<31:0>(v7259) & extract<31:0>(v7097))
  t596 = (v7261 | extract<31:0>(v7226))
  t597 = (v7269 | v7195)
  t598 = (v7203 - v7054)
  t599 = extract<31:0>(v7165)
  t600 = (extract<31:0>(v7296) - v7277)
  t601 = (v7304 + 0xd7a)
  t602 = (v7369 & 0x74fdc2)
  t603 = (v7372 + v7372)
  t604 = -(v7380)
  t605 = (v7389 + extract<31:0>(v6961))
  t606 = (v7398 + 0x74fdc2)
  t607 = extract<31:0>((v6961 + v7367))
  t608 = (v7416 & 0x1ffffff)
  t609 = (v7407 & 0x1ffffff)
  t610 = (extract<31:0>(v7064) & 0x153c522)
  t611 = (v7419 - 0x74fdc2)
  t612 = (v7427 - v7419)
  t613 = (extract<31:0>(v7044) + extract<31:0>(v7458))
  t614 = extract<31:0>((v7478 + v7486))
  t615 = (v7488 & 0x1ffffff)
  t616 = (v7488 - v7435)
  t617 = (v7501 - extract<31:0>(v7475))
  t618 = (0x1ffffff & v7510)
  t619 = (extract<31:0>(v7541) & 0x3150)
  t620 = (v7477 & 0x1ffffff)
  t621 = (extract<31:0>(v7565) & extract<31:0>(v7458))
  t622 = (v7493 - 0xa9e291)
  t623 = (extract<31:0>(v7590) | v7567)
  t624 = (v7435 | extract<31:0>(v7475))
  t625 = -(v7600)
  t626 = (v7608 & 0x1ffffff)
  t627 = (extract<31:0>(v7631) & extract<31:0>(v7475))
  t628 = (v7519 - v7493)
  t629 = extract<63:56>(v7658)
  t630 = extract<55:48>(v7658)
  t631 = extract<47:40>(v7658)
  t632 = extract<39:32>(v7658)
  t633 = extract<31:24>(v7658)
  t634 = extract<23:16>(v7658)
  t635 = extract<15:8>(v7658)
  t636 = extract<63:56>(v7671)
  t637 = extract<55:48>(v7671)
  t638 = extract<47:40>(v7671)
  t639 = extract<39:32>(v7671)
  t640 = extract<63:56>(v7684)
  t641 = extract<55:48>(v7684)
  t642 = extract<47:40>(v7684)
  t643 = extract<39:32>(v7684)
  t644 = extract<31:24>(v7684)
  t645 = extract<23:16>(v7684)
  t646 = extract<15:8>(v7684)
  t647 = extract<63:56>(v7697)
  t648 = extract<55:48>(v7697)
  t649 = extract<47:40>(v7697)
  t650 = extract<39:32>(v7697)
  t651 = extract<31:24>(v7697)
  t652 = extract<23:16>(v7697)
  t653 = extract<15:8>(v7697)
  t654 = extract<63:56>(v7710)
  t655 = extract<55:48>(v7710)
  t656 = extract<47:40>(v7710)
  t657 = extract<39:32>(v7710)
  t658 = extract<31:24>(v7710)
  t659 = extract<23:16>(v7710)
  t660 = extract<15:8>(v7710)
  t661 = extract<63:56>(v7723)
  t662 = extract<55:48>(v7723)
  t663 = extract<47:40>(v7723)
  t664 = extract<39:32>(v7723)
  t665 = extract<31:24>(v7723)
  t666 = extract<23:16>(v7723)
  t667 = extract<15:8>(v7723)
  t668 = extract<63:56>(v7747)
  t669 = extract<55:48>(v7747)
  t670 = extract<47:40>(v7747)
  t671 = extract<39:32>(v7747)
  t672 = extract<31:24>(v7747)
  t673 = extract<23:16>(v7747)
  t674 = extract<15:8>(v7747)
  t675 = (extract<31:0>(v7760) | v7633)
  t676 = (v7762 | v7543)
  t677 = (v7592 + extract<31:0>(v7165))
  t678 = (v7778 - v7770)
  t679 = (v7787 + 0x38a8)
  t680 = extract<63:56>(v7909)
  t681 = extract<55:48>(v7909)
  t682 = extract<47:40>(v7909)
  t683 = extract<39:32>(v7909)
  t684 = extract<31:24>(v7909)
  t685 = extract<23:16>(v7909)
  t686 = extract<15:8>(v7909)
  t687 = extract<63:56>(v8243)
  t688 = extract<55:48>(v8243)
  t689 = extract<47:40>(v8243)
  t690 = extract<39:32>(v8243)
  t691 = extract<31:24>(v8243)
  t692 = extract<23:16>(v8243)
  t693 = extract<15:8>(v8243)
  t694 = extract<63:56>(v8273)
  t695 = extract<55:48>(v8273)
  t696 = extract<47:40>(v8273)
  t697 = extract<39:32>(v8273)
  t698 = extract<31:24>(v8273)
  t699 = extract<23:16>(v8273)
  t700 = extract<15:8>(v8273)
  t701 = extract<7:0>(v8428)
  t702 = (0x2 * extract<7:0>(v8428))
  t703 = (0x3 * extract<7:0>(v8428))
  t704 = (0x4 * extract<7:0>(v8428))
  t705 = (0x5 * extract<7:0>(v8428))
  t706 = (0x6 * extract<7:0>(v8428))
  t707 = (0x7 * extract<7:0>(v8428))
  t708 = (0x8 * extract<7:0>(v8428))
  t709 = (0x9 * extract<7:0>(v8428))
  t710 = (0xa * extract<7:0>(v8428))
  t711 = (0xb * extract<7:0>(v8428))
  t712 = (0xc * extract<7:0>(v8428))
  t713 = (0xd * extract<7:0>(v8428))
  t714 = (0xe * extract<7:0>(v8428))
  t715 = (0xf * extract<7:0>(v8428))
  t716 = (0x10 * extract<7:0>(v8428))
  t717 = (0x11 * extract<7:0>(v8428))
  t718 = (0x12 * extract<7:0>(v8428))
  t719 = (0x13 * extract<7:0>(v8428))
  t720 = (0x14 * extract<7:0>(v8428))
  t721 = (0x15 * extract<7:0>(v8428))
  t722 = (0x16 * extract<7:0>(v8428))
  t723 = (0x17 * extract<7:0>(v8428))
  t724 = (0x18 * extract<7:0>(v8428))
  t725 = (0x19 * extract<7:0>(v8428))
  t726 = (0x1a * extract<7:0>(v8428))
  t727 = (0x1b * extract<7:0>(v8428))
  t728 = (0x1c * extract<7:0>(v8428))
  t729 = (0x1d * extract<7:0>(v8428))
  t730 = (0x1e * extract<7:0>(v8428))
  t731 = (0x1f * extract<7:0>(v8428))
  t732 = (0x20 * extract<7:0>(v8428))
  t733 = (0x21 * extract<7:0>(v8428))
  t734 = (0x22 * extract<7:0>(v8428))
  t735 = (0x23 * extract<7:0>(v8428))
  t736 = (0x24 * extract<7:0>(v8428))
  t737 = (0x25 * extract<7:0>(v8428))
  t738 = (0x26 * extract<7:0>(v8428))
  t739 = (0x27 * extract<7:0>(v8428))
  t740 = (0x28 * extract<7:0>(v8428))
  t741 = (0x29 * extract<7:0>(v8428))
  t742 = (0x2a * extract<7:0>(v8428))
  t743 = (0x2b * extract<7:0>(v8428))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f3c1c9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141404bdc: mov rbp, rsp
    rbp = v2770;

    // 0x141404be6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141404c22: add rax, rdx
    rax = v2823;

    // 0x141404c4c: mov rsi, rax
    rsi = v2833;

    // 0x141404c53: mov rcx, rax
    rcx = v2833;

    // 0x141404c95: mov r8, rax
    r8 = v2833;

    // 0x141404c9c: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141404d35: mov r9, r12
    r9 = v2673;

    // 0x141404d3f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141404d82: mov rcx, r11
    rcx = v3292;

    // 0x141404d88: mov rsi, rcx
    rsi = v3305;

    // 0x141404da4: imul rdi, rsi
    rdi = v3325;

    // 0x141404dbb: mov rbx, qword ptr [r9 + 0xc0]
    rbx = v2390;

    // 0x141404dc5: mov r9, r11
    r9 = v3292;

    // 0x141404dd8: mov r9, rbx
    r9 = v3373;

    // 0x141404de5: mov r10, rax
    r10 = v3255;

    // 0x141404dee: imul r11, rsi
    r11 = v3434;

    // 0x141404df2: imul rdi, rsi
    rdi = v3395;

    // 0x141404e2a: sub r10, rsi
    r10 = v3494;

    // 0x141404e3e: add r9, rsi
    r9 = v3502;

    // 0x141404e55: mov r14, r8
    r14 = v3553;

    // 0x141404e8e: add r10, rsi
    r10 = v3570;

    // 0x141404eb9: sub rcx, r8
    rcx = v3669;

    // 0x141404ecc: add r10, r8
    r10 = v3695;

    // 0x141404ed3: add r10, rsi
    r10 = v3703;

    // 0x141404f1f: sub r8, rsi
    r8 = v3794;

    // 0x141404f32: add rcx, rsi
    rcx = v3820;

    // 0x141404f42: mov r14, rsi
    r14 = v3838;

    // 0x141404f49: mov r15, qword ptr [rbp - 0x98]
    r15 = v2673;

    // 0x141404f50: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x141404f61: mov r10, rcx
    r10 = v3854;

    // 0x141404f64: mov rbx, rcx
    rbx = v3854;

    // 0x141404f67: xor r10, r8
    r10 = t1;

    // 0x141404f6a: imul r10, r8
    r10 = t2;

    // 0x141404f6e: mov rcx, r10
    rcx = v3869;

    // 0x141404f71: shr rcx, 0x3c
    rcx = t3;

    // 0x141404f75: mov rsi, r10
    rsi = v3869;

    // 0x141404f78: shr rsi, 0x20
    rsi = t4;

    // 0x141404f7c: shr rsi, cl
    rsi = t5;

    // 0x141404f7f: add r14, rax
    r14 = v3846;

    // 0x141404f89: xor rsi, r10
    rsi = t6;

    // 0x141404f8c: imul rsi, r8
    rsi = t7;

    // 0x141404f9a: mov r8, rbx
    r8 = v3860;

    // 0x141404f9d: xor r8, rax
    r8 = t8;

    // 0x141404fa0: imul r8, rax
    r8 = t9;

    // 0x141404fa4: mov rcx, r8
    rcx = v3939;

    // 0x141404fa7: shr rcx, 0x3c
    rcx = t10;

    // 0x141404fab: mov r10, r8
    r10 = v3939;

    // 0x141404fae: shr r10, 0x20
    r10 = t11;

    // 0x141404fb2: shr r10, cl
    r10 = t12;

    // 0x141404fb5: xor r10, r8
    r10 = t13;

    // 0x141404fb8: imul r10, rax
    r10 = t14;

    // 0x141404fbc: xor r10, rsi
    r10 = t15;

    // 0x141404fc9: add rax, r10
    rax = t16;

    // 0x141404fd6: mov r14, rbx
    r14 = v3860;

    // 0x141404fd9: xor r14, r10
    r14 = t17;

    // 0x141404fdc: imul r14, r10
    r14 = t18;

    // 0x141404fe0: mov rcx, r14
    rcx = v4007;

    // 0x141404fe3: shr rcx, 0x3c
    rcx = t19;

    // 0x141404fe7: mov r8, r14
    r8 = v4007;

    // 0x141404fea: shr r8, 0x20
    r8 = t20;

    // 0x141404fee: shr r8, cl
    r8 = t21;

    // 0x141404ff1: xor r8, r14
    r8 = t22;

    // 0x141404ff4: imul r8, r10
    r8 = t23;

    // 0x141404ff8: xor r8, rsi
    r8 = t24;

    // 0x141405005: mov r14, rbx
    r14 = v3860;

    // 0x141405008: xor r14, r10
    r14 = t25;

    // 0x14140500b: imul r14, r10
    r14 = t26;

    // 0x14140500f: mov rcx, r14
    rcx = v4065;

    // 0x141405012: shr rcx, 0x3c
    rcx = t27;

    // 0x141405016: mov r12, r14
    r12 = v4065;

    // 0x141405019: shr r12, 0x20
    r12 = t28;

    // 0x14140501d: shr r12, cl
    r12 = t29;

    // 0x14140502a: xor rcx, r8
    rcx = t30;

    // 0x14140502d: xor r12, r14
    r12 = t31;

    // 0x141405030: imul r12, r10
    r12 = t32;

    // 0x141405034: xor r12, rsi
    r12 = t33;

    // 0x141405041: xor r8, r12
    r8 = t34;

    // 0x141405044: lea r10, [r9 + rbp]
    r10 = v2782;

    // 0x14140505e: or r8, rcx
    r8 = t35;

    // 0x141405061: sete r12b
    r12 = t36;

    // 0x14140506f: mov r10, rbx
    r10 = v3860;

    // 0x141405072: xor r10, r8
    r10 = t37;

    // 0x141405075: imul r10, r8
    r10 = t38;

    // 0x141405079: mov rcx, r10
    rcx = v4190;

    // 0x14140507c: shr rcx, 0x3c
    rcx = t39;

    // 0x141405080: mov r14, r10
    r14 = v4190;

    // 0x141405083: shr r14, 0x20
    r14 = t40;

    // 0x141405087: shr r14, cl
    r14 = t41;

    // 0x14140508a: xor r14, r10
    r14 = t42;

    // 0x14140508d: imul r14, r8
    r14 = t43;

    // 0x141405091: xor r14, rsi
    r14 = t44;

    // 0x1414050a1: mov rcx, r15
    rcx = v3852;

    // 0x1414050a4: mov rsi, qword ptr [r15]
    rsi = v2710;

    // 0x1414050ae: mov rsi, qword ptr [r15 + 8]
    rsi = v2048;

    // 0x1414050b6: mov rsi, qword ptr [r15 + 0x30]
    rsi = v2050;

    // 0x1414050c6: mov rsi, qword ptr [r15 + 0x50]
    rsi = v2054;

    // 0x1414050d1: mov rsi, qword ptr [r15 + 0xe8]
    rsi = v2051;

    // 0x1414050dc: mov rsi, qword ptr [r15 + 0xf8]
    rsi = v2053;

    // 0x1414050ea: mov rsi, qword ptr [r15 + 0x100]
    rsi = v2055;

    // 0x1414050f5: mov r15, qword ptr [r15 + 0x158]
    r15 = v2059;

    // 0x1414050fc: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x14140510a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3205;

    // 0x141405148: sete cl
    rcx = t45;

    // 0x14140514b: and ecx, r12d
    rcx = t46;

    // 0x14140514e: mov r10, rcx
    r10 = v4418;

    // 0x141405162: mov r8, rbx
    r8 = v3860;

    // 0x141405165: xor r8, rsi
    r8 = t47;

    // 0x141405168: imul r8, rsi
    r8 = t48;

    // 0x14140516c: mov rcx, r8
    rcx = v4449;

    // 0x14140516f: shr rcx, 0x3c
    rcx = t49;

    // 0x141405173: mov rdx, r8
    rdx = v4449;

    // 0x141405176: shr rdx, 0x20
    rdx = t50;

    // 0x14140517a: shr rdx, cl
    rdx = t51;

    // 0x141405187: mov r12, rbx
    r12 = v3860;

    // 0x14140518a: xor r12, r11
    r12 = t52;

    // 0x14140518d: imul r12, r11
    r12 = t53;

    // 0x141405191: mov rcx, r12
    rcx = v4489;

    // 0x141405194: shr rcx, 0x3c
    rcx = t54;

    // 0x141405198: mov rdi, r12
    rdi = v4489;

    // 0x14140519b: shr rdi, 0x20
    rdi = t55;

    // 0x14140519f: shr rdi, cl
    rdi = t56;

    // 0x1414051a2: xor rdx, r8
    rdx = t57;

    // 0x1414051a5: imul rdx, rsi
    rdx = t58;

    // 0x1414051a9: xor rdi, r12
    rdi = t59;

    // 0x1414051ac: imul rdi, r11
    rdi = t60;

    // 0x1414051b0: xor rdx, rdi
    rdx = t61;

    // 0x1414051bd: xor rcx, rdx
    rcx = t62;

    // 0x1414051c0: mov r14, rcx
    r14 = v4549;

    // 0x1414051d1: mov rsi, rbx
    rsi = v3860;

    // 0x1414051d4: xor rsi, rdx
    rsi = t63;

    // 0x1414051d7: imul rsi, rdx
    rsi = t64;

    // 0x1414051db: mov rcx, rsi
    rcx = v4580;

    // 0x1414051de: shr rcx, 0x3c
    rcx = t65;

    // 0x1414051e2: mov r8, rsi
    r8 = v4580;

    // 0x1414051e5: shr r8, 0x20
    r8 = t66;

    // 0x1414051e9: shr r8, cl
    r8 = t67;

    // 0x1414051ec: xor r8, rsi
    r8 = t68;

    // 0x1414051ef: imul r8, rdx
    r8 = t69;

    // 0x1414051f3: xor r8, rdi
    r8 = t70;

    // 0x141405200: xor rcx, r8
    rcx = t71;

    // 0x141405203: mov r12, rcx
    r12 = v4629;

    // 0x141405217: mov rsi, rbx
    rsi = v3860;

    // 0x141405221: xor rsi, rdx
    rsi = t72;

    // 0x141405224: imul rsi, rdx
    rsi = t73;

    // 0x141405228: mov rcx, rsi
    rcx = v4671;

    // 0x14140522b: shr rcx, 0x3c
    rcx = t74;

    // 0x14140522f: mov r8, rsi
    r8 = v4671;

    // 0x141405232: shr r8, 0x20
    r8 = t75;

    // 0x141405236: shr r8, cl
    r8 = t76;

    // 0x141405239: xor r8, rsi
    r8 = t77;

    // 0x14140523c: imul r8, rdx
    r8 = t78;

    // 0x141405240: xor r8, rdi
    r8 = t79;

    // 0x14140524d: xor rcx, r8
    rcx = t80;

    // 0x141405250: mov r8, rcx
    r8 = v4720;

    // 0x14140525a: imul rax, r10
    rax = t81;

    // 0x14140525e: mov r11, qword ptr [rbp - 0x70]
    r11 = v3024;

    // 0x141405265: mov r13, qword ptr [rbp - 0x20]
    r13 = v3274;

    // 0x14140527d: sub rdx, rax
    rdx = t82;

    // 0x141405284: mov rcx, r12
    rcx = v4636;

    // 0x141405287: or rcx, r14
    rcx = t83;

    // 0x14140528c: or rcx, r8
    rcx = t84;

    // 0x14140528f: sete sil
    rsi = t85;

    // 0x141405293: mov r10, rsi
    r10 = v4805;

    // 0x1414052a0: mov r8, rbx
    r8 = v3860;

    // 0x1414052a3: xor r8, rsi
    r8 = t86;

    // 0x1414052a6: imul r8, rsi
    r8 = t87;

    // 0x1414052aa: mov rcx, r8
    rcx = v4820;

    // 0x1414052ad: shr rcx, 0x3c
    rcx = t88;

    // 0x1414052b1: mov r12, r8
    r12 = v4820;

    // 0x1414052b4: shr r12, 0x20
    r12 = t89;

    // 0x1414052b8: shr r12, cl
    r12 = t90;

    // 0x1414052bb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4132;

    // 0x1414052ca: xor r12, r8
    r12 = t91;

    // 0x1414052cd: imul r12, rsi
    r12 = t92;

    // 0x1414052d1: xor r12, rdi
    r12 = t93;

    // 0x1414052d4: add rdx, rax
    rdx = v4740;

    // 0x1414052d7: sub r12, rdx
    r12 = t94;

    // 0x1414052e4: add rdi, r12
    rdi = t95;

    // 0x1414052eb: add rdi, rdx
    rdi = v4889;

    // 0x1414052f8: mov r10, rcx
    r10 = v4851;

    // 0x1414052fb: mov rsi, rcx
    rsi = v4851;

    // 0x1414052fe: xor rsi, rdx
    rsi = v4927;

    // 0x141405305: mov rcx, rsi
    rcx = v4940;

    // 0x14140530c: mov rax, rsi
    rax = v4940;

    // 0x141405323: mov r9, r10
    r9 = v4929;

    // 0x141405326: xor r9, r8
    r9 = v4976;

    // 0x14140532d: mov rcx, r9
    rcx = v4987;

    // 0x141405334: mov rsi, r9
    rsi = v4987;

    // 0x141405356: mov r8, r10
    r8 = v4929;

    // 0x141405359: xor r8, rdx
    r8 = v5038;

    // 0x141405360: mov rcx, r8
    rcx = v5049;

    // 0x141405367: mov r9, r8
    r9 = v5049;

    // 0x141405398: mov r12, r11
    r12 = v4744;

    // 0x14140539b: mov r8, qword ptr [rbp - 0x10]
    r8 = v3240;

    // 0x1414053ac: sub r11, rdi
    r11 = t96;

    // 0x1414053d0: mov r9, r10
    r9 = v4929;

    // 0x1414053d3: mov r8, r10
    r8 = v4929;

    // 0x1414053da: xor r9, rsi
    r9 = v5170;

    // 0x1414053e1: mov rcx, r9
    rcx = v5194;

    // 0x1414053e8: mov rbx, r9
    rbx = v5194;

    // 0x14140540f: mov r10, rsi
    r10 = v5258;

    // 0x14140541c: mov r9, r8
    r9 = v5174;

    // 0x14140541f: xor r9, rsi
    r9 = v5262;

    // 0x141405426: mov rcx, r9
    rcx = v5273;

    // 0x14140542d: mov rbx, r9
    rbx = v5273;

    // 0x141405452: mov rax, rbx
    rax = v5333;

    // 0x141405455: sub rax, rdi
    rax = t97;

    // 0x141405458: sub rax, r11
    rax = v5353;

    // 0x141405465: mov r9, r15
    r9 = v4353;

    // 0x141405468: xor r9, rdx
    r9 = t98;

    // 0x14140546b: imul r9, rdx
    r9 = t99;

    // 0x14140546f: mov rcx, r9
    rcx = v5380;

    // 0x141405472: shr rcx, 0x3c
    rcx = t100;

    // 0x141405476: mov r13, r9
    r13 = v5380;

    // 0x141405479: shr r13, 0x20
    r13 = t101;

    // 0x14140547d: shr r13, cl
    r13 = t102;

    // 0x14140548a: add rsi, rax
    rsi = t103;

    // 0x14140548d: xor r13, r9
    r13 = t104;

    // 0x141405490: imul r13, rdx
    r13 = t105;

    // 0x14140549e: mov rdx, r15
    rdx = v4353;

    // 0x1414054a1: xor rdx, rax
    rdx = t106;

    // 0x1414054a4: imul rdx, rax
    rdx = t107;

    // 0x1414054a8: mov rcx, rdx
    rcx = v5441;

    // 0x1414054ab: shr rcx, 0x3c
    rcx = t108;

    // 0x1414054af: mov rbx, rdx
    rbx = v5441;

    // 0x1414054b2: shr rbx, 0x20
    rbx = t109;

    // 0x1414054b6: shr rbx, cl
    rbx = t110;

    // 0x1414054b9: xor rbx, rdx
    rbx = t111;

    // 0x1414054bc: imul rbx, rax
    rbx = t112;

    // 0x1414054c0: xor rbx, r13
    rbx = t113;

    // 0x1414054cd: xor r9, rbx
    r9 = t114;

    // 0x1414054da: mov rdx, r15
    rdx = v4353;

    // 0x1414054dd: xor rdx, rax
    rdx = t115;

    // 0x1414054e0: imul rdx, rax
    rdx = t116;

    // 0x1414054e4: mov rcx, rdx
    rcx = v5508;

    // 0x1414054e7: shr rcx, 0x3c
    rcx = t117;

    // 0x1414054eb: mov rbx, rdx
    rbx = v5508;

    // 0x1414054ee: shr rbx, 0x20
    rbx = t118;

    // 0x1414054f2: shr rbx, cl
    rbx = t119;

    // 0x1414054f5: xor rbx, rdx
    rbx = t120;

    // 0x1414054f8: imul rbx, rax
    rbx = t121;

    // 0x1414054fc: xor rbx, r13
    rbx = t122;

    // 0x141405509: xor rcx, rbx
    rcx = t123;

    // 0x141405513: mov r8, qword ptr [rbp - 8]
    r8 = v3553;

    // 0x14140551e: add rax, rdi
    rax = v4919;

    // 0x14140552b: sub rdx, rax
    rdx = t124;

    // 0x14140553a: or rcx, r9
    rcx = t125;

    // 0x14140553d: sete bl
    rbx = t126;

    // 0x14140554a: mov r14, r15
    r14 = v4353;

    // 0x14140554d: xor r14, r9
    r14 = t127;

    // 0x141405550: imul r14, r9
    r14 = t128;

    // 0x141405554: mov rcx, r14
    rcx = v5636;

    // 0x141405557: shr rcx, 0x3c
    rcx = t129;

    // 0x14140555b: mov r10, r14
    r10 = v5636;

    // 0x14140555e: shr r10, 0x20
    r10 = t130;

    // 0x141405562: shr r10, cl
    r10 = t131;

    // 0x141405568: xor r10, r14
    r10 = t132;

    // 0x14140556b: imul r10, r9
    r10 = t133;

    // 0x14140556f: xor r10, r13
    r10 = t134;

    // 0x141405582: sete r8b
    r8 = t135;

    // 0x141405590: mov r10, r15
    r10 = v4353;

    // 0x141405593: xor r10, r9
    r10 = t136;

    // 0x141405596: imul r10, r9
    r10 = t137;

    // 0x14140559a: mov rcx, r10
    rcx = v5720;

    // 0x14140559d: shr rcx, 0x3c
    rcx = t138;

    // 0x1414055a1: mov r14, r10
    r14 = v5720;

    // 0x1414055a4: shr r14, 0x20
    r14 = t139;

    // 0x1414055a8: shr r14, cl
    r14 = t140;

    // 0x1414055b1: xor r14, r10
    r14 = t141;

    // 0x1414055b4: imul r14, r9
    r14 = t142;

    // 0x1414055b8: xor r14, r13
    r14 = t143;

    // 0x1414055bb: sub r14, rdi
    r14 = t144;

    // 0x1414055be: sub r14, r11
    r14 = v5776;

    // 0x1414055c1: sub r14, rsi
    r14 = v5784;

    // 0x1414055c4: sub r14, rdx
    r14 = v5792;

    // 0x1414055d1: add rcx, r14
    rcx = t145;

    // 0x1414055d4: add rax, qword ptr [rbp - 0xa0]
    rax = t146;

    // 0x1414055db: add rax, rdx
    rax = v5818;

    // 0x1414055e8: add rdx, rax
    rdx = t147;

    // 0x1414055ef: add rdx, rcx
    rdx = v5836;

    // 0x14140560b: mov r14, r12
    r14 = v5116;

    // 0x141405614: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4400;

    // 0x14140561b: mov rax, rbx
    rax = v5903;

    // 0x141405621: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4301;

    // 0x141405628: and edx, r10d
    rdx = t148;

    // 0x14140562b: sub rax, rdx
    rax = t149;

    // 0x14140562e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4853;

    // 0x141405632: or rcx, qword ptr [rbp - 0x90]
    rcx = v4750;

    // 0x14140563d: mov r11, rcx
    r11 = v5934;

    // 0x141405640: add rax, rdx
    rax = v5917;

    // 0x141405643: mov r12, qword ptr [rbp - 0x10]
    r12 = v5304;

    // 0x141405647: mov rdx, r12
    rdx = v5955;

    // 0x14140564a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5137;

    // 0x141405651: or rdx, rdi
    rdx = v5959;

    // 0x141405658: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4929;

    // 0x14140565c: sub rcx, rax
    rcx = t150;

    // 0x14140566d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4262;

    // 0x141405671: imul rdx, rsi
    rdx = t151;

    // 0x141405675: sub rdx, rax
    rdx = t152;

    // 0x141405678: sub rsi, rax
    rsi = t153;

    // 0x14140567b: add rax, rcx
    rax = v5947;

    // 0x14140567e: sub rdx, rcx
    rdx = v6001;

    // 0x141405681: sub rsi, rcx
    rsi = v6009;

    // 0x141405684: mov r9, qword ptr [rbp - 0x80]
    r9 = v5599;

    // 0x14140568c: add rax, rdx
    rax = v6017;

    // 0x14140568f: sub rsi, rdx
    rsi = v6033;

    // 0x14140569d: add rsi, rax
    rsi = v6047;

    // 0x1414056a7: mov r13, r14
    r13 = v5886;

    // 0x1414056b0: mov rax, r10
    rax = v5914;

    // 0x1414056b3: shr rax, cl
    rax = t154;

    // 0x1414056b6: sub r15, rax
    r15 = t155;

    // 0x1414056bd: mov r14, r11
    r14 = v5945;

    // 0x1414056c4: or r8, r9
    r8 = v6041;

    // 0x1414056ce: mov r11, r8
    r11 = v6150;

    // 0x1414056d1: or r11, rdi
    r11 = v5959;

    // 0x1414056d4: mov rcx, r11
    rcx = v6170;

    // 0x1414056d7: or rcx, r12
    rcx = v5955;

    // 0x1414056da: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4275;

    // 0x1414056de: sub rdx, rax
    rdx = t156;

    // 0x1414056e1: sub rdx, r15
    rdx = v6188;

    // 0x1414056e4: add r15, rax
    r15 = v6118;

    // 0x1414056eb: add rdx, r15
    rdx = v6204;

    // 0x1414056f2: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4720;

    // 0x1414056f9: or rsi, qword ptr [rbp - 0xb8]
    rsi = t157;

    // 0x141405705: mov r8, qword ptr [rbp - 0x50]
    r8 = v4288;

    // 0x141405709: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4385;

    // 0x141405710: sub r8, r9
    r8 = v6248;

    // 0x14140571a: or rsi, qword ptr [rbp - 0x30]
    rsi = t158;

    // 0x14140571e: setne sil
    rsi = t159;

    // 0x141405722: or sil, dil
    rsi = t160;

    // 0x141405725: and sil, dl
    rsi = t161;

    // 0x141405728: movzx edx, sil
    rdx = t162;

    // 0x14140572c: or rdx, rcx
    rdx = v6294;

    // 0x141405733: mov rcx, r8
    rcx = v6252;

    // 0x141405736: imul rcx, rdx
    rcx = t163;

    // 0x14140573a: add rcx, r9
    rcx = v6316;

    // 0x141405741: mov rcx, r10
    rcx = v5914;

    // 0x141405744: sub rcx, rax
    rcx = t164;

    // 0x141405747: or r11, r14
    r11 = v6137;

    // 0x14140574a: or r11, r12
    r11 = v5955;

    // 0x141405751: add r11, rax
    r11 = v6118;

    // 0x14140575a: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4327;

    // 0x141405761: or ecx, edi
    rcx = t165;

    // 0x141405763: lea eax, [rbx + rdi]
    rax = t166;

    // 0x141405766: mov r10d, eax
    r10 = t166;

    // 0x14140576b: mov ecx, edi
    rcx = t167;

    // 0x141405772: and ecx, edx
    rcx = t168;

    // 0x141405774: and r10d, edx
    r10 = t169;

    // 0x14140577f: mov r11, rbx
    r11 = v5903;

    // 0x141405786: mov rdx, rdi
    rdx = v6388;

    // 0x141405789: shr rdx, 0x18
    rdx = t170;

    // 0x14140578d: mov esi, edx
    rsi = t171;

    // 0x14140578f: and esi, r9d
    rsi = t172;

    // 0x141405792: lea r14d, [r11 + rdx]
    r14 = t173;

    // 0x141405796: or edx, r11d
    rdx = t174;

    // 0x1414057a9: seta r8b
    r8 = t175;

    // 0x1414057ad: add r14d, r13d
    r14 = t173;

    // 0x1414057b0: mov r10d, r14d
    r10 = t173;

    // 0x1414057b3: and r10d, r9d
    r10 = t176;

    // 0x1414057b9: sub r14d, r8d
    r14 = t177;

    // 0x1414057bc: and r9d, r14d
    r9 = t178;

    // 0x1414057bf: shl r14, 0x18
    r14 = t179;

    // 0x1414057c3: or rax, r14
    rax = v6558;

    // 0x1414057ca: shr rdi, 0x30
    rdi = t180;

    // 0x1414057d0: or ecx, edi
    rcx = t181;

    // 0x1414057e6: mov r15, qword ptr [rbp - 0x110]
    r15 = v3715;

    // 0x1414057ed: mov r12, qword ptr [rbp - 0x108]
    r12 = v3898;

    // 0x141405814: seta r11b
    r11 = t182;

    // 0x141405818: add edx, r8d
    rdx = t183;

    // 0x14140581b: neg edx
    rdx = t184;

    // 0x141405826: sete r10b
    r10 = t185;

    // 0x14140582a: and r10d, r8d
    r10 = t186;

    // 0x14140582d: or r10d, r11d
    r10 = t187;

    // 0x141405830: add r10d, ecx
    r10 = t188;

    // 0x141405833: imul r10d, dword ptr [rbp - 0x64]
    r10 = t189;

    // 0x141405838: add ebx, edi
    rbx = t190;

    // 0x14140583a: add ebx, esi
    rbx = t190;

    // 0x14140583c: add ebx, r10d
    rbx = t191;

    // 0x141405849: and rax, rcx
    rax = t192;

    // 0x14140584c: shl rbx, 0x30
    rbx = t193;

    // 0x141405850: or rax, rbx
    rax = t194;

    // 0x141405853: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4314;

    // 0x141405857: sub rcx, rax
    rcx = t195;

    // 0x14140585a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6296;

    // 0x14140585e: imul rcx, rsi
    rcx = t196;

    // 0x141405862: add rcx, rax
    rcx = t197;

    // 0x141405877: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2792;

    // 0x14140587e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3205;

    // 0x141405882: sub rdx, rcx
    rdx = v6844;

    // 0x14140588a: sub rax, rcx
    rax = v6835;

    // 0x14140588d: sub rax, rdx
    rax = v6858;

    // 0x1414058a2: add r9, rdx
    r9 = v6854;

    // 0x1414058a5: add rcx, r9
    rcx = v6888;

    // 0x1414058b3: add r9, rcx
    r9 = v6896;

    // 0x1414058b6: mov rax, qword ptr [rbp - 0x60]
    rax = v4340;

    // 0x1414058ba: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4370;

    // 0x1414058c1: sub rax, rcx
    rax = v6924;

    // 0x1414058c4: imul rax, rsi
    rax = t198;

    // 0x1414058c8: add rax, rcx
    rax = v6936;

    // 0x1414058d5: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3860;

    // 0x1414058dc: mov edi, r15d
    rdi = t199;

    // 0x1414058df: and edi, r11d
    rdi = t200;

    // 0x1414058e8: mov eax, r15d
    rax = t201;

    // 0x1414058eb: and eax, r10d
    rax = t202;

    // 0x1414058ee: add eax, eax
    rax = t203;

    // 0x1414058f0: add r10d, r15d
    r10 = t204;

    // 0x1414058f3: and r10d, r11d
    r10 = t205;

    // 0x1414058f6: neg eax
    rax = t206;

    // 0x1414058f8: lea ecx, [r15 + rax]
    rcx = t207;

    // 0x1414058fc: add ecx, 0xf1e256
    rcx = t208;

    // 0x141405902: and ecx, r11d
    rcx = t209;

    // 0x141405905: mov rbx, r15
    rbx = v6961;

    // 0x141405908: shr rbx, 0x19
    rbx = t210;

    // 0x14140590c: mov r12d, ebx
    r12 = t211;

    // 0x14140590f: and r12d, r11d
    r12 = t212;

    // 0x141405912: mov r8, r15
    r8 = v6961;

    // 0x141405915: shr r8, 0x18
    r8 = t213;

    // 0x141405919: mov eax, r8d
    rax = t214;

    // 0x14140591c: and eax, 0x1de54cc
    rax = t215;

    // 0x141405927: seta r13b
    r13 = t216;

    // 0x14140592e: mov r14d, ebx
    r14 = t217;

    // 0x141405931: adc r14d, 0xef2a66
    r14 = t218;

    // 0x141405938: mov edi, r14d
    rdi = t218;

    // 0x14140593b: sub edi, eax
    rdi = t219;

    // 0x14140593d: sub edi, r13d
    rdi = t220;

    // 0x141405940: mov esi, edi
    rsi = t220;

    // 0x141405942: shl rdi, 0x19
    rdi = t221;

    // 0x141405946: or rcx, rdi
    rcx = t222;

    // 0x141405949: and esi, r11d
    rsi = t223;

    // 0x14140594c: mov r10, r15
    r10 = v6961;

    // 0x14140594f: shr r10, 0x32
    r10 = t224;

    // 0x141405953: mov rdx, r15
    rdx = v6961;

    // 0x141405956: shr rdx, 0x31
    rdx = t225;

    // 0x14140595e: mov edi, edx
    rdi = t226;

    // 0x141405960: and edi, 0x1af4
    rdi = t227;

    // 0x141405966: and r14d, r11d
    r14 = t228;

    // 0x14140596e: seta dl
    rdx = t229;

    // 0x141405971: or eax, r13d
    rax = t230;

    // 0x141405974: neg eax
    rax = t231;

    // 0x14140597d: sete sil
    rsi = t232;

    // 0x141405981: and esi, r13d
    rsi = t233;

    // 0x141405984: or esi, edx
    rsi = t234;

    // 0x141405986: or esi, edi
    rsi = t235;

    // 0x14140598b: mov eax, r10d
    rax = t236;

    // 0x14140598e: adc ax, 0
    rax = t237;

    // 0x141405992: sub eax, esi
    rax = t238;

    // 0x141405994: add eax, 0xd7a
    rax = t239;

    // 0x141405999: shl rax, 0x32
    rax = t240;

    // 0x1414059a7: and rcx, r13
    rcx = t241;

    // 0x1414059aa: or rcx, rax
    rcx = t242;

    // 0x1414059ad: mov r12, qword ptr [rbp - 0x18]
    r12 = v4929;

    // 0x1414059b1: sub r12, rcx
    r12 = t243;

    // 0x1414059b9: add r12, rcx
    r12 = v7338;

    // 0x1414059c1: mov eax, r15d
    rax = t244;

    // 0x1414059c4: and eax, ecx
    rax = t245;

    // 0x1414059c6: add eax, eax
    rax = t246;

    // 0x1414059c8: neg eax
    rax = t247;

    // 0x1414059ca: add eax, r15d
    rax = t248;

    // 0x1414059cd: add eax, 0x74fdc2
    rax = t249;

    // 0x1414059d2: lea edx, [r15 + rcx]
    rdx = t250;

    // 0x1414059d6: and edx, r11d
    rdx = t251;

    // 0x1414059d9: and eax, r11d
    rax = t252;

    // 0x1414059dc: and r8d, 0x153c522
    r8 = t253;

    // 0x1414059e8: setb r14b
    r14 = t254;

    // 0x1414059f0: seta dil
    rdi = t255;

    // 0x1414059f4: add ebx, r14d
    rbx = t256;

    // 0x1414059fc: lea esi, [rbx + rdx]
    rsi = t257;

    // 0x1414059ff: mov ecx, esi
    rcx = t257;

    // 0x141405a01: and ecx, r11d
    rcx = t258;

    // 0x141405a04: sub esi, r8d
    rsi = t259;

    // 0x141405a07: sub esi, edi
    rsi = t260;

    // 0x141405a09: and r11d, esi
    r11 = t261;

    // 0x141405a0c: shl rsi, 0x19
    rsi = t262;

    // 0x141405a10: or rax, rsi
    rax = t263;

    // 0x141405a13: mov r15, qword ptr [rbp - 0x28]
    r15 = v7174;

    // 0x141405a17: and r15d, 0x3150
    r15 = t264;

    // 0x141405a26: sete sil
    rsi = t265;

    // 0x141405a2a: and esi, r14d
    rsi = t266;

    // 0x141405a31: setb bl
    rbx = t267;

    // 0x141405a34: or ebx, esi
    rbx = t268;

    // 0x141405a36: or r8d, edi
    r8 = t269;

    // 0x141405a39: neg r8d
    r8 = t270;

    // 0x141405a45: sete dl
    rdx = t271;

    // 0x141405a48: and edx, edi
    rdx = t272;

    // 0x141405a4f: mov r11, qword ptr [rbp - 0x98]
    r11 = v2673;

    // 0x141405a56: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5848;

    // 0x141405a60: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6078;

    // 0x141405a68: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6216;

    // 0x141405a70: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6320;

    // 0x141405a78: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6367;

    // 0x141405a80: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6814;

    // 0x141405a92: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6940;

    // 0x141405a9d: seta sil
    rsi = t273;

    // 0x141405aa1: or esi, edx
    rsi = t274;

    // 0x141405aa3: or esi, r15d
    rsi = t275;

    // 0x141405aa6: add ebx, r10d
    rbx = t276;

    // 0x141405aa9: sub ebx, esi
    rbx = t277;

    // 0x141405aab: and rax, r13
    rax = t278;

    // 0x141405aae: add ebx, 0x38a8
    rbx = t279;

    // 0x141405ab4: shl rbx, 0x32
    rbx = t280;

    // 0x141405ab8: sub rax, r12
    rax = t281;

    // 0x141405abb: add rax, rbx
    rax = t282;

    // 0x141405acd: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4355;

    // 0x141405ad4: imul rcx, rsi
    rcx = t283;

    // 0x141405ad8: sub rcx, r12
    rcx = t284;

    // 0x141405adb: sub rsi, r12
    rsi = t285;

    // 0x141405ade: lea rdx, [r12 + rax]
    rdx = v7359;

    // 0x141405ae2: sub rcx, rax
    rcx = v7847;

    // 0x141405ae5: sub rsi, rax
    rsi = v7855;

    // 0x141405ae8: mov r10, qword ptr [rbp - 0x80]
    r10 = v5599;

    // 0x141405af0: add rdx, rcx
    rdx = v7863;

    // 0x141405af3: sub rsi, rcx
    rsi = v7873;

    // 0x141405af6: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5751;

    // 0x141405b01: add rsi, rdx
    rsi = v7887;

    // 0x141405b15: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5333;

    // 0x141405b26: mov rdx, rcx
    rdx = v7940;

    // 0x141405b3a: add rcx, rax
    rcx = v7952;

    // 0x141405b4e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4418;

    // 0x141405b55: imul rax, rcx
    rax = t286;

    // 0x141405b63: imul rdx, rcx
    rdx = t287;

    // 0x141405b71: add rcx, rdx
    rcx = t288;

    // 0x141405b7c: sub rdx, rcx
    rdx = v7993;

    // 0x141405b89: add rsi, rdx
    rsi = t289;

    // 0x141405b91: sub rdx, rsi
    rdx = v8011;

    // 0x141405b9e: add rdi, rdx
    rdi = t290;

    // 0x141405ba9: sub rdx, rdi
    rdx = v8033;

    // 0x141405bb6: add r8, rdx
    r8 = t291;

    // 0x141405bbe: sub rdx, r8
    rdx = v8055;

    // 0x141405bcb: add r9, rdx
    r9 = t292;

    // 0x141405bd2: sub rdx, r9
    rdx = v8077;

    // 0x141405bdf: add r10, rdx
    r10 = t293;

    // 0x141405be6: add rax, qword ptr [rbp - 0x130]
    rax = t294;

    // 0x141405bed: add rax, rcx
    rax = v8121;

    // 0x141405bf0: add rax, rsi
    rax = v8129;

    // 0x141405bf3: add rax, rdi
    rax = v8137;

    // 0x141405bf6: add rax, r8
    rax = v8145;

    // 0x141405bf9: add rax, r9
    rax = v8153;

    // 0x141405bfc: add rax, r10
    rax = v8161;

    // 0x141405c09: add rcx, rax
    rcx = t295;

    // 0x141405c0c: add rcx, r14
    rcx = t296;

    // 0x141405c0f: mov r12, r11
    r12 = v7656;

    // 0x141405c19: pop rbp
    rbp = v2057;

    // 0x14042bb1d: mov rsp, r12
    rsp = v8195;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7671;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7684;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7697;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7710;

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
    r9 = v7723;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6916;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7747;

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
    rdx = v7909;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002605e: mov rax, rcx
    rax = v8223;

    // 0x140026061: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14002606b: mov r10, rdx
    r10 = v8279;

    // 0x14002606e: imul r10, r9
    r10 = t297;

    // 0x140026072: mov r11, r10
    r11 = v8339;

    // 0x140026075: shr r11, 0x20
    r11 = t298;

    // 0x140026079: mov rcx, r10
    rcx = v8339;

    // 0x14002607c: shr rcx, 0x3c
    rcx = t299;

    // 0x140026080: shr r11, cl
    r11 = t300;

    // 0x140026083: xor r11, r10
    r11 = t301;

    // 0x140026086: imul r11, r9
    r11 = t302;

    // 0x14002608a: xor r11, rdx
    r11 = t303;

    // 0x14002608d: shl r8, 4
    r8 = t304;

    // 0x140026091: or r8, rax
    r8 = t305;

    // 0x140026094: mov bl, byte ptr [r8 + 8]
    rbx = t306;

    // 0x140026098: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400260ab: imul rax, r11
    rax = t307;

    // 0x1400260b9: xor rcx, rdx
    rcx = t308;

    // 0x1400260bc: xor rcx, rax
    rcx = t309;

    // 0x1400260c9: imul rax, r11
    rax = t310;

    // 0x1400260d4: sub rdx, rax
    rdx = t311;

    // 0x1400260d7: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t312;
    *(uint8_t*)0x7fff001fee4e = t313;
    *(uint8_t*)0x7fff001fee4d = t314;
    *(uint8_t*)0x7fff001fee4c = t315;
    *(uint8_t*)0x7fff001fee4b = t316;
    *(uint8_t*)0x7fff001fee4a = t317;
    *(uint8_t*)0x7fff001fee49 = t318;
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
    *(uint8_t*)0x7fff001fee77 = t319;
    *(uint8_t*)0x7fff001fee76 = t320;
    *(uint8_t*)0x7fff001fee75 = t321;
    *(uint8_t*)0x7fff001fee74 = t322;
    *(uint8_t*)0x7fff001fee73 = t323;
    *(uint8_t*)0x7fff001fee72 = t324;
    *(uint8_t*)0x7fff001fee71 = t325;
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
    *(uint8_t*)0x7fff001fee97 = t326;
    *(uint8_t*)0x7fff001fee96 = t327;
    *(uint8_t*)0x7fff001fee95 = t328;
    *(uint8_t*)0x7fff001fee94 = t329;
    *(uint8_t*)0x7fff001fee93 = t330;
    *(uint8_t*)0x7fff001fee92 = t331;
    *(uint8_t*)0x7fff001fee91 = t332;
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
    *(uint8_t*)0x7fff001feecf = t333;
    *(uint8_t*)0x7fff001feece = t334;
    *(uint8_t*)0x7fff001feecd = t335;
    *(uint8_t*)0x7fff001feecc = t336;
    *(uint8_t*)0x7fff001feecb = t337;
    *(uint8_t*)0x7fff001feeca = t338;
    *(uint8_t*)0x7fff001feec9 = t339;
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
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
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
    *(uint8_t*)0x7fff001fef2f = t347;
    *(uint8_t*)0x7fff001fef2e = t348;
    *(uint8_t*)0x7fff001fef2d = t349;
    *(uint8_t*)0x7fff001fef2c = t350;
    *(uint8_t*)0x7fff001fef2b = t351;
    *(uint8_t*)0x7fff001fef2a = t352;
    *(uint8_t*)0x7fff001fef29 = t353;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t354;
    *(uint8_t*)0x7fff001fef3e = t355;
    *(uint8_t*)0x7fff001fef3d = t356;
    *(uint8_t*)0x7fff001fef3c = t357;
    *(uint8_t*)0x7fff001fef3b = t358;
    *(uint8_t*)0x7fff001fef3a = t359;
    *(uint8_t*)0x7fff001fef39 = t360;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t361;
    *(uint8_t*)0x7fff001fef46 = t362;
    *(uint8_t*)0x7fff001fef45 = t363;
    *(uint8_t*)0x7fff001fef44 = t364;
    *(uint8_t*)0x7fff001fef43 = t365;
    *(uint8_t*)0x7fff001fef42 = t366;
    *(uint8_t*)0x7fff001fef41 = t367;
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
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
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
    *(uint8_t*)0x7fff001fef97 = t375;
    *(uint8_t*)0x7fff001fef96 = t376;
    *(uint8_t*)0x7fff001fef95 = t377;
    *(uint8_t*)0x7fff001fef94 = t378;
    *(uint8_t*)0x7fff001fef93 = t379;
    *(uint8_t*)0x7fff001fef92 = t380;
    *(uint8_t*)0x7fff001fef91 = t381;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t382;
    *(uint8_t*)0x7fff001fef9e = t383;
    *(uint8_t*)0x7fff001fef9d = t384;
    *(uint8_t*)0x7fff001fef9c = t385;
    *(uint8_t*)0x7fff001fef9b = t386;
    *(uint8_t*)0x7fff001fef9a = t387;
    *(uint8_t*)0x7fff001fef99 = t388;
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
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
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

    // 0x1403cf8ea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f3c1da: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f3c1eb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141404bdb: push rbp
    *(uint8_t*)0x7fff001fee37 = t368;
    *(uint8_t*)0x7fff001fee36 = t369;
    *(uint8_t*)0x7fff001fee35 = t370;
    *(uint8_t*)0x7fff001fee34 = t371;
    *(uint8_t*)0x7fff001fee33 = t372;
    *(uint8_t*)0x7fff001fee32 = t373;
    *(uint8_t*)0x7fff001fee31 = t374;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141404bee: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x141404c62: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404c6a: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404cb8: mov dword ptr [rbp - 0x64], r11d
    *(uint8_t*)0x7fff001fedcf = 0xb5;
    *(uint8_t*)0x7fff001fedce = 0x4d;
    *(uint8_t*)0x7fff001fedcd = 0x9f;
    *(uint8_t*)0x7fff001fedcc = 0xcb;
    *(uint32_t*)0x7fff001fedcc = 0xb54d9fcb;

    // 0x141404cc8: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404cd2: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404ce4: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404d1d: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3205;

    // 0x141404d2e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa1d8cd7f131a39be;

    // 0x141404d38: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141404d54: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd6b67f2ea7078e9c;

    // 0x141404d65: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd6b67f2ea7078e9b;

    // 0x141404ddb: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3373;

    // 0x141404e4e: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x788e95a8419bcf2a;

    // 0x141404e58: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3553;

    // 0x141404e8a: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3274;

    // 0x141404eb2: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3240;

    // 0x141404ed6: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xd6;
    *(uint8_t*)0x7fff001fed26 = 0x25;
    *(uint8_t*)0x7fff001fed25 = 0x68;
    *(uint8_t*)0x7fff001fed24 = 0xe1;
    *(uint8_t*)0x7fff001fed23 = 0x3d;
    *(uint8_t*)0x7fff001fed22 = 0xb8;
    *(uint8_t*)0x7fff001fed21 = 0x9e;
    *(uint64_t*)0x7fff001fed20 = v3715;

    // 0x141404ef7: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x3a;
    *(uint8_t*)0x7fff001fedc6 = 0x18;
    *(uint8_t*)0x7fff001fedc5 = 0x38;
    *(uint8_t*)0x7fff001fedc4 = 0xcd;
    *(uint8_t*)0x7fff001fedc3 = 0xb5;
    *(uint8_t*)0x7fff001fedc2 = 0x4d;
    *(uint8_t*)0x7fff001fedc1 = 0xd2;
    *(uint64_t*)0x7fff001fedc0 = v3024;

    // 0x141404f82: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x2;
    *(uint8_t*)0x7fff001fed29 = 0x60;
    *(uint64_t*)0x7fff001fed28 = v3898;

    // 0x14140504f: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4132;

    // 0x14140509e: cmp r14, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x1414050a7: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x1a;
    *(uint8_t*)0x7fff001fed96 = 0x78;
    *(uint8_t*)0x7fff001fed95 = 0x50;
    *(uint8_t*)0x7fff001fed94 = 0xdd;
    *(uint8_t*)0x7fff001fed93 = 0xa8;
    *(uint8_t*)0x7fff001fed92 = 0x48;
    *(uint8_t*)0x7fff001fed91 = 0x9c;
    *(uint64_t*)0x7fff001fed90 = v4249;

    // 0x1414050b2: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t397;
    *(uint8_t*)0x7fff001fedf6 = t398;
    *(uint8_t*)0x7fff001fedf5 = t399;
    *(uint8_t*)0x7fff001fedf4 = t400;
    *(uint8_t*)0x7fff001fedf3 = t401;
    *(uint8_t*)0x7fff001fedf2 = t402;
    *(uint8_t*)0x7fff001fedf1 = t403;
    *(uint64_t*)0x7fff001fedf0 = v4262;

    // 0x1414050ba: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t404;
    *(uint8_t*)0x7fff001fedee = t405;
    *(uint8_t*)0x7fff001feded = t406;
    *(uint8_t*)0x7fff001fedec = t407;
    *(uint8_t*)0x7fff001fedeb = t408;
    *(uint8_t*)0x7fff001fedea = t409;
    *(uint8_t*)0x7fff001fede9 = t410;
    *(uint64_t*)0x7fff001fede8 = v4275;

    // 0x1414050c2: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4288;

    // 0x1414050ca: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t411;
    *(uint8_t*)0x7fff001fed5e = t412;
    *(uint8_t*)0x7fff001fed5d = t413;
    *(uint8_t*)0x7fff001fed5c = t414;
    *(uint8_t*)0x7fff001fed5b = t415;
    *(uint8_t*)0x7fff001fed5a = t416;
    *(uint8_t*)0x7fff001fed59 = t417;
    *(uint64_t*)0x7fff001fed58 = v4301;

    // 0x1414050d8: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t418;
    *(uint8_t*)0x7fff001fedde = t419;
    *(uint8_t*)0x7fff001feddd = t420;
    *(uint8_t*)0x7fff001feddc = t421;
    *(uint8_t*)0x7fff001feddb = t422;
    *(uint8_t*)0x7fff001fedda = t423;
    *(uint8_t*)0x7fff001fedd9 = t424;
    *(uint64_t*)0x7fff001fedd8 = v4314;

    // 0x1414050e3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t425;
    *(uint8_t*)0x7fff001fed4e = t426;
    *(uint8_t*)0x7fff001fed4d = t427;
    *(uint8_t*)0x7fff001fed4c = t428;
    *(uint8_t*)0x7fff001fed4b = t429;
    *(uint8_t*)0x7fff001fed4a = t430;
    *(uint8_t*)0x7fff001fed49 = t431;
    *(uint64_t*)0x7fff001fed48 = v4327;

    // 0x1414050f1: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t432;
    *(uint8_t*)0x7fff001fedd6 = t433;
    *(uint8_t*)0x7fff001fedd5 = t434;
    *(uint8_t*)0x7fff001fedd4 = t435;
    *(uint8_t*)0x7fff001fedd3 = t436;
    *(uint8_t*)0x7fff001fedd2 = t437;
    *(uint8_t*)0x7fff001fedd1 = t438;
    *(uint64_t*)0x7fff001fedd0 = v4340;

    // 0x141405103: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t439;
    *(uint8_t*)0x7fff001fed16 = t440;
    *(uint8_t*)0x7fff001fed15 = t441;
    *(uint8_t*)0x7fff001fed14 = t442;
    *(uint8_t*)0x7fff001fed13 = t443;
    *(uint8_t*)0x7fff001fed12 = t444;
    *(uint8_t*)0x7fff001fed11 = t445;
    *(uint64_t*)0x7fff001fed10 = v4355;

    // 0x141405112: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4370;

    // 0x141405127: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4385;

    // 0x14140513c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4400;

    // 0x14140514b: and ecx, r12d
    *(bytes<0>*)<sym> = t446;

    // 0x141405151: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t447;
    *(uint8_t*)0x7fff001fed1e = t448;
    *(uint8_t*)0x7fff001fed1d = t449;
    *(uint8_t*)0x7fff001fed1c = t450;
    *(uint8_t*)0x7fff001fed1b = t451;
    *(uint8_t*)0x7fff001fed1a = t452;
    *(uint8_t*)0x7fff001fed19 = t453;
    *(uint64_t*)0x7fff001fed18 = v4418;

    // 0x1414051c3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t454;
    *(uint8_t*)0x7fff001fee06 = t455;
    *(uint8_t*)0x7fff001fee05 = t456;
    *(uint8_t*)0x7fff001fee04 = t457;
    *(uint8_t*)0x7fff001fee03 = t458;
    *(uint8_t*)0x7fff001fee02 = t459;
    *(uint8_t*)0x7fff001fee01 = t460;
    *(uint64_t*)0x7fff001fee00 = v4549;

    // 0x141405206: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t461;
    *(uint8_t*)0x7fff001fed7e = t462;
    *(uint8_t*)0x7fff001fed7d = t463;
    *(uint8_t*)0x7fff001fed7c = t464;
    *(uint8_t*)0x7fff001fed7b = t465;
    *(uint8_t*)0x7fff001fed7a = t466;
    *(uint8_t*)0x7fff001fed79 = t467;
    *(uint64_t*)0x7fff001fed78 = v4629;

    // 0x14140521a: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t468;
    *(uint8_t*)0x7fff001fed46 = t469;
    *(uint8_t*)0x7fff001fed45 = t470;
    *(uint8_t*)0x7fff001fed44 = t471;
    *(uint8_t*)0x7fff001fed43 = t472;
    *(uint8_t*)0x7fff001fed42 = t473;
    *(uint8_t*)0x7fff001fed41 = t474;
    *(uint64_t*)0x7fff001fed40 = v3860;

    // 0x141405253: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t475;
    *(uint8_t*)0x7fff001fed86 = t476;
    *(uint8_t*)0x7fff001fed85 = t477;
    *(uint8_t*)0x7fff001fed84 = t478;
    *(uint8_t*)0x7fff001fed83 = t479;
    *(uint8_t*)0x7fff001fed82 = t480;
    *(uint8_t*)0x7fff001fed81 = t481;
    *(uint64_t*)0x7fff001fed80 = v4720;

    // 0x14140526c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4750;

    // 0x1414052c6: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4853;

    // 0x1414053b2: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5137;

    // 0x1414053d6: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4929;

    // 0x141405408: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xeecb2e49f57cd427;

    // 0x14140543d: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5304;

    // 0x14140544b: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x54;
    *(uint8_t*)0x7fff001fed3e = 0x7e;
    *(uint8_t*)0x7fff001fed3d = 0x72;
    *(uint8_t*)0x7fff001fed3c = 0xf1;
    *(uint8_t*)0x7fff001fed3b = 0xa1;
    *(uint8_t*)0x7fff001fed3a = 0x6e;
    *(uint8_t*)0x7fff001fed39 = 0x37;
    *(uint64_t*)0x7fff001fed38 = v5333;

    // 0x141405532: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5599;

    // 0x14140557f: cmp r10, rcx
    *(bytes<0>*)<sym> = t482;

    // 0x1414055f2: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t483;
    *(uint8_t*)0x7fff001fed6e = t484;
    *(uint8_t*)0x7fff001fed6d = t485;
    *(uint8_t*)0x7fff001fed6c = t486;
    *(uint8_t*)0x7fff001fed6b = t487;
    *(uint8_t*)0x7fff001fed6a = t488;
    *(uint8_t*)0x7fff001fed69 = t489;
    *(uint64_t*)0x7fff001fed68 = v5848;

    // 0x141405628: and edx, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x141405654: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5961;

    // 0x141405692: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5751;

    // 0x1414056a0: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t491;
    *(uint8_t*)0x7fff001fedf6 = t492;
    *(uint8_t*)0x7fff001fedf5 = t493;
    *(uint8_t*)0x7fff001fedf4 = t494;
    *(uint8_t*)0x7fff001fedf3 = t495;
    *(uint8_t*)0x7fff001fedf2 = t496;
    *(uint8_t*)0x7fff001fedf1 = t497;
    *(uint64_t*)0x7fff001fedf0 = v6078;

    // 0x1414056c0: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5945;

    // 0x1414056c7: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6150;

    // 0x1414056ee: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t498;
    *(uint8_t*)0x7fff001fedee = t499;
    *(uint8_t*)0x7fff001feded = t500;
    *(uint8_t*)0x7fff001fedec = t501;
    *(uint8_t*)0x7fff001fedeb = t502;
    *(uint8_t*)0x7fff001fedea = t503;
    *(uint8_t*)0x7fff001fede9 = t504;
    *(uint64_t*)0x7fff001fede8 = v6216;

    // 0x141405728: movzx edx, sil
    *(bytes<0>*)<sym> = t505;
    *(bytes<0>*)<sym> = t506;

    // 0x14140572f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t507;
    *(uint8_t*)0x7fff001fee06 = t508;
    *(uint8_t*)0x7fff001fee05 = t509;
    *(uint8_t*)0x7fff001fee04 = t510;
    *(uint8_t*)0x7fff001fee03 = t511;
    *(uint8_t*)0x7fff001fee02 = t512;
    *(uint8_t*)0x7fff001fee01 = t513;
    *(uint64_t*)0x7fff001fee00 = v6296;

    // 0x14140573d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t514;
    *(uint8_t*)0x7fff001fede6 = t515;
    *(uint8_t*)0x7fff001fede5 = t516;
    *(uint8_t*)0x7fff001fede4 = t517;
    *(uint8_t*)0x7fff001fede3 = t518;
    *(uint8_t*)0x7fff001fede2 = t519;
    *(uint8_t*)0x7fff001fede1 = t520;
    *(uint64_t*)0x7fff001fede0 = v6320;

    // 0x141405754: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t521;
    *(uint8_t*)0x7fff001fedfe = t522;
    *(uint8_t*)0x7fff001fedfd = t523;
    *(uint8_t*)0x7fff001fedfc = t524;
    *(uint8_t*)0x7fff001fedfb = t525;
    *(uint8_t*)0x7fff001fedfa = t526;
    *(uint8_t*)0x7fff001fedf9 = t527;
    *(uint64_t*)0x7fff001fedf8 = v6367;

    // 0x141405761: or ecx, edi
    *(bytes<0>*)<sym> = t528;

    // 0x141405763: lea eax, [rbx + rdi]
    *(bytes<0>*)<sym> = t528;

    // 0x14140576b: mov ecx, edi
    *(bytes<0>*)<sym> = t528;

    // 0x141405772: and ecx, edx
    *(bytes<0>*)<sym> = t529;

    // 0x141405774: and r10d, edx
    *(bytes<0>*)<sym> = t530;

    // 0x14140578d: mov esi, edx
    *(bytes<0>*)<sym> = t531;

    // 0x14140578f: and esi, r9d
    *(bytes<0>*)<sym> = t532;

    // 0x141405792: lea r14d, [r11 + rdx]
    *(bytes<0>*)<sym> = t531;

    // 0x141405796: or edx, r11d
    *(bytes<0>*)<sym> = t531;

    // 0x14140579c: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414057a6: cmp eax, r10d
    *(bytes<0>*)<sym> = t533;

    // 0x1414057b3: and r10d, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x1414057b9: sub r14d, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x1414057bc: and r9d, r14d
    *(bytes<0>*)<sym> = t536;

    // 0x1414057d0: or ecx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x1414057d5: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414057f4: mov qword ptr [rsi + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6617;

    // 0x1414057fd: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141405811: cmp r9d, r10d
    *(bytes<0>*)<sym> = t538;

    // 0x141405818: add edx, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x14140581b: neg edx
    *(bytes<0>*)<sym> = t540;

    // 0x141405820: test edx, 0xffffff
    *(bytes<0>*)<sym> = t541;

    // 0x14140582a: and r10d, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x14140582d: or r10d, r11d
    *(bytes<0>*)<sym> = t543;

    // 0x141405830: add r10d, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x141405833: imul r10d, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t545;

    // 0x141405838: add ebx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x14140583c: add ebx, r10d
    *(bytes<0>*)<sym> = t546;

    // 0x141405865: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t547;
    *(uint8_t*)0x7fff001fedde = t548;
    *(uint8_t*)0x7fff001feddd = t549;
    *(uint8_t*)0x7fff001feddc = t550;
    *(uint8_t*)0x7fff001feddb = t551;
    *(uint8_t*)0x7fff001fedda = t552;
    *(uint8_t*)0x7fff001fedd9 = t553;
    *(uint64_t*)0x7fff001fedd8 = v6814;

    // 0x1414058cb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t554;
    *(uint8_t*)0x7fff001fedd6 = t555;
    *(uint8_t*)0x7fff001fedd5 = t556;
    *(uint8_t*)0x7fff001fedd4 = t557;
    *(uint8_t*)0x7fff001fedd3 = t558;
    *(uint8_t*)0x7fff001fedd2 = t559;
    *(uint8_t*)0x7fff001fedd1 = t560;
    *(uint64_t*)0x7fff001fedd0 = v6940;

    // 0x1414058dc: mov edi, r15d
    *(bytes<0>*)<sym> = t561;

    // 0x1414058df: and edi, r11d
    *(bytes<0>*)<sym> = t562;

    // 0x1414058e8: mov eax, r15d
    *(bytes<0>*)<sym> = t561;

    // 0x1414058eb: and eax, r10d
    *(bytes<0>*)<sym> = t563;

    // 0x1414058ee: add eax, eax
    *(bytes<0>*)<sym> = t564;

    // 0x1414058f0: add r10d, r15d
    *(bytes<0>*)<sym> = t565;

    // 0x1414058f3: and r10d, r11d
    *(bytes<0>*)<sym> = t566;

    // 0x1414058f6: neg eax
    *(bytes<0>*)<sym> = t567;

    // 0x1414058f8: lea ecx, [r15 + rax]
    *(bytes<0>*)<sym> = t568;

    // 0x1414058fc: add ecx, 0xf1e256
    *(bytes<0>*)<sym> = t569;

    // 0x141405902: and ecx, r11d
    *(bytes<0>*)<sym> = t570;

    // 0x14140590c: mov r12d, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x14140590f: and r12d, r11d
    *(bytes<0>*)<sym> = t572;

    // 0x141405919: mov eax, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x14140591c: and eax, 0x1de54cc
    *(bytes<0>*)<sym> = t574;

    // 0x141405924: cmp ecx, r10d
    *(bytes<0>*)<sym> = t575;

    // 0x14140592b: cmp r10d, edi
    *(bytes<0>*)<sym> = t576;

    // 0x14140592e: mov r14d, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x141405931: adc r14d, 0xef2a66
    *(bytes<0>*)<sym> = t577;

    // 0x14140593b: sub edi, eax
    *(bytes<0>*)<sym> = t578;

    // 0x14140593d: sub edi, r13d
    *(bytes<0>*)<sym> = t579;

    // 0x141405949: and esi, r11d
    *(bytes<0>*)<sym> = t580;

    // 0x14140595a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t581;
    *(uint8_t*)0x7fff001fee0e = t582;
    *(uint8_t*)0x7fff001fee0d = t583;
    *(uint8_t*)0x7fff001fee0c = t584;
    *(uint8_t*)0x7fff001fee0b = t585;
    *(uint8_t*)0x7fff001fee0a = t586;
    *(uint8_t*)0x7fff001fee09 = t587;
    *(uint64_t*)0x7fff001fee08 = v7174;

    // 0x14140595e: mov edi, edx
    *(bytes<0>*)<sym> = t588;

    // 0x141405960: and edi, 0x1af4
    *(bytes<0>*)<sym> = t589;

    // 0x141405966: and r14d, r11d
    *(bytes<0>*)<sym> = t590;

    // 0x14140596b: cmp esi, r14d
    *(bytes<0>*)<sym> = t591;

    // 0x141405971: or eax, r13d
    *(bytes<0>*)<sym> = t592;

    // 0x141405974: neg eax
    *(bytes<0>*)<sym> = t593;

    // 0x141405978: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t594;

    // 0x141405981: and esi, r13d
    *(bytes<0>*)<sym> = t595;

    // 0x141405984: or esi, edx
    *(bytes<0>*)<sym> = t596;

    // 0x141405986: or esi, edi
    *(bytes<0>*)<sym> = t597;

    // 0x141405988: cmp r14d, r12d
    *(bytes<0>*)<sym> = t598;

    // 0x14140598b: mov eax, r10d
    *(bytes<0>*)<sym> = t599;

    // 0x141405992: sub eax, esi
    *(bytes<0>*)<sym> = t600;

    // 0x141405994: add eax, 0xd7a
    *(bytes<0>*)<sym> = t601;

    // 0x1414059c1: mov eax, r15d
    *(bytes<0>*)<sym> = t561;

    // 0x1414059c4: and eax, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x1414059c6: add eax, eax
    *(bytes<0>*)<sym> = t603;

    // 0x1414059c8: neg eax
    *(bytes<0>*)<sym> = t604;

    // 0x1414059ca: add eax, r15d
    *(bytes<0>*)<sym> = t605;

    // 0x1414059cd: add eax, 0x74fdc2
    *(bytes<0>*)<sym> = t606;

    // 0x1414059d2: lea edx, [r15 + rcx]
    *(bytes<0>*)<sym> = t607;

    // 0x1414059d6: and edx, r11d
    *(bytes<0>*)<sym> = t608;

    // 0x1414059d9: and eax, r11d
    *(bytes<0>*)<sym> = t609;

    // 0x1414059dc: and r8d, 0x153c522
    *(bytes<0>*)<sym> = t610;

    // 0x1414059e6: cmp edx, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x1414059ee: cmp eax, edx
    *(bytes<0>*)<sym> = t612;

    // 0x1414059f4: add ebx, r14d
    *(bytes<0>*)<sym> = t613;

    // 0x1414059fc: lea esi, [rbx + rdx]
    *(bytes<0>*)<sym> = t614;

    // 0x141405a01: and ecx, r11d
    *(bytes<0>*)<sym> = t615;

    // 0x141405a04: sub esi, r8d
    *(bytes<0>*)<sym> = t616;

    // 0x141405a07: sub esi, edi
    *(bytes<0>*)<sym> = t617;

    // 0x141405a09: and r11d, esi
    *(bytes<0>*)<sym> = t618;

    // 0x141405a17: and r15d, 0x3150
    *(bytes<0>*)<sym> = t619;

    // 0x141405a20: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = t620;

    // 0x141405a2a: and esi, r14d
    *(bytes<0>*)<sym> = t621;

    // 0x141405a2f: cmp ecx, edx
    *(bytes<0>*)<sym> = t622;

    // 0x141405a34: or ebx, esi
    *(bytes<0>*)<sym> = t623;

    // 0x141405a36: or r8d, edi
    *(bytes<0>*)<sym> = t624;

    // 0x141405a39: neg r8d
    *(bytes<0>*)<sym> = t625;

    // 0x141405a3e: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t626;

    // 0x141405a48: and edx, edi
    *(bytes<0>*)<sym> = t627;

    // 0x141405a4c: cmp r11d, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x141405a5d: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t629;
    *(uint8_t*)0x7fff001fee46 = t630;
    *(uint8_t*)0x7fff001fee45 = t631;
    *(uint8_t*)0x7fff001fee44 = t632;
    *(uint8_t*)0x7fff001fee43 = t633;
    *(uint8_t*)0x7fff001fee42 = t634;
    *(uint8_t*)0x7fff001fee41 = t635;
    *(uint64_t*)0x7fff001fee40 = v7658;

    // 0x141405a64: mov qword ptr [r11 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t636;
    *(uint8_t*)0x7fff001fee4e = t637;
    *(uint8_t*)0x7fff001fee4d = t638;
    *(uint8_t*)0x7fff001fee4c = t639;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
    *(uint64_t*)0x7fff001fee48 = v7671;

    // 0x141405a6c: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t640;
    *(uint8_t*)0x7fff001fee76 = t641;
    *(uint8_t*)0x7fff001fee75 = t642;
    *(uint8_t*)0x7fff001fee74 = t643;
    *(uint8_t*)0x7fff001fee73 = t644;
    *(uint8_t*)0x7fff001fee72 = t645;
    *(uint8_t*)0x7fff001fee71 = t646;
    *(uint64_t*)0x7fff001fee70 = v7684;

    // 0x141405a74: mov qword ptr [r11 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t647;
    *(uint8_t*)0x7fff001fee8e = t648;
    *(uint8_t*)0x7fff001fee8d = t649;
    *(uint8_t*)0x7fff001fee8c = t650;
    *(uint8_t*)0x7fff001fee8b = t651;
    *(uint8_t*)0x7fff001fee8a = t652;
    *(uint8_t*)0x7fff001fee89 = t653;
    *(uint64_t*)0x7fff001fee88 = v7697;

    // 0x141405a7c: mov qword ptr [r11 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t654;
    *(uint8_t*)0x7fff001fee96 = t655;
    *(uint8_t*)0x7fff001fee95 = t656;
    *(uint8_t*)0x7fff001fee94 = t657;
    *(uint8_t*)0x7fff001fee93 = t658;
    *(uint8_t*)0x7fff001fee92 = t659;
    *(uint8_t*)0x7fff001fee91 = t660;
    *(uint64_t*)0x7fff001fee90 = v7710;

    // 0x141405a84: mov qword ptr [r11 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t661;
    *(uint8_t*)0x7fff001fef2e = t662;
    *(uint8_t*)0x7fff001fef2d = t663;
    *(uint8_t*)0x7fff001fef2c = t664;
    *(uint8_t*)0x7fff001fef2b = t665;
    *(uint8_t*)0x7fff001fef2a = t666;
    *(uint8_t*)0x7fff001fef29 = t667;
    *(uint64_t*)0x7fff001fef28 = v7723;

    // 0x141405a8b: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6916;

    // 0x141405a96: mov qword ptr [r11 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t668;
    *(uint8_t*)0x7fff001fef46 = t669;
    *(uint8_t*)0x7fff001fef45 = t670;
    *(uint8_t*)0x7fff001fef44 = t671;
    *(uint8_t*)0x7fff001fef43 = t672;
    *(uint8_t*)0x7fff001fef42 = t673;
    *(uint8_t*)0x7fff001fef41 = t674;
    *(uint64_t*)0x7fff001fef40 = v7747;

    // 0x141405aa1: or esi, edx
    *(bytes<0>*)<sym> = t675;

    // 0x141405aa3: or esi, r15d
    *(bytes<0>*)<sym> = t676;

    // 0x141405aa6: add ebx, r10d
    *(bytes<0>*)<sym> = t677;

    // 0x141405aa9: sub ebx, esi
    *(bytes<0>*)<sym> = t678;

    // 0x141405aae: add ebx, 0x38a8
    *(bytes<0>*)<sym> = t679;

    // 0x141405b04: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t680;
    *(uint8_t*)0x7fff001fefb6 = t681;
    *(uint8_t*)0x7fff001fefb5 = t682;
    *(uint8_t*)0x7fff001fefb4 = t683;
    *(uint8_t*)0x7fff001fefb3 = t684;
    *(uint8_t*)0x7fff001fefb2 = t685;
    *(uint8_t*)0x7fff001fefb1 = t686;
    *(uint64_t*)0x7fff001fefb0 = v7909;

    // 0x141405b3d: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x4b;
    *(uint8_t*)0x7fff001fefde = 0x6a;
    *(uint8_t*)0x7fff001fefdd = 0x2c;
    *(uint8_t*)0x7fff001fefdc = 0x4c;
    *(uint8_t*)0x7fff001fefdb = 0x93;
    *(uint8_t*)0x7fff001fefda = 0xcd;
    *(uint8_t*)0x7fff001fefd9 = 0xf8;
    *(uint64_t*)0x7fff001fefd8 = v7964;

    // 0x14042bb20: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x14042bb25;

    // 0x14042bb2d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x14042bb31;

    // 0x140026058: push rsi
    *(uint8_t*)0x7fff001feff7 = t687;
    *(uint8_t*)0x7fff001feff6 = t688;
    *(uint8_t*)0x7fff001feff5 = t689;
    *(uint8_t*)0x7fff001feff4 = t690;
    *(uint8_t*)0x7fff001feff3 = t691;
    *(uint8_t*)0x7fff001feff2 = t692;
    *(uint8_t*)0x7fff001feff1 = t693;
    *(uint64_t*)0x7fff001feff0 = v8243;

    // 0x140026059: push rbx
    *(uint8_t*)0x7fff001fefef = t694;
    *(uint8_t*)0x7fff001fefee = t695;
    *(uint8_t*)0x7fff001fefed = t696;
    *(uint8_t*)0x7fff001fefec = t697;
    *(uint8_t*)0x7fff001fefeb = t698;
    *(uint8_t*)0x7fff001fefea = t699;
    *(uint8_t*)0x7fff001fefe9 = t700;
    *(uint64_t*)0x7fff001fefe8 = v8273;

    // 0x1400260d7: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x60;
    *(uint64_t*)0x7fff001fefb8 = 0x1400260d9;

    // 0xb30f1d6ba086b6f8: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t701;
    *(uint8_t*)0xf3a266eba8effba0 = t701;

    // 0xb30f1d6ba086b6fa: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t702;
    *(uint8_t*)0xf3a266eba8effba0 = t702;

    // 0xb30f1d6ba086b6fc: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t703;
    *(uint8_t*)0xf3a266eba8effba0 = t703;

    // 0xb30f1d6ba086b6fe: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t704;
    *(uint8_t*)0xf3a266eba8effba0 = t704;

    // 0xb30f1d6ba086b700: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t705;
    *(uint8_t*)0xf3a266eba8effba0 = t705;

    // 0xb30f1d6ba086b702: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t706;
    *(uint8_t*)0xf3a266eba8effba0 = t706;

    // 0xb30f1d6ba086b704: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t707;
    *(uint8_t*)0xf3a266eba8effba0 = t707;

    // 0xb30f1d6ba086b706: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t708;
    *(uint8_t*)0xf3a266eba8effba0 = t708;

    // 0xb30f1d6ba086b708: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t709;
    *(uint8_t*)0xf3a266eba8effba0 = t709;

    // 0xb30f1d6ba086b70a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t710;
    *(uint8_t*)0xf3a266eba8effba0 = t710;

    // 0xb30f1d6ba086b70c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t711;
    *(uint8_t*)0xf3a266eba8effba0 = t711;

    // 0xb30f1d6ba086b70e: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t712;
    *(uint8_t*)0xf3a266eba8effba0 = t712;

    // 0xb30f1d6ba086b710: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t713;
    *(uint8_t*)0xf3a266eba8effba0 = t713;

    // 0xb30f1d6ba086b712: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t714;
    *(uint8_t*)0xf3a266eba8effba0 = t714;

    // 0xb30f1d6ba086b714: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t715;
    *(uint8_t*)0xf3a266eba8effba0 = t715;

    // 0xb30f1d6ba086b716: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t716;
    *(uint8_t*)0xf3a266eba8effba0 = t716;

    // 0xb30f1d6ba086b718: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t717;
    *(uint8_t*)0xf3a266eba8effba0 = t717;

    // 0xb30f1d6ba086b71a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t718;
    *(uint8_t*)0xf3a266eba8effba0 = t718;

    // 0xb30f1d6ba086b71c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t719;
    *(uint8_t*)0xf3a266eba8effba0 = t719;

    // 0xb30f1d6ba086b71e: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t720;
    *(uint8_t*)0xf3a266eba8effba0 = t720;

    // 0xb30f1d6ba086b720: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t721;
    *(uint8_t*)0xf3a266eba8effba0 = t721;

    // 0xb30f1d6ba086b722: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t722;
    *(uint8_t*)0xf3a266eba8effba0 = t722;

    // 0xb30f1d6ba086b724: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t723;
    *(uint8_t*)0xf3a266eba8effba0 = t723;

    // 0xb30f1d6ba086b726: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t724;
    *(uint8_t*)0xf3a266eba8effba0 = t724;

    // 0xb30f1d6ba086b728: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t725;
    *(uint8_t*)0xf3a266eba8effba0 = t725;

    // 0xb30f1d6ba086b72a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t726;
    *(uint8_t*)0xf3a266eba8effba0 = t726;

    // 0xb30f1d6ba086b72c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t727;
    *(uint8_t*)0xf3a266eba8effba0 = t727;

    // 0xb30f1d6ba086b72e: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t728;
    *(uint8_t*)0xf3a266eba8effba0 = t728;

    // 0xb30f1d6ba086b730: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t729;
    *(uint8_t*)0xf3a266eba8effba0 = t729;

    // 0xb30f1d6ba086b732: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t730;
    *(uint8_t*)0xf3a266eba8effba0 = t730;

    // 0xb30f1d6ba086b734: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t731;
    *(uint8_t*)0xf3a266eba8effba0 = t731;

    // 0xb30f1d6ba086b736: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t732;
    *(uint8_t*)0xf3a266eba8effba0 = t732;

    // 0xb30f1d6ba086b738: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t733;
    *(uint8_t*)0xf3a266eba8effba0 = t733;

    // 0xb30f1d6ba086b73a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t734;
    *(uint8_t*)0xf3a266eba8effba0 = t734;

    // 0xb30f1d6ba086b73c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t735;
    *(uint8_t*)0xf3a266eba8effba0 = t735;

    // 0xb30f1d6ba086b73e: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t736;
    *(uint8_t*)0xf3a266eba8effba0 = t736;

    // 0xb30f1d6ba086b740: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t737;
    *(uint8_t*)0xf3a266eba8effba0 = t737;

    // 0xb30f1d6ba086b742: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t738;
    *(uint8_t*)0xf3a266eba8effba0 = t738;

    // 0xb30f1d6ba086b744: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t739;
    *(uint8_t*)0xf3a266eba8effba0 = t739;

    // 0xb30f1d6ba086b746: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t740;
    *(uint8_t*)0xf3a266eba8effba0 = t740;

    // 0xb30f1d6ba086b748: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t741;
    *(uint8_t*)0xf3a266eba8effba0 = t741;

    // 0xb30f1d6ba086b74a: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t742;
    *(uint8_t*)0xf3a266eba8effba0 = t742;

    // 0xb30f1d6ba086b74c: add byte ptr [rax], al
    *(uint8_t*)0xf3a266eba8effba0 = t743;
    *(uint8_t*)0xf3a266eba8effba0 = t743;
```
