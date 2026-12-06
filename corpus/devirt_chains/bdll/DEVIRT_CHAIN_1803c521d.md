# Devirtualized pseudocode — chain bdll_1803c521d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c521d` |
| seed | `0x454b677aac12300f` |
| insns_emulated | `3692` |
| expected_insns | `983` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc051baa87e8a5e5b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 970 |
| raw mem_writes | 6497 |
| stmts after lifting | 2373 |
| constant-only writes before fold | 1051 |
| constant-only writes after fold  | 1051 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 527 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7bcdf216f9b0e26b
   rdx = 0x91b22de485a02ba6
   r12 = 0x34b4c62521a7fd01
   r13 = 0x0
   rsp = 0x7fff001fef78
   rip = 0xc051baa87e8a5e5d
```

## CSE common sub-expressions

```
    t1 = (v2842 - v2792)
    t2 = (v2844 + v2835)
    t3 = (v2871 + v2863)
    t4 = (v3031 - v2792)
    t5 = (v3068 - v2885)
    t6 = (v3264 ^ v3262)
    t7 = (v3266 * v3262)
    t8 = (v3277 >> 0x3c)
    t9 = (v3286 >> 0x20)
   t10 = (v3288 >> (zext<64>(extract<7:0>(v3279)) & 0x3f))
   t11 = (v3304 ^ v3302)
   t12 = (v3306 * v3302)
   t13 = (v3317 >> 0x3c)
   t14 = (v3326 >> 0x20)
   t15 = (v3328 >> (zext<64>(extract<7:0>(v3319)) & 0x3f))
   t16 = (v3295 ^ v3273)
   t17 = (v3342 * v3262)
   t18 = (v3335 ^ v3313)
   t19 = (v3353 * v3302)
   t20 = (v3368 ^ v3366)
   t21 = (v3370 * v3366)
   t22 = (v3381 >> 0x3c)
   t23 = (v3390 >> 0x20)
   t24 = (v3392 >> (zext<64>(extract<7:0>(v3383)) & 0x3f))
   t25 = (v3399 ^ v3377)
   t26 = (v3406 * v3366)
   t27 = (v3413 ^ v3349)
   t28 = (v3426 ^ v3424)
   t29 = (v3428 * v3424)
   t30 = (v3439 >> 0x3c)
   t31 = (v3448 >> 0x20)
   t32 = (v3450 >> (zext<64>(extract<7:0>(v3441)) & 0x3f))
   t33 = (v3464 ^ v3417)
   t34 = (v3457 ^ v3435)
   t35 = (v3473 * v3424)
   t36 = (v3480 ^ v3349)
   t37 = (v3491 ^ v3484)
   t38 = (v3364 ^ v3349)
   t39 = (v3533 + v3515)
   t40 = (v3493 | v3466)
   t41 = concat(0x0, ((v3555 == 1) ? 0x1 : 0x0))
   t42 = (v3260 ^ v3559)
   t43 = (v3561 * v3559)
   t44 = (v3572 >> 0x3c)
   t45 = (v3581 >> 0x20)
   t46 = (v3583 >> (zext<64>(extract<7:0>(v3574)) & 0x3f))
   t47 = (v3590 ^ v3568)
   t48 = (v3597 * v3559)
   t49 = (v3604 ^ v3349)
   t50 = concat(0x0, ((v3630 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3674)
   t52 = (v3535 * v3675)
   t53 = (v3879 - v3840)
   t54 = (v3889 + v3840)
   t55 = (v4098 - v4090)
   t56 = (v4108 + v4100)
   t57 = (v4128 ^ v4126)
   t58 = (v4132 * v4126)
   t59 = (v4143 >> 0x3c)
   t60 = (v4152 >> 0x20)
   t61 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t62 = (v4161 ^ v4139)
   t63 = (v4176 * v4126)
   t64 = (v4189 ^ v4187)
   t65 = (v4191 * v4187)
   t66 = (v4202 >> 0x3c)
   t67 = (v4211 >> 0x20)
   t68 = (v4213 >> (zext<64>(extract<7:0>(v4204)) & 0x3f))
   t69 = (v4220 ^ v4198)
   t70 = (v4227 * v4187)
   t71 = (v4183 ^ v4234)
   t72 = (v4245 ^ v4238)
   t73 = (v4256 ^ v4254)
   t74 = (v4258 * v4254)
   t75 = (v4269 >> 0x3c)
   t76 = (v4278 >> 0x20)
   t77 = (v4280 >> (zext<64>(extract<7:0>(v4271)) & 0x3f))
   t78 = (v4287 ^ v4265)
   t79 = (v4294 * v4254)
   t80 = (v4301 ^ v4234)
   t81 = (v4314 ^ v4312)
   t82 = (v4329 * v4312)
   t83 = (v4340 >> 0x3c)
   t84 = (v4349 >> 0x20)
   t85 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
   t86 = (v4365 ^ v4305)
   t87 = (v4367 | v4247)
   t88 = (v4358 ^ v4336)
   t89 = (v4381 * v4312)
   t90 = (v4388 ^ v4234)
   t91 = (v4399 ^ v4392)
   t92 = (v4430 - v4168)
   t93 = (v4401 | v4374)
   t94 = concat(0x0, ((v4471 == 1) ? 0x1 : 0x0))
   t95 = (v4477 ^ v4475)
   t96 = (v4479 * v4475)
   t97 = (v4490 >> 0x3c)
   t98 = (v4499 >> 0x20)
   t99 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
  t100 = zext<?>(v4515)
  t101 = (v4508 ^ v4486)
  t102 = (v4536 * v4475)
  t103 = (v4543 ^ v4234)
  t104 = (v4547 - v4168)
  t105 = (v4554 - v4457)
  t106 = (v4632 + v4573)
  t107 = (v4634 * v4523)
  t108 = (v4457 + v4787)
  t109 = (v4802 + v4168)
  t110 = (v4812 - v4804)
  t111 = (v4899 + v4901)
  t112 = zext<?>(v4978)
  t113 = (v5182 - v4168)
  t114 = (v5184 - v4457)
  t115 = (v5192 - v4787)
  t116 = (v5200 - v4835)
  t117 = (v5216 + v5208)
  t118 = (v4804 + v4913)
  t119 = (v5226 + v4835)
  t120 = (v5242 + v5234)
  t121 = (v5296 >> 0x1b)
  t122 = (v5294 - v5298)
  t123 = concat(extract<63:8>(v5298), 0x38)
  t124 = zext<?>(v5370)
  t125 = concat(extract<63:8>(v5371), 0x38)
  t126 = (v5382 - v5018)
  t127 = -(v5412)
  t128 = (v5384 - v5434)
  t129 = (v5450 * v4516)
  t130 = (v5458 - v5412)
  t131 = (v5465 - v5430)
  t132 = (v5473 - v5452)
  t133 = (v5489 + v5481)
  t134 = (v5430 + v5412)
  t135 = (v5442 - v5452)
  t136 = (v5499 + v5452)
  t137 = (v5507 - v5523)
  t138 = (v5515 + v5523)
  t139 = (v5555 * v4965)
  t140 = zext<?>(v5561)
  t141 = zext<?>(v5566)
  t142 = zext<?>(v5574)
  t143 = zext<?>(v5577)
  t144 = zext<?>(v5586)
  t145 = zext<?>(v5593)
  t146 = zext<?>(v5602)
  t147 = zext<?>(v5620)
  t148 = zext<?>(v5628)
  t149 = zext<?>(v5638)
  t150 = zext<?>(v5670)
  t151 = zext<?>(v5673)
  t152 = zext<?>(v5681)
  t153 = zext<?>(v5689)
  t154 = zext<?>(v5697)
  t155 = zext<?>(v5705)
  t156 = (v5668 >> 0x19)
  t157 = zext<?>(v5720)
  t158 = zext<?>(v5723)
  t159 = (v5738 >> 0x19)
  t160 = zext<?>(v5747)
  t161 = zext<?>(v5750)
  t162 = concat(0x0, (((~(v5767) & ~(v5771)) == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, (((~(v5784) & ~(v5788)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v5792)
  t165 = zext<?>(v5803)
  t166 = zext<?>(v5811)
  t167 = zext<?>(v5820)
  t168 = zext<?>(v5831)
  t169 = zext<?>(v5846)
  t170 = concat(0x0, (((~(v5870) & ~(v5874)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v5897)
  t172 = zext<?>(v5900)
  t173 = zext<?>(v5920)
  t174 = zext<?>(v5928)
  t175 = zext<?>(v5942)
  t176 = zext<?>(v5947)
  t177 = zext<?>(v5955)
  t178 = concat(0x0, (((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v5987)
  t180 = zext<?>(v5996)
  t181 = zext<?>(v6005)
  t182 = (v5997 << 0x19)
  t183 = (v5706 | v6013)
  t184 = (v6027 >> 0x32)
  t185 = (v6047 >> 0x32)
  t186 = zext<?>(v6056)
  t187 = zext<?>(v6059)
  t188 = concat(0x0, (((~(v6083) & ~(v6087)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v6091)
  t190 = concat(0x0, ((v6112 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6116)
  t192 = zext<?>(v6124)
  t193 = concat(0x0, (((~(v6141) & ~(v6145)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v6149)
  t195 = zext<?>(v6158)
  t196 = concat(0x0, ((v6179 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v6183)
  t198 = zext<?>(v6191)
  t199 = concat(0x0, (((~(v6208) & ~(v6212)) == 1) ? 0x1 : 0x0))
  t200 = concat(0x0, ((v6228 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6232)
  t202 = zext<?>(v6240)
  t203 = concat(0x0, (((~(v6257) & ~(v6261)) == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, ((v6316 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6320)
  t206 = zext<?>(v6328)
  t207 = zext<?>(v6336)
  t208 = zext<?>(v6345)
  t209 = zext<?>(v6354)
  t210 = zext<?>(v6363)
  t211 = zext<?>(v6372)
  t212 = zext<?>(v6381)
  t213 = (v6390 & v6020)
  t214 = (v6382 << 0x32)
  t215 = (v6392 | v6399)
  t216 = (v6413 * v6415)
  t217 = (v6417 - v6406)
  t218 = (v6421 * v3675)
  t219 = (v6429 + v6406)
  t220 = (v6500 * v6498)
  t221 = (v6506 + v6502)
  t222 = (v6502 - v6518)
  t223 = (v6491 + v6522)
  t224 = -(v6433)
  t225 = (v6415 - v6433)
  t226 = (v6560 - v6556)
  t227 = (v6601 - v6433)
  t228 = (v6608 - v6556)
  t229 = (v6433 + v6556)
  t230 = (v6638 + v6640)
  t231 = (v6568 - v6640)
  t232 = (v6658 - v6433)
  t233 = (v6660 - v6556)
  t234 = (v6676 - v6634)
  t235 = (v6692 * v6694)
  t236 = (v6642 + v6696)
  t237 = (v6684 - v6696)
  t238 = (v6650 - v6696)
  t239 = (v6700 + v6726)
  t240 = (v6716 - v6726)
  t241 = (v6773 * v4965)
  t242 = (v6784 + v6518)
  t243 = (v6780 - v6518)
  t244 = (v6786 + v6818)
  t245 = (v6794 - v6818)
  t246 = (v6836 - v6814)
  t247 = (v6852 * v6694)
  t248 = (v6820 + v6854)
  t249 = (v6844 - v6854)
  t250 = (v6828 - v6854)
  t251 = (v6858 + v6882)
  t252 = (v6874 - v6882)
  t253 = zext<?>(v6927)
  t254 = zext<?>(v6935)
  t255 = (v6987 + v3515)
  t256 = (v7003 - v6936)
  t257 = (v7015 | v7017)
  t258 = (v6995 * v7017)
  t259 = (v7043 * v7017)
  t260 = (v7049 * v7017)
  t261 = (v7017 * v7005)
  t262 = (v6936 + v7055)
  t263 = (v7067 - v7059)
  t264 = (v7055 + v7077)
  t265 = (v7005 - v7081)
  t266 = zext<?>(v7123)
  t267 = (v7124 - v7059)
  t268 = (v7131 - v7077)
  t269 = (v7077 + v7059)
  t270 = (v6967 - v7030)
  t271 = (v7163 + v7155)
  t272 = (v7212 + v7051)
  t273 = (v7051 - v7222)
  t274 = (v7234 + v7226)
  t275 = (v7272 | v7259)
  t276 = (v7259 | v7270)
  t277 = (v7286 * v7293)
  t278 = (v7139 - v7295)
  t279 = (v7293 - v7295)
  t280 = (v7147 + v7295)
  t281 = (v7307 - v7323)
  t282 = (v7315 + v7323)
  t283 = (v7372 - v7370)
  t284 = (v7382 | v7279)
  t285 = (v7389 * v7374)
  t286 = (v7396 + v7370)
  t287 = (v7458 * v7450)
  t288 = (v7465 + v7442)
  t289 = (v7496 + v7488)
  t290 = (v7508 + v7026)
  t291 = (v7532 + v7524)
  t292 = (v7740 + v7732)
  t293 = (v7732 - v7750)
  t294 = (v7762 + v7754)
  t295 = (v7764 * v4516)
  t296 = (v7754 - v7772)
  t297 = (v7784 + v7776)
  t298 = (v7776 - v7794)
  t299 = (v7798 + v7806)
  t300 = (v7045 + v7506)
  t301 = (v7820 + v7222)
  t302 = (v7836 + v7750)
  t303 = (v7844 + v7772)
  t304 = (v7852 + v7794)
  t305 = (v7876 + v7868)
  t306 = (v7878 + v5256)
  t307 = (v8112 * v8110)
  t308 = (v8118 >> 0x20)
  t309 = (v8127 >> 0x3c)
  t310 = (v8120 >> (zext<64>(extract<7:0>(v8129)) & 0x3f))
  t311 = (v8136 ^ v8114)
  t312 = (v8143 * v8110)
  t313 = (v8150 ^ v8102)
  t314 = (v8104 << 0x1b)
  t315 = (v8161 | v7948)
  t316 = (v8179 * v8154)
  t317 = (v8185 ^ v8181)
  t318 = (v8106 * v8154)
  t319 = (v8207 ^ v8108)
  t320 = (v8218 * v8154)
  t321 = (v8224 ^ v8205)
  t322 = (v8226 + v8187)
  t323 = (v8247 * v8154)
  t324 = (v8253 ^ v8102)
  t325 = (v8266 ^ v8249)
  t326 = (v8280 * v8154)
  t327 = (v8286 - v8282)
  t328 = extract<63:56>(v2059)
  t329 = extract<55:48>(v2059)
  t330 = extract<47:40>(v2059)
  t331 = extract<39:32>(v2059)
  t332 = extract<31:24>(v2059)
  t333 = extract<23:16>(v2059)
  t334 = extract<15:8>(v2059)
  t335 = extract<63:56>(v2050)
  t336 = extract<55:48>(v2050)
  t337 = extract<47:40>(v2050)
  t338 = extract<39:32>(v2050)
  t339 = extract<31:24>(v2050)
  t340 = extract<23:16>(v2050)
  t341 = extract<15:8>(v2050)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2048)
  t350 = extract<55:48>(v2048)
  t351 = extract<47:40>(v2048)
  t352 = extract<39:32>(v2048)
  t353 = extract<31:24>(v2048)
  t354 = extract<23:16>(v2048)
  t355 = extract<15:8>(v2048)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2054)
  t371 = extract<55:48>(v2054)
  t372 = extract<47:40>(v2054)
  t373 = extract<39:32>(v2054)
  t374 = extract<31:24>(v2054)
  t375 = extract<23:16>(v2054)
  t376 = extract<15:8>(v2054)
  t377 = extract<63:56>(v2051)
  t378 = extract<55:48>(v2051)
  t379 = extract<47:40>(v2051)
  t380 = extract<39:32>(v2051)
  t381 = extract<31:24>(v2051)
  t382 = extract<23:16>(v2051)
  t383 = extract<15:8>(v2051)
  t384 = extract<63:56>(v2247)
  t385 = extract<55:48>(v2247)
  t386 = extract<47:40>(v2247)
  t387 = extract<39:32>(v2247)
  t388 = extract<31:24>(v2247)
  t389 = extract<23:16>(v2247)
  t390 = extract<15:8>(v2247)
  t391 = extract<63:56>(v2058)
  t392 = extract<55:48>(v2058)
  t393 = extract<47:40>(v2058)
  t394 = extract<39:32>(v2058)
  t395 = extract<31:24>(v2058)
  t396 = extract<23:16>(v2058)
  t397 = extract<15:8>(v2058)
  t398 = extract<63:56>(v2053)
  t399 = extract<55:48>(v2053)
  t400 = extract<47:40>(v2053)
  t401 = extract<39:32>(v2053)
  t402 = extract<31:24>(v2053)
  t403 = extract<23:16>(v2053)
  t404 = extract<15:8>(v2053)
  t405 = extract<63:56>(v2057)
  t406 = extract<55:48>(v2057)
  t407 = extract<47:40>(v2057)
  t408 = extract<39:32>(v2057)
  t409 = extract<31:24>(v2057)
  t410 = extract<23:16>(v2057)
  t411 = extract<15:8>(v2057)
  t412 = extract<63:56>(v2792)
  t413 = extract<55:48>(v2792)
  t414 = extract<47:40>(v2792)
  t415 = extract<39:32>(v2792)
  t416 = extract<31:24>(v2792)
  t417 = extract<23:16>(v2792)
  t418 = extract<15:8>(v2792)
  t419 = extract<63:56>(v2881)
  t420 = extract<55:48>(v2881)
  t421 = extract<47:40>(v2881)
  t422 = extract<39:32>(v2881)
  t423 = extract<31:24>(v2881)
  t424 = extract<23:16>(v2881)
  t425 = extract<15:8>(v2881)
  t426 = extract<63:56>(v3095)
  t427 = extract<55:48>(v3095)
  t428 = extract<47:40>(v3095)
  t429 = extract<39:32>(v3095)
  t430 = extract<31:24>(v3095)
  t431 = extract<23:16>(v3095)
  t432 = extract<15:8>(v3095)
  t433 = extract<63:56>(v3515)
  t434 = extract<55:48>(v3515)
  t435 = extract<47:40>(v3515)
  t436 = extract<39:32>(v3515)
  t437 = extract<31:24>(v3515)
  t438 = extract<23:16>(v3515)
  t439 = extract<15:8>(v3515)
  t440 = (v3608 - v3615)
  t441 = (extract<31:0>(v3632) & extract<31:0>(v3557))
  t442 = extract<63:56>(v3675)
  t443 = extract<55:48>(v3675)
  t444 = extract<47:40>(v3675)
  t445 = extract<39:32>(v3675)
  t446 = extract<31:24>(v3674)
  t447 = extract<23:16>(v3674)
  t448 = extract<15:8>(v3674)
  t449 = extract<63:56>(v4130)
  t450 = extract<55:48>(v4130)
  t451 = extract<47:40>(v4130)
  t452 = extract<39:32>(v4130)
  t453 = extract<31:24>(v4130)
  t454 = extract<23:16>(v4130)
  t455 = extract<15:8>(v4130)
  t456 = (extract<31:0>(v4473) & 0x1)
  t457 = extract<63:56>(v4516)
  t458 = extract<55:48>(v4516)
  t459 = extract<47:40>(v4516)
  t460 = extract<39:32>(v4516)
  t461 = extract<31:24>(v4515)
  t462 = extract<23:16>(v4515)
  t463 = extract<15:8>(v4515)
  t464 = extract<63:56>(v4168)
  t465 = extract<55:48>(v4168)
  t466 = extract<47:40>(v4168)
  t467 = extract<39:32>(v4168)
  t468 = extract<31:24>(v4168)
  t469 = extract<23:16>(v4168)
  t470 = extract<15:8>(v4168)
  t471 = extract<63:56>(v4457)
  t472 = extract<55:48>(v4457)
  t473 = extract<47:40>(v4457)
  t474 = extract<39:32>(v4457)
  t475 = extract<31:24>(v4457)
  t476 = extract<23:16>(v4457)
  t477 = extract<15:8>(v4457)
  t478 = extract<63:56>(v4926)
  t479 = extract<55:48>(v4926)
  t480 = extract<47:40>(v4926)
  t481 = extract<39:32>(v4926)
  t482 = extract<31:24>(v4926)
  t483 = extract<23:16>(v4926)
  t484 = extract<15:8>(v4926)
  t485 = extract<63:56>(v4952)
  t486 = extract<55:48>(v4952)
  t487 = extract<47:40>(v4952)
  t488 = extract<39:32>(v4952)
  t489 = extract<31:24>(v4952)
  t490 = extract<23:16>(v4952)
  t491 = extract<15:8>(v4952)
  t492 = extract<63:56>(v4965)
  t493 = extract<55:48>(v4965)
  t494 = extract<47:40>(v4965)
  t495 = extract<39:32>(v4965)
  t496 = extract<31:24>(v4965)
  t497 = extract<23:16>(v4965)
  t498 = extract<15:8>(v4965)
  t499 = extract<31:0>(v2054)
  t500 = extract<63:56>(v4979)
  t501 = extract<55:48>(v4979)
  t502 = extract<47:40>(v4979)
  t503 = extract<39:32>(v4979)
  t504 = extract<63:56>(v4992)
  t505 = extract<55:48>(v4992)
  t506 = extract<47:40>(v4992)
  t507 = extract<39:32>(v4992)
  t508 = extract<31:24>(v4992)
  t509 = extract<23:16>(v4992)
  t510 = extract<15:8>(v4992)
  t511 = extract<63:56>(v5005)
  t512 = extract<55:48>(v5005)
  t513 = extract<47:40>(v5005)
  t514 = extract<39:32>(v5005)
  t515 = extract<31:24>(v5005)
  t516 = extract<23:16>(v5005)
  t517 = extract<15:8>(v5005)
  t518 = extract<63:56>(v5020)
  t519 = extract<55:48>(v5020)
  t520 = extract<47:40>(v5020)
  t521 = extract<39:32>(v5020)
  t522 = extract<31:24>(v5020)
  t523 = extract<23:16>(v5020)
  t524 = extract<15:8>(v5020)
  t525 = extract<63:56>(v5256)
  t526 = extract<55:48>(v5256)
  t527 = extract<47:40>(v5256)
  t528 = extract<39:32>(v5256)
  t529 = extract<31:24>(v5256)
  t530 = extract<23:16>(v5256)
  t531 = extract<15:8>(v5256)
  t532 = extract<63:56>(v5298)
  t533 = extract<55:48>(v5298)
  t534 = extract<47:40>(v5298)
  t535 = extract<39:32>(v5298)
  t536 = extract<31:24>(v5298)
  t537 = extract<23:16>(v5298)
  t538 = extract<15:8>(v5298)
  t539 = extract<31:0>(v5328)
  t540 = extract<31:0>(v5557)
  t541 = (v5561 | extract<31:0>(v5564))
  t542 = extract<31:0>((v5380 + (v5557 * 0x2)))
  t543 = (v5574 - v5566)
  t544 = extract<31:0>((v5557 + v5380))
  t545 = (v5586 - v5566)
  t546 = extract<31:0>((0x1 + v5557))
  t547 = extract<63:56>(v5557)
  t548 = extract<55:48>(v5557)
  t549 = extract<47:40>(v5557)
  t550 = extract<39:32>(v5557)
  t551 = extract<31:24>(v5557)
  t552 = extract<23:16>(v5557)
  t553 = extract<15:8>(v5557)
  t554 = (v5593 & v5602)
  t555 = (v5577 + 0x1)
  t556 = (v5628 - v5620)
  t557 = extract<63:56>(v5647)
  t558 = extract<55:48>(v5647)
  t559 = extract<47:40>(v5647)
  t560 = extract<39:32>(v5647)
  t561 = extract<31:24>(v5647)
  t562 = extract<23:16>(v5647)
  t563 = extract<15:8>(v5647)
  t564 = extract<31:0>(v5668)
  t565 = (v5670 & 0x1ffffff)
  t566 = (v5586 & 0x1ffffff)
  t567 = (v5593 & 0x1ffffff)
  t568 = (v5628 & 0x1ffffff)
  t569 = (v5638 & 0x1ffffff)
  t570 = extract<31:0>(v5713)
  t571 = (v5720 & 0x1ffffff)
  t572 = extract<31:24>(v5723)
  t573 = extract<23:16>(v5723)
  t574 = extract<15:8>(v5723)
  t575 = extract<7:0>(v5723)
  t576 = extract<31:0>((v5740 + v5713))
  t577 = (extract<31:0>(v5713) | extract<31:0>(v5740))
  t578 = (v5673 - v5681)
  t579 = (v5689 - v5681)
  t580 = (v5747 + extract<31:0>(v5773))
  t581 = (v5792 & 0x1ffffff)
  t582 = (v5792 - v5750)
  t583 = (v5811 - extract<31:0>(v5790))
  t584 = (v5820 & 0x1ffffff)
  t585 = extract<31:24>(v5831)
  t586 = extract<23:16>(v5831)
  t587 = extract<15:8>(v5831)
  t588 = extract<7:0>(v5831)
  t589 = (v5602 & 0x1ffffff)
  t590 = extract<31:24>(v5846)
  t591 = extract<23:16>(v5846)
  t592 = extract<15:8>(v5846)
  t593 = extract<7:0>(v5846)
  t594 = (v5846 - v5697)
  t595 = (v5846 - 0x1)
  t596 = extract<31:0>(v5740)
  t597 = (v5897 + zext<?>(v5891))
  t598 = extract<63:56>(v5901)
  t599 = extract<55:48>(v5901)
  t600 = extract<47:40>(v5901)
  t601 = extract<39:32>(v5901)
  t602 = extract<31:24>(v5900)
  t603 = extract<23:16>(v5900)
  t604 = extract<15:8>(v5900)
  t605 = (v5900 & 0x7f)
  t606 = extract<31:0>((v5821 + v5876))
  t607 = extract<63:56>(v5929)
  t608 = extract<55:48>(v5929)
  t609 = extract<47:40>(v5929)
  t610 = extract<39:32>(v5929)
  t611 = extract<31:24>((v5821 + v5876))
  t612 = extract<23:16>((v5821 + v5876))
  t613 = extract<15:8>((v5821 + v5876))
  t614 = extract<31:0>((v5929 + v5921))
  t615 = (v5942 & 0x1ffffff)
  t616 = (v5820 & v5920)
  t617 = (v5705 - v5697)
  t618 = extract<31:0>(v5978)
  t619 = (v5955 + extract<31:0>(v5978))
  t620 = (v5942 - v5987)
  t621 = (0x1ffffff & v5996)
  t622 = extract<63:56>(v6029)
  t623 = extract<55:48>(v6029)
  t624 = extract<47:40>(v6029)
  t625 = extract<39:32>(v6029)
  t626 = extract<31:24>(v6029)
  t627 = extract<23:16>(v6029)
  t628 = extract<15:8>(v6029)
  t629 = extract<31:0>(v6049)
  t630 = (v6056 | extract<31:0>(v6029))
  t631 = extract<31:24>(v6059)
  t632 = extract<23:16>(v6059)
  t633 = extract<15:8>(v6059)
  t634 = extract<7:0>(v6059)
  t635 = (v5723 - v5803)
  t636 = (extract<31:0>(v5740) + extract<31:0>(v5773))
  t637 = (v6091 & 0x1ffffff)
  t638 = (extract<31:0>(v6114) & extract<31:0>(v5773))
  t639 = (v6116 | extract<31:0>(v6089))
  t640 = (v5831 - v5803)
  t641 = (v5750 + extract<31:0>(v5790))
  t642 = -(v6149)
  t643 = (v6158 & 0x1ffffff)
  t644 = (extract<31:0>(v6181) & extract<31:0>(v5790))
  t645 = (v6183 | extract<31:0>(v6147))
  t646 = (v5920 - v5947)
  t647 = (extract<31:0>((v5821 + v5876)) & 0x1ffffff)
  t648 = (extract<31:0>(v6230) & concat(v5883, v5884, v5885, v5886))
  t649 = (v6232 | extract<31:0>(v6214))
  t650 = (v6005 - v5947)
  t651 = extract<63:56>(v6265)
  t652 = extract<55:48>(v6265)
  t653 = extract<47:40>(v6265)
  t654 = extract<39:32>(v6265)
  t655 = extract<31:24>(v6265)
  t656 = extract<23:16>(v6265)
  t657 = extract<15:8>(v6265)
  t658 = extract<63:56>(v6278)
  t659 = extract<55:48>(v6278)
  t660 = extract<47:40>(v6278)
  t661 = extract<39:32>(v6278)
  t662 = extract<31:24>(v6278)
  t663 = extract<23:16>(v6278)
  t664 = extract<15:8>(v6278)
  t665 = extract<63:56>(v5547)
  t666 = extract<55:48>(v5547)
  t667 = extract<47:40>(v5547)
  t668 = extract<39:32>(v5547)
  t669 = extract<31:24>(v5547)
  t670 = extract<23:16>(v5547)
  t671 = extract<15:8>(v5547)
  t672 = (extract<31:0>(v6318) & extract<31:0>(v5978))
  t673 = (v6320 | extract<31:0>(v6302))
  t674 = (v6191 + v6059)
  t675 = (v6336 + v6328)
  t676 = (extract<31:0>(v6049) + extract<31:0>(v6029))
  t677 = (v6354 + v6124)
  t678 = (v6363 + v6240)
  t679 = (v6372 - v6345)
  t680 = extract<63:56>(v6752)
  t681 = extract<55:48>(v6752)
  t682 = extract<47:40>(v6752)
  t683 = extract<39:32>(v6752)
  t684 = extract<31:24>(v6752)
  t685 = extract<23:16>(v6752)
  t686 = extract<15:8>(v6752)
  t687 = extract<63:56>(v6906)
  t688 = extract<55:48>(v6906)
  t689 = extract<47:40>(v6906)
  t690 = extract<39:32>(v6906)
  t691 = extract<31:24>(v6906)
  t692 = extract<23:16>(v6906)
  t693 = extract<15:8>(v6906)
  t694 = (v5900 << 0x19)
  t695 = (v6927 + v5846)
  t696 = extract<63:56>(v7026)
  t697 = extract<55:48>(v7026)
  t698 = extract<47:40>(v7026)
  t699 = extract<39:32>(v7026)
  t700 = extract<31:24>(v7026)
  t701 = extract<23:16>(v7026)
  t702 = extract<15:8>(v7026)
  t703 = extract<63:56>(v7089)
  t704 = extract<55:48>(v7089)
  t705 = extract<47:40>(v7089)
  t706 = extract<39:32>(v7089)
  t707 = extract<31:24>(v7089)
  t708 = extract<23:16>(v7089)
  t709 = extract<15:8>(v7089)
  t710 = (0x7ffffff & extract<31:0>(v4130))
  t711 = extract<63:56>(v7349)
  t712 = extract<55:48>(v7349)
  t713 = extract<47:40>(v7349)
  t714 = extract<39:32>(v7349)
  t715 = extract<31:24>(v7349)
  t716 = extract<23:16>(v7349)
  t717 = extract<15:8>(v7349)
  t718 = extract<63:56>(v7400)
  t719 = extract<55:48>(v7400)
  t720 = extract<47:40>(v7400)
  t721 = extract<39:32>(v7400)
  t722 = extract<31:24>(v7400)
  t723 = extract<23:16>(v7400)
  t724 = extract<15:8>(v7400)
  t725 = extract<63:56>(v7469)
  t726 = extract<55:48>(v7469)
  t727 = extract<47:40>(v7469)
  t728 = extract<39:32>(v7469)
  t729 = extract<31:24>(v7469)
  t730 = extract<23:16>(v7469)
  t731 = extract<15:8>(v7469)
  t732 = extract<63:56>(v7546)
  t733 = extract<55:48>(v7546)
  t734 = extract<47:40>(v7546)
  t735 = extract<39:32>(v7546)
  t736 = extract<31:24>(v7546)
  t737 = extract<23:16>(v7546)
  t738 = extract<15:8>(v7546)
  t739 = extract<63:56>(v7942)
  t740 = extract<55:48>(v7942)
  t741 = extract<47:40>(v7942)
  t742 = extract<39:32>(v7942)
  t743 = extract<31:24>(v7942)
  t744 = extract<23:16>(v7942)
  t745 = extract<15:8>(v7942)
  t746 = extract<63:56>(v7946)
  t747 = extract<55:48>(v7946)
  t748 = extract<47:40>(v7946)
  t749 = extract<39:32>(v7946)
  t750 = extract<31:24>(v7946)
  t751 = extract<23:16>(v7946)
  t752 = extract<15:8>(v7946)
  t753 = extract<63:56>(v7966)
  t754 = extract<55:48>(v7966)
  t755 = extract<47:40>(v7966)
  t756 = extract<39:32>(v7966)
  t757 = extract<31:24>(v7966)
  t758 = extract<23:16>(v7966)
  t759 = extract<15:8>(v7966)
  t760 = extract<63:56>(v7962)
  t761 = extract<55:48>(v7962)
  t762 = extract<47:40>(v7962)
  t763 = extract<39:32>(v7962)
  t764 = extract<31:24>(v7962)
  t765 = extract<23:16>(v7962)
  t766 = extract<15:8>(v7962)
  t767 = extract<63:56>(v7920)
  t768 = extract<55:48>(v7920)
  t769 = extract<47:40>(v7920)
  t770 = extract<39:32>(v7920)
  t771 = extract<31:24>(v7920)
  t772 = extract<23:16>(v7920)
  t773 = extract<15:8>(v7920)
  t774 = extract<63:56>(v7976)
  t775 = extract<55:48>(v7976)
  t776 = extract<47:40>(v7976)
  t777 = extract<39:32>(v7976)
  t778 = extract<31:24>(v7976)
  t779 = extract<23:16>(v7976)
  t780 = extract<15:8>(v7976)
  t781 = extract<63:56>(v7954)
  t782 = extract<55:48>(v7954)
  t783 = extract<47:40>(v7954)
  t784 = extract<39:32>(v7954)
  t785 = extract<31:24>(v7954)
  t786 = extract<23:16>(v7954)
  t787 = extract<15:8>(v7954)
  t788 = extract<7:0>(v7926)
  t789 = extract<63:56>(v8102)
  t790 = extract<55:48>(v8102)
  t791 = extract<47:40>(v8102)
  t792 = extract<39:32>(v8102)
  t793 = extract<31:24>(v8102)
  t794 = extract<23:16>(v8102)
  t795 = extract<15:8>(v8102)
  t796 = extract<7:0>(v8282)
  t797 = (0x2 * extract<7:0>(v8282))
  t798 = (0x3 * extract<7:0>(v8282))
  t799 = (0x4 * extract<7:0>(v8282))
  t800 = (0x5 * extract<7:0>(v8282))
  t801 = (0x6 * extract<7:0>(v8282))
  t802 = (0x7 * extract<7:0>(v8282))
  t803 = (0x8 * extract<7:0>(v8282))
  t804 = (0x9 * extract<7:0>(v8282))
  t805 = (0xa * extract<7:0>(v8282))
  t806 = (0xb * extract<7:0>(v8282))
  t807 = (0xc * extract<7:0>(v8282))
  t808 = (0xd * extract<7:0>(v8282))
  t809 = (0xe * extract<7:0>(v8282))
  t810 = (0xf * extract<7:0>(v8282))
  t811 = (0x10 * extract<7:0>(v8282))
  t812 = (0x11 * extract<7:0>(v8282))
  t813 = (0x12 * extract<7:0>(v8282))
  t814 = (0x13 * extract<7:0>(v8282))
  t815 = (0x14 * extract<7:0>(v8282))
  t816 = (0x15 * extract<7:0>(v8282))
  t817 = (0x16 * extract<7:0>(v8282))
  t818 = (0x17 * extract<7:0>(v8282))
  t819 = (0x18 * extract<7:0>(v8282))
  t820 = (0x19 * extract<7:0>(v8282))
  t821 = (0x1a * extract<7:0>(v8282))
  t822 = (0x1b * extract<7:0>(v8282))
  t823 = (0x1c * extract<7:0>(v8282))
  t824 = (0x1d * extract<7:0>(v8282))
  t825 = (0x1e * extract<7:0>(v8282))
  t826 = (0x1f * extract<7:0>(v8282))
  t827 = (0x20 * extract<7:0>(v8282))
  t828 = (0x21 * extract<7:0>(v8282))
  t829 = (0x22 * extract<7:0>(v8282))
  t830 = (0x23 * extract<7:0>(v8282))
  t831 = (0x24 * extract<7:0>(v8282))
  t832 = (0x25 * extract<7:0>(v8282))
  t833 = (0x26 * extract<7:0>(v8282))
  t834 = (0x27 * extract<7:0>(v8282))
  t835 = (0x28 * extract<7:0>(v8282))
  t836 = (0x29 * extract<7:0>(v8282))
  t837 = (0x2a * extract<7:0>(v8282))
  t838 = (0x2b * extract<7:0>(v8282))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18091fcb9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807da814: mov rbp, rsp
    rbp = v2770;

    // 0x1807da81e: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x1807da826: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1807da82e: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1807da836: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1807da870: mov rcx, rsi
    rcx = v2794;

    // 0x1807da873: sub rcx, r10
    rcx = t1;

    // 0x1807da87d: add rcx, rax
    rcx = t2;

    // 0x1807da88a: add rax, rcx
    rax = t3;

    // 0x1807da88d: imul rax, r9
    rax = v2873;

    // 0x1807da891: mov r8, rax
    r8 = v2881;

    // 0x1807da8aa: mov rdi, rcx
    rdi = v2915;

    // 0x1807da8cb: mov rdx, rsi
    rdx = v2794;

    // 0x1807da8e5: mov rax, r13
    rax = v2796;

    // 0x1807da8ec: add rsi, rax
    rsi = v2955;

    // 0x1807da8ef: mov r11, rsi
    r11 = v2969;

    // 0x1807da8f9: mov rax, rdx
    rax = v2932;

    // 0x1807da91c: imul rsi, r9
    rsi = v3019;

    // 0x1807da920: mov rdx, rbx
    rdx = v2919;

    // 0x1807da943: sub rdx, r10
    rdx = t4;

    // 0x1807da946: sub rdx, r8
    rdx = t5;

    // 0x1807da94d: imul rdx, rdi
    rdx = v3076;

    // 0x1807da96a: imul r11, r9
    r11 = v2977;

    // 0x1807da96e: add r11, rsi
    r11 = v3127;

    // 0x1807da97b: imul rcx, rdi
    rcx = v3150;

    // 0x1807da9cf: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1807da9e1: mov r11, rdx
    r11 = v3260;

    // 0x1807da9e4: xor r11, rax
    r11 = t6;

    // 0x1807da9e7: imul r11, rax
    r11 = t7;

    // 0x1807da9eb: mov rcx, r11
    rcx = v3273;

    // 0x1807da9ee: shr rcx, 0x3c
    rcx = t8;

    // 0x1807da9f2: mov r10, r11
    r10 = v3273;

    // 0x1807da9f5: shr r10, 0x20
    r10 = t9;

    // 0x1807da9f9: shr r10, cl
    r10 = t10;

    // 0x1807daa06: mov rsi, rdx
    rsi = v3260;

    // 0x1807daa09: xor rsi, rbx
    rsi = t11;

    // 0x1807daa0c: imul rsi, rbx
    rsi = t12;

    // 0x1807daa10: mov rcx, rsi
    rcx = v3313;

    // 0x1807daa13: shr rcx, 0x3c
    rcx = t13;

    // 0x1807daa17: mov r14, rsi
    r14 = v3313;

    // 0x1807daa1a: shr r14, 0x20
    r14 = t14;

    // 0x1807daa1e: shr r14, cl
    r14 = t15;

    // 0x1807daa21: xor r10, r11
    r10 = t16;

    // 0x1807daa24: imul r10, rax
    r10 = t17;

    // 0x1807daa28: xor r14, rsi
    r14 = t18;

    // 0x1807daa2b: imul r14, rbx
    r14 = t19;

    // 0x1807daa2f: mov rsi, r14
    rsi = v3360;

    // 0x1807daa3c: mov rbx, rdx
    rbx = v3260;

    // 0x1807daa3f: xor rbx, r11
    rbx = t20;

    // 0x1807daa42: imul rbx, r11
    rbx = t21;

    // 0x1807daa46: mov rcx, rbx
    rcx = v3377;

    // 0x1807daa49: shr rcx, 0x3c
    rcx = t22;

    // 0x1807daa4d: mov rax, rbx
    rax = v3377;

    // 0x1807daa50: shr rax, 0x20
    rax = t23;

    // 0x1807daa54: shr rax, cl
    rax = t24;

    // 0x1807daa57: xor rax, rbx
    rax = t25;

    // 0x1807daa5a: imul rax, r11
    rax = t26;

    // 0x1807daa5e: xor rax, r10
    rax = t27;

    // 0x1807daa6b: mov rbx, rdx
    rbx = v3260;

    // 0x1807daa6e: xor rbx, r11
    rbx = t28;

    // 0x1807daa71: imul rbx, r11
    rbx = t29;

    // 0x1807daa75: mov rcx, rbx
    rcx = v3435;

    // 0x1807daa78: shr rcx, 0x3c
    rcx = t30;

    // 0x1807daa7c: mov r14, rbx
    r14 = v3435;

    // 0x1807daa7f: shr r14, 0x20
    r14 = t31;

    // 0x1807daa83: shr r14, cl
    r14 = t32;

    // 0x1807daa90: xor rcx, rax
    rcx = t33;

    // 0x1807daa93: xor r14, rbx
    r14 = t34;

    // 0x1807daa96: imul r14, r11
    r14 = t35;

    // 0x1807daa9a: xor r14, r10
    r14 = t36;

    // 0x1807daaa7: xor r11, r14
    r11 = t37;

    // 0x1807daaaa: imul rdi, r8
    rdi = v3252;

    // 0x1807daab2: xor rsi, r10
    rsi = t38;

    // 0x1807daac6: add rax, rsi
    rax = t39;

    // 0x1807daacb: or r11, rcx
    r11 = t40;

    // 0x1807daace: sete bl
    rbx = t41;

    // 0x1807daadb: xor rdx, r11
    rdx = t42;

    // 0x1807daade: imul rdx, r11
    rdx = t43;

    // 0x1807daae2: mov rcx, rdx
    rcx = v3568;

    // 0x1807daae5: shr rcx, 0x3c
    rcx = t44;

    // 0x1807daae9: mov r14, rdx
    r14 = v3568;

    // 0x1807daaec: shr r14, 0x20
    r14 = t45;

    // 0x1807daaf0: shr r14, cl
    r14 = t46;

    // 0x1807daaf3: xor r14, rdx
    r14 = t47;

    // 0x1807daaf6: imul r14, r11
    r14 = t48;

    // 0x1807daafa: xor r14, r10
    r14 = t49;

    // 0x1807dab0c: sete dl
    rdx = t50;

    // 0x1807dab19: mov r11, r13
    r11 = v2796;

    // 0x1807dab1c: xor r11, r10
    r11 = v3634;

    // 0x1807dab23: mov rcx, r11
    rcx = v3645;

    // 0x1807dab2a: mov rsi, r11
    rsi = v3645;

    // 0x1807dab34: and edx, ebx
    rdx = t51;

    // 0x1807dab4e: mov rbx, r13
    rbx = v2796;

    // 0x1807dab51: mov r8, r13
    r8 = v2796;

    // 0x1807dab54: xor rbx, r11
    rbx = v3704;

    // 0x1807dab5b: mov rcx, rbx
    rcx = v3717;

    // 0x1807dab62: mov r10, rbx
    r10 = v3717;

    // 0x1807dab80: mov rbx, r13
    rbx = v2796;

    // 0x1807dab83: xor rbx, r11
    rbx = v3764;

    // 0x1807dab8a: mov rcx, rbx
    rcx = v3775;

    // 0x1807dab91: mov r14, rbx
    r14 = v3775;

    // 0x1807dabbf: imul rax, rdx
    rax = t52;

    // 0x1807dabcf: mov r13, r15
    r13 = v2798;

    // 0x1807dabe6: sub r10, rax
    r10 = t53;

    // 0x1807dabe9: imul r10, rdx
    r10 = v3881;

    // 0x1807dabfe: mov r15, r8
    r15 = v3708;

    // 0x1807dac01: xor r15, r14
    r15 = v3902;

    // 0x1807dac08: mov rcx, r15
    rcx = v3913;

    // 0x1807dac0f: mov rdi, r12
    rdi = v2673;

    // 0x1807dac16: mov r12, r15
    r12 = v3913;

    // 0x1807dac3f: mov rbx, rdx
    rbx = v3997;

    // 0x1807dac4c: mov r14, r8
    r14 = v3708;

    // 0x1807dac4f: xor r14, r11
    r14 = v4001;

    // 0x1807dac56: mov rcx, r14
    rcx = v4012;

    // 0x1807dac5d: mov rdx, r14
    rdx = v4012;

    // 0x1807dac85: add r10, rax
    r10 = t54;

    // 0x1807dac88: mov rax, rdx
    rax = v4072;

    // 0x1807dac8b: sub rax, r10
    rax = t55;

    // 0x1807dac98: add rcx, rax
    rcx = t56;

    // 0x1807dac9f: mov r9, rcx
    r9 = v4118;

    // 0x1807daca2: mov rcx, qword ptr [rdi + 8]
    rcx = v2059;

    // 0x1807dacb0: mov rdi, rcx
    rdi = v4124;

    // 0x1807dacb3: mov rdx, rcx
    rdx = v4124;

    // 0x1807dacb6: xor rdi, rax
    rdi = t57;

    // 0x1807dacb9: imul rdi, rax
    rdi = t58;

    // 0x1807dacbd: mov rcx, rdi
    rcx = v4139;

    // 0x1807dacc0: shr rcx, 0x3c
    rcx = t59;

    // 0x1807dacc4: mov r11, rdi
    r11 = v4139;

    // 0x1807dacc7: shr r11, 0x20
    r11 = t60;

    // 0x1807daccb: shr r11, cl
    r11 = t61;

    // 0x1807dacce: add r9, r10
    r9 = v4090;

    // 0x1807dacd1: xor r11, rdi
    r11 = t62;

    // 0x1807dacd4: imul r11, rax
    r11 = t63;

    // 0x1807dace2: mov r10, rdx
    r10 = v4130;

    // 0x1807dace5: xor r10, rdi
    r10 = t64;

    // 0x1807dace8: imul r10, rdi
    r10 = t65;

    // 0x1807dacec: mov rcx, r10
    rcx = v4198;

    // 0x1807dacef: shr rcx, 0x3c
    rcx = t66;

    // 0x1807dacf3: mov rax, r10
    rax = v4198;

    // 0x1807dacf6: shr rax, 0x20
    rax = t67;

    // 0x1807dacfa: shr rax, cl
    rax = t68;

    // 0x1807dacfd: xor rax, r10
    rax = t69;

    // 0x1807dad00: imul rax, rdi
    rax = t70;

    // 0x1807dad04: xor r11, rax
    r11 = t71;

    // 0x1807dad11: xor rdi, r11
    rdi = t72;

    // 0x1807dad1e: mov r14, rdx
    r14 = v4130;

    // 0x1807dad21: xor r14, r11
    r14 = t73;

    // 0x1807dad24: imul r14, r11
    r14 = t74;

    // 0x1807dad28: mov rcx, r14
    rcx = v4265;

    // 0x1807dad2b: shr rcx, 0x3c
    rcx = t75;

    // 0x1807dad2f: mov r10, r14
    r10 = v4265;

    // 0x1807dad32: shr r10, 0x20
    r10 = t76;

    // 0x1807dad36: shr r10, cl
    r10 = t77;

    // 0x1807dad39: xor r10, r14
    r10 = t78;

    // 0x1807dad3c: imul r10, r11
    r10 = t79;

    // 0x1807dad40: xor r10, rax
    r10 = t80;

    // 0x1807dad4d: mov r14, rdx
    r14 = v4130;

    // 0x1807dad50: mov rbx, rdx
    rbx = v4130;

    // 0x1807dad5a: xor r14, r11
    r14 = t81;

    // 0x1807dad5d: imul r14, r11
    r14 = t82;

    // 0x1807dad61: mov rcx, r14
    rcx = v4336;

    // 0x1807dad64: shr rcx, 0x3c
    rcx = t83;

    // 0x1807dad68: mov r15, r14
    r15 = v4336;

    // 0x1807dad6b: shr r15, 0x20
    r15 = t84;

    // 0x1807dad6f: shr r15, cl
    r15 = t85;

    // 0x1807dad7c: xor rcx, r10
    rcx = t86;

    // 0x1807dad7f: or rcx, rdi
    rcx = t87;

    // 0x1807dad82: xor r15, r14
    r15 = t88;

    // 0x1807dad85: imul r15, r11
    r15 = t89;

    // 0x1807dad89: xor r15, rax
    r15 = t90;

    // 0x1807dad96: xor rdi, r15
    rdi = t91;

    // 0x1807dad99: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2917;

    // 0x1807dadb4: sub r11, r9
    r11 = t92;

    // 0x1807dadbf: imul r11, rdx
    r11 = v4432;

    // 0x1807dadc3: mov r14, r11
    r14 = v4453;

    // 0x1807dadc8: or rdi, rcx
    rdi = t93;

    // 0x1807dadcb: sete dl
    rdx = t94;

    // 0x1807dadd8: mov r11, rbx
    r11 = v4316;

    // 0x1807daddb: xor r11, r10
    r11 = t95;

    // 0x1807dadde: imul r11, r10
    r11 = t96;

    // 0x1807dade2: mov rcx, r11
    rcx = v4486;

    // 0x1807dade5: shr rcx, 0x3c
    rcx = t97;

    // 0x1807dade9: mov rdi, r11
    rdi = v4486;

    // 0x1807dadec: shr rdi, 0x20
    rdi = t98;

    // 0x1807dadf0: shr rdi, cl
    rdi = t99;

    // 0x1807dadf3: and edx, esi
    rdx = t100;

    // 0x1807dadf5: mov rsi, rdx
    rsi = v4516;

    // 0x1807dadfc: xor rdi, r11
    rdi = t101;

    // 0x1807dadff: imul rdi, r10
    rdi = t102;

    // 0x1807dae03: xor rdi, rax
    rdi = t103;

    // 0x1807dae06: sub rdi, r9
    rdi = t104;

    // 0x1807dae0d: sub rdi, r14
    rdi = t105;

    // 0x1807dae1e: mov r11, r8
    r11 = v3708;

    // 0x1807dae21: xor r11, rdx
    r11 = v4592;

    // 0x1807dae28: mov rcx, r11
    rcx = v4603;

    // 0x1807dae2f: mov r10, r11
    r10 = v4603;

    // 0x1807dae43: add rbx, rdi
    rbx = t106;

    // 0x1807dae57: mov r11, r8
    r11 = v3708;

    // 0x1807dae5a: xor r11, rdi
    r11 = v4653;

    // 0x1807dae61: mov rcx, r11
    rcx = v4664;

    // 0x1807dae68: mov rdx, r11
    rdx = v4664;

    // 0x1807dae93: mov r10, r8
    r10 = v3708;

    // 0x1807dae96: xor r10, rdi
    r10 = v4720;

    // 0x1807dae9d: mov rcx, r10
    rcx = v4731;

    // 0x1807daea4: mov r15, r10
    r15 = v4731;

    // 0x1807daec5: imul rbx, rsi
    rbx = t107;

    // 0x1807daecc: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3212;

    // 0x1807daed3: lea rdi, [r14 + rbx]
    rdi = t108;

    // 0x1807daed7: add rdi, r9
    rdi = t109;

    // 0x1807daee4: sub r10, rdi
    r10 = t110;

    // 0x1807daeef: imul r10, rax
    r10 = v4814;

    // 0x1807daf04: mov r14, r8
    r14 = v3708;

    // 0x1807daf0e: xor r8, r15
    r8 = v4848;

    // 0x1807daf15: mov rcx, r8
    rcx = v4870;

    // 0x1807daf1c: mov r12, r8
    r12 = v4870;

    // 0x1807daf26: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2792;

    // 0x1807daf2d: mov rax, qword ptr [rbp - 0x28]
    rax = v2881;

    // 0x1807daf31: add rcx, rax
    rcx = t111;

    // 0x1807daf34: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x1807daf38: mov r9, qword ptr [rax]
    r9 = v2710;

    // 0x1807daf3f: mov r9, qword ptr [rax + 0x38]
    r9 = v2050;

    // 0x1807daf47: mov r9, qword ptr [rax + 0x50]
    r9 = v2234;

    // 0x1807daf52: mov r9, qword ptr [rax + 0x78]
    r9 = v2048;

    // 0x1807daf5d: mov r9, qword ptr [rax + 0x80]
    r9 = v2049;

    // 0x1807daf68: mov r9d, dword ptr [rax + 0xb8]
    r9 = t112;

    // 0x1807daf76: mov r9, qword ptr [rax + 0xc8]
    r9 = v2051;

    // 0x1807daf84: mov r9, qword ptr [rax + 0xf0]
    r9 = v2247;

    // 0x1807daf92: mov r13, qword ptr [rax + 0x120]
    r13 = v2058;

    // 0x1807daf99: mov r9, qword ptr [rax + 0x178]
    r9 = v2057;

    // 0x1807dafa7: mov rax, qword ptr [rbp - 0x38]
    rax = v3095;

    // 0x1807dafab: mov r9, qword ptr [rbp - 0x88]
    r9 = v3131;

    // 0x1807dafd0: mov rax, qword ptr [rbp - 0x40]
    rax = v3162;

    // 0x1807dafd4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3500;

    // 0x1807dafee: mov r11, rax
    r11 = v5106;

    // 0x1807daffb: xor r14, r8
    r14 = v5115;

    // 0x1807db002: mov rcx, r14
    rcx = v5124;

    // 0x1807db009: mov rax, r14
    rax = v5124;

    // 0x1807db024: mov rcx, rax
    rcx = v5164;

    // 0x1807db027: sub rcx, qword ptr [rbp - 0x60]
    rcx = t113;

    // 0x1807db02b: sub rcx, qword ptr [rbp - 0x68]
    rcx = t114;

    // 0x1807db02f: sub rcx, rbx
    rcx = t115;

    // 0x1807db032: sub rcx, r10
    rcx = t116;

    // 0x1807db03f: add rax, rcx
    rax = t117;

    // 0x1807db042: add rdi, qword ptr [rbp - 0x28]
    rdi = t118;

    // 0x1807db046: add rdi, r10
    rdi = t119;

    // 0x1807db053: add rcx, rdi
    rcx = t120;

    // 0x1807db05a: add rcx, rax
    rcx = v5244;

    // 0x1807db061: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3859;

    // 0x1807db070: mov rax, qword ptr [rbp - 0xc0]
    rax = v4130;

    // 0x1807db077: mov rdx, rax
    rdx = v5294;

    // 0x1807db07a: shr rdx, cl
    rdx = t121;

    // 0x1807db07d: sub rax, rdx
    rax = t122;

    // 0x1807db080: mov r9, rdx
    r9 = v5298;

    // 0x1807db08a: mov dl, byte ptr [rbp - 0x70]
    rdx = t123;

    // 0x1807db095: or rcx, r11
    rcx = v5113;

    // 0x1807db0a0: mov r10, rcx
    r10 = v5364;

    // 0x1807db0a3: mov ecx, edx
    rcx = t124;

    // 0x1807db0a5: or cl, byte ptr [rbp - 0x10]
    rcx = t125;

    // 0x1807db0a8: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4926;

    // 0x1807db0ac: mov rax, rbx
    rax = v5380;

    // 0x1807db0af: sub rax, r13
    rax = t126;

    // 0x1807db0b8: or rcx, qword ptr [rbp - 0xa0]
    rcx = v4043;

    // 0x1807db0c3: add r13, rcx
    r13 = v5018;

    // 0x1807db0c6: mov r8, r15
    r8 = v5087;

    // 0x1807db0c9: sub r8, r13
    r8 = t127;

    // 0x1807db0cc: imul r8, qword ptr [rbp - 0x58]
    r8 = v5422;

    // 0x1807db0d1: add rcx, r8
    rcx = v5430;

    // 0x1807db0d4: sub rax, rcx
    rax = t128;

    // 0x1807db0d7: mov rcx, rax
    rcx = v5442;

    // 0x1807db0da: imul rcx, qword ptr [rbp - 0x20]
    rcx = t129;

    // 0x1807db0ec: sub rdx, r13
    rdx = t130;

    // 0x1807db0ef: sub rdx, r8
    rdx = t131;

    // 0x1807db0f2: sub rdx, rcx
    rdx = t132;

    // 0x1807db0ff: add rdi, rdx
    rdi = t133;

    // 0x1807db102: add r8, r13
    r8 = t134;

    // 0x1807db105: sub rax, rcx
    rax = t135;

    // 0x1807db108: add r8, rcx
    r8 = t136;

    // 0x1807db10b: imul rdi, qword ptr [rbp - 0x50]
    rdi = v5491;

    // 0x1807db110: sub rax, rdi
    rax = t137;

    // 0x1807db113: add r8, rdi
    r8 = t138;

    // 0x1807db11a: add r8, rax
    r8 = v5535;

    // 0x1807db127: imul rsi, qword ptr [rbp - 0x30]
    rsi = t139;

    // 0x1807db12c: mov eax, esi
    rax = t140;

    // 0x1807db12e: mov rcx, rbx
    rcx = v5380;

    // 0x1807db131: or eax, ecx
    rax = t141;

    // 0x1807db133: lea r15d, [rbx + rsi*2]
    r15 = t142;

    // 0x1807db137: sub r15d, eax
    r15 = t143;

    // 0x1807db13a: lea edx, [rsi + rbx]
    rdx = t144;

    // 0x1807db13d: mov r11, rbx
    r11 = v5380;

    // 0x1807db140: mov ecx, edx
    rcx = t144;

    // 0x1807db142: sub edx, eax
    rdx = t145;

    // 0x1807db144: lea r13d, [rsi + 1]
    r13 = t146;

    // 0x1807db148: mov rax, rsi
    rax = v5557;

    // 0x1807db14f: mov edi, edx
    rdi = t145;

    // 0x1807db151: and edx, r13d
    rdx = t147;

    // 0x1807db154: inc r15d
    r15 = t148;

    // 0x1807db157: mov ebx, r15d
    rbx = t148;

    // 0x1807db15a: sub r15d, edx
    r15 = t149;

    // 0x1807db15d: add r10, r9
    r10 = v5313;

    // 0x1807db169: mov r9, r11
    r9 = v5589;

    // 0x1807db16c: mov r14d, r9d
    r14 = t150;

    // 0x1807db16f: and r14d, esi
    r14 = t151;

    // 0x1807db172: and ecx, esi
    rcx = t152;

    // 0x1807db174: and edi, esi
    rdi = t153;

    // 0x1807db176: and ebx, esi
    rbx = t154;

    // 0x1807db178: and r15d, esi
    r15 = t155;

    // 0x1807db17b: shr r9, 0x19
    r9 = t156;

    // 0x1807db17f: mov edx, r9d
    rdx = t157;

    // 0x1807db182: and edx, esi
    rdx = t158;

    // 0x1807db18a: mov r11, rax
    r11 = v5605;

    // 0x1807db18d: shr r11, 0x19
    r11 = t159;

    // 0x1807db191: lea edx, [r11 + r9]
    rdx = t160;

    // 0x1807db195: or r9d, r11d
    r9 = t161;

    // 0x1807db19e: seta r10b
    r10 = t162;

    // 0x1807db1a7: seta r12b
    r12 = t163;

    // 0x1807db1ab: add edx, r10d
    rdx = t164;

    // 0x1807db1ae: mov r14d, edx
    r14 = t164;

    // 0x1807db1b1: and r14d, esi
    r14 = t165;

    // 0x1807db1b4: sub edx, r9d
    rdx = t166;

    // 0x1807db1b7: sub edx, r12d
    rdx = t167;

    // 0x1807db1ba: mov eax, edx
    rax = t167;

    // 0x1807db1bc: and eax, esi
    rax = t168;

    // 0x1807db1c4: and r13d, esi
    r13 = t169;

    // 0x1807db1d0: seta cl
    rcx = t170;

    // 0x1807db1de: mov edi, r11d
    rdi = t171;

    // 0x1807db1e1: adc edi, 0
    rdi = t172;

    // 0x1807db1e8: and edi, 0x7f
    rdi = t173;

    // 0x1807db1eb: lea eax, [rdx + rcx]
    rax = t174;

    // 0x1807db1f5: lea ecx, [rax + rdi]
    rcx = t175;

    // 0x1807db1f8: mov r13d, ecx
    r13 = t175;

    // 0x1807db1fb: and r13d, esi
    r13 = t176;

    // 0x1807db1fe: and edx, edi
    rdx = t177;

    // 0x1807db205: seta al
    rax = t178;

    // 0x1807db20b: add edx, eax
    rdx = t179;

    // 0x1807db20d: sub ecx, edx
    rcx = t180;

    // 0x1807db20f: and esi, ecx
    rsi = t181;

    // 0x1807db211: shl rcx, 0x19
    rcx = t182;

    // 0x1807db215: or r15, rcx
    r15 = t183;

    // 0x1807db218: mov rax, qword ptr [rbp - 0x18]
    rax = v4926;

    // 0x1807db21c: shr rax, 0x32
    rax = t184;

    // 0x1807db224: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5557;

    // 0x1807db228: shr rbx, 0x32
    rbx = t185;

    // 0x1807db22c: mov ecx, ebx
    rcx = t186;

    // 0x1807db22e: or ecx, eax
    rcx = t187;

    // 0x1807db23f: seta cl
    rcx = t188;

    // 0x1807db242: add r11d, r10d
    r11 = t189;

    // 0x1807db24e: sete al
    rax = t190;

    // 0x1807db251: and eax, r10d
    rax = t191;

    // 0x1807db254: or eax, ecx
    rax = t192;

    // 0x1807db25f: seta cl
    rcx = t193;

    // 0x1807db262: add r9d, r12d
    r9 = t194;

    // 0x1807db265: neg r9d
    r9 = t195;

    // 0x1807db272: sete r10b
    r10 = t196;

    // 0x1807db276: and r10d, r12d
    r10 = t197;

    // 0x1807db279: or r10d, ecx
    r10 = t198;

    // 0x1807db281: seta cl
    rcx = t199;

    // 0x1807db290: sete dil
    rdi = t200;

    // 0x1807db294: and edi, dword ptr [rbp - 0xe8]
    rdi = t201;

    // 0x1807db29a: or edi, ecx
    rdi = t202;

    // 0x1807db2a1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2673;

    // 0x1807db2a5: mov r9, qword ptr [rbp - 0x40]
    r9 = v5256;

    // 0x1807db2ac: mov r9, qword ptr [rbp - 0x68]
    r9 = v5647;

    // 0x1807db2b8: seta cl
    rcx = t203;

    // 0x1807db2bf: sete sil
    rsi = t204;

    // 0x1807db2c3: and esi, dword ptr [rbp - 0x60]
    rsi = t205;

    // 0x1807db2c6: or esi, ecx
    rsi = t206;

    // 0x1807db2c8: add r10d, dword ptr [rbp - 0xb0]
    r10 = t207;

    // 0x1807db2cf: add r10d, esi
    r10 = t208;

    // 0x1807db2d2: add ebx, dword ptr [rbp - 0x18]
    rbx = t209;

    // 0x1807db2d5: add ebx, eax
    rbx = t210;

    // 0x1807db2d7: add ebx, edi
    rbx = t211;

    // 0x1807db2d9: sub ebx, r10d
    rbx = t212;

    // 0x1807db2e6: and rax, r15
    rax = t213;

    // 0x1807db2e9: shl rbx, 0x32
    rbx = t214;

    // 0x1807db2ed: or rax, rbx
    rax = t215;

    // 0x1807db2fa: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4952;

    // 0x1807db301: imul rsi, r10
    rsi = t216;

    // 0x1807db305: sub rsi, rax
    rsi = t217;

    // 0x1807db308: imul rsi, qword ptr [rbp - 0xc8]
    rsi = t218;

    // 0x1807db310: add rsi, rax
    rsi = t219;

    // 0x1807db32e: mov r12, qword ptr [rbp - 0x90]
    r12 = v3859;

    // 0x1807db33e: mov r11, r12
    r11 = v6453;

    // 0x1807db34d: mov r8, rbx
    r8 = v6462;

    // 0x1807db35c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4965;

    // 0x1807db360: imul rdi, rdx
    rdi = t220;

    // 0x1807db364: mov r12, qword ptr [rbp - 0xf8]
    r12 = v4979;

    // 0x1807db36b: add r12, rdi
    r12 = t221;

    // 0x1807db36e: mov rax, qword ptr [rbp - 0xa8]
    rax = v3861;

    // 0x1807db375: imul r12, rax
    r12 = v6508;

    // 0x1807db379: sub rdi, r12
    rdi = t222;

    // 0x1807db37c: add rbx, rdi
    rbx = t223;

    // 0x1807db37f: mov r9, qword ptr [rbp - 0x80]
    r9 = v5087;

    // 0x1807db383: add rdi, r9
    rdi = v6522;

    // 0x1807db386: sub r9, rsi
    r9 = t224;

    // 0x1807db389: imul r9, rax
    r9 = v6548;

    // 0x1807db38d: sub r10, rsi
    r10 = t225;

    // 0x1807db390: sub r10, r9
    r10 = t226;

    // 0x1807db393: mov rax, r10
    rax = v6568;

    // 0x1807db396: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4043;

    // 0x1807db3ad: sub r8, rsi
    r8 = t227;

    // 0x1807db3b0: sub r8, r9
    r8 = t228;

    // 0x1807db3b3: sub r8, rax
    r8 = v6616;

    // 0x1807db3b6: mov r14, qword ptr [rbp - 0x58]
    r14 = v4440;

    // 0x1807db3ba: imul r8, r14
    r8 = v6624;

    // 0x1807db3be: lea rcx, [rsi + r9]
    rcx = t229;

    // 0x1807db3c2: lea r11, [rax + r8]
    r11 = v6634;

    // 0x1807db3c6: add rcx, r11
    rcx = t230;

    // 0x1807db3c9: sub r10, r11
    r10 = t231;

    // 0x1807db3cc: mov r11, qword ptr [rbp - 0x78]
    r11 = v5298;

    // 0x1807db3d0: sub r11, rsi
    r11 = t232;

    // 0x1807db3d3: sub r11, r9
    r11 = t233;

    // 0x1807db3d6: sub r11, rax
    r11 = v6668;

    // 0x1807db3d9: sub r11, r8
    r11 = t234;

    // 0x1807db3dc: mov rsi, r10
    rsi = v6650;

    // 0x1807db3df: mov r8, qword ptr [rbp - 0x20]
    r8 = v4516;

    // 0x1807db3e3: imul rsi, r8
    rsi = t235;

    // 0x1807db3e7: add rcx, rsi
    rcx = t236;

    // 0x1807db3ea: sub r11, rsi
    r11 = t237;

    // 0x1807db3ed: sub r10, rsi
    r10 = t238;

    // 0x1807db3f0: mov r9, qword ptr [rbp - 0x50]
    r9 = v4822;

    // 0x1807db3f4: imul r11, r9
    r11 = v6708;

    // 0x1807db3f8: add rcx, r11
    rcx = t239;

    // 0x1807db3fb: sub r10, r11
    r10 = t240;

    // 0x1807db3fe: mov r11, qword ptr [rbp - 0x38]
    r11 = v5113;

    // 0x1807db406: add r10, rcx
    r10 = v6730;

    // 0x1807db409: mov r15, qword ptr [rbp - 0x48]
    r15 = v2673;

    // 0x1807db414: imul rdx, qword ptr [rbp - 0x30]
    rdx = t241;

    // 0x1807db419: mov r10, qword ptr [rbp - 0x10]
    r10 = v5557;

    // 0x1807db41d: add r10, r12
    r10 = t242;

    // 0x1807db420: sub rdx, r12
    rdx = t243;

    // 0x1807db427: sub rbx, r13
    rbx = v6530;

    // 0x1807db42a: imul rbx, r14
    rbx = v6806;

    // 0x1807db42e: lea rsi, [rbx + r13]
    rsi = v6814;

    // 0x1807db432: add r10, rsi
    r10 = t244;

    // 0x1807db435: sub rdx, rsi
    rdx = t245;

    // 0x1807db438: sub rdi, r13
    rdi = v6540;

    // 0x1807db43b: sub rdi, rbx
    rdi = t246;

    // 0x1807db43e: mov rax, rdx
    rax = v6828;

    // 0x1807db441: imul rax, r8
    rax = t247;

    // 0x1807db445: add r10, rax
    r10 = t248;

    // 0x1807db448: sub rdi, rax
    rdi = t249;

    // 0x1807db44b: sub rdx, rax
    rdx = t250;

    // 0x1807db44e: imul rdi, r9
    rdi = v6866;

    // 0x1807db452: add r10, rdi
    r10 = t251;

    // 0x1807db455: sub rdx, rdi
    rdx = t252;

    // 0x1807db45c: add rdx, r10
    rdx = v6886;

    // 0x1807db466: mov rax, qword ptr [rbp - 0x70]
    rax = v5901;

    // 0x1807db46a: shl eax, 0x19
    rax = t253;

    // 0x1807db46d: add eax, dword ptr [rbp - 4]
    rax = t254;

    // 0x1807db47a: mov r12, qword ptr [rbp - 0x90]
    r12 = v3859;

    // 0x1807db484: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4939;

    // 0x1807db48e: mov r14, r13
    r14 = v6957;

    // 0x1807db494: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4913;

    // 0x1807db4a8: add rdx, qword ptr [rbp - 0x128]
    rdx = t255;

    // 0x1807db4af: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4992;

    // 0x1807db4b6: sub rsi, rax
    rsi = t256;

    // 0x1807db4b9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3861;

    // 0x1807db4c0: mov rbx, rcx
    rbx = v7013;

    // 0x1807db4c3: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3675;

    // 0x1807db4ca: or rbx, r9
    rbx = t257;

    // 0x1807db4cd: imul rdx, r9
    rdx = t258;

    // 0x1807db4d1: mov r15, rdx
    r15 = v7026;

    // 0x1807db4e2: imul rdi, r9
    rdi = t259;

    // 0x1807db4f0: imul r8, r9
    r8 = t260;

    // 0x1807db4f4: imul r9, rsi
    r9 = t261;

    // 0x1807db4f8: add rax, r9
    rax = t262;

    // 0x1807db4fb: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5020;

    // 0x1807db502: sub rdx, rax
    rdx = t263;

    // 0x1807db505: imul rdx, rcx
    rdx = v7069;

    // 0x1807db509: add r9, rdx
    r9 = t264;

    // 0x1807db50c: sub rsi, r9
    rsi = t265;

    // 0x1807db524: and r12d, dword ptr [rbp - 0xc0]
    r12 = t266;

    // 0x1807db52b: sub r12, rax
    r12 = t267;

    // 0x1807db52e: sub r12, rdx
    r12 = t268;

    // 0x1807db531: add rdx, rax
    rdx = t269;

    // 0x1807db534: sub r14, r15
    r14 = t270;

    // 0x1807db541: add r15, r14
    r15 = t271;

    // 0x1807db544: mov rax, qword ptr [rbp - 0xa0]
    rax = v4043;

    // 0x1807db572: add r9, r8
    r9 = t272;

    // 0x1807db575: imul r9, rcx
    r9 = v7214;

    // 0x1807db579: sub r8, r9
    r8 = t273;

    // 0x1807db586: add rcx, r8
    rcx = t274;

    // 0x1807db591: or rax, qword ptr [rbp - 0x20]
    rax = v4516;

    // 0x1807db595: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4822;

    // 0x1807db599: mov r13, rsi
    r13 = v7266;

    // 0x1807db59c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4440;

    // 0x1807db5a3: or r13, rax
    r13 = t275;

    // 0x1807db5a6: or rax, rcx
    rax = t276;

    // 0x1807db5a9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7089;

    // 0x1807db5b0: imul rax, rcx
    rax = t277;

    // 0x1807db5b4: sub r12, rax
    r12 = t278;

    // 0x1807db5b7: sub rcx, rax
    rcx = t279;

    // 0x1807db5ba: add rdx, rax
    rdx = t280;

    // 0x1807db5bd: imul r12, rsi
    r12 = v7299;

    // 0x1807db5c1: sub rcx, r12
    rcx = t281;

    // 0x1807db5c4: add rdx, r12
    rdx = t282;

    // 0x1807db5c7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5113;

    // 0x1807db5cf: add rdx, rcx
    rdx = v7335;

    // 0x1807db5d2: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x1807db5de: mov rax, qword ptr [rbp - 0xd8]
    rax = v2792;

    // 0x1807db5e5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5005;

    // 0x1807db5ec: sub rcx, rax
    rcx = t283;

    // 0x1807db5ef: or rbx, rsi
    rbx = v7019;

    // 0x1807db5f2: or rbx, r13
    rbx = t284;

    // 0x1807db5f5: imul rbx, rcx
    rbx = t285;

    // 0x1807db5f9: add rbx, rax
    rbx = t286;

    // 0x1807db604: mov rcx, r12
    rcx = v7357;

    // 0x1807db607: mov rbx, qword ptr [rbp - 0x130]
    rbx = v2969;

    // 0x1807db60e: imul rbx, qword ptr [rbp - 0xa8]
    rbx = v7421;

    // 0x1807db62b: mov r12, qword ptr [rbp - 0x138]
    r12 = v3112;

    // 0x1807db632: add r12, rbx
    r12 = v7423;

    // 0x1807db638: or r13, rsi
    r13 = v7279;

    // 0x1807db63b: imul r13, rax
    r13 = t287;

    // 0x1807db63f: add r13, r12
    r13 = t288;

    // 0x1807db649: sub r14, r15
    r14 = v7155;

    // 0x1807db656: add rax, r14
    rax = t289;

    // 0x1807db659: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4939;

    // 0x1807db663: add r10, qword ptr [rbp - 0x10]
    r10 = t290;

    // 0x1807db667: add r10, r15
    r10 = v7516;

    // 0x1807db674: add rdx, r10
    rdx = t291;

    // 0x1807db67b: add rdx, rax
    rdx = v7534;

    // 0x1807db67e: mov r12, rcx
    r12 = v7419;

    // 0x1807db688: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7179;

    // 0x1807db68c: sub rcx, r11
    rcx = v7567;

    // 0x1807db69c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4913;

    // 0x1807db6a0: add r11, rdx
    r11 = v7587;

    // 0x1807db6b7: add rcx, rax
    rcx = v7607;

    // 0x1807db6da: add rcx, rax
    rcx = v7644;

    // 0x1807db6e5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4072;

    // 0x1807db6ec: mov r10, qword ptr [rbp - 0x88]
    r10 = v5164;

    // 0x1807db706: mov rdx, rcx
    rdx = v7687;

    // 0x1807db71a: add rcx, rax
    rcx = v7699;

    // 0x1807db725: mov r10, qword ptr [rbp - 0x18]
    r10 = v7244;

    // 0x1807db729: sub r8, r10
    r8 = v7226;

    // 0x1807db736: add rax, r8
    rax = t292;

    // 0x1807db739: imul rax, qword ptr [rbp - 0x58]
    rax = v7742;

    // 0x1807db73e: sub r8, rax
    r8 = t293;

    // 0x1807db74b: add rcx, r8
    rcx = t294;

    // 0x1807db74e: imul rcx, qword ptr [rbp - 0x20]
    rcx = t295;

    // 0x1807db753: sub r8, rcx
    r8 = t296;

    // 0x1807db760: add rdx, r8
    rdx = t297;

    // 0x1807db763: imul rdx, qword ptr [rbp - 0x50]
    rdx = v7786;

    // 0x1807db768: sub r8, rdx
    r8 = t298;

    // 0x1807db775: add r8, r11
    r8 = t299;

    // 0x1807db77c: add rdi, rbx
    rdi = t300;

    // 0x1807db77f: add rdi, r9
    rdi = t301;

    // 0x1807db782: add rdi, r10
    rdi = v7828;

    // 0x1807db785: add rdi, rax
    rdi = t302;

    // 0x1807db788: add rdi, rcx
    rdi = t303;

    // 0x1807db78b: add rdi, rdx
    rdi = t304;

    // 0x1807db78e: add rdi, r8
    rdi = v7860;

    // 0x1807db79b: add rax, rdi
    rax = t305;

    // 0x1807db79e: add rax, qword ptr [rbp - 0x40]
    rax = t306;

    // 0x1807db7a9: pop rbp
    rbp = v2057;

    // 0x1803c9451: mov rsp, r12
    rsp = v7554;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6278;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5547;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6752;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6906;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7349;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7400;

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
    rax = v7469;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000ea60: mov r10, rdx
    r10 = v7936;

    // 0x18000ea63: mov rsi, rcx
    rsi = v7934;

    // 0x18000ea84: mov r11, r10
    r11 = v8102;

    // 0x18000ea87: imul r11, rdx
    r11 = t307;

    // 0x18000ea8b: mov rbp, r11
    rbp = v8114;

    // 0x18000ea8e: shr rbp, 0x20
    rbp = t308;

    // 0x18000ea92: mov rcx, r11
    rcx = v8114;

    // 0x18000ea95: shr rcx, 0x3c
    rcx = t309;

    // 0x18000ea99: shr rbp, cl
    rbp = t310;

    // 0x18000ea9c: xor rbp, r11
    rbp = t311;

    // 0x18000ea9f: imul rbp, rdx
    rbp = t312;

    // 0x18000eaa3: xor rbp, r10
    rbp = t313;

    // 0x18000eaa6: shl rsi, 0x1b
    rsi = t314;

    // 0x18000eaaa: or rsi, r9
    rsi = t315;

    // 0x18000eaad: mov r15, qword ptr [rsi + 0x10]
    r15 = 0x0;

    // 0x18000eab1: mov r13, qword ptr [rsi + 0x18]
    r13 = 0x0;

    // 0x18000eabf: imul rcx, rbp
    rcx = t316;

    // 0x18000eacd: xor r14, rcx
    r14 = t317;

    // 0x18000ead0: lea r11, [r15 + r14]
    r11 = v8187;

    // 0x18000eb04: imul r12, rbp
    r12 = t318;

    // 0x18000eb08: xor r12, rax
    r12 = t319;

    // 0x18000eb15: imul r9, rbp
    r9 = t320;

    // 0x18000eb19: mov rdi, r9
    rdi = v8220;

    // 0x18000eb1c: xor rdi, rdx
    rdi = t321;

    // 0x18000eb50: lea rdx, [rdi + r14]
    rdx = t322;

    // 0x18000eb5e: imul rax, rbp
    rax = t323;

    // 0x18000eb71: xor rcx, r10
    rcx = t324;

    // 0x18000eb74: xor rcx, rax
    rcx = t325;

    // 0x18000eb81: imul rax, rbp
    rax = t326;

    // 0x18000eb8c: sub r8, rax
    r8 = t327;

    // 0x18000eb8f: mov rbx, r11
    rbx = v8194;

    // 0x18000eb92: call r8
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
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
    *(uint8_t*)0x7fff001fee7f = t335;
    *(uint8_t*)0x7fff001fee7e = t336;
    *(uint8_t*)0x7fff001fee7d = t337;
    *(uint8_t*)0x7fff001fee7c = t338;
    *(uint8_t*)0x7fff001fee7b = t339;
    *(uint8_t*)0x7fff001fee7a = t340;
    *(uint8_t*)0x7fff001fee79 = t341;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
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
    *(uint8_t*)0x7fff001feebf = t349;
    *(uint8_t*)0x7fff001feebe = t350;
    *(uint8_t*)0x7fff001feebd = t351;
    *(uint8_t*)0x7fff001feebc = t352;
    *(uint8_t*)0x7fff001feebb = t353;
    *(uint8_t*)0x7fff001feeba = t354;
    *(uint8_t*)0x7fff001feeb9 = t355;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t356;
    *(uint8_t*)0x7fff001feec6 = t357;
    *(uint8_t*)0x7fff001feec5 = t358;
    *(uint8_t*)0x7fff001feec4 = t359;
    *(uint8_t*)0x7fff001feec3 = t360;
    *(uint8_t*)0x7fff001feec2 = t361;
    *(uint8_t*)0x7fff001feec1 = t362;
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
    *(uint8_t*)0x7fff001feee7 = t363;
    *(uint8_t*)0x7fff001feee6 = t364;
    *(uint8_t*)0x7fff001feee5 = t365;
    *(uint8_t*)0x7fff001feee4 = t366;
    *(uint8_t*)0x7fff001feee3 = t367;
    *(uint8_t*)0x7fff001feee2 = t368;
    *(uint8_t*)0x7fff001feee1 = t369;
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
    *(uint8_t*)0x7fff001feeff = t370;
    *(uint8_t*)0x7fff001feefe = t371;
    *(uint8_t*)0x7fff001feefd = t372;
    *(uint8_t*)0x7fff001feefc = t373;
    *(uint8_t*)0x7fff001feefb = t374;
    *(uint8_t*)0x7fff001feefa = t375;
    *(uint8_t*)0x7fff001feef9 = t376;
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
    *(uint8_t*)0x7fff001fef0f = t377;
    *(uint8_t*)0x7fff001fef0e = t378;
    *(uint8_t*)0x7fff001fef0d = t379;
    *(uint8_t*)0x7fff001fef0c = t380;
    *(uint8_t*)0x7fff001fef0b = t381;
    *(uint8_t*)0x7fff001fef0a = t382;
    *(uint8_t*)0x7fff001fef09 = t383;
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
    *(uint8_t*)0x7fff001fef37 = t384;
    *(uint8_t*)0x7fff001fef36 = t385;
    *(uint8_t*)0x7fff001fef35 = t386;
    *(uint8_t*)0x7fff001fef34 = t387;
    *(uint8_t*)0x7fff001fef33 = t388;
    *(uint8_t*)0x7fff001fef32 = t389;
    *(uint8_t*)0x7fff001fef31 = t390;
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
    *(uint8_t*)0x7fff001fef67 = t391;
    *(uint8_t*)0x7fff001fef66 = t392;
    *(uint8_t*)0x7fff001fef65 = t393;
    *(uint8_t*)0x7fff001fef64 = t394;
    *(uint8_t*)0x7fff001fef63 = t395;
    *(uint8_t*)0x7fff001fef62 = t396;
    *(uint8_t*)0x7fff001fef61 = t397;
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
    *(uint8_t*)0x7fff001fef7f = t398;
    *(uint8_t*)0x7fff001fef7e = t399;
    *(uint8_t*)0x7fff001fef7d = t400;
    *(uint8_t*)0x7fff001fef7c = t401;
    *(uint8_t*)0x7fff001fef7b = t402;
    *(uint8_t*)0x7fff001fef7a = t403;
    *(uint8_t*)0x7fff001fef79 = t404;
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
    *(uint8_t*)0x7fff001fefbf = t405;
    *(uint8_t*)0x7fff001fefbe = t406;
    *(uint8_t*)0x7fff001fefbd = t407;
    *(uint8_t*)0x7fff001fefbc = t408;
    *(uint8_t*)0x7fff001fefbb = t409;
    *(uint8_t*)0x7fff001fefba = t410;
    *(uint8_t*)0x7fff001fefb9 = t411;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c5234: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18091fcca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18091fcdb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807da813: push rbp
    *(uint8_t*)0x7fff001fee37 = t405;
    *(uint8_t*)0x7fff001fee36 = t406;
    *(uint8_t*)0x7fff001fee35 = t407;
    *(uint8_t*)0x7fff001fee34 = t408;
    *(uint8_t*)0x7fff001fee33 = t409;
    *(uint8_t*)0x7fff001fee32 = t410;
    *(uint8_t*)0x7fff001fee31 = t411;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807da848: cmp r15, rax
    *(bytes<0>*)<sym> = 0x97f49a684facccdd;

    // 0x1807da85c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x97f49a684facccde;

    // 0x1807da876: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t412;
    *(uint8_t*)0x7fff001fed5e = t413;
    *(uint8_t*)0x7fff001fed5d = t414;
    *(uint8_t*)0x7fff001fed5c = t415;
    *(uint8_t*)0x7fff001fed5b = t416;
    *(uint8_t*)0x7fff001fed5a = t417;
    *(uint8_t*)0x7fff001fed59 = t418;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x1807da894: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t419;
    *(uint8_t*)0x7fff001fee0e = t420;
    *(uint8_t*)0x7fff001fee0d = t421;
    *(uint8_t*)0x7fff001fee0c = t422;
    *(uint8_t*)0x7fff001fee0b = t423;
    *(uint8_t*)0x7fff001fee0a = t424;
    *(uint8_t*)0x7fff001fee09 = t425;
    *(uint64_t*)0x7fff001fee08 = v2881;

    // 0x1807da8a4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2e461f1640835b52;

    // 0x1807da8ce: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2794;

    // 0x1807da8f2: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xe2;
    *(uint8_t*)0x7fff001fed06 = 0xa8;
    *(uint8_t*)0x7fff001fed05 = 0x8f;
    *(uint8_t*)0x7fff001fed04 = 0x19;
    *(uint8_t*)0x7fff001fed03 = 0x7a;
    *(uint8_t*)0x7fff001fed02 = 0xd7;
    *(uint8_t*)0x7fff001fed01 = 0x51;
    *(uint64_t*)0x7fff001fed00 = v2969;

    // 0x1807da949: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2917;

    // 0x1807da951: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t426;
    *(uint8_t*)0x7fff001fedfe = t427;
    *(uint8_t*)0x7fff001fedfd = t428;
    *(uint8_t*)0x7fff001fedfc = t429;
    *(uint8_t*)0x7fff001fedfb = t430;
    *(uint8_t*)0x7fff001fedfa = t431;
    *(uint8_t*)0x7fff001fedf9 = t432;
    *(uint64_t*)0x7fff001fedf8 = v3095;

    // 0x1807da963: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3112;

    // 0x1807da971: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v3131;

    // 0x1807da982: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3162;

    // 0x1807da990: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x430a10b79fbe9f5;

    // 0x1807da9a4: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x430a10b79fbe9f6;

    // 0x1807da9ab: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3212;

    // 0x1807daaae: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3500;

    // 0x1807daab5: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t433;
    *(uint8_t*)0x7fff001fed0e = t434;
    *(uint8_t*)0x7fff001fed0d = t435;
    *(uint8_t*)0x7fff001fed0c = t436;
    *(uint8_t*)0x7fff001fed0b = t437;
    *(uint8_t*)0x7fff001fed0a = t438;
    *(uint8_t*)0x7fff001fed09 = t439;
    *(uint64_t*)0x7fff001fed08 = v3515;

    // 0x1807dab09: cmp r14, rcx
    *(bytes<0>*)<sym> = t440;

    // 0x1807dab34: and edx, ebx
    *(bytes<0>*)<sym> = t441;

    // 0x1807dab36: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t442;
    *(uint8_t*)0x7fff001fed6e = t443;
    *(uint8_t*)0x7fff001fed6d = t444;
    *(uint8_t*)0x7fff001fed6c = t445;
    *(uint8_t*)0x7fff001fed6b = t446;
    *(uint8_t*)0x7fff001fed6a = t447;
    *(uint8_t*)0x7fff001fed69 = t448;
    *(uint64_t*)0x7fff001fed68 = v3675;

    // 0x1807dabd5: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3861;

    // 0x1807dac12: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1807dac39: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x55af73f3b5f08f52;

    // 0x1807dac6d: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4043;

    // 0x1807dac7e: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x32;
    *(uint8_t*)0x7fff001fed16 = 0xc3;
    *(uint8_t*)0x7fff001fed15 = 0xca;
    *(uint8_t*)0x7fff001fed14 = 0x43;
    *(uint8_t*)0x7fff001fed13 = 0x1d;
    *(uint8_t*)0x7fff001fed12 = 0x49;
    *(uint8_t*)0x7fff001fed11 = 0xda;
    *(uint64_t*)0x7fff001fed10 = v4072;

    // 0x1807dad53: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t449;
    *(uint8_t*)0x7fff001fed76 = t450;
    *(uint8_t*)0x7fff001fed75 = t451;
    *(uint8_t*)0x7fff001fed74 = t452;
    *(uint8_t*)0x7fff001fed73 = t453;
    *(uint8_t*)0x7fff001fed72 = t454;
    *(uint8_t*)0x7fff001fed71 = t455;
    *(uint64_t*)0x7fff001fed70 = v4130;

    // 0x1807dada0: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0xea;
    *(uint8_t*)0x7fff001feda6 = 0xad;
    *(uint8_t*)0x7fff001feda5 = 0xa;
    *(uint8_t*)0x7fff001feda4 = 0x28;
    *(uint8_t*)0x7fff001feda3 = 0x81;
    *(uint8_t*)0x7fff001feda2 = 0xe0;
    *(uint8_t*)0x7fff001feda1 = 0x7c;
    *(uint64_t*)0x7fff001feda0 = v3859;

    // 0x1807dadbb: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4440;

    // 0x1807dadf3: and edx, esi
    *(bytes<0>*)<sym> = t456;

    // 0x1807dadf8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t457;
    *(uint8_t*)0x7fff001fee16 = t458;
    *(uint8_t*)0x7fff001fee15 = t459;
    *(uint8_t*)0x7fff001fee14 = t460;
    *(uint8_t*)0x7fff001fee13 = t461;
    *(uint8_t*)0x7fff001fee12 = t462;
    *(uint8_t*)0x7fff001fee11 = t463;
    *(uint64_t*)0x7fff001fee10 = v4516;

    // 0x1807dae09: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t464;
    *(uint8_t*)0x7fff001fedd6 = t465;
    *(uint8_t*)0x7fff001fedd5 = t466;
    *(uint8_t*)0x7fff001fedd4 = t467;
    *(uint8_t*)0x7fff001fedd3 = t468;
    *(uint8_t*)0x7fff001fedd2 = t469;
    *(uint8_t*)0x7fff001fedd1 = t470;
    *(uint64_t*)0x7fff001fedd0 = v4168;

    // 0x1807dae10: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t471;
    *(uint8_t*)0x7fff001fedce = t472;
    *(uint8_t*)0x7fff001fedcd = t473;
    *(uint8_t*)0x7fff001fedcc = t474;
    *(uint8_t*)0x7fff001fedcb = t475;
    *(uint8_t*)0x7fff001fedca = t476;
    *(uint8_t*)0x7fff001fedc9 = t477;
    *(uint64_t*)0x7fff001fedc8 = v4457;

    // 0x1807daeeb: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4822;

    // 0x1807daf07: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3708;

    // 0x1807daf3b: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x7d;
    *(uint8_t*)0x7fff001fee0e = 0x7f;
    *(uint8_t*)0x7fff001fee0d = 0xb6;
    *(uint8_t*)0x7fff001fee0c = 0xac;
    *(uint8_t*)0x7fff001fee0b = 0x6f;
    *(uint8_t*)0x7fff001fee0a = 0x68;
    *(uint8_t*)0x7fff001fee09 = 0x72;
    *(uint64_t*)0x7fff001fee08 = v4913;

    // 0x1807daf43: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t478;
    *(uint8_t*)0x7fff001fee1e = t479;
    *(uint8_t*)0x7fff001fee1d = t480;
    *(uint8_t*)0x7fff001fee1c = t481;
    *(uint8_t*)0x7fff001fee1b = t482;
    *(uint8_t*)0x7fff001fee1a = t483;
    *(uint8_t*)0x7fff001fee19 = t484;
    *(uint64_t*)0x7fff001fee18 = v4926;

    // 0x1807daf4b: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v4939;

    // 0x1807daf56: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t485;
    *(uint8_t*)0x7fff001fed46 = t486;
    *(uint8_t*)0x7fff001fed45 = t487;
    *(uint8_t*)0x7fff001fed44 = t488;
    *(uint8_t*)0x7fff001fed43 = t489;
    *(uint8_t*)0x7fff001fed42 = t490;
    *(uint8_t*)0x7fff001fed41 = t491;
    *(uint64_t*)0x7fff001fed40 = v4952;

    // 0x1807daf64: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t492;
    *(uint8_t*)0x7fff001fee06 = t493;
    *(uint8_t*)0x7fff001fee05 = t494;
    *(uint8_t*)0x7fff001fee04 = t495;
    *(uint8_t*)0x7fff001fee03 = t496;
    *(uint8_t*)0x7fff001fee02 = t497;
    *(uint8_t*)0x7fff001fee01 = t498;
    *(uint64_t*)0x7fff001fee00 = v4965;

    // 0x1807daf68: mov r9d, dword ptr [rax + 0xb8]
    *(bytes<0>*)<sym> = t499;

    // 0x1807daf6f: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t500;
    *(uint8_t*)0x7fff001fed3e = t501;
    *(uint8_t*)0x7fff001fed3d = t502;
    *(uint8_t*)0x7fff001fed3c = t503;
    *(uint8_t*)0x7fff001fed3b = t374;
    *(uint8_t*)0x7fff001fed3a = t375;
    *(uint8_t*)0x7fff001fed39 = t376;
    *(uint64_t*)0x7fff001fed38 = v4979;

    // 0x1807daf7d: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t504;
    *(uint8_t*)0x7fff001fed9e = t505;
    *(uint8_t*)0x7fff001fed9d = t506;
    *(uint8_t*)0x7fff001fed9c = t507;
    *(uint8_t*)0x7fff001fed9b = t508;
    *(uint8_t*)0x7fff001fed9a = t509;
    *(uint8_t*)0x7fff001fed99 = t510;
    *(uint64_t*)0x7fff001fed98 = v4992;

    // 0x1807daf8b: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t511;
    *(uint8_t*)0x7fff001fed26 = t512;
    *(uint8_t*)0x7fff001fed25 = t513;
    *(uint8_t*)0x7fff001fed24 = t514;
    *(uint8_t*)0x7fff001fed23 = t515;
    *(uint8_t*)0x7fff001fed22 = t516;
    *(uint8_t*)0x7fff001fed21 = t517;
    *(uint64_t*)0x7fff001fed20 = v5005;

    // 0x1807dafa0: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t518;
    *(uint8_t*)0x7fff001fed36 = t519;
    *(uint8_t*)0x7fff001fed35 = t520;
    *(uint8_t*)0x7fff001fed34 = t521;
    *(uint8_t*)0x7fff001fed33 = t522;
    *(uint8_t*)0x7fff001fed32 = t523;
    *(uint8_t*)0x7fff001fed31 = t524;
    *(uint64_t*)0x7fff001fed30 = v5020;

    // 0x1807dafb2: mov qword ptr [rax + rcx], r9
    *(uint8_t*)0x7fff001fecf7 = 0xe2;
    *(uint8_t*)0x7fff001fecf6 = 0xa8;
    *(uint8_t*)0x7fff001fecf5 = 0x8f;
    *(uint8_t*)0x7fff001fecf4 = 0x19;
    *(uint8_t*)0x7fff001fecf3 = 0x7a;
    *(uint8_t*)0x7fff001fecf2 = 0xd7;
    *(uint8_t*)0x7fff001fecf1 = 0x51;
    *(uint64_t*)0x7fff001fecf0 = v5035;

    // 0x1807dafcd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb0e224ae9a0dc2cf;

    // 0x1807dafdc: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5087;

    // 0x1807db01d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xc;
    *(uint8_t*)0x7fff001fedae = 0x4b;
    *(uint8_t*)0x7fff001fedad = 0xea;
    *(uint8_t*)0x7fff001fedac = 0x11;
    *(uint8_t*)0x7fff001fedab = 0x7b;
    *(uint8_t*)0x7fff001fedaa = 0x19;
    *(uint8_t*)0x7fff001feda9 = 0x60;
    *(uint64_t*)0x7fff001feda8 = v5164;

    // 0x1807db05d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t525;
    *(uint8_t*)0x7fff001fedf6 = t526;
    *(uint8_t*)0x7fff001fedf5 = t527;
    *(uint8_t*)0x7fff001fedf4 = t528;
    *(uint8_t*)0x7fff001fedf3 = t529;
    *(uint8_t*)0x7fff001fedf2 = t530;
    *(uint8_t*)0x7fff001fedf1 = t531;
    *(uint64_t*)0x7fff001fedf0 = v5256;

    // 0x1807db083: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t532;
    *(uint8_t*)0x7fff001fedbe = t533;
    *(uint8_t*)0x7fff001fedbd = t534;
    *(uint8_t*)0x7fff001fedbc = t535;
    *(uint8_t*)0x7fff001fedbb = t536;
    *(uint8_t*)0x7fff001fedba = t537;
    *(uint8_t*)0x7fff001fedb9 = t538;
    *(uint64_t*)0x7fff001fedb8 = v5298;

    // 0x1807db098: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5113;

    // 0x1807db0a3: mov ecx, edx
    *(bytes<0>*)<sym> = t539;

    // 0x1807db12c: mov eax, esi
    *(bytes<0>*)<sym> = t540;

    // 0x1807db131: or eax, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x1807db133: lea r15d, [rbx + rsi*2]
    *(bytes<0>*)<sym> = t542;

    // 0x1807db137: sub r15d, eax
    *(bytes<0>*)<sym> = t543;

    // 0x1807db13a: lea edx, [rsi + rbx]
    *(bytes<0>*)<sym> = t544;

    // 0x1807db142: sub edx, eax
    *(bytes<0>*)<sym> = t545;

    // 0x1807db144: lea r13d, [rsi + 1]
    *(bytes<0>*)<sym> = t546;

    // 0x1807db14b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t547;
    *(uint8_t*)0x7fff001fee26 = t548;
    *(uint8_t*)0x7fff001fee25 = t549;
    *(uint8_t*)0x7fff001fee24 = t550;
    *(uint8_t*)0x7fff001fee23 = t551;
    *(uint8_t*)0x7fff001fee22 = t552;
    *(uint8_t*)0x7fff001fee21 = t553;
    *(uint64_t*)0x7fff001fee20 = v5557;

    // 0x1807db151: and edx, r13d
    *(bytes<0>*)<sym> = t554;

    // 0x1807db154: inc r15d
    *(bytes<0>*)<sym> = t555;

    // 0x1807db15a: sub r15d, edx
    *(bytes<0>*)<sym> = t556;

    // 0x1807db160: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t557;
    *(uint8_t*)0x7fff001fedce = t558;
    *(uint8_t*)0x7fff001fedcd = t559;
    *(uint8_t*)0x7fff001fedcc = t560;
    *(uint8_t*)0x7fff001fedcb = t561;
    *(uint8_t*)0x7fff001fedca = t562;
    *(uint8_t*)0x7fff001fedc9 = t563;
    *(uint64_t*)0x7fff001fedc8 = v5647;

    // 0x1807db16c: mov r14d, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x1807db16f: and r14d, esi
    *(bytes<0>*)<sym> = t565;

    // 0x1807db172: and ecx, esi
    *(bytes<0>*)<sym> = t566;

    // 0x1807db174: and edi, esi
    *(bytes<0>*)<sym> = t567;

    // 0x1807db176: and ebx, esi
    *(bytes<0>*)<sym> = t568;

    // 0x1807db178: and r15d, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1807db17f: mov edx, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x1807db182: and edx, esi
    *(bytes<0>*)<sym> = t571;

    // 0x1807db184: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = t572;
    *(uint8_t*)0x7fff001fed7e = t573;
    *(uint8_t*)0x7fff001fed7d = t574;
    *(uint8_t*)0x7fff001fed7c = t575;
    *(uint32_t*)0x7fff001fed7c = v5723;

    // 0x1807db191: lea edx, [r11 + r9]
    *(bytes<0>*)<sym> = t576;

    // 0x1807db195: or r9d, r11d
    *(bytes<0>*)<sym> = t577;

    // 0x1807db19b: cmp r14d, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x1807db1a5: cmp edi, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x1807db1ab: add edx, r10d
    *(bytes<0>*)<sym> = t580;

    // 0x1807db1b1: and r14d, esi
    *(bytes<0>*)<sym> = t581;

    // 0x1807db1b4: sub edx, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x1807db1b7: sub edx, r12d
    *(bytes<0>*)<sym> = t583;

    // 0x1807db1bc: and eax, esi
    *(bytes<0>*)<sym> = t584;

    // 0x1807db1be: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = t585;
    *(uint8_t*)0x7fff001fed86 = t586;
    *(uint8_t*)0x7fff001fed85 = t587;
    *(uint8_t*)0x7fff001fed84 = t588;
    *(uint32_t*)0x7fff001fed84 = v5831;

    // 0x1807db1c4: and r13d, esi
    *(bytes<0>*)<sym> = t589;

    // 0x1807db1c7: mov dword ptr [rbp - 4], r13d
    *(uint8_t*)0x7fff001fee2f = t590;
    *(uint8_t*)0x7fff001fee2e = t591;
    *(uint8_t*)0x7fff001fee2d = t592;
    *(uint8_t*)0x7fff001fee2c = t593;
    *(uint32_t*)0x7fff001fee2c = v5846;

    // 0x1807db1cd: cmp r13d, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x1807db1d3: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5876;

    // 0x1807db1da: cmp r13d, 1
    *(bytes<0>*)<sym> = t595;

    // 0x1807db1de: mov edi, r11d
    *(bytes<0>*)<sym> = t596;

    // 0x1807db1e1: adc edi, 0
    *(bytes<0>*)<sym> = t597;

    // 0x1807db1e4: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t598;
    *(uint8_t*)0x7fff001fedc6 = t599;
    *(uint8_t*)0x7fff001fedc5 = t600;
    *(uint8_t*)0x7fff001fedc4 = t601;
    *(uint8_t*)0x7fff001fedc3 = t602;
    *(uint8_t*)0x7fff001fedc2 = t603;
    *(uint8_t*)0x7fff001fedc1 = t604;
    *(uint64_t*)0x7fff001fedc0 = v5901;

    // 0x1807db1e8: and edi, 0x7f
    *(bytes<0>*)<sym> = t605;

    // 0x1807db1eb: lea eax, [rdx + rcx]
    *(bytes<0>*)<sym> = t606;

    // 0x1807db1ee: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t607;
    *(uint8_t*)0x7fff001fed56 = t608;
    *(uint8_t*)0x7fff001fed55 = t609;
    *(uint8_t*)0x7fff001fed54 = t610;
    *(uint8_t*)0x7fff001fed53 = t611;
    *(uint8_t*)0x7fff001fed52 = t612;
    *(uint8_t*)0x7fff001fed51 = t613;
    *(uint64_t*)0x7fff001fed50 = v5929;

    // 0x1807db1f5: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t614;

    // 0x1807db1fb: and r13d, esi
    *(bytes<0>*)<sym> = t615;

    // 0x1807db1fe: and edx, edi
    *(bytes<0>*)<sym> = t616;

    // 0x1807db202: cmp r15d, ebx
    *(bytes<0>*)<sym> = t617;

    // 0x1807db208: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = t618;

    // 0x1807db20b: add edx, eax
    *(bytes<0>*)<sym> = t619;

    // 0x1807db20d: sub ecx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x1807db20f: and esi, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x1807db220: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t622;
    *(uint8_t*)0x7fff001fee1e = t623;
    *(uint8_t*)0x7fff001fee1d = t624;
    *(uint8_t*)0x7fff001fee1c = t625;
    *(uint8_t*)0x7fff001fee1b = t626;
    *(uint8_t*)0x7fff001fee1a = t627;
    *(uint8_t*)0x7fff001fee19 = t628;
    *(uint64_t*)0x7fff001fee18 = v6029;

    // 0x1807db22c: mov ecx, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x1807db22e: or ecx, eax
    *(bytes<0>*)<sym> = t630;

    // 0x1807db230: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = t631;
    *(uint8_t*)0x7fff001fed82 = t632;
    *(uint8_t*)0x7fff001fed81 = t633;
    *(uint8_t*)0x7fff001fed80 = t634;
    *(uint32_t*)0x7fff001fed80 = v6059;

    // 0x1807db238: cmp dword ptr [rbp - 0xb4], r14d
    *(bytes<0>*)<sym> = t635;

    // 0x1807db242: add r11d, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x1807db247: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = t637;

    // 0x1807db251: and eax, r10d
    *(bytes<0>*)<sym> = t638;

    // 0x1807db254: or eax, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x1807db258: cmp dword ptr [rbp - 0xac], r14d
    *(bytes<0>*)<sym> = t640;

    // 0x1807db262: add r9d, r12d
    *(bytes<0>*)<sym> = t641;

    // 0x1807db265: neg r9d
    *(bytes<0>*)<sym> = t642;

    // 0x1807db26b: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t643;

    // 0x1807db276: and r10d, r12d
    *(bytes<0>*)<sym> = t644;

    // 0x1807db279: or r10d, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x1807db27e: cmp edi, r13d
    *(bytes<0>*)<sym> = t646;

    // 0x1807db286: test dword ptr [rbp - 0xe0], 0x1ffffff
    *(bytes<0>*)<sym> = t647;

    // 0x1807db294: and edi, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t648;

    // 0x1807db29a: or edi, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x1807db29e: cmp esi, r13d
    *(bytes<0>*)<sym> = t650;

    // 0x1807db2a9: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fee47 = t651;
    *(uint8_t*)0x7fff001fee46 = t652;
    *(uint8_t*)0x7fff001fee45 = t653;
    *(uint8_t*)0x7fff001fee44 = t654;
    *(uint8_t*)0x7fff001fee43 = t655;
    *(uint8_t*)0x7fff001fee42 = t656;
    *(uint8_t*)0x7fff001fee41 = t657;
    *(uint64_t*)0x7fff001fee40 = v6265;

    // 0x1807db2b0: mov qword ptr [rsi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t658;
    *(uint8_t*)0x7fff001fee4e = t659;
    *(uint8_t*)0x7fff001fee4d = t660;
    *(uint8_t*)0x7fff001fee4c = t661;
    *(uint8_t*)0x7fff001fee4b = t662;
    *(uint8_t*)0x7fff001fee4a = t663;
    *(uint8_t*)0x7fff001fee49 = t664;
    *(uint64_t*)0x7fff001fee48 = v6278;

    // 0x1807db2b4: mov qword ptr [rsi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t665;
    *(uint8_t*)0x7fff001fee7e = t666;
    *(uint8_t*)0x7fff001fee7d = t667;
    *(uint8_t*)0x7fff001fee7c = t668;
    *(uint8_t*)0x7fff001fee7b = t669;
    *(uint8_t*)0x7fff001fee7a = t670;
    *(uint8_t*)0x7fff001fee79 = t671;
    *(uint64_t*)0x7fff001fee78 = v5547;

    // 0x1807db2bd: test edx, edx
    *(bytes<0>*)<sym> = v5987;

    // 0x1807db2c3: and esi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t672;

    // 0x1807db2c6: or esi, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x1807db2c8: add r10d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t674;

    // 0x1807db2cf: add r10d, esi
    *(bytes<0>*)<sym> = t675;

    // 0x1807db2d2: add ebx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t676;

    // 0x1807db2d5: add ebx, eax
    *(bytes<0>*)<sym> = t677;

    // 0x1807db2d7: add ebx, edi
    *(bytes<0>*)<sym> = t678;

    // 0x1807db2d9: sub ebx, r10d
    *(bytes<0>*)<sym> = t679;

    // 0x1807db40d: mov qword ptr [r15 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t680;
    *(uint8_t*)0x7fff001feebe = t681;
    *(uint8_t*)0x7fff001feebd = t682;
    *(uint8_t*)0x7fff001feebc = t683;
    *(uint8_t*)0x7fff001feebb = t684;
    *(uint8_t*)0x7fff001feeba = t685;
    *(uint8_t*)0x7fff001feeb9 = t686;
    *(uint64_t*)0x7fff001feeb8 = v6752;

    // 0x1807db45f: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t687;
    *(uint8_t*)0x7fff001feec6 = t688;
    *(uint8_t*)0x7fff001feec5 = t689;
    *(uint8_t*)0x7fff001feec4 = t690;
    *(uint8_t*)0x7fff001feec3 = t691;
    *(uint8_t*)0x7fff001feec2 = t692;
    *(uint8_t*)0x7fff001feec1 = t693;
    *(uint64_t*)0x7fff001feec0 = v6906;

    // 0x1807db46a: shl eax, 0x19
    *(bytes<0>*)<sym> = t694;

    // 0x1807db46d: add eax, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t695;

    // 0x1807db4d4: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t696;
    *(uint8_t*)0x7fff001fee26 = t697;
    *(uint8_t*)0x7fff001fee25 = t698;
    *(uint8_t*)0x7fff001fee24 = t699;
    *(uint8_t*)0x7fff001fee23 = t700;
    *(uint8_t*)0x7fff001fee22 = t701;
    *(uint8_t*)0x7fff001fee21 = t702;
    *(uint64_t*)0x7fff001fee20 = v7026;

    // 0x1807db50f: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t703;
    *(uint8_t*)0x7fff001fed9e = t704;
    *(uint8_t*)0x7fff001fed9d = t705;
    *(uint8_t*)0x7fff001fed9c = t706;
    *(uint8_t*)0x7fff001fed9b = t707;
    *(uint8_t*)0x7fff001fed9a = t708;
    *(uint8_t*)0x7fff001fed99 = t709;
    *(uint64_t*)0x7fff001fed98 = v7089;

    // 0x1807db524: and r12d, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t710;

    // 0x1807db553: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x82;
    *(uint8_t*)0x7fff001fee06 = 0x80;
    *(uint8_t*)0x7fff001fee05 = 0x49;
    *(uint8_t*)0x7fff001fee04 = 0x52;
    *(uint8_t*)0x7fff001fee03 = 0x10;
    *(uint8_t*)0x7fff001fee02 = 0x97;
    *(uint8_t*)0x7fff001fee01 = 0xd7;
    *(uint64_t*)0x7fff001fee00 = v7179;

    // 0x1807db58d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7244;

    // 0x1807db5d6: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t711;
    *(uint8_t*)0x7fff001fef0e = t712;
    *(uint8_t*)0x7fff001fef0d = t713;
    *(uint8_t*)0x7fff001fef0c = t714;
    *(uint8_t*)0x7fff001fef0b = t715;
    *(uint8_t*)0x7fff001fef0a = t716;
    *(uint8_t*)0x7fff001fef09 = t717;
    *(uint64_t*)0x7fff001fef08 = v7349;

    // 0x1807db5fc: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t718;
    *(uint8_t*)0x7fff001fef36 = t719;
    *(uint8_t*)0x7fff001fef35 = t720;
    *(uint8_t*)0x7fff001fef34 = t721;
    *(uint8_t*)0x7fff001fef33 = t722;
    *(uint8_t*)0x7fff001fef32 = t723;
    *(uint8_t*)0x7fff001fef31 = t724;
    *(uint64_t*)0x7fff001fef30 = v7400;

    // 0x1807db642: mov qword ptr [rcx + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t725;
    *(uint8_t*)0x7fff001fefb6 = t726;
    *(uint8_t*)0x7fff001fefb5 = t727;
    *(uint8_t*)0x7fff001fefb4 = t728;
    *(uint8_t*)0x7fff001fefb3 = t729;
    *(uint8_t*)0x7fff001fefb2 = t730;
    *(uint8_t*)0x7fff001fefb1 = t731;
    *(uint64_t*)0x7fff001fefb0 = v7469;

    // 0x1807db681: mov qword ptr [rcx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t732;
    *(uint8_t*)0x7fff001fefde = t733;
    *(uint8_t*)0x7fff001fefdd = t734;
    *(uint8_t*)0x7fff001fefdc = t735;
    *(uint8_t*)0x7fff001fefdb = t736;
    *(uint8_t*)0x7fff001fefda = t737;
    *(uint8_t*)0x7fff001fefd9 = t738;
    *(uint64_t*)0x7fff001fefd8 = v7546;

    // 0x1807db6ba: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7619;

    // 0x1807db6dd: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7646;

    // 0x1807db71d: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v7711;

    // 0x1803c9454: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x1803c9459;

    // 0x1803c9461: call 0x18000ea50
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x1803c9466;

    // 0x18000ea50: push r15
    *(uint8_t*)0x7fff001feff7 = t739;
    *(uint8_t*)0x7fff001feff6 = t740;
    *(uint8_t*)0x7fff001feff5 = t741;
    *(uint8_t*)0x7fff001feff4 = t742;
    *(uint8_t*)0x7fff001feff3 = t743;
    *(uint8_t*)0x7fff001feff2 = t744;
    *(uint8_t*)0x7fff001feff1 = t745;
    *(uint64_t*)0x7fff001feff0 = v7942;

    // 0x18000ea52: push r14
    *(uint8_t*)0x7fff001fefef = t746;
    *(uint8_t*)0x7fff001fefee = t747;
    *(uint8_t*)0x7fff001fefed = t748;
    *(uint8_t*)0x7fff001fefec = t749;
    *(uint8_t*)0x7fff001fefeb = t750;
    *(uint8_t*)0x7fff001fefea = t751;
    *(uint8_t*)0x7fff001fefe9 = t752;
    *(uint64_t*)0x7fff001fefe8 = v7946;

    // 0x18000ea54: push r13
    *(uint8_t*)0x7fff001fefe7 = t753;
    *(uint8_t*)0x7fff001fefe6 = t754;
    *(uint8_t*)0x7fff001fefe5 = t755;
    *(uint8_t*)0x7fff001fefe4 = t756;
    *(uint8_t*)0x7fff001fefe3 = t757;
    *(uint8_t*)0x7fff001fefe2 = t758;
    *(uint8_t*)0x7fff001fefe1 = t759;
    *(uint64_t*)0x7fff001fefe0 = v7966;

    // 0x18000ea56: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7956;

    // 0x18000ea58: push rsi
    *(uint8_t*)0x7fff001fefd7 = t760;
    *(uint8_t*)0x7fff001fefd6 = t761;
    *(uint8_t*)0x7fff001fefd5 = t762;
    *(uint8_t*)0x7fff001fefd4 = t763;
    *(uint8_t*)0x7fff001fefd3 = t764;
    *(uint8_t*)0x7fff001fefd2 = t765;
    *(uint8_t*)0x7fff001fefd1 = t766;
    *(uint64_t*)0x7fff001fefd0 = v7962;

    // 0x18000ea59: push rdi
    *(uint8_t*)0x7fff001fefcf = t767;
    *(uint8_t*)0x7fff001fefce = t768;
    *(uint8_t*)0x7fff001fefcd = t769;
    *(uint8_t*)0x7fff001fefcc = t770;
    *(uint8_t*)0x7fff001fefcb = t771;
    *(uint8_t*)0x7fff001fefca = t772;
    *(uint8_t*)0x7fff001fefc9 = t773;
    *(uint64_t*)0x7fff001fefc8 = v7920;

    // 0x18000ea5a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t774;
    *(uint8_t*)0x7fff001fefc6 = t775;
    *(uint8_t*)0x7fff001fefc5 = t776;
    *(uint8_t*)0x7fff001fefc4 = t777;
    *(uint8_t*)0x7fff001fefc3 = t778;
    *(uint8_t*)0x7fff001fefc2 = t779;
    *(uint8_t*)0x7fff001fefc1 = t780;
    *(uint64_t*)0x7fff001fefc0 = v7976;

    // 0x18000ea5b: push rbx
    *(uint8_t*)0x7fff001fefbf = t781;
    *(uint8_t*)0x7fff001fefbe = t782;
    *(uint8_t*)0x7fff001fefbd = t783;
    *(uint8_t*)0x7fff001fefbc = t784;
    *(uint8_t*)0x7fff001fefbb = t785;
    *(uint8_t*)0x7fff001fefba = t786;
    *(uint8_t*)0x7fff001fefb9 = t787;
    *(uint64_t*)0x7fff001fefb8 = v7954;

    // 0x18000ead4: cmp r15, r13
    *(bytes<0>*)<sym> = v8175;

    // 0x18000eb1f: test r11, r11
    *(bytes<0>*)<sym> = v8194;

    // 0x18000eb22: mov byte ptr [rsp + 0x2f], r8b
    *(uint8_t*)0x7fff001fefaf = t788;
    *(uint8_t*)0x7fff001fefaf = t788;

    // 0x18000eb6c: mov qword ptr [rsp + 0x30], r10
    *(uint8_t*)0x7fff001fefb7 = t789;
    *(uint8_t*)0x7fff001fefb6 = t790;
    *(uint8_t*)0x7fff001fefb5 = t791;
    *(uint8_t*)0x7fff001fefb4 = t792;
    *(uint8_t*)0x7fff001fefb3 = t793;
    *(uint8_t*)0x7fff001fefb2 = t794;
    *(uint8_t*)0x7fff001fefb1 = t795;
    *(uint64_t*)0x7fff001fefb0 = v8102;

    // 0x18000eb92: call r8
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0xeb;
    *(uint64_t*)0x7fff001fef78 = 0x18000eb95;

    // 0xc051baa87e8a4a21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0xc051baa87e8a4a23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0xc051baa87e8a4a25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xc051baa87e8a4a27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xc051baa87e8a4a29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xc051baa87e8a4a2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xc051baa87e8a4a2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xc051baa87e8a4a2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xc051baa87e8a4a31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xc051baa87e8a4a33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xc051baa87e8a4a35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xc051baa87e8a4a37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xc051baa87e8a4a39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xc051baa87e8a4a3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xc051baa87e8a4a3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0xc051baa87e8a4a3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xc051baa87e8a4a41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xc051baa87e8a4a43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xc051baa87e8a4a45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xc051baa87e8a4a47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0xc051baa87e8a4a49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xc051baa87e8a4a4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0xc051baa87e8a4a4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0xc051baa87e8a4a4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0xc051baa87e8a4a51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0xc051baa87e8a4a53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0xc051baa87e8a4a55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0xc051baa87e8a4a57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0xc051baa87e8a4a59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0xc051baa87e8a4a5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0xc051baa87e8a4a5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0xc051baa87e8a4a5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0xc051baa87e8a4a61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0xc051baa87e8a4a63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0xc051baa87e8a4a65: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0xc051baa87e8a4a67: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0xc051baa87e8a4a69: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xc051baa87e8a4a6b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xc051baa87e8a4a6d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xc051baa87e8a4a6f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xc051baa87e8a4a71: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xc051baa87e8a4a73: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0xc051baa87e8a4a75: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;
```
