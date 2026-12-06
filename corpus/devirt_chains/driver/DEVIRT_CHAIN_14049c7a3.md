# Devirtualized pseudocode — chain driver_14049c7a3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049c7a3` |
| seed | `0x7c6a20ddd292d66a` |
| insns_emulated | `3982` |
| expected_insns | `1099` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x88fe3a782caccd2e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1031 |
| raw mem_writes | 6864 |
| stmts after lifting | 2337 |
| constant-only writes before fold | 1238 |
| constant-only writes after fold  | 1238 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 646 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.16 |

## Final register state (meta.final_regs)

```
   rax = 0x88fe3a782cacb724
   rcx = 0x0
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x88fe3a782caccd30
```

## CSE common sub-expressions

```
    t1 = (v5033 ^ v5031)
    t2 = (v5037 * v5031)
    t3 = (v5048 >> 0x3c)
    t4 = (v5057 >> 0x20)
    t5 = (v5059 >> (zext<64>(extract<7:0>(v5050)) & 0x3f))
    t6 = (v5075 ^ v5073)
    t7 = (v5077 * v5073)
    t8 = (v5088 >> 0x3c)
    t9 = (v5097 >> 0x20)
   t10 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
   t11 = (v5066 ^ v5044)
   t12 = (v5113 * v5031)
   t13 = (v5106 ^ v5084)
   t14 = (v5124 * v5073)
   t15 = (v5131 ^ v5120)
   t16 = (v5142 + v5135)
   t17 = (v5154 ^ v5152)
   t18 = (v5156 * v5152)
   t19 = (v5167 >> 0x3c)
   t20 = (v5176 >> 0x20)
   t21 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
   t22 = (v5185 ^ v5163)
   t23 = (v5192 * v5152)
   t24 = (v5199 ^ v5120)
   t25 = (v5210 ^ v5203)
   t26 = (v5221 ^ v5219)
   t27 = (v5234 * v5219)
   t28 = (v5245 >> 0x3c)
   t29 = (v5254 >> 0x20)
   t30 = (v5256 >> (zext<64>(extract<7:0>(v5247)) & 0x3f))
   t31 = (v5263 ^ v5241)
   t32 = (v5270 * v5219)
   t33 = (v5277 ^ v5120)
   t34 = (v5288 ^ v5281)
   t35 = (v5290 | v5212)
   t36 = concat(0x0, ((v5309 == 1) ? 0x1 : 0x0))
   t37 = (v5315 ^ v5313)
   t38 = (v5317 * v5313)
   t39 = (v5328 >> 0x3c)
   t40 = (v5337 >> 0x20)
   t41 = (v5339 >> (zext<64>(extract<7:0>(v5330)) & 0x3f))
   t42 = (v5346 ^ v5324)
   t43 = (v5498 * v5313)
   t44 = (v5505 ^ v5120)
   t45 = concat(0x0, ((v5531 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5628)
   t47 = (v5144 * v5636)
   t48 = (v5835 - v5818)
   t49 = (v5858 + v5818)
   t50 = (v6077 - v6069)
   t51 = (v6087 + v6079)
   t52 = (v6113 ^ v6109)
   t53 = (v6115 * v6109)
   t54 = (v6126 >> 0x3c)
   t55 = (v6135 >> 0x20)
   t56 = (v6137 >> (zext<64>(extract<7:0>(v6128)) & 0x3f))
   t57 = (v6144 ^ v6122)
   t58 = (v6160 ^ v6158)
   t59 = (v6162 * v6158)
   t60 = (v6173 >> 0x3c)
   t61 = (v6182 >> 0x20)
   t62 = (v6184 >> (zext<64>(extract<7:0>(v6175)) & 0x3f))
   t63 = (v6151 * v6109)
   t64 = (v6191 ^ v6169)
   t65 = (v6202 * v6158)
   t66 = (v6209 ^ v6198)
   t67 = (v6222 ^ v6220)
   t68 = (v6224 * v6220)
   t69 = (v6235 >> 0x3c)
   t70 = (v6244 >> 0x20)
   t71 = (v6246 >> (zext<64>(extract<7:0>(v6237)) & 0x3f))
   t72 = (v6260 ^ v6213)
   t73 = (v6253 ^ v6231)
   t74 = (v6282 * v6220)
   t75 = (v6289 ^ v6198)
   t76 = (v6300 ^ v6293)
   t77 = (v6331 - v6101)
   t78 = (v6360 | v6302)
   t79 = concat(0xa6bc228db44ddd, ((v6367 == 1) ? 0x1 : 0x0))
   t80 = (v6373 ^ v6371)
   t81 = (v6375 * v6371)
   t82 = (v6386 >> 0x3c)
   t83 = (v6395 >> 0x20)
   t84 = (v6397 >> (zext<64>(extract<7:0>(v6388)) & 0x3f))
   t85 = concat(0xa6bc228db44ddd, (((v6367 == 1) ? 0x1 : 0x0) & 0x1))
   t86 = (v6404 ^ v6382)
   t87 = (v6418 * v6371)
   t88 = (v6425 ^ v6198)
   t89 = (v6436 ^ v6429)
   t90 = concat(0x0, ((v6443 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v6461)
   t92 = zext<?>(v6464)
   t93 = (v6487 ^ v6485)
   t94 = (v6489 * v6485)
   t95 = (v6500 >> 0x3c)
   t96 = (v6509 >> 0x20)
   t97 = (v6511 >> (zext<64>(extract<7:0>(v6502)) & 0x3f))
   t98 = (v6518 ^ v6496)
   t99 = (v6525 * v6485)
  t100 = (v6532 ^ v6198)
  t101 = (v6554 - v6101)
  t102 = (v6556 - v6358)
  t103 = (v6572 + v6564)
  t104 = (v6584 ^ v6582)
  t105 = (v6586 * v6582)
  t106 = (v6597 >> 0x3c)
  t107 = (v6606 >> 0x20)
  t108 = (v6608 >> (zext<64>(extract<7:0>(v6599)) & 0x3f))
  t109 = (v6615 ^ v6593)
  t110 = (v6631 ^ v6629)
  t111 = (v6633 * v6629)
  t112 = (v6644 >> 0x3c)
  t113 = (v6653 >> 0x20)
  t114 = (v6655 >> (zext<64>(extract<7:0>(v6646)) & 0x3f))
  t115 = (v6622 * v6582)
  t116 = (v6662 ^ v6640)
  t117 = (v6673 * v6629)
  t118 = (v6669 ^ v6680)
  t119 = (v6693 ^ v6691)
  t120 = (v6695 * v6691)
  t121 = (v6706 >> 0x3c)
  t122 = (v6715 >> 0x20)
  t123 = (v6717 >> (zext<64>(extract<7:0>(v6708)) & 0x3f))
  t124 = (v6731 ^ v6684)
  t125 = (v6724 ^ v6702)
  t126 = (v6740 * v6691)
  t127 = (v6747 ^ v6680)
  t128 = (v6758 ^ v6751)
  t129 = (v6574 * v6472)
  t130 = (v6358 + v6767)
  t131 = (v6784 + v6101)
  t132 = (v6794 - v6786)
  t133 = (v6760 | v6733)
  t134 = concat(0xcae679, ((v6826 == 1) ? 0x1 : 0x0))
  t135 = concat(0xcae679, (((v6826 == 1) ? 0x1 : 0x0) & 0x1))
  t136 = (v6839 ^ v6837)
  t137 = (v6843 * v6837)
  t138 = (v6854 >> 0x3c)
  t139 = (v6863 >> 0x20)
  t140 = (v6865 >> (zext<64>(extract<7:0>(v6856)) & 0x3f))
  t141 = (v6872 ^ v6850)
  t142 = (v6879 * v6837)
  t143 = (v6886 ^ v6680)
  t144 = concat(0x0, ((v6912 == 1) ? 0x1 : 0x0))
  t145 = (v6841 ^ v6933)
  t146 = (v6935 * v6933)
  t147 = (v6946 >> 0x3c)
  t148 = (v6955 >> 0x20)
  t149 = (v6957 >> (zext<64>(extract<7:0>(v6948)) & 0x3f))
  t150 = zext<?>(v6972)
  t151 = zext<?>(v6975)
  t152 = (v6964 ^ v6942)
  t153 = (v6983 * v6933)
  t154 = (v6990 ^ v6680)
  t155 = (v7012 - v6101)
  t156 = (v7014 - v6358)
  t157 = (v7022 - v6767)
  t158 = (v7030 - v6817)
  t159 = (v7046 + v7038)
  t160 = (v6786 + v5353)
  t161 = (v7056 + v6817)
  t162 = (v7048 * v6976)
  t163 = (v7064 + v7072)
  t164 = (v7099 - v7097)
  t165 = (v7111 | v5629)
  t166 = (v7129 * v7101)
  t167 = (v7140 - v7097)
  t168 = (v7142 - v7136)
  t169 = (v7101 - v7136)
  t170 = (v7136 + v7097)
  t171 = (v7166 + v7178)
  t172 = (v7158 - v7178)
  t173 = (v7150 - v7178)
  t174 = (v7198 * v7208)
  t175 = (v7182 + v7210)
  t176 = (v7200 - v7210)
  t177 = (v7230 | v7232)
  t178 = (v7222 * v7234)
  t179 = (v7252 + v7214)
  t180 = (v7287 | v7208)
  t181 = concat(extract<63:8>(v7208), 0x0)
  t182 = (v7362 * v7351)
  t183 = (v7374 | v6976)
  t184 = (v7277 * v7376)
  t185 = (v7408 * v7376)
  t186 = (v7443 * v7376)
  t187 = (v7474 * v7358)
  t188 = zext<?>(v7482)
  t189 = (v7499 * v5629)
  t190 = (v7483 - v7487)
  t191 = (v7505 - v7501)
  t192 = (v7521 + v7501)
  t193 = (v7487 + v7525)
  t194 = (v7541 - v7525)
  t195 = (v7491 - v7525)
  t196 = (v7559 - v7525)
  t197 = (v7533 + v7573)
  t198 = (v7551 - v7573)
  t199 = (v7593 - v7573)
  t200 = (v7603 * v7605)
  t201 = (v7577 + v7607)
  t202 = (v7595 - v7607)
  t203 = (v7585 - v7607)
  t204 = (v7611 + v7635)
  t205 = (v7627 - v7635)
  t206 = (v7647 * v6976)
  t207 = (v7655 + v7639)
  t208 = (v7678 * v7680)
  t209 = (v7705 - v7701)
  t210 = (v7686 - v7701)
  t211 = (v7721 * v7605)
  t212 = (v7713 + v7737)
  t213 = (v7729 - v7737)
  t214 = (v7749 * v7757)
  t215 = (v7759 + v7741)
  t216 = (v7775 * v7376)
  t217 = (v7799 * v7376)
  t218 = (v7821 - v7370)
  t219 = (v7837 * v7076)
  t220 = (v7845 + v7829)
  t221 = (v7857 | v6262)
  t222 = (v7866 - v7868)
  t223 = (v7859 | v6302)
  t224 = (0x2992a + (v7891 + v7893))
  t225 = concat(extract<63:8>(v7960), ((v7883 == 0) ? 0x1 : 0x0))
  t226 = zext<?>(v8029)
  t227 = zext<?>(v8034)
  t228 = (v8035 | v7757)
  t229 = (v8042 * v7870)
  t230 = (v8049 + v7868)
  t231 = (v8072 + v6536)
  t232 = (v8074 + v8086)
  t233 = (v8086 + v6994)
  t234 = (v8094 * v8110)
  t235 = (v8102 - v8112)
  t236 = (v8132 + v8124)
  t237 = (v8134 * v7076)
  t238 = (v8142 + v8116)
  t239 = (v8250 * v8252)
  t240 = (v8258 * v8252)
  t241 = (v8264 + v8260)
  t242 = (v8260 - v8274)
  t243 = (v8286 + v8278)
  t244 = (v8278 - v8296)
  t245 = (v8308 + v8300)
  t246 = (v8310 * v8110)
  t247 = (v8300 - v8318)
  t248 = (v8330 + v8322)
  t249 = (v8322 - v8340)
  t250 = (v8344 + v8352)
  t251 = (v8354 * v7076)
  t252 = (v8254 + v8209)
  t253 = (v8366 + v8274)
  t254 = (v8374 + v8296)
  t255 = (v8382 + v8318)
  t256 = (v8390 + v8340)
  t257 = (v8398 + v8362)
  t258 = (v8414 + v8406)
  t259 = (v8416 + v7895)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2050)
  t268 = extract<55:48>(v2050)
  t269 = extract<47:40>(v2050)
  t270 = extract<39:32>(v2050)
  t271 = extract<31:24>(v2050)
  t272 = extract<23:16>(v2050)
  t273 = extract<15:8>(v2050)
  t274 = extract<63:56>(v2054)
  t275 = extract<55:48>(v2054)
  t276 = extract<47:40>(v2054)
  t277 = extract<39:32>(v2054)
  t278 = extract<31:24>(v2054)
  t279 = extract<23:16>(v2054)
  t280 = extract<15:8>(v2054)
  t281 = extract<63:56>(v2058)
  t282 = extract<55:48>(v2058)
  t283 = extract<47:40>(v2058)
  t284 = extract<39:32>(v2058)
  t285 = extract<31:24>(v2058)
  t286 = extract<23:16>(v2058)
  t287 = extract<15:8>(v2058)
  t288 = extract<63:56>(v2056)
  t289 = extract<55:48>(v2056)
  t290 = extract<47:40>(v2056)
  t291 = extract<39:32>(v2056)
  t292 = extract<31:24>(v2056)
  t293 = extract<23:16>(v2056)
  t294 = extract<15:8>(v2056)
  t295 = extract<63:56>(v2051)
  t296 = extract<55:48>(v2051)
  t297 = extract<47:40>(v2051)
  t298 = extract<39:32>(v2051)
  t299 = extract<31:24>(v2051)
  t300 = extract<23:16>(v2051)
  t301 = extract<15:8>(v2051)
  t302 = extract<63:56>(v2053)
  t303 = extract<55:48>(v2053)
  t304 = extract<47:40>(v2053)
  t305 = extract<39:32>(v2053)
  t306 = extract<31:24>(v2053)
  t307 = extract<23:16>(v2053)
  t308 = extract<15:8>(v2053)
  t309 = extract<63:56>(v2055)
  t310 = extract<55:48>(v2055)
  t311 = extract<47:40>(v2055)
  t312 = extract<39:32>(v2055)
  t313 = extract<31:24>(v2055)
  t314 = extract<23:16>(v2055)
  t315 = extract<15:8>(v2055)
  t316 = extract<63:56>(v2057)
  t317 = extract<55:48>(v2057)
  t318 = extract<47:40>(v2057)
  t319 = extract<39:32>(v2057)
  t320 = extract<31:24>(v2057)
  t321 = extract<23:16>(v2057)
  t322 = extract<15:8>(v2057)
  t323 = extract<63:56>(v2403)
  t324 = extract<55:48>(v2403)
  t325 = extract<47:40>(v2403)
  t326 = extract<39:32>(v2403)
  t327 = extract<31:24>(v2403)
  t328 = extract<23:16>(v2403)
  t329 = extract<15:8>(v2403)
  t330 = extract<63:56>(v2059)
  t331 = extract<55:48>(v2059)
  t332 = extract<47:40>(v2059)
  t333 = extract<39:32>(v2059)
  t334 = extract<31:24>(v2059)
  t335 = extract<23:16>(v2059)
  t336 = extract<15:8>(v2059)
  t337 = extract<63:56>(v2049)
  t338 = extract<55:48>(v2049)
  t339 = extract<47:40>(v2049)
  t340 = extract<39:32>(v2049)
  t341 = extract<31:24>(v2049)
  t342 = extract<23:16>(v2049)
  t343 = extract<15:8>(v2049)
  t344 = extract<63:56>(v5035)
  t345 = extract<55:48>(v5035)
  t346 = extract<47:40>(v5035)
  t347 = extract<39:32>(v5035)
  t348 = extract<31:24>(v5035)
  t349 = extract<23:16>(v5035)
  t350 = extract<15:8>(v5035)
  t351 = extract<63:56>(v5366)
  t352 = extract<55:48>(v5366)
  t353 = extract<47:40>(v5366)
  t354 = extract<39:32>(v5366)
  t355 = extract<31:24>(v5366)
  t356 = extract<23:16>(v5366)
  t357 = extract<15:8>(v5366)
  t358 = extract<63:56>(v5392)
  t359 = extract<55:48>(v5392)
  t360 = extract<47:40>(v5392)
  t361 = extract<39:32>(v5392)
  t362 = extract<31:24>(v5392)
  t363 = extract<23:16>(v5392)
  t364 = extract<15:8>(v5392)
  t365 = extract<63:56>(v5405)
  t366 = extract<55:48>(v5405)
  t367 = extract<47:40>(v5405)
  t368 = extract<39:32>(v5405)
  t369 = extract<31:24>(v5405)
  t370 = extract<23:16>(v5405)
  t371 = extract<15:8>(v5405)
  t372 = extract<63:56>(v5431)
  t373 = extract<55:48>(v5431)
  t374 = extract<47:40>(v5431)
  t375 = extract<39:32>(v5431)
  t376 = extract<31:24>(v5431)
  t377 = extract<23:16>(v5431)
  t378 = extract<15:8>(v5431)
  t379 = extract<63:56>(v5444)
  t380 = extract<55:48>(v5444)
  t381 = extract<47:40>(v5444)
  t382 = extract<39:32>(v5444)
  t383 = extract<31:24>(v5444)
  t384 = extract<23:16>(v5444)
  t385 = extract<15:8>(v5444)
  t386 = extract<63:56>(v5457)
  t387 = extract<55:48>(v5457)
  t388 = extract<47:40>(v5457)
  t389 = extract<39:32>(v5457)
  t390 = extract<31:24>(v5457)
  t391 = extract<23:16>(v5457)
  t392 = extract<15:8>(v5457)
  t393 = extract<63:56>(v5470)
  t394 = extract<55:48>(v5470)
  t395 = extract<47:40>(v5470)
  t396 = extract<39:32>(v5470)
  t397 = extract<31:24>(v5470)
  t398 = extract<23:16>(v5470)
  t399 = extract<15:8>(v5470)
  t400 = (v5509 - v5516)
  t401 = (extract<31:0>(v5584) & extract<31:0>(v5311))
  t402 = extract<63:56>(v5629)
  t403 = extract<55:48>(v5629)
  t404 = extract<47:40>(v5629)
  t405 = extract<39:32>(v5629)
  t406 = extract<31:24>(v5628)
  t407 = extract<23:16>(v5628)
  t408 = extract<15:8>(v5628)
  t409 = extract<63:56>(v6262)
  t410 = extract<55:48>(v6262)
  t411 = extract<47:40>(v6262)
  t412 = extract<39:32>(v6262)
  t413 = extract<31:24>(v6262)
  t414 = extract<23:16>(v6262)
  t415 = extract<15:8>(v6262)
  t416 = extract<63:56>(v6302)
  t417 = extract<55:48>(v6302)
  t418 = extract<47:40>(v6302)
  t419 = extract<39:32>(v6302)
  t420 = extract<31:24>(v6302)
  t421 = extract<23:16>(v6302)
  t422 = extract<15:8>(v6302)
  t423 = extract<63:56>(v6438)
  t424 = extract<55:48>(v6438)
  t425 = extract<47:40>(v6438)
  t426 = extract<39:32>(v6438)
  t427 = extract<31:24>(v6438)
  t428 = extract<23:16>(v6438)
  t429 = extract<15:8>(v6438)
  t430 = (((v6367 == 1) ? 0x1 : 0x0) & 0x1)
  t431 = zext<?>(v6460)
  t432 = (extract<31:0>(v6458) & v6461)
  t433 = extract<63:56>(v6465)
  t434 = extract<55:48>(v6465)
  t435 = extract<47:40>(v6465)
  t436 = extract<39:32>(v6465)
  t437 = extract<31:24>(v6464)
  t438 = extract<23:16>(v6464)
  t439 = extract<15:8>(v6464)
  t440 = extract<63:56>(v6536)
  t441 = extract<55:48>(v6536)
  t442 = extract<47:40>(v6536)
  t443 = extract<39:32>(v6536)
  t444 = extract<31:24>(v6536)
  t445 = extract<23:16>(v6536)
  t446 = extract<15:8>(v6536)
  t447 = (v6890 - v6897)
  t448 = (((v6826 == 1) ? 0x1 : 0x0) & 0x1)
  t449 = zext<?>(v6971)
  t450 = (extract<31:0>(v6931) & v6972)
  t451 = extract<63:56>(v6994)
  t452 = extract<55:48>(v6994)
  t453 = extract<47:40>(v6994)
  t454 = extract<39:32>(v6994)
  t455 = extract<31:24>(v6994)
  t456 = extract<23:16>(v6994)
  t457 = extract<15:8>(v6994)
  t458 = extract<63:56>(v7078)
  t459 = extract<55:48>(v7078)
  t460 = extract<47:40>(v7078)
  t461 = extract<39:32>(v7078)
  t462 = extract<31:24>(v7078)
  t463 = extract<23:16>(v7078)
  t464 = extract<15:8>(v7078)
  t465 = extract<63:56>(v7234)
  t466 = extract<55:48>(v7234)
  t467 = extract<47:40>(v7234)
  t468 = extract<39:32>(v7234)
  t469 = extract<31:24>(v7234)
  t470 = extract<23:16>(v7234)
  t471 = extract<15:8>(v7234)
  t472 = extract<63:56>(v7387)
  t473 = extract<55:48>(v7387)
  t474 = extract<47:40>(v7387)
  t475 = extract<39:32>(v7387)
  t476 = extract<31:24>(v7387)
  t477 = extract<23:16>(v7387)
  t478 = extract<15:8>(v7387)
  t479 = extract<63:56>(v7420)
  t480 = extract<55:48>(v7420)
  t481 = extract<47:40>(v7420)
  t482 = extract<39:32>(v7420)
  t483 = extract<31:24>(v7420)
  t484 = extract<23:16>(v7420)
  t485 = extract<15:8>(v7420)
  t486 = extract<63:56>(v7455)
  t487 = extract<55:48>(v7455)
  t488 = extract<47:40>(v7455)
  t489 = extract<39:32>(v7455)
  t490 = extract<31:24>(v7455)
  t491 = extract<23:16>(v7455)
  t492 = extract<15:8>(v7455)
  t493 = (extract<31:0>(v7476) * 0xf934f66f)
  t494 = extract<63:56>(v7659)
  t495 = extract<55:48>(v7659)
  t496 = extract<47:40>(v7659)
  t497 = extract<39:32>(v7659)
  t498 = extract<31:24>(v7659)
  t499 = extract<23:16>(v7659)
  t500 = extract<15:8>(v7659)
  t501 = extract<63:56>(v7895)
  t502 = extract<55:48>(v7895)
  t503 = extract<47:40>(v7895)
  t504 = extract<39:32>(v7895)
  t505 = extract<31:24>(v7895)
  t506 = extract<23:16>(v7895)
  t507 = extract<15:8>(v7895)
  t508 = extract<63:56>(v7256)
  t509 = extract<55:48>(v7256)
  t510 = extract<47:40>(v7256)
  t511 = extract<39:32>(v7256)
  t512 = extract<31:24>(v7256)
  t513 = extract<23:16>(v7256)
  t514 = extract<15:8>(v7256)
  t515 = extract<63:56>(v7921)
  t516 = extract<55:48>(v7921)
  t517 = extract<47:40>(v7921)
  t518 = extract<39:32>(v7921)
  t519 = extract<31:24>(v7921)
  t520 = extract<23:16>(v7921)
  t521 = extract<15:8>(v7921)
  t522 = extract<63:56>(v7934)
  t523 = extract<55:48>(v7934)
  t524 = extract<47:40>(v7934)
  t525 = extract<39:32>(v7934)
  t526 = extract<31:24>(v7934)
  t527 = extract<23:16>(v7934)
  t528 = extract<15:8>(v7934)
  t529 = extract<63:56>(v7947)
  t530 = extract<55:48>(v7947)
  t531 = extract<47:40>(v7947)
  t532 = extract<39:32>(v7947)
  t533 = extract<31:24>(v7947)
  t534 = extract<23:16>(v7947)
  t535 = extract<15:8>(v7947)
  t536 = extract<63:56>(v7960)
  t537 = extract<55:48>(v7960)
  t538 = extract<47:40>(v7960)
  t539 = extract<39:32>(v7960)
  t540 = extract<31:24>(v7960)
  t541 = extract<23:16>(v7960)
  t542 = extract<15:8>(v7960)
  t543 = extract<63:56>(v7763)
  t544 = extract<55:48>(v7763)
  t545 = extract<47:40>(v7763)
  t546 = extract<39:32>(v7763)
  t547 = extract<31:24>(v7763)
  t548 = extract<23:16>(v7763)
  t549 = extract<15:8>(v7763)
  t550 = extract<63:56>(v7787)
  t551 = extract<55:48>(v7787)
  t552 = extract<47:40>(v7787)
  t553 = extract<39:32>(v7787)
  t554 = extract<31:24>(v7787)
  t555 = extract<23:16>(v7787)
  t556 = extract<15:8>(v7787)
  t557 = extract<63:56>(v7811)
  t558 = extract<55:48>(v7811)
  t559 = extract<47:40>(v7811)
  t560 = extract<39:32>(v7811)
  t561 = extract<31:24>(v7811)
  t562 = extract<23:16>(v7811)
  t563 = extract<15:8>(v7811)
  t564 = extract<63:56>(v7849)
  t565 = extract<55:48>(v7849)
  t566 = extract<47:40>(v7849)
  t567 = extract<39:32>(v7849)
  t568 = extract<31:24>(v7849)
  t569 = extract<23:16>(v7849)
  t570 = extract<15:8>(v7849)
  t571 = ((v7883 == 0) ? 0x1 : 0x0)
  t572 = zext<?>(v8028)
  t573 = (v8029 & 0x1)
  t574 = extract<63:56>(v8053)
  t575 = extract<55:48>(v8053)
  t576 = extract<47:40>(v8053)
  t577 = extract<39:32>(v8053)
  t578 = extract<31:24>(v8053)
  t579 = extract<23:16>(v8053)
  t580 = extract<15:8>(v8053)
  t581 = extract<63:56>(v8146)
  t582 = extract<55:48>(v8146)
  t583 = extract<47:40>(v8146)
  t584 = extract<39:32>(v8146)
  t585 = extract<31:24>(v8146)
  t586 = extract<23:16>(v8146)
  t587 = extract<15:8>(v8146)
  t588 = extract<7:0>(v8490)
  t589 = (0x2 * extract<7:0>(v8490))
  t590 = (0x3 * extract<7:0>(v8490))
  t591 = (0x4 * extract<7:0>(v8490))
  t592 = (0x5 * extract<7:0>(v8490))
  t593 = (0x6 * extract<7:0>(v8490))
  t594 = (0x7 * extract<7:0>(v8490))
  t595 = (0x8 * extract<7:0>(v8490))
  t596 = (0x9 * extract<7:0>(v8490))
  t597 = (0xa * extract<7:0>(v8490))
  t598 = (0xb * extract<7:0>(v8490))
  t599 = (0xc * extract<7:0>(v8490))
  t600 = (0xd * extract<7:0>(v8490))
  t601 = (0xe * extract<7:0>(v8490))
  t602 = (0xf * extract<7:0>(v8490))
  t603 = (0x10 * extract<7:0>(v8490))
  t604 = (0x11 * extract<7:0>(v8490))
  t605 = (0x12 * extract<7:0>(v8490))
  t606 = (0x13 * extract<7:0>(v8490))
  t607 = (0x14 * extract<7:0>(v8490))
  t608 = (0x15 * extract<7:0>(v8490))
  t609 = (0x16 * extract<7:0>(v8490))
  t610 = (0x17 * extract<7:0>(v8490))
  t611 = (0x18 * extract<7:0>(v8490))
  t612 = (0x19 * extract<7:0>(v8490))
  t613 = (0x1a * extract<7:0>(v8490))
  t614 = (0x1b * extract<7:0>(v8490))
  t615 = (0x1c * extract<7:0>(v8490))
  t616 = (0x1d * extract<7:0>(v8490))
  t617 = (0x1e * extract<7:0>(v8490))
  t618 = (0x1f * extract<7:0>(v8490))
  t619 = (0x20 * extract<7:0>(v8490))
  t620 = (0x21 * extract<7:0>(v8490))
  t621 = (0x22 * extract<7:0>(v8490))
  t622 = (0x23 * extract<7:0>(v8490))
  t623 = (0x24 * extract<7:0>(v8490))
  t624 = (0x25 * extract<7:0>(v8490))
  t625 = (0x26 * extract<7:0>(v8490))
  t626 = (0x27 * extract<7:0>(v8490))
  t627 = (0x28 * extract<7:0>(v8490))
  t628 = (0x29 * extract<7:0>(v8490))
  t629 = (0x2a * extract<7:0>(v8490))
  t630 = (0x2b * extract<7:0>(v8490))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428701bf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140dca520: mov rbp, rsp
    rbp = v2770;

    // 0x140dca52a: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140dca536: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140dca53e: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140dca598: imul rdi, rsi
    rdi = v2881;

    // 0x140dca5e8: imul rax, rsi
    rax = v2975;

    // 0x140dca5fe: mov rsi, rdx
    rsi = v3004;

    // 0x140dca625: imul rdx, rsi
    rdx = v3046;

    // 0x140dca63b: mov r9, r10
    r9 = v2805;

    // 0x140dca642: mov rcx, r10
    rcx = v2805;

    // 0x140dca656: mov rax, r14
    rax = v3117;

    // 0x140dca668: mov r11, r13
    r11 = v3144;

    // 0x140dca676: mov r8, rcx
    r8 = v3110;

    // 0x140dca679: add r11, r15
    r11 = v3168;

    // 0x140dca683: mov r12, r11
    r12 = v3174;

    // 0x140dca686: add r11, rax
    r11 = v3137;

    // 0x140dca6e9: mov r9, qword ptr [rbp - 0x38]
    r9 = v2805;

    // 0x140dca6fe: mov r13, r11
    r13 = v3251;

    // 0x140dca7b4: mov r12, rcx
    r12 = v3654;

    // 0x140dca7c4: mov rdi, r8
    rdi = v3172;

    // 0x140dca7ce: mov rsi, r15
    rsi = v3692;

    // 0x140dca7d5: mov r8, qword ptr [rbp - 0x18]
    r8 = v3128;

    // 0x140dca7e0: mov rcx, rax
    rcx = v3707;

    // 0x140dca7ee: mov r13, rdi
    r13 = v3690;

    // 0x140dca7f1: add rcx, r14
    rcx = v3720;

    // 0x140dca7f4: mov rbx, rcx
    rbx = v3726;

    // 0x140dca7f7: add rcx, rsi
    rcx = v3698;

    // 0x140dca807: add rsi, rsi
    rsi = v3746;

    // 0x140dca814: add rdi, rcx
    rdi = v3761;

    // 0x140dca817: mov r11, rdi
    r11 = v3763;

    // 0x140dca81a: sub rdi, rsi
    rdi = v3763;

    // 0x140dca845: imul r10, qword ptr [rbp - 0x20]
    r10 = v3682;

    // 0x140dca850: mov rsi, rcx
    rsi = v3736;

    // 0x140dca863: mov r9, rdx
    r9 = v3850;

    // 0x140dca8ae: mov r8, qword ptr [rbp - 0x38]
    r8 = v2805;

    // 0x140dca8b2: mov rdi, r8
    rdi = v4015;

    // 0x140dca8c3: mov rax, rdi
    rax = v4019;

    // 0x140dca8c9: mov rsi, rax
    rsi = v4030;

    // 0x140dca8d4: mov rax, r8
    rax = v4015;

    // 0x140dca8eb: mov rax, rcx
    rax = v4051;

    // 0x140dca8fa: mov rdi, r9
    rdi = v4008;

    // 0x140dca90a: imul rdi, qword ptr [rbp - 0x10]
    rdi = v4124;

    // 0x140dca91a: add rax, rsi
    rax = v4035;

    // 0x140dca949: mov r11, rax
    r11 = v4157;

    // 0x140dca950: mov r9, rax
    r9 = v4157;

    // 0x140dca998: mov r14, rax
    r14 = v4157;

    // 0x140dcaa11: imul rdx, qword ptr [rbp - 0x40]
    rdx = v4548;

    // 0x140dcaa24: mov r10, qword ptr [rbp - 0x50]
    r10 = v2807;

    // 0x140dcaa32: mov r14, qword ptr [rbp - 0x30]
    r14 = v2792;

    // 0x140dcaa39: mov rsi, rcx
    rsi = v4583;

    // 0x140dcaa55: imul rdi, rsi
    rdi = v4603;

    // 0x140dcaa6c: mov r8, rcx
    r8 = v4583;

    // 0x140dcaa7f: imul r9, rsi
    r9 = v4663;

    // 0x140dcaa96: mov r8, rcx
    r8 = v4583;

    // 0x140dcaaa9: imul r9, rsi
    r9 = v4712;

    // 0x140dcaac0: mov r8, rcx
    r8 = v4583;

    // 0x140dcaad3: imul r9, rsi
    r9 = v4761;

    // 0x140dcaaea: mov r8, rcx
    r8 = v4583;

    // 0x140dcaafd: imul r9, rsi
    r9 = v4810;

    // 0x140dcab18: mov r8, rcx
    r8 = v4583;

    // 0x140dcab2b: imul r9, rsi
    r9 = v4870;

    // 0x140dcab49: mov r8, rcx
    r8 = v4583;

    // 0x140dcab5c: imul r9, rsi
    r9 = v4930;

    // 0x140dcab8a: imul r8, rsi
    r8 = v4988;

    // 0x140dcab9b: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x140dcaba2: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140dcabb4: mov r8, rcx
    r8 = v5029;

    // 0x140dcabb7: mov r13, rcx
    r13 = v5029;

    // 0x140dcabba: xor r8, rsi
    r8 = t1;

    // 0x140dcabbd: imul r8, rsi
    r8 = t2;

    // 0x140dcabc1: mov rcx, r8
    rcx = v5044;

    // 0x140dcabc4: shr rcx, 0x3c
    rcx = t3;

    // 0x140dcabc8: mov r9, r8
    r9 = v5044;

    // 0x140dcabcb: shr r9, 0x20
    r9 = t4;

    // 0x140dcabcf: shr r9, cl
    r9 = t5;

    // 0x140dcabdc: mov rbx, r13
    rbx = v5035;

    // 0x140dcabdf: xor rbx, r10
    rbx = t6;

    // 0x140dcabe2: imul rbx, r10
    rbx = t7;

    // 0x140dcabe6: mov rcx, rbx
    rcx = v5084;

    // 0x140dcabe9: shr rcx, 0x3c
    rcx = t8;

    // 0x140dcabed: mov r14, rbx
    r14 = v5084;

    // 0x140dcabf0: shr r14, 0x20
    r14 = t9;

    // 0x140dcabf4: shr r14, cl
    r14 = t10;

    // 0x140dcabf7: xor r9, r8
    r9 = t11;

    // 0x140dcabfa: imul r9, rsi
    r9 = t12;

    // 0x140dcabfe: xor r14, rbx
    r14 = t13;

    // 0x140dcac01: imul r14, r10
    r14 = t14;

    // 0x140dcac05: xor r14, r9
    r14 = t15;

    // 0x140dcac12: add rsi, r14
    rsi = t16;

    // 0x140dcac1f: mov r10, r13
    r10 = v5035;

    // 0x140dcac22: xor r10, r8
    r10 = t17;

    // 0x140dcac25: imul r10, r8
    r10 = t18;

    // 0x140dcac29: mov rcx, r10
    rcx = v5163;

    // 0x140dcac2c: shr rcx, 0x3c
    rcx = t19;

    // 0x140dcac30: mov rbx, r10
    rbx = v5163;

    // 0x140dcac33: shr rbx, 0x20
    rbx = t20;

    // 0x140dcac37: shr rbx, cl
    rbx = t21;

    // 0x140dcac3a: xor rbx, r10
    rbx = t22;

    // 0x140dcac3d: imul rbx, r8
    rbx = t23;

    // 0x140dcac41: xor rbx, r9
    rbx = t24;

    // 0x140dcac4e: xor r8, rbx
    r8 = t25;

    // 0x140dcac5b: mov rbx, r13
    rbx = v5035;

    // 0x140dcac62: xor rbx, r10
    rbx = t26;

    // 0x140dcac65: imul rbx, r10
    rbx = t27;

    // 0x140dcac69: mov rcx, rbx
    rcx = v5241;

    // 0x140dcac6c: shr rcx, 0x3c
    rcx = t28;

    // 0x140dcac70: mov r14, rbx
    r14 = v5241;

    // 0x140dcac73: shr r14, 0x20
    r14 = t29;

    // 0x140dcac77: shr r14, cl
    r14 = t30;

    // 0x140dcac7a: xor r14, rbx
    r14 = t31;

    // 0x140dcac7d: imul r14, r10
    r14 = t32;

    // 0x140dcac81: xor r14, r9
    r14 = t33;

    // 0x140dcac8e: xor rcx, r14
    rcx = t34;

    // 0x140dcac94: or rcx, r8
    rcx = t35;

    // 0x140dcac97: sete r14b
    r14 = t36;

    // 0x140dcaca5: mov rbx, r13
    rbx = v5035;

    // 0x140dcaca8: xor rbx, r8
    rbx = t37;

    // 0x140dcacab: imul rbx, r8
    rbx = t38;

    // 0x140dcacaf: mov rcx, rbx
    rcx = v5324;

    // 0x140dcacb2: shr rcx, 0x3c
    rcx = t39;

    // 0x140dcacb6: mov r13, rbx
    r13 = v5324;

    // 0x140dcacb9: shr r13, 0x20
    r13 = t40;

    // 0x140dcacbd: shr r13, cl
    r13 = t41;

    // 0x140dcacc0: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x140dcaccb: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x140dcace3: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x140dcacec: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x140dcacf8: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140dcad07: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x140dcad16: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x140dcad25: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x140dcad31: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140dcad4a: mov r10, qword ptr [rbp - 0x28]
    r10 = v3074;

    // 0x140dcad52: xor r13, rbx
    r13 = t42;

    // 0x140dcad55: imul r13, r8
    r13 = t43;

    // 0x140dcad59: xor r13, r9
    r13 = t44;

    // 0x140dcadb8: sete dl
    rdx = t45;

    // 0x140dcadbb: mov r8, rdx
    r8 = v5582;

    // 0x140dcadc8: mov rdi, rcx
    rdi = v5580;

    // 0x140dcadcb: mov r10, rcx
    r10 = v5580;

    // 0x140dcadce: xor rdi, rax
    rdi = v5586;

    // 0x140dcadd5: mov rcx, rdi
    rcx = v5599;

    // 0x140dcaddc: mov rdx, rdi
    rdx = v5599;

    // 0x140dcade6: and r8d, r14d
    r8 = t46;

    // 0x140dcade9: mov r9, r8
    r9 = v5629;

    // 0x140dcae01: mov r8, r10
    r8 = v5590;

    // 0x140dcae04: xor r8, rdi
    r8 = v5660;

    // 0x140dcae0b: mov rcx, r8
    rcx = v5671;

    // 0x140dcae12: mov rax, r8
    rax = v5671;

    // 0x140dcae19: shr rax, cl
    rax = v5686;

    // 0x140dcae33: mov r11, rcx
    r11 = v5720;

    // 0x140dcae47: mov rdi, r10
    rdi = v5590;

    // 0x140dcae4a: xor rdi, rdx
    rdi = v5740;

    // 0x140dcae51: mov rcx, rdi
    rcx = v5751;

    // 0x140dcae58: mov r8, rdi
    r8 = v5751;

    // 0x140dcae80: imul rsi, r9
    rsi = t47;

    // 0x140dcae84: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2849;

    // 0x140dcae8a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2807;

    // 0x140dcae9b: sub rdx, rsi
    rdx = t48;

    // 0x140dcaea5: imul rdx, rcx
    rdx = v5837;

    // 0x140dcaea9: mov rcx, r11
    rcx = v5727;

    // 0x140dcaebf: mov r8, r10
    r8 = v5590;

    // 0x140dcaec9: xor r8, rdi
    r8 = v5880;

    // 0x140dcaed0: mov rcx, r8
    rcx = v5902;

    // 0x140dcaed7: mov r9, r8
    r9 = v5902;

    // 0x140dcaf04: mov r9, rcx
    r9 = v5976;

    // 0x140dcaf11: mov r8, r10
    r8 = v5590;

    // 0x140dcaf14: xor r8, rdi
    r8 = v5980;

    // 0x140dcaf1b: mov rcx, r8
    rcx = v5991;

    // 0x140dcaf22: mov r10, r8
    r10 = v5991;

    // 0x140dcaf47: add rdx, rsi
    rdx = t49;

    // 0x140dcaf4a: mov rcx, r10
    rcx = v6051;

    // 0x140dcaf4d: sub rcx, rdx
    rcx = t50;

    // 0x140dcaf5a: add rax, rcx
    rax = t51;

    // 0x140dcaf61: add rax, rdx
    rax = v6069;

    // 0x140dcaf6e: mov r10, qword ptr [rbp - 0x70]
    r10 = v5035;

    // 0x140dcaf72: mov rdi, r10
    rdi = v6111;

    // 0x140dcaf75: xor rdi, rsi
    rdi = t52;

    // 0x140dcaf78: imul rdi, rsi
    rdi = t53;

    // 0x140dcaf7c: mov rcx, rdi
    rcx = v6122;

    // 0x140dcaf7f: shr rcx, 0x3c
    rcx = t54;

    // 0x140dcaf83: mov rdx, rdi
    rdx = v6122;

    // 0x140dcaf86: shr rdx, 0x20
    rdx = t55;

    // 0x140dcaf8a: shr rdx, cl
    rdx = t56;

    // 0x140dcaf8d: xor rdx, rdi
    rdx = t57;

    // 0x140dcaf9a: mov r9, r10
    r9 = v6111;

    // 0x140dcaf9d: xor r9, r8
    r9 = t58;

    // 0x140dcafa0: imul r9, r8
    r9 = t59;

    // 0x140dcafa4: mov rcx, r9
    rcx = v6169;

    // 0x140dcafa7: shr rcx, 0x3c
    rcx = t60;

    // 0x140dcafab: mov rdi, r9
    rdi = v6169;

    // 0x140dcafae: shr rdi, 0x20
    rdi = t61;

    // 0x140dcafb2: shr rdi, cl
    rdi = t62;

    // 0x140dcafb5: imul rdx, rsi
    rdx = t63;

    // 0x140dcafb9: xor rdi, r9
    rdi = t64;

    // 0x140dcafbc: imul rdi, r8
    rdi = t65;

    // 0x140dcafc0: xor rdi, rdx
    rdi = t66;

    // 0x140dcafcd: mov r8, r10
    r8 = v6111;

    // 0x140dcafd0: xor r8, rsi
    r8 = t67;

    // 0x140dcafd3: imul r8, rsi
    r8 = t68;

    // 0x140dcafd7: mov rcx, r8
    rcx = v6231;

    // 0x140dcafda: shr rcx, 0x3c
    rcx = t69;

    // 0x140dcafde: mov r9, r8
    r9 = v6231;

    // 0x140dcafe1: shr r9, 0x20
    r9 = t70;

    // 0x140dcafe5: shr r9, cl
    r9 = t71;

    // 0x140dcaff2: xor rcx, rdi
    rcx = t72;

    // 0x140dcaff5: mov rdi, rcx
    rdi = v6262;

    // 0x140dcafff: xor r9, r8
    r9 = t73;

    // 0x140dcb002: imul r9, rsi
    r9 = t74;

    // 0x140dcb006: xor r9, rdx
    r9 = t75;

    // 0x140dcb013: xor r8, r9
    r8 = t76;

    // 0x140dcb020: mov r11, qword ptr [rbp - 0x10]
    r11 = v2924;

    // 0x140dcb031: sub rsi, rax
    rsi = t77;

    // 0x140dcb03b: imul rsi, rcx
    rsi = v6333;

    // 0x140dcb03f: mov r14, rsi
    r14 = v6354;

    // 0x140dcb042: mov rcx, rdi
    rcx = v6269;

    // 0x140dcb045: or rcx, r8
    rcx = t78;

    // 0x140dcb048: sete bl
    rbx = t79;

    // 0x140dcb055: mov r8, r10
    r8 = v6111;

    // 0x140dcb058: xor r8, rdi
    r8 = t80;

    // 0x140dcb05b: imul r8, rdi
    r8 = t81;

    // 0x140dcb05f: mov rcx, r8
    rcx = v6382;

    // 0x140dcb062: shr rcx, 0x3c
    rcx = t82;

    // 0x140dcb066: mov r9, r8
    r9 = v6382;

    // 0x140dcb069: shr r9, 0x20
    r9 = t83;

    // 0x140dcb06d: shr r9, cl
    r9 = t84;

    // 0x140dcb070: and bl, r11b
    rbx = t85;

    // 0x140dcb073: xor r9, r8
    r9 = t86;

    // 0x140dcb076: imul r9, rdi
    r9 = t87;

    // 0x140dcb07a: xor r9, rdx
    r9 = t88;

    // 0x140dcb087: xor rcx, r9
    rcx = t89;

    // 0x140dcb096: sete dil
    rdi = t90;

    // 0x140dcb09a: movzx ecx, bl
    rcx = t91;

    // 0x140dcb09d: and edi, ecx
    rdi = t92;

    // 0x140dcb09f: mov rsi, rdi
    rsi = v6465;

    // 0x140dcb0b0: mov r8, r10
    r8 = v6111;

    // 0x140dcb0b3: xor r8, rdi
    r8 = t93;

    // 0x140dcb0b6: imul r8, rdi
    r8 = t94;

    // 0x140dcb0ba: mov rcx, r8
    rcx = v6496;

    // 0x140dcb0bd: shr rcx, 0x3c
    rcx = t95;

    // 0x140dcb0c1: mov r9, r8
    r9 = v6496;

    // 0x140dcb0c4: shr r9, 0x20
    r9 = t96;

    // 0x140dcb0c8: shr r9, cl
    r9 = t97;

    // 0x140dcb0cb: xor r9, r8
    r9 = t98;

    // 0x140dcb0ce: imul r9, rdi
    r9 = t99;

    // 0x140dcb0d2: xor r9, rdx
    r9 = t100;

    // 0x140dcb0dc: mov rcx, r9
    rcx = v6536;

    // 0x140dcb0df: sub rcx, rax
    rcx = t101;

    // 0x140dcb0e2: sub rcx, r14
    rcx = t102;

    // 0x140dcb0ef: add r13, rcx
    r13 = t103;

    // 0x140dcb0fc: mov r8, r10
    r8 = v6111;

    // 0x140dcb0ff: xor r8, rdi
    r8 = t104;

    // 0x140dcb102: imul r8, rdi
    r8 = t105;

    // 0x140dcb106: mov rcx, r8
    rcx = v6593;

    // 0x140dcb109: shr rcx, 0x3c
    rcx = t106;

    // 0x140dcb10d: mov rdx, r8
    rdx = v6593;

    // 0x140dcb110: shr rdx, 0x20
    rdx = t107;

    // 0x140dcb114: shr rdx, cl
    rdx = t108;

    // 0x140dcb117: xor rdx, r8
    rdx = t109;

    // 0x140dcb124: mov rbx, r10
    rbx = v6111;

    // 0x140dcb127: xor rbx, r8
    rbx = t110;

    // 0x140dcb12a: imul rbx, r8
    rbx = t111;

    // 0x140dcb12e: mov rcx, rbx
    rcx = v6640;

    // 0x140dcb131: shr rcx, 0x3c
    rcx = t112;

    // 0x140dcb135: mov r11, rbx
    r11 = v6640;

    // 0x140dcb138: shr r11, 0x20
    r11 = t113;

    // 0x140dcb13c: shr r11, cl
    r11 = t114;

    // 0x140dcb13f: imul rdx, rdi
    rdx = t115;

    // 0x140dcb143: xor r11, rbx
    r11 = t116;

    // 0x140dcb146: imul r11, r8
    r11 = t117;

    // 0x140dcb14a: xor rdx, r11
    rdx = t118;

    // 0x140dcb157: mov r8, r10
    r8 = v6111;

    // 0x140dcb15a: xor r8, rdi
    r8 = t119;

    // 0x140dcb15d: imul r8, rdi
    r8 = t120;

    // 0x140dcb161: mov rcx, r8
    rcx = v6702;

    // 0x140dcb164: shr rcx, 0x3c
    rcx = t121;

    // 0x140dcb168: mov rbx, r8
    rbx = v6702;

    // 0x140dcb16b: shr rbx, 0x20
    rbx = t122;

    // 0x140dcb16f: shr rbx, cl
    rbx = t123;

    // 0x140dcb17c: xor rcx, rdx
    rcx = t124;

    // 0x140dcb17f: xor rbx, r8
    rbx = t125;

    // 0x140dcb182: imul rbx, rdi
    rbx = t126;

    // 0x140dcb186: xor rbx, r11
    rbx = t127;

    // 0x140dcb193: xor rdx, rbx
    rdx = t128;

    // 0x140dcb196: imul r13, rsi
    r13 = t129;

    // 0x140dcb19a: mov rdi, r12
    rdi = v5826;

    // 0x140dcb19f: mov r8, qword ptr [rbp - 0x40]
    r8 = v3004;

    // 0x140dcb1a6: lea rsi, [r14 + r13]
    rsi = t130;

    // 0x140dcb1aa: add rsi, rax
    rsi = t131;

    // 0x140dcb1b7: sub r15, rsi
    r15 = t132;

    // 0x140dcb1c2: imul r15, r9
    r15 = v6796;

    // 0x140dcb1c6: or rdx, rcx
    rdx = t133;

    // 0x140dcb1c9: sete bl
    rbx = t134;

    // 0x140dcb1cc: and bl, r8b
    rbx = t135;

    // 0x140dcb1d9: mov r9, r10
    r9 = v6111;

    // 0x140dcb1dc: mov r12, r10
    r12 = v6111;

    // 0x140dcb1df: xor r9, rdx
    r9 = t136;

    // 0x140dcb1e2: imul r9, rdx
    r9 = t137;

    // 0x140dcb1e6: mov rcx, r9
    rcx = v6850;

    // 0x140dcb1e9: shr rcx, 0x3c
    rcx = t138;

    // 0x140dcb1ed: mov r8, r9
    r8 = v6850;

    // 0x140dcb1f0: shr r8, 0x20
    r8 = t139;

    // 0x140dcb1f4: shr r8, cl
    r8 = t140;

    // 0x140dcb1f7: xor r8, r9
    r8 = t141;

    // 0x140dcb1fa: imul r8, rdx
    r8 = t142;

    // 0x140dcb1fe: xor r8, r11
    r8 = t143;

    // 0x140dcb21b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4830;

    // 0x140dcb22a: sete r9b
    r9 = t144;

    // 0x140dcb238: xor r12, r8
    r12 = t145;

    // 0x140dcb23b: imul r12, r8
    r12 = t146;

    // 0x140dcb23f: mov rcx, r12
    rcx = v6942;

    // 0x140dcb242: shr rcx, 0x3c
    rcx = t147;

    // 0x140dcb246: mov rdx, r12
    rdx = v6942;

    // 0x140dcb249: shr rdx, 0x20
    rdx = t148;

    // 0x140dcb24d: shr rdx, cl
    rdx = t149;

    // 0x140dcb250: movzx ecx, bl
    rcx = t150;

    // 0x140dcb253: and r9d, ecx
    r9 = t151;

    // 0x140dcb256: xor rdx, r12
    rdx = t152;

    // 0x140dcb259: imul rdx, r8
    rdx = t153;

    // 0x140dcb25d: xor rdx, r11
    rdx = t154;

    // 0x140dcb267: mov rcx, rdx
    rcx = v6994;

    // 0x140dcb26a: sub rcx, rax
    rcx = t155;

    // 0x140dcb26d: sub rcx, r14
    rcx = t156;

    // 0x140dcb270: sub rcx, r13
    rcx = t157;

    // 0x140dcb273: sub rcx, r15
    rcx = t158;

    // 0x140dcb280: add rax, rcx
    rax = t159;

    // 0x140dcb283: add rsi, qword ptr [rbp - 0xa8]
    rsi = t160;

    // 0x140dcb28a: add rsi, r15
    rsi = t161;

    // 0x140dcb28d: imul rax, r9
    rax = t162;

    // 0x140dcb291: mov r14, r9
    r14 = v6976;

    // 0x140dcb294: add rsi, rax
    rsi = t163;

    // 0x140dcb29b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5457;

    // 0x140dcb29f: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5366;

    // 0x140dcb2a6: sub r8, rcx
    r8 = t164;

    // 0x140dcb2a9: mov rax, qword ptr [rbp - 0x28]
    rax = v5845;

    // 0x140dcb2ad: or rax, qword ptr [rbp - 0x78]
    rax = v7109;

    // 0x140dcb2b5: or rax, qword ptr [rbp - 0x30]
    rax = t165;

    // 0x140dcb2b9: imul rax, r8
    rax = t166;

    // 0x140dcb2bd: mov r10, qword ptr [rbp - 0x90]
    r10 = v5431;

    // 0x140dcb2c4: sub r10, rcx
    r10 = t167;

    // 0x140dcb2c7: sub r10, rax
    r10 = t168;

    // 0x140dcb2ca: sub r8, rax
    r8 = t169;

    // 0x140dcb2cd: add rax, rcx
    rax = t170;

    // 0x140dcb2d0: mov rsi, r10
    rsi = v7150;

    // 0x140dcb2d3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6341;

    // 0x140dcb2d7: imul rsi, rcx
    rsi = v7174;

    // 0x140dcb2db: add rax, rsi
    rax = t171;

    // 0x140dcb2de: sub r8, rsi
    r8 = t172;

    // 0x140dcb2e1: mov rdx, r8
    rdx = v7190;

    // 0x140dcb2e4: sub r10, rsi
    r10 = t173;

    // 0x140dcb2e7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6465;

    // 0x140dcb2eb: imul rdx, rsi
    rdx = t174;

    // 0x140dcb2ef: add rax, rdx
    rax = t175;

    // 0x140dcb2f2: sub r10, rdx
    r10 = t176;

    // 0x140dcb2f5: mov r8, r9
    r8 = v6976;

    // 0x140dcb2f8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6804;

    // 0x140dcb2fc: or r8, rdx
    r8 = t177;

    // 0x140dcb303: imul r10, r8
    r10 = t178;

    // 0x140dcb307: add r10, rax
    r10 = t179;

    // 0x140dcb30a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5958;

    // 0x140dcb318: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5379;

    // 0x140dcb31f: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6918;

    // 0x140dcb326: sub r15, r12
    r15 = v7273;

    // 0x140dcb329: mov rax, rcx
    rax = v7176;

    // 0x140dcb32f: or rax, rsi
    rax = t180;

    // 0x140dcb336: mov sil, byte ptr [rbp - 0x48]
    rsi = t181;

    // 0x140dcb34e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4890;

    // 0x140dcb363: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4950;

    // 0x140dcb37c: or rax, r13
    rax = v7294;

    // 0x140dcb37f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5035;

    // 0x140dcb383: mov rbx, rsi
    rbx = v7358;

    // 0x140dcb386: sub rbx, qword ptr [rbp - 0x88]
    rbx = v7360;

    // 0x140dcb38d: imul rbx, rax
    rbx = t182;

    // 0x140dcb391: mov rdx, rax
    rdx = v7351;

    // 0x140dcb394: or rdx, r9
    rdx = t183;

    // 0x140dcb397: imul r15, rdx
    r15 = t184;

    // 0x140dcb39b: add r15, r12
    r15 = v7383;

    // 0x140dcb3a2: mov rax, qword ptr [rbp - 0x68]
    rax = v5392;

    // 0x140dcb3a6: sub rax, rcx
    rax = v7406;

    // 0x140dcb3a9: imul rax, rdx
    rax = t185;

    // 0x140dcb3ad: add rax, rcx
    rax = v7416;

    // 0x140dcb3b4: mov rax, qword ptr [rbp - 0x18]
    rax = v5405;

    // 0x140dcb3b8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5590;

    // 0x140dcb3bf: sub rax, rcx
    rax = v7439;

    // 0x140dcb3c2: imul rax, rdx
    rax = t186;

    // 0x140dcb3c6: add rax, rcx
    rax = v7451;

    // 0x140dcb3d7: mov rax, rsi
    rax = v7358;

    // 0x140dcb3da: imul r15, rsi
    r15 = t187;

    // 0x140dcb3de: imul r8d, eax, 0xf934f66f
    r8 = t188;

    // 0x140dcb3e5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3678;

    // 0x140dcb3ec: mov r12, qword ptr [rbp - 0x38]
    r12 = v2805;

    // 0x140dcb3f3: mov rax, r12
    rax = v7491;

    // 0x140dcb3f6: imul rax, qword ptr [rbp - 0x30]
    rax = t189;

    // 0x140dcb3fb: sub r8, rsi
    r8 = t190;

    // 0x140dcb3fe: sub r8, rax
    r8 = t191;

    // 0x140dcb401: imul r8, qword ptr [rbp - 0x28]
    r8 = v7513;

    // 0x140dcb406: add r8, rax
    r8 = t192;

    // 0x140dcb409: add rsi, r8
    rsi = t193;

    // 0x140dcb40c: mov rax, qword ptr [rbp - 0x160]
    rax = v4105;

    // 0x140dcb413: sub rax, r8
    rax = t194;

    // 0x140dcb416: sub r12, r8
    r12 = t195;

    // 0x140dcb419: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4521;

    // 0x140dcb420: sub rcx, r8
    rcx = t196;

    // 0x140dcb423: mov r8, rax
    r8 = v7543;

    // 0x140dcb426: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6341;

    // 0x140dcb42a: imul r8, rdi
    r8 = v7569;

    // 0x140dcb42e: add rsi, r8
    rsi = t197;

    // 0x140dcb431: sub r12, r8
    r12 = t198;

    // 0x140dcb434: mov rax, rcx
    rax = v7561;

    // 0x140dcb437: sub rax, r8
    rax = t199;

    // 0x140dcb43a: mov r8, r12
    r8 = v7585;

    // 0x140dcb43d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6465;

    // 0x140dcb441: imul r8, rcx
    r8 = t200;

    // 0x140dcb445: add rsi, r8
    rsi = t201;

    // 0x140dcb448: sub rax, r8
    rax = t202;

    // 0x140dcb44b: sub r12, r8
    r12 = t203;

    // 0x140dcb44e: imul rax, qword ptr [rbp - 0x10]
    rax = v7619;

    // 0x140dcb453: add rsi, rax
    rsi = t204;

    // 0x140dcb456: sub r12, rax
    r12 = t205;

    // 0x140dcb459: imul r12, r9
    r12 = t206;

    // 0x140dcb45d: add r12, rsi
    r12 = t207;

    // 0x140dcb46e: mov r12, qword ptr [rbp - 0x90]
    r12 = v5431;

    // 0x140dcb475: imul r8, r12
    r8 = t208;

    // 0x140dcb479: sub r12, r11
    r12 = v7680;

    // 0x140dcb47c: or r13, rdi
    r13 = v7571;

    // 0x140dcb47f: imul r13, r12
    r13 = v7686;

    // 0x140dcb483: sub r8, r11
    r8 = v7682;

    // 0x140dcb486: add r11, r13
    r11 = v7701;

    // 0x140dcb489: sub r8, r13
    r8 = t209;

    // 0x140dcb48c: sub r12, r13
    r12 = t210;

    // 0x140dcb48f: imul r8, rcx
    r8 = t211;

    // 0x140dcb493: add r11, r8
    r11 = t212;

    // 0x140dcb496: sub r12, r8
    r12 = t213;

    // 0x140dcb499: mov r9, qword ptr [rbp - 0x58]
    r9 = v7234;

    // 0x140dcb49d: imul r12, r9
    r12 = t214;

    // 0x140dcb4a1: add r12, r11
    r12 = t215;

    // 0x140dcb4a4: mov r13, qword ptr [rbp - 0x138]
    r13 = v5444;

    // 0x140dcb4ab: mov rax, qword ptr [rbp - 0x128]
    rax = v5550;

    // 0x140dcb4b2: sub r13, rax
    r13 = v7771;

    // 0x140dcb4b5: imul r13, rdx
    r13 = t216;

    // 0x140dcb4b9: add r13, rax
    r13 = v7783;

    // 0x140dcb4bc: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5457;

    // 0x140dcb4c0: mov rax, qword ptr [rbp - 0x130]
    rax = v5535;

    // 0x140dcb4c7: sub rsi, rax
    rsi = v7795;

    // 0x140dcb4ca: imul rsi, rdx
    rsi = t217;

    // 0x140dcb4ce: add rsi, rax
    rsi = v7807;

    // 0x140dcb4d1: mov rax, qword ptr [rbp - 0x88]
    rax = v5565;

    // 0x140dcb4d8: sub r15, rax
    r15 = v7478;

    // 0x140dcb4db: add rax, rbx
    rax = v7370;

    // 0x140dcb4de: sub r15, rbx
    r15 = t218;

    // 0x140dcb4e1: imul r15, r14
    r15 = t219;

    // 0x140dcb4e5: add r15, rax
    r15 = t220;

    // 0x140dcb4e8: mov rax, qword ptr [rbp - 0xe0]
    rax = v6438;

    // 0x140dcb4ef: or rax, qword ptr [rbp - 0xf8]
    rax = t221;

    // 0x140dcb4f6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5379;

    // 0x140dcb4fd: mov r8, qword ptr [rbp - 0x140]
    r8 = v5470;

    // 0x140dcb504: sub rdx, r8
    rdx = t222;

    // 0x140dcb507: or rax, qword ptr [rbp - 0x100]
    rax = t223;

    // 0x140dcb518: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5008;

    // 0x140dcb52d: mov rax, qword ptr [rbp - 0x40]
    rax = v7078;

    // 0x140dcb531: lea rax, [rcx + rax + 0x2992a]
    rax = t224;

    // 0x140dcb539: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x140dcb547: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7387;

    // 0x140dcb54f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7420;

    // 0x140dcb557: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7455;

    // 0x140dcb562: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7659;

    // 0x140dcb589: mov r12, rdi
    r12 = v7897;

    // 0x140dcb58c: setne cl
    rcx = t225;

    // 0x140dcb58f: or cl, byte ptr [rbp - 1]
    rcx = t225;

    // 0x140dcb592: movzx ecx, cl
    rcx = t226;

    // 0x140dcb595: mov r15, qword ptr [rbp - 0x20]
    r15 = v6341;

    // 0x140dcb599: and ecx, r15d
    rcx = t227;

    // 0x140dcb59c: or rcx, r9
    rcx = t228;

    // 0x140dcb59f: imul rcx, rdx
    rcx = t229;

    // 0x140dcb5a3: add rcx, r8
    rcx = t230;

    // 0x140dcb5b7: add rcx, qword ptr [rbp - 0xe8]
    rcx = t231;

    // 0x140dcb5be: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5353;

    // 0x140dcb5c5: mov rsi, rdi
    rsi = v8082;

    // 0x140dcb5c8: sub rsi, rbx
    rsi = v8084;

    // 0x140dcb5cb: add rcx, rsi
    rcx = t232;

    // 0x140dcb5ce: add rsi, qword ptr [rbp - 0xb8]
    rsi = t233;

    // 0x140dcb5d5: mov r10, qword ptr [rbp - 0x60]
    r10 = v6465;

    // 0x140dcb5d9: imul rcx, r10
    rcx = t234;

    // 0x140dcb5dd: add rbx, rcx
    rbx = v8112;

    // 0x140dcb5e0: sub rsi, rcx
    rsi = t235;

    // 0x140dcb5ed: add rcx, rsi
    rcx = t236;

    // 0x140dcb5f0: imul rcx, r14
    rcx = t237;

    // 0x140dcb5f4: add rcx, rbx
    rcx = t238;

    // 0x140dcb638: mov r9, qword ptr [rbp - 0x148]
    r9 = v5418;

    // 0x140dcb63f: mov rsi, rdi
    rsi = v8082;

    // 0x140dcb652: add rdx, rcx
    rdx = v8223;

    // 0x140dcb667: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5629;

    // 0x140dcb66b: imul rcx, rsi
    rcx = t239;

    // 0x140dcb679: imul rdx, rsi
    rdx = t240;

    // 0x140dcb687: add rsi, rdx
    rsi = t241;

    // 0x140dcb68a: imul rsi, qword ptr [rbp - 0x28]
    rsi = v8266;

    // 0x140dcb68f: sub rdx, rsi
    rdx = t242;

    // 0x140dcb69c: add rdi, rdx
    rdi = t243;

    // 0x140dcb69f: imul rdi, r15
    rdi = v8288;

    // 0x140dcb6a3: sub rdx, rdi
    rdx = t244;

    // 0x140dcb6b0: add r8, rdx
    r8 = t245;

    // 0x140dcb6b3: imul r8, r10
    r8 = t246;

    // 0x140dcb6b7: sub rdx, r8
    rdx = t247;

    // 0x140dcb6c4: add r10, rdx
    r10 = t248;

    // 0x140dcb6c7: imul r10, qword ptr [rbp - 0x10]
    r10 = v8332;

    // 0x140dcb6cc: sub rdx, r10
    rdx = t249;

    // 0x140dcb6d9: add rdx, r11
    rdx = t250;

    // 0x140dcb6dc: imul rdx, r14
    rdx = t251;

    // 0x140dcb6e0: add rcx, r9
    rcx = t252;

    // 0x140dcb6e3: add rcx, rsi
    rcx = t253;

    // 0x140dcb6e6: add rcx, rdi
    rcx = t254;

    // 0x140dcb6e9: add rcx, r8
    rcx = t255;

    // 0x140dcb6ec: add rcx, r10
    rcx = t256;

    // 0x140dcb6ef: add rcx, rdx
    rcx = t257;

    // 0x140dcb6fc: add rdx, rcx
    rdx = t258;

    // 0x140dcb6ff: add rdx, rax
    rdx = t259;

    // 0x140dcb709: pop rbp
    rbp = v2057;

    // 0x14041fe5e: mov rsp, r12
    rsp = v8017;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7256;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7921;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7934;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7947;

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
    rax = v7960;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7763;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7787;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7811;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7849;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8053;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041fe6e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t260;
    *(uint8_t*)0x7fff001fee4e = t261;
    *(uint8_t*)0x7fff001fee4d = t262;
    *(uint8_t*)0x7fff001fee4c = t263;
    *(uint8_t*)0x7fff001fee4b = t264;
    *(uint8_t*)0x7fff001fee4a = t265;
    *(uint8_t*)0x7fff001fee49 = t266;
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
    *(uint8_t*)0x7fff001fee77 = t267;
    *(uint8_t*)0x7fff001fee76 = t268;
    *(uint8_t*)0x7fff001fee75 = t269;
    *(uint8_t*)0x7fff001fee74 = t270;
    *(uint8_t*)0x7fff001fee73 = t271;
    *(uint8_t*)0x7fff001fee72 = t272;
    *(uint8_t*)0x7fff001fee71 = t273;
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
    *(uint8_t*)0x7fff001fee97 = t274;
    *(uint8_t*)0x7fff001fee96 = t275;
    *(uint8_t*)0x7fff001fee95 = t276;
    *(uint8_t*)0x7fff001fee94 = t277;
    *(uint8_t*)0x7fff001fee93 = t278;
    *(uint8_t*)0x7fff001fee92 = t279;
    *(uint8_t*)0x7fff001fee91 = t280;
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
    *(uint8_t*)0x7fff001feecf = t281;
    *(uint8_t*)0x7fff001feece = t282;
    *(uint8_t*)0x7fff001feecd = t283;
    *(uint8_t*)0x7fff001feecc = t284;
    *(uint8_t*)0x7fff001feecb = t285;
    *(uint8_t*)0x7fff001feeca = t286;
    *(uint8_t*)0x7fff001feec9 = t287;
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
    *(uint8_t*)0x7fff001fee27 = t288;
    *(uint8_t*)0x7fff001fee26 = t289;
    *(uint8_t*)0x7fff001fee25 = t290;
    *(uint8_t*)0x7fff001fee24 = t291;
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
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
    *(uint8_t*)0x7fff001fef2f = t295;
    *(uint8_t*)0x7fff001fef2e = t296;
    *(uint8_t*)0x7fff001fef2d = t297;
    *(uint8_t*)0x7fff001fef2c = t298;
    *(uint8_t*)0x7fff001fef2b = t299;
    *(uint8_t*)0x7fff001fef2a = t300;
    *(uint8_t*)0x7fff001fef29 = t301;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t302;
    *(uint8_t*)0x7fff001fef3e = t303;
    *(uint8_t*)0x7fff001fef3d = t304;
    *(uint8_t*)0x7fff001fef3c = t305;
    *(uint8_t*)0x7fff001fef3b = t306;
    *(uint8_t*)0x7fff001fef3a = t307;
    *(uint8_t*)0x7fff001fef39 = t308;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t309;
    *(uint8_t*)0x7fff001fef46 = t310;
    *(uint8_t*)0x7fff001fef45 = t311;
    *(uint8_t*)0x7fff001fef44 = t312;
    *(uint8_t*)0x7fff001fef43 = t313;
    *(uint8_t*)0x7fff001fef42 = t314;
    *(uint8_t*)0x7fff001fef41 = t315;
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
    *(uint8_t*)0x7fff001fef67 = t316;
    *(uint8_t*)0x7fff001fef66 = t317;
    *(uint8_t*)0x7fff001fef65 = t318;
    *(uint8_t*)0x7fff001fef64 = t319;
    *(uint8_t*)0x7fff001fef63 = t320;
    *(uint8_t*)0x7fff001fef62 = t321;
    *(uint8_t*)0x7fff001fef61 = t322;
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
    *(uint8_t*)0x7fff001fef97 = t323;
    *(uint8_t*)0x7fff001fef96 = t324;
    *(uint8_t*)0x7fff001fef95 = t325;
    *(uint8_t*)0x7fff001fef94 = t326;
    *(uint8_t*)0x7fff001fef93 = t327;
    *(uint8_t*)0x7fff001fef92 = t328;
    *(uint8_t*)0x7fff001fef91 = t329;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t330;
    *(uint8_t*)0x7fff001fef9e = t331;
    *(uint8_t*)0x7fff001fef9d = t332;
    *(uint8_t*)0x7fff001fef9c = t333;
    *(uint8_t*)0x7fff001fef9b = t334;
    *(uint8_t*)0x7fff001fef9a = t335;
    *(uint8_t*)0x7fff001fef99 = t336;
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
    *(uint8_t*)0x7fff001fefb7 = t337;
    *(uint8_t*)0x7fff001fefb6 = t338;
    *(uint8_t*)0x7fff001fefb5 = t339;
    *(uint8_t*)0x7fff001fefb4 = t340;
    *(uint8_t*)0x7fff001fefb3 = t341;
    *(uint8_t*)0x7fff001fefb2 = t342;
    *(uint8_t*)0x7fff001fefb1 = t343;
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

    // 0x14049c7ba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428701d0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428701e1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140dca51f: push rbp
    *(uint8_t*)0x7fff001fee37 = t316;
    *(uint8_t*)0x7fff001fee36 = t317;
    *(uint8_t*)0x7fff001fee35 = t318;
    *(uint8_t*)0x7fff001fee34 = t319;
    *(uint8_t*)0x7fff001fee33 = t320;
    *(uint8_t*)0x7fff001fee32 = t321;
    *(uint8_t*)0x7fff001fee31 = t322;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140dca532: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x140dca55d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc6021cea986b89d9;

    // 0x140dca570: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc6021cea986b89da;

    // 0x140dca577: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2849;

    // 0x140dca5a6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7db123ce9892cec7;

    // 0x140dca5a9: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140dca5b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7db123ce9892cec8;

    // 0x140dca5c0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2924;

    // 0x140dca5d1: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xe7;
    *(uint8_t*)0x7fff001fede6 = 0x69;
    *(uint8_t*)0x7fff001fede5 = 0x70;
    *(uint8_t*)0x7fff001fede4 = 0x1f;
    *(uint8_t*)0x7fff001fede3 = 0xca;
    *(uint8_t*)0x7fff001fede2 = 0xe6;
    *(uint8_t*)0x7fff001fede1 = 0x79;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x140dca5f8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1b30499261fc38e4;

    // 0x140dca601: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3004;

    // 0x140dca632: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3074;

    // 0x140dca63e: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x140dca664: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3128;

    // 0x140dca67c: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140dca6c7: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca708: cmp r15, r12
    *(bytes<0>*)<sym> = v3168;

    // 0x140dca70f: cmp r11, r12
    *(bytes<0>*)<sym> = v3251;

    // 0x140dca738: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xd80118b;

    // 0x140dca76a: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca778: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca783: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0xebbf487;

    // 0x140dca86d: cmp r14, rbx
    *(bytes<0>*)<sym> = v3720;

    // 0x140dca874: cmp rdx, rbx
    *(bytes<0>*)<sym> = v3850;

    // 0x140dca891: cmp r11, rsi
    *(bytes<0>*)<sym> = v3868;

    // 0x140dca89a: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca8f3: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0xdd;
    *(uint8_t*)0x7fff001fed86 = 0xeb;
    *(uint8_t*)0x7fff001fed85 = 0xbf;
    *(uint8_t*)0x7fff001fed84 = 0x48;
    *(uint8_t*)0x7fff001fed83 = 0x7d;
    *(uint8_t*)0x7fff001fed82 = 0x80;
    *(uint8_t*)0x7fff001fed81 = 0x11;
    *(uint64_t*)0x7fff001fed80 = v3678;

    // 0x140dca900: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x50;
    *(uint8_t*)0x7fff001fecd6 = 0xec;
    *(uint8_t*)0x7fff001fecd5 = 0x63;
    *(uint8_t*)0x7fff001fecd4 = 0x8d;
    *(uint8_t*)0x7fff001fecd3 = 0x54;
    *(uint8_t*)0x7fff001fecd2 = 0x4f;
    *(uint8_t*)0x7fff001fecd1 = 0x21;
    *(uint64_t*)0x7fff001fecd0 = v4105;

    // 0x140dca916: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4138;

    // 0x140dca960: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca969: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca9a8: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca9ae: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca9bf: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca9cb: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dcaa04: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xab;
    *(uint8_t*)0x7fff001fecde = 0x12;
    *(uint8_t*)0x7fff001fecdd = 0x7b;
    *(uint8_t*)0x7fff001fecdc = 0x2f;
    *(uint8_t*)0x7fff001fecdb = 0xaf;
    *(uint8_t*)0x7fff001fecda = 0x2c;
    *(uint8_t*)0x7fff001fecd9 = 0xa5;
    *(uint64_t*)0x7fff001fecd8 = v4521;

    // 0x140dcab07: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4830;

    // 0x140dcab35: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x87;
    *(uint8_t*)0x7fff001fed16 = 0xd2;
    *(uint8_t*)0x7fff001fed15 = 0xe4;
    *(uint8_t*)0x7fff001fed14 = 0xa1;
    *(uint8_t*)0x7fff001fed13 = 0x62;
    *(uint8_t*)0x7fff001fed12 = 0xde;
    *(uint8_t*)0x7fff001fed11 = 0x7d;
    *(uint64_t*)0x7fff001fed10 = v4890;

    // 0x140dcab66: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x54;
    *(uint8_t*)0x7fff001fed1e = 0x7f;
    *(uint8_t*)0x7fff001fed1d = 0xe6;
    *(uint8_t*)0x7fff001fed1c = 0x76;
    *(uint8_t*)0x7fff001fed1b = 0x59;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0x8b;
    *(uint64_t*)0x7fff001fed18 = v4950;

    // 0x140dcab94: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x62;
    *(uint8_t*)0x7fff001fece6 = 0x66;
    *(uint8_t*)0x7fff001fece5 = 0x3e;
    *(uint8_t*)0x7fff001fece4 = 0x68;
    *(uint8_t*)0x7fff001fece3 = 0xf8;
    *(uint8_t*)0x7fff001fece2 = 0x52;
    *(uint8_t*)0x7fff001fece1 = 0xd5;
    *(uint64_t*)0x7fff001fece0 = v5008;

    // 0x140dcac5e: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t344;
    *(uint8_t*)0x7fff001fedc6 = t345;
    *(uint8_t*)0x7fff001fedc5 = t346;
    *(uint8_t*)0x7fff001fedc4 = t347;
    *(uint8_t*)0x7fff001fedc3 = t348;
    *(uint8_t*)0x7fff001fedc2 = t349;
    *(uint8_t*)0x7fff001fedc1 = t350;
    *(uint64_t*)0x7fff001fedc0 = v5035;

    // 0x140dcacc4: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x75;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x98;
    *(uint8_t*)0x7fff001fed8c = 0x18;
    *(uint8_t*)0x7fff001fed8b = 0x13;
    *(uint8_t*)0x7fff001fed8a = 0x4f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v5353;

    // 0x140dcacd0: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t351;
    *(uint8_t*)0x7fff001fed46 = t352;
    *(uint8_t*)0x7fff001fed45 = t353;
    *(uint8_t*)0x7fff001fed44 = t354;
    *(uint8_t*)0x7fff001fed43 = t355;
    *(uint8_t*)0x7fff001fed42 = t356;
    *(uint8_t*)0x7fff001fed41 = t357;
    *(uint64_t*)0x7fff001fed40 = v5366;

    // 0x140dcacdc: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v5379;

    // 0x140dcace8: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t358;
    *(uint8_t*)0x7fff001fedce = t359;
    *(uint8_t*)0x7fff001fedcd = t360;
    *(uint8_t*)0x7fff001fedcc = t361;
    *(uint8_t*)0x7fff001fedcb = t362;
    *(uint8_t*)0x7fff001fedca = t363;
    *(uint8_t*)0x7fff001fedc9 = t364;
    *(uint64_t*)0x7fff001fedc8 = v5392;

    // 0x140dcacf4: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t365;
    *(uint8_t*)0x7fff001fee1e = t366;
    *(uint8_t*)0x7fff001fee1d = t367;
    *(uint8_t*)0x7fff001fee1c = t368;
    *(uint8_t*)0x7fff001fee1b = t369;
    *(uint8_t*)0x7fff001fee1a = t370;
    *(uint8_t*)0x7fff001fee19 = t371;
    *(uint64_t*)0x7fff001fee18 = v5405;

    // 0x140dcad00: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v5418;

    // 0x140dcad0f: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t372;
    *(uint8_t*)0x7fff001feda6 = t373;
    *(uint8_t*)0x7fff001feda5 = t374;
    *(uint8_t*)0x7fff001feda4 = t375;
    *(uint8_t*)0x7fff001feda3 = t376;
    *(uint8_t*)0x7fff001feda2 = t377;
    *(uint8_t*)0x7fff001feda1 = t378;
    *(uint64_t*)0x7fff001feda0 = v5431;

    // 0x140dcad1e: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t379;
    *(uint8_t*)0x7fff001fecfe = t380;
    *(uint8_t*)0x7fff001fecfd = t381;
    *(uint8_t*)0x7fff001fecfc = t382;
    *(uint8_t*)0x7fff001fecfb = t383;
    *(uint8_t*)0x7fff001fecfa = t384;
    *(uint8_t*)0x7fff001fecf9 = t385;
    *(uint64_t*)0x7fff001fecf8 = v5444;

    // 0x140dcad2d: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t386;
    *(uint8_t*)0x7fff001fedb6 = t387;
    *(uint8_t*)0x7fff001fedb5 = t388;
    *(uint8_t*)0x7fff001fedb4 = t389;
    *(uint8_t*)0x7fff001fedb3 = t390;
    *(uint8_t*)0x7fff001fedb2 = t391;
    *(uint8_t*)0x7fff001fedb1 = t392;
    *(uint64_t*)0x7fff001fedb0 = v5457;

    // 0x140dcad39: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t393;
    *(uint8_t*)0x7fff001fecf6 = t394;
    *(uint8_t*)0x7fff001fecf5 = t395;
    *(uint8_t*)0x7fff001fecf4 = t396;
    *(uint8_t*)0x7fff001fecf3 = t397;
    *(uint8_t*)0x7fff001fecf2 = t398;
    *(uint8_t*)0x7fff001fecf1 = t399;
    *(uint64_t*)0x7fff001fecf0 = v5470;

    // 0x140dcad4e: mov qword ptr [rcx + r10], rdx
    *(uint8_t*)0x7fff001ff00f = 0x88;
    *(uint8_t*)0x7fff001ff00e = 0xfe;
    *(uint8_t*)0x7fff001ff00d = 0x3a;
    *(uint8_t*)0x7fff001ff00c = 0x78;
    *(uint8_t*)0x7fff001ff00b = 0x2c;
    *(uint8_t*)0x7fff001ff00a = 0xac;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v4560;

    // 0x140dcad68: cmp r13, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x140dcad79: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5535;

    // 0x140dcad8e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5550;

    // 0x140dcada3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5565;

    // 0x140dcade6: and r8d, r14d
    *(bytes<0>*)<sym> = t401;

    // 0x140dcadec: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t402;
    *(uint8_t*)0x7fff001fee06 = t403;
    *(uint8_t*)0x7fff001fee05 = t404;
    *(uint8_t*)0x7fff001fee04 = t405;
    *(uint8_t*)0x7fff001fee03 = t406;
    *(uint8_t*)0x7fff001fee02 = t407;
    *(uint8_t*)0x7fff001fee01 = t408;
    *(uint64_t*)0x7fff001fee00 = v5629;

    // 0x140dcae36: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xdd;
    *(uint8_t*)0x7fff001fed66 = 0xaf;
    *(uint8_t*)0x7fff001fed65 = 0x5d;
    *(uint8_t*)0x7fff001fed64 = 0x84;
    *(uint8_t*)0x7fff001fed63 = 0x51;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xa2;
    *(uint64_t*)0x7fff001fed60 = v5720;

    // 0x140dcae79: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0xa6;
    *(uint8_t*)0x7fff001fed5e = 0xbc;
    *(uint8_t*)0x7fff001fed5d = 0x22;
    *(uint8_t*)0x7fff001fed5c = 0x8d;
    *(uint8_t*)0x7fff001fed5b = 0xb4;
    *(uint8_t*)0x7fff001fed5a = 0x4d;
    *(uint8_t*)0x7fff001fed59 = 0xdd;
    *(uint64_t*)0x7fff001fed58 = v5800;

    // 0x140dcaea1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5845;

    // 0x140dcaec2: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5590;

    // 0x140dcaefa: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xdf;
    *(uint8_t*)0x7fff001fed6e = 0xfc;
    *(uint8_t*)0x7fff001fed6d = 0x97;
    *(uint8_t*)0x7fff001fed6c = 0x1d;
    *(uint8_t*)0x7fff001fed6b = 0x71;
    *(uint8_t*)0x7fff001fed6a = 0x4c;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v5958;

    // 0x140dcaf32: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6022;

    // 0x140dcaf40: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xe2;
    *(uint8_t*)0x7fff001fed26 = 0x5f;
    *(uint8_t*)0x7fff001fed25 = 0x74;
    *(uint8_t*)0x7fff001fed24 = 0x86;
    *(uint8_t*)0x7fff001fed23 = 0xf;
    *(uint8_t*)0x7fff001fed22 = 0x57;
    *(uint8_t*)0x7fff001fed21 = 0x94;
    *(uint64_t*)0x7fff001fed20 = v6051;

    // 0x140dcaff8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t409;
    *(uint8_t*)0x7fff001fed3e = t410;
    *(uint8_t*)0x7fff001fed3d = t411;
    *(uint8_t*)0x7fff001fed3c = t412;
    *(uint8_t*)0x7fff001fed3b = t413;
    *(uint8_t*)0x7fff001fed3a = t414;
    *(uint8_t*)0x7fff001fed39 = t415;
    *(uint64_t*)0x7fff001fed38 = v6262;

    // 0x140dcb016: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t416;
    *(uint8_t*)0x7fff001fed36 = t417;
    *(uint8_t*)0x7fff001fed35 = t418;
    *(uint8_t*)0x7fff001fed34 = t419;
    *(uint8_t*)0x7fff001fed33 = t420;
    *(uint8_t*)0x7fff001fed32 = t421;
    *(uint8_t*)0x7fff001fed31 = t422;
    *(uint64_t*)0x7fff001fed30 = v6302;

    // 0x140dcb037: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6341;

    // 0x140dcb08a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t423;
    *(uint8_t*)0x7fff001fed56 = t424;
    *(uint8_t*)0x7fff001fed55 = t425;
    *(uint8_t*)0x7fff001fed54 = t426;
    *(uint8_t*)0x7fff001fed53 = t427;
    *(uint8_t*)0x7fff001fed52 = t428;
    *(uint8_t*)0x7fff001fed51 = t429;
    *(uint64_t*)0x7fff001fed50 = v6438;

    // 0x140dcb09a: movzx ecx, bl
    *(bytes<0>*)<sym> = t430;
    *(bytes<0>*)<sym> = t431;

    // 0x140dcb09d: and edi, ecx
    *(bytes<0>*)<sym> = t432;

    // 0x140dcb0a2: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t433;
    *(uint8_t*)0x7fff001fedd6 = t434;
    *(uint8_t*)0x7fff001fedd5 = t435;
    *(uint8_t*)0x7fff001fedd4 = t436;
    *(uint8_t*)0x7fff001fedd3 = t437;
    *(uint8_t*)0x7fff001fedd2 = t438;
    *(uint8_t*)0x7fff001fedd1 = t439;
    *(uint64_t*)0x7fff001fedd0 = v6465;

    // 0x140dcb0d5: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t440;
    *(uint8_t*)0x7fff001fed4e = t441;
    *(uint8_t*)0x7fff001fed4d = t442;
    *(uint8_t*)0x7fff001fed4c = t443;
    *(uint8_t*)0x7fff001fed4b = t444;
    *(uint8_t*)0x7fff001fed4a = t445;
    *(uint8_t*)0x7fff001fed49 = t446;
    *(uint64_t*)0x7fff001fed48 = v6536;

    // 0x140dcb1be: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6804;

    // 0x140dcb20e: cmp r8, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x140dcb223: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6918;

    // 0x140dcb250: movzx ecx, bl
    *(bytes<0>*)<sym> = t448;
    *(bytes<0>*)<sym> = t449;

    // 0x140dcb253: and r9d, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x140dcb260: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t451;
    *(uint8_t*)0x7fff001fed7e = t452;
    *(uint8_t*)0x7fff001fed7d = t453;
    *(uint8_t*)0x7fff001fed7c = t454;
    *(uint8_t*)0x7fff001fed7b = t455;
    *(uint8_t*)0x7fff001fed7a = t456;
    *(uint8_t*)0x7fff001fed79 = t457;
    *(uint64_t*)0x7fff001fed78 = v6994;

    // 0x140dcb297: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t458;
    *(uint8_t*)0x7fff001fedf6 = t459;
    *(uint8_t*)0x7fff001fedf5 = t460;
    *(uint8_t*)0x7fff001fedf4 = t461;
    *(uint8_t*)0x7fff001fedf3 = t462;
    *(uint8_t*)0x7fff001fedf2 = t463;
    *(uint8_t*)0x7fff001fedf1 = t464;
    *(uint64_t*)0x7fff001fedf0 = v7078;

    // 0x140dcb2b1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7111;

    // 0x140dcb2ff: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t465;
    *(uint8_t*)0x7fff001fedde = t466;
    *(uint8_t*)0x7fff001feddd = t467;
    *(uint8_t*)0x7fff001feddc = t468;
    *(uint8_t*)0x7fff001feddb = t469;
    *(uint8_t*)0x7fff001fedda = t470;
    *(uint8_t*)0x7fff001fedd9 = t471;
    *(uint64_t*)0x7fff001fedd8 = v7234;

    // 0x140dcb39e: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t472;
    *(uint8_t*)0x7fff001fedee = t473;
    *(uint8_t*)0x7fff001feded = t474;
    *(uint8_t*)0x7fff001fedec = t475;
    *(uint8_t*)0x7fff001fedeb = t476;
    *(uint8_t*)0x7fff001fedea = t477;
    *(uint8_t*)0x7fff001fede9 = t478;
    *(uint64_t*)0x7fff001fede8 = v7387;

    // 0x140dcb3b0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t479;
    *(uint8_t*)0x7fff001fedce = t480;
    *(uint8_t*)0x7fff001fedcd = t481;
    *(uint8_t*)0x7fff001fedcc = t482;
    *(uint8_t*)0x7fff001fedcb = t483;
    *(uint8_t*)0x7fff001fedca = t484;
    *(uint8_t*)0x7fff001fedc9 = t485;
    *(uint64_t*)0x7fff001fedc8 = v7420;

    // 0x140dcb3c9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t486;
    *(uint8_t*)0x7fff001fee1e = t487;
    *(uint8_t*)0x7fff001fee1d = t488;
    *(uint8_t*)0x7fff001fee1c = t489;
    *(uint8_t*)0x7fff001fee1b = t490;
    *(uint8_t*)0x7fff001fee1a = t491;
    *(uint8_t*)0x7fff001fee19 = t492;
    *(uint64_t*)0x7fff001fee18 = v7455;

    // 0x140dcb3de: imul r8d, eax, 0xf934f66f
    *(bytes<0>*)<sym> = t493;

    // 0x140dcb460: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t494;
    *(uint8_t*)0x7fff001fedfe = t495;
    *(uint8_t*)0x7fff001fedfd = t496;
    *(uint8_t*)0x7fff001fedfc = t497;
    *(uint8_t*)0x7fff001fedfb = t498;
    *(uint8_t*)0x7fff001fedfa = t499;
    *(uint8_t*)0x7fff001fedf9 = t500;
    *(uint64_t*)0x7fff001fedf8 = v7659;

    // 0x140dcb540: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t501;
    *(uint8_t*)0x7fff001fee46 = t502;
    *(uint8_t*)0x7fff001fee45 = t503;
    *(uint8_t*)0x7fff001fee44 = t504;
    *(uint8_t*)0x7fff001fee43 = t505;
    *(uint8_t*)0x7fff001fee42 = t506;
    *(uint8_t*)0x7fff001fee41 = t507;
    *(uint64_t*)0x7fff001fee40 = v7895;

    // 0x140dcb543: mov qword ptr [rdi + 8], r10
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v7256;

    // 0x140dcb54b: mov qword ptr [rdi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t515;
    *(uint8_t*)0x7fff001fee8e = t516;
    *(uint8_t*)0x7fff001fee8d = t517;
    *(uint8_t*)0x7fff001fee8c = t518;
    *(uint8_t*)0x7fff001fee8b = t519;
    *(uint8_t*)0x7fff001fee8a = t520;
    *(uint8_t*)0x7fff001fee89 = t521;
    *(uint64_t*)0x7fff001fee88 = v7921;

    // 0x140dcb553: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t522;
    *(uint8_t*)0x7fff001fee96 = t523;
    *(uint8_t*)0x7fff001fee95 = t524;
    *(uint8_t*)0x7fff001fee94 = t525;
    *(uint8_t*)0x7fff001fee93 = t526;
    *(uint8_t*)0x7fff001fee92 = t527;
    *(uint8_t*)0x7fff001fee91 = t528;
    *(uint64_t*)0x7fff001fee90 = v7934;

    // 0x140dcb55b: mov qword ptr [rdi + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t529;
    *(uint8_t*)0x7fff001feece = t530;
    *(uint8_t*)0x7fff001feecd = t531;
    *(uint8_t*)0x7fff001feecc = t532;
    *(uint8_t*)0x7fff001feecb = t533;
    *(uint8_t*)0x7fff001feeca = t534;
    *(uint8_t*)0x7fff001feec9 = t535;
    *(uint64_t*)0x7fff001feec8 = v7947;

    // 0x140dcb566: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t536;
    *(uint8_t*)0x7fff001fef36 = t537;
    *(uint8_t*)0x7fff001fef35 = t538;
    *(uint8_t*)0x7fff001fef34 = t539;
    *(uint8_t*)0x7fff001fef33 = t540;
    *(uint8_t*)0x7fff001fef32 = t541;
    *(uint8_t*)0x7fff001fef31 = t542;
    *(uint64_t*)0x7fff001fef30 = v7960;

    // 0x140dcb56d: mov qword ptr [rdi + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t543;
    *(uint8_t*)0x7fff001fef3e = t544;
    *(uint8_t*)0x7fff001fef3d = t545;
    *(uint8_t*)0x7fff001fef3c = t546;
    *(uint8_t*)0x7fff001fef3b = t547;
    *(uint8_t*)0x7fff001fef3a = t548;
    *(uint8_t*)0x7fff001fef39 = t549;
    *(uint64_t*)0x7fff001fef38 = v7763;

    // 0x140dcb574: mov qword ptr [rdi + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t550;
    *(uint8_t*)0x7fff001fef66 = t551;
    *(uint8_t*)0x7fff001fef65 = t552;
    *(uint8_t*)0x7fff001fef64 = t553;
    *(uint8_t*)0x7fff001fef63 = t554;
    *(uint8_t*)0x7fff001fef62 = t555;
    *(uint8_t*)0x7fff001fef61 = t556;
    *(uint64_t*)0x7fff001fef60 = v7787;

    // 0x140dcb57b: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t557;
    *(uint8_t*)0x7fff001fef96 = t558;
    *(uint8_t*)0x7fff001fef95 = t559;
    *(uint8_t*)0x7fff001fef94 = t560;
    *(uint8_t*)0x7fff001fef93 = t561;
    *(uint8_t*)0x7fff001fef92 = t562;
    *(uint8_t*)0x7fff001fef91 = t563;
    *(uint64_t*)0x7fff001fef90 = v7811;

    // 0x140dcb582: mov qword ptr [rdi + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t564;
    *(uint8_t*)0x7fff001fef9e = t565;
    *(uint8_t*)0x7fff001fef9d = t566;
    *(uint8_t*)0x7fff001fef9c = t567;
    *(uint8_t*)0x7fff001fef9b = t568;
    *(uint8_t*)0x7fff001fef9a = t569;
    *(uint8_t*)0x7fff001fef99 = t570;
    *(uint64_t*)0x7fff001fef98 = v7849;

    // 0x140dcb592: movzx ecx, cl
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x140dcb599: and ecx, r15d
    *(bytes<0>*)<sym> = t573;

    // 0x140dcb5a6: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t574;
    *(uint8_t*)0x7fff001fefb6 = t575;
    *(uint8_t*)0x7fff001fefb5 = t576;
    *(uint8_t*)0x7fff001fefb4 = t577;
    *(uint8_t*)0x7fff001fefb3 = t578;
    *(uint8_t*)0x7fff001fefb2 = t579;
    *(uint8_t*)0x7fff001fefb1 = t580;
    *(uint64_t*)0x7fff001fefb0 = v8053;

    // 0x140dcb5f7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t581;
    *(uint8_t*)0x7fff001fefde = t582;
    *(uint8_t*)0x7fff001fefdd = t583;
    *(uint8_t*)0x7fff001fefdc = t584;
    *(uint8_t*)0x7fff001fefdb = t585;
    *(uint8_t*)0x7fff001fefda = t586;
    *(uint8_t*)0x7fff001fefd9 = t587;
    *(uint64_t*)0x7fff001fefd8 = v8146;

    // 0x140dcb61a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x80;
    *(uint8_t*)0x7fff001fefe6 = 0x9f;
    *(uint8_t*)0x7fff001fefe5 = 0x5f;
    *(uint8_t*)0x7fff001fefe4 = 0x6b;
    *(uint8_t*)0x7fff001fefe3 = 0x38;
    *(uint8_t*)0x7fff001fefe2 = 0x30;
    *(uint8_t*)0x7fff001fefe1 = 0x23;
    *(uint64_t*)0x7fff001fefe0 = v8176;

    // 0x140dcb655: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0x15;
    *(uint64_t*)0x7fff001fefe8 = v8231;

    // 0x14041fe61: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xfe;
    *(uint64_t*)0x7fff001fee38 = 0x14041fe66;

    // 0x14041fe6e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xfe;
    *(uint64_t*)0x7fff001feff8 = 0x14041fe72;

    // 0x88fe3a782cacb724: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t588;
    *(uint8_t*)0x88fe3a782cacb724 = t588;

    // 0x88fe3a782cacb726: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t589;
    *(uint8_t*)0x88fe3a782cacb724 = t589;

    // 0x88fe3a782cacb728: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t590;
    *(uint8_t*)0x88fe3a782cacb724 = t590;

    // 0x88fe3a782cacb72a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t591;
    *(uint8_t*)0x88fe3a782cacb724 = t591;

    // 0x88fe3a782cacb72c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t592;
    *(uint8_t*)0x88fe3a782cacb724 = t592;

    // 0x88fe3a782cacb72e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t593;
    *(uint8_t*)0x88fe3a782cacb724 = t593;

    // 0x88fe3a782cacb730: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t594;
    *(uint8_t*)0x88fe3a782cacb724 = t594;

    // 0x88fe3a782cacb732: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t595;
    *(uint8_t*)0x88fe3a782cacb724 = t595;

    // 0x88fe3a782cacb734: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t596;
    *(uint8_t*)0x88fe3a782cacb724 = t596;

    // 0x88fe3a782cacb736: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t597;
    *(uint8_t*)0x88fe3a782cacb724 = t597;

    // 0x88fe3a782cacb738: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t598;
    *(uint8_t*)0x88fe3a782cacb724 = t598;

    // 0x88fe3a782cacb73a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t599;
    *(uint8_t*)0x88fe3a782cacb724 = t599;

    // 0x88fe3a782cacb73c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t600;
    *(uint8_t*)0x88fe3a782cacb724 = t600;

    // 0x88fe3a782cacb73e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t601;
    *(uint8_t*)0x88fe3a782cacb724 = t601;

    // 0x88fe3a782cacb740: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t602;
    *(uint8_t*)0x88fe3a782cacb724 = t602;

    // 0x88fe3a782cacb742: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t603;
    *(uint8_t*)0x88fe3a782cacb724 = t603;

    // 0x88fe3a782cacb744: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t604;
    *(uint8_t*)0x88fe3a782cacb724 = t604;

    // 0x88fe3a782cacb746: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t605;
    *(uint8_t*)0x88fe3a782cacb724 = t605;

    // 0x88fe3a782cacb748: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t606;
    *(uint8_t*)0x88fe3a782cacb724 = t606;

    // 0x88fe3a782cacb74a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t607;
    *(uint8_t*)0x88fe3a782cacb724 = t607;

    // 0x88fe3a782cacb74c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t608;
    *(uint8_t*)0x88fe3a782cacb724 = t608;

    // 0x88fe3a782cacb74e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t609;
    *(uint8_t*)0x88fe3a782cacb724 = t609;

    // 0x88fe3a782cacb750: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t610;
    *(uint8_t*)0x88fe3a782cacb724 = t610;

    // 0x88fe3a782cacb752: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t611;
    *(uint8_t*)0x88fe3a782cacb724 = t611;

    // 0x88fe3a782cacb754: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t612;
    *(uint8_t*)0x88fe3a782cacb724 = t612;

    // 0x88fe3a782cacb756: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t613;
    *(uint8_t*)0x88fe3a782cacb724 = t613;

    // 0x88fe3a782cacb758: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t614;
    *(uint8_t*)0x88fe3a782cacb724 = t614;

    // 0x88fe3a782cacb75a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t615;
    *(uint8_t*)0x88fe3a782cacb724 = t615;

    // 0x88fe3a782cacb75c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t616;
    *(uint8_t*)0x88fe3a782cacb724 = t616;

    // 0x88fe3a782cacb75e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t617;
    *(uint8_t*)0x88fe3a782cacb724 = t617;

    // 0x88fe3a782cacb760: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t618;
    *(uint8_t*)0x88fe3a782cacb724 = t618;

    // 0x88fe3a782cacb762: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t619;
    *(uint8_t*)0x88fe3a782cacb724 = t619;

    // 0x88fe3a782cacb764: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t620;
    *(uint8_t*)0x88fe3a782cacb724 = t620;

    // 0x88fe3a782cacb766: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t621;
    *(uint8_t*)0x88fe3a782cacb724 = t621;

    // 0x88fe3a782cacb768: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t622;
    *(uint8_t*)0x88fe3a782cacb724 = t622;

    // 0x88fe3a782cacb76a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t623;
    *(uint8_t*)0x88fe3a782cacb724 = t623;

    // 0x88fe3a782cacb76c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t624;
    *(uint8_t*)0x88fe3a782cacb724 = t624;

    // 0x88fe3a782cacb76e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t625;
    *(uint8_t*)0x88fe3a782cacb724 = t625;

    // 0x88fe3a782cacb770: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t626;
    *(uint8_t*)0x88fe3a782cacb724 = t626;

    // 0x88fe3a782cacb772: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t627;
    *(uint8_t*)0x88fe3a782cacb724 = t627;

    // 0x88fe3a782cacb774: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t628;
    *(uint8_t*)0x88fe3a782cacb724 = t628;

    // 0x88fe3a782cacb776: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t629;
    *(uint8_t*)0x88fe3a782cacb724 = t629;

    // 0x88fe3a782cacb778: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t630;
    *(uint8_t*)0x88fe3a782cacb724 = t630;
```
