# Devirtualized pseudocode — chain bdll_1803b953c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b953c` |
| seed | `0x449fadcf630b04eb` |
| insns_emulated | `3745` |
| expected_insns | `4469` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe87766c431a4baa8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1160 |
| raw mem_writes | 6259 |
| stmts after lifting | 2609 |
| constant-only writes before fold | 1451 |
| constant-only writes after fold  | 1451 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 753 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0xb6c7d6439208e364
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0xbc95c03ab3e81620
   rsp = 0x7fff001fefa8
   rip = 0xe87766c431a4baaa
```

## CSE common sub-expressions

```
    t1 = (v3854 - v3858)
    t2 = (v3952 - v3858)
    t3 = (v3956 + v3923)
    t4 = (v3984 + v3976)
    t5 = (v3986 + v3994)
    t6 = (v4206 & v4208)
    t7 = (v4210 + v4210)
    t8 = (v4208 + v4193)
    t9 = (v4225 - v4217)
   t10 = (v4227 & v4243)
   t11 = (v4268 >> 0x28)
   t12 = (v4284 >> 0x27)
   t13 = zext<?>(v4293)
   t14 = zext<?>(v4309)
   t15 = (v4229 & v4243)
   t16 = zext<?>(v4335)
   t17 = (v4336 << 0x28)
   t18 = (v4344 | v4318)
   t19 = (v4506 & v4208)
   t20 = (v4508 + v4508)
   t21 = (v4493 + v4208)
   t22 = (v4523 - v4515)
   t23 = (v4535 >> 0x27)
   t24 = zext<?>(v4544)
   t25 = (v4569 & v4325)
   t26 = (v4525 & v4325)
   t27 = (v4585 >> 0x28)
   t28 = zext<?>(v4602)
   t29 = (v4527 & v4325)
   t30 = zext<?>(v4626)
   t31 = (v4641 ^ v4637)
   t32 = (v4643 * v4637)
   t33 = (v4654 >> 0x3c)
   t34 = (v4663 >> 0x20)
   t35 = (v4665 >> (zext<64>(extract<7:0>(v4656)) & 0x3f))
   t36 = (v4635 << 0x28)
   t37 = (v4679 | v4611)
   t38 = (v4672 ^ v4650)
   t39 = (v4704 * v4637)
   t40 = (v4717 ^ v4715)
   t41 = (v4719 * v4715)
   t42 = (v4730 >> 0x3c)
   t43 = (v4739 >> 0x20)
   t44 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t45 = (v4757 ^ v4755)
   t46 = (v4759 * v4755)
   t47 = (v4770 >> 0x3c)
   t48 = (v4779 >> 0x20)
   t49 = (v4781 >> (zext<64>(extract<7:0>(v4772)) & 0x3f))
   t50 = (v4748 ^ v4726)
   t51 = (v4795 * v4715)
   t52 = (v4788 ^ v4766)
   t53 = (v4806 * v4755)
   t54 = (v4711 ^ v4802)
   t55 = (v4835 + v4817)
   t56 = (v4813 ^ v4802)
   t57 = (v4852 ^ v4845)
   t58 = concat(0x0, ((v4866 == 0) ? 0x1 : 0x0))
   t59 = (v4883 ^ v4881)
   t60 = (v4885 * v4881)
   t61 = (v4896 >> 0x3c)
   t62 = (v4905 >> 0x20)
   t63 = (v4907 >> (zext<64>(extract<7:0>(v4898)) & 0x3f))
   t64 = (v4914 ^ v4892)
   t65 = (v4921 * v4881)
   t66 = (v4928 ^ v4802)
   t67 = (v4939 ^ v4932)
   t68 = concat(0x0, ((v4953 == 0) ? 0x1 : 0x0))
   t69 = (v4948 | v4861)
   t70 = concat(0x0, ((v4980 == 1) ? 0x1 : 0x0))
   t71 = (v4986 ^ v4984)
   t72 = (v4988 * v4984)
   t73 = (v4999 >> 0x3c)
   t74 = (v5008 >> 0x20)
   t75 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
   t76 = (v5017 ^ v4995)
   t77 = (v5024 * v4984)
   t78 = (v5031 ^ v4802)
   t79 = concat(0x0, ((v5064 == 0) ? 0x1 : 0x0))
   t80 = concat(0x0, ((v5064 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v5125)
   t82 = (v4837 * v5126)
   t83 = (v5512 - v5206)
   t84 = (v5527 + v5519)
   t85 = (v5537 + v5206)
   t86 = (v5845 - v5541)
   t87 = (v5961 - v5959)
   t88 = (v5982 + v5963)
   t89 = (v6006 - v5541)
   t90 = (v6073 - v5959)
   t91 = (v6183 + v6133)
   t92 = (v6569 - v5959)
   t93 = (v6603 + v6595)
   t94 = (v5541 + v2974)
   t95 = (v6789 & v6791)
   t96 = (v6793 + v6793)
   t97 = (v6781 + v6791)
   t98 = (v6808 - v6800)
   t99 = (v6791 >> 0x25)
  t100 = zext<?>(v6842)
  t101 = (v6810 & v6850)
  t102 = (v6820 >> 0x26)
  t103 = zext<?>(v6888)
  t104 = (v6812 & v6850)
  t105 = zext<?>(v6912)
  t106 = (v6913 << 0x26)
  t107 = (v6921 | v6897)
  t108 = (v6985 * v6987)
  t109 = (v6987 - v6928)
  t110 = (v6989 - v6928)
  t111 = (0xca61 + (v7129 + v6693))
  t112 = (v7182 - v7184)
  t113 = (v7198 - v7184)
  t114 = (v7200 - v7194)
  t115 = (v7230 * v7184)
  t116 = (v7236 * v7184)
  t117 = (v7222 + v7184)
  t118 = (v7232 - v7222)
  t119 = (v7238 - v7222)
  t120 = -(v7222)
  t121 = (v7368 * v7370)
  t122 = (v7370 - v7376)
  t123 = (v7372 - v7376)
  t124 = (v7386 + v7376)
  t125 = (v7448 - v7386)
  t126 = (v7498 - v6928)
  t127 = -(v6928)
  t128 = (v7577 | v4868)
  t129 = (v7586 | v7579)
  t130 = (v7588 | v7595)
  t131 = (v7621 * v7615)
  t132 = (v7629 * v7627)
  t133 = (v7631 + v7617)
  t134 = (v7623 * v7611)
  t135 = (v7665 + v7643)
  t136 = (v7673 + v7643)
  t137 = (v7175 - v7747)
  t138 = (v7761 * v7747)
  t139 = (v7763 - v7757)
  t140 = (v7747 + v7779)
  t141 = -(v7779)
  t142 = (v7968 * v7970)
  t143 = (v7604 * v7970)
  t144 = (v7982 * v7980)
  t145 = (v7984 + v7972)
  t146 = (v7976 * v7966)
  t147 = (v8000 - v2792)
  t148 = (v8010 * v8002)
  t149 = (v8016 + v8012)
  t150 = (v7970 * v7980)
  t151 = (v8018 + v7996)
  t152 = (v8026 + v7996)
  t153 = (v8304 + v4817)
  t154 = (v8312 * v8330)
  t155 = (v8302 - v8332)
  t156 = (v8354 + v8346)
  t157 = (v8322 + v8372)
  t158 = (v8410 + v8402)
  t159 = (v8434 + v8426)
  t160 = (v8436 + v6073)
  t161 = (v8372 + v6551)
  t162 = (v8490 + v8482)
  t163 = (v8524 + v8516)
  t164 = (v8572 * v8330)
  t165 = (v8584 + v8580)
  t166 = (v8580 - v8594)
  t167 = (v8606 + v8598)
  t168 = (v8628 + v8620)
  t169 = (v8330 * v8642)
  t170 = (v8642 + v8648)
  t171 = (v8678 + v8670)
  t172 = (v8702 + v8700)
  t173 = (v8644 + v2991)
  t174 = (v8716 + v8594)
  t175 = (v8772 + v8764)
  t176 = (v8774 + v7131)
  t177 = (v8968 * v8966)
  t178 = (v8974 >> 0x20)
  t179 = (v8983 >> 0x3c)
  t180 = (v8976 >> (zext<64>(extract<7:0>(v8985)) & 0x3f))
  t181 = (v8992 ^ v8970)
  t182 = (v9001 * v8966)
  t183 = (v9008 ^ v8964)
  t184 = (v9019 * v9012)
  t185 = -(v9021)
  t186 = (v9037 * v9012)
  t187 = -(v9039)
  t188 = (v9055 * v9012)
  t189 = -(v9057)
  t190 = (v9073 * v9012)
  t191 = (v9079 ^ v8964)
  t192 = (v9081 ^ v9075)
  t193 = (v9095 * v9012)
  t194 = (v9101 - v9097)
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2049)
  t224 = extract<55:48>(v2049)
  t225 = extract<47:40>(v2049)
  t226 = extract<39:32>(v2049)
  t227 = extract<31:24>(v2049)
  t228 = extract<23:16>(v2049)
  t229 = extract<15:8>(v2049)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2247)
  t252 = extract<55:48>(v2247)
  t253 = extract<47:40>(v2247)
  t254 = extract<39:32>(v2247)
  t255 = extract<31:24>(v2247)
  t256 = extract<23:16>(v2247)
  t257 = extract<15:8>(v2247)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v3004)
  t280 = extract<55:48>(v3004)
  t281 = extract<47:40>(v3004)
  t282 = extract<39:32>(v3004)
  t283 = extract<31:24>(v3004)
  t284 = extract<23:16>(v3004)
  t285 = extract<15:8>(v3004)
  t286 = extract<63:56>(v3017)
  t287 = extract<55:48>(v3017)
  t288 = extract<47:40>(v3017)
  t289 = extract<39:32>(v3017)
  t290 = extract<31:24>(v3017)
  t291 = extract<23:16>(v3017)
  t292 = extract<15:8>(v3017)
  t293 = extract<63:56>(v3043)
  t294 = extract<55:48>(v3043)
  t295 = extract<47:40>(v3043)
  t296 = extract<39:32>(v3043)
  t297 = extract<31:24>(v3043)
  t298 = extract<23:16>(v3043)
  t299 = extract<15:8>(v3043)
  t300 = extract<63:56>(v3056)
  t301 = extract<55:48>(v3056)
  t302 = extract<47:40>(v3056)
  t303 = extract<39:32>(v3056)
  t304 = extract<31:24>(v3056)
  t305 = extract<23:16>(v3056)
  t306 = extract<15:8>(v3056)
  t307 = extract<63:56>(v3069)
  t308 = extract<55:48>(v3069)
  t309 = extract<47:40>(v3069)
  t310 = extract<39:32>(v3069)
  t311 = extract<31:24>(v3069)
  t312 = extract<23:16>(v3069)
  t313 = extract<15:8>(v3069)
  t314 = extract<63:56>(v3095)
  t315 = extract<55:48>(v3095)
  t316 = extract<47:40>(v3095)
  t317 = extract<39:32>(v3095)
  t318 = extract<31:24>(v3095)
  t319 = extract<23:16>(v3095)
  t320 = extract<15:8>(v3095)
  t321 = extract<63:56>(v3108)
  t322 = extract<55:48>(v3108)
  t323 = extract<47:40>(v3108)
  t324 = extract<39:32>(v3108)
  t325 = extract<31:24>(v3108)
  t326 = extract<23:16>(v3108)
  t327 = extract<15:8>(v3108)
  t328 = extract<63:56>(v3134)
  t329 = extract<55:48>(v3134)
  t330 = extract<47:40>(v3134)
  t331 = extract<39:32>(v3134)
  t332 = extract<31:24>(v3134)
  t333 = extract<23:16>(v3134)
  t334 = extract<15:8>(v3134)
  t335 = (0xc0 & extract<31:0>(v4286))
  t336 = (v4252 - v4245)
  t337 = ((0x60 + extract<31:0>(v4270)) + zext<?>(v4303))
  t338 = (v4252 - v4318)
  t339 = (v4309 - (v4293 + zext<?>(v4329)))
  t340 = extract<63:56>(v4351)
  t341 = extract<55:48>(v4351)
  t342 = extract<47:40>(v4351)
  t343 = extract<39:32>(v4351)
  t344 = extract<31:24>(v4351)
  t345 = extract<23:16>(v4351)
  t346 = extract<15:8>(v4351)
  t347 = extract<63:56>(v4493)
  t348 = extract<55:48>(v4493)
  t349 = extract<47:40>(v4493)
  t350 = extract<39:32>(v4493)
  t351 = extract<31:24>(v4493)
  t352 = extract<23:16>(v4493)
  t353 = extract<15:8>(v4493)
  t354 = (extract<31:0>(v4537) & extract<31:0>(v4286))
  t355 = (v4578 - v4571)
  t356 = ((extract<31:0>(v4587) + extract<31:0>(v4270)) + zext<?>(v4596))
  t357 = (v4578 - v4611)
  t358 = (v4602 - (v4544 + zext<?>(v4620)))
  t359 = extract<63:56>(v4686)
  t360 = extract<55:48>(v4686)
  t361 = extract<47:40>(v4686)
  t362 = extract<39:32>(v4686)
  t363 = extract<31:24>(v4686)
  t364 = extract<23:16>(v4686)
  t365 = extract<15:8>(v4686)
  t366 = extract<63:56>(v4817)
  t367 = extract<55:48>(v4817)
  t368 = extract<47:40>(v4817)
  t369 = extract<39:32>(v4817)
  t370 = extract<31:24>(v4817)
  t371 = extract<23:16>(v4817)
  t372 = extract<15:8>(v4817)
  t373 = (v5035 - v5042)
  t374 = (extract<31:0>(v5081) & extract<31:0>(v4982))
  t375 = extract<63:56>(v5126)
  t376 = extract<55:48>(v5126)
  t377 = extract<47:40>(v5126)
  t378 = extract<39:32>(v5126)
  t379 = extract<31:24>(v5125)
  t380 = extract<23:16>(v5125)
  t381 = extract<15:8>(v5125)
  t382 = extract<63:56>(v5959)
  t383 = extract<55:48>(v5959)
  t384 = extract<47:40>(v5959)
  t385 = extract<39:32>(v5959)
  t386 = extract<31:24>(v5959)
  t387 = extract<23:16>(v5959)
  t388 = extract<15:8>(v5959)
  t389 = (extract<31:0>(v6829) & 0x5e4ae01)
  t390 = (v6859 - v6852)
  t391 = ((0x2f25700 + extract<31:0>(v6866)) + zext<?>(v6882))
  t392 = (v6859 - v6897)
  t393 = (v6888 - (v6842 + zext<?>(v6906)))
  t394 = extract<63:56>(v7116)
  t395 = extract<55:48>(v7116)
  t396 = extract<47:40>(v7116)
  t397 = extract<39:32>(v7116)
  t398 = extract<31:24>(v7116)
  t399 = extract<23:16>(v7116)
  t400 = extract<15:8>(v7116)
  t401 = extract<63:56>(v7131)
  t402 = extract<55:48>(v7131)
  t403 = extract<47:40>(v7131)
  t404 = extract<39:32>(v7131)
  t405 = extract<31:24>(v7131)
  t406 = extract<23:16>(v7131)
  t407 = extract<15:8>(v7131)
  t408 = extract<63:56>(v7033)
  t409 = extract<55:48>(v7033)
  t410 = extract<47:40>(v7033)
  t411 = extract<39:32>(v7033)
  t412 = extract<31:24>(v7033)
  t413 = extract<23:16>(v7033)
  t414 = extract<15:8>(v7033)
  t415 = extract<63:56>(v7320)
  t416 = extract<55:48>(v7320)
  t417 = extract<47:40>(v7320)
  t418 = extract<39:32>(v7320)
  t419 = extract<31:24>(v7320)
  t420 = extract<23:16>(v7320)
  t421 = extract<15:8>(v7320)
  t422 = extract<63:56>(v7500)
  t423 = extract<55:48>(v7500)
  t424 = extract<47:40>(v7500)
  t425 = extract<39:32>(v7500)
  t426 = extract<31:24>(v7500)
  t427 = extract<23:16>(v7500)
  t428 = extract<15:8>(v7500)
  t429 = extract<63:56>(v7558)
  t430 = extract<55:48>(v7558)
  t431 = extract<47:40>(v7558)
  t432 = extract<39:32>(v7558)
  t433 = extract<31:24>(v7558)
  t434 = extract<23:16>(v7558)
  t435 = extract<15:8>(v7558)
  t436 = extract<63:56>(v7726)
  t437 = extract<55:48>(v7726)
  t438 = extract<47:40>(v7726)
  t439 = extract<39:32>(v7726)
  t440 = extract<31:24>(v7726)
  t441 = extract<23:16>(v7726)
  t442 = extract<15:8>(v7726)
  t443 = extract<63:56>(v7814)
  t444 = extract<55:48>(v7814)
  t445 = extract<47:40>(v7814)
  t446 = extract<39:32>(v7814)
  t447 = extract<31:24>(v7814)
  t448 = extract<23:16>(v7814)
  t449 = extract<15:8>(v7814)
  t450 = extract<63:56>(v7878)
  t451 = extract<55:48>(v7878)
  t452 = extract<47:40>(v7878)
  t453 = extract<39:32>(v7878)
  t454 = extract<31:24>(v7878)
  t455 = extract<23:16>(v7878)
  t456 = extract<15:8>(v7878)
  t457 = extract<63:56>(v8072)
  t458 = extract<55:48>(v8072)
  t459 = extract<47:40>(v8072)
  t460 = extract<39:32>(v8072)
  t461 = extract<31:24>(v8072)
  t462 = extract<23:16>(v8072)
  t463 = extract<15:8>(v8072)
  t464 = extract<63:56>(v8540)
  t465 = extract<55:48>(v8540)
  t466 = extract<47:40>(v8540)
  t467 = extract<39:32>(v8540)
  t468 = extract<31:24>(v8540)
  t469 = extract<23:16>(v8540)
  t470 = extract<15:8>(v8540)
  t471 = extract<63:56>(v8840)
  t472 = extract<55:48>(v8840)
  t473 = extract<47:40>(v8840)
  t474 = extract<39:32>(v8840)
  t475 = extract<31:24>(v8840)
  t476 = extract<23:16>(v8840)
  t477 = extract<15:8>(v8840)
  t478 = extract<63:56>(v8844)
  t479 = extract<55:48>(v8844)
  t480 = extract<47:40>(v8844)
  t481 = extract<39:32>(v8844)
  t482 = extract<31:24>(v8844)
  t483 = extract<23:16>(v8844)
  t484 = extract<15:8>(v8844)
  t485 = extract<63:56>(v8860)
  t486 = extract<55:48>(v8860)
  t487 = extract<47:40>(v8860)
  t488 = extract<39:32>(v8860)
  t489 = extract<31:24>(v8860)
  t490 = extract<23:16>(v8860)
  t491 = extract<15:8>(v8860)
  t492 = extract<63:56>(v8818)
  t493 = extract<55:48>(v8818)
  t494 = extract<47:40>(v8818)
  t495 = extract<39:32>(v8818)
  t496 = extract<31:24>(v8818)
  t497 = extract<23:16>(v8818)
  t498 = extract<15:8>(v8818)
  t499 = extract<63:56>(v8852)
  t500 = extract<55:48>(v8852)
  t501 = extract<47:40>(v8852)
  t502 = extract<39:32>(v8852)
  t503 = extract<31:24>(v8852)
  t504 = extract<23:16>(v8852)
  t505 = extract<15:8>(v8852)
  t506 = extract<7:0>(v9097)
  t507 = (0x2 * extract<7:0>(v9097))
  t508 = (0x3 * extract<7:0>(v9097))
  t509 = (0x4 * extract<7:0>(v9097))
  t510 = (0x5 * extract<7:0>(v9097))
  t511 = (0x6 * extract<7:0>(v9097))
  t512 = (0x7 * extract<7:0>(v9097))
  t513 = (0x8 * extract<7:0>(v9097))
  t514 = (0x9 * extract<7:0>(v9097))
  t515 = (0xa * extract<7:0>(v9097))
  t516 = (0xb * extract<7:0>(v9097))
  t517 = (0xc * extract<7:0>(v9097))
  t518 = (0xd * extract<7:0>(v9097))
  t519 = (0xe * extract<7:0>(v9097))
  t520 = (0xf * extract<7:0>(v9097))
  t521 = (0x10 * extract<7:0>(v9097))
  t522 = (0x11 * extract<7:0>(v9097))
  t523 = (0x12 * extract<7:0>(v9097))
  t524 = (0x13 * extract<7:0>(v9097))
  t525 = (0x14 * extract<7:0>(v9097))
  t526 = (0x15 * extract<7:0>(v9097))
  t527 = (0x16 * extract<7:0>(v9097))
  t528 = (0x17 * extract<7:0>(v9097))
  t529 = (0x18 * extract<7:0>(v9097))
  t530 = (0x19 * extract<7:0>(v9097))
  t531 = (0x1a * extract<7:0>(v9097))
  t532 = (0x1b * extract<7:0>(v9097))
  t533 = (0x1c * extract<7:0>(v9097))
  t534 = (0x1d * extract<7:0>(v9097))
  t535 = (0x1e * extract<7:0>(v9097))
  t536 = (0x1f * extract<7:0>(v9097))
  t537 = (0x20 * extract<7:0>(v9097))
  t538 = (0x21 * extract<7:0>(v9097))
  t539 = (0x22 * extract<7:0>(v9097))
  t540 = (0x23 * extract<7:0>(v9097))
  t541 = (0x24 * extract<7:0>(v9097))
  t542 = (0x25 * extract<7:0>(v9097))
  t543 = (0x26 * extract<7:0>(v9097))
  t544 = (0x27 * extract<7:0>(v9097))
  t545 = (0x28 * extract<7:0>(v9097))
  t546 = (0x29 * extract<7:0>(v9097))
  t547 = (0x2a * extract<7:0>(v9097))
  t548 = (0x2b * extract<7:0>(v9097))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181413328: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181434c42: mov rbp, rsp
    rbp = v2770;

    // 0x181434c4c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x181434c54: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x181434c9a: mov rdx, rcx
    rdx = v2792;

    // 0x181434c9d: mov r8, rcx
    r8 = v2792;

    // 0x181434cc7: mov r10, rdx
    r10 = v2871;

    // 0x181434d02: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181434d11: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181434d1d: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181434d29: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181434d47: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181434d53: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x181434d5f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181434d7a: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181434d89: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x181434d95: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181434da1: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x181434ddd: mov rax, r14
    rax = v2854;

    // 0x181434de8: mov rcx, r14
    rcx = v3188;

    // 0x181434e0f: mov rcx, r15
    rcx = v3226;

    // 0x181434e15: mov r9, r14
    r9 = v3188;

    // 0x181434e1e: mov r11, r15
    r11 = v3226;

    // 0x181434e21: sub r11, r14
    r11 = v3271;

    // 0x181434e2b: mov rdx, r15
    rdx = v3226;

    // 0x181434e32: mov r15, r14
    r15 = v3188;

    // 0x181434e50: or rdx, r11
    rdx = v3310;

    // 0x181434e5d: mov r15, rdx
    r15 = v3364;

    // 0x181434e60: xor r15, r11
    r15 = v3371;

    // 0x181434e67: mov rcx, r15
    rcx = v3382;

    // 0x181434e6e: mov r9, r15
    r9 = v3382;

    // 0x181434e82: mov r14, rdx
    r14 = v3364;

    // 0x181434e85: xor r14, r13
    r14 = v3411;

    // 0x181434e8c: mov rcx, r14
    rcx = v3422;

    // 0x181434e93: mov rax, r14
    rax = v3422;

    // 0x181434ee4: mov r11, rdx
    r11 = v3364;

    // 0x181434ee7: mov r12, rdx
    r12 = v3364;

    // 0x181434eee: xor r11, r9
    r11 = v3528;

    // 0x181434ef5: mov rcx, r11
    rcx = v3552;

    // 0x181434efc: mov r14, r11
    r14 = v3552;

    // 0x181434f10: mov rdx, rax
    rdx = v3469;

    // 0x181434f37: mov r13, r9
    r13 = v3649;

    // 0x181434f4b: mov r11, r12
    r11 = v3532;

    // 0x181434f4e: xor r11, r9
    r11 = v3664;

    // 0x181434f55: mov rcx, r11
    rcx = v3675;

    // 0x181434f5c: mov r14, r11
    r14 = v3675;

    // 0x181434f88: mov r9, qword ptr [rbp - 0x60]
    r9 = v3188;

    // 0x181434fa9: mov r12, r10
    r12 = v2914;

    // 0x181434fc2: imul r8, rcx
    r8 = v2966;

    // 0x181434fc6: mov rdx, rcx
    rdx = v3814;

    // 0x181434fcc: mov r15, qword ptr [rbp - 0x58]
    r15 = v2843;

    // 0x181434fd4: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3082;

    // 0x181434fdf: mov rcx, r14
    rcx = v3757;

    // 0x181434fe2: mov r13, r14
    r13 = v3757;

    // 0x181434fe5: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3095;

    // 0x181434fec: sub rcx, r14
    rcx = t1;

    // 0x181434ffb: mov r10, rdi
    r10 = v2794;

    // 0x18143501f: mov r11, r8
    r11 = v3917;

    // 0x18143502f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2937;

    // 0x181435033: mov r8, rbx
    r8 = v3930;

    // 0x181435046: mov r8, qword ptr [rbp - 0x70]
    r8 = v2792;

    // 0x18143504a: mov rdi, r14
    rdi = v3858;

    // 0x18143504d: sub r8, r14
    r8 = t2;

    // 0x181435050: add r8, rsi
    r8 = t3;

    // 0x181435057: sub r8, rcx
    r8 = v3964;

    // 0x181435064: add rsi, r8
    rsi = t4;

    // 0x181435067: imul r9, rdx
    r9 = v3944;

    // 0x18143506b: add rsi, r9
    rsi = t5;

    // 0x18143506e: add rcx, rdi
    rcx = v3954;

    // 0x181435075: mov r8, qword ptr [rbp - 8]
    r8 = v3043;

    // 0x181435079: mov r9, qword ptr [rbp - 0x30]
    r9 = v3121;

    // 0x18143507d: sub r8, r9
    r8 = v4018;

    // 0x181435084: add r8, r9
    r8 = v4020;

    // 0x181435098: mov rax, r12
    rax = v3792;

    // 0x1814350bc: mov r8, rbx
    r8 = v3930;

    // 0x1814350bf: mov r12, rbx
    r12 = v3930;

    // 0x1814350e2: imul rbx, rdx
    rbx = v4116;

    // 0x1814350f1: mov rdi, r11
    rdi = v3919;

    // 0x1814350f4: mov rsi, r9
    rsi = v4157;

    // 0x1814350f7: sub rsi, rcx
    rsi = v4171;

    // 0x1814350fa: add rcx, r13
    rcx = v3856;

    // 0x181435101: mov r13, qword ptr [rsi + rcx]
    r13 = v3841;

    // 0x18143510c: mov rcx, r13
    rcx = v4193;

    // 0x18143510f: mov r11, qword ptr [rbp - 0x28]
    r11 = v3069;

    // 0x181435113: and rcx, r11
    rcx = t6;

    // 0x181435116: add rcx, rcx
    rcx = t7;

    // 0x181435119: lea r8, [r11 + r13]
    r8 = t8;

    // 0x18143511d: mov rbx, r8
    rbx = v4225;

    // 0x181435120: sub r8, rcx
    r8 = t9;

    // 0x181435127: mov r14, r13
    r14 = v4193;

    // 0x181435137: and rbx, rax
    rbx = t10;

    // 0x18143513a: mov r15, r13
    r15 = v4193;

    // 0x181435141: mov rcx, r11
    rcx = v4208;

    // 0x181435144: shr rcx, 0x28
    rcx = t11;

    // 0x18143514c: mov rsi, r11
    rsi = v4208;

    // 0x18143514f: shr rsi, 0x27
    rsi = t12;

    // 0x181435153: and r13d, esi
    r13 = t13;

    // 0x181435159: adc r15d, ecx
    r15 = t14;

    // 0x18143515c: and r8, rax
    r8 = t15;

    // 0x18143515f: mov r14, rax
    r14 = v4243;

    // 0x181435165: sbb r15d, r13d
    r15 = t16;

    // 0x181435168: shl r15, 0x28
    r15 = t17;

    // 0x18143516c: or r15, r8
    r15 = t18;

    // 0x181435181: mov r13, r10
    r13 = v3877;

    // 0x181435187: mov r10, qword ptr [rbp - 0x10]
    r10 = v3792;

    // 0x1814351ab: mov rax, r12
    rax = v4104;

    // 0x1814351cb: imul r9, rdx
    r9 = v4431;

    // 0x1814351d6: mov r15, rdi
    r15 = v4169;

    // 0x1814351d9: mov rdx, rax
    rdx = v4453;

    // 0x1814351dc: mov r10, rax
    r10 = v4453;

    // 0x1814351df: sub rdx, r8
    rdx = v4467;

    // 0x1814351e2: add r8, rbx
    r8 = v4358;

    // 0x1814351e5: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2843;

    // 0x1814351ed: mov rbx, qword ptr [rdx + r8]
    rbx = v4351;

    // 0x1814351f8: mov r8, rbx
    r8 = v4493;

    // 0x1814351fb: and r8, r11
    r8 = t19;

    // 0x1814351fe: add r8, r8
    r8 = t20;

    // 0x181435201: lea rdx, [rbx + r11]
    rdx = t21;

    // 0x181435205: mov r9, rdx
    r9 = v4523;

    // 0x181435208: sub rdx, r8
    rdx = t22;

    // 0x18143520b: mov r8, rbx
    r8 = v4493;

    // 0x18143520e: shr r8, 0x27
    r8 = t23;

    // 0x181435212: and r8d, esi
    r8 = t24;

    // 0x181435220: mov r11, rdi
    r11 = v4487;

    // 0x181435223: mov rsi, rbx
    rsi = v4493;

    // 0x181435226: and rsi, r14
    rsi = t25;

    // 0x181435229: and r9, r14
    r9 = t26;

    // 0x18143522c: mov rax, rbx
    rax = v4493;

    // 0x18143522f: shr rax, 0x28
    rax = t27;

    // 0x181435236: adc eax, ecx
    rax = t28;

    // 0x181435238: and rdx, r14
    rdx = t29;

    // 0x18143523e: sbb eax, r8d
    rax = t30;

    // 0x181435241: mov r8, rax
    r8 = v4627;

    // 0x18143524e: mov rbx, qword ptr [rbp - 8]
    rbx = v3043;

    // 0x181435252: mov rdi, rbx
    rdi = v4639;

    // 0x181435255: xor rdi, rsi
    rdi = t31;

    // 0x181435258: imul rdi, rsi
    rdi = t32;

    // 0x18143525c: mov rcx, rdi
    rcx = v4650;

    // 0x18143525f: shr rcx, 0x3c
    rcx = t33;

    // 0x181435263: mov rax, rdi
    rax = v4650;

    // 0x181435266: shr rax, 0x20
    rax = t34;

    // 0x18143526a: shr rax, cl
    rax = t35;

    // 0x18143526d: shl r8, 0x28
    r8 = t36;

    // 0x181435271: or r8, rdx
    r8 = t37;

    // 0x18143527b: xor rax, rdi
    rax = t38;

    // 0x18143527e: imul rax, rsi
    rax = t39;

    // 0x18143528c: mov rdi, rbx
    rdi = v4639;

    // 0x18143528f: xor rdi, rsi
    rdi = t40;

    // 0x181435292: imul rdi, rsi
    rdi = t41;

    // 0x181435296: mov rcx, rdi
    rcx = v4726;

    // 0x181435299: shr rcx, 0x3c
    rcx = t42;

    // 0x18143529d: mov rdx, rdi
    rdx = v4726;

    // 0x1814352a0: shr rdx, 0x20
    rdx = t43;

    // 0x1814352a4: shr rdx, cl
    rdx = t44;

    // 0x1814352b1: mov r9, rbx
    r9 = v4639;

    // 0x1814352b4: xor r9, r8
    r9 = t45;

    // 0x1814352b7: imul r9, r8
    r9 = t46;

    // 0x1814352bb: mov rcx, r9
    rcx = v4766;

    // 0x1814352be: shr rcx, 0x3c
    rcx = t47;

    // 0x1814352c2: mov r14, r9
    r14 = v4766;

    // 0x1814352c5: shr r14, 0x20
    r14 = t48;

    // 0x1814352c9: shr r14, cl
    r14 = t49;

    // 0x1814352cc: xor rdx, rdi
    rdx = t50;

    // 0x1814352cf: imul rdx, rsi
    rdx = t51;

    // 0x1814352d3: xor r14, r9
    r14 = t52;

    // 0x1814352d6: imul r14, r8
    r14 = t53;

    // 0x1814352da: xor rax, rdx
    rax = t54;

    // 0x1814352ee: add r10, rax
    r10 = t55;

    // 0x1814352f1: xor r14, rdx
    r14 = t56;

    // 0x181435300: xor rdi, r14
    rdi = t57;

    // 0x181435303: setne al
    rax = t58;

    // 0x181435317: mov r8, rbx
    r8 = v4639;

    // 0x18143531a: xor r8, rsi
    r8 = t59;

    // 0x18143531d: imul r8, rsi
    r8 = t60;

    // 0x181435321: mov rcx, r8
    rcx = v4892;

    // 0x181435324: shr rcx, 0x3c
    rcx = t61;

    // 0x181435328: mov r9, r8
    r9 = v4892;

    // 0x18143532b: shr r9, 0x20
    r9 = t62;

    // 0x18143532f: shr r9, cl
    r9 = t63;

    // 0x181435332: xor r9, r8
    r9 = t64;

    // 0x181435335: imul r9, rsi
    r9 = t65;

    // 0x181435339: xor r9, rdx
    r9 = t66;

    // 0x181435348: xor rcx, r9
    rcx = t67;

    // 0x18143534b: setne al
    rax = t68;

    // 0x181435357: or rcx, rdi
    rcx = t69;

    // 0x18143535a: sete sil
    rsi = t70;

    // 0x181435368: mov rax, rbx
    rax = v4639;

    // 0x18143536b: xor rax, rdi
    rax = t71;

    // 0x18143536e: imul rax, rdi
    rax = t72;

    // 0x181435372: mov rcx, rax
    rcx = v4995;

    // 0x181435375: shr rcx, 0x3c
    rcx = t73;

    // 0x181435379: mov r8, rax
    r8 = v4995;

    // 0x18143537c: shr r8, 0x20
    r8 = t74;

    // 0x181435380: shr r8, cl
    r8 = t75;

    // 0x181435383: xor r8, rax
    r8 = t76;

    // 0x181435386: imul r8, rdi
    r8 = t77;

    // 0x18143538a: xor r8, rdx
    r8 = t78;

    // 0x18143539e: setne dl
    rdx = t79;

    // 0x1814353a8: sete cl
    rcx = t80;

    // 0x1814353ab: mov r8, rcx
    r8 = v5079;

    // 0x1814353b8: mov r9, qword ptr [rbp - 0x30]
    r9 = v3121;

    // 0x1814353bc: mov rdi, r9
    rdi = v5085;

    // 0x1814353bf: xor rdi, rdx
    rdi = v5083;

    // 0x1814353c6: mov rcx, rdi
    rcx = v5096;

    // 0x1814353cd: mov rax, rdi
    rax = v5096;

    // 0x1814353d7: and r8d, esi
    r8 = t81;

    // 0x1814353f2: mov rsi, r9
    rsi = v5085;

    // 0x1814353f5: xor rsi, rdx
    rsi = v5155;

    // 0x1814353fc: mov rcx, rsi
    rcx = v5166;

    // 0x181435403: mov rdi, rsi
    rdi = v5166;

    // 0x181435414: imul r10, r8
    r10 = t82;

    // 0x18143543e: mov rdi, r9
    rdi = v5085;

    // 0x181435441: xor rdi, rdx
    rdi = v5246;

    // 0x181435448: mov rcx, rdi
    rcx = v5257;

    // 0x18143544f: mov r8, rdi
    r8 = v5257;

    // 0x18143547e: or rcx, rsi
    rcx = v5226;

    // 0x18143548e: mov rdi, r9
    rdi = v5085;

    // 0x181435491: xor rdi, rsi
    rdi = v5349;

    // 0x181435498: mov rcx, rdi
    rcx = v5360;

    // 0x18143549f: mov r8, rdi
    r8 = v5360;

    // 0x1814354d7: mov rdi, rcx
    rdi = v5441;

    // 0x1814354e8: mov rsi, r9
    rsi = v5085;

    // 0x1814354eb: xor rsi, rdx
    rsi = v5461;

    // 0x1814354f2: mov rcx, rsi
    rcx = v5472;

    // 0x1814354f9: mov r8, rsi
    r8 = v5472;

    // 0x181435500: shr r8, cl
    r8 = v5487;

    // 0x18143550d: sub r8, r10
    r8 = t83;

    // 0x18143551a: add rbx, r8
    rbx = t84;

    // 0x18143551d: imul rbx, rdi
    rbx = v5529;

    // 0x181435521: add rbx, r10
    rbx = t85;

    // 0x18143552e: mov rax, qword ptr [rbp - 0xa0]
    rax = v3030;

    // 0x181435535: mov r8, rax
    r8 = v5551;

    // 0x181435538: xor r8, rdx
    r8 = v5549;

    // 0x18143553f: mov rcx, r8
    rcx = v5562;

    // 0x181435546: mov rsi, r8
    rsi = v5562;

    // 0x18143555a: mov r10, rax
    r10 = v5551;

    // 0x18143555d: mov rdi, rax
    rdi = v5551;

    // 0x181435560: xor r10, r9
    r10 = v5591;

    // 0x181435567: mov rcx, r10
    rcx = v5604;

    // 0x18143556e: mov rax, r10
    rax = v5604;

    // 0x1814355a0: mov r8, rdi
    r8 = v5595;

    // 0x1814355a3: xor r8, rsi
    r8 = v5671;

    // 0x1814355aa: mov rcx, r8
    rcx = v5682;

    // 0x1814355b1: mov r9, r8
    r9 = v5682;

    // 0x1814355b8: shr r9, cl
    r9 = v5697;

    // 0x1814355dc: mov r9, rdi
    r9 = v5595;

    // 0x1814355df: xor r9, r8
    r9 = v5738;

    // 0x1814355e6: mov rcx, r9
    rcx = v5749;

    // 0x1814355ed: mov r10, r9
    r10 = v5749;

    // 0x18143561b: mov r8, r15
    r8 = v4465;

    // 0x18143562f: sub r15, rbx
    r15 = t86;

    // 0x181435644: mov r8, rcx
    r8 = v5870;

    // 0x181435655: mov rsi, rdi
    rsi = v5595;

    // 0x181435658: xor rsi, rdx
    rsi = v5890;

    // 0x18143565f: mov rcx, rsi
    rcx = v5901;

    // 0x181435666: mov r9, rsi
    r9 = v5901;

    // 0x181435681: lea rsi, [rbx + r15]
    rsi = v5541;

    // 0x181435685: mov rax, r9
    rax = v5941;

    // 0x181435688: sub rax, rsi
    rax = t87;

    // 0x18143569c: add r9, rax
    r9 = t88;

    // 0x1814356a3: add r15, r9
    r15 = v5992;

    // 0x1814356b0: sub r10, r15
    r10 = v6004;

    // 0x1814356b3: sub r10, rbx
    r10 = t89;

    // 0x1814356c0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3364;

    // 0x1814356c4: xor rdi, rax
    rdi = v6022;

    // 0x1814356cb: mov rcx, rdi
    rcx = v6033;

    // 0x1814356d2: mov rdx, rdi
    rdx = v6033;

    // 0x1814356eb: sub rdx, rsi
    rdx = t90;

    // 0x1814356ee: sub rdx, r9
    rdx = v6091;

    // 0x181435702: sub rdx, r10
    rdx = v6099;

    // 0x18143570f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3188;

    // 0x181435713: mov r12, rsi
    r12 = v6143;

    // 0x181435716: xor r12, r14
    r12 = v6141;

    // 0x18143571d: mov rcx, r12
    rcx = v6154;

    // 0x181435724: mov rax, r12
    rax = v6154;

    // 0x181435738: add r8, rdx
    r8 = t91;

    // 0x18143574c: mov r14, rsi
    r14 = v6143;

    // 0x18143574f: xor r14, rdx
    r14 = v6204;

    // 0x181435756: mov rcx, r14
    rcx = v6215;

    // 0x18143575d: mov r12, r14
    r12 = v6215;

    // 0x18143576e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3825;

    // 0x1814357a3: mov r14, rsi
    r14 = v6143;

    // 0x1814357a6: xor r14, rdx
    r14 = v6312;

    // 0x1814357ad: mov rcx, r14
    rcx = v6323;

    // 0x1814357b4: mov r12, r14
    r12 = v6323;

    // 0x1814357ed: mov r12, rsi
    r12 = v6143;

    // 0x1814357f0: mov rdx, rsi
    rdx = v6143;

    // 0x1814357f3: xor r12, r14
    r12 = v6403;

    // 0x1814357fa: mov rcx, r12
    rcx = v6416;

    // 0x181435801: mov r13, r12
    r13 = v6416;

    // 0x181435833: mov rsi, rcx
    rsi = v6486;

    // 0x181435840: xor rdx, r12
    rdx = v6495;

    // 0x181435847: mov rcx, rdx
    rcx = v6504;

    // 0x18143584e: mov r11, rdx
    r11 = v6504;

    // 0x181435868: mov rcx, r11
    rcx = v6551;

    // 0x18143586b: sub rcx, qword ptr [rbp - 0xe8]
    rcx = t92;

    // 0x181435872: sub rcx, r9
    rcx = v6571;

    // 0x181435875: sub rcx, r10
    rcx = v6579;

    // 0x181435878: sub rcx, r8
    rcx = v6587;

    // 0x181435885: add rax, rcx
    rax = t93;

    // 0x181435888: add rbx, qword ptr [rbp - 0xe0]
    rbx = t94;

    // 0x18143588f: add rbx, r15
    rbx = v6613;

    // 0x181435892: add rbx, r10
    rbx = v6621;

    // 0x181435895: add rbx, r8
    rbx = v6629;

    // 0x18143589c: mov r15, rsi
    r15 = v6533;

    // 0x1814358a9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3121;

    // 0x1814358ad: mov r8, rdi
    r8 = v6653;

    // 0x1814358b0: xor r8, rsi
    r8 = v6651;

    // 0x1814358b7: mov rcx, r8
    rcx = v6664;

    // 0x1814358be: mov rdx, r8
    rdx = v6664;

    // 0x1814358c8: add rbx, rax
    rbx = v6637;

    // 0x1814358dc: mov r8, rdi
    r8 = v6653;

    // 0x1814358df: xor r8, rsi
    r8 = v6712;

    // 0x1814358e6: mov rcx, r8
    rcx = v6723;

    // 0x1814358ed: mov rax, r8
    rax = v6723;

    // 0x18143591b: mov rcx, rdx
    rcx = v6781;

    // 0x18143591e: mov r10, qword ptr [rbp - 0x28]
    r10 = v3069;

    // 0x181435922: and rcx, r10
    rcx = t95;

    // 0x181435925: add rcx, rcx
    rcx = t96;

    // 0x181435928: lea rsi, [rdx + r10]
    rsi = t97;

    // 0x18143592c: mov r8, rsi
    r8 = v6808;

    // 0x18143592f: sub rsi, rcx
    rsi = t98;

    // 0x181435932: mov r9, r10
    r9 = v6791;

    // 0x181435935: shr r10, 0x25
    r10 = t99;

    // 0x181435939: mov rcx, r10
    rcx = v6822;

    // 0x18143593c: mov r10, rdx
    r10 = v6781;

    // 0x18143593f: mov r13, rdx
    r13 = v6781;

    // 0x181435946: and ecx, edx
    rcx = t100;

    // 0x181435955: and r8, rdx
    r8 = t101;

    // 0x181435958: shr r9, 0x26
    r9 = t102;

    // 0x181435963: adc r13d, r9d
    r13 = t103;

    // 0x181435966: and rsi, rdx
    rsi = t104;

    // 0x18143596c: sbb r13d, ecx
    r13 = t105;

    // 0x18143596f: shl r13, 0x26
    r13 = t106;

    // 0x181435973: or r13, rsi
    r13 = t107;

    // 0x181435976: mov r9, qword ptr [rbp - 0x20]
    r9 = v6257;

    // 0x18143597a: or r9, qword ptr [rbp - 8]
    r9 = v6116;

    // 0x18143597e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5827;

    // 0x181435982: mov r8, rcx
    r8 = v6944;

    // 0x181435985: or r8, qword ptr [rbp - 0xb8]
    r8 = v5320;

    // 0x18143598c: or r8, qword ptr [rbp - 0x98]
    r8 = v5233;

    // 0x181435993: or r8, qword ptr [rbp - 0xb0]
    r8 = v5424;

    // 0x18143599a: mov r11, qword ptr [rbp - 0x50]
    r11 = v5870;

    // 0x18143599e: or r8, r11
    r8 = v6969;

    // 0x1814359a1: or r8, r9
    r8 = v6937;

    // 0x1814359ae: mov r10, qword ptr [rbp - 0x148]
    r10 = v3004;

    // 0x1814359b5: imul rsi, r10
    rsi = t108;

    // 0x1814359b9: sub r10, r13
    r10 = t109;

    // 0x1814359c0: sub rsi, r13
    rsi = t110;

    // 0x1814359c3: sub rsi, r10
    rsi = v7005;

    // 0x1814359c6: add r10, r13
    r10 = v6928;

    // 0x1814359cd: add rsi, r10
    rsi = v7021;

    // 0x1814359ea: mov rax, qword ptr [rbp - 0xc8]
    rax = v2991;

    // 0x1814359f1: mov r8, rax
    r8 = v7060;

    // 0x1814359fe: mov rdx, rax
    rdx = v7060;

    // 0x181435a13: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4552;

    // 0x181435a1a: mov r8, qword ptr [rbp - 0x100]
    r8 = v4686;

    // 0x181435a2f: lea rax, [rax + rbx + 0xca61]
    rax = t111;

    // 0x181435a3b: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x181435a4f: or r14, r10
    r14 = v7073;

    // 0x181435a52: mov rdx, r14
    rdx = v7175;

    // 0x181435a55: mov rax, qword ptr [rbp - 0x158]
    rax = v3017;

    // 0x181435a5c: sub rdx, rax
    rdx = t112;

    // 0x181435a5f: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7186;

    // 0x181435a64: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4493;

    // 0x181435a6b: sub rbx, rax
    rbx = t113;

    // 0x181435a6e: sub rbx, rdx
    rbx = t114;

    // 0x181435a75: mov r8, rcx
    r8 = v6944;

    // 0x181435a78: add rbx, rdx
    rbx = v7194;

    // 0x181435a85: imul rdx, rax
    rdx = t115;

    // 0x181435a93: imul rsi, rax
    rsi = t116;

    // 0x181435a97: lea rdi, [rbx + rax]
    rdi = t117;

    // 0x181435a9b: sub rdx, rbx
    rdx = t118;

    // 0x181435a9e: sub rsi, rbx
    rsi = t119;

    // 0x181435aa1: neg rbx
    rbx = t120;

    // 0x181435aa8: add rdi, rbx
    rdi = v7242;

    // 0x181435aab: sub rdx, rbx
    rdx = v7244;

    // 0x181435aae: sub rsi, rbx
    rsi = v7252;

    // 0x181435ab5: add rdi, rdx
    rdi = v7272;

    // 0x181435ab8: sub rsi, rdx
    rsi = v7288;

    // 0x181435abf: add rsi, rdi
    rsi = v7300;

    // 0x181435aca: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4373;

    // 0x181435adb: or rbx, qword ptr [rbp - 0x140]
    rbx = v3887;

    // 0x181435ae2: or rbx, r11
    rbx = v7354;

    // 0x181435aef: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3056;

    // 0x181435af3: imul rdx, rdi
    rdx = t121;

    // 0x181435af7: mov rax, qword ptr [rbp - 0x130]
    rax = v4193;

    // 0x181435afe: sub rdi, rax
    rdi = t122;

    // 0x181435b01: imul rdi, rbx
    rdi = v7378;

    // 0x181435b05: or rbx, r15
    rbx = v7361;

    // 0x181435b08: or rbx, r9
    rbx = v7390;

    // 0x181435b19: imul rsi, rbx
    rsi = v7415;

    // 0x181435b3a: mov r10, r12
    r10 = v7144;

    // 0x181435b3d: sub rdx, rax
    rdx = t123;

    // 0x181435b40: lea rsi, [rdi + rax]
    rsi = t124;

    // 0x181435b44: sub rdx, rdi
    rdx = t125;

    // 0x181435b47: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5320;

    // 0x181435b4e: or rbx, qword ptr [rbp - 0x98]
    rbx = v5233;

    // 0x181435b55: or rbx, qword ptr [rbp - 0xb0]
    rbx = v5424;

    // 0x181435b5c: mov rdi, r11
    rdi = v6969;

    // 0x181435b5f: or rdi, r8
    rdi = v7220;

    // 0x181435b62: or rbx, rdi
    rbx = v7484;

    // 0x181435b65: mov rax, qword ptr [rbp - 0x68]
    rax = v3108;

    // 0x181435b69: sub rax, r13
    rax = t126;

    // 0x181435b74: mov r12, qword ptr [rbp - 0x170]
    r12 = v3226;

    // 0x181435b7b: sub r12, r13
    r12 = t127;

    // 0x181435b7e: sub r12, rbx
    r12 = v7525;

    // 0x181435b85: mov r11, r15
    r11 = v6649;

    // 0x181435b88: or r9, r15
    r9 = v6649;

    // 0x181435b8f: add rdx, rsi
    rdx = v7456;

    // 0x181435b99: mov rax, qword ptr [rbp - 0x118]
    rax = v5066;

    // 0x181435ba0: or rax, qword ptr [rbp - 0x128]
    rax = t128;

    // 0x181435ba7: mov r8, qword ptr [rbp - 0x120]
    r8 = v4955;

    // 0x181435bae: or r8, rax
    r8 = t129;

    // 0x181435bb1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5441;

    // 0x181435bb5: or r8, rcx
    r8 = t130;

    // 0x181435bb8: or r8, rdi
    r8 = v7597;

    // 0x181435bc9: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3082;

    // 0x181435bd4: mov rdi, r8
    rdi = v7604;

    // 0x181435bd7: imul rdi, rdx
    rdi = t131;

    // 0x181435be5: mov r15, rdi
    r15 = v7623;

    // 0x181435be8: imul r15, r10
    r15 = t132;

    // 0x181435bec: add r15, rsi
    r15 = t133;

    // 0x181435bef: imul rdi, rax
    rdi = t134;

    // 0x181435bf3: mov rax, rdx
    rax = v7615;

    // 0x181435c13: add rax, rdi
    rax = t135;

    // 0x181435c16: add rdx, rdi
    rdx = t136;

    // 0x181435c1e: add r15, rax
    r15 = v7635;

    // 0x181435c21: sub rdx, rax
    rdx = v7685;

    // 0x181435c24: mov r10, qword ptr [rbp - 0x20]
    r10 = v6257;

    // 0x181435c28: or r10, r11
    r10 = v7545;

    // 0x181435c2f: add rdx, r15
    rdx = v7697;

    // 0x181435c32: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x181435c40: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3095;

    // 0x181435c47: sub r14, rdi
    r14 = t137;

    // 0x181435c4a: imul r14, rcx
    r14 = v7749;

    // 0x181435c58: imul rsi, rdi
    rsi = t138;

    // 0x181435c5c: sub rsi, r14
    rsi = t139;

    // 0x181435c64: add rsi, r14
    rsi = v7757;

    // 0x181435c67: add rdi, rsi
    rdi = t140;

    // 0x181435c6a: or r9, qword ptr [rbp - 0x50]
    r9 = v5870;

    // 0x181435c6e: neg rsi
    rsi = t141;

    // 0x181435c75: add rsi, rdi
    rsi = v7787;

    // 0x181435c7f: mov r14, rax
    r14 = v7734;

    // 0x181435c82: lea rax, [rbx + r13]
    rax = v6928;

    // 0x181435c86: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7500;

    // 0x181435c8a: sub rcx, rbx
    rcx = v7837;

    // 0x181435c8d: add rax, r12
    rax = v7835;

    // 0x181435c90: sub rcx, r12
    rcx = v7839;

    // 0x181435c9e: add rcx, rax
    rcx = v7847;

    // 0x181435ca8: mov rax, qword ptr [rbp - 0x190]
    rax = v2813;

    // 0x181435caf: or rax, r11
    rax = v7897;

    // 0x181435cb2: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3636;

    // 0x181435cb9: or rdx, rax
    rdx = v7899;

    // 0x181435cbc: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3504;

    // 0x181435cc3: or rcx, qword ptr [rbp - 0x160]
    rcx = v3770;

    // 0x181435cca: or rcx, rdx
    rcx = v7908;

    // 0x181435ccd: mov rax, qword ptr [rbp - 0x60]
    rax = v3188;

    // 0x181435cd1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3121;

    // 0x181435cd5: sub rdx, rax
    rdx = v7933;

    // 0x181435cdc: add rcx, rax
    rcx = v7931;

    // 0x181435cf4: mov r9, qword ptr [rbp - 0x188]
    r9 = v3134;

    // 0x181435cfb: imul rsi, r9
    rsi = t142;

    // 0x181435cff: imul r8, r9
    r8 = t143;

    // 0x181435d0d: mov rax, r8
    rax = v7976;

    // 0x181435d10: imul rax, rdi
    rax = t144;

    // 0x181435d14: add rax, rsi
    rax = t145;

    // 0x181435d17: imul r8, rcx
    r8 = t146;

    // 0x181435d1b: mov rcx, r9
    rcx = v7970;

    // 0x181435d1e: sub rcx, qword ptr [rbp - 0x70]
    rcx = t147;

    // 0x181435d26: imul rsi, rcx
    rsi = t148;

    // 0x181435d34: add rcx, rsi
    rcx = t149;

    // 0x181435d37: imul r9, rdi
    r9 = t150;

    // 0x181435d3b: add rcx, r8
    rcx = t151;

    // 0x181435d3e: add r9, r8
    r9 = t152;

    // 0x181435d41: mov rbx, qword ptr [rbp - 8]
    rbx = v6116;

    // 0x181435d49: add rax, rcx
    rax = v7988;

    // 0x181435d4c: sub r9, rcx
    r9 = v8038;

    // 0x181435d53: add r9, rax
    r9 = v8052;

    // 0x181435d5f: mov rax, qword ptr [rbp - 0x58]
    rax = v2843;

    // 0x181435d6a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4373;

    // 0x181435d7d: mov rax, qword ptr [rbp - 0x180]
    rax = v3649;

    // 0x181435d8e: mov r10, qword ptr [rbp - 0x198]
    r10 = v3160;

    // 0x181435d95: mov rsi, r10
    rsi = v8155;

    // 0x181435d9c: mov rcx, rax
    rcx = v8148;

    // 0x181435d9f: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v3147;

    // 0x181435da6: mov rax, r15
    rax = v8165;

    // 0x181435dac: mov rcx, rax
    rcx = v8169;

    // 0x181435daf: mov rdi, rdx
    rdi = v8170;

    // 0x181435db2: or rdi, rsi
    rdi = v8159;

    // 0x181435dd4: add rdx, rsi
    rdx = v8198;

    // 0x181435dd7: add rdx, rdi
    rdx = v8187;

    // 0x181435dda: add rax, r15
    rax = v8165;

    // 0x181435df5: mov r13, r14
    r13 = v7833;

    // 0x181435e02: imul rax, qword ptr [rbp - 0x48]
    rax = v8269;

    // 0x181435e2d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2974;

    // 0x181435e37: add rax, qword ptr [rbp - 0x150]
    rax = t153;

    // 0x181435e4f: mov r12, qword ptr [rbp - 0x138]
    r12 = v5126;

    // 0x181435e56: imul rax, r12
    rax = t154;

    // 0x181435e67: sub rsi, rax
    rsi = t155;

    // 0x181435e74: add rdi, rsi
    rdi = t156;

    // 0x181435e77: mov r11, qword ptr [rbp - 0x10]
    r11 = v5827;

    // 0x181435e7f: mov r9, rsi
    r9 = v8346;

    // 0x181435e82: sub r9, rdi
    r9 = v8370;

    // 0x181435e85: add rcx, r9
    rcx = t157;

    // 0x181435e88: mov r8, qword ptr [rbp - 0x50]
    r8 = v5870;

    // 0x181435e90: add rdi, rcx
    rdi = v8390;

    // 0x181435e93: sub rsi, rdi
    rsi = v8346;

    // 0x181435ea0: add r10, rsi
    r10 = t158;

    // 0x181435ea3: mov r14, rbx
    r14 = v8046;

    // 0x181435eaa: sub rsi, r10
    rsi = v8402;

    // 0x181435eb7: add rbx, rsi
    rbx = t159;

    // 0x181435eba: add rbx, qword ptr [rbp - 0x40]
    rbx = t160;

    // 0x181435ebe: add r9, qword ptr [rbp - 0x38]
    r9 = t161;

    // 0x181435ec2: sub r9, rcx
    r9 = v8452;

    // 0x181435ec5: mov r15, qword ptr [rbp - 0x20]
    r15 = v6257;

    // 0x181435ecd: sub r9, r10
    r9 = v8460;

    // 0x181435ed0: sub r9, rbx
    r9 = v8474;

    // 0x181435edd: add rcx, r9
    rcx = t162;

    // 0x181435ee0: add rdi, rax
    rdi = v8332;

    // 0x181435ee3: add rdi, r10
    rdi = v8500;

    // 0x181435ee6: add rdi, rbx
    rdi = v8508;

    // 0x181435ef3: add rax, rdi
    rax = t163;

    // 0x181435ef6: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v7545;

    // 0x181435f01: add rax, rcx
    rax = v8526;

    // 0x181435f23: imul r9, r12
    r9 = t164;

    // 0x181435f31: add rax, r9
    rax = t165;

    // 0x181435f34: imul rax, qword ptr [rbp - 0x18]
    rax = v8586;

    // 0x181435f39: sub r9, rax
    r9 = t166;

    // 0x181435f46: add rcx, r9
    rcx = t167;

    // 0x181435f4d: sub r9, rcx
    r9 = v8598;

    // 0x181435f5a: add rdi, r9
    rdi = t168;

    // 0x181435f6b: imul r12, rsi
    r12 = t169;

    // 0x181435f6f: sub r9, rdi
    r9 = v8620;

    // 0x181435f72: mov r10, rdi
    r10 = v8638;

    // 0x181435f75: add rsi, r9
    rsi = t170;

    // 0x181435f7c: sub r9, rsi
    r9 = v8648;

    // 0x181435f89: add rdi, r9
    rdi = t171;

    // 0x181435f90: sub r9, rdi
    r9 = v8670;

    // 0x181435f93: mov r8, r9
    r8 = v8692;

    // 0x181435fa0: add r9, r8
    r9 = t172;

    // 0x181435fa7: add r12, qword ptr [rbp - 0xc8]
    r12 = t173;

    // 0x181435fae: add r12, rax
    r12 = t174;

    // 0x181435fb1: add r12, rcx
    r12 = v8724;

    // 0x181435fb4: add r12, r10
    r12 = v8732;

    // 0x181435fb7: add r12, rsi
    r12 = v8740;

    // 0x181435fba: add r12, rdi
    r12 = v8748;

    // 0x181435fbd: add r12, r9
    r12 = v8756;

    // 0x181435fca: add rax, r12
    rax = t175;

    // 0x181435fcd: add rax, qword ptr [rbp - 0x28]
    rax = t176;

    // 0x181435fd1: mov r12, r13
    r12 = v8267;

    // 0x181435fdb: pop rbp
    rbp = v2057;

    // 0x1803a679a: mov rsp, r12
    rsp = v8790;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7033;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7320;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7431;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7558;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7726;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7814;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7878;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7947;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8072;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8285;

    // 0x1800e6425: mov rdi, rcx
    rdi = v8832;

    // 0x1800e6432: mov r8, rcx
    r8 = v8832;

    // 0x1800e6435: imul r8, rax
    r8 = t177;

    // 0x1800e6439: mov r14, r8
    r14 = v8970;

    // 0x1800e643c: shr r14, 0x20
    r14 = t178;

    // 0x1800e6440: mov rcx, r8
    rcx = v8970;

    // 0x1800e6443: shr rcx, 0x3c
    rcx = t179;

    // 0x1800e6447: shr r14, cl
    r14 = t180;

    // 0x1800e644a: mov rsi, rdx
    rsi = v8834;

    // 0x1800e644d: xor r14, r8
    r14 = t181;

    // 0x1800e6450: imul r14, rax
    r14 = t182;

    // 0x1800e6454: xor r14, rdi
    r14 = t183;

    // 0x1800e6461: imul rax, r14
    rax = t184;

    // 0x1800e646c: neg rax
    rax = t185;

    // 0x1800e646f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1800e647d: imul rax, r14
    rax = t186;

    // 0x1800e6488: neg rax
    rax = t187;

    // 0x1800e648b: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1800e6499: imul rax, r14
    rax = t188;

    // 0x1800e64a4: neg rax
    rax = t189;

    // 0x1800e64a7: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1800e64b5: imul rax, r14
    rax = t190;

    // 0x1800e64c3: xor r8, rdi
    r8 = t191;

    // 0x1800e64c6: xor r8, rax
    r8 = t192;

    // 0x1800e64d3: imul rax, r14
    rax = t193;

    // 0x1800e64de: sub r9, rax
    r9 = t194;

    // 0x1800e64e1: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee7f = t202;
    *(uint8_t*)0x7fff001fee7e = t203;
    *(uint8_t*)0x7fff001fee7d = t204;
    *(uint8_t*)0x7fff001fee7c = t205;
    *(uint8_t*)0x7fff001fee7b = t206;
    *(uint8_t*)0x7fff001fee7a = t207;
    *(uint8_t*)0x7fff001fee79 = t208;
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
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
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
    *(uint8_t*)0x7fff001feebf = t216;
    *(uint8_t*)0x7fff001feebe = t217;
    *(uint8_t*)0x7fff001feebd = t218;
    *(uint8_t*)0x7fff001feebc = t219;
    *(uint8_t*)0x7fff001feebb = t220;
    *(uint8_t*)0x7fff001feeba = t221;
    *(uint8_t*)0x7fff001feeb9 = t222;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t223;
    *(uint8_t*)0x7fff001feec6 = t224;
    *(uint8_t*)0x7fff001feec5 = t225;
    *(uint8_t*)0x7fff001feec4 = t226;
    *(uint8_t*)0x7fff001feec3 = t227;
    *(uint8_t*)0x7fff001feec2 = t228;
    *(uint8_t*)0x7fff001feec1 = t229;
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
    *(uint8_t*)0x7fff001feee7 = t230;
    *(uint8_t*)0x7fff001feee6 = t231;
    *(uint8_t*)0x7fff001feee5 = t232;
    *(uint8_t*)0x7fff001feee4 = t233;
    *(uint8_t*)0x7fff001feee3 = t234;
    *(uint8_t*)0x7fff001feee2 = t235;
    *(uint8_t*)0x7fff001feee1 = t236;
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
    *(uint8_t*)0x7fff001feeff = t237;
    *(uint8_t*)0x7fff001feefe = t238;
    *(uint8_t*)0x7fff001feefd = t239;
    *(uint8_t*)0x7fff001feefc = t240;
    *(uint8_t*)0x7fff001feefb = t241;
    *(uint8_t*)0x7fff001feefa = t242;
    *(uint8_t*)0x7fff001feef9 = t243;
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
    *(uint8_t*)0x7fff001fef0f = t244;
    *(uint8_t*)0x7fff001fef0e = t245;
    *(uint8_t*)0x7fff001fef0d = t246;
    *(uint8_t*)0x7fff001fef0c = t247;
    *(uint8_t*)0x7fff001fef0b = t248;
    *(uint8_t*)0x7fff001fef0a = t249;
    *(uint8_t*)0x7fff001fef09 = t250;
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
    *(uint8_t*)0x7fff001fef37 = t251;
    *(uint8_t*)0x7fff001fef36 = t252;
    *(uint8_t*)0x7fff001fef35 = t253;
    *(uint8_t*)0x7fff001fef34 = t254;
    *(uint8_t*)0x7fff001fef33 = t255;
    *(uint8_t*)0x7fff001fef32 = t256;
    *(uint8_t*)0x7fff001fef31 = t257;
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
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
    *(uint8_t*)0x7fff001fef7f = t265;
    *(uint8_t*)0x7fff001fef7e = t266;
    *(uint8_t*)0x7fff001fef7d = t267;
    *(uint8_t*)0x7fff001fef7c = t268;
    *(uint8_t*)0x7fff001fef7b = t269;
    *(uint8_t*)0x7fff001fef7a = t270;
    *(uint8_t*)0x7fff001fef79 = t271;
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
    *(uint8_t*)0x7fff001fefbf = t272;
    *(uint8_t*)0x7fff001fefbe = t273;
    *(uint8_t*)0x7fff001fefbd = t274;
    *(uint8_t*)0x7fff001fefbc = t275;
    *(uint8_t*)0x7fff001fefbb = t276;
    *(uint8_t*)0x7fff001fefba = t277;
    *(uint8_t*)0x7fff001fefb9 = t278;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b9553: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181413339: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18141334a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181434c41: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181434c68: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x91521e3af830243f;

    // 0x181434c6e: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2813;

    // 0x181434c82: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x91521e3af8302440;

    // 0x181434ca0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x181434cee: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2937;

    // 0x181434d06: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x8e;
    *(uint8_t*)0x7fff001fed56 = 0x20;
    *(uint8_t*)0x7fff001fed55 = 0x38;
    *(uint8_t*)0x7fff001fed54 = 0x9c;
    *(uint8_t*)0x7fff001fed53 = 0x93;
    *(uint8_t*)0x7fff001fed52 = 0x26;
    *(uint8_t*)0x7fff001fed51 = 0xac;
    *(uint64_t*)0x7fff001fed50 = v2974;

    // 0x181434d16: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2991;

    // 0x181434d22: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t279;
    *(uint8_t*)0x7fff001fecee = t280;
    *(uint8_t*)0x7fff001feced = t281;
    *(uint8_t*)0x7fff001fecec = t282;
    *(uint8_t*)0x7fff001feceb = t283;
    *(uint8_t*)0x7fff001fecea = t284;
    *(uint8_t*)0x7fff001fece9 = t285;
    *(uint64_t*)0x7fff001fece8 = v3004;

    // 0x181434d31: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t286;
    *(uint8_t*)0x7fff001fecde = t287;
    *(uint8_t*)0x7fff001fecdd = t288;
    *(uint8_t*)0x7fff001fecdc = t289;
    *(uint8_t*)0x7fff001fecdb = t290;
    *(uint8_t*)0x7fff001fecda = t291;
    *(uint8_t*)0x7fff001fecd9 = t292;
    *(uint64_t*)0x7fff001fecd8 = v3017;

    // 0x181434d40: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3030;

    // 0x181434d4f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t293;
    *(uint8_t*)0x7fff001fee2e = t294;
    *(uint8_t*)0x7fff001fee2d = t295;
    *(uint8_t*)0x7fff001fee2c = t296;
    *(uint8_t*)0x7fff001fee2b = t297;
    *(uint8_t*)0x7fff001fee2a = t298;
    *(uint8_t*)0x7fff001fee29 = t299;
    *(uint64_t*)0x7fff001fee28 = v3043;

    // 0x181434d5b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t300;
    *(uint8_t*)0x7fff001fedee = t301;
    *(uint8_t*)0x7fff001feded = t302;
    *(uint8_t*)0x7fff001fedec = t303;
    *(uint8_t*)0x7fff001fedeb = t304;
    *(uint8_t*)0x7fff001fedea = t305;
    *(uint8_t*)0x7fff001fede9 = t306;
    *(uint64_t*)0x7fff001fede8 = v3056;

    // 0x181434d67: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t307;
    *(uint8_t*)0x7fff001fee0e = t308;
    *(uint8_t*)0x7fff001fee0d = t309;
    *(uint8_t*)0x7fff001fee0c = t310;
    *(uint8_t*)0x7fff001fee0b = t311;
    *(uint8_t*)0x7fff001fee0a = t312;
    *(uint8_t*)0x7fff001fee09 = t313;
    *(uint64_t*)0x7fff001fee08 = v3069;

    // 0x181434d73: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3082;

    // 0x181434d82: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t314;
    *(uint8_t*)0x7fff001fed66 = t315;
    *(uint8_t*)0x7fff001fed65 = t316;
    *(uint8_t*)0x7fff001fed64 = t317;
    *(uint8_t*)0x7fff001fed63 = t318;
    *(uint8_t*)0x7fff001fed62 = t319;
    *(uint8_t*)0x7fff001fed61 = t320;
    *(uint64_t*)0x7fff001fed60 = v3095;

    // 0x181434d91: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t321;
    *(uint8_t*)0x7fff001fedce = t322;
    *(uint8_t*)0x7fff001fedcd = t323;
    *(uint8_t*)0x7fff001fedcc = t324;
    *(uint8_t*)0x7fff001fedcb = t325;
    *(uint8_t*)0x7fff001fedca = t326;
    *(uint8_t*)0x7fff001fedc9 = t327;
    *(uint64_t*)0x7fff001fedc8 = v3108;

    // 0x181434d9d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3121;

    // 0x181434da9: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t328;
    *(uint8_t*)0x7fff001fecae = t329;
    *(uint8_t*)0x7fff001fecad = t330;
    *(uint8_t*)0x7fff001fecac = t331;
    *(uint8_t*)0x7fff001fecab = t332;
    *(uint8_t*)0x7fff001fecaa = t333;
    *(uint8_t*)0x7fff001feca9 = t334;
    *(uint64_t*)0x7fff001feca8 = v3134;

    // 0x181434db8: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3147;

    // 0x181434dc7: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3160;

    // 0x181434dd6: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3173;

    // 0x181434de4: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3188;

    // 0x181434dee: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2843;

    // 0x181434dfa: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3226;

    // 0x181434e24: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x181434e3c: cmp r11, rcx
    *(bytes<0>*)<sym> = v3310;

    // 0x181434e42: cmp r9, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181434ebe: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181434ec5: mov qword ptr [rbp - 0x178], r14
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3504;

    // 0x181434ed3: mov dword ptr [rbp - 0x8c], r11d
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x181434eea: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3364;

    // 0x181434f13: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3469;

    // 0x181434f26: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181434f2c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3636;

    // 0x181434f3a: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3649;

    // 0x181434f85: cmp r14, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x181434f90: mov qword ptr [rbx + r14], r9
    *(uint64_t*)0x7fff001fedb8 = v3755;

    // 0x181434f97: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3770;

    // 0x181434fa2: mov dword ptr [rbp - 0x88], r11d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x1;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x181434fdb: mov qword ptr [r9 + r14], rcx
    *(uint64_t*)0x7fff001fedb8 = v3841;

    // 0x181434ffe: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xd14b3949913ca03b;

    // 0x181435004: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3887;

    // 0x181435018: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xd14b3949913ca03c;

    // 0x181435087: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v4034;

    // 0x18143509b: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3792;

    // 0x1814350e6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3825;

    // 0x181435105: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v4193;

    // 0x181435153: and r13d, esi
    *(bytes<0>*)<sym> = t335;

    // 0x181435156: cmp rbx, r14
    *(bytes<0>*)<sym> = t336;

    // 0x181435159: adc r15d, ecx
    *(bytes<0>*)<sym> = t337;

    // 0x181435162: cmp rbx, r8
    *(bytes<0>*)<sym> = t338;

    // 0x181435165: sbb r15d, r13d
    *(bytes<0>*)<sym> = t339;

    // 0x181435173: mov qword ptr [r9 + rbx], r15
    *(uint8_t*)0x7fff001fedbf = t340;
    *(uint8_t*)0x7fff001fedbe = t341;
    *(uint8_t*)0x7fff001fedbd = t342;
    *(uint8_t*)0x7fff001fedbc = t343;
    *(uint8_t*)0x7fff001fedbb = t344;
    *(uint8_t*)0x7fff001fedba = t345;
    *(uint8_t*)0x7fff001fedb9 = t346;
    *(uint64_t*)0x7fff001fedb8 = v4351;

    // 0x1814351f1: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t347;
    *(uint8_t*)0x7fff001fed3e = t348;
    *(uint8_t*)0x7fff001fed3d = t349;
    *(uint8_t*)0x7fff001fed3c = t350;
    *(uint8_t*)0x7fff001fed3b = t351;
    *(uint8_t*)0x7fff001fed3a = t352;
    *(uint8_t*)0x7fff001fed39 = t353;
    *(uint64_t*)0x7fff001fed38 = v4493;

    // 0x181435212: and r8d, esi
    *(bytes<0>*)<sym> = t354;

    // 0x181435219: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4552;

    // 0x181435233: cmp r9, rsi
    *(bytes<0>*)<sym> = t355;

    // 0x181435236: adc eax, ecx
    *(bytes<0>*)<sym> = t356;

    // 0x18143523b: cmp r9, rdx
    *(bytes<0>*)<sym> = t357;

    // 0x18143523e: sbb eax, r8d
    *(bytes<0>*)<sym> = t358;

    // 0x181435274: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t359;
    *(uint8_t*)0x7fff001fed36 = t360;
    *(uint8_t*)0x7fff001fed35 = t361;
    *(uint8_t*)0x7fff001fed34 = t362;
    *(uint8_t*)0x7fff001fed33 = t363;
    *(uint8_t*)0x7fff001fed32 = t364;
    *(uint8_t*)0x7fff001fed31 = t365;
    *(uint64_t*)0x7fff001fed30 = v4686;

    // 0x1814352dd: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t366;
    *(uint8_t*)0x7fff001fece6 = t367;
    *(uint8_t*)0x7fff001fece5 = t368;
    *(uint8_t*)0x7fff001fece4 = t369;
    *(uint8_t*)0x7fff001fece3 = t370;
    *(uint8_t*)0x7fff001fece2 = t371;
    *(uint8_t*)0x7fff001fece1 = t372;
    *(uint64_t*)0x7fff001fece0 = v4817;

    // 0x181435306: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4868;

    // 0x18143534e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4955;

    // 0x18143539b: cmp r8, rax
    *(bytes<0>*)<sym> = t373;

    // 0x1814353a1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5066;

    // 0x1814353d7: and r8d, esi
    *(bytes<0>*)<sym> = t374;

    // 0x1814353da: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t375;
    *(uint8_t*)0x7fff001fecfe = t376;
    *(uint8_t*)0x7fff001fecfd = t377;
    *(uint8_t*)0x7fff001fecfc = t378;
    *(uint8_t*)0x7fff001fecfb = t379;
    *(uint8_t*)0x7fff001fecfa = t380;
    *(uint8_t*)0x7fff001fecf9 = t381;
    *(uint64_t*)0x7fff001fecf8 = v5126;

    // 0x18143542d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5233;

    // 0x181435475: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5320;

    // 0x1814354bf: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814354c6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5424;

    // 0x1814354da: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5441;

    // 0x181435611: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x4f;
    *(uint8_t*)0x7fff001fed8e = 0xa;
    *(uint8_t*)0x7fff001fed8d = 0xe;
    *(uint8_t*)0x7fff001fed8c = 0x4c;
    *(uint8_t*)0x7fff001fed8b = 0xd;
    *(uint8_t*)0x7fff001fed8a = 0xf3;
    *(uint8_t*)0x7fff001fed89 = 0x6c;
    *(uint64_t*)0x7fff001fed88 = v4373;

    // 0x181435621: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5827;

    // 0x181435647: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5870;

    // 0x18143567a: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x11;
    *(uint8_t*)0x7fff001fed26 = 0xca;
    *(uint8_t*)0x7fff001fed25 = 0x11;
    *(uint8_t*)0x7fff001fed24 = 0x49;
    *(uint8_t*)0x7fff001fed23 = 0xe8;
    *(uint8_t*)0x7fff001fed22 = 0x45;
    *(uint8_t*)0x7fff001fed21 = 0xb0;
    *(uint64_t*)0x7fff001fed20 = v5941;

    // 0x18143568b: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t382;
    *(uint8_t*)0x7fff001fed4e = t383;
    *(uint8_t*)0x7fff001fed4d = t384;
    *(uint8_t*)0x7fff001fed4c = t385;
    *(uint8_t*)0x7fff001fed4b = t386;
    *(uint8_t*)0x7fff001fed4a = t387;
    *(uint8_t*)0x7fff001fed49 = t388;
    *(uint64_t*)0x7fff001fed48 = v5959;

    // 0x1814356e7: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xc;
    *(uint8_t*)0x7fff001fedf6 = 0xb5;
    *(uint8_t*)0x7fff001fedf5 = 0xd;
    *(uint8_t*)0x7fff001fedf4 = 0xe3;
    *(uint8_t*)0x7fff001fedf3 = 0xcb;
    *(uint8_t*)0x7fff001fedf2 = 0x8d;
    *(uint8_t*)0x7fff001fedf1 = 0x68;
    *(uint64_t*)0x7fff001fedf0 = v6073;

    // 0x1814356fa: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6116;

    // 0x181435775: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6257;

    // 0x18143578c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x207a1c3677b67683;

    // 0x181435793: mov dword ptr [rbp - 0x84], edi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1814357d8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3b67754a8163a246;

    // 0x1814357df: mov dword ptr [rbp - 0x80], r11d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x18143581f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xabc13b4ed2eb5b16;

    // 0x18143582b: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x181435864: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0xe3;
    *(uint8_t*)0x7fff001fedfe = 0xa2;
    *(uint8_t*)0x7fff001fedfd = 0x99;
    *(uint8_t*)0x7fff001fedfc = 0x58;
    *(uint8_t*)0x7fff001fedfb = 0xb7;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x90;
    *(uint64_t*)0x7fff001fedf8 = v6551;

    // 0x181435946: and ecx, edx
    *(bytes<0>*)<sym> = t389;

    // 0x181435960: cmp r8, r10
    *(bytes<0>*)<sym> = t390;

    // 0x181435963: adc r13d, r9d
    *(bytes<0>*)<sym> = t391;

    // 0x181435969: cmp r8, rsi
    *(bytes<0>*)<sym> = t392;

    // 0x18143596c: sbb r13d, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x181435a09: cmp r10, r8
    *(bytes<0>*)<sym> = 0x3247bf;

    // 0x181435a21: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001fedbf = t394;
    *(uint8_t*)0x7fff001fedbe = t395;
    *(uint8_t*)0x7fff001fedbd = t396;
    *(uint8_t*)0x7fff001fedbc = t397;
    *(uint8_t*)0x7fff001fedbb = t398;
    *(uint8_t*)0x7fff001fedba = t399;
    *(uint8_t*)0x7fff001fedb9 = t400;
    *(uint64_t*)0x7fff001fedb8 = v7116;

    // 0x181435a37: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t401;
    *(uint8_t*)0x7fff001fee0e = t402;
    *(uint8_t*)0x7fff001fee0d = t403;
    *(uint8_t*)0x7fff001fee0c = t404;
    *(uint8_t*)0x7fff001fee0b = t405;
    *(uint8_t*)0x7fff001fee0a = t406;
    *(uint8_t*)0x7fff001fee09 = t407;
    *(uint64_t*)0x7fff001fee08 = v7131;

    // 0x181435a42: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t401;
    *(uint8_t*)0x7fff001fee46 = t402;
    *(uint8_t*)0x7fff001fee45 = t403;
    *(uint8_t*)0x7fff001fee44 = t404;
    *(uint8_t*)0x7fff001fee43 = t405;
    *(uint8_t*)0x7fff001fee42 = t406;
    *(uint8_t*)0x7fff001fee41 = t407;
    *(uint64_t*)0x7fff001fee40 = v7131;

    // 0x181435a46: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t408;
    *(uint8_t*)0x7fff001feebe = t409;
    *(uint8_t*)0x7fff001feebd = t410;
    *(uint8_t*)0x7fff001feebc = t411;
    *(uint8_t*)0x7fff001feebb = t412;
    *(uint8_t*)0x7fff001feeba = t413;
    *(uint8_t*)0x7fff001feeb9 = t414;
    *(uint64_t*)0x7fff001feeb8 = v7033;

    // 0x181435ac2: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t415;
    *(uint8_t*)0x7fff001feec6 = t416;
    *(uint8_t*)0x7fff001feec5 = t417;
    *(uint8_t*)0x7fff001feec4 = t418;
    *(uint8_t*)0x7fff001feec3 = t419;
    *(uint8_t*)0x7fff001feec2 = t420;
    *(uint8_t*)0x7fff001feec1 = t421;
    *(uint64_t*)0x7fff001feec0 = v7320;

    // 0x181435b0b: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7397;

    // 0x181435b32: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7431;

    // 0x181435b6c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t422;
    *(uint8_t*)0x7fff001fedce = t423;
    *(uint8_t*)0x7fff001fedcd = t424;
    *(uint8_t*)0x7fff001fedcc = t425;
    *(uint8_t*)0x7fff001fedcb = t426;
    *(uint8_t*)0x7fff001fedca = t427;
    *(uint8_t*)0x7fff001fedc9 = t428;
    *(uint64_t*)0x7fff001fedc8 = v7500;

    // 0x181435b92: mov qword ptr [r10 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t429;
    *(uint8_t*)0x7fff001fef0e = t430;
    *(uint8_t*)0x7fff001fef0d = t431;
    *(uint8_t*)0x7fff001fef0c = t432;
    *(uint8_t*)0x7fff001fef0b = t433;
    *(uint8_t*)0x7fff001fef0a = t434;
    *(uint8_t*)0x7fff001fef09 = t435;
    *(uint64_t*)0x7fff001fef08 = v7558;

    // 0x181435c39: mov qword ptr [rax + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t436;
    *(uint8_t*)0x7fff001fef3e = t437;
    *(uint8_t*)0x7fff001fef3d = t438;
    *(uint8_t*)0x7fff001fef3c = t439;
    *(uint8_t*)0x7fff001fef3b = t440;
    *(uint8_t*)0x7fff001fef3a = t441;
    *(uint8_t*)0x7fff001fef39 = t442;
    *(uint64_t*)0x7fff001fef38 = v7726;

    // 0x181435c78: mov qword ptr [rax + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t443;
    *(uint8_t*)0x7fff001fef66 = t444;
    *(uint8_t*)0x7fff001fef65 = t445;
    *(uint8_t*)0x7fff001fef64 = t446;
    *(uint8_t*)0x7fff001fef63 = t447;
    *(uint8_t*)0x7fff001fef62 = t448;
    *(uint8_t*)0x7fff001fef61 = t449;
    *(uint64_t*)0x7fff001fef60 = v7814;

    // 0x181435c93: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7545;

    // 0x181435ca1: mov qword ptr [r14 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t450;
    *(uint8_t*)0x7fff001fef7e = t451;
    *(uint8_t*)0x7fff001fef7d = t452;
    *(uint8_t*)0x7fff001fef7c = t453;
    *(uint8_t*)0x7fff001fef7b = t454;
    *(uint8_t*)0x7fff001fef7a = t455;
    *(uint8_t*)0x7fff001fef79 = t456;
    *(uint64_t*)0x7fff001fef78 = v7878;

    // 0x181435cdf: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7947;

    // 0x181435de0: mov qword ptr [r14 + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t457;
    *(uint8_t*)0x7fff001fefbe = t458;
    *(uint8_t*)0x7fff001fefbd = t459;
    *(uint8_t*)0x7fff001fefbc = t460;
    *(uint8_t*)0x7fff001fefbb = t461;
    *(uint8_t*)0x7fff001fefba = t462;
    *(uint8_t*)0x7fff001fefb9 = t463;
    *(uint64_t*)0x7fff001fefb8 = v8072;

    // 0x181435de7: mov qword ptr [r14 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8226;

    // 0x181435dee: mov qword ptr [r14 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8218;

    // 0x181435e1c: mov qword ptr [r14 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v8285;

    // 0x181435f04: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t464;
    *(uint8_t*)0x7fff001fefde = t465;
    *(uint8_t*)0x7fff001fefdd = t466;
    *(uint8_t*)0x7fff001fefdc = t467;
    *(uint8_t*)0x7fff001fefdb = t468;
    *(uint8_t*)0x7fff001fefda = t469;
    *(uint8_t*)0x7fff001fefd9 = t470;
    *(uint64_t*)0x7fff001fefd8 = v8540;

    // 0x181435f0b: mov qword ptr [r13 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8338;

    // 0x1803a679d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x1803a67a2;

    // 0x1803a67aa: call 0x1800e641a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1803a67af;

    // 0x1800e641a: push r15
    *(uint8_t*)0x7fff001feff7 = t471;
    *(uint8_t*)0x7fff001feff6 = t472;
    *(uint8_t*)0x7fff001feff5 = t473;
    *(uint8_t*)0x7fff001feff4 = t474;
    *(uint8_t*)0x7fff001feff3 = t475;
    *(uint8_t*)0x7fff001feff2 = t476;
    *(uint8_t*)0x7fff001feff1 = t477;
    *(uint64_t*)0x7fff001feff0 = v8840;

    // 0x1800e641c: push r14
    *(uint8_t*)0x7fff001fefef = t478;
    *(uint8_t*)0x7fff001fefee = t479;
    *(uint8_t*)0x7fff001fefed = t480;
    *(uint8_t*)0x7fff001fefec = t481;
    *(uint8_t*)0x7fff001fefeb = t482;
    *(uint8_t*)0x7fff001fefea = t483;
    *(uint8_t*)0x7fff001fefe9 = t484;
    *(uint64_t*)0x7fff001fefe8 = v8844;

    // 0x1800e641e: push rsi
    *(uint8_t*)0x7fff001fefe7 = t485;
    *(uint8_t*)0x7fff001fefe6 = t486;
    *(uint8_t*)0x7fff001fefe5 = t487;
    *(uint8_t*)0x7fff001fefe4 = t488;
    *(uint8_t*)0x7fff001fefe3 = t489;
    *(uint8_t*)0x7fff001fefe2 = t490;
    *(uint8_t*)0x7fff001fefe1 = t491;
    *(uint64_t*)0x7fff001fefe0 = v8860;

    // 0x1800e641f: push rdi
    *(uint8_t*)0x7fff001fefdf = t492;
    *(uint8_t*)0x7fff001fefde = t493;
    *(uint8_t*)0x7fff001fefdd = t494;
    *(uint8_t*)0x7fff001fefdc = t495;
    *(uint8_t*)0x7fff001fefdb = t496;
    *(uint8_t*)0x7fff001fefda = t497;
    *(uint8_t*)0x7fff001fefd9 = t498;
    *(uint64_t*)0x7fff001fefd8 = v8818;

    // 0x1800e6420: push rbx
    *(uint8_t*)0x7fff001fefd7 = t499;
    *(uint8_t*)0x7fff001fefd6 = t500;
    *(uint8_t*)0x7fff001fefd5 = t501;
    *(uint8_t*)0x7fff001fefd4 = t502;
    *(uint8_t*)0x7fff001fefd3 = t503;
    *(uint8_t*)0x7fff001fefd2 = t504;
    *(uint8_t*)0x7fff001fefd1 = t505;
    *(uint64_t*)0x7fff001fefd0 = v8852;

    // 0x1800e64e1: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0xe;
    *(uint8_t*)0x7fff001fefa9 = 0x64;
    *(uint64_t*)0x7fff001fefa8 = 0x1800e64e4;

    // 0xe87766c431a4a78a: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t506;
    *(uint8_t*)0xb6c7d6439208e364 = t506;

    // 0xe87766c431a4a78c: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t507;
    *(uint8_t*)0xb6c7d6439208e364 = t507;

    // 0xe87766c431a4a78e: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t508;
    *(uint8_t*)0xb6c7d6439208e364 = t508;

    // 0xe87766c431a4a790: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t509;
    *(uint8_t*)0xb6c7d6439208e364 = t509;

    // 0xe87766c431a4a792: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t510;
    *(uint8_t*)0xb6c7d6439208e364 = t510;

    // 0xe87766c431a4a794: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t511;
    *(uint8_t*)0xb6c7d6439208e364 = t511;

    // 0xe87766c431a4a796: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t512;
    *(uint8_t*)0xb6c7d6439208e364 = t512;

    // 0xe87766c431a4a798: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t513;
    *(uint8_t*)0xb6c7d6439208e364 = t513;

    // 0xe87766c431a4a79a: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t514;
    *(uint8_t*)0xb6c7d6439208e364 = t514;

    // 0xe87766c431a4a79c: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t515;
    *(uint8_t*)0xb6c7d6439208e364 = t515;

    // 0xe87766c431a4a79e: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t516;
    *(uint8_t*)0xb6c7d6439208e364 = t516;

    // 0xe87766c431a4a7a0: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t517;
    *(uint8_t*)0xb6c7d6439208e364 = t517;

    // 0xe87766c431a4a7a2: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t518;
    *(uint8_t*)0xb6c7d6439208e364 = t518;

    // 0xe87766c431a4a7a4: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t519;
    *(uint8_t*)0xb6c7d6439208e364 = t519;

    // 0xe87766c431a4a7a6: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t520;
    *(uint8_t*)0xb6c7d6439208e364 = t520;

    // 0xe87766c431a4a7a8: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t521;
    *(uint8_t*)0xb6c7d6439208e364 = t521;

    // 0xe87766c431a4a7aa: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t522;
    *(uint8_t*)0xb6c7d6439208e364 = t522;

    // 0xe87766c431a4a7ac: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t523;
    *(uint8_t*)0xb6c7d6439208e364 = t523;

    // 0xe87766c431a4a7ae: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t524;
    *(uint8_t*)0xb6c7d6439208e364 = t524;

    // 0xe87766c431a4a7b0: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t525;
    *(uint8_t*)0xb6c7d6439208e364 = t525;

    // 0xe87766c431a4a7b2: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t526;
    *(uint8_t*)0xb6c7d6439208e364 = t526;

    // 0xe87766c431a4a7b4: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t527;
    *(uint8_t*)0xb6c7d6439208e364 = t527;

    // 0xe87766c431a4a7b6: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t528;
    *(uint8_t*)0xb6c7d6439208e364 = t528;

    // 0xe87766c431a4a7b8: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t529;
    *(uint8_t*)0xb6c7d6439208e364 = t529;

    // 0xe87766c431a4a7ba: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t530;
    *(uint8_t*)0xb6c7d6439208e364 = t530;

    // 0xe87766c431a4a7bc: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t531;
    *(uint8_t*)0xb6c7d6439208e364 = t531;

    // 0xe87766c431a4a7be: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t532;
    *(uint8_t*)0xb6c7d6439208e364 = t532;

    // 0xe87766c431a4a7c0: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t533;
    *(uint8_t*)0xb6c7d6439208e364 = t533;

    // 0xe87766c431a4a7c2: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t534;
    *(uint8_t*)0xb6c7d6439208e364 = t534;

    // 0xe87766c431a4a7c4: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t535;
    *(uint8_t*)0xb6c7d6439208e364 = t535;

    // 0xe87766c431a4a7c6: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t536;
    *(uint8_t*)0xb6c7d6439208e364 = t536;

    // 0xe87766c431a4a7c8: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t537;
    *(uint8_t*)0xb6c7d6439208e364 = t537;

    // 0xe87766c431a4a7ca: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t538;
    *(uint8_t*)0xb6c7d6439208e364 = t538;

    // 0xe87766c431a4a7cc: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t539;
    *(uint8_t*)0xb6c7d6439208e364 = t539;

    // 0xe87766c431a4a7ce: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t540;
    *(uint8_t*)0xb6c7d6439208e364 = t540;

    // 0xe87766c431a4a7d0: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t541;
    *(uint8_t*)0xb6c7d6439208e364 = t541;

    // 0xe87766c431a4a7d2: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t542;
    *(uint8_t*)0xb6c7d6439208e364 = t542;

    // 0xe87766c431a4a7d4: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t543;
    *(uint8_t*)0xb6c7d6439208e364 = t543;

    // 0xe87766c431a4a7d6: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t544;
    *(uint8_t*)0xb6c7d6439208e364 = t544;

    // 0xe87766c431a4a7d8: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t545;
    *(uint8_t*)0xb6c7d6439208e364 = t545;

    // 0xe87766c431a4a7da: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t546;
    *(uint8_t*)0xb6c7d6439208e364 = t546;

    // 0xe87766c431a4a7dc: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t547;
    *(uint8_t*)0xb6c7d6439208e364 = t547;

    // 0xe87766c431a4a7de: add byte ptr [rax], al
    *(uint8_t*)0xb6c7d6439208e364 = t548;
    *(uint8_t*)0xb6c7d6439208e364 = t548;
```
