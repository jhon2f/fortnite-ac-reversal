# Devirtualized pseudocode — chain driver_1403e99f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e99f3` |
| seed | `0x8e25d530e2056f94` |
| insns_emulated | `3734` |
| expected_insns | `1164` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x74ed77ed19d48b3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1094 |
| raw mem_writes | 6249 |
| stmts after lifting | 2411 |
| constant-only writes before fold | 1196 |
| constant-only writes after fold  | 1196 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 649 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x74ed77ed19d351b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x74ed77ed19d48b5
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3328)
    t2 = (v3352 >> 0x1a)
    t3 = zext<?>(v3388)
    t4 = zext<?>(v3398)
    t5 = (v3419 >> 0x1b)
    t6 = concat(0x0, (((~(v3455) & ~(v3459)) == 1) ? 0x1 : 0x0))
    t7 = (v3514 >> 0x36)
    t8 = zext<?>(v3523)
    t9 = (v3532 >> 0x35)
   t10 = zext<?>(v3581)
   t11 = zext<?>(v3594)
   t12 = zext<?>(v3616)
   t13 = (v3595 << 0x1b)
   t14 = zext<?>(v3640)
   t15 = zext<?>(v3649)
   t16 = concat(0x0, (((~(v3666) & ~(v3670)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3674)
   t18 = concat(0x0, ((v3689 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3693)
   t20 = zext<?>(v3701)
   t21 = zext<?>(v3709)
   t22 = (v3773 + v3633)
   t23 = (v3777 << 0x36)
   t24 = (v3775 & v3786)
   t25 = (v3788 | v3779)
   t26 = (v3806 - v3795)
   t27 = (v3834 + v3813)
   t28 = (v3855 * v3865)
   t29 = zext<?>(v3884)
   t30 = zext<?>(v3887)
   t31 = (v3895 >> 0x1b)
   t32 = concat(0x0, (((~(v3913) & ~(v3917)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3921)
   t34 = zext<?>(v3930)
   t35 = zext<?>(v3939)
   t36 = zext<?>(v3948)
   t37 = zext<?>(v3957)
   t38 = zext<?>(v3966)
   t39 = (v3958 << 0x1b)
   t40 = (v3888 | v3974)
   t41 = (v3878 >> 0x36)
   t42 = concat(0x0, (((~(v4004) & ~(v4008)) == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4012)
   t44 = concat(0x0, ((v4033 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4037)
   t46 = zext<?>(v4045)
   t47 = zext<?>(v4053)
   t48 = zext<?>(v4062)
   t49 = (v3981 & v4071)
   t50 = (v4063 << 0x36)
   t51 = (v4073 | v4080)
   t52 = (v4096 ^ v4094)
   t53 = (v4098 * v4094)
   t54 = (v4109 >> 0x3c)
   t55 = (v4118 >> 0x20)
   t56 = (v4120 >> (zext<64>(extract<7:0>(v4111)) & 0x3f))
   t57 = (v4127 ^ v4105)
   t58 = (v4134 * v4094)
   t59 = (v4147 ^ v4145)
   t60 = (v4149 * v4145)
   t61 = (v4160 >> 0x3c)
   t62 = (v4169 >> 0x20)
   t63 = (v4171 >> (zext<64>(extract<7:0>(v4162)) & 0x3f))
   t64 = (v4178 ^ v4156)
   t65 = (v4185 * v4145)
   t66 = (v4192 ^ v4141)
   t67 = (v4205 ^ v4203)
   t68 = (v4207 * v4203)
   t69 = (v4218 >> 0x3c)
   t70 = (v4227 >> 0x20)
   t71 = (v4229 >> (zext<64>(extract<7:0>(v4220)) & 0x3f))
   t72 = (v4243 ^ v4196)
   t73 = (v4236 ^ v4214)
   t74 = (v4252 * v4203)
   t75 = (v4259 ^ v4141)
   t76 = (v4270 ^ v4263)
   t77 = (v4272 | v4245)
   t78 = concat(0x0, ((v4291 == 1) ? 0x1 : 0x0))
   t79 = (v4087 ^ v4295)
   t80 = (v4297 * v4295)
   t81 = (v4308 >> 0x3c)
   t82 = (v4317 >> 0x20)
   t83 = (v4319 >> (zext<64>(extract<7:0>(v4310)) & 0x3f))
   t84 = (v4326 ^ v4304)
   t85 = (v4333 * v4295)
   t86 = (v4340 ^ v4141)
   t87 = concat(0x0, ((v4359 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4365)
   t89 = (v4366 * v3836)
   t90 = (v4390 * v4388)
   t91 = (v4388 * v4373)
   t92 = (v4396 + v4392)
   t93 = (v4410 + v4400)
   t94 = (v4943 >> 0x21)
   t95 = (v4992 & v4990)
   t96 = (v5863 ^ v5861)
   t97 = (v5865 * v5861)
   t98 = (v5876 >> 0x3c)
   t99 = (v5885 >> 0x20)
  t100 = (v5887 >> (zext<64>(extract<7:0>(v5878)) & 0x3f))
  t101 = (v5903 ^ v5901)
  t102 = (v5905 * v5901)
  t103 = (v5916 >> 0x3c)
  t104 = (v5925 >> 0x20)
  t105 = (v5927 >> (zext<64>(extract<7:0>(v5918)) & 0x3f))
  t106 = (v5894 ^ v5872)
  t107 = (v5941 * v5861)
  t108 = (v5934 ^ v5912)
  t109 = (v5952 * v5901)
  t110 = (v5948 ^ v5959)
  t111 = (v5970 ^ v5963)
  t112 = (v5981 ^ v5979)
  t113 = (v5983 * v5979)
  t114 = (v5994 >> 0x3c)
  t115 = (v6003 >> 0x20)
  t116 = (v6005 >> (zext<64>(extract<7:0>(v5996)) & 0x3f))
  t117 = (v6012 ^ v5990)
  t118 = (v6019 * v5979)
  t119 = (v6026 ^ v5959)
  t120 = (v6037 ^ v6030)
  t121 = (v6048 ^ v6046)
  t122 = (v6050 * v6046)
  t123 = (v6061 >> 0x3c)
  t124 = (v6070 >> 0x20)
  t125 = (v6072 >> (zext<64>(extract<7:0>(v6063)) & 0x3f))
  t126 = (v6039 | v5972)
  t127 = (v6079 ^ v6057)
  t128 = (v6093 * v6046)
  t129 = (v6100 ^ v5959)
  t130 = (v6111 ^ v6104)
  t131 = (v6113 | v6086)
  t132 = concat(0x0, ((v6182 == 1) ? 0x1 : 0x0))
  t133 = (v4483 ^ v6188)
  t134 = (v6190 * v6188)
  t135 = (v6201 >> 0x3c)
  t136 = (v6210 >> 0x20)
  t137 = (v6212 >> (zext<64>(extract<7:0>(v6203)) & 0x3f))
  t138 = zext<?>(v6226)
  t139 = (v6219 ^ v6197)
  t140 = (v6245 * v6188)
  t141 = (v6252 ^ v5959)
  t142 = (v6256 - v6263)
  t143 = (v6279 + v6271)
  t144 = (v6281 * v6227)
  t145 = (v6289 + v6263)
  t146 = (v6321 - v6293)
  t147 = (v6293 + v6344)
  t148 = -(v6361)
  t149 = (v6389 ^ v6385)
  t150 = (v6391 * v6385)
  t151 = (v6402 >> 0x3c)
  t152 = (v6411 >> 0x20)
  t153 = (v6413 >> (zext<64>(extract<7:0>(v6404)) & 0x3f))
  t154 = (v6427 + v6377)
  t155 = (v6420 ^ v6398)
  t156 = (v6437 * v6385)
  t157 = (v6450 ^ v6448)
  t158 = (v6452 * v6448)
  t159 = (v6463 >> 0x3c)
  t160 = (v6472 >> 0x20)
  t161 = (v6474 >> (zext<64>(extract<7:0>(v6465)) & 0x3f))
  t162 = (v6481 ^ v6459)
  t163 = (v6488 * v6448)
  t164 = (v6495 ^ v6444)
  t165 = (v6508 ^ v6506)
  t166 = (v6510 * v6506)
  t167 = (v6521 >> 0x3c)
  t168 = (v6530 >> 0x20)
  t169 = (v6532 >> (zext<64>(extract<7:0>(v6523)) & 0x3f))
  t170 = (v6546 ^ v6499)
  t171 = (v6539 ^ v6517)
  t172 = (v6555 * v6506)
  t173 = (v6562 ^ v6444)
  t174 = (v6573 ^ v6566)
  t175 = (v6575 | v6548)
  t176 = (v6591 ^ v6589)
  t177 = (v6593 * v6589)
  t178 = (v6604 >> 0x3c)
  t179 = (v6613 >> 0x20)
  t180 = (v6615 >> (zext<64>(extract<7:0>(v6606)) & 0x3f))
  t181 = (v6622 ^ v6600)
  t182 = (v6629 * v6589)
  t183 = (v6636 ^ v6444)
  t184 = (v6647 ^ v6640)
  t185 = (v6649 | v6582)
  t186 = concat(0x0, ((v6689 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v6695)
  t188 = (v6705 ^ v6703)
  t189 = (v6707 * v6703)
  t190 = (v6718 >> 0x3c)
  t191 = (v6727 >> 0x20)
  t192 = (v6729 >> (zext<64>(extract<7:0>(v6720)) & 0x3f))
  t193 = (v6736 ^ v6714)
  t194 = (v6743 * v6703)
  t195 = (v6750 ^ v6444)
  t196 = (v6772 - v6293)
  t197 = (v6774 - v6344)
  t198 = (v6790 - v6680)
  t199 = (v6806 + v6798)
  t200 = (v6293 + v4431)
  t201 = (v6816 + v6344)
  t202 = (v6832 + v6680)
  t203 = (v6848 + v6840)
  t204 = (v6808 * v6696)
  t205 = (v6850 + v6858)
  t206 = (v6883 * v6885)
  t207 = (v6891 | v6893)
  t208 = (v6902 * v6885)
  t209 = (v6910 * v6908)
  t210 = (v6912 + v6887)
  t211 = (v6904 * v6881)
  t212 = (v6928 * v6885)
  t213 = (v6962 + v6924)
  t214 = (v6916 + v6980)
  t215 = (v6924 - v6980)
  t216 = (v7000 * v6908)
  t217 = (v6930 + v6387)
  t218 = (v7006 + v6992)
  t219 = (v7002 + v6992)
  t220 = (v7036 + v7062)
  t221 = (v7052 - v7062)
  t222 = (v7074 * v6696)
  t223 = (v7093 + v7066)
  t224 = (v7120 - v7122)
  t225 = (v6696 | v7060)
  t226 = (v7124 * v7188)
  t227 = (v7206 + v7122)
  t228 = (v7250 | v7257)
  t229 = (v7259 | v7172)
  t230 = (v7266 * v7231)
  t231 = (v7287 + v7273)
  t232 = (v7303 * v7313)
  t233 = (v7375 | v6978)
  t234 = (v7392 + v7384)
  t235 = (v7377 * v7394)
  t236 = (v7384 - v7402)
  t237 = (v7414 + v7406)
  t238 = (v7440 - v7402)
  t239 = (v7432 + v7402)
  t240 = (v7462 * v7152)
  t241 = (v7470 + v7478)
  t242 = (v7492 * v6696)
  t243 = (v7496 + v7343)
  t244 = concat(extract<63:8>(v7737), 0x0)
  t245 = (v7827 * v7835)
  t246 = (v8021 * v8037)
  t247 = (v8029 + v8039)
  t248 = (v8073 * v8080)
  t249 = (v8086 - v8082)
  t250 = (v8080 - v8082)
  t251 = (v8109 - v8096)
  t252 = (v8119 * v8102)
  t253 = (v8133 + v3795)
  t254 = (v8143 * v8135)
  t255 = (v8145 + v8117)
  t256 = (v8149 + v8096)
  t257 = (v8157 + v8131)
  t258 = (v8193 - v8186)
  t259 = (v8203 + v8195)
  t260 = (v8205 * v7835)
  t261 = (v8215 + v8223)
  t262 = (v8255 - v8248)
  t263 = (v8265 + v8257)
  t264 = (v8267 * v7835)
  t265 = (v8277 + v8285)
  t266 = (v8312 * v7835)
  t267 = (v8376 * v8037)
  t268 = (v8386 + v8394)
  t269 = (v8433 * v6227)
  t270 = (v8427 - v8441)
  t271 = (v8453 + v8445)
  t272 = (v8445 - v8463)
  t273 = concat(extract<63:8>(v8467), 0x1)
  t274 = zext<?>(v8506)
  t275 = (v8527 - v8511)
  t276 = (v8529 - v8523)
  t277 = (v8547 + v8545)
  t278 = (v8549 * v8037)
  t279 = (v8575 + v8583)
  t280 = (v8614 + v8606)
  t281 = (v8606 - v8624)
  t282 = (v8636 + v8628)
  t283 = (v8638 * v8037)
  t284 = (v8650 + v8441)
  t285 = (v8658 + v8463)
  t286 = (v8674 + v8624)
  t287 = (v8682 + v8646)
  t288 = (v8698 + v8690)
  t289 = (v8700 + v6862)
  t290 = extract<63:56>(v2048)
  t291 = extract<55:48>(v2048)
  t292 = extract<47:40>(v2048)
  t293 = extract<39:32>(v2048)
  t294 = extract<31:24>(v2048)
  t295 = extract<23:16>(v2048)
  t296 = extract<15:8>(v2048)
  t297 = extract<63:56>(v2050)
  t298 = extract<55:48>(v2050)
  t299 = extract<47:40>(v2050)
  t300 = extract<39:32>(v2050)
  t301 = extract<31:24>(v2050)
  t302 = extract<23:16>(v2050)
  t303 = extract<15:8>(v2050)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2058)
  t312 = extract<55:48>(v2058)
  t313 = extract<47:40>(v2058)
  t314 = extract<39:32>(v2058)
  t315 = extract<31:24>(v2058)
  t316 = extract<23:16>(v2058)
  t317 = extract<15:8>(v2058)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2057)
  t347 = extract<55:48>(v2057)
  t348 = extract<47:40>(v2057)
  t349 = extract<39:32>(v2057)
  t350 = extract<31:24>(v2057)
  t351 = extract<23:16>(v2057)
  t352 = extract<15:8>(v2057)
  t353 = extract<63:56>(v2403)
  t354 = extract<55:48>(v2403)
  t355 = extract<47:40>(v2403)
  t356 = extract<39:32>(v2403)
  t357 = extract<31:24>(v2403)
  t358 = extract<23:16>(v2403)
  t359 = extract<15:8>(v2403)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2049)
  t368 = extract<55:48>(v2049)
  t369 = extract<47:40>(v2049)
  t370 = extract<39:32>(v2049)
  t371 = extract<31:24>(v2049)
  t372 = extract<23:16>(v2049)
  t373 = extract<15:8>(v2049)
  t374 = extract<31:0>(v3307)
  t375 = extract<63:56>(v3333)
  t376 = extract<55:48>(v3333)
  t377 = extract<47:40>(v3333)
  t378 = extract<39:32>(v3333)
  t379 = extract<31:24>(v3307)
  t380 = extract<23:16>(v3307)
  t381 = extract<15:8>(v3307)
  t382 = (v3328 & 0x7ffffff)
  t383 = extract<63:56>(v3399)
  t384 = extract<55:48>(v3399)
  t385 = extract<47:40>(v3399)
  t386 = extract<39:32>(v3399)
  t387 = extract<31:24>(v3398)
  t388 = extract<23:16>(v3398)
  t389 = extract<15:8>(v3398)
  t390 = -(v3388)
  t391 = extract<63:56>(v3307)
  t392 = extract<55:48>(v3307)
  t393 = extract<47:40>(v3307)
  t394 = extract<39:32>(v3307)
  t395 = extract<31:0>(v3516)
  t396 = extract<31:0>(v3421)
  t397 = (v3581 + extract<31:0>(v3461))
  t398 = (v3594 & 0x7ffffff)
  t399 = extract<31:24>(v3616)
  t400 = extract<23:16>(v3616)
  t401 = extract<15:8>(v3616)
  t402 = (v3640 & 0x7ffffff)
  t403 = -(v3649)
  t404 = extract<31:0>((v3461 + v3421))
  t405 = (v3674 & 0x7ffffff)
  t406 = (extract<31:0>(v3691) & extract<31:0>(v3461))
  t407 = (v3693 | extract<31:0>(v3672))
  t408 = (v3701 + v3523)
  t409 = extract<63:56>(v3795)
  t410 = extract<55:48>(v3795)
  t411 = extract<47:40>(v3795)
  t412 = extract<39:32>(v3795)
  t413 = extract<31:24>(v3795)
  t414 = extract<23:16>(v3795)
  t415 = extract<15:8>(v3795)
  t416 = extract<63:56>(v3865)
  t417 = extract<55:48>(v3865)
  t418 = extract<47:40>(v3865)
  t419 = extract<39:32>(v3865)
  t420 = extract<31:24>(v3865)
  t421 = extract<23:16>(v3865)
  t422 = extract<15:8>(v3865)
  t423 = extract<31:0>((v3878 + v3882))
  t424 = (v3884 & 0x7ffffff)
  t425 = (v3398 - v3887)
  t426 = extract<31:0>(v3461)
  t427 = (v3930 + extract<31:0>(v3897))
  t428 = (v3939 + extract<31:0>(v3919))
  t429 = (v3948 + v3921)
  t430 = (0x7ffffff & v3957)
  t431 = (v3616 - v3966)
  t432 = (extract<31:0>(v3897) + extract<31:0>(v3919))
  t433 = (v4012 & 0x7ffffff)
  t434 = (extract<31:0>(v4035) & extract<31:0>(v3919))
  t435 = (v4037 | extract<31:0>(v4010))
  t436 = (v4045 + extract<31:0>(v3988))
  t437 = (v4053 + v3709)
  t438 = (v4344 - v4351)
  t439 = (extract<31:0>(v4363) & extract<31:0>(v4293))
  t440 = extract<63:56>(v4373)
  t441 = extract<55:48>(v4373)
  t442 = extract<47:40>(v4373)
  t443 = extract<39:32>(v4373)
  t444 = extract<31:24>(v4373)
  t445 = extract<23:16>(v4373)
  t446 = extract<15:8>(v4373)
  t447 = extract<63:56>(v4412)
  t448 = extract<55:48>(v4412)
  t449 = extract<47:40>(v4412)
  t450 = extract<39:32>(v4412)
  t451 = extract<31:24>(v4412)
  t452 = extract<23:16>(v4412)
  t453 = extract<15:8>(v4412)
  t454 = extract<63:56>(v4444)
  t455 = extract<55:48>(v4444)
  t456 = extract<47:40>(v4444)
  t457 = extract<39:32>(v4444)
  t458 = extract<31:24>(v4444)
  t459 = extract<23:16>(v4444)
  t460 = extract<15:8>(v4444)
  t461 = extract<63:56>(v4457)
  t462 = extract<55:48>(v4457)
  t463 = extract<47:40>(v4457)
  t464 = extract<39:32>(v4457)
  t465 = extract<31:24>(v4457)
  t466 = extract<23:16>(v4457)
  t467 = extract<15:8>(v4457)
  t468 = extract<63:56>(v4470)
  t469 = extract<55:48>(v4470)
  t470 = extract<47:40>(v4470)
  t471 = extract<39:32>(v4470)
  t472 = extract<31:24>(v4470)
  t473 = extract<23:16>(v4470)
  t474 = extract<15:8>(v4470)
  t475 = extract<63:56>(v4485)
  t476 = extract<55:48>(v4485)
  t477 = extract<47:40>(v4485)
  t478 = extract<39:32>(v4485)
  t479 = extract<31:24>(v4485)
  t480 = extract<23:16>(v4485)
  t481 = extract<15:8>(v4485)
  t482 = extract<63:56>(v4498)
  t483 = extract<55:48>(v4498)
  t484 = extract<47:40>(v4498)
  t485 = extract<39:32>(v4498)
  t486 = extract<31:24>(v4498)
  t487 = extract<23:16>(v4498)
  t488 = extract<15:8>(v4498)
  t489 = extract<63:56>(v4511)
  t490 = extract<55:48>(v4511)
  t491 = extract<47:40>(v4511)
  t492 = extract<39:32>(v4511)
  t493 = extract<31:24>(v4511)
  t494 = extract<23:16>(v4511)
  t495 = extract<15:8>(v4511)
  t496 = extract<63:56>(v4528)
  t497 = extract<55:48>(v4528)
  t498 = extract<47:40>(v4528)
  t499 = extract<39:32>(v4528)
  t500 = extract<31:24>(v4528)
  t501 = extract<23:16>(v4528)
  t502 = extract<15:8>(v4528)
  t503 = (extract<31:0>(v6186) & 0x1)
  t504 = extract<63:56>(v6227)
  t505 = extract<55:48>(v6227)
  t506 = extract<47:40>(v6227)
  t507 = extract<39:32>(v6227)
  t508 = extract<31:24>(v6226)
  t509 = extract<23:16>(v6226)
  t510 = extract<15:8>(v6226)
  t511 = (extract<31:0>(v6693) & 0x1)
  t512 = extract<63:56>(v6754)
  t513 = extract<55:48>(v6754)
  t514 = extract<47:40>(v6754)
  t515 = extract<39:32>(v6754)
  t516 = extract<31:24>(v6754)
  t517 = extract<23:16>(v6754)
  t518 = extract<15:8>(v6754)
  t519 = extract<63:56>(v6862)
  t520 = extract<55:48>(v6862)
  t521 = extract<47:40>(v6862)
  t522 = extract<39:32>(v6862)
  t523 = extract<31:24>(v6862)
  t524 = extract<23:16>(v6862)
  t525 = extract<15:8>(v6862)
  t526 = extract<63:56>(v6696)
  t527 = extract<55:48>(v6696)
  t528 = extract<47:40>(v6696)
  t529 = extract<39:32>(v6696)
  t530 = extract<31:24>(v6695)
  t531 = extract<23:16>(v6695)
  t532 = extract<15:8>(v6695)
  t533 = extract<63:56>(v7097)
  t534 = extract<55:48>(v7097)
  t535 = extract<47:40>(v7097)
  t536 = extract<39:32>(v7097)
  t537 = extract<31:24>(v7097)
  t538 = extract<23:16>(v7097)
  t539 = extract<15:8>(v7097)
  t540 = extract<63:56>(v7152)
  t541 = extract<55:48>(v7152)
  t542 = extract<47:40>(v7152)
  t543 = extract<39:32>(v7152)
  t544 = extract<31:24>(v7152)
  t545 = extract<23:16>(v7152)
  t546 = extract<15:8>(v7152)
  t547 = extract<63:56>(v7188)
  t548 = extract<55:48>(v7188)
  t549 = extract<47:40>(v7188)
  t550 = extract<39:32>(v7188)
  t551 = extract<31:24>(v7188)
  t552 = extract<23:16>(v7188)
  t553 = extract<15:8>(v7188)
  t554 = extract<63:56>(v7210)
  t555 = extract<55:48>(v7210)
  t556 = extract<47:40>(v7210)
  t557 = extract<39:32>(v7210)
  t558 = extract<31:24>(v7210)
  t559 = extract<23:16>(v7210)
  t560 = extract<15:8>(v7210)
  t561 = extract<63:56>(v7711)
  t562 = extract<55:48>(v7711)
  t563 = extract<47:40>(v7711)
  t564 = extract<39:32>(v7711)
  t565 = extract<31:24>(v7711)
  t566 = extract<23:16>(v7711)
  t567 = extract<15:8>(v7711)
  t568 = extract<63:56>(v7724)
  t569 = extract<55:48>(v7724)
  t570 = extract<47:40>(v7724)
  t571 = extract<39:32>(v7724)
  t572 = extract<31:24>(v7724)
  t573 = extract<23:16>(v7724)
  t574 = extract<15:8>(v7724)
  t575 = extract<63:56>(v7737)
  t576 = extract<55:48>(v7737)
  t577 = extract<47:40>(v7737)
  t578 = extract<39:32>(v7737)
  t579 = extract<31:24>(v7737)
  t580 = extract<23:16>(v7737)
  t581 = extract<15:8>(v7737)
  t582 = extract<63:56>(v7295)
  t583 = extract<55:48>(v7295)
  t584 = extract<47:40>(v7295)
  t585 = extract<39:32>(v7295)
  t586 = extract<31:24>(v7295)
  t587 = extract<23:16>(v7295)
  t588 = extract<15:8>(v7295)
  t589 = extract<63:56>(v7482)
  t590 = extract<55:48>(v7482)
  t591 = extract<47:40>(v7482)
  t592 = extract<39:32>(v7482)
  t593 = extract<31:24>(v7482)
  t594 = extract<23:16>(v7482)
  t595 = extract<15:8>(v7482)
  t596 = extract<63:56>(v7500)
  t597 = extract<55:48>(v7500)
  t598 = extract<47:40>(v7500)
  t599 = extract<39:32>(v7500)
  t600 = extract<31:24>(v7500)
  t601 = extract<23:16>(v7500)
  t602 = extract<15:8>(v7500)
  t603 = extract<63:56>(v7841)
  t604 = extract<55:48>(v7841)
  t605 = extract<47:40>(v7841)
  t606 = extract<39:32>(v7841)
  t607 = extract<31:24>(v7841)
  t608 = extract<23:16>(v7841)
  t609 = extract<15:8>(v7841)
  t610 = extract<63:56>(v8043)
  t611 = extract<55:48>(v8043)
  t612 = extract<47:40>(v8043)
  t613 = extract<39:32>(v8043)
  t614 = extract<31:24>(v8043)
  t615 = extract<23:16>(v8043)
  t616 = extract<15:8>(v8043)
  t617 = extract<63:56>(v8165)
  t618 = extract<55:48>(v8165)
  t619 = extract<47:40>(v8165)
  t620 = extract<39:32>(v8165)
  t621 = extract<31:24>(v8165)
  t622 = extract<23:16>(v8165)
  t623 = extract<15:8>(v8165)
  t624 = extract<63:56>(v8227)
  t625 = extract<55:48>(v8227)
  t626 = extract<47:40>(v8227)
  t627 = extract<39:32>(v8227)
  t628 = extract<31:24>(v8227)
  t629 = extract<23:16>(v8227)
  t630 = extract<15:8>(v8227)
  t631 = extract<63:56>(v8289)
  t632 = extract<55:48>(v8289)
  t633 = extract<47:40>(v8289)
  t634 = extract<39:32>(v8289)
  t635 = extract<31:24>(v8289)
  t636 = extract<23:16>(v8289)
  t637 = extract<15:8>(v8289)
  t638 = extract<63:56>(v8324)
  t639 = extract<55:48>(v8324)
  t640 = extract<47:40>(v8324)
  t641 = extract<39:32>(v8324)
  t642 = extract<31:24>(v8324)
  t643 = extract<23:16>(v8324)
  t644 = extract<15:8>(v8324)
  t645 = extract<63:56>(v8398)
  t646 = extract<55:48>(v8398)
  t647 = extract<47:40>(v8398)
  t648 = extract<39:32>(v8398)
  t649 = extract<31:24>(v8398)
  t650 = extract<23:16>(v8398)
  t651 = extract<15:8>(v8398)
  t652 = extract<31:0>(v8499)
  t653 = extract<63:56>(v8587)
  t654 = extract<55:48>(v8587)
  t655 = extract<47:40>(v8587)
  t656 = extract<39:32>(v8587)
  t657 = extract<31:24>(v8587)
  t658 = extract<23:16>(v8587)
  t659 = extract<15:8>(v8587)
  t660 = extract<7:0>(v8776)
  t661 = (0x2 * extract<7:0>(v8776))
  t662 = (0x3 * extract<7:0>(v8776))
  t663 = (0x4 * extract<7:0>(v8776))
  t664 = (0x5 * extract<7:0>(v8776))
  t665 = (0x6 * extract<7:0>(v8776))
  t666 = (0x7 * extract<7:0>(v8776))
  t667 = (0x8 * extract<7:0>(v8776))
  t668 = (0x9 * extract<7:0>(v8776))
  t669 = (0xa * extract<7:0>(v8776))
  t670 = (0xb * extract<7:0>(v8776))
  t671 = (0xc * extract<7:0>(v8776))
  t672 = (0xd * extract<7:0>(v8776))
  t673 = (0xe * extract<7:0>(v8776))
  t674 = (0xf * extract<7:0>(v8776))
  t675 = (0x10 * extract<7:0>(v8776))
  t676 = (0x11 * extract<7:0>(v8776))
  t677 = (0x12 * extract<7:0>(v8776))
  t678 = (0x13 * extract<7:0>(v8776))
  t679 = (0x14 * extract<7:0>(v8776))
  t680 = (0x15 * extract<7:0>(v8776))
  t681 = (0x16 * extract<7:0>(v8776))
  t682 = (0x17 * extract<7:0>(v8776))
  t683 = (0x18 * extract<7:0>(v8776))
  t684 = (0x19 * extract<7:0>(v8776))
  t685 = (0x1a * extract<7:0>(v8776))
  t686 = (0x1b * extract<7:0>(v8776))
  t687 = (0x1c * extract<7:0>(v8776))
  t688 = (0x1d * extract<7:0>(v8776))
  t689 = (0x1e * extract<7:0>(v8776))
  t690 = (0x1f * extract<7:0>(v8776))
  t691 = (0x20 * extract<7:0>(v8776))
  t692 = (0x21 * extract<7:0>(v8776))
  t693 = (0x22 * extract<7:0>(v8776))
  t694 = (0x23 * extract<7:0>(v8776))
  t695 = (0x24 * extract<7:0>(v8776))
  t696 = (0x25 * extract<7:0>(v8776))
  t697 = (0x26 * extract<7:0>(v8776))
  t698 = (0x27 * extract<7:0>(v8776))
  t699 = (0x28 * extract<7:0>(v8776))
  t700 = (0x29 * extract<7:0>(v8776))
  t701 = (0x2a * extract<7:0>(v8776))
  t702 = (0x2b * extract<7:0>(v8776))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14201bd16: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14100aa0a: mov rbp, rsp
    rbp = v2770;

    // 0x14100aa14: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14100aa1c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14100aa24: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14100aa3b: mov r8, rcx
    r8 = v2794;

    // 0x14100aa41: mov rdx, rax
    rdx = v2811;

    // 0x14100aa4b: mov rcx, r11
    rcx = v2820;

    // 0x14100aa69: mov rbx, rdx
    rbx = v2818;

    // 0x14100aa83: mov rdi, rsi
    rdi = v2895;

    // 0x14100aac3: mov r15, rdx
    r15 = v2981;

    // 0x14100aac6: mov r10, rdx
    r10 = v2981;

    // 0x14100aad3: sub rax, rcx
    rax = v3006;

    // 0x14100aad9: mov r15, r9
    r15 = v2792;

    // 0x14100aae3: add r14, rcx
    r14 = v3022;

    // 0x14100aae6: mov rcx, rsi
    rcx = v2968;

    // 0x14100aae9: or rcx, rdi
    rcx = v2897;

    // 0x14100aaec: imul rax, rcx
    rax = v3014;

    // 0x14100ab04: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14100ab35: sub rdi, rax
    rdi = v3148;

    // 0x14100ab38: imul rdi, rcx
    rdi = v3156;

    // 0x14100ab3f: add rsi, rax
    rsi = v3168;

    // 0x14100ab42: mov r9, r8
    r9 = v2809;

    // 0x14100ab4c: mov rcx, r8
    rcx = v2809;

    // 0x14100ab5d: mov rax, rcx
    rax = v3199;

    // 0x14100ab63: mov r8, rax
    r8 = v3210;

    // 0x14100aba9: mov rsi, rdx
    rsi = v3285;

    // 0x14100abac: add rax, r8
    rax = v3215;

    // 0x14100abb1: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14100abb9: mov r11, r12
    r11 = v2673;

    // 0x14100abc2: lea edi, [rax + rdx]
    rdi = t1;

    // 0x14100abc5: mov ebx, edi
    rbx = t1;

    // 0x14100abc7: sub edi, ecx
    rdi = t1;

    // 0x14100abcd: mov rcx, rdx
    rcx = v3307;

    // 0x14100abd0: shr rcx, 0x1a
    rcx = t2;

    // 0x14100abd4: mov r10, rax
    r10 = v3291;

    // 0x14100abe9: and ebx, r9d
    rbx = t3;

    // 0x14100abec: mov r8d, edi
    r8 = t1;

    // 0x14100abef: and r8d, r9d
    r8 = t4;

    // 0x14100abf2: mov r13, r8
    r13 = v3399;

    // 0x14100abf9: mov r12, rdx
    r12 = v3307;

    // 0x14100abfc: shr r12, 0x1b
    r12 = t5;

    // 0x14100ac00: mov r8, rax
    r8 = v3291;

    // 0x14100ac12: seta r15b
    r15 = t6;

    // 0x14100ac20: mov rcx, rax
    rcx = v3291;

    // 0x14100ac33: mov rcx, rdx
    rcx = v3307;

    // 0x14100ac36: shr rcx, 0x36
    rcx = t7;

    // 0x14100ac3a: add esi, ecx
    rsi = t8;

    // 0x14100ac3c: mov rcx, rdx
    rcx = v3307;

    // 0x14100ac3f: shr rcx, 0x35
    rcx = t9;

    // 0x14100ac49: sub esi, ecx
    rsi = t8;

    // 0x14100ac53: lea eax, [r8 + r12]
    rax = t10;

    // 0x14100ac57: mov r13d, eax
    r13 = t10;

    // 0x14100ac5a: sub r13d, r10d
    r13 = t10;

    // 0x14100ac5d: add r13d, r15d
    r13 = t11;

    // 0x14100ac64: mov ecx, r13d
    rcx = t11;

    // 0x14100ac67: and ecx, r9d
    rcx = t12;

    // 0x14100ac6a: mov r11d, ecx
    r11 = t12;

    // 0x14100ac70: shl r13, 0x1b
    r13 = t13;

    // 0x14100ac74: add eax, r15d
    rax = t14;

    // 0x14100ac77: and eax, r9d
    rax = t15;

    // 0x14100ac7e: seta cl
    rcx = t16;

    // 0x14100ac81: lea edx, [r15 + r12]
    rdx = t17;

    // 0x14100ac8d: sete dil
    rdi = t18;

    // 0x14100ac91: and edi, r15d
    rdi = t19;

    // 0x14100ac94: or edi, ecx
    rdi = t20;

    // 0x14100ac96: add edi, esi
    rdi = t21;

    // 0x14100acb0: sub edi, eax
    rdi = t21;

    // 0x14100acb2: mov r11, qword ptr [rbp - 0x30]
    r11 = v3399;

    // 0x14100acb6: lea rcx, [r11 + r13]
    rcx = t22;

    // 0x14100acba: mov rax, rdi
    rax = v3765;

    // 0x14100acbd: shl rax, 0x36
    rax = t23;

    // 0x14100accb: and rcx, rdx
    rcx = t24;

    // 0x14100acce: or rcx, rax
    rcx = t25;

    // 0x14100acdb: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2796;

    // 0x14100ace2: sub rax, rcx
    rax = t26;

    // 0x14100ace5: mov rbx, rcx
    rbx = v3795;

    // 0x14100acf9: add r13, rax
    r13 = t27;

    // 0x14100ad16: mov rax, qword ptr [rbp - 0x78]
    rax = v3309;

    // 0x14100ad1a: mov rax, qword ptr [rax + 0x150]
    rax = v2403;

    // 0x14100ad28: imul rsi, rax
    rsi = t28;

    // 0x14100ad2c: mov rax, qword ptr [rbp - 0x38]
    rax = v3333;

    // 0x14100ad30: lea edx, [rsi + rax]
    rdx = t29;

    // 0x14100ad33: and edx, r9d
    rdx = t30;

    // 0x14100ad36: mov rcx, rsi
    rcx = v3878;

    // 0x14100ad39: shr rcx, 0x1b
    rcx = t31;

    // 0x14100ad43: seta r14b
    r14 = t32;

    // 0x14100ad47: sub r12d, r10d
    r12 = t33;

    // 0x14100ad4a: add r8d, r15d
    r8 = t34;

    // 0x14100ad4d: add r8d, ecx
    r8 = t35;

    // 0x14100ad50: add r8d, r14d
    r8 = t36;

    // 0x14100ad53: add r8d, r12d
    r8 = t37;

    // 0x14100ad56: and r9d, r8d
    r9 = t38;

    // 0x14100ad59: shl r8, 0x1b
    r8 = t39;

    // 0x14100ad5d: or rdx, r8
    rdx = t40;

    // 0x14100ad60: shr rsi, 0x36
    rsi = t41;

    // 0x14100ad6a: seta al
    rax = t42;

    // 0x14100ad6d: add ecx, r14d
    rcx = t43;

    // 0x14100ad79: sete r8b
    r8 = t44;

    // 0x14100ad7d: and r8d, r14d
    r8 = t45;

    // 0x14100ad80: or r8d, eax
    r8 = t46;

    // 0x14100ad83: add r8d, esi
    r8 = t47;

    // 0x14100ad86: add r8d, edi
    r8 = t48;

    // 0x14100ad93: and rdx, rax
    rdx = t49;

    // 0x14100ad96: shl r8, 0x36
    r8 = t50;

    // 0x14100ad9a: or rdx, r8
    rdx = t51;

    // 0x14100ada7: mov rdi, rdx
    rdi = v4087;

    // 0x14100adaa: xor rdi, rsi
    rdi = t52;

    // 0x14100adad: imul rdi, rsi
    rdi = t53;

    // 0x14100adb1: mov rcx, rdi
    rcx = v4105;

    // 0x14100adb4: shr rcx, 0x3c
    rcx = t54;

    // 0x14100adb8: mov rax, rdi
    rax = v4105;

    // 0x14100adbb: shr rax, 0x20
    rax = t55;

    // 0x14100adbf: shr rax, cl
    rax = t56;

    // 0x14100adc2: xor rax, rdi
    rax = t57;

    // 0x14100adc5: imul rax, rsi
    rax = t58;

    // 0x14100add3: mov r8, rdx
    r8 = v4087;

    // 0x14100add6: xor r8, rdi
    r8 = t59;

    // 0x14100add9: imul r8, rdi
    r8 = t60;

    // 0x14100addd: mov rcx, r8
    rcx = v4156;

    // 0x14100ade0: shr rcx, 0x3c
    rcx = t61;

    // 0x14100ade4: mov rsi, r8
    rsi = v4156;

    // 0x14100ade7: shr rsi, 0x20
    rsi = t62;

    // 0x14100adeb: shr rsi, cl
    rsi = t63;

    // 0x14100adee: xor rsi, r8
    rsi = t64;

    // 0x14100adf1: imul rsi, rdi
    rsi = t65;

    // 0x14100adf5: xor rsi, rax
    rsi = t66;

    // 0x14100ae02: mov r8, rdx
    r8 = v4087;

    // 0x14100ae05: xor r8, rdi
    r8 = t67;

    // 0x14100ae08: imul r8, rdi
    r8 = t68;

    // 0x14100ae0c: mov rcx, r8
    rcx = v4214;

    // 0x14100ae0f: shr rcx, 0x3c
    rcx = t69;

    // 0x14100ae13: mov r9, r8
    r9 = v4214;

    // 0x14100ae16: shr r9, 0x20
    r9 = t70;

    // 0x14100ae1a: shr r9, cl
    r9 = t71;

    // 0x14100ae27: xor rcx, rsi
    rcx = t72;

    // 0x14100ae2a: xor r9, r8
    r9 = t73;

    // 0x14100ae2d: imul r9, rdi
    r9 = t74;

    // 0x14100ae31: xor r9, rax
    r9 = t75;

    // 0x14100ae3e: xor rdi, r9
    rdi = t76;

    // 0x14100ae43: or rdi, rcx
    rdi = t77;

    // 0x14100ae46: sete sil
    rsi = t78;

    // 0x14100ae54: xor rdx, rdi
    rdx = t79;

    // 0x14100ae57: imul rdx, rdi
    rdx = t80;

    // 0x14100ae5b: mov rcx, rdx
    rcx = v4304;

    // 0x14100ae5e: shr rcx, 0x3c
    rcx = t81;

    // 0x14100ae62: mov r8, rdx
    r8 = v4304;

    // 0x14100ae65: shr r8, 0x20
    r8 = t82;

    // 0x14100ae69: shr r8, cl
    r8 = t83;

    // 0x14100ae6c: xor r8, rdx
    r8 = t84;

    // 0x14100ae6f: imul r8, rdi
    r8 = t85;

    // 0x14100ae73: xor r8, rax
    r8 = t86;

    // 0x14100ae88: sete cl
    rcx = t87;

    // 0x14100ae8b: and ecx, esi
    rcx = t88;

    // 0x14100ae8d: imul rcx, r13
    rcx = t89;

    // 0x14100aea2: mov rax, rbx
    rax = v3821;

    // 0x14100aea5: imul rax, rdx
    rax = t90;

    // 0x14100aea9: imul rdx, rcx
    rdx = t91;

    // 0x14100aead: add rdx, rax
    rdx = t92;

    // 0x14100aeb0: mov rax, qword ptr [rbp - 0x78]
    rax = v3309;

    // 0x14100aeb4: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14100aebb: add rcx, rdx
    rcx = t93;

    // 0x14100aec5: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14100aecc: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14100aed4: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14100aedc: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x14100aee7: mov rbx, qword ptr [rax + 0x88]
    rbx = v2058;

    // 0x14100aeee: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x14100aefc: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14100af0a: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14100af22: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3064;

    // 0x14100af26: add rdx, qword ptr [rax + rcx]
    rdx = v4400;

    // 0x14100af3b: mov r14, qword ptr [rbp - 0x70]
    r14 = v2796;

    // 0x14100af6a: mov r8, rdx
    r8 = v4605;

    // 0x14100af71: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2987;

    // 0x14100af92: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3105;

    // 0x14100afa6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3092;

    // 0x14100afad: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x14100afba: mov r9, qword ptr [rbp - 0x10]
    r9 = v2818;

    // 0x14100afc5: add rdi, rsi
    rdi = v4695;

    // 0x14100afc8: mov rdx, rax
    rdx = v4632;

    // 0x14100afcb: imul rdx, r8
    rdx = v4711;

    // 0x14100afe8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2927;

    // 0x14100afec: imul rsi, r10
    rsi = v4727;

    // 0x14100aff6: mov r8, qword ptr [rbp - 0x28]
    r8 = v2895;

    // 0x14100affa: imul rax, r8
    rax = v4765;

    // 0x14100b00e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2824;

    // 0x14100b022: mov rsi, rcx
    rsi = v4671;

    // 0x14100b043: add rdi, rdx
    rdi = v4846;

    // 0x14100b056: imul rdi, r10
    rdi = v4858;

    // 0x14100b074: mov rsi, rcx
    rsi = v4916;

    // 0x14100b077: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2809;

    // 0x14100b07e: mov rax, rcx
    rax = v4926;

    // 0x14100b085: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3307;

    // 0x14100b090: mov rdi, rdx
    rdi = v4937;

    // 0x14100b093: mov r9, rdx
    r9 = v4937;

    // 0x14100b096: shr rdi, 0x21
    rdi = t94;

    // 0x14100b09e: add rdi, rax
    rdi = v4939;

    // 0x14100b0a1: imul rsi, r8
    rsi = v4924;

    // 0x14100b0c3: mov rax, r9
    rax = v4945;

    // 0x14100b0c6: and rax, rdx
    rax = t95;

    // 0x14100b0cf: mov r8, rdi
    r8 = v4958;

    // 0x14100b0da: add r8, rax
    r8 = v5008;

    // 0x14100b10c: mov r15, r8
    r15 = v5029;

    // 0x14100b113: mov r10, r8
    r10 = v5029;

    // 0x14100b186: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3217;

    // 0x14100b1d1: or rdi, rax
    rdi = v5365;

    // 0x14100b1e2: mov rax, rdi
    rax = v5381;

    // 0x14100b202: mov r13, qword ptr [rbp - 0x28]
    r13 = v2895;

    // 0x14100b206: imul rcx, r13
    rcx = v5419;

    // 0x14100b21e: mov rdx, r8
    rdx = v5313;

    // 0x14100b221: xor rdx, rax
    rdx = v5462;

    // 0x14100b228: mov rcx, rdx
    rcx = v5473;

    // 0x14100b22f: mov rsi, rdx
    rsi = v5473;

    // 0x14100b23c: mov r9, rsi
    r9 = v5502;

    // 0x14100b249: mov rdi, r8
    rdi = v5313;

    // 0x14100b24c: xor rdi, rsi
    rdi = v5511;

    // 0x14100b253: mov rcx, rdi
    rcx = v5522;

    // 0x14100b25a: mov rdx, rdi
    rdx = v5522;

    // 0x14100b279: mov rsi, r8
    rsi = v5313;

    // 0x14100b27c: mov r10, r8
    r10 = v5313;

    // 0x14100b27f: xor rsi, rax
    rsi = v5566;

    // 0x14100b286: mov rcx, rsi
    rcx = v5579;

    // 0x14100b28d: mov r8, rsi
    r8 = v5579;

    // 0x14100b2d3: mov r8, r10
    r8 = v5570;

    // 0x14100b2da: xor r8, rsi
    r8 = v5667;

    // 0x14100b2e1: mov rcx, r8
    rcx = v5689;

    // 0x14100b2e8: mov r9, r8
    r9 = v5689;

    // 0x14100b320: mov r8, r10
    r8 = v5570;

    // 0x14100b323: xor r8, rdi
    r8 = v5765;

    // 0x14100b32a: mov rcx, r8
    rcx = v5776;

    // 0x14100b331: mov r9, r8
    r9 = v5776;

    // 0x14100b360: mov r11, rcx
    r11 = v5841;

    // 0x14100b374: mov r8, rbx
    r8 = v4483;

    // 0x14100b377: xor r8, rsi
    r8 = t96;

    // 0x14100b37a: imul r8, rsi
    r8 = t97;

    // 0x14100b37e: mov rcx, r8
    rcx = v5872;

    // 0x14100b381: shr rcx, 0x3c
    rcx = t98;

    // 0x14100b385: mov rdi, r8
    rdi = v5872;

    // 0x14100b388: shr rdi, 0x20
    rdi = t99;

    // 0x14100b38c: shr rdi, cl
    rdi = t100;

    // 0x14100b399: mov r10, rbx
    r10 = v4483;

    // 0x14100b39c: xor r10, r9
    r10 = t101;

    // 0x14100b39f: imul r10, r9
    r10 = t102;

    // 0x14100b3a3: mov rcx, r10
    rcx = v5912;

    // 0x14100b3a6: shr rcx, 0x3c
    rcx = t103;

    // 0x14100b3aa: mov rdx, r10
    rdx = v5912;

    // 0x14100b3ad: shr rdx, 0x20
    rdx = t104;

    // 0x14100b3b1: shr rdx, cl
    rdx = t105;

    // 0x14100b3b4: xor rdi, r8
    rdi = t106;

    // 0x14100b3b7: imul rdi, rsi
    rdi = t107;

    // 0x14100b3bb: xor rdx, r10
    rdx = t108;

    // 0x14100b3be: imul rdx, r9
    rdx = t109;

    // 0x14100b3c2: xor rdi, rdx
    rdi = t110;

    // 0x14100b3cf: xor rsi, rdi
    rsi = t111;

    // 0x14100b3dc: mov r8, rbx
    r8 = v4483;

    // 0x14100b3df: xor r8, rdi
    r8 = t112;

    // 0x14100b3e2: imul r8, rdi
    r8 = t113;

    // 0x14100b3e6: mov rcx, r8
    rcx = v5990;

    // 0x14100b3e9: shr rcx, 0x3c
    rcx = t114;

    // 0x14100b3ed: mov r9, r8
    r9 = v5990;

    // 0x14100b3f0: shr r9, 0x20
    r9 = t115;

    // 0x14100b3f4: shr r9, cl
    r9 = t116;

    // 0x14100b3f7: xor r9, r8
    r9 = t117;

    // 0x14100b3fa: imul r9, rdi
    r9 = t118;

    // 0x14100b3fe: xor r9, rdx
    r9 = t119;

    // 0x14100b40b: xor rdi, r9
    rdi = t120;

    // 0x14100b418: mov r9, rbx
    r9 = v4483;

    // 0x14100b41b: xor r9, r8
    r9 = t121;

    // 0x14100b41e: imul r9, r8
    r9 = t122;

    // 0x14100b422: mov rcx, r9
    rcx = v6057;

    // 0x14100b425: shr rcx, 0x3c
    rcx = t123;

    // 0x14100b429: mov r10, r9
    r10 = v6057;

    // 0x14100b42c: shr r10, 0x20
    r10 = t124;

    // 0x14100b430: shr r10, cl
    r10 = t125;

    // 0x14100b433: or rdi, rsi
    rdi = t126;

    // 0x14100b436: xor r10, r9
    r10 = t127;

    // 0x14100b439: imul r10, r8
    r10 = t128;

    // 0x14100b43d: xor r10, rdx
    r10 = t129;

    // 0x14100b44a: xor rcx, r10
    rcx = t130;

    // 0x14100b451: mov r15, qword ptr [rbp - 0x70]
    r15 = v2796;

    // 0x14100b458: mov r10, qword ptr [rbp - 0x40]
    r10 = v4605;

    // 0x14100b46d: sub rsi, rax
    rsi = v6148;

    // 0x14100b477: imul rsi, r8
    rsi = v6158;

    // 0x14100b47e: or rcx, rdi
    rcx = t131;

    // 0x14100b481: sete r8b
    r8 = t132;

    // 0x14100b485: mov r9, r8
    r9 = v6184;

    // 0x14100b492: xor rbx, rdi
    rbx = t133;

    // 0x14100b495: imul rbx, rdi
    rbx = t134;

    // 0x14100b499: mov rcx, rbx
    rcx = v6197;

    // 0x14100b49c: shr rcx, 0x3c
    rcx = t135;

    // 0x14100b4a0: mov r8, rbx
    r8 = v6197;

    // 0x14100b4a3: shr r8, 0x20
    r8 = t136;

    // 0x14100b4a7: shr r8, cl
    r8 = t137;

    // 0x14100b4aa: and r9d, r10d
    r9 = t138;

    // 0x14100b4b1: xor r8, rbx
    r8 = t139;

    // 0x14100b4b4: imul r8, rdi
    r8 = t140;

    // 0x14100b4b8: xor r8, rdx
    r8 = t141;

    // 0x14100b4bb: add rsi, rax
    rsi = v6166;

    // 0x14100b4be: sub r8, rsi
    r8 = t142;

    // 0x14100b4cb: add rdx, r8
    rdx = t143;

    // 0x14100b4ce: imul rdx, r9
    rdx = t144;

    // 0x14100b4d2: add rdx, rsi
    rdx = t145;

    // 0x14100b4d8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2927;

    // 0x14100b4df: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2818;

    // 0x14100b4f0: sub r10, rdx
    r10 = t146;

    // 0x14100b4fa: imul r10, rax
    r10 = v6323;

    // 0x14100b508: lea rsi, [rdx + r10]
    rsi = t147;

    // 0x14100b50c: neg rsi
    rsi = t148;

    // 0x14100b50f: mov r11, rsi
    r11 = v6363;

    // 0x14100b516: sub rsi, r11
    rsi = v6363;

    // 0x14100b523: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4470;

    // 0x14100b52a: mov r8, r12
    r8 = v6387;

    // 0x14100b52d: xor r8, rdi
    r8 = t149;

    // 0x14100b530: imul r8, rdi
    r8 = t150;

    // 0x14100b534: mov rcx, r8
    rcx = v6398;

    // 0x14100b537: shr rcx, 0x3c
    rcx = t151;

    // 0x14100b53b: mov r14, r8
    r14 = v6398;

    // 0x14100b53e: shr r14, 0x20
    r14 = t152;

    // 0x14100b542: shr r14, cl
    r14 = t153;

    // 0x14100b54f: add rax, rsi
    rax = t154;

    // 0x14100b552: xor r14, r8
    r14 = t155;

    // 0x14100b555: imul r14, rdi
    r14 = t156;

    // 0x14100b563: mov r8, r12
    r8 = v6387;

    // 0x14100b566: xor r8, rdi
    r8 = t157;

    // 0x14100b569: imul r8, rdi
    r8 = t158;

    // 0x14100b56d: mov rcx, r8
    rcx = v6459;

    // 0x14100b570: shr rcx, 0x3c
    rcx = t159;

    // 0x14100b574: mov rsi, r8
    rsi = v6459;

    // 0x14100b577: shr rsi, 0x20
    rsi = t160;

    // 0x14100b57b: shr rsi, cl
    rsi = t161;

    // 0x14100b57e: xor rsi, r8
    rsi = t162;

    // 0x14100b581: imul rsi, rdi
    rsi = t163;

    // 0x14100b585: xor rsi, r14
    rsi = t164;

    // 0x14100b592: mov r8, r12
    r8 = v6387;

    // 0x14100b595: xor r8, rdi
    r8 = t165;

    // 0x14100b598: imul r8, rdi
    r8 = t166;

    // 0x14100b59c: mov rcx, r8
    rcx = v6517;

    // 0x14100b59f: shr rcx, 0x3c
    rcx = t167;

    // 0x14100b5a3: mov r9, r8
    r9 = v6517;

    // 0x14100b5a6: shr r9, 0x20
    r9 = t168;

    // 0x14100b5aa: shr r9, cl
    r9 = t169;

    // 0x14100b5b7: xor rcx, rsi
    rcx = t170;

    // 0x14100b5ba: xor r9, r8
    r9 = t171;

    // 0x14100b5bd: imul r9, rdi
    r9 = t172;

    // 0x14100b5c1: xor r9, r14
    r9 = t173;

    // 0x14100b5ce: xor rsi, r9
    rsi = t174;

    // 0x14100b5d1: or rsi, rcx
    rsi = t175;

    // 0x14100b5de: mov r8, r12
    r8 = v6387;

    // 0x14100b5e1: xor r8, rdi
    r8 = t176;

    // 0x14100b5e4: imul r8, rdi
    r8 = t177;

    // 0x14100b5e8: mov rcx, r8
    rcx = v6600;

    // 0x14100b5eb: shr rcx, 0x3c
    rcx = t178;

    // 0x14100b5ef: mov r9, r8
    r9 = v6600;

    // 0x14100b5f2: shr r9, 0x20
    r9 = t179;

    // 0x14100b5f6: shr r9, cl
    r9 = t180;

    // 0x14100b5f9: xor r9, r8
    r9 = t181;

    // 0x14100b5fc: imul r9, rdi
    r9 = t182;

    // 0x14100b600: xor r9, r14
    r9 = t183;

    // 0x14100b60d: xor rcx, r9
    rcx = t184;

    // 0x14100b610: mov rdi, r13
    rdi = v5437;

    // 0x14100b620: imul rax, r8
    rax = v6429;

    // 0x14100b624: or rcx, rsi
    rcx = t185;

    // 0x14100b62d: sete r13b
    r13 = t186;

    // 0x14100b631: and r13d, edi
    r13 = t187;

    // 0x14100b63e: mov rdi, r12
    rdi = v6387;

    // 0x14100b641: xor rdi, rsi
    rdi = t188;

    // 0x14100b644: imul rdi, rsi
    rdi = t189;

    // 0x14100b648: mov rcx, rdi
    rcx = v6714;

    // 0x14100b64b: shr rcx, 0x3c
    rcx = t190;

    // 0x14100b64f: mov r8, rdi
    r8 = v6714;

    // 0x14100b652: shr r8, 0x20
    r8 = t191;

    // 0x14100b656: shr r8, cl
    r8 = t192;

    // 0x14100b659: xor r8, rdi
    r8 = t193;

    // 0x14100b65c: imul r8, rsi
    r8 = t194;

    // 0x14100b660: xor r8, r14
    r8 = t195;

    // 0x14100b66a: mov rcx, r8
    rcx = v6754;

    // 0x14100b66d: sub rcx, rdx
    rcx = t196;

    // 0x14100b670: sub rcx, r10
    rcx = t197;

    // 0x14100b673: sub rcx, r11
    rcx = v6782;

    // 0x14100b676: sub rcx, rax
    rcx = t198;

    // 0x14100b683: add rsi, rcx
    rsi = t199;

    // 0x14100b686: add rdx, qword ptr [rbp - 0x68]
    rdx = t200;

    // 0x14100b68a: add rdx, r10
    rdx = t201;

    // 0x14100b68d: add rdx, r11
    rdx = v6824;

    // 0x14100b690: add rdx, rax
    rdx = t202;

    // 0x14100b69d: add rax, rdx
    rax = t203;

    // 0x14100b6a0: imul rsi, r13
    rsi = t204;

    // 0x14100b6a4: add rax, rsi
    rax = t205;

    // 0x14100b6b9: mov r9, qword ptr [rbp - 0x30]
    r9 = v4444;

    // 0x14100b6bd: imul rsi, r9
    rsi = t206;

    // 0x14100b6c1: mov r11, qword ptr [rbp - 0x20]
    r11 = v6227;

    // 0x14100b6c5: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6130;

    // 0x14100b6c9: or r11, rbx
    r11 = t207;

    // 0x14100b6cc: mov rdx, r11
    rdx = v6895;

    // 0x14100b6cf: imul rdx, r9
    rdx = t208;

    // 0x14100b6dd: mov rax, rdx
    rax = v6904;

    // 0x14100b6e0: imul rax, r10
    rax = t209;

    // 0x14100b6e4: add rax, rsi
    rax = t210;

    // 0x14100b6e7: imul rdx, rcx
    rdx = t211;

    // 0x14100b6ef: imul rdi, r9
    rdi = t212;

    // 0x14100b6f3: mov r8, r15
    r8 = v6124;

    // 0x14100b6ff: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5298;

    // 0x14100b706: add rsi, rdi
    rsi = v6930;

    // 0x14100b709: add rsi, rdx
    rsi = t213;

    // 0x14100b70c: mov r14, qword ptr [rbp - 0x10]
    r14 = v6331;

    // 0x14100b710: imul rsi, r14
    rsi = v6970;

    // 0x14100b714: add rax, rsi
    rax = t214;

    // 0x14100b717: sub rdx, rsi
    rdx = t215;

    // 0x14100b71a: mov rcx, r9
    rcx = v6885;

    // 0x14100b71d: imul rcx, r10
    rcx = t216;

    // 0x14100b721: add rdi, r12
    rdi = t217;

    // 0x14100b724: add rdi, rdx
    rdi = t218;

    // 0x14100b727: add rcx, rdx
    rcx = t219;

    // 0x14100b72a: mov r10, qword ptr [rbp - 0x90]
    r10 = v6348;

    // 0x14100b735: add rax, rdx
    rax = v6984;

    // 0x14100b738: sub rdi, rdx
    rdi = v7014;

    // 0x14100b73b: sub rcx, rdx
    rcx = v7022;

    // 0x14100b73e: mov r15, qword ptr [rbp - 0x18]
    r15 = v6667;

    // 0x14100b742: imul rdi, r15
    rdi = v7044;

    // 0x14100b746: add rax, rdi
    rax = t220;

    // 0x14100b749: sub rcx, rdi
    rcx = t221;

    // 0x14100b750: imul rcx, r13
    rcx = t222;

    // 0x14100b754: add rcx, rax
    rcx = t223;

    // 0x14100b760: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4457;

    // 0x14100b764: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4498;

    // 0x14100b76b: sub rdx, rsi
    rdx = t224;

    // 0x14100b77b: or r13, r15
    r13 = t225;

    // 0x14100b785: mov rax, r13
    rax = v7152;

    // 0x14100b788: or rax, rcx
    rax = v7170;

    // 0x14100b78b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2968;

    // 0x14100b78f: or rcx, r10
    rcx = v7030;

    // 0x14100b792: or rcx, rax
    rcx = v7172;

    // 0x14100b799: imul rdx, rcx
    rdx = t226;

    // 0x14100b79d: add rdx, rsi
    rdx = t227;

    // 0x14100b7b5: mov r12, r10
    r12 = v7030;

    // 0x14100b7b8: or r12, qword ptr [rbp - 0x60]
    r12 = v4575;

    // 0x14100b7bc: mov rdx, r14
    rdx = v6978;

    // 0x14100b7bf: or rdx, r12
    rdx = v7248;

    // 0x14100b7c2: mov r9, qword ptr [rbp - 0x20]
    r9 = v6227;

    // 0x14100b7c6: or rdx, r9
    rdx = t228;

    // 0x14100b7c9: or rdx, rax
    rdx = t229;

    // 0x14100b7cc: imul rdx, rcx
    rdx = t230;

    // 0x14100b7da: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2792;

    // 0x14100b7f2: add r15, rdx
    r15 = t231;

    // 0x14100b7ff: mov rax, qword ptr [rbp - 0x50]
    rax = v5570;

    // 0x14100b803: mov rcx, rax
    rcx = v7305;

    // 0x14100b80a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4470;

    // 0x14100b811: imul r8, r13
    r8 = t232;

    // 0x14100b823: add r8, rdx
    r8 = v7315;

    // 0x14100b83c: mov rax, rsi
    rax = v7279;

    // 0x14100b84c: sub rdx, r8
    rdx = v7321;

    // 0x14100b84f: add rsi, rdx
    rsi = v7347;

    // 0x14100b852: imul rsi, rbx
    rsi = v7363;

    // 0x14100b856: mov rdi, r9
    rdi = v7257;

    // 0x14100b859: or rdi, r14
    rdi = t233;

    // 0x14100b85f: mov r9, r13
    r9 = v7313;

    // 0x14100b862: add r9, rdx
    r9 = t234;

    // 0x14100b865: imul rdi, r9
    rdi = t235;

    // 0x14100b869: sub rdx, rdi
    rdx = t236;

    // 0x14100b876: add rbx, rdx
    rbx = t237;

    // 0x14100b879: add r8, rcx
    r8 = v7309;

    // 0x14100b87c: add r8, rsi
    r8 = v7371;

    // 0x14100b87f: mov rcx, r9
    rcx = v7394;

    // 0x14100b882: sub rcx, rdi
    rcx = t238;

    // 0x14100b885: add r8, rdi
    r8 = t239;

    // 0x14100b88c: sub rcx, rbx
    rcx = v7442;

    // 0x14100b88f: add r8, rbx
    r8 = v7450;

    // 0x14100b892: imul rcx, qword ptr [rbp - 0x98]
    rcx = t240;

    // 0x14100b89a: add r8, rcx
    r8 = t241;

    // 0x14100b8ab: imul rbx, qword ptr [rbp - 0x40]
    rbx = t242;

    // 0x14100b8b0: add rbx, rax
    rbx = t243;

    // 0x14100b8b9: mov r10, qword ptr [rbp - 0x58]
    r10 = v5298;

    // 0x14100b8c3: mov rdi, r10
    rdi = v7510;

    // 0x14100b8e0: mov rax, qword ptr [rbp - 0xf8]
    rax = v4887;

    // 0x14100b8e7: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4966;

    // 0x14100b8ee: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5443;

    // 0x14100b90f: or r10, rax
    r10 = v7604;

    // 0x14100b936: mov r9, qword ptr [rbp - 0x78]
    r9 = v3309;

    // 0x14100b93a: mov rax, qword ptr [rbp - 0x28]
    rax = v6862;

    // 0x14100b941: mov rax, qword ptr [rbp - 0x30]
    rax = v7097;

    // 0x14100b949: mov rax, qword ptr [rbp - 0x38]
    rax = v7210;

    // 0x14100b960: seta al
    rax = t244;

    // 0x14100b97b: or rax, rcx
    rax = v7811;

    // 0x14100b97e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4485;

    // 0x14100b985: sub rcx, rax
    rcx = v7825;

    // 0x14100b988: mov r13, qword ptr [rbp - 0x80]
    r13 = v7188;

    // 0x14100b98c: imul rcx, r13
    rcx = t245;

    // 0x14100b990: add rcx, rax
    rcx = v7837;

    // 0x14100b9a8: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2809;

    // 0x14100b9c1: mov rax, r11
    rax = v7870;

    // 0x14100b9c8: add rax, rdx
    rax = v7866;

    // 0x14100b9d9: mov r14, qword ptr [rbp - 0x70]
    r14 = v2796;

    // 0x14100b9e8: add rdi, rdx
    rdi = v7898;

    // 0x14100b9fc: add rcx, r11
    rcx = v7921;

    // 0x14100b9ff: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6331;

    // 0x14100ba03: imul rcx, rsi
    rcx = v7933;

    // 0x14100ba0a: add rdx, r11
    rdx = v7947;

    // 0x14100ba0d: add r8, r11
    r8 = v7947;

    // 0x14100ba10: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6348;

    // 0x14100ba1b: sub rdx, r11
    rdx = v7955;

    // 0x14100ba25: add rcx, rax
    rcx = v7943;

    // 0x14100ba28: sub r8, r11
    r8 = v7963;

    // 0x14100ba2b: add rcx, r11
    rcx = v7993;

    // 0x14100ba2e: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7985;

    // 0x14100ba39: mov r15, qword ptr [rbp - 0x40]
    r15 = v6696;

    // 0x14100ba3d: imul r8, r15
    r8 = t246;

    // 0x14100ba41: add rcx, r8
    rcx = t247;

    // 0x14100ba4b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4575;

    // 0x14100ba4f: mov r10, qword ptr [rbp - 0xc8]
    r10 = v7134;

    // 0x14100ba56: or rdx, r10
    rdx = v8064;

    // 0x14100ba59: or rdx, qword ptr [rbp - 0x20]
    rdx = v6227;

    // 0x14100ba5d: mov rax, qword ptr [rbp - 0x118]
    rax = v4412;

    // 0x14100ba64: imul rdx, rax
    rdx = t248;

    // 0x14100ba68: mov r8, qword ptr [rbp - 0x110]
    r8 = v4528;

    // 0x14100ba6f: sub r8, rdx
    r8 = t249;

    // 0x14100ba72: imul r8, rsi
    r8 = v8088;

    // 0x14100ba76: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7152;

    // 0x14100ba7d: or rsi, rbx
    rsi = v8100;

    // 0x14100ba80: sub rax, rdx
    rax = t250;

    // 0x14100ba83: mov rdi, rdx
    rdi = v8082;

    // 0x14100ba86: sub rax, r8
    rax = t251;

    // 0x14100ba89: imul rax, rsi
    rax = t252;

    // 0x14100ba8d: mov rcx, rax
    rcx = v8127;

    // 0x14100ba90: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4373;

    // 0x14100ba97: add rdx, qword ptr [rbp - 0x128]
    rdx = t253;

    // 0x14100baa8: imul rax, rdx
    rax = t254;

    // 0x14100baac: add rax, rdi
    rax = t255;

    // 0x14100baaf: add rax, r8
    rax = t256;

    // 0x14100bab2: add rax, rcx
    rax = t257;

    // 0x14100bac9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3307;

    // 0x14100bad0: sub rdx, rax
    rdx = t258;

    // 0x14100badd: add rcx, rdx
    rcx = t259;

    // 0x14100baed: imul rcx, r13
    rcx = t260;

    // 0x14100baf1: add rdx, rcx
    rdx = t261;

    // 0x14100bb08: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3865;

    // 0x14100bb0f: sub rdx, rax
    rdx = t262;

    // 0x14100bb1c: add rcx, rdx
    rcx = t263;

    // 0x14100bb2c: imul rcx, r13
    rcx = t264;

    // 0x14100bb30: add rdx, rcx
    rdx = t265;

    // 0x14100bb3a: mov rax, qword ptr [rbp - 0x130]
    rax = v4511;

    // 0x14100bb41: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5570;

    // 0x14100bb45: sub rax, rcx
    rax = v8308;

    // 0x14100bb48: imul rax, r13
    rax = t266;

    // 0x14100bb4c: add rax, rcx
    rax = v8320;

    // 0x14100bb56: or r12, r10
    r12 = v8064;

    // 0x14100bb63: mov r10, qword ptr [rbp - 0x68]
    r10 = v4431;

    // 0x14100bb6e: add r12, r10
    r12 = v8352;

    // 0x14100bb8b: imul rax, r15
    rax = t267;

    // 0x14100bb8f: add rcx, rax
    rcx = t268;

    // 0x14100bba3: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6130;

    // 0x14100bba7: imul rax, rdi
    rax = v8417;

    // 0x14100bbb5: imul rdi, rcx
    rdi = v8425;

    // 0x14100bbc6: imul rcx, qword ptr [rbp - 0x20]
    rcx = t269;

    // 0x14100bbcb: sub rdi, rcx
    rdi = t270;

    // 0x14100bbd8: add rdx, rdi
    rdx = t271;

    // 0x14100bbdb: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8455;

    // 0x14100bbe0: sub rdi, rdx
    rdi = t272;

    // 0x14100bbe3: mov rsi, rdi
    rsi = v8467;

    // 0x14100bbe6: mov r14, rdi
    r14 = v8467;

    // 0x14100bbf0: mov dil, byte ptr [rbp - 1]
    rdi = t273;

    // 0x14100bbf4: or dil, byte ptr [rbp - 2]
    rdi = t273;

    // 0x14100bbf8: or dil, bl
    rdi = t273;

    // 0x14100bbfb: mov ebx, edi
    rbx = t274;

    // 0x14100bc07: mov r11, qword ptr [rbp - 0x100]
    r11 = v5619;

    // 0x14100bc15: imul r8, rdi
    r8 = v8513;

    // 0x14100bc19: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6754;

    // 0x14100bc20: sub rdi, r11
    rdi = t275;

    // 0x14100bc23: sub rdi, r8
    rdi = t276;

    // 0x14100bc26: mov rbx, rdi
    rbx = v8537;

    // 0x14100bc33: add rdi, rbx
    rdi = t277;

    // 0x14100bc49: imul rdi, r15
    rdi = t278;

    // 0x14100bc4d: add r8, rdi
    r8 = t279;

    // 0x14100bc57: sub r14, rsi
    r14 = v8477;

    // 0x14100bc64: add rdi, r14
    rdi = t280;

    // 0x14100bc67: imul rdi, qword ptr [rbp - 0x18]
    rdi = v8616;

    // 0x14100bc6c: sub r14, rdi
    r14 = t281;

    // 0x14100bc79: add r8, r14
    r8 = t282;

    // 0x14100bc7c: imul r8, r15
    r8 = t283;

    // 0x14100bc87: add rax, rcx
    rax = t284;

    // 0x14100bc8a: add rax, rdx
    rax = t285;

    // 0x14100bc8d: add rax, rsi
    rax = v8666;

    // 0x14100bc90: add rax, rdi
    rax = t286;

    // 0x14100bc93: add rax, r8
    rax = t287;

    // 0x14100bca0: add rcx, rax
    rcx = t288;

    // 0x14100bca3: add rcx, qword ptr [rbp - 0x28]
    rcx = t289;

    // 0x14100bca7: mov r12, r9
    r12 = v7709;

    // 0x14100bcb1: pop rbp
    rbp = v2057;

    // 0x14040dc84: mov rsp, r12
    rsp = v8716;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7724;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7737;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7295;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7482;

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
    r9 = v7841;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8043;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8165;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8227;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8289;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8324;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040dc94: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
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
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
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
    *(uint8_t*)0x7fff001fee97 = t304;
    *(uint8_t*)0x7fff001fee96 = t305;
    *(uint8_t*)0x7fff001fee95 = t306;
    *(uint8_t*)0x7fff001fee94 = t307;
    *(uint8_t*)0x7fff001fee93 = t308;
    *(uint8_t*)0x7fff001fee92 = t309;
    *(uint8_t*)0x7fff001fee91 = t310;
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
    *(uint8_t*)0x7fff001feecf = t311;
    *(uint8_t*)0x7fff001feece = t312;
    *(uint8_t*)0x7fff001feecd = t313;
    *(uint8_t*)0x7fff001feecc = t314;
    *(uint8_t*)0x7fff001feecb = t315;
    *(uint8_t*)0x7fff001feeca = t316;
    *(uint8_t*)0x7fff001feec9 = t317;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t332;
    *(uint8_t*)0x7fff001fef3e = t333;
    *(uint8_t*)0x7fff001fef3d = t334;
    *(uint8_t*)0x7fff001fef3c = t335;
    *(uint8_t*)0x7fff001fef3b = t336;
    *(uint8_t*)0x7fff001fef3a = t337;
    *(uint8_t*)0x7fff001fef39 = t338;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t339;
    *(uint8_t*)0x7fff001fef46 = t340;
    *(uint8_t*)0x7fff001fef45 = t341;
    *(uint8_t*)0x7fff001fef44 = t342;
    *(uint8_t*)0x7fff001fef43 = t343;
    *(uint8_t*)0x7fff001fef42 = t344;
    *(uint8_t*)0x7fff001fef41 = t345;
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
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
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
    *(uint8_t*)0x7fff001fef97 = t353;
    *(uint8_t*)0x7fff001fef96 = t354;
    *(uint8_t*)0x7fff001fef95 = t355;
    *(uint8_t*)0x7fff001fef94 = t356;
    *(uint8_t*)0x7fff001fef93 = t357;
    *(uint8_t*)0x7fff001fef92 = t358;
    *(uint8_t*)0x7fff001fef91 = t359;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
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
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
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

    // 0x1403e9a0a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14201bd27: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14201bd38: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14100aa09: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14100aa51: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2824;

    // 0x14100aa6c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x14100aa7c: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1a70b83967997000;

    // 0x14100aa86: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2895;

    // 0x14100aa96: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x42c17ff5f78df94a;

    // 0x14100aa9d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2927;

    // 0x14100aaad: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x42c17ff5f78df949;

    // 0x14100aab0: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0xdb;
    *(uint8_t*)0x7fff001fedc6 = 0x2d;
    *(uint8_t*)0x7fff001fedc5 = 0x4c;
    *(uint8_t*)0x7fff001fedc4 = 0x31;
    *(uint8_t*)0x7fff001fedc3 = 0xa3;
    *(uint8_t*)0x7fff001fedc2 = 0x65;
    *(uint8_t*)0x7fff001fedc1 = 0x99;
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x14100aab8: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2968;

    // 0x14100aacc: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2987;

    // 0x14100aadc: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x14100aaf3: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3064;

    // 0x14100ab0c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3092;

    // 0x14100ab16: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3105;

    // 0x14100ab45: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2809;

    // 0x14100ab69: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3217;

    // 0x14100ab88: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x5b;
    *(uint8_t*)0x7fff001fecfe = 0xa9;
    *(uint8_t*)0x7fff001fecfd = 0x65;
    *(uint8_t*)0x7fff001fecfc = 0x9a;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xca;
    *(uint8_t*)0x7fff001fecf9 = 0x34;
    *(uint64_t*)0x7fff001fecf8 = v3254;

    // 0x14100abc2: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t374;

    // 0x14100abc9: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t375;
    *(uint8_t*)0x7fff001fedfe = t376;
    *(uint8_t*)0x7fff001fedfd = t377;
    *(uint8_t*)0x7fff001fedfc = t378;
    *(uint8_t*)0x7fff001fedfb = t379;
    *(uint8_t*)0x7fff001fedfa = t380;
    *(uint8_t*)0x7fff001fedf9 = t381;
    *(uint64_t*)0x7fff001fedf8 = v3333;

    // 0x14100abe9: and ebx, r9d
    *(bytes<0>*)<sym> = t382;

    // 0x14100abef: and r8d, r9d
    *(bytes<0>*)<sym> = t382;

    // 0x14100abf5: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t383;
    *(uint8_t*)0x7fff001fee06 = t384;
    *(uint8_t*)0x7fff001fee05 = t385;
    *(uint8_t*)0x7fff001fee04 = t386;
    *(uint8_t*)0x7fff001fee03 = t387;
    *(uint8_t*)0x7fff001fee02 = t388;
    *(uint8_t*)0x7fff001fee01 = t389;
    *(uint64_t*)0x7fff001fee00 = v3399;

    // 0x14100ac10: cmp ecx, ebx
    *(bytes<0>*)<sym> = t390;

    // 0x14100ac19: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100ac2c: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t391;
    *(uint8_t*)0x7fff001fed7e = t392;
    *(uint8_t*)0x7fff001fed7d = t393;
    *(uint8_t*)0x7fff001fed7c = t394;
    *(uint8_t*)0x7fff001fed7b = t379;
    *(uint8_t*)0x7fff001fed7a = t380;
    *(uint8_t*)0x7fff001fed79 = t381;
    *(uint64_t*)0x7fff001fed78 = v3307;

    // 0x14100ac3a: add esi, ecx
    *(bytes<0>*)<sym> = t395;

    // 0x14100ac53: lea eax, [r8 + r12]
    *(bytes<0>*)<sym> = t396;

    // 0x14100ac5d: add r13d, r15d
    *(bytes<0>*)<sym> = t397;

    // 0x14100ac60: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v3309;

    // 0x14100ac67: and ecx, r9d
    *(bytes<0>*)<sym> = t398;

    // 0x14100ac6d: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = t399;
    *(uint8_t*)0x7fff001fedca = t400;
    *(uint8_t*)0x7fff001fedc9 = t401;
    *(uint32_t*)0x7fff001fedc8 = v3616;

    // 0x14100ac74: add eax, r15d
    *(bytes<0>*)<sym> = t397;

    // 0x14100ac77: and eax, r9d
    *(bytes<0>*)<sym> = t402;

    // 0x14100ac7c: cmp edi, eax
    *(bytes<0>*)<sym> = t403;

    // 0x14100ac81: lea edx, [r15 + r12]
    *(bytes<0>*)<sym> = t404;

    // 0x14100ac87: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t405;

    // 0x14100ac91: and edi, r15d
    *(bytes<0>*)<sym> = t406;

    // 0x14100ac94: or edi, ecx
    *(bytes<0>*)<sym> = t407;

    // 0x14100ac96: add edi, esi
    *(bytes<0>*)<sym> = t408;

    // 0x14100ac9a: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100aca2: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100ace8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t409;
    *(uint8_t*)0x7fff001fed0e = t410;
    *(uint8_t*)0x7fff001fed0d = t411;
    *(uint8_t*)0x7fff001fed0c = t412;
    *(uint8_t*)0x7fff001fed0b = t413;
    *(uint8_t*)0x7fff001fed0a = t414;
    *(uint8_t*)0x7fff001fed09 = t415;
    *(uint64_t*)0x7fff001fed08 = v3795;

    // 0x14100ad21: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t416;
    *(uint8_t*)0x7fff001fecf6 = t417;
    *(uint8_t*)0x7fff001fecf5 = t418;
    *(uint8_t*)0x7fff001fecf4 = t419;
    *(uint8_t*)0x7fff001fecf3 = t420;
    *(uint8_t*)0x7fff001fecf2 = t421;
    *(uint8_t*)0x7fff001fecf1 = t422;
    *(uint64_t*)0x7fff001fecf0 = v3865;

    // 0x14100ad30: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t423;

    // 0x14100ad33: and edx, r9d
    *(bytes<0>*)<sym> = t424;

    // 0x14100ad40: cmp r11d, edx
    *(bytes<0>*)<sym> = t425;

    // 0x14100ad47: sub r12d, r10d
    *(bytes<0>*)<sym> = t396;

    // 0x14100ad4a: add r8d, r15d
    *(bytes<0>*)<sym> = t426;

    // 0x14100ad4d: add r8d, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x14100ad50: add r8d, r14d
    *(bytes<0>*)<sym> = t428;

    // 0x14100ad53: add r8d, r12d
    *(bytes<0>*)<sym> = t429;

    // 0x14100ad56: and r9d, r8d
    *(bytes<0>*)<sym> = t430;

    // 0x14100ad66: cmp dword ptr [rbp - 0x68], r9d
    *(bytes<0>*)<sym> = t431;

    // 0x14100ad6d: add ecx, r14d
    *(bytes<0>*)<sym> = t432;

    // 0x14100ad73: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t433;

    // 0x14100ad7d: and r8d, r14d
    *(bytes<0>*)<sym> = t434;

    // 0x14100ad80: or r8d, eax
    *(bytes<0>*)<sym> = t435;

    // 0x14100ad83: add r8d, esi
    *(bytes<0>*)<sym> = t436;

    // 0x14100ad86: add r8d, edi
    *(bytes<0>*)<sym> = t437;

    // 0x14100ae80: cmp r8, rax
    *(bytes<0>*)<sym> = t438;

    // 0x14100ae8b: and ecx, esi
    *(bytes<0>*)<sym> = t439;

    // 0x14100ae91: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t440;
    *(uint8_t*)0x7fff001fed16 = t441;
    *(uint8_t*)0x7fff001fed15 = t442;
    *(uint8_t*)0x7fff001fed14 = t443;
    *(uint8_t*)0x7fff001fed13 = t444;
    *(uint8_t*)0x7fff001fed12 = t445;
    *(uint8_t*)0x7fff001fed11 = t446;
    *(uint64_t*)0x7fff001fed10 = v4373;

    // 0x14100aebe: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t447;
    *(uint8_t*)0x7fff001fed1e = t448;
    *(uint8_t*)0x7fff001fed1d = t449;
    *(uint8_t*)0x7fff001fed1c = t450;
    *(uint8_t*)0x7fff001fed1b = t451;
    *(uint8_t*)0x7fff001fed1a = t452;
    *(uint8_t*)0x7fff001fed19 = t453;
    *(uint64_t*)0x7fff001fed18 = v4412;

    // 0x14100aec8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x92;
    *(uint8_t*)0x7fff001fedce = 0x8a;
    *(uint8_t*)0x7fff001fedcd = 0xf6;
    *(uint8_t*)0x7fff001fedcc = 0x1e;
    *(uint8_t*)0x7fff001fedcb = 0x3a;
    *(uint8_t*)0x7fff001fedca = 0xf9;
    *(uint8_t*)0x7fff001fedc9 = 0x98;
    *(uint64_t*)0x7fff001fedc8 = v4431;

    // 0x14100aed0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t454;
    *(uint8_t*)0x7fff001fee06 = t455;
    *(uint8_t*)0x7fff001fee05 = t456;
    *(uint8_t*)0x7fff001fee04 = t457;
    *(uint8_t*)0x7fff001fee03 = t458;
    *(uint8_t*)0x7fff001fee02 = t459;
    *(uint8_t*)0x7fff001fee01 = t460;
    *(uint64_t*)0x7fff001fee00 = v4444;

    // 0x14100aed8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t461;
    *(uint8_t*)0x7fff001fedfe = t462;
    *(uint8_t*)0x7fff001fedfd = t463;
    *(uint8_t*)0x7fff001fedfc = t464;
    *(uint8_t*)0x7fff001fedfb = t465;
    *(uint8_t*)0x7fff001fedfa = t466;
    *(uint8_t*)0x7fff001fedf9 = t467;
    *(uint64_t*)0x7fff001fedf8 = v4457;

    // 0x14100aee0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t468;
    *(uint8_t*)0x7fff001fed96 = t469;
    *(uint8_t*)0x7fff001fed95 = t470;
    *(uint8_t*)0x7fff001fed94 = t471;
    *(uint8_t*)0x7fff001fed93 = t472;
    *(uint8_t*)0x7fff001fed92 = t473;
    *(uint8_t*)0x7fff001fed91 = t474;
    *(uint64_t*)0x7fff001fed90 = v4470;

    // 0x14100aef5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t475;
    *(uint8_t*)0x7fff001fed2e = t476;
    *(uint8_t*)0x7fff001fed2d = t477;
    *(uint8_t*)0x7fff001fed2c = t478;
    *(uint8_t*)0x7fff001fed2b = t479;
    *(uint8_t*)0x7fff001fed2a = t480;
    *(uint8_t*)0x7fff001fed29 = t481;
    *(uint64_t*)0x7fff001fed28 = v4485;

    // 0x14100af03: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t482;
    *(uint8_t*)0x7fff001fed4e = t483;
    *(uint8_t*)0x7fff001fed4d = t484;
    *(uint8_t*)0x7fff001fed4c = t485;
    *(uint8_t*)0x7fff001fed4b = t486;
    *(uint8_t*)0x7fff001fed4a = t487;
    *(uint8_t*)0x7fff001fed49 = t488;
    *(uint64_t*)0x7fff001fed48 = v4498;

    // 0x14100af11: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t489;
    *(uint8_t*)0x7fff001fed06 = t490;
    *(uint8_t*)0x7fff001fed05 = t491;
    *(uint8_t*)0x7fff001fed04 = t492;
    *(uint8_t*)0x7fff001fed03 = t493;
    *(uint8_t*)0x7fff001fed02 = t494;
    *(uint8_t*)0x7fff001fed01 = t495;
    *(uint64_t*)0x7fff001fed00 = v4511;

    // 0x14100af2a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t496;
    *(uint8_t*)0x7fff001fed26 = t497;
    *(uint8_t*)0x7fff001fed25 = t498;
    *(uint8_t*)0x7fff001fed24 = t499;
    *(uint8_t*)0x7fff001fed23 = t500;
    *(uint8_t*)0x7fff001fed22 = t501;
    *(uint8_t*)0x7fff001fed21 = t502;
    *(uint64_t*)0x7fff001fed20 = v4528;

    // 0x14100af4e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8608c514782ae3f9;

    // 0x14100af54: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4575;

    // 0x14100af64: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8608c514782ae3fa;

    // 0x14100af6d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4605;

    // 0x14100b05d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xd6;
    *(uint8_t*)0x7fff001fed3e = 0x1c;
    *(uint8_t*)0x7fff001fed3d = 0x9b;
    *(uint8_t*)0x7fff001fed3c = 0xe4;
    *(uint8_t*)0x7fff001fed3b = 0x12;
    *(uint8_t*)0x7fff001fed3a = 0xe8;
    *(uint8_t*)0x7fff001fed39 = 0x7;
    *(uint64_t*)0x7fff001fed38 = v4887;

    // 0x14100b0a5: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x29;
    *(uint8_t*)0x7fff001fed46 = 0xe3;
    *(uint8_t*)0x7fff001fed45 = 0xe4;
    *(uint8_t*)0x7fff001fed44 = 0x1a;
    *(uint8_t*)0x7fff001fed43 = 0xed;
    *(uint8_t*)0x7fff001fed42 = 0x37;
    *(uint8_t*)0x7fff001fed41 = 0xe8;
    *(uint64_t*)0x7fff001fed40 = v4966;

    // 0x14100b123: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b12c: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b160: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b166: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b179: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b18e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5298;

    // 0x14100b1a9: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b1d4: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x7;
    *(uint8_t*)0x7fff001fed56 = 0x4e;
    *(uint8_t*)0x7fff001fed55 = 0xd7;
    *(uint8_t*)0x7fff001fed54 = 0x7e;
    *(uint8_t*)0x7fff001fed53 = 0xd1;
    *(uint8_t*)0x7fff001fed52 = 0x9d;
    *(uint8_t*)0x7fff001fed51 = 0x35;
    *(uint64_t*)0x7fff001fed50 = v5381;

    // 0x14100b20d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x7;
    *(uint8_t*)0x7fff001fed5e = 0x4e;
    *(uint8_t*)0x7fff001fed5d = 0xd7;
    *(uint8_t*)0x7fff001fed5c = 0x7e;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x9d;
    *(uint8_t*)0x7fff001fed59 = 0x35;
    *(uint64_t*)0x7fff001fed58 = v5443;

    // 0x14100b2a1: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x7;
    *(uint8_t*)0x7fff001fed36 = 0xc5;
    *(uint8_t*)0x7fff001fed35 = 0xb5;
    *(uint8_t*)0x7fff001fed34 = 0xd;
    *(uint8_t*)0x7fff001fed33 = 0x17;
    *(uint8_t*)0x7fff001fed32 = 0x55;
    *(uint8_t*)0x7fff001fed31 = 0x83;
    *(uint64_t*)0x7fff001fed30 = v5619;

    // 0x14100b2c5: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14100b2d6: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5570;

    // 0x14100b309: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14100b34f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9139d0d099112865;

    // 0x14100b35a: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14100b363: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5841;

    // 0x14100b45f: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6130;

    // 0x14100b4aa: and r9d, r10d
    *(bytes<0>*)<sym> = t503;

    // 0x14100b4ad: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t504;
    *(uint8_t*)0x7fff001fee16 = t505;
    *(uint8_t*)0x7fff001fee15 = t506;
    *(uint8_t*)0x7fff001fee14 = t507;
    *(uint8_t*)0x7fff001fee13 = t508;
    *(uint8_t*)0x7fff001fee12 = t509;
    *(uint8_t*)0x7fff001fee11 = t510;
    *(uint64_t*)0x7fff001fee10 = v6227;

    // 0x14100b4f6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6331;

    // 0x14100b501: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6348;

    // 0x14100b61c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6667;

    // 0x14100b631: and r13d, edi
    *(bytes<0>*)<sym> = t511;

    // 0x14100b663: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t512;
    *(uint8_t*)0x7fff001fed76 = t513;
    *(uint8_t*)0x7fff001fed75 = t514;
    *(uint8_t*)0x7fff001fed74 = t515;
    *(uint8_t*)0x7fff001fed73 = t516;
    *(uint8_t*)0x7fff001fed72 = t517;
    *(uint8_t*)0x7fff001fed71 = t518;
    *(uint64_t*)0x7fff001fed70 = v6754;

    // 0x14100b6a7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t519;
    *(uint8_t*)0x7fff001fee0e = t520;
    *(uint8_t*)0x7fff001fee0d = t521;
    *(uint8_t*)0x7fff001fee0c = t522;
    *(uint8_t*)0x7fff001fee0b = t523;
    *(uint8_t*)0x7fff001fee0a = t524;
    *(uint8_t*)0x7fff001fee09 = t525;
    *(uint64_t*)0x7fff001fee08 = v6862;

    // 0x14100b74c: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t526;
    *(uint8_t*)0x7fff001fedf6 = t527;
    *(uint8_t*)0x7fff001fedf5 = t528;
    *(uint8_t*)0x7fff001fedf4 = t529;
    *(uint8_t*)0x7fff001fedf3 = t530;
    *(uint8_t*)0x7fff001fedf2 = t531;
    *(uint8_t*)0x7fff001fedf1 = t532;
    *(uint64_t*)0x7fff001fedf0 = v6696;

    // 0x14100b757: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t533;
    *(uint8_t*)0x7fff001fee06 = t534;
    *(uint8_t*)0x7fff001fee05 = t535;
    *(uint8_t*)0x7fff001fee04 = t536;
    *(uint8_t*)0x7fff001fee03 = t537;
    *(uint8_t*)0x7fff001fee02 = t538;
    *(uint8_t*)0x7fff001fee01 = t539;
    *(uint64_t*)0x7fff001fee00 = v7097;

    // 0x14100b774: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7134;

    // 0x14100b77e: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t540;
    *(uint8_t*)0x7fff001fed9e = t541;
    *(uint8_t*)0x7fff001fed9d = t542;
    *(uint8_t*)0x7fff001fed9c = t543;
    *(uint8_t*)0x7fff001fed9b = t544;
    *(uint8_t*)0x7fff001fed9a = t545;
    *(uint8_t*)0x7fff001fed99 = t546;
    *(uint64_t*)0x7fff001fed98 = v7152;

    // 0x14100b795: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t547;
    *(uint8_t*)0x7fff001fedb6 = t548;
    *(uint8_t*)0x7fff001fedb5 = t549;
    *(uint8_t*)0x7fff001fedb4 = t550;
    *(uint8_t*)0x7fff001fedb3 = t551;
    *(uint8_t*)0x7fff001fedb2 = t552;
    *(uint8_t*)0x7fff001fedb1 = t553;
    *(uint64_t*)0x7fff001fedb0 = v7188;

    // 0x14100b7a0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t554;
    *(uint8_t*)0x7fff001fedfe = t555;
    *(uint8_t*)0x7fff001fedfd = t556;
    *(uint8_t*)0x7fff001fedfc = t557;
    *(uint8_t*)0x7fff001fedfb = t558;
    *(uint8_t*)0x7fff001fedfa = t559;
    *(uint8_t*)0x7fff001fedf9 = t560;
    *(uint64_t*)0x7fff001fedf8 = v7210;

    // 0x14100b8d3: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b8db: cmp esi, eax
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14100b8f5: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0x7;
    *(uint8_t*)0x7fff001ff00e = 0x4e;
    *(uint8_t*)0x7fff001ff00d = 0xd7;
    *(uint8_t*)0x7fff001ff00c = 0x7e;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v7577;

    // 0x14100b917: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b92c: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100b934: cmp esi, edi
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14100b93e: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t561;
    *(uint8_t*)0x7fff001fee46 = t562;
    *(uint8_t*)0x7fff001fee45 = t563;
    *(uint8_t*)0x7fff001fee44 = t564;
    *(uint8_t*)0x7fff001fee43 = t565;
    *(uint8_t*)0x7fff001fee42 = t566;
    *(uint8_t*)0x7fff001fee41 = t567;
    *(uint64_t*)0x7fff001fee40 = v7711;

    // 0x14100b945: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t568;
    *(uint8_t*)0x7fff001fee4e = t569;
    *(uint8_t*)0x7fff001fee4d = t570;
    *(uint8_t*)0x7fff001fee4c = t571;
    *(uint8_t*)0x7fff001fee4b = t572;
    *(uint8_t*)0x7fff001fee4a = t573;
    *(uint8_t*)0x7fff001fee49 = t574;
    *(uint64_t*)0x7fff001fee48 = v7724;

    // 0x14100b94d: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t575;
    *(uint8_t*)0x7fff001fee76 = t576;
    *(uint8_t*)0x7fff001fee75 = t577;
    *(uint8_t*)0x7fff001fee74 = t578;
    *(uint8_t*)0x7fff001fee73 = t579;
    *(uint8_t*)0x7fff001fee72 = t580;
    *(uint8_t*)0x7fff001fee71 = t581;
    *(uint64_t*)0x7fff001fee70 = v7737;

    // 0x14100b951: mov qword ptr [r9 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t582;
    *(uint8_t*)0x7fff001fee8e = t583;
    *(uint8_t*)0x7fff001fee8d = t584;
    *(uint8_t*)0x7fff001fee8c = t585;
    *(uint8_t*)0x7fff001fee8b = t586;
    *(uint8_t*)0x7fff001fee8a = t587;
    *(uint8_t*)0x7fff001fee89 = t588;
    *(uint64_t*)0x7fff001fee88 = v7295;

    // 0x14100b955: mov qword ptr [r9 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t589;
    *(uint8_t*)0x7fff001fee96 = t590;
    *(uint8_t*)0x7fff001fee95 = t591;
    *(uint8_t*)0x7fff001fee94 = t592;
    *(uint8_t*)0x7fff001fee93 = t593;
    *(uint8_t*)0x7fff001fee92 = t594;
    *(uint8_t*)0x7fff001fee91 = t595;
    *(uint64_t*)0x7fff001fee90 = v7482;

    // 0x14100b959: mov qword ptr [r9 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t596;
    *(uint8_t*)0x7fff001feeee = t597;
    *(uint8_t*)0x7fff001feeed = t598;
    *(uint8_t*)0x7fff001feeec = t599;
    *(uint8_t*)0x7fff001feeeb = t600;
    *(uint8_t*)0x7fff001feeea = t601;
    *(uint8_t*)0x7fff001feee9 = t602;
    *(uint64_t*)0x7fff001feee8 = v7500;

    // 0x14100b993: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t603;
    *(uint8_t*)0x7fff001fef2e = t604;
    *(uint8_t*)0x7fff001fef2d = t605;
    *(uint8_t*)0x7fff001fef2c = t606;
    *(uint8_t*)0x7fff001fef2b = t607;
    *(uint8_t*)0x7fff001fef2a = t608;
    *(uint8_t*)0x7fff001fef29 = t609;
    *(uint64_t*)0x7fff001fef28 = v7841;

    // 0x14100ba44: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t610;
    *(uint8_t*)0x7fff001fef36 = t611;
    *(uint8_t*)0x7fff001fef35 = t612;
    *(uint8_t*)0x7fff001fef34 = t613;
    *(uint8_t*)0x7fff001fef33 = t614;
    *(uint8_t*)0x7fff001fef32 = t615;
    *(uint8_t*)0x7fff001fef31 = t616;
    *(uint64_t*)0x7fff001fef30 = v8043;

    // 0x14100bab5: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t617;
    *(uint8_t*)0x7fff001fef46 = t618;
    *(uint8_t*)0x7fff001fef45 = t619;
    *(uint8_t*)0x7fff001fef44 = t620;
    *(uint8_t*)0x7fff001fef43 = t621;
    *(uint8_t*)0x7fff001fef42 = t622;
    *(uint8_t*)0x7fff001fef41 = t623;
    *(uint64_t*)0x7fff001fef40 = v8165;

    // 0x14100baf4: mov qword ptr [r9 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t624;
    *(uint8_t*)0x7fff001fef66 = t625;
    *(uint8_t*)0x7fff001fef65 = t626;
    *(uint8_t*)0x7fff001fef64 = t627;
    *(uint8_t*)0x7fff001fef63 = t628;
    *(uint8_t*)0x7fff001fef62 = t629;
    *(uint8_t*)0x7fff001fef61 = t630;
    *(uint64_t*)0x7fff001fef60 = v8227;

    // 0x14100bb33: mov qword ptr [r9 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t631;
    *(uint8_t*)0x7fff001fef96 = t632;
    *(uint8_t*)0x7fff001fef95 = t633;
    *(uint8_t*)0x7fff001fef94 = t634;
    *(uint8_t*)0x7fff001fef93 = t635;
    *(uint8_t*)0x7fff001fef92 = t636;
    *(uint8_t*)0x7fff001fef91 = t637;
    *(uint64_t*)0x7fff001fef90 = v8289;

    // 0x14100bb4f: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t638;
    *(uint8_t*)0x7fff001fefb6 = t639;
    *(uint8_t*)0x7fff001fefb5 = t640;
    *(uint8_t*)0x7fff001fefb4 = t641;
    *(uint8_t*)0x7fff001fefb3 = t642;
    *(uint8_t*)0x7fff001fefb2 = t643;
    *(uint8_t*)0x7fff001fefb1 = t644;
    *(uint64_t*)0x7fff001fefb0 = v8324;

    // 0x14100bb92: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t645;
    *(uint8_t*)0x7fff001fefde = t646;
    *(uint8_t*)0x7fff001fefdd = t647;
    *(uint8_t*)0x7fff001fefdc = t648;
    *(uint8_t*)0x7fff001fefdb = t649;
    *(uint8_t*)0x7fff001fefda = t650;
    *(uint8_t*)0x7fff001fefd9 = t651;
    *(uint64_t*)0x7fff001fefd8 = v8398;

    // 0x14100bbfb: mov ebx, edi
    *(bytes<0>*)<sym> = t652;

    // 0x14100bc50: mov qword ptr [r9 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t653;
    *(uint8_t*)0x7fff001fefe6 = t654;
    *(uint8_t*)0x7fff001fefe5 = t655;
    *(uint8_t*)0x7fff001fefe4 = t656;
    *(uint8_t*)0x7fff001fefe3 = t657;
    *(uint8_t*)0x7fff001fefe2 = t658;
    *(uint8_t*)0x7fff001fefe1 = t659;
    *(uint64_t*)0x7fff001fefe0 = v8587;

    // 0x14040dc87: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x14040dc8c;

    // 0x14040dc94: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = 0x14040dc98;

    // 0x74ed77ed19d351b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t660;
    *(uint8_t*)0x74ed77ed19d351b = t660;

    // 0x74ed77ed19d351d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t661;
    *(uint8_t*)0x74ed77ed19d351b = t661;

    // 0x74ed77ed19d351f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t662;
    *(uint8_t*)0x74ed77ed19d351b = t662;

    // 0x74ed77ed19d3521: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t663;
    *(uint8_t*)0x74ed77ed19d351b = t663;

    // 0x74ed77ed19d3523: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t664;
    *(uint8_t*)0x74ed77ed19d351b = t664;

    // 0x74ed77ed19d3525: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t665;
    *(uint8_t*)0x74ed77ed19d351b = t665;

    // 0x74ed77ed19d3527: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t666;
    *(uint8_t*)0x74ed77ed19d351b = t666;

    // 0x74ed77ed19d3529: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t667;
    *(uint8_t*)0x74ed77ed19d351b = t667;

    // 0x74ed77ed19d352b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t668;
    *(uint8_t*)0x74ed77ed19d351b = t668;

    // 0x74ed77ed19d352d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t669;
    *(uint8_t*)0x74ed77ed19d351b = t669;

    // 0x74ed77ed19d352f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t670;
    *(uint8_t*)0x74ed77ed19d351b = t670;

    // 0x74ed77ed19d3531: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t671;
    *(uint8_t*)0x74ed77ed19d351b = t671;

    // 0x74ed77ed19d3533: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t672;
    *(uint8_t*)0x74ed77ed19d351b = t672;

    // 0x74ed77ed19d3535: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t673;
    *(uint8_t*)0x74ed77ed19d351b = t673;

    // 0x74ed77ed19d3537: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t674;
    *(uint8_t*)0x74ed77ed19d351b = t674;

    // 0x74ed77ed19d3539: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t675;
    *(uint8_t*)0x74ed77ed19d351b = t675;

    // 0x74ed77ed19d353b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t676;
    *(uint8_t*)0x74ed77ed19d351b = t676;

    // 0x74ed77ed19d353d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t677;
    *(uint8_t*)0x74ed77ed19d351b = t677;

    // 0x74ed77ed19d353f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t678;
    *(uint8_t*)0x74ed77ed19d351b = t678;

    // 0x74ed77ed19d3541: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t679;
    *(uint8_t*)0x74ed77ed19d351b = t679;

    // 0x74ed77ed19d3543: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t680;
    *(uint8_t*)0x74ed77ed19d351b = t680;

    // 0x74ed77ed19d3545: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t681;
    *(uint8_t*)0x74ed77ed19d351b = t681;

    // 0x74ed77ed19d3547: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t682;
    *(uint8_t*)0x74ed77ed19d351b = t682;

    // 0x74ed77ed19d3549: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t683;
    *(uint8_t*)0x74ed77ed19d351b = t683;

    // 0x74ed77ed19d354b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t684;
    *(uint8_t*)0x74ed77ed19d351b = t684;

    // 0x74ed77ed19d354d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t685;
    *(uint8_t*)0x74ed77ed19d351b = t685;

    // 0x74ed77ed19d354f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t686;
    *(uint8_t*)0x74ed77ed19d351b = t686;

    // 0x74ed77ed19d3551: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t687;
    *(uint8_t*)0x74ed77ed19d351b = t687;

    // 0x74ed77ed19d3553: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t688;
    *(uint8_t*)0x74ed77ed19d351b = t688;

    // 0x74ed77ed19d3555: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t689;
    *(uint8_t*)0x74ed77ed19d351b = t689;

    // 0x74ed77ed19d3557: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t690;
    *(uint8_t*)0x74ed77ed19d351b = t690;

    // 0x74ed77ed19d3559: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t691;
    *(uint8_t*)0x74ed77ed19d351b = t691;

    // 0x74ed77ed19d355b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t692;
    *(uint8_t*)0x74ed77ed19d351b = t692;

    // 0x74ed77ed19d355d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t693;
    *(uint8_t*)0x74ed77ed19d351b = t693;

    // 0x74ed77ed19d355f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t694;
    *(uint8_t*)0x74ed77ed19d351b = t694;

    // 0x74ed77ed19d3561: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t695;
    *(uint8_t*)0x74ed77ed19d351b = t695;

    // 0x74ed77ed19d3563: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t696;
    *(uint8_t*)0x74ed77ed19d351b = t696;

    // 0x74ed77ed19d3565: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t697;
    *(uint8_t*)0x74ed77ed19d351b = t697;

    // 0x74ed77ed19d3567: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t698;
    *(uint8_t*)0x74ed77ed19d351b = t698;

    // 0x74ed77ed19d3569: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t699;
    *(uint8_t*)0x74ed77ed19d351b = t699;

    // 0x74ed77ed19d356b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t700;
    *(uint8_t*)0x74ed77ed19d351b = t700;

    // 0x74ed77ed19d356d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t701;
    *(uint8_t*)0x74ed77ed19d351b = t701;

    // 0x74ed77ed19d356f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t702;
    *(uint8_t*)0x74ed77ed19d351b = t702;
```
