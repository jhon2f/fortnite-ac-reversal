# Devirtualized pseudocode — chain driver_140473517

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140473517` |
| seed | `0xeb20f01209d2a118` |
| insns_emulated | `3872` |
| expected_insns | `1206` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1458` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1135 |
| raw mem_writes | 6458 |
| stmts after lifting | 2469 |
| constant-only writes before fold | 1450 |
| constant-only writes after fold  | 1450 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 779 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff080
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x145a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3324 - v3033)
    t4 = (v3326 + v3317)
    t5 = (v3342 + v3334)
    t6 = (v3352 + v3033)
    t7 = (v3511 - v3033)
    t8 = (v3532 + v3033)
    t9 = (v4421 - v4423)
   t10 = (v4425 + v4414)
   t11 = (v4441 - v4423)
   t12 = (v4433 - v4453)
   t13 = (v4465 + v4457)
   t14 = (v4443 - v4453)
   t15 = (v4453 + v4423)
   t16 = (v4483 + v4487)
   t17 = (v4475 - v4487)
   t18 = (v6231 ^ v6227)
   t19 = (v6233 * v6227)
   t20 = (v6244 >> 0x3c)
   t21 = (v6272 >> 0x20)
   t22 = zext<?>(v6283)
   t23 = (v6276 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
   t24 = (v6286 ^ v6240)
   t25 = (v6302 ^ v6300)
   t26 = (v6306 * v6300)
   t27 = (v6317 >> 0x3c)
   t28 = (v6326 >> 0x20)
   t29 = zext<?>(v6337)
   t30 = (v6330 >> (zext<64>(extract<7:0>(v6319)) & 0x3f))
   t31 = (v6293 * v6227)
   t32 = (v6340 ^ v6313)
   t33 = (v6351 * v6300)
   t34 = (v6347 ^ v6358)
   t35 = concat(0x0, ((v6438 == 1) ? 0x1 : 0x0))
   t36 = (v6444 ^ v6442)
   t37 = (v6448 * v6442)
   t38 = (v6459 >> 0x3c)
   t39 = (v6468 >> 0x20)
   t40 = zext<?>(v6479)
   t41 = (v6472 >> (zext<64>(extract<7:0>(v6461)) & 0x3f))
   t42 = zext<?>(v6489)
   t43 = (v6482 ^ v6455)
   t44 = (v6497 * v6442)
   t45 = (v6504 ^ v6358)
   t46 = concat(0x0, ((v6530 == 1) ? 0x1 : 0x0))
   t47 = (v6536 ^ v6534)
   t48 = (v6538 * v6534)
   t49 = (v6549 >> 0x3c)
   t50 = (v6558 >> 0x20)
   t51 = zext<?>(v6569)
   t52 = (v6562 >> (zext<64>(extract<7:0>(v6551)) & 0x3f))
   t53 = (v6572 ^ v6545)
   t54 = (v6579 * v6534)
   t55 = (v6586 ^ v6358)
   t56 = concat(0x0, ((v6605 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v6611)
   t58 = zext<?>(v6619)
   t59 = (v6631 ^ v6629)
   t60 = (v6633 * v6629)
   t61 = (v6644 >> 0x3c)
   t62 = (v6653 >> 0x20)
   t63 = zext<?>(v6664)
   t64 = (v6657 >> (zext<64>(extract<7:0>(v6646)) & 0x3f))
   t65 = (v6667 ^ v6640)
   t66 = (v6674 * v6629)
   t67 = (v6681 ^ v6358)
   t68 = (v6685 - v5636)
   t69 = (v6692 - v6377)
   t70 = (v6708 - v6412)
   t71 = (v6724 + v6716)
   t72 = (v6726 * v6627)
   t73 = (v6752 + v6760)
   t74 = (v6804 - v6806)
   t75 = (v6839 - v6822)
   t76 = (v6796 + v6860)
   t77 = (v6808 - v6880)
   t78 = (v6876 + v6822)
   t79 = -(v6896)
   t80 = (v6976 - v6964)
   t81 = (v6994 - v6896)
   t82 = (v7004 - v6964)
   t83 = (v7028 - v7020)
   t84 = (v7020 + v6896)
   t85 = (v7060 - v7078)
   t86 = (v7068 + v7078)
   t87 = (v7082 * v6627)
   t88 = (v7090 + v7098)
   t89 = (v7110 - v6992)
   t90 = (v7179 - v7169)
   t91 = (v7112 - v7197)
   t92 = (v7181 - v7169)
   t93 = (v7213 - v7193)
   t94 = (v7238 - v7169)
   t95 = (v7240 - v7193)
   t96 = (v7193 + v7169)
   t97 = (v7268 + v7292)
   t98 = (v7306 - v7302)
   t99 = (v7284 + v7302)
  t100 = (v7308 * v6627)
  t101 = (v7316 + v7335)
  t102 = (v7347 - v7231)
  t103 = (v7368 + v7360)
  t104 = (v7394 * v7370)
  t105 = zext<?>(v7438)
  t106 = zext<?>(v7446)
  t107 = zext<?>(v7451)
  t108 = (v7460 - v6841)
  t109 = (v7462 + v7481)
  t110 = zext<?>(v7517)
  t111 = zext<?>(v7525)
  t112 = (v7436 >> 0x1c)
  t113 = zext<?>(v7558)
  t114 = zext<?>(v7561)
  t115 = concat(0x0, (((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, (((~(v7595) & ~(v7599)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v7603)
  t118 = zext<?>(v7614)
  t119 = zext<?>(v7622)
  t120 = zext<?>(v7631)
  t121 = zext<?>(v7640)
  t122 = (v7632 << 0x1c)
  t123 = (v7526 | v7648)
  t124 = (v7680 >> 0x38)
  t125 = concat(0x0, extract<7:0>(v7682))
  t126 = concat(0x0, (((~(v7715) & ~(v7719)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v7740)
  t128 = concat(extract<63:8>(v7741), ((v7754 == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, ((((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0) & ((v7754 == 1) ? 0x1 : 0x0)))
  t130 = concat(0x0, (((((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0) & ((v7754 == 1) ? 0x1 : 0x0)) | (((~(v7715) & ~(v7719)) == 1) ? 0x1 : 0x0)))
  t131 = concat(extract<63:8>(v7339), (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v7834)
  t133 = zext<?>(v7843)
  t134 = concat(0x0, ((v7857 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, v7697)
  t136 = concat(0x0, (v7697 + (((((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0) & ((v7754 == 1) ? 0x1 : 0x0)) | (((~(v7715) & ~(v7719)) == 1) ? 0x1 : 0x0))))
  t137 = concat(0x0, ((((~(v7595) & ~(v7599)) == 1) ? 0x1 : 0x0) & ((v7857 == 1) ? 0x1 : 0x0)))
  t138 = concat(0x0, (((((~(v7595) & ~(v7599)) == 1) ? 0x1 : 0x0) & ((v7857 == 1) ? 0x1 : 0x0)) | (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0)))
  t139 = concat(0x0, ((((((~(v7595) & ~(v7599)) == 1) ? 0x1 : 0x0) & ((v7857 == 1) ? 0x1 : 0x0)) | (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7682)))
  t140 = concat(0x0, ((v7697 + (((((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0) & ((v7754 == 1) ? 0x1 : 0x0)) | (((~(v7715) & ~(v7719)) == 1) ? 0x1 : 0x0))) - ((((((~(v7595) & ~(v7599)) == 1) ? 0x1 : 0x0) & ((v7857 == 1) ? 0x1 : 0x0)) | (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7682))))
  t141 = (v7909 & v7655)
  t142 = zext<?>(v7919)
  t143 = (v7920 << 0x38)
  t144 = (v7911 | v7922)
  t145 = (v7958 * v7929)
  t146 = (v7929 + v7950)
  t147 = (v7960 + v7950)
  t148 = (v7972 - v7982)
  t149 = (v8010 - v7982)
  t150 = (v8034 + v8026)
  t151 = (v7938 + v7462)
  t152 = (v8044 - v7982)
  t153 = (v8054 + v7982)
  t154 = (v8078 - v8096)
  t155 = (v8086 + v8096)
  t156 = (v8116 + v8108)
  t157 = (v8100 * v8126)
  t158 = (v8118 + v8128)
  t159 = (v8211 * v8126)
  t160 = (v8219 + v8203)
  t161 = (v8269 | v8126)
  t162 = (v8287 * v8285)
  t163 = (v8293 + v8289)
  t164 = (v8295 * v3074)
  t165 = (v8327 - v8320)
  t166 = (v8329 + v8348)
  t167 = (v8549 - v8547)
  t168 = (v8563 - v8547)
  t169 = (v8565 - v8559)
  t170 = (v8583 + v8559)
  t171 = (v8547 + v8587)
  t172 = -(v8587)
  t173 = (v8603 * v8283)
  t174 = (v8613 + v8595)
  t175 = (v8356 + v8329)
  t176 = (v8682 - v8465)
  t177 = (v8726 * v8611)
  t178 = (v8852 * v8611)
  t179 = (v8904 + v8860)
  t180 = (v8920 + v8912)
  t181 = (v8922 + v6764)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2050)
  t190 = extract<55:48>(v2050)
  t191 = extract<47:40>(v2050)
  t192 = extract<39:32>(v2050)
  t193 = extract<31:24>(v2050)
  t194 = extract<23:16>(v2050)
  t195 = extract<15:8>(v2050)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2058)
  t204 = extract<55:48>(v2058)
  t205 = extract<47:40>(v2058)
  t206 = extract<39:32>(v2058)
  t207 = extract<31:24>(v2058)
  t208 = extract<23:16>(v2058)
  t209 = extract<15:8>(v2058)
  t210 = extract<63:56>(v2056)
  t211 = extract<55:48>(v2056)
  t212 = extract<47:40>(v2056)
  t213 = extract<39:32>(v2056)
  t214 = extract<31:24>(v2056)
  t215 = extract<23:16>(v2056)
  t216 = extract<15:8>(v2056)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2055)
  t232 = extract<55:48>(v2055)
  t233 = extract<47:40>(v2055)
  t234 = extract<39:32>(v2055)
  t235 = extract<31:24>(v2055)
  t236 = extract<23:16>(v2055)
  t237 = extract<15:8>(v2055)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v2403)
  t246 = extract<55:48>(v2403)
  t247 = extract<47:40>(v2403)
  t248 = extract<39:32>(v2403)
  t249 = extract<31:24>(v2403)
  t250 = extract<23:16>(v2403)
  t251 = extract<15:8>(v2403)
  t252 = extract<63:56>(v2059)
  t253 = extract<55:48>(v2059)
  t254 = extract<47:40>(v2059)
  t255 = extract<39:32>(v2059)
  t256 = extract<31:24>(v2059)
  t257 = extract<23:16>(v2059)
  t258 = extract<15:8>(v2059)
  t259 = extract<63:56>(v2049)
  t260 = extract<55:48>(v2049)
  t261 = extract<47:40>(v2049)
  t262 = extract<39:32>(v2049)
  t263 = extract<31:24>(v2049)
  t264 = extract<23:16>(v2049)
  t265 = extract<15:8>(v2049)
  t266 = extract<63:56>(v2994)
  t267 = extract<55:48>(v2994)
  t268 = extract<47:40>(v2994)
  t269 = extract<39:32>(v2994)
  t270 = extract<31:24>(v2994)
  t271 = extract<23:16>(v2994)
  t272 = extract<15:8>(v2994)
  t273 = extract<63:56>(v3007)
  t274 = extract<55:48>(v3007)
  t275 = extract<47:40>(v3007)
  t276 = extract<39:32>(v3007)
  t277 = extract<31:24>(v3007)
  t278 = extract<23:16>(v3007)
  t279 = extract<15:8>(v3007)
  t280 = extract<63:56>(v3048)
  t281 = extract<55:48>(v3048)
  t282 = extract<47:40>(v3048)
  t283 = extract<39:32>(v3048)
  t284 = extract<31:24>(v3048)
  t285 = extract<23:16>(v3048)
  t286 = extract<15:8>(v3048)
  t287 = extract<63:56>(v3074)
  t288 = extract<55:48>(v3074)
  t289 = extract<47:40>(v3074)
  t290 = extract<39:32>(v3074)
  t291 = extract<31:24>(v3074)
  t292 = extract<23:16>(v3074)
  t293 = extract<15:8>(v3074)
  t294 = extract<63:56>(v3087)
  t295 = extract<55:48>(v3087)
  t296 = extract<47:40>(v3087)
  t297 = extract<39:32>(v3087)
  t298 = extract<31:24>(v3087)
  t299 = extract<23:16>(v3087)
  t300 = extract<15:8>(v3087)
  t301 = extract<63:56>(v3100)
  t302 = extract<55:48>(v3100)
  t303 = extract<47:40>(v3100)
  t304 = extract<39:32>(v3100)
  t305 = extract<31:24>(v3100)
  t306 = extract<23:16>(v3100)
  t307 = extract<15:8>(v3100)
  t308 = extract<63:56>(v3113)
  t309 = extract<55:48>(v3113)
  t310 = extract<47:40>(v3113)
  t311 = extract<39:32>(v3113)
  t312 = extract<31:24>(v3113)
  t313 = extract<23:16>(v3113)
  t314 = extract<15:8>(v3113)
  t315 = extract<63:56>(v3126)
  t316 = extract<55:48>(v3126)
  t317 = extract<47:40>(v3126)
  t318 = extract<39:32>(v3126)
  t319 = extract<31:24>(v3126)
  t320 = extract<23:16>(v3126)
  t321 = extract<15:8>(v3126)
  t322 = extract<63:56>(v3139)
  t323 = extract<55:48>(v3139)
  t324 = extract<47:40>(v3139)
  t325 = extract<39:32>(v3139)
  t326 = extract<31:24>(v3139)
  t327 = extract<23:16>(v3139)
  t328 = extract<15:8>(v3139)
  t329 = extract<63:56>(v3356)
  t330 = extract<55:48>(v3356)
  t331 = extract<47:40>(v3356)
  t332 = extract<39:32>(v3356)
  t333 = extract<31:24>(v3356)
  t334 = extract<23:16>(v3356)
  t335 = extract<15:8>(v3356)
  t336 = extract<63:56>(v3033)
  t337 = extract<55:48>(v3033)
  t338 = extract<47:40>(v3033)
  t339 = extract<39:32>(v3033)
  t340 = extract<31:24>(v3033)
  t341 = extract<23:16>(v3033)
  t342 = extract<15:8>(v3033)
  t343 = extract<63:56>(v3536)
  t344 = extract<55:48>(v3536)
  t345 = extract<47:40>(v3536)
  t346 = extract<39:32>(v3536)
  t347 = extract<31:24>(v3536)
  t348 = extract<23:16>(v3536)
  t349 = extract<15:8>(v3536)
  t350 = extract<31:0>(v6246)
  t351 = extract<31:0>(v6319)
  t352 = (v6416 - v6423)
  t353 = extract<31:0>(v6461)
  t354 = (extract<31:0>(v6440) & 0x1)
  t355 = (v6508 - v6515)
  t356 = extract<31:0>(v6551)
  t357 = (v6590 - v6597)
  t358 = (extract<31:0>(v6609) & extract<31:0>(v6532))
  t359 = (v6611 & v6489)
  t360 = extract<31:0>(v6646)
  t361 = extract<63:56>(v6764)
  t362 = extract<55:48>(v6764)
  t363 = extract<47:40>(v6764)
  t364 = extract<39:32>(v6764)
  t365 = extract<31:24>(v6764)
  t366 = extract<23:16>(v6764)
  t367 = extract<15:8>(v6764)
  t368 = extract<63:56>(v6627)
  t369 = extract<55:48>(v6627)
  t370 = extract<47:40>(v6627)
  t371 = extract<39:32>(v6627)
  t372 = extract<31:24>(v6619)
  t373 = extract<23:16>(v6619)
  t374 = extract<15:8>(v6619)
  t375 = extract<63:56>(v7413)
  t376 = extract<55:48>(v7413)
  t377 = extract<47:40>(v7413)
  t378 = extract<39:32>(v7413)
  t379 = extract<31:24>(v7413)
  t380 = extract<23:16>(v7413)
  t381 = extract<15:8>(v7413)
  t382 = (0x99a37ae0 | extract<31:0>(v7436))
  t383 = extract<31:0>((v7432 + v7436))
  t384 = (v7446 - v7438)
  t385 = extract<63:56>(v7462)
  t386 = extract<55:48>(v7462)
  t387 = extract<47:40>(v7462)
  t388 = extract<39:32>(v7462)
  t389 = extract<31:24>(v7462)
  t390 = extract<23:16>(v7462)
  t391 = extract<15:8>(v7462)
  t392 = (v7446 & 0xfffffff)
  t393 = (v7451 & 0xfffffff)
  t394 = extract<31:0>((v7542 + v7533))
  t395 = (0x9 | extract<31:0>(v7533))
  t396 = (0x9a37ae0 - v7517)
  t397 = (v7525 - v7517)
  t398 = (v7558 + extract<31:0>(v7584))
  t399 = (v7603 & 0xfffffff)
  t400 = (v7603 - v7561)
  t401 = (v7622 - extract<31:0>(v7601))
  t402 = (0xfffffff & v7631)
  t403 = extract<63:56>(v7682)
  t404 = extract<55:48>(v7682)
  t405 = extract<47:40>(v7682)
  t406 = extract<39:32>(v7682)
  t407 = extract<31:24>(v7682)
  t408 = extract<23:16>(v7682)
  t409 = extract<15:8>(v7682)
  t410 = extract<7:0>(v7682)
  t411 = (0x9 - v7614)
  t412 = (extract<31:0>(v7533) + extract<31:0>(v7584))
  t413 = (v7740 & 0xfffffff)
  t414 = (v7640 - v7614)
  t415 = extract<63:56>(v7782)
  t416 = extract<55:48>(v7782)
  t417 = extract<47:40>(v7782)
  t418 = extract<39:32>(v7782)
  t419 = extract<31:24>(v7782)
  t420 = extract<23:16>(v7782)
  t421 = extract<15:8>(v7782)
  t422 = extract<63:56>(v7102)
  t423 = extract<55:48>(v7102)
  t424 = extract<47:40>(v7102)
  t425 = extract<39:32>(v7102)
  t426 = extract<31:24>(v7102)
  t427 = extract<23:16>(v7102)
  t428 = extract<15:8>(v7102)
  t429 = extract<63:56>(v7339)
  t430 = extract<55:48>(v7339)
  t431 = extract<47:40>(v7339)
  t432 = extract<39:32>(v7339)
  t433 = extract<31:24>(v7339)
  t434 = extract<23:16>(v7339)
  t435 = extract<15:8>(v7339)
  t436 = extract<63:56>(v7819)
  t437 = extract<55:48>(v7819)
  t438 = extract<47:40>(v7819)
  t439 = extract<39:32>(v7819)
  t440 = extract<31:24>(v7819)
  t441 = extract<23:16>(v7819)
  t442 = extract<15:8>(v7819)
  t443 = (v7561 + extract<31:0>(v7601))
  t444 = -(v7834)
  t445 = (v7843 & 0xfffffff)
  t446 = ((v7697 + (((((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0) & ((v7754 == 1) ? 0x1 : 0x0)) | (((~(v7715) & ~(v7719)) == 1) ? 0x1 : 0x0))) - ((((((~(v7595) & ~(v7599)) == 1) ? 0x1 : 0x0) & ((v7857 == 1) ? 0x1 : 0x0)) | (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7682)))
  t447 = zext<?>(v7918)
  t448 = extract<63:56>(v8132)
  t449 = extract<55:48>(v8132)
  t450 = extract<47:40>(v8132)
  t451 = extract<39:32>(v8132)
  t452 = extract<31:24>(v8132)
  t453 = extract<23:16>(v8132)
  t454 = extract<15:8>(v8132)
  t455 = extract<63:56>(v8223)
  t456 = extract<55:48>(v8223)
  t457 = extract<47:40>(v8223)
  t458 = extract<39:32>(v8223)
  t459 = extract<31:24>(v8223)
  t460 = extract<23:16>(v8223)
  t461 = extract<15:8>(v8223)
  t462 = extract<63:56>(v8303)
  t463 = extract<55:48>(v8303)
  t464 = extract<47:40>(v8303)
  t465 = extract<39:32>(v8303)
  t466 = extract<31:24>(v8303)
  t467 = extract<23:16>(v8303)
  t468 = extract<15:8>(v8303)
  t469 = extract<63:56>(v8329)
  t470 = extract<55:48>(v8329)
  t471 = extract<47:40>(v8329)
  t472 = extract<39:32>(v8329)
  t473 = extract<31:24>(v8329)
  t474 = extract<23:16>(v8329)
  t475 = extract<15:8>(v8329)
  t476 = extract<63:56>(v8617)
  t477 = extract<55:48>(v8617)
  t478 = extract<47:40>(v8617)
  t479 = extract<39:32>(v8617)
  t480 = extract<31:24>(v8617)
  t481 = extract<23:16>(v8617)
  t482 = extract<15:8>(v8617)
  t483 = extract<63:56>(v8756)
  t484 = extract<55:48>(v8756)
  t485 = extract<47:40>(v8756)
  t486 = extract<39:32>(v8756)
  t487 = extract<31:24>(v8756)
  t488 = extract<23:16>(v8756)
  t489 = extract<15:8>(v8756)
  t490 = extract<7:0>(v8998)
  t491 = (0x2 * extract<7:0>(v8998))
  t492 = (0x3 * extract<7:0>(v8998))
  t493 = (0x4 * extract<7:0>(v8998))
  t494 = (0x5 * extract<7:0>(v8998))
  t495 = (0x6 * extract<7:0>(v8998))
  t496 = (0x7 * extract<7:0>(v8998))
  t497 = (0x8 * extract<7:0>(v8998))
  t498 = (0x9 * extract<7:0>(v8998))
  t499 = (0xa * extract<7:0>(v8998))
  t500 = (0xb * extract<7:0>(v8998))
  t501 = (0xc * extract<7:0>(v8998))
  t502 = (0xd * extract<7:0>(v8998))
  t503 = (0xe * extract<7:0>(v8998))
  t504 = (0xf * extract<7:0>(v8998))
  t505 = (0x10 * extract<7:0>(v8998))
  t506 = (0x11 * extract<7:0>(v8998))
  t507 = (0x12 * extract<7:0>(v8998))
  t508 = (0x13 * extract<7:0>(v8998))
  t509 = (0x14 * extract<7:0>(v8998))
  t510 = (0x15 * extract<7:0>(v8998))
  t511 = (0x16 * extract<7:0>(v8998))
  t512 = (0x17 * extract<7:0>(v8998))
  t513 = (0x18 * extract<7:0>(v8998))
  t514 = (0x19 * extract<7:0>(v8998))
  t515 = (0x1a * extract<7:0>(v8998))
  t516 = (0x1b * extract<7:0>(v8998))
  t517 = (0x1c * extract<7:0>(v8998))
  t518 = (0x1d * extract<7:0>(v8998))
  t519 = (0x1e * extract<7:0>(v8998))
  t520 = (0x1f * extract<7:0>(v8998))
  t521 = (0x20 * extract<7:0>(v8998))
  t522 = (0x21 * extract<7:0>(v8998))
  t523 = (0x22 * extract<7:0>(v8998))
  t524 = (0x23 * extract<7:0>(v8998))
  t525 = (0x24 * extract<7:0>(v8998))
  t526 = (0x25 * extract<7:0>(v8998))
  t527 = (0x26 * extract<7:0>(v8998))
  t528 = (0x27 * extract<7:0>(v8998))
  t529 = (0x28 * extract<7:0>(v8998))
  t530 = (0x29 * extract<7:0>(v8998))
  t531 = (0x2a * extract<7:0>(v8998))
  t532 = (0x2b * extract<7:0>(v8998))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d16a4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141993472: mov rbp, rsp
    rbp = v2770;

    // 0x14199347c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1419934a9: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1419934c5: mov r13, rdx
    r13 = v2827;

    // 0x1419934db: imul rsi, r9
    rsi = v2860;

    // 0x1419934fc: mov r8, rdi
    r8 = v2891;

    // 0x14199353e: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141993551: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14199355a: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14199356c: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x141993571: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141993580: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14199358c: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14199359b: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1419935aa: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1419935b9: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1419935c5: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1419935d4: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1419935e0: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141993614: setb bl
    rbx = t1;

    // 0x14199361a: mov rsi, r11
    rsi = v2838;

    // 0x141993620: mov rdi, rsi
    rdi = v3211;

    // 0x141993633: or bl, r10b
    rbx = t2;

    // 0x141993639: imul r8, rdi
    r8 = v3231;

    // 0x141993663: imul r14, r9
    r14 = v3279;

    // 0x141993677: mov rbx, rdx
    rbx = v2827;

    // 0x14199367a: sub rbx, r15
    rbx = t3;

    // 0x14199367d: add rbx, r8
    rbx = t4;

    // 0x14199368a: add r8, rbx
    r8 = t5;

    // 0x14199368d: imul r8, r9
    r8 = v3344;

    // 0x141993691: add r8, r15
    r8 = t6;

    // 0x1419936af: mov r8, rsi
    r8 = v3211;

    // 0x1419936c2: imul rbx, rdi
    rbx = v3398;

    // 0x1419936ec: imul r14, r9
    r14 = v3437;

    // 0x141993717: mov r8, rbx
    r8 = v3492;

    // 0x141993721: sub r8, r15
    r8 = t7;

    // 0x141993724: imul r8, r9
    r8 = v3524;

    // 0x141993728: add r8, r15
    r8 = t8;

    // 0x141993746: mov r8, rsi
    r8 = v3211;

    // 0x141993759: imul rbx, rdi
    rbx = v3578;

    // 0x14199375d: mov r10, rdx
    r10 = v2827;

    // 0x14199378f: mov rax, rsi
    rax = v3211;

    // 0x1419937a2: imul rbx, rdi
    rbx = v3655;

    // 0x1419937d8: mov rbx, rsi
    rbx = v3211;

    // 0x1419937eb: imul r14, rdi
    r14 = v3735;

    // 0x141993815: imul r15, r9
    r15 = v3774;

    // 0x141993860: mov rbx, rsi
    rbx = v3211;

    // 0x141993873: imul r14, rdi
    r14 = v3894;

    // 0x14199389d: imul rbx, r9
    rbx = v3933;

    // 0x1419938ae: mov r15, rcx
    r15 = v2792;

    // 0x1419938f6: mov rax, qword ptr [rbp - 0x18]
    rax = v3180;

    // 0x1419938fa: imul r8, rax
    r8 = v4053;

    // 0x141993935: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2981;

    // 0x141993939: imul rbx, rcx
    rbx = v4094;

    // 0x141993959: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3061;

    // 0x141993996: imul rdi, r9
    rdi = v4153;

    // 0x1419939ba: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2938;

    // 0x1419939c1: or rdx, r9
    rdx = v2825;

    // 0x1419939c4: imul r8, rdx
    r8 = v4277;

    // 0x1419939f7: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3035;

    // 0x141993a11: imul rdi, rdx
    rdi = v4369;

    // 0x141993a3a: mov rsi, r13
    rsi = v4349;

    // 0x141993a3d: mov r11, qword ptr [rbp - 0x10]
    r11 = v3126;

    // 0x141993a41: sub rsi, r11
    rsi = t9;

    // 0x141993a44: add rsi, rcx
    rsi = t10;

    // 0x141993a47: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3074;

    // 0x141993a4e: sub rcx, r11
    rcx = t11;

    // 0x141993a51: mov rdi, rax
    rdi = v4061;

    // 0x141993a54: imul rdi, rcx
    rdi = v4443;

    // 0x141993a58: sub rsi, rdi
    rsi = t12;

    // 0x141993a65: add r8, rsi
    r8 = t13;

    // 0x141993a68: sub rcx, rdi
    rcx = t14;

    // 0x141993a6b: lea rsi, [rdi + r11]
    rsi = t15;

    // 0x141993a6f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2981;

    // 0x141993a73: imul r8, rdi
    r8 = v4467;

    // 0x141993a77: add rsi, r8
    rsi = t16;

    // 0x141993a7a: sub rcx, r8
    rcx = t17;

    // 0x141993a7d: imul rcx, r9
    rcx = v4499;

    // 0x141993a81: mov r11, r9
    r11 = v2825;

    // 0x141993ab6: imul r9, rax
    r9 = v4554;

    // 0x141993ada: imul rsi, rdi
    rsi = v4593;

    // 0x141993b04: imul rdi, r11
    rdi = v4632;

    // 0x141993b22: mov rsi, r8
    rsi = v4524;

    // 0x141993b35: imul rdi, rdx
    rdi = v4708;

    // 0x141993b5a: mov rdi, r8
    rdi = v4524;

    // 0x141993b5d: mov r11, r8
    r11 = v4524;

    // 0x141993b60: xor rdi, rbx
    rdi = v4749;

    // 0x141993b67: mov rsi, rdi
    rsi = v4762;

    // 0x141993b71: mov r13, r15
    r13 = v3980;

    // 0x141993b7a: mov r8, rdi
    r8 = v4762;

    // 0x141993b84: shr r8, cl
    r8 = v4798;

    // 0x141993b94: mov r14, r11
    r14 = v4753;

    // 0x141993b97: xor r14, rdi
    r14 = v4821;

    // 0x141993b9e: mov rsi, r14
    rsi = v4832;

    // 0x141993ba5: mov r9, r14
    r9 = v4832;

    // 0x141993bc7: mov r12, r11
    r12 = v4753;

    // 0x141993bca: xor r12, r15
    r12 = v4869;

    // 0x141993bd1: mov rsi, r12
    rsi = v4891;

    // 0x141993bd8: mov rbx, r12
    rbx = v4891;

    // 0x141993c07: mov r14, r11
    r14 = v4753;

    // 0x141993c0a: xor r14, rdi
    r14 = v4953;

    // 0x141993c11: mov rsi, r14
    rsi = v4975;

    // 0x141993c18: mov r15, r14
    r15 = v4975;

    // 0x141993c72: mov r15, r11
    r15 = v4753;

    // 0x141993c75: xor r15, r14
    r15 = v5088;

    // 0x141993c7c: mov rsi, r15
    rsi = v5099;

    // 0x141993c83: mov r12, r15
    r12 = v5099;

    // 0x141993cb1: mov r10, rcx
    r10 = v5164;

    // 0x141993cc2: mov rax, qword ptr [rbp - 0x30]
    rax = v3020;

    // 0x141993cc6: mov rbx, rax
    rbx = v5186;

    // 0x141993cd0: mov rdx, rbx
    rdx = v5197;

    // 0x141993cd7: mov rsi, rbx
    rsi = v5197;

    // 0x141993cda: mov r11, qword ptr [rbp - 0x48]
    r11 = v3685;

    // 0x141993cfa: mov rbx, rax
    rbx = v5186;

    // 0x141993d04: mov rdx, rbx
    rdx = v5254;

    // 0x141993d0b: mov r14, rbx
    r14 = v5254;

    // 0x141993d16: shr r14, cl
    r14 = v5271;

    // 0x141993d3a: mov r14, rax
    r14 = v5186;

    // 0x141993d44: mov rdx, r14
    rdx = v5325;

    // 0x141993d4b: mov r15, r14
    r15 = v5325;

    // 0x141993d77: mov r10, qword ptr [rbp - 0x18]
    r10 = v3180;

    // 0x141993d8f: sub r8, rdi
    r8 = v5411;

    // 0x141993d92: imul r8, rdx
    r8 = v5413;

    // 0x141993da6: mov r15, rax
    r15 = v5186;

    // 0x141993db0: mov rdx, r15
    rdx = v5445;

    // 0x141993db7: mov r12, r15
    r12 = v5445;

    // 0x141993de4: mov r9, rdx
    r9 = v5520;

    // 0x141993df5: mov r14, rax
    r14 = v5186;

    // 0x141993dff: mov rdx, r14
    rdx = v5537;

    // 0x141993e06: mov r15, r14
    r15 = v5537;

    // 0x141993e25: add r8, rdi
    r8 = v5421;

    // 0x141993e3c: add rsi, r8
    rsi = v5606;

    // 0x141993e49: mov r9, rax
    r9 = v5186;

    // 0x141993e4c: mov r10, rax
    r10 = v5186;

    // 0x141993e56: mov rdx, r10
    rdx = v5657;

    // 0x141993e68: mov rdi, r10
    rdi = v5657;

    // 0x141993e82: mov rbx, r9
    rbx = v5646;

    // 0x141993e85: mov r11, r9
    r11 = v5646;

    // 0x141993e8f: mov rdx, rbx
    rdx = v5738;

    // 0x141993e96: mov r14, rbx
    r14 = v5738;

    // 0x141993eae: mov r9, qword ptr [rbp - 0x20]
    r9 = v2981;

    // 0x141993ecf: imul r13, rcx
    r13 = v5799;

    // 0x141993f0a: mov rbx, r11
    rbx = v5729;

    // 0x141993f14: mov rdx, rbx
    rdx = v5899;

    // 0x141993f1b: mov r14, rbx
    r14 = v5899;

    // 0x141993f5a: mov r14, r11
    r14 = v5729;

    // 0x141993f64: mov rdx, r14
    rdx = v6000;

    // 0x141993f6b: mov r15, r14
    r15 = v6000;

    // 0x141993fac: mov r14, r11
    r14 = v5729;

    // 0x141993fb6: mov rdx, r14
    rdx = v6101;

    // 0x141993fbd: mov r15, r14
    r15 = v6101;

    // 0x141993fe8: mov rax, r15
    rax = v6170;

    // 0x14199400c: mov r11, qword ptr [rbp - 0x10]
    r11 = v3126;

    // 0x141994010: mov r10, r11
    r10 = v6229;

    // 0x141994013: xor r10, r9
    r10 = t18;

    // 0x141994016: imul r10, r9
    r10 = t19;

    // 0x14199401a: mov rdx, r10
    rdx = v6240;

    // 0x14199401d: shr rdx, 0x3c
    rdx = t20;

    // 0x141994021: mov r13, qword ptr [rbp - 0x68]
    r13 = v4777;

    // 0x14199402c: mov r14, r10
    r14 = v6240;

    // 0x141994031: shr r14, cl
    r14 = t21;

    // 0x141994034: mov ecx, edx
    rcx = t22;

    // 0x141994036: shr r14, cl
    r14 = t23;

    // 0x141994039: xor r14, r10
    r14 = t24;

    // 0x141994046: mov r15, r11
    r15 = v6229;

    // 0x141994049: mov r12, r11
    r12 = v6229;

    // 0x14199404c: xor r15, rbx
    r15 = t25;

    // 0x14199404f: imul r15, rbx
    r15 = t26;

    // 0x141994053: mov rdx, r15
    rdx = v6313;

    // 0x141994056: shr rdx, 0x3c
    rdx = t27;

    // 0x14199405a: mov r10, r15
    r10 = v6313;

    // 0x14199405f: shr r10, cl
    r10 = t28;

    // 0x141994062: mov ecx, edx
    rcx = t29;

    // 0x141994064: shr r10, cl
    r10 = t30;

    // 0x141994067: imul r14, r9
    r14 = t31;

    // 0x14199406b: xor r10, r15
    r10 = t32;

    // 0x14199406e: imul r10, rbx
    r10 = t33;

    // 0x141994076: mov r11, qword ptr [rbp - 0x50]
    r11 = v2825;

    // 0x141994080: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5820;

    // 0x141994087: lea r9, [r8 + rdi]
    r9 = v6377;

    // 0x1419940a2: imul r13, rcx
    r13 = v6391;

    // 0x1419940a6: xor r14, r10
    r14 = t34;

    // 0x1419940b8: sete bl
    rbx = t35;

    // 0x1419940c5: mov r15, r12
    r15 = v6304;

    // 0x1419940c8: mov rsi, r12
    rsi = v6304;

    // 0x1419940cb: xor r15, r14
    r15 = t36;

    // 0x1419940ce: imul r15, r14
    r15 = t37;

    // 0x1419940d2: mov rdx, r15
    rdx = v6455;

    // 0x1419940d5: shr rdx, 0x3c
    rdx = t38;

    // 0x1419940d9: mov r12, r15
    r12 = v6455;

    // 0x1419940de: shr r12, cl
    r12 = t39;

    // 0x1419940e1: mov ecx, edx
    rcx = t40;

    // 0x1419940e3: shr r12, cl
    r12 = t41;

    // 0x1419940e6: and ebx, r11d
    rbx = t42;

    // 0x1419940e9: xor r12, r15
    r12 = t43;

    // 0x1419940ec: imul r12, r14
    r12 = t44;

    // 0x1419940f0: xor r12, r10
    r12 = t45;

    // 0x141994103: sete r11b
    r11 = t46;

    // 0x141994111: mov r15, rsi
    r15 = v6446;

    // 0x141994114: xor r15, r14
    r15 = t47;

    // 0x141994117: imul r15, r14
    r15 = t48;

    // 0x14199411b: mov rdx, r15
    rdx = v6545;

    // 0x14199411e: shr rdx, 0x3c
    rdx = t49;

    // 0x141994122: mov r12, r15
    r12 = v6545;

    // 0x141994127: shr r12, cl
    r12 = t50;

    // 0x14199412a: mov ecx, edx
    rcx = t51;

    // 0x14199412c: shr r12, cl
    r12 = t52;

    // 0x14199412f: xor r12, r15
    r12 = t53;

    // 0x141994132: imul r12, r14
    r12 = t54;

    // 0x141994136: xor r12, r10
    r12 = t55;

    // 0x14199414b: sete cl
    rcx = t56;

    // 0x14199414e: and ecx, r11d
    rcx = t57;

    // 0x141994151: and ecx, ebx
    rcx = t58;

    // 0x141994153: mov r15, rcx
    r15 = v6620;

    // 0x141994160: mov rbx, rsi
    rbx = v6446;

    // 0x141994163: xor rbx, r11
    rbx = t59;

    // 0x141994166: imul rbx, r11
    rbx = t60;

    // 0x14199416a: mov rdx, rbx
    rdx = v6640;

    // 0x14199416d: shr rdx, 0x3c
    rdx = t61;

    // 0x141994171: mov r14, rbx
    r14 = v6640;

    // 0x141994176: shr r14, cl
    r14 = t62;

    // 0x141994179: mov ecx, edx
    rcx = t63;

    // 0x14199417b: shr r14, cl
    r14 = t64;

    // 0x14199417e: xor r14, rbx
    r14 = t65;

    // 0x141994181: imul r14, r11
    r14 = t66;

    // 0x141994185: xor r14, r10
    r14 = t67;

    // 0x141994188: sub r14, qword ptr [rbp - 0x18]
    r14 = t68;

    // 0x14199418c: sub r14, r8
    r14 = t69;

    // 0x14199418f: sub r14, rdi
    r14 = v6700;

    // 0x141994192: sub r14, r13
    r14 = t70;

    // 0x14199419f: add rax, r14
    rax = t71;

    // 0x1419941b9: imul rax, r15
    rax = t72;

    // 0x1419941bd: add rcx, rax
    rcx = t73;

    // 0x1419941ce: mov r8, qword ptr [rbp - 0x68]
    r8 = v4777;

    // 0x1419941e2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2994;

    // 0x1419941e6: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3087;

    // 0x1419941ed: sub rdi, rsi
    rdi = t74;

    // 0x1419941f0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5164;

    // 0x1419941f8: add rsi, rcx
    rsi = v6806;

    // 0x141994208: mov rax, qword ptr [rbp - 0x100]
    rax = v3590;

    // 0x141994216: sub rax, rsi
    rax = t75;

    // 0x141994219: add rdx, rax
    rdx = t76;

    // 0x14199421c: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v6868;

    // 0x141994224: add rcx, rdx
    rcx = v6876;

    // 0x141994227: sub rdi, rcx
    rdi = t77;

    // 0x14199422a: add rdx, rsi
    rdx = t78;

    // 0x14199422d: mov rax, rdi
    rax = v6888;

    // 0x141994230: mov r11, qword ptr [rbp - 0x48]
    r11 = v5570;

    // 0x14199423b: mov r13, r8
    r13 = v6785;

    // 0x141994244: mov r8, qword ptr [rbp - 0x28]
    r8 = v4399;

    // 0x141994259: sub r8, rdx
    r8 = t79;

    // 0x14199425c: sub r8, rax
    r8 = v6946;

    // 0x14199425f: mov r10, qword ptr [rbp - 0x90]
    r10 = v5807;

    // 0x141994266: imul r8, r10
    r8 = v6954;

    // 0x14199426a: sub rcx, rdx
    rcx = t79;

    // 0x14199426d: sub rcx, rax
    rcx = v6968;

    // 0x141994270: sub rcx, r8
    rcx = t80;

    // 0x141994273: mov r9, qword ptr [rbp - 0x58]
    r9 = v3100;

    // 0x141994277: mov rsi, r9
    rsi = v6992;

    // 0x14199427a: sub rsi, rdx
    rsi = t81;

    // 0x14199427d: sub rsi, rax
    rsi = v6996;

    // 0x141994280: sub rsi, r8
    rsi = t82;

    // 0x141994283: add r8, rax
    r8 = v6964;

    // 0x141994286: mov rax, rdi
    rax = v6888;

    // 0x141994289: sub rax, r8
    rax = t83;

    // 0x14199428c: add r8, rdx
    r8 = t84;

    // 0x14199428f: mov r14, qword ptr [rbp - 0x88]
    r14 = v6141;

    // 0x14199429a: sub rsi, rcx
    rsi = v7012;

    // 0x14199429d: sub rax, rcx
    rax = v7030;

    // 0x1419942a0: add r8, rcx
    r8 = v7038;

    // 0x1419942a3: mov r12, qword ptr [rbp - 0x20]
    r12 = v6399;

    // 0x1419942a7: imul rsi, r12
    rsi = v7052;

    // 0x1419942ab: sub rax, rsi
    rax = t85;

    // 0x1419942ae: add r8, rsi
    r8 = t86;

    // 0x1419942b1: imul rax, r15
    rax = t87;

    // 0x1419942b5: add r8, rax
    r8 = t88;

    // 0x1419942b8: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3007;

    // 0x1419942bc: sub rdi, r9
    rdi = t89;

    // 0x1419942cf: or rcx, r11
    rcx = v6906;

    // 0x1419942da: add r9, rcx
    r9 = v6992;

    // 0x1419942e7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3020;

    // 0x1419942ef: sub rbx, r9
    rbx = t90;

    // 0x1419942f2: imul rbx, r10
    rbx = v7185;

    // 0x1419942f6: add rcx, rbx
    rcx = v7193;

    // 0x1419942f9: sub rdi, rcx
    rdi = t91;

    // 0x1419942fc: sub rsi, r9
    rsi = t92;

    // 0x1419942ff: sub rsi, rbx
    rsi = t93;

    // 0x14199430f: mov rcx, r11
    rcx = v7231;

    // 0x141994312: sub rcx, r9
    rcx = t94;

    // 0x141994315: sub rcx, rbx
    rcx = t95;

    // 0x141994318: add rbx, r9
    rbx = t96;

    // 0x14199431f: sub rcx, rsi
    rcx = v7248;

    // 0x141994322: sub rdi, rsi
    rdi = v7205;

    // 0x141994325: add rbx, rsi
    rbx = v7256;

    // 0x141994332: add rcx, r9
    rcx = t97;

    // 0x141994335: imul rcx, r12
    rcx = v7294;

    // 0x141994339: mov rsi, rdi
    rsi = v7276;

    // 0x14199433c: sub rsi, rcx
    rsi = t98;

    // 0x14199433f: add rbx, rcx
    rbx = t99;

    // 0x141994346: imul rsi, r15
    rsi = t100;

    // 0x14199434a: add rbx, rsi
    rbx = t101;

    // 0x14199434d: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3033;

    // 0x141994358: sub rsi, r11
    rsi = t102;

    // 0x141994365: add rcx, rsi
    rcx = t103;

    // 0x141994371: or rax, r15
    rax = v6627;

    // 0x141994374: imul rax, rcx
    rax = t104;

    // 0x14199437b: add r9, rax
    r9 = v7401;

    // 0x141994382: mov r12, qword ptr [rbp - 0x28]
    r12 = v4399;

    // 0x141994389: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3126;

    // 0x14199438d: or eax, edi
    rax = t105;

    // 0x14199438f: lea r13d, [r12 + rdi]
    r13 = t106;

    // 0x141994393: mov r10d, r13d
    r10 = t106;

    // 0x141994396: sub r13d, eax
    r13 = t107;

    // 0x141994399: mov rax, qword ptr [rbp - 0x78]
    rax = v3048;

    // 0x14199439d: sub rax, qword ptr [rbp - 0x38]
    rax = t108;

    // 0x1419943af: add rax, r11
    rax = t109;

    // 0x1419943c7: and r10d, r9d
    r10 = t110;

    // 0x1419943ca: and r13d, r9d
    r13 = t111;

    // 0x1419943cd: shr rdi, 0x1c
    rdi = t112;

    // 0x1419943d1: mov rcx, r12
    rcx = v7432;

    // 0x1419943de: lea r14d, [rcx + rdi]
    r14 = t113;

    // 0x1419943e2: or ecx, edi
    rcx = t114;

    // 0x1419943e9: seta sil
    rsi = t115;

    // 0x1419943f2: seta dl
    rdx = t116;

    // 0x1419943f5: add r14d, esi
    r14 = t117;

    // 0x1419943f8: mov r10d, r14d
    r10 = t117;

    // 0x1419943fb: and r10d, r9d
    r10 = t118;

    // 0x1419943fe: sub r14d, ecx
    r14 = t119;

    // 0x141994401: sub r14d, edx
    r14 = t120;

    // 0x141994404: and r9d, r14d
    r9 = t121;

    // 0x141994407: shl r14, 0x1c
    r14 = t122;

    // 0x14199440b: or r13, r14
    r13 = t123;

    // 0x141994416: mov r14, qword ptr [rbp - 0x10]
    r14 = v3126;

    // 0x14199441a: shr r14, 0x38
    r14 = t124;

    // 0x141994425: or al, r14b
    rax = t125;

    // 0x14199442e: seta al
    rax = t126;

    // 0x14199443b: mov r15, qword ptr [rbp - 0x110]
    r15 = v4660;

    // 0x141994442: mov r14, qword ptr [rbp - 0x108]
    r14 = v4730;

    // 0x14199444d: add edi, esi
    rdi = t127;

    // 0x141994455: sete dil
    rdi = t128;

    // 0x141994459: and sil, dil
    rsi = t129;

    // 0x14199445c: or sil, al
    rsi = t130;

    // 0x141994462: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x141994469: mov r10, qword ptr [rbp - 0x18]
    r10 = v6764;

    // 0x141994478: seta bl
    rbx = t131;

    // 0x14199447b: mov r8, qword ptr [rbp - 0x60]
    r8 = v7413;

    // 0x141994483: mov r8, rdi
    r8 = v7780;

    // 0x141994486: add ecx, edx
    rcx = t132;

    // 0x141994488: neg ecx
    rcx = t133;

    // 0x141994490: sete al
    rax = t134;

    // 0x141994493: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7662;

    // 0x141994497: add dil, byte ptr [rbp - 0x10]
    rdi = t135;

    // 0x14199449b: add dil, sil
    rdi = t136;

    // 0x14199449e: and dl, al
    rdx = t137;

    // 0x1419944a0: or dl, bl
    rdx = t138;

    // 0x1419944a2: add dl, byte ptr [rbp - 1]
    rdx = t139;

    // 0x1419944a5: sub dil, dl
    rdi = t140;

    // 0x1419944b2: and rcx, r13
    rcx = t141;

    // 0x1419944b5: movzx eax, dil
    rax = t142;

    // 0x1419944b9: shl rax, 0x38
    rax = t143;

    // 0x1419944bd: or rcx, rax
    rcx = t144;

    // 0x1419944c0: mov r9, qword ptr [rbp - 0x58]
    r9 = v7491;

    // 0x1419944c4: sub r11, r9
    r11 = v7481;

    // 0x1419944c7: mov rdx, r11
    rdx = v7938;

    // 0x1419944ca: mov r10, qword ptr [rbp - 0x38]
    r10 = v6841;

    // 0x1419944db: imul rax, rcx
    rax = t145;

    // 0x1419944df: add rcx, rdx
    rcx = t146;

    // 0x1419944e2: add rax, rdx
    rax = t147;

    // 0x1419944e5: mov r15, qword ptr [rbp - 0x90]
    r15 = v5807;

    // 0x1419944ec: imul rcx, r15
    rcx = v7964;

    // 0x1419944f0: sub rax, rcx
    rax = t148;

    // 0x1419944f3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6141;

    // 0x1419944fe: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7231;

    // 0x141994505: sub rdx, r9
    rdx = v8002;

    // 0x141994508: sub rdx, rcx
    rdx = t149;

    // 0x14199450b: sub rdx, rax
    rdx = v8018;

    // 0x141994518: add rsi, rdx
    rsi = t150;

    // 0x14199451b: add r11, qword ptr [rbp - 0x78]
    r11 = t151;

    // 0x14199451f: mov rdx, r9
    rdx = v7936;

    // 0x141994522: add rdx, r10
    rdx = v7948;

    // 0x141994525: sub r11, rcx
    r11 = t152;

    // 0x141994528: add rdx, rcx
    rdx = t153;

    // 0x14199452b: sub r11, rax
    r11 = v8062;

    // 0x14199452e: add rdx, rax
    rdx = v8070;

    // 0x141994531: mov r10, qword ptr [rbp - 0x20]
    r10 = v6399;

    // 0x141994535: imul rsi, r10
    rsi = v8036;

    // 0x141994539: sub r11, rsi
    r11 = t154;

    // 0x14199453c: add rdx, rsi
    rdx = t155;

    // 0x141994549: add rax, rdx
    rax = t156;

    // 0x14199454c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6627;

    // 0x141994550: imul r11, rbx
    r11 = t157;

    // 0x141994554: add rax, r11
    rax = t158;

    // 0x14199455e: mov rax, rdi
    rax = v7994;

    // 0x141994561: mov r11, rdi
    r11 = v7994;

    // 0x141994564: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3061;

    // 0x14199458b: add rcx, rsi
    rcx = v8155;

    // 0x14199458e: mov rax, qword ptr [rbp - 0x138]
    rax = v3492;

    // 0x141994595: sub rax, rsi
    rax = v8181;

    // 0x141994598: add rax, rdx
    rax = v8183;

    // 0x14199459b: imul rax, r10
    rax = v8191;

    // 0x14199459f: add rcx, rax
    rcx = v8199;

    // 0x1419945a5: imul rdx, rbx
    rdx = t159;

    // 0x1419945a9: add rdx, rcx
    rdx = t160;

    // 0x1419945b3: mov rax, qword ptr [rbp - 0xc0]
    rax = v2938;

    // 0x1419945ba: or rax, r10
    rax = v8094;

    // 0x1419945bd: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5866;

    // 0x1419945c7: mov rax, qword ptr [rbp - 0xe8]
    rax = v5974;

    // 0x1419945d5: or rax, rcx
    rax = v8262;

    // 0x1419945d8: or rax, rbx
    rax = t161;

    // 0x1419945db: mov r10, rbx
    r10 = v8126;

    // 0x1419945de: mov rcx, rax
    rcx = v8276;

    // 0x1419945eb: imul rax, rcx
    rax = t162;

    // 0x1419945f9: add rcx, rax
    rcx = t163;

    // 0x1419945fc: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t164;

    // 0x141994619: mov rax, qword ptr [rbp - 0x80]
    rax = v3139;

    // 0x14199461d: sub rax, rcx
    rax = t165;

    // 0x14199462e: lea rsi, [rax + rdx]
    rsi = t166;

    // 0x141994637: sub rdx, rsi
    rdx = v8348;

    // 0x14199463a: mov r8, rdx
    r8 = v8356;

    // 0x14199464a: mov rax, qword ptr [rbp - 0x118]
    rax = v4753;

    // 0x141994655: lea r13, [r8 + rax]
    r13 = v8366;

    // 0x141994659: add rdi, r8
    rdi = v8366;

    // 0x14199465c: mov rax, qword ptr [rbp - 0xf8]
    rax = v6170;

    // 0x141994690: add rax, rbx
    rax = v8418;

    // 0x141994693: imul rax, qword ptr [rbp - 0xa0]
    rax = v8420;

    // 0x1419946b4: imul r13, r15
    r13 = v8382;

    // 0x1419946c7: sub rbx, r14
    rbx = v8443;

    // 0x1419946d7: imul r12, r15
    r12 = v8506;

    // 0x1419946ef: or r11, r15
    r11 = v7980;

    // 0x1419946f2: mov rax, qword ptr [rbp - 0x148]
    rax = v3113;

    // 0x1419946f9: mov r15, qword ptr [rbp - 0x130]
    r15 = v4327;

    // 0x141994700: sub r15, rax
    r15 = t167;

    // 0x141994703: imul r11, r15
    r11 = v8551;

    // 0x141994707: mov r15, qword ptr [rbp - 0x140]
    r15 = v2891;

    // 0x14199470e: sub r15, rax
    r15 = t168;

    // 0x141994711: sub r15, r11
    r15 = t169;

    // 0x141994714: mov r8, qword ptr [rbp - 0x20]
    r8 = v6399;

    // 0x141994718: imul r15, r8
    r15 = v8573;

    // 0x14199471c: add r15, r11
    r15 = t170;

    // 0x14199471f: add rax, r15
    rax = t171;

    // 0x141994722: neg r15
    r15 = t172;

    // 0x141994725: mov r11, r10
    r11 = v8283;

    // 0x141994728: imul r15, r10
    r15 = t173;

    // 0x14199472c: add r15, rax
    r15 = t174;

    // 0x14199472f: mov r10, qword ptr [rbp - 0x98]
    r10 = v2673;

    // 0x14199473d: add rsi, rcx
    rsi = v8320;

    // 0x141994740: mov rax, qword ptr [rbp - 0x30]
    rax = v7231;

    // 0x14199474a: sub rax, rdi
    rax = v8656;

    // 0x14199475a: add rdx, qword ptr [rbp - 0x80]
    rdx = t175;

    // 0x14199475e: sub rdx, r13
    rdx = t176;

    // 0x141994764: sub rdx, rdi
    rdx = v8690;

    // 0x141994767: add rsi, rdi
    rsi = v8698;

    // 0x14199476e: sub rdx, rcx
    rdx = v8706;

    // 0x141994771: add rsi, rcx
    rsi = v8714;

    // 0x141994781: imul rdx, r11
    rdx = t177;

    // 0x141994785: add rcx, rdx
    rcx = v8752;

    // 0x14199478f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5044;

    // 0x1419947aa: add rax, qword ptr [rbp - 0x28]
    rax = v8787;

    // 0x1419947c4: sub rbx, r9
    rbx = v8518;

    // 0x1419947d4: imul rcx, r8
    rcx = v8830;

    // 0x1419947e8: imul rdx, r11
    rdx = t178;

    // 0x1419947ec: add rax, qword ptr [rbp - 0xb8]
    rax = v3035;

    // 0x1419947f7: add rax, r14
    rax = v8872;

    // 0x1419947fd: add rax, r9
    rax = v8888;

    // 0x141994803: add rax, rdx
    rax = t179;

    // 0x141994810: add rcx, rax
    rcx = t180;

    // 0x141994813: add rcx, qword ptr [rbp - 0x18]
    rcx = t181;

    // 0x141994817: mov r12, r10
    r12 = v8625;

    // 0x141994821: pop rbp
    rbp = v2057;

    // 0x1403d37f2: mov rsp, r12
    rsp = v8938;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7102;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7339;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7819;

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
    r9 = v8132;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8223;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8303;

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
    rbx = v8617;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8756;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d3802: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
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
    *(uint8_t*)0x7fff001fee77 = t189;
    *(uint8_t*)0x7fff001fee76 = t190;
    *(uint8_t*)0x7fff001fee75 = t191;
    *(uint8_t*)0x7fff001fee74 = t192;
    *(uint8_t*)0x7fff001fee73 = t193;
    *(uint8_t*)0x7fff001fee72 = t194;
    *(uint8_t*)0x7fff001fee71 = t195;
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
    *(uint8_t*)0x7fff001fee97 = t196;
    *(uint8_t*)0x7fff001fee96 = t197;
    *(uint8_t*)0x7fff001fee95 = t198;
    *(uint8_t*)0x7fff001fee94 = t199;
    *(uint8_t*)0x7fff001fee93 = t200;
    *(uint8_t*)0x7fff001fee92 = t201;
    *(uint8_t*)0x7fff001fee91 = t202;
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
    *(uint8_t*)0x7fff001feecf = t203;
    *(uint8_t*)0x7fff001feece = t204;
    *(uint8_t*)0x7fff001feecd = t205;
    *(uint8_t*)0x7fff001feecc = t206;
    *(uint8_t*)0x7fff001feecb = t207;
    *(uint8_t*)0x7fff001feeca = t208;
    *(uint8_t*)0x7fff001feec9 = t209;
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
    *(uint8_t*)0x7fff001fee27 = t210;
    *(uint8_t*)0x7fff001fee26 = t211;
    *(uint8_t*)0x7fff001fee25 = t212;
    *(uint8_t*)0x7fff001fee24 = t213;
    *(uint8_t*)0x7fff001fee23 = t214;
    *(uint8_t*)0x7fff001fee22 = t215;
    *(uint8_t*)0x7fff001fee21 = t216;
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
    *(uint8_t*)0x7fff001fef2f = t217;
    *(uint8_t*)0x7fff001fef2e = t218;
    *(uint8_t*)0x7fff001fef2d = t219;
    *(uint8_t*)0x7fff001fef2c = t220;
    *(uint8_t*)0x7fff001fef2b = t221;
    *(uint8_t*)0x7fff001fef2a = t222;
    *(uint8_t*)0x7fff001fef29 = t223;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t224;
    *(uint8_t*)0x7fff001fef3e = t225;
    *(uint8_t*)0x7fff001fef3d = t226;
    *(uint8_t*)0x7fff001fef3c = t227;
    *(uint8_t*)0x7fff001fef3b = t228;
    *(uint8_t*)0x7fff001fef3a = t229;
    *(uint8_t*)0x7fff001fef39 = t230;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t231;
    *(uint8_t*)0x7fff001fef46 = t232;
    *(uint8_t*)0x7fff001fef45 = t233;
    *(uint8_t*)0x7fff001fef44 = t234;
    *(uint8_t*)0x7fff001fef43 = t235;
    *(uint8_t*)0x7fff001fef42 = t236;
    *(uint8_t*)0x7fff001fef41 = t237;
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
    *(uint8_t*)0x7fff001fef67 = t238;
    *(uint8_t*)0x7fff001fef66 = t239;
    *(uint8_t*)0x7fff001fef65 = t240;
    *(uint8_t*)0x7fff001fef64 = t241;
    *(uint8_t*)0x7fff001fef63 = t242;
    *(uint8_t*)0x7fff001fef62 = t243;
    *(uint8_t*)0x7fff001fef61 = t244;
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
    *(uint8_t*)0x7fff001fef97 = t245;
    *(uint8_t*)0x7fff001fef96 = t246;
    *(uint8_t*)0x7fff001fef95 = t247;
    *(uint8_t*)0x7fff001fef94 = t248;
    *(uint8_t*)0x7fff001fef93 = t249;
    *(uint8_t*)0x7fff001fef92 = t250;
    *(uint8_t*)0x7fff001fef91 = t251;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t252;
    *(uint8_t*)0x7fff001fef9e = t253;
    *(uint8_t*)0x7fff001fef9d = t254;
    *(uint8_t*)0x7fff001fef9c = t255;
    *(uint8_t*)0x7fff001fef9b = t256;
    *(uint8_t*)0x7fff001fef9a = t257;
    *(uint8_t*)0x7fff001fef99 = t258;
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
    *(uint8_t*)0x7fff001fefb7 = t259;
    *(uint8_t*)0x7fff001fefb6 = t260;
    *(uint8_t*)0x7fff001fefb5 = t261;
    *(uint8_t*)0x7fff001fefb4 = t262;
    *(uint8_t*)0x7fff001fefb3 = t263;
    *(uint8_t*)0x7fff001fefb2 = t264;
    *(uint8_t*)0x7fff001fefb1 = t265;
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

    // 0x14047352e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d16b5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d16c6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141993471: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14199348e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x160fd5937fadef41;

    // 0x1419934a2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x160fd5937fadef42;

    // 0x1419934ff: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v2891;

    // 0x141993520: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x1c79db40908329ff;

    // 0x141993527: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2938;

    // 0x14199353b: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x1c79db4090832a00;

    // 0x141993542: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x9b;
    *(uint8_t*)0x7fff001fed66 = 0x4b;
    *(uint8_t*)0x7fff001fed65 = 0x91;
    *(uint8_t*)0x7fff001fed64 = 0xf0;
    *(uint8_t*)0x7fff001fed63 = 0xe2;
    *(uint8_t*)0x7fff001fed62 = 0xba;
    *(uint8_t*)0x7fff001fed61 = 0xbb;
    *(uint64_t*)0x7fff001fed60 = v2968;

    // 0x14199354d: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2981;

    // 0x141993556: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t266;
    *(uint8_t*)0x7fff001fedfe = t267;
    *(uint8_t*)0x7fff001fedfd = t268;
    *(uint8_t*)0x7fff001fedfc = t269;
    *(uint8_t*)0x7fff001fedfb = t270;
    *(uint8_t*)0x7fff001fedfa = t271;
    *(uint8_t*)0x7fff001fedf9 = t272;
    *(uint64_t*)0x7fff001fedf8 = v2994;

    // 0x14199355f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t273;
    *(uint8_t*)0x7fff001fedf6 = t274;
    *(uint8_t*)0x7fff001fedf5 = t275;
    *(uint8_t*)0x7fff001fedf4 = t276;
    *(uint8_t*)0x7fff001fedf3 = t277;
    *(uint8_t*)0x7fff001fedf2 = t278;
    *(uint8_t*)0x7fff001fedf1 = t279;
    *(uint64_t*)0x7fff001fedf0 = v3007;

    // 0x141993568: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3020;

    // 0x141993579: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3035;

    // 0x141993588: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t280;
    *(uint8_t*)0x7fff001fedbe = t281;
    *(uint8_t*)0x7fff001fedbd = t282;
    *(uint8_t*)0x7fff001fedbc = t283;
    *(uint8_t*)0x7fff001fedbb = t284;
    *(uint8_t*)0x7fff001fedba = t285;
    *(uint8_t*)0x7fff001fedb9 = t286;
    *(uint64_t*)0x7fff001fedb8 = v3048;

    // 0x141993594: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3061;

    // 0x1419935a3: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t287;
    *(uint8_t*)0x7fff001fed6e = t288;
    *(uint8_t*)0x7fff001fed6d = t289;
    *(uint8_t*)0x7fff001fed6c = t290;
    *(uint8_t*)0x7fff001fed6b = t291;
    *(uint8_t*)0x7fff001fed6a = t292;
    *(uint8_t*)0x7fff001fed69 = t293;
    *(uint64_t*)0x7fff001fed68 = v3074;

    // 0x1419935b2: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t294;
    *(uint8_t*)0x7fff001fed16 = t295;
    *(uint8_t*)0x7fff001fed15 = t296;
    *(uint8_t*)0x7fff001fed14 = t297;
    *(uint8_t*)0x7fff001fed13 = t298;
    *(uint8_t*)0x7fff001fed12 = t299;
    *(uint8_t*)0x7fff001fed11 = t300;
    *(uint64_t*)0x7fff001fed10 = v3087;

    // 0x1419935c1: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t301;
    *(uint8_t*)0x7fff001fedde = t302;
    *(uint8_t*)0x7fff001feddd = t303;
    *(uint8_t*)0x7fff001feddc = t304;
    *(uint8_t*)0x7fff001feddb = t305;
    *(uint8_t*)0x7fff001fedda = t306;
    *(uint8_t*)0x7fff001fedd9 = t307;
    *(uint64_t*)0x7fff001fedd8 = v3100;

    // 0x1419935cd: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t308;
    *(uint8_t*)0x7fff001fecee = t309;
    *(uint8_t*)0x7fff001feced = t310;
    *(uint8_t*)0x7fff001fecec = t311;
    *(uint8_t*)0x7fff001feceb = t312;
    *(uint8_t*)0x7fff001fecea = t313;
    *(uint8_t*)0x7fff001fece9 = t314;
    *(uint64_t*)0x7fff001fece8 = v3113;

    // 0x1419935dc: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
    *(uint64_t*)0x7fff001fee20 = v3126;

    // 0x1419935e8: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t322;
    *(uint8_t*)0x7fff001fedb6 = t323;
    *(uint8_t*)0x7fff001fedb5 = t324;
    *(uint8_t*)0x7fff001fedb4 = t325;
    *(uint8_t*)0x7fff001fedb3 = t326;
    *(uint8_t*)0x7fff001fedb2 = t327;
    *(uint8_t*)0x7fff001fedb1 = t328;
    *(uint64_t*)0x7fff001fedb0 = v3139;

    // 0x1419935ec: mov qword ptr [rsi + r11], r8
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x7f;
    *(uint8_t*)0x7fff001ff044 = 0xff;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x1f;
    *(uint8_t*)0x7fff001ff041 = 0xf0;
    *(uint64_t*)0x7fff001ff040 = v2899;

    // 0x1419935fc: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x3bf99f4edaed01da;

    // 0x141993603: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3180;

    // 0x141993611: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x3bf99f4edaed01d9;

    // 0x14199369e: mov qword ptr [rbx + rax], r8
    *(uint8_t*)0x7fff001ff037 = t329;
    *(uint8_t*)0x7fff001ff036 = t330;
    *(uint8_t*)0x7fff001ff035 = t331;
    *(uint8_t*)0x7fff001ff034 = t332;
    *(uint8_t*)0x7fff001ff033 = t333;
    *(uint8_t*)0x7fff001ff032 = t334;
    *(uint8_t*)0x7fff001ff031 = t335;
    *(uint64_t*)0x7fff001ff030 = v3356;

    // 0x141993710: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v3492;

    // 0x14199371a: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t336;
    *(uint8_t*)0x7fff001fed0e = t337;
    *(uint8_t*)0x7fff001fed0d = t338;
    *(uint8_t*)0x7fff001fed0c = t339;
    *(uint8_t*)0x7fff001fed0b = t340;
    *(uint8_t*)0x7fff001fed0a = t341;
    *(uint8_t*)0x7fff001fed09 = t342;
    *(uint64_t*)0x7fff001fed08 = v3033;

    // 0x141993735: mov qword ptr [rbx + rax], r8
    *(uint8_t*)0x7fff001ff027 = t343;
    *(uint8_t*)0x7fff001ff026 = t344;
    *(uint8_t*)0x7fff001ff025 = t345;
    *(uint8_t*)0x7fff001ff024 = t346;
    *(uint8_t*)0x7fff001ff023 = t347;
    *(uint8_t*)0x7fff001ff022 = t348;
    *(uint8_t*)0x7fff001ff021 = t349;
    *(uint64_t*)0x7fff001ff020 = v3536;

    // 0x1419937b3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3685;

    // 0x1419937c7: mov dword ptr [r14 + r8], ebx
    *(uint8_t*)0x7fff001fece3 = 0x99;
    *(uint8_t*)0x7fff001fece2 = 0xa3;
    *(uint8_t*)0x7fff001fece1 = 0x7a;
    *(uint8_t*)0x7fff001fece0 = 0xe0;
    *(uint32_t*)0x7fff001fece0 = 0x99a37ae0;

    // 0x14199384f: mov dword ptr [r14 + r8], ebx
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x6;
    *(uint32_t*)0x7fff001ff048 = 0x6;

    // 0x1419938d5: mov dword ptr [rbx + r8], edi
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x4;
    *(uint32_t*)0x7fff001ff038 = 0x4;

    // 0x14199399a: mov dword ptr [rdi + rdx], ebx
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x17;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x2;
    *(uint32_t*)0x7fff001ff028 = 0x170002;

    // 0x1419939c8: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3590;

    // 0x1419939e3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x99;
    *(uint8_t*)0x7fff001fed02 = 0xa3;
    *(uint8_t*)0x7fff001fed01 = 0x7a;
    *(uint64_t*)0x7fff001fed00 = v4327;

    // 0x141993a29: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4399;

    // 0x141993a84: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2825;

    // 0x141993b0b: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x55;
    *(uint8_t*)0x7fff001fed26 = 0xe5;
    *(uint8_t*)0x7fff001fed25 = 0x71;
    *(uint8_t*)0x7fff001fed24 = 0xc9;
    *(uint8_t*)0x7fff001fed23 = 0xbd;
    *(uint8_t*)0x7fff001fed22 = 0xd5;
    *(uint8_t*)0x7fff001fed21 = 0x6a;
    *(uint64_t*)0x7fff001fed20 = v4660;

    // 0x141993b49: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4730;

    // 0x141993bc0: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141993c00: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4753;

    // 0x141993c4c: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xa2;
    *(uint8_t*)0x7fff001fed8e = 0xe;
    *(uint8_t*)0x7fff001fed8d = 0x8;
    *(uint8_t*)0x7fff001fed8c = 0xbf;
    *(uint8_t*)0x7fff001fed8b = 0x6e;
    *(uint8_t*)0x7fff001fed8a = 0x24;
    *(uint8_t*)0x7fff001fed89 = 0x32;
    *(uint64_t*)0x7fff001fed88 = v5044;

    // 0x141993ca4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc948f098e76c9cdc;

    // 0x141993cb4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5164;

    // 0x141993d7e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5393;

    // 0x141993dde: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3060459c6b345d21;

    // 0x141993e17: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5570;

    // 0x141993e5d: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xf4;
    *(uint8_t*)0x7fff001fedce = 0x45;
    *(uint8_t*)0x7fff001fedcd = 0x26;
    *(uint8_t*)0x7fff001fedcc = 0xfe;
    *(uint8_t*)0x7fff001fedcb = 0x2a;
    *(uint8_t*)0x7fff001fedca = 0xf0;
    *(uint8_t*)0x7fff001fedc9 = 0x4e;
    *(uint64_t*)0x7fff001fedc8 = v4777;

    // 0x141993ec8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5807;

    // 0x141993ed3: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x68;
    *(uint8_t*)0x7fff001fed5e = 0x42;
    *(uint8_t*)0x7fff001fed5d = 0x99;
    *(uint8_t*)0x7fff001fed5c = 0x7c;
    *(uint8_t*)0x7fff001fed5b = 0xca;
    *(uint8_t*)0x7fff001fed5a = 0x92;
    *(uint8_t*)0x7fff001fed59 = 0xbe;
    *(uint64_t*)0x7fff001fed58 = v5820;

    // 0x141993eec: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x31227e2c8fef4182;

    // 0x141993ef2: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5866;

    // 0x141993f40: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfb37934c3540d939;

    // 0x141993f46: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5974;

    // 0x141993f91: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe93abdf47aa6acff;

    // 0x141993f97: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6075;

    // 0x141993fd0: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6141;

    // 0x141993fe1: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0xe7;
    *(uint8_t*)0x7fff001fed3e = 0x6b;
    *(uint8_t*)0x7fff001fed3d = 0xa1;
    *(uint8_t*)0x7fff001fed3c = 0x33;
    *(uint8_t*)0x7fff001fed3b = 0x9f;
    *(uint8_t*)0x7fff001fed3a = 0x29;
    *(uint8_t*)0x7fff001fed39 = 0xef;
    *(uint64_t*)0x7fff001fed38 = v6170;

    // 0x141993feb: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5636;

    // 0x141994034: mov ecx, edx
    *(bytes<0>*)<sym> = t350;

    // 0x141994062: mov ecx, edx
    *(bytes<0>*)<sym> = t351;

    // 0x14199409e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6399;

    // 0x1419940b5: cmp r14, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x1419940e1: mov ecx, edx
    *(bytes<0>*)<sym> = t353;

    // 0x1419940e6: and ebx, r11d
    *(bytes<0>*)<sym> = t354;

    // 0x141994100: cmp r12, rcx
    *(bytes<0>*)<sym> = t355;

    // 0x14199412a: mov ecx, edx
    *(bytes<0>*)<sym> = t356;

    // 0x141994143: cmp r12, rcx
    *(bytes<0>*)<sym> = t357;

    // 0x14199414e: and ecx, r11d
    *(bytes<0>*)<sym> = t358;

    // 0x141994151: and ecx, ebx
    *(bytes<0>*)<sym> = t359;

    // 0x141994179: mov ecx, edx
    *(bytes<0>*)<sym> = t360;

    // 0x1419941c0: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t361;
    *(uint8_t*)0x7fff001fee1e = t362;
    *(uint8_t*)0x7fff001fee1d = t363;
    *(uint8_t*)0x7fff001fee1c = t364;
    *(uint8_t*)0x7fff001fee1b = t365;
    *(uint8_t*)0x7fff001fee1a = t366;
    *(uint8_t*)0x7fff001fee19 = t367;
    *(uint64_t*)0x7fff001fee18 = v6764;

    // 0x141994212: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xee;
    *(uint8_t*)0x7fff001fedfe = 0xa1;
    *(uint8_t*)0x7fff001fedfd = 0xef;
    *(uint8_t*)0x7fff001fedfc = 0xfd;
    *(uint8_t*)0x7fff001fedfb = 0x52;
    *(uint8_t*)0x7fff001fedfa = 0x14;
    *(uint8_t*)0x7fff001fedf9 = 0x9b;
    *(uint64_t*)0x7fff001fedf8 = v6841;

    // 0x1419942d2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7147;

    // 0x141994342: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t368;
    *(uint8_t*)0x7fff001fede6 = t369;
    *(uint8_t*)0x7fff001fede5 = t370;
    *(uint8_t*)0x7fff001fede4 = t371;
    *(uint8_t*)0x7fff001fede3 = t372;
    *(uint8_t*)0x7fff001fede2 = t373;
    *(uint8_t*)0x7fff001fede1 = t374;
    *(uint64_t*)0x7fff001fede0 = v6627;

    // 0x141994354: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x75;
    *(uint8_t*)0x7fff001fee06 = 0xf9;
    *(uint8_t*)0x7fff001fee05 = 0x4d;
    *(uint8_t*)0x7fff001fee04 = 0x32;
    *(uint8_t*)0x7fff001fee03 = 0xc4;
    *(uint8_t*)0x7fff001fee02 = 0xd;
    *(uint8_t*)0x7fff001fee01 = 0xa9;
    *(uint64_t*)0x7fff001fee00 = v7231;

    // 0x14199437e: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t375;
    *(uint8_t*)0x7fff001fedd6 = t376;
    *(uint8_t*)0x7fff001fedd5 = t377;
    *(uint8_t*)0x7fff001fedd4 = t378;
    *(uint8_t*)0x7fff001fedd3 = t379;
    *(uint8_t*)0x7fff001fedd2 = t380;
    *(uint8_t*)0x7fff001fedd1 = t381;
    *(uint64_t*)0x7fff001fedd0 = v7413;

    // 0x14199438d: or eax, edi
    *(bytes<0>*)<sym> = t382;

    // 0x14199438f: lea r13d, [r12 + rdi]
    *(bytes<0>*)<sym> = t383;

    // 0x141994396: sub r13d, eax
    *(bytes<0>*)<sym> = t384;

    // 0x1419943a1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t385;
    *(uint8_t*)0x7fff001fedbe = t386;
    *(uint8_t*)0x7fff001fedbd = t387;
    *(uint8_t*)0x7fff001fedbc = t388;
    *(uint8_t*)0x7fff001fedbb = t389;
    *(uint8_t*)0x7fff001fedba = t390;
    *(uint8_t*)0x7fff001fedb9 = t391;
    *(uint64_t*)0x7fff001fedb8 = v7462;

    // 0x1419943b7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7491;

    // 0x1419943c7: and r10d, r9d
    *(bytes<0>*)<sym> = t392;

    // 0x1419943ca: and r13d, r9d
    *(bytes<0>*)<sym> = t393;

    // 0x1419943de: lea r14d, [rcx + rdi]
    *(bytes<0>*)<sym> = t394;

    // 0x1419943e2: or ecx, edi
    *(bytes<0>*)<sym> = t395;

    // 0x1419943e6: cmp eax, r10d
    *(bytes<0>*)<sym> = t396;

    // 0x1419943ef: cmp r13d, r10d
    *(bytes<0>*)<sym> = t397;

    // 0x1419943f5: add r14d, esi
    *(bytes<0>*)<sym> = t398;

    // 0x1419943fb: and r10d, r9d
    *(bytes<0>*)<sym> = t399;

    // 0x1419943fe: sub r14d, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x141994401: sub r14d, edx
    *(bytes<0>*)<sym> = t401;

    // 0x141994404: and r9d, r14d
    *(bytes<0>*)<sym> = t402;

    // 0x141994412: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v7662;

    // 0x14199441e: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t403;
    *(uint8_t*)0x7fff001fee26 = t404;
    *(uint8_t*)0x7fff001fee25 = t405;
    *(uint8_t*)0x7fff001fee24 = t406;
    *(uint8_t*)0x7fff001fee23 = t407;
    *(uint8_t*)0x7fff001fee22 = t408;
    *(uint8_t*)0x7fff001fee21 = t409;
    *(uint64_t*)0x7fff001fee20 = v7682;

    // 0x141994428: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t410;
    *(uint8_t*)0x7fff001fee2f = t410;

    // 0x14199442b: cmp r15d, r10d
    *(bytes<0>*)<sym> = t411;

    // 0x141994449: mov qword ptr [r12 + r15], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7727;

    // 0x14199444d: add edi, esi
    *(bytes<0>*)<sym> = t412;

    // 0x14199444f: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t413;

    // 0x14199445f: cmp r9d, r10d
    *(bytes<0>*)<sym> = t414;

    // 0x14199446d: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = t415;
    *(uint8_t*)0x7fff001fee46 = t416;
    *(uint8_t*)0x7fff001fee45 = t417;
    *(uint8_t*)0x7fff001fee44 = t418;
    *(uint8_t*)0x7fff001fee43 = t419;
    *(uint8_t*)0x7fff001fee42 = t420;
    *(uint8_t*)0x7fff001fee41 = t421;
    *(uint64_t*)0x7fff001fee40 = v7782;

    // 0x141994470: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t422;
    *(uint8_t*)0x7fff001fee4e = t423;
    *(uint8_t*)0x7fff001fee4d = t424;
    *(uint8_t*)0x7fff001fee4c = t425;
    *(uint8_t*)0x7fff001fee4b = t426;
    *(uint8_t*)0x7fff001fee4a = t427;
    *(uint8_t*)0x7fff001fee49 = t428;
    *(uint64_t*)0x7fff001fee48 = v7102;

    // 0x141994474: mov qword ptr [rdi + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t429;
    *(uint8_t*)0x7fff001fee76 = t430;
    *(uint8_t*)0x7fff001fee75 = t431;
    *(uint8_t*)0x7fff001fee74 = t432;
    *(uint8_t*)0x7fff001fee73 = t433;
    *(uint8_t*)0x7fff001fee72 = t434;
    *(uint8_t*)0x7fff001fee71 = t435;
    *(uint64_t*)0x7fff001fee70 = v7339;

    // 0x14199447f: mov qword ptr [rdi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t436;
    *(uint8_t*)0x7fff001fee96 = t437;
    *(uint8_t*)0x7fff001fee95 = t438;
    *(uint8_t*)0x7fff001fee94 = t439;
    *(uint8_t*)0x7fff001fee93 = t440;
    *(uint8_t*)0x7fff001fee92 = t441;
    *(uint8_t*)0x7fff001fee91 = t442;
    *(uint64_t*)0x7fff001fee90 = v7819;

    // 0x141994486: add ecx, edx
    *(bytes<0>*)<sym> = t443;

    // 0x141994488: neg ecx
    *(bytes<0>*)<sym> = t444;

    // 0x14199448a: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t445;

    // 0x1419944b5: movzx eax, dil
    *(bytes<0>*)<sym> = t446;
    *(bytes<0>*)<sym> = t447;

    // 0x141994557: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t448;
    *(uint8_t*)0x7fff001fef2e = t449;
    *(uint8_t*)0x7fff001fef2d = t450;
    *(uint8_t*)0x7fff001fef2c = t451;
    *(uint8_t*)0x7fff001fef2b = t452;
    *(uint8_t*)0x7fff001fef2a = t453;
    *(uint8_t*)0x7fff001fef29 = t454;
    *(uint64_t*)0x7fff001fef28 = v8132;

    // 0x1419945ac: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t455;
    *(uint8_t*)0x7fff001fef36 = t456;
    *(uint8_t*)0x7fff001fef35 = t457;
    *(uint8_t*)0x7fff001fef34 = t458;
    *(uint8_t*)0x7fff001fef33 = t459;
    *(uint8_t*)0x7fff001fef32 = t460;
    *(uint8_t*)0x7fff001fef31 = t461;
    *(uint64_t*)0x7fff001fef30 = v8223;

    // 0x141994604: mov qword ptr [r8 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t462;
    *(uint8_t*)0x7fff001fef3e = t463;
    *(uint8_t*)0x7fff001fef3d = t464;
    *(uint8_t*)0x7fff001fef3c = t465;
    *(uint8_t*)0x7fff001fef3b = t466;
    *(uint8_t*)0x7fff001fef3a = t467;
    *(uint8_t*)0x7fff001fef39 = t468;
    *(uint64_t*)0x7fff001fef38 = v8303;

    // 0x141994620: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t469;
    *(uint8_t*)0x7fff001fedb6 = t470;
    *(uint8_t*)0x7fff001fedb5 = t471;
    *(uint8_t*)0x7fff001fedb4 = t472;
    *(uint8_t*)0x7fff001fedb3 = t473;
    *(uint8_t*)0x7fff001fedb2 = t474;
    *(uint8_t*)0x7fff001fedb1 = t475;
    *(uint64_t*)0x7fff001fedb0 = v8329;

    // 0x14199469b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xb3;
    *(uint8_t*)0x7fff001fee26 = 0x65;
    *(uint8_t*)0x7fff001fee25 = 0x97;
    *(uint8_t*)0x7fff001fee24 = 0xd3;
    *(uint8_t*)0x7fff001fee23 = 0x1d;
    *(uint8_t*)0x7fff001fee22 = 0x8c;
    *(uint8_t*)0x7fff001fee21 = 0x4f;
    *(uint64_t*)0x7fff001fee20 = v8428;

    // 0x1419946c3: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8481;

    // 0x141994736: mov qword ptr [r10 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t476;
    *(uint8_t*)0x7fff001fef96 = t477;
    *(uint8_t*)0x7fff001fef95 = t478;
    *(uint8_t*)0x7fff001fef94 = t479;
    *(uint8_t*)0x7fff001fef93 = t480;
    *(uint8_t*)0x7fff001fef92 = t481;
    *(uint8_t*)0x7fff001fef91 = t482;
    *(uint64_t*)0x7fff001fef90 = v8617;

    // 0x141994788: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
    *(uint64_t*)0x7fff001fefb0 = v8756;

    // 0x1419947ae: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x17;
    *(uint8_t*)0x7fff001fefde = 0x7b;
    *(uint8_t*)0x7fff001fefdd = 0xb;
    *(uint8_t*)0x7fff001fefdc = 0xd0;
    *(uint8_t*)0x7fff001fefdb = 0x43;
    *(uint8_t*)0x7fff001fefda = 0xa3;
    *(uint8_t*)0x7fff001fefd9 = 0x15;
    *(uint64_t*)0x7fff001fefd8 = v8795;

    // 0x1403d37f5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1403d37fa;

    // 0x1403d3802: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x38;
    *(uint64_t*)0x7fff001feff8 = 0x1403d3806;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t490;
    *(uint8_t*)0x7fff001ff080 = t490;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t491;
    *(uint8_t*)0x7fff001ff080 = t491;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t492;
    *(uint8_t*)0x7fff001ff080 = t492;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t493;
    *(uint8_t*)0x7fff001ff080 = t493;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t494;
    *(uint8_t*)0x7fff001ff080 = t494;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t495;
    *(uint8_t*)0x7fff001ff080 = t495;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t496;
    *(uint8_t*)0x7fff001ff080 = t496;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t497;
    *(uint8_t*)0x7fff001ff080 = t497;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t498;
    *(uint8_t*)0x7fff001ff080 = t498;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t499;
    *(uint8_t*)0x7fff001ff080 = t499;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t500;
    *(uint8_t*)0x7fff001ff080 = t500;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t501;
    *(uint8_t*)0x7fff001ff080 = t501;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t502;
    *(uint8_t*)0x7fff001ff080 = t502;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t503;
    *(uint8_t*)0x7fff001ff080 = t503;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t504;
    *(uint8_t*)0x7fff001ff080 = t504;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t505;
    *(uint8_t*)0x7fff001ff080 = t505;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t506;
    *(uint8_t*)0x7fff001ff080 = t506;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t507;
    *(uint8_t*)0x7fff001ff080 = t507;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t508;
    *(uint8_t*)0x7fff001ff080 = t508;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t509;
    *(uint8_t*)0x7fff001ff080 = t509;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t510;
    *(uint8_t*)0x7fff001ff080 = t510;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t511;
    *(uint8_t*)0x7fff001ff080 = t511;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t512;
    *(uint8_t*)0x7fff001ff080 = t512;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t513;
    *(uint8_t*)0x7fff001ff080 = t513;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t514;
    *(uint8_t*)0x7fff001ff080 = t514;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t515;
    *(uint8_t*)0x7fff001ff080 = t515;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t516;
    *(uint8_t*)0x7fff001ff080 = t516;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t517;
    *(uint8_t*)0x7fff001ff080 = t517;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t518;
    *(uint8_t*)0x7fff001ff080 = t518;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t519;
    *(uint8_t*)0x7fff001ff080 = t519;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t520;
    *(uint8_t*)0x7fff001ff080 = t520;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t521;
    *(uint8_t*)0x7fff001ff080 = t521;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t522;
    *(uint8_t*)0x7fff001ff080 = t522;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t523;
    *(uint8_t*)0x7fff001ff080 = t523;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t524;
    *(uint8_t*)0x7fff001ff080 = t524;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t525;
    *(uint8_t*)0x7fff001ff080 = t525;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t526;
    *(uint8_t*)0x7fff001ff080 = t526;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t527;
    *(uint8_t*)0x7fff001ff080 = t527;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t528;
    *(uint8_t*)0x7fff001ff080 = t528;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t529;
    *(uint8_t*)0x7fff001ff080 = t529;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t530;
    *(uint8_t*)0x7fff001ff080 = t530;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t531;
    *(uint8_t*)0x7fff001ff080 = t531;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t532;
    *(uint8_t*)0x7fff001ff080 = t532;
```
