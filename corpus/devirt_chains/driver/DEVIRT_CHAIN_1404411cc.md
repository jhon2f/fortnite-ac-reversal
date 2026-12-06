# Devirtualized pseudocode — chain driver_1404411cc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404411cc` |
| seed | `0xaf60ebcbc14decaf` |
| insns_emulated | `3895` |
| expected_insns | `1244` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42872164ab55a42f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1158 |
| raw mem_writes | 6492 |
| stmts after lifting | 2556 |
| constant-only writes before fold | 1339 |
| constant-only writes after fold  | 1339 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 666 |
| CSE duplicate RHS avoided | 87 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x42872164ab558ff5
   rcx = 0xfed80300
   rdx = 0x2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x42872164ab55a431
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2800)
    t2 = zext<?>(v2805)
    t3 = (v2813 >> 0x1c)
    t4 = concat(0x0, ((v2844 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2852)
    t6 = (v2861 << 0x1c)
    t7 = (v2806 | v2863)
    t8 = (v2877 >> 0x38)
    t9 = concat(extract<63:8>(v2853), ((v2891 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2844 == 1) ? 0x1 : 0x0) & ((v2891 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2844 == 1) ? 0x1 : 0x0) & ((v2891 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2879)))
   t12 = zext<?>(v2911)
   t13 = (v2912 << 0x38)
   t14 = (v2921 & v2870)
   t15 = (v2923 | v2914)
   t16 = (v3035 - v2937)
   t17 = zext<?>(v4088)
   t18 = zext<?>(v4126)
   t19 = zext<?>(v4134)
   t20 = zext<?>(v4142)
   t21 = zext<?>(v4161)
   t22 = zext<?>(v4171)
   t23 = zext<?>(v4243)
   t24 = zext<?>(v4267)
   t25 = zext<?>(v4275)
   t26 = zext<?>(v4283)
   t27 = zext<?>(v4298)
   t28 = concat(extract<63:8>(v4143), 0x0)
   t29 = concat(extract<63:8>(v4172), 0x1)
   t30 = concat(extract<63:8>(v4299), extract<7:0>(v4298))
   t31 = zext<?>(v4437)
   t32 = zext<?>(v4446)
   t33 = zext<?>(v4449)
   t34 = zext<?>(v4457)
   t35 = zext<?>(v5115)
   t36 = concat(extract<63:8>(v5116), (extract<7:0>(v5115) ^ 0x1))
   t37 = zext<?>(v5138)
   t38 = zext<?>(v5152)
   t39 = (v5435 * v5433)
   t40 = (v5495 ^ v5491)
   t41 = (v5497 * v5491)
   t42 = (v5508 >> 0x3c)
   t43 = (v5517 >> 0x20)
   t44 = (v5519 >> (zext<64>(extract<7:0>(v5510)) & 0x3f))
   t45 = (v5526 ^ v5504)
   t46 = (v5542 ^ v5540)
   t47 = (v5544 * v5540)
   t48 = (v5555 >> 0x3c)
   t49 = (v5564 >> 0x20)
   t50 = (v5566 >> (zext<64>(extract<7:0>(v5557)) & 0x3f))
   t51 = (v5533 * v5491)
   t52 = (v5573 ^ v5551)
   t53 = (v5584 * v5540)
   t54 = (v5599 * v5437)
   t55 = (v5605 + v5601)
   t56 = (v5580 ^ v5591)
   t57 = (v5653 ^ v5646)
   t58 = concat(0x1c859, ((v5660 == 1) ? 0x1 : 0x0))
   t59 = (v5681 ^ v5679)
   t60 = (v5683 * v5679)
   t61 = (v5694 >> 0x3c)
   t62 = (v5703 >> 0x20)
   t63 = (v5705 >> (zext<64>(extract<7:0>(v5696)) & 0x3f))
   t64 = (v5712 ^ v5690)
   t65 = (v5730 * v5679)
   t66 = (v5737 ^ v5591)
   t67 = (v5748 ^ v5741)
   t68 = concat(extract<63:8>(v4458), ((v5755 == 1) ? 0x1 : 0x0))
   t69 = (v5776 ^ v5774)
   t70 = (v5778 * v5774)
   t71 = (v5789 >> 0x3c)
   t72 = (v5798 >> 0x20)
   t73 = (v5800 >> (zext<64>(extract<7:0>(v5791)) & 0x3f))
   t74 = (v5807 ^ v5785)
   t75 = (v5814 * v5774)
   t76 = (v5821 ^ v5591)
   t77 = (v5832 ^ v5825)
   t78 = concat(extract<63:8>(v5785), ((v5839 == 1) ? 0x1 : 0x0))
   t79 = (v5860 ^ v5858)
   t80 = (v5862 * v5858)
   t81 = (v5873 >> 0x3c)
   t82 = (v5882 >> 0x20)
   t83 = (v5884 >> (zext<64>(extract<7:0>(v5875)) & 0x3f))
   t84 = (v5891 ^ v5869)
   t85 = (v5898 * v5858)
   t86 = (v5905 ^ v5591)
   t87 = zext<?>(v5998)
   t88 = concat(extract<63:8>(v5999), (((v5755 == 1) ? 0x1 : 0x0) & ((v5660 == 1) ? 0x1 : 0x0)))
   t89 = concat(extract<63:8>(v5999), ((((v5755 == 1) ? 0x1 : 0x0) & ((v5660 == 1) ? 0x1 : 0x0)) & ((v5839 == 1) ? 0x1 : 0x0)))
   t90 = zext<?>(v6016)
   t91 = zext<?>(v6019)
   t92 = (v5601 - v5642)
   t93 = (v6046 + v5909)
   t94 = (v6048 + v6038)
   t95 = (v6056 * v6020)
   t96 = (v6038 - v6064)
   t97 = (v6077 + v6098)
   t98 = (v6077 + v5985)
   t99 = (v6106 - v6102)
  t100 = (v6116 + v6108)
  t101 = (v6132 - v6130)
  t102 = (v6142 + v6134)
  t103 = (v6077 + v6203)
  t104 = (v6221 - v6102)
  t105 = (v6237 - v6247)
  t106 = (v6259 + v6251)
  t107 = (v5450 + v3965)
  t108 = (v6269 + v5642)
  t109 = (v6277 + v6064)
  t110 = (v6285 + v6130)
  t111 = (v6293 + v6247)
  t112 = (v6309 + v6301)
  t113 = (v6348 & v6344)
  t114 = (v6350 + v5153)
  t115 = (v6365 * v6357)
  t116 = (v6371 * v6367)
  t117 = (v6377 * v6367)
  t118 = (v6383 * v6357)
  t119 = (v6379 + v6385)
  t120 = (v6357 * v6397)
  t121 = (v6389 + v6346)
  t122 = (v6397 * v6346)
  t123 = (v6413 + v6389)
  t124 = (v6419 - v6409)
  t125 = (v6435 * v6437)
  t126 = (v6403 - v6409)
  t127 = (v6443 - v6439)
  t128 = (v6459 * v6417)
  t129 = (v6461 + v6389)
  t130 = (v6475 + v6389)
  t131 = (v6465 - v6409)
  t132 = (v6494 - v6490)
  t133 = (v6502 - v6439)
  t134 = (v6482 - v6409)
  t135 = (v6524 - v6490)
  t136 = (v6532 - v6439)
  t137 = (v6556 + v6548)
  t138 = (v6427 - v6439)
  t139 = (v6566 - v6490)
  t140 = (v6409 + v6399)
  t141 = (v6582 + v6373)
  t142 = (v6590 + v6439)
  t143 = (v6598 + v6490)
  t144 = (v6614 - v6630)
  t145 = (v6622 + v6630)
  t146 = (v6675 * v6677)
  t147 = (v6683 | v6405)
  t148 = zext<?>(v6708)
  t149 = zext<?>(v6720)
  t150 = (v6721 | v6685)
  t151 = (v6728 * v6677)
  t152 = (v6741 * v6739)
  t153 = (v6743 + v6679)
  t154 = (v6735 * v6673)
  t155 = (v6759 * v6677)
  t156 = (v6761 + v6755)
  t157 = (v6747 + v6775)
  t158 = (v6755 - v6775)
  t159 = (v6795 * v6677)
  t160 = (v6801 * v6677)
  t161 = (v6677 * v6739)
  t162 = (v6797 + v6787)
  t163 = (v6803 + v6821)
  t164 = (v6828 + v6787)
  t165 = (v6807 + v6787)
  t166 = (v6866 + v6882)
  t167 = (v6858 + v6894)
  t168 = (v6874 - v6894)
  t169 = zext<?>(v6955)
  t170 = zext<?>(v6965)
  t171 = zext<?>(v6982)
  t172 = (v6983 | v3873)
  t173 = (v6997 * v6990)
  t174 = (v7003 + v6999)
  t175 = (v7005 * v4004)
  t176 = (v7050 * v5426)
  t177 = (v7032 - v7058)
  t178 = (v7062 - v7094)
  t179 = (v7114 * v6020)
  t180 = (v7120 - v7116)
  t181 = (v7140 - v7116)
  t182 = (v7148 - v7136)
  t183 = (v7098 + v4989)
  t184 = (v7164 - v7116)
  t185 = (v7172 - v7136)
  t186 = (v7136 + v7116)
  t187 = (v7058 + v7038)
  t188 = (v7196 + v7094)
  t189 = (v7106 - v7188)
  t190 = (v7204 + v7188)
  t191 = (v7242 - v7260)
  t192 = (v7250 + v7260)
  t193 = (v7404 | v5655)
  t194 = (v7406 | v5750)
  t195 = concat(0x0, ((v7438 == 0) ? 0x1 : 0x0))
  t196 = concat(0x0, (((v7438 == 0) ? 0x1 : 0x0) & 0x52))
  t197 = zext<?>(v7457)
  t198 = zext<?>(v7464)
  t199 = (v7472 * v7479)
  t200 = (v7485 * v7481)
  t201 = (v7491 * v7481)
  t202 = (v7487 + v7479)
  t203 = (v6821 - v7479)
  t204 = (v7505 + v7513)
  t205 = (v7515 + v7493)
  t206 = (v7497 + v7531)
  t207 = (v7493 - v7531)
  t208 = concat(extract<63:8>(v7581), (v5137 & 0x1))
  t209 = zext<?>(v7599)
  t210 = concat(extract<63:8>(v7581), 0x0)
  t211 = concat(extract<63:8>(v7609), (v5137 & 0x1))
  t212 = concat(extract<63:8>(v7581), (((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0))
  t213 = concat(extract<63:8>(v7609), ((v5137 & 0x1) & 0x7))
  t214 = zext<?>(v7644)
  t215 = concat(extract<63:8>(v7645), ((((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0) - zext<?>(v7638)))
  t216 = zext<?>(v7672)
  t217 = concat(extract<63:8>(v7673), (extract<7:0>((v7647 * 0x8)) | ((v5137 & 0x1) & 0x7)))
  t218 = concat(0x7fff001fee, (((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0))
  t219 = concat(extract<63:8>(v7673), ((extract<7:0>((v7647 * 0x8)) | ((v5137 & 0x1) & 0x7)) & 0x3f))
  t220 = concat(0x7fff001fee, ((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) << 0x6))
  t221 = concat(extract<63:8>(v7673), (((extract<7:0>((v7647 * 0x8)) | ((v5137 & 0x1) & 0x7)) & 0x3f) - ((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) << 0x6)))
  t222 = (v7827 & v7825)
  t223 = zext<?>(v7837)
  t224 = (v7838 | v7829)
  t225 = (v7847 * v7840)
  t226 = (v7855 * v7857)
  t227 = (v7853 * v7460)
  t228 = (v7867 * v7863)
  t229 = (v7869 + v7859)
  t230 = (v7881 * v7863)
  t231 = (v7883 + v7849)
  t232 = (v7857 * v7825)
  t233 = (v7901 * v7895)
  t234 = (v7909 * v7907)
  t235 = (v7907 + v7887)
  t236 = (v7897 + v7887)
  t237 = (v7903 + v7887)
  t238 = (v7911 + v7887)
  t239 = (v7951 + v7887)
  t240 = (v7873 + v7968)
  t241 = (v7923 - v7968)
  t242 = (v7931 - v7968)
  t243 = (v7939 - v7968)
  t244 = (v7958 - v7968)
  t245 = (v8012 * v6020)
  t246 = (v7988 - v8014)
  t247 = (v7996 - v8014)
  t248 = (v8004 - v8014)
  t249 = (v8014 + v8026)
  t250 = (v8030 - v8026)
  t251 = (v8038 - v8026)
  t252 = (v8082 + v8074)
  t253 = (v7972 + v8046)
  t254 = (v7980 - v8046)
  t255 = (v8108 + v8124)
  t256 = (v8116 - v8124)
  t257 = zext<?>(v8169)
  t258 = zext<?>(v8238)
  t259 = concat(0xe2382e, ((v5660 == 1) ? 0x1 : 0x0))
  t260 = concat(0xe2382e, (((v5660 == 1) ? 0x1 : 0x0) & ((v5839 == 1) ? 0x1 : 0x0)))
  t261 = concat(0xe2382e, ((((v5660 == 1) ? 0x1 : 0x0) & ((v5839 == 1) ? 0x1 : 0x0)) & ((v5755 == 1) ? 0x1 : 0x0)))
  t262 = zext<?>(v8260)
  t263 = zext<?>(v8263)
  t264 = (v8273 + v5909)
  t265 = zext<?>(v8302)
  t266 = zext<?>(v8311)
  t267 = zext<?>(v8320)
  t268 = zext<?>(v8333)
  t269 = zext<?>(v8336)
  t270 = zext<?>(v8345)
  t271 = zext<?>(v8354)
  t272 = zext<?>(v8436)
  t273 = zext<?>(v8445)
  t274 = zext<?>(v8454)
  t275 = zext<?>(v8476)
  t276 = zext<?>(v8485)
  t277 = zext<?>(v8494)
  t278 = zext<?>(v8503)
  t279 = zext<?>(v8563)
  t280 = zext<?>(v8572)
  t281 = zext<?>(v8581)
  t282 = zext<?>(v8590)
  t283 = zext<?>(v8611)
  t284 = zext<?>(v8620)
  t285 = zext<?>(v8629)
  t286 = (v8672 * v8697)
  t287 = (v8705 + v8681)
  t288 = (v8746 - v8729)
  t289 = (v8281 >> 0x10)
  t290 = (v8762 - v8729)
  t291 = (v8769 - v8758)
  t292 = (v8777 * v8785)
  t293 = (v8791 - v8729)
  t294 = (v8798 - v8758)
  t295 = (v8806 - v8787)
  t296 = (v8844 - v8729)
  t297 = (v8851 - v8758)
  t298 = (v8859 - v8787)
  t299 = (v8867 - v8822)
  t300 = (v8887 - v8729)
  t301 = (v8894 - v8758)
  t302 = (v8758 + v8729)
  t303 = (v8902 - v8787)
  t304 = (v8910 + v8787)
  t305 = (v8918 - v8822)
  t306 = (v8926 + v8822)
  t307 = (v8972 >> 0x20)
  t308 = (v9017 * v9025)
  t309 = (v9031 + v9027)
  t310 = (v9025 * v9054)
  t311 = (v9027 - v9041)
  t312 = (v9068 * v9060)
  t313 = (v9060 - v9070)
  t314 = (v9054 + v9074)
  t315 = (v9074 - v9090)
  t316 = (v9102 + v9094)
  t317 = (v9094 - v9112)
  t318 = (v9056 + v8709)
  t319 = (v9128 + v9041)
  t320 = (v9136 + v9070)
  t321 = (v9144 + v9090)
  t322 = (v9152 + v9112)
  t323 = (v9176 + v9168)
  t324 = (v9178 + v6325)
  t325 = extract<63:56>(v2048)
  t326 = extract<55:48>(v2048)
  t327 = extract<47:40>(v2048)
  t328 = extract<39:32>(v2048)
  t329 = extract<31:24>(v2048)
  t330 = extract<23:16>(v2048)
  t331 = extract<15:8>(v2048)
  t332 = extract<63:56>(v2050)
  t333 = extract<55:48>(v2050)
  t334 = extract<47:40>(v2050)
  t335 = extract<39:32>(v2050)
  t336 = extract<31:24>(v2050)
  t337 = extract<23:16>(v2050)
  t338 = extract<15:8>(v2050)
  t339 = extract<63:56>(v2054)
  t340 = extract<55:48>(v2054)
  t341 = extract<47:40>(v2054)
  t342 = extract<39:32>(v2054)
  t343 = extract<31:24>(v2054)
  t344 = extract<23:16>(v2054)
  t345 = extract<15:8>(v2054)
  t346 = extract<63:56>(v2058)
  t347 = extract<55:48>(v2058)
  t348 = extract<47:40>(v2058)
  t349 = extract<39:32>(v2058)
  t350 = extract<31:24>(v2058)
  t351 = extract<23:16>(v2058)
  t352 = extract<15:8>(v2058)
  t353 = extract<63:56>(v2056)
  t354 = extract<55:48>(v2056)
  t355 = extract<47:40>(v2056)
  t356 = extract<39:32>(v2056)
  t357 = extract<31:24>(v2056)
  t358 = extract<23:16>(v2056)
  t359 = extract<15:8>(v2056)
  t360 = extract<63:56>(v2051)
  t361 = extract<55:48>(v2051)
  t362 = extract<47:40>(v2051)
  t363 = extract<39:32>(v2051)
  t364 = extract<31:24>(v2051)
  t365 = extract<23:16>(v2051)
  t366 = extract<15:8>(v2051)
  t367 = extract<63:56>(v2053)
  t368 = extract<55:48>(v2053)
  t369 = extract<47:40>(v2053)
  t370 = extract<39:32>(v2053)
  t371 = extract<31:24>(v2053)
  t372 = extract<23:16>(v2053)
  t373 = extract<15:8>(v2053)
  t374 = extract<63:56>(v2055)
  t375 = extract<55:48>(v2055)
  t376 = extract<47:40>(v2055)
  t377 = extract<39:32>(v2055)
  t378 = extract<31:24>(v2055)
  t379 = extract<23:16>(v2055)
  t380 = extract<15:8>(v2055)
  t381 = extract<63:56>(v2057)
  t382 = extract<55:48>(v2057)
  t383 = extract<47:40>(v2057)
  t384 = extract<39:32>(v2057)
  t385 = extract<31:24>(v2057)
  t386 = extract<23:16>(v2057)
  t387 = extract<15:8>(v2057)
  t388 = extract<63:56>(v2403)
  t389 = extract<55:48>(v2403)
  t390 = extract<47:40>(v2403)
  t391 = extract<39:32>(v2403)
  t392 = extract<31:24>(v2403)
  t393 = extract<23:16>(v2403)
  t394 = extract<15:8>(v2403)
  t395 = extract<63:56>(v2059)
  t396 = extract<55:48>(v2059)
  t397 = extract<47:40>(v2059)
  t398 = extract<39:32>(v2059)
  t399 = extract<31:24>(v2059)
  t400 = extract<23:16>(v2059)
  t401 = extract<15:8>(v2059)
  t402 = extract<63:56>(v2049)
  t403 = extract<55:48>(v2049)
  t404 = extract<47:40>(v2049)
  t405 = extract<39:32>(v2049)
  t406 = extract<31:24>(v2049)
  t407 = extract<23:16>(v2049)
  t408 = extract<15:8>(v2049)
  t409 = extract<31:0>((0x1c + v2796))
  t410 = (v2800 & 0xfffffff)
  t411 = extract<63:56>(v2796)
  t412 = extract<55:48>(v2796)
  t413 = extract<47:40>(v2796)
  t414 = extract<39:32>(v2796)
  t415 = extract<31:24>(v2796)
  t416 = extract<23:16>(v2796)
  t417 = extract<15:8>(v2796)
  t418 = (v2805 - 0x1c)
  t419 = (extract<31:0>(v2828) + extract<31:0>(v2850))
  t420 = (v2852 & 0xfffffff)
  t421 = ((((v2844 == 1) ? 0x1 : 0x0) & ((v2891 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2879))
  t422 = zext<?>(v2910)
  t423 = extract<63:56>(v2930)
  t424 = extract<55:48>(v2930)
  t425 = extract<47:40>(v2930)
  t426 = extract<39:32>(v2930)
  t427 = extract<31:24>(v2930)
  t428 = extract<23:16>(v2930)
  t429 = extract<15:8>(v2930)
  t430 = extract<63:56>(v3097)
  t431 = extract<55:48>(v3097)
  t432 = extract<47:40>(v3097)
  t433 = extract<39:32>(v3097)
  t434 = extract<31:24>(v3097)
  t435 = extract<23:16>(v3097)
  t436 = extract<15:8>(v3097)
  t437 = extract<63:56>(v3950)
  t438 = extract<55:48>(v3950)
  t439 = extract<47:40>(v3950)
  t440 = extract<39:32>(v3950)
  t441 = extract<31:24>(v3950)
  t442 = extract<23:16>(v3950)
  t443 = extract<15:8>(v3950)
  t444 = extract<63:56>(v3978)
  t445 = extract<55:48>(v3978)
  t446 = extract<47:40>(v3978)
  t447 = extract<39:32>(v3978)
  t448 = extract<31:24>(v3978)
  t449 = extract<23:16>(v3978)
  t450 = extract<15:8>(v3978)
  t451 = extract<63:56>(v3991)
  t452 = extract<55:48>(v3991)
  t453 = extract<47:40>(v3991)
  t454 = extract<39:32>(v3991)
  t455 = extract<31:24>(v3991)
  t456 = extract<23:16>(v3991)
  t457 = extract<15:8>(v3991)
  t458 = extract<63:56>(v4043)
  t459 = extract<55:48>(v4043)
  t460 = extract<47:40>(v4043)
  t461 = extract<39:32>(v4043)
  t462 = extract<31:24>(v4043)
  t463 = extract<23:16>(v4043)
  t464 = extract<15:8>(v4043)
  t465 = extract<63:56>(v4056)
  t466 = extract<55:48>(v4056)
  t467 = extract<47:40>(v4056)
  t468 = extract<39:32>(v4056)
  t469 = extract<31:24>(v4056)
  t470 = extract<23:16>(v4056)
  t471 = extract<15:8>(v4056)
  t472 = (extract<31:0>(v3991) * 0x92e0dfc7)
  t473 = (v4088 & 0x3fff)
  t474 = (v4088 >> 0xe)
  t475 = (v4161 & 0x3fff)
  t476 = (0x3fff & v4161)
  t477 = (v4161 << 0xe)
  t478 = (v4275 | v4142)
  t479 = (v4088 >> 0x1c)
  t480 = (v4283 & 0xfffffff)
  t481 = extract<7:0>(v4298)
  t482 = zext<?>(v4445)
  t483 = (v4446 << 0x1c)
  t484 = (v4437 | v4449)
  t485 = (extract<31:0>(v5113) >> 0x4)
  t486 = extract<31:24>(v5115)
  t487 = extract<23:16>(v5115)
  t488 = extract<15:8>(v5115)
  t489 = extract<7:0>(v5115)
  t490 = (extract<7:0>(v5115) ^ 0x1)
  t491 = zext<?>(v5137)
  t492 = extract<63:56>(v5139)
  t493 = extract<55:48>(v5139)
  t494 = extract<47:40>(v5139)
  t495 = extract<39:32>(v5139)
  t496 = extract<31:24>(v5138)
  t497 = extract<23:16>(v5138)
  t498 = extract<15:8>(v5138)
  t499 = (v5138 & 0x1)
  t500 = extract<63:56>(v5153)
  t501 = extract<55:48>(v5153)
  t502 = extract<47:40>(v5153)
  t503 = extract<39:32>(v5153)
  t504 = extract<31:24>(v5152)
  t505 = extract<23:16>(v5152)
  t506 = extract<15:8>(v5152)
  t507 = extract<63:56>(v5426)
  t508 = extract<55:48>(v5426)
  t509 = extract<47:40>(v5426)
  t510 = extract<39:32>(v5426)
  t511 = extract<63:56>(v5655)
  t512 = extract<55:48>(v5655)
  t513 = extract<47:40>(v5655)
  t514 = extract<39:32>(v5655)
  t515 = extract<31:24>(v5655)
  t516 = extract<23:16>(v5655)
  t517 = extract<15:8>(v5655)
  t518 = ((v5660 == 1) ? 0x1 : 0x0)
  t519 = extract<31:24>(v4457)
  t520 = extract<23:16>(v4457)
  t521 = extract<15:8>(v4457)
  t522 = extract<7:0>(v4457)
  t523 = extract<63:56>(v5750)
  t524 = extract<55:48>(v5750)
  t525 = extract<47:40>(v5750)
  t526 = extract<39:32>(v5750)
  t527 = extract<31:24>(v5750)
  t528 = extract<23:16>(v5750)
  t529 = extract<15:8>(v5750)
  t530 = ((v5755 == 1) ? 0x1 : 0x0)
  t531 = extract<63:56>(v5834)
  t532 = extract<55:48>(v5834)
  t533 = extract<47:40>(v5834)
  t534 = extract<39:32>(v5834)
  t535 = extract<31:24>(v5834)
  t536 = extract<23:16>(v5834)
  t537 = extract<15:8>(v5834)
  t538 = ((v5839 == 1) ? 0x1 : 0x0)
  t539 = extract<63:56>(v5909)
  t540 = extract<55:48>(v5909)
  t541 = extract<47:40>(v5909)
  t542 = extract<39:32>(v5909)
  t543 = extract<31:24>(v5909)
  t544 = extract<23:16>(v5909)
  t545 = extract<15:8>(v5909)
  t546 = extract<31:0>(v5768)
  t547 = ((((v5755 == 1) ? 0x1 : 0x0) & ((v5660 == 1) ? 0x1 : 0x0)) & ((v5839 == 1) ? 0x1 : 0x0))
  t548 = zext<?>(v6015)
  t549 = (v6016 & 0x1)
  t550 = extract<63:56>(v6020)
  t551 = extract<55:48>(v6020)
  t552 = extract<47:40>(v6020)
  t553 = extract<39:32>(v6020)
  t554 = extract<31:24>(v6019)
  t555 = extract<23:16>(v6019)
  t556 = extract<15:8>(v6019)
  t557 = extract<63:56>(v6325)
  t558 = extract<55:48>(v6325)
  t559 = extract<47:40>(v6325)
  t560 = extract<39:32>(v6325)
  t561 = extract<31:24>(v6325)
  t562 = extract<23:16>(v6325)
  t563 = extract<15:8>(v6325)
  t564 = (0x1 & v5115)
  t565 = (v6708 & 0xff)
  t566 = extract<63:56>(v6918)
  t567 = extract<55:48>(v6918)
  t568 = extract<47:40>(v6918)
  t569 = extract<39:32>(v6918)
  t570 = extract<31:24>(v6918)
  t571 = extract<23:16>(v6918)
  t572 = extract<15:8>(v6918)
  t573 = (v6708 | 0x1)
  t574 = (v6955 | extract<31:0>(v6685))
  t575 = (v6965 & 0x1)
  t576 = extract<63:56>(v7013)
  t577 = extract<55:48>(v7013)
  t578 = extract<47:40>(v7013)
  t579 = extract<39:32>(v7013)
  t580 = extract<31:24>(v7013)
  t581 = extract<23:16>(v7013)
  t582 = extract<15:8>(v7013)
  t583 = (((v7438 == 0) ? 0x1 : 0x0) & 0x52)
  t584 = zext<?>(v7456)
  t585 = (v5152 & v7457)
  t586 = extract<31:0>(v7583)
  t587 = -((v5137 & 0x1))
  t588 = ((v5137 & 0x1) - ((v5137 & 0x1) & 0x7))
  t589 = extract<31:0>(v7627)
  t590 = extract<31:0>((v7647 * 0x8))
  t591 = (((((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0) - zext<?>(v7638)) - (((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0))
  t592 = extract<63:56>(v7692)
  t593 = extract<55:48>(v7692)
  t594 = extract<47:40>(v7692)
  t595 = extract<39:32>(v7692)
  t596 = extract<31:24>(v7692)
  t597 = extract<23:16>(v7692)
  t598 = extract<15:8>(v7692)
  t599 = extract<63:56>(v6656)
  t600 = extract<55:48>(v6656)
  t601 = extract<47:40>(v6656)
  t602 = extract<39:32>(v6656)
  t603 = extract<31:24>(v6656)
  t604 = extract<23:16>(v6656)
  t605 = extract<15:8>(v6656)
  t606 = extract<63:56>(v7716)
  t607 = extract<55:48>(v7716)
  t608 = extract<47:40>(v7716)
  t609 = extract<39:32>(v7716)
  t610 = extract<31:24>(v7716)
  t611 = extract<23:16>(v7716)
  t612 = extract<15:8>(v7716)
  t613 = extract<63:56>(v7729)
  t614 = extract<55:48>(v7729)
  t615 = extract<47:40>(v7729)
  t616 = extract<39:32>(v7729)
  t617 = extract<31:24>(v7729)
  t618 = extract<23:16>(v7729)
  t619 = extract<15:8>(v7729)
  t620 = extract<63:56>(v7286)
  t621 = extract<55:48>(v7286)
  t622 = extract<47:40>(v7286)
  t623 = extract<39:32>(v7286)
  t624 = extract<31:24>(v7286)
  t625 = extract<23:16>(v7286)
  t626 = extract<15:8>(v7286)
  t627 = extract<63:56>(v7555)
  t628 = extract<55:48>(v7555)
  t629 = extract<47:40>(v7555)
  t630 = extract<39:32>(v7555)
  t631 = extract<31:24>(v7555)
  t632 = extract<23:16>(v7555)
  t633 = extract<15:8>(v7555)
  t634 = extract<63:56>(v7786)
  t635 = extract<55:48>(v7786)
  t636 = extract<47:40>(v7786)
  t637 = extract<39:32>(v7786)
  t638 = extract<31:24>(v7786)
  t639 = extract<23:16>(v7786)
  t640 = extract<15:8>(v7786)
  t641 = (((extract<7:0>((v7647 * 0x8)) | ((v5137 & 0x1) & 0x7)) & 0x3f) - ((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) << 0x6))
  t642 = zext<?>(v7836)
  t643 = extract<63:56>(v8148)
  t644 = extract<55:48>(v8148)
  t645 = extract<47:40>(v8148)
  t646 = extract<39:32>(v8148)
  t647 = extract<31:24>(v8148)
  t648 = extract<23:16>(v8148)
  t649 = extract<15:8>(v8148)
  t650 = (v8169 * 0xe2382e92)
  t651 = ((((v5660 == 1) ? 0x1 : 0x0) & ((v5839 == 1) ? 0x1 : 0x0)) & ((v5755 == 1) ? 0x1 : 0x0))
  t652 = zext<?>(v8259)
  t653 = (v8260 & 0x1)
  t654 = (v8238 + 0x79ee0645)
  t655 = (0xb0bc834d - v8302)
  t656 = (v8311 + 0x7520)
  t657 = extract<31:0>(v8281)
  t658 = (v8333 - v8302)
  t659 = (v8336 - v8320)
  t660 = (v8345 * v8263)
  t661 = (0xa59c4d55 - v8302)
  t662 = (v8436 - v8320)
  t663 = (v8445 - v8354)
  t664 = (0x717de847 - v8302)
  t665 = (v8476 - v8320)
  t666 = (v8485 - v8354)
  t667 = (v8494 - v8454)
  t668 = (0xf26fee65 - v8302)
  t669 = (v8563 - v8320)
  t670 = (v8572 - v8354)
  t671 = (v8581 - v8454)
  t672 = (v8320 + v8302)
  t673 = (v8611 + v8354)
  t674 = (v8620 + v8454)
  t675 = extract<7:0>(v8629)
  t676 = extract<15:0>(v8629)
  t677 = extract<31:24>(v8972)
  t678 = extract<23:16>(v8972)
  t679 = extract<15:8>(v8972)
  t680 = extract<7:0>(v8972)
  t681 = extract<31:0>(v8972)
  t682 = extract<15:8>(v8989)
  t683 = extract<7:0>(v8989)
  t684 = extract<15:0>(v8989)
  t685 = extract<7:0>(v9252)
  t686 = (0x2 * extract<7:0>(v9252))
  t687 = (0x3 * extract<7:0>(v9252))
  t688 = (0x4 * extract<7:0>(v9252))
  t689 = (0x5 * extract<7:0>(v9252))
  t690 = (0x6 * extract<7:0>(v9252))
  t691 = (0x7 * extract<7:0>(v9252))
  t692 = (0x8 * extract<7:0>(v9252))
  t693 = (0x9 * extract<7:0>(v9252))
  t694 = (0xa * extract<7:0>(v9252))
  t695 = (0xb * extract<7:0>(v9252))
  t696 = (0xc * extract<7:0>(v9252))
  t697 = (0xd * extract<7:0>(v9252))
  t698 = (0xe * extract<7:0>(v9252))
  t699 = (0xf * extract<7:0>(v9252))
  t700 = (0x10 * extract<7:0>(v9252))
  t701 = (0x11 * extract<7:0>(v9252))
  t702 = (0x12 * extract<7:0>(v9252))
  t703 = (0x13 * extract<7:0>(v9252))
  t704 = (0x14 * extract<7:0>(v9252))
  t705 = (0x15 * extract<7:0>(v9252))
  t706 = (0x16 * extract<7:0>(v9252))
  t707 = (0x17 * extract<7:0>(v9252))
  t708 = (0x18 * extract<7:0>(v9252))
  t709 = (0x19 * extract<7:0>(v9252))
  t710 = (0x1a * extract<7:0>(v9252))
  t711 = (0x1b * extract<7:0>(v9252))
  t712 = (0x1c * extract<7:0>(v9252))
  t713 = (0x1d * extract<7:0>(v9252))
  t714 = (0x1e * extract<7:0>(v9252))
  t715 = (0x1f * extract<7:0>(v9252))
  t716 = (0x20 * extract<7:0>(v9252))
  t717 = (0x21 * extract<7:0>(v9252))
  t718 = (0x22 * extract<7:0>(v9252))
  t719 = (0x23 * extract<7:0>(v9252))
  t720 = (0x24 * extract<7:0>(v9252))
  t721 = (0x25 * extract<7:0>(v9252))
  t722 = (0x26 * extract<7:0>(v9252))
  t723 = (0x27 * extract<7:0>(v9252))
  t724 = (0x28 * extract<7:0>(v9252))
  t725 = (0x29 * extract<7:0>(v9252))
  t726 = (0x2a * extract<7:0>(v9252))
  t727 = (0x2b * extract<7:0>(v9252))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14165584a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d98020: mov rbp, rsp
    rbp = v2774;

    // 0x141d9802a: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141d98032: mov r11, qword ptr [r12 + 0x199]
    r11 = v2735;

    // 0x141d9803a: lea eax, [rdx + 0x1c]
    rax = t1;

    // 0x141d98042: and eax, ecx
    rax = t2;

    // 0x141d98044: mov rcx, rdx
    rcx = v2796;

    // 0x141d98047: mov rdi, rdx
    rdi = v2796;

    // 0x141d98051: shr rcx, 0x1c
    rcx = t3;

    // 0x141d9805a: setb dl
    rdx = t4;

    // 0x141d9805d: add ecx, edx
    rcx = t5;

    // 0x141d9805f: mov rsi, rcx
    rsi = v2853;

    // 0x141d98062: shl rsi, 0x1c
    rsi = t6;

    // 0x141d98066: or rax, rsi
    rax = t7;

    // 0x141d98069: mov rsi, rdi
    rsi = v2815;

    // 0x141d9806c: shr rsi, 0x38
    rsi = t8;

    // 0x141d98076: sete cl
    rcx = t9;

    // 0x141d98079: and dl, cl
    rdx = t10;

    // 0x141d9807b: add dl, sil
    rdx = t11;

    // 0x141d9807e: movzx ecx, dl
    rcx = t12;

    // 0x141d98081: shl rcx, 0x38
    rcx = t13;

    // 0x141d9808f: and rdx, rax
    rdx = t14;

    // 0x141d98092: or rdx, rcx
    rdx = t15;

    // 0x141d98095: mov rdi, rdx
    rdi = v2930;

    // 0x141d980e9: mov r10, rcx
    r10 = v2967;

    // 0x141d980f3: sub rax, rdi
    rax = t16;

    // 0x141d980f6: mov r9, rax
    r9 = v3037;

    // 0x141d98111: mov rdi, rax
    rdi = v3049;

    // 0x141d98114: mov r8, rax
    r8 = v3049;

    // 0x141d98117: xor rdi, rsi
    rdi = v3053;

    // 0x141d9811e: mov rcx, rdi
    rcx = v3066;

    // 0x141d98125: mov rax, rdi
    rax = v3066;

    // 0x141d9812c: shr rax, cl
    rax = v3081;

    // 0x141d98132: imul r9, rcx
    r9 = v3045;

    // 0x141d9814b: mov rsi, r8
    rsi = v3057;

    // 0x141d9814e: xor rsi, rdx
    rsi = v3123;

    // 0x141d98155: mov rcx, rsi
    rcx = v3134;

    // 0x141d9815c: mov rdi, rsi
    rdi = v3134;

    // 0x141d9817f: mov r15, rdi
    r15 = v3170;

    // 0x141d981aa: mov rdx, r8
    rdx = v3057;

    // 0x141d981ad: mov r9, r8
    r9 = v3057;

    // 0x141d981b4: xor rdx, rax
    rdx = v3245;

    // 0x141d981bb: mov rcx, rdx
    rcx = v3269;

    // 0x141d981c2: mov rsi, rdx
    rsi = v3269;

    // 0x141d98203: mov rdx, r9
    rdx = v3249;

    // 0x141d98206: xor rdx, rax
    rdx = v3365;

    // 0x141d9820d: mov rcx, rdx
    rcx = v3376;

    // 0x141d98214: mov rsi, rdx
    rsi = v3376;

    // 0x141d98250: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141d98262: mov rdi, r13
    rdi = v3477;

    // 0x141d98265: xor rdi, rsi
    rdi = v3479;

    // 0x141d9826c: mov rcx, rdi
    rcx = v3490;

    // 0x141d98273: mov rax, rdi
    rax = v3490;

    // 0x141d98287: mov r9, r13
    r9 = v3477;

    // 0x141d9828a: xor r9, r8
    r9 = v3519;

    // 0x141d98291: mov rcx, r9
    rcx = v3530;

    // 0x141d98298: mov r15, r9
    r15 = v3530;

    // 0x141d982b5: mov r9, rcx
    r9 = v3583;

    // 0x141d982e9: mov rsi, r13
    rsi = v3477;

    // 0x141d982ec: xor rsi, rax
    rsi = v3646;

    // 0x141d982f3: mov rcx, rsi
    rcx = v3657;

    // 0x141d982fa: mov rdi, rsi
    rdi = v3657;

    // 0x141d98337: mov rsi, r13
    rsi = v3477;

    // 0x141d9833a: xor rsi, rax
    rsi = v3743;

    // 0x141d98341: mov rcx, rsi
    rcx = v3754;

    // 0x141d98348: mov rdi, rsi
    rdi = v3754;

    // 0x141d9838f: mov rdx, rax
    rdx = v3840;

    // 0x141d98392: or rdx, rcx
    rdx = v3858;

    // 0x141d983af: or rax, rdx
    rax = v3873;

    // 0x141d983b2: or rax, r9
    rax = v3920;

    // 0x141d983bf: imul rcx, rax
    rcx = v3934;

    // 0x141d983d0: imul rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141d983e0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d983eb: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d983f7: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141d98400: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141d9840f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141d9842d: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141d9843c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141d9845b: mov rax, qword ptr [rbp - 0x18]
    rax = v2930;

    // 0x141d9845f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3097;

    // 0x141d98466: imul ecx, ecx, 0x92e0dfc7
    rcx = t17;

    // 0x141d98470: lea eax, [rdi + rcx]
    rax = t17;

    // 0x141d98473: mov r9d, eax
    r9 = t17;

    // 0x141d98476: sub eax, esi
    rax = t17;

    // 0x141d98478: sub eax, esi
    rax = t17;

    // 0x141d98480: mov r10d, ecx
    r10 = t17;

    // 0x141d98483: and r10d, r8d
    r10 = t18;

    // 0x141d98486: and r9d, r8d
    r9 = t19;

    // 0x141d98489: and eax, r8d
    rax = t20;

    // 0x141d98493: mov edx, ecx
    rdx = t17;

    // 0x141d98495: shr edx, 0xe
    rdx = t21;

    // 0x141d98498: lea ebx, [r14 + rdx]
    rbx = t21;

    // 0x141d9849c: and edx, r8d
    rdx = t22;

    // 0x141d984c3: add ebx, r11d
    rbx = t21;

    // 0x141d984c6: mov r10d, ebx
    r10 = t21;

    // 0x141d984c9: and r10d, r8d
    r10 = t23;

    // 0x141d984cc: sub ebx, r12d
    rbx = t21;

    // 0x141d984cf: sub ebx, r15d
    rbx = t21;

    // 0x141d984d2: and r8d, ebx
    r8 = t24;

    // 0x141d984d5: shl ebx, 0xe
    rbx = t25;

    // 0x141d984d8: or ebx, eax
    rbx = t26;

    // 0x141d984dd: shr ecx, 0x1c
    rcx = t27;

    // 0x141d984e7: seta al
    rax = t28;

    // 0x141d984f4: sete dl
    rdx = t29;

    // 0x141d98501: seta al
    rax = t28;

    // 0x141d98511: sete dl
    rdx = t29;

    // 0x141d9851d: add cl, dil
    rcx = t30;

    // 0x141d98520: add cl, r11b
    rcx = t30;

    // 0x141d98523: sub cl, r15b
    rcx = t30;

    // 0x141d9852b: and ebx, eax
    rbx = t31;

    // 0x141d9852d: movzx eax, cl
    rax = t32;

    // 0x141d98530: shl eax, 0x1c
    rax = t33;

    // 0x141d98533: or ebx, eax
    rbx = t34;

    // 0x141d98543: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4004;

    // 0x141d98564: mov r8, rax
    r8 = v4496;

    // 0x141d98567: mov rsi, r13
    rsi = v3477;

    // 0x141d98578: mov rax, rsi
    rax = v4508;

    // 0x141d9857e: mov rcx, rax
    rcx = v4519;

    // 0x141d985b5: imul r8, qword ptr [rbp - 0xf0]
    r8 = v4504;

    // 0x141d985c4: add rax, rcx
    rax = v4524;

    // 0x141d985f5: mov r11, rax
    r11 = v4605;

    // 0x141d985fc: mov rsi, rax
    rsi = v4605;

    // 0x141d98645: mov r14, rax
    r14 = v4605;

    // 0x141d986c7: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4069;

    // 0x141d986ce: mov rsi, r9
    rsi = v5009;

    // 0x141d986d8: mov rcx, rsi
    rcx = v5020;

    // 0x141d986df: mov rax, rsi
    rax = v5020;

    // 0x141d986f3: mov r8, r9
    r8 = v5009;

    // 0x141d986f6: mov r10, r9
    r10 = v5009;

    // 0x141d98700: mov rcx, r8
    rcx = v5062;

    // 0x141d98707: mov r9, r8
    r9 = v5062;

    // 0x141d9871f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3991;

    // 0x141d98723: shr ecx, 4
    rcx = t35;

    // 0x141d9872c: xor cl, 1
    rcx = t36;

    // 0x141d9872f: movzx ecx, cl
    rcx = t37;

    // 0x141d98739: and ecx, 1
    rcx = t38;

    // 0x141d9873c: mov r8, rcx
    r8 = v5153;

    // 0x141d98762: mov r9, rcx
    r9 = v5207;

    // 0x141d98776: mov rsi, r10
    rsi = v5053;

    // 0x141d98779: mov r11, r10
    r11 = v5053;

    // 0x141d98783: mov rcx, rsi
    rcx = v5235;

    // 0x141d9878a: mov rdi, rsi
    rdi = v5235;

    // 0x141d987c4: mov rsi, r11
    rsi = v5226;

    // 0x141d987ce: mov rcx, rsi
    rcx = v5319;

    // 0x141d987d5: mov rdi, rsi
    rdi = v5319;

    // 0x141d9881a: or rax, r8
    rax = v5160;

    // 0x141d98827: mov r8, rax
    r8 = v5426;

    // 0x141d9882a: mov r10, rax
    r10 = v5426;

    // 0x141d98831: imul r8, rcx
    r8 = t39;

    // 0x141d9883f: mov r14, qword ptr [rbp - 0x30]
    r14 = v2798;

    // 0x141d98869: mov r13, qword ptr [rbp - 0x88]
    r13 = v2796;

    // 0x141d98870: mov rax, r13
    rax = v5493;

    // 0x141d98873: xor rax, rdx
    rax = t40;

    // 0x141d98876: imul rax, rdx
    rax = t41;

    // 0x141d9887a: mov rcx, rax
    rcx = v5504;

    // 0x141d9887d: shr rcx, 0x3c
    rcx = t42;

    // 0x141d98881: mov rdi, rax
    rdi = v5504;

    // 0x141d98884: shr rdi, 0x20
    rdi = t43;

    // 0x141d98888: shr rdi, cl
    rdi = t44;

    // 0x141d9888b: xor rdi, rax
    rdi = t45;

    // 0x141d98898: mov r9, r13
    r9 = v5493;

    // 0x141d9889b: xor r9, rsi
    r9 = t46;

    // 0x141d9889e: imul r9, rsi
    r9 = t47;

    // 0x141d988a2: mov rcx, r9
    rcx = v5551;

    // 0x141d988a5: shr rcx, 0x3c
    rcx = t48;

    // 0x141d988a9: mov rax, r9
    rax = v5551;

    // 0x141d988ac: shr rax, 0x20
    rax = t49;

    // 0x141d988b0: shr rax, cl
    rax = t50;

    // 0x141d988b3: imul rdi, rdx
    rdi = t51;

    // 0x141d988b7: xor rax, r9
    rax = t52;

    // 0x141d988ba: imul rax, rsi
    rax = t53;

    // 0x141d988d1: imul rsi, r10
    rsi = t54;

    // 0x141d988df: add r11, rsi
    r11 = t55;

    // 0x141d988f3: imul r11, rcx
    r11 = v5607;

    // 0x141d988f7: xor rdi, rax
    rdi = t56;

    // 0x141d98904: xor rcx, rdi
    rcx = t57;

    // 0x141d9890e: sete r12b
    r12 = t58;

    // 0x141d98920: mov r9, r13
    r9 = v5493;

    // 0x141d98923: xor r9, rdi
    r9 = t59;

    // 0x141d98926: imul r9, rdi
    r9 = t60;

    // 0x141d9892a: mov rcx, r9
    rcx = v5690;

    // 0x141d9892d: shr rcx, 0x3c
    rcx = t61;

    // 0x141d98931: mov r10, r9
    r10 = v5690;

    // 0x141d98934: shr r10, 0x20
    r10 = t62;

    // 0x141d98938: shr r10, cl
    r10 = t63;

    // 0x141d9893b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2930;

    // 0x141d9893f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3097;

    // 0x141d98946: xor r10, r9
    r10 = t64;

    // 0x141d98949: imul r10, rdi
    r10 = t65;

    // 0x141d9894d: xor r10, rax
    r10 = t66;

    // 0x141d9895a: xor rcx, r10
    rcx = t67;

    // 0x141d98964: sete bl
    rbx = t68;

    // 0x141d98974: mov r9, r13
    r9 = v5493;

    // 0x141d98977: xor r9, rdi
    r9 = t69;

    // 0x141d9897a: imul r9, rdi
    r9 = t70;

    // 0x141d9897e: mov rcx, r9
    rcx = v5785;

    // 0x141d98981: shr rcx, 0x3c
    rcx = t71;

    // 0x141d98985: mov r10, r9
    r10 = v5785;

    // 0x141d98988: shr r10, 0x20
    r10 = t72;

    // 0x141d9898c: shr r10, cl
    r10 = t73;

    // 0x141d9898f: xor r10, r9
    r10 = t74;

    // 0x141d98992: imul r10, rdi
    r10 = t75;

    // 0x141d98996: xor r10, rax
    r10 = t76;

    // 0x141d989a3: xor rcx, r10
    rcx = t77;

    // 0x141d989ad: sete r9b
    r9 = t78;

    // 0x141d989bf: mov rdx, r13
    rdx = v5493;

    // 0x141d989c2: xor rdx, rdi
    rdx = t79;

    // 0x141d989c5: imul rdx, rdi
    rdx = t80;

    // 0x141d989c9: mov rcx, rdx
    rcx = v5869;

    // 0x141d989cc: shr rcx, 0x3c
    rcx = t81;

    // 0x141d989d0: mov r10, rdx
    r10 = v5869;

    // 0x141d989d3: shr r10, 0x20
    r10 = t82;

    // 0x141d989d7: shr r10, cl
    r10 = t83;

    // 0x141d989da: xor r10, rdx
    r10 = t84;

    // 0x141d989dd: imul r10, rdi
    r10 = t85;

    // 0x141d989e1: xor r10, rax
    r10 = t86;

    // 0x141d989f5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3057;

    // 0x141d989f9: xor rdi, rax
    rdi = v5927;

    // 0x141d98a00: mov rcx, rdi
    rcx = v5938;

    // 0x141d98a07: mov rdx, rdi
    rdx = v5938;

    // 0x141d98a1c: mov rdi, rdx
    rdi = v5978;

    // 0x141d98a26: mov eax, ebx
    rax = t87;

    // 0x141d98a28: and al, r12b
    rax = t88;

    // 0x141d98a2b: and al, r9b
    rax = t89;

    // 0x141d98a2e: movzx eax, al
    rax = t90;

    // 0x141d98a31: and eax, r15d
    rax = t91;

    // 0x141d98a38: sub rsi, r11
    rsi = t92;

    // 0x141d98a45: add rdx, r10
    rdx = t93;

    // 0x141d98a48: add rdx, rsi
    rdx = t94;

    // 0x141d98a4b: imul rdx, rax
    rdx = t95;

    // 0x141d98a55: sub rsi, rdx
    rsi = t96;

    // 0x141d98a69: lea r13, [rsi + rax]
    r13 = t97;

    // 0x141d98a6d: imul r13, rcx
    r13 = v6100;

    // 0x141d98a71: lea rcx, [rsi + rdi]
    rcx = t98;

    // 0x141d98a75: sub rcx, r13
    rcx = t99;

    // 0x141d98a82: add r10, rcx
    r10 = t100;

    // 0x141d98a8a: lea rdi, [r10 + r13]
    rdi = v6102;

    // 0x141d98a8e: mov rcx, rsi
    rcx = v6077;

    // 0x141d98a91: sub rcx, rdi
    rcx = t101;

    // 0x141d98a9e: add rbx, rcx
    rbx = t102;

    // 0x141d98aab: mov rax, qword ptr [rbp - 0xb0]
    rax = v3477;

    // 0x141d98ab2: xor rax, r9
    rax = v6152;

    // 0x141d98ab9: mov rcx, rax
    rcx = v6163;

    // 0x141d98ac0: mov r15, rax
    r15 = v6163;

    // 0x141d98ac7: shr r15, cl
    r15 = v6178;

    // 0x141d98ad9: add rsi, r15
    rsi = t103;

    // 0x141d98adc: sub rsi, r13
    rsi = t104;

    // 0x141d98adf: sub rsi, r10
    rsi = v6229;

    // 0x141d98ae2: mov r12, qword ptr [rbp - 0x68]
    r12 = v3858;

    // 0x141d98ae6: imul rbx, r12
    rbx = v6144;

    // 0x141d98aea: sub rsi, rbx
    rsi = t105;

    // 0x141d98af7: add rax, rsi
    rax = t106;

    // 0x141d98afa: add r8, qword ptr [rbp - 0xe8]
    r8 = t107;

    // 0x141d98b01: add r8, r11
    r8 = t108;

    // 0x141d98b04: add r8, rdx
    r8 = t109;

    // 0x141d98b07: add r8, rdi
    r8 = t110;

    // 0x141d98b0a: add r8, rbx
    r8 = t111;

    // 0x141d98b17: add rcx, r8
    rcx = t112;

    // 0x141d98b1a: mov r15, qword ptr [rbp - 0x70]
    r15 = v3840;

    // 0x141d98b22: add rcx, rax
    rcx = v6311;

    // 0x141d98b30: mov r8, qword ptr [rbp - 0x130]
    r8 = v3978;

    // 0x141d98b37: mov rsi, r8
    rsi = v6346;

    // 0x141d98b3a: and rsi, rax
    rsi = t113;

    // 0x141d98b3d: add rsi, qword ptr [rbp - 0xb8]
    rsi = t114;

    // 0x141d98b44: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5426;

    // 0x141d98b48: imul rcx, rsi
    rcx = t115;

    // 0x141d98b56: imul rax, rcx
    rax = t116;

    // 0x141d98b64: imul rdi, rcx
    rdi = t117;

    // 0x141d98b72: imul rcx, rsi
    rcx = t118;

    // 0x141d98b76: add rdi, rcx
    rdi = t119;

    // 0x141d98b83: imul rsi, rcx
    rsi = t120;

    // 0x141d98b87: lea rdx, [rdi + r8]
    rdx = t121;

    // 0x141d98b8b: mov r14, qword ptr [rbp - 0x58]
    r14 = v5617;

    // 0x141d98b8f: mov r10, r14
    r10 = v6405;

    // 0x141d98b92: imul r10, rdx
    r10 = v6403;

    // 0x141d98b96: imul rcx, r8
    rcx = t122;

    // 0x141d98b9a: mov r13, r8
    r13 = v6346;

    // 0x141d98b9d: add rcx, rdi
    rcx = t123;

    // 0x141d98ba0: sub rcx, r10
    rcx = t124;

    // 0x141d98ba3: mov r8, rcx
    r8 = v6427;

    // 0x141d98ba6: mov r11, qword ptr [rbp - 0x18]
    r11 = v6020;

    // 0x141d98baa: imul r8, r11
    r8 = t125;

    // 0x141d98bae: sub rdx, r10
    rdx = t126;

    // 0x141d98bb1: sub rdx, r8
    rdx = t127;

    // 0x141d98bbe: imul rbx, r13
    rbx = t128;

    // 0x141d98bc2: add rbx, rdi
    rbx = t129;

    // 0x141d98bd3: add r9, rdi
    r9 = t130;

    // 0x141d98bd6: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6451;

    // 0x141d98bdb: sub rbx, r10
    rbx = t131;

    // 0x141d98bde: sub rbx, rdx
    rbx = t132;

    // 0x141d98be1: sub rbx, r8
    rbx = t133;

    // 0x141d98be4: mov r13, qword ptr [rbp - 0x78]
    r13 = v3583;

    // 0x141d98bec: sub r9, r10
    r9 = t134;

    // 0x141d98bef: sub r9, rdx
    r9 = t135;

    // 0x141d98bf2: sub r9, r8
    r9 = t136;

    // 0x141d98bf5: sub r9, rbx
    r9 = v6540;

    // 0x141d98c02: add rdi, r9
    rdi = t137;

    // 0x141d98c05: sub rcx, r8
    rcx = t138;

    // 0x141d98c08: sub rcx, rdx
    rcx = t139;

    // 0x141d98c0b: add r10, rsi
    r10 = t140;

    // 0x141d98c0e: add r10, rax
    r10 = t141;

    // 0x141d98c11: add r10, r8
    r10 = t142;

    // 0x141d98c14: add r10, rdx
    r10 = t143;

    // 0x141d98c17: sub rcx, rbx
    rcx = v6574;

    // 0x141d98c1a: add r10, rbx
    r10 = v6606;

    // 0x141d98c1d: imul rdi, r12
    rdi = v6558;

    // 0x141d98c21: sub rcx, rdi
    rcx = t144;

    // 0x141d98c24: add r10, rdi
    r10 = t145;

    // 0x141d98c2b: mov r12, r15
    r12 = v6319;

    // 0x141d98c2e: add r10, rcx
    r10 = v6642;

    // 0x141d98c31: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5377;

    // 0x141d98c4d: mov r15, qword ptr [rbp - 0x28]
    r15 = v3991;

    // 0x141d98c51: imul r9, r15
    r9 = t146;

    // 0x141d98c55: mov rcx, r11
    rcx = v6437;

    // 0x141d98c58: or rcx, r14
    rcx = t147;

    // 0x141d98c67: and eax, dword ptr [rbp - 0x8c]
    rax = t148;

    // 0x141d98c72: mov r8d, eax
    r8 = t148;

    // 0x141d98c75: and r8d, edx
    r8 = t149;

    // 0x141d98c78: or r8, rcx
    r8 = t150;

    // 0x141d98c7b: imul r8, r15
    r8 = t151;

    // 0x141d98c89: mov rdx, r8
    rdx = v6735;

    // 0x141d98c8c: imul rdx, rsi
    rdx = t152;

    // 0x141d98c90: add rdx, r9
    rdx = t153;

    // 0x141d98c93: imul r8, rdi
    r8 = t154;

    // 0x141d98ca1: imul rdi, r15
    rdi = t155;

    // 0x141d98ca5: add rdi, r8
    rdi = t156;

    // 0x141d98ca8: mov r11, qword ptr [rbp - 0x10]
    r11 = v6085;

    // 0x141d98cac: imul rdi, r11
    rdi = v6765;

    // 0x141d98cb0: add rdx, rdi
    rdx = t157;

    // 0x141d98cb3: sub r8, rdi
    r8 = t158;

    // 0x141d98cc0: imul rdi, r15
    rdi = t159;

    // 0x141d98cc8: imul rbx, r15
    rbx = t160;

    // 0x141d98ccc: imul r15, rsi
    r15 = t161;

    // 0x141d98cd0: add rdi, r8
    rdi = t162;

    // 0x141d98ce1: add rbx, r9
    rbx = t163;

    // 0x141d98ce4: add rbx, r8
    rbx = t164;

    // 0x141d98ce7: add r15, r8
    r15 = t165;

    // 0x141d98cea: mov rsi, r15
    rsi = v6844;

    // 0x141d98cf1: add rdx, rdi
    rdx = v6779;

    // 0x141d98cf4: sub rbx, rdi
    rbx = v6836;

    // 0x141d98cf7: sub rsi, rdi
    rsi = v6852;

    // 0x141d98d04: add rbx, rdi
    rbx = t166;

    // 0x141d98d07: mov r14, qword ptr [rbp - 0x68]
    r14 = v3858;

    // 0x141d98d0b: imul rbx, r14
    rbx = v6884;

    // 0x141d98d0f: add rdx, rbx
    rdx = t167;

    // 0x141d98d12: sub rsi, rbx
    rsi = t168;

    // 0x141d98d19: add rsi, rdx
    rsi = v6898;

    // 0x141d98d20: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3336;

    // 0x141d98d38: or eax, r11d
    rax = t169;

    // 0x141d98d3b: mov r12, r11
    r12 = v6773;

    // 0x141d98d3e: or eax, ecx
    rax = t170;

    // 0x141d98d46: and eax, ebx
    rax = t171;

    // 0x141d98d48: or rax, qword ptr [rbp - 0xd0]
    rax = t172;

    // 0x141d98d59: imul rcx, rax
    rcx = t173;

    // 0x141d98d67: add rax, rcx
    rax = t174;

    // 0x141d98d6a: imul rax, qword ptr [rbp - 0xc8]
    rax = t175;

    // 0x141d98d80: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4069;

    // 0x141d98da3: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3477;

    // 0x141d98dae: add rcx, rdx
    rcx = v7032;

    // 0x141d98db1: imul rcx, qword ptr [rbp - 0x60]
    rcx = t176;

    // 0x141d98db6: sub rdx, rcx
    rdx = t177;

    // 0x141d98dd9: add rsi, rdx
    rsi = v7062;

    // 0x141d98ddc: imul rsi, qword ptr [rbp - 0x58]
    rsi = v7086;

    // 0x141d98de1: sub rdx, rsi
    rdx = t178;

    // 0x141d98de4: add r8, rdx
    r8 = v7098;

    // 0x141d98de7: mov r11, r8
    r11 = v7106;

    // 0x141d98dea: imul r11, qword ptr [rbp - 0x18]
    r11 = t179;

    // 0x141d98def: add r13, rdx
    r13 = v7098;

    // 0x141d98df2: sub r13, r11
    r13 = t180;

    // 0x141d98df5: imul r13, r12
    r13 = v7128;

    // 0x141d98df9: add rax, rdx
    rax = v7098;

    // 0x141d98dfc: sub rax, r11
    rax = t181;

    // 0x141d98dff: sub rax, r13
    rax = t182;

    // 0x141d98e02: add rdx, qword ptr [rbp - 0xc0]
    rdx = t183;

    // 0x141d98e09: sub rdx, r11
    rdx = t184;

    // 0x141d98e0c: sub rdx, r13
    rdx = t185;

    // 0x141d98e0f: add r13, r11
    r13 = t186;

    // 0x141d98e12: add rcx, r15
    rcx = t187;

    // 0x141d98e15: add rcx, rsi
    rcx = t188;

    // 0x141d98e18: sub r8, r13
    r8 = t189;

    // 0x141d98e1b: add rcx, r13
    rcx = t190;

    // 0x141d98e1e: mov r13, qword ptr [rbp - 0x78]
    r13 = v3583;

    // 0x141d98e26: sub rdx, rax
    rdx = v7180;

    // 0x141d98e29: sub r8, rax
    r8 = v7212;

    // 0x141d98e2c: add rcx, rax
    rcx = v7220;

    // 0x141d98e2f: mov r11, r14
    r11 = v6892;

    // 0x141d98e32: imul rdx, r14
    rdx = v7234;

    // 0x141d98e36: sub r8, rdx
    r8 = t191;

    // 0x141d98e39: add rcx, rdx
    rcx = t192;

    // 0x141d98e3c: mov r14, qword ptr [rbp - 0x70]
    r14 = v3840;

    // 0x141d98e44: add rcx, r8
    rcx = v7272;

    // 0x141d98e59: mov r15, qword ptr [rbp - 0x168]
    r15 = v3900;

    // 0x141d98e63: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3873;

    // 0x141d98e6a: or rbx, rdx
    rbx = v7309;

    // 0x141d98e71: add rdi, qword ptr [rbp - 0x50]
    rdi = v3057;

    // 0x141d98e75: mov rbx, qword ptr [rbp - 0x158]
    rbx = v4030;

    // 0x141d98e8e: add rsi, rbx
    rsi = v7330;

    // 0x141d98ead: add r8, rbx
    r8 = v7358;

    // 0x141d98eb4: mov r12, r13
    r12 = v7228;

    // 0x141d98eb7: add rsi, r8
    rsi = v7370;

    // 0x141d98eba: sub rbx, r8
    rbx = v7358;

    // 0x141d98ec1: add rbx, rsi
    rbx = v7376;

    // 0x141d98ec4: mov r8, qword ptr [rbp - 0x118]
    r8 = v5834;

    // 0x141d98ecb: or r8, qword ptr [rbp - 0x128]
    r8 = t193;

    // 0x141d98eda: mov rsi, r15
    rsi = v7300;

    // 0x141d98ee0: or r8, qword ptr [rbp - 0x120]
    r8 = t194;

    // 0x141d98ee7: setne al
    rax = t195;

    // 0x141d98eea: or al, dl
    rax = t195;

    // 0x141d98eec: and al, sil
    rax = t196;

    // 0x141d98eef: movzx eax, al
    rax = t197;

    // 0x141d98ef2: mov r15, qword ptr [rbp - 0x60]
    r15 = v5426;

    // 0x141d98ef6: mov esi, r15d
    rsi = t38;

    // 0x141d98ef9: and esi, eax
    rsi = t198;

    // 0x141d98efb: or esi, r12d
    rsi = t198;

    // 0x141d98efe: mov r13, qword ptr [rbp - 0x178]
    r13 = v4043;

    // 0x141d98f05: imul rsi, r13
    rsi = t199;

    // 0x141d98f13: imul rax, rsi
    rax = t200;

    // 0x141d98f21: imul r8, rsi
    r8 = t201;

    // 0x141d98f25: add rax, r13
    rax = t202;

    // 0x141d98f28: sub r9, r13
    r9 = t203;

    // 0x141d98f35: add r9, rdx
    r9 = t204;

    // 0x141d98f38: add r9, r8
    r9 = t205;

    // 0x141d98f3b: imul r9, r11
    r9 = v7523;

    // 0x141d98f3f: add rax, r9
    rax = t206;

    // 0x141d98f42: sub r8, r9
    r8 = t207;

    // 0x141d98f49: add r8, rax
    r8 = v7535;

    // 0x141d98f55: mov r14, qword ptr [rbp - 0x140]
    r14 = v5139;

    // 0x141d98f5c: mov eax, r14d
    rax = t37;

    // 0x141d98f5f: and al, 1
    rax = t208;

    // 0x141d98f6a: lea r9d, [rsi + rax]
    r9 = t209;

    // 0x141d98f6e: and al, sil
    rax = t210;

    // 0x141d98f71: mov r11d, r9d
    r11 = t209;

    // 0x141d98f74: sub r11b, al
    r11 = t211;

    // 0x141d98f7a: seta al
    rax = t212;

    // 0x141d98f7d: and r11b, 7
    r11 = t213;

    // 0x141d98f84: mov esi, eax
    rsi = t214;

    // 0x141d98f86: sbb sil, 0
    rsi = t215;

    // 0x141d98f91: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4590;

    // 0x141d98f98: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4989;

    // 0x141d98fa3: lea r9d, [rsi*8]
    r9 = t216;

    // 0x141d98fab: or r9b, r11b
    r9 = t217;

    // 0x141d98fb1: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x141d98fb8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6325;

    // 0x141d98fc3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6918;

    // 0x141d98fcb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7013;

    // 0x141d98ff2: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3950;

    // 0x141d99000: mov rbx, rax
    rbx = v7690;

    // 0x141d99003: seta al
    rax = t218;

    // 0x141d99006: and r9b, 0x3f
    r9 = t219;

    // 0x141d9900a: shl al, 6
    rax = t220;

    // 0x141d9900d: sub r9b, al
    r9 = t221;

    // 0x141d99010: mov r8, qword ptr [rbp - 0x190]
    r8 = v4056;

    // 0x141d9901e: and rcx, r8
    rcx = t222;

    // 0x141d99021: movzx eax, r9b
    rax = t223;

    // 0x141d99025: or rax, rcx
    rax = t224;

    // 0x141d99032: imul rdx, rax
    rdx = t225;

    // 0x141d99036: mov rdi, rax
    rdi = v7840;

    // 0x141d99039: mov rsi, rax
    rsi = v7840;

    // 0x141d99046: imul rsi, rax
    rsi = t226;

    // 0x141d9904a: imul rdi, r15
    rdi = t227;

    // 0x141d99058: imul rcx, rdi
    rcx = t228;

    // 0x141d9905c: add rcx, rsi
    rcx = t229;

    // 0x141d99069: imul rsi, rdi
    rsi = t230;

    // 0x141d9906d: add rsi, rdx
    rsi = t231;

    // 0x141d99070: mov rdx, r8
    rdx = v7825;

    // 0x141d99073: imul rax, r8
    rax = t232;

    // 0x141d99081: imul r8, rdx
    r8 = t233;

    // 0x141d99085: mov rdi, rdx
    rdi = v7895;

    // 0x141d99092: imul rdx, rdi
    rdx = t234;

    // 0x141d99096: add rdi, rsi
    rdi = t235;

    // 0x141d99099: add rax, rsi
    rax = t236;

    // 0x141d9909c: add r8, rsi
    r8 = t237;

    // 0x141d9909f: add rdx, rsi
    rdx = t238;

    // 0x141d990ac: mov r10, qword ptr [rbp - 0x30]
    r10 = v2798;

    // 0x141d990b3: add r9, rsi
    r9 = t239;

    // 0x141d990b6: mov r11, qword ptr [rbp - 0x58]
    r11 = v5617;

    // 0x141d990ba: imul rdi, r11
    rdi = v7915;

    // 0x141d990be: add rcx, rdi
    rcx = t240;

    // 0x141d990c1: sub rax, rdi
    rax = t241;

    // 0x141d990c4: sub r8, rdi
    r8 = t242;

    // 0x141d990c7: sub rdx, rdi
    rdx = t243;

    // 0x141d990ca: sub r9, rdi
    r9 = t244;

    // 0x141d990cd: mov rsi, rax
    rsi = v7980;

    // 0x141d990d0: imul rsi, qword ptr [rbp - 0x18]
    rsi = t245;

    // 0x141d990d5: sub r8, rsi
    r8 = t246;

    // 0x141d990d8: imul r8, qword ptr [rbp - 0x10]
    r8 = v8018;

    // 0x141d990dd: sub rdx, rsi
    rdx = t247;

    // 0x141d990e0: sub r9, rsi
    r9 = t248;

    // 0x141d990e3: add rsi, r8
    rsi = t249;

    // 0x141d990e6: sub rdx, r8
    rdx = t250;

    // 0x141d990e9: sub r9, r8
    r9 = t251;

    // 0x141d990f0: sub r9, rdx
    r9 = v8062;

    // 0x141d990fd: add rdi, r9
    rdi = t252;

    // 0x141d99100: add rcx, rsi
    rcx = t253;

    // 0x141d99103: sub rax, rsi
    rax = t254;

    // 0x141d99106: add rcx, rdx
    rcx = v8092;

    // 0x141d99109: sub rax, rdx
    rax = v8100;

    // 0x141d9910c: imul rdi, qword ptr [rbp - 0x68]
    rdi = v8084;

    // 0x141d99111: add rcx, rdi
    rcx = t255;

    // 0x141d99114: sub rax, rdi
    rax = t256;

    // 0x141d9911c: add rax, rcx
    rax = v8128;

    // 0x141d99126: mov rcx, r14
    rcx = v7579;

    // 0x141d99129: and ecx, 1
    rcx = t257;

    // 0x141d9912c: or ecx, dword ptr [rbp - 0x148]
    rcx = t257;

    // 0x141d9913c: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3965;

    // 0x141d99159: mov r8, rdx
    r8 = v8188;

    // 0x141d99160: imul ecx, eax
    rcx = t258;

    // 0x141d99163: mov al, byte ptr [rbp - 4]
    rax = t259;

    // 0x141d99166: and al, byte ptr [rbp - 3]
    rax = t260;

    // 0x141d99169: and al, byte ptr [rbp - 5]
    rax = t261;

    // 0x141d9916c: movzx ebx, al
    rbx = t262;

    // 0x141d9916f: and ebx, dword ptr [rbp - 0x90]
    rbx = t263;

    // 0x141d99182: add rdi, qword ptr [rbp - 0x138]
    rdi = t264;

    // 0x141d9918c: mov rsi, r10
    rsi = v7949;

    // 0x141d99195: mov rax, rcx
    rax = v8239;

    // 0x141d99198: add eax, r8d
    rax = t265;

    // 0x141d9919b: sub edx, eax
    rdx = t266;

    // 0x141d9919d: add edx, 0x7520
    rdx = t267;

    // 0x141d991a3: imul edx, r11d
    rdx = t267;

    // 0x141d991a7: mov r14d, edi
    r14 = t268;

    // 0x141d991aa: sub r14d, eax
    r14 = t269;

    // 0x141d991ad: sub r14d, edx
    r14 = t270;

    // 0x141d991b0: imul r14d, ebx
    r14 = t271;

    // 0x141d991fa: mov rcx, rax
    rcx = v8303;

    // 0x141d991fd: sub r11d, ecx
    r11 = t272;

    // 0x141d99200: sub r11d, edx
    r11 = t273;

    // 0x141d99203: sub r11d, r14d
    r11 = t274;

    // 0x141d99209: imul r11d, esi
    r11 = t274;

    // 0x141d99210: sub r15d, ecx
    r15 = t275;

    // 0x141d99213: sub r15d, edx
    r15 = t276;

    // 0x141d99216: sub r15d, r14d
    r15 = t277;

    // 0x141d99219: sub r15d, r11d
    r15 = t278;

    // 0x141d9924e: sub ebx, ecx
    rbx = t279;

    // 0x141d99250: sub ebx, edx
    rbx = t280;

    // 0x141d99252: sub ebx, r14d
    rbx = t281;

    // 0x141d99255: sub ebx, r11d
    rbx = t282;

    // 0x141d99258: sub ebx, r15d
    rbx = t282;

    // 0x141d9925e: add edx, ecx
    rdx = t283;

    // 0x141d99260: add edx, r14d
    rdx = t284;

    // 0x141d99263: add edx, r11d
    rdx = t285;

    // 0x141d99266: add edx, r15d
    rdx = t285;

    // 0x141d99269: add edx, ebx
    rdx = t285;

    // 0x141d9926b: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2673;

    // 0x141d9927e: mov rax, qword ptr [rbp - 0xe0]
    rax = v5207;

    // 0x141d99287: or rax, qword ptr [rbp - 0xb8]
    rax = v5153;

    // 0x141d9928e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8188;

    // 0x141d99296: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8198;

    // 0x141d992a1: imul rax, rdx
    rax = t286;

    // 0x141d992a5: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v4017;

    // 0x141d992bc: add rax, rcx
    rax = t287;

    // 0x141d992c6: mov rcx, rdx
    rcx = v8721;

    // 0x141d992c9: sub rcx, rax
    rcx = t288;

    // 0x141d992cc: mov r14, qword ptr [rbp - 0x58]
    r14 = v5617;

    // 0x141d992d0: imul rcx, r14
    rcx = v8748;

    // 0x141d992d4: shr rdi, 0x10
    rdi = t289;

    // 0x141d992d8: sub rdi, rax
    rdi = t290;

    // 0x141d992db: sub rdi, rcx
    rdi = t291;

    // 0x141d992de: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6020;

    // 0x141d992e2: imul rdi, rbx
    rdi = t292;

    // 0x141d992ea: sub r9, rax
    r9 = t293;

    // 0x141d992ed: sub r9, rcx
    r9 = t294;

    // 0x141d992f0: sub r9, rdi
    r9 = t295;

    // 0x141d992f3: imul r9, rsi
    r9 = v8814;

    // 0x141d99309: sub r8, rax
    r8 = t296;

    // 0x141d9930c: sub r8, rcx
    r8 = t297;

    // 0x141d9930f: sub r8, rdi
    r8 = t298;

    // 0x141d99312: sub r8, r9
    r8 = t299;

    // 0x141d9931d: sub r10, rax
    r10 = t300;

    // 0x141d99320: sub r10, rcx
    r10 = t301;

    // 0x141d99323: add rcx, rax
    rcx = t302;

    // 0x141d99326: sub r10, rdi
    r10 = t303;

    // 0x141d99329: add rcx, rdi
    rcx = t304;

    // 0x141d9932c: sub r10, r9
    r10 = t305;

    // 0x141d9932f: add rcx, r9
    rcx = t306;

    // 0x141d99332: sub r10, r8
    r10 = v8934;

    // 0x141d99335: add rcx, r8
    rcx = v8942;

    // 0x141d99338: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3840;

    // 0x141d99340: add rcx, r10
    rcx = v8958;

    // 0x141d99343: mov r12, r15
    r12 = v8654;

    // 0x141d9934d: shr rcx, 0x20
    rcx = t307;

    // 0x141d99377: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5426;

    // 0x141d9937b: imul rdi, rcx
    rdi = t308;

    // 0x141d99389: add rax, rdi
    rax = t309;

    // 0x141d9938c: imul rax, r14
    rax = v9033;

    // 0x141d99390: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3583;

    // 0x141d99394: or rdx, qword ptr [rbp - 0x10]
    rdx = v6085;

    // 0x141d993a2: imul rcx, r8
    rcx = t310;

    // 0x141d993a6: sub rdi, rax
    rdi = t311;

    // 0x141d993a9: mov r9, rbx
    r9 = v8785;

    // 0x141d993ac: imul r9, rdi
    r9 = t312;

    // 0x141d993b0: sub rdi, r9
    rdi = t313;

    // 0x141d993b3: add r8, rdi
    r8 = t314;

    // 0x141d993b6: imul r8, rdx
    r8 = v9082;

    // 0x141d993ba: sub rdi, r8
    rdi = t315;

    // 0x141d993c7: add rdx, rdi
    rdx = t316;

    // 0x141d993ca: imul rdx, qword ptr [rbp - 0x68]
    rdx = v9104;

    // 0x141d993cf: sub rdi, rdx
    rdi = t317;

    // 0x141d993d6: add rcx, r11
    rcx = t318;

    // 0x141d993d9: add rcx, rax
    rcx = t319;

    // 0x141d993dc: add rcx, r9
    rcx = t320;

    // 0x141d993df: add rcx, r8
    rcx = t321;

    // 0x141d993e2: add rcx, rdx
    rcx = t322;

    // 0x141d993e5: add rcx, rdi
    rcx = v9160;

    // 0x141d993f2: add rax, rcx
    rax = t323;

    // 0x141d993f5: add rax, qword ptr [rbp - 0x48]
    rax = t324;

    // 0x141d99400: pop rbp
    rbp = v2057;

    // 0x1404128bf: mov rsp, r12
    rsp = v8980;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6656;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7716;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7286;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7322;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7396;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7555;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7786;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8148;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404128cf: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t325;
    *(uint8_t*)0x7fff001fee4e = t326;
    *(uint8_t*)0x7fff001fee4d = t327;
    *(uint8_t*)0x7fff001fee4c = t328;
    *(uint8_t*)0x7fff001fee4b = t329;
    *(uint8_t*)0x7fff001fee4a = t330;
    *(uint8_t*)0x7fff001fee49 = t331;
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
    *(uint8_t*)0x7fff001fee77 = t332;
    *(uint8_t*)0x7fff001fee76 = t333;
    *(uint8_t*)0x7fff001fee75 = t334;
    *(uint8_t*)0x7fff001fee74 = t335;
    *(uint8_t*)0x7fff001fee73 = t336;
    *(uint8_t*)0x7fff001fee72 = t337;
    *(uint8_t*)0x7fff001fee71 = t338;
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
    *(uint8_t*)0x7fff001fee97 = t339;
    *(uint8_t*)0x7fff001fee96 = t340;
    *(uint8_t*)0x7fff001fee95 = t341;
    *(uint8_t*)0x7fff001fee94 = t342;
    *(uint8_t*)0x7fff001fee93 = t343;
    *(uint8_t*)0x7fff001fee92 = t344;
    *(uint8_t*)0x7fff001fee91 = t345;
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
    *(uint8_t*)0x7fff001feecf = t346;
    *(uint8_t*)0x7fff001feece = t347;
    *(uint8_t*)0x7fff001feecd = t348;
    *(uint8_t*)0x7fff001feecc = t349;
    *(uint8_t*)0x7fff001feecb = t350;
    *(uint8_t*)0x7fff001feeca = t351;
    *(uint8_t*)0x7fff001feec9 = t352;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t353;
    *(uint8_t*)0x7fff001fee26 = t354;
    *(uint8_t*)0x7fff001fee25 = t355;
    *(uint8_t*)0x7fff001fee24 = t356;
    *(uint8_t*)0x7fff001fee23 = t357;
    *(uint8_t*)0x7fff001fee22 = t358;
    *(uint8_t*)0x7fff001fee21 = t359;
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
    *(uint8_t*)0x7fff001fef2f = t360;
    *(uint8_t*)0x7fff001fef2e = t361;
    *(uint8_t*)0x7fff001fef2d = t362;
    *(uint8_t*)0x7fff001fef2c = t363;
    *(uint8_t*)0x7fff001fef2b = t364;
    *(uint8_t*)0x7fff001fef2a = t365;
    *(uint8_t*)0x7fff001fef29 = t366;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t367;
    *(uint8_t*)0x7fff001fef3e = t368;
    *(uint8_t*)0x7fff001fef3d = t369;
    *(uint8_t*)0x7fff001fef3c = t370;
    *(uint8_t*)0x7fff001fef3b = t371;
    *(uint8_t*)0x7fff001fef3a = t372;
    *(uint8_t*)0x7fff001fef39 = t373;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t374;
    *(uint8_t*)0x7fff001fef46 = t375;
    *(uint8_t*)0x7fff001fef45 = t376;
    *(uint8_t*)0x7fff001fef44 = t377;
    *(uint8_t*)0x7fff001fef43 = t378;
    *(uint8_t*)0x7fff001fef42 = t379;
    *(uint8_t*)0x7fff001fef41 = t380;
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
    *(uint8_t*)0x7fff001fef67 = t381;
    *(uint8_t*)0x7fff001fef66 = t382;
    *(uint8_t*)0x7fff001fef65 = t383;
    *(uint8_t*)0x7fff001fef64 = t384;
    *(uint8_t*)0x7fff001fef63 = t385;
    *(uint8_t*)0x7fff001fef62 = t386;
    *(uint8_t*)0x7fff001fef61 = t387;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t388;
    *(uint8_t*)0x7fff001fef96 = t389;
    *(uint8_t*)0x7fff001fef95 = t390;
    *(uint8_t*)0x7fff001fef94 = t391;
    *(uint8_t*)0x7fff001fef93 = t392;
    *(uint8_t*)0x7fff001fef92 = t393;
    *(uint8_t*)0x7fff001fef91 = t394;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t395;
    *(uint8_t*)0x7fff001fef9e = t396;
    *(uint8_t*)0x7fff001fef9d = t397;
    *(uint8_t*)0x7fff001fef9c = t398;
    *(uint8_t*)0x7fff001fef9b = t399;
    *(uint8_t*)0x7fff001fef9a = t400;
    *(uint8_t*)0x7fff001fef99 = t401;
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
    *(uint8_t*)0x7fff001fefb7 = t402;
    *(uint8_t*)0x7fff001fefb6 = t403;
    *(uint8_t*)0x7fff001fefb5 = t404;
    *(uint8_t*)0x7fff001fefb4 = t405;
    *(uint8_t*)0x7fff001fefb3 = t406;
    *(uint8_t*)0x7fff001fefb2 = t407;
    *(uint8_t*)0x7fff001fefb1 = t408;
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

    // 0x1404411e3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14165585b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141655875: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v2735;

    // 0x141d9801f: push rbp
    *(uint8_t*)0x7fff001fee37 = t381;
    *(uint8_t*)0x7fff001fee36 = t382;
    *(uint8_t*)0x7fff001fee35 = t383;
    *(uint8_t*)0x7fff001fee34 = t384;
    *(uint8_t*)0x7fff001fee33 = t385;
    *(uint8_t*)0x7fff001fee32 = t386;
    *(uint8_t*)0x7fff001fee31 = t387;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d9803a: lea eax, [rdx + 0x1c]
    *(bytes<0>*)<sym> = t409;

    // 0x141d98042: and eax, ecx
    *(bytes<0>*)<sym> = t410;

    // 0x141d9804a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t411;
    *(uint8_t*)0x7fff001fedae = t412;
    *(uint8_t*)0x7fff001fedad = t413;
    *(uint8_t*)0x7fff001fedac = t414;
    *(uint8_t*)0x7fff001fedab = t415;
    *(uint8_t*)0x7fff001fedaa = t416;
    *(uint8_t*)0x7fff001feda9 = t417;
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x141d98057: cmp eax, 0x1c
    *(bytes<0>*)<sym> = t418;

    // 0x141d9805d: add ecx, edx
    *(bytes<0>*)<sym> = t419;

    // 0x141d98070: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t420;

    // 0x141d9807e: movzx ecx, dl
    *(bytes<0>*)<sym> = t421;
    *(bytes<0>*)<sym> = t422;

    // 0x141d98098: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t423;
    *(uint8_t*)0x7fff001fee1e = t424;
    *(uint8_t*)0x7fff001fee1d = t425;
    *(uint8_t*)0x7fff001fee1c = t426;
    *(uint8_t*)0x7fff001fee1b = t427;
    *(uint8_t*)0x7fff001fee1a = t428;
    *(uint8_t*)0x7fff001fee19 = t429;
    *(uint64_t*)0x7fff001fee18 = v2930;

    // 0x141d980a8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x99e698902dbf182;

    // 0x141d980ba: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1fec5e6896b02506;

    // 0x141d980c2: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x1;
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x141d980cd: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v2997;

    // 0x141d980de: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1fec5e6896b02505;

    // 0x141d98136: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t430;
    *(uint8_t*)0x7fff001fee26 = t431;
    *(uint8_t*)0x7fff001fee25 = t432;
    *(uint8_t*)0x7fff001fee24 = t433;
    *(uint8_t*)0x7fff001fee23 = t434;
    *(uint8_t*)0x7fff001fee22 = t435;
    *(uint8_t*)0x7fff001fee21 = t436;
    *(uint64_t*)0x7fff001fee20 = v3097;

    // 0x141d98170: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0xf7;
    *(uint8_t*)0x7fff001fee06 = 0x18;
    *(uint8_t*)0x7fff001fee05 = 0x6e;
    *(uint8_t*)0x7fff001fee04 = 0x40;
    *(uint8_t*)0x7fff001fee03 = 0xb0;
    *(uint8_t*)0x7fff001fee02 = 0xbc;
    *(uint8_t*)0x7fff001fee01 = 0xe5;
    *(uint64_t*)0x7fff001fee00 = v2798;

    // 0x141d98178: mov byte ptr [rbp - 6], r14b
    *(uint8_t*)0x7fff001fee2a = 0x52;

    // 0x141d98191: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x9;
    *(uint8_t*)0x7fff001fecb6 = 0xec;
    *(uint8_t*)0x7fff001fecb5 = 0xf4;
    *(uint8_t*)0x7fff001fecb4 = 0x40;
    *(uint8_t*)0x7fff001fecb3 = 0x2c;
    *(uint8_t*)0x7fff001fecb2 = 0x50;
    *(uint8_t*)0x7fff001fecb1 = 0x2e;
    *(uint64_t*)0x7fff001fecb0 = v3216;

    // 0x141d981b0: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3057;

    // 0x141d981d6: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3205;

    // 0x141d981e9: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x7e;
    *(uint8_t*)0x7fff001fecc6 = 0x61;
    *(uint8_t*)0x7fff001fecc5 = 0xf4;
    *(uint8_t*)0x7fff001fecc4 = 0x3e;
    *(uint8_t*)0x7fff001fecc3 = 0x66;
    *(uint8_t*)0x7fff001fecc2 = 0xe8;
    *(uint8_t*)0x7fff001fecc1 = 0xbc;
    *(uint64_t*)0x7fff001fecc0 = v3336;

    // 0x141d981f6: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x141d9823e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xc7;
    *(uint8_t*)0x7fff001fecd6 = 0xb8;
    *(uint8_t*)0x7fff001fecd5 = 0xab;
    *(uint8_t*)0x7fff001fecd4 = 0x30;
    *(uint8_t*)0x7fff001fecd3 = 0xfa;
    *(uint8_t*)0x7fff001fecd2 = 0x2c;
    *(uint8_t*)0x7fff001fecd1 = 0x5f;
    *(uint64_t*)0x7fff001fecd0 = v3448;

    // 0x141d9824a: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x141d982b8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3583;

    // 0x141d982bf: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3033;

    // 0x141d982d6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x9553de513ca8723a;

    // 0x141d982dc: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x141d9830e: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3577;

    // 0x141d9831e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x705d9ecdb4186bd;

    // 0x141d98327: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141d9836e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x27f7bac7a05d3f09;

    // 0x141d98379: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x141d98384: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3840;

    // 0x141d9838b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3858;

    // 0x141d98395: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3873;

    // 0x141d983a5: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3900;

    // 0x141d983d9: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t437;
    *(uint8_t*)0x7fff001fecae = t438;
    *(uint8_t*)0x7fff001fecad = t439;
    *(uint8_t*)0x7fff001fecac = t440;
    *(uint8_t*)0x7fff001fecab = t441;
    *(uint8_t*)0x7fff001fecaa = t442;
    *(uint8_t*)0x7fff001feca9 = t443;
    *(uint64_t*)0x7fff001feca8 = v3950;

    // 0x141d983e4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x42;
    *(uint8_t*)0x7fff001fed4e = 0x11;
    *(uint8_t*)0x7fff001fed4d = 0xfb;
    *(uint8_t*)0x7fff001fed4c = 0x6;
    *(uint8_t*)0x7fff001fed4b = 0x93;
    *(uint8_t*)0x7fff001fed4a = 0x10;
    *(uint8_t*)0x7fff001fed49 = 0x79;
    *(uint64_t*)0x7fff001fed48 = v3965;

    // 0x141d983f0: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t444;
    *(uint8_t*)0x7fff001fed06 = t445;
    *(uint8_t*)0x7fff001fed05 = t446;
    *(uint8_t*)0x7fff001fed04 = t447;
    *(uint8_t*)0x7fff001fed03 = t448;
    *(uint8_t*)0x7fff001fed02 = t449;
    *(uint8_t*)0x7fff001fed01 = t450;
    *(uint64_t*)0x7fff001fed00 = v3978;

    // 0x141d983fc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t451;
    *(uint8_t*)0x7fff001fee0e = t452;
    *(uint8_t*)0x7fff001fee0d = t453;
    *(uint8_t*)0x7fff001fee0c = t454;
    *(uint8_t*)0x7fff001fee0b = t455;
    *(uint8_t*)0x7fff001fee0a = t456;
    *(uint8_t*)0x7fff001fee09 = t457;
    *(uint64_t*)0x7fff001fee08 = v3991;

    // 0x141d98408: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v4004;

    // 0x141d98417: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v4017;

    // 0x141d98426: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4030;

    // 0x141d98435: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t458;
    *(uint8_t*)0x7fff001fecbe = t459;
    *(uint8_t*)0x7fff001fecbd = t460;
    *(uint8_t*)0x7fff001fecbc = t461;
    *(uint8_t*)0x7fff001fecbb = t462;
    *(uint8_t*)0x7fff001fecba = t463;
    *(uint8_t*)0x7fff001fecb9 = t464;
    *(uint64_t*)0x7fff001fecb8 = v4043;

    // 0x141d98444: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t465;
    *(uint8_t*)0x7fff001feca6 = t466;
    *(uint8_t*)0x7fff001feca5 = t467;
    *(uint8_t*)0x7fff001feca4 = t468;
    *(uint8_t*)0x7fff001feca3 = t469;
    *(uint8_t*)0x7fff001feca2 = t470;
    *(uint8_t*)0x7fff001feca1 = t471;
    *(uint64_t*)0x7fff001feca0 = v4056;

    // 0x141d98454: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4069;

    // 0x141d98466: imul ecx, ecx, 0x92e0dfc7
    *(bytes<0>*)<sym> = t472;

    // 0x141d98483: and r10d, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x141d98486: and r9d, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x141d98489: and eax, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x141d98495: shr edx, 0xe
    *(bytes<0>*)<sym> = t474;

    // 0x141d9849c: and edx, r8d
    *(bytes<0>*)<sym> = t475;

    // 0x141d9849f: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141d984b0: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d984bb: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d984c9: and r10d, r8d
    *(bytes<0>*)<sym> = t475;

    // 0x141d984d2: and r8d, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x141d984d5: shl ebx, 0xe
    *(bytes<0>*)<sym> = t477;

    // 0x141d984d8: or ebx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x141d984dd: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t479;

    // 0x141d984e3: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d984ed: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d984fd: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d9850a: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d9852b: and ebx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x141d9852d: movzx eax, cl
    *(bytes<0>*)<sym> = t481;
    *(bytes<0>*)<sym> = t482;

    // 0x141d98530: shl eax, 0x1c
    *(bytes<0>*)<sym> = t483;

    // 0x141d98533: or ebx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x141d98599: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3477;

    // 0x141d985bd: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x2;
    *(uint64_t*)0x7fff001fece0 = v4590;

    // 0x141d9860c: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d98616: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d9865a: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d98663: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d98674: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d98683: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d986b6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x42;
    *(uint8_t*)0x7fff001fed76 = 0x87;
    *(uint8_t*)0x7fff001fed75 = 0x21;
    *(uint8_t*)0x7fff001fed74 = 0x64;
    *(uint8_t*)0x7fff001fed73 = 0xab;
    *(uint8_t*)0x7fff001fed72 = 0x55;
    *(uint8_t*)0x7fff001fed71 = 0x8f;
    *(uint64_t*)0x7fff001fed70 = v4989;

    // 0x141d98723: shr ecx, 4
    *(bytes<0>*)<sym> = t485;

    // 0x141d98726: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = t486;
    *(uint8_t*)0x7fff001feda6 = t487;
    *(uint8_t*)0x7fff001feda5 = t488;
    *(uint8_t*)0x7fff001feda4 = t489;
    *(uint32_t*)0x7fff001feda4 = v5115;

    // 0x141d9872f: movzx ecx, cl
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x141d98732: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t492;
    *(uint8_t*)0x7fff001fecf6 = t493;
    *(uint8_t*)0x7fff001fecf5 = t494;
    *(uint8_t*)0x7fff001fecf4 = t495;
    *(uint8_t*)0x7fff001fecf3 = t496;
    *(uint8_t*)0x7fff001fecf2 = t497;
    *(uint8_t*)0x7fff001fecf1 = t498;
    *(uint64_t*)0x7fff001fecf0 = v5139;

    // 0x141d98739: and ecx, 1
    *(bytes<0>*)<sym> = t499;

    // 0x141d9873f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t500;
    *(uint8_t*)0x7fff001fed7e = t501;
    *(uint8_t*)0x7fff001fed7d = t502;
    *(uint8_t*)0x7fff001fed7c = t503;
    *(uint8_t*)0x7fff001fed7b = t504;
    *(uint8_t*)0x7fff001fed7a = t505;
    *(uint8_t*)0x7fff001fed79 = t506;
    *(uint64_t*)0x7fff001fed78 = v5153;

    // 0x141d98758: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xa2;
    *(uint8_t*)0x7fff001fed26 = 0x3d;
    *(uint8_t*)0x7fff001fed25 = 0x55;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0xbe;
    *(uint8_t*)0x7fff001fed22 = 0xd6;
    *(uint8_t*)0x7fff001fed21 = 0x15;
    *(uint64_t*)0x7fff001fed20 = v5189;

    // 0x141d98765: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5207;

    // 0x141d987ab: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x27;
    *(uint8_t*)0x7fff001fed2e = 0x90;
    *(uint8_t*)0x7fff001fed2d = 0x70;
    *(uint8_t*)0x7fff001fed2c = 0x19;
    *(uint8_t*)0x7fff001fed2b = 0xc;
    *(uint8_t*)0x7fff001fed2a = 0xd4;
    *(uint8_t*)0x7fff001fed29 = 0x7c;
    *(uint64_t*)0x7fff001fed28 = v5284;

    // 0x141d987b6: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141d987fc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x34;
    *(uint8_t*)0x7fff001fed36 = 0x8;
    *(uint8_t*)0x7fff001fed35 = 0x86;
    *(uint8_t*)0x7fff001fed34 = 0x7d;
    *(uint8_t*)0x7fff001fed33 = 0x5c;
    *(uint8_t*)0x7fff001fed32 = 0x62;
    *(uint8_t*)0x7fff001fed31 = 0x98;
    *(uint64_t*)0x7fff001fed30 = v5377;

    // 0x141d98813: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5408;

    // 0x141d9882d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t507;
    *(uint8_t*)0x7fff001fedd6 = t508;
    *(uint8_t*)0x7fff001fedd5 = t509;
    *(uint8_t*)0x7fff001fedd4 = t510;
    *(uint8_t*)0x7fff001fedd3 = t504;
    *(uint8_t*)0x7fff001fedd2 = t505;
    *(uint8_t*)0x7fff001fedd1 = t506;
    *(uint64_t*)0x7fff001fedd0 = v5426;

    // 0x141d98843: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7e4e11ff0e65b63d;

    // 0x141d98846: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141d98856: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7e4e11ff0e65b63e;

    // 0x141d988e8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5617;

    // 0x141d988ec: mov dword ptr [rbp - 0x90], r15d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x1;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x141d98907: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t511;
    *(uint8_t*)0x7fff001fed0e = t512;
    *(uint8_t*)0x7fff001fed0d = t513;
    *(uint8_t*)0x7fff001fed0c = t514;
    *(uint8_t*)0x7fff001fed0b = t515;
    *(uint8_t*)0x7fff001fed0a = t516;
    *(uint8_t*)0x7fff001fed09 = t517;
    *(uint64_t*)0x7fff001fed08 = v5655;

    // 0x141d98912: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t518;
    *(uint8_t*)0x7fff001fee2c = t518;

    // 0x141d98943: mov dword ptr [rdx + rcx], ebx
    *(uint8_t*)0x7fff001fed3b = t519;
    *(uint8_t*)0x7fff001fed3a = t520;
    *(uint8_t*)0x7fff001fed39 = t521;
    *(uint8_t*)0x7fff001fed38 = t522;
    *(uint32_t*)0x7fff001fed38 = v4457;

    // 0x141d9895d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t523;
    *(uint8_t*)0x7fff001fed16 = t524;
    *(uint8_t*)0x7fff001fed15 = t525;
    *(uint8_t*)0x7fff001fed14 = t526;
    *(uint8_t*)0x7fff001fed13 = t527;
    *(uint8_t*)0x7fff001fed12 = t528;
    *(uint8_t*)0x7fff001fed11 = t529;
    *(uint64_t*)0x7fff001fed10 = v5750;

    // 0x141d98967: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t530;
    *(uint8_t*)0x7fff001fee2b = t530;

    // 0x141d989a6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t531;
    *(uint8_t*)0x7fff001fed1e = t532;
    *(uint8_t*)0x7fff001fed1d = t533;
    *(uint8_t*)0x7fff001fed1c = t534;
    *(uint8_t*)0x7fff001fed1b = t535;
    *(uint8_t*)0x7fff001fed1a = t536;
    *(uint8_t*)0x7fff001fed19 = t537;
    *(uint64_t*)0x7fff001fed18 = v5834;

    // 0x141d989b1: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = t538;
    *(uint8_t*)0x7fff001fee2d = t538;

    // 0x141d989e4: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t539;
    *(uint8_t*)0x7fff001fecfe = t540;
    *(uint8_t*)0x7fff001fecfd = t541;
    *(uint8_t*)0x7fff001fecfc = t542;
    *(uint8_t*)0x7fff001fecfb = t543;
    *(uint8_t*)0x7fff001fecfa = t544;
    *(uint8_t*)0x7fff001fecf9 = t545;
    *(uint64_t*)0x7fff001fecf8 = v5909;

    // 0x141d98a1f: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xb;
    *(uint8_t*)0x7fff001fedae = 0x8f;
    *(uint8_t*)0x7fff001fedad = 0x19;
    *(uint8_t*)0x7fff001fedac = 0xdc;
    *(uint8_t*)0x7fff001fedab = 0xd2;
    *(uint8_t*)0x7fff001fedaa = 0xbf;
    *(uint8_t*)0x7fff001feda9 = 0xa4;
    *(uint64_t*)0x7fff001feda8 = v5978;

    // 0x141d98a26: mov eax, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x141d98a2e: movzx eax, al
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x141d98a31: and eax, r15d
    *(bytes<0>*)<sym> = t549;

    // 0x141d98a34: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t550;
    *(uint8_t*)0x7fff001fee1e = t551;
    *(uint8_t*)0x7fff001fee1d = t552;
    *(uint8_t*)0x7fff001fee1c = t553;
    *(uint8_t*)0x7fff001fee1b = t554;
    *(uint8_t*)0x7fff001fee1a = t555;
    *(uint8_t*)0x7fff001fee19 = t556;
    *(uint64_t*)0x7fff001fee18 = v6020;

    // 0x141d98a5b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6085;

    // 0x141d98ad5: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x14;
    *(uint8_t*)0x7fff001fedb6 = 0xc9;
    *(uint8_t*)0x7fff001fedb5 = 0x14;
    *(uint8_t*)0x7fff001fedb4 = 0xd1;
    *(uint8_t*)0x7fff001fedb3 = 0xdc;
    *(uint8_t*)0x7fff001fedb2 = 0x9b;
    *(uint8_t*)0x7fff001fedb1 = 0x8b;
    *(uint64_t*)0x7fff001fedb0 = v6203;

    // 0x141d98b25: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t557;
    *(uint8_t*)0x7fff001fedee = t558;
    *(uint8_t*)0x7fff001feded = t559;
    *(uint8_t*)0x7fff001fedec = t560;
    *(uint8_t*)0x7fff001fedeb = t561;
    *(uint8_t*)0x7fff001fedea = t562;
    *(uint8_t*)0x7fff001fede9 = t563;
    *(uint64_t*)0x7fff001fede8 = v6325;

    // 0x141d98c67: and eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t564;

    // 0x141d98c75: and r8d, edx
    *(bytes<0>*)<sym> = t565;

    // 0x141d98d1c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t566;
    *(uint8_t*)0x7fff001fee0e = t567;
    *(uint8_t*)0x7fff001fee0d = t568;
    *(uint8_t*)0x7fff001fee0c = t569;
    *(uint8_t*)0x7fff001fee0b = t570;
    *(uint8_t*)0x7fff001fee0a = t571;
    *(uint8_t*)0x7fff001fee09 = t572;
    *(uint64_t*)0x7fff001fee08 = v6918;

    // 0x141d98d38: or eax, r11d
    *(bytes<0>*)<sym> = t573;

    // 0x141d98d3e: or eax, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x141d98d46: and eax, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x141d98d72: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t576;
    *(uint8_t*)0x7fff001fedf6 = t577;
    *(uint8_t*)0x7fff001fedf5 = t578;
    *(uint8_t*)0x7fff001fedf4 = t579;
    *(uint8_t*)0x7fff001fedf3 = t580;
    *(uint8_t*)0x7fff001fedf2 = t581;
    *(uint8_t*)0x7fff001fedf1 = t582;
    *(uint64_t*)0x7fff001fedf0 = v7013;

    // 0x141d98eef: movzx eax, al
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x141d98ef9: and esi, eax
    *(bytes<0>*)<sym> = t585;

    // 0x141d98f52: mov dword ptr [rbp - 0x1c], edx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x141d98f6a: lea r9d, [rsi + rax]
    *(bytes<0>*)<sym> = t586;

    // 0x141d98f77: cmp sil, r9b
    *(bytes<0>*)<sym> = t587;

    // 0x141d98f81: cmp r9b, r11b
    *(bytes<0>*)<sym> = t588;

    // 0x141d98f84: mov esi, eax
    *(bytes<0>*)<sym> = t589;

    // 0x141d98f9f: mov qword ptr [rdx + r9], r13
    *(uint8_t*)0x7fff001ff00f = 0x42;
    *(uint8_t*)0x7fff001ff00e = 0x87;
    *(uint8_t*)0x7fff001ff00d = 0x21;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0xab;
    *(uint8_t*)0x7fff001ff00a = 0x55;
    *(uint8_t*)0x7fff001ff009 = 0x8f;
    *(uint64_t*)0x7fff001ff008 = v7659;

    // 0x141d98fa3: lea r9d, [rsi*8]
    *(bytes<0>*)<sym> = t590;

    // 0x141d98fae: cmp sil, al
    *(bytes<0>*)<sym> = t591;

    // 0x141d98fbc: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t592;
    *(uint8_t*)0x7fff001fee46 = t593;
    *(uint8_t*)0x7fff001fee45 = t594;
    *(uint8_t*)0x7fff001fee44 = t595;
    *(uint8_t*)0x7fff001fee43 = t596;
    *(uint8_t*)0x7fff001fee42 = t597;
    *(uint8_t*)0x7fff001fee41 = t598;
    *(uint64_t*)0x7fff001fee40 = v7692;

    // 0x141d98fbf: mov qword ptr [rax + 8], r10
    *(uint8_t*)0x7fff001fee4f = t599;
    *(uint8_t*)0x7fff001fee4e = t600;
    *(uint8_t*)0x7fff001fee4d = t601;
    *(uint8_t*)0x7fff001fee4c = t602;
    *(uint8_t*)0x7fff001fee4b = t603;
    *(uint8_t*)0x7fff001fee4a = t604;
    *(uint8_t*)0x7fff001fee49 = t605;
    *(uint64_t*)0x7fff001fee48 = v6656;

    // 0x141d98fc7: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t606;
    *(uint8_t*)0x7fff001fee76 = t607;
    *(uint8_t*)0x7fff001fee75 = t608;
    *(uint8_t*)0x7fff001fee74 = t609;
    *(uint8_t*)0x7fff001fee73 = t610;
    *(uint8_t*)0x7fff001fee72 = t611;
    *(uint8_t*)0x7fff001fee71 = t612;
    *(uint64_t*)0x7fff001fee70 = v7716;

    // 0x141d98fcf: mov qword ptr [rax + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t613;
    *(uint8_t*)0x7fff001feeee = t614;
    *(uint8_t*)0x7fff001feeed = t615;
    *(uint8_t*)0x7fff001feeec = t616;
    *(uint8_t*)0x7fff001feeeb = t617;
    *(uint8_t*)0x7fff001feeea = t618;
    *(uint8_t*)0x7fff001feee9 = t619;
    *(uint64_t*)0x7fff001feee8 = v7729;

    // 0x141d98fd6: mov qword ptr [rax + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t620;
    *(uint8_t*)0x7fff001fef36 = t621;
    *(uint8_t*)0x7fff001fef35 = t622;
    *(uint8_t*)0x7fff001fef34 = t623;
    *(uint8_t*)0x7fff001fef33 = t624;
    *(uint8_t*)0x7fff001fef32 = t625;
    *(uint8_t*)0x7fff001fef31 = t626;
    *(uint64_t*)0x7fff001fef30 = v7286;

    // 0x141d98fdd: mov qword ptr [rax + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7322;

    // 0x141d98fe4: mov qword ptr [rax + 0x128], rbx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7396;

    // 0x141d98feb: mov qword ptr [rax + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t627;
    *(uint8_t*)0x7fff001fef96 = t628;
    *(uint8_t*)0x7fff001fef95 = t629;
    *(uint8_t*)0x7fff001fef94 = t630;
    *(uint8_t*)0x7fff001fef93 = t631;
    *(uint8_t*)0x7fff001fef92 = t632;
    *(uint8_t*)0x7fff001fef91 = t633;
    *(uint64_t*)0x7fff001fef90 = v7555;

    // 0x141d98ff9: mov qword ptr [rax + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t634;
    *(uint8_t*)0x7fff001fef9e = t635;
    *(uint8_t*)0x7fff001fef9d = t636;
    *(uint8_t*)0x7fff001fef9c = t637;
    *(uint8_t*)0x7fff001fef9b = t638;
    *(uint8_t*)0x7fff001fef9a = t639;
    *(uint8_t*)0x7fff001fef99 = t640;
    *(uint64_t*)0x7fff001fef98 = v7786;

    // 0x141d99021: movzx eax, r9b
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x141d9911f: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t643;
    *(uint8_t*)0x7fff001fefb6 = t644;
    *(uint8_t*)0x7fff001fefb5 = t645;
    *(uint8_t*)0x7fff001fefb4 = t646;
    *(uint8_t*)0x7fff001fefb3 = t647;
    *(uint8_t*)0x7fff001fefb2 = t648;
    *(uint8_t*)0x7fff001fefb1 = t649;
    *(uint64_t*)0x7fff001fefb0 = v8148;

    // 0x141d99129: and ecx, 1
    *(bytes<0>*)<sym> = t499;

    // 0x141d99153: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xbd;
    *(uint8_t*)0x7fff001fede6 = 0xaa;
    *(uint8_t*)0x7fff001fede5 = 0x99;
    *(uint8_t*)0x7fff001fede4 = 0xba;
    *(uint8_t*)0x7fff001fede3 = 0x5c;
    *(uint8_t*)0x7fff001fede2 = 0x26;
    *(uint8_t*)0x7fff001fede1 = 0x34;
    *(uint64_t*)0x7fff001fede0 = v8198;

    // 0x141d9915c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xcc;
    *(uint8_t*)0x7fff001fee0e = 0x77;
    *(uint8_t*)0x7fff001fee0d = 0x3c;
    *(uint8_t*)0x7fff001fee0c = 0xbd;
    *(uint8_t*)0x7fff001fee0b = 0x79;
    *(uint8_t*)0x7fff001fee0a = 0xee;
    *(uint8_t*)0x7fff001fee09 = 0x6;
    *(uint64_t*)0x7fff001fee08 = v8188;

    // 0x141d99160: imul ecx, eax
    *(bytes<0>*)<sym> = t650;

    // 0x141d9916c: movzx ebx, al
    *(bytes<0>*)<sym> = t651;
    *(bytes<0>*)<sym> = t652;

    // 0x141d9916f: and ebx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t653;

    // 0x141d99198: add eax, r8d
    *(bytes<0>*)<sym> = t654;

    // 0x141d9919b: sub edx, eax
    *(bytes<0>*)<sym> = t655;

    // 0x141d9919d: add edx, 0x7520
    *(bytes<0>*)<sym> = t656;

    // 0x141d991a7: mov r14d, edi
    *(bytes<0>*)<sym> = t657;

    // 0x141d991aa: sub r14d, eax
    *(bytes<0>*)<sym> = t658;

    // 0x141d991ad: sub r14d, edx
    *(bytes<0>*)<sym> = t659;

    // 0x141d991b0: imul r14d, ebx
    *(bytes<0>*)<sym> = t660;

    // 0x141d991c6: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee10 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141d991fd: sub r11d, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x141d99200: sub r11d, edx
    *(bytes<0>*)<sym> = t662;

    // 0x141d99203: sub r11d, r14d
    *(bytes<0>*)<sym> = t663;

    // 0x141d99210: sub r15d, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x141d99213: sub r15d, edx
    *(bytes<0>*)<sym> = t665;

    // 0x141d99216: sub r15d, r14d
    *(bytes<0>*)<sym> = t666;

    // 0x141d99219: sub r15d, r11d
    *(bytes<0>*)<sym> = t667;

    // 0x141d9924e: sub ebx, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x141d99250: sub ebx, edx
    *(bytes<0>*)<sym> = t669;

    // 0x141d99252: sub ebx, r14d
    *(bytes<0>*)<sym> = t670;

    // 0x141d99255: sub ebx, r11d
    *(bytes<0>*)<sym> = t671;

    // 0x141d9925e: add edx, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x141d99260: add edx, r14d
    *(bytes<0>*)<sym> = t673;

    // 0x141d99263: add edx, r11d
    *(bytes<0>*)<sym> = t674;

    // 0x141d99272: mov word ptr [r15 + 0x198], dx
    *(uint8_t*)0x7fff001fefd8 = t675;
    *(uint16_t*)0x7fff001fefd8 = t676;

    // 0x141d99346: mov dword ptr [r15 + 0x19a], ecx
    *(uint8_t*)0x7fff001fefdd = t677;
    *(uint8_t*)0x7fff001fefdc = t678;
    *(uint8_t*)0x7fff001fefdb = t679;
    *(uint8_t*)0x7fff001fefda = t680;
    *(uint32_t*)0x7fff001fefda = t681;

    // 0x141d99351: mov word ptr [r15 + 0x19e], cx
    *(uint8_t*)0x7fff001fefdf = t682;
    *(uint8_t*)0x7fff001fefde = t683;
    *(uint16_t*)0x7fff001fefde = t684;

    // 0x141d9935d: mov word ptr [r15 + 0x1a0], dx
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefe0 = 0x0;
    *(uint16_t*)0x7fff001fefe0 = 0x0;

    // 0x1404128c2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x1404128c7;

    // 0x1404128cf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x1404128d3;

    // 0x42872164ab558ff5: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t685;
    *(uint8_t*)0x42872164ab558ff5 = t685;

    // 0x42872164ab558ff7: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t686;
    *(uint8_t*)0x42872164ab558ff5 = t686;

    // 0x42872164ab558ff9: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t687;
    *(uint8_t*)0x42872164ab558ff5 = t687;

    // 0x42872164ab558ffb: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t688;
    *(uint8_t*)0x42872164ab558ff5 = t688;

    // 0x42872164ab558ffd: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t689;
    *(uint8_t*)0x42872164ab558ff5 = t689;

    // 0x42872164ab558fff: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t690;
    *(uint8_t*)0x42872164ab558ff5 = t690;

    // 0x42872164ab559001: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t691;
    *(uint8_t*)0x42872164ab558ff5 = t691;

    // 0x42872164ab559003: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t692;
    *(uint8_t*)0x42872164ab558ff5 = t692;

    // 0x42872164ab559005: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t693;
    *(uint8_t*)0x42872164ab558ff5 = t693;

    // 0x42872164ab559007: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t694;
    *(uint8_t*)0x42872164ab558ff5 = t694;

    // 0x42872164ab559009: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t695;
    *(uint8_t*)0x42872164ab558ff5 = t695;

    // 0x42872164ab55900b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t696;
    *(uint8_t*)0x42872164ab558ff5 = t696;

    // 0x42872164ab55900d: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t697;
    *(uint8_t*)0x42872164ab558ff5 = t697;

    // 0x42872164ab55900f: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t698;
    *(uint8_t*)0x42872164ab558ff5 = t698;

    // 0x42872164ab559011: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t699;
    *(uint8_t*)0x42872164ab558ff5 = t699;

    // 0x42872164ab559013: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t700;
    *(uint8_t*)0x42872164ab558ff5 = t700;

    // 0x42872164ab559015: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t701;
    *(uint8_t*)0x42872164ab558ff5 = t701;

    // 0x42872164ab559017: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t702;
    *(uint8_t*)0x42872164ab558ff5 = t702;

    // 0x42872164ab559019: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t703;
    *(uint8_t*)0x42872164ab558ff5 = t703;

    // 0x42872164ab55901b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t704;
    *(uint8_t*)0x42872164ab558ff5 = t704;

    // 0x42872164ab55901d: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t705;
    *(uint8_t*)0x42872164ab558ff5 = t705;

    // 0x42872164ab55901f: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t706;
    *(uint8_t*)0x42872164ab558ff5 = t706;

    // 0x42872164ab559021: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t707;
    *(uint8_t*)0x42872164ab558ff5 = t707;

    // 0x42872164ab559023: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t708;
    *(uint8_t*)0x42872164ab558ff5 = t708;

    // 0x42872164ab559025: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t709;
    *(uint8_t*)0x42872164ab558ff5 = t709;

    // 0x42872164ab559027: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t710;
    *(uint8_t*)0x42872164ab558ff5 = t710;

    // 0x42872164ab559029: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t711;
    *(uint8_t*)0x42872164ab558ff5 = t711;

    // 0x42872164ab55902b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t712;
    *(uint8_t*)0x42872164ab558ff5 = t712;

    // 0x42872164ab55902d: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t713;
    *(uint8_t*)0x42872164ab558ff5 = t713;

    // 0x42872164ab55902f: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t714;
    *(uint8_t*)0x42872164ab558ff5 = t714;

    // 0x42872164ab559031: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t715;
    *(uint8_t*)0x42872164ab558ff5 = t715;

    // 0x42872164ab559033: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t716;
    *(uint8_t*)0x42872164ab558ff5 = t716;

    // 0x42872164ab559035: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t717;
    *(uint8_t*)0x42872164ab558ff5 = t717;

    // 0x42872164ab559037: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t718;
    *(uint8_t*)0x42872164ab558ff5 = t718;

    // 0x42872164ab559039: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t719;
    *(uint8_t*)0x42872164ab558ff5 = t719;

    // 0x42872164ab55903b: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t720;
    *(uint8_t*)0x42872164ab558ff5 = t720;

    // 0x42872164ab55903d: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t721;
    *(uint8_t*)0x42872164ab558ff5 = t721;

    // 0x42872164ab55903f: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t722;
    *(uint8_t*)0x42872164ab558ff5 = t722;

    // 0x42872164ab559041: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t723;
    *(uint8_t*)0x42872164ab558ff5 = t723;

    // 0x42872164ab559043: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t724;
    *(uint8_t*)0x42872164ab558ff5 = t724;

    // 0x42872164ab559045: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t725;
    *(uint8_t*)0x42872164ab558ff5 = t725;

    // 0x42872164ab559047: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t726;
    *(uint8_t*)0x42872164ab558ff5 = t726;

    // 0x42872164ab559049: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = t727;
    *(uint8_t*)0x42872164ab558ff5 = t727;
```
