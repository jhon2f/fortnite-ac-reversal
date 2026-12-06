# Devirtualized pseudocode — chain driver_14042abd2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042abd2` |
| seed | `0xd54520d7a6973866` |
| insns_emulated | `1127` |
| expected_insns | `992` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1400931a4)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1400931a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1005 |
| raw mem_writes | 1204 |
| stmts after lifting | 2209 |
| constant-only writes before fold | 1223 |
| constant-only writes after fold  | 1223 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 687 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x527c5c4199d0d938
   rcx = 0x12686c26
   rdx = 0xcf741b771f4b7b08
   r12 = 0x43355445231b64c6
   r13 = 0x49d6117edcbe8ef9
   rsp = 0x7fff001fef60
   rip = 0x1400931a4
```

## CSE common sub-expressions

```
    t1 = (v2848 + v2794)
    t2 = (v2863 - v2855)
    t3 = (v2875 + v2867)
    t4 = (v2929 + v2855)
    t5 = (v3286 + v3256)
    t6 = concat(extract<63:8>(v3398), 0x0)
    t7 = (v4543 ^ v4539)
    t8 = (v4545 * v4539)
    t9 = (v4556 >> 0x3c)
   t10 = (v4565 >> 0x20)
   t11 = (v4567 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
   t12 = (v4574 ^ v4552)
   t13 = (v4592 ^ v4590)
   t14 = (v4596 * v4590)
   t15 = (v4607 >> 0x3c)
   t16 = (v4616 >> 0x20)
   t17 = (v4618 >> (zext<64>(extract<7:0>(v4609)) & 0x3f))
   t18 = (v4588 * v4539)
   t19 = (v4625 ^ v4603)
   t20 = (v4636 * v4590)
   t21 = (v4649 ^ v4647)
   t22 = (v4653 * v4647)
   t23 = (v4664 >> 0x3c)
   t24 = (v4673 >> 0x20)
   t25 = (v4675 >> (zext<64>(extract<7:0>(v4666)) & 0x3f))
   t26 = (v4682 ^ v4660)
   t27 = (v4689 * v4647)
   t28 = (v4696 ^ v4643)
   t29 = (v4707 ^ v4700)
   t30 = (v4718 ^ v4716)
   t31 = (v4720 * v4716)
   t32 = (v4731 >> 0x3c)
   t33 = (v4740 >> 0x20)
   t34 = (v4742 >> (zext<64>(extract<7:0>(v4733)) & 0x3f))
   t35 = (v4749 ^ v4727)
   t36 = (v4756 * v4716)
   t37 = (v4763 ^ v4643)
   t38 = (v4774 ^ v4767)
   t39 = (v4632 ^ v4643)
   t40 = (v4816 + v4798)
   t41 = (v4776 | v4709)
   t42 = concat(0x0, ((v4838 == 1) ? 0x1 : 0x0))
   t43 = (v4844 ^ v4842)
   t44 = (v4846 * v4842)
   t45 = (v4857 >> 0x3c)
   t46 = (v4866 >> 0x20)
   t47 = (v4868 >> (zext<64>(extract<7:0>(v4859)) & 0x3f))
   t48 = (v4875 ^ v4853)
   t49 = (v4882 * v4842)
   t50 = (v4889 ^ v4643)
   t51 = concat(0x0, ((v4915 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4972)
   t53 = (v4818 * v4973)
   t54 = (v5249 - v5210)
   t55 = (v5259 + v5210)
   t56 = (v5371 - v5363)
   t57 = (v5381 + v5373)
   t58 = (v5688 - v5437)
   t59 = (v5805 - v5437)
   t60 = (v5812 - v5711)
   t61 = (v5832 ^ v5828)
   t62 = (v5834 * v5828)
   t63 = (v5845 >> 0x3c)
   t64 = (v5854 >> 0x20)
   t65 = (v5856 >> (zext<64>(extract<7:0>(v5847)) & 0x3f))
   t66 = (v5870 + v5820)
   t67 = (v5863 ^ v5841)
   t68 = (v5880 * v5828)
   t69 = (v5893 ^ v5891)
   t70 = (v5897 * v5891)
   t71 = (v5908 >> 0x3c)
   t72 = (v5917 >> 0x20)
   t73 = (v5919 >> (zext<64>(extract<7:0>(v5910)) & 0x3f))
   t74 = (v5926 ^ v5904)
   t75 = (v5933 * v5891)
   t76 = (v5940 ^ v5887)
   t77 = (v5830 ^ v5951)
   t78 = (v5953 * v5951)
   t79 = (v5964 >> 0x3c)
   t80 = (v5973 >> 0x20)
   t81 = (v5975 >> (zext<64>(extract<7:0>(v5966)) & 0x3f))
   t82 = (v5989 ^ v5944)
   t83 = (v5982 ^ v5960)
   t84 = (v5998 * v5951)
   t85 = (v6005 ^ v5887)
   t86 = (v6016 ^ v6009)
   t87 = (v6018 | v5991)
   t88 = (v6047 ^ v6045)
   t89 = (v6049 * v6045)
   t90 = (v6060 >> 0x3c)
   t91 = (v6069 >> 0x20)
   t92 = (v6071 >> (zext<64>(extract<7:0>(v6062)) & 0x3f))
   t93 = (v6078 ^ v6056)
   t94 = (v6085 * v6045)
   t95 = (v6092 ^ v5887)
   t96 = (v6118 ^ v6096)
   t97 = concat(0x0, ((v6132 == 1) ? 0x1 : 0x0))
   t98 = (v6127 | v6032)
   t99 = concat(0x0, ((v6159 == 0) ? 0x1 : 0x0))
  t100 = zext<?>(v6165)
  t101 = (v6253 + v5437)
  t102 = (v6246 - v5437)
  t103 = (v6263 - v5711)
  t104 = (v6287 - v6255)
  t105 = (v6289 * v6173)
  t106 = (v6279 - v6297)
  t107 = (v6309 + v6301)
  t108 = (v6255 + v3307)
  t109 = (v6319 + v6297)
  t110 = (v6335 + v6327)
  t111 = (v6337 + v6345)
  t112 = (v6454 & v6450)
  t113 = (v6456 + v6456)
  t114 = (v6450 + v6452)
  t115 = (v6479 - v6463)
  t116 = (v6491 & v6489)
  t117 = (v6481 & v6489)
  t118 = (v6531 - v6525)
  t119 = (v6539 * v6547)
  t120 = (v6452 >> 0x23)
  t121 = (v6553 >> 0x22)
  t122 = zext<?>(v6569)
  t123 = (v6471 >> 0x3)
  t124 = concat(0x0, (((~(v6593) & ~(v6597)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v6601)
  t126 = zext<?>(v6617)
  t127 = zext<?>(v6643)
  t128 = zext<?>(v6652)
  t129 = (v6653 << 0x23)
  t130 = (v6500 + v3256)
  t131 = (v6668 + v6661)
  t132 = (v6694 - v6525)
  t133 = (v6702 - v6549)
  t134 = (v6718 + v6549)
  t135 = (v6734 + v6744)
  t136 = (v6795 - v6793)
  t137 = (v6797 - v6786)
  t138 = (v6815 + v6813)
  t139 = zext<?>(v6892)
  t140 = (v6817 * v6893)
  t141 = (v6835 + v6900)
  t142 = concat(0x0, ((v6936 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v6942)
  t144 = (v6950 | v6742)
  t145 = (v6964 * v6957)
  t146 = (v6972 + v6966)
  t147 = (v6974 * v6982)
  t148 = (v7036 & 0xffffffffffffff00)
  t149 = (v7045 | v7038)
  t150 = (v7034 - v7047)
  t151 = (v7054 * v6893)
  t152 = (v7062 + v7047)
  t153 = (v7085 * v6893)
  t154 = (v7091 + v7087)
  t155 = (v7116 * v6970)
  t156 = (v7122 + v7118)
  t157 = (v7124 * v7132)
  t158 = (v7149 * v7151)
  t159 = (v7151 + v7157)
  t160 = (v7153 + v7157)
  t161 = (v7167 - v7200)
  t162 = (v7159 - v7200)
  t163 = (v7200 + v6686)
  t164 = (v7204 * v7228)
  t165 = (v7212 - v7230)
  t166 = (v7220 + v7230)
  t167 = (v7242 + v7252)
  t168 = (v7277 ^ v7132)
  t169 = (v7292 - v7285)
  t170 = (v6982 - v7306)
  t171 = (v7294 - v7326)
  t172 = (v7342 - v7306)
  t173 = (v7344 + v7012)
  t174 = (v7306 + v7322)
  t175 = (v7352 - v7322)
  t176 = (v7334 * v7228)
  t177 = (v7360 + v7370)
  t178 = (v7362 - v7370)
  t179 = (v7392 + v7384)
  t180 = (v7402 + v7376)
  t181 = (v7427 + v4798)
  t182 = (v7429 * v7437)
  t183 = (v7443 - v7439)
  t184 = (v7453 + v7445)
  t185 = (v7475 - v7467)
  t186 = (v7467 + v3307)
  t187 = (v7493 + v7485)
  t188 = (v7477 * v7374)
  t189 = (v7495 + v7503)
  t190 = (v7526 * v7437)
  t191 = (v7532 * v7437)
  t192 = (v7538 + v7534)
  t193 = (v7534 - v7548)
  t194 = (v7560 + v7552)
  t195 = (v7582 + v7574)
  t196 = (v7574 - v7592)
  t197 = (v7604 + v7596)
  t198 = (v7626 + v7618)
  t199 = (v7628 * v7374)
  t200 = (v7618 - v7636)
  t201 = (v7648 + v7640)
  t202 = (v7528 + v3359)
  t203 = (v7662 + v7548)
  t204 = (v7678 + v7592)
  t205 = (v7694 + v7636)
  t206 = (v7702 + v7658)
  t207 = (v7718 + v7710)
  t208 = (v7720 + v6349)
  t209 = (v7762 * v7948)
  t210 = (v7954 >> 0x20)
  t211 = (v7950 >> 0x3c)
  t212 = (v7956 >> (zext<64>(extract<7:0>(v7965)) & 0x3f))
  t213 = (v7963 ^ v7972)
  t214 = (v7998 * v7948)
  t215 = (v8005 ^ v7946)
  t216 = (v8016 * v8009)
  t217 = (v8022 ^ v7946)
  t218 = (v8024 ^ v8018)
  t219 = (v8049 * v8009)
  t220 = (v8055 ^ v8051)
  t221 = (v8075 * v8009)
  t222 = (v8081 * v8009)
  t223 = (v8087 ^ v7946)
  t224 = (v8089 ^ v8083)
  t225 = (v8103 ^ v8077)
  t226 = (v8123 * v8009)
  t227 = (v8129 - v8125)
  t228 = (v8150 * v8009)
  t229 = (v8156 - v8152)
  t230 = (v8166 - v8152)
  t231 = (v8176 - v8152)
  t232 = (v8186 * v8009)
  t233 = (v8192 - v8188)
  t234 = (v8213 * v8009)
  t235 = (v8230 - v8226)
  t236 = zext<?>(v8249)
  t237 = zext<?>(v8254)
  t238 = extract<63:56>(v2048)
  t239 = extract<55:48>(v2048)
  t240 = extract<47:40>(v2048)
  t241 = extract<39:32>(v2048)
  t242 = extract<31:24>(v2048)
  t243 = extract<23:16>(v2048)
  t244 = extract<15:8>(v2048)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2058)
  t260 = extract<55:48>(v2058)
  t261 = extract<47:40>(v2058)
  t262 = extract<39:32>(v2058)
  t263 = extract<31:24>(v2058)
  t264 = extract<23:16>(v2058)
  t265 = extract<15:8>(v2058)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2057)
  t295 = extract<55:48>(v2057)
  t296 = extract<47:40>(v2057)
  t297 = extract<39:32>(v2057)
  t298 = extract<31:24>(v2057)
  t299 = extract<23:16>(v2057)
  t300 = extract<15:8>(v2057)
  t301 = extract<63:56>(v2403)
  t302 = extract<55:48>(v2403)
  t303 = extract<47:40>(v2403)
  t304 = extract<39:32>(v2403)
  t305 = extract<31:24>(v2403)
  t306 = extract<23:16>(v2403)
  t307 = extract<15:8>(v2403)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = extract<63:56>(v2794)
  t323 = extract<55:48>(v2794)
  t324 = extract<47:40>(v2794)
  t325 = extract<39:32>(v2794)
  t326 = extract<31:24>(v2794)
  t327 = extract<23:16>(v2794)
  t328 = extract<15:8>(v2794)
  t329 = extract<63:56>(v2935)
  t330 = extract<55:48>(v2935)
  t331 = extract<47:40>(v2935)
  t332 = extract<39:32>(v2935)
  t333 = extract<31:24>(v2935)
  t334 = extract<23:16>(v2935)
  t335 = extract<15:8>(v2935)
  t336 = extract<63:56>(v3288)
  t337 = extract<55:48>(v3288)
  t338 = extract<47:40>(v3288)
  t339 = extract<39:32>(v3288)
  t340 = extract<31:24>(v3288)
  t341 = extract<23:16>(v3288)
  t342 = extract<15:8>(v3288)
  t343 = extract<63:56>(v3320)
  t344 = extract<55:48>(v3320)
  t345 = extract<47:40>(v3320)
  t346 = extract<39:32>(v3320)
  t347 = extract<31:24>(v3320)
  t348 = extract<23:16>(v3320)
  t349 = extract<15:8>(v3320)
  t350 = extract<63:56>(v3333)
  t351 = extract<55:48>(v3333)
  t352 = extract<47:40>(v3333)
  t353 = extract<39:32>(v3333)
  t354 = extract<31:24>(v3333)
  t355 = extract<23:16>(v3333)
  t356 = extract<15:8>(v3333)
  t357 = extract<63:56>(v3346)
  t358 = extract<55:48>(v3346)
  t359 = extract<47:40>(v3346)
  t360 = extract<39:32>(v3346)
  t361 = extract<31:24>(v3346)
  t362 = extract<23:16>(v3346)
  t363 = extract<15:8>(v3346)
  t364 = extract<63:56>(v3372)
  t365 = extract<55:48>(v3372)
  t366 = extract<47:40>(v3372)
  t367 = extract<39:32>(v3372)
  t368 = extract<31:24>(v3372)
  t369 = extract<23:16>(v3372)
  t370 = extract<15:8>(v3372)
  t371 = extract<63:56>(v3385)
  t372 = extract<55:48>(v3385)
  t373 = extract<47:40>(v3385)
  t374 = extract<39:32>(v3385)
  t375 = extract<31:24>(v3385)
  t376 = extract<23:16>(v3385)
  t377 = extract<15:8>(v3385)
  t378 = extract<63:56>(v3398)
  t379 = extract<55:48>(v3398)
  t380 = extract<47:40>(v3398)
  t381 = extract<39:32>(v3398)
  t382 = extract<31:24>(v3398)
  t383 = extract<23:16>(v3398)
  t384 = extract<15:8>(v3398)
  t385 = extract<63:56>(v4798)
  t386 = extract<55:48>(v4798)
  t387 = extract<47:40>(v4798)
  t388 = extract<39:32>(v4798)
  t389 = extract<31:24>(v4798)
  t390 = extract<23:16>(v4798)
  t391 = extract<15:8>(v4798)
  t392 = (v4893 - v4900)
  t393 = (extract<31:0>(v4919) & extract<31:0>(v4840))
  t394 = extract<63:56>(v4973)
  t395 = extract<55:48>(v4973)
  t396 = extract<47:40>(v4973)
  t397 = extract<39:32>(v4973)
  t398 = extract<31:24>(v4972)
  t399 = extract<23:16>(v4972)
  t400 = extract<15:8>(v4972)
  t401 = extract<63:56>(v6025)
  t402 = extract<55:48>(v6025)
  t403 = extract<47:40>(v6025)
  t404 = extract<39:32>(v6025)
  t405 = extract<31:24>(v6025)
  t406 = extract<23:16>(v6025)
  t407 = extract<15:8>(v6025)
  t408 = (extract<31:0>(v6161) & 0x1)
  t409 = extract<63:56>(v6166)
  t410 = extract<55:48>(v6166)
  t411 = extract<47:40>(v6166)
  t412 = extract<39:32>(v6166)
  t413 = extract<31:24>(v6165)
  t414 = extract<23:16>(v6165)
  t415 = extract<15:8>(v6165)
  t416 = extract<63:56>(v6349)
  t417 = extract<55:48>(v6349)
  t418 = extract<47:40>(v6349)
  t419 = extract<39:32>(v6349)
  t420 = extract<31:24>(v6349)
  t421 = extract<23:16>(v6349)
  t422 = extract<15:8>(v6349)
  t423 = (extract<31:0>(v6562) & 0x123d0b06)
  t424 = (v6500 - v6493)
  t425 = (extract<31:0>(v6599) | v6569)
  t426 = (extract<31:0>(v6577) - 0x573c541f)
  t427 = (extract<31:0>(v6555) + zext<?>(v6611))
  t428 = (v6617 - v6601)
  t429 = (v6643 + 0x91e8583)
  t430 = extract<63:56>(v6758)
  t431 = extract<55:48>(v6758)
  t432 = extract<47:40>(v6758)
  t433 = extract<39:32>(v6758)
  t434 = extract<31:24>(v6758)
  t435 = extract<23:16>(v6758)
  t436 = extract<15:8>(v6758)
  t437 = extract<63:56>(v6748)
  t438 = extract<55:48>(v6748)
  t439 = extract<47:40>(v6748)
  t440 = extract<39:32>(v6748)
  t441 = extract<31:24>(v6748)
  t442 = extract<23:16>(v6748)
  t443 = extract<15:8>(v6748)
  t444 = (v6165 | 0x1)
  t445 = extract<63:56>(v6904)
  t446 = extract<55:48>(v6904)
  t447 = extract<47:40>(v6904)
  t448 = extract<39:32>(v6904)
  t449 = extract<31:24>(v6904)
  t450 = extract<23:16>(v6904)
  t451 = extract<15:8>(v6904)
  t452 = (extract<31:0>(v6940) & extract<31:0>(v6938))
  t453 = extract<63:56>(v6984)
  t454 = extract<55:48>(v6984)
  t455 = extract<47:40>(v6984)
  t456 = extract<39:32>(v6984)
  t457 = extract<31:24>(v6984)
  t458 = extract<23:16>(v6984)
  t459 = extract<15:8>(v6984)
  t460 = extract<63:56>(v7066)
  t461 = extract<55:48>(v7066)
  t462 = extract<47:40>(v7066)
  t463 = extract<39:32>(v7066)
  t464 = extract<31:24>(v7066)
  t465 = extract<23:16>(v7066)
  t466 = extract<15:8>(v7066)
  t467 = extract<63:56>(v7134)
  t468 = extract<55:48>(v7134)
  t469 = extract<47:40>(v7134)
  t470 = extract<39:32>(v7134)
  t471 = extract<31:24>(v7134)
  t472 = extract<23:16>(v7134)
  t473 = extract<15:8>(v7134)
  t474 = extract<63:56>(v7256)
  t475 = extract<55:48>(v7256)
  t476 = extract<47:40>(v7256)
  t477 = extract<39:32>(v7256)
  t478 = extract<31:24>(v7256)
  t479 = extract<23:16>(v7256)
  t480 = extract<15:8>(v7256)
  t481 = extract<63:56>(v7408)
  t482 = extract<55:48>(v7408)
  t483 = extract<47:40>(v7408)
  t484 = extract<39:32>(v7408)
  t485 = extract<31:24>(v7408)
  t486 = extract<23:16>(v7408)
  t487 = extract<15:8>(v7408)
  t488 = extract<63:56>(v7507)
  t489 = extract<55:48>(v7507)
  t490 = extract<47:40>(v7507)
  t491 = extract<39:32>(v7507)
  t492 = extract<31:24>(v7507)
  t493 = extract<23:16>(v7507)
  t494 = extract<15:8>(v7507)
  t495 = extract<63:56>(v7798)
  t496 = extract<55:48>(v7798)
  t497 = extract<47:40>(v7798)
  t498 = extract<39:32>(v7798)
  t499 = extract<31:24>(v7798)
  t500 = extract<23:16>(v7798)
  t501 = extract<15:8>(v7798)
  t502 = extract<63:56>(v7774)
  t503 = extract<55:48>(v7774)
  t504 = extract<47:40>(v7774)
  t505 = extract<39:32>(v7774)
  t506 = extract<31:24>(v7774)
  t507 = extract<23:16>(v7774)
  t508 = extract<15:8>(v7774)
  t509 = extract<63:56>(v7796)
  t510 = extract<55:48>(v7796)
  t511 = extract<47:40>(v7796)
  t512 = extract<39:32>(v7796)
  t513 = extract<31:24>(v7796)
  t514 = extract<23:16>(v7796)
  t515 = extract<15:8>(v7796)
  t516 = extract<63:56>(v7782)
  t517 = extract<55:48>(v7782)
  t518 = extract<47:40>(v7782)
  t519 = extract<39:32>(v7782)
  t520 = extract<31:24>(v7782)
  t521 = extract<23:16>(v7782)
  t522 = extract<15:8>(v7782)
  t523 = extract<63:56>(v7814)
  t524 = extract<55:48>(v7814)
  t525 = extract<47:40>(v7814)
  t526 = extract<39:32>(v7814)
  t527 = extract<31:24>(v7814)
  t528 = extract<23:16>(v7814)
  t529 = extract<15:8>(v7814)
  t530 = extract<63:56>(v7804)
  t531 = extract<55:48>(v7804)
  t532 = extract<47:40>(v7804)
  t533 = extract<39:32>(v7804)
  t534 = extract<31:24>(v7804)
  t535 = extract<23:16>(v7804)
  t536 = extract<15:8>(v7804)
  t537 = extract<63:56>(v7812)
  t538 = extract<55:48>(v7812)
  t539 = extract<47:40>(v7812)
  t540 = extract<39:32>(v7812)
  t541 = extract<31:24>(v7812)
  t542 = extract<23:16>(v7812)
  t543 = extract<15:8>(v7812)
  t544 = -(v7944)
  t545 = extract<63:56>(v8031)
  t546 = extract<55:48>(v8031)
  t547 = extract<47:40>(v8031)
  t548 = extract<39:32>(v8031)
  t549 = extract<31:24>(v8031)
  t550 = extract<23:16>(v8031)
  t551 = extract<15:8>(v8031)
  t552 = extract<63:56>(v8057)
  t553 = extract<55:48>(v8057)
  t554 = extract<47:40>(v8057)
  t555 = extract<39:32>(v8057)
  t556 = extract<31:24>(v8057)
  t557 = extract<23:16>(v8057)
  t558 = extract<15:8>(v8057)
  t559 = extract<63:56>(v8105)
  t560 = extract<55:48>(v8105)
  t561 = extract<47:40>(v8105)
  t562 = extract<39:32>(v8105)
  t563 = extract<31:24>(v8105)
  t564 = extract<23:16>(v8105)
  t565 = extract<15:8>(v8105)
  t566 = extract<63:56>(v8131)
  t567 = extract<55:48>(v8131)
  t568 = extract<47:40>(v8131)
  t569 = extract<39:32>(v8131)
  t570 = extract<31:24>(v8131)
  t571 = extract<23:16>(v8131)
  t572 = extract<15:8>(v8131)
  t573 = extract<63:56>(v8194)
  t574 = extract<55:48>(v8194)
  t575 = extract<47:40>(v8194)
  t576 = extract<39:32>(v8194)
  t577 = extract<31:24>(v8194)
  t578 = extract<23:16>(v8194)
  t579 = extract<15:8>(v8194)
  t580 = extract<63:56>(v8009)
  t581 = extract<55:48>(v8009)
  t582 = extract<47:40>(v8009)
  t583 = extract<39:32>(v8009)
  t584 = extract<31:24>(v8009)
  t585 = extract<23:16>(v8009)
  t586 = extract<15:8>(v8009)
  t587 = (extract<31:0>(v8009) * 0x29d60145)
  t588 = (v8249 ^ 0xb5116c32)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142af6016: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141461bee: mov rbp, rsp
    rbp = v2770;

    // 0x141461bf8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141461c00: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141461c0c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141461c38: mov r9, rdi
    r9 = v2840;

    // 0x141461c4f: add rax, rcx
    rax = t1;

    // 0x141461c52: mov rcx, rsi
    rcx = v2844;

    // 0x141461c55: mov r15, rsi
    r15 = v2844;

    // 0x141461c58: sub rcx, rax
    rcx = t2;

    // 0x141461c65: add r10, rcx
    r10 = t3;

    // 0x141461c6b: mov r14, rdx
    r14 = v2792;

    // 0x141461c78: mov r8, rsi
    r8 = v2885;

    // 0x141461c7b: xor r8, rdx
    r8 = v2889;

    // 0x141461c82: mov rcx, r8
    rcx = v2900;

    // 0x141461c89: mov rdi, r8
    rdi = v2900;

    // 0x141461c93: imul r10, r9
    r10 = v2877;

    // 0x141461c97: mov rbx, r9
    rbx = v2842;

    // 0x141461c9a: add r10, rax
    r10 = t4;

    // 0x141461cb2: mov r8, rsi
    r8 = v2885;

    // 0x141461cb5: xor r8, rdx
    r8 = v2965;

    // 0x141461cbc: mov rcx, r8
    rcx = v2976;

    // 0x141461cc3: mov rax, r8
    rax = v2976;

    // 0x141461ce1: mov r8, rsi
    r8 = v2885;

    // 0x141461ce4: xor r8, rdx
    r8 = v3023;

    // 0x141461ceb: mov rcx, r8
    rcx = v3034;

    // 0x141461cf2: mov r10, r8
    r10 = v3034;

    // 0x141461d2d: mov rdi, rsi
    rdi = v2885;

    // 0x141461d30: xor rdi, rdx
    rdi = v3106;

    // 0x141461d37: mov rcx, rdi
    rcx = v3117;

    // 0x141461d3e: mov r8, rdi
    r8 = v3117;

    // 0x141461d64: mov rcx, r15
    rcx = v2865;

    // 0x141461d6e: imul rcx, rbx
    rcx = v3177;

    // 0x141461d72: mov rdi, rbx
    rdi = v2933;

    // 0x141461d86: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141461db4: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x141461db9: add r8, rdx
    r8 = t5;

    // 0x141461dc3: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141461dce: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141461dda: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141461de6: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141461df5: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141461e01: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141461e10: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141461e1c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141461e50: mov r12, r14
    r12 = v2887;

    // 0x141461e67: setne dl
    rdx = t6;

    // 0x141461f12: mov r8, qword ptr [rbp - 0x58]
    r8 = v3222;

    // 0x141461f16: mov rcx, r8
    rcx = v3820;

    // 0x141461f33: imul rdx, rdi
    rdx = v3844;

    // 0x141461f86: imul r9, rdi
    r9 = v3946;

    // 0x141461fd1: mov rcx, r8
    rcx = v3820;

    // 0x141461ff1: mov rdx, rsi
    rdx = v2885;

    // 0x141461ff4: xor rdx, r10
    rdx = v4068;

    // 0x141461ffb: mov rcx, rdx
    rcx = v4079;

    // 0x141462002: mov r8, rdx
    r8 = v4079;

    // 0x141462016: mov r15, rsi
    r15 = v2885;

    // 0x141462019: xor r15, r14
    r15 = v4108;

    // 0x141462020: mov rcx, r15
    rcx = v4119;

    // 0x141462027: mov rdi, r15
    rdi = v4119;

    // 0x141462060: mov r10, rsi
    r10 = v2885;

    // 0x141462063: xor r10, r8
    r10 = v4186;

    // 0x14146206a: mov rcx, r10
    rcx = v4208;

    // 0x141462071: mov r14, r10
    r14 = v4208;

    // 0x14146209c: or rcx, rdx
    rcx = v4179;

    // 0x1414620ad: mov r10, rsi
    r10 = v2885;

    // 0x1414620b0: xor r10, rdx
    r10 = v4291;

    // 0x1414620b7: mov rcx, r10
    rcx = v4302;

    // 0x1414620be: mov r14, r10
    r14 = v4302;

    // 0x1414620ee: imul rax, rcx
    rax = v4060;

    // 0x1414620f2: mov rdi, r12
    rdi = v4038;

    // 0x141462108: mov r9, r11
    r9 = v2807;

    // 0x14146212b: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4441;

    // 0x141462164: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4016;

    // 0x141462168: imul r8, rsi
    r8 = v4480;

    // 0x141462180: mov r8, qword ptr [rbp - 0x70]
    r8 = v3385;

    // 0x141462184: mov rdx, r8
    rdx = v4541;

    // 0x141462187: xor rdx, rax
    rdx = t7;

    // 0x14146218a: imul rdx, rax
    rdx = t8;

    // 0x14146218e: mov rcx, rdx
    rcx = v4552;

    // 0x141462191: shr rcx, 0x3c
    rcx = t9;

    // 0x141462195: mov r10, rdx
    r10 = v4552;

    // 0x141462198: shr r10, 0x20
    r10 = t10;

    // 0x14146219c: shr r10, cl
    r10 = t11;

    // 0x14146219f: xor r10, rdx
    r10 = t12;

    // 0x1414621a2: mov r14, r10
    r14 = v4581;

    // 0x1414621af: mov r10, r8
    r10 = v4541;

    // 0x1414621b2: mov r15, r8
    r15 = v4541;

    // 0x1414621b5: xor r10, rdx
    r10 = t13;

    // 0x1414621b8: imul r10, rdx
    r10 = t14;

    // 0x1414621bc: mov rcx, r10
    rcx = v4603;

    // 0x1414621bf: shr rcx, 0x3c
    rcx = t15;

    // 0x1414621c3: mov r8, r10
    r8 = v4603;

    // 0x1414621c6: shr r8, 0x20
    r8 = t16;

    // 0x1414621ca: shr r8, cl
    r8 = t17;

    // 0x1414621cd: imul r14, rax
    r14 = t18;

    // 0x1414621d1: xor r8, r10
    r8 = t19;

    // 0x1414621d4: imul r8, rdx
    r8 = t20;

    // 0x1414621e2: mov rdx, r15
    rdx = v4594;

    // 0x1414621e5: mov r12, r15
    r12 = v4594;

    // 0x1414621e8: xor rdx, rax
    rdx = t21;

    // 0x1414621eb: imul rdx, rax
    rdx = t22;

    // 0x1414621ef: mov rcx, rdx
    rcx = v4660;

    // 0x1414621f2: shr rcx, 0x3c
    rcx = t23;

    // 0x1414621f6: mov r10, rdx
    r10 = v4660;

    // 0x1414621f9: shr r10, 0x20
    r10 = t24;

    // 0x1414621fd: shr r10, cl
    r10 = t25;

    // 0x141462200: xor r10, rdx
    r10 = t26;

    // 0x141462203: imul r10, rax
    r10 = t27;

    // 0x141462207: xor r10, r8
    r10 = t28;

    // 0x141462214: xor r15, r10
    r15 = t29;

    // 0x141462221: mov rdx, r12
    rdx = v4651;

    // 0x141462224: xor rdx, rax
    rdx = t30;

    // 0x141462227: imul rdx, rax
    rdx = t31;

    // 0x14146222b: mov rcx, rdx
    rcx = v4727;

    // 0x14146222e: shr rcx, 0x3c
    rcx = t32;

    // 0x141462232: mov r10, rdx
    r10 = v4727;

    // 0x141462235: shr r10, 0x20
    r10 = t33;

    // 0x141462239: shr r10, cl
    r10 = t34;

    // 0x14146223c: xor r10, rdx
    r10 = t35;

    // 0x14146223f: imul r10, rax
    r10 = t36;

    // 0x141462243: xor r10, r8
    r10 = t37;

    // 0x141462250: xor rcx, r10
    rcx = t38;

    // 0x141462253: imul rdi, rsi
    rdi = v4403;

    // 0x14146225e: xor r14, r8
    r14 = t39;

    // 0x141462272: add rax, r14
    rax = t40;

    // 0x141462278: or rcx, r15
    rcx = t41;

    // 0x14146227b: sete r10b
    r10 = t42;

    // 0x141462289: mov r14, r12
    r14 = v4651;

    // 0x14146228c: xor r14, rdx
    r14 = t43;

    // 0x14146228f: imul r14, rdx
    r14 = t44;

    // 0x141462293: mov rcx, r14
    rcx = v4853;

    // 0x141462296: shr rcx, 0x3c
    rcx = t45;

    // 0x14146229a: mov r15, r14
    r15 = v4853;

    // 0x14146229d: shr r15, 0x20
    r15 = t46;

    // 0x1414622a1: shr r15, cl
    r15 = t47;

    // 0x1414622a4: xor r15, r14
    r15 = t48;

    // 0x1414622a7: imul r15, rdx
    r15 = t49;

    // 0x1414622ab: xor r15, r8
    r15 = t50;

    // 0x1414622bd: sete dl
    rdx = t51;

    // 0x1414622c0: mov r15, rdx
    r15 = v4917;

    // 0x1414622cd: mov r11, qword ptr [rbp - 0x20]
    r11 = v3157;

    // 0x1414622d1: mov r14, r11
    r14 = v4923;

    // 0x1414622db: mov rcx, r14
    rcx = v4934;

    // 0x1414622e2: mov r8, r14
    r8 = v4934;

    // 0x1414622f6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2935;

    // 0x1414622ff: and r15d, r10d
    r15 = t52;

    // 0x14146231a: mov rbx, r11
    rbx = v4923;

    // 0x141462324: mov rcx, rbx
    rcx = v5013;

    // 0x14146232b: mov rdx, rbx
    rdx = v5013;

    // 0x141462349: mov rbx, r11
    rbx = v4923;

    // 0x141462353: mov rcx, rbx
    rcx = v5071;

    // 0x14146235a: mov r14, rbx
    r14 = v5071;

    // 0x141462395: mov rbx, r11
    rbx = v4923;

    // 0x14146239f: mov rcx, rbx
    rcx = v5154;

    // 0x1414623a6: mov r14, rbx
    r14 = v5154;

    // 0x1414623c7: imul rax, r15
    rax = t53;

    // 0x1414623d7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2933;

    // 0x1414623ee: sub r8, rax
    r8 = t54;

    // 0x1414623f1: imul r8, rbx
    r8 = v5251;

    // 0x141462402: mov rdi, rcx
    rdi = v5274;

    // 0x141462413: mov rbx, r11
    rbx = v4923;

    // 0x14146241d: mov rcx, rbx
    rcx = v5305;

    // 0x141462424: mov rsi, rbx
    rsi = v5305;

    // 0x14146243f: add r8, rax
    r8 = t55;

    // 0x141462442: mov rax, rsi
    rax = v5345;

    // 0x141462445: sub rax, r8
    rax = t56;

    // 0x141462452: add rsi, rax
    rsi = t57;

    // 0x14146245f: mov rdx, r11
    rdx = v4923;

    // 0x141462462: mov rbx, r11
    rbx = v4923;

    // 0x14146246c: mov rcx, rbx
    rcx = v5404;

    // 0x141462473: mov r10, rbx
    r10 = v5404;

    // 0x14146247a: shr r10, cl
    r10 = v5419;

    // 0x141462481: add rsi, r8
    rsi = v5363;

    // 0x141462495: mov rbx, r11
    rbx = v4923;

    // 0x14146249f: mov rcx, rbx
    rcx = v5467;

    // 0x1414624a6: mov rax, rbx
    rax = v5467;

    // 0x1414624c4: mov rbx, r11
    rbx = v4923;

    // 0x1414624ce: mov rcx, rbx
    rcx = v5525;

    // 0x1414624d5: mov r15, rbx
    r15 = v5525;

    // 0x141462510: mov rbx, r11
    rbx = v4923;

    // 0x14146251a: mov rcx, rbx
    rcx = v5608;

    // 0x141462521: mov r15, rbx
    r15 = v5608;

    // 0x141462542: mov r14, qword ptr [rbp - 0x10]
    r14 = v3906;

    // 0x14146254c: mov r11, r9
    r11 = v4413;

    // 0x141462560: sub r10, rsi
    r10 = t58;

    // 0x14146256a: imul r10, rdi
    r10 = v5690;

    // 0x141462571: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3856;

    // 0x141462575: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3954;

    // 0x141462590: mov r14, rcx
    r14 = v5747;

    // 0x1414625a4: mov rcx, rdx
    rcx = v5765;

    // 0x1414625ab: mov r15, rdx
    r15 = v5765;

    // 0x1414625bf: sub r15, rsi
    r15 = t59;

    // 0x1414625c2: sub r15, r10
    r15 = t60;

    // 0x1414625cf: mov rax, qword ptr [rbp - 0x78]
    rax = v2794;

    // 0x1414625d3: mov r13, rax
    r13 = v5830;

    // 0x1414625d6: xor r13, rdi
    r13 = t61;

    // 0x1414625d9: imul r13, rdi
    r13 = t62;

    // 0x1414625dd: mov rcx, r13
    rcx = v5841;

    // 0x1414625e0: shr rcx, 0x3c
    rcx = t63;

    // 0x1414625e4: mov r8, r13
    r8 = v5841;

    // 0x1414625e7: shr r8, 0x20
    r8 = t64;

    // 0x1414625eb: shr r8, cl
    r8 = t65;

    // 0x1414625f8: add rdx, r15
    rdx = t66;

    // 0x1414625fb: xor r8, r13
    r8 = t67;

    // 0x1414625fe: imul r8, rdi
    r8 = t68;

    // 0x14146260c: mov r15, rax
    r15 = v5830;

    // 0x14146260f: mov rbx, rax
    rbx = v5830;

    // 0x141462612: xor r15, rdi
    r15 = t69;

    // 0x141462615: imul r15, rdi
    r15 = t70;

    // 0x141462619: mov rcx, r15
    rcx = v5904;

    // 0x14146261c: shr rcx, 0x3c
    rcx = t71;

    // 0x141462620: mov r13, r15
    r13 = v5904;

    // 0x141462623: shr r13, 0x20
    r13 = t72;

    // 0x141462627: shr r13, cl
    r13 = t73;

    // 0x14146262a: xor r13, r15
    r13 = t74;

    // 0x14146262d: imul r13, rdi
    r13 = t75;

    // 0x141462631: xor r13, r8
    r13 = t76;

    // 0x14146263e: xor rax, rdi
    rax = t77;

    // 0x141462641: imul rax, rdi
    rax = t78;

    // 0x141462645: mov rcx, rax
    rcx = v5960;

    // 0x141462648: shr rcx, 0x3c
    rcx = t79;

    // 0x14146264c: mov r15, rax
    r15 = v5960;

    // 0x14146264f: shr r15, 0x20
    r15 = t80;

    // 0x141462653: shr r15, cl
    r15 = t81;

    // 0x141462660: xor rcx, r13
    rcx = t82;

    // 0x141462663: xor r15, rax
    r15 = t83;

    // 0x141462666: imul r15, rdi
    r15 = t84;

    // 0x14146266a: xor r15, r8
    r15 = t85;

    // 0x141462677: xor rax, r15
    rax = t86;

    // 0x14146267a: or rax, rcx
    rax = t87;

    // 0x14146267d: mov rdi, rax
    rdi = v6025;

    // 0x141462691: mov r13, rbx
    r13 = v5895;

    // 0x141462694: xor r13, rax
    r13 = t88;

    // 0x141462697: imul r13, rax
    r13 = t89;

    // 0x14146269b: mov rcx, r13
    rcx = v6056;

    // 0x14146269e: shr rcx, 0x3c
    rcx = t90;

    // 0x1414626a2: mov r15, r13
    r15 = v6056;

    // 0x1414626a5: shr r15, 0x20
    r15 = t91;

    // 0x1414626a9: shr r15, cl
    r15 = t92;

    // 0x1414626ac: xor r15, r13
    r15 = t93;

    // 0x1414626af: imul r15, rax
    r15 = t94;

    // 0x1414626b3: xor r15, r8
    r15 = t95;

    // 0x1414626ca: xor rax, r15
    rax = t96;

    // 0x1414626cd: sete cl
    rcx = t97;

    // 0x1414626d9: or rax, rdi
    rax = t98;

    // 0x1414626dc: setne cl
    rcx = t99;

    // 0x1414626df: mov rax, qword ptr [rbp - 0x18]
    rax = v4016;

    // 0x1414626e3: and ecx, eax
    rcx = t100;

    // 0x1414626e5: mov r9, rcx
    r9 = v6166;

    // 0x1414626ec: mov r12, qword ptr [rbp - 0x50]
    r12 = v4363;

    // 0x1414626fd: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2885;

    // 0x141462704: xor r8, rax
    r8 = v6195;

    // 0x14146270b: mov rcx, r8
    rcx = v6206;

    // 0x141462712: mov r15, r8
    r15 = v6206;

    // 0x14146272a: lea rax, [r10 + rdx]
    rax = v5711;

    // 0x14146272e: add rax, rsi
    rax = t101;

    // 0x141462731: sub r15, rsi
    r15 = t102;

    // 0x141462734: sub r15, r10
    r15 = t103;

    // 0x141462737: sub r15, rdx
    r15 = v6271;

    // 0x141462744: sub rcx, rax
    rcx = t104;

    // 0x141462747: imul rcx, r9
    rcx = t105;

    // 0x14146274b: sub r15, rcx
    r15 = t106;

    // 0x141462758: add rdx, r15
    rdx = t107;

    // 0x14146275b: add rax, qword ptr [rbp - 0x88]
    rax = t108;

    // 0x141462762: add rax, rcx
    rax = t109;

    // 0x14146276f: add rcx, rax
    rcx = t110;

    // 0x141462772: imul rdx, r12
    rdx = v6311;

    // 0x141462776: add rcx, rdx
    rcx = t111;

    // 0x14146278a: mov r10, qword ptr [rbp - 0x60]
    r10 = v3359;

    // 0x14146278e: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3235;

    // 0x1414627a7: mov r13, rdi
    r13 = v6408;

    // 0x1414627aa: or r13, qword ptr [rbp - 0x68]
    r13 = v5274;

    // 0x1414627ae: mov r9, r13
    r9 = v6417;

    // 0x1414627b1: mov r8, qword ptr [rbp - 0x100]
    r8 = v3288;

    // 0x1414627bc: sub r10, r9
    r10 = v6389;

    // 0x1414627d6: mov rax, qword ptr [rbp - 0x108]
    rax = v3333;

    // 0x1414627dd: mov r11, rax
    r11 = v6452;

    // 0x1414627e0: and r11, r15
    r11 = t112;

    // 0x1414627e3: add r11, r11
    r11 = t113;

    // 0x1414627e6: add r15, rax
    r15 = t114;

    // 0x1414627e9: mov r10, r15
    r10 = v6471;

    // 0x1414627ec: sub r10, r11
    r10 = t115;

    // 0x1414627f9: mov rdx, r15
    rdx = v6471;

    // 0x1414627fc: and rdx, r11
    rdx = t116;

    // 0x1414627ff: and r10, r11
    r10 = t117;

    // 0x141462802: or r14, qword ptr [rbp - 0x28]
    r14 = v5698;

    // 0x14146280a: imul rsi, r14
    rsi = v6442;

    // 0x14146280e: mov r11, r8
    r11 = v6426;

    // 0x141462811: sub r11, r9
    r11 = v6529;

    // 0x141462814: sub r11, rsi
    r11 = t118;

    // 0x141462817: mov r14, qword ptr [rbp - 0x20]
    r14 = v6166;

    // 0x14146281b: imul r11, r14
    r11 = t119;

    // 0x14146281f: mov r8, rax
    r8 = v6452;

    // 0x141462822: shr rax, 0x23
    rax = t120;

    // 0x141462826: shr r8, 0x22
    r8 = t121;

    // 0x14146282a: and r8d, 0x123d0b06
    r8 = t122;

    // 0x141462831: shr r15, 3
    r15 = t123;

    // 0x14146283a: seta cl
    rcx = t124;

    // 0x14146283d: or ecx, r8d
    rcx = t125;

    // 0x141462847: adc eax, 0
    rax = t126;

    // 0x14146284a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4520;

    // 0x141462851: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4783;

    // 0x141462858: mov r15, qword ptr [rbp - 0x38]
    r15 = v5726;

    // 0x141462860: sub eax, ecx
    rax = t127;

    // 0x141462862: add eax, 0x91e8583
    rax = t128;

    // 0x141462867: shl rax, 0x23
    rax = t129;

    // 0x14146286b: add r10, qword ptr [rbp - 0x80]
    r10 = t130;

    // 0x14146286f: add r10, rax
    r10 = t131;

    // 0x14146287f: sub r10, r9
    r10 = v6676;

    // 0x141462882: sub r10, rsi
    r10 = t132;

    // 0x141462885: add r9, r15
    r9 = v6686;

    // 0x14146288b: sub r10, r11
    r10 = t133;

    // 0x14146288e: add r9, r11
    r9 = t134;

    // 0x141462891: mov r11, r12
    r11 = v6188;

    // 0x141462894: imul r10, r12
    r10 = v6726;

    // 0x141462898: add r9, r10
    r9 = t135;

    // 0x14146289b: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x1414628a2: mov rax, qword ptr [rbp - 0x18]
    rax = v6349;

    // 0x1414628b9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4413;

    // 0x1414628c3: mov r8, qword ptr [rbp - 0x58]
    r8 = v3222;

    // 0x1414628c7: mov rax, qword ptr [rbp - 0x110]
    rax = v3320;

    // 0x1414628ce: sub rax, r8
    rax = t136;

    // 0x1414628d1: sub rax, rcx
    rax = t137;

    // 0x1414628d4: mov rdx, rax
    rdx = v6805;

    // 0x1414628e1: add rax, rdx
    rax = t138;

    // 0x14146290a: or ebx, r14d
    rbx = t100;

    // 0x14146290d: mov rcx, r11
    rcx = v6742;

    // 0x141462914: or ebx, ecx
    rbx = t139;

    // 0x141462916: imul rax, rbx
    rax = t140;

    // 0x14146291a: add rdx, rax
    rdx = t141;

    // 0x14146292c: sete al
    rax = t142;

    // 0x14146292f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6134;

    // 0x141462936: and r9d, eax
    r9 = t143;

    // 0x141462939: or r9, qword ptr [rbp - 0xf0]
    r9 = v6943;

    // 0x141462940: or r9, r11
    r9 = t144;

    // 0x14146294d: imul rax, r9
    rax = t145;

    // 0x141462951: mov r8, r9
    r8 = v6957;

    // 0x14146295e: add rcx, rax
    rcx = t146;

    // 0x141462961: mov r14, qword ptr [rbp - 0x118]
    r14 = v3346;

    // 0x141462968: imul rcx, r14
    rcx = t147;

    // 0x14146297e: mov rdx, rsi
    rdx = v6784;

    // 0x141462997: mov r10, qword ptr [rbp - 0x128]
    r10 = v3372;

    // 0x14146299e: mov rsi, r10
    rsi = v7034;

    // 0x1414629a1: and rsi, 0xffffffffffffff00
    rsi = t148;

    // 0x1414629ab: or rdx, rsi
    rdx = t149;

    // 0x1414629ae: sub r10, rdx
    r10 = t150;

    // 0x1414629b1: imul r10, rbx
    r10 = t151;

    // 0x1414629b5: add r10, rdx
    r10 = t152;

    // 0x1414629ca: imul rdx, rbx
    rdx = t153;

    // 0x1414629d8: add rsi, rdx
    rsi = t154;

    // 0x1414629f5: imul rdx, r8
    rdx = t155;

    // 0x141462a03: add rsi, rdx
    rsi = t156;

    // 0x141462a06: mov rax, qword ptr [rbp - 0x78]
    rax = v2794;

    // 0x141462a0a: imul rsi, rax
    rsi = t157;

    // 0x141462a20: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3385;

    // 0x141462a24: imul rdx, rsi
    rdx = t158;

    // 0x141462a28: mov r10, qword ptr [rbp - 0x80]
    r10 = v3256;

    // 0x141462a2c: add rsi, r10
    rsi = t159;

    // 0x141462a2f: add rdx, r10
    rdx = t160;

    // 0x141462a32: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5698;

    // 0x141462a36: or rdi, rbx
    rdi = v7175;

    // 0x141462a39: or rdi, qword ptr [rbp - 0x10]
    rdi = v7177;

    // 0x141462a3d: mov r11, qword ptr [rbp - 0x68]
    r11 = v5274;

    // 0x141462a41: or rdi, r11
    rdi = v7184;

    // 0x141462a44: imul rdi, rsi
    rdi = v7159;

    // 0x141462a48: sub rdx, rdi
    rdx = t161;

    // 0x141462a4b: sub rsi, rdi
    rsi = t162;

    // 0x141462a4e: add rdi, r15
    rdi = t163;

    // 0x141462a51: mov r15, qword ptr [rbp - 0x20]
    r15 = v6166;

    // 0x141462a55: imul rdx, r15
    rdx = t164;

    // 0x141462a59: sub rsi, rdx
    rsi = t165;

    // 0x141462a5c: add rdi, rdx
    rdi = t166;

    // 0x141462a5f: mov r8, qword ptr [rbp - 0x50]
    r8 = v6742;

    // 0x141462a63: imul rsi, r8
    rsi = v7234;

    // 0x141462a67: add rdi, rsi
    rdi = t167;

    // 0x141462a7f: xor rdx, rax
    rdx = t168;

    // 0x141462a82: mov r10, qword ptr [rbp - 0x130]
    r10 = v3398;

    // 0x141462a89: sub r10, rdx
    r10 = t169;

    // 0x141462a90: add rdx, r13
    rdx = v7285;

    // 0x141462a93: sub r14, rdx
    r14 = t170;

    // 0x141462a96: imul r14, qword ptr [rbp - 0x48]
    r14 = v7314;

    // 0x141462a9b: add r13, r14
    r13 = v7322;

    // 0x141462a9e: sub r10, r13
    r10 = t171;

    // 0x141462aa1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3222;

    // 0x141462aa5: sub rsi, rdx
    rsi = t172;

    // 0x141462aa8: add rsi, rcx
    rsi = t173;

    // 0x141462aab: lea rax, [rdx + r14]
    rax = t174;

    // 0x141462aaf: sub rsi, r14
    rsi = t175;

    // 0x141462ab2: imul r10, r15
    r10 = t176;

    // 0x141462ab6: mov r14, r15
    r14 = v7228;

    // 0x141462ab9: add rax, r10
    rax = t177;

    // 0x141462abc: sub rsi, r10
    rsi = t178;

    // 0x141462ac9: add rcx, rsi
    rcx = t179;

    // 0x141462acc: imul rcx, r8
    rcx = v7394;

    // 0x141462ad0: mov r15, r8
    r15 = v7250;

    // 0x141462ad3: add rcx, rax
    rcx = t180;

    // 0x141462ae8: add rax, qword ptr [rbp - 0xe8]
    rax = t181;

    // 0x141462aef: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4973;

    // 0x141462af6: imul rax, rsi
    rax = t182;

    // 0x141462afa: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5345;

    // 0x141462b01: sub rdx, rax
    rdx = t183;

    // 0x141462b0e: add rcx, rdx
    rcx = t184;

    // 0x141462b15: add rcx, rax
    rcx = v7439;

    // 0x141462b22: sub rax, rcx
    rax = t185;

    // 0x141462b25: add rcx, qword ptr [rbp - 0x88]
    rcx = t186;

    // 0x141462b36: add rdx, rcx
    rdx = t187;

    // 0x141462b39: imul rax, r14
    rax = t188;

    // 0x141462b3d: add rdx, rax
    rdx = t189;

    // 0x141462b52: imul rax, rsi
    rax = t190;

    // 0x141462b60: imul rdx, rsi
    rdx = t191;

    // 0x141462b6e: add rcx, rdx
    rcx = t192;

    // 0x141462b71: imul rcx, qword ptr [rbp - 0xd8]
    rcx = v7540;

    // 0x141462b79: sub rdx, rcx
    rdx = t193;

    // 0x141462b86: add rsi, rdx
    rsi = t194;

    // 0x141462b8d: sub rdx, rsi
    rdx = v7552;

    // 0x141462b9a: add rdi, rdx
    rdi = t195;

    // 0x141462b9d: imul rdi, rbx
    rdi = v7584;

    // 0x141462ba1: sub rdx, rdi
    rdx = t196;

    // 0x141462bae: add r8, rdx
    r8 = t197;

    // 0x141462bb6: sub rdx, r8
    rdx = v7596;

    // 0x141462bc3: add r9, rdx
    r9 = t198;

    // 0x141462bc6: imul r9, r14
    r9 = t199;

    // 0x141462bca: sub rdx, r9
    rdx = t200;

    // 0x141462bd7: add r10, rdx
    r10 = t201;

    // 0x141462bda: imul r10, r15
    r10 = v7650;

    // 0x141462bde: add rax, qword ptr [rbp - 0x60]
    rax = t202;

    // 0x141462be2: add rax, rcx
    rax = t203;

    // 0x141462be5: add rax, rsi
    rax = v7670;

    // 0x141462be8: add rax, rdi
    rax = t204;

    // 0x141462beb: add rax, r8
    rax = v7686;

    // 0x141462bee: add rax, r9
    rax = t205;

    // 0x141462bf1: add rax, r10
    rax = t206;

    // 0x141462bfe: add rcx, rax
    rcx = t207;

    // 0x141462c01: add rcx, qword ptr [rbp - 0x18]
    rcx = t208;

    // 0x141462c0c: pop rbp
    rbp = v2057;

    // 0x140491361: mov rsp, r12
    rsp = v6756;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6748;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6904;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6984;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7066;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7101;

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
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7134;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7256;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7408;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140092f98: sub rsp, 0x58
    rsp = 0x7fff001fef60;

    // 0x140092f9c: mov rsi, rdx
    rsi = v7818;

    // 0x140092f9f: mov rax, rcx
    rax = v7762;

    // 0x140092fac: imul rcx, rdx
    rcx = t209;

    // 0x140092fb0: mov r8, rcx
    r8 = v7950;

    // 0x140092fb3: shr r8, 0x20
    r8 = t210;

    // 0x140092fb7: mov r9, rcx
    r9 = v7950;

    // 0x140092fba: shr rcx, 0x3c
    rcx = t211;

    // 0x140092fbe: shr r8, cl
    r8 = t212;

    // 0x140092fca: mov rdi, qword ptr [rsi]
    rdi = 0x0;

    // 0x140092fd6: xor r9, r8
    r9 = t213;

    // 0x140092fd9: imul r9, rdx
    r9 = t214;

    // 0x140092fdd: xor r9, rax
    r9 = t215;

    // 0x140092fea: imul rcx, r9
    rcx = t216;

    // 0x140092ff8: xor rdx, rax
    rdx = t217;

    // 0x140092ffb: xor rdx, rcx
    rdx = t218;

    // 0x14009300d: imul rcx, r9
    rcx = t219;

    // 0x14009301b: xor rdx, rcx
    rdx = t220;

    // 0x14009302d: imul rcx, r9
    rcx = t221;

    // 0x14009303b: imul rdx, r9
    rdx = t222;

    // 0x140093049: xor r14, rax
    r14 = t223;

    // 0x14009304c: xor r14, rdx
    r14 = t224;

    // 0x140093059: xor rax, rcx
    rax = t225;

    // 0x14009306b: imul rax, r9
    rax = t226;

    // 0x140093076: sub rcx, rax
    rcx = t227;

    // 0x140093088: imul rax, r9
    rax = t228;

    // 0x140093093: sub rbx, rax
    rbx = t229;

    // 0x14009309d: sub rbp, rax
    rbp = t230;

    // 0x1400930a7: sub r13, rax
    r13 = t231;

    // 0x1400930b4: imul rax, r9
    rax = t232;

    // 0x1400930bf: sub rcx, rax
    rcx = t233;

    // 0x1400930d6: imul rax, r9
    rax = t234;

    // 0x1400930e1: sub r12, rax
    r12 = t235;

    // 0x140093196: imul ecx, dword ptr [rsp + 0x28], 0x29d60145
    rcx = t236;

    // 0x14009319e: xor ecx, 0xb5116c32
    rcx = t237;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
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
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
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
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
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
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint8_t*)0x7fff001fef2f = t273;
    *(uint8_t*)0x7fff001fef2e = t274;
    *(uint8_t*)0x7fff001fef2d = t275;
    *(uint8_t*)0x7fff001fef2c = t276;
    *(uint8_t*)0x7fff001fef2b = t277;
    *(uint8_t*)0x7fff001fef2a = t278;
    *(uint8_t*)0x7fff001fef29 = t279;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t280;
    *(uint8_t*)0x7fff001fef3e = t281;
    *(uint8_t*)0x7fff001fef3d = t282;
    *(uint8_t*)0x7fff001fef3c = t283;
    *(uint8_t*)0x7fff001fef3b = t284;
    *(uint8_t*)0x7fff001fef3a = t285;
    *(uint8_t*)0x7fff001fef39 = t286;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t287;
    *(uint8_t*)0x7fff001fef46 = t288;
    *(uint8_t*)0x7fff001fef45 = t289;
    *(uint8_t*)0x7fff001fef44 = t290;
    *(uint8_t*)0x7fff001fef43 = t291;
    *(uint8_t*)0x7fff001fef42 = t292;
    *(uint8_t*)0x7fff001fef41 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t301;
    *(uint8_t*)0x7fff001fef96 = t302;
    *(uint8_t*)0x7fff001fef95 = t303;
    *(uint8_t*)0x7fff001fef94 = t304;
    *(uint8_t*)0x7fff001fef93 = t305;
    *(uint8_t*)0x7fff001fef92 = t306;
    *(uint8_t*)0x7fff001fef91 = t307;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t308;
    *(uint8_t*)0x7fff001fef9e = t309;
    *(uint8_t*)0x7fff001fef9d = t310;
    *(uint8_t*)0x7fff001fef9c = t311;
    *(uint8_t*)0x7fff001fef9b = t312;
    *(uint8_t*)0x7fff001fef9a = t313;
    *(uint8_t*)0x7fff001fef99 = t314;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t315;
    *(uint8_t*)0x7fff001fefb6 = t316;
    *(uint8_t*)0x7fff001fefb5 = t317;
    *(uint8_t*)0x7fff001fefb4 = t318;
    *(uint8_t*)0x7fff001fefb3 = t319;
    *(uint8_t*)0x7fff001fefb2 = t320;
    *(uint8_t*)0x7fff001fefb1 = t321;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042abe9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142af6027: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142af6038: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141461bed: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141461c08: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t322;
    *(uint8_t*)0x7fff001fedbe = t323;
    *(uint8_t*)0x7fff001fedbd = t324;
    *(uint8_t*)0x7fff001fedbc = t325;
    *(uint8_t*)0x7fff001fedbb = t326;
    *(uint8_t*)0x7fff001fedba = t327;
    *(uint8_t*)0x7fff001fedb9 = t328;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x141461c1e: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb4493132e9609ded;

    // 0x141461c31: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb4493132e9609dee;

    // 0x141461c9d: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t329;
    *(uint8_t*)0x7fff001fee06 = t330;
    *(uint8_t*)0x7fff001fee05 = t331;
    *(uint8_t*)0x7fff001fee04 = t332;
    *(uint8_t*)0x7fff001fee03 = t333;
    *(uint8_t*)0x7fff001fee02 = t334;
    *(uint8_t*)0x7fff001fee01 = t335;
    *(uint64_t*)0x7fff001fee00 = v2935;

    // 0x141461d6a: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3157;

    // 0x141461d75: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2933;

    // 0x141461d8e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v3222;

    // 0x141461d95: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x22;
    *(uint8_t*)0x7fff001fed3e = 0x70;
    *(uint8_t*)0x7fff001fed3d = 0xb5;
    *(uint8_t*)0x7fff001fed3c = 0xdd;
    *(uint8_t*)0x7fff001fed3b = 0x51;
    *(uint8_t*)0x7fff001fed3a = 0x16;
    *(uint8_t*)0x7fff001fed39 = 0xbf;
    *(uint64_t*)0x7fff001fed38 = v3235;

    // 0x141461da9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x8f;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0xdf;
    *(uint8_t*)0x7fff001fedb4 = 0xd7;
    *(uint8_t*)0x7fff001fedb3 = 0xb;
    *(uint8_t*)0x7fff001fedb2 = 0x14;
    *(uint8_t*)0x7fff001fedb1 = 0x67;
    *(uint64_t*)0x7fff001fedb0 = v3256;

    // 0x141461dad: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141461dbc: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t336;
    *(uint8_t*)0x7fff001fed36 = t337;
    *(uint8_t*)0x7fff001fed35 = t338;
    *(uint8_t*)0x7fff001fed34 = t339;
    *(uint8_t*)0x7fff001fed33 = t340;
    *(uint8_t*)0x7fff001fed32 = t341;
    *(uint8_t*)0x7fff001fed31 = t342;
    *(uint64_t*)0x7fff001fed30 = v3288;

    // 0x141461dc7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xf7;
    *(uint8_t*)0x7fff001fedae = 0x6d;
    *(uint8_t*)0x7fff001fedad = 0xb7;
    *(uint8_t*)0x7fff001fedac = 0xec;
    *(uint8_t*)0x7fff001fedab = 0x6;
    *(uint8_t*)0x7fff001fedaa = 0xf9;
    *(uint8_t*)0x7fff001feda9 = 0xa5;
    *(uint64_t*)0x7fff001feda8 = v3307;

    // 0x141461dd3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t343;
    *(uint8_t*)0x7fff001fed26 = t344;
    *(uint8_t*)0x7fff001fed25 = t345;
    *(uint8_t*)0x7fff001fed24 = t346;
    *(uint8_t*)0x7fff001fed23 = t347;
    *(uint8_t*)0x7fff001fed22 = t348;
    *(uint8_t*)0x7fff001fed21 = t349;
    *(uint64_t*)0x7fff001fed20 = v3320;

    // 0x141461ddf: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t350;
    *(uint8_t*)0x7fff001fed2e = t351;
    *(uint8_t*)0x7fff001fed2d = t352;
    *(uint8_t*)0x7fff001fed2c = t353;
    *(uint8_t*)0x7fff001fed2b = t354;
    *(uint8_t*)0x7fff001fed2a = t355;
    *(uint8_t*)0x7fff001fed29 = t356;
    *(uint64_t*)0x7fff001fed28 = v3333;

    // 0x141461dee: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t357;
    *(uint8_t*)0x7fff001fed1e = t358;
    *(uint8_t*)0x7fff001fed1d = t359;
    *(uint8_t*)0x7fff001fed1c = t360;
    *(uint8_t*)0x7fff001fed1b = t361;
    *(uint8_t*)0x7fff001fed1a = t362;
    *(uint8_t*)0x7fff001fed19 = t363;
    *(uint64_t*)0x7fff001fed18 = v3346;

    // 0x141461dfd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3359;

    // 0x141461e09: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t364;
    *(uint8_t*)0x7fff001fed0e = t365;
    *(uint8_t*)0x7fff001fed0d = t366;
    *(uint8_t*)0x7fff001fed0c = t367;
    *(uint8_t*)0x7fff001fed0b = t368;
    *(uint8_t*)0x7fff001fed0a = t369;
    *(uint8_t*)0x7fff001fed09 = t370;
    *(uint64_t*)0x7fff001fed08 = v3372;

    // 0x141461e18: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t371;
    *(uint8_t*)0x7fff001fedc6 = t372;
    *(uint8_t*)0x7fff001fedc5 = t373;
    *(uint8_t*)0x7fff001fedc4 = t374;
    *(uint8_t*)0x7fff001fedc3 = t375;
    *(uint8_t*)0x7fff001fedc2 = t376;
    *(uint8_t*)0x7fff001fedc1 = t377;
    *(uint64_t*)0x7fff001fedc0 = v3385;

    // 0x141461e24: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t378;
    *(uint8_t*)0x7fff001fed06 = t379;
    *(uint8_t*)0x7fff001fed05 = t380;
    *(uint8_t*)0x7fff001fed04 = t381;
    *(uint8_t*)0x7fff001fed03 = t382;
    *(uint8_t*)0x7fff001fed02 = t383;
    *(uint8_t*)0x7fff001fed01 = t384;
    *(uint64_t*)0x7fff001fed00 = v3398;

    // 0x141461e53: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2887;

    // 0x141461e7f: cmp r14b, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x141461e8d: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141461ea1: cmp r13b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141461eea: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x3ff;

    // 0x141461ef4: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141461f3a: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x90;
    *(uint8_t*)0x7fff001fedf6 = 0xf;
    *(uint8_t*)0x7fff001fedf5 = 0x1f;
    *(uint8_t*)0x7fff001fedf4 = 0xe9;
    *(uint8_t*)0x7fff001fedf3 = 0x3;
    *(uint8_t*)0x7fff001fedf2 = 0xdd;
    *(uint8_t*)0x7fff001fedf1 = 0xc7;
    *(uint64_t*)0x7fff001fedf0 = v3856;

    // 0x141461f48: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6ac787173a638bc9;

    // 0x141461f4b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141461f5b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6ac787173a638bca;

    // 0x141461f62: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3906;

    // 0x141461f8a: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3954;

    // 0x141461f9a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3e21fea2db68684f;

    // 0x141461fa0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3986;

    // 0x141461fb3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3e21fea2db686850;

    // 0x141461fb9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4016;

    // 0x141462059: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2885;

    // 0x141462085: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xba;
    *(uint8_t*)0x7fff001fed8e = 0x6c;
    *(uint8_t*)0x7fff001fed8d = 0x16;
    *(uint8_t*)0x7fff001fed8c = 0x7c;
    *(uint8_t*)0x7fff001fed8b = 0x96;
    *(uint8_t*)0x7fff001fed8a = 0x35;
    *(uint8_t*)0x7fff001fed89 = 0x1c;
    *(uint64_t*)0x7fff001fed88 = v4166;

    // 0x1414620dc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414620ea: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4363;

    // 0x14146216f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x9;
    *(uint8_t*)0x7fff001fed71 = 0x2f;
    *(uint64_t*)0x7fff001fed70 = v4520;

    // 0x141462257: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xca;
    *(uint8_t*)0x7fff001fed86 = 0xb1;
    *(uint8_t*)0x7fff001fed85 = 0x93;
    *(uint8_t*)0x7fff001fed84 = 0x2e;
    *(uint8_t*)0x7fff001fed83 = 0xb3;
    *(uint8_t*)0x7fff001fed82 = 0x57;
    *(uint8_t*)0x7fff001fed81 = 0xaa;
    *(uint64_t*)0x7fff001fed80 = v4783;

    // 0x141462261: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t385;
    *(uint8_t*)0x7fff001fed4e = t386;
    *(uint8_t*)0x7fff001fed4d = t387;
    *(uint8_t*)0x7fff001fed4c = t388;
    *(uint8_t*)0x7fff001fed4b = t389;
    *(uint8_t*)0x7fff001fed4a = t390;
    *(uint8_t*)0x7fff001fed49 = t391;
    *(uint64_t*)0x7fff001fed48 = v4798;

    // 0x1414622ba: cmp r15, rcx
    *(bytes<0>*)<sym> = t392;

    // 0x1414622fa: mov word ptr [rcx + rsi], r13w
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint8_t*)0x7fff001fecf8 = 0xff;
    *(uint16_t*)0x7fff001fecf8 = 0xffff;

    // 0x1414622ff: and r15d, r10d
    *(bytes<0>*)<sym> = t393;

    // 0x141462302: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t394;
    *(uint8_t*)0x7fff001fed66 = t395;
    *(uint8_t*)0x7fff001fed65 = t396;
    *(uint8_t*)0x7fff001fed64 = t397;
    *(uint8_t*)0x7fff001fed63 = t398;
    *(uint8_t*)0x7fff001fed62 = t399;
    *(uint8_t*)0x7fff001fed61 = t400;
    *(uint64_t*)0x7fff001fed60 = v4973;

    // 0x1414623dd: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5231;

    // 0x141462405: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5274;

    // 0x141462438: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x53;
    *(uint8_t*)0x7fff001fed6e = 0x2b;
    *(uint8_t*)0x7fff001fed6d = 0x69;
    *(uint8_t*)0x7fff001fed6c = 0xca;
    *(uint8_t*)0x7fff001fed6b = 0x34;
    *(uint8_t*)0x7fff001fed6a = 0x8e;
    *(uint8_t*)0x7fff001fed69 = 0x2d;
    *(uint64_t*)0x7fff001fed68 = v5345;

    // 0x14146254f: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xdf;
    *(uint8_t*)0x7fff001feda6 = 0x7a;
    *(uint8_t*)0x7fff001feda5 = 0x18;
    *(uint8_t*)0x7fff001feda4 = 0xc2;
    *(uint8_t*)0x7fff001feda3 = 0x30;
    *(uint8_t*)0x7fff001feda2 = 0x8d;
    *(uint8_t*)0x7fff001feda1 = 0x23;
    *(uint64_t*)0x7fff001feda0 = v4413;

    // 0x141462566: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5698;

    // 0x14146257d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x35;
    *(uint8_t*)0x7fff001fedfe = 0x4e;
    *(uint8_t*)0x7fff001fedfd = 0xec;
    *(uint8_t*)0x7fff001fedfc = 0xd0;
    *(uint8_t*)0x7fff001fedfb = 0x4c;
    *(uint8_t*)0x7fff001fedfa = 0xc8;
    *(uint8_t*)0x7fff001fedf9 = 0x45;
    *(uint64_t*)0x7fff001fedf8 = v5726;

    // 0x141462680: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t401;
    *(uint8_t*)0x7fff001fed9e = t402;
    *(uint8_t*)0x7fff001fed9d = t403;
    *(uint8_t*)0x7fff001fed9c = t404;
    *(uint8_t*)0x7fff001fed9b = t405;
    *(uint8_t*)0x7fff001fed9a = t406;
    *(uint8_t*)0x7fff001fed99 = t407;
    *(uint64_t*)0x7fff001fed98 = v6025;

    // 0x1414626ba: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5754;

    // 0x1414626d0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6134;

    // 0x1414626e3: and ecx, eax
    *(bytes<0>*)<sym> = t408;

    // 0x1414626e8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t409;
    *(uint8_t*)0x7fff001fee16 = t410;
    *(uint8_t*)0x7fff001fee15 = t411;
    *(uint8_t*)0x7fff001fee14 = t412;
    *(uint8_t*)0x7fff001fee13 = t413;
    *(uint8_t*)0x7fff001fee12 = t414;
    *(uint8_t*)0x7fff001fee11 = t415;
    *(uint64_t*)0x7fff001fee10 = v6166;

    // 0x141462779: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t416;
    *(uint8_t*)0x7fff001fee1e = t417;
    *(uint8_t*)0x7fff001fee1d = t418;
    *(uint8_t*)0x7fff001fee1c = t419;
    *(uint8_t*)0x7fff001fee1b = t420;
    *(uint8_t*)0x7fff001fee1a = t421;
    *(uint8_t*)0x7fff001fee19 = t422;
    *(uint64_t*)0x7fff001fee18 = v6349;

    // 0x141462806: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6507;

    // 0x14146282a: and r8d, 0x123d0b06
    *(bytes<0>*)<sym> = t423;

    // 0x141462837: cmp r10, rdx
    *(bytes<0>*)<sym> = t424;

    // 0x14146283d: or ecx, r8d
    *(bytes<0>*)<sym> = t425;

    // 0x141462840: cmp r15d, 0x573c541f
    *(bytes<0>*)<sym> = t426;

    // 0x141462847: adc eax, 0
    *(bytes<0>*)<sym> = t427;

    // 0x14146285c: mov qword ptr [r8 + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x9;
    *(uint8_t*)0x7fff001ff009 = 0x2f;
    *(uint64_t*)0x7fff001ff008 = v6626;

    // 0x141462860: sub eax, ecx
    *(bytes<0>*)<sym> = t428;

    // 0x141462862: add eax, 0x91e8583
    *(bytes<0>*)<sym> = t429;

    // 0x1414628a6: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t430;
    *(uint8_t*)0x7fff001fee46 = t431;
    *(uint8_t*)0x7fff001fee45 = t432;
    *(uint8_t*)0x7fff001fee44 = t433;
    *(uint8_t*)0x7fff001fee43 = t434;
    *(uint8_t*)0x7fff001fee42 = t435;
    *(uint8_t*)0x7fff001fee41 = t436;
    *(uint64_t*)0x7fff001fee40 = v6758;

    // 0x1414628aa: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t437;
    *(uint8_t*)0x7fff001fee4e = t438;
    *(uint8_t*)0x7fff001fee4d = t439;
    *(uint8_t*)0x7fff001fee4c = t440;
    *(uint8_t*)0x7fff001fee4b = t441;
    *(uint8_t*)0x7fff001fee4a = t442;
    *(uint8_t*)0x7fff001fee49 = t443;
    *(uint64_t*)0x7fff001fee48 = v6748;

    // 0x141462910: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6742;

    // 0x141462914: or ebx, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x14146291d: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t445;
    *(uint8_t*)0x7fff001fee76 = t446;
    *(uint8_t*)0x7fff001fee75 = t447;
    *(uint8_t*)0x7fff001fee74 = t448;
    *(uint8_t*)0x7fff001fee73 = t449;
    *(uint8_t*)0x7fff001fee72 = t450;
    *(uint8_t*)0x7fff001fee71 = t451;
    *(uint64_t*)0x7fff001fee70 = v6904;

    // 0x141462924: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v6025;

    // 0x141462936: and r9d, eax
    *(bytes<0>*)<sym> = t452;

    // 0x14146296c: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t453;
    *(uint8_t*)0x7fff001feece = t454;
    *(uint8_t*)0x7fff001feecd = t455;
    *(uint8_t*)0x7fff001feecc = t456;
    *(uint8_t*)0x7fff001feecb = t457;
    *(uint8_t*)0x7fff001feeca = t458;
    *(uint8_t*)0x7fff001feec9 = t459;
    *(uint64_t*)0x7fff001feec8 = v6984;

    // 0x1414629b8: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t460;
    *(uint8_t*)0x7fff001fef2e = t461;
    *(uint8_t*)0x7fff001fef2d = t462;
    *(uint8_t*)0x7fff001fef2c = t463;
    *(uint8_t*)0x7fff001fef2b = t464;
    *(uint8_t*)0x7fff001fef2a = t465;
    *(uint8_t*)0x7fff001fef29 = t466;
    *(uint64_t*)0x7fff001fef28 = v7066;

    // 0x1414629e3: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7101;

    // 0x141462a0e: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t467;
    *(uint8_t*)0x7fff001fef96 = t468;
    *(uint8_t*)0x7fff001fef95 = t469;
    *(uint8_t*)0x7fff001fef94 = t470;
    *(uint8_t*)0x7fff001fef93 = t471;
    *(uint8_t*)0x7fff001fef92 = t472;
    *(uint8_t*)0x7fff001fef91 = t473;
    *(uint64_t*)0x7fff001fef90 = v7134;

    // 0x141462a6a: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t474;
    *(uint8_t*)0x7fff001fef9e = t475;
    *(uint8_t*)0x7fff001fef9d = t476;
    *(uint8_t*)0x7fff001fef9c = t477;
    *(uint8_t*)0x7fff001fef9b = t478;
    *(uint8_t*)0x7fff001fef9a = t479;
    *(uint8_t*)0x7fff001fef99 = t480;
    *(uint64_t*)0x7fff001fef98 = v7256;

    // 0x141462ad6: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t481;
    *(uint8_t*)0x7fff001fefb6 = t482;
    *(uint8_t*)0x7fff001fefb5 = t483;
    *(uint8_t*)0x7fff001fefb4 = t484;
    *(uint8_t*)0x7fff001fefb3 = t485;
    *(uint8_t*)0x7fff001fefb2 = t486;
    *(uint8_t*)0x7fff001fefb1 = t487;
    *(uint64_t*)0x7fff001fefb0 = v7408;

    // 0x141462b40: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t488;
    *(uint8_t*)0x7fff001fefde = t489;
    *(uint8_t*)0x7fff001fefdd = t490;
    *(uint8_t*)0x7fff001fefdc = t491;
    *(uint8_t*)0x7fff001fefdb = t492;
    *(uint8_t*)0x7fff001fefda = t493;
    *(uint8_t*)0x7fff001fefd9 = t494;
    *(uint64_t*)0x7fff001fefd8 = v7507;

    // 0x140491364: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x140491369;

    // 0x140491371: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x140491375;

    // 0x140092f8c: push r15
    *(uint8_t*)0x7fff001feff7 = t495;
    *(uint8_t*)0x7fff001feff6 = t496;
    *(uint8_t*)0x7fff001feff5 = t497;
    *(uint8_t*)0x7fff001feff4 = t498;
    *(uint8_t*)0x7fff001feff3 = t499;
    *(uint8_t*)0x7fff001feff2 = t500;
    *(uint8_t*)0x7fff001feff1 = t501;
    *(uint64_t*)0x7fff001feff0 = v7798;

    // 0x140092f8e: push r14
    *(uint8_t*)0x7fff001fefef = t502;
    *(uint8_t*)0x7fff001fefee = t503;
    *(uint8_t*)0x7fff001fefed = t504;
    *(uint8_t*)0x7fff001fefec = t505;
    *(uint8_t*)0x7fff001fefeb = t506;
    *(uint8_t*)0x7fff001fefea = t507;
    *(uint8_t*)0x7fff001fefe9 = t508;
    *(uint64_t*)0x7fff001fefe8 = v7774;

    // 0x140092f90: push r13
    *(uint8_t*)0x7fff001fefe7 = t509;
    *(uint8_t*)0x7fff001fefe6 = t510;
    *(uint8_t*)0x7fff001fefe5 = t511;
    *(uint8_t*)0x7fff001fefe4 = t512;
    *(uint8_t*)0x7fff001fefe3 = t513;
    *(uint8_t*)0x7fff001fefe2 = t514;
    *(uint8_t*)0x7fff001fefe1 = t515;
    *(uint64_t*)0x7fff001fefe0 = v7796;

    // 0x140092f92: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7772;

    // 0x140092f94: push rsi
    *(uint8_t*)0x7fff001fefd7 = t516;
    *(uint8_t*)0x7fff001fefd6 = t517;
    *(uint8_t*)0x7fff001fefd5 = t518;
    *(uint8_t*)0x7fff001fefd4 = t519;
    *(uint8_t*)0x7fff001fefd3 = t520;
    *(uint8_t*)0x7fff001fefd2 = t521;
    *(uint8_t*)0x7fff001fefd1 = t522;
    *(uint64_t*)0x7fff001fefd0 = v7782;

    // 0x140092f95: push rdi
    *(uint8_t*)0x7fff001fefcf = t523;
    *(uint8_t*)0x7fff001fefce = t524;
    *(uint8_t*)0x7fff001fefcd = t525;
    *(uint8_t*)0x7fff001fefcc = t526;
    *(uint8_t*)0x7fff001fefcb = t527;
    *(uint8_t*)0x7fff001fefca = t528;
    *(uint8_t*)0x7fff001fefc9 = t529;
    *(uint64_t*)0x7fff001fefc8 = v7814;

    // 0x140092f96: push rbp
    *(uint8_t*)0x7fff001fefc7 = t530;
    *(uint8_t*)0x7fff001fefc6 = t531;
    *(uint8_t*)0x7fff001fefc5 = t532;
    *(uint8_t*)0x7fff001fefc4 = t533;
    *(uint8_t*)0x7fff001fefc3 = t534;
    *(uint8_t*)0x7fff001fefc2 = t535;
    *(uint8_t*)0x7fff001fefc1 = t536;
    *(uint64_t*)0x7fff001fefc0 = v7804;

    // 0x140092f97: push rbx
    *(uint8_t*)0x7fff001fefbf = t537;
    *(uint8_t*)0x7fff001fefbe = t538;
    *(uint8_t*)0x7fff001fefbd = t539;
    *(uint8_t*)0x7fff001fefbc = t540;
    *(uint8_t*)0x7fff001fefbb = t541;
    *(uint8_t*)0x7fff001fefba = t542;
    *(uint8_t*)0x7fff001fefb9 = t543;
    *(uint64_t*)0x7fff001fefb8 = v7812;

    // 0x140092fc1: test rsi, rsi
    *(bytes<0>*)<sym> = v7944;

    // 0x140092fcd: cmp rdi, rsi
    *(bytes<0>*)<sym> = t544;

    // 0x140092ffe: mov qword ptr [rsp + 0x50], rdx
    *(uint8_t*)0x7fff001fefb7 = t545;
    *(uint8_t*)0x7fff001fefb6 = t546;
    *(uint8_t*)0x7fff001fefb5 = t547;
    *(uint8_t*)0x7fff001fefb4 = t548;
    *(uint8_t*)0x7fff001fefb3 = t549;
    *(uint8_t*)0x7fff001fefb2 = t550;
    *(uint8_t*)0x7fff001fefb1 = t551;
    *(uint64_t*)0x7fff001fefb0 = v8031;

    // 0x14009301e: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fefaf = t552;
    *(uint8_t*)0x7fff001fefae = t553;
    *(uint8_t*)0x7fff001fefad = t554;
    *(uint8_t*)0x7fff001fefac = t555;
    *(uint8_t*)0x7fff001fefab = t556;
    *(uint8_t*)0x7fff001fefaa = t557;
    *(uint8_t*)0x7fff001fefa9 = t558;
    *(uint64_t*)0x7fff001fefa8 = v8057;

    // 0x14009305c: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fefa7 = t559;
    *(uint8_t*)0x7fff001fefa6 = t560;
    *(uint8_t*)0x7fff001fefa5 = t561;
    *(uint8_t*)0x7fff001fefa4 = t562;
    *(uint8_t*)0x7fff001fefa3 = t563;
    *(uint8_t*)0x7fff001fefa2 = t564;
    *(uint8_t*)0x7fff001fefa1 = t565;
    *(uint64_t*)0x7fff001fefa0 = v8105;

    // 0x140093079: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fef9f = t566;
    *(uint8_t*)0x7fff001fef9e = t567;
    *(uint8_t*)0x7fff001fef9d = t568;
    *(uint8_t*)0x7fff001fef9c = t569;
    *(uint8_t*)0x7fff001fef9b = t570;
    *(uint8_t*)0x7fff001fef9a = t571;
    *(uint8_t*)0x7fff001fef99 = t572;
    *(uint64_t*)0x7fff001fef98 = v8131;

    // 0x1400930c2: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fef97 = t573;
    *(uint8_t*)0x7fff001fef96 = t574;
    *(uint8_t*)0x7fff001fef95 = t575;
    *(uint8_t*)0x7fff001fef94 = t576;
    *(uint8_t*)0x7fff001fef93 = t577;
    *(uint8_t*)0x7fff001fef92 = t578;
    *(uint8_t*)0x7fff001fef91 = t579;
    *(uint64_t*)0x7fff001fef90 = v8194;

    // 0x1400930d1: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001fef8f = t580;
    *(uint8_t*)0x7fff001fef8e = t581;
    *(uint8_t*)0x7fff001fef8d = t582;
    *(uint8_t*)0x7fff001fef8c = t583;
    *(uint8_t*)0x7fff001fef8b = t584;
    *(uint8_t*)0x7fff001fef8a = t585;
    *(uint8_t*)0x7fff001fef89 = t586;
    *(uint64_t*)0x7fff001fef88 = v8009;

    // 0x1400930e4: cmp qword ptr [rdi + 8], rsi
    *(bytes<0>*)<sym> = t544;

    // 0x140093196: imul ecx, dword ptr [rsp + 0x28], 0x29d60145
    *(bytes<0>*)<sym> = t587;

    // 0x14009319e: xor ecx, 0xb5116c32
    *(bytes<0>*)<sym> = t588;
```
