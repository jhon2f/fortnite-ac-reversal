# Devirtualized pseudocode — chain bdll_1803ebaf2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ebaf2` |
| seed | `0xb2f3f7ee27f175b5` |
| insns_emulated | `4000` |
| expected_insns | `1000` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe73c9cd05d10534` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 994 |
| raw mem_writes | 7099 |
| stmts after lifting | 8093 |
| constant-only writes before fold | 6856 |
| constant-only writes after fold  | 6856 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 6328 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xfa6609449faf880c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x360eafe3aeb92b01
   r13 = 0x29f7c3
   rsp = 0x7fff001fef98
   rip = 0xfe73c9cd05d10536
```

## CSE common sub-expressions

```
    t1 = (v2980 ^ v2978)
    t2 = (v2982 * v2978)
    t3 = (v2993 >> 0x3c)
    t4 = (v3002 >> 0x20)
    t5 = (v3004 >> (zext<64>(extract<7:0>(v2995)) & 0x3f))
    t6 = (v3011 ^ v2989)
    t7 = (v3034 * v2978)
    t8 = (v3047 ^ v3045)
    t9 = (v3051 * v3045)
   t10 = (v3062 >> 0x3c)
   t11 = (v3071 >> 0x20)
   t12 = (v3073 >> (zext<64>(extract<7:0>(v3064)) & 0x3f))
   t13 = (v3080 ^ v3058)
   t14 = (v3087 * v3045)
   t15 = (v3041 ^ v3094)
   t16 = (v2860 ^ v3105)
   t17 = (v3118 * v3105)
   t18 = (v3129 >> 0x3c)
   t19 = (v3138 >> 0x20)
   t20 = (v3140 >> (zext<64>(extract<7:0>(v3131)) & 0x3f))
   t21 = (v3154 ^ v3098)
   t22 = (v3147 ^ v3125)
   t23 = (v3176 * v3105)
   t24 = (v3183 ^ v3094)
   t25 = (v3196 ^ v3194)
   t26 = (v3198 * v3194)
   t27 = (v3209 >> 0x3c)
   t28 = (v3218 >> 0x20)
   t29 = (v3220 >> (zext<64>(extract<7:0>(v3211)) & 0x3f))
   t30 = (v3234 ^ v3187)
   t31 = (v3227 ^ v3205)
   t32 = (v3256 * v3194)
   t33 = (v3263 ^ v3094)
   t34 = (v3283 ^ v3267)
   t35 = concat(0x0, ((v3297 == 1) ? 0x1 : 0x0))
   t36 = (v3316 ^ v3314)
   t37 = (v3320 * v3314)
   t38 = (v3331 >> 0x3c)
   t39 = (v3340 >> 0x20)
   t40 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
   t41 = (v3349 ^ v3327)
   t42 = (v3356 * v3314)
   t43 = (v3369 ^ v3367)
   t44 = (v3373 * v3367)
   t45 = (v3384 >> 0x3c)
   t46 = (v3395 >> 0x20)
   t47 = (v3397 >> (zext<64>(extract<7:0>(v3386)) & 0x3f))
   t48 = (v3404 ^ v3380)
   t49 = (v3411 * v3367)
   t50 = (v3363 ^ v3418)
   t51 = (v3429 ^ v3422)
   t52 = (v3453 ^ v3451)
   t53 = (v3466 * v3451)
   t54 = (v3477 >> 0x3c)
   t55 = (v3486 >> 0x20)
   t56 = (v3488 >> (zext<64>(extract<7:0>(v3479)) & 0x3f))
   t57 = (v3495 ^ v3473)
   t58 = (v3502 * v3451)
   t59 = (v3509 ^ v3418)
   t60 = (v3522 ^ v3520)
   t61 = (v3524 * v3520)
   t62 = (v3535 >> 0x3c)
   t63 = (v3544 >> 0x20)
   t64 = (v3546 >> (zext<64>(extract<7:0>(v3537)) & 0x3f))
   t65 = (v3560 ^ v3513)
   t66 = (v3553 ^ v3531)
   t67 = (v3580 * v3520)
   t68 = (v3587 ^ v3418)
   t69 = (v3598 ^ v3591)
   t70 = (v3562 | v3438)
   t71 = (v3618 | v3600)
   t72 = concat(0x0, ((v3637 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v3652)
   t74 = (v3292 | v3163)
   t75 = (v3669 | v3243)
   t76 = zext<?>(v3684)
   t77 = concat(0x0, ((v3681 == 0) ? 0x1 : 0x0))
   t78 = zext<?>(v3711)
   t79 = zext<?>(v3719)
   t80 = (v3740 * v3738)
   t81 = (v3742 + v2234)
   t82 = (v3960 - v3867)
   t83 = (v3970 + v3962)
   t84 = (v3972 - v3953)
   t85 = (v3988 >> 0x2a)
   t86 = (v4059 & v4016)
   t87 = zext<?>(v4076)
   t88 = zext<?>(v4093)
   t89 = (v4040 + 0x1000)
   t90 = (v4110 & v4016)
   t91 = zext<?>(v4135)
   t92 = (v4155 * v4027)
   t93 = (v4178 >> 0x2a)
   t94 = zext<?>(v4187)
   t95 = zext<?>(v4209)
   t96 = zext<?>(v4217)
   t97 = (v4225 & v4016)
   t98 = (v4234 & v4016)
   t99 = (v4102 << 0x2a)
  t100 = (v4282 | v4061)
  t101 = zext<?>(v4311)
  t102 = zext<?>(v4319)
  t103 = (v4329 ^ v4327)
  t104 = (v4331 * v4327)
  t105 = (v4342 >> 0x3c)
  t106 = (v4351 >> 0x20)
  t107 = (v4353 >> (zext<64>(extract<7:0>(v4344)) & 0x3f))
  t108 = concat(extract<63:8>(v4367), (extract<7:0>(v4319) & extract<7:0>(v4217)))
  t109 = concat(extract<63:8>(v4367), ((extract<7:0>(v4319) & extract<7:0>(v4217)) ^ extract<7:0>(v4217)))
  t110 = (v4360 ^ v4338)
  t111 = (v4383 * v4327)
  t112 = (v4396 ^ v4394)
  t113 = (v4398 * v4394)
  t114 = (v4409 >> 0x3c)
  t115 = (v4418 >> 0x20)
  t116 = (v4420 >> (zext<64>(extract<7:0>(v4411)) & 0x3f))
  t117 = (v4427 ^ v4405)
  t118 = (v4434 * v4394)
  t119 = (v4441 ^ v4390)
  t120 = (v4454 ^ v4452)
  t121 = (v4456 * v4452)
  t122 = (v4467 >> 0x3c)
  t123 = (v4476 >> 0x20)
  t124 = (v4478 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
  t125 = (v4492 ^ v4445)
  t126 = (v4485 ^ v4463)
  t127 = (v4501 * v4452)
  t128 = (v4508 ^ v4390)
  t129 = (v4289 ^ v4519)
  t130 = (v4521 * v4519)
  t131 = (v4532 >> 0x3c)
  t132 = (v4541 >> 0x20)
  t133 = (v4543 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
  t134 = (v4557 ^ v4512)
  t135 = (v4559 | v4494)
  t136 = (v4550 ^ v4528)
  t137 = (v4573 * v4519)
  t138 = (v4580 ^ v4390)
  t139 = (v4591 ^ v4584)
  t140 = (v4593 | v4566)
  t141 = concat(extract<63:8>(v4600), ((v4605 == 0) ? 0x1 : 0x0))
  t142 = (v3962 + v4609)
  t143 = concat(extract<63:8>(v4367), ~(((extract<7:0>(v4319) & extract<7:0>(v4217)) ^ extract<7:0>(v4217))))
  t144 = concat(extract<63:8>(v4600), (((v4605 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4319) & extract<7:0>(v4217)) ^ extract<7:0>(v4217)))))
  t145 = concat(extract<63:8>(v4320), (extract<7:0>(v4319) & (((v4605 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4319) & extract<7:0>(v4217)) ^ extract<7:0>(v4217))))))
  t146 = concat(extract<63:8>(v4320), ((extract<7:0>(v4319) & (((v4605 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4319) & extract<7:0>(v4217)) ^ extract<7:0>(v4217))))) ^ (((v4605 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4319) & extract<7:0>(v4217)) ^ extract<7:0>(v4217))))))
  t147 = zext<?>(v4643)
  t148 = (v3980 * v4644)
  t149 = (v4611 - v3953)
  t150 = (v4661 - v4657)
  t151 = (v3953 + v3867)
  t152 = (v4677 + v4657)
  t153 = (v4785 | v3156)
  t154 = concat(0x0, ((v4792 == 1) ? 0x1 : 0x0))
  t155 = (v4813 ^ v4811)
  t156 = (v4815 * v4811)
  t157 = (v4826 >> 0x3c)
  t158 = (v4835 >> 0x20)
  t159 = (v4837 >> (zext<64>(extract<7:0>(v4828)) & 0x3f))
  t160 = zext<?>(v4857)
  t161 = (v4844 ^ v4822)
  t162 = (v4865 * v4811)
  t163 = (v4872 ^ v3418)
  t164 = (v4883 + v4876)
  t165 = zext<?>(v5093)
  t166 = (v5116 * v5094)
  t167 = (v5094 * v5139)
  t168 = (v4893 + v5141)
  t169 = (v5145 * v3685)
  t170 = (v5141 - v5147)
  t171 = (v5184 + v5192)
  t172 = (v5184 + v5361)
  t173 = (v5379 - v5196)
  t174 = (v5389 + v5381)
  t175 = concat(0x0, (0x1 & v4654))
  t176 = zext<?>(v5413)
  t177 = (v5440 - v5427)
  t178 = (v5192 + v5442)
  t179 = (v5450 * v5414)
  t180 = (v5442 - v5458)
  t181 = (v5474 ^ v5470)
  t182 = (v5476 * v5470)
  t183 = (v5487 >> 0x3c)
  t184 = (v5496 >> 0x20)
  t185 = (v5498 >> (zext<64>(extract<7:0>(v5489)) & 0x3f))
  t186 = (v5512 + v5462)
  t187 = (v5505 ^ v5483)
  t188 = (v5522 * v5470)
  t189 = (v5535 ^ v5533)
  t190 = (v5537 * v5533)
  t191 = (v5548 >> 0x3c)
  t192 = (v5557 >> 0x20)
  t193 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
  t194 = (v5566 ^ v5544)
  t195 = (v5573 * v5533)
  t196 = (v5529 ^ v5580)
  t197 = (v5591 ^ v5584)
  t198 = (v5602 ^ v5600)
  t199 = (v5604 * v5600)
  t200 = (v5615 >> 0x3c)
  t201 = (v5624 >> 0x20)
  t202 = (v5626 >> (zext<64>(extract<7:0>(v5617)) & 0x3f))
  t203 = (v5633 ^ v5611)
  t204 = (v5640 * v5600)
  t205 = (v5647 ^ v5580)
  t206 = (v5658 ^ v5651)
  t207 = (v5660 | v5593)
  t208 = concat(extract<63:8>(v5695), ((v5700 == 1) ? 0x1 : 0x0))
  t209 = (v5706 ^ v5704)
  t210 = (v5708 * v5704)
  t211 = (v5719 >> 0x3c)
  t212 = (v5728 >> 0x20)
  t213 = (v5730 >> (zext<64>(extract<7:0>(v5721)) & 0x3f))
  t214 = (v5737 ^ v5715)
  t215 = (v5744 * v5704)
  t216 = concat(extract<63:8>(v5695), 0x0)
  t217 = (v5751 ^ v5580)
  t218 = concat(0x0, ((v5777 == 1) ? 0x1 : 0x0))
  t219 = (v5472 ^ v5792)
  t220 = (v5794 * v5792)
  t221 = (v5805 >> 0x3c)
  t222 = (v5814 >> 0x20)
  t223 = (v5816 >> (zext<64>(extract<7:0>(v5807)) & 0x3f))
  t224 = (v5823 ^ v5801)
  t225 = (v5830 * v5792)
  t226 = (v5837 ^ v5580)
  t227 = (v5184 + v5841)
  t228 = (v5859 - v5196)
  t229 = (v5875 - v5458)
  t230 = (v5899 + v5891)
  t231 = (v5909 + v3776)
  t232 = (v5911 + v5147)
  t233 = (v5919 + v5427)
  t234 = (v5927 + v5458)
  t235 = (v5953 + v5951)
  t236 = (v5999 * v6001)
  t237 = (v6007 * v6001)
  t238 = (v6015 * v6013)
  t239 = (v6017 + v6003)
  t240 = (v6029 * v6001)
  t241 = (v6009 * v5997)
  t242 = (v6031 + v6113)
  t243 = (v6001 * v6013)
  t244 = (v6113 - v6161)
  t245 = (v6165 + v6157)
  t246 = zext<?>(v6202)
  t247 = (v6203 + v6133)
  t248 = (v6226 - v6161)
  t249 = (v6161 + v6021)
  t250 = (v6234 * v6266)
  t251 = (v6250 - v6268)
  t252 = (v6258 + v6268)
  t253 = (v6436 + 0x27)
  t254 = concat(extract<63:8>(v6473), (v4642 ^ 0x1))
  t255 = zext<?>(v6517)
  t256 = (v6527 - v6453)
  t257 = (v6571 - v6573)
  t258 = (v6583 + v6573)
  t259 = (v6595 * v6587)
  t260 = (v6438 & v6124)
  t261 = (v6597 - v6569)
  t262 = (v6610 * v6618)
  t263 = (v6608 + v6620)
  t264 = zext<?>(v6642)
  t265 = (v6643 << 0x2a)
  t266 = (v6601 - v6624)
  t267 = (v6658 + v6651)
  t268 = (v6674 << 0x2a)
  t269 = (v6683 - v6624)
  t270 = (v6685 + v6676)
  t271 = (v6624 + v6703)
  t272 = (v6620 + v6703)
  t273 = (v6693 - v6703)
  t274 = -(v6715)
  t275 = (v6753 * v6266)
  t276 = (v6745 + v6769)
  t277 = (v6761 - v6769)
  t278 = (v6801 | v3562)
  t279 = (v6803 | v3431)
  t280 = concat(0x6000000004, ((v6815 == 0) ? 0x1 : 0x0))
  t281 = (v6871 * v6618)
  t282 = (v6879 * v6924)
  t283 = (v6926 * v6930)
  t284 = (v6938 * v6924)
  t285 = (v6957 * v6924)
  t286 = (v6959 + v6934)
  t287 = (v6924 * v6955)
  t288 = (v6934 - v6977)
  t289 = (v6985 + v6981)
  t290 = concat(0x0, (0xf8 | ((v6815 == 0) ? 0x1 : 0x0)))
  t291 = zext<?>(v7011)
  t292 = zext<?>(v7014)
  t293 = (v7024 >> 0x9)
  t294 = (v6963 + v7028)
  t295 = (v7043 - v6977)
  t296 = (v7059 * v7067)
  t297 = (v7073 - v7069)
  t298 = (v7130 * v7067)
  t299 = (v7144 - v7138)
  t300 = (v7168 | v7015)
  t301 = (v7182 | v7142)
  t302 = (v7198 * v7191)
  t303 = (v7204 + v7200)
  t304 = (v7206 * v3828)
  t305 = (v6932 * v7231)
  t306 = (v7233 + v6940)
  t307 = (v7237 + v6977)
  t308 = (v7253 + v7069)
  t309 = (v7288 * v7290)
  t310 = (v7427 * v7191)
  t311 = (v7433 + v7429)
  t312 = (v7458 * v7460)
  t313 = (v7466 * v7460)
  t314 = (v7472 + v7468)
  t315 = (v7474 * v3685)
  t316 = (v7468 - v7482)
  t317 = (v7496 + v7486)
  t318 = (v7506 + v7498)
  t319 = (v7528 + v7520)
  t320 = (v7546 - v7544)
  t321 = (v7562 + v7554)
  t322 = (v7462 + v7544)
  t323 = (v7572 + v7494)
  t324 = (v7604 + v7596)
  t325 = (v7665 + v5841)
  t326 = (v7694 + v7692)
  t327 = (v7694 - v7698)
  t328 = (v7710 + v7702)
  t329 = (v7692 + v7724)
  t330 = (v7732 * v5414)
  t331 = (v7724 - v7740)
  t332 = (v7752 + v7744)
  t333 = (v7776 + v7774)
  t334 = (v7698 + v3757)
  t335 = (v7798 + v7740)
  t336 = (v7822 + v5978)
  t337 = (v7838 + v7830)
  t338 = (v8044 << 0x9)
  t339 = (v8103 | v7880)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2050)
  t348 = extract<55:48>(v2050)
  t349 = extract<47:40>(v2050)
  t350 = extract<39:32>(v2050)
  t351 = extract<31:24>(v2050)
  t352 = extract<23:16>(v2050)
  t353 = extract<15:8>(v2050)
  t354 = extract<63:56>(v2056)
  t355 = extract<55:48>(v2056)
  t356 = extract<47:40>(v2056)
  t357 = extract<39:32>(v2056)
  t358 = extract<31:24>(v2056)
  t359 = extract<23:16>(v2056)
  t360 = extract<15:8>(v2056)
  t361 = extract<63:56>(v2048)
  t362 = extract<55:48>(v2048)
  t363 = extract<47:40>(v2048)
  t364 = extract<39:32>(v2048)
  t365 = extract<31:24>(v2048)
  t366 = extract<23:16>(v2048)
  t367 = extract<15:8>(v2048)
  t368 = extract<63:56>(v2049)
  t369 = extract<55:48>(v2049)
  t370 = extract<47:40>(v2049)
  t371 = extract<39:32>(v2049)
  t372 = extract<31:24>(v2049)
  t373 = extract<23:16>(v2049)
  t374 = extract<15:8>(v2049)
  t375 = extract<63:56>(v2055)
  t376 = extract<55:48>(v2055)
  t377 = extract<47:40>(v2055)
  t378 = extract<39:32>(v2055)
  t379 = extract<31:24>(v2055)
  t380 = extract<23:16>(v2055)
  t381 = extract<15:8>(v2055)
  t382 = extract<63:56>(v2054)
  t383 = extract<55:48>(v2054)
  t384 = extract<47:40>(v2054)
  t385 = extract<39:32>(v2054)
  t386 = extract<31:24>(v2054)
  t387 = extract<23:16>(v2054)
  t388 = extract<15:8>(v2054)
  t389 = extract<63:56>(v2051)
  t390 = extract<55:48>(v2051)
  t391 = extract<47:40>(v2051)
  t392 = extract<39:32>(v2051)
  t393 = extract<31:24>(v2051)
  t394 = extract<23:16>(v2051)
  t395 = extract<15:8>(v2051)
  t396 = extract<63:56>(v2247)
  t397 = extract<55:48>(v2247)
  t398 = extract<47:40>(v2247)
  t399 = extract<39:32>(v2247)
  t400 = extract<31:24>(v2247)
  t401 = extract<23:16>(v2247)
  t402 = extract<15:8>(v2247)
  t403 = extract<63:56>(v2058)
  t404 = extract<55:48>(v2058)
  t405 = extract<47:40>(v2058)
  t406 = extract<39:32>(v2058)
  t407 = extract<31:24>(v2058)
  t408 = extract<23:16>(v2058)
  t409 = extract<15:8>(v2058)
  t410 = extract<63:56>(v2053)
  t411 = extract<55:48>(v2053)
  t412 = extract<47:40>(v2053)
  t413 = extract<39:32>(v2053)
  t414 = extract<31:24>(v2053)
  t415 = extract<23:16>(v2053)
  t416 = extract<15:8>(v2053)
  t417 = extract<63:56>(v2057)
  t418 = extract<55:48>(v2057)
  t419 = extract<47:40>(v2057)
  t420 = extract<39:32>(v2057)
  t421 = extract<31:24>(v2057)
  t422 = extract<23:16>(v2057)
  t423 = extract<15:8>(v2057)
  t424 = extract<63:56>(v2860)
  t425 = extract<55:48>(v2860)
  t426 = extract<47:40>(v2860)
  t427 = extract<39:32>(v2860)
  t428 = extract<31:24>(v2860)
  t429 = extract<23:16>(v2860)
  t430 = extract<15:8>(v2860)
  t431 = extract<63:56>(v3156)
  t432 = extract<55:48>(v3156)
  t433 = extract<47:40>(v3156)
  t434 = extract<39:32>(v3156)
  t435 = extract<31:24>(v3156)
  t436 = extract<23:16>(v3156)
  t437 = extract<15:8>(v3156)
  t438 = extract<63:56>(v3236)
  t439 = extract<55:48>(v3236)
  t440 = extract<47:40>(v3236)
  t441 = extract<39:32>(v3236)
  t442 = extract<31:24>(v3236)
  t443 = extract<23:16>(v3236)
  t444 = extract<15:8>(v3236)
  t445 = extract<63:56>(v3431)
  t446 = extract<55:48>(v3431)
  t447 = extract<47:40>(v3431)
  t448 = extract<39:32>(v3431)
  t449 = extract<31:24>(v3431)
  t450 = extract<23:16>(v3431)
  t451 = extract<15:8>(v3431)
  t452 = extract<63:56>(v3371)
  t453 = extract<55:48>(v3371)
  t454 = extract<47:40>(v3371)
  t455 = extract<39:32>(v3371)
  t456 = extract<31:24>(v3371)
  t457 = extract<23:16>(v3371)
  t458 = extract<15:8>(v3371)
  t459 = extract<63:56>(v3562)
  t460 = extract<55:48>(v3562)
  t461 = extract<47:40>(v3562)
  t462 = extract<39:32>(v3562)
  t463 = extract<31:24>(v3562)
  t464 = extract<23:16>(v3562)
  t465 = extract<15:8>(v3562)
  t466 = extract<63:56>(v3600)
  t467 = extract<55:48>(v3600)
  t468 = extract<47:40>(v3600)
  t469 = extract<39:32>(v3600)
  t470 = extract<31:24>(v3600)
  t471 = extract<23:16>(v3600)
  t472 = extract<15:8>(v3600)
  t473 = (extract<31:0>(v3639) & 0xecebf9)
  t474 = extract<7:0>(v3652)
  t475 = zext<?>(v3683)
  t476 = extract<63:56>(v3685)
  t477 = extract<55:48>(v3685)
  t478 = extract<47:40>(v3685)
  t479 = extract<39:32>(v3685)
  t480 = extract<31:24>(v3684)
  t481 = extract<23:16>(v3684)
  t482 = extract<15:8>(v3684)
  t483 = (extract<31:0>(v3700) & 0xf8)
  t484 = (v3711 | v3684)
  t485 = extract<63:56>(v3720)
  t486 = extract<55:48>(v3720)
  t487 = extract<47:40>(v3720)
  t488 = extract<39:32>(v3720)
  t489 = extract<31:24>(v3719)
  t490 = extract<23:16>(v3719)
  t491 = extract<15:8>(v3719)
  t492 = extract<63:56>(v3757)
  t493 = extract<55:48>(v3757)
  t494 = extract<47:40>(v3757)
  t495 = extract<39:32>(v3757)
  t496 = extract<31:24>(v3757)
  t497 = extract<23:16>(v3757)
  t498 = extract<15:8>(v3757)
  t499 = extract<63:56>(v3789)
  t500 = extract<55:48>(v3789)
  t501 = extract<47:40>(v3789)
  t502 = extract<39:32>(v3789)
  t503 = extract<31:24>(v3789)
  t504 = extract<23:16>(v3789)
  t505 = extract<15:8>(v3789)
  t506 = extract<63:56>(v3802)
  t507 = extract<55:48>(v3802)
  t508 = extract<47:40>(v3802)
  t509 = extract<39:32>(v3802)
  t510 = extract<31:24>(v3802)
  t511 = extract<23:16>(v3802)
  t512 = extract<15:8>(v3802)
  t513 = extract<63:56>(v3815)
  t514 = extract<55:48>(v3815)
  t515 = extract<47:40>(v3815)
  t516 = extract<39:32>(v3815)
  t517 = extract<31:24>(v3815)
  t518 = extract<23:16>(v3815)
  t519 = extract<15:8>(v3815)
  t520 = extract<63:56>(v3828)
  t521 = extract<55:48>(v3828)
  t522 = extract<47:40>(v3828)
  t523 = extract<39:32>(v3828)
  t524 = extract<31:24>(v3828)
  t525 = extract<23:16>(v3828)
  t526 = extract<15:8>(v3828)
  t527 = extract<63:56>(v3841)
  t528 = extract<55:48>(v3841)
  t529 = extract<47:40>(v3841)
  t530 = extract<39:32>(v3841)
  t531 = extract<31:24>(v3841)
  t532 = extract<23:16>(v3841)
  t533 = extract<15:8>(v3841)
  t534 = extract<63:56>(v3869)
  t535 = extract<55:48>(v3869)
  t536 = extract<47:40>(v3869)
  t537 = extract<39:32>(v3869)
  t538 = extract<31:24>(v3869)
  t539 = extract<23:16>(v3869)
  t540 = extract<15:8>(v3869)
  t541 = extract<63:56>(v3867)
  t542 = extract<55:48>(v3867)
  t543 = extract<47:40>(v3867)
  t544 = extract<39:32>(v3867)
  t545 = extract<31:24>(v3867)
  t546 = extract<23:16>(v3867)
  t547 = extract<15:8>(v3867)
  t548 = (extract<31:0>(v3990) + zext<?>(v4070))
  t549 = ((v4076 + 0xffffffff) + 0x1)
  t550 = (v4118 - v4061)
  t551 = (v4093 + zext<?>(v4127))
  t552 = extract<63:56>(v4163)
  t553 = extract<55:48>(v4163)
  t554 = extract<47:40>(v4163)
  t555 = extract<39:32>(v4163)
  t556 = extract<31:24>(v4163)
  t557 = extract<23:16>(v4163)
  t558 = extract<15:8>(v4163)
  t559 = extract<31:0>(v4180)
  t560 = extract<63:56>(v4188)
  t561 = extract<55:48>(v4188)
  t562 = extract<47:40>(v4188)
  t563 = extract<39:32>(v4188)
  t564 = extract<31:24>(v4180)
  t565 = extract<23:16>(v4180)
  t566 = extract<15:8>(v4180)
  t567 = (v4135 >> 0x15)
  t568 = (v4209 & 0x1)
  t569 = extract<63:56>(v4236)
  t570 = extract<55:48>(v4236)
  t571 = extract<47:40>(v4236)
  t572 = extract<39:32>(v4236)
  t573 = extract<31:24>(v4236)
  t574 = extract<23:16>(v4236)
  t575 = extract<15:8>(v4236)
  t576 = extract<63:56>(v4296)
  t577 = extract<55:48>(v4296)
  t578 = extract<47:40>(v4296)
  t579 = extract<39:32>(v4296)
  t580 = (v4187 >> 0x15)
  t581 = (v4311 & 0x1)
  t582 = ((extract<7:0>(v4319) & (((v4605 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4319) & extract<7:0>(v4217)) ^ extract<7:0>(v4217))))) ^ (((v4605 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4319) & extract<7:0>(v4217)) ^ extract<7:0>(v4217)))))
  t583 = zext<?>(v4642)
  t584 = extract<63:56>(v4644)
  t585 = extract<55:48>(v4644)
  t586 = extract<47:40>(v4644)
  t587 = extract<39:32>(v4644)
  t588 = extract<31:24>(v4643)
  t589 = extract<23:16>(v4643)
  t590 = extract<15:8>(v4643)
  t591 = (extract<31:0>(v4855) & extract<31:0>(v4809))
  t592 = extract<63:56>(v4885)
  t593 = extract<55:48>(v4885)
  t594 = extract<47:40>(v4885)
  t595 = extract<39:32>(v4885)
  t596 = extract<31:24>(v4885)
  t597 = extract<23:16>(v4885)
  t598 = extract<15:8>(v4885)
  t599 = (v4857 | 0x1)
  t600 = extract<63:56>(v5094)
  t601 = extract<55:48>(v5094)
  t602 = extract<47:40>(v5094)
  t603 = extract<39:32>(v5094)
  t604 = extract<31:24>(v5093)
  t605 = extract<23:16>(v5093)
  t606 = extract<15:8>(v5093)
  t607 = extract<63:56>(v5124)
  t608 = extract<55:48>(v5124)
  t609 = extract<47:40>(v5124)
  t610 = extract<39:32>(v5124)
  t611 = extract<31:24>(v5124)
  t612 = extract<23:16>(v5124)
  t613 = extract<15:8>(v5124)
  t614 = extract<63:56>(v5147)
  t615 = extract<55:48>(v5147)
  t616 = extract<47:40>(v5147)
  t617 = extract<39:32>(v5147)
  t618 = extract<31:24>(v5147)
  t619 = extract<23:16>(v5147)
  t620 = extract<15:8>(v5147)
  t621 = (0x1 & v4654)
  t622 = zext<?>(v5412)
  t623 = extract<63:56>(v5414)
  t624 = extract<55:48>(v5414)
  t625 = extract<47:40>(v5414)
  t626 = extract<39:32>(v5414)
  t627 = extract<31:24>(v5413)
  t628 = extract<23:16>(v5413)
  t629 = extract<15:8>(v5413)
  t630 = extract<63:56>(v5427)
  t631 = extract<55:48>(v5427)
  t632 = extract<47:40>(v5427)
  t633 = extract<39:32>(v5427)
  t634 = extract<31:24>(v5427)
  t635 = extract<23:16>(v5427)
  t636 = extract<15:8>(v5427)
  t637 = (v5762 - v5769)
  t638 = extract<63:56>(v5841)
  t639 = extract<55:48>(v5841)
  t640 = extract<47:40>(v5841)
  t641 = extract<39:32>(v5841)
  t642 = extract<31:24>(v5841)
  t643 = extract<23:16>(v5841)
  t644 = extract<15:8>(v5841)
  t645 = extract<63:56>(v5978)
  t646 = extract<55:48>(v5978)
  t647 = extract<47:40>(v5978)
  t648 = extract<39:32>(v5978)
  t649 = extract<31:24>(v5978)
  t650 = extract<23:16>(v5978)
  t651 = extract<15:8>(v5978)
  t652 = (extract<31:0>(v6200) & 0x1ff)
  t653 = (v4642 ^ 0x1)
  t654 = zext<?>(v6516)
  t655 = (v6601 - 0x27)
  t656 = (v4187 + zext<?>(v6634))
  t657 = extract<63:56>(v6819)
  t658 = extract<55:48>(v6819)
  t659 = extract<47:40>(v6819)
  t660 = extract<39:32>(v6819)
  t661 = extract<31:24>(v6819)
  t662 = extract<23:16>(v6819)
  t663 = extract<15:8>(v6819)
  t664 = extract<63:56>(v6299)
  t665 = extract<55:48>(v6299)
  t666 = extract<47:40>(v6299)
  t667 = extract<39:32>(v6299)
  t668 = extract<31:24>(v6299)
  t669 = extract<23:16>(v6299)
  t670 = extract<15:8>(v6299)
  t671 = extract<63:56>(v6793)
  t672 = extract<55:48>(v6793)
  t673 = extract<47:40>(v6793)
  t674 = extract<39:32>(v6793)
  t675 = extract<31:24>(v6793)
  t676 = extract<23:16>(v6793)
  t677 = extract<15:8>(v6793)
  t678 = extract<63:56>(v6881)
  t679 = extract<55:48>(v6881)
  t680 = extract<47:40>(v6881)
  t681 = extract<39:32>(v6881)
  t682 = extract<31:24>(v6881)
  t683 = extract<23:16>(v6881)
  t684 = extract<15:8>(v6881)
  t685 = extract<63:56>(v6940)
  t686 = extract<55:48>(v6940)
  t687 = extract<47:40>(v6940)
  t688 = extract<39:32>(v6940)
  t689 = extract<31:24>(v6940)
  t690 = extract<23:16>(v6940)
  t691 = extract<15:8>(v6940)
  t692 = (0xf8 | ((v6815 == 0) ? 0x1 : 0x0))
  t693 = zext<?>(v7010)
  t694 = (v7011 & v5093)
  t695 = extract<63:56>(v7214)
  t696 = extract<55:48>(v7214)
  t697 = extract<47:40>(v7214)
  t698 = extract<39:32>(v7214)
  t699 = extract<31:24>(v7214)
  t700 = extract<23:16>(v7214)
  t701 = extract<15:8>(v7214)
  t702 = extract<63:56>(v7269)
  t703 = extract<55:48>(v7269)
  t704 = extract<47:40>(v7269)
  t705 = extract<39:32>(v7269)
  t706 = extract<31:24>(v7269)
  t707 = extract<23:16>(v7269)
  t708 = extract<15:8>(v7269)
  t709 = extract<63:56>(v7302)
  t710 = extract<55:48>(v7302)
  t711 = extract<47:40>(v7302)
  t712 = extract<39:32>(v7302)
  t713 = extract<31:24>(v7302)
  t714 = extract<23:16>(v7302)
  t715 = extract<15:8>(v7302)
  t716 = extract<63:56>(v7339)
  t717 = extract<55:48>(v7339)
  t718 = extract<47:40>(v7339)
  t719 = extract<39:32>(v7339)
  t720 = extract<31:24>(v7339)
  t721 = extract<23:16>(v7339)
  t722 = extract<15:8>(v7339)
  t723 = extract<63:56>(v7618)
  t724 = extract<55:48>(v7618)
  t725 = extract<47:40>(v7618)
  t726 = extract<39:32>(v7618)
  t727 = extract<31:24>(v7618)
  t728 = extract<23:16>(v7618)
  t729 = extract<15:8>(v7618)
  t730 = extract<63:56>(v7673)
  t731 = extract<55:48>(v7673)
  t732 = extract<47:40>(v7673)
  t733 = extract<39:32>(v7673)
  t734 = extract<31:24>(v7673)
  t735 = extract<23:16>(v7673)
  t736 = extract<15:8>(v7673)
  t737 = extract<63:56>(v7896)
  t738 = extract<55:48>(v7896)
  t739 = extract<47:40>(v7896)
  t740 = extract<39:32>(v7896)
  t741 = extract<31:24>(v7896)
  t742 = extract<23:16>(v7896)
  t743 = extract<15:8>(v7896)
  t744 = extract<63:56>(v7900)
  t745 = extract<55:48>(v7900)
  t746 = extract<47:40>(v7900)
  t747 = extract<39:32>(v7900)
  t748 = extract<31:24>(v7900)
  t749 = extract<23:16>(v7900)
  t750 = extract<15:8>(v7900)
  t751 = extract<63:56>(v7920)
  t752 = extract<55:48>(v7920)
  t753 = extract<47:40>(v7920)
  t754 = extract<39:32>(v7920)
  t755 = extract<31:24>(v7920)
  t756 = extract<23:16>(v7920)
  t757 = extract<15:8>(v7920)
  t758 = extract<63:56>(v7916)
  t759 = extract<55:48>(v7916)
  t760 = extract<47:40>(v7916)
  t761 = extract<39:32>(v7916)
  t762 = extract<31:24>(v7916)
  t763 = extract<23:16>(v7916)
  t764 = extract<15:8>(v7916)
  t765 = extract<63:56>(v7874)
  t766 = extract<55:48>(v7874)
  t767 = extract<47:40>(v7874)
  t768 = extract<39:32>(v7874)
  t769 = extract<31:24>(v7874)
  t770 = extract<23:16>(v7874)
  t771 = extract<15:8>(v7874)
  t772 = extract<63:56>(v7908)
  t773 = extract<55:48>(v7908)
  t774 = extract<47:40>(v7908)
  t775 = extract<39:32>(v7908)
  t776 = extract<31:24>(v7908)
  t777 = extract<23:16>(v7908)
  t778 = extract<15:8>(v7908)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801c7889: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18046264c: mov rbp, rsp
    rbp = v2809;

    // 0x180462656: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18046265e: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x180462686: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x1804626f0: mov rdi, r8
    rdi = v2860;

    // 0x1804626f3: xor rdi, rax
    rdi = t1;

    // 0x1804626f6: imul rdi, rax
    rdi = t2;

    // 0x1804626fa: mov rcx, rdi
    rcx = v2989;

    // 0x1804626fd: shr rcx, 0x3c
    rcx = t3;

    // 0x180462701: mov rdx, rdi
    rdx = v2989;

    // 0x180462704: shr rdx, 0x20
    rdx = t4;

    // 0x180462708: shr rdx, cl
    rdx = t5;

    // 0x18046270e: add r10, rsi
    r10 = v3018;

    // 0x180462711: xor rdx, rdi
    rdx = t6;

    // 0x180462714: imul rdx, rax
    rdx = t7;

    // 0x180462722: mov rdi, r8
    rdi = v2860;

    // 0x180462725: mov r9, r8
    r9 = v2860;

    // 0x180462728: xor rdi, rsi
    rdi = t8;

    // 0x18046272b: imul rdi, rsi
    rdi = t9;

    // 0x18046272f: mov rcx, rdi
    rcx = v3058;

    // 0x180462732: shr rcx, 0x3c
    rcx = t10;

    // 0x180462736: mov rax, rdi
    rax = v3058;

    // 0x180462739: shr rax, 0x20
    rax = t11;

    // 0x18046273d: shr rax, cl
    rax = t12;

    // 0x180462740: xor rax, rdi
    rax = t13;

    // 0x180462743: imul rax, rsi
    rax = t14;

    // 0x180462747: xor rdx, rax
    rdx = t15;

    // 0x18046275b: xor r8, rdi
    r8 = t16;

    // 0x18046275e: imul r8, rdi
    r8 = t17;

    // 0x180462762: mov rcx, r8
    rcx = v3125;

    // 0x180462765: shr rcx, 0x3c
    rcx = t18;

    // 0x180462769: mov rsi, r8
    rsi = v3125;

    // 0x18046276c: shr rsi, 0x20
    rsi = t19;

    // 0x180462770: shr rsi, cl
    rsi = t20;

    // 0x18046277d: xor rcx, rdx
    rcx = t21;

    // 0x180462780: mov r15, rcx
    r15 = v3156;

    // 0x180462787: xor rsi, r8
    rsi = t22;

    // 0x18046278a: imul rsi, rdi
    rsi = t23;

    // 0x18046278e: xor rsi, rax
    rsi = t24;

    // 0x18046279b: mov rdi, r9
    rdi = v3049;

    // 0x18046279e: xor rdi, rdx
    rdi = t25;

    // 0x1804627a1: imul rdi, rdx
    rdi = t26;

    // 0x1804627a5: mov rcx, rdi
    rcx = v3205;

    // 0x1804627a8: shr rcx, 0x3c
    rcx = t27;

    // 0x1804627ac: mov r8, rdi
    r8 = v3205;

    // 0x1804627af: shr r8, 0x20
    r8 = t28;

    // 0x1804627b3: shr r8, cl
    r8 = t29;

    // 0x1804627c0: xor rcx, rsi
    rcx = t30;

    // 0x1804627c3: mov r13, rcx
    r13 = v3236;

    // 0x1804627ca: xor r8, rdi
    r8 = t31;

    // 0x1804627cd: imul r8, rdx
    r8 = t32;

    // 0x1804627d1: xor r8, rax
    r8 = t33;

    // 0x1804627ec: xor rax, r8
    rax = t34;

    // 0x1804627ef: sete cl
    rcx = t35;

    // 0x1804627f6: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180462808: mov rdi, rcx
    rdi = v3312;

    // 0x18046280b: mov r8, rcx
    r8 = v3312;

    // 0x18046280e: xor rdi, rsi
    rdi = t36;

    // 0x180462811: imul rdi, rsi
    rdi = t37;

    // 0x180462815: mov rcx, rdi
    rcx = v3327;

    // 0x180462818: shr rcx, 0x3c
    rcx = t38;

    // 0x18046281c: mov rdx, rdi
    rdx = v3327;

    // 0x18046281f: shr rdx, 0x20
    rdx = t39;

    // 0x180462823: shr rdx, cl
    rdx = t40;

    // 0x180462826: xor rdx, rdi
    rdx = t41;

    // 0x180462829: imul rdx, rsi
    rdx = t42;

    // 0x180462837: mov r9, r8
    r9 = v3318;

    // 0x18046283a: mov rbx, r8
    rbx = v3318;

    // 0x18046283d: xor r9, rsi
    r9 = t43;

    // 0x180462840: imul r9, rsi
    r9 = t44;

    // 0x180462844: mov rcx, r9
    rcx = v3380;

    // 0x180462847: shr rcx, 0x3c
    rcx = t45;

    // 0x18046284b: mov rdi, r12
    rdi = v2673;

    // 0x18046284e: mov r12, r9
    r12 = v3380;

    // 0x180462851: shr r12, 0x20
    r12 = t46;

    // 0x180462855: shr r12, cl
    r12 = t47;

    // 0x180462858: xor r12, r9
    r12 = t48;

    // 0x18046285b: imul r12, rsi
    r12 = t49;

    // 0x18046285f: xor rdx, r12
    rdx = t50;

    // 0x18046286c: xor rcx, rdx
    rcx = t51;

    // 0x18046286f: mov r8, rcx
    r8 = v3431;

    // 0x180462883: mov r9, rbx
    r9 = v3371;

    // 0x18046288a: xor r9, rsi
    r9 = t52;

    // 0x18046288d: imul r9, rsi
    r9 = t53;

    // 0x180462891: mov rcx, r9
    rcx = v3473;

    // 0x180462894: shr rcx, 0x3c
    rcx = t54;

    // 0x180462898: mov rdx, r9
    rdx = v3473;

    // 0x18046289b: shr rdx, 0x20
    rdx = t55;

    // 0x18046289f: shr rdx, cl
    rdx = t56;

    // 0x1804628a2: xor rdx, r9
    rdx = t57;

    // 0x1804628a5: imul rdx, rsi
    rdx = t58;

    // 0x1804628a9: xor rdx, r12
    rdx = t59;

    // 0x1804628b6: mov r9, rbx
    r9 = v3371;

    // 0x1804628b9: xor r9, rsi
    r9 = t60;

    // 0x1804628bc: imul r9, rsi
    r9 = t61;

    // 0x1804628c0: mov rcx, r9
    rcx = v3531;

    // 0x1804628c3: shr rcx, 0x3c
    rcx = t62;

    // 0x1804628c7: mov rbx, r9
    rbx = v3531;

    // 0x1804628ca: shr rbx, 0x20
    rbx = t63;

    // 0x1804628ce: shr rbx, cl
    rbx = t64;

    // 0x1804628db: xor rcx, rdx
    rcx = t65;

    // 0x1804628e5: xor rbx, r9
    rbx = t66;

    // 0x1804628e8: imul rbx, rsi
    rbx = t67;

    // 0x1804628ec: xor rbx, r12
    rbx = t68;

    // 0x1804628f9: xor rsi, rbx
    rsi = t69;

    // 0x180462903: or rcx, r8
    rcx = t70;

    // 0x180462908: or rcx, rsi
    rcx = t71;

    // 0x18046290b: sete dl
    rdx = t72;

    // 0x180462912: and edx, r11d
    rdx = t73;

    // 0x18046291b: or rax, r15
    rax = t74;

    // 0x18046291e: or rax, r13
    rax = t75;

    // 0x180462921: movzx eax, dl
    rax = t76;

    // 0x180462930: setne dl
    rdx = t77;

    // 0x18046293c: and edx, ecx
    rdx = t78;

    // 0x18046293e: or edx, eax
    rdx = t79;

    // 0x180462951: mov rax, rdx
    rax = v3720;

    // 0x180462954: imul rax, rcx
    rax = t80;

    // 0x18046295f: add rax, qword ptr [rdi + 0x50]
    rax = t81;

    // 0x18046296a: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x180462974: mov rax, qword ptr [rdi + 0x38]
    rax = v2050;

    // 0x18046297c: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x180462987: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180462995: mov rax, qword ptr [rdi + 0xa0]
    rax = v2055;

    // 0x1804629a3: mov rax, qword ptr [rdi + 0xf0]
    rax = v2247;

    // 0x1804629bf: mov rcx, qword ptr [rdi + 0x120]
    rcx = v2058;

    // 0x1804629c6: mov rax, qword ptr [rdi + 0x138]
    rax = v2053;

    // 0x1804629d1: mov rax, qword ptr [rdi + 0x170]
    rax = v2411;

    // 0x1804629ed: mov rax, qword ptr [rdi + 0x198]
    rax = v2729;

    // 0x1804629fb: mov rax, qword ptr [rdi + 0x1a0]
    rax = v2742;

    // 0x180462a21: mov rsi, r14
    rsi = v2833;

    // 0x180462a35: sub r10, rcx
    r10 = t82;

    // 0x180462a3f: add r14, r10
    r14 = t83;

    // 0x180462a42: sub r14, r11
    r14 = t84;

    // 0x180462a45: mov rdi, rcx
    rdi = v3867;

    // 0x180462a48: shr rdi, 0x2a
    rdi = t85;

    // 0x180462a4c: mov rdx, rbx
    rdx = v3936;

    // 0x180462a53: mov rax, rbx
    rax = v3936;

    // 0x180462a66: mov r9, rcx
    r9 = v3867;

    // 0x180462a69: mov r8, rcx
    r8 = v3867;

    // 0x180462a70: sub r9, rbx
    r9 = v4025;

    // 0x180462a7a: mov rcx, r9
    rcx = v4040;

    // 0x180462a7d: and rcx, r13
    rcx = t86;

    // 0x180462a83: adc edi, 0
    rdi = t87;

    // 0x180462a8a: adc edi, -1
    rdi = t88;

    // 0x180462a8d: sub edi, edx
    rdi = t88;

    // 0x180462a8f: add r9, 0x1000
    r9 = t89;

    // 0x180462a96: and r9, r13
    r9 = t90;

    // 0x180462a9c: mov eax, edi
    rax = t88;

    // 0x180462a9e: adc eax, 0
    rax = t91;

    // 0x180462abb: imul r15, r8
    r15 = t92;

    // 0x180462ac6: mov rsi, r15
    rsi = v4163;

    // 0x180462ac9: shr rsi, 0x2a
    rsi = t93;

    // 0x180462acd: add esi, edx
    rsi = t94;

    // 0x180462acf: mov r8, rsi
    r8 = v4188;

    // 0x180462ad9: shr eax, 0x15
    rax = t95;

    // 0x180462adc: and eax, 1
    rax = t96;

    // 0x180462adf: mov rdx, r15
    rdx = v4163;

    // 0x180462ae2: and rdx, r13
    rdx = t97;

    // 0x180462ae5: lea rsi, [r15 + rbx]
    rsi = v4163;

    // 0x180462ae9: and rsi, r13
    rsi = t98;

    // 0x180462b04: shl rdi, 0x2a
    rdi = t99;

    // 0x180462b08: or rdi, rcx
    rdi = t100;

    // 0x180462b0b: lea ecx, [r8 + r9]
    rcx = t94;

    // 0x180462b16: mov r15d, ecx
    r15 = t94;

    // 0x180462b19: shr r15d, 0x15
    r15 = t101;

    // 0x180462b1d: and r15d, 1
    r15 = t102;

    // 0x180462b2b: mov r13, rdi
    r13 = v4289;

    // 0x180462b2e: xor r13, r9
    r13 = t103;

    // 0x180462b31: imul r13, r9
    r13 = t104;

    // 0x180462b35: mov rcx, r13
    rcx = v4338;

    // 0x180462b38: shr rcx, 0x3c
    rcx = t105;

    // 0x180462b3c: mov rbx, r13
    rbx = v4338;

    // 0x180462b3f: shr rbx, 0x20
    rbx = t106;

    // 0x180462b43: shr rbx, cl
    rbx = t107;

    // 0x180462b46: mov r8d, r15d
    r8 = t102;

    // 0x180462b49: and r8b, al
    r8 = t108;

    // 0x180462b4c: xor r8b, al
    r8 = t109;

    // 0x180462b4f: xor rbx, r13
    rbx = t110;

    // 0x180462b52: imul rbx, r9
    rbx = t111;

    // 0x180462b60: mov r9, rdi
    r9 = v4289;

    // 0x180462b63: xor r9, rax
    r9 = t112;

    // 0x180462b66: imul r9, rax
    r9 = t113;

    // 0x180462b6a: mov rcx, r9
    rcx = v4405;

    // 0x180462b6d: shr rcx, 0x3c
    rcx = t114;

    // 0x180462b71: mov r13, r9
    r13 = v4405;

    // 0x180462b74: shr r13, 0x20
    r13 = t115;

    // 0x180462b78: shr r13, cl
    r13 = t116;

    // 0x180462b7b: xor r13, r9
    r13 = t117;

    // 0x180462b7e: imul r13, rax
    r13 = t118;

    // 0x180462b82: xor r13, rbx
    r13 = t119;

    // 0x180462b8f: mov rsi, rdi
    rsi = v4289;

    // 0x180462b92: xor rsi, r9
    rsi = t120;

    // 0x180462b95: imul rsi, r9
    rsi = t121;

    // 0x180462b99: mov rcx, rsi
    rcx = v4463;

    // 0x180462b9c: shr rcx, 0x3c
    rcx = t122;

    // 0x180462ba0: mov rax, rsi
    rax = v4463;

    // 0x180462ba3: shr rax, 0x20
    rax = t123;

    // 0x180462ba7: shr rax, cl
    rax = t124;

    // 0x180462bb4: xor rdx, r13
    rdx = t125;

    // 0x180462bb7: xor rax, rsi
    rax = t126;

    // 0x180462bba: imul rax, r9
    rax = t127;

    // 0x180462bbe: xor rax, rbx
    rax = t128;

    // 0x180462bcb: xor rdi, rsi
    rdi = t129;

    // 0x180462bce: imul rdi, rsi
    rdi = t130;

    // 0x180462bd2: mov rcx, rdi
    rcx = v4528;

    // 0x180462bd5: shr rcx, 0x3c
    rcx = t131;

    // 0x180462bd9: mov r9, rdi
    r9 = v4528;

    // 0x180462bdc: shr r9, 0x20
    r9 = t132;

    // 0x180462be0: shr r9, cl
    r9 = t133;

    // 0x180462bed: xor rcx, rax
    rcx = t134;

    // 0x180462bf0: or rcx, rdx
    rcx = t135;

    // 0x180462bf3: xor r9, rdi
    r9 = t136;

    // 0x180462bf6: imul r9, rsi
    r9 = t137;

    // 0x180462bfa: xor r9, rbx
    r9 = t138;

    // 0x180462c07: xor rax, r9
    rax = t139;

    // 0x180462c0a: or rax, rcx
    rax = t140;

    // 0x180462c0d: setne al
    rax = t141;

    // 0x180462c17: add r10, rcx
    r10 = t142;

    // 0x180462c1a: not r8b
    r8 = t143;

    // 0x180462c1d: and al, r8b
    rax = t144;

    // 0x180462c20: and r15b, al
    r15 = t145;

    // 0x180462c23: xor r15b, al
    r15 = t146;

    // 0x180462c26: movzx eax, r15b
    rax = t147;

    // 0x180462c2e: imul r14, rax
    r14 = t148;

    // 0x180462c32: sub r10, r11
    r10 = t149;

    // 0x180462c35: sub r10, r14
    r10 = t150;

    // 0x180462c38: add r11, qword ptr [rbp - 0x80]
    r11 = t151;

    // 0x180462c3c: add r11, r14
    r11 = t152;

    // 0x180462c3f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2911;

    // 0x180462c47: add r11, r10
    r11 = v4685;

    // 0x180462c54: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2833;

    // 0x180462c5b: mov rdx, qword ptr [rbp - 8]
    rdx = v2926;

    // 0x180462c77: add rax, rcx
    rax = v4742;

    // 0x180462c7a: mov r9, qword ptr [rbp - 0x50]
    r9 = v3276;

    // 0x180462c88: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3236;

    // 0x180462c8c: or rcx, qword ptr [rbp - 0x70]
    rcx = t153;

    // 0x180462ca2: sete dl
    rdx = t154;

    // 0x180462caf: mov r8, qword ptr [rbp - 0x28]
    r8 = v3371;

    // 0x180462cb3: xor r8, rsi
    r8 = t155;

    // 0x180462cb6: imul r8, rsi
    r8 = t156;

    // 0x180462cba: mov rcx, r8
    rcx = v4822;

    // 0x180462cbd: shr rcx, 0x3c
    rcx = t157;

    // 0x180462cc1: mov rdi, r8
    rdi = v4822;

    // 0x180462cc4: shr rdi, 0x20
    rdi = t158;

    // 0x180462cc8: shr rdi, cl
    rdi = t159;

    // 0x180462cd9: mov r11, qword ptr [rbp - 0x48]
    r11 = v3299;

    // 0x180462cdd: and r11d, edx
    r11 = t160;

    // 0x180462ce0: xor rdi, r8
    rdi = t161;

    // 0x180462ce3: imul rdi, rsi
    rdi = t162;

    // 0x180462ce7: xor rdi, r12
    rdi = t163;

    // 0x180462cf4: add rax, rdi
    rax = t164;

    // 0x180462cf7: mov r10, rax
    r10 = v4885;

    // 0x180462d08: mov rdx, r15
    rdx = v4853;

    // 0x180462d0b: xor rdx, rsi
    rdx = v4906;

    // 0x180462d12: mov rcx, rdx
    rcx = v4917;

    // 0x180462d19: mov rax, rdx
    rax = v4917;

    // 0x180462d30: mov r8, r15
    r8 = v4853;

    // 0x180462d33: xor r8, rdi
    r8 = v4953;

    // 0x180462d3a: mov rcx, r8
    rcx = v4964;

    // 0x180462d41: mov rdx, r8
    rdx = v4964;

    // 0x180462d63: mov rdi, r15
    rdi = v4853;

    // 0x180462d66: xor rdi, rsi
    rdi = v5015;

    // 0x180462d6d: mov rcx, rdi
    rcx = v5026;

    // 0x180462d74: mov r8, rdi
    r8 = v5026;

    // 0x180462da2: mov rsi, r11
    rsi = v4858;

    // 0x180462da5: or esi, r9d
    rsi = t165;

    // 0x180462dbe: imul r8, rsi
    r8 = t166;

    // 0x180462dd3: imul rsi, rdi
    rsi = t167;

    // 0x180462dd7: lea r8, [r10 + rsi]
    r8 = t168;

    // 0x180462ddb: imul r8, qword ptr [rbp - 0xa0]
    r8 = t169;

    // 0x180462df7: sub rsi, r8
    rsi = t170;

    // 0x180462e04: lea r13, [rsi + r11]
    r13 = t171;

    // 0x180462e08: imul r13, rdi
    r13 = v5194;

    // 0x180462e1c: mov r8, r15
    r8 = v4853;

    // 0x180462e1f: xor r8, rdi
    r8 = v5209;

    // 0x180462e26: mov rcx, r8
    rcx = v5220;

    // 0x180462e2d: mov r14, r8
    r14 = v5220;

    // 0x180462e5e: mov r10, rcx
    r10 = v5290;

    // 0x180462e6f: mov rdi, r15
    rdi = v4853;

    // 0x180462e72: xor rdi, rax
    rdi = v5310;

    // 0x180462e79: mov rcx, rdi
    rcx = v5321;

    // 0x180462e80: mov r8, rdi
    r8 = v5321;

    // 0x180462e98: lea rax, [rsi + r8]
    rax = t172;

    // 0x180462e9c: sub rax, r13
    rax = t173;

    // 0x180462ea9: add r9, rax
    r9 = t174;

    // 0x180462eb3: and al, byte ptr [rbp - 0x30]
    rax = t175;

    // 0x180462eb6: movzx ecx, al
    rcx = t176;

    // 0x180462ebd: lea rdx, [r9 + r13]
    rdx = v5196;

    // 0x180462ec8: mov rax, rsi
    rax = v5184;

    // 0x180462ecb: sub rax, rdx
    rax = t177;

    // 0x180462ece: add r11, rax
    r11 = t178;

    // 0x180462ed1: imul r11, rcx
    r11 = t179;

    // 0x180462ed5: sub rax, r11
    rax = t180;

    // 0x180462ee2: mov r10, qword ptr [rbp - 0x58]
    r10 = v3869;

    // 0x180462ee6: mov r12, r10
    r12 = v5472;

    // 0x180462ee9: xor r12, rdx
    r12 = t181;

    // 0x180462eec: imul r12, rdx
    r12 = t182;

    // 0x180462ef0: mov rcx, r12
    rcx = v5483;

    // 0x180462ef3: shr rcx, 0x3c
    rcx = t183;

    // 0x180462ef7: mov r14, r12
    r14 = v5483;

    // 0x180462efa: shr r14, 0x20
    r14 = t184;

    // 0x180462efe: shr r14, cl
    r14 = t185;

    // 0x180462f0b: add r8, rax
    r8 = t186;

    // 0x180462f0e: xor r14, r12
    r14 = t187;

    // 0x180462f11: imul r14, rdx
    r14 = t188;

    // 0x180462f1f: mov r12, r10
    r12 = v5472;

    // 0x180462f22: xor r12, rax
    r12 = t189;

    // 0x180462f25: imul r12, rax
    r12 = t190;

    // 0x180462f29: mov rcx, r12
    rcx = v5544;

    // 0x180462f2c: shr rcx, 0x3c
    rcx = t191;

    // 0x180462f30: mov rdx, r12
    rdx = v5544;

    // 0x180462f33: shr rdx, 0x20
    rdx = t192;

    // 0x180462f37: shr rdx, cl
    rdx = t193;

    // 0x180462f3a: xor rdx, r12
    rdx = t194;

    // 0x180462f3d: imul rdx, rax
    rdx = t195;

    // 0x180462f41: xor r14, rdx
    r14 = t196;

    // 0x180462f4e: xor rdi, r14
    rdi = t197;

    // 0x180462f5b: mov rax, r10
    rax = v5472;

    // 0x180462f5e: xor rax, r14
    rax = t198;

    // 0x180462f61: imul rax, r14
    rax = t199;

    // 0x180462f65: mov rcx, rax
    rcx = v5611;

    // 0x180462f68: shr rcx, 0x3c
    rcx = t200;

    // 0x180462f6c: mov r12, rax
    r12 = v5611;

    // 0x180462f6f: shr r12, 0x20
    r12 = t201;

    // 0x180462f73: shr r12, cl
    r12 = t202;

    // 0x180462f76: xor r12, rax
    r12 = t203;

    // 0x180462f79: imul r12, r14
    r12 = t204;

    // 0x180462f7d: xor r12, rdx
    r12 = t205;

    // 0x180462f8a: xor rax, r12
    rax = t206;

    // 0x180462f8d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2833;

    // 0x180462fa1: or rax, rdi
    rax = t207;

    // 0x180462fa4: sete al
    rax = t208;

    // 0x180462fb1: mov r14, r10
    r14 = v5472;

    // 0x180462fb4: xor r14, rdi
    r14 = t209;

    // 0x180462fb7: imul r14, rdi
    r14 = t210;

    // 0x180462fbb: mov rcx, r14
    rcx = v5715;

    // 0x180462fbe: shr rcx, 0x3c
    rcx = t211;

    // 0x180462fc2: mov r12, r14
    r12 = v5715;

    // 0x180462fc5: shr r12, 0x20
    r12 = t212;

    // 0x180462fc9: shr r12, cl
    r12 = t213;

    // 0x180462fcc: xor r12, r14
    r12 = t214;

    // 0x180462fcf: imul r12, rdi
    r12 = t215;

    // 0x180462fd3: and al, bl
    rax = t216;

    // 0x180462fd5: xor r12, rdx
    r12 = t217;

    // 0x180462fea: sete bl
    rbx = t218;

    // 0x180462ffc: xor r10, rax
    r10 = t219;

    // 0x180462fff: imul r10, rax
    r10 = t220;

    // 0x180463003: mov rcx, r10
    rcx = v5801;

    // 0x180463006: shr rcx, 0x3c
    rcx = t221;

    // 0x18046300a: mov rdi, r10
    rdi = v5801;

    // 0x18046300d: shr rdi, 0x20
    rdi = t222;

    // 0x180463011: shr rdi, cl
    rdi = t223;

    // 0x180463014: xor rdi, r10
    rdi = t224;

    // 0x180463017: imul rdi, rax
    rdi = t225;

    // 0x18046301b: xor rdi, rdx
    rdi = t226;

    // 0x180463022: add rsi, rdi
    rsi = t227;

    // 0x180463025: sub rsi, r13
    rsi = t228;

    // 0x180463028: sub rsi, r9
    rsi = v5867;

    // 0x18046302b: sub rsi, r11
    rsi = t229;

    // 0x18046302e: sub rsi, r8
    rsi = v5883;

    // 0x18046303b: add rax, rsi
    rax = t230;

    // 0x18046303e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5124;

    // 0x180463045: add rcx, qword ptr [rbp - 0xa8]
    rcx = t231;

    // 0x18046304c: add rcx, qword ptr [rbp - 0xb8]
    rcx = t232;

    // 0x180463053: add rcx, qword ptr [rbp - 0xb0]
    rcx = t233;

    // 0x18046305a: add rcx, r11
    rcx = t234;

    // 0x18046305d: add rcx, r8
    rcx = v5935;

    // 0x180463060: mov rdx, rcx
    rdx = v5943;

    // 0x18046306d: add rcx, rdx
    rcx = t235;

    // 0x18046307b: add rcx, rax
    rcx = v5955;

    // 0x180463090: mov r13, qword ptr [rbp - 0x60]
    r13 = v3789;

    // 0x180463094: imul rcx, r13
    rcx = t236;

    // 0x180463098: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3720;

    // 0x18046309f: imul rdx, r13
    rdx = t237;

    // 0x1804630ad: mov rax, rdx
    rax = v6009;

    // 0x1804630b0: imul rax, rdi
    rax = t238;

    // 0x1804630b4: add rax, rcx
    rax = t239;

    // 0x1804630bb: imul rsi, r13
    rsi = t240;

    // 0x1804630c9: mov rcx, r9
    rcx = v6035;

    // 0x1804630cc: or rcx, r10
    rcx = v6037;

    // 0x1804630d2: add rcx, r9
    rcx = v6048;

    // 0x1804630dc: add r9, r10
    r9 = v6037;

    // 0x1804630f0: imul rdx, r8
    rdx = t241;

    // 0x180463105: add rsi, rdx
    rsi = t242;

    // 0x180463108: add rcx, rsi
    rcx = v6133;

    // 0x18046310b: add rcx, r11
    rcx = v6141;

    // 0x18046310e: imul r13, rdi
    r13 = t243;

    // 0x180463112: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6149;

    // 0x180463117: sub rdx, rcx
    rdx = t244;

    // 0x18046311a: add rdx, r13
    rdx = t245;

    // 0x18046311d: mov r10, qword ptr [rbp - 0x20]
    r10 = v2833;

    // 0x180463132: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3867;

    // 0x180463136: and edi, r8d
    rdi = t246;

    // 0x180463139: add rdi, rsi
    rdi = t247;

    // 0x18046313c: mov r14, qword ptr [rbp - 0x28]
    r14 = v5290;

    // 0x180463140: mov rsi, r14
    rsi = v6218;

    // 0x180463147: sub rdi, rsi
    rdi = v6210;

    // 0x18046314a: sub rdi, rcx
    rdi = t248;

    // 0x18046314d: add rcx, rax
    rcx = t249;

    // 0x180463150: sub rdx, rsi
    rdx = v6173;

    // 0x180463153: add rcx, rsi
    rcx = v6242;

    // 0x180463156: mov r13, qword ptr [rbp - 0x10]
    r13 = v5414;

    // 0x18046315a: imul rdi, r13
    rdi = t250;

    // 0x18046315e: sub rdx, rdi
    rdx = t251;

    // 0x180463161: add rcx, rdi
    rcx = t252;

    // 0x180463164: or rbx, qword ptr [rbp - 0x40]
    rbx = v5678;

    // 0x18046316c: add rcx, rdx
    rcx = v6280;

    // 0x18046316f: mov rdx, r15
    rdx = v4853;

    // 0x180463172: mov rax, qword ptr [rbp - 0xd0]
    rax = v3854;

    // 0x18046317c: add rdx, rdx
    rdx = v6311;

    // 0x18046317f: lea rsi, [r15 + rax]
    rsi = v6309;

    // 0x180463183: mov rdi, rsi
    rdi = v6326;

    // 0x180463186: sub rsi, rdx
    rsi = v6326;

    // 0x180463189: mov r8, r15
    r8 = v4853;

    // 0x18046318c: mov rdx, r15
    rdx = v4853;

    // 0x180463193: mov r9, rax
    r9 = v6309;

    // 0x1804631b9: mov rax, qword ptr [rbp - 0xe0]
    rax = v4163;

    // 0x1804631c0: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3936;

    // 0x1804631c7: lea r8, [rax + rdi]
    r8 = v6432;

    // 0x1804631cb: add r8, 0x27
    r8 = t253;

    // 0x1804631e3: mov rax, qword ptr [rbp - 0x30]
    rax = v4644;

    // 0x1804631e7: xor al, 1
    rax = t254;

    // 0x1804631e9: or al, dil
    rax = t254;

    // 0x1804631f3: or rdi, r14
    rdi = v6218;

    // 0x1804631fa: movzx r9d, al
    r9 = t255;

    // 0x180463201: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3802;

    // 0x180463208: sub rsi, rdx
    rsi = t256;

    // 0x18046320b: mov r15, rbx
    r15 = v6288;

    // 0x180463212: or rdi, rbx
    rdi = v6288;

    // 0x180463219: add rdi, rdx
    rdi = v6453;

    // 0x18046321c: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3815;

    // 0x180463223: mov r9, rsi
    r9 = v6569;

    // 0x180463226: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3921;

    // 0x18046322d: sub r9, rdx
    r9 = t257;

    // 0x180463230: imul r9, qword ptr [rbp - 0x50]
    r9 = v6575;

    // 0x180463235: add r9, rdx
    r9 = t258;

    // 0x180463242: imul rdx, r9
    rdx = t259;

    // 0x180463246: and r8, r12
    r8 = t260;

    // 0x180463249: mov r9, rsi
    r9 = v6569;

    // 0x18046324c: sub rdx, rsi
    rdx = t261;

    // 0x18046324f: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3720;

    // 0x180463256: imul rdx, rbx
    rdx = t262;

    // 0x18046325a: add r9, rdx
    r9 = t263;

    // 0x180463261: mov rax, qword ptr [rbp - 0xe8]
    rax = v4188;

    // 0x180463268: adc eax, dword ptr [rbp - 0xf0]
    rax = t264;

    // 0x18046326e: shl rax, 0x2a
    rax = t265;

    // 0x180463272: sub r8, r9
    r8 = t266;

    // 0x180463275: add r8, rax
    r8 = t267;

    // 0x180463278: mov rax, qword ptr [rbp - 0xf8]
    rax = v4296;

    // 0x18046327f: shl rax, 0x2a
    rax = t268;

    // 0x180463283: mov r11, qword ptr [rbp - 0x100]
    r11 = v4236;

    // 0x18046328a: sub r11, r9
    r11 = t269;

    // 0x18046328d: add r11, rax
    r11 = t270;

    // 0x180463290: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5166;

    // 0x180463294: imul r8, rsi
    r8 = v6666;

    // 0x180463298: add r9, r8
    r9 = t271;

    // 0x18046329b: add rdx, r8
    rdx = t272;

    // 0x18046329e: sub r11, r8
    r11 = t273;

    // 0x1804632a1: neg rdx
    rdx = t274;

    // 0x1804632a4: mov r8, rdx
    r8 = v6731;

    // 0x1804632ab: add r9, r8
    r9 = v6707;

    // 0x1804632ae: sub r11, r8
    r11 = v6723;

    // 0x1804632b1: sub rdx, r8
    rdx = v6731;

    // 0x1804632b4: imul r11, r13
    r11 = t275;

    // 0x1804632b8: add r9, r11
    r9 = t276;

    // 0x1804632bb: sub rdx, r11
    rdx = t277;

    // 0x1804632c2: add rdx, r9
    rdx = v6773;

    // 0x1804632c5: mov r8, qword ptr [rbp - 0x120]
    r8 = v3600;

    // 0x1804632cc: or r8, qword ptr [rbp - 0x128]
    r8 = t278;

    // 0x1804632d3: or r8, qword ptr [rbp - 0x130]
    r8 = t279;

    // 0x1804632da: mov r9, qword ptr [rbp - 0x98]
    r9 = v3393;

    // 0x1804632e1: mov r8, qword ptr [rbp - 0x38]
    r8 = v5978;

    // 0x1804632f7: setne dil
    rdi = t280;

    // 0x18046330d: mov rdx, rbx
    rdx = v6618;

    // 0x180463310: imul rcx, rbx
    rcx = t281;

    // 0x180463318: mov r13, r10
    r13 = v6181;

    // 0x180463326: mov r11, qword ptr [rbp - 8]
    r11 = v4796;

    // 0x18046332d: mov r12, qword ptr [rbp - 0x160]
    r12 = v2860;

    // 0x180463334: imul rdx, r12
    rdx = t282;

    // 0x180463342: mov r8, rdx
    r8 = v6926;

    // 0x180463345: imul rdx, rcx
    rdx = t283;

    // 0x18046334d: imul rax, r12
    rax = t284;

    // 0x180463363: imul r10, r12
    r10 = t285;

    // 0x180463367: add r10, rdx
    r10 = t286;

    // 0x18046336a: lea r15, [r10 + r11]
    r15 = v6963;

    // 0x18046336e: mov rax, r11
    rax = v6917;

    // 0x180463371: mov r14, rsi
    r14 = v6701;

    // 0x180463374: imul r15, rsi
    r15 = v6971;

    // 0x180463378: imul r12, rcx
    r12 = t287;

    // 0x18046337c: sub rdx, r15
    rdx = t288;

    // 0x18046337f: add rdx, r12
    rdx = t289;

    // 0x180463388: or cl, dil
    rcx = t290;

    // 0x18046338b: movzx r12d, cl
    r12 = t291;

    // 0x18046338f: and r12d, dword ptr [rbp - 0x48]
    r12 = t292;

    // 0x180463393: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3867;

    // 0x180463397: mov rsi, rdi
    rsi = v7022;

    // 0x18046339d: shr rsi, cl
    rsi = t293;

    // 0x1804633a0: mov r13, qword ptr [rbp - 0x28]
    r13 = v5290;

    // 0x1804633a4: mov r11, r13
    r11 = v7035;

    // 0x1804633ab: add r10, rsi
    r10 = t294;

    // 0x1804633ae: sub r10, r15
    r10 = t295;

    // 0x1804633b1: sub r10, r11
    r10 = v7051;

    // 0x1804633b4: mov r9, qword ptr [rbp - 0x10]
    r9 = v5414;

    // 0x1804633b8: imul r10, r9
    r10 = t296;

    // 0x1804633bc: sub rdx, r11
    rdx = v6993;

    // 0x1804633bf: sub rdx, r10
    rdx = t297;

    // 0x1804633c2: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6288;

    // 0x1804633ca: mov rcx, rax
    rcx = v6973;

    // 0x1804633d1: sub rdi, rax
    rdi = v7022;

    // 0x1804633d4: mov rax, qword ptr [rbp - 0x30]
    rax = v6498;

    // 0x1804633dc: sub rsi, rcx
    rsi = v7028;

    // 0x1804633df: sub rsi, rax
    rsi = v7122;

    // 0x1804633e2: imul rsi, r9
    rsi = t298;

    // 0x1804633e6: mov rcx, r9
    rcx = v7067;

    // 0x1804633e9: sub rdi, rax
    rdi = v7108;

    // 0x1804633ec: mov r9, rax
    r9 = v7118;

    // 0x1804633ef: sub rdi, rsi
    rdi = t299;

    // 0x1804633f6: mov rax, rbx
    rax = v7089;

    // 0x1804633f9: or rax, r14
    rax = v6975;

    // 0x1804633fc: or rax, r12
    rax = t300;

    // 0x1804633ff: or rax, r13
    rax = v7175;

    // 0x180463402: mov r14, r13
    r14 = v7035;

    // 0x180463405: or rax, rcx
    rax = t301;

    // 0x180463412: imul r12, rax
    r12 = t302;

    // 0x180463420: add r13, r12
    r13 = t303;

    // 0x180463423: imul r13, qword ptr [rbp - 0x138]
    r13 = t304;

    // 0x18046342b: mov r12, qword ptr [rbp - 0x98]
    r12 = v3393;

    // 0x180463444: imul r8, rcx
    r8 = t305;

    // 0x180463448: add r8, qword ptr [rbp - 0x20]
    r8 = t306;

    // 0x18046344c: add r8, r15
    r8 = t307;

    // 0x18046344f: add r8, r11
    r8 = v7245;

    // 0x180463452: add r8, r10
    r8 = t308;

    // 0x180463455: add rdx, r8
    rdx = v7261;

    // 0x18046346a: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3841;

    // 0x180463471: imul rcx, rdx
    rcx = t309;

    // 0x180463475: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5785;

    // 0x180463480: add rcx, rdx
    rcx = v7290;

    // 0x18046348b: mov rcx, qword ptr [rbp - 8]
    rcx = v6973;

    // 0x18046348f: add rcx, r9
    rcx = v7152;

    // 0x180463492: add rcx, rsi
    rcx = v7138;

    // 0x180463495: add rdi, rcx
    rdi = v7331;

    // 0x1804634a0: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3882;

    // 0x1804634a7: mov rcx, rsi
    rcx = v7358;

    // 0x1804634aa: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3908;

    // 0x1804634b4: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7364;

    // 0x1804634ca: add rdx, rsi
    rdx = v7358;

    // 0x1804634df: add rsi, rdx
    rsi = v7404;

    // 0x1804634f4: imul rcx, rax
    rcx = t310;

    // 0x180463502: add rax, rcx
    rax = t311;

    // 0x18046351f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5094;

    // 0x180463523: imul rax, rdx
    rax = t312;

    // 0x180463531: imul rcx, rdx
    rcx = t313;

    // 0x180463535: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4885;

    // 0x180463539: add rdx, rcx
    rdx = t314;

    // 0x18046353c: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t315;

    // 0x180463544: sub rcx, rdx
    rcx = t316;

    // 0x180463547: mov r9, rdx
    r9 = v7482;

    // 0x18046354a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5361;

    // 0x18046354e: add rsi, rcx
    rsi = t317;

    // 0x18046355b: add rdx, rsi
    rdx = t318;

    // 0x180463562: sub rcx, rdx
    rcx = v7486;

    // 0x18046356f: add rsi, rcx
    rsi = t319;

    // 0x180463572: mov r10, qword ptr [rbp - 0x40]
    r10 = v5678;

    // 0x18046357a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3776;

    // 0x180463581: sub rcx, rsi
    rcx = v7520;

    // 0x180463584: sub rcx, r8
    rcx = t320;

    // 0x180463591: add rdi, rcx
    rdi = t321;

    // 0x180463594: add rax, r8
    rax = t322;

    // 0x180463597: add rax, r9
    rax = t323;

    // 0x18046359a: add rax, rdx
    rax = v7580;

    // 0x18046359d: add rax, rsi
    rax = v7588;

    // 0x1804635aa: add rcx, rax
    rcx = t324;

    // 0x1804635b1: add rcx, rdi
    rcx = v7606;

    // 0x1804635ed: add rax, qword ptr [rbp - 0x58]
    rax = t325;

    // 0x180463603: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6881;

    // 0x180463607: lea rax, [rdi + rcx]
    rax = t326;

    // 0x18046360b: imul rax, qword ptr [rbp - 0x18]
    rax = v7696;

    // 0x180463610: sub rdi, rax
    rdi = t327;

    // 0x18046361d: add rdx, rdi
    rdx = t328;

    // 0x180463624: sub rdi, rdx
    rdi = v7702;

    // 0x180463627: add rcx, rdi
    rcx = t329;

    // 0x18046362a: imul rcx, qword ptr [rbp - 0x10]
    rcx = t330;

    // 0x18046362f: sub rdi, rcx
    rdi = t331;

    // 0x18046363c: add rsi, rdi
    rsi = t332;

    // 0x180463643: sub rdi, rsi
    rdi = v7744;

    // 0x180463646: mov r8, rdi
    r8 = v7766;

    // 0x180463653: add rdi, r8
    rdi = t333;

    // 0x18046365a: add rax, qword ptr [rbp - 0x168]
    rax = t334;

    // 0x180463661: add rax, rdx
    rax = v7790;

    // 0x180463664: add rax, rcx
    rax = t335;

    // 0x180463667: add rax, rsi
    rax = v7806;

    // 0x18046366a: add rax, rdi
    rax = v7814;

    // 0x18046366d: add rax, qword ptr [rbp - 0x38]
    rax = t336;

    // 0x18046367b: add rcx, rax
    rcx = t337;

    // 0x180463685: pop rbp
    rbp = v2057;

    // 0x1803b7317: mov rsp, r12
    rsp = v7218;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6299;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6561;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6793;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7214;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7269;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7302;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7339;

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
    rax = v7408;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7443;

    // 0x180185f47: mov rsi, r9
    rsi = v7902;

    // 0x180185f4a: mov rdi, rcx
    rdi = v7888;

    // 0x180185f57: mov r15, rcx
    r15 = v7888;

    // 0x180185f5e: mov r13, r15
    r13 = v8052;

    // 0x180185f65: mov rbx, r15
    rbx = v8052;

    // 0x180185f6c: mov r12, r13
    r12 = v8058;

    // 0x180185f7b: xor r12, rdi
    r12 = 0x360eafe3aeb92b01;

    // 0x180185f7e: shl rsi, 9
    rsi = t338;

    // 0x180185f82: or rsi, r8
    rsi = t339;

    // 0x180185f99: shr r13, cl
    r13 = 0x29f7c3;

    // 0x180185fa3: xor r15, rdi
    r15 = 0x360eafe3aeb92b01;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186031: xor r8, rax
    r8 = 0x3f0bbcdb66a97f7d;

    // 0x18018603e: imul rax, r12
    rax = 0xfa6609449faf880c;

    // 0x180186049: sub r9, rax
    r9 = 0xfe73c9cd05d0eeba;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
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
    *(uint8_t*)0x7fff001fee7f = t347;
    *(uint8_t*)0x7fff001fee7e = t348;
    *(uint8_t*)0x7fff001fee7d = t349;
    *(uint8_t*)0x7fff001fee7c = t350;
    *(uint8_t*)0x7fff001fee7b = t351;
    *(uint8_t*)0x7fff001fee7a = t352;
    *(uint8_t*)0x7fff001fee79 = t353;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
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
    *(uint8_t*)0x7fff001feebf = t361;
    *(uint8_t*)0x7fff001feebe = t362;
    *(uint8_t*)0x7fff001feebd = t363;
    *(uint8_t*)0x7fff001feebc = t364;
    *(uint8_t*)0x7fff001feebb = t365;
    *(uint8_t*)0x7fff001feeba = t366;
    *(uint8_t*)0x7fff001feeb9 = t367;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t368;
    *(uint8_t*)0x7fff001feec6 = t369;
    *(uint8_t*)0x7fff001feec5 = t370;
    *(uint8_t*)0x7fff001feec4 = t371;
    *(uint8_t*)0x7fff001feec3 = t372;
    *(uint8_t*)0x7fff001feec2 = t373;
    *(uint8_t*)0x7fff001feec1 = t374;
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
    *(uint8_t*)0x7fff001feee7 = t375;
    *(uint8_t*)0x7fff001feee6 = t376;
    *(uint8_t*)0x7fff001feee5 = t377;
    *(uint8_t*)0x7fff001feee4 = t378;
    *(uint8_t*)0x7fff001feee3 = t379;
    *(uint8_t*)0x7fff001feee2 = t380;
    *(uint8_t*)0x7fff001feee1 = t381;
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
    *(uint8_t*)0x7fff001feeff = t382;
    *(uint8_t*)0x7fff001feefe = t383;
    *(uint8_t*)0x7fff001feefd = t384;
    *(uint8_t*)0x7fff001feefc = t385;
    *(uint8_t*)0x7fff001feefb = t386;
    *(uint8_t*)0x7fff001feefa = t387;
    *(uint8_t*)0x7fff001feef9 = t388;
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
    *(uint8_t*)0x7fff001fef0f = t389;
    *(uint8_t*)0x7fff001fef0e = t390;
    *(uint8_t*)0x7fff001fef0d = t391;
    *(uint8_t*)0x7fff001fef0c = t392;
    *(uint8_t*)0x7fff001fef0b = t393;
    *(uint8_t*)0x7fff001fef0a = t394;
    *(uint8_t*)0x7fff001fef09 = t395;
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
    *(uint8_t*)0x7fff001fef37 = t396;
    *(uint8_t*)0x7fff001fef36 = t397;
    *(uint8_t*)0x7fff001fef35 = t398;
    *(uint8_t*)0x7fff001fef34 = t399;
    *(uint8_t*)0x7fff001fef33 = t400;
    *(uint8_t*)0x7fff001fef32 = t401;
    *(uint8_t*)0x7fff001fef31 = t402;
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
    *(uint8_t*)0x7fff001fef67 = t403;
    *(uint8_t*)0x7fff001fef66 = t404;
    *(uint8_t*)0x7fff001fef65 = t405;
    *(uint8_t*)0x7fff001fef64 = t406;
    *(uint8_t*)0x7fff001fef63 = t407;
    *(uint8_t*)0x7fff001fef62 = t408;
    *(uint8_t*)0x7fff001fef61 = t409;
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
    *(uint8_t*)0x7fff001fef7f = t410;
    *(uint8_t*)0x7fff001fef7e = t411;
    *(uint8_t*)0x7fff001fef7d = t412;
    *(uint8_t*)0x7fff001fef7c = t413;
    *(uint8_t*)0x7fff001fef7b = t414;
    *(uint8_t*)0x7fff001fef7a = t415;
    *(uint8_t*)0x7fff001fef79 = t416;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t417;
    *(uint8_t*)0x7fff001fefbe = t418;
    *(uint8_t*)0x7fff001fefbd = t419;
    *(uint8_t*)0x7fff001fefbc = t420;
    *(uint8_t*)0x7fff001fefbb = t421;
    *(uint8_t*)0x7fff001fefba = t422;
    *(uint8_t*)0x7fff001fefb9 = t423;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ebb09: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801c789a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801c78a8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801c78ba: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1801c78cc: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1801c78e1: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18046264b: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18046267d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbb4a1bfb2da975ac;

    // 0x18046269a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa736f0109a15b42;

    // 0x1804626a1: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x1804626ae: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa736f0109a15b41;

    // 0x1804626bc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2911;

    // 0x1804626ca: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2926;

    // 0x1804626ce: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x180462754: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t424;
    *(uint8_t*)0x7fff001fecd6 = t425;
    *(uint8_t*)0x7fff001fecd5 = t426;
    *(uint8_t*)0x7fff001fecd4 = t427;
    *(uint8_t*)0x7fff001fecd3 = t428;
    *(uint8_t*)0x7fff001fecd2 = t429;
    *(uint8_t*)0x7fff001fecd1 = t430;
    *(uint64_t*)0x7fff001fecd0 = v2860;

    // 0x180462783: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t431;
    *(uint8_t*)0x7fff001fedc6 = t432;
    *(uint8_t*)0x7fff001fedc5 = t433;
    *(uint8_t*)0x7fff001fedc4 = t434;
    *(uint8_t*)0x7fff001fedc3 = t435;
    *(uint8_t*)0x7fff001fedc2 = t436;
    *(uint8_t*)0x7fff001fedc1 = t437;
    *(uint64_t*)0x7fff001fedc0 = v3156;

    // 0x1804627c6: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t438;
    *(uint8_t*)0x7fff001fedce = t439;
    *(uint8_t*)0x7fff001fedcd = t440;
    *(uint8_t*)0x7fff001fedcc = t441;
    *(uint8_t*)0x7fff001fedcb = t442;
    *(uint8_t*)0x7fff001fedca = t443;
    *(uint8_t*)0x7fff001fedc9 = t444;
    *(uint64_t*)0x7fff001fedc8 = v3236;

    // 0x1804627f2: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3299;

    // 0x180462872: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t445;
    *(uint8_t*)0x7fff001fed06 = t446;
    *(uint8_t*)0x7fff001fed05 = t447;
    *(uint8_t*)0x7fff001fed04 = t448;
    *(uint8_t*)0x7fff001fed03 = t449;
    *(uint8_t*)0x7fff001fed02 = t450;
    *(uint8_t*)0x7fff001fed01 = t451;
    *(uint64_t*)0x7fff001fed00 = v3431;

    // 0x180462886: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t452;
    *(uint8_t*)0x7fff001fee0e = t453;
    *(uint8_t*)0x7fff001fee0d = t454;
    *(uint8_t*)0x7fff001fee0c = t455;
    *(uint8_t*)0x7fff001fee0b = t456;
    *(uint8_t*)0x7fff001fee0a = t457;
    *(uint8_t*)0x7fff001fee09 = t458;
    *(uint64_t*)0x7fff001fee08 = v3371;

    // 0x1804628de: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t459;
    *(uint8_t*)0x7fff001fed0e = t460;
    *(uint8_t*)0x7fff001fed0d = t461;
    *(uint8_t*)0x7fff001fed0c = t462;
    *(uint8_t*)0x7fff001fed0b = t463;
    *(uint8_t*)0x7fff001fed0a = t464;
    *(uint8_t*)0x7fff001fed09 = t465;
    *(uint64_t*)0x7fff001fed08 = v3562;

    // 0x1804628fc: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t466;
    *(uint8_t*)0x7fff001fed16 = t467;
    *(uint8_t*)0x7fff001fed15 = t468;
    *(uint8_t*)0x7fff001fed14 = t469;
    *(uint8_t*)0x7fff001fed13 = t470;
    *(uint8_t*)0x7fff001fed12 = t471;
    *(uint8_t*)0x7fff001fed11 = t472;
    *(uint64_t*)0x7fff001fed10 = v3600;

    // 0x18046290e: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3276;

    // 0x180462912: and edx, r11d
    *(bytes<0>*)<sym> = t473;

    // 0x180462921: movzx eax, dl
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x180462924: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t476;
    *(uint8_t*)0x7fff001fed96 = t477;
    *(uint8_t*)0x7fff001fed95 = t478;
    *(uint8_t*)0x7fff001fed94 = t479;
    *(uint8_t*)0x7fff001fed93 = t480;
    *(uint8_t*)0x7fff001fed92 = t481;
    *(uint8_t*)0x7fff001fed91 = t482;
    *(uint64_t*)0x7fff001fed90 = v3685;

    // 0x180462936: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0xf8;
    *(uint32_t*)0x7fff001fedac = 0xf8;

    // 0x18046293c: and edx, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x18046293e: or edx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x180462940: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t485;
    *(uint8_t*)0x7fff001feda6 = t486;
    *(uint8_t*)0x7fff001feda5 = t487;
    *(uint8_t*)0x7fff001feda4 = t488;
    *(uint8_t*)0x7fff001feda3 = t489;
    *(uint8_t*)0x7fff001feda2 = t490;
    *(uint8_t*)0x7fff001feda1 = t491;
    *(uint64_t*)0x7fff001feda0 = v3720;

    // 0x180462958: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v3393;

    // 0x180462963: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t492;
    *(uint8_t*)0x7fff001fecce = t493;
    *(uint8_t*)0x7fff001feccd = t494;
    *(uint8_t*)0x7fff001feccc = t495;
    *(uint8_t*)0x7fff001feccb = t496;
    *(uint8_t*)0x7fff001fecca = t497;
    *(uint8_t*)0x7fff001fecc9 = t498;
    *(uint64_t*)0x7fff001fecc8 = v3757;

    // 0x18046296d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x26;
    *(uint8_t*)0x7fff001fed8e = 0x6a;
    *(uint8_t*)0x7fff001fed8d = 0xa1;
    *(uint8_t*)0x7fff001fed8c = 0x56;
    *(uint8_t*)0x7fff001fed8b = 0xbd;
    *(uint8_t*)0x7fff001fed8a = 0xb8;
    *(uint8_t*)0x7fff001fed89 = 0x27;
    *(uint64_t*)0x7fff001fed88 = v3776;

    // 0x180462978: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t499;
    *(uint8_t*)0x7fff001fedd6 = t500;
    *(uint8_t*)0x7fff001fedd5 = t501;
    *(uint8_t*)0x7fff001fedd4 = t502;
    *(uint8_t*)0x7fff001fedd3 = t503;
    *(uint8_t*)0x7fff001fedd2 = t504;
    *(uint8_t*)0x7fff001fedd1 = t505;
    *(uint64_t*)0x7fff001fedd0 = v3789;

    // 0x180462980: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t506;
    *(uint8_t*)0x7fff001fed26 = t507;
    *(uint8_t*)0x7fff001fed25 = t508;
    *(uint8_t*)0x7fff001fed24 = t509;
    *(uint8_t*)0x7fff001fed23 = t510;
    *(uint8_t*)0x7fff001fed22 = t511;
    *(uint8_t*)0x7fff001fed21 = t512;
    *(uint64_t*)0x7fff001fed20 = v3802;

    // 0x18046298e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t513;
    *(uint8_t*)0x7fff001fed1e = t514;
    *(uint8_t*)0x7fff001fed1d = t515;
    *(uint8_t*)0x7fff001fed1c = t516;
    *(uint8_t*)0x7fff001fed1b = t517;
    *(uint8_t*)0x7fff001fed1a = t518;
    *(uint8_t*)0x7fff001fed19 = t519;
    *(uint64_t*)0x7fff001fed18 = v3815;

    // 0x18046299c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t520;
    *(uint8_t*)0x7fff001fecfe = t521;
    *(uint8_t*)0x7fff001fecfd = t522;
    *(uint8_t*)0x7fff001fecfc = t523;
    *(uint8_t*)0x7fff001fecfb = t524;
    *(uint8_t*)0x7fff001fecfa = t525;
    *(uint8_t*)0x7fff001fecf9 = t526;
    *(uint64_t*)0x7fff001fecf8 = v3828;

    // 0x1804629aa: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t527;
    *(uint8_t*)0x7fff001fecf6 = t528;
    *(uint8_t*)0x7fff001fecf5 = t529;
    *(uint8_t*)0x7fff001fecf4 = t530;
    *(uint8_t*)0x7fff001fecf3 = t531;
    *(uint8_t*)0x7fff001fecf2 = t532;
    *(uint8_t*)0x7fff001fecf1 = t533;
    *(uint64_t*)0x7fff001fecf0 = v3841;

    // 0x1804629b8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v3854;

    // 0x1804629cd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t534;
    *(uint8_t*)0x7fff001fedde = t535;
    *(uint8_t*)0x7fff001feddd = t536;
    *(uint8_t*)0x7fff001feddc = t537;
    *(uint8_t*)0x7fff001feddb = t538;
    *(uint8_t*)0x7fff001fedda = t539;
    *(uint8_t*)0x7fff001fedd9 = t540;
    *(uint64_t*)0x7fff001fedd8 = v3869;

    // 0x1804629d8: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3882;

    // 0x1804629e6: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3895;

    // 0x1804629f4: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xb7;
    *(uint8_t*)0x7fff001fecee = 0x52;
    *(uint8_t*)0x7fff001feced = 0xd3;
    *(uint8_t*)0x7fff001fecec = 0x2e;
    *(uint8_t*)0x7fff001feceb = 0x7e;
    *(uint8_t*)0x7fff001fecea = 0xe5;
    *(uint8_t*)0x7fff001fece9 = 0xb8;
    *(uint64_t*)0x7fff001fece8 = v3908;

    // 0x180462a02: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x6e;
    *(uint8_t*)0x7fff001fed2e = 0x69;
    *(uint8_t*)0x7fff001fed2d = 0x11;
    *(uint8_t*)0x7fff001fed2c = 0x67;
    *(uint8_t*)0x7fff001fed2b = 0x76;
    *(uint8_t*)0x7fff001fed2a = 0x9c;
    *(uint8_t*)0x7fff001fed29 = 0x4a;
    *(uint64_t*)0x7fff001fed28 = v3921;

    // 0x180462a24: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x180462a6c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t541;
    *(uint8_t*)0x7fff001fedb6 = t542;
    *(uint8_t*)0x7fff001fedb5 = t543;
    *(uint8_t*)0x7fff001fedb4 = t544;
    *(uint8_t*)0x7fff001fedb3 = t545;
    *(uint8_t*)0x7fff001fedb2 = t546;
    *(uint8_t*)0x7fff001fedb1 = t547;
    *(uint64_t*)0x7fff001fedb0 = v3867;

    // 0x180462a73: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3936;

    // 0x180462a80: cmp rcx, rax
    *(bytes<0>*)<sym> = v4061;

    // 0x180462a83: adc edi, 0
    *(bytes<0>*)<sym> = t548;

    // 0x180462a86: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180462a8a: adc edi, -1
    *(bytes<0>*)<sym> = t549;

    // 0x180462a99: cmp r9, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x180462a9e: adc eax, 0
    *(bytes<0>*)<sym> = t551;

    // 0x180462abf: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t552;
    *(uint8_t*)0x7fff001fed56 = t553;
    *(uint8_t*)0x7fff001fed55 = t554;
    *(uint8_t*)0x7fff001fed54 = t555;
    *(uint8_t*)0x7fff001fed53 = t556;
    *(uint8_t*)0x7fff001fed52 = t557;
    *(uint8_t*)0x7fff001fed51 = t558;
    *(uint64_t*)0x7fff001fed50 = v4163;

    // 0x180462acd: add esi, edx
    *(bytes<0>*)<sym> = t559;

    // 0x180462ad2: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t560;
    *(uint8_t*)0x7fff001fed4e = t561;
    *(uint8_t*)0x7fff001fed4d = t562;
    *(uint8_t*)0x7fff001fed4c = t563;
    *(uint8_t*)0x7fff001fed4b = t564;
    *(uint8_t*)0x7fff001fed4a = t565;
    *(uint8_t*)0x7fff001fed49 = t566;
    *(uint64_t*)0x7fff001fed48 = v4188;

    // 0x180462ad9: shr eax, 0x15
    *(bytes<0>*)<sym> = t567;

    // 0x180462adc: and eax, 1
    *(bytes<0>*)<sym> = t568;

    // 0x180462aec: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t569;
    *(uint8_t*)0x7fff001fed36 = t570;
    *(uint8_t*)0x7fff001fed35 = t571;
    *(uint8_t*)0x7fff001fed34 = t572;
    *(uint8_t*)0x7fff001fed33 = t573;
    *(uint8_t*)0x7fff001fed32 = t574;
    *(uint8_t*)0x7fff001fed31 = t575;
    *(uint64_t*)0x7fff001fed30 = v4236;

    // 0x180462af6: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180462afd: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4269;

    // 0x180462b0f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t576;
    *(uint8_t*)0x7fff001fed3e = t577;
    *(uint8_t*)0x7fff001fed3d = t578;
    *(uint8_t*)0x7fff001fed3c = t579;
    *(uint8_t*)0x7fff001fed3b = t564;
    *(uint8_t*)0x7fff001fed3a = t565;
    *(uint8_t*)0x7fff001fed39 = t566;
    *(uint64_t*)0x7fff001fed38 = v4296;

    // 0x180462b19: shr r15d, 0x15
    *(bytes<0>*)<sym> = t580;

    // 0x180462b1d: and r15d, 1
    *(bytes<0>*)<sym> = t581;

    // 0x180462c26: movzx eax, r15b
    *(bytes<0>*)<sym> = t582;
    *(bytes<0>*)<sym> = t583;

    // 0x180462c2a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t584;
    *(uint8_t*)0x7fff001fee06 = t585;
    *(uint8_t*)0x7fff001fee05 = t586;
    *(uint8_t*)0x7fff001fee04 = t587;
    *(uint8_t*)0x7fff001fee03 = t588;
    *(uint8_t*)0x7fff001fee02 = t589;
    *(uint8_t*)0x7fff001fee01 = t590;
    *(uint64_t*)0x7fff001fee00 = v4644;

    // 0x180462c82: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4760;

    // 0x180462c9e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4796;

    // 0x180462cdd: and r11d, edx
    *(bytes<0>*)<sym> = t591;

    // 0x180462cfa: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t592;
    *(uint8_t*)0x7fff001fedc6 = t593;
    *(uint8_t*)0x7fff001fedc5 = t594;
    *(uint8_t*)0x7fff001fedc4 = t595;
    *(uint8_t*)0x7fff001fedc3 = t596;
    *(uint8_t*)0x7fff001fedc2 = t597;
    *(uint8_t*)0x7fff001fedc1 = t598;
    *(uint64_t*)0x7fff001fedc0 = v4885;

    // 0x180462da5: or esi, r9d
    *(bytes<0>*)<sym> = t599;

    // 0x180462da8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t600;
    *(uint8_t*)0x7fff001fedee = t601;
    *(uint8_t*)0x7fff001feded = t602;
    *(uint8_t*)0x7fff001fedec = t603;
    *(uint8_t*)0x7fff001fedeb = t604;
    *(uint8_t*)0x7fff001fedea = t605;
    *(uint8_t*)0x7fff001fede9 = t606;
    *(uint64_t*)0x7fff001fede8 = v5094;

    // 0x180462dc2: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t607;
    *(uint8_t*)0x7fff001fed76 = t608;
    *(uint8_t*)0x7fff001fed75 = t609;
    *(uint8_t*)0x7fff001fed74 = t610;
    *(uint8_t*)0x7fff001fed73 = t611;
    *(uint8_t*)0x7fff001fed72 = t612;
    *(uint8_t*)0x7fff001fed71 = t613;
    *(uint64_t*)0x7fff001fed70 = v5124;

    // 0x180462de3: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t614;
    *(uint8_t*)0x7fff001fed7e = t615;
    *(uint8_t*)0x7fff001fed7d = t616;
    *(uint8_t*)0x7fff001fed7c = t617;
    *(uint8_t*)0x7fff001fed7b = t618;
    *(uint8_t*)0x7fff001fed7a = t619;
    *(uint8_t*)0x7fff001fed79 = t620;
    *(uint64_t*)0x7fff001fed78 = v5147;

    // 0x180462df3: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5166;

    // 0x180462e4e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x747bf9815382f18b;

    // 0x180462e61: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5290;

    // 0x180462e94: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x28;
    *(uint8_t*)0x7fff001fedce = 0x29;
    *(uint8_t*)0x7fff001fedcd = 0x35;
    *(uint8_t*)0x7fff001fedcc = 0x53;
    *(uint8_t*)0x7fff001fedcb = 0xb7;
    *(uint8_t*)0x7fff001fedca = 0xeb;
    *(uint8_t*)0x7fff001fedc9 = 0x5f;
    *(uint64_t*)0x7fff001fedc8 = v5361;

    // 0x180462eb6: movzx ecx, al
    *(bytes<0>*)<sym> = t621;
    *(bytes<0>*)<sym> = t622;

    // 0x180462eb9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t623;
    *(uint8_t*)0x7fff001fee26 = t624;
    *(uint8_t*)0x7fff001fee25 = t625;
    *(uint8_t*)0x7fff001fee24 = t626;
    *(uint8_t*)0x7fff001fee23 = t627;
    *(uint8_t*)0x7fff001fee22 = t628;
    *(uint8_t*)0x7fff001fee21 = t629;
    *(uint64_t*)0x7fff001fee20 = v5414;

    // 0x180462ec1: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t630;
    *(uint8_t*)0x7fff001fed86 = t631;
    *(uint8_t*)0x7fff001fed85 = t632;
    *(uint8_t*)0x7fff001fed84 = t633;
    *(uint8_t*)0x7fff001fed83 = t634;
    *(uint8_t*)0x7fff001fed82 = t635;
    *(uint8_t*)0x7fff001fed81 = t636;
    *(uint64_t*)0x7fff001fed80 = v5427;

    // 0x180462f99: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5678;

    // 0x180462fe2: cmp r12, rcx
    *(bytes<0>*)<sym> = t637;

    // 0x18046301e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t638;
    *(uint8_t*)0x7fff001fedde = t639;
    *(uint8_t*)0x7fff001feddd = t640;
    *(uint8_t*)0x7fff001feddc = t641;
    *(uint8_t*)0x7fff001feddb = t642;
    *(uint8_t*)0x7fff001fedda = t643;
    *(uint8_t*)0x7fff001fedd9 = t644;
    *(uint64_t*)0x7fff001fedd8 = v5841;

    // 0x180463074: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5785;

    // 0x18046307e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t645;
    *(uint8_t*)0x7fff001fedfe = t646;
    *(uint8_t*)0x7fff001fedfd = t647;
    *(uint8_t*)0x7fff001fedfc = t648;
    *(uint8_t*)0x7fff001fedfb = t649;
    *(uint8_t*)0x7fff001fedfa = t650;
    *(uint8_t*)0x7fff001fedf9 = t651;
    *(uint64_t*)0x7fff001fedf8 = v5978;

    // 0x1804630e2: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804630e9: cmp r9, rcx
    *(bytes<0>*)<sym> = v6072;

    // 0x180463136: and edi, r8d
    *(bytes<0>*)<sym> = t652;

    // 0x1804631ab: cmp rdi, r8
    *(bytes<0>*)<sym> = v6372;

    // 0x1804631b4: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804631f6: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6498;

    // 0x1804631fa: movzx r9d, al
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x18046320e: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6288;

    // 0x18046325d: cmp r8, 0x27
    *(bytes<0>*)<sym> = t655;

    // 0x180463268: adc eax, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t656;

    // 0x1804632e5: mov qword ptr [r9], r8
    *(uint8_t*)0x7fff001fee47 = t657;
    *(uint8_t*)0x7fff001fee46 = t658;
    *(uint8_t*)0x7fff001fee45 = t659;
    *(uint8_t*)0x7fff001fee44 = t660;
    *(uint8_t*)0x7fff001fee43 = t661;
    *(uint8_t*)0x7fff001fee42 = t662;
    *(uint8_t*)0x7fff001fee41 = t663;
    *(uint64_t*)0x7fff001fee40 = v6819;

    // 0x1804632e8: mov qword ptr [r9 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t664;
    *(uint8_t*)0x7fff001fee7e = t665;
    *(uint8_t*)0x7fff001fee7d = t666;
    *(uint8_t*)0x7fff001fee7c = t667;
    *(uint8_t*)0x7fff001fee7b = t668;
    *(uint8_t*)0x7fff001fee7a = t669;
    *(uint8_t*)0x7fff001fee79 = t670;
    *(uint64_t*)0x7fff001fee78 = v6299;

    // 0x1804632ec: mov qword ptr [r9 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x60;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x4;
    *(uint64_t*)0x7fff001feeb8 = v6561;

    // 0x1804632f0: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t671;
    *(uint8_t*)0x7fff001feec6 = t672;
    *(uint8_t*)0x7fff001feec5 = t673;
    *(uint8_t*)0x7fff001feec4 = t674;
    *(uint8_t*)0x7fff001feec3 = t675;
    *(uint8_t*)0x7fff001feec2 = t676;
    *(uint8_t*)0x7fff001feec1 = t677;
    *(uint64_t*)0x7fff001feec0 = v6793;

    // 0x180463314: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t678;
    *(uint8_t*)0x7fff001fedbe = t679;
    *(uint8_t*)0x7fff001fedbd = t680;
    *(uint8_t*)0x7fff001fedbc = t681;
    *(uint8_t*)0x7fff001fedbb = t682;
    *(uint8_t*)0x7fff001fedba = t683;
    *(uint8_t*)0x7fff001fedb9 = t684;
    *(uint64_t*)0x7fff001fedb8 = v6881;

    // 0x180463351: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t685;
    *(uint8_t*)0x7fff001fee16 = t686;
    *(uint8_t*)0x7fff001fee15 = t687;
    *(uint8_t*)0x7fff001fee14 = t688;
    *(uint8_t*)0x7fff001fee13 = t689;
    *(uint8_t*)0x7fff001fee12 = t690;
    *(uint8_t*)0x7fff001fee11 = t691;
    *(uint64_t*)0x7fff001fee10 = v6940;

    // 0x18046338b: movzx r12d, cl
    *(bytes<0>*)<sym> = t692;
    *(bytes<0>*)<sym> = t693;

    // 0x18046338f: and r12d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t694;

    // 0x1804633cd: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6973;

    // 0x180463432: mov qword ptr [r12 + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t695;
    *(uint8_t*)0x7fff001feee6 = t696;
    *(uint8_t*)0x7fff001feee5 = t697;
    *(uint8_t*)0x7fff001feee4 = t698;
    *(uint8_t*)0x7fff001feee3 = t699;
    *(uint8_t*)0x7fff001feee2 = t700;
    *(uint8_t*)0x7fff001feee1 = t701;
    *(uint64_t*)0x7fff001feee0 = v7214;

    // 0x180463458: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t702;
    *(uint8_t*)0x7fff001fef0e = t703;
    *(uint8_t*)0x7fff001fef0d = t704;
    *(uint8_t*)0x7fff001fef0c = t705;
    *(uint8_t*)0x7fff001fef0b = t706;
    *(uint8_t*)0x7fff001fef0a = t707;
    *(uint8_t*)0x7fff001fef09 = t708;
    *(uint64_t*)0x7fff001fef08 = v7269;

    // 0x180463483: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t709;
    *(uint8_t*)0x7fff001fef36 = t710;
    *(uint8_t*)0x7fff001fef35 = t711;
    *(uint8_t*)0x7fff001fef34 = t712;
    *(uint8_t*)0x7fff001fef33 = t713;
    *(uint8_t*)0x7fff001fef32 = t714;
    *(uint8_t*)0x7fff001fef31 = t715;
    *(uint64_t*)0x7fff001fef30 = v7302;

    // 0x180463498: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t716;
    *(uint8_t*)0x7fff001fef66 = t717;
    *(uint8_t*)0x7fff001fef65 = t718;
    *(uint8_t*)0x7fff001fef64 = t719;
    *(uint8_t*)0x7fff001fef63 = t720;
    *(uint8_t*)0x7fff001fef62 = t721;
    *(uint8_t*)0x7fff001fef61 = t722;
    *(uint64_t*)0x7fff001fef60 = v7339;

    // 0x1804634e2: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7408;

    // 0x18046350d: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7443;

    // 0x1804635b4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t723;
    *(uint8_t*)0x7fff001fefde = t724;
    *(uint8_t*)0x7fff001fefdd = t725;
    *(uint8_t*)0x7fff001fefdc = t726;
    *(uint8_t*)0x7fff001fefdb = t727;
    *(uint8_t*)0x7fff001fefda = t728;
    *(uint8_t*)0x7fff001fefd9 = t729;
    *(uint64_t*)0x7fff001fefd8 = v7618;

    // 0x1804635c6: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7637;

    // 0x1804635d8: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7650;

    // 0x1804635f1: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t730;
    *(uint8_t*)0x7fff001feff6 = t731;
    *(uint8_t*)0x7fff001feff5 = t732;
    *(uint8_t*)0x7fff001feff4 = t733;
    *(uint8_t*)0x7fff001feff3 = t734;
    *(uint8_t*)0x7fff001feff2 = t735;
    *(uint8_t*)0x7fff001feff1 = t736;
    *(uint64_t*)0x7fff001feff0 = v7673;

    // 0x1803b731a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x1803b731f;

    // 0x1803b7327: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x1803b732c;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t737;
    *(uint8_t*)0x7fff001feff6 = t738;
    *(uint8_t*)0x7fff001feff5 = t739;
    *(uint8_t*)0x7fff001feff4 = t740;
    *(uint8_t*)0x7fff001feff3 = t741;
    *(uint8_t*)0x7fff001feff2 = t742;
    *(uint8_t*)0x7fff001feff1 = t743;
    *(uint64_t*)0x7fff001feff0 = v7896;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t744;
    *(uint8_t*)0x7fff001fefee = t745;
    *(uint8_t*)0x7fff001fefed = t746;
    *(uint8_t*)0x7fff001fefec = t747;
    *(uint8_t*)0x7fff001fefeb = t748;
    *(uint8_t*)0x7fff001fefea = t749;
    *(uint8_t*)0x7fff001fefe9 = t750;
    *(uint64_t*)0x7fff001fefe8 = v7900;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t751;
    *(uint8_t*)0x7fff001fefe6 = t752;
    *(uint8_t*)0x7fff001fefe5 = t753;
    *(uint8_t*)0x7fff001fefe4 = t754;
    *(uint8_t*)0x7fff001fefe3 = t755;
    *(uint8_t*)0x7fff001fefe2 = t756;
    *(uint8_t*)0x7fff001fefe1 = t757;
    *(uint64_t*)0x7fff001fefe0 = v7920;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7910;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t758;
    *(uint8_t*)0x7fff001fefd6 = t759;
    *(uint8_t*)0x7fff001fefd5 = t760;
    *(uint8_t*)0x7fff001fefd4 = t761;
    *(uint8_t*)0x7fff001fefd3 = t762;
    *(uint8_t*)0x7fff001fefd2 = t763;
    *(uint8_t*)0x7fff001fefd1 = t764;
    *(uint64_t*)0x7fff001fefd0 = v7916;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t765;
    *(uint8_t*)0x7fff001fefce = t766;
    *(uint8_t*)0x7fff001fefcd = t767;
    *(uint8_t*)0x7fff001fefcc = t768;
    *(uint8_t*)0x7fff001fefcb = t769;
    *(uint8_t*)0x7fff001fefca = t770;
    *(uint8_t*)0x7fff001fefc9 = t771;
    *(uint64_t*)0x7fff001fefc8 = v7874;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t772;
    *(uint8_t*)0x7fff001fefc6 = t773;
    *(uint8_t*)0x7fff001fefc5 = t774;
    *(uint8_t*)0x7fff001fefc4 = t775;
    *(uint8_t*)0x7fff001fefc3 = t776;
    *(uint8_t*)0x7fff001fefc2 = t777;
    *(uint8_t*)0x7fff001fefc1 = t778;
    *(uint64_t*)0x7fff001fefc0 = v7908;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xfe73c9cd05d10534: add byte ptr [rax], al
    *(uint8_t*)0xfa6609449faf880c = 0xe8;
```
