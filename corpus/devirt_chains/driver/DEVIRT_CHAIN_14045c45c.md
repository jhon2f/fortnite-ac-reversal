# Devirtualized pseudocode — chain driver_14045c45c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045c45c` |
| seed | `0x93f56c3399a4abb0` |
| insns_emulated | `3847` |
| expected_insns | `1171` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc639994abd06d73` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1082 |
| raw mem_writes | 6740 |
| stmts after lifting | 2678 |
| constant-only writes before fold | 1369 |
| constant-only writes after fold  | 1369 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 758 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0xc639994abd05907
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc639994abd06d75
```

## CSE common sub-expressions

```
    t1 = (v2860 - v2807)
    t2 = (v2951 * v2949)
    t3 = (v2968 + v2953)
    t4 = (v2953 + v2057)
    t5 = (v3172 + v2862)
    t6 = (v3182 + v2807)
    t7 = (v3228 + v2862)
    t8 = (v3238 + v2807)
    t9 = (v2862 + v3297)
   t10 = (v3307 + v3254)
   t11 = (v3355 - v3060)
   t12 = (v3172 + v3357)
   t13 = (v3182 + v3060)
   t14 = (v3228 + v3357)
   t15 = (v3238 + v3060)
   t16 = (v3297 + v3357)
   t17 = (v3307 + v3060)
   t18 = (v3516 - v3509)
   t19 = (v3526 + v3518)
   t20 = (v3509 + v3060)
   t21 = (v3540 + v3536)
   t22 = (v3586 - v3579)
   t23 = (v3596 + v3588)
   t24 = (v3579 + v3060)
   t25 = (v3610 + v3606)
   t26 = (v3635 - v3628)
   t27 = (v3645 + v3637)
   t28 = (v3628 + v3060)
   t29 = (v3659 + v3655)
   t30 = (v3357 - v3677)
   t31 = (v3692 + v3684)
   t32 = (v3677 + v3060)
   t33 = (v3706 + v3702)
   t34 = (v3934 & v3921)
   t35 = (v3945 & v3921)
   t36 = (v3060 >> 0x25)
   t37 = zext<?>(v3995)
   t38 = (v3996 << 0x25)
   t39 = (v3947 - v3893)
   t40 = (v4032 + v4025)
   t41 = (v4042 - v3965)
   t42 = (v4058 + v3965)
   t43 = (v4070 + v2782)
   t44 = (v4330 + 0xfffffffffffffe50)
   t45 = -(v4070)
   t46 = (v5494 ^ v5490)
   t47 = (v5496 * v5490)
   t48 = (v5507 >> 0x3c)
   t49 = (v5516 >> 0x20)
   t50 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
   t51 = (v5525 ^ v5503)
   t52 = (v5541 ^ v5539)
   t53 = (v5543 * v5539)
   t54 = (v5554 >> 0x3c)
   t55 = (v5563 >> 0x20)
   t56 = (v5565 >> (zext<64>(extract<7:0>(v5556)) & 0x3f))
   t57 = (v5532 * v5490)
   t58 = (v5572 ^ v5550)
   t59 = (v5583 * v5539)
   t60 = (v5590 ^ v5579)
   t61 = concat(0x0, ((v5690 == 0) ? 0x1 : 0x0))
   t62 = concat(0x0, ((v5690 == 1) ? 0x1 : 0x0))
   t63 = (v5722 ^ v5720)
   t64 = (v5724 * v5720)
   t65 = (v5735 >> 0x3c)
   t66 = (v5744 >> 0x20)
   t67 = (v5746 >> (zext<64>(extract<7:0>(v5737)) & 0x3f))
   t68 = (v5753 ^ v5731)
   t69 = (v5760 * v5720)
   t70 = (v5767 ^ v5579)
   t71 = concat(0x0, ((v5793 == 0) ? 0x1 : 0x0))
   t72 = concat(0x0, ((v5793 == 1) ? 0x1 : 0x0))
   t73 = (v5816 ^ v5814)
   t74 = (v5820 * v5814)
   t75 = (v5831 >> 0x3c)
   t76 = (v5840 >> 0x20)
   t77 = (v5842 >> (zext<64>(extract<7:0>(v5833)) & 0x3f))
   t78 = (v5849 ^ v5827)
   t79 = (v5856 * v5814)
   t80 = zext<?>(v5867)
   t81 = concat(extract<63:8>(v5868), (((v5690 == 1) ? 0x1 : 0x0) & ((v5793 == 1) ? 0x1 : 0x0)))
   t82 = concat(extract<63:8>(v5868), ((((v5690 == 1) ? 0x1 : 0x0) & ((v5793 == 1) ? 0x1 : 0x0)) & 0x1))
   t83 = (v5863 ^ v5579)
   t84 = concat(0x0, ((v5913 == 0) ? 0x1 : 0x0))
   t85 = concat(0x0, ((v5913 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5930)
   t87 = (v5942 ^ v5940)
   t88 = (v5944 * v5940)
   t89 = (v5955 >> 0x3c)
   t90 = (v5964 >> 0x20)
   t91 = (v5966 >> (zext<64>(extract<7:0>(v5957)) & 0x3f))
   t92 = (v5973 ^ v5951)
   t93 = (v5980 * v5940)
   t94 = (v5987 ^ v5579)
   t95 = (v6019 + v5991)
   t96 = (v6021 + v6011)
   t97 = (v6043 ^ v6039)
   t98 = (v6045 * v6039)
   t99 = (v6056 >> 0x3c)
  t100 = (v6065 >> 0x20)
  t101 = (v6067 >> (zext<64>(extract<7:0>(v6058)) & 0x3f))
  t102 = (v6074 ^ v6052)
  t103 = (v6090 ^ v6088)
  t104 = (v6092 * v6088)
  t105 = (v6103 >> 0x3c)
  t106 = (v6112 >> 0x20)
  t107 = (v6114 >> (zext<64>(extract<7:0>(v6105)) & 0x3f))
  t108 = (v6081 * v6039)
  t109 = (v6121 ^ v6099)
  t110 = (v6132 * v6088)
  t111 = (v6139 ^ v6128)
  t112 = (v6152 ^ v6150)
  t113 = (v6154 * v6150)
  t114 = (v6165 >> 0x3c)
  t115 = (v6174 >> 0x20)
  t116 = (v6176 >> (zext<64>(extract<7:0>(v6167)) & 0x3f))
  t117 = (v6190 ^ v6143)
  t118 = (v6183 ^ v6161)
  t119 = (v6199 * v6150)
  t120 = (v6206 ^ v6128)
  t121 = (v6217 ^ v6210)
  t122 = zext<?>(v6229)
  t123 = zext<?>(v6232)
  t124 = (v6251 * v6233)
  t125 = (v5657 + v6253)
  t126 = (v6307 - v6294)
  t127 = (v6226 | v6192)
  t128 = concat(0x0, ((v6339 == 1) ? 0x1 : 0x0))
  t129 = (v6356 ^ v6354)
  t130 = (v6360 * v6354)
  t131 = (v6371 >> 0x3c)
  t132 = (v6380 >> 0x20)
  t133 = (v6382 >> (zext<64>(extract<7:0>(v6373)) & 0x3f))
  t134 = (v6389 ^ v6367)
  t135 = (v6396 * v6354)
  t136 = concat(0x0, (((v6339 == 1) ? 0x1 : 0x0) & 0x1))
  t137 = (v6403 ^ v6128)
  t138 = (v6421 ^ v6414)
  t139 = concat(0x0, ((v6435 == 1) ? 0x1 : 0x0))
  t140 = (v6454 ^ v6452)
  t141 = (v6456 * v6452)
  t142 = (v6467 >> 0x3c)
  t143 = (v6476 >> 0x20)
  t144 = (v6478 >> (zext<64>(extract<7:0>(v6469)) & 0x3f))
  t145 = zext<?>(v6493)
  t146 = zext<?>(v6496)
  t147 = (v6485 ^ v6463)
  t148 = (v6515 * v6452)
  t149 = (v6522 ^ v6128)
  t150 = (v6552 - v6279)
  t151 = (v6554 - v6330)
  t152 = (v6570 + v6562)
  t153 = (v6572 * v6497)
  t154 = (v6294 + v6330)
  t155 = (v6584 + v6580)
  t156 = (v6600 - v6592)
  t157 = (v6614 ^ v6610)
  t158 = (v6616 * v6610)
  t159 = (v6627 >> 0x3c)
  t160 = (v6636 >> 0x20)
  t161 = (v6638 >> (zext<64>(extract<7:0>(v6629)) & 0x3f))
  t162 = (v6654 ^ v6652)
  t163 = (v6658 * v6652)
  t164 = (v6669 >> 0x3c)
  t165 = (v6678 >> 0x20)
  t166 = (v6680 >> (zext<64>(extract<7:0>(v6671)) & 0x3f))
  t167 = (v6645 ^ v6623)
  t168 = (v6694 * v6610)
  t169 = (v6687 ^ v6665)
  t170 = (v6705 * v6652)
  t171 = (v6701 ^ v6712)
  t172 = (v6723 ^ v6716)
  t173 = (v6734 ^ v6732)
  t174 = (v6736 * v6732)
  t175 = (v6747 >> 0x3c)
  t176 = (v6756 >> 0x20)
  t177 = (v6758 >> (zext<64>(extract<7:0>(v6749)) & 0x3f))
  t178 = (v6765 ^ v6743)
  t179 = (v6772 * v6732)
  t180 = (v6779 ^ v6712)
  t181 = (v6790 ^ v6783)
  t182 = (v6792 | v6725)
  t183 = concat(extract<63:8>(v6842), ((v6847 == 1) ? 0x1 : 0x0))
  t184 = (v6853 ^ v6851)
  t185 = (v6855 * v6851)
  t186 = (v6866 >> 0x3c)
  t187 = (v6875 >> 0x20)
  t188 = (v6877 >> (zext<64>(extract<7:0>(v6868)) & 0x3f))
  t189 = (v6884 ^ v6862)
  t190 = (v6891 * v6851)
  t191 = concat(extract<63:8>(v6842), (((v6847 == 1) ? 0x1 : 0x0) & 0x1))
  t192 = (v6898 ^ v6712)
  t193 = concat(0x0, ((v6924 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v6937)
  t195 = zext<?>(v6940)
  t196 = (v6952 ^ v6950)
  t197 = (v6954 * v6950)
  t198 = (v6965 >> 0x3c)
  t199 = (v6974 >> 0x20)
  t200 = (v6976 >> (zext<64>(extract<7:0>(v6967)) & 0x3f))
  t201 = (v6983 ^ v6961)
  t202 = (v6990 * v6950)
  t203 = (v6997 ^ v6712)
  t204 = (v7018 - v6279)
  t205 = (v7020 - v6330)
  t206 = (v7028 - v6838)
  t207 = (v7036 - v6580)
  t208 = (v7052 + v7044)
  t209 = (v7083 + v6253)
  t210 = (v7091 + v6330)
  t211 = (v7099 + v6580)
  t212 = (v7107 + v6838)
  t213 = (v7123 + v7115)
  t214 = (v7054 * v6948)
  t215 = (v7125 + v7146)
  t216 = (v7169 * v7171)
  t217 = (v7179 * v7177)
  t218 = (v7185 * v7171)
  t219 = (v7215 + v7181)
  t220 = (v7173 + v7230)
  t221 = (v7192 - v7230)
  t222 = (v7181 - v7230)
  t223 = (v7258 + v7250)
  t224 = (v7242 * v6233)
  t225 = (v7234 + v7278)
  t226 = (v7290 - v7278)
  t227 = (v7300 - v7278)
  t228 = (v7312 | v7314)
  t229 = (v7292 * v7316)
  t230 = (v7282 + v7323)
  t231 = (v7302 - v7323)
  t232 = (v7343 | v6825)
  t233 = (v7335 * v7345)
  t234 = (v7352 + v7327)
  t235 = zext<?>(v7390)
  t236 = concat(extract<63:8>(v7391), (((v5913 == 0) ? 0x1 : 0x0) | ((v5793 == 0) ? 0x1 : 0x0)))
  t237 = (v7404 | v7393)
  t238 = (v7356 | v7314)
  t239 = (v7411 | v7425)
  t240 = (v7427 | v7310)
  t241 = (v7434 | v7418)
  t242 = (v7450 * v7443)
  t243 = (v7456 + v7452)
  t244 = (v7458 * v3060)
  t245 = (v7481 | v7483)
  t246 = (v6930 + v7483)
  t247 = (v7492 - v7485)
  t248 = zext<?>(v7504)
  t249 = concat(extract<63:8>(v7505), ((v5690 == 0) ? 0x1 : 0x0))
  t250 = concat(extract<63:8>(v7505), (((v5690 == 0) ? 0x1 : 0x0) | (((v5913 == 0) ? 0x1 : 0x0) | ((v5793 == 0) ? 0x1 : 0x0))))
  t251 = concat(extract<63:8>(v7505), ((((v5690 == 0) ? 0x1 : 0x0) | (((v5913 == 0) ? 0x1 : 0x0) | ((v5793 == 0) ? 0x1 : 0x0))) & 0x20))
  t252 = (v7541 * v2794)
  t253 = (v7558 | v7441)
  t254 = zext<?>(v7579)
  t255 = (v7580 | v7560)
  t256 = (v7600 * v7593)
  t257 = (v7602 + v7543)
  t258 = (v7625 * v7627)
  t259 = (v7627 * v7633)
  t260 = (v7641 & v7639)
  t261 = (v7494 & v7639)
  t262 = (v7483 >> 0x26)
  t263 = zext<?>(v7673)
  t264 = zext<?>(v7689)
  t265 = (v7496 & v7639)
  t266 = zext<?>(v7713)
  t267 = (v7714 << 0x26)
  t268 = (v7722 | v7698)
  t269 = (v7736 * v7729)
  t270 = (v7729 + v7635)
  t271 = (v7738 + v7635)
  t272 = (v7752 * v3077)
  t273 = (v7629 + v7765)
  t274 = (v7744 - v7765)
  t275 = (v7759 - v7765)
  t276 = (v7777 * v7793)
  t277 = (v7769 + v7795)
  t278 = (v7785 - v7795)
  t279 = (v7807 * v7815)
  t280 = (v7817 + v7799)
  t281 = (v7921 * v7345)
  t282 = (v7539 * v7945)
  t283 = (v7949 + v7943)
  t284 = (v7961 * v7943)
  t285 = (v7969 * v7945)
  t286 = (v7963 + v7976)
  t287 = (v7980 * v7793)
  t288 = (v7953 + v7988)
  t289 = (v7976 - v7988)
  t290 = (v8000 * v7815)
  t291 = (v8008 + v7992)
  t292 = (v7593 * v2989)
  t293 = (v8031 + v7543)
  t294 = zext<?>(v8138)
  t295 = concat(extract<63:8>(v8139), (((v5913 == 1) ? 0x1 : 0x0) & ((v5793 == 1) ? 0x1 : 0x0)))
  t296 = concat(extract<63:8>(v8139), ((((v5913 == 1) ? 0x1 : 0x0) & ((v5793 == 1) ? 0x1 : 0x0)) & 0x1))
  t297 = zext<?>(v8156)
  t298 = zext<?>(v8161)
  t299 = zext<?>(v8169)
  t300 = zext<?>(v8179)
  t301 = zext<?>(v8189)
  t302 = (v8190 * v8067)
  t303 = extract<127:64>((zext<?>(v8190) * 0x63a3cc9974937eb8))
  t304 = (v8201 + v2905)
  t305 = ((v8206 + v2924) + zext<?>(v8216))
  t306 = (v8247 - v8087)
  t307 = concat(extract<63:8>(v8157), 0x0)
  t308 = (v8268 | v6334)
  t309 = concat(extract<63:8>(v8214), ((v8275 == 0) ? 0x1 : 0x0))
  t310 = concat(extract<63:8>(v8408), (v7578 & 0x20))
  t311 = zext<?>(v8418)
  t312 = zext<?>(v8422)
  t313 = zext<?>(v8425)
  t314 = (v8426 | v7345)
  t315 = (v8433 * v8249)
  t316 = (v8440 + v8087)
  t317 = (v8477 * v8485)
  t318 = (v8491 - v8487)
  t319 = (v8501 + v8493)
  t320 = (v8503 * v8187)
  t321 = (v7010 - v8487)
  t322 = (v8515 - v8511)
  t323 = (v8531 + v8523)
  t324 = (v8487 + v7064)
  t325 = (v8541 + v8511)
  t326 = (v8557 + v8549)
  t327 = (v8533 * v8177)
  t328 = (v8559 + v8567)
  t329 = (v8592 + v5991)
  t330 = (v8643 * v8485)
  t331 = (v8637 - v8651)
  t332 = (v8663 + v8655)
  t333 = (v8655 - v8673)
  t334 = (v8685 + v8677)
  t335 = (v8687 * v8187)
  t336 = (v8677 - v8695)
  t337 = (v8707 + v8699)
  t338 = (v8699 - v8717)
  t339 = (v8731 + v8729)
  t340 = (v8733 * v8177)
  t341 = (v8745 + v8651)
  t342 = (v8753 + v8673)
  t343 = (v8761 + v8695)
  t344 = (v8769 + v8717)
  t345 = (v8777 + v8741)
  t346 = (v8793 + v8785)
  t347 = (v8795 + v7150)
  t348 = zext<?>(v8893)
  t349 = extract<63:56>(v2048)
  t350 = extract<55:48>(v2048)
  t351 = extract<47:40>(v2048)
  t352 = extract<39:32>(v2048)
  t353 = extract<31:24>(v2048)
  t354 = extract<23:16>(v2048)
  t355 = extract<15:8>(v2048)
  t356 = extract<63:56>(v2050)
  t357 = extract<55:48>(v2050)
  t358 = extract<47:40>(v2050)
  t359 = extract<39:32>(v2050)
  t360 = extract<31:24>(v2050)
  t361 = extract<23:16>(v2050)
  t362 = extract<15:8>(v2050)
  t363 = extract<63:56>(v2054)
  t364 = extract<55:48>(v2054)
  t365 = extract<47:40>(v2054)
  t366 = extract<39:32>(v2054)
  t367 = extract<31:24>(v2054)
  t368 = extract<23:16>(v2054)
  t369 = extract<15:8>(v2054)
  t370 = extract<63:56>(v2058)
  t371 = extract<55:48>(v2058)
  t372 = extract<47:40>(v2058)
  t373 = extract<39:32>(v2058)
  t374 = extract<31:24>(v2058)
  t375 = extract<23:16>(v2058)
  t376 = extract<15:8>(v2058)
  t377 = extract<63:56>(v2056)
  t378 = extract<55:48>(v2056)
  t379 = extract<47:40>(v2056)
  t380 = extract<39:32>(v2056)
  t381 = extract<31:24>(v2056)
  t382 = extract<23:16>(v2056)
  t383 = extract<15:8>(v2056)
  t384 = extract<63:56>(v2051)
  t385 = extract<55:48>(v2051)
  t386 = extract<47:40>(v2051)
  t387 = extract<39:32>(v2051)
  t388 = extract<31:24>(v2051)
  t389 = extract<23:16>(v2051)
  t390 = extract<15:8>(v2051)
  t391 = extract<63:56>(v2053)
  t392 = extract<55:48>(v2053)
  t393 = extract<47:40>(v2053)
  t394 = extract<39:32>(v2053)
  t395 = extract<31:24>(v2053)
  t396 = extract<23:16>(v2053)
  t397 = extract<15:8>(v2053)
  t398 = extract<63:56>(v2055)
  t399 = extract<55:48>(v2055)
  t400 = extract<47:40>(v2055)
  t401 = extract<39:32>(v2055)
  t402 = extract<31:24>(v2055)
  t403 = extract<23:16>(v2055)
  t404 = extract<15:8>(v2055)
  t405 = extract<63:56>(v2057)
  t406 = extract<55:48>(v2057)
  t407 = extract<47:40>(v2057)
  t408 = extract<39:32>(v2057)
  t409 = extract<31:24>(v2057)
  t410 = extract<23:16>(v2057)
  t411 = extract<15:8>(v2057)
  t412 = extract<63:56>(v2403)
  t413 = extract<55:48>(v2403)
  t414 = extract<47:40>(v2403)
  t415 = extract<39:32>(v2403)
  t416 = extract<31:24>(v2403)
  t417 = extract<23:16>(v2403)
  t418 = extract<15:8>(v2403)
  t419 = extract<63:56>(v2059)
  t420 = extract<55:48>(v2059)
  t421 = extract<47:40>(v2059)
  t422 = extract<39:32>(v2059)
  t423 = extract<31:24>(v2059)
  t424 = extract<23:16>(v2059)
  t425 = extract<15:8>(v2059)
  t426 = extract<63:56>(v2049)
  t427 = extract<55:48>(v2049)
  t428 = extract<47:40>(v2049)
  t429 = extract<39:32>(v2049)
  t430 = extract<31:24>(v2049)
  t431 = extract<23:16>(v2049)
  t432 = extract<15:8>(v2049)
  t433 = extract<63:56>(v2794)
  t434 = extract<55:48>(v2794)
  t435 = extract<47:40>(v2794)
  t436 = extract<39:32>(v2794)
  t437 = extract<31:24>(v2794)
  t438 = extract<23:16>(v2794)
  t439 = extract<15:8>(v2794)
  t440 = extract<63:56>(v2970)
  t441 = extract<55:48>(v2970)
  t442 = extract<47:40>(v2970)
  t443 = extract<39:32>(v2970)
  t444 = extract<31:24>(v2970)
  t445 = extract<23:16>(v2970)
  t446 = extract<15:8>(v2970)
  t447 = extract<63:56>(v2989)
  t448 = extract<55:48>(v2989)
  t449 = extract<47:40>(v2989)
  t450 = extract<39:32>(v2989)
  t451 = extract<31:24>(v2989)
  t452 = extract<23:16>(v2989)
  t453 = extract<15:8>(v2989)
  t454 = extract<63:56>(v3021)
  t455 = extract<55:48>(v3021)
  t456 = extract<47:40>(v3021)
  t457 = extract<39:32>(v3021)
  t458 = extract<31:24>(v3021)
  t459 = extract<23:16>(v3021)
  t460 = extract<15:8>(v3021)
  t461 = extract<63:56>(v3047)
  t462 = extract<55:48>(v3047)
  t463 = extract<47:40>(v3047)
  t464 = extract<39:32>(v3047)
  t465 = extract<31:24>(v3047)
  t466 = extract<23:16>(v3047)
  t467 = extract<15:8>(v3047)
  t468 = extract<63:56>(v3077)
  t469 = extract<55:48>(v3077)
  t470 = extract<47:40>(v3077)
  t471 = extract<39:32>(v3077)
  t472 = extract<31:24>(v3077)
  t473 = extract<23:16>(v3077)
  t474 = extract<15:8>(v3077)
  t475 = extract<63:56>(v3129)
  t476 = extract<55:48>(v3129)
  t477 = extract<47:40>(v3129)
  t478 = extract<39:32>(v3129)
  t479 = extract<31:24>(v3129)
  t480 = extract<23:16>(v3129)
  t481 = extract<15:8>(v3129)
  t482 = extract<63:56>(v2807)
  t483 = extract<55:48>(v2807)
  t484 = extract<47:40>(v2807)
  t485 = extract<39:32>(v2807)
  t486 = extract<31:24>(v2807)
  t487 = extract<23:16>(v2807)
  t488 = extract<15:8>(v2807)
  t489 = extract<63:56>(v3714)
  t490 = extract<55:48>(v3714)
  t491 = extract<47:40>(v3714)
  t492 = extract<39:32>(v3714)
  t493 = extract<31:24>(v3714)
  t494 = extract<23:16>(v3714)
  t495 = extract<15:8>(v3714)
  t496 = extract<63:56>(v3060)
  t497 = extract<55:48>(v3060)
  t498 = extract<47:40>(v3060)
  t499 = extract<39:32>(v3060)
  t500 = extract<31:24>(v3060)
  t501 = extract<23:16>(v3060)
  t502 = extract<15:8>(v3060)
  t503 = extract<31:0>(v3969)
  t504 = extract<63:56>(v4332)
  t505 = extract<55:48>(v4332)
  t506 = extract<47:40>(v4332)
  t507 = extract<39:32>(v4332)
  t508 = extract<31:24>(v4332)
  t509 = extract<23:16>(v4332)
  t510 = extract<15:8>(v4332)
  t511 = extract<63:56>(v4370)
  t512 = extract<55:48>(v4370)
  t513 = extract<47:40>(v4370)
  t514 = extract<39:32>(v4370)
  t515 = extract<31:24>(v4370)
  t516 = extract<23:16>(v4370)
  t517 = extract<15:8>(v4370)
  t518 = (v5661 - v5668)
  t519 = (v5771 - v5778)
  t520 = ((v5793 == 1) ? 0x1 : 0x0)
  t521 = extract<31:0>(v5707)
  t522 = (v5884 - v5891)
  t523 = extract<31:0>(v5928)
  t524 = ((v5913 == 1) ? 0x1 : 0x0)
  t525 = extract<63:56>(v5991)
  t526 = extract<55:48>(v5991)
  t527 = extract<47:40>(v5991)
  t528 = extract<39:32>(v5991)
  t529 = extract<31:24>(v5991)
  t530 = extract<23:16>(v5991)
  t531 = extract<15:8>(v5991)
  t532 = ((((v5690 == 1) ? 0x1 : 0x0) & ((v5793 == 1) ? 0x1 : 0x0)) & 0x1)
  t533 = zext<?>(v6228)
  t534 = (v6229 & v5930)
  t535 = extract<63:56>(v6233)
  t536 = extract<55:48>(v6233)
  t537 = extract<47:40>(v6233)
  t538 = extract<39:32>(v6233)
  t539 = extract<31:24>(v6232)
  t540 = extract<23:16>(v6232)
  t541 = extract<15:8>(v6232)
  t542 = extract<63:56>(v6253)
  t543 = extract<55:48>(v6253)
  t544 = extract<47:40>(v6253)
  t545 = extract<39:32>(v6253)
  t546 = extract<31:24>(v6253)
  t547 = extract<23:16>(v6253)
  t548 = extract<15:8>(v6253)
  t549 = extract<63:56>(v6279)
  t550 = extract<55:48>(v6279)
  t551 = extract<47:40>(v6279)
  t552 = extract<39:32>(v6279)
  t553 = extract<31:24>(v6279)
  t554 = extract<23:16>(v6279)
  t555 = extract<15:8>(v6279)
  t556 = extract<63:56>(v6334)
  t557 = extract<55:48>(v6334)
  t558 = extract<47:40>(v6334)
  t559 = extract<39:32>(v6334)
  t560 = extract<31:24>(v6334)
  t561 = extract<23:16>(v6334)
  t562 = extract<15:8>(v6334)
  t563 = extract<63:56>(v6430)
  t564 = extract<55:48>(v6430)
  t565 = extract<47:40>(v6430)
  t566 = extract<39:32>(v6430)
  t567 = extract<31:24>(v6430)
  t568 = extract<23:16>(v6430)
  t569 = extract<15:8>(v6430)
  t570 = (((v6339 == 1) ? 0x1 : 0x0) & 0x1)
  t571 = zext<?>(v6492)
  t572 = (extract<31:0>(v6450) & v6493)
  t573 = extract<63:56>(v6497)
  t574 = extract<55:48>(v6497)
  t575 = extract<47:40>(v6497)
  t576 = extract<39:32>(v6497)
  t577 = extract<31:24>(v6496)
  t578 = extract<23:16>(v6496)
  t579 = extract<15:8>(v6496)
  t580 = extract<63:56>(v6533)
  t581 = extract<55:48>(v6533)
  t582 = extract<47:40>(v6533)
  t583 = extract<39:32>(v6533)
  t584 = extract<31:24>(v6533)
  t585 = extract<23:16>(v6533)
  t586 = extract<15:8>(v6533)
  t587 = (v6909 - v6916)
  t588 = (((v6847 == 1) ? 0x1 : 0x0) & 0x1)
  t589 = zext<?>(v6936)
  t590 = (extract<31:0>(v6934) & v6937)
  t591 = extract<63:56>(v6948)
  t592 = extract<55:48>(v6948)
  t593 = extract<47:40>(v6948)
  t594 = extract<39:32>(v6948)
  t595 = extract<31:24>(v6940)
  t596 = extract<23:16>(v6940)
  t597 = extract<15:8>(v6940)
  t598 = extract<63:56>(v7150)
  t599 = extract<55:48>(v7150)
  t600 = extract<47:40>(v7150)
  t601 = extract<39:32>(v7150)
  t602 = extract<31:24>(v7150)
  t603 = extract<23:16>(v7150)
  t604 = extract<15:8>(v7150)
  t605 = extract<63:56>(v7345)
  t606 = extract<55:48>(v7345)
  t607 = extract<47:40>(v7345)
  t608 = extract<39:32>(v7345)
  t609 = extract<31:24>(v7345)
  t610 = extract<23:16>(v7345)
  t611 = extract<15:8>(v7345)
  t612 = extract<63:56>(v7369)
  t613 = extract<55:48>(v7369)
  t614 = extract<47:40>(v7369)
  t615 = extract<39:32>(v7369)
  t616 = extract<31:24>(v7369)
  t617 = extract<23:16>(v7369)
  t618 = extract<15:8>(v7369)
  t619 = extract<31:0>(v7388)
  t620 = extract<63:56>(v7466)
  t621 = extract<55:48>(v7466)
  t622 = extract<47:40>(v7466)
  t623 = extract<39:32>(v7466)
  t624 = extract<31:24>(v7466)
  t625 = extract<23:16>(v7466)
  t626 = extract<15:8>(v7466)
  t627 = extract<31:0>(v7425)
  t628 = extract<63:56>(v7543)
  t629 = extract<55:48>(v7543)
  t630 = extract<47:40>(v7543)
  t631 = extract<39:32>(v7543)
  t632 = extract<31:24>(v7543)
  t633 = extract<23:16>(v7543)
  t634 = extract<15:8>(v7543)
  t635 = extract<63:56>(v7560)
  t636 = extract<55:48>(v7560)
  t637 = extract<47:40>(v7560)
  t638 = extract<39:32>(v7560)
  t639 = extract<31:24>(v7560)
  t640 = extract<23:16>(v7560)
  t641 = extract<15:8>(v7560)
  t642 = ((((v5690 == 0) ? 0x1 : 0x0) | (((v5913 == 0) ? 0x1 : 0x0) | ((v5793 == 0) ? 0x1 : 0x0))) & 0x20)
  t643 = zext<?>(v7578)
  t644 = extract<63:56>(v7580)
  t645 = extract<55:48>(v7580)
  t646 = extract<47:40>(v7580)
  t647 = extract<39:32>(v7580)
  t648 = extract<31:24>(v7579)
  t649 = extract<23:16>(v7579)
  t650 = extract<15:8>(v7579)
  t651 = extract<63:56>(v7606)
  t652 = extract<55:48>(v7606)
  t653 = extract<47:40>(v7606)
  t654 = extract<39:32>(v7606)
  t655 = extract<31:24>(v7606)
  t656 = extract<23:16>(v7606)
  t657 = extract<15:8>(v7606)
  t658 = (0x27170cd | extract<31:0>(v7664))
  t659 = (v7650 - v7643)
  t660 = ((0x27170cd + extract<31:0>(v7664)) + zext<?>(v7683))
  t661 = (v7650 - v7698)
  t662 = (v7689 - (v7673 + zext<?>(v7707)))
  t663 = extract<63:56>(v8012)
  t664 = extract<55:48>(v8012)
  t665 = extract<47:40>(v8012)
  t666 = extract<39:32>(v8012)
  t667 = extract<31:24>(v8012)
  t668 = extract<23:16>(v8012)
  t669 = extract<15:8>(v8012)
  t670 = ((((v5913 == 1) ? 0x1 : 0x0) & ((v5793 == 1) ? 0x1 : 0x0)) & 0x1)
  t671 = zext<?>(v8155)
  t672 = (extract<31:0>(v8159) & v8156)
  t673 = (v8161 | 0x1)
  t674 = (v8169 | v6940)
  t675 = (v8179 | v6496)
  t676 = extract<63:56>(v8279)
  t677 = extract<55:48>(v8279)
  t678 = extract<47:40>(v8279)
  t679 = extract<39:32>(v8279)
  t680 = extract<31:24>(v8279)
  t681 = extract<23:16>(v8279)
  t682 = extract<15:8>(v8279)
  t683 = extract<63:56>(v8292)
  t684 = extract<55:48>(v8292)
  t685 = extract<47:40>(v8292)
  t686 = extract<39:32>(v8292)
  t687 = extract<31:24>(v8292)
  t688 = extract<23:16>(v8292)
  t689 = extract<15:8>(v8292)
  t690 = extract<63:56>(v8305)
  t691 = extract<55:48>(v8305)
  t692 = extract<47:40>(v8305)
  t693 = extract<39:32>(v8305)
  t694 = extract<31:24>(v8305)
  t695 = extract<23:16>(v8305)
  t696 = extract<15:8>(v8305)
  t697 = extract<63:56>(v8318)
  t698 = extract<55:48>(v8318)
  t699 = extract<47:40>(v8318)
  t700 = extract<39:32>(v8318)
  t701 = extract<31:24>(v8318)
  t702 = extract<23:16>(v8318)
  t703 = extract<15:8>(v8318)
  t704 = extract<63:56>(v7821)
  t705 = extract<55:48>(v7821)
  t706 = extract<47:40>(v7821)
  t707 = extract<39:32>(v7821)
  t708 = extract<31:24>(v7821)
  t709 = extract<23:16>(v7821)
  t710 = extract<15:8>(v7821)
  t711 = extract<63:56>(v7933)
  t712 = extract<55:48>(v7933)
  t713 = extract<47:40>(v7933)
  t714 = extract<39:32>(v7933)
  t715 = extract<31:24>(v7933)
  t716 = extract<23:16>(v7933)
  t717 = extract<15:8>(v7933)
  t718 = extract<63:56>(v8353)
  t719 = extract<55:48>(v8353)
  t720 = extract<47:40>(v8353)
  t721 = extract<39:32>(v8353)
  t722 = extract<31:24>(v8353)
  t723 = extract<23:16>(v8353)
  t724 = extract<15:8>(v8353)
  t725 = extract<63:56>(v8035)
  t726 = extract<55:48>(v8035)
  t727 = extract<47:40>(v8035)
  t728 = extract<39:32>(v8035)
  t729 = extract<31:24>(v8035)
  t730 = extract<23:16>(v8035)
  t731 = extract<15:8>(v8035)
  t732 = extract<63:56>(v8222)
  t733 = extract<55:48>(v8222)
  t734 = extract<47:40>(v8222)
  t735 = extract<39:32>(v8222)
  t736 = extract<31:24>(v8222)
  t737 = extract<23:16>(v8222)
  t738 = extract<15:8>(v8222)
  t739 = extract<63:56>(v8214)
  t740 = extract<55:48>(v8214)
  t741 = extract<47:40>(v8214)
  t742 = extract<39:32>(v8214)
  t743 = extract<31:24>(v8214)
  t744 = extract<23:16>(v8214)
  t745 = extract<15:8>(v8214)
  t746 = (v7578 & 0x20)
  t747 = zext<?>(v8417)
  t748 = ((v8275 == 0) ? 0x1 : 0x0)
  t749 = zext<?>(v8421)
  t750 = (v8422 & v8418)
  t751 = extract<63:56>(v8444)
  t752 = extract<55:48>(v8444)
  t753 = extract<47:40>(v8444)
  t754 = extract<39:32>(v8444)
  t755 = extract<31:24>(v8444)
  t756 = extract<23:16>(v8444)
  t757 = extract<15:8>(v8444)
  t758 = extract<63:56>(v8571)
  t759 = extract<55:48>(v8571)
  t760 = extract<47:40>(v8571)
  t761 = extract<39:32>(v8571)
  t762 = extract<31:24>(v8571)
  t763 = extract<23:16>(v8571)
  t764 = extract<15:8>(v8571)
  t765 = extract<63:56>(v8600)
  t766 = extract<55:48>(v8600)
  t767 = extract<47:40>(v8600)
  t768 = extract<39:32>(v8600)
  t769 = extract<31:24>(v8600)
  t770 = extract<23:16>(v8600)
  t771 = extract<15:8>(v8600)
  t772 = concat(v8378, v8379, v8380, v8381, v8382, v8383, v8384, v8385, v8389, v8390, v8391, v8392, v8393, v8394, v8395, v8396)
  t773 = extract<7:0>(v8871)
  t774 = (0x2 * extract<7:0>(v8871))
  t775 = (0x3 * extract<7:0>(v8871))
  t776 = (0x4 * extract<7:0>(v8871))
  t777 = (0x5 * extract<7:0>(v8871))
  t778 = (0x6 * extract<7:0>(v8871))
  t779 = (0x7 * extract<7:0>(v8871))
  t780 = (0x8 * extract<7:0>(v8871))
  t781 = (0x9 * extract<7:0>(v8871))
  t782 = (0xa * extract<7:0>(v8871))
  t783 = (0xb * extract<7:0>(v8871))
  t784 = (0xc * extract<7:0>(v8871))
  t785 = (0xd * extract<7:0>(v8871))
  t786 = (0xe * extract<7:0>(v8871))
  t787 = (0xf * extract<7:0>(v8871))
  t788 = (0x10 * extract<7:0>(v8871))
  t789 = (0x11 * extract<7:0>(v8871))
  t790 = (0x12 * extract<7:0>(v8871))
  t791 = (0x13 * extract<7:0>(v8871))
  t792 = (0x14 * extract<7:0>(v8871))
  t793 = (0x15 * extract<7:0>(v8871))
  t794 = (0x16 * extract<7:0>(v8871))
  t795 = (0x17 * extract<7:0>(v8871))
  t796 = (0x18 * extract<7:0>(v8871))
  t797 = (0x19 * extract<7:0>(v8871))
  t798 = (0x1a * extract<7:0>(v8871))
  t799 = (0x1b * extract<7:0>(v8871))
  t800 = (0x1c * extract<7:0>(v8871))
  t801 = (0x1d * extract<7:0>(v8871))
  t802 = (0x1e * extract<7:0>(v8871))
  t803 = (0x1f * extract<7:0>(v8871))
  t804 = (0x20 * extract<7:0>(v8871))
  t805 = (0x21 * extract<7:0>(v8871))
  t806 = (0x22 * extract<7:0>(v8871))
  t807 = (0x23 * extract<7:0>(v8871))
  t808 = (0x24 * extract<7:0>(v8871))
  t809 = (0x25 * extract<7:0>(v8871))
  t810 = (0x26 * extract<7:0>(v8871))
  t811 = (0x27 * extract<7:0>(v8871))
  t812 = (0x28 * extract<7:0>(v8871))
  t813 = (0x29 * extract<7:0>(v8871))
  t814 = (0x2a * extract<7:0>(v8871))
  t815 = (0x2b * extract<7:0>(v8871))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14275dc71: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14198dcc9: mov rbp, rsp
    rbp = v2770;

    // 0x14198dcd3: mov r9, r12
    r9 = v2673;

    // 0x14198dcd6: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14198dce5: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x14198dced: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x14198dd26: sub rcx, r11
    rcx = t1;

    // 0x14198dd29: mov rdx, r13
    rdx = v2858;

    // 0x14198dd2c: imul rdx, rcx
    rdx = v2862;

    // 0x14198dd7d: mov rax, r8
    rax = v2794;

    // 0x14198dd80: imul rax, rsi
    rax = t2;

    // 0x14198dd8b: mov rsi, qword ptr [r9 + 0x30]
    rsi = v2050;

    // 0x14198dd8f: add rsi, rax
    rsi = t3;

    // 0x14198dd99: add rax, qword ptr [r9 + 0x120]
    rax = t4;

    // 0x14198dda7: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x14198ddb1: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x14198ddc1: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x14198ddc9: mov r15, qword ptr [r9 + 0x88]
    r15 = v2058;

    // 0x14198ddd0: mov rax, qword ptr [r9 + 0xa8]
    rax = v2315;

    // 0x14198dddb: mov r14, qword ptr [r9 + 0xc0]
    r14 = v2390;

    // 0x14198dde2: mov rsi, qword ptr [r9 + 0xe8]
    rsi = v2051;

    // 0x14198ddf0: mov rax, qword ptr [r9 + 0xf0]
    rax = v2406;

    // 0x14198de1a: mov rsi, qword ptr [r9 + 0x170]
    rsi = v2049;

    // 0x14198de55: lea rdx, [rsi + rcx]
    rdx = t5;

    // 0x14198de59: imul rdx, r13
    rdx = v3190;

    // 0x14198de5d: lea r8, [rdi + r11]
    r8 = t6;

    // 0x14198de8e: lea rdx, [r8 + rcx]
    rdx = t7;

    // 0x14198de92: imul rdx, r13
    rdx = v3246;

    // 0x14198de96: lea r10, [r9 + r11]
    r10 = t8;

    // 0x14198de9a: mov rax, r11
    rax = v2807;

    // 0x14198dece: add rcx, r10
    rcx = t9;

    // 0x14198ded1: imul rcx, r13
    rcx = v3315;

    // 0x14198dee4: lea rbx, [r11 + rax]
    rbx = t10;

    // 0x14198def2: mov rdx, rbx
    rdx = v3353;

    // 0x14198def5: sub rdx, r15
    rdx = t11;

    // 0x14198def8: mov rcx, r13
    rcx = v2858;

    // 0x14198defb: imul rcx, rdx
    rcx = v3357;

    // 0x14198df05: add rsi, rdx
    rsi = t12;

    // 0x14198df08: imul rsi, r13
    rsi = v3390;

    // 0x14198df0c: add rdi, r15
    rdi = t13;

    // 0x14198df14: add r8, rdx
    r8 = t14;

    // 0x14198df17: imul r8, r13
    r8 = v3429;

    // 0x14198df1b: add r9, r15
    r9 = t15;

    // 0x14198df24: add r10, rdx
    r10 = t16;

    // 0x14198df27: imul r10, r13
    r10 = v3468;

    // 0x14198df2b: add r11, r15
    r11 = t17;

    // 0x14198df41: mov rsi, rdx
    rsi = v3357;

    // 0x14198df44: sub rsi, rcx
    rsi = t18;

    // 0x14198df51: add rdi, rsi
    rdi = t19;

    // 0x14198df54: imul rdi, r13
    rdi = v3528;

    // 0x14198df58: add rcx, r15
    rcx = t20;

    // 0x14198df5b: add rcx, rdi
    rcx = t21;

    // 0x14198df7a: mov rsi, rdx
    rsi = v3357;

    // 0x14198df7d: sub rsi, rcx
    rsi = t22;

    // 0x14198df8a: add rdi, rsi
    rdi = t23;

    // 0x14198df8d: imul rdi, r13
    rdi = v3598;

    // 0x14198df91: add rcx, r15
    rcx = t24;

    // 0x14198df94: add rcx, rdi
    rcx = t25;

    // 0x14198dfa4: mov rsi, rdx
    rsi = v3357;

    // 0x14198dfa7: sub rsi, r10
    rsi = t26;

    // 0x14198dfb4: add rdi, rsi
    rdi = t27;

    // 0x14198dfb7: imul rdi, r13
    rdi = v3647;

    // 0x14198dfbb: add r10, r15
    r10 = t28;

    // 0x14198dfbe: add r10, rdi
    r10 = t29;

    // 0x14198dfce: sub rdx, rax
    rdx = t30;

    // 0x14198dfdb: add rsi, rdx
    rsi = t31;

    // 0x14198dfde: imul rsi, r13
    rsi = v3694;

    // 0x14198dfe2: add rax, r15
    rax = t32;

    // 0x14198dfe5: add rax, rsi
    rax = t33;

    // 0x14198dff9: mov r9, rbx
    r9 = v3353;

    // 0x14198dffc: mov rdx, rbx
    rdx = v3353;

    // 0x14198e04d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2828;

    // 0x14198e051: or rdx, rdi
    rdx = v3838;

    // 0x14198e054: mov rbx, rdi
    rbx = v3838;

    // 0x14198e057: imul rdx, rsi
    rdx = v3775;

    // 0x14198e072: mov rsi, r14
    rsi = v3075;

    // 0x14198e075: mov r14, r9
    r14 = v3742;

    // 0x14198e099: mov rdi, r15
    rdi = v3060;

    // 0x14198e09c: and rdi, rsi
    rdi = t34;

    // 0x14198e09f: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3090;

    // 0x14198e0a6: lea rax, [r9 + r15]
    rax = v3060;

    // 0x14198e0aa: and rax, rsi
    rax = t35;

    // 0x14198e0b4: imul rdx, r13
    rdx = v3913;

    // 0x14198e0b8: shr r15, 0x25
    r15 = t36;

    // 0x14198e0bc: mov r8, r9
    r8 = v3943;

    // 0x14198e0bf: mov r11, r9
    r11 = v3943;

    // 0x14198e0c9: adc r8d, r15d
    r8 = t37;

    // 0x14198e0db: shl r8, 0x25
    r8 = t38;

    // 0x14198e0df: sub rax, r14
    rax = t39;

    // 0x14198e0e2: mov r15, r14
    r15 = v3893;

    // 0x14198e0e5: add rax, r8
    rax = t40;

    // 0x14198e0e8: sub rax, rdx
    rax = t41;

    // 0x14198e0eb: imul rax, rbx
    rax = v4050;

    // 0x14198e0ef: add rax, rdx
    rax = t42;

    // 0x14198e0f2: mov r8, rax
    r8 = v4062;

    // 0x14198e108: mov rax, qword ptr [rbp - 0x10]
    rax = v3062;

    // 0x14198e12c: imul rdx, r13
    rdx = v4120;

    // 0x14198e16a: imul rdx, rbx
    rdx = v4167;

    // 0x14198e188: mov r9, rax
    r9 = v4236;

    // 0x14198e1c0: mov r14, rcx
    r14 = v4296;

    // 0x14198e1c3: mov rcx, r11
    rcx = v3978;

    // 0x14198e1d4: mov rax, rcx
    rax = v4308;

    // 0x14198e1da: mov rsi, rax
    rsi = v4319;

    // 0x14198e1e5: lea rax, [r8 + rbp]
    rax = t43;

    // 0x14198e1e9: add rax, -0x1b0
    rax = t44;

    // 0x14198e1f6: neg r8
    r8 = t45;

    // 0x14198e200: imul r8, rdi
    r8 = v4351;

    // 0x14198e20b: imul r9, rdi
    r9 = v4244;

    // 0x14198e216: imul r14, rbx
    r14 = v4304;

    // 0x14198e238: mov rdi, rax
    rdi = v4426;

    // 0x14198e23b: add rdi, rsi
    rdi = v4324;

    // 0x14198e27a: mov rcx, rdi
    rcx = v4433;

    // 0x14198e281: mov rax, rdi
    rax = v4433;

    // 0x14198e284: mov r12, rdi
    r12 = v4433;

    // 0x14198e2c2: mov rbx, r12
    rbx = v4537;

    // 0x14198e35d: mov r8, qword ptr [rbp - 0x10]
    r8 = v4537;

    // 0x14198e365: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4441;

    // 0x14198e3ad: btr r15, 0x3f
    r15 = v4890;

    // 0x14198e3b2: or r15, rax
    r15 = v5030;

    // 0x14198e3bc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4259;

    // 0x14198e3cb: mov rax, r15
    rax = v5032;

    // 0x14198e3eb: mov r8, rax
    r8 = v5090;

    // 0x14198e3ee: imul rdx, qword ptr [rbp - 0x90]
    rdx = v5080;

    // 0x14198e400: mov r10, qword ptr [rbp - 0x28]
    r10 = v3034;

    // 0x14198e404: mov rdi, r10
    rdi = v5106;

    // 0x14198e40e: mov rcx, rdi
    rcx = v5117;

    // 0x14198e415: mov rsi, rdi
    rsi = v5117;

    // 0x14198e43a: mov rdi, r10
    rdi = v5106;

    // 0x14198e444: mov rcx, rdi
    rcx = v5187;

    // 0x14198e44b: mov rdx, rdi
    rdx = v5187;

    // 0x14198e476: mov r8, r10
    r8 = v5106;

    // 0x14198e480: mov rcx, r8
    rcx = v5255;

    // 0x14198e487: mov rsi, r8
    rsi = v5255;

    // 0x14198e4a5: mov r8, r10
    r8 = v5106;

    // 0x14198e4af: mov rcx, r8
    rcx = v5313;

    // 0x14198e4b6: mov r9, r8
    r9 = v5313;

    // 0x14198e4f7: mov r9, r10
    r9 = v5106;

    // 0x14198e501: mov rcx, r9
    rcx = v5405;

    // 0x14198e508: mov r8, r9
    r8 = v5405;

    // 0x14198e51c: mov r10, qword ptr [rbp - 0x18]
    r10 = v3714;

    // 0x14198e54d: mov r11, rcx
    r11 = v5484;

    // 0x14198e55a: mov r8, qword ptr [rbp - 0x20]
    r8 = v2807;

    // 0x14198e55e: mov rsi, r8
    rsi = v5492;

    // 0x14198e561: xor rsi, rdx
    rsi = t46;

    // 0x14198e564: imul rsi, rdx
    rsi = t47;

    // 0x14198e568: mov rcx, rsi
    rcx = v5503;

    // 0x14198e56b: shr rcx, 0x3c
    rcx = t48;

    // 0x14198e56f: mov rax, rsi
    rax = v5503;

    // 0x14198e572: shr rax, 0x20
    rax = t49;

    // 0x14198e576: shr rax, cl
    rax = t50;

    // 0x14198e579: xor rax, rsi
    rax = t51;

    // 0x14198e586: mov rdi, r8
    rdi = v5492;

    // 0x14198e589: xor rdi, rsi
    rdi = t52;

    // 0x14198e58c: imul rdi, rsi
    rdi = t53;

    // 0x14198e590: mov rcx, rdi
    rcx = v5550;

    // 0x14198e593: shr rcx, 0x3c
    rcx = t54;

    // 0x14198e597: mov r9, rdi
    r9 = v5550;

    // 0x14198e59a: shr r9, 0x20
    r9 = t55;

    // 0x14198e59e: shr r9, cl
    r9 = t56;

    // 0x14198e5a1: imul rax, rdx
    rax = t57;

    // 0x14198e5a5: xor r9, rdi
    r9 = t58;

    // 0x14198e5a8: imul r9, rsi
    r9 = t59;

    // 0x14198e5ac: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2858;

    // 0x14198e5b6: mov r12, qword ptr [rbp - 0x88]
    r12 = v2809;

    // 0x14198e5c0: mov rsi, r11
    rsi = v5488;

    // 0x14198e5c3: mov rdx, r11
    rdx = v5488;

    // 0x14198e5c9: mov r11, rdx
    r11 = v5611;

    // 0x14198e5dd: sub rbx, rsi
    rbx = v5632;

    // 0x14198e5e0: mov r13, rsi
    r13 = v5607;

    // 0x14198e5ea: imul rbx, rcx
    rbx = v5634;

    // 0x14198e5ee: xor r9, rax
    r9 = t60;

    // 0x14198e602: setne sil
    rsi = t61;

    // 0x14198e60a: sete dl
    rdx = t62;

    // 0x14198e60d: mov r9, rdx
    r9 = v5705;

    // 0x14198e621: mov rsi, r8
    rsi = v5492;

    // 0x14198e624: xor rsi, rdx
    rsi = t63;

    // 0x14198e627: imul rsi, rdx
    rsi = t64;

    // 0x14198e62b: mov rcx, rsi
    rcx = v5731;

    // 0x14198e62e: shr rcx, 0x3c
    rcx = t65;

    // 0x14198e632: mov rdi, rsi
    rdi = v5731;

    // 0x14198e635: shr rdi, 0x20
    rdi = t66;

    // 0x14198e639: shr rdi, cl
    rdi = t67;

    // 0x14198e63c: xor rdi, rsi
    rdi = t68;

    // 0x14198e63f: imul rdi, rdx
    rdi = t69;

    // 0x14198e643: xor rdi, rax
    rdi = t70;

    // 0x14198e655: setne dl
    rdx = t71;

    // 0x14198e65f: sete r14b
    r14 = t72;

    // 0x14198e671: mov rsi, r8
    rsi = v5492;

    // 0x14198e674: mov r15, r8
    r15 = v5492;

    // 0x14198e677: xor rsi, rdx
    rsi = t73;

    // 0x14198e67a: imul rsi, rdx
    rsi = t74;

    // 0x14198e67e: mov rcx, rsi
    rcx = v5827;

    // 0x14198e681: shr rcx, 0x3c
    rcx = t75;

    // 0x14198e685: mov rdi, rsi
    rdi = v5827;

    // 0x14198e688: shr rdi, 0x20
    rdi = t76;

    // 0x14198e68c: shr rdi, cl
    rdi = t77;

    // 0x14198e68f: xor rdi, rsi
    rdi = t78;

    // 0x14198e692: imul rdi, rdx
    rdi = t79;

    // 0x14198e696: mov edx, r9d
    rdx = t80;

    // 0x14198e699: and dl, r14b
    rdx = t81;

    // 0x14198e69c: and dl, r10b
    rdx = t82;

    // 0x14198e69f: xor rdi, rax
    rdi = t83;

    // 0x14198e6b4: setne r8b
    r8 = t84;

    // 0x14198e6bf: sete sil
    rsi = t85;

    // 0x14198e6c3: mov r8d, esi
    r8 = t86;

    // 0x14198e6d6: mov rdi, r15
    rdi = v5818;

    // 0x14198e6d9: xor rdi, rsi
    rdi = t87;

    // 0x14198e6dc: imul rdi, rsi
    rdi = t88;

    // 0x14198e6e0: mov rcx, rdi
    rcx = v5951;

    // 0x14198e6e3: shr rcx, 0x3c
    rcx = t89;

    // 0x14198e6e7: mov r9, rdi
    r9 = v5951;

    // 0x14198e6ea: shr r9, 0x20
    r9 = t90;

    // 0x14198e6ee: shr r9, cl
    r9 = t91;

    // 0x14198e6f1: xor r9, rdi
    r9 = t92;

    // 0x14198e6f4: imul r9, rsi
    r9 = t93;

    // 0x14198e6f8: xor r9, rax
    r9 = t94;

    // 0x14198e702: mov rax, r11
    rax = v5619;

    // 0x14198e712: add rcx, r9
    rcx = t95;

    // 0x14198e715: add rcx, rax
    rcx = t96;

    // 0x14198e718: mov r14, rcx
    r14 = v6029;

    // 0x14198e725: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3129;

    // 0x14198e72c: mov rdi, r11
    rdi = v6041;

    // 0x14198e72f: xor rdi, rsi
    rdi = t97;

    // 0x14198e732: imul rdi, rsi
    rdi = t98;

    // 0x14198e736: mov rcx, rdi
    rcx = v6052;

    // 0x14198e739: shr rcx, 0x3c
    rcx = t99;

    // 0x14198e73d: mov rax, rdi
    rax = v6052;

    // 0x14198e740: shr rax, 0x20
    rax = t100;

    // 0x14198e744: shr rax, cl
    rax = t101;

    // 0x14198e747: xor rax, rdi
    rax = t102;

    // 0x14198e754: mov r10, r11
    r10 = v6041;

    // 0x14198e757: xor r10, r9
    r10 = t103;

    // 0x14198e75a: imul r10, r9
    r10 = t104;

    // 0x14198e75e: mov rcx, r10
    rcx = v6099;

    // 0x14198e761: shr rcx, 0x3c
    rcx = t105;

    // 0x14198e765: mov rdi, r10
    rdi = v6099;

    // 0x14198e768: shr rdi, 0x20
    rdi = t106;

    // 0x14198e76c: shr rdi, cl
    rdi = t107;

    // 0x14198e76f: imul rax, rsi
    rax = t108;

    // 0x14198e773: xor rdi, r10
    rdi = t109;

    // 0x14198e776: imul rdi, r9
    rdi = t110;

    // 0x14198e77a: xor rdi, rax
    rdi = t111;

    // 0x14198e787: mov r9, r11
    r9 = v6041;

    // 0x14198e78a: xor r9, rsi
    r9 = t112;

    // 0x14198e78d: imul r9, rsi
    r9 = t113;

    // 0x14198e791: mov rcx, r9
    rcx = v6161;

    // 0x14198e794: shr rcx, 0x3c
    rcx = t114;

    // 0x14198e798: mov r10, r9
    r10 = v6161;

    // 0x14198e79b: shr r10, 0x20
    r10 = t115;

    // 0x14198e79f: shr r10, cl
    r10 = t116;

    // 0x14198e7ac: xor rcx, rdi
    rcx = t117;

    // 0x14198e7af: xor r10, r9
    r10 = t118;

    // 0x14198e7b2: imul r10, rsi
    r10 = t119;

    // 0x14198e7b6: xor r10, rax
    r10 = t120;

    // 0x14198e7c3: xor rsi, r10
    rsi = t121;

    // 0x14198e7c6: mov r9, rsi
    r9 = v6219;

    // 0x14198e7c9: movzx edx, dl
    rdx = t122;

    // 0x14198e7cc: and edx, r8d
    rdx = t123;

    // 0x14198e7d3: mov rsi, r14
    rsi = v6037;

    // 0x14198e7d6: imul rsi, rdx
    rsi = t124;

    // 0x14198e7e4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3849;

    // 0x14198e7ee: lea r15, [rbx + rsi]
    r15 = t125;

    // 0x14198e7f2: mov r8, r13
    r8 = v5642;

    // 0x14198e7fc: lea rdi, [r15 + r13]
    rdi = v6279;

    // 0x14198e80e: sub r13, rdi
    r13 = t126;

    // 0x14198e818: imul r13, rdx
    r13 = v6309;

    // 0x14198e81c: or r9, rcx
    r9 = t127;

    // 0x14198e826: sete dl
    rdx = t128;

    // 0x14198e833: mov r10, r11
    r10 = v6041;

    // 0x14198e836: mov rsi, r11
    rsi = v6041;

    // 0x14198e839: xor r10, r9
    r10 = t129;

    // 0x14198e83c: imul r10, r9
    r10 = t130;

    // 0x14198e840: mov rcx, r10
    rcx = v6367;

    // 0x14198e843: shr rcx, 0x3c
    rcx = t131;

    // 0x14198e847: mov r11, r10
    r11 = v6367;

    // 0x14198e84a: shr r11, 0x20
    r11 = t132;

    // 0x14198e84e: shr r11, cl
    r11 = t133;

    // 0x14198e851: xor r11, r10
    r11 = t134;

    // 0x14198e854: imul r11, r9
    r11 = t135;

    // 0x14198e858: and dl, r14b
    rdx = t136;

    // 0x14198e85b: xor r11, rax
    r11 = t137;

    // 0x14198e86a: xor r9, r11
    r9 = t138;

    // 0x14198e874: sete cl
    rcx = t139;

    // 0x14198e877: mov r11, rcx
    r11 = v6448;

    // 0x14198e884: mov r10, rsi
    r10 = v6358;

    // 0x14198e887: xor r10, r9
    r10 = t140;

    // 0x14198e88a: imul r10, r9
    r10 = t141;

    // 0x14198e88e: mov rcx, r10
    rcx = v6463;

    // 0x14198e891: shr rcx, 0x3c
    rcx = t142;

    // 0x14198e895: mov rsi, r10
    rsi = v6463;

    // 0x14198e898: shr rsi, 0x20
    rsi = t143;

    // 0x14198e89c: shr rsi, cl
    rsi = t144;

    // 0x14198e89f: movzx ecx, dl
    rcx = t145;

    // 0x14198e8a2: and r11d, ecx
    r11 = t146;

    // 0x14198e8a9: xor rsi, r10
    rsi = t147;

    // 0x14198e8ac: imul rsi, r9
    rsi = t148;

    // 0x14198e8b0: xor rsi, rax
    rsi = t149;

    // 0x14198e8b3: sub rsi, r8
    rsi = v6526;

    // 0x14198e8bd: mov rax, rsi
    rax = v6533;

    // 0x14198e8c0: sub rax, r15
    rax = t150;

    // 0x14198e8c3: sub rax, r13
    rax = t151;

    // 0x14198e8d0: add r14, rax
    r14 = t152;

    // 0x14198e8d3: imul r14, r11
    r14 = t153;

    // 0x14198e8d7: add rdi, r13
    rdi = t154;

    // 0x14198e8da: add rdi, r14
    rdi = t155;

    // 0x14198e8e7: sub rdx, rdi
    rdx = t156;

    // 0x14198e8f4: mov r9, qword ptr [rbp - 0x20]
    r9 = v2807;

    // 0x14198e8f8: mov r10, r9
    r10 = v6612;

    // 0x14198e8fb: xor r10, rdi
    r10 = t157;

    // 0x14198e8fe: imul r10, rdi
    r10 = t158;

    // 0x14198e902: mov rcx, r10
    rcx = v6623;

    // 0x14198e905: shr rcx, 0x3c
    rcx = t159;

    // 0x14198e909: mov rax, r10
    rax = v6623;

    // 0x14198e90c: shr rax, 0x20
    rax = t160;

    // 0x14198e910: shr rax, cl
    rax = t161;

    // 0x14198e91d: mov r15, r9
    r15 = v6612;

    // 0x14198e920: mov r8, r9
    r8 = v6612;

    // 0x14198e923: xor r15, r11
    r15 = t162;

    // 0x14198e926: imul r15, r11
    r15 = t163;

    // 0x14198e92a: mov rcx, r15
    rcx = v6665;

    // 0x14198e92d: shr rcx, 0x3c
    rcx = t164;

    // 0x14198e931: mov r9, r15
    r9 = v6665;

    // 0x14198e934: shr r9, 0x20
    r9 = t165;

    // 0x14198e938: shr r9, cl
    r9 = t166;

    // 0x14198e93b: xor rax, r10
    rax = t167;

    // 0x14198e93e: imul rax, rdi
    rax = t168;

    // 0x14198e942: xor r9, r15
    r9 = t169;

    // 0x14198e945: imul r9, r11
    r9 = t170;

    // 0x14198e949: xor rax, r9
    rax = t171;

    // 0x14198e956: xor rdi, rax
    rdi = t172;

    // 0x14198e963: mov r10, r8
    r10 = v6656;

    // 0x14198e966: xor r10, rax
    r10 = t173;

    // 0x14198e969: imul r10, rax
    r10 = t174;

    // 0x14198e96d: mov rcx, r10
    rcx = v6743;

    // 0x14198e970: shr rcx, 0x3c
    rcx = t175;

    // 0x14198e974: mov r11, r10
    r11 = v6743;

    // 0x14198e977: shr r11, 0x20
    r11 = t176;

    // 0x14198e97b: shr r11, cl
    r11 = t177;

    // 0x14198e97e: xor r11, r10
    r11 = t178;

    // 0x14198e981: imul r11, rax
    r11 = t179;

    // 0x14198e985: xor r11, r9
    r11 = t180;

    // 0x14198e992: xor rax, r11
    rax = t181;

    // 0x14198e995: mov rsi, r12
    rsi = v5598;

    // 0x14198e9a2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4089;

    // 0x14198e9b3: imul rdx, rcx
    rdx = v6602;

    // 0x14198e9b7: or rax, rdi
    rax = t182;

    // 0x14198e9ba: sete al
    rax = t183;

    // 0x14198e9c7: mov r10, r8
    r10 = v6656;

    // 0x14198e9ca: xor r10, rdi
    r10 = t184;

    // 0x14198e9cd: imul r10, rdi
    r10 = t185;

    // 0x14198e9d1: mov rcx, r10
    rcx = v6862;

    // 0x14198e9d4: shr rcx, 0x3c
    rcx = t186;

    // 0x14198e9d8: mov r11, r10
    r11 = v6862;

    // 0x14198e9db: shr r11, 0x20
    r11 = t187;

    // 0x14198e9df: shr r11, cl
    r11 = t188;

    // 0x14198e9e2: xor r11, r10
    r11 = t189;

    // 0x14198e9e5: imul r11, rdi
    r11 = t190;

    // 0x14198e9e9: and al, sil
    rax = t191;

    // 0x14198e9ec: xor r11, r9
    r11 = t192;

    // 0x14198ea06: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3863;

    // 0x14198ea13: sete cl
    rcx = t193;

    // 0x14198ea16: movzx eax, al
    rax = t194;

    // 0x14198ea19: and ecx, eax
    rcx = t195;

    // 0x14198ea1b: mov rsi, rcx
    rsi = v6941;

    // 0x14198ea28: mov rdi, r8
    rdi = v6656;

    // 0x14198ea2b: xor rdi, rax
    rdi = t196;

    // 0x14198ea2e: imul rdi, rax
    rdi = t197;

    // 0x14198ea32: mov rcx, rdi
    rcx = v6961;

    // 0x14198ea35: shr rcx, 0x3c
    rcx = t198;

    // 0x14198ea39: mov r12, rdi
    r12 = v6961;

    // 0x14198ea3c: shr r12, 0x20
    r12 = t199;

    // 0x14198ea40: shr r12, cl
    r12 = t200;

    // 0x14198ea43: xor r12, rdi
    r12 = t201;

    // 0x14198ea46: imul r12, rax
    r12 = t202;

    // 0x14198ea4a: xor r12, r9
    r12 = t203;

    // 0x14198ea4d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5642;

    // 0x14198ea54: sub r12, rdi
    r12 = v7001;

    // 0x14198ea57: mov rax, r12
    rax = v7010;

    // 0x14198ea5a: sub rax, qword ptr [rbp - 0x60]
    rax = t204;

    // 0x14198ea5e: sub rax, r13
    rax = t205;

    // 0x14198ea61: sub rax, rdx
    rax = t206;

    // 0x14198ea64: sub rax, r14
    rax = t207;

    // 0x14198ea71: add rcx, rax
    rcx = t208;

    // 0x14198ea74: mov rax, qword ptr [rbp - 0xe0]
    rax = v3008;

    // 0x14198ea7b: add rax, rdi
    rax = v7062;

    // 0x14198ea85: add rbx, qword ptr [rbp - 0xf0]
    rbx = t209;

    // 0x14198ea8c: add rbx, r13
    rbx = t210;

    // 0x14198ea8f: add rbx, r14
    rbx = t211;

    // 0x14198ea92: add rbx, rdx
    rbx = t212;

    // 0x14198ea9f: add rax, rbx
    rax = t213;

    // 0x14198eaa2: mov r8, rsi
    r8 = v6948;

    // 0x14198eaac: imul rcx, rsi
    rcx = t214;

    // 0x14198eab0: add rax, rcx
    rax = t215;

    // 0x14198eac1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3021;

    // 0x14198eac5: imul rsi, rcx
    rsi = t216;

    // 0x14198ead3: mov rax, rcx
    rax = v7171;

    // 0x14198ead6: imul rax, rdx
    rax = t217;

    // 0x14198eadd: imul rdx, rcx
    rdx = t218;

    // 0x14198eae1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2809;

    // 0x14198eaee: mov rdi, r11
    rdi = v6930;

    // 0x14198eaf4: add rdi, rax
    rdi = t219;

    // 0x14198eaf7: imul rdi, qword ptr [rbp - 0x28]
    rdi = v7222;

    // 0x14198eafc: add rsi, rdi
    rsi = t220;

    // 0x14198eaff: sub rdx, rdi
    rdx = t221;

    // 0x14198eb02: sub rax, rdi
    rax = t222;

    // 0x14198eb05: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3047;

    // 0x14198eb09: add rcx, rax
    rcx = t223;

    // 0x14198eb0c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4537;

    // 0x14198eb10: add rdi, rax
    rdi = v7250;

    // 0x14198eb13: imul rdx, qword ptr [rbp - 0x18]
    rdx = t224;

    // 0x14198eb18: add rsi, rdx
    rsi = t225;

    // 0x14198eb1b: mov rax, rcx
    rax = v7260;

    // 0x14198eb1e: sub rax, rdx
    rax = t226;

    // 0x14198eb21: mov rcx, rdi
    rcx = v7270;

    // 0x14198eb24: sub rcx, rdx
    rcx = t227;

    // 0x14198eb27: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6497;

    // 0x14198eb2b: mov r15, rdi
    r15 = v7310;

    // 0x14198eb2e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6317;

    // 0x14198eb32: or r15, rdx
    r15 = t228;

    // 0x14198eb35: imul rax, r15
    rax = t229;

    // 0x14198eb39: add rsi, rax
    rsi = t230;

    // 0x14198eb3c: sub rcx, rax
    rcx = t231;

    // 0x14198eb3f: mov rax, r8
    rax = v7133;

    // 0x14198eb42: or rax, qword ptr [rbp - 0x50]
    rax = t232;

    // 0x14198eb46: imul rcx, rax
    rcx = t233;

    // 0x14198eb4a: mov r14, rax
    r14 = v7345;

    // 0x14198eb51: add rcx, rsi
    rcx = t234;

    // 0x14198eb58: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5915;

    // 0x14198eb5f: mov r13d, esi
    r13 = t235;

    // 0x14198eb62: mov rax, qword ptr [rbp - 0x108]
    rax = v5795;

    // 0x14198eb69: or r13b, al
    r13 = t236;

    // 0x14198eb6c: mov r8, qword ptr [rbp - 0x58]
    r8 = v2828;

    // 0x14198eb70: or rsi, r8
    rsi = v7388;

    // 0x14198eb73: or rsi, rax
    rsi = t237;

    // 0x14198eb76: or r14, rdx
    r14 = t238;

    // 0x14198eb79: mov r10, qword ptr [rbp - 0x68]
    r10 = v5692;

    // 0x14198eb7d: or rsi, r10
    rsi = t239;

    // 0x14198eb80: or rsi, rdi
    rsi = t240;

    // 0x14198eb83: mov rcx, rdi
    rcx = v7310;

    // 0x14198eb86: or rsi, r14
    rsi = t241;

    // 0x14198eb93: imul rax, rsi
    rax = t242;

    // 0x14198eba1: add rdx, rax
    rdx = t243;

    // 0x14198eba4: imul rdx, qword ptr [rbp - 0x70]
    rdx = t244;

    // 0x14198ebad: mov rdx, r11
    rdx = v6930;

    // 0x14198ebb0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2807;

    // 0x14198ebb4: or rdx, rdi
    rdx = t245;

    // 0x14198ebb7: lea rsi, [r11 + rdi]
    rsi = t246;

    // 0x14198ebbb: mov r9, rsi
    r9 = v7492;

    // 0x14198ebbe: sub rsi, rdx
    rsi = t247;

    // 0x14198ebc1: mov edx, r10d
    rdx = t248;

    // 0x14198ebc4: mov rax, r8
    rax = v7402;

    // 0x14198ebc7: or dl, al
    rdx = t249;

    // 0x14198ebcb: or dl, r13b
    rdx = t250;

    // 0x14198ebd1: and dl, bl
    rdx = t251;

    // 0x14198ebe1: imul r8, qword ptr [rbp - 0xd8]
    r8 = t252;

    // 0x14198ebed: mov rax, r14
    rax = v7418;

    // 0x14198ebf0: or rax, rcx
    rax = t253;

    // 0x14198ebf7: movzx r14d, dl
    r14 = t254;

    // 0x14198ebff: or r14, rax
    r14 = t255;

    // 0x14198ec02: mov rax, qword ptr [rbp - 0x98]
    rax = v2970;

    // 0x14198ec09: imul rax, r14
    rax = t256;

    // 0x14198ec0d: add rax, r8
    rax = t257;

    // 0x14198ec21: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3077;

    // 0x14198ec28: imul rdx, r8
    rdx = t258;

    // 0x14198ec36: imul r8, r10
    r8 = t259;

    // 0x14198ec44: mov rcx, rdi
    rcx = v7483;

    // 0x14198ec47: and rcx, rbx
    rcx = t260;

    // 0x14198ec4a: and r9, rbx
    r9 = t261;

    // 0x14198ec51: shr rdi, 0x26
    rdi = t262;

    // 0x14198ec58: or eax, edi
    rax = t263;

    // 0x14198ec5d: adc r11d, edi
    r11 = t264;

    // 0x14198ec60: and rsi, rbx
    rsi = t265;

    // 0x14198ec66: sbb r11d, eax
    r11 = t266;

    // 0x14198ec69: shl r11, 0x26
    r11 = t267;

    // 0x14198ec6d: or r11, rsi
    r11 = t268;

    // 0x14198ec7a: imul rax, r11
    rax = t269;

    // 0x14198ec7e: lea rcx, [r11 + r8]
    rcx = t270;

    // 0x14198ec82: add rax, r8
    rax = t271;

    // 0x14198ec88: imul r10, qword ptr [rbp - 0xc8]
    r10 = t272;

    // 0x14198ec90: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5644;

    // 0x14198ec94: imul rcx, rsi
    rcx = v7742;

    // 0x14198ec98: add rdx, rcx
    rdx = t273;

    // 0x14198ec9b: sub rax, rcx
    rax = t274;

    // 0x14198ec9e: sub r10, rcx
    r10 = t275;

    // 0x14198eca1: mov r9, qword ptr [rbp - 0x18]
    r9 = v6233;

    // 0x14198eca5: imul rax, r9
    rax = t276;

    // 0x14198eca9: add rdx, rax
    rdx = t277;

    // 0x14198ecac: sub r10, rax
    r10 = t278;

    // 0x14198ecaf: mov r11, qword ptr [rbp - 0x68]
    r11 = v7560;

    // 0x14198ecb3: imul r10, r11
    r10 = t279;

    // 0x14198ecb7: add r10, rdx
    r10 = t280;

    // 0x14198ecba: mov rdx, rsi
    rdx = v7763;

    // 0x14198ecbd: mov r8, rsi
    r8 = v7763;

    // 0x14198ecc0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3090;

    // 0x14198ece7: add rax, rsi
    rax = v7833;

    // 0x14198ecf8: add rdx, rcx
    rdx = v7847;

    // 0x14198ecff: add rax, rdx
    rax = v7873;

    // 0x14198ed02: sub rcx, rdx
    rcx = v7847;

    // 0x14198ed09: add rax, r15
    rax = v7893;

    // 0x14198ed0c: add r15, rsi
    r15 = v7833;

    // 0x14198ed0f: sub rcx, r15
    rcx = v7885;

    // 0x14198ed12: add rcx, qword ptr [rbp - 0x140]
    rcx = v5032;

    // 0x14198ed19: imul rcx, qword ptr [rbp - 0x10]
    rcx = t281;

    // 0x14198ed1e: add rcx, rax
    rcx = v7929;

    // 0x14198ed21: mov rax, r8
    rax = v7831;

    // 0x14198ed24: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2794;

    // 0x14198ed2b: imul rax, rsi
    rax = v7943;

    // 0x14198ed2f: imul r13, rax
    r13 = t282;

    // 0x14198ed33: add r13, rsi
    r13 = t283;

    // 0x14198ed40: imul rdx, rsi
    rdx = t284;

    // 0x14198ed51: imul rsi, rax
    rsi = t285;

    // 0x14198ed55: add rdx, rsi
    rdx = t286;

    // 0x14198ed58: imul rdx, r9
    rdx = t287;

    // 0x14198ed5c: add r13, rdx
    r13 = t288;

    // 0x14198ed5f: sub rsi, rdx
    rsi = t289;

    // 0x14198ed62: imul rsi, r11
    rsi = t290;

    // 0x14198ed66: add rsi, r13
    rsi = t291;

    // 0x14198ed6d: imul r14, qword ptr [rbp - 0x188]
    r14 = t292;

    // 0x14198ed75: add r14, qword ptr [rbp - 0x70]
    r14 = t293;

    // 0x14198ed79: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3116;

    // 0x14198ed91: mov r8, qword ptr [rbp - 0x180]
    r8 = v3103;

    // 0x14198edab: mov rax, qword ptr [rbp - 0x160]
    rax = v4332;

    // 0x14198edb2: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4370;

    // 0x14198edbd: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2858;

    // 0x14198edc4: mov rax, qword ptr [rbp - 0xa8]
    rax = v3849;

    // 0x14198edd6: mov r11, qword ptr [rbp - 0x88]
    r11 = v2809;

    // 0x14198ede2: mov rax, qword ptr [rbp - 0x90]
    rax = v4089;

    // 0x14198edee: mov r11, rax
    r11 = v8129;

    // 0x14198edf1: mov eax, dword ptr [rbp - 0x9c]
    rax = t294;

    // 0x14198edf7: and al, byte ptr [rbp - 1]
    rax = t295;

    // 0x14198edfa: and al, r9b
    rax = t296;

    // 0x14198edfd: movzx ebx, al
    rbx = t297;

    // 0x14198ee00: mov rax, qword ptr [rbp - 0x128]
    rax = v5705;

    // 0x14198ee07: and eax, ebx
    rax = t298;

    // 0x14198ee09: or eax, r11d
    rax = t299;

    // 0x14198ee0c: mov r13, qword ptr [rbp - 0xf8]
    r13 = v6948;

    // 0x14198ee13: or eax, r13d
    rax = t300;

    // 0x14198ee16: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6497;

    // 0x14198ee1a: or eax, edi
    rax = t301;

    // 0x14198ee20: mul rdx
    rax = t302;
    rdx = t303;

    // 0x14198ee23: add rdx, r8
    rdx = v8202;

    // 0x14198ee26: add rax, qword ptr [rbp - 0x198]
    rax = t304;

    // 0x14198ee2d: adc rdx, qword ptr [rbp - 0x1a0]
    rdx = t305;

    // 0x14198ee34: mov r8, qword ptr [rbp - 0x170]
    r8 = v4207;

    // 0x14198ee3b: mov r9, qword ptr [rbp - 0x168]
    r9 = v4385;

    // 0x14198ee42: mov r11, qword ptr [rbp - 0x148]
    r11 = v5146;

    // 0x14198ee4d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3129;

    // 0x14198ee54: sub r8, rsi
    r8 = t306;

    // 0x14198ee57: mov bl, byte ptr [rbp - 2]
    rbx = t307;

    // 0x14198ee61: mov r9, qword ptr [rbp - 0x110]
    r9 = v6430;

    // 0x14198ee68: or r9, qword ptr [rbp - 0x120]
    r9 = t308;

    // 0x14198ee6f: mov r9, qword ptr [rbp - 0x150]
    r9 = v2792;

    // 0x14198ee76: mov r11, qword ptr [rbp - 0x40]
    r11 = v7150;

    // 0x14198ee7d: mov r11, qword ptr [rbp - 0x80]
    r11 = v7369;

    // 0x14198ee85: mov r11, qword ptr [rbp - 0x98]
    r11 = v7606;

    // 0x14198ee90: mov r11, qword ptr [rbp - 0x78]
    r11 = v7466;

    // 0x14198eea9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8012;

    // 0x14198eec9: setne al
    rax = t309;

    // 0x14198eecc: or al, bl
    rax = t309;

    // 0x14198eece: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7580;

    // 0x14198eed2: and cl, r15b
    rcx = t310;

    // 0x14198eed5: movzx ecx, cl
    rcx = t311;

    // 0x14198eed8: movzx eax, al
    rax = t312;

    // 0x14198eedb: and eax, ecx
    rax = t313;

    // 0x14198eedd: or rax, qword ptr [rbp - 0x10]
    rax = t314;

    // 0x14198eee1: imul rax, r8
    rax = t315;

    // 0x14198eee5: add rax, rsi
    rax = t316;

    // 0x14198eeef: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3008;

    // 0x14198eef6: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5611;

    // 0x14198ef0d: mov r10, qword ptr [rbp - 0x18]
    r10 = v6233;

    // 0x14198ef11: imul rax, r10
    rax = t317;

    // 0x14198ef15: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6533;

    // 0x14198ef1c: sub rdx, rax
    rdx = t318;

    // 0x14198ef29: add rcx, rdx
    rcx = t319;

    // 0x14198ef2c: imul rcx, rdi
    rcx = t320;

    // 0x14198ef30: sub r12, rax
    r12 = t321;

    // 0x14198ef33: sub r12, rcx
    r12 = t322;

    // 0x14198ef40: add rdx, r12
    rdx = t323;

    // 0x14198ef43: add rax, qword ptr [rbp - 0x60]
    rax = t324;

    // 0x14198ef47: add rax, rcx
    rax = t325;

    // 0x14198ef54: add rcx, rax
    rcx = t326;

    // 0x14198ef57: imul rdx, r13
    rdx = t327;

    // 0x14198ef5b: add rcx, rdx
    rcx = t328;

    // 0x14198ef72: add rax, qword ptr [rbp - 0x138]
    rax = t329;

    // 0x14198ef8a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5644;

    // 0x14198ef8e: imul rax, rcx
    rax = v8619;

    // 0x14198efa3: imul r8, rcx
    r8 = v8629;

    // 0x14198efb4: imul rcx, r10
    rcx = t330;

    // 0x14198efb8: sub r8, rcx
    r8 = t331;

    // 0x14198efc5: add rdx, r8
    rdx = t332;

    // 0x14198efc8: imul rdx, qword ptr [rbp - 0x38]
    rdx = v8665;

    // 0x14198efcd: sub r8, rdx
    r8 = t333;

    // 0x14198efda: add rsi, r8
    rsi = t334;

    // 0x14198efdd: imul rsi, rdi
    rsi = t335;

    // 0x14198efe1: sub r8, rsi
    r8 = t336;

    // 0x14198efee: add rdi, r8
    rdi = t337;

    // 0x14198eff1: imul rdi, qword ptr [rbp - 0x50]
    rdi = v8709;

    // 0x14198eff6: sub r8, rdi
    r8 = t338;

    // 0x14198eff9: mov r10, r8
    r10 = v8721;

    // 0x14198f006: add r8, r10
    r8 = t339;

    // 0x14198f009: imul r8, r13
    r8 = t340;

    // 0x14198f014: add rax, rcx
    rax = t341;

    // 0x14198f017: add rax, rdx
    rax = t342;

    // 0x14198f01a: add rax, rsi
    rax = t343;

    // 0x14198f01d: add rax, rdi
    rax = t344;

    // 0x14198f020: add rax, r8
    rax = t345;

    // 0x14198f02d: add rcx, rax
    rcx = t346;

    // 0x14198f030: add rcx, qword ptr [rbp - 0x40]
    rcx = t347;

    // 0x14198f034: mov r12, r9
    r12 = v8277;

    // 0x14198f03e: pop rbp
    rbp = v2057;

    // 0x14049bc8b: mov rsp, r12
    rsp = v8811;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8292;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8305;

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
    rsi = v8318;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7821;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7933;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8353;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8035;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t348;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8444;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049bc9b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t349;
    *(uint8_t*)0x7fff001fee4e = t350;
    *(uint8_t*)0x7fff001fee4d = t351;
    *(uint8_t*)0x7fff001fee4c = t352;
    *(uint8_t*)0x7fff001fee4b = t353;
    *(uint8_t*)0x7fff001fee4a = t354;
    *(uint8_t*)0x7fff001fee49 = t355;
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
    *(uint8_t*)0x7fff001fee77 = t356;
    *(uint8_t*)0x7fff001fee76 = t357;
    *(uint8_t*)0x7fff001fee75 = t358;
    *(uint8_t*)0x7fff001fee74 = t359;
    *(uint8_t*)0x7fff001fee73 = t360;
    *(uint8_t*)0x7fff001fee72 = t361;
    *(uint8_t*)0x7fff001fee71 = t362;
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
    *(uint8_t*)0x7fff001fee97 = t363;
    *(uint8_t*)0x7fff001fee96 = t364;
    *(uint8_t*)0x7fff001fee95 = t365;
    *(uint8_t*)0x7fff001fee94 = t366;
    *(uint8_t*)0x7fff001fee93 = t367;
    *(uint8_t*)0x7fff001fee92 = t368;
    *(uint8_t*)0x7fff001fee91 = t369;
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
    *(uint8_t*)0x7fff001feecf = t370;
    *(uint8_t*)0x7fff001feece = t371;
    *(uint8_t*)0x7fff001feecd = t372;
    *(uint8_t*)0x7fff001feecc = t373;
    *(uint8_t*)0x7fff001feecb = t374;
    *(uint8_t*)0x7fff001feeca = t375;
    *(uint8_t*)0x7fff001feec9 = t376;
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
    *(uint8_t*)0x7fff001fee27 = t377;
    *(uint8_t*)0x7fff001fee26 = t378;
    *(uint8_t*)0x7fff001fee25 = t379;
    *(uint8_t*)0x7fff001fee24 = t380;
    *(uint8_t*)0x7fff001fee23 = t381;
    *(uint8_t*)0x7fff001fee22 = t382;
    *(uint8_t*)0x7fff001fee21 = t383;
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
    *(uint8_t*)0x7fff001fef2f = t384;
    *(uint8_t*)0x7fff001fef2e = t385;
    *(uint8_t*)0x7fff001fef2d = t386;
    *(uint8_t*)0x7fff001fef2c = t387;
    *(uint8_t*)0x7fff001fef2b = t388;
    *(uint8_t*)0x7fff001fef2a = t389;
    *(uint8_t*)0x7fff001fef29 = t390;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t391;
    *(uint8_t*)0x7fff001fef3e = t392;
    *(uint8_t*)0x7fff001fef3d = t393;
    *(uint8_t*)0x7fff001fef3c = t394;
    *(uint8_t*)0x7fff001fef3b = t395;
    *(uint8_t*)0x7fff001fef3a = t396;
    *(uint8_t*)0x7fff001fef39 = t397;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t398;
    *(uint8_t*)0x7fff001fef46 = t399;
    *(uint8_t*)0x7fff001fef45 = t400;
    *(uint8_t*)0x7fff001fef44 = t401;
    *(uint8_t*)0x7fff001fef43 = t402;
    *(uint8_t*)0x7fff001fef42 = t403;
    *(uint8_t*)0x7fff001fef41 = t404;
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
    *(uint8_t*)0x7fff001fef67 = t405;
    *(uint8_t*)0x7fff001fef66 = t406;
    *(uint8_t*)0x7fff001fef65 = t407;
    *(uint8_t*)0x7fff001fef64 = t408;
    *(uint8_t*)0x7fff001fef63 = t409;
    *(uint8_t*)0x7fff001fef62 = t410;
    *(uint8_t*)0x7fff001fef61 = t411;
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
    *(uint8_t*)0x7fff001fef97 = t412;
    *(uint8_t*)0x7fff001fef96 = t413;
    *(uint8_t*)0x7fff001fef95 = t414;
    *(uint8_t*)0x7fff001fef94 = t415;
    *(uint8_t*)0x7fff001fef93 = t416;
    *(uint8_t*)0x7fff001fef92 = t417;
    *(uint8_t*)0x7fff001fef91 = t418;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t419;
    *(uint8_t*)0x7fff001fef9e = t420;
    *(uint8_t*)0x7fff001fef9d = t421;
    *(uint8_t*)0x7fff001fef9c = t422;
    *(uint8_t*)0x7fff001fef9b = t423;
    *(uint8_t*)0x7fff001fef9a = t424;
    *(uint8_t*)0x7fff001fef99 = t425;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t426;
    *(uint8_t*)0x7fff001fefb6 = t427;
    *(uint8_t*)0x7fff001fefb5 = t428;
    *(uint8_t*)0x7fff001fefb4 = t429;
    *(uint8_t*)0x7fff001fefb3 = t430;
    *(uint8_t*)0x7fff001fefb2 = t431;
    *(uint8_t*)0x7fff001fefb1 = t432;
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

    // 0x14045c473: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14275dc82: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14275dc93: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14198dcc8: push rbp
    *(uint8_t*)0x7fff001fee37 = t405;
    *(uint8_t*)0x7fff001fee36 = t406;
    *(uint8_t*)0x7fff001fee35 = t407;
    *(uint8_t*)0x7fff001fee34 = t408;
    *(uint8_t*)0x7fff001fee33 = t409;
    *(uint8_t*)0x7fff001fee32 = t410;
    *(uint8_t*)0x7fff001fee31 = t411;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14198dcde: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t433;
    *(uint8_t*)0x7fff001fed5e = t434;
    *(uint8_t*)0x7fff001fed5d = t435;
    *(uint8_t*)0x7fff001fed5c = t436;
    *(uint8_t*)0x7fff001fed5b = t437;
    *(uint8_t*)0x7fff001fed5a = t438;
    *(uint8_t*)0x7fff001fed59 = t439;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x14198dd01: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8ae2ed3080d9ede9;

    // 0x14198dd07: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2828;

    // 0x14198dd18: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8ae2ed3080d9edea;

    // 0x14198dd3d: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x72;
    *(uint8_t*)0x7fff001feca6 = 0x59;
    *(uint8_t*)0x7fff001feca5 = 0x3a;
    *(uint8_t*)0x7fff001feca4 = 0x42;
    *(uint8_t*)0x7fff001feca3 = 0x4b;
    *(uint8_t*)0x7fff001feca2 = 0x3b;
    *(uint8_t*)0x7fff001feca1 = 0xd3;
    *(uint64_t*)0x7fff001feca0 = v2878;

    // 0x14198dd53: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x9c;
    *(uint8_t*)0x7fff001fec9e = 0x5c;
    *(uint8_t*)0x7fff001fec9d = 0x33;
    *(uint8_t*)0x7fff001fec9c = 0x66;
    *(uint8_t*)0x7fff001fec9b = 0x8b;
    *(uint8_t*)0x7fff001fec9a = 0x6c;
    *(uint8_t*)0x7fff001fec99 = 0x81;
    *(uint64_t*)0x7fff001fec98 = v2905;

    // 0x14198dd5e: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0xff;
    *(uint8_t*)0x7fff001fec96 = 0xff;
    *(uint8_t*)0x7fff001fec95 = 0xff;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0xff;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xff;
    *(uint64_t*)0x7fff001fec90 = v2924;

    // 0x14198dd84: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x14198dd92: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t440;
    *(uint8_t*)0x7fff001fed9e = t441;
    *(uint8_t*)0x7fff001fed9d = t442;
    *(uint8_t*)0x7fff001fed9c = t443;
    *(uint8_t*)0x7fff001fed9b = t444;
    *(uint8_t*)0x7fff001fed9a = t445;
    *(uint8_t*)0x7fff001fed99 = t446;
    *(uint64_t*)0x7fff001fed98 = v2970;

    // 0x14198dda0: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t447;
    *(uint8_t*)0x7fff001fecae = t448;
    *(uint8_t*)0x7fff001fecad = t449;
    *(uint8_t*)0x7fff001fecac = t450;
    *(uint8_t*)0x7fff001fecab = t451;
    *(uint8_t*)0x7fff001fecaa = t452;
    *(uint8_t*)0x7fff001feca9 = t453;
    *(uint64_t*)0x7fff001feca8 = v2989;

    // 0x14198ddaa: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xcf;
    *(uint8_t*)0x7fff001fed56 = 0xfb;
    *(uint8_t*)0x7fff001fed55 = 0xf7;
    *(uint8_t*)0x7fff001fed54 = 0xa2;
    *(uint8_t*)0x7fff001fed53 = 0x48;
    *(uint8_t*)0x7fff001fed52 = 0xc3;
    *(uint8_t*)0x7fff001fed51 = 0x69;
    *(uint64_t*)0x7fff001fed50 = v3008;

    // 0x14198ddb5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t454;
    *(uint8_t*)0x7fff001fedbe = t455;
    *(uint8_t*)0x7fff001fedbd = t456;
    *(uint8_t*)0x7fff001fedbc = t457;
    *(uint8_t*)0x7fff001fedbb = t458;
    *(uint8_t*)0x7fff001fedba = t459;
    *(uint8_t*)0x7fff001fedb9 = t460;
    *(uint64_t*)0x7fff001fedb8 = v3021;

    // 0x14198ddbd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3034;

    // 0x14198ddc5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t461;
    *(uint8_t*)0x7fff001fedb6 = t462;
    *(uint8_t*)0x7fff001fedb5 = t463;
    *(uint8_t*)0x7fff001fedb4 = t464;
    *(uint8_t*)0x7fff001fedb3 = t465;
    *(uint8_t*)0x7fff001fedb2 = t466;
    *(uint8_t*)0x7fff001fedb1 = t467;
    *(uint64_t*)0x7fff001fedb0 = v3047;

    // 0x14198ddd7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3062;

    // 0x14198dde9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t468;
    *(uint8_t*)0x7fff001fed6e = t469;
    *(uint8_t*)0x7fff001fed6d = t470;
    *(uint8_t*)0x7fff001fed6c = t471;
    *(uint8_t*)0x7fff001fed6b = t472;
    *(uint8_t*)0x7fff001fed6a = t473;
    *(uint8_t*)0x7fff001fed69 = t474;
    *(uint64_t*)0x7fff001fed68 = v3077;

    // 0x14198ddf7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3090;

    // 0x14198de05: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3103;

    // 0x14198de13: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3116;

    // 0x14198de21: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t475;
    *(uint8_t*)0x7fff001fed7e = t476;
    *(uint8_t*)0x7fff001fed7d = t477;
    *(uint8_t*)0x7fff001fed7c = t478;
    *(uint8_t*)0x7fff001fed7b = t479;
    *(uint8_t*)0x7fff001fed7a = t480;
    *(uint8_t*)0x7fff001fed79 = t481;
    *(uint64_t*)0x7fff001fed78 = v3129;

    // 0x14198de9d: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t482;
    *(uint8_t*)0x7fff001fee16 = t483;
    *(uint8_t*)0x7fff001fee15 = t484;
    *(uint8_t*)0x7fff001fee14 = t485;
    *(uint8_t*)0x7fff001fee13 = t486;
    *(uint8_t*)0x7fff001fee12 = t487;
    *(uint8_t*)0x7fff001fee11 = t488;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x14198dee8: mov dword ptr [rcx + rbx], edx
    *(uint32_t*)0x7fff001fec80 = 0x53937f18;

    // 0x14198dfe8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t489;
    *(uint8_t*)0x7fff001fee1e = t490;
    *(uint8_t*)0x7fff001fee1d = t491;
    *(uint8_t*)0x7fff001fee1c = t492;
    *(uint8_t*)0x7fff001fee1b = t493;
    *(uint8_t*)0x7fff001fee1a = t494;
    *(uint8_t*)0x7fff001fee19 = t495;
    *(uint64_t*)0x7fff001fee18 = v3714;

    // 0x14198dfff: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3075;

    // 0x14198e026: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0xa7f17f18;

    // 0x14198e033: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x73d78eb12cbb75f9;

    // 0x14198e036: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14198e046: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x73d78eb12cbb75fa;

    // 0x14198e061: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3863;

    // 0x14198e095: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t496;
    *(uint8_t*)0x7fff001fedc6 = t497;
    *(uint8_t*)0x7fff001fedc5 = t498;
    *(uint8_t*)0x7fff001fedc4 = t499;
    *(uint8_t*)0x7fff001fedc3 = t500;
    *(uint8_t*)0x7fff001fedc2 = t501;
    *(uint8_t*)0x7fff001fedc1 = t502;
    *(uint64_t*)0x7fff001fedc0 = v3060;

    // 0x14198e0ad: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2858;

    // 0x14198e0c6: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e0c9: adc r8d, r15d
    *(bytes<0>*)<sym> = t503;

    // 0x14198e101: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2e0db4bd7df73e5e;

    // 0x14198e163: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3849;

    // 0x14198e171: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0xc7;
    *(uint8_t*)0x7fff001fecc6 = 0x7f;
    *(uint8_t*)0x7fff001fecc5 = 0x14;
    *(uint8_t*)0x7fff001fecc4 = 0x32;
    *(uint8_t*)0x7fff001fecc3 = 0x90;
    *(uint8_t*)0x7fff001fecc2 = 0x9a;
    *(uint8_t*)0x7fff001fecc1 = 0x8;
    *(uint64_t*)0x7fff001fecc0 = v4207;

    // 0x14198e195: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xed;
    *(uint8_t*)0x7fff001fedae = 0x93;
    *(uint8_t*)0x7fff001fedad = 0x75;
    *(uint8_t*)0x7fff001fedac = 0x6a;
    *(uint8_t*)0x7fff001fedab = 0x58;
    *(uint8_t*)0x7fff001fedaa = 0xe;
    *(uint8_t*)0x7fff001feda9 = 0x26;
    *(uint64_t*)0x7fff001feda8 = v2809;

    // 0x14198e19f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x99;
    *(uint8_t*)0x7fff001fedee = 0xac;
    *(uint8_t*)0x7fff001feded = 0x78;
    *(uint8_t*)0x7fff001fedec = 0xe4;
    *(uint8_t*)0x7fff001fedeb = 0x71;
    *(uint8_t*)0x7fff001fedea = 0x58;
    *(uint8_t*)0x7fff001fede9 = 0x28;
    *(uint64_t*)0x7fff001fede8 = v4259;

    // 0x14198e1ef: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t504;
    *(uint8_t*)0x7fff001fecd6 = t505;
    *(uint8_t*)0x7fff001fecd5 = t506;
    *(uint8_t*)0x7fff001fecd4 = t507;
    *(uint8_t*)0x7fff001fecd3 = t508;
    *(uint8_t*)0x7fff001fecd2 = t509;
    *(uint8_t*)0x7fff001fecd1 = t510;
    *(uint64_t*)0x7fff001fecd0 = v4332;

    // 0x14198e1f9: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4089;

    // 0x14198e204: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t511;
    *(uint8_t*)0x7fff001fecde = t512;
    *(uint8_t*)0x7fff001fecdd = t513;
    *(uint8_t*)0x7fff001fecdc = t514;
    *(uint8_t*)0x7fff001fecdb = t515;
    *(uint8_t*)0x7fff001fecda = t516;
    *(uint8_t*)0x7fff001fecd9 = t517;
    *(uint64_t*)0x7fff001fecd8 = v4370;

    // 0x14198e20f: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x38;
    *(uint8_t*)0x7fff001fecce = 0x81;
    *(uint8_t*)0x7fff001feccd = 0x6b;
    *(uint8_t*)0x7fff001feccc = 0xcc;
    *(uint8_t*)0x7fff001feccb = 0x6f;
    *(uint8_t*)0x7fff001fecca = 0x85;
    *(uint8_t*)0x7fff001fecc9 = 0xe7;
    *(uint64_t*)0x7fff001fecc8 = v4385;

    // 0x14198e21a: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4400;

    // 0x14198e241: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4441;

    // 0x14198e293: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e29c: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e2be: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v4537;

    // 0x14198e2e3: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e2ea: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e2fe: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e30e: movdqu xmmword ptr [rdx + r10], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint8_t*)0x7fff001fec87 = 0x9c;
    *(uint8_t*)0x7fff001fec86 = 0x5c;
    *(uint8_t*)0x7fff001fec85 = 0x33;
    *(uint8_t*)0x7fff001fec84 = 0x66;
    *(uint8_t*)0x7fff001fec83 = 0x8b;
    *(uint8_t*)0x7fff001fec82 = 0x6c;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffff9c5c33668b6c8148;

    // 0x14198e31c: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e373: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e383: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e38d: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e3b5: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0xc;
    *(uint8_t*)0x7fff001fecf6 = 0x63;
    *(uint8_t*)0x7fff001fecf5 = 0x99;
    *(uint8_t*)0x7fff001fecf4 = 0x94;
    *(uint8_t*)0x7fff001fecf3 = 0xab;
    *(uint8_t*)0x7fff001fecf2 = 0xd0;
    *(uint8_t*)0x7fff001fecf1 = 0x59;
    *(uint64_t*)0x7fff001fecf0 = v5032;

    // 0x14198e422: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0xc;
    *(uint8_t*)0x7fff001fecee = 0x63;
    *(uint8_t*)0x7fff001feced = 0x99;
    *(uint8_t*)0x7fff001fecec = 0x94;
    *(uint8_t*)0x7fff001feceb = 0xab;
    *(uint8_t*)0x7fff001fecea = 0xd0;
    *(uint8_t*)0x7fff001fece9 = 0x59;
    *(uint64_t*)0x7fff001fece8 = v5146;

    // 0x14198e523: mov word ptr [rcx + r10], bx
    *(uint8_t*)0x7fff001fec81 = 0x7f;
    *(uint16_t*)0x7fff001fec80 = 0x7f18;

    // 0x14198e53c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x466fe3d2918124d4;

    // 0x14198e5cc: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5611;

    // 0x14198e5e6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5644;

    // 0x14198e5ff: cmp r9, rcx
    *(bytes<0>*)<sym> = t518;

    // 0x14198e606: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5692;

    // 0x14198e610: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5705;

    // 0x14198e652: cmp rdi, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x14198e658: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5795;

    // 0x14198e663: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t520;
    *(uint8_t*)0x7fff001fee2f = t520;

    // 0x14198e696: mov edx, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x14198e6b1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x14198e6b8: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5915;

    // 0x14198e6c3: mov r8d, esi
    *(bytes<0>*)<sym> = t523;

    // 0x14198e6c6: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t524;
    *(uint32_t*)0x7fff001fed94 = t523;

    // 0x14198e6fb: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t525;
    *(uint8_t*)0x7fff001fecfe = t526;
    *(uint8_t*)0x7fff001fecfd = t527;
    *(uint8_t*)0x7fff001fecfc = t528;
    *(uint8_t*)0x7fff001fecfb = t529;
    *(uint8_t*)0x7fff001fecfa = t530;
    *(uint8_t*)0x7fff001fecf9 = t531;
    *(uint64_t*)0x7fff001fecf8 = v5991;

    // 0x14198e7c9: movzx edx, dl
    *(bytes<0>*)<sym> = t532;
    *(bytes<0>*)<sym> = t533;

    // 0x14198e7cc: and edx, r8d
    *(bytes<0>*)<sym> = t534;

    // 0x14198e7cf: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t535;
    *(uint8_t*)0x7fff001fee1e = t536;
    *(uint8_t*)0x7fff001fee1d = t537;
    *(uint8_t*)0x7fff001fee1c = t538;
    *(uint8_t*)0x7fff001fee1b = t539;
    *(uint8_t*)0x7fff001fee1a = t540;
    *(uint8_t*)0x7fff001fee19 = t541;
    *(uint64_t*)0x7fff001fee18 = v6233;

    // 0x14198e7da: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t542;
    *(uint8_t*)0x7fff001fed46 = t543;
    *(uint8_t*)0x7fff001fed45 = t544;
    *(uint8_t*)0x7fff001fed44 = t545;
    *(uint8_t*)0x7fff001fed43 = t546;
    *(uint8_t*)0x7fff001fed42 = t547;
    *(uint8_t*)0x7fff001fed41 = t548;
    *(uint64_t*)0x7fff001fed40 = v6253;

    // 0x14198e7f5: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5642;

    // 0x14198e800: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t549;
    *(uint8_t*)0x7fff001fedd6 = t550;
    *(uint8_t*)0x7fff001fedd5 = t551;
    *(uint8_t*)0x7fff001fedd4 = t552;
    *(uint8_t*)0x7fff001fedd3 = t553;
    *(uint8_t*)0x7fff001fedd2 = t554;
    *(uint8_t*)0x7fff001fedd1 = t555;
    *(uint64_t*)0x7fff001fedd0 = v6279;

    // 0x14198e814: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6317;

    // 0x14198e81f: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t556;
    *(uint8_t*)0x7fff001fed16 = t557;
    *(uint8_t*)0x7fff001fed15 = t558;
    *(uint8_t*)0x7fff001fed14 = t559;
    *(uint8_t*)0x7fff001fed13 = t560;
    *(uint8_t*)0x7fff001fed12 = t561;
    *(uint8_t*)0x7fff001fed11 = t562;
    *(uint64_t*)0x7fff001fed10 = v6334;

    // 0x14198e86d: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t563;
    *(uint8_t*)0x7fff001fed26 = t564;
    *(uint8_t*)0x7fff001fed25 = t565;
    *(uint8_t*)0x7fff001fed24 = t566;
    *(uint8_t*)0x7fff001fed23 = t567;
    *(uint8_t*)0x7fff001fed22 = t568;
    *(uint8_t*)0x7fff001fed21 = t569;
    *(uint64_t*)0x7fff001fed20 = v6430;

    // 0x14198e89f: movzx ecx, dl
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x14198e8a2: and r11d, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x14198e8a5: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t573;
    *(uint8_t*)0x7fff001fee06 = t574;
    *(uint8_t*)0x7fff001fee05 = t575;
    *(uint8_t*)0x7fff001fee04 = t576;
    *(uint8_t*)0x7fff001fee03 = t577;
    *(uint8_t*)0x7fff001fee02 = t578;
    *(uint8_t*)0x7fff001fee01 = t579;
    *(uint64_t*)0x7fff001fee00 = v6497;

    // 0x14198e8b6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t580;
    *(uint8_t*)0x7fff001fed1e = t581;
    *(uint8_t*)0x7fff001fed1d = t582;
    *(uint8_t*)0x7fff001fed1c = t583;
    *(uint8_t*)0x7fff001fed1b = t584;
    *(uint8_t*)0x7fff001fed1a = t585;
    *(uint8_t*)0x7fff001fed19 = t586;
    *(uint64_t*)0x7fff001fed18 = v6533;

    // 0x14198e9af: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6825;

    // 0x14198e9f9: cmp r11, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x14198ea16: movzx eax, al
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x14198ea19: and ecx, eax
    *(bytes<0>*)<sym> = t590;

    // 0x14198ea7e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xcf;
    *(uint8_t*)0x7fff001fedd6 = 0xfb;
    *(uint8_t*)0x7fff001fedd5 = 0xf7;
    *(uint8_t*)0x7fff001fedd4 = 0xa2;
    *(uint8_t*)0x7fff001fedd3 = 0x48;
    *(uint8_t*)0x7fff001fedd2 = 0xc3;
    *(uint8_t*)0x7fff001fedd1 = 0x69;
    *(uint64_t*)0x7fff001fedd0 = v7064;

    // 0x14198eaa5: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t591;
    *(uint8_t*)0x7fff001fed3e = t592;
    *(uint8_t*)0x7fff001fed3d = t593;
    *(uint8_t*)0x7fff001fed3c = t594;
    *(uint8_t*)0x7fff001fed3b = t595;
    *(uint8_t*)0x7fff001fed3a = t596;
    *(uint8_t*)0x7fff001fed39 = t597;
    *(uint64_t*)0x7fff001fed38 = v6948;

    // 0x14198eab3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t598;
    *(uint8_t*)0x7fff001fedf6 = t599;
    *(uint8_t*)0x7fff001fedf5 = t600;
    *(uint8_t*)0x7fff001fedf4 = t601;
    *(uint8_t*)0x7fff001fedf3 = t602;
    *(uint8_t*)0x7fff001fedf2 = t603;
    *(uint8_t*)0x7fff001fedf1 = t604;
    *(uint64_t*)0x7fff001fedf0 = v7150;

    // 0x14198eb4d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t605;
    *(uint8_t*)0x7fff001fee26 = t606;
    *(uint8_t*)0x7fff001fee25 = t607;
    *(uint8_t*)0x7fff001fee24 = t608;
    *(uint8_t*)0x7fff001fee23 = t609;
    *(uint8_t*)0x7fff001fee22 = t610;
    *(uint8_t*)0x7fff001fee21 = t611;
    *(uint64_t*)0x7fff001fee20 = v7345;

    // 0x14198eb54: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t612;
    *(uint8_t*)0x7fff001fedb6 = t613;
    *(uint8_t*)0x7fff001fedb5 = t614;
    *(uint8_t*)0x7fff001fedb4 = t615;
    *(uint8_t*)0x7fff001fedb3 = t616;
    *(uint8_t*)0x7fff001fedb2 = t617;
    *(uint8_t*)0x7fff001fedb1 = t618;
    *(uint64_t*)0x7fff001fedb0 = v7369;

    // 0x14198eb5f: mov r13d, esi
    *(bytes<0>*)<sym> = t619;

    // 0x14198eba9: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t620;
    *(uint8_t*)0x7fff001fedbe = t621;
    *(uint8_t*)0x7fff001fedbd = t622;
    *(uint8_t*)0x7fff001fedbc = t623;
    *(uint8_t*)0x7fff001fedbb = t624;
    *(uint8_t*)0x7fff001fedba = t625;
    *(uint8_t*)0x7fff001fedb9 = t626;
    *(uint64_t*)0x7fff001fedb8 = v7466;

    // 0x14198ebc1: mov edx, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x14198ebe9: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t628;
    *(uint8_t*)0x7fff001fedc6 = t629;
    *(uint8_t*)0x7fff001fedc5 = t630;
    *(uint8_t*)0x7fff001fedc4 = t631;
    *(uint8_t*)0x7fff001fedc3 = t632;
    *(uint8_t*)0x7fff001fedc2 = t633;
    *(uint8_t*)0x7fff001fedc1 = t634;
    *(uint64_t*)0x7fff001fedc0 = v7543;

    // 0x14198ebf3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t635;
    *(uint8_t*)0x7fff001fedce = t636;
    *(uint8_t*)0x7fff001fedcd = t637;
    *(uint8_t*)0x7fff001fedcc = t638;
    *(uint8_t*)0x7fff001fedcb = t639;
    *(uint8_t*)0x7fff001fedca = t640;
    *(uint8_t*)0x7fff001fedc9 = t641;
    *(uint64_t*)0x7fff001fedc8 = v7560;

    // 0x14198ebf7: movzx r14d, dl
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x14198ebfb: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t644;
    *(uint8_t*)0x7fff001fedde = t645;
    *(uint8_t*)0x7fff001feddd = t646;
    *(uint8_t*)0x7fff001feddc = t647;
    *(uint8_t*)0x7fff001feddb = t648;
    *(uint8_t*)0x7fff001fedda = t649;
    *(uint8_t*)0x7fff001fedd9 = t650;
    *(uint64_t*)0x7fff001fedd8 = v7580;

    // 0x14198ec10: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t651;
    *(uint8_t*)0x7fff001fed9e = t652;
    *(uint8_t*)0x7fff001fed9d = t653;
    *(uint8_t*)0x7fff001fed9c = t654;
    *(uint8_t*)0x7fff001fed9b = t655;
    *(uint8_t*)0x7fff001fed9a = t656;
    *(uint8_t*)0x7fff001fed99 = t657;
    *(uint64_t*)0x7fff001fed98 = v7606;

    // 0x14198ec58: or eax, edi
    *(bytes<0>*)<sym> = t658;

    // 0x14198ec5a: cmp r9, rcx
    *(bytes<0>*)<sym> = t659;

    // 0x14198ec5d: adc r11d, edi
    *(bytes<0>*)<sym> = t660;

    // 0x14198ec63: cmp r9, rsi
    *(bytes<0>*)<sym> = t661;

    // 0x14198ec66: sbb r11d, eax
    *(bytes<0>*)<sym> = t662;

    // 0x14198ed69: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t663;
    *(uint8_t*)0x7fff001fee16 = t664;
    *(uint8_t*)0x7fff001fee15 = t665;
    *(uint8_t*)0x7fff001fee14 = t666;
    *(uint8_t*)0x7fff001fee13 = t667;
    *(uint8_t*)0x7fff001fee12 = t668;
    *(uint8_t*)0x7fff001fee11 = t669;
    *(uint64_t*)0x7fff001fee10 = v8012;

    // 0x14198edf1: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t523;

    // 0x14198edfd: movzx ebx, al
    *(bytes<0>*)<sym> = t670;
    *(bytes<0>*)<sym> = t671;

    // 0x14198ee07: and eax, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x14198ee09: or eax, r11d
    *(bytes<0>*)<sym> = t673;

    // 0x14198ee13: or eax, r13d
    *(bytes<0>*)<sym> = t674;

    // 0x14198ee1a: or eax, edi
    *(bytes<0>*)<sym> = t675;

    // 0x14198ee49: mov qword ptr [r9 + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0xc;
    *(uint8_t*)0x7fff001ff00e = 0x63;
    *(uint8_t*)0x7fff001ff00d = 0x99;
    *(uint8_t*)0x7fff001ff00c = 0x94;
    *(uint8_t*)0x7fff001ff00b = 0xab;
    *(uint8_t*)0x7fff001ff00a = 0xd0;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v8234;

    // 0x14198ee7a: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = t676;
    *(uint8_t*)0x7fff001fee46 = t677;
    *(uint8_t*)0x7fff001fee45 = t678;
    *(uint8_t*)0x7fff001fee44 = t679;
    *(uint8_t*)0x7fff001fee43 = t680;
    *(uint8_t*)0x7fff001fee42 = t681;
    *(uint8_t*)0x7fff001fee41 = t682;
    *(uint64_t*)0x7fff001fee40 = v8279;

    // 0x14198ee81: mov qword ptr [r9 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t683;
    *(uint8_t*)0x7fff001fee4e = t684;
    *(uint8_t*)0x7fff001fee4d = t685;
    *(uint8_t*)0x7fff001fee4c = t686;
    *(uint8_t*)0x7fff001fee4b = t687;
    *(uint8_t*)0x7fff001fee4a = t688;
    *(uint8_t*)0x7fff001fee49 = t689;
    *(uint64_t*)0x7fff001fee48 = v8292;

    // 0x14198ee8c: mov qword ptr [r9 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t690;
    *(uint8_t*)0x7fff001fee76 = t691;
    *(uint8_t*)0x7fff001fee75 = t692;
    *(uint8_t*)0x7fff001fee74 = t693;
    *(uint8_t*)0x7fff001fee73 = t694;
    *(uint8_t*)0x7fff001fee72 = t695;
    *(uint8_t*)0x7fff001fee71 = t696;
    *(uint64_t*)0x7fff001fee70 = v8305;

    // 0x14198ee94: mov qword ptr [r9 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t697;
    *(uint8_t*)0x7fff001feece = t698;
    *(uint8_t*)0x7fff001feecd = t699;
    *(uint8_t*)0x7fff001feecc = t700;
    *(uint8_t*)0x7fff001feecb = t701;
    *(uint8_t*)0x7fff001feeca = t702;
    *(uint8_t*)0x7fff001feec9 = t703;
    *(uint64_t*)0x7fff001feec8 = v8318;

    // 0x14198ee9b: mov qword ptr [r9 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t704;
    *(uint8_t*)0x7fff001fef2e = t705;
    *(uint8_t*)0x7fff001fef2d = t706;
    *(uint8_t*)0x7fff001fef2c = t707;
    *(uint8_t*)0x7fff001fef2b = t708;
    *(uint8_t*)0x7fff001fef2a = t709;
    *(uint8_t*)0x7fff001fef29 = t710;
    *(uint64_t*)0x7fff001fef28 = v7821;

    // 0x14198eea2: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t711;
    *(uint8_t*)0x7fff001fef36 = t712;
    *(uint8_t*)0x7fff001fef35 = t713;
    *(uint8_t*)0x7fff001fef34 = t714;
    *(uint8_t*)0x7fff001fef33 = t715;
    *(uint8_t*)0x7fff001fef32 = t716;
    *(uint8_t*)0x7fff001fef31 = t717;
    *(uint64_t*)0x7fff001fef30 = v7933;

    // 0x14198eead: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t718;
    *(uint8_t*)0x7fff001fef46 = t719;
    *(uint8_t*)0x7fff001fef45 = t720;
    *(uint8_t*)0x7fff001fef44 = t721;
    *(uint8_t*)0x7fff001fef43 = t722;
    *(uint8_t*)0x7fff001fef42 = t723;
    *(uint8_t*)0x7fff001fef41 = t724;
    *(uint64_t*)0x7fff001fef40 = v8353;

    // 0x14198eeb4: mov qword ptr [r9 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t725;
    *(uint8_t*)0x7fff001fef66 = t726;
    *(uint8_t*)0x7fff001fef65 = t727;
    *(uint8_t*)0x7fff001fef64 = t728;
    *(uint8_t*)0x7fff001fef63 = t729;
    *(uint8_t*)0x7fff001fef62 = t730;
    *(uint8_t*)0x7fff001fef61 = t731;
    *(uint64_t*)0x7fff001fef60 = v8035;

    // 0x14198eebb: mov qword ptr [r9 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t732;
    *(uint8_t*)0x7fff001fefae = t733;
    *(uint8_t*)0x7fff001fefad = t734;
    *(uint8_t*)0x7fff001fefac = t735;
    *(uint8_t*)0x7fff001fefab = t736;
    *(uint8_t*)0x7fff001fefaa = t737;
    *(uint8_t*)0x7fff001fefa9 = t738;
    *(uint64_t*)0x7fff001fefa8 = v8222;

    // 0x14198eec2: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t739;
    *(uint8_t*)0x7fff001fefa6 = t740;
    *(uint8_t*)0x7fff001fefa5 = t741;
    *(uint8_t*)0x7fff001fefa4 = t742;
    *(uint8_t*)0x7fff001fefa3 = t743;
    *(uint8_t*)0x7fff001fefa2 = t744;
    *(uint8_t*)0x7fff001fefa1 = t745;
    *(uint64_t*)0x7fff001fefa0 = v8214;

    // 0x14198eed5: movzx ecx, cl
    *(bytes<0>*)<sym> = t746;
    *(bytes<0>*)<sym> = t747;

    // 0x14198eed8: movzx eax, al
    *(bytes<0>*)<sym> = t748;
    *(bytes<0>*)<sym> = t749;

    // 0x14198eedb: and eax, ecx
    *(bytes<0>*)<sym> = t750;

    // 0x14198eee8: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t751;
    *(uint8_t*)0x7fff001fefb6 = t752;
    *(uint8_t*)0x7fff001fefb5 = t753;
    *(uint8_t*)0x7fff001fefb4 = t754;
    *(uint8_t*)0x7fff001fefb3 = t755;
    *(uint8_t*)0x7fff001fefb2 = t756;
    *(uint8_t*)0x7fff001fefb1 = t757;
    *(uint64_t*)0x7fff001fefb0 = v8444;

    // 0x14198ef5e: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t758;
    *(uint8_t*)0x7fff001fefde = t759;
    *(uint8_t*)0x7fff001fefdd = t760;
    *(uint8_t*)0x7fff001fefdc = t761;
    *(uint8_t*)0x7fff001fefdb = t762;
    *(uint8_t*)0x7fff001fefda = t763;
    *(uint8_t*)0x7fff001fefd9 = t764;
    *(uint64_t*)0x7fff001fefd8 = v8571;

    // 0x14198ef79: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t765;
    *(uint8_t*)0x7fff001fefe6 = t766;
    *(uint8_t*)0x7fff001fefe5 = t767;
    *(uint8_t*)0x7fff001fefe4 = t768;
    *(uint8_t*)0x7fff001fefe3 = t769;
    *(uint8_t*)0x7fff001fefe2 = t770;
    *(uint8_t*)0x7fff001fefe1 = t771;
    *(uint64_t*)0x7fff001fefe0 = v8600;

    // 0x14049bc8e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x14049bc93;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t772;

    // 0x14049bc9b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xbc;
    *(uint64_t*)0x7fff001feff8 = 0x14049bc9f;

    // 0xc639994abd05907: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t773;
    *(uint8_t*)0xc639994abd05907 = t773;

    // 0xc639994abd05909: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t774;
    *(uint8_t*)0xc639994abd05907 = t774;

    // 0xc639994abd0590b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t775;
    *(uint8_t*)0xc639994abd05907 = t775;

    // 0xc639994abd0590d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t776;
    *(uint8_t*)0xc639994abd05907 = t776;

    // 0xc639994abd0590f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t777;
    *(uint8_t*)0xc639994abd05907 = t777;

    // 0xc639994abd05911: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t778;
    *(uint8_t*)0xc639994abd05907 = t778;

    // 0xc639994abd05913: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t779;
    *(uint8_t*)0xc639994abd05907 = t779;

    // 0xc639994abd05915: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t780;
    *(uint8_t*)0xc639994abd05907 = t780;

    // 0xc639994abd05917: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t781;
    *(uint8_t*)0xc639994abd05907 = t781;

    // 0xc639994abd05919: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t782;
    *(uint8_t*)0xc639994abd05907 = t782;

    // 0xc639994abd0591b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t783;
    *(uint8_t*)0xc639994abd05907 = t783;

    // 0xc639994abd0591d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t784;
    *(uint8_t*)0xc639994abd05907 = t784;

    // 0xc639994abd0591f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t785;
    *(uint8_t*)0xc639994abd05907 = t785;

    // 0xc639994abd05921: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t786;
    *(uint8_t*)0xc639994abd05907 = t786;

    // 0xc639994abd05923: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t787;
    *(uint8_t*)0xc639994abd05907 = t787;

    // 0xc639994abd05925: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t788;
    *(uint8_t*)0xc639994abd05907 = t788;

    // 0xc639994abd05927: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t789;
    *(uint8_t*)0xc639994abd05907 = t789;

    // 0xc639994abd05929: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t790;
    *(uint8_t*)0xc639994abd05907 = t790;

    // 0xc639994abd0592b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t791;
    *(uint8_t*)0xc639994abd05907 = t791;

    // 0xc639994abd0592d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t792;
    *(uint8_t*)0xc639994abd05907 = t792;

    // 0xc639994abd0592f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t793;
    *(uint8_t*)0xc639994abd05907 = t793;

    // 0xc639994abd05931: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t794;
    *(uint8_t*)0xc639994abd05907 = t794;

    // 0xc639994abd05933: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t795;
    *(uint8_t*)0xc639994abd05907 = t795;

    // 0xc639994abd05935: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t796;
    *(uint8_t*)0xc639994abd05907 = t796;

    // 0xc639994abd05937: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t797;
    *(uint8_t*)0xc639994abd05907 = t797;

    // 0xc639994abd05939: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t798;
    *(uint8_t*)0xc639994abd05907 = t798;

    // 0xc639994abd0593b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t799;
    *(uint8_t*)0xc639994abd05907 = t799;

    // 0xc639994abd0593d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t800;
    *(uint8_t*)0xc639994abd05907 = t800;

    // 0xc639994abd0593f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t801;
    *(uint8_t*)0xc639994abd05907 = t801;

    // 0xc639994abd05941: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t802;
    *(uint8_t*)0xc639994abd05907 = t802;

    // 0xc639994abd05943: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t803;
    *(uint8_t*)0xc639994abd05907 = t803;

    // 0xc639994abd05945: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t804;
    *(uint8_t*)0xc639994abd05907 = t804;

    // 0xc639994abd05947: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t805;
    *(uint8_t*)0xc639994abd05907 = t805;

    // 0xc639994abd05949: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t806;
    *(uint8_t*)0xc639994abd05907 = t806;

    // 0xc639994abd0594b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t807;
    *(uint8_t*)0xc639994abd05907 = t807;

    // 0xc639994abd0594d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t808;
    *(uint8_t*)0xc639994abd05907 = t808;

    // 0xc639994abd0594f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t809;
    *(uint8_t*)0xc639994abd05907 = t809;

    // 0xc639994abd05951: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t810;
    *(uint8_t*)0xc639994abd05907 = t810;

    // 0xc639994abd05953: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t811;
    *(uint8_t*)0xc639994abd05907 = t811;

    // 0xc639994abd05955: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t812;
    *(uint8_t*)0xc639994abd05907 = t812;

    // 0xc639994abd05957: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t813;
    *(uint8_t*)0xc639994abd05907 = t813;

    // 0xc639994abd05959: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t814;
    *(uint8_t*)0xc639994abd05907 = t814;

    // 0xc639994abd0595b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t815;
    *(uint8_t*)0xc639994abd05907 = t815;
```
