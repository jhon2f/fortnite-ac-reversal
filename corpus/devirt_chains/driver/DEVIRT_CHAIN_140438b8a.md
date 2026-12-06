# Devirtualized pseudocode — chain driver_140438b8a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140438b8a` |
| seed | `0x673dd63eaba9320` |
| insns_emulated | `4000` |
| expected_insns | `1507` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb52ae951f1863bf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1401 |
| raw mem_writes | 6263 |
| stmts after lifting | 2882 |
| constant-only writes before fold | 1806 |
| constant-only writes after fold  | 1806 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 1073 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xeb52ae951f1850c1
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb52ae951f1863c1
```

## CSE common sub-expressions

```
    t1 = (v3967 - v3969)
    t2 = (v3989 + v3969)
    t3 = concat(v4004, v4005, v4006, v4007, v4008, v4009, v4010, v4062)
    t4 = zext<?>(v4133)
    t5 = zext<?>(v4136)
    t6 = zext<?>(v4144)
    t7 = zext<?>(v4147)
    t8 = (v4155 >> 0x15)
    t9 = zext<?>(v4166)
   t10 = zext<?>(v4169)
   t11 = zext<?>(v4185)
   t12 = (v4186 << 0x15)
   t13 = (v4148 | v4196)
   t14 = zext<?>(v4210)
   t15 = (v4218 >> 0x2a)
   t16 = zext<?>(v4240)
   t17 = zext<?>(v4243)
   t18 = zext<?>(v4259)
   t19 = (v4260 << 0x2a)
   t20 = (v4203 & v4277)
   t21 = (v4279 | v4270)
   t22 = zext<?>(v4293)
   t23 = (v4301 >> 0x3f)
   t24 = concat(extract<63:8>(v4294), (((~(v4312) & ~(v4316)) == 1) ? 0x1 : 0x0))
   t25 = concat(extract<63:8>(v4294), ((((~(v4312) & ~(v4316)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4303)))
   t26 = zext<?>(v4328)
   t27 = (v4329 << 0x3f)
   t28 = ((extract<0:0>((v4286 >> 0x3f)) == 0) ? v4286 : (v4286 & (v4286 - 0x8000000000000000)))
   t29 = (v4339 | v4331)
   t30 = concat(extract<63:8>(v4331), 0x0)
   t31 = concat(extract<63:8>(v4331), 0x1)
   t32 = (v4357 - v4341)
   t33 = (v5923 ^ v5919)
   t34 = (v5925 * v5919)
   t35 = (v5936 >> 0x3c)
   t36 = (v5945 >> 0x20)
   t37 = (v5947 >> (zext<64>(extract<7:0>(v5938)) & 0x3f))
   t38 = (v5963 ^ v5961)
   t39 = (v5965 * v5961)
   t40 = (v5976 >> 0x3c)
   t41 = (v5985 >> 0x20)
   t42 = (v5987 >> (zext<64>(extract<7:0>(v5978)) & 0x3f))
   t43 = (v5954 ^ v5932)
   t44 = (v6001 * v5919)
   t45 = (v5994 ^ v5972)
   t46 = (v6012 * v5961)
   t47 = (v6025 ^ v6023)
   t48 = (v6027 * v6023)
   t49 = (v6038 >> 0x3c)
   t50 = (v6047 >> 0x20)
   t51 = (v6049 >> (zext<64>(extract<7:0>(v6040)) & 0x3f))
   t52 = (v6056 ^ v6034)
   t53 = (v6063 * v6023)
   t54 = (v6070 ^ v6019)
   t55 = (v6083 ^ v6081)
   t56 = (v6085 * v6081)
   t57 = (v6096 >> 0x3c)
   t58 = (v6105 >> 0x20)
   t59 = (v6107 >> (zext<64>(extract<7:0>(v6098)) & 0x3f))
   t60 = (v6121 ^ v6074)
   t61 = (v6114 ^ v6092)
   t62 = (v6130 * v6081)
   t63 = (v6137 ^ v6019)
   t64 = (v6148 ^ v6141)
   t65 = (v6008 ^ v6019)
   t66 = (v6175 + v6157)
   t67 = (v6150 | v6123)
   t68 = concat(0x0, ((v6197 == 1) ? 0x1 : 0x0))
   t69 = (v6203 ^ v6201)
   t70 = (v6205 * v6201)
   t71 = (v6216 >> 0x3c)
   t72 = (v6225 >> 0x20)
   t73 = (v6227 >> (zext<64>(extract<7:0>(v6218)) & 0x3f))
   t74 = (v6234 ^ v6212)
   t75 = (v6241 * v6201)
   t76 = (v6248 ^ v6019)
   t77 = concat(0x0, ((v6274 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v6322)
   t79 = (v6177 * v6330)
   t80 = (v6529 - v6488)
   t81 = (v6539 + v6488)
   t82 = (v6732 - v6724)
   t83 = (v6742 + v6734)
   t84 = (v6984 - v6798)
   t85 = (v7202 - v6798)
   t86 = (v7204 - v7007)
   t87 = (v7220 + v7212)
   t88 = (v7434 + v6798)
   t89 = (v7444 - v7436)
   t90 = (v7633 - v6798)
   t91 = (v7635 - v7007)
   t92 = (v7651 - v7467)
   t93 = (v7667 + v7659)
   t94 = (v7436 + v3037)
   t95 = (v7686 + v7467)
   t96 = (v7702 + v7694)
   t97 = (v8058 - v8051)
   t98 = (v8068 + v8051)
   t99 = (v8101 & 0xffffffffffffff00)
  t100 = (v8103 - v8072)
  t101 = (v8110 + v8118)
  t102 = (v8128 * v8099)
  t103 = (v8099 - v8072)
  t104 = -(v8072)
  t105 = (v8134 - v8200)
  t106 = (v8200 + v8072)
  t107 = (v8130 - v8072)
  t108 = (v8226 - v8196)
  t109 = (v8234 - v8196)
  t110 = (v8264 + v8290)
  t111 = (v8280 - v8290)
  t112 = (v8409 - v8411)
  t113 = (v8413 + v8421)
  t114 = (v8466 - v8411)
  t115 = (v8474 + v8421)
  t116 = (v8490 - v8524)
  t117 = (v8498 + v8524)
  t118 = (v8536 + v8564)
  t119 = (v8692 - v8685)
  t120 = (v8702 + v8694)
  t121 = (v8779 - v8772)
  t122 = (v8789 + v8781)
  t123 = (v8832 - v3193)
  t124 = -(v9261)
  t125 = (v8834 - v9291)
  t126 = (v9307 * v3154)
  t127 = (v9309 - v9261)
  t128 = (v9319 - v9315)
  t129 = (v9327 - v9287)
  t130 = (v9287 + v9261)
  t131 = (v9343 + v9315)
  t132 = (v9402 * v6323)
  t133 = (v9400 - v9404)
  t134 = (v9408 + v9392)
  t135 = (v9416 - v9377)
  t136 = (v9404 + v9377)
  t137 = (v9418 - v9446)
  t138 = (v9464 - v9434)
  t139 = (v9471 - v9446)
  t140 = (v9495 + v9487)
  t141 = (v9426 - v9446)
  t142 = (v9525 + v9517)
  t143 = (v9434 + v9446)
  t144 = (v9559 - v9505)
  t145 = (v9535 - v9505)
  t146 = (v9551 + v9505)
  t147 = (v9569 - v9585)
  t148 = (v9577 + v9585)
  t149 = (v9605 + v9597)
  t150 = concat(extract<63:8>(v9619), 0x0)
  t151 = (v9954 - v9947)
  t152 = (v9964 + v9947)
  t153 = (v10072 - v6157)
  t154 = (v10082 + v10074)
  t155 = (v10114 * v6323)
  t156 = (v10120 + v10116)
  t157 = (v10142 * v10144)
  t158 = (v10144 - v10134)
  t159 = (v10116 - v10130)
  t160 = (v10172 + v10164)
  t161 = (v10146 - v10134)
  t162 = (v10319 - v10329)
  t163 = (v10384 - v10376)
  t164 = (v10394 + v10386)
  t165 = (v10408 - v10376)
  t166 = (v10428 + v10426)
  t167 = (v10376 + v3037)
  t168 = (v10454 + v10446)
  t169 = (v10487 * v6323)
  t170 = (v10501 + v10493)
  t171 = (v10493 - v10511)
  t172 = (v10523 + v10515)
  t173 = (v10545 + v10537)
  t174 = (v10537 - v10555)
  t175 = (v10567 + v10559)
  t176 = (v10489 + v3141)
  t177 = (v10581 + v10130)
  t178 = (v10597 + v10511)
  t179 = (v10613 + v10555)
  t180 = (v10637 + v10629)
  t181 = (v10639 + v7716)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2050)
  t190 = extract<55:48>(v2050)
  t191 = extract<47:40>(v2050)
  t192 = extract<39:32>(v2050)
  t193 = extract<31:24>(v2050)
  t194 = extract<23:16>(v2050)
  t195 = extract<15:8>(v2050)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2058)
  t204 = extract<55:48>(v2058)
  t205 = extract<47:40>(v2058)
  t206 = extract<39:32>(v2058)
  t207 = extract<31:24>(v2058)
  t208 = extract<23:16>(v2058)
  t209 = extract<15:8>(v2058)
  t210 = extract<63:56>(v2056)
  t211 = extract<55:48>(v2056)
  t212 = extract<47:40>(v2056)
  t213 = extract<39:32>(v2056)
  t214 = extract<31:24>(v2056)
  t215 = extract<23:16>(v2056)
  t216 = extract<15:8>(v2056)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2055)
  t232 = extract<55:48>(v2055)
  t233 = extract<47:40>(v2055)
  t234 = extract<39:32>(v2055)
  t235 = extract<31:24>(v2055)
  t236 = extract<23:16>(v2055)
  t237 = extract<15:8>(v2055)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v2403)
  t246 = extract<55:48>(v2403)
  t247 = extract<47:40>(v2403)
  t248 = extract<39:32>(v2403)
  t249 = extract<31:24>(v2403)
  t250 = extract<23:16>(v2403)
  t251 = extract<15:8>(v2403)
  t252 = extract<63:56>(v2059)
  t253 = extract<55:48>(v2059)
  t254 = extract<47:40>(v2059)
  t255 = extract<39:32>(v2059)
  t256 = extract<31:24>(v2059)
  t257 = extract<23:16>(v2059)
  t258 = extract<15:8>(v2059)
  t259 = extract<63:56>(v2049)
  t260 = extract<55:48>(v2049)
  t261 = extract<47:40>(v2049)
  t262 = extract<39:32>(v2049)
  t263 = extract<31:24>(v2049)
  t264 = extract<23:16>(v2049)
  t265 = extract<15:8>(v2049)
  t266 = extract<63:56>(v3050)
  t267 = extract<55:48>(v3050)
  t268 = extract<47:40>(v3050)
  t269 = extract<39:32>(v3050)
  t270 = extract<31:24>(v3050)
  t271 = extract<23:16>(v3050)
  t272 = extract<15:8>(v3050)
  t273 = extract<63:56>(v3089)
  t274 = extract<55:48>(v3089)
  t275 = extract<47:40>(v3089)
  t276 = extract<39:32>(v3089)
  t277 = extract<31:24>(v3089)
  t278 = extract<23:16>(v3089)
  t279 = extract<15:8>(v3089)
  t280 = extract<63:56>(v3102)
  t281 = extract<55:48>(v3102)
  t282 = extract<47:40>(v3102)
  t283 = extract<39:32>(v3102)
  t284 = extract<31:24>(v3102)
  t285 = extract<23:16>(v3102)
  t286 = extract<15:8>(v3102)
  t287 = extract<63:56>(v3115)
  t288 = extract<55:48>(v3115)
  t289 = extract<47:40>(v3115)
  t290 = extract<39:32>(v3115)
  t291 = extract<31:24>(v3115)
  t292 = extract<23:16>(v3115)
  t293 = extract<15:8>(v3115)
  t294 = extract<63:56>(v3154)
  t295 = extract<55:48>(v3154)
  t296 = extract<47:40>(v3154)
  t297 = extract<39:32>(v3154)
  t298 = extract<31:24>(v3154)
  t299 = extract<23:16>(v3154)
  t300 = extract<15:8>(v3154)
  t301 = extract<63:56>(v3180)
  t302 = extract<55:48>(v3180)
  t303 = extract<47:40>(v3180)
  t304 = extract<39:32>(v3180)
  t305 = extract<31:24>(v3180)
  t306 = extract<23:16>(v3180)
  t307 = extract<15:8>(v3180)
  t308 = extract<63:56>(v3193)
  t309 = extract<55:48>(v3193)
  t310 = extract<47:40>(v3193)
  t311 = extract<39:32>(v3193)
  t312 = extract<31:24>(v3193)
  t313 = extract<23:16>(v3193)
  t314 = extract<15:8>(v3193)
  t315 = extract<63:56>(v3206)
  t316 = extract<55:48>(v3206)
  t317 = extract<47:40>(v3206)
  t318 = extract<39:32>(v3206)
  t319 = extract<31:24>(v3206)
  t320 = extract<23:16>(v3206)
  t321 = extract<15:8>(v3206)
  t322 = extract<63:56>(v3245)
  t323 = extract<55:48>(v3245)
  t324 = extract<47:40>(v3245)
  t325 = extract<39:32>(v3245)
  t326 = extract<31:24>(v3245)
  t327 = extract<23:16>(v3245)
  t328 = extract<15:8>(v3245)
  t329 = extract<63:56>(v3993)
  t330 = extract<55:48>(v3993)
  t331 = extract<47:40>(v3993)
  t332 = extract<39:32>(v3993)
  t333 = extract<31:24>(v3993)
  t334 = extract<23:16>(v3993)
  t335 = extract<15:8>(v3993)
  t336 = extract<31:0>(v4131)
  t337 = (v4133 & 0x1fffff)
  t338 = extract<31:0>((0x60 + v4131))
  t339 = (v4144 & 0x1fffff)
  t340 = extract<31:0>(v4159)
  t341 = (v4166 & 0x1fffff)
  t342 = (v4147 - v4136)
  t343 = (extract<31:0>(v4159) + zext<?>(v4179))
  t344 = (v4185 & 0x1fffff)
  t345 = extract<31:0>(v4233)
  t346 = (v4240 & 0x1fffff)
  t347 = (v4210 - v4169)
  t348 = (extract<31:0>(v4233) + zext<?>(v4253))
  t349 = (v4259 & 0x1fffff)
  t350 = (v4243 - v4293)
  t351 = ((((~(v4312) & ~(v4316)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4303))
  t352 = zext<?>(v4327)
  t353 = extract<63:56>(v6157)
  t354 = extract<55:48>(v6157)
  t355 = extract<47:40>(v6157)
  t356 = extract<39:32>(v6157)
  t357 = extract<31:24>(v6157)
  t358 = extract<23:16>(v6157)
  t359 = extract<15:8>(v6157)
  t360 = (v6252 - v6259)
  t361 = (extract<31:0>(v6278) & extract<31:0>(v6199))
  t362 = extract<63:56>(v6323)
  t363 = extract<55:48>(v6323)
  t364 = extract<47:40>(v6323)
  t365 = extract<39:32>(v6323)
  t366 = extract<31:24>(v6322)
  t367 = extract<23:16>(v6322)
  t368 = extract<15:8>(v6322)
  t369 = extract<63:56>(v7716)
  t370 = extract<55:48>(v7716)
  t371 = extract<47:40>(v7716)
  t372 = extract<39:32>(v7716)
  t373 = extract<31:24>(v7716)
  t374 = extract<23:16>(v7716)
  t375 = extract<15:8>(v7716)
  t376 = extract<63:56>(v8568)
  t377 = extract<55:48>(v8568)
  t378 = extract<47:40>(v8568)
  t379 = extract<39:32>(v8568)
  t380 = extract<31:24>(v8568)
  t381 = extract<23:16>(v8568)
  t382 = extract<15:8>(v8568)
  t383 = extract<63:56>(v9802)
  t384 = extract<55:48>(v9802)
  t385 = extract<47:40>(v9802)
  t386 = extract<39:32>(v9802)
  t387 = extract<31:24>(v9802)
  t388 = extract<23:16>(v9802)
  t389 = extract<15:8>(v9802)
  t390 = extract<63:56>(v8314)
  t391 = extract<55:48>(v8314)
  t392 = extract<47:40>(v8314)
  t393 = extract<39:32>(v8314)
  t394 = extract<31:24>(v8314)
  t395 = extract<23:16>(v8314)
  t396 = extract<15:8>(v8314)
  t397 = extract<63:56>(v9852)
  t398 = extract<55:48>(v9852)
  t399 = extract<47:40>(v9852)
  t400 = extract<39:32>(v9852)
  t401 = extract<31:24>(v9852)
  t402 = extract<23:16>(v9852)
  t403 = extract<15:8>(v9852)
  t404 = extract<63:56>(v9365)
  t405 = extract<55:48>(v9365)
  t406 = extract<47:40>(v9365)
  t407 = extract<39:32>(v9365)
  t408 = extract<31:24>(v9365)
  t409 = extract<23:16>(v9365)
  t410 = extract<15:8>(v9365)
  t411 = extract<63:56>(v9619)
  t412 = extract<55:48>(v9619)
  t413 = extract<47:40>(v9619)
  t414 = extract<39:32>(v9619)
  t415 = extract<31:24>(v9619)
  t416 = extract<23:16>(v9619)
  t417 = extract<15:8>(v9619)
  t418 = extract<63:56>(v9968)
  t419 = extract<55:48>(v9968)
  t420 = extract<47:40>(v9968)
  t421 = extract<39:32>(v9968)
  t422 = extract<31:24>(v9968)
  t423 = extract<23:16>(v9968)
  t424 = extract<15:8>(v9968)
  t425 = extract<63:56>(v10468)
  t426 = extract<55:48>(v10468)
  t427 = extract<47:40>(v10468)
  t428 = extract<39:32>(v10468)
  t429 = extract<31:24>(v10468)
  t430 = extract<23:16>(v10468)
  t431 = extract<15:8>(v10468)
  t432 = extract<7:0>(v10715)
  t433 = (0x2 * extract<7:0>(v10715))
  t434 = (0x3 * extract<7:0>(v10715))
  t435 = (0x4 * extract<7:0>(v10715))
  t436 = (0x5 * extract<7:0>(v10715))
  t437 = (0x6 * extract<7:0>(v10715))
  t438 = (0x7 * extract<7:0>(v10715))
  t439 = (0x8 * extract<7:0>(v10715))
  t440 = (0x9 * extract<7:0>(v10715))
  t441 = (0xa * extract<7:0>(v10715))
  t442 = (0xb * extract<7:0>(v10715))
  t443 = (0xc * extract<7:0>(v10715))
  t444 = (0xd * extract<7:0>(v10715))
  t445 = (0xe * extract<7:0>(v10715))
  t446 = (0xf * extract<7:0>(v10715))
  t447 = (0x10 * extract<7:0>(v10715))
  t448 = (0x11 * extract<7:0>(v10715))
  t449 = (0x12 * extract<7:0>(v10715))
  t450 = (0x13 * extract<7:0>(v10715))
  t451 = (0x14 * extract<7:0>(v10715))
  t452 = (0x15 * extract<7:0>(v10715))
  t453 = (0x16 * extract<7:0>(v10715))
  t454 = (0x17 * extract<7:0>(v10715))
  t455 = (0x18 * extract<7:0>(v10715))
  t456 = (0x19 * extract<7:0>(v10715))
  t457 = (0x1a * extract<7:0>(v10715))
  t458 = (0x1b * extract<7:0>(v10715))
  t459 = (0x1c * extract<7:0>(v10715))
  t460 = (0x1d * extract<7:0>(v10715))
  t461 = (0x1e * extract<7:0>(v10715))
  t462 = (0x1f * extract<7:0>(v10715))
  t463 = (0x20 * extract<7:0>(v10715))
  t464 = (0x21 * extract<7:0>(v10715))
  t465 = (0x22 * extract<7:0>(v10715))
  t466 = (0x23 * extract<7:0>(v10715))
  t467 = (0x24 * extract<7:0>(v10715))
  t468 = (0x25 * extract<7:0>(v10715))
  t469 = (0x26 * extract<7:0>(v10715))
  t470 = (0x27 * extract<7:0>(v10715))
  t471 = (0x28 * extract<7:0>(v10715))
  t472 = (0x29 * extract<7:0>(v10715))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140185c87: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c5fa9c: mov rbp, rsp
    rbp = v2770;

    // 0x140c5fabc: mov rax, rcx
    rax = v2792;

    // 0x140c5faca: mov rdx, rcx
    rdx = v2792;

    // 0x140c5fae1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140c5faf0: mov r8, rcx
    r8 = v2883;

    // 0x140c5fb28: mov r11, rdx
    r11 = v2942;

    // 0x140c5fb47: mov r10, rcx
    r10 = v2923;

    // 0x140c5fb59: mov rax, rcx
    rax = v3006;

    // 0x140c5fb5c: mov rdi, rcx
    rdi = v3006;

    // 0x140c5fb62: mov r9, r8
    r9 = v2890;

    // 0x140c5fb6c: imul rax, rdx
    rax = v3012;

    // 0x140c5fb70: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140c5fb7b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140c5fb9f: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140c5fbab: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140c5fbb4: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140c5fbc3: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140c5fbcf: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x140c5fbde: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140c5fbed: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140c5fbf9: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140c5fc08: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140c5fc17: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140c5fc44: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140c5fc5c: lea rax, [rcx + rdx]
    rax = v3260;

    // 0x140c5fc74: add rax, rcx
    rax = v3301;

    // 0x140c5fc88: mov rdx, r8
    rdx = v3128;

    // 0x140c5fca2: imul rax, r11
    rax = v3309;

    // 0x140c5fca6: mov rcx, r9
    rcx = v3368;

    // 0x140c5fcac: imul rcx, r10
    rcx = v3382;

    // 0x140c5fce3: imul rcx, r11
    rcx = v3445;

    // 0x140c5fcef: mov r14, rcx
    r14 = v3468;

    // 0x140c5fcff: add rdx, rcx
    rdx = v3479;

    // 0x140c5fd05: mov rax, rcx
    rax = v3468;

    // 0x140c5fd16: add r15, rcx
    r15 = v3505;

    // 0x140c5fd63: mov r8, rdx
    r8 = v3610;

    // 0x140c5fd69: imul r8, qword ptr [rbp - 0x10]
    r8 = v3614;

    // 0x140c5fd78: add rbx, rcx
    rbx = v3626;

    // 0x140c5fd9a: imul rbx, qword ptr [rbp - 0x28]
    rbx = v3676;

    // 0x140c5fdc0: imul r14, qword ptr [rbp - 0x20]
    r14 = v3715;

    // 0x140c5fdd7: imul r14, r11
    r14 = v3756;

    // 0x140c5fde0: mov r10, rcx
    r10 = v3468;

    // 0x140c5fdeb: mov r11, r10
    r11 = v3770;

    // 0x140c5fe08: or rax, r11
    rax = v3781;

    // 0x140c5fe11: mov rsi, r10
    rsi = v3770;

    // 0x140c5fe34: or rax, rsi
    rax = v3912;

    // 0x140c5fe4c: btr rax, 0x3f
    rax = v3919;

    // 0x140c5fe51: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3180;

    // 0x140c5fe58: sub rax, rsi
    rax = t1;

    // 0x140c5fe5b: add rax, rcx
    rax = v3971;

    // 0x140c5fe5e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2923;

    // 0x140c5fe62: imul rax, rdx
    rax = v3979;

    // 0x140c5fe66: add rax, rsi
    rax = t2;

    // 0x140c5fe69: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3737;

    // 0x140c5fe7c: mov rax, r15
    rax = v4028;

    // 0x140c5fe82: imul rax, qword ptr [rbp - 0x10]
    rax = v4032;

    // 0x140c5fe94: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2792;

    // 0x140c5fe9b: mov rax, r8
    rax = v4065;

    // 0x140c5fea1: mov r14, qword ptr [rbp - 0x28]
    r14 = v2942;

    // 0x140c5fea5: imul rax, r14
    rax = v4069;

    // 0x140c5fea9: mov rcx, r9
    rcx = v3368;

    // 0x140c5feaf: imul rcx, rdx
    rcx = v4085;

    // 0x140c5feb3: mov r12, rdx
    r12 = v3987;

    // 0x140c5fec4: mov r11, qword ptr [rbp - 0x30]
    r11 = v3433;

    // 0x140c5fec8: imul rcx, r11
    rcx = v4117;

    // 0x140c5fecc: mov rsi, qword ptr [rcx + rax]
    rsi = t3;

    // 0x140c5fed0: mov ecx, esi
    rcx = t4;

    // 0x140c5fed2: and ecx, ebx
    rcx = t5;

    // 0x140c5fed4: lea eax, [rsi + 0x60]
    rax = t6;

    // 0x140c5fed7: and eax, ebx
    rax = t7;

    // 0x140c5fed9: mov rdx, rsi
    rdx = v4131;

    // 0x140c5fedc: mov rdi, rsi
    rdi = v4131;

    // 0x140c5fedf: shr rdx, 0x15
    rdx = t8;

    // 0x140c5fee3: mov esi, edx
    rsi = t9;

    // 0x140c5fee5: and esi, ebx
    rsi = t10;

    // 0x140c5fee9: adc edx, 0
    rdx = t11;

    // 0x140c5feec: mov ecx, edx
    rcx = t11;

    // 0x140c5feee: shl rdx, 0x15
    rdx = t12;

    // 0x140c5fef2: or rax, rdx
    rax = t13;

    // 0x140c5fef5: and ecx, ebx
    rcx = t14;

    // 0x140c5fef7: mov rdx, rdi
    rdx = v4157;

    // 0x140c5fefa: mov r10, rdi
    r10 = v4157;

    // 0x140c5ff04: shr rdx, 0x2a
    rdx = t15;

    // 0x140c5ff08: mov edi, edx
    rdi = t16;

    // 0x140c5ff0a: and edi, ebx
    rdi = t17;

    // 0x140c5ff0e: adc edx, 0
    rdx = t18;

    // 0x140c5ff11: mov ecx, edx
    rcx = t18;

    // 0x140c5ff13: shl rdx, 0x2a
    rdx = t19;

    // 0x140c5ff21: and rax, rsi
    rax = t20;

    // 0x140c5ff24: or rax, rdx
    rax = t21;

    // 0x140c5ff27: and ecx, ebx
    rcx = t22;

    // 0x140c5ff29: mov rdx, r10
    rdx = v4220;

    // 0x140c5ff2c: shr rdx, 0x3f
    rdx = t23;

    // 0x140c5ff32: seta cl
    rcx = t24;

    // 0x140c5ff35: xor cl, dl
    rcx = t25;

    // 0x140c5ff37: movzx ecx, cl
    rcx = t26;

    // 0x140c5ff3a: shl rcx, 0x3f
    rcx = t27;

    // 0x140c5ff3e: btr rax, 0x3f
    rax = t28;

    // 0x140c5ff43: or rax, rcx
    rax = t29;

    // 0x140c5ff46: mov cl, byte ptr [rbp - 0x70]
    rcx = t30;

    // 0x140c5ff49: or cl, r11b
    rcx = t31;

    // 0x140c5ff4c: mov rdx, r15
    rdx = v4028;

    // 0x140c5ff4f: sub rdx, rax
    rdx = t32;

    // 0x140c5ff55: imul rdx, rcx
    rdx = v4359;

    // 0x140c5ff6e: mov r8, qword ptr [rbp - 0x50]
    r8 = v2831;

    // 0x140c5ff76: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3167;

    // 0x140c5ff88: mov rdx, r14
    rdx = v4077;

    // 0x140c5ff8b: imul rcx, r14
    rcx = v4430;

    // 0x140c5ff92: mov r10, r12
    r10 = v4097;

    // 0x140c5ff95: imul r9, r12
    r9 = v4444;

    // 0x140c5ffa7: imul r9, r11
    r9 = v4476;

    // 0x140c5ffab: mov r14, qword ptr [r9 + rax]
    r14 = v4402;

    // 0x140c5ffaf: mov rax, qword ptr [rbp - 0xb8]
    rax = v2890;

    // 0x140c5ffb9: imul rax, rdx
    rax = v4492;

    // 0x140c5ffbd: mov rbx, rdx
    rbx = v4438;

    // 0x140c5ffcd: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3141;

    // 0x140c5ffd4: mov rdi, r8
    rdi = v4515;

    // 0x140c5ffed: imul rdx, r12
    rdx = v4545;

    // 0x140c5ffff: imul rdx, r11
    rdx = v4575;

    // 0x140c60003: mov r9, r11
    r9 = v4125;

    // 0x140c60006: mov r11, qword ptr [rdx + rcx]
    r11 = v4402;

    // 0x140c6001b: mov r12, qword ptr [rbp - 0x48]
    r12 = v3128;

    // 0x140c60022: mov rdx, r15
    rdx = v4613;

    // 0x140c60035: mov rax, qword ptr [rbp - 0x10]
    rax = v2993;

    // 0x140c60039: imul rsi, rax
    rsi = v4633;

    // 0x140c6005e: mov rdx, r15
    rdx = v4613;

    // 0x140c60071: imul rsi, rax
    rsi = v4697;

    // 0x140c600be: mov rdx, r15
    rdx = v4613;

    // 0x140c600d1: imul rsi, rax
    rsi = v4800;

    // 0x140c60125: imul rdx, rbx
    rdx = v4873;

    // 0x140c60139: imul rax, r10
    rax = v4912;

    // 0x140c6014b: imul rax, r9
    rax = v4942;

    // 0x140c60198: mov rdx, rcx
    rdx = v5023;

    // 0x140c601a5: add rdx, r14
    rdx = v5041;

    // 0x140c601a8: imul rdx, rbx
    rdx = v5056;

    // 0x140c601ac: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3319;

    // 0x140c601c6: mov rdi, r10
    rdi = v4452;

    // 0x140c601c9: imul rsi, r10
    rsi = v5088;

    // 0x140c601dc: imul rcx, r9
    rcx = v5118;

    // 0x140c60222: imul rsi, rbx
    rsi = v5205;

    // 0x140c60246: imul rcx, rdi
    rcx = v5244;

    // 0x140c6024a: mov r15, rdi
    r15 = v5104;

    // 0x140c60273: imul rdx, r9
    rdx = v5285;

    // 0x140c602ab: imul r9, rbx
    r9 = v5375;

    // 0x140c602cf: mov r8, qword ptr [rbp - 0x78]
    r8 = v3167;

    // 0x140c602d3: mov rsi, r8
    rsi = v5416;

    // 0x140c602e4: mov rax, rsi
    rax = v5420;

    // 0x140c602ea: mov r10, rax
    r10 = v5431;

    // 0x140c602f5: sub r11, rsi
    r11 = v5440;

    // 0x140c60305: mov r14, rsi
    r14 = v5452;

    // 0x140c60316: mov rax, rsi
    rax = v5452;

    // 0x140c6031c: mov rcx, rax
    rcx = v5472;

    // 0x140c6031f: mov r8, rdx
    r8 = v5473;

    // 0x140c60322: sub r14, rsi
    r14 = v5461;

    // 0x140c60325: add r8, r14
    r8 = v5481;

    // 0x140c60328: imul rbx, r15
    rbx = v5408;

    // 0x140c6032c: add rcx, r10
    rcx = v5436;

    // 0x140c6035b: mov rsi, rcx
    rsi = v5501;

    // 0x140c60368: mov r12, rcx
    r12 = v5501;

    // 0x140c603a0: mov rax, rcx
    rax = v5501;

    // 0x140c6041b: imul rdi, qword ptr [rbp - 0x30]
    rdi = v5862;

    // 0x140c60434: mov r12, qword ptr [rbp - 0x60]
    r12 = v3102;

    // 0x140c60438: mov rsi, r12
    rsi = v5921;

    // 0x140c6043b: xor rsi, rax
    rsi = t33;

    // 0x140c6043e: imul rsi, rax
    rsi = t34;

    // 0x140c60442: mov rcx, rsi
    rcx = v5932;

    // 0x140c60445: shr rcx, 0x3c
    rcx = t35;

    // 0x140c60449: mov r9, rsi
    r9 = v5932;

    // 0x140c6044c: shr r9, 0x20
    r9 = t36;

    // 0x140c60450: shr r9, cl
    r9 = t37;

    // 0x140c6045d: mov r8, r12
    r8 = v5921;

    // 0x140c60460: xor r8, rdi
    r8 = t38;

    // 0x140c60463: imul r8, rdi
    r8 = t39;

    // 0x140c60467: mov rcx, r8
    rcx = v5972;

    // 0x140c6046a: shr rcx, 0x3c
    rcx = t40;

    // 0x140c6046e: mov rdx, r8
    rdx = v5972;

    // 0x140c60471: shr rdx, 0x20
    rdx = t41;

    // 0x140c60475: shr rdx, cl
    rdx = t42;

    // 0x140c60478: xor r9, rsi
    r9 = t43;

    // 0x140c6047b: imul r9, rax
    r9 = t44;

    // 0x140c6047f: xor rdx, r8
    rdx = t45;

    // 0x140c60482: imul rdx, rdi
    rdx = t46;

    // 0x140c60490: mov rdi, r12
    rdi = v5921;

    // 0x140c60493: xor rdi, rsi
    rdi = t47;

    // 0x140c60496: imul rdi, rsi
    rdi = t48;

    // 0x140c6049a: mov rcx, rdi
    rcx = v6034;

    // 0x140c6049d: shr rcx, 0x3c
    rcx = t49;

    // 0x140c604a1: mov rax, rdi
    rax = v6034;

    // 0x140c604a4: shr rax, 0x20
    rax = t50;

    // 0x140c604a8: shr rax, cl
    rax = t51;

    // 0x140c604ab: xor rax, rdi
    rax = t52;

    // 0x140c604ae: imul rax, rsi
    rax = t53;

    // 0x140c604b2: xor rax, rdx
    rax = t54;

    // 0x140c604bf: mov rdi, r12
    rdi = v5921;

    // 0x140c604c2: xor rdi, rsi
    rdi = t55;

    // 0x140c604c5: imul rdi, rsi
    rdi = t56;

    // 0x140c604c9: mov rcx, rdi
    rcx = v6092;

    // 0x140c604cc: shr rcx, 0x3c
    rcx = t57;

    // 0x140c604d0: mov r8, rdi
    r8 = v6092;

    // 0x140c604d3: shr r8, 0x20
    r8 = t58;

    // 0x140c604d7: shr r8, cl
    r8 = t59;

    // 0x140c604e4: xor rcx, rax
    rcx = t60;

    // 0x140c604e7: xor r8, rdi
    r8 = t61;

    // 0x140c604ea: imul r8, rsi
    r8 = t62;

    // 0x140c604ee: xor r8, rdx
    r8 = t63;

    // 0x140c604fb: xor rdi, r8
    rdi = t64;

    // 0x140c604fe: xor r9, rdx
    r9 = t65;

    // 0x140c6050f: add rax, r9
    rax = t66;

    // 0x140c60514: or rdi, rcx
    rdi = t67;

    // 0x140c60517: sete sil
    rsi = t68;

    // 0x140c60525: mov r8, r12
    r8 = v5921;

    // 0x140c60528: xor r8, rdi
    r8 = t69;

    // 0x140c6052b: imul r8, rdi
    r8 = t70;

    // 0x140c6052f: mov rcx, r8
    rcx = v6212;

    // 0x140c60532: shr rcx, 0x3c
    rcx = t71;

    // 0x140c60536: mov r9, r8
    r9 = v6212;

    // 0x140c60539: shr r9, 0x20
    r9 = t72;

    // 0x140c6053d: shr r9, cl
    r9 = t73;

    // 0x140c60540: xor r9, r8
    r9 = t74;

    // 0x140c60543: imul r9, rdi
    r9 = t75;

    // 0x140c60547: xor r9, rdx
    r9 = t76;

    // 0x140c60559: sete dl
    rdx = t77;

    // 0x140c6055c: mov r9, rdx
    r9 = v6276;

    // 0x140c60569: mov r11, qword ptr [rbp - 0x58]
    r11 = v3770;

    // 0x140c6056d: mov r8, r11
    r8 = v6282;

    // 0x140c60570: xor r8, rdx
    r8 = v6280;

    // 0x140c60577: mov rcx, r8
    rcx = v6293;

    // 0x140c6057e: mov rdi, r8
    rdi = v6293;

    // 0x140c60588: and r9d, esi
    r9 = t78;

    // 0x140c6058b: mov r10, r9
    r10 = v6323;

    // 0x140c605a3: mov r8, r11
    r8 = v6282;

    // 0x140c605a6: xor r8, rsi
    r8 = v6354;

    // 0x140c605ad: mov rcx, r8
    rcx = v6365;

    // 0x140c605b4: mov rdx, r8
    rdx = v6365;

    // 0x140c605d2: mov r8, r11
    r8 = v6282;

    // 0x140c605d5: xor r8, rsi
    r8 = v6412;

    // 0x140c605dc: mov rcx, r8
    rcx = v6423;

    // 0x140c605e3: mov r9, r8
    r9 = v6423;

    // 0x140c60611: imul rax, r10
    rax = t79;

    // 0x140c60615: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2874;

    // 0x140c60628: mov r10, qword ptr [rbp - 0x28]
    r10 = v2942;

    // 0x140c6063d: sub rdi, rax
    rdi = t80;

    // 0x140c60640: imul rdi, r8
    rdi = v6531;

    // 0x140c60654: mov r8, r11
    r8 = v6282;

    // 0x140c60657: xor r8, rsi
    r8 = v6552;

    // 0x140c6065e: mov rcx, r8
    rcx = v6563;

    // 0x140c60665: mov r9, r8
    r9 = v6563;

    // 0x140c60676: mov r8, r10
    r8 = v6509;

    // 0x140c6069b: mov r8, rsi
    r8 = v6635;

    // 0x140c606ac: mov r9, r11
    r9 = v6282;

    // 0x140c606af: xor r9, rsi
    r9 = v6655;

    // 0x140c606b6: mov rcx, r9
    rcx = v6666;

    // 0x140c606b9: mov r10, r9
    r10 = v6666;

    // 0x140c606d8: add rdi, rax
    rdi = t81;

    // 0x140c606db: mov rcx, r9
    rcx = v6706;

    // 0x140c606de: sub rcx, rdi
    rcx = t82;

    // 0x140c606eb: add r15, rcx
    r15 = t83;

    // 0x140c606fc: mov r12, qword ptr [rbp - 0x40]
    r12 = v4589;

    // 0x140c60700: mov r8, r12
    r8 = v6758;

    // 0x140c60703: xor r8, rdx
    r8 = v6756;

    // 0x140c6070a: mov rcx, r8
    rcx = v6769;

    // 0x140c60711: mov rsi, r8
    rsi = v6769;

    // 0x140c6071b: add r15, rdi
    r15 = v6724;

    // 0x140c6072f: mov rdi, r12
    rdi = v6758;

    // 0x140c60732: xor rdi, rdx
    rdi = v6817;

    // 0x140c60739: mov rcx, rdi
    rcx = v6828;

    // 0x140c60740: mov r8, rdi
    r8 = v6828;

    // 0x140c60772: mov rdi, r12
    rdi = v6758;

    // 0x140c60775: xor rdi, rdx
    rdi = v6895;

    // 0x140c6077c: mov rcx, rdi
    rcx = v6906;

    // 0x140c60783: mov r8, rdi
    r8 = v6906;

    // 0x140c607ae: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2923;

    // 0x140c607bf: sub rdx, r15
    rdx = t84;

    // 0x140c607c9: imul rdx, rcx
    rdx = v6986;

    // 0x140c607cd: mov rcx, rax
    rcx = v6877;

    // 0x140c607e3: mov r8, r12
    r8 = v6758;

    // 0x140c607e6: xor r8, rdi
    r8 = v7029;

    // 0x140c607ed: mov rcx, r8
    rcx = v7040;

    // 0x140c607f4: mov r9, r8
    r9 = v7040;

    // 0x140c6082a: mov rax, rdi
    rax = v7113;

    // 0x140c6083b: mov r8, r12
    r8 = v6758;

    // 0x140c6083e: xor r8, rdi
    r8 = v7133;

    // 0x140c60845: mov rcx, r8
    rcx = v7144;

    // 0x140c6084c: mov r9, r8
    r9 = v7144;

    // 0x140c60867: mov rcx, r9
    rcx = v7184;

    // 0x140c6086a: sub rcx, r15
    rcx = t85;

    // 0x140c6086d: sub rcx, rdx
    rcx = t86;

    // 0x140c6087a: add rsi, rcx
    rsi = t87;

    // 0x140c60887: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3167;

    // 0x140c6088b: mov r9, rbx
    r9 = v7232;

    // 0x140c6088e: xor r9, r8
    r9 = v7230;

    // 0x140c60895: mov rcx, r9
    rcx = v7243;

    // 0x140c6089c: mov rdi, r9
    rdi = v7243;

    // 0x140c608b0: mov r11, rbx
    r11 = v7232;

    // 0x140c608b3: mov r14, rbx
    r14 = v7232;

    // 0x140c608b6: xor r11, r10
    r11 = v7272;

    // 0x140c608bd: mov rcx, r11
    rcx = v7285;

    // 0x140c608c4: mov rbx, r11
    rbx = v7285;

    // 0x140c608f6: mov r9, r14
    r9 = v7276;

    // 0x140c608f9: xor r9, r8
    r9 = v7352;

    // 0x140c60900: mov rcx, r9
    rcx = v7363;

    // 0x140c60907: mov r11, r9
    r11 = v7363;

    // 0x140c6092c: mov r11, qword ptr [rbp - 0x30]
    r11 = v3433;

    // 0x140c60936: lea r8, [rdx + rsi]
    r8 = v7007;

    // 0x140c6093a: add r8, r15
    r8 = t88;

    // 0x140c60947: sub r9, r8
    r9 = t89;

    // 0x140c60951: imul r9, rax
    r9 = v7446;

    // 0x140c60969: mov rbx, r14
    rbx = v7276;

    // 0x140c6096c: mov rax, r14
    rax = v7276;

    // 0x140c6096f: xor rbx, r11
    rbx = v7487;

    // 0x140c60976: mov rcx, rbx
    rcx = v7500;

    // 0x140c6097d: mov r14, rbx
    r14 = v7500;

    // 0x140c609af: xor rax, r11
    rax = v7566;

    // 0x140c609b6: mov rcx, rax
    rcx = v7575;

    // 0x140c609bd: mov r14, rax
    r14 = v7575;

    // 0x140c609d8: mov rcx, r14
    rcx = v7615;

    // 0x140c609db: sub rcx, r15
    rcx = t90;

    // 0x140c609de: sub rcx, rdx
    rcx = t91;

    // 0x140c609e1: sub rcx, rsi
    rcx = v7643;

    // 0x140c609e4: sub rcx, r9
    rcx = t92;

    // 0x140c609f1: add rax, rcx
    rax = t93;

    // 0x140c609fb: add r8, qword ptr [rbp - 0xf8]
    r8 = t94;

    // 0x140c60a02: add r8, r9
    r8 = t95;

    // 0x140c60a0f: add rcx, r8
    rcx = t96;

    // 0x140c60a16: add rcx, rax
    rcx = v7704;

    // 0x140c60a22: mov r11, qword ptr [rbp - 0x118]
    r11 = v5164;

    // 0x140c60a4e: mov rcx, r11
    rcx = v7737;

    // 0x140c60a59: mov r8, r11
    r8 = v7737;

    // 0x140c60a90: mov rdx, r11
    rdx = v7737;

    // 0x140c60a97: mov r9, r11
    r9 = v7737;

    // 0x140c60ae3: mov r8, qword ptr [rbp - 0x138]
    r8 = v4157;

    // 0x140c60aea: sub r8, rcx
    r8 = t97;

    // 0x140c60aed: imul r8, qword ptr [rbp - 0x38]
    r8 = v8060;

    // 0x140c60af2: add r8, rcx
    r8 = t98;

    // 0x140c60af5: mov r15, r13
    r15 = v6492;

    // 0x140c60b01: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3050;

    // 0x140c60b08: mov rax, rdx
    rax = v8099;

    // 0x140c60b0b: and rax, 0xffffffffffffff00
    rax = t99;

    // 0x140c60b11: sub rax, r8
    rax = t100;

    // 0x140c60b17: add rax, rcx
    rax = t101;

    // 0x140c60b24: imul r13, rdx
    r13 = t102;

    // 0x140c60b28: sub rdx, r8
    rdx = t103;

    // 0x140c60b2e: mov r14, r15
    r14 = v8080;

    // 0x140c60b37: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4589;

    // 0x140c60b3e: mov rcx, rdx
    rcx = v8134;

    // 0x140c60b41: mov r9, qword ptr [rbp - 0x28]
    r9 = v6635;

    // 0x140c60b49: sub rsi, r8
    rsi = t104;

    // 0x140c60b4c: sub rsi, rcx
    rsi = v8178;

    // 0x140c60b4f: mov r10, qword ptr [rbp - 0x50]
    r10 = v6994;

    // 0x140c60b53: imul rsi, r10
    rsi = v8186;

    // 0x140c60b57: lea rdi, [rcx + rsi]
    rdi = v8196;

    // 0x140c60b5b: sub rdx, rdi
    rdx = t105;

    // 0x140c60b5e: add rdi, r8
    rdi = t106;

    // 0x140c60b61: sub r13, r8
    r13 = t107;

    // 0x140c60b64: sub rax, rcx
    rax = v8120;

    // 0x140c60b67: sub r13, rcx
    r13 = v8218;

    // 0x140c60b6a: sub rax, rsi
    rax = t108;

    // 0x140c60b6d: sub r13, rsi
    r13 = t109;

    // 0x140c60b70: mov r8, qword ptr [rbp - 0x58]
    r8 = v7113;

    // 0x140c60b78: add rdi, rdx
    rdi = v8210;

    // 0x140c60b7b: sub rax, rdx
    rax = v8242;

    // 0x140c60b7e: sub r13, rdx
    r13 = v8250;

    // 0x140c60b81: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7454;

    // 0x140c60b85: imul rax, rbx
    rax = v8272;

    // 0x140c60b89: add rdi, rax
    rdi = t110;

    // 0x140c60b8c: sub r13, rax
    r13 = t111;

    // 0x140c60b93: add r13, rdi
    r13 = v8294;

    // 0x140c60b96: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3063;

    // 0x140c60b9d: mov rcx, rsi
    rcx = v8322;

    // 0x140c60bae: mov rax, rcx
    rax = v8326;

    // 0x140c60bc2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3076;

    // 0x140c60bd1: add rdi, rdx
    rdi = v8335;

    // 0x140c60bd4: add rdi, r15
    rdi = v8341;

    // 0x140c60bd7: add rax, rsi
    rax = v8322;

    // 0x140c60beb: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3089;

    // 0x140c60bf2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4727;

    // 0x140c60bf9: sub rcx, rsi
    rcx = t112;

    // 0x140c60c06: add rcx, rax
    rcx = t113;

    // 0x140c60c1e: or r15, r9
    r15 = v8172;

    // 0x140c60c21: mov r9, r15
    r9 = v8451;

    // 0x140c60c28: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3206;

    // 0x140c60c2f: sub rdx, r9
    rdx = v8464;

    // 0x140c60c32: sub rdx, rsi
    rdx = t114;

    // 0x140c60c35: add rdx, rax
    rdx = t115;

    // 0x140c60c38: sub rcx, r9
    rcx = v8423;

    // 0x140c60c3b: add r9, qword ptr [rbp - 0x148]
    r9 = v4747;

    // 0x140c60c42: or r8, r10
    r8 = v8194;

    // 0x140c60c4c: imul rdx, r8
    rdx = v8482;

    // 0x140c60c50: sub rcx, rdx
    rcx = t116;

    // 0x140c60c53: add r9, rdx
    r9 = t117;

    // 0x140c60c5a: mov rax, r12
    rax = v7679;

    // 0x140c60c5d: or rax, rbx
    rax = v8288;

    // 0x140c60c60: imul rcx, rax
    rcx = v8528;

    // 0x140c60c64: add r9, rcx
    r9 = t118;

    // 0x140c60c6e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7089;

    // 0x140c60c7c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2792;

    // 0x140c60c9e: or rcx, rax
    rcx = v8557;

    // 0x140c60ca5: imul r8, rcx
    r8 = v8598;

    // 0x140c60cc0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3102;

    // 0x140c60cc4: sub rdx, rax
    rdx = t119;

    // 0x140c60cd1: add rcx, rdx
    rcx = t120;

    // 0x140c60cec: or rax, r12
    rax = v7679;

    // 0x140c60cf3: add rdx, rcx
    rdx = v8714;

    // 0x140c60d07: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3115;

    // 0x140c60d0e: sub rsi, rcx
    rsi = t121;

    // 0x140c60d1b: add rdx, rsi
    rdx = t122;

    // 0x140c60d2f: add rax, rdx
    rax = v8805;

    // 0x140c60d39: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3154;

    // 0x140c60d40: sub r14, qword ptr [rbp - 0xd0]
    r14 = t123;

    // 0x140c60d4b: mov r12, qword ptr [rbp - 0x40]
    r12 = v4589;

    // 0x140c60d59: mov rax, r12
    rax = v8846;

    // 0x140c60d96: or r9, rcx
    r9 = v8927;

    // 0x140c60dfd: or r9, rax
    r9 = v9103;

    // 0x140c60e4e: btr r9, 0x3f
    r9 = v9119;

    // 0x140c60e53: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3193;

    // 0x140c60e5a: add rcx, r15
    rcx = v9259;

    // 0x140c60e5d: sub r9, rcx
    r9 = t124;

    // 0x140c60e60: add r9, rax
    r9 = v9269;

    // 0x140c60e63: mov r11, qword ptr [rbp - 0xa0]
    r11 = v8506;

    // 0x140c60e6a: imul r9, r11
    r9 = v9277;

    // 0x140c60e6e: add r15, r9
    r15 = v9287;

    // 0x140c60e71: sub r14, r15
    r14 = t125;

    // 0x140c60e7e: imul rax, qword ptr [rbp - 0xe8]
    rax = t126;

    // 0x140c60e86: mov r15, qword ptr [rbp - 0x20]
    r15 = v7454;

    // 0x140c60e8a: imul r14, r15
    r14 = v9299;

    // 0x140c60e8e: sub rax, rcx
    rax = t127;

    // 0x140c60e91: sub rax, r14
    rax = t128;

    // 0x140c60e94: sub rax, r9
    rax = t129;

    // 0x140c60e97: add r9, rcx
    r9 = t130;

    // 0x140c60e9a: add r9, r14
    r9 = t131;

    // 0x140c60e9d: mov r14, qword ptr [rbp - 0x48]
    r14 = v7679;

    // 0x140c60ea5: add r9, rax
    r9 = v9351;

    // 0x140c60eb2: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2874;

    // 0x140c60ec6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3167;

    // 0x140c60edf: imul rsi, qword ptr [rbp - 0x10]
    rsi = t132;

    // 0x140c60ee4: sub rcx, rsi
    rcx = t133;

    // 0x140c60ee7: mov r8, rcx
    r8 = v9408;

    // 0x140c60eea: add rcx, rdi
    rcx = t134;

    // 0x140c60eed: sub r8, rax
    r8 = t135;

    // 0x140c60ef0: add rsi, rax
    rsi = t136;

    // 0x140c60ef3: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4488;

    // 0x140c60efa: lea rax, [r8 + rbx]
    rax = v9426;

    // 0x140c60efe: imul rax, qword ptr [rbp - 0x38]
    rax = v9444;

    // 0x140c60f03: sub rcx, rax
    rcx = t137;

    // 0x140c60f18: sub rdi, rsi
    rdi = t138;

    // 0x140c60f1b: sub rdi, rax
    rdi = t139;

    // 0x140c60f1e: sub rdi, rcx
    rdi = v9479;

    // 0x140c60f2b: add r10, rdi
    r10 = t140;

    // 0x140c60f2e: imul r10, r11
    r10 = v9497;

    // 0x140c60f32: sub r8, rax
    r8 = t141;

    // 0x140c60f35: sub r8, rcx
    r8 = v9509;

    // 0x140c60f38: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5828;

    // 0x140c60f3f: add rdi, r8
    rdi = t142;

    // 0x140c60f42: add rdx, r8
    rdx = v9517;

    // 0x140c60f45: add rsi, rax
    rsi = t143;

    // 0x140c60f48: add rsi, rcx
    rsi = v9543;

    // 0x140c60f4b: mov rax, rdi
    rax = v9527;

    // 0x140c60f4e: sub rax, r10
    rax = t144;

    // 0x140c60f51: sub rdx, r10
    rdx = t145;

    // 0x140c60f54: add rsi, r10
    rsi = t146;

    // 0x140c60f57: imul rax, r15
    rax = v9561;

    // 0x140c60f5b: sub rdx, rax
    rdx = t147;

    // 0x140c60f5e: add rsi, rax
    rsi = t148;

    // 0x140c60f6b: add rcx, rsi
    rcx = t149;

    // 0x140c60f72: add rcx, rdx
    rcx = v9607;

    // 0x140c60f75: mov r8, rbx
    r8 = v9442;

    // 0x140c60f87: mov rsi, rbx
    rsi = v9442;

    // 0x140c60fa2: mov r10, qword ptr [rbp - 0x80]
    r10 = v5313;

    // 0x140c60fa6: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5900;

    // 0x140c60fb7: or rax, rsi
    rax = v9640;

    // 0x140c60fbd: mov rsi, r8
    rsi = v9627;

    // 0x140c60fe2: or rax, rsi
    rax = v9757;

    // 0x140c60fec: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2673;

    // 0x140c60ff3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7716;

    // 0x140c60ffe: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8390;

    // 0x140c61009: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8371;

    // 0x140c61014: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8568;

    // 0x140c6101f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8664;

    // 0x140c6102a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8751;

    // 0x140c61032: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8813;

    // 0x140c6104e: seta cl
    rcx = t150;

    // 0x140c61051: xor cl, r8b
    rcx = t150;

    // 0x140c6105b: btr rax, 0x3f
    rax = v9778;

    // 0x140c61060: or rax, rcx
    rax = v9945;

    // 0x140c61063: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3193;

    // 0x140c6106a: sub rcx, rax
    rcx = t151;

    // 0x140c6106d: imul rcx, qword ptr [rbp - 0x70]
    rcx = v9956;

    // 0x140c61072: add rcx, rax
    rcx = t152;

    // 0x140c6107c: mov r8, qword ptr [rbp - 0x168]
    r8 = v3219;

    // 0x140c61083: mov rax, r8
    rax = v9987;

    // 0x140c610a5: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3232;

    // 0x140c610b4: add rsi, rdx
    rsi = v10004;

    // 0x140c610b7: add rsi, rcx
    rsi = v9997;

    // 0x140c610ba: add rax, r8
    rax = v9987;

    // 0x140c610ce: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6706;

    // 0x140c610d5: sub rcx, qword ptr [rbp - 0x68]
    rcx = t153;

    // 0x140c610e3: add rax, rcx
    rax = t154;

    // 0x140c610e6: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2792;

    // 0x140c610ed: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4954;

    // 0x140c610f7: mov rdi, rcx
    rdi = v10096;

    // 0x140c610fa: mov r15, rcx
    r15 = v10096;

    // 0x140c610fd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6511;

    // 0x140c61101: imul rdi, rsi
    rdi = v10104;

    // 0x140c6110f: imul rdx, qword ptr [rbp - 0x10]
    rdx = t155;

    // 0x140c6111e: add r12, rdx
    r12 = t156;

    // 0x140c61121: imul r12, rsi
    r12 = v10122;

    // 0x140c61132: mov r9, qword ptr [rbp - 0x178]
    r9 = v3245;

    // 0x140c61139: imul r8, r9
    r8 = t157;

    // 0x140c6113d: sub r9, r14
    r9 = t158;

    // 0x140c61140: mov r10, qword ptr [rbp - 0x28]
    r10 = v6635;

    // 0x140c61148: sub rdx, r12
    rdx = t159;

    // 0x140c61155: add rsi, rdx
    rsi = t160;

    // 0x140c61160: add rdi, r10
    rdi = v10110;

    // 0x140c61177: mov r13, qword ptr [rbp - 0x50]
    r13 = v6994;

    // 0x140c61183: sub r9, r11
    r9 = v10150;

    // 0x140c61186: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7113;

    // 0x140c61191: sub rdi, r10
    rdi = v10237;

    // 0x140c61194: sub rdi, r15
    rdi = v10245;

    // 0x140c61197: sub rdi, r9
    rdi = v10253;

    // 0x140c611a7: add r11, r14
    r11 = v10134;

    // 0x140c611aa: sub r8, r14
    r8 = t161;

    // 0x140c611ad: sub r8, r10
    r8 = v10287;

    // 0x140c611b0: sub r8, r15
    r8 = v10295;

    // 0x140c611b3: add r11, r9
    r11 = v10279;

    // 0x140c611b6: sub r8, r9
    r8 = v10303;

    // 0x140c611b9: mov r10, qword ptr [rbp - 0x20]
    r10 = v7454;

    // 0x140c611bd: imul rbx, r10
    rbx = v10271;

    // 0x140c611c4: sub r8, rbx
    r8 = t162;

    // 0x140c611c7: mov r14, qword ptr [rbp - 0x48]
    r14 = v7679;

    // 0x140c611cf: add r8, r11
    r8 = v10333;

    // 0x140c611d2: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2673;

    // 0x140c611e0: add rax, qword ptr [rbp - 0x68]
    rax = v6157;

    // 0x140c611e4: mov r8, qword ptr [rbp - 0x128]
    r8 = v7184;

    // 0x140c611eb: sub r8, rax
    r8 = t163;

    // 0x140c611f8: add rdi, r8
    rdi = t164;

    // 0x140c611ff: mov r8, qword ptr [rbp - 0x120]
    r8 = v7615;

    // 0x140c61206: sub r8, rax
    r8 = t165;

    // 0x140c61209: sub r8, rdi
    r8 = v10410;

    // 0x140c6120c: mov r11, r8
    r11 = v10418;

    // 0x140c61219: add r8, r11
    r8 = t166;

    // 0x140c6121c: add rax, qword ptr [rbp - 0xf8]
    rax = t167;

    // 0x140c61223: add rax, rdi
    rax = v10438;

    // 0x140c61230: add rdi, rax
    rdi = t168;

    // 0x140c61237: add rdi, r8
    rdi = v10456;

    // 0x140c6124b: imul rax, qword ptr [rbp - 0x10]
    rax = t169;

    // 0x140c61250: sub rdx, rsi
    rdx = v10164;

    // 0x140c6125d: add rdi, rdx
    rdi = t170;

    // 0x140c61260: imul rdi, r13
    rdi = v10503;

    // 0x140c61264: sub rdx, rdi
    rdx = t171;

    // 0x140c61271: add r8, rdx
    r8 = t172;

    // 0x140c61278: sub rdx, r8
    rdx = v10515;

    // 0x140c61285: add r9, rdx
    r9 = t173;

    // 0x140c61288: imul r9, r10
    r9 = v10547;

    // 0x140c6128c: sub rdx, r9
    rdx = t174;

    // 0x140c61299: add r10, rdx
    r10 = t175;

    // 0x140c612a0: add rax, qword ptr [rbp - 0xe0]
    rax = t176;

    // 0x140c612a7: add rax, r12
    rax = t177;

    // 0x140c612aa: add rax, rsi
    rax = v10589;

    // 0x140c612ad: add rax, rdi
    rax = t178;

    // 0x140c612b0: add rax, r8
    rax = v10605;

    // 0x140c612b3: add rax, r9
    rax = t179;

    // 0x140c612b6: add rax, r10
    rax = v10621;

    // 0x140c612c3: add rcx, rax
    rcx = t180;

    // 0x140c612c6: add rcx, qword ptr [rbp - 0x30]
    rcx = t181;

    // 0x140c612ca: mov r12, rbx
    r12 = v10363;

    // 0x140c612d4: pop rbp
    rbp = v2057;

    // 0x1403966ac: mov rsp, r12
    rsp = v10655;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8314;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9852;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9865;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9878;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9891;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9365;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9619;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9968;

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
    rdx = v10355;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403966bc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t189;
    *(uint8_t*)0x7fff001fee76 = t190;
    *(uint8_t*)0x7fff001fee75 = t191;
    *(uint8_t*)0x7fff001fee74 = t192;
    *(uint8_t*)0x7fff001fee73 = t193;
    *(uint8_t*)0x7fff001fee72 = t194;
    *(uint8_t*)0x7fff001fee71 = t195;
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
    *(uint8_t*)0x7fff001fee97 = t196;
    *(uint8_t*)0x7fff001fee96 = t197;
    *(uint8_t*)0x7fff001fee95 = t198;
    *(uint8_t*)0x7fff001fee94 = t199;
    *(uint8_t*)0x7fff001fee93 = t200;
    *(uint8_t*)0x7fff001fee92 = t201;
    *(uint8_t*)0x7fff001fee91 = t202;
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
    *(uint8_t*)0x7fff001feecf = t203;
    *(uint8_t*)0x7fff001feece = t204;
    *(uint8_t*)0x7fff001feecd = t205;
    *(uint8_t*)0x7fff001feecc = t206;
    *(uint8_t*)0x7fff001feecb = t207;
    *(uint8_t*)0x7fff001feeca = t208;
    *(uint8_t*)0x7fff001feec9 = t209;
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
    *(uint8_t*)0x7fff001fee27 = t210;
    *(uint8_t*)0x7fff001fee26 = t211;
    *(uint8_t*)0x7fff001fee25 = t212;
    *(uint8_t*)0x7fff001fee24 = t213;
    *(uint8_t*)0x7fff001fee23 = t214;
    *(uint8_t*)0x7fff001fee22 = t215;
    *(uint8_t*)0x7fff001fee21 = t216;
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
    *(uint8_t*)0x7fff001fef2f = t217;
    *(uint8_t*)0x7fff001fef2e = t218;
    *(uint8_t*)0x7fff001fef2d = t219;
    *(uint8_t*)0x7fff001fef2c = t220;
    *(uint8_t*)0x7fff001fef2b = t221;
    *(uint8_t*)0x7fff001fef2a = t222;
    *(uint8_t*)0x7fff001fef29 = t223;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t224;
    *(uint8_t*)0x7fff001fef3e = t225;
    *(uint8_t*)0x7fff001fef3d = t226;
    *(uint8_t*)0x7fff001fef3c = t227;
    *(uint8_t*)0x7fff001fef3b = t228;
    *(uint8_t*)0x7fff001fef3a = t229;
    *(uint8_t*)0x7fff001fef39 = t230;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t231;
    *(uint8_t*)0x7fff001fef46 = t232;
    *(uint8_t*)0x7fff001fef45 = t233;
    *(uint8_t*)0x7fff001fef44 = t234;
    *(uint8_t*)0x7fff001fef43 = t235;
    *(uint8_t*)0x7fff001fef42 = t236;
    *(uint8_t*)0x7fff001fef41 = t237;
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
    *(uint8_t*)0x7fff001fef67 = t238;
    *(uint8_t*)0x7fff001fef66 = t239;
    *(uint8_t*)0x7fff001fef65 = t240;
    *(uint8_t*)0x7fff001fef64 = t241;
    *(uint8_t*)0x7fff001fef63 = t242;
    *(uint8_t*)0x7fff001fef62 = t243;
    *(uint8_t*)0x7fff001fef61 = t244;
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
    *(uint8_t*)0x7fff001fef97 = t245;
    *(uint8_t*)0x7fff001fef96 = t246;
    *(uint8_t*)0x7fff001fef95 = t247;
    *(uint8_t*)0x7fff001fef94 = t248;
    *(uint8_t*)0x7fff001fef93 = t249;
    *(uint8_t*)0x7fff001fef92 = t250;
    *(uint8_t*)0x7fff001fef91 = t251;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t252;
    *(uint8_t*)0x7fff001fef9e = t253;
    *(uint8_t*)0x7fff001fef9d = t254;
    *(uint8_t*)0x7fff001fef9c = t255;
    *(uint8_t*)0x7fff001fef9b = t256;
    *(uint8_t*)0x7fff001fef9a = t257;
    *(uint8_t*)0x7fff001fef99 = t258;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t259;
    *(uint8_t*)0x7fff001fefb6 = t260;
    *(uint8_t*)0x7fff001fefb5 = t261;
    *(uint8_t*)0x7fff001fefb4 = t262;
    *(uint8_t*)0x7fff001fefb3 = t263;
    *(uint8_t*)0x7fff001fefb2 = t264;
    *(uint8_t*)0x7fff001fefb1 = t265;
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

    // 0x140438ba1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140185c98: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140185ca9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c5fa9b: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c5faab: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x140c5fac2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x140c5fad1: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x140c5fad8: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x400;

    // 0x140c5fafd: cmp r13, rax
    *(bytes<0>*)<sym> = 0x56a6159ce358b277;

    // 0x140c5fb10: cmp r13, rax
    *(bytes<0>*)<sym> = 0x56a6159ce358b278;

    // 0x140c5fb22: cmp r13, rax
    *(bytes<0>*)<sym> = 0x608aaff7efa94e9c;

    // 0x140c5fb2b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2942;

    // 0x140c5fb39: cmp r13, rax
    *(bytes<0>*)<sym> = 0x608aaff7efa94e9b;

    // 0x140c5fb4a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2923;

    // 0x140c5fb51: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2993;

    // 0x140c5fb65: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v2890;

    // 0x140c5fb74: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x3;
    *(uint8_t*)0x7fff001fed3e = 0xcb;
    *(uint8_t*)0x7fff001fed3d = 0x2b;
    *(uint8_t*)0x7fff001fed3c = 0x73;
    *(uint8_t*)0x7fff001fed3b = 0x35;
    *(uint8_t*)0x7fff001fed3a = 0xe7;
    *(uint8_t*)0x7fff001fed39 = 0x3c;
    *(uint64_t*)0x7fff001fed38 = v3037;

    // 0x140c5fb80: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t266;
    *(uint8_t*)0x7fff001fecd6 = t267;
    *(uint8_t*)0x7fff001fecd5 = t268;
    *(uint8_t*)0x7fff001fecd4 = t269;
    *(uint8_t*)0x7fff001fecd3 = t270;
    *(uint8_t*)0x7fff001fecd2 = t271;
    *(uint8_t*)0x7fff001fecd1 = t272;
    *(uint64_t*)0x7fff001fecd0 = v3050;

    // 0x140c5fb8c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3063;

    // 0x140c5fb98: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3076;

    // 0x140c5fba4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t273;
    *(uint8_t*)0x7fff001fed96 = t274;
    *(uint8_t*)0x7fff001fed95 = t275;
    *(uint8_t*)0x7fff001fed94 = t276;
    *(uint8_t*)0x7fff001fed93 = t277;
    *(uint8_t*)0x7fff001fed92 = t278;
    *(uint8_t*)0x7fff001fed91 = t279;
    *(uint64_t*)0x7fff001fed90 = v3089;

    // 0x140c5fbb0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t280;
    *(uint8_t*)0x7fff001fedd6 = t281;
    *(uint8_t*)0x7fff001fedd5 = t282;
    *(uint8_t*)0x7fff001fedd4 = t283;
    *(uint8_t*)0x7fff001fedd3 = t284;
    *(uint8_t*)0x7fff001fedd2 = t285;
    *(uint8_t*)0x7fff001fedd1 = t286;
    *(uint64_t*)0x7fff001fedd0 = v3102;

    // 0x140c5fbbc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t287;
    *(uint8_t*)0x7fff001fed76 = t288;
    *(uint8_t*)0x7fff001fed75 = t289;
    *(uint8_t*)0x7fff001fed74 = t290;
    *(uint8_t*)0x7fff001fed73 = t291;
    *(uint8_t*)0x7fff001fed72 = t292;
    *(uint8_t*)0x7fff001fed71 = t293;
    *(uint64_t*)0x7fff001fed70 = v3115;

    // 0x140c5fbcb: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3128;

    // 0x140c5fbd7: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3141;

    // 0x140c5fbe6: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t294;
    *(uint8_t*)0x7fff001fed4e = t295;
    *(uint8_t*)0x7fff001fed4d = t296;
    *(uint8_t*)0x7fff001fed4c = t297;
    *(uint8_t*)0x7fff001fed4b = t298;
    *(uint8_t*)0x7fff001fed4a = t299;
    *(uint8_t*)0x7fff001fed49 = t300;
    *(uint64_t*)0x7fff001fed48 = v3154;

    // 0x140c5fbf5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3167;

    // 0x140c5fc01: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t301;
    *(uint8_t*)0x7fff001fedae = t302;
    *(uint8_t*)0x7fff001fedad = t303;
    *(uint8_t*)0x7fff001fedac = t304;
    *(uint8_t*)0x7fff001fedab = t305;
    *(uint8_t*)0x7fff001fedaa = t306;
    *(uint8_t*)0x7fff001feda9 = t307;
    *(uint64_t*)0x7fff001feda8 = v3180;

    // 0x140c5fc10: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t308;
    *(uint8_t*)0x7fff001fed66 = t309;
    *(uint8_t*)0x7fff001fed65 = t310;
    *(uint8_t*)0x7fff001fed64 = t311;
    *(uint8_t*)0x7fff001fed63 = t312;
    *(uint8_t*)0x7fff001fed62 = t313;
    *(uint8_t*)0x7fff001fed61 = t314;
    *(uint64_t*)0x7fff001fed60 = v3193;

    // 0x140c5fc1f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t315;
    *(uint8_t*)0x7fff001fed8e = t316;
    *(uint8_t*)0x7fff001fed8d = t317;
    *(uint8_t*)0x7fff001fed8c = t318;
    *(uint8_t*)0x7fff001fed8b = t319;
    *(uint8_t*)0x7fff001fed8a = t320;
    *(uint8_t*)0x7fff001fed89 = t321;
    *(uint64_t*)0x7fff001fed88 = v3206;

    // 0x140c5fc2e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3219;

    // 0x140c5fc3d: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3232;

    // 0x140c5fc4c: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t322;
    *(uint8_t*)0x7fff001fecbe = t323;
    *(uint8_t*)0x7fff001fecbd = t324;
    *(uint8_t*)0x7fff001fecbc = t325;
    *(uint8_t*)0x7fff001fecbb = t326;
    *(uint8_t*)0x7fff001fecba = t327;
    *(uint8_t*)0x7fff001fecb9 = t328;
    *(uint64_t*)0x7fff001fecb8 = v3245;

    // 0x140c5fc67: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c5fc84: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3319;

    // 0x140c5fc8e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3339;

    // 0x140c5fcbd: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2223cc4500903261;

    // 0x140c5fcc0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140c5fcd1: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2223cc4500903262;

    // 0x140c5fce7: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3433;

    // 0x140c5fd1c: cmp r15, r14
    *(bytes<0>*)<sym> = v3515;

    // 0x140c5fd1f: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x140c5fd30: cmp rdx, r14
    *(bytes<0>*)<sym> = v3489;

    // 0x140c5fd88: cmp rbx, r14
    *(bytes<0>*)<sym> = v3638;

    // 0x140c5fdd0: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3737;

    // 0x140c5fdf7: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x60;

    // 0x140c5fdfd: mov qword ptr [r8 + rsi], rdi
    *(uint64_t*)0x7fff001fee18 = v3602;

    // 0x140c5fe0d: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3770;

    // 0x140c5fe1c: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c5fe3d: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c5fe6d: mov qword ptr [r14 + rcx], rax
    *(uint8_t*)0x7fff001fee1f = t329;
    *(uint8_t*)0x7fff001fee1e = t330;
    *(uint8_t*)0x7fff001fee1d = t331;
    *(uint8_t*)0x7fff001fee1c = t332;
    *(uint8_t*)0x7fff001fee1b = t333;
    *(uint8_t*)0x7fff001fee1a = t334;
    *(uint8_t*)0x7fff001fee19 = t335;
    *(uint64_t*)0x7fff001fee18 = v3993;

    // 0x140c5fed0: mov ecx, esi
    *(bytes<0>*)<sym> = t336;

    // 0x140c5fed2: and ecx, ebx
    *(bytes<0>*)<sym> = t337;

    // 0x140c5fed4: lea eax, [rsi + 0x60]
    *(bytes<0>*)<sym> = t338;

    // 0x140c5fed7: and eax, ebx
    *(bytes<0>*)<sym> = t339;

    // 0x140c5fee3: mov esi, edx
    *(bytes<0>*)<sym> = t340;

    // 0x140c5fee5: and esi, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x140c5fee7: cmp eax, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x140c5fee9: adc edx, 0
    *(bytes<0>*)<sym> = t343;

    // 0x140c5fef5: and ecx, ebx
    *(bytes<0>*)<sym> = t344;

    // 0x140c5fefd: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = v4004;
    *(uint8_t*)0x7fff001fecfe = v4005;
    *(uint8_t*)0x7fff001fecfd = v4006;
    *(uint8_t*)0x7fff001fecfc = v4007;
    *(uint8_t*)0x7fff001fecfb = v4008;
    *(uint8_t*)0x7fff001fecfa = v4009;
    *(uint8_t*)0x7fff001fecf9 = v4010;
    *(uint64_t*)0x7fff001fecf8 = v4157;

    // 0x140c5ff08: mov edi, edx
    *(bytes<0>*)<sym> = t345;

    // 0x140c5ff0a: and edi, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x140c5ff0c: cmp ecx, esi
    *(bytes<0>*)<sym> = t347;

    // 0x140c5ff0e: adc edx, 0
    *(bytes<0>*)<sym> = t348;

    // 0x140c5ff27: and ecx, ebx
    *(bytes<0>*)<sym> = t349;

    // 0x140c5ff30: cmp edi, ecx
    *(bytes<0>*)<sym> = t350;

    // 0x140c5ff37: movzx ecx, cl
    *(bytes<0>*)<sym> = t351;
    *(bytes<0>*)<sym> = t352;

    // 0x140c5ff6a: cmp rcx, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x8;

    // 0x140c5ff7a: mov qword ptr [rdx + rax], rdi
    *(uint64_t*)0x7fff001fee18 = v4402;

    // 0x140c6000a: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4589;

    // 0x140c6004d: mov qword ptr [rdx + rcx], r11
    *(uint64_t*)0x7fff001fee18 = v4589;

    // 0x140c60088: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xba;
    *(uint8_t*)0x7fff001fecf6 = 0xd3;
    *(uint8_t*)0x7fff001fecf5 = 0xca;
    *(uint8_t*)0x7fff001fecf4 = 0xdf;
    *(uint8_t*)0x7fff001fecf3 = 0xb;
    *(uint8_t*)0x7fff001fecf2 = 0xb1;
    *(uint8_t*)0x7fff001fecf1 = 0x8d;
    *(uint64_t*)0x7fff001fecf0 = v4727;

    // 0x140c6009c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x9f;
    *(uint8_t*)0x7fff001fecee = 0xa6;
    *(uint8_t*)0x7fff001feced = 0x4d;
    *(uint8_t*)0x7fff001fecec = 0xea;
    *(uint8_t*)0x7fff001feceb = 0x89;
    *(uint8_t*)0x7fff001fecea = 0xd3;
    *(uint8_t*)0x7fff001fece9 = 0x6e;
    *(uint64_t*)0x7fff001fece8 = v4747;

    // 0x140c600ad: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fee1f = 0x9f;
    *(uint8_t*)0x7fff001fee1e = 0xa6;
    *(uint8_t*)0x7fff001fee1d = 0x4d;
    *(uint8_t*)0x7fff001fee1c = 0xea;
    *(uint64_t*)0x7fff001fee18 = v4747;

    // 0x140c600f4: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001fee1b = 0x75;
    *(uint8_t*)0x7fff001fee1a = 0xd3;
    *(uint8_t*)0x7fff001fee19 = 0x73;
    *(uint32_t*)0x7fff001fee18 = 0x75d37322;

    // 0x140c60153: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x9f;
    *(uint8_t*)0x7fff001fed7e = 0xa6;
    *(uint8_t*)0x7fff001fed7d = 0x4d;
    *(uint8_t*)0x7fff001fed7c = 0xea;
    *(uint8_t*)0x7fff001fed7b = 0x75;
    *(uint8_t*)0x7fff001fed7a = 0xd3;
    *(uint8_t*)0x7fff001fed79 = 0x73;
    *(uint64_t*)0x7fff001fed78 = v4954;

    // 0x140c6015a: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4488;

    // 0x140c60183: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c601f1: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x9f;
    *(uint8_t*)0x7fff001fed1e = 0xa6;
    *(uint8_t*)0x7fff001fed1d = 0x4d;
    *(uint8_t*)0x7fff001fed1c = 0xea;
    *(uint8_t*)0x7fff001fed1b = 0x75;
    *(uint8_t*)0x7fff001fed1a = 0xd3;
    *(uint8_t*)0x7fff001fed19 = 0x73;
    *(uint64_t*)0x7fff001fed18 = v5164;

    // 0x140c6027a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xbf;
    *(uint8_t*)0x7fff001fedb6 = 0x75;
    *(uint8_t*)0x7fff001fedb5 = 0x55;
    *(uint8_t*)0x7fff001fedb4 = 0xea;
    *(uint8_t*)0x7fff001fedb3 = 0xfa;
    *(uint8_t*)0x7fff001fedb2 = 0xa;
    *(uint8_t*)0x7fff001fedb1 = 0x3f;
    *(uint64_t*)0x7fff001fedb0 = v5313;

    // 0x140c60288: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0xd0;
    *(uint8_t*)0x7fff001fed6e = 0x7d;
    *(uint8_t*)0x7fff001fed6d = 0xe4;
    *(uint8_t*)0x7fff001fed6c = 0x38;
    *(uint8_t*)0x7fff001fed6b = 0xed;
    *(uint8_t*)0x7fff001fed6a = 0x75;
    *(uint8_t*)0x7fff001fed69 = 0x8c;
    *(uint64_t*)0x7fff001fed68 = v2874;

    // 0x140c60296: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5352;

    // 0x140c60379: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6037f: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x1f1850c1;

    // 0x140c603b1: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c603bf: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c603d0: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x56a55d2a;

    // 0x140c603f7: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xeb;
    *(uint8_t*)0x7fff001fece6 = 0x52;
    *(uint8_t*)0x7fff001fece5 = 0xae;
    *(uint8_t*)0x7fff001fece4 = 0x95;
    *(uint8_t*)0x7fff001fece3 = 0x1f;
    *(uint8_t*)0x7fff001fece2 = 0x18;
    *(uint8_t*)0x7fff001fece1 = 0x50;
    *(uint64_t*)0x7fff001fece0 = v5828;

    // 0x140c60423: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xeb;
    *(uint8_t*)0x7fff001fecde = 0x52;
    *(uint8_t*)0x7fff001fecdd = 0xae;
    *(uint8_t*)0x7fff001fecdc = 0x95;
    *(uint8_t*)0x7fff001fecdb = 0x1f;
    *(uint8_t*)0x7fff001fecda = 0x18;
    *(uint8_t*)0x7fff001fecd9 = 0x50;
    *(uint64_t*)0x7fff001fecd8 = v5900;

    // 0x140c60501: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t353;
    *(uint8_t*)0x7fff001fedce = t354;
    *(uint8_t*)0x7fff001fedcd = t355;
    *(uint8_t*)0x7fff001fedcc = t356;
    *(uint8_t*)0x7fff001fedcb = t357;
    *(uint8_t*)0x7fff001fedca = t358;
    *(uint8_t*)0x7fff001fedc9 = t359;
    *(uint64_t*)0x7fff001fedc8 = v6157;

    // 0x140c60556: cmp r9, rcx
    *(bytes<0>*)<sym> = t360;

    // 0x140c60588: and r9d, esi
    *(bytes<0>*)<sym> = t361;

    // 0x140c6058e: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v6323;

    // 0x140c60622: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xe8;

    // 0x140c6062f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6511;

    // 0x140c60689: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc05569904347ae89;

    // 0x140c6069e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6635;

    // 0x140c606d1: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x30;
    *(uint8_t*)0x7fff001fed06 = 0x85;
    *(uint8_t*)0x7fff001fed05 = 0xb5;
    *(uint8_t*)0x7fff001fed04 = 0x48;
    *(uint8_t*)0x7fff001fed03 = 0x37;
    *(uint8_t*)0x7fff001fed02 = 0x85;
    *(uint8_t*)0x7fff001fed01 = 0x8b;
    *(uint64_t*)0x7fff001fed00 = v6706;

    // 0x140c60761: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xba;
    *(uint8_t*)0x7fff001fed26 = 0x14;
    *(uint8_t*)0x7fff001fed25 = 0xfb;
    *(uint8_t*)0x7fff001fed24 = 0x7b;
    *(uint8_t*)0x7fff001fed23 = 0xc0;
    *(uint8_t*)0x7fff001fed22 = 0x77;
    *(uint8_t*)0x7fff001fed21 = 0x45;
    *(uint64_t*)0x7fff001fed20 = v6877;

    // 0x140c607a4: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x8a;
    *(uint8_t*)0x7fff001fed2e = 0x4e;
    *(uint8_t*)0x7fff001fed2d = 0xe5;
    *(uint8_t*)0x7fff001fed2c = 0x63;
    *(uint8_t*)0x7fff001fed2b = 0x2d;
    *(uint8_t*)0x7fff001fed2a = 0x6c;
    *(uint8_t*)0x7fff001fed29 = 0x22;
    *(uint64_t*)0x7fff001fed28 = v6955;

    // 0x140c607c5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6994;

    // 0x140c60815: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x7d;
    *(uint8_t*)0x7fff001fed36 = 0x95;
    *(uint8_t*)0x7fff001fed35 = 0x16;
    *(uint8_t*)0x7fff001fed34 = 0xde;
    *(uint8_t*)0x7fff001fed33 = 0xc5;
    *(uint8_t*)0x7fff001fed32 = 0x1b;
    *(uint8_t*)0x7fff001fed31 = 0xcd;
    *(uint64_t*)0x7fff001fed30 = v7089;

    // 0x140c6082d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7113;

    // 0x140c60860: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x58;
    *(uint8_t*)0x7fff001fed0e = 0xdd;
    *(uint8_t*)0x7fff001fed0d = 0x18;
    *(uint8_t*)0x7fff001fed0c = 0x55;
    *(uint8_t*)0x7fff001fed0b = 0x8a;
    *(uint8_t*)0x7fff001fed0a = 0x41;
    *(uint8_t*)0x7fff001fed09 = 0x7;
    *(uint64_t*)0x7fff001fed08 = v7184;

    // 0x140c6094d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7454;

    // 0x140c6099e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6e81659e9b6eec40;

    // 0x140c609d1: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0xf2;
    *(uint8_t*)0x7fff001fed16 = 0x91;
    *(uint8_t*)0x7fff001fed15 = 0x88;
    *(uint8_t*)0x7fff001fed14 = 0x28;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0x33;
    *(uint8_t*)0x7fff001fed11 = 0x99;
    *(uint64_t*)0x7fff001fed10 = v7615;

    // 0x140c60a19: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t369;
    *(uint8_t*)0x7fff001fee06 = t370;
    *(uint8_t*)0x7fff001fee05 = t371;
    *(uint8_t*)0x7fff001fee04 = t372;
    *(uint8_t*)0x7fff001fee03 = t373;
    *(uint8_t*)0x7fff001fee02 = t374;
    *(uint8_t*)0x7fff001fee01 = t375;
    *(uint64_t*)0x7fff001fee00 = v7716;

    // 0x140c60a69: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xf67f7bfc;

    // 0x140c60a70: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xe4e84a13;

    // 0x140c60aa2: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x6ffd7ef;

    // 0x140c60aad: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x6ffd7ef;

    // 0x140c60ac1: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xdc80545b;

    // 0x140c60bda: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8371;

    // 0x140c60be4: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8390;

    // 0x140c60c45: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8506;

    // 0x140c60c56: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7679;

    // 0x140c60c67: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t376;
    *(uint8_t*)0x7fff001fed86 = t377;
    *(uint8_t*)0x7fff001fed85 = t378;
    *(uint8_t*)0x7fff001fed84 = t379;
    *(uint8_t*)0x7fff001fed83 = t380;
    *(uint8_t*)0x7fff001fed82 = t381;
    *(uint8_t*)0x7fff001fed81 = t382;
    *(uint64_t*)0x7fff001fed80 = v8568;

    // 0x140c60ca1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8642;

    // 0x140c60cac: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v8664;

    // 0x140c60cf6: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xeb;
    *(uint8_t*)0x7fff001fedd6 = 0x52;
    *(uint8_t*)0x7fff001fedd5 = 0xae;
    *(uint8_t*)0x7fff001fedd4 = 0x95;
    *(uint8_t*)0x7fff001fedd3 = 0x1f;
    *(uint8_t*)0x7fff001fedd2 = 0x18;
    *(uint8_t*)0x7fff001fedd1 = 0x50;
    *(uint64_t*)0x7fff001fedd0 = v8751;

    // 0x140c60d32: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xd5;
    *(uint8_t*)0x7fff001fed76 = 0x68;
    *(uint8_t*)0x7fff001fed75 = 0x1a;
    *(uint8_t*)0x7fff001fed74 = 0x72;
    *(uint8_t*)0x7fff001fed73 = 0xec;
    *(uint8_t*)0x7fff001fed72 = 0x40;
    *(uint8_t*)0x7fff001fed71 = 0x9b;
    *(uint64_t*)0x7fff001fed70 = v8813;

    // 0x140c60d6a: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60d78: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x140c60da8: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60dc3: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60dcc: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x140c60e10: cmp ebx, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60e1c: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60e2d: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x140c60e37: test esi, 0x1fffc1
    *(bytes<0>*)<sym> = 0x1fffc1;

    // 0x140c60f93: cmp eax, edx
    *(bytes<0>*)<sym> = 0xdc;

    // 0x140c60fad: mov qword ptr [rdx + r10], rbx
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0xae;
    *(uint8_t*)0x7fff001ff00c = 0x95;
    *(uint8_t*)0x7fff001ff00b = 0x1f;
    *(uint8_t*)0x7fff001ff00a = 0x18;
    *(uint8_t*)0x7fff001ff009 = 0x50;
    *(uint64_t*)0x7fff001ff008 = v9685;

    // 0x140c60fc9: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60fe9: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60ff7: mov qword ptr [r10], rsi
    *(uint8_t*)0x7fff001fee47 = t383;
    *(uint8_t*)0x7fff001fee46 = t384;
    *(uint8_t*)0x7fff001fee45 = t385;
    *(uint8_t*)0x7fff001fee44 = t386;
    *(uint8_t*)0x7fff001fee43 = t387;
    *(uint8_t*)0x7fff001fee42 = t388;
    *(uint8_t*)0x7fff001fee41 = t389;
    *(uint64_t*)0x7fff001fee40 = v9802;

    // 0x140c60ffa: mov qword ptr [r10 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t390;
    *(uint8_t*)0x7fff001fee4e = t391;
    *(uint8_t*)0x7fff001fee4d = t392;
    *(uint8_t*)0x7fff001fee4c = t393;
    *(uint8_t*)0x7fff001fee4b = t394;
    *(uint8_t*)0x7fff001fee4a = t395;
    *(uint8_t*)0x7fff001fee49 = t396;
    *(uint64_t*)0x7fff001fee48 = v8314;

    // 0x140c61005: mov qword ptr [r10 + 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9826;

    // 0x140c61010: mov qword ptr [r10 + 0x10], rsi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9839;

    // 0x140c6101b: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t397;
    *(uint8_t*)0x7fff001fee76 = t398;
    *(uint8_t*)0x7fff001fee75 = t399;
    *(uint8_t*)0x7fff001fee74 = t400;
    *(uint8_t*)0x7fff001fee73 = t401;
    *(uint8_t*)0x7fff001fee72 = t402;
    *(uint8_t*)0x7fff001fee71 = t403;
    *(uint64_t*)0x7fff001fee70 = v9852;

    // 0x140c61026: mov qword ptr [r10 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9865;

    // 0x140c6102e: mov qword ptr [r10 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = 0xeb;
    *(uint8_t*)0x7fff001fee96 = 0x52;
    *(uint8_t*)0x7fff001fee95 = 0xae;
    *(uint8_t*)0x7fff001fee94 = 0x95;
    *(uint8_t*)0x7fff001fee93 = 0x1f;
    *(uint8_t*)0x7fff001fee92 = 0x18;
    *(uint8_t*)0x7fff001fee91 = 0x50;
    *(uint64_t*)0x7fff001fee90 = v9878;

    // 0x140c61039: mov qword ptr [r10 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0xd5;
    *(uint8_t*)0x7fff001feece = 0x68;
    *(uint8_t*)0x7fff001feecd = 0x1a;
    *(uint8_t*)0x7fff001feecc = 0x72;
    *(uint8_t*)0x7fff001feecb = 0xec;
    *(uint8_t*)0x7fff001feeca = 0x40;
    *(uint8_t*)0x7fff001feec9 = 0x9b;
    *(uint64_t*)0x7fff001feec8 = v9891;

    // 0x140c61040: mov qword ptr [r10 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t404;
    *(uint8_t*)0x7fff001fef2e = t405;
    *(uint8_t*)0x7fff001fef2d = t406;
    *(uint8_t*)0x7fff001fef2c = t407;
    *(uint8_t*)0x7fff001fef2b = t408;
    *(uint8_t*)0x7fff001fef2a = t409;
    *(uint8_t*)0x7fff001fef29 = t410;
    *(uint64_t*)0x7fff001fef28 = v9365;

    // 0x140c61047: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t411;
    *(uint8_t*)0x7fff001fef36 = t412;
    *(uint8_t*)0x7fff001fef35 = t413;
    *(uint8_t*)0x7fff001fef34 = t414;
    *(uint8_t*)0x7fff001fef33 = t415;
    *(uint8_t*)0x7fff001fef32 = t416;
    *(uint8_t*)0x7fff001fef31 = t417;
    *(uint64_t*)0x7fff001fef30 = v9619;

    // 0x140c61075: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t418;
    *(uint8_t*)0x7fff001fef46 = t419;
    *(uint8_t*)0x7fff001fef45 = t420;
    *(uint8_t*)0x7fff001fef44 = t421;
    *(uint8_t*)0x7fff001fef43 = t422;
    *(uint8_t*)0x7fff001fef42 = t423;
    *(uint8_t*)0x7fff001fef41 = t424;
    *(uint64_t*)0x7fff001fef40 = v9968;

    // 0x140c610c0: mov qword ptr [r10 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10042;

    // 0x140c610c7: mov qword ptr [r10 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10034;

    // 0x140c611d9: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10355;

    // 0x140c6123a: mov qword ptr [rbx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t425;
    *(uint8_t*)0x7fff001fefde = t426;
    *(uint8_t*)0x7fff001fefdd = t427;
    *(uint8_t*)0x7fff001fefdc = t428;
    *(uint8_t*)0x7fff001fefdb = t429;
    *(uint8_t*)0x7fff001fefda = t430;
    *(uint8_t*)0x7fff001fefd9 = t431;
    *(uint64_t*)0x7fff001fefd8 = v10468;

    // 0x1403966af: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x1403966b4;

    // 0x1403966bc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x66;
    *(uint64_t*)0x7fff001feff8 = 0x1403966c0;

    // 0xeb52ae951f1850c1: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t432;
    *(uint8_t*)0xeb52ae951f1850c1 = t432;

    // 0xeb52ae951f1850c3: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t433;
    *(uint8_t*)0xeb52ae951f1850c1 = t433;

    // 0xeb52ae951f1850c5: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t434;
    *(uint8_t*)0xeb52ae951f1850c1 = t434;

    // 0xeb52ae951f1850c7: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t435;
    *(uint8_t*)0xeb52ae951f1850c1 = t435;

    // 0xeb52ae951f1850c9: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t436;
    *(uint8_t*)0xeb52ae951f1850c1 = t436;

    // 0xeb52ae951f1850cb: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t437;
    *(uint8_t*)0xeb52ae951f1850c1 = t437;

    // 0xeb52ae951f1850cd: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t438;
    *(uint8_t*)0xeb52ae951f1850c1 = t438;

    // 0xeb52ae951f1850cf: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t439;
    *(uint8_t*)0xeb52ae951f1850c1 = t439;

    // 0xeb52ae951f1850d1: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t440;
    *(uint8_t*)0xeb52ae951f1850c1 = t440;

    // 0xeb52ae951f1850d3: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t441;
    *(uint8_t*)0xeb52ae951f1850c1 = t441;

    // 0xeb52ae951f1850d5: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t442;
    *(uint8_t*)0xeb52ae951f1850c1 = t442;

    // 0xeb52ae951f1850d7: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t443;
    *(uint8_t*)0xeb52ae951f1850c1 = t443;

    // 0xeb52ae951f1850d9: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t444;
    *(uint8_t*)0xeb52ae951f1850c1 = t444;

    // 0xeb52ae951f1850db: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t445;
    *(uint8_t*)0xeb52ae951f1850c1 = t445;

    // 0xeb52ae951f1850dd: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t446;
    *(uint8_t*)0xeb52ae951f1850c1 = t446;

    // 0xeb52ae951f1850df: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t447;
    *(uint8_t*)0xeb52ae951f1850c1 = t447;

    // 0xeb52ae951f1850e1: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t448;
    *(uint8_t*)0xeb52ae951f1850c1 = t448;

    // 0xeb52ae951f1850e3: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t449;
    *(uint8_t*)0xeb52ae951f1850c1 = t449;

    // 0xeb52ae951f1850e5: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t450;
    *(uint8_t*)0xeb52ae951f1850c1 = t450;

    // 0xeb52ae951f1850e7: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t451;
    *(uint8_t*)0xeb52ae951f1850c1 = t451;

    // 0xeb52ae951f1850e9: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t452;
    *(uint8_t*)0xeb52ae951f1850c1 = t452;

    // 0xeb52ae951f1850eb: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t453;
    *(uint8_t*)0xeb52ae951f1850c1 = t453;

    // 0xeb52ae951f1850ed: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t454;
    *(uint8_t*)0xeb52ae951f1850c1 = t454;

    // 0xeb52ae951f1850ef: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t455;
    *(uint8_t*)0xeb52ae951f1850c1 = t455;

    // 0xeb52ae951f1850f1: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t456;
    *(uint8_t*)0xeb52ae951f1850c1 = t456;

    // 0xeb52ae951f1850f3: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t457;
    *(uint8_t*)0xeb52ae951f1850c1 = t457;

    // 0xeb52ae951f1850f5: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t458;
    *(uint8_t*)0xeb52ae951f1850c1 = t458;

    // 0xeb52ae951f1850f7: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t459;
    *(uint8_t*)0xeb52ae951f1850c1 = t459;

    // 0xeb52ae951f1850f9: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t460;
    *(uint8_t*)0xeb52ae951f1850c1 = t460;

    // 0xeb52ae951f1850fb: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t461;
    *(uint8_t*)0xeb52ae951f1850c1 = t461;

    // 0xeb52ae951f1850fd: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t462;
    *(uint8_t*)0xeb52ae951f1850c1 = t462;

    // 0xeb52ae951f1850ff: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t463;
    *(uint8_t*)0xeb52ae951f1850c1 = t463;

    // 0xeb52ae951f185101: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t464;
    *(uint8_t*)0xeb52ae951f1850c1 = t464;

    // 0xeb52ae951f185103: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t465;
    *(uint8_t*)0xeb52ae951f1850c1 = t465;

    // 0xeb52ae951f185105: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t466;
    *(uint8_t*)0xeb52ae951f1850c1 = t466;

    // 0xeb52ae951f185107: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t467;
    *(uint8_t*)0xeb52ae951f1850c1 = t467;

    // 0xeb52ae951f185109: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t468;
    *(uint8_t*)0xeb52ae951f1850c1 = t468;

    // 0xeb52ae951f18510b: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t469;
    *(uint8_t*)0xeb52ae951f1850c1 = t469;

    // 0xeb52ae951f18510d: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t470;
    *(uint8_t*)0xeb52ae951f1850c1 = t470;

    // 0xeb52ae951f18510f: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t471;
    *(uint8_t*)0xeb52ae951f1850c1 = t471;

    // 0xeb52ae951f185111: add byte ptr [rax], al
    *(uint8_t*)0xeb52ae951f1850c1 = t472;
    *(uint8_t*)0xeb52ae951f1850c1 = t472;
```
