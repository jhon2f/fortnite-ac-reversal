# Devirtualized pseudocode — chain bdll_1803b35b1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b35b1` |
| seed | `0xb8831418c436a13e` |
| insns_emulated | `3579` |
| expected_insns | `1073` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x961c31855ecb0bb4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1052 |
| raw mem_writes | 6132 |
| stmts after lifting | 2474 |
| constant-only writes before fold | 1119 |
| constant-only writes after fold  | 1119 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 559 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0xe74c39c00450a853
   rcx = 0xd44a5a2e8f5c0487
   rdx = 0x200
   r12 = 0x20928f71fdd518c7
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x961c31855ecb0bb6
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x0)
    t2 = (v2922 - v2920)
    t3 = (v2932 - v2800)
    t4 = (v2934 - v2855)
    t5 = (v2950 + v2942)
    t6 = (v2800 + v2920)
    t7 = (v2964 + v2855)
    t8 = (v2982 ^ v2980)
    t9 = (v2984 * v2980)
   t10 = (v2995 >> 0x3c)
   t11 = (v3004 >> 0x20)
   t12 = (v3006 >> (zext<64>(extract<7:0>(v2997)) & 0x3f))
   t13 = (v2972 + v2960)
   t14 = (v3013 ^ v2991)
   t15 = (v3028 * v2980)
   t16 = (v3041 ^ v3039)
   t17 = (v3043 * v3039)
   t18 = (v3054 >> 0x3c)
   t19 = (v3063 >> 0x20)
   t20 = (v3065 >> (zext<64>(extract<7:0>(v3056)) & 0x3f))
   t21 = (v3072 ^ v3050)
   t22 = (v3079 * v3039)
   t23 = (v3086 ^ v3035)
   t24 = (v3099 ^ v3090)
   t25 = (v3110 ^ v3108)
   t26 = (v3125 * v3108)
   t27 = (v3136 >> 0x3c)
   t28 = (v3145 >> 0x20)
   t29 = (v3147 >> (zext<64>(extract<7:0>(v3138)) & 0x3f))
   t30 = (v3154 ^ v3132)
   t31 = (v3161 * v3108)
   t32 = (v3168 ^ v3097)
   t33 = (v3190 ^ v3172)
   t34 = (v3192 | v3101)
   t35 = concat(0x0, ((v3211 == 1) ? 0x1 : 0x0))
   t36 = (v3217 ^ v3215)
   t37 = (v3219 * v3215)
   t38 = (v3230 >> 0x3c)
   t39 = (v3239 >> 0x20)
   t40 = (v3241 >> (zext<64>(extract<7:0>(v3232)) & 0x3f))
   t41 = (v3248 ^ v3226)
   t42 = (v3255 * v3215)
   t43 = (v3262 ^ v3097)
   t44 = concat(0x0, ((v3281 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3289)
   t46 = (v3308 * v3290)
   t47 = (v3310 + v2234)
   t48 = zext<?>(v3491)
   t49 = (v3519 - v3512)
   t50 = (v3529 + v3521)
   t51 = (v3512 + v2920)
   t52 = (v3543 + v3539)
   t53 = (v3624 - v3578)
   t54 = (v3634 + v3626)
   t55 = zext<?>(v3644)
   t56 = concat(extract<63:8>(v3645), 0x1)
   t57 = (v3578 + v2920)
   t58 = (v3673 + v3656)
   t59 = (v3752 - v3745)
   t60 = (v3762 + v3754)
   t61 = (v3745 + v2920)
   t62 = (v3776 + v3772)
   t63 = (v3833 + v3411)
   t64 = (v3835 + v3826)
   t65 = (v3843 ^ v3816)
   t66 = (v3784 - v3880)
   t67 = (v3873 + v3882)
   t68 = (v3898 + v3890)
   t69 = (v3938 ^ v3450)
   t70 = (v3946 * v3919)
   t71 = (v3953 + v3959)
   t72 = -(v3966)
   t73 = (v3984 + v3976)
   t74 = (v3994 + v3966)
   t75 = (v3996 + v4004)
   t76 = (v4024 - v4018)
   t77 = (v4018 + v3880)
   t78 = (v4065 + v3882)
   t79 = (v4080 + v4072)
   t80 = (v4145 - v4090)
   t81 = (v4090 + v3880)
   t82 = (v4260 + v3882)
   t83 = (v4275 + v4267)
   t84 = (v4291 + v3882)
   t85 = (v4298 - v4285)
   t86 = (v4314 + v4306)
   t87 = (v4285 + v3880)
   t88 = (v4407 - v4400)
   t89 = (v4417 + v4409)
   t90 = (v4400 + v4433)
   t91 = (v4435 + v4429)
   t92 = (v4477 + v3882)
   t93 = (v4492 + v4484)
   t94 = (v4508 + v3882)
   t95 = (v4515 - v4502)
   t96 = (v4531 + v4523)
   t97 = (v4502 + v3880)
   t98 = (v4553 + v4211)
   t99 = (v4563 + v4174)
  t100 = (v4595 - v4588)
  t101 = (v4605 + v4597)
  t102 = (v4588 + v4433)
  t103 = (v4619 + v4615)
  t104 = (v2924 - v4658)
  t105 = (v4673 + v4665)
  t106 = (v4658 + v4433)
  t107 = (v4687 + v4683)
  t108 = (v4726 + v3882)
  t109 = (v4741 + v4733)
  t110 = (v4759 + v3882)
  t111 = (v4766 - v4753)
  t112 = (v4782 + v4774)
  t113 = (v4814 + v3882)
  t114 = (v4833 - v4753)
  t115 = (v4753 + v3880)
  t116 = (v4843 + v4851)
  t117 = (v4835 - v4851)
  t118 = (v4896 + v3882)
  t119 = (v4911 + v4903)
  t120 = (v4957 + v3882)
  t121 = (v4972 + v4964)
  t122 = (v4988 + v3882)
  t123 = (v4995 - v4982)
  t124 = (v5011 + v5003)
  t125 = (v4982 + v3880)
  t126 = (v5085 + v3882)
  t127 = (v5100 + v5092)
  t128 = (v5112 + v3882)
  t129 = (v5127 + v5119)
  t130 = (v5156 - v5164)
  t131 = (v5176 + v5168)
  t132 = (v5186 & v5188)
  t133 = (v5190 + v5190)
  t134 = (v5205 - v5197)
  t135 = (v5228 >> 0x22)
  t136 = (v5237 >> 0x21)
  t137 = zext<?>(v5246)
  t138 = zext<?>(v5254)
  t139 = (v5215 + v5301)
  t140 = (v5303 & v5305)
  t141 = (v5188 + v5301)
  t142 = (v5325 & v5305)
  t143 = zext<?>(v5342)
  t144 = zext<?>(v5368)
  t145 = zext<?>(v5388)
  t146 = (v5389 << 0x22)
  t147 = (v5402 | v5307)
  t148 = (v5409 >> 0x28)
  t149 = (v5416 - v5423)
  t150 = (v5433 + v5423)
  t151 = (v5447 ^ v5445)
  t152 = (v5449 * v5445)
  t153 = (v5460 >> 0x3c)
  t154 = (v5469 >> 0x20)
  t155 = (v5471 >> (zext<64>(extract<7:0>(v5462)) & 0x3f))
  t156 = (v5478 ^ v5456)
  t157 = (v5494 ^ v5492)
  t158 = (v5496 * v5492)
  t159 = (v5507 >> 0x3c)
  t160 = (v5516 >> 0x20)
  t161 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
  t162 = (v5485 * v5445)
  t163 = (v5532 ^ v3097)
  t164 = (v5525 ^ v5503)
  t165 = (v5556 * v5492)
  t166 = (v5569 ^ v5567)
  t167 = (v5571 * v5567)
  t168 = (v5582 >> 0x3c)
  t169 = (v5591 >> 0x20)
  t170 = (v5593 >> (zext<64>(extract<7:0>(v5584)) & 0x3f))
  t171 = (v5600 ^ v5578)
  t172 = (v5607 * v5567)
  t173 = (v5614 ^ v5563)
  t174 = (v5627 ^ v5625)
  t175 = (v5629 * v5625)
  t176 = (v5640 >> 0x3c)
  t177 = (v5649 >> 0x20)
  t178 = (v5651 >> (zext<64>(extract<7:0>(v5642)) & 0x3f))
  t179 = (v5665 ^ v5618)
  t180 = (v5658 ^ v5636)
  t181 = (v5674 * v5625)
  t182 = (v5681 ^ v5563)
  t183 = (v5692 ^ v5685)
  t184 = (v5694 | v5667)
  t185 = (v5710 ^ v5708)
  t186 = (v5712 * v5708)
  t187 = (v5723 >> 0x3c)
  t188 = (v5732 >> 0x20)
  t189 = (v5734 >> (zext<64>(extract<7:0>(v5725)) & 0x3f))
  t190 = (v5741 ^ v5719)
  t191 = (v5748 * v5708)
  t192 = (v5755 ^ v5563)
  t193 = (v5766 ^ v5759)
  t194 = (v5775 + v5543)
  t195 = (v5777 * v3290)
  t196 = (v5811 - v5785)
  t197 = (v5768 | v5701)
  t198 = (v5164 + v3880)
  t199 = concat(0x0, ((v5837 == 1) ? 0x1 : 0x0))
  t200 = (v5847 ^ v5845)
  t201 = (v5849 * v5845)
  t202 = (v5860 >> 0x3c)
  t203 = (v5869 >> 0x20)
  t204 = (v5871 >> (zext<64>(extract<7:0>(v5862)) & 0x3f))
  t205 = zext<?>(v5896)
  t206 = (v5878 ^ v5856)
  t207 = (v5915 * v5845)
  t208 = (v5922 ^ v5563)
  t209 = (v5821 + v5785)
  t210 = (v5926 - v5933)
  t211 = (v5949 + v5941)
  t212 = (v5951 * v5897)
  t213 = (v5959 + v5933)
  t214 = (v6171 - v5971)
  t215 = (v6385 - v5971)
  t216 = (v6392 - v6194)
  t217 = (v6410 + v6402)
  t218 = (v6424 ^ v6420)
  t219 = (v6426 * v6420)
  t220 = (v6437 >> 0x3c)
  t221 = (v6446 >> 0x20)
  t222 = (v6448 >> (zext<64>(extract<7:0>(v6439)) & 0x3f))
  t223 = (v6464 ^ v6462)
  t224 = (v6466 * v6462)
  t225 = (v6477 >> 0x3c)
  t226 = (v6486 >> 0x20)
  t227 = (v6488 >> (zext<64>(extract<7:0>(v6479)) & 0x3f))
  t228 = (v6455 ^ v6433)
  t229 = (v6502 * v6420)
  t230 = (v6495 ^ v6473)
  t231 = (v6513 * v6462)
  t232 = (v6509 ^ v6520)
  t233 = (v6531 ^ v6524)
  t234 = (v6542 ^ v6540)
  t235 = (v6544 * v6540)
  t236 = (v6555 >> 0x3c)
  t237 = (v6564 >> 0x20)
  t238 = (v6566 >> (zext<64>(extract<7:0>(v6557)) & 0x3f))
  t239 = (v6573 ^ v6551)
  t240 = (v6580 * v6540)
  t241 = (v6587 ^ v6520)
  t242 = (v6598 ^ v6591)
  t243 = (v6609 ^ v6607)
  t244 = (v6611 * v6607)
  t245 = (v6622 >> 0x3c)
  t246 = (v6631 >> 0x20)
  t247 = (v6633 >> (zext<64>(extract<7:0>(v6624)) & 0x3f))
  t248 = (v6600 | v6533)
  t249 = (v6640 ^ v6618)
  t250 = (v6654 * v6607)
  t251 = (v6661 ^ v6520)
  t252 = (v6672 ^ v6665)
  t253 = (v6709 + v6400)
  t254 = (v6719 - v6711)
  t255 = (v6674 | v6647)
  t256 = concat(0x0, ((v6758 == 1) ? 0x1 : 0x0))
  t257 = (v6422 ^ v6762)
  t258 = (v6764 * v6762)
  t259 = (v6775 >> 0x3c)
  t260 = (v6784 >> 0x20)
  t261 = (v6786 >> (zext<64>(extract<7:0>(v6777)) & 0x3f))
  t262 = zext<?>(v6800)
  t263 = (v6793 ^ v6771)
  t264 = (v6808 * v6762)
  t265 = (v6815 ^ v6520)
  t266 = (v6837 - v6400)
  t267 = (v6839 - v6194)
  t268 = (v6855 - v6742)
  t269 = (v6871 + v6863)
  t270 = (v6711 + v3346)
  t271 = (v6881 + v6742)
  t272 = (v6897 + v6889)
  t273 = (v6873 * v6801)
  t274 = (v6899 + v6907)
  t275 = (v6961 + v6954)
  t276 = (v6965 - v6963)
  t277 = (v6967 + v6975)
  t278 = (v6977 * v6979)
  t279 = (v6954 + v6981)
  t280 = (v6987 - v6994)
  t281 = (v7010 | v5793)
  t282 = (v6967 + v7019)
  t283 = (v7021 - v6981)
  t284 = (v7023 * v7012)
  t285 = (v7002 - v7031)
  t286 = (v7043 + v7035)
  t287 = (v7059 - v6963)
  t288 = (v7066 - v6981)
  t289 = (v7074 - v7031)
  t290 = (v7082 - v7053)
  t291 = (v7098 + v7090)
  t292 = (v7108 * v6975)
  t293 = (v7110 + v6967)
  t294 = (v7114 - v6981)
  t295 = (v6981 + v6963)
  t296 = (v7122 - v7031)
  t297 = (v7130 + v7031)
  t298 = (v7138 - v7053)
  t299 = (v7146 + v7053)
  t300 = (v7154 - v7170)
  t301 = (v7162 + v7170)
  t302 = (v7190 + v7182)
  t303 = (v7174 * v6911)
  t304 = (v7192 + v7200)
  t305 = (v7223 - v7221)
  t306 = (v7244 * v7225)
  t307 = (v7246 + v7221)
  t308 = (v7214 - v7250)
  t309 = (v7260 + v7252)
  t310 = (v7262 * v7012)
  t311 = (v7274 & v7276)
  t312 = (v7278 + v7278)
  t313 = (v7276 + v7293)
  t314 = (v7295 - v7285)
  t315 = concat(extract<63:8>(v7200), 0x0)
  t316 = concat(extract<63:8>(v6979), 0x90)
  t317 = concat(extract<63:8>(v7200), 0x90)
  t318 = (v7311 * v7339)
  t319 = (v7297 & v7380)
  t320 = (v7391 >> 0x25)
  t321 = (v7389 >> 0x24)
  t322 = zext<?>(v7407)
  t323 = zext<?>(v7423)
  t324 = (v7299 & v7380)
  t325 = zext<?>(v7447)
  t326 = zext<?>(v7456)
  t327 = (v7457 << 0x25)
  t328 = (v7465 | v7432)
  t329 = (v7479 + v5207)
  t330 = (v7489 - v7250)
  t331 = (v7491 - v7270)
  t332 = (v7250 + v7270)
  t333 = (v7511 + v7507)
  t334 = (v7481 & v7521)
  t335 = concat(0x0, ((v7543 == 0) ? 0x1 : 0x0))
  t336 = zext<?>(v7547)
  t337 = zext<?>(v7558)
  t338 = zext<?>(v7576)
  t339 = (v7566 - v7250)
  t340 = zext<?>(v7593)
  t341 = (v7594 << 0x22)
  t342 = (v7585 + v7602)
  t343 = (v7609 - v7270)
  t344 = (v7270 + v7246)
  t345 = (v7633 - v7625)
  t346 = (v7617 - v7507)
  t347 = (v7635 - v7507)
  t348 = (v7513 + v7659)
  t349 = (v7651 - v7659)
  t350 = (v7671 * v6911)
  t351 = (v7690 + v7663)
  t352 = (v7704 * v7706)
  t353 = (v7708 * v6911)
  t354 = (v7712 + v7706)
  t355 = (v7724 + v3411)
  t356 = concat(extract<63:8>(v7663), 0x0)
  t357 = zext<?>(v7736)
  t358 = concat(extract<63:8>(v7737), 0x90)
  t359 = concat(extract<63:8>(v7204), 0x1)
  t360 = (v7841 * v3290)
  t361 = (v7847 + v7843)
  t362 = (v7843 - v7857)
  t363 = (v7869 + v7861)
  t364 = (v7871 * v5897)
  t365 = (v7861 - v7879)
  t366 = (v7891 + v7883)
  t367 = concat(extract<63:8>(v7204), 0x0)
  t368 = (v7883 - v7901)
  t369 = (v7927 + v7919)
  t370 = (v7952 | v7962)
  t371 = (v7971 * v7964)
  t372 = (v7973 + v4174)
  t373 = (v7998 - v7996)
  t374 = (v8000 - v4794)
  t375 = (v8016 + v8008)
  t376 = (v8018 * v7339)
  t377 = (v8030 + v7996)
  t378 = (v8032 + v8026)
  t379 = (v8059 - v7472)
  t380 = (v8061 * v7964)
  t381 = (v8069 + v7472)
  t382 = (v8096 * v7962)
  t383 = (v8100 + v8094)
  t384 = (v8178 - v8176)
  t385 = (v8188 + v8180)
  t386 = (v8176 + v3346)
  t387 = (v8208 + v8206)
  t388 = (v8190 * v7962)
  t389 = (v8210 + v8218)
  t390 = (v7919 - v7939)
  t391 = (v8249 + v8241)
  t392 = (v8251 * v7962)
  t393 = (v7857 + v3327)
  t394 = (v8263 + v7879)
  t395 = (v8271 + v7901)
  t396 = (v8279 + v7939)
  t397 = (v8287 + v8259)
  t398 = (v8303 + v8295)
  t399 = (v8305 + v6913)
  t400 = (v8513 << 0x28)
  t401 = (v8515 | v8365)
  t402 = (v8531 * v8529)
  t403 = (v8537 >> 0x20)
  t404 = (v8546 >> 0x3c)
  t405 = (v8539 >> (zext<64>(extract<7:0>(v8548)) & 0x3f))
  t406 = (v8555 ^ v8533)
  t407 = (v8562 * v8529)
  t408 = (v8569 ^ v8522)
  t409 = (v8594 * v8573)
  t410 = (v8600 ^ v8596)
  t411 = (v8511 << (zext<64>(extract<7:0>(v8602)) & 0x3f))
  t412 = (v8632 * v8573)
  t413 = (v8638 ^ v8522)
  t414 = (v8640 ^ v8634)
  t415 = (v8654 * v8573)
  t416 = (v8660 - v8656)
  t417 = extract<63:56>(v2059)
  t418 = extract<55:48>(v2059)
  t419 = extract<47:40>(v2059)
  t420 = extract<39:32>(v2059)
  t421 = extract<31:24>(v2059)
  t422 = extract<23:16>(v2059)
  t423 = extract<15:8>(v2059)
  t424 = extract<63:56>(v2050)
  t425 = extract<55:48>(v2050)
  t426 = extract<47:40>(v2050)
  t427 = extract<39:32>(v2050)
  t428 = extract<31:24>(v2050)
  t429 = extract<23:16>(v2050)
  t430 = extract<15:8>(v2050)
  t431 = extract<63:56>(v2056)
  t432 = extract<55:48>(v2056)
  t433 = extract<47:40>(v2056)
  t434 = extract<39:32>(v2056)
  t435 = extract<31:24>(v2056)
  t436 = extract<23:16>(v2056)
  t437 = extract<15:8>(v2056)
  t438 = extract<63:56>(v2048)
  t439 = extract<55:48>(v2048)
  t440 = extract<47:40>(v2048)
  t441 = extract<39:32>(v2048)
  t442 = extract<31:24>(v2048)
  t443 = extract<23:16>(v2048)
  t444 = extract<15:8>(v2048)
  t445 = extract<63:56>(v2049)
  t446 = extract<55:48>(v2049)
  t447 = extract<47:40>(v2049)
  t448 = extract<39:32>(v2049)
  t449 = extract<31:24>(v2049)
  t450 = extract<23:16>(v2049)
  t451 = extract<15:8>(v2049)
  t452 = extract<63:56>(v2055)
  t453 = extract<55:48>(v2055)
  t454 = extract<47:40>(v2055)
  t455 = extract<39:32>(v2055)
  t456 = extract<31:24>(v2055)
  t457 = extract<23:16>(v2055)
  t458 = extract<15:8>(v2055)
  t459 = extract<63:56>(v2054)
  t460 = extract<55:48>(v2054)
  t461 = extract<47:40>(v2054)
  t462 = extract<39:32>(v2054)
  t463 = extract<31:24>(v2054)
  t464 = extract<23:16>(v2054)
  t465 = extract<15:8>(v2054)
  t466 = extract<63:56>(v2051)
  t467 = extract<55:48>(v2051)
  t468 = extract<47:40>(v2051)
  t469 = extract<39:32>(v2051)
  t470 = extract<31:24>(v2051)
  t471 = extract<23:16>(v2051)
  t472 = extract<15:8>(v2051)
  t473 = extract<63:56>(v2247)
  t474 = extract<55:48>(v2247)
  t475 = extract<47:40>(v2247)
  t476 = extract<39:32>(v2247)
  t477 = extract<31:24>(v2247)
  t478 = extract<23:16>(v2247)
  t479 = extract<15:8>(v2247)
  t480 = extract<63:56>(v2058)
  t481 = extract<55:48>(v2058)
  t482 = extract<47:40>(v2058)
  t483 = extract<39:32>(v2058)
  t484 = extract<31:24>(v2058)
  t485 = extract<23:16>(v2058)
  t486 = extract<15:8>(v2058)
  t487 = extract<63:56>(v2053)
  t488 = extract<55:48>(v2053)
  t489 = extract<47:40>(v2053)
  t490 = extract<39:32>(v2053)
  t491 = extract<31:24>(v2053)
  t492 = extract<23:16>(v2053)
  t493 = extract<15:8>(v2053)
  t494 = extract<63:56>(v2057)
  t495 = extract<55:48>(v2057)
  t496 = extract<47:40>(v2057)
  t497 = extract<39:32>(v2057)
  t498 = extract<31:24>(v2057)
  t499 = extract<23:16>(v2057)
  t500 = extract<15:8>(v2057)
  t501 = extract<63:56>(v2794)
  t502 = extract<55:48>(v2794)
  t503 = extract<47:40>(v2794)
  t504 = extract<39:32>(v2794)
  t505 = extract<31:24>(v2794)
  t506 = extract<23:16>(v2794)
  t507 = extract<15:8>(v2794)
  t508 = extract<63:56>(v3097)
  t509 = extract<55:48>(v3097)
  t510 = extract<47:40>(v3097)
  t511 = extract<39:32>(v3097)
  t512 = extract<31:24>(v3097)
  t513 = extract<23:16>(v3097)
  t514 = extract<15:8>(v3097)
  t515 = (v3266 - v3273)
  t516 = (extract<31:0>(v3287) & extract<31:0>(v3213))
  t517 = extract<63:56>(v3290)
  t518 = extract<55:48>(v3290)
  t519 = extract<47:40>(v3290)
  t520 = extract<39:32>(v3290)
  t521 = extract<31:24>(v3289)
  t522 = extract<23:16>(v3289)
  t523 = extract<15:8>(v3289)
  t524 = extract<63:56>(v3327)
  t525 = extract<55:48>(v3327)
  t526 = extract<47:40>(v3327)
  t527 = extract<39:32>(v3327)
  t528 = extract<31:24>(v3327)
  t529 = extract<23:16>(v3327)
  t530 = extract<15:8>(v3327)
  t531 = extract<63:56>(v3359)
  t532 = extract<55:48>(v3359)
  t533 = extract<47:40>(v3359)
  t534 = extract<39:32>(v3359)
  t535 = extract<31:24>(v3359)
  t536 = extract<23:16>(v3359)
  t537 = extract<15:8>(v3359)
  t538 = extract<63:56>(v3372)
  t539 = extract<55:48>(v3372)
  t540 = extract<47:40>(v3372)
  t541 = extract<39:32>(v3372)
  t542 = extract<31:24>(v3372)
  t543 = extract<23:16>(v3372)
  t544 = extract<15:8>(v3372)
  t545 = extract<63:56>(v3385)
  t546 = extract<55:48>(v3385)
  t547 = extract<47:40>(v3385)
  t548 = extract<39:32>(v3385)
  t549 = extract<31:24>(v3385)
  t550 = extract<23:16>(v3385)
  t551 = extract<15:8>(v3385)
  t552 = extract<63:56>(v3398)
  t553 = extract<55:48>(v3398)
  t554 = extract<47:40>(v3398)
  t555 = extract<39:32>(v3398)
  t556 = extract<31:24>(v3398)
  t557 = extract<23:16>(v3398)
  t558 = extract<15:8>(v3398)
  t559 = extract<63:56>(v3411)
  t560 = extract<55:48>(v3411)
  t561 = extract<47:40>(v3411)
  t562 = extract<39:32>(v3411)
  t563 = extract<31:24>(v3411)
  t564 = extract<23:16>(v3411)
  t565 = extract<15:8>(v3411)
  t566 = extract<63:56>(v3437)
  t567 = extract<55:48>(v3437)
  t568 = extract<47:40>(v3437)
  t569 = extract<39:32>(v3437)
  t570 = extract<31:24>(v3437)
  t571 = extract<23:16>(v3437)
  t572 = extract<15:8>(v3437)
  t573 = extract<63:56>(v3450)
  t574 = extract<55:48>(v3450)
  t575 = extract<47:40>(v3450)
  t576 = extract<39:32>(v3450)
  t577 = extract<31:24>(v3450)
  t578 = extract<23:16>(v3450)
  t579 = extract<15:8>(v3450)
  t580 = extract<63:56>(v3476)
  t581 = extract<55:48>(v3476)
  t582 = extract<47:40>(v3476)
  t583 = extract<39:32>(v3476)
  t584 = extract<31:24>(v3476)
  t585 = extract<23:16>(v3476)
  t586 = extract<15:8>(v3476)
  t587 = extract<31:0>(v2057)
  t588 = extract<31:0>(v3476)
  t589 = extract<31:0>(v2882)
  t590 = extract<63:56>(v2920)
  t591 = extract<55:48>(v2920)
  t592 = extract<47:40>(v2920)
  t593 = extract<39:32>(v2920)
  t594 = extract<31:24>(v2920)
  t595 = extract<23:16>(v2920)
  t596 = extract<15:8>(v2920)
  t597 = extract<63:56>(v3851)
  t598 = extract<55:48>(v3851)
  t599 = extract<47:40>(v3851)
  t600 = extract<39:32>(v3851)
  t601 = extract<31:24>(v3851)
  t602 = extract<23:16>(v3851)
  t603 = extract<15:8>(v3851)
  t604 = extract<63:56>(v4008)
  t605 = extract<55:48>(v4008)
  t606 = extract<47:40>(v4008)
  t607 = extract<39:32>(v4008)
  t608 = extract<31:24>(v4008)
  t609 = extract<23:16>(v4008)
  t610 = extract<15:8>(v4008)
  t611 = extract<63:56>(v4567)
  t612 = extract<55:48>(v4567)
  t613 = extract<47:40>(v4567)
  t614 = extract<39:32>(v4567)
  t615 = extract<31:24>(v4567)
  t616 = extract<23:16>(v4567)
  t617 = extract<15:8>(v4567)
  t618 = extract<63:56>(v5207)
  t619 = extract<55:48>(v5207)
  t620 = extract<47:40>(v5207)
  t621 = extract<39:32>(v5207)
  t622 = extract<31:24>(v5207)
  t623 = extract<23:16>(v5207)
  t624 = extract<15:8>(v5207)
  t625 = (extract<31:0>(v5239) & 0x144a2747)
  t626 = (extract<31:0>(v5230) - v5246)
  t627 = extract<63:56>(v5307)
  t628 = extract<55:48>(v5307)
  t629 = extract<47:40>(v5307)
  t630 = extract<39:32>(v5307)
  t631 = extract<31:24>(v5307)
  t632 = extract<23:16>(v5307)
  t633 = extract<15:8>(v5307)
  t634 = (v5327 - v5301)
  t635 = (v5254 + zext<?>(v5336))
  t636 = extract<7:0>(v2057)
  t637 = (v5327 - v5307)
  t638 = (v5342 - zext<?>(v5362))
  t639 = extract<63:56>(v5369)
  t640 = extract<55:48>(v5369)
  t641 = extract<47:40>(v5369)
  t642 = extract<39:32>(v5369)
  t643 = extract<31:24>(v5368)
  t644 = extract<23:16>(v5368)
  t645 = extract<15:8>(v5368)
  t646 = extract<31:0>((0xa2513a3 + v5369))
  t647 = extract<63:56>(v5389)
  t648 = extract<55:48>(v5389)
  t649 = extract<47:40>(v5389)
  t650 = extract<39:32>(v5389)
  t651 = extract<31:24>((0xa2513a3 + v5369))
  t652 = extract<23:16>((0xa2513a3 + v5369))
  t653 = extract<15:8>((0xa2513a3 + v5369))
  t654 = extract<63:56>(v5536)
  t655 = extract<55:48>(v5536)
  t656 = extract<47:40>(v5536)
  t657 = extract<39:32>(v5536)
  t658 = extract<31:24>(v5536)
  t659 = extract<23:16>(v5536)
  t660 = extract<15:8>(v5536)
  t661 = extract<63:56>(v5437)
  t662 = extract<55:48>(v5437)
  t663 = extract<47:40>(v5437)
  t664 = extract<39:32>(v5437)
  t665 = extract<31:24>(v5437)
  t666 = extract<23:16>(v5437)
  t667 = extract<15:8>(v5437)
  t668 = (extract<31:0>(v5843) & 0x1)
  t669 = extract<63:56>(v5897)
  t670 = extract<55:48>(v5897)
  t671 = extract<47:40>(v5897)
  t672 = extract<39:32>(v5897)
  t673 = extract<31:24>(v5896)
  t674 = extract<23:16>(v5896)
  t675 = extract<15:8>(v5896)
  t676 = (extract<31:0>(v6760) & 0x1)
  t677 = extract<63:56>(v6819)
  t678 = extract<55:48>(v6819)
  t679 = extract<47:40>(v6819)
  t680 = extract<39:32>(v6819)
  t681 = extract<31:24>(v6819)
  t682 = extract<23:16>(v6819)
  t683 = extract<15:8>(v6819)
  t684 = extract<63:56>(v6913)
  t685 = extract<55:48>(v6913)
  t686 = extract<47:40>(v6913)
  t687 = extract<39:32>(v6913)
  t688 = extract<31:24>(v6913)
  t689 = extract<23:16>(v6913)
  t690 = extract<15:8>(v6913)
  t691 = extract<63:56>(v7225)
  t692 = extract<55:48>(v7225)
  t693 = extract<47:40>(v7225)
  t694 = extract<39:32>(v7225)
  t695 = extract<31:24>(v7225)
  t696 = extract<23:16>(v7225)
  t697 = extract<15:8>(v7225)
  t698 = extract<63:56>(v7339)
  t699 = extract<55:48>(v7339)
  t700 = extract<47:40>(v7339)
  t701 = extract<39:32>(v7339)
  t702 = extract<31:24>(v6800)
  t703 = extract<23:16>(v6800)
  t704 = extract<15:8>(v6800)
  t705 = extract<63:56>(v7361)
  t706 = extract<55:48>(v7361)
  t707 = extract<47:40>(v7361)
  t708 = extract<39:32>(v7361)
  t709 = extract<31:24>(v7361)
  t710 = extract<23:16>(v7361)
  t711 = extract<15:8>(v7361)
  t712 = (extract<31:0>(v7400) & 0x43e33c9)
  t713 = (v7382 - v7293)
  t714 = (extract<31:0>(v7393) + zext<?>(v7417))
  t715 = (v7382 - v7432)
  t716 = (v7423 - (v7407 + zext<?>(v7441)))
  t717 = (v7447 + 0x61f19e4)
  t718 = (v7523 - v7521)
  t719 = (extract<31:0>(v7545) + v5368)
  t720 = (v5388 | 0x3f)
  t721 = (v7523 - v7566)
  t722 = (v7547 - (v7558 + zext<?>(v7570)))
  t723 = (v7576 + 0xa2513e2)
  t724 = extract<63:56>(v6911)
  t725 = extract<55:48>(v6911)
  t726 = extract<47:40>(v6911)
  t727 = extract<39:32>(v6911)
  t728 = extract<31:0>(v7321)
  t729 = extract<63:56>(v7757)
  t730 = extract<55:48>(v7757)
  t731 = extract<47:40>(v7757)
  t732 = extract<39:32>(v7757)
  t733 = extract<31:24>(v7757)
  t734 = extract<23:16>(v7757)
  t735 = extract<15:8>(v7757)
  t736 = extract<63:56>(v7770)
  t737 = extract<55:48>(v7770)
  t738 = extract<47:40>(v7770)
  t739 = extract<39:32>(v7770)
  t740 = extract<31:24>(v7770)
  t741 = extract<23:16>(v7770)
  t742 = extract<15:8>(v7770)
  t743 = extract<63:56>(v7204)
  t744 = extract<55:48>(v7204)
  t745 = extract<47:40>(v7204)
  t746 = extract<39:32>(v7204)
  t747 = extract<31:24>(v7204)
  t748 = extract<23:16>(v7204)
  t749 = extract<15:8>(v7204)
  t750 = extract<63:56>(v7702)
  t751 = extract<55:48>(v7702)
  t752 = extract<47:40>(v7702)
  t753 = extract<39:32>(v7702)
  t754 = extract<31:24>(v7702)
  t755 = extract<23:16>(v7702)
  t756 = extract<15:8>(v7702)
  t757 = extract<63:56>(v7716)
  t758 = extract<55:48>(v7716)
  t759 = extract<47:40>(v7716)
  t760 = extract<39:32>(v7716)
  t761 = extract<31:24>(v7716)
  t762 = extract<23:16>(v7716)
  t763 = extract<15:8>(v7716)
  t764 = extract<63:56>(v7977)
  t765 = extract<55:48>(v7977)
  t766 = extract<47:40>(v7977)
  t767 = extract<39:32>(v7977)
  t768 = extract<31:24>(v7977)
  t769 = extract<23:16>(v7977)
  t770 = extract<15:8>(v7977)
  t771 = extract<63:56>(v8040)
  t772 = extract<55:48>(v8040)
  t773 = extract<47:40>(v8040)
  t774 = extract<39:32>(v8040)
  t775 = extract<31:24>(v8040)
  t776 = extract<23:16>(v8040)
  t777 = extract<15:8>(v8040)
  t778 = extract<63:56>(v8073)
  t779 = extract<55:48>(v8073)
  t780 = extract<47:40>(v8073)
  t781 = extract<39:32>(v8073)
  t782 = extract<31:24>(v8073)
  t783 = extract<23:16>(v8073)
  t784 = extract<15:8>(v8073)
  t785 = extract<63:56>(v8104)
  t786 = extract<55:48>(v8104)
  t787 = extract<47:40>(v8104)
  t788 = extract<39:32>(v8104)
  t789 = extract<31:24>(v8104)
  t790 = extract<23:16>(v8104)
  t791 = extract<15:8>(v8104)
  t792 = extract<63:56>(v8222)
  t793 = extract<55:48>(v8222)
  t794 = extract<47:40>(v8222)
  t795 = extract<39:32>(v8222)
  t796 = extract<31:24>(v8222)
  t797 = extract<23:16>(v8222)
  t798 = extract<15:8>(v8222)
  t799 = extract<63:56>(v8371)
  t800 = extract<55:48>(v8371)
  t801 = extract<47:40>(v8371)
  t802 = extract<39:32>(v8371)
  t803 = extract<31:24>(v8371)
  t804 = extract<23:16>(v8371)
  t805 = extract<15:8>(v8371)
  t806 = extract<63:56>(v8375)
  t807 = extract<55:48>(v8375)
  t808 = extract<47:40>(v8375)
  t809 = extract<39:32>(v8375)
  t810 = extract<31:24>(v8375)
  t811 = extract<23:16>(v8375)
  t812 = extract<15:8>(v8375)
  t813 = extract<63:56>(v8385)
  t814 = extract<55:48>(v8385)
  t815 = extract<47:40>(v8385)
  t816 = extract<39:32>(v8385)
  t817 = extract<31:24>(v8385)
  t818 = extract<23:16>(v8385)
  t819 = extract<15:8>(v8385)
  t820 = extract<63:56>(v8391)
  t821 = extract<55:48>(v8391)
  t822 = extract<47:40>(v8391)
  t823 = extract<39:32>(v8391)
  t824 = extract<31:24>(v8391)
  t825 = extract<23:16>(v8391)
  t826 = extract<15:8>(v8391)
  t827 = extract<63:56>(v8349)
  t828 = extract<55:48>(v8349)
  t829 = extract<47:40>(v8349)
  t830 = extract<39:32>(v8349)
  t831 = extract<31:24>(v8349)
  t832 = extract<23:16>(v8349)
  t833 = extract<15:8>(v8349)
  t834 = extract<63:56>(v8383)
  t835 = extract<55:48>(v8383)
  t836 = extract<47:40>(v8383)
  t837 = extract<39:32>(v8383)
  t838 = extract<31:24>(v8383)
  t839 = extract<23:16>(v8383)
  t840 = extract<15:8>(v8383)
  t841 = -(v8511)
  t842 = extract<7:0>(v8656)
  t843 = (0x2 * extract<7:0>(v8656))
  t844 = (0x3 * extract<7:0>(v8656))
  t845 = (0x4 * extract<7:0>(v8656))
  t846 = (0x5 * extract<7:0>(v8656))
  t847 = (0x6 * extract<7:0>(v8656))
  t848 = (0x7 * extract<7:0>(v8656))
  t849 = (0x8 * extract<7:0>(v8656))
  t850 = (0x9 * extract<7:0>(v8656))
  t851 = (0xa * extract<7:0>(v8656))
  t852 = (0xb * extract<7:0>(v8656))
  t853 = (0xc * extract<7:0>(v8656))
  t854 = (0xd * extract<7:0>(v8656))
  t855 = (0xe * extract<7:0>(v8656))
  t856 = (0xf * extract<7:0>(v8656))
  t857 = (0x10 * extract<7:0>(v8656))
  t858 = (0x11 * extract<7:0>(v8656))
  t859 = (0x12 * extract<7:0>(v8656))
  t860 = (0x13 * extract<7:0>(v8656))
  t861 = (0x14 * extract<7:0>(v8656))
  t862 = (0x15 * extract<7:0>(v8656))
  t863 = (0x16 * extract<7:0>(v8656))
  t864 = (0x17 * extract<7:0>(v8656))
  t865 = (0x18 * extract<7:0>(v8656))
  t866 = (0x19 * extract<7:0>(v8656))
  t867 = (0x1a * extract<7:0>(v8656))
  t868 = (0x1b * extract<7:0>(v8656))
  t869 = (0x1c * extract<7:0>(v8656))
  t870 = (0x1d * extract<7:0>(v8656))
  t871 = (0x1e * extract<7:0>(v8656))
  t872 = (0x1f * extract<7:0>(v8656))
  t873 = (0x20 * extract<7:0>(v8656))
  t874 = (0x21 * extract<7:0>(v8656))
  t875 = (0x22 * extract<7:0>(v8656))
  t876 = (0x23 * extract<7:0>(v8656))
  t877 = (0x24 * extract<7:0>(v8656))
  t878 = (0x25 * extract<7:0>(v8656))
  t879 = (0x26 * extract<7:0>(v8656))
  t880 = (0x27 * extract<7:0>(v8656))
  t881 = (0x28 * extract<7:0>(v8656))
  t882 = (0x29 * extract<7:0>(v8656))
  t883 = (0x2a * extract<7:0>(v8656))
  t884 = (0x2b * extract<7:0>(v8656))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801dd4d9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b6142d: mov rbp, rsp
    rbp = v2770;

    // 0x180b61437: mov r9, r12
    r9 = v2673;

    // 0x180b6143a: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x180b6143f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180b61466: mov rdx, rcx
    rdx = v2824;

    // 0x180b61486: imul rax, rdx
    rax = v2847;

    // 0x180b6148a: mov rbx, rdx
    rbx = v2826;

    // 0x180b6149e: setb r15b
    r15 = t1;

    // 0x180b614b8: mov r10, rdx
    r10 = v2905;

    // 0x180b614bf: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x180b614ce: sub rdx, r14
    rdx = t2;

    // 0x180b614d1: mov rcx, rdx
    rcx = v2924;

    // 0x180b614d4: sub rcx, rdi
    rcx = t3;

    // 0x180b614d7: sub rcx, rax
    rcx = t4;

    // 0x180b614e4: add rsi, rcx
    rsi = t5;

    // 0x180b614e7: imul rsi, r10
    rsi = v2952;

    // 0x180b614eb: add rdi, r14
    rdi = t6;

    // 0x180b614ee: add rdi, rax
    rdi = t7;

    // 0x180b614fb: mov r8, r11
    r8 = v2794;

    // 0x180b614fe: xor r8, rax
    r8 = t8;

    // 0x180b61501: imul r8, rax
    r8 = t9;

    // 0x180b61505: mov rcx, r8
    rcx = v2991;

    // 0x180b61508: shr rcx, 0x3c
    rcx = t10;

    // 0x180b6150c: mov r10, r8
    r10 = v2991;

    // 0x180b6150f: shr r10, 0x20
    r10 = t11;

    // 0x180b61513: shr r10, cl
    r10 = t12;

    // 0x180b61516: add rdi, rsi
    rdi = t13;

    // 0x180b61519: xor r10, r8
    r10 = t14;

    // 0x180b6151c: imul r10, rax
    r10 = t15;

    // 0x180b6152a: mov rsi, r11
    rsi = v2794;

    // 0x180b6152d: xor rsi, rax
    rsi = t16;

    // 0x180b61530: imul rsi, rax
    rsi = t17;

    // 0x180b61534: mov rcx, rsi
    rcx = v3050;

    // 0x180b61537: shr rcx, 0x3c
    rcx = t18;

    // 0x180b6153b: mov r8, rsi
    r8 = v3050;

    // 0x180b6153e: shr r8, 0x20
    r8 = t19;

    // 0x180b61542: shr r8, cl
    r8 = t20;

    // 0x180b61545: xor r8, rsi
    r8 = t21;

    // 0x180b61548: imul r8, rax
    r8 = t22;

    // 0x180b6154c: xor r8, r10
    r8 = t23;

    // 0x180b6154f: mov r12, r10
    r12 = v3035;

    // 0x180b6155c: xor rsi, r8
    rsi = t24;

    // 0x180b61569: mov r8, r11
    r8 = v2794;

    // 0x180b6156c: mov r10, r11
    r10 = v2794;

    // 0x180b61576: xor r8, rax
    r8 = t25;

    // 0x180b61579: imul r8, rax
    r8 = t26;

    // 0x180b6157d: mov rcx, r8
    rcx = v3132;

    // 0x180b61580: shr rcx, 0x3c
    rcx = t27;

    // 0x180b61584: mov r11, r8
    r11 = v3132;

    // 0x180b61587: shr r11, 0x20
    r11 = t28;

    // 0x180b6158b: shr r11, cl
    r11 = t29;

    // 0x180b6158e: xor r11, r8
    r11 = t30;

    // 0x180b61591: imul r11, rax
    r11 = t31;

    // 0x180b61595: xor r11, r12
    r11 = t32;

    // 0x180b615a6: xor rcx, r11
    rcx = t33;

    // 0x180b615ab: or rcx, rsi
    rcx = t34;

    // 0x180b615ae: sete al
    rax = t35;

    // 0x180b615bb: mov r8, r10
    r8 = v3112;

    // 0x180b615be: xor r8, rsi
    r8 = t36;

    // 0x180b615c1: imul r8, rsi
    r8 = t37;

    // 0x180b615c5: mov rcx, r8
    rcx = v3226;

    // 0x180b615c8: shr rcx, 0x3c
    rcx = t38;

    // 0x180b615cc: mov r11, r8
    r11 = v3226;

    // 0x180b615cf: shr r11, 0x20
    r11 = t39;

    // 0x180b615d3: shr r11, cl
    r11 = t40;

    // 0x180b615d6: xor r11, r8
    r11 = t41;

    // 0x180b615d9: imul r11, rsi
    r11 = t42;

    // 0x180b615dd: xor r11, r12
    r11 = t43;

    // 0x180b615fa: sete cl
    rcx = t44;

    // 0x180b615fd: and ecx, eax
    rcx = t45;

    // 0x180b6160d: imul rax, rcx
    rax = t46;

    // 0x180b61611: mov rcx, r9
    rcx = v2792;

    // 0x180b6161b: add rax, qword ptr [r9 + 0x50]
    rax = t47;

    // 0x180b61626: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x180b61630: mov rax, qword ptr [r9 + 0x38]
    rax = v2050;

    // 0x180b61638: mov rax, qword ptr [r9 + 0x78]
    rax = v2048;

    // 0x180b61643: mov rax, qword ptr [r9 + 0x80]
    rax = v2049;

    // 0x180b6164e: mov rax, qword ptr [r9 + 0xa0]
    rax = v2055;

    // 0x180b6165c: mov r8, qword ptr [r9 + 0xb8]
    r8 = v2054;

    // 0x180b6166a: mov rax, qword ptr [r9 + 0xc0]
    rax = v2398;

    // 0x180b61675: mov rax, qword ptr [r9 + 0xc8]
    rax = v2051;

    // 0x180b61683: mov rax, qword ptr [r9 + 0xf0]
    rax = v2247;

    // 0x180b6169c: mov rax, qword ptr [r9 + 0x138]
    rax = v2053;

    // 0x180b616a7: mov r9, qword ptr [r9 + 0x170]
    r9 = v2411;

    // 0x180b616ae: mov ecx, dword ptr [rcx + 0x178]
    rcx = t48;

    // 0x180b616d1: mov rcx, rdx
    rcx = v2924;

    // 0x180b616d4: sub rcx, rsi
    rcx = t49;

    // 0x180b616e1: add rdi, rcx
    rdi = t50;

    // 0x180b616e4: imul rdi, rbx
    rdi = v3531;

    // 0x180b616e8: add rsi, r14
    rsi = t51;

    // 0x180b616eb: add rsi, rdi
    rsi = t52;

    // 0x180b61739: mov rsi, rdx
    rsi = v2924;

    // 0x180b6173c: sub rsi, rcx
    rsi = t53;

    // 0x180b61749: add r11, rsi
    r11 = t54;

    // 0x180b6174c: mov esi, r15d
    rsi = t55;

    // 0x180b6174f: or sil, r10b
    rsi = t56;

    // 0x180b61756: imul r11, rax
    r11 = v3636;

    // 0x180b6175a: mov rdi, rax
    rdi = v3654;

    // 0x180b61761: add rcx, r14
    rcx = t57;

    // 0x180b61764: add rcx, r11
    rcx = t58;

    // 0x180b617aa: mov rsi, rdx
    rsi = v2924;

    // 0x180b617ad: sub rsi, rcx
    rsi = t59;

    // 0x180b617ba: add r11, rsi
    r11 = t60;

    // 0x180b617bd: imul r11, rdi
    r11 = v3764;

    // 0x180b617c1: add rcx, r14
    rcx = t61;

    // 0x180b617c4: mov rdi, r14
    rdi = v2920;

    // 0x180b617cb: add rcx, r11
    rcx = t62;

    // 0x180b617ff: add r15, r8
    r15 = t63;

    // 0x180b61802: add r15, rsi
    r15 = t64;

    // 0x180b61805: xor r15, r11
    r15 = t65;

    // 0x180b6182a: sub rdi, r12
    rdi = t66;

    // 0x180b6182d: add rsi, rdi
    rsi = t67;

    // 0x180b6183a: add r11, rsi
    r11 = t68;

    // 0x180b61871: xor rax, qword ptr [rbp - 0x78]
    rax = t69;

    // 0x180b61875: imul rax, r15
    rax = t70;

    // 0x180b61886: add rax, rsi
    rax = t71;

    // 0x180b61889: mov rsi, r9
    rsi = v3489;

    // 0x180b6188c: sub rsi, rax
    rsi = t72;

    // 0x180b61899: add r15, rsi
    r15 = t73;

    // 0x180b618a6: add rsi, rax
    rsi = t74;

    // 0x180b618a9: imul r15, r10
    r15 = v3986;

    // 0x180b618ad: add rsi, r15
    rsi = t75;

    // 0x180b618b0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2905;

    // 0x180b618b4: imul r11, rbx
    r11 = v3900;

    // 0x180b618b8: mov rax, r9
    rax = v3489;

    // 0x180b618be: sub rax, r11
    rax = t76;

    // 0x180b618c1: add r11, r12
    r11 = t77;

    // 0x180b618c4: imul rax, r10
    rax = v4032;

    // 0x180b618d9: add rax, rdi
    rax = t78;

    // 0x180b618e6: add r11, rax
    r11 = t79;

    // 0x180b618e9: imul r11, rbx
    r11 = v4082;

    // 0x180b618ed: mov rax, r9
    rax = v3489;

    // 0x180b61913: add r15, rax
    r15 = v4137;

    // 0x180b6193d: sub r15, r11
    r15 = t80;

    // 0x180b61940: lea rax, [r11 + r12]
    rax = t81;

    // 0x180b61944: imul r15, r10
    r15 = v4182;

    // 0x180b61948: lea rsi, [rcx + r9]
    rsi = v4164;

    // 0x180b6194c: mov r14, r9
    r14 = v3489;

    // 0x180b61953: mov r9, rcx
    r9 = v4164;

    // 0x180b6195d: imul rsi, r10
    rsi = v4196;

    // 0x180b6197c: add rax, rdi
    rax = t82;

    // 0x180b61989: add r11, rax
    r11 = t83;

    // 0x180b6198c: imul r11, rbx
    r11 = v4277;

    // 0x180b6199d: add rax, rdi
    rax = t84;

    // 0x180b619a0: sub rax, r11
    rax = t85;

    // 0x180b619ad: add rsi, rax
    rsi = t86;

    // 0x180b619bd: mov r15, r14
    r15 = v4198;

    // 0x180b619dd: imul rax, r10
    rax = v4345;

    // 0x180b619e4: add r11, r12
    r11 = t87;

    // 0x180b619e7: imul rsi, r10
    rsi = v4316;

    // 0x180b619fc: mov rcx, rdx
    rcx = v2924;

    // 0x180b619ff: sub rcx, rax
    rcx = t88;

    // 0x180b61a0c: add rsi, rcx
    rsi = t89;

    // 0x180b61a0f: mov r15, qword ptr [rbp - 0x50]
    r15 = v3654;

    // 0x180b61a13: imul rsi, r15
    rsi = v4419;

    // 0x180b61a17: mov r14, qword ptr [rbp - 0x68]
    r14 = v2920;

    // 0x180b61a1b: add rax, r14
    rax = t90;

    // 0x180b61a1e: add rax, rsi
    rax = t91;

    // 0x180b61a4b: add rax, rdi
    rax = t92;

    // 0x180b61a58: add rcx, rax
    rcx = t93;

    // 0x180b61a5b: imul rcx, rbx
    rcx = v4494;

    // 0x180b61a6c: add rax, rdi
    rax = t94;

    // 0x180b61a6f: sub rax, rcx
    rax = t95;

    // 0x180b61a7c: add rsi, rax
    rsi = t96;

    // 0x180b61a7f: add rcx, r12
    rcx = t97;

    // 0x180b61a82: imul rsi, r10
    rsi = v4533;

    // 0x180b61a86: mov rax, qword ptr [rbp - 0x10]
    rax = v3476;

    // 0x180b61a8a: add rax, r9
    rax = t98;

    // 0x180b61a8d: imul rax, r10
    rax = v4555;

    // 0x180b61a91: add rax, r8
    rax = t99;

    // 0x180b61aa5: mov rcx, rdx
    rcx = v2924;

    // 0x180b61aa8: sub rcx, rax
    rcx = t100;

    // 0x180b61ab5: add rsi, rcx
    rsi = t101;

    // 0x180b61ab8: imul rsi, r15
    rsi = v4607;

    // 0x180b61abc: add rax, r14
    rax = t102;

    // 0x180b61abf: add rax, rsi
    rax = t103;

    // 0x180b61add: sub rdx, rax
    rdx = t104;

    // 0x180b61aea: add rcx, rdx
    rcx = t105;

    // 0x180b61aed: imul rcx, r15
    rcx = v4675;

    // 0x180b61af1: add rax, r14
    rax = t106;

    // 0x180b61af4: add rax, rcx
    rax = t107;

    // 0x180b61b12: add rax, rdi
    rax = t108;

    // 0x180b61b1f: add rdx, rax
    rdx = t109;

    // 0x180b61b22: mov r14, qword ptr [rbp - 0x40]
    r14 = v2826;

    // 0x180b61b26: imul rdx, r14
    rdx = v4743;

    // 0x180b61b37: add rax, rdi
    rax = t110;

    // 0x180b61b3a: sub rax, rdx
    rax = t111;

    // 0x180b61b47: add rcx, rax
    rcx = t112;

    // 0x180b61b6f: lea rax, [rsi + rdi]
    rax = t113;

    // 0x180b61b73: sub rax, rdx
    rax = t114;

    // 0x180b61b76: add rdx, r12
    rdx = t115;

    // 0x180b61b79: imul rcx, rbx
    rcx = v4784;

    // 0x180b61b7d: add rdx, rcx
    rdx = t116;

    // 0x180b61b80: sub rax, rcx
    rax = t117;

    // 0x180b61b83: imul rax, r10
    rax = v4863;

    // 0x180b61b98: add rax, rdi
    rax = t118;

    // 0x180b61ba5: add rcx, rax
    rcx = t119;

    // 0x180b61bc2: imul rcx, r10
    rcx = v4913;

    // 0x180b61bd7: add rax, rdi
    rax = t120;

    // 0x180b61be4: add rdx, rax
    rdx = t121;

    // 0x180b61be7: imul rdx, rbx
    rdx = v4974;

    // 0x180b61bf8: add rax, rdi
    rax = t122;

    // 0x180b61bfb: sub rax, rdx
    rax = t123;

    // 0x180b61c08: add rcx, rax
    rcx = t124;

    // 0x180b61c2c: add rdx, r12
    rdx = t125;

    // 0x180b61c2f: imul rcx, r10
    rcx = v5013;

    // 0x180b61c33: imul rsi, r10
    rsi = v5040;

    // 0x180b61c4f: add rax, rdi
    rax = t126;

    // 0x180b61c5c: add r15, rax
    r15 = t127;

    // 0x180b61c6c: add rax, rdi
    rax = t128;

    // 0x180b61c79: add rdi, rax
    rdi = t129;

    // 0x180b61c89: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3424;

    // 0x180b61c93: imul rdi, rbx
    rdi = v5129;

    // 0x180b61c97: sub rcx, rdi
    rcx = t130;

    // 0x180b61ca4: add rsi, rcx
    rsi = t131;

    // 0x180b61cb1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2794;

    // 0x180b61cb8: and rax, rbx
    rax = t132;

    // 0x180b61cbb: add rax, rax
    rax = t133;

    // 0x180b61cbe: mov rcx, rbx
    rcx = v5188;

    // 0x180b61cc1: sub rcx, rax
    rcx = t134;

    // 0x180b61cc4: mov rdx, rcx
    rdx = v5207;

    // 0x180b61cce: mov r9, rbx
    r9 = v5188;

    // 0x180b61cd1: shr r9, 0x22
    r9 = t135;

    // 0x180b61cd5: mov rax, rbx
    rax = v5188;

    // 0x180b61cd8: shr rax, 0x21
    rax = t136;

    // 0x180b61cdc: and eax, 0x144a2747
    rax = t137;

    // 0x180b61ce1: sub r9d, eax
    r9 = t138;

    // 0x180b61ce4: imul r15, r10
    r15 = v5102;

    // 0x180b61ce8: imul rsi, r10
    rsi = v5178;

    // 0x180b61cec: mov r11, r10
    r11 = v3616;

    // 0x180b61d06: lea r10, [rdx + rax]
    r10 = t139;

    // 0x180b61d14: and r10, r8
    r10 = t140;

    // 0x180b61d1e: lea rdx, [rbx + rax]
    rdx = t141;

    // 0x180b61d22: and rdx, r8
    rdx = t142;

    // 0x180b61d28: adc r9d, 0
    r9 = t143;

    // 0x180b61d2c: mov eax, dword ptr [rbp - 0x38]
    rax = t48;

    // 0x180b61d36: sbb r9d, 0
    r9 = t144;

    // 0x180b61d41: lea edx, [r9 + 0xa2513a3]
    rdx = t145;

    // 0x180b61d4f: shl rdx, 0x22
    rdx = t146;

    // 0x180b61d53: or rdx, r10
    rdx = t147;

    // 0x180b61d56: shr rdx, cl
    rdx = t148;

    // 0x180b61d59: mov rax, qword ptr [rbp - 0x10]
    rax = v3476;

    // 0x180b61d5d: sub rdx, rax
    rdx = t149;

    // 0x180b61d60: imul rdx, r11
    rdx = v5425;

    // 0x180b61d64: add rdx, rax
    rdx = t150;

    // 0x180b61d71: mov rax, rbx
    rax = v5188;

    // 0x180b61d74: xor rax, r8
    rax = t151;

    // 0x180b61d77: imul rax, r8
    rax = t152;

    // 0x180b61d7b: mov rcx, rax
    rcx = v5456;

    // 0x180b61d7e: shr rcx, 0x3c
    rcx = t153;

    // 0x180b61d82: mov r9, rax
    r9 = v5456;

    // 0x180b61d85: shr r9, 0x20
    r9 = t154;

    // 0x180b61d89: shr r9, cl
    r9 = t155;

    // 0x180b61d8c: xor r9, rax
    r9 = t156;

    // 0x180b61d99: mov r10, rbx
    r10 = v5188;

    // 0x180b61d9c: xor r10, rax
    r10 = t157;

    // 0x180b61d9f: imul r10, rax
    r10 = t158;

    // 0x180b61da3: mov rcx, r10
    rcx = v5503;

    // 0x180b61da6: shr rcx, 0x3c
    rcx = t159;

    // 0x180b61daa: mov r15, r10
    r15 = v5503;

    // 0x180b61dad: shr r15, 0x20
    r15 = t160;

    // 0x180b61db1: shr r15, cl
    r15 = t161;

    // 0x180b61db4: imul r9, r8
    r9 = t162;

    // 0x180b61db8: xor r9, qword ptr [rbp - 0x48]
    r9 = t163;

    // 0x180b61dbc: mov r11, r9
    r11 = v5536;

    // 0x180b61dc3: xor r15, r10
    r15 = t164;

    // 0x180b61dc6: imul r15, rax
    r15 = t165;

    // 0x180b61dd4: mov r9, rbx
    r9 = v5188;

    // 0x180b61dd7: xor r9, r8
    r9 = t166;

    // 0x180b61dda: imul r9, r8
    r9 = t167;

    // 0x180b61dde: mov rcx, r9
    rcx = v5578;

    // 0x180b61de1: shr rcx, 0x3c
    rcx = t168;

    // 0x180b61de5: mov rax, r9
    rax = v5578;

    // 0x180b61de8: shr rax, 0x20
    rax = t169;

    // 0x180b61dec: shr rax, cl
    rax = t170;

    // 0x180b61def: xor rax, r9
    rax = t171;

    // 0x180b61df2: imul rax, r8
    rax = t172;

    // 0x180b61df6: xor rax, r15
    rax = t173;

    // 0x180b61e03: mov r9, rbx
    r9 = v5188;

    // 0x180b61e06: xor r9, r8
    r9 = t174;

    // 0x180b61e09: imul r9, r8
    r9 = t175;

    // 0x180b61e0d: mov rcx, r9
    rcx = v5636;

    // 0x180b61e10: shr rcx, 0x3c
    rcx = t176;

    // 0x180b61e14: mov r10, r9
    r10 = v5636;

    // 0x180b61e17: shr r10, 0x20
    r10 = t177;

    // 0x180b61e1b: shr r10, cl
    r10 = t178;

    // 0x180b61e28: xor rcx, rax
    rcx = t179;

    // 0x180b61e2b: xor r10, r9
    r10 = t180;

    // 0x180b61e2e: imul r10, r8
    r10 = t181;

    // 0x180b61e32: xor r10, r15
    r10 = t182;

    // 0x180b61e3f: xor rax, r10
    rax = t183;

    // 0x180b61e42: or rax, rcx
    rax = t184;

    // 0x180b61e4f: mov r9, rbx
    r9 = v5188;

    // 0x180b61e52: xor r9, r8
    r9 = t185;

    // 0x180b61e55: imul r9, r8
    r9 = t186;

    // 0x180b61e59: mov rcx, r9
    rcx = v5719;

    // 0x180b61e5c: shr rcx, 0x3c
    rcx = t187;

    // 0x180b61e60: mov r10, r9
    r10 = v5719;

    // 0x180b61e63: shr r10, 0x20
    r10 = t188;

    // 0x180b61e67: shr r10, cl
    r10 = t189;

    // 0x180b61e6a: xor r10, r9
    r10 = t190;

    // 0x180b61e6d: imul r10, r8
    r10 = t191;

    // 0x180b61e71: xor r10, r15
    r10 = t192;

    // 0x180b61e7e: xor rcx, r10
    rcx = t193;

    // 0x180b61e8b: add r9, r11
    r9 = t194;

    // 0x180b61e8e: imul r9, qword ptr [rbp - 0x70]
    r9 = t195;

    // 0x180b61e96: mov r11, r14
    r11 = v4751;

    // 0x180b61eaa: sub r8, r9
    r8 = t196;

    // 0x180b61ead: imul r8, r10
    r8 = v5813;

    // 0x180b61eb4: or rcx, rax
    rcx = t197;

    // 0x180b61eb7: lea rax, [rdi + r12]
    rax = t198;

    // 0x180b61ebb: sete r10b
    r10 = t199;

    // 0x180b61ebf: mov r12, r10
    r12 = v5841;

    // 0x180b61ecc: mov r14, rbx
    r14 = v5188;

    // 0x180b61ecf: xor r14, rdi
    r14 = t200;

    // 0x180b61ed2: imul r14, rdi
    r14 = t201;

    // 0x180b61ed6: mov rcx, r14
    rcx = v5856;

    // 0x180b61ed9: shr rcx, 0x3c
    rcx = t202;

    // 0x180b61edd: mov r10, r14
    r10 = v5856;

    // 0x180b61ee0: shr r10, 0x20
    r10 = t203;

    // 0x180b61ee4: shr r10, cl
    r10 = t204;

    // 0x180b61eeb: and r12d, r11d
    r12 = t205;

    // 0x180b61ef2: xor r10, r14
    r10 = t206;

    // 0x180b61ef5: imul r10, rdi
    r10 = t207;

    // 0x180b61ef9: xor r10, r15
    r10 = t208;

    // 0x180b61efc: add r8, r9
    r8 = t209;

    // 0x180b61eff: sub r10, r8
    r10 = t210;

    // 0x180b61f0c: add rax, r10
    rax = t211;

    // 0x180b61f0f: imul rax, r12
    rax = t212;

    // 0x180b61f13: add rax, r8
    rax = t213;

    // 0x180b61f16: mov r9, rax
    r9 = v5963;

    // 0x180b61f23: mov r10, qword ptr [rbp - 0x60]
    r10 = v3489;

    // 0x180b61f27: mov rax, r10
    rax = v5975;

    // 0x180b61f2a: xor rax, rsi
    rax = v5973;

    // 0x180b61f31: mov rcx, rax
    rcx = v5986;

    // 0x180b61f38: mov rdx, rax
    rdx = v5986;

    // 0x180b61f4f: mov r8, r10
    r8 = v5975;

    // 0x180b61f52: xor r8, rdi
    r8 = v6022;

    // 0x180b61f59: mov rcx, r8
    rcx = v6033;

    // 0x180b61f60: mov rax, r8
    rax = v6033;

    // 0x180b61f67: shr rax, cl
    rax = v6048;

    // 0x180b61f82: mov rdi, r10
    rdi = v5975;

    // 0x180b61f85: xor rdi, rsi
    rdi = v6084;

    // 0x180b61f8c: mov rcx, rdi
    rcx = v6095;

    // 0x180b61f93: mov r8, rdi
    r8 = v6095;

    // 0x180b61fc1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2905;

    // 0x180b61fd4: sub r12, r9
    r12 = t214;

    // 0x180b61fe1: imul r12, rdx
    r12 = v6173;

    // 0x180b61ffc: mov rdi, r10
    rdi = v5975;

    // 0x180b61fff: mov r14, r10
    r14 = v5975;

    // 0x180b62002: xor rdi, rsi
    rdi = v6225;

    // 0x180b62009: mov rcx, rdi
    rcx = v6238;

    // 0x180b62010: mov r10, rdi
    r10 = v6238;

    // 0x180b62017: shr r10, cl
    r10 = v6253;

    // 0x180b62049: mov rdi, r14
    rdi = v6229;

    // 0x180b6204c: xor rdi, rsi
    rdi = v6314;

    // 0x180b62053: mov rcx, rdi
    rcx = v6325;

    // 0x180b6205a: mov r10, rdi
    r10 = v6325;

    // 0x180b62078: sub r10, r9
    r10 = t215;

    // 0x180b6207b: mov rdi, r9
    rdi = v5971;

    // 0x180b6207e: sub r10, r12
    r10 = t216;

    // 0x180b6208b: add r11, r10
    r11 = t217;

    // 0x180b62098: mov r9, rbx
    r9 = v5188;

    // 0x180b6209b: mov r10, rbx
    r10 = v5188;

    // 0x180b6209e: xor r10, rax
    r10 = t218;

    // 0x180b620a1: imul r10, rax
    r10 = t219;

    // 0x180b620a5: mov rcx, r10
    rcx = v6433;

    // 0x180b620a8: shr rcx, 0x3c
    rcx = t220;

    // 0x180b620ac: mov rsi, r10
    rsi = v6433;

    // 0x180b620af: shr rsi, 0x20
    rsi = t221;

    // 0x180b620b3: shr rsi, cl
    rsi = t222;

    // 0x180b620c0: mov r15, rbx
    r15 = v5188;

    // 0x180b620c3: xor r15, r14
    r15 = t223;

    // 0x180b620c6: imul r15, r14
    r15 = t224;

    // 0x180b620ca: mov rcx, r15
    rcx = v6473;

    // 0x180b620cd: shr rcx, 0x3c
    rcx = t225;

    // 0x180b620d1: mov rdx, r15
    rdx = v6473;

    // 0x180b620d4: shr rdx, 0x20
    rdx = t226;

    // 0x180b620d8: shr rdx, cl
    rdx = t227;

    // 0x180b620db: xor rsi, r10
    rsi = t228;

    // 0x180b620de: imul rsi, rax
    rsi = t229;

    // 0x180b620e2: xor rdx, r15
    rdx = t230;

    // 0x180b620e5: imul rdx, r14
    rdx = t231;

    // 0x180b620e9: xor rsi, rdx
    rsi = t232;

    // 0x180b620f6: xor rax, rsi
    rax = t233;

    // 0x180b62103: mov r10, rbx
    r10 = v5188;

    // 0x180b62106: xor r10, rsi
    r10 = t234;

    // 0x180b62109: imul r10, rsi
    r10 = t235;

    // 0x180b6210d: mov rcx, r10
    rcx = v6551;

    // 0x180b62110: shr rcx, 0x3c
    rcx = t236;

    // 0x180b62114: mov r14, r10
    r14 = v6551;

    // 0x180b62117: shr r14, 0x20
    r14 = t237;

    // 0x180b6211b: shr r14, cl
    r14 = t238;

    // 0x180b6211e: xor r14, r10
    r14 = t239;

    // 0x180b62121: imul r14, rsi
    r14 = t240;

    // 0x180b62125: xor r14, rdx
    r14 = t241;

    // 0x180b62132: xor r10, r14
    r10 = t242;

    // 0x180b6213f: mov r14, rbx
    r14 = v5188;

    // 0x180b62142: xor r14, rsi
    r14 = t243;

    // 0x180b62145: imul r14, rsi
    r14 = t244;

    // 0x180b62149: mov rcx, r14
    rcx = v6618;

    // 0x180b6214c: shr rcx, 0x3c
    rcx = t245;

    // 0x180b62150: mov r15, r14
    r15 = v6618;

    // 0x180b62153: shr r15, 0x20
    r15 = t246;

    // 0x180b62157: shr r15, cl
    r15 = t247;

    // 0x180b6215a: or r10, rax
    r10 = t248;

    // 0x180b6215d: xor r15, r14
    r15 = t249;

    // 0x180b62160: imul r15, rsi
    r15 = t250;

    // 0x180b62164: xor r15, rdx
    r15 = t251;

    // 0x180b62171: xor rcx, r15
    rcx = t252;

    // 0x180b62183: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3616;

    // 0x180b6218a: lea rax, [r12 + r11]
    rax = v6194;

    // 0x180b6218e: add rax, rdi
    rax = t253;

    // 0x180b6219b: sub rsi, rax
    rsi = t254;

    // 0x180b621a6: imul rsi, r14
    rsi = v6721;

    // 0x180b621ad: or rcx, r10
    rcx = t255;

    // 0x180b621b0: sete r14b
    r14 = t256;

    // 0x180b621be: xor r9, r8
    r9 = t257;

    // 0x180b621c1: imul r9, r8
    r9 = t258;

    // 0x180b621c5: mov rcx, r9
    rcx = v6771;

    // 0x180b621c8: shr rcx, 0x3c
    rcx = t259;

    // 0x180b621cc: mov r15, r9
    r15 = v6771;

    // 0x180b621cf: shr r15, 0x20
    r15 = t260;

    // 0x180b621d3: shr r15, cl
    r15 = t261;

    // 0x180b621d6: and r14d, ebx
    r14 = t262;

    // 0x180b621d9: xor r15, r9
    r15 = t263;

    // 0x180b621dc: imul r15, r8
    r15 = t264;

    // 0x180b621e0: xor r15, rdx
    r15 = t265;

    // 0x180b621ea: mov rcx, r15
    rcx = v6819;

    // 0x180b621ed: sub rcx, rdi
    rcx = t266;

    // 0x180b621f0: sub rcx, r12
    rcx = t267;

    // 0x180b621f3: sub rcx, r11
    rcx = v6847;

    // 0x180b621f6: sub rcx, rsi
    rcx = t268;

    // 0x180b62203: add rdx, rcx
    rdx = t269;

    // 0x180b62206: add rax, qword ptr [rbp - 0xa8]
    rax = t270;

    // 0x180b6220d: add rax, rsi
    rax = t271;

    // 0x180b6221a: add rcx, rax
    rcx = t272;

    // 0x180b6221d: imul rdx, r14
    rdx = t273;

    // 0x180b62221: mov r12, r14
    r12 = v6801;

    // 0x180b62224: add rcx, rdx
    rcx = t274;

    // 0x180b6222b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6356;

    // 0x180b6222f: or rbx, qword ptr [rbp - 0xc0]
    rbx = v6181;

    // 0x180b62247: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2920;

    // 0x180b6224b: lea rdx, [rcx + rax]
    rdx = t275;

    // 0x180b62259: sub r8, rdx
    r8 = t276;

    // 0x180b6225c: mov r11, qword ptr [rbp - 0x108]
    r11 = v3372;

    // 0x180b62263: lea rsi, [r8 + r11]
    rsi = t277;

    // 0x180b62267: mov r14, qword ptr [rbp - 0x70]
    r14 = v3290;

    // 0x180b6226b: imul rsi, r14
    rsi = t278;

    // 0x180b6227c: add rax, rsi
    rax = t279;

    // 0x180b6227f: sub r10, rax
    r10 = t280;

    // 0x180b62282: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5897;

    // 0x180b62286: or rcx, qword ptr [rbp - 0x38]
    rcx = t281;

    // 0x180b6228a: mov rax, qword ptr [rbp - 0x98]
    rax = v3398;

    // 0x180b62291: lea rdi, [r8 + rax]
    rdi = t282;

    // 0x180b62295: sub rdi, rsi
    rdi = t283;

    // 0x180b62298: imul rdi, rcx
    rdi = t284;

    // 0x180b6229c: sub r10, rdi
    r10 = t285;

    // 0x180b622a9: add r9, r10
    r9 = t286;

    // 0x180b622ac: imul r9, rbx
    r9 = v7045;

    // 0x180b622bd: sub r10, rdx
    r10 = t287;

    // 0x180b622c0: sub r10, rsi
    r10 = t288;

    // 0x180b622c3: sub r10, rdi
    r10 = t289;

    // 0x180b622c6: sub r10, r9
    r10 = t290;

    // 0x180b622d3: add rax, r10
    rax = t291;

    // 0x180b622e0: imul rbx, r11
    rbx = t292;

    // 0x180b622e4: add rbx, r8
    rbx = t293;

    // 0x180b622e7: sub rbx, rsi
    rbx = t294;

    // 0x180b622ea: add rsi, rdx
    rsi = t295;

    // 0x180b622ed: sub rbx, rdi
    rbx = t296;

    // 0x180b622f0: add rsi, rdi
    rsi = t297;

    // 0x180b622f3: sub rbx, r9
    rbx = t298;

    // 0x180b622f6: add rsi, r9
    rsi = t299;

    // 0x180b622f9: imul rax, qword ptr [rbp - 0x18]
    rax = v7100;

    // 0x180b622fe: sub rbx, rax
    rbx = t300;

    // 0x180b62301: add rsi, rax
    rsi = t301;

    // 0x180b6230e: add rdx, rsi
    rdx = t302;

    // 0x180b62311: imul rbx, r12
    rbx = t303;

    // 0x180b62315: add rdx, rbx
    rdx = t304;

    // 0x180b62325: mov r8, qword ptr [rbp - 0x78]
    r8 = v3450;

    // 0x180b62329: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3385;

    // 0x180b6232d: sub rdi, r8
    rdi = t305;

    // 0x180b62334: mov rsi, r14
    rsi = v6979;

    // 0x180b62337: imul rsi, rdi
    rsi = t306;

    // 0x180b6233b: lea rdi, [rsi + r8]
    rdi = t307;

    // 0x180b6233f: sub rax, rdi
    rax = t308;

    // 0x180b6234c: add r13, rax
    r13 = t309;

    // 0x180b6234f: imul r13, rcx
    r13 = t310;

    // 0x180b6235d: mov r11, qword ptr [rbp - 0x88]
    r11 = v2794;

    // 0x180b62364: and rax, r11
    rax = t311;

    // 0x180b62367: add rax, rax
    rax = t312;

    // 0x180b62374: lea r9, [r11 + rcx]
    r9 = t313;

    // 0x180b62378: mov r10, r9
    r10 = v7295;

    // 0x180b6237b: sub r9, rax
    r9 = t314;

    // 0x180b6237e: mov rax, qword ptr [rbp - 0x20]
    rax = v3359;

    // 0x180b62382: mov r8, qword ptr [rbp - 0x60]
    r8 = v3489;

    // 0x180b62386: sub rax, r8
    rax = v7307;

    // 0x180b62389: mov bl, byte ptr [rbp - 0x58]
    rbx = t315;

    // 0x180b6238c: mov r14b, byte ptr [rbp - 1]
    r14 = t316;

    // 0x180b62390: or bl, r14b
    rbx = t317;

    // 0x180b62399: or rbx, r12
    rbx = v6911;

    // 0x180b623a0: imul rax, rbx
    rax = t318;

    // 0x180b623a4: add rax, r8
    rax = v7357;

    // 0x180b623b5: and r10, rbx
    r10 = t319;

    // 0x180b623b8: mov rax, r11
    rax = v7276;

    // 0x180b623bb: mov r15, r11
    r15 = v7276;

    // 0x180b623be: shr r15, 0x25
    r15 = t320;

    // 0x180b623c2: shr rax, 0x24
    rax = t321;

    // 0x180b623c6: and eax, 0x43e33c9
    rax = t322;

    // 0x180b623ce: adc r15d, 0
    r15 = t323;

    // 0x180b623d2: and r9, rbx
    r9 = t324;

    // 0x180b623d8: sbb r15d, eax
    r15 = t325;

    // 0x180b623db: add r15d, 0x61f19e4
    r15 = t326;

    // 0x180b623e2: shl r15, 0x25
    r15 = t327;

    // 0x180b623e6: or r15, r9
    r15 = t328;

    // 0x180b623f3: add rcx, qword ptr [rbp - 0xd0]
    rcx = t329;

    // 0x180b623fa: mov r9, r15
    r9 = v7472;

    // 0x180b623fd: sub r9, rdi
    r9 = t330;

    // 0x180b62400: sub r9, r13
    r9 = t331;

    // 0x180b62403: imul r9, qword ptr [rbp - 0x10]
    r9 = v7499;

    // 0x180b62408: lea rbx, [rdi + r13]
    rbx = t332;

    // 0x180b6240c: add rbx, r9
    rbx = t333;

    // 0x180b62419: and rcx, r11
    rcx = t334;

    // 0x180b62422: setne r10b
    r10 = t335;

    // 0x180b62426: add r10d, dword ptr [rbp - 0xe8]
    r10 = t336;

    // 0x180b6242d: mov rax, qword ptr [rbp - 0xe0]
    rax = v5389;

    // 0x180b62434: or eax, 0x3f
    rax = t337;

    // 0x180b62437: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5307;

    // 0x180b62441: sbb r10d, eax
    r10 = t338;

    // 0x180b62444: sub r11, rdi
    r11 = t339;

    // 0x180b62447: add r10d, 0xa2513e2
    r10 = t340;

    // 0x180b6244e: shl r10, 0x22
    r10 = t341;

    // 0x180b62452: add r11, r10
    r11 = t342;

    // 0x180b62455: sub r11, r13
    r11 = t343;

    // 0x180b62458: add r13, rsi
    r13 = t344;

    // 0x180b6245b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7225;

    // 0x180b6245f: sub rcx, r13
    rcx = t345;

    // 0x180b62462: sub r11, r9
    r11 = t346;

    // 0x180b62465: sub rcx, r9
    rcx = t347;

    // 0x180b62468: imul r11, qword ptr [rbp - 0x18]
    r11 = v7643;

    // 0x180b6246d: add rbx, r11
    rbx = t348;

    // 0x180b62470: sub rcx, r11
    rcx = t349;

    // 0x180b6247a: imul rcx, r12
    rcx = t350;

    // 0x180b6247e: add rcx, rbx
    rcx = t351;

    // 0x180b62481: mov r8, rcx
    r8 = v7694;

    // 0x180b6248e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3398;

    // 0x180b62495: imul rcx, rdi
    rcx = t352;

    // 0x180b62499: imul rcx, r12
    rcx = t353;

    // 0x180b6249d: add rcx, rdi
    rcx = t354;

    // 0x180b624a0: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4164;

    // 0x180b624a7: add r9, qword ptr [rbp - 0x118]
    r9 = t355;

    // 0x180b624ae: mov bl, byte ptr [rbp - 2]
    rbx = t356;

    // 0x180b624b1: mov r10d, r14d
    r10 = t357;

    // 0x180b624b4: or r10b, bl
    r10 = t358;

    // 0x180b624b7: mov rax, qword ptr [rbp - 0xc8]
    rax = v6294;

    // 0x180b624c2: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2792;

    // 0x180b624c9: mov rax, qword ptr [rbp - 0x28]
    rax = v6913;

    // 0x180b624d0: mov rax, qword ptr [rbp - 0x20]
    rax = v7361;

    // 0x180b624ea: setne dl
    rdx = t359;

    // 0x180b624fe: mov r8, rax
    r8 = v7820;

    // 0x180b6250f: imul r11, qword ptr [rbp - 0x70]
    r11 = t360;

    // 0x180b6251e: add rdi, r11
    rdi = t361;

    // 0x180b62521: imul rdi, qword ptr [rbp - 0x38]
    rdi = v7849;

    // 0x180b62526: sub r11, rdi
    r11 = t362;

    // 0x180b62533: add r14, r11
    r14 = t363;

    // 0x180b62536: imul r14, qword ptr [rbp - 0x30]
    r14 = t364;

    // 0x180b6253b: sub r11, r14
    r11 = t365;

    // 0x180b62548: add r13, r11
    r13 = t366;

    // 0x180b6254b: imul r13, qword ptr [rbp - 0x10]
    r13 = v7893;

    // 0x180b62550: or dl, bl
    rdx = t359;

    // 0x180b62552: and dl, r10b
    rdx = t367;

    // 0x180b62555: sub r11, r13
    r11 = t368;

    // 0x180b62562: add rbx, r11
    rbx = t369;

    // 0x180b62565: mov rax, qword ptr [rbp - 0x18]
    rax = v6729;

    // 0x180b62569: imul rbx, rax
    rbx = v7929;

    // 0x180b62574: mov r12, qword ptr [rbp - 0x60]
    r12 = v3489;

    // 0x180b62578: lea rcx, [r8 + r12]
    rcx = v7828;

    // 0x180b6257c: imul rcx, rdx
    rcx = v7956;

    // 0x180b62580: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6911;

    // 0x180b62587: or rdx, r8
    rdx = t370;

    // 0x180b6258a: mov rax, r9
    rax = v7726;

    // 0x180b6258d: imul rax, rdx
    rax = t371;

    // 0x180b62591: add rax, qword ptr [rbp - 0x110]
    rax = t372;

    // 0x180b6259f: mov r10, qword ptr [rbp - 0x68]
    r10 = v2920;

    // 0x180b625a3: mov rax, qword ptr [rbp - 0x120]
    rax = v3437;

    // 0x180b625aa: sub rax, r10
    rax = t373;

    // 0x180b625ad: sub rax, qword ptr [rbp - 0x100]
    rax = t374;

    // 0x180b625be: add r9, rax
    r9 = t375;

    // 0x180b625c1: imul r9, qword ptr [rbp - 0x58]
    r9 = t376;

    // 0x180b625c6: mov rax, qword ptr [rbp - 0x50]
    rax = v4814;

    // 0x180b625ca: add rax, r10
    rax = t377;

    // 0x180b625cd: add rax, r9
    rax = t378;

    // 0x180b625d7: mov rax, qword ptr [rbp - 0x78]
    rax = v3450;

    // 0x180b625db: sub rax, r15
    rax = t379;

    // 0x180b625de: imul rax, rdx
    rax = t380;

    // 0x180b625e2: add rax, r15
    rax = t381;

    // 0x180b625f6: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3463;

    // 0x180b62601: imul rax, r8
    rax = t382;

    // 0x180b62605: add rax, rdx
    rax = t383;

    // 0x180b6261d: add rax, qword ptr [rbp - 0x20]
    rax = v7820;

    // 0x180b6262f: add rcx, rax
    rcx = v8153;

    // 0x180b62639: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5536;

    // 0x180b6263d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6819;

    // 0x180b62644: sub rdx, rcx
    rdx = t384;

    // 0x180b62651: add rax, rdx
    rax = t385;

    // 0x180b62654: add rcx, qword ptr [rbp - 0xa8]
    rcx = t386;

    // 0x180b6265b: mov rdx, rcx
    rdx = v8198;

    // 0x180b62668: add rcx, rdx
    rcx = t387;

    // 0x180b6266b: imul rax, r8
    rax = t388;

    // 0x180b6266f: add rcx, rax
    rcx = t389;

    // 0x180b62679: sub r11, rbx
    r11 = t390;

    // 0x180b62686: add rax, r11
    rax = t391;

    // 0x180b62689: imul rax, r8
    rax = t392;

    // 0x180b6268d: add rdi, qword ptr [rbp - 0x130]
    rdi = t393;

    // 0x180b62694: add rdi, r14
    rdi = t394;

    // 0x180b62697: add rdi, r13
    rdi = t395;

    // 0x180b6269a: add rdi, rbx
    rdi = t396;

    // 0x180b6269d: add rdi, rax
    rdi = t397;

    // 0x180b626aa: add rax, rdi
    rax = t398;

    // 0x180b626ad: add rax, qword ptr [rbp - 0x28]
    rax = t399;

    // 0x180b626b1: mov r12, rsi
    r12 = v7755;

    // 0x180b626bb: pop rbp
    rbp = v2057;

    // 0x1803eccd3: mov rsp, r12
    rsp = v8321;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7770;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7204;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7702;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7716;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7977;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8040;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8073;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8104;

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
    rax = v8157;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18001fdc1: mov rbx, r9
    rbx = v8377;

    // 0x18001fdc4: mov rsi, r8
    rsi = v8355;

    // 0x18001fdc7: mov rdi, rcx
    rdi = v8363;

    // 0x18001fdca: mov r14, qword ptr [rsp + 0x80]
    r14 = v5437;

    // 0x18001fdd2: shl r14, 0x28
    r14 = t400;

    // 0x18001fdd6: or r14, rdx
    r14 = t401;

    // 0x18001fde3: mov rdx, r14
    rdx = v8522;

    // 0x18001fde6: imul rdx, rax
    rdx = t402;

    // 0x18001fdea: mov r12, rdx
    r12 = v8533;

    // 0x18001fded: shr r12, 0x20
    r12 = t403;

    // 0x18001fdf1: mov rcx, rdx
    rcx = v8533;

    // 0x18001fdf4: shr rcx, 0x3c
    rcx = t404;

    // 0x18001fdf8: shr r12, cl
    r12 = t405;

    // 0x18001fdfb: xor r12, rdx
    r12 = t406;

    // 0x18001fdfe: imul r12, rax
    r12 = t407;

    // 0x18001fe02: xor r12, r14
    r12 = t408;

    // 0x18001fe0c: mov r8, rdx
    r8 = v8582;

    // 0x18001fe0f: sub r8, rax
    r8 = v8584;

    // 0x18001fe1c: imul r9, r12
    r9 = t409;

    // 0x18001fe2a: xor rcx, r9
    rcx = t410;

    // 0x18001fe39: shl rdi, cl
    rdi = t411;

    // 0x18001fe46: imul rax, r12
    rax = t412;

    // 0x18001fe54: xor rcx, r14
    rcx = t413;

    // 0x18001fe57: xor rcx, rax
    rcx = t414;

    // 0x18001fe64: imul rax, r12
    rax = t415;

    // 0x18001fe6f: sub r8, rax
    r8 = t416;

    // 0x18001fe72: mov rdx, rdi
    rdx = v8625;

    // 0x18001fe75: call r8
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t417;
    *(uint8_t*)0x7fff001fee4e = t418;
    *(uint8_t*)0x7fff001fee4d = t419;
    *(uint8_t*)0x7fff001fee4c = t420;
    *(uint8_t*)0x7fff001fee4b = t421;
    *(uint8_t*)0x7fff001fee4a = t422;
    *(uint8_t*)0x7fff001fee49 = t423;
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
    *(uint8_t*)0x7fff001fee7f = t424;
    *(uint8_t*)0x7fff001fee7e = t425;
    *(uint8_t*)0x7fff001fee7d = t426;
    *(uint8_t*)0x7fff001fee7c = t427;
    *(uint8_t*)0x7fff001fee7b = t428;
    *(uint8_t*)0x7fff001fee7a = t429;
    *(uint8_t*)0x7fff001fee79 = t430;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t431;
    *(uint8_t*)0x7fff001fee26 = t432;
    *(uint8_t*)0x7fff001fee25 = t433;
    *(uint8_t*)0x7fff001fee24 = t434;
    *(uint8_t*)0x7fff001fee23 = t435;
    *(uint8_t*)0x7fff001fee22 = t436;
    *(uint8_t*)0x7fff001fee21 = t437;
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
    *(uint8_t*)0x7fff001feebf = t438;
    *(uint8_t*)0x7fff001feebe = t439;
    *(uint8_t*)0x7fff001feebd = t440;
    *(uint8_t*)0x7fff001feebc = t441;
    *(uint8_t*)0x7fff001feebb = t442;
    *(uint8_t*)0x7fff001feeba = t443;
    *(uint8_t*)0x7fff001feeb9 = t444;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t445;
    *(uint8_t*)0x7fff001feec6 = t446;
    *(uint8_t*)0x7fff001feec5 = t447;
    *(uint8_t*)0x7fff001feec4 = t448;
    *(uint8_t*)0x7fff001feec3 = t449;
    *(uint8_t*)0x7fff001feec2 = t450;
    *(uint8_t*)0x7fff001feec1 = t451;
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
    *(uint8_t*)0x7fff001feee7 = t452;
    *(uint8_t*)0x7fff001feee6 = t453;
    *(uint8_t*)0x7fff001feee5 = t454;
    *(uint8_t*)0x7fff001feee4 = t455;
    *(uint8_t*)0x7fff001feee3 = t456;
    *(uint8_t*)0x7fff001feee2 = t457;
    *(uint8_t*)0x7fff001feee1 = t458;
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
    *(uint8_t*)0x7fff001feeff = t459;
    *(uint8_t*)0x7fff001feefe = t460;
    *(uint8_t*)0x7fff001feefd = t461;
    *(uint8_t*)0x7fff001feefc = t462;
    *(uint8_t*)0x7fff001feefb = t463;
    *(uint8_t*)0x7fff001feefa = t464;
    *(uint8_t*)0x7fff001feef9 = t465;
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
    *(uint8_t*)0x7fff001fef0f = t466;
    *(uint8_t*)0x7fff001fef0e = t467;
    *(uint8_t*)0x7fff001fef0d = t468;
    *(uint8_t*)0x7fff001fef0c = t469;
    *(uint8_t*)0x7fff001fef0b = t470;
    *(uint8_t*)0x7fff001fef0a = t471;
    *(uint8_t*)0x7fff001fef09 = t472;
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
    *(uint8_t*)0x7fff001fef37 = t473;
    *(uint8_t*)0x7fff001fef36 = t474;
    *(uint8_t*)0x7fff001fef35 = t475;
    *(uint8_t*)0x7fff001fef34 = t476;
    *(uint8_t*)0x7fff001fef33 = t477;
    *(uint8_t*)0x7fff001fef32 = t478;
    *(uint8_t*)0x7fff001fef31 = t479;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t480;
    *(uint8_t*)0x7fff001fef66 = t481;
    *(uint8_t*)0x7fff001fef65 = t482;
    *(uint8_t*)0x7fff001fef64 = t483;
    *(uint8_t*)0x7fff001fef63 = t484;
    *(uint8_t*)0x7fff001fef62 = t485;
    *(uint8_t*)0x7fff001fef61 = t486;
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
    *(uint8_t*)0x7fff001fef7f = t487;
    *(uint8_t*)0x7fff001fef7e = t488;
    *(uint8_t*)0x7fff001fef7d = t489;
    *(uint8_t*)0x7fff001fef7c = t490;
    *(uint8_t*)0x7fff001fef7b = t491;
    *(uint8_t*)0x7fff001fef7a = t492;
    *(uint8_t*)0x7fff001fef79 = t493;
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
    *(uint8_t*)0x7fff001fefbf = t494;
    *(uint8_t*)0x7fff001fefbe = t495;
    *(uint8_t*)0x7fff001fefbd = t496;
    *(uint8_t*)0x7fff001fefbc = t497;
    *(uint8_t*)0x7fff001fefbb = t498;
    *(uint8_t*)0x7fff001fefba = t499;
    *(uint8_t*)0x7fff001fefb9 = t500;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b35c8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801dd4ea: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801dd4fb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b6142c: push rbp
    *(uint8_t*)0x7fff001fee37 = t494;
    *(uint8_t*)0x7fff001fee36 = t495;
    *(uint8_t*)0x7fff001fee35 = t496;
    *(uint8_t*)0x7fff001fee34 = t497;
    *(uint8_t*)0x7fff001fee33 = t498;
    *(uint8_t*)0x7fff001fee32 = t499;
    *(uint8_t*)0x7fff001fee31 = t500;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b61460: cmp r13, rax
    *(bytes<0>*)<sym> = 0x64f7d01288814b92;

    // 0x180b6148d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2826;

    // 0x180b6149b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5f7b258c5f5abe7d;

    // 0x180b614a2: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180b614b2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5f7b258c5f5abe7e;

    // 0x180b614bb: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2905;

    // 0x180b6156f: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t501;
    *(uint8_t*)0x7fff001fedae = t502;
    *(uint8_t*)0x7fff001fedad = t503;
    *(uint8_t*)0x7fff001fedac = t504;
    *(uint8_t*)0x7fff001fedab = t505;
    *(uint8_t*)0x7fff001fedaa = t506;
    *(uint8_t*)0x7fff001feda9 = t507;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x180b61598: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t508;
    *(uint8_t*)0x7fff001fedee = t509;
    *(uint8_t*)0x7fff001feded = t510;
    *(uint8_t*)0x7fff001fedec = t511;
    *(uint8_t*)0x7fff001fedeb = t512;
    *(uint8_t*)0x7fff001fedea = t513;
    *(uint8_t*)0x7fff001fede9 = t514;
    *(uint64_t*)0x7fff001fede8 = v3097;

    // 0x180b615ea: cmp r11, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x180b615fd: and ecx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x180b615ff: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t517;
    *(uint8_t*)0x7fff001fedc6 = t518;
    *(uint8_t*)0x7fff001fedc5 = t519;
    *(uint8_t*)0x7fff001fedc4 = t520;
    *(uint8_t*)0x7fff001fedc3 = t521;
    *(uint8_t*)0x7fff001fedc2 = t522;
    *(uint8_t*)0x7fff001fedc1 = t523;
    *(uint64_t*)0x7fff001fedc0 = v3290;

    // 0x180b61614: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x180b6161f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t524;
    *(uint8_t*)0x7fff001fed06 = t525;
    *(uint8_t*)0x7fff001fed05 = t526;
    *(uint8_t*)0x7fff001fed04 = t527;
    *(uint8_t*)0x7fff001fed03 = t528;
    *(uint8_t*)0x7fff001fed02 = t529;
    *(uint8_t*)0x7fff001fed01 = t530;
    *(uint64_t*)0x7fff001fed00 = v3327;

    // 0x180b61629: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x1a;
    *(uint8_t*)0x7fff001fed8e = 0x53;
    *(uint8_t*)0x7fff001fed8d = 0xdb;
    *(uint8_t*)0x7fff001fed8c = 0xf7;
    *(uint8_t*)0x7fff001fed8b = 0xfe;
    *(uint8_t*)0x7fff001fed8a = 0x7a;
    *(uint8_t*)0x7fff001fed89 = 0x3e;
    *(uint64_t*)0x7fff001fed88 = v3346;

    // 0x180b61634: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t531;
    *(uint8_t*)0x7fff001fee16 = t532;
    *(uint8_t*)0x7fff001fee15 = t533;
    *(uint8_t*)0x7fff001fee14 = t534;
    *(uint8_t*)0x7fff001fee13 = t535;
    *(uint8_t*)0x7fff001fee12 = t536;
    *(uint8_t*)0x7fff001fee11 = t537;
    *(uint64_t*)0x7fff001fee10 = v3359;

    // 0x180b6163c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t538;
    *(uint8_t*)0x7fff001fed2e = t539;
    *(uint8_t*)0x7fff001fed2d = t540;
    *(uint8_t*)0x7fff001fed2c = t541;
    *(uint8_t*)0x7fff001fed2b = t542;
    *(uint8_t*)0x7fff001fed2a = t543;
    *(uint8_t*)0x7fff001fed29 = t544;
    *(uint64_t*)0x7fff001fed28 = v3372;

    // 0x180b6164a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t545;
    *(uint8_t*)0x7fff001fedb6 = t546;
    *(uint8_t*)0x7fff001fedb5 = t547;
    *(uint8_t*)0x7fff001fedb4 = t548;
    *(uint8_t*)0x7fff001fedb3 = t549;
    *(uint8_t*)0x7fff001fedb2 = t550;
    *(uint8_t*)0x7fff001fedb1 = t551;
    *(uint64_t*)0x7fff001fedb0 = v3385;

    // 0x180b61655: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t552;
    *(uint8_t*)0x7fff001fed9e = t553;
    *(uint8_t*)0x7fff001fed9d = t554;
    *(uint8_t*)0x7fff001fed9c = t555;
    *(uint8_t*)0x7fff001fed9b = t556;
    *(uint8_t*)0x7fff001fed9a = t557;
    *(uint8_t*)0x7fff001fed99 = t558;
    *(uint64_t*)0x7fff001fed98 = v3398;

    // 0x180b61663: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t559;
    *(uint8_t*)0x7fff001fed1e = t560;
    *(uint8_t*)0x7fff001fed1d = t561;
    *(uint8_t*)0x7fff001fed1c = t562;
    *(uint8_t*)0x7fff001fed1b = t563;
    *(uint8_t*)0x7fff001fed1a = t564;
    *(uint8_t*)0x7fff001fed19 = t565;
    *(uint64_t*)0x7fff001fed18 = v3411;

    // 0x180b61671: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3424;

    // 0x180b6167c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t566;
    *(uint8_t*)0x7fff001fed16 = t567;
    *(uint8_t*)0x7fff001fed15 = t568;
    *(uint8_t*)0x7fff001fed14 = t569;
    *(uint8_t*)0x7fff001fed13 = t570;
    *(uint8_t*)0x7fff001fed12 = t571;
    *(uint8_t*)0x7fff001fed11 = t572;
    *(uint64_t*)0x7fff001fed10 = v3437;

    // 0x180b6168a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t573;
    *(uint8_t*)0x7fff001fedbe = t574;
    *(uint8_t*)0x7fff001fedbd = t575;
    *(uint8_t*)0x7fff001fedbc = t576;
    *(uint8_t*)0x7fff001fedbb = t577;
    *(uint8_t*)0x7fff001fedba = t578;
    *(uint8_t*)0x7fff001fedb9 = t579;
    *(uint64_t*)0x7fff001fedb8 = v3450;

    // 0x180b61695: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3463;

    // 0x180b616a3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t580;
    *(uint8_t*)0x7fff001fee26 = t581;
    *(uint8_t*)0x7fff001fee25 = t582;
    *(uint8_t*)0x7fff001fee24 = t583;
    *(uint8_t*)0x7fff001fee23 = t584;
    *(uint8_t*)0x7fff001fee22 = t585;
    *(uint8_t*)0x7fff001fee21 = t586;
    *(uint64_t*)0x7fff001fee20 = v3476;

    // 0x180b616ae: mov ecx, dword ptr [rcx + 0x178]
    *(bytes<0>*)<sym> = t587;

    // 0x180b616b4: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t498;
    *(uint8_t*)0x7fff001fedfa = t499;
    *(uint8_t*)0x7fff001fedf9 = t500;
    *(uint32_t*)0x7fff001fedf8 = v3491;

    // 0x180b616c1: mov dword ptr [rcx + rdi], eax
    *(uint8_t*)0x7fff001fecf3 = t584;
    *(uint8_t*)0x7fff001fecf2 = t585;
    *(uint8_t*)0x7fff001fecf1 = t586;
    *(uint32_t*)0x7fff001fecf0 = t588;

    // 0x180b61710: cmp r13, r11
    *(bytes<0>*)<sym> = 0x46c6d2f676d59215;

    // 0x180b61724: cmp r13, r11
    *(bytes<0>*)<sym> = 0x46c6d2f676d59216;

    // 0x180b6174c: mov esi, r15d
    *(bytes<0>*)<sym> = t589;

    // 0x180b6175d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3654;

    // 0x180b61774: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x5e;
    *(uint8_t*)0x7fff001feda6 = 0x58;
    *(uint8_t*)0x7fff001feda5 = 0x5e;
    *(uint8_t*)0x7fff001feda4 = 0xf0;
    *(uint8_t*)0x7fff001feda3 = 0x74;
    *(uint8_t*)0x7fff001feda2 = 0x5c;
    *(uint8_t*)0x7fff001feda1 = 0x6b;
    *(uint64_t*)0x7fff001feda0 = v3691;

    // 0x180b61788: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x21;
    *(uint8_t*)0x7fff001fed96 = 0x29;
    *(uint8_t*)0x7fff001fed95 = 0x1d;
    *(uint8_t*)0x7fff001fed94 = 0xec;
    *(uint8_t*)0x7fff001fed93 = 0xa3;
    *(uint8_t*)0x7fff001fed92 = 0x91;
    *(uint8_t*)0x7fff001fed91 = 0x1;
    *(uint64_t*)0x7fff001fed90 = v3711;

    // 0x180b61799: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001fecf0 = v3711;

    // 0x180b617c7: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t590;
    *(uint8_t*)0x7fff001fedce = t591;
    *(uint8_t*)0x7fff001fedcd = t592;
    *(uint8_t*)0x7fff001fedcc = t593;
    *(uint8_t*)0x7fff001fedcb = t594;
    *(uint8_t*)0x7fff001fedca = t595;
    *(uint8_t*)0x7fff001fedc9 = t596;
    *(uint64_t*)0x7fff001fedc8 = v2920;

    // 0x180b61812: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001fecf7 = t597;
    *(uint8_t*)0x7fff001fecf6 = t598;
    *(uint8_t*)0x7fff001fecf5 = t599;
    *(uint8_t*)0x7fff001fecf4 = t600;
    *(uint8_t*)0x7fff001fecf3 = t601;
    *(uint8_t*)0x7fff001fecf2 = t602;
    *(uint8_t*)0x7fff001fecf1 = t603;
    *(uint64_t*)0x7fff001fecf0 = v3851;

    // 0x180b618c8: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0x7 = t604;
    *(uint8_t*)0x6 = t605;
    *(uint8_t*)0x5 = t606;
    *(uint8_t*)0x4 = t607;
    *(uint8_t*)0x3 = t608;
    *(uint8_t*)0x2 = t609;
    *(uint8_t*)0x1 = t610;
    *(uint64_t*)0x0 = v4008;

    // 0x180b61905: cmp r15, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b6194f: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3489;

    // 0x180b61956: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x1a;
    *(uint8_t*)0x7fff001fed3e = 0x23;
    *(uint8_t*)0x7fff001fed3d = 0xf4;
    *(uint8_t*)0x7fff001fed3c = 0x36;
    *(uint8_t*)0x7fff001fed3b = 0xb5;
    *(uint8_t*)0x7fff001fed3a = 0x61;
    *(uint8_t*)0x7fff001fed39 = 0xf6;
    *(uint64_t*)0x7fff001fed38 = v4164;

    // 0x180b61964: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xe5;
    *(uint8_t*)0x7fff001fed26 = 0xdc;
    *(uint8_t*)0x7fff001fed25 = 0xb;
    *(uint8_t*)0x7fff001fed24 = 0xc9;
    *(uint8_t*)0x7fff001fed23 = 0x4a;
    *(uint8_t*)0x7fff001fed22 = 0x9e;
    *(uint8_t*)0x7fff001fed21 = 0x9;
    *(uint64_t*)0x7fff001fed20 = v4174;

    // 0x180b6196b: mov qword ptr [r15 + rax], rsi
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v4228;

    // 0x180b619eb: mov qword ptr [rsi + r11], r15
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint64_t*)0x50 = v4367;

    // 0x180b61a3a: mov word ptr [rsi + rax], cx
    *(uint16_t*)0x7fff001fecf0 = 0xb73d;

    // 0x180b61a94: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x77 = t611;
    *(uint8_t*)0x76 = t612;
    *(uint8_t*)0x75 = t613;
    *(uint8_t*)0x74 = t614;
    *(uint8_t*)0x73 = t615;
    *(uint8_t*)0x72 = t616;
    *(uint8_t*)0x71 = t617;
    *(uint64_t*)0x70 = v4567;

    // 0x180b61b01: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x180b61b57: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x2b;
    *(uint8_t*)0x7fff001fed36 = 0xa0;
    *(uint8_t*)0x7fff001fed35 = 0x4c;
    *(uint8_t*)0x7fff001fed34 = 0x43;
    *(uint8_t*)0x7fff001fed33 = 0x88;
    *(uint8_t*)0x7fff001fed32 = 0x28;
    *(uint8_t*)0x7fff001fed31 = 0xe4;
    *(uint64_t*)0x7fff001fed30 = v4794;

    // 0x180b61b6b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4814;

    // 0x180b61b87: movups xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x0;
    *(uint8_t*)0x6b = 0x0;
    *(uint8_t*)0x6a = 0x0;
    *(uint8_t*)0x69 = 0x0;
    *(uint8_t*)0x68 = 0x0;
    *(uint8_t*)0x67 = 0x0;
    *(uint8_t*)0x66 = 0x0;
    *(uint8_t*)0x65 = 0x0;
    *(uint8_t*)0x64 = 0x0;
    *(uint8_t*)0x63 = 0x0;
    *(uint8_t*)0x62 = 0x0;
    *(uint8_t*)0x61 = 0x0;
    *(uint128_t*)0x60 = 0x0;

    // 0x180b61bc6: mov qword ptr [rcx + r12], rdx
    *(uint8_t*)0x7f = 0x0;
    *(uint8_t*)0x7e = 0x0;
    *(uint8_t*)0x7d = 0x0;
    *(uint8_t*)0x7c = 0x0;
    *(uint8_t*)0x7b = 0x0;
    *(uint8_t*)0x7a = 0x0;
    *(uint8_t*)0x79 = 0x0;
    *(uint64_t*)0x78 = v4932;

    // 0x180b61c3e: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x87 = 0x0;
    *(uint8_t*)0x86 = 0x0;
    *(uint8_t*)0x85 = 0x0;
    *(uint8_t*)0x84 = 0x0;
    *(uint8_t*)0x83 = 0x0;
    *(uint8_t*)0x82 = 0x0;
    *(uint8_t*)0x81 = 0x0;
    *(uint64_t*)0x80 = v5064;

    // 0x180b61cc7: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t618;
    *(uint8_t*)0x7fff001fed66 = t619;
    *(uint8_t*)0x7fff001fed65 = t620;
    *(uint8_t*)0x7fff001fed64 = t621;
    *(uint8_t*)0x7fff001fed63 = t622;
    *(uint8_t*)0x7fff001fed62 = t623;
    *(uint8_t*)0x7fff001fed61 = t624;
    *(uint64_t*)0x7fff001fed60 = v5207;

    // 0x180b61cdc: and eax, 0x144a2747
    *(bytes<0>*)<sym> = t625;

    // 0x180b61ce1: sub r9d, eax
    *(bytes<0>*)<sym> = t626;

    // 0x180b61cef: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3616;

    // 0x180b61d17: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t627;
    *(uint8_t*)0x7fff001fed5e = t628;
    *(uint8_t*)0x7fff001fed5d = t629;
    *(uint8_t*)0x7fff001fed5c = t630;
    *(uint8_t*)0x7fff001fed5b = t631;
    *(uint8_t*)0x7fff001fed5a = t632;
    *(uint8_t*)0x7fff001fed59 = t633;
    *(uint64_t*)0x7fff001fed58 = v5307;

    // 0x180b61d25: cmp rdx, rax
    *(bytes<0>*)<sym> = t634;

    // 0x180b61d28: adc r9d, 0
    *(bytes<0>*)<sym> = t635;

    // 0x180b61d2f: mov dword ptr [r15 + r12], eax
    *(uint8_t*)0x4b = t498;
    *(uint8_t*)0x4a = t499;
    *(uint8_t*)0x49 = t500;
    *(uint8_t*)0x48 = t636;
    *(uint32_t*)0x48 = v3491;

    // 0x180b61d33: cmp rdx, r10
    *(bytes<0>*)<sym> = t637;

    // 0x180b61d36: sbb r9d, 0
    *(bytes<0>*)<sym> = t638;

    // 0x180b61d3a: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t639;
    *(uint8_t*)0x7fff001fed4e = t640;
    *(uint8_t*)0x7fff001fed4d = t641;
    *(uint8_t*)0x7fff001fed4c = t642;
    *(uint8_t*)0x7fff001fed4b = t643;
    *(uint8_t*)0x7fff001fed4a = t644;
    *(uint8_t*)0x7fff001fed49 = t645;
    *(uint64_t*)0x7fff001fed48 = v5369;

    // 0x180b61d41: lea edx, [r9 + 0xa2513a3]
    *(bytes<0>*)<sym> = t646;

    // 0x180b61d48: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t647;
    *(uint8_t*)0x7fff001fed56 = t648;
    *(uint8_t*)0x7fff001fed55 = t649;
    *(uint8_t*)0x7fff001fed54 = t650;
    *(uint8_t*)0x7fff001fed53 = t651;
    *(uint8_t*)0x7fff001fed52 = t652;
    *(uint8_t*)0x7fff001fed51 = t653;
    *(uint64_t*)0x7fff001fed50 = v5389;

    // 0x180b61dbf: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t654;
    *(uint8_t*)0x7fff001fedee = t655;
    *(uint8_t*)0x7fff001feded = t656;
    *(uint8_t*)0x7fff001fedec = t657;
    *(uint8_t*)0x7fff001fedeb = t658;
    *(uint8_t*)0x7fff001fedea = t659;
    *(uint8_t*)0x7fff001fede9 = t660;
    *(uint64_t*)0x7fff001fede8 = v5536;

    // 0x180b61e9c: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5793;

    // 0x180b61ee7: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff027 = t661;
    *(uint8_t*)0x7fff001ff026 = t662;
    *(uint8_t*)0x7fff001ff025 = t663;
    *(uint8_t*)0x7fff001ff024 = t664;
    *(uint8_t*)0x7fff001ff023 = t665;
    *(uint8_t*)0x7fff001ff022 = t666;
    *(uint8_t*)0x7fff001ff021 = t667;
    *(uint64_t*)0x7fff001ff020 = v5437;

    // 0x180b61eeb: and r12d, r11d
    *(bytes<0>*)<sym> = t668;

    // 0x180b61eee: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t669;
    *(uint8_t*)0x7fff001fee06 = t670;
    *(uint8_t*)0x7fff001fee05 = t671;
    *(uint8_t*)0x7fff001fee04 = t672;
    *(uint8_t*)0x7fff001fee03 = t673;
    *(uint8_t*)0x7fff001fee02 = t674;
    *(uint8_t*)0x7fff001fee01 = t675;
    *(uint64_t*)0x7fff001fee00 = v5897;

    // 0x180b61fda: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6181;

    // 0x180b61fe8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xff;
    *(uint8_t*)0x7fff001fedf6 = 0x69;
    *(uint8_t*)0x7fff001fedf5 = 0xf0;
    *(uint8_t*)0x7fff001fedf4 = 0xeb;
    *(uint8_t*)0x7fff001fedf3 = 0xfb;
    *(uint8_t*)0x7fff001fedf2 = 0x6f;
    *(uint8_t*)0x7fff001fedf1 = 0x9f;
    *(uint64_t*)0x7fff001fedf0 = v6198;

    // 0x180b62034: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x33;
    *(uint8_t*)0x7fff001fed6e = 0x83;
    *(uint8_t*)0x7fff001fed6d = 0x58;
    *(uint8_t*)0x7fff001fed6c = 0x80;
    *(uint8_t*)0x7fff001fed6b = 0xe3;
    *(uint8_t*)0x7fff001fed6a = 0xb0;
    *(uint8_t*)0x7fff001fed69 = 0xbe;
    *(uint64_t*)0x7fff001fed68 = v6294;

    // 0x180b6206a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6356;

    // 0x180b6217d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x90;

    // 0x180b621a2: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6729;

    // 0x180b621d6: and r14d, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x180b621e3: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t677;
    *(uint8_t*)0x7fff001fed7e = t678;
    *(uint8_t*)0x7fff001fed7d = t679;
    *(uint8_t*)0x7fff001fed7c = t680;
    *(uint8_t*)0x7fff001fed7b = t681;
    *(uint8_t*)0x7fff001fed7a = t682;
    *(uint8_t*)0x7fff001fed79 = t683;
    *(uint64_t*)0x7fff001fed78 = v6819;

    // 0x180b62227: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t684;
    *(uint8_t*)0x7fff001fee0e = t685;
    *(uint8_t*)0x7fff001fee0d = t686;
    *(uint8_t*)0x7fff001fee0c = t687;
    *(uint8_t*)0x7fff001fee0b = t688;
    *(uint8_t*)0x7fff001fee0a = t689;
    *(uint8_t*)0x7fff001fee09 = t690;
    *(uint64_t*)0x7fff001fee08 = v6913;

    // 0x180b62236: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6934;

    // 0x180b62330: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t691;
    *(uint8_t*)0x7fff001fedb6 = t692;
    *(uint8_t*)0x7fff001fedb5 = t693;
    *(uint8_t*)0x7fff001fedb4 = t694;
    *(uint8_t*)0x7fff001fedb3 = t695;
    *(uint8_t*)0x7fff001fedb2 = t696;
    *(uint8_t*)0x7fff001fedb1 = t697;
    *(uint64_t*)0x7fff001fedb0 = v7225;

    // 0x180b6239c: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t698;
    *(uint8_t*)0x7fff001fedde = t699;
    *(uint8_t*)0x7fff001feddd = t700;
    *(uint8_t*)0x7fff001feddc = t701;
    *(uint8_t*)0x7fff001feddb = t702;
    *(uint8_t*)0x7fff001fedda = t703;
    *(uint8_t*)0x7fff001fedd9 = t704;
    *(uint64_t*)0x7fff001fedd8 = v7339;

    // 0x180b623a7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t705;
    *(uint8_t*)0x7fff001fee16 = t706;
    *(uint8_t*)0x7fff001fee15 = t707;
    *(uint8_t*)0x7fff001fee14 = t708;
    *(uint8_t*)0x7fff001fee13 = t709;
    *(uint8_t*)0x7fff001fee12 = t710;
    *(uint8_t*)0x7fff001fee11 = t711;
    *(uint64_t*)0x7fff001fee10 = v7361;

    // 0x180b623c6: and eax, 0x43e33c9
    *(bytes<0>*)<sym> = t712;

    // 0x180b623cb: cmp r10, rcx
    *(bytes<0>*)<sym> = t713;

    // 0x180b623ce: adc r15d, 0
    *(bytes<0>*)<sym> = t714;

    // 0x180b623d5: cmp r10, r9
    *(bytes<0>*)<sym> = t715;

    // 0x180b623d8: sbb r15d, eax
    *(bytes<0>*)<sym> = t716;

    // 0x180b623db: add r15d, 0x61f19e4
    *(bytes<0>*)<sym> = t717;

    // 0x180b6241f: cmp rcx, r11
    *(bytes<0>*)<sym> = t718;

    // 0x180b62426: add r10d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t719;

    // 0x180b62434: or eax, 0x3f
    *(bytes<0>*)<sym> = t720;

    // 0x180b6243e: cmp rcx, r11
    *(bytes<0>*)<sym> = t721;

    // 0x180b62441: sbb r10d, eax
    *(bytes<0>*)<sym> = t722;

    // 0x180b62447: add r10d, 0xa2513e2
    *(bytes<0>*)<sym> = t723;

    // 0x180b62473: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t724;
    *(uint8_t*)0x7fff001fed86 = t725;
    *(uint8_t*)0x7fff001fed85 = t726;
    *(uint8_t*)0x7fff001fed84 = t727;
    *(uint8_t*)0x7fff001fed83 = t702;
    *(uint8_t*)0x7fff001fed82 = t703;
    *(uint8_t*)0x7fff001fed81 = t704;
    *(uint64_t*)0x7fff001fed80 = v6911;

    // 0x180b624b1: mov r10d, r14d
    *(bytes<0>*)<sym> = t728;

    // 0x180b624cd: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t729;
    *(uint8_t*)0x7fff001fee46 = t730;
    *(uint8_t*)0x7fff001fee45 = t731;
    *(uint8_t*)0x7fff001fee44 = t732;
    *(uint8_t*)0x7fff001fee43 = t733;
    *(uint8_t*)0x7fff001fee42 = t734;
    *(uint8_t*)0x7fff001fee41 = t735;
    *(uint64_t*)0x7fff001fee40 = v7757;

    // 0x180b624d4: mov qword ptr [rsi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t736;
    *(uint8_t*)0x7fff001fee7e = t737;
    *(uint8_t*)0x7fff001fee7d = t738;
    *(uint8_t*)0x7fff001fee7c = t739;
    *(uint8_t*)0x7fff001fee7b = t740;
    *(uint8_t*)0x7fff001fee7a = t741;
    *(uint8_t*)0x7fff001fee79 = t742;
    *(uint64_t*)0x7fff001fee78 = v7770;

    // 0x180b624d8: mov qword ptr [rsi + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t743;
    *(uint8_t*)0x7fff001feebe = t744;
    *(uint8_t*)0x7fff001feebd = t745;
    *(uint8_t*)0x7fff001feebc = t746;
    *(uint8_t*)0x7fff001feebb = t747;
    *(uint8_t*)0x7fff001feeba = t748;
    *(uint8_t*)0x7fff001feeb9 = t749;
    *(uint64_t*)0x7fff001feeb8 = v7204;

    // 0x180b624dc: mov qword ptr [rsi + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t750;
    *(uint8_t*)0x7fff001feec6 = t751;
    *(uint8_t*)0x7fff001feec5 = t752;
    *(uint8_t*)0x7fff001feec4 = t753;
    *(uint8_t*)0x7fff001feec3 = t754;
    *(uint8_t*)0x7fff001feec2 = t755;
    *(uint8_t*)0x7fff001feec1 = t756;
    *(uint64_t*)0x7fff001feec0 = v7702;

    // 0x180b624e3: mov qword ptr [rsi + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t757;
    *(uint8_t*)0x7fff001feee6 = t758;
    *(uint8_t*)0x7fff001feee5 = t759;
    *(uint8_t*)0x7fff001feee4 = t760;
    *(uint8_t*)0x7fff001feee3 = t761;
    *(uint8_t*)0x7fff001feee2 = t762;
    *(uint8_t*)0x7fff001feee1 = t763;
    *(uint64_t*)0x7fff001feee0 = v7716;

    // 0x180b62501: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xde;
    *(uint8_t*)0x7fff001fee16 = 0xd6;
    *(uint8_t*)0x7fff001fee15 = 0xe2;
    *(uint8_t*)0x7fff001fee14 = 0x13;
    *(uint8_t*)0x7fff001fee13 = 0x5c;
    *(uint8_t*)0x7fff001fee12 = 0x6e;
    *(uint8_t*)0x7fff001fee11 = 0xfe;
    *(uint64_t*)0x7fff001fee10 = v7820;

    // 0x180b62598: mov qword ptr [rsi + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t764;
    *(uint8_t*)0x7fff001feefe = t765;
    *(uint8_t*)0x7fff001feefd = t766;
    *(uint8_t*)0x7fff001feefc = t767;
    *(uint8_t*)0x7fff001feefb = t768;
    *(uint8_t*)0x7fff001feefa = t769;
    *(uint8_t*)0x7fff001feef9 = t770;
    *(uint64_t*)0x7fff001feef8 = v7977;

    // 0x180b625d0: mov qword ptr [rsi + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t771;
    *(uint8_t*)0x7fff001fef0e = t772;
    *(uint8_t*)0x7fff001fef0d = t773;
    *(uint8_t*)0x7fff001fef0c = t774;
    *(uint8_t*)0x7fff001fef0b = t775;
    *(uint8_t*)0x7fff001fef0a = t776;
    *(uint8_t*)0x7fff001fef09 = t777;
    *(uint64_t*)0x7fff001fef08 = v8040;

    // 0x180b625e5: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t778;
    *(uint8_t*)0x7fff001fef36 = t779;
    *(uint8_t*)0x7fff001fef35 = t780;
    *(uint8_t*)0x7fff001fef34 = t781;
    *(uint8_t*)0x7fff001fef33 = t782;
    *(uint8_t*)0x7fff001fef32 = t783;
    *(uint8_t*)0x7fff001fef31 = t784;
    *(uint64_t*)0x7fff001fef30 = v8073;

    // 0x180b62608: mov qword ptr [rsi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t785;
    *(uint8_t*)0x7fff001fef3e = t786;
    *(uint8_t*)0x7fff001fef3d = t787;
    *(uint8_t*)0x7fff001fef3c = t788;
    *(uint8_t*)0x7fff001fef3b = t789;
    *(uint8_t*)0x7fff001fef3a = t790;
    *(uint8_t*)0x7fff001fef39 = t791;
    *(uint64_t*)0x7fff001fef38 = v8104;

    // 0x180b62632: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8157;

    // 0x180b62672: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t792;
    *(uint8_t*)0x7fff001fefde = t793;
    *(uint8_t*)0x7fff001fefdd = t794;
    *(uint8_t*)0x7fff001fefdc = t795;
    *(uint8_t*)0x7fff001fefdb = t796;
    *(uint8_t*)0x7fff001fefda = t797;
    *(uint8_t*)0x7fff001fefd9 = t798;
    *(uint64_t*)0x7fff001fefd8 = v8222;

    // 0x1803eccd6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xcc;
    *(uint64_t*)0x7fff001fee38 = 0x1803eccdb;

    // 0x1803ecce3: call 0x18001fdb4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xcc;
    *(uint64_t*)0x7fff001feff8 = 0x1803ecce8;

    // 0x18001fdb4: push r15
    *(uint8_t*)0x7fff001feff7 = t799;
    *(uint8_t*)0x7fff001feff6 = t800;
    *(uint8_t*)0x7fff001feff5 = t801;
    *(uint8_t*)0x7fff001feff4 = t802;
    *(uint8_t*)0x7fff001feff3 = t803;
    *(uint8_t*)0x7fff001feff2 = t804;
    *(uint8_t*)0x7fff001feff1 = t805;
    *(uint64_t*)0x7fff001feff0 = v8371;

    // 0x18001fdb6: push r14
    *(uint8_t*)0x7fff001fefef = t806;
    *(uint8_t*)0x7fff001fefee = t807;
    *(uint8_t*)0x7fff001fefed = t808;
    *(uint8_t*)0x7fff001fefec = t809;
    *(uint8_t*)0x7fff001fefeb = t810;
    *(uint8_t*)0x7fff001fefea = t811;
    *(uint8_t*)0x7fff001fefe9 = t812;
    *(uint64_t*)0x7fff001fefe8 = v8375;

    // 0x18001fdb8: push r12
    *(uint8_t*)0x7fff001fefe7 = t813;
    *(uint8_t*)0x7fff001fefe6 = t814;
    *(uint8_t*)0x7fff001fefe5 = t815;
    *(uint8_t*)0x7fff001fefe4 = t816;
    *(uint8_t*)0x7fff001fefe3 = t817;
    *(uint8_t*)0x7fff001fefe2 = t818;
    *(uint8_t*)0x7fff001fefe1 = t819;
    *(uint64_t*)0x7fff001fefe0 = v8385;

    // 0x18001fdba: push rsi
    *(uint8_t*)0x7fff001fefdf = t820;
    *(uint8_t*)0x7fff001fefde = t821;
    *(uint8_t*)0x7fff001fefdd = t822;
    *(uint8_t*)0x7fff001fefdc = t823;
    *(uint8_t*)0x7fff001fefdb = t824;
    *(uint8_t*)0x7fff001fefda = t825;
    *(uint8_t*)0x7fff001fefd9 = t826;
    *(uint64_t*)0x7fff001fefd8 = v8391;

    // 0x18001fdbb: push rdi
    *(uint8_t*)0x7fff001fefd7 = t827;
    *(uint8_t*)0x7fff001fefd6 = t828;
    *(uint8_t*)0x7fff001fefd5 = t829;
    *(uint8_t*)0x7fff001fefd4 = t830;
    *(uint8_t*)0x7fff001fefd3 = t831;
    *(uint8_t*)0x7fff001fefd2 = t832;
    *(uint8_t*)0x7fff001fefd1 = t833;
    *(uint64_t*)0x7fff001fefd0 = v8349;

    // 0x18001fdbc: push rbx
    *(uint8_t*)0x7fff001fefcf = t834;
    *(uint8_t*)0x7fff001fefce = t835;
    *(uint8_t*)0x7fff001fefcd = t836;
    *(uint8_t*)0x7fff001fefcc = t837;
    *(uint8_t*)0x7fff001fefcb = t838;
    *(uint8_t*)0x7fff001fefca = t839;
    *(uint8_t*)0x7fff001fefc9 = t840;
    *(uint64_t*)0x7fff001fefc8 = v8383;

    // 0x18001fe30: cmp r8, rdi
    *(bytes<0>*)<sym> = t841;

    // 0x18001fe75: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x1;
    *(uint8_t*)0x7fff001fef99 = 0xfe;
    *(uint64_t*)0x7fff001fef98 = 0x18001fe78;

    // 0x961c31855ecaf8fa: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t842;
    *(uint8_t*)0xe74c39c00450a853 = t842;

    // 0x961c31855ecaf8fc: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t843;
    *(uint8_t*)0xe74c39c00450a853 = t843;

    // 0x961c31855ecaf8fe: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t844;
    *(uint8_t*)0xe74c39c00450a853 = t844;

    // 0x961c31855ecaf900: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t845;
    *(uint8_t*)0xe74c39c00450a853 = t845;

    // 0x961c31855ecaf902: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t846;
    *(uint8_t*)0xe74c39c00450a853 = t846;

    // 0x961c31855ecaf904: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t847;
    *(uint8_t*)0xe74c39c00450a853 = t847;

    // 0x961c31855ecaf906: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t848;
    *(uint8_t*)0xe74c39c00450a853 = t848;

    // 0x961c31855ecaf908: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t849;
    *(uint8_t*)0xe74c39c00450a853 = t849;

    // 0x961c31855ecaf90a: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t850;
    *(uint8_t*)0xe74c39c00450a853 = t850;

    // 0x961c31855ecaf90c: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t851;
    *(uint8_t*)0xe74c39c00450a853 = t851;

    // 0x961c31855ecaf90e: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t852;
    *(uint8_t*)0xe74c39c00450a853 = t852;

    // 0x961c31855ecaf910: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t853;
    *(uint8_t*)0xe74c39c00450a853 = t853;

    // 0x961c31855ecaf912: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t854;
    *(uint8_t*)0xe74c39c00450a853 = t854;

    // 0x961c31855ecaf914: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t855;
    *(uint8_t*)0xe74c39c00450a853 = t855;

    // 0x961c31855ecaf916: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t856;
    *(uint8_t*)0xe74c39c00450a853 = t856;

    // 0x961c31855ecaf918: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t857;
    *(uint8_t*)0xe74c39c00450a853 = t857;

    // 0x961c31855ecaf91a: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t858;
    *(uint8_t*)0xe74c39c00450a853 = t858;

    // 0x961c31855ecaf91c: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t859;
    *(uint8_t*)0xe74c39c00450a853 = t859;

    // 0x961c31855ecaf91e: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t860;
    *(uint8_t*)0xe74c39c00450a853 = t860;

    // 0x961c31855ecaf920: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t861;
    *(uint8_t*)0xe74c39c00450a853 = t861;

    // 0x961c31855ecaf922: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t862;
    *(uint8_t*)0xe74c39c00450a853 = t862;

    // 0x961c31855ecaf924: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t863;
    *(uint8_t*)0xe74c39c00450a853 = t863;

    // 0x961c31855ecaf926: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t864;
    *(uint8_t*)0xe74c39c00450a853 = t864;

    // 0x961c31855ecaf928: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t865;
    *(uint8_t*)0xe74c39c00450a853 = t865;

    // 0x961c31855ecaf92a: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t866;
    *(uint8_t*)0xe74c39c00450a853 = t866;

    // 0x961c31855ecaf92c: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t867;
    *(uint8_t*)0xe74c39c00450a853 = t867;

    // 0x961c31855ecaf92e: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t868;
    *(uint8_t*)0xe74c39c00450a853 = t868;

    // 0x961c31855ecaf930: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t869;
    *(uint8_t*)0xe74c39c00450a853 = t869;

    // 0x961c31855ecaf932: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t870;
    *(uint8_t*)0xe74c39c00450a853 = t870;

    // 0x961c31855ecaf934: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t871;
    *(uint8_t*)0xe74c39c00450a853 = t871;

    // 0x961c31855ecaf936: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t872;
    *(uint8_t*)0xe74c39c00450a853 = t872;

    // 0x961c31855ecaf938: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t873;
    *(uint8_t*)0xe74c39c00450a853 = t873;

    // 0x961c31855ecaf93a: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t874;
    *(uint8_t*)0xe74c39c00450a853 = t874;

    // 0x961c31855ecaf93c: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t875;
    *(uint8_t*)0xe74c39c00450a853 = t875;

    // 0x961c31855ecaf93e: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t876;
    *(uint8_t*)0xe74c39c00450a853 = t876;

    // 0x961c31855ecaf940: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t877;
    *(uint8_t*)0xe74c39c00450a853 = t877;

    // 0x961c31855ecaf942: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t878;
    *(uint8_t*)0xe74c39c00450a853 = t878;

    // 0x961c31855ecaf944: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t879;
    *(uint8_t*)0xe74c39c00450a853 = t879;

    // 0x961c31855ecaf946: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t880;
    *(uint8_t*)0xe74c39c00450a853 = t880;

    // 0x961c31855ecaf948: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t881;
    *(uint8_t*)0xe74c39c00450a853 = t881;

    // 0x961c31855ecaf94a: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t882;
    *(uint8_t*)0xe74c39c00450a853 = t882;

    // 0x961c31855ecaf94c: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t883;
    *(uint8_t*)0xe74c39c00450a853 = t883;

    // 0x961c31855ecaf94e: add byte ptr [rax], al
    *(uint8_t*)0xe74c39c00450a853 = t884;
    *(uint8_t*)0xe74c39c00450a853 = t884;
```
