# Devirtualized pseudocode — chain driver_140462e1c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140462e1c` |
| seed | `0x5cdb776b94f270d1` |
| insns_emulated | `3471` |
| expected_insns | `795` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe15a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 753 |
| raw mem_writes | 6276 |
| stmts after lifting | 1885 |
| constant-only writes before fold | 1012 |
| constant-only writes after fold  | 1012 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 465 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe15c
```

## CSE common sub-expressions

```
    t1 = (v3573 ^ v3571)
    t2 = (v3577 * v3571)
    t3 = (v3588 >> 0x3c)
    t4 = (v3597 >> 0x20)
    t5 = (v3599 >> (zext<64>(extract<7:0>(v3590)) & 0x3f))
    t6 = (v3606 ^ v3584)
    t7 = (v3625 * v3571)
    t8 = (v3638 ^ v3636)
    t9 = (v3640 * v3636)
   t10 = (v3651 >> 0x3c)
   t11 = (v3660 >> 0x20)
   t12 = (v3662 >> (zext<64>(extract<7:0>(v3653)) & 0x3f))
   t13 = (v3669 ^ v3647)
   t14 = (v3676 * v3636)
   t15 = (v3683 ^ v3632)
   t16 = (v3696 ^ v3694)
   t17 = (v3711 * v3694)
   t18 = (v3722 >> 0x3c)
   t19 = (v3731 >> 0x20)
   t20 = (v3733 >> (zext<64>(extract<7:0>(v3724)) & 0x3f))
   t21 = (v3747 ^ v3687)
   t22 = (v3740 ^ v3718)
   t23 = (v3756 * v3694)
   t24 = (v3763 ^ v3632)
   t25 = (v3785 ^ v3767)
   t26 = (v3787 | v3749)
   t27 = concat(0x0, ((v3843 == 1) ? 0x1 : 0x0))
   t28 = (v3860 ^ v3858)
   t29 = (v3862 * v3858)
   t30 = (v3873 >> 0x3c)
   t31 = (v3882 >> 0x20)
   t32 = (v3884 >> (zext<64>(extract<7:0>(v3875)) & 0x3f))
   t33 = (v3891 ^ v3869)
   t34 = (v3898 * v3858)
   t35 = concat(0x0, (0x1 & ((v3843 == 1) ? 0x1 : 0x0)))
   t36 = (v3905 ^ v3632)
   t37 = (v3923 ^ v3916)
   t38 = concat(0x0, ((v3937 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3955)
   t40 = (v3964 ^ v3962)
   t41 = (v3968 * v3962)
   t42 = (v3979 >> 0x3c)
   t43 = (v3988 >> 0x20)
   t44 = (v3990 >> (zext<64>(extract<7:0>(v3981)) & 0x3f))
   t45 = zext<?>(v4004)
   t46 = (v3997 ^ v3975)
   t47 = (v4023 * v3962)
   t48 = (v4036 ^ v4034)
   t49 = (v4038 * v4034)
   t50 = (v4049 >> 0x3c)
   t51 = (v4058 >> 0x20)
   t52 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t53 = (v4067 ^ v4045)
   t54 = (v3966 ^ v4081)
   t55 = (v4094 * v4081)
   t56 = (v4105 >> 0x3c)
   t57 = (v4114 >> 0x20)
   t58 = (v4116 >> (zext<64>(extract<7:0>(v4107)) & 0x3f))
   t59 = (v4074 * v4034)
   t60 = (v4123 ^ v4101)
   t61 = (v4134 * v4081)
   t62 = (v4147 ^ v4145)
   t63 = (v4149 * v4145)
   t64 = (v4160 >> 0x3c)
   t65 = (v4169 >> 0x20)
   t66 = (v4171 >> (zext<64>(extract<7:0>(v4162)) & 0x3f))
   t67 = (v4178 ^ v4156)
   t68 = (v4185 * v4145)
   t69 = (v4130 ^ v4030)
   t70 = (v4141 ^ v4030)
   t71 = (v4192 ^ v4030)
   t72 = (v4217 ^ v4210)
   t73 = concat(0x0, ((v4231 == 0) ? 0x1 : 0x0))
   t74 = (v4246 ^ v4203)
   t75 = concat(0x0, ((v4260 == 0) ? 0x1 : 0x0))
   t76 = (v4275 ^ v4196)
   t77 = concat(0x0, ((v4289 == 0) ? 0x1 : 0x0))
   t78 = (v4284 | v4255)
   t79 = (v4304 | v4226)
   t80 = concat(0x0, ((v4323 == 1) ? 0x1 : 0x0))
   t81 = (v4726 | v4728)
   t82 = zext<?>(v4750)
   t83 = zext<?>(v4758)
   t84 = (v4773 * v4766)
   t85 = (v4790 + v4775)
   t86 = (v4802 * v4766)
   t87 = (v4808 + v4804)
   t88 = (v4800 * v2055)
   t89 = (v4810 * v2057)
   t90 = (v5287 ^ v5285)
   t91 = (v5289 * v5285)
   t92 = (v5300 >> 0x3c)
   t93 = (v5309 >> 0x20)
   t94 = (v5311 >> (zext<64>(extract<7:0>(v5302)) & 0x3f))
   t95 = (v5318 ^ v5296)
   t96 = (v5329 * v5285)
   t97 = (v5336 ^ v3632)
   t98 = (v5377 - v5365)
   t99 = (v5389 ^ v5387)
  t100 = (v5391 * v5387)
  t101 = (v5402 >> 0x3c)
  t102 = (v5411 >> 0x20)
  t103 = (v5413 >> (zext<64>(extract<7:0>(v5404)) & 0x3f))
  t104 = (v5427 + v5379)
  t105 = (v5420 ^ v5398)
  t106 = (v5437 * v5387)
  t107 = (v5444 ^ v4030)
  t108 = (v5429 * v4005)
  t109 = (v5502 - v5476)
  t110 = (v5448 + v5510)
  t111 = (v5534 + v5526)
  t112 = (v5595 + v5510)
  t113 = (v5626 + v5618)
  t114 = (v5666 + v5658)
  t115 = (v5697 + v5476)
  t116 = (v5729 + v5721)
  t117 = (v5766 - v5768)
  t118 = concat(extract<63:8>(v5476), 0x0)
  t119 = (v5793 | v3838)
  t120 = concat(0x0, ((v5800 == 0) ? 0x1 : 0x0))
  t121 = (v5804 * v5764)
  t122 = concat(0x0, (((v5800 == 0) ? 0x1 : 0x0) & 0x56))
  t123 = zext<?>(v5834)
  t124 = (v5835 * v5770)
  t125 = (v5837 + v5768)
  t126 = (v5806 - v5841)
  t127 = (v4820 - v5841)
  t128 = (v5770 - v5875)
  t129 = (v5951 * v5953)
  t130 = (v5959 + v5955)
  t131 = (v5961 * v5768)
  t132 = (v5984 | v4291)
  t133 = (v5993 | v5986)
  t134 = (v5995 | v2913)
  t135 = (v6020 * v6018)
  t136 = (v6026 + v6022)
  t137 = (v6028 * v2792)
  t138 = (v6098 * v6100)
  t139 = (v6069 + v6102)
  t140 = (v6090 - v6102)
  t141 = -(v6106)
  t142 = (v6183 * v5953)
  t143 = (v6189 + v6185)
  t144 = (v6191 * v6199)
  t145 = (v6263 & 0xffffffffffffff00)
  t146 = (v6272 | v6265)
  t147 = (v6281 * v6274)
  t148 = (v6287 * v6289)
  t149 = (v6283 + v6261)
  t150 = (v6261 * v6289)
  t151 = (v6297 + v6283)
  t152 = (v6309 * v6295)
  t153 = (v6291 + v6311)
  t154 = (v6301 - v6311)
  t155 = (v6295 - v6311)
  t156 = (v6409 - v6199)
  t157 = (v6419 + v6199)
  t158 = (v6442 + v5369)
  t159 = (v6444 * v6100)
  t160 = -(v6452)
  t161 = (v6476 - v6474)
  t162 = (v6492 + v6484)
  t163 = (v6452 + v5678)
  t164 = (v6518 + v6510)
  t165 = (v6555 + v5448)
  t166 = (v6607 * v6600)
  t167 = (v6613 * v6600)
  t168 = (v6619 + v6615)
  t169 = (v6641 + v6633)
  t170 = (v6609 + v2805)
  t171 = (v6679 + v6671)
  t172 = (v6681 + v5745)
  t173 = extract<63:56>(v2048)
  t174 = extract<55:48>(v2048)
  t175 = extract<47:40>(v2048)
  t176 = extract<39:32>(v2048)
  t177 = extract<31:24>(v2048)
  t178 = extract<23:16>(v2048)
  t179 = extract<15:8>(v2048)
  t180 = extract<63:56>(v2050)
  t181 = extract<55:48>(v2050)
  t182 = extract<47:40>(v2050)
  t183 = extract<39:32>(v2050)
  t184 = extract<31:24>(v2050)
  t185 = extract<23:16>(v2050)
  t186 = extract<15:8>(v2050)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2058)
  t195 = extract<55:48>(v2058)
  t196 = extract<47:40>(v2058)
  t197 = extract<39:32>(v2058)
  t198 = extract<31:24>(v2058)
  t199 = extract<23:16>(v2058)
  t200 = extract<15:8>(v2058)
  t201 = extract<63:56>(v2056)
  t202 = extract<55:48>(v2056)
  t203 = extract<47:40>(v2056)
  t204 = extract<39:32>(v2056)
  t205 = extract<31:24>(v2056)
  t206 = extract<23:16>(v2056)
  t207 = extract<15:8>(v2056)
  t208 = extract<63:56>(v2051)
  t209 = extract<55:48>(v2051)
  t210 = extract<47:40>(v2051)
  t211 = extract<39:32>(v2051)
  t212 = extract<31:24>(v2051)
  t213 = extract<23:16>(v2051)
  t214 = extract<15:8>(v2051)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2055)
  t223 = extract<55:48>(v2055)
  t224 = extract<47:40>(v2055)
  t225 = extract<39:32>(v2055)
  t226 = extract<31:24>(v2055)
  t227 = extract<23:16>(v2055)
  t228 = extract<15:8>(v2055)
  t229 = extract<63:56>(v2057)
  t230 = extract<55:48>(v2057)
  t231 = extract<47:40>(v2057)
  t232 = extract<39:32>(v2057)
  t233 = extract<31:24>(v2057)
  t234 = extract<23:16>(v2057)
  t235 = extract<15:8>(v2057)
  t236 = extract<63:56>(v2403)
  t237 = extract<55:48>(v2403)
  t238 = extract<47:40>(v2403)
  t239 = extract<39:32>(v2403)
  t240 = extract<31:24>(v2403)
  t241 = extract<23:16>(v2403)
  t242 = extract<15:8>(v2403)
  t243 = extract<63:56>(v2059)
  t244 = extract<55:48>(v2059)
  t245 = extract<47:40>(v2059)
  t246 = extract<39:32>(v2059)
  t247 = extract<31:24>(v2059)
  t248 = extract<23:16>(v2059)
  t249 = extract<15:8>(v2059)
  t250 = extract<63:56>(v2049)
  t251 = extract<55:48>(v2049)
  t252 = extract<47:40>(v2049)
  t253 = extract<39:32>(v2049)
  t254 = extract<31:24>(v2049)
  t255 = extract<23:16>(v2049)
  t256 = extract<15:8>(v2049)
  t257 = extract<63:56>(v3575)
  t258 = extract<55:48>(v3575)
  t259 = extract<47:40>(v3575)
  t260 = extract<39:32>(v3575)
  t261 = extract<31:24>(v3575)
  t262 = extract<23:16>(v3575)
  t263 = extract<15:8>(v3575)
  t264 = extract<63:56>(v3632)
  t265 = extract<55:48>(v3632)
  t266 = extract<47:40>(v3632)
  t267 = extract<39:32>(v3632)
  t268 = extract<31:24>(v3632)
  t269 = extract<23:16>(v3632)
  t270 = extract<15:8>(v3632)
  t271 = extract<63:56>(v3838)
  t272 = extract<55:48>(v3838)
  t273 = extract<47:40>(v3838)
  t274 = extract<39:32>(v3838)
  t275 = extract<31:24>(v3838)
  t276 = extract<23:16>(v3838)
  t277 = extract<15:8>(v3838)
  t278 = extract<63:56>(v3932)
  t279 = extract<55:48>(v3932)
  t280 = extract<47:40>(v3932)
  t281 = extract<39:32>(v3932)
  t282 = extract<31:24>(v3932)
  t283 = extract<23:16>(v3932)
  t284 = extract<15:8>(v3932)
  t285 = (0x1 & ((v3843 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v3954)
  t287 = (extract<31:0>(v3952) & v3955)
  t288 = extract<63:56>(v4005)
  t289 = extract<55:48>(v4005)
  t290 = extract<47:40>(v4005)
  t291 = extract<39:32>(v4005)
  t292 = extract<31:24>(v4004)
  t293 = extract<23:16>(v4004)
  t294 = extract<15:8>(v4004)
  t295 = extract<63:56>(v3958)
  t296 = extract<55:48>(v3958)
  t297 = extract<47:40>(v3958)
  t298 = extract<39:32>(v3958)
  t299 = extract<31:24>(v3958)
  t300 = extract<23:16>(v3958)
  t301 = extract<15:8>(v3958)
  t302 = extract<63:56>(v4730)
  t303 = extract<55:48>(v4730)
  t304 = extract<47:40>(v4730)
  t305 = extract<39:32>(v4730)
  t306 = extract<31:24>(v4730)
  t307 = extract<23:16>(v4730)
  t308 = extract<15:8>(v4730)
  t309 = (0x57 & extract<31:0>(v4730))
  t310 = (v4750 & 0x1)
  t311 = extract<63:56>(v4766)
  t312 = extract<55:48>(v4766)
  t313 = extract<47:40>(v4766)
  t314 = extract<39:32>(v4766)
  t315 = extract<31:24>(v4758)
  t316 = extract<23:16>(v4758)
  t317 = extract<15:8>(v4758)
  t318 = extract<63:56>(v5075)
  t319 = extract<55:48>(v5075)
  t320 = extract<47:40>(v5075)
  t321 = extract<39:32>(v5075)
  t322 = extract<31:24>(v5075)
  t323 = extract<23:16>(v5075)
  t324 = extract<15:8>(v5075)
  t325 = extract<63:56>(v5090)
  t326 = extract<55:48>(v5090)
  t327 = extract<47:40>(v5090)
  t328 = extract<39:32>(v5090)
  t329 = extract<31:24>(v5090)
  t330 = extract<23:16>(v5090)
  t331 = extract<15:8>(v5090)
  t332 = extract<63:56>(v5174)
  t333 = extract<55:48>(v5174)
  t334 = extract<47:40>(v5174)
  t335 = extract<39:32>(v5174)
  t336 = extract<31:24>(v5174)
  t337 = extract<23:16>(v5174)
  t338 = extract<15:8>(v5174)
  t339 = extract<63:56>(v5187)
  t340 = extract<55:48>(v5187)
  t341 = extract<47:40>(v5187)
  t342 = extract<39:32>(v5187)
  t343 = extract<31:24>(v5187)
  t344 = extract<23:16>(v5187)
  t345 = extract<15:8>(v5187)
  t346 = extract<63:56>(v5200)
  t347 = extract<55:48>(v5200)
  t348 = extract<47:40>(v5200)
  t349 = extract<39:32>(v5200)
  t350 = extract<31:24>(v5200)
  t351 = extract<23:16>(v5200)
  t352 = extract<15:8>(v5200)
  t353 = extract<63:56>(v5213)
  t354 = extract<55:48>(v5213)
  t355 = extract<47:40>(v5213)
  t356 = extract<39:32>(v5213)
  t357 = extract<31:24>(v5213)
  t358 = extract<23:16>(v5213)
  t359 = extract<15:8>(v5213)
  t360 = extract<63:56>(v5745)
  t361 = extract<55:48>(v5745)
  t362 = extract<47:40>(v5745)
  t363 = extract<39:32>(v5745)
  t364 = extract<31:24>(v5745)
  t365 = extract<23:16>(v5745)
  t366 = extract<15:8>(v5745)
  t367 = (((v5800 == 0) ? 0x1 : 0x0) & 0x56)
  t368 = zext<?>(v5833)
  t369 = extract<63:56>(v5919)
  t370 = extract<55:48>(v5919)
  t371 = extract<47:40>(v5919)
  t372 = extract<39:32>(v5919)
  t373 = extract<31:24>(v5919)
  t374 = extract<23:16>(v5919)
  t375 = extract<15:8>(v5919)
  t376 = extract<63:56>(v5969)
  t377 = extract<55:48>(v5969)
  t378 = extract<47:40>(v5969)
  t379 = extract<39:32>(v5969)
  t380 = extract<31:24>(v5969)
  t381 = extract<23:16>(v5969)
  t382 = extract<15:8>(v5969)
  t383 = extract<63:56>(v6036)
  t384 = extract<55:48>(v6036)
  t385 = extract<47:40>(v6036)
  t386 = extract<39:32>(v6036)
  t387 = extract<31:24>(v6036)
  t388 = extract<23:16>(v6036)
  t389 = extract<15:8>(v6036)
  t390 = extract<63:56>(v6164)
  t391 = extract<55:48>(v6164)
  t392 = extract<47:40>(v6164)
  t393 = extract<39:32>(v6164)
  t394 = extract<31:24>(v6164)
  t395 = extract<23:16>(v6164)
  t396 = extract<15:8>(v6164)
  t397 = extract<63:56>(v6201)
  t398 = extract<55:48>(v6201)
  t399 = extract<47:40>(v6201)
  t400 = extract<39:32>(v6201)
  t401 = extract<31:24>(v6201)
  t402 = extract<23:16>(v6201)
  t403 = extract<15:8>(v6201)
  t404 = extract<63:56>(v6216)
  t405 = extract<55:48>(v6216)
  t406 = extract<47:40>(v6216)
  t407 = extract<39:32>(v6216)
  t408 = extract<31:24>(v6216)
  t409 = extract<23:16>(v6216)
  t410 = extract<15:8>(v6216)
  t411 = extract<63:56>(v6229)
  t412 = extract<55:48>(v6229)
  t413 = extract<47:40>(v6229)
  t414 = extract<39:32>(v6229)
  t415 = extract<31:24>(v6229)
  t416 = extract<23:16>(v6229)
  t417 = extract<15:8>(v6229)
  t418 = extract<63:56>(v6365)
  t419 = extract<55:48>(v6365)
  t420 = extract<47:40>(v6365)
  t421 = extract<39:32>(v6365)
  t422 = extract<31:24>(v6365)
  t423 = extract<23:16>(v6365)
  t424 = extract<15:8>(v6365)
  t425 = extract<63:56>(v6423)
  t426 = extract<55:48>(v6423)
  t427 = extract<47:40>(v6423)
  t428 = extract<39:32>(v6423)
  t429 = extract<31:24>(v6423)
  t430 = extract<23:16>(v6423)
  t431 = extract<15:8>(v6423)
  t432 = extract<63:56>(v6534)
  t433 = extract<55:48>(v6534)
  t434 = extract<47:40>(v6534)
  t435 = extract<39:32>(v6534)
  t436 = extract<31:24>(v6534)
  t437 = extract<23:16>(v6534)
  t438 = extract<15:8>(v6534)
  t439 = extract<63:56>(v6563)
  t440 = extract<55:48>(v6563)
  t441 = extract<47:40>(v6563)
  t442 = extract<39:32>(v6563)
  t443 = extract<31:24>(v6563)
  t444 = extract<23:16>(v6563)
  t445 = extract<15:8>(v6563)
  t446 = extract<7:0>(v6755)
  t447 = (0x2 * extract<7:0>(v6755))
  t448 = (0x3 * extract<7:0>(v6755))
  t449 = (0x4 * extract<7:0>(v6755))
  t450 = (0x5 * extract<7:0>(v6755))
  t451 = (0x6 * extract<7:0>(v6755))
  t452 = (0x7 * extract<7:0>(v6755))
  t453 = (0x8 * extract<7:0>(v6755))
  t454 = (0x9 * extract<7:0>(v6755))
  t455 = (0xa * extract<7:0>(v6755))
  t456 = (0xb * extract<7:0>(v6755))
  t457 = (0xc * extract<7:0>(v6755))
  t458 = (0xd * extract<7:0>(v6755))
  t459 = (0xe * extract<7:0>(v6755))
  t460 = (0xf * extract<7:0>(v6755))
  t461 = (0x10 * extract<7:0>(v6755))
  t462 = (0x11 * extract<7:0>(v6755))
  t463 = (0x12 * extract<7:0>(v6755))
  t464 = (0x13 * extract<7:0>(v6755))
  t465 = (0x14 * extract<7:0>(v6755))
  t466 = (0x15 * extract<7:0>(v6755))
  t467 = (0x16 * extract<7:0>(v6755))
  t468 = (0x17 * extract<7:0>(v6755))
  t469 = (0x18 * extract<7:0>(v6755))
  t470 = (0x19 * extract<7:0>(v6755))
  t471 = (0x1a * extract<7:0>(v6755))
  t472 = (0x1b * extract<7:0>(v6755))
  t473 = (0x1c * extract<7:0>(v6755))
  t474 = (0x1d * extract<7:0>(v6755))
  t475 = (0x1e * extract<7:0>(v6755))
  t476 = (0x1f * extract<7:0>(v6755))
  t477 = (0x20 * extract<7:0>(v6755))
  t478 = (0x21 * extract<7:0>(v6755))
  t479 = (0x22 * extract<7:0>(v6755))
  t480 = (0x23 * extract<7:0>(v6755))
  t481 = (0x24 * extract<7:0>(v6755))
  t482 = (0x25 * extract<7:0>(v6755))
  t483 = (0x26 * extract<7:0>(v6755))
  t484 = (0x27 * extract<7:0>(v6755))
  t485 = (0x28 * extract<7:0>(v6755))
  t486 = (0x29 * extract<7:0>(v6755))
  t487 = (0x2a * extract<7:0>(v6755))
  t488 = (0x2b * extract<7:0>(v6755))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400cfb0f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407fdc55: mov rbp, rsp
    rbp = v2770;

    // 0x1407fdc5f: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1407fdc6e: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1407fdc76: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1407fdc7e: mov rdx, r12
    rdx = v2673;

    // 0x1407fdcd1: imul rsi, r14
    rsi = v2884;

    // 0x1407fdd09: mov rdi, r8
    rdi = v2805;

    // 0x1407fdd0c: mov r15, r8
    r15 = v2805;

    // 0x1407fdd3d: add r10, rax
    r10 = v2956;

    // 0x1407fdd7c: mov rdx, qword ptr [rdx + 0xf0]
    rdx = v2406;

    // 0x1407fdd83: sub rdi, rax
    rdi = v3089;

    // 0x1407fdd93: mov rdi, rax
    rdi = v3109;

    // 0x1407fdd96: mov rax, rdx
    rax = v3097;

    // 0x1407fddca: add rcx, rsi
    rcx = v3130;

    // 0x1407fde00: mov r8, rcx
    r8 = v3160;

    // 0x1407fde0c: mov rax, rcx
    rax = v3160;

    // 0x1407fde45: mov rdi, rcx
    rdi = v3160;

    // 0x1407fde92: mov rsi, rcx
    rsi = v3482;

    // 0x1407fde9c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2943;

    // 0x1407fdeb7: sub rcx, rdx
    rcx = v3533;

    // 0x1407fdec7: add rdx, rsi
    rdx = v3497;

    // 0x1407fdeca: mov r11, qword ptr [rbp - 0x48]
    r11 = v2673;

    // 0x1407fdece: mov rcx, qword ptr [r11 + 0x158]
    rcx = v2059;

    // 0x1407fdedf: mov r8, rcx
    r8 = v3569;

    // 0x1407fdee2: mov r9, rcx
    r9 = v3569;

    // 0x1407fdee5: xor r8, rdi
    r8 = t1;

    // 0x1407fdee8: imul r8, rdi
    r8 = t2;

    // 0x1407fdeec: mov rcx, r8
    rcx = v3584;

    // 0x1407fdeef: shr rcx, 0x3c
    rcx = t3;

    // 0x1407fdef3: mov rsi, r8
    rsi = v3584;

    // 0x1407fdef6: shr rsi, 0x20
    rsi = t4;

    // 0x1407fdefa: shr rsi, cl
    rsi = t5;

    // 0x1407fdf01: add r15, rdx
    r15 = v3559;

    // 0x1407fdf04: xor rsi, r8
    rsi = t6;

    // 0x1407fdf07: imul rsi, rdi
    rsi = t7;

    // 0x1407fdf15: mov r8, r9
    r8 = v3575;

    // 0x1407fdf18: xor r8, rdi
    r8 = t8;

    // 0x1407fdf1b: imul r8, rdi
    r8 = t9;

    // 0x1407fdf1f: mov rcx, r8
    rcx = v3647;

    // 0x1407fdf22: shr rcx, 0x3c
    rcx = t10;

    // 0x1407fdf26: mov rax, r8
    rax = v3647;

    // 0x1407fdf29: shr rax, 0x20
    rax = t11;

    // 0x1407fdf2d: shr rax, cl
    rax = t12;

    // 0x1407fdf30: xor rax, r8
    rax = t13;

    // 0x1407fdf33: imul rax, rdi
    rax = t14;

    // 0x1407fdf37: xor rax, rsi
    rax = t15;

    // 0x1407fdf44: mov r8, r9
    r8 = v3575;

    // 0x1407fdf47: mov r10, r9
    r10 = v3575;

    // 0x1407fdf4e: xor r8, rdi
    r8 = t16;

    // 0x1407fdf51: imul r8, rdi
    r8 = t17;

    // 0x1407fdf55: mov rcx, r8
    rcx = v3718;

    // 0x1407fdf58: shr rcx, 0x3c
    rcx = t18;

    // 0x1407fdf5c: mov r9, r8
    r9 = v3718;

    // 0x1407fdf5f: shr r9, 0x20
    r9 = t19;

    // 0x1407fdf63: shr r9, cl
    r9 = t20;

    // 0x1407fdf70: xor rcx, rax
    rcx = t21;

    // 0x1407fdf73: xor r9, r8
    r9 = t22;

    // 0x1407fdf76: imul r9, rdi
    r9 = t23;

    // 0x1407fdf7a: xor r9, rsi
    r9 = t24;

    // 0x1407fdf8b: xor rdi, r9
    rdi = t25;

    // 0x1407fdfa4: or rdi, rcx
    rdi = t26;

    // 0x1407fdfae: sete al
    rax = t27;

    // 0x1407fdfbb: mov r8, r10
    r8 = v3698;

    // 0x1407fdfbe: xor r8, rdi
    r8 = t28;

    // 0x1407fdfc1: imul r8, rdi
    r8 = t29;

    // 0x1407fdfc5: mov rcx, r8
    rcx = v3869;

    // 0x1407fdfc8: shr rcx, 0x3c
    rcx = t30;

    // 0x1407fdfcc: mov r9, r8
    r9 = v3869;

    // 0x1407fdfcf: shr r9, 0x20
    r9 = t31;

    // 0x1407fdfd3: shr r9, cl
    r9 = t32;

    // 0x1407fdfd6: xor r9, r8
    r9 = t33;

    // 0x1407fdfd9: imul r9, rdi
    r9 = t34;

    // 0x1407fdfdd: and r14b, al
    r14 = t35;

    // 0x1407fdfe0: xor r9, rsi
    r9 = t36;

    // 0x1407fdfef: xor rcx, r9
    rcx = t37;

    // 0x1407fdff9: sete al
    rax = t38;

    // 0x1407fdffc: mov rsi, rax
    rsi = v3950;

    // 0x1407fdfff: movzx edx, r14b
    rdx = t39;

    // 0x1407fe003: mov rax, qword ptr [r11 + 0x50]
    rax = v2054;

    // 0x1407fe007: mov r14, r11
    r14 = v3567;

    // 0x1407fe014: mov r8, rax
    r8 = v3958;

    // 0x1407fe017: mov r11, rax
    r11 = v3958;

    // 0x1407fe01a: xor r8, rdi
    r8 = t40;

    // 0x1407fe01d: imul r8, rdi
    r8 = t41;

    // 0x1407fe021: mov rcx, r8
    rcx = v3975;

    // 0x1407fe024: shr rcx, 0x3c
    rcx = t42;

    // 0x1407fe028: mov r10, r8
    r10 = v3975;

    // 0x1407fe02b: shr r10, 0x20
    r10 = t43;

    // 0x1407fe02f: shr r10, cl
    r10 = t44;

    // 0x1407fe032: and esi, edx
    rsi = t45;

    // 0x1407fe038: xor r10, r8
    r10 = t46;

    // 0x1407fe03b: imul r10, rdi
    r10 = t47;

    // 0x1407fe049: mov rdi, rax
    rdi = v3958;

    // 0x1407fe04c: xor rdi, r8
    rdi = t48;

    // 0x1407fe04f: imul rdi, r8
    rdi = t49;

    // 0x1407fe053: mov rcx, rdi
    rcx = v4045;

    // 0x1407fe056: shr rcx, 0x3c
    rcx = t50;

    // 0x1407fe05a: mov rdx, rdi
    rdx = v4045;

    // 0x1407fe05d: shr rdx, 0x20
    rdx = t51;

    // 0x1407fe061: shr rdx, cl
    rdx = t52;

    // 0x1407fe064: xor rdx, rdi
    rdx = t53;

    // 0x1407fe075: xor r11, r9
    r11 = t54;

    // 0x1407fe078: imul r11, r9
    r11 = t55;

    // 0x1407fe07c: mov rcx, r11
    rcx = v4101;

    // 0x1407fe07f: shr rcx, 0x3c
    rcx = t56;

    // 0x1407fe083: mov rdi, r11
    rdi = v4101;

    // 0x1407fe086: shr rdi, 0x20
    rdi = t57;

    // 0x1407fe08a: shr rdi, cl
    rdi = t58;

    // 0x1407fe08d: imul rdx, r8
    rdx = t59;

    // 0x1407fe091: xor rdi, r11
    rdi = t60;

    // 0x1407fe094: imul rdi, r9
    rdi = t61;

    // 0x1407fe0a2: mov r9, rax
    r9 = v3958;

    // 0x1407fe0a5: xor r9, r8
    r9 = t62;

    // 0x1407fe0a8: imul r9, r8
    r9 = t63;

    // 0x1407fe0ac: mov rcx, r9
    rcx = v4156;

    // 0x1407fe0af: shr rcx, 0x3c
    rcx = t64;

    // 0x1407fe0b3: mov r11, r9
    r11 = v4156;

    // 0x1407fe0b6: shr r11, 0x20
    r11 = t65;

    // 0x1407fe0ba: shr r11, cl
    r11 = t66;

    // 0x1407fe0bd: xor r11, r9
    r11 = t67;

    // 0x1407fe0c0: imul r11, r8
    r11 = t68;

    // 0x1407fe0c4: xor rdx, r10
    rdx = t69;

    // 0x1407fe0c7: xor rdi, r10
    rdi = t70;

    // 0x1407fe0ca: xor r11, r10
    r11 = t71;

    // 0x1407fe0d9: xor rcx, r11
    rcx = t72;

    // 0x1407fe0dc: setne al
    rax = t73;

    // 0x1407fe0f2: xor r8, rdi
    r8 = t74;

    // 0x1407fe0f5: setne al
    rax = t75;

    // 0x1407fe10b: xor rdi, rdx
    rdi = t76;

    // 0x1407fe10e: setne al
    rax = t77;

    // 0x1407fe118: or rdi, r8
    rdi = t78;

    // 0x1407fe11d: or rdi, rcx
    rdi = t79;

    // 0x1407fe120: sete dl
    rdx = t80;

    // 0x1407fe123: mov rsi, rdx
    rsi = v4325;

    // 0x1407fe130: mov r9, qword ptr [rbp - 0x40]
    r9 = v3097;

    // 0x1407fe134: mov rdi, r9
    rdi = v4331;

    // 0x1407fe137: xor rdi, rdx
    rdi = v4329;

    // 0x1407fe13e: mov rcx, rdi
    rcx = v4342;

    // 0x1407fe145: mov rax, rdi
    rax = v4342;

    // 0x1407fe160: mov r8, r9
    r8 = v4331;

    // 0x1407fe163: xor r8, rdi
    r8 = v4382;

    // 0x1407fe16a: mov rcx, r8
    rcx = v4393;

    // 0x1407fe171: mov rdx, r8
    rdx = v4393;

    // 0x1407fe185: mov r11, rax
    r11 = v4378;

    // 0x1407fe192: mov r8, r9
    r8 = v4331;

    // 0x1407fe195: mov rax, r9
    rax = v4331;

    // 0x1407fe198: xor r8, rdi
    r8 = v4442;

    // 0x1407fe19f: mov rcx, r8
    rcx = v4455;

    // 0x1407fe1a6: mov r9, r8
    r9 = v4455;

    // 0x1407fe1c7: mov r8, r11
    r8 = v4440;

    // 0x1407fe1fe: mov r9, rax
    r9 = v4446;

    // 0x1407fe201: xor r9, rbx
    r9 = v4576;

    // 0x1407fe208: mov rcx, r9
    rcx = v4587;

    // 0x1407fe20f: mov r11, r9
    r11 = v4587;

    // 0x1407fe24f: or rax, rcx
    rax = v4668;

    // 0x1407fe259: or rax, rsi
    rax = v4533;

    // 0x1407fe269: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4005;

    // 0x1407fe26d: mov r8, qword ptr [rbp - 0x50]
    r8 = v3820;

    // 0x1407fe271: or rdx, r8
    rdx = t81;

    // 0x1407fe27e: and edi, edx
    rdi = t82;

    // 0x1407fe280: and edi, 1
    rdi = t83;

    // 0x1407fe283: or rdi, rax
    rdi = v4759;

    // 0x1407fe290: imul rcx, rdi
    rcx = t84;

    // 0x1407fe2a5: add rax, rcx
    rax = t85;

    // 0x1407fe2a8: mov r13, rax
    r13 = v4792;

    // 0x1407fe2b5: imul rcx, rdi
    rcx = t86;

    // 0x1407fe2c3: add rsi, rcx
    rsi = t87;

    // 0x1407fe2c6: mov rax, r14
    rax = v3960;

    // 0x1407fe2d7: mov r9, rbx
    r9 = v4820;

    // 0x1407fe2e1: mov rcx, r9
    rcx = v4833;

    // 0x1407fe2e8: mov rdi, r9
    rdi = v4833;

    // 0x1407fe2ff: mov r14, rbx
    r14 = v4820;

    // 0x1407fe309: mov rcx, r14
    rcx = v4880;

    // 0x1407fe310: mov r11, r14
    r11 = v4880;

    // 0x1407fe332: mov r14, rbx
    r14 = v4820;

    // 0x1407fe33c: mov rcx, r14
    rcx = v4942;

    // 0x1407fe343: mov r12, r14
    r12 = v4942;

    // 0x1407fe37b: mov r14, rbx
    r14 = v4820;

    // 0x1407fe385: mov rcx, r14
    rcx = v5019;

    // 0x1407fe38c: mov r12, r14
    r12 = v5019;

    // 0x1407fe3ad: imul r13, qword ptr [rax + 0x100]
    r13 = t88;

    // 0x1407fe3bc: imul rsi, qword ptr [rax + 0x120]
    rsi = t89;

    // 0x1407fe3dd: mov r12, rbx
    r12 = v4820;

    // 0x1407fe3e7: mov rcx, r12
    rcx = v5132;

    // 0x1407fe3ee: mov r13, r12
    r13 = v5132;

    // 0x1407fe3f8: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1407fe3ff: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1407fe407: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x1407fe415: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1407fe423: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1407fe431: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3020;

    // 0x1407fe435: mov r11, qword ptr [rbp - 0x28]
    r11 = v3168;

    // 0x1407fe468: mov rax, qword ptr [rbp - 0x20]
    rax = v3575;

    // 0x1407fe46c: xor rax, rdx
    rax = t90;

    // 0x1407fe46f: imul rax, rdx
    rax = t91;

    // 0x1407fe473: mov rcx, rax
    rcx = v5296;

    // 0x1407fe476: shr rcx, 0x3c
    rcx = t92;

    // 0x1407fe47a: mov r15, rax
    r15 = v5296;

    // 0x1407fe47d: shr r15, 0x20
    r15 = t93;

    // 0x1407fe481: shr r15, cl
    r15 = t94;

    // 0x1407fe488: xor r15, rax
    r15 = t95;

    // 0x1407fe48b: imul r15, rdx
    r15 = t96;

    // 0x1407fe48f: xor r15, qword ptr [rbp - 0x18]
    r15 = t97;

    // 0x1407fe49d: sub r9, r14
    r9 = v5347;

    // 0x1407fe4a7: imul r9, r8
    r9 = v5357;

    // 0x1407fe4ab: sub r15, r14
    r15 = v5340;

    // 0x1407fe4ae: mov rdx, r15
    rdx = v5369;

    // 0x1407fe4b1: sub rdx, r9
    rdx = t98;

    // 0x1407fe4be: mov r12, qword ptr [rbp - 0x68]
    r12 = v3958;

    // 0x1407fe4c2: xor r12, rsi
    r12 = t99;

    // 0x1407fe4c5: imul r12, rsi
    r12 = t100;

    // 0x1407fe4c9: mov rcx, r12
    rcx = v5398;

    // 0x1407fe4cc: shr rcx, 0x3c
    rcx = t101;

    // 0x1407fe4d0: mov r11, r12
    r11 = v5398;

    // 0x1407fe4d3: shr r11, 0x20
    r11 = t102;

    // 0x1407fe4d7: shr r11, cl
    r11 = t103;

    // 0x1407fe4e4: add r8, rdx
    r8 = t104;

    // 0x1407fe4e7: xor r11, r12
    r11 = t105;

    // 0x1407fe4ea: imul r11, rsi
    r11 = t106;

    // 0x1407fe4ee: xor r11, r10
    r11 = t107;

    // 0x1407fe4f1: mov r13, r14
    r13 = v5325;

    // 0x1407fe4fb: imul r8, qword ptr [rbp - 0x38]
    r8 = t108;

    // 0x1407fe500: mov rax, qword ptr [rbp - 0x10]
    rax = v2943;

    // 0x1407fe511: sub r13, r8
    r13 = t109;

    // 0x1407fe514: mov rdi, r13
    rdi = v5510;

    // 0x1407fe51b: lea rax, [r11 + r13]
    rax = t110;

    // 0x1407fe51f: sub rax, rdi
    rax = v5524;

    // 0x1407fe52c: add rsi, rax
    rsi = t111;

    // 0x1407fe539: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3097;

    // 0x1407fe53d: xor rdx, r10
    rdx = v5544;

    // 0x1407fe544: mov rcx, rdx
    rcx = v5555;

    // 0x1407fe54b: mov rax, rdx
    rax = v5555;

    // 0x1407fe552: shr rax, cl
    rax = v5570;

    // 0x1407fe563: add rax, r13
    rax = t112;

    // 0x1407fe566: mov r10, qword ptr [rbp - 0x58]
    r10 = v4533;

    // 0x1407fe572: sub r13, rcx
    r13 = v5510;

    // 0x1407fe57f: add rdx, r13
    rdx = t113;

    // 0x1407fe582: sub rax, rdi
    rax = v5602;

    // 0x1407fe585: sub rax, rsi
    rax = v5636;

    // 0x1407fe588: mov r12, qword ptr [rbp - 0x88]
    r12 = v4668;

    // 0x1407fe593: sub rax, rdx
    rax = v5644;

    // 0x1407fe5a0: add rsi, rax
    rsi = t114;

    // 0x1407fe5a3: mov rax, qword ptr [rbp - 0x60]
    rax = v5161;

    // 0x1407fe5a7: add rax, r14
    rax = v5676;

    // 0x1407fe5b1: add r9, r8
    r9 = t115;

    // 0x1407fe5b4: add r9, rcx
    r9 = v5705;

    // 0x1407fe5b7: add r9, rdx
    r9 = v5713;

    // 0x1407fe5c4: add rax, r9
    rax = t116;

    // 0x1407fe5c7: mov r14, qword ptr [rbp - 0x98]
    r14 = v4650;

    // 0x1407fe5d2: add rax, rsi
    rax = v5731;

    // 0x1407fe5d9: mov r9, qword ptr [rbp - 0x80]
    r9 = v5174;

    // 0x1407fe5dd: mov rdi, r9
    rdi = v5764;

    // 0x1407fe5e0: mov r13, qword ptr [rbp - 0x68]
    r13 = v3958;

    // 0x1407fe5e4: sub rdi, r13
    rdi = t117;

    // 0x1407fe5ea: mov r8b, byte ptr [rbp - 2]
    r8 = t118;

    // 0x1407fe5f4: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3932;

    // 0x1407fe5fb: or rdx, qword ptr [rbp - 0x108]
    rdx = t119;

    // 0x1407fe602: setne sil
    rsi = t120;

    // 0x1407fe610: imul rdx, r9
    rdx = t121;

    // 0x1407fe614: or sil, r8b
    rsi = t120;

    // 0x1407fe617: and sil, cl
    rsi = t122;

    // 0x1407fe61a: mov r9, qword ptr [rbp - 0x18]
    r9 = v5489;

    // 0x1407fe61e: or sil, r9b
    rsi = t122;

    // 0x1407fe621: movzx esi, sil
    rsi = t123;

    // 0x1407fe625: imul rsi, rdi
    rsi = t124;

    // 0x1407fe629: lea r8, [rsi + r13]
    r8 = t125;

    // 0x1407fe62d: sub rdx, r8
    rdx = t126;

    // 0x1407fe634: sub rbx, r8
    rbx = t127;

    // 0x1407fe637: sub rbx, rdx
    rbx = v5855;

    // 0x1407fe63e: add rsi, rdx
    rsi = v5837;

    // 0x1407fe641: sub rdi, rsi
    rdi = t128;

    // 0x1407fe644: add rdx, r8
    rdx = v5841;

    // 0x1407fe647: sub rdi, rbx
    rdi = v5883;

    // 0x1407fe64a: add rdx, rbx
    rdx = v5891;

    // 0x1407fe651: add rdx, rdi
    rdx = v5907;

    // 0x1407fe654: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x1407fe66b: mov rax, qword ptr [rbp - 0xc0]
    rax = v4766;

    // 0x1407fe672: imul rdx, rax
    rdx = t129;

    // 0x1407fe680: add rsi, rdx
    rsi = t130;

    // 0x1407fe683: imul rsi, r13
    rsi = t131;

    // 0x1407fe68c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4233;

    // 0x1407fe693: or rsi, qword ptr [rbp - 0xe8]
    rsi = t132;

    // 0x1407fe69a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4262;

    // 0x1407fe6a1: or rdx, rsi
    rdx = t133;

    // 0x1407fe6a4: or rdx, qword ptr [rbp - 0x78]
    rdx = t134;

    // 0x1407fe6a8: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4681;

    // 0x1407fe6af: or rdx, rbx
    rdx = v6002;

    // 0x1407fe6b2: mov rsi, rdx
    rsi = v6011;

    // 0x1407fe6bf: imul rdx, rsi
    rdx = t135;

    // 0x1407fe6cd: add rsi, rdx
    rsi = t136;

    // 0x1407fe6d0: imul rsi, qword ptr [rbp - 0x120]
    rsi = t137;

    // 0x1407fe6ea: mov r8, qword ptr [rbp - 0x40]
    r8 = v3097;

    // 0x1407fe6ee: mov rsi, r8
    rsi = v6053;

    // 0x1407fe6f5: add rsi, qword ptr [rbp - 0x110]
    rsi = v3482;

    // 0x1407fe6fc: imul rsi, qword ptr [rbp - 0x50]
    rsi = v6061;

    // 0x1407fe719: mov r8, rdx
    r8 = v6090;

    // 0x1407fe71c: mov r10, qword ptr [rbp - 0x38]
    r10 = v4005;

    // 0x1407fe720: imul r8, r10
    r8 = t138;

    // 0x1407fe724: add rsi, r8
    rsi = t139;

    // 0x1407fe727: sub rdx, r8
    rdx = t140;

    // 0x1407fe72a: add rdi, rsi
    rdi = v6106;

    // 0x1407fe72d: neg rsi
    rsi = t141;

    // 0x1407fe734: add rdi, rsi
    rdi = v6122;

    // 0x1407fe737: sub rdx, rsi
    rdx = v6114;

    // 0x1407fe73a: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4699;

    // 0x1407fe745: add rdx, rdi
    rdx = v6142;

    // 0x1407fe75a: imul rdx, rax
    rdx = t142;

    // 0x1407fe768: add rsi, rdx
    rsi = t143;

    // 0x1407fe76b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5187;

    // 0x1407fe772: imul rsi, rcx
    rsi = t144;

    // 0x1407fe77e: mov rax, qword ptr [rbp - 0xb8]
    rax = v5075;

    // 0x1407fe78d: mov rax, qword ptr [rbp - 0xb0]
    rax = v5090;

    // 0x1407fe79c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2807;

    // 0x1407fe7a6: mov rsi, rdx
    rsi = v6251;

    // 0x1407fe7a9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5200;

    // 0x1407fe7b0: mov rax, rdx
    rax = v6261;

    // 0x1407fe7b3: and rax, 0xffffffffffffff00
    rax = t145;

    // 0x1407fe7bd: or rsi, rax
    rsi = t146;

    // 0x1407fe7ca: imul rdi, rsi
    rdi = t147;

    // 0x1407fe7ce: mov rax, rsi
    rax = v6274;

    // 0x1407fe7db: imul rax, rsi
    rax = t148;

    // 0x1407fe7df: lea r8, [rdi + rdx]
    r8 = t149;

    // 0x1407fe7e3: imul rdx, rsi
    rdx = t150;

    // 0x1407fe7e7: add rdx, rdi
    rdx = t151;

    // 0x1407fe7ea: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4730;

    // 0x1407fe7f1: imul rsi, r8
    rsi = t152;

    // 0x1407fe7f5: add rax, rsi
    rax = t153;

    // 0x1407fe7f8: sub rdx, rsi
    rdx = t154;

    // 0x1407fe7fb: sub r8, rsi
    r8 = t155;

    // 0x1407fe7fe: mov rdi, r9
    rdi = v5824;

    // 0x1407fe805: add rax, rdx
    rax = v6315;

    // 0x1407fe808: sub r8, rdx
    r8 = v6331;

    // 0x1407fe80f: add r8, rax
    r8 = v6345;

    // 0x1407fe826: or rdx, r14
    rdx = v6395;

    // 0x1407fe829: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5213;

    // 0x1407fe830: sub rsi, rcx
    rsi = t156;

    // 0x1407fe833: imul rdx, rsi
    rdx = v6411;

    // 0x1407fe837: add rdx, rcx
    rdx = t157;

    // 0x1407fe84c: add rdx, r15
    rdx = t158;

    // 0x1407fe84f: imul rdx, r10
    rdx = t159;

    // 0x1407fe853: mov r9, qword ptr [rbp - 0x30]
    r9 = v5457;

    // 0x1407fe857: sub r9, rdx
    r9 = t160;

    // 0x1407fe85a: mov rsi, r9
    rsi = v6458;

    // 0x1407fe861: mov rcx, rdi
    rcx = v6339;

    // 0x1407fe864: mov rax, qword ptr [rbp - 0x60]
    rax = v5161;

    // 0x1407fe868: sub r9, rsi
    r9 = v6458;

    // 0x1407fe86b: sub r9, rax
    r9 = t161;

    // 0x1407fe878: add rdi, r9
    rdi = t162;

    // 0x1407fe87b: add rdx, qword ptr [rbp - 0x10]
    rdx = t163;

    // 0x1407fe87f: add rdx, rsi
    rdx = v6502;

    // 0x1407fe88c: add rsi, rdx
    rsi = t164;

    // 0x1407fe88f: mov r9, qword ptr [rbp - 0x58]
    r9 = v4533;

    // 0x1407fe897: add rsi, rdi
    rsi = v6520;

    // 0x1407fe8af: add rdx, r11
    rdx = t165;

    // 0x1407fe8c5: or rcx, r10
    rcx = v6100;

    // 0x1407fe8d2: imul rax, rcx
    rax = t166;

    // 0x1407fe8e0: imul rdx, rcx
    rdx = t167;

    // 0x1407fe8ee: add rcx, rdx
    rcx = t168;

    // 0x1407fe8f5: sub rdx, rcx
    rdx = v6615;

    // 0x1407fe902: add rsi, rdx
    rsi = t169;

    // 0x1407fe909: add rax, qword ptr [rbp - 0x118]
    rax = t170;

    // 0x1407fe910: add rax, rcx
    rax = v6655;

    // 0x1407fe913: add rax, rsi
    rax = v6663;

    // 0x1407fe920: add rcx, rax
    rcx = t171;

    // 0x1407fe923: add rcx, qword ptr [rbp - 0x28]
    rcx = t172;

    // 0x1407fe92e: pop rbp
    rbp = v2057;

    // 0x14048e08d: mov rsp, r12
    rsp = v5927;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5919;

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
    r14 = v5969;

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
    rax = v6164;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6201;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6216;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6229;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6365;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6423;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048e09d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t173;
    *(uint8_t*)0x7fff001fee4e = t174;
    *(uint8_t*)0x7fff001fee4d = t175;
    *(uint8_t*)0x7fff001fee4c = t176;
    *(uint8_t*)0x7fff001fee4b = t177;
    *(uint8_t*)0x7fff001fee4a = t178;
    *(uint8_t*)0x7fff001fee49 = t179;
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
    *(uint8_t*)0x7fff001fee77 = t180;
    *(uint8_t*)0x7fff001fee76 = t181;
    *(uint8_t*)0x7fff001fee75 = t182;
    *(uint8_t*)0x7fff001fee74 = t183;
    *(uint8_t*)0x7fff001fee73 = t184;
    *(uint8_t*)0x7fff001fee72 = t185;
    *(uint8_t*)0x7fff001fee71 = t186;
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
    *(uint8_t*)0x7fff001fee97 = t187;
    *(uint8_t*)0x7fff001fee96 = t188;
    *(uint8_t*)0x7fff001fee95 = t189;
    *(uint8_t*)0x7fff001fee94 = t190;
    *(uint8_t*)0x7fff001fee93 = t191;
    *(uint8_t*)0x7fff001fee92 = t192;
    *(uint8_t*)0x7fff001fee91 = t193;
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
    *(uint8_t*)0x7fff001feecf = t194;
    *(uint8_t*)0x7fff001feece = t195;
    *(uint8_t*)0x7fff001feecd = t196;
    *(uint8_t*)0x7fff001feecc = t197;
    *(uint8_t*)0x7fff001feecb = t198;
    *(uint8_t*)0x7fff001feeca = t199;
    *(uint8_t*)0x7fff001feec9 = t200;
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
    *(uint8_t*)0x7fff001fee27 = t201;
    *(uint8_t*)0x7fff001fee26 = t202;
    *(uint8_t*)0x7fff001fee25 = t203;
    *(uint8_t*)0x7fff001fee24 = t204;
    *(uint8_t*)0x7fff001fee23 = t205;
    *(uint8_t*)0x7fff001fee22 = t206;
    *(uint8_t*)0x7fff001fee21 = t207;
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
    *(uint8_t*)0x7fff001fef2f = t208;
    *(uint8_t*)0x7fff001fef2e = t209;
    *(uint8_t*)0x7fff001fef2d = t210;
    *(uint8_t*)0x7fff001fef2c = t211;
    *(uint8_t*)0x7fff001fef2b = t212;
    *(uint8_t*)0x7fff001fef2a = t213;
    *(uint8_t*)0x7fff001fef29 = t214;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t215;
    *(uint8_t*)0x7fff001fef3e = t216;
    *(uint8_t*)0x7fff001fef3d = t217;
    *(uint8_t*)0x7fff001fef3c = t218;
    *(uint8_t*)0x7fff001fef3b = t219;
    *(uint8_t*)0x7fff001fef3a = t220;
    *(uint8_t*)0x7fff001fef39 = t221;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t222;
    *(uint8_t*)0x7fff001fef46 = t223;
    *(uint8_t*)0x7fff001fef45 = t224;
    *(uint8_t*)0x7fff001fef44 = t225;
    *(uint8_t*)0x7fff001fef43 = t226;
    *(uint8_t*)0x7fff001fef42 = t227;
    *(uint8_t*)0x7fff001fef41 = t228;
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
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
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
    *(uint8_t*)0x7fff001fef97 = t236;
    *(uint8_t*)0x7fff001fef96 = t237;
    *(uint8_t*)0x7fff001fef95 = t238;
    *(uint8_t*)0x7fff001fef94 = t239;
    *(uint8_t*)0x7fff001fef93 = t240;
    *(uint8_t*)0x7fff001fef92 = t241;
    *(uint8_t*)0x7fff001fef91 = t242;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t243;
    *(uint8_t*)0x7fff001fef9e = t244;
    *(uint8_t*)0x7fff001fef9d = t245;
    *(uint8_t*)0x7fff001fef9c = t246;
    *(uint8_t*)0x7fff001fef9b = t247;
    *(uint8_t*)0x7fff001fef9a = t248;
    *(uint8_t*)0x7fff001fef99 = t249;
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
    *(uint8_t*)0x7fff001fefb7 = t250;
    *(uint8_t*)0x7fff001fefb6 = t251;
    *(uint8_t*)0x7fff001fefb5 = t252;
    *(uint8_t*)0x7fff001fefb4 = t253;
    *(uint8_t*)0x7fff001fefb3 = t254;
    *(uint8_t*)0x7fff001fefb2 = t255;
    *(uint8_t*)0x7fff001fefb1 = t256;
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

    // 0x140462e33: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400cfb20: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400cfb31: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407fdc54: push rbp
    *(uint8_t*)0x7fff001fee37 = t229;
    *(uint8_t*)0x7fff001fee36 = t230;
    *(uint8_t*)0x7fff001fee35 = t231;
    *(uint8_t*)0x7fff001fee34 = t232;
    *(uint8_t*)0x7fff001fee33 = t233;
    *(uint8_t*)0x7fff001fee32 = t234;
    *(uint8_t*)0x7fff001fee31 = t235;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407fdc67: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x1407fdc81: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1407fdc8f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x27fe78b7110273bd;

    // 0x1407fdc92: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1407fdca3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x27fe78b7110273be;

    // 0x1407fdce2: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xf657c05ee5cb6079;

    // 0x1407fdce9: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2913;

    // 0x1407fdcfa: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xf657c05ee5cb607a;

    // 0x1407fdd01: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2943;

    // 0x1407fdd0f: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x1407fdd40: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3020;

    // 0x1407fdd4e: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xf405c01fa48d4611;

    // 0x1407fdd51: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1407fdd62: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xf405c01fa48d4612;

    // 0x1407fddb8: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3097;

    // 0x1407fddd1: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3168;

    // 0x1407fde1b: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407fde22: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x63fccee;

    // 0x1407fde53: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407fde69: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x9d4d246;

    // 0x1407fde95: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xe1;
    *(uint8_t*)0x7fff001fed26 = 0x9d;
    *(uint8_t*)0x7fff001fed25 = 0x4d;
    *(uint8_t*)0x7fff001fed24 = 0x24;
    *(uint8_t*)0x7fff001fed23 = 0x66;
    *(uint8_t*)0x7fff001fed22 = 0x3f;
    *(uint8_t*)0x7fff001fed21 = 0xcc;
    *(uint64_t*)0x7fff001fed20 = v3482;

    // 0x1407fdf4a: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t257;
    *(uint8_t*)0x7fff001fee16 = t258;
    *(uint8_t*)0x7fff001fee15 = t259;
    *(uint8_t*)0x7fff001fee14 = t260;
    *(uint8_t*)0x7fff001fee13 = t261;
    *(uint8_t*)0x7fff001fee12 = t262;
    *(uint8_t*)0x7fff001fee11 = t263;
    *(uint64_t*)0x7fff001fee10 = v3575;

    // 0x1407fdf7d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t264;
    *(uint8_t*)0x7fff001fee1e = t265;
    *(uint8_t*)0x7fff001fee1d = t266;
    *(uint8_t*)0x7fff001fee1c = t267;
    *(uint8_t*)0x7fff001fee1b = t268;
    *(uint8_t*)0x7fff001fee1a = t269;
    *(uint8_t*)0x7fff001fee19 = t270;
    *(uint64_t*)0x7fff001fee18 = v3632;

    // 0x1407fdf93: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x56;

    // 0x1407fdf99: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x80;
    *(uint8_t*)0x7fff001fedc6 = 0xa7;
    *(uint8_t*)0x7fff001fedc5 = 0xbe;
    *(uint8_t*)0x7fff001fedc4 = 0x40;
    *(uint8_t*)0x7fff001fedc3 = 0x52;
    *(uint8_t*)0x7fff001fedc2 = 0xa0;
    *(uint8_t*)0x7fff001fedc1 = 0x39;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x1407fdfa0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3820;

    // 0x1407fdfa7: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t271;
    *(uint8_t*)0x7fff001fed2e = t272;
    *(uint8_t*)0x7fff001fed2d = t273;
    *(uint8_t*)0x7fff001fed2c = t274;
    *(uint8_t*)0x7fff001fed2b = t275;
    *(uint8_t*)0x7fff001fed2a = t276;
    *(uint8_t*)0x7fff001fed29 = t277;
    *(uint64_t*)0x7fff001fed28 = v3838;

    // 0x1407fdff2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t278;
    *(uint8_t*)0x7fff001fed36 = t279;
    *(uint8_t*)0x7fff001fed35 = t280;
    *(uint8_t*)0x7fff001fed34 = t281;
    *(uint8_t*)0x7fff001fed33 = t282;
    *(uint8_t*)0x7fff001fed32 = t283;
    *(uint8_t*)0x7fff001fed31 = t284;
    *(uint64_t*)0x7fff001fed30 = v3932;

    // 0x1407fdfff: movzx edx, r14b
    *(bytes<0>*)<sym> = t285;
    *(bytes<0>*)<sym> = t286;

    // 0x1407fe032: and esi, edx
    *(bytes<0>*)<sym> = t287;

    // 0x1407fe034: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t288;
    *(uint8_t*)0x7fff001fedfe = t289;
    *(uint8_t*)0x7fff001fedfd = t290;
    *(uint8_t*)0x7fff001fedfc = t291;
    *(uint8_t*)0x7fff001fedfb = t292;
    *(uint8_t*)0x7fff001fedfa = t293;
    *(uint8_t*)0x7fff001fedf9 = t294;
    *(uint64_t*)0x7fff001fedf8 = v4005;

    // 0x1407fe071: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t295;
    *(uint8_t*)0x7fff001fedce = t296;
    *(uint8_t*)0x7fff001fedcd = t297;
    *(uint8_t*)0x7fff001fedcc = t298;
    *(uint8_t*)0x7fff001fedcb = t299;
    *(uint8_t*)0x7fff001fedca = t300;
    *(uint8_t*)0x7fff001fedc9 = t301;
    *(uint64_t*)0x7fff001fedc8 = v3958;

    // 0x1407fe0df: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4233;

    // 0x1407fe0f8: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4262;

    // 0x1407fe111: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4291;

    // 0x1407fe1ca: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xcb;
    *(uint8_t*)0x7fff001feda6 = 0x9a;
    *(uint8_t*)0x7fff001feda5 = 0xcf;
    *(uint8_t*)0x7fff001feda4 = 0x73;
    *(uint8_t*)0x7fff001feda3 = 0x36;
    *(uint8_t*)0x7fff001feda2 = 0x6;
    *(uint8_t*)0x7fff001feda1 = 0xae;
    *(uint64_t*)0x7fff001feda0 = v4440;

    // 0x1407fe1e0: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4533;

    // 0x1407fe22d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x17990245d839a289;

    // 0x1407fe23e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4650;

    // 0x1407fe248: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4668;

    // 0x1407fe252: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4681;

    // 0x1407fe25c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4699;

    // 0x1407fe274: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t302;
    *(uint8_t*)0x7fff001fed56 = t303;
    *(uint8_t*)0x7fff001fed55 = t304;
    *(uint8_t*)0x7fff001fed54 = t305;
    *(uint8_t*)0x7fff001fed53 = t306;
    *(uint8_t*)0x7fff001fed52 = t307;
    *(uint8_t*)0x7fff001fed51 = t308;
    *(uint64_t*)0x7fff001fed50 = v4730;

    // 0x1407fe27e: and edi, edx
    *(bytes<0>*)<sym> = t309;

    // 0x1407fe280: and edi, 1
    *(bytes<0>*)<sym> = t310;

    // 0x1407fe294: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t311;
    *(uint8_t*)0x7fff001fed76 = t312;
    *(uint8_t*)0x7fff001fed75 = t313;
    *(uint8_t*)0x7fff001fed74 = t314;
    *(uint8_t*)0x7fff001fed73 = t315;
    *(uint8_t*)0x7fff001fed72 = t316;
    *(uint8_t*)0x7fff001fed71 = t317;
    *(uint64_t*)0x7fff001fed70 = v4766;

    // 0x1407fe3b5: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t318;
    *(uint8_t*)0x7fff001fed7e = t319;
    *(uint8_t*)0x7fff001fed7d = t320;
    *(uint8_t*)0x7fff001fed7c = t321;
    *(uint8_t*)0x7fff001fed7b = t322;
    *(uint8_t*)0x7fff001fed7a = t323;
    *(uint8_t*)0x7fff001fed79 = t324;
    *(uint64_t*)0x7fff001fed78 = v5075;

    // 0x1407fe3c4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t325;
    *(uint8_t*)0x7fff001fed86 = t326;
    *(uint8_t*)0x7fff001fed85 = t327;
    *(uint8_t*)0x7fff001fed84 = t328;
    *(uint8_t*)0x7fff001fed83 = t329;
    *(uint8_t*)0x7fff001fed82 = t330;
    *(uint8_t*)0x7fff001fed81 = t331;
    *(uint64_t*)0x7fff001fed80 = v5090;

    // 0x1407fe3fb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x9a;
    *(uint8_t*)0x7fff001fedd6 = 0xea;
    *(uint8_t*)0x7fff001fedd5 = 0x36;
    *(uint8_t*)0x7fff001fedd4 = 0xa2;
    *(uint8_t*)0x7fff001fedd3 = 0x72;
    *(uint8_t*)0x7fff001fedd2 = 0x15;
    *(uint8_t*)0x7fff001fedd1 = 0x6e;
    *(uint64_t*)0x7fff001fedd0 = v5161;

    // 0x1407fe403: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t332;
    *(uint8_t*)0x7fff001fedb6 = t333;
    *(uint8_t*)0x7fff001fedb5 = t334;
    *(uint8_t*)0x7fff001fedb4 = t335;
    *(uint8_t*)0x7fff001fedb3 = t336;
    *(uint8_t*)0x7fff001fedb2 = t337;
    *(uint8_t*)0x7fff001fedb1 = t338;
    *(uint64_t*)0x7fff001fedb0 = v5174;

    // 0x1407fe40e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t339;
    *(uint8_t*)0x7fff001fed96 = t340;
    *(uint8_t*)0x7fff001fed95 = t341;
    *(uint8_t*)0x7fff001fed94 = t342;
    *(uint8_t*)0x7fff001fed93 = t343;
    *(uint8_t*)0x7fff001fed92 = t344;
    *(uint8_t*)0x7fff001fed91 = t345;
    *(uint64_t*)0x7fff001fed90 = v5187;

    // 0x1407fe41c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t346;
    *(uint8_t*)0x7fff001fed8e = t347;
    *(uint8_t*)0x7fff001fed8d = t348;
    *(uint8_t*)0x7fff001fed8c = t349;
    *(uint8_t*)0x7fff001fed8b = t350;
    *(uint8_t*)0x7fff001fed8a = t351;
    *(uint8_t*)0x7fff001fed89 = t352;
    *(uint64_t*)0x7fff001fed88 = v5200;

    // 0x1407fe42a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t353;
    *(uint8_t*)0x7fff001fed6e = t354;
    *(uint8_t*)0x7fff001fed6d = t355;
    *(uint8_t*)0x7fff001fed6c = t356;
    *(uint8_t*)0x7fff001fed6b = t357;
    *(uint8_t*)0x7fff001fed6a = t358;
    *(uint8_t*)0x7fff001fed69 = t359;
    *(uint64_t*)0x7fff001fed68 = v5213;

    // 0x1407fe439: mov qword ptr [r11 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v3617;

    // 0x1407fe454: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa9a1ec486f9ba064;

    // 0x1407fe4f7: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5457;

    // 0x1407fe50a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5489;

    // 0x1407fe5aa: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x9a;
    *(uint8_t*)0x7fff001fee26 = 0xea;
    *(uint8_t*)0x7fff001fee25 = 0x36;
    *(uint8_t*)0x7fff001fee24 = 0xa2;
    *(uint8_t*)0x7fff001fee23 = 0x72;
    *(uint8_t*)0x7fff001fee22 = 0x15;
    *(uint8_t*)0x7fff001fee21 = 0x6e;
    *(uint64_t*)0x7fff001fee20 = v5678;

    // 0x1407fe5d5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t360;
    *(uint8_t*)0x7fff001fee0e = t361;
    *(uint8_t*)0x7fff001fee0d = t362;
    *(uint8_t*)0x7fff001fee0c = t363;
    *(uint8_t*)0x7fff001fee0b = t364;
    *(uint8_t*)0x7fff001fee0a = t365;
    *(uint8_t*)0x7fff001fee09 = t366;
    *(uint64_t*)0x7fff001fee08 = v5745;

    // 0x1407fe621: movzx esi, sil
    *(bytes<0>*)<sym> = t367;
    *(bytes<0>*)<sym> = t368;

    // 0x1407fe658: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t360;
    *(uint8_t*)0x7fff001fee46 = t361;
    *(uint8_t*)0x7fff001fee45 = t362;
    *(uint8_t*)0x7fff001fee44 = t363;
    *(uint8_t*)0x7fff001fee43 = t364;
    *(uint8_t*)0x7fff001fee42 = t365;
    *(uint8_t*)0x7fff001fee41 = t366;
    *(uint64_t*)0x7fff001fee40 = v5745;

    // 0x1407fe65c: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
    *(uint64_t*)0x7fff001fee48 = v5919;

    // 0x1407fe687: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t376;
    *(uint8_t*)0x7fff001fee96 = t377;
    *(uint8_t*)0x7fff001fee95 = t378;
    *(uint8_t*)0x7fff001fee94 = t379;
    *(uint8_t*)0x7fff001fee93 = t380;
    *(uint8_t*)0x7fff001fee92 = t381;
    *(uint8_t*)0x7fff001fee91 = t382;
    *(uint64_t*)0x7fff001fee90 = v5969;

    // 0x1407fe6d8: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t383;
    *(uint8_t*)0x7fff001feeee = t384;
    *(uint8_t*)0x7fff001feeed = t385;
    *(uint8_t*)0x7fff001feeec = t386;
    *(uint8_t*)0x7fff001feeeb = t387;
    *(uint8_t*)0x7fff001feeea = t388;
    *(uint8_t*)0x7fff001feee9 = t389;
    *(uint64_t*)0x7fff001feee8 = v6036;

    // 0x1407fe748: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t390;
    *(uint8_t*)0x7fff001fef36 = t391;
    *(uint8_t*)0x7fff001fef35 = t392;
    *(uint8_t*)0x7fff001fef34 = t393;
    *(uint8_t*)0x7fff001fef33 = t394;
    *(uint8_t*)0x7fff001fef32 = t395;
    *(uint8_t*)0x7fff001fef31 = t396;
    *(uint64_t*)0x7fff001fef30 = v6164;

    // 0x1407fe776: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t397;
    *(uint8_t*)0x7fff001fef3e = t398;
    *(uint8_t*)0x7fff001fef3d = t399;
    *(uint8_t*)0x7fff001fef3c = t400;
    *(uint8_t*)0x7fff001fef3b = t401;
    *(uint8_t*)0x7fff001fef3a = t402;
    *(uint8_t*)0x7fff001fef39 = t403;
    *(uint64_t*)0x7fff001fef38 = v6201;

    // 0x1407fe785: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t404;
    *(uint8_t*)0x7fff001fef46 = t405;
    *(uint8_t*)0x7fff001fef45 = t406;
    *(uint8_t*)0x7fff001fef44 = t407;
    *(uint8_t*)0x7fff001fef43 = t408;
    *(uint8_t*)0x7fff001fef42 = t409;
    *(uint8_t*)0x7fff001fef41 = t410;
    *(uint64_t*)0x7fff001fef40 = v6216;

    // 0x1407fe794: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t411;
    *(uint8_t*)0x7fff001fef66 = t412;
    *(uint8_t*)0x7fff001fef65 = t413;
    *(uint8_t*)0x7fff001fef64 = t414;
    *(uint8_t*)0x7fff001fef63 = t415;
    *(uint8_t*)0x7fff001fef62 = t416;
    *(uint8_t*)0x7fff001fef61 = t417;
    *(uint64_t*)0x7fff001fef60 = v6229;

    // 0x1407fe812: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t418;
    *(uint8_t*)0x7fff001fef96 = t419;
    *(uint8_t*)0x7fff001fef95 = t420;
    *(uint8_t*)0x7fff001fef94 = t421;
    *(uint8_t*)0x7fff001fef93 = t422;
    *(uint8_t*)0x7fff001fef92 = t423;
    *(uint8_t*)0x7fff001fef91 = t424;
    *(uint64_t*)0x7fff001fef90 = v6365;

    // 0x1407fe83a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t425;
    *(uint8_t*)0x7fff001fefb6 = t426;
    *(uint8_t*)0x7fff001fefb5 = t427;
    *(uint8_t*)0x7fff001fefb4 = t428;
    *(uint8_t*)0x7fff001fefb3 = t429;
    *(uint8_t*)0x7fff001fefb2 = t430;
    *(uint8_t*)0x7fff001fefb1 = t431;
    *(uint64_t*)0x7fff001fefb0 = v6423;

    // 0x1407fe89a: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t432;
    *(uint8_t*)0x7fff001fefde = t433;
    *(uint8_t*)0x7fff001fefdd = t434;
    *(uint8_t*)0x7fff001fefdc = t435;
    *(uint8_t*)0x7fff001fefdb = t436;
    *(uint8_t*)0x7fff001fefda = t437;
    *(uint8_t*)0x7fff001fefd9 = t438;
    *(uint64_t*)0x7fff001fefd8 = v6534;

    // 0x1407fe8b2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t439;
    *(uint8_t*)0x7fff001fefe6 = t440;
    *(uint8_t*)0x7fff001fefe5 = t441;
    *(uint8_t*)0x7fff001fefe4 = t442;
    *(uint8_t*)0x7fff001fefe3 = t443;
    *(uint8_t*)0x7fff001fefe2 = t444;
    *(uint8_t*)0x7fff001fefe1 = t445;
    *(uint64_t*)0x7fff001fefe0 = v6563;

    // 0x14048e090: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x14048e095;

    // 0x14048e09d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x14048e0a1;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t446;
    *(uint8_t*)0xe19d4d24663fccee = t446;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t447;
    *(uint8_t*)0xe19d4d24663fccee = t447;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t448;
    *(uint8_t*)0xe19d4d24663fccee = t448;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t449;
    *(uint8_t*)0xe19d4d24663fccee = t449;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t450;
    *(uint8_t*)0xe19d4d24663fccee = t450;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t451;
    *(uint8_t*)0xe19d4d24663fccee = t451;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t452;
    *(uint8_t*)0xe19d4d24663fccee = t452;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t453;
    *(uint8_t*)0xe19d4d24663fccee = t453;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t454;
    *(uint8_t*)0xe19d4d24663fccee = t454;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t455;
    *(uint8_t*)0xe19d4d24663fccee = t455;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t456;
    *(uint8_t*)0xe19d4d24663fccee = t456;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t457;
    *(uint8_t*)0xe19d4d24663fccee = t457;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t458;
    *(uint8_t*)0xe19d4d24663fccee = t458;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t459;
    *(uint8_t*)0xe19d4d24663fccee = t459;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t460;
    *(uint8_t*)0xe19d4d24663fccee = t460;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t461;
    *(uint8_t*)0xe19d4d24663fccee = t461;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t462;
    *(uint8_t*)0xe19d4d24663fccee = t462;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t463;
    *(uint8_t*)0xe19d4d24663fccee = t463;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t464;
    *(uint8_t*)0xe19d4d24663fccee = t464;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t465;
    *(uint8_t*)0xe19d4d24663fccee = t465;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t466;
    *(uint8_t*)0xe19d4d24663fccee = t466;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t467;
    *(uint8_t*)0xe19d4d24663fccee = t467;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t468;
    *(uint8_t*)0xe19d4d24663fccee = t468;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t469;
    *(uint8_t*)0xe19d4d24663fccee = t469;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t470;
    *(uint8_t*)0xe19d4d24663fccee = t470;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t471;
    *(uint8_t*)0xe19d4d24663fccee = t471;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t472;
    *(uint8_t*)0xe19d4d24663fccee = t472;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t473;
    *(uint8_t*)0xe19d4d24663fccee = t473;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t474;
    *(uint8_t*)0xe19d4d24663fccee = t474;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t475;
    *(uint8_t*)0xe19d4d24663fccee = t475;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t476;
    *(uint8_t*)0xe19d4d24663fccee = t476;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t477;
    *(uint8_t*)0xe19d4d24663fccee = t477;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t478;
    *(uint8_t*)0xe19d4d24663fccee = t478;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t479;
    *(uint8_t*)0xe19d4d24663fccee = t479;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t480;
    *(uint8_t*)0xe19d4d24663fccee = t480;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t481;
    *(uint8_t*)0xe19d4d24663fccee = t481;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t482;
    *(uint8_t*)0xe19d4d24663fccee = t482;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t483;
    *(uint8_t*)0xe19d4d24663fccee = t483;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t484;
    *(uint8_t*)0xe19d4d24663fccee = t484;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t485;
    *(uint8_t*)0xe19d4d24663fccee = t485;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t486;
    *(uint8_t*)0xe19d4d24663fccee = t486;

    // 0xe19d4d24663fcd40: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t487;
    *(uint8_t*)0xe19d4d24663fccee = t487;

    // 0xe19d4d24663fcd42: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t488;
    *(uint8_t*)0xe19d4d24663fccee = t488;
```
