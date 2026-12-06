# Devirtualized pseudocode — chain driver_1403f913e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f913e` |
| seed | `0xfa37edd14148fed9` |
| insns_emulated | `3783` |
| expected_insns | `1126` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6d775dfda8a65fc2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1098 |
| raw mem_writes | 6416 |
| stmts after lifting | 2496 |
| constant-only writes before fold | 1294 |
| constant-only writes after fold  | 1294 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 689 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x10
   rdx = 0x7fff001fefc0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef78
   rip = 0x6d775dfda8a65fc4
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2887)
    t2 = zext<?>(v2890)
    t3 = zext<?>(v2898)
    t4 = zext<?>(v2901)
    t5 = (v2909 >> 0x1f)
    t6 = zext<?>(v2929)
    t7 = zext<?>(v2932)
    t8 = zext<?>(v2948)
    t9 = zext<?>(v2957)
   t10 = (v2949 << 0x1f)
   t11 = (v2902 | v2965)
   t12 = (v2979 >> 0x3e)
   t13 = concat(extract<63:8>(v2981), (extract<7:0>(v2981) + zext<?>(v2990)))
   t14 = zext<?>(v3005)
   t15 = (v3006 << 0x3e)
   t16 = (v3015 & v2972)
   t17 = (v3017 | v3008)
   t18 = (v3031 - v3024)
   t19 = (v3305 - v3024)
   t20 = (v3307 + v3298)
   t21 = (v3315 - v3043)
   t22 = (v3331 + v3323)
   t23 = (v3043 + v3024)
   t24 = (v3345 + v3341)
   t25 = (v3033 - v3043)
   t26 = (v3376 - v3341)
   t27 = (v3723 - v3716)
   t28 = (v3733 + v3725)
   t29 = (v3776 + v3745)
   t30 = (v4582 ^ v4578)
   t31 = (v4584 * v4578)
   t32 = (v4595 >> 0x3c)
   t33 = (v4604 >> 0x20)
   t34 = (v4606 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
   t35 = (v4613 ^ v4591)
   t36 = (v4643 * v4578)
   t37 = (v4656 ^ v4654)
   t38 = (v4660 * v4654)
   t39 = (v4671 >> 0x3c)
   t40 = (v4680 >> 0x20)
   t41 = (v4682 >> (zext<64>(extract<7:0>(v4673)) & 0x3f))
   t42 = (v4580 ^ v4696)
   t43 = (v4698 * v4696)
   t44 = (v4709 >> 0x3c)
   t45 = (v4718 >> 0x20)
   t46 = (v4720 >> (zext<64>(extract<7:0>(v4711)) & 0x3f))
   t47 = (v4689 ^ v4667)
   t48 = (v4734 * v4654)
   t49 = (v4727 ^ v4705)
   t50 = (v4745 * v4696)
   t51 = (v4741 ^ v4650)
   t52 = (v4774 + v4756)
   t53 = (v4752 ^ v4650)
   t54 = (v4791 ^ v4784)
   t55 = concat(0x0, ((v4805 == 0) ? 0x1 : 0x0))
   t56 = (v4822 ^ v4820)
   t57 = (v4824 * v4820)
   t58 = (v4835 >> 0x3c)
   t59 = (v4844 >> 0x20)
   t60 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t61 = (v4853 ^ v4831)
   t62 = (v4860 * v4820)
   t63 = (v4867 ^ v4650)
   t64 = (v4878 ^ v4871)
   t65 = concat(0x0, ((v4892 == 0) ? 0x1 : 0x0))
   t66 = (v4887 | v4800)
   t67 = concat(0x0, ((v4919 == 1) ? 0x1 : 0x0))
   t68 = (v4925 ^ v4923)
   t69 = (v4927 * v4923)
   t70 = (v4938 >> 0x3c)
   t71 = (v4947 >> 0x20)
   t72 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t73 = (v4956 ^ v4934)
   t74 = (v4963 * v4923)
   t75 = (v4970 ^ v4650)
   t76 = concat(0x0, ((v5003 == 0) ? 0x1 : 0x0))
   t77 = concat(0x0, ((v5003 == 1) ? 0x1 : 0x0))
   t78 = (v5026 ^ v5022)
   t79 = (v5028 * v5022)
   t80 = (v5039 >> 0x3c)
   t81 = (v5048 >> 0x20)
   t82 = (v5050 >> (zext<64>(extract<7:0>(v5041)) & 0x3f))
   t83 = zext<?>(v5064)
   t84 = (v5057 ^ v5035)
   t85 = (v5085 * v5022)
   t86 = (v5098 ^ v5096)
   t87 = (v5100 * v5096)
   t88 = (v5111 >> 0x3c)
   t89 = (v5120 >> 0x20)
   t90 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t91 = (v5129 ^ v5107)
   t92 = (v5136 * v5096)
   t93 = (v5143 ^ v5092)
   t94 = (v5156 ^ v5154)
   t95 = (v5160 * v5154)
   t96 = (v5171 >> 0x3c)
   t97 = (v5180 >> 0x20)
   t98 = (v5182 >> (zext<64>(extract<7:0>(v5173)) & 0x3f))
   t99 = (v5196 ^ v5147)
  t100 = (v5189 ^ v5167)
  t101 = (v5205 * v5154)
  t102 = (v5212 ^ v5092)
  t103 = (v5223 ^ v5216)
  t104 = (v4776 * v5072)
  t105 = (v5247 - v5232)
  t106 = (v5225 | v5198)
  t107 = concat(0x0, ((v5279 == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, (((v5279 == 1) ? 0x1 : 0x0) & 0x1))
  t109 = (v5292 ^ v5290)
  t110 = (v5294 * v5290)
  t111 = (v5305 >> 0x3c)
  t112 = (v5314 >> 0x20)
  t113 = (v5316 >> (zext<64>(extract<7:0>(v5307)) & 0x3f))
  t114 = (v5323 ^ v5301)
  t115 = (v5330 * v5290)
  t116 = (v5337 ^ v5092)
  t117 = concat(0x0, ((v5363 == 1) ? 0x1 : 0x0))
  t118 = (v5371 ^ v5369)
  t119 = (v5373 * v5369)
  t120 = (v5384 >> 0x3c)
  t121 = (v5393 >> 0x20)
  t122 = (v5395 >> (zext<64>(extract<7:0>(v5386)) & 0x3f))
  t123 = zext<?>(v5410)
  t124 = zext<?>(v5413)
  t125 = (v5402 ^ v5380)
  t126 = (v5432 * v5369)
  t127 = (v5439 ^ v5092)
  t128 = (v5270 + v5232)
  t129 = (v5469 - v5461)
  t130 = (v5479 + v5471)
  t131 = (v5481 * v5414)
  t132 = (v5489 + v5461)
  t133 = (v5822 - v5501)
  t134 = (v5959 - v5501)
  t135 = (v5961 - v5845)
  t136 = (v6021 + v5971)
  t137 = (v6204 + v5969)
  t138 = (v6214 - v6206)
  t139 = (v6412 - v5969)
  t140 = (v6414 - v5845)
  t141 = (v6430 - v6237)
  t142 = (v6446 + v6438)
  t143 = (v6206 + v3078)
  t144 = (v6456 + v6237)
  t145 = (v6472 + v6464)
  t146 = (v6525 - v6527)
  t147 = (v6529 + v6518)
  t148 = (v6545 + v6537)
  t149 = (v6555 | v5257)
  t150 = (v6547 * v6557)
  t151 = (v6575 + v6527)
  t152 = zext<?>(v6589)
  t153 = zext<?>(v6592)
  t154 = (v6593 + v6593)
  t155 = (v6608 + v6587)
  t156 = (v6610 - v6600)
  t157 = (v6630 & v6628)
  t158 = (v6618 & v6628)
  t159 = (v6646 >> 0x21)
  t160 = (v6587 >> 0x20)
  t161 = zext<?>(v6662)
  t162 = zext<?>(v6678)
  t163 = (v6620 & v6628)
  t164 = zext<?>(v6702)
  t165 = zext<?>(v6711)
  t166 = (v6712 << 0x21)
  t167 = (v6720 | v6687)
  t168 = (v6923 * v6727)
  t169 = (v6929 - v6579)
  t170 = (v6925 - v6579)
  t171 = (v6943 - v6939)
  t172 = (v6579 + v6939)
  t173 = -(v6579)
  t174 = (v7128 + v7120)
  t175 = (v7136 - v6939)
  t176 = (v7162 + v6965)
  t177 = (v7185 - v7187)
  t178 = (v7189 + v7176)
  t179 = (v7205 + v7197)
  t180 = (v7215 + v7187)
  t181 = (v7249 | v7287)
  t182 = (v7289 | v7269)
  t183 = (v7310 * v7303)
  t184 = (v7316 + v7312)
  t185 = (v7318 * v3119)
  t186 = (v7330 - v7340)
  t187 = (v7350 + v7340)
  t188 = concat(extract<63:8>(v7269), 0xc)
  t189 = concat(extract<63:8>(v7354), 0x1)
  t190 = zext<?>(v7461)
  t191 = concat(extract<63:8>(v7462), 0x0)
  t192 = -(v7509)
  t193 = (v7521 + v7509)
  t194 = (v7596 * v6557)
  t195 = (v7619 + v4756)
  t196 = (v7621 * v7287)
  t197 = (v7635 - v7631)
  t198 = (v7645 + v7637)
  t199 = (v7647 * v7655)
  t200 = (v7657 + v7631)
  t201 = (v7669 - v7661)
  t202 = (v7679 + v7671)
  t203 = (v7689 * v7629)
  t204 = (v7697 + v7691)
  t205 = (v7691 - v7707)
  t206 = (v7730 + v7722)
  t207 = (v7732 * v7655)
  t208 = (v7722 - v7740)
  t209 = (v7769 + v7761)
  t210 = (v7761 - v7781)
  t211 = (v7793 + v7785)
  t212 = (v7822 - v7830)
  t213 = -(v7830)
  t214 = (v7855 + v7840)
  t215 = (v7871 - v7840)
  t216 = (v7895 + v7879)
  t217 = (v7928 + v7920)
  t218 = (v7993 | v5005)
  t219 = (v8002 | v7995)
  t220 = (v8004 | v7249)
  t221 = (v8011 | v8018)
  t222 = (v8034 * v8027)
  t223 = (v8042 + v8036)
  t224 = (v8067 * v7303)
  t225 = (v8073 + v8069)
  t226 = (v8075 * v3223)
  t227 = (v8098 * v8040)
  t228 = (v8104 + v8100)
  t229 = (v8106 * v3236)
  t230 = (v8129 * v7695)
  t231 = (v8137 * v8139)
  t232 = (v8131 * v8139)
  t233 = (v8149 * v8145)
  t234 = (v8151 + v8141)
  t235 = (v8163 * v8145)
  t236 = (v8018 | v7231)
  t237 = (v8178 * v8139)
  t238 = (v8180 + v8165)
  t239 = (v8169 * v8184)
  t240 = (v8139 * v8176)
  t241 = (v8209 + v8196)
  t242 = (v8217 + v8165)
  t243 = (v8155 + v8192)
  t244 = (v8225 - v8192)
  t245 = (v8249 + v8241)
  t246 = (v8259 + v8233)
  t247 = (v8284 - v7661)
  t248 = (v8304 + v8302)
  t249 = (v7661 + v3078)
  t250 = (v8330 + v8322)
  t251 = (v7920 - v7940)
  t252 = (v8373 + v8365)
  t253 = (v8133 + v3145)
  t254 = (v8387 + v7707)
  t255 = (v8395 + v7740)
  t256 = (v8403 + v7781)
  t257 = (v8419 + v7940)
  t258 = (v8443 + v8435)
  t259 = (v8445 + v6497)
  t260 = (v8643 * v8641)
  t261 = (v8649 >> 0x20)
  t262 = (v8658 >> 0x3c)
  t263 = (v8651 >> (zext<64>(extract<7:0>(v8660)) & 0x3f))
  t264 = (v8667 ^ v8645)
  t265 = (v8674 * v8641)
  t266 = (v8681 ^ v8517)
  t267 = (v8737 * v8685)
  t268 = (v8743 ^ v8633)
  t269 = (v8745 ^ v8739)
  t270 = (v8779 * v8685)
  t271 = (v8785 - v8781)
  t272 = extract<63:56>(v2048)
  t273 = extract<55:48>(v2048)
  t274 = extract<47:40>(v2048)
  t275 = extract<39:32>(v2048)
  t276 = extract<31:24>(v2048)
  t277 = extract<23:16>(v2048)
  t278 = extract<15:8>(v2048)
  t279 = extract<63:56>(v2050)
  t280 = extract<55:48>(v2050)
  t281 = extract<47:40>(v2050)
  t282 = extract<39:32>(v2050)
  t283 = extract<31:24>(v2050)
  t284 = extract<23:16>(v2050)
  t285 = extract<15:8>(v2050)
  t286 = extract<63:56>(v2054)
  t287 = extract<55:48>(v2054)
  t288 = extract<47:40>(v2054)
  t289 = extract<39:32>(v2054)
  t290 = extract<31:24>(v2054)
  t291 = extract<23:16>(v2054)
  t292 = extract<15:8>(v2054)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2056)
  t301 = extract<55:48>(v2056)
  t302 = extract<47:40>(v2056)
  t303 = extract<39:32>(v2056)
  t304 = extract<31:24>(v2056)
  t305 = extract<23:16>(v2056)
  t306 = extract<15:8>(v2056)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2053)
  t315 = extract<55:48>(v2053)
  t316 = extract<47:40>(v2053)
  t317 = extract<39:32>(v2053)
  t318 = extract<31:24>(v2053)
  t319 = extract<23:16>(v2053)
  t320 = extract<15:8>(v2053)
  t321 = extract<63:56>(v2055)
  t322 = extract<55:48>(v2055)
  t323 = extract<47:40>(v2055)
  t324 = extract<39:32>(v2055)
  t325 = extract<31:24>(v2055)
  t326 = extract<23:16>(v2055)
  t327 = extract<15:8>(v2055)
  t328 = extract<63:56>(v2057)
  t329 = extract<55:48>(v2057)
  t330 = extract<47:40>(v2057)
  t331 = extract<39:32>(v2057)
  t332 = extract<31:24>(v2057)
  t333 = extract<23:16>(v2057)
  t334 = extract<15:8>(v2057)
  t335 = extract<63:56>(v2403)
  t336 = extract<55:48>(v2403)
  t337 = extract<47:40>(v2403)
  t338 = extract<39:32>(v2403)
  t339 = extract<31:24>(v2403)
  t340 = extract<23:16>(v2403)
  t341 = extract<15:8>(v2403)
  t342 = extract<63:56>(v2059)
  t343 = extract<55:48>(v2059)
  t344 = extract<47:40>(v2059)
  t345 = extract<39:32>(v2059)
  t346 = extract<31:24>(v2059)
  t347 = extract<23:16>(v2059)
  t348 = extract<15:8>(v2059)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<31:0>(v2794)
  t357 = (v2887 & 0x7fffffff)
  t358 = extract<31:0>((0x1c + v2794))
  t359 = (v2898 & 0x7fffffff)
  t360 = extract<63:56>(v2794)
  t361 = extract<55:48>(v2794)
  t362 = extract<47:40>(v2794)
  t363 = extract<39:32>(v2794)
  t364 = extract<31:24>(v2794)
  t365 = extract<23:16>(v2794)
  t366 = extract<15:8>(v2794)
  t367 = extract<31:0>(v2922)
  t368 = (v2929 & 0x7fffffff)
  t369 = (v2901 - v2890)
  t370 = (extract<31:0>(v2922) + zext<?>(v2942))
  t371 = (0x7fffffff & v2948)
  t372 = (v2957 - v2932)
  t373 = (extract<7:0>(v2981) + zext<?>(v2990))
  t374 = zext<?>(v3004)
  t375 = extract<63:56>(v3093)
  t376 = extract<55:48>(v3093)
  t377 = extract<47:40>(v3093)
  t378 = extract<39:32>(v3093)
  t379 = extract<31:24>(v3093)
  t380 = extract<23:16>(v3093)
  t381 = extract<15:8>(v3093)
  t382 = extract<63:56>(v3119)
  t383 = extract<55:48>(v3119)
  t384 = extract<47:40>(v3119)
  t385 = extract<39:32>(v3119)
  t386 = extract<31:24>(v3119)
  t387 = extract<23:16>(v3119)
  t388 = extract<15:8>(v3119)
  t389 = extract<63:56>(v3132)
  t390 = extract<55:48>(v3132)
  t391 = extract<47:40>(v3132)
  t392 = extract<39:32>(v3132)
  t393 = extract<31:24>(v3132)
  t394 = extract<23:16>(v3132)
  t395 = extract<15:8>(v3132)
  t396 = extract<63:56>(v3158)
  t397 = extract<55:48>(v3158)
  t398 = extract<47:40>(v3158)
  t399 = extract<39:32>(v3158)
  t400 = extract<31:24>(v3158)
  t401 = extract<23:16>(v3158)
  t402 = extract<15:8>(v3158)
  t403 = extract<63:56>(v3184)
  t404 = extract<55:48>(v3184)
  t405 = extract<47:40>(v3184)
  t406 = extract<39:32>(v3184)
  t407 = extract<31:24>(v3184)
  t408 = extract<23:16>(v3184)
  t409 = extract<15:8>(v3184)
  t410 = extract<63:56>(v3197)
  t411 = extract<55:48>(v3197)
  t412 = extract<47:40>(v3197)
  t413 = extract<39:32>(v3197)
  t414 = extract<31:24>(v3197)
  t415 = extract<23:16>(v3197)
  t416 = extract<15:8>(v3197)
  t417 = extract<63:56>(v3223)
  t418 = extract<55:48>(v3223)
  t419 = extract<47:40>(v3223)
  t420 = extract<39:32>(v3223)
  t421 = extract<31:24>(v3223)
  t422 = extract<23:16>(v3223)
  t423 = extract<15:8>(v3223)
  t424 = extract<63:56>(v3236)
  t425 = extract<55:48>(v3236)
  t426 = extract<47:40>(v3236)
  t427 = extract<39:32>(v3236)
  t428 = extract<31:24>(v3236)
  t429 = extract<23:16>(v3236)
  t430 = extract<15:8>(v3236)
  t431 = extract<63:56>(v3249)
  t432 = extract<55:48>(v3249)
  t433 = extract<47:40>(v3249)
  t434 = extract<39:32>(v3249)
  t435 = extract<31:24>(v3249)
  t436 = extract<23:16>(v3249)
  t437 = extract<15:8>(v3249)
  t438 = extract<63:56>(v3780)
  t439 = extract<55:48>(v3780)
  t440 = extract<47:40>(v3780)
  t441 = extract<39:32>(v3780)
  t442 = extract<31:24>(v3780)
  t443 = extract<23:16>(v3780)
  t444 = extract<15:8>(v3780)
  t445 = extract<63:56>(v4756)
  t446 = extract<55:48>(v4756)
  t447 = extract<47:40>(v4756)
  t448 = extract<39:32>(v4756)
  t449 = extract<31:24>(v4756)
  t450 = extract<23:16>(v4756)
  t451 = extract<15:8>(v4756)
  t452 = (v4974 - v4981)
  t453 = (extract<31:0>(v5020) & extract<31:0>(v4921))
  t454 = extract<63:56>(v5065)
  t455 = extract<55:48>(v5065)
  t456 = extract<47:40>(v5065)
  t457 = extract<39:32>(v5065)
  t458 = extract<31:24>(v5064)
  t459 = extract<23:16>(v5064)
  t460 = extract<15:8>(v5064)
  t461 = (v5341 - v5348)
  t462 = (((v5279 == 1) ? 0x1 : 0x0) & 0x1)
  t463 = zext<?>(v5409)
  t464 = (extract<31:0>(v5367) & v5410)
  t465 = extract<63:56>(v5414)
  t466 = extract<55:48>(v5414)
  t467 = extract<47:40>(v5414)
  t468 = extract<39:32>(v5414)
  t469 = extract<31:24>(v5413)
  t470 = extract<23:16>(v5413)
  t471 = extract<15:8>(v5413)
  t472 = extract<63:56>(v5443)
  t473 = extract<55:48>(v5443)
  t474 = extract<47:40>(v5443)
  t475 = extract<39:32>(v5443)
  t476 = extract<31:24>(v5443)
  t477 = extract<23:16>(v5443)
  t478 = extract<15:8>(v5443)
  t479 = extract<63:56>(v6497)
  t480 = extract<55:48>(v6497)
  t481 = extract<47:40>(v6497)
  t482 = extract<39:32>(v6497)
  t483 = extract<31:24>(v6497)
  t484 = extract<23:16>(v6497)
  t485 = extract<15:8>(v6497)
  t486 = extract<63:56>(v6557)
  t487 = extract<55:48>(v6557)
  t488 = extract<47:40>(v6557)
  t489 = extract<39:32>(v6557)
  t490 = extract<31:24>(v6557)
  t491 = extract<23:16>(v6557)
  t492 = extract<15:8>(v6557)
  t493 = extract<31:0>(v6587)
  t494 = (v6589 & 0x3c73e0f9)
  t495 = (extract<31:0>(v6655) & 0x6d0484d1)
  t496 = (v6639 - v6632)
  t497 = (extract<31:0>(v6648) + zext<?>(v6672))
  t498 = (v6639 - v6687)
  t499 = (v6678 - (v6662 + zext<?>(v6696)))
  t500 = (v6702 + 0x36824268)
  t501 = extract<63:56>(v7269)
  t502 = extract<55:48>(v7269)
  t503 = extract<47:40>(v7269)
  t504 = extract<39:32>(v7269)
  t505 = extract<63:56>(v7391)
  t506 = extract<55:48>(v7391)
  t507 = extract<47:40>(v7391)
  t508 = extract<39:32>(v7391)
  t509 = extract<31:24>(v7391)
  t510 = extract<23:16>(v7391)
  t511 = extract<15:8>(v7391)
  t512 = extract<63:56>(v7166)
  t513 = extract<55:48>(v7166)
  t514 = extract<47:40>(v7166)
  t515 = extract<39:32>(v7166)
  t516 = extract<31:24>(v7166)
  t517 = extract<23:16>(v7166)
  t518 = extract<15:8>(v7166)
  t519 = extract<63:56>(v7219)
  t520 = extract<55:48>(v7219)
  t521 = extract<47:40>(v7219)
  t522 = extract<39:32>(v7219)
  t523 = extract<31:24>(v7219)
  t524 = extract<23:16>(v7219)
  t525 = extract<15:8>(v7219)
  t526 = extract<63:56>(v7326)
  t527 = extract<55:48>(v7326)
  t528 = extract<47:40>(v7326)
  t529 = extract<39:32>(v7326)
  t530 = extract<31:24>(v7326)
  t531 = extract<23:16>(v7326)
  t532 = extract<15:8>(v7326)
  t533 = extract<63:56>(v7354)
  t534 = extract<55:48>(v7354)
  t535 = extract<47:40>(v7354)
  t536 = extract<39:32>(v7354)
  t537 = extract<31:24>(v7354)
  t538 = extract<23:16>(v7354)
  t539 = extract<15:8>(v7354)
  t540 = extract<31:0>(v7375)
  t541 = extract<63:56>(v7527)
  t542 = extract<55:48>(v7527)
  t543 = extract<47:40>(v7527)
  t544 = extract<39:32>(v7527)
  t545 = extract<31:24>(v7527)
  t546 = extract<23:16>(v7527)
  t547 = extract<15:8>(v7527)
  t548 = extract<63:56>(v7604)
  t549 = extract<55:48>(v7604)
  t550 = extract<47:40>(v7604)
  t551 = extract<39:32>(v7604)
  t552 = extract<31:24>(v7604)
  t553 = extract<23:16>(v7604)
  t554 = extract<15:8>(v7604)
  t555 = extract<63:56>(v7707)
  t556 = extract<55:48>(v7707)
  t557 = extract<47:40>(v7707)
  t558 = extract<39:32>(v7707)
  t559 = extract<31:24>(v7707)
  t560 = extract<23:16>(v7707)
  t561 = extract<15:8>(v7707)
  t562 = extract<63:56>(v7740)
  t563 = extract<55:48>(v7740)
  t564 = extract<47:40>(v7740)
  t565 = extract<39:32>(v7740)
  t566 = extract<31:24>(v7740)
  t567 = extract<23:16>(v7740)
  t568 = extract<15:8>(v7740)
  t569 = extract<63:56>(v7899)
  t570 = extract<55:48>(v7899)
  t571 = extract<47:40>(v7899)
  t572 = extract<39:32>(v7899)
  t573 = extract<31:24>(v7899)
  t574 = extract<23:16>(v7899)
  t575 = extract<15:8>(v7899)
  t576 = extract<63:56>(v7978)
  t577 = extract<55:48>(v7978)
  t578 = extract<47:40>(v7978)
  t579 = extract<39:32>(v7978)
  t580 = extract<31:24>(v7978)
  t581 = extract<23:16>(v7978)
  t582 = extract<15:8>(v7978)
  t583 = extract<63:56>(v8083)
  t584 = extract<55:48>(v8083)
  t585 = extract<47:40>(v8083)
  t586 = extract<39:32>(v8083)
  t587 = extract<31:24>(v8083)
  t588 = extract<23:16>(v8083)
  t589 = extract<15:8>(v8083)
  t590 = extract<63:56>(v8114)
  t591 = extract<55:48>(v8114)
  t592 = extract<47:40>(v8114)
  t593 = extract<39:32>(v8114)
  t594 = extract<31:24>(v8114)
  t595 = extract<23:16>(v8114)
  t596 = extract<15:8>(v8114)
  t597 = extract<63:56>(v8263)
  t598 = extract<55:48>(v8263)
  t599 = extract<47:40>(v8263)
  t600 = extract<39:32>(v8263)
  t601 = extract<31:24>(v8263)
  t602 = extract<23:16>(v8263)
  t603 = extract<15:8>(v8263)
  t604 = extract<63:56>(v8346)
  t605 = extract<55:48>(v8346)
  t606 = extract<47:40>(v8346)
  t607 = extract<39:32>(v8346)
  t608 = extract<31:24>(v8346)
  t609 = extract<23:16>(v8346)
  t610 = extract<15:8>(v8346)
  t611 = extract<63:56>(v8523)
  t612 = extract<55:48>(v8523)
  t613 = extract<47:40>(v8523)
  t614 = extract<39:32>(v8523)
  t615 = extract<31:24>(v8523)
  t616 = extract<23:16>(v8523)
  t617 = extract<15:8>(v8523)
  t618 = extract<63:56>(v8499)
  t619 = extract<55:48>(v8499)
  t620 = extract<47:40>(v8499)
  t621 = extract<39:32>(v8499)
  t622 = extract<31:24>(v8499)
  t623 = extract<23:16>(v8499)
  t624 = extract<15:8>(v8499)
  t625 = extract<63:56>(v8507)
  t626 = extract<55:48>(v8507)
  t627 = extract<47:40>(v8507)
  t628 = extract<39:32>(v8507)
  t629 = extract<31:24>(v8507)
  t630 = extract<23:16>(v8507)
  t631 = extract<15:8>(v8507)
  t632 = extract<63:56>(v8539)
  t633 = extract<55:48>(v8539)
  t634 = extract<47:40>(v8539)
  t635 = extract<39:32>(v8539)
  t636 = extract<31:24>(v8539)
  t637 = extract<23:16>(v8539)
  t638 = extract<15:8>(v8539)
  t639 = extract<63:56>(v8537)
  t640 = extract<55:48>(v8537)
  t641 = extract<47:40>(v8537)
  t642 = extract<39:32>(v8537)
  t643 = extract<31:24>(v8537)
  t644 = extract<23:16>(v8537)
  t645 = extract<15:8>(v8537)
  t646 = extract<63:56>(v8639)
  t647 = extract<55:48>(v8639)
  t648 = extract<47:40>(v8639)
  t649 = extract<39:32>(v8639)
  t650 = extract<31:24>(v8639)
  t651 = extract<23:16>(v8639)
  t652 = extract<15:8>(v8639)
  t653 = extract<7:0>(v8781)
  t654 = (0x2 * extract<7:0>(v8781))
  t655 = (0x3 * extract<7:0>(v8781))
  t656 = (0x4 * extract<7:0>(v8781))
  t657 = (0x5 * extract<7:0>(v8781))
  t658 = (0x6 * extract<7:0>(v8781))
  t659 = (0x7 * extract<7:0>(v8781))
  t660 = (0x8 * extract<7:0>(v8781))
  t661 = (0x9 * extract<7:0>(v8781))
  t662 = (0xa * extract<7:0>(v8781))
  t663 = (0xb * extract<7:0>(v8781))
  t664 = (0xc * extract<7:0>(v8781))
  t665 = (0xd * extract<7:0>(v8781))
  t666 = (0xe * extract<7:0>(v8781))
  t667 = (0xf * extract<7:0>(v8781))
  t668 = (0x10 * extract<7:0>(v8781))
  t669 = (0x11 * extract<7:0>(v8781))
  t670 = (0x12 * extract<7:0>(v8781))
  t671 = (0x13 * extract<7:0>(v8781))
  t672 = (0x14 * extract<7:0>(v8781))
  t673 = (0x15 * extract<7:0>(v8781))
  t674 = (0x16 * extract<7:0>(v8781))
  t675 = (0x17 * extract<7:0>(v8781))
  t676 = (0x18 * extract<7:0>(v8781))
  t677 = (0x19 * extract<7:0>(v8781))
  t678 = (0x1a * extract<7:0>(v8781))
  t679 = (0x1b * extract<7:0>(v8781))
  t680 = (0x1c * extract<7:0>(v8781))
  t681 = (0x1d * extract<7:0>(v8781))
  t682 = (0x1e * extract<7:0>(v8781))
  t683 = (0x1f * extract<7:0>(v8781))
  t684 = (0x20 * extract<7:0>(v8781))
  t685 = (0x21 * extract<7:0>(v8781))
  t686 = (0x22 * extract<7:0>(v8781))
  t687 = (0x23 * extract<7:0>(v8781))
  t688 = (0x24 * extract<7:0>(v8781))
  t689 = (0x25 * extract<7:0>(v8781))
  t690 = (0x26 * extract<7:0>(v8781))
  t691 = (0x27 * extract<7:0>(v8781))
  t692 = (0x28 * extract<7:0>(v8781))
  t693 = (0x29 * extract<7:0>(v8781))
  t694 = (0x2a * extract<7:0>(v8781))
  t695 = (0x2b * extract<7:0>(v8781))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b8c4ed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14195dfb1: mov rbp, rsp
    rbp = v2770;

    // 0x14195dfbb: mov r13, r12
    r13 = v2673;

    // 0x14195dfbe: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14195dfc3: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14195dfcb: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x14195dffd: mov rdx, rcx
    rdx = v2836;

    // 0x14195e000: mov r14, rcx
    r14 = v2836;

    // 0x14195e013: imul rcx, rsi
    rcx = v2852;

    // 0x14195e017: mov r11, rsi
    r11 = v2826;

    // 0x14195e026: mov esi, edi
    rsi = t1;

    // 0x14195e028: and esi, edx
    rsi = t2;

    // 0x14195e02a: lea eax, [rdi + 0x1c]
    rax = t3;

    // 0x14195e02d: and eax, edx
    rax = t4;

    // 0x14195e02f: mov r8, rdi
    r8 = v2794;

    // 0x14195e036: shr r8, 0x1f
    r8 = t5;

    // 0x14195e03a: mov ebx, r8d
    rbx = t6;

    // 0x14195e03d: and ebx, edx
    rbx = t7;

    // 0x14195e041: adc r8d, 0
    r8 = t8;

    // 0x14195e045: and edx, r8d
    rdx = t9;

    // 0x14195e048: shl r8, 0x1f
    r8 = t10;

    // 0x14195e04c: or rax, r8
    rax = t11;

    // 0x14195e04f: mov rsi, rdi
    rsi = v2794;

    // 0x14195e052: shr rsi, 0x3e
    rsi = t12;

    // 0x14195e058: adc sil, 0
    rsi = t13;

    // 0x14195e05c: movzx edx, sil
    rdx = t14;

    // 0x14195e060: shl rdx, 0x3e
    rdx = t15;

    // 0x14195e06e: and rsi, rax
    rsi = t16;

    // 0x14195e071: or rsi, rdx
    rsi = t17;

    // 0x14195e074: mov rax, r14
    rax = v2840;

    // 0x14195e077: sub rax, rsi
    rax = t18;

    // 0x14195e07a: mov r8, r11
    r8 = v2864;

    // 0x14195e07d: imul r8, rax
    r8 = v3033;

    // 0x14195e0a2: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x14195e0b1: mov rdx, qword ptr [r13 + 8]
    rdx = v2048;

    // 0x14195e0c1: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2054;

    // 0x14195e0cc: mov rdx, qword ptr [r13 + 0x88]
    rdx = v2058;

    // 0x14195e0da: mov rdx, qword ptr [r13 + 0xc0]
    rdx = v2390;

    // 0x14195e0e8: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x14195e0f6: mov rdx, qword ptr [r13 + 0xf0]
    rdx = v2406;

    // 0x14195e101: mov rdx, qword ptr [r13 + 0xf8]
    rdx = v2053;

    // 0x14195e10c: mov rdx, qword ptr [r13 + 0x100]
    rdx = v2055;

    // 0x14195e128: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x14195e136: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x14195e144: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2049;

    // 0x14195e169: mov rdi, r10
    rdi = v2796;

    // 0x14195e185: mov r10, r9
    r10 = v3281;

    // 0x14195e188: sub r10, rsi
    r10 = t19;

    // 0x14195e18b: add r10, rdx
    r10 = t20;

    // 0x14195e18e: sub r10, r8
    r10 = t21;

    // 0x14195e19b: add r11, r10
    r11 = t22;

    // 0x14195e19e: imul r11, r14
    r11 = v3333;

    // 0x14195e1a2: lea rdx, [r8 + rsi]
    rdx = t23;

    // 0x14195e1a6: add rdx, r11
    rdx = t24;

    // 0x14195e1c1: sub rax, r8
    rax = t25;

    // 0x14195e1c4: sub rax, r11
    rax = t26;

    // 0x14195e1eb: imul rax, r9
    rax = v3384;

    // 0x14195e236: mov rax, rdi
    rax = v3268;

    // 0x14195e253: imul rdx, r9
    rdx = v3600;

    // 0x14195e257: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3171;

    // 0x14195e279: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3281;

    // 0x14195e283: imul rdx, r14
    rdx = v3654;

    // 0x14195e287: mov rbx, r14
    rbx = v3091;

    // 0x14195e2bb: mov r10, qword ptr [rbp - 0x48]
    r10 = v3184;

    // 0x14195e2bf: sub r10, rsi
    r10 = t27;

    // 0x14195e2cc: add r11, r10
    r11 = t28;

    // 0x14195e2e6: imul r8, r9
    r8 = v3706;

    // 0x14195e2ea: imul r11, r9
    r11 = v3735;

    // 0x14195e2ee: add r11, rdi
    r11 = t29;

    // 0x14195e2ff: mov r14, r12
    r14 = v2798;

    // 0x14195e342: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3847;

    // 0x14195e367: mov r11, r9
    r11 = v3374;

    // 0x14195e36e: imul rdx, r9
    rdx = v3820;

    // 0x14195e372: mov rax, r15
    rax = v3580;

    // 0x14195e386: imul rcx, rbx
    rcx = v3886;

    // 0x14195e3a1: mov r9, rax
    r9 = v3992;

    // 0x14195e3a4: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3171;

    // 0x14195e3a8: mov rcx, rdi
    rcx = v4002;

    // 0x14195e3b9: mov rax, rcx
    rax = v4006;

    // 0x14195e3bf: mov rsi, rax
    rsi = v4017;

    // 0x14195e3e0: mov rax, rcx
    rax = v4030;

    // 0x14195e3e6: mov r10, rax
    r10 = v4041;

    // 0x14195e3f4: imul r9, r11
    r9 = v4000;

    // 0x14195e3ff: add r10, rsi
    r10 = v4022;

    // 0x14195e42f: mov rcx, r10
    rcx = v4075;

    // 0x14195e436: mov rsi, r10
    rsi = v4075;

    // 0x14195e480: mov r12, r10
    r12 = v4075;

    // 0x14195e4ef: mov rdx, rax
    rdx = v4474;

    // 0x14195e50c: mov rax, qword ptr [rbp - 0xc0]
    rax = v3145;

    // 0x14195e516: mov rsi, rdx
    rsi = v4481;

    // 0x14195e52d: mov r15, r14
    r15 = v3801;

    // 0x14195e533: mov r14, qword ptr [rbp - 0x40]
    r14 = v3091;

    // 0x14195e537: imul rcx, r14
    rcx = v4525;

    // 0x14195e559: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3197;

    // 0x14195e560: mov rdi, r8
    rdi = v4580;

    // 0x14195e563: xor rdi, rsi
    rdi = t30;

    // 0x14195e566: imul rdi, rsi
    rdi = t31;

    // 0x14195e56a: mov rcx, rdi
    rcx = v4591;

    // 0x14195e56d: shr rcx, 0x3c
    rcx = t32;

    // 0x14195e571: mov rdx, rdi
    rdx = v4591;

    // 0x14195e574: shr rdx, 0x20
    rdx = t33;

    // 0x14195e578: shr rdx, cl
    rdx = t34;

    // 0x14195e57b: imul r9, qword ptr [rbp - 0x18]
    r9 = v4568;

    // 0x14195e58a: xor rdx, rdi
    rdx = t35;

    // 0x14195e58d: imul rdx, rsi
    rdx = t36;

    // 0x14195e59b: mov rsi, r8
    rsi = v4580;

    // 0x14195e59e: mov r9, r8
    r9 = v4580;

    // 0x14195e5a1: xor rsi, rax
    rsi = t37;

    // 0x14195e5a4: imul rsi, rax
    rsi = t38;

    // 0x14195e5a8: mov rcx, rsi
    rcx = v4667;

    // 0x14195e5ab: shr rcx, 0x3c
    rcx = t39;

    // 0x14195e5af: mov r11, rsi
    r11 = v4667;

    // 0x14195e5b2: shr r11, 0x20
    r11 = t40;

    // 0x14195e5b6: shr r11, cl
    r11 = t41;

    // 0x14195e5c3: xor r8, rdi
    r8 = t42;

    // 0x14195e5c6: imul r8, rdi
    r8 = t43;

    // 0x14195e5ca: mov rcx, r8
    rcx = v4705;

    // 0x14195e5cd: shr rcx, 0x3c
    rcx = t44;

    // 0x14195e5d1: mov r10, r8
    r10 = v4705;

    // 0x14195e5d4: shr r10, 0x20
    r10 = t45;

    // 0x14195e5d8: shr r10, cl
    r10 = t46;

    // 0x14195e5db: xor r11, rsi
    r11 = t47;

    // 0x14195e5de: imul r11, rax
    r11 = t48;

    // 0x14195e5e2: xor r10, r8
    r10 = t49;

    // 0x14195e5e5: imul r10, rdi
    r10 = t50;

    // 0x14195e5e9: xor r11, rdx
    r11 = t51;

    // 0x14195e5fd: add rax, r11
    rax = t52;

    // 0x14195e600: xor r10, rdx
    r10 = t53;

    // 0x14195e60f: xor r8, r10
    r8 = t54;

    // 0x14195e612: setne cl
    rcx = t55;

    // 0x14195e626: mov rdi, r9
    rdi = v4658;

    // 0x14195e629: xor rdi, rsi
    rdi = t56;

    // 0x14195e62c: imul rdi, rsi
    rdi = t57;

    // 0x14195e630: mov rcx, rdi
    rcx = v4831;

    // 0x14195e633: shr rcx, 0x3c
    rcx = t58;

    // 0x14195e637: mov r10, rdi
    r10 = v4831;

    // 0x14195e63a: shr r10, 0x20
    r10 = t59;

    // 0x14195e63e: shr r10, cl
    r10 = t60;

    // 0x14195e641: xor r10, rdi
    r10 = t61;

    // 0x14195e644: imul r10, rsi
    r10 = t62;

    // 0x14195e648: xor r10, rdx
    r10 = t63;

    // 0x14195e657: xor rcx, r10
    rcx = t64;

    // 0x14195e65a: setne sil
    rsi = t65;

    // 0x14195e667: or rcx, r8
    rcx = t66;

    // 0x14195e66a: sete sil
    rsi = t67;

    // 0x14195e678: mov r8, r9
    r8 = v4658;

    // 0x14195e67b: xor r8, rdi
    r8 = t68;

    // 0x14195e67e: imul r8, rdi
    r8 = t69;

    // 0x14195e682: mov rcx, r8
    rcx = v4934;

    // 0x14195e685: shr rcx, 0x3c
    rcx = t70;

    // 0x14195e689: mov r10, r8
    r10 = v4934;

    // 0x14195e68c: shr r10, 0x20
    r10 = t71;

    // 0x14195e690: shr r10, cl
    r10 = t72;

    // 0x14195e693: xor r10, r8
    r10 = t73;

    // 0x14195e696: imul r10, rdi
    r10 = t74;

    // 0x14195e69a: xor r10, rdx
    r10 = t75;

    // 0x14195e6ae: setne dil
    rdi = t76;

    // 0x14195e6b9: sete dl
    rdx = t77;

    // 0x14195e6bc: mov r9, rdx
    r9 = v5018;

    // 0x14195e6c9: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3236;

    // 0x14195e6d0: mov r8, r10
    r8 = v5024;

    // 0x14195e6d3: xor r8, rdi
    r8 = t78;

    // 0x14195e6d6: imul r8, rdi
    r8 = t79;

    // 0x14195e6da: mov rcx, r8
    rcx = v5035;

    // 0x14195e6dd: shr rcx, 0x3c
    rcx = t80;

    // 0x14195e6e1: mov rdx, r8
    rdx = v5035;

    // 0x14195e6e4: shr rdx, 0x20
    rdx = t81;

    // 0x14195e6e8: shr rdx, cl
    rdx = t82;

    // 0x14195e6eb: and r9d, esi
    r9 = t83;

    // 0x14195e6ee: mov r11, r9
    r11 = v5065;

    // 0x14195e6f8: xor rdx, r8
    rdx = t84;

    // 0x14195e6fb: imul rdx, rdi
    rdx = t85;

    // 0x14195e709: mov r8, r10
    r8 = v5024;

    // 0x14195e70c: xor r8, rdi
    r8 = t86;

    // 0x14195e70f: imul r8, rdi
    r8 = t87;

    // 0x14195e713: mov rcx, r8
    rcx = v5107;

    // 0x14195e716: shr rcx, 0x3c
    rcx = t88;

    // 0x14195e71a: mov rsi, r8
    rsi = v5107;

    // 0x14195e71d: shr rsi, 0x20
    rsi = t89;

    // 0x14195e721: shr rsi, cl
    rsi = t90;

    // 0x14195e724: xor rsi, r8
    rsi = t91;

    // 0x14195e727: imul rsi, rdi
    rsi = t92;

    // 0x14195e72b: xor rsi, rdx
    rsi = t93;

    // 0x14195e738: mov r8, r10
    r8 = v5024;

    // 0x14195e73b: mov r9, r10
    r9 = v5024;

    // 0x14195e73e: xor r8, rdi
    r8 = t94;

    // 0x14195e741: imul r8, rdi
    r8 = t95;

    // 0x14195e745: mov rcx, r8
    rcx = v5167;

    // 0x14195e748: shr rcx, 0x3c
    rcx = t96;

    // 0x14195e74c: mov r10, r8
    r10 = v5167;

    // 0x14195e74f: shr r10, 0x20
    r10 = t97;

    // 0x14195e753: shr r10, cl
    r10 = t98;

    // 0x14195e760: xor rcx, rsi
    rcx = t99;

    // 0x14195e763: xor r10, r8
    r10 = t100;

    // 0x14195e766: imul r10, rdi
    r10 = t101;

    // 0x14195e76a: xor r10, rdx
    r10 = t102;

    // 0x14195e777: xor rdi, r10
    rdi = t103;

    // 0x14195e77a: imul rax, r11
    rax = t104;

    // 0x14195e77e: mov r10, qword ptr [rbp - 0x10]
    r10 = v2826;

    // 0x14195e792: sub rsi, rax
    rsi = t105;

    // 0x14195e7a0: imul rsi, r8
    rsi = v5249;

    // 0x14195e7a4: or rdi, rcx
    rdi = t106;

    // 0x14195e7a7: sete bl
    rbx = t107;

    // 0x14195e7aa: and bl, r10b
    rbx = t108;

    // 0x14195e7b7: mov r8, r9
    r8 = v5158;

    // 0x14195e7ba: xor r8, rdi
    r8 = t109;

    // 0x14195e7bd: imul r8, rdi
    r8 = t110;

    // 0x14195e7c1: mov rcx, r8
    rcx = v5301;

    // 0x14195e7c4: shr rcx, 0x3c
    rcx = t111;

    // 0x14195e7c8: mov r10, r8
    r10 = v5301;

    // 0x14195e7cb: shr r10, 0x20
    r10 = t112;

    // 0x14195e7cf: shr r10, cl
    r10 = t113;

    // 0x14195e7d2: xor r10, r8
    r10 = t114;

    // 0x14195e7d5: imul r10, rdi
    r10 = t115;

    // 0x14195e7d9: xor r10, rdx
    r10 = t116;

    // 0x14195e7eb: sete dil
    rdi = t117;

    // 0x14195e7ef: mov r11, rdi
    r11 = v5365;

    // 0x14195e7fc: mov r10, r9
    r10 = v5158;

    // 0x14195e7ff: xor r10, rdi
    r10 = t118;

    // 0x14195e802: imul r10, rdi
    r10 = t119;

    // 0x14195e806: mov rcx, r10
    rcx = v5380;

    // 0x14195e809: shr rcx, 0x3c
    rcx = t120;

    // 0x14195e80d: mov r8, r10
    r8 = v5380;

    // 0x14195e810: shr r8, 0x20
    r8 = t121;

    // 0x14195e814: shr r8, cl
    r8 = t122;

    // 0x14195e817: movzx ecx, bl
    rcx = t123;

    // 0x14195e81a: and r11d, ecx
    r11 = t124;

    // 0x14195e821: xor r8, r10
    r8 = t125;

    // 0x14195e824: imul r8, rdi
    r8 = t126;

    // 0x14195e828: xor r8, rdx
    r8 = t127;

    // 0x14195e832: add rsi, rax
    rsi = t128;

    // 0x14195e835: mov rcx, r8
    rcx = v5443;

    // 0x14195e838: sub rcx, rsi
    rcx = t129;

    // 0x14195e845: add rax, rcx
    rax = t130;

    // 0x14195e848: imul rax, r11
    rax = t131;

    // 0x14195e84c: add rax, rsi
    rax = t132;

    // 0x14195e84f: mov r13, rax
    r13 = v5493;

    // 0x14195e85c: mov rax, qword ptr [rbp - 0x28]
    rax = v3106;

    // 0x14195e860: mov rsi, rax
    rsi = v5505;

    // 0x14195e86a: mov rcx, rsi
    rcx = v5516;

    // 0x14195e871: mov r10, rsi
    r10 = v5516;

    // 0x14195e888: mov r11, rax
    r11 = v5505;

    // 0x14195e892: mov rcx, r11
    rcx = v5563;

    // 0x14195e899: mov rsi, r11
    rsi = v5563;

    // 0x14195e8bb: mov rdi, rax
    rdi = v5505;

    // 0x14195e8c5: mov rcx, rdi
    rcx = v5625;

    // 0x14195e8cc: mov r11, rdi
    r11 = v5625;

    // 0x14195e8e3: mov rbx, rcx
    rbx = v5656;

    // 0x14195e904: mov r11, rcx
    r11 = v5696;

    // 0x14195e918: mov rsi, rax
    rsi = v5505;

    // 0x14195e922: mov rcx, rsi
    rcx = v5727;

    // 0x14195e929: mov rdi, rsi
    rdi = v5727;

    // 0x14195e94a: mov r12, rcx
    r12 = v5776;

    // 0x14195e954: mov r9, r15
    r9 = v4542;

    // 0x14195e966: mov rdx, r15
    rdx = v4542;

    // 0x14195e973: sub r8, r13
    r8 = t133;

    // 0x14195e97d: imul r8, rcx
    r8 = v5824;

    // 0x14195e981: mov rcx, r11
    rcx = v5703;

    // 0x14195e9a1: mov rcx, rax
    rcx = v5883;

    // 0x14195e9a8: mov r9, rax
    r9 = v5883;

    // 0x14195e9ca: mov r10, r9
    r10 = v5941;

    // 0x14195e9cd: sub r10, r13
    r10 = t134;

    // 0x14195e9d0: mov rbx, r13
    rbx = v5501;

    // 0x14195e9d3: sub r10, r8
    r10 = t135;

    // 0x14195e9e0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3930;

    // 0x14195e9e7: mov r12, rsi
    r12 = v5981;

    // 0x14195e9ea: xor r12, r15
    r12 = v5979;

    // 0x14195e9f1: mov rcx, r12
    rcx = v5992;

    // 0x14195e9f8: mov r11, r12
    r11 = v5992;

    // 0x14195ea0c: add r9, r10
    r9 = t136;

    // 0x14195ea20: mov r12, rsi
    r12 = v5981;

    // 0x14195ea23: xor r12, r15
    r12 = v6042;

    // 0x14195ea2a: mov rcx, r12
    rcx = v6053;

    // 0x14195ea31: mov r10, r12
    r10 = v6053;

    // 0x14195ea5c: mov r15, rsi
    r15 = v5981;

    // 0x14195ea5f: xor r15, r11
    r15 = v6109;

    // 0x14195ea66: mov rcx, r15
    rcx = v6120;

    // 0x14195ea6d: mov r13, r15
    r13 = v6120;

    // 0x14195ea92: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3374;

    // 0x14195ea9c: mov r14, rdx
    r14 = v5820;

    // 0x14195eaa6: lea r11, [r8 + r9]
    r11 = v5845;

    // 0x14195eaaa: add r11, rbx
    r11 = t137;

    // 0x14195eab7: sub r15, r11
    r15 = t138;

    // 0x14195eac2: imul r15, rax
    r15 = v6216;

    // 0x14195ead7: mov rdx, rsi
    rdx = v5981;

    // 0x14195eada: xor rdx, r12
    rdx = v6250;

    // 0x14195eae1: mov rcx, rdx
    rcx = v6261;

    // 0x14195eae8: mov rax, rdx
    rax = v6261;

    // 0x14195eb11: mov r12, rdx
    r12 = v6332;

    // 0x14195eb1e: xor rsi, rax
    rsi = v6336;

    // 0x14195eb25: mov rcx, rsi
    rcx = v6345;

    // 0x14195eb2c: mov rdi, rsi
    rdi = v6345;

    // 0x14195eb4e: mov rax, rdi
    rax = v6394;

    // 0x14195eb51: sub rax, rbx
    rax = t139;

    // 0x14195eb54: sub rax, r8
    rax = t140;

    // 0x14195eb57: sub rax, r9
    rax = v6422;

    // 0x14195eb5a: sub rax, r15
    rax = t141;

    // 0x14195eb67: add rcx, rax
    rcx = t142;

    // 0x14195eb6a: add r11, qword ptr [rbp - 0xb8]
    r11 = t143;

    // 0x14195eb71: add r11, r15
    r11 = t144;

    // 0x14195eb7e: add rax, r11
    rax = t145;

    // 0x14195eb89: add rax, rcx
    rax = v6474;

    // 0x14195eb9d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2796;

    // 0x14195eba1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3093;

    // 0x14195eba5: sub rcx, rdx
    rcx = t146;

    // 0x14195eba8: add rcx, rax
    rcx = t147;

    // 0x14195ebb5: add rax, rcx
    rax = t148;

    // 0x14195ebb8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5414;

    // 0x14195ebbc: or rsi, qword ptr [rbp - 0x88]
    rsi = t149;

    // 0x14195ebca: imul rax, rsi
    rax = t150;

    // 0x14195ebce: add rax, rdx
    rax = t151;

    // 0x14195ebd1: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3249;

    // 0x14195ebd8: mov edx, r10d
    rdx = t152;

    // 0x14195ebdb: and edx, 0x3c73e0f9
    rdx = t153;

    // 0x14195ebe1: add rdx, rdx
    rdx = t154;

    // 0x14195ebee: add rcx, r10
    rcx = t155;

    // 0x14195ebf1: mov rsi, rcx
    rsi = v6610;

    // 0x14195ebf4: sub rcx, rdx
    rcx = t156;

    // 0x14195ec01: mov r9, r10
    r9 = v6587;

    // 0x14195ec04: and r9, r8
    r9 = t157;

    // 0x14195ec07: and rsi, r8
    rsi = t158;

    // 0x14195ec0a: mov rdx, r10
    rdx = v6587;

    // 0x14195ec0d: shr rdx, 0x21
    rdx = t159;

    // 0x14195ec11: shr r10, 0x20
    r10 = t160;

    // 0x14195ec15: and r10d, 0x6d0484d1
    r10 = t161;

    // 0x14195ec1f: adc edx, 0
    rdx = t162;

    // 0x14195ec22: and rcx, r8
    rcx = t163;

    // 0x14195ec28: sbb edx, r10d
    rdx = t164;

    // 0x14195ec2b: add edx, 0x36824268
    rdx = t165;

    // 0x14195ec31: shl rdx, 0x21
    rdx = t166;

    // 0x14195ec35: or rdx, rcx
    rdx = t167;

    // 0x14195ec42: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3171;

    // 0x14195ec46: mov r14, rdi
    r14 = v6736;

    // 0x14195ec49: xor r14, r11
    r14 = v6734;

    // 0x14195ec50: mov rcx, r14
    rcx = v6747;

    // 0x14195ec57: mov r10, r14
    r10 = v6747;

    // 0x14195ec6b: mov r8, rdi
    r8 = v6736;

    // 0x14195ec6e: xor r8, rsi
    r8 = v6776;

    // 0x14195ec75: mov rcx, r8
    rcx = v6787;

    // 0x14195ec7c: mov r9, r8
    r9 = v6787;

    // 0x14195ecae: mov r8, rdi
    r8 = v6736;

    // 0x14195ecb1: mov rbx, rdi
    rbx = v6736;

    // 0x14195ecb4: xor r8, rsi
    r8 = v6854;

    // 0x14195ecbb: mov rcx, r8
    rcx = v6867;

    // 0x14195ecc2: mov r10, r8
    r10 = v6867;

    // 0x14195eced: imul r10, rdx
    r10 = t168;

    // 0x14195ecf1: mov r11, rdx
    r11 = v6727;

    // 0x14195ecf4: sub r11, rax
    r11 = t169;

    // 0x14195ecf7: imul r11, qword ptr [rbp - 0x68]
    r11 = v6931;

    // 0x14195ecfc: sub r10, rax
    r10 = t170;

    // 0x14195ecff: sub r10, r11
    r10 = t171;

    // 0x14195ed07: lea r14, [rax + r11]
    r14 = t172;

    // 0x14195ed0b: add r14, r10
    r14 = v6963;

    // 0x14195ed0e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6224;

    // 0x14195ed12: or r12, rdi
    r12 = v6973;

    // 0x14195ed19: mov r12, qword ptr [rbp - 0x48]
    r12 = v3184;

    // 0x14195ed1d: mov r8, rbx
    r8 = v6858;

    // 0x14195ed20: sub r12, rbx
    r12 = v6993;

    // 0x14195ed25: or rcx, r13
    rcx = v6847;

    // 0x14195ed35: xor r8, rsi
    r8 = v7021;

    // 0x14195ed3c: mov rcx, r8
    rcx = v7030;

    // 0x14195ed43: mov r13, r8
    r13 = v7030;

    // 0x14195ed4d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3963;

    // 0x14195ed51: mov r15, qword ptr [rbp - 0x110]
    r15 = v4060;

    // 0x14195ed58: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4624;

    // 0x14195ed81: imul rcx, r12
    rcx = v6997;

    // 0x14195ed85: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3171;

    // 0x14195ed89: mov rdx, rbx
    rdx = v7124;

    // 0x14195ed8c: sub rdx, rax
    rdx = t173;

    // 0x14195ed8f: add rdx, rcx
    rdx = t174;

    // 0x14195ed92: sub rdx, r11
    rdx = t175;

    // 0x14195ed95: sub rdx, r10
    rdx = v7144;

    // 0x14195ed98: mov r12, qword ptr [rbp - 0x38]
    r12 = v6975;

    // 0x14195ed9c: imul rdx, r12
    rdx = v7152;

    // 0x14195eda0: add rdx, r14
    rdx = t176;

    // 0x14195edb4: mov r9, qword ptr [rbp - 0x80]
    r9 = v2796;

    // 0x14195edb8: mov rsi, r9
    rsi = v7183;

    // 0x14195edbb: mov r8, qword ptr [rbp - 0x60]
    r8 = v2794;

    // 0x14195edbf: sub rsi, r8
    rsi = t177;

    // 0x14195edc2: add rsi, rax
    rsi = t178;

    // 0x14195edcf: add rax, rsi
    rax = t179;

    // 0x14195edd2: imul rax, r12
    rax = v7207;

    // 0x14195edd6: add rax, r8
    rax = t180;

    // 0x14195edd9: mov r13, qword ptr [rbp - 0x68]
    r13 = v5832;

    // 0x14195eddd: mov r14, qword ptr [rbp - 0x88]
    r14 = v5257;

    // 0x14195ede4: or r13, r14
    r13 = v7227;

    // 0x14195edf2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5414;

    // 0x14195edf6: or rdi, qword ptr [rbp - 0x28]
    rdi = v7267;

    // 0x14195edfe: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5065;

    // 0x14195ee05: or r13, r11
    r13 = t181;

    // 0x14195ee08: or r13, rdi
    r13 = t182;

    // 0x14195ee0b: or r13, qword ptr [rbp - 0x10]
    r13 = v7296;

    // 0x14195ee19: imul rsi, r13
    rsi = t183;

    // 0x14195ee27: add r8, rsi
    r8 = t184;

    // 0x14195ee2a: imul r8, qword ptr [rbp - 0x138]
    r8 = t185;

    // 0x14195ee32: add rcx, rbx
    rcx = v7120;

    // 0x14195ee35: mov r15, rbx
    r15 = v7124;

    // 0x14195ee38: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3132;

    // 0x14195ee3f: sub rcx, rsi
    rcx = t186;

    // 0x14195ee42: imul rcx, r12
    rcx = v7342;

    // 0x14195ee46: add rcx, rsi
    rcx = t187;

    // 0x14195ee49: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5776;

    // 0x14195ee5b: mov dil, byte ptr [rbp - 2]
    rdi = t188;

    // 0x14195ee5f: or dil, r10b
    rdi = t188;

    // 0x14195ee69: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2792;

    // 0x14195ee6d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6497;

    // 0x14195ee87: setne cl
    rcx = t189;

    // 0x14195ee8a: or cl, r10b
    rcx = t189;

    // 0x14195ee90: mov eax, edi
    rax = t190;

    // 0x14195ee92: and al, cl
    rax = t191;

    // 0x14195ee97: or rax, r12
    rax = v7160;

    // 0x14195eea8: imul rcx, rax
    rcx = v7482;

    // 0x14195eeb7: mov rax, qword ptr [rbp - 0x148]
    rax = v3158;

    // 0x14195eebe: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3930;

    // 0x14195eec5: sub rcx, rax
    rcx = t192;

    // 0x14195eec8: imul rcx, r12
    rcx = v7513;

    // 0x14195eecc: mov r9, r12
    r9 = v7160;

    // 0x14195eecf: add rcx, rax
    rcx = t193;

    // 0x14195eee3: mov r8, r15
    r8 = v7338;

    // 0x14195eeea: mov rdx, r11
    rdx = v7287;

    // 0x14195eeff: add rbx, rax
    rbx = v7550;

    // 0x14195ef1e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4481;

    // 0x14195ef22: add rcx, rsi
    rcx = v7586;

    // 0x14195ef25: add rcx, r8
    rcx = v7588;

    // 0x14195ef28: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t194;

    // 0x14195ef3e: add rax, qword ptr [rbp - 0x118]
    rax = t195;

    // 0x14195ef45: mov r10, r11
    r10 = v7287;

    // 0x14195ef48: imul rax, r11
    rax = t196;

    // 0x14195ef4c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5443;

    // 0x14195ef53: sub rcx, rax
    rcx = t197;

    // 0x14195ef60: add r15, rcx
    r15 = t198;

    // 0x14195ef63: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5414;

    // 0x14195ef67: imul r15, rdx
    r15 = t199;

    // 0x14195ef6b: add r15, rax
    r15 = t200;

    // 0x14195ef6e: mov rax, qword ptr [rbp - 0xf8]
    rax = v5941;

    // 0x14195ef75: sub rax, r15
    rax = t201;

    // 0x14195ef82: add r11, rax
    r11 = t202;

    // 0x14195ef8f: imul rdi, r10
    rdi = t203;

    // 0x14195ef93: mov rcx, r10
    rcx = v7629;

    // 0x14195efa0: add rax, rdi
    rax = t204;

    // 0x14195efa3: imul rax, r14
    rax = v7699;

    // 0x14195efab: sub rdi, rax
    rdi = t205;

    // 0x14195efb8: add r10, rdi
    r10 = t206;

    // 0x14195efbb: imul r10, rdx
    r10 = t207;

    // 0x14195efc3: mov rax, qword ptr [rbp - 0x28]
    rax = v5912;

    // 0x14195efcb: sub rdi, r10
    rdi = t208;

    // 0x14195efd8: add r14, rdi
    r14 = t209;

    // 0x14195efdb: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5832;

    // 0x14195efdf: imul r14, rdx
    r14 = v7771;

    // 0x14195efe3: sub rdi, r14
    rdi = t210;

    // 0x14195eff0: add r10, rdi
    r10 = t211;

    // 0x14195eff7: or rax, rdx
    rax = v7779;

    // 0x14195effa: add r8, qword ptr [rbp - 0x150]
    r8 = v3745;

    // 0x14195f001: add r8, rsi
    r8 = v7814;

    // 0x14195f004: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7604;

    // 0x14195f008: sub r8, rdx
    r8 = t212;

    // 0x14195f00b: imul r8, rax
    r8 = v7832;

    // 0x14195f017: add rbx, rdx
    rbx = v7830;

    // 0x14195f01a: sub rsi, rdx
    rsi = t213;

    // 0x14195f01d: add rsi, r12
    rsi = v7863;

    // 0x14195f020: add rbx, r8
    rbx = t214;

    // 0x14195f023: sub rsi, r8
    rsi = t215;

    // 0x14195f026: imul rsi, r9
    rsi = v7887;

    // 0x14195f02a: add rsi, rbx
    rsi = t216;

    // 0x14195f02d: mov r12, qword ptr [rbp - 0x78]
    r12 = v2792;

    // 0x14195f039: sub rdi, r10
    rdi = v7785;

    // 0x14195f046: add r8, rdi
    r8 = t217;

    // 0x14195f049: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6224;

    // 0x14195f04d: imul r8, rdx
    r8 = v7930;

    // 0x14195f057: mov rax, qword ptr [rbp - 0x10]
    rax = v6376;

    // 0x14195f05b: or rdx, rax
    rdx = v7951;

    // 0x14195f068: imul rsi, rdx
    rsi = v7962;

    // 0x14195f079: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v3197;

    // 0x14195f089: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4894;

    // 0x14195f090: or rdx, qword ptr [rbp - 0x120]
    rdx = t218;

    // 0x14195f097: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4807;

    // 0x14195f09e: or rsi, rdx
    rsi = t219;

    // 0x14195f0a1: or rsi, qword ptr [rbp - 0x60]
    rsi = t220;

    // 0x14195f0a5: mov r9, qword ptr [rbp - 0x58]
    r9 = v7269;

    // 0x14195f0a9: or rsi, r9
    rsi = t221;

    // 0x14195f0ac: or rsi, rax
    rsi = v8020;

    // 0x14195f0b9: imul rdx, rsi
    rdx = t222;

    // 0x14195f0bd: mov rbx, rsi
    rbx = v8027;

    // 0x14195f0ca: add rsi, rdx
    rsi = t223;

    // 0x14195f0e7: imul rdx, r13
    rdx = t224;

    // 0x14195f0f5: add rsi, rdx
    rsi = t225;

    // 0x14195f0f8: imul rsi, qword ptr [rbp - 0x160]
    rsi = t226;

    // 0x14195f112: imul rdx, rbx
    rdx = t227;

    // 0x14195f120: add rsi, rdx
    rsi = t228;

    // 0x14195f123: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t229;

    // 0x14195f13d: mov rsi, rcx
    rsi = v7695;

    // 0x14195f140: imul rdx, rcx
    rdx = t230;

    // 0x14195f14e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3249;

    // 0x14195f155: imul rbx, rcx
    rbx = t231;

    // 0x14195f159: imul rsi, rcx
    rsi = t232;

    // 0x14195f167: imul r12, rsi
    r12 = t233;

    // 0x14195f16b: add r12, rbx
    r12 = t234;

    // 0x14195f178: imul rbx, rsi
    rbx = t235;

    // 0x14195f17c: or r9, qword ptr [rbp - 0x48]
    r9 = t236;

    // 0x14195f18e: imul r13, rcx
    r13 = t237;

    // 0x14195f192: add r13, rbx
    r13 = t238;

    // 0x14195f195: imul r9, r13
    r9 = t239;

    // 0x14195f199: imul rcx, rsi
    rcx = t240;

    // 0x14195f1b2: add rsi, rcx
    rsi = t241;

    // 0x14195f1b5: add rsi, rbx
    rsi = t242;

    // 0x14195f1b8: add r12, r9
    r12 = t243;

    // 0x14195f1bb: sub rsi, r9
    rsi = t244;

    // 0x14195f1c8: add rbx, rsi
    rbx = t245;

    // 0x14195f1cb: imul rbx, qword ptr [rbp - 0x38]
    rbx = v8251;

    // 0x14195f1d0: add rbx, r12
    rbx = t246;

    // 0x14195f1d3: mov r12, qword ptr [rbp - 0x78]
    r12 = v2792;

    // 0x14195f1df: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6394;

    // 0x14195f1e6: sub rsi, r15
    rsi = t247;

    // 0x14195f1e9: sub rsi, r11
    rsi = v8286;

    // 0x14195f1ec: mov rbx, rsi
    rbx = v8294;

    // 0x14195f1f9: add rsi, rbx
    rsi = t248;

    // 0x14195f1fc: add r15, qword ptr [rbp - 0xb8]
    r15 = t249;

    // 0x14195f203: add r15, r11
    r15 = v8314;

    // 0x14195f210: add r11, r15
    r11 = t250;

    // 0x14195f213: mov rax, qword ptr [rbp - 0x10]
    rax = v6376;

    // 0x14195f21b: add r11, rsi
    r11 = v8332;

    // 0x14195f226: sub rdi, r8
    rdi = t251;

    // 0x14195f233: add rsi, rdi
    rsi = t252;

    // 0x14195f23a: add rdx, qword ptr [rbp - 0xc0]
    rdx = t253;

    // 0x14195f241: add rdx, qword ptr [rbp - 0x50]
    rdx = t254;

    // 0x14195f245: add rdx, qword ptr [rbp - 0x20]
    rdx = t255;

    // 0x14195f249: add rdx, r14
    rdx = t256;

    // 0x14195f24c: add rdx, r10
    rdx = v8411;

    // 0x14195f24f: add rdx, r8
    rdx = t257;

    // 0x14195f252: add rdx, rsi
    rdx = v8427;

    // 0x14195f25f: add rax, rdx
    rax = t258;

    // 0x14195f262: add rax, qword ptr [rbp - 0x18]
    rax = t259;

    // 0x14195f26d: pop rbp
    rbp = v2057;

    // 0x14040287d: mov rsp, r12
    rsp = v8271;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7166;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7219;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7326;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7354;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7527;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7899;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7978;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8052;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8083;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8114;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8263;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140024392: mov rsi, r9
    rsi = v8517;

    // 0x140024395: mov rdi, r8
    rdi = v8493;

    // 0x140024398: mov rbx, rdx
    rbx = v8543;

    // 0x14002439b: mov rax, rcx
    rax = v8487;

    // 0x1400243a8: mov r8, r9
    r8 = v8517;

    // 0x1400243ab: imul r8, rdx
    r8 = t260;

    // 0x1400243af: mov r14, r8
    r14 = v8645;

    // 0x1400243b2: shr r14, 0x20
    r14 = t261;

    // 0x1400243b6: mov rcx, r8
    rcx = v8645;

    // 0x1400243b9: shr rcx, 0x3c
    rcx = t262;

    // 0x1400243bd: shr r14, cl
    r14 = t263;

    // 0x1400243c0: xor r14, r8
    r14 = t264;

    // 0x1400243c3: imul r14, rdx
    r14 = t265;

    // 0x1400243c7: xor r14, r9
    r14 = t266;

    // 0x1400243f8: lea rdx, [rsp + 0x40]
    rdx = 0x7fff001fefc0;

    // 0x14002440e: imul rax, r14
    rax = t267;

    // 0x14002441c: xor r8, rsi
    r8 = t268;

    // 0x14002441f: xor r8, rax
    r8 = t269;

    // 0x140024422: lea r15, [rsp + 0x30]
    r15 = 0x7fff001fefb0;

    // 0x140024427: mov r9, r15
    r9 = v8759;

    // 0x14002442d: and ecx, 0x1f
    rcx = 0x10;

    // 0x140024430: shr r9, 5
    r9 = 0x3fff800ff7d;

    // 0x14002443e: imul rax, r14
    rax = t270;

    // 0x140024449: sub r10, rax
    r10 = t271;

    // 0x14002444c: call r10
    rsp = 0x7fff001fef78;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t272;
    *(uint8_t*)0x7fff001fee4e = t273;
    *(uint8_t*)0x7fff001fee4d = t274;
    *(uint8_t*)0x7fff001fee4c = t275;
    *(uint8_t*)0x7fff001fee4b = t276;
    *(uint8_t*)0x7fff001fee4a = t277;
    *(uint8_t*)0x7fff001fee49 = t278;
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
    *(uint8_t*)0x7fff001fee77 = t279;
    *(uint8_t*)0x7fff001fee76 = t280;
    *(uint8_t*)0x7fff001fee75 = t281;
    *(uint8_t*)0x7fff001fee74 = t282;
    *(uint8_t*)0x7fff001fee73 = t283;
    *(uint8_t*)0x7fff001fee72 = t284;
    *(uint8_t*)0x7fff001fee71 = t285;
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
    *(uint8_t*)0x7fff001fee97 = t286;
    *(uint8_t*)0x7fff001fee96 = t287;
    *(uint8_t*)0x7fff001fee95 = t288;
    *(uint8_t*)0x7fff001fee94 = t289;
    *(uint8_t*)0x7fff001fee93 = t290;
    *(uint8_t*)0x7fff001fee92 = t291;
    *(uint8_t*)0x7fff001fee91 = t292;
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
    *(uint8_t*)0x7fff001feecf = t293;
    *(uint8_t*)0x7fff001feece = t294;
    *(uint8_t*)0x7fff001feecd = t295;
    *(uint8_t*)0x7fff001feecc = t296;
    *(uint8_t*)0x7fff001feecb = t297;
    *(uint8_t*)0x7fff001feeca = t298;
    *(uint8_t*)0x7fff001feec9 = t299;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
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
    *(uint8_t*)0x7fff001fef2f = t307;
    *(uint8_t*)0x7fff001fef2e = t308;
    *(uint8_t*)0x7fff001fef2d = t309;
    *(uint8_t*)0x7fff001fef2c = t310;
    *(uint8_t*)0x7fff001fef2b = t311;
    *(uint8_t*)0x7fff001fef2a = t312;
    *(uint8_t*)0x7fff001fef29 = t313;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t314;
    *(uint8_t*)0x7fff001fef3e = t315;
    *(uint8_t*)0x7fff001fef3d = t316;
    *(uint8_t*)0x7fff001fef3c = t317;
    *(uint8_t*)0x7fff001fef3b = t318;
    *(uint8_t*)0x7fff001fef3a = t319;
    *(uint8_t*)0x7fff001fef39 = t320;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef97 = t335;
    *(uint8_t*)0x7fff001fef96 = t336;
    *(uint8_t*)0x7fff001fef95 = t337;
    *(uint8_t*)0x7fff001fef94 = t338;
    *(uint8_t*)0x7fff001fef93 = t339;
    *(uint8_t*)0x7fff001fef92 = t340;
    *(uint8_t*)0x7fff001fef91 = t341;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t342;
    *(uint8_t*)0x7fff001fef9e = t343;
    *(uint8_t*)0x7fff001fef9d = t344;
    *(uint8_t*)0x7fff001fef9c = t345;
    *(uint8_t*)0x7fff001fef9b = t346;
    *(uint8_t*)0x7fff001fef9a = t347;
    *(uint8_t*)0x7fff001fef99 = t348;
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
    *(uint8_t*)0x7fff001fefb7 = t349;
    *(uint8_t*)0x7fff001fefb6 = t350;
    *(uint8_t*)0x7fff001fefb5 = t351;
    *(uint8_t*)0x7fff001fefb4 = t352;
    *(uint8_t*)0x7fff001fefb3 = t353;
    *(uint8_t*)0x7fff001fefb2 = t354;
    *(uint8_t*)0x7fff001fefb1 = t355;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f9155: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b8c4fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b8c50f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14195dfb0: push rbp
    *(uint8_t*)0x7fff001fee37 = t328;
    *(uint8_t*)0x7fff001fee36 = t329;
    *(uint8_t*)0x7fff001fee35 = t330;
    *(uint8_t*)0x7fff001fee34 = t331;
    *(uint8_t*)0x7fff001fee33 = t332;
    *(uint8_t*)0x7fff001fee32 = t333;
    *(uint8_t*)0x7fff001fee31 = t334;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14195dfec: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x740759aa58c09a82;

    // 0x14195e01a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2826;

    // 0x14195e026: mov esi, edi
    *(bytes<0>*)<sym> = t356;

    // 0x14195e028: and esi, edx
    *(bytes<0>*)<sym> = t357;

    // 0x14195e02a: lea eax, [rdi + 0x1c]
    *(bytes<0>*)<sym> = t358;

    // 0x14195e02d: and eax, edx
    *(bytes<0>*)<sym> = t359;

    // 0x14195e032: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t360;
    *(uint8_t*)0x7fff001fedd6 = t361;
    *(uint8_t*)0x7fff001fedd5 = t362;
    *(uint8_t*)0x7fff001fedd4 = t363;
    *(uint8_t*)0x7fff001fedd3 = t364;
    *(uint8_t*)0x7fff001fedd2 = t365;
    *(uint8_t*)0x7fff001fedd1 = t366;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x14195e03a: mov ebx, r8d
    *(bytes<0>*)<sym> = t367;

    // 0x14195e03d: and ebx, edx
    *(bytes<0>*)<sym> = t368;

    // 0x14195e03f: cmp eax, esi
    *(bytes<0>*)<sym> = t369;

    // 0x14195e041: adc r8d, 0
    *(bytes<0>*)<sym> = t370;

    // 0x14195e045: and edx, r8d
    *(bytes<0>*)<sym> = t371;

    // 0x14195e056: cmp edx, ebx
    *(bytes<0>*)<sym> = t372;

    // 0x14195e05c: movzx edx, sil
    *(bytes<0>*)<sym> = t373;
    *(bytes<0>*)<sym> = t374;

    // 0x14195e08b: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x3b5dac28c9d9f0d7;

    // 0x14195e09f: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x3b5dac28c9d9f0d8;

    // 0x14195e0a6: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x29;
    *(uint8_t*)0x7fff001fed7e = 0x62;
    *(uint8_t*)0x7fff001fed7d = 0xa6;
    *(uint8_t*)0x7fff001fed7c = 0xb2;
    *(uint8_t*)0x7fff001fed7b = 0x20;
    *(uint8_t*)0x7fff001fed7a = 0xd3;
    *(uint8_t*)0x7fff001fed79 = 0xc4;
    *(uint64_t*)0x7fff001fed78 = v3078;

    // 0x14195e0b5: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t375;
    *(uint8_t*)0x7fff001fedfe = t376;
    *(uint8_t*)0x7fff001fedfd = t377;
    *(uint8_t*)0x7fff001fedfc = t378;
    *(uint8_t*)0x7fff001fedfb = t379;
    *(uint8_t*)0x7fff001fedfa = t380;
    *(uint8_t*)0x7fff001fedf9 = t381;
    *(uint64_t*)0x7fff001fedf8 = v3093;

    // 0x14195e0bd: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3106;

    // 0x14195e0c5: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t382;
    *(uint8_t*)0x7fff001fecfe = t383;
    *(uint8_t*)0x7fff001fecfd = t384;
    *(uint8_t*)0x7fff001fecfc = t385;
    *(uint8_t*)0x7fff001fecfb = t386;
    *(uint8_t*)0x7fff001fecfa = t387;
    *(uint8_t*)0x7fff001fecf9 = t388;
    *(uint64_t*)0x7fff001fecf8 = v3119;

    // 0x14195e0d3: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t389;
    *(uint8_t*)0x7fff001fecf6 = t390;
    *(uint8_t*)0x7fff001fecf5 = t391;
    *(uint8_t*)0x7fff001fecf4 = t392;
    *(uint8_t*)0x7fff001fecf3 = t393;
    *(uint8_t*)0x7fff001fecf2 = t394;
    *(uint8_t*)0x7fff001fecf1 = t395;
    *(uint64_t*)0x7fff001fecf0 = v3132;

    // 0x14195e0e1: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3145;

    // 0x14195e0ef: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t396;
    *(uint8_t*)0x7fff001fecee = t397;
    *(uint8_t*)0x7fff001feced = t398;
    *(uint8_t*)0x7fff001fecec = t399;
    *(uint8_t*)0x7fff001feceb = t400;
    *(uint8_t*)0x7fff001fecea = t401;
    *(uint8_t*)0x7fff001fece9 = t402;
    *(uint64_t*)0x7fff001fece8 = v3158;

    // 0x14195e0fd: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3171;

    // 0x14195e108: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t403;
    *(uint8_t*)0x7fff001fedee = t404;
    *(uint8_t*)0x7fff001feded = t405;
    *(uint8_t*)0x7fff001fedec = t406;
    *(uint8_t*)0x7fff001fedeb = t407;
    *(uint8_t*)0x7fff001fedea = t408;
    *(uint8_t*)0x7fff001fede9 = t409;
    *(uint64_t*)0x7fff001fede8 = v3184;

    // 0x14195e113: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t410;
    *(uint8_t*)0x7fff001fed86 = t411;
    *(uint8_t*)0x7fff001fed85 = t412;
    *(uint8_t*)0x7fff001fed84 = t413;
    *(uint8_t*)0x7fff001fed83 = t414;
    *(uint8_t*)0x7fff001fed82 = t415;
    *(uint8_t*)0x7fff001fed81 = t416;
    *(uint64_t*)0x7fff001fed80 = v3197;

    // 0x14195e121: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3210;

    // 0x14195e12f: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t417;
    *(uint8_t*)0x7fff001fecd6 = t418;
    *(uint8_t*)0x7fff001fecd5 = t419;
    *(uint8_t*)0x7fff001fecd4 = t420;
    *(uint8_t*)0x7fff001fecd3 = t421;
    *(uint8_t*)0x7fff001fecd2 = t422;
    *(uint8_t*)0x7fff001fecd1 = t423;
    *(uint64_t*)0x7fff001fecd0 = v3223;

    // 0x14195e13d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t424;
    *(uint8_t*)0x7fff001fed96 = t425;
    *(uint8_t*)0x7fff001fed95 = t426;
    *(uint8_t*)0x7fff001fed94 = t427;
    *(uint8_t*)0x7fff001fed93 = t428;
    *(uint8_t*)0x7fff001fed92 = t429;
    *(uint8_t*)0x7fff001fed91 = t430;
    *(uint64_t*)0x7fff001fed90 = v3236;

    // 0x14195e14b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t431;
    *(uint8_t*)0x7fff001fed8e = t432;
    *(uint8_t*)0x7fff001fed8d = t433;
    *(uint8_t*)0x7fff001fed8c = t434;
    *(uint8_t*)0x7fff001fed8b = t435;
    *(uint8_t*)0x7fff001fed8a = t436;
    *(uint8_t*)0x7fff001fed89 = t437;
    *(uint64_t*)0x7fff001fed88 = v3249;

    // 0x14195e16c: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x14195e174: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3281;

    // 0x14195e1b6: cmp r12, r10
    *(bytes<0>*)<sym> = 0x277c452cfcb7892;

    // 0x14195e1f9: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195e201: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195e226: mov dword ptr [rax + rdx], esi
    *(uint8_t*)0x7fff001feccb = 0xd1;
    *(uint8_t*)0x7fff001fecca = 0xa7;
    *(uint8_t*)0x7fff001fecc9 = 0xe6;
    *(uint8_t*)0x7fff001fecc8 = 0x12;
    *(uint32_t*)0x7fff001fecc8 = 0xd1a7e612;

    // 0x14195e25b: mov qword ptr [rdx + r15], rcx
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v3612;

    // 0x14195e28a: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3091;

    // 0x14195e2dc: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x11;
    *(uint8_t*)0x7fff001fece6 = 0x48;
    *(uint8_t*)0x7fff001fece5 = 0x42;
    *(uint8_t*)0x7fff001fece4 = 0xa;
    *(uint8_t*)0x7fff001fece3 = 0x39;
    *(uint8_t*)0x7fff001fece2 = 0x57;
    *(uint8_t*)0x7fff001fece1 = 0xe2;
    *(uint64_t*)0x7fff001fece0 = v3745;

    // 0x14195e2f1: mov qword ptr [r8 + rdx], r11
    *(uint8_t*)0x7fff001ff0bf = t438;
    *(uint8_t*)0x7fff001ff0be = t439;
    *(uint8_t*)0x7fff001ff0bd = t440;
    *(uint8_t*)0x7fff001ff0bc = t441;
    *(uint8_t*)0x7fff001ff0bb = t442;
    *(uint8_t*)0x7fff001ff0ba = t443;
    *(uint8_t*)0x7fff001ff0b9 = t444;
    *(uint64_t*)0x7fff001ff0b8 = v3780;

    // 0x14195e36a: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3374;

    // 0x14195e379: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3930;

    // 0x14195e38d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3963;

    // 0x14195e3f8: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x33;
    *(uint8_t*)0x7fff001fed26 = 0xce;
    *(uint8_t*)0x7fff001fed25 = 0x5a;
    *(uint8_t*)0x7fff001fed24 = 0x20;
    *(uint8_t*)0x7fff001fed23 = 0xa4;
    *(uint8_t*)0x7fff001fed22 = 0x80;
    *(uint8_t*)0x7fff001fed21 = 0xc2;
    *(uint64_t*)0x7fff001fed20 = v4060;

    // 0x14195e446: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195e44f: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195e45e: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x14195e497: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195e4a0: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195e4b6: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195e4c3: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195e519: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4481;

    // 0x14195e583: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x2;
    *(uint8_t*)0x7fff001fed31 = 0x43;
    *(uint64_t*)0x7fff001fed30 = v4624;

    // 0x14195e5ec: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t445;
    *(uint8_t*)0x7fff001fed1e = t446;
    *(uint8_t*)0x7fff001fed1d = t447;
    *(uint8_t*)0x7fff001fed1c = t448;
    *(uint8_t*)0x7fff001fed1b = t449;
    *(uint8_t*)0x7fff001fed1a = t450;
    *(uint8_t*)0x7fff001fed19 = t451;
    *(uint64_t*)0x7fff001fed18 = v4756;

    // 0x14195e615: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4807;

    // 0x14195e65e: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4894;

    // 0x14195e6ab: cmp r10, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x14195e6b2: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5005;

    // 0x14195e6eb: and r9d, esi
    *(bytes<0>*)<sym> = t453;

    // 0x14195e6f1: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t454;
    *(uint8_t*)0x7fff001fed4e = t455;
    *(uint8_t*)0x7fff001fed4d = t456;
    *(uint8_t*)0x7fff001fed4c = t457;
    *(uint8_t*)0x7fff001fed4b = t458;
    *(uint8_t*)0x7fff001fed4a = t459;
    *(uint8_t*)0x7fff001fed49 = t460;
    *(uint64_t*)0x7fff001fed48 = v5065;

    // 0x14195e799: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5257;

    // 0x14195e7e8: cmp r10, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x14195e817: movzx ecx, bl
    *(bytes<0>*)<sym> = t462;
    *(bytes<0>*)<sym> = t463;

    // 0x14195e81a: and r11d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x14195e81d: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t465;
    *(uint8_t*)0x7fff001fee16 = t466;
    *(uint8_t*)0x7fff001fee15 = t467;
    *(uint8_t*)0x7fff001fee14 = t468;
    *(uint8_t*)0x7fff001fee13 = t469;
    *(uint8_t*)0x7fff001fee12 = t470;
    *(uint8_t*)0x7fff001fee11 = t471;
    *(uint64_t*)0x7fff001fee10 = v5414;

    // 0x14195e82b: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t472;
    *(uint8_t*)0x7fff001fed2e = t473;
    *(uint8_t*)0x7fff001fed2d = t474;
    *(uint8_t*)0x7fff001fed2c = t475;
    *(uint8_t*)0x7fff001fed2b = t476;
    *(uint8_t*)0x7fff001fed2a = t477;
    *(uint8_t*)0x7fff001fed29 = t478;
    *(uint64_t*)0x7fff001fed28 = v5443;

    // 0x14195e8e6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x4d;
    *(uint8_t*)0x7fff001fed56 = 0x26;
    *(uint8_t*)0x7fff001fed55 = 0xde;
    *(uint8_t*)0x7fff001fed54 = 0x14;
    *(uint8_t*)0x7fff001fed53 = 0x23;
    *(uint8_t*)0x7fff001fed52 = 0xb5;
    *(uint8_t*)0x7fff001fed51 = 0x31;
    *(uint64_t*)0x7fff001fed50 = v5656;

    // 0x14195e907: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x81;
    *(uint8_t*)0x7fff001fed5e = 0x5b;
    *(uint8_t*)0x7fff001fed5d = 0x39;
    *(uint8_t*)0x7fff001fed5c = 0x14;
    *(uint8_t*)0x7fff001fed5b = 0x3c;
    *(uint8_t*)0x7fff001fed5a = 0xe;
    *(uint8_t*)0x7fff001fed59 = 0xe9;
    *(uint64_t*)0x7fff001fed58 = v5696;

    // 0x14195e94d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xaf;
    *(uint8_t*)0x7fff001fed66 = 0xb8;
    *(uint8_t*)0x7fff001fed65 = 0x66;
    *(uint8_t*)0x7fff001fed64 = 0x48;
    *(uint8_t*)0x7fff001fed63 = 0x15;
    *(uint8_t*)0x7fff001fed62 = 0x9;
    *(uint8_t*)0x7fff001fed61 = 0xf5;
    *(uint64_t*)0x7fff001fed60 = v5776;

    // 0x14195e95d: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xc;

    // 0x14195e979: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5832;

    // 0x14195e9b5: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5912;

    // 0x14195e9c3: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x60;
    *(uint8_t*)0x7fff001fed3e = 0x9;
    *(uint8_t*)0x7fff001fed3d = 0x7b;
    *(uint8_t*)0x7fff001fed3c = 0x33;
    *(uint8_t*)0x7fff001fed3b = 0xc9;
    *(uint8_t*)0x7fff001fed3a = 0x7f;
    *(uint8_t*)0x7fff001fed39 = 0x56;
    *(uint64_t*)0x7fff001fed38 = v5941;

    // 0x14195ea9f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xdc;
    *(uint8_t*)0x7fff001feda6 = 0xbd;
    *(uint8_t*)0x7fff001feda5 = 0xe3;
    *(uint8_t*)0x7fff001feda4 = 0x84;
    *(uint8_t*)0x7fff001feda3 = 0x22;
    *(uint8_t*)0x7fff001feda2 = 0xca;
    *(uint8_t*)0x7fff001feda1 = 0xd0;
    *(uint64_t*)0x7fff001feda0 = v5820;

    // 0x14195eabe: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6224;

    // 0x14195eb0b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc465ad59a090f709;

    // 0x14195eb47: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x6e;
    *(uint8_t*)0x7fff001fed46 = 0x94;
    *(uint8_t*)0x7fff001fed45 = 0x58;
    *(uint8_t*)0x7fff001fed44 = 0x3c;
    *(uint8_t*)0x7fff001fed43 = 0xd;
    *(uint8_t*)0x7fff001fed42 = 0xd1;
    *(uint8_t*)0x7fff001fed41 = 0xbc;
    *(uint64_t*)0x7fff001fed40 = v6394;

    // 0x14195eb85: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6376;

    // 0x14195eb8c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t479;
    *(uint8_t*)0x7fff001fee1e = t480;
    *(uint8_t*)0x7fff001fee1d = t481;
    *(uint8_t*)0x7fff001fee1c = t482;
    *(uint8_t*)0x7fff001fee1b = t483;
    *(uint8_t*)0x7fff001fee1a = t484;
    *(uint8_t*)0x7fff001fee19 = t485;
    *(uint64_t*)0x7fff001fee18 = v6497;

    // 0x14195ebc3: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t486;
    *(uint8_t*)0x7fff001fed6e = t487;
    *(uint8_t*)0x7fff001fed6d = t488;
    *(uint8_t*)0x7fff001fed6c = t489;
    *(uint8_t*)0x7fff001fed6b = t490;
    *(uint8_t*)0x7fff001fed6a = t491;
    *(uint8_t*)0x7fff001fed69 = t492;
    *(uint64_t*)0x7fff001fed68 = v6557;

    // 0x14195ebd8: mov edx, r10d
    *(bytes<0>*)<sym> = t493;

    // 0x14195ebdb: and edx, 0x3c73e0f9
    *(bytes<0>*)<sym> = t494;

    // 0x14195ec15: and r10d, 0x6d0484d1
    *(bytes<0>*)<sym> = t495;

    // 0x14195ec1c: cmp rsi, r9
    *(bytes<0>*)<sym> = t496;

    // 0x14195ec1f: adc edx, 0
    *(bytes<0>*)<sym> = t497;

    // 0x14195ec25: cmp rsi, rcx
    *(bytes<0>*)<sym> = t498;

    // 0x14195ec28: sbb edx, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x14195ec2b: add edx, 0x36824268
    *(bytes<0>*)<sym> = t500;

    // 0x14195ed15: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6975;

    // 0x14195ed5f: mov qword ptr [r15 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x43;
    *(uint64_t*)0x7fff001ff008 = v7063;

    // 0x14195ed79: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195ede7: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7231;

    // 0x14195edee: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7249;

    // 0x14195edfa: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t501;
    *(uint8_t*)0x7fff001fedde = t502;
    *(uint8_t*)0x7fff001feddd = t503;
    *(uint8_t*)0x7fff001feddc = t504;
    *(uint8_t*)0x7fff001feddb = t469;
    *(uint8_t*)0x7fff001fedda = t470;
    *(uint8_t*)0x7fff001fedd9 = t471;
    *(uint64_t*)0x7fff001fedd8 = v7269;

    // 0x14195ee71: mov qword ptr [rsi], rbx
    *(uint8_t*)0x7fff001fee47 = t505;
    *(uint8_t*)0x7fff001fee46 = t506;
    *(uint8_t*)0x7fff001fee45 = t507;
    *(uint8_t*)0x7fff001fee44 = t508;
    *(uint8_t*)0x7fff001fee43 = t509;
    *(uint8_t*)0x7fff001fee42 = t510;
    *(uint8_t*)0x7fff001fee41 = t511;
    *(uint64_t*)0x7fff001fee40 = v7391;

    // 0x14195ee74: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t512;
    *(uint8_t*)0x7fff001fee4e = t513;
    *(uint8_t*)0x7fff001fee4d = t514;
    *(uint8_t*)0x7fff001fee4c = t515;
    *(uint8_t*)0x7fff001fee4b = t516;
    *(uint8_t*)0x7fff001fee4a = t517;
    *(uint8_t*)0x7fff001fee49 = t518;
    *(uint64_t*)0x7fff001fee48 = v7166;

    // 0x14195ee78: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t519;
    *(uint8_t*)0x7fff001fee76 = t520;
    *(uint8_t*)0x7fff001fee75 = t521;
    *(uint8_t*)0x7fff001fee74 = t522;
    *(uint8_t*)0x7fff001fee73 = t523;
    *(uint8_t*)0x7fff001fee72 = t524;
    *(uint8_t*)0x7fff001fee71 = t525;
    *(uint64_t*)0x7fff001fee70 = v7219;

    // 0x14195ee7c: mov qword ptr [rsi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t526;
    *(uint8_t*)0x7fff001fee96 = t527;
    *(uint8_t*)0x7fff001fee95 = t528;
    *(uint8_t*)0x7fff001fee94 = t529;
    *(uint8_t*)0x7fff001fee93 = t530;
    *(uint8_t*)0x7fff001fee92 = t531;
    *(uint8_t*)0x7fff001fee91 = t532;
    *(uint64_t*)0x7fff001fee90 = v7326;

    // 0x14195ee80: mov qword ptr [rsi + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t533;
    *(uint8_t*)0x7fff001feece = t534;
    *(uint8_t*)0x7fff001feecd = t535;
    *(uint8_t*)0x7fff001feecc = t536;
    *(uint8_t*)0x7fff001feecb = t537;
    *(uint8_t*)0x7fff001feeca = t538;
    *(uint8_t*)0x7fff001feec9 = t539;
    *(uint64_t*)0x7fff001feec8 = v7354;

    // 0x14195ee8d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14195ee90: mov eax, edi
    *(bytes<0>*)<sym> = t540;

    // 0x14195eeb0: mov qword ptr [rsi + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7490;

    // 0x14195eed2: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t541;
    *(uint8_t*)0x7fff001fef2e = t542;
    *(uint8_t*)0x7fff001fef2d = t543;
    *(uint8_t*)0x7fff001fef2c = t544;
    *(uint8_t*)0x7fff001fef2b = t545;
    *(uint8_t*)0x7fff001fef2a = t546;
    *(uint8_t*)0x7fff001fef29 = t547;
    *(uint64_t*)0x7fff001fef28 = v7527;

    // 0x14195ef30: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t548;
    *(uint8_t*)0x7fff001fedc6 = t549;
    *(uint8_t*)0x7fff001fedc5 = t550;
    *(uint8_t*)0x7fff001fedc4 = t551;
    *(uint8_t*)0x7fff001fedc3 = t552;
    *(uint8_t*)0x7fff001fedc2 = t553;
    *(uint8_t*)0x7fff001fedc1 = t554;
    *(uint64_t*)0x7fff001fedc0 = v7604;

    // 0x14195efa7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t555;
    *(uint8_t*)0x7fff001fede6 = t556;
    *(uint8_t*)0x7fff001fede5 = t557;
    *(uint8_t*)0x7fff001fede4 = t558;
    *(uint8_t*)0x7fff001fede3 = t559;
    *(uint8_t*)0x7fff001fede2 = t560;
    *(uint8_t*)0x7fff001fede1 = t561;
    *(uint64_t*)0x7fff001fede0 = v7707;

    // 0x14195efbf: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t562;
    *(uint8_t*)0x7fff001fee16 = t563;
    *(uint8_t*)0x7fff001fee15 = t564;
    *(uint8_t*)0x7fff001fee14 = t565;
    *(uint8_t*)0x7fff001fee13 = t566;
    *(uint8_t*)0x7fff001fee12 = t567;
    *(uint8_t*)0x7fff001fee11 = t568;
    *(uint64_t*)0x7fff001fee10 = v7740;

    // 0x14195f031: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t569;
    *(uint8_t*)0x7fff001fef36 = t570;
    *(uint8_t*)0x7fff001fef35 = t571;
    *(uint8_t*)0x7fff001fef34 = t572;
    *(uint8_t*)0x7fff001fef33 = t573;
    *(uint8_t*)0x7fff001fef32 = t574;
    *(uint8_t*)0x7fff001fef31 = t575;
    *(uint64_t*)0x7fff001fef30 = v7899;

    // 0x14195f081: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t576;
    *(uint8_t*)0x7fff001fef46 = t577;
    *(uint8_t*)0x7fff001fef45 = t578;
    *(uint8_t*)0x7fff001fef44 = t579;
    *(uint8_t*)0x7fff001fef43 = t580;
    *(uint8_t*)0x7fff001fef42 = t581;
    *(uint8_t*)0x7fff001fef41 = t582;
    *(uint64_t*)0x7fff001fef40 = v7978;

    // 0x14195f0d5: mov qword ptr [r12 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8052;

    // 0x14195f100: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t583;
    *(uint8_t*)0x7fff001fef66 = t584;
    *(uint8_t*)0x7fff001fef65 = t585;
    *(uint8_t*)0x7fff001fef64 = t586;
    *(uint8_t*)0x7fff001fef63 = t587;
    *(uint8_t*)0x7fff001fef62 = t588;
    *(uint8_t*)0x7fff001fef61 = t589;
    *(uint64_t*)0x7fff001fef60 = v8083;

    // 0x14195f12b: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t590;
    *(uint8_t*)0x7fff001fef96 = t591;
    *(uint8_t*)0x7fff001fef95 = t592;
    *(uint8_t*)0x7fff001fef94 = t593;
    *(uint8_t*)0x7fff001fef93 = t594;
    *(uint8_t*)0x7fff001fef92 = t595;
    *(uint8_t*)0x7fff001fef91 = t596;
    *(uint64_t*)0x7fff001fef90 = v8114;

    // 0x14195f1d7: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t597;
    *(uint8_t*)0x7fff001fefb6 = t598;
    *(uint8_t*)0x7fff001fefb5 = t599;
    *(uint8_t*)0x7fff001fefb4 = t600;
    *(uint8_t*)0x7fff001fefb3 = t601;
    *(uint8_t*)0x7fff001fefb2 = t602;
    *(uint8_t*)0x7fff001fefb1 = t603;
    *(uint64_t*)0x7fff001fefb0 = v8263;

    // 0x14195f21e: mov qword ptr [r12 + 0x198], r11
    *(uint8_t*)0x7fff001fefdf = t604;
    *(uint8_t*)0x7fff001fefde = t605;
    *(uint8_t*)0x7fff001fefdd = t606;
    *(uint8_t*)0x7fff001fefdc = t607;
    *(uint8_t*)0x7fff001fefdb = t608;
    *(uint8_t*)0x7fff001fefda = t609;
    *(uint8_t*)0x7fff001fefd9 = t610;
    *(uint64_t*)0x7fff001fefd8 = v8346;

    // 0x140402880: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x140402885;

    // 0x14040288d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x140402891;

    // 0x140024387: push r15
    *(uint8_t*)0x7fff001feff7 = t611;
    *(uint8_t*)0x7fff001feff6 = t612;
    *(uint8_t*)0x7fff001feff5 = t613;
    *(uint8_t*)0x7fff001feff4 = t614;
    *(uint8_t*)0x7fff001feff3 = t615;
    *(uint8_t*)0x7fff001feff2 = t616;
    *(uint8_t*)0x7fff001feff1 = t617;
    *(uint64_t*)0x7fff001feff0 = v8523;

    // 0x140024389: push r14
    *(uint8_t*)0x7fff001fefef = t618;
    *(uint8_t*)0x7fff001fefee = t619;
    *(uint8_t*)0x7fff001fefed = t620;
    *(uint8_t*)0x7fff001fefec = t621;
    *(uint8_t*)0x7fff001fefeb = t622;
    *(uint8_t*)0x7fff001fefea = t623;
    *(uint8_t*)0x7fff001fefe9 = t624;
    *(uint64_t*)0x7fff001fefe8 = v8499;

    // 0x14002438b: push rsi
    *(uint8_t*)0x7fff001fefe7 = t625;
    *(uint8_t*)0x7fff001fefe6 = t626;
    *(uint8_t*)0x7fff001fefe5 = t627;
    *(uint8_t*)0x7fff001fefe4 = t628;
    *(uint8_t*)0x7fff001fefe3 = t629;
    *(uint8_t*)0x7fff001fefe2 = t630;
    *(uint8_t*)0x7fff001fefe1 = t631;
    *(uint64_t*)0x7fff001fefe0 = v8507;

    // 0x14002438c: push rdi
    *(uint8_t*)0x7fff001fefdf = t632;
    *(uint8_t*)0x7fff001fefde = t633;
    *(uint8_t*)0x7fff001fefdd = t634;
    *(uint8_t*)0x7fff001fefdc = t635;
    *(uint8_t*)0x7fff001fefdb = t636;
    *(uint8_t*)0x7fff001fefda = t637;
    *(uint8_t*)0x7fff001fefd9 = t638;
    *(uint64_t*)0x7fff001fefd8 = v8539;

    // 0x14002438d: push rbx
    *(uint8_t*)0x7fff001fefd7 = t639;
    *(uint8_t*)0x7fff001fefd6 = t640;
    *(uint8_t*)0x7fff001fefd5 = t641;
    *(uint8_t*)0x7fff001fefd4 = t642;
    *(uint8_t*)0x7fff001fefd3 = t643;
    *(uint8_t*)0x7fff001fefd2 = t644;
    *(uint8_t*)0x7fff001fefd1 = t645;
    *(uint64_t*)0x7fff001fefd0 = v8537;

    // 0x1400243ca: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fefcf = t646;
    *(uint8_t*)0x7fff001fefce = t647;
    *(uint8_t*)0x7fff001fefcd = t648;
    *(uint8_t*)0x7fff001fefcc = t649;
    *(uint8_t*)0x7fff001fefcb = t650;
    *(uint8_t*)0x7fff001fefca = t651;
    *(uint8_t*)0x7fff001fefc9 = t652;
    *(uint64_t*)0x7fff001fefc8 = v8639;

    // 0x1400243cf: test rax, rax
    *(bytes<0>*)<sym> = v8639;

    // 0x1400243fd: mov word ptr [rdx], cx
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint16_t*)0x7fff001fefc0 = 0x0;

    // 0x140024400: mov word ptr [rdx + 2], ax
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint16_t*)0x7fff001fefc2 = 0x0;

    // 0x14002444c: call r10
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x2;
    *(uint8_t*)0x7fff001fef79 = 0x44;
    *(uint64_t*)0x7fff001fef78 = 0x14002444f;

    // 0x6d775dfda8a64bd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x6d775dfda8a64bd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x6d775dfda8a64bd8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x6d775dfda8a64bda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x6d775dfda8a64bdc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x6d775dfda8a64bde: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x6d775dfda8a64be0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x6d775dfda8a64be2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x6d775dfda8a64be4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x6d775dfda8a64be6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x6d775dfda8a64be8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x6d775dfda8a64bea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x6d775dfda8a64bec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x6d775dfda8a64bee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x6d775dfda8a64bf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x6d775dfda8a64bf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x6d775dfda8a64bf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x6d775dfda8a64bf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x6d775dfda8a64bf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x6d775dfda8a64bfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x6d775dfda8a64bfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x6d775dfda8a64bfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x6d775dfda8a64c00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x6d775dfda8a64c02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x6d775dfda8a64c04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x6d775dfda8a64c06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x6d775dfda8a64c08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x6d775dfda8a64c0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x6d775dfda8a64c0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x6d775dfda8a64c0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x6d775dfda8a64c10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x6d775dfda8a64c12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x6d775dfda8a64c14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x6d775dfda8a64c16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x6d775dfda8a64c18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x6d775dfda8a64c1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x6d775dfda8a64c1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x6d775dfda8a64c1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x6d775dfda8a64c20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x6d775dfda8a64c22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x6d775dfda8a64c24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x6d775dfda8a64c26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x6d775dfda8a64c28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;
```
