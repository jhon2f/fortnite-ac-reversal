# Devirtualized pseudocode — chain bdll_1803dfcc3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dfcc3` |
| seed | `0xbd85705e87de0550` |
| insns_emulated | `4000` |
| expected_insns | `1585` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc529e6f2868df35c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1477 |
| raw mem_writes | 6450 |
| stmts after lifting | 3359 |
| constant-only writes before fold | 2029 |
| constant-only writes after fold  | 2029 |
| byte-stores coalesced | 187 |
| stmts killed by DCE | 1302 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.20 |

## Final register state (meta.final_regs)

```
   rax = 0xb41c880b0f0613ec
   rcx = 0x7fff001fefd0
   rdx = 0x532fa96dbad87c5c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc529e6f2868df35e
```

## CSE common sub-expressions

```
    t1 = (v3417 ^ v3365)
    t2 = -(v5189)
    t3 = (v5205 - v5201)
    t4 = (v5189 + v5225)
    t5 = -(v5225)
    t6 = (v5305 + v5233)
    t7 = -(v3391)
    t8 = (v3313 - v5326)
    t9 = (v5602 + v5606)
   t10 = (v5627 - v5629)
   t11 = (v5639 + v5629)
   t12 = (v5803 - v5606)
   t13 = (v5813 + v5606)
   t14 = -(v5838)
   t15 = (v5842 - v5850)
   t16 = (v5838 + v5864)
   t17 = -(v5864)
   t18 = (v5888 + v5872)
   t19 = (v6416 + v6467)
   t20 = (v6477 - v6469)
   t21 = (v6487 + v6479)
   t22 = zext<?>(v6563)
   t23 = (v6616 + v6732)
   t24 = (v6618 ^ v6524)
   t25 = (v6620 + v6732)
   t26 = (v6467 - v7148)
   t27 = (v7376 + v7369)
   t28 = (v7392 + v7384)
   t29 = (v7704 ^ v7700)
   t30 = (v7706 * v7700)
   t31 = (v7717 >> 0x3c)
   t32 = (v7726 >> 0x20)
   t33 = (v7728 >> (zext<64>(extract<7:0>(v7719)) & 0x3f))
   t34 = (v7735 ^ v7713)
   t35 = (v7752 * v7700)
   t36 = (v7765 ^ v7763)
   t37 = (v7769 * v7763)
   t38 = (v7780 >> 0x3c)
   t39 = (v7789 >> 0x20)
   t40 = (v7791 >> (zext<64>(extract<7:0>(v7782)) & 0x3f))
   t41 = (v7798 ^ v7776)
   t42 = (v7805 * v7763)
   t43 = (v7759 ^ v7812)
   t44 = concat(extract<63:8>(v7702), ((v7854 == 1) ? 0x1 : 0x0))
   t45 = (v7864 ^ v7862)
   t46 = (v7866 * v7862)
   t47 = (v7877 >> 0x3c)
   t48 = (v7886 >> 0x20)
   t49 = (v7888 >> (zext<64>(extract<7:0>(v7879)) & 0x3f))
   t50 = (v7895 ^ v7873)
   t51 = (v7902 * v7862)
   t52 = (v7909 ^ v7812)
   t53 = concat(0x0, ((v7935 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v7939)
   t55 = (v7951 ^ v7949)
   t56 = (v7953 * v7949)
   t57 = (v7964 >> 0x3c)
   t58 = (v7973 >> 0x20)
   t59 = (v7975 >> (zext<64>(extract<7:0>(v7966)) & 0x3f))
   t60 = (v7982 ^ v7960)
   t61 = (v7989 * v7949)
   t62 = concat(extract<63:8>(v7940), (((v7935 == 1) ? 0x1 : 0x0) & ((v7854 == 1) ? 0x1 : 0x0)))
   t63 = (v7996 ^ v7812)
   t64 = concat(0x0, ((v8029 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v8033)
   t66 = (v8045 ^ v8043)
   t67 = (v8047 * v8043)
   t68 = (v8058 >> 0x3c)
   t69 = (v8067 >> 0x20)
   t70 = (v8069 >> (zext<64>(extract<7:0>(v8060)) & 0x3f))
   t71 = (v8076 ^ v8054)
   t72 = (v8083 * v8043)
   t73 = (v8090 ^ v7812)
   t74 = (v8109 + v8101)
   t75 = zext<?>(v8120)
   t76 = zext<?>(v8123)
   t77 = (v8111 * v8124)
   t78 = (v8282 - v8146)
   t79 = (v8603 - v8146)
   t80 = (v8674 + v8626)
   t81 = (v9130 - v8146)
   t82 = (v9164 + v9156)
   t83 = (v9604 - v8146)
   t84 = (v9653 + v9645)
   t85 = (v8146 + v6349)
   t86 = (v9716 - v9718)
   t87 = (v9768 | v6999)
   t88 = (v9770 | v7116)
   t89 = (v9777 | v6912)
   t90 = (v9720 * v9798)
   t91 = (v9805 + v9718)
   t92 = (v9819 + v9708)
   t93 = (v9821 + 0x604d)
   t94 = (v9873 + v9875)
   t95 = (v9877 - v9885)
   t96 = (v9914 - v9885)
   t97 = (v9924 * v9866)
   t98 = (v9875 + v9936)
   t99 = (v9938 - v9885)
  t100 = (v9954 - v9932)
  t101 = (v9974 + v9932)
  t102 = (v10026 ^ v10034)
  t103 = (v10045 - v10036)
  t104 = (v10060 + v10052)
  t105 = (v10082 - v10074)
  t106 = (v10084 * v9866)
  t107 = (v10096 - v10074)
  t108 = (v10074 + v10092)
  t109 = (v10098 - v10092)
  t110 = (v10154 * v9887)
  t111 = (v10161 + v9972)
  t112 = (v10184 - v9885)
  t113 = (v10186 * v9798)
  t114 = (v10194 + v9972)
  t115 = (v10219 * v9798)
  t116 = (v10227 + v9972)
  t117 = (v9936 - v10034)
  t118 = zext<?>(v10410)
  t119 = concat(extract<63:8>(v10411), (((v8029 == 1) ? 0x1 : 0x0) & ((v7854 == 1) ? 0x1 : 0x0)))
  t120 = zext<?>(v10421)
  t121 = zext<?>(v10424)
  t122 = zext<?>(v10427)
  t123 = (v10537 | v7116)
  t124 = (v10553 | v10544)
  t125 = (v10803 * v10796)
  t126 = (v10805 + v6375)
  t127 = (v10826 * v10796)
  t128 = (v9819 + v10828)
  t129 = (v10852 + v10844)
  t130 = (v10874 + v10866)
  t131 = (v10912 + v10904)
  t132 = (v10914 + v9823)
  t133 = (v10972 * v11094)
  t134 = (v11100 >> 0x20)
  t135 = (v11109 >> 0x3c)
  t136 = (v11102 >> (zext<64>(extract<7:0>(v11111)) & 0x3f))
  t137 = (v11118 ^ v11096)
  t138 = (v11125 * v11094)
  t139 = (v11132 ^ v11090)
  t140 = (v11143 * v11136)
  t141 = (v11149 ^ v11090)
  t142 = (v11151 ^ v11145)
  t143 = (v11165 * v11136)
  t144 = (v11171 - v11167)
  t145 = extract<63:56>(v2059)
  t146 = extract<55:48>(v2059)
  t147 = extract<47:40>(v2059)
  t148 = extract<39:32>(v2059)
  t149 = extract<31:24>(v2059)
  t150 = extract<23:16>(v2059)
  t151 = extract<15:8>(v2059)
  t152 = extract<63:56>(v2050)
  t153 = extract<55:48>(v2050)
  t154 = extract<47:40>(v2050)
  t155 = extract<39:32>(v2050)
  t156 = extract<31:24>(v2050)
  t157 = extract<23:16>(v2050)
  t158 = extract<15:8>(v2050)
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2048)
  t167 = extract<55:48>(v2048)
  t168 = extract<47:40>(v2048)
  t169 = extract<39:32>(v2048)
  t170 = extract<31:24>(v2048)
  t171 = extract<23:16>(v2048)
  t172 = extract<15:8>(v2048)
  t173 = extract<63:56>(v2049)
  t174 = extract<55:48>(v2049)
  t175 = extract<47:40>(v2049)
  t176 = extract<39:32>(v2049)
  t177 = extract<31:24>(v2049)
  t178 = extract<23:16>(v2049)
  t179 = extract<15:8>(v2049)
  t180 = extract<63:56>(v2055)
  t181 = extract<55:48>(v2055)
  t182 = extract<47:40>(v2055)
  t183 = extract<39:32>(v2055)
  t184 = extract<31:24>(v2055)
  t185 = extract<23:16>(v2055)
  t186 = extract<15:8>(v2055)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2247)
  t202 = extract<55:48>(v2247)
  t203 = extract<47:40>(v2247)
  t204 = extract<39:32>(v2247)
  t205 = extract<31:24>(v2247)
  t206 = extract<23:16>(v2247)
  t207 = extract<15:8>(v2247)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2057)
  t223 = extract<55:48>(v2057)
  t224 = extract<47:40>(v2057)
  t225 = extract<39:32>(v2057)
  t226 = extract<31:24>(v2057)
  t227 = extract<23:16>(v2057)
  t228 = extract<15:8>(v2057)
  t229 = extract<63:56>(v3300)
  t230 = extract<55:48>(v3300)
  t231 = extract<47:40>(v3300)
  t232 = extract<39:32>(v3300)
  t233 = extract<31:24>(v3300)
  t234 = extract<23:16>(v3300)
  t235 = extract<15:8>(v3300)
  t236 = extract<63:56>(v3313)
  t237 = extract<55:48>(v3313)
  t238 = extract<47:40>(v3313)
  t239 = extract<39:32>(v3313)
  t240 = extract<31:24>(v3313)
  t241 = extract<23:16>(v3313)
  t242 = extract<15:8>(v3313)
  t243 = extract<63:56>(v3326)
  t244 = extract<55:48>(v3326)
  t245 = extract<47:40>(v3326)
  t246 = extract<39:32>(v3326)
  t247 = extract<31:24>(v3326)
  t248 = extract<23:16>(v3326)
  t249 = extract<15:8>(v3326)
  t250 = extract<63:56>(v3352)
  t251 = extract<55:48>(v3352)
  t252 = extract<47:40>(v3352)
  t253 = extract<39:32>(v3352)
  t254 = extract<31:24>(v3352)
  t255 = extract<23:16>(v3352)
  t256 = extract<15:8>(v3352)
  t257 = extract<63:56>(v3365)
  t258 = extract<55:48>(v3365)
  t259 = extract<47:40>(v3365)
  t260 = extract<39:32>(v3365)
  t261 = extract<31:24>(v3365)
  t262 = extract<23:16>(v3365)
  t263 = extract<15:8>(v3365)
  t264 = extract<63:56>(v3378)
  t265 = extract<55:48>(v3378)
  t266 = extract<47:40>(v3378)
  t267 = extract<39:32>(v3378)
  t268 = extract<31:24>(v3378)
  t269 = extract<23:16>(v3378)
  t270 = extract<15:8>(v3378)
  t271 = extract<63:56>(v3391)
  t272 = extract<55:48>(v3391)
  t273 = extract<47:40>(v3391)
  t274 = extract<39:32>(v3391)
  t275 = extract<31:24>(v3391)
  t276 = extract<23:16>(v3391)
  t277 = extract<15:8>(v3391)
  t278 = extract<63:56>(v3855)
  t279 = extract<55:48>(v3855)
  t280 = extract<47:40>(v3855)
  t281 = extract<39:32>(v3855)
  t282 = extract<31:24>(v3855)
  t283 = extract<23:16>(v3855)
  t284 = extract<15:8>(v3855)
  t285 = extract<63:56>((v3313 - v5326))
  t286 = extract<55:48>((v3313 - v5326))
  t287 = extract<47:40>((v3313 - v5326))
  t288 = extract<39:32>((v3313 - v5326))
  t289 = extract<31:24>((v3313 - v5326))
  t290 = extract<23:16>((v3313 - v5326))
  t291 = extract<15:8>((v3313 - v5326))
  t292 = extract<63:56>(v5309)
  t293 = extract<55:48>(v5309)
  t294 = extract<47:40>(v5309)
  t295 = extract<39:32>(v5309)
  t296 = extract<31:24>(v5309)
  t297 = extract<23:16>(v5309)
  t298 = extract<15:8>(v5309)
  t299 = extract<63:56>(v5463)
  t300 = extract<55:48>(v5463)
  t301 = extract<47:40>(v5463)
  t302 = extract<39:32>(v5463)
  t303 = extract<31:24>(v5463)
  t304 = extract<23:16>(v5463)
  t305 = extract<15:8>(v5463)
  t306 = extract<63:56>(v5608)
  t307 = extract<55:48>(v5608)
  t308 = extract<47:40>(v5608)
  t309 = extract<39:32>(v5608)
  t310 = extract<31:24>(v5608)
  t311 = extract<23:16>(v5608)
  t312 = extract<15:8>(v5608)
  t313 = extract<63:56>(v5643)
  t314 = extract<55:48>(v5643)
  t315 = extract<47:40>(v5643)
  t316 = extract<39:32>(v5643)
  t317 = extract<31:24>(v5643)
  t318 = extract<23:16>(v5643)
  t319 = extract<15:8>(v5643)
  t320 = extract<63:56>(v5788)
  t321 = extract<55:48>(v5788)
  t322 = extract<47:40>(v5788)
  t323 = extract<39:32>(v5788)
  t324 = extract<31:24>(v5788)
  t325 = extract<23:16>(v5788)
  t326 = extract<15:8>(v5788)
  t327 = extract<63:56>(v5817)
  t328 = extract<55:48>(v5817)
  t329 = extract<47:40>(v5817)
  t330 = extract<39:32>(v5817)
  t331 = extract<31:24>(v5817)
  t332 = extract<23:16>(v5817)
  t333 = extract<15:8>(v5817)
  t334 = extract<63:56>(v5892)
  t335 = extract<55:48>(v5892)
  t336 = extract<47:40>(v5892)
  t337 = extract<39:32>(v5892)
  t338 = extract<31:24>(v5892)
  t339 = extract<23:16>(v5892)
  t340 = extract<15:8>(v5892)
  t341 = extract<63:56>(v6309)
  t342 = extract<55:48>(v6309)
  t343 = extract<47:40>(v6309)
  t344 = extract<39:32>(v6309)
  t345 = extract<31:24>(v6309)
  t346 = extract<23:16>(v6309)
  t347 = extract<15:8>(v6309)
  t348 = extract<63:56>(v6362)
  t349 = extract<55:48>(v6362)
  t350 = extract<47:40>(v6362)
  t351 = extract<39:32>(v6362)
  t352 = extract<31:24>(v6362)
  t353 = extract<23:16>(v6362)
  t354 = extract<15:8>(v6362)
  t355 = extract<63:56>(v6388)
  t356 = extract<55:48>(v6388)
  t357 = extract<47:40>(v6388)
  t358 = extract<39:32>(v6388)
  t359 = extract<31:24>(v6388)
  t360 = extract<23:16>(v6388)
  t361 = extract<15:8>(v6388)
  t362 = extract<63:56>(v6497)
  t363 = extract<55:48>(v6497)
  t364 = extract<47:40>(v6497)
  t365 = extract<39:32>(v6497)
  t366 = extract<31:24>(v6497)
  t367 = extract<23:16>(v6497)
  t368 = extract<15:8>(v6497)
  t369 = extract<63:56>(v6524)
  t370 = extract<55:48>(v6524)
  t371 = extract<47:40>(v6524)
  t372 = extract<39:32>(v6524)
  t373 = extract<31:24>(v6524)
  t374 = extract<23:16>(v6524)
  t375 = extract<15:8>(v6524)
  t376 = extract<63:56>(v6537)
  t377 = extract<55:48>(v6537)
  t378 = extract<47:40>(v6537)
  t379 = extract<39:32>(v6537)
  t380 = extract<31:24>(v6537)
  t381 = extract<23:16>(v6537)
  t382 = extract<15:8>(v6537)
  t383 = extract<31:0>(v5892)
  t384 = extract<63:56>(v6564)
  t385 = extract<55:48>(v6564)
  t386 = extract<47:40>(v6564)
  t387 = extract<39:32>(v6564)
  t388 = extract<63:56>(v6751)
  t389 = extract<55:48>(v6751)
  t390 = extract<47:40>(v6751)
  t391 = extract<39:32>(v6751)
  t392 = extract<31:24>(v6751)
  t393 = extract<23:16>(v6751)
  t394 = extract<15:8>(v6751)
  t395 = extract<63:56>(v6770)
  t396 = extract<55:48>(v6770)
  t397 = extract<47:40>(v6770)
  t398 = extract<39:32>(v6770)
  t399 = extract<31:24>(v6770)
  t400 = extract<23:16>(v6770)
  t401 = extract<15:8>(v6770)
  t402 = extract<63:56>(v6788)
  t403 = extract<55:48>(v6788)
  t404 = extract<47:40>(v6788)
  t405 = extract<39:32>(v6788)
  t406 = extract<31:24>(v6788)
  t407 = extract<23:16>(v6788)
  t408 = extract<15:8>(v6788)
  t409 = (v7839 - v7846)
  t410 = ((v7854 == 1) ? 0x1 : 0x0)
  t411 = (v7913 - v7920)
  t412 = extract<31:0>(v7937)
  t413 = ((v7935 == 1) ? 0x1 : 0x0)
  t414 = (v8007 - v8014)
  t415 = extract<31:0>(v8031)
  t416 = (((v7935 == 1) ? 0x1 : 0x0) & ((v7854 == 1) ? 0x1 : 0x0))
  t417 = zext<?>(v8119)
  t418 = (v8120 & v8033)
  t419 = extract<63:56>(v8124)
  t420 = extract<55:48>(v8124)
  t421 = extract<47:40>(v8124)
  t422 = extract<39:32>(v8124)
  t423 = extract<31:24>(v8123)
  t424 = extract<23:16>(v8123)
  t425 = extract<15:8>(v8123)
  t426 = extract<63:56>(v8284)
  t427 = extract<55:48>(v8284)
  t428 = extract<47:40>(v8284)
  t429 = extract<39:32>(v8284)
  t430 = extract<31:24>(v8284)
  t431 = extract<23:16>(v8284)
  t432 = extract<15:8>(v8284)
  t433 = extract<63:56>(v9823)
  t434 = extract<55:48>(v9823)
  t435 = extract<47:40>(v9823)
  t436 = extract<39:32>(v9823)
  t437 = extract<31:24>(v9823)
  t438 = extract<23:16>(v9823)
  t439 = extract<15:8>(v9823)
  t440 = extract<63:56>(v9817)
  t441 = extract<55:48>(v9817)
  t442 = extract<47:40>(v9817)
  t443 = extract<39:32>(v9817)
  t444 = extract<31:24>(v9817)
  t445 = extract<23:16>(v9817)
  t446 = extract<15:8>(v9817)
  t447 = extract<63:56>(v9887)
  t448 = extract<55:48>(v9887)
  t449 = extract<47:40>(v9887)
  t450 = extract<39:32>(v9887)
  t451 = extract<31:24>(v9887)
  t452 = extract<23:16>(v9887)
  t453 = extract<15:8>(v9887)
  t454 = extract<63:56>(v9994)
  t455 = extract<55:48>(v9994)
  t456 = extract<47:40>(v9994)
  t457 = extract<39:32>(v9994)
  t458 = extract<31:24>(v9994)
  t459 = extract<23:16>(v9994)
  t460 = extract<15:8>(v9994)
  t461 = extract<63:56>(v10126)
  t462 = extract<55:48>(v10126)
  t463 = extract<47:40>(v10126)
  t464 = extract<39:32>(v10126)
  t465 = extract<31:24>(v10126)
  t466 = extract<23:16>(v10126)
  t467 = extract<15:8>(v10126)
  t468 = extract<63:56>(v10165)
  t469 = extract<55:48>(v10165)
  t470 = extract<47:40>(v10165)
  t471 = extract<39:32>(v10165)
  t472 = extract<31:24>(v10165)
  t473 = extract<23:16>(v10165)
  t474 = extract<15:8>(v10165)
  t475 = extract<63:56>(v10198)
  t476 = extract<55:48>(v10198)
  t477 = extract<47:40>(v10198)
  t478 = extract<39:32>(v10198)
  t479 = extract<31:24>(v10198)
  t480 = extract<23:16>(v10198)
  t481 = extract<15:8>(v10198)
  t482 = extract<63:56>(v10231)
  t483 = extract<55:48>(v10231)
  t484 = extract<47:40>(v10231)
  t485 = extract<39:32>(v10231)
  t486 = extract<31:24>(v10231)
  t487 = extract<23:16>(v10231)
  t488 = extract<15:8>(v10231)
  t489 = extract<63:56>(v10262)
  t490 = extract<55:48>(v10262)
  t491 = extract<47:40>(v10262)
  t492 = extract<39:32>(v10262)
  t493 = extract<31:24>(v10262)
  t494 = extract<23:16>(v10262)
  t495 = extract<15:8>(v10262)
  t496 = (((v8029 == 1) ? 0x1 : 0x0) & ((v7854 == 1) ? 0x1 : 0x0))
  t497 = zext<?>(v10420)
  t498 = (v10424 & v10421)
  t499 = extract<63:56>(v10982)
  t500 = extract<55:48>(v10982)
  t501 = extract<47:40>(v10982)
  t502 = extract<39:32>(v10982)
  t503 = extract<31:24>(v10982)
  t504 = extract<23:16>(v10982)
  t505 = extract<15:8>(v10982)
  t506 = extract<63:56>(v10998)
  t507 = extract<55:48>(v10998)
  t508 = extract<47:40>(v10998)
  t509 = extract<39:32>(v10998)
  t510 = extract<31:24>(v10998)
  t511 = extract<23:16>(v10998)
  t512 = extract<15:8>(v10998)
  t513 = extract<63:56>(v10956)
  t514 = extract<55:48>(v10956)
  t515 = extract<47:40>(v10956)
  t516 = extract<39:32>(v10956)
  t517 = extract<31:24>(v10956)
  t518 = extract<23:16>(v10956)
  t519 = extract<15:8>(v10956)
  t520 = extract<63:56>(v10990)
  t521 = extract<55:48>(v10990)
  t522 = extract<47:40>(v10990)
  t523 = extract<39:32>(v10990)
  t524 = extract<31:24>(v10990)
  t525 = extract<23:16>(v10990)
  t526 = extract<15:8>(v10990)
  t527 = extract<7:0>(v11167)
  t528 = (0x2 * extract<7:0>(v11167))
  t529 = (0x3 * extract<7:0>(v11167))
  t530 = (0x4 * extract<7:0>(v11167))
  t531 = (0x5 * extract<7:0>(v11167))
  t532 = (0x6 * extract<7:0>(v11167))
  t533 = (0x7 * extract<7:0>(v11167))
  t534 = (0x8 * extract<7:0>(v11167))
  t535 = (0x9 * extract<7:0>(v11167))
  t536 = (0xa * extract<7:0>(v11167))
  t537 = (0xb * extract<7:0>(v11167))
  t538 = (0xc * extract<7:0>(v11167))
  t539 = (0xd * extract<7:0>(v11167))
  t540 = (0xe * extract<7:0>(v11167))
  t541 = (0xf * extract<7:0>(v11167))
  t542 = (0x10 * extract<7:0>(v11167))
  t543 = (0x11 * extract<7:0>(v11167))
  t544 = (0x12 * extract<7:0>(v11167))
  t545 = (0x13 * extract<7:0>(v11167))
  t546 = (0x14 * extract<7:0>(v11167))
  t547 = (0x15 * extract<7:0>(v11167))
  t548 = (0x16 * extract<7:0>(v11167))
  t549 = (0x17 * extract<7:0>(v11167))
  t550 = (0x18 * extract<7:0>(v11167))
  t551 = (0x19 * extract<7:0>(v11167))
  t552 = (0x1a * extract<7:0>(v11167))
  t553 = (0x1b * extract<7:0>(v11167))
  t554 = (0x1c * extract<7:0>(v11167))
  t555 = (0x1d * extract<7:0>(v11167))
  t556 = (0x1e * extract<7:0>(v11167))
  t557 = (0x1f * extract<7:0>(v11167))
  t558 = (0x20 * extract<7:0>(v11167))
  t559 = (0x21 * extract<7:0>(v11167))
  t560 = (0x22 * extract<7:0>(v11167))
  t561 = (0x23 * extract<7:0>(v11167))
  t562 = (0x24 * extract<7:0>(v11167))
  t563 = (0x25 * extract<7:0>(v11167))
  t564 = (0x26 * extract<7:0>(v11167))
  t565 = (0x27 * extract<7:0>(v11167))
  t566 = (0x28 * extract<7:0>(v11167))
  t567 = (0x29 * extract<7:0>(v11167))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181239fe0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810cb25a: mov rbp, rsp
    rbp = v2770;

    // 0x1810cb264: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1810cb26c: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1810cb28b: mov rsi, rbx
    rsi = v2807;

    // 0x1810cb2c2: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1810cb303: imul rcx, r9
    rcx = v2827;

    // 0x1810cb317: mov rdx, r11
    rdx = v2865;

    // 0x1810cb31a: mov r15, r11
    r15 = v2865;

    // 0x1810cb31d: xor r15, r10
    r15 = v2954;

    // 0x1810cb324: mov rcx, r15
    rcx = v2967;

    // 0x1810cb32b: mov rdi, r15
    rdi = v2967;

    // 0x1810cb335: mov rsi, r12
    rsi = v2673;

    // 0x1810cb342: mov r13, r11
    r13 = v2865;

    // 0x1810cb345: xor r13, r12
    r13 = v2998;

    // 0x1810cb34c: mov rcx, r13
    rcx = v3009;

    // 0x1810cb353: mov r11, r13
    r11 = v3009;

    // 0x1810cb385: mov r13, rdx
    r13 = v2956;

    // 0x1810cb388: mov r11, rdx
    r11 = v2956;

    // 0x1810cb38b: xor r11, r10
    r11 = v3076;

    // 0x1810cb392: mov rcx, r11
    rcx = v3089;

    // 0x1810cb399: mov r12, r11
    r12 = v3089;

    // 0x1810cb3ce: mov r15, rdx
    r15 = v2956;

    // 0x1810cb3d1: xor r15, r11
    r15 = v3161;

    // 0x1810cb3d8: mov rcx, r15
    rcx = v3172;

    // 0x1810cb3df: mov r12, r15
    r12 = v3172;

    // 0x1810cb429: add rcx, qword ptr [rsi + 0x50]
    rcx = v2234;

    // 0x1810cb434: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x1810cb43b: mov rcx, qword ptr [rsi + 0x38]
    rcx = v2050;

    // 0x1810cb443: mov rcx, qword ptr [rsi + 0x78]
    rcx = v2048;

    // 0x1810cb44b: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x1810cb467: mov rcx, qword ptr [rsi + 0xa0]
    rcx = v2055;

    // 0x1810cb475: mov r15, qword ptr [rsi + 0x120]
    r15 = v2058;

    // 0x1810cb483: mov rcx, qword ptr [rsi + 0x138]
    rcx = v2053;

    // 0x1810cb491: mov rcx, qword ptr [rsi + 0x178]
    rcx = v2057;

    // 0x1810cb4ad: mov r10, qword ptr [rsi + 8]
    r10 = v2059;

    // 0x1810cb4cc: mov rax, rbx
    rax = v2807;

    // 0x1810cb4df: imul rcx, r9
    rcx = v3444;

    // 0x1810cb4fa: mov rax, rbx
    rax = v2807;

    // 0x1810cb50d: imul rcx, r9
    rcx = v3504;

    // 0x1810cb538: imul rax, r9
    rax = v3562;

    // 0x1810cb546: mov r11, r13
    r11 = v3078;

    // 0x1810cb549: xor r11, r9
    r11 = v3574;

    // 0x1810cb550: mov rcx, r11
    rcx = v3585;

    // 0x1810cb557: mov rbx, r11
    rbx = v3585;

    // 0x1810cb57c: mov r9, rsi
    r9 = v3421;

    // 0x1810cb57f: xor r9, rax
    r9 = v3652;

    // 0x1810cb586: mov rcx, r9
    rcx = v3663;

    // 0x1810cb58d: mov rdx, r9
    rdx = v3663;

    // 0x1810cb5af: mov r9, rsi
    r9 = v3421;

    // 0x1810cb5b2: xor r9, rdi
    r9 = v3721;

    // 0x1810cb5b9: mov rcx, r9
    rcx = v3732;

    // 0x1810cb5c0: mov rax, r9
    rax = v3732;

    // 0x1810cb5eb: mov rdi, rsi
    rdi = v3421;

    // 0x1810cb5ee: xor rdi, rdx
    rdi = v3788;

    // 0x1810cb5f5: mov rcx, rdi
    rcx = v3799;

    // 0x1810cb5fc: mov r11, rdi
    r11 = v3799;

    // 0x1810cb61d: xor r10, r15
    r10 = t1;

    // 0x1810cb650: sub rdx, rdi
    rdx = v3909;

    // 0x1810cb653: imul rdx, r10
    rdx = v3911;

    // 0x1810cb667: mov r11, rsi
    r11 = v3421;

    // 0x1810cb66e: xor r11, r9
    r11 = v3932;

    // 0x1810cb675: mov rcx, r11
    rcx = v3954;

    // 0x1810cb67c: mov r15, r11
    r15 = v3954;

    // 0x1810cb6a7: mov rbx, r9
    rbx = v4025;

    // 0x1810cb6b4: mov r11, rsi
    r11 = v3421;

    // 0x1810cb6b7: xor r11, r9
    r11 = v4029;

    // 0x1810cb6be: mov rcx, r11
    rcx = v4040;

    // 0x1810cb6c5: mov rsi, r11
    rsi = v4040;

    // 0x1810cb6ea: add rdx, rdi
    rdx = v3919;

    // 0x1810cb6ed: mov rax, rsi
    rax = v4100;

    // 0x1810cb704: add r10, rdx
    r10 = v4118;

    // 0x1810cb711: mov rdi, r13
    rdi = v3078;

    // 0x1810cb714: xor rdi, rdx
    rdi = v4158;

    // 0x1810cb71b: mov rcx, rdi
    rcx = v4169;

    // 0x1810cb722: mov rax, rdi
    rax = v4169;

    // 0x1810cb736: mov r11, r13
    r11 = v3078;

    // 0x1810cb739: xor r11, r9
    r11 = v4198;

    // 0x1810cb740: mov rcx, r11
    rcx = v4209;

    // 0x1810cb747: mov r14, r11
    r14 = v4209;

    // 0x1810cb76f: mov r11, rcx
    r11 = v4269;

    // 0x1810cb783: mov rdi, r13
    rdi = v3078;

    // 0x1810cb786: xor rdi, rdx
    rdi = v4289;

    // 0x1810cb78d: mov rcx, rdi
    rcx = v4300;

    // 0x1810cb794: mov r9, rdi
    r9 = v4300;

    // 0x1810cb7b5: mov rdx, rcx
    rdx = v4349;

    // 0x1810cb7cf: mov r14, r10
    r14 = v4150;

    // 0x1810cb7dc: mov rdi, r14
    rdi = v4395;

    // 0x1810cb7df: imul rdi, rcx
    rdi = v4416;

    // 0x1810cb7e3: mov rcx, r11
    rcx = v4276;

    // 0x1810cb7f6: mov r11, r13
    r11 = v3078;

    // 0x1810cb7f9: xor r11, r9
    r11 = v4433;

    // 0x1810cb800: mov rcx, r11
    rcx = v4444;

    // 0x1810cb807: mov r15, r11
    r15 = v4444;

    // 0x1810cb80e: shr r15, cl
    r15 = v4459;

    // 0x1810cb840: mov r11, rsi
    r11 = v4524;

    // 0x1810cb851: mov rsi, r13
    rsi = v3078;

    // 0x1810cb854: xor rsi, rdx
    rsi = v4544;

    // 0x1810cb85b: mov rcx, rsi
    rcx = v4555;

    // 0x1810cb862: mov r9, rsi
    r9 = v4555;

    // 0x1810cb89e: lea rax, [rdi + rdx]
    rax = v4418;

    // 0x1810cb8b3: add rax, r14
    rax = v4665;

    // 0x1810cb8c0: mov rbx, r13
    rbx = v3078;

    // 0x1810cb8c3: mov r11, r13
    r11 = v3078;

    // 0x1810cb8c6: xor r11, rsi
    r11 = v4675;

    // 0x1810cb8cd: mov rcx, r11
    rcx = v4688;

    // 0x1810cb8d4: mov r15, r11
    r15 = v4688;

    // 0x1810cb8eb: xor r13, r11
    r13 = v4724;

    // 0x1810cb8f2: mov rcx, r13
    rcx = v4733;

    // 0x1810cb8f9: mov r14, r13
    r14 = v4733;

    // 0x1810cb91b: mov r11, rbx
    r11 = v4677;

    // 0x1810cb91e: xor r11, rsi
    r11 = v4784;

    // 0x1810cb925: mov rcx, r11
    rcx = v4795;

    // 0x1810cb92c: mov r13, r11
    r13 = v4795;

    // 0x1810cb961: imul rax, r12
    rax = v4667;

    // 0x1810cb97d: mov r8, rbx
    r8 = v4677;

    // 0x1810cb980: xor r8, rsi
    r8 = v4893;

    // 0x1810cb987: mov rcx, r8
    rcx = v4904;

    // 0x1810cb98e: mov r11, r8
    r11 = v4904;

    // 0x1810cb9bf: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3464;

    // 0x1810cb9d1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3524;

    // 0x1810cb9e7: mov r11, rbx
    r11 = v4677;

    // 0x1810cb9ea: xor r11, rsi
    r11 = v4989;

    // 0x1810cb9f1: mov rcx, r11
    rcx = v5000;

    // 0x1810cb9f8: mov rbx, r11
    rbx = v5000;

    // 0x1810cba17: mov rcx, rbx
    rcx = v5049;

    // 0x1810cba20: sub rcx, rdx
    rcx = v5077;

    // 0x1810cba33: mov r11, qword ptr [rbp - 0x60]
    r11 = v3287;

    // 0x1810cba59: add rax, rdx
    rax = v5139;

    // 0x1810cba5c: mov r14, rax
    r14 = v5162;

    // 0x1810cba71: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3300;

    // 0x1810cba75: sub rax, rcx
    rax = t2;

    // 0x1810cba78: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3891;

    // 0x1810cba7f: imul rax, r10
    rax = v5191;

    // 0x1810cba83: sub r8, rcx
    r8 = t2;

    // 0x1810cba86: sub r8, rax
    r8 = t3;

    // 0x1810cba8e: add r8, rax
    r8 = v5201;

    // 0x1810cba91: add rcx, r8
    rcx = t4;

    // 0x1810cba94: or r13, r12
    r13 = v4867;

    // 0x1810cba9e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4403;

    // 0x1810cbaa2: or rdx, qword ptr [rbp - 8]
    rdx = v5259;

    // 0x1810cbab1: neg r8
    r8 = t5;

    // 0x1810cbab4: imul r8, r13
    r8 = v5297;

    // 0x1810cbab8: add r8, rcx
    r8 = t6;

    // 0x1810cbabb: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4500;

    // 0x1810cbac9: mov rax, qword ptr [rbp - 0x70]
    rax = v3855;

    // 0x1810cbaed: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3622;

    // 0x1810cbaf5: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2996;

    // 0x1810cbb1b: sub rax, qword ptr [rbp - 0x88]
    rax = v5420;

    // 0x1810cbb22: mov rcx, r10
    rcx = v5199;

    // 0x1810cbb3c: sub rax, qword ptr [rbp - 0x90]
    rax = t7;

    // 0x1810cbb43: imul rax, r10
    rax = v5455;

    // 0x1810cbb59: sub rax, qword ptr [rbp - 0x98]
    rax = v5480;

    // 0x1810cbb68: mov rax, qword ptr [rbp - 0x78]
    rax = v3692;

    // 0x1810cbb80: imul r14, r10
    r14 = v5530;

    // 0x1810cbb8e: mov rax, qword ptr [rbp - 0xd8]
    rax = v3233;

    // 0x1810cbba3: add r10, r11
    r10 = v5550;

    // 0x1810cbba6: imul r10, rcx
    r10 = v5552;

    // 0x1810cbbb0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4071;

    // 0x1810cbbbe: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5241;

    // 0x1810cbbc5: or r15, r12
    r15 = v5591;

    // 0x1810cbbc8: mov rax, qword ptr [rbp - 0x80]
    rax = t8;

    // 0x1810cbbcc: imul rax, r15
    rax = v5600;

    // 0x1810cbbd0: mov r13, qword ptr [rbp - 0x70]
    r13 = v3855;

    // 0x1810cbbd4: add rax, r13
    rax = t9;

    // 0x1810cbbdb: mov rax, qword ptr [rbp - 0xf8]
    rax = v3326;

    // 0x1810cbbe2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3378;

    // 0x1810cbbe9: sub rax, rcx
    rax = t10;

    // 0x1810cbbec: imul rax, r15
    rax = v5631;

    // 0x1810cbbf0: add rax, rcx
    rax = t11;

    // 0x1810cbbfa: mov rax, qword ptr [rbp - 0x88]
    rax = v3339;

    // 0x1810cbc01: sub r9, rax
    r9 = v4979;

    // 0x1810cbc04: mov r8, qword ptr [rbp - 0x50]
    r8 = v5434;

    // 0x1810cbc08: sub r9, r8
    r9 = v5664;

    // 0x1810cbc0f: add r9, r8
    r9 = v5672;

    // 0x1810cbc12: add rax, r9
    rax = v5686;

    // 0x1810cbc18: mov r8, qword ptr [rbp - 0x18]
    r8 = v5279;

    // 0x1810cbc20: add r9, rax
    r9 = v5694;

    // 0x1810cbc2a: or rdi, qword ptr [rbp - 0x110]
    rdi = v2910;

    // 0x1810cbc31: or rdi, qword ptr [rbp - 0x58]
    rdi = v4403;

    // 0x1810cbc35: or rdi, qword ptr [rbp - 8]
    rdi = v5742;

    // 0x1810cbc39: or rdi, r12
    rdi = v5749;

    // 0x1810cbc3c: or rdi, rdx
    rdi = v5756;

    // 0x1810cbc3f: mov rax, rdx
    rax = v5573;

    // 0x1810cbc4c: imul r9, rdi
    r9 = v5772;

    // 0x1810cbc5d: imul rdi, qword ptr [rbp - 0x100]
    rdi = v3352;

    // 0x1810cbc6c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3365;

    // 0x1810cbc73: sub rdi, r13
    rdi = t12;

    // 0x1810cbc76: imul rdi, r15
    rdi = v5805;

    // 0x1810cbc7a: add rdi, r13
    rdi = t13;

    // 0x1810cbc7d: mov rdx, rsi
    rdx = v5378;

    // 0x1810cbc87: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3391;

    // 0x1810cbc8e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3421;

    // 0x1810cbc92: sub r9, rdi
    r9 = t14;

    // 0x1810cbc95: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5463;

    // 0x1810cbc99: sub r9, rcx
    r9 = t15;

    // 0x1810cbca0: add r9, rcx
    r9 = v5850;

    // 0x1810cbca3: add rdi, r9
    rdi = t16;

    // 0x1810cbca6: neg r9
    r9 = t17;

    // 0x1810cbca9: imul r9, r8
    r9 = v5880;

    // 0x1810cbcad: add r9, rdi
    r9 = t18;

    // 0x1810cbcb7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3404;

    // 0x1810cbcbe: sub rbx, rdi
    rbx = v5376;

    // 0x1810cbcc1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5492;

    // 0x1810cbcc5: sub rbx, rsi
    rbx = v5913;

    // 0x1810cbccc: add rbx, rsi
    rbx = v5921;

    // 0x1810cbccf: add rdi, rbx
    rdi = v5935;

    // 0x1810cbcd9: add rbx, rdi
    rbx = v5943;

    // 0x1810cbce3: mov r9, rdx
    r9 = v5825;

    // 0x1810cbce6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5509;

    // 0x1810cbcfe: mov rbx, rcx
    rbx = v5986;

    // 0x1810cbd12: sub r8, rsi
    r8 = v6020;

    // 0x1810cbd15: imul r8, qword ptr [rbp - 0xb8]
    r8 = v6028;

    // 0x1810cbd1d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5049;

    // 0x1810cbd24: sub rcx, rsi
    rcx = v6042;

    // 0x1810cbd3f: add rsi, rbx
    rsi = v6012;

    // 0x1810cbd52: add rdi, rdx
    rdi = v6098;

    // 0x1810cbd66: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3287;

    // 0x1810cbd82: add rsi, rdx
    rsi = v6149;

    // 0x1810cbdb4: sub r11, rdx
    r11 = v6191;

    // 0x1810cbdb7: mov rax, qword ptr [rbp - 0x48]
    rax = v5261;

    // 0x1810cbdbb: imul rax, r11
    rax = v6213;

    // 0x1810cbdcc: add rsi, r11
    rsi = v6235;

    // 0x1810cbdcf: imul rsi, r12
    rsi = v6237;

    // 0x1810cbdda: add r10, rdx
    r10 = v6249;

    // 0x1810cbdf4: mov r12, r9
    r12 = v5982;

    // 0x1810cbdfe: pop rbp
    rbp = v2057;

    // 0x180b1668f: mov rbp, rsp
    rbp = v6314;

    // 0x180b16699: mov rdi, r12
    rdi = v6299;

    // 0x180b166a3: mov rax, qword ptr [r12]
    rax = v5170;

    // 0x180b166ae: mov rax, qword ptr [r12 + 0x38]
    rax = v5309;

    // 0x180b166ba: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180b166c6: mov rax, qword ptr [r12 + 0x80]
    rax = v5643;

    // 0x180b166d5: mov rdx, qword ptr [r12 + 0x198]
    rdx = v6106;

    // 0x180b16716: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2247;

    // 0x180b1671e: add rax, r14
    rax = t19;

    // 0x180b16728: sub rdx, rax
    rdx = t20;

    // 0x180b16735: add rcx, rdx
    rcx = t21;

    // 0x180b16738: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180b16748: add rcx, rax
    rcx = v6469;

    // 0x180b1674b: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2398;

    // 0x180b16753: mov r10, qword ptr [rdi + 0x120]
    r10 = v5817;

    // 0x180b16761: mov rax, qword ptr [rdi + 0x138]
    rax = v2053;

    // 0x180b1676f: mov rax, qword ptr [rdi + 0x170]
    rax = v2411;

    // 0x180b1677a: mov eax, dword ptr [rdi + 0x178]
    rax = t22;

    // 0x180b167a3: mov rdx, qword ptr [rdi + 0x190]
    rdx = v5963;

    // 0x180b167b1: mov rsi, qword ptr [rdi + 0x78]
    rsi = v5608;

    // 0x180b167b5: mov r11, qword ptr [rdi + 8]
    r11 = v2059;

    // 0x180b167b9: mov r13, qword ptr [rdi + 0xc8]
    r13 = v2051;

    // 0x180b167de: mov rdi, rax
    rdi = v6626;

    // 0x180b167e1: xor rdi, rdx
    rdi = v6628;

    // 0x180b167e8: mov rcx, rdi
    rcx = v6639;

    // 0x180b167ef: mov r8, rdi
    r8 = v6639;

    // 0x180b1680a: mov r9, rax
    r9 = v6626;

    // 0x180b1680d: xor r9, rdi
    r9 = v6679;

    // 0x180b16814: mov rcx, r9
    rcx = v6690;

    // 0x180b1681b: mov r15, r9
    r15 = v6690;

    // 0x180b16840: add rsi, rcx
    rsi = t23;

    // 0x180b1684a: xor r11, r10
    r11 = t24;

    // 0x180b16854: add r13, rcx
    r13 = t25;

    // 0x180b16872: mov r13, qword ptr [rbp - 0x38]
    r13 = v6401;

    // 0x180b1689e: mov rdi, rcx
    rdi = v6858;

    // 0x180b168ca: mov r10, rax
    r10 = v6626;

    // 0x180b168cd: xor r10, r8
    r10 = v6925;

    // 0x180b168d4: mov rcx, r10
    rcx = v6936;

    // 0x180b168db: mov r11, r10
    r11 = v6936;

    // 0x180b1691c: mov r9, rax
    r9 = v6626;

    // 0x180b1691f: mov r11, rax
    r11 = v6626;

    // 0x180b16929: xor r9, r8
    r9 = v7028;

    // 0x180b16930: mov rcx, r9
    rcx = v7052;

    // 0x180b16937: mov r10, r9
    r10 = v7052;

    // 0x180b16972: mov r9, rcx
    r9 = v7133;

    // 0x180b1697c: mov rbx, rsi
    rbx = v6877;

    // 0x180b16982: mov rcx, rax
    rcx = v7150;

    // 0x180b16985: mov r10, rax
    r10 = v7150;

    // 0x180b16988: sub rcx, rdi
    rcx = v7158;

    // 0x180b1698b: add rdi, rsi
    rdi = v6877;

    // 0x180b1698e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6454;

    // 0x180b16a1c: mov rcx, r10
    rcx = v7160;

    // 0x180b16a1f: sub rcx, rdi
    rcx = v7334;

    // 0x180b16a22: add rdi, rbx
    rdi = v7148;

    // 0x180b16a3a: sub r14, rbx
    r14 = t26;

    // 0x180b16a3d: add r14, rcx
    r14 = t27;

    // 0x180b16a4a: add rcx, r14
    rcx = t28;

    // 0x180b16a51: mov rax, r10
    rax = v7160;

    // 0x180b16a54: mov rsi, r10
    rsi = v7160;

    // 0x180b16a57: sub rsi, rcx
    rsi = v7408;

    // 0x180b16a5a: add rcx, rbx
    rcx = v7148;

    // 0x180b16a5d: mov r14, rdx
    r14 = v7178;

    // 0x180b16a64: mov rcx, qword ptr [rsi + rcx]
    rcx = v7322;

    // 0x180b16a76: mov r10, r9
    r10 = v7144;

    // 0x180b16a79: mov rdi, rax
    rdi = v7406;

    // 0x180b16a7c: mov rdx, rax
    rdx = v7406;

    // 0x180b16a7f: sub rdi, rcx
    rdi = v7459;

    // 0x180b16a86: lea rax, [rcx + rbx]
    rax = v7148;

    // 0x180b16a8a: add rax, rdi
    rax = v7475;

    // 0x180b16ab9: sub r8, rcx
    r8 = v7535;

    // 0x180b16abc: sub r8, rdi
    r8 = v7543;

    // 0x180b16aed: mov r12, r10
    r12 = v7457;

    // 0x180b16af7: add rbx, rax
    rbx = v7148;

    // 0x180b16afe: sub rdx, rax
    rdx = v7461;

    // 0x180b16b01: mov rbx, rdx
    rbx = v7632;

    // 0x180b16b0e: mov r8, r11
    r8 = v7032;

    // 0x180b16b11: xor r8, rdi
    r8 = v7642;

    // 0x180b16b18: mov rcx, r8
    rcx = v7653;

    // 0x180b16b1f: mov rax, r8
    rax = v7653;

    // 0x180b16b3d: mov r11, qword ptr [rbp - 0x28]
    r11 = v6497;

    // 0x180b16b41: mov r10, r11
    r10 = v7702;

    // 0x180b16b44: xor r10, r8
    r10 = t29;

    // 0x180b16b47: imul r10, r8
    r10 = t30;

    // 0x180b16b4b: mov rcx, r10
    rcx = v7713;

    // 0x180b16b4e: shr rcx, 0x3c
    rcx = t31;

    // 0x180b16b52: mov rdi, r10
    rdi = v7713;

    // 0x180b16b55: shr rdi, 0x20
    rdi = t32;

    // 0x180b16b59: shr rdi, cl
    rdi = t33;

    // 0x180b16b69: xor rdi, r10
    rdi = t34;

    // 0x180b16b6c: imul rdi, r8
    rdi = t35;

    // 0x180b16b7a: mov r10, r11
    r10 = v7702;

    // 0x180b16b7d: mov r15, r11
    r15 = v7702;

    // 0x180b16b80: xor r10, r8
    r10 = t36;

    // 0x180b16b83: imul r10, r8
    r10 = t37;

    // 0x180b16b87: mov rcx, r10
    rcx = v7776;

    // 0x180b16b8a: shr rcx, 0x3c
    rcx = t38;

    // 0x180b16b8e: mov rax, r10
    rax = v7776;

    // 0x180b16b91: shr rax, 0x20
    rax = t39;

    // 0x180b16b95: shr rax, cl
    rax = t40;

    // 0x180b16b98: xor rax, r10
    rax = t41;

    // 0x180b16b9b: imul rax, r8
    rax = t42;

    // 0x180b16bb2: xor rdi, rax
    rdi = t43;

    // 0x180b16bc2: sete r11b
    r11 = t44;

    // 0x180b16bd4: mov r8, r15
    r8 = v7767;

    // 0x180b16bd7: xor r8, rdi
    r8 = t45;

    // 0x180b16bda: imul r8, rdi
    r8 = t46;

    // 0x180b16bde: mov rcx, r8
    rcx = v7873;

    // 0x180b16be1: shr rcx, 0x3c
    rcx = t47;

    // 0x180b16be5: mov r10, r8
    r10 = v7873;

    // 0x180b16be8: shr r10, 0x20
    r10 = t48;

    // 0x180b16bec: shr r10, cl
    r10 = t49;

    // 0x180b16bef: xor r10, r8
    r10 = t50;

    // 0x180b16bf2: imul r10, rdi
    r10 = t51;

    // 0x180b16bf6: xor r10, rax
    r10 = t52;

    // 0x180b16c08: sete dil
    rdi = t53;

    // 0x180b16c0c: mov ebx, edi
    rbx = t54;

    // 0x180b16c1b: mov r8, r15
    r8 = v7767;

    // 0x180b16c1e: xor r8, rdi
    r8 = t55;

    // 0x180b16c21: imul r8, rdi
    r8 = t56;

    // 0x180b16c25: mov rcx, r8
    rcx = v7960;

    // 0x180b16c28: shr rcx, 0x3c
    rcx = t57;

    // 0x180b16c2c: mov r10, r8
    r10 = v7960;

    // 0x180b16c2f: shr r10, 0x20
    r10 = t58;

    // 0x180b16c33: shr r10, cl
    r10 = t59;

    // 0x180b16c36: xor r10, r8
    r10 = t60;

    // 0x180b16c39: imul r10, rdi
    r10 = t61;

    // 0x180b16c3d: and bl, r11b
    rbx = t62;

    // 0x180b16c40: xor r10, rax
    r10 = t63;

    // 0x180b16c52: sete dil
    rdi = t64;

    // 0x180b16c56: mov r11d, edi
    r11 = t65;

    // 0x180b16c66: mov r8, r15
    r8 = v7767;

    // 0x180b16c69: xor r8, rdi
    r8 = t66;

    // 0x180b16c6c: imul r8, rdi
    r8 = t67;

    // 0x180b16c70: mov rcx, r8
    rcx = v8054;

    // 0x180b16c73: shr rcx, 0x3c
    rcx = t68;

    // 0x180b16c77: mov r10, r8
    r10 = v8054;

    // 0x180b16c7a: shr r10, 0x20
    r10 = t69;

    // 0x180b16c7e: shr r10, cl
    r10 = t70;

    // 0x180b16c81: xor r10, r8
    r10 = t71;

    // 0x180b16c84: imul r10, rdi
    r10 = t72;

    // 0x180b16c88: xor r10, rax
    r10 = t73;

    // 0x180b16c8b: sub r10, rdx
    r10 = v8094;

    // 0x180b16c98: add rdi, r10
    rdi = t74;

    // 0x180b16c9b: movzx eax, bl
    rax = t75;

    // 0x180b16c9e: and eax, r11d
    rax = t76;

    // 0x180b16ca8: imul rdi, rax
    rdi = t77;

    // 0x180b16cac: add rdi, rdx
    rdi = v8142;

    // 0x180b16cb9: mov r8, qword ptr [rbp - 0x70]
    r8 = v6550;

    // 0x180b16cbd: mov r10, r8
    r10 = v8156;

    // 0x180b16cc0: xor r10, rdx
    r10 = v8154;

    // 0x180b16cc7: mov rcx, r10
    rcx = v8167;

    // 0x180b16cce: mov rax, r10
    rax = v8167;

    // 0x180b16ce2: mov rbx, r8
    rbx = v8156;

    // 0x180b16ce5: mov r15, r8
    r15 = v8156;

    // 0x180b16ce8: xor rbx, r11
    rbx = v8196;

    // 0x180b16cef: mov rcx, rbx
    rcx = v8209;

    // 0x180b16cf6: mov r8, rbx
    r8 = v8209;

    // 0x180b16d11: mov rdx, r14
    rdx = v7426;

    // 0x180b16d24: sub r9, rdi
    r9 = t78;

    // 0x180b16d55: mov r10, r15
    r10 = v8200;

    // 0x180b16d58: mov r12, r15
    r12 = v8200;

    // 0x180b16d5b: xor r10, rax
    r10 = v8344;

    // 0x180b16d62: mov rcx, r10
    rcx = v8357;

    // 0x180b16d69: mov r11, r10
    r11 = v8357;

    // 0x180b16da0: mov r10, r12
    r10 = v8348;

    // 0x180b16da3: xor r10, rax
    r10 = v8424;

    // 0x180b16daa: mov rcx, r10
    rcx = v8435;

    // 0x180b16db1: mov r11, r10
    r11 = v8435;

    // 0x180b16df1: mov r11, r12
    r11 = v8348;

    // 0x180b16df4: xor r11, r10
    r11 = v8530;

    // 0x180b16dfb: mov rcx, r11
    rcx = v8541;

    // 0x180b16e02: mov rdx, r11
    rdx = v8541;

    // 0x180b16e0c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7477;

    // 0x180b16e10: mov r15, qword ptr [rsi + rcx]
    r15 = v7322;

    // 0x180b16e25: mov r8, rdx
    r8 = v8585;

    // 0x180b16e28: sub r8, rdi
    r8 = t79;

    // 0x180b16e2b: mov rdx, r9
    rdx = v8303;

    // 0x180b16e32: sub r8, r9
    r8 = v8605;

    // 0x180b16e3f: mov r11, r15
    r11 = v8572;

    // 0x180b16e42: xor r11, r10
    r11 = v8634;

    // 0x180b16e49: mov rcx, r11
    rcx = v8645;

    // 0x180b16e50: mov r9, r11
    r9 = v8645;

    // 0x180b16e64: add r14, r8
    r14 = t80;

    // 0x180b16e78: mov r11, r15
    r11 = v8572;

    // 0x180b16e7b: xor r11, r10
    r11 = v8695;

    // 0x180b16e82: mov rcx, r11
    rcx = v8706;

    // 0x180b16e89: mov r8, r11
    r8 = v8706;

    // 0x180b16eaa: mov r12, qword ptr [rbp - 0x40]
    r12 = v7513;

    // 0x180b16ebc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8284;

    // 0x180b16ec0: sub rcx, rsi
    rcx = v8794;

    // 0x180b16ece: mov r13, rcx
    r13 = v8817;

    // 0x180b16ef9: mov r9, r15
    r9 = v8572;

    // 0x180b16efc: xor r9, rax
    r9 = v8869;

    // 0x180b16f03: mov rcx, r9
    rcx = v8880;

    // 0x180b16f0a: mov r10, r9
    r10 = v8880;

    // 0x180b16f30: mov r11, rcx
    r11 = v8944;

    // 0x180b16f44: mov r9, r15
    r9 = v8572;

    // 0x180b16f47: xor r9, rax
    r9 = v8959;

    // 0x180b16f4e: mov rcx, r9
    rcx = v8970;

    // 0x180b16f55: mov r10, r9
    r10 = v8970;

    // 0x180b16f92: mov r10, r15
    r10 = v8572;

    // 0x180b16f95: xor r10, rax
    r10 = v9061;

    // 0x180b16f9c: mov rcx, r10
    rcx = v9072;

    // 0x180b16fa3: mov rdx, r10
    rdx = v9072;

    // 0x180b16fbe: mov rax, rdx
    rax = v9112;

    // 0x180b16fc1: sub rax, rdi
    rax = t81;

    // 0x180b16fc4: sub rax, qword ptr [rbp - 0x18]
    rax = v9132;

    // 0x180b16fc8: sub rax, r14
    rax = v9140;

    // 0x180b16fcb: sub rax, r13
    rax = v9148;

    // 0x180b16fd8: add r8, rax
    r8 = t82;

    // 0x180b16fe5: mov r11, r15
    r11 = v8572;

    // 0x180b16fe8: xor r11, r10
    r11 = v9174;

    // 0x180b16fef: mov rcx, r11
    rcx = v9185;

    // 0x180b16ff6: mov r13, r11
    r13 = v9185;

    // 0x180b1700a: mov r9, r15
    r9 = v8572;

    // 0x180b1700d: xor r15, rdx
    r15 = v9214;

    // 0x180b17014: mov rcx, r15
    rcx = v9225;

    // 0x180b1701b: mov rax, r15
    rax = v9225;

    // 0x180b1706c: mov r11, r9
    r11 = v9216;

    // 0x180b1706f: xor r11, rdx
    r11 = v9337;

    // 0x180b17076: mov rcx, r11
    rcx = v9348;

    // 0x180b1707d: mov rbx, r11
    rbx = v9348;

    // 0x180b170b0: mov r11, r9
    r11 = v9216;

    // 0x180b170b3: mov rbx, r9
    rbx = v9216;

    // 0x180b170bd: xor r11, r13
    r11 = v9421;

    // 0x180b170c4: mov rcx, r11
    rcx = v9445;

    // 0x180b170cb: mov r15, r11
    r15 = v9445;

    // 0x180b170d5: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7432;

    // 0x180b170dc: mov r9, qword ptr [rbp - 0x30]
    r9 = v7613;

    // 0x180b170e0: mov r10, qword ptr [rbp - 0xe8]
    r10 = v7820;

    // 0x180b17120: mov r11, rbx
    r11 = v9425;

    // 0x180b17123: xor r11, rdx
    r11 = v9553;

    // 0x180b1712a: mov rcx, r11
    rcx = v9564;

    // 0x180b17131: mov r15, r11
    r15 = v9564;

    // 0x180b17145: sub r15, rdi
    r15 = t83;

    // 0x180b17148: sub r15, qword ptr [rbp - 0x18]
    r15 = v9611;

    // 0x180b1714c: sub r15, r14
    r15 = v9619;

    // 0x180b1714f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8817;

    // 0x180b17153: sub r15, rcx
    r15 = v9627;

    // 0x180b17156: sub r15, r8
    r15 = v9637;

    // 0x180b17163: add rax, r15
    rax = t84;

    // 0x180b17166: add rdi, qword ptr [rbp - 0xb0]
    rdi = t85;

    // 0x180b1716d: add rdi, qword ptr [rbp - 0xc0]
    rdi = v9663;

    // 0x180b17174: add rdi, rcx
    rdi = v9671;

    // 0x180b17177: add rdi, r8
    rdi = v9679;

    // 0x180b17185: add rdi, rax
    rdi = v9687;

    // 0x180b17188: mov rsi, qword ptr [rbp - 0x158]
    rsi = v6362;

    // 0x180b1718f: mov r8, qword ptr [rbp - 0x140]
    r8 = v6564;

    // 0x180b17196: sub rsi, r8
    rsi = t86;

    // 0x180b17199: mov rax, qword ptr [rbp - 0x68]
    rax = v8804;

    // 0x180b1719d: or rax, qword ptr [rbp - 0x80]
    rax = v8264;

    // 0x180b171a1: mov rcx, rax
    rcx = v9730;

    // 0x180b171a8: mov rax, r12
    rax = v9278;

    // 0x180b171ab: or rax, qword ptr [rbp - 0x20]
    rax = v8748;

    // 0x180b171af: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8124;

    // 0x180b171b6: or rdx, rcx
    rdx = v9759;

    // 0x180b171b9: mov rcx, rdx
    rcx = v9761;

    // 0x180b171bc: or rcx, qword ptr [rbp - 0xa0]
    rcx = t87;

    // 0x180b171c3: or rcx, qword ptr [rbp - 0x98]
    rcx = t88;

    // 0x180b171ca: or rcx, qword ptr [rbp - 0xa8]
    rcx = t89;

    // 0x180b171d1: or rcx, r13
    rcx = v9784;

    // 0x180b171d4: or rcx, rax
    rcx = v9791;

    // 0x180b171d7: imul rsi, rcx
    rsi = t90;

    // 0x180b171db: add rsi, r8
    rsi = t91;

    // 0x180b171de: mov r11, rsi
    r11 = v9809;

    // 0x180b171eb: lea rsi, [r10 + rdi]
    rsi = t92;

    // 0x180b171ef: add rsi, 0x604d
    rsi = t93;

    // 0x180b171fa: mov r12, qword ptr [rbp - 0xf8]
    r12 = v6299;

    // 0x180b1720a: or rdx, rax
    rdx = v9761;

    // 0x180b1720d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6497;

    // 0x180b17211: mov r8, qword ptr [rbp - 0x118]
    r8 = v6732;

    // 0x180b17218: add rdi, r8
    rdi = t94;

    // 0x180b1721b: mov rbx, qword ptr [rbp - 0x110]
    rbx = v6830;

    // 0x180b17222: sub rdi, rbx
    rdi = t95;

    // 0x180b17229: mov r14, qword ptr [rbp - 0x100]
    r14 = v7457;

    // 0x180b17230: mov rax, r14
    rax = v9906;

    // 0x180b17237: mov rdi, qword ptr [rbp - 0x120]
    rdi = v6751;

    // 0x180b1723e: sub rdi, rbx
    rdi = t96;

    // 0x180b17241: sub rdi, rax
    rdi = v9916;

    // 0x180b17244: imul rdi, rdx
    rdi = t97;

    // 0x180b17248: mov r15, qword ptr [rbp - 0x128]
    r15 = v6770;

    // 0x180b1724f: add r8, r15
    r8 = t98;

    // 0x180b17252: sub r8, rbx
    r8 = t99;

    // 0x180b17255: sub r8, rax
    r8 = v9946;

    // 0x180b17258: sub r8, rdi
    r8 = t100;

    // 0x180b1725b: mov r9, r8
    r9 = v9962;

    // 0x180b1725e: mov r8, qword ptr [rbp - 0x130]
    r8 = v6858;

    // 0x180b17265: add rax, r8
    rax = v9972;

    // 0x180b17268: add rax, rdi
    rax = t101;

    // 0x180b1726f: add rax, r9
    rax = v9982;

    // 0x180b17281: mov r11, qword ptr [rbp - 0x38]
    r11 = v6401;

    // 0x180b17295: mov r9, qword ptr [rbp - 0x148]
    r9 = v6524;

    // 0x180b1729c: xor rdi, r9
    rdi = t102;

    // 0x180b172ac: sub rax, rdi
    rax = t103;

    // 0x180b172b9: add r11, rax
    r11 = t104;

    // 0x180b172c0: add r11, rdi
    r11 = v10036;

    // 0x180b172c3: mov rax, qword ptr [rbp - 0x180]
    rax = v6388;

    // 0x180b172ca: sub rax, r11
    rax = t105;

    // 0x180b172cd: imul rax, rdx
    rax = t106;

    // 0x180b172d1: mov rdi, qword ptr [rbp - 0x178]
    rdi = v6537;

    // 0x180b172d8: sub rdi, r11
    rdi = t107;

    // 0x180b172db: add r11, rax
    r11 = t108;

    // 0x180b172de: sub rdi, rax
    rdi = t109;

    // 0x180b172e5: add rdi, r11
    rdi = v10106;

    // 0x180b172f0: mov rax, r14
    rax = v9906;

    // 0x180b172f3: or rax, r13
    rax = v9697;

    // 0x180b172f6: or rax, rdx
    rax = v9866;

    // 0x180b172f9: imul rax, qword ptr [rbp - 0x28]
    rax = t110;

    // 0x180b172fe: add rax, r8
    rax = t111;

    // 0x180b17309: mov rax, qword ptr [rbp - 0x150]
    rax = v6788;

    // 0x180b17310: sub rax, rbx
    rax = t112;

    // 0x180b17313: imul rax, rcx
    rax = t113;

    // 0x180b17317: add rax, r8
    rax = t114;

    // 0x180b17322: mov rax, qword ptr [rbp - 0x160]
    rax = v6807;

    // 0x180b1732c: imul rax, rcx
    rax = t115;

    // 0x180b17330: add rax, r8
    rax = t116;

    // 0x180b1733b: sub r15, r9
    r15 = t117;

    // 0x180b17342: add r15, r9
    r15 = v10034;

    // 0x180b1734d: mov rax, qword ptr [rbp - 0x108]
    rax = v6626;

    // 0x180b17354: mov r8, qword ptr [rbp - 0x90]
    r8 = v7432;

    // 0x180b1735b: sub r8, rax
    r8 = v10283;

    // 0x180b17362: add r8, rax
    r8 = v10281;

    // 0x180b17365: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6550;

    // 0x180b17369: sub rdi, r8
    rdi = v10305;

    // 0x180b17370: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9216;

    // 0x180b17377: mov rax, r15
    rax = v10319;

    // 0x180b1737a: sub rax, r8
    rax = v10321;

    // 0x180b1737d: add r8, rdi
    r8 = v10315;

    // 0x180b17380: sub rax, rdi
    rax = v10323;

    // 0x180b17387: add rax, r8
    rax = v10331;

    // 0x180b17392: mov r11, qword ptr [rbp - 0x188]
    r11 = v6590;

    // 0x180b173aa: mov rdi, qword ptr [rbp - 0x190]
    rdi = v6577;

    // 0x180b173c4: mov eax, dword ptr [rbp - 0x58]
    rax = t118;

    // 0x180b173c7: and al, byte ptr [rbp - 5]
    rax = t119;

    // 0x180b173ca: movzx eax, al
    rax = t120;

    // 0x180b173cd: mov r9d, dword ptr [rbp - 0x5c]
    r9 = t121;

    // 0x180b173d1: and r9d, eax
    r9 = t122;

    // 0x180b173d4: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v8944;

    // 0x180b173de: mov r8, qword ptr [rbp - 0x40]
    r8 = v7513;

    // 0x180b173fb: mov rax, qword ptr [rbp - 0x38]
    rax = v6401;

    // 0x180b17409: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9324;

    // 0x180b1741a: or eax, r9d
    rax = t122;

    // 0x180b1741d: or eax, esi
    rax = t122;

    // 0x180b1741f: or rax, qword ptr [rbp - 0x98]
    rax = t123;

    // 0x180b17426: mov r11, qword ptr [rbp - 0xa8]
    r11 = v6912;

    // 0x180b17434: or r11, rax
    r11 = t124;

    // 0x180b17437: or r11, rbx
    r11 = v10560;

    // 0x180b1743a: or r11, r8
    r11 = v10567;

    // 0x180b17441: mov rax, r11
    rax = v10574;

    // 0x180b17447: add rdx, rdi
    rdx = v10581;

    // 0x180b1744a: add rax, qword ptr [rbp - 0x168]
    rax = v7213;

    // 0x180b17468: mov rax, qword ptr [rbp - 0x198]
    rax = v6603;

    // 0x180b1746f: sub rax, r15
    rax = v10638;

    // 0x180b17476: add rax, r15
    rax = v10319;

    // 0x180b17481: mov rax, qword ptr [rbp - 0x68]
    rax = v8804;

    // 0x180b1748b: mov rcx, rax
    rcx = v10680;

    // 0x180b174a2: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8585;

    // 0x180b174af: imul rcx, rax
    rcx = v10711;

    // 0x180b174b6: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9112;

    // 0x180b174e1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9278;

    // 0x180b174ec: add rdx, rax
    rdx = v10763;

    // 0x180b174f7: or r14, qword ptr [rbp - 0x88]
    r14 = v8124;

    // 0x180b17508: imul rax, r14
    rax = t125;

    // 0x180b1750c: add rax, qword ptr [rbp - 0x1a0]
    rax = t126;

    // 0x180b17513: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9730;

    // 0x180b17517: or rdi, qword ptr [rbp - 0x20]
    rdi = v8748;

    // 0x180b17525: imul rcx, r14
    rcx = t127;

    // 0x180b17529: add r10, rcx
    r10 = t128;

    // 0x180b17530: sub rcx, r10
    rcx = v10828;

    // 0x180b1753d: add rdx, rcx
    rdx = t129;

    // 0x180b17544: sub rcx, rdx
    rcx = v10844;

    // 0x180b17551: add rdi, rcx
    rdi = t130;

    // 0x180b17558: add r10, rax
    r10 = v10809;

    // 0x180b1755b: add r10, rdx
    r10 = v10888;

    // 0x180b1755e: add r10, rdi
    r10 = v10896;

    // 0x180b1756b: add rax, r10
    rax = t131;

    // 0x180b1756e: add rax, qword ptr [rbp - 0x10]
    rax = t132;

    // 0x180b17579: pop rbp
    rbp = v6309;

    // 0x1803c40d8: mov rsp, r12
    rsp = v9842;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9817;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9994;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10126;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v5716;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5788;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10165;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10198;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10231;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10262;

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
    rax = v10351;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5892;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10652;

    // 0x180014911: mov rdi, rdx
    rdi = v10972;

    // 0x180014914: mov rsi, rcx
    rsi = v10970;

    // 0x180014921: imul rdx, rax
    rdx = t133;

    // 0x180014925: mov r14, rdx
    r14 = v11096;

    // 0x180014928: shr r14, 0x20
    r14 = t134;

    // 0x18001492c: mov rcx, rdx
    rcx = v11096;

    // 0x18001492f: shr rcx, 0x3c
    rcx = t135;

    // 0x180014933: shr r14, cl
    r14 = t136;

    // 0x180014936: xor r14, rdx
    r14 = t137;

    // 0x180014939: imul r14, rax
    r14 = t138;

    // 0x18001493d: xor r14, rdi
    r14 = t139;

    // 0x18001494a: imul rax, r14
    rax = t140;

    // 0x180014958: xor rdx, rdi
    rdx = t141;

    // 0x18001495b: xor rdx, rax
    rdx = t142;

    // 0x180014968: imul rax, r14
    rax = t143;

    // 0x180014973: sub r8, rax
    r8 = t144;

    // 0x180014976: lea rbx, [rsp + 0x20]
    rbx = 0x7fff001fefd0;

    // 0x18001497b: mov rcx, rbx
    rcx = v11181;

    // 0x18001497e: call r8
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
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
    *(uint8_t*)0x7fff001fee7f = t152;
    *(uint8_t*)0x7fff001fee7e = t153;
    *(uint8_t*)0x7fff001fee7d = t154;
    *(uint8_t*)0x7fff001fee7c = t155;
    *(uint8_t*)0x7fff001fee7b = t156;
    *(uint8_t*)0x7fff001fee7a = t157;
    *(uint8_t*)0x7fff001fee79 = t158;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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
    *(uint8_t*)0x7fff001feebf = t166;
    *(uint8_t*)0x7fff001feebe = t167;
    *(uint8_t*)0x7fff001feebd = t168;
    *(uint8_t*)0x7fff001feebc = t169;
    *(uint8_t*)0x7fff001feebb = t170;
    *(uint8_t*)0x7fff001feeba = t171;
    *(uint8_t*)0x7fff001feeb9 = t172;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t173;
    *(uint8_t*)0x7fff001feec6 = t174;
    *(uint8_t*)0x7fff001feec5 = t175;
    *(uint8_t*)0x7fff001feec4 = t176;
    *(uint8_t*)0x7fff001feec3 = t177;
    *(uint8_t*)0x7fff001feec2 = t178;
    *(uint8_t*)0x7fff001feec1 = t179;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t180;
    *(uint8_t*)0x7fff001feee6 = t181;
    *(uint8_t*)0x7fff001feee5 = t182;
    *(uint8_t*)0x7fff001feee4 = t183;
    *(uint8_t*)0x7fff001feee3 = t184;
    *(uint8_t*)0x7fff001feee2 = t185;
    *(uint8_t*)0x7fff001feee1 = t186;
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
    *(uint8_t*)0x7fff001feeff = t187;
    *(uint8_t*)0x7fff001feefe = t188;
    *(uint8_t*)0x7fff001feefd = t189;
    *(uint8_t*)0x7fff001feefc = t190;
    *(uint8_t*)0x7fff001feefb = t191;
    *(uint8_t*)0x7fff001feefa = t192;
    *(uint8_t*)0x7fff001feef9 = t193;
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
    *(uint8_t*)0x7fff001fef0f = t194;
    *(uint8_t*)0x7fff001fef0e = t195;
    *(uint8_t*)0x7fff001fef0d = t196;
    *(uint8_t*)0x7fff001fef0c = t197;
    *(uint8_t*)0x7fff001fef0b = t198;
    *(uint8_t*)0x7fff001fef0a = t199;
    *(uint8_t*)0x7fff001fef09 = t200;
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
    *(uint8_t*)0x7fff001fef37 = t201;
    *(uint8_t*)0x7fff001fef36 = t202;
    *(uint8_t*)0x7fff001fef35 = t203;
    *(uint8_t*)0x7fff001fef34 = t204;
    *(uint8_t*)0x7fff001fef33 = t205;
    *(uint8_t*)0x7fff001fef32 = t206;
    *(uint8_t*)0x7fff001fef31 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef7f = t215;
    *(uint8_t*)0x7fff001fef7e = t216;
    *(uint8_t*)0x7fff001fef7d = t217;
    *(uint8_t*)0x7fff001fef7c = t218;
    *(uint8_t*)0x7fff001fef7b = t219;
    *(uint8_t*)0x7fff001fef7a = t220;
    *(uint8_t*)0x7fff001fef79 = t221;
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
    *(uint8_t*)0x7fff001fefbf = t222;
    *(uint8_t*)0x7fff001fefbe = t223;
    *(uint8_t*)0x7fff001fefbd = t224;
    *(uint8_t*)0x7fff001fefbc = t225;
    *(uint8_t*)0x7fff001fefbb = t226;
    *(uint8_t*)0x7fff001fefba = t227;
    *(uint8_t*)0x7fff001fefb9 = t228;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dfcda: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181239ff1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18123a002: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810cb259: push rbp
    *(uint8_t*)0x7fff001fee37 = t222;
    *(uint8_t*)0x7fff001fee36 = t223;
    *(uint8_t*)0x7fff001fee35 = t224;
    *(uint8_t*)0x7fff001fee34 = t225;
    *(uint8_t*)0x7fff001fee33 = t226;
    *(uint8_t*)0x7fff001fee32 = t227;
    *(uint8_t*)0x7fff001fee31 = t228;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810cb2a8: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x5e2256719f724e2f;

    // 0x1810cb2b9: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x5e2256719f724e30;

    // 0x1810cb2d6: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x7fb473f0b2ad0e8e;

    // 0x1810cb2dd: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x1810cb2ec: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x7fb473f0b2ad0e8d;

    // 0x1810cb2f3: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v2910;

    // 0x1810cb3fd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3c4690e45ea9e497;

    // 0x1810cb41b: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v3233;

    // 0x1810cb422: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v2996;

    // 0x1810cb42d: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3268;

    // 0x1810cb437: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd3 = 0x7e;
    *(uint8_t*)0x7fff001fedd2 = 0x92;
    *(uint8_t*)0x7fff001fedd1 = 0xf1;
    *(uint64_t*)0x7fff001fedd0 = v3287;

    // 0x1810cb43f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t229;
    *(uint8_t*)0x7fff001fedee = t230;
    *(uint8_t*)0x7fff001feded = t231;
    *(uint8_t*)0x7fff001fedec = t232;
    *(uint8_t*)0x7fff001fedeb = t233;
    *(uint8_t*)0x7fff001fedea = t234;
    *(uint8_t*)0x7fff001fede9 = t235;
    *(uint64_t*)0x7fff001fede8 = v3300;

    // 0x1810cb447: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t236;
    *(uint8_t*)0x7fff001fedb6 = t237;
    *(uint8_t*)0x7fff001fedb5 = t238;
    *(uint8_t*)0x7fff001fedb4 = t239;
    *(uint8_t*)0x7fff001fedb3 = t240;
    *(uint8_t*)0x7fff001fedb2 = t241;
    *(uint8_t*)0x7fff001fedb1 = t242;
    *(uint64_t*)0x7fff001fedb0 = v3313;

    // 0x1810cb452: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t243;
    *(uint8_t*)0x7fff001fed3e = t244;
    *(uint8_t*)0x7fff001fed3d = t245;
    *(uint8_t*)0x7fff001fed3c = t246;
    *(uint8_t*)0x7fff001fed3b = t247;
    *(uint8_t*)0x7fff001fed3a = t248;
    *(uint8_t*)0x7fff001fed39 = t249;
    *(uint64_t*)0x7fff001fed38 = v3326;

    // 0x1810cb460: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3339;

    // 0x1810cb46e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t250;
    *(uint8_t*)0x7fff001fed36 = t251;
    *(uint8_t*)0x7fff001fed35 = t252;
    *(uint8_t*)0x7fff001fed34 = t253;
    *(uint8_t*)0x7fff001fed33 = t254;
    *(uint8_t*)0x7fff001fed32 = t255;
    *(uint8_t*)0x7fff001fed31 = t256;
    *(uint64_t*)0x7fff001fed30 = v3352;

    // 0x1810cb47c: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t257;
    *(uint8_t*)0x7fff001fed4e = t258;
    *(uint8_t*)0x7fff001fed4d = t259;
    *(uint8_t*)0x7fff001fed4c = t260;
    *(uint8_t*)0x7fff001fed4b = t261;
    *(uint8_t*)0x7fff001fed4a = t262;
    *(uint8_t*)0x7fff001fed49 = t263;
    *(uint64_t*)0x7fff001fed48 = v3365;

    // 0x1810cb48a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t264;
    *(uint8_t*)0x7fff001fed46 = t265;
    *(uint8_t*)0x7fff001fed45 = t266;
    *(uint8_t*)0x7fff001fed44 = t267;
    *(uint8_t*)0x7fff001fed43 = t268;
    *(uint8_t*)0x7fff001fed42 = t269;
    *(uint8_t*)0x7fff001fed41 = t270;
    *(uint64_t*)0x7fff001fed40 = v3378;

    // 0x1810cb498: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t271;
    *(uint8_t*)0x7fff001feda6 = t272;
    *(uint8_t*)0x7fff001feda5 = t273;
    *(uint8_t*)0x7fff001feda4 = t274;
    *(uint8_t*)0x7fff001feda3 = t275;
    *(uint8_t*)0x7fff001feda2 = t276;
    *(uint8_t*)0x7fff001feda1 = t277;
    *(uint64_t*)0x7fff001feda0 = v3391;

    // 0x1810cb4a6: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3404;

    // 0x1810cb4e9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3464;

    // 0x1810cb517: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3524;

    // 0x1810cb567: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3622;

    // 0x1810cb59a: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3692;

    // 0x1810cb620: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t278;
    *(uint8_t*)0x7fff001fedc6 = t279;
    *(uint8_t*)0x7fff001fedc5 = t280;
    *(uint8_t*)0x7fff001fedc4 = t281;
    *(uint8_t*)0x7fff001fedc3 = t282;
    *(uint8_t*)0x7fff001fedc2 = t283;
    *(uint8_t*)0x7fff001fedc1 = t284;
    *(uint64_t*)0x7fff001fedc0 = v3855;

    // 0x1810cb63f: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3891;

    // 0x1810cb66a: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3421;

    // 0x1810cb6a0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x17bc144538d1141e;

    // 0x1810cb6d5: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4071;

    // 0x1810cb6e3: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4100;

    // 0x1810cb772: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4269;

    // 0x1810cb7b8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4349;

    // 0x1810cb7d8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4403;

    // 0x1810cb82b: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4500;

    // 0x1810cb843: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4524;

    // 0x1810cb897: cmp r8, rax
    *(bytes<0>*)<sym> = 0x14cf9bd5b9c66a24;

    // 0x1810cb8a2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4644;

    // 0x1810cb965: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v4867;

    // 0x1810cb9b2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x93b3b5824f2e38ae;

    // 0x1810cba13: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v5049;

    // 0x1810cba4e: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v5031;

    // 0x1810cba5f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5162;

    // 0x1810cba97: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v5241;

    // 0x1810cbaa6: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5261;

    // 0x1810cbaad: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v5279;

    // 0x1810cbacd: sub qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t285;
    *(uint8_t*)0x7fff001fedb6 = t286;
    *(uint8_t*)0x7fff001fedb5 = t287;
    *(uint8_t*)0x7fff001fedb4 = t288;
    *(uint8_t*)0x7fff001fedb3 = t289;
    *(uint8_t*)0x7fff001fedb2 = t290;
    *(uint8_t*)0x7fff001fedb1 = t291;
    *(uint64_t*)0x7fff001fedb0 = t8;

    // 0x1810cbafc: mov qword ptr [rsi], r14
    *(uint64_t*)0x7fff001fee40 = v5170;

    // 0x1810cbaff: mov qword ptr [rsi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t292;
    *(uint8_t*)0x7fff001fee7e = t293;
    *(uint8_t*)0x7fff001fee7d = t294;
    *(uint8_t*)0x7fff001fee7c = t295;
    *(uint8_t*)0x7fff001fee7b = t296;
    *(uint8_t*)0x7fff001fee7a = t297;
    *(uint8_t*)0x7fff001fee79 = t298;
    *(uint64_t*)0x7fff001fee78 = v5309;

    // 0x1810cbb29: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5434;

    // 0x1810cbb47: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t299;
    *(uint8_t*)0x7fff001fedf6 = t300;
    *(uint8_t*)0x7fff001fedf5 = t301;
    *(uint8_t*)0x7fff001fedf4 = t302;
    *(uint8_t*)0x7fff001fedf3 = t303;
    *(uint8_t*)0x7fff001fedf2 = t304;
    *(uint8_t*)0x7fff001fedf1 = t305;
    *(uint64_t*)0x7fff001fedf0 = v5463;

    // 0x1810cbb64: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5492;

    // 0x1810cbb6f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5509;

    // 0x1810cbbd7: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t306;
    *(uint8_t*)0x7fff001feebe = t307;
    *(uint8_t*)0x7fff001feebd = t308;
    *(uint8_t*)0x7fff001feebc = t309;
    *(uint8_t*)0x7fff001feebb = t310;
    *(uint8_t*)0x7fff001feeba = t311;
    *(uint8_t*)0x7fff001feeb9 = t312;
    *(uint64_t*)0x7fff001feeb8 = v5608;

    // 0x1810cbbf3: mov qword ptr [rsi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t313;
    *(uint8_t*)0x7fff001feec6 = t314;
    *(uint8_t*)0x7fff001feec5 = t315;
    *(uint8_t*)0x7fff001feec4 = t316;
    *(uint8_t*)0x7fff001feec3 = t317;
    *(uint8_t*)0x7fff001feec2 = t318;
    *(uint8_t*)0x7fff001feec1 = t319;
    *(uint64_t*)0x7fff001feec0 = v5643;

    // 0x1810cbc23: mov qword ptr [rsi + 0x88], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5716;

    // 0x1810cbc65: mov qword ptr [rsi + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t320;
    *(uint8_t*)0x7fff001feee6 = t321;
    *(uint8_t*)0x7fff001feee5 = t322;
    *(uint8_t*)0x7fff001feee4 = t323;
    *(uint8_t*)0x7fff001feee3 = t324;
    *(uint8_t*)0x7fff001feee2 = t325;
    *(uint8_t*)0x7fff001feee1 = t326;
    *(uint64_t*)0x7fff001feee0 = v5788;

    // 0x1810cbc80: mov qword ptr [rsi + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t327;
    *(uint8_t*)0x7fff001fef66 = t328;
    *(uint8_t*)0x7fff001fef65 = t329;
    *(uint8_t*)0x7fff001fef64 = t330;
    *(uint8_t*)0x7fff001fef63 = t331;
    *(uint8_t*)0x7fff001fef62 = t332;
    *(uint8_t*)0x7fff001fef61 = t333;
    *(uint64_t*)0x7fff001fef60 = v5817;

    // 0x1810cbcb0: mov qword ptr [rsi + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t334;
    *(uint8_t*)0x7fff001fefbe = t335;
    *(uint8_t*)0x7fff001fefbd = t336;
    *(uint8_t*)0x7fff001fefbc = t337;
    *(uint8_t*)0x7fff001fefbb = t338;
    *(uint8_t*)0x7fff001fefba = t339;
    *(uint8_t*)0x7fff001fefb9 = t340;
    *(uint64_t*)0x7fff001fefb8 = v5892;

    // 0x1810cbcdc: mov qword ptr [rdx + 0x190], rbx
    *(uint64_t*)0x7fff001fefd0 = v5963;

    // 0x1810cbd55: mov qword ptr [r9 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6106;

    // 0x1810cbd85: mov qword ptr [r9 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6151;

    // 0x1810cbd99: mov qword ptr [r9 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v6172;

    // 0x180b1668e: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
    *(uint64_t*)0x7fff001fee30 = v6309;

    // 0x180b1669c: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v6299;

    // 0x180b166a7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x7b;
    *(uint8_t*)0x7fff001fed86 = 0x3;
    *(uint8_t*)0x7fff001fed85 = 0xa2;
    *(uint8_t*)0x7fff001fed84 = 0xbd;
    *(uint8_t*)0x7fff001fed83 = 0x3;
    *(uint8_t*)0x7fff001fed82 = 0xab;
    *(uint8_t*)0x7fff001fed81 = 0xea;
    *(uint64_t*)0x7fff001fed80 = v6349;

    // 0x180b166b3: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t348;
    *(uint8_t*)0x7fff001fecde = t349;
    *(uint8_t*)0x7fff001fecdd = t350;
    *(uint8_t*)0x7fff001fecdc = t351;
    *(uint8_t*)0x7fff001fecdb = t352;
    *(uint8_t*)0x7fff001fecda = t353;
    *(uint8_t*)0x7fff001fecd9 = t354;
    *(uint64_t*)0x7fff001fecd8 = v6362;

    // 0x180b166bf: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v6375;

    // 0x180b166ce: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t355;
    *(uint8_t*)0x7fff001fecb6 = t356;
    *(uint8_t*)0x7fff001fecb5 = t357;
    *(uint8_t*)0x7fff001fecb4 = t358;
    *(uint8_t*)0x7fff001fecb3 = t359;
    *(uint8_t*)0x7fff001fecb2 = t360;
    *(uint8_t*)0x7fff001fecb1 = t361;
    *(uint64_t*)0x7fff001fecb0 = v6388;

    // 0x180b166dd: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x5f;
    *(uint8_t*)0x7fff001fedfe = 0xbf;
    *(uint8_t*)0x7fff001fedfd = 0x9f;
    *(uint8_t*)0x7fff001fedfc = 0xa1;
    *(uint8_t*)0x7fff001fedfb = 0x78;
    *(uint8_t*)0x7fff001fedfa = 0xeb;
    *(uint8_t*)0x7fff001fedf9 = 0x7d;
    *(uint64_t*)0x7fff001fedf8 = v6401;

    // 0x180b166f8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd79a08e9c07f12b1;

    // 0x180b166fb: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x180b1670b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd79a08e9c07f12b2;

    // 0x180b16712: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6454;

    // 0x180b16740: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t362;
    *(uint8_t*)0x7fff001fee0e = t363;
    *(uint8_t*)0x7fff001fee0d = t364;
    *(uint8_t*)0x7fff001fee0c = t365;
    *(uint8_t*)0x7fff001fee0b = t366;
    *(uint8_t*)0x7fff001fee0a = t367;
    *(uint8_t*)0x7fff001fee09 = t368;
    *(uint64_t*)0x7fff001fee08 = v6497;

    // 0x180b1675a: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t369;
    *(uint8_t*)0x7fff001fecee = t370;
    *(uint8_t*)0x7fff001feced = t371;
    *(uint8_t*)0x7fff001fecec = t372;
    *(uint8_t*)0x7fff001feceb = t373;
    *(uint8_t*)0x7fff001fecea = t374;
    *(uint8_t*)0x7fff001fece9 = t375;
    *(uint64_t*)0x7fff001fece8 = v6524;

    // 0x180b16768: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t376;
    *(uint8_t*)0x7fff001fecbe = t377;
    *(uint8_t*)0x7fff001fecbd = t378;
    *(uint8_t*)0x7fff001fecbc = t379;
    *(uint8_t*)0x7fff001fecbb = t380;
    *(uint8_t*)0x7fff001fecba = t381;
    *(uint8_t*)0x7fff001fecb9 = t382;
    *(uint64_t*)0x7fff001fecb8 = v6537;

    // 0x180b16776: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6550;

    // 0x180b1677a: mov eax, dword ptr [rdi + 0x178]
    *(bytes<0>*)<sym> = t383;

    // 0x180b16780: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t384;
    *(uint8_t*)0x7fff001fecf6 = t385;
    *(uint8_t*)0x7fff001fecf5 = t386;
    *(uint8_t*)0x7fff001fecf4 = t387;
    *(uint8_t*)0x7fff001fecf3 = t338;
    *(uint8_t*)0x7fff001fecf2 = t339;
    *(uint8_t*)0x7fff001fecf1 = t340;
    *(uint64_t*)0x7fff001fecf0 = v6564;

    // 0x180b1678e: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6577;

    // 0x180b1679c: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6590;

    // 0x180b167aa: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6603;

    // 0x180b16839: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x70;
    *(uint8_t*)0x7fff001fed1e = 0x26;
    *(uint8_t*)0x7fff001fed1d = 0x61;
    *(uint8_t*)0x7fff001fed1c = 0xbd;
    *(uint8_t*)0x7fff001fed1b = 0xeb;
    *(uint8_t*)0x7fff001fed1a = 0xeb;
    *(uint8_t*)0x7fff001fed19 = 0x14;
    *(uint64_t*)0x7fff001fed18 = v6732;

    // 0x180b16843: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t388;
    *(uint8_t*)0x7fff001fed16 = t389;
    *(uint8_t*)0x7fff001fed15 = t390;
    *(uint8_t*)0x7fff001fed14 = t391;
    *(uint8_t*)0x7fff001fed13 = t392;
    *(uint8_t*)0x7fff001fed12 = t393;
    *(uint8_t*)0x7fff001fed11 = t394;
    *(uint64_t*)0x7fff001fed10 = v6751;

    // 0x180b1684d: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t395;
    *(uint8_t*)0x7fff001fed0e = t396;
    *(uint8_t*)0x7fff001fed0d = t397;
    *(uint8_t*)0x7fff001fed0c = t398;
    *(uint8_t*)0x7fff001fed0b = t399;
    *(uint8_t*)0x7fff001fed0a = t400;
    *(uint8_t*)0x7fff001fed09 = t401;
    *(uint64_t*)0x7fff001fed08 = v6770;

    // 0x180b16857: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t402;
    *(uint8_t*)0x7fff001fece6 = t403;
    *(uint8_t*)0x7fff001fece5 = t404;
    *(uint8_t*)0x7fff001fece4 = t405;
    *(uint8_t*)0x7fff001fece3 = t406;
    *(uint8_t*)0x7fff001fece2 = t407;
    *(uint8_t*)0x7fff001fece1 = t408;
    *(uint64_t*)0x7fff001fece0 = v6788;

    // 0x180b16861: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x70;
    *(uint8_t*)0x7fff001fecd6 = 0x26;
    *(uint8_t*)0x7fff001fecd5 = 0xc1;
    *(uint8_t*)0x7fff001fecd4 = 0xbd;
    *(uint8_t*)0x7fff001fecd3 = 0xeb;
    *(uint8_t*)0x7fff001fecd2 = 0xeb;
    *(uint8_t*)0x7fff001fecd1 = 0x18;
    *(uint64_t*)0x7fff001fecd0 = v6807;

    // 0x180b16879: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x70;
    *(uint8_t*)0x7fff001fed26 = 0x26;
    *(uint8_t*)0x7fff001fed25 = 0xe1;
    *(uint8_t*)0x7fff001fed24 = 0xbc;
    *(uint8_t*)0x7fff001fed23 = 0xec;
    *(uint8_t*)0x7fff001fed22 = 0xb;
    *(uint8_t*)0x7fff001fed21 = 0x5;
    *(uint64_t*)0x7fff001fed20 = v6830;

    // 0x180b16890: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v6858;

    // 0x180b168b9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6912;

    // 0x180b16903: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6999;

    // 0x180b16922: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6626;

    // 0x180b16957: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x35c09b03d3490751;

    // 0x180b1695d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7116;

    // 0x180b169a3: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x3a;
    *(uint8_t*)0x7fff001fecfe = 0x56;
    *(uint8_t*)0x7fff001fecfd = 0xb9;
    *(uint8_t*)0x7fff001fecfc = 0x97;
    *(uint8_t*)0x7fff001fecfb = 0x67;
    *(uint8_t*)0x7fff001fecfa = 0xeb;
    *(uint8_t*)0x7fff001fecf9 = 0x60;
    *(uint64_t*)0x7fff001fecf8 = v7186;

    // 0x180b169b9: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7213;

    // 0x180b169c4: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7232;

    // 0x180b169d9: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x180b16a29: mov qword ptr [rcx + rdi], r8
    *(uint64_t*)0x7fff001fec70 = v7322;

    // 0x180b16a68: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7432;

    // 0x180b16a8d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7477;

    // 0x180b16a9e: cmp r13, r8
    *(bytes<0>*)<sym> = 0xa724af5eb2db15dc;

    // 0x180b16aa5: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7513;

    // 0x180b16af0: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7457;

    // 0x180b16afa: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v7613;

    // 0x180b16ba7: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7820;

    // 0x180b16bbf: cmp rdi, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x180b16bc6: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = t410;
    *(uint8_t*)0x7fff001fee2b = t410;

    // 0x180b16c05: cmp r10, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x180b16c0c: mov ebx, edi
    *(bytes<0>*)<sym> = t412;

    // 0x180b16c0e: mov dword ptr [rbp - 0x5c], edi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t413;
    *(uint32_t*)0x7fff001fedd4 = t412;

    // 0x180b16c4f: cmp r10, rcx
    *(bytes<0>*)<sym> = t414;

    // 0x180b16c56: mov r11d, edi
    *(bytes<0>*)<sym> = t415;

    // 0x180b16c59: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = t415;

    // 0x180b16c9b: movzx eax, bl
    *(bytes<0>*)<sym> = t416;
    *(bytes<0>*)<sym> = t417;

    // 0x180b16c9e: and eax, r11d
    *(bytes<0>*)<sym> = t418;

    // 0x180b16ca1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t419;
    *(uint8_t*)0x7fff001fedae = t420;
    *(uint8_t*)0x7fff001fedad = t421;
    *(uint8_t*)0x7fff001fedac = t422;
    *(uint8_t*)0x7fff001fedab = t423;
    *(uint8_t*)0x7fff001fedaa = t424;
    *(uint8_t*)0x7fff001feda9 = t425;
    *(uint64_t*)0x7fff001feda8 = v8124;

    // 0x180b16d16: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8264;

    // 0x180b16d27: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
    *(uint64_t*)0x7fff001fee20 = v8284;

    // 0x180b16d3e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xdb8487b0482dda6a;

    // 0x180b16d44: mov dword ptr [rbp - 0x54], ebx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x180b16d47: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180b16d87: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3b7a5210a292d58e;

    // 0x180b16d8a: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180b16d92: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180b16dd8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3ce4c8c9d81f8c30;

    // 0x180b16de0: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180b16de3: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180b16e1e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xef;
    *(uint8_t*)0x7fff001fed45 = 0xbc;
    *(uint8_t*)0x7fff001fed44 = 0xfa;
    *(uint8_t*)0x7fff001fed43 = 0xd6;
    *(uint8_t*)0x7fff001fed42 = 0x36;
    *(uint8_t*)0x7fff001fed41 = 0xe3;
    *(uint64_t*)0x7fff001fed40 = v8585;

    // 0x180b16e2e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v8303;

    // 0x180b16e9f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8748;

    // 0x180b16eb5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8781;

    // 0x180b16ec6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8804;

    // 0x180b16ed1: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8817;

    // 0x180b16ee4: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2e980e34449a81b2;

    // 0x180b16eec: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x180b16f2a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x35d9d120d2548c68;

    // 0x180b16f33: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8944;

    // 0x180b16f7d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe2af2f7067ed11ac;

    // 0x180b16f85: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180b16fb7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x2e;
    *(uint8_t*)0x7fff001fed56 = 0x2a;
    *(uint8_t*)0x7fff001fed55 = 0xbe;
    *(uint8_t*)0x7fff001fed54 = 0x5c;
    *(uint8_t*)0x7fff001fed53 = 0x3b;
    *(uint8_t*)0x7fff001fed52 = 0xe1;
    *(uint8_t*)0x7fff001fed51 = 0xa5;
    *(uint64_t*)0x7fff001fed50 = v9112;

    // 0x180b1703e: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9278;

    // 0x180b17054: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1705b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9324;

    // 0x180b1709d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b170a3: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x180b170b6: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9216;

    // 0x180b170e7: mov qword ptr [r10 + r9], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9474;

    // 0x180b1710b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b17113: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x180b171a4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9730;

    // 0x180b171f6: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
    *(uint64_t*)0x7fff001fee20 = v9823;

    // 0x180b17201: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t433;
    *(uint8_t*)0x7fff001fee46 = t434;
    *(uint8_t*)0x7fff001fee45 = t435;
    *(uint8_t*)0x7fff001fee44 = t436;
    *(uint8_t*)0x7fff001fee43 = t437;
    *(uint8_t*)0x7fff001fee42 = t438;
    *(uint8_t*)0x7fff001fee41 = t439;
    *(uint64_t*)0x7fff001fee40 = v9823;

    // 0x180b17205: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t440;
    *(uint8_t*)0x7fff001fee7e = t441;
    *(uint8_t*)0x7fff001fee7d = t442;
    *(uint8_t*)0x7fff001fee7c = t443;
    *(uint8_t*)0x7fff001fee7b = t444;
    *(uint8_t*)0x7fff001fee7a = t445;
    *(uint8_t*)0x7fff001fee79 = t446;
    *(uint64_t*)0x7fff001fee78 = v9817;

    // 0x180b17225: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t447;
    *(uint8_t*)0x7fff001fee0e = t448;
    *(uint8_t*)0x7fff001fee0d = t449;
    *(uint8_t*)0x7fff001fee0c = t450;
    *(uint8_t*)0x7fff001fee0b = t451;
    *(uint8_t*)0x7fff001fee0a = t452;
    *(uint8_t*)0x7fff001fee09 = t453;
    *(uint64_t*)0x7fff001fee08 = v9887;

    // 0x180b17272: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t454;
    *(uint8_t*)0x7fff001feebe = t455;
    *(uint8_t*)0x7fff001feebd = t456;
    *(uint8_t*)0x7fff001feebc = t457;
    *(uint8_t*)0x7fff001feebb = t458;
    *(uint8_t*)0x7fff001feeba = t459;
    *(uint8_t*)0x7fff001feeb9 = t460;
    *(uint64_t*)0x7fff001feeb8 = v9994;

    // 0x180b172e8: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t461;
    *(uint8_t*)0x7fff001feec6 = t462;
    *(uint8_t*)0x7fff001feec5 = t463;
    *(uint8_t*)0x7fff001feec4 = t464;
    *(uint8_t*)0x7fff001feec3 = t465;
    *(uint8_t*)0x7fff001feec2 = t466;
    *(uint8_t*)0x7fff001feec1 = t467;
    *(uint64_t*)0x7fff001feec0 = v10126;

    // 0x180b17301: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t468;
    *(uint8_t*)0x7fff001feefe = t469;
    *(uint8_t*)0x7fff001feefd = t470;
    *(uint8_t*)0x7fff001feefc = t471;
    *(uint8_t*)0x7fff001feefb = t472;
    *(uint8_t*)0x7fff001feefa = t473;
    *(uint8_t*)0x7fff001feef9 = t474;
    *(uint64_t*)0x7fff001feef8 = v10165;

    // 0x180b1731a: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t475;
    *(uint8_t*)0x7fff001fef0e = t476;
    *(uint8_t*)0x7fff001fef0d = t477;
    *(uint8_t*)0x7fff001fef0c = t478;
    *(uint8_t*)0x7fff001fef0b = t479;
    *(uint8_t*)0x7fff001fef0a = t480;
    *(uint8_t*)0x7fff001fef09 = t481;
    *(uint64_t*)0x7fff001fef08 = v10198;

    // 0x180b17333: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t482;
    *(uint8_t*)0x7fff001fef3e = t483;
    *(uint8_t*)0x7fff001fef3d = t484;
    *(uint8_t*)0x7fff001fef3c = t485;
    *(uint8_t*)0x7fff001fef3b = t486;
    *(uint8_t*)0x7fff001fef3a = t487;
    *(uint8_t*)0x7fff001fef39 = t488;
    *(uint64_t*)0x7fff001fef38 = v10231;

    // 0x180b17345: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t489;
    *(uint8_t*)0x7fff001fef66 = t490;
    *(uint8_t*)0x7fff001fef65 = t491;
    *(uint8_t*)0x7fff001fef64 = t492;
    *(uint8_t*)0x7fff001fef63 = t493;
    *(uint8_t*)0x7fff001fef62 = t494;
    *(uint8_t*)0x7fff001fef61 = t495;
    *(uint64_t*)0x7fff001fef60 = v10262;

    // 0x180b1738a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10351;

    // 0x180b173c4: mov eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t415;

    // 0x180b173ca: movzx eax, al
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x180b173cd: mov r9d, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t412;

    // 0x180b173d1: and r9d, eax
    *(bytes<0>*)<sym> = t498;

    // 0x180b17458: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10600;

    // 0x180b17460: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v10608;

    // 0x180b17479: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v10652;

    // 0x180b174ef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10777;

    // 0x1803c40db: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x1803c40e0;

    // 0x1803c40e8: call 0x180014908
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1803c40ed;

    // 0x180014908: push r14
    *(uint8_t*)0x7fff001feff7 = t499;
    *(uint8_t*)0x7fff001feff6 = t500;
    *(uint8_t*)0x7fff001feff5 = t501;
    *(uint8_t*)0x7fff001feff4 = t502;
    *(uint8_t*)0x7fff001feff3 = t503;
    *(uint8_t*)0x7fff001feff2 = t504;
    *(uint8_t*)0x7fff001feff1 = t505;
    *(uint64_t*)0x7fff001feff0 = v10982;

    // 0x18001490a: push rsi
    *(uint8_t*)0x7fff001fefef = t506;
    *(uint8_t*)0x7fff001fefee = t507;
    *(uint8_t*)0x7fff001fefed = t508;
    *(uint8_t*)0x7fff001fefec = t509;
    *(uint8_t*)0x7fff001fefeb = t510;
    *(uint8_t*)0x7fff001fefea = t511;
    *(uint8_t*)0x7fff001fefe9 = t512;
    *(uint64_t*)0x7fff001fefe8 = v10998;

    // 0x18001490b: push rdi
    *(uint8_t*)0x7fff001fefe7 = t513;
    *(uint8_t*)0x7fff001fefe6 = t514;
    *(uint8_t*)0x7fff001fefe5 = t515;
    *(uint8_t*)0x7fff001fefe4 = t516;
    *(uint8_t*)0x7fff001fefe3 = t517;
    *(uint8_t*)0x7fff001fefe2 = t518;
    *(uint8_t*)0x7fff001fefe1 = t519;
    *(uint64_t*)0x7fff001fefe0 = v10956;

    // 0x18001490c: push rbx
    *(uint8_t*)0x7fff001fefdf = t520;
    *(uint8_t*)0x7fff001fefde = t521;
    *(uint8_t*)0x7fff001fefdd = t522;
    *(uint8_t*)0x7fff001fefdc = t523;
    *(uint8_t*)0x7fff001fefdb = t524;
    *(uint8_t*)0x7fff001fefda = t525;
    *(uint8_t*)0x7fff001fefd9 = t526;
    *(uint64_t*)0x7fff001fefd8 = v10990;

    // 0x18001497e: call r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x49;
    *(uint64_t*)0x7fff001fefa8 = 0x180014981;

    // 0xc529e6f2868de134: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t527;
    *(uint8_t*)0xb41c880b0f0613ec = t527;

    // 0xc529e6f2868de136: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t528;
    *(uint8_t*)0xb41c880b0f0613ec = t528;

    // 0xc529e6f2868de138: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t529;
    *(uint8_t*)0xb41c880b0f0613ec = t529;

    // 0xc529e6f2868de13a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t530;
    *(uint8_t*)0xb41c880b0f0613ec = t530;

    // 0xc529e6f2868de13c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t531;
    *(uint8_t*)0xb41c880b0f0613ec = t531;

    // 0xc529e6f2868de13e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t532;
    *(uint8_t*)0xb41c880b0f0613ec = t532;

    // 0xc529e6f2868de140: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t533;
    *(uint8_t*)0xb41c880b0f0613ec = t533;

    // 0xc529e6f2868de142: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t534;
    *(uint8_t*)0xb41c880b0f0613ec = t534;

    // 0xc529e6f2868de144: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t535;
    *(uint8_t*)0xb41c880b0f0613ec = t535;

    // 0xc529e6f2868de146: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t536;
    *(uint8_t*)0xb41c880b0f0613ec = t536;

    // 0xc529e6f2868de148: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t537;
    *(uint8_t*)0xb41c880b0f0613ec = t537;

    // 0xc529e6f2868de14a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t538;
    *(uint8_t*)0xb41c880b0f0613ec = t538;

    // 0xc529e6f2868de14c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t539;
    *(uint8_t*)0xb41c880b0f0613ec = t539;

    // 0xc529e6f2868de14e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t540;
    *(uint8_t*)0xb41c880b0f0613ec = t540;

    // 0xc529e6f2868de150: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t541;
    *(uint8_t*)0xb41c880b0f0613ec = t541;

    // 0xc529e6f2868de152: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t542;
    *(uint8_t*)0xb41c880b0f0613ec = t542;

    // 0xc529e6f2868de154: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t543;
    *(uint8_t*)0xb41c880b0f0613ec = t543;

    // 0xc529e6f2868de156: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t544;
    *(uint8_t*)0xb41c880b0f0613ec = t544;

    // 0xc529e6f2868de158: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t545;
    *(uint8_t*)0xb41c880b0f0613ec = t545;

    // 0xc529e6f2868de15a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t546;
    *(uint8_t*)0xb41c880b0f0613ec = t546;

    // 0xc529e6f2868de15c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t547;
    *(uint8_t*)0xb41c880b0f0613ec = t547;

    // 0xc529e6f2868de15e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t548;
    *(uint8_t*)0xb41c880b0f0613ec = t548;

    // 0xc529e6f2868de160: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t549;
    *(uint8_t*)0xb41c880b0f0613ec = t549;

    // 0xc529e6f2868de162: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t550;
    *(uint8_t*)0xb41c880b0f0613ec = t550;

    // 0xc529e6f2868de164: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t551;
    *(uint8_t*)0xb41c880b0f0613ec = t551;

    // 0xc529e6f2868de166: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t552;
    *(uint8_t*)0xb41c880b0f0613ec = t552;

    // 0xc529e6f2868de168: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t553;
    *(uint8_t*)0xb41c880b0f0613ec = t553;

    // 0xc529e6f2868de16a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t554;
    *(uint8_t*)0xb41c880b0f0613ec = t554;

    // 0xc529e6f2868de16c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t555;
    *(uint8_t*)0xb41c880b0f0613ec = t555;

    // 0xc529e6f2868de16e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t556;
    *(uint8_t*)0xb41c880b0f0613ec = t556;

    // 0xc529e6f2868de170: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t557;
    *(uint8_t*)0xb41c880b0f0613ec = t557;

    // 0xc529e6f2868de172: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t558;
    *(uint8_t*)0xb41c880b0f0613ec = t558;

    // 0xc529e6f2868de174: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t559;
    *(uint8_t*)0xb41c880b0f0613ec = t559;

    // 0xc529e6f2868de176: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t560;
    *(uint8_t*)0xb41c880b0f0613ec = t560;

    // 0xc529e6f2868de178: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t561;
    *(uint8_t*)0xb41c880b0f0613ec = t561;

    // 0xc529e6f2868de17a: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t562;
    *(uint8_t*)0xb41c880b0f0613ec = t562;

    // 0xc529e6f2868de17c: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t563;
    *(uint8_t*)0xb41c880b0f0613ec = t563;

    // 0xc529e6f2868de17e: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t564;
    *(uint8_t*)0xb41c880b0f0613ec = t564;

    // 0xc529e6f2868de180: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t565;
    *(uint8_t*)0xb41c880b0f0613ec = t565;

    // 0xc529e6f2868de182: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t566;
    *(uint8_t*)0xb41c880b0f0613ec = t566;

    // 0xc529e6f2868de184: add byte ptr [rax], al
    *(uint8_t*)0xb41c880b0f0613ec = t567;
    *(uint8_t*)0xb41c880b0f0613ec = t567;
```
