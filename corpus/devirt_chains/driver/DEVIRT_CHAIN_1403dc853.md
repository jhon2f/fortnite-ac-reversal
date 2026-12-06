# Devirtualized pseudocode — chain driver_1403dc853

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dc853` |
| seed | `0x9b2087cad3e32602` |
| insns_emulated | `3616` |
| expected_insns | `1009` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd77234269eb0fec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 980 |
| raw mem_writes | 6317 |
| stmts after lifting | 2345 |
| constant-only writes before fold | 1251 |
| constant-only writes after fold  | 1251 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 600 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xb4c3bc1bdf8c79a0
   rcx = 0xdbc705f5039eb1f9
   rdx = 0xd77234269eafc40
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd77234269eb0fee
```

## CSE common sub-expressions

```
    t1 = (v2962 * v2796)
    t2 = (v2970 ^ v2968)
    t3 = (v2974 * v2968)
    t4 = (v2985 >> 0x3c)
    t5 = (v2994 >> 0x20)
    t6 = (v2996 >> (zext<64>(extract<7:0>(v2987)) & 0x3f))
    t7 = (v3003 ^ v2981)
    t8 = (v3026 * v2968)
    t9 = (v3039 ^ v3037)
   t10 = (v3043 * v3037)
   t11 = (v3054 >> 0x3c)
   t12 = (v3063 >> 0x20)
   t13 = (v3065 >> (zext<64>(extract<7:0>(v3056)) & 0x3f))
   t14 = (v3072 ^ v3050)
   t15 = (v3079 * v3037)
   t16 = (v3086 ^ v3033)
   t17 = (v3099 ^ v3097)
   t18 = (v3112 * v3097)
   t19 = (v3123 >> 0x3c)
   t20 = (v3132 >> 0x20)
   t21 = (v3134 >> (zext<64>(extract<7:0>(v3125)) & 0x3f))
   t22 = (v3148 ^ v3090)
   t23 = (v3141 ^ v3119)
   t24 = (v3157 * v3097)
   t25 = (v3164 ^ v3033)
   t26 = (v3186 ^ v3168)
   t27 = (v3188 | v3150)
   t28 = (v3041 ^ v3202)
   t29 = (v3204 * v3202)
   t30 = (v3215 >> 0x3c)
   t31 = (v3224 >> 0x20)
   t32 = (v3226 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
   t33 = (v3233 ^ v3211)
   t34 = (v3240 * v3202)
   t35 = (v3247 ^ v3033)
   t36 = (v3258 ^ v3251)
   t37 = (v3260 | v3195)
   t38 = concat(0x0, ((v3272 == 1) ? 0x1 : 0x0))
   t39 = (v4833 ^ v4829)
   t40 = (v4835 * v4829)
   t41 = (v4846 >> 0x3c)
   t42 = (v4855 >> 0x20)
   t43 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
   t44 = (v4864 ^ v4842)
   t45 = (v4891 * v4829)
   t46 = (v4904 ^ v4902)
   t47 = (v4906 * v4902)
   t48 = (v4917 >> 0x3c)
   t49 = (v4926 >> 0x20)
   t50 = (v4928 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
   t51 = (v4935 ^ v4913)
   t52 = (v4942 * v4902)
   t53 = (v4898 ^ v4949)
   t54 = (v4962 ^ v4960)
   t55 = (v4964 * v4960)
   t56 = (v4975 >> 0x3c)
   t57 = (v4984 >> 0x20)
   t58 = (v4986 >> (zext<64>(extract<7:0>(v4977)) & 0x3f))
   t59 = (v5000 ^ v4953)
   t60 = (v4993 ^ v4971)
   t61 = (v5009 * v4960)
   t62 = (v5016 ^ v4949)
   t63 = (v5027 ^ v5020)
   t64 = (v5029 | v5002)
   t65 = (v5045 ^ v5043)
   t66 = (v5047 * v5043)
   t67 = (v5058 >> 0x3c)
   t68 = (v5067 >> 0x20)
   t69 = (v5069 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
   t70 = (v5076 ^ v5054)
   t71 = (v5083 * v5043)
   t72 = (v5090 ^ v4949)
   t73 = (v5101 ^ v5094)
   t74 = (v5103 | v5036)
   t75 = concat(0x0, ((v5162 == 1) ? 0x1 : 0x0))
   t76 = (v5183 ^ v5181)
   t77 = (v5185 * v5181)
   t78 = (v5196 >> 0x3c)
   t79 = (v5205 >> 0x20)
   t80 = (v5207 >> (zext<64>(extract<7:0>(v5198)) & 0x3f))
   t81 = zext<?>(v5234)
   t82 = (v5214 ^ v5192)
   t83 = (v5242 * v5181)
   t84 = (v5249 ^ v4949)
   t85 = (v5279 - v5271)
   t86 = (v5289 + v5281)
   t87 = (v5291 * v5235)
   t88 = (v5299 + v5271)
   t89 = (v5317 ^ v5313)
   t90 = (v5319 * v5313)
   t91 = (v5330 >> 0x3c)
   t92 = (v5339 >> 0x20)
   t93 = (v5341 >> (zext<64>(extract<7:0>(v5332)) & 0x3f))
   t94 = (v5357 ^ v5355)
   t95 = (v5359 * v5355)
   t96 = (v5370 >> 0x3c)
   t97 = (v5379 >> 0x20)
   t98 = (v5381 >> (zext<64>(extract<7:0>(v5372)) & 0x3f))
   t99 = (v5348 ^ v5326)
  t100 = (v5395 * v5313)
  t101 = (v5388 ^ v5366)
  t102 = (v5406 * v5355)
  t103 = (v5402 ^ v5413)
  t104 = (v5424 ^ v5417)
  t105 = (v5435 ^ v5433)
  t106 = (v5437 * v5433)
  t107 = (v5448 >> 0x3c)
  t108 = (v5457 >> 0x20)
  t109 = (v5459 >> (zext<64>(extract<7:0>(v5450)) & 0x3f))
  t110 = (v5466 ^ v5444)
  t111 = (v5473 * v5433)
  t112 = (v5480 ^ v5413)
  t113 = (v5491 ^ v5484)
  t114 = (v5502 ^ v5500)
  t115 = (v5504 * v5500)
  t116 = (v5515 >> 0x3c)
  t117 = (v5524 >> 0x20)
  t118 = (v5526 >> (zext<64>(extract<7:0>(v5517)) & 0x3f))
  t119 = (v5493 | v5426)
  t120 = (v5533 ^ v5511)
  t121 = (v5547 * v5500)
  t122 = (v5554 ^ v5413)
  t123 = (v5565 ^ v5558)
  t124 = (v5585 - v5305)
  t125 = (v5567 | v5540)
  t126 = concat(0x0, ((v5617 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v5623)
  t128 = (v5646 ^ v5644)
  t129 = (v5648 * v5644)
  t130 = (v5659 >> 0x3c)
  t131 = (v5668 >> 0x20)
  t132 = (v5670 >> (zext<64>(extract<7:0>(v5661)) & 0x3f))
  t133 = (v5677 ^ v5655)
  t134 = (v5684 * v5644)
  t135 = (v5691 ^ v5413)
  t136 = (v5713 - v5305)
  t137 = (v5715 - v5608)
  t138 = (v5731 + v5723)
  t139 = (v5743 ^ v5741)
  t140 = (v5745 * v5741)
  t141 = (v5756 >> 0x3c)
  t142 = (v5765 >> 0x20)
  t143 = (v5767 >> (zext<64>(extract<7:0>(v5758)) & 0x3f))
  t144 = (v5774 ^ v5752)
  t145 = (v5781 * v5741)
  t146 = (v5788 ^ v3033)
  t147 = (v5733 * v5631)
  t148 = (v5608 + v5810)
  t149 = (v5814 + v5305)
  t150 = (v5824 - v5305)
  t151 = (v5826 - v5608)
  t152 = (v5834 - v5810)
  t153 = (v5881 - v5816)
  t154 = (v5903 + v5895)
  t155 = (v5816 + v3601)
  t156 = (v5929 + v5921)
  t157 = (v6010 & v6008)
  t158 = (v6012 + v6012)
  t159 = (v6008 + v5315)
  t160 = (v6037 - v6019)
  t161 = (v6049 & v6047)
  t162 = (v6039 & v6047)
  t163 = (v6078 | v6080)
  t164 = (v6118 * v6082)
  t165 = (v6124 >> 0x26)
  t166 = (v6035 >> 0x25)
  t167 = zext<?>(v6140)
  t168 = (v6027 >> 0x6)
  t169 = concat(0x0, (((~(v6164) & ~(v6168)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v6172)
  t171 = zext<?>(v6188)
  t172 = zext<?>(v6197)
  t173 = zext<?>(v6206)
  t174 = (v6207 << 0x26)
  t175 = (v6215 + v6058)
  t176 = (v6230 - v6120)
  t177 = (v6283 - v6120)
  t178 = (v6285 - v6248)
  t179 = (v6293 * v6276)
  t180 = (v6313 + v6248)
  t181 = (v6321 + v6301)
  t182 = -(v6365)
  t183 = (v6391 * v6393)
  t184 = (v6399 * v6393)
  t185 = (v6393 + v6383)
  t186 = (v6395 + v6383)
  t187 = (v6401 + v6383)
  t188 = (v6446 | v6274)
  t189 = (v6439 | v6448)
  t190 = (v6405 * v6455)
  t191 = (v6413 - v6462)
  t192 = (v6421 - v6462)
  t193 = (v6429 + v6462)
  t194 = (v6604 & v6602)
  t195 = (v6592 & v6602)
  t196 = (v6581 >> 0x24)
  t197 = zext<?>(v6636)
  t198 = zext<?>(v6652)
  t199 = zext<?>(v6676)
  t200 = (v6677 << 0x24)
  t201 = -(v6712)
  t202 = (v6748 + v6740)
  t203 = (v6740 + v2972)
  t204 = (v6750 * v6455)
  t205 = (v6732 + v6766)
  t206 = (v6758 - v6766)
  t207 = (v6820 | v6455)
  t208 = (v6822 | v6813)
  t209 = (v6943 - v6945)
  t210 = (v6957 + v6945)
  t211 = (v6999 & 0xffffffffffffff00)
  t212 = (v7003 | v6997)
  t213 = (v7017 * v7010)
  t214 = (v6455 * v7023)
  t215 = (v7035 - v7031)
  t216 = (v7023 - v7031)
  t217 = (v7132 * v7106)
  t218 = (v7124 + v7148)
  t219 = -(v7148)
  t220 = (v7168 * v7106)
  t221 = (v6448 | v7174)
  t222 = (v7176 * v7160)
  t223 = (v7170 + v7160)
  t224 = (v7152 + v7183)
  t225 = (v7187 - v7183)
  t226 = (v7320 * v7322)
  t227 = (v7322 - v6945)
  t228 = (v7340 * v7330)
  t229 = (v7328 + v7349)
  t230 = (v7363 - v7353)
  t231 = (v7361 + v7373)
  t232 = (v7330 - v7377)
  t233 = (v7324 - v7353)
  t234 = (v7393 - v7373)
  t235 = (v7401 * v7409)
  t236 = (v7385 - v7411)
  t237 = (v7373 + v7353)
  t238 = (v7427 + v7411)
  t239 = (v7539 - v7531)
  t240 = (v7549 + v7541)
  t241 = (v7551 * v7559)
  t242 = (v7561 + v7531)
  t243 = (v7573 - v7565)
  t244 = (v7583 + v7575)
  t245 = (v7585 * v7409)
  t246 = (v7599 - v7565)
  t247 = (v7565 + v7593)
  t248 = (v7601 - v7593)
  t249 = (v7625 - v7609)
  t250 = (v7651 + v7649)
  t251 = (v7609 + v3601)
  t252 = (v7681 + v7673)
  t253 = (v7742 * v7559)
  t254 = (v7732 - v7750)
  t255 = (v7762 + v7754)
  t256 = (v7754 - v7772)
  t257 = (v7724 + v7776)
  t258 = (v7784 * v7597)
  t259 = (v7776 - v7792)
  t260 = (v7804 + v7796)
  t261 = (v7826 + v7818)
  t262 = (v7848 + v7750)
  t263 = (v7856 + v7772)
  t264 = (v7864 + v7792)
  t265 = (v7896 + v7888)
  t266 = (v7898 + v5945)
  t267 = (v8056 * v8054)
  t268 = (v8062 >> 0x20)
  t269 = (v8071 >> 0x3c)
  t270 = (v8064 >> (zext<64>(extract<7:0>(v8073)) & 0x3f))
  t271 = (v8080 ^ v8058)
  t272 = (v8087 * v8054)
  t273 = (v8094 ^ v8052)
  t274 = concat(extract<63:8>(v7992), 0x0)
  t275 = (v8109 * v8098)
  t276 = (v8115 ^ v8052)
  t277 = (v8117 ^ v8111)
  t278 = (v8131 * v8098)
  t279 = (v8137 - v8133)
  t280 = extract<63:56>(v2048)
  t281 = extract<55:48>(v2048)
  t282 = extract<47:40>(v2048)
  t283 = extract<39:32>(v2048)
  t284 = extract<31:24>(v2048)
  t285 = extract<23:16>(v2048)
  t286 = extract<15:8>(v2048)
  t287 = extract<63:56>(v2050)
  t288 = extract<55:48>(v2050)
  t289 = extract<47:40>(v2050)
  t290 = extract<39:32>(v2050)
  t291 = extract<31:24>(v2050)
  t292 = extract<23:16>(v2050)
  t293 = extract<15:8>(v2050)
  t294 = extract<63:56>(v2054)
  t295 = extract<55:48>(v2054)
  t296 = extract<47:40>(v2054)
  t297 = extract<39:32>(v2054)
  t298 = extract<31:24>(v2054)
  t299 = extract<23:16>(v2054)
  t300 = extract<15:8>(v2054)
  t301 = extract<63:56>(v2058)
  t302 = extract<55:48>(v2058)
  t303 = extract<47:40>(v2058)
  t304 = extract<39:32>(v2058)
  t305 = extract<31:24>(v2058)
  t306 = extract<23:16>(v2058)
  t307 = extract<15:8>(v2058)
  t308 = extract<63:56>(v2056)
  t309 = extract<55:48>(v2056)
  t310 = extract<47:40>(v2056)
  t311 = extract<39:32>(v2056)
  t312 = extract<31:24>(v2056)
  t313 = extract<23:16>(v2056)
  t314 = extract<15:8>(v2056)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2053)
  t323 = extract<55:48>(v2053)
  t324 = extract<47:40>(v2053)
  t325 = extract<39:32>(v2053)
  t326 = extract<31:24>(v2053)
  t327 = extract<23:16>(v2053)
  t328 = extract<15:8>(v2053)
  t329 = extract<63:56>(v2055)
  t330 = extract<55:48>(v2055)
  t331 = extract<47:40>(v2055)
  t332 = extract<39:32>(v2055)
  t333 = extract<31:24>(v2055)
  t334 = extract<23:16>(v2055)
  t335 = extract<15:8>(v2055)
  t336 = extract<63:56>(v2057)
  t337 = extract<55:48>(v2057)
  t338 = extract<47:40>(v2057)
  t339 = extract<39:32>(v2057)
  t340 = extract<31:24>(v2057)
  t341 = extract<23:16>(v2057)
  t342 = extract<15:8>(v2057)
  t343 = extract<63:56>(v2403)
  t344 = extract<55:48>(v2403)
  t345 = extract<47:40>(v2403)
  t346 = extract<39:32>(v2403)
  t347 = extract<31:24>(v2403)
  t348 = extract<23:16>(v2403)
  t349 = extract<15:8>(v2403)
  t350 = extract<63:56>(v2059)
  t351 = extract<55:48>(v2059)
  t352 = extract<47:40>(v2059)
  t353 = extract<39:32>(v2059)
  t354 = extract<31:24>(v2059)
  t355 = extract<23:16>(v2059)
  t356 = extract<15:8>(v2059)
  t357 = extract<63:56>(v2049)
  t358 = extract<55:48>(v2049)
  t359 = extract<47:40>(v2049)
  t360 = extract<39:32>(v2049)
  t361 = extract<31:24>(v2049)
  t362 = extract<23:16>(v2049)
  t363 = extract<15:8>(v2049)
  t364 = extract<63:56>(v2796)
  t365 = extract<55:48>(v2796)
  t366 = extract<47:40>(v2796)
  t367 = extract<39:32>(v2796)
  t368 = extract<31:24>(v2796)
  t369 = extract<23:16>(v2796)
  t370 = extract<15:8>(v2796)
  t371 = extract<63:56>(v2972)
  t372 = extract<55:48>(v2972)
  t373 = extract<47:40>(v2972)
  t374 = extract<39:32>(v2972)
  t375 = extract<31:24>(v2972)
  t376 = extract<23:16>(v2972)
  t377 = extract<15:8>(v2972)
  t378 = extract<63:56>(v3033)
  t379 = extract<55:48>(v3033)
  t380 = extract<47:40>(v3033)
  t381 = extract<39:32>(v3033)
  t382 = extract<31:24>(v3033)
  t383 = extract<23:16>(v3033)
  t384 = extract<15:8>(v3033)
  t385 = extract<63:56>(v3614)
  t386 = extract<55:48>(v3614)
  t387 = extract<47:40>(v3614)
  t388 = extract<39:32>(v3614)
  t389 = extract<31:24>(v3614)
  t390 = extract<23:16>(v3614)
  t391 = extract<15:8>(v3614)
  t392 = extract<63:56>(v3627)
  t393 = extract<55:48>(v3627)
  t394 = extract<47:40>(v3627)
  t395 = extract<39:32>(v3627)
  t396 = extract<31:24>(v3627)
  t397 = extract<23:16>(v3627)
  t398 = extract<15:8>(v3627)
  t399 = extract<63:56>(v3640)
  t400 = extract<55:48>(v3640)
  t401 = extract<47:40>(v3640)
  t402 = extract<39:32>(v3640)
  t403 = extract<31:24>(v3640)
  t404 = extract<23:16>(v3640)
  t405 = extract<15:8>(v3640)
  t406 = extract<63:56>(v3653)
  t407 = extract<55:48>(v3653)
  t408 = extract<47:40>(v3653)
  t409 = extract<39:32>(v3653)
  t410 = extract<31:24>(v3653)
  t411 = extract<23:16>(v3653)
  t412 = extract<15:8>(v3653)
  t413 = extract<63:56>(v3692)
  t414 = extract<55:48>(v3692)
  t415 = extract<47:40>(v3692)
  t416 = extract<39:32>(v3692)
  t417 = extract<31:24>(v3692)
  t418 = extract<23:16>(v3692)
  t419 = extract<15:8>(v3692)
  t420 = extract<63:56>(v3705)
  t421 = extract<55:48>(v3705)
  t422 = extract<47:40>(v3705)
  t423 = extract<39:32>(v3705)
  t424 = extract<31:24>(v3705)
  t425 = extract<23:16>(v3705)
  t426 = extract<15:8>(v3705)
  t427 = extract<63:56>(v3718)
  t428 = extract<55:48>(v3718)
  t429 = extract<47:40>(v3718)
  t430 = extract<39:32>(v3718)
  t431 = extract<31:24>(v3718)
  t432 = extract<23:16>(v3718)
  t433 = extract<15:8>(v3718)
  t434 = extract<63:56>(v3731)
  t435 = extract<55:48>(v3731)
  t436 = extract<47:40>(v3731)
  t437 = extract<39:32>(v3731)
  t438 = extract<31:24>(v3731)
  t439 = extract<23:16>(v3731)
  t440 = extract<15:8>(v3731)
  t441 = extract<63:56>(v3770)
  t442 = extract<55:48>(v3770)
  t443 = extract<47:40>(v3770)
  t444 = extract<39:32>(v3770)
  t445 = extract<31:24>(v3770)
  t446 = extract<23:16>(v3770)
  t447 = extract<15:8>(v3770)
  t448 = (extract<31:0>(v5179) & 0x1)
  t449 = extract<63:56>(v5253)
  t450 = extract<55:48>(v5253)
  t451 = extract<47:40>(v5253)
  t452 = extract<39:32>(v5253)
  t453 = extract<31:24>(v5253)
  t454 = extract<23:16>(v5253)
  t455 = extract<15:8>(v5253)
  t456 = (extract<31:0>(v5621) & 0x1)
  t457 = extract<63:56>(v5624)
  t458 = extract<55:48>(v5624)
  t459 = extract<47:40>(v5624)
  t460 = extract<39:32>(v5624)
  t461 = extract<31:24>(v5623)
  t462 = extract<23:16>(v5623)
  t463 = extract<15:8>(v5623)
  t464 = extract<63:56>(v5695)
  t465 = extract<55:48>(v5695)
  t466 = extract<47:40>(v5695)
  t467 = extract<39:32>(v5695)
  t468 = extract<31:24>(v5695)
  t469 = extract<23:16>(v5695)
  t470 = extract<15:8>(v5695)
  t471 = extract<63:56>(v5792)
  t472 = extract<55:48>(v5792)
  t473 = extract<47:40>(v5792)
  t474 = extract<39:32>(v5792)
  t475 = extract<31:24>(v5792)
  t476 = extract<23:16>(v5792)
  t477 = extract<15:8>(v5792)
  t478 = extract<63:56>(v5945)
  t479 = extract<55:48>(v5945)
  t480 = extract<47:40>(v5945)
  t481 = extract<39:32>(v5945)
  t482 = extract<31:24>(v5945)
  t483 = extract<23:16>(v5945)
  t484 = extract<15:8>(v5945)
  t485 = extract<63:56>(v5303)
  t486 = extract<55:48>(v5303)
  t487 = extract<47:40>(v5303)
  t488 = extract<39:32>(v5303)
  t489 = extract<31:24>(v5234)
  t490 = extract<23:16>(v5234)
  t491 = extract<15:8>(v5234)
  t492 = extract<63:56>(v6082)
  t493 = extract<55:48>(v6082)
  t494 = extract<47:40>(v6082)
  t495 = extract<39:32>(v6082)
  t496 = extract<31:24>(v6082)
  t497 = extract<23:16>(v6082)
  t498 = extract<15:8>(v6082)
  t499 = (extract<31:0>(v6133) & 0x5bcd8e)
  t500 = (v6058 - v6051)
  t501 = (extract<31:0>(v6170) | v6140)
  t502 = (extract<31:0>(v6148) - 0x2d32cc89)
  t503 = (extract<31:0>(v6126) + zext<?>(v6182))
  t504 = (v6188 - v6172)
  t505 = (v6197 + 0x22de6c7)
  t506 = extract<63:56>(v6339)
  t507 = extract<55:48>(v6339)
  t508 = extract<47:40>(v6339)
  t509 = extract<39:32>(v6339)
  t510 = extract<31:24>(v6339)
  t511 = extract<23:16>(v6339)
  t512 = extract<15:8>(v6339)
  t513 = extract<63:56>(v6329)
  t514 = extract<55:48>(v6329)
  t515 = extract<47:40>(v6329)
  t516 = extract<39:32>(v6329)
  t517 = extract<31:24>(v6329)
  t518 = extract<23:16>(v6329)
  t519 = extract<15:8>(v6329)
  t520 = extract<63:56>(v6516)
  t521 = extract<55:48>(v6516)
  t522 = extract<47:40>(v6516)
  t523 = extract<39:32>(v6516)
  t524 = extract<31:24>(v6516)
  t525 = extract<23:16>(v6516)
  t526 = extract<15:8>(v6516)
  t527 = extract<31:0>(v6620)
  t528 = (v6613 - v6606)
  t529 = (extract<31:0>(v6620) + zext<?>(v6646))
  t530 = (v6652 - (v6636 + zext<?>(v6670)))
  t531 = extract<63:56>(v6792)
  t532 = extract<55:48>(v6792)
  t533 = extract<47:40>(v6792)
  t534 = extract<39:32>(v6792)
  t535 = extract<31:24>(v6792)
  t536 = extract<23:16>(v6792)
  t537 = extract<15:8>(v6792)
  t538 = extract<63:56>(v6961)
  t539 = extract<55:48>(v6961)
  t540 = extract<47:40>(v6961)
  t541 = extract<39:32>(v6961)
  t542 = extract<31:24>(v6961)
  t543 = extract<23:16>(v6961)
  t544 = extract<15:8>(v6961)
  t545 = extract<63:56>(v7085)
  t546 = extract<55:48>(v7085)
  t547 = extract<47:40>(v7085)
  t548 = extract<39:32>(v7085)
  t549 = extract<31:24>(v7085)
  t550 = extract<23:16>(v7085)
  t551 = extract<15:8>(v7085)
  t552 = extract<63:56>(v7215)
  t553 = extract<55:48>(v7215)
  t554 = extract<47:40>(v7215)
  t555 = extract<39:32>(v7215)
  t556 = extract<31:24>(v7215)
  t557 = extract<23:16>(v7215)
  t558 = extract<15:8>(v7215)
  t559 = extract<63:56>(v7443)
  t560 = extract<55:48>(v7443)
  t561 = extract<47:40>(v7443)
  t562 = extract<39:32>(v7443)
  t563 = extract<31:24>(v7443)
  t564 = extract<23:16>(v7443)
  t565 = extract<15:8>(v7443)
  t566 = extract<63:56>(v7691)
  t567 = extract<55:48>(v7691)
  t568 = extract<47:40>(v7691)
  t569 = extract<39:32>(v7691)
  t570 = extract<31:24>(v7691)
  t571 = extract<23:16>(v7691)
  t572 = extract<15:8>(v7691)
  t573 = extract<63:56>(v7962)
  t574 = extract<55:48>(v7962)
  t575 = extract<47:40>(v7962)
  t576 = extract<39:32>(v7962)
  t577 = extract<31:24>(v7962)
  t578 = extract<23:16>(v7962)
  t579 = extract<15:8>(v7962)
  t580 = extract<63:56>(v7992)
  t581 = extract<55:48>(v7992)
  t582 = extract<47:40>(v7992)
  t583 = extract<39:32>(v7992)
  t584 = extract<31:24>(v7992)
  t585 = extract<23:16>(v7992)
  t586 = extract<15:8>(v7992)
  t587 = extract<7:0>(v8133)
  t588 = (0x2 * extract<7:0>(v8133))
  t589 = (0x3 * extract<7:0>(v8133))
  t590 = (0x4 * extract<7:0>(v8133))
  t591 = (0x5 * extract<7:0>(v8133))
  t592 = (0x6 * extract<7:0>(v8133))
  t593 = (0x7 * extract<7:0>(v8133))
  t594 = (0x8 * extract<7:0>(v8133))
  t595 = (0x9 * extract<7:0>(v8133))
  t596 = (0xa * extract<7:0>(v8133))
  t597 = (0xb * extract<7:0>(v8133))
  t598 = (0xc * extract<7:0>(v8133))
  t599 = (0xd * extract<7:0>(v8133))
  t600 = (0xe * extract<7:0>(v8133))
  t601 = (0xf * extract<7:0>(v8133))
  t602 = (0x10 * extract<7:0>(v8133))
  t603 = (0x11 * extract<7:0>(v8133))
  t604 = (0x12 * extract<7:0>(v8133))
  t605 = (0x13 * extract<7:0>(v8133))
  t606 = (0x14 * extract<7:0>(v8133))
  t607 = (0x15 * extract<7:0>(v8133))
  t608 = (0x16 * extract<7:0>(v8133))
  t609 = (0x17 * extract<7:0>(v8133))
  t610 = (0x18 * extract<7:0>(v8133))
  t611 = (0x19 * extract<7:0>(v8133))
  t612 = (0x1a * extract<7:0>(v8133))
  t613 = (0x1b * extract<7:0>(v8133))
  t614 = (0x1c * extract<7:0>(v8133))
  t615 = (0x1d * extract<7:0>(v8133))
  t616 = (0x1e * extract<7:0>(v8133))
  t617 = (0x1f * extract<7:0>(v8133))
  t618 = (0x20 * extract<7:0>(v8133))
  t619 = (0x21 * extract<7:0>(v8133))
  t620 = (0x22 * extract<7:0>(v8133))
  t621 = (0x23 * extract<7:0>(v8133))
  t622 = (0x24 * extract<7:0>(v8133))
  t623 = (0x25 * extract<7:0>(v8133))
  t624 = (0x26 * extract<7:0>(v8133))
  t625 = (0x27 * extract<7:0>(v8133))
  t626 = (0x28 * extract<7:0>(v8133))
  t627 = (0x29 * extract<7:0>(v8133))
  t628 = (0x2a * extract<7:0>(v8133))
  t629 = (0x2b * extract<7:0>(v8133))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005d764: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409a918a: mov rbp, rsp
    rbp = v2770;

    // 0x1409a9194: mov r13, r12
    r13 = v2673;

    // 0x1409a9197: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1409a919f: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x1409a91ae: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1409a9201: mov r11, rax
    r11 = v2889;

    // 0x1409a921c: mov r8, rsi
    r8 = v2913;

    // 0x1409a921f: mov rax, r9
    rax = v2794;

    // 0x1409a9229: mov rcx, r8
    rcx = v2930;

    // 0x1409a923c: imul r9, r11
    r9 = v2950;

    // 0x1409a924a: imul rcx, r10
    rcx = t1;

    // 0x1409a9258: mov r11, rcx
    r11 = v2964;

    // 0x1409a925b: mov rbx, rcx
    rbx = v2964;

    // 0x1409a925e: xor r11, r10
    r11 = t2;

    // 0x1409a9261: imul r11, r10
    r11 = t3;

    // 0x1409a9265: mov rcx, r11
    rcx = v2981;

    // 0x1409a9268: shr rcx, 0x3c
    rcx = t4;

    // 0x1409a926c: mov r14, r11
    r14 = v2981;

    // 0x1409a926f: shr r14, 0x20
    r14 = t5;

    // 0x1409a9273: shr r14, cl
    r14 = t6;

    // 0x1409a927c: xor r14, r11
    r14 = t7;

    // 0x1409a927f: imul r14, r10
    r14 = t8;

    // 0x1409a928d: mov r11, rbx
    r11 = v2972;

    // 0x1409a9290: mov rax, rbx
    rax = v2972;

    // 0x1409a9293: xor r11, r10
    r11 = t9;

    // 0x1409a9296: imul r11, r10
    r11 = t10;

    // 0x1409a929a: mov rcx, r11
    rcx = v3050;

    // 0x1409a929d: shr rcx, 0x3c
    rcx = t11;

    // 0x1409a92a1: mov r9, r11
    r9 = v3050;

    // 0x1409a92a4: shr r9, 0x20
    r9 = t12;

    // 0x1409a92a8: shr r9, cl
    r9 = t13;

    // 0x1409a92ab: xor r9, r11
    r9 = t14;

    // 0x1409a92ae: imul r9, r10
    r9 = t15;

    // 0x1409a92b2: xor r9, r14
    r9 = t16;

    // 0x1409a92bf: mov r11, rbx
    r11 = v2972;

    // 0x1409a92c6: xor r11, r10
    r11 = t17;

    // 0x1409a92c9: imul r11, r10
    r11 = t18;

    // 0x1409a92cd: mov rcx, r11
    rcx = v3119;

    // 0x1409a92d0: shr rcx, 0x3c
    rcx = t19;

    // 0x1409a92d4: mov rbx, r11
    rbx = v3119;

    // 0x1409a92d7: shr rbx, 0x20
    rbx = t20;

    // 0x1409a92db: shr rbx, cl
    rbx = t21;

    // 0x1409a92e8: xor rcx, r9
    rcx = t22;

    // 0x1409a92eb: xor rbx, r11
    rbx = t23;

    // 0x1409a92ee: imul rbx, r10
    rbx = t24;

    // 0x1409a92f2: xor rbx, r14
    rbx = t25;

    // 0x1409a9303: xor r9, rbx
    r9 = t26;

    // 0x1409a9306: or r9, rcx
    r9 = t27;

    // 0x1409a9313: xor rax, r10
    rax = t28;

    // 0x1409a9316: imul rax, r10
    rax = t29;

    // 0x1409a931a: mov rcx, rax
    rcx = v3211;

    // 0x1409a931d: shr rcx, 0x3c
    rcx = t30;

    // 0x1409a9321: mov rbx, rax
    rbx = v3211;

    // 0x1409a9324: shr rbx, 0x20
    rbx = t31;

    // 0x1409a9328: shr rbx, cl
    rbx = t32;

    // 0x1409a932b: xor rbx, rax
    rbx = t33;

    // 0x1409a932e: imul rbx, r10
    rbx = t34;

    // 0x1409a9332: xor rbx, r14
    rbx = t35;

    // 0x1409a933f: xor rcx, rbx
    rcx = t36;

    // 0x1409a9342: or rcx, r9
    rcx = t37;

    // 0x1409a934f: sete al
    rax = t38;

    // 0x1409a9363: or r11, rax
    r11 = v3309;

    // 0x1409a9377: imul rax, r11
    rax = v3334;

    // 0x1409a9385: imul rcx, r11
    rcx = v3340;

    // 0x1409a9393: imul r9, r11
    r9 = v3346;

    // 0x1409a93a1: imul r10, r11
    r10 = v3352;

    // 0x1409a93da: mov rbx, r9
    rbx = v3402;

    // 0x1409a9405: mov rcx, qword ptr [r13 + 0xa8]
    rcx = v2315;

    // 0x1409a940c: mov r10, rcx
    r10 = v3453;

    // 0x1409a9479: mov rbx, r9
    rbx = v3569;

    // 0x1409a948a: mov r9, qword ptr [r13]
    r9 = v2710;

    // 0x1409a9492: mov r9, qword ptr [r13 + 8]
    r9 = v2048;

    // 0x1409a949a: mov r9, qword ptr [r13 + 0x30]
    r9 = v2050;

    // 0x1409a94a5: mov r9, qword ptr [r13 + 0x50]
    r9 = v2054;

    // 0x1409a94ad: mov r9, qword ptr [r13 + 0x88]
    r9 = v2058;

    // 0x1409a94c9: mov r9, qword ptr [r13 + 0xf0]
    r9 = v2406;

    // 0x1409a94d7: mov r9, qword ptr [r13 + 0xf8]
    r9 = v2053;

    // 0x1409a94e5: mov r9, qword ptr [r13 + 0x100]
    r9 = v2055;

    // 0x1409a94f3: mov r9, qword ptr [r13 + 0x120]
    r9 = v2057;

    // 0x1409a9501: mov r9, qword ptr [r13 + 0x150]
    r9 = v2403;

    // 0x1409a9528: mov r9, qword ptr [r13 + 0x170]
    r9 = v2049;

    // 0x1409a968f: mov r12, qword ptr [rbp - 0x70]
    r12 = v2794;

    // 0x1409a9699: mov r11, qword ptr [rbp - 0x10]
    r11 = v2889;

    // 0x1409a969d: imul r10, r11
    r10 = v4104;

    // 0x1409a96be: add rdi, r8
    rdi = v4229;

    // 0x1409a96ce: mov rsi, rcx
    rsi = v4251;

    // 0x1409a96d1: imul rsi, r11
    rsi = v4259;

    // 0x1409a96eb: mov rbx, qword ptr [rbp - 8]
    rbx = v2828;

    // 0x1409a96ef: imul r8, rbx
    r8 = v4275;

    // 0x1409a96fd: add r14, rcx
    r14 = v4313;

    // 0x1409a9744: mov r11, r9
    r11 = v3798;

    // 0x1409a9747: xor r9, rax
    r9 = v4387;

    // 0x1409a974e: mov rcx, r9
    rcx = v4398;

    // 0x1409a9755: mov r10, r9
    r10 = v4398;

    // 0x1409a975f: imul r8, rbx
    r8 = v4361;

    // 0x1409a9777: mov r8, r11
    r8 = v4389;

    // 0x1409a977a: mov r13, r11
    r13 = v4389;

    // 0x1409a977d: xor r8, rax
    r8 = v4450;

    // 0x1409a9784: mov rcx, r8
    rcx = v4463;

    // 0x1409a978b: mov r12, r8
    r12 = v4463;

    // 0x1409a979f: xor r11, r9
    r11 = v4492;

    // 0x1409a97a6: mov rcx, r11
    rcx = v4501;

    // 0x1409a97ad: mov rbx, r11
    rbx = v4501;

    // 0x1409a9806: mov r11, r13
    r11 = v4454;

    // 0x1409a9809: xor r11, r9
    r11 = v4616;

    // 0x1409a9810: mov rcx, r11
    rcx = v4638;

    // 0x1409a9817: mov rbx, r11
    rbx = v4638;

    // 0x1409a9858: mov r9, r13
    r9 = v4454;

    // 0x1409a985b: xor r9, rax
    r9 = v4730;

    // 0x1409a9862: mov rcx, r9
    rcx = v4741;

    // 0x1409a9869: mov r11, r9
    r11 = v4741;

    // 0x1409a9870: shr r11, cl
    r11 = v4756;

    // 0x1409a989d: mov r11, rcx
    r11 = v4825;

    // 0x1409a98aa: mov r12, qword ptr [rbp - 0x48]
    r12 = v3640;

    // 0x1409a98ae: mov r10, r12
    r10 = v4831;

    // 0x1409a98b1: xor r10, r9
    r10 = t39;

    // 0x1409a98b4: imul r10, r9
    r10 = t40;

    // 0x1409a98b8: mov rcx, r10
    rcx = v4842;

    // 0x1409a98bb: shr rcx, 0x3c
    rcx = t41;

    // 0x1409a98bf: mov rax, r10
    rax = v4842;

    // 0x1409a98c2: shr rax, 0x20
    rax = t42;

    // 0x1409a98c6: shr rax, cl
    rax = t43;

    // 0x1409a98cc: mov r13, r11
    r13 = v4871;

    // 0x1409a98d3: xor rax, r10
    rax = t44;

    // 0x1409a98d6: imul rax, r9
    rax = t45;

    // 0x1409a98e4: mov r11, r12
    r11 = v4831;

    // 0x1409a98e7: xor r11, r9
    r11 = t46;

    // 0x1409a98ea: imul r11, r9
    r11 = t47;

    // 0x1409a98ee: mov rcx, r11
    rcx = v4913;

    // 0x1409a98f1: shr rcx, 0x3c
    rcx = t48;

    // 0x1409a98f5: mov r10, r11
    r10 = v4913;

    // 0x1409a98f8: shr r10, 0x20
    r10 = t49;

    // 0x1409a98fc: shr r10, cl
    r10 = t50;

    // 0x1409a98ff: xor r10, r11
    r10 = t51;

    // 0x1409a9902: imul r10, r9
    r10 = t52;

    // 0x1409a9906: xor rax, r10
    rax = t53;

    // 0x1409a9913: mov r11, r12
    r11 = v4831;

    // 0x1409a9916: xor r11, r9
    r11 = t54;

    // 0x1409a9919: imul r11, r9
    r11 = t55;

    // 0x1409a991d: mov rcx, r11
    rcx = v4971;

    // 0x1409a9920: shr rcx, 0x3c
    rcx = t56;

    // 0x1409a9924: mov rbx, r11
    rbx = v4971;

    // 0x1409a9927: shr rbx, 0x20
    rbx = t57;

    // 0x1409a992b: shr rbx, cl
    rbx = t58;

    // 0x1409a9938: xor rcx, rax
    rcx = t59;

    // 0x1409a993b: xor rbx, r11
    rbx = t60;

    // 0x1409a993e: imul rbx, r9
    rbx = t61;

    // 0x1409a9942: xor rbx, r10
    rbx = t62;

    // 0x1409a994f: xor r9, rbx
    r9 = t63;

    // 0x1409a9952: or r9, rcx
    r9 = t64;

    // 0x1409a995f: mov r11, r12
    r11 = v4831;

    // 0x1409a9962: xor r11, rax
    r11 = t65;

    // 0x1409a9965: imul r11, rax
    r11 = t66;

    // 0x1409a9969: mov rcx, r11
    rcx = v5054;

    // 0x1409a996c: shr rcx, 0x3c
    rcx = t67;

    // 0x1409a9970: mov rbx, r11
    rbx = v5054;

    // 0x1409a9973: shr rbx, 0x20
    rbx = t68;

    // 0x1409a9977: shr rbx, cl
    rbx = t69;

    // 0x1409a997a: xor rbx, r11
    rbx = t70;

    // 0x1409a997d: imul rbx, rax
    rbx = t71;

    // 0x1409a9981: xor rbx, r10
    rbx = t72;

    // 0x1409a998e: xor rcx, rbx
    rcx = t73;

    // 0x1409a9998: mov r13, qword ptr [rbp - 0x10]
    r13 = v2889;

    // 0x1409a99ad: sub rax, r8
    rax = v5136;

    // 0x1409a99b0: imul rax, r11
    rax = v5138;

    // 0x1409a99b7: or rcx, r9
    rcx = t74;

    // 0x1409a99cf: sete r11b
    r11 = t75;

    // 0x1409a99dd: mov r9, r12
    r9 = v4831;

    // 0x1409a99e0: xor r9, rdi
    r9 = t76;

    // 0x1409a99e3: imul r9, rdi
    r9 = t77;

    // 0x1409a99e7: mov rcx, r9
    rcx = v5192;

    // 0x1409a99ea: shr rcx, 0x3c
    rcx = t78;

    // 0x1409a99ee: mov rbx, r9
    rbx = v5192;

    // 0x1409a99f1: shr rbx, 0x20
    rbx = t79;

    // 0x1409a99f5: shr rbx, cl
    rbx = t80;

    // 0x1409a9a06: and r11d, r13d
    r11 = t81;

    // 0x1409a9a09: xor rbx, r9
    rbx = t82;

    // 0x1409a9a0c: imul rbx, rdi
    rbx = t83;

    // 0x1409a9a10: xor rbx, r10
    rbx = t84;

    // 0x1409a9a1a: add rax, r8
    rax = v5146;

    // 0x1409a9a1d: mov rcx, rbx
    rcx = v5253;

    // 0x1409a9a20: sub rcx, rax
    rcx = t85;

    // 0x1409a9a2d: add rsi, rcx
    rsi = t86;

    // 0x1409a9a30: imul rsi, r11
    rsi = t87;

    // 0x1409a9a34: mov rbx, r11
    rbx = v5235;

    // 0x1409a9a37: add rsi, rax
    rsi = t88;

    // 0x1409a9a44: mov r13, qword ptr [rbp - 0x98]
    r13 = v3653;

    // 0x1409a9a4b: mov r9, r13
    r9 = v5315;

    // 0x1409a9a4e: xor r9, rax
    r9 = t89;

    // 0x1409a9a51: imul r9, rax
    r9 = t90;

    // 0x1409a9a55: mov rcx, r9
    rcx = v5326;

    // 0x1409a9a58: shr rcx, 0x3c
    rcx = t91;

    // 0x1409a9a5c: mov r8, r9
    r8 = v5326;

    // 0x1409a9a5f: shr r8, 0x20
    r8 = t92;

    // 0x1409a9a63: shr r8, cl
    r8 = t93;

    // 0x1409a9a70: mov r11, r13
    r11 = v5315;

    // 0x1409a9a73: xor r11, r10
    r11 = t94;

    // 0x1409a9a76: imul r11, r10
    r11 = t95;

    // 0x1409a9a7a: mov rcx, r11
    rcx = v5366;

    // 0x1409a9a7d: shr rcx, 0x3c
    rcx = t96;

    // 0x1409a9a81: mov rdi, r11
    rdi = v5366;

    // 0x1409a9a84: shr rdi, 0x20
    rdi = t97;

    // 0x1409a9a88: shr rdi, cl
    rdi = t98;

    // 0x1409a9a8b: xor r8, r9
    r8 = t99;

    // 0x1409a9a8e: imul r8, rax
    r8 = t100;

    // 0x1409a9a92: xor rdi, r11
    rdi = t101;

    // 0x1409a9a95: imul rdi, r10
    rdi = t102;

    // 0x1409a9a99: xor r8, rdi
    r8 = t103;

    // 0x1409a9aa6: xor rax, r8
    rax = t104;

    // 0x1409a9ab3: mov r9, r13
    r9 = v5315;

    // 0x1409a9ab6: xor r9, r8
    r9 = t105;

    // 0x1409a9ab9: imul r9, r8
    r9 = t106;

    // 0x1409a9abd: mov rcx, r9
    rcx = v5444;

    // 0x1409a9ac0: shr rcx, 0x3c
    rcx = t107;

    // 0x1409a9ac4: mov r10, r9
    r10 = v5444;

    // 0x1409a9ac7: shr r10, 0x20
    r10 = t108;

    // 0x1409a9acb: shr r10, cl
    r10 = t109;

    // 0x1409a9ace: xor r10, r9
    r10 = t110;

    // 0x1409a9ad1: imul r10, r8
    r10 = t111;

    // 0x1409a9ad5: xor r10, rdi
    r10 = t112;

    // 0x1409a9ae2: xor r9, r10
    r9 = t113;

    // 0x1409a9aef: mov r10, r13
    r10 = v5315;

    // 0x1409a9af2: xor r10, r8
    r10 = t114;

    // 0x1409a9af5: imul r10, r8
    r10 = t115;

    // 0x1409a9af9: mov rcx, r10
    rcx = v5511;

    // 0x1409a9afc: shr rcx, 0x3c
    rcx = t116;

    // 0x1409a9b00: mov r11, r10
    r11 = v5511;

    // 0x1409a9b03: shr r11, 0x20
    r11 = t117;

    // 0x1409a9b07: shr r11, cl
    r11 = t118;

    // 0x1409a9b0a: or r9, rax
    r9 = t119;

    // 0x1409a9b0d: xor r11, r10
    r11 = t120;

    // 0x1409a9b10: imul r11, r8
    r11 = t121;

    // 0x1409a9b14: xor r11, rdi
    r11 = t122;

    // 0x1409a9b21: xor rax, r11
    rax = t123;

    // 0x1409a9b24: mov r10, qword ptr [rbp - 8]
    r10 = v2828;

    // 0x1409a9b38: sub r8, rsi
    r8 = t124;

    // 0x1409a9b42: imul r8, rcx
    r8 = v5587;

    // 0x1409a9b46: or rax, r9
    rax = t125;

    // 0x1409a9b4e: sete al
    rax = t126;

    // 0x1409a9b51: and eax, r10d
    rax = t127;

    // 0x1409a9b54: mov r14, rax
    r14 = v5624;

    // 0x1409a9b65: mov r9, r13
    r9 = v5315;

    // 0x1409a9b68: xor r9, rax
    r9 = t128;

    // 0x1409a9b6b: imul r9, rax
    r9 = t129;

    // 0x1409a9b6f: mov rcx, r9
    rcx = v5655;

    // 0x1409a9b72: shr rcx, 0x3c
    rcx = t130;

    // 0x1409a9b76: mov r10, r9
    r10 = v5655;

    // 0x1409a9b79: shr r10, 0x20
    r10 = t131;

    // 0x1409a9b7d: shr r10, cl
    r10 = t132;

    // 0x1409a9b80: xor r10, r9
    r10 = t133;

    // 0x1409a9b83: imul r10, rax
    r10 = t134;

    // 0x1409a9b87: xor r10, rdi
    r10 = t135;

    // 0x1409a9b91: mov rcx, r10
    rcx = v5695;

    // 0x1409a9b94: sub rcx, rsi
    rcx = t136;

    // 0x1409a9b97: sub rcx, r8
    rcx = t137;

    // 0x1409a9ba4: add rax, rcx
    rax = t138;

    // 0x1409a9bb1: mov r11, qword ptr [rbp - 0x68]
    r11 = v2972;

    // 0x1409a9bb5: xor r11, rdi
    r11 = t139;

    // 0x1409a9bb8: imul r11, rdi
    r11 = t140;

    // 0x1409a9bbc: mov rcx, r11
    rcx = v5752;

    // 0x1409a9bbf: shr rcx, 0x3c
    rcx = t141;

    // 0x1409a9bc3: mov r9, r11
    r9 = v5752;

    // 0x1409a9bc6: shr r9, 0x20
    r9 = t142;

    // 0x1409a9bca: shr r9, cl
    r9 = t143;

    // 0x1409a9bcd: xor r9, r11
    r9 = t144;

    // 0x1409a9bd0: imul r9, rdi
    r9 = t145;

    // 0x1409a9bd4: xor r9, qword ptr [rbp - 0x18]
    r9 = t146;

    // 0x1409a9bdc: imul rax, r14
    rax = t147;

    // 0x1409a9be0: lea rcx, [r8 + rax]
    rcx = t148;

    // 0x1409a9be4: add rcx, rsi
    rcx = t149;

    // 0x1409a9be7: mov rdi, r9
    rdi = v5792;

    // 0x1409a9bea: sub rdi, rsi
    rdi = t150;

    // 0x1409a9bed: sub rdi, r8
    rdi = t151;

    // 0x1409a9bf0: sub rdi, rax
    rdi = t152;

    // 0x1409a9c0b: sub rax, rcx
    rax = t153;

    // 0x1409a9c12: sub rdi, rax
    rdi = v5842;

    // 0x1409a9c1f: add rdx, rdi
    rdx = t154;

    // 0x1409a9c22: add rcx, qword ptr [rbp - 0x78]
    rcx = t155;

    // 0x1409a9c26: add rcx, rax
    rcx = v5913;

    // 0x1409a9c33: add rax, rcx
    rax = t156;

    // 0x1409a9c36: mov r12, qword ptr [rbp - 0x58]
    r12 = v3289;

    // 0x1409a9c3e: add rax, rdx
    rax = v5931;

    // 0x1409a9c4e: mov r11, qword ptr [rbp - 0x50]
    r11 = v4454;

    // 0x1409a9c55: mov rax, qword ptr [rbp - 0x28]
    rax = v4871;

    // 0x1409a9c83: mov rax, r13
    rax = v5315;

    // 0x1409a9c86: and rax, rdx
    rax = t157;

    // 0x1409a9c89: add rax, rax
    rax = t158;

    // 0x1409a9c8c: add rdx, r13
    rdx = t159;

    // 0x1409a9c8f: mov r10, r13
    r10 = v5315;

    // 0x1409a9c92: mov rdi, rdx
    rdi = v6027;

    // 0x1409a9c95: sub rdi, rax
    rdi = t160;

    // 0x1409a9ca2: mov r9, rdx
    r9 = v6027;

    // 0x1409a9ca5: and r9, rax
    r9 = t161;

    // 0x1409a9ca8: and rdi, rax
    rdi = t162;

    // 0x1409a9cab: mov r15, rbx
    r15 = v5303;

    // 0x1409a9cb5: mov rax, rbx
    rax = v5303;

    // 0x1409a9cb8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5118;

    // 0x1409a9cbc: or rax, rbx
    rax = t163;

    // 0x1409a9cc6: sub r14, r11
    r14 = v6004;

    // 0x1409a9cc9: mov r13, qword ptr [rbp - 0x20]
    r13 = v3614;

    // 0x1409a9ccd: add r13, r14
    r13 = v6108;

    // 0x1409a9cd0: mov r8, r13
    r8 = v6110;

    // 0x1409a9cd3: imul r8, rax
    r8 = t164;

    // 0x1409a9cd7: mov rax, r10
    rax = v6035;

    // 0x1409a9cda: shr rax, 0x26
    rax = t165;

    // 0x1409a9cde: shr r10, 0x25
    r10 = t166;

    // 0x1409a9ce2: and r10d, 0x5bcd8e
    r10 = t167;

    // 0x1409a9ce9: shr rdx, 6
    rdx = t168;

    // 0x1409a9cf2: seta cl
    rcx = t169;

    // 0x1409a9cf5: or ecx, r10d
    rcx = t170;

    // 0x1409a9cfe: adc eax, 0
    rax = t171;

    // 0x1409a9d01: sub eax, ecx
    rax = t172;

    // 0x1409a9d03: add eax, 0x22de6c7
    rax = t173;

    // 0x1409a9d08: shl rax, 0x26
    rax = t174;

    // 0x1409a9d0c: add rax, rdi
    rax = t175;

    // 0x1409a9d0f: add rax, r14
    rax = v6222;

    // 0x1409a9d12: sub rax, r8
    rax = t176;

    // 0x1409a9d15: mov r9, qword ptr [rbp - 0x30]
    r9 = v5595;

    // 0x1409a9d19: imul rax, r9
    rax = v6238;

    // 0x1409a9d1d: mov r10, r12
    r10 = v5939;

    // 0x1409a9d20: mov rcx, r12
    rcx = v5939;

    // 0x1409a9d23: or rcx, qword ptr [rbp - 8]
    rcx = v5868;

    // 0x1409a9d2b: mov r12, qword ptr [rbp - 0x38]
    r12 = v5624;

    // 0x1409a9d2f: or rcx, r12
    rcx = v6274;

    // 0x1409a9d32: mov rdx, r13
    rdx = v6110;

    // 0x1409a9d35: sub rdx, r8
    rdx = t177;

    // 0x1409a9d38: sub rdx, rax
    rdx = t178;

    // 0x1409a9d3b: imul rdx, rcx
    rdx = t179;

    // 0x1409a9d3f: add rsi, r11
    rsi = v5983;

    // 0x1409a9d42: add rsi, r8
    rsi = v6120;

    // 0x1409a9d45: add rsi, rax
    rsi = t180;

    // 0x1409a9d48: add rsi, rdx
    rsi = t181;

    // 0x1409a9d4b: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2792;

    // 0x1409a9d52: mov rax, qword ptr [rbp - 0x10]
    rax = v5945;

    // 0x1409a9d5d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4871;

    // 0x1409a9d61: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3640;

    // 0x1409a9d85: sub rcx, rsi
    rcx = t182;

    // 0x1409a9d92: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3627;

    // 0x1409a9d99: imul rdx, r8
    rdx = t183;

    // 0x1409a9da7: imul rdi, r8
    rdi = t184;

    // 0x1409a9dab: add r8, rcx
    r8 = t185;

    // 0x1409a9dae: add rdx, rcx
    rdx = t186;

    // 0x1409a9db1: add rdi, rcx
    rdi = t187;

    // 0x1409a9db4: add rax, rsi
    rax = v6365;

    // 0x1409a9db7: mov rcx, rbx
    rcx = v6080;

    // 0x1409a9dbd: mov rsi, r15
    rsi = v6065;

    // 0x1409a9dc0: or rsi, r12
    rsi = t188;

    // 0x1409a9dc3: or rcx, rsi
    rcx = t189;

    // 0x1409a9dc6: imul r8, rcx
    r8 = t190;

    // 0x1409a9dca: sub rdx, r8
    rdx = t191;

    // 0x1409a9dcd: sub rdi, r8
    rdi = t192;

    // 0x1409a9dd0: add rax, r8
    rax = t193;

    // 0x1409a9dd3: mov r15, qword ptr [rbp - 8]
    r15 = v5868;

    // 0x1409a9ddb: sub rdi, rdx
    rdi = v6474;

    // 0x1409a9dde: add rax, rdx
    rax = v6482;

    // 0x1409a9de5: add rax, rdi
    rax = v6504;

    // 0x1409a9dec: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3425;

    // 0x1409a9df3: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3666;

    // 0x1409a9dfe: mov rax, qword ptr [rbp - 0xe8]
    rax = v3402;

    // 0x1409a9e08: add rdx, rdi
    rdx = v6539;

    // 0x1409a9e0b: add rdx, qword ptr [rbp - 0xf0]
    rdx = v3485;

    // 0x1409a9e19: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4454;

    // 0x1409a9e1d: mov r9, rdi
    r9 = v6577;

    // 0x1409a9e20: mov r11, qword ptr [rbp - 0x60]
    r11 = v3731;

    // 0x1409a9e24: or r9, r11
    r9 = v6581;

    // 0x1409a9e27: lea rdx, [rdi + r11]
    rdx = v6581;

    // 0x1409a9e2b: mov r8, rdx
    r8 = v6590;

    // 0x1409a9e3b: mov r9, r11
    r9 = v6581;

    // 0x1409a9e3e: and r9, r13
    r9 = t194;

    // 0x1409a9e41: and r8, r13
    r8 = t195;

    // 0x1409a9e44: shr r11, 0x24
    r11 = t196;

    // 0x1409a9e4f: or r12d, r11d
    r12 = t197;

    // 0x1409a9e55: adc edi, r11d
    rdi = t198;

    // 0x1409a9e5e: sbb edi, r12d
    rdi = t199;

    // 0x1409a9e68: shl rdi, 0x24
    rdi = t200;

    // 0x1409a9e6c: or rdi, rdx
    rdi = v6696;

    // 0x1409a9e6f: mov rax, rdi
    rax = v6703;

    // 0x1409a9e72: mov r8, rdi
    r8 = v6703;

    // 0x1409a9e75: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4871;

    // 0x1409a9e99: add rdx, r8
    rdx = v6712;

    // 0x1409a9e9c: sub rdi, r8
    rdi = t201;

    // 0x1409a9e9f: mov rax, qword ptr [rbp - 0x158]
    rax = v2796;

    // 0x1409a9ea6: add rax, rdi
    rax = t202;

    // 0x1409a9ea9: add rdi, qword ptr [rbp - 0x68]
    rdi = t203;

    // 0x1409a9ead: imul rax, rcx
    rax = t204;

    // 0x1409a9eb1: add rdx, rax
    rdx = t205;

    // 0x1409a9eb4: sub rdi, rax
    rdi = t206;

    // 0x1409a9eb7: mov r10, qword ptr [rbp - 0x20]
    r10 = v6256;

    // 0x1409a9ebf: add rdi, rdx
    rdi = v6770;

    // 0x1409a9ec9: mov rax, qword ptr [rbp - 0xb8]
    rax = v4701;

    // 0x1409a9ed7: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4603;

    // 0x1409a9ede: or r11, rcx
    r11 = t207;

    // 0x1409a9ee1: or r11, rax
    r11 = t208;

    // 0x1409a9ef2: mov r9, qword ptr [rbp - 0x108]
    r9 = v3679;

    // 0x1409a9f0b: mov r8, r11
    r8 = v6846;

    // 0x1409a9f12: add r8, rdi
    r8 = v6842;

    // 0x1409a9f27: add rdx, r11
    rdx = v6866;

    // 0x1409a9f2e: add rax, r11
    rax = v6866;

    // 0x1409a9f31: mov r12, r15
    r12 = v6490;

    // 0x1409a9f38: add r8, rdx
    r8 = v6898;

    // 0x1409a9f3b: sub rax, rdx
    rax = v6888;

    // 0x1409a9f3e: mov r11, qword ptr [rbp - 0x58]
    r11 = v3289;

    // 0x1409a9f46: add rax, r8
    rax = v6902;

    // 0x1409a9f50: mov rax, qword ptr [rbp - 0x110]
    rax = v3692;

    // 0x1409a9f57: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5166;

    // 0x1409a9f5e: sub rax, r15
    rax = t209;

    // 0x1409a9f61: mov r8, qword ptr [rbp - 0x128]
    r8 = v3316;

    // 0x1409a9f68: imul rax, r8
    rax = v6947;

    // 0x1409a9f6c: add rax, r15
    rax = t210;

    // 0x1409a9f76: mov rax, qword ptr [rbp - 0x80]
    rax = v2809;

    // 0x1409a9f81: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3705;

    // 0x1409a9f88: mov rax, rdi
    rax = v6999;

    // 0x1409a9f8b: and rdi, 0xffffffffffffff00
    rdi = t211;

    // 0x1409a9f92: or rdi, rdx
    rdi = t212;

    // 0x1409a9f9f: imul rdx, rdi
    rdx = t213;

    // 0x1409a9fa3: sub rax, r9
    rax = v7001;

    // 0x1409a9fa6: imul rcx, rax
    rcx = t214;

    // 0x1409a9faa: sub rdx, r9
    rdx = v7019;

    // 0x1409a9fad: lea rdi, [rcx + r9]
    rdi = v7031;

    // 0x1409a9fb1: sub rdx, rcx
    rdx = t215;

    // 0x1409a9fb4: sub rax, rcx
    rax = t216;

    // 0x1409a9fbb: add rdi, rdx
    rdi = v7043;

    // 0x1409a9fbe: sub rax, rdx
    rax = v7053;

    // 0x1409a9fc5: add rax, rdi
    rax = v7065;

    // 0x1409a9fcf: mov rcx, rbx
    rcx = v6714;

    // 0x1409a9fd2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3718;

    // 0x1409a9ff9: add rax, rdi
    rax = v7106;

    // 0x1409aa006: imul rcx, rdi
    rcx = t217;

    // 0x1409aa00a: add rcx, rdx
    rcx = v7134;

    // 0x1409aa00d: mov r12, qword ptr [rbp - 0x40]
    r12 = v5118;

    // 0x1409aa011: imul rcx, r12
    rcx = v7138;

    // 0x1409aa015: add rax, rcx
    rax = t218;

    // 0x1409aa018: sub rdx, rcx
    rdx = t219;

    // 0x1409aa025: imul rcx, rdi
    rcx = t220;

    // 0x1409aa029: mov r13, qword ptr [rbp - 0x30]
    r13 = v5595;

    // 0x1409aa02d: or rsi, r13
    rsi = t221;

    // 0x1409aa030: imul rsi, rdx
    rsi = t222;

    // 0x1409aa034: add rcx, rdx
    rcx = t223;

    // 0x1409aa037: add rax, rsi
    rax = t224;

    // 0x1409aa03a: sub rcx, rsi
    rcx = t225;

    // 0x1409aa041: add rcx, rax
    rcx = v7195;

    // 0x1409aa044: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3757;

    // 0x1409aa05c: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3744;

    // 0x1409aa07d: imul rsi, r8
    rsi = v7255;

    // 0x1409aa081: imul rdx, r8
    rdx = v7247;

    // 0x1409aa0ab: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3770;

    // 0x1409aa0b2: imul rax, rcx
    rax = t226;

    // 0x1409aa0b6: mov rdi, r15
    rdi = v6945;

    // 0x1409aa0b9: sub rcx, r15
    rcx = t227;

    // 0x1409aa0bc: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6082;

    // 0x1409aa0c3: or rdx, rbx
    rdx = v7338;

    // 0x1409aa0c6: mov rsi, rbx
    rsi = v6714;

    // 0x1409aa0c9: imul rdx, rcx
    rdx = t228;

    // 0x1409aa0cd: add rdi, rdx
    rdi = t229;

    // 0x1409aa0d0: mov r8, rdx
    r8 = v7349;

    // 0x1409aa0d3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3731;

    // 0x1409aa0d7: sub rdx, rdi
    rdx = t230;

    // 0x1409aa0da: imul rdx, r13
    rdx = v7365;

    // 0x1409aa0de: add r8, rdx
    r8 = t231;

    // 0x1409aa0e1: sub rcx, r8
    rcx = t232;

    // 0x1409aa0e4: sub rax, rdi
    rax = t233;

    // 0x1409aa0e7: sub rax, rdx
    rax = t234;

    // 0x1409aa0ea: mov r15, qword ptr [rbp - 0x38]
    r15 = v5624;

    // 0x1409aa0ee: imul rax, r15
    rax = t235;

    // 0x1409aa0f2: sub rcx, rax
    rcx = t236;

    // 0x1409aa0f9: add rdx, rdi
    rdx = t237;

    // 0x1409aa0fc: add rdx, rax
    rdx = t238;

    // 0x1409aa0ff: add rdx, rcx
    rdx = v7435;

    // 0x1409aa109: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3381;

    // 0x1409aa110: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3783;

    // 0x1409aa11b: mov rax, qword ptr [rbp - 0x170]
    rax = v3360;

    // 0x1409aa125: add rdx, rcx
    rdx = v7466;

    // 0x1409aa128: add rdx, qword ptr [rbp - 0x178]
    rdx = v3502;

    // 0x1409aa147: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4552;

    // 0x1409aa151: imul rax, r12
    rax = v7519;

    // 0x1409aa158: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5253;

    // 0x1409aa15f: sub rdx, rax
    rdx = t239;

    // 0x1409aa16c: add rcx, rdx
    rcx = t240;

    // 0x1409aa16f: mov r8, qword ptr [rbp - 0x88]
    r8 = v5303;

    // 0x1409aa176: imul rcx, r8
    rcx = t241;

    // 0x1409aa17a: add rcx, rax
    rcx = t242;

    // 0x1409aa17d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5695;

    // 0x1409aa184: sub rdx, rcx
    rdx = t243;

    // 0x1409aa191: add rax, rdx
    rax = t244;

    // 0x1409aa194: imul rax, r15
    rax = t245;

    // 0x1409aa198: mov r10, r15
    r10 = v7409;

    // 0x1409aa19b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5792;

    // 0x1409aa19f: sub rdx, rcx
    rdx = t246;

    // 0x1409aa1a2: add rcx, rax
    rcx = t247;

    // 0x1409aa1a5: sub rdx, rax
    rdx = t248;

    // 0x1409aa1b2: sub rax, rcx
    rax = t249;

    // 0x1409aa1b5: mov r15, qword ptr [rbp - 8]
    r15 = v5868;

    // 0x1409aa1bd: sub rdx, rax
    rdx = v7617;

    // 0x1409aa1c0: mov rbx, rdx
    rbx = v7641;

    // 0x1409aa1cd: add rdx, rbx
    rdx = t250;

    // 0x1409aa1d0: add rcx, qword ptr [rbp - 0x78]
    rcx = t251;

    // 0x1409aa1d8: add rcx, rax
    rcx = v7661;

    // 0x1409aa1e5: add rax, rcx
    rax = t252;

    // 0x1409aa1e8: add rax, rdx
    rax = v7683;

    // 0x1409aa1fc: mov rcx, rsi
    rcx = v7347;

    // 0x1409aa21b: lea rdx, [rsi + rcx]
    rdx = v7724;

    // 0x1409aa21f: imul rdx, r12
    rdx = v7726;

    // 0x1409aa233: imul rdi, r8
    rdi = t253;

    // 0x1409aa237: sub rsi, rdi
    rsi = t254;

    // 0x1409aa244: add r8, rsi
    r8 = t255;

    // 0x1409aa247: imul r8, r13
    r8 = v7764;

    // 0x1409aa24b: sub rsi, r8
    rsi = t256;

    // 0x1409aa24e: add rcx, rsi
    rcx = t257;

    // 0x1409aa251: imul rcx, r10
    rcx = t258;

    // 0x1409aa255: sub rsi, rcx
    rsi = t259;

    // 0x1409aa262: add r9, rsi
    r9 = t260;

    // 0x1409aa269: sub rsi, r9
    rsi = v7796;

    // 0x1409aa276: add r10, rsi
    r10 = t261;

    // 0x1409aa27d: add rax, qword ptr [rbp - 0x70]
    rax = v2794;

    // 0x1409aa284: add rax, rdi
    rax = t262;

    // 0x1409aa287: add rax, r8
    rax = t263;

    // 0x1409aa28a: add rax, rcx
    rax = t264;

    // 0x1409aa28d: add rax, r9
    rax = v7872;

    // 0x1409aa290: add rax, r10
    rax = v7880;

    // 0x1409aa29d: add rcx, rax
    rcx = t265;

    // 0x1409aa2a0: add rcx, qword ptr [rbp - 0x10]
    rcx = t266;

    // 0x1409aa2a4: mov r12, r14
    r12 = v6337;

    // 0x1409aa2ae: pop rbp
    rbp = v2057;

    // 0x1404683ff: mov rsp, r12
    rsp = v7914;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6329;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6516;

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
    r9 = v6792;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6924;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6961;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7085;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7215;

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
    rdx = v7443;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7942;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v7942;

    // 0x140016112: imul r9, r8
    r9 = t267;

    // 0x140016116: mov r10, r9
    r10 = v8058;

    // 0x140016119: shr r10, 0x20
    r10 = t268;

    // 0x14001611d: mov rcx, r9
    rcx = v8058;

    // 0x140016120: shr rcx, 0x3c
    rcx = t269;

    // 0x140016124: shr r10, cl
    r10 = t270;

    // 0x140016127: xor r10, r9
    r10 = t271;

    // 0x14001612a: imul r10, r8
    r10 = t272;

    // 0x14001612e: xor r10, rax
    r10 = t273;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t274;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t275;

    // 0x140016155: xor rcx, rax
    rcx = t276;

    // 0x140016158: xor rcx, rdx
    rcx = t277;

    // 0x140016165: imul rax, r10
    rax = t278;

    // 0x140016170: sub rdx, rax
    rdx = t279;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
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
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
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
    *(uint8_t*)0x7fff001fee97 = t294;
    *(uint8_t*)0x7fff001fee96 = t295;
    *(uint8_t*)0x7fff001fee95 = t296;
    *(uint8_t*)0x7fff001fee94 = t297;
    *(uint8_t*)0x7fff001fee93 = t298;
    *(uint8_t*)0x7fff001fee92 = t299;
    *(uint8_t*)0x7fff001fee91 = t300;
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
    *(uint8_t*)0x7fff001feecf = t301;
    *(uint8_t*)0x7fff001feece = t302;
    *(uint8_t*)0x7fff001feecd = t303;
    *(uint8_t*)0x7fff001feecc = t304;
    *(uint8_t*)0x7fff001feecb = t305;
    *(uint8_t*)0x7fff001feeca = t306;
    *(uint8_t*)0x7fff001feec9 = t307;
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
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t315;
    *(uint8_t*)0x7fff001fef2e = t316;
    *(uint8_t*)0x7fff001fef2d = t317;
    *(uint8_t*)0x7fff001fef2c = t318;
    *(uint8_t*)0x7fff001fef2b = t319;
    *(uint8_t*)0x7fff001fef2a = t320;
    *(uint8_t*)0x7fff001fef29 = t321;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t322;
    *(uint8_t*)0x7fff001fef3e = t323;
    *(uint8_t*)0x7fff001fef3d = t324;
    *(uint8_t*)0x7fff001fef3c = t325;
    *(uint8_t*)0x7fff001fef3b = t326;
    *(uint8_t*)0x7fff001fef3a = t327;
    *(uint8_t*)0x7fff001fef39 = t328;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t329;
    *(uint8_t*)0x7fff001fef46 = t330;
    *(uint8_t*)0x7fff001fef45 = t331;
    *(uint8_t*)0x7fff001fef44 = t332;
    *(uint8_t*)0x7fff001fef43 = t333;
    *(uint8_t*)0x7fff001fef42 = t334;
    *(uint8_t*)0x7fff001fef41 = t335;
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
    *(uint8_t*)0x7fff001fef67 = t336;
    *(uint8_t*)0x7fff001fef66 = t337;
    *(uint8_t*)0x7fff001fef65 = t338;
    *(uint8_t*)0x7fff001fef64 = t339;
    *(uint8_t*)0x7fff001fef63 = t340;
    *(uint8_t*)0x7fff001fef62 = t341;
    *(uint8_t*)0x7fff001fef61 = t342;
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
    *(uint8_t*)0x7fff001fef97 = t343;
    *(uint8_t*)0x7fff001fef96 = t344;
    *(uint8_t*)0x7fff001fef95 = t345;
    *(uint8_t*)0x7fff001fef94 = t346;
    *(uint8_t*)0x7fff001fef93 = t347;
    *(uint8_t*)0x7fff001fef92 = t348;
    *(uint8_t*)0x7fff001fef91 = t349;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t350;
    *(uint8_t*)0x7fff001fef9e = t351;
    *(uint8_t*)0x7fff001fef9d = t352;
    *(uint8_t*)0x7fff001fef9c = t353;
    *(uint8_t*)0x7fff001fef9b = t354;
    *(uint8_t*)0x7fff001fef9a = t355;
    *(uint8_t*)0x7fff001fef99 = t356;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403dc86a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005d775: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005d786: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409a9189: push rbp
    *(uint8_t*)0x7fff001fee37 = t336;
    *(uint8_t*)0x7fff001fee36 = t337;
    *(uint8_t*)0x7fff001fee35 = t338;
    *(uint8_t*)0x7fff001fee34 = t339;
    *(uint8_t*)0x7fff001fee33 = t340;
    *(uint8_t*)0x7fff001fee32 = t341;
    *(uint8_t*)0x7fff001fee31 = t342;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409a91a7: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t364;
    *(uint8_t*)0x7fff001fecde = t365;
    *(uint8_t*)0x7fff001fecdd = t366;
    *(uint8_t*)0x7fff001fecdc = t367;
    *(uint8_t*)0x7fff001fecdb = t368;
    *(uint8_t*)0x7fff001fecda = t369;
    *(uint8_t*)0x7fff001fecd9 = t370;
    *(uint64_t*)0x7fff001fecd8 = v2796;

    // 0x1409a91c2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4024d740e62fa68;

    // 0x1409a91c8: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2828;

    // 0x1409a91d6: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf9fd369d95500877;

    // 0x1409a91e9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf9fd369d95500878;

    // 0x1409a91fb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x44d2c819ad942ea8;

    // 0x1409a9204: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2889;

    // 0x1409a9222: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x1409a92c2: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t371;
    *(uint8_t*)0x7fff001fedce = t372;
    *(uint8_t*)0x7fff001fedcd = t373;
    *(uint8_t*)0x7fff001fedcc = t374;
    *(uint8_t*)0x7fff001fedcb = t375;
    *(uint8_t*)0x7fff001fedca = t376;
    *(uint8_t*)0x7fff001fedc9 = t377;
    *(uint64_t*)0x7fff001fedc8 = v2972;

    // 0x1409a92f5: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t378;
    *(uint8_t*)0x7fff001fee1e = t379;
    *(uint8_t*)0x7fff001fee1d = t380;
    *(uint8_t*)0x7fff001fee1c = t381;
    *(uint8_t*)0x7fff001fee1b = t382;
    *(uint8_t*)0x7fff001fee1a = t383;
    *(uint8_t*)0x7fff001fee19 = t384;
    *(uint64_t*)0x7fff001fee18 = v3033;

    // 0x1409a9357: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3289;

    // 0x1409a9366: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3316;

    // 0x1409a93b2: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3360;

    // 0x1409a93c6: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3381;

    // 0x1409a93dd: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3402;

    // 0x1409a93f1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3425;

    // 0x1409a942d: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3485;

    // 0x1409a943f: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3502;

    // 0x1409a9457: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0xb6;
    *(uint8_t*)0x7fff001fece6 = 0xd5;
    *(uint8_t*)0x7fff001fece5 = 0x8c;
    *(uint8_t*)0x7fff001fece4 = 0xd3;
    *(uint8_t*)0x7fff001fece3 = 0x6;
    *(uint8_t*)0x7fff001fece2 = 0x22;
    *(uint8_t*)0x7fff001fece1 = 0x60;
    *(uint64_t*)0x7fff001fece0 = v3523;

    // 0x1409a946e: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xc;
    *(uint8_t*)0x7fff001fecf6 = 0x8a;
    *(uint8_t*)0x7fff001fecf5 = 0x58;
    *(uint8_t*)0x7fff001fecf4 = 0x7c;
    *(uint8_t*)0x7fff001fecf3 = 0xd5;
    *(uint8_t*)0x7fff001fecf2 = 0xe1;
    *(uint8_t*)0x7fff001fecf1 = 0x9b;
    *(uint64_t*)0x7fff001fecf0 = v3550;

    // 0x1409a947c: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3569;

    // 0x1409a9483: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1409a948e: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x6b;
    *(uint8_t*)0x7fff001fedbe = 0x3b;
    *(uint8_t*)0x7fff001fedbd = 0x12;
    *(uint8_t*)0x7fff001fedbc = 0xa1;
    *(uint8_t*)0x7fff001fedbb = 0xa4;
    *(uint8_t*)0x7fff001fedba = 0xe3;
    *(uint8_t*)0x7fff001fedb9 = 0x6c;
    *(uint64_t*)0x7fff001fedb8 = v3601;

    // 0x1409a9496: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t385;
    *(uint8_t*)0x7fff001fee16 = t386;
    *(uint8_t*)0x7fff001fee15 = t387;
    *(uint8_t*)0x7fff001fee14 = t388;
    *(uint8_t*)0x7fff001fee13 = t389;
    *(uint8_t*)0x7fff001fee12 = t390;
    *(uint8_t*)0x7fff001fee11 = t391;
    *(uint64_t*)0x7fff001fee10 = v3614;

    // 0x1409a949e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t392;
    *(uint8_t*)0x7fff001fed5e = t393;
    *(uint8_t*)0x7fff001fed5d = t394;
    *(uint8_t*)0x7fff001fed5c = t395;
    *(uint8_t*)0x7fff001fed5b = t396;
    *(uint8_t*)0x7fff001fed5a = t397;
    *(uint8_t*)0x7fff001fed59 = t398;
    *(uint64_t*)0x7fff001fed58 = v3627;

    // 0x1409a94a9: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t399;
    *(uint8_t*)0x7fff001fedee = t400;
    *(uint8_t*)0x7fff001feded = t401;
    *(uint8_t*)0x7fff001fedec = t402;
    *(uint8_t*)0x7fff001fedeb = t403;
    *(uint8_t*)0x7fff001fedea = t404;
    *(uint8_t*)0x7fff001fede9 = t405;
    *(uint64_t*)0x7fff001fede8 = v3640;

    // 0x1409a94b4: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t406;
    *(uint8_t*)0x7fff001fed9e = t407;
    *(uint8_t*)0x7fff001fed9d = t408;
    *(uint8_t*)0x7fff001fed9c = t409;
    *(uint8_t*)0x7fff001fed9b = t410;
    *(uint8_t*)0x7fff001fed9a = t411;
    *(uint8_t*)0x7fff001fed99 = t412;
    *(uint64_t*)0x7fff001fed98 = v3653;

    // 0x1409a94c2: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3666;

    // 0x1409a94d0: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3679;

    // 0x1409a94de: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t413;
    *(uint8_t*)0x7fff001fed26 = t414;
    *(uint8_t*)0x7fff001fed25 = t415;
    *(uint8_t*)0x7fff001fed24 = t416;
    *(uint8_t*)0x7fff001fed23 = t417;
    *(uint8_t*)0x7fff001fed22 = t418;
    *(uint8_t*)0x7fff001fed21 = t419;
    *(uint64_t*)0x7fff001fed20 = v3692;

    // 0x1409a94ec: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t420;
    *(uint8_t*)0x7fff001fed1e = t421;
    *(uint8_t*)0x7fff001fed1d = t422;
    *(uint8_t*)0x7fff001fed1c = t423;
    *(uint8_t*)0x7fff001fed1b = t424;
    *(uint8_t*)0x7fff001fed1a = t425;
    *(uint8_t*)0x7fff001fed19 = t426;
    *(uint64_t*)0x7fff001fed18 = v3705;

    // 0x1409a94fa: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t427;
    *(uint8_t*)0x7fff001fed16 = t428;
    *(uint8_t*)0x7fff001fed15 = t429;
    *(uint8_t*)0x7fff001fed14 = t430;
    *(uint8_t*)0x7fff001fed13 = t431;
    *(uint8_t*)0x7fff001fed12 = t432;
    *(uint8_t*)0x7fff001fed11 = t433;
    *(uint64_t*)0x7fff001fed10 = v3718;

    // 0x1409a9508: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t434;
    *(uint8_t*)0x7fff001fedd6 = t435;
    *(uint8_t*)0x7fff001fedd5 = t436;
    *(uint8_t*)0x7fff001fedd4 = t437;
    *(uint8_t*)0x7fff001fedd3 = t438;
    *(uint8_t*)0x7fff001fedd2 = t439;
    *(uint8_t*)0x7fff001fedd1 = t440;
    *(uint64_t*)0x7fff001fedd0 = v3731;

    // 0x1409a9513: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3744;

    // 0x1409a9521: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3757;

    // 0x1409a952f: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t441;
    *(uint8_t*)0x7fff001fecd6 = t442;
    *(uint8_t*)0x7fff001fecd5 = t443;
    *(uint8_t*)0x7fff001fecd4 = t444;
    *(uint8_t*)0x7fff001fecd3 = t445;
    *(uint8_t*)0x7fff001fecd2 = t446;
    *(uint8_t*)0x7fff001fecd1 = t447;
    *(uint64_t*)0x7fff001fecd0 = v3770;

    // 0x1409a953d: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3783;

    // 0x1409a95ac: movdqu xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0xc;
    *(uint8_t*)0x7fff001feca6 = 0x8a;
    *(uint8_t*)0x7fff001feca5 = 0x58;
    *(uint8_t*)0x7fff001feca4 = 0x7c;
    *(uint128_t*)0x7fff001feca0 = 0xc8a587cd5e19b3e;

    // 0x1409a960a: mov word ptr [rdi + rsi], ax
    *(uint16_t*)0x7fff001feca0 = 0x5cbe;

    // 0x1409a963c: mov dword ptr [rdi + rsi], eax
    *(uint8_t*)0x7fff001feca3 = 0xc9;
    *(uint8_t*)0x7fff001feca2 = 0xdd;
    *(uint8_t*)0x7fff001feca1 = 0x5a;
    *(uint32_t*)0x7fff001feca0 = 0xc9dd5ac2;

    // 0x1409a97c8: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x99;
    *(uint8_t*)0x7fff001fed36 = 0xd3;
    *(uint8_t*)0x7fff001fed35 = 0x6f;
    *(uint8_t*)0x7fff001fed34 = 0x46;
    *(uint8_t*)0x7fff001fed33 = 0x6f;
    *(uint8_t*)0x7fff001fed32 = 0x3d;
    *(uint8_t*)0x7fff001fed31 = 0xa2;
    *(uint64_t*)0x7fff001fed30 = v4552;

    // 0x1409a97f1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4603;

    // 0x1409a9802: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4454;

    // 0x1409a983f: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4701;

    // 0x1409a988c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x785e3bbe587c7b3b;

    // 0x1409a9893: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4812;

    // 0x1409a98cf: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4871;

    // 0x1409a999f: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5118;

    // 0x1409a99c8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xc;
    *(uint8_t*)0x7fff001fed96 = 0x8a;
    *(uint8_t*)0x7fff001fed95 = 0x58;
    *(uint8_t*)0x7fff001fed94 = 0x7c;
    *(uint8_t*)0x7fff001fed93 = 0xc9;
    *(uint8_t*)0x7fff001fed92 = 0xdd;
    *(uint8_t*)0x7fff001fed91 = 0x5a;
    *(uint64_t*)0x7fff001fed90 = v5166;

    // 0x1409a9a02: mov qword ptr [rcx + r14], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4431;

    // 0x1409a9a06: and r11d, r13d
    *(bytes<0>*)<sym> = t448;

    // 0x1409a9a13: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t449;
    *(uint8_t*)0x7fff001fed6e = t450;
    *(uint8_t*)0x7fff001fed6d = t451;
    *(uint8_t*)0x7fff001fed6c = t452;
    *(uint8_t*)0x7fff001fed6b = t453;
    *(uint8_t*)0x7fff001fed6a = t454;
    *(uint8_t*)0x7fff001fed69 = t455;
    *(uint64_t*)0x7fff001fed68 = v5253;

    // 0x1409a9b3e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5595;

    // 0x1409a9b51: and eax, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x1409a9b57: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t457;
    *(uint8_t*)0x7fff001fedfe = t458;
    *(uint8_t*)0x7fff001fedfd = t459;
    *(uint8_t*)0x7fff001fedfc = t460;
    *(uint8_t*)0x7fff001fedfb = t461;
    *(uint8_t*)0x7fff001fedfa = t462;
    *(uint8_t*)0x7fff001fedf9 = t463;
    *(uint64_t*)0x7fff001fedf8 = v5624;

    // 0x1409a9b8a: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t464;
    *(uint8_t*)0x7fff001fed8e = t465;
    *(uint8_t*)0x7fff001fed8d = t466;
    *(uint8_t*)0x7fff001fed8c = t467;
    *(uint8_t*)0x7fff001fed8b = t468;
    *(uint8_t*)0x7fff001fed8a = t469;
    *(uint8_t*)0x7fff001fed89 = t470;
    *(uint64_t*)0x7fff001fed88 = v5695;

    // 0x1409a9bd8: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t471;
    *(uint8_t*)0x7fff001fee1e = t472;
    *(uint8_t*)0x7fff001fee1d = t473;
    *(uint8_t*)0x7fff001fee1c = t474;
    *(uint8_t*)0x7fff001fee1b = t475;
    *(uint8_t*)0x7fff001fee1a = t476;
    *(uint8_t*)0x7fff001fee19 = t477;
    *(uint64_t*)0x7fff001fee18 = v5792;

    // 0x1409a9bf3: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0xe7;
    *(uint8_t*)0x7fff001fedb6 = 0x62;
    *(uint8_t*)0x7fff001fedb5 = 0xf9;
    *(uint8_t*)0x7fff001fedb4 = 0x60;
    *(uint8_t*)0x7fff001fedb3 = 0xc1;
    *(uint8_t*)0x7fff001fedb2 = 0xce;
    *(uint8_t*)0x7fff001fedb1 = 0x84;
    *(uint64_t*)0x7fff001fedb0 = v2809;

    // 0x1409a9bfd: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5868;

    // 0x1409a9c41: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
    *(uint64_t*)0x7fff001fee20 = v5945;

    // 0x1409a9cae: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t485;
    *(uint8_t*)0x7fff001fedae = t486;
    *(uint8_t*)0x7fff001fedad = t487;
    *(uint8_t*)0x7fff001fedac = t488;
    *(uint8_t*)0x7fff001fedab = t489;
    *(uint8_t*)0x7fff001fedaa = t490;
    *(uint8_t*)0x7fff001feda9 = t491;
    *(uint64_t*)0x7fff001feda8 = v5303;

    // 0x1409a9cbf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t492;
    *(uint8_t*)0x7fff001feda6 = t493;
    *(uint8_t*)0x7fff001feda5 = t494;
    *(uint8_t*)0x7fff001feda4 = t495;
    *(uint8_t*)0x7fff001feda3 = t496;
    *(uint8_t*)0x7fff001feda2 = t497;
    *(uint8_t*)0x7fff001feda1 = t498;
    *(uint64_t*)0x7fff001feda0 = v6082;

    // 0x1409a9ce2: and r10d, 0x5bcd8e
    *(bytes<0>*)<sym> = t499;

    // 0x1409a9cef: cmp rdi, r9
    *(bytes<0>*)<sym> = t500;

    // 0x1409a9cf5: or ecx, r10d
    *(bytes<0>*)<sym> = t501;

    // 0x1409a9cf8: cmp edx, 0x2d32cc89
    *(bytes<0>*)<sym> = t502;

    // 0x1409a9cfe: adc eax, 0
    *(bytes<0>*)<sym> = t503;

    // 0x1409a9d01: sub eax, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x1409a9d03: add eax, 0x22de6c7
    *(bytes<0>*)<sym> = t505;

    // 0x1409a9d27: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6256;

    // 0x1409a9d56: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t506;
    *(uint8_t*)0x7fff001fee46 = t507;
    *(uint8_t*)0x7fff001fee45 = t508;
    *(uint8_t*)0x7fff001fee44 = t509;
    *(uint8_t*)0x7fff001fee43 = t510;
    *(uint8_t*)0x7fff001fee42 = t511;
    *(uint8_t*)0x7fff001fee41 = t512;
    *(uint64_t*)0x7fff001fee40 = v6339;

    // 0x1409a9d59: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t513;
    *(uint8_t*)0x7fff001fee4e = t514;
    *(uint8_t*)0x7fff001fee4d = t515;
    *(uint8_t*)0x7fff001fee4c = t516;
    *(uint8_t*)0x7fff001fee4b = t517;
    *(uint8_t*)0x7fff001fee4a = t518;
    *(uint8_t*)0x7fff001fee49 = t519;
    *(uint64_t*)0x7fff001fee48 = v6329;

    // 0x1409a9de8: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t520;
    *(uint8_t*)0x7fff001fee76 = t521;
    *(uint8_t*)0x7fff001fee75 = t522;
    *(uint8_t*)0x7fff001fee74 = t523;
    *(uint8_t*)0x7fff001fee73 = t524;
    *(uint8_t*)0x7fff001fee72 = t525;
    *(uint8_t*)0x7fff001fee71 = t526;
    *(uint64_t*)0x7fff001fee70 = v6516;

    // 0x1409a9e12: mov qword ptr [r14 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6558;

    // 0x1409a9e4f: or r12d, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x1409a9e52: cmp r8, r9
    *(bytes<0>*)<sym> = t528;

    // 0x1409a9e55: adc edi, r11d
    *(bytes<0>*)<sym> = t529;

    // 0x1409a9e5b: cmp r8, rdx
    *(bytes<0>*)<sym> = v6613;

    // 0x1409a9e5e: sbb edi, r12d
    *(bytes<0>*)<sym> = t530;

    // 0x1409a9e61: mov qword ptr [r14 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v6545;

    // 0x1409a9ec2: mov qword ptr [r14 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t531;
    *(uint8_t*)0x7fff001fef2e = t532;
    *(uint8_t*)0x7fff001fef2d = t533;
    *(uint8_t*)0x7fff001fef2c = t534;
    *(uint8_t*)0x7fff001fef2b = t535;
    *(uint8_t*)0x7fff001fef2a = t536;
    *(uint8_t*)0x7fff001fef29 = t537;
    *(uint64_t*)0x7fff001fef28 = v6792;

    // 0x1409a9f49: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6924;

    // 0x1409a9f6f: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t538;
    *(uint8_t*)0x7fff001fef3e = t539;
    *(uint8_t*)0x7fff001fef3d = t540;
    *(uint8_t*)0x7fff001fef3c = t541;
    *(uint8_t*)0x7fff001fef3b = t542;
    *(uint8_t*)0x7fff001fef3a = t543;
    *(uint8_t*)0x7fff001fef39 = t544;
    *(uint64_t*)0x7fff001fef38 = v6961;

    // 0x1409a9fc8: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t545;
    *(uint8_t*)0x7fff001fef46 = t546;
    *(uint8_t*)0x7fff001fef45 = t547;
    *(uint8_t*)0x7fff001fef44 = t548;
    *(uint8_t*)0x7fff001fef43 = t549;
    *(uint8_t*)0x7fff001fef42 = t550;
    *(uint8_t*)0x7fff001fef41 = t551;
    *(uint64_t*)0x7fff001fef40 = v7085;

    // 0x1409aa076: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
    *(uint64_t*)0x7fff001fef60 = v7215;

    // 0x1409aa093: mov qword ptr [r14 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7290;

    // 0x1409aa09a: mov qword ptr [r14 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7282;

    // 0x1409aa102: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t559;
    *(uint8_t*)0x7fff001fefb6 = t560;
    *(uint8_t*)0x7fff001fefb5 = t561;
    *(uint8_t*)0x7fff001fefb4 = t562;
    *(uint8_t*)0x7fff001fefb3 = t563;
    *(uint8_t*)0x7fff001fefb2 = t564;
    *(uint8_t*)0x7fff001fefb1 = t565;
    *(uint64_t*)0x7fff001fefb0 = v7443;

    // 0x1409aa12f: mov qword ptr [r14 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7485;

    // 0x1409aa136: mov qword ptr [r14 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7472;

    // 0x1409aa1eb: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v7691;

    // 0x140468402: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x140468407;

    // 0x14046840f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x140468413;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t573;
    *(uint8_t*)0x7fff001feff6 = t574;
    *(uint8_t*)0x7fff001feff5 = t575;
    *(uint8_t*)0x7fff001feff4 = t576;
    *(uint8_t*)0x7fff001feff3 = t577;
    *(uint8_t*)0x7fff001feff2 = t578;
    *(uint8_t*)0x7fff001feff1 = t579;
    *(uint64_t*)0x7fff001feff0 = v7962;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t580;
    *(uint8_t*)0x7fff001fefee = t581;
    *(uint8_t*)0x7fff001fefed = t582;
    *(uint8_t*)0x7fff001fefec = t583;
    *(uint8_t*)0x7fff001fefeb = t584;
    *(uint8_t*)0x7fff001fefea = t585;
    *(uint8_t*)0x7fff001fefe9 = t586;
    *(uint64_t*)0x7fff001fefe8 = v7992;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xd77234269eafc40: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t587;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t587;

    // 0xd77234269eafc42: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t588;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t588;

    // 0xd77234269eafc44: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t589;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t589;

    // 0xd77234269eafc46: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t590;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t590;

    // 0xd77234269eafc48: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t591;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t591;

    // 0xd77234269eafc4a: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t592;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t592;

    // 0xd77234269eafc4c: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t593;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t593;

    // 0xd77234269eafc4e: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t594;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t594;

    // 0xd77234269eafc50: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t595;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t595;

    // 0xd77234269eafc52: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t596;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t596;

    // 0xd77234269eafc54: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t597;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t597;

    // 0xd77234269eafc56: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t598;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t598;

    // 0xd77234269eafc58: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t599;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t599;

    // 0xd77234269eafc5a: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t600;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t600;

    // 0xd77234269eafc5c: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t601;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t601;

    // 0xd77234269eafc5e: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t602;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t602;

    // 0xd77234269eafc60: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t603;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t603;

    // 0xd77234269eafc62: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t604;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t604;

    // 0xd77234269eafc64: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t605;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t605;

    // 0xd77234269eafc66: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t606;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t606;

    // 0xd77234269eafc68: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t607;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t607;

    // 0xd77234269eafc6a: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t608;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t608;

    // 0xd77234269eafc6c: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t609;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t609;

    // 0xd77234269eafc6e: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t610;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t610;

    // 0xd77234269eafc70: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t611;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t611;

    // 0xd77234269eafc72: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t612;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t612;

    // 0xd77234269eafc74: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t613;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t613;

    // 0xd77234269eafc76: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t614;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t614;

    // 0xd77234269eafc78: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t615;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t615;

    // 0xd77234269eafc7a: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t616;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t616;

    // 0xd77234269eafc7c: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t617;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t617;

    // 0xd77234269eafc7e: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t618;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t618;

    // 0xd77234269eafc80: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t619;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t619;

    // 0xd77234269eafc82: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t620;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t620;

    // 0xd77234269eafc84: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t621;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t621;

    // 0xd77234269eafc86: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t622;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t622;

    // 0xd77234269eafc88: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t623;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t623;

    // 0xd77234269eafc8a: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t624;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t624;

    // 0xd77234269eafc8c: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t625;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t625;

    // 0xd77234269eafc8e: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t626;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t626;

    // 0xd77234269eafc90: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t627;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t627;

    // 0xd77234269eafc92: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t628;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t628;

    // 0xd77234269eafc94: add byte ptr [rax], al
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t629;
    *(uint8_t*)0xb4c3bc1bdf8c79a0 = t629;
```
