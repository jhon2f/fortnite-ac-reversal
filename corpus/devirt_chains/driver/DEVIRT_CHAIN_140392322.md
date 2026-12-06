# Devirtualized pseudocode — chain driver_140392322

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140392322` |
| seed | `0xb1031c45253127b9` |
| insns_emulated | `3487` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4e9372ae81e76ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 949 |
| raw mem_writes | 6104 |
| stmts after lifting | 2339 |
| constant-only writes before fold | 1219 |
| constant-only writes after fold  | 1219 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 720 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0xbd51a833615911e4
   rcx = 0xeae28bc337f04755
   rdx = 0x4e9372ae81e63fc
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x4e9372ae81e76bc
```

## CSE common sub-expressions

```
    t1 = (v5222 ^ v5220)
    t2 = (v5226 * v5220)
    t3 = (v5237 >> 0x3c)
    t4 = (v5246 >> 0x20)
    t5 = (v5248 >> (zext<64>(extract<7:0>(v5239)) & 0x3f))
    t6 = (v5255 ^ v5233)
    t7 = (v5282 * v5220)
    t8 = (v5295 ^ v5293)
    t9 = (v5297 * v5293)
   t10 = (v5308 >> 0x3c)
   t11 = (v5317 >> 0x20)
   t12 = (v5319 >> (zext<64>(extract<7:0>(v5310)) & 0x3f))
   t13 = (v5326 ^ v5304)
   t14 = (v5333 * v5293)
   t15 = (v5289 ^ v5340)
   t16 = (v5353 ^ v5351)
   t17 = (v5357 * v5351)
   t18 = (v5368 >> 0x3c)
   t19 = (v5377 >> 0x20)
   t20 = (v5379 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
   t21 = (v5393 ^ v5344)
   t22 = (v5386 ^ v5364)
   t23 = (v5415 * v5351)
   t24 = (v5422 ^ v5340)
   t25 = (v5433 ^ v5426)
   t26 = (v5497 | v5435)
   t27 = concat(extract<63:8>(v5426), ((v5504 == 1) ? 0x1 : 0x0))
   t28 = (v5510 ^ v5508)
   t29 = (v5525 * v5508)
   t30 = (v5536 >> 0x3c)
   t31 = (v5545 >> 0x20)
   t32 = (v5547 >> (zext<64>(extract<7:0>(v5538)) & 0x3f))
   t33 = concat(extract<63:8>(v5426), (((v5504 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v5554 ^ v5532)
   t35 = (v5568 * v5508)
   t36 = (v5575 ^ v5340)
   t37 = (v5586 ^ v5579)
   t38 = concat(0x0, ((v5600 == 1) ? 0x1 : 0x0))
   t39 = (v5619 ^ v5617)
   t40 = (v5621 * v5617)
   t41 = (v5632 >> 0x3c)
   t42 = (v5641 >> 0x20)
   t43 = (v5643 >> (zext<64>(extract<7:0>(v5634)) & 0x3f))
   t44 = zext<?>(v5658)
   t45 = zext<?>(v5661)
   t46 = (v5650 ^ v5628)
   t47 = (v5680 * v5617)
   t48 = (v5687 ^ v5340)
   t49 = (v5717 - v5709)
   t50 = (v5727 + v5719)
   t51 = (v5729 * v5662)
   t52 = (v5737 + v5709)
   t53 = (v5949 - v5741)
   t54 = (v6129 - v5741)
   t55 = (v6136 - v5972)
   t56 = (v6156 ^ v6152)
   t57 = (v6158 * v6152)
   t58 = (v6169 >> 0x3c)
   t59 = (v6178 >> 0x20)
   t60 = (v6180 >> (zext<64>(extract<7:0>(v6171)) & 0x3f))
   t61 = (v6194 + v6144)
   t62 = (v6187 ^ v6165)
   t63 = (v6204 * v6152)
   t64 = (v6217 ^ v6215)
   t65 = (v6219 * v6215)
   t66 = (v6230 >> 0x3c)
   t67 = (v6239 >> 0x20)
   t68 = (v6241 >> (zext<64>(extract<7:0>(v6232)) & 0x3f))
   t69 = (v6248 ^ v6226)
   t70 = (v6255 * v6215)
   t71 = (v6262 ^ v6211)
   t72 = (v6273 ^ v6266)
   t73 = (v6284 ^ v6282)
   t74 = (v6286 * v6282)
   t75 = (v6297 >> 0x3c)
   t76 = (v6306 >> 0x20)
   t77 = (v6308 >> (zext<64>(extract<7:0>(v6299)) & 0x3f))
   t78 = (v6315 ^ v6293)
   t79 = (v6322 * v6282)
   t80 = (v6329 ^ v6211)
   t81 = (v6342 ^ v6340)
   t82 = (v6344 * v6340)
   t83 = (v6355 >> 0x3c)
   t84 = (v6364 >> 0x20)
   t85 = (v6366 >> (zext<64>(extract<7:0>(v6357)) & 0x3f))
   t86 = (v6380 ^ v6333)
   t87 = (v6382 | v6275)
   t88 = (v6373 ^ v6351)
   t89 = (v6396 * v6340)
   t90 = (v6403 ^ v6211)
   t91 = (v6414 ^ v6407)
   t92 = (v6440 + v5741)
   t93 = (v6450 - v6442)
   t94 = (v6416 | v6389)
   t95 = concat(0x0, ((v6482 == 1) ? 0x1 : 0x0))
   t96 = (v6497 ^ v6495)
   t97 = (v6499 * v6495)
   t98 = (v6510 >> 0x3c)
   t99 = (v6519 >> 0x20)
  t100 = (v6521 >> (zext<64>(extract<7:0>(v6512)) & 0x3f))
  t101 = (v6528 ^ v6506)
  t102 = (v6535 * v6495)
  t103 = (v6542 ^ v6211)
  t104 = (v6564 - v5741)
  t105 = (v6566 - v5972)
  t106 = (v6598 + v6590)
  t107 = (v6442 + v3818)
  t108 = (v6673 * v6675)
  t109 = (v6675 - v6681)
  t110 = (v6699 | v5662)
  t111 = (v6677 - v6719)
  t112 = (v6721 * v6701)
  t113 = (v6665 ^ v3948)
  t114 = (v6733 - v6719)
  t115 = (v6719 + v6729)
  t116 = (v6740 - v6729)
  t117 = (v6683 - v6764)
  t118 = (v6748 + v6791)
  t119 = (v6772 - v6791)
  t120 = (v6830 | v5395)
  t121 = (v6681 - v6843)
  t122 = concat(extract<63:8>(v6764), 0x0)
  t123 = (v6832 | v5435)
  t124 = (0x27cb7 + (v6878 + v6639))
  t125 = concat(0x0, ((v6876 == 0) ? 0x1 : 0x0))
  t126 = concat(0x0, (((v6876 == 0) ? 0x1 : 0x0) & 0xfc))
  t127 = zext<?>(v6934)
  t128 = (v6935 | v6855)
  t129 = (v6944 * v6937)
  t130 = (v6946 + v6843)
  t131 = (v6969 - v6971)
  t132 = (v6973 * v6937)
  t133 = (v6981 + v6971)
  t134 = (v7004 - v7006)
  t135 = (v7008 * v6937)
  t136 = (v7016 + v7006)
  t137 = (v7041 * v6937)
  t138 = (v7045 + v2910)
  t139 = (v7068 * v7070)
  t140 = zext<?>(v7080)
  t141 = -(v7081)
  t142 = (v7083 * v6937)
  t143 = (v7091 + v7081)
  t144 = (v7114 - v7116)
  t145 = (v7118 * v6937)
  t146 = (v7126 + v7116)
  t147 = (v7149 * v7070)
  t148 = (v7151 * v6937)
  t149 = (v7155 + v7072)
  t150 = (v7235 * v7190)
  t151 = (v7243 - v7251)
  t152 = (v7273 + v7257)
  t153 = (v7298 - v7300)
  t154 = (v7302 * v6937)
  t155 = (v7310 + v7300)
  t156 = (v7333 - v7335)
  t157 = (v7337 * v6937)
  t158 = (v7345 + v7335)
  t159 = (v7372 - v7370)
  t160 = (v7382 - v7370)
  t161 = (v7196 * v7374)
  t162 = (v7392 + v7370)
  t163 = (v7384 - v7392)
  t164 = (v7374 - v7392)
  t165 = (v7396 + v7416)
  t166 = (v7406 - v7416)
  t167 = (v7471 - v7463)
  t168 = (v7481 + v7473)
  t169 = (v7483 * v7255)
  t170 = (v7506 - v7491)
  t171 = (v7522 + v7514)
  t172 = (v7491 + v7463)
  t173 = (v7540 + v7532)
  t174 = (v7604 + v6546)
  t175 = (v7642 + v7634)
  t176 = (v7693 + v5691)
  t177 = (v7695 * v5662)
  t178 = (v7596 + v7703)
  t179 = (v7728 * v7255)
  t180 = -(v7736)
  t181 = (v7748 + v7740)
  t182 = (v7740 - v7758)
  t183 = (v7770 + v7762)
  t184 = (v7784 + v7736)
  t185 = (v7792 + v7758)
  t186 = (v7816 + v7808)
  t187 = (v7818 + v6880)
  t188 = (v7976 * v7974)
  t189 = (v7982 >> 0x20)
  t190 = (v7991 >> 0x3c)
  t191 = (v7984 >> (zext<64>(extract<7:0>(v7993)) & 0x3f))
  t192 = (v8000 ^ v7978)
  t193 = (v8007 * v7974)
  t194 = (v8014 ^ v7972)
  t195 = concat(extract<63:8>(v7912), 0x0)
  t196 = (v8029 * v8018)
  t197 = (v8035 ^ v7972)
  t198 = (v8037 ^ v8031)
  t199 = (v8051 * v8018)
  t200 = (v8057 - v8053)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2050)
  t209 = extract<55:48>(v2050)
  t210 = extract<47:40>(v2050)
  t211 = extract<39:32>(v2050)
  t212 = extract<31:24>(v2050)
  t213 = extract<23:16>(v2050)
  t214 = extract<15:8>(v2050)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2058)
  t223 = extract<55:48>(v2058)
  t224 = extract<47:40>(v2058)
  t225 = extract<39:32>(v2058)
  t226 = extract<31:24>(v2058)
  t227 = extract<23:16>(v2058)
  t228 = extract<15:8>(v2058)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2403)
  t265 = extract<55:48>(v2403)
  t266 = extract<47:40>(v2403)
  t267 = extract<39:32>(v2403)
  t268 = extract<31:24>(v2403)
  t269 = extract<23:16>(v2403)
  t270 = extract<15:8>(v2403)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v3831)
  t286 = extract<55:48>(v3831)
  t287 = extract<47:40>(v3831)
  t288 = extract<39:32>(v3831)
  t289 = extract<31:24>(v3831)
  t290 = extract<23:16>(v3831)
  t291 = extract<15:8>(v3831)
  t292 = extract<63:56>(v3857)
  t293 = extract<55:48>(v3857)
  t294 = extract<47:40>(v3857)
  t295 = extract<39:32>(v3857)
  t296 = extract<31:24>(v3857)
  t297 = extract<23:16>(v3857)
  t298 = extract<15:8>(v3857)
  t299 = extract<63:56>(v3870)
  t300 = extract<55:48>(v3870)
  t301 = extract<47:40>(v3870)
  t302 = extract<39:32>(v3870)
  t303 = extract<31:24>(v3870)
  t304 = extract<23:16>(v3870)
  t305 = extract<15:8>(v3870)
  t306 = extract<63:56>(v3883)
  t307 = extract<55:48>(v3883)
  t308 = extract<47:40>(v3883)
  t309 = extract<39:32>(v3883)
  t310 = extract<31:24>(v3883)
  t311 = extract<23:16>(v3883)
  t312 = extract<15:8>(v3883)
  t313 = extract<63:56>(v3909)
  t314 = extract<55:48>(v3909)
  t315 = extract<47:40>(v3909)
  t316 = extract<39:32>(v3909)
  t317 = extract<31:24>(v3909)
  t318 = extract<23:16>(v3909)
  t319 = extract<15:8>(v3909)
  t320 = extract<63:56>(v3922)
  t321 = extract<55:48>(v3922)
  t322 = extract<47:40>(v3922)
  t323 = extract<39:32>(v3922)
  t324 = extract<31:24>(v3922)
  t325 = extract<23:16>(v3922)
  t326 = extract<15:8>(v3922)
  t327 = extract<63:56>(v3935)
  t328 = extract<55:48>(v3935)
  t329 = extract<47:40>(v3935)
  t330 = extract<39:32>(v3935)
  t331 = extract<31:24>(v3935)
  t332 = extract<23:16>(v3935)
  t333 = extract<15:8>(v3935)
  t334 = extract<63:56>(v3948)
  t335 = extract<55:48>(v3948)
  t336 = extract<47:40>(v3948)
  t337 = extract<39:32>(v3948)
  t338 = extract<31:24>(v3948)
  t339 = extract<23:16>(v3948)
  t340 = extract<15:8>(v3948)
  t341 = extract<63:56>(v3961)
  t342 = extract<55:48>(v3961)
  t343 = extract<47:40>(v3961)
  t344 = extract<39:32>(v3961)
  t345 = extract<31:24>(v3961)
  t346 = extract<23:16>(v3961)
  t347 = extract<15:8>(v3961)
  t348 = extract<63:56>(v3974)
  t349 = extract<55:48>(v3974)
  t350 = extract<47:40>(v3974)
  t351 = extract<39:32>(v3974)
  t352 = extract<31:24>(v3974)
  t353 = extract<23:16>(v3974)
  t354 = extract<15:8>(v3974)
  t355 = extract<63:56>(v5105)
  t356 = extract<55:48>(v5105)
  t357 = extract<47:40>(v5105)
  t358 = extract<39:32>(v5105)
  t359 = extract<31:24>(v5105)
  t360 = extract<23:16>(v5105)
  t361 = extract<15:8>(v5105)
  t362 = extract<63:56>(v5122)
  t363 = extract<55:48>(v5122)
  t364 = extract<47:40>(v5122)
  t365 = extract<39:32>(v5122)
  t366 = extract<31:24>(v5122)
  t367 = extract<23:16>(v5122)
  t368 = extract<15:8>(v5122)
  t369 = extract<63:56>(v5139)
  t370 = extract<55:48>(v5139)
  t371 = extract<47:40>(v5139)
  t372 = extract<39:32>(v5139)
  t373 = extract<31:24>(v5139)
  t374 = extract<23:16>(v5139)
  t375 = extract<15:8>(v5139)
  t376 = extract<63:56>(v5154)
  t377 = extract<55:48>(v5154)
  t378 = extract<47:40>(v5154)
  t379 = extract<39:32>(v5154)
  t380 = extract<31:24>(v5154)
  t381 = extract<23:16>(v5154)
  t382 = extract<15:8>(v5154)
  t383 = extract<63:56>(v5169)
  t384 = extract<55:48>(v5169)
  t385 = extract<47:40>(v5169)
  t386 = extract<39:32>(v5169)
  t387 = extract<31:24>(v5169)
  t388 = extract<23:16>(v5169)
  t389 = extract<15:8>(v5169)
  t390 = extract<63:56>(v5184)
  t391 = extract<55:48>(v5184)
  t392 = extract<47:40>(v5184)
  t393 = extract<39:32>(v5184)
  t394 = extract<31:24>(v5184)
  t395 = extract<23:16>(v5184)
  t396 = extract<15:8>(v5184)
  t397 = extract<63:56>(v5199)
  t398 = extract<55:48>(v5199)
  t399 = extract<47:40>(v5199)
  t400 = extract<39:32>(v5199)
  t401 = extract<31:24>(v5199)
  t402 = extract<23:16>(v5199)
  t403 = extract<15:8>(v5199)
  t404 = extract<63:56>(v5395)
  t405 = extract<55:48>(v5395)
  t406 = extract<47:40>(v5395)
  t407 = extract<39:32>(v5395)
  t408 = extract<31:24>(v5395)
  t409 = extract<23:16>(v5395)
  t410 = extract<15:8>(v5395)
  t411 = extract<63:56>(v5435)
  t412 = extract<55:48>(v5435)
  t413 = extract<47:40>(v5435)
  t414 = extract<39:32>(v5435)
  t415 = extract<31:24>(v5435)
  t416 = extract<23:16>(v5435)
  t417 = extract<15:8>(v5435)
  t418 = extract<63:56>(v5355)
  t419 = extract<55:48>(v5355)
  t420 = extract<47:40>(v5355)
  t421 = extract<39:32>(v5355)
  t422 = extract<31:24>(v5355)
  t423 = extract<23:16>(v5355)
  t424 = extract<15:8>(v5355)
  t425 = extract<63:56>(v5595)
  t426 = extract<55:48>(v5595)
  t427 = extract<47:40>(v5595)
  t428 = extract<39:32>(v5595)
  t429 = extract<31:24>(v5595)
  t430 = extract<23:16>(v5595)
  t431 = extract<15:8>(v5595)
  t432 = (((v5504 == 1) ? 0x1 : 0x0) & 0x1)
  t433 = zext<?>(v5657)
  t434 = (extract<31:0>(v5615) & v5658)
  t435 = extract<63:56>(v5662)
  t436 = extract<55:48>(v5662)
  t437 = extract<47:40>(v5662)
  t438 = extract<39:32>(v5662)
  t439 = extract<31:24>(v5661)
  t440 = extract<23:16>(v5661)
  t441 = extract<15:8>(v5661)
  t442 = extract<63:56>(v5691)
  t443 = extract<55:48>(v5691)
  t444 = extract<47:40>(v5691)
  t445 = extract<39:32>(v5691)
  t446 = extract<31:24>(v5691)
  t447 = extract<23:16>(v5691)
  t448 = extract<15:8>(v5691)
  t449 = extract<63:56>(v6546)
  t450 = extract<55:48>(v6546)
  t451 = extract<47:40>(v6546)
  t452 = extract<39:32>(v6546)
  t453 = extract<31:24>(v6546)
  t454 = extract<23:16>(v6546)
  t455 = extract<15:8>(v6546)
  t456 = extract<63:56>(v6701)
  t457 = extract<55:48>(v6701)
  t458 = extract<47:40>(v6701)
  t459 = extract<39:32>(v6701)
  t460 = extract<31:24>(v6701)
  t461 = extract<23:16>(v6701)
  t462 = extract<15:8>(v6701)
  t463 = extract<63:56>(v6880)
  t464 = extract<55:48>(v6880)
  t465 = extract<47:40>(v6880)
  t466 = extract<39:32>(v6880)
  t467 = extract<31:24>(v6880)
  t468 = extract<23:16>(v6880)
  t469 = extract<15:8>(v6880)
  t470 = extract<63:56>(v6822)
  t471 = extract<55:48>(v6822)
  t472 = extract<47:40>(v6822)
  t473 = extract<39:32>(v6822)
  t474 = extract<31:24>(v6822)
  t475 = extract<23:16>(v6822)
  t476 = extract<15:8>(v6822)
  t477 = (((v6876 == 0) ? 0x1 : 0x0) & 0xfc)
  t478 = zext<?>(v6933)
  t479 = extract<63:56>(v6950)
  t480 = extract<55:48>(v6950)
  t481 = extract<47:40>(v6950)
  t482 = extract<39:32>(v6950)
  t483 = extract<31:24>(v6950)
  t484 = extract<23:16>(v6950)
  t485 = extract<15:8>(v6950)
  t486 = extract<63:56>(v6985)
  t487 = extract<55:48>(v6985)
  t488 = extract<47:40>(v6985)
  t489 = extract<39:32>(v6985)
  t490 = extract<31:24>(v6985)
  t491 = extract<23:16>(v6985)
  t492 = extract<15:8>(v6985)
  t493 = extract<63:56>(v7020)
  t494 = extract<55:48>(v7020)
  t495 = extract<47:40>(v7020)
  t496 = extract<39:32>(v7020)
  t497 = extract<31:24>(v7020)
  t498 = extract<23:16>(v7020)
  t499 = extract<15:8>(v7020)
  t500 = extract<63:56>(v7049)
  t501 = extract<55:48>(v7049)
  t502 = extract<47:40>(v7049)
  t503 = extract<39:32>(v7049)
  t504 = extract<31:24>(v7049)
  t505 = extract<23:16>(v7049)
  t506 = extract<15:8>(v7049)
  t507 = extract<31:0>(v7072)
  t508 = extract<63:56>(v7095)
  t509 = extract<55:48>(v7095)
  t510 = extract<47:40>(v7095)
  t511 = extract<39:32>(v7095)
  t512 = extract<31:24>(v7095)
  t513 = extract<23:16>(v7095)
  t514 = extract<15:8>(v7095)
  t515 = extract<63:56>(v7130)
  t516 = extract<55:48>(v7130)
  t517 = extract<47:40>(v7130)
  t518 = extract<39:32>(v7130)
  t519 = extract<31:24>(v7130)
  t520 = extract<23:16>(v7130)
  t521 = extract<15:8>(v7130)
  t522 = extract<63:56>(v7159)
  t523 = extract<55:48>(v7159)
  t524 = extract<47:40>(v7159)
  t525 = extract<39:32>(v7159)
  t526 = extract<31:24>(v7159)
  t527 = extract<23:16>(v7159)
  t528 = extract<15:8>(v7159)
  t529 = extract<63:56>(v7277)
  t530 = extract<55:48>(v7277)
  t531 = extract<47:40>(v7277)
  t532 = extract<39:32>(v7277)
  t533 = extract<31:24>(v7277)
  t534 = extract<23:16>(v7277)
  t535 = extract<15:8>(v7277)
  t536 = extract<63:56>(v7314)
  t537 = extract<55:48>(v7314)
  t538 = extract<47:40>(v7314)
  t539 = extract<39:32>(v7314)
  t540 = extract<31:24>(v7314)
  t541 = extract<23:16>(v7314)
  t542 = extract<15:8>(v7314)
  t543 = extract<63:56>(v7349)
  t544 = extract<55:48>(v7349)
  t545 = extract<47:40>(v7349)
  t546 = extract<39:32>(v7349)
  t547 = extract<31:24>(v7349)
  t548 = extract<23:16>(v7349)
  t549 = extract<15:8>(v7349)
  t550 = extract<63:56>(v7440)
  t551 = extract<55:48>(v7440)
  t552 = extract<47:40>(v7440)
  t553 = extract<39:32>(v7440)
  t554 = extract<31:24>(v7440)
  t555 = extract<23:16>(v7440)
  t556 = extract<15:8>(v7440)
  t557 = extract<63:56>(v7556)
  t558 = extract<55:48>(v7556)
  t559 = extract<47:40>(v7556)
  t560 = extract<39:32>(v7556)
  t561 = extract<31:24>(v7556)
  t562 = extract<23:16>(v7556)
  t563 = extract<15:8>(v7556)
  t564 = extract<63:56>(v7707)
  t565 = extract<55:48>(v7707)
  t566 = extract<47:40>(v7707)
  t567 = extract<39:32>(v7707)
  t568 = extract<31:24>(v7707)
  t569 = extract<23:16>(v7707)
  t570 = extract<15:8>(v7707)
  t571 = extract<63:56>(v7882)
  t572 = extract<55:48>(v7882)
  t573 = extract<47:40>(v7882)
  t574 = extract<39:32>(v7882)
  t575 = extract<31:24>(v7882)
  t576 = extract<23:16>(v7882)
  t577 = extract<15:8>(v7882)
  t578 = extract<63:56>(v7912)
  t579 = extract<55:48>(v7912)
  t580 = extract<47:40>(v7912)
  t581 = extract<39:32>(v7912)
  t582 = extract<31:24>(v7912)
  t583 = extract<23:16>(v7912)
  t584 = extract<15:8>(v7912)
  t585 = extract<7:0>(v8053)
  t586 = (0x2 * extract<7:0>(v8053))
  t587 = (0x3 * extract<7:0>(v8053))
  t588 = (0x4 * extract<7:0>(v8053))
  t589 = (0x5 * extract<7:0>(v8053))
  t590 = (0x6 * extract<7:0>(v8053))
  t591 = (0x7 * extract<7:0>(v8053))
  t592 = (0x8 * extract<7:0>(v8053))
  t593 = (0x9 * extract<7:0>(v8053))
  t594 = (0xa * extract<7:0>(v8053))
  t595 = (0xb * extract<7:0>(v8053))
  t596 = (0xc * extract<7:0>(v8053))
  t597 = (0xd * extract<7:0>(v8053))
  t598 = (0xe * extract<7:0>(v8053))
  t599 = (0xf * extract<7:0>(v8053))
  t600 = (0x10 * extract<7:0>(v8053))
  t601 = (0x11 * extract<7:0>(v8053))
  t602 = (0x12 * extract<7:0>(v8053))
  t603 = (0x13 * extract<7:0>(v8053))
  t604 = (0x14 * extract<7:0>(v8053))
  t605 = (0x15 * extract<7:0>(v8053))
  t606 = (0x16 * extract<7:0>(v8053))
  t607 = (0x17 * extract<7:0>(v8053))
  t608 = (0x18 * extract<7:0>(v8053))
  t609 = (0x19 * extract<7:0>(v8053))
  t610 = (0x1a * extract<7:0>(v8053))
  t611 = (0x1b * extract<7:0>(v8053))
  t612 = (0x1c * extract<7:0>(v8053))
  t613 = (0x1d * extract<7:0>(v8053))
  t614 = (0x1e * extract<7:0>(v8053))
  t615 = (0x1f * extract<7:0>(v8053))
  t616 = (0x20 * extract<7:0>(v8053))
  t617 = (0x21 * extract<7:0>(v8053))
  t618 = (0x22 * extract<7:0>(v8053))
  t619 = (0x23 * extract<7:0>(v8053))
  t620 = (0x24 * extract<7:0>(v8053))
  t621 = (0x25 * extract<7:0>(v8053))
  t622 = (0x26 * extract<7:0>(v8053))
  t623 = (0x27 * extract<7:0>(v8053))
  t624 = (0x28 * extract<7:0>(v8053))
  t625 = (0x29 * extract<7:0>(v8053))
  t626 = (0x2a * extract<7:0>(v8053))
  t627 = (0x2b * extract<7:0>(v8053))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421c8604: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bdfd4e: mov rbp, rsp
    rbp = v2770;

    // 0x141bdfd58: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141bdfd60: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141bdfda2: mov rcx, rdi
    rcx = v2840;

    // 0x141bdfdb5: imul rdx, rax
    rdx = v2860;

    // 0x141bdfdfe: mov r14, r13
    r14 = v2910;

    // 0x141bdfe23: mov r11, r8
    r11 = v2996;

    // 0x141bdfe5c: mov r10, r8
    r10 = v3055;

    // 0x141bdfe76: imul r10, rax
    r10 = v3107;

    // 0x141bdfe7a: mov rdx, rax
    rdx = v2836;

    // 0x141bdfeb4: imul r11, rsi
    r11 = v3178;

    // 0x141bdfee4: add rcx, r8
    rcx = v3252;

    // 0x141bdff0c: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141bdff2e: imul r9, rdx
    r9 = v3343;

    // 0x141bdff65: mov rdx, rsi
    rdx = v3149;

    // 0x141bdff6c: imul r10, rsi
    r10 = v3382;

    // 0x141bdff7f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2910;

    // 0x141bdff9e: mov r9, rdi
    r9 = v3484;

    // 0x141bdffe2: mov rdx, rcx
    rdx = v3576;

    // 0x141bdffec: imul rdx, r11
    rdx = v3580;

    // 0x141bdfff7: mov r8, r10
    r8 = v3454;

    // 0x141be003b: mov rax, rcx
    rax = v3576;

    // 0x141be003e: mov rbx, rcx
    rbx = v3576;

    // 0x141be0044: imul rax, r11
    rax = v3717;

    // 0x141be007d: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141be0085: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141be009d: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141be00a9: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141be00b8: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141be00c4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141be00d0: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141be00df: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141be00ee: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141be00fd: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141be010c: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141be011b: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141be0134: mov rax, qword ptr [rbp - 0xa8]
    rax = v2880;

    // 0x141be0157: mov rax, rbx
    rax = v3715;

    // 0x141be015d: imul rax, r11
    rax = v4038;

    // 0x141be0171: mov r9, r8
    r9 = v3605;

    // 0x141be0187: mov rsi, rax
    rsi = v4102;

    // 0x141be01a5: mov r8, r15
    r8 = v4009;

    // 0x141be01ae: mov rax, rbx
    rax = v3715;

    // 0x141be01b4: imul rax, r11
    rax = v4176;

    // 0x141be01c5: mov rdi, r9
    rdi = v4074;

    // 0x141be01d7: mov rsi, rax
    rsi = v4229;

    // 0x141be01fb: mov rax, rbx
    rax = v3715;

    // 0x141be0201: imul rax, r11
    rax = v4301;

    // 0x141be0211: mov r10, rdi
    r10 = v4203;

    // 0x141be0223: mov rsi, rax
    rsi = v4360;

    // 0x141be0247: mov rax, rbx
    rax = v3715;

    // 0x141be024d: imul rax, r11
    rax = v4432;

    // 0x141be025c: mov rsi, r10
    rsi = v4334;

    // 0x141be026c: mov r10, rax
    r10 = v4491;

    // 0x141be029b: mov rdx, rbx
    rdx = v3715;

    // 0x141be029e: mov rcx, rbx
    rcx = v3715;

    // 0x141be02a4: imul rcx, r11
    rcx = v4582;

    // 0x141be02b6: mov rax, r14
    rax = v4622;

    // 0x141be02db: mov rax, rdx
    rax = v4578;

    // 0x141be02e1: imul rax, r11
    rax = v4700;

    // 0x141be02f3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3896;

    // 0x141be02f7: mov r11, rdx
    r11 = v4725;

    // 0x141be02fa: xor r11, rax
    r11 = v4723;

    // 0x141be0301: mov rcx, r11
    rcx = v4736;

    // 0x141be0308: mov r14, r11
    r14 = v4736;

    // 0x141be0315: mov r11, rdx
    r11 = v4725;

    // 0x141be0318: mov r10, rdx
    r10 = v4725;

    // 0x141be0325: xor r11, rbx
    r11 = v4776;

    // 0x141be032c: mov rcx, r11
    rcx = v4785;

    // 0x141be0333: mov rdx, r11
    rdx = v4785;

    // 0x141be0348: mov r8, rdx
    r8 = v4825;

    // 0x141be034b: mov rax, r10
    rax = v4774;

    // 0x141be0358: xor rax, r11
    rax = v4833;

    // 0x141be035f: mov rcx, rax
    rcx = v4842;

    // 0x141be0366: mov rbx, rax
    rbx = v4842;

    // 0x141be0387: mov rax, r10
    rax = v4774;

    // 0x141be0394: xor rax, rbx
    rax = v4900;

    // 0x141be039b: mov rcx, rax
    rcx = v4909;

    // 0x141be03a2: mov r11, rax
    r11 = v4909;

    // 0x141be03e2: mov rdx, r10
    rdx = v4774;

    // 0x141be03ef: xor rdx, r8
    rdx = v5011;

    // 0x141be03f6: mov rcx, rdx
    rcx = v5020;

    // 0x141be03fd: mov rax, rdx
    rax = v5020;

    // 0x141be0411: mov r13, qword ptr [rbp - 0x18]
    r13 = v3264;

    // 0x141be0415: mov r10, qword ptr [rbp - 0x98]
    r10 = v3433;

    // 0x141be0439: mov rax, qword ptr [rbp - 0x90]
    rax = v3549;

    // 0x141be0440: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3590;

    // 0x141be0447: mov rax, qword ptr [rcx + rax]
    rax = v3857;

    // 0x141be0452: mov rax, qword ptr [rbp - 0x78]
    rax = v3695;

    // 0x141be0456: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3725;

    // 0x141be045a: mov rax, qword ptr [rcx + rax]
    rax = v3857;

    // 0x141be0465: mov rax, qword ptr [rbp - 0x68]
    rax = v4018;

    // 0x141be0469: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4046;

    // 0x141be046d: mov rax, qword ptr [rcx + rax]
    rax = v3857;

    // 0x141be0478: mov rax, qword ptr [rbp - 0x58]
    rax = v4184;

    // 0x141be047c: mov rax, qword ptr [rax + r12]
    rax = v3857;

    // 0x141be0484: mov rax, qword ptr [rbp - 0x50]
    rax = v4309;

    // 0x141be0488: mov rax, qword ptr [rax + r15]
    rax = v3857;

    // 0x141be0490: mov rax, qword ptr [rbp - 0x48]
    rax = v4440;

    // 0x141be0494: mov rax, qword ptr [rax + r9]
    rax = v3857;

    // 0x141be049c: mov rax, qword ptr [rbp - 0x40]
    rax = v4590;

    // 0x141be04a0: mov rax, qword ptr [rax + rdi]
    rax = v3857;

    // 0x141be04a8: mov rax, qword ptr [rbp - 0x38]
    rax = v4708;

    // 0x141be04ac: mov rcx, qword ptr [rax + rsi]
    rcx = v3857;

    // 0x141be04b3: mov rdi, rdx
    rdi = v5216;

    // 0x141be04c0: mov rsi, rcx
    rsi = v5214;

    // 0x141be04c3: mov r8, rcx
    r8 = v5214;

    // 0x141be04c6: xor rsi, rax
    rsi = t1;

    // 0x141be04c9: imul rsi, rax
    rsi = t2;

    // 0x141be04cd: mov rcx, rsi
    rcx = v5233;

    // 0x141be04d0: shr rcx, 0x3c
    rcx = t3;

    // 0x141be04d4: mov rdx, rsi
    rdx = v5233;

    // 0x141be04d7: shr rdx, 0x20
    rdx = t4;

    // 0x141be04db: shr rdx, cl
    rdx = t5;

    // 0x141be04e0: mov r10, rdi
    r10 = v5262;

    // 0x141be04e7: xor rdx, rsi
    rdx = t6;

    // 0x141be04ea: imul rdx, rax
    rdx = t7;

    // 0x141be04f8: mov rdi, r8
    rdi = v5224;

    // 0x141be04fb: xor rdi, rsi
    rdi = t8;

    // 0x141be04fe: imul rdi, rsi
    rdi = t9;

    // 0x141be0502: mov rcx, rdi
    rcx = v5304;

    // 0x141be0505: shr rcx, 0x3c
    rcx = t10;

    // 0x141be0509: mov rax, rdi
    rax = v5304;

    // 0x141be050c: shr rax, 0x20
    rax = t11;

    // 0x141be0510: shr rax, cl
    rax = t12;

    // 0x141be0513: xor rax, rdi
    rax = t13;

    // 0x141be0516: imul rax, rsi
    rax = t14;

    // 0x141be051a: xor rdx, rax
    rdx = t15;

    // 0x141be0527: mov rdi, r8
    rdi = v5224;

    // 0x141be052a: mov r9, r8
    r9 = v5224;

    // 0x141be052d: xor rdi, rsi
    rdi = t16;

    // 0x141be0530: imul rdi, rsi
    rdi = t17;

    // 0x141be0534: mov rcx, rdi
    rcx = v5364;

    // 0x141be0537: shr rcx, 0x3c
    rcx = t18;

    // 0x141be053b: mov r8, rdi
    r8 = v5364;

    // 0x141be053e: shr r8, 0x20
    r8 = t19;

    // 0x141be0542: shr r8, cl
    r8 = t20;

    // 0x141be054f: xor rcx, rdx
    rcx = t21;

    // 0x141be0552: mov rbx, rcx
    rbx = v5395;

    // 0x141be0559: xor r8, rdi
    r8 = t22;

    // 0x141be055c: imul r8, rsi
    r8 = t23;

    // 0x141be0560: xor r8, rax
    r8 = t24;

    // 0x141be056d: xor rdx, r8
    rdx = t25;

    // 0x141be0578: mov r10, qword ptr [rbp - 0x28]
    r10 = v2836;

    // 0x141be057f: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2794;

    // 0x141be0593: sub rsi, r11
    rsi = v5470;

    // 0x141be059d: imul rsi, rcx
    rsi = v5472;

    // 0x141be05a1: mov rcx, rbx
    rcx = v5402;

    // 0x141be05a4: or rcx, rdx
    rcx = t26;

    // 0x141be05a7: sete r8b
    r8 = t27;

    // 0x141be05b5: mov rdi, r9
    rdi = v5355;

    // 0x141be05b8: mov r14, r9
    r14 = v5355;

    // 0x141be05bf: xor rdi, rdx
    rdi = t28;

    // 0x141be05c2: imul rdi, rdx
    rdi = t29;

    // 0x141be05c6: mov rcx, rdi
    rcx = v5532;

    // 0x141be05c9: shr rcx, 0x3c
    rcx = t30;

    // 0x141be05cd: mov r9, rdi
    r9 = v5532;

    // 0x141be05d0: shr r9, 0x20
    r9 = t31;

    // 0x141be05d4: shr r9, cl
    r9 = t32;

    // 0x141be05d7: and r8b, r10b
    r8 = t33;

    // 0x141be05da: xor r9, rdi
    r9 = t34;

    // 0x141be05dd: imul r9, rdx
    r9 = t35;

    // 0x141be05e1: xor r9, rax
    r9 = t36;

    // 0x141be05f0: xor rdx, r9
    rdx = t37;

    // 0x141be05fa: sete cl
    rcx = t38;

    // 0x141be05fd: mov rdx, rcx
    rdx = v5613;

    // 0x141be060a: mov r10, r14
    r10 = v5512;

    // 0x141be060d: xor r10, r9
    r10 = t39;

    // 0x141be0610: imul r10, r9
    r10 = t40;

    // 0x141be0614: mov rcx, r10
    rcx = v5628;

    // 0x141be0617: shr rcx, 0x3c
    rcx = t41;

    // 0x141be061b: mov rdi, r10
    rdi = v5628;

    // 0x141be061e: shr rdi, 0x20
    rdi = t42;

    // 0x141be0622: shr rdi, cl
    rdi = t43;

    // 0x141be0625: movzx ecx, r8b
    rcx = t44;

    // 0x141be0629: and edx, ecx
    rdx = t45;

    // 0x141be062f: xor rdi, r10
    rdi = t46;

    // 0x141be0632: imul rdi, r9
    rdi = t47;

    // 0x141be0636: xor rdi, rax
    rdi = t48;

    // 0x141be063d: add rsi, r11
    rsi = v5493;

    // 0x141be0640: mov rax, rdi
    rax = v5691;

    // 0x141be0643: sub rax, rsi
    rax = t49;

    // 0x141be0650: add r10, rax
    r10 = t50;

    // 0x141be0653: imul r10, rdx
    r10 = t51;

    // 0x141be0657: add r10, rsi
    r10 = t52;

    // 0x141be065a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3896;

    // 0x141be065e: mov r9, rdx
    r9 = v5749;

    // 0x141be066b: xor r9, rsi
    r9 = v5753;

    // 0x141be0672: mov rcx, r9
    rcx = v5762;

    // 0x141be0679: mov rax, r9
    rax = v5762;

    // 0x141be0683: mov r11, rdx
    r11 = v5749;

    // 0x141be0690: xor r11, r14
    r11 = v5793;

    // 0x141be0697: mov rcx, r11
    rcx = v5802;

    // 0x141be069e: mov r8, r11
    r8 = v5802;

    // 0x141be06c6: mov rax, rdx
    rax = v5749;

    // 0x141be06c9: mov rdi, rdx
    rdi = v5749;

    // 0x141be06d6: xor rax, rsi
    rax = v5873;

    // 0x141be06dd: mov rcx, rax
    rcx = v5882;

    // 0x141be06e4: mov r11, rax
    r11 = v5882;

    // 0x141be0705: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3149;

    // 0x141be0718: sub r14, r10
    r14 = t53;

    // 0x141be0725: imul r14, rcx
    r14 = v5951;

    // 0x141be0730: mov rax, rdi
    rax = v5871;

    // 0x141be073d: xor rax, r11
    rax = v5987;

    // 0x141be0744: mov rcx, rax
    rcx = v5996;

    // 0x141be074b: mov r15, rax
    r15 = v5996;

    // 0x141be0774: mov r15, rdi
    r15 = v5871;

    // 0x141be0781: xor r15, r12
    r15 = v6071;

    // 0x141be0788: mov rcx, r15
    rcx = v6080;

    // 0x141be078f: mov r11, r15
    r11 = v6080;

    // 0x141be07a9: sub r11, r10
    r11 = t54;

    // 0x141be07ac: sub r11, r14
    r11 = t55;

    // 0x141be07b9: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3883;

    // 0x141be07bd: mov r15, rsi
    r15 = v6154;

    // 0x141be07c0: xor r15, r8
    r15 = t56;

    // 0x141be07c3: imul r15, r8
    r15 = t57;

    // 0x141be07c7: mov rcx, r15
    rcx = v6165;

    // 0x141be07ca: shr rcx, 0x3c
    rcx = t58;

    // 0x141be07ce: mov r12, r15
    r12 = v6165;

    // 0x141be07d1: shr r12, 0x20
    r12 = t59;

    // 0x141be07d5: shr r12, cl
    r12 = t60;

    // 0x141be07e2: add r9, r11
    r9 = t61;

    // 0x141be07e5: xor r12, r15
    r12 = t62;

    // 0x141be07e8: imul r12, r8
    r12 = t63;

    // 0x141be07f6: mov r11, rsi
    r11 = v6154;

    // 0x141be07f9: xor r11, r8
    r11 = t64;

    // 0x141be07fc: imul r11, r8
    r11 = t65;

    // 0x141be0800: mov rcx, r11
    rcx = v6226;

    // 0x141be0803: shr rcx, 0x3c
    rcx = t66;

    // 0x141be0807: mov r15, r11
    r15 = v6226;

    // 0x141be080a: shr r15, 0x20
    r15 = t67;

    // 0x141be080e: shr r15, cl
    r15 = t68;

    // 0x141be0811: xor r15, r11
    r15 = t69;

    // 0x141be0814: imul r15, r8
    r15 = t70;

    // 0x141be0818: xor r15, r12
    r15 = t71;

    // 0x141be0825: xor r8, r15
    r8 = t72;

    // 0x141be0832: mov r13, rsi
    r13 = v6154;

    // 0x141be0835: xor r13, r15
    r13 = t73;

    // 0x141be0838: imul r13, r15
    r13 = t74;

    // 0x141be083c: mov rcx, r13
    rcx = v6293;

    // 0x141be083f: shr rcx, 0x3c
    rcx = t75;

    // 0x141be0843: mov r11, r13
    r11 = v6293;

    // 0x141be0846: shr r11, 0x20
    r11 = t76;

    // 0x141be084a: shr r11, cl
    r11 = t77;

    // 0x141be084d: xor r11, r13
    r11 = t78;

    // 0x141be0850: imul r11, r15
    r11 = t79;

    // 0x141be0854: xor r11, r12
    r11 = t80;

    // 0x141be0861: mov rax, rsi
    rax = v6154;

    // 0x141be0864: xor rax, r15
    rax = t81;

    // 0x141be0867: imul rax, r15
    rax = t82;

    // 0x141be086b: mov rcx, rax
    rcx = v6351;

    // 0x141be086e: shr rcx, 0x3c
    rcx = t83;

    // 0x141be0872: mov r13, rax
    r13 = v6351;

    // 0x141be0875: shr r13, 0x20
    r13 = t84;

    // 0x141be0879: shr r13, cl
    r13 = t85;

    // 0x141be0886: xor rcx, r11
    rcx = t86;

    // 0x141be0889: or rcx, r8
    rcx = t87;

    // 0x141be088c: xor r13, rax
    r13 = t88;

    // 0x141be088f: imul r13, r15
    r13 = t89;

    // 0x141be0893: xor r13, r12
    r13 = t90;

    // 0x141be08a0: xor rax, r13
    rax = t91;

    // 0x141be08a7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3207;

    // 0x141be08b1: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2794;

    // 0x141be08bb: lea r8, [r14 + r9]
    r8 = v5972;

    // 0x141be08bf: add r8, r10
    r8 = t92;

    // 0x141be08cc: sub r13, r8
    r13 = t93;

    // 0x141be08db: or rax, rcx
    rax = t94;

    // 0x141be08e4: sete r11b
    r11 = t95;

    // 0x141be08f5: mov rdx, rsi
    rdx = v6154;

    // 0x141be08f8: xor rdx, rax
    rdx = t96;

    // 0x141be08fb: imul rdx, rax
    rdx = t97;

    // 0x141be08ff: mov rcx, rdx
    rcx = v6506;

    // 0x141be0902: shr rcx, 0x3c
    rcx = t98;

    // 0x141be0906: mov rsi, rdx
    rsi = v6506;

    // 0x141be0909: shr rsi, 0x20
    rsi = t99;

    // 0x141be090d: shr rsi, cl
    rsi = t100;

    // 0x141be0910: xor rsi, rdx
    rsi = t101;

    // 0x141be0913: imul rsi, rax
    rsi = t102;

    // 0x141be0917: xor rsi, r12
    rsi = t103;

    // 0x141be0921: mov rax, rsi
    rax = v6546;

    // 0x141be0924: sub rax, r10
    rax = t104;

    // 0x141be0927: sub rax, r14
    rax = t105;

    // 0x141be092a: sub rax, r9
    rax = v6574;

    // 0x141be092d: sub rax, r13
    rax = v6582;

    // 0x141be093a: add rcx, rax
    rcx = t106;

    // 0x141be093d: add r8, qword ptr [rbp - 0x30]
    r8 = t107;

    // 0x141be0941: add r8, r13
    r8 = v6608;

    // 0x141be094f: add r8, rcx
    r8 = v6616;

    // 0x141be0952: or rbx, qword ptr [rbp - 0xd8]
    rbx = v5959;

    // 0x141be097d: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3831;

    // 0x141be0984: imul rax, r9
    rax = t108;

    // 0x141be0988: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3844;

    // 0x141be098f: sub r9, rdx
    r9 = t109;

    // 0x141be0992: mov r12, qword ptr [rbp - 0x38]
    r12 = v5262;

    // 0x141be0996: mov r10, r12
    r10 = v6691;

    // 0x141be099d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5480;

    // 0x141be09a1: or rdi, qword ptr [rbp - 0x28]
    rdi = t110;

    // 0x141be09a9: lea rsi, [r10 + rdx]
    rsi = v6681;

    // 0x141be09ad: sub rax, rsi
    rax = t111;

    // 0x141be09b0: imul rax, rdi
    rax = t112;

    // 0x141be09b4: xor rcx, qword ptr [rbp - 0xc8]
    rcx = t113;

    // 0x141be09bb: sub rcx, rsi
    rcx = t114;

    // 0x141be09be: add rsi, rax
    rsi = t115;

    // 0x141be09c1: sub rcx, rax
    rcx = t116;

    // 0x141be09c4: add rax, r10
    rax = v6729;

    // 0x141be09c7: sub r9, rax
    r9 = t117;

    // 0x141be09ce: imul rcx, rbx
    rcx = v6756;

    // 0x141be09d2: add rsi, rcx
    rsi = t118;

    // 0x141be09d5: sub r9, rcx
    r9 = t119;

    // 0x141be09d8: or r11, qword ptr [rbp - 0x20]
    r11 = v6460;

    // 0x141be09e0: add r9, rsi
    r9 = v6795;

    // 0x141be09e3: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5595;

    // 0x141be09ea: or rcx, qword ptr [rbp - 0x40]
    rcx = t120;

    // 0x141be09f4: mov r10, qword ptr [rbp - 0x50]
    r10 = v5169;

    // 0x141be09f8: sub rdx, r10
    rdx = t121;

    // 0x141be09fb: mov rsi, rbx
    rsi = v6647;

    // 0x141be09fe: or rsi, r11
    rsi = v6853;

    // 0x141be0a01: mov al, byte ptr [rbp - 1]
    rax = t122;

    // 0x141be0a07: or rcx, qword ptr [rbp - 0x48]
    rcx = t123;

    // 0x141be0a15: lea rdi, [r15 + r8 + 0x27cb7]
    rdi = t124;

    // 0x141be0a24: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x141be0a32: setne bl
    rbx = t125;

    // 0x141be0a35: or bl, al
    rbx = t125;

    // 0x141be0a37: and bl, r14b
    rbx = t126;

    // 0x141be0a3a: movzx r14d, bl
    r14 = t127;

    // 0x141be0a3e: or r14, rsi
    r14 = t128;

    // 0x141be0a41: mov rax, rdx
    rax = v6845;

    // 0x141be0a44: imul rax, r14
    rax = t129;

    // 0x141be0a48: add rax, r10
    rax = t130;

    // 0x141be0a4f: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3857;

    // 0x141be0a56: mov rax, qword ptr [rbp - 0x58]
    rax = v5199;

    // 0x141be0a5a: sub r8, rax
    r8 = t131;

    // 0x141be0a5d: imul r8, r14
    r8 = t132;

    // 0x141be0a61: add r8, rax
    r8 = t133;

    // 0x141be0a68: mov rax, qword ptr [rbp - 0x100]
    rax = v3870;

    // 0x141be0a6f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5154;

    // 0x141be0a73: sub rax, rdx
    rax = t134;

    // 0x141be0a76: imul rax, r14
    rax = t135;

    // 0x141be0a7a: add rax, rdx
    rax = t136;

    // 0x141be0a96: imul r8, r14
    r8 = t137;

    // 0x141be0a9a: add r8, qword ptr [rbp - 0xc0]
    r8 = t138;

    // 0x141be0ab2: mov r13, qword ptr [rbp - 0x108]
    r13 = v3922;

    // 0x141be0ab9: imul r8, r13
    r8 = t139;

    // 0x141be0abd: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3896;

    // 0x141be0ac1: mov r9, rdi
    r9 = v7076;

    // 0x141be0ac4: mov ebx, r8d
    rbx = t140;

    // 0x141be0ac7: sub r9, rbx
    r9 = t141;

    // 0x141be0aca: imul r9, r14
    r9 = t142;

    // 0x141be0ace: add r9, rbx
    r9 = t143;

    // 0x141be0ad8: mov rax, qword ptr [rbp - 0x110]
    rax = v3909;

    // 0x141be0adf: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5184;

    // 0x141be0ae3: sub rax, rdx
    rax = t144;

    // 0x141be0ae6: imul rax, r14
    rax = t145;

    // 0x141be0aea: add rax, rdx
    rax = t146;

    // 0x141be0afe: imul r9, r13
    r9 = t147;

    // 0x141be0b02: imul r9, r14
    r9 = t148;

    // 0x141be0b06: add r9, r8
    r9 = t149;

    // 0x141be0b13: mov r10, qword ptr [rbp - 0x118]
    r10 = v3935;

    // 0x141be0b1a: sub r10, r8
    r10 = v7180;

    // 0x141be0b1d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6701;

    // 0x141be0b21: mov r9, rdx
    r9 = v7190;

    // 0x141be0b24: mov rbx, r12
    rbx = v6691;

    // 0x141be0b27: or r9, r12
    r9 = v7192;

    // 0x141be0b40: mov rax, qword ptr [rbp - 0x88]
    rax = v5122;

    // 0x141be0b47: sub rax, r8
    rax = v7217;

    // 0x141be0b4a: add r8, rbx
    r8 = v7213;

    // 0x141be0b4d: sub rax, rbx
    rax = v7219;

    // 0x141be0b50: sub r10, rbx
    r10 = v7182;

    // 0x141be0b53: imul rax, rdx
    rax = t150;

    // 0x141be0b57: mov rdi, rdx
    rdi = v7190;

    // 0x141be0b5a: add r8, rax
    r8 = v7251;

    // 0x141be0b5d: sub r10, rax
    r10 = t151;

    // 0x141be0b60: imul r10, rsi
    r10 = v7265;

    // 0x141be0b64: add r10, r8
    r10 = t152;

    // 0x141be0b67: mov rax, rcx
    rax = v6893;

    // 0x141be0b71: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3948;

    // 0x141be0b78: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5105;

    // 0x141be0b7f: sub rsi, rcx
    rsi = t153;

    // 0x141be0b82: imul rsi, r14
    rsi = t154;

    // 0x141be0b86: add rsi, rcx
    rsi = t155;

    // 0x141be0b90: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3961;

    // 0x141be0b97: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5139;

    // 0x141be0b9e: sub rsi, rcx
    rsi = t156;

    // 0x141be0ba1: imul rsi, r14
    rsi = t157;

    // 0x141be0ba5: add rsi, rcx
    rsi = t158;

    // 0x141be0baf: mov r10, rax
    r10 = v7285;

    // 0x141be0bb2: mov rax, qword ptr [rbp - 0xd0]
    rax = v3857;

    // 0x141be0bb9: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3974;

    // 0x141be0bc0: sub rbx, rax
    rbx = t159;

    // 0x141be0bc3: mov r8, r13
    r8 = v7070;

    // 0x141be0bc6: sub r8, rax
    r8 = t160;

    // 0x141be0bc9: imul r9, rbx
    r9 = t161;

    // 0x141be0bcd: lea rsi, [r9 + rax]
    rsi = t162;

    // 0x141be0bd1: sub r8, r9
    r8 = t163;

    // 0x141be0bd4: sub rbx, r9
    rbx = t164;

    // 0x141be0bd7: mov r13, qword ptr [rbp - 0x80]
    r13 = v6647;

    // 0x141be0bdb: imul r8, r13
    r8 = v7398;

    // 0x141be0bdf: add rsi, r8
    rsi = t165;

    // 0x141be0be2: sub rbx, r8
    rbx = t166;

    // 0x141be0be9: add rbx, rsi
    rbx = v7420;

    // 0x141be0bf3: mov rax, qword ptr [rbp - 0x30]
    rax = v3818;

    // 0x141be0bf7: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4965;

    // 0x141be0c01: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5355;

    // 0x141be0c05: sub rdx, rcx
    rdx = t167;

    // 0x141be0c12: add rsi, rdx
    rsi = t168;

    // 0x141be0c15: imul rsi, rdi
    rsi = t169;

    // 0x141be0c23: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2794;

    // 0x141be0c30: sub r8, rsi
    r8 = t170;

    // 0x141be0c3d: add r9, r8
    r9 = t171;

    // 0x141be0c40: add rsi, rcx
    rsi = t172;

    // 0x141be0c4d: add r8, rsi
    r8 = t173;

    // 0x141be0c54: mov rcx, r11
    rcx = v6811;

    // 0x141be0c57: add r8, r9
    r8 = v7542;

    // 0x141be0c6e: mov r14, qword ptr [rbp - 0x138]
    r14 = v3312;

    // 0x141be0c9a: add rax, qword ptr [rbp - 0xb0]
    rax = t174;

    // 0x141be0ca1: sub rax, rbx
    rax = v7626;

    // 0x141be0cae: add r11, rax
    r11 = t175;

    // 0x141be0cb9: add rbx, rsi
    rbx = v7577;

    // 0x141be0cc9: add rsi, r11
    rsi = v7666;

    // 0x141be0cdd: add rsi, qword ptr [rbp - 0x78]
    rsi = t176;

    // 0x141be0ce1: imul rsi, qword ptr [rbp - 0x28]
    rsi = t177;

    // 0x141be0ce6: add r8, rsi
    r8 = t178;

    // 0x141be0cfa: add rsi, r12
    rsi = v7726;

    // 0x141be0cfd: imul rsi, rdi
    rsi = t179;

    // 0x141be0d01: sub r12, rsi
    r12 = t180;

    // 0x141be0d0e: add rdi, r12
    rdi = t181;

    // 0x141be0d11: imul rdi, r13
    rdi = v7750;

    // 0x141be0d15: sub r12, rdi
    r12 = t182;

    // 0x141be0d22: add rdx, r12
    rdx = t183;

    // 0x141be0d29: add r15, r14
    r15 = v7584;

    // 0x141be0d2c: add r15, rsi
    r15 = t184;

    // 0x141be0d2f: add r15, rdi
    r15 = t185;

    // 0x141be0d32: add r15, rdx
    r15 = v7800;

    // 0x141be0d3f: add rcx, r15
    rcx = t186;

    // 0x141be0d42: add rcx, qword ptr [rbp - 0xa0]
    rcx = t187;

    // 0x141be0d49: mov r12, r10
    r12 = v7368;

    // 0x141be0d53: pop rbp
    rbp = v2057;

    // 0x1403a330a: mov rsp, r12
    rsp = v7834;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6822;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6950;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6985;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7020;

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
    rax = v7095;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7130;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7159;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7277;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7314;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7349;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7440;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7862;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v7862;

    // 0x140016112: imul r9, r8
    r9 = t188;

    // 0x140016116: mov r10, r9
    r10 = v7978;

    // 0x140016119: shr r10, 0x20
    r10 = t189;

    // 0x14001611d: mov rcx, r9
    rcx = v7978;

    // 0x140016120: shr rcx, 0x3c
    rcx = t190;

    // 0x140016124: shr r10, cl
    r10 = t191;

    // 0x140016127: xor r10, r9
    r10 = t192;

    // 0x14001612a: imul r10, r8
    r10 = t193;

    // 0x14001612e: xor r10, rax
    r10 = t194;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t195;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t196;

    // 0x140016155: xor rcx, rax
    rcx = t197;

    // 0x140016158: xor rcx, rdx
    rcx = t198;

    // 0x140016165: imul rax, r10
    rax = t199;

    // 0x140016170: sub rdx, rax
    rdx = t200;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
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
    *(uint8_t*)0x7fff001fee77 = t208;
    *(uint8_t*)0x7fff001fee76 = t209;
    *(uint8_t*)0x7fff001fee75 = t210;
    *(uint8_t*)0x7fff001fee74 = t211;
    *(uint8_t*)0x7fff001fee73 = t212;
    *(uint8_t*)0x7fff001fee72 = t213;
    *(uint8_t*)0x7fff001fee71 = t214;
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
    *(uint8_t*)0x7fff001fee97 = t215;
    *(uint8_t*)0x7fff001fee96 = t216;
    *(uint8_t*)0x7fff001fee95 = t217;
    *(uint8_t*)0x7fff001fee94 = t218;
    *(uint8_t*)0x7fff001fee93 = t219;
    *(uint8_t*)0x7fff001fee92 = t220;
    *(uint8_t*)0x7fff001fee91 = t221;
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
    *(uint8_t*)0x7fff001feecf = t222;
    *(uint8_t*)0x7fff001feece = t223;
    *(uint8_t*)0x7fff001feecd = t224;
    *(uint8_t*)0x7fff001feecc = t225;
    *(uint8_t*)0x7fff001feecb = t226;
    *(uint8_t*)0x7fff001feeca = t227;
    *(uint8_t*)0x7fff001feec9 = t228;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001fef2f = t236;
    *(uint8_t*)0x7fff001fef2e = t237;
    *(uint8_t*)0x7fff001fef2d = t238;
    *(uint8_t*)0x7fff001fef2c = t239;
    *(uint8_t*)0x7fff001fef2b = t240;
    *(uint8_t*)0x7fff001fef2a = t241;
    *(uint8_t*)0x7fff001fef29 = t242;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t243;
    *(uint8_t*)0x7fff001fef3e = t244;
    *(uint8_t*)0x7fff001fef3d = t245;
    *(uint8_t*)0x7fff001fef3c = t246;
    *(uint8_t*)0x7fff001fef3b = t247;
    *(uint8_t*)0x7fff001fef3a = t248;
    *(uint8_t*)0x7fff001fef39 = t249;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t250;
    *(uint8_t*)0x7fff001fef46 = t251;
    *(uint8_t*)0x7fff001fef45 = t252;
    *(uint8_t*)0x7fff001fef44 = t253;
    *(uint8_t*)0x7fff001fef43 = t254;
    *(uint8_t*)0x7fff001fef42 = t255;
    *(uint8_t*)0x7fff001fef41 = t256;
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
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint8_t*)0x7fff001fef97 = t264;
    *(uint8_t*)0x7fff001fef96 = t265;
    *(uint8_t*)0x7fff001fef95 = t266;
    *(uint8_t*)0x7fff001fef94 = t267;
    *(uint8_t*)0x7fff001fef93 = t268;
    *(uint8_t*)0x7fff001fef92 = t269;
    *(uint8_t*)0x7fff001fef91 = t270;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t271;
    *(uint8_t*)0x7fff001fef9e = t272;
    *(uint8_t*)0x7fff001fef9d = t273;
    *(uint8_t*)0x7fff001fef9c = t274;
    *(uint8_t*)0x7fff001fef9b = t275;
    *(uint8_t*)0x7fff001fef9a = t276;
    *(uint8_t*)0x7fff001fef99 = t277;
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
    *(uint8_t*)0x7fff001fefb7 = t278;
    *(uint8_t*)0x7fff001fefb6 = t279;
    *(uint8_t*)0x7fff001fefb5 = t280;
    *(uint8_t*)0x7fff001fefb4 = t281;
    *(uint8_t*)0x7fff001fefb3 = t282;
    *(uint8_t*)0x7fff001fefb2 = t283;
    *(uint8_t*)0x7fff001fefb1 = t284;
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

    // 0x140392339: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421c8615: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421c8626: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bdfd4d: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bdfd7f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb0547ea03b5e21bb;

    // 0x141bdfd82: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141bdfd92: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb0547ea03b5e21bc;

    // 0x141bdfdbf: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v2880;

    // 0x141bdfded: mov dword ptr [rbp - 0x30], r8d
    *(uint32_t*)0x7fff001fee00 = 0x2bd000;

    // 0x141bdfe01: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x3b;
    *(uint8_t*)0x7fff001fed76 = 0x56;
    *(uint8_t*)0x7fff001fed75 = 0x32;
    *(uint8_t*)0x7fff001fed74 = 0x29;
    *(uint8_t*)0x7fff001fed73 = 0x5a;
    *(uint8_t*)0x7fff001fed72 = 0x6b;
    *(uint8_t*)0x7fff001fed71 = 0xd0;
    *(uint64_t*)0x7fff001fed70 = v2910;

    // 0x141bdfe12: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x8a569;

    // 0x141bdfe18: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141bdfe34: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141bdfe62: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x141bdfe7d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2836;

    // 0x141bdfe8d: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x32a0df2df996a442;

    // 0x141bdfec4: cmp rbx, r9
    *(bytes<0>*)<sym> = 0xfedd2c6fc02ecd4a;

    // 0x141bdfeca: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3207;

    // 0x141bdfee7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3264;

    // 0x141bdff05: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0xea;
    *(uint8_t*)0x7fff001fed7e = 0xbe;
    *(uint8_t*)0x7fff001fed7d = 0x17;
    *(uint8_t*)0x7fff001fed7c = 0x42;
    *(uint8_t*)0x7fff001fed7b = 0x65;
    *(uint8_t*)0x7fff001fed7a = 0x7;
    *(uint8_t*)0x7fff001fed79 = 0x6b;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x141bdff17: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3312;

    // 0x141bdff68: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3149;

    // 0x141bdff73: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3433;

    // 0x141bdff94: cmp eax, edi
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141bdffab: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141bdffcf: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3549;

    // 0x141bdfff0: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3590;

    // 0x141be000c: cmp edx, r9d
    *(bytes<0>*)<sym> = 0xb0;

    // 0x141be0024: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141be0037: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3695;

    // 0x141be0048: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3725;

    // 0x141be005b: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xb8;

    // 0x141be0074: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141be0081: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0xe4;
    *(uint8_t*)0x7fff001fee06 = 0x11;
    *(uint8_t*)0x7fff001fee05 = 0x6b;
    *(uint8_t*)0x7fff001fee04 = 0xf2;
    *(uint8_t*)0x7fff001fee03 = 0x8b;
    *(uint8_t*)0x7fff001fee02 = 0x42;
    *(uint8_t*)0x7fff001fee01 = 0xfe;
    *(uint64_t*)0x7fff001fee00 = v3818;

    // 0x141be008a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t285;
    *(uint8_t*)0x7fff001fed3e = t286;
    *(uint8_t*)0x7fff001fed3d = t287;
    *(uint8_t*)0x7fff001fed3c = t288;
    *(uint8_t*)0x7fff001fed3b = t289;
    *(uint8_t*)0x7fff001fed3a = t290;
    *(uint8_t*)0x7fff001fed39 = t291;
    *(uint64_t*)0x7fff001fed38 = v3831;

    // 0x141be0096: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3844;

    // 0x141be00a2: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t292;
    *(uint8_t*)0x7fff001fed66 = t293;
    *(uint8_t*)0x7fff001fed65 = t294;
    *(uint8_t*)0x7fff001fed64 = t295;
    *(uint8_t*)0x7fff001fed63 = t296;
    *(uint8_t*)0x7fff001fed62 = t297;
    *(uint8_t*)0x7fff001fed61 = t298;
    *(uint64_t*)0x7fff001fed60 = v3857;

    // 0x141be00b1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t299;
    *(uint8_t*)0x7fff001fed36 = t300;
    *(uint8_t*)0x7fff001fed35 = t301;
    *(uint8_t*)0x7fff001fed34 = t302;
    *(uint8_t*)0x7fff001fed33 = t303;
    *(uint8_t*)0x7fff001fed32 = t304;
    *(uint8_t*)0x7fff001fed31 = t305;
    *(uint64_t*)0x7fff001fed30 = v3870;

    // 0x141be00c0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t306;
    *(uint8_t*)0x7fff001fedb6 = t307;
    *(uint8_t*)0x7fff001fedb5 = t308;
    *(uint8_t*)0x7fff001fedb4 = t309;
    *(uint8_t*)0x7fff001fedb3 = t310;
    *(uint8_t*)0x7fff001fedb2 = t311;
    *(uint8_t*)0x7fff001fedb1 = t312;
    *(uint64_t*)0x7fff001fedb0 = v3883;

    // 0x141be00cc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3896;

    // 0x141be00d8: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t313;
    *(uint8_t*)0x7fff001fed26 = t314;
    *(uint8_t*)0x7fff001fed25 = t315;
    *(uint8_t*)0x7fff001fed24 = t316;
    *(uint8_t*)0x7fff001fed23 = t317;
    *(uint8_t*)0x7fff001fed22 = t318;
    *(uint8_t*)0x7fff001fed21 = t319;
    *(uint64_t*)0x7fff001fed20 = v3909;

    // 0x141be00e7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t320;
    *(uint8_t*)0x7fff001fed2e = t321;
    *(uint8_t*)0x7fff001fed2d = t322;
    *(uint8_t*)0x7fff001fed2c = t323;
    *(uint8_t*)0x7fff001fed2b = t324;
    *(uint8_t*)0x7fff001fed2a = t325;
    *(uint8_t*)0x7fff001fed29 = t326;
    *(uint64_t*)0x7fff001fed28 = v3922;

    // 0x141be00f6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t327;
    *(uint8_t*)0x7fff001fed1e = t328;
    *(uint8_t*)0x7fff001fed1d = t329;
    *(uint8_t*)0x7fff001fed1c = t330;
    *(uint8_t*)0x7fff001fed1b = t331;
    *(uint8_t*)0x7fff001fed1a = t332;
    *(uint8_t*)0x7fff001fed19 = t333;
    *(uint64_t*)0x7fff001fed18 = v3935;

    // 0x141be0105: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t334;
    *(uint8_t*)0x7fff001fed6e = t335;
    *(uint8_t*)0x7fff001fed6d = t336;
    *(uint8_t*)0x7fff001fed6c = t337;
    *(uint8_t*)0x7fff001fed6b = t338;
    *(uint8_t*)0x7fff001fed6a = t339;
    *(uint8_t*)0x7fff001fed69 = t340;
    *(uint64_t*)0x7fff001fed68 = v3948;

    // 0x141be0114: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t341;
    *(uint8_t*)0x7fff001fed0e = t342;
    *(uint8_t*)0x7fff001fed0d = t343;
    *(uint8_t*)0x7fff001fed0c = t344;
    *(uint8_t*)0x7fff001fed0b = t345;
    *(uint8_t*)0x7fff001fed0a = t346;
    *(uint8_t*)0x7fff001fed09 = t347;
    *(uint64_t*)0x7fff001fed08 = v3961;

    // 0x141be0123: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t348;
    *(uint8_t*)0x7fff001fed06 = t349;
    *(uint8_t*)0x7fff001fed05 = t350;
    *(uint8_t*)0x7fff001fed04 = t351;
    *(uint8_t*)0x7fff001fed03 = t352;
    *(uint8_t*)0x7fff001fed02 = t353;
    *(uint8_t*)0x7fff001fed01 = t354;
    *(uint64_t*)0x7fff001fed00 = v3974;

    // 0x141be013b: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fecf7 = t292;
    *(uint8_t*)0x7fff001fecf6 = t293;
    *(uint8_t*)0x7fff001fecf5 = t294;
    *(uint8_t*)0x7fff001fecf4 = t295;
    *(uint8_t*)0x7fff001fecf3 = t296;
    *(uint8_t*)0x7fff001fecf2 = t297;
    *(uint8_t*)0x7fff001fecf1 = t298;
    *(uint64_t*)0x7fff001fecf0 = v3857;

    // 0x141be0153: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4018;

    // 0x141be0161: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4046;

    // 0x141be016a: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141be017d: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141be0193: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141be01b8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4184;

    // 0x141be01cd: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141be01e3: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141be0205: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4309;

    // 0x141be0219: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141be022f: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141be0251: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4440;

    // 0x141be0263: cmp edi, eax
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141be0279: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141be02a8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4590;

    // 0x141be02ae: cmp esi, eax
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141be02c2: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141be02e5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4708;

    // 0x141be03c6: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xa6;
    *(uint8_t*)0x7fff001fed46 = 0x4;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0x1f;
    *(uint8_t*)0x7fff001fed43 = 0x3;
    *(uint8_t*)0x7fff001fed42 = 0x8b;
    *(uint8_t*)0x7fff001fed41 = 0xbb;
    *(uint64_t*)0x7fff001fed40 = v4965;

    // 0x141be041c: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5053;

    // 0x141be0436: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x84c8abf1ea4363bc;

    // 0x141be044b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t355;
    *(uint8_t*)0x7fff001feda6 = t356;
    *(uint8_t*)0x7fff001feda5 = t357;
    *(uint8_t*)0x7fff001feda4 = t358;
    *(uint8_t*)0x7fff001feda3 = t359;
    *(uint8_t*)0x7fff001feda2 = t360;
    *(uint8_t*)0x7fff001feda1 = t361;
    *(uint64_t*)0x7fff001feda0 = v5105;

    // 0x141be045e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t362;
    *(uint8_t*)0x7fff001fedae = t363;
    *(uint8_t*)0x7fff001fedad = t364;
    *(uint8_t*)0x7fff001fedac = t365;
    *(uint8_t*)0x7fff001fedab = t366;
    *(uint8_t*)0x7fff001fedaa = t367;
    *(uint8_t*)0x7fff001feda9 = t368;
    *(uint64_t*)0x7fff001feda8 = v5122;

    // 0x141be0471: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t369;
    *(uint8_t*)0x7fff001fed9e = t370;
    *(uint8_t*)0x7fff001fed9d = t371;
    *(uint8_t*)0x7fff001fed9c = t372;
    *(uint8_t*)0x7fff001fed9b = t373;
    *(uint8_t*)0x7fff001fed9a = t374;
    *(uint8_t*)0x7fff001fed99 = t375;
    *(uint64_t*)0x7fff001fed98 = v5139;

    // 0x141be0480: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t376;
    *(uint8_t*)0x7fff001fedd6 = t377;
    *(uint8_t*)0x7fff001fedd5 = t378;
    *(uint8_t*)0x7fff001fedd4 = t379;
    *(uint8_t*)0x7fff001fedd3 = t380;
    *(uint8_t*)0x7fff001fedd2 = t381;
    *(uint8_t*)0x7fff001fedd1 = t382;
    *(uint64_t*)0x7fff001fedd0 = v5154;

    // 0x141be048c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t383;
    *(uint8_t*)0x7fff001fede6 = t384;
    *(uint8_t*)0x7fff001fede5 = t385;
    *(uint8_t*)0x7fff001fede4 = t386;
    *(uint8_t*)0x7fff001fede3 = t387;
    *(uint8_t*)0x7fff001fede2 = t388;
    *(uint8_t*)0x7fff001fede1 = t389;
    *(uint64_t*)0x7fff001fede0 = v5169;

    // 0x141be0498: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t390;
    *(uint8_t*)0x7fff001fedce = t391;
    *(uint8_t*)0x7fff001fedcd = t392;
    *(uint8_t*)0x7fff001fedcc = t393;
    *(uint8_t*)0x7fff001fedcb = t394;
    *(uint8_t*)0x7fff001fedca = t395;
    *(uint8_t*)0x7fff001fedc9 = t396;
    *(uint64_t*)0x7fff001fedc8 = v5184;

    // 0x141be04a4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t397;
    *(uint8_t*)0x7fff001fedde = t398;
    *(uint8_t*)0x7fff001feddd = t399;
    *(uint8_t*)0x7fff001feddc = t400;
    *(uint8_t*)0x7fff001feddb = t401;
    *(uint8_t*)0x7fff001fedda = t402;
    *(uint8_t*)0x7fff001fedd9 = t403;
    *(uint64_t*)0x7fff001fedd8 = v5199;

    // 0x141be04e3: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5262;

    // 0x141be0555: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t404;
    *(uint8_t*)0x7fff001fedf6 = t405;
    *(uint8_t*)0x7fff001fedf5 = t406;
    *(uint8_t*)0x7fff001fedf4 = t407;
    *(uint8_t*)0x7fff001fedf3 = t408;
    *(uint8_t*)0x7fff001fedf2 = t409;
    *(uint8_t*)0x7fff001fedf1 = t410;
    *(uint64_t*)0x7fff001fedf0 = v5395;

    // 0x141be0570: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t411;
    *(uint8_t*)0x7fff001fedee = t412;
    *(uint8_t*)0x7fff001feded = t413;
    *(uint8_t*)0x7fff001fedec = t414;
    *(uint8_t*)0x7fff001fedeb = t415;
    *(uint8_t*)0x7fff001fedea = t416;
    *(uint8_t*)0x7fff001fede9 = t417;
    *(uint64_t*)0x7fff001fede8 = v5435;

    // 0x141be0599: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5480;

    // 0x141be05bb: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t418;
    *(uint8_t*)0x7fff001fedc6 = t419;
    *(uint8_t*)0x7fff001fedc5 = t420;
    *(uint8_t*)0x7fff001fedc4 = t421;
    *(uint8_t*)0x7fff001fedc3 = t422;
    *(uint8_t*)0x7fff001fedc2 = t423;
    *(uint8_t*)0x7fff001fedc1 = t424;
    *(uint64_t*)0x7fff001fedc0 = v5355;

    // 0x141be05f3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t425;
    *(uint8_t*)0x7fff001fed4e = t426;
    *(uint8_t*)0x7fff001fed4d = t427;
    *(uint8_t*)0x7fff001fed4c = t428;
    *(uint8_t*)0x7fff001fed4b = t429;
    *(uint8_t*)0x7fff001fed4a = t430;
    *(uint8_t*)0x7fff001fed49 = t431;
    *(uint64_t*)0x7fff001fed48 = v5595;

    // 0x141be0625: movzx ecx, r8b
    *(bytes<0>*)<sym> = t432;
    *(bytes<0>*)<sym> = t433;

    // 0x141be0629: and edx, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x141be062b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t435;
    *(uint8_t*)0x7fff001fee0e = t436;
    *(uint8_t*)0x7fff001fee0d = t437;
    *(uint8_t*)0x7fff001fee0c = t438;
    *(uint8_t*)0x7fff001fee0b = t439;
    *(uint8_t*)0x7fff001fee0a = t440;
    *(uint8_t*)0x7fff001fee09 = t441;
    *(uint64_t*)0x7fff001fee08 = v5662;

    // 0x141be0639: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t442;
    *(uint8_t*)0x7fff001fedbe = t443;
    *(uint8_t*)0x7fff001fedbd = t444;
    *(uint8_t*)0x7fff001fedbc = t445;
    *(uint8_t*)0x7fff001fedbb = t446;
    *(uint8_t*)0x7fff001fedba = t447;
    *(uint8_t*)0x7fff001fedb9 = t448;
    *(uint64_t*)0x7fff001fedb8 = v5691;

    // 0x141be071e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5959;

    // 0x141be076e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x542bb5644aef4c4a;

    // 0x141be08d3: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6460;

    // 0x141be091a: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t449;
    *(uint8_t*)0x7fff001fed86 = t450;
    *(uint8_t*)0x7fff001fed85 = t451;
    *(uint8_t*)0x7fff001fed84 = t452;
    *(uint8_t*)0x7fff001fed83 = t453;
    *(uint8_t*)0x7fff001fed82 = t454;
    *(uint8_t*)0x7fff001fed81 = t455;
    *(uint64_t*)0x7fff001fed80 = v6546;

    // 0x141be0944: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6488;

    // 0x141be09a5: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t456;
    *(uint8_t*)0x7fff001fee1e = t457;
    *(uint8_t*)0x7fff001fee1d = t458;
    *(uint8_t*)0x7fff001fee1c = t459;
    *(uint8_t*)0x7fff001fee1b = t460;
    *(uint8_t*)0x7fff001fee1a = t461;
    *(uint8_t*)0x7fff001fee19 = t462;
    *(uint64_t*)0x7fff001fee18 = v6701;

    // 0x141be09ca: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6647;

    // 0x141be0a1d: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t463;
    *(uint8_t*)0x7fff001fed96 = t464;
    *(uint8_t*)0x7fff001fed95 = t465;
    *(uint8_t*)0x7fff001fed94 = t466;
    *(uint8_t*)0x7fff001fed93 = t467;
    *(uint8_t*)0x7fff001fed92 = t468;
    *(uint8_t*)0x7fff001fed91 = t469;
    *(uint64_t*)0x7fff001fed90 = v6880;

    // 0x141be0a2b: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t463;
    *(uint8_t*)0x7fff001fee46 = t464;
    *(uint8_t*)0x7fff001fee45 = t465;
    *(uint8_t*)0x7fff001fee44 = t466;
    *(uint8_t*)0x7fff001fee43 = t467;
    *(uint8_t*)0x7fff001fee42 = t468;
    *(uint8_t*)0x7fff001fee41 = t469;
    *(uint64_t*)0x7fff001fee40 = v6880;

    // 0x141be0a2e: mov qword ptr [rcx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t470;
    *(uint8_t*)0x7fff001fee4e = t471;
    *(uint8_t*)0x7fff001fee4d = t472;
    *(uint8_t*)0x7fff001fee4c = t473;
    *(uint8_t*)0x7fff001fee4b = t474;
    *(uint8_t*)0x7fff001fee4a = t475;
    *(uint8_t*)0x7fff001fee49 = t476;
    *(uint64_t*)0x7fff001fee48 = v6822;

    // 0x141be0a3a: movzx r14d, bl
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x141be0a4b: mov qword ptr [rcx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t479;
    *(uint8_t*)0x7fff001fee8e = t480;
    *(uint8_t*)0x7fff001fee8d = t481;
    *(uint8_t*)0x7fff001fee8c = t482;
    *(uint8_t*)0x7fff001fee8b = t483;
    *(uint8_t*)0x7fff001fee8a = t484;
    *(uint8_t*)0x7fff001fee89 = t485;
    *(uint64_t*)0x7fff001fee88 = v6950;

    // 0x141be0a64: mov qword ptr [rcx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t486;
    *(uint8_t*)0x7fff001fee96 = t487;
    *(uint8_t*)0x7fff001fee95 = t488;
    *(uint8_t*)0x7fff001fee94 = t489;
    *(uint8_t*)0x7fff001fee93 = t490;
    *(uint8_t*)0x7fff001fee92 = t491;
    *(uint8_t*)0x7fff001fee91 = t492;
    *(uint64_t*)0x7fff001fee90 = v6985;

    // 0x141be0a7d: mov qword ptr [rcx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t493;
    *(uint8_t*)0x7fff001feece = t494;
    *(uint8_t*)0x7fff001feecd = t495;
    *(uint8_t*)0x7fff001feecc = t496;
    *(uint8_t*)0x7fff001feecb = t497;
    *(uint8_t*)0x7fff001feeca = t498;
    *(uint8_t*)0x7fff001feec9 = t499;
    *(uint64_t*)0x7fff001feec8 = v7020;

    // 0x141be0aa1: mov qword ptr [rcx + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t500;
    *(uint8_t*)0x7fff001feeee = t501;
    *(uint8_t*)0x7fff001feeed = t502;
    *(uint8_t*)0x7fff001feeec = t503;
    *(uint8_t*)0x7fff001feeeb = t504;
    *(uint8_t*)0x7fff001feeea = t505;
    *(uint8_t*)0x7fff001feee9 = t506;
    *(uint64_t*)0x7fff001feee8 = v7049;

    // 0x141be0ac4: mov ebx, r8d
    *(bytes<0>*)<sym> = t507;

    // 0x141be0ad1: mov qword ptr [rcx + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t508;
    *(uint8_t*)0x7fff001fef36 = t509;
    *(uint8_t*)0x7fff001fef35 = t510;
    *(uint8_t*)0x7fff001fef34 = t511;
    *(uint8_t*)0x7fff001fef33 = t512;
    *(uint8_t*)0x7fff001fef32 = t513;
    *(uint8_t*)0x7fff001fef31 = t514;
    *(uint64_t*)0x7fff001fef30 = v7095;

    // 0x141be0aed: mov qword ptr [rcx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t515;
    *(uint8_t*)0x7fff001fef3e = t516;
    *(uint8_t*)0x7fff001fef3d = t517;
    *(uint8_t*)0x7fff001fef3c = t518;
    *(uint8_t*)0x7fff001fef3b = t519;
    *(uint8_t*)0x7fff001fef3a = t520;
    *(uint8_t*)0x7fff001fef39 = t521;
    *(uint64_t*)0x7fff001fef38 = v7130;

    // 0x141be0b09: mov qword ptr [rcx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t522;
    *(uint8_t*)0x7fff001fef46 = t523;
    *(uint8_t*)0x7fff001fef45 = t524;
    *(uint8_t*)0x7fff001fef44 = t525;
    *(uint8_t*)0x7fff001fef43 = t526;
    *(uint8_t*)0x7fff001fef42 = t527;
    *(uint8_t*)0x7fff001fef41 = t528;
    *(uint64_t*)0x7fff001fef40 = v7159;

    // 0x141be0b6a: mov qword ptr [rcx + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t529;
    *(uint8_t*)0x7fff001fef66 = t530;
    *(uint8_t*)0x7fff001fef65 = t531;
    *(uint8_t*)0x7fff001fef64 = t532;
    *(uint8_t*)0x7fff001fef63 = t533;
    *(uint8_t*)0x7fff001fef62 = t534;
    *(uint8_t*)0x7fff001fef61 = t535;
    *(uint64_t*)0x7fff001fef60 = v7277;

    // 0x141be0b89: mov qword ptr [rax + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t536;
    *(uint8_t*)0x7fff001fef96 = t537;
    *(uint8_t*)0x7fff001fef95 = t538;
    *(uint8_t*)0x7fff001fef94 = t539;
    *(uint8_t*)0x7fff001fef93 = t540;
    *(uint8_t*)0x7fff001fef92 = t541;
    *(uint8_t*)0x7fff001fef91 = t542;
    *(uint64_t*)0x7fff001fef90 = v7314;

    // 0x141be0ba8: mov qword ptr [rax + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t543;
    *(uint8_t*)0x7fff001fef9e = t544;
    *(uint8_t*)0x7fff001fef9d = t545;
    *(uint8_t*)0x7fff001fef9c = t546;
    *(uint8_t*)0x7fff001fef9b = t547;
    *(uint8_t*)0x7fff001fef9a = t548;
    *(uint8_t*)0x7fff001fef99 = t549;
    *(uint64_t*)0x7fff001fef98 = v7349;

    // 0x141be0bec: mov qword ptr [r10 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t550;
    *(uint8_t*)0x7fff001fefb6 = t551;
    *(uint8_t*)0x7fff001fefb5 = t552;
    *(uint8_t*)0x7fff001fefb4 = t553;
    *(uint8_t*)0x7fff001fefb3 = t554;
    *(uint8_t*)0x7fff001fefb2 = t555;
    *(uint8_t*)0x7fff001fefb1 = t556;
    *(uint64_t*)0x7fff001fefb0 = v7440;

    // 0x141be0c5a: mov qword ptr [r10 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t557;
    *(uint8_t*)0x7fff001fefde = t558;
    *(uint8_t*)0x7fff001fefdd = t559;
    *(uint8_t*)0x7fff001fefdc = t560;
    *(uint8_t*)0x7fff001fefdb = t561;
    *(uint8_t*)0x7fff001fefda = t562;
    *(uint8_t*)0x7fff001fefd9 = t563;
    *(uint64_t*)0x7fff001fefd8 = v7556;

    // 0x141be0ccc: mov qword ptr [r10 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x74;
    *(uint8_t*)0x7fff001fefe6 = 0x2e;
    *(uint8_t*)0x7fff001fefe5 = 0x26;
    *(uint8_t*)0x7fff001fefe4 = 0xcf;
    *(uint8_t*)0x7fff001fefe3 = 0x9;
    *(uint8_t*)0x7fff001fefe2 = 0x1e;
    *(uint8_t*)0x7fff001fefe1 = 0x46;
    *(uint64_t*)0x7fff001fefe0 = v7674;

    // 0x141be0ce9: mov qword ptr [r10 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = t564;
    *(uint8_t*)0x7fff001fefee = t565;
    *(uint8_t*)0x7fff001fefed = t566;
    *(uint8_t*)0x7fff001fefec = t567;
    *(uint8_t*)0x7fff001fefeb = t568;
    *(uint8_t*)0x7fff001fefea = t569;
    *(uint8_t*)0x7fff001fefe9 = t570;
    *(uint64_t*)0x7fff001fefe8 = v7707;

    // 0x1403a330d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x1403a3312;

    // 0x1403a331a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x1403a331e;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t571;
    *(uint8_t*)0x7fff001feff6 = t572;
    *(uint8_t*)0x7fff001feff5 = t573;
    *(uint8_t*)0x7fff001feff4 = t574;
    *(uint8_t*)0x7fff001feff3 = t575;
    *(uint8_t*)0x7fff001feff2 = t576;
    *(uint8_t*)0x7fff001feff1 = t577;
    *(uint64_t*)0x7fff001feff0 = v7882;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t578;
    *(uint8_t*)0x7fff001fefee = t579;
    *(uint8_t*)0x7fff001fefed = t580;
    *(uint8_t*)0x7fff001fefec = t581;
    *(uint8_t*)0x7fff001fefeb = t582;
    *(uint8_t*)0x7fff001fefea = t583;
    *(uint8_t*)0x7fff001fefe9 = t584;
    *(uint64_t*)0x7fff001fefe8 = v7912;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x4e9372ae81e63fc: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t585;
    *(uint8_t*)0xbd51a833615911e4 = t585;

    // 0x4e9372ae81e63fe: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t586;
    *(uint8_t*)0xbd51a833615911e4 = t586;

    // 0x4e9372ae81e6400: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t587;
    *(uint8_t*)0xbd51a833615911e4 = t587;

    // 0x4e9372ae81e6402: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t588;
    *(uint8_t*)0xbd51a833615911e4 = t588;

    // 0x4e9372ae81e6404: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t589;
    *(uint8_t*)0xbd51a833615911e4 = t589;

    // 0x4e9372ae81e6406: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t590;
    *(uint8_t*)0xbd51a833615911e4 = t590;

    // 0x4e9372ae81e6408: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t591;
    *(uint8_t*)0xbd51a833615911e4 = t591;

    // 0x4e9372ae81e640a: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t592;
    *(uint8_t*)0xbd51a833615911e4 = t592;

    // 0x4e9372ae81e640c: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t593;
    *(uint8_t*)0xbd51a833615911e4 = t593;

    // 0x4e9372ae81e640e: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t594;
    *(uint8_t*)0xbd51a833615911e4 = t594;

    // 0x4e9372ae81e6410: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t595;
    *(uint8_t*)0xbd51a833615911e4 = t595;

    // 0x4e9372ae81e6412: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t596;
    *(uint8_t*)0xbd51a833615911e4 = t596;

    // 0x4e9372ae81e6414: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t597;
    *(uint8_t*)0xbd51a833615911e4 = t597;

    // 0x4e9372ae81e6416: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t598;
    *(uint8_t*)0xbd51a833615911e4 = t598;

    // 0x4e9372ae81e6418: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t599;
    *(uint8_t*)0xbd51a833615911e4 = t599;

    // 0x4e9372ae81e641a: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t600;
    *(uint8_t*)0xbd51a833615911e4 = t600;

    // 0x4e9372ae81e641c: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t601;
    *(uint8_t*)0xbd51a833615911e4 = t601;

    // 0x4e9372ae81e641e: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t602;
    *(uint8_t*)0xbd51a833615911e4 = t602;

    // 0x4e9372ae81e6420: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t603;
    *(uint8_t*)0xbd51a833615911e4 = t603;

    // 0x4e9372ae81e6422: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t604;
    *(uint8_t*)0xbd51a833615911e4 = t604;

    // 0x4e9372ae81e6424: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t605;
    *(uint8_t*)0xbd51a833615911e4 = t605;

    // 0x4e9372ae81e6426: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t606;
    *(uint8_t*)0xbd51a833615911e4 = t606;

    // 0x4e9372ae81e6428: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t607;
    *(uint8_t*)0xbd51a833615911e4 = t607;

    // 0x4e9372ae81e642a: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t608;
    *(uint8_t*)0xbd51a833615911e4 = t608;

    // 0x4e9372ae81e642c: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t609;
    *(uint8_t*)0xbd51a833615911e4 = t609;

    // 0x4e9372ae81e642e: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t610;
    *(uint8_t*)0xbd51a833615911e4 = t610;

    // 0x4e9372ae81e6430: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t611;
    *(uint8_t*)0xbd51a833615911e4 = t611;

    // 0x4e9372ae81e6432: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t612;
    *(uint8_t*)0xbd51a833615911e4 = t612;

    // 0x4e9372ae81e6434: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t613;
    *(uint8_t*)0xbd51a833615911e4 = t613;

    // 0x4e9372ae81e6436: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t614;
    *(uint8_t*)0xbd51a833615911e4 = t614;

    // 0x4e9372ae81e6438: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t615;
    *(uint8_t*)0xbd51a833615911e4 = t615;

    // 0x4e9372ae81e643a: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t616;
    *(uint8_t*)0xbd51a833615911e4 = t616;

    // 0x4e9372ae81e643c: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t617;
    *(uint8_t*)0xbd51a833615911e4 = t617;

    // 0x4e9372ae81e643e: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t618;
    *(uint8_t*)0xbd51a833615911e4 = t618;

    // 0x4e9372ae81e6440: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t619;
    *(uint8_t*)0xbd51a833615911e4 = t619;

    // 0x4e9372ae81e6442: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t620;
    *(uint8_t*)0xbd51a833615911e4 = t620;

    // 0x4e9372ae81e6444: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t621;
    *(uint8_t*)0xbd51a833615911e4 = t621;

    // 0x4e9372ae81e6446: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t622;
    *(uint8_t*)0xbd51a833615911e4 = t622;

    // 0x4e9372ae81e6448: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t623;
    *(uint8_t*)0xbd51a833615911e4 = t623;

    // 0x4e9372ae81e644a: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t624;
    *(uint8_t*)0xbd51a833615911e4 = t624;

    // 0x4e9372ae81e644c: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t625;
    *(uint8_t*)0xbd51a833615911e4 = t625;

    // 0x4e9372ae81e644e: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t626;
    *(uint8_t*)0xbd51a833615911e4 = t626;

    // 0x4e9372ae81e6450: add byte ptr [rax], al
    *(uint8_t*)0xbd51a833615911e4 = t627;
    *(uint8_t*)0xbd51a833615911e4 = t627;
```
