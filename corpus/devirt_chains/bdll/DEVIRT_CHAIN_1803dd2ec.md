# Devirtualized pseudocode — chain bdll_1803dd2ec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dd2ec` |
| seed | `0x840dbf0d01278250` |
| insns_emulated | `3722` |
| expected_insns | `968` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x88a2129fd6653bc2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 992 |
| raw mem_writes | 6511 |
| stmts after lifting | 2403 |
| constant-only writes before fold | 1388 |
| constant-only writes after fold  | 1388 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 821 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x1ffb0
   rcx = 0x7fffffffffff
   rdx = 0x0
   r12 = 0x2f8c125e69346e8d
   r13 = 0x33c7779e5fa72b6f
   rsp = 0x7fff001fef38
   rip = 0x88a2129fd6653bc4
```

## CSE common sub-expressions

```
    t1 = (v3258 + v3235)
    t2 = (v3309 + v3301)
    t3 = (v3301 + v2247)
    t4 = zext<?>(v5715)
    t5 = zext<?>(v5718)
    t6 = (v5726 >> 0x18)
    t7 = concat(0x0, (((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v5772)
    t9 = zext<?>(v5781)
   t10 = (v5782 << 0x18)
   t11 = (v5719 | v5792)
   t12 = (v5806 >> 0x30)
   t13 = zext<?>(v5822)
   t14 = zext<?>(v5831)
   t15 = concat(0x0, (((~(v5848) & ~(v5852)) == 1) ? 0x1 : 0x0))
   t16 = concat(0x0, ((v5868 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v5872)
   t18 = zext<?>(v5880)
   t19 = zext<?>(v5888)
   t20 = (v5889 << 0x30)
   t21 = (v5799 & v5904)
   t22 = (v5906 | v5897)
   t23 = (v4853 - v5913)
   t24 = (v6038 + v5913)
   t25 = (v6120 + v6105)
   t26 = (v6113 - v6122)
   t27 = (v6142 + v6132)
   t28 = (v6226 ^ v6228)
   t29 = (v6248 + v6230)
   t30 = (v6250 - v6222)
   t31 = (v6258 - v6130)
   t32 = (v6222 + v6140)
   t33 = (v6282 + v6274)
   t34 = (v6284 + v6292)
   t35 = (v6317 - v5913)
   t36 = (v6327 + v5913)
   t37 = (v6315 * v6352)
   t38 = (v6354 - v6331)
   t39 = (v6372 + v6228)
   t40 = (v6352 * v6228)
   t41 = (v6450 - v6331)
   t42 = (v6452 - v6366)
   t43 = (v6460 + v6468)
   t44 = (v6397 - v6331)
   t45 = (v6482 - v6366)
   t46 = (v6490 - v6478)
   t47 = (v6506 + v6498)
   t48 = (v6525 - v6331)
   t49 = (v6331 + v6366)
   t50 = (v6527 - v6366)
   t51 = (v6535 + v6478)
   t52 = (v6543 - v6478)
   t53 = (v6579 + v6587)
   t54 = (v6599 + v6571)
   t55 = (v6628 - v6624)
   t56 = (v6624 + v3281)
   t57 = (v6650 - v6642)
   t58 = (v6652 - v6638)
   t59 = (v6668 + v6660)
   t60 = (v6642 + v6638)
   t61 = (v6686 + v6678)
   t62 = (v6688 + v6696)
   t63 = (v6518 - v6721)
   t64 = (v6723 + v6587)
   t65 = (v6739 + v6721)
   t66 = (v6773 - v6771)
   t67 = (v6775 + v6764)
   t68 = (v6791 + v6783)
   t69 = (v6801 + v6771)
   t70 = (v6381 + v6230)
   t71 = (v6824 - v6423)
   t72 = (v6442 + v6468)
   t73 = (v6840 + v6848)
   t74 = (v7875 * v7873)
   t75 = (v7881 >> 0x20)
   t76 = (v7890 >> 0x3c)
   t77 = (v7883 >> (zext<64>(extract<7:0>(v7892)) & 0x3f))
   t78 = (v7899 ^ v7877)
   t79 = (v7906 * v7873)
   t80 = (v7913 ^ v7866)
   t81 = (v7924 * v7917)
   t82 = (v7930 - v7926)
   t83 = (v7868 << 0x3b)
   t84 = zext<?>(v7958)
   t85 = concat(extract<63:8>(v7959), (extract<7:0>(v7958) ^ 0xe9))
   t86 = zext<?>(v7970)
   t87 = zext<?>(v7975)
   t88 = zext<?>(v7983)
   t89 = zext<?>(v7988)
   t90 = zext<?>(v7996)
   t91 = concat(extract<63:8>(v7997), (extract<7:0>(v7996) ^ 0xb3))
   t92 = (v8008 * v7917)
   t93 = (v8014 ^ v8010)
   t94 = (v8023 * v7917)
   t95 = (v8029 ^ v8025)
   t96 = (v8038 * v7917)
   t97 = (v8044 ^ v8040)
   t98 = zext<?>(v8053)
   t99 = zext<?>(v8056)
  t100 = zext<?>(v8059)
  t101 = concat(extract<63:8>(v8060), (extract<7:0>(v8059) ^ 0x88))
  t102 = zext<?>(v8075)
  t103 = zext<?>(v8080)
  t104 = (v7951 | v7696)
  t105 = zext<?>(v8201)
  t106 = zext<?>(v8212)
  t107 = (v7866 ^ v8016)
  t108 = zext<?>(v8263)
  t109 = zext<?>(v8266)
  t110 = (v8254 >> 0x11)
  t111 = extract<63:56>(v2059)
  t112 = extract<55:48>(v2059)
  t113 = extract<47:40>(v2059)
  t114 = extract<39:32>(v2059)
  t115 = extract<31:24>(v2059)
  t116 = extract<23:16>(v2059)
  t117 = extract<15:8>(v2059)
  t118 = extract<63:56>(v2050)
  t119 = extract<55:48>(v2050)
  t120 = extract<47:40>(v2050)
  t121 = extract<39:32>(v2050)
  t122 = extract<31:24>(v2050)
  t123 = extract<23:16>(v2050)
  t124 = extract<15:8>(v2050)
  t125 = extract<63:56>(v2056)
  t126 = extract<55:48>(v2056)
  t127 = extract<47:40>(v2056)
  t128 = extract<39:32>(v2056)
  t129 = extract<31:24>(v2056)
  t130 = extract<23:16>(v2056)
  t131 = extract<15:8>(v2056)
  t132 = extract<63:56>(v2048)
  t133 = extract<55:48>(v2048)
  t134 = extract<47:40>(v2048)
  t135 = extract<39:32>(v2048)
  t136 = extract<31:24>(v2048)
  t137 = extract<23:16>(v2048)
  t138 = extract<15:8>(v2048)
  t139 = extract<63:56>(v2049)
  t140 = extract<55:48>(v2049)
  t141 = extract<47:40>(v2049)
  t142 = extract<39:32>(v2049)
  t143 = extract<31:24>(v2049)
  t144 = extract<23:16>(v2049)
  t145 = extract<15:8>(v2049)
  t146 = extract<63:56>(v2055)
  t147 = extract<55:48>(v2055)
  t148 = extract<47:40>(v2055)
  t149 = extract<39:32>(v2055)
  t150 = extract<31:24>(v2055)
  t151 = extract<23:16>(v2055)
  t152 = extract<15:8>(v2055)
  t153 = extract<63:56>(v2054)
  t154 = extract<55:48>(v2054)
  t155 = extract<47:40>(v2054)
  t156 = extract<39:32>(v2054)
  t157 = extract<31:24>(v2054)
  t158 = extract<23:16>(v2054)
  t159 = extract<15:8>(v2054)
  t160 = extract<63:56>(v2051)
  t161 = extract<55:48>(v2051)
  t162 = extract<47:40>(v2051)
  t163 = extract<39:32>(v2051)
  t164 = extract<31:24>(v2051)
  t165 = extract<23:16>(v2051)
  t166 = extract<15:8>(v2051)
  t167 = extract<63:56>(v2247)
  t168 = extract<55:48>(v2247)
  t169 = extract<47:40>(v2247)
  t170 = extract<39:32>(v2247)
  t171 = extract<31:24>(v2247)
  t172 = extract<23:16>(v2247)
  t173 = extract<15:8>(v2247)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2053)
  t182 = extract<55:48>(v2053)
  t183 = extract<47:40>(v2053)
  t184 = extract<39:32>(v2053)
  t185 = extract<31:24>(v2053)
  t186 = extract<23:16>(v2053)
  t187 = extract<15:8>(v2053)
  t188 = extract<63:56>(v2057)
  t189 = extract<55:48>(v2057)
  t190 = extract<47:40>(v2057)
  t191 = extract<39:32>(v2057)
  t192 = extract<31:24>(v2057)
  t193 = extract<23:16>(v2057)
  t194 = extract<15:8>(v2057)
  t195 = extract<63:56>(v3260)
  t196 = extract<55:48>(v3260)
  t197 = extract<47:40>(v3260)
  t198 = extract<39:32>(v3260)
  t199 = extract<31:24>(v3260)
  t200 = extract<23:16>(v3260)
  t201 = extract<15:8>(v3260)
  t202 = extract<63:56>(v3311)
  t203 = extract<55:48>(v3311)
  t204 = extract<47:40>(v3311)
  t205 = extract<39:32>(v3311)
  t206 = extract<31:24>(v3311)
  t207 = extract<23:16>(v3311)
  t208 = extract<15:8>(v3311)
  t209 = extract<63:56>(v3330)
  t210 = extract<55:48>(v3330)
  t211 = extract<47:40>(v3330)
  t212 = extract<39:32>(v3330)
  t213 = extract<31:24>(v3330)
  t214 = extract<23:16>(v3330)
  t215 = extract<15:8>(v3330)
  t216 = extract<63:56>(v4868)
  t217 = extract<55:48>(v4868)
  t218 = extract<47:40>(v4868)
  t219 = extract<39:32>(v4868)
  t220 = extract<31:24>(v4868)
  t221 = extract<23:16>(v4868)
  t222 = extract<15:8>(v4868)
  t223 = extract<63:56>(v4883)
  t224 = extract<55:48>(v4883)
  t225 = extract<47:40>(v4883)
  t226 = extract<39:32>(v4883)
  t227 = extract<31:24>(v4883)
  t228 = extract<23:16>(v4883)
  t229 = extract<15:8>(v4883)
  t230 = extract<63:56>(v4896)
  t231 = extract<55:48>(v4896)
  t232 = extract<47:40>(v4896)
  t233 = extract<39:32>(v4896)
  t234 = extract<31:24>(v4896)
  t235 = extract<23:16>(v4896)
  t236 = extract<15:8>(v4896)
  t237 = extract<63:56>(v4909)
  t238 = extract<55:48>(v4909)
  t239 = extract<47:40>(v4909)
  t240 = extract<39:32>(v4909)
  t241 = extract<31:24>(v4909)
  t242 = extract<23:16>(v4909)
  t243 = extract<15:8>(v4909)
  t244 = extract<63:56>(v4922)
  t245 = extract<55:48>(v4922)
  t246 = extract<47:40>(v4922)
  t247 = extract<39:32>(v4922)
  t248 = extract<31:24>(v4922)
  t249 = extract<23:16>(v4922)
  t250 = extract<15:8>(v4922)
  t251 = extract<63:56>(v4881)
  t252 = extract<55:48>(v4881)
  t253 = extract<47:40>(v4881)
  t254 = extract<39:32>(v4881)
  t255 = extract<31:24>(v4881)
  t256 = extract<23:16>(v4881)
  t257 = extract<15:8>(v4881)
  t258 = extract<31:0>((v5713 + v5694))
  t259 = (v5715 & 0xffffff)
  t260 = (0xa68433 - v5718)
  t261 = (extract<31:0>(v5730) + extract<31:0>(v5770))
  t262 = (0x61807dcc + v5772)
  t263 = (0xdd61 + extract<31:0>(v5808))
  t264 = (v5781 & 0xffffff)
  t265 = (0x807dcc - v5831)
  t266 = (v5772 & 0xffffff)
  t267 = (extract<31:0>(v5870) & extract<31:0>(v5770))
  t268 = (v5872 | extract<31:0>(v5854))
  t269 = (v5880 + v5822)
  t270 = extract<63:56>(v6055)
  t271 = extract<55:48>(v6055)
  t272 = extract<47:40>(v6055)
  t273 = extract<39:32>(v6055)
  t274 = extract<31:24>(v6055)
  t275 = extract<23:16>(v6055)
  t276 = extract<15:8>(v6055)
  t277 = extract<63:56>(v6230)
  t278 = extract<55:48>(v6230)
  t279 = extract<47:40>(v6230)
  t280 = extract<39:32>(v6230)
  t281 = extract<31:24>(v6230)
  t282 = extract<23:16>(v6230)
  t283 = extract<15:8>(v6230)
  t284 = extract<63:56>(v6296)
  t285 = extract<55:48>(v6296)
  t286 = extract<47:40>(v6296)
  t287 = extract<39:32>(v6296)
  t288 = extract<31:24>(v6296)
  t289 = extract<23:16>(v6296)
  t290 = extract<15:8>(v6296)
  t291 = extract<63:56>(v6423)
  t292 = extract<55:48>(v6423)
  t293 = extract<47:40>(v6423)
  t294 = extract<39:32>(v6423)
  t295 = extract<31:24>(v6423)
  t296 = extract<23:16>(v6423)
  t297 = extract<15:8>(v6423)
  t298 = extract<63:56>(v6603)
  t299 = extract<55:48>(v6603)
  t300 = extract<47:40>(v6603)
  t301 = extract<39:32>(v6603)
  t302 = extract<31:24>(v6603)
  t303 = extract<23:16>(v6603)
  t304 = extract<15:8>(v6603)
  t305 = extract<63:56>(v6700)
  t306 = extract<55:48>(v6700)
  t307 = extract<47:40>(v6700)
  t308 = extract<39:32>(v6700)
  t309 = extract<31:24>(v6700)
  t310 = extract<23:16>(v6700)
  t311 = extract<15:8>(v6700)
  t312 = extract<63:56>(v6743)
  t313 = extract<55:48>(v6743)
  t314 = extract<47:40>(v6743)
  t315 = extract<39:32>(v6743)
  t316 = extract<31:24>(v6743)
  t317 = extract<23:16>(v6743)
  t318 = extract<15:8>(v6743)
  t319 = extract<63:56>(v6805)
  t320 = extract<55:48>(v6805)
  t321 = extract<47:40>(v6805)
  t322 = extract<39:32>(v6805)
  t323 = extract<31:24>(v6805)
  t324 = extract<23:16>(v6805)
  t325 = extract<15:8>(v6805)
  t326 = extract<63:56>(v6852)
  t327 = extract<55:48>(v6852)
  t328 = extract<47:40>(v6852)
  t329 = extract<39:32>(v6852)
  t330 = extract<31:24>(v6852)
  t331 = extract<23:16>(v6852)
  t332 = extract<15:8>(v6852)
  t333 = extract<63:56>(v7736)
  t334 = extract<55:48>(v7736)
  t335 = extract<47:40>(v7736)
  t336 = extract<39:32>(v7736)
  t337 = extract<31:24>(v7736)
  t338 = extract<23:16>(v7736)
  t339 = extract<15:8>(v7736)
  t340 = extract<63:56>(v7702)
  t341 = extract<55:48>(v7702)
  t342 = extract<47:40>(v7702)
  t343 = extract<39:32>(v7702)
  t344 = extract<31:24>(v7702)
  t345 = extract<23:16>(v7702)
  t346 = extract<15:8>(v7702)
  t347 = extract<63:56>(v7706)
  t348 = extract<55:48>(v7706)
  t349 = extract<47:40>(v7706)
  t350 = extract<39:32>(v7706)
  t351 = extract<31:24>(v7706)
  t352 = extract<23:16>(v7706)
  t353 = extract<15:8>(v7706)
  t354 = extract<63:56>(v7726)
  t355 = extract<55:48>(v7726)
  t356 = extract<47:40>(v7726)
  t357 = extract<39:32>(v7726)
  t358 = extract<31:24>(v7726)
  t359 = extract<23:16>(v7726)
  t360 = extract<15:8>(v7726)
  t361 = extract<63:56>(v7722)
  t362 = extract<55:48>(v7722)
  t363 = extract<47:40>(v7722)
  t364 = extract<39:32>(v7722)
  t365 = extract<31:24>(v7722)
  t366 = extract<23:16>(v7722)
  t367 = extract<15:8>(v7722)
  t368 = extract<63:56>(v7680)
  t369 = extract<55:48>(v7680)
  t370 = extract<47:40>(v7680)
  t371 = extract<39:32>(v7680)
  t372 = extract<31:24>(v7680)
  t373 = extract<23:16>(v7680)
  t374 = extract<15:8>(v7680)
  t375 = extract<63:56>(v7714)
  t376 = extract<55:48>(v7714)
  t377 = extract<47:40>(v7714)
  t378 = extract<39:32>(v7714)
  t379 = extract<31:24>(v7714)
  t380 = extract<23:16>(v7714)
  t381 = extract<15:8>(v7714)
  t382 = extract<63:56>(v7932)
  t383 = extract<55:48>(v7932)
  t384 = extract<47:40>(v7932)
  t385 = extract<39:32>(v7932)
  t386 = extract<31:24>(v7932)
  t387 = extract<23:16>(v7932)
  t388 = extract<15:8>(v7932)
  t389 = (extract<31:0>(v7917) * 0xffffffb4)
  t390 = (extract<31:0>(v7917) * 0xd50)
  t391 = (v7970 ^ 0xc0ab)
  t392 = (extract<31:0>(v7917) * 0xffffe8cf)
  t393 = (v7983 ^ 0xc6b1)
  t394 = (extract<31:0>(v7917) * 0x58)
  t395 = extract<31:0>((v7917 + (v7917 * 0x8)))
  t396 = extract<31:0>((v8054 + (v8054 * 0x2)))
  t397 = (v8056 + extract<31:0>(v7917))
  t398 = (extract<31:0>(v7917) * 0x74d45230)
  t399 = (v8075 ^ 0x258b719f)
  t400 = (extract<7:0>(v7958) ^ 0xe9)
  t401 = extract<15:8>(v7975)
  t402 = extract<7:0>(v7975)
  t403 = extract<15:0>(v7975)
  t404 = extract<15:8>(v7988)
  t405 = extract<15:0>(v7988)
  t406 = (extract<7:0>(v7996) ^ 0xb3)
  t407 = (extract<7:0>(v8059) ^ 0x88)
  t408 = extract<63:56>(v8016)
  t409 = extract<55:48>(v8016)
  t410 = extract<47:40>(v8016)
  t411 = extract<39:32>(v8016)
  t412 = extract<31:24>(v8016)
  t413 = extract<23:16>(v8016)
  t414 = extract<15:8>(v8016)
  t415 = extract<63:56>(v8031)
  t416 = extract<55:48>(v8031)
  t417 = extract<47:40>(v8031)
  t418 = extract<39:32>(v8031)
  t419 = extract<31:24>(v8031)
  t420 = extract<23:16>(v8031)
  t421 = extract<15:8>(v8031)
  t422 = extract<31:24>(v8080)
  t423 = extract<23:16>(v8080)
  t424 = extract<15:8>(v8080)
  t425 = extract<7:0>(v8080)
  t426 = extract<63:56>(v8046)
  t427 = extract<55:48>(v8046)
  t428 = extract<47:40>(v8046)
  t429 = extract<39:32>(v8046)
  t430 = extract<31:24>(v8046)
  t431 = extract<23:16>(v8046)
  t432 = extract<15:8>(v8046)
  t433 = extract<63:56>(v8088)
  t434 = extract<55:48>(v8088)
  t435 = extract<47:40>(v8088)
  t436 = extract<39:32>(v8088)
  t437 = extract<31:24>(v8088)
  t438 = extract<23:16>(v8088)
  t439 = extract<15:8>(v8088)
  t440 = extract<63:56>(v7864)
  t441 = extract<55:48>(v7864)
  t442 = extract<47:40>(v7864)
  t443 = extract<39:32>(v7864)
  t444 = extract<31:24>(v7864)
  t445 = extract<23:16>(v7864)
  t446 = extract<15:8>(v7864)
  t447 = zext<?>(v8200)
  t448 = zext<?>(v8211)
  t449 = extract<31:0>(v8254)
  t450 = (v8263 & 0x1ffff)
  t451 = extract<63:56>(v8267)
  t452 = extract<55:48>(v8267)
  t453 = extract<47:40>(v8267)
  t454 = extract<39:32>(v8267)
  t455 = extract<31:24>(v8266)
  t456 = extract<23:16>(v8266)
  t457 = extract<15:8>(v8266)
  t458 = extract<7:0>(v8266)
  t459 = (0x2 * extract<7:0>(v8266))
  t460 = (0x3 * extract<7:0>(v8266))
  t461 = (0x4 * extract<7:0>(v8266))
  t462 = (0x5 * extract<7:0>(v8266))
  t463 = (0x6 * extract<7:0>(v8266))
  t464 = (0x7 * extract<7:0>(v8266))
  t465 = (0x8 * extract<7:0>(v8266))
  t466 = (0x9 * extract<7:0>(v8266))
  t467 = (0xa * extract<7:0>(v8266))
  t468 = (0xb * extract<7:0>(v8266))
  t469 = (0xc * extract<7:0>(v8266))
  t470 = (0xd * extract<7:0>(v8266))
  t471 = (0xe * extract<7:0>(v8266))
  t472 = (0xf * extract<7:0>(v8266))
  t473 = (0x10 * extract<7:0>(v8266))
  t474 = (0x11 * extract<7:0>(v8266))
  t475 = (0x12 * extract<7:0>(v8266))
  t476 = (0x13 * extract<7:0>(v8266))
  t477 = (0x14 * extract<7:0>(v8266))
  t478 = (0x15 * extract<7:0>(v8266))
  t479 = (0x16 * extract<7:0>(v8266))
  t480 = (0x17 * extract<7:0>(v8266))
  t481 = (0x18 * extract<7:0>(v8266))
  t482 = (0x19 * extract<7:0>(v8266))
  t483 = (0x1a * extract<7:0>(v8266))
  t484 = (0x1b * extract<7:0>(v8266))
  t485 = (0x1c * extract<7:0>(v8266))
  t486 = (0x1d * extract<7:0>(v8266))
  t487 = (0x1e * extract<7:0>(v8266))
  t488 = (0x1f * extract<7:0>(v8266))
  t489 = (0x20 * extract<7:0>(v8266))
  t490 = (0x21 * extract<7:0>(v8266))
  t491 = (0x22 * extract<7:0>(v8266))
  t492 = (0x23 * extract<7:0>(v8266))
  t493 = (0x24 * extract<7:0>(v8266))
  t494 = (0x25 * extract<7:0>(v8266))
  t495 = (0x26 * extract<7:0>(v8266))
  t496 = (0x27 * extract<7:0>(v8266))
  t497 = (0x28 * extract<7:0>(v8266))
  t498 = (0x29 * extract<7:0>(v8266))
  t499 = (0x2a * extract<7:0>(v8266))
  t500 = (0x2b * extract<7:0>(v8266))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18089b608: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b68fa8: mov rbp, rsp
    rbp = v2809;

    // 0x180b68fb2: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180b68fba: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x180b68fc2: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x180b68fdd: mov r10, rsi
    r10 = v2854;

    // 0x180b69012: mov r8, rax
    r8 = v2833;

    // 0x180b6901c: mov rcx, r8
    rcx = v2909;

    // 0x180b69023: mov rsi, r8
    rsi = v2909;

    // 0x180b69030: imul r11, r10
    r11 = v2938;

    // 0x180b69049: mov rdi, rax
    rdi = v2833;

    // 0x180b69053: mov rcx, rdi
    rcx = v2983;

    // 0x180b6905a: mov r8, rdi
    r8 = v2983;

    // 0x180b6906e: mov r10, r8
    r10 = v3023;

    // 0x180b69085: mov rdi, rax
    rdi = v2833;

    // 0x180b6908f: mov rcx, rdi
    rcx = v3045;

    // 0x180b69096: mov rdx, rdi
    rdx = v3045;

    // 0x180b690a3: mov rbx, r10
    rbx = v3030;

    // 0x180b690ad: mov r11, r8
    r11 = v3074;

    // 0x180b690c5: mov rdi, rax
    rdi = v2833;

    // 0x180b690cf: mov rcx, rdi
    rcx = v3129;

    // 0x180b690d6: mov r8, rdi
    r8 = v3129;

    // 0x180b69101: mov r8, rax
    r8 = v2833;

    // 0x180b6910b: mov rcx, r8
    rcx = v3197;

    // 0x180b69112: mov r10, r8
    r10 = v3197;

    // 0x180b69137: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x180b6913c: add rdi, rcx
    rdi = t1;

    // 0x180b69164: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180b6916c: add rdi, rcx
    rdi = t2;

    // 0x180b69176: add rcx, qword ptr [r12 + 0xf0]
    rcx = t3;

    // 0x180b691a8: mov r10, rax
    r10 = v2833;

    // 0x180b691b2: mov rcx, r10
    rcx = v3396;

    // 0x180b691b9: mov r11, r10
    r11 = v3396;

    // 0x180b691fe: mov rcx, rax
    rcx = v3497;

    // 0x180b69205: mov r10, rax
    r10 = v3497;

    // 0x180b69239: mov rbx, rax
    rbx = v3578;

    // 0x180b69243: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x180b69255: mov rdi, rax
    rdi = v3598;

    // 0x180b69258: mov r14, rax
    r14 = v3598;

    // 0x180b69262: mov rcx, rdi
    rcx = v3613;

    // 0x180b69269: mov rax, rdi
    rax = v3613;

    // 0x180b6927d: mov r10, r14
    r10 = v3604;

    // 0x180b69287: mov rcx, r10
    rcx = v3653;

    // 0x180b6928e: mov r11, r10
    r11 = v3653;

    // 0x180b692c0: mov r8, r14
    r8 = v3604;

    // 0x180b692ca: mov rcx, r8
    rcx = v3731;

    // 0x180b692d1: mov r10, r8
    r10 = v3731;

    // 0x180b69308: mov r8, r14
    r8 = v3604;

    // 0x180b69319: mov rcx, r8
    rcx = v3829;

    // 0x180b69320: mov r10, r8
    r10 = v3829;

    // 0x180b69347: mov r11, rdi
    r11 = v3893;

    // 0x180b69354: mov r8, r14
    r8 = v3604;

    // 0x180b6935e: mov rcx, r8
    rcx = v3908;

    // 0x180b69365: mov r10, r8
    r10 = v3908;

    // 0x180b69387: mov rax, r10
    rax = v3966;

    // 0x180b6938a: sub rax, rsi
    rax = v3984;

    // 0x180b693b0: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180b693c2: mov r10, r14
    r10 = v4027;

    // 0x180b693c5: xor r10, rdi
    r10 = v4029;

    // 0x180b693cc: mov rcx, r10
    rcx = v4040;

    // 0x180b693d3: mov rdx, r10
    rdx = v4040;

    // 0x180b693dd: add r8, rsi
    r8 = v3787;

    // 0x180b693f1: mov r10, r14
    r10 = v4027;

    // 0x180b693f4: xor r10, rdi
    r10 = v4088;

    // 0x180b693fb: mov rcx, r10
    rcx = v4099;

    // 0x180b69402: mov rsi, r10
    rsi = v4099;

    // 0x180b6942d: mov r10, r14
    r10 = v4027;

    // 0x180b69430: xor r10, rdx
    r10 = v4155;

    // 0x180b69437: mov rcx, r10
    rcx = v4166;

    // 0x180b6943e: mov r11, r10
    r11 = v4166;

    // 0x180b69475: sub r10, r8
    r10 = v4242;

    // 0x180b69478: imul r10, rdx
    r10 = v4244;

    // 0x180b6947c: mov rbx, r10
    rbx = v4252;

    // 0x180b6948f: mov r10, r14
    r10 = v4027;

    // 0x180b69492: xor r10, rdi
    r10 = v4267;

    // 0x180b69499: mov rcx, r10
    rcx = v4278;

    // 0x180b694a0: mov r11, r10
    r11 = v4278;

    // 0x180b694d0: mov rdi, rcx
    rdi = v4348;

    // 0x180b694e4: mov rdx, r14
    rdx = v4027;

    // 0x180b694e7: xor rdx, rax
    rdx = v4368;

    // 0x180b694ee: mov rcx, rdx
    rcx = v4379;

    // 0x180b694f5: mov r10, rdx
    r10 = v4379;

    // 0x180b69510: mov rax, r10
    rax = v4419;

    // 0x180b69513: sub rax, r8
    rax = v4437;

    // 0x180b69519: mov rsi, rbx
    rsi = v4256;

    // 0x180b69531: mov r13, rcx
    r13 = v4478;

    // 0x180b6956a: mov r11, r14
    r11 = v4027;

    // 0x180b6956d: mov rdi, r14
    rdi = v4027;

    // 0x180b69570: xor rdi, rdx
    rdi = v4532;

    // 0x180b69577: mov rcx, rdi
    rcx = v4545;

    // 0x180b6957e: mov rax, rdi
    rax = v4545;

    // 0x180b69599: mov r10, r14
    r10 = v4027;

    // 0x180b6959c: xor r10, rdi
    r10 = v4585;

    // 0x180b695a3: mov rcx, r10
    rcx = v4596;

    // 0x180b695aa: mov rdx, r10
    rdx = v4596;

    // 0x180b695c8: mov r10, r14
    r10 = v4027;

    // 0x180b695cb: xor r10, rdi
    r10 = v4643;

    // 0x180b695d2: mov rcx, r10
    rcx = v4654;

    // 0x180b695d9: mov r14, r10
    r14 = v4654;

    // 0x180b6960d: lea rdi, [rsi + r13]
    rdi = v4455;

    // 0x180b69618: add rdi, r8
    rdi = v4728;

    // 0x180b69630: imul r10, rsi
    r10 = v4751;

    // 0x180b69644: mov r14, r12
    r14 = v2673;

    // 0x180b69647: mov r12, r11
    r12 = v4534;

    // 0x180b6964a: xor r12, rsi
    r12 = v4785;

    // 0x180b69651: mov rcx, r12
    rcx = v4798;

    // 0x180b69658: mov r15, r12
    r15 = v4798;

    // 0x180b69662: mov r13, r14
    r13 = v4787;

    // 0x180b69669: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x180b69670: mov r14, qword ptr [r14 + 8]
    r14 = v2059;

    // 0x180b69674: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x180b6967f: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x180b6968a: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v2055;

    // 0x180b69691: mov r9, qword ptr [r13 + 0xb8]
    r9 = v2054;

    // 0x180b6969f: mov r9, qword ptr [r13 + 0xc8]
    r9 = v2051;

    // 0x180b696ad: mov r9, qword ptr [r13 + 0x120]
    r9 = v2058;

    // 0x180b696b8: mov r9, qword ptr [r13 + 0x178]
    r9 = v2057;

    // 0x180b696c3: mov r9, qword ptr [r13 + 0x198]
    r9 = v2729;

    // 0x180b696d8: mov r13, qword ptr [rbp - 0x18]
    r13 = v2946;

    // 0x180b69708: mov r9, rsi
    r9 = v5004;

    // 0x180b69719: mov rsi, r11
    rsi = v4534;

    // 0x180b6971c: xor rsi, rdx
    rsi = v5024;

    // 0x180b69723: mov rcx, rsi
    rcx = v5035;

    // 0x180b6972a: mov r15, rsi
    r15 = v5035;

    // 0x180b69745: mov rax, r15
    rax = v5075;

    // 0x180b69748: sub rax, r8
    rax = v5093;

    // 0x180b6974f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4478;

    // 0x180b69756: sub rax, rbx
    rax = v5103;

    // 0x180b6976d: lea rax, [r10 + rsi]
    rax = v4772;

    // 0x180b69785: mov r15, r11
    r15 = v4534;

    // 0x180b69788: xor r15, rax
    r15 = v5164;

    // 0x180b6978f: mov rcx, r15
    rcx = v5175;

    // 0x180b69796: mov r9, r15
    r9 = v5175;

    // 0x180b697be: mov r15, r11
    r15 = v4534;

    // 0x180b697c1: xor r15, rax
    r15 = v5225;

    // 0x180b697c8: mov rcx, r15
    rcx = v5236;

    // 0x180b697cf: mov rdi, r15
    rdi = v5236;

    // 0x180b697ed: mov r15, r11
    r15 = v4534;

    // 0x180b697f0: xor r15, rax
    r15 = v5283;

    // 0x180b697f7: mov rcx, r15
    rcx = v5294;

    // 0x180b697fe: mov r12, r15
    r12 = v5294;

    // 0x180b6982c: mov r9, qword ptr [rbp - 0x70]
    r9 = v2835;

    // 0x180b69830: mov r13, qword ptr [rbp - 0x20]
    r13 = v2854;

    // 0x180b69842: imul rdx, r9
    rdx = v5206;

    // 0x180b69856: mov r15, r11
    r15 = v4534;

    // 0x180b69860: xor r15, r9
    r15 = v5396;

    // 0x180b69867: mov rcx, r15
    rcx = v5418;

    // 0x180b6986e: mov r12, r15
    r12 = v5418;

    // 0x180b698a3: xor r11, r15
    r11 = v5491;

    // 0x180b698aa: mov rcx, r11
    rcx = v5500;

    // 0x180b698b1: mov r12, r11
    r12 = v5500;

    // 0x180b698cb: sub r12, r8
    r12 = v5549;

    // 0x180b698d2: sub r12, rbx
    r12 = v5564;

    // 0x180b698d8: sub r12, rsi
    r12 = v5580;

    // 0x180b698eb: add r8, qword ptr [rbp - 0x80]
    r8 = v4840;

    // 0x180b69911: mov r12, r9
    r12 = v5531;

    // 0x180b69914: add rcx, rax
    rcx = v5648;

    // 0x180b69917: mov r10, rcx
    r10 = v5662;

    // 0x180b69947: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4922;

    // 0x180b6994b: lea eax, [rsi + rcx]
    rax = t4;

    // 0x180b6994e: and eax, r11d
    rax = t5;

    // 0x180b69951: mov rdx, rsi
    rdx = v5713;

    // 0x180b69954: mov r15, rsi
    r15 = v5713;

    // 0x180b69957: shr rdx, 0x18
    rdx = t6;

    // 0x180b6995b: mov r8, rcx
    r8 = v5694;

    // 0x180b6996c: seta sil
    rsi = t7;

    // 0x180b69970: add edx, esi
    rdx = t8;

    // 0x180b69972: add r8d, edx
    r8 = t9;

    // 0x180b69975: mov ebx, r8d
    rbx = t9;

    // 0x180b69978: shl r8, 0x18
    r8 = t10;

    // 0x180b6997c: or rax, r8
    rax = t11;

    // 0x180b6997f: mov r8, r15
    r8 = v5728;

    // 0x180b69982: shr r8, 0x30
    r8 = t12;

    // 0x180b6998a: add ecx, r8d
    rcx = t13;

    // 0x180b6998d: and ebx, r11d
    rbx = t14;

    // 0x180b69995: seta r8b
    r8 = t15;

    // 0x180b699a1: sete dil
    rdi = t16;

    // 0x180b699a5: and edi, esi
    rdi = t17;

    // 0x180b699a7: or edi, r8d
    rdi = t18;

    // 0x180b699aa: add edi, ecx
    rdi = t19;

    // 0x180b699ac: shl rdi, 0x30
    rdi = t20;

    // 0x180b699ba: and rax, rcx
    rax = t21;

    // 0x180b699bd: or rax, rdi
    rax = t22;

    // 0x180b699c0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4348;

    // 0x180b699c7: or rcx, qword ptr [rbp - 0x90]
    rcx = v4224;

    // 0x180b699ce: mov r11, qword ptr [rbp - 0x60]
    r11 = v4759;

    // 0x180b699d2: mov rdx, r11
    rdx = v5929;

    // 0x180b699d5: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5370;

    // 0x180b699df: mov r15, qword ptr [rbp - 0x18]
    r15 = v5004;

    // 0x180b699e3: or rdx, r15
    rdx = v5935;

    // 0x180b699e6: or rdx, rcx
    rdx = v5944;

    // 0x180b699e9: mov rbx, rcx
    rbx = v5922;

    // 0x180b699f0: mov rsi, r9
    rsi = v5531;

    // 0x180b699f3: mov r8, qword ptr [rbp - 0x50]
    r8 = v3372;

    // 0x180b699f7: or rsi, r8
    rsi = v5973;

    // 0x180b699fa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3561;

    // 0x180b69a04: or r8, rcx
    r8 = v5973;

    // 0x180b69a07: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3459;

    // 0x180b69a0e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3937;

    // 0x180b69a12: or rdx, rdi
    rdx = v6005;

    // 0x180b69a18: sub r14, rax
    r14 = t23;

    // 0x180b69a1b: imul r14, rdx
    r14 = v6030;

    // 0x180b69a1f: mov r9, qword ptr [rbp - 0x68]
    r9 = v4787;

    // 0x180b69a26: add r14, rax
    r14 = t24;

    // 0x180b69a2d: mov rcx, r8
    rcx = v6007;

    // 0x180b69a30: or rcx, rdi
    rcx = v6074;

    // 0x180b69a33: mov r8, rbx
    r8 = v5958;

    // 0x180b69a3d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3260;

    // 0x180b69a41: imul rdi, r8
    rdi = v6103;

    // 0x180b69a4f: mov r14, qword ptr [rbp - 0x70]
    r14 = v2835;

    // 0x180b69a56: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3074;

    // 0x180b69a5a: add rdx, rdi
    rdx = t25;

    // 0x180b69a5d: mov rbx, rdi
    rbx = v6105;

    // 0x180b69a60: sub rsi, rdx
    rsi = t26;

    // 0x180b69a63: mov r10, rdx
    r10 = v6122;

    // 0x180b69a70: add rdx, rsi
    rdx = t27;

    // 0x180b69a73: or r12, r13
    r12 = v5933;

    // 0x180b69a98: mov rsi, r15
    rsi = v5942;

    // 0x180b69a9b: or rsi, r11
    rsi = v5929;

    // 0x180b69aa2: mov r13, r11
    r13 = v5929;

    // 0x180b69aa5: imul rdx, rsi
    rdx = v6144;

    // 0x180b69aa9: mov rsi, rdi
    rsi = v6181;

    // 0x180b69aac: mov r15, qword ptr [rbp - 0x48]
    r15 = v4909;

    // 0x180b69ab0: xor rsi, r15
    rsi = t28;

    // 0x180b69ab7: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3235;

    // 0x180b69abe: add r11, rsi
    r11 = t29;

    // 0x180b69ac1: sub r11, rdx
    r11 = t30;

    // 0x180b69ac4: sub r11, rbx
    r11 = t31;

    // 0x180b69ac7: add rdx, r10
    rdx = t32;

    // 0x180b69ad4: add r10, rdx
    r10 = t33;

    // 0x180b69ad7: imul r11, r12
    r11 = v6266;

    // 0x180b69adb: add r10, r11
    r10 = t34;

    // 0x180b69ae2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4868;

    // 0x180b69ae9: mov r11, rsi
    r11 = v6315;

    // 0x180b69aec: sub r11, rax
    r11 = t35;

    // 0x180b69aef: imul r11, rcx
    r11 = v6319;

    // 0x180b69af3: add r11, rax
    r11 = t36;

    // 0x180b69af9: mov rdi, r14
    rdi = v6111;

    // 0x180b69b0b: imul rsi, rbx
    rsi = t37;

    // 0x180b69b0f: sub rsi, r11
    rsi = t38;

    // 0x180b69b12: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6358;

    // 0x180b69b31: add r10, r15
    r10 = t39;

    // 0x180b69b34: imul rbx, r15
    rbx = t40;

    // 0x180b69b3e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5004;

    // 0x180b69b42: or rax, rcx
    rax = v6410;

    // 0x180b69b49: add r15, rax
    r15 = v6228;

    // 0x180b69b50: add rax, r10
    rax = v6389;

    // 0x180b69b53: mov r15, r10
    r15 = v6389;

    // 0x180b69b56: sub r15, r11
    r15 = t41;

    // 0x180b69b59: sub r15, rsi
    r15 = t42;

    // 0x180b69b66: add r15, r10
    r15 = t43;

    // 0x180b69b69: imul r15, r13
    r15 = v6470;

    // 0x180b69b6d: sub rbx, r11
    rbx = t44;

    // 0x180b69b70: sub rbx, rsi
    rbx = t45;

    // 0x180b69b73: sub rbx, r15
    rbx = t46;

    // 0x180b69b80: add r12, rbx
    r12 = t47;

    // 0x180b69b90: mov r13, rbx
    r13 = v6518;

    // 0x180b69b93: sub r13, r11
    r13 = t48;

    // 0x180b69b96: add r11, rsi
    r11 = t49;

    // 0x180b69b99: sub r13, rsi
    r13 = t50;

    // 0x180b69b9c: add r11, r15
    r11 = t51;

    // 0x180b69b9f: sub r13, r15
    r13 = t52;

    // 0x180b69ba6: add r11, r12
    r11 = v6551;

    // 0x180b69ba9: sub r13, r12
    r13 = v6559;

    // 0x180b69bb6: add r13, r15
    r13 = t53;

    // 0x180b69bb9: mov r9, qword ptr [rbp - 0x28]
    r9 = v6152;

    // 0x180b69bbd: imul r13, r9
    r13 = v6589;

    // 0x180b69bc1: add r13, r11
    r13 = t54;

    // 0x180b69bc4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4787;

    // 0x180b69bcc: imul r8, qword ptr [rbp - 0x118]
    r8 = v3311;

    // 0x180b69bd4: mov r12, qword ptr [rbp - 0x110]
    r12 = v3330;

    // 0x180b69bdb: sub r12, r8
    r12 = t55;

    // 0x180b69bde: imul r12, qword ptr [rbp - 0x38]
    r12 = v6630;

    // 0x180b69be3: add r8, qword ptr [rbp - 0x120]
    r8 = t56;

    // 0x180b69bea: mov r11, rbx
    r11 = v6518;

    // 0x180b69bed: sub r11, r8
    r11 = t57;

    // 0x180b69bf0: sub r11, r12
    r11 = t58;

    // 0x180b69bfd: add r14, r11
    r14 = t59;

    // 0x180b69c00: add r8, r12
    r8 = t60;

    // 0x180b69c0d: add r11, r8
    r11 = t61;

    // 0x180b69c10: imul r14, r9
    r14 = v6670;

    // 0x180b69c14: add r11, r14
    r11 = t62;

    // 0x180b69c17: mov r12, rcx
    r12 = v6611;

    // 0x180b69c21: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4883;

    // 0x180b69c28: sub rbx, r8
    rbx = t63;

    // 0x180b69c2b: add rbx, r15
    rbx = t64;

    // 0x180b69c2e: imul rbx, r9
    rbx = v6731;

    // 0x180b69c32: add rbx, r8
    rbx = t65;

    // 0x180b69c49: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4896;

    // 0x180b69c50: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4922;

    // 0x180b69c54: sub rbx, r11
    rbx = t66;

    // 0x180b69c57: add rbx, r8
    rbx = t67;

    // 0x180b69c64: add r8, rbx
    r8 = t68;

    // 0x180b69c67: imul r8, r9
    r8 = v6793;

    // 0x180b69c6b: add r8, r11
    r8 = t69;

    // 0x180b69c75: add rdx, qword ptr [rbp - 0x40]
    rdx = t70;

    // 0x180b69c79: sub rdx, qword ptr [rbp - 0x48]
    rdx = t71;

    // 0x180b69c7d: add rax, r10
    rax = t72;

    // 0x180b69c80: imul rdx, r9
    rdx = v6832;

    // 0x180b69c84: add rax, rdx
    rax = t73;

    // 0x180b69c96: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4534;

    // 0x180b69c9d: mov rdx, rsi
    rdx = v6886;

    // 0x180b69cab: or rax, rdx
    rax = v6897;

    // 0x180b69cae: mov rdx, rsi
    rdx = v6886;

    // 0x180b69cb1: mov r11, rsi
    r11 = v6886;

    // 0x180b69cb4: mov r10, qword ptr [rbp - 0x108]
    r10 = v3604;

    // 0x180b69cbe: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6076;

    // 0x180b69cc2: imul rcx, rdx
    rcx = v6912;

    // 0x180b69cd8: sub rax, rsi
    rax = v6928;

    // 0x180b69cdb: mov r15, qword ptr [rbp - 0x10]
    r15 = v5922;

    // 0x180b69cdf: imul rax, r15
    rax = v6934;

    // 0x180b69ce9: mov rcx, r11
    rcx = v6908;

    // 0x180b69cf0: sub rcx, rsi
    rcx = v6966;

    // 0x180b69cf6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6181;

    // 0x180b69cfa: sub rdi, rsi
    rdi = v6986;

    // 0x180b69d00: add rax, rsi
    rax = v6944;

    // 0x180b69d03: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4759;

    // 0x180b69d07: imul rdx, rbx
    rdx = v6956;

    // 0x180b69d14: mov r13, qword ptr [rbp - 0x18]
    r13 = v5004;

    // 0x180b69d1c: sub rdi, rcx
    rdi = v7026;

    // 0x180b69d1f: add rax, rcx
    rax = v7044;

    // 0x180b69d22: imul rdi, r9
    rdi = v7048;

    // 0x180b69d26: add rax, rdi
    rax = v7064;

    // 0x180b69d36: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4935;

    // 0x180b69d47: mov rsi, rcx
    rsi = v7089;

    // 0x180b69d58: mov rdx, rsi
    rdx = v7128;

    // 0x180b69d62: mov rdx, rcx
    rdx = v7089;

    // 0x180b69d93: mov r14, qword ptr [rbp - 0x78]
    r14 = v3937;

    // 0x180b69d9b: mov r8, qword ptr [rbp - 0x80]
    r8 = v4840;

    // 0x180b69d9f: mov rdx, r8
    rdx = v7229;

    // 0x180b69da5: mov rsi, rdx
    rsi = v7233;

    // 0x180b69da8: sub rsi, rcx
    rsi = v7241;

    // 0x180b69dab: mov r11, rcx
    r11 = v7225;

    // 0x180b69dbb: imul rdi, qword ptr [rbp - 0x90]
    rdi = v7255;

    // 0x180b69dc3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4419;

    // 0x180b69dcd: sub rcx, r11
    rcx = v7269;

    // 0x180b69def: add rax, r11
    rax = v7208;

    // 0x180b69df2: sub rdx, r11
    rdx = v7307;

    // 0x180b69dfb: add rax, rsi
    rax = v7331;

    // 0x180b69dfe: sub rdx, rsi
    rdx = v7339;

    // 0x180b69e12: add rsi, rax
    rsi = v7347;

    // 0x180b69e2a: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4855;

    // 0x180b69e56: add rdi, rsi
    rdi = v7430;

    // 0x180b69e7a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3578;

    // 0x180b69e9d: add rdx, rdi
    rdx = v7494;

    // 0x180b69ea4: sub rdi, rdx
    rdi = v7490;

    // 0x180b69eb1: lea r8, [rdi + rsi]
    r8 = v7516;

    // 0x180b69eb5: imul r8, r15
    r8 = v7518;

    // 0x180b69ec9: imul rcx, rbx
    rcx = v7534;

    // 0x180b69ed7: sub rdi, rsi
    rdi = v7546;

    // 0x180b69ee7: imul r10, r9
    r10 = v7576;

    // 0x180b69eeb: add rax, r11
    rax = v7406;

    // 0x180b69eee: add rax, rdx
    rax = v7588;

    // 0x180b69ef7: add rax, rsi
    rax = v7612;

    // 0x180b69f15: pop rbp
    rbp = v2057;

    // 0x18039e066: mov rsp, r12
    rsp = v6708;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6055;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6296;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6603;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6700;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6743;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6805;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6852;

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
    rax = v7068;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18009e51e: lea rbp, [rsp + 0x70]
    rbp = 0x7fff001fefb0;

    // 0x18009e523: mov rsi, r9
    rsi = v7708;

    // 0x18009e526: mov rdi, r8
    rdi = v7686;

    // 0x18009e529: mov rax, rcx
    rax = v7694;

    // 0x18009e52d: mov rbx, qword ptr [rbp + 0x70]
    rbx = v4881;

    // 0x18009e53b: mov r10, r8
    r10 = v7686;

    // 0x18009e53e: imul r10, r9
    r10 = t74;

    // 0x18009e542: mov r8, r10
    r8 = v7877;

    // 0x18009e545: shr r8, 0x20
    r8 = t75;

    // 0x18009e549: mov rcx, r10
    rcx = v7877;

    // 0x18009e54c: shr rcx, 0x3c
    rcx = t76;

    // 0x18009e550: shr r8, cl
    r8 = t77;

    // 0x18009e553: xor r8, r10
    r8 = t78;

    // 0x18009e556: imul r8, r9
    r8 = t79;

    // 0x18009e55a: xor r8, rdi
    r8 = t80;

    // 0x18009e567: imul rcx, r8
    rcx = t81;

    // 0x18009e572: sub r9, rcx
    r9 = t82;

    // 0x18009e579: shl rax, 0x3b
    rax = t83;

    // 0x18009e57d: imul ecx, r8d, -0x4c
    rcx = t84;

    // 0x18009e581: xor cl, 0xe9
    rcx = t85;

    // 0x18009e584: imul r9d, r8d, 0xd50
    r9 = t86;

    // 0x18009e58b: xor r9d, 0xc0ab
    r9 = t87;

    // 0x18009e592: imul r10d, r8d, 0xffffe8cf
    r10 = t88;

    // 0x18009e599: xor r10d, 0xc6b1
    r10 = t89;

    // 0x18009e5a0: imul r11d, r8d, 0x58
    r11 = t90;

    // 0x18009e5a4: xor r11b, 0xb3
    r11 = t91;

    // 0x18009e5b2: imul r15, r8
    r15 = t92;

    // 0x18009e5c0: xor r14, r15
    r14 = t93;

    // 0x18009e5cd: imul r15, r8
    r15 = t94;

    // 0x18009e5db: xor r12, r15
    r12 = t95;

    // 0x18009e5e8: imul r15, r8
    r15 = t96;

    // 0x18009e5f6: xor r13, r15
    r13 = t97;

    // 0x18009e5f9: lea r15d, [r8 + r8*8]
    r15 = t98;

    // 0x18009e5fd: lea r15d, [r15 + r15*2]
    r15 = t99;

    // 0x18009e601: add r15d, r8d
    r15 = t100;

    // 0x18009e604: xor r15b, 0x88
    r15 = t101;

    // 0x18009e608: imul r8d, r8d, 0x74d45230
    r8 = t102;

    // 0x18009e60f: xor r8d, 0x258b719f
    r8 = t103;

    // 0x18009e616: or rax, rdx
    rax = t104;

    // 0x18009e646: mov cl, byte ptr [rbp + 6]
    rcx = t85;

    // 0x18009e67a: movzx ecx, word ptr [rbp + 2]
    rcx = t105;

    // 0x18009e681: movzx ecx, word ptr [rbp]
    rcx = t106;

    // 0x18009e6ba: mov r8, qword ptr [rbp - 0x20]
    r8 = v8088;

    // 0x18009e6be: mov rdx, qword ptr [rbp + 0x70]
    rdx = v4881;

    // 0x18009e6c2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7864;

    // 0x18009e6c6: xor rdi, qword ptr [rbp - 0x30]
    rdi = t107;

    // 0x18009e6ca: mov eax, ecx
    rax = t108;

    // 0x18009e6cc: and eax, 0x1ffff
    rax = t109;

    // 0x18009e6d1: shr rcx, 0x11
    rcx = t110;

    // 0x18009e6d5: mov r10, qword ptr [rbp - 0x40]
    r10 = v7932;

    // 0x18009e6df: mov r9, rdi
    r9 = v8256;

    // 0x18009e6e2: call r10
    rsp = 0x7fff001fef38;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t111;
    *(uint8_t*)0x7fff001fee4e = t112;
    *(uint8_t*)0x7fff001fee4d = t113;
    *(uint8_t*)0x7fff001fee4c = t114;
    *(uint8_t*)0x7fff001fee4b = t115;
    *(uint8_t*)0x7fff001fee4a = t116;
    *(uint8_t*)0x7fff001fee49 = t117;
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
    *(uint8_t*)0x7fff001fee7f = t118;
    *(uint8_t*)0x7fff001fee7e = t119;
    *(uint8_t*)0x7fff001fee7d = t120;
    *(uint8_t*)0x7fff001fee7c = t121;
    *(uint8_t*)0x7fff001fee7b = t122;
    *(uint8_t*)0x7fff001fee7a = t123;
    *(uint8_t*)0x7fff001fee79 = t124;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t125;
    *(uint8_t*)0x7fff001fee26 = t126;
    *(uint8_t*)0x7fff001fee25 = t127;
    *(uint8_t*)0x7fff001fee24 = t128;
    *(uint8_t*)0x7fff001fee23 = t129;
    *(uint8_t*)0x7fff001fee22 = t130;
    *(uint8_t*)0x7fff001fee21 = t131;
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
    *(uint8_t*)0x7fff001feebf = t132;
    *(uint8_t*)0x7fff001feebe = t133;
    *(uint8_t*)0x7fff001feebd = t134;
    *(uint8_t*)0x7fff001feebc = t135;
    *(uint8_t*)0x7fff001feebb = t136;
    *(uint8_t*)0x7fff001feeba = t137;
    *(uint8_t*)0x7fff001feeb9 = t138;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t139;
    *(uint8_t*)0x7fff001feec6 = t140;
    *(uint8_t*)0x7fff001feec5 = t141;
    *(uint8_t*)0x7fff001feec4 = t142;
    *(uint8_t*)0x7fff001feec3 = t143;
    *(uint8_t*)0x7fff001feec2 = t144;
    *(uint8_t*)0x7fff001feec1 = t145;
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
    *(uint8_t*)0x7fff001feee7 = t146;
    *(uint8_t*)0x7fff001feee6 = t147;
    *(uint8_t*)0x7fff001feee5 = t148;
    *(uint8_t*)0x7fff001feee4 = t149;
    *(uint8_t*)0x7fff001feee3 = t150;
    *(uint8_t*)0x7fff001feee2 = t151;
    *(uint8_t*)0x7fff001feee1 = t152;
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
    *(uint8_t*)0x7fff001feeff = t153;
    *(uint8_t*)0x7fff001feefe = t154;
    *(uint8_t*)0x7fff001feefd = t155;
    *(uint8_t*)0x7fff001feefc = t156;
    *(uint8_t*)0x7fff001feefb = t157;
    *(uint8_t*)0x7fff001feefa = t158;
    *(uint8_t*)0x7fff001feef9 = t159;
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
    *(uint8_t*)0x7fff001fef0f = t160;
    *(uint8_t*)0x7fff001fef0e = t161;
    *(uint8_t*)0x7fff001fef0d = t162;
    *(uint8_t*)0x7fff001fef0c = t163;
    *(uint8_t*)0x7fff001fef0b = t164;
    *(uint8_t*)0x7fff001fef0a = t165;
    *(uint8_t*)0x7fff001fef09 = t166;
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
    *(uint8_t*)0x7fff001fef37 = t167;
    *(uint8_t*)0x7fff001fef36 = t168;
    *(uint8_t*)0x7fff001fef35 = t169;
    *(uint8_t*)0x7fff001fef34 = t170;
    *(uint8_t*)0x7fff001fef33 = t171;
    *(uint8_t*)0x7fff001fef32 = t172;
    *(uint8_t*)0x7fff001fef31 = t173;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t174;
    *(uint8_t*)0x7fff001fef66 = t175;
    *(uint8_t*)0x7fff001fef65 = t176;
    *(uint8_t*)0x7fff001fef64 = t177;
    *(uint8_t*)0x7fff001fef63 = t178;
    *(uint8_t*)0x7fff001fef62 = t179;
    *(uint8_t*)0x7fff001fef61 = t180;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t181;
    *(uint8_t*)0x7fff001fef7e = t182;
    *(uint8_t*)0x7fff001fef7d = t183;
    *(uint8_t*)0x7fff001fef7c = t184;
    *(uint8_t*)0x7fff001fef7b = t185;
    *(uint8_t*)0x7fff001fef7a = t186;
    *(uint8_t*)0x7fff001fef79 = t187;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t188;
    *(uint8_t*)0x7fff001fefbe = t189;
    *(uint8_t*)0x7fff001fefbd = t190;
    *(uint8_t*)0x7fff001fefbc = t191;
    *(uint8_t*)0x7fff001fefbb = t192;
    *(uint8_t*)0x7fff001fefba = t193;
    *(uint8_t*)0x7fff001fefb9 = t194;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dd303: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18089b619: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18089b627: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18089b639: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18089b64b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18089b660: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180b68fa7: push rbp
    *(uint8_t*)0x7fff001fee37 = t188;
    *(uint8_t*)0x7fff001fee36 = t189;
    *(uint8_t*)0x7fff001fee35 = t190;
    *(uint8_t*)0x7fff001fee34 = t191;
    *(uint8_t*)0x7fff001fee33 = t192;
    *(uint8_t*)0x7fff001fee32 = t193;
    *(uint8_t*)0x7fff001fee31 = t194;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b68fd6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x81d09b42860caa2;

    // 0x180b68fe0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x180b69034: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2946;

    // 0x180b690a6: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xdc;
    *(uint8_t*)0x7fff001fed56 = 0x7e;
    *(uint8_t*)0x7fff001fed55 = 0x88;
    *(uint8_t*)0x7fff001fed54 = 0xa;
    *(uint8_t*)0x7fff001fed53 = 0xec;
    *(uint8_t*)0x7fff001fed52 = 0xd9;
    *(uint8_t*)0x7fff001fed51 = 0x5b;
    *(uint64_t*)0x7fff001fed50 = v3030;

    // 0x180b690b0: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3074;

    // 0x180b6912c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x22;
    *(uint8_t*)0x7fff001fed3e = 0xb8;
    *(uint8_t*)0x7fff001fed3d = 0x7c;
    *(uint8_t*)0x7fff001fed3c = 0x7c;
    *(uint8_t*)0x7fff001fed3b = 0xd2;
    *(uint8_t*)0x7fff001fed3a = 0x64;
    *(uint8_t*)0x7fff001fed39 = 0x61;
    *(uint64_t*)0x7fff001fed38 = v3235;

    // 0x180b6913f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t195;
    *(uint8_t*)0x7fff001fedfe = t196;
    *(uint8_t*)0x7fff001fedfd = t197;
    *(uint8_t*)0x7fff001fedfc = t198;
    *(uint8_t*)0x7fff001fedfb = t199;
    *(uint8_t*)0x7fff001fedfa = t200;
    *(uint8_t*)0x7fff001fedf9 = t201;
    *(uint64_t*)0x7fff001fedf8 = v3260;

    // 0x180b69150: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xc;
    *(uint8_t*)0x7fff001fed16 = 0x9a;
    *(uint8_t*)0x7fff001fed15 = 0x56;
    *(uint8_t*)0x7fff001fed14 = 0xdb;
    *(uint8_t*)0x7fff001fed13 = 0x80;
    *(uint8_t*)0x7fff001fed12 = 0xb7;
    *(uint8_t*)0x7fff001fed11 = 0x24;
    *(uint64_t*)0x7fff001fed10 = v3281;

    // 0x180b6916f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t202;
    *(uint8_t*)0x7fff001fed1e = t203;
    *(uint8_t*)0x7fff001fed1d = t204;
    *(uint8_t*)0x7fff001fed1c = t205;
    *(uint8_t*)0x7fff001fed1b = t206;
    *(uint8_t*)0x7fff001fed1a = t207;
    *(uint8_t*)0x7fff001fed19 = t208;
    *(uint64_t*)0x7fff001fed18 = v3311;

    // 0x180b6917e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t209;
    *(uint8_t*)0x7fff001fed26 = t210;
    *(uint8_t*)0x7fff001fed25 = t211;
    *(uint8_t*)0x7fff001fed24 = t212;
    *(uint8_t*)0x7fff001fed23 = t213;
    *(uint8_t*)0x7fff001fed22 = t214;
    *(uint8_t*)0x7fff001fed21 = t215;
    *(uint64_t*)0x7fff001fed20 = v3330;

    // 0x180b6919a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3372;

    // 0x180b691e0: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3459;

    // 0x180b69225: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4d3d266b810cf872;

    // 0x180b6922b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3561;

    // 0x180b6923c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3578;

    // 0x180b6930b: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x53;
    *(uint8_t*)0x7fff001fed2e = 0x4a;
    *(uint8_t*)0x7fff001fed2d = 0xf4;
    *(uint8_t*)0x7fff001fed2c = 0x92;
    *(uint8_t*)0x7fff001fed2b = 0xc7;
    *(uint8_t*)0x7fff001fed2a = 0x82;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3604;

    // 0x180b69340: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x12655507963ff55f;

    // 0x180b69372: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3937;

    // 0x180b69380: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x57;
    *(uint8_t*)0x7fff001fed0e = 0xa0;
    *(uint8_t*)0x7fff001fed0d = 0x72;
    *(uint8_t*)0x7fff001fed0c = 0x9c;
    *(uint8_t*)0x7fff001fed0b = 0x74;
    *(uint8_t*)0x7fff001fed0a = 0x36;
    *(uint8_t*)0x7fff001fed09 = 0xa4;
    *(uint64_t*)0x7fff001fed08 = v3966;

    // 0x180b693aa: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6c1105d01f1b40b2;

    // 0x180b69464: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4224;

    // 0x180b694c0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfe9d07e7d2f0ee1e;

    // 0x180b694d3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4348;

    // 0x180b69509: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x78;
    *(uint8_t*)0x7fff001fed36 = 0x18;
    *(uint8_t*)0x7fff001fed35 = 0x44;
    *(uint8_t*)0x7fff001fed34 = 0x1c;
    *(uint8_t*)0x7fff001fed33 = 0xf6;
    *(uint8_t*)0x7fff001fed32 = 0x31;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4419;

    // 0x180b6951c: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4256;

    // 0x180b69534: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4478;

    // 0x180b69545: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1745389d9b43075f;

    // 0x180b69548: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180b69556: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1745389d9b430760;

    // 0x180b69559: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xe7;
    *(uint8_t*)0x7fff001fedc6 = 0x16;
    *(uint8_t*)0x7fff001fedc5 = 0x6b;
    *(uint8_t*)0x7fff001fedc4 = 0xc9;
    *(uint8_t*)0x7fff001fedc3 = 0x2e;
    *(uint8_t*)0x7fff001fedc2 = 0x5c;
    *(uint8_t*)0x7fff001fedc1 = 0xa9;
    *(uint64_t*)0x7fff001fedc0 = v2835;

    // 0x180b69611: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x2a;
    *(uint8_t*)0x7fff001fed86 = 0xf3;
    *(uint8_t*)0x7fff001fed85 = 0x32;
    *(uint8_t*)0x7fff001fed84 = 0xf6;
    *(uint8_t*)0x7fff001fed83 = 0x79;
    *(uint8_t*)0x7fff001fed82 = 0x8b;
    *(uint8_t*)0x7fff001fed81 = 0xa5;
    *(uint64_t*)0x7fff001fed80 = v4728;

    // 0x180b6962c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4759;

    // 0x180b69665: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v4787;

    // 0x180b6966c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x3e;
    *(uint8_t*)0x7fff001fedb6 = 0x24;
    *(uint8_t*)0x7fff001fedb5 = 0x24;
    *(uint8_t*)0x7fff001fedb4 = 0xbd;
    *(uint8_t*)0x7fff001fedb3 = 0xcd;
    *(uint8_t*)0x7fff001fedb2 = 0xb5;
    *(uint8_t*)0x7fff001fedb1 = 0x1a;
    *(uint64_t*)0x7fff001fedb0 = v4840;

    // 0x180b69678: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v4855;

    // 0x180b69683: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t216;
    *(uint8_t*)0x7fff001fed7e = t217;
    *(uint8_t*)0x7fff001fed7d = t218;
    *(uint8_t*)0x7fff001fed7c = t219;
    *(uint8_t*)0x7fff001fed7b = t220;
    *(uint8_t*)0x7fff001fed7a = t221;
    *(uint8_t*)0x7fff001fed79 = t222;
    *(uint64_t*)0x7fff001fed78 = v4868;

    // 0x180b69698: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t223;
    *(uint8_t*)0x7fff001fed6e = t224;
    *(uint8_t*)0x7fff001fed6d = t225;
    *(uint8_t*)0x7fff001fed6c = t226;
    *(uint8_t*)0x7fff001fed6b = t227;
    *(uint8_t*)0x7fff001fed6a = t228;
    *(uint8_t*)0x7fff001fed69 = t229;
    *(uint64_t*)0x7fff001fed68 = v4883;

    // 0x180b696a6: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t230;
    *(uint8_t*)0x7fff001fed66 = t231;
    *(uint8_t*)0x7fff001fed65 = t232;
    *(uint8_t*)0x7fff001fed64 = t233;
    *(uint8_t*)0x7fff001fed63 = t234;
    *(uint8_t*)0x7fff001fed62 = t235;
    *(uint8_t*)0x7fff001fed61 = t236;
    *(uint64_t*)0x7fff001fed60 = v4896;

    // 0x180b696b4: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t237;
    *(uint8_t*)0x7fff001fedee = t238;
    *(uint8_t*)0x7fff001feded = t239;
    *(uint8_t*)0x7fff001fedec = t240;
    *(uint8_t*)0x7fff001fedeb = t241;
    *(uint8_t*)0x7fff001fedea = t242;
    *(uint8_t*)0x7fff001fede9 = t243;
    *(uint64_t*)0x7fff001fede8 = v4909;

    // 0x180b696bf: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t244;
    *(uint8_t*)0x7fff001fedde = t245;
    *(uint8_t*)0x7fff001feddd = t246;
    *(uint8_t*)0x7fff001feddc = t247;
    *(uint8_t*)0x7fff001feddb = t248;
    *(uint8_t*)0x7fff001fedda = t249;
    *(uint8_t*)0x7fff001fedd9 = t250;
    *(uint64_t*)0x7fff001fedd8 = v4922;

    // 0x180b696ca: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x77;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x8;
    *(uint8_t*)0x7fff001fed5c = 0xdb;
    *(uint8_t*)0x7fff001fed5b = 0x35;
    *(uint8_t*)0x7fff001fed5a = 0x3a;
    *(uint8_t*)0x7fff001fed59 = 0xbb;
    *(uint64_t*)0x7fff001fed58 = v4935;

    // 0x180b696dc: mov qword ptr [r13 + r9], rcx
    *(uint8_t*)0x7fff001ff027 = t251;
    *(uint8_t*)0x7fff001ff026 = t252;
    *(uint8_t*)0x7fff001ff025 = t253;
    *(uint8_t*)0x7fff001ff024 = t254;
    *(uint8_t*)0x7fff001ff023 = t255;
    *(uint8_t*)0x7fff001ff022 = t256;
    *(uint8_t*)0x7fff001ff021 = t257;
    *(uint64_t*)0x7fff001ff020 = v4881;

    // 0x180b696f7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x98f15678df4fe216;

    // 0x180b6970b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5004;

    // 0x180b6973e: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x34;
    *(uint8_t*)0x7fff001fed4e = 0xb3;
    *(uint8_t*)0x7fff001fed4d = 0x26;
    *(uint8_t*)0x7fff001fed4c = 0x8b;
    *(uint8_t*)0x7fff001fed4b = 0x32;
    *(uint8_t*)0x7fff001fed4a = 0xf6;
    *(uint8_t*)0x7fff001fed49 = 0xaa;
    *(uint64_t*)0x7fff001fed48 = v5075;

    // 0x180b69771: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xca;
    *(uint8_t*)0x7fff001fed96 = 0x9a;
    *(uint8_t*)0x7fff001fed95 = 0x68;
    *(uint8_t*)0x7fff001fed94 = 0x3c;
    *(uint8_t*)0x7fff001fed93 = 0xd0;
    *(uint8_t*)0x7fff001fed92 = 0x23;
    *(uint8_t*)0x7fff001fed91 = 0xf6;
    *(uint64_t*)0x7fff001fed90 = v5143;

    // 0x180b6983b: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5370;

    // 0x180b69859: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4534;

    // 0x180b69892: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xff6fde3c7bd45cda;

    // 0x180b6991a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x88;
    *(uint8_t*)0x7fff001fee16 = 0x80;
    *(uint8_t*)0x7fff001fee15 = 0x5d;
    *(uint8_t*)0x7fff001fee14 = 0xee;
    *(uint8_t*)0x7fff001fee13 = 0xee;
    *(uint8_t*)0x7fff001fee12 = 0xc;
    *(uint8_t*)0x7fff001fee11 = 0x4d;
    *(uint64_t*)0x7fff001fee10 = v5662;

    // 0x180b6994b: lea eax, [rsi + rcx]
    *(bytes<0>*)<sym> = t258;

    // 0x180b6994e: and eax, r11d
    *(bytes<0>*)<sym> = t259;

    // 0x180b6996a: cmp ebx, eax
    *(bytes<0>*)<sym> = t260;

    // 0x180b69970: add edx, esi
    *(bytes<0>*)<sym> = t261;

    // 0x180b69972: add r8d, edx
    *(bytes<0>*)<sym> = t262;

    // 0x180b6998a: add ecx, r8d
    *(bytes<0>*)<sym> = t263;

    // 0x180b6998d: and ebx, r11d
    *(bytes<0>*)<sym> = t264;

    // 0x180b69993: cmp edi, ebx
    *(bytes<0>*)<sym> = t265;

    // 0x180b6999b: test edx, 0xffffff
    *(bytes<0>*)<sym> = t266;

    // 0x180b699a5: and edi, esi
    *(bytes<0>*)<sym> = t267;

    // 0x180b699a7: or edi, r8d
    *(bytes<0>*)<sym> = t268;

    // 0x180b699aa: add edi, ecx
    *(bytes<0>*)<sym> = t269;

    // 0x180b699ec: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5922;

    // 0x180b69a23: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = 0x88;
    *(uint8_t*)0x7fff001fee46 = 0x80;
    *(uint8_t*)0x7fff001fee45 = 0x5d;
    *(uint8_t*)0x7fff001fee44 = 0xee;
    *(uint8_t*)0x7fff001fee43 = 0xee;
    *(uint8_t*)0x7fff001fee42 = 0xc;
    *(uint8_t*)0x7fff001fee41 = 0x4d;
    *(uint64_t*)0x7fff001fee40 = v5670;

    // 0x180b69a29: mov qword ptr [r9 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
    *(uint64_t*)0x7fff001fee48 = v6055;

    // 0x180b69a39: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6076;

    // 0x180b69a76: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6152;

    // 0x180b69a94: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x34;
    *(uint8_t*)0x7fff001fee06 = 0x25;
    *(uint8_t*)0x7fff001fee05 = 0xd;
    *(uint8_t*)0x7fff001fee04 = 0x87;
    *(uint8_t*)0x7fff001fee03 = 0xdf;
    *(uint8_t*)0x7fff001fee02 = 0x93;
    *(uint8_t*)0x7fff001fee01 = 0xf6;
    *(uint64_t*)0x7fff001fee00 = v6181;

    // 0x180b69a9e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6202;

    // 0x180b69ab3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t277;
    *(uint8_t*)0x7fff001fedf6 = t278;
    *(uint8_t*)0x7fff001fedf5 = t279;
    *(uint8_t*)0x7fff001fedf4 = t280;
    *(uint8_t*)0x7fff001fedf3 = t281;
    *(uint8_t*)0x7fff001fedf2 = t282;
    *(uint8_t*)0x7fff001fedf1 = t283;
    *(uint64_t*)0x7fff001fedf0 = v6230;

    // 0x180b69ade: mov qword ptr [r9 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t284;
    *(uint8_t*)0x7fff001fee7e = t285;
    *(uint8_t*)0x7fff001fee7d = t286;
    *(uint8_t*)0x7fff001fee7c = t287;
    *(uint8_t*)0x7fff001fee7b = t288;
    *(uint8_t*)0x7fff001fee7a = t289;
    *(uint8_t*)0x7fff001fee79 = t290;
    *(uint64_t*)0x7fff001fee78 = v6296;

    // 0x180b69b4c: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t291;
    *(uint8_t*)0x7fff001fedee = t292;
    *(uint8_t*)0x7fff001feded = t293;
    *(uint8_t*)0x7fff001fedec = t294;
    *(uint8_t*)0x7fff001fedeb = t295;
    *(uint8_t*)0x7fff001fedea = t296;
    *(uint8_t*)0x7fff001fede9 = t297;
    *(uint64_t*)0x7fff001fede8 = v6423;

    // 0x180b69bc8: mov qword ptr [rcx + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t298;
    *(uint8_t*)0x7fff001feebe = t299;
    *(uint8_t*)0x7fff001feebd = t300;
    *(uint8_t*)0x7fff001feebc = t301;
    *(uint8_t*)0x7fff001feebb = t302;
    *(uint8_t*)0x7fff001feeba = t303;
    *(uint8_t*)0x7fff001feeb9 = t304;
    *(uint64_t*)0x7fff001feeb8 = v6603;

    // 0x180b69c1a: mov qword ptr [rcx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t305;
    *(uint8_t*)0x7fff001feec6 = t306;
    *(uint8_t*)0x7fff001feec5 = t307;
    *(uint8_t*)0x7fff001feec4 = t308;
    *(uint8_t*)0x7fff001feec3 = t309;
    *(uint8_t*)0x7fff001feec2 = t310;
    *(uint8_t*)0x7fff001feec1 = t311;
    *(uint64_t*)0x7fff001feec0 = v6700;

    // 0x180b69c35: mov qword ptr [rcx + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t312;
    *(uint8_t*)0x7fff001feefe = t313;
    *(uint8_t*)0x7fff001feefd = t314;
    *(uint8_t*)0x7fff001feefc = t315;
    *(uint8_t*)0x7fff001feefb = t316;
    *(uint8_t*)0x7fff001feefa = t317;
    *(uint8_t*)0x7fff001feef9 = t318;
    *(uint64_t*)0x7fff001feef8 = v6743;

    // 0x180b69c6e: mov qword ptr [rcx + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t319;
    *(uint8_t*)0x7fff001fef0e = t320;
    *(uint8_t*)0x7fff001fef0d = t321;
    *(uint8_t*)0x7fff001fef0c = t322;
    *(uint8_t*)0x7fff001fef0b = t323;
    *(uint8_t*)0x7fff001fef0a = t324;
    *(uint8_t*)0x7fff001fef09 = t325;
    *(uint64_t*)0x7fff001fef08 = v6805;

    // 0x180b69c87: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
    *(uint64_t*)0x7fff001fef60 = v6852;

    // 0x180b69d29: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb4 = 0x87;
    *(uint64_t*)0x7fff001fefb0 = v7068;

    // 0x180b69d50: cmp eax, edx
    *(bytes<0>*)<sym> = 0x3abbe5;

    // 0x180b69d6c: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x8db35;

    // 0x180b69e15: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7377;

    // 0x180b69e59: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v7442;

    // 0x180b69e68: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7461;

    // 0x18039e069: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x18039e06e;

    // 0x18039e076: call 0x18009e50e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x18039e07b;

    // 0x18009e50e: push rbp
    *(uint8_t*)0x7fff001feff7 = t333;
    *(uint8_t*)0x7fff001feff6 = t334;
    *(uint8_t*)0x7fff001feff5 = t335;
    *(uint8_t*)0x7fff001feff4 = t336;
    *(uint8_t*)0x7fff001feff3 = t337;
    *(uint8_t*)0x7fff001feff2 = t338;
    *(uint8_t*)0x7fff001feff1 = t339;
    *(uint64_t*)0x7fff001feff0 = v7736;

    // 0x18009e50f: push r15
    *(uint8_t*)0x7fff001fefef = t340;
    *(uint8_t*)0x7fff001fefee = t341;
    *(uint8_t*)0x7fff001fefed = t342;
    *(uint8_t*)0x7fff001fefec = t343;
    *(uint8_t*)0x7fff001fefeb = t344;
    *(uint8_t*)0x7fff001fefea = t345;
    *(uint8_t*)0x7fff001fefe9 = t346;
    *(uint64_t*)0x7fff001fefe8 = v7702;

    // 0x18009e511: push r14
    *(uint8_t*)0x7fff001fefe7 = t347;
    *(uint8_t*)0x7fff001fefe6 = t348;
    *(uint8_t*)0x7fff001fefe5 = t349;
    *(uint8_t*)0x7fff001fefe4 = t350;
    *(uint8_t*)0x7fff001fefe3 = t351;
    *(uint8_t*)0x7fff001fefe2 = t352;
    *(uint8_t*)0x7fff001fefe1 = t353;
    *(uint64_t*)0x7fff001fefe0 = v7706;

    // 0x18009e513: push r13
    *(uint8_t*)0x7fff001fefdf = t354;
    *(uint8_t*)0x7fff001fefde = t355;
    *(uint8_t*)0x7fff001fefdd = t356;
    *(uint8_t*)0x7fff001fefdc = t357;
    *(uint8_t*)0x7fff001fefdb = t358;
    *(uint8_t*)0x7fff001fefda = t359;
    *(uint8_t*)0x7fff001fefd9 = t360;
    *(uint64_t*)0x7fff001fefd8 = v7726;

    // 0x18009e515: push r12
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x60;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x4;
    *(uint64_t*)0x7fff001fefd0 = v7716;

    // 0x18009e517: push rsi
    *(uint8_t*)0x7fff001fefcf = t361;
    *(uint8_t*)0x7fff001fefce = t362;
    *(uint8_t*)0x7fff001fefcd = t363;
    *(uint8_t*)0x7fff001fefcc = t364;
    *(uint8_t*)0x7fff001fefcb = t365;
    *(uint8_t*)0x7fff001fefca = t366;
    *(uint8_t*)0x7fff001fefc9 = t367;
    *(uint64_t*)0x7fff001fefc8 = v7722;

    // 0x18009e518: push rdi
    *(uint8_t*)0x7fff001fefc7 = t368;
    *(uint8_t*)0x7fff001fefc6 = t369;
    *(uint8_t*)0x7fff001fefc5 = t370;
    *(uint8_t*)0x7fff001fefc4 = t371;
    *(uint8_t*)0x7fff001fefc3 = t372;
    *(uint8_t*)0x7fff001fefc2 = t373;
    *(uint8_t*)0x7fff001fefc1 = t374;
    *(uint64_t*)0x7fff001fefc0 = v7680;

    // 0x18009e519: push rbx
    *(uint8_t*)0x7fff001fefbf = t375;
    *(uint8_t*)0x7fff001fefbe = t376;
    *(uint8_t*)0x7fff001fefbd = t377;
    *(uint8_t*)0x7fff001fefbc = t378;
    *(uint8_t*)0x7fff001fefbb = t379;
    *(uint8_t*)0x7fff001fefba = t380;
    *(uint8_t*)0x7fff001fefb9 = t381;
    *(uint64_t*)0x7fff001fefb8 = v7714;

    // 0x18009e575: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fef77 = t382;
    *(uint8_t*)0x7fff001fef76 = t383;
    *(uint8_t*)0x7fff001fef75 = t384;
    *(uint8_t*)0x7fff001fef74 = t385;
    *(uint8_t*)0x7fff001fef73 = t386;
    *(uint8_t*)0x7fff001fef72 = t387;
    *(uint8_t*)0x7fff001fef71 = t388;
    *(uint64_t*)0x7fff001fef70 = v7932;

    // 0x18009e57d: imul ecx, r8d, -0x4c
    *(bytes<0>*)<sym> = t389;

    // 0x18009e584: imul r9d, r8d, 0xd50
    *(bytes<0>*)<sym> = t390;

    // 0x18009e58b: xor r9d, 0xc0ab
    *(bytes<0>*)<sym> = t391;

    // 0x18009e592: imul r10d, r8d, 0xffffe8cf
    *(bytes<0>*)<sym> = t392;

    // 0x18009e599: xor r10d, 0xc6b1
    *(bytes<0>*)<sym> = t393;

    // 0x18009e5a0: imul r11d, r8d, 0x58
    *(bytes<0>*)<sym> = t394;

    // 0x18009e5f9: lea r15d, [r8 + r8*8]
    *(bytes<0>*)<sym> = t395;

    // 0x18009e5fd: lea r15d, [r15 + r15*2]
    *(bytes<0>*)<sym> = t396;

    // 0x18009e601: add r15d, r8d
    *(bytes<0>*)<sym> = t397;

    // 0x18009e608: imul r8d, r8d, 0x74d45230
    *(bytes<0>*)<sym> = t398;

    // 0x18009e60f: xor r8d, 0x258b719f
    *(bytes<0>*)<sym> = t399;

    // 0x18009e619: mov byte ptr [rbp + 6], cl
    *(uint8_t*)0x7fff001fefb6 = t400;
    *(uint8_t*)0x7fff001fefb6 = t400;

    // 0x18009e61c: mov word ptr [rbp + 2], r9w
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint16_t*)0x7fff001fefb2 = t403;

    // 0x18009e621: mov word ptr [rbp], r10w
    *(uint8_t*)0x7fff001fefb1 = t404;
    *(uint16_t*)0x7fff001fefb0 = t405;

    // 0x18009e626: mov byte ptr [rbp + 5], r11b
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb5 = t406;

    // 0x18009e62a: mov byte ptr [rbp + 7], r15b
    *(uint8_t*)0x7fff001fefb7 = t407;
    *(uint8_t*)0x7fff001fefb7 = t407;

    // 0x18009e62e: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fef87 = t408;
    *(uint8_t*)0x7fff001fef86 = t409;
    *(uint8_t*)0x7fff001fef85 = t410;
    *(uint8_t*)0x7fff001fef84 = t411;
    *(uint8_t*)0x7fff001fef83 = t412;
    *(uint8_t*)0x7fff001fef82 = t413;
    *(uint8_t*)0x7fff001fef81 = t414;
    *(uint64_t*)0x7fff001fef80 = v8016;

    // 0x18009e632: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fef7f = t415;
    *(uint8_t*)0x7fff001fef7e = t416;
    *(uint8_t*)0x7fff001fef7d = t417;
    *(uint8_t*)0x7fff001fef7c = t418;
    *(uint8_t*)0x7fff001fef7b = t419;
    *(uint8_t*)0x7fff001fef7a = t420;
    *(uint8_t*)0x7fff001fef79 = t421;
    *(uint64_t*)0x7fff001fef78 = v8031;

    // 0x18009e636: mov dword ptr [rbp - 0x14], r8d
    *(uint8_t*)0x7fff001fef9f = t422;
    *(uint8_t*)0x7fff001fef9e = t423;
    *(uint8_t*)0x7fff001fef9d = t424;
    *(uint8_t*)0x7fff001fef9c = t425;
    *(uint32_t*)0x7fff001fef9c = v8080;

    // 0x18009e63a: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fef8f = t426;
    *(uint8_t*)0x7fff001fef8e = t427;
    *(uint8_t*)0x7fff001fef8d = t428;
    *(uint8_t*)0x7fff001fef8c = t429;
    *(uint8_t*)0x7fff001fef8b = t430;
    *(uint8_t*)0x7fff001fef8a = t431;
    *(uint8_t*)0x7fff001fef89 = t432;
    *(uint64_t*)0x7fff001fef88 = v8046;

    // 0x18009e63e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fef97 = t433;
    *(uint8_t*)0x7fff001fef96 = t434;
    *(uint8_t*)0x7fff001fef95 = t435;
    *(uint8_t*)0x7fff001fef94 = t436;
    *(uint8_t*)0x7fff001fef93 = t437;
    *(uint8_t*)0x7fff001fef92 = t438;
    *(uint8_t*)0x7fff001fef91 = t439;
    *(uint64_t*)0x7fff001fef90 = v8088;

    // 0x18009e642: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fefa7 = t440;
    *(uint8_t*)0x7fff001fefa6 = t441;
    *(uint8_t*)0x7fff001fefa5 = t442;
    *(uint8_t*)0x7fff001fefa4 = t443;
    *(uint8_t*)0x7fff001fefa3 = t444;
    *(uint8_t*)0x7fff001fefa2 = t445;
    *(uint8_t*)0x7fff001fefa1 = t446;
    *(uint64_t*)0x7fff001fefa0 = v7864;

    // 0x18009e649: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fefaf = t400;
    *(uint8_t*)0x7fff001fefaf = t400;

    // 0x18009e65e: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18009e67a: movzx ecx, word ptr [rbp + 2]
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t447;

    // 0x18009e681: movzx ecx, word ptr [rbp]
    *(bytes<0>*)<sym> = t405;
    *(bytes<0>*)<sym> = t448;

    // 0x18009e687: add qword ptr [rsi + 0x88], rax
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v8215;

    // 0x18009e691: test byte ptr [rbp + 5], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18009e6ca: mov eax, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x18009e6cc: and eax, 0x1ffff
    *(bytes<0>*)<sym> = t450;

    // 0x18009e6da: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fef67 = t451;
    *(uint8_t*)0x7fff001fef66 = t452;
    *(uint8_t*)0x7fff001fef65 = t453;
    *(uint8_t*)0x7fff001fef64 = t454;
    *(uint8_t*)0x7fff001fef63 = t455;
    *(uint8_t*)0x7fff001fef62 = t456;
    *(uint8_t*)0x7fff001fef61 = t457;
    *(uint64_t*)0x7fff001fef60 = v8267;

    // 0x18009e6e2: call r10
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0x9;
    *(uint8_t*)0x7fff001fef39 = 0xe6;
    *(uint64_t*)0x7fff001fef38 = 0x18009e6e5;

    // 0x88a2129fd6652782: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t458;
    *(uint8_t*)0x1ffb0 = t458;

    // 0x88a2129fd6652784: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t459;
    *(uint8_t*)0x1ffb0 = t459;

    // 0x88a2129fd6652786: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t460;
    *(uint8_t*)0x1ffb0 = t460;

    // 0x88a2129fd6652788: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t461;
    *(uint8_t*)0x1ffb0 = t461;

    // 0x88a2129fd665278a: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t462;
    *(uint8_t*)0x1ffb0 = t462;

    // 0x88a2129fd665278c: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t463;
    *(uint8_t*)0x1ffb0 = t463;

    // 0x88a2129fd665278e: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t464;
    *(uint8_t*)0x1ffb0 = t464;

    // 0x88a2129fd6652790: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t465;
    *(uint8_t*)0x1ffb0 = t465;

    // 0x88a2129fd6652792: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t466;
    *(uint8_t*)0x1ffb0 = t466;

    // 0x88a2129fd6652794: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t467;
    *(uint8_t*)0x1ffb0 = t467;

    // 0x88a2129fd6652796: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t468;
    *(uint8_t*)0x1ffb0 = t468;

    // 0x88a2129fd6652798: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t469;
    *(uint8_t*)0x1ffb0 = t469;

    // 0x88a2129fd665279a: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t470;
    *(uint8_t*)0x1ffb0 = t470;

    // 0x88a2129fd665279c: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t471;
    *(uint8_t*)0x1ffb0 = t471;

    // 0x88a2129fd665279e: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t472;
    *(uint8_t*)0x1ffb0 = t472;

    // 0x88a2129fd66527a0: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t473;
    *(uint8_t*)0x1ffb0 = t473;

    // 0x88a2129fd66527a2: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t474;
    *(uint8_t*)0x1ffb0 = t474;

    // 0x88a2129fd66527a4: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t475;
    *(uint8_t*)0x1ffb0 = t475;

    // 0x88a2129fd66527a6: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t476;
    *(uint8_t*)0x1ffb0 = t476;

    // 0x88a2129fd66527a8: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t477;
    *(uint8_t*)0x1ffb0 = t477;

    // 0x88a2129fd66527aa: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t478;
    *(uint8_t*)0x1ffb0 = t478;

    // 0x88a2129fd66527ac: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t479;
    *(uint8_t*)0x1ffb0 = t479;

    // 0x88a2129fd66527ae: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t480;
    *(uint8_t*)0x1ffb0 = t480;

    // 0x88a2129fd66527b0: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t481;
    *(uint8_t*)0x1ffb0 = t481;

    // 0x88a2129fd66527b2: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t482;
    *(uint8_t*)0x1ffb0 = t482;

    // 0x88a2129fd66527b4: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t483;
    *(uint8_t*)0x1ffb0 = t483;

    // 0x88a2129fd66527b6: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t484;
    *(uint8_t*)0x1ffb0 = t484;

    // 0x88a2129fd66527b8: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t485;
    *(uint8_t*)0x1ffb0 = t485;

    // 0x88a2129fd66527ba: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t486;
    *(uint8_t*)0x1ffb0 = t486;

    // 0x88a2129fd66527bc: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t487;
    *(uint8_t*)0x1ffb0 = t487;

    // 0x88a2129fd66527be: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t488;
    *(uint8_t*)0x1ffb0 = t488;

    // 0x88a2129fd66527c0: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t489;
    *(uint8_t*)0x1ffb0 = t489;

    // 0x88a2129fd66527c2: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t490;
    *(uint8_t*)0x1ffb0 = t490;

    // 0x88a2129fd66527c4: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t491;
    *(uint8_t*)0x1ffb0 = t491;

    // 0x88a2129fd66527c6: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t492;
    *(uint8_t*)0x1ffb0 = t492;

    // 0x88a2129fd66527c8: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t493;
    *(uint8_t*)0x1ffb0 = t493;

    // 0x88a2129fd66527ca: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t494;
    *(uint8_t*)0x1ffb0 = t494;

    // 0x88a2129fd66527cc: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t495;
    *(uint8_t*)0x1ffb0 = t495;

    // 0x88a2129fd66527ce: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t496;
    *(uint8_t*)0x1ffb0 = t496;

    // 0x88a2129fd66527d0: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t497;
    *(uint8_t*)0x1ffb0 = t497;

    // 0x88a2129fd66527d2: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t498;
    *(uint8_t*)0x1ffb0 = t498;

    // 0x88a2129fd66527d4: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t499;
    *(uint8_t*)0x1ffb0 = t499;

    // 0x88a2129fd66527d6: add byte ptr [rax], al
    *(uint8_t*)0x1ffb0 = t500;
    *(uint8_t*)0x1ffb0 = t500;
```
