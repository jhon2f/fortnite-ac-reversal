# Devirtualized pseudocode — chain driver_14042bf8b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042bf8b` |
| seed | `0xef97a08167be5cf8` |
| insns_emulated | `4000` |
| expected_insns | `967` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d1c9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 914 |
| raw mem_writes | 7058 |
| stmts after lifting | 7972 |
| constant-only writes before fold | 7013 |
| constant-only writes after fold  | 7013 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 6421 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d1cb
```

## CSE common sub-expressions

```
    t1 = (v3252 * v3237)
    t2 = (v3260 ^ v3258)
    t3 = (v3264 * v3258)
    t4 = (v3275 >> 0x3c)
    t5 = (v3284 >> 0x20)
    t6 = (v3286 >> (zext<64>(extract<7:0>(v3277)) & 0x3f))
    t7 = (v3293 ^ v3271)
    t8 = (v3307 * v3258)
    t9 = (v3320 ^ v3318)
   t10 = (v3322 * v3318)
   t11 = (v3333 >> 0x3c)
   t12 = (v3342 >> 0x20)
   t13 = (v3344 >> (zext<64>(extract<7:0>(v3335)) & 0x3f))
   t14 = (v3351 ^ v3329)
   t15 = (v3358 * v3318)
   t16 = (v3365 ^ v3314)
   t17 = (v3376 ^ v3369)
   t18 = (v3409 ^ v3396)
   t19 = (v3411 * v3396)
   t20 = (v3422 >> 0x3c)
   t21 = (v3431 >> 0x20)
   t22 = (v3433 >> (zext<64>(extract<7:0>(v3424)) & 0x3f))
   t23 = (v3440 ^ v3418)
   t24 = (v3447 * v3396)
   t25 = (v3454 ^ v3314)
   t26 = (v3478 ^ v3476)
   t27 = (v3480 * v3476)
   t28 = (v3491 >> 0x3c)
   t29 = (v3500 >> 0x20)
   t30 = (v3502 >> (zext<64>(extract<7:0>(v3493)) & 0x3f))
   t31 = (v3516 ^ v3458)
   t32 = (v3509 ^ v3487)
   t33 = (v3536 * v3476)
   t34 = (v3543 ^ v3314)
   t35 = (v3554 ^ v3547)
   t36 = concat(0x0, ((v3568 == 1) ? 0x1 : 0x0))
   t37 = (v3930 ^ v3928)
   t38 = (v3932 * v3928)
   t39 = (v3943 >> 0x3c)
   t40 = (v3952 >> 0x20)
   t41 = (v3954 >> (zext<64>(extract<7:0>(v3945)) & 0x3f))
   t42 = (v3961 ^ v3939)
   t43 = (v3977 ^ v3975)
   t44 = (v3981 * v3975)
   t45 = (v3992 >> 0x3c)
   t46 = (v4001 >> 0x20)
   t47 = (v4003 >> (zext<64>(extract<7:0>(v3994)) & 0x3f))
   t48 = (v3968 * v3928)
   t49 = (v4010 ^ v3988)
   t50 = (v4021 * v3975)
   t51 = (v4017 ^ v4028)
   t52 = (v4041 ^ v4039)
   t53 = (v4054 * v4039)
   t54 = (v4065 >> 0x3c)
   t55 = (v4074 >> 0x20)
   t56 = (v4076 >> (zext<64>(extract<7:0>(v4067)) & 0x3f))
   t57 = (v4090 ^ v4032)
   t58 = (v4083 ^ v4061)
   t59 = (v4099 * v4039)
   t60 = (v4106 ^ v4028)
   t61 = (v4117 ^ v4110)
   t62 = (v4119 | v4092)
   t63 = (v4135 ^ v4133)
   t64 = (v4137 * v4133)
   t65 = (v4148 >> 0x3c)
   t66 = (v4157 >> 0x20)
   t67 = (v4159 >> (zext<64>(extract<7:0>(v4150)) & 0x3f))
   t68 = (v4166 ^ v4144)
   t69 = (v4173 * v4133)
   t70 = (v4180 ^ v4028)
   t71 = (v4191 ^ v4184)
   t72 = (v4193 | v4126)
   t73 = concat(0x0, ((v4216 == 1) ? 0x1 : 0x0))
   t74 = (v4222 | v3378)
   t75 = zext<?>(v4242)
   t76 = (v3563 | v4224)
   t77 = concat(0x0, ((v4364 == 0) ? 0x1 : 0x0))
   t78 = concat(0x0, (((v4364 == 0) ? 0x1 : 0x0) & 0x96))
   t79 = zext<?>(v4383)
   t80 = (v4384 | v4337)
   t81 = (v4404 * v4386)
   t82 = (v4410 + v4406)
   t83 = (v5299 ^ v5295)
   t84 = (v5301 * v5295)
   t85 = (v5312 >> 0x3c)
   t86 = (v5321 >> 0x20)
   t87 = (v5323 >> (zext<64>(extract<7:0>(v5314)) & 0x3f))
   t88 = (v5330 ^ v5308)
   t89 = (v5346 ^ v5344)
   t90 = (v5350 * v5344)
   t91 = (v5361 >> 0x3c)
   t92 = (v5370 >> 0x20)
   t93 = (v5372 >> (zext<64>(extract<7:0>(v5363)) & 0x3f))
   t94 = (v5337 * v5295)
   t95 = (v5379 ^ v5357)
   t96 = (v5390 * v5344)
   t97 = (v5386 ^ v5397)
   t98 = (v5410 ^ v5408)
   t99 = (v5412 * v5408)
  t100 = (v5423 >> 0x3c)
  t101 = (v5432 >> 0x20)
  t102 = (v5434 >> (zext<64>(extract<7:0>(v5425)) & 0x3f))
  t103 = (v5448 + v5401)
  t104 = (v5441 ^ v5419)
  t105 = (v5458 * v5408)
  t106 = (v5465 ^ v5397)
  t107 = (v5476 ^ v5469)
  t108 = (v5487 ^ v5485)
  t109 = (v5489 * v5485)
  t110 = (v5500 >> 0x3c)
  t111 = (v5509 >> 0x20)
  t112 = (v5511 >> (zext<64>(extract<7:0>(v5502)) & 0x3f))
  t113 = (v5518 ^ v5496)
  t114 = (v5525 * v5485)
  t115 = (v5532 ^ v5397)
  t116 = (v5543 ^ v5536)
  t117 = (v5545 | v5478)
  t118 = concat(0x0, ((v5564 == 1) ? 0x1 : 0x0))
  t119 = (v5570 ^ v5568)
  t120 = (v5572 * v5568)
  t121 = (v5583 >> 0x3c)
  t122 = (v5592 >> 0x20)
  t123 = (v5594 >> (zext<64>(extract<7:0>(v5585)) & 0x3f))
  t124 = (v5601 ^ v5579)
  t125 = (v5608 * v5568)
  t126 = (v5615 ^ v5397)
  t127 = concat(0x0, ((v5641 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5645)
  t129 = (v5646 * v5450)
  t130 = (v5677 - v5653)
  t131 = concat(0x3db475cdfe2f, ((v5697 == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, (0x1 & ((v5697 == 1) ? 0x1 : 0x0)))
  t133 = zext<?>(v5709)
  t134 = zext<?>(v5714)
  t135 = (v5724 ^ v5722)
  t136 = (v5726 * v5722)
  t137 = (v5737 >> 0x3c)
  t138 = (v5746 >> 0x20)
  t139 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
  t140 = (v5755 ^ v5733)
  t141 = (v5762 * v5722)
  t142 = (v5769 ^ v3314)
  t143 = (v5687 + v5653)
  t144 = (v5799 - v5791)
  t145 = (v5809 + v5801)
  t146 = (v5811 * v5715)
  t147 = (v5819 + v5791)
  t148 = (v5913 - v5876)
  t149 = (v5927 - v5876)
  t150 = (v5929 - v5923)
  t151 = (v5945 + v5937)
  t152 = (v6019 + v5876)
  t153 = (v6029 - v5876)
  t154 = (v6031 - v5923)
  t155 = (v6055 - v6021)
  t156 = (v6077 + v6069)
  t157 = (v6021 + v4437)
  t158 = (v6103 + v6095)
  t159 = zext<?>(v6138)
  t160 = zext<?>(v6141)
  t161 = zext<?>(v6149)
  t162 = zext<?>(v6160)
  t163 = zext<?>(v6165)
  t164 = zext<?>(v6173)
  t165 = zext<?>(v6182)
  t166 = zext<?>(v6185)
  t167 = zext<?>(v6194)
  t168 = (v6202 >> 0x19)
  t169 = (v6211 >> 0x18)
  t170 = zext<?>(v6220)
  t171 = concat(0x0, ((v6237 == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, (((~(v6254) & ~(v6258)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v6277)
  t174 = zext<?>(v6288)
  t175 = zext<?>(v6293)
  t176 = zext<?>(v6301)
  t177 = zext<?>(v6310)
  t178 = zext<?>(v6319)
  t179 = (v6311 << 0x19)
  t180 = (v6195 | v6327)
  t181 = (v6341 >> 0x32)
  t182 = (v6350 >> 0x31)
  t183 = zext<?>(v6359)
  t184 = concat(0x0, ((v6379 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v6383)
  t186 = concat(0x0, ((v6400 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v6408)
  t188 = concat(0x0, (((~(v6425) & ~(v6429)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v6440)
  t190 = concat(0x0, ((v6447 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6451)
  t192 = zext<?>(v6459)
  t193 = zext<?>(v6467)
  t194 = zext<?>(v6475)
  t195 = zext<?>(v6484)
  t196 = (v6493 & v6334)
  t197 = zext<?>(v6502)
  t198 = (v6503 << 0x32)
  t199 = (v6495 | v6511)
  t200 = (v6527 & v6525)
  t201 = (v6529 + v6529)
  t202 = (v6136 + v6525)
  t203 = (v6546 - v6536)
  t204 = (v6556 >> 0x23)
  t205 = (v6136 >> 0x22)
  t206 = zext<?>(v6572)
  t207 = zext<?>(v6580)
  t208 = (v6589 * v6518)
  t209 = (v6518 - v6595)
  t210 = (v6595 + v6605)
  t211 = (v6591 - v6609)
  t212 = (v6628 * v5715)
  t213 = (v6640 - v6609)
  t214 = (v6642 - v6636)
  t215 = (v6609 + v6636)
  t216 = (v6662 + v6658)
  t217 = (v6605 + v6636)
  t218 = (v6678 + v6658)
  t219 = -(v6686)
  t220 = (v6720 & v6718)
  t221 = (v6544 & v6718)
  t222 = zext<?>(v6744)
  t223 = (v6548 - 0x1)
  t224 = (v6753 & v6718)
  t225 = concat(0x0, ((v6780 == 0) ? 0x1 : 0x0))
  t226 = zext<?>(v6792)
  t227 = zext<?>(v6801)
  t228 = zext<?>(v6804)
  t229 = zext<?>(v6815)
  t230 = zext<?>(v6831)
  t231 = (v6802 << 0x23)
  t232 = (v6840 | v6722)
  t233 = (v6722 - v6609)
  t234 = zext<?>(v6862)
  t235 = (v6863 << 0x23)
  t236 = (v6854 + v6871)
  t237 = (v6878 - v6636)
  t238 = (v6886 - v6694)
  t239 = (v6997 * v6999)
  t240 = (v7001 & v7005)
  t241 = (v7007 | v7014)
  t242 = (v7023 * v7016)
  t243 = (v7016 - v6999)
  t244 = (v7025 - v6999)
  t245 = (v7043 - v7039)
  t246 = (v7051 * v7059)
  t247 = (v7061 + v7039)
  t248 = (v6999 + v7065)
  t249 = -(v7065)
  t250 = (v7089 + v7073)
  t251 = (v7114 - v7112)
  t252 = (v7133 | v7059)
  t253 = (v7140 * v7116)
  t254 = (v7147 + v7112)
  t255 = (v7170 * v3237)
  t256 = (v7172 * v4386)
  t257 = (v7176 + v3262)
  t258 = (v7005 & v7317)
  t259 = (v7319 | v7014)
  t260 = (v7333 * v7326)
  t261 = (v7326 - v7317)
  t262 = (v7317 + v7347)
  t263 = (v7335 - v7351)
  t264 = (v6847 >> 0x2c)
  t265 = (v7359 * v7059)
  t266 = (v7384 - v7351)
  t267 = (v7351 + v7391)
  t268 = (v7347 + v7391)
  t269 = (v7395 - v7391)
  t270 = -(v7405)
  t271 = (v7403 + v7431)
  t272 = (v7413 - v7431)
  t273 = (v7421 - v7431)
  t274 = (v7502 - v7504)
  t275 = (v7514 + v7506)
  t276 = (v6006 - v7504)
  t277 = (v7544 + v7536)
  t278 = (v7504 + v4437)
  t279 = (v7570 + v7562)
  t280 = (v7627 * v7059)
  t281 = (v7621 - v7635)
  t282 = (v7647 + v7639)
  t283 = (v7639 - v7657)
  t284 = (v7669 + v7661)
  t285 = (v7691 + v7683)
  t286 = (v7713 + v7705)
  t287 = (v7727 + v7635)
  t288 = (v7735 + v7657)
  t289 = (v7775 + v7767)
  t290 = (v7777 + v6117)
  t291 = extract<63:56>(v2048)
  t292 = extract<55:48>(v2048)
  t293 = extract<47:40>(v2048)
  t294 = extract<39:32>(v2048)
  t295 = extract<31:24>(v2048)
  t296 = extract<23:16>(v2048)
  t297 = extract<15:8>(v2048)
  t298 = extract<63:56>(v2050)
  t299 = extract<55:48>(v2050)
  t300 = extract<47:40>(v2050)
  t301 = extract<39:32>(v2050)
  t302 = extract<31:24>(v2050)
  t303 = extract<23:16>(v2050)
  t304 = extract<15:8>(v2050)
  t305 = extract<63:56>(v2054)
  t306 = extract<55:48>(v2054)
  t307 = extract<47:40>(v2054)
  t308 = extract<39:32>(v2054)
  t309 = extract<31:24>(v2054)
  t310 = extract<23:16>(v2054)
  t311 = extract<15:8>(v2054)
  t312 = extract<63:56>(v2058)
  t313 = extract<55:48>(v2058)
  t314 = extract<47:40>(v2058)
  t315 = extract<39:32>(v2058)
  t316 = extract<31:24>(v2058)
  t317 = extract<23:16>(v2058)
  t318 = extract<15:8>(v2058)
  t319 = extract<63:56>(v2056)
  t320 = extract<55:48>(v2056)
  t321 = extract<47:40>(v2056)
  t322 = extract<39:32>(v2056)
  t323 = extract<31:24>(v2056)
  t324 = extract<23:16>(v2056)
  t325 = extract<15:8>(v2056)
  t326 = extract<63:56>(v2051)
  t327 = extract<55:48>(v2051)
  t328 = extract<47:40>(v2051)
  t329 = extract<39:32>(v2051)
  t330 = extract<31:24>(v2051)
  t331 = extract<23:16>(v2051)
  t332 = extract<15:8>(v2051)
  t333 = extract<63:56>(v2053)
  t334 = extract<55:48>(v2053)
  t335 = extract<47:40>(v2053)
  t336 = extract<39:32>(v2053)
  t337 = extract<31:24>(v2053)
  t338 = extract<23:16>(v2053)
  t339 = extract<15:8>(v2053)
  t340 = extract<63:56>(v2055)
  t341 = extract<55:48>(v2055)
  t342 = extract<47:40>(v2055)
  t343 = extract<39:32>(v2055)
  t344 = extract<31:24>(v2055)
  t345 = extract<23:16>(v2055)
  t346 = extract<15:8>(v2055)
  t347 = extract<63:56>(v2057)
  t348 = extract<55:48>(v2057)
  t349 = extract<47:40>(v2057)
  t350 = extract<39:32>(v2057)
  t351 = extract<31:24>(v2057)
  t352 = extract<23:16>(v2057)
  t353 = extract<15:8>(v2057)
  t354 = extract<63:56>(v2403)
  t355 = extract<55:48>(v2403)
  t356 = extract<47:40>(v2403)
  t357 = extract<39:32>(v2403)
  t358 = extract<31:24>(v2403)
  t359 = extract<23:16>(v2403)
  t360 = extract<15:8>(v2403)
  t361 = extract<63:56>(v2059)
  t362 = extract<55:48>(v2059)
  t363 = extract<47:40>(v2059)
  t364 = extract<39:32>(v2059)
  t365 = extract<31:24>(v2059)
  t366 = extract<23:16>(v2059)
  t367 = extract<15:8>(v2059)
  t368 = extract<63:56>(v2049)
  t369 = extract<55:48>(v2049)
  t370 = extract<47:40>(v2049)
  t371 = extract<39:32>(v2049)
  t372 = extract<31:24>(v2049)
  t373 = extract<23:16>(v2049)
  t374 = extract<15:8>(v2049)
  t375 = extract<63:56>(v3237)
  t376 = extract<55:48>(v3237)
  t377 = extract<47:40>(v3237)
  t378 = extract<39:32>(v3237)
  t379 = extract<31:24>(v3237)
  t380 = extract<23:16>(v3237)
  t381 = extract<15:8>(v3237)
  t382 = extract<63:56>(v3378)
  t383 = extract<55:48>(v3378)
  t384 = extract<47:40>(v3378)
  t385 = extract<39:32>(v3378)
  t386 = extract<31:24>(v3378)
  t387 = extract<23:16>(v3378)
  t388 = extract<15:8>(v3378)
  t389 = extract<63:56>(v3262)
  t390 = extract<55:48>(v3262)
  t391 = extract<47:40>(v3262)
  t392 = extract<39:32>(v3262)
  t393 = extract<31:24>(v3262)
  t394 = extract<23:16>(v3262)
  t395 = extract<15:8>(v3262)
  t396 = extract<63:56>(v3314)
  t397 = extract<55:48>(v3314)
  t398 = extract<47:40>(v3314)
  t399 = extract<39:32>(v3314)
  t400 = extract<31:24>(v3314)
  t401 = extract<23:16>(v3314)
  t402 = extract<15:8>(v3314)
  t403 = extract<63:56>(v3518)
  t404 = extract<55:48>(v3518)
  t405 = extract<47:40>(v3518)
  t406 = extract<39:32>(v3518)
  t407 = extract<31:24>(v3518)
  t408 = extract<23:16>(v3518)
  t409 = extract<15:8>(v3518)
  t410 = extract<63:56>(v3979)
  t411 = extract<55:48>(v3979)
  t412 = extract<47:40>(v3979)
  t413 = extract<39:32>(v3979)
  t414 = extract<31:24>(v3979)
  t415 = extract<23:16>(v3979)
  t416 = extract<15:8>(v3979)
  t417 = extract<63:56>(v4224)
  t418 = extract<55:48>(v4224)
  t419 = extract<47:40>(v4224)
  t420 = extract<39:32>(v4224)
  t421 = extract<31:24>(v4224)
  t422 = extract<23:16>(v4224)
  t423 = extract<15:8>(v4224)
  t424 = (extract<31:0>(v4220) | 0x1)
  t425 = (((v4364 == 0) ? 0x1 : 0x0) & 0x96)
  t426 = zext<?>(v4382)
  t427 = extract<63:56>(v4386)
  t428 = extract<55:48>(v4386)
  t429 = extract<47:40>(v4386)
  t430 = extract<39:32>(v4386)
  t431 = extract<31:24>(v4386)
  t432 = extract<23:16>(v4386)
  t433 = extract<15:8>(v4386)
  t434 = extract<63:56>(v4450)
  t435 = extract<55:48>(v4450)
  t436 = extract<47:40>(v4450)
  t437 = extract<39:32>(v4450)
  t438 = extract<31:24>(v4450)
  t439 = extract<23:16>(v4450)
  t440 = extract<15:8>(v4450)
  t441 = extract<63:56>(v4463)
  t442 = extract<55:48>(v4463)
  t443 = extract<47:40>(v4463)
  t444 = extract<39:32>(v4463)
  t445 = extract<31:24>(v4463)
  t446 = extract<23:16>(v4463)
  t447 = extract<15:8>(v4463)
  t448 = extract<63:56>(v4478)
  t449 = extract<55:48>(v4478)
  t450 = extract<47:40>(v4478)
  t451 = extract<39:32>(v4478)
  t452 = extract<31:24>(v4478)
  t453 = extract<23:16>(v4478)
  t454 = extract<15:8>(v4478)
  t455 = extract<63:56>(v4491)
  t456 = extract<55:48>(v4491)
  t457 = extract<47:40>(v4491)
  t458 = extract<39:32>(v4491)
  t459 = extract<31:24>(v4491)
  t460 = extract<23:16>(v4491)
  t461 = extract<15:8>(v4491)
  t462 = (v5619 - v5626)
  t463 = (extract<31:0>(v5643) & extract<31:0>(v5566))
  t464 = (0x1 & ((v5697 == 1) ? 0x1 : 0x0))
  t465 = zext<?>(v5708)
  t466 = (extract<31:0>(v5712) & v5709)
  t467 = extract<63:56>(v5773)
  t468 = extract<55:48>(v5773)
  t469 = extract<47:40>(v5773)
  t470 = extract<39:32>(v5773)
  t471 = extract<31:24>(v5773)
  t472 = extract<23:16>(v5773)
  t473 = extract<15:8>(v5773)
  t474 = extract<63:56>(v5715)
  t475 = extract<55:48>(v5715)
  t476 = extract<47:40>(v5715)
  t477 = extract<39:32>(v5715)
  t478 = extract<31:24>(v5714)
  t479 = extract<23:16>(v5714)
  t480 = extract<15:8>(v5714)
  t481 = extract<63:56>(v6117)
  t482 = extract<55:48>(v6117)
  t483 = extract<47:40>(v6117)
  t484 = extract<39:32>(v6117)
  t485 = extract<31:24>(v6117)
  t486 = extract<23:16>(v6117)
  t487 = extract<15:8>(v6117)
  t488 = extract<31:0>(v6136)
  t489 = (v6138 & 0x60be81)
  t490 = (v6141 + v6141)
  t491 = extract<31:0>((v6136 + v6158))
  t492 = (v6160 & 0x1ffffff)
  t493 = -(v6149)
  t494 = extract<31:0>((v6136 + v6174))
  t495 = (v6182 + 0x160be81)
  t496 = (v6185 & 0x1ffffff)
  t497 = (extract<31:0>(v6213) & 0x288531)
  t498 = (v6165 - 0x160be81)
  t499 = (v6194 - v6165)
  t500 = (extract<31:0>(v6204) + extract<31:0>(v6243))
  t501 = extract<31:0>((v6278 + v6286))
  t502 = (v6288 & 0x1ffffff)
  t503 = (v6288 - v6220)
  t504 = (v6301 - extract<31:0>(v6260))
  t505 = (0x1ffffff & v6310)
  t506 = (extract<31:0>(v6352) & 0x3d6a)
  t507 = (v6277 & 0x1ffffff)
  t508 = (extract<31:0>(v6381) & extract<31:0>(v6243))
  t509 = (v6293 - 0x144298)
  t510 = (extract<31:0>(v6406) | v6383)
  t511 = (v6319 - v6293)
  t512 = (v6220 + extract<31:0>(v6260))
  t513 = (extract<31:0>(v6449) & extract<31:0>(v6260))
  t514 = (v6451 | extract<31:0>(v6431))
  t515 = (v6459 | v6359)
  t516 = (v6408 + extract<31:0>(v6343))
  t517 = (v6475 - v6467)
  t518 = (v6484 + 0x3eb5)
  t519 = (extract<31:0>(v6565) & 0x17d8ccb2)
  t520 = (extract<31:0>(v6558) - v6572)
  t521 = extract<63:56>(v6609)
  t522 = extract<55:48>(v6609)
  t523 = extract<47:40>(v6609)
  t524 = extract<39:32>(v6609)
  t525 = extract<31:24>(v6609)
  t526 = extract<23:16>(v6609)
  t527 = extract<15:8>(v6609)
  t528 = (v6729 - v6525)
  t529 = (v6580 + zext<?>(v6738))
  t530 = (v6760 - v6718)
  t531 = (v6729 - v6722)
  t532 = (v6744 - zext<?>(v6786))
  t533 = extract<31:0>((0x1bec6659 + v6793))
  t534 = (v6792 + extract<31:0>(v6782))
  t535 = (v6801 | 0x7f)
  t536 = (v6760 - v6722)
  t537 = (v6804 - (v6815 + zext<?>(v6825)))
  t538 = (v6831 + 0x1bec66d8)
  t539 = extract<63:56>(v6956)
  t540 = extract<55:48>(v6956)
  t541 = extract<47:40>(v6956)
  t542 = extract<39:32>(v6956)
  t543 = extract<31:24>(v6956)
  t544 = extract<23:16>(v6956)
  t545 = extract<15:8>(v6956)
  t546 = extract<63:56>(v6946)
  t547 = extract<55:48>(v6946)
  t548 = extract<47:40>(v6946)
  t549 = extract<39:32>(v6946)
  t550 = extract<31:24>(v6946)
  t551 = extract<23:16>(v6946)
  t552 = extract<15:8>(v6946)
  t553 = extract<63:56>(v7093)
  t554 = extract<55:48>(v7093)
  t555 = extract<47:40>(v7093)
  t556 = extract<39:32>(v7093)
  t557 = extract<31:24>(v7093)
  t558 = extract<23:16>(v7093)
  t559 = extract<15:8>(v7093)
  t560 = extract<63:56>(v7151)
  t561 = extract<55:48>(v7151)
  t562 = extract<47:40>(v7151)
  t563 = extract<39:32>(v7151)
  t564 = extract<31:24>(v7151)
  t565 = extract<23:16>(v7151)
  t566 = extract<15:8>(v7151)
  t567 = extract<63:56>(v7180)
  t568 = extract<55:48>(v7180)
  t569 = extract<47:40>(v7180)
  t570 = extract<39:32>(v7180)
  t571 = extract<31:24>(v7180)
  t572 = extract<23:16>(v7180)
  t573 = extract<15:8>(v7180)
  t574 = extract<63:56>(v7483)
  t575 = extract<55:48>(v7483)
  t576 = extract<47:40>(v7483)
  t577 = extract<39:32>(v7483)
  t578 = extract<31:24>(v7483)
  t579 = extract<23:16>(v7483)
  t580 = extract<15:8>(v7483)
  t581 = extract<63:56>(v7586)
  t582 = extract<55:48>(v7586)
  t583 = extract<47:40>(v7586)
  t584 = extract<39:32>(v7586)
  t585 = extract<31:24>(v7586)
  t586 = extract<23:16>(v7586)
  t587 = extract<15:8>(v7586)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142be80ce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bc4cf7: mov rbp, rsp
    rbp = v2783;

    // 0x140bc4d01: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140bc4d10: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140bc4d18: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x140bc4d32: mov rsi, rdx
    rsi = v2839;

    // 0x140bc4d99: mov rdx, r11
    rdx = v2818;

    // 0x140bc4d9c: xor rdx, rax
    rdx = v2950;

    // 0x140bc4da3: mov rcx, rdx
    rcx = v2961;

    // 0x140bc4daa: mov rsi, rdx
    rsi = v2961;

    // 0x140bc4dc5: mov rdx, r11
    rdx = v2818;

    // 0x140bc4dc8: xor rdx, rax
    rdx = v3001;

    // 0x140bc4dcf: mov rcx, rdx
    rcx = v3012;

    // 0x140bc4dd6: mov rdi, rdx
    rdi = v3012;

    // 0x140bc4e01: mov rdi, r11
    rdi = v2818;

    // 0x140bc4e04: xor rdi, rax
    rdi = v3068;

    // 0x140bc4e0b: mov rcx, rdi
    rcx = v3079;

    // 0x140bc4e12: mov r9, rdi
    r9 = v3079;

    // 0x140bc4e3c: or rcx, rdx
    rcx = v3061;

    // 0x140bc4e4c: mov rdi, r11
    rdi = v2818;

    // 0x140bc4e4f: xor rdi, rdx
    rdi = v3162;

    // 0x140bc4e56: mov rcx, rdi
    rcx = v3173;

    // 0x140bc4e5d: mov r10, rdi
    r10 = v3173;

    // 0x140bc4e81: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140bc4e9e: imul rsi, rcx
    rsi = t1;

    // 0x140bc4eac: mov rdi, rsi
    rdi = v3254;

    // 0x140bc4eaf: mov r10, rsi
    r10 = v3254;

    // 0x140bc4eb2: xor rdi, rdx
    rdi = t2;

    // 0x140bc4eb5: imul rdi, rdx
    rdi = t3;

    // 0x140bc4eb9: mov rcx, rdi
    rcx = v3271;

    // 0x140bc4ebc: shr rcx, 0x3c
    rcx = t4;

    // 0x140bc4ec0: mov rsi, rdi
    rsi = v3271;

    // 0x140bc4ec3: shr rsi, 0x20
    rsi = t5;

    // 0x140bc4ec7: shr rsi, cl
    rsi = t6;

    // 0x140bc4ecd: xor rsi, rdi
    rsi = t7;

    // 0x140bc4ed0: imul rsi, rdx
    rsi = t8;

    // 0x140bc4ede: mov rdx, r10
    rdx = v3262;

    // 0x140bc4ee1: xor rdx, rax
    rdx = t9;

    // 0x140bc4ee4: imul rdx, rax
    rdx = t10;

    // 0x140bc4ee8: mov rcx, rdx
    rcx = v3329;

    // 0x140bc4eeb: shr rcx, 0x3c
    rcx = t11;

    // 0x140bc4eef: mov rdi, rdx
    rdi = v3329;

    // 0x140bc4ef2: shr rdi, 0x20
    rdi = t12;

    // 0x140bc4ef6: shr rdi, cl
    rdi = t13;

    // 0x140bc4ef9: xor rdi, rdx
    rdi = t14;

    // 0x140bc4efc: imul rdi, rax
    rdi = t15;

    // 0x140bc4f00: xor rdi, rsi
    rdi = t16;

    // 0x140bc4f0d: xor rax, rdi
    rax = t17;

    // 0x140bc4f25: mov rbx, r10
    rbx = v3262;

    // 0x140bc4f28: xor rbx, rdi
    rbx = t18;

    // 0x140bc4f2b: imul rbx, rdi
    rbx = t19;

    // 0x140bc4f2f: mov rcx, rbx
    rcx = v3418;

    // 0x140bc4f32: shr rcx, 0x3c
    rcx = t20;

    // 0x140bc4f36: mov rax, rbx
    rax = v3418;

    // 0x140bc4f39: shr rax, 0x20
    rax = t21;

    // 0x140bc4f3d: shr rax, cl
    rax = t22;

    // 0x140bc4f40: xor rax, rbx
    rax = t23;

    // 0x140bc4f43: imul rax, rdi
    rax = t24;

    // 0x140bc4f47: xor rax, rsi
    rax = t25;

    // 0x140bc4f58: mov rbx, r10
    rbx = v3262;

    // 0x140bc4f5b: xor rbx, rdi
    rbx = t26;

    // 0x140bc4f5e: imul rbx, rdi
    rbx = t27;

    // 0x140bc4f62: mov rcx, rbx
    rcx = v3487;

    // 0x140bc4f65: shr rcx, 0x3c
    rcx = t28;

    // 0x140bc4f69: mov r14, rbx
    r14 = v3487;

    // 0x140bc4f6c: shr r14, 0x20
    r14 = t29;

    // 0x140bc4f70: shr r14, cl
    r14 = t30;

    // 0x140bc4f7d: xor rcx, rax
    rcx = t31;

    // 0x140bc4f84: xor r14, rbx
    r14 = t32;

    // 0x140bc4f87: imul r14, rdi
    r14 = t33;

    // 0x140bc4f8b: xor r14, rsi
    r14 = t34;

    // 0x140bc4f9a: xor rsi, r14
    rsi = t35;

    // 0x140bc4f9d: sete al
    rax = t36;

    // 0x140bc4fae: mov r14, r11
    r14 = v2818;

    // 0x140bc4fb1: xor r14, rbx
    r14 = v3583;

    // 0x140bc4fb8: mov rcx, r14
    rcx = v3594;

    // 0x140bc4fbf: mov rax, r14
    rax = v3594;

    // 0x140bc4fda: mov r15, r11
    r15 = v2818;

    // 0x140bc4fdd: xor r15, r14
    r15 = v3634;

    // 0x140bc4fe4: mov rcx, r15
    rcx = v3645;

    // 0x140bc4feb: mov rbx, r15
    rbx = v3645;

    // 0x140bc5009: mov r15, r11
    r15 = v2818;

    // 0x140bc500c: xor r15, r14
    r15 = v3692;

    // 0x140bc5013: mov rcx, r15
    rcx = v3703;

    // 0x140bc501a: mov r10, r12
    r10 = v2673;

    // 0x140bc5021: mov r12, r15
    r12 = v3703;

    // 0x140bc5042: mov rdx, rax
    rdx = v3630;

    // 0x140bc5067: mov rax, qword ptr [rbp - 0x10]
    rax = v2937;

    // 0x140bc507e: mov r12, r11
    r12 = v2818;

    // 0x140bc5081: xor r12, r15
    r12 = v3827;

    // 0x140bc5088: mov rcx, r12
    rcx = v3838;

    // 0x140bc508f: mov r13, r12
    r13 = v3838;

    // 0x140bc50c5: mov rax, qword ptr [r10 + 0x88]
    rax = v2058;

    // 0x140bc50d6: mov r14, rax
    r14 = v3926;

    // 0x140bc50d9: xor r14, r12
    r14 = t37;

    // 0x140bc50dc: imul r14, r12
    r14 = t38;

    // 0x140bc50e0: mov rcx, r14
    rcx = v3939;

    // 0x140bc50e3: shr rcx, 0x3c
    rcx = t39;

    // 0x140bc50e7: mov r15, r14
    r15 = v3939;

    // 0x140bc50ea: shr r15, 0x20
    r15 = t40;

    // 0x140bc50ee: shr r15, cl
    r15 = t41;

    // 0x140bc50f1: xor r15, r14
    r15 = t42;

    // 0x140bc50fe: mov r14, rax
    r14 = v3926;

    // 0x140bc5101: mov r10, rax
    r10 = v3926;

    // 0x140bc5104: xor r14, r13
    r14 = t43;

    // 0x140bc5107: imul r14, r13
    r14 = t44;

    // 0x140bc510b: mov rcx, r14
    rcx = v3988;

    // 0x140bc510e: shr rcx, 0x3c
    rcx = t45;

    // 0x140bc5112: mov rax, r14
    rax = v3988;

    // 0x140bc5115: shr rax, 0x20
    rax = t46;

    // 0x140bc5119: shr rax, cl
    rax = t47;

    // 0x140bc511c: imul r15, r12
    r15 = t48;

    // 0x140bc5120: xor rax, r14
    rax = t49;

    // 0x140bc5123: imul rax, r13
    rax = t50;

    // 0x140bc5127: xor r15, rax
    r15 = t51;

    // 0x140bc5134: mov r12, r10
    r12 = v3979;

    // 0x140bc513b: xor r12, r14
    r12 = t52;

    // 0x140bc513e: imul r12, r14
    r12 = t53;

    // 0x140bc5142: mov rcx, r12
    rcx = v4061;

    // 0x140bc5145: shr rcx, 0x3c
    rcx = t54;

    // 0x140bc5149: mov r13, r12
    r13 = v4061;

    // 0x140bc514c: shr r13, 0x20
    r13 = t55;

    // 0x140bc5150: shr r13, cl
    r13 = t56;

    // 0x140bc515d: xor rcx, r15
    rcx = t57;

    // 0x140bc5160: xor r13, r12
    r13 = t58;

    // 0x140bc5163: imul r13, r14
    r13 = t59;

    // 0x140bc5167: xor r13, rax
    r13 = t60;

    // 0x140bc5174: xor r15, r13
    r15 = t61;

    // 0x140bc5177: or r15, rcx
    r15 = t62;

    // 0x140bc5184: mov r12, r10
    r12 = v3979;

    // 0x140bc5187: xor r12, r14
    r12 = t63;

    // 0x140bc518a: imul r12, r14
    r12 = t64;

    // 0x140bc518e: mov rcx, r12
    rcx = v4144;

    // 0x140bc5191: shr rcx, 0x3c
    rcx = t65;

    // 0x140bc5195: mov r13, r12
    r13 = v4144;

    // 0x140bc5198: shr r13, 0x20
    r13 = t66;

    // 0x140bc519c: shr r13, cl
    r13 = t67;

    // 0x140bc519f: xor r13, r12
    r13 = t68;

    // 0x140bc51a2: imul r13, r14
    r13 = t69;

    // 0x140bc51a6: xor r13, rax
    r13 = t70;

    // 0x140bc51b3: xor rax, r13
    rax = t71;

    // 0x140bc51b6: mov r10, qword ptr [rbp - 0x30]
    r10 = v2839;

    // 0x140bc51c0: or rax, r15
    rax = t72;

    // 0x140bc51c8: sete al
    rax = t73;

    // 0x140bc51cb: mov r15, qword ptr [rbp - 0x18]
    r15 = v3518;

    // 0x140bc51cf: or r15, qword ptr [rbp - 0x28]
    r15 = t74;

    // 0x140bc51d7: or eax, r9d
    rax = t75;

    // 0x140bc51eb: or rdx, rbx
    rdx = v4268;

    // 0x140bc51fc: or rdx, rcx
    rdx = v4281;

    // 0x140bc5206: or rdx, rax
    rdx = v4312;

    // 0x140bc5209: mov r14, rdx
    r14 = v4330;

    // 0x140bc5219: or rsi, r15
    rsi = t76;

    // 0x140bc521c: setne cl
    rcx = t77;

    // 0x140bc521f: or cl, dl
    rcx = t77;

    // 0x140bc5221: and cl, dil
    rcx = t78;

    // 0x140bc5224: movzx ecx, cl
    rcx = t79;

    // 0x140bc5227: or rcx, r14
    rcx = t80;

    // 0x140bc523b: imul rax, rcx
    rax = t81;

    // 0x140bc5249: add rcx, rax
    rcx = t82;

    // 0x140bc524c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x140bc525f: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x140bc5269: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x140bc5271: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x140bc5279: mov rcx, qword ptr [rdx + 0xa8]
    rcx = v2315;

    // 0x140bc5280: mov rax, qword ptr [rdx + 0x158]
    rax = v2059;

    // 0x140bc528e: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x140bc529c: mov rax, qword ptr [rdx + 0x198]
    rax = v2729;

    // 0x140bc52b1: mov rax, qword ptr [rbp - 0x40]
    rax = v2891;

    // 0x140bc52c5: mov rdx, r8
    rdx = v2820;

    // 0x140bc52cf: mov r10, rdi
    r10 = v4551;

    // 0x140bc52d9: mov rax, rcx
    rax = v4476;

    // 0x140bc52df: mov rdi, rsi
    rdi = v4517;

    // 0x140bc52ff: imul rsi, r10
    rsi = v4597;

    // 0x140bc536a: imul r14, r9
    r14 = v4736;

    // 0x140bc5374: imul rbx, qword ptr [rbp - 0x10]
    rbx = v4685;

    // 0x140bc5396: mov rdx, rax
    rdx = v4805;

    // 0x140bc539e: mov rax, r11
    rax = v2818;

    // 0x140bc53a4: mov r12, r11
    r12 = v2818;

    // 0x140bc53b9: mov rsi, r15
    rsi = v4853;

    // 0x140bc53c7: mov rcx, r9
    rcx = v4866;

    // 0x140bc53d5: add rcx, rbx
    rcx = v4879;

    // 0x140bc53d8: mov r14, rcx
    r14 = v4883;

    // 0x140bc53db: add rcx, rsi
    rcx = v4859;

    // 0x140bc53eb: add r8, r8
    r8 = v4903;

    // 0x140bc53f8: add rsi, rcx
    rsi = v4918;

    // 0x140bc53fb: mov r13, rsi
    r13 = v4920;

    // 0x140bc53fe: sub rsi, r8
    rsi = v4920;

    // 0x140bc5427: mov r10, qword ptr [rbp - 0x30]
    r10 = v2839;

    // 0x140bc5440: mov r11, qword ptr [rbp - 0x50]
    r11 = v4541;

    // 0x140bc5461: mov r12, rcx
    r12 = v4893;

    // 0x140bc546a: mov rdx, r8
    rdx = v5036;

    // 0x140bc54ad: mov rax, qword ptr [rbp - 0xa0]
    rax = v2805;

    // 0x140bc54c7: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5216;

    // 0x140bc54d9: mov r14, r11
    r14 = v5018;

    // 0x140bc5503: add r9, rdx
    r9 = v5279;

    // 0x140bc5510: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4463;

    // 0x140bc5514: mov rdx, rsi
    rdx = v5297;

    // 0x140bc5517: xor rdx, r8
    rdx = t83;

    // 0x140bc551a: imul rdx, r8
    rdx = t84;

    // 0x140bc551e: mov rcx, rdx
    rcx = v5308;

    // 0x140bc5521: shr rcx, 0x3c
    rcx = t85;

    // 0x140bc5525: mov rax, rdx
    rax = v5308;

    // 0x140bc5528: shr rax, 0x20
    rax = t86;

    // 0x140bc552c: shr rax, cl
    rax = t87;

    // 0x140bc552f: xor rax, rdx
    rax = t88;

    // 0x140bc553c: mov r11, rsi
    r11 = v5297;

    // 0x140bc553f: mov rdi, rsi
    rdi = v5297;

    // 0x140bc5542: xor r11, rdx
    r11 = t89;

    // 0x140bc5545: imul r11, rdx
    r11 = t90;

    // 0x140bc5549: mov rcx, r11
    rcx = v5357;

    // 0x140bc554c: shr rcx, 0x3c
    rcx = t91;

    // 0x140bc5550: mov rsi, r11
    rsi = v5357;

    // 0x140bc5553: shr rsi, 0x20
    rsi = t92;

    // 0x140bc5557: shr rsi, cl
    rsi = t93;

    // 0x140bc555a: imul rax, r8
    rax = t94;

    // 0x140bc555e: xor rsi, r11
    rsi = t95;

    // 0x140bc5561: imul rsi, rdx
    rsi = t96;

    // 0x140bc5565: xor rax, rsi
    rax = t97;

    // 0x140bc5572: mov r11, rdi
    r11 = v5348;

    // 0x140bc5575: xor r11, rdx
    r11 = t98;

    // 0x140bc5578: imul r11, rdx
    r11 = t99;

    // 0x140bc557c: mov rcx, r11
    rcx = v5419;

    // 0x140bc557f: shr rcx, 0x3c
    rcx = t100;

    // 0x140bc5583: mov rbx, r11
    rbx = v5419;

    // 0x140bc5586: shr rbx, 0x20
    rbx = t101;

    // 0x140bc558a: shr rbx, cl
    rbx = t102;

    // 0x140bc5597: add r8, rax
    r8 = t103;

    // 0x140bc559a: xor rbx, r11
    rbx = t104;

    // 0x140bc559d: imul rbx, rdx
    rbx = t105;

    // 0x140bc55a1: xor rbx, rsi
    rbx = t106;

    // 0x140bc55ae: xor rax, rbx
    rax = t107;

    // 0x140bc55bb: mov r11, rdi
    r11 = v5348;

    // 0x140bc55be: xor r11, rdx
    r11 = t108;

    // 0x140bc55c1: imul r11, rdx
    r11 = t109;

    // 0x140bc55c5: mov rcx, r11
    rcx = v5496;

    // 0x140bc55c8: shr rcx, 0x3c
    rcx = t110;

    // 0x140bc55cc: mov rbx, r11
    rbx = v5496;

    // 0x140bc55cf: shr rbx, 0x20
    rbx = t111;

    // 0x140bc55d3: shr rbx, cl
    rbx = t112;

    // 0x140bc55d6: xor rbx, r11
    rbx = t113;

    // 0x140bc55d9: imul rbx, rdx
    rbx = t114;

    // 0x140bc55dd: xor rbx, rsi
    rbx = t115;

    // 0x140bc55ea: xor rcx, rbx
    rcx = t116;

    // 0x140bc55ef: or rcx, rax
    rcx = t117;

    // 0x140bc55f2: sete bl
    rbx = t118;

    // 0x140bc55ff: mov rdx, rdi
    rdx = v5348;

    // 0x140bc5602: xor rdx, rax
    rdx = t119;

    // 0x140bc5605: imul rdx, rax
    rdx = t120;

    // 0x140bc5609: mov rcx, rdx
    rcx = v5579;

    // 0x140bc560c: shr rcx, 0x3c
    rcx = t121;

    // 0x140bc5610: mov r11, rdx
    r11 = v5579;

    // 0x140bc5613: shr r11, 0x20
    r11 = t122;

    // 0x140bc5617: shr r11, cl
    r11 = t123;

    // 0x140bc561a: xor r11, rdx
    r11 = t124;

    // 0x140bc561d: imul r11, rax
    r11 = t125;

    // 0x140bc5621: xor r11, rsi
    r11 = t126;

    // 0x140bc5633: sete al
    rax = t127;

    // 0x140bc5636: and eax, ebx
    rax = t128;

    // 0x140bc5638: imul rax, r8
    rax = t129;

    // 0x140bc563c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4551;

    // 0x140bc5654: sub r8, rax
    r8 = t130;

    // 0x140bc5657: imul r8, r14
    r8 = v5679;

    // 0x140bc5660: sete cl
    rcx = t131;

    // 0x140bc5663: and dl, cl
    rdx = t132;

    // 0x140bc5665: movzx ecx, dl
    rcx = t133;

    // 0x140bc5668: mov r14, qword ptr [rbp - 0x58]
    r14 = v3570;

    // 0x140bc566c: and r14d, ecx
    r14 = t134;

    // 0x140bc5679: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3262;

    // 0x140bc5680: xor rsi, rdx
    rsi = t135;

    // 0x140bc5683: imul rsi, rdx
    rsi = t136;

    // 0x140bc5687: mov rcx, rsi
    rcx = v5733;

    // 0x140bc568a: shr rcx, 0x3c
    rcx = t137;

    // 0x140bc568e: mov r10, rsi
    r10 = v5733;

    // 0x140bc5691: shr r10, 0x20
    r10 = t138;

    // 0x140bc5695: shr r10, cl
    r10 = t139;

    // 0x140bc5698: xor r10, rsi
    r10 = t140;

    // 0x140bc569b: imul r10, rdx
    r10 = t141;

    // 0x140bc569f: xor r10, qword ptr [rbp - 0x38]
    r10 = t142;

    // 0x140bc56a7: add r8, rax
    r8 = t143;

    // 0x140bc56aa: mov rcx, r10
    rcx = v5773;

    // 0x140bc56ad: sub rcx, r8
    rcx = t144;

    // 0x140bc56ba: add rax, rcx
    rax = t145;

    // 0x140bc56bd: imul rax, r14
    rax = t146;

    // 0x140bc56cf: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2818;

    // 0x140bc56d3: mov rsi, rdi
    rsi = v5836;

    // 0x140bc56d6: xor rsi, rdx
    rsi = v5834;

    // 0x140bc56dd: mov rcx, rsi
    rcx = v5847;

    // 0x140bc56e4: mov r10, rsi
    r10 = v5847;

    // 0x140bc56ee: add rax, r8
    rax = t147;

    // 0x140bc570d: sub rdx, rax
    rdx = t148;

    // 0x140bc5710: imul rdx, qword ptr [rbp - 0x28]
    rdx = v5915;

    // 0x140bc5715: mov rcx, r10
    rcx = v5895;

    // 0x140bc5718: sub rcx, rax
    rcx = t149;

    // 0x140bc571b: sub rcx, rdx
    rcx = t150;

    // 0x140bc5728: add rsi, rcx
    rsi = t151;

    // 0x140bc5735: mov r10, rdi
    r10 = v5836;

    // 0x140bc5738: xor r10, r8
    r10 = v5955;

    // 0x140bc573f: mov rcx, r10
    rcx = v5966;

    // 0x140bc5746: mov r12, r10
    r12 = v5966;

    // 0x140bc575e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3908;

    // 0x140bc5766: lea rcx, [rdx + rsi]
    rcx = v5923;

    // 0x140bc576a: add rcx, rax
    rcx = t152;

    // 0x140bc576d: mov r8, r12
    r8 = v6006;

    // 0x140bc5770: sub r8, rax
    r8 = t153;

    // 0x140bc5773: sub r8, rdx
    r8 = t154;

    // 0x140bc5776: sub r8, rsi
    r8 = v6039;

    // 0x140bc5783: sub rax, rcx
    rax = t155;

    // 0x140bc578b: sub r8, rax
    r8 = v6047;

    // 0x140bc5798: add rdx, r8
    rdx = t156;

    // 0x140bc579b: add rcx, qword ptr [rbp - 0x90]
    rcx = t157;

    // 0x140bc57a2: add rcx, rax
    rcx = v6087;

    // 0x140bc57af: add rax, rcx
    rax = t158;

    // 0x140bc57ba: add rax, rdx
    rax = v6105;

    // 0x140bc57c1: mov r11, qword ptr [rbp - 0x68]
    r11 = v3979;

    // 0x140bc57c5: mov eax, r11d
    rax = t159;

    // 0x140bc57c8: and eax, 0x60be81
    rax = t160;

    // 0x140bc57cd: add eax, eax
    rax = t161;

    // 0x140bc57d4: lea ebx, [r11 + rsi]
    rbx = t162;

    // 0x140bc57dd: and ebx, ecx
    rbx = t163;

    // 0x140bc57df: neg eax
    rax = t164;

    // 0x140bc57e1: lea edi, [r11 + rax]
    rdi = t165;

    // 0x140bc57e5: add edi, 0x160be81
    rdi = t166;

    // 0x140bc57eb: and edi, ecx
    rdi = t167;

    // 0x140bc57ed: mov r8, r11
    r8 = v6136;

    // 0x140bc57f0: shr r8, 0x19
    r8 = t168;

    // 0x140bc57f4: mov rdx, r11
    rdx = v6136;

    // 0x140bc57f7: shr rdx, 0x18
    rdx = t169;

    // 0x140bc57fb: and edx, 0x288531
    rdx = t170;

    // 0x140bc5806: setb r10b
    r10 = t171;

    // 0x140bc580e: seta sil
    rsi = t172;

    // 0x140bc5812: mov rax, qword ptr [rbp - 0xb8]
    rax = v4768;

    // 0x140bc5819: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5001;

    // 0x140bc5824: add r8d, r10d
    r8 = t173;

    // 0x140bc582d: lea r9d, [r8 + r15]
    r9 = t174;

    // 0x140bc5831: mov ebx, r9d
    rbx = t174;

    // 0x140bc5834: and ebx, ecx
    rbx = t175;

    // 0x140bc5836: sub r9d, edx
    r9 = t176;

    // 0x140bc5839: sub r9d, esi
    r9 = t177;

    // 0x140bc583c: and ecx, r9d
    rcx = t178;

    // 0x140bc583f: shl r9, 0x19
    r9 = t179;

    // 0x140bc5843: or rdi, r9
    rdi = t180;

    // 0x140bc5846: mov r9, r11
    r9 = v6136;

    // 0x140bc5849: shr r9, 0x32
    r9 = t181;

    // 0x140bc584d: mov r13, r11
    r13 = v6136;

    // 0x140bc5850: shr r13, 0x31
    r13 = t182;

    // 0x140bc5854: and r13d, 0x3d6a
    r13 = t183;

    // 0x140bc5864: sete al
    rax = t184;

    // 0x140bc5867: and eax, r10d
    rax = t185;

    // 0x140bc5870: setb r8b
    r8 = t186;

    // 0x140bc5874: or r8d, eax
    r8 = t187;

    // 0x140bc587b: seta al
    rax = t188;

    // 0x140bc5880: add edx, esi
    rdx = t189;

    // 0x140bc5882: sete cl
    rcx = t190;

    // 0x140bc5885: and ecx, esi
    rcx = t191;

    // 0x140bc5887: or ecx, eax
    rcx = t192;

    // 0x140bc5889: or ecx, r13d
    rcx = t193;

    // 0x140bc588c: add r8d, r9d
    r8 = t194;

    // 0x140bc588f: sub r8d, ecx
    r8 = t195;

    // 0x140bc589c: and r10, rdi
    r10 = t196;

    // 0x140bc589f: add r8d, 0x3eb5
    r8 = t197;

    // 0x140bc58a6: shl r8, 0x32
    r8 = t198;

    // 0x140bc58aa: or r10, r8
    r10 = t199;

    // 0x140bc58b7: mov rax, r11
    rax = v6136;

    // 0x140bc58ba: and rax, r8
    rax = t200;

    // 0x140bc58bd: add rax, rax
    rax = t201;

    // 0x140bc58c0: lea r9, [r11 + r8]
    r9 = t202;

    // 0x140bc58c4: mov r13, r9
    r13 = v6544;

    // 0x140bc58c7: sub r13, rax
    r13 = t203;

    // 0x140bc58ca: mov rcx, r11
    rcx = v6136;

    // 0x140bc58cd: shr rcx, 0x23
    rcx = t204;

    // 0x140bc58d1: shr r11, 0x22
    r11 = t205;

    // 0x140bc58d5: and r11d, 0x17d8ccb2
    r11 = t206;

    // 0x140bc58dc: sub ecx, r11d
    rcx = t207;

    // 0x140bc58e9: imul rax, r10
    rax = t208;

    // 0x140bc58ed: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4450;

    // 0x140bc58f1: sub r10, rdx
    r10 = t209;

    // 0x140bc58f4: imul r10, qword ptr [rbp - 0x10]
    r10 = v6597;

    // 0x140bc58f9: add rdx, r10
    rdx = t210;

    // 0x140bc5900: sub rax, rdx
    rax = t211;

    // 0x140bc5903: imul rax, r14
    rax = t212;

    // 0x140bc5907: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4478;

    // 0x140bc590e: sub rsi, rdx
    rsi = t213;

    // 0x140bc5911: sub rsi, rax
    rsi = t214;

    // 0x140bc5914: imul rsi, qword ptr [rbp - 0x28]
    rsi = v6650;

    // 0x140bc5919: add rdx, rax
    rdx = t215;

    // 0x140bc591c: add rdx, rsi
    rdx = t216;

    // 0x140bc591f: add r10, rax
    r10 = t217;

    // 0x140bc5922: add r10, rsi
    r10 = t218;

    // 0x140bc5925: mov r14, rsi
    r14 = v6658;

    // 0x140bc5928: neg r10
    r10 = t219;

    // 0x140bc592b: mov r11, r10
    r11 = v6696;

    // 0x140bc5933: add rdx, r11
    rdx = v6670;

    // 0x140bc5940: mov rsi, r13
    rsi = v6548;

    // 0x140bc5943: and rsi, rdi
    rsi = t220;

    // 0x140bc5946: and r9, rdi
    r9 = t221;

    // 0x140bc594c: adc ecx, 0
    rcx = t222;

    // 0x140bc594f: dec r13
    r13 = t223;

    // 0x140bc5952: and r13, rdi
    r13 = t224;

    // 0x140bc595b: setne r8b
    r8 = t225;

    // 0x140bc5962: sbb ecx, 0
    rcx = t226;

    // 0x140bc5965: lea ebx, [rcx + 0x1bec6659]
    rbx = t227;

    // 0x140bc596b: add ecx, r8d
    rcx = t228;

    // 0x140bc596e: mov edi, ebx
    rdi = t227;

    // 0x140bc5970: or edi, 0x7f
    rdi = t229;

    // 0x140bc5976: sbb ecx, edi
    rcx = t230;

    // 0x140bc5978: shl rbx, 0x23
    rbx = t231;

    // 0x140bc597c: or rbx, rsi
    rbx = t232;

    // 0x140bc597f: sub rsi, qword ptr [rbp - 0x20]
    rsi = t233;

    // 0x140bc5983: add ecx, 0x1bec66d8
    rcx = t234;

    // 0x140bc5989: shl rcx, 0x23
    rcx = t235;

    // 0x140bc598d: add rsi, rcx
    rsi = t236;

    // 0x140bc5990: sub rsi, rax
    rsi = t237;

    // 0x140bc5993: sub rsi, r14
    rsi = t238;

    // 0x140bc5996: sub rsi, r11
    rsi = v6894;

    // 0x140bc5999: sub r10, r11
    r10 = v6696;

    // 0x140bc599c: mov r8, qword ptr [rbp - 0x80]
    r8 = v4299;

    // 0x140bc59a4: add rdx, rsi
    rdx = v6710;

    // 0x140bc59a7: sub r10, rsi
    r10 = v6910;

    // 0x140bc59aa: mov r11, qword ptr [rbp - 0x88]
    r11 = v4250;

    // 0x140bc59b5: add r10, rdx
    r10 = v6924;

    // 0x140bc59b8: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x140bc59bc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6117;

    // 0x140bc59c8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4541;

    // 0x140bc59dc: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4463;

    // 0x140bc59e0: imul rdx, rdi
    rdx = t239;

    // 0x140bc59eb: and rdx, r9
    rdx = t240;

    // 0x140bc59f1: or rdx, rcx
    rdx = t241;

    // 0x140bc59fe: imul rsi, rdx
    rsi = t242;

    // 0x140bc5a02: sub rdx, rdi
    rdx = t243;

    // 0x140bc5a05: mov r14, qword ptr [rbp - 0x10]
    r14 = v5659;

    // 0x140bc5a09: imul rdx, r14
    rdx = v7029;

    // 0x140bc5a0d: sub rsi, rdi
    rsi = t244;

    // 0x140bc5a10: sub rsi, rdx
    rsi = t245;

    // 0x140bc5a13: mov r15, qword ptr [rbp - 0x58]
    r15 = v5715;

    // 0x140bc5a17: imul rsi, r15
    rsi = t246;

    // 0x140bc5a1b: add rsi, rdx
    rsi = t247;

    // 0x140bc5a1e: add rdi, rsi
    rdi = t248;

    // 0x140bc5a21: neg rsi
    rsi = t249;

    // 0x140bc5a24: imul rsi, qword ptr [rbp - 0xe8]
    rsi = v7081;

    // 0x140bc5a2c: add rsi, rdi
    rsi = t250;

    // 0x140bc5a33: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4504;

    // 0x140bc5a3a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3979;

    // 0x140bc5a3e: sub rdi, rsi
    rdi = t251;

    // 0x140bc5a41: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4312;

    // 0x140bc5a4b: or rdx, r11
    rdx = v7126;

    // 0x140bc5a4e: or rdx, r15
    rdx = t252;

    // 0x140bc5a51: imul rdx, rdi
    rdx = t253;

    // 0x140bc5a55: add rdx, rsi
    rdx = t254;

    // 0x140bc5a69: imul rdx, qword ptr [rbp - 0x118]
    rdx = t255;

    // 0x140bc5a71: imul rdx, qword ptr [rbp - 0xf0]
    rdx = t256;

    // 0x140bc5a79: add rdx, qword ptr [rbp - 0x98]
    rdx = t257;

    // 0x140bc5a8e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4634;

    // 0x140bc5a92: or rsi, r8
    rsi = v6918;

    // 0x140bc5a95: or rsi, rdx
    rsi = v7201;

    // 0x140bc5a98: mov r10, qword ptr [rbp - 0x48]
    r10 = v3908;

    // 0x140bc5a9c: or rsi, r10
    rsi = v7224;

    // 0x140bc5a9f: mov rdi, rsi
    rdi = v7226;

    // 0x140bc5aac: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2818;

    // 0x140bc5ab4: mov rax, qword ptr [rbp - 0xd0]
    rax = v5178;

    // 0x140bc5ac5: sub rdx, rsi
    rdx = v7257;

    // 0x140bc5acc: add rdx, rsi
    rdx = v7253;

    // 0x140bc5acf: add rdx, rax
    rdx = v7243;

    // 0x140bc5ad9: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4422;

    // 0x140bc5ae7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4491;

    // 0x140bc5aee: and r9, rsi
    r9 = t258;

    // 0x140bc5af1: or r9, rcx
    r9 = t259;

    // 0x140bc5afe: imul rdx, r9
    rdx = t260;

    // 0x140bc5b02: sub r9, rsi
    r9 = t261;

    // 0x140bc5b05: imul r9, r14
    r9 = v7339;

    // 0x140bc5b09: add rsi, r9
    rsi = t262;

    // 0x140bc5b0c: sub rdx, rsi
    rdx = t263;

    // 0x140bc5b0f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4541;

    // 0x140bc5b19: shr rbx, cl
    rbx = t264;

    // 0x140bc5b1c: imul rdx, r15
    rdx = t265;

    // 0x140bc5b20: sub rbx, rsi
    rbx = t266;

    // 0x140bc5b23: lea rcx, [rsi + rdx]
    rcx = t267;

    // 0x140bc5b27: add r9, rdx
    r9 = t268;

    // 0x140bc5b2a: sub rbx, rdx
    rbx = t269;

    // 0x140bc5b2d: neg r9
    r9 = t270;

    // 0x140bc5b30: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4281;

    // 0x140bc5b37: imul rdx, r9
    rdx = v7421;

    // 0x140bc5b3b: add rcx, rdx
    rcx = t271;

    // 0x140bc5b3e: sub rbx, rdx
    rbx = t272;

    // 0x140bc5b41: sub r9, rdx
    r9 = t273;

    // 0x140bc5b48: add rcx, rbx
    rcx = v7435;

    // 0x140bc5b4b: sub r9, rbx
    r9 = v7451;

    // 0x140bc5b52: add r9, rcx
    r9 = v7463;

    // 0x140bc5b5c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5895;

    // 0x140bc5b60: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5773;

    // 0x140bc5b64: sub rcx, rdx
    rcx = t274;

    // 0x140bc5b71: add rax, rcx
    rax = t275;

    // 0x140bc5b78: sub r12, rdx
    r12 = t276;

    // 0x140bc5b7b: sub r12, rax
    r12 = v7528;

    // 0x140bc5b88: add rcx, r12
    rcx = t277;

    // 0x140bc5b8b: add rdx, qword ptr [rbp - 0x90]
    rdx = t278;

    // 0x140bc5b92: add rdx, rax
    rdx = v7554;

    // 0x140bc5b9f: add rax, rdx
    rax = t279;

    // 0x140bc5ba6: mov r9, r11
    r9 = v6940;

    // 0x140bc5ba9: add rax, rcx
    rax = v7572;

    // 0x140bc5bbd: imul rax, r14
    rax = v7605;

    // 0x140bc5bd2: imul r11, r14
    r11 = v7613;

    // 0x140bc5be3: imul rcx, r15
    rcx = t280;

    // 0x140bc5be7: sub r11, rcx
    r11 = t281;

    // 0x140bc5bf4: add rdx, r11
    rdx = t282;

    // 0x140bc5bf7: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7649;

    // 0x140bc5bfc: sub r11, rdx
    r11 = t283;

    // 0x140bc5c09: add rsi, r11
    rsi = t284;

    // 0x140bc5c10: sub r11, rsi
    r11 = v7661;

    // 0x140bc5c1d: add rdi, r11
    rdi = t285;

    // 0x140bc5c24: sub r11, rdi
    r11 = v7683;

    // 0x140bc5c31: add r8, r11
    r8 = t286;

    // 0x140bc5c3f: add rax, rcx
    rax = t287;

    // 0x140bc5c42: add rax, rdx
    rax = t288;

    // 0x140bc5c45: add rax, rsi
    rax = v7743;

    // 0x140bc5c48: add rax, rdi
    rax = v7751;

    // 0x140bc5c4b: add rax, r8
    rax = v7759;

    // 0x140bc5c58: add rcx, rax
    rcx = t289;

    // 0x140bc5c5b: add rcx, qword ptr [rbp - 0x18]
    rcx = t290;

    // 0x140bc5c5f: mov r12, r13
    r12 = v6954;

    // 0x140bc5c69: pop rbp
    rbp = v2057;

    // 0x1403a3ad0: mov rsp, r12
    rsp = v7793;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6946;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7093;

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
    rsi = v7151;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7180;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7285;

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
    r10 = v7304;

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
    rdx = v7483;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a3ae0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t291;
    *(uint8_t*)0x7fff001fee4e = t292;
    *(uint8_t*)0x7fff001fee4d = t293;
    *(uint8_t*)0x7fff001fee4c = t294;
    *(uint8_t*)0x7fff001fee4b = t295;
    *(uint8_t*)0x7fff001fee4a = t296;
    *(uint8_t*)0x7fff001fee49 = t297;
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
    *(uint8_t*)0x7fff001fee77 = t298;
    *(uint8_t*)0x7fff001fee76 = t299;
    *(uint8_t*)0x7fff001fee75 = t300;
    *(uint8_t*)0x7fff001fee74 = t301;
    *(uint8_t*)0x7fff001fee73 = t302;
    *(uint8_t*)0x7fff001fee72 = t303;
    *(uint8_t*)0x7fff001fee71 = t304;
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
    *(uint8_t*)0x7fff001fee97 = t305;
    *(uint8_t*)0x7fff001fee96 = t306;
    *(uint8_t*)0x7fff001fee95 = t307;
    *(uint8_t*)0x7fff001fee94 = t308;
    *(uint8_t*)0x7fff001fee93 = t309;
    *(uint8_t*)0x7fff001fee92 = t310;
    *(uint8_t*)0x7fff001fee91 = t311;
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
    *(uint8_t*)0x7fff001feecf = t312;
    *(uint8_t*)0x7fff001feece = t313;
    *(uint8_t*)0x7fff001feecd = t314;
    *(uint8_t*)0x7fff001feecc = t315;
    *(uint8_t*)0x7fff001feecb = t316;
    *(uint8_t*)0x7fff001feeca = t317;
    *(uint8_t*)0x7fff001feec9 = t318;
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
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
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
    *(uint8_t*)0x7fff001fef2f = t326;
    *(uint8_t*)0x7fff001fef2e = t327;
    *(uint8_t*)0x7fff001fef2d = t328;
    *(uint8_t*)0x7fff001fef2c = t329;
    *(uint8_t*)0x7fff001fef2b = t330;
    *(uint8_t*)0x7fff001fef2a = t331;
    *(uint8_t*)0x7fff001fef29 = t332;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t333;
    *(uint8_t*)0x7fff001fef3e = t334;
    *(uint8_t*)0x7fff001fef3d = t335;
    *(uint8_t*)0x7fff001fef3c = t336;
    *(uint8_t*)0x7fff001fef3b = t337;
    *(uint8_t*)0x7fff001fef3a = t338;
    *(uint8_t*)0x7fff001fef39 = t339;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t340;
    *(uint8_t*)0x7fff001fef46 = t341;
    *(uint8_t*)0x7fff001fef45 = t342;
    *(uint8_t*)0x7fff001fef44 = t343;
    *(uint8_t*)0x7fff001fef43 = t344;
    *(uint8_t*)0x7fff001fef42 = t345;
    *(uint8_t*)0x7fff001fef41 = t346;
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
    *(uint8_t*)0x7fff001fef67 = t347;
    *(uint8_t*)0x7fff001fef66 = t348;
    *(uint8_t*)0x7fff001fef65 = t349;
    *(uint8_t*)0x7fff001fef64 = t350;
    *(uint8_t*)0x7fff001fef63 = t351;
    *(uint8_t*)0x7fff001fef62 = t352;
    *(uint8_t*)0x7fff001fef61 = t353;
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
    *(uint8_t*)0x7fff001fef97 = t354;
    *(uint8_t*)0x7fff001fef96 = t355;
    *(uint8_t*)0x7fff001fef95 = t356;
    *(uint8_t*)0x7fff001fef94 = t357;
    *(uint8_t*)0x7fff001fef93 = t358;
    *(uint8_t*)0x7fff001fef92 = t359;
    *(uint8_t*)0x7fff001fef91 = t360;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t361;
    *(uint8_t*)0x7fff001fef9e = t362;
    *(uint8_t*)0x7fff001fef9d = t363;
    *(uint8_t*)0x7fff001fef9c = t364;
    *(uint8_t*)0x7fff001fef9b = t365;
    *(uint8_t*)0x7fff001fef9a = t366;
    *(uint8_t*)0x7fff001fef99 = t367;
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
    *(uint8_t*)0x7fff001fefb7 = t368;
    *(uint8_t*)0x7fff001fefb6 = t369;
    *(uint8_t*)0x7fff001fefb5 = t370;
    *(uint8_t*)0x7fff001fefb4 = t371;
    *(uint8_t*)0x7fff001fefb3 = t372;
    *(uint8_t*)0x7fff001fefb2 = t373;
    *(uint8_t*)0x7fff001fefb1 = t374;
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

    // 0x14042bfa2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142be80df: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142be80ed: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142be8102: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xe4;
    *(uint8_t*)0x7fff001fefe6 = 0xd0;
    *(uint8_t*)0x7fff001fefe5 = 0xe9;
    *(uint8_t*)0x7fff001fefe4 = 0x7c;
    *(uint8_t*)0x7fff001fefe3 = 0xa4;
    *(uint8_t*)0x7fff001fefe2 = 0x29;
    *(uint8_t*)0x7fff001fefe1 = 0x56;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140bc4cf6: push rbp
    *(uint8_t*)0x7fff001fee37 = t347;
    *(uint8_t*)0x7fff001fee36 = t348;
    *(uint8_t*)0x7fff001fee35 = t349;
    *(uint8_t*)0x7fff001fee34 = t350;
    *(uint8_t*)0x7fff001fee33 = t351;
    *(uint8_t*)0x7fff001fee32 = t352;
    *(uint8_t*)0x7fff001fee31 = t353;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bc4d09: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x140bc4d2c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xff03cf14e27c287c;

    // 0x140bc4d35: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2839;

    // 0x140bc4d64: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2891;

    // 0x140bc4d72: cmp r8, rax
    *(bytes<0>*)<sym> = 0x782c26f111790d29;

    // 0x140bc4d85: cmp r8, rax
    *(bytes<0>*)<sym> = 0x13482d4e24236fa4;

    // 0x140bc4d8b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2937;

    // 0x140bc4e26: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x33;
    *(uint8_t*)0x7fff001fed5e = 0x8b;
    *(uint8_t*)0x7fff001fed5d = 0xf7;
    *(uint8_t*)0x7fff001fed5c = 0x10;
    *(uint8_t*)0x7fff001fed5b = 0xe5;
    *(uint8_t*)0x7fff001fed5a = 0x16;
    *(uint8_t*)0x7fff001fed59 = 0x71;
    *(uint64_t*)0x7fff001fed58 = v2997;

    // 0x140bc4e7e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc4e89: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t375;
    *(uint8_t*)0x7fff001fed1e = t376;
    *(uint8_t*)0x7fff001fed1d = t377;
    *(uint8_t*)0x7fff001fed1c = t378;
    *(uint8_t*)0x7fff001fed1b = t379;
    *(uint8_t*)0x7fff001fed1a = t380;
    *(uint8_t*)0x7fff001fed19 = t381;
    *(uint64_t*)0x7fff001fed18 = v3237;

    // 0x140bc4f10: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t382;
    *(uint8_t*)0x7fff001fee0e = t383;
    *(uint8_t*)0x7fff001fee0d = t384;
    *(uint8_t*)0x7fff001fee0c = t385;
    *(uint8_t*)0x7fff001fee0b = t386;
    *(uint8_t*)0x7fff001fee0a = t387;
    *(uint8_t*)0x7fff001fee09 = t388;
    *(uint64_t*)0x7fff001fee08 = v3378;

    // 0x140bc4f1e: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t389;
    *(uint8_t*)0x7fff001fed9e = t390;
    *(uint8_t*)0x7fff001fed9d = t391;
    *(uint8_t*)0x7fff001fed9c = t392;
    *(uint8_t*)0x7fff001fed9b = t393;
    *(uint8_t*)0x7fff001fed9a = t394;
    *(uint8_t*)0x7fff001fed99 = t395;
    *(uint64_t*)0x7fff001fed98 = v3262;

    // 0x140bc4f4a: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t396;
    *(uint8_t*)0x7fff001fedfe = t397;
    *(uint8_t*)0x7fff001fedfd = t398;
    *(uint8_t*)0x7fff001fedfc = t399;
    *(uint8_t*)0x7fff001fedfb = t400;
    *(uint8_t*)0x7fff001fedfa = t401;
    *(uint8_t*)0x7fff001fedf9 = t402;
    *(uint64_t*)0x7fff001fedf8 = v3314;

    // 0x140bc4f80: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t403;
    *(uint8_t*)0x7fff001fee1e = t404;
    *(uint8_t*)0x7fff001fee1d = t405;
    *(uint8_t*)0x7fff001fee1c = t406;
    *(uint8_t*)0x7fff001fee1b = t407;
    *(uint8_t*)0x7fff001fee1a = t408;
    *(uint8_t*)0x7fff001fee19 = t409;
    *(uint64_t*)0x7fff001fee18 = v3518;

    // 0x140bc4fa0: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3570;

    // 0x140bc501d: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140bc5045: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xdb;
    *(uint8_t*)0x7fff001fed76 = 0x21;
    *(uint8_t*)0x7fff001fed75 = 0xab;
    *(uint8_t*)0x7fff001fed74 = 0xbd;
    *(uint8_t*)0x7fff001fed73 = 0x2c;
    *(uint8_t*)0x7fff001fed72 = 0xf4;
    *(uint8_t*)0x7fff001fed71 = 0xa;
    *(uint64_t*)0x7fff001fed70 = v3630;

    // 0x140bc5060: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x96;

    // 0x140bc50b0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8fbbbae49ac61a3d;

    // 0x140bc50c1: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3908;

    // 0x140bc5137: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t410;
    *(uint8_t*)0x7fff001fedce = t411;
    *(uint8_t*)0x7fff001fedcd = t412;
    *(uint8_t*)0x7fff001fedcc = t413;
    *(uint8_t*)0x7fff001fedcb = t414;
    *(uint8_t*)0x7fff001fedca = t415;
    *(uint8_t*)0x7fff001fedc9 = t416;
    *(uint64_t*)0x7fff001fedc8 = v3979;

    // 0x140bc51d3: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t417;
    *(uint8_t*)0x7fff001fee1e = t418;
    *(uint8_t*)0x7fff001fee1d = t419;
    *(uint8_t*)0x7fff001fee1c = t420;
    *(uint8_t*)0x7fff001fee1b = t421;
    *(uint8_t*)0x7fff001fee1a = t422;
    *(uint8_t*)0x7fff001fee19 = t423;
    *(uint64_t*)0x7fff001fee18 = v4224;

    // 0x140bc51d7: or eax, r9d
    *(bytes<0>*)<sym> = t424;

    // 0x140bc51dd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4250;

    // 0x140bc51e7: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4268;

    // 0x140bc51ee: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4281;

    // 0x140bc51f8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4299;

    // 0x140bc51ff: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4312;

    // 0x140bc520c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4330;

    // 0x140bc5224: movzx ecx, cl
    *(bytes<0>*)<sym> = t425;
    *(bytes<0>*)<sym> = t426;

    // 0x140bc522a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t427;
    *(uint8_t*)0x7fff001fed46 = t428;
    *(uint8_t*)0x7fff001fed45 = t429;
    *(uint8_t*)0x7fff001fed44 = t430;
    *(uint8_t*)0x7fff001fed43 = t431;
    *(uint8_t*)0x7fff001fed42 = t432;
    *(uint8_t*)0x7fff001fed41 = t433;
    *(uint64_t*)0x7fff001fed40 = v4386;

    // 0x140bc5258: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4422;

    // 0x140bc5262: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x67;
    *(uint8_t*)0x7fff001feda6 = 0xfb;
    *(uint8_t*)0x7fff001feda5 = 0xb9;
    *(uint8_t*)0x7fff001feda4 = 0xa;
    *(uint8_t*)0x7fff001feda3 = 0xc6;
    *(uint8_t*)0x7fff001feda2 = 0x6f;
    *(uint8_t*)0x7fff001feda1 = 0x3;
    *(uint64_t*)0x7fff001feda0 = v4437;

    // 0x140bc526d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t434;
    *(uint8_t*)0x7fff001fee16 = t435;
    *(uint8_t*)0x7fff001fee15 = t436;
    *(uint8_t*)0x7fff001fee14 = t437;
    *(uint8_t*)0x7fff001fee13 = t438;
    *(uint8_t*)0x7fff001fee12 = t439;
    *(uint8_t*)0x7fff001fee11 = t440;
    *(uint64_t*)0x7fff001fee10 = v4450;

    // 0x140bc5275: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t441;
    *(uint8_t*)0x7fff001fedc6 = t442;
    *(uint8_t*)0x7fff001fedc5 = t443;
    *(uint8_t*)0x7fff001fedc4 = t444;
    *(uint8_t*)0x7fff001fedc3 = t445;
    *(uint8_t*)0x7fff001fedc2 = t446;
    *(uint8_t*)0x7fff001fedc1 = t447;
    *(uint64_t*)0x7fff001fedc0 = v4463;

    // 0x140bc5287: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t448;
    *(uint8_t*)0x7fff001fed6e = t449;
    *(uint8_t*)0x7fff001fed6d = t450;
    *(uint8_t*)0x7fff001fed6c = t451;
    *(uint8_t*)0x7fff001fed6b = t452;
    *(uint8_t*)0x7fff001fed6a = t453;
    *(uint8_t*)0x7fff001fed69 = t454;
    *(uint64_t*)0x7fff001fed68 = v4478;

    // 0x140bc5295: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t455;
    *(uint8_t*)0x7fff001fed36 = t456;
    *(uint8_t*)0x7fff001fed35 = t457;
    *(uint8_t*)0x7fff001fed34 = t458;
    *(uint8_t*)0x7fff001fed33 = t459;
    *(uint8_t*)0x7fff001fed32 = t460;
    *(uint8_t*)0x7fff001fed31 = t461;
    *(uint64_t*)0x7fff001fed30 = v4491;

    // 0x140bc52a3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x2e;
    *(uint8_t*)0x7fff001fed56 = 0x54;
    *(uint8_t*)0x7fff001fed55 = 0x14;
    *(uint8_t*)0x7fff001fed54 = 0xc0;
    *(uint8_t*)0x7fff001fed53 = 0x9b;
    *(uint8_t*)0x7fff001fed52 = 0xd1;
    *(uint8_t*)0x7fff001fed51 = 0xce;
    *(uint64_t*)0x7fff001fed50 = v4504;

    // 0x140bc52b5: mov qword ptr [rax + rsi], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2818;

    // 0x140bc52c8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x782c26f111790d2a;

    // 0x140bc52d2: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4551;

    // 0x140bc5312: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x13482d4e24236fa3;

    // 0x140bc5318: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4634;

    // 0x140bc5329: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xe4;
    *(uint8_t*)0x7fff001fede6 = 0xd0;
    *(uint8_t*)0x7fff001fede5 = 0xe9;
    *(uint8_t*)0x7fff001fede4 = 0x7c;
    *(uint8_t*)0x7fff001fede3 = 0xa4;
    *(uint8_t*)0x7fff001fede2 = 0x29;
    *(uint8_t*)0x7fff001fede1 = 0x56;
    *(uint64_t*)0x7fff001fede0 = v4541;

    // 0x140bc537c: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v4768;

    // 0x140bc53a7: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x140bc542f: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5001;

    // 0x140bc5473: cmp rbx, r14
    *(bytes<0>*)<sym> = v4879;

    // 0x140bc5479: cmp r8, r14
    *(bytes<0>*)<sym> = v5036;

    // 0x140bc548c: cmp r13, r12
    *(bytes<0>*)<sym> = v5054;

    // 0x140bc5494: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc54a6: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xb4;
    *(uint8_t*)0x7fff001fed66 = 0x73;
    *(uint8_t*)0x7fff001fed65 = 0xee;
    *(uint8_t*)0x7fff001fed64 = 0x7a;
    *(uint8_t*)0x7fff001fed63 = 0xc7;
    *(uint8_t*)0x7fff001fed62 = 0xc8;
    *(uint8_t*)0x7fff001fed61 = 0xba;
    *(uint64_t*)0x7fff001fed60 = v5178;

    // 0x140bc5630: cmp r11, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x140bc5636: and eax, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x140bc5646: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5659;

    // 0x140bc565b: cmp qword ptr [rbp - 0x18], 0
    *(bytes<0>*)<sym> = v4224;

    // 0x140bc5665: movzx ecx, dl
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x140bc566c: and r14d, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x140bc56a3: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t467;
    *(uint8_t*)0x7fff001fedfe = t468;
    *(uint8_t*)0x7fff001fedfd = t469;
    *(uint8_t*)0x7fff001fedfc = t470;
    *(uint8_t*)0x7fff001fedfb = t471;
    *(uint8_t*)0x7fff001fedfa = t472;
    *(uint8_t*)0x7fff001fedf9 = t473;
    *(uint64_t*)0x7fff001fedf8 = v5773;

    // 0x140bc56c1: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t474;
    *(uint8_t*)0x7fff001fedde = t475;
    *(uint8_t*)0x7fff001feddd = t476;
    *(uint8_t*)0x7fff001feddc = t477;
    *(uint8_t*)0x7fff001feddb = t478;
    *(uint8_t*)0x7fff001fedda = t479;
    *(uint8_t*)0x7fff001fedd9 = t480;
    *(uint64_t*)0x7fff001fedd8 = v5715;

    // 0x140bc56ff: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xf;
    *(uint8_t*)0x7fff001fee06 = 0x8c;
    *(uint8_t*)0x7fff001fee05 = 0xf7;
    *(uint8_t*)0x7fff001fee04 = 0x23;
    *(uint8_t*)0x7fff001fee03 = 0xb9;
    *(uint8_t*)0x7fff001fee02 = 0x77;
    *(uint8_t*)0x7fff001fee01 = 0x27;
    *(uint64_t*)0x7fff001fee00 = v5895;

    // 0x140bc57bd: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t481;
    *(uint8_t*)0x7fff001fee1e = t482;
    *(uint8_t*)0x7fff001fee1d = t483;
    *(uint8_t*)0x7fff001fee1c = t484;
    *(uint8_t*)0x7fff001fee1b = t485;
    *(uint8_t*)0x7fff001fee1a = t486;
    *(uint8_t*)0x7fff001fee19 = t487;
    *(uint64_t*)0x7fff001fee18 = v6117;

    // 0x140bc57c5: mov eax, r11d
    *(bytes<0>*)<sym> = t488;

    // 0x140bc57c8: and eax, 0x60be81
    *(bytes<0>*)<sym> = t489;

    // 0x140bc57cd: add eax, eax
    *(bytes<0>*)<sym> = t490;

    // 0x140bc57d4: lea ebx, [r11 + rsi]
    *(bytes<0>*)<sym> = t491;

    // 0x140bc57dd: and ebx, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x140bc57df: neg eax
    *(bytes<0>*)<sym> = t493;

    // 0x140bc57e1: lea edi, [r11 + rax]
    *(bytes<0>*)<sym> = t494;

    // 0x140bc57e5: add edi, 0x160be81
    *(bytes<0>*)<sym> = t495;

    // 0x140bc57eb: and edi, ecx
    *(bytes<0>*)<sym> = t496;

    // 0x140bc57fb: and edx, 0x288531
    *(bytes<0>*)<sym> = t497;

    // 0x140bc5804: cmp ebx, esi
    *(bytes<0>*)<sym> = t498;

    // 0x140bc580c: cmp edi, ebx
    *(bytes<0>*)<sym> = t499;

    // 0x140bc5820: mov qword ptr [rbx + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5287;

    // 0x140bc5824: add r8d, r10d
    *(bytes<0>*)<sym> = t500;

    // 0x140bc582d: lea r9d, [r8 + r15]
    *(bytes<0>*)<sym> = t501;

    // 0x140bc5834: and ebx, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x140bc5836: sub r9d, edx
    *(bytes<0>*)<sym> = t503;

    // 0x140bc5839: sub r9d, esi
    *(bytes<0>*)<sym> = t504;

    // 0x140bc583c: and ecx, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x140bc5854: and r13d, 0x3d6a
    *(bytes<0>*)<sym> = t506;

    // 0x140bc585d: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t507;

    // 0x140bc5867: and eax, r10d
    *(bytes<0>*)<sym> = t508;

    // 0x140bc586d: cmp ebx, r15d
    *(bytes<0>*)<sym> = t509;

    // 0x140bc5874: or r8d, eax
    *(bytes<0>*)<sym> = t510;

    // 0x140bc5879: cmp ecx, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x140bc5880: add edx, esi
    *(bytes<0>*)<sym> = t512;

    // 0x140bc5885: and ecx, esi
    *(bytes<0>*)<sym> = t513;

    // 0x140bc5887: or ecx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x140bc5889: or ecx, r13d
    *(bytes<0>*)<sym> = t515;

    // 0x140bc588c: add r8d, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x140bc588f: sub r8d, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x140bc589f: add r8d, 0x3eb5
    *(bytes<0>*)<sym> = t518;

    // 0x140bc58d5: and r11d, 0x17d8ccb2
    *(bytes<0>*)<sym> = t519;

    // 0x140bc58dc: sub ecx, r11d
    *(bytes<0>*)<sym> = t520;

    // 0x140bc58fc: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t521;
    *(uint8_t*)0x7fff001fee16 = t522;
    *(uint8_t*)0x7fff001fee15 = t523;
    *(uint8_t*)0x7fff001fee14 = t524;
    *(uint8_t*)0x7fff001fee13 = t525;
    *(uint8_t*)0x7fff001fee12 = t526;
    *(uint8_t*)0x7fff001fee11 = t527;
    *(uint64_t*)0x7fff001fee10 = v6609;

    // 0x140bc5949: cmp r9, r8
    *(bytes<0>*)<sym> = t528;

    // 0x140bc594c: adc ecx, 0
    *(bytes<0>*)<sym> = t529;

    // 0x140bc5958: cmp r13, rdi
    *(bytes<0>*)<sym> = t530;

    // 0x140bc595f: cmp r9, rsi
    *(bytes<0>*)<sym> = t531;

    // 0x140bc5962: sbb ecx, 0
    *(bytes<0>*)<sym> = t532;

    // 0x140bc5965: lea ebx, [rcx + 0x1bec6659]
    *(bytes<0>*)<sym> = t533;

    // 0x140bc596b: add ecx, r8d
    *(bytes<0>*)<sym> = t534;

    // 0x140bc5970: or edi, 0x7f
    *(bytes<0>*)<sym> = t535;

    // 0x140bc5973: cmp r13, rsi
    *(bytes<0>*)<sym> = t536;

    // 0x140bc5976: sbb ecx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x140bc5983: add ecx, 0x1bec66d8
    *(bytes<0>*)<sym> = t538;

    // 0x140bc59c0: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t539;
    *(uint8_t*)0x7fff001fee46 = t540;
    *(uint8_t*)0x7fff001fee45 = t541;
    *(uint8_t*)0x7fff001fee44 = t542;
    *(uint8_t*)0x7fff001fee43 = t543;
    *(uint8_t*)0x7fff001fee42 = t544;
    *(uint8_t*)0x7fff001fee41 = t545;
    *(uint64_t*)0x7fff001fee40 = v6956;

    // 0x140bc59c4: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t546;
    *(uint8_t*)0x7fff001fee4e = t547;
    *(uint8_t*)0x7fff001fee4d = t548;
    *(uint8_t*)0x7fff001fee4c = t549;
    *(uint8_t*)0x7fff001fee4b = t550;
    *(uint8_t*)0x7fff001fee4a = t551;
    *(uint8_t*)0x7fff001fee49 = t552;
    *(uint64_t*)0x7fff001fee48 = v6946;

    // 0x140bc5a2f: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t553;
    *(uint8_t*)0x7fff001fee76 = t554;
    *(uint8_t*)0x7fff001fee75 = t555;
    *(uint8_t*)0x7fff001fee74 = t556;
    *(uint8_t*)0x7fff001fee73 = t557;
    *(uint8_t*)0x7fff001fee72 = t558;
    *(uint8_t*)0x7fff001fee71 = t559;
    *(uint64_t*)0x7fff001fee70 = v7093;

    // 0x140bc5a58: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t560;
    *(uint8_t*)0x7fff001feece = t561;
    *(uint8_t*)0x7fff001feecd = t562;
    *(uint8_t*)0x7fff001feecc = t563;
    *(uint8_t*)0x7fff001feecb = t564;
    *(uint8_t*)0x7fff001feeca = t565;
    *(uint8_t*)0x7fff001feec9 = t566;
    *(uint64_t*)0x7fff001feec8 = v7151;

    // 0x140bc5a80: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t567;
    *(uint8_t*)0x7fff001fef2e = t568;
    *(uint8_t*)0x7fff001fef2d = t569;
    *(uint8_t*)0x7fff001fef2c = t570;
    *(uint8_t*)0x7fff001fef2b = t571;
    *(uint8_t*)0x7fff001fef2a = t572;
    *(uint8_t*)0x7fff001fef29 = t573;
    *(uint64_t*)0x7fff001fef28 = v7180;

    // 0x140bc5ad2: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v7285;

    // 0x140bc5ae0: mov qword ptr [r13 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7304;

    // 0x140bc5b55: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t574;
    *(uint8_t*)0x7fff001fefb6 = t575;
    *(uint8_t*)0x7fff001fefb5 = t576;
    *(uint8_t*)0x7fff001fefb4 = t577;
    *(uint8_t*)0x7fff001fefb3 = t578;
    *(uint8_t*)0x7fff001fefb2 = t579;
    *(uint8_t*)0x7fff001fefb1 = t580;
    *(uint64_t*)0x7fff001fefb0 = v7483;

    // 0x140bc5bac: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t581;
    *(uint8_t*)0x7fff001fefde = t582;
    *(uint8_t*)0x7fff001fefdd = t583;
    *(uint8_t*)0x7fff001fefdc = t584;
    *(uint8_t*)0x7fff001fefdb = t585;
    *(uint8_t*)0x7fff001fefda = t586;
    *(uint8_t*)0x7fff001fefd9 = t587;
    *(uint64_t*)0x7fff001fefd8 = v7586;

    // 0x1403a3ad3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x1403a3ad8;

    // 0x1403a3ae0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x1403a3ae4;

    // 0xb473ee7ac7c8d1c9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0x94;
```
