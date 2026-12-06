# Devirtualized pseudocode — chain bdll_1803bddb0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bddb0` |
| seed | `0xbad8844c87356f5c` |
| insns_emulated | `3860` |
| expected_insns | `1128` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b29` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1112 |
| raw mem_writes | 6628 |
| stmts after lifting | 2626 |
| constant-only writes before fold | 1320 |
| constant-only writes after fold  | 1320 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 766 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b2b
```

## CSE common sub-expressions

```
    t1 = (v2973 - v2924)
    t2 = (v2985 + v2975)
    t3 = (v3014 + v2924)
    t4 = (v3553 - v2924)
    t5 = (v3803 + v2924)
    t6 = (v3805 + v3534)
    t7 = (v3543 + v2975)
    t8 = (v2975 - v3846)
    t9 = (v3861 + v3853)
   t10 = (v3846 + v2924)
   t11 = (v3920 - v3922)
   t12 = (v3834 - v4019)
   t13 = (v4019 + v3821)
   t14 = (v4320 ^ v4316)
   t15 = (v4322 * v4316)
   t16 = (v4333 >> 0x3c)
   t17 = (v4342 >> 0x20)
   t18 = (v4344 >> (zext<64>(extract<7:0>(v4335)) & 0x3f))
   t19 = (v4351 ^ v4329)
   t20 = (v4367 ^ v4365)
   t21 = (v4371 * v4365)
   t22 = (v4382 >> 0x3c)
   t23 = (v4391 >> 0x20)
   t24 = (v4393 >> (zext<64>(extract<7:0>(v4384)) & 0x3f))
   t25 = (v4358 * v4316)
   t26 = (v4400 ^ v4378)
   t27 = (v4411 * v4365)
   t28 = (v4407 ^ v4418)
   t29 = (v4431 ^ v4429)
   t30 = (v4433 * v4429)
   t31 = (v4444 >> 0x3c)
   t32 = (v4453 >> 0x20)
   t33 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t34 = (v4469 + v4422)
   t35 = (v4462 ^ v4440)
   t36 = (v4479 * v4429)
   t37 = (v4486 ^ v4418)
   t38 = (v4497 ^ v4490)
   t39 = (v4508 ^ v4506)
   t40 = (v4510 * v4506)
   t41 = (v4521 >> 0x3c)
   t42 = (v4530 >> 0x20)
   t43 = (v4532 >> (zext<64>(extract<7:0>(v4523)) & 0x3f))
   t44 = (v4539 ^ v4517)
   t45 = (v4546 * v4506)
   t46 = (v4553 ^ v4418)
   t47 = (v4564 ^ v4557)
   t48 = (v4566 | v4499)
   t49 = concat(0x0, ((v4585 == 1) ? 0x1 : 0x0))
   t50 = (v4591 ^ v4589)
   t51 = (v4593 * v4589)
   t52 = (v4604 >> 0x3c)
   t53 = (v4613 >> 0x20)
   t54 = (v4615 >> (zext<64>(extract<7:0>(v4606)) & 0x3f))
   t55 = (v4622 ^ v4600)
   t56 = (v4629 * v4589)
   t57 = (v4636 ^ v4418)
   t58 = concat(0x0, ((v4655 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4661)
   t60 = (v4471 * v4662)
   t61 = (v4922 - v4680)
   t62 = (v4932 + v4680)
   t63 = (v5124 - v5116)
   t64 = (v5134 + v5126)
   t65 = (v5158 ^ v5156)
   t66 = (v5160 * v5156)
   t67 = (v5171 >> 0x3c)
   t68 = (v5180 >> 0x20)
   t69 = (v5182 >> (zext<64>(extract<7:0>(v5173)) & 0x3f))
   t70 = (v5189 ^ v5167)
   t71 = (v5205 ^ v5203)
   t72 = (v5207 * v5203)
   t73 = (v5218 >> 0x3c)
   t74 = (v5227 >> 0x20)
   t75 = (v5229 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
   t76 = (v5196 * v5156)
   t77 = (v5236 ^ v5214)
   t78 = (v5247 * v5203)
   t79 = (v5243 ^ v5254)
   t80 = (v5267 ^ v5265)
   t81 = (v5269 * v5265)
   t82 = (v5280 >> 0x3c)
   t83 = (v5289 >> 0x20)
   t84 = (v5291 >> (zext<64>(extract<7:0>(v5282)) & 0x3f))
   t85 = (v5305 ^ v5258)
   t86 = (v5298 ^ v5276)
   t87 = (v5327 * v5265)
   t88 = (v5334 ^ v5254)
   t89 = (v5345 ^ v5338)
   t90 = (v5367 ^ v5365)
   t91 = (v5369 * v5365)
   t92 = (v5380 >> 0x3c)
   t93 = (v5389 >> 0x20)
   t94 = (v5391 >> (zext<64>(extract<7:0>(v5382)) & 0x3f))
   t95 = (v5398 ^ v5376)
   t96 = (v5405 * v5365)
   t97 = (v5412 ^ v5254)
   t98 = (v5423 ^ v5416)
   t99 = (v5432 - v5148)
  t100 = (v5455 | v5314)
  t101 = (v5457 | v5425)
  t102 = concat(extract<63:8>(v5314), ((v5469 == 0) ? 0x1 : 0x0))
  t103 = concat(0x0, (0x1 & ((v5469 == 0) ? 0x1 : 0x0)))
  t104 = zext<?>(v5598)
  t105 = zext<?>(v5601)
  t106 = (v5602 | v5584)
  t107 = (v5434 * v5620)
  t108 = (v5148 + v5638)
  t109 = (v5922 - v5909)
  t110 = zext<?>(v5953)
  t111 = zext<?>(v5956)
  t112 = (v5964 >> 0x18)
  t113 = concat(0x0, (((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v6008)
  t115 = zext<?>(v6017)
  t116 = (v6018 << 0x18)
  t117 = (v5957 | v6028)
  t118 = (v6042 >> 0x30)
  t119 = zext<?>(v6058)
  t120 = zext<?>(v6067)
  t121 = concat(0x0, (((~(v6084) & ~(v6088)) == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, ((v6104 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v6108)
  t124 = zext<?>(v6116)
  t125 = zext<?>(v6124)
  t126 = (v6125 << 0x30)
  t127 = (v6142 & v6140)
  t128 = (v6144 | v6133)
  t129 = (v6160 ^ v6158)
  t130 = (v6164 * v6158)
  t131 = (v6175 >> 0x3c)
  t132 = (v6184 >> 0x20)
  t133 = (v6186 >> (zext<64>(extract<7:0>(v6177)) & 0x3f))
  t134 = (v6193 ^ v6171)
  t135 = (v6223 * v6158)
  t136 = (v6162 ^ v6234)
  t137 = (v6238 * v6234)
  t138 = (v6249 >> 0x3c)
  t139 = (v6258 >> 0x20)
  t140 = (v6260 >> (zext<64>(extract<7:0>(v6251)) & 0x3f))
  t141 = (v6267 ^ v6245)
  t142 = (v6274 * v6234)
  t143 = (v6230 ^ v6281)
  t144 = (v6294 ^ v6292)
  t145 = (v6296 * v6292)
  t146 = (v6307 >> 0x3c)
  t147 = (v6316 >> 0x20)
  t148 = (v6318 >> (zext<64>(extract<7:0>(v6309)) & 0x3f))
  t149 = (v6332 ^ v6285)
  t150 = (v6325 ^ v6303)
  t151 = (v6341 * v6292)
  t152 = (v6348 ^ v6281)
  t153 = (v6359 ^ v6352)
  t154 = (v6361 | v6334)
  t155 = concat(extract<63:8>(v6303), ((v6373 == 1) ? 0x1 : 0x0))
  t156 = (v6392 ^ v6377)
  t157 = (v6394 * v6377)
  t158 = (v6405 >> 0x3c)
  t159 = (v6414 >> 0x20)
  t160 = (v6416 >> (zext<64>(extract<7:0>(v6407)) & 0x3f))
  t161 = (v6423 ^ v6401)
  t162 = (v6430 * v6377)
  t163 = (v6437 ^ v6281)
  t164 = concat(0x0, ((v6472 == 1) ? 0x1 : 0x0))
  t165 = (v6478 ^ v6476)
  t166 = (v6480 * v6476)
  t167 = (v6491 >> 0x3c)
  t168 = (v6500 >> 0x20)
  t169 = (v6502 >> (zext<64>(extract<7:0>(v6493)) & 0x3f))
  t170 = (v6509 ^ v6487)
  t171 = (v6525 * v6476)
  t172 = (v6532 ^ v6281)
  t173 = (v6554 - v5909)
  t174 = (v6572 + v6564)
  t175 = (v5148 + v3033)
  t176 = (v6582 + v5638)
  t177 = (v6606 + v6598)
  t178 = (v5425 | v5307)
  t179 = (v6648 - v6650)
  t180 = (v6641 | v5347)
  t181 = concat(extract<63:8>(v6487), ((v6685 == 1) ? 0x1 : 0x0))
  t182 = concat(0x0, (0xfe | ((v6685 == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, ((0xfe | ((v6685 == 1) ? 0x1 : 0x0)) & 0xa4))
  t184 = zext<?>(v6715)
  t185 = zext<?>(v6718)
  t186 = (v6742 * v6735)
  t187 = (v6744 + v6650)
  t188 = (v6786 - v6788)
  t189 = (v6798 | v4904)
  t190 = (v6809 * v6790)
  t191 = (v6788 + v6816)
  t192 = -(v6843)
  t193 = (v6851 * v5620)
  t194 = (v6843 + v6859)
  t195 = (v6835 - v6816)
  t196 = (v6871 - v6859)
  t197 = (v6859 + v6816)
  t198 = (v6895 - v6887)
  t199 = (v6971 * v6973)
  t200 = (v6979 + v6973)
  t201 = (v7017 + v6979)
  t202 = (v6975 + v6979)
  t203 = (v7027 - v7073)
  t204 = (v7053 - v7073)
  t205 = (v7077 * v7109)
  t206 = (v7085 - v7111)
  t207 = (v7093 - v7111)
  t208 = (v7181 + v7183)
  t209 = (v7185 + v7177)
  t210 = (v7215 | v7109)
  t211 = (v7193 * v7245)
  t212 = (v7237 + v7263)
  t213 = (v7286 - v7183)
  t214 = (v7288 * v6735)
  t215 = (v7296 + v7183)
  t216 = (v7319 - v7321)
  t217 = (v7372 + v7321)
  t218 = (v7404 - v7397)
  t219 = (v7414 + v7406)
  t220 = (v7416 * v7245)
  t221 = (v7430 + v7424)
  t222 = (v7496 ^ v7492)
  t223 = (v7498 * v7492)
  t224 = (v7509 >> 0x3c)
  t225 = (v7518 >> 0x20)
  t226 = (v7520 >> (zext<64>(extract<7:0>(v7511)) & 0x3f))
  t227 = (v7527 ^ v7505)
  t228 = (v7550 * v7492)
  t229 = (v7563 ^ v7561)
  t230 = (v7565 * v7561)
  t231 = (v7576 >> 0x3c)
  t232 = (v7572 >> 0x20)
  t233 = (v7587 >> (zext<64>(extract<7:0>(v7580)) & 0x3f))
  t234 = (v7594 ^ v7578)
  t235 = (v7601 * v7561)
  t236 = (v7608 ^ v7557)
  t237 = (v7619 ^ v7612)
  t238 = (v7628 + v7621)
  t239 = (v7659 * v5620)
  t240 = (v7682 - v7667)
  t241 = (v7649 - v7667)
  t242 = zext<?>(v7731)
  t243 = zext<?>(v7734)
  t244 = (v7762 >> 0x18)
  t245 = concat(0x0, (((~(v7780) & ~(v7784)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v7788)
  t247 = zext<?>(v7797)
  t248 = zext<?>(v7806)
  t249 = (v7798 << 0x18)
  t250 = (v7735 | v7814)
  t251 = (v7630 >> 0x30)
  t252 = zext<?>(v7842)
  t253 = concat(0x0, (((~(v7860) & ~(v7864)) == 1) ? 0x1 : 0x0))
  t254 = concat(0x0, ((v7982 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v7986)
  t256 = zext<?>(v7994)
  t257 = zext<?>(v8002)
  t258 = (v7821 & v8011)
  t259 = (v8003 << 0x30)
  t260 = (v8013 | v8020)
  t261 = (v8034 * v8027)
  t262 = (v8036 + v7710)
  t263 = (v8064 + v7667)
  t264 = (v8212 + v8204)
  t265 = (v8263 * v8265)
  t266 = (v8267 + v8144)
  t267 = (v8353 * v8265)
  t268 = (v8359 + v8355)
  t269 = (v8355 - v8369)
  t270 = (v8381 + v8373)
  t271 = (v8403 + v8395)
  t272 = (v8405 * v5620)
  t273 = (v8395 - v8413)
  t274 = (v8425 + v8417)
  t275 = (v8447 + v8439)
  t276 = (v8271 + v8369)
  t277 = (v8469 + v8413)
  t278 = (v8493 + v7868)
  t279 = (v8509 + v8501)
  t280 = (v8737 * v8735)
  t281 = (v8743 >> 0x20)
  t282 = (v8752 >> 0x3c)
  t283 = (v8745 >> (zext<64>(extract<7:0>(v8754)) & 0x3f))
  t284 = (v8739 ^ v8761)
  t285 = (v8799 * v8735)
  t286 = (v8806 ^ v8573)
  t287 = (v8861 * v8810)
  t288 = (v8867 ^ v8863)
  t289 = zext<?>(v8889)
  t290 = (v8899 * v8810)
  t291 = (v8905 ^ v8901)
  t292 = (((~(v8954) & ~(v8958)) == 1) ? v8907 : v8950)
  t293 = (v8962 * v8810)
  t294 = (v8968 ^ v8573)
  t295 = (v8981 ^ v8964)
  t296 = (v8995 * v8810)
  t297 = (v9001 - v8997)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2056)
  t313 = extract<55:48>(v2056)
  t314 = extract<47:40>(v2056)
  t315 = extract<39:32>(v2056)
  t316 = extract<31:24>(v2056)
  t317 = extract<23:16>(v2056)
  t318 = extract<15:8>(v2056)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2049)
  t327 = extract<55:48>(v2049)
  t328 = extract<47:40>(v2049)
  t329 = extract<39:32>(v2049)
  t330 = extract<31:24>(v2049)
  t331 = extract<23:16>(v2049)
  t332 = extract<15:8>(v2049)
  t333 = extract<63:56>(v2055)
  t334 = extract<55:48>(v2055)
  t335 = extract<47:40>(v2055)
  t336 = extract<39:32>(v2055)
  t337 = extract<31:24>(v2055)
  t338 = extract<23:16>(v2055)
  t339 = extract<15:8>(v2055)
  t340 = extract<63:56>(v2054)
  t341 = extract<55:48>(v2054)
  t342 = extract<47:40>(v2054)
  t343 = extract<39:32>(v2054)
  t344 = extract<31:24>(v2054)
  t345 = extract<23:16>(v2054)
  t346 = extract<15:8>(v2054)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2247)
  t355 = extract<55:48>(v2247)
  t356 = extract<47:40>(v2247)
  t357 = extract<39:32>(v2247)
  t358 = extract<31:24>(v2247)
  t359 = extract<23:16>(v2247)
  t360 = extract<15:8>(v2247)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2053)
  t369 = extract<55:48>(v2053)
  t370 = extract<47:40>(v2053)
  t371 = extract<39:32>(v2053)
  t372 = extract<31:24>(v2053)
  t373 = extract<23:16>(v2053)
  t374 = extract<15:8>(v2053)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v3046)
  t383 = extract<55:48>(v3046)
  t384 = extract<47:40>(v3046)
  t385 = extract<39:32>(v3046)
  t386 = extract<31:24>(v3046)
  t387 = extract<23:16>(v3046)
  t388 = extract<15:8>(v3046)
  t389 = extract<63:56>(v3059)
  t390 = extract<55:48>(v3059)
  t391 = extract<47:40>(v3059)
  t392 = extract<39:32>(v3059)
  t393 = extract<31:24>(v3059)
  t394 = extract<23:16>(v3059)
  t395 = extract<15:8>(v3059)
  t396 = extract<63:56>(v3085)
  t397 = extract<55:48>(v3085)
  t398 = extract<47:40>(v3085)
  t399 = extract<39:32>(v3085)
  t400 = extract<31:24>(v3085)
  t401 = extract<23:16>(v3085)
  t402 = extract<15:8>(v3085)
  t403 = extract<63:56>(v3098)
  t404 = extract<55:48>(v3098)
  t405 = extract<47:40>(v3098)
  t406 = extract<39:32>(v3098)
  t407 = extract<31:24>(v3098)
  t408 = extract<23:16>(v3098)
  t409 = extract<15:8>(v3098)
  t410 = extract<63:56>(v3111)
  t411 = extract<55:48>(v3111)
  t412 = extract<47:40>(v3111)
  t413 = extract<39:32>(v3111)
  t414 = extract<31:24>(v3111)
  t415 = extract<23:16>(v3111)
  t416 = extract<15:8>(v3111)
  t417 = extract<63:56>(v3124)
  t418 = extract<55:48>(v3124)
  t419 = extract<47:40>(v3124)
  t420 = extract<39:32>(v3124)
  t421 = extract<31:24>(v3124)
  t422 = extract<23:16>(v3124)
  t423 = extract<15:8>(v3124)
  t424 = extract<63:56>(v3150)
  t425 = extract<55:48>(v3150)
  t426 = extract<47:40>(v3150)
  t427 = extract<39:32>(v3150)
  t428 = extract<31:24>(v3150)
  t429 = extract<23:16>(v3150)
  t430 = extract<15:8>(v3150)
  t431 = extract<63:56>(v3163)
  t432 = extract<55:48>(v3163)
  t433 = extract<47:40>(v3163)
  t434 = extract<39:32>(v3163)
  t435 = extract<31:24>(v3163)
  t436 = extract<23:16>(v3163)
  t437 = extract<15:8>(v3163)
  t438 = extract<63:56>(v3189)
  t439 = extract<55:48>(v3189)
  t440 = extract<47:40>(v3189)
  t441 = extract<39:32>(v3189)
  t442 = extract<31:24>(v3189)
  t443 = extract<23:16>(v3189)
  t444 = extract<15:8>(v3189)
  t445 = extract<63:56>(v3813)
  t446 = extract<55:48>(v3813)
  t447 = extract<47:40>(v3813)
  t448 = extract<39:32>(v3813)
  t449 = extract<31:24>(v3813)
  t450 = extract<23:16>(v3813)
  t451 = extract<15:8>(v3813)
  t452 = (v4640 - v4647)
  t453 = (extract<31:0>(v4659) & extract<31:0>(v4587))
  t454 = extract<63:56>(v4662)
  t455 = extract<55:48>(v4662)
  t456 = extract<47:40>(v4662)
  t457 = extract<39:32>(v4662)
  t458 = extract<31:24>(v4661)
  t459 = extract<23:16>(v4661)
  t460 = extract<15:8>(v4661)
  t461 = extract<63:56>(v5307)
  t462 = extract<55:48>(v5307)
  t463 = extract<47:40>(v5307)
  t464 = extract<39:32>(v5307)
  t465 = extract<31:24>(v5307)
  t466 = extract<23:16>(v5307)
  t467 = extract<15:8>(v5307)
  t468 = extract<63:56>(v5347)
  t469 = extract<55:48>(v5347)
  t470 = extract<47:40>(v5347)
  t471 = extract<39:32>(v5347)
  t472 = extract<31:24>(v5347)
  t473 = extract<23:16>(v5347)
  t474 = extract<15:8>(v5347)
  t475 = (0x1 & ((v5469 == 0) ? 0x1 : 0x0))
  t476 = zext<?>(v5597)
  t477 = (v5598 & 0x1)
  t478 = extract<63:56>(v5602)
  t479 = extract<55:48>(v5602)
  t480 = extract<47:40>(v5602)
  t481 = extract<39:32>(v5602)
  t482 = extract<31:24>(v5601)
  t483 = extract<23:16>(v5601)
  t484 = extract<15:8>(v5601)
  t485 = extract<63:56>(v5620)
  t486 = extract<55:48>(v5620)
  t487 = extract<47:40>(v5620)
  t488 = extract<39:32>(v5620)
  t489 = extract<31:24>(v5620)
  t490 = extract<23:16>(v5620)
  t491 = extract<15:8>(v5620)
  t492 = extract<63:56>(v5638)
  t493 = extract<55:48>(v5638)
  t494 = extract<47:40>(v5638)
  t495 = extract<39:32>(v5638)
  t496 = extract<31:24>(v5638)
  t497 = extract<23:16>(v5638)
  t498 = extract<15:8>(v5638)
  t499 = extract<63:56>(v5909)
  t500 = extract<55:48>(v5909)
  t501 = extract<47:40>(v5909)
  t502 = extract<39:32>(v5909)
  t503 = extract<31:24>(v5909)
  t504 = extract<23:16>(v5909)
  t505 = extract<15:8>(v5909)
  t506 = extract<31:0>((v5951 + v5936))
  t507 = (v5953 & 0xffffff)
  t508 = (0x347000 - v5956)
  t509 = (extract<31:0>(v5966) + extract<31:0>(v6006))
  t510 = (0x806536e1 + v6008)
  t511 = (0xd380 + extract<31:0>(v6044))
  t512 = (v6017 & 0xffffff)
  t513 = (0x6536e1 - v6067)
  t514 = (v6008 & 0xffffff)
  t515 = (extract<31:0>(v6106) & extract<31:0>(v6006))
  t516 = (v6108 | extract<31:0>(v6090))
  t517 = (v6116 + v6058)
  t518 = extract<63:56>(v6236)
  t519 = extract<55:48>(v6236)
  t520 = extract<47:40>(v6236)
  t521 = extract<39:32>(v6236)
  t522 = extract<31:24>(v6236)
  t523 = extract<23:16>(v6236)
  t524 = extract<15:8>(v6236)
  t525 = (v6450 - v6457)
  t526 = extract<63:56>(v6536)
  t527 = extract<55:48>(v6536)
  t528 = extract<47:40>(v6536)
  t529 = extract<39:32>(v6536)
  t530 = extract<31:24>(v6536)
  t531 = extract<23:16>(v6536)
  t532 = extract<15:8>(v6536)
  t533 = extract<63:56>(v6622)
  t534 = extract<55:48>(v6622)
  t535 = extract<47:40>(v6622)
  t536 = extract<39:32>(v6622)
  t537 = extract<31:24>(v6622)
  t538 = extract<23:16>(v6622)
  t539 = extract<15:8>(v6622)
  t540 = ((0xfe | ((v6685 == 1) ? 0x1 : 0x0)) & 0xa4)
  t541 = zext<?>(v6714)
  t542 = (v6715 & 0x1)
  t543 = extract<63:56>(v6748)
  t544 = extract<55:48>(v6748)
  t545 = extract<47:40>(v6748)
  t546 = extract<39:32>(v6748)
  t547 = extract<31:24>(v6748)
  t548 = extract<23:16>(v6748)
  t549 = extract<15:8>(v6748)
  t550 = extract<63:56>(v6929)
  t551 = extract<55:48>(v6929)
  t552 = extract<47:40>(v6929)
  t553 = extract<39:32>(v6929)
  t554 = extract<31:24>(v6929)
  t555 = extract<23:16>(v6929)
  t556 = extract<15:8>(v6929)
  t557 = extract<63:56>(v7267)
  t558 = extract<55:48>(v7267)
  t559 = extract<47:40>(v7267)
  t560 = extract<39:32>(v7267)
  t561 = extract<31:24>(v7267)
  t562 = extract<23:16>(v7267)
  t563 = extract<15:8>(v7267)
  t564 = extract<63:56>(v7300)
  t565 = extract<55:48>(v7300)
  t566 = extract<47:40>(v7300)
  t567 = extract<39:32>(v7300)
  t568 = extract<31:24>(v7300)
  t569 = extract<23:16>(v7300)
  t570 = extract<15:8>(v7300)
  t571 = extract<63:56>(v7376)
  t572 = extract<55:48>(v7376)
  t573 = extract<47:40>(v7376)
  t574 = extract<39:32>(v7376)
  t575 = extract<31:24>(v7376)
  t576 = extract<23:16>(v7376)
  t577 = extract<15:8>(v7376)
  t578 = extract<63:56>(v7667)
  t579 = extract<55:48>(v7667)
  t580 = extract<47:40>(v7667)
  t581 = extract<39:32>(v7667)
  t582 = extract<31:24>(v7667)
  t583 = extract<23:16>(v7667)
  t584 = extract<15:8>(v7667)
  t585 = extract<31:0>((v7630 + v7718))
  t586 = (v7731 & 0xffffff)
  t587 = (0x1ff000 - v7734)
  t588 = (extract<31:0>(v7764) + extract<31:0>(v7786))
  t589 = (0x7fff00 + v7788)
  t590 = (0xffffff & v7797)
  t591 = extract<31:0>(v7835)
  t592 = (0x7fff00 - v7806)
  t593 = extract<63:56>(v7868)
  t594 = extract<55:48>(v7868)
  t595 = extract<47:40>(v7868)
  t596 = extract<39:32>(v7868)
  t597 = extract<31:24>(v7868)
  t598 = extract<23:16>(v7868)
  t599 = extract<15:8>(v7868)
  t600 = extract<63:56>(v7881)
  t601 = extract<55:48>(v7881)
  t602 = extract<47:40>(v7881)
  t603 = extract<39:32>(v7881)
  t604 = extract<31:24>(v7881)
  t605 = extract<23:16>(v7881)
  t606 = extract<15:8>(v7881)
  t607 = extract<63:56>(v7894)
  t608 = extract<55:48>(v7894)
  t609 = extract<47:40>(v7894)
  t610 = extract<39:32>(v7894)
  t611 = extract<31:24>(v7894)
  t612 = extract<23:16>(v7894)
  t613 = extract<15:8>(v7894)
  t614 = extract<63:56>(v7165)
  t615 = extract<55:48>(v7165)
  t616 = extract<47:40>(v7165)
  t617 = extract<39:32>(v7165)
  t618 = extract<31:24>(v7165)
  t619 = extract<23:16>(v7165)
  t620 = extract<15:8>(v7165)
  t621 = extract<63:56>(v7918)
  t622 = extract<55:48>(v7918)
  t623 = extract<47:40>(v7918)
  t624 = extract<39:32>(v7918)
  t625 = extract<31:24>(v7918)
  t626 = extract<23:16>(v7918)
  t627 = extract<15:8>(v7918)
  t628 = extract<63:56>(v7931)
  t629 = extract<55:48>(v7931)
  t630 = extract<47:40>(v7931)
  t631 = extract<39:32>(v7931)
  t632 = extract<31:24>(v7931)
  t633 = extract<23:16>(v7931)
  t634 = extract<15:8>(v7931)
  t635 = extract<63:56>(v7944)
  t636 = extract<55:48>(v7944)
  t637 = extract<47:40>(v7944)
  t638 = extract<39:32>(v7944)
  t639 = extract<31:24>(v7944)
  t640 = extract<23:16>(v7944)
  t641 = extract<15:8>(v7944)
  t642 = extract<63:56>(v7438)
  t643 = extract<55:48>(v7438)
  t644 = extract<47:40>(v7438)
  t645 = extract<39:32>(v7438)
  t646 = extract<31:24>(v7438)
  t647 = extract<23:16>(v7438)
  t648 = extract<15:8>(v7438)
  t649 = (v7788 & 0xffffff)
  t650 = (extract<31:0>(v7984) & extract<31:0>(v7786))
  t651 = (v7986 | extract<31:0>(v7968))
  t652 = (v7994 + v7842)
  t653 = extract<63:56>(v8094)
  t654 = extract<55:48>(v8094)
  t655 = extract<47:40>(v8094)
  t656 = extract<39:32>(v8094)
  t657 = extract<31:24>(v8094)
  t658 = extract<23:16>(v8094)
  t659 = extract<15:8>(v8094)
  t660 = extract<63:56>(v8567)
  t661 = extract<55:48>(v8567)
  t662 = extract<47:40>(v8567)
  t663 = extract<39:32>(v8567)
  t664 = extract<31:24>(v8567)
  t665 = extract<23:16>(v8567)
  t666 = extract<15:8>(v8567)
  t667 = extract<63:56>(v8571)
  t668 = extract<55:48>(v8571)
  t669 = extract<47:40>(v8571)
  t670 = extract<39:32>(v8571)
  t671 = extract<31:24>(v8571)
  t672 = extract<23:16>(v8571)
  t673 = extract<15:8>(v8571)
  t674 = extract<63:56>(v8591)
  t675 = extract<55:48>(v8591)
  t676 = extract<47:40>(v8591)
  t677 = extract<39:32>(v8591)
  t678 = extract<31:24>(v8591)
  t679 = extract<23:16>(v8591)
  t680 = extract<15:8>(v8591)
  t681 = extract<63:56>(v8587)
  t682 = extract<55:48>(v8587)
  t683 = extract<47:40>(v8587)
  t684 = extract<39:32>(v8587)
  t685 = extract<31:24>(v8587)
  t686 = extract<23:16>(v8587)
  t687 = extract<15:8>(v8587)
  t688 = extract<63:56>(v8545)
  t689 = extract<55:48>(v8545)
  t690 = extract<47:40>(v8545)
  t691 = extract<39:32>(v8545)
  t692 = extract<31:24>(v8545)
  t693 = extract<23:16>(v8545)
  t694 = extract<15:8>(v8545)
  t695 = extract<63:56>(v8601)
  t696 = extract<55:48>(v8601)
  t697 = extract<47:40>(v8601)
  t698 = extract<39:32>(v8601)
  t699 = extract<31:24>(v8601)
  t700 = extract<23:16>(v8601)
  t701 = extract<15:8>(v8601)
  t702 = extract<63:56>(v8579)
  t703 = extract<55:48>(v8579)
  t704 = extract<47:40>(v8579)
  t705 = extract<39:32>(v8579)
  t706 = extract<31:24>(v8579)
  t707 = extract<23:16>(v8579)
  t708 = extract<15:8>(v8579)
  t709 = extract<63:56>(v8727)
  t710 = extract<55:48>(v8727)
  t711 = extract<47:40>(v8727)
  t712 = extract<39:32>(v8727)
  t713 = extract<31:24>(v8727)
  t714 = extract<23:16>(v8727)
  t715 = extract<15:8>(v8727)
  t716 = extract<63:56>(v8729)
  t717 = extract<55:48>(v8729)
  t718 = extract<47:40>(v8729)
  t719 = extract<39:32>(v8729)
  t720 = extract<31:24>(v8729)
  t721 = extract<23:16>(v8729)
  t722 = extract<15:8>(v8729)
  t723 = extract<31:0>(v8869)
  t724 = -(v8916)
  t725 = extract<63:56>(v8573)
  t726 = extract<55:48>(v8573)
  t727 = extract<47:40>(v8573)
  t728 = extract<39:32>(v8573)
  t729 = extract<31:24>(v8573)
  t730 = extract<23:16>(v8573)
  t731 = extract<15:8>(v8573)
  t732 = extract<7:0>(v8997)
  t733 = (0x2 * extract<7:0>(v8997))
  t734 = (0x3 * extract<7:0>(v8997))
  t735 = (0x4 * extract<7:0>(v8997))
  t736 = (0x5 * extract<7:0>(v8997))
  t737 = (0x6 * extract<7:0>(v8997))
  t738 = (0x7 * extract<7:0>(v8997))
  t739 = (0x8 * extract<7:0>(v8997))
  t740 = (0x9 * extract<7:0>(v8997))
  t741 = (0xa * extract<7:0>(v8997))
  t742 = (0xb * extract<7:0>(v8997))
  t743 = (0xc * extract<7:0>(v8997))
  t744 = (0xd * extract<7:0>(v8997))
  t745 = (0xe * extract<7:0>(v8997))
  t746 = (0xf * extract<7:0>(v8997))
  t747 = (0x10 * extract<7:0>(v8997))
  t748 = (0x11 * extract<7:0>(v8997))
  t749 = (0x12 * extract<7:0>(v8997))
  t750 = (0x13 * extract<7:0>(v8997))
  t751 = (0x14 * extract<7:0>(v8997))
  t752 = (0x15 * extract<7:0>(v8997))
  t753 = (0x16 * extract<7:0>(v8997))
  t754 = (0x17 * extract<7:0>(v8997))
  t755 = (0x18 * extract<7:0>(v8997))
  t756 = (0x19 * extract<7:0>(v8997))
  t757 = (0x1a * extract<7:0>(v8997))
  t758 = (0x1b * extract<7:0>(v8997))
  t759 = (0x1c * extract<7:0>(v8997))
  t760 = (0x1d * extract<7:0>(v8997))
  t761 = (0x1e * extract<7:0>(v8997))
  t762 = (0x1f * extract<7:0>(v8997))
  t763 = (0x20 * extract<7:0>(v8997))
  t764 = (0x21 * extract<7:0>(v8997))
  t765 = (0x22 * extract<7:0>(v8997))
  t766 = (0x23 * extract<7:0>(v8997))
  t767 = (0x24 * extract<7:0>(v8997))
  t768 = (0x25 * extract<7:0>(v8997))
  t769 = (0x26 * extract<7:0>(v8997))
  t770 = (0x27 * extract<7:0>(v8997))
  t771 = (0x28 * extract<7:0>(v8997))
  t772 = (0x29 * extract<7:0>(v8997))
  t773 = (0x2a * extract<7:0>(v8997))
  t774 = (0x2b * extract<7:0>(v8997))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18018bd77: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813dc655: mov rbp, rsp
    rbp = v2809;

    // 0x1813dc65f: mov r8, qword ptr [r12 + 0x1b0]
    r8 = v2770;

    // 0x1813dc6ba: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x1813dc6ea: sub r9, rbx
    r9 = t1;

    // 0x1813dc70b: mov rsi, rdx
    rsi = v3006;

    // 0x1813dc712: lea rax, [rcx + r9]
    rax = t2;

    // 0x1813dc71a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1813dc725: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1813dc731: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1813dc73a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1813dc746: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1813dc74f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1813dc75b: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1813dc76a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1813dc779: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1813dc785: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1813dc794: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1813dc7b2: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1813dc7c1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1813dc7cd: mov rcx, r12
    rcx = v2673;

    // 0x1813dc7df: mov rdx, qword ptr [rcx + 0x198]
    rdx = v2729;

    // 0x1813dc7ed: mov rdx, qword ptr [rcx + 0x1a0]
    rdx = v2742;

    // 0x1813dc805: lea rcx, [rsi + rbx]
    rcx = t3;

    // 0x1813dc817: mov rsi, r10
    rsi = v3271;

    // 0x1813dc81a: xor rsi, rdx
    rsi = v3273;

    // 0x1813dc821: mov rcx, rsi
    rcx = v3284;

    // 0x1813dc828: mov rax, rsi
    rax = v3284;

    // 0x1813dc843: mov r11, r10
    r11 = v3271;

    // 0x1813dc846: xor r11, rsi
    r11 = v3324;

    // 0x1813dc84d: mov rcx, r11
    rcx = v3335;

    // 0x1813dc854: mov rdx, r11
    rdx = v3335;

    // 0x1813dc85b: shr rdx, cl
    rdx = v3350;

    // 0x1813dc872: mov r11, r10
    r11 = v3271;

    // 0x1813dc875: xor r11, rsi
    r11 = v3382;

    // 0x1813dc87c: mov rcx, r11
    rcx = v3393;

    // 0x1813dc883: mov r15, r11
    r15 = v3393;

    // 0x1813dc8be: mov r11, r10
    r11 = v3271;

    // 0x1813dc8c1: xor r11, rsi
    r11 = v3465;

    // 0x1813dc8c8: mov rcx, r11
    rcx = v3476;

    // 0x1813dc8cf: mov r15, r11
    r15 = v3476;

    // 0x1813dc914: sub r11, rbx
    r11 = t4;

    // 0x1813dc91e: mov r8, r10
    r8 = v3271;

    // 0x1813dc925: mov r13, r10
    r13 = v3271;

    // 0x1813dc9ab: add rcx, rbx
    rcx = t5;

    // 0x1813dc9ae: add rcx, r15
    rcx = t6;

    // 0x1813dc9b1: mov r13, rcx
    r13 = v3813;

    // 0x1813dc9bb: add rdi, r9
    rdi = t7;

    // 0x1813dc9c8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2831;

    // 0x1813dc9cf: sub r9, r15
    r9 = t8;

    // 0x1813dc9dc: add rcx, r9
    rcx = t9;

    // 0x1813dc9df: add r15, rbx
    r15 = t10;

    // 0x1813dc9e2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2960;

    // 0x1813dc9ea: add r15, rcx
    r15 = v3871;

    // 0x1813dc9ed: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3256;

    // 0x1813dc9fb: mov r8, qword ptr [rbp - 0x50]
    r8 = v3098;

    // 0x1813dc9ff: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3243;

    // 0x1813dca06: sub r8, rcx
    r8 = t11;

    // 0x1813dca26: add rdx, rcx
    rdx = v3949;

    // 0x1813dca29: mov r8, rdx
    r8 = v3957;

    // 0x1813dca46: imul r11, rax
    r11 = v3561;

    // 0x1813dca4a: sub rdi, r11
    rdi = t12;

    // 0x1813dca51: add r11, r13
    r11 = t13;

    // 0x1813dca73: mov r11, rsi
    r11 = v3844;

    // 0x1813dca76: mov rax, qword ptr [rbp - 0x80]
    rax = v3137;

    // 0x1813dca84: mov r9, qword ptr [rbp - 0x20]
    r9 = v2985;

    // 0x1813dca8e: mov rsi, rdx
    rsi = v4082;

    // 0x1813dcaa5: add r10, rdx
    r10 = v4106;

    // 0x1813dcab7: add rdi, r8
    rdi = v3965;

    // 0x1813dcad0: mov r8, rcx
    r8 = v4047;

    // 0x1813dcaea: or rdx, r8
    rdx = v4195;

    // 0x1813dcb0c: or rax, rcx
    rax = v4282;

    // 0x1813dcb1d: mov rax, qword ptr [rbp - 0xa0]
    rax = v3189;

    // 0x1813dcb24: mov rdi, rax
    rdi = v4318;

    // 0x1813dcb27: xor rdi, rsi
    rdi = t14;

    // 0x1813dcb2a: imul rdi, rsi
    rdi = t15;

    // 0x1813dcb2e: mov rcx, rdi
    rcx = v4329;

    // 0x1813dcb31: shr rcx, 0x3c
    rcx = t16;

    // 0x1813dcb35: mov rdx, rdi
    rdx = v4329;

    // 0x1813dcb38: shr rdx, 0x20
    rdx = t17;

    // 0x1813dcb3c: shr rdx, cl
    rdx = t18;

    // 0x1813dcb3f: xor rdx, rdi
    rdx = t19;

    // 0x1813dcb4c: mov r9, rax
    r9 = v4318;

    // 0x1813dcb4f: mov r15, rax
    r15 = v4318;

    // 0x1813dcb52: xor r9, r8
    r9 = t20;

    // 0x1813dcb55: imul r9, r8
    r9 = t21;

    // 0x1813dcb59: mov rcx, r9
    rcx = v4378;

    // 0x1813dcb5c: shr rcx, 0x3c
    rcx = t22;

    // 0x1813dcb60: mov rdi, r9
    rdi = v4378;

    // 0x1813dcb63: shr rdi, 0x20
    rdi = t23;

    // 0x1813dcb67: shr rdi, cl
    rdi = t24;

    // 0x1813dcb6a: imul rdx, rsi
    rdx = t25;

    // 0x1813dcb6e: xor rdi, r9
    rdi = t26;

    // 0x1813dcb71: imul rdi, r8
    rdi = t27;

    // 0x1813dcb75: xor rdx, rdi
    rdx = t28;

    // 0x1813dcb82: mov r9, rax
    r9 = v4318;

    // 0x1813dcb85: xor r9, r8
    r9 = t29;

    // 0x1813dcb88: imul r9, r8
    r9 = t30;

    // 0x1813dcb8c: mov rcx, r9
    rcx = v4440;

    // 0x1813dcb8f: shr rcx, 0x3c
    rcx = t31;

    // 0x1813dcb93: mov r10, r9
    r10 = v4440;

    // 0x1813dcb96: shr r10, 0x20
    r10 = t32;

    // 0x1813dcb9a: shr r10, cl
    r10 = t33;

    // 0x1813dcba7: add rsi, rdx
    rsi = t34;

    // 0x1813dcbaa: xor r10, r9
    r10 = t35;

    // 0x1813dcbad: imul r10, r8
    r10 = t36;

    // 0x1813dcbb1: xor r10, rdi
    r10 = t37;

    // 0x1813dcbbe: xor r8, r10
    r8 = t38;

    // 0x1813dcbcb: mov r9, rax
    r9 = v4318;

    // 0x1813dcbce: xor r9, rdx
    r9 = t39;

    // 0x1813dcbd1: imul r9, rdx
    r9 = t40;

    // 0x1813dcbd5: mov rcx, r9
    rcx = v4517;

    // 0x1813dcbd8: shr rcx, 0x3c
    rcx = t41;

    // 0x1813dcbdc: mov r10, r9
    r10 = v4517;

    // 0x1813dcbdf: shr r10, 0x20
    r10 = t42;

    // 0x1813dcbe3: shr r10, cl
    r10 = t43;

    // 0x1813dcbe6: xor r10, r9
    r10 = t44;

    // 0x1813dcbe9: imul r10, rdx
    r10 = t45;

    // 0x1813dcbed: xor r10, rdi
    r10 = t46;

    // 0x1813dcbfa: xor rcx, r10
    rcx = t47;

    // 0x1813dcbff: or rcx, r8
    rcx = t48;

    // 0x1813dcc02: sete dl
    rdx = t49;

    // 0x1813dcc0f: mov r9, rax
    r9 = v4318;

    // 0x1813dcc12: xor r9, r8
    r9 = t50;

    // 0x1813dcc15: imul r9, r8
    r9 = t51;

    // 0x1813dcc19: mov rcx, r9
    rcx = v4600;

    // 0x1813dcc1c: shr rcx, 0x3c
    rcx = t52;

    // 0x1813dcc20: mov r10, r9
    r10 = v4600;

    // 0x1813dcc23: shr r10, 0x20
    r10 = t53;

    // 0x1813dcc27: shr r10, cl
    r10 = t54;

    // 0x1813dcc2a: xor r10, r9
    r10 = t55;

    // 0x1813dcc2d: imul r10, r8
    r10 = t56;

    // 0x1813dcc31: xor r10, rdi
    r10 = t57;

    // 0x1813dcc46: sete al
    rax = t58;

    // 0x1813dcc49: and eax, edx
    rax = t59;

    // 0x1813dcc52: imul rsi, rax
    rsi = t60;

    // 0x1813dcc60: mov rax, r11
    rax = v4058;

    // 0x1813dcc87: mov r9, r12
    r9 = v3228;

    // 0x1813dcc8a: xor r9, r8
    r9 = v4719;

    // 0x1813dcc91: mov rcx, r9
    rcx = v4730;

    // 0x1813dcc98: mov rdx, r9
    rdx = v4730;

    // 0x1813dccb3: mov r10, r12
    r10 = v3228;

    // 0x1813dccb6: xor r10, r9
    r10 = v4770;

    // 0x1813dccbd: mov rcx, r10
    rcx = v4781;

    // 0x1813dccc4: mov r8, r10
    r8 = v4781;

    // 0x1813dccef: mov rdx, r12
    rdx = v3228;

    // 0x1813dccf2: xor rdx, r9
    rdx = v4837;

    // 0x1813dccf9: mov rcx, rdx
    rcx = v4848;

    // 0x1813dcd00: mov r10, rdx
    r10 = v4848;

    // 0x1813dcd34: sub r10, rsi
    r10 = t61;

    // 0x1813dcd37: imul r10, rax
    r10 = v4924;

    // 0x1813dcd4b: mov rbx, r12
    rbx = v3228;

    // 0x1813dcd4e: xor rbx, r11
    rbx = v4945;

    // 0x1813dcd55: mov rcx, rbx
    rcx = v4956;

    // 0x1813dcd5c: mov r14, rbx
    r14 = v4956;

    // 0x1813dcd93: xor r12, rdi
    r12 = v5031;

    // 0x1813dcd9a: mov rcx, r12
    rcx = v5040;

    // 0x1813dcda1: mov r11, r12
    r11 = v5040;

    // 0x1813dcdc5: add r10, rsi
    r10 = t62;

    // 0x1813dcdc8: mov rcx, r11
    rcx = v5098;

    // 0x1813dcdcb: sub rcx, r10
    rcx = t63;

    // 0x1813dcdd8: add r14, rcx
    r14 = t64;

    // 0x1813dcddf: add r14, r10
    r14 = v5116;

    // 0x1813dcdec: mov rdx, r15
    rdx = v4369;

    // 0x1813dcdef: xor rdx, r8
    rdx = t65;

    // 0x1813dcdf2: imul rdx, r8
    rdx = t66;

    // 0x1813dcdf6: mov rcx, rdx
    rcx = v5167;

    // 0x1813dcdf9: shr rcx, 0x3c
    rcx = t67;

    // 0x1813dcdfd: mov rdi, rdx
    rdi = v5167;

    // 0x1813dce00: shr rdi, 0x20
    rdi = t68;

    // 0x1813dce04: shr rdi, cl
    rdi = t69;

    // 0x1813dce07: xor rdi, rdx
    rdi = t70;

    // 0x1813dce14: mov r11, r15
    r11 = v4369;

    // 0x1813dce17: xor r11, r10
    r11 = t71;

    // 0x1813dce1a: imul r11, r10
    r11 = t72;

    // 0x1813dce1e: mov rcx, r11
    rcx = v5214;

    // 0x1813dce21: shr rcx, 0x3c
    rcx = t73;

    // 0x1813dce25: mov rdx, r11
    rdx = v5214;

    // 0x1813dce28: shr rdx, 0x20
    rdx = t74;

    // 0x1813dce2c: shr rdx, cl
    rdx = t75;

    // 0x1813dce2f: imul rdi, r8
    rdi = t76;

    // 0x1813dce33: xor rdx, r11
    rdx = t77;

    // 0x1813dce36: imul rdx, r10
    rdx = t78;

    // 0x1813dce3a: xor rdi, rdx
    rdi = t79;

    // 0x1813dce47: mov r10, r15
    r10 = v4369;

    // 0x1813dce4a: xor r10, r8
    r10 = t80;

    // 0x1813dce4d: imul r10, r8
    r10 = t81;

    // 0x1813dce51: mov rcx, r10
    rcx = v5276;

    // 0x1813dce54: shr rcx, 0x3c
    rcx = t82;

    // 0x1813dce58: mov r11, r10
    r11 = v5276;

    // 0x1813dce5b: shr r11, 0x20
    r11 = t83;

    // 0x1813dce5f: shr r11, cl
    r11 = t84;

    // 0x1813dce6c: xor rax, rdi
    rax = t85;

    // 0x1813dce6f: mov rbx, rax
    rbx = v5307;

    // 0x1813dce79: xor r11, r10
    r11 = t86;

    // 0x1813dce7c: imul r11, r8
    r11 = t87;

    // 0x1813dce80: xor r11, rdx
    r11 = t88;

    // 0x1813dce8d: xor rax, r11
    rax = t89;

    // 0x1813dcea1: mov r8, r15
    r8 = v4369;

    // 0x1813dcea4: xor r8, rdi
    r8 = t90;

    // 0x1813dcea7: imul r8, rdi
    r8 = t91;

    // 0x1813dceab: mov rcx, r8
    rcx = v5376;

    // 0x1813dceae: shr rcx, 0x3c
    rcx = t92;

    // 0x1813dceb2: mov r10, r8
    r10 = v5376;

    // 0x1813dceb5: shr r10, 0x20
    r10 = t93;

    // 0x1813dceb9: shr r10, cl
    r10 = t94;

    // 0x1813dcebc: xor r10, r8
    r10 = t95;

    // 0x1813dcebf: imul r10, rdi
    r10 = t96;

    // 0x1813dcec3: xor r10, rdx
    r10 = t97;

    // 0x1813dced0: xor r13, r10
    r13 = t98;

    // 0x1813dcedd: sub r9, r14
    r9 = t99;

    // 0x1813dcee0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2831;

    // 0x1813dceeb: mov rcx, rax
    rcx = v5347;

    // 0x1813dceee: or rcx, rbx
    rcx = t100;

    // 0x1813dcef1: or rcx, r13
    rcx = t101;

    // 0x1813dcef4: setne bl
    rbx = t102;

    // 0x1813dcf01: mov r8, qword ptr [rbp - 0x58]
    r8 = v3202;

    // 0x1813dcf05: mov r11, r8
    r11 = v5475;

    // 0x1813dcf08: xor r11, r10
    r11 = v5473;

    // 0x1813dcf0f: mov rcx, r11
    rcx = v5486;

    // 0x1813dcf16: mov rdx, r11
    rdx = v5486;

    // 0x1813dcf2a: mov rax, r8
    rax = v5475;

    // 0x1813dcf2d: xor rax, r15
    rax = v5515;

    // 0x1813dcf34: mov rcx, rax
    rcx = v5526;

    // 0x1813dcf3b: mov r12, rax
    r12 = v5526;

    // 0x1813dcf53: and sil, bl
    rsi = t103;

    // 0x1813dcf61: movzx eax, sil
    rax = t104;

    // 0x1813dcf65: and eax, dword ptr [rbp - 0x38]
    rax = t105;

    // 0x1813dcf6f: or rax, rcx
    rax = t106;

    // 0x1813dcf76: imul r9, rax
    r9 = t107;

    // 0x1813dcfa4: mov r10, r8
    r10 = v5475;

    // 0x1813dcfa7: xor r10, rax
    r10 = v5689;

    // 0x1813dcfae: mov rcx, r10
    rcx = v5700;

    // 0x1813dcfb5: mov r11, r10
    r11 = v5700;

    // 0x1813dcfd6: mov rsi, rax
    rsi = v5749;

    // 0x1813dcfe0: mov rax, r8
    rax = v5475;

    // 0x1813dcfed: xor rax, r8
    rax = v5771;

    // 0x1813dcff4: mov rcx, rax
    rcx = v5780;

    // 0x1813dcffb: mov r10, rax
    r10 = v5780;

    // 0x1813dd038: mov r8, qword ptr [rbp - 0x30]
    r8 = v2831;

    // 0x1813dd053: lea rax, [r14 + r9]
    rax = t108;

    // 0x1813dd068: sub rdi, rax
    rdi = t109;

    // 0x1813dd07d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3046;

    // 0x1813dd084: lea r15d, [rdx + rcx]
    r15 = t110;

    // 0x1813dd088: and r15d, esi
    r15 = t111;

    // 0x1813dd08b: mov r9, rdx
    r9 = v5951;

    // 0x1813dd08e: shr r9, 0x18
    r9 = t112;

    // 0x1813dd092: mov r11, rcx
    r11 = v5936;

    // 0x1813dd0a4: seta bl
    rbx = t113;

    // 0x1813dd0a7: add r9d, ebx
    r9 = t114;

    // 0x1813dd0aa: add r11d, r9d
    r11 = t115;

    // 0x1813dd0ad: mov eax, r11d
    rax = t115;

    // 0x1813dd0b0: shl r11, 0x18
    r11 = t116;

    // 0x1813dd0b4: or r15, r11
    r15 = t117;

    // 0x1813dd0b7: mov r11, rdx
    r11 = v5951;

    // 0x1813dd0ba: shr r11, 0x30
    r11 = t118;

    // 0x1813dd0c2: add ecx, r11d
    rcx = t119;

    // 0x1813dd0c5: and eax, esi
    rax = t120;

    // 0x1813dd0cd: seta r11b
    r11 = t121;

    // 0x1813dd0da: sete al
    rax = t122;

    // 0x1813dd0dd: and eax, ebx
    rax = t123;

    // 0x1813dd0df: or eax, r11d
    rax = t124;

    // 0x1813dd0e2: add eax, ecx
    rax = t125;

    // 0x1813dd0e4: shl rax, 0x30
    rax = t126;

    // 0x1813dd0f2: mov rdx, r15
    rdx = v6035;

    // 0x1813dd0f5: and rdx, rcx
    rdx = t127;

    // 0x1813dd0f8: or rdx, rax
    rdx = t128;

    // 0x1813dd105: mov r11, rdx
    r11 = v6151;

    // 0x1813dd108: mov rbx, rdx
    rbx = v6151;

    // 0x1813dd10b: xor r11, r10
    r11 = t129;

    // 0x1813dd10e: imul r11, r10
    r11 = t130;

    // 0x1813dd112: mov rcx, r11
    rcx = v6171;

    // 0x1813dd115: shr rcx, 0x3c
    rcx = t131;

    // 0x1813dd119: mov r9, r11
    r9 = v6171;

    // 0x1813dd11c: shr r9, 0x20
    r9 = t132;

    // 0x1813dd120: shr r9, cl
    r9 = t133;

    // 0x1813dd12d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4114;

    // 0x1813dd138: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4298;

    // 0x1813dd140: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4133;

    // 0x1813dd148: xor r9, r11
    r9 = t134;

    // 0x1813dd14b: imul r9, r10
    r9 = t135;

    // 0x1813dd159: mov rdx, rbx
    rdx = v6162;

    // 0x1813dd15c: xor rbx, r11
    rbx = t136;

    // 0x1813dd15f: imul rbx, r11
    rbx = t137;

    // 0x1813dd163: mov rcx, rbx
    rcx = v6245;

    // 0x1813dd166: shr rcx, 0x3c
    rcx = t138;

    // 0x1813dd16a: mov r10, rbx
    r10 = v6245;

    // 0x1813dd16d: shr r10, 0x20
    r10 = t139;

    // 0x1813dd171: shr r10, cl
    r10 = t140;

    // 0x1813dd174: xor r10, rbx
    r10 = t141;

    // 0x1813dd177: imul r10, r11
    r10 = t142;

    // 0x1813dd17b: xor r9, r10
    r9 = t143;

    // 0x1813dd188: mov rbx, rdx
    rbx = v6236;

    // 0x1813dd18b: xor rbx, r11
    rbx = t144;

    // 0x1813dd18e: imul rbx, r11
    rbx = t145;

    // 0x1813dd192: mov rcx, rbx
    rcx = v6303;

    // 0x1813dd195: shr rcx, 0x3c
    rcx = t146;

    // 0x1813dd199: mov r15, rbx
    r15 = v6303;

    // 0x1813dd19c: shr r15, 0x20
    r15 = t147;

    // 0x1813dd1a0: shr r15, cl
    r15 = t148;

    // 0x1813dd1ad: xor rcx, r9
    rcx = t149;

    // 0x1813dd1b0: xor r15, rbx
    r15 = t150;

    // 0x1813dd1b3: imul r15, r11
    r15 = t151;

    // 0x1813dd1b7: xor r15, r10
    r15 = t152;

    // 0x1813dd1c4: xor r9, r15
    r9 = t153;

    // 0x1813dd1c7: or r9, rcx
    r9 = t154;

    // 0x1813dd1ca: sete bl
    rbx = t155;

    // 0x1813dd1d7: mov r15, rdx
    r15 = v6236;

    // 0x1813dd1e1: mov r11, rdx
    r11 = v6236;

    // 0x1813dd1e4: xor r11, r9
    r11 = t156;

    // 0x1813dd1e7: imul r11, r9
    r11 = t157;

    // 0x1813dd1eb: mov rcx, r11
    rcx = v6401;

    // 0x1813dd1ee: shr rcx, 0x3c
    rcx = t158;

    // 0x1813dd1f2: mov r12, r11
    r12 = v6401;

    // 0x1813dd1f5: shr r12, 0x20
    r12 = t159;

    // 0x1813dd1f9: shr r12, cl
    r12 = t160;

    // 0x1813dd1fc: xor r12, r11
    r12 = t161;

    // 0x1813dd1ff: imul r12, r9
    r12 = t162;

    // 0x1813dd208: xor r12, r10
    r12 = t163;

    // 0x1813dd21a: sete sil
    rsi = t164;

    // 0x1813dd228: mov rbx, r15
    rbx = v6379;

    // 0x1813dd22b: xor rbx, r9
    rbx = t165;

    // 0x1813dd22e: imul rbx, r9
    rbx = t166;

    // 0x1813dd232: mov rcx, rbx
    rcx = v6487;

    // 0x1813dd235: shr rcx, 0x3c
    rcx = t167;

    // 0x1813dd239: mov r11, rbx
    r11 = v6487;

    // 0x1813dd23c: shr r11, 0x20
    r11 = t168;

    // 0x1813dd240: shr r11, cl
    r11 = t169;

    // 0x1813dd248: xor r11, rbx
    r11 = t170;

    // 0x1813dd24b: imul r11, r9
    r11 = t171;

    // 0x1813dd24f: xor r11, r10
    r11 = t172;

    // 0x1813dd256: mov rcx, r11
    rcx = v6536;

    // 0x1813dd259: sub rcx, qword ptr [rbp - 0xd8]
    rcx = t173;

    // 0x1813dd260: sub rcx, rdi
    rcx = v6556;

    // 0x1813dd26d: add r9, rcx
    r9 = t174;

    // 0x1813dd270: add r14, qword ptr [rbp - 0xd0]
    r14 = t175;

    // 0x1813dd277: add r14, qword ptr [rbp - 0xe0]
    r14 = t176;

    // 0x1813dd27e: add r14, rdi
    r14 = v6590;

    // 0x1813dd28b: add rcx, r14
    rcx = t177;

    // 0x1813dd292: mov r15, rsi
    r15 = v6518;

    // 0x1813dd295: add rcx, r9
    rcx = v6608;

    // 0x1813dd29c: or r13, qword ptr [rbp - 0xf0]
    r13 = t178;

    // 0x1813dd2a3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3059;

    // 0x1813dd2a7: mov r9, qword ptr [rbp - 0x150]
    r9 = v3111;

    // 0x1813dd2ae: sub rdi, r9
    rdi = t179;

    // 0x1813dd2c0: or r13, qword ptr [rbp - 0xf8]
    r13 = t180;

    // 0x1813dd2c7: sete bl
    rbx = t181;

    // 0x1813dd2ca: or bl, dl
    rbx = t181;

    // 0x1813dd2cc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4006;

    // 0x1813dd2d2: or dl, bl
    rdx = t182;

    // 0x1813dd2d4: and dl, cl
    rdx = t183;

    // 0x1813dd2d6: movzx ebx, dl
    rbx = t184;

    // 0x1813dd2d9: and ebx, 1
    rbx = t185;

    // 0x1813dd2dc: mov r10, qword ptr [rbp - 0x60]
    r10 = v5891;

    // 0x1813dd2e0: or rbx, r10
    rbx = v6719;

    // 0x1813dd2e3: or rbx, r15
    rbx = v6728;

    // 0x1813dd2e6: mov rdx, rdi
    rdx = v6652;

    // 0x1813dd2e9: imul rdx, rbx
    rdx = t186;

    // 0x1813dd2ed: add rdx, r9
    rdx = t187;

    // 0x1813dd30e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3085;

    // 0x1813dd312: mov r9, qword ptr [rbp - 0x158]
    r9 = v3176;

    // 0x1813dd319: sub rdx, r9
    rdx = t188;

    // 0x1813dd31c: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4662;

    // 0x1813dd323: or rdi, qword ptr [rbp - 0xb0]
    rdi = t189;

    // 0x1813dd32a: mov r14, qword ptr [rbp - 0x98]
    r14 = v5069;

    // 0x1813dd331: or rdi, r14
    rdi = v6800;

    // 0x1813dd334: imul rdi, rdx
    rdi = t190;

    // 0x1813dd338: mov r8, rcx
    r8 = v6778;

    // 0x1813dd33b: mov r12, rcx
    r12 = v6778;

    // 0x1813dd345: add r9, rdi
    r9 = t191;

    // 0x1813dd348: sub rax, r9
    rax = t192;

    // 0x1813dd34b: imul rax, qword ptr [rbp - 0x28]
    rax = t193;

    // 0x1813dd350: add r9, rax
    r9 = t194;

    // 0x1813dd353: sub r8, rdi
    r8 = t195;

    // 0x1813dd356: sub r8, rax
    r8 = t196;

    // 0x1813dd359: add rax, rdi
    rax = t197;

    // 0x1813dd35c: mov rcx, rdx
    rcx = v6790;

    // 0x1813dd35f: sub rcx, rax
    rcx = t198;

    // 0x1813dd366: add r9, r8
    r9 = v6863;

    // 0x1813dd369: sub rcx, r8
    rcx = v6897;

    // 0x1813dd370: add rcx, r9
    rcx = v6909;

    // 0x1813dd377: mov rax, qword ptr [rbp - 0x140]
    rax = v3932;

    // 0x1813dd37e: add rax, qword ptr [rbp - 0x90]
    rax = v3243;

    // 0x1813dd3a1: mov rax, qword ptr [rbp - 0x50]
    rax = v3098;

    // 0x1813dd3a5: imul rdi, rax
    rdi = t199;

    // 0x1813dd3a9: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3957;

    // 0x1813dd3b0: lea r10, [rdx + rax]
    r10 = t200;

    // 0x1813dd3bb: mov r9, rax
    r9 = v6985;

    // 0x1813dd3be: or r9, r14
    r9 = v6807;

    // 0x1813dd3c1: mov rcx, r14
    rcx = v6807;

    // 0x1813dd3c8: mov r8, qword ptr [rbp - 0x138]
    r8 = v4148;

    // 0x1813dd3cf: sub r8, r10
    r8 = v7007;

    // 0x1813dd3d2: mov r14, qword ptr [rbp - 0x128]
    r14 = v3813;

    // 0x1813dd3d9: add r14, rdx
    r14 = t201;

    // 0x1813dd3dc: sub r14, r10
    r14 = v7019;

    // 0x1813dd3df: add rdi, rdx
    rdi = t202;

    // 0x1813dd3e6: sub rsi, r10
    rsi = v7043;

    // 0x1813dd3e9: sub rdi, r10
    rdi = v7035;

    // 0x1813dd3ec: add r11, r10
    r11 = v6960;

    // 0x1813dd3ef: mov rdx, r8
    rdx = v7009;

    // 0x1813dd3f2: mov r13, qword ptr [rbp - 0x100]
    r13 = v5584;

    // 0x1813dd3f9: imul rdx, r13
    rdx = v7069;

    // 0x1813dd3fd: sub r14, rdx
    r14 = t203;

    // 0x1813dd403: sub rdi, rdx
    rdi = t204;

    // 0x1813dd409: mov r12, qword ptr [rbp - 0x108]
    r12 = v5602;

    // 0x1813dd410: imul r14, r12
    r14 = t205;

    // 0x1813dd414: sub rsi, r14
    rsi = t206;

    // 0x1813dd417: sub rdi, r14
    rdi = t207;

    // 0x1813dd41a: add r11, r14
    r11 = v7111;

    // 0x1813dd41d: mov r10, qword ptr [rbp - 0x60]
    r10 = v5891;

    // 0x1813dd425: sub rdi, rsi
    rdi = v7123;

    // 0x1813dd428: add r11, rsi
    r11 = v7131;

    // 0x1813dd42f: add r11, rdi
    r11 = v7153;

    // 0x1813dd43c: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3072;

    // 0x1813dd451: mov r8, qword ptr [rbp - 0x160]
    r8 = v3124;

    // 0x1813dd458: add rdi, r8
    rdi = t208;

    // 0x1813dd45b: add rdi, rsi
    rdi = t209;

    // 0x1813dd45e: or rax, r13
    rax = v7071;

    // 0x1813dd461: or rax, r10
    rax = v7201;

    // 0x1813dd464: or rax, rcx
    rax = v7208;

    // 0x1813dd467: or rax, r12
    rax = t210;

    // 0x1813dd485: or rax, r15
    rax = v7222;

    // 0x1813dd48c: imul rdi, rax
    rdi = t211;

    // 0x1813dd490: add rcx, rdi
    rcx = t212;

    // 0x1813dd497: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3150;

    // 0x1813dd49e: sub rcx, r8
    rcx = t213;

    // 0x1813dd4a1: imul rcx, rbx
    rcx = t214;

    // 0x1813dd4a5: add rcx, r8
    rcx = t215;

    // 0x1813dd4af: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3163;

    // 0x1813dd4b6: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3046;

    // 0x1813dd4bd: sub rdx, rdi
    rdx = t216;

    // 0x1813dd4c2: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5829;

    // 0x1813dd4d3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5676;

    // 0x1813dd4d9: or rsi, qword ptr [rbp - 0x170]
    rsi = v2859;

    // 0x1813dd4e0: or rsi, r15
    rsi = v7358;

    // 0x1813dd4e3: imul rsi, rdx
    rsi = v7323;

    // 0x1813dd4e7: add rsi, rdi
    rsi = t217;

    // 0x1813dd4fc: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3189;

    // 0x1813dd503: sub rdx, rcx
    rdx = t218;

    // 0x1813dd510: add rdi, rdx
    rdi = t219;

    // 0x1813dd513: imul rdi, rax
    rdi = t220;

    // 0x1813dd524: add r15, rdi
    r15 = t221;

    // 0x1813dd527: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3202;

    // 0x1813dd52b: mov r14, rdx
    r14 = v7446;

    // 0x1813dd52e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3230;

    // 0x1813dd54f: lea r13, [rax + rdi]
    r13 = v7466;

    // 0x1813dd553: mov rcx, rdx
    rcx = v7446;

    // 0x1813dd556: add rcx, r13
    rcx = v7474;

    // 0x1813dd55d: mov r8, rcx
    r8 = v7486;

    // 0x1813dd56a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6236;

    // 0x1813dd571: mov rdx, rsi
    rdx = v7494;

    // 0x1813dd574: xor rdx, r12
    rdx = t222;

    // 0x1813dd577: imul rdx, r12
    rdx = t223;

    // 0x1813dd57b: mov rcx, rdx
    rcx = v7505;

    // 0x1813dd57e: shr rcx, 0x3c
    rcx = t224;

    // 0x1813dd582: mov r9, rdx
    r9 = v7505;

    // 0x1813dd585: shr r9, 0x20
    r9 = t225;

    // 0x1813dd589: shr r9, cl
    r9 = t226;

    // 0x1813dd590: add rdi, rax
    rdi = v7534;

    // 0x1813dd593: xor r9, rdx
    r9 = t227;

    // 0x1813dd596: imul r9, r12
    r9 = t228;

    // 0x1813dd5a4: mov rdx, rsi
    rdx = v7494;

    // 0x1813dd5a7: xor rdx, rax
    rdx = t229;

    // 0x1813dd5aa: imul rdx, rax
    rdx = t230;

    // 0x1813dd5ae: mov rcx, rdx
    rcx = v7572;

    // 0x1813dd5b1: mov rsi, rdx
    rsi = v7572;

    // 0x1813dd5b4: shr rcx, 0x3c
    rcx = t231;

    // 0x1813dd5b8: shr rdx, 0x20
    rdx = t232;

    // 0x1813dd5bc: shr rdx, cl
    rdx = t233;

    // 0x1813dd5bf: xor rdx, rsi
    rdx = t234;

    // 0x1813dd5c2: imul rdx, rax
    rdx = t235;

    // 0x1813dd5c6: xor rdx, r9
    rdx = t236;

    // 0x1813dd5d3: xor rax, rdx
    rax = t237;

    // 0x1813dd5e0: add rcx, rax
    rcx = t238;

    // 0x1813dd5e7: sub r13, r8
    r13 = v7474;

    // 0x1813dd5ea: mov rax, qword ptr [rbp - 0x10]
    rax = v4298;

    // 0x1813dd5f1: imul rax, qword ptr [rbp - 0x28]
    rax = t239;

    // 0x1813dd5fa: sub rdi, r8
    rdi = v7542;

    // 0x1813dd5fd: sub rdi, rax
    rdi = t240;

    // 0x1813dd604: sub r13, rax
    r13 = t241;

    // 0x1813dd607: sub r13, rdi
    r13 = v7702;

    // 0x1813dd60a: mov r8, qword ptr [rbp - 0x80]
    r8 = v3137;

    // 0x1813dd619: lea edx, [rcx + r8]
    rdx = t242;

    // 0x1813dd61d: and edx, ebx
    rdx = t243;

    // 0x1813dd61f: mov rax, r8
    rax = v7718;

    // 0x1813dd631: mov r9, rcx
    r9 = v7630;

    // 0x1813dd634: shr r9, 0x18
    r9 = t244;

    // 0x1813dd63d: seta bl
    rbx = t245;

    // 0x1813dd640: add r9d, ebx
    r9 = t246;

    // 0x1813dd643: add eax, r9d
    rax = t247;

    // 0x1813dd646: and esi, eax
    rsi = t248;

    // 0x1813dd648: shl rax, 0x18
    rax = t249;

    // 0x1813dd64c: or rdx, rax
    rdx = t250;

    // 0x1813dd653: shr rcx, 0x30
    rcx = t251;

    // 0x1813dd657: add ecx, r8d
    rcx = t252;

    // 0x1813dd65f: mov r12, qword ptr [rbp - 0x178]
    r12 = v2673;

    // 0x1813dd666: mov r10, qword ptr [rbp - 0x48]
    r10 = v6622;

    // 0x1813dd66e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6748;

    // 0x1813dd677: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6929;

    // 0x1813dd688: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7267;

    // 0x1813dd694: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7300;

    // 0x1813dd6a3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7376;

    // 0x1813dd6b7: seta al
    rax = t253;

    // 0x1813dd6c4: sete r8b
    r8 = t254;

    // 0x1813dd6c8: and r8d, ebx
    r8 = t255;

    // 0x1813dd6cb: or r8d, eax
    r8 = t256;

    // 0x1813dd6ce: add r8d, ecx
    r8 = t257;

    // 0x1813dd6db: and rdx, rax
    rdx = t258;

    // 0x1813dd6de: shl r8, 0x30
    r8 = t259;

    // 0x1813dd6e2: or rdx, r8
    rdx = t260;

    // 0x1813dd6ef: imul rax, rdx
    rax = t261;

    // 0x1813dd6f3: add rax, r13
    rax = t262;

    // 0x1813dd6f6: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3230;

    // 0x1813dd6fd: add r14, rdx
    r14 = v8048;

    // 0x1813dd70e: add rcx, qword ptr [rbp - 0x58]
    rcx = v8060;

    // 0x1813dd712: add rcx, qword ptr [rbp - 0x10]
    rcx = t263;

    // 0x1813dd716: add rcx, rdi
    rcx = v8072;

    // 0x1813dd719: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6620;

    // 0x1813dd721: add rcx, rax
    rcx = v8080;

    // 0x1813dd72c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3033;

    // 0x1813dd733: mov rcx, rdx
    rcx = v8048;

    // 0x1813dd754: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3072;

    // 0x1813dd75b: mov rdx, rdi
    rdx = v8144;

    // 0x1813dd764: mov r9, qword ptr [rbp - 0x98]
    r9 = v5069;

    // 0x1813dd76f: sub rdx, rax
    rdx = v8156;

    // 0x1813dd77f: mov r11, qword ptr [rbp - 0x60]
    r11 = v5891;

    // 0x1813dd787: add rcx, rax
    rcx = v8166;

    // 0x1813dd78a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6536;

    // 0x1813dd78e: sub rdx, rcx
    rdx = v8202;

    // 0x1813dd79b: add rax, rdx
    rax = t264;

    // 0x1813dd79e: add rcx, rsi
    rcx = v8113;

    // 0x1813dd7b2: add rdx, rax
    rdx = v8232;

    // 0x1813dd7c7: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4662;

    // 0x1813dd7ce: imul rax, r8
    rax = t265;

    // 0x1813dd7d2: add rax, rdi
    rax = t266;

    // 0x1813dd7d9: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3243;

    // 0x1813dd7f4: add rdx, rdi
    rdx = v8281;

    // 0x1813dd825: imul rcx, r8
    rcx = t267;

    // 0x1813dd833: add rdx, rcx
    rdx = t268;

    // 0x1813dd836: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v8361;

    // 0x1813dd83e: sub rcx, rdx
    rcx = t269;

    // 0x1813dd84b: add rsi, rcx
    rsi = t270;

    // 0x1813dd852: sub rcx, rsi
    rcx = v8373;

    // 0x1813dd85f: add rdi, rcx
    rdi = t271;

    // 0x1813dd862: imul rdi, qword ptr [rbp - 0x28]
    rdi = t272;

    // 0x1813dd867: sub rcx, rdi
    rcx = t273;

    // 0x1813dd874: add r8, rcx
    r8 = t274;

    // 0x1813dd87b: sub rcx, r8
    rcx = v8417;

    // 0x1813dd888: add r9, rcx
    r9 = t275;

    // 0x1813dd88f: add rax, rdx
    rax = t276;

    // 0x1813dd892: add rax, rsi
    rax = v8461;

    // 0x1813dd895: add rax, rdi
    rax = t277;

    // 0x1813dd898: add rax, r8
    rax = v8477;

    // 0x1813dd89b: add rax, r9
    rax = v8485;

    // 0x1813dd89e: add rax, r10
    rax = t278;

    // 0x1813dd8ab: add rcx, rax
    rcx = t279;

    // 0x1813dd8b5: pop rbp
    rbp = v2057;

    // 0x180402592: mov rsp, r12
    rsp = v7866;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7881;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7894;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7165;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7918;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7931;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7944;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7438;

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
    rax = v8094;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v8551;

    // 0x180019c53: mov rbp, rdx
    rbp = v8561;

    // 0x180019c56: mov rsi, rcx
    rsi = v8559;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v6206;

    // 0x180019c6b: mov rdi, r9
    rdi = v8573;

    // 0x180019c6e: imul rdi, rdx
    rdi = t280;

    // 0x180019c72: mov r8, rdi
    r8 = v8739;

    // 0x180019c75: shr r8, 0x20
    r8 = t281;

    // 0x180019c79: mov rcx, rdi
    rcx = v8739;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t282;

    // 0x180019c80: shr r8, cl
    r8 = t283;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8778;

    // 0x180019c97: sub rcx, r12
    rcx = v8780;

    // 0x180019ca3: xor rdi, r8
    rdi = t284;

    // 0x180019ca6: imul rdi, rdx
    rdi = t285;

    // 0x180019caa: xor rdi, r9
    rdi = t286;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8776;

    // 0x180019cb8: sub rcx, r13
    rcx = v8830;

    // 0x180019cc4: sub rax, r13
    rax = v8778;

    // 0x180019cd1: imul rcx, rdi
    rcx = t287;

    // 0x180019cdf: xor r15, rcx
    r15 = t288;

    // 0x180019ce7: mov rbp, rax
    rbp = v8853;

    // 0x180019cea: mov ecx, r15d
    rcx = t289;

    // 0x180019cfa: imul rcx, rdi
    rcx = t290;

    // 0x180019d08: xor rdx, rcx
    rdx = t291;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8907;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8914;

    // 0x180019d11: add rbp, rax
    rbp = v8853;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8851;

    // 0x180019d23: cmova rbp, rdx
    rbp = t292;

    // 0x180019d31: imul rax, rdi
    rax = t293;

    // 0x180019d44: xor rcx, r9
    rcx = t294;

    // 0x180019d47: xor rcx, rax
    rcx = t295;

    // 0x180019d54: imul rax, rdi
    rax = t296;

    // 0x180019d5f: sub r8, rax
    r8 = t297;

    // 0x180019d62: mov rdx, rbp
    rdx = v8960;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee7f = t305;
    *(uint8_t*)0x7fff001fee7e = t306;
    *(uint8_t*)0x7fff001fee7d = t307;
    *(uint8_t*)0x7fff001fee7c = t308;
    *(uint8_t*)0x7fff001fee7b = t309;
    *(uint8_t*)0x7fff001fee7a = t310;
    *(uint8_t*)0x7fff001fee79 = t311;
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
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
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
    *(uint8_t*)0x7fff001feebf = t319;
    *(uint8_t*)0x7fff001feebe = t320;
    *(uint8_t*)0x7fff001feebd = t321;
    *(uint8_t*)0x7fff001feebc = t322;
    *(uint8_t*)0x7fff001feebb = t323;
    *(uint8_t*)0x7fff001feeba = t324;
    *(uint8_t*)0x7fff001feeb9 = t325;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t326;
    *(uint8_t*)0x7fff001feec6 = t327;
    *(uint8_t*)0x7fff001feec5 = t328;
    *(uint8_t*)0x7fff001feec4 = t329;
    *(uint8_t*)0x7fff001feec3 = t330;
    *(uint8_t*)0x7fff001feec2 = t331;
    *(uint8_t*)0x7fff001feec1 = t332;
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
    *(uint8_t*)0x7fff001feee7 = t333;
    *(uint8_t*)0x7fff001feee6 = t334;
    *(uint8_t*)0x7fff001feee5 = t335;
    *(uint8_t*)0x7fff001feee4 = t336;
    *(uint8_t*)0x7fff001feee3 = t337;
    *(uint8_t*)0x7fff001feee2 = t338;
    *(uint8_t*)0x7fff001feee1 = t339;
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
    *(uint8_t*)0x7fff001feeff = t340;
    *(uint8_t*)0x7fff001feefe = t341;
    *(uint8_t*)0x7fff001feefd = t342;
    *(uint8_t*)0x7fff001feefc = t343;
    *(uint8_t*)0x7fff001feefb = t344;
    *(uint8_t*)0x7fff001feefa = t345;
    *(uint8_t*)0x7fff001feef9 = t346;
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
    *(uint8_t*)0x7fff001fef0f = t347;
    *(uint8_t*)0x7fff001fef0e = t348;
    *(uint8_t*)0x7fff001fef0d = t349;
    *(uint8_t*)0x7fff001fef0c = t350;
    *(uint8_t*)0x7fff001fef0b = t351;
    *(uint8_t*)0x7fff001fef0a = t352;
    *(uint8_t*)0x7fff001fef09 = t353;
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
    *(uint8_t*)0x7fff001fef37 = t354;
    *(uint8_t*)0x7fff001fef36 = t355;
    *(uint8_t*)0x7fff001fef35 = t356;
    *(uint8_t*)0x7fff001fef34 = t357;
    *(uint8_t*)0x7fff001fef33 = t358;
    *(uint8_t*)0x7fff001fef32 = t359;
    *(uint8_t*)0x7fff001fef31 = t360;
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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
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
    *(uint8_t*)0x7fff001fef7f = t368;
    *(uint8_t*)0x7fff001fef7e = t369;
    *(uint8_t*)0x7fff001fef7d = t370;
    *(uint8_t*)0x7fff001fef7c = t371;
    *(uint8_t*)0x7fff001fef7b = t372;
    *(uint8_t*)0x7fff001fef7a = t373;
    *(uint8_t*)0x7fff001fef79 = t374;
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
    *(uint8_t*)0x7fff001fefbf = t375;
    *(uint8_t*)0x7fff001fefbe = t376;
    *(uint8_t*)0x7fff001fefbd = t377;
    *(uint8_t*)0x7fff001fefbc = t378;
    *(uint8_t*)0x7fff001fefbb = t379;
    *(uint8_t*)0x7fff001fefba = t380;
    *(uint8_t*)0x7fff001fefb9 = t381;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bddc7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18018bd88: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18018bd96: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18018bda8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18018bdba: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18018bdcf: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1813dc654: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813dc680: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe1a51f319542c793;

    // 0x1813dc687: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2859;

    // 0x1813dc69a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe1a51f319542c794;

    // 0x1813dc6a1: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1813dc6b0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9034b12db99ca;

    // 0x1813dc6b7: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1813dc6cc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9034b12db99c9;

    // 0x1813dc6cf: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x6a;
    *(uint8_t*)0x7fff001fee06 = 0x75;
    *(uint8_t*)0x7fff001fee05 = 0x47;
    *(uint8_t*)0x7fff001fee04 = 0x1a;
    *(uint8_t*)0x7fff001fee03 = 0xad;
    *(uint8_t*)0x7fff001fee02 = 0x97;
    *(uint8_t*)0x7fff001fee01 = 0x2b;
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x1813dc6d6: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1813dc6df: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2960;

    // 0x1813dc6fa: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2985;

    // 0x1813dc70e: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3006;

    // 0x1813dc71e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xef;
    *(uint8_t*)0x7fff001fed66 = 0x3a;
    *(uint8_t*)0x7fff001fed65 = 0x57;
    *(uint8_t*)0x7fff001fed64 = 0x8b;
    *(uint8_t*)0x7fff001fed63 = 0x6f;
    *(uint8_t*)0x7fff001fed62 = 0xfb;
    *(uint8_t*)0x7fff001fed61 = 0x90;
    *(uint64_t*)0x7fff001fed60 = v3033;

    // 0x1813dc72a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t382;
    *(uint8_t*)0x7fff001fed8e = t383;
    *(uint8_t*)0x7fff001fed8d = t384;
    *(uint8_t*)0x7fff001fed8c = t385;
    *(uint8_t*)0x7fff001fed8b = t386;
    *(uint8_t*)0x7fff001fed8a = t387;
    *(uint8_t*)0x7fff001fed89 = t388;
    *(uint64_t*)0x7fff001fed88 = v3046;

    // 0x1813dc736: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t389;
    *(uint8_t*)0x7fff001fedce = t390;
    *(uint8_t*)0x7fff001fedcd = t391;
    *(uint8_t*)0x7fff001fedcc = t392;
    *(uint8_t*)0x7fff001fedcb = t393;
    *(uint8_t*)0x7fff001fedca = t394;
    *(uint8_t*)0x7fff001fedc9 = t395;
    *(uint64_t*)0x7fff001fedc8 = v3059;

    // 0x1813dc73f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v3072;

    // 0x1813dc74b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t396;
    *(uint8_t*)0x7fff001fedbe = t397;
    *(uint8_t*)0x7fff001fedbd = t398;
    *(uint8_t*)0x7fff001fedbc = t399;
    *(uint8_t*)0x7fff001fedbb = t400;
    *(uint8_t*)0x7fff001fedba = t401;
    *(uint8_t*)0x7fff001fedb9 = t402;
    *(uint64_t*)0x7fff001fedb8 = v3085;

    // 0x1813dc757: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t403;
    *(uint8_t*)0x7fff001fede6 = t404;
    *(uint8_t*)0x7fff001fede5 = t405;
    *(uint8_t*)0x7fff001fede4 = t406;
    *(uint8_t*)0x7fff001fede3 = t407;
    *(uint8_t*)0x7fff001fede2 = t408;
    *(uint8_t*)0x7fff001fede1 = t409;
    *(uint64_t*)0x7fff001fede0 = v3098;

    // 0x1813dc763: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t410;
    *(uint8_t*)0x7fff001fece6 = t411;
    *(uint8_t*)0x7fff001fece5 = t412;
    *(uint8_t*)0x7fff001fece4 = t413;
    *(uint8_t*)0x7fff001fece3 = t414;
    *(uint8_t*)0x7fff001fece2 = t415;
    *(uint8_t*)0x7fff001fece1 = t416;
    *(uint64_t*)0x7fff001fece0 = v3111;

    // 0x1813dc772: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t417;
    *(uint8_t*)0x7fff001fecd6 = t418;
    *(uint8_t*)0x7fff001fecd5 = t419;
    *(uint8_t*)0x7fff001fecd4 = t420;
    *(uint8_t*)0x7fff001fecd3 = t421;
    *(uint8_t*)0x7fff001fecd2 = t422;
    *(uint8_t*)0x7fff001fecd1 = t423;
    *(uint64_t*)0x7fff001fecd0 = v3124;

    // 0x1813dc781: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3137;

    // 0x1813dc78d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t424;
    *(uint8_t*)0x7fff001fedae = t425;
    *(uint8_t*)0x7fff001fedad = t426;
    *(uint8_t*)0x7fff001fedac = t427;
    *(uint8_t*)0x7fff001fedab = t428;
    *(uint8_t*)0x7fff001fedaa = t429;
    *(uint8_t*)0x7fff001feda9 = t430;
    *(uint64_t*)0x7fff001feda8 = v3150;

    // 0x1813dc79c: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t431;
    *(uint8_t*)0x7fff001fecce = t432;
    *(uint8_t*)0x7fff001feccd = t433;
    *(uint8_t*)0x7fff001feccc = t434;
    *(uint8_t*)0x7fff001feccb = t435;
    *(uint8_t*)0x7fff001fecca = t436;
    *(uint8_t*)0x7fff001fecc9 = t437;
    *(uint64_t*)0x7fff001fecc8 = v3163;

    // 0x1813dc7ab: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v3176;

    // 0x1813dc7ba: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t438;
    *(uint8_t*)0x7fff001fed96 = t439;
    *(uint8_t*)0x7fff001fed95 = t440;
    *(uint8_t*)0x7fff001fed94 = t441;
    *(uint8_t*)0x7fff001fed93 = t442;
    *(uint8_t*)0x7fff001fed92 = t443;
    *(uint8_t*)0x7fff001fed91 = t444;
    *(uint64_t*)0x7fff001fed90 = v3189;

    // 0x1813dc7c9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3202;

    // 0x1813dc7d0: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x1813dc7e6: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x68;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x4c;
    *(uint8_t*)0x7fff001fed6c = 0x9e;
    *(uint8_t*)0x7fff001fed6b = 0xc0;
    *(uint8_t*)0x7fff001fed6a = 0x96;
    *(uint8_t*)0x7fff001fed69 = 0xc4;
    *(uint64_t*)0x7fff001fed68 = v3230;

    // 0x1813dc7f4: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x1e;
    *(uint8_t*)0x7fff001feda6 = 0xae;
    *(uint8_t*)0x7fff001feda5 = 0x10;
    *(uint8_t*)0x7fff001feda4 = 0x6f;
    *(uint8_t*)0x7fff001feda3 = 0x17;
    *(uint8_t*)0x7fff001feda2 = 0xfc;
    *(uint8_t*)0x7fff001feda1 = 0x96;
    *(uint64_t*)0x7fff001feda0 = v3243;

    // 0x1813dc801: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3256;

    // 0x1813dc933: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813dc948: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813dc96b: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813dc979: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813dc9b4: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t445;
    *(uint8_t*)0x7fff001fed0e = t446;
    *(uint8_t*)0x7fff001fed0d = t447;
    *(uint8_t*)0x7fff001fed0c = t448;
    *(uint8_t*)0x7fff001fed0b = t449;
    *(uint8_t*)0x7fff001fed0a = t450;
    *(uint8_t*)0x7fff001fed09 = t451;
    *(uint64_t*)0x7fff001fed08 = v3813;

    // 0x1813dc9f7: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3902;

    // 0x1813dca0d: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3932;

    // 0x1813dca2c: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xb9;
    *(uint8_t*)0x7fff001fed06 = 0xd9;
    *(uint8_t*)0x7fff001fed05 = 0x7b;
    *(uint8_t*)0x7fff001fed04 = 0x64;
    *(uint8_t*)0x7fff001fed03 = 0x2f;
    *(uint8_t*)0x7fff001fed02 = 0xd7;
    *(uint8_t*)0x7fff001fed01 = 0x9d;
    *(uint64_t*)0x7fff001fed00 = v3957;

    // 0x1813dca42: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4006;

    // 0x1813dcaa8: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xb7;
    *(uint8_t*)0x7fff001fed16 = 0x5c;
    *(uint8_t*)0x7fff001fed15 = 0xd8;
    *(uint8_t*)0x7fff001fed14 = 0xd7;
    *(uint8_t*)0x7fff001fed13 = 0xa0;
    *(uint8_t*)0x7fff001fed12 = 0x25;
    *(uint8_t*)0x7fff001fed11 = 0xfc;
    *(uint64_t*)0x7fff001fed10 = v4114;

    // 0x1813dcab3: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4133;

    // 0x1813dcaba: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xb9;
    *(uint8_t*)0x7fff001fecfe = 0xd9;
    *(uint8_t*)0x7fff001fecfd = 0x7b;
    *(uint8_t*)0x7fff001fecfc = 0x64;
    *(uint8_t*)0x7fff001fecfb = 0x2f;
    *(uint8_t*)0x7fff001fecfa = 0xd7;
    *(uint8_t*)0x7fff001fecf9 = 0x9d;
    *(uint64_t*)0x7fff001fecf8 = v4148;

    // 0x1813dcadd: cmp edx, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1813dcaf1: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813dcb0f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4298;

    // 0x1813dcc3e: cmp r10, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x1813dcc49: and eax, edx
    *(bytes<0>*)<sym> = t453;

    // 0x1813dcc4b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t454;
    *(uint8_t*)0x7fff001fed7e = t455;
    *(uint8_t*)0x7fff001fed7d = t456;
    *(uint8_t*)0x7fff001fed7c = t457;
    *(uint8_t*)0x7fff001fed7b = t458;
    *(uint8_t*)0x7fff001fed7a = t459;
    *(uint8_t*)0x7fff001fed79 = t460;
    *(uint64_t*)0x7fff001fed78 = v4662;

    // 0x1813dcc63: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2d2af188430ab39d;

    // 0x1813dcc66: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1813dcc76: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2d2af188430ab39e;

    // 0x1813dcd23: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4904;

    // 0x1813dcd7f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x11be6d20b9572b9a;

    // 0x1813dcdad: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5069;

    // 0x1813dcdbe: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x1a;
    *(uint8_t*)0x7fff001fecee = 0x19;
    *(uint8_t*)0x7fff001feced = 0x8;
    *(uint8_t*)0x7fff001fecec = 0xb5;
    *(uint8_t*)0x7fff001feceb = 0xe7;
    *(uint8_t*)0x7fff001fecea = 0x64;
    *(uint8_t*)0x7fff001fece9 = 0x1e;
    *(uint64_t*)0x7fff001fece8 = v5098;

    // 0x1813dce72: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t461;
    *(uint8_t*)0x7fff001fed46 = t462;
    *(uint8_t*)0x7fff001fed45 = t463;
    *(uint8_t*)0x7fff001fed44 = t464;
    *(uint8_t*)0x7fff001fed43 = t465;
    *(uint8_t*)0x7fff001fed42 = t466;
    *(uint8_t*)0x7fff001fed41 = t467;
    *(uint64_t*)0x7fff001fed40 = v5307;

    // 0x1813dce90: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t468;
    *(uint8_t*)0x7fff001fed3e = t469;
    *(uint8_t*)0x7fff001fed3d = t470;
    *(uint8_t*)0x7fff001fed3c = t471;
    *(uint8_t*)0x7fff001fed3b = t472;
    *(uint8_t*)0x7fff001fed3a = t473;
    *(uint8_t*)0x7fff001fed39 = t474;
    *(uint64_t*)0x7fff001fed38 = v5347;

    // 0x1813dcf5a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5584;

    // 0x1813dcf61: movzx eax, sil
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x1813dcf65: and eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t477;

    // 0x1813dcf68: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t478;
    *(uint8_t*)0x7fff001fed2e = t479;
    *(uint8_t*)0x7fff001fed2d = t480;
    *(uint8_t*)0x7fff001fed2c = t481;
    *(uint8_t*)0x7fff001fed2b = t482;
    *(uint8_t*)0x7fff001fed2a = t483;
    *(uint8_t*)0x7fff001fed29 = t484;
    *(uint64_t*)0x7fff001fed28 = v5602;

    // 0x1813dcf72: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t485;
    *(uint8_t*)0x7fff001fee0e = t486;
    *(uint8_t*)0x7fff001fee0d = t487;
    *(uint8_t*)0x7fff001fee0c = t488;
    *(uint8_t*)0x7fff001fee0b = t489;
    *(uint8_t*)0x7fff001fee0a = t490;
    *(uint8_t*)0x7fff001fee09 = t491;
    *(uint64_t*)0x7fff001fee08 = v5620;

    // 0x1813dcf7a: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t492;
    *(uint8_t*)0x7fff001fed56 = t493;
    *(uint8_t*)0x7fff001fed55 = t494;
    *(uint8_t*)0x7fff001fed54 = t495;
    *(uint8_t*)0x7fff001fed53 = t496;
    *(uint8_t*)0x7fff001fed52 = t497;
    *(uint8_t*)0x7fff001fed51 = t498;
    *(uint64_t*)0x7fff001fed50 = v5638;

    // 0x1813dcf96: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5676;

    // 0x1813dcfd9: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x54;
    *(uint8_t*)0x7fff001fed1e = 0xa7;
    *(uint8_t*)0x7fff001fed1d = 0x22;
    *(uint8_t*)0x7fff001fed1c = 0x74;
    *(uint8_t*)0x7fff001fed1b = 0x25;
    *(uint8_t*)0x7fff001fed1a = 0x58;
    *(uint8_t*)0x7fff001fed19 = 0xec;
    *(uint64_t*)0x7fff001fed18 = v5749;

    // 0x1813dd01c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xc9;
    *(uint8_t*)0x7fff001fed26 = 0xd1;
    *(uint8_t*)0x7fff001fed25 = 0x25;
    *(uint8_t*)0x7fff001fed24 = 0x68;
    *(uint8_t*)0x7fff001fed23 = 0x97;
    *(uint8_t*)0x7fff001fed22 = 0xef;
    *(uint8_t*)0x7fff001fed21 = 0x3e;
    *(uint64_t*)0x7fff001fed20 = v5829;

    // 0x1813dd04f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5891;

    // 0x1813dd057: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t499;
    *(uint8_t*)0x7fff001fed5e = t500;
    *(uint8_t*)0x7fff001fed5d = t501;
    *(uint8_t*)0x7fff001fed5c = t502;
    *(uint8_t*)0x7fff001fed5b = t503;
    *(uint8_t*)0x7fff001fed5a = t504;
    *(uint8_t*)0x7fff001fed59 = t505;
    *(uint64_t*)0x7fff001fed58 = v5909;

    // 0x1813dd084: lea r15d, [rdx + rcx]
    *(bytes<0>*)<sym> = t506;

    // 0x1813dd088: and r15d, esi
    *(bytes<0>*)<sym> = t507;

    // 0x1813dd0a1: cmp eax, r15d
    *(bytes<0>*)<sym> = t508;

    // 0x1813dd0a7: add r9d, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x1813dd0aa: add r11d, r9d
    *(bytes<0>*)<sym> = t510;

    // 0x1813dd0c2: add ecx, r11d
    *(bytes<0>*)<sym> = t511;

    // 0x1813dd0c5: and eax, esi
    *(bytes<0>*)<sym> = t512;

    // 0x1813dd0ca: cmp r10d, eax
    *(bytes<0>*)<sym> = t513;

    // 0x1813dd0d3: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t514;

    // 0x1813dd0dd: and eax, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x1813dd0df: or eax, r11d
    *(bytes<0>*)<sym> = t516;

    // 0x1813dd0e2: add eax, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1813dd144: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6206;

    // 0x1813dd1da: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t518;
    *(uint8_t*)0x7fff001fed4e = t519;
    *(uint8_t*)0x7fff001fed4d = t520;
    *(uint8_t*)0x7fff001fed4c = t521;
    *(uint8_t*)0x7fff001fed4b = t522;
    *(uint8_t*)0x7fff001fed4a = t523;
    *(uint8_t*)0x7fff001fed49 = t524;
    *(uint64_t*)0x7fff001fed48 = v6236;

    // 0x1813dd217: cmp r12, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x1813dd252: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t526;
    *(uint8_t*)0x7fff001fee16 = t527;
    *(uint8_t*)0x7fff001fee15 = t528;
    *(uint8_t*)0x7fff001fee14 = t529;
    *(uint8_t*)0x7fff001fee13 = t530;
    *(uint8_t*)0x7fff001fee12 = t531;
    *(uint8_t*)0x7fff001fee11 = t532;
    *(uint64_t*)0x7fff001fee10 = v6536;

    // 0x1813dd298: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t533;
    *(uint8_t*)0x7fff001fedee = t534;
    *(uint8_t*)0x7fff001feded = t535;
    *(uint8_t*)0x7fff001fedec = t536;
    *(uint8_t*)0x7fff001fedeb = t537;
    *(uint8_t*)0x7fff001fedea = t538;
    *(uint8_t*)0x7fff001fede9 = t539;
    *(uint64_t*)0x7fff001fede8 = v6622;

    // 0x1813dd2d6: movzx ebx, dl
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x1813dd2d9: and ebx, 1
    *(bytes<0>*)<sym> = t542;

    // 0x1813dd2f0: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t543;
    *(uint8_t*)0x7fff001fedce = t544;
    *(uint8_t*)0x7fff001fedcd = t545;
    *(uint8_t*)0x7fff001fedcc = t546;
    *(uint8_t*)0x7fff001fedcb = t547;
    *(uint8_t*)0x7fff001fedca = t548;
    *(uint8_t*)0x7fff001fedc9 = t549;
    *(uint64_t*)0x7fff001fedc8 = v6748;

    // 0x1813dd33e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xa4;
    *(uint8_t*)0x7fff001fedfe = 0xda;
    *(uint8_t*)0x7fff001fedfd = 0x97;
    *(uint8_t*)0x7fff001fedfc = 0xb6;
    *(uint8_t*)0x7fff001fedfb = 0xbf;
    *(uint8_t*)0x7fff001fedfa = 0xc0;
    *(uint8_t*)0x7fff001fedf9 = 0x22;
    *(uint64_t*)0x7fff001fedf8 = v6778;

    // 0x1813dd373: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t550;
    *(uint8_t*)0x7fff001fedbe = t551;
    *(uint8_t*)0x7fff001fedbd = t552;
    *(uint8_t*)0x7fff001fedbc = t553;
    *(uint8_t*)0x7fff001fedbb = t554;
    *(uint8_t*)0x7fff001fedba = t555;
    *(uint8_t*)0x7fff001fedb9 = t556;
    *(uint64_t*)0x7fff001fedb8 = v6929;

    // 0x1813dd488: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6620;

    // 0x1813dd493: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t557;
    *(uint8_t*)0x7fff001fede6 = t558;
    *(uint8_t*)0x7fff001fede5 = t559;
    *(uint8_t*)0x7fff001fede4 = t560;
    *(uint8_t*)0x7fff001fede3 = t561;
    *(uint8_t*)0x7fff001fede2 = t562;
    *(uint8_t*)0x7fff001fede1 = t563;
    *(uint64_t*)0x7fff001fede0 = v7267;

    // 0x1813dd4a8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t564;
    *(uint8_t*)0x7fff001fedae = t565;
    *(uint8_t*)0x7fff001fedad = t566;
    *(uint8_t*)0x7fff001fedac = t567;
    *(uint8_t*)0x7fff001fedab = t568;
    *(uint8_t*)0x7fff001fedaa = t569;
    *(uint8_t*)0x7fff001feda9 = t570;
    *(uint64_t*)0x7fff001feda8 = v7300;

    // 0x1813dd4ea: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t571;
    *(uint8_t*)0x7fff001fee1e = t572;
    *(uint8_t*)0x7fff001fee1d = t573;
    *(uint8_t*)0x7fff001fee1c = t574;
    *(uint8_t*)0x7fff001fee1b = t575;
    *(uint8_t*)0x7fff001fee1a = t576;
    *(uint8_t*)0x7fff001fee19 = t577;
    *(uint64_t*)0x7fff001fee18 = v7376;

    // 0x1813dd5e3: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7490;

    // 0x1813dd5f6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t578;
    *(uint8_t*)0x7fff001fee26 = t579;
    *(uint8_t*)0x7fff001fee25 = t580;
    *(uint8_t*)0x7fff001fee24 = t581;
    *(uint8_t*)0x7fff001fee23 = t582;
    *(uint8_t*)0x7fff001fee22 = t583;
    *(uint8_t*)0x7fff001fee21 = t584;
    *(uint64_t*)0x7fff001fee20 = v7667;

    // 0x1813dd619: lea edx, [rcx + r8]
    *(bytes<0>*)<sym> = t585;

    // 0x1813dd61d: and edx, ebx
    *(bytes<0>*)<sym> = t586;

    // 0x1813dd63a: cmp r12d, edx
    *(bytes<0>*)<sym> = t587;

    // 0x1813dd640: add r9d, ebx
    *(bytes<0>*)<sym> = t588;

    // 0x1813dd643: add eax, r9d
    *(bytes<0>*)<sym> = t589;

    // 0x1813dd646: and esi, eax
    *(bytes<0>*)<sym> = t590;

    // 0x1813dd657: add ecx, r8d
    *(bytes<0>*)<sym> = t591;

    // 0x1813dd65c: cmp r10d, esi
    *(bytes<0>*)<sym> = t592;

    // 0x1813dd66a: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t593;
    *(uint8_t*)0x7fff001fee46 = t594;
    *(uint8_t*)0x7fff001fee45 = t595;
    *(uint8_t*)0x7fff001fee44 = t596;
    *(uint8_t*)0x7fff001fee43 = t597;
    *(uint8_t*)0x7fff001fee42 = t598;
    *(uint8_t*)0x7fff001fee41 = t599;
    *(uint64_t*)0x7fff001fee40 = v7868;

    // 0x1813dd672: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t600;
    *(uint8_t*)0x7fff001fee7e = t601;
    *(uint8_t*)0x7fff001fee7d = t602;
    *(uint8_t*)0x7fff001fee7c = t603;
    *(uint8_t*)0x7fff001fee7b = t604;
    *(uint8_t*)0x7fff001fee7a = t605;
    *(uint8_t*)0x7fff001fee79 = t606;
    *(uint64_t*)0x7fff001fee78 = v7881;

    // 0x1813dd67b: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t607;
    *(uint8_t*)0x7fff001feebe = t608;
    *(uint8_t*)0x7fff001feebd = t609;
    *(uint8_t*)0x7fff001feebc = t610;
    *(uint8_t*)0x7fff001feebb = t611;
    *(uint8_t*)0x7fff001feeba = t612;
    *(uint8_t*)0x7fff001feeb9 = t613;
    *(uint64_t*)0x7fff001feeb8 = v7894;

    // 0x1813dd680: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t614;
    *(uint8_t*)0x7fff001feec6 = t615;
    *(uint8_t*)0x7fff001feec5 = t616;
    *(uint8_t*)0x7fff001feec4 = t617;
    *(uint8_t*)0x7fff001feec3 = t618;
    *(uint8_t*)0x7fff001feec2 = t619;
    *(uint8_t*)0x7fff001feec1 = t620;
    *(uint64_t*)0x7fff001feec0 = v7165;

    // 0x1813dd68c: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t621;
    *(uint8_t*)0x7fff001feefe = t622;
    *(uint8_t*)0x7fff001feefd = t623;
    *(uint8_t*)0x7fff001feefc = t624;
    *(uint8_t*)0x7fff001feefb = t625;
    *(uint8_t*)0x7fff001feefa = t626;
    *(uint8_t*)0x7fff001feef9 = t627;
    *(uint64_t*)0x7fff001feef8 = v7918;

    // 0x1813dd69b: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t628;
    *(uint8_t*)0x7fff001fef0e = t629;
    *(uint8_t*)0x7fff001fef0d = t630;
    *(uint8_t*)0x7fff001fef0c = t631;
    *(uint8_t*)0x7fff001fef0b = t632;
    *(uint8_t*)0x7fff001fef0a = t633;
    *(uint8_t*)0x7fff001fef09 = t634;
    *(uint64_t*)0x7fff001fef08 = v7931;

    // 0x1813dd6a7: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t635;
    *(uint8_t*)0x7fff001fef36 = t636;
    *(uint8_t*)0x7fff001fef35 = t637;
    *(uint8_t*)0x7fff001fef34 = t638;
    *(uint8_t*)0x7fff001fef33 = t639;
    *(uint8_t*)0x7fff001fef32 = t640;
    *(uint8_t*)0x7fff001fef31 = t641;
    *(uint64_t*)0x7fff001fef30 = v7944;

    // 0x1813dd6af: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t642;
    *(uint8_t*)0x7fff001fef66 = t643;
    *(uint8_t*)0x7fff001fef65 = t644;
    *(uint8_t*)0x7fff001fef64 = t645;
    *(uint8_t*)0x7fff001fef63 = t646;
    *(uint8_t*)0x7fff001fef62 = t647;
    *(uint8_t*)0x7fff001fef61 = t648;
    *(uint64_t*)0x7fff001fef60 = v7438;

    // 0x1813dd6bd: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t649;

    // 0x1813dd6c8: and r8d, ebx
    *(bytes<0>*)<sym> = t650;

    // 0x1813dd6cb: or r8d, eax
    *(bytes<0>*)<sym> = t651;

    // 0x1813dd6ce: add r8d, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x1813dd724: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t653;
    *(uint8_t*)0x7fff001fefb6 = t654;
    *(uint8_t*)0x7fff001fefb5 = t655;
    *(uint8_t*)0x7fff001fefb4 = t656;
    *(uint8_t*)0x7fff001fefb3 = t657;
    *(uint8_t*)0x7fff001fefb2 = t658;
    *(uint8_t*)0x7fff001fefb1 = t659;
    *(uint64_t*)0x7fff001fefb0 = v8094;

    // 0x1813dd7b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8244;

    // 0x1813dd7f7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8305;

    // 0x1813dd813: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8334;

    // 0x180402595: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x18040259a;

    // 0x1804025a2: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x1804025a7;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t660;
    *(uint8_t*)0x7fff001feff6 = t661;
    *(uint8_t*)0x7fff001feff5 = t662;
    *(uint8_t*)0x7fff001feff4 = t663;
    *(uint8_t*)0x7fff001feff3 = t664;
    *(uint8_t*)0x7fff001feff2 = t665;
    *(uint8_t*)0x7fff001feff1 = t666;
    *(uint64_t*)0x7fff001feff0 = v8567;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t667;
    *(uint8_t*)0x7fff001fefee = t668;
    *(uint8_t*)0x7fff001fefed = t669;
    *(uint8_t*)0x7fff001fefec = t670;
    *(uint8_t*)0x7fff001fefeb = t671;
    *(uint8_t*)0x7fff001fefea = t672;
    *(uint8_t*)0x7fff001fefe9 = t673;
    *(uint64_t*)0x7fff001fefe8 = v8571;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v8591;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8581;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t681;
    *(uint8_t*)0x7fff001fefd6 = t682;
    *(uint8_t*)0x7fff001fefd5 = t683;
    *(uint8_t*)0x7fff001fefd4 = t684;
    *(uint8_t*)0x7fff001fefd3 = t685;
    *(uint8_t*)0x7fff001fefd2 = t686;
    *(uint8_t*)0x7fff001fefd1 = t687;
    *(uint64_t*)0x7fff001fefd0 = v8587;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t688;
    *(uint8_t*)0x7fff001fefce = t689;
    *(uint8_t*)0x7fff001fefcd = t690;
    *(uint8_t*)0x7fff001fefcc = t691;
    *(uint8_t*)0x7fff001fefcb = t692;
    *(uint8_t*)0x7fff001fefca = t693;
    *(uint8_t*)0x7fff001fefc9 = t694;
    *(uint64_t*)0x7fff001fefc8 = v8545;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t695;
    *(uint8_t*)0x7fff001fefc6 = t696;
    *(uint8_t*)0x7fff001fefc5 = t697;
    *(uint8_t*)0x7fff001fefc4 = t698;
    *(uint8_t*)0x7fff001fefc3 = t699;
    *(uint8_t*)0x7fff001fefc2 = t700;
    *(uint8_t*)0x7fff001fefc1 = t701;
    *(uint64_t*)0x7fff001fefc0 = v8601;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t702;
    *(uint8_t*)0x7fff001fefbe = t703;
    *(uint8_t*)0x7fff001fefbd = t704;
    *(uint8_t*)0x7fff001fefbc = t705;
    *(uint8_t*)0x7fff001fefbb = t706;
    *(uint8_t*)0x7fff001fefba = t707;
    *(uint8_t*)0x7fff001fefb9 = t708;
    *(uint64_t*)0x7fff001fefb8 = v8579;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8733;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8733;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t709;
    *(uint8_t*)0x7fff001fefb6 = t710;
    *(uint8_t*)0x7fff001fefb5 = t711;
    *(uint8_t*)0x7fff001fefb4 = t712;
    *(uint8_t*)0x7fff001fefb3 = t713;
    *(uint8_t*)0x7fff001fefb2 = t714;
    *(uint8_t*)0x7fff001fefb1 = t715;
    *(uint64_t*)0x7fff001fefb0 = v8727;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8832;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t716;
    *(uint8_t*)0x7fff001fef86 = t717;
    *(uint8_t*)0x7fff001fef85 = t718;
    *(uint8_t*)0x7fff001fef84 = t719;
    *(uint8_t*)0x7fff001fef83 = t720;
    *(uint8_t*)0x7fff001fef82 = t721;
    *(uint8_t*)0x7fff001fef81 = t722;
    *(uint64_t*)0x7fff001fef80 = v8729;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t723;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8851;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t724;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t725;
    *(uint8_t*)0x7fff001fefa6 = t726;
    *(uint8_t*)0x7fff001fefa5 = t727;
    *(uint8_t*)0x7fff001fefa4 = t728;
    *(uint8_t*)0x7fff001fefa3 = t729;
    *(uint8_t*)0x7fff001fefa2 = t730;
    *(uint8_t*)0x7fff001fefa1 = t731;
    *(uint64_t*)0x7fff001fefa0 = v8573;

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
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;
```
