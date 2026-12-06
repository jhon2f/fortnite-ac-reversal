# Devirtualized pseudocode — chain bdll_18039b91b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039b91b` |
| seed | `0x9b7367447853b5e6` |
| insns_emulated | `3160` |
| expected_insns | `943` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcaf505683d132d08` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 932 |
| raw mem_writes | 5380 |
| stmts after lifting | 2174 |
| constant-only writes before fold | 1171 |
| constant-only writes after fold  | 1171 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 586 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.95 |

## Final register state (meta.final_regs)

```
   rax = 0x88afea8a9047f19c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xcaf505683d132d0a
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2792)
    t2 = (v3293 ^ v3291)
    t3 = (v3295 * v3291)
    t4 = (v3306 >> 0x3c)
    t5 = (v3315 >> 0x20)
    t6 = (v3317 >> (zext<64>(extract<7:0>(v3308)) & 0x3f))
    t7 = (v3333 ^ v3331)
    t8 = (v3335 * v3331)
    t9 = (v3346 >> 0x3c)
   t10 = (v3355 >> 0x20)
   t11 = (v3357 >> (zext<64>(extract<7:0>(v3348)) & 0x3f))
   t12 = (v3324 ^ v3302)
   t13 = (v3371 * v3291)
   t14 = (v3364 ^ v3342)
   t15 = (v3382 * v3331)
   t16 = (v3389 ^ v3378)
   t17 = concat(extract<63:8>(v3342), ((v3408 == 1) ? 0x1 : 0x0))
   t18 = (v3429 ^ v3416)
   t19 = (v3431 * v3416)
   t20 = (v3442 >> 0x3c)
   t21 = (v3451 >> 0x20)
   t22 = (v3453 >> (zext<64>(extract<7:0>(v3444)) & 0x3f))
   t23 = (v3460 ^ v3438)
   t24 = (v3467 * v3416)
   t25 = (v3474 ^ v3378)
   t26 = concat(extract<63:8>(v3393), ((v3504 == 1) ? 0x1 : 0x0))
   t27 = (v3289 ^ v3512)
   t28 = (v3514 * v3512)
   t29 = (v3525 >> 0x3c)
   t30 = (v3534 >> 0x20)
   t31 = (v3536 >> (zext<64>(extract<7:0>(v3527)) & 0x3f))
   t32 = (v3543 ^ v3521)
   t33 = (v3550 * v3512)
   t34 = (v3557 ^ v3378)
   t35 = concat(extract<63:8>(v3561), ((v3576 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v3665)
   t37 = concat(extract<63:8>(v3666), (((v3576 == 1) ? 0x1 : 0x0) & ((v3504 == 1) ? 0x1 : 0x0)))
   t38 = concat(extract<63:8>(v3666), ((((v3576 == 1) ? 0x1 : 0x0) & ((v3504 == 1) ? 0x1 : 0x0)) & ((v3408 == 1) ? 0x1 : 0x0)))
   t39 = zext<?>(v3683)
   t40 = (v3603 ^ v2058)
   t41 = (v4422 ^ v4418)
   t42 = (v4424 * v4418)
   t43 = (v4435 >> 0x3c)
   t44 = (v4444 >> 0x20)
   t45 = (v4446 >> (zext<64>(extract<7:0>(v4437)) & 0x3f))
   t46 = (v4453 ^ v4431)
   t47 = (v4481 * v4418)
   t48 = (v4494 ^ v4492)
   t49 = (v4496 * v4492)
   t50 = (v4507 >> 0x3c)
   t51 = (v4516 >> 0x20)
   t52 = (v4518 >> (zext<64>(extract<7:0>(v4509)) & 0x3f))
   t53 = (v4525 ^ v4503)
   t54 = (v4532 * v4492)
   t55 = (v4488 ^ v4539)
   t56 = (v4550 + v4543)
   t57 = (v4562 ^ v4560)
   t58 = (v4566 * v4560)
   t59 = (v4577 >> 0x3c)
   t60 = (v4586 >> 0x20)
   t61 = (v4588 >> (zext<64>(extract<7:0>(v4579)) & 0x3f))
   t62 = (v4595 ^ v4573)
   t63 = (v4602 * v4560)
   t64 = (v4609 ^ v4539)
   t65 = (v4622 ^ v4620)
   t66 = (v4626 * v4620)
   t67 = (v4637 >> 0x3c)
   t68 = (v4646 >> 0x20)
   t69 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
   t70 = (v4662 ^ v4613)
   t71 = (v4655 ^ v4633)
   t72 = (v4671 * v4620)
   t73 = (v4678 ^ v4539)
   t74 = (v4689 ^ v4682)
   t75 = (v4691 | v4664)
   t76 = concat(0x0, ((v4745 == 1) ? 0x1 : 0x0))
   t77 = (v4751 ^ v4749)
   t78 = (v4753 * v4749)
   t79 = (v4764 >> 0x3c)
   t80 = (v4773 >> 0x20)
   t81 = (v4775 >> (zext<64>(extract<7:0>(v4766)) & 0x3f))
   t82 = (v4782 ^ v4760)
   t83 = (v4796 * v4749)
   t84 = (v4803 ^ v4539)
   t85 = concat(0x0, ((v4822 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4832)
   t87 = (v4552 * v4833)
   t88 = (v4864 - v4851)
   t89 = (v4895 & v4891)
   t90 = (v4953 >> 0x23)
   t91 = (v4945 & v4891)
   t92 = zext<?>(v4997)
   t93 = zext<?>(v5014)
   t94 = (v5023 << 0x23)
   t95 = (v5031 | v4982)
   t96 = (v5047 ^ v5045)
   t97 = (v5049 * v5045)
   t98 = (v5060 >> 0x3c)
   t99 = (v5069 >> 0x20)
  t100 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
  t101 = (v5078 ^ v5056)
  t102 = (v5085 * v5045)
  t103 = (v5098 ^ v5096)
  t104 = (v5100 * v5096)
  t105 = (v5111 >> 0x3c)
  t106 = (v5120 >> 0x20)
  t107 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
  t108 = (v5129 ^ v5107)
  t109 = (v5136 * v5096)
  t110 = (v5143 ^ v5092)
  t111 = (v5173 - v5147)
  t112 = (v5183 + v5175)
  t113 = (v5494 ^ v5492)
  t114 = (v5496 * v5492)
  t115 = (v5507 >> 0x3c)
  t116 = (v5516 >> 0x20)
  t117 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
  t118 = (v5525 ^ v5503)
  t119 = (v5532 * v5492)
  t120 = (v5539 ^ v5092)
  t121 = concat(0x0, ((v5565 == 0) ? 0x1 : 0x0))
  t122 = concat(extract<63:8>(v5503), ((v5565 == 1) ? 0x1 : 0x0))
  t123 = (v5584 ^ v5582)
  t124 = (v5586 * v5582)
  t125 = (v5597 >> 0x3c)
  t126 = (v5606 >> 0x20)
  t127 = (v5608 >> (zext<64>(extract<7:0>(v5599)) & 0x3f))
  t128 = (v5615 ^ v5593)
  t129 = (v5631 * v5582)
  t130 = concat(extract<63:8>(v5503), 0x0)
  t131 = (v5638 ^ v5092)
  t132 = concat(0x0, ((v5671 == 0) ? 0x1 : 0x0))
  t133 = concat(0xdeff5fffafffbf, ((v5671 == 1) ? 0x1 : 0x0))
  t134 = (v5690 ^ v5688)
  t135 = (v5692 * v5688)
  t136 = (v5703 >> 0x3c)
  t137 = (v5712 >> 0x20)
  t138 = (v5714 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
  t139 = (v5721 ^ v5699)
  t140 = (v5745 * v5688)
  t141 = (v5752 ^ v5092)
  t142 = concat(0x0, ((v5785 == 0) ? 0x1 : 0x0))
  t143 = concat(0x0, ((v5785 == 1) ? 0x1 : 0x0))
  t144 = (v5907 - v5817)
  t145 = (v5921 - v5817)
  t146 = (v5939 + v5931)
  t147 = concat(extract<63:8>(v5931), ((v3504 == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v5931), (((v3504 == 1) ? 0x1 : 0x0) & ((v3408 == 1) ? 0x1 : 0x0)))
  t149 = concat(extract<63:8>(v5931), ((((v3504 == 1) ? 0x1 : 0x0) & ((v3408 == 1) ? 0x1 : 0x0)) & ((v3576 == 1) ? 0x1 : 0x0)))
  t150 = zext<?>(v5965)
  t151 = zext<?>(v5978)
  t152 = (v5990 ^ v5988)
  t153 = (v5992 * v5988)
  t154 = (v6003 >> 0x3c)
  t155 = (v6012 >> 0x20)
  t156 = (v6014 >> (zext<64>(extract<7:0>(v6005)) & 0x3f))
  t157 = (v6021 ^ v5999)
  t158 = (v6028 * v5988)
  t159 = (v6035 ^ v3378)
  t160 = (v6062 - v5817)
  t161 = (v6090 - v6054)
  t162 = (v6123 + v6115)
  t163 = (v6054 + v3790)
  t164 = (v6149 + v6141)
  t165 = (v6197 * v6199)
  t166 = (v5787 | v5567)
  t167 = (v6261 | v5673)
  t168 = (v6268 | v6236)
  t169 = (v6275 * v6199)
  t170 = (v6286 * v6282)
  t171 = (v6288 + v6201)
  t172 = (v6300 * v6199)
  t173 = (v6282 * v6195)
  t174 = (v6306 + v6302)
  t175 = (v6365 * v6367)
  t176 = (v6373 * v6367)
  t177 = (v6367 - v6379)
  t178 = (v6398 * v6391)
  t179 = (v6379 + v6400)
  t180 = (v6369 - v6404)
  t181 = (v6381 - v6426)
  t182 = (v6375 - v6404)
  t183 = (v6511 * v6513)
  t184 = (v6519 * v6513)
  t185 = (v6535 * v6391)
  t186 = -(v6537)
  t187 = (v6515 + v6551)
  t188 = (v6527 - v6571)
  t189 = (v6521 + v6551)
  t190 = (v6654 * v6656)
  t191 = (v6664 ^ v6662)
  t192 = (v6666 * v6662)
  t193 = (v6677 >> 0x3c)
  t194 = (v6686 >> 0x20)
  t195 = (v6688 >> (zext<64>(extract<7:0>(v6679)) & 0x3f))
  t196 = (v6702 + v6658)
  t197 = (v6695 ^ v6673)
  t198 = (v6712 * v6662)
  t199 = (v5038 ^ v6723)
  t200 = (v6725 * v6723)
  t201 = (v6736 >> 0x3c)
  t202 = (v6745 >> 0x20)
  t203 = (v6747 >> (zext<64>(extract<7:0>(v6738)) & 0x3f))
  t204 = (v6754 ^ v6732)
  t205 = (v6761 * v6723)
  t206 = (v6768 ^ v6719)
  t207 = (v6779 ^ v6772)
  t208 = (v6788 + v6781)
  t209 = (v6804 & v6806)
  t210 = (v6656 + v6790)
  t211 = (v6817 & v6806)
  t212 = (v6790 >> 0x23)
  t213 = zext<?>(v6847)
  t214 = (v6848 << 0x23)
  t215 = (v6856 | v6825)
  t216 = (v6870 * v6863)
  t217 = (v6872 - v6815)
  t218 = (v6958 * v6960)
  t219 = (v7093 + v5155)
  t220 = (v7239 + v6039)
  t221 = (v7282 * v7284)
  t222 = (v7290 * v7284)
  t223 = (v7296 + v7292)
  t224 = (v7310 + v7318)
  t225 = (v7334 + v7326)
  t226 = (v7318 + v7348)
  t227 = (v7376 + v7368)
  t228 = (v7286 + v3816)
  t229 = (v7438 + v7430)
  t230 = (v7440 + v6174)
  t231 = (v7634 * v7632)
  t232 = (v7640 >> 0x20)
  t233 = (v7649 >> 0x3c)
  t234 = (v7642 >> (zext<64>(extract<7:0>(v7651)) & 0x3f))
  t235 = (v7658 ^ v7636)
  t236 = (v7667 * v7632)
  t237 = (v7674 ^ v7630)
  t238 = (v7685 * v7678)
  t239 = -(v7687)
  t240 = (v7703 * v7678)
  t241 = -(v7705)
  t242 = (v7721 * v7678)
  t243 = -(v7723)
  t244 = (v7739 * v7678)
  t245 = (v7745 ^ v7630)
  t246 = (v7747 ^ v7741)
  t247 = (v7761 * v7678)
  t248 = (v7767 - v7763)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2050)
  t257 = extract<55:48>(v2050)
  t258 = extract<47:40>(v2050)
  t259 = extract<39:32>(v2050)
  t260 = extract<31:24>(v2050)
  t261 = extract<23:16>(v2050)
  t262 = extract<15:8>(v2050)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2051)
  t299 = extract<55:48>(v2051)
  t300 = extract<47:40>(v2051)
  t301 = extract<39:32>(v2051)
  t302 = extract<31:24>(v2051)
  t303 = extract<23:16>(v2051)
  t304 = extract<15:8>(v2051)
  t305 = extract<63:56>(v2247)
  t306 = extract<55:48>(v2247)
  t307 = extract<47:40>(v2247)
  t308 = extract<39:32>(v2247)
  t309 = extract<31:24>(v2247)
  t310 = extract<23:16>(v2247)
  t311 = extract<15:8>(v2247)
  t312 = extract<63:56>(v2058)
  t313 = extract<55:48>(v2058)
  t314 = extract<47:40>(v2058)
  t315 = extract<39:32>(v2058)
  t316 = extract<31:24>(v2058)
  t317 = extract<23:16>(v2058)
  t318 = extract<15:8>(v2058)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2792)
  t334 = extract<55:48>(v2792)
  t335 = extract<47:40>(v2792)
  t336 = extract<39:32>(v2792)
  t337 = extract<31:24>(v2792)
  t338 = extract<23:16>(v2792)
  t339 = extract<15:8>(v2792)
  t340 = (v3393 - v3400)
  t341 = ((v3408 == 1) ? 0x1 : 0x0)
  t342 = extract<63:56>(v3289)
  t343 = extract<55:48>(v3289)
  t344 = extract<47:40>(v3289)
  t345 = extract<39:32>(v3289)
  t346 = extract<31:24>(v3289)
  t347 = extract<23:16>(v3289)
  t348 = extract<15:8>(v3289)
  t349 = extract<63:56>(v3378)
  t350 = extract<55:48>(v3378)
  t351 = extract<47:40>(v3378)
  t352 = extract<39:32>(v3378)
  t353 = extract<31:24>(v3378)
  t354 = extract<23:16>(v3378)
  t355 = extract<15:8>(v3378)
  t356 = (v3489 - v3496)
  t357 = ((v3504 == 1) ? 0x1 : 0x0)
  t358 = (v3561 - v3568)
  t359 = ((v3576 == 1) ? 0x1 : 0x0)
  t360 = extract<31:0>(v3578)
  t361 = ((((v3576 == 1) ? 0x1 : 0x0) & ((v3504 == 1) ? 0x1 : 0x0)) & ((v3408 == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v3682)
  t363 = extract<63:56>(v3728)
  t364 = extract<55:48>(v3728)
  t365 = extract<47:40>(v3728)
  t366 = extract<39:32>(v3728)
  t367 = extract<31:24>(v3728)
  t368 = extract<23:16>(v3728)
  t369 = extract<15:8>(v3728)
  t370 = extract<63:56>(v3803)
  t371 = extract<55:48>(v3803)
  t372 = extract<47:40>(v3803)
  t373 = extract<39:32>(v3803)
  t374 = extract<31:24>(v3803)
  t375 = extract<23:16>(v3803)
  t376 = extract<15:8>(v3803)
  t377 = extract<63:56>(v3818)
  t378 = extract<55:48>(v3818)
  t379 = extract<47:40>(v3818)
  t380 = extract<39:32>(v3818)
  t381 = extract<31:24>(v3818)
  t382 = extract<23:16>(v3818)
  t383 = extract<15:8>(v3818)
  t384 = extract<63:56>(v3831)
  t385 = extract<55:48>(v3831)
  t386 = extract<47:40>(v3831)
  t387 = extract<39:32>(v3831)
  t388 = extract<31:24>(v3831)
  t389 = extract<23:16>(v3831)
  t390 = extract<15:8>(v3831)
  t391 = extract<63:56>(v3844)
  t392 = extract<55:48>(v3844)
  t393 = extract<47:40>(v3844)
  t394 = extract<39:32>(v3844)
  t395 = extract<31:24>(v3844)
  t396 = extract<23:16>(v3844)
  t397 = extract<15:8>(v3844)
  t398 = extract<63:56>(v3857)
  t399 = extract<55:48>(v3857)
  t400 = extract<47:40>(v3857)
  t401 = extract<39:32>(v3857)
  t402 = extract<31:24>(v3857)
  t403 = extract<23:16>(v3857)
  t404 = extract<15:8>(v3857)
  t405 = (v4807 - v4814)
  t406 = (extract<31:0>(v4830) & extract<31:0>(v4747))
  t407 = extract<63:56>(v4833)
  t408 = extract<55:48>(v4833)
  t409 = extract<47:40>(v4833)
  t410 = extract<39:32>(v4833)
  t411 = extract<31:24>(v4832)
  t412 = extract<23:16>(v4832)
  t413 = extract<15:8>(v4832)
  t414 = extract<63:56>(v4955)
  t415 = extract<55:48>(v4955)
  t416 = extract<47:40>(v4955)
  t417 = extract<39:32>(v4955)
  t418 = extract<31:24>(v4955)
  t419 = extract<23:16>(v4955)
  t420 = extract<15:8>(v4955)
  t421 = (v4982 - v4897)
  t422 = (extract<31:0>(v4955) + zext<?>(v4991))
  t423 = ((v4997 + 0xffffffff) + 0x1)
  t424 = extract<63:56>(v5155)
  t425 = extract<55:48>(v5155)
  t426 = extract<47:40>(v5155)
  t427 = extract<39:32>(v5155)
  t428 = extract<31:24>(v5155)
  t429 = extract<23:16>(v5155)
  t430 = extract<15:8>(v5155)
  t431 = (v5543 - v5550)
  t432 = (v5649 - v5656)
  t433 = (v5756 - v5770)
  t434 = extract<31:0>(v5958)
  t435 = ((((v3504 == 1) ? 0x1 : 0x0) & ((v3408 == 1) ? 0x1 : 0x0)) & ((v3576 == 1) ? 0x1 : 0x0))
  t436 = zext<?>(v5977)
  t437 = extract<63:56>(v6174)
  t438 = extract<55:48>(v6174)
  t439 = extract<47:40>(v6174)
  t440 = extract<39:32>(v6174)
  t441 = extract<31:24>(v6174)
  t442 = extract<23:16>(v6174)
  t443 = extract<15:8>(v6174)
  t444 = extract<63:56>(v6182)
  t445 = extract<55:48>(v6182)
  t446 = extract<47:40>(v6182)
  t447 = extract<39:32>(v6182)
  t448 = extract<31:24>(v6182)
  t449 = extract<23:16>(v6182)
  t450 = extract<15:8>(v6182)
  t451 = extract<63:56>(v6331)
  t452 = extract<55:48>(v6331)
  t453 = extract<47:40>(v6331)
  t454 = extract<39:32>(v6331)
  t455 = extract<31:24>(v6331)
  t456 = extract<23:16>(v6331)
  t457 = extract<15:8>(v6331)
  t458 = extract<63:56>(v6492)
  t459 = extract<55:48>(v6492)
  t460 = extract<47:40>(v6492)
  t461 = extract<39:32>(v6492)
  t462 = extract<31:24>(v6492)
  t463 = extract<23:16>(v6492)
  t464 = extract<15:8>(v6492)
  t465 = extract<63:56>(v6635)
  t466 = extract<55:48>(v6635)
  t467 = extract<47:40>(v6635)
  t468 = extract<39:32>(v6635)
  t469 = extract<31:24>(v6635)
  t470 = extract<23:16>(v6635)
  t471 = extract<15:8>(v6635)
  t472 = (v6825 - v6808)
  t473 = ((extract<31:0>(v6832) + extract<31:0>(v4955)) + zext<?>(v6841))
  t474 = extract<63:56>(v6939)
  t475 = extract<55:48>(v6939)
  t476 = extract<47:40>(v6939)
  t477 = extract<39:32>(v6939)
  t478 = extract<31:24>(v6939)
  t479 = extract<23:16>(v6939)
  t480 = extract<15:8>(v6939)
  t481 = extract<63:56>(v6970)
  t482 = extract<55:48>(v6970)
  t483 = extract<47:40>(v6970)
  t484 = extract<39:32>(v6970)
  t485 = extract<31:24>(v6970)
  t486 = extract<23:16>(v6970)
  t487 = extract<15:8>(v6970)
  t488 = extract<63:56>(v7506)
  t489 = extract<55:48>(v7506)
  t490 = extract<47:40>(v7506)
  t491 = extract<39:32>(v7506)
  t492 = extract<31:24>(v7506)
  t493 = extract<23:16>(v7506)
  t494 = extract<15:8>(v7506)
  t495 = extract<63:56>(v7510)
  t496 = extract<55:48>(v7510)
  t497 = extract<47:40>(v7510)
  t498 = extract<39:32>(v7510)
  t499 = extract<31:24>(v7510)
  t500 = extract<23:16>(v7510)
  t501 = extract<15:8>(v7510)
  t502 = extract<63:56>(v7526)
  t503 = extract<55:48>(v7526)
  t504 = extract<47:40>(v7526)
  t505 = extract<39:32>(v7526)
  t506 = extract<31:24>(v7526)
  t507 = extract<23:16>(v7526)
  t508 = extract<15:8>(v7526)
  t509 = extract<63:56>(v7484)
  t510 = extract<55:48>(v7484)
  t511 = extract<47:40>(v7484)
  t512 = extract<39:32>(v7484)
  t513 = extract<31:24>(v7484)
  t514 = extract<23:16>(v7484)
  t515 = extract<15:8>(v7484)
  t516 = extract<63:56>(v7518)
  t517 = extract<55:48>(v7518)
  t518 = extract<47:40>(v7518)
  t519 = extract<39:32>(v7518)
  t520 = extract<31:24>(v7518)
  t521 = extract<23:16>(v7518)
  t522 = extract<15:8>(v7518)
  t523 = extract<7:0>(v7763)
  t524 = (0x2 * extract<7:0>(v7763))
  t525 = (0x3 * extract<7:0>(v7763))
  t526 = (0x4 * extract<7:0>(v7763))
  t527 = (0x5 * extract<7:0>(v7763))
  t528 = (0x6 * extract<7:0>(v7763))
  t529 = (0x7 * extract<7:0>(v7763))
  t530 = (0x8 * extract<7:0>(v7763))
  t531 = (0x9 * extract<7:0>(v7763))
  t532 = (0xa * extract<7:0>(v7763))
  t533 = (0xb * extract<7:0>(v7763))
  t534 = (0xc * extract<7:0>(v7763))
  t535 = (0xd * extract<7:0>(v7763))
  t536 = (0xe * extract<7:0>(v7763))
  t537 = (0xf * extract<7:0>(v7763))
  t538 = (0x10 * extract<7:0>(v7763))
  t539 = (0x11 * extract<7:0>(v7763))
  t540 = (0x12 * extract<7:0>(v7763))
  t541 = (0x13 * extract<7:0>(v7763))
  t542 = (0x14 * extract<7:0>(v7763))
  t543 = (0x15 * extract<7:0>(v7763))
  t544 = (0x16 * extract<7:0>(v7763))
  t545 = (0x17 * extract<7:0>(v7763))
  t546 = (0x18 * extract<7:0>(v7763))
  t547 = (0x19 * extract<7:0>(v7763))
  t548 = (0x1a * extract<7:0>(v7763))
  t549 = (0x1b * extract<7:0>(v7763))
  t550 = (0x1c * extract<7:0>(v7763))
  t551 = (0x1d * extract<7:0>(v7763))
  t552 = (0x1e * extract<7:0>(v7763))
  t553 = (0x1f * extract<7:0>(v7763))
  t554 = (0x20 * extract<7:0>(v7763))
  t555 = (0x21 * extract<7:0>(v7763))
  t556 = (0x22 * extract<7:0>(v7763))
  t557 = (0x23 * extract<7:0>(v7763))
  t558 = (0x24 * extract<7:0>(v7763))
  t559 = (0x25 * extract<7:0>(v7763))
  t560 = (0x26 * extract<7:0>(v7763))
  t561 = (0x27 * extract<7:0>(v7763))
  t562 = (0x28 * extract<7:0>(v7763))
  t563 = (0x29 * extract<7:0>(v7763))
  t564 = (0x2a * extract<7:0>(v7763))
  t565 = (0x2b * extract<7:0>(v7763))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18175dca5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b7db29: mov rbp, rsp
    rbp = v2770;

    // 0x180b7db33: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180b7db46: mov r14, r9
    r14 = v2805;

    // 0x180b7db49: sub r14, rax
    r14 = t1;

    // 0x180b7db4c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180b7dbb4: mov rbx, rcx
    rbx = v2923;

    // 0x180b7dbbb: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180b7dbee: mov r8, rsi
    r8 = v2938;

    // 0x180b7dbf1: xor r8, rdx
    r8 = v2985;

    // 0x180b7dbf8: mov rcx, r8
    rcx = v2996;

    // 0x180b7dbff: mov rax, r8
    rax = v2996;

    // 0x180b7dc1a: mov r8, rsi
    r8 = v2938;

    // 0x180b7dc1d: xor r8, rdx
    r8 = v3036;

    // 0x180b7dc24: mov rcx, r8
    rcx = v3047;

    // 0x180b7dc2b: mov r10, r8
    r10 = v3047;

    // 0x180b7dc3f: mov r15, r10
    r15 = v3083;

    // 0x180b7dc59: mov r8, rsi
    r8 = v2938;

    // 0x180b7dc60: xor r8, rax
    r8 = v3105;

    // 0x180b7dc67: mov rcx, r8
    rcx = v3127;

    // 0x180b7dc6e: mov r10, r8
    r10 = v3127;

    // 0x180b7dca7: mov r8, rsi
    r8 = v2938;

    // 0x180b7dcaa: xor r8, rdx
    r8 = v3203;

    // 0x180b7dcb1: mov rcx, r8
    rcx = v3214;

    // 0x180b7dcb8: mov r10, r8
    r10 = v3214;

    // 0x180b7dce1: mov r13, rdx
    r13 = v3285;

    // 0x180b7dce4: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180b7dcf3: mov r8, rdx
    r8 = v3289;

    // 0x180b7dcf6: xor r8, rsi
    r8 = t2;

    // 0x180b7dcf9: imul r8, rsi
    r8 = t3;

    // 0x180b7dcfd: mov rcx, r8
    rcx = v3302;

    // 0x180b7dd00: shr rcx, 0x3c
    rcx = t4;

    // 0x180b7dd04: mov rax, r8
    rax = v3302;

    // 0x180b7dd07: shr rax, 0x20
    rax = t5;

    // 0x180b7dd0b: shr rax, cl
    rax = t6;

    // 0x180b7dd18: mov rbx, rdx
    rbx = v3289;

    // 0x180b7dd1b: xor rbx, r10
    rbx = t7;

    // 0x180b7dd1e: imul rbx, r10
    rbx = t8;

    // 0x180b7dd22: mov rcx, rbx
    rcx = v3342;

    // 0x180b7dd25: shr rcx, 0x3c
    rcx = t9;

    // 0x180b7dd29: mov r15, rbx
    r15 = v3342;

    // 0x180b7dd2c: shr r15, 0x20
    r15 = t10;

    // 0x180b7dd30: shr r15, cl
    r15 = t11;

    // 0x180b7dd33: xor rax, r8
    rax = t12;

    // 0x180b7dd36: imul rax, rsi
    rax = t13;

    // 0x180b7dd3a: xor r15, rbx
    r15 = t14;

    // 0x180b7dd3d: imul r15, r10
    r15 = t15;

    // 0x180b7dd41: xor r15, rax
    r15 = t16;

    // 0x180b7dd51: sete bl
    rbx = t17;

    // 0x180b7dd65: mov r8, rdx
    r8 = v3289;

    // 0x180b7dd68: xor r8, rsi
    r8 = t18;

    // 0x180b7dd6b: imul r8, rsi
    r8 = t19;

    // 0x180b7dd6f: mov rcx, r8
    rcx = v3438;

    // 0x180b7dd72: shr rcx, 0x3c
    rcx = t20;

    // 0x180b7dd76: mov r10, r8
    r10 = v3438;

    // 0x180b7dd79: shr r10, 0x20
    r10 = t21;

    // 0x180b7dd7d: shr r10, cl
    r10 = t22;

    // 0x180b7dd80: xor r10, r8
    r10 = t23;

    // 0x180b7dd83: imul r10, rsi
    r10 = t24;

    // 0x180b7dd8e: xor r10, rax
    r10 = t25;

    // 0x180b7dd9e: sete r15b
    r15 = t26;

    // 0x180b7ddb0: xor rdx, rsi
    rdx = t27;

    // 0x180b7ddb3: imul rdx, rsi
    rdx = t28;

    // 0x180b7ddb7: mov rcx, rdx
    rcx = v3521;

    // 0x180b7ddba: shr rcx, 0x3c
    rcx = t29;

    // 0x180b7ddbe: mov r10, rdx
    r10 = v3521;

    // 0x180b7ddc1: shr r10, 0x20
    r10 = t30;

    // 0x180b7ddc5: shr r10, cl
    r10 = t31;

    // 0x180b7ddc8: xor r10, rdx
    r10 = t32;

    // 0x180b7ddcb: imul r10, rsi
    r10 = t33;

    // 0x180b7ddcf: xor r10, rax
    r10 = t34;

    // 0x180b7dddf: sete r10b
    r10 = t35;

    // 0x180b7de01: mov r8, rdx
    r8 = v3595;

    // 0x180b7de17: mov rdi, r11
    rdi = v2817;

    // 0x180b7de28: or rax, rcx
    rax = v3651;

    // 0x180b7de2b: mov ecx, r10d
    rcx = t36;

    // 0x180b7de2e: and cl, r15b
    rcx = t37;

    // 0x180b7de31: and cl, bl
    rcx = t38;

    // 0x180b7de33: movzx ecx, cl
    rcx = t39;

    // 0x180b7de38: or rax, rcx
    rax = v3658;

    // 0x180b7de3b: or rax, r13
    rax = v3693;

    // 0x180b7de48: imul rcx, rax
    rcx = v3707;

    // 0x180b7de56: mul rdx
    rax = v3713;

    // 0x180b7de59: add rdx, rcx
    rdx = v3709;

    // 0x180b7de5c: xor r8, qword ptr [r12 + 0x120]
    r8 = t40;

    // 0x180b7de78: mov r8, rax
    r8 = v3748;

    // 0x180b7de96: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b7de9e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b7deaa: mov r13, qword ptr [r12 + 0x50]
    r13 = v2234;

    // 0x180b7deaf: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180b7debb: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180b7deca: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180b7ded6: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180b7defc: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x180b7df27: mov rax, r10
    rax = v3887;

    // 0x180b7df39: or rax, rcx
    rax = v3904;

    // 0x180b7df3c: mov rdx, r9
    rdx = v2805;

    // 0x180b7df42: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2866;

    // 0x180b7dfd4: mov r11, rdi
    r11 = v3631;

    // 0x180b7dfe7: mov rcx, r13
    rcx = v3816;

    // 0x180b7dfea: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2940;

    // 0x180b7dff8: mov rcx, r9
    rcx = v2805;

    // 0x180b7dffe: sub rcx, r8
    rcx = v4224;

    // 0x180b7e00e: add r8, rdi
    r8 = v4200;

    // 0x180b7e016: add r8, r10
    r8 = v4250;

    // 0x180b7e029: mov rcx, r9
    rcx = v4279;

    // 0x180b7e045: imul rdi, rcx
    rdi = v4299;

    // 0x180b7e073: imul rdi, rcx
    rdi = v4368;

    // 0x180b7e08e: mov r12, r11
    r12 = v4179;

    // 0x180b7e09b: mov r11, qword ptr [rbp - 0x30]
    r11 = v3289;

    // 0x180b7e09f: mov r10, r11
    r10 = v4420;

    // 0x180b7e0a2: xor r10, r9
    r10 = t41;

    // 0x180b7e0a5: imul r10, r9
    r10 = t42;

    // 0x180b7e0a9: mov rcx, r10
    rcx = v4431;

    // 0x180b7e0ac: shr rcx, 0x3c
    rcx = t43;

    // 0x180b7e0b0: mov rdi, r10
    rdi = v4431;

    // 0x180b7e0b3: shr rdi, 0x20
    rdi = t44;

    // 0x180b7e0b7: shr rdi, cl
    rdi = t45;

    // 0x180b7e0ce: xor rdi, r10
    rdi = t46;

    // 0x180b7e0d1: imul rdi, r9
    rdi = t47;

    // 0x180b7e0df: mov r10, r11
    r10 = v4420;

    // 0x180b7e0e2: xor r10, r9
    r10 = t48;

    // 0x180b7e0e5: imul r10, r9
    r10 = t49;

    // 0x180b7e0e9: mov rcx, r10
    rcx = v4503;

    // 0x180b7e0ec: shr rcx, 0x3c
    rcx = t50;

    // 0x180b7e0f0: mov rsi, r10
    rsi = v4503;

    // 0x180b7e0f3: shr rsi, 0x20
    rsi = t51;

    // 0x180b7e0f7: shr rsi, cl
    rsi = t52;

    // 0x180b7e0fa: xor rsi, r10
    rsi = t53;

    // 0x180b7e0fd: imul rsi, r9
    rsi = t54;

    // 0x180b7e101: xor rdi, rsi
    rdi = t55;

    // 0x180b7e10e: add r9, rdi
    r9 = t56;

    // 0x180b7e11b: mov r10, r11
    r10 = v4420;

    // 0x180b7e11e: mov rbx, r11
    rbx = v4420;

    // 0x180b7e121: xor r10, rdi
    r10 = t57;

    // 0x180b7e124: imul r10, rdi
    r10 = t58;

    // 0x180b7e128: mov rcx, r10
    rcx = v4573;

    // 0x180b7e12b: shr rcx, 0x3c
    rcx = t59;

    // 0x180b7e12f: mov r11, r10
    r11 = v4573;

    // 0x180b7e132: shr r11, 0x20
    r11 = t60;

    // 0x180b7e136: shr r11, cl
    r11 = t61;

    // 0x180b7e139: xor r11, r10
    r11 = t62;

    // 0x180b7e13c: imul r11, rdi
    r11 = t63;

    // 0x180b7e140: xor r11, rsi
    r11 = t64;

    // 0x180b7e14d: mov r10, rbx
    r10 = v4564;

    // 0x180b7e150: mov r13, rbx
    r13 = v4564;

    // 0x180b7e153: xor r10, rdi
    r10 = t65;

    // 0x180b7e156: imul r10, rdi
    r10 = t66;

    // 0x180b7e15a: mov rcx, r10
    rcx = v4633;

    // 0x180b7e15d: shr rcx, 0x3c
    rcx = t67;

    // 0x180b7e161: mov rbx, r10
    rbx = v4633;

    // 0x180b7e164: shr rbx, 0x20
    rbx = t68;

    // 0x180b7e168: shr rbx, cl
    rbx = t69;

    // 0x180b7e175: xor rcx, r11
    rcx = t70;

    // 0x180b7e178: xor rbx, r10
    rbx = t71;

    // 0x180b7e17b: imul rbx, rdi
    rbx = t72;

    // 0x180b7e17f: xor rbx, rsi
    rbx = t73;

    // 0x180b7e18c: xor r10, rbx
    r10 = t74;

    // 0x180b7e1aa: or r10, rcx
    r10 = t75;

    // 0x180b7e1ad: sete dil
    rdi = t76;

    // 0x180b7e1bb: mov r11, r13
    r11 = v4624;

    // 0x180b7e1be: xor r11, r10
    r11 = t77;

    // 0x180b7e1c1: imul r11, r10
    r11 = t78;

    // 0x180b7e1c5: mov rcx, r11
    rcx = v4760;

    // 0x180b7e1c8: shr rcx, 0x3c
    rcx = t79;

    // 0x180b7e1cc: mov rbx, r11
    rbx = v4760;

    // 0x180b7e1cf: shr rbx, 0x20
    rbx = t80;

    // 0x180b7e1d3: shr rbx, cl
    rbx = t81;

    // 0x180b7e1da: xor rbx, r11
    rbx = t82;

    // 0x180b7e1dd: imul rbx, r10
    rbx = t83;

    // 0x180b7e1e1: xor rbx, rsi
    rbx = t84;

    // 0x180b7e204: sete al
    rax = t85;

    // 0x180b7e207: and eax, edi
    rax = t86;

    // 0x180b7e20d: imul r9, rax
    r9 = t87;

    // 0x180b7e211: mov rax, qword ptr [rbp - 0x18]
    rax = v2866;

    // 0x180b7e222: sub r10, r9
    r10 = t88;

    // 0x180b7e23a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3844;

    // 0x180b7e23e: mov rax, rsi
    rax = v4893;

    // 0x180b7e241: and rax, rdi
    rax = t89;

    // 0x180b7e24b: mov rcx, r8
    rcx = v4826;

    // 0x180b7e25b: mov rdx, rsi
    rdx = v4893;

    // 0x180b7e25e: sub rdx, r8
    rdx = v4943;

    // 0x180b7e261: mov r13, rsi
    r13 = v4893;

    // 0x180b7e264: shr r13, 0x23
    r13 = t90;

    // 0x180b7e26f: mov rsi, r8
    rsi = v4826;

    // 0x180b7e276: and rdx, rdi
    rdx = t91;

    // 0x180b7e27c: adc r13d, 0
    r13 = t92;

    // 0x180b7e284: adc r13d, -1
    r13 = t93;

    // 0x180b7e288: sub r13d, esi
    r13 = t93;

    // 0x180b7e28b: shl r13, 0x23
    r13 = t94;

    // 0x180b7e28f: or r13, rdx
    r13 = t95;

    // 0x180b7e29c: mov rsi, r13
    rsi = v5038;

    // 0x180b7e29f: xor rsi, rax
    rsi = t96;

    // 0x180b7e2a2: imul rsi, rax
    rsi = t97;

    // 0x180b7e2a6: mov rcx, rsi
    rcx = v5056;

    // 0x180b7e2a9: shr rcx, 0x3c
    rcx = t98;

    // 0x180b7e2ad: mov rdi, rsi
    rdi = v5056;

    // 0x180b7e2b0: shr rdi, 0x20
    rdi = t99;

    // 0x180b7e2b4: shr rdi, cl
    rdi = t100;

    // 0x180b7e2b7: xor rdi, rsi
    rdi = t101;

    // 0x180b7e2ba: imul rdi, rax
    rdi = t102;

    // 0x180b7e2c8: mov rsi, r13
    rsi = v5038;

    // 0x180b7e2cb: xor rsi, rax
    rsi = t103;

    // 0x180b7e2ce: imul rsi, rax
    rsi = t104;

    // 0x180b7e2d2: mov rcx, rsi
    rcx = v5107;

    // 0x180b7e2d5: shr rcx, 0x3c
    rcx = t105;

    // 0x180b7e2d9: mov rdx, rsi
    rdx = v5107;

    // 0x180b7e2dc: shr rdx, 0x20
    rdx = t106;

    // 0x180b7e2e0: shr rdx, cl
    rdx = t107;

    // 0x180b7e2e3: xor rdx, rsi
    rdx = t108;

    // 0x180b7e2e6: imul rdx, rax
    rdx = t109;

    // 0x180b7e2ea: add r10, r9
    r10 = v4851;

    // 0x180b7e2ed: xor rdx, rdi
    rdx = t110;

    // 0x180b7e2f7: mov rax, rdx
    rax = v5155;

    // 0x180b7e2fa: sub rax, r10
    rax = t111;

    // 0x180b7e307: add r8, rax
    r8 = t112;

    // 0x180b7e314: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2938;

    // 0x180b7e318: mov rsi, rdx
    rsi = v5195;

    // 0x180b7e31b: xor rsi, rax
    rsi = v5193;

    // 0x180b7e322: mov rcx, rsi
    rcx = v5206;

    // 0x180b7e329: mov r9, rsi
    r9 = v5206;

    // 0x180b7e340: mov rbx, rdx
    rbx = v5195;

    // 0x180b7e343: mov r14, rdx
    r14 = v5195;

    // 0x180b7e346: xor rbx, rsi
    rbx = v5242;

    // 0x180b7e34d: mov rcx, rbx
    rcx = v5255;

    // 0x180b7e354: mov r11, rbx
    r11 = v5255;

    // 0x180b7e388: mov rax, r14
    rax = v5246;

    // 0x180b7e38b: xor rax, rsi
    rax = v5324;

    // 0x180b7e392: mov rcx, rax
    rcx = v5335;

    // 0x180b7e399: mov r11, rax
    r11 = v5335;

    // 0x180b7e3c4: mov rax, r14
    rax = v5246;

    // 0x180b7e3c7: xor rax, r12
    rax = v5391;

    // 0x180b7e3ce: mov rcx, rax
    rcx = v5402;

    // 0x180b7e3d5: mov r11, rax
    r11 = v5402;

    // 0x180b7e410: mov rsi, r13
    rsi = v5038;

    // 0x180b7e413: xor rsi, rax
    rsi = t113;

    // 0x180b7e416: imul rsi, rax
    rsi = t114;

    // 0x180b7e41a: mov rcx, rsi
    rcx = v5503;

    // 0x180b7e41d: shr rcx, 0x3c
    rcx = t115;

    // 0x180b7e421: mov r9, rsi
    r9 = v5503;

    // 0x180b7e424: shr r9, 0x20
    r9 = t116;

    // 0x180b7e428: shr r9, cl
    r9 = t117;

    // 0x180b7e42b: xor r9, rsi
    r9 = t118;

    // 0x180b7e42e: imul r9, rax
    r9 = t119;

    // 0x180b7e432: xor r9, rdi
    r9 = t120;

    // 0x180b7e444: setne cl
    rcx = t121;

    // 0x180b7e44b: sete sil
    rsi = t122;

    // 0x180b7e459: mov r9, r13
    r9 = v5038;

    // 0x180b7e45c: xor r9, rax
    r9 = t123;

    // 0x180b7e45f: imul r9, rax
    r9 = t124;

    // 0x180b7e463: mov rcx, r9
    rcx = v5593;

    // 0x180b7e466: shr rcx, 0x3c
    rcx = t125;

    // 0x180b7e46a: mov r11, r9
    r11 = v5593;

    // 0x180b7e46d: shr r11, 0x20
    r11 = t126;

    // 0x180b7e471: shr r11, cl
    r11 = t127;

    // 0x180b7e487: xor r11, r9
    r11 = t128;

    // 0x180b7e48a: imul r11, rax
    r11 = t129;

    // 0x180b7e48e: and sil, bl
    rsi = t130;

    // 0x180b7e491: xor r11, rdi
    r11 = t131;

    // 0x180b7e4a3: setne cl
    rcx = t132;

    // 0x180b7e4aa: sete bl
    rbx = t133;

    // 0x180b7e4b7: mov r9, r13
    r9 = v5038;

    // 0x180b7e4ba: xor r9, rax
    r9 = t134;

    // 0x180b7e4bd: imul r9, rax
    r9 = t135;

    // 0x180b7e4c1: mov rcx, r9
    rcx = v5699;

    // 0x180b7e4c4: shr rcx, 0x3c
    rcx = t136;

    // 0x180b7e4c8: mov r15, r9
    r15 = v5699;

    // 0x180b7e4cb: shr r15, 0x20
    r15 = t137;

    // 0x180b7e4cf: shr r15, cl
    r15 = t138;

    // 0x180b7e4dc: mov r11, qword ptr [rbp - 0x10]
    r11 = v4388;

    // 0x180b7e4e0: mov r14, qword ptr [rbp - 0x90]
    r14 = v4462;

    // 0x180b7e4eb: xor r15, r9
    r15 = t139;

    // 0x180b7e4ee: imul r15, rax
    r15 = t140;

    // 0x180b7e4f2: xor r15, rdi
    r15 = t141;

    // 0x180b7e507: setne al
    rax = t142;

    // 0x180b7e50f: sete sil
    rsi = t143;

    // 0x180b7e520: add r8, r10
    r8 = v5147;

    // 0x180b7e52d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2938;

    // 0x180b7e531: xor rdi, rsi
    rdi = v5825;

    // 0x180b7e538: mov rcx, rdi
    rcx = v5836;

    // 0x180b7e53f: mov rbx, rdi
    rbx = v5836;

    // 0x180b7e557: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2923;

    // 0x180b7e55b: mov r11, qword ptr [rbp - 0x88]
    r11 = v4416;

    // 0x180b7e576: sub r10, r8
    r10 = t144;

    // 0x180b7e57d: mov rcx, rbx
    rcx = v5876;

    // 0x180b7e580: sub rcx, r8
    rcx = t145;

    // 0x180b7e583: sub rcx, r10
    rcx = v5923;

    // 0x180b7e590: add r15, rcx
    r15 = t146;

    // 0x180b7e593: mov cl, byte ptr [rbp - 2]
    rcx = t147;

    // 0x180b7e596: and cl, byte ptr [rbp - 1]
    rcx = t148;

    // 0x180b7e599: and cl, byte ptr [rbp - 3]
    rcx = t149;

    // 0x180b7e59c: mov esi, ecx
    rsi = t150;

    // 0x180b7e5a4: movzx r12d, sil
    r12 = t151;

    // 0x180b7e5b5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3289;

    // 0x180b7e5b9: xor rdi, rsi
    rdi = t152;

    // 0x180b7e5bc: imul rdi, rsi
    rdi = t153;

    // 0x180b7e5c0: mov rcx, rdi
    rcx = v5999;

    // 0x180b7e5c3: shr rcx, 0x3c
    rcx = t154;

    // 0x180b7e5c7: mov r9, rdi
    r9 = v5999;

    // 0x180b7e5ca: shr r9, 0x20
    r9 = t155;

    // 0x180b7e5ce: shr r9, cl
    r9 = t156;

    // 0x180b7e5d1: xor r9, rdi
    r9 = t157;

    // 0x180b7e5d4: imul r9, rsi
    r9 = t158;

    // 0x180b7e5d8: xor r9, qword ptr [rbp - 0xc8]
    r9 = t159;

    // 0x180b7e5df: mov r14, qword ptr [rbp - 0x68]
    r14 = v3607;

    // 0x180b7e5eb: add rcx, r8
    rcx = v5817;

    // 0x180b7e5ee: mov rsi, r9
    rsi = v6039;

    // 0x180b7e5f1: sub rsi, r8
    rsi = t160;

    // 0x180b7e5f4: sub rsi, r10
    rsi = v6064;

    // 0x180b7e5f7: sub rsi, r15
    rsi = v6072;

    // 0x180b7e608: sub rdi, rcx
    rdi = t161;

    // 0x180b7e613: sub rsi, rdi
    rsi = v6080;

    // 0x180b7e620: add r8, rsi
    r8 = t162;

    // 0x180b7e623: add rcx, qword ptr [rbp - 0x70]
    rcx = t163;

    // 0x180b7e627: add rcx, rdi
    rcx = v6133;

    // 0x180b7e634: add rsi, rcx
    rsi = t164;

    // 0x180b7e63f: add rsi, r8
    rsi = v6151;

    // 0x180b7e642: mov r11, rsi
    r11 = v6174;

    // 0x180b7e657: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3803;

    // 0x180b7e65e: imul rsi, r8
    rsi = t165;

    // 0x180b7e66f: or rdx, qword ptr [rbp - 0x50]
    rdx = v2836;

    // 0x180b7e673: or rax, qword ptr [rbp - 0x78]
    rax = t166;

    // 0x180b7e677: or r14, qword ptr [rbp - 0x18]
    r14 = v5894;

    // 0x180b7e67f: or rdx, r14
    rdx = v6229;

    // 0x180b7e682: or rdx, qword ptr [rbp - 0x48]
    rdx = t167;

    // 0x180b7e686: or rdx, rax
    rdx = t168;

    // 0x180b7e689: imul rdx, r8
    rdx = t169;

    // 0x180b7e697: imul rax, rdx
    rax = t170;

    // 0x180b7e69b: add rax, rsi
    rax = t171;

    // 0x180b7e6a8: imul rsi, r8
    rsi = t172;

    // 0x180b7e6ac: imul rdx, rcx
    rdx = t173;

    // 0x180b7e6b0: add rdx, rsi
    rdx = t174;

    // 0x180b7e6b3: or r12, r10
    r12 = v6088;

    // 0x180b7e6ba: mov r15, r12
    r15 = v6318;

    // 0x180b7e6bd: add rdx, rax
    rdx = v6292;

    // 0x180b7e6c0: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2673;

    // 0x180b7e6ce: mov r11, rsi
    r11 = v6339;

    // 0x180b7e6db: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3818;

    // 0x180b7e6e2: imul rcx, rdi
    rcx = t175;

    // 0x180b7e6f0: imul rdx, rdi
    rdx = t176;

    // 0x180b7e6f4: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3728;

    // 0x180b7e6fb: sub rdi, r14
    rdi = t177;

    // 0x180b7e6fe: mov rax, qword ptr [rbp - 0x38]
    rax = v4874;

    // 0x180b7e702: or rax, qword ptr [rbp - 0x20]
    rax = v4833;

    // 0x180b7e706: mov r8, rdi
    r8 = v6381;

    // 0x180b7e709: imul r8, rax
    r8 = t178;

    // 0x180b7e70d: add r14, r8
    r14 = t179;

    // 0x180b7e710: sub rcx, r14
    rcx = t180;

    // 0x180b7e713: mov r12, qword ptr [rbp - 0x10]
    r12 = v5795;

    // 0x180b7e71b: add r8, rcx
    r8 = v6400;

    // 0x180b7e71e: sub rdi, r8
    rdi = t181;

    // 0x180b7e721: mov r10, qword ptr [rbp - 0x50]
    r10 = v6243;

    // 0x180b7e729: sub rdx, r14
    rdx = t182;

    // 0x180b7e72c: sub rdx, rdi
    rdx = v6448;

    // 0x180b7e72f: sub rdx, rcx
    rdx = v6456;

    // 0x180b7e732: add rcx, r14
    rcx = v6404;

    // 0x180b7e735: add rcx, rdi
    rcx = v6472;

    // 0x180b7e73c: add rcx, rdx
    rcx = v6480;

    // 0x180b7e74d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3831;

    // 0x180b7e754: imul rcx, rdi
    rcx = t183;

    // 0x180b7e762: imul rdx, rdi
    rdx = t184;

    // 0x180b7e766: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4826;

    // 0x180b7e76d: sub rdi, rsi
    rdi = v6513;

    // 0x180b7e770: mov r8, rdi
    r8 = v6527;

    // 0x180b7e773: imul r8, rax
    r8 = t185;

    // 0x180b7e777: add rsi, r8
    rsi = v6537;

    // 0x180b7e77a: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4917;

    // 0x180b7e781: sub r14, r8
    r14 = t186;

    // 0x180b7e784: add rcx, r14
    rcx = t187;

    // 0x180b7e78b: add r8, rcx
    r8 = v6537;

    // 0x180b7e78e: sub rdi, r8
    rdi = t188;

    // 0x180b7e791: add rdx, r14
    rdx = t189;

    // 0x180b7e798: sub rdx, rdi
    rdx = v6587;

    // 0x180b7e79b: sub rdx, rcx
    rdx = v6599;

    // 0x180b7e79e: add rcx, rsi
    rcx = v6541;

    // 0x180b7e7a1: add rcx, rdi
    rcx = v6615;

    // 0x180b7e7a8: add rcx, rdx
    rcx = v6623;

    // 0x180b7e7bc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3844;

    // 0x180b7e7c0: imul rdi, rsi
    rdi = t190;

    // 0x180b7e7ce: mov r14, r13
    r14 = v5038;

    // 0x180b7e7d1: xor r14, r12
    r14 = t191;

    // 0x180b7e7d4: imul r14, r12
    r14 = t192;

    // 0x180b7e7d8: mov rcx, r14
    rcx = v6673;

    // 0x180b7e7db: shr rcx, 0x3c
    rcx = t193;

    // 0x180b7e7df: mov r8, r14
    r8 = v6673;

    // 0x180b7e7e2: shr r8, 0x20
    r8 = t194;

    // 0x180b7e7e6: shr r8, cl
    r8 = t195;

    // 0x180b7e7f3: add rdx, rdi
    rdx = t196;

    // 0x180b7e7f6: xor r8, r14
    r8 = t197;

    // 0x180b7e7f9: imul r8, r12
    r8 = t198;

    // 0x180b7e807: xor r13, rdi
    r13 = t199;

    // 0x180b7e80a: imul r13, rdi
    r13 = t200;

    // 0x180b7e80e: mov rcx, r13
    rcx = v6732;

    // 0x180b7e811: shr rcx, 0x3c
    rcx = t201;

    // 0x180b7e815: mov r14, r13
    r14 = v6732;

    // 0x180b7e818: shr r14, 0x20
    r14 = t202;

    // 0x180b7e81c: shr r14, cl
    r14 = t203;

    // 0x180b7e81f: xor r14, r13
    r14 = t204;

    // 0x180b7e822: imul r14, rdi
    r14 = t205;

    // 0x180b7e826: xor r14, r8
    r14 = t206;

    // 0x180b7e833: xor rcx, r14
    rcx = t207;

    // 0x180b7e840: add r8, rcx
    r8 = t208;

    // 0x180b7e843: mov r12, qword ptr [rbp - 0x38]
    r12 = v4874;

    // 0x180b7e84b: mov rdi, r8
    rdi = v6790;

    // 0x180b7e858: and rdi, r13
    rdi = t209;

    // 0x180b7e85b: lea rcx, [rdx + rsi]
    rcx = v6656;

    // 0x180b7e85f: add rsi, r8
    rsi = t210;

    // 0x180b7e862: and rsi, r13
    rsi = t211;

    // 0x180b7e865: shr r8, 0x23
    r8 = t212;

    // 0x180b7e86c: adc r8d, dword ptr [rbp - 0xa8]
    r8 = t213;

    // 0x180b7e873: shl r8, 0x23
    r8 = t214;

    // 0x180b7e877: or r8, rsi
    r8 = t215;

    // 0x180b7e884: imul rdi, r8
    rdi = t216;

    // 0x180b7e888: sub rdi, rcx
    rdi = t217;

    // 0x180b7e88b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5795;

    // 0x180b7e893: add rcx, rdi
    rcx = v6815;

    // 0x180b7e896: add rdi, rdx
    rdi = v6800;

    // 0x180b7e899: or rax, qword ptr [rbp - 0x30]
    rax = v6391;

    // 0x180b7e89d: or rax, r10
    rax = v6906;

    // 0x180b7e8a0: or r10, r15
    r10 = v6329;

    // 0x180b7e8aa: add rdi, rcx
    rdi = v6890;

    // 0x180b7e8be: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3857;

    // 0x180b7e8c5: imul rcx, rdx
    rcx = t218;

    // 0x180b7e8cd: add rcx, rdx
    rcx = v6960;

    // 0x180b7e8d7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2938;

    // 0x180b7e8db: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3887;

    // 0x180b7e8e2: sub rcx, rdx
    rcx = v6989;

    // 0x180b7e8e5: mov r14, qword ptr [rbp - 0x40]
    r14 = v5981;

    // 0x180b7e8e9: or rax, r14
    rax = v6913;

    // 0x180b7e8ec: or rax, rsi
    rax = v7003;

    // 0x180b7e8f3: add rax, rdx
    rax = v6991;

    // 0x180b7e8fd: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3771;

    // 0x180b7e904: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3870;

    // 0x180b7e90f: mov rax, qword ptr [rbp - 0x108]
    rax = v3748;

    // 0x180b7e919: add rdx, rcx
    rdx = v7044;

    // 0x180b7e91c: add rdx, qword ptr [rbp - 0x110]
    rdx = v3911;

    // 0x180b7e93b: add rax, qword ptr [rbp - 0xb0]
    rax = t219;

    // 0x180b7e950: sub rcx, rax
    rcx = v7107;

    // 0x180b7e953: mov r10, qword ptr [rbp - 0x18]
    r10 = v5894;

    // 0x180b7e95b: add rcx, rax
    rcx = v7103;

    // 0x180b7e95e: sub rbx, rcx
    rbx = v5876;

    // 0x180b7e96e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3607;

    // 0x180b7e976: mov r8, qword ptr [rbp - 0x70]
    r8 = v3790;

    // 0x180b7e97a: lea rdx, [rax + r8]
    rdx = v7155;

    // 0x180b7e97e: add rdx, rcx
    rdx = v7157;

    // 0x180b7e98e: add rcx, r8
    rcx = v7155;

    // 0x180b7e991: add rcx, rax
    rcx = v7177;

    // 0x180b7e9a5: add rax, rdi
    rax = v7195;

    // 0x180b7e9ca: add rax, r9
    rax = t220;

    // 0x180b7e9de: add rcx, rax
    rcx = v7255;

    // 0x180b7e9f2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4833;

    // 0x180b7e9f6: imul rax, rcx
    rax = t221;

    // 0x180b7ea04: imul rdi, rcx
    rdi = t222;

    // 0x180b7ea12: add rcx, rdi
    rcx = t223;

    // 0x180b7ea19: sub rdi, rcx
    rdi = v7292;

    // 0x180b7ea26: lea r8, [rdi + rdx]
    r8 = t224;

    // 0x180b7ea2e: sub rdi, r8
    rdi = v7310;

    // 0x180b7ea3b: add r9, rdi
    r9 = t225;

    // 0x180b7ea42: sub rdi, r9
    rdi = v7326;

    // 0x180b7ea45: add rdx, rdi
    rdx = t226;

    // 0x180b7ea4c: sub rdi, rdx
    rdi = v7348;

    // 0x180b7ea59: add r10, rdi
    r10 = t227;

    // 0x180b7ea60: add rax, qword ptr [rbp - 0xf0]
    rax = t228;

    // 0x180b7ea67: add rax, rcx
    rax = v7390;

    // 0x180b7ea6a: add rax, r8
    rax = v7398;

    // 0x180b7ea6d: add rax, r9
    rax = v7406;

    // 0x180b7ea70: add rax, rdx
    rax = v7414;

    // 0x180b7ea73: add rax, r10
    rax = v7422;

    // 0x180b7ea80: add rcx, rax
    rcx = t229;

    // 0x180b7ea83: add rcx, qword ptr [rbp - 0x28]
    rcx = t230;

    // 0x180b7ea87: mov r12, r11
    r12 = v6363;

    // 0x180b7ea91: pop rbp
    rbp = v2057;

    // 0x1803f6a92: mov rsp, r12
    rsp = v7456;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6331;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6492;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6635;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6939;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6970;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v7021;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v7498;

    // 0x180198970: mov r8, rcx
    r8 = v7498;

    // 0x180198973: imul r8, rax
    r8 = t231;

    // 0x180198977: mov r14, r8
    r14 = v7636;

    // 0x18019897a: shr r14, 0x20
    r14 = t232;

    // 0x18019897e: mov rcx, r8
    rcx = v7636;

    // 0x180198981: shr rcx, 0x3c
    rcx = t233;

    // 0x180198985: shr r14, cl
    r14 = t234;

    // 0x180198988: mov rsi, rdx
    rsi = v7500;

    // 0x18019898b: xor r14, r8
    r14 = t235;

    // 0x18019898e: imul r14, rax
    r14 = t236;

    // 0x180198992: xor r14, rdi
    r14 = t237;

    // 0x18019899f: imul rax, r14
    rax = t238;

    // 0x1801989aa: neg rax
    rax = t239;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t240;

    // 0x1801989c6: neg rax
    rax = t241;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t242;

    // 0x1801989e2: neg rax
    rax = t243;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t244;

    // 0x180198a01: xor r8, rdi
    r8 = t245;

    // 0x180198a04: xor r8, rax
    r8 = t246;

    // 0x180198a11: imul rax, r14
    rax = t247;

    // 0x180198a1c: sub r9, rax
    r9 = t248;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t249;
    *(uint8_t*)0x7fff001fee4e = t250;
    *(uint8_t*)0x7fff001fee4d = t251;
    *(uint8_t*)0x7fff001fee4c = t252;
    *(uint8_t*)0x7fff001fee4b = t253;
    *(uint8_t*)0x7fff001fee4a = t254;
    *(uint8_t*)0x7fff001fee49 = t255;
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
    *(uint8_t*)0x7fff001fee7f = t256;
    *(uint8_t*)0x7fff001fee7e = t257;
    *(uint8_t*)0x7fff001fee7d = t258;
    *(uint8_t*)0x7fff001fee7c = t259;
    *(uint8_t*)0x7fff001fee7b = t260;
    *(uint8_t*)0x7fff001fee7a = t261;
    *(uint8_t*)0x7fff001fee79 = t262;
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
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001feebf = t270;
    *(uint8_t*)0x7fff001feebe = t271;
    *(uint8_t*)0x7fff001feebd = t272;
    *(uint8_t*)0x7fff001feebc = t273;
    *(uint8_t*)0x7fff001feebb = t274;
    *(uint8_t*)0x7fff001feeba = t275;
    *(uint8_t*)0x7fff001feeb9 = t276;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t277;
    *(uint8_t*)0x7fff001feec6 = t278;
    *(uint8_t*)0x7fff001feec5 = t279;
    *(uint8_t*)0x7fff001feec4 = t280;
    *(uint8_t*)0x7fff001feec3 = t281;
    *(uint8_t*)0x7fff001feec2 = t282;
    *(uint8_t*)0x7fff001feec1 = t283;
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
    *(uint8_t*)0x7fff001feee7 = t284;
    *(uint8_t*)0x7fff001feee6 = t285;
    *(uint8_t*)0x7fff001feee5 = t286;
    *(uint8_t*)0x7fff001feee4 = t287;
    *(uint8_t*)0x7fff001feee3 = t288;
    *(uint8_t*)0x7fff001feee2 = t289;
    *(uint8_t*)0x7fff001feee1 = t290;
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
    *(uint8_t*)0x7fff001feeff = t291;
    *(uint8_t*)0x7fff001feefe = t292;
    *(uint8_t*)0x7fff001feefd = t293;
    *(uint8_t*)0x7fff001feefc = t294;
    *(uint8_t*)0x7fff001feefb = t295;
    *(uint8_t*)0x7fff001feefa = t296;
    *(uint8_t*)0x7fff001feef9 = t297;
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
    *(uint8_t*)0x7fff001fef0f = t298;
    *(uint8_t*)0x7fff001fef0e = t299;
    *(uint8_t*)0x7fff001fef0d = t300;
    *(uint8_t*)0x7fff001fef0c = t301;
    *(uint8_t*)0x7fff001fef0b = t302;
    *(uint8_t*)0x7fff001fef0a = t303;
    *(uint8_t*)0x7fff001fef09 = t304;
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
    *(uint8_t*)0x7fff001fef37 = t305;
    *(uint8_t*)0x7fff001fef36 = t306;
    *(uint8_t*)0x7fff001fef35 = t307;
    *(uint8_t*)0x7fff001fef34 = t308;
    *(uint8_t*)0x7fff001fef33 = t309;
    *(uint8_t*)0x7fff001fef32 = t310;
    *(uint8_t*)0x7fff001fef31 = t311;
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
    *(uint8_t*)0x7fff001fef67 = t312;
    *(uint8_t*)0x7fff001fef66 = t313;
    *(uint8_t*)0x7fff001fef65 = t314;
    *(uint8_t*)0x7fff001fef64 = t315;
    *(uint8_t*)0x7fff001fef63 = t316;
    *(uint8_t*)0x7fff001fef62 = t317;
    *(uint8_t*)0x7fff001fef61 = t318;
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
    *(uint8_t*)0x7fff001fef7f = t319;
    *(uint8_t*)0x7fff001fef7e = t320;
    *(uint8_t*)0x7fff001fef7d = t321;
    *(uint8_t*)0x7fff001fef7c = t322;
    *(uint8_t*)0x7fff001fef7b = t323;
    *(uint8_t*)0x7fff001fef7a = t324;
    *(uint8_t*)0x7fff001fef79 = t325;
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
    *(uint8_t*)0x7fff001fefbf = t326;
    *(uint8_t*)0x7fff001fefbe = t327;
    *(uint8_t*)0x7fff001fefbd = t328;
    *(uint8_t*)0x7fff001fefbc = t329;
    *(uint8_t*)0x7fff001fefbb = t330;
    *(uint8_t*)0x7fff001fefba = t331;
    *(uint8_t*)0x7fff001fefb9 = t332;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039b932: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18175dcb6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18175dcc7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b7db28: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b7db3b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x180b7db60: cmp r11, rax
    *(bytes<0>*)<sym> = 0xde2fe8e79253eed1;

    // 0x180b7db66: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2836;

    // 0x180b7db76: cmp r11, rax
    *(bytes<0>*)<sym> = 0xde2fe8e79253eed2;

    // 0x180b7db7c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2866;

    // 0x180b7db9b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9caf0a4d4752a4f7;

    // 0x180b7dbae: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9caf0a4d4752a4f8;

    // 0x180b7dbb7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2923;

    // 0x180b7dbcb: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2940;

    // 0x180b7dbdb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x88ce94b4149b465c;

    // 0x180b7dbe1: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x180b7dc5c: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2938;

    // 0x180b7dc82: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x83;
    *(uint8_t*)0x7fff001fed5e = 0xc8;
    *(uint8_t*)0x7fff001fed5d = 0x51;
    *(uint8_t*)0x7fff001fed5c = 0x63;
    *(uint8_t*)0x7fff001fed5b = 0x63;
    *(uint8_t*)0x7fff001fed5a = 0x82;
    *(uint8_t*)0x7fff001fed59 = 0xc0;
    *(uint64_t*)0x7fff001fed58 = v3094;

    // 0x180b7dcdb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8a374ae430fff5b0;

    // 0x180b7dd4e: cmp r15, rcx
    *(bytes<0>*)<sym> = t340;

    // 0x180b7dd54: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t341;
    *(uint8_t*)0x7fff001fee2f = t341;

    // 0x180b7dd61: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t342;
    *(uint8_t*)0x7fff001fee06 = t343;
    *(uint8_t*)0x7fff001fee05 = t344;
    *(uint8_t*)0x7fff001fee04 = t345;
    *(uint8_t*)0x7fff001fee03 = t346;
    *(uint8_t*)0x7fff001fee02 = t347;
    *(uint8_t*)0x7fff001fee01 = t348;
    *(uint64_t*)0x7fff001fee00 = v3289;

    // 0x180b7dd87: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t349;
    *(uint8_t*)0x7fff001fed6e = t350;
    *(uint8_t*)0x7fff001fed6d = t351;
    *(uint8_t*)0x7fff001fed6c = t352;
    *(uint8_t*)0x7fff001fed6b = t353;
    *(uint8_t*)0x7fff001fed6a = t354;
    *(uint8_t*)0x7fff001fed69 = t355;
    *(uint64_t*)0x7fff001fed68 = v3378;

    // 0x180b7dd9b: cmp r10, rcx
    *(bytes<0>*)<sym> = t356;

    // 0x180b7dda2: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t357;
    *(uint8_t*)0x7fff001fee2e = t357;

    // 0x180b7dddc: cmp r10, rcx
    *(bytes<0>*)<sym> = t358;

    // 0x180b7dde3: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t359;
    *(uint8_t*)0x7fff001fee2d = t359;

    // 0x180b7de0b: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3607;

    // 0x180b7de2b: mov ecx, r10d
    *(bytes<0>*)<sym> = t360;

    // 0x180b7de33: movzx ecx, cl
    *(bytes<0>*)<sym> = t361;
    *(bytes<0>*)<sym> = t362;

    // 0x180b7de64: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t363;
    *(uint8_t*)0x7fff001fed56 = t364;
    *(uint8_t*)0x7fff001fed55 = t365;
    *(uint8_t*)0x7fff001fed54 = t366;
    *(uint8_t*)0x7fff001fed53 = t367;
    *(uint8_t*)0x7fff001fed52 = t368;
    *(uint8_t*)0x7fff001fed51 = t369;
    *(uint64_t*)0x7fff001fed50 = v3728;

    // 0x180b7de7b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3748;

    // 0x180b7de8f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3771;

    // 0x180b7de9a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x74;
    *(uint8_t*)0x7fff001fedc6 = 0x58;
    *(uint8_t*)0x7fff001fedc5 = 0x6b;
    *(uint8_t*)0x7fff001fedc4 = 0x26;
    *(uint8_t*)0x7fff001fedc3 = 0xed;
    *(uint8_t*)0x7fff001fedc2 = 0x9;
    *(uint8_t*)0x7fff001fedc1 = 0x20;
    *(uint64_t*)0x7fff001fedc0 = v3790;

    // 0x180b7dea3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t370;
    *(uint8_t*)0x7fff001fed76 = t371;
    *(uint8_t*)0x7fff001fed75 = t372;
    *(uint8_t*)0x7fff001fed74 = t373;
    *(uint8_t*)0x7fff001fed73 = t374;
    *(uint8_t*)0x7fff001fed72 = t375;
    *(uint8_t*)0x7fff001fed71 = t376;
    *(uint64_t*)0x7fff001fed70 = v3803;

    // 0x180b7deb4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t377;
    *(uint8_t*)0x7fff001fed66 = t378;
    *(uint8_t*)0x7fff001fed65 = t379;
    *(uint8_t*)0x7fff001fed64 = t380;
    *(uint8_t*)0x7fff001fed63 = t381;
    *(uint8_t*)0x7fff001fed62 = t382;
    *(uint8_t*)0x7fff001fed61 = t383;
    *(uint64_t*)0x7fff001fed60 = v3818;

    // 0x180b7dec3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t384;
    *(uint8_t*)0x7fff001fed4e = t385;
    *(uint8_t*)0x7fff001fed4d = t386;
    *(uint8_t*)0x7fff001fed4c = t387;
    *(uint8_t*)0x7fff001fed4b = t388;
    *(uint8_t*)0x7fff001fed4a = t389;
    *(uint8_t*)0x7fff001fed49 = t390;
    *(uint64_t*)0x7fff001fed48 = v3831;

    // 0x180b7ded2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t391;
    *(uint8_t*)0x7fff001fedd6 = t392;
    *(uint8_t*)0x7fff001fedd5 = t393;
    *(uint8_t*)0x7fff001fedd4 = t394;
    *(uint8_t*)0x7fff001fedd3 = t395;
    *(uint8_t*)0x7fff001fedd2 = t396;
    *(uint8_t*)0x7fff001fedd1 = t397;
    *(uint64_t*)0x7fff001fedd0 = v3844;

    // 0x180b7dede: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t398;
    *(uint8_t*)0x7fff001fed36 = t399;
    *(uint8_t*)0x7fff001fed35 = t400;
    *(uint8_t*)0x7fff001fed34 = t401;
    *(uint8_t*)0x7fff001fed33 = t402;
    *(uint8_t*)0x7fff001fed32 = t403;
    *(uint8_t*)0x7fff001fed31 = t404;
    *(uint64_t*)0x7fff001fed30 = v3857;

    // 0x180b7deed: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3870;

    // 0x180b7df04: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3887;

    // 0x180b7df20: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3911;

    // 0x180b7df2e: cmp rcx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b7df81: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x180b7df8b: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b7dfb3: cmp bx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b7e04c: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v3816;

    // 0x180b7e07d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4388;

    // 0x180b7e0c7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x2b;
    *(uint8_t*)0x7fff001feda6 = 0x2;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x8;
    *(uint8_t*)0x7fff001feda3 = 0x1f;
    *(uint8_t*)0x7fff001feda2 = 0x2f;
    *(uint8_t*)0x7fff001feda1 = 0x6e;
    *(uint64_t*)0x7fff001feda0 = v4462;

    // 0x180b7e18f: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x56;
    *(uint8_t*)0x7fff001fedae = 0x1a;
    *(uint8_t*)0x7fff001fedad = 0xa1;
    *(uint8_t*)0x7fff001fedac = 0xfd;
    *(uint8_t*)0x7fff001fedab = 0x1a;
    *(uint8_t*)0x7fff001fedaa = 0xee;
    *(uint8_t*)0x7fff001feda9 = 0xef;
    *(uint64_t*)0x7fff001feda8 = v4416;

    // 0x180b7e1a5: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0xe51110f6;

    // 0x180b7e1d6: mov dword ptr [rdx + rax], r14d
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint8_t*)0x20 = 0x1;
    *(uint32_t*)0x20 = 0x1;

    // 0x180b7e1ee: cmp rbx, rax
    *(bytes<0>*)<sym> = t405;

    // 0x180b7e207: and eax, edi
    *(bytes<0>*)<sym> = t406;

    // 0x180b7e209: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t407;
    *(uint8_t*)0x7fff001fee16 = t408;
    *(uint8_t*)0x7fff001fee15 = t409;
    *(uint8_t*)0x7fff001fee14 = t410;
    *(uint8_t*)0x7fff001fee13 = t411;
    *(uint8_t*)0x7fff001fee12 = t412;
    *(uint8_t*)0x7fff001fee11 = t413;
    *(uint64_t*)0x7fff001fee10 = v4833;

    // 0x180b7e228: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4874;

    // 0x180b7e244: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4826;

    // 0x180b7e251: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4917;

    // 0x180b7e268: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t414;
    *(uint8_t*)0x7fff001fed8e = t415;
    *(uint8_t*)0x7fff001fed8d = t416;
    *(uint8_t*)0x7fff001fed8c = t417;
    *(uint8_t*)0x7fff001fed8b = t418;
    *(uint8_t*)0x7fff001fed8a = t419;
    *(uint8_t*)0x7fff001fed89 = t420;
    *(uint64_t*)0x7fff001fed88 = v4955;

    // 0x180b7e279: cmp rdx, rax
    *(bytes<0>*)<sym> = t421;

    // 0x180b7e27c: adc r13d, 0
    *(bytes<0>*)<sym> = t422;

    // 0x180b7e280: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180b7e284: adc r13d, -1
    *(bytes<0>*)<sym> = t423;

    // 0x180b7e2f0: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t424;
    *(uint8_t*)0x7fff001fed86 = t425;
    *(uint8_t*)0x7fff001fed85 = t426;
    *(uint8_t*)0x7fff001fed84 = t427;
    *(uint8_t*)0x7fff001fed83 = t428;
    *(uint8_t*)0x7fff001fed82 = t429;
    *(uint8_t*)0x7fff001fed81 = t430;
    *(uint64_t*)0x7fff001fed80 = v5155;

    // 0x180b7e3f9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xdc;
    *(uint8_t*)0x7fff001fedb6 = 0xef;
    *(uint8_t*)0x7fff001fedb5 = 0x56;
    *(uint8_t*)0x7fff001fedb4 = 0x5f;
    *(uint8_t*)0x7fff001fedb3 = 0xaf;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xbf;
    *(uint64_t*)0x7fff001fedb0 = v5458;

    // 0x180b7e441: cmp r9, rax
    *(bytes<0>*)<sym> = t431;

    // 0x180b7e447: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5567;

    // 0x180b7e482: mov word ptr [rcx + r15], r14w
    *(uint16_t*)0x7fff001fed08 = 0x10f6;

    // 0x180b7e4a0: cmp r11, rax
    *(bytes<0>*)<sym> = t432;

    // 0x180b7e4a6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5673;

    // 0x180b7e4e7: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x7fff001fed0f = 0x2b;
    *(uint8_t*)0x7fff001fed0e = 0x2;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x8;
    *(uint8_t*)0x7fff001fed0b = 0x1f;
    *(uint8_t*)0x7fff001fed0a = 0x2f;
    *(uint8_t*)0x7fff001fed09 = 0x6e;
    *(uint64_t*)0x7fff001fed08 = v5732;

    // 0x180b7e504: cmp r15, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x180b7e518: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5795;

    // 0x180b7e568: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5894;

    // 0x180b7e59c: mov esi, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x180b7e5a4: movzx r12d, sil
    *(bytes<0>*)<sym> = t435;
    *(bytes<0>*)<sym> = t436;

    // 0x180b7e60f: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6088;

    // 0x180b7e637: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5981;

    // 0x180b7e645: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t437;
    *(uint8_t*)0x7fff001fee0e = t438;
    *(uint8_t*)0x7fff001fee0d = t439;
    *(uint8_t*)0x7fff001fee0c = t440;
    *(uint8_t*)0x7fff001fee0b = t441;
    *(uint8_t*)0x7fff001fee0a = t442;
    *(uint8_t*)0x7fff001fee09 = t443;
    *(uint64_t*)0x7fff001fee08 = v6174;

    // 0x180b7e664: cmp qword ptr [rbp - 0x80], 0
    *(bytes<0>*)<sym> = v5458;

    // 0x180b7e67b: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6243;

    // 0x180b7e6c7: mov qword ptr [rsi], r11
    *(uint8_t*)0x7fff001fee47 = t444;
    *(uint8_t*)0x7fff001fee46 = t445;
    *(uint8_t*)0x7fff001fee45 = t446;
    *(uint8_t*)0x7fff001fee44 = t447;
    *(uint8_t*)0x7fff001fee43 = t448;
    *(uint8_t*)0x7fff001fee42 = t449;
    *(uint8_t*)0x7fff001fee41 = t450;
    *(uint64_t*)0x7fff001fee40 = v6182;

    // 0x180b7e6ca: mov qword ptr [rsi + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t451;
    *(uint8_t*)0x7fff001fee7e = t452;
    *(uint8_t*)0x7fff001fee7d = t453;
    *(uint8_t*)0x7fff001fee7c = t454;
    *(uint8_t*)0x7fff001fee7b = t455;
    *(uint8_t*)0x7fff001fee7a = t456;
    *(uint8_t*)0x7fff001fee79 = t457;
    *(uint64_t*)0x7fff001fee78 = v6331;

    // 0x180b7e73f: mov qword ptr [rsi + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t458;
    *(uint8_t*)0x7fff001feebe = t459;
    *(uint8_t*)0x7fff001feebd = t460;
    *(uint8_t*)0x7fff001feebc = t461;
    *(uint8_t*)0x7fff001feebb = t462;
    *(uint8_t*)0x7fff001feeba = t463;
    *(uint8_t*)0x7fff001feeb9 = t464;
    *(uint64_t*)0x7fff001feeb8 = v6492;

    // 0x180b7e7ab: mov qword ptr [r11 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t465;
    *(uint8_t*)0x7fff001feec6 = t466;
    *(uint8_t*)0x7fff001feec5 = t467;
    *(uint8_t*)0x7fff001feec4 = t468;
    *(uint8_t*)0x7fff001feec3 = t469;
    *(uint8_t*)0x7fff001feec2 = t470;
    *(uint8_t*)0x7fff001feec1 = t471;
    *(uint64_t*)0x7fff001feec0 = v6635;

    // 0x180b7e869: cmp rsi, rdi
    *(bytes<0>*)<sym> = t472;

    // 0x180b7e86c: adc r8d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t473;

    // 0x180b7e8ad: mov qword ptr [r11 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t474;
    *(uint8_t*)0x7fff001feefe = t475;
    *(uint8_t*)0x7fff001feefd = t476;
    *(uint8_t*)0x7fff001feefc = t477;
    *(uint8_t*)0x7fff001feefb = t478;
    *(uint8_t*)0x7fff001feefa = t479;
    *(uint8_t*)0x7fff001feef9 = t480;
    *(uint64_t*)0x7fff001feef8 = v6939;

    // 0x180b7e8d0: mov qword ptr [r11 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t481;
    *(uint8_t*)0x7fff001fef0e = t482;
    *(uint8_t*)0x7fff001fef0d = t483;
    *(uint8_t*)0x7fff001fef0c = t484;
    *(uint8_t*)0x7fff001fef0b = t485;
    *(uint8_t*)0x7fff001fef0a = t486;
    *(uint8_t*)0x7fff001fef09 = t487;
    *(uint64_t*)0x7fff001fef08 = v6970;

    // 0x180b7e8f6: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7021;

    // 0x180b7e923: mov qword ptr [r11 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7063;

    // 0x180b7e92a: mov qword ptr [r11 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7050;

    // 0x180b7e9a8: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7207;

    // 0x180b7e9b9: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7226;

    // 0x180b7e9e1: mov qword ptr [r11 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7263;

    // 0x1803f6a95: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x6a;
    *(uint64_t*)0x7fff001fee38 = 0x1803f6a9a;

    // 0x1803f6aa2: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x6a;
    *(uint64_t*)0x7fff001feff8 = 0x1803f6aa7;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t488;
    *(uint8_t*)0x7fff001feff6 = t489;
    *(uint8_t*)0x7fff001feff5 = t490;
    *(uint8_t*)0x7fff001feff4 = t491;
    *(uint8_t*)0x7fff001feff3 = t492;
    *(uint8_t*)0x7fff001feff2 = t493;
    *(uint8_t*)0x7fff001feff1 = t494;
    *(uint64_t*)0x7fff001feff0 = v7506;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t495;
    *(uint8_t*)0x7fff001fefee = t496;
    *(uint8_t*)0x7fff001fefed = t497;
    *(uint8_t*)0x7fff001fefec = t498;
    *(uint8_t*)0x7fff001fefeb = t499;
    *(uint8_t*)0x7fff001fefea = t500;
    *(uint8_t*)0x7fff001fefe9 = t501;
    *(uint64_t*)0x7fff001fefe8 = v7510;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t502;
    *(uint8_t*)0x7fff001fefe6 = t503;
    *(uint8_t*)0x7fff001fefe5 = t504;
    *(uint8_t*)0x7fff001fefe4 = t505;
    *(uint8_t*)0x7fff001fefe3 = t506;
    *(uint8_t*)0x7fff001fefe2 = t507;
    *(uint8_t*)0x7fff001fefe1 = t508;
    *(uint64_t*)0x7fff001fefe0 = v7526;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t509;
    *(uint8_t*)0x7fff001fefde = t510;
    *(uint8_t*)0x7fff001fefdd = t511;
    *(uint8_t*)0x7fff001fefdc = t512;
    *(uint8_t*)0x7fff001fefdb = t513;
    *(uint8_t*)0x7fff001fefda = t514;
    *(uint8_t*)0x7fff001fefd9 = t515;
    *(uint64_t*)0x7fff001fefd8 = v7484;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t516;
    *(uint8_t*)0x7fff001fefd6 = t517;
    *(uint8_t*)0x7fff001fefd5 = t518;
    *(uint8_t*)0x7fff001fefd4 = t519;
    *(uint8_t*)0x7fff001fefd3 = t520;
    *(uint8_t*)0x7fff001fefd2 = t521;
    *(uint8_t*)0x7fff001fefd1 = t522;
    *(uint64_t*)0x7fff001fefd0 = v7518;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xcaf505683d131c8a: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t523;
    *(uint8_t*)0x88afea8a9047f19c = t523;

    // 0xcaf505683d131c8c: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t524;
    *(uint8_t*)0x88afea8a9047f19c = t524;

    // 0xcaf505683d131c8e: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t525;
    *(uint8_t*)0x88afea8a9047f19c = t525;

    // 0xcaf505683d131c90: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t526;
    *(uint8_t*)0x88afea8a9047f19c = t526;

    // 0xcaf505683d131c92: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t527;
    *(uint8_t*)0x88afea8a9047f19c = t527;

    // 0xcaf505683d131c94: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t528;
    *(uint8_t*)0x88afea8a9047f19c = t528;

    // 0xcaf505683d131c96: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t529;
    *(uint8_t*)0x88afea8a9047f19c = t529;

    // 0xcaf505683d131c98: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t530;
    *(uint8_t*)0x88afea8a9047f19c = t530;

    // 0xcaf505683d131c9a: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t531;
    *(uint8_t*)0x88afea8a9047f19c = t531;

    // 0xcaf505683d131c9c: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t532;
    *(uint8_t*)0x88afea8a9047f19c = t532;

    // 0xcaf505683d131c9e: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t533;
    *(uint8_t*)0x88afea8a9047f19c = t533;

    // 0xcaf505683d131ca0: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t534;
    *(uint8_t*)0x88afea8a9047f19c = t534;

    // 0xcaf505683d131ca2: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t535;
    *(uint8_t*)0x88afea8a9047f19c = t535;

    // 0xcaf505683d131ca4: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t536;
    *(uint8_t*)0x88afea8a9047f19c = t536;

    // 0xcaf505683d131ca6: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t537;
    *(uint8_t*)0x88afea8a9047f19c = t537;

    // 0xcaf505683d131ca8: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t538;
    *(uint8_t*)0x88afea8a9047f19c = t538;

    // 0xcaf505683d131caa: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t539;
    *(uint8_t*)0x88afea8a9047f19c = t539;

    // 0xcaf505683d131cac: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t540;
    *(uint8_t*)0x88afea8a9047f19c = t540;

    // 0xcaf505683d131cae: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t541;
    *(uint8_t*)0x88afea8a9047f19c = t541;

    // 0xcaf505683d131cb0: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t542;
    *(uint8_t*)0x88afea8a9047f19c = t542;

    // 0xcaf505683d131cb2: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t543;
    *(uint8_t*)0x88afea8a9047f19c = t543;

    // 0xcaf505683d131cb4: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t544;
    *(uint8_t*)0x88afea8a9047f19c = t544;

    // 0xcaf505683d131cb6: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t545;
    *(uint8_t*)0x88afea8a9047f19c = t545;

    // 0xcaf505683d131cb8: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t546;
    *(uint8_t*)0x88afea8a9047f19c = t546;

    // 0xcaf505683d131cba: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t547;
    *(uint8_t*)0x88afea8a9047f19c = t547;

    // 0xcaf505683d131cbc: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t548;
    *(uint8_t*)0x88afea8a9047f19c = t548;

    // 0xcaf505683d131cbe: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t549;
    *(uint8_t*)0x88afea8a9047f19c = t549;

    // 0xcaf505683d131cc0: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t550;
    *(uint8_t*)0x88afea8a9047f19c = t550;

    // 0xcaf505683d131cc2: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t551;
    *(uint8_t*)0x88afea8a9047f19c = t551;

    // 0xcaf505683d131cc4: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t552;
    *(uint8_t*)0x88afea8a9047f19c = t552;

    // 0xcaf505683d131cc6: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t553;
    *(uint8_t*)0x88afea8a9047f19c = t553;

    // 0xcaf505683d131cc8: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t554;
    *(uint8_t*)0x88afea8a9047f19c = t554;

    // 0xcaf505683d131cca: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t555;
    *(uint8_t*)0x88afea8a9047f19c = t555;

    // 0xcaf505683d131ccc: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t556;
    *(uint8_t*)0x88afea8a9047f19c = t556;

    // 0xcaf505683d131cce: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t557;
    *(uint8_t*)0x88afea8a9047f19c = t557;

    // 0xcaf505683d131cd0: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t558;
    *(uint8_t*)0x88afea8a9047f19c = t558;

    // 0xcaf505683d131cd2: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t559;
    *(uint8_t*)0x88afea8a9047f19c = t559;

    // 0xcaf505683d131cd4: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t560;
    *(uint8_t*)0x88afea8a9047f19c = t560;

    // 0xcaf505683d131cd6: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t561;
    *(uint8_t*)0x88afea8a9047f19c = t561;

    // 0xcaf505683d131cd8: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t562;
    *(uint8_t*)0x88afea8a9047f19c = t562;

    // 0xcaf505683d131cda: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t563;
    *(uint8_t*)0x88afea8a9047f19c = t563;

    // 0xcaf505683d131cdc: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t564;
    *(uint8_t*)0x88afea8a9047f19c = t564;

    // 0xcaf505683d131cde: add byte ptr [rax], al
    *(uint8_t*)0x88afea8a9047f19c = t565;
    *(uint8_t*)0x88afea8a9047f19c = t565;
```
