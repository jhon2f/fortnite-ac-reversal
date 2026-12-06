# Devirtualized pseudocode — chain bdll_1803ca442

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ca442` |
| seed | `0x7bb956407b35d58b` |
| insns_emulated | `3673` |
| expected_insns | `941` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b29` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 6419 |
| stmts after lifting | 2257 |
| constant-only writes before fold | 1011 |
| constant-only writes after fold  | 1011 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 543 |
| CSE duplicate RHS avoided | 73 |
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
   rip = 0xb0298e54db681b2b
```

## CSE common sub-expressions

```
    t1 = (v2955 + v2923)
    t2 = (v2978 >> 0x28)
    t3 = (0x8 + v2976)
    t4 = (v2987 & v2989)
    t5 = zext<?>(v3006)
    t6 = (v3007 << 0x28)
    t7 = (v3173 | v2991)
    t8 = (v3187 - v3180)
    t9 = zext<?>(v3201)
   t10 = (v2870 - v2976)
   t11 = zext<?>(v3227)
   t12 = zext<?>(v3303)
   t13 = zext<?>(v3314)
   t14 = (v3366 & v3368)
   t15 = (0x8 + v3093)
   t16 = (v3377 & v3368)
   t17 = (v3353 >> 0x28)
   t18 = zext<?>(v3401)
   t19 = (v3402 << 0x28)
   t20 = (v3410 | v3379)
   t21 = (v3426 + v3433)
   t22 = (v3435 - v3417)
   t23 = (v3451 + v3443)
   t24 = (v3514 - v3417)
   t25 = (v3507 + v3516)
   t26 = (v3524 - v3461)
   t27 = (v3540 + v3532)
   t28 = (v3417 + v3461)
   t29 = (v3550 + v3558)
   t30 = (v3516 + v3609)
   t31 = (v3627 - v3461)
   t32 = (v3635 - v3558)
   t33 = (v3651 + v3643)
   t34 = (v3889 + v3433)
   t35 = (v3896 - v3880)
   t36 = (v3914 + v3906)
   t37 = (v3924 + v3880)
   t38 = (v3938 - v3928)
   t39 = (v3953 + v3945)
   t40 = (v3969 - v3928)
   t41 = (v3976 - v3963)
   t42 = (v3992 + v3984)
   t43 = (v3963 + v3928)
   t44 = (v4010 + v4002)
   t45 = (v4012 + v4020)
   t46 = (v4032 - v3898)
   t47 = (v4042 + v4034)
   t48 = concat(extract<63:8>(v4034), 0x0)
   t49 = concat(extract<63:8>(v4034), 0x1)
   t50 = (v4063 + v3898)
   t51 = (v4462 ^ v4458)
   t52 = (v4464 * v4458)
   t53 = (v4475 >> 0x3c)
   t54 = (v4484 >> 0x20)
   t55 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t56 = (v4493 ^ v4471)
   t57 = (v4509 ^ v4507)
   t58 = (v4511 * v4507)
   t59 = (v4522 >> 0x3c)
   t60 = (v4531 >> 0x20)
   t61 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t62 = (v4500 * v4458)
   t63 = (v4540 ^ v4518)
   t64 = (v4551 * v4507)
   t65 = (v4547 ^ v4558)
   t66 = (v4571 ^ v4569)
   t67 = (v4573 * v4569)
   t68 = (v4584 >> 0x3c)
   t69 = (v4593 >> 0x20)
   t70 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t71 = (v4609 ^ v4562)
   t72 = (v4602 ^ v4580)
   t73 = (v4629 * v4569)
   t74 = (v4636 ^ v4558)
   t75 = (v4647 ^ v4640)
   t76 = (v4671 ^ v4669)
   t77 = (v4673 * v4669)
   t78 = (v4684 >> 0x3c)
   t79 = (v4693 >> 0x20)
   t80 = (v4695 >> (zext<64>(extract<7:0>(v4686)) & 0x3f))
   t81 = (v4702 ^ v4680)
   t82 = (v4709 * v4669)
   t83 = (v4716 ^ v4558)
   t84 = (v4727 ^ v4720)
   t85 = (v4789 | v4611)
   t86 = (v4791 | v4736)
   t87 = concat(0x0, ((v4810 == 1) ? 0x1 : 0x0))
   t88 = (v4818 ^ v4816)
   t89 = (v4820 * v4816)
   t90 = (v4831 >> 0x3c)
   t91 = (v4840 >> 0x20)
   t92 = (v4842 >> (zext<64>(extract<7:0>(v4833)) & 0x3f))
   t93 = zext<?>(v4869)
   t94 = (v4849 ^ v4827)
   t95 = (v4888 * v4816)
   t96 = (v4895 ^ v4558)
   t97 = (v4925 - v4917)
   t98 = (v4935 + v4927)
   t99 = (v4937 * v4870)
  t100 = (v4945 + v4917)
  t101 = (v5159 - v4949)
  t102 = (v5354 - v4949)
  t103 = (v5361 - v5182)
  t104 = (v5379 ^ v5377)
  t105 = (v5381 * v5377)
  t106 = (v5392 >> 0x3c)
  t107 = (v5401 >> 0x20)
  t108 = (v5403 >> (zext<64>(extract<7:0>(v5394)) & 0x3f))
  t109 = (v5417 + v5369)
  t110 = (v5410 ^ v5388)
  t111 = (v5427 * v5377)
  t112 = (v5440 ^ v5438)
  t113 = (v5442 * v5438)
  t114 = (v5453 >> 0x3c)
  t115 = (v5462 >> 0x20)
  t116 = (v5464 >> (zext<64>(extract<7:0>(v5455)) & 0x3f))
  t117 = (v5471 ^ v5449)
  t118 = (v5478 * v5438)
  t119 = (v5434 ^ v5485)
  t120 = (v5496 ^ v5489)
  t121 = (v5507 ^ v5505)
  t122 = (v5509 * v5505)
  t123 = (v5520 >> 0x3c)
  t124 = (v5529 >> 0x20)
  t125 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
  t126 = (v5538 ^ v5516)
  t127 = (v5545 * v5505)
  t128 = (v5552 ^ v5485)
  t129 = (v5565 ^ v5563)
  t130 = (v5567 * v5563)
  t131 = (v5578 >> 0x3c)
  t132 = (v5587 >> 0x20)
  t133 = (v5589 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
  t134 = (v5603 ^ v5556)
  t135 = (v5605 | v5498)
  t136 = (v5596 ^ v5574)
  t137 = (v5619 * v5563)
  t138 = (v5626 ^ v5485)
  t139 = (v5637 ^ v5630)
  t140 = (v5674 + v4949)
  t141 = (v5684 - v5676)
  t142 = (v5639 | v5612)
  t143 = concat(0x0, ((v5723 == 1) ? 0x1 : 0x0))
  t144 = (v5729 ^ v5727)
  t145 = (v5731 * v5727)
  t146 = (v5742 >> 0x3c)
  t147 = (v5751 >> 0x20)
  t148 = (v5753 >> (zext<64>(extract<7:0>(v5744)) & 0x3f))
  t149 = concat(v3163, v3164, v3165, v3166, v3167, v3168, v3501, v3502)
  t150 = zext<?>(v5773)
  t151 = (v5760 ^ v5738)
  t152 = (v5781 * v5727)
  t153 = (v5788 ^ v5485)
  t154 = (v5792 - v4949)
  t155 = (v5810 - v5182)
  t156 = (v5826 - v5707)
  t157 = (v5842 + v5834)
  t158 = (v5676 + v3015)
  t159 = (v5852 + v5707)
  t160 = (v5868 + v5860)
  t161 = (v5844 * v5774)
  t162 = (v5870 + v5878)
  t163 = (v5903 | v4611)
  t164 = (v5914 - v5771)
  t165 = concat(extract<63:8>(v5707), 0x0)
  t166 = zext<?>(v5948)
  t167 = concat(extract<63:8>(v5949), 0x54)
  t168 = (v5905 | v4649)
  t169 = concat(extract<63:8>(v5958), ((v5963 == 0) ? 0x1 : 0x0))
  t170 = concat(extract<63:8>(v5958), (((v5963 == 0) ? 0x1 : 0x0) & 0x54))
  t171 = zext<?>(v5982)
  t172 = (v5983 | v5930)
  t173 = (v5994 * v5916)
  t174 = (v6005 * v5912)
  t175 = (v6007 - v5771)
  t176 = (v5771 + v6001)
  t177 = (v6011 - v6001)
  t178 = (v6027 * v5774)
  t179 = (v6035 + v6019)
  t180 = (v6073 - v6071)
  t181 = (v6083 | v4757)
  t182 = (v6099 * v6075)
  t183 = (v6105 - v6071)
  t184 = (v6107 - v6101)
  t185 = (v6075 - v6101)
  t186 = (v6101 + v6071)
  t187 = (v6131 + v6141)
  t188 = (v6123 - v6141)
  t189 = (v6115 - v6141)
  t190 = (v6175 + v6199)
  t191 = (v6211 - v6199)
  t192 = (v6213 * v5774)
  t193 = (v6221 + v6203)
  t194 = concat(extract<63:8>(v5949), 0x0)
  t195 = zext<?>(v6262)
  t196 = zext<?>(v6279)
  t197 = zext<?>(v6299)
  t198 = zext<?>(v6307)
  t199 = (v6308 * v6291)
  t200 = (0x20 + v5912)
  t201 = (v6321 & v6319)
  t202 = (v6338 + v6340)
  t203 = (v6350 * v6342)
  t204 = (v5912 >> 0x25)
  t205 = zext<?>(v6371)
  t206 = (v6372 << 0x25)
  t207 = (v6323 + v6398)
  t208 = (v6400 + v6391)
  t209 = (v6408 - v6352)
  t210 = (v6416 + v6340)
  t211 = (v6444 - v6352)
  t212 = (v6352 + v6452)
  t213 = (v6456 - v6452)
  t214 = (v6474 - v6464)
  t215 = (v6502 + v6494)
  t216 = (v6512 + v6464)
  t217 = (v6522 - v6540)
  t218 = (v6530 + v6540)
  t219 = (v6544 * v5774)
  t220 = (v6552 + v6560)
  t221 = -(v6589)
  t222 = (v6605 - v6601)
  t223 = (v6613 * v6621)
  t224 = (v6623 + v6601)
  t225 = (v6589 + v6627)
  t226 = (v6654 | v5930)
  t227 = -(v6627)
  t228 = (v6663 * v6656)
  t229 = (v6671 + v6643)
  t230 = (v6683 | v6621)
  t231 = (v6690 | v6647)
  t232 = (v6704 * v6697)
  t233 = (v6706 + v2800)
  t234 = (v6874 - v6867)
  t235 = (v6092 * v6876)
  t236 = (v6888 - v6867)
  t237 = (v6898 - v6884)
  t238 = (v6876 - v6884)
  t239 = (v6884 + v6867)
  t240 = (v6918 + v6930)
  t241 = (v6910 - v6930)
  t242 = (v6902 - v6930)
  t243 = (v6964 + v6988)
  t244 = (v7000 - v6988)
  t245 = (v7002 * v5774)
  t246 = (v7010 + v6992)
  t247 = (v6900 * v7026)
  t248 = (v7033 + v6867)
  t249 = zext<?>(v7064)
  t250 = zext<?>(v7074)
  t251 = concat(extract<63:16>(v7075), (extract<15:0>(v7074) - (0xffff + zext<?>(v7086))))
  t252 = concat(extract<63:16>(v7065), (extract<15:0>(v7064) + zext<?>(v7113)))
  t253 = zext<?>(v7140)
  t254 = zext<?>(v7149)
  t255 = zext<?>(v7166)
  t256 = -(v7167)
  t257 = (v7198 * v7026)
  t258 = (v7206 + v7167)
  t259 = (v7233 * v7241)
  t260 = (v7247 - v7243)
  t261 = (v7257 + v7249)
  t262 = (v7243 + v7231)
  t263 = (v7277 + v7267)
  t264 = (v7259 * v5774)
  t265 = (v7279 + v7287)
  t266 = (v7312 + v4899)
  t267 = (v7383 * v7241)
  t268 = (v7373 - v7391)
  t269 = (v7403 + v7395)
  t270 = (v7395 - v7413)
  t271 = (v7425 + v7417)
  t272 = (v7447 + v7439)
  t273 = (v7439 - v7457)
  t274 = (v7469 + v7461)
  t275 = (v7471 * v5774)
  t276 = (v7483 + v7391)
  t277 = (v7491 + v7413)
  t278 = (v7507 + v7457)
  t279 = (v7515 + v7479)
  t280 = (v7531 + v7523)
  t281 = (v7533 + v5882)
  t282 = (v7767 * v7765)
  t283 = (v7773 >> 0x20)
  t284 = (v7782 >> 0x3c)
  t285 = (v7775 >> (zext<64>(extract<7:0>(v7784)) & 0x3f))
  t286 = (v7769 ^ v7791)
  t287 = (v7829 * v7765)
  t288 = (v7836 ^ v7603)
  t289 = (v7891 * v7840)
  t290 = (v7897 ^ v7893)
  t291 = zext<?>(v7919)
  t292 = (v7929 * v7840)
  t293 = (v7935 ^ v7931)
  t294 = (((v7963 | v7967) == 1) ? v7881 : v7953)
  t295 = (((~(v7984) & ~(v7988)) == 1) ? v7937 : v7980)
  t296 = (v7992 * v7840)
  t297 = (v7998 ^ v7603)
  t298 = (v8011 ^ v7994)
  t299 = (v8025 * v7840)
  t300 = (v8031 - v8027)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2050)
  t309 = extract<55:48>(v2050)
  t310 = extract<47:40>(v2050)
  t311 = extract<39:32>(v2050)
  t312 = extract<31:24>(v2050)
  t313 = extract<23:16>(v2050)
  t314 = extract<15:8>(v2050)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2054)
  t344 = extract<55:48>(v2054)
  t345 = extract<47:40>(v2054)
  t346 = extract<39:32>(v2054)
  t347 = extract<31:24>(v2054)
  t348 = extract<23:16>(v2054)
  t349 = extract<15:8>(v2054)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2247)
  t358 = extract<55:48>(v2247)
  t359 = extract<47:40>(v2247)
  t360 = extract<39:32>(v2247)
  t361 = extract<31:24>(v2247)
  t362 = extract<23:16>(v2247)
  t363 = extract<15:8>(v2247)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2053)
  t372 = extract<55:48>(v2053)
  t373 = extract<47:40>(v2053)
  t374 = extract<39:32>(v2053)
  t375 = extract<31:24>(v2053)
  t376 = extract<23:16>(v2053)
  t377 = extract<15:8>(v2053)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v2957)
  t386 = extract<55:48>(v2957)
  t387 = extract<47:40>(v2957)
  t388 = extract<39:32>(v2957)
  t389 = extract<31:24>(v2957)
  t390 = extract<23:16>(v2957)
  t391 = extract<15:8>(v2957)
  t392 = (v2991 - 0x8)
  t393 = (extract<31:0>(v2980) + zext<?>(v3000))
  t394 = extract<63:56>(v3028)
  t395 = extract<55:48>(v3028)
  t396 = extract<47:40>(v3028)
  t397 = extract<39:32>(v3028)
  t398 = extract<31:24>(v3028)
  t399 = extract<23:16>(v3028)
  t400 = extract<15:8>(v3028)
  t401 = extract<63:56>(v3041)
  t402 = extract<55:48>(v3041)
  t403 = extract<47:40>(v3041)
  t404 = extract<39:32>(v3041)
  t405 = extract<31:24>(v3041)
  t406 = extract<23:16>(v3041)
  t407 = extract<15:8>(v3041)
  t408 = extract<63:56>(v3067)
  t409 = extract<55:48>(v3067)
  t410 = extract<47:40>(v3067)
  t411 = extract<39:32>(v3067)
  t412 = extract<31:24>(v3067)
  t413 = extract<23:16>(v3067)
  t414 = extract<15:8>(v3067)
  t415 = extract<63:56>(v3080)
  t416 = extract<55:48>(v3080)
  t417 = extract<47:40>(v3080)
  t418 = extract<39:32>(v3080)
  t419 = extract<31:24>(v3080)
  t420 = extract<23:16>(v3080)
  t421 = extract<15:8>(v3080)
  t422 = extract<63:56>(v3095)
  t423 = extract<55:48>(v3095)
  t424 = extract<47:40>(v3095)
  t425 = extract<39:32>(v3095)
  t426 = extract<31:24>(v3095)
  t427 = extract<23:16>(v3095)
  t428 = extract<15:8>(v3095)
  t429 = extract<63:56>(v3121)
  t430 = extract<55:48>(v3121)
  t431 = extract<47:40>(v3121)
  t432 = extract<39:32>(v3121)
  t433 = extract<31:24>(v3121)
  t434 = extract<23:16>(v3121)
  t435 = extract<15:8>(v3121)
  t436 = extract<63:56>(v3147)
  t437 = extract<55:48>(v3147)
  t438 = extract<47:40>(v3147)
  t439 = extract<39:32>(v3147)
  t440 = extract<31:24>(v3147)
  t441 = extract<23:16>(v3147)
  t442 = extract<15:8>(v3147)
  t443 = extract<63:56>(v3093)
  t444 = extract<55:48>(v3093)
  t445 = extract<47:40>(v3093)
  t446 = extract<39:32>(v3093)
  t447 = extract<31:24>(v3093)
  t448 = extract<23:16>(v3093)
  t449 = extract<15:8>(v3093)
  t450 = extract<31:0>(v3093)
  t451 = extract<63:56>(v3202)
  t452 = extract<55:48>(v3202)
  t453 = extract<47:40>(v3202)
  t454 = extract<39:32>(v3202)
  t455 = extract<7:0>(v3093)
  t456 = -(v3227)
  t457 = (v3303 & 0x1fffff)
  t458 = extract<31:24>(v3314)
  t459 = extract<23:16>(v3314)
  t460 = extract<15:8>(v3314)
  t461 = extract<7:0>(v3314)
  t462 = (v3379 - v3370)
  t463 = (extract<31:0>(v3386) + zext<?>(v3395))
  t464 = extract<63:56>(v4067)
  t465 = extract<55:48>(v4067)
  t466 = extract<47:40>(v4067)
  t467 = extract<39:32>(v4067)
  t468 = extract<31:24>(v4067)
  t469 = extract<23:16>(v4067)
  t470 = extract<15:8>(v4067)
  t471 = extract<63:56>(v4611)
  t472 = extract<55:48>(v4611)
  t473 = extract<47:40>(v4611)
  t474 = extract<39:32>(v4611)
  t475 = extract<31:24>(v4611)
  t476 = extract<23:16>(v4611)
  t477 = extract<15:8>(v4611)
  t478 = extract<63:56>(v4649)
  t479 = extract<55:48>(v4649)
  t480 = extract<47:40>(v4649)
  t481 = extract<39:32>(v4649)
  t482 = extract<31:24>(v4649)
  t483 = extract<23:16>(v4649)
  t484 = extract<15:8>(v4649)
  t485 = extract<63:56>(v4729)
  t486 = extract<55:48>(v4729)
  t487 = extract<47:40>(v4729)
  t488 = extract<39:32>(v4729)
  t489 = extract<31:24>(v4729)
  t490 = extract<23:16>(v4729)
  t491 = extract<15:8>(v4729)
  t492 = extract<63:56>(v4024)
  t493 = extract<55:48>(v4024)
  t494 = extract<47:40>(v4024)
  t495 = extract<39:32>(v4024)
  t496 = extract<31:24>(v4024)
  t497 = extract<23:16>(v4024)
  t498 = extract<15:8>(v4024)
  t499 = (extract<31:0>(v4814) & 0x1)
  t500 = extract<63:56>(v4870)
  t501 = extract<55:48>(v4870)
  t502 = extract<47:40>(v4870)
  t503 = extract<39:32>(v4870)
  t504 = extract<31:24>(v4869)
  t505 = extract<23:16>(v4869)
  t506 = extract<15:8>(v4869)
  t507 = extract<63:56>(v4899)
  t508 = extract<55:48>(v4899)
  t509 = extract<47:40>(v4899)
  t510 = extract<39:32>(v4899)
  t511 = extract<31:24>(v4899)
  t512 = extract<23:16>(v4899)
  t513 = extract<15:8>(v4899)
  t514 = (extract<31:0>(v5725) & 0x1)
  t515 = extract<63:56>(v5792)
  t516 = extract<55:48>(v5792)
  t517 = extract<47:40>(v5792)
  t518 = extract<39:32>(v5792)
  t519 = extract<31:24>(v5792)
  t520 = extract<23:16>(v5792)
  t521 = extract<15:8>(v5792)
  t522 = extract<63:56>(v5882)
  t523 = extract<55:48>(v5882)
  t524 = extract<47:40>(v5882)
  t525 = extract<39:32>(v5882)
  t526 = extract<31:24>(v5882)
  t527 = extract<23:16>(v5882)
  t528 = extract<15:8>(v5882)
  t529 = extract<31:0>(v5946)
  t530 = (((v5963 == 0) ? 0x1 : 0x0) & 0x54)
  t531 = zext<?>(v5981)
  t532 = extract<63:56>(v5890)
  t533 = extract<55:48>(v5890)
  t534 = extract<47:40>(v5890)
  t535 = extract<39:32>(v5890)
  t536 = extract<31:24>(v5890)
  t537 = extract<23:16>(v5890)
  t538 = extract<15:8>(v5890)
  t539 = extract<63:56>(v6039)
  t540 = extract<55:48>(v6039)
  t541 = extract<47:40>(v6039)
  t542 = extract<39:32>(v6039)
  t543 = extract<31:24>(v6039)
  t544 = extract<23:16>(v6039)
  t545 = extract<15:8>(v6039)
  t546 = extract<63:56>(v6225)
  t547 = extract<55:48>(v6225)
  t548 = extract<47:40>(v6225)
  t549 = extract<39:32>(v6225)
  t550 = extract<31:24>(v6225)
  t551 = extract<23:16>(v6225)
  t552 = extract<15:8>(v6225)
  t553 = (0x54 & extract<31:0>(v6092))
  t554 = (0x54 & v6262)
  t555 = (v6279 & 0x1)
  t556 = (v6299 | v5773)
  t557 = (v6323 - 0x20)
  t558 = (extract<31:0>(v6356) + zext<?>(v6365))
  t559 = extract<63:56>(v6330)
  t560 = extract<55:48>(v6330)
  t561 = extract<47:40>(v6330)
  t562 = extract<39:32>(v6330)
  t563 = extract<31:24>(v6330)
  t564 = extract<23:16>(v6330)
  t565 = extract<15:8>(v6330)
  t566 = extract<63:56>(v6564)
  t567 = extract<55:48>(v6564)
  t568 = extract<47:40>(v6564)
  t569 = extract<39:32>(v6564)
  t570 = extract<31:24>(v6564)
  t571 = extract<23:16>(v6564)
  t572 = extract<15:8>(v6564)
  t573 = extract<63:56>(v6710)
  t574 = extract<55:48>(v6710)
  t575 = extract<47:40>(v6710)
  t576 = extract<39:32>(v6710)
  t577 = extract<31:24>(v6710)
  t578 = extract<23:16>(v6710)
  t579 = extract<15:8>(v6710)
  t580 = extract<63:56>(v6675)
  t581 = extract<55:48>(v6675)
  t582 = extract<47:40>(v6675)
  t583 = extract<39:32>(v6675)
  t584 = extract<31:24>(v6675)
  t585 = extract<23:16>(v6675)
  t586 = extract<15:8>(v6675)
  t587 = (v3201 >> 0x15)
  t588 = (v3227 >> 0x15)
  t589 = (v3314 - 0x1)
  t590 = -(v3314)
  t591 = extract<63:56>(v7127)
  t592 = extract<55:48>(v7127)
  t593 = extract<47:40>(v7127)
  t594 = extract<39:32>(v7127)
  t595 = extract<31:24>(v7127)
  t596 = extract<23:16>(v7127)
  t597 = extract<15:8>(v7127)
  t598 = (extract<31:0>(v7119) - extract<31:0>(v7092))
  t599 = (v7140 << 0x15)
  t600 = (v7149 >> 0x17)
  t601 = extract<63:56>(v7022)
  t602 = extract<55:48>(v7022)
  t603 = extract<47:40>(v7022)
  t604 = extract<39:32>(v7022)
  t605 = extract<31:24>(v7022)
  t606 = extract<23:16>(v7022)
  t607 = extract<15:8>(v7022)
  t608 = extract<63:56>(v7037)
  t609 = extract<55:48>(v7037)
  t610 = extract<47:40>(v7037)
  t611 = extract<39:32>(v7037)
  t612 = extract<31:24>(v7037)
  t613 = extract<23:16>(v7037)
  t614 = extract<15:8>(v7037)
  t615 = extract<63:56>(v7210)
  t616 = extract<55:48>(v7210)
  t617 = extract<47:40>(v7210)
  t618 = extract<39:32>(v7210)
  t619 = extract<31:24>(v7210)
  t620 = extract<23:16>(v7210)
  t621 = extract<15:8>(v7210)
  t622 = extract<63:56>(v7291)
  t623 = extract<55:48>(v7291)
  t624 = extract<47:40>(v7291)
  t625 = extract<39:32>(v7291)
  t626 = extract<31:24>(v7291)
  t627 = extract<23:16>(v7291)
  t628 = extract<15:8>(v7291)
  t629 = extract<63:56>(v7320)
  t630 = extract<55:48>(v7320)
  t631 = extract<47:40>(v7320)
  t632 = extract<39:32>(v7320)
  t633 = extract<31:24>(v7320)
  t634 = extract<23:16>(v7320)
  t635 = extract<15:8>(v7320)
  t636 = extract<63:56>(v7597)
  t637 = extract<55:48>(v7597)
  t638 = extract<47:40>(v7597)
  t639 = extract<39:32>(v7597)
  t640 = extract<31:24>(v7597)
  t641 = extract<23:16>(v7597)
  t642 = extract<15:8>(v7597)
  t643 = extract<63:56>(v7601)
  t644 = extract<55:48>(v7601)
  t645 = extract<47:40>(v7601)
  t646 = extract<39:32>(v7601)
  t647 = extract<31:24>(v7601)
  t648 = extract<23:16>(v7601)
  t649 = extract<15:8>(v7601)
  t650 = extract<63:56>(v7621)
  t651 = extract<55:48>(v7621)
  t652 = extract<47:40>(v7621)
  t653 = extract<39:32>(v7621)
  t654 = extract<31:24>(v7621)
  t655 = extract<23:16>(v7621)
  t656 = extract<15:8>(v7621)
  t657 = extract<63:56>(v7617)
  t658 = extract<55:48>(v7617)
  t659 = extract<47:40>(v7617)
  t660 = extract<39:32>(v7617)
  t661 = extract<31:24>(v7617)
  t662 = extract<23:16>(v7617)
  t663 = extract<15:8>(v7617)
  t664 = extract<63:56>(v7575)
  t665 = extract<55:48>(v7575)
  t666 = extract<47:40>(v7575)
  t667 = extract<39:32>(v7575)
  t668 = extract<31:24>(v7575)
  t669 = extract<23:16>(v7575)
  t670 = extract<15:8>(v7575)
  t671 = extract<63:56>(v7631)
  t672 = extract<55:48>(v7631)
  t673 = extract<47:40>(v7631)
  t674 = extract<39:32>(v7631)
  t675 = extract<31:24>(v7631)
  t676 = extract<23:16>(v7631)
  t677 = extract<15:8>(v7631)
  t678 = extract<63:56>(v7609)
  t679 = extract<55:48>(v7609)
  t680 = extract<47:40>(v7609)
  t681 = extract<39:32>(v7609)
  t682 = extract<31:24>(v7609)
  t683 = extract<23:16>(v7609)
  t684 = extract<15:8>(v7609)
  t685 = extract<63:56>(v7757)
  t686 = extract<55:48>(v7757)
  t687 = extract<47:40>(v7757)
  t688 = extract<39:32>(v7757)
  t689 = extract<31:24>(v7757)
  t690 = extract<23:16>(v7757)
  t691 = extract<15:8>(v7757)
  t692 = extract<63:56>(v7759)
  t693 = extract<55:48>(v7759)
  t694 = extract<47:40>(v7759)
  t695 = extract<39:32>(v7759)
  t696 = extract<31:24>(v7759)
  t697 = extract<23:16>(v7759)
  t698 = extract<15:8>(v7759)
  t699 = extract<31:0>(v7899)
  t700 = -(v7881)
  t701 = extract<63:56>(v7881)
  t702 = extract<55:48>(v7881)
  t703 = extract<47:40>(v7881)
  t704 = extract<39:32>(v7881)
  t705 = extract<31:24>(v7881)
  t706 = extract<23:16>(v7881)
  t707 = extract<15:8>(v7881)
  t708 = -(v7946)
  t709 = extract<63:56>(v7603)
  t710 = extract<55:48>(v7603)
  t711 = extract<47:40>(v7603)
  t712 = extract<39:32>(v7603)
  t713 = extract<31:24>(v7603)
  t714 = extract<23:16>(v7603)
  t715 = extract<15:8>(v7603)
  t716 = extract<7:0>(v8027)
  t717 = (0x2 * extract<7:0>(v8027))
  t718 = (0x3 * extract<7:0>(v8027))
  t719 = (0x4 * extract<7:0>(v8027))
  t720 = (0x5 * extract<7:0>(v8027))
  t721 = (0x6 * extract<7:0>(v8027))
  t722 = (0x7 * extract<7:0>(v8027))
  t723 = (0x8 * extract<7:0>(v8027))
  t724 = (0x9 * extract<7:0>(v8027))
  t725 = (0xa * extract<7:0>(v8027))
  t726 = (0xb * extract<7:0>(v8027))
  t727 = (0xc * extract<7:0>(v8027))
  t728 = (0xd * extract<7:0>(v8027))
  t729 = (0xe * extract<7:0>(v8027))
  t730 = (0xf * extract<7:0>(v8027))
  t731 = (0x10 * extract<7:0>(v8027))
  t732 = (0x11 * extract<7:0>(v8027))
  t733 = (0x12 * extract<7:0>(v8027))
  t734 = (0x13 * extract<7:0>(v8027))
  t735 = (0x14 * extract<7:0>(v8027))
  t736 = (0x15 * extract<7:0>(v8027))
  t737 = (0x16 * extract<7:0>(v8027))
  t738 = (0x17 * extract<7:0>(v8027))
  t739 = (0x18 * extract<7:0>(v8027))
  t740 = (0x19 * extract<7:0>(v8027))
  t741 = (0x1a * extract<7:0>(v8027))
  t742 = (0x1b * extract<7:0>(v8027))
  t743 = (0x1c * extract<7:0>(v8027))
  t744 = (0x1d * extract<7:0>(v8027))
  t745 = (0x1e * extract<7:0>(v8027))
  t746 = (0x1f * extract<7:0>(v8027))
  t747 = (0x20 * extract<7:0>(v8027))
  t748 = (0x21 * extract<7:0>(v8027))
  t749 = (0x22 * extract<7:0>(v8027))
  t750 = (0x23 * extract<7:0>(v8027))
  t751 = (0x24 * extract<7:0>(v8027))
  t752 = (0x25 * extract<7:0>(v8027))
  t753 = (0x26 * extract<7:0>(v8027))
  t754 = (0x27 * extract<7:0>(v8027))
  t755 = (0x28 * extract<7:0>(v8027))
  t756 = (0x29 * extract<7:0>(v8027))
  t757 = (0x2a * extract<7:0>(v8027))
  t758 = (0x2b * extract<7:0>(v8027))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18011eb00: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18133964b: mov rbp, rsp
    rbp = v2770;

    // 0x181339655: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18133965d: mov r10, r12
    r10 = v2673;

    // 0x181339660: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1813396c6: mov rdx, rdi
    rdx = v2872;

    // 0x1813396d9: imul r9, rcx
    r9 = v2886;

    // 0x1813396fa: mov rsi, r10
    rsi = v2794;

    // 0x181339704: mov rdx, qword ptr [r10 + 0x80]
    rdx = v2049;

    // 0x18133970b: add rdx, rax
    rdx = t1;

    // 0x181339715: mov r10, qword ptr [r10 + 0xb8]
    r10 = v2054;

    // 0x18133971c: mov r11, r10
    r11 = v2976;

    // 0x18133971f: shr r11, 0x28
    r11 = t2;

    // 0x181339723: lea r14, [r10 + 8]
    r14 = t3;

    // 0x181339731: and r14, rax
    r14 = t4;

    // 0x181339738: adc r11d, 0
    r11 = t5;

    // 0x18133973c: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x181339743: mov rax, qword ptr [rsi + 8]
    rax = v2059;

    // 0x18133974b: mov rax, qword ptr [rsi + 0x38]
    rax = v2050;

    // 0x181339756: mov rax, qword ptr [rsi + 0x50]
    rax = v2234;

    // 0x181339761: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x18133976c: mov rax, qword ptr [rsi + 0xa0]
    rax = v2055;

    // 0x18133977a: mov rbx, qword ptr [rsi + 0xc8]
    rbx = v2051;

    // 0x181339781: mov rax, qword ptr [rsi + 0xf0]
    rax = v2247;

    // 0x18133979d: mov rdx, qword ptr [rsi + 0x120]
    rdx = v2058;

    // 0x1813397ab: mov rax, qword ptr [rsi + 0x170]
    rax = v2411;

    // 0x1813397b9: mov rax, qword ptr [rsi + 0x178]
    rax = v2057;

    // 0x1813397d2: shl r11, 0x28
    r11 = t6;

    // 0x1813397d6: or r11, r14
    r11 = t7;

    // 0x1813397d9: mov rsi, r15
    rsi = v2870;

    // 0x1813397dc: sub rsi, r11
    rsi = t8;

    // 0x1813397df: imul rsi, rcx
    rsi = v3189;

    // 0x1813397e3: mov eax, dword ptr [rsi + r11]
    rax = t9;

    // 0x1813397ee: sub r15, r10
    r15 = t10;

    // 0x1813397f1: imul r15, rcx
    r15 = v3215;

    // 0x1813397f5: mov esi, dword ptr [r15 + r10]
    rsi = t11;

    // 0x181339816: imul rdi, rcx
    rdi = v3250;

    // 0x181339824: mov r11, r8
    r11 = v3273;

    // 0x181339831: mov r8d, esi
    r8 = t11;

    // 0x181339834: neg r8d
    r8 = t12;

    // 0x18133983d: and r8d, r9d
    r8 = t13;

    // 0x181339844: mov r10d, eax
    r10 = t9;

    // 0x181339852: mov r9, rbx
    r9 = v3093;

    // 0x181339859: mov rsi, rbx
    rsi = v3093;

    // 0x181339866: and rsi, r15
    rsi = t14;

    // 0x181339869: lea r8, [rbx + 8]
    r8 = t15;

    // 0x18133986d: and r8, r15
    r8 = t16;

    // 0x181339870: shr r9, 0x28
    r9 = t17;

    // 0x181339877: adc r9d, 0
    r9 = t18;

    // 0x18133987b: shl r9, 0x28
    r9 = t19;

    // 0x18133987f: or r9, r8
    r9 = t20;

    // 0x18133988f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3147;

    // 0x181339893: add rsi, rbx
    rsi = t21;

    // 0x181339896: sub rsi, r9
    rsi = t22;

    // 0x1813398a3: add r8, rsi
    r8 = t23;

    // 0x1813398a6: imul r8, rcx
    r8 = v3453;

    // 0x1813398aa: mov r15, rcx
    r15 = v2855;

    // 0x1813398e2: mov rdi, rdx
    rdi = v3121;

    // 0x1813398e5: sub rdi, r9
    rdi = t24;

    // 0x1813398e8: add rsi, rdi
    rsi = t25;

    // 0x1813398eb: sub rsi, r8
    rsi = t26;

    // 0x1813398f8: add r10, rsi
    r10 = t27;

    // 0x1813398fb: add r9, r8
    r9 = t28;

    // 0x1813398fe: imul r10, rax
    r10 = v3542;

    // 0x181339902: mov rdx, rax
    rdx = v3498;

    // 0x181339905: add r9, r10
    r9 = t29;

    // 0x18133992b: mov rcx, rax
    rcx = v3603;

    // 0x181339942: add rdi, rax
    rdi = t30;

    // 0x181339945: sub rdi, r8
    rdi = t31;

    // 0x181339948: sub rdi, r10
    rdi = t32;

    // 0x181339955: add rsi, rdi
    rsi = t33;

    // 0x181339958: imul rsi, rcx
    rsi = v3653;

    // 0x181339960: mov rax, qword ptr [rbp - 0x20]
    rax = v2792;

    // 0x18133999d: mov rdi, rax
    rdi = v3671;

    // 0x1813399a6: imul rsi, r15
    rsi = v3724;

    // 0x1813399da: mov rax, rdx
    rax = v3562;

    // 0x1813399e1: imul r10, rdx
    r10 = v3763;

    // 0x181339a05: imul rdi, rcx
    rdi = v3823;

    // 0x181339a26: mov rdx, rbx
    rdx = v3433;

    // 0x181339a29: add rdi, rbx
    rdi = t34;

    // 0x181339a2c: sub rdx, rsi
    rdx = t35;

    // 0x181339a39: add r9, rdx
    r9 = t36;

    // 0x181339a3c: imul r9, r15
    r9 = v3916;

    // 0x181339a40: add r9, rsi
    r9 = t37;

    // 0x181339a50: sub rdx, r9
    rdx = t38;

    // 0x181339a5d: add rsi, rdx
    rsi = t39;

    // 0x181339a60: imul rsi, rax
    rsi = v3955;

    // 0x181339a71: sub rdx, r9
    rdx = t40;

    // 0x181339a74: sub rdx, rsi
    rdx = t41;

    // 0x181339a81: add r10, rdx
    r10 = t42;

    // 0x181339a84: add rsi, r9
    rsi = t43;

    // 0x181339a91: add r14, rsi
    r14 = t44;

    // 0x181339a94: imul r10, rcx
    r10 = v3994;

    // 0x181339a98: add r14, r10
    r14 = t45;

    // 0x181339aa2: sub rcx, rdi
    rcx = t46;

    // 0x181339aaf: add rsi, rcx
    rsi = t47;

    // 0x181339ab2: mov cl, byte ptr [rbp - 1]
    rcx = t48;

    // 0x181339ab5: or cl, al
    rcx = t49;

    // 0x181339aba: imul rax, rsi
    rax = v4044;

    // 0x181339abe: add rax, rdi
    rax = t50;

    // 0x181339acf: mov rdi, r11
    rdi = v3665;

    // 0x181339ad2: xor rdi, rsi
    rdi = v4086;

    // 0x181339ad9: mov rcx, rdi
    rcx = v4097;

    // 0x181339ae0: mov r9, rdi
    r9 = v4097;

    // 0x181339af7: mov rdi, r11
    rdi = v3665;

    // 0x181339afa: mov rdx, r11
    rdx = v3665;

    // 0x181339afd: xor rdi, r10
    rdi = v4133;

    // 0x181339b04: mov rcx, rdi
    rcx = v4146;

    // 0x181339b0b: mov rax, rdi
    rax = v4146;

    // 0x181339b2d: xor r11, rdi
    r11 = v4197;

    // 0x181339b34: mov rcx, r11
    rcx = v4206;

    // 0x181339b3b: mov r10, r11
    r10 = v4206;

    // 0x181339b73: mov r10, rdx
    r10 = v4137;

    // 0x181339b7a: xor r10, r9
    r10 = v4272;

    // 0x181339b81: mov rcx, r10
    rcx = v4294;

    // 0x181339b88: mov r11, r10
    r11 = v4294;

    // 0x181339bbd: mov r10, rdx
    r10 = v4137;

    // 0x181339bc0: xor r10, rdi
    r10 = v4366;

    // 0x181339bc7: mov rcx, r10
    rcx = v4377;

    // 0x181339bce: mov r11, r10
    r11 = v4377;

    // 0x181339bfa: mov rdx, rax
    rdx = v4438;

    // 0x181339c0b: mov r13, qword ptr [rbp - 0x68]
    r13 = v3028;

    // 0x181339c0f: mov rax, r13
    rax = v4460;

    // 0x181339c12: xor rax, r10
    rax = t51;

    // 0x181339c15: imul rax, r10
    rax = t52;

    // 0x181339c19: mov rcx, rax
    rcx = v4471;

    // 0x181339c1c: shr rcx, 0x3c
    rcx = t53;

    // 0x181339c20: mov r9, rax
    r9 = v4471;

    // 0x181339c23: shr r9, 0x20
    r9 = t54;

    // 0x181339c27: shr r9, cl
    r9 = t55;

    // 0x181339c2a: xor r9, rax
    r9 = t56;

    // 0x181339c37: mov r11, r13
    r11 = v4460;

    // 0x181339c3a: xor r11, rax
    r11 = t57;

    // 0x181339c3d: imul r11, rax
    r11 = t58;

    // 0x181339c41: mov rcx, r11
    rcx = v4518;

    // 0x181339c44: shr rcx, 0x3c
    rcx = t59;

    // 0x181339c48: mov rdi, r11
    rdi = v4518;

    // 0x181339c4b: shr rdi, 0x20
    rdi = t60;

    // 0x181339c4f: shr rdi, cl
    rdi = t61;

    // 0x181339c52: imul r9, r10
    r9 = t62;

    // 0x181339c56: xor rdi, r11
    rdi = t63;

    // 0x181339c59: imul rdi, rax
    rdi = t64;

    // 0x181339c5d: xor r9, rdi
    r9 = t65;

    // 0x181339c6a: mov r10, r13
    r10 = v4460;

    // 0x181339c6d: xor r10, rax
    r10 = t66;

    // 0x181339c70: imul r10, rax
    r10 = t67;

    // 0x181339c74: mov rcx, r10
    rcx = v4580;

    // 0x181339c77: shr rcx, 0x3c
    rcx = t68;

    // 0x181339c7b: mov r11, r10
    r11 = v4580;

    // 0x181339c7e: shr r11, 0x20
    r11 = t69;

    // 0x181339c82: shr r11, cl
    r11 = t70;

    // 0x181339c8f: xor rbx, r9
    rbx = t71;

    // 0x181339c99: xor r11, r10
    r11 = t72;

    // 0x181339c9c: imul r11, rax
    r11 = t73;

    // 0x181339ca0: xor r11, rdi
    r11 = t74;

    // 0x181339cad: xor rax, r11
    rax = t75;

    // 0x181339cb0: mov r11, rax
    r11 = v4649;

    // 0x181339cc4: mov r9, r13
    r9 = v4460;

    // 0x181339cc7: xor r9, rax
    r9 = t76;

    // 0x181339cca: imul r9, rax
    r9 = t77;

    // 0x181339cce: mov rcx, r9
    rcx = v4680;

    // 0x181339cd1: shr rcx, 0x3c
    rcx = t78;

    // 0x181339cd5: mov r10, r9
    r10 = v4680;

    // 0x181339cd8: shr r10, 0x20
    r10 = t79;

    // 0x181339cdc: shr r10, cl
    r10 = t80;

    // 0x181339cdf: xor r10, r9
    r10 = t81;

    // 0x181339ce2: imul r10, rax
    r10 = t82;

    // 0x181339ce6: xor r10, rdi
    r10 = t83;

    // 0x181339cf3: xor rax, r10
    rax = t84;

    // 0x181339cf6: mov r10, rax
    r10 = v4729;

    // 0x181339d07: mov rdx, r15
    rdx = v3465;

    // 0x181339d1a: sub r9, rsi
    r9 = v4775;

    // 0x181339d1d: imul r9, rax
    r9 = v4777;

    // 0x181339d21: mov rax, r11
    rax = v4656;

    // 0x181339d24: or rax, rbx
    rax = t85;

    // 0x181339d29: or rax, r10
    rax = t86;

    // 0x181339d2c: sete cl
    rcx = t87;

    // 0x181339d2f: mov r11, rcx
    r11 = v4812;

    // 0x181339d3c: mov r10, r13
    r10 = v4460;

    // 0x181339d3f: xor r10, rax
    r10 = t88;

    // 0x181339d42: imul r10, rax
    r10 = t89;

    // 0x181339d46: mov rcx, r10
    rcx = v4827;

    // 0x181339d49: shr rcx, 0x3c
    rcx = t90;

    // 0x181339d4d: mov rbx, r10
    rbx = v4827;

    // 0x181339d50: shr rbx, 0x20
    rbx = t91;

    // 0x181339d54: shr rbx, cl
    rbx = t92;

    // 0x181339d65: and r11d, edx
    r11 = t93;

    // 0x181339d6c: xor rbx, r10
    rbx = t94;

    // 0x181339d6f: imul rbx, rax
    rbx = t95;

    // 0x181339d73: xor rbx, rdi
    rbx = t96;

    // 0x181339d7d: add r9, rsi
    r9 = v4785;

    // 0x181339d80: mov rax, rbx
    rax = v4899;

    // 0x181339d83: sub rax, r9
    rax = t97;

    // 0x181339d90: add r15, rax
    r15 = t98;

    // 0x181339d93: imul r15, r11
    r15 = t99;

    // 0x181339d97: add r15, r9
    r15 = t100;

    // 0x181339da4: mov r8, qword ptr [rbp - 0x60]
    r8 = v4137;

    // 0x181339da8: mov rsi, r8
    rsi = v4959;

    // 0x181339dab: xor rsi, rdx
    rsi = v4957;

    // 0x181339db2: mov rcx, rsi
    rcx = v4970;

    // 0x181339db9: mov rax, rsi
    rax = v4970;

    // 0x181339dcd: mov r9, r8
    r9 = v4959;

    // 0x181339dd0: xor r9, rdi
    r9 = v4999;

    // 0x181339dd7: mov rcx, r9
    rcx = v5010;

    // 0x181339dde: mov r10, r9
    r10 = v5010;

    // 0x181339e10: mov rdi, r8
    rdi = v4959;

    // 0x181339e13: mov rbx, r8
    rbx = v4959;

    // 0x181339e16: xor rdi, rsi
    rdi = v5077;

    // 0x181339e1d: mov rcx, rdi
    rcx = v5090;

    // 0x181339e24: mov r9, rdi
    r9 = v5090;

    // 0x181339e48: mov r8, r12
    r8 = v2796;

    // 0x181339e4b: mov r11, qword ptr [rbp - 0x10]
    r11 = v3562;

    // 0x181339e5c: sub r10, r15
    r10 = t101;

    // 0x181339e67: imul r10, rsi
    r10 = v5161;

    // 0x181339e7c: mov rdi, rbx
    rdi = v5081;

    // 0x181339e7f: xor rdi, rdx
    rdi = v5195;

    // 0x181339e86: mov rcx, rdi
    rcx = v5206;

    // 0x181339e8d: mov r9, rdi
    r9 = v5206;

    // 0x181339eb6: mov r11, rdx
    r11 = v5277;

    // 0x181339ec3: mov r9, rbx
    r9 = v5081;

    // 0x181339ec6: xor r9, rdi
    r9 = v5281;

    // 0x181339ecd: mov rcx, r9
    rcx = v5292;

    // 0x181339ed4: mov rdx, r9
    rdx = v5292;

    // 0x181339ee5: mov rbx, r11
    rbx = v5323;

    // 0x181339ef6: sub rdx, r15
    rdx = t102;

    // 0x181339ef9: sub rdx, r10
    rdx = t103;

    // 0x181339f06: mov r9, r13
    r9 = v4460;

    // 0x181339f09: xor r9, rax
    r9 = t104;

    // 0x181339f0c: imul r9, rax
    r9 = t105;

    // 0x181339f10: mov rcx, r9
    rcx = v5388;

    // 0x181339f13: shr rcx, 0x3c
    rcx = t106;

    // 0x181339f17: mov rsi, r9
    rsi = v5388;

    // 0x181339f1a: shr rsi, 0x20
    rsi = t107;

    // 0x181339f1e: shr rsi, cl
    rsi = t108;

    // 0x181339f2b: add rdi, rdx
    rdi = t109;

    // 0x181339f2e: xor rsi, r9
    rsi = t110;

    // 0x181339f31: imul rsi, rax
    rsi = t111;

    // 0x181339f3f: mov r9, r13
    r9 = v4460;

    // 0x181339f42: xor r9, rax
    r9 = t112;

    // 0x181339f45: imul r9, rax
    r9 = t113;

    // 0x181339f49: mov rcx, r9
    rcx = v5449;

    // 0x181339f4c: shr rcx, 0x3c
    rcx = t114;

    // 0x181339f50: mov rdx, r9
    rdx = v5449;

    // 0x181339f53: shr rdx, 0x20
    rdx = t115;

    // 0x181339f57: shr rdx, cl
    rdx = t116;

    // 0x181339f5a: xor rdx, r9
    rdx = t117;

    // 0x181339f5d: imul rdx, rax
    rdx = t118;

    // 0x181339f61: xor rsi, rdx
    rsi = t119;

    // 0x181339f6e: xor rax, rsi
    rax = t120;

    // 0x181339f7b: mov r11, r13
    r11 = v4460;

    // 0x181339f7e: xor r11, r9
    r11 = t121;

    // 0x181339f81: imul r11, r9
    r11 = t122;

    // 0x181339f85: mov rcx, r11
    rcx = v5516;

    // 0x181339f88: shr rcx, 0x3c
    rcx = t123;

    // 0x181339f8c: mov rsi, r11
    rsi = v5516;

    // 0x181339f8f: shr rsi, 0x20
    rsi = t124;

    // 0x181339f93: shr rsi, cl
    rsi = t125;

    // 0x181339f96: xor rsi, r11
    rsi = t126;

    // 0x181339f99: imul rsi, r9
    rsi = t127;

    // 0x181339f9d: xor rsi, rdx
    rsi = t128;

    // 0x181339faa: mov r11, r13
    r11 = v4460;

    // 0x181339fad: xor r11, r9
    r11 = t129;

    // 0x181339fb0: imul r11, r9
    r11 = t130;

    // 0x181339fb4: mov rcx, r11
    rcx = v5574;

    // 0x181339fb7: shr rcx, 0x3c
    rcx = t131;

    // 0x181339fbb: mov r14, r11
    r14 = v5574;

    // 0x181339fbe: shr r14, 0x20
    r14 = t132;

    // 0x181339fc2: shr r14, cl
    r14 = t133;

    // 0x181339fcf: xor rcx, rsi
    rcx = t134;

    // 0x181339fd2: or rcx, rax
    rcx = t135;

    // 0x181339fd5: xor r14, r11
    r14 = t136;

    // 0x181339fd8: imul r14, r9
    r14 = t137;

    // 0x181339fdc: xor r14, rdx
    r14 = t138;

    // 0x181339fe9: xor r9, r14
    r9 = t139;

    // 0x181339ff0: mov r12, qword ptr [rbp - 0x28]
    r12 = v3605;

    // 0x181339ff7: mov rbx, r8
    rbx = v5148;

    // 0x18133a004: lea rsi, [r10 + rdi]
    rsi = v5182;

    // 0x18133a008: add rsi, r15
    rsi = t140;

    // 0x18133a015: sub r8, rsi
    r8 = t141;

    // 0x18133a020: imul r8, rax
    r8 = v5686;

    // 0x18133a027: or r9, rcx
    r9 = t142;

    // 0x18133a02a: sete r14b
    r14 = t143;

    // 0x18133a038: mov r9, r13
    r9 = v4460;

    // 0x18133a03b: xor r9, r11
    r9 = t144;

    // 0x18133a03e: imul r9, r11
    r9 = t145;

    // 0x18133a042: mov rcx, r9
    rcx = v5738;

    // 0x18133a045: shr rcx, 0x3c
    rcx = t146;

    // 0x18133a049: mov rax, r9
    rax = v5738;

    // 0x18133a04c: shr rax, 0x20
    rax = t147;

    // 0x18133a050: shr rax, cl
    rax = t148;

    // 0x18133a05d: mov r13, qword ptr [rbp - 0x30]
    r13 = v4067;

    // 0x18133a061: mov rcx, qword ptr [rcx + r13]
    rcx = t149;

    // 0x18133a065: and r14d, r12d
    r14 = t150;

    // 0x18133a068: xor rax, r9
    rax = t151;

    // 0x18133a06b: imul rax, r11
    rax = t152;

    // 0x18133a06f: xor rax, rdx
    rax = t153;

    // 0x18133a076: sub rax, r15
    rax = t154;

    // 0x18133a079: sub rax, r10
    rax = t155;

    // 0x18133a07c: sub rax, rdi
    rax = v5818;

    // 0x18133a07f: sub rax, r8
    rax = t156;

    // 0x18133a08c: add rdi, rax
    rdi = t157;

    // 0x18133a08f: add rsi, qword ptr [rbp - 0x80]
    rsi = t158;

    // 0x18133a093: add rsi, r8
    rsi = t159;

    // 0x18133a0a0: add rdx, rsi
    rdx = t160;

    // 0x18133a0a3: imul rdi, r14
    rdi = t161;

    // 0x18133a0a7: add rdx, rdi
    rdx = t162;

    // 0x18133a0aa: mov r9, rdx
    r9 = v5882;

    // 0x18133a0b1: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4729;

    // 0x18133a0b8: or rdi, qword ptr [rbp - 0x98]
    rdi = t163;

    // 0x18133a0bf: mov r13, qword ptr [rbp - 0x68]
    r13 = v3028;

    // 0x18133a0c3: mov rsi, r13
    rsi = v5912;

    // 0x18133a0c6: sub rsi, rcx
    rsi = t164;

    // 0x18133a0c9: mov r15, qword ptr [rbp - 0x10]
    r15 = v5694;

    // 0x18133a0cd: mov r10, r15
    r10 = v5924;

    // 0x18133a0d0: mov r11, qword ptr [rbp - 0x58]
    r11 = v5169;

    // 0x18133a0dc: mov r8b, byte ptr [rbp - 1]
    r8 = t165;

    // 0x18133a0e0: mov ebx, r8d
    rbx = t166;

    // 0x18133a0e3: or bl, dl
    rbx = t167;

    // 0x18133a0e5: or rdi, qword ptr [rbp - 0xa0]
    rdi = t168;

    // 0x18133a0ec: setne dil
    rdi = t169;

    // 0x18133a0f0: or dil, r8b
    rdi = t169;

    // 0x18133a0f3: and dil, bl
    rdi = t170;

    // 0x18133a0f6: movzx edi, dil
    rdi = t171;

    // 0x18133a0fa: or rdi, r10
    rdi = t172;

    // 0x18133a0fd: mov rax, qword ptr [rbp - 0x50]
    rax = v5323;

    // 0x18133a101: or rdi, rax
    rdi = v5985;

    // 0x18133a104: imul rdi, rsi
    rdi = t173;

    // 0x18133a112: imul rsi, r13
    rsi = t174;

    // 0x18133a116: sub rsi, rcx
    rsi = t175;

    // 0x18133a119: add rcx, rdi
    rcx = t176;

    // 0x18133a11c: sub rsi, rdi
    rsi = t177;

    // 0x18133a11f: imul rsi, r14
    rsi = t178;

    // 0x18133a123: add rsi, rcx
    rsi = t179;

    // 0x18133a126: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2794;

    // 0x18133a136: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3093;

    // 0x18133a13a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3041;

    // 0x18133a141: sub r8, rdi
    r8 = t180;

    // 0x18133a144: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4870;

    // 0x18133a148: or rcx, qword ptr [rbp - 0x18]
    rcx = t181;

    // 0x18133a14c: or rcx, qword ptr [rbp - 0x70]
    rcx = v6085;

    // 0x18133a150: mov rsi, rcx
    rsi = v6092;

    // 0x18133a153: imul rsi, r8
    rsi = t182;

    // 0x18133a157: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3121;

    // 0x18133a15e: sub r9, rdi
    r9 = t183;

    // 0x18133a161: sub r9, rsi
    r9 = t184;

    // 0x18133a164: sub r8, rsi
    r8 = t185;

    // 0x18133a167: add rsi, rdi
    rsi = t186;

    // 0x18133a16a: mov rdi, r9
    rdi = v6115;

    // 0x18133a16d: imul rdi, r11
    rdi = v6139;

    // 0x18133a171: add rsi, rdi
    rsi = t187;

    // 0x18133a174: sub r8, rdi
    r8 = t188;

    // 0x18133a177: sub r9, rdi
    r9 = t189;

    // 0x18133a17a: mov rdi, r8
    rdi = v6153;

    // 0x18133a181: add rsi, rdi
    rsi = v6145;

    // 0x18133a184: sub r9, rdi
    r9 = v6161;

    // 0x18133a187: sub r8, rdi
    r8 = v6153;

    // 0x18133a18a: imul r9, r15
    r9 = v6183;

    // 0x18133a18e: add rsi, r9
    rsi = t190;

    // 0x18133a191: mov rdi, r8
    rdi = v6191;

    // 0x18133a194: sub rdi, r9
    rdi = t191;

    // 0x18133a197: imul rdi, r14
    rdi = t192;

    // 0x18133a19b: add rdi, rsi
    rdi = t193;

    // 0x18133a1a3: mov bl, byte ptr [rbp - 2]
    rbx = t194;

    // 0x18133a1a6: or bl, dl
    rbx = t167;

    // 0x18133a1ae: and edx, ecx
    rdx = t195;

    // 0x18133a1b0: or edx, eax
    rdx = t195;

    // 0x18133a1b5: and esi, edx
    rsi = t196;

    // 0x18133a1b7: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3067;

    // 0x18133a1be: mov r15, qword ptr [rbp - 0x60]
    r15 = v4137;

    // 0x18133a1c2: sub rdx, r15
    rdx = v6287;

    // 0x18133a1c5: and esi, 1
    rsi = t197;

    // 0x18133a1c8: or esi, r14d
    rsi = t198;

    // 0x18133a1cb: imul rsi, rdx
    rsi = t199;

    // 0x18133a1cf: lea rdi, [r13 + 0x20]
    rdi = t200;

    // 0x18133a1dd: and rdx, rdi
    rdx = t201;

    // 0x18133a1e0: add rsi, r15
    rsi = v6315;

    // 0x18133a1e3: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2957;

    // 0x18133a1f4: add r9, rbx
    r9 = t202;

    // 0x18133a1f7: mov rdi, rcx
    rdi = v6092;

    // 0x18133a1fa: imul rdi, r9
    rdi = t203;

    // 0x18133a1fe: shr r13, 0x25
    r13 = t204;

    // 0x18133a206: adc r13d, 0
    r13 = t205;

    // 0x18133a20f: shl r13, 0x25
    r13 = t206;

    // 0x18133a213: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2923;

    // 0x18133a21a: add rdx, rsi
    rdx = t207;

    // 0x18133a21d: add rdx, r13
    rdx = t208;

    // 0x18133a220: sub rdx, rdi
    rdx = t209;

    // 0x18133a223: add rdx, rbx
    rdx = t210;

    // 0x18133a226: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3108;

    // 0x18133a22d: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3609;

    // 0x18133a23a: imul rdx, r11
    rdx = v6424;

    // 0x18133a23e: sub rbx, rdi
    rbx = t211;

    // 0x18133a241: lea rsi, [rdi + rdx]
    rsi = t212;

    // 0x18133a245: sub rbx, rdx
    rbx = t213;

    // 0x18133a248: mov rdi, r9
    rdi = v6342;

    // 0x18133a24b: sub rdi, rsi
    rdi = t214;

    // 0x18133a24e: mov rdx, rdi
    rdx = v6476;

    // 0x18133a251: mov r9, rdi
    r9 = v6476;

    // 0x18133a254: mov r11, rax
    r11 = v5992;

    // 0x18133a25b: sub rbx, rdx
    rbx = v6466;

    // 0x18133a268: add rdi, rbx
    rdi = t215;

    // 0x18133a26b: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3273;

    // 0x18133a272: add rbx, rsi
    rbx = t216;

    // 0x18133a275: sub r9, rdx
    r9 = v6486;

    // 0x18133a278: add rbx, rdx
    rbx = v6514;

    // 0x18133a27b: mov rax, qword ptr [rbp - 0x10]
    rax = v5694;

    // 0x18133a27f: imul rdi, rax
    rdi = v6504;

    // 0x18133a283: sub r9, rdi
    r9 = t217;

    // 0x18133a286: add rbx, rdi
    rbx = t218;

    // 0x18133a289: imul r9, r14
    r9 = t219;

    // 0x18133a28d: add rbx, r9
    rbx = t220;

    // 0x18133a2a6: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3080;

    // 0x18133a2ad: sub rdx, rsi
    rdx = t221;

    // 0x18133a2b0: mov r9, qword ptr [rbp - 0x18]
    r9 = v4757;

    // 0x18133a2b4: imul rdx, r9
    rdx = v6591;

    // 0x18133a2b8: sub r15, rsi
    r15 = t221;

    // 0x18133a2bb: sub r15, rdx
    r15 = t222;

    // 0x18133a2be: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4870;

    // 0x18133a2c2: imul r15, rbx
    r15 = t223;

    // 0x18133a2c6: add r15, rdx
    r15 = t224;

    // 0x18133a2c9: add rsi, r15
    rsi = t225;

    // 0x18133a2cc: mov rdi, rsi
    rdi = v6635;

    // 0x18133a2cf: mov rdx, r11
    rdx = v6488;

    // 0x18133a2d2: or rdx, r14
    rdx = v5774;

    // 0x18133a2d5: mov rsi, rdx
    rsi = v6647;

    // 0x18133a2d8: or rsi, r10
    rsi = t226;

    // 0x18133a2db: neg r15
    r15 = t227;

    // 0x18133a2de: imul r15, rsi
    r15 = t228;

    // 0x18133a2e2: add r15, rdi
    r15 = t229;

    // 0x18133a2e8: or r10, rbx
    r10 = t230;

    // 0x18133a2eb: or r10, rdx
    r10 = t231;

    // 0x18133a2ee: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3671;

    // 0x18133a2f2: imul rdx, r10
    rdx = t232;

    // 0x18133a2f6: add rdx, qword ptr [rbp - 0xd0]
    rdx = t233;

    // 0x18133a30e: add rdx, rdx
    rdx = v6731;

    // 0x18133a31e: mov rdi, rsi
    rdi = v6748;

    // 0x18133a321: sub rsi, rdx
    rsi = v6748;

    // 0x18133a331: mov rdx, r8
    rdx = v6432;

    // 0x18133a343: mov rbx, r8
    rbx = v6791;

    // 0x18133a373: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3093;

    // 0x18133a377: sub rbx, rdx
    rbx = t234;

    // 0x18133a37a: imul rcx, rbx
    rcx = t235;

    // 0x18133a37e: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3095;

    // 0x18133a385: sub rdi, rdx
    rdi = t236;

    // 0x18133a388: mov rsi, rdi
    rsi = v6890;

    // 0x18133a38b: mov r8, rdi
    r8 = v6890;

    // 0x18133a38e: sub rsi, rcx
    rsi = t237;

    // 0x18133a391: sub rbx, rcx
    rbx = t238;

    // 0x18133a394: add rcx, rdx
    rcx = t239;

    // 0x18133a397: mov rdi, rsi
    rdi = v6902;

    // 0x18133a39a: mov r9, qword ptr [rbp - 0x58]
    r9 = v5169;

    // 0x18133a39e: imul rdi, r9
    rdi = v6926;

    // 0x18133a3a2: add rcx, rdi
    rcx = t240;

    // 0x18133a3a5: sub rbx, rdi
    rbx = t241;

    // 0x18133a3a8: sub rsi, rdi
    rsi = t242;

    // 0x18133a3ab: mov rdi, rbx
    rdi = v6942;

    // 0x18133a3b2: add rcx, rdi
    rcx = v6934;

    // 0x18133a3b5: sub rsi, rdi
    rsi = v6950;

    // 0x18133a3b8: sub rbx, rdi
    rbx = v6942;

    // 0x18133a3bb: imul rsi, rax
    rsi = v6972;

    // 0x18133a3bf: add rcx, rsi
    rcx = t243;

    // 0x18133a3c2: mov rdi, rbx
    rdi = v6980;

    // 0x18133a3c5: sub rdi, rsi
    rdi = t244;

    // 0x18133a3c8: imul rdi, r14
    rdi = t245;

    // 0x18133a3cc: add rdi, rcx
    rdi = t246;

    // 0x18133a3cf: mov rsi, rdi
    rsi = v7014;

    // 0x18133a3d2: mov r11, qword ptr [rbp - 0x70]
    r11 = v4438;

    // 0x18133a3d6: or r10, r11
    r10 = v6697;

    // 0x18133a3d9: imul r8, r10
    r8 = t247;

    // 0x18133a3dd: add r8, rdx
    r8 = t248;

    // 0x18133a3e0: mov r13, qword ptr [rbp - 0x88]
    r13 = v5148;

    // 0x18133a3ef: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3202;

    // 0x18133a3f6: shr edx, 0x15
    rdx = t249;

    // 0x18133a3f9: mov ecx, dword ptr [rbp - 0x3c]
    rcx = t11;

    // 0x18133a3fc: shr ecx, 0x15
    rcx = t250;

    // 0x18133a3ff: mov ebx, dword ptr [rbp - 0x40]
    rbx = t13;

    // 0x18133a405: sbb cx, -1
    rcx = t251;

    // 0x18133a417: adc dx, 0
    rdx = t252;

    // 0x18133a41b: mov rax, qword ptr [rbp - 0x20]
    rax = v6710;

    // 0x18133a427: sub edx, ecx
    rdx = t253;

    // 0x18133a429: shl edx, 0x15
    rdx = t254;

    // 0x18133a42c: or edx, edi
    rdx = t254;

    // 0x18133a431: shr edx, cl
    rdx = t255;

    // 0x18133a443: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3134;

    // 0x18133a44a: sub rcx, rdx
    rcx = t256;

    // 0x18133a44d: imul rcx, r10
    rcx = t257;

    // 0x18133a451: add rcx, rdx
    rcx = t258;

    // 0x18133a466: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3015;

    // 0x18133a46d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4870;

    // 0x18133a471: imul rax, rdi
    rax = t259;

    // 0x18133a475: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5792;

    // 0x18133a479: sub rsi, rax
    rsi = t260;

    // 0x18133a486: add rcx, rsi
    rcx = t261;

    // 0x18133a489: add rax, rdx
    rax = t262;

    // 0x18133a48c: mov rsi, rdx
    rsi = v7231;

    // 0x18133a499: add rdx, rax
    rdx = t263;

    // 0x18133a49c: imul rcx, r14
    rcx = t264;

    // 0x18133a4a0: add rdx, rcx
    rdx = t265;

    // 0x18133a4b8: add rax, qword ptr [rbp - 0xa8]
    rax = t266;

    // 0x18133a4d5: add rcx, qword ptr [rbp - 0x120]
    rcx = v3054;

    // 0x18133a4f4: add rax, rdx
    rax = v7359;

    // 0x18133a4f7: imul rax, qword ptr [rbp - 0x18]
    rax = v7361;

    // 0x18133a50c: imul rsi, rdi
    rsi = t267;

    // 0x18133a510: sub rdx, rsi
    rdx = t268;

    // 0x18133a51d: add rdi, rdx
    rdi = t269;

    // 0x18133a520: imul rdi, r9
    rdi = v7405;

    // 0x18133a524: sub rdx, rdi
    rdx = t270;

    // 0x18133a531: add r8, rdx
    r8 = t271;

    // 0x18133a539: sub rdx, r8
    rdx = v7417;

    // 0x18133a546: add r9, rdx
    r9 = t272;

    // 0x18133a549: imul r9, qword ptr [rbp - 0x10]
    r9 = v7449;

    // 0x18133a54e: sub rdx, r9
    rdx = t273;

    // 0x18133a55b: add r10, rdx
    r10 = t274;

    // 0x18133a55e: imul r10, r14
    r10 = t275;

    // 0x18133a565: add rax, rsi
    rax = t276;

    // 0x18133a568: add rax, rdi
    rax = t277;

    // 0x18133a56b: add rax, r8
    rax = v7499;

    // 0x18133a56e: add rax, r9
    rax = t278;

    // 0x18133a571: add rax, r10
    rax = t279;

    // 0x18133a57e: add rcx, rax
    rcx = t280;

    // 0x18133a581: add rcx, qword ptr [rbp - 0x30]
    rcx = t281;

    // 0x18133a58c: pop rbp
    rbp = v2057;

    // 0x1803a1733: mov rsp, r12
    rsp = v6047;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6039;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6225;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6330;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6564;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6675;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7022;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7037;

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
    rax = v7210;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7581;

    // 0x180019c53: mov rbp, rdx
    rbp = v7591;

    // 0x180019c56: mov rsi, rcx
    rsi = v7589;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4024;

    // 0x180019c6b: mov rdi, r9
    rdi = v7603;

    // 0x180019c6e: imul rdi, rdx
    rdi = t282;

    // 0x180019c72: mov r8, rdi
    r8 = v7769;

    // 0x180019c75: shr r8, 0x20
    r8 = t283;

    // 0x180019c79: mov rcx, rdi
    rcx = v7769;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t284;

    // 0x180019c80: shr r8, cl
    r8 = t285;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7808;

    // 0x180019c97: sub rcx, r12
    rcx = v7810;

    // 0x180019ca3: xor rdi, r8
    rdi = t286;

    // 0x180019ca6: imul rdi, rdx
    rdi = t287;

    // 0x180019caa: xor rdi, r9
    rdi = t288;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7806;

    // 0x180019cb8: sub rcx, r13
    rcx = v7860;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7763;

    // 0x180019cc4: sub rax, r13
    rax = v7808;

    // 0x180019cd1: imul rcx, rdi
    rcx = t289;

    // 0x180019cdf: xor r15, rcx
    r15 = t290;

    // 0x180019ce7: mov rbp, rax
    rbp = v7883;

    // 0x180019cea: mov ecx, r15d
    rcx = t291;

    // 0x180019cfa: imul rcx, rdi
    rcx = t292;

    // 0x180019d08: xor rdx, rcx
    rdx = t293;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7937;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7944;

    // 0x180019d11: add rbp, rax
    rbp = v7883;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t294;

    // 0x180019d23: cmova rbp, rdx
    rbp = t295;

    // 0x180019d31: imul rax, rdi
    rax = t296;

    // 0x180019d44: xor rcx, r9
    rcx = t297;

    // 0x180019d47: xor rcx, rax
    rcx = t298;

    // 0x180019d54: imul rax, rdi
    rax = t299;

    // 0x180019d5f: sub r8, rax
    r8 = t300;

    // 0x180019d62: mov rdx, rbp
    rdx = v7990;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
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
    *(uint8_t*)0x7fff001fee7f = t308;
    *(uint8_t*)0x7fff001fee7e = t309;
    *(uint8_t*)0x7fff001fee7d = t310;
    *(uint8_t*)0x7fff001fee7c = t311;
    *(uint8_t*)0x7fff001fee7b = t312;
    *(uint8_t*)0x7fff001fee7a = t313;
    *(uint8_t*)0x7fff001fee79 = t314;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001feebf = t322;
    *(uint8_t*)0x7fff001feebe = t323;
    *(uint8_t*)0x7fff001feebd = t324;
    *(uint8_t*)0x7fff001feebc = t325;
    *(uint8_t*)0x7fff001feebb = t326;
    *(uint8_t*)0x7fff001feeba = t327;
    *(uint8_t*)0x7fff001feeb9 = t328;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t329;
    *(uint8_t*)0x7fff001feec6 = t330;
    *(uint8_t*)0x7fff001feec5 = t331;
    *(uint8_t*)0x7fff001feec4 = t332;
    *(uint8_t*)0x7fff001feec3 = t333;
    *(uint8_t*)0x7fff001feec2 = t334;
    *(uint8_t*)0x7fff001feec1 = t335;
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
    *(uint8_t*)0x7fff001feee7 = t336;
    *(uint8_t*)0x7fff001feee6 = t337;
    *(uint8_t*)0x7fff001feee5 = t338;
    *(uint8_t*)0x7fff001feee4 = t339;
    *(uint8_t*)0x7fff001feee3 = t340;
    *(uint8_t*)0x7fff001feee2 = t341;
    *(uint8_t*)0x7fff001feee1 = t342;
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
    *(uint8_t*)0x7fff001feeff = t343;
    *(uint8_t*)0x7fff001feefe = t344;
    *(uint8_t*)0x7fff001feefd = t345;
    *(uint8_t*)0x7fff001feefc = t346;
    *(uint8_t*)0x7fff001feefb = t347;
    *(uint8_t*)0x7fff001feefa = t348;
    *(uint8_t*)0x7fff001feef9 = t349;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t350;
    *(uint8_t*)0x7fff001fef0e = t351;
    *(uint8_t*)0x7fff001fef0d = t352;
    *(uint8_t*)0x7fff001fef0c = t353;
    *(uint8_t*)0x7fff001fef0b = t354;
    *(uint8_t*)0x7fff001fef0a = t355;
    *(uint8_t*)0x7fff001fef09 = t356;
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
    *(uint8_t*)0x7fff001fef37 = t357;
    *(uint8_t*)0x7fff001fef36 = t358;
    *(uint8_t*)0x7fff001fef35 = t359;
    *(uint8_t*)0x7fff001fef34 = t360;
    *(uint8_t*)0x7fff001fef33 = t361;
    *(uint8_t*)0x7fff001fef32 = t362;
    *(uint8_t*)0x7fff001fef31 = t363;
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef7f = t371;
    *(uint8_t*)0x7fff001fef7e = t372;
    *(uint8_t*)0x7fff001fef7d = t373;
    *(uint8_t*)0x7fff001fef7c = t374;
    *(uint8_t*)0x7fff001fef7b = t375;
    *(uint8_t*)0x7fff001fef7a = t376;
    *(uint8_t*)0x7fff001fef79 = t377;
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
    *(uint8_t*)0x7fff001fefbf = t378;
    *(uint8_t*)0x7fff001fefbe = t379;
    *(uint8_t*)0x7fff001fefbd = t380;
    *(uint8_t*)0x7fff001fefbc = t381;
    *(uint8_t*)0x7fff001fefbb = t382;
    *(uint8_t*)0x7fff001fefba = t383;
    *(uint8_t*)0x7fff001fefb9 = t384;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ca459: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18011eb11: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18011eb22: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18133964a: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181339676: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x181339691: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5b2f076f077f7815;

    // 0x181339694: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1813396a4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5b2f076f077f7816;

    // 0x1813396f3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x67;
    *(uint8_t*)0x7fff001fed3e = 0xac;
    *(uint8_t*)0x7fff001fed3d = 0xe8;
    *(uint8_t*)0x7fff001fed3c = 0xcc;
    *(uint8_t*)0x7fff001fed3b = 0x23;
    *(uint8_t*)0x7fff001fed3a = 0x9d;
    *(uint8_t*)0x7fff001fed39 = 0x5;
    *(uint64_t*)0x7fff001fed38 = v2923;

    // 0x1813396fd: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x18133970e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t385;
    *(uint8_t*)0x7fff001fed4e = t386;
    *(uint8_t*)0x7fff001fed4d = t387;
    *(uint8_t*)0x7fff001fed4c = t388;
    *(uint8_t*)0x7fff001fed4b = t389;
    *(uint8_t*)0x7fff001fed4a = t390;
    *(uint8_t*)0x7fff001fed49 = t391;
    *(uint64_t*)0x7fff001fed48 = v2957;

    // 0x181339734: cmp r14, 8
    *(bytes<0>*)<sym> = t392;

    // 0x181339738: adc r11d, 0
    *(bytes<0>*)<sym> = t393;

    // 0x18133973f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xd8;
    *(uint8_t*)0x7fff001fedb5 = 0xcf;
    *(uint8_t*)0x7fff001fedb4 = 0x69;
    *(uint8_t*)0x7fff001fedb3 = 0x47;
    *(uint8_t*)0x7fff001fedb2 = 0x33;
    *(uint8_t*)0x7fff001fedb1 = 0x83;
    *(uint64_t*)0x7fff001fedb0 = v3015;

    // 0x181339747: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t394;
    *(uint8_t*)0x7fff001fedce = t395;
    *(uint8_t*)0x7fff001fedcd = t396;
    *(uint8_t*)0x7fff001fedcc = t397;
    *(uint8_t*)0x7fff001fedcb = t398;
    *(uint8_t*)0x7fff001fedca = t399;
    *(uint8_t*)0x7fff001fedc9 = t400;
    *(uint64_t*)0x7fff001fedc8 = v3028;

    // 0x18133974f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t401;
    *(uint8_t*)0x7fff001fed6e = t402;
    *(uint8_t*)0x7fff001fed6d = t403;
    *(uint8_t*)0x7fff001fed6c = t404;
    *(uint8_t*)0x7fff001fed6b = t405;
    *(uint8_t*)0x7fff001fed6a = t406;
    *(uint8_t*)0x7fff001fed69 = t407;
    *(uint64_t*)0x7fff001fed68 = v3041;

    // 0x18133975a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v3054;

    // 0x181339765: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t408;
    *(uint8_t*)0x7fff001fed56 = t409;
    *(uint8_t*)0x7fff001fed55 = t410;
    *(uint8_t*)0x7fff001fed54 = t411;
    *(uint8_t*)0x7fff001fed53 = t412;
    *(uint8_t*)0x7fff001fed52 = t413;
    *(uint8_t*)0x7fff001fed51 = t414;
    *(uint64_t*)0x7fff001fed50 = v3067;

    // 0x181339773: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t415;
    *(uint8_t*)0x7fff001fed36 = t416;
    *(uint8_t*)0x7fff001fed35 = t417;
    *(uint8_t*)0x7fff001fed34 = t418;
    *(uint8_t*)0x7fff001fed33 = t419;
    *(uint8_t*)0x7fff001fed32 = t420;
    *(uint8_t*)0x7fff001fed31 = t421;
    *(uint64_t*)0x7fff001fed30 = v3080;

    // 0x181339788: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t422;
    *(uint8_t*)0x7fff001fed2e = t423;
    *(uint8_t*)0x7fff001fed2d = t424;
    *(uint8_t*)0x7fff001fed2c = t425;
    *(uint8_t*)0x7fff001fed2b = t426;
    *(uint8_t*)0x7fff001fed2a = t427;
    *(uint8_t*)0x7fff001fed29 = t428;
    *(uint64_t*)0x7fff001fed28 = v3095;

    // 0x181339796: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v3108;

    // 0x1813397a4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t429;
    *(uint8_t*)0x7fff001fed86 = t430;
    *(uint8_t*)0x7fff001fed85 = t431;
    *(uint8_t*)0x7fff001fed84 = t432;
    *(uint8_t*)0x7fff001fed83 = t433;
    *(uint8_t*)0x7fff001fed82 = t434;
    *(uint8_t*)0x7fff001fed81 = t435;
    *(uint64_t*)0x7fff001fed80 = v3121;

    // 0x1813397b2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3134;

    // 0x1813397c0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t436;
    *(uint8_t*)0x7fff001fee1e = t437;
    *(uint8_t*)0x7fff001fee1d = t438;
    *(uint8_t*)0x7fff001fee1c = t439;
    *(uint8_t*)0x7fff001fee1b = t440;
    *(uint8_t*)0x7fff001fee1a = t441;
    *(uint8_t*)0x7fff001fee19 = t442;
    *(uint64_t*)0x7fff001fee18 = v3147;

    // 0x1813397ce: mov qword ptr [rsi + r8], rbx
    *(uint8_t*)0x7fff001fed0f = t443;
    *(uint8_t*)0x7fff001fed0e = t444;
    *(uint8_t*)0x7fff001fed0d = t445;
    *(uint8_t*)0x7fff001fed0c = t446;
    *(uint8_t*)0x7fff001fed0b = t447;
    *(uint8_t*)0x7fff001fed0a = t448;
    *(uint8_t*)0x7fff001fed09 = t449;
    *(uint64_t*)0x7fff001fed08 = v3093;

    // 0x1813397e3: mov eax, dword ptr [rsi + r11]
    *(bytes<0>*)<sym> = t450;

    // 0x1813397e7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t451;
    *(uint8_t*)0x7fff001fed26 = t452;
    *(uint8_t*)0x7fff001fed25 = t453;
    *(uint8_t*)0x7fff001fed24 = t454;
    *(uint8_t*)0x7fff001fed23 = t447;
    *(uint8_t*)0x7fff001fed22 = t448;
    *(uint8_t*)0x7fff001fed21 = t449;
    *(uint64_t*)0x7fff001fed20 = v3202;

    // 0x1813397f5: mov esi, dword ptr [r15 + r10]
    *(bytes<0>*)<sym> = t450;

    // 0x18133981a: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x87;
    *(uint8_t*)0x7fff001fed66 = 0x5f;
    *(uint8_t*)0x7fff001fed65 = 0xd3;
    *(uint8_t*)0x7fff001fed64 = 0x96;
    *(uint8_t*)0x7fff001fed63 = 0xc3;
    *(uint8_t*)0x7fff001fed62 = 0x9a;
    *(uint8_t*)0x7fff001fed61 = 0x10;
    *(uint64_t*)0x7fff001fed60 = v2800;

    // 0x181339827: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xde;
    *(uint8_t*)0x7fff001fed5e = 0xa6;
    *(uint8_t*)0x7fff001fed5d = 0xdf;
    *(uint8_t*)0x7fff001fed5c = 0x69;
    *(uint8_t*)0x7fff001fed5b = 0xf0;
    *(uint8_t*)0x7fff001fed5a = 0xf;
    *(uint8_t*)0x7fff001fed59 = 0xc5;
    *(uint64_t*)0x7fff001fed58 = v3273;

    // 0x18133982e: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001fedf7 = t447;
    *(uint8_t*)0x7fff001fedf6 = t448;
    *(uint8_t*)0x7fff001fedf5 = t449;
    *(uint8_t*)0x7fff001fedf4 = t455;
    *(uint32_t*)0x7fff001fedf4 = v3227;

    // 0x181339834: neg r8d
    *(bytes<0>*)<sym> = t456;

    // 0x18133983d: and r8d, r9d
    *(bytes<0>*)<sym> = t457;

    // 0x181339840: mov dword ptr [rbp - 0x40], r8d
    *(uint8_t*)0x7fff001fedf3 = t458;
    *(uint8_t*)0x7fff001fedf2 = t459;
    *(uint8_t*)0x7fff001fedf1 = t460;
    *(uint8_t*)0x7fff001fedf0 = t461;
    *(uint32_t*)0x7fff001fedf0 = v3314;

    // 0x18133984a: mov dword ptr [rbp - 0x44], r10d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x181339855: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t443;
    *(uint8_t*)0x7fff001fedbe = t444;
    *(uint8_t*)0x7fff001fedbd = t445;
    *(uint8_t*)0x7fff001fedbc = t446;
    *(uint8_t*)0x7fff001fedbb = t447;
    *(uint8_t*)0x7fff001fedba = t448;
    *(uint8_t*)0x7fff001fedb9 = t449;
    *(uint64_t*)0x7fff001fedb8 = v3093;

    // 0x181339874: cmp r8, rsi
    *(bytes<0>*)<sym> = t462;

    // 0x181339877: adc r9d, 0
    *(bytes<0>*)<sym> = t463;

    // 0x1813398b7: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x372a08286ac2f247;

    // 0x1813398ba: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1813398ca: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x372a08286ac2f248;

    // 0x1813398d0: mov word ptr [rdi + r11], r10w
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint16_t*)0x7fff001fed08 = 0x0;

    // 0x181339912: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x15b378e94916d7a7;

    // 0x181339915: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181339925: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x15b378e94916d7a8;

    // 0x18133993b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xaf;
    *(uint8_t*)0x7fff001fed76 = 0xfd;
    *(uint8_t*)0x7fff001fed75 = 0x2e;
    *(uint8_t*)0x7fff001fed74 = 0xef;
    *(uint8_t*)0x7fff001fed73 = 0x3f;
    *(uint8_t*)0x7fff001fed72 = 0x5;
    *(uint8_t*)0x7fff001fed71 = 0x6d;
    *(uint64_t*)0x7fff001fed70 = v3609;

    // 0x181339972: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3671;

    // 0x1813399dd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3562;

    // 0x181339a01: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3605;

    // 0x181339ac1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t464;
    *(uint8_t*)0x7fff001fee06 = t465;
    *(uint8_t*)0x7fff001fee05 = t466;
    *(uint8_t*)0x7fff001fee04 = t467;
    *(uint8_t*)0x7fff001fee03 = t468;
    *(uint8_t*)0x7fff001fee02 = t469;
    *(uint8_t*)0x7fff001fee01 = t470;
    *(uint64_t*)0x7fff001fee00 = v4067;

    // 0x181339b76: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4137;

    // 0x181339bec: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8a3f241d5fc919c3;

    // 0x181339bfd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4438;

    // 0x181339c92: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t471;
    *(uint8_t*)0x7fff001fed9e = t472;
    *(uint8_t*)0x7fff001fed9d = t473;
    *(uint8_t*)0x7fff001fed9c = t474;
    *(uint8_t*)0x7fff001fed9b = t475;
    *(uint8_t*)0x7fff001fed9a = t476;
    *(uint8_t*)0x7fff001fed99 = t477;
    *(uint64_t*)0x7fff001fed98 = v4611;

    // 0x181339cb3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t478;
    *(uint8_t*)0x7fff001fed96 = t479;
    *(uint8_t*)0x7fff001fed95 = t480;
    *(uint8_t*)0x7fff001fed94 = t481;
    *(uint8_t*)0x7fff001fed93 = t482;
    *(uint8_t*)0x7fff001fed92 = t483;
    *(uint8_t*)0x7fff001fed91 = t484;
    *(uint64_t*)0x7fff001fed90 = v4649;

    // 0x181339cf9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t485;
    *(uint8_t*)0x7fff001feda6 = t486;
    *(uint8_t*)0x7fff001feda5 = t487;
    *(uint8_t*)0x7fff001feda4 = t488;
    *(uint8_t*)0x7fff001feda3 = t489;
    *(uint8_t*)0x7fff001feda2 = t490;
    *(uint8_t*)0x7fff001feda1 = t491;
    *(uint64_t*)0x7fff001feda0 = v4729;

    // 0x181339d0c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4757;

    // 0x181339d61: mov qword ptr [rcx + r8], r14
    *(uint8_t*)0x7fff001ff027 = t492;
    *(uint8_t*)0x7fff001ff026 = t493;
    *(uint8_t*)0x7fff001ff025 = t494;
    *(uint8_t*)0x7fff001ff024 = t495;
    *(uint8_t*)0x7fff001ff023 = t496;
    *(uint8_t*)0x7fff001ff022 = t497;
    *(uint8_t*)0x7fff001ff021 = t498;
    *(uint64_t*)0x7fff001ff020 = v4024;

    // 0x181339d65: and r11d, edx
    *(bytes<0>*)<sym> = t499;

    // 0x181339d68: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t500;
    *(uint8_t*)0x7fff001fedfe = t501;
    *(uint8_t*)0x7fff001fedfd = t502;
    *(uint8_t*)0x7fff001fedfc = t503;
    *(uint8_t*)0x7fff001fedfb = t504;
    *(uint8_t*)0x7fff001fedfa = t505;
    *(uint8_t*)0x7fff001fedf9 = t506;
    *(uint64_t*)0x7fff001fedf8 = v4870;

    // 0x181339d76: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t507;
    *(uint8_t*)0x7fff001fed8e = t508;
    *(uint8_t*)0x7fff001fed8d = t509;
    *(uint8_t*)0x7fff001fed8c = t510;
    *(uint8_t*)0x7fff001fed8b = t511;
    *(uint8_t*)0x7fff001fed8a = t512;
    *(uint8_t*)0x7fff001fed89 = t513;
    *(uint64_t*)0x7fff001fed88 = v4899;

    // 0x181339e63: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5169;

    // 0x181339eb0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa6879cd1791e11d2;

    // 0x181339ee8: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5323;

    // 0x181339ffa: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xbc;
    *(uint8_t*)0x7fff001fedae = 0x35;
    *(uint8_t*)0x7fff001fedad = 0xa7;
    *(uint8_t*)0x7fff001fedac = 0x66;
    *(uint8_t*)0x7fff001fedab = 0x4e;
    *(uint8_t*)0x7fff001fedaa = 0x19;
    *(uint8_t*)0x7fff001feda9 = 0x6a;
    *(uint64_t*)0x7fff001feda8 = v5148;

    // 0x18133a01c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5694;

    // 0x18133a065: and r14d, r12d
    *(bytes<0>*)<sym> = t514;

    // 0x18133a072: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t515;
    *(uint8_t*)0x7fff001fee0e = t516;
    *(uint8_t*)0x7fff001fee0d = t517;
    *(uint8_t*)0x7fff001fee0c = t518;
    *(uint8_t*)0x7fff001fee0b = t519;
    *(uint8_t*)0x7fff001fee0a = t520;
    *(uint8_t*)0x7fff001fee09 = t521;
    *(uint64_t*)0x7fff001fee08 = v5792;

    // 0x18133a0ad: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t522;
    *(uint8_t*)0x7fff001fee06 = t523;
    *(uint8_t*)0x7fff001fee05 = t524;
    *(uint8_t*)0x7fff001fee04 = t525;
    *(uint8_t*)0x7fff001fee03 = t526;
    *(uint8_t*)0x7fff001fee02 = t527;
    *(uint8_t*)0x7fff001fee01 = t528;
    *(uint64_t*)0x7fff001fee00 = v5882;

    // 0x18133a0e0: mov ebx, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x18133a0f6: movzx edi, dil
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x18133a12d: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t532;
    *(uint8_t*)0x7fff001fee46 = t533;
    *(uint8_t*)0x7fff001fee45 = t534;
    *(uint8_t*)0x7fff001fee44 = t535;
    *(uint8_t*)0x7fff001fee43 = t536;
    *(uint8_t*)0x7fff001fee42 = t537;
    *(uint8_t*)0x7fff001fee41 = t538;
    *(uint64_t*)0x7fff001fee40 = v5890;

    // 0x18133a131: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t539;
    *(uint8_t*)0x7fff001fee4e = t540;
    *(uint8_t*)0x7fff001fee4d = t541;
    *(uint8_t*)0x7fff001fee4c = t542;
    *(uint8_t*)0x7fff001fee4b = t543;
    *(uint8_t*)0x7fff001fee4a = t544;
    *(uint8_t*)0x7fff001fee49 = t545;
    *(uint64_t*)0x7fff001fee48 = v6039;

    // 0x18133a19e: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t546;
    *(uint8_t*)0x7fff001fee7e = t547;
    *(uint8_t*)0x7fff001fee7d = t548;
    *(uint8_t*)0x7fff001fee7c = t549;
    *(uint8_t*)0x7fff001fee7b = t550;
    *(uint8_t*)0x7fff001fee7a = t551;
    *(uint8_t*)0x7fff001fee79 = t552;
    *(uint64_t*)0x7fff001fee78 = v6225;

    // 0x18133a1ae: and edx, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x18133a1b5: and esi, edx
    *(bytes<0>*)<sym> = t554;

    // 0x18133a1c5: and esi, 1
    *(bytes<0>*)<sym> = t555;

    // 0x18133a1c8: or esi, r14d
    *(bytes<0>*)<sym> = t556;

    // 0x18133a202: cmp rdx, 0x20
    *(bytes<0>*)<sym> = t557;

    // 0x18133a206: adc r13d, 0
    *(bytes<0>*)<sym> = t558;

    // 0x18133a20a: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t559;
    *(uint8_t*)0x7fff001feebe = t560;
    *(uint8_t*)0x7fff001feebd = t561;
    *(uint8_t*)0x7fff001feebc = t562;
    *(uint8_t*)0x7fff001feebb = t563;
    *(uint8_t*)0x7fff001feeba = t564;
    *(uint8_t*)0x7fff001feeb9 = t565;
    *(uint64_t*)0x7fff001feeb8 = v6330;

    // 0x18133a290: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t566;
    *(uint8_t*)0x7fff001feec6 = t567;
    *(uint8_t*)0x7fff001feec5 = t568;
    *(uint8_t*)0x7fff001feec4 = t569;
    *(uint8_t*)0x7fff001feec3 = t570;
    *(uint8_t*)0x7fff001feec2 = t571;
    *(uint8_t*)0x7fff001feec1 = t572;
    *(uint64_t*)0x7fff001feec0 = v6564;

    // 0x18133a2fd: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t573;
    *(uint8_t*)0x7fff001fee16 = t574;
    *(uint8_t*)0x7fff001fee15 = t575;
    *(uint8_t*)0x7fff001fee14 = t576;
    *(uint8_t*)0x7fff001fee13 = t577;
    *(uint8_t*)0x7fff001fee12 = t578;
    *(uint8_t*)0x7fff001fee11 = t579;
    *(uint64_t*)0x7fff001fee10 = v6710;

    // 0x18133a350: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x400;

    // 0x18133a359: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133a35e: mov qword ptr [r12 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t580;
    *(uint8_t*)0x7fff001feee6 = t581;
    *(uint8_t*)0x7fff001feee5 = t582;
    *(uint8_t*)0x7fff001feee4 = t583;
    *(uint8_t*)0x7fff001feee3 = t584;
    *(uint8_t*)0x7fff001feee2 = t585;
    *(uint8_t*)0x7fff001feee1 = t586;
    *(uint64_t*)0x7fff001feee0 = v6675;

    // 0x18133a3f6: shr edx, 0x15
    *(bytes<0>*)<sym> = t587;

    // 0x18133a3fc: shr ecx, 0x15
    *(bytes<0>*)<sym> = t588;

    // 0x18133a402: cmp ebx, 1
    *(bytes<0>*)<sym> = t589;

    // 0x18133a415: cmp edi, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x18133a41f: mov qword ptr [r12 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t591;
    *(uint8_t*)0x7fff001fef06 = t592;
    *(uint8_t*)0x7fff001fef05 = t593;
    *(uint8_t*)0x7fff001fef04 = t594;
    *(uint8_t*)0x7fff001fef03 = t595;
    *(uint8_t*)0x7fff001fef02 = t596;
    *(uint8_t*)0x7fff001fef01 = t597;
    *(uint64_t*)0x7fff001fef00 = v7127;

    // 0x18133a427: sub edx, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x18133a429: shl edx, 0x15
    *(bytes<0>*)<sym> = t599;

    // 0x18133a431: shr edx, cl
    *(bytes<0>*)<sym> = t600;

    // 0x18133a433: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t601;
    *(uint8_t*)0x7fff001fef0e = t602;
    *(uint8_t*)0x7fff001fef0d = t603;
    *(uint8_t*)0x7fff001fef0c = t604;
    *(uint8_t*)0x7fff001fef0b = t605;
    *(uint8_t*)0x7fff001fef0a = t606;
    *(uint8_t*)0x7fff001fef09 = t607;
    *(uint64_t*)0x7fff001fef08 = v7022;

    // 0x18133a43b: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t608;
    *(uint8_t*)0x7fff001fef36 = t609;
    *(uint8_t*)0x7fff001fef35 = t610;
    *(uint8_t*)0x7fff001fef34 = t611;
    *(uint8_t*)0x7fff001fef33 = t612;
    *(uint8_t*)0x7fff001fef32 = t613;
    *(uint8_t*)0x7fff001fef31 = t614;
    *(uint64_t*)0x7fff001fef30 = v7037;

    // 0x18133a454: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t615;
    *(uint8_t*)0x7fff001fefb6 = t616;
    *(uint8_t*)0x7fff001fefb5 = t617;
    *(uint8_t*)0x7fff001fefb4 = t618;
    *(uint8_t*)0x7fff001fefb3 = t619;
    *(uint8_t*)0x7fff001fefb2 = t620;
    *(uint8_t*)0x7fff001fefb1 = t621;
    *(uint64_t*)0x7fff001fefb0 = v7210;

    // 0x18133a4a3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t622;
    *(uint8_t*)0x7fff001fefde = t623;
    *(uint8_t*)0x7fff001fefdd = t624;
    *(uint8_t*)0x7fff001fefdc = t625;
    *(uint8_t*)0x7fff001fefdb = t626;
    *(uint8_t*)0x7fff001fefda = t627;
    *(uint8_t*)0x7fff001fefd9 = t628;
    *(uint64_t*)0x7fff001fefd8 = v7291;

    // 0x18133a4bf: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t629;
    *(uint8_t*)0x7fff001fefe6 = t630;
    *(uint8_t*)0x7fff001fefe5 = t631;
    *(uint8_t*)0x7fff001fefe4 = t632;
    *(uint8_t*)0x7fff001fefe3 = t633;
    *(uint8_t*)0x7fff001fefe2 = t634;
    *(uint8_t*)0x7fff001fefe1 = t635;
    *(uint64_t*)0x7fff001fefe0 = v7320;

    // 0x1803a1736: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x1803a173b;

    // 0x1803a1743: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x1803a1748;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t636;
    *(uint8_t*)0x7fff001feff6 = t637;
    *(uint8_t*)0x7fff001feff5 = t638;
    *(uint8_t*)0x7fff001feff4 = t639;
    *(uint8_t*)0x7fff001feff3 = t640;
    *(uint8_t*)0x7fff001feff2 = t641;
    *(uint8_t*)0x7fff001feff1 = t642;
    *(uint64_t*)0x7fff001feff0 = v7597;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t643;
    *(uint8_t*)0x7fff001fefee = t644;
    *(uint8_t*)0x7fff001fefed = t645;
    *(uint8_t*)0x7fff001fefec = t646;
    *(uint8_t*)0x7fff001fefeb = t647;
    *(uint8_t*)0x7fff001fefea = t648;
    *(uint8_t*)0x7fff001fefe9 = t649;
    *(uint64_t*)0x7fff001fefe8 = v7601;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t650;
    *(uint8_t*)0x7fff001fefe6 = t651;
    *(uint8_t*)0x7fff001fefe5 = t652;
    *(uint8_t*)0x7fff001fefe4 = t653;
    *(uint8_t*)0x7fff001fefe3 = t654;
    *(uint8_t*)0x7fff001fefe2 = t655;
    *(uint8_t*)0x7fff001fefe1 = t656;
    *(uint64_t*)0x7fff001fefe0 = v7621;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7611;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t657;
    *(uint8_t*)0x7fff001fefd6 = t658;
    *(uint8_t*)0x7fff001fefd5 = t659;
    *(uint8_t*)0x7fff001fefd4 = t660;
    *(uint8_t*)0x7fff001fefd3 = t661;
    *(uint8_t*)0x7fff001fefd2 = t662;
    *(uint8_t*)0x7fff001fefd1 = t663;
    *(uint64_t*)0x7fff001fefd0 = v7617;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t664;
    *(uint8_t*)0x7fff001fefce = t665;
    *(uint8_t*)0x7fff001fefcd = t666;
    *(uint8_t*)0x7fff001fefcc = t667;
    *(uint8_t*)0x7fff001fefcb = t668;
    *(uint8_t*)0x7fff001fefca = t669;
    *(uint8_t*)0x7fff001fefc9 = t670;
    *(uint64_t*)0x7fff001fefc8 = v7575;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t671;
    *(uint8_t*)0x7fff001fefc6 = t672;
    *(uint8_t*)0x7fff001fefc5 = t673;
    *(uint8_t*)0x7fff001fefc4 = t674;
    *(uint8_t*)0x7fff001fefc3 = t675;
    *(uint8_t*)0x7fff001fefc2 = t676;
    *(uint8_t*)0x7fff001fefc1 = t677;
    *(uint64_t*)0x7fff001fefc0 = v7631;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t678;
    *(uint8_t*)0x7fff001fefbe = t679;
    *(uint8_t*)0x7fff001fefbd = t680;
    *(uint8_t*)0x7fff001fefbc = t681;
    *(uint8_t*)0x7fff001fefbb = t682;
    *(uint8_t*)0x7fff001fefba = t683;
    *(uint8_t*)0x7fff001fefb9 = t684;
    *(uint64_t*)0x7fff001fefb8 = v7609;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7763;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7763;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t685;
    *(uint8_t*)0x7fff001fefb6 = t686;
    *(uint8_t*)0x7fff001fefb5 = t687;
    *(uint8_t*)0x7fff001fefb4 = t688;
    *(uint8_t*)0x7fff001fefb3 = t689;
    *(uint8_t*)0x7fff001fefb2 = t690;
    *(uint8_t*)0x7fff001fefb1 = t691;
    *(uint64_t*)0x7fff001fefb0 = v7757;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7862;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t692;
    *(uint8_t*)0x7fff001fef86 = t693;
    *(uint8_t*)0x7fff001fef85 = t694;
    *(uint8_t*)0x7fff001fef84 = t695;
    *(uint8_t*)0x7fff001fef83 = t696;
    *(uint8_t*)0x7fff001fef82 = t697;
    *(uint8_t*)0x7fff001fef81 = t698;
    *(uint64_t*)0x7fff001fef80 = v7759;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t699;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t700;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t701;
    *(uint8_t*)0x7fff001fefae = t702;
    *(uint8_t*)0x7fff001fefad = t703;
    *(uint8_t*)0x7fff001fefac = t704;
    *(uint8_t*)0x7fff001fefab = t705;
    *(uint8_t*)0x7fff001fefaa = t706;
    *(uint8_t*)0x7fff001fefa9 = t707;
    *(uint64_t*)0x7fff001fefa8 = v7881;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t708;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t709;
    *(uint8_t*)0x7fff001fefa6 = t710;
    *(uint8_t*)0x7fff001fefa5 = t711;
    *(uint8_t*)0x7fff001fefa4 = t712;
    *(uint8_t*)0x7fff001fefa3 = t713;
    *(uint8_t*)0x7fff001fefa2 = t714;
    *(uint8_t*)0x7fff001fefa1 = t715;
    *(uint64_t*)0x7fff001fefa0 = v7603;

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
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;
```
