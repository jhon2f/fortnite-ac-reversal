# Devirtualized pseudocode — chain driver_1403da463

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403da463` |
| seed | `0x3b89c7e8ef7cd53d` |
| insns_emulated | `3423` |
| expected_insns | `951` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2589c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 933 |
| raw mem_writes | 5954 |
| stmts after lifting | 2225 |
| constant-only writes before fold | 1212 |
| constant-only writes after fold  | 1212 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 624 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.90 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2589e
```

## CSE common sub-expressions

```
    t1 = (v2872 * v2805)
    t2 = (v2930 * v2805)
    t3 = (v2932 + v2782)
    t4 = (v2936 + 0xfffffffffffffeb8)
    t5 = (v2944 - v2893)
    t6 = (v2960 + v2952)
    t7 = (v2893 + v2878)
    t8 = (v2976 + v2972)
    t9 = (v4496 ^ v4492)
   t10 = (v4498 * v4492)
   t11 = (v4509 >> 0x3c)
   t12 = (v4518 >> 0x20)
   t13 = (v4520 >> (zext<64>(extract<7:0>(v4511)) & 0x3f))
   t14 = (v4527 ^ v4505)
   t15 = (v4543 ^ v4541)
   t16 = (v4545 * v4541)
   t17 = (v4556 >> 0x3c)
   t18 = (v4565 >> 0x20)
   t19 = (v4567 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
   t20 = (v4534 * v4492)
   t21 = (v4574 ^ v4552)
   t22 = (v4585 * v4541)
   t23 = (v4581 ^ v4592)
   t24 = (v4605 ^ v4603)
   t25 = (v4607 * v4603)
   t26 = (v4618 >> 0x3c)
   t27 = (v4627 >> 0x20)
   t28 = (v4629 >> (zext<64>(extract<7:0>(v4620)) & 0x3f))
   t29 = (v4643 ^ v4596)
   t30 = (v4636 ^ v4614)
   t31 = (v4652 * v4603)
   t32 = (v4659 ^ v4592)
   t33 = (v4670 ^ v4663)
   t34 = (v4672 | v4645)
   t35 = concat(extract<63:8>(v4614), ((v4720 == 1) ? 0x1 : 0x0))
   t36 = (v4726 ^ v4724)
   t37 = (v4728 * v4724)
   t38 = (v4739 >> 0x3c)
   t39 = (v4748 >> 0x20)
   t40 = (v4750 >> (zext<64>(extract<7:0>(v4741)) & 0x3f))
   t41 = (v4757 ^ v4735)
   t42 = (v4764 * v4724)
   t43 = concat(0x0, (0x1 & ((v4720 == 1) ? 0x1 : 0x0)))
   t44 = (v4771 ^ v4592)
   t45 = concat(0x0, ((v4804 == 1) ? 0x1 : 0x0))
   t46 = (v4814 ^ v4812)
   t47 = (v4816 * v4812)
   t48 = (v4827 >> 0x3c)
   t49 = (v4836 >> 0x20)
   t50 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t51 = zext<?>(v4853)
   t52 = zext<?>(v4856)
   t53 = (v4845 ^ v4823)
   t54 = (v4875 * v4812)
   t55 = (v4882 ^ v4592)
   t56 = (v4904 - v4484)
   t57 = (v4906 - v4711)
   t58 = (v4962 + v4914)
   t59 = (v4964 * v4857)
   t60 = (v5119 + v4711)
   t61 = (v5123 + v4484)
   t62 = (v5146 - v5125)
   t63 = (v5125 + v2792)
   t64 = (v5156 + v5177)
   t65 = (v5383 - v5119)
   t66 = (v5391 - v5177)
   t67 = (v5407 + v5399)
   t68 = (v5453 * v3031)
   t69 = (v5461 + v2874)
   t70 = (v5603 & v5601)
   t71 = (v5593 + v5465)
   t72 = (v5612 & v5601)
   t73 = (v5465 >> 0x24)
   t74 = zext<?>(v5660)
   t75 = (v5661 << 0x24)
   t76 = (v5669 | v5614)
   t77 = (v5676 >>a 0x1)
   t78 = (v5683 - v5690)
   t79 = (v5692 + v5700)
   t80 = (v5700 - v5710)
   t81 = (v5750 - v5690)
   t82 = (v5768 * v5690)
   t83 = (v5710 + v5690)
   t84 = (v5788 | v5797)
   t85 = (v5770 + v5714)
   t86 = (v5714 * v5804)
   t87 = (v5760 - v5819)
   t88 = (v5811 - v5819)
   t89 = (v5774 + v5819)
   t90 = (v5831 - v5849)
   t91 = (v5839 + v5849)
   t92 = (v5869 + v5861)
   t93 = (v5922 * v5924)
   t94 = (v5932 * v5949)
   t95 = (v5979 - v5971)
   t96 = (v5926 - v5971)
   t97 = (v5993 - v5989)
   t98 = (v5989 + v5971)
   t99 = (v6285 - v6278)
  t100 = (v6295 + v6287)
  t101 = (v6314 | v5797)
  t102 = (v6297 * v6352)
  t103 = (v6344 + v6359)
  t104 = zext<?>(v6384)
  t105 = zext<?>(v6396)
  t106 = (v6409 - v3031)
  t107 = (v5949 * v6411)
  t108 = zext<?>(v6445)
  t109 = zext<?>(v6448)
  t110 = zext<?>(v6456)
  t111 = (v6480 >> 0x19)
  t112 = zext<?>(v6489)
  t113 = zext<?>(v6492)
  t114 = zext<?>(v6500)
  t115 = zext<?>(v6503)
  t116 = concat(0x0, (((~(v6537) & ~(v6541)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v6555)
  t118 = zext<?>(v6571)
  t119 = zext<?>(v6580)
  t120 = (v6572 << 0x19)
  t121 = (v6382 >> 0x32)
  t122 = zext<?>(v6629)
  t123 = concat(0x0, (((~(v6718) & ~(v6722)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6793)
  t125 = zext<?>(v6802)
  t126 = concat(0x0, ((v6823 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v6827)
  t128 = zext<?>(v6835)
  t129 = zext<?>(v6843)
  t130 = zext<?>(v6854)
  t131 = zext<?>(v6871)
  t132 = (v6882 & v6595)
  t133 = (v6880 << 0x32)
  t134 = (v6884 - v6898)
  t135 = (v6900 - v6908)
  t136 = (v6910 + v6891)
  t137 = (v6898 + v6908)
  t138 = (v6934 - v6908)
  t139 = (v6926 + v6946)
  t140 = (v6936 - v6946)
  t141 = (v6991 * v6352)
  t142 = (v6997 + v6993)
  t143 = (v7084 + v7076)
  t144 = (v7086 * v6352)
  t145 = (v7094 + v7100)
  t146 = (v7076 + v7127)
  t147 = (v7129 * v5949)
  t148 = (v7135 * v7127)
  t149 = (v7137 + v7076)
  t150 = (v7143 - v7131)
  t151 = (v7151 - v7131)
  t152 = (v7131 + v7100)
  t153 = (v7167 - v7183)
  t154 = (v7175 + v7183)
  t155 = (v7282 + v7258)
  t156 = (v7284 - v7278)
  t157 = (v7302 + v7300)
  t158 = (v7304 * v7320)
  t159 = (v7326 - v7322)
  t160 = (v7342 + v7334)
  t161 = (v7374 + v7322)
  t162 = (v7390 + v7382)
  t163 = (v7503 * v7495)
  t164 = (v7495 - v7505)
  t165 = (v7519 + v7509)
  t166 = (v7509 - v7529)
  t167 = (v7541 + v7533)
  t168 = (v7579 + v7517)
  t169 = (v7587 + v7529)
  t170 = (v7603 + v6726)
  t171 = (v7619 + v7611)
  t172 = (v7797 * v7795)
  t173 = (v7803 >> 0x20)
  t174 = (v7812 >> 0x3c)
  t175 = (v7805 >> (zext<64>(extract<7:0>(v7814)) & 0x3f))
  t176 = (v7821 ^ v7799)
  t177 = (v7830 * v7795)
  t178 = (v7837 ^ v7791)
  t179 = (v7793 << 0x30)
  t180 = (v7848 | v7687)
  t181 = (v7862 * v7841)
  t182 = -(v7864)
  t183 = (v7880 * v7841)
  t184 = (v7886 ^ v7791)
  t185 = (v7888 ^ v7882)
  t186 = (v7902 * v7841)
  t187 = (v7908 - v7904)
  t188 = extract<63:56>(v2048)
  t189 = extract<55:48>(v2048)
  t190 = extract<47:40>(v2048)
  t191 = extract<39:32>(v2048)
  t192 = extract<31:24>(v2048)
  t193 = extract<23:16>(v2048)
  t194 = extract<15:8>(v2048)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2051)
  t224 = extract<55:48>(v2051)
  t225 = extract<47:40>(v2051)
  t226 = extract<39:32>(v2051)
  t227 = extract<31:24>(v2051)
  t228 = extract<23:16>(v2051)
  t229 = extract<15:8>(v2051)
  t230 = extract<63:56>(v2053)
  t231 = extract<55:48>(v2053)
  t232 = extract<47:40>(v2053)
  t233 = extract<39:32>(v2053)
  t234 = extract<31:24>(v2053)
  t235 = extract<23:16>(v2053)
  t236 = extract<15:8>(v2053)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2057)
  t245 = extract<55:48>(v2057)
  t246 = extract<47:40>(v2057)
  t247 = extract<39:32>(v2057)
  t248 = extract<31:24>(v2057)
  t249 = extract<23:16>(v2057)
  t250 = extract<15:8>(v2057)
  t251 = extract<63:56>(v2403)
  t252 = extract<55:48>(v2403)
  t253 = extract<47:40>(v2403)
  t254 = extract<39:32>(v2403)
  t255 = extract<31:24>(v2403)
  t256 = extract<23:16>(v2403)
  t257 = extract<15:8>(v2403)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v2805)
  t273 = extract<55:48>(v2805)
  t274 = extract<47:40>(v2805)
  t275 = extract<39:32>(v2805)
  t276 = extract<31:24>(v2805)
  t277 = extract<23:16>(v2805)
  t278 = extract<15:8>(v2805)
  t279 = extract<63:56>(v2818)
  t280 = extract<55:48>(v2818)
  t281 = extract<47:40>(v2818)
  t282 = extract<39:32>(v2818)
  t283 = extract<31:24>(v2818)
  t284 = extract<23:16>(v2818)
  t285 = extract<15:8>(v2818)
  t286 = extract<63:56>(v2844)
  t287 = extract<55:48>(v2844)
  t288 = extract<47:40>(v2844)
  t289 = extract<39:32>(v2844)
  t290 = extract<31:24>(v2844)
  t291 = extract<23:16>(v2844)
  t292 = extract<15:8>(v2844)
  t293 = extract<63:56>(v2874)
  t294 = extract<55:48>(v2874)
  t295 = extract<47:40>(v2874)
  t296 = extract<39:32>(v2874)
  t297 = extract<31:24>(v2874)
  t298 = extract<23:16>(v2874)
  t299 = extract<15:8>(v2874)
  t300 = extract<63:56>(v2992)
  t301 = extract<55:48>(v2992)
  t302 = extract<47:40>(v2992)
  t303 = extract<39:32>(v2992)
  t304 = extract<31:24>(v2992)
  t305 = extract<23:16>(v2992)
  t306 = extract<15:8>(v2992)
  t307 = extract<63:56>(v3018)
  t308 = extract<55:48>(v3018)
  t309 = extract<47:40>(v3018)
  t310 = extract<39:32>(v3018)
  t311 = extract<31:24>(v3018)
  t312 = extract<23:16>(v3018)
  t313 = extract<15:8>(v3018)
  t314 = extract<63:56>(v3031)
  t315 = extract<55:48>(v3031)
  t316 = extract<47:40>(v3031)
  t317 = extract<39:32>(v3031)
  t318 = extract<31:24>(v3031)
  t319 = extract<23:16>(v3031)
  t320 = extract<15:8>(v3031)
  t321 = extract<63:56>(v3044)
  t322 = extract<55:48>(v3044)
  t323 = extract<47:40>(v3044)
  t324 = extract<39:32>(v3044)
  t325 = extract<31:24>(v3044)
  t326 = extract<23:16>(v3044)
  t327 = extract<15:8>(v3044)
  t328 = extract<63:56>(v3057)
  t329 = extract<55:48>(v3057)
  t330 = extract<47:40>(v3057)
  t331 = extract<39:32>(v3057)
  t332 = extract<31:24>(v3057)
  t333 = extract<23:16>(v3057)
  t334 = extract<15:8>(v3057)
  t335 = extract<63:56>(v3070)
  t336 = extract<55:48>(v3070)
  t337 = extract<47:40>(v3070)
  t338 = extract<39:32>(v3070)
  t339 = extract<31:24>(v3070)
  t340 = extract<23:16>(v3070)
  t341 = extract<15:8>(v3070)
  t342 = extract<63:56>(v3083)
  t343 = extract<55:48>(v3083)
  t344 = extract<47:40>(v3083)
  t345 = extract<39:32>(v3083)
  t346 = extract<31:24>(v3083)
  t347 = extract<23:16>(v3083)
  t348 = extract<15:8>(v3083)
  t349 = (v4782 - v4789)
  t350 = (0x1 & ((v4720 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v4852)
  t352 = (extract<31:0>(v4810) & v4853)
  t353 = extract<63:56>(v4857)
  t354 = extract<55:48>(v4857)
  t355 = extract<47:40>(v4857)
  t356 = extract<39:32>(v4857)
  t357 = extract<31:24>(v4856)
  t358 = extract<23:16>(v4856)
  t359 = extract<15:8>(v4856)
  t360 = extract<63:56>(v4886)
  t361 = extract<55:48>(v4886)
  t362 = extract<47:40>(v4886)
  t363 = extract<39:32>(v4886)
  t364 = extract<31:24>(v4886)
  t365 = extract<23:16>(v4886)
  t366 = extract<15:8>(v4886)
  t367 = extract<63:56>(v5423)
  t368 = extract<55:48>(v5423)
  t369 = extract<47:40>(v5423)
  t370 = extract<39:32>(v5423)
  t371 = extract<31:24>(v5423)
  t372 = extract<23:16>(v5423)
  t373 = extract<15:8>(v5423)
  t374 = (v5614 - v5605)
  t375 = (extract<31:0>(v5638) + zext<?>(v5654))
  t376 = extract<63:56>(v5883)
  t377 = extract<55:48>(v5883)
  t378 = extract<47:40>(v5883)
  t379 = extract<39:32>(v5883)
  t380 = extract<31:24>(v5883)
  t381 = extract<23:16>(v5883)
  t382 = extract<15:8>(v5883)
  t383 = extract<63:56>(v5949)
  t384 = extract<55:48>(v5949)
  t385 = extract<47:40>(v5949)
  t386 = extract<39:32>(v5949)
  t387 = extract<31:24>(v5949)
  t388 = extract<23:16>(v5949)
  t389 = extract<15:8>(v5949)
  t390 = extract<63:56>(v6023)
  t391 = extract<55:48>(v6023)
  t392 = extract<47:40>(v6023)
  t393 = extract<39:32>(v6023)
  t394 = extract<31:24>(v6023)
  t395 = extract<23:16>(v6023)
  t396 = extract<15:8>(v6023)
  t397 = extract<63:56>(v6363)
  t398 = extract<55:48>(v6363)
  t399 = extract<47:40>(v6363)
  t400 = extract<39:32>(v6363)
  t401 = extract<31:24>(v6363)
  t402 = extract<23:16>(v6363)
  t403 = extract<15:8>(v6363)
  t404 = extract<31:0>(v6382)
  t405 = extract<63:56>(v6411)
  t406 = extract<55:48>(v6411)
  t407 = extract<47:40>(v6411)
  t408 = extract<39:32>(v6411)
  t409 = extract<31:24>(v6411)
  t410 = extract<23:16>(v6411)
  t411 = extract<15:8>(v6411)
  t412 = extract<63:56>(v6430)
  t413 = extract<55:48>(v6430)
  t414 = extract<47:40>(v6430)
  t415 = extract<39:32>(v6430)
  t416 = extract<31:24>(v6430)
  t417 = extract<23:16>(v6430)
  t418 = extract<15:8>(v6430)
  t419 = (v6445 & 0x1ffffff)
  t420 = (v6396 & 0x1ffffff)
  t421 = extract<31:0>(v6482)
  t422 = (v6489 & 0x1ffffff)
  t423 = -(v6456)
  t424 = (v6500 & 0x1ffffff)
  t425 = -(extract<31:0>(v6543))
  t426 = (0x1ffffff & v6571)
  t427 = extract<31:0>(v6602)
  t428 = (v6580 - v6555)
  t429 = extract<63:56>(v6726)
  t430 = extract<55:48>(v6726)
  t431 = extract<47:40>(v6726)
  t432 = extract<39:32>(v6726)
  t433 = extract<31:24>(v6726)
  t434 = extract<23:16>(v6726)
  t435 = extract<15:8>(v6726)
  t436 = extract<63:56>(v6739)
  t437 = extract<55:48>(v6739)
  t438 = extract<47:40>(v6739)
  t439 = extract<39:32>(v6739)
  t440 = extract<31:24>(v6739)
  t441 = extract<23:16>(v6739)
  t442 = extract<15:8>(v6739)
  t443 = extract<63:56>(v6752)
  t444 = extract<55:48>(v6752)
  t445 = extract<47:40>(v6752)
  t446 = extract<39:32>(v6752)
  t447 = extract<31:24>(v6752)
  t448 = extract<23:16>(v6752)
  t449 = extract<15:8>(v6752)
  t450 = extract<63:56>(v6778)
  t451 = extract<55:48>(v6778)
  t452 = extract<47:40>(v6778)
  t453 = extract<39:32>(v6778)
  t454 = extract<31:24>(v6778)
  t455 = extract<23:16>(v6778)
  t456 = extract<15:8>(v6778)
  t457 = (v6503 + extract<31:0>(v6543))
  t458 = -(v6793)
  t459 = (v6802 & 0x1ffffff)
  t460 = (extract<31:0>(v6825) & extract<31:0>(v6543))
  t461 = (v6827 | extract<31:0>(v6791))
  t462 = (v6835 + v6629)
  t463 = (v6854 - v6843)
  t464 = extract<63:56>(v6972)
  t465 = extract<55:48>(v6972)
  t466 = extract<47:40>(v6972)
  t467 = extract<39:32>(v6972)
  t468 = extract<31:24>(v6972)
  t469 = extract<23:16>(v6972)
  t470 = extract<15:8>(v6972)
  t471 = extract<63:56>(v7108)
  t472 = extract<55:48>(v7108)
  t473 = extract<47:40>(v7108)
  t474 = extract<39:32>(v7108)
  t475 = extract<31:24>(v7108)
  t476 = extract<23:16>(v7108)
  t477 = extract<15:8>(v7108)
  t478 = extract<63:56>(v7207)
  t479 = extract<55:48>(v7207)
  t480 = extract<47:40>(v7207)
  t481 = extract<39:32>(v7207)
  t482 = extract<31:24>(v7207)
  t483 = extract<23:16>(v7207)
  t484 = extract<15:8>(v7207)
  t485 = extract<63:56>(v7404)
  t486 = extract<55:48>(v7404)
  t487 = extract<47:40>(v7404)
  t488 = extract<39:32>(v7404)
  t489 = extract<31:24>(v7404)
  t490 = extract<23:16>(v7404)
  t491 = extract<15:8>(v7404)
  t492 = extract<63:56>(v7669)
  t493 = extract<55:48>(v7669)
  t494 = extract<47:40>(v7669)
  t495 = extract<39:32>(v7669)
  t496 = extract<31:24>(v7669)
  t497 = extract<23:16>(v7669)
  t498 = extract<15:8>(v7669)
  t499 = extract<63:56>(v7677)
  t500 = extract<55:48>(v7677)
  t501 = extract<47:40>(v7677)
  t502 = extract<39:32>(v7677)
  t503 = extract<31:24>(v7677)
  t504 = extract<23:16>(v7677)
  t505 = extract<15:8>(v7677)
  t506 = extract<63:56>(v7709)
  t507 = extract<55:48>(v7709)
  t508 = extract<47:40>(v7709)
  t509 = extract<39:32>(v7709)
  t510 = extract<31:24>(v7709)
  t511 = extract<23:16>(v7709)
  t512 = extract<15:8>(v7709)
  t513 = extract<7:0>(v7855)
  t514 = (0x2 * extract<7:0>(v7855))
  t515 = (0x3 * extract<7:0>(v7855))
  t516 = (0x4 * extract<7:0>(v7855))
  t517 = (0x5 * extract<7:0>(v7855))
  t518 = (0x6 * extract<7:0>(v7855))
  t519 = (0x7 * extract<7:0>(v7855))
  t520 = (0x8 * extract<7:0>(v7855))
  t521 = (0x9 * extract<7:0>(v7855))
  t522 = (0xa * extract<7:0>(v7855))
  t523 = (0xb * extract<7:0>(v7855))
  t524 = (0xc * extract<7:0>(v7855))
  t525 = (0xd * extract<7:0>(v7855))
  t526 = (0xe * extract<7:0>(v7855))
  t527 = (0xf * extract<7:0>(v7855))
  t528 = (0x10 * extract<7:0>(v7855))
  t529 = (0x11 * extract<7:0>(v7855))
  t530 = (0x12 * extract<7:0>(v7855))
  t531 = (0x13 * extract<7:0>(v7855))
  t532 = (0x14 * extract<7:0>(v7855))
  t533 = (0x15 * extract<7:0>(v7855))
  t534 = (0x16 * extract<7:0>(v7855))
  t535 = (0x17 * extract<7:0>(v7855))
  t536 = (0x18 * extract<7:0>(v7855))
  t537 = (0x19 * extract<7:0>(v7855))
  t538 = (0x1a * extract<7:0>(v7855))
  t539 = (0x1b * extract<7:0>(v7855))
  t540 = (0x1c * extract<7:0>(v7855))
  t541 = (0x1d * extract<7:0>(v7855))
  t542 = (0x1e * extract<7:0>(v7855))
  t543 = (0x1f * extract<7:0>(v7855))
  t544 = (0x20 * extract<7:0>(v7855))
  t545 = (0x21 * extract<7:0>(v7855))
  t546 = (0x22 * extract<7:0>(v7855))
  t547 = (0x23 * extract<7:0>(v7855))
  t548 = (0x24 * extract<7:0>(v7855))
  t549 = (0x25 * extract<7:0>(v7855))
  t550 = (0x26 * extract<7:0>(v7855))
  t551 = (0x27 * extract<7:0>(v7855))
  t552 = (0x28 * extract<7:0>(v7855))
  t553 = (0x29 * extract<7:0>(v7855))
  t554 = (0x2a * extract<7:0>(v7855))
  t555 = (0x2b * extract<7:0>(v7855))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f4b052: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140739fc2: mov rbp, rsp
    rbp = v2770;

    // 0x140739fcc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140739fd7: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140739fe3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140739ff5: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14073a001: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14073a010: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14073a022: imul rcx, rsi
    rcx = t1;

    // 0x14073a026: mov r8, rcx
    r8 = v2874;

    // 0x14073a05d: imul rdx, rsi
    rdx = t2;

    // 0x14073a061: add rdx, rbp
    rdx = t3;

    // 0x14073a064: add rdx, -0x148
    rdx = t4;

    // 0x14073a06b: sub rdx, rcx
    rdx = t5;

    // 0x14073a078: add rsi, rdx
    rsi = t6;

    // 0x14073a07b: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14073a083: imul rsi, rax
    rsi = v2962;

    // 0x14073a087: add rcx, r8
    rcx = t7;

    // 0x14073a08a: add rcx, rsi
    rcx = t8;

    // 0x14073a08d: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14073a099: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14073a0a5: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14073a0b4: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14073a0c0: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14073a0cc: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14073a0db: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14073a0ea: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14073a142: mov rsi, r13
    rsi = v2970;

    // 0x14073a17c: mov r15, rdx
    r15 = v3098;

    // 0x14073a17f: xor r15, r14
    r15 = v3210;

    // 0x14073a186: mov rcx, r15
    rcx = v3221;

    // 0x14073a18d: mov rsi, r15
    rsi = v3221;

    // 0x14073a1b5: mov r14, rdx
    r14 = v3098;

    // 0x14073a1b8: xor r14, r10
    r14 = v3271;

    // 0x14073a1bf: mov rcx, r14
    rcx = v3282;

    // 0x14073a1c6: mov r15, r14
    r15 = v3282;

    // 0x14073a1d7: imul rdi, rax
    rdi = v3175;

    // 0x14073a1fe: mov r15, rdx
    r15 = v3098;

    // 0x14073a201: mov rax, rdx
    rax = v3098;

    // 0x14073a208: xor r15, r10
    r15 = v3362;

    // 0x14073a20f: mov rcx, r15
    rcx = v3386;

    // 0x14073a21d: mov r12, r15
    r12 = v3386;

    // 0x14073a24d: or rcx, r14
    rcx = v3342;

    // 0x14073a25e: xor rax, r14
    rax = v3489;

    // 0x14073a265: mov rcx, rax
    rcx = v3498;

    // 0x14073a26c: mov r12, rax
    r12 = v3498;

    // 0x14073a2a4: mov r14, rcx
    r14 = v3579;

    // 0x14073a2bb: mov r10, r13
    r10 = v2970;

    // 0x14073a2d3: imul r8, r14
    r8 = v3252;

    // 0x14073a2da: mov rcx, r9
    rcx = v3645;

    // 0x14073a2e7: mov rdx, qword ptr [rbp - 8]
    rdx = v2917;

    // 0x14073a2eb: imul rcx, rdx
    rcx = v3655;

    // 0x14073a333: imul r10, r14
    r10 = v3735;

    // 0x14073a337: mov r12, r14
    r12 = v3586;

    // 0x14073a34a: imul r9, rdx
    r9 = v3785;

    // 0x14073a372: mov r8, r11
    r8 = v2870;

    // 0x14073a3af: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3098;

    // 0x14073a3b3: xor rbx, r9
    rbx = v3898;

    // 0x14073a3ba: mov rcx, rbx
    rcx = v3909;

    // 0x14073a3c1: mov r14, rbx
    r14 = v3909;

    // 0x14073a3cb: mov r13, qword ptr [rbp - 0x18]
    r13 = v3131;

    // 0x14073a3cf: imul r10, r13
    r10 = v3872;

    // 0x14073a3fe: mov rax, qword ptr [rbp - 0x50]
    rax = v3005;

    // 0x14073a402: mov r9, rax
    r9 = v3993;

    // 0x14073a405: xor r9, rbx
    r9 = v3991;

    // 0x14073a40c: mov rcx, r9
    rcx = v4004;

    // 0x14073a413: mov r10, r9
    r10 = v4004;

    // 0x14073a42a: mov r15, rax
    r15 = v3993;

    // 0x14073a42d: xor r15, r14
    r15 = v4040;

    // 0x14073a434: mov rcx, r15
    rcx = v4051;

    // 0x14073a43b: mov r9, r15
    r9 = v4051;

    // 0x14073a45d: mov r14, rax
    r14 = v3993;

    // 0x14073a460: mov r11, rax
    r11 = v3993;

    // 0x14073a463: xor r14, rbx
    r14 = v4102;

    // 0x14073a46a: mov rcx, r14
    rcx = v4115;

    // 0x14073a471: mov r15, r14
    r15 = v4115;

    // 0x14073a49f: imul rdi, r13
    rdi = v3708;

    // 0x14073a4a3: imul rdx, r13
    rdx = v3834;

    // 0x14073a4ae: imul rsi, r12
    rsi = v3983;

    // 0x14073a4b2: mov rdx, qword ptr [rbp - 8]
    rdx = v2917;

    // 0x14073a4d4: imul r10, rax
    r10 = v4216;

    // 0x14073a4ea: mov rdx, r11
    rdx = v4106;

    // 0x14073a4ed: mov r14, r11
    r14 = v4106;

    // 0x14073a4f0: xor r14, rax
    r14 = v4257;

    // 0x14073a4f7: mov rcx, r14
    rcx = v4270;

    // 0x14073a4fe: mov r15, r14
    r15 = v4270;

    // 0x14073a52c: mov r11, rcx
    r11 = v4333;

    // 0x14073a53d: mov rbx, rdx
    rbx = v4259;

    // 0x14073a540: xor rbx, rax
    rbx = v4353;

    // 0x14073a547: mov rcx, rbx
    rcx = v4364;

    // 0x14073a54e: mov rdx, rbx
    rdx = v4364;

    // 0x14073a56c: mov rax, rdx
    rax = v4404;

    // 0x14073a59a: add r14, r10
    r14 = v4422;

    // 0x14073a5a7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3070;

    // 0x14073a5ae: mov r9, r11
    r9 = v4494;

    // 0x14073a5b1: xor r9, r10
    r9 = t9;

    // 0x14073a5b4: imul r9, r10
    r9 = t10;

    // 0x14073a5b8: mov rcx, r9
    rcx = v4505;

    // 0x14073a5bb: shr rcx, 0x3c
    rcx = t11;

    // 0x14073a5bf: mov rax, r9
    rax = v4505;

    // 0x14073a5c2: shr rax, 0x20
    rax = t12;

    // 0x14073a5c6: shr rax, cl
    rax = t13;

    // 0x14073a5c9: xor rax, r9
    rax = t14;

    // 0x14073a5d6: mov r15, r11
    r15 = v4494;

    // 0x14073a5d9: xor r15, rbx
    r15 = t15;

    // 0x14073a5dc: imul r15, rbx
    r15 = t16;

    // 0x14073a5e0: mov rcx, r15
    rcx = v4552;

    // 0x14073a5e3: shr rcx, 0x3c
    rcx = t17;

    // 0x14073a5e7: mov r9, r15
    r9 = v4552;

    // 0x14073a5ea: shr r9, 0x20
    r9 = t18;

    // 0x14073a5ee: shr r9, cl
    r9 = t19;

    // 0x14073a5f1: imul rax, r10
    rax = t20;

    // 0x14073a5f5: xor r9, r15
    r9 = t21;

    // 0x14073a5f8: imul r9, rbx
    r9 = t22;

    // 0x14073a5fc: xor rax, r9
    rax = t23;

    // 0x14073a609: mov rbx, r11
    rbx = v4494;

    // 0x14073a60c: xor rbx, r10
    rbx = t24;

    // 0x14073a60f: imul rbx, r10
    rbx = t25;

    // 0x14073a613: mov rcx, rbx
    rcx = v4614;

    // 0x14073a616: shr rcx, 0x3c
    rcx = t26;

    // 0x14073a61a: mov r15, rbx
    r15 = v4614;

    // 0x14073a61d: shr r15, 0x20
    r15 = t27;

    // 0x14073a621: shr r15, cl
    r15 = t28;

    // 0x14073a62e: xor rcx, rax
    rcx = t29;

    // 0x14073a631: xor r15, rbx
    r15 = t30;

    // 0x14073a634: imul r15, r10
    r15 = t31;

    // 0x14073a638: xor r15, r9
    r15 = t32;

    // 0x14073a645: xor r10, r15
    r10 = t33;

    // 0x14073a664: imul r13, rdx
    r13 = v4703;

    // 0x14073a668: or r10, rcx
    r10 = t34;

    // 0x14073a66b: sete bl
    rbx = t35;

    // 0x14073a678: mov r15, r11
    r15 = v4494;

    // 0x14073a67b: xor r15, r10
    r15 = t36;

    // 0x14073a67e: imul r15, r10
    r15 = t37;

    // 0x14073a682: mov rcx, r15
    rcx = v4735;

    // 0x14073a685: shr rcx, 0x3c
    rcx = t38;

    // 0x14073a689: mov r12, r15
    r12 = v4735;

    // 0x14073a68c: shr r12, 0x20
    r12 = t39;

    // 0x14073a690: shr r12, cl
    r12 = t40;

    // 0x14073a693: xor r12, r15
    r12 = t41;

    // 0x14073a696: imul r12, r10
    r12 = t42;

    // 0x14073a69a: and sil, bl
    rsi = t43;

    // 0x14073a69d: xor r12, r9
    r12 = t44;

    // 0x14073a6af: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3679;

    // 0x14073a6b7: sete dl
    rdx = t45;

    // 0x14073a6c4: mov r8, r11
    r8 = v4494;

    // 0x14073a6c7: xor r8, rdi
    r8 = t46;

    // 0x14073a6ca: imul r8, rdi
    r8 = t47;

    // 0x14073a6ce: mov rcx, r8
    rcx = v4823;

    // 0x14073a6d1: shr rcx, 0x3c
    rcx = t48;

    // 0x14073a6d5: mov r10, r8
    r10 = v4823;

    // 0x14073a6d8: shr r10, 0x20
    r10 = t49;

    // 0x14073a6dc: shr r10, cl
    r10 = t50;

    // 0x14073a6df: movzx ecx, sil
    rcx = t51;

    // 0x14073a6e3: and edx, ecx
    rdx = t52;

    // 0x14073a6e9: xor r10, r8
    r10 = t53;

    // 0x14073a6ec: imul r10, rdi
    r10 = t54;

    // 0x14073a6f0: xor r10, r9
    r10 = t55;

    // 0x14073a6fa: mov r8, r10
    r8 = v4886;

    // 0x14073a6fd: sub r8, r14
    r8 = t56;

    // 0x14073a700: sub r8, r13
    r8 = t57;

    // 0x14073a70d: mov r10, rbx
    r10 = v4808;

    // 0x14073a710: xor r10, r9
    r10 = v4922;

    // 0x14073a717: mov rcx, r10
    rcx = v4933;

    // 0x14073a71e: mov rdi, r10
    rdi = v4933;

    // 0x14073a732: add rsi, r8
    rsi = t58;

    // 0x14073a746: mov r10, rbx
    r10 = v4808;

    // 0x14073a749: xor r10, r9
    r10 = v4983;

    // 0x14073a750: mov rcx, r10
    rcx = v4994;

    // 0x14073a757: mov r8, r10
    r8 = v4994;

    // 0x14073a775: mov r10, rbx
    r10 = v4808;

    // 0x14073a778: mov r15, rbx
    r15 = v4808;

    // 0x14073a77b: xor r10, r9
    r10 = v5041;

    // 0x14073a782: mov rcx, r10
    rcx = v5054;

    // 0x14073a789: mov rbx, r10
    rbx = v5054;

    // 0x14073a7b7: imul rsi, rdx
    rsi = t59;

    // 0x14073a7bb: lea r8, [rsi + r13]
    r8 = t60;

    // 0x14073a7bf: add r8, r14
    r8 = t61;

    // 0x14073a7c2: mov r11, qword ptr [rbp - 0x18]
    r11 = v3131;

    // 0x14073a7c9: mov r12, qword ptr [rbp - 0x78]
    r12 = v3844;

    // 0x14073a7da: sub r9, r8
    r9 = t62;

    // 0x14073a7dd: add r8, qword ptr [rbp - 0xb0]
    r8 = t63;

    // 0x14073a7eb: imul r9, rax
    r9 = v5148;

    // 0x14073a7ef: add r8, r9
    r8 = t64;

    // 0x14073a805: mov r11, r15
    r11 = v5045;

    // 0x14073a808: mov rax, r15
    rax = v5045;

    // 0x14073a812: xor r11, r10
    r11 = v5205;

    // 0x14073a819: mov rcx, r11
    rcx = v5229;

    // 0x14073a820: mov r15, r11
    r15 = v5229;

    // 0x14073a846: mov r15, rdx
    r15 = v5293;

    // 0x14073a853: xor rax, r10
    rax = v5297;

    // 0x14073a85a: mov rcx, rax
    rcx = v5306;

    // 0x14073a861: mov rdx, rax
    rdx = v5306;

    // 0x14073a87f: mov rcx, rdx
    rcx = v5355;

    // 0x14073a888: sub rcx, rsi
    rcx = t65;

    // 0x14073a88b: sub rcx, r9
    rcx = t66;

    // 0x14073a898: add rax, rcx
    rax = t67;

    // 0x14073a89f: mov r9, r15
    r9 = v5337;

    // 0x14073a8a2: add rax, r8
    rax = v5181;

    // 0x14073a8c6: imul rsi, qword ptr [rbp - 0x58]
    rsi = t68;

    // 0x14073a8cb: add rsi, qword ptr [rbp - 0xd0]
    rsi = t69;

    // 0x14073a8dc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3098;

    // 0x14073a8e0: mov rdi, rdx
    rdi = v5475;

    // 0x14073a8e3: xor rdi, rax
    rdi = v5473;

    // 0x14073a8ea: mov rcx, rdi
    rcx = v5486;

    // 0x14073a8f1: mov r8, rdi
    r8 = v5486;

    // 0x14073a90c: xor rdx, rax
    rdx = v5526;

    // 0x14073a913: mov rcx, rdx
    rcx = v5535;

    // 0x14073a91a: mov rdi, rdx
    rdi = v5535;

    // 0x14073a952: mov rdx, rsi
    rdx = v5465;

    // 0x14073a955: and rdx, rcx
    rdx = t70;

    // 0x14073a958: lea rdi, [rax + rsi]
    rdi = t71;

    // 0x14073a95c: and rdi, rcx
    rdi = t72;

    // 0x14073a968: shr rsi, 0x24
    rsi = t73;

    // 0x14073a973: adc eax, esi
    rax = t74;

    // 0x14073a975: shl rax, 0x24
    rax = t75;

    // 0x14073a979: or rax, rdi
    rax = t76;

    // 0x14073a97c: sar rax, cl
    rax = t77;

    // 0x14073a97f: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2805;

    // 0x14073a986: sub rax, r8
    rax = t78;

    // 0x14073a993: add rax, rdx
    rax = t79;

    // 0x14073a996: imul rax, qword ptr [rbp - 0xa8]
    rax = v5702;

    // 0x14073a99e: sub rdx, rax
    rdx = t80;

    // 0x14073a9a4: mov r10, r12
    r10 = v5137;

    // 0x14073a9ad: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3628;

    // 0x14073a9b4: mov rsi, rdx
    rsi = v5714;

    // 0x14073a9b7: sub rsi, r8
    rsi = t81;

    // 0x14073a9ba: add rsi, rdi
    rsi = v5752;

    // 0x14073a9c7: imul rdi, r8
    rdi = t82;

    // 0x14073a9cb: add rax, r8
    rax = t83;

    // 0x14073a9ce: mov r15, qword ptr [rbp - 0x98]
    r15 = v4224;

    // 0x14073a9d5: mov rbx, r15
    rbx = v5782;

    // 0x14073a9d8: mov r14, qword ptr [rbp - 0x90]
    r14 = v4688;

    // 0x14073a9e2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4857;

    // 0x14073a9e6: or rcx, qword ptr [rbp - 8]
    rcx = v5795;

    // 0x14073a9ea: or rbx, rcx
    rbx = t84;

    // 0x14073a9ed: add rdi, rdx
    rdi = t85;

    // 0x14073a9f0: imul rdx, rbx
    rdx = t86;

    // 0x14073a9f4: sub rsi, rdx
    rsi = t87;

    // 0x14073a9f7: sub rdi, rdx
    rdi = t88;

    // 0x14073a9fa: add rax, rdx
    rax = t89;

    // 0x14073a9fd: mov r13, qword ptr [rbp - 0x80]
    r13 = v5164;

    // 0x14073aa01: imul rsi, r13
    rsi = v5823;

    // 0x14073aa05: sub rdi, rsi
    rdi = t90;

    // 0x14073aa08: add rax, rsi
    rax = t91;

    // 0x14073aa15: add rdx, rax
    rdx = t92;

    // 0x14073aa1c: add rdx, rdi
    rdx = v5871;

    // 0x14073aa23: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3349;

    // 0x14073aa27: or rdi, qword ptr [rbp - 0xe8]
    rdi = v3460;

    // 0x14073aa3c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2818;

    // 0x14073aa40: imul rax, rdx
    rax = t93;

    // 0x14073aa44: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5045;

    // 0x14073aa4b: sub rdx, rsi
    rdx = v5924;

    // 0x14073aa4e: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3562;

    // 0x14073aa55: or rbx, r12
    rbx = v5804;

    // 0x14073aa58: or rbx, rdi
    rbx = v5942;

    // 0x14073aa5b: imul rdx, rbx
    rdx = t94;

    // 0x14073aa63: add rdx, rsi
    rdx = v5956;

    // 0x14073aa66: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3044;

    // 0x14073aa6a: sub rsi, rdx
    rsi = t95;

    // 0x14073aa6d: imul rsi, r13
    rsi = v5981;

    // 0x14073aa71: sub rax, rdx
    rax = t96;

    // 0x14073aa74: sub rax, rsi
    rax = t97;

    // 0x14073aa77: add rsi, rdx
    rsi = t98;

    // 0x14073aa7e: mov r8, r9
    r8 = v5421;

    // 0x14073aa81: add rsi, rax
    rsi = v6009;

    // 0x14073aa88: mov r9, qword ptr [rbp - 0x50]
    r9 = v3005;

    // 0x14073aa8c: mov rdx, r9
    rdx = v6042;

    // 0x14073aadb: or rax, rdx
    rax = v6162;

    // 0x14073aade: mov rsi, r10
    rsi = v5724;

    // 0x14073aaf0: mov rdi, r8
    rdi = v6021;

    // 0x14073aafa: or r9, r8
    r9 = v6021;

    // 0x14073ab01: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2831;

    // 0x14073ab05: sub rdx, rax
    rdx = v6243;

    // 0x14073ab0c: add rdx, rax
    rdx = v6183;

    // 0x14073ab20: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2844;

    // 0x14073ab24: sub rsi, rax
    rsi = t99;

    // 0x14073ab31: add rdx, rsi
    rdx = t100;

    // 0x14073ab34: mov r8, r14
    r8 = v5786;

    // 0x14073ab3d: or r8, rcx
    r8 = t101;

    // 0x14073ab40: or r8, r12
    r8 = v6321;

    // 0x14073ab43: or r8, qword ptr [rbp - 0x10]
    r8 = v6328;

    // 0x14073ab54: or r8, rdi
    r8 = v6335;

    // 0x14073ab57: imul rdx, r8
    rdx = t102;

    // 0x14073ab5b: add rcx, rdx
    rcx = t103;

    // 0x14073ab62: mov r14, qword ptr [rbp - 0x118]
    r14 = v3018;

    // 0x14073ab69: mov eax, r14d
    rax = t104;

    // 0x14073ab6c: mov r15, qword ptr [rbp - 0x30]
    r15 = v3628;

    // 0x14073ab70: or eax, r15d
    rax = t104;

    // 0x14073ab73: lea edi, [r15 + r14]
    rdi = t105;

    // 0x14073ab77: mov edx, edi
    rdx = t105;

    // 0x14073ab7b: mov rax, qword ptr [rbp - 0x70]
    rax = v2992;

    // 0x14073ab7f: sub rax, qword ptr [rbp - 0x58]
    rax = t106;

    // 0x14073ab87: imul rbx, rax
    rbx = t107;

    // 0x14073ab8f: mov ebx, r14d
    rbx = t108;

    // 0x14073ab92: and ebx, r11d
    rbx = t109;

    // 0x14073ab95: and edx, r11d
    rdx = t110;

    // 0x14073ab9b: mov rax, r15
    rax = v6387;

    // 0x14073aba2: mov r13, r14
    r13 = v6382;

    // 0x14073aba5: shr r13, 0x19
    r13 = t111;

    // 0x14073aba9: mov r9d, r13d
    r9 = t112;

    // 0x14073abac: and r9d, r11d
    r9 = t113;

    // 0x14073abaf: lea r10d, [rax + r13]
    r10 = t114;

    // 0x14073abb3: or r13d, eax
    r13 = t115;

    // 0x14073abc2: seta bl
    rbx = t116;

    // 0x14073abc5: add r10d, esi
    r10 = t114;

    // 0x14073abc8: mov edx, r10d
    rdx = t114;

    // 0x14073abcb: and edx, r11d
    rdx = t117;

    // 0x14073abd1: sub r10d, ebx
    r10 = t118;

    // 0x14073abd4: and r11d, r10d
    r11 = t119;

    // 0x14073abd7: shl r10, 0x19
    r10 = t120;

    // 0x14073abdb: or rdi, r10
    rdi = v6588;

    // 0x14073abde: shr r14, 0x32
    r14 = t121;

    // 0x14073abed: or r10d, r14d
    r10 = t122;

    // 0x14073abf8: mov r9, qword ptr [rbp - 0x108]
    r9 = v3805;

    // 0x14073abff: mov r12, qword ptr [rbp - 0x100]
    r12 = v3944;

    // 0x14073ac06: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4184;

    // 0x14073ac2a: mov r11, qword ptr [rbp - 0x110]
    r11 = v2673;

    // 0x14073ac31: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5423;

    // 0x14073ac3b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5883;

    // 0x14073ac43: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6023;

    // 0x14073ac4b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6257;

    // 0x14073ac53: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6363;

    // 0x14073ac5e: seta al
    rax = t123;

    // 0x14073ac61: add r13d, ebx
    r13 = t124;

    // 0x14073ac64: neg r13d
    r13 = t125;

    // 0x14073ac70: sete cl
    rcx = t126;

    // 0x14073ac73: and ecx, ebx
    rcx = t127;

    // 0x14073ac75: or ecx, eax
    rcx = t128;

    // 0x14073ac77: add ecx, r10d
    rcx = t129;

    // 0x14073ac7a: mov rax, qword ptr [rbp - 0x30]
    rax = v6609;

    // 0x14073ac7e: add eax, r14d
    rax = t130;

    // 0x14073ac81: add eax, r9d
    rax = t130;

    // 0x14073ac84: sub eax, ecx
    rax = t131;

    // 0x14073ac86: mov rdx, rax
    rdx = v6872;

    // 0x14073ac93: and rax, rdi
    rax = t132;

    // 0x14073ac96: shl rdx, 0x32
    rdx = t133;

    // 0x14073ac9a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3031;

    // 0x14073ac9e: sub rax, rcx
    rax = t134;

    // 0x14073aca1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6430;

    // 0x14073aca5: sub rax, rsi
    rax = t135;

    // 0x14073aca8: add rax, rdx
    rax = t136;

    // 0x14073acab: add rcx, rsi
    rcx = t137;

    // 0x14073acae: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6411;

    // 0x14073acb2: sub rdx, rsi
    rdx = t138;

    // 0x14073acb5: mov r14, qword ptr [rbp - 0x80]
    r14 = v5164;

    // 0x14073acb9: imul rax, r14
    rax = v6918;

    // 0x14073acbd: add rcx, rax
    rcx = t139;

    // 0x14073acc0: sub rdx, rax
    rdx = t140;

    // 0x14073acc3: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6021;

    // 0x14073acce: add rdx, rcx
    rdx = v6950;

    // 0x14073ace2: imul rax, r8
    rax = t141;

    // 0x14073acf0: add rcx, rax
    rcx = t142;

    // 0x14073acf3: mov rax, qword ptr [rbp - 0x50]
    rax = v3005;

    // 0x14073ad02: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3057;

    // 0x14073ad09: sub rcx, rax
    rcx = v7024;

    // 0x14073ad11: add rcx, rax
    rcx = v7007;

    // 0x14073ad3d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3070;

    // 0x14073ad44: add rsi, rdx
    rsi = t143;

    // 0x14073ad47: imul rsi, r8
    rsi = t144;

    // 0x14073ad58: add rsi, rcx
    rsi = t145;

    // 0x14073ad62: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3083;

    // 0x14073ad69: lea rax, [rdx + rdi]
    rax = t146;

    // 0x14073ad6d: imul rax, qword ptr [rbp - 0x38]
    rax = t147;

    // 0x14073ad7c: imul rsi, rdi
    rsi = t148;

    // 0x14073ad80: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5045;

    // 0x14073ad87: add rdi, rdx
    rdi = v7076;

    // 0x14073ad8a: add rsi, rdx
    rsi = t149;

    // 0x14073ad8d: sub rdi, rax
    rdi = t150;

    // 0x14073ad90: sub rsi, rax
    rsi = t151;

    // 0x14073ad93: add rax, rcx
    rax = t152;

    // 0x14073ad96: imul rdi, r14
    rdi = v7159;

    // 0x14073ad9a: sub rsi, rdi
    rsi = t153;

    // 0x14073ad9d: add rax, rdi
    rax = t154;

    // 0x14073ada4: add rax, rsi
    rax = v7195;

    // 0x14073adb8: mov r8, qword ptr [rbp - 0x98]
    r8 = v4224;

    // 0x14073adbf: imul rcx, r8
    rcx = v7226;

    // 0x14073add7: mov r9, qword ptr [rbp - 8]
    r9 = v4333;

    // 0x14073addf: sub rcx, rax
    rcx = v7230;

    // 0x14073adef: mov r10, qword ptr [rbp - 0x90]
    r10 = v4688;

    // 0x14073adf6: imul rdx, r10
    rdx = v7268;

    // 0x14073adfa: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4886;

    // 0x14073ae01: add rsi, rcx
    rsi = t155;

    // 0x14073ae04: sub rsi, rdx
    rsi = t156;

    // 0x14073ae07: mov rdi, rsi
    rdi = v7292;

    // 0x14073ae14: add rsi, rdi
    rsi = t157;

    // 0x14073ae1b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4857;

    // 0x14073ae1f: imul rsi, rbx
    rsi = t158;

    // 0x14073ae26: sub rcx, rsi
    rcx = t159;

    // 0x14073ae33: add rdi, rcx
    rdi = t160;

    // 0x14073ae40: imul rcx, r8
    rcx = v7352;

    // 0x14073ae4b: add rcx, rax
    rcx = v7358;

    // 0x14073ae51: add rcx, rsi
    rcx = t161;

    // 0x14073ae5e: add rax, rcx
    rax = t162;

    // 0x14073ae65: add rax, rdi
    rax = v7392;

    // 0x14073ae79: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3586;

    // 0x14073ae80: imul rax, rcx
    rax = v7423;

    // 0x14073ae8e: imul rdx, rcx
    rdx = v7431;

    // 0x14073ae9f: imul rcx, r8
    rcx = v7439;

    // 0x14073aeb7: sub rdx, rsi
    rdx = v7451;

    // 0x14073aec7: imul rdi, r10
    rdi = v7483;

    // 0x14073aece: mov r8, rbx
    r8 = v7320;

    // 0x14073aed1: imul r8, rdx
    r8 = t163;

    // 0x14073aed5: sub rdx, r8
    rdx = t164;

    // 0x14073aed8: mov r10, r8
    r10 = v7505;

    // 0x14073aee5: add r8, rdx
    r8 = t165;

    // 0x14073aee8: imul r8, r14
    r8 = v7521;

    // 0x14073aeec: sub rdx, r8
    rdx = t166;

    // 0x14073aef9: add r9, rdx
    r9 = t167;

    // 0x14073af0a: add rax, rsi
    rax = v7563;

    // 0x14073af10: add rax, r10
    rax = t168;

    // 0x14073af13: add rax, r8
    rax = t169;

    // 0x14073af16: add rax, r9
    rax = v7595;

    // 0x14073af19: add rax, r15
    rax = t170;

    // 0x14073af26: add rcx, rax
    rcx = t171;

    // 0x14073af29: mov r12, r11
    r12 = v6724;

    // 0x14073af33: pop rbp
    rbp = v2057;

    // 0x1403bb136: mov rsp, r12
    rsp = v7629;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6739;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6752;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6765;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6778;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6972;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7009;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7038;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7108;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7207;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7663;

    // 0x14014ff7b: mov rax, rcx
    rax = v7657;

    // 0x14014ff88: mov r10, rsi
    r10 = v7791;

    // 0x14014ff8b: imul r10, r8
    r10 = t172;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7799;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t173;

    // 0x14014ff96: mov rcx, r10
    rcx = v7799;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t174;

    // 0x14014ff9d: shr rbx, cl
    rbx = t175;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7713;

    // 0x14014ffa3: xor rbx, r10
    rbx = t176;

    // 0x14014ffa6: imul rbx, r8
    rbx = t177;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t178;

    // 0x14014ffad: shl rax, 0x30
    rax = t179;

    // 0x14014ffb1: or rax, r9
    rax = t180;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t181;

    // 0x14014ffc9: neg rcx
    rcx = t182;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t183;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t184;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t185;

    // 0x14014fff8: imul rdx, rbx
    rdx = t186;

    // 0x140150003: sub r9, rdx
    r9 = t187;

    // 0x140150006: mov rdx, rax
    rdx = v7855;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t188;
    *(uint8_t*)0x7fff001fee4e = t189;
    *(uint8_t*)0x7fff001fee4d = t190;
    *(uint8_t*)0x7fff001fee4c = t191;
    *(uint8_t*)0x7fff001fee4b = t192;
    *(uint8_t*)0x7fff001fee4a = t193;
    *(uint8_t*)0x7fff001fee49 = t194;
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
    *(uint8_t*)0x7fff001fee77 = t195;
    *(uint8_t*)0x7fff001fee76 = t196;
    *(uint8_t*)0x7fff001fee75 = t197;
    *(uint8_t*)0x7fff001fee74 = t198;
    *(uint8_t*)0x7fff001fee73 = t199;
    *(uint8_t*)0x7fff001fee72 = t200;
    *(uint8_t*)0x7fff001fee71 = t201;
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
    *(uint8_t*)0x7fff001fee97 = t202;
    *(uint8_t*)0x7fff001fee96 = t203;
    *(uint8_t*)0x7fff001fee95 = t204;
    *(uint8_t*)0x7fff001fee94 = t205;
    *(uint8_t*)0x7fff001fee93 = t206;
    *(uint8_t*)0x7fff001fee92 = t207;
    *(uint8_t*)0x7fff001fee91 = t208;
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
    *(uint8_t*)0x7fff001feecf = t209;
    *(uint8_t*)0x7fff001feece = t210;
    *(uint8_t*)0x7fff001feecd = t211;
    *(uint8_t*)0x7fff001feecc = t212;
    *(uint8_t*)0x7fff001feecb = t213;
    *(uint8_t*)0x7fff001feeca = t214;
    *(uint8_t*)0x7fff001feec9 = t215;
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
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001fef2f = t223;
    *(uint8_t*)0x7fff001fef2e = t224;
    *(uint8_t*)0x7fff001fef2d = t225;
    *(uint8_t*)0x7fff001fef2c = t226;
    *(uint8_t*)0x7fff001fef2b = t227;
    *(uint8_t*)0x7fff001fef2a = t228;
    *(uint8_t*)0x7fff001fef29 = t229;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t230;
    *(uint8_t*)0x7fff001fef3e = t231;
    *(uint8_t*)0x7fff001fef3d = t232;
    *(uint8_t*)0x7fff001fef3c = t233;
    *(uint8_t*)0x7fff001fef3b = t234;
    *(uint8_t*)0x7fff001fef3a = t235;
    *(uint8_t*)0x7fff001fef39 = t236;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t237;
    *(uint8_t*)0x7fff001fef46 = t238;
    *(uint8_t*)0x7fff001fef45 = t239;
    *(uint8_t*)0x7fff001fef44 = t240;
    *(uint8_t*)0x7fff001fef43 = t241;
    *(uint8_t*)0x7fff001fef42 = t242;
    *(uint8_t*)0x7fff001fef41 = t243;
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
    *(uint8_t*)0x7fff001fef67 = t244;
    *(uint8_t*)0x7fff001fef66 = t245;
    *(uint8_t*)0x7fff001fef65 = t246;
    *(uint8_t*)0x7fff001fef64 = t247;
    *(uint8_t*)0x7fff001fef63 = t248;
    *(uint8_t*)0x7fff001fef62 = t249;
    *(uint8_t*)0x7fff001fef61 = t250;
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
    *(uint8_t*)0x7fff001fef97 = t251;
    *(uint8_t*)0x7fff001fef96 = t252;
    *(uint8_t*)0x7fff001fef95 = t253;
    *(uint8_t*)0x7fff001fef94 = t254;
    *(uint8_t*)0x7fff001fef93 = t255;
    *(uint8_t*)0x7fff001fef92 = t256;
    *(uint8_t*)0x7fff001fef91 = t257;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t258;
    *(uint8_t*)0x7fff001fef9e = t259;
    *(uint8_t*)0x7fff001fef9d = t260;
    *(uint8_t*)0x7fff001fef9c = t261;
    *(uint8_t*)0x7fff001fef9b = t262;
    *(uint8_t*)0x7fff001fef9a = t263;
    *(uint8_t*)0x7fff001fef99 = t264;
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
    *(uint8_t*)0x7fff001fefb7 = t265;
    *(uint8_t*)0x7fff001fefb6 = t266;
    *(uint8_t*)0x7fff001fefb5 = t267;
    *(uint8_t*)0x7fff001fefb4 = t268;
    *(uint8_t*)0x7fff001fefb3 = t269;
    *(uint8_t*)0x7fff001fefb2 = t270;
    *(uint8_t*)0x7fff001fefb1 = t271;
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

    // 0x1403da47a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f4b063: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f4b074: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140739fc1: push rbp
    *(uint8_t*)0x7fff001fee37 = t244;
    *(uint8_t*)0x7fff001fee36 = t245;
    *(uint8_t*)0x7fff001fee35 = t246;
    *(uint8_t*)0x7fff001fee34 = t247;
    *(uint8_t*)0x7fff001fee33 = t248;
    *(uint8_t*)0x7fff001fee32 = t249;
    *(uint8_t*)0x7fff001fee31 = t250;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140739fd0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x35;
    *(uint8_t*)0x7fff001fed86 = 0x6e;
    *(uint8_t*)0x7fff001fed85 = 0x49;
    *(uint8_t*)0x7fff001fed84 = 0xed;
    *(uint8_t*)0x7fff001fed83 = 0xa4;
    *(uint8_t*)0x7fff001fed82 = 0xa4;
    *(uint8_t*)0x7fff001fed81 = 0x5e;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x140739fdc: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t272;
    *(uint8_t*)0x7fff001fed46 = t273;
    *(uint8_t*)0x7fff001fed45 = t274;
    *(uint8_t*)0x7fff001fed44 = t275;
    *(uint8_t*)0x7fff001fed43 = t276;
    *(uint8_t*)0x7fff001fed42 = t277;
    *(uint8_t*)0x7fff001fed41 = t278;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x140739fe8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t279;
    *(uint8_t*)0x7fff001fedfe = t280;
    *(uint8_t*)0x7fff001fedfd = t281;
    *(uint8_t*)0x7fff001fedfc = t282;
    *(uint8_t*)0x7fff001fedfb = t283;
    *(uint8_t*)0x7fff001fedfa = t284;
    *(uint8_t*)0x7fff001fedf9 = t285;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x140739ff1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x140739ffd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t286;
    *(uint8_t*)0x7fff001fedee = t287;
    *(uint8_t*)0x7fff001feded = t288;
    *(uint8_t*)0x7fff001fedec = t289;
    *(uint8_t*)0x7fff001fedeb = t290;
    *(uint8_t*)0x7fff001fedea = t291;
    *(uint8_t*)0x7fff001fede9 = t292;
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x14073a009: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2857;

    // 0x14073a029: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t293;
    *(uint8_t*)0x7fff001fed66 = t294;
    *(uint8_t*)0x7fff001fed65 = t295;
    *(uint8_t*)0x7fff001fed64 = t296;
    *(uint8_t*)0x7fff001fed63 = t297;
    *(uint8_t*)0x7fff001fed62 = t298;
    *(uint8_t*)0x7fff001fed61 = t299;
    *(uint64_t*)0x7fff001fed60 = v2874;

    // 0x14073a049: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xb4f01cab9b783160;

    // 0x14073a04f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2917;

    // 0x14073a095: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t300;
    *(uint8_t*)0x7fff001fedc6 = t301;
    *(uint8_t*)0x7fff001fedc5 = t302;
    *(uint8_t*)0x7fff001fedc4 = t303;
    *(uint8_t*)0x7fff001fedc3 = t304;
    *(uint8_t*)0x7fff001fedc2 = t305;
    *(uint8_t*)0x7fff001fedc1 = t306;
    *(uint64_t*)0x7fff001fedc0 = v2992;

    // 0x14073a0a1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3005;

    // 0x14073a0ad: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t307;
    *(uint8_t*)0x7fff001fed1e = t308;
    *(uint8_t*)0x7fff001fed1d = t309;
    *(uint8_t*)0x7fff001fed1c = t310;
    *(uint8_t*)0x7fff001fed1b = t311;
    *(uint8_t*)0x7fff001fed1a = t312;
    *(uint8_t*)0x7fff001fed19 = t313;
    *(uint64_t*)0x7fff001fed18 = v3018;

    // 0x14073a0bc: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t314;
    *(uint8_t*)0x7fff001fedde = t315;
    *(uint8_t*)0x7fff001feddd = t316;
    *(uint8_t*)0x7fff001feddc = t317;
    *(uint8_t*)0x7fff001feddb = t318;
    *(uint8_t*)0x7fff001fedda = t319;
    *(uint8_t*)0x7fff001fedd9 = t320;
    *(uint64_t*)0x7fff001fedd8 = v3031;

    // 0x14073a0c8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t321;
    *(uint8_t*)0x7fff001fedd6 = t322;
    *(uint8_t*)0x7fff001fedd5 = t323;
    *(uint8_t*)0x7fff001fedd4 = t324;
    *(uint8_t*)0x7fff001fedd3 = t325;
    *(uint8_t*)0x7fff001fedd2 = t326;
    *(uint8_t*)0x7fff001fedd1 = t327;
    *(uint64_t*)0x7fff001fedd0 = v3044;

    // 0x14073a0d4: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t328;
    *(uint8_t*)0x7fff001fed06 = t329;
    *(uint8_t*)0x7fff001fed05 = t330;
    *(uint8_t*)0x7fff001fed04 = t331;
    *(uint8_t*)0x7fff001fed03 = t332;
    *(uint8_t*)0x7fff001fed02 = t333;
    *(uint8_t*)0x7fff001fed01 = t334;
    *(uint64_t*)0x7fff001fed00 = v3057;

    // 0x14073a0e3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t335;
    *(uint8_t*)0x7fff001fed96 = t336;
    *(uint8_t*)0x7fff001fed95 = t337;
    *(uint8_t*)0x7fff001fed94 = t338;
    *(uint8_t*)0x7fff001fed93 = t339;
    *(uint8_t*)0x7fff001fed92 = t340;
    *(uint8_t*)0x7fff001fed91 = t341;
    *(uint64_t*)0x7fff001fed90 = v3070;

    // 0x14073a0f2: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t342;
    *(uint8_t*)0x7fff001fecfe = t343;
    *(uint8_t*)0x7fff001fecfd = t344;
    *(uint8_t*)0x7fff001fecfc = t345;
    *(uint8_t*)0x7fff001fecfb = t346;
    *(uint8_t*)0x7fff001fecfa = t347;
    *(uint8_t*)0x7fff001fecf9 = t348;
    *(uint64_t*)0x7fff001fecf8 = v3083;

    // 0x14073a111: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1ed96a94cb4051f7;

    // 0x14073a124: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1ed96a94cb4051f8;

    // 0x14073a12a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3131;

    // 0x14073a1f0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3349;

    // 0x14073a204: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3098;

    // 0x14073a216: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x14073a243: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3460;

    // 0x14073a28c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073a292: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3562;

    // 0x14073a2b4: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v2970;

    // 0x14073a2cf: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3628;

    // 0x14073a2f2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3679;

    // 0x14073a33a: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3586;

    // 0x14073a351: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xec;
    *(uint64_t*)0x7fff001fed28 = v3805;

    // 0x14073a3d6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x14;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v3944;

    // 0x14073a4a7: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3;
    *(uint64_t*)0x7fff001fed58 = v4184;

    // 0x14073a4cd: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4224;

    // 0x14073a51c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x768416838b60e47b;

    // 0x14073a52f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4333;

    // 0x14073a562: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xd5;
    *(uint8_t*)0x7fff001fed3e = 0x4d;
    *(uint8_t*)0x7fff001fed3d = 0xd3;
    *(uint8_t*)0x7fff001fed3c = 0x91;
    *(uint8_t*)0x7fff001fed3b = 0xc6;
    *(uint8_t*)0x7fff001fed3a = 0x79;
    *(uint8_t*)0x7fff001fed39 = 0x4d;
    *(uint64_t*)0x7fff001fed38 = v4404;

    // 0x14073a58f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x73d8ada375ee2764;

    // 0x14073a592: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xf4;
    *(uint8_t*)0x7fff001fedbe = 0xbd;
    *(uint8_t*)0x7fff001fedbd = 0xc3;
    *(uint8_t*)0x7fff001fedbc = 0xe3;
    *(uint8_t*)0x7fff001fedbb = 0x28;
    *(uint8_t*)0x7fff001fedba = 0xf3;
    *(uint8_t*)0x7fff001fedb9 = 0x27;
    *(uint64_t*)0x7fff001fedb8 = v3844;

    // 0x14073a650: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4688;

    // 0x14073a6ac: cmp r12, rcx
    *(bytes<0>*)<sym> = t349;

    // 0x14073a6df: movzx ecx, sil
    *(bytes<0>*)<sym> = t350;
    *(bytes<0>*)<sym> = t351;

    // 0x14073a6e3: and edx, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x14073a6e5: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t353;
    *(uint8_t*)0x7fff001fee16 = t354;
    *(uint8_t*)0x7fff001fee15 = t355;
    *(uint8_t*)0x7fff001fee14 = t356;
    *(uint8_t*)0x7fff001fee13 = t357;
    *(uint8_t*)0x7fff001fee12 = t358;
    *(uint8_t*)0x7fff001fee11 = t359;
    *(uint64_t*)0x7fff001fee10 = v4857;

    // 0x14073a6f3: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t360;
    *(uint8_t*)0x7fff001fed6e = t361;
    *(uint8_t*)0x7fff001fed6d = t362;
    *(uint8_t*)0x7fff001fed6c = t363;
    *(uint8_t*)0x7fff001fed6b = t364;
    *(uint8_t*)0x7fff001fed6a = t365;
    *(uint8_t*)0x7fff001fed69 = t366;
    *(uint64_t*)0x7fff001fed68 = v4886;

    // 0x14073a7e7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5164;

    // 0x14073a80b: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5045;

    // 0x14073a840: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeca959e6801cd0d9;

    // 0x14073a87b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x9b;
    *(uint8_t*)0x7fff001fee1e = 0x12;
    *(uint8_t*)0x7fff001fee1d = 0x9d;
    *(uint8_t*)0x7fff001fee1c = 0x82;
    *(uint8_t*)0x7fff001fee1b = 0x17;
    *(uint8_t*)0x7fff001fee1a = 0xbd;
    *(uint8_t*)0x7fff001fee19 = 0xad;
    *(uint64_t*)0x7fff001fee18 = v5355;

    // 0x14073a8a5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t367;
    *(uint8_t*)0x7fff001fed76 = t368;
    *(uint8_t*)0x7fff001fed75 = t369;
    *(uint8_t*)0x7fff001fed74 = t370;
    *(uint8_t*)0x7fff001fed73 = t371;
    *(uint8_t*)0x7fff001fed72 = t372;
    *(uint8_t*)0x7fff001fed71 = t373;
    *(uint64_t*)0x7fff001fed70 = v5423;

    // 0x14073a970: cmp rdi, rdx
    *(bytes<0>*)<sym> = t374;

    // 0x14073a973: adc eax, esi
    *(bytes<0>*)<sym> = t375;

    // 0x14073aa1f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t376;
    *(uint8_t*)0x7fff001fee0e = t377;
    *(uint8_t*)0x7fff001fee0d = t378;
    *(uint8_t*)0x7fff001fee0c = t379;
    *(uint8_t*)0x7fff001fee0b = t380;
    *(uint8_t*)0x7fff001fee0a = t381;
    *(uint8_t*)0x7fff001fee09 = t382;
    *(uint64_t*)0x7fff001fee08 = v5883;

    // 0x14073aa2e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5904;

    // 0x14073aa5f: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t383;
    *(uint8_t*)0x7fff001fedfe = t384;
    *(uint8_t*)0x7fff001fedfd = t385;
    *(uint8_t*)0x7fff001fedfc = t386;
    *(uint8_t*)0x7fff001fedfb = t387;
    *(uint8_t*)0x7fff001fedfa = t388;
    *(uint8_t*)0x7fff001fedf9 = t389;
    *(uint64_t*)0x7fff001fedf8 = v5949;

    // 0x14073aa84: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t390;
    *(uint8_t*)0x7fff001fedd6 = t391;
    *(uint8_t*)0x7fff001fedd5 = t392;
    *(uint8_t*)0x7fff001fedd4 = t393;
    *(uint8_t*)0x7fff001fedd3 = t394;
    *(uint8_t*)0x7fff001fedd2 = t395;
    *(uint8_t*)0x7fff001fedd1 = t396;
    *(uint64_t*)0x7fff001fedd0 = v6023;

    // 0x14073aabc: cmp esi, edx
    *(bytes<0>*)<sym> = 0x1ffff80;

    // 0x14073aac3: cmp esi, edi
    *(bytes<0>*)<sym> = 0x1ffff80;

    // 0x14073aaf3: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6021;

    // 0x14073aafd: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6225;

    // 0x14073ab0f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6257;

    // 0x14073ab5e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t397;
    *(uint8_t*)0x7fff001fedee = t398;
    *(uint8_t*)0x7fff001feded = t399;
    *(uint8_t*)0x7fff001fedec = t400;
    *(uint8_t*)0x7fff001fedeb = t401;
    *(uint8_t*)0x7fff001fedea = t402;
    *(uint8_t*)0x7fff001fede9 = t403;
    *(uint64_t*)0x7fff001fede8 = v6363;

    // 0x14073ab69: mov eax, r14d
    *(bytes<0>*)<sym> = t404;

    // 0x14073ab73: lea edi, [r15 + r14]
    *(bytes<0>*)<sym> = t404;

    // 0x14073ab83: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t405;
    *(uint8_t*)0x7fff001fedc6 = t406;
    *(uint8_t*)0x7fff001fedc5 = t407;
    *(uint8_t*)0x7fff001fedc4 = t408;
    *(uint8_t*)0x7fff001fedc3 = t409;
    *(uint8_t*)0x7fff001fedc2 = t410;
    *(uint8_t*)0x7fff001fedc1 = t411;
    *(uint64_t*)0x7fff001fedc0 = v6411;

    // 0x14073ab8b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t412;
    *(uint8_t*)0x7fff001fee26 = t413;
    *(uint8_t*)0x7fff001fee25 = t414;
    *(uint8_t*)0x7fff001fee24 = t415;
    *(uint8_t*)0x7fff001fee23 = t416;
    *(uint8_t*)0x7fff001fee22 = t417;
    *(uint8_t*)0x7fff001fee21 = t418;
    *(uint64_t*)0x7fff001fee20 = v6430;

    // 0x14073ab8f: mov ebx, r14d
    *(bytes<0>*)<sym> = t404;

    // 0x14073ab92: and ebx, r11d
    *(bytes<0>*)<sym> = t419;

    // 0x14073ab95: and edx, r11d
    *(bytes<0>*)<sym> = t420;

    // 0x14073aba9: mov r9d, r13d
    *(bytes<0>*)<sym> = t421;

    // 0x14073abac: and r9d, r11d
    *(bytes<0>*)<sym> = t422;

    // 0x14073abaf: lea r10d, [rax + r13]
    *(bytes<0>*)<sym> = t421;

    // 0x14073abb3: or r13d, eax
    *(bytes<0>*)<sym> = t421;

    // 0x14073abb8: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073abc0: cmp edi, edx
    *(bytes<0>*)<sym> = t423;

    // 0x14073abcb: and edx, r11d
    *(bytes<0>*)<sym> = t424;

    // 0x14073abd1: sub r10d, ebx
    *(bytes<0>*)<sym> = t425;

    // 0x14073abd4: and r11d, r10d
    *(bytes<0>*)<sym> = t426;

    // 0x14073abe6: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6609;

    // 0x14073abed: or r10d, r14d
    *(bytes<0>*)<sym> = t427;

    // 0x14073abf2: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073ac0d: mov qword ptr [r15 + r9], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6656;

    // 0x14073ac16: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14073ac27: cmp r11d, edx
    *(bytes<0>*)<sym> = t428;

    // 0x14073ac38: mov qword ptr [r11], r15
    *(uint8_t*)0x7fff001fee47 = t429;
    *(uint8_t*)0x7fff001fee46 = t430;
    *(uint8_t*)0x7fff001fee45 = t431;
    *(uint8_t*)0x7fff001fee44 = t432;
    *(uint8_t*)0x7fff001fee43 = t433;
    *(uint8_t*)0x7fff001fee42 = t434;
    *(uint8_t*)0x7fff001fee41 = t435;
    *(uint64_t*)0x7fff001fee40 = v6726;

    // 0x14073ac3f: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t436;
    *(uint8_t*)0x7fff001fee4e = t437;
    *(uint8_t*)0x7fff001fee4d = t438;
    *(uint8_t*)0x7fff001fee4c = t439;
    *(uint8_t*)0x7fff001fee4b = t440;
    *(uint8_t*)0x7fff001fee4a = t441;
    *(uint8_t*)0x7fff001fee49 = t442;
    *(uint64_t*)0x7fff001fee48 = v6739;

    // 0x14073ac47: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t443;
    *(uint8_t*)0x7fff001fee76 = t444;
    *(uint8_t*)0x7fff001fee75 = t445;
    *(uint8_t*)0x7fff001fee74 = t446;
    *(uint8_t*)0x7fff001fee73 = t447;
    *(uint8_t*)0x7fff001fee72 = t448;
    *(uint8_t*)0x7fff001fee71 = t449;
    *(uint64_t*)0x7fff001fee70 = v6752;

    // 0x14073ac4f: mov qword ptr [r11 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6765;

    // 0x14073ac57: mov qword ptr [r11 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t450;
    *(uint8_t*)0x7fff001feece = t451;
    *(uint8_t*)0x7fff001feecd = t452;
    *(uint8_t*)0x7fff001feecc = t453;
    *(uint8_t*)0x7fff001feecb = t454;
    *(uint8_t*)0x7fff001feeca = t455;
    *(uint8_t*)0x7fff001feec9 = t456;
    *(uint64_t*)0x7fff001feec8 = v6778;

    // 0x14073ac61: add r13d, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x14073ac64: neg r13d
    *(bytes<0>*)<sym> = t458;

    // 0x14073ac69: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = t459;

    // 0x14073ac73: and ecx, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x14073ac75: or ecx, eax
    *(bytes<0>*)<sym> = t461;

    // 0x14073ac77: add ecx, r10d
    *(bytes<0>*)<sym> = t462;

    // 0x14073ac7e: add eax, r14d
    *(bytes<0>*)<sym> = t427;

    // 0x14073ac84: sub eax, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x14073acd1: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t464;
    *(uint8_t*)0x7fff001fef2e = t465;
    *(uint8_t*)0x7fff001fef2d = t466;
    *(uint8_t*)0x7fff001fef2c = t467;
    *(uint8_t*)0x7fff001fef2b = t468;
    *(uint8_t*)0x7fff001fef2a = t469;
    *(uint8_t*)0x7fff001fef29 = t470;
    *(uint64_t*)0x7fff001fef28 = v6972;

    // 0x14073acfb: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7009;

    // 0x14073ad14: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7038;

    // 0x14073ad5b: mov qword ptr [r11 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t471;
    *(uint8_t*)0x7fff001fef9e = t472;
    *(uint8_t*)0x7fff001fef9d = t473;
    *(uint8_t*)0x7fff001fef9c = t474;
    *(uint8_t*)0x7fff001fef9b = t475;
    *(uint8_t*)0x7fff001fef9a = t476;
    *(uint8_t*)0x7fff001fef99 = t477;
    *(uint64_t*)0x7fff001fef98 = v7108;

    // 0x14073ada7: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t478;
    *(uint8_t*)0x7fff001fefb6 = t479;
    *(uint8_t*)0x7fff001fefb5 = t480;
    *(uint8_t*)0x7fff001fefb4 = t481;
    *(uint8_t*)0x7fff001fefb3 = t482;
    *(uint8_t*)0x7fff001fefb2 = t483;
    *(uint8_t*)0x7fff001fefb1 = t484;
    *(uint64_t*)0x7fff001fefb0 = v7207;

    // 0x14073ae68: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t485;
    *(uint8_t*)0x7fff001fefde = t486;
    *(uint8_t*)0x7fff001fefdd = t487;
    *(uint8_t*)0x7fff001fefdc = t488;
    *(uint8_t*)0x7fff001fefdb = t489;
    *(uint8_t*)0x7fff001fefda = t490;
    *(uint8_t*)0x7fff001fefd9 = t491;
    *(uint64_t*)0x7fff001fefd8 = v7404;

    // 0x1403bb139: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x1403bb13e;

    // 0x1403bb146: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x1403bb14a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t492;
    *(uint8_t*)0x7fff001feff6 = t493;
    *(uint8_t*)0x7fff001feff5 = t494;
    *(uint8_t*)0x7fff001feff4 = t495;
    *(uint8_t*)0x7fff001feff3 = t496;
    *(uint8_t*)0x7fff001feff2 = t497;
    *(uint8_t*)0x7fff001feff1 = t498;
    *(uint64_t*)0x7fff001feff0 = v7669;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t499;
    *(uint8_t*)0x7fff001fefee = t500;
    *(uint8_t*)0x7fff001fefed = t501;
    *(uint8_t*)0x7fff001fefec = t502;
    *(uint8_t*)0x7fff001fefeb = t503;
    *(uint8_t*)0x7fff001fefea = t504;
    *(uint8_t*)0x7fff001fefe9 = t505;
    *(uint64_t*)0x7fff001fefe8 = v7677;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t506;
    *(uint8_t*)0x7fff001fefe6 = t507;
    *(uint8_t*)0x7fff001fefe5 = t508;
    *(uint8_t*)0x7fff001fefe4 = t509;
    *(uint8_t*)0x7fff001fefe3 = t510;
    *(uint8_t*)0x7fff001fefe2 = t511;
    *(uint8_t*)0x7fff001fefe1 = t512;
    *(uint64_t*)0x7fff001fefe0 = v7709;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7707;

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
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;
```
