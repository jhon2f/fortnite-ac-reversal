# Devirtualized pseudocode — chain driver_14040fcb9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040fcb9` |
| seed | `0xdcd1b7d082929d7c` |
| insns_emulated | `3835` |
| expected_insns | `1131` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a6c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1095 |
| raw mem_writes | 6546 |
| stmts after lifting | 2515 |
| constant-only writes before fold | 1199 |
| constant-only writes after fold  | 1199 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 654 |
| CSE duplicate RHS avoided | 92 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a6e
```

## CSE common sub-expressions

```
    t1 = (v3742 - v3744)
    t2 = (v3746 - v3841)
    t3 = (v3856 + v3848)
    t4 = (v3841 + v3744)
    t5 = (v3870 + v3866)
    t6 = (v4881 ^ v4877)
    t7 = (v4883 * v4877)
    t8 = (v4894 >> 0x3c)
    t9 = (v4903 >> 0x20)
   t10 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
   t11 = (v4912 ^ v4890)
   t12 = (v4942 * v4877)
   t13 = (v4955 ^ v4953)
   t14 = (v4959 * v4953)
   t15 = (v4970 >> 0x3c)
   t16 = (v4979 >> 0x20)
   t17 = (v4981 >> (zext<64>(extract<7:0>(v4972)) & 0x3f))
   t18 = (v4879 ^ v4995)
   t19 = (v4997 * v4995)
   t20 = (v5008 >> 0x3c)
   t21 = (v5017 >> 0x20)
   t22 = (v5019 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t23 = (v4988 ^ v4966)
   t24 = (v5033 * v4953)
   t25 = (v5026 ^ v5004)
   t26 = (v5044 * v4995)
   t27 = (v5051 ^ v4949)
   t28 = (v5062 ^ v5055)
   t29 = (v5073 ^ v5071)
   t30 = (v5075 * v5071)
   t31 = (v5086 >> 0x3c)
   t32 = (v5095 >> 0x20)
   t33 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
   t34 = (v5104 ^ v5082)
   t35 = (v5111 * v5071)
   t36 = (v5118 ^ v4949)
   t37 = (v5129 ^ v5122)
   t38 = (v5040 ^ v4949)
   t39 = (v5188 + v5170)
   t40 = (v5131 | v5064)
   t41 = concat(0x0, ((v5210 == 1) ? 0x1 : 0x0))
   t42 = (v5216 ^ v5214)
   t43 = (v5218 * v5214)
   t44 = (v5229 >> 0x3c)
   t45 = (v5238 >> 0x20)
   t46 = (v5240 >> (zext<64>(extract<7:0>(v5231)) & 0x3f))
   t47 = (v5247 ^ v5225)
   t48 = (v5254 * v5214)
   t49 = (v5261 ^ v4949)
   t50 = concat(0x0, ((v5287 == 1) ? 0x1 : 0x0))
   t51 = (v5297 ^ v5293)
   t52 = (v5299 * v5293)
   t53 = (v5310 >> 0x3c)
   t54 = (v5319 >> 0x20)
   t55 = (v5321 >> (zext<64>(extract<7:0>(v5312)) & 0x3f))
   t56 = zext<?>(v5335)
   t57 = (v5328 ^ v5306)
   t58 = (v5354 * v5293)
   t59 = (v5367 ^ v5365)
   t60 = (v5371 * v5365)
   t61 = (v5382 >> 0x3c)
   t62 = (v5391 >> 0x20)
   t63 = (v5393 >> (zext<64>(extract<7:0>(v5384)) & 0x3f))
   t64 = (v5400 ^ v5378)
   t65 = (v5407 * v5365)
   t66 = (v5361 ^ v5414)
   t67 = (v5425 ^ v5418)
   t68 = (v5295 ^ v5434)
   t69 = (v5436 * v5434)
   t70 = (v5447 >> 0x3c)
   t71 = (v5456 >> 0x20)
   t72 = (v5458 >> (zext<64>(extract<7:0>(v5449)) & 0x3f))
   t73 = (v5465 ^ v5443)
   t74 = (v5472 * v5434)
   t75 = (v5479 ^ v5414)
   t76 = (v5492 ^ v5490)
   t77 = (v5496 * v5490)
   t78 = (v5507 >> 0x3c)
   t79 = (v5516 >> 0x20)
   t80 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
   t81 = (v5532 ^ v5483)
   t82 = (v5534 | v5427)
   t83 = (v5525 ^ v5503)
   t84 = (v5548 * v5490)
   t85 = (v5555 ^ v5414)
   t86 = (v5566 ^ v5559)
   t87 = (v5190 * v5336)
   t88 = (v5601 - v5575)
   t89 = (v5568 | v5541)
   t90 = concat(0x0, ((v5627 == 1) ? 0x1 : 0x0))
   t91 = (v5635 ^ v5633)
   t92 = (v5637 * v5633)
   t93 = (v5648 >> 0x3c)
   t94 = (v5657 >> 0x20)
   t95 = (v5659 >> (zext<64>(extract<7:0>(v5650)) & 0x3f))
   t96 = zext<?>(v5673)
   t97 = (v5666 ^ v5644)
   t98 = (v5692 * v5633)
   t99 = (v5699 ^ v5414)
  t100 = (v5611 + v5575)
  t101 = (v5729 - v5721)
  t102 = (v5739 + v5731)
  t103 = (v5741 * v5674)
  t104 = (v5749 + v5721)
  t105 = (v6057 - v5753)
  t106 = (v6158 - v5753)
  t107 = (v6165 - v6080)
  t108 = (v6181 + v6173)
  t109 = (v6195 ^ v6191)
  t110 = (v6197 * v6191)
  t111 = (v6208 >> 0x3c)
  t112 = (v6217 >> 0x20)
  t113 = (v6219 >> (zext<64>(extract<7:0>(v6210)) & 0x3f))
  t114 = (v6235 ^ v6233)
  t115 = (v6239 * v6233)
  t116 = (v6250 >> 0x3c)
  t117 = (v6259 >> 0x20)
  t118 = (v6261 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
  t119 = (v6226 ^ v6204)
  t120 = (v6275 * v6191)
  t121 = (v6268 ^ v6246)
  t122 = (v6286 * v6233)
  t123 = (v6282 ^ v6293)
  t124 = (v6304 ^ v6297)
  t125 = (v6317 ^ v6313)
  t126 = (v6319 * v6313)
  t127 = (v6330 >> 0x3c)
  t128 = (v6339 >> 0x20)
  t129 = (v6341 >> (zext<64>(extract<7:0>(v6332)) & 0x3f))
  t130 = (v6348 ^ v6326)
  t131 = (v6355 * v6313)
  t132 = (v6362 ^ v6293)
  t133 = (v6373 ^ v6366)
  t134 = (v6397 + v5753)
  t135 = (v6407 - v6399)
  t136 = (v6375 | v6306)
  t137 = concat(0x1624ce, ((v6439 == 1) ? 0x1 : 0x0))
  t138 = concat(0x1624ce, (((v6439 == 1) ? 0x1 : 0x0) & 0x1))
  t139 = (v6452 ^ v6450)
  t140 = (v6456 * v6450)
  t141 = (v6467 >> 0x3c)
  t142 = (v6476 >> 0x20)
  t143 = (v6478 >> (zext<64>(extract<7:0>(v6469)) & 0x3f))
  t144 = (v6485 ^ v6463)
  t145 = (v6492 * v6450)
  t146 = (v6499 ^ v6293)
  t147 = concat(0x0, ((v6518 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6548)
  t149 = zext<?>(v6551)
  t150 = (v6454 ^ v6561)
  t151 = (v6563 * v6561)
  t152 = (v6574 >> 0x3c)
  t153 = (v6583 >> 0x20)
  t154 = (v6585 >> (zext<64>(extract<7:0>(v6576)) & 0x3f))
  t155 = (v6592 ^ v6570)
  t156 = (v6599 * v6561)
  t157 = (v6606 ^ v6293)
  t158 = (v6628 - v5753)
  t159 = (v6630 - v6080)
  t160 = (v6646 - v6430)
  t161 = (v6662 + v6654)
  t162 = (v6399 + v2792)
  t163 = (v6672 + v6430)
  t164 = (v6688 + v6680)
  t165 = (v6664 * v6559)
  t166 = (v6690 + v6698)
  t167 = (0x4 + v6723)
  t168 = (v6727 & v6725)
  t169 = (v6723 >> 0x24)
  t170 = zext<?>(v6751)
  t171 = (v6752 << 0x24)
  t172 = (v6777 | v6729)
  t173 = (v6791 | v5336)
  t174 = (v6806 | v6793)
  t175 = (v6824 | v6813)
  t176 = (v6838 - v6840)
  t177 = (v6831 | v6702)
  t178 = (v6842 * v6850)
  t179 = (v6857 + v6840)
  t180 = (v6840 - v6784)
  t181 = (v6888 | v6820)
  t182 = (v6925 * v6880)
  t183 = (v6784 + v6938)
  t184 = -(v6942)
  t185 = (v6938 + v6958)
  t186 = (v6880 - v6962)
  t187 = -(v7010)
  t188 = (v7026 - v6958)
  t189 = (v7010 + v6958)
  t190 = (v7018 - v7050)
  t191 = (v7042 + v7050)
  t192 = (v7054 * v6702)
  t193 = (v7062 + v7081)
  t194 = (v7130 - v7128)
  t195 = (v7132 * v6850)
  t196 = (v7151 + v7128)
  t197 = (v7128 - v7121)
  t198 = (v7163 + v7171)
  t199 = (v7173 * v6890)
  t200 = (v7179 - v7121)
  t201 = (v7181 - v7175)
  t202 = (v7189 + v7171)
  t203 = (v7163 - v7175)
  t204 = (v7211 - v7207)
  t205 = (v7219 + v7171)
  t206 = (v7175 + v7121)
  t207 = (v7197 - v7207)
  t208 = (v7235 + v7207)
  t209 = (v7273 - v7289)
  t210 = (v7281 + v7289)
  t211 = (v7309 + v7301)
  t212 = (v7293 * v6702)
  t213 = (v7311 + v7319)
  t214 = (v7357 - v7355)
  t215 = (v7359 * v6850)
  t216 = (v7367 + v7355)
  t217 = (v7416 - v7407)
  t218 = (v7437 & v7426)
  t219 = (v7446 >> 0x26)
  t220 = zext<?>(v7466)
  t221 = zext<?>(v7482)
  t222 = (v7426 & v7418)
  t223 = zext<?>(v7506)
  t224 = (v7507 << 0x26)
  t225 = (v7515 | v7491)
  t226 = (v7540 - v7522)
  t227 = (v7414 & v7603)
  t228 = (v7626 >> 0x25)
  t229 = zext<?>(v7637)
  t230 = zext<?>(v7653)
  t231 = (v7418 & v7603)
  t232 = zext<?>(v7677)
  t233 = (v7678 << 0x25)
  t234 = (v7686 | v7662)
  t235 = (v7693 - v7522)
  t236 = (v7724 + v7726)
  t237 = (v7716 - v7726)
  t238 = (v7738 * v6702)
  t239 = (v7746 + v7730)
  t240 = (v7834 - v7803)
  t241 = (v7836 + v7844)
  t242 = (v7846 * v7848)
  t243 = (v7848 | v7821)
  t244 = (v7854 * v7783)
  t245 = (v7865 - v7861)
  t246 = (v7867 + v4322)
  t247 = (v7783 - v7861)
  t248 = (v7861 + v3636)
  t249 = (v7883 - v7899)
  t250 = (v7891 + v7899)
  t251 = (v7903 * v7919)
  t252 = (v7911 + v7921)
  t253 = (v7967 * v7959)
  t254 = (v7997 - v7999)
  t255 = (v8001 * v6850)
  t256 = (v8009 + v7999)
  t257 = (v7803 + v7850)
  t258 = (v8051 - v7850)
  t259 = -(v8032)
  t260 = (v8063 + v7844)
  t261 = (v8053 - v8079)
  t262 = (v8083 + v7844)
  t263 = (v8101 * v5336)
  t264 = (v8107 + v8103)
  t265 = (v8103 - v8117)
  t266 = (v8129 + v8121)
  t267 = (v8131 * v8139)
  t268 = (v8121 - v8141)
  t269 = (v8153 + v8145)
  t270 = (v8071 - v8079)
  t271 = (v8145 - v8163)
  t272 = (v8205 + v8197)
  t273 = (v8191 | v8219)
  t274 = (v8235 - v7522)
  t275 = (v8228 * v8237)
  t276 = (v8245 + v7522)
  t277 = (v8091 + v8032)
  t278 = (v8280 - v8193)
  t279 = (v8288 + v8193)
  t280 = (v8312 + v8304)
  t281 = (v8296 * v8219)
  t282 = (v8314 + v8322)
  t283 = (v8377 * v8139)
  t284 = (v8385 + v8371)
  t285 = (v8397 - v8389)
  t286 = (v8407 + v8389)
  t287 = (v8399 * v8326)
  t288 = (v8409 + v8417)
  t289 = (v8442 - v8440)
  t290 = (v8452 + v8444)
  t291 = (v8454 * v8139)
  t292 = (v8466 - v8440)
  t293 = (v8468 - v8462)
  t294 = (v8486 + v8484)
  t295 = (v8440 + v8349)
  t296 = (v8496 + v8462)
  t297 = (v8512 + v8504)
  t298 = (v8488 * v8326)
  t299 = (v8514 + v8522)
  t300 = (v8547 * v8545)
  t301 = (v8197 - v8215)
  t302 = (v8553 + v8545)
  t303 = (v8561 * v8326)
  t304 = (v8549 + v8351)
  t305 = (v8573 + v8117)
  t306 = (v8581 + v8141)
  t307 = (v8589 + v8163)
  t308 = (v8597 + v8215)
  t309 = (v8605 + v8569)
  t310 = (v8621 + v8613)
  t311 = (v8623 + v6704)
  t312 = (v8807 * v8805)
  t313 = (v8813 >> 0x20)
  t314 = (v8822 >> 0x3c)
  t315 = (v8815 >> (zext<64>(extract<7:0>(v8824)) & 0x3f))
  t316 = (v8831 ^ v8809)
  t317 = (v8840 * v8805)
  t318 = (v8847 ^ v8801)
  t319 = (v8803 << 0x30)
  t320 = (v8858 | v8697)
  t321 = (v8872 * v8851)
  t322 = -(v8874)
  t323 = (v8890 * v8851)
  t324 = (v8896 ^ v8801)
  t325 = (v8898 ^ v8892)
  t326 = (v8912 * v8851)
  t327 = (v8918 - v8914)
  t328 = extract<63:56>(v2048)
  t329 = extract<55:48>(v2048)
  t330 = extract<47:40>(v2048)
  t331 = extract<39:32>(v2048)
  t332 = extract<31:24>(v2048)
  t333 = extract<23:16>(v2048)
  t334 = extract<15:8>(v2048)
  t335 = extract<63:56>(v2050)
  t336 = extract<55:48>(v2050)
  t337 = extract<47:40>(v2050)
  t338 = extract<39:32>(v2050)
  t339 = extract<31:24>(v2050)
  t340 = extract<23:16>(v2050)
  t341 = extract<15:8>(v2050)
  t342 = extract<63:56>(v2054)
  t343 = extract<55:48>(v2054)
  t344 = extract<47:40>(v2054)
  t345 = extract<39:32>(v2054)
  t346 = extract<31:24>(v2054)
  t347 = extract<23:16>(v2054)
  t348 = extract<15:8>(v2054)
  t349 = extract<63:56>(v2058)
  t350 = extract<55:48>(v2058)
  t351 = extract<47:40>(v2058)
  t352 = extract<39:32>(v2058)
  t353 = extract<31:24>(v2058)
  t354 = extract<23:16>(v2058)
  t355 = extract<15:8>(v2058)
  t356 = extract<63:56>(v2056)
  t357 = extract<55:48>(v2056)
  t358 = extract<47:40>(v2056)
  t359 = extract<39:32>(v2056)
  t360 = extract<31:24>(v2056)
  t361 = extract<23:16>(v2056)
  t362 = extract<15:8>(v2056)
  t363 = extract<63:56>(v2051)
  t364 = extract<55:48>(v2051)
  t365 = extract<47:40>(v2051)
  t366 = extract<39:32>(v2051)
  t367 = extract<31:24>(v2051)
  t368 = extract<23:16>(v2051)
  t369 = extract<15:8>(v2051)
  t370 = extract<63:56>(v2053)
  t371 = extract<55:48>(v2053)
  t372 = extract<47:40>(v2053)
  t373 = extract<39:32>(v2053)
  t374 = extract<31:24>(v2053)
  t375 = extract<23:16>(v2053)
  t376 = extract<15:8>(v2053)
  t377 = extract<63:56>(v2055)
  t378 = extract<55:48>(v2055)
  t379 = extract<47:40>(v2055)
  t380 = extract<39:32>(v2055)
  t381 = extract<31:24>(v2055)
  t382 = extract<23:16>(v2055)
  t383 = extract<15:8>(v2055)
  t384 = extract<63:56>(v2057)
  t385 = extract<55:48>(v2057)
  t386 = extract<47:40>(v2057)
  t387 = extract<39:32>(v2057)
  t388 = extract<31:24>(v2057)
  t389 = extract<23:16>(v2057)
  t390 = extract<15:8>(v2057)
  t391 = extract<63:56>(v2403)
  t392 = extract<55:48>(v2403)
  t393 = extract<47:40>(v2403)
  t394 = extract<39:32>(v2403)
  t395 = extract<31:24>(v2403)
  t396 = extract<23:16>(v2403)
  t397 = extract<15:8>(v2403)
  t398 = extract<63:56>(v2059)
  t399 = extract<55:48>(v2059)
  t400 = extract<47:40>(v2059)
  t401 = extract<39:32>(v2059)
  t402 = extract<31:24>(v2059)
  t403 = extract<23:16>(v2059)
  t404 = extract<15:8>(v2059)
  t405 = extract<63:56>(v2049)
  t406 = extract<55:48>(v2049)
  t407 = extract<47:40>(v2049)
  t408 = extract<39:32>(v2049)
  t409 = extract<31:24>(v2049)
  t410 = extract<23:16>(v2049)
  t411 = extract<15:8>(v2049)
  t412 = extract<63:56>(v2805)
  t413 = extract<55:48>(v2805)
  t414 = extract<47:40>(v2805)
  t415 = extract<39:32>(v2805)
  t416 = extract<31:24>(v2805)
  t417 = extract<23:16>(v2805)
  t418 = extract<15:8>(v2805)
  t419 = extract<63:56>(v2818)
  t420 = extract<55:48>(v2818)
  t421 = extract<47:40>(v2818)
  t422 = extract<39:32>(v2818)
  t423 = extract<31:24>(v2818)
  t424 = extract<23:16>(v2818)
  t425 = extract<15:8>(v2818)
  t426 = extract<63:56>(v2940)
  t427 = extract<55:48>(v2940)
  t428 = extract<47:40>(v2940)
  t429 = extract<39:32>(v2940)
  t430 = extract<31:24>(v2940)
  t431 = extract<23:16>(v2940)
  t432 = extract<15:8>(v2940)
  t433 = extract<63:56>(v2953)
  t434 = extract<55:48>(v2953)
  t435 = extract<47:40>(v2953)
  t436 = extract<39:32>(v2953)
  t437 = extract<31:24>(v2953)
  t438 = extract<23:16>(v2953)
  t439 = extract<15:8>(v2953)
  t440 = extract<63:56>(v2979)
  t441 = extract<55:48>(v2979)
  t442 = extract<47:40>(v2979)
  t443 = extract<39:32>(v2979)
  t444 = extract<31:24>(v2979)
  t445 = extract<23:16>(v2979)
  t446 = extract<15:8>(v2979)
  t447 = extract<63:56>(v3005)
  t448 = extract<55:48>(v3005)
  t449 = extract<47:40>(v3005)
  t450 = extract<39:32>(v3005)
  t451 = extract<31:24>(v3005)
  t452 = extract<23:16>(v3005)
  t453 = extract<15:8>(v3005)
  t454 = extract<63:56>(v3018)
  t455 = extract<55:48>(v3018)
  t456 = extract<47:40>(v3018)
  t457 = extract<39:32>(v3018)
  t458 = extract<31:24>(v3018)
  t459 = extract<23:16>(v3018)
  t460 = extract<15:8>(v3018)
  t461 = extract<63:56>(v3031)
  t462 = extract<55:48>(v3031)
  t463 = extract<47:40>(v3031)
  t464 = extract<39:32>(v3031)
  t465 = extract<31:24>(v3031)
  t466 = extract<23:16>(v3031)
  t467 = extract<15:8>(v3031)
  t468 = extract<63:56>(v3044)
  t469 = extract<55:48>(v3044)
  t470 = extract<47:40>(v3044)
  t471 = extract<39:32>(v3044)
  t472 = extract<31:24>(v3044)
  t473 = extract<23:16>(v3044)
  t474 = extract<15:8>(v3044)
  t475 = extract<63:56>(v3057)
  t476 = extract<55:48>(v3057)
  t477 = extract<47:40>(v3057)
  t478 = extract<39:32>(v3057)
  t479 = extract<31:24>(v3057)
  t480 = extract<23:16>(v3057)
  t481 = extract<15:8>(v3057)
  t482 = extract<63:56>(v3070)
  t483 = extract<55:48>(v3070)
  t484 = extract<47:40>(v3070)
  t485 = extract<39:32>(v3070)
  t486 = extract<31:24>(v3070)
  t487 = extract<23:16>(v3070)
  t488 = extract<15:8>(v3070)
  t489 = extract<63:56>(v3457)
  t490 = extract<55:48>(v3457)
  t491 = extract<47:40>(v3457)
  t492 = extract<39:32>(v3457)
  t493 = extract<31:24>(v3457)
  t494 = extract<23:16>(v3457)
  t495 = extract<15:8>(v3457)
  t496 = extract<63:56>(v5170)
  t497 = extract<55:48>(v5170)
  t498 = extract<47:40>(v5170)
  t499 = extract<39:32>(v5170)
  t500 = extract<31:24>(v5170)
  t501 = extract<23:16>(v5170)
  t502 = extract<15:8>(v5170)
  t503 = (v5265 - v5272)
  t504 = (extract<31:0>(v5291) & extract<31:0>(v5212))
  t505 = extract<63:56>(v5336)
  t506 = extract<55:48>(v5336)
  t507 = extract<47:40>(v5336)
  t508 = extract<39:32>(v5336)
  t509 = extract<31:24>(v5335)
  t510 = extract<23:16>(v5335)
  t511 = extract<15:8>(v5335)
  t512 = (extract<31:0>(v5631) & 0x1)
  t513 = extract<63:56>(v5674)
  t514 = extract<55:48>(v5674)
  t515 = extract<47:40>(v5674)
  t516 = extract<39:32>(v5674)
  t517 = extract<31:24>(v5673)
  t518 = extract<23:16>(v5673)
  t519 = extract<15:8>(v5673)
  t520 = extract<63:56>(v5703)
  t521 = extract<55:48>(v5703)
  t522 = extract<47:40>(v5703)
  t523 = extract<39:32>(v5703)
  t524 = extract<31:24>(v5703)
  t525 = extract<23:16>(v5703)
  t526 = extract<15:8>(v5703)
  t527 = (v6503 - v6510)
  t528 = (((v6439 == 1) ? 0x1 : 0x0) & 0x1)
  t529 = zext<?>(v6547)
  t530 = (extract<31:0>(v6545) & v6548)
  t531 = extract<63:56>(v6610)
  t532 = extract<55:48>(v6610)
  t533 = extract<47:40>(v6610)
  t534 = extract<39:32>(v6610)
  t535 = extract<31:24>(v6610)
  t536 = extract<23:16>(v6610)
  t537 = extract<15:8>(v6610)
  t538 = extract<63:56>(v6704)
  t539 = extract<55:48>(v6704)
  t540 = extract<47:40>(v6704)
  t541 = extract<39:32>(v6704)
  t542 = extract<31:24>(v6704)
  t543 = extract<23:16>(v6704)
  t544 = extract<15:8>(v6704)
  t545 = (v6729 - 0x4)
  t546 = (extract<31:0>(v6736) + zext<?>(v6745))
  t547 = extract<63:56>(v6861)
  t548 = extract<55:48>(v6861)
  t549 = extract<47:40>(v6861)
  t550 = extract<39:32>(v6861)
  t551 = extract<31:24>(v6861)
  t552 = extract<23:16>(v6861)
  t553 = extract<15:8>(v6861)
  t554 = extract<63:56>(v6890)
  t555 = extract<55:48>(v6890)
  t556 = extract<47:40>(v6890)
  t557 = extract<39:32>(v6890)
  t558 = extract<31:24>(v6890)
  t559 = extract<23:16>(v6890)
  t560 = extract<15:8>(v6890)
  t561 = extract<63:56>(v6702)
  t562 = extract<55:48>(v6702)
  t563 = extract<47:40>(v6702)
  t564 = extract<39:32>(v6702)
  t565 = extract<31:24>(v6551)
  t566 = extract<23:16>(v6551)
  t567 = extract<15:8>(v6551)
  t568 = extract<63:56>(v7095)
  t569 = extract<55:48>(v7095)
  t570 = extract<47:40>(v7095)
  t571 = extract<39:32>(v7095)
  t572 = extract<31:24>(v7095)
  t573 = extract<23:16>(v7095)
  t574 = extract<15:8>(v7095)
  t575 = extract<63:56>(v7085)
  t576 = extract<55:48>(v7085)
  t577 = extract<47:40>(v7085)
  t578 = extract<39:32>(v7085)
  t579 = extract<31:24>(v7085)
  t580 = extract<23:16>(v7085)
  t581 = extract<15:8>(v7085)
  t582 = extract<63:56>(v6850)
  t583 = extract<55:48>(v6850)
  t584 = extract<47:40>(v6850)
  t585 = extract<39:32>(v6850)
  t586 = extract<31:24>(v6850)
  t587 = extract<23:16>(v6850)
  t588 = extract<15:8>(v6850)
  t589 = extract<63:56>(v7323)
  t590 = extract<55:48>(v7323)
  t591 = extract<47:40>(v7323)
  t592 = extract<39:32>(v7323)
  t593 = extract<31:24>(v7323)
  t594 = extract<23:16>(v7323)
  t595 = extract<15:8>(v7323)
  t596 = extract<63:56>(v7342)
  t597 = extract<55:48>(v7342)
  t598 = extract<47:40>(v7342)
  t599 = extract<39:32>(v7342)
  t600 = extract<31:24>(v7342)
  t601 = extract<23:16>(v7342)
  t602 = extract<15:8>(v7342)
  t603 = extract<63:56>(v7371)
  t604 = extract<55:48>(v7371)
  t605 = extract<47:40>(v7371)
  t606 = extract<39:32>(v7371)
  t607 = extract<31:24>(v7371)
  t608 = extract<23:16>(v7371)
  t609 = extract<15:8>(v7371)
  t610 = extract<63:56>(v7155)
  t611 = extract<55:48>(v7155)
  t612 = extract<47:40>(v7155)
  t613 = extract<39:32>(v7155)
  t614 = extract<31:24>(v7155)
  t615 = extract<23:16>(v7155)
  t616 = extract<15:8>(v7155)
  t617 = extract<31:0>(v7448)
  t618 = (extract<31:0>(v7448) + zext<?>(v7476))
  t619 = (v7439 - v7491)
  t620 = (v7482 - (v7466 + zext<?>(v7500)))
  t621 = extract<31:0>(v7628)
  t622 = (extract<31:0>(v7628) + zext<?>(v7647))
  t623 = (v7612 - v7662)
  t624 = (v7653 - (v7637 + zext<?>(v7671)))
  t625 = extract<63:56>(v7750)
  t626 = extract<55:48>(v7750)
  t627 = extract<47:40>(v7750)
  t628 = extract<39:32>(v7750)
  t629 = extract<31:24>(v7750)
  t630 = extract<23:16>(v7750)
  t631 = extract<15:8>(v7750)
  t632 = extract<63:56>(v7925)
  t633 = extract<55:48>(v7925)
  t634 = extract<47:40>(v7925)
  t635 = extract<39:32>(v7925)
  t636 = extract<31:24>(v7925)
  t637 = extract<23:16>(v7925)
  t638 = extract<15:8>(v7925)
  t639 = extract<63:56>(v7978)
  t640 = extract<55:48>(v7978)
  t641 = extract<47:40>(v7978)
  t642 = extract<39:32>(v7978)
  t643 = extract<31:24>(v7978)
  t644 = extract<23:16>(v7978)
  t645 = extract<15:8>(v7978)
  t646 = extract<63:56>(v8013)
  t647 = extract<55:48>(v8013)
  t648 = extract<47:40>(v8013)
  t649 = extract<39:32>(v8013)
  t650 = extract<31:24>(v8013)
  t651 = extract<23:16>(v8013)
  t652 = extract<15:8>(v8013)
  t653 = extract<63:56>(v8032)
  t654 = extract<55:48>(v8032)
  t655 = extract<47:40>(v8032)
  t656 = extract<39:32>(v8032)
  t657 = extract<31:24>(v8032)
  t658 = extract<23:16>(v8032)
  t659 = extract<15:8>(v8032)
  t660 = extract<63:56>(v8249)
  t661 = extract<55:48>(v8249)
  t662 = extract<47:40>(v8249)
  t663 = extract<39:32>(v8249)
  t664 = extract<31:24>(v8249)
  t665 = extract<23:16>(v8249)
  t666 = extract<15:8>(v8249)
  t667 = extract<63:56>(v8328)
  t668 = extract<55:48>(v8328)
  t669 = extract<47:40>(v8328)
  t670 = extract<39:32>(v8328)
  t671 = extract<31:24>(v8328)
  t672 = extract<23:16>(v8328)
  t673 = extract<15:8>(v8328)
  t674 = extract<63:56>(v8421)
  t675 = extract<55:48>(v8421)
  t676 = extract<47:40>(v8421)
  t677 = extract<39:32>(v8421)
  t678 = extract<31:24>(v8421)
  t679 = extract<23:16>(v8421)
  t680 = extract<15:8>(v8421)
  t681 = extract<63:56>(v8526)
  t682 = extract<55:48>(v8526)
  t683 = extract<47:40>(v8526)
  t684 = extract<39:32>(v8526)
  t685 = extract<31:24>(v8526)
  t686 = extract<23:16>(v8526)
  t687 = extract<15:8>(v8526)
  t688 = extract<63:56>(v8679)
  t689 = extract<55:48>(v8679)
  t690 = extract<47:40>(v8679)
  t691 = extract<39:32>(v8679)
  t692 = extract<31:24>(v8679)
  t693 = extract<23:16>(v8679)
  t694 = extract<15:8>(v8679)
  t695 = extract<63:56>(v8687)
  t696 = extract<55:48>(v8687)
  t697 = extract<47:40>(v8687)
  t698 = extract<39:32>(v8687)
  t699 = extract<31:24>(v8687)
  t700 = extract<23:16>(v8687)
  t701 = extract<15:8>(v8687)
  t702 = extract<63:56>(v8719)
  t703 = extract<55:48>(v8719)
  t704 = extract<47:40>(v8719)
  t705 = extract<39:32>(v8719)
  t706 = extract<31:24>(v8719)
  t707 = extract<23:16>(v8719)
  t708 = extract<15:8>(v8719)
  t709 = extract<63:56>(v8717)
  t710 = extract<55:48>(v8717)
  t711 = extract<47:40>(v8717)
  t712 = extract<39:32>(v8717)
  t713 = extract<31:24>(v8717)
  t714 = extract<23:16>(v8717)
  t715 = extract<15:8>(v8717)
  t716 = extract<7:0>(v8865)
  t717 = (0x2 * extract<7:0>(v8865))
  t718 = (0x3 * extract<7:0>(v8865))
  t719 = (0x4 * extract<7:0>(v8865))
  t720 = (0x5 * extract<7:0>(v8865))
  t721 = (0x6 * extract<7:0>(v8865))
  t722 = (0x7 * extract<7:0>(v8865))
  t723 = (0x8 * extract<7:0>(v8865))
  t724 = (0x9 * extract<7:0>(v8865))
  t725 = (0xa * extract<7:0>(v8865))
  t726 = (0xb * extract<7:0>(v8865))
  t727 = (0xc * extract<7:0>(v8865))
  t728 = (0xd * extract<7:0>(v8865))
  t729 = (0xe * extract<7:0>(v8865))
  t730 = (0xf * extract<7:0>(v8865))
  t731 = (0x10 * extract<7:0>(v8865))
  t732 = (0x11 * extract<7:0>(v8865))
  t733 = (0x12 * extract<7:0>(v8865))
  t734 = (0x13 * extract<7:0>(v8865))
  t735 = (0x14 * extract<7:0>(v8865))
  t736 = (0x15 * extract<7:0>(v8865))
  t737 = (0x16 * extract<7:0>(v8865))
  t738 = (0x17 * extract<7:0>(v8865))
  t739 = (0x18 * extract<7:0>(v8865))
  t740 = (0x19 * extract<7:0>(v8865))
  t741 = (0x1a * extract<7:0>(v8865))
  t742 = (0x1b * extract<7:0>(v8865))
  t743 = (0x1c * extract<7:0>(v8865))
  t744 = (0x1d * extract<7:0>(v8865))
  t745 = (0x1e * extract<7:0>(v8865))
  t746 = (0x1f * extract<7:0>(v8865))
  t747 = (0x20 * extract<7:0>(v8865))
  t748 = (0x21 * extract<7:0>(v8865))
  t749 = (0x22 * extract<7:0>(v8865))
  t750 = (0x23 * extract<7:0>(v8865))
  t751 = (0x24 * extract<7:0>(v8865))
  t752 = (0x25 * extract<7:0>(v8865))
  t753 = (0x26 * extract<7:0>(v8865))
  t754 = (0x27 * extract<7:0>(v8865))
  t755 = (0x28 * extract<7:0>(v8865))
  t756 = (0x29 * extract<7:0>(v8865))
  t757 = (0x2a * extract<7:0>(v8865))
  t758 = (0x2b * extract<7:0>(v8865))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b36e57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406f4617: mov rbp, rsp
    rbp = v2770;

    // 0x1406f4621: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1406f462c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1406f4635: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1406f4641: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1406f467b: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1406f468d: mov rax, rdx
    rax = v2879;

    // 0x1406f46a9: imul rsi, r10
    rsi = v2899;

    // 0x1406f46b3: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1406f46bf: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1406f46ce: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1406f46da: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1406f46e6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1406f46f5: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x1406f4704: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1406f4713: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1406f471f: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x1406f472e: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1406f473a: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1406f4764: mov rdi, rdx
    rdi = v2879;

    // 0x1406f4777: imul r9, r10
    r9 = v3117;

    // 0x1406f479c: mov rdi, rdx
    rdi = v2879;

    // 0x1406f47af: imul r9, r10
    r9 = v3179;

    // 0x1406f47d4: mov rdi, rdx
    rdi = v2879;

    // 0x1406f47e7: imul r9, r10
    r9 = v3241;

    // 0x1406f480c: mov rdi, rdx
    rdi = v2879;

    // 0x1406f481f: imul r9, r10
    r9 = v3303;

    // 0x1406f4844: mov rdi, rdx
    rdi = v2879;

    // 0x1406f4857: imul r9, r10
    r9 = v3365;

    // 0x1406f487c: mov rdi, rdx
    rdi = v2879;

    // 0x1406f488f: imul r9, r10
    r9 = v3427;

    // 0x1406f48a3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3031;

    // 0x1406f48b8: mov rsi, rdx
    rsi = v2879;

    // 0x1406f48cb: imul rdi, r10
    rdi = v3491;

    // 0x1406f4933: imul rdx, r10
    rdx = v3611;

    // 0x1406f4948: mov rdi, rax
    rdi = v3636;

    // 0x1406f4966: mov rdx, rcx
    rdx = v3677;

    // 0x1406f4969: mov r8, qword ptr [rbp - 0x80]
    r8 = v2966;

    // 0x1406f4980: imul rsi, r10
    rsi = v3701;

    // 0x1406f4998: mov rax, rcx
    rax = v3677;

    // 0x1406f499b: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3018;

    // 0x1406f49a2: sub rax, r14
    rax = t1;

    // 0x1406f49d4: mov rcx, rdx
    rcx = v3807;

    // 0x1406f49d7: imul rcx, rax
    rcx = v3746;

    // 0x1406f49fa: sub rax, r8
    rax = t2;

    // 0x1406f4a07: add rsi, rax
    rsi = t3;

    // 0x1406f4a0a: imul rsi, rdx
    rsi = v3858;

    // 0x1406f4a0e: add r8, r14
    r8 = t4;

    // 0x1406f4a11: add r8, rsi
    r8 = t5;

    // 0x1406f4a56: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2992;

    // 0x1406f4a5d: mov r13, r10
    r13 = v3965;

    // 0x1406f4a63: mov rcx, r10
    rcx = v3965;

    // 0x1406f4a7b: mov rdi, r12
    rdi = v4003;

    // 0x1406f4a89: mov rsi, r9
    rsi = v4016;

    // 0x1406f4a97: add rsi, r14
    rsi = v4029;

    // 0x1406f4a9a: mov r15, rsi
    r15 = v4033;

    // 0x1406f4a9d: add rsi, rdi
    rsi = v4009;

    // 0x1406f4abd: add rax, rax
    rax = v4069;

    // 0x1406f4aca: add rsi, r11
    rsi = v4084;

    // 0x1406f4acd: mov r11, rsi
    r11 = v4086;

    // 0x1406f4ad0: sub rsi, rax
    rsi = v4086;

    // 0x1406f4b0b: mov r12, rdi
    r12 = v4060;

    // 0x1406f4b7d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2966;

    // 0x1406f4b81: mov rax, rdi
    rax = v4349;

    // 0x1406f4b9e: mov r13, qword ptr [rbp - 0x48]
    r13 = v3785;

    // 0x1406f4ba2: imul rdx, r13
    rdx = v4373;

    // 0x1406f4bb9: mov rsi, rdx
    rsi = v4383;

    // 0x1406f4bfa: mov rax, r12
    rax = v4322;

    // 0x1406f4c00: mov r15, qword ptr [rbp - 0x20]
    r15 = v3950;

    // 0x1406f4c04: imul rax, r15
    rax = v4481;

    // 0x1406f4c13: mov rax, r8
    rax = v4353;

    // 0x1406f4c20: imul rdx, r13
    rdx = v4454;

    // 0x1406f4c3b: mov r12, rax
    r12 = v4562;

    // 0x1406f4c68: mov r11, qword ptr [rbp - 0x28]
    r11 = v2873;

    // 0x1406f4c6c: imul r8, r11
    r8 = v4600;

    // 0x1406f4c90: imul rcx, r13
    rcx = v4641;

    // 0x1406f4cbb: imul rdx, r15
    rdx = v4680;

    // 0x1406f4cf6: imul rax, r11
    rax = v4763;

    // 0x1406f4d1a: imul rsi, r13
    rsi = v4802;

    // 0x1406f4d51: mov r9, rcx
    r9 = v4867;

    // 0x1406f4d5e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2818;

    // 0x1406f4d65: mov rsi, r8
    rsi = v4879;

    // 0x1406f4d68: xor rsi, rax
    rsi = t6;

    // 0x1406f4d6b: imul rsi, rax
    rsi = t7;

    // 0x1406f4d6f: mov rcx, rsi
    rcx = v4890;

    // 0x1406f4d72: shr rcx, 0x3c
    rcx = t8;

    // 0x1406f4d76: mov rdi, rsi
    rdi = v4890;

    // 0x1406f4d79: shr rdi, 0x20
    rdi = t9;

    // 0x1406f4d7d: shr rdi, cl
    rdi = t10;

    // 0x1406f4d80: imul rdx, r15
    rdx = v4841;

    // 0x1406f4d8b: xor rdi, rsi
    rdi = t11;

    // 0x1406f4d8e: imul rdi, rax
    rdi = t12;

    // 0x1406f4d9c: mov rdx, r8
    rdx = v4879;

    // 0x1406f4d9f: mov r14, r8
    r14 = v4879;

    // 0x1406f4da2: xor rdx, rax
    rdx = t13;

    // 0x1406f4da5: imul rdx, rax
    rdx = t14;

    // 0x1406f4da9: mov rcx, rdx
    rcx = v4966;

    // 0x1406f4dac: shr rcx, 0x3c
    rcx = t15;

    // 0x1406f4db0: mov r10, rdx
    r10 = v4966;

    // 0x1406f4db3: shr r10, 0x20
    r10 = t16;

    // 0x1406f4db7: shr r10, cl
    r10 = t17;

    // 0x1406f4dc4: xor r8, rsi
    r8 = t18;

    // 0x1406f4dc7: imul r8, rsi
    r8 = t19;

    // 0x1406f4dcb: mov rcx, r8
    rcx = v5004;

    // 0x1406f4dce: shr rcx, 0x3c
    rcx = t20;

    // 0x1406f4dd2: mov r9, r8
    r9 = v5004;

    // 0x1406f4dd5: shr r9, 0x20
    r9 = t21;

    // 0x1406f4dd9: shr r9, cl
    r9 = t22;

    // 0x1406f4ddc: xor r10, rdx
    r10 = t23;

    // 0x1406f4ddf: imul r10, rax
    r10 = t24;

    // 0x1406f4de3: xor r9, r8
    r9 = t25;

    // 0x1406f4de6: imul r9, rsi
    r9 = t26;

    // 0x1406f4dea: xor r9, rdi
    r9 = t27;

    // 0x1406f4df7: xor rax, r9
    rax = t28;

    // 0x1406f4e04: mov rsi, r14
    rsi = v4957;

    // 0x1406f4e07: xor rsi, rdx
    rsi = t29;

    // 0x1406f4e0a: imul rsi, rdx
    rsi = t30;

    // 0x1406f4e0e: mov rcx, rsi
    rcx = v5082;

    // 0x1406f4e11: shr rcx, 0x3c
    rcx = t31;

    // 0x1406f4e15: mov r8, rsi
    r8 = v5082;

    // 0x1406f4e18: shr r8, 0x20
    r8 = t32;

    // 0x1406f4e1c: shr r8, cl
    r8 = t33;

    // 0x1406f4e1f: xor r8, rsi
    r8 = t34;

    // 0x1406f4e22: imul r8, rdx
    r8 = t35;

    // 0x1406f4e26: xor r8, rdi
    r8 = t36;

    // 0x1406f4e33: xor rcx, r8
    rcx = t37;

    // 0x1406f4e36: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4416;

    // 0x1406f4e3a: imul rsi, r15
    rsi = v5138;

    // 0x1406f4e42: imul r12, r15
    r12 = v4570;

    // 0x1406f4e4a: xor r10, rdi
    r10 = t38;

    // 0x1406f4e5e: add rdx, r10
    rdx = t39;

    // 0x1406f4e63: or rcx, rax
    rcx = t40;

    // 0x1406f4e66: sete sil
    rsi = t41;

    // 0x1406f4e74: mov r8, r14
    r8 = v4957;

    // 0x1406f4e77: xor r8, rax
    r8 = t42;

    // 0x1406f4e7a: imul r8, rax
    r8 = t43;

    // 0x1406f4e7e: mov rcx, r8
    rcx = v5225;

    // 0x1406f4e81: shr rcx, 0x3c
    rcx = t44;

    // 0x1406f4e85: mov r9, r8
    r9 = v5225;

    // 0x1406f4e88: shr r9, 0x20
    r9 = t45;

    // 0x1406f4e8c: shr r9, cl
    r9 = t46;

    // 0x1406f4e8f: xor r9, r8
    r9 = t47;

    // 0x1406f4e92: imul r9, rax
    r9 = t48;

    // 0x1406f4e96: xor r9, rdi
    r9 = t49;

    // 0x1406f4ea8: sete cl
    rcx = t50;

    // 0x1406f4eab: mov r10, rcx
    r10 = v5289;

    // 0x1406f4eb8: mov r9, qword ptr [rbp - 0x98]
    r9 = v2953;

    // 0x1406f4ebf: mov r8, r9
    r8 = v5295;

    // 0x1406f4ec2: xor r8, rdi
    r8 = t51;

    // 0x1406f4ec5: imul r8, rdi
    r8 = t52;

    // 0x1406f4ec9: mov rcx, r8
    rcx = v5306;

    // 0x1406f4ecc: shr rcx, 0x3c
    rcx = t53;

    // 0x1406f4ed0: mov rax, r8
    rax = v5306;

    // 0x1406f4ed3: shr rax, 0x20
    rax = t54;

    // 0x1406f4ed7: shr rax, cl
    rax = t55;

    // 0x1406f4eda: and r10d, esi
    r10 = t56;

    // 0x1406f4ee1: xor rax, r8
    rax = t57;

    // 0x1406f4ee4: imul rax, rdi
    rax = t58;

    // 0x1406f4ef2: mov r8, r9
    r8 = v5295;

    // 0x1406f4ef5: mov r14, r9
    r14 = v5295;

    // 0x1406f4ef8: xor r8, rsi
    r8 = t59;

    // 0x1406f4efb: imul r8, rsi
    r8 = t60;

    // 0x1406f4eff: mov rcx, r8
    rcx = v5378;

    // 0x1406f4f02: shr rcx, 0x3c
    rcx = t61;

    // 0x1406f4f06: mov rdi, r8
    rdi = v5378;

    // 0x1406f4f09: shr rdi, 0x20
    rdi = t62;

    // 0x1406f4f0d: shr rdi, cl
    rdi = t63;

    // 0x1406f4f10: xor rdi, r8
    rdi = t64;

    // 0x1406f4f13: imul rdi, rsi
    rdi = t65;

    // 0x1406f4f17: xor rax, rdi
    rax = t66;

    // 0x1406f4f24: xor rsi, rax
    rsi = t67;

    // 0x1406f4f31: xor r9, r8
    r9 = t68;

    // 0x1406f4f34: imul r9, r8
    r9 = t69;

    // 0x1406f4f38: mov rcx, r9
    rcx = v5443;

    // 0x1406f4f3b: shr rcx, 0x3c
    rcx = t70;

    // 0x1406f4f3f: mov rax, r9
    rax = v5443;

    // 0x1406f4f42: shr rax, 0x20
    rax = t71;

    // 0x1406f4f46: shr rax, cl
    rax = t72;

    // 0x1406f4f49: xor rax, r9
    rax = t73;

    // 0x1406f4f4c: imul rax, r8
    rax = t74;

    // 0x1406f4f50: xor rax, rdi
    rax = t75;

    // 0x1406f4f5d: mov r9, r14
    r9 = v5369;

    // 0x1406f4f60: mov r12, r14
    r12 = v5369;

    // 0x1406f4f63: xor r9, r8
    r9 = t76;

    // 0x1406f4f66: imul r9, r8
    r9 = t77;

    // 0x1406f4f6a: mov rcx, r9
    rcx = v5503;

    // 0x1406f4f6d: shr rcx, 0x3c
    rcx = t78;

    // 0x1406f4f71: mov r14, r9
    r14 = v5503;

    // 0x1406f4f74: shr r14, 0x20
    r14 = t79;

    // 0x1406f4f78: shr r14, cl
    r14 = t80;

    // 0x1406f4f85: xor rcx, rax
    rcx = t81;

    // 0x1406f4f88: or rcx, rsi
    rcx = t82;

    // 0x1406f4f8b: xor r14, r9
    r14 = t83;

    // 0x1406f4f8e: imul r14, r8
    r14 = t84;

    // 0x1406f4f92: xor r14, rdi
    r14 = t85;

    // 0x1406f4f9f: xor rax, r14
    rax = t86;

    // 0x1406f4fa2: imul rdx, r10
    rdx = t87;

    // 0x1406f4fa9: mov r10, r11
    r10 = v4608;

    // 0x1406f4fbd: sub rsi, rdx
    rsi = t88;

    // 0x1406f4fc0: imul rsi, r8
    rsi = v5603;

    // 0x1406f4fc7: or rax, rcx
    rax = t89;

    // 0x1406f4fca: sete r8b
    r8 = t90;

    // 0x1406f4fce: mov r14, r8
    r14 = v5629;

    // 0x1406f4fdb: mov r8, r12
    r8 = v5494;

    // 0x1406f4fde: xor r8, rax
    r8 = t91;

    // 0x1406f4fe1: imul r8, rax
    r8 = t92;

    // 0x1406f4fe5: mov rcx, r8
    rcx = v5644;

    // 0x1406f4fe8: shr rcx, 0x3c
    rcx = t93;

    // 0x1406f4fec: mov r9, r8
    r9 = v5644;

    // 0x1406f4fef: shr r9, 0x20
    r9 = t94;

    // 0x1406f4ff3: shr r9, cl
    r9 = t95;

    // 0x1406f4ff6: and r14d, r10d
    r14 = t96;

    // 0x1406f5000: xor r9, r8
    r9 = t97;

    // 0x1406f5003: imul r9, rax
    r9 = t98;

    // 0x1406f5007: xor r9, rdi
    r9 = t99;

    // 0x1406f5011: add rsi, rdx
    rsi = t100;

    // 0x1406f5014: mov rax, r9
    rax = v5703;

    // 0x1406f5017: sub rax, rsi
    rax = t101;

    // 0x1406f5024: add r12, rax
    r12 = t102;

    // 0x1406f5027: imul r12, r14
    r12 = t103;

    // 0x1406f502b: add r12, rsi
    r12 = t104;

    // 0x1406f5038: mov r9, qword ptr [rbp - 0x18]
    r9 = v2907;

    // 0x1406f503c: mov rax, r9
    rax = v5763;

    // 0x1406f5046: mov rcx, rax
    rcx = v5774;

    // 0x1406f504d: mov rdx, rax
    rdx = v5774;

    // 0x1406f5064: mov r8, r9
    r8 = v5763;

    // 0x1406f506e: mov rcx, r8
    rcx = v5821;

    // 0x1406f5075: mov rax, r8
    rax = v5821;

    // 0x1406f5097: mov rdi, r9
    rdi = v5763;

    // 0x1406f50a1: mov rcx, rdi
    rcx = v5883;

    // 0x1406f50a8: mov r8, rdi
    r8 = v5883;

    // 0x1406f50e3: mov rdi, r9
    rdi = v5763;

    // 0x1406f50ed: mov rcx, rdi
    rcx = v5966;

    // 0x1406f50f4: mov r8, rdi
    r8 = v5966;

    // 0x1406f5121: mov rdi, rbx
    rdi = v2831;

    // 0x1406f5138: sub r11, r12
    r11 = t105;

    // 0x1406f5143: imul r11, rsi
    r11 = v6059;

    // 0x1406f5159: mov rsi, r9
    rsi = v5763;

    // 0x1406f5163: mov rcx, rsi
    rcx = v6111;

    // 0x1406f516a: mov r8, rsi
    r8 = v6111;

    // 0x1406f5181: sub r8, r12
    r8 = t106;

    // 0x1406f5184: sub r8, r11
    r8 = t107;

    // 0x1406f5191: add r9, r8
    r9 = t108;

    // 0x1406f519e: mov rax, qword ptr [rbp - 0x78]
    rax = v3057;

    // 0x1406f51a2: mov r10, rax
    r10 = v6193;

    // 0x1406f51a5: xor r10, rsi
    r10 = t109;

    // 0x1406f51a8: imul r10, rsi
    r10 = t110;

    // 0x1406f51ac: mov rcx, r10
    rcx = v6204;

    // 0x1406f51af: shr rcx, 0x3c
    rcx = t111;

    // 0x1406f51b3: mov rdx, r10
    rdx = v6204;

    // 0x1406f51b6: shr rdx, 0x20
    rdx = t112;

    // 0x1406f51ba: shr rdx, cl
    rdx = t113;

    // 0x1406f51c7: mov r14, rax
    r14 = v6193;

    // 0x1406f51ca: mov r13, rax
    r13 = v6193;

    // 0x1406f51cd: xor r14, r8
    r14 = t114;

    // 0x1406f51d0: imul r14, r8
    r14 = t115;

    // 0x1406f51d4: mov rcx, r14
    rcx = v6246;

    // 0x1406f51d7: shr rcx, 0x3c
    rcx = t116;

    // 0x1406f51db: mov rax, r14
    rax = v6246;

    // 0x1406f51de: shr rax, 0x20
    rax = t117;

    // 0x1406f51e2: shr rax, cl
    rax = t118;

    // 0x1406f51e5: xor rdx, r10
    rdx = t119;

    // 0x1406f51e8: imul rdx, rsi
    rdx = t120;

    // 0x1406f51ec: xor rax, r14
    rax = t121;

    // 0x1406f51ef: imul rax, r8
    rax = t122;

    // 0x1406f51f3: xor rdx, rax
    rdx = t123;

    // 0x1406f5200: xor rsi, rdx
    rsi = t124;

    // 0x1406f520d: mov r14, r13
    r14 = v6237;

    // 0x1406f5210: mov r8, r13
    r8 = v6237;

    // 0x1406f5213: xor r8, rdx
    r8 = t125;

    // 0x1406f5216: imul r8, rdx
    r8 = t126;

    // 0x1406f521a: mov rcx, r8
    rcx = v6326;

    // 0x1406f521d: shr rcx, 0x3c
    rcx = t127;

    // 0x1406f5221: mov r10, r8
    r10 = v6326;

    // 0x1406f5224: shr r10, 0x20
    r10 = t128;

    // 0x1406f5228: shr r10, cl
    r10 = t129;

    // 0x1406f522b: xor r10, r8
    r10 = t130;

    // 0x1406f522e: imul r10, rdx
    r10 = t131;

    // 0x1406f5232: xor r10, rax
    r10 = t132;

    // 0x1406f523f: xor rcx, r10
    rcx = t133;

    // 0x1406f5249: mov r10, qword ptr [rbp - 0x20]
    r10 = v3950;

    // 0x1406f5250: lea r13, [r11 + r9]
    r13 = v6080;

    // 0x1406f5254: add r13, r12
    r13 = t134;

    // 0x1406f5261: sub rdx, r13
    rdx = t135;

    // 0x1406f526c: imul rdx, rdi
    rdx = v6409;

    // 0x1406f5270: or rcx, rsi
    rcx = t136;

    // 0x1406f5273: sete r8b
    r8 = t137;

    // 0x1406f5277: and r8b, r10b
    r8 = t138;

    // 0x1406f5284: mov r10, r14
    r10 = v6315;

    // 0x1406f5287: mov rdi, r14
    rdi = v6315;

    // 0x1406f528a: xor r10, rsi
    r10 = t139;

    // 0x1406f528d: imul r10, rsi
    r10 = t140;

    // 0x1406f5291: mov rcx, r10
    rcx = v6463;

    // 0x1406f5294: shr rcx, 0x3c
    rcx = t141;

    // 0x1406f5298: mov r14, r10
    r14 = v6463;

    // 0x1406f529b: shr r14, 0x20
    r14 = t142;

    // 0x1406f529f: shr r14, cl
    r14 = t143;

    // 0x1406f52a2: xor r14, r10
    r14 = t144;

    // 0x1406f52a5: imul r14, rsi
    r14 = t145;

    // 0x1406f52a9: xor r14, rax
    r14 = t146;

    // 0x1406f52b9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5140;

    // 0x1406f52bd: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4510;

    // 0x1406f52c8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4533;

    // 0x1406f52cc: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5155;

    // 0x1406f52dd: sete sil
    rsi = t147;

    // 0x1406f52e1: movzx ecx, r8b
    rcx = t148;

    // 0x1406f52e5: and esi, ecx
    rsi = t149;

    // 0x1406f52e7: mov r15, rsi
    r15 = v6552;

    // 0x1406f52f4: xor rdi, r8
    rdi = t150;

    // 0x1406f52f7: imul rdi, r8
    rdi = t151;

    // 0x1406f52fb: mov rcx, rdi
    rcx = v6570;

    // 0x1406f52fe: shr rcx, 0x3c
    rcx = t152;

    // 0x1406f5302: mov rsi, rdi
    rsi = v6570;

    // 0x1406f5305: shr rsi, 0x20
    rsi = t153;

    // 0x1406f5309: shr rsi, cl
    rsi = t154;

    // 0x1406f530c: xor rsi, rdi
    rsi = t155;

    // 0x1406f530f: imul rsi, r8
    rsi = t156;

    // 0x1406f5313: xor rsi, rax
    rsi = t157;

    // 0x1406f531a: mov rax, rsi
    rax = v6610;

    // 0x1406f531d: sub rax, r12
    rax = t158;

    // 0x1406f5320: sub rax, r11
    rax = t159;

    // 0x1406f5323: sub rax, r9
    rax = v6638;

    // 0x1406f5326: sub rax, rdx
    rax = t160;

    // 0x1406f5333: add rcx, rax
    rcx = t161;

    // 0x1406f5336: add r13, qword ptr [rbp - 0xc8]
    r13 = t162;

    // 0x1406f533d: add r13, rdx
    r13 = t163;

    // 0x1406f534a: add rax, r13
    rax = t164;

    // 0x1406f534d: imul rcx, r15
    rcx = t165;

    // 0x1406f5351: mov r13, r15
    r13 = v6559;

    // 0x1406f5354: add rax, rcx
    rax = t166;

    // 0x1406f535b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2979;

    // 0x1406f535f: lea rax, [rdi + 4]
    rax = t167;

    // 0x1406f536d: and rcx, rax
    rcx = t168;

    // 0x1406f5370: shr rdi, 0x24
    rdi = t169;

    // 0x1406f5378: adc edi, 0
    rdi = t170;

    // 0x1406f5385: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4923;

    // 0x1406f5389: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4708;

    // 0x1406f5394: shl rdi, 0x24
    rdi = t171;

    // 0x1406f5398: or rdi, rcx
    rdi = t172;

    // 0x1406f539b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5583;

    // 0x1406f539f: or rdx, qword ptr [rbp - 0x38]
    rdx = t173;

    // 0x1406f53a3: mov r15, qword ptr [rbp - 0x48]
    r15 = v6417;

    // 0x1406f53a7: mov rax, r15
    rax = v6800;

    // 0x1406f53aa: mov r9, qword ptr [rbp - 0x28]
    r9 = v6067;

    // 0x1406f53b1: or rax, rdx
    rax = t174;

    // 0x1406f53b4: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5674;

    // 0x1406f53bb: mov r12, rcx
    r12 = v6820;

    // 0x1406f53be: or r12, rbx
    r12 = v6822;

    // 0x1406f53c1: or r12, rax
    r12 = t175;

    // 0x1406f53c4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2907;

    // 0x1406f53c8: mov rax, qword ptr [rbp - 0x70]
    rax = v2805;

    // 0x1406f53cc: sub rsi, rax
    rsi = t176;

    // 0x1406f53cf: or r12, r13
    r12 = t177;

    // 0x1406f53d2: imul rsi, r12
    rsi = t178;

    // 0x1406f53d6: add rsi, rax
    rsi = t179;

    // 0x1406f53dd: sub rax, rdi
    rax = t180;

    // 0x1406f53e0: mov rsi, rdx
    rsi = v6793;

    // 0x1406f53e3: or rsi, rcx
    rsi = t181;

    // 0x1406f53e6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2831;

    // 0x1406f53f5: mov r8, r10
    r8 = v6524;

    // 0x1406f53fb: mov rcx, rsi
    rcx = v6890;

    // 0x1406f5402: imul rcx, rax
    rcx = t182;

    // 0x1406f5406: add rdi, rcx
    rdi = t183;

    // 0x1406f5409: sub r8, rdi
    r8 = t184;

    // 0x1406f540c: imul r8, r9
    r8 = v6950;

    // 0x1406f5410: add rcx, r8
    rcx = t185;

    // 0x1406f5413: sub rax, rcx
    rax = t186;

    // 0x1406f5416: mov r9, rax
    r9 = v6970;

    // 0x1406f5425: mov r11, r10
    r11 = v6524;

    // 0x1406f542b: add rdi, r9
    rdi = v6942;

    // 0x1406f542e: sub rax, r9
    rax = v6970;

    // 0x1406f5431: sub r11, rdi
    r11 = t187;

    // 0x1406f5434: sub r11, r8
    r11 = t188;

    // 0x1406f5437: add rdi, r8
    rdi = t189;

    // 0x1406f543a: imul r11, r15
    r11 = v7034;

    // 0x1406f543e: sub rax, r11
    rax = t190;

    // 0x1406f5441: add rdi, r11
    rdi = t191;

    // 0x1406f5448: imul rax, r13
    rax = t192;

    // 0x1406f544c: add rdi, rax
    rdi = t193;

    // 0x1406f544f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2673;

    // 0x1406f5456: mov rax, qword ptr [rbp - 0x20]
    rax = v6704;

    // 0x1406f546e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2818;

    // 0x1406f5475: mov r11, qword ptr [rbp - 0x98]
    r11 = v2953;

    // 0x1406f547c: sub r11, rcx
    r11 = t194;

    // 0x1406f5483: imul r11, r12
    r11 = t195;

    // 0x1406f5487: add r11, rcx
    r11 = t196;

    // 0x1406f548a: sub rcx, rax
    rcx = t197;

    // 0x1406f5497: lea r8, [rcx + rdi]
    r8 = t198;

    // 0x1406f549b: imul r8, rsi
    r8 = t199;

    // 0x1406f549f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3044;

    // 0x1406f54a6: sub rdx, rax
    rdx = t200;

    // 0x1406f54a9: sub rdx, r8
    rdx = t201;

    // 0x1406f54ac: add rdx, rdi
    rdx = t202;

    // 0x1406f54af: mov r9, rdx
    r9 = v7197;

    // 0x1406f54b2: imul r9, qword ptr [rbp - 0x28]
    r9 = v7205;

    // 0x1406f54b7: sub rcx, r8
    rcx = t203;

    // 0x1406f54ba: sub rcx, r9
    rcx = t204;

    // 0x1406f54bd: add rcx, rdi
    rcx = t205;

    // 0x1406f54c0: add r8, rax
    r8 = t206;

    // 0x1406f54c3: sub rdx, r9
    rdx = t207;

    // 0x1406f54c6: add r8, r9
    r8 = t208;

    // 0x1406f54c9: mov rax, rcx
    rax = v7227;

    // 0x1406f54d0: sub rdx, rax
    rdx = v7243;

    // 0x1406f54d3: sub rcx, rax
    rcx = v7227;

    // 0x1406f54d6: add r8, rax
    r8 = v7251;

    // 0x1406f54d9: imul rdx, r15
    rdx = v7265;

    // 0x1406f54dd: sub rcx, rdx
    rcx = t209;

    // 0x1406f54e0: add r8, rdx
    r8 = t210;

    // 0x1406f54ed: add rax, r8
    rax = t211;

    // 0x1406f54f0: imul rcx, r13
    rcx = t212;

    // 0x1406f54f4: add rax, rcx
    rax = t213;

    // 0x1406f54fb: mov rax, qword ptr [rbp - 0x18]
    rax = v6861;

    // 0x1406f5503: mov rax, qword ptr [rbp - 0xb8]
    rax = v3070;

    // 0x1406f550a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2940;

    // 0x1406f5511: sub rdx, rax
    rdx = t214;

    // 0x1406f5514: imul rdx, r12
    rdx = t215;

    // 0x1406f5518: add rdx, rax
    rdx = t216;

    // 0x1406f5526: mov r12, r14
    r12 = v7093;

    // 0x1406f5529: mov rax, r10
    rax = v6524;

    // 0x1406f552c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3057;

    // 0x1406f5530: or rax, rcx
    rax = v7405;

    // 0x1406f5533: lea rsi, [r10 + rcx]
    rsi = v7405;

    // 0x1406f5537: mov r11, rsi
    r11 = v7414;

    // 0x1406f553a: sub r11, rax
    r11 = t217;

    // 0x1406f5547: mov rdi, r10
    rdi = v6524;

    // 0x1406f554d: mov r8, rsi
    r8 = v7414;

    // 0x1406f5550: and r8, rax
    r8 = t218;

    // 0x1406f5553: mov r14, rcx
    r14 = v7405;

    // 0x1406f5556: shr r14, 0x26
    r14 = t219;

    // 0x1406f555a: mov r9, r10
    r9 = v6524;

    // 0x1406f5564: or r13d, r14d
    r13 = t220;

    // 0x1406f556a: adc r9d, r14d
    r9 = t221;

    // 0x1406f556d: and rax, r11
    rax = t222;

    // 0x1406f5573: sbb r9d, r13d
    r9 = t223;

    // 0x1406f5576: shl r9, 0x26
    r9 = t224;

    // 0x1406f557a: or r9, rax
    r9 = t225;

    // 0x1406f5587: mov r13, qword ptr [rbp - 0x40]
    r13 = v2979;

    // 0x1406f558b: sub r13, r9
    r13 = t226;

    // 0x1406f5598: or rax, rbx
    rax = v6140;

    // 0x1406f55a6: mov rdx, r13
    rdx = v7542;

    // 0x1406f55ad: mov r8, r10
    r8 = v6524;

    // 0x1406f55bd: and rsi, rdi
    rsi = t227;

    // 0x1406f55c4: mov rax, rcx
    rax = v7405;

    // 0x1406f55c7: shr rax, 0x25
    rax = t228;

    // 0x1406f55ce: or ecx, eax
    rcx = t229;

    // 0x1406f55d3: adc r10d, eax
    r10 = t230;

    // 0x1406f55d6: and r11, rdi
    r11 = t231;

    // 0x1406f55dc: sbb r10d, ecx
    r10 = t232;

    // 0x1406f55df: shl r10, 0x25
    r10 = t233;

    // 0x1406f55e3: or r10, r11
    r10 = t234;

    // 0x1406f55e6: sub r10, r9
    r10 = t235;

    // 0x1406f55e9: sub r10, rdx
    r10 = v7700;

    // 0x1406f55ec: sub r13, rdx
    r13 = v7542;

    // 0x1406f55ef: lea rax, [rdx + r9]
    rax = v7522;

    // 0x1406f55f3: imul r10, r15
    r10 = v7708;

    // 0x1406f55f7: add rax, r10
    rax = t236;

    // 0x1406f55fa: sub r13, r10
    r13 = t237;

    // 0x1406f55fd: imul r13, qword ptr [rbp - 0x10]
    r13 = t238;

    // 0x1406f5602: add r13, rax
    r13 = t239;

    // 0x1406f5605: mov rdi, r12
    rdi = v7401;

    // 0x1406f5610: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2992;

    // 0x1406f562b: mov r13, qword ptr [rbp - 0x120]
    r13 = v3573;

    // 0x1406f5647: mov r8, qword ptr [rbp - 0x28]
    r8 = v6067;

    // 0x1406f564b: mov rcx, r8
    rcx = v7810;

    // 0x1406f564e: or rcx, rbx
    rcx = v7812;

    // 0x1406f5651: mov rbx, rcx
    rbx = v7814;

    // 0x1406f5658: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3070;

    // 0x1406f565f: sub r10, rsi
    r10 = t240;

    // 0x1406f566c: lea rcx, [r10 + r12]
    rcx = t241;

    // 0x1406f5670: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6890;

    // 0x1406f5674: imul rcx, rdx
    rcx = t242;

    // 0x1406f5678: or rdx, rbx
    rdx = t243;

    // 0x1406f567b: imul rdx, r11
    rdx = t244;

    // 0x1406f567f: mov rbx, r13
    rbx = v7793;

    // 0x1406f5682: sub rbx, rdx
    rbx = t245;

    // 0x1406f5685: add rbx, qword ptr [rbp - 0x100]
    rbx = t246;

    // 0x1406f568c: sub r11, rdx
    r11 = t247;

    // 0x1406f568f: add rdx, qword ptr [rbp - 0x138]
    rdx = t248;

    // 0x1406f5696: imul rbx, r15
    rbx = v7875;

    // 0x1406f569a: sub r11, rbx
    r11 = t249;

    // 0x1406f569d: add rdx, rbx
    rdx = t250;

    // 0x1406f56a0: mov rax, qword ptr [rbp - 0x10]
    rax = v6702;

    // 0x1406f56a4: imul r11, rax
    r11 = t251;

    // 0x1406f56a8: add rdx, r11
    rdx = t252;

    // 0x1406f56ab: mov rbx, rdi
    rbx = v7758;

    // 0x1406f56b5: mov r11, qword ptr [rbp - 0x130]
    r11 = v3920;

    // 0x1406f56bc: or r11, r14
    r11 = v7550;

    // 0x1406f56bf: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3005;

    // 0x1406f56c6: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4495;

    // 0x1406f56cd: sub rdx, rdi
    rdx = v7955;

    // 0x1406f56d0: or r11, rax
    r11 = v7919;

    // 0x1406f56d3: imul r11, rdx
    r11 = t253;

    // 0x1406f56d7: add r11, rdi
    r11 = v7974;

    // 0x1406f56e1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3018;

    // 0x1406f56e8: mov rax, qword ptr [rbp - 0x40]
    rax = v2979;

    // 0x1406f56ec: sub rdx, rax
    rdx = t254;

    // 0x1406f56ef: imul rdx, qword ptr [rbp - 0x60]
    rdx = t255;

    // 0x1406f56f4: add rdx, rax
    rdx = t256;

    // 0x1406f56fe: add rsi, rcx
    rsi = t257;

    // 0x1406f5705: mov rax, r10
    rax = v7836;

    // 0x1406f5708: sub rax, rcx
    rax = t258;

    // 0x1406f570b: mov r14, qword ptr [rbp - 0x58]
    r14 = v6530;

    // 0x1406f570f: sub r14, rsi
    r14 = t259;

    // 0x1406f5712: add r14, r12
    r14 = t260;

    // 0x1406f5715: imul r8, r14
    r8 = v8071;

    // 0x1406f5719: sub rax, r8
    rax = t261;

    // 0x1406f571c: mov r11, r8
    r11 = v8079;

    // 0x1406f571f: add rax, r12
    rax = t262;

    // 0x1406f572c: imul rdx, qword ptr [rbp - 0x38]
    rdx = t263;

    // 0x1406f573b: add rsi, rdx
    rsi = t264;

    // 0x1406f573e: imul rsi, qword ptr [rbp - 0x30]
    rsi = v8109;

    // 0x1406f5743: sub rdx, rsi
    rdx = t265;

    // 0x1406f5750: add rdi, rdx
    rdi = t266;

    // 0x1406f5753: mov r15, qword ptr [rbp - 0x90]
    r15 = v5674;

    // 0x1406f575a: imul rdi, r15
    rdi = t267;

    // 0x1406f575e: sub rdx, rdi
    rdx = t268;

    // 0x1406f576b: add r12, rdx
    r12 = t269;

    // 0x1406f576e: imul r12, qword ptr [rbp - 0x50]
    r12 = v8155;

    // 0x1406f5773: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6140;

    // 0x1406f577e: sub r14, r8
    r14 = t270;

    // 0x1406f5781: sub r14, rcx
    r14 = v8173;

    // 0x1406f5784: mov r13, rcx
    r13 = v8169;

    // 0x1406f5787: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6417;

    // 0x1406f578b: imul r14, rcx
    r14 = v8181;

    // 0x1406f578f: sub rdx, r12
    rdx = t271;

    // 0x1406f579c: add r8, rdx
    r8 = t272;

    // 0x1406f579f: imul r8, rcx
    r8 = v8207;

    // 0x1406f57a3: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6702;

    // 0x1406f57a7: or rcx, rbx
    rcx = t273;

    // 0x1406f57aa: or rcx, qword ptr [rbp - 0x18]
    rcx = v8221;

    // 0x1406f57ae: mov r10, qword ptr [rbp - 0x78]
    r10 = v3057;

    // 0x1406f57b2: sub r10, r9
    r10 = t274;

    // 0x1406f57b5: imul rcx, r10
    rcx = t275;

    // 0x1406f57b9: add rcx, r9
    rcx = t276;

    // 0x1406f57bc: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2673;

    // 0x1406f57ca: add r11, qword ptr [rbp - 0x40]
    r11 = t277;

    // 0x1406f57ce: mov rcx, rax
    rcx = v8093;

    // 0x1406f57d1: sub rcx, r13
    rcx = v8278;

    // 0x1406f57d4: add r11, r13
    r11 = v8270;

    // 0x1406f57d7: sub rcx, r14
    rcx = t278;

    // 0x1406f57da: add r11, r14
    r11 = t279;

    // 0x1406f57e7: add rax, r11
    rax = t280;

    // 0x1406f57ea: imul rcx, rbx
    rcx = t281;

    // 0x1406f57ee: mov r11, rbx
    r11 = v8219;

    // 0x1406f57f1: add rax, rcx
    rax = t282;

    // 0x1406f57fb: mov r13, r9
    r13 = v8257;

    // 0x1406f57fe: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2792;

    // 0x1406f5805: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2966;

    // 0x1406f5819: imul rcx, qword ptr [rbp - 0x30]
    rcx = v8363;

    // 0x1406f582b: imul rax, r15
    rax = t283;

    // 0x1406f582f: add rax, rcx
    rax = t284;

    // 0x1406f583c: sub rcx, rax
    rcx = t285;

    // 0x1406f5849: add r9, rax
    r9 = t286;

    // 0x1406f584c: imul rcx, r11
    rcx = t287;

    // 0x1406f5850: add r9, rcx
    r9 = t288;

    // 0x1406f585a: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5170;

    // 0x1406f5861: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5703;

    // 0x1406f5868: sub rcx, r9
    rcx = t289;

    // 0x1406f5875: add rax, rcx
    rax = t290;

    // 0x1406f5878: imul rax, r15
    rax = t291;

    // 0x1406f587c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6610;

    // 0x1406f5880: sub rcx, r9
    rcx = t292;

    // 0x1406f5883: sub rcx, rax
    rcx = t293;

    // 0x1406f5886: mov r14, rcx
    r14 = v8476;

    // 0x1406f5893: add rcx, r14
    rcx = t294;

    // 0x1406f5896: add r9, r10
    r9 = t295;

    // 0x1406f5899: add r9, rax
    r9 = t296;

    // 0x1406f58a6: add rax, r9
    rax = t297;

    // 0x1406f58a9: imul rcx, r11
    rcx = t298;

    // 0x1406f58ad: add rax, rcx
    rax = t299;

    // 0x1406f58c1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5336;

    // 0x1406f58c5: imul rcx, rax
    rcx = t300;

    // 0x1406f58c9: sub rdx, r8
    rdx = t301;

    // 0x1406f58cc: add rdx, rax
    rdx = t302;

    // 0x1406f58cf: imul rdx, r11
    rdx = t303;

    // 0x1406f58d3: add rcx, rbx
    rcx = t304;

    // 0x1406f58d6: add rcx, rsi
    rcx = t305;

    // 0x1406f58d9: add rcx, rdi
    rcx = t306;

    // 0x1406f58dc: add rcx, r12
    rcx = t307;

    // 0x1406f58df: add rcx, r8
    rcx = t308;

    // 0x1406f58e2: add rcx, rdx
    rcx = t309;

    // 0x1406f58ef: add rax, rcx
    rax = t310;

    // 0x1406f58f2: add rax, qword ptr [rbp - 0x20]
    rax = t311;

    // 0x1406f58f6: mov r12, r13
    r12 = v8347;

    // 0x1406f5900: pop rbp
    rbp = v2057;

    // 0x14041b038: mov rsp, r12
    rsp = v8639;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7085;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7323;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7342;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7371;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7155;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7750;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7925;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7978;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8013;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8249;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8328;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8673;

    // 0x14014ff7b: mov rax, rcx
    rax = v8667;

    // 0x14014ff88: mov r10, rsi
    r10 = v8801;

    // 0x14014ff8b: imul r10, r8
    r10 = t312;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8809;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t313;

    // 0x14014ff96: mov rcx, r10
    rcx = v8809;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t314;

    // 0x14014ff9d: shr rbx, cl
    rbx = t315;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8723;

    // 0x14014ffa3: xor rbx, r10
    rbx = t316;

    // 0x14014ffa6: imul rbx, r8
    rbx = t317;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t318;

    // 0x14014ffad: shl rax, 0x30
    rax = t319;

    // 0x14014ffb1: or rax, r9
    rax = t320;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t321;

    // 0x14014ffc9: neg rcx
    rcx = t322;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t323;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t324;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t325;

    // 0x14014fff8: imul rdx, rbx
    rdx = t326;

    // 0x140150003: sub r9, rdx
    r9 = t327;

    // 0x140150006: mov rdx, rax
    rdx = v8865;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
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
    *(uint8_t*)0x7fff001fee77 = t335;
    *(uint8_t*)0x7fff001fee76 = t336;
    *(uint8_t*)0x7fff001fee75 = t337;
    *(uint8_t*)0x7fff001fee74 = t338;
    *(uint8_t*)0x7fff001fee73 = t339;
    *(uint8_t*)0x7fff001fee72 = t340;
    *(uint8_t*)0x7fff001fee71 = t341;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t342;
    *(uint8_t*)0x7fff001fee96 = t343;
    *(uint8_t*)0x7fff001fee95 = t344;
    *(uint8_t*)0x7fff001fee94 = t345;
    *(uint8_t*)0x7fff001fee93 = t346;
    *(uint8_t*)0x7fff001fee92 = t347;
    *(uint8_t*)0x7fff001fee91 = t348;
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
    *(uint8_t*)0x7fff001feecf = t349;
    *(uint8_t*)0x7fff001feece = t350;
    *(uint8_t*)0x7fff001feecd = t351;
    *(uint8_t*)0x7fff001feecc = t352;
    *(uint8_t*)0x7fff001feecb = t353;
    *(uint8_t*)0x7fff001feeca = t354;
    *(uint8_t*)0x7fff001feec9 = t355;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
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
    *(uint8_t*)0x7fff001fef2f = t363;
    *(uint8_t*)0x7fff001fef2e = t364;
    *(uint8_t*)0x7fff001fef2d = t365;
    *(uint8_t*)0x7fff001fef2c = t366;
    *(uint8_t*)0x7fff001fef2b = t367;
    *(uint8_t*)0x7fff001fef2a = t368;
    *(uint8_t*)0x7fff001fef29 = t369;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t370;
    *(uint8_t*)0x7fff001fef3e = t371;
    *(uint8_t*)0x7fff001fef3d = t372;
    *(uint8_t*)0x7fff001fef3c = t373;
    *(uint8_t*)0x7fff001fef3b = t374;
    *(uint8_t*)0x7fff001fef3a = t375;
    *(uint8_t*)0x7fff001fef39 = t376;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t377;
    *(uint8_t*)0x7fff001fef46 = t378;
    *(uint8_t*)0x7fff001fef45 = t379;
    *(uint8_t*)0x7fff001fef44 = t380;
    *(uint8_t*)0x7fff001fef43 = t381;
    *(uint8_t*)0x7fff001fef42 = t382;
    *(uint8_t*)0x7fff001fef41 = t383;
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
    *(uint8_t*)0x7fff001fef67 = t384;
    *(uint8_t*)0x7fff001fef66 = t385;
    *(uint8_t*)0x7fff001fef65 = t386;
    *(uint8_t*)0x7fff001fef64 = t387;
    *(uint8_t*)0x7fff001fef63 = t388;
    *(uint8_t*)0x7fff001fef62 = t389;
    *(uint8_t*)0x7fff001fef61 = t390;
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
    *(uint8_t*)0x7fff001fef97 = t391;
    *(uint8_t*)0x7fff001fef96 = t392;
    *(uint8_t*)0x7fff001fef95 = t393;
    *(uint8_t*)0x7fff001fef94 = t394;
    *(uint8_t*)0x7fff001fef93 = t395;
    *(uint8_t*)0x7fff001fef92 = t396;
    *(uint8_t*)0x7fff001fef91 = t397;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t398;
    *(uint8_t*)0x7fff001fef9e = t399;
    *(uint8_t*)0x7fff001fef9d = t400;
    *(uint8_t*)0x7fff001fef9c = t401;
    *(uint8_t*)0x7fff001fef9b = t402;
    *(uint8_t*)0x7fff001fef9a = t403;
    *(uint8_t*)0x7fff001fef99 = t404;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t405;
    *(uint8_t*)0x7fff001fefb6 = t406;
    *(uint8_t*)0x7fff001fefb5 = t407;
    *(uint8_t*)0x7fff001fefb4 = t408;
    *(uint8_t*)0x7fff001fefb3 = t409;
    *(uint8_t*)0x7fff001fefb2 = t410;
    *(uint8_t*)0x7fff001fefb1 = t411;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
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

    // 0x14040fcd0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b36e68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b36e79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406f4616: push rbp
    *(uint8_t*)0x7fff001fee37 = t384;
    *(uint8_t*)0x7fff001fee36 = t385;
    *(uint8_t*)0x7fff001fee35 = t386;
    *(uint8_t*)0x7fff001fee34 = t387;
    *(uint8_t*)0x7fff001fee33 = t388;
    *(uint8_t*)0x7fff001fee32 = t389;
    *(uint8_t*)0x7fff001fee31 = t390;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406f4625: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xb3;
    *(uint8_t*)0x7fff001fed6e = 0xd8;
    *(uint8_t*)0x7fff001fed6d = 0xb6;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x1;
    *(uint8_t*)0x7fff001fed6a = 0x86;
    *(uint8_t*)0x7fff001fed69 = 0x46;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1406f4631: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t412;
    *(uint8_t*)0x7fff001fedc6 = t413;
    *(uint8_t*)0x7fff001fedc5 = t414;
    *(uint8_t*)0x7fff001fedc4 = t415;
    *(uint8_t*)0x7fff001fedc3 = t416;
    *(uint8_t*)0x7fff001fedc2 = t417;
    *(uint8_t*)0x7fff001fedc1 = t418;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1406f463a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t419;
    *(uint8_t*)0x7fff001fed96 = t420;
    *(uint8_t*)0x7fff001fed95 = t421;
    *(uint8_t*)0x7fff001fed94 = t422;
    *(uint8_t*)0x7fff001fed93 = t423;
    *(uint8_t*)0x7fff001fed92 = t424;
    *(uint8_t*)0x7fff001fed91 = t425;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x1406f4660: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x92ce5c03ba9d2901;

    // 0x1406f4674: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x92ce5c03ba9d2902;

    // 0x1406f46a5: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2907;

    // 0x1406f46b8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t426;
    *(uint8_t*)0x7fff001fed0e = t427;
    *(uint8_t*)0x7fff001fed0d = t428;
    *(uint8_t*)0x7fff001fed0c = t429;
    *(uint8_t*)0x7fff001fed0b = t430;
    *(uint8_t*)0x7fff001fed0a = t431;
    *(uint8_t*)0x7fff001fed09 = t432;
    *(uint64_t*)0x7fff001fed08 = v2940;

    // 0x1406f46c7: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t433;
    *(uint8_t*)0x7fff001fed9e = t434;
    *(uint8_t*)0x7fff001fed9d = t435;
    *(uint8_t*)0x7fff001fed9c = t436;
    *(uint8_t*)0x7fff001fed9b = t437;
    *(uint8_t*)0x7fff001fed9a = t438;
    *(uint8_t*)0x7fff001fed99 = t439;
    *(uint64_t*)0x7fff001fed98 = v2953;

    // 0x1406f46d6: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2966;

    // 0x1406f46e2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t440;
    *(uint8_t*)0x7fff001fedf6 = t441;
    *(uint8_t*)0x7fff001fedf5 = t442;
    *(uint8_t*)0x7fff001fedf4 = t443;
    *(uint8_t*)0x7fff001fedf3 = t444;
    *(uint8_t*)0x7fff001fedf2 = t445;
    *(uint8_t*)0x7fff001fedf1 = t446;
    *(uint64_t*)0x7fff001fedf0 = v2979;

    // 0x1406f46ee: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2992;

    // 0x1406f46fd: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t447;
    *(uint8_t*)0x7fff001fecf6 = t448;
    *(uint8_t*)0x7fff001fecf5 = t449;
    *(uint8_t*)0x7fff001fecf4 = t450;
    *(uint8_t*)0x7fff001fecf3 = t451;
    *(uint8_t*)0x7fff001fecf2 = t452;
    *(uint8_t*)0x7fff001fecf1 = t453;
    *(uint64_t*)0x7fff001fecf0 = v3005;

    // 0x1406f470c: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t454;
    *(uint8_t*)0x7fff001fed76 = t455;
    *(uint8_t*)0x7fff001fed75 = t456;
    *(uint8_t*)0x7fff001fed74 = t457;
    *(uint8_t*)0x7fff001fed73 = t458;
    *(uint8_t*)0x7fff001fed72 = t459;
    *(uint8_t*)0x7fff001fed71 = t460;
    *(uint64_t*)0x7fff001fed70 = v3018;

    // 0x1406f471b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t461;
    *(uint8_t*)0x7fff001fee06 = t462;
    *(uint8_t*)0x7fff001fee05 = t463;
    *(uint8_t*)0x7fff001fee04 = t464;
    *(uint8_t*)0x7fff001fee03 = t465;
    *(uint8_t*)0x7fff001fee02 = t466;
    *(uint8_t*)0x7fff001fee01 = t467;
    *(uint64_t*)0x7fff001fee00 = v3031;

    // 0x1406f4727: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t468;
    *(uint8_t*)0x7fff001fed26 = t469;
    *(uint8_t*)0x7fff001fed25 = t470;
    *(uint8_t*)0x7fff001fed24 = t471;
    *(uint8_t*)0x7fff001fed23 = t472;
    *(uint8_t*)0x7fff001fed22 = t473;
    *(uint8_t*)0x7fff001fed21 = t474;
    *(uint64_t*)0x7fff001fed20 = v3044;

    // 0x1406f4736: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t475;
    *(uint8_t*)0x7fff001fedbe = t476;
    *(uint8_t*)0x7fff001fedbd = t477;
    *(uint8_t*)0x7fff001fedbc = t478;
    *(uint8_t*)0x7fff001fedbb = t479;
    *(uint8_t*)0x7fff001fedba = t480;
    *(uint8_t*)0x7fff001fedb9 = t481;
    *(uint64_t*)0x7fff001fedb8 = v3057;

    // 0x1406f4742: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t482;
    *(uint8_t*)0x7fff001fed7e = t483;
    *(uint8_t*)0x7fff001fed7d = t484;
    *(uint8_t*)0x7fff001fed7c = t485;
    *(uint8_t*)0x7fff001fed7b = t486;
    *(uint8_t*)0x7fff001fed7a = t487;
    *(uint8_t*)0x7fff001fed79 = t488;
    *(uint64_t*)0x7fff001fed78 = v3070;

    // 0x1406f4753: mov qword ptr [rax + rdi], r9
    *(uint8_t*)0x7fff001fed67 = t454;
    *(uint8_t*)0x7fff001fed66 = t455;
    *(uint8_t*)0x7fff001fed65 = t456;
    *(uint8_t*)0x7fff001fed64 = t457;
    *(uint8_t*)0x7fff001fed63 = t458;
    *(uint8_t*)0x7fff001fed62 = t459;
    *(uint8_t*)0x7fff001fed61 = t460;
    *(uint64_t*)0x7fff001fed60 = v3018;

    // 0x1406f478b: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fed67 = t426;
    *(uint8_t*)0x7fff001fed66 = t427;
    *(uint8_t*)0x7fff001fed65 = t428;
    *(uint8_t*)0x7fff001fed64 = t429;
    *(uint8_t*)0x7fff001fed63 = t430;
    *(uint8_t*)0x7fff001fed62 = t431;
    *(uint8_t*)0x7fff001fed61 = t432;
    *(uint64_t*)0x7fff001fed60 = v2940;

    // 0x1406f47c3: mov qword ptr [rdi + rax], r11
    *(uint8_t*)0x7fff001fed67 = t447;
    *(uint8_t*)0x7fff001fed66 = t448;
    *(uint8_t*)0x7fff001fed65 = t449;
    *(uint8_t*)0x7fff001fed64 = t450;
    *(uint8_t*)0x7fff001fed63 = t451;
    *(uint8_t*)0x7fff001fed62 = t452;
    *(uint8_t*)0x7fff001fed61 = t453;
    *(uint64_t*)0x7fff001fed60 = v3005;

    // 0x1406f47fb: mov qword ptr [rdi + rax], r14
    *(uint64_t*)0x7fff001fed60 = v2907;

    // 0x1406f4833: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001fed67 = t433;
    *(uint8_t*)0x7fff001fed66 = t434;
    *(uint8_t*)0x7fff001fed65 = t435;
    *(uint8_t*)0x7fff001fed64 = t436;
    *(uint8_t*)0x7fff001fed63 = t437;
    *(uint8_t*)0x7fff001fed62 = t438;
    *(uint8_t*)0x7fff001fed61 = t439;
    *(uint64_t*)0x7fff001fed60 = v2953;

    // 0x1406f486b: mov qword ptr [rdi + rax], r8
    *(uint8_t*)0x7fff001fed67 = t475;
    *(uint8_t*)0x7fff001fed66 = t476;
    *(uint8_t*)0x7fff001fed65 = t477;
    *(uint8_t*)0x7fff001fed64 = t478;
    *(uint8_t*)0x7fff001fed63 = t479;
    *(uint8_t*)0x7fff001fed62 = t480;
    *(uint8_t*)0x7fff001fed61 = t481;
    *(uint64_t*)0x7fff001fed60 = v3057;

    // 0x1406f48a7: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fed67 = t489;
    *(uint8_t*)0x7fff001fed66 = t490;
    *(uint8_t*)0x7fff001fed65 = t491;
    *(uint8_t*)0x7fff001fed64 = t492;
    *(uint8_t*)0x7fff001fed63 = t493;
    *(uint8_t*)0x7fff001fed62 = t494;
    *(uint8_t*)0x7fff001fed61 = t495;
    *(uint64_t*)0x7fff001fed60 = v3457;

    // 0x1406f48d2: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2875;

    // 0x1406f48e3: mov qword ptr [rsi + rax], r13
    *(uint8_t*)0x7fff001fed67 = t468;
    *(uint8_t*)0x7fff001fed66 = t469;
    *(uint8_t*)0x7fff001fed65 = t470;
    *(uint8_t*)0x7fff001fed64 = t471;
    *(uint8_t*)0x7fff001fed63 = t472;
    *(uint8_t*)0x7fff001fed62 = t473;
    *(uint8_t*)0x7fff001fed61 = t474;
    *(uint64_t*)0x7fff001fed60 = v3044;

    // 0x1406f491b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x77;
    *(uint8_t*)0x7fff001fed16 = 0xc4;
    *(uint8_t*)0x7fff001fed15 = 0xe2;
    *(uint8_t*)0x7fff001fed14 = 0x77;
    *(uint8_t*)0x7fff001fed13 = 0x50;
    *(uint8_t*)0x7fff001fed12 = 0x1a;
    *(uint8_t*)0x7fff001fed11 = 0x4f;
    *(uint64_t*)0x7fff001fed10 = v3573;

    // 0x1406f4925: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xb0;
    *(uint8_t*)0x7fff001fed1e = 0x5c;
    *(uint8_t*)0x7fff001fed1d = 0x32;
    *(uint8_t*)0x7fff001fed1c = 0x61;
    *(uint8_t*)0x7fff001fed1b = 0xf8;
    *(uint8_t*)0x7fff001fed1a = 0xb4;
    *(uint8_t*)0x7fff001fed19 = 0x6a;
    *(uint64_t*)0x7fff001fed18 = v3592;

    // 0x1406f492f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2873;

    // 0x1406f4944: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed60 = v3554;

    // 0x1406f494b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x88;
    *(uint8_t*)0x7fff001fecfe = 0x3b;
    *(uint8_t*)0x7fff001fecfd = 0x9d;
    *(uint8_t*)0x7fff001fecfc = 0x87;
    *(uint8_t*)0x7fff001fecfb = 0xb0;
    *(uint8_t*)0x7fff001fecfa = 0x5;
    *(uint8_t*)0x7fff001fecf9 = 0xa0;
    *(uint64_t*)0x7fff001fecf8 = v3636;

    // 0x1406f4994: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001fed67 = 0x88;
    *(uint8_t*)0x7fff001fed66 = 0x3b;
    *(uint8_t*)0x7fff001fed65 = 0x9d;
    *(uint8_t*)0x7fff001fed64 = 0x87;
    *(uint64_t*)0x7fff001fed60 = v3655;

    // 0x1406f49af: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x19f618a75c3b9e8d;

    // 0x1406f49b2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1406f49c2: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x19f618a75c3b9e8e;

    // 0x1406f49c8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3785;

    // 0x1406f4a2e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa96b49284cc8a5b;

    // 0x1406f4a34: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3920;

    // 0x1406f4a47: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa96b49284cc8a5c;

    // 0x1406f4a4d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3950;

    // 0x1406f4a6d: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1406f4b14: cmp r14, r15
    *(bytes<0>*)<sym> = v4029;

    // 0x1406f4b1a: cmp rdi, r15
    *(bytes<0>*)<sym> = v4060;

    // 0x1406f4b2a: mov dword ptr [rcx + r8], edx
    *(uint8_t*)0x7fff001fed63 = 0x6c;
    *(uint8_t*)0x7fff001fed62 = 0xf3;
    *(uint8_t*)0x7fff001fed61 = 0x2d;
    *(uint32_t*)0x7fff001fed60 = 0x6cf32d88;

    // 0x1406f4b4c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406f4b55: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406f4b69: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x93;
    *(uint8_t*)0x7fff001fed36 = 0x8f;
    *(uint8_t*)0x7fff001fed35 = 0xf5;
    *(uint8_t*)0x7fff001fed34 = 0x1f;
    *(uint8_t*)0x7fff001fed33 = 0x43;
    *(uint8_t*)0x7fff001fed32 = 0xae;
    *(uint8_t*)0x7fff001fed31 = 0xeb;
    *(uint64_t*)0x7fff001fed30 = v4322;

    // 0x1406f4bc9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4416;

    // 0x1406f4c0c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4495;

    // 0x1406f4c19: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x11;
    *(uint8_t*)0x7fff001fed4e = 0x7;
    *(uint8_t*)0x7fff001fed4d = 0xcc;
    *(uint8_t*)0x7fff001fed4c = 0x4f;
    *(uint8_t*)0x7fff001fed4b = 0x79;
    *(uint8_t*)0x7fff001fed4a = 0xcd;
    *(uint8_t*)0x7fff001fed49 = 0x52;
    *(uint64_t*)0x7fff001fed48 = v4510;

    // 0x1406f4c27: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4533;

    // 0x1406f4cc2: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xfa;
    *(uint8_t*)0x7fff001fed56 = 0xae;
    *(uint8_t*)0x7fff001fed55 = 0x1f;
    *(uint8_t*)0x7fff001fed54 = 0xce;
    *(uint8_t*)0x7fff001fed53 = 0x45;
    *(uint8_t*)0x7fff001fed52 = 0x96;
    *(uint8_t*)0x7fff001fed51 = 0xd;
    *(uint64_t*)0x7fff001fed50 = v4708;

    // 0x1406f4d87: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4923;

    // 0x1406f4e3e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5140;

    // 0x1406f4e46: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v5155;

    // 0x1406f4e4d: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t496;
    *(uint8_t*)0x7fff001fed3e = t497;
    *(uint8_t*)0x7fff001fed3d = t498;
    *(uint8_t*)0x7fff001fed3c = t499;
    *(uint8_t*)0x7fff001fed3b = t500;
    *(uint8_t*)0x7fff001fed3a = t501;
    *(uint8_t*)0x7fff001fed39 = t502;
    *(uint64_t*)0x7fff001fed38 = v5170;

    // 0x1406f4ea5: cmp r9, rax
    *(bytes<0>*)<sym> = t503;

    // 0x1406f4eda: and r10d, esi
    *(bytes<0>*)<sym> = t504;

    // 0x1406f4edd: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v5336;

    // 0x1406f4faf: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5583;

    // 0x1406f4ff6: and r14d, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x1406f4ff9: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t513;
    *(uint8_t*)0x7fff001feda6 = t514;
    *(uint8_t*)0x7fff001feda5 = t515;
    *(uint8_t*)0x7fff001feda4 = t516;
    *(uint8_t*)0x7fff001feda3 = t517;
    *(uint8_t*)0x7fff001feda2 = t518;
    *(uint8_t*)0x7fff001feda1 = t519;
    *(uint64_t*)0x7fff001feda0 = v5674;

    // 0x1406f500a: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t520;
    *(uint8_t*)0x7fff001fed46 = t521;
    *(uint8_t*)0x7fff001fed45 = t522;
    *(uint8_t*)0x7fff001fed44 = t523;
    *(uint8_t*)0x7fff001fed43 = t524;
    *(uint8_t*)0x7fff001fed42 = t525;
    *(uint8_t*)0x7fff001fed41 = t526;
    *(uint64_t*)0x7fff001fed40 = v5703;

    // 0x1406f511b: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xf4;

    // 0x1406f5124: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0xf9;
    *(uint8_t*)0x7fff001fedae = 0xda;
    *(uint8_t*)0x7fff001fedad = 0xf7;
    *(uint8_t*)0x7fff001fedac = 0x2;
    *(uint8_t*)0x7fff001fedab = 0x16;
    *(uint8_t*)0x7fff001fedaa = 0x24;
    *(uint8_t*)0x7fff001feda9 = 0xce;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x1406f513f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6067;

    // 0x1406f5268: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6417;

    // 0x1406f52b6: cmp r14, rcx
    *(bytes<0>*)<sym> = t527;

    // 0x1406f52d4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6530;

    // 0x1406f52e1: movzx ecx, r8b
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x1406f52e5: and esi, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x1406f5316: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t531;
    *(uint8_t*)0x7fff001fedce = t532;
    *(uint8_t*)0x7fff001fedcd = t533;
    *(uint8_t*)0x7fff001fedcc = t534;
    *(uint8_t*)0x7fff001fedcb = t535;
    *(uint8_t*)0x7fff001fedca = t536;
    *(uint8_t*)0x7fff001fedc9 = t537;
    *(uint64_t*)0x7fff001fedc8 = v6610;

    // 0x1406f5357: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t538;
    *(uint8_t*)0x7fff001fee16 = t539;
    *(uint8_t*)0x7fff001fee15 = t540;
    *(uint8_t*)0x7fff001fee14 = t541;
    *(uint8_t*)0x7fff001fee13 = t542;
    *(uint8_t*)0x7fff001fee12 = t543;
    *(uint8_t*)0x7fff001fee11 = t544;
    *(uint64_t*)0x7fff001fee10 = v6704;

    // 0x1406f5374: cmp rcx, 4
    *(bytes<0>*)<sym> = t545;

    // 0x1406f5378: adc edi, 0
    *(bytes<0>*)<sym> = t546;

    // 0x1406f5390: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6762;

    // 0x1406f53d9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t547;
    *(uint8_t*)0x7fff001fee1e = t548;
    *(uint8_t*)0x7fff001fee1d = t549;
    *(uint8_t*)0x7fff001fee1c = t550;
    *(uint8_t*)0x7fff001fee1b = t551;
    *(uint8_t*)0x7fff001fee1a = t552;
    *(uint8_t*)0x7fff001fee19 = t553;
    *(uint64_t*)0x7fff001fee18 = v6861;

    // 0x1406f53fe: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t554;
    *(uint8_t*)0x7fff001fedc6 = t555;
    *(uint8_t*)0x7fff001fedc5 = t556;
    *(uint8_t*)0x7fff001fedc4 = t557;
    *(uint8_t*)0x7fff001fedc3 = t558;
    *(uint8_t*)0x7fff001fedc2 = t559;
    *(uint8_t*)0x7fff001fedc1 = t560;
    *(uint64_t*)0x7fff001fedc0 = v6890;

    // 0x1406f5444: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t561;
    *(uint8_t*)0x7fff001fee26 = t562;
    *(uint8_t*)0x7fff001fee25 = t563;
    *(uint8_t*)0x7fff001fee24 = t564;
    *(uint8_t*)0x7fff001fee23 = t565;
    *(uint8_t*)0x7fff001fee22 = t566;
    *(uint8_t*)0x7fff001fee21 = t567;
    *(uint64_t*)0x7fff001fee20 = v6702;

    // 0x1406f545a: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t568;
    *(uint8_t*)0x7fff001fee46 = t569;
    *(uint8_t*)0x7fff001fee45 = t570;
    *(uint8_t*)0x7fff001fee44 = t571;
    *(uint8_t*)0x7fff001fee43 = t572;
    *(uint8_t*)0x7fff001fee42 = t573;
    *(uint8_t*)0x7fff001fee41 = t574;
    *(uint64_t*)0x7fff001fee40 = v7095;

    // 0x1406f545d: mov qword ptr [r14 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t575;
    *(uint8_t*)0x7fff001fee4e = t576;
    *(uint8_t*)0x7fff001fee4d = t577;
    *(uint8_t*)0x7fff001fee4c = t578;
    *(uint8_t*)0x7fff001fee4b = t579;
    *(uint8_t*)0x7fff001fee4a = t580;
    *(uint8_t*)0x7fff001fee49 = t581;
    *(uint64_t*)0x7fff001fee48 = v7085;

    // 0x1406f547f: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t582;
    *(uint8_t*)0x7fff001fedd6 = t583;
    *(uint8_t*)0x7fff001fedd5 = t584;
    *(uint8_t*)0x7fff001fedd4 = t585;
    *(uint8_t*)0x7fff001fedd3 = t586;
    *(uint8_t*)0x7fff001fedd2 = t587;
    *(uint8_t*)0x7fff001fedd1 = t588;
    *(uint64_t*)0x7fff001fedd0 = v6850;

    // 0x1406f54f7: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t589;
    *(uint8_t*)0x7fff001fee76 = t590;
    *(uint8_t*)0x7fff001fee75 = t591;
    *(uint8_t*)0x7fff001fee74 = t592;
    *(uint8_t*)0x7fff001fee73 = t593;
    *(uint8_t*)0x7fff001fee72 = t594;
    *(uint8_t*)0x7fff001fee71 = t595;
    *(uint64_t*)0x7fff001fee70 = v7323;

    // 0x1406f54ff: mov qword ptr [r14 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t596;
    *(uint8_t*)0x7fff001fee8e = t597;
    *(uint8_t*)0x7fff001fee8d = t598;
    *(uint8_t*)0x7fff001fee8c = t599;
    *(uint8_t*)0x7fff001fee8b = t600;
    *(uint8_t*)0x7fff001fee8a = t601;
    *(uint8_t*)0x7fff001fee89 = t602;
    *(uint64_t*)0x7fff001fee88 = v7342;

    // 0x1406f551b: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t603;
    *(uint8_t*)0x7fff001fee96 = t604;
    *(uint8_t*)0x7fff001fee95 = t605;
    *(uint8_t*)0x7fff001fee94 = t606;
    *(uint8_t*)0x7fff001fee93 = t607;
    *(uint8_t*)0x7fff001fee92 = t608;
    *(uint8_t*)0x7fff001fee91 = t609;
    *(uint64_t*)0x7fff001fee90 = v7371;

    // 0x1406f551f: mov qword ptr [r14 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t610;
    *(uint8_t*)0x7fff001feece = t611;
    *(uint8_t*)0x7fff001feecd = t612;
    *(uint8_t*)0x7fff001feecc = t613;
    *(uint8_t*)0x7fff001feecb = t614;
    *(uint8_t*)0x7fff001feeca = t615;
    *(uint8_t*)0x7fff001feec9 = t616;
    *(uint64_t*)0x7fff001feec8 = v7155;

    // 0x1406f5564: or r13d, r14d
    *(bytes<0>*)<sym> = t617;

    // 0x1406f5567: cmp r8, rdi
    *(bytes<0>*)<sym> = v7439;

    // 0x1406f556a: adc r9d, r14d
    *(bytes<0>*)<sym> = t618;

    // 0x1406f5570: cmp r8, rax
    *(bytes<0>*)<sym> = t619;

    // 0x1406f5573: sbb r9d, r13d
    *(bytes<0>*)<sym> = t620;

    // 0x1406f559b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7566;

    // 0x1406f559f: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6140;

    // 0x1406f55ce: or ecx, eax
    *(bytes<0>*)<sym> = t621;

    // 0x1406f55d0: cmp rsi, r8
    *(bytes<0>*)<sym> = v7612;

    // 0x1406f55d3: adc r10d, eax
    *(bytes<0>*)<sym> = t622;

    // 0x1406f55d9: cmp rsi, r11
    *(bytes<0>*)<sym> = t623;

    // 0x1406f55dc: sbb r10d, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x1406f5608: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t625;
    *(uint8_t*)0x7fff001fef2e = t626;
    *(uint8_t*)0x7fff001fef2d = t627;
    *(uint8_t*)0x7fff001fef2c = t628;
    *(uint8_t*)0x7fff001fef2b = t629;
    *(uint8_t*)0x7fff001fef2a = t630;
    *(uint8_t*)0x7fff001fef29 = t631;
    *(uint64_t*)0x7fff001fef28 = v7750;

    // 0x1406f5654: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7814;

    // 0x1406f56ae: mov qword ptr [rdi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t632;
    *(uint8_t*)0x7fff001fef36 = t633;
    *(uint8_t*)0x7fff001fef35 = t634;
    *(uint8_t*)0x7fff001fef34 = t635;
    *(uint8_t*)0x7fff001fef33 = t636;
    *(uint8_t*)0x7fff001fef32 = t637;
    *(uint8_t*)0x7fff001fef31 = t638;
    *(uint64_t*)0x7fff001fef30 = v7925;

    // 0x1406f56da: mov qword ptr [rbx + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t639;
    *(uint8_t*)0x7fff001fef3e = t640;
    *(uint8_t*)0x7fff001fef3d = t641;
    *(uint8_t*)0x7fff001fef3c = t642;
    *(uint8_t*)0x7fff001fef3b = t643;
    *(uint8_t*)0x7fff001fef3a = t644;
    *(uint8_t*)0x7fff001fef39 = t645;
    *(uint64_t*)0x7fff001fef38 = v7978;

    // 0x1406f56f7: mov qword ptr [rbx + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t646;
    *(uint8_t*)0x7fff001fef46 = t647;
    *(uint8_t*)0x7fff001fef45 = t648;
    *(uint8_t*)0x7fff001fef44 = t649;
    *(uint8_t*)0x7fff001fef43 = t650;
    *(uint8_t*)0x7fff001fef42 = t651;
    *(uint8_t*)0x7fff001fef41 = t652;
    *(uint64_t*)0x7fff001fef40 = v8013;

    // 0x1406f5701: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t653;
    *(uint8_t*)0x7fff001fedf6 = t654;
    *(uint8_t*)0x7fff001fedf5 = t655;
    *(uint8_t*)0x7fff001fedf4 = t656;
    *(uint8_t*)0x7fff001fedf3 = t657;
    *(uint8_t*)0x7fff001fedf2 = t658;
    *(uint8_t*)0x7fff001fedf1 = t659;
    *(uint64_t*)0x7fff001fedf0 = v8032;

    // 0x1406f57c3: mov qword ptr [r9 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t660;
    *(uint8_t*)0x7fff001fef9e = t661;
    *(uint8_t*)0x7fff001fef9d = t662;
    *(uint8_t*)0x7fff001fef9c = t663;
    *(uint8_t*)0x7fff001fef9b = t664;
    *(uint8_t*)0x7fff001fef9a = t665;
    *(uint8_t*)0x7fff001fef99 = t666;
    *(uint64_t*)0x7fff001fef98 = v8249;

    // 0x1406f57f4: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t667;
    *(uint8_t*)0x7fff001fefb6 = t668;
    *(uint8_t*)0x7fff001fefb5 = t669;
    *(uint8_t*)0x7fff001fefb4 = t670;
    *(uint8_t*)0x7fff001fefb3 = t671;
    *(uint8_t*)0x7fff001fefb2 = t672;
    *(uint8_t*)0x7fff001fefb1 = t673;
    *(uint64_t*)0x7fff001fefb0 = v8328;

    // 0x1406f5853: mov qword ptr [r13 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t674;
    *(uint8_t*)0x7fff001fefde = t675;
    *(uint8_t*)0x7fff001fefdd = t676;
    *(uint8_t*)0x7fff001fefdc = t677;
    *(uint8_t*)0x7fff001fefdb = t678;
    *(uint8_t*)0x7fff001fefda = t679;
    *(uint8_t*)0x7fff001fefd9 = t680;
    *(uint64_t*)0x7fff001fefd8 = v8421;

    // 0x1406f58b0: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t681;
    *(uint8_t*)0x7fff001fefe6 = t682;
    *(uint8_t*)0x7fff001fefe5 = t683;
    *(uint8_t*)0x7fff001fefe4 = t684;
    *(uint8_t*)0x7fff001fefe3 = t685;
    *(uint8_t*)0x7fff001fefe2 = t686;
    *(uint8_t*)0x7fff001fefe1 = t687;
    *(uint64_t*)0x7fff001fefe0 = v8526;

    // 0x14041b03b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x14041b040;

    // 0x14041b048: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xb0;
    *(uint64_t*)0x7fff001feff8 = 0x14041b04c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t688;
    *(uint8_t*)0x7fff001feff6 = t689;
    *(uint8_t*)0x7fff001feff5 = t690;
    *(uint8_t*)0x7fff001feff4 = t691;
    *(uint8_t*)0x7fff001feff3 = t692;
    *(uint8_t*)0x7fff001feff2 = t693;
    *(uint8_t*)0x7fff001feff1 = t694;
    *(uint64_t*)0x7fff001feff0 = v8679;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t695;
    *(uint8_t*)0x7fff001fefee = t696;
    *(uint8_t*)0x7fff001fefed = t697;
    *(uint8_t*)0x7fff001fefec = t698;
    *(uint8_t*)0x7fff001fefeb = t699;
    *(uint8_t*)0x7fff001fefea = t700;
    *(uint8_t*)0x7fff001fefe9 = t701;
    *(uint64_t*)0x7fff001fefe8 = v8687;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t702;
    *(uint8_t*)0x7fff001fefe6 = t703;
    *(uint8_t*)0x7fff001fefe5 = t704;
    *(uint8_t*)0x7fff001fefe4 = t705;
    *(uint8_t*)0x7fff001fefe3 = t706;
    *(uint8_t*)0x7fff001fefe2 = t707;
    *(uint8_t*)0x7fff001fefe1 = t708;
    *(uint64_t*)0x7fff001fefe0 = v8719;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t709;
    *(uint8_t*)0x7fff001fefde = t710;
    *(uint8_t*)0x7fff001fefdd = t711;
    *(uint8_t*)0x7fff001fefdc = t712;
    *(uint8_t*)0x7fff001fefdb = t713;
    *(uint8_t*)0x7fff001fefda = t714;
    *(uint8_t*)0x7fff001fefd9 = t715;
    *(uint64_t*)0x7fff001fefd8 = v8717;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;
```
