# Devirtualized pseudocode — chain bdll_1803c7700

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c7700` |
| seed | `0xae101986fe6e3d07` |
| insns_emulated | `3644` |
| expected_insns | `901` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b3f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 905 |
| raw mem_writes | 6472 |
| stmts after lifting | 2241 |
| constant-only writes before fold | 1059 |
| constant-only writes after fold  | 1059 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 564 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b41
```

## CSE common sub-expressions

```
    t1 = (v2798 & v2796)
    t2 = (0x1c + v2792)
    t3 = (v2820 >> 0x22)
    t4 = (v2818 & v2796)
    t5 = zext<?>(v2857)
    t6 = (v2858 << 0x22)
    t7 = (v2866 | v2842)
    t8 = (v2940 - v2873)
    t9 = (v2990 ^ v2988)
   t10 = (v2992 * v2988)
   t11 = (v3003 >> 0x3c)
   t12 = (v3012 >> 0x20)
   t13 = (v3014 >> (zext<64>(extract<7:0>(v3005)) & 0x3f))
   t14 = (v3030 ^ v3028)
   t15 = (v3032 * v3028)
   t16 = (v3043 >> 0x3c)
   t17 = (v3052 >> 0x20)
   t18 = (v3054 >> (zext<64>(extract<7:0>(v3045)) & 0x3f))
   t19 = (v3021 ^ v2999)
   t20 = (v3068 * v2988)
   t21 = (v3061 ^ v3039)
   t22 = (v3079 * v3028)
   t23 = (v3075 ^ v3086)
   t24 = (v3097 ^ v3090)
   t25 = (v3119 ^ v3106)
   t26 = (v3121 * v3106)
   t27 = (v3132 >> 0x3c)
   t28 = (v3141 >> 0x20)
   t29 = (v3143 >> (zext<64>(extract<7:0>(v3134)) & 0x3f))
   t30 = (v3150 ^ v3128)
   t31 = (v3157 * v3106)
   t32 = (v3164 ^ v3086)
   t33 = (v3186 ^ v3168)
   t34 = (v3188 | v3099)
   t35 = concat(extract<63:8>(v3215), ((v3220 == 1) ? 0x1 : 0x0))
   t36 = (v3226 ^ v3224)
   t37 = (v3228 * v3224)
   t38 = (v3239 >> 0x3c)
   t39 = (v3248 >> 0x20)
   t40 = (v3250 >> (zext<64>(extract<7:0>(v3241)) & 0x3f))
   t41 = (v3257 ^ v3235)
   t42 = (v3264 * v3224)
   t43 = concat(extract<63:8>(v3215), (((v3220 == 1) ? 0x1 : 0x0) & 0x1))
   t44 = (v3271 ^ v3086)
   t45 = concat(0x0, ((v3297 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3304)
   t47 = zext<?>(v3307)
   t48 = (v3349 ^ v3347)
   t49 = (v3353 * v3347)
   t50 = (v3364 >> 0x3c)
   t51 = (v3373 >> 0x20)
   t52 = (v3375 >> (zext<64>(extract<7:0>(v3366)) & 0x3f))
   t53 = (v3382 ^ v3360)
   t54 = (v3389 * v3347)
   t55 = (v3404 ^ v3402)
   t56 = (v3406 * v3402)
   t57 = (v3417 >> 0x3c)
   t58 = (v3426 >> 0x20)
   t59 = (v3428 >> (zext<64>(extract<7:0>(v3419)) & 0x3f))
   t60 = (v3435 ^ v3413)
   t61 = (v3442 * v3402)
   t62 = (v3449 ^ v3400)
   t63 = (v3464 ^ v3462)
   t64 = (v3479 * v3462)
   t65 = (v3490 >> 0x3c)
   t66 = (v3499 >> 0x20)
   t67 = (v3501 >> (zext<64>(extract<7:0>(v3492)) & 0x3f))
   t68 = (v3515 ^ v3453)
   t69 = (v3508 ^ v3486)
   t70 = (v3524 * v3462)
   t71 = (v3531 ^ v3460)
   t72 = (v3553 ^ v3535)
   t73 = (v3555 | v3517)
   t74 = (v3571 ^ v3569)
   t75 = (v3573 * v3569)
   t76 = (v3584 >> 0x3c)
   t77 = (v3593 >> 0x20)
   t78 = (v3595 >> (zext<64>(extract<7:0>(v3586)) & 0x3f))
   t79 = (v3602 ^ v3580)
   t80 = (v3609 * v3569)
   t81 = (v3616 ^ v3460)
   t82 = (v3627 ^ v3620)
   t83 = (v3629 | v3562)
   t84 = concat(0x0, ((v3663 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v3669)
   t86 = (v3677 | v4031)
   t87 = (v4044 | v4062)
   t88 = (v4106 | v3308)
   t89 = (v4115 | v4075)
   t90 = (v4129 * v4122)
   t91 = (v4146 + v4131)
   t92 = (v4156 * v4122)
   t93 = (v4162 + v4158)
   t94 = (v4701 + 0x20)
   t95 = (v4703 & v4711)
   t96 = zext<?>(v4730)
   t97 = (v4731 << 0x22)
   t98 = (v4739 | v4713)
   t99 = (v4753 - v4746)
  t100 = zext<?>(v4780)
  t101 = zext<?>(v4812)
  t102 = zext<?>(v4820)
  t103 = zext<?>(v4828)
  t104 = zext<?>(v4833)
  t105 = concat(0x0, (((~(v4885) & ~(v4889)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v4910)
  t107 = zext<?>(v4921)
  t108 = zext<?>(v4945)
  t109 = zext<?>(v4953)
  t110 = zext<?>(v4961)
  t111 = zext<?>(v4969)
  t112 = zext<?>(v4972)
  t113 = concat(extract<63:8>(v4831), (((~(v4996) & ~(v5000)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5004)
  t115 = concat(extract<63:8>(v5005), ((v5018 == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, ((((~(v4885) & ~(v4889)) == 1) ? 0x1 : 0x0) & ((v5018 == 1) ? 0x1 : 0x0)))
  t117 = concat(0x0, (((((~(v4885) & ~(v4889)) == 1) ? 0x1 : 0x0) & ((v5018 == 1) ? 0x1 : 0x0)) | (((~(v4996) & ~(v5000)) == 1) ? 0x1 : 0x0)))
  t118 = concat(extract<63:8>(v4922), 0x0)
  t119 = concat(extract<63:8>(v5005), 0x1)
  t120 = concat(0x0, extract<7:0>(v4972))
  t121 = concat(0x0, (extract<7:0>(v4972) + (((((~(v4885) & ~(v4889)) == 1) ? 0x1 : 0x0) & ((v5018 == 1) ? 0x1 : 0x0)) | (((~(v4996) & ~(v5000)) == 1) ? 0x1 : 0x0))))
  t122 = zext<?>(v5119)
  t123 = zext<?>(v5128)
  t124 = zext<?>(v5131)
  t125 = zext<?>(v5139)
  t126 = (v5458 ^ v5454)
  t127 = (v5460 * v5454)
  t128 = (v5471 >> 0x3c)
  t129 = (v5480 >> 0x20)
  t130 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
  t131 = (v5489 ^ v5467)
  t132 = (v5505 ^ v5503)
  t133 = (v5507 * v5503)
  t134 = (v5518 >> 0x3c)
  t135 = (v5527 >> 0x20)
  t136 = (v5529 >> (zext<64>(extract<7:0>(v5520)) & 0x3f))
  t137 = (v5496 * v5454)
  t138 = (v5536 ^ v5514)
  t139 = (v5547 * v5503)
  t140 = (v5554 ^ v5543)
  t141 = (v5567 ^ v5565)
  t142 = (v5569 * v5565)
  t143 = (v5580 >> 0x3c)
  t144 = (v5589 >> 0x20)
  t145 = (v5591 >> (zext<64>(extract<7:0>(v5582)) & 0x3f))
  t146 = (v5605 + v5558)
  t147 = (v5598 ^ v5576)
  t148 = (v5615 * v5565)
  t149 = (v5622 ^ v5543)
  t150 = (v5633 ^ v5626)
  t151 = (v5644 ^ v5642)
  t152 = (v5646 * v5642)
  t153 = (v5657 >> 0x3c)
  t154 = (v5666 >> 0x20)
  t155 = (v5668 >> (zext<64>(extract<7:0>(v5659)) & 0x3f))
  t156 = (v5675 ^ v5653)
  t157 = (v5682 * v5642)
  t158 = (v5689 ^ v5543)
  t159 = (v5700 ^ v5693)
  t160 = (v5702 | v5635)
  t161 = concat(0x0, ((v5729 == 1) ? 0x1 : 0x0))
  t162 = (v5735 ^ v5733)
  t163 = (v5737 * v5733)
  t164 = (v5748 >> 0x3c)
  t165 = (v5757 >> 0x20)
  t166 = (v5759 >> (zext<64>(extract<7:0>(v5750)) & 0x3f))
  t167 = (v5766 ^ v5744)
  t168 = (v5773 * v5733)
  t169 = (v5780 ^ v5543)
  t170 = concat(0x0, ((v5806 == 1) ? 0x1 : 0x0))
  t171 = (v5812 ^ v5810)
  t172 = (v5814 * v5810)
  t173 = (v5825 >> 0x3c)
  t174 = (v5834 >> 0x20)
  t175 = (v5836 >> (zext<64>(extract<7:0>(v5827)) & 0x3f))
  t176 = zext<?>(v5863)
  t177 = (v5843 ^ v5821)
  t178 = (v5882 * v5810)
  t179 = (v5889 ^ v3086)
  t180 = (v5607 * v5864)
  t181 = (v5919 - v5913)
  t182 = (v5929 + v5913)
  t183 = (v5900 - v5933)
  t184 = (v5949 + v5941)
  t185 = (v5951 * v3308)
  t186 = (v5967 ^ v5963)
  t187 = (v5969 * v5963)
  t188 = (v5980 >> 0x3c)
  t189 = (v5989 >> 0x20)
  t190 = (v5991 >> (zext<64>(extract<7:0>(v5982)) & 0x3f))
  t191 = (v5959 + v5933)
  t192 = (v5998 ^ v5976)
  t193 = (v6013 * v5963)
  t194 = (v6020 ^ v3460)
  t195 = (v6031 - v6005)
  t196 = (v6045 - v6005)
  t197 = (v6047 - v6041)
  t198 = (v6063 + v6055)
  t199 = (v6065 * v3670)
  t200 = (v6041 + v6131)
  t201 = (v6135 + v6005)
  t202 = (v6124 - v6005)
  t203 = (v6145 - v6041)
  t204 = (v6153 - v6131)
  t205 = (v6169 - v6137)
  t206 = (v6161 - v6179)
  t207 = (v6191 + v6183)
  t208 = (v6137 + v4208)
  t209 = (v6201 + v6179)
  t210 = (v6217 + v6209)
  t211 = (v5965 - v6252)
  t212 = (v6314 & v6312)
  t213 = (v6316 + v6316)
  t214 = (v6312 + v5456)
  t215 = (v6331 - v6323)
  t216 = (v6349 & v6351)
  t217 = (v6339 & v6351)
  t218 = (v6341 & v6351)
  t219 = (v6376 >> 0x22)
  t220 = (v6374 >> 0x21)
  t221 = zext<?>(v6392)
  t222 = concat(0x0, (((~(v6409) & ~(v6413)) == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v6417)
  t224 = zext<?>(v6457)
  t225 = zext<?>(v6466)
  t226 = zext<?>(v6475)
  t227 = (v6476 << 0x22)
  t228 = (v6484 | v6367)
  t229 = (v6510 | v6527)
  t230 = (v6529 | v4075)
  t231 = (v6543 - v6491)
  t232 = (v6553 * v6545)
  t233 = -(v6491)
  t234 = (v6491 + v6555)
  t235 = (v6561 - v6555)
  t236 = (v6545 - v6555)
  t237 = (v6569 + v6595)
  t238 = (v6585 - v6595)
  t239 = (v6649 - v6642)
  t240 = (v6659 + v6651)
  t241 = (v6669 * v6661)
  t242 = (v6677 + v6675)
  t243 = (v6679 - v6642)
  t244 = (v6687 - v6671)
  t245 = (v6703 + v6695)
  t246 = (v6661 - v6671)
  t247 = (v6671 + v6642)
  t248 = (v6713 - v6729)
  t249 = (v6721 + v6729)
  t250 = (v6749 + v6741)
  t251 = (v6806 | v6527)
  t252 = (v6813 | v6822)
  t253 = (v6840 * v6838)
  t254 = (v6846 + v6842)
  t255 = (v6848 * v4284)
  t256 = (v6871 - v6675)
  t257 = (v6536 * v6873)
  t258 = (v6885 - v6675)
  t259 = (v6881 + v6675)
  t260 = (v6887 - v6881)
  t261 = (v6873 - v6881)
  t262 = (v6895 + v6913)
  t263 = (v6905 - v6913)
  t264 = (v7024 + v5893)
  t265 = (v7032 * v6820)
  t266 = (v7042 - v7049)
  t267 = (v7061 + v7053)
  t268 = (v7071 + v7049)
  t269 = (v7063 * v6822)
  t270 = (v7073 + v7081)
  t271 = (v6024 + v7106)
  t272 = (v7122 - v7118)
  t273 = (v7138 + v7130)
  t274 = (v7140 * v3670)
  t275 = (v7154 + v7148)
  t276 = (v7237 * v6820)
  t277 = (v7231 - v7245)
  t278 = (v7257 + v7249)
  t279 = (v7259 * v6822)
  t280 = (v7249 - v7267)
  t281 = (v7279 + v7271)
  t282 = (v7271 - v7289)
  t283 = (v7301 + v7293)
  t284 = (v7315 + v7245)
  t285 = (v7323 + v7267)
  t286 = (v7331 + v7289)
  t287 = (v7355 + v7347)
  t288 = (v7357 + v6233)
  t289 = (v7591 * v7589)
  t290 = (v7597 >> 0x20)
  t291 = (v7606 >> 0x3c)
  t292 = (v7599 >> (zext<64>(extract<7:0>(v7608)) & 0x3f))
  t293 = (v7593 ^ v7615)
  t294 = (v7653 * v7589)
  t295 = (v7660 ^ v7427)
  t296 = (v7715 * v7664)
  t297 = (v7721 ^ v7717)
  t298 = zext<?>(v7743)
  t299 = (v7753 * v7664)
  t300 = (v7759 ^ v7755)
  t301 = (((~(v7808) & ~(v7812)) == 1) ? v7761 : v7804)
  t302 = (v7816 * v7664)
  t303 = (v7822 ^ v7427)
  t304 = (v7835 ^ v7818)
  t305 = (v7849 * v7664)
  t306 = (v7855 - v7851)
  t307 = extract<63:56>(v2059)
  t308 = extract<55:48>(v2059)
  t309 = extract<47:40>(v2059)
  t310 = extract<39:32>(v2059)
  t311 = extract<31:24>(v2059)
  t312 = extract<23:16>(v2059)
  t313 = extract<15:8>(v2059)
  t314 = extract<63:56>(v2050)
  t315 = extract<55:48>(v2050)
  t316 = extract<47:40>(v2050)
  t317 = extract<39:32>(v2050)
  t318 = extract<31:24>(v2050)
  t319 = extract<23:16>(v2050)
  t320 = extract<15:8>(v2050)
  t321 = extract<63:56>(v2056)
  t322 = extract<55:48>(v2056)
  t323 = extract<47:40>(v2056)
  t324 = extract<39:32>(v2056)
  t325 = extract<31:24>(v2056)
  t326 = extract<23:16>(v2056)
  t327 = extract<15:8>(v2056)
  t328 = extract<63:56>(v2048)
  t329 = extract<55:48>(v2048)
  t330 = extract<47:40>(v2048)
  t331 = extract<39:32>(v2048)
  t332 = extract<31:24>(v2048)
  t333 = extract<23:16>(v2048)
  t334 = extract<15:8>(v2048)
  t335 = extract<63:56>(v2049)
  t336 = extract<55:48>(v2049)
  t337 = extract<47:40>(v2049)
  t338 = extract<39:32>(v2049)
  t339 = extract<31:24>(v2049)
  t340 = extract<23:16>(v2049)
  t341 = extract<15:8>(v2049)
  t342 = extract<63:56>(v2055)
  t343 = extract<55:48>(v2055)
  t344 = extract<47:40>(v2055)
  t345 = extract<39:32>(v2055)
  t346 = extract<31:24>(v2055)
  t347 = extract<23:16>(v2055)
  t348 = extract<15:8>(v2055)
  t349 = extract<63:56>(v2054)
  t350 = extract<55:48>(v2054)
  t351 = extract<47:40>(v2054)
  t352 = extract<39:32>(v2054)
  t353 = extract<31:24>(v2054)
  t354 = extract<23:16>(v2054)
  t355 = extract<15:8>(v2054)
  t356 = extract<63:56>(v2051)
  t357 = extract<55:48>(v2051)
  t358 = extract<47:40>(v2051)
  t359 = extract<39:32>(v2051)
  t360 = extract<31:24>(v2051)
  t361 = extract<23:16>(v2051)
  t362 = extract<15:8>(v2051)
  t363 = extract<63:56>(v2247)
  t364 = extract<55:48>(v2247)
  t365 = extract<47:40>(v2247)
  t366 = extract<39:32>(v2247)
  t367 = extract<31:24>(v2247)
  t368 = extract<23:16>(v2247)
  t369 = extract<15:8>(v2247)
  t370 = extract<63:56>(v2058)
  t371 = extract<55:48>(v2058)
  t372 = extract<47:40>(v2058)
  t373 = extract<39:32>(v2058)
  t374 = extract<31:24>(v2058)
  t375 = extract<23:16>(v2058)
  t376 = extract<15:8>(v2058)
  t377 = extract<63:56>(v2053)
  t378 = extract<55:48>(v2053)
  t379 = extract<47:40>(v2053)
  t380 = extract<39:32>(v2053)
  t381 = extract<31:24>(v2053)
  t382 = extract<23:16>(v2053)
  t383 = extract<15:8>(v2053)
  t384 = extract<63:56>(v2057)
  t385 = extract<55:48>(v2057)
  t386 = extract<47:40>(v2057)
  t387 = extract<39:32>(v2057)
  t388 = extract<31:24>(v2057)
  t389 = extract<23:16>(v2057)
  t390 = extract<15:8>(v2057)
  t391 = extract<63:56>(v2800)
  t392 = extract<55:48>(v2800)
  t393 = extract<47:40>(v2800)
  t394 = extract<39:32>(v2800)
  t395 = extract<31:24>(v2800)
  t396 = extract<23:16>(v2800)
  t397 = extract<15:8>(v2800)
  t398 = extract<63:56>(v2824)
  t399 = extract<55:48>(v2824)
  t400 = extract<47:40>(v2824)
  t401 = extract<39:32>(v2824)
  t402 = extract<31:24>(v2824)
  t403 = extract<23:16>(v2824)
  t404 = extract<15:8>(v2824)
  t405 = (v2842 - 0x1c)
  t406 = (extract<31:0>(v2824) + zext<?>(v2851))
  t407 = extract<63:56>(v2873)
  t408 = extract<55:48>(v2873)
  t409 = extract<47:40>(v2873)
  t410 = extract<39:32>(v2873)
  t411 = extract<31:24>(v2873)
  t412 = extract<23:16>(v2873)
  t413 = extract<15:8>(v2873)
  t414 = extract<63:56>(v2950)
  t415 = extract<55:48>(v2950)
  t416 = extract<47:40>(v2950)
  t417 = extract<39:32>(v2950)
  t418 = extract<31:24>(v2950)
  t419 = extract<23:16>(v2950)
  t420 = extract<15:8>(v2950)
  t421 = extract<63:56>(v2822)
  t422 = extract<55:48>(v2822)
  t423 = extract<47:40>(v2822)
  t424 = extract<39:32>(v2822)
  t425 = extract<31:24>(v2822)
  t426 = extract<23:16>(v2822)
  t427 = extract<15:8>(v2822)
  t428 = extract<63:56>(v3086)
  t429 = extract<55:48>(v3086)
  t430 = extract<47:40>(v3086)
  t431 = extract<39:32>(v3086)
  t432 = extract<31:24>(v3086)
  t433 = extract<23:16>(v3086)
  t434 = extract<15:8>(v3086)
  t435 = (v3282 - v3289)
  t436 = (((v3220 == 1) ? 0x1 : 0x0) & 0x1)
  t437 = zext<?>(v3303)
  t438 = (extract<31:0>(v3301) & v3304)
  t439 = extract<63:56>(v3308)
  t440 = extract<55:48>(v3308)
  t441 = extract<47:40>(v3308)
  t442 = extract<39:32>(v3308)
  t443 = extract<31:24>(v3307)
  t444 = extract<23:16>(v3307)
  t445 = extract<15:8>(v3307)
  t446 = extract<63:56>(v3351)
  t447 = extract<55:48>(v3351)
  t448 = extract<47:40>(v3351)
  t449 = extract<39:32>(v3351)
  t450 = extract<31:24>(v3351)
  t451 = extract<23:16>(v3351)
  t452 = extract<15:8>(v3351)
  t453 = extract<63:56>(v3460)
  t454 = extract<55:48>(v3460)
  t455 = extract<47:40>(v3460)
  t456 = extract<39:32>(v3460)
  t457 = extract<31:24>(v3460)
  t458 = extract<23:16>(v3460)
  t459 = extract<15:8>(v3460)
  t460 = (extract<31:0>(v3667) & 0x1)
  t461 = extract<63:56>(v3670)
  t462 = extract<55:48>(v3670)
  t463 = extract<47:40>(v3670)
  t464 = extract<39:32>(v3670)
  t465 = extract<31:24>(v3669)
  t466 = extract<23:16>(v3669)
  t467 = extract<15:8>(v3669)
  t468 = extract<63:56>(v4044)
  t469 = extract<55:48>(v4044)
  t470 = extract<47:40>(v4044)
  t471 = extract<39:32>(v4044)
  t472 = extract<31:24>(v4044)
  t473 = extract<23:16>(v4044)
  t474 = extract<15:8>(v4044)
  t475 = extract<63:56>(v4075)
  t476 = extract<55:48>(v4075)
  t477 = extract<47:40>(v4075)
  t478 = extract<39:32>(v4075)
  t479 = extract<31:24>(v4075)
  t480 = extract<23:16>(v4075)
  t481 = extract<15:8>(v4075)
  t482 = extract<63:56>(v4122)
  t483 = extract<55:48>(v4122)
  t484 = extract<47:40>(v4122)
  t485 = extract<39:32>(v4122)
  t486 = extract<31:24>(v4122)
  t487 = extract<23:16>(v4122)
  t488 = extract<15:8>(v4122)
  t489 = extract<63:56>(v4234)
  t490 = extract<55:48>(v4234)
  t491 = extract<47:40>(v4234)
  t492 = extract<39:32>(v4234)
  t493 = extract<31:24>(v4234)
  t494 = extract<23:16>(v4234)
  t495 = extract<15:8>(v4234)
  t496 = extract<63:56>(v4247)
  t497 = extract<55:48>(v4247)
  t498 = extract<47:40>(v4247)
  t499 = extract<39:32>(v4247)
  t500 = extract<31:24>(v4247)
  t501 = extract<23:16>(v4247)
  t502 = extract<15:8>(v4247)
  t503 = extract<63:56>(v4271)
  t504 = extract<55:48>(v4271)
  t505 = extract<47:40>(v4271)
  t506 = extract<39:32>(v4271)
  t507 = extract<31:24>(v4271)
  t508 = extract<23:16>(v4271)
  t509 = extract<15:8>(v4271)
  t510 = extract<63:56>(v4297)
  t511 = extract<55:48>(v4297)
  t512 = extract<47:40>(v4297)
  t513 = extract<39:32>(v4297)
  t514 = extract<31:24>(v4297)
  t515 = extract<23:16>(v4297)
  t516 = extract<15:8>(v4297)
  t517 = extract<63:56>(v4310)
  t518 = extract<55:48>(v4310)
  t519 = extract<47:40>(v4310)
  t520 = extract<39:32>(v4310)
  t521 = extract<31:24>(v4310)
  t522 = extract<23:16>(v4310)
  t523 = extract<15:8>(v4310)
  t524 = (v4713 - v2800)
  t525 = (extract<31:0>(v4728) + zext<?>(v4722))
  t526 = extract<31:0>(v4771)
  t527 = (v4780 & 0x1fff)
  t528 = extract<31:0>(v4783)
  t529 = (v4828 >> 0xd)
  t530 = -(extract<15:0>(v4812))
  t531 = (v4833 + extract<31:0>(v4891))
  t532 = (v4910 & 0x1fff)
  t533 = (0x1fff & v4910)
  t534 = (v4910 << 0xd)
  t535 = (v4953 | v4820)
  t536 = extract<31:0>(v4831)
  t537 = (v4969 >> 0x1a)
  t538 = -(extract<15:0>(v4921))
  t539 = (v5004 & 0x1fff)
  t540 = (v4961 & 0x3ffffff)
  t541 = (extract<7:0>(v4972) + (((((~(v4885) & ~(v4889)) == 1) ? 0x1 : 0x0) & ((v5018 == 1) ? 0x1 : 0x0)) | (((~(v4996) & ~(v5000)) == 1) ? 0x1 : 0x0)))
  t542 = zext<?>(v5127)
  t543 = (v5128 << 0x1a)
  t544 = (v5119 | v5131)
  t545 = extract<31:24>(v5139)
  t546 = extract<23:16>(v5139)
  t547 = extract<15:8>(v5139)
  t548 = extract<7:0>(v5139)
  t549 = (v5784 - v5791)
  t550 = (extract<31:0>(v5808) & extract<31:0>(v5731))
  t551 = extract<63:56>(v5864)
  t552 = extract<55:48>(v5864)
  t553 = extract<47:40>(v5864)
  t554 = extract<39:32>(v5864)
  t555 = extract<31:24>(v5863)
  t556 = extract<23:16>(v5863)
  t557 = extract<15:8>(v5863)
  t558 = extract<63:56>(v5893)
  t559 = extract<55:48>(v5893)
  t560 = extract<47:40>(v5893)
  t561 = extract<39:32>(v5893)
  t562 = extract<31:24>(v5893)
  t563 = extract<23:16>(v5893)
  t564 = extract<15:8>(v5893)
  t565 = extract<63:56>(v6233)
  t566 = extract<55:48>(v6233)
  t567 = extract<47:40>(v6233)
  t568 = extract<39:32>(v6233)
  t569 = extract<31:24>(v6233)
  t570 = extract<23:16>(v6233)
  t571 = extract<15:8>(v6233)
  t572 = (extract<31:0>(v6385) & 0x18042310)
  t573 = (v6367 - v6360)
  t574 = (extract<31:0>(v6415) | v6392)
  t575 = (v6360 - v6353)
  t576 = extract<63:56>(v6304)
  t577 = extract<55:48>(v6304)
  t578 = extract<47:40>(v6304)
  t579 = extract<39:32>(v6304)
  t580 = extract<31:24>(v6304)
  t581 = extract<23:16>(v6304)
  t582 = extract<15:8>(v6304)
  t583 = (extract<31:0>(v6378) + zext<?>(v6427))
  t584 = (v6457 - v6417)
  t585 = (v6466 + 0x2c021188)
  t586 = extract<63:56>(v6621)
  t587 = extract<55:48>(v6621)
  t588 = extract<47:40>(v6621)
  t589 = extract<39:32>(v6621)
  t590 = extract<31:24>(v6621)
  t591 = extract<23:16>(v6621)
  t592 = extract<15:8>(v6621)
  t593 = extract<63:56>(v6765)
  t594 = extract<55:48>(v6765)
  t595 = extract<47:40>(v6765)
  t596 = extract<39:32>(v6765)
  t597 = extract<31:24>(v6765)
  t598 = extract<23:16>(v6765)
  t599 = extract<15:8>(v6765)
  t600 = extract<63:56>(v6856)
  t601 = extract<55:48>(v6856)
  t602 = extract<47:40>(v6856)
  t603 = extract<39:32>(v6856)
  t604 = extract<31:24>(v6856)
  t605 = extract<23:16>(v6856)
  t606 = extract<15:8>(v6856)
  t607 = extract<63:56>(v6937)
  t608 = extract<55:48>(v6937)
  t609 = extract<47:40>(v6937)
  t610 = extract<39:32>(v6937)
  t611 = extract<31:24>(v6937)
  t612 = extract<23:16>(v6937)
  t613 = extract<15:8>(v6937)
  t614 = extract<63:56>(v7085)
  t615 = extract<55:48>(v7085)
  t616 = extract<47:40>(v7085)
  t617 = extract<39:32>(v7085)
  t618 = extract<31:24>(v7085)
  t619 = extract<23:16>(v7085)
  t620 = extract<15:8>(v7085)
  t621 = extract<63:56>(v7162)
  t622 = extract<55:48>(v7162)
  t623 = extract<47:40>(v7162)
  t624 = extract<39:32>(v7162)
  t625 = extract<31:24>(v7162)
  t626 = extract<23:16>(v7162)
  t627 = extract<15:8>(v7162)
  t628 = extract<63:56>(v7421)
  t629 = extract<55:48>(v7421)
  t630 = extract<47:40>(v7421)
  t631 = extract<39:32>(v7421)
  t632 = extract<31:24>(v7421)
  t633 = extract<23:16>(v7421)
  t634 = extract<15:8>(v7421)
  t635 = extract<63:56>(v7425)
  t636 = extract<55:48>(v7425)
  t637 = extract<47:40>(v7425)
  t638 = extract<39:32>(v7425)
  t639 = extract<31:24>(v7425)
  t640 = extract<23:16>(v7425)
  t641 = extract<15:8>(v7425)
  t642 = extract<63:56>(v7445)
  t643 = extract<55:48>(v7445)
  t644 = extract<47:40>(v7445)
  t645 = extract<39:32>(v7445)
  t646 = extract<31:24>(v7445)
  t647 = extract<23:16>(v7445)
  t648 = extract<15:8>(v7445)
  t649 = extract<63:56>(v7441)
  t650 = extract<55:48>(v7441)
  t651 = extract<47:40>(v7441)
  t652 = extract<39:32>(v7441)
  t653 = extract<31:24>(v7441)
  t654 = extract<23:16>(v7441)
  t655 = extract<15:8>(v7441)
  t656 = extract<63:56>(v7399)
  t657 = extract<55:48>(v7399)
  t658 = extract<47:40>(v7399)
  t659 = extract<39:32>(v7399)
  t660 = extract<31:24>(v7399)
  t661 = extract<23:16>(v7399)
  t662 = extract<15:8>(v7399)
  t663 = extract<63:56>(v7455)
  t664 = extract<55:48>(v7455)
  t665 = extract<47:40>(v7455)
  t666 = extract<39:32>(v7455)
  t667 = extract<31:24>(v7455)
  t668 = extract<23:16>(v7455)
  t669 = extract<15:8>(v7455)
  t670 = extract<63:56>(v7433)
  t671 = extract<55:48>(v7433)
  t672 = extract<47:40>(v7433)
  t673 = extract<39:32>(v7433)
  t674 = extract<31:24>(v7433)
  t675 = extract<23:16>(v7433)
  t676 = extract<15:8>(v7433)
  t677 = extract<63:56>(v7581)
  t678 = extract<55:48>(v7581)
  t679 = extract<47:40>(v7581)
  t680 = extract<39:32>(v7581)
  t681 = extract<31:24>(v7581)
  t682 = extract<23:16>(v7581)
  t683 = extract<15:8>(v7581)
  t684 = extract<63:56>(v7583)
  t685 = extract<55:48>(v7583)
  t686 = extract<47:40>(v7583)
  t687 = extract<39:32>(v7583)
  t688 = extract<31:24>(v7583)
  t689 = extract<23:16>(v7583)
  t690 = extract<15:8>(v7583)
  t691 = extract<31:0>(v7723)
  t692 = -(v7770)
  t693 = extract<63:56>(v7427)
  t694 = extract<55:48>(v7427)
  t695 = extract<47:40>(v7427)
  t696 = extract<39:32>(v7427)
  t697 = extract<31:24>(v7427)
  t698 = extract<23:16>(v7427)
  t699 = extract<15:8>(v7427)
  t700 = extract<7:0>(v7851)
  t701 = (0x2 * extract<7:0>(v7851))
  t702 = (0x3 * extract<7:0>(v7851))
  t703 = (0x4 * extract<7:0>(v7851))
  t704 = (0x5 * extract<7:0>(v7851))
  t705 = (0x6 * extract<7:0>(v7851))
  t706 = (0x7 * extract<7:0>(v7851))
  t707 = (0x8 * extract<7:0>(v7851))
  t708 = (0x9 * extract<7:0>(v7851))
  t709 = (0xa * extract<7:0>(v7851))
  t710 = (0xb * extract<7:0>(v7851))
  t711 = (0xc * extract<7:0>(v7851))
  t712 = (0xd * extract<7:0>(v7851))
  t713 = (0xe * extract<7:0>(v7851))
  t714 = (0xf * extract<7:0>(v7851))
  t715 = (0x10 * extract<7:0>(v7851))
  t716 = (0x11 * extract<7:0>(v7851))
  t717 = (0x12 * extract<7:0>(v7851))
  t718 = (0x13 * extract<7:0>(v7851))
  t719 = (0x14 * extract<7:0>(v7851))
  t720 = (0x15 * extract<7:0>(v7851))
  t721 = (0x16 * extract<7:0>(v7851))
  t722 = (0x17 * extract<7:0>(v7851))
  t723 = (0x18 * extract<7:0>(v7851))
  t724 = (0x19 * extract<7:0>(v7851))
  t725 = (0x1a * extract<7:0>(v7851))
  t726 = (0x1b * extract<7:0>(v7851))
  t727 = (0x1c * extract<7:0>(v7851))
  t728 = (0x1d * extract<7:0>(v7851))
  t729 = (0x1e * extract<7:0>(v7851))
  t730 = (0x1f * extract<7:0>(v7851))
  t731 = (0x20 * extract<7:0>(v7851))
  t732 = (0x21 * extract<7:0>(v7851))
  t733 = (0x22 * extract<7:0>(v7851))
  t734 = (0x23 * extract<7:0>(v7851))
  t735 = (0x24 * extract<7:0>(v7851))
  t736 = (0x25 * extract<7:0>(v7851))
  t737 = (0x26 * extract<7:0>(v7851))
  t738 = (0x27 * extract<7:0>(v7851))
  t739 = (0x28 * extract<7:0>(v7851))
  t740 = (0x29 * extract<7:0>(v7851))
  t741 = (0x2a * extract<7:0>(v7851))
  t742 = (0x2b * extract<7:0>(v7851))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801e3494: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181093d9f: mov rbp, rsp
    rbp = v2770;

    // 0x181093da9: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x181093db1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x181093dc3: mov rax, rcx
    rax = v2792;

    // 0x181093dc6: and rax, rdx
    rax = t1;

    // 0x181093dcd: lea rax, [rcx + 0x1c]
    rax = t2;

    // 0x181093dd1: mov r13, rcx
    r13 = v2792;

    // 0x181093dd4: mov r9, rcx
    r9 = v2792;

    // 0x181093dd7: shr r13, 0x22
    r13 = t3;

    // 0x181093ddf: and rax, rdx
    rax = t4;

    // 0x181093de6: adc r13d, 0
    r13 = t5;

    // 0x181093dea: shl r13, 0x22
    r13 = t6;

    // 0x181093dee: or r13, rax
    r13 = t7;

    // 0x181093e27: sub rax, r13
    rax = t8;

    // 0x181093e2a: imul rax, rcx
    rax = v2942;

    // 0x181093e35: mov r11, rcx
    r11 = v2938;

    // 0x181093e4a: mov r15, rcx
    r15 = v2984;

    // 0x181093e57: mov rsi, r9
    rsi = v2822;

    // 0x181093e5a: xor rsi, rdx
    rsi = t9;

    // 0x181093e5d: imul rsi, rdx
    rsi = t10;

    // 0x181093e61: mov rcx, rsi
    rcx = v2999;

    // 0x181093e64: shr rcx, 0x3c
    rcx = t11;

    // 0x181093e68: mov rax, rsi
    rax = v2999;

    // 0x181093e6b: shr rax, 0x20
    rax = t12;

    // 0x181093e6f: shr rax, cl
    rax = t13;

    // 0x181093e7c: mov r8, r9
    r8 = v2822;

    // 0x181093e7f: xor r8, rdi
    r8 = t14;

    // 0x181093e82: imul r8, rdi
    r8 = t15;

    // 0x181093e86: mov rcx, r8
    rcx = v3039;

    // 0x181093e89: shr rcx, 0x3c
    rcx = t16;

    // 0x181093e8d: mov r10, r8
    r10 = v3039;

    // 0x181093e90: shr r10, 0x20
    r10 = t17;

    // 0x181093e94: shr r10, cl
    r10 = t18;

    // 0x181093e97: xor rax, rsi
    rax = t19;

    // 0x181093e9a: imul rax, rdx
    rax = t20;

    // 0x181093e9e: xor r10, r8
    r10 = t21;

    // 0x181093ea1: imul r10, rdi
    r10 = t22;

    // 0x181093ea5: xor rax, r10
    rax = t23;

    // 0x181093eb2: xor rdx, rax
    rdx = t24;

    // 0x181093ec3: mov rsi, r9
    rsi = v2822;

    // 0x181093ec6: xor rsi, rax
    rsi = t25;

    // 0x181093ec9: imul rsi, rax
    rsi = t26;

    // 0x181093ecd: mov rcx, rsi
    rcx = v3128;

    // 0x181093ed0: shr rcx, 0x3c
    rcx = t27;

    // 0x181093ed4: mov rdi, rsi
    rdi = v3128;

    // 0x181093ed7: shr rdi, 0x20
    rdi = t28;

    // 0x181093edb: shr rdi, cl
    rdi = t29;

    // 0x181093ede: xor rdi, rsi
    rdi = t30;

    // 0x181093ee1: imul rdi, rax
    rdi = t31;

    // 0x181093ee5: xor rdi, r10
    rdi = t32;

    // 0x181093ef6: xor rax, rdi
    rax = t33;

    // 0x181093f03: or rax, rdx
    rax = t34;

    // 0x181093f06: sete al
    rax = t35;

    // 0x181093f13: mov rdi, r9
    rdi = v2822;

    // 0x181093f16: xor rdi, rdx
    rdi = t36;

    // 0x181093f19: imul rdi, rdx
    rdi = t37;

    // 0x181093f1d: mov rcx, rdi
    rcx = v3235;

    // 0x181093f20: shr rcx, 0x3c
    rcx = t38;

    // 0x181093f24: mov r8, rdi
    r8 = v3235;

    // 0x181093f27: shr r8, 0x20
    r8 = t39;

    // 0x181093f2b: shr r8, cl
    r8 = t40;

    // 0x181093f2e: xor r8, rdi
    r8 = t41;

    // 0x181093f31: imul r8, rdx
    r8 = t42;

    // 0x181093f35: and al, r11b
    rax = t43;

    // 0x181093f38: xor r8, r10
    r8 = t44;

    // 0x181093f4e: sete r13b
    r13 = t45;

    // 0x181093f52: movzx eax, al
    rax = t46;

    // 0x181093f55: and r13d, eax
    r13 = t47;

    // 0x181093f70: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181093f7f: mov rdx, rcx
    rdx = v3345;

    // 0x181093f82: mov r9, rcx
    r9 = v3345;

    // 0x181093f85: xor rdx, rax
    rdx = t48;

    // 0x181093f88: imul rdx, rax
    rdx = t49;

    // 0x181093f8c: mov rcx, rdx
    rcx = v3360;

    // 0x181093f8f: shr rcx, 0x3c
    rcx = t50;

    // 0x181093f93: mov rdi, rdx
    rdi = v3360;

    // 0x181093f96: shr rdi, 0x20
    rdi = t51;

    // 0x181093f9a: shr rdi, cl
    rdi = t52;

    // 0x181093f9d: xor rdi, rdx
    rdi = t53;

    // 0x181093fa0: imul rdi, rax
    rdi = t54;

    // 0x181093fa4: mov r10, rdi
    r10 = v3396;

    // 0x181093fb1: mov rdi, r9
    rdi = v3351;

    // 0x181093fb4: xor rdi, rdx
    rdi = t55;

    // 0x181093fb7: imul rdi, rdx
    rdi = t56;

    // 0x181093fbb: mov rcx, rdi
    rcx = v3413;

    // 0x181093fbe: shr rcx, 0x3c
    rcx = t57;

    // 0x181093fc2: mov rax, rdi
    rax = v3413;

    // 0x181093fc5: shr rax, 0x20
    rax = t58;

    // 0x181093fc9: shr rax, cl
    rax = t59;

    // 0x181093fcc: xor rax, rdi
    rax = t60;

    // 0x181093fcf: imul rax, rdx
    rax = t61;

    // 0x181093fd3: xor rax, r10
    rax = t62;

    // 0x181093fd6: mov r11, r10
    r11 = v3400;

    // 0x181093fe3: mov rdi, r9
    rdi = v3351;

    // 0x181093fe6: mov r10, r9
    r10 = v3351;

    // 0x181093ff0: xor rdi, rdx
    rdi = t63;

    // 0x181093ff3: imul rdi, rdx
    rdi = t64;

    // 0x181093ff7: mov rcx, rdi
    rcx = v3486;

    // 0x181093ffa: shr rcx, 0x3c
    rcx = t65;

    // 0x181093ffe: mov r9, rdi
    r9 = v3486;

    // 0x181094001: shr r9, 0x20
    r9 = t66;

    // 0x181094005: shr r9, cl
    r9 = t67;

    // 0x181094012: xor rcx, rax
    rcx = t68;

    // 0x181094015: xor r9, rdi
    r9 = t69;

    // 0x181094018: imul r9, rdx
    r9 = t70;

    // 0x18109401c: xor r9, r11
    r9 = t71;

    // 0x18109402d: xor rax, r9
    rax = t72;

    // 0x181094030: or rax, rcx
    rax = t73;

    // 0x18109403d: mov rdi, r10
    rdi = v3466;

    // 0x181094040: xor rdi, rdx
    rdi = t74;

    // 0x181094043: imul rdi, rdx
    rdi = t75;

    // 0x181094047: mov rcx, rdi
    rcx = v3580;

    // 0x18109404a: shr rcx, 0x3c
    rcx = t76;

    // 0x18109404e: mov r9, rdi
    r9 = v3580;

    // 0x181094051: shr r9, 0x20
    r9 = t77;

    // 0x181094055: shr r9, cl
    r9 = t78;

    // 0x181094058: xor r9, rdi
    r9 = t79;

    // 0x18109405b: imul r9, rdx
    r9 = t80;

    // 0x18109405f: xor r9, r11
    r9 = t81;

    // 0x18109406c: xor rcx, r9
    rcx = t82;

    // 0x181094072: mov rsi, r14
    rsi = v2794;

    // 0x18109407c: or rcx, rax
    rcx = t83;

    // 0x181094084: sete al
    rax = t84;

    // 0x181094087: and eax, r8d
    rax = t85;

    // 0x18109408a: mov r11, rax
    r11 = v3670;

    // 0x181094094: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1810940a6: mov r8, rax
    r8 = v3690;

    // 0x1810940a9: mov r10, rax
    r10 = v3690;

    // 0x1810940ac: xor r8, rdx
    r8 = v3692;

    // 0x1810940b3: mov rcx, r8
    rcx = v3705;

    // 0x1810940ba: mov rax, r8
    rax = v3705;

    // 0x1810940d1: mov r9, r10
    r9 = v3696;

    // 0x1810940d4: xor r9, r8
    r9 = v3741;

    // 0x1810940db: mov rcx, r9
    rcx = v3752;

    // 0x1810940e2: mov r14, r9
    r14 = v3752;

    // 0x181094104: mov r8, r10
    r8 = v3696;

    // 0x181094107: xor r8, rdx
    r8 = v3803;

    // 0x18109410e: mov rcx, r8
    rcx = v3814;

    // 0x181094115: mov r9, r8
    r9 = v3814;

    // 0x18109411c: shr r9, cl
    r9 = v3829;

    // 0x181094166: mov r9, r10
    r9 = v3696;

    // 0x181094169: mov rsi, r10
    rsi = v3696;

    // 0x181094170: xor r9, r8
    r9 = v3919;

    // 0x181094177: mov rcx, r9
    rcx = v3943;

    // 0x18109417e: mov r10, r9
    r10 = v3943;

    // 0x1810941c1: or r11, rdx
    r11 = t86;

    // 0x1810941d5: or r11, rdx
    r11 = t87;

    // 0x1810941e6: mov rcx, rax
    rcx = v4093;

    // 0x1810941e9: or rcx, r13
    rcx = t88;

    // 0x1810941ec: or rcx, r8
    rcx = v4108;

    // 0x1810941ef: or rcx, r11
    rcx = t89;

    // 0x1810941fc: imul rax, rcx
    rax = t90;

    // 0x181094211: add rdx, rax
    rdx = t91;

    // 0x18109421e: imul rax, rcx
    rax = t92;

    // 0x18109422c: add rcx, rax
    rcx = t93;

    // 0x18109425d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181094268: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181094274: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181094280: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181094296: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1810942a2: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1810942ae: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1810942ba: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1810942c9: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2950;

    // 0x1810942d0: mov rax, qword ptr [rbp - 8]
    rax = v2873;

    // 0x1810942dc: mov r12, rcx
    r12 = v4204;

    // 0x1810943a8: mov rax, qword ptr [rbp - 8]
    rax = v2873;

    // 0x1810943b1: mov rax, qword ptr [rbp - 0x48]
    rax = v2822;

    // 0x1810943b5: add rax, 0x20
    rax = t94;

    // 0x1810943c3: and rax, rcx
    rax = t95;

    // 0x1810943ca: mov r12, qword ptr [rbp - 0x18]
    r12 = v2824;

    // 0x1810943ce: adc r12d, 0
    r12 = t96;

    // 0x1810943d2: shl r12, 0x22
    r12 = t97;

    // 0x1810943d6: or r12, rax
    r12 = t98;

    // 0x1810943e0: sub rsi, r12
    rsi = t99;

    // 0x1810943e3: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4755;

    // 0x1810943ef: mov rax, qword ptr [rbp - 0x68]
    rax = v4297;

    // 0x1810943f6: lea r9d, [rdi + rax]
    r9 = t100;

    // 0x1810943fa: mov r8, rax
    r8 = v4771;

    // 0x1810943fd: mov ecx, r9d
    rcx = t100;

    // 0x181094400: sub r9d, r10d
    r9 = t100;

    // 0x181094403: sub r9d, r10d
    r9 = t100;

    // 0x18109440b: and ecx, r15d
    rcx = t101;

    // 0x18109440e: and r9d, r15d
    r9 = t102;

    // 0x181094411: mov edx, r8d
    rdx = t103;

    // 0x181094414: mov rbx, r8
    rbx = v4783;

    // 0x181094417: shr edx, 0xd
    rdx = t104;

    // 0x181094427: add r8d, edx
    r8 = t104;

    // 0x181094437: seta r13b
    r13 = t105;

    // 0x181094444: add r8d, r13d
    r8 = t106;

    // 0x181094447: mov ecx, r8d
    rcx = t106;

    // 0x18109444a: and ecx, r15d
    rcx = t107;

    // 0x18109444d: sub r8d, r14d
    r8 = t106;

    // 0x181094450: sub r8d, eax
    r8 = t106;

    // 0x181094453: and r15d, r8d
    r15 = t108;

    // 0x181094456: shl r8d, 0xd
    r8 = t109;

    // 0x18109445a: or r8d, r9d
    r8 = t110;

    // 0x18109445d: mov r9d, ebx
    r9 = t111;

    // 0x181094460: shr r9d, 0x1a
    r9 = t112;

    // 0x18109446f: seta bl
    rbx = t113;

    // 0x181094472: add edx, r13d
    rdx = t114;

    // 0x18109447b: sete dl
    rdx = t115;

    // 0x18109447e: and r13b, dl
    r13 = t116;

    // 0x181094481: or r13b, bl
    r13 = t117;

    // 0x181094488: seta cl
    rcx = t118;

    // 0x181094498: sete dl
    rdx = t119;

    // 0x1810944a2: add dil, r9b
    rdi = t120;

    // 0x1810944a5: add dil, r13b
    rdi = t121;

    // 0x1810944a8: sub dil, al
    rdi = t121;

    // 0x1810944b0: and r8d, eax
    r8 = t122;

    // 0x1810944b3: movzx eax, dil
    rax = t123;

    // 0x1810944b7: shl eax, 0x1a
    rax = t124;

    // 0x1810944ba: or r8d, eax
    r8 = t125;

    // 0x1810944cb: mov r9, qword ptr [rbp - 0x38]
    r9 = v2794;

    // 0x1810944e0: mov rdx, r8
    rdx = v5173;

    // 0x1810944f3: mov r10, qword ptr [rbp - 0x10]
    r10 = v2965;

    // 0x1810944f7: imul rcx, r10
    rcx = v5187;

    // 0x18109451c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4284;

    // 0x181094520: mov rsi, rdi
    rsi = v5229;

    // 0x18109453c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2986;

    // 0x181094543: imul rdx, rbx
    rdx = v5259;

    // 0x181094565: mov rcx, r8
    rcx = v5173;

    // 0x18109456e: mov rdx, rcx
    rdx = v5312;

    // 0x18109457e: imul rcx, r10
    rcx = v5324;

    // 0x1810945a8: imul rsi, rbx
    rsi = v5363;

    // 0x1810945c0: mov r10, r9
    r10 = v5156;

    // 0x1810945c3: sub rcx, r14
    rcx = v5401;

    // 0x1810945d7: imul rsi, rbx
    rsi = v5442;

    // 0x1810945e5: mov r12, qword ptr [rbp - 0x50]
    r12 = v4271;

    // 0x1810945e9: mov r8, r12
    r8 = v5456;

    // 0x1810945ec: xor r8, rdx
    r8 = t126;

    // 0x1810945ef: imul r8, rdx
    r8 = t127;

    // 0x1810945f3: mov rcx, r8
    rcx = v5467;

    // 0x1810945f6: shr rcx, 0x3c
    rcx = t128;

    // 0x1810945fa: mov rdi, r8
    rdi = v5467;

    // 0x1810945fd: shr rdi, 0x20
    rdi = t129;

    // 0x181094601: shr rdi, cl
    rdi = t130;

    // 0x181094604: xor rdi, r8
    rdi = t131;

    // 0x181094611: mov r11, r12
    r11 = v5456;

    // 0x181094614: xor r11, r9
    r11 = t132;

    // 0x181094617: imul r11, r9
    r11 = t133;

    // 0x18109461b: mov rcx, r11
    rcx = v5514;

    // 0x18109461e: shr rcx, 0x3c
    rcx = t134;

    // 0x181094622: mov r8, r11
    r8 = v5514;

    // 0x181094625: shr r8, 0x20
    r8 = t135;

    // 0x181094629: shr r8, cl
    r8 = t136;

    // 0x18109462c: imul rdi, rdx
    rdi = t137;

    // 0x181094630: xor r8, r11
    r8 = t138;

    // 0x181094633: imul r8, r9
    r8 = t139;

    // 0x181094637: xor r8, rdi
    r8 = t140;

    // 0x181094644: mov r11, r12
    r11 = v5456;

    // 0x181094647: xor r11, r9
    r11 = t141;

    // 0x18109464a: imul r11, r9
    r11 = t142;

    // 0x18109464e: mov rcx, r11
    rcx = v5576;

    // 0x181094651: shr rcx, 0x3c
    rcx = t143;

    // 0x181094655: mov rbx, r11
    rbx = v5576;

    // 0x181094658: shr rbx, 0x20
    rbx = t144;

    // 0x18109465c: shr rbx, cl
    rbx = t145;

    // 0x181094669: add rdx, r8
    rdx = t146;

    // 0x18109466c: xor rbx, r11
    rbx = t147;

    // 0x18109466f: imul rbx, r9
    rbx = t148;

    // 0x181094673: xor rbx, rdi
    rbx = t149;

    // 0x181094680: xor r8, rbx
    r8 = t150;

    // 0x18109468d: mov r11, r12
    r11 = v5456;

    // 0x181094690: xor r11, r9
    r11 = t151;

    // 0x181094693: imul r11, r9
    r11 = t152;

    // 0x181094697: mov rcx, r11
    rcx = v5653;

    // 0x18109469a: shr rcx, 0x3c
    rcx = t153;

    // 0x18109469e: mov rbx, r11
    rbx = v5653;

    // 0x1810946a1: shr rbx, 0x20
    rbx = t154;

    // 0x1810946a5: shr rbx, cl
    rbx = t155;

    // 0x1810946a8: xor rbx, r11
    rbx = t156;

    // 0x1810946ab: imul rbx, r9
    rbx = t157;

    // 0x1810946af: xor rbx, rdi
    rbx = t158;

    // 0x1810946bc: xor rcx, rbx
    rcx = t159;

    // 0x1810946bf: add rsi, r14
    rsi = v5450;

    // 0x1810946c5: or rcx, r8
    rcx = t160;

    // 0x1810946c8: sete r11b
    r11 = t161;

    // 0x1810946d6: mov r9, r12
    r9 = v5456;

    // 0x1810946d9: xor r9, r8
    r9 = t162;

    // 0x1810946dc: imul r9, r8
    r9 = t163;

    // 0x1810946e0: mov rcx, r9
    rcx = v5744;

    // 0x1810946e3: shr rcx, 0x3c
    rcx = t164;

    // 0x1810946e7: mov rbx, r9
    rbx = v5744;

    // 0x1810946ea: shr rbx, 0x20
    rbx = t165;

    // 0x1810946ee: shr rbx, cl
    rbx = t166;

    // 0x1810946f1: xor rbx, r9
    rbx = t167;

    // 0x1810946f4: imul rbx, r8
    rbx = t168;

    // 0x1810946f8: xor rbx, rdi
    rbx = t169;

    // 0x18109470b: sete r8b
    r8 = t170;

    // 0x181094719: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2822;

    // 0x18109471d: xor rbx, r9
    rbx = t171;

    // 0x181094720: imul rbx, r9
    rbx = t172;

    // 0x181094724: mov rcx, rbx
    rcx = v5821;

    // 0x181094727: shr rcx, 0x3c
    rcx = t173;

    // 0x18109472b: mov rdi, rbx
    rdi = v5821;

    // 0x18109472e: shr rdi, 0x20
    rdi = t174;

    // 0x181094732: shr rdi, cl
    rdi = t175;

    // 0x181094743: and r8d, r11d
    r8 = t176;

    // 0x18109474a: xor rdi, rbx
    rdi = t177;

    // 0x18109474d: imul rdi, r9
    rdi = t178;

    // 0x181094751: xor rdi, qword ptr [rbp - 0x30]
    rdi = t179;

    // 0x181094755: mov rax, rdi
    rax = v5893;

    // 0x18109475c: imul rdx, r8
    rdx = t180;

    // 0x18109476a: mov rsi, r14
    rsi = v5917;

    // 0x18109476d: sub rsi, rdx
    rsi = t181;

    // 0x181094770: imul rsi, qword ptr [rbp - 0xa8]
    rsi = v5921;

    // 0x181094778: add rsi, rdx
    rsi = t182;

    // 0x18109477b: sub rax, rsi
    rax = t183;

    // 0x181094788: add rdx, rax
    rdx = t184;

    // 0x18109478b: imul rdx, qword ptr [rbp - 0x70]
    rdx = t185;

    // 0x18109479a: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3351;

    // 0x1810947a1: mov r11, r8
    r11 = v5965;

    // 0x1810947a4: xor r11, r9
    r11 = t186;

    // 0x1810947a7: imul r11, r9
    r11 = t187;

    // 0x1810947ab: mov rcx, r11
    rcx = v5976;

    // 0x1810947ae: shr rcx, 0x3c
    rcx = t188;

    // 0x1810947b2: mov rdi, r11
    rdi = v5976;

    // 0x1810947b5: shr rdi, 0x20
    rdi = t189;

    // 0x1810947b9: shr rdi, cl
    rdi = t190;

    // 0x1810947bc: add rdx, rsi
    rdx = t191;

    // 0x1810947bf: xor rdi, r11
    rdi = t192;

    // 0x1810947c2: imul rdi, r9
    rdi = t193;

    // 0x1810947c6: xor rdi, qword ptr [rbp - 0x28]
    rdi = t194;

    // 0x1810947d4: sub rsi, rdx
    rsi = t195;

    // 0x1810947d7: imul rsi, qword ptr [rbp - 0x98]
    rsi = v6033;

    // 0x1810947df: mov rcx, rdi
    rcx = v6024;

    // 0x1810947e2: sub rcx, rdx
    rcx = t196;

    // 0x1810947e5: sub rcx, rsi
    rcx = t197;

    // 0x1810947f2: add r9, rcx
    r9 = t198;

    // 0x1810947ff: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3696;

    // 0x181094803: xor rbx, r11
    rbx = v6073;

    // 0x18109480a: mov rcx, rbx
    rcx = v6084;

    // 0x181094811: mov r15, rbx
    r15 = v6084;

    // 0x181094818: shr r15, cl
    r15 = v6099;

    // 0x181094829: imul r9, qword ptr [rbp - 0xa0]
    r9 = t199;

    // 0x181094831: lea r11, [rsi + r9]
    r11 = t200;

    // 0x181094835: add r11, rdx
    r11 = t201;

    // 0x181094838: sub r15, rdx
    r15 = t202;

    // 0x18109483b: sub r15, rsi
    r15 = t203;

    // 0x18109483e: sub r15, r9
    r15 = t204;

    // 0x18109484b: sub rcx, r11
    rcx = t205;

    // 0x18109484e: imul rcx, qword ptr [rbp - 0x78]
    rcx = v6171;

    // 0x181094853: sub r15, rcx
    r15 = t206;

    // 0x181094860: add rdx, r15
    rdx = t207;

    // 0x181094863: add r11, qword ptr [rbp - 0x88]
    r11 = t208;

    // 0x18109486a: add r11, rcx
    r11 = t209;

    // 0x181094877: add rsi, r11
    rsi = t210;

    // 0x18109487a: mov rax, qword ptr [rbp - 0x60]
    rax = v4013;

    // 0x181094882: add rsi, rdx
    rsi = v6219;

    // 0x181094889: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4310;

    // 0x181094890: sub r8, rcx
    r8 = t211;

    // 0x1810948a2: or r13, rdx
    r13 = v6268;

    // 0x1810948a5: or r13, rax
    r13 = v6227;

    // 0x1810948ac: add r13, rcx
    r13 = v6252;

    // 0x1810948b9: mov rdx, r12
    rdx = v5456;

    // 0x1810948bc: and rdx, r9
    rdx = t212;

    // 0x1810948bf: add rdx, rdx
    rdx = t213;

    // 0x1810948c2: add r9, r12
    r9 = t214;

    // 0x1810948c5: mov r11, r9
    r11 = v6331;

    // 0x1810948c8: sub r9, rdx
    r9 = t215;

    // 0x1810948cb: mov rbx, r12
    rbx = v5456;

    // 0x1810948d8: and rbx, rax
    rbx = t216;

    // 0x1810948db: and r11, rax
    r11 = t217;

    // 0x1810948de: and r9, rax
    r9 = t218;

    // 0x1810948e1: mov r15, r12
    r15 = v5456;

    // 0x1810948e4: mov rdx, r12
    rdx = v5456;

    // 0x1810948e7: shr rdx, 0x22
    rdx = t219;

    // 0x1810948eb: shr r15, 0x21
    r15 = t220;

    // 0x1810948ef: and r15d, 0x18042310
    r15 = t221;

    // 0x1810948fb: seta al
    rax = t222;

    // 0x1810948fe: or eax, r15d
    rax = t223;

    // 0x181094904: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x181094914: adc edx, 0
    rdx = t224;

    // 0x181094917: sub edx, eax
    rdx = t225;

    // 0x181094919: add edx, 0x2c021188
    rdx = t226;

    // 0x18109491f: shl rdx, 0x22
    rdx = t227;

    // 0x181094923: or rdx, r9
    rdx = t228;

    // 0x181094926: mov rax, qword ptr [rbp - 0x40]
    rax = v4204;

    // 0x18109492a: mov r10, qword ptr [rbp - 0x20]
    r10 = v5291;

    // 0x18109492e: sub rax, r10
    rax = v6498;

    // 0x181094931: mov r8, qword ptr [rbp - 0x18]
    r8 = v5864;

    // 0x18109493d: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3308;

    // 0x181094941: or r8, rbx
    r8 = t229;

    // 0x181094944: or r8, qword ptr [rbp - 0xf8]
    r8 = t230;

    // 0x18109494b: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4234;

    // 0x181094952: sub r11, rdx
    r11 = t231;

    // 0x181094955: mov rax, r8
    rax = v6536;

    // 0x181094958: imul rax, r11
    rax = t232;

    // 0x18109495c: mov r9, r10
    r9 = v6500;

    // 0x18109495f: sub r9, rdx
    r9 = t233;

    // 0x181094962: add rdx, rax
    rdx = t234;

    // 0x181094965: sub r9, rax
    r9 = t235;

    // 0x181094968: sub r11, rax
    r11 = t236;

    // 0x18109496b: mov r13, qword ptr [rbp - 0x78]
    r13 = v4093;

    // 0x18109496f: imul r9, r13
    r9 = v6577;

    // 0x181094973: add rdx, r9
    rdx = t237;

    // 0x181094976: sub r11, r9
    r11 = t238;

    // 0x181094979: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4013;

    // 0x181094981: add r11, rdx
    r11 = v6599;

    // 0x181094997: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4247;

    // 0x18109499e: sub r9, rax
    r9 = t239;

    // 0x1810949ab: add rdx, r9
    rdx = t240;

    // 0x1810949ae: mov r9, r8
    r9 = v6536;

    // 0x1810949b1: imul r9, rdx
    r9 = t241;

    // 0x1810949b5: mov r15, qword ptr [rbp - 0x48]
    r15 = v2822;

    // 0x1810949b9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5401;

    // 0x1810949bd: add rcx, r15
    rcx = t242;

    // 0x1810949c0: sub rcx, rax
    rcx = t243;

    // 0x1810949c3: sub rcx, r9
    rcx = t244;

    // 0x1810949d0: add r11, rcx
    r11 = t245;

    // 0x1810949d3: sub rdx, r9
    rdx = t246;

    // 0x1810949d6: add r9, rax
    r9 = t247;

    // 0x1810949d9: imul r11, r13
    r11 = v6705;

    // 0x1810949dd: sub rdx, r11
    rdx = t248;

    // 0x1810949e0: add r9, r11
    r9 = t249;

    // 0x1810949ed: add rax, r9
    rax = t250;

    // 0x1810949f0: mov r11, rsi
    r11 = v6615;

    // 0x1810949f7: add rax, rdx
    rax = v6751;

    // 0x181094a02: mov rax, qword ptr [rbp - 0x100]
    rax = v4172;

    // 0x181094a11: mov rax, qword ptr [rbp - 0x120]
    rax = v2908;

    // 0x181094a18: or rax, qword ptr [rbp - 0x28]
    rax = v6268;

    // 0x181094a1c: or rax, r13
    rax = v6593;

    // 0x181094a1f: or rax, rbx
    rax = t251;

    // 0x181094a22: mov r9, rbx
    r9 = v6527;

    // 0x181094a25: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4044;

    // 0x181094a2c: or rax, rbx
    rax = t252;

    // 0x181094a2f: or rax, rsi
    rax = v6824;

    // 0x181094a32: mov rdx, rax
    rdx = v6831;

    // 0x181094a3f: imul rax, rdx
    rax = t253;

    // 0x181094a4d: add rdx, rax
    rdx = t254;

    // 0x181094a50: imul rdx, qword ptr [rbp - 0x58]
    rdx = t255;

    // 0x181094a5d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4297;

    // 0x181094a61: sub rdx, r15
    rdx = t256;

    // 0x181094a64: imul r8, rdx
    r8 = t257;

    // 0x181094a68: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4271;

    // 0x181094a6c: sub rsi, r15
    rsi = t258;

    // 0x181094a6f: lea rax, [r8 + r15]
    rax = t259;

    // 0x181094a73: sub rsi, r8
    rsi = t260;

    // 0x181094a76: sub rdx, r8
    rdx = t261;

    // 0x181094a79: imul rsi, r13
    rsi = v6897;

    // 0x181094a7d: add rax, rsi
    rax = t262;

    // 0x181094a80: sub rdx, rsi
    rdx = t263;

    // 0x181094a87: add rdx, rax
    rdx = v6917;

    // 0x181094a92: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3696;

    // 0x181094a96: sub rdx, r10
    rdx = v6956;

    // 0x181094a99: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6512;

    // 0x181094a9d: sub rdx, rcx
    rdx = v6958;

    // 0x181094aa8: add rdx, rcx
    rdx = v6966;

    // 0x181094aab: add rdx, r10
    rdx = v6500;

    // 0x181094ab6: mov rax, qword ptr [rbp - 0x110]
    rax = v4187;

    // 0x181094acf: mov r8, qword ptr [rbp - 0x88]
    r8 = v4208;

    // 0x181094ad9: add rax, qword ptr [rbp - 8]
    rax = t264;

    // 0x181094aeb: imul rax, r9
    rax = t265;

    // 0x181094aef: sub rdx, rax
    rdx = t266;

    // 0x181094afc: add rsi, rdx
    rsi = t267;

    // 0x181094b09: add rdx, rax
    rdx = t268;

    // 0x181094b0c: imul rsi, rbx
    rsi = t269;

    // 0x181094b10: add rdx, rsi
    rdx = t270;

    // 0x181094b1b: mov r10, qword ptr [rbp - 0x90]
    r10 = v4221;

    // 0x181094b33: imul rdx, qword ptr [rbp - 0x98]
    rdx = v7110;

    // 0x181094b3b: add rdi, rax
    rdi = t271;

    // 0x181094b3e: sub rdi, rdx
    rdi = t272;

    // 0x181094b4b: add rax, rdi
    rax = t273;

    // 0x181094b4e: imul rax, qword ptr [rbp - 0xa0]
    rax = t274;

    // 0x181094b63: add rsi, rax
    rsi = t275;

    // 0x181094b9f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4062;

    // 0x181094ba6: imul rax, rdx
    rax = v7215;

    // 0x181094bb1: imul r14, rdx
    r14 = v7223;

    // 0x181094bc2: imul rdx, r9
    rdx = t276;

    // 0x181094bc6: sub r14, rdx
    r14 = t277;

    // 0x181094bd3: add rsi, r14
    rsi = t278;

    // 0x181094bd6: imul rsi, rbx
    rsi = t279;

    // 0x181094bda: sub r14, rsi
    r14 = t280;

    // 0x181094be7: add rdi, r14
    rdi = t281;

    // 0x181094bea: imul rdi, r13
    rdi = v7281;

    // 0x181094bee: sub r14, rdi
    r14 = t282;

    // 0x181094bfb: add r8, r14
    r8 = t283;

    // 0x181094c05: add rax, rdx
    rax = t284;

    // 0x181094c08: add rax, rsi
    rax = t285;

    // 0x181094c0b: add rax, rdi
    rax = t286;

    // 0x181094c0e: add rax, r8
    rax = v7339;

    // 0x181094c1b: add rdx, rax
    rdx = t287;

    // 0x181094c1e: add rdx, qword ptr [rbp - 0x30]
    rdx = t288;

    // 0x181094c29: pop rbp
    rbp = v2057;

    // 0x180398137: mov rsp, r12
    rsp = v6433;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6304;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6621;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6765;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6784;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6937;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v6988;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7007;

    // 0x180019c50: mov r15, r8
    r15 = v7405;

    // 0x180019c53: mov rbp, rdx
    rbp = v7415;

    // 0x180019c56: mov rsi, rcx
    rsi = v7413;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5709;

    // 0x180019c6b: mov rdi, r9
    rdi = v7427;

    // 0x180019c6e: imul rdi, rdx
    rdi = t289;

    // 0x180019c72: mov r8, rdi
    r8 = v7593;

    // 0x180019c75: shr r8, 0x20
    r8 = t290;

    // 0x180019c79: mov rcx, rdi
    rcx = v7593;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t291;

    // 0x180019c80: shr r8, cl
    r8 = t292;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7632;

    // 0x180019c97: sub rcx, r12
    rcx = v7634;

    // 0x180019ca3: xor rdi, r8
    rdi = t293;

    // 0x180019ca6: imul rdi, rdx
    rdi = t294;

    // 0x180019caa: xor rdi, r9
    rdi = t295;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7630;

    // 0x180019cb8: sub rcx, r13
    rcx = v7684;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7587;

    // 0x180019cc4: sub rax, r13
    rax = v7632;

    // 0x180019cd1: imul rcx, rdi
    rcx = t296;

    // 0x180019cdf: xor r15, rcx
    r15 = t297;

    // 0x180019ce7: mov rbp, rax
    rbp = v7707;

    // 0x180019cea: mov ecx, r15d
    rcx = t298;

    // 0x180019cfa: imul rcx, rdi
    rcx = t299;

    // 0x180019d08: xor rdx, rcx
    rdx = t300;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7761;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7768;

    // 0x180019d11: add rbp, rax
    rbp = v7707;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7705;

    // 0x180019d23: cmova rbp, rdx
    rbp = t301;

    // 0x180019d31: imul rax, rdi
    rax = t302;

    // 0x180019d44: xor rcx, r9
    rcx = t303;

    // 0x180019d47: xor rcx, rax
    rcx = t304;

    // 0x180019d54: imul rax, rdi
    rax = t305;

    // 0x180019d5f: sub r8, rax
    r8 = t306;

    // 0x180019d62: mov rdx, rbp
    rdx = v7814;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t307;
    *(uint8_t*)0x7fff001fee4e = t308;
    *(uint8_t*)0x7fff001fee4d = t309;
    *(uint8_t*)0x7fff001fee4c = t310;
    *(uint8_t*)0x7fff001fee4b = t311;
    *(uint8_t*)0x7fff001fee4a = t312;
    *(uint8_t*)0x7fff001fee49 = t313;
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
    *(uint8_t*)0x7fff001fee7f = t314;
    *(uint8_t*)0x7fff001fee7e = t315;
    *(uint8_t*)0x7fff001fee7d = t316;
    *(uint8_t*)0x7fff001fee7c = t317;
    *(uint8_t*)0x7fff001fee7b = t318;
    *(uint8_t*)0x7fff001fee7a = t319;
    *(uint8_t*)0x7fff001fee79 = t320;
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
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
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
    *(uint8_t*)0x7fff001feebf = t328;
    *(uint8_t*)0x7fff001feebe = t329;
    *(uint8_t*)0x7fff001feebd = t330;
    *(uint8_t*)0x7fff001feebc = t331;
    *(uint8_t*)0x7fff001feebb = t332;
    *(uint8_t*)0x7fff001feeba = t333;
    *(uint8_t*)0x7fff001feeb9 = t334;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t335;
    *(uint8_t*)0x7fff001feec6 = t336;
    *(uint8_t*)0x7fff001feec5 = t337;
    *(uint8_t*)0x7fff001feec4 = t338;
    *(uint8_t*)0x7fff001feec3 = t339;
    *(uint8_t*)0x7fff001feec2 = t340;
    *(uint8_t*)0x7fff001feec1 = t341;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t342;
    *(uint8_t*)0x7fff001feee6 = t343;
    *(uint8_t*)0x7fff001feee5 = t344;
    *(uint8_t*)0x7fff001feee4 = t345;
    *(uint8_t*)0x7fff001feee3 = t346;
    *(uint8_t*)0x7fff001feee2 = t347;
    *(uint8_t*)0x7fff001feee1 = t348;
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
    *(uint8_t*)0x7fff001feeff = t349;
    *(uint8_t*)0x7fff001feefe = t350;
    *(uint8_t*)0x7fff001feefd = t351;
    *(uint8_t*)0x7fff001feefc = t352;
    *(uint8_t*)0x7fff001feefb = t353;
    *(uint8_t*)0x7fff001feefa = t354;
    *(uint8_t*)0x7fff001feef9 = t355;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t356;
    *(uint8_t*)0x7fff001fef0e = t357;
    *(uint8_t*)0x7fff001fef0d = t358;
    *(uint8_t*)0x7fff001fef0c = t359;
    *(uint8_t*)0x7fff001fef0b = t360;
    *(uint8_t*)0x7fff001fef0a = t361;
    *(uint8_t*)0x7fff001fef09 = t362;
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
    *(uint8_t*)0x7fff001fef37 = t363;
    *(uint8_t*)0x7fff001fef36 = t364;
    *(uint8_t*)0x7fff001fef35 = t365;
    *(uint8_t*)0x7fff001fef34 = t366;
    *(uint8_t*)0x7fff001fef33 = t367;
    *(uint8_t*)0x7fff001fef32 = t368;
    *(uint8_t*)0x7fff001fef31 = t369;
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
    *(uint8_t*)0x7fff001fef67 = t370;
    *(uint8_t*)0x7fff001fef66 = t371;
    *(uint8_t*)0x7fff001fef65 = t372;
    *(uint8_t*)0x7fff001fef64 = t373;
    *(uint8_t*)0x7fff001fef63 = t374;
    *(uint8_t*)0x7fff001fef62 = t375;
    *(uint8_t*)0x7fff001fef61 = t376;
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
    *(uint8_t*)0x7fff001fef7f = t377;
    *(uint8_t*)0x7fff001fef7e = t378;
    *(uint8_t*)0x7fff001fef7d = t379;
    *(uint8_t*)0x7fff001fef7c = t380;
    *(uint8_t*)0x7fff001fef7b = t381;
    *(uint8_t*)0x7fff001fef7a = t382;
    *(uint8_t*)0x7fff001fef79 = t383;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t384;
    *(uint8_t*)0x7fff001fefbe = t385;
    *(uint8_t*)0x7fff001fefbd = t386;
    *(uint8_t*)0x7fff001fefbc = t387;
    *(uint8_t*)0x7fff001fefbb = t388;
    *(uint8_t*)0x7fff001fefba = t389;
    *(uint8_t*)0x7fff001fefb9 = t390;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c7717: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801e34a5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801e34b6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181093d9e: push rbp
    *(uint8_t*)0x7fff001fee37 = t384;
    *(uint8_t*)0x7fff001fee36 = t385;
    *(uint8_t*)0x7fff001fee35 = t386;
    *(uint8_t*)0x7fff001fee34 = t387;
    *(uint8_t*)0x7fff001fee33 = t388;
    *(uint8_t*)0x7fff001fee32 = t389;
    *(uint8_t*)0x7fff001fee31 = t390;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181093dc9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t391;
    *(uint8_t*)0x7fff001fee16 = t392;
    *(uint8_t*)0x7fff001fee15 = t393;
    *(uint8_t*)0x7fff001fee14 = t394;
    *(uint8_t*)0x7fff001fee13 = t395;
    *(uint8_t*)0x7fff001fee12 = t396;
    *(uint8_t*)0x7fff001fee11 = t397;
    *(uint64_t*)0x7fff001fee10 = v2800;

    // 0x181093ddb: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t398;
    *(uint8_t*)0x7fff001fee1e = t399;
    *(uint8_t*)0x7fff001fee1d = t400;
    *(uint8_t*)0x7fff001fee1c = t401;
    *(uint8_t*)0x7fff001fee1b = t402;
    *(uint8_t*)0x7fff001fee1a = t403;
    *(uint8_t*)0x7fff001fee19 = t404;
    *(uint64_t*)0x7fff001fee18 = v2824;

    // 0x181093de2: cmp rax, 0x1c
    *(bytes<0>*)<sym> = t405;

    // 0x181093de6: adc r13d, 0
    *(bytes<0>*)<sym> = t406;

    // 0x181093df1: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t407;
    *(uint8_t*)0x7fff001fee2e = t408;
    *(uint8_t*)0x7fff001fee2d = t409;
    *(uint8_t*)0x7fff001fee2c = t410;
    *(uint8_t*)0x7fff001fee2b = t411;
    *(uint8_t*)0x7fff001fee2a = t412;
    *(uint8_t*)0x7fff001fee29 = t413;
    *(uint64_t*)0x7fff001fee28 = v2873;

    // 0x181093e01: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6b3f47712eb0a6b5;

    // 0x181093e07: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2908;

    // 0x181093e1a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6b3f47712eb0a6b6;

    // 0x181093e2e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t414;
    *(uint8_t*)0x7fff001fed7e = t415;
    *(uint8_t*)0x7fff001fed7d = t416;
    *(uint8_t*)0x7fff001fed7c = t417;
    *(uint8_t*)0x7fff001fed7b = t418;
    *(uint8_t*)0x7fff001fed7a = t419;
    *(uint8_t*)0x7fff001fed79 = t420;
    *(uint64_t*)0x7fff001fed78 = v2950;

    // 0x181093e44: cmp r14, rax
    *(bytes<0>*)<sym> = 0x15a7d715c0d2c7f2;

    // 0x181093ebf: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t421;
    *(uint8_t*)0x7fff001fedee = t422;
    *(uint8_t*)0x7fff001feded = t423;
    *(uint8_t*)0x7fff001fedec = t424;
    *(uint8_t*)0x7fff001fedeb = t425;
    *(uint8_t*)0x7fff001fedea = t426;
    *(uint8_t*)0x7fff001fede9 = t427;
    *(uint64_t*)0x7fff001fede8 = v2822;

    // 0x181093ee8: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t428;
    *(uint8_t*)0x7fff001fee06 = t429;
    *(uint8_t*)0x7fff001fee05 = t430;
    *(uint8_t*)0x7fff001fee04 = t431;
    *(uint8_t*)0x7fff001fee03 = t432;
    *(uint8_t*)0x7fff001fee02 = t433;
    *(uint8_t*)0x7fff001fee01 = t434;
    *(uint64_t*)0x7fff001fee00 = v3086;

    // 0x181093ef9: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2965;

    // 0x181093f45: cmp r8, rcx
    *(bytes<0>*)<sym> = t435;

    // 0x181093f52: movzx eax, al
    *(bytes<0>*)<sym> = t436;
    *(bytes<0>*)<sym> = t437;

    // 0x181093f55: and r13d, eax
    *(bytes<0>*)<sym> = t438;

    // 0x181093f58: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t439;
    *(uint8_t*)0x7fff001fedc6 = t440;
    *(uint8_t*)0x7fff001fedc5 = t441;
    *(uint8_t*)0x7fff001fedc4 = t442;
    *(uint8_t*)0x7fff001fedc3 = t443;
    *(uint8_t*)0x7fff001fedc2 = t444;
    *(uint8_t*)0x7fff001fedc1 = t445;
    *(uint64_t*)0x7fff001fedc0 = v3308;

    // 0x181093f69: cmp r14, rax
    *(bytes<0>*)<sym> = 0x385aff985a3e6046;

    // 0x181093fe9: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t446;
    *(uint8_t*)0x7fff001fed56 = t447;
    *(uint8_t*)0x7fff001fed55 = t448;
    *(uint8_t*)0x7fff001fed54 = t449;
    *(uint8_t*)0x7fff001fed53 = t450;
    *(uint8_t*)0x7fff001fed52 = t451;
    *(uint8_t*)0x7fff001fed51 = t452;
    *(uint64_t*)0x7fff001fed50 = v3351;

    // 0x18109401f: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t453;
    *(uint8_t*)0x7fff001fee0e = t454;
    *(uint8_t*)0x7fff001fee0d = t455;
    *(uint8_t*)0x7fff001fee0c = t456;
    *(uint8_t*)0x7fff001fee0b = t457;
    *(uint8_t*)0x7fff001fee0a = t458;
    *(uint8_t*)0x7fff001fee09 = t459;
    *(uint64_t*)0x7fff001fee08 = v3460;

    // 0x181094075: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0xef;
    *(uint8_t*)0x7fff001fedfe = 0xb4;
    *(uint8_t*)0x7fff001fedfd = 0xce;
    *(uint8_t*)0x7fff001fedfc = 0x82;
    *(uint8_t*)0x7fff001fedfb = 0x6d;
    *(uint8_t*)0x7fff001fedfa = 0xae;
    *(uint8_t*)0x7fff001fedf9 = 0xc6;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x181094087: and eax, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x18109408d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t461;
    *(uint8_t*)0x7fff001fed96 = t462;
    *(uint8_t*)0x7fff001fed95 = t463;
    *(uint8_t*)0x7fff001fed94 = t464;
    *(uint8_t*)0x7fff001fed93 = t465;
    *(uint8_t*)0x7fff001fed92 = t466;
    *(uint8_t*)0x7fff001fed91 = t467;
    *(uint64_t*)0x7fff001fed90 = v3670;

    // 0x181094136: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xa6;
    *(uint8_t*)0x7fff001fed66 = 0xc2;
    *(uint8_t*)0x7fff001fed65 = 0x1e;
    *(uint8_t*)0x7fff001fed64 = 0x3e;
    *(uint8_t*)0x7fff001fed63 = 0x8a;
    *(uint8_t*)0x7fff001fed62 = 0xfe;
    *(uint8_t*)0x7fff001fed61 = 0xb1;
    *(uint64_t*)0x7fff001fed60 = v3792;

    // 0x18109414c: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2986;

    // 0x18109416c: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3696;

    // 0x18109419f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb144f2eb5462ca12;

    // 0x1810941b2: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4013;

    // 0x1810941ba: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4031;

    // 0x1810941c4: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t468;
    *(uint8_t*)0x7fff001fed2e = t469;
    *(uint8_t*)0x7fff001fed2d = t470;
    *(uint8_t*)0x7fff001fed2c = t471;
    *(uint8_t*)0x7fff001fed2b = t472;
    *(uint8_t*)0x7fff001fed2a = t473;
    *(uint8_t*)0x7fff001fed29 = t474;
    *(uint64_t*)0x7fff001fed28 = v4044;

    // 0x1810941ce: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4062;

    // 0x1810941d8: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t475;
    *(uint8_t*)0x7fff001fed3e = t476;
    *(uint8_t*)0x7fff001fed3d = t477;
    *(uint8_t*)0x7fff001fed3c = t478;
    *(uint8_t*)0x7fff001fed3b = t479;
    *(uint8_t*)0x7fff001fed3a = t480;
    *(uint8_t*)0x7fff001fed39 = t481;
    *(uint64_t*)0x7fff001fed38 = v4075;

    // 0x1810941e2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4093;

    // 0x181094200: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t482;
    *(uint8_t*)0x7fff001fed1e = t483;
    *(uint8_t*)0x7fff001fed1d = t484;
    *(uint8_t*)0x7fff001fed1c = t485;
    *(uint8_t*)0x7fff001fed1b = t486;
    *(uint8_t*)0x7fff001fed1a = t487;
    *(uint8_t*)0x7fff001fed19 = t488;
    *(uint64_t*)0x7fff001fed18 = v4122;

    // 0x181094238: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4172;

    // 0x181094248: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4187;

    // 0x181094261: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xa9;
    *(uint8_t*)0x7fff001fedae = 0xe2;
    *(uint8_t*)0x7fff001fedad = 0x99;
    *(uint8_t*)0x7fff001fedac = 0x18;
    *(uint8_t*)0x7fff001fedab = 0x93;
    *(uint8_t*)0x7fff001fedaa = 0x6e;
    *(uint8_t*)0x7fff001feda9 = 0xdd;
    *(uint64_t*)0x7fff001feda8 = v4208;

    // 0x18109426d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v4221;

    // 0x181094279: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t489;
    *(uint8_t*)0x7fff001fed4e = t490;
    *(uint8_t*)0x7fff001fed4d = t491;
    *(uint8_t*)0x7fff001fed4c = t492;
    *(uint8_t*)0x7fff001fed4b = t493;
    *(uint8_t*)0x7fff001fed4a = t494;
    *(uint8_t*)0x7fff001fed49 = t495;
    *(uint64_t*)0x7fff001fed48 = v4234;

    // 0x181094288: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t496;
    *(uint8_t*)0x7fff001fed46 = t497;
    *(uint8_t*)0x7fff001fed45 = t498;
    *(uint8_t*)0x7fff001fed44 = t499;
    *(uint8_t*)0x7fff001fed43 = t500;
    *(uint8_t*)0x7fff001fed42 = t501;
    *(uint8_t*)0x7fff001fed41 = t502;
    *(uint64_t*)0x7fff001fed40 = v4247;

    // 0x18109428f: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x18109429e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t503;
    *(uint8_t*)0x7fff001fede6 = t504;
    *(uint8_t*)0x7fff001fede5 = t505;
    *(uint8_t*)0x7fff001fede4 = t506;
    *(uint8_t*)0x7fff001fede3 = t507;
    *(uint8_t*)0x7fff001fede2 = t508;
    *(uint8_t*)0x7fff001fede1 = t509;
    *(uint64_t*)0x7fff001fede0 = v4271;

    // 0x1810942aa: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v4284;

    // 0x1810942b6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t510;
    *(uint8_t*)0x7fff001fedce = t511;
    *(uint8_t*)0x7fff001fedcd = t512;
    *(uint8_t*)0x7fff001fedcc = t513;
    *(uint8_t*)0x7fff001fedcb = t514;
    *(uint8_t*)0x7fff001fedca = t515;
    *(uint8_t*)0x7fff001fedc9 = t516;
    *(uint64_t*)0x7fff001fedc8 = v4297;

    // 0x1810942c2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t517;
    *(uint8_t*)0x7fff001fed6e = t518;
    *(uint8_t*)0x7fff001fed6d = t519;
    *(uint8_t*)0x7fff001fed6c = t520;
    *(uint8_t*)0x7fff001fed6b = t521;
    *(uint8_t*)0x7fff001fed6a = t522;
    *(uint8_t*)0x7fff001fed69 = t523;
    *(uint64_t*)0x7fff001fed68 = v4310;

    // 0x18109430a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4204;

    // 0x181094321: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109432a: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109435a: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181094364: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181094375: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109437f: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810943c6: cmp rax, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t524;

    // 0x1810943ce: adc r12d, 0
    *(bytes<0>*)<sym> = t525;

    // 0x1810943f6: lea r9d, [rdi + rax]
    *(bytes<0>*)<sym> = t526;

    // 0x18109440b: and ecx, r15d
    *(bytes<0>*)<sym> = t527;

    // 0x18109440e: and r9d, r15d
    *(bytes<0>*)<sym> = t527;

    // 0x181094411: mov edx, r8d
    *(bytes<0>*)<sym> = t528;

    // 0x181094417: shr edx, 0xd
    *(bytes<0>*)<sym> = t529;

    // 0x181094434: cmp ax, cx
    *(bytes<0>*)<sym> = t530;

    // 0x18109443d: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181094444: add r8d, r13d
    *(bytes<0>*)<sym> = t531;

    // 0x18109444a: and ecx, r15d
    *(bytes<0>*)<sym> = t532;

    // 0x181094453: and r15d, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x181094456: shl r8d, 0xd
    *(bytes<0>*)<sym> = t534;

    // 0x18109445a: or r8d, r9d
    *(bytes<0>*)<sym> = t535;

    // 0x18109445d: mov r9d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x181094460: shr r9d, 0x1a
    *(bytes<0>*)<sym> = t537;

    // 0x18109446b: cmp r11w, cx
    *(bytes<0>*)<sym> = t538;

    // 0x181094472: add edx, r13d
    *(bytes<0>*)<sym> = t531;

    // 0x181094475: test edx, 0x1fff
    *(bytes<0>*)<sym> = t539;

    // 0x181094484: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181094491: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810944b0: and r8d, eax
    *(bytes<0>*)<sym> = t540;

    // 0x1810944b3: movzx eax, dil
    *(bytes<0>*)<sym> = t541;
    *(bytes<0>*)<sym> = t542;

    // 0x1810944b7: shl eax, 0x1a
    *(bytes<0>*)<sym> = t543;

    // 0x1810944ba: or r8d, eax
    *(bytes<0>*)<sym> = t544;

    // 0x1810944bd: mov dword ptr [rsi + r12], r8d
    *(uint8_t*)0x7fff001fed83 = t545;
    *(uint8_t*)0x7fff001fed82 = t546;
    *(uint8_t*)0x7fff001fed81 = t547;
    *(uint8_t*)0x7fff001fed80 = t548;
    *(uint32_t*)0x7fff001fed80 = v5139;

    // 0x181094508: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x15a7d715c0d2c7f1;

    // 0x1810945bc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x6;
    *(uint8_t*)0x7fff001fee26 = 0x8;
    *(uint8_t*)0x7fff001fee25 = 0x40;
    *(uint8_t*)0x7fff001fee24 = 0x1f;
    *(uint8_t*)0x7fff001fee23 = 0x50;
    *(uint8_t*)0x7fff001fee22 = 0x2d;
    *(uint8_t*)0x7fff001fee21 = 0x7d;
    *(uint64_t*)0x7fff001fee20 = v5401;

    // 0x1810945c6: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5291;

    // 0x181094708: cmp rbx, rcx
    *(bytes<0>*)<sym> = t549;

    // 0x18109473f: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5709;

    // 0x181094743: and r8d, r11d
    *(bytes<0>*)<sym> = t550;

    // 0x181094746: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t551;
    *(uint8_t*)0x7fff001fee1e = t552;
    *(uint8_t*)0x7fff001fee1d = t553;
    *(uint8_t*)0x7fff001fee1c = t554;
    *(uint8_t*)0x7fff001fee1b = t555;
    *(uint8_t*)0x7fff001fee1a = t556;
    *(uint8_t*)0x7fff001fee19 = t557;
    *(uint64_t*)0x7fff001fee18 = v5864;

    // 0x181094758: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t558;
    *(uint8_t*)0x7fff001fee2e = t559;
    *(uint8_t*)0x7fff001fee2d = t560;
    *(uint8_t*)0x7fff001fee2c = t561;
    *(uint8_t*)0x7fff001fee2b = t562;
    *(uint8_t*)0x7fff001fee2a = t563;
    *(uint8_t*)0x7fff001fee29 = t564;
    *(uint64_t*)0x7fff001fee28 = v5893;

    // 0x181094885: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t565;
    *(uint8_t*)0x7fff001fee06 = t566;
    *(uint8_t*)0x7fff001fee05 = t567;
    *(uint8_t*)0x7fff001fee04 = t568;
    *(uint8_t*)0x7fff001fee03 = t569;
    *(uint8_t*)0x7fff001fee02 = t570;
    *(uint8_t*)0x7fff001fee01 = t571;
    *(uint64_t*)0x7fff001fee00 = v6233;

    // 0x18109489e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6268;

    // 0x1810948ef: and r15d, 0x18042310
    *(bytes<0>*)<sym> = t572;

    // 0x1810948f8: cmp r9, r11
    *(bytes<0>*)<sym> = t573;

    // 0x1810948fe: or eax, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x181094901: cmp r11, rbx
    *(bytes<0>*)<sym> = t575;

    // 0x18109490b: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t565;
    *(uint8_t*)0x7fff001fee46 = t566;
    *(uint8_t*)0x7fff001fee45 = t567;
    *(uint8_t*)0x7fff001fee44 = t568;
    *(uint8_t*)0x7fff001fee43 = t569;
    *(uint8_t*)0x7fff001fee42 = t570;
    *(uint8_t*)0x7fff001fee41 = t571;
    *(uint64_t*)0x7fff001fee40 = v6233;

    // 0x18109490f: mov qword ptr [r12 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t576;
    *(uint8_t*)0x7fff001fee7e = t577;
    *(uint8_t*)0x7fff001fee7d = t578;
    *(uint8_t*)0x7fff001fee7c = t579;
    *(uint8_t*)0x7fff001fee7b = t580;
    *(uint8_t*)0x7fff001fee7a = t581;
    *(uint8_t*)0x7fff001fee79 = t582;
    *(uint64_t*)0x7fff001fee78 = v6304;

    // 0x181094914: adc edx, 0
    *(bytes<0>*)<sym> = t583;

    // 0x181094917: sub edx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x181094919: add edx, 0x2c021188
    *(bytes<0>*)<sym> = t585;

    // 0x181094939: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6512;

    // 0x181094984: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t586;
    *(uint8_t*)0x7fff001feebe = t587;
    *(uint8_t*)0x7fff001feebd = t588;
    *(uint8_t*)0x7fff001feebc = t589;
    *(uint8_t*)0x7fff001feebb = t590;
    *(uint8_t*)0x7fff001feeba = t591;
    *(uint8_t*)0x7fff001feeb9 = t592;
    *(uint64_t*)0x7fff001feeb8 = v6621;

    // 0x1810949fa: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t593;
    *(uint8_t*)0x7fff001feec6 = t594;
    *(uint8_t*)0x7fff001feec5 = t595;
    *(uint8_t*)0x7fff001feec4 = t596;
    *(uint8_t*)0x7fff001feec3 = t597;
    *(uint8_t*)0x7fff001feec2 = t598;
    *(uint8_t*)0x7fff001feec1 = t599;
    *(uint64_t*)0x7fff001feec0 = v6765;

    // 0x181094a09: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6784;

    // 0x181094a55: mov qword ptr [r12 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t600;
    *(uint8_t*)0x7fff001fef06 = t601;
    *(uint8_t*)0x7fff001fef05 = t602;
    *(uint8_t*)0x7fff001fef04 = t603;
    *(uint8_t*)0x7fff001fef03 = t604;
    *(uint8_t*)0x7fff001fef02 = t605;
    *(uint8_t*)0x7fff001fef01 = t606;
    *(uint64_t*)0x7fff001fef00 = v6856;

    // 0x181094a8a: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t607;
    *(uint8_t*)0x7fff001fef0e = t608;
    *(uint8_t*)0x7fff001fef0d = t609;
    *(uint8_t*)0x7fff001fef0c = t610;
    *(uint8_t*)0x7fff001fef0b = t611;
    *(uint8_t*)0x7fff001fef0a = t612;
    *(uint8_t*)0x7fff001fef09 = t613;
    *(uint64_t*)0x7fff001fef08 = v6937;

    // 0x181094aae: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v6988;

    // 0x181094abd: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7007;

    // 0x181094b13: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t614;
    *(uint8_t*)0x7fff001fefde = t615;
    *(uint8_t*)0x7fff001fefdd = t616;
    *(uint8_t*)0x7fff001fefdc = t617;
    *(uint8_t*)0x7fff001fefdb = t618;
    *(uint8_t*)0x7fff001fefda = t619;
    *(uint8_t*)0x7fff001fefd9 = t620;
    *(uint64_t*)0x7fff001fefd8 = v7085;

    // 0x181094b66: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t621;
    *(uint8_t*)0x7fff001fefe6 = t622;
    *(uint8_t*)0x7fff001fefe5 = t623;
    *(uint8_t*)0x7fff001fefe4 = t624;
    *(uint8_t*)0x7fff001fefe3 = t625;
    *(uint8_t*)0x7fff001fefe2 = t626;
    *(uint8_t*)0x7fff001fefe1 = t627;
    *(uint64_t*)0x7fff001fefe0 = v7162;

    // 0x181094b78: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7181;

    // 0x181094b8d: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7196;

    // 0x18039813a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x18039813f;

    // 0x180398147: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x18039814c;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t628;
    *(uint8_t*)0x7fff001feff6 = t629;
    *(uint8_t*)0x7fff001feff5 = t630;
    *(uint8_t*)0x7fff001feff4 = t631;
    *(uint8_t*)0x7fff001feff3 = t632;
    *(uint8_t*)0x7fff001feff2 = t633;
    *(uint8_t*)0x7fff001feff1 = t634;
    *(uint64_t*)0x7fff001feff0 = v7421;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t635;
    *(uint8_t*)0x7fff001fefee = t636;
    *(uint8_t*)0x7fff001fefed = t637;
    *(uint8_t*)0x7fff001fefec = t638;
    *(uint8_t*)0x7fff001fefeb = t639;
    *(uint8_t*)0x7fff001fefea = t640;
    *(uint8_t*)0x7fff001fefe9 = t641;
    *(uint64_t*)0x7fff001fefe8 = v7425;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t642;
    *(uint8_t*)0x7fff001fefe6 = t643;
    *(uint8_t*)0x7fff001fefe5 = t644;
    *(uint8_t*)0x7fff001fefe4 = t645;
    *(uint8_t*)0x7fff001fefe3 = t646;
    *(uint8_t*)0x7fff001fefe2 = t647;
    *(uint8_t*)0x7fff001fefe1 = t648;
    *(uint64_t*)0x7fff001fefe0 = v7445;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7435;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t649;
    *(uint8_t*)0x7fff001fefd6 = t650;
    *(uint8_t*)0x7fff001fefd5 = t651;
    *(uint8_t*)0x7fff001fefd4 = t652;
    *(uint8_t*)0x7fff001fefd3 = t653;
    *(uint8_t*)0x7fff001fefd2 = t654;
    *(uint8_t*)0x7fff001fefd1 = t655;
    *(uint64_t*)0x7fff001fefd0 = v7441;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t656;
    *(uint8_t*)0x7fff001fefce = t657;
    *(uint8_t*)0x7fff001fefcd = t658;
    *(uint8_t*)0x7fff001fefcc = t659;
    *(uint8_t*)0x7fff001fefcb = t660;
    *(uint8_t*)0x7fff001fefca = t661;
    *(uint8_t*)0x7fff001fefc9 = t662;
    *(uint64_t*)0x7fff001fefc8 = v7399;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t663;
    *(uint8_t*)0x7fff001fefc6 = t664;
    *(uint8_t*)0x7fff001fefc5 = t665;
    *(uint8_t*)0x7fff001fefc4 = t666;
    *(uint8_t*)0x7fff001fefc3 = t667;
    *(uint8_t*)0x7fff001fefc2 = t668;
    *(uint8_t*)0x7fff001fefc1 = t669;
    *(uint64_t*)0x7fff001fefc0 = v7455;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t670;
    *(uint8_t*)0x7fff001fefbe = t671;
    *(uint8_t*)0x7fff001fefbd = t672;
    *(uint8_t*)0x7fff001fefbc = t673;
    *(uint8_t*)0x7fff001fefbb = t674;
    *(uint8_t*)0x7fff001fefba = t675;
    *(uint8_t*)0x7fff001fefb9 = t676;
    *(uint64_t*)0x7fff001fefb8 = v7433;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7587;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7587;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t677;
    *(uint8_t*)0x7fff001fefb6 = t678;
    *(uint8_t*)0x7fff001fefb5 = t679;
    *(uint8_t*)0x7fff001fefb4 = t680;
    *(uint8_t*)0x7fff001fefb3 = t681;
    *(uint8_t*)0x7fff001fefb2 = t682;
    *(uint8_t*)0x7fff001fefb1 = t683;
    *(uint64_t*)0x7fff001fefb0 = v7581;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7686;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t684;
    *(uint8_t*)0x7fff001fef86 = t685;
    *(uint8_t*)0x7fff001fef85 = t686;
    *(uint8_t*)0x7fff001fef84 = t687;
    *(uint8_t*)0x7fff001fef83 = t688;
    *(uint8_t*)0x7fff001fef82 = t689;
    *(uint8_t*)0x7fff001fef81 = t690;
    *(uint64_t*)0x7fff001fef80 = v7583;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t691;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7705;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t692;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t693;
    *(uint8_t*)0x7fff001fefa6 = t694;
    *(uint8_t*)0x7fff001fefa5 = t695;
    *(uint8_t*)0x7fff001fefa4 = t696;
    *(uint8_t*)0x7fff001fefa3 = t697;
    *(uint8_t*)0x7fff001fefa2 = t698;
    *(uint8_t*)0x7fff001fefa1 = t699;
    *(uint64_t*)0x7fff001fefa0 = v7427;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;
```
