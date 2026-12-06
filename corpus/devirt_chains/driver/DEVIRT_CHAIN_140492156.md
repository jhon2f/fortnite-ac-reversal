# Devirtualized pseudocode — chain driver_140492156

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140492156` |
| seed | `0xd89a756c4774d96e` |
| insns_emulated | `3960` |
| expected_insns | `1039` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048e0f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1039 |
| raw mem_writes | 6844 |
| stmts after lifting | 2361 |
| constant-only writes before fold | 1298 |
| constant-only writes after fold  | 1298 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 778 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048e11
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3897)
    t2 = zext<?>(v3931)
    t3 = zext<?>(v3950)
    t4 = zext<?>(v3965)
    t5 = (v4743 ^ v4741)
    t6 = (v4745 * v4741)
    t7 = (v4756 >> 0x3c)
    t8 = (v4765 >> 0x20)
    t9 = (v4767 >> (zext<64>(extract<7:0>(v4758)) & 0x3f))
   t10 = (v4774 ^ v4752)
   t11 = (v4814 * v4741)
   t12 = (v4827 ^ v4825)
   t13 = (v4829 * v4825)
   t14 = (v4840 >> 0x3c)
   t15 = (v4849 >> 0x20)
   t16 = (v4851 >> (zext<64>(extract<7:0>(v4842)) & 0x3f))
   t17 = (v4858 ^ v4836)
   t18 = (v4865 * v4825)
   t19 = (v4821 ^ v4872)
   t20 = (v4885 ^ v4883)
   t21 = (v4887 * v4883)
   t22 = (v4898 >> 0x3c)
   t23 = (v4907 >> 0x20)
   t24 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t25 = (v4923 ^ v4876)
   t26 = (v4916 ^ v4894)
   t27 = (v4932 * v4883)
   t28 = (v4939 ^ v4872)
   t29 = (v4950 ^ v4943)
   t30 = (v4952 | v4925)
   t31 = (v4968 ^ v4966)
   t32 = (v4983 * v4966)
   t33 = (v4994 >> 0x3c)
   t34 = (v5003 >> 0x20)
   t35 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
   t36 = (v5012 ^ v4990)
   t37 = (v5019 * v4966)
   t38 = (v5026 ^ v4872)
   t39 = (v5037 ^ v5030)
   t40 = (v5039 | v4959)
   t41 = concat(0x0, ((v5095 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v5101)
   t43 = (v5124 ^ v5122)
   t44 = (v5126 * v5122)
   t45 = (v5137 >> 0x3c)
   t46 = (v5146 >> 0x20)
   t47 = (v5148 >> (zext<64>(extract<7:0>(v5139)) & 0x3f))
   t48 = (v5155 ^ v5133)
   t49 = (v5162 * v5122)
   t50 = (v5169 ^ v4872)
   t51 = (v5199 - v5191)
   t52 = (v5209 + v5201)
   t53 = (v5211 * v5109)
   t54 = (v5219 + v5191)
   t55 = (v5346 - v5263)
   t56 = (v5673 - v5263)
   t57 = (v5675 - v5373)
   t58 = (v5744 + v5696)
   t59 = (v5831 + v5263)
   t60 = (v5841 - v5833)
   t61 = (v6133 - v5263)
   t62 = (v6140 - v5373)
   t63 = (v6156 - v5864)
   t64 = (v6172 + v6164)
   t65 = (v5833 + v4563)
   t66 = (v6182 + v5864)
   t67 = (v6190 + v6202)
   t68 = zext<?>(v6233)
   t69 = zext<?>(v6236)
   t70 = zext<?>(v6244)
   t71 = zext<?>(v6255)
   t72 = zext<?>(v6260)
   t73 = zext<?>(v6268)
   t74 = zext<?>(v6277)
   t75 = zext<?>(v6286)
   t76 = zext<?>(v6295)
   t77 = (v6303 >> 0x16)
   t78 = (v6312 >> 0x15)
   t79 = zext<?>(v6321)
   t80 = concat(0x0, ((v6338 == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, (((~(v6355) & ~(v6359)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v6363)
   t83 = zext<?>(v6374)
   t84 = zext<?>(v6379)
   t85 = zext<?>(v6387)
   t86 = zext<?>(v6396)
   t87 = zext<?>(v6405)
   t88 = (v6397 << 0x16)
   t89 = (v6296 | v6413)
   t90 = (v6427 >> 0x2c)
   t91 = (v6231 >> 0x2b)
   t92 = zext<?>(v6443)
   t93 = concat(0x0, ((v6463 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v6467)
   t95 = concat(0x0, ((v6484 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6492)
   t97 = zext<?>(v6500)
   t98 = zext<?>(v6509)
   t99 = concat(0x0, ((v6530 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v6534)
  t101 = concat(0x0, (((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6576)
  t103 = zext<?>(v6584)
  t104 = zext<?>(v6592)
  t105 = zext<?>(v6601)
  t106 = (v6610 & v6420)
  t107 = zext<?>(v6619)
  t108 = (v6620 << 0x2c)
  t109 = (v6612 | v6628)
  t110 = (v6642 - v6635)
  t111 = -(v6635)
  t112 = (v6697 + v6703)
  t113 = (v6689 - v6703)
  t114 = (v6681 - v6703)
  t115 = (v6731 * v6733)
  t116 = (v6707 + v6735)
  t117 = (v6723 - v6735)
  t118 = (v6715 - v6735)
  t119 = (v6804 * v6733)
  t120 = (v6794 - v6812)
  t121 = (v6835 + v6827)
  t122 = (v6827 - v6847)
  t123 = (v6870 + v6862)
  t124 = (v6905 + v6897)
  t125 = (v6897 - v6917)
  t126 = (v6940 + v6932)
  t127 = (v6739 + v6976)
  t128 = (v6988 - v6976)
  t129 = (v6747 - v6976)
  t130 = (v7026 + v7010)
  t131 = (v7075 - v7068)
  t132 = (v7085 + v7077)
  t133 = (v7087 - v7162)
  t134 = (v7172 * v6733)
  t135 = (v7203 - v7174)
  t136 = (v7219 + v7211)
  t137 = (v7164 - v7174)
  t138 = (v7266 - v7262)
  t139 = (v7254 - v7174)
  t140 = (v7288 - v7262)
  t141 = (v7312 + v7304)
  t142 = (v7322 + v7174)
  t143 = (v7330 + v7262)
  t144 = (v7354 + v7346)
  t145 = (v7356 + v7364)
  t146 = (v7396 - v7389)
  t147 = (v7406 + v7398)
  t148 = concat(extract<63:8>(v7174), 0x0)
  t149 = concat(extract<63:8>(v7174), 0x64)
  t150 = (v7472 * v7408)
  t151 = (v7389 + v7479)
  t152 = (v7418 - v7483)
  t153 = (v7499 + v7491)
  t154 = (v7408 - v7509)
  t155 = (v7513 - v7479)
  t156 = (v7427 - v7483)
  t157 = (v7533 - v7509)
  t158 = (v7557 + v7549)
  t159 = (v7509 + v7483)
  t160 = (v7583 + v7575)
  t161 = (v7585 + v7593)
  t162 = (v7740 | v7470)
  t163 = (v7763 | v6967)
  t164 = (v7777 - v7779)
  t165 = (v7781 * v7770)
  t166 = (v7789 + v7779)
  t167 = (v7812 - v7436)
  t168 = (v7822 + v7814)
  t169 = (v7824 - v7870)
  t170 = (v7886 * v7470)
  t171 = (v7900 - v7888)
  t172 = (v7916 + v7908)
  t173 = (v7878 - v7888)
  t174 = (v7930 - v7926)
  t175 = (v7960 - v7888)
  t176 = (v7968 - v7926)
  t177 = (v7994 + v7992)
  t178 = (v8008 + v7888)
  t179 = (v8016 + v7926)
  t180 = (v8040 + v8032)
  t181 = (v8042 + v8004)
  t182 = (v8071 - v8069)
  t183 = (v8081 + v8073)
  t184 = (v8069 + v4563)
  t185 = (v8105 + v8103)
  t186 = (v8134 + v6812)
  t187 = (v8142 + v6847)
  t188 = (v8158 + v6917)
  t189 = (v8182 + v8174)
  t190 = (v8184 + v6212)
  t191 = (v8435 * v8433)
  t192 = (v8441 >> 0x20)
  t193 = (v8450 >> 0x3c)
  t194 = (v8443 >> (zext<64>(extract<7:0>(v8452)) & 0x3f))
  t195 = (v8459 ^ v8437)
  t196 = (v8466 * v8433)
  t197 = (v8473 ^ v8427)
  t198 = (v8484 * v8477)
  t199 = (v8490 ^ v8486)
  t200 = (v8492 * v8425)
  t201 = (v8503 * v8477)
  t202 = -(v8505)
  t203 = (v8521 * v8477)
  t204 = -(v8523)
  t205 = (v8539 * v8477)
  t206 = (v8545 ^ v8427)
  t207 = (v8547 ^ v8541)
  t208 = (v8429 * v8477)
  t209 = (v8581 - v8577)
  t210 = extract<63:56>(v2048)
  t211 = extract<55:48>(v2048)
  t212 = extract<47:40>(v2048)
  t213 = extract<39:32>(v2048)
  t214 = extract<31:24>(v2048)
  t215 = extract<23:16>(v2048)
  t216 = extract<15:8>(v2048)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2054)
  t225 = extract<55:48>(v2054)
  t226 = extract<47:40>(v2054)
  t227 = extract<39:32>(v2054)
  t228 = extract<31:24>(v2054)
  t229 = extract<23:16>(v2054)
  t230 = extract<15:8>(v2054)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2051)
  t246 = extract<55:48>(v2051)
  t247 = extract<47:40>(v2051)
  t248 = extract<39:32>(v2051)
  t249 = extract<31:24>(v2051)
  t250 = extract<23:16>(v2051)
  t251 = extract<15:8>(v2051)
  t252 = extract<63:56>(v2053)
  t253 = extract<55:48>(v2053)
  t254 = extract<47:40>(v2053)
  t255 = extract<39:32>(v2053)
  t256 = extract<31:24>(v2053)
  t257 = extract<23:16>(v2053)
  t258 = extract<15:8>(v2053)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2057)
  t267 = extract<55:48>(v2057)
  t268 = extract<47:40>(v2057)
  t269 = extract<39:32>(v2057)
  t270 = extract<31:24>(v2057)
  t271 = extract<23:16>(v2057)
  t272 = extract<15:8>(v2057)
  t273 = extract<63:56>(v2403)
  t274 = extract<55:48>(v2403)
  t275 = extract<47:40>(v2403)
  t276 = extract<39:32>(v2403)
  t277 = extract<31:24>(v2403)
  t278 = extract<23:16>(v2403)
  t279 = extract<15:8>(v2403)
  t280 = extract<63:56>(v2059)
  t281 = extract<55:48>(v2059)
  t282 = extract<47:40>(v2059)
  t283 = extract<39:32>(v2059)
  t284 = extract<31:24>(v2059)
  t285 = extract<23:16>(v2059)
  t286 = extract<15:8>(v2059)
  t287 = extract<63:56>(v2049)
  t288 = extract<55:48>(v2049)
  t289 = extract<47:40>(v2049)
  t290 = extract<39:32>(v2049)
  t291 = extract<31:24>(v2049)
  t292 = extract<23:16>(v2049)
  t293 = extract<15:8>(v2049)
  t294 = extract<31:0>(v2059)
  t295 = (0xf78bedbe - v3897)
  t296 = (v3931 + 0x87d3a02)
  t297 = (v3950 + v3897)
  t298 = extract<31:24>(v3965)
  t299 = extract<23:16>(v3965)
  t300 = extract<15:8>(v3965)
  t301 = extract<63:56>(v4576)
  t302 = extract<55:48>(v4576)
  t303 = extract<47:40>(v4576)
  t304 = extract<39:32>(v4576)
  t305 = extract<31:24>(v4576)
  t306 = extract<23:16>(v4576)
  t307 = extract<15:8>(v4576)
  t308 = extract<63:56>(v4589)
  t309 = extract<55:48>(v4589)
  t310 = extract<47:40>(v4589)
  t311 = extract<39:32>(v4589)
  t312 = extract<31:24>(v4589)
  t313 = extract<23:16>(v4589)
  t314 = extract<15:8>(v4589)
  t315 = extract<63:56>(v4604)
  t316 = extract<55:48>(v4604)
  t317 = extract<47:40>(v4604)
  t318 = extract<39:32>(v4604)
  t319 = extract<31:24>(v4604)
  t320 = extract<23:16>(v4604)
  t321 = extract<15:8>(v4604)
  t322 = extract<63:56>(v4619)
  t323 = extract<55:48>(v4619)
  t324 = extract<47:40>(v4619)
  t325 = extract<39:32>(v4619)
  t326 = extract<31:24>(v4619)
  t327 = extract<23:16>(v4619)
  t328 = extract<15:8>(v4619)
  t329 = extract<63:56>(v4632)
  t330 = extract<55:48>(v4632)
  t331 = extract<47:40>(v4632)
  t332 = extract<39:32>(v4632)
  t333 = extract<31:24>(v4632)
  t334 = extract<23:16>(v4632)
  t335 = extract<15:8>(v4632)
  t336 = extract<63:56>(v4617)
  t337 = extract<55:48>(v4617)
  t338 = extract<47:40>(v4617)
  t339 = extract<39:32>(v4617)
  t340 = extract<31:24>(v4617)
  t341 = extract<23:16>(v4617)
  t342 = extract<15:8>(v4617)
  t343 = extract<63:56>(v4602)
  t344 = extract<55:48>(v4602)
  t345 = extract<47:40>(v4602)
  t346 = extract<39:32>(v4602)
  t347 = extract<31:24>(v4602)
  t348 = extract<23:16>(v4602)
  t349 = extract<15:8>(v4602)
  t350 = (extract<31:0>(v5099) & 0x1)
  t351 = extract<63:56>(v5102)
  t352 = extract<55:48>(v5102)
  t353 = extract<47:40>(v5102)
  t354 = extract<39:32>(v5102)
  t355 = extract<31:24>(v5101)
  t356 = extract<23:16>(v5101)
  t357 = extract<15:8>(v5101)
  t358 = extract<63:56>(v5173)
  t359 = extract<55:48>(v5173)
  t360 = extract<47:40>(v5173)
  t361 = extract<39:32>(v5173)
  t362 = extract<31:24>(v5173)
  t363 = extract<23:16>(v5173)
  t364 = extract<15:8>(v5173)
  t365 = extract<63:56>(v5373)
  t366 = extract<55:48>(v5373)
  t367 = extract<47:40>(v5373)
  t368 = extract<39:32>(v5373)
  t369 = extract<31:24>(v5373)
  t370 = extract<23:16>(v5373)
  t371 = extract<15:8>(v5373)
  t372 = extract<7:0>(v3965)
  t373 = extract<63:56>(v6212)
  t374 = extract<55:48>(v6212)
  t375 = extract<47:40>(v6212)
  t376 = extract<39:32>(v6212)
  t377 = extract<31:24>(v6212)
  t378 = extract<23:16>(v6212)
  t379 = extract<15:8>(v6212)
  t380 = extract<31:0>(v6231)
  t381 = (v6233 & 0x11b2ac)
  t382 = (v6236 + v6236)
  t383 = extract<31:0>((v6231 + v6253))
  t384 = (v6255 & 0x3fffff)
  t385 = -(v6244)
  t386 = (v6268 + extract<31:0>(v6231))
  t387 = (v6277 + 0x31b2ac)
  t388 = (v6286 & 0x3fffff)
  t389 = (extract<31:0>(v6314) & 0x2f6b97)
  t390 = (v6260 - 0x31b2ac)
  t391 = (v6295 - v6260)
  t392 = (extract<31:0>(v6305) + extract<31:0>(v6344))
  t393 = extract<31:0>((v6364 + v6372))
  t394 = (v6374 & 0x3fffff)
  t395 = (v6374 - v6321)
  t396 = (v6387 - extract<31:0>(v6361))
  t397 = (0x3fffff & v6396)
  t398 = (extract<31:0>(v6436) & 0x97c1a)
  t399 = (v6363 & 0x3fffff)
  t400 = (extract<31:0>(v6465) & extract<31:0>(v6344))
  t401 = (v6379 - 0x17b5cb)
  t402 = (extract<31:0>(v6490) | v6467)
  t403 = (v6321 + extract<31:0>(v6361))
  t404 = -(v6500)
  t405 = (v6509 & 0x3fffff)
  t406 = (extract<31:0>(v6532) & extract<31:0>(v6361))
  t407 = (v6405 - v6379)
  t408 = (extract<31:0>(v6557) | v6534)
  t409 = (v6576 | v6443)
  t410 = (v6492 + extract<31:0>(v6429))
  t411 = (v6592 - v6584)
  t412 = (v6601 + 0xcbe0d)
  t413 = extract<63:56>(v6635)
  t414 = extract<55:48>(v6635)
  t415 = extract<47:40>(v6635)
  t416 = extract<39:32>(v6635)
  t417 = extract<31:24>(v6635)
  t418 = extract<23:16>(v6635)
  t419 = extract<15:8>(v6635)
  t420 = extract<63:56>(v6812)
  t421 = extract<55:48>(v6812)
  t422 = extract<47:40>(v6812)
  t423 = extract<39:32>(v6812)
  t424 = extract<31:24>(v6812)
  t425 = extract<23:16>(v6812)
  t426 = extract<15:8>(v6812)
  t427 = extract<63:56>(v6847)
  t428 = extract<55:48>(v6847)
  t429 = extract<47:40>(v6847)
  t430 = extract<39:32>(v6847)
  t431 = extract<31:24>(v6847)
  t432 = extract<23:16>(v6847)
  t433 = extract<15:8>(v6847)
  t434 = extract<63:56>(v6917)
  t435 = extract<55:48>(v6917)
  t436 = extract<47:40>(v6917)
  t437 = extract<39:32>(v6917)
  t438 = extract<31:24>(v6917)
  t439 = extract<23:16>(v6917)
  t440 = extract<15:8>(v6917)
  t441 = extract<63:56>(v7040)
  t442 = extract<55:48>(v7040)
  t443 = extract<47:40>(v7040)
  t444 = extract<39:32>(v7040)
  t445 = extract<31:24>(v7040)
  t446 = extract<23:16>(v7040)
  t447 = extract<15:8>(v7040)
  t448 = extract<63:56>(v7030)
  t449 = extract<55:48>(v7030)
  t450 = extract<47:40>(v7030)
  t451 = extract<39:32>(v7030)
  t452 = extract<31:24>(v7030)
  t453 = extract<23:16>(v7030)
  t454 = extract<15:8>(v7030)
  t455 = extract<63:56>(v7368)
  t456 = extract<55:48>(v7368)
  t457 = extract<47:40>(v7368)
  t458 = extract<39:32>(v7368)
  t459 = extract<31:24>(v7368)
  t460 = extract<23:16>(v7368)
  t461 = extract<15:8>(v7368)
  t462 = extract<63:56>(v7597)
  t463 = extract<55:48>(v7597)
  t464 = extract<47:40>(v7597)
  t465 = extract<39:32>(v7597)
  t466 = extract<31:24>(v7597)
  t467 = extract<23:16>(v7597)
  t468 = extract<15:8>(v7597)
  t469 = extract<63:56>(v7793)
  t470 = extract<55:48>(v7793)
  t471 = extract<47:40>(v7793)
  t472 = extract<39:32>(v7793)
  t473 = extract<31:24>(v7793)
  t474 = extract<23:16>(v7793)
  t475 = extract<15:8>(v7793)
  t476 = extract<63:56>(v8050)
  t477 = extract<55:48>(v8050)
  t478 = extract<47:40>(v8050)
  t479 = extract<39:32>(v8050)
  t480 = extract<31:24>(v8050)
  t481 = extract<23:16>(v8050)
  t482 = extract<15:8>(v8050)
  t483 = extract<63:56>(v8115)
  t484 = extract<55:48>(v8115)
  t485 = extract<47:40>(v8115)
  t486 = extract<39:32>(v8115)
  t487 = extract<31:24>(v8115)
  t488 = extract<23:16>(v8115)
  t489 = extract<15:8>(v8115)
  t490 = extract<63:56>(v8262)
  t491 = extract<55:48>(v8262)
  t492 = extract<47:40>(v8262)
  t493 = extract<39:32>(v8262)
  t494 = extract<31:24>(v8262)
  t495 = extract<23:16>(v8262)
  t496 = extract<15:8>(v8262)
  t497 = extract<63:56>(v8238)
  t498 = extract<55:48>(v8238)
  t499 = extract<47:40>(v8238)
  t500 = extract<39:32>(v8238)
  t501 = extract<31:24>(v8238)
  t502 = extract<23:16>(v8238)
  t503 = extract<15:8>(v8238)
  t504 = extract<63:56>(v8260)
  t505 = extract<55:48>(v8260)
  t506 = extract<47:40>(v8260)
  t507 = extract<39:32>(v8260)
  t508 = extract<31:24>(v8260)
  t509 = extract<23:16>(v8260)
  t510 = extract<15:8>(v8260)
  t511 = extract<63:56>(v8246)
  t512 = extract<55:48>(v8246)
  t513 = extract<47:40>(v8246)
  t514 = extract<39:32>(v8246)
  t515 = extract<31:24>(v8246)
  t516 = extract<23:16>(v8246)
  t517 = extract<15:8>(v8246)
  t518 = extract<63:56>(v8278)
  t519 = extract<55:48>(v8278)
  t520 = extract<47:40>(v8278)
  t521 = extract<39:32>(v8278)
  t522 = extract<31:24>(v8278)
  t523 = extract<23:16>(v8278)
  t524 = extract<15:8>(v8278)
  t525 = extract<63:56>(v8268)
  t526 = extract<55:48>(v8268)
  t527 = extract<47:40>(v8268)
  t528 = extract<39:32>(v8268)
  t529 = extract<31:24>(v8268)
  t530 = extract<23:16>(v8268)
  t531 = extract<15:8>(v8268)
  t532 = extract<63:56>(v8276)
  t533 = extract<55:48>(v8276)
  t534 = extract<47:40>(v8276)
  t535 = extract<39:32>(v8276)
  t536 = extract<31:24>(v8276)
  t537 = extract<23:16>(v8276)
  t538 = extract<15:8>(v8276)
  t539 = extract<63:56>(v8282)
  t540 = extract<55:48>(v8282)
  t541 = extract<47:40>(v8282)
  t542 = extract<39:32>(v8282)
  t543 = extract<31:24>(v8282)
  t544 = extract<23:16>(v8282)
  t545 = extract<15:8>(v8282)
  t546 = extract<7:0>(v8583)
  t547 = (0x2 * extract<7:0>(v8583))
  t548 = (0x3 * extract<7:0>(v8583))
  t549 = (0x4 * extract<7:0>(v8583))
  t550 = (0x5 * extract<7:0>(v8583))
  t551 = (0x6 * extract<7:0>(v8583))
  t552 = (0x7 * extract<7:0>(v8583))
  t553 = (0x8 * extract<7:0>(v8583))
  t554 = (0x9 * extract<7:0>(v8583))
  t555 = (0xa * extract<7:0>(v8583))
  t556 = (0xb * extract<7:0>(v8583))
  t557 = (0xc * extract<7:0>(v8583))
  t558 = (0xd * extract<7:0>(v8583))
  t559 = (0xe * extract<7:0>(v8583))
  t560 = (0xf * extract<7:0>(v8583))
  t561 = (0x10 * extract<7:0>(v8583))
  t562 = (0x11 * extract<7:0>(v8583))
  t563 = (0x12 * extract<7:0>(v8583))
  t564 = (0x13 * extract<7:0>(v8583))
  t565 = (0x14 * extract<7:0>(v8583))
  t566 = (0x15 * extract<7:0>(v8583))
  t567 = (0x16 * extract<7:0>(v8583))
  t568 = (0x17 * extract<7:0>(v8583))
  t569 = (0x18 * extract<7:0>(v8583))
  t570 = (0x19 * extract<7:0>(v8583))
  t571 = (0x1a * extract<7:0>(v8583))
  t572 = (0x1b * extract<7:0>(v8583))
  t573 = (0x1c * extract<7:0>(v8583))
  t574 = (0x1d * extract<7:0>(v8583))
  t575 = (0x1e * extract<7:0>(v8583))
  t576 = (0x1f * extract<7:0>(v8583))
  t577 = (0x20 * extract<7:0>(v8583))
  t578 = (0x21 * extract<7:0>(v8583))
  t579 = (0x22 * extract<7:0>(v8583))
  t580 = (0x23 * extract<7:0>(v8583))
  t581 = (0x24 * extract<7:0>(v8583))
  t582 = (0x25 * extract<7:0>(v8583))
  t583 = (0x26 * extract<7:0>(v8583))
  t584 = (0x27 * extract<7:0>(v8583))
  t585 = (0x28 * extract<7:0>(v8583))
  t586 = (0x29 * extract<7:0>(v8583))
  t587 = (0x2a * extract<7:0>(v8583))
  t588 = (0x2b * extract<7:0>(v8583))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141dab9d1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141de6ff1: mov rbp, rsp
    rbp = v2770;

    // 0x141de6ffb: mov r10, r12
    r10 = v2673;

    // 0x141de6ffe: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141de7029: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141de705f: imul rdx, rbx
    rdx = v2871;

    // 0x141de70ac: imul rdx, r13
    rdx = v2945;

    // 0x141de711c: imul r12, rbx
    r12 = v3080;

    // 0x141de7143: mov rax, qword ptr [r10 + 0xa8]
    rax = v2315;

    // 0x141de714d: mov r14, r8
    r14 = v2842;

    // 0x141de718a: imul rcx, rbx
    rcx = v3173;

    // 0x141de718e: mov rdx, rax
    rdx = v3146;

    // 0x141de71aa: mov r15, r14
    r15 = v3144;

    // 0x141de71ad: imul r8, r13
    r8 = v3214;

    // 0x141de720d: imul r14, rbx
    r14 = v3331;

    // 0x141de7211: mov rdx, rax
    rdx = v3146;

    // 0x141de722d: mov r8, r15
    r8 = v3247;

    // 0x141de7230: imul r9, r13
    r9 = v3372;

    // 0x141de7286: imul r9, r13
    r9 = v3498;

    // 0x141de72c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2993;

    // 0x141de72c5: imul r10, rcx
    r10 = v3548;

    // 0x141de7307: imul r15, rbx
    r15 = v3618;

    // 0x141de730b: mov rdx, rax
    rdx = v3146;

    // 0x141de7327: imul r9, r13
    r9 = v3659;

    // 0x141de7363: imul r9, rbx
    r9 = v3763;

    // 0x141de7367: mov r8, rbx
    r8 = v2827;

    // 0x141de73a8: imul r9, r13
    r9 = v3825;

    // 0x141de73c3: mov r15, rax
    r15 = v3883;

    // 0x141de73c6: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x141de73cd: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2406;

    // 0x141de73d4: mov eax, dword ptr [rax + 0x158]
    rax = t1;

    // 0x141de73da: sub eax, edx
    rax = t1;

    // 0x141de73dc: imul eax, r13d
    rax = t1;

    // 0x141de73e0: mov r10, r13
    r10 = v2916;

    // 0x141de73ed: sub ebx, eax
    rbx = t2;

    // 0x141de73ef: add eax, edx
    rax = t1;

    // 0x141de73f1: mov r9, rdx
    r9 = v3895;

    // 0x141de73f4: add ebx, 0x87d3a02
    rbx = t3;

    // 0x141de73fa: mov r13, rcx
    r13 = v3574;

    // 0x141de73fd: imul ebx, r13d
    rbx = t3;

    // 0x141de7401: add ebx, eax
    rbx = t4;

    // 0x141de7413: imul rax, r10
    rax = v3983;

    // 0x141de742e: imul rcx, r13
    rcx = v4016;

    // 0x141de7463: imul rax, r8
    rax = v4083;

    // 0x141de748e: imul rdi, r10
    rdi = v4133;

    // 0x141de74c9: mov r10, rcx
    r10 = v4198;

    // 0x141de74d6: mov rbx, r9
    rbx = v3948;

    // 0x141de74d9: xor r9, rdi
    r9 = v4208;

    // 0x141de74e0: mov rcx, r9
    rcx = v4219;

    // 0x141de74e7: mov rsi, r9
    rsi = v4219;

    // 0x141de74f1: imul rdx, r13
    rdx = v4172;

    // 0x141de750d: mov r9, rbx
    r9 = v4210;

    // 0x141de7510: xor r9, rdx
    r9 = v4282;

    // 0x141de7517: mov rcx, r9
    rcx = v4293;

    // 0x141de751e: mov rdi, r9
    rdi = v4293;

    // 0x141de753c: mov rax, rbx
    rax = v4210;

    // 0x141de753f: xor rax, r10
    rax = v4340;

    // 0x141de7546: mov rcx, rax
    rcx = v4351;

    // 0x141de754d: mov rdx, rax
    rdx = v4351;

    // 0x141de7578: mov rdi, rbx
    rdi = v4210;

    // 0x141de7582: xor rdi, rax
    rdi = v4408;

    // 0x141de7589: mov rcx, rdi
    rcx = v4430;

    // 0x141de7590: mov r10, rdi
    r10 = v4430;

    // 0x141de75be: mov rdx, r13
    rdx = v3959;

    // 0x141de75c1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3033;

    // 0x141de75c5: imul rdi, r13
    rdi = v4497;

    // 0x141de75c9: mov r13, qword ptr [rbp - 0x90]
    r13 = v3293;

    // 0x141de75d0: imul r13, rdx
    r13 = v4503;

    // 0x141de75d4: mov r11, qword ptr [rbp - 0x88]
    r11 = v3429;

    // 0x141de75db: imul r11, rdx
    r11 = v4509;

    // 0x141de75df: mov r9, qword ptr [rbp - 0x10]
    r9 = v3725;

    // 0x141de75e3: imul r9, rdx
    r9 = v4515;

    // 0x141de75eb: imul r15, rdx
    r15 = v3891;

    // 0x141de75f9: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x141de7600: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141de7607: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141de760f: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141de761a: mov r10, qword ptr [rax + 0x88]
    r10 = v2058;

    // 0x141de7621: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141de762f: mov r8, qword ptr [rax + 0x100]
    r8 = v2055;

    // 0x141de7636: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141de7644: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141de7652: mov rax, qword ptr [rbp - 0x38]
    rax = v2957;

    // 0x141de7668: xor rbx, rdi
    rbx = v4651;

    // 0x141de766f: mov rcx, rbx
    rcx = v4660;

    // 0x141de7676: mov rax, rbx
    rax = v4660;

    // 0x141de7680: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3253;

    // 0x141de76a5: mov rdi, rdx
    rdi = v4737;

    // 0x141de76b2: mov rdx, r10
    rdx = v4602;

    // 0x141de76b5: xor rdx, rax
    rdx = t5;

    // 0x141de76b8: imul rdx, rax
    rdx = t6;

    // 0x141de76bc: mov rcx, rdx
    rcx = v4752;

    // 0x141de76bf: shr rcx, 0x3c
    rcx = t7;

    // 0x141de76c3: mov rsi, rdx
    rsi = v4752;

    // 0x141de76c6: shr rsi, 0x20
    rsi = t8;

    // 0x141de76ca: shr rsi, cl
    rsi = t9;

    // 0x141de76cd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3580;

    // 0x141de76d8: mov r9, rdi
    r9 = v4794;

    // 0x141de76df: xor rsi, rdx
    rsi = t10;

    // 0x141de76e2: imul rsi, rax
    rsi = t11;

    // 0x141de76f0: mov rdi, r10
    rdi = v4602;

    // 0x141de76f3: xor rdi, rdx
    rdi = t12;

    // 0x141de76f6: imul rdi, rdx
    rdi = t13;

    // 0x141de76fa: mov rcx, rdi
    rcx = v4836;

    // 0x141de76fd: shr rcx, 0x3c
    rcx = t14;

    // 0x141de7701: mov rax, rdi
    rax = v4836;

    // 0x141de7704: shr rax, 0x20
    rax = t15;

    // 0x141de7708: shr rax, cl
    rax = t16;

    // 0x141de770b: xor rax, rdi
    rax = t17;

    // 0x141de770e: imul rax, rdx
    rax = t18;

    // 0x141de7712: xor rsi, rax
    rsi = t19;

    // 0x141de771f: mov rdi, r10
    rdi = v4602;

    // 0x141de7722: xor rdi, rdx
    rdi = t20;

    // 0x141de7725: imul rdi, rdx
    rdi = t21;

    // 0x141de7729: mov rcx, rdi
    rcx = v4894;

    // 0x141de772c: shr rcx, 0x3c
    rcx = t22;

    // 0x141de7730: mov r8, rdi
    r8 = v4894;

    // 0x141de7733: shr r8, 0x20
    r8 = t23;

    // 0x141de7737: shr r8, cl
    r8 = t24;

    // 0x141de7744: xor rcx, rsi
    rcx = t25;

    // 0x141de7747: xor r8, rdi
    r8 = t26;

    // 0x141de774a: imul r8, rdx
    r8 = t27;

    // 0x141de774e: xor r8, rax
    r8 = t28;

    // 0x141de775b: xor rsi, r8
    rsi = t29;

    // 0x141de775e: or rsi, rcx
    rsi = t30;

    // 0x141de776b: mov rdi, r10
    rdi = v4602;

    // 0x141de776e: mov r11, r10
    r11 = v4602;

    // 0x141de7778: xor rdi, rdx
    rdi = t31;

    // 0x141de777b: imul rdi, rdx
    rdi = t32;

    // 0x141de777f: mov rcx, rdi
    rcx = v4990;

    // 0x141de7782: shr rcx, 0x3c
    rcx = t33;

    // 0x141de7786: mov r8, rdi
    r8 = v4990;

    // 0x141de7789: shr r8, 0x20
    r8 = t34;

    // 0x141de778d: shr r8, cl
    r8 = t35;

    // 0x141de7790: xor r8, rdi
    r8 = t36;

    // 0x141de7793: imul r8, rdx
    r8 = t37;

    // 0x141de7797: xor r8, rax
    r8 = t38;

    // 0x141de77a4: xor rcx, r8
    rcx = t39;

    // 0x141de77ab: mov r9, qword ptr [rbp - 0x28]
    r9 = v2827;

    // 0x141de77b2: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2794;

    // 0x141de77c6: sub rdx, r12
    rdx = v5063;

    // 0x141de77d0: imul rdx, rdi
    rdx = v5065;

    // 0x141de77d4: or rcx, rsi
    rcx = t40;

    // 0x141de77dc: sete cl
    rcx = t41;

    // 0x141de77df: and ecx, r9d
    rcx = t42;

    // 0x141de77e2: mov r10, rcx
    r10 = v5102;

    // 0x141de77f3: mov rdi, r11
    rdi = v4970;

    // 0x141de77f6: xor rdi, rsi
    rdi = t43;

    // 0x141de77f9: imul rdi, rsi
    rdi = t44;

    // 0x141de77fd: mov rcx, rdi
    rcx = v5133;

    // 0x141de7800: shr rcx, 0x3c
    rcx = t45;

    // 0x141de7804: mov r9, rdi
    r9 = v5133;

    // 0x141de7807: shr r9, 0x20
    r9 = t46;

    // 0x141de780b: shr r9, cl
    r9 = t47;

    // 0x141de780e: xor r9, rdi
    r9 = t48;

    // 0x141de7811: imul r9, rsi
    r9 = t49;

    // 0x141de7815: xor r9, rax
    r9 = t50;

    // 0x141de781f: add rdx, r12
    rdx = v5086;

    // 0x141de7822: mov rax, r9
    rax = v5173;

    // 0x141de7825: sub rax, rdx
    rax = t51;

    // 0x141de7832: add r13, rax
    r13 = t52;

    // 0x141de7835: imul r13, r10
    r13 = t53;

    // 0x141de7843: mov rdi, r15
    rdi = v4647;

    // 0x141de7846: xor rdi, rsi
    rdi = v5223;

    // 0x141de784d: mov rcx, rdi
    rcx = v5234;

    // 0x141de7854: mov rax, rdi
    rax = v5234;

    // 0x141de785e: add r13, rdx
    r13 = t54;

    // 0x141de7872: mov rsi, r15
    rsi = v4647;

    // 0x141de7875: xor rsi, rdx
    rsi = v5282;

    // 0x141de787c: mov rcx, rsi
    rcx = v5293;

    // 0x141de7883: mov rdi, rsi
    rdi = v5293;

    // 0x141de7894: mov r11, qword ptr [rbp - 0x58]
    r11 = v3912;

    // 0x141de789e: mov r10, r8
    r10 = v5054;

    // 0x141de78ab: sub rdx, r13
    rdx = t55;

    // 0x141de78b8: imul rdx, rcx
    rdx = v5348;

    // 0x141de78bc: mov r14, rdx
    r14 = v5369;

    // 0x141de78df: mov rdi, r15
    rdi = v4647;

    // 0x141de78e2: xor rdi, rdx
    rdi = v5401;

    // 0x141de78e9: mov rcx, rdi
    rcx = v5412;

    // 0x141de78f0: mov r9, rdi
    r9 = v5412;

    // 0x141de7925: mov rdi, r15
    rdi = v4647;

    // 0x141de7928: xor rdi, rdx
    rdi = v5485;

    // 0x141de792f: mov rcx, rdi
    rcx = v5496;

    // 0x141de7936: mov r9, rdi
    r9 = v5496;

    // 0x141de7940: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3580;

    // 0x141de7944: mov r11, qword ptr [rbp - 0x80]
    r11 = v3696;

    // 0x141de7948: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4517;

    // 0x141de7978: mov rdi, r15
    rdi = v4647;

    // 0x141de797b: xor rdi, rdx
    rdi = v5579;

    // 0x141de7982: mov rcx, rdi
    rcx = v5590;

    // 0x141de7989: mov r9, rdi
    r9 = v5590;

    // 0x141de79ab: mov rsi, r9
    rsi = v5655;

    // 0x141de79ae: sub rsi, r13
    rsi = t56;

    // 0x141de79b1: mov rbx, r14
    rbx = v5373;

    // 0x141de79bb: sub rsi, r14
    rsi = t57;

    // 0x141de79c8: mov rdi, r15
    rdi = v4647;

    // 0x141de79cb: xor rdi, rdx
    rdi = v5704;

    // 0x141de79d2: mov rcx, rdi
    rcx = v5715;

    // 0x141de79d9: mov r9, rdi
    r9 = v5715;

    // 0x141de79ed: add rax, rsi
    rax = t58;

    // 0x141de7a01: mov rsi, r15
    rsi = v4647;

    // 0x141de7a04: xor rsi, rdx
    rsi = v5765;

    // 0x141de7a0b: mov rcx, rsi
    rcx = v5776;

    // 0x141de7a12: mov r8, rsi
    r8 = v5776;

    // 0x141de7a27: mov r14, qword ptr [rbp - 0x20]
    r14 = v2993;

    // 0x141de7a31: lea r10, [rbx + rax]
    r10 = v5683;

    // 0x141de7a35: add r10, r13
    r10 = t59;

    // 0x141de7a42: sub rsi, r10
    rsi = t60;

    // 0x141de7a4c: imul rsi, rcx
    rsi = v5843;

    // 0x141de7a71: mov rdi, r15
    rdi = v4647;

    // 0x141de7a74: xor rdi, rdx
    rdi = v5894;

    // 0x141de7a7b: mov rcx, rdi
    rcx = v5905;

    // 0x141de7a82: mov rbx, rdi
    rbx = v5905;

    // 0x141de7ab7: mov rdi, r15
    rdi = v4647;

    // 0x141de7aba: xor rdi, rdx
    rdi = v5978;

    // 0x141de7ac1: mov rcx, rdi
    rcx = v5989;

    // 0x141de7ac8: mov rbx, rdi
    rbx = v5989;

    // 0x141de7ad2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3854;

    // 0x141de7ad6: mov r14d, dword ptr [rbp - 0x50]
    r14 = t4;

    // 0x141de7ada: mov r12, qword ptr [rbp - 0x48]
    r12 = v4532;

    // 0x141de7b09: mov rbx, r15
    rbx = v4647;

    // 0x141de7b0c: xor rbx, rdx
    rbx = v6068;

    // 0x141de7b13: mov rcx, rbx
    rcx = v6079;

    // 0x141de7b1a: mov r14, rbx
    r14 = v6079;

    // 0x141de7b34: sub r14, r13
    r14 = t61;

    // 0x141de7b37: sub r14, qword ptr [rbp - 0xb0]
    r14 = t62;

    // 0x141de7b3e: sub r14, rax
    r14 = v6148;

    // 0x141de7b41: sub r14, rsi
    r14 = t63;

    // 0x141de7b4e: add rax, r14
    rax = t64;

    // 0x141de7b51: add r10, qword ptr [rbp - 0x40]
    r10 = t65;

    // 0x141de7b55: add r10, rsi
    r10 = t66;

    // 0x141de7b66: add r10, r12
    r10 = t67;

    // 0x141de7b69: add r10, rax
    r10 = v6204;

    // 0x141de7b70: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4602;

    // 0x141de7b77: mov eax, r10d
    rax = t68;

    // 0x141de7b7a: and eax, 0x11b2ac
    rax = t69;

    // 0x141de7b7f: add eax, eax
    rax = t70;

    // 0x141de7b86: lea ebx, [r10 + rdx]
    rbx = t71;

    // 0x141de7b8f: and ebx, ecx
    rbx = t72;

    // 0x141de7b91: neg eax
    rax = t73;

    // 0x141de7b93: add eax, r10d
    rax = t74;

    // 0x141de7b96: add eax, 0x31b2ac
    rax = t75;

    // 0x141de7b9b: and eax, ecx
    rax = t76;

    // 0x141de7b9d: mov r11, r10
    r11 = v6231;

    // 0x141de7ba0: shr r11, 0x16
    r11 = t77;

    // 0x141de7ba4: mov rsi, r10
    rsi = v6231;

    // 0x141de7ba7: shr rsi, 0x15
    rsi = t78;

    // 0x141de7bab: and esi, 0x2f6b97
    rsi = t79;

    // 0x141de7bb6: setb r13b
    r13 = t80;

    // 0x141de7bbf: seta r8b
    r8 = t81;

    // 0x141de7bc3: add r11d, r13d
    r11 = t82;

    // 0x141de7bcb: lea ebx, [r11 + rdx]
    rbx = t83;

    // 0x141de7bcf: mov r9d, ebx
    r9 = t83;

    // 0x141de7bd2: and r9d, ecx
    r9 = t84;

    // 0x141de7bd5: sub ebx, esi
    rbx = t85;

    // 0x141de7bd7: sub ebx, r8d
    rbx = t86;

    // 0x141de7bda: and ecx, ebx
    rcx = t87;

    // 0x141de7bdc: shl rbx, 0x16
    rbx = t88;

    // 0x141de7be0: or rax, rbx
    rax = t89;

    // 0x141de7be3: mov r14, r10
    r14 = v6231;

    // 0x141de7be6: shr r14, 0x2c
    r14 = t90;

    // 0x141de7bea: shr r10, 0x2b
    r10 = t91;

    // 0x141de7bee: and r10d, 0x97c1a
    r10 = t92;

    // 0x141de7bfe: sete bl
    rbx = t93;

    // 0x141de7c01: and ebx, r13d
    rbx = t94;

    // 0x141de7c0a: setb r11b
    r11 = t95;

    // 0x141de7c0e: or r11d, ebx
    r11 = t96;

    // 0x141de7c11: add esi, r8d
    rsi = t97;

    // 0x141de7c14: neg esi
    rsi = t98;

    // 0x141de7c1e: sete dl
    rdx = t99;

    // 0x141de7c21: and edx, r8d
    rdx = t100;

    // 0x141de7c29: seta sil
    rsi = t101;

    // 0x141de7c37: mov r8, qword ptr [rbp - 0x78]
    r8 = v4036;

    // 0x141de7c3b: mov r9, qword ptr [rbp - 0x70]
    r9 = v4252;

    // 0x141de7c43: or esi, edx
    rsi = t102;

    // 0x141de7c45: or esi, r10d
    rsi = t103;

    // 0x141de7c48: add r11d, r14d
    r11 = t104;

    // 0x141de7c4b: sub r11d, esi
    r11 = t105;

    // 0x141de7c58: and rdx, rax
    rdx = t106;

    // 0x141de7c5b: add r11d, 0xcbe0d
    r11 = t107;

    // 0x141de7c62: shl r11, 0x2c
    r11 = t108;

    // 0x141de7c66: or rdx, r11
    rdx = t109;

    // 0x141de7c69: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4576;

    // 0x141de7c6d: sub rcx, rdx
    rcx = t110;

    // 0x141de7c70: mov rax, rcx
    rax = v6644;

    // 0x141de7c73: mov rbx, rcx
    rbx = v6644;

    // 0x141de7c76: mov r8, qword ptr [rbp - 0x30]
    r8 = v4794;

    // 0x141de7c7e: sub r15, rdx
    r15 = t111;

    // 0x141de7c85: sub r15, rax
    r15 = v6662;

    // 0x141de7c88: sub rbx, rax
    rbx = v6654;

    // 0x141de7c8b: lea r11, [rax + rdx]
    r11 = v6635;

    // 0x141de7c8f: mov rax, r15
    rax = v6681;

    // 0x141de7c92: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5073;

    // 0x141de7c96: imul rax, rsi
    rax = v6699;

    // 0x141de7c9a: add r11, rax
    r11 = t112;

    // 0x141de7c9d: sub rbx, rax
    rbx = t113;

    // 0x141de7ca0: sub r15, rax
    r15 = t114;

    // 0x141de7ca3: mov rax, rbx
    rax = v6715;

    // 0x141de7ca6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5102;

    // 0x141de7caa: imul rax, rcx
    rax = t115;

    // 0x141de7cae: add r11, rax
    r11 = t116;

    // 0x141de7cb1: sub r15, rax
    r15 = t117;

    // 0x141de7cb4: sub rbx, rax
    rbx = t118;

    // 0x141de7ccf: add rax, r9
    rax = v6769;

    // 0x141de7cd2: imul rax, rsi
    rax = v6771;

    // 0x141de7ce7: imul rax, rcx
    rax = t119;

    // 0x141de7cef: sub r9, rax
    r9 = t120;

    // 0x141de7cfc: add rdx, r9
    rdx = t121;

    // 0x141de7cff: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5356;

    // 0x141de7d06: imul rdx, r13
    rdx = v6837;

    // 0x141de7d0e: sub r9, rdx
    r9 = t122;

    // 0x141de7d1b: add rdx, r9
    rdx = t123;

    // 0x141de7d1e: mov r10, qword ptr [rbp - 0x18]
    r10 = v5626;

    // 0x141de7d2a: sub r9, rdx
    r9 = v6862;

    // 0x141de7d37: add r14, r9
    r14 = t124;

    // 0x141de7d3a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5851;

    // 0x141de7d3e: imul r14, rdx
    r14 = v6907;

    // 0x141de7d46: sub r9, r14
    r9 = t125;

    // 0x141de7d53: add r14, r9
    r14 = t126;

    // 0x141de7d5e: mov r14, rdi
    r14 = v6115;

    // 0x141de7d61: or r14, rdx
    r14 = v6915;

    // 0x141de7d64: mov rdx, r15
    rdx = v6747;

    // 0x141de7d67: imul rdx, r13
    rdx = v6974;

    // 0x141de7d6b: add r11, rdx
    r11 = t127;

    // 0x141de7d6e: mov rax, rbx
    rax = v6755;

    // 0x141de7d71: sub rax, rdx
    rax = t128;

    // 0x141de7d74: sub r15, rdx
    r15 = t129;

    // 0x141de7d7b: add r11, rax
    r11 = v6980;

    // 0x141de7d7e: sub r15, rax
    r15 = v6998;

    // 0x141de7d81: imul r15, r14
    r15 = v7018;

    // 0x141de7d85: add r15, r11
    r15 = t130;

    // 0x141de7d88: mov r12, qword ptr [rbp - 0x98]
    r12 = v2792;

    // 0x141de7d8f: mov rax, qword ptr [rbp - 0x10]
    rax = v6212;

    // 0x141de7da6: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2794;

    // 0x141de7db0: mov rax, qword ptr [rbp - 0xd0]
    rax = v4589;

    // 0x141de7db7: sub rax, rdi
    rax = t131;

    // 0x141de7dc4: add r9, rax
    r9 = t132;

    // 0x141de7de6: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2829;

    // 0x141de7ded: add r11, r15
    r11 = v7114;

    // 0x141de7df6: sub r10, r8
    r10 = v7132;

    // 0x141de7e06: imul rdx, rsi
    rdx = v7150;

    // 0x141de7e0a: lea r10, [r8 + rdx]
    r10 = v7158;

    // 0x141de7e0e: sub r9, r10
    r9 = t133;

    // 0x141de7e11: mov rsi, r9
    rsi = v7164;

    // 0x141de7e14: imul rsi, rcx
    rsi = t134;

    // 0x141de7e28: sub rax, r8
    rax = v7187;

    // 0x141de7e2e: sub rax, rsi
    rax = t135;

    // 0x141de7e3b: add rcx, rax
    rcx = t136;

    // 0x141de7e4e: sub rax, r8
    rax = v7238;

    // 0x141de7e54: imul rcx, r13
    rcx = v7221;

    // 0x141de7e58: sub r9, rsi
    r9 = t137;

    // 0x141de7e5b: sub r9, rcx
    r9 = t138;

    // 0x141de7e5e: mov r15, qword ptr [rbp - 0x18]
    r15 = v5626;

    // 0x141de7e66: sub rax, rsi
    rax = t139;

    // 0x141de7e69: sub rax, rcx
    rax = t140;

    // 0x141de7e6c: sub rax, r9
    rax = v7296;

    // 0x141de7e79: add rdx, rax
    rdx = t141;

    // 0x141de7e7f: add rdi, rsi
    rdi = t142;

    // 0x141de7e82: add rdi, rcx
    rdi = t143;

    // 0x141de7e85: add rdi, r9
    rdi = v7338;

    // 0x141de7e92: add rax, rdi
    rax = t144;

    // 0x141de7e95: imul rdx, r14
    rdx = v7314;

    // 0x141de7e99: add rax, rdx
    rax = t145;

    // 0x141de7eae: mov rax, qword ptr [rbp - 0xd8]
    rax = v4604;

    // 0x141de7eb5: sub rax, rdx
    rax = t146;

    // 0x141de7ec2: add r10, rax
    r10 = t147;

    // 0x141de7ef3: mov sil, byte ptr [rbp - 1]
    rsi = t148;

    // 0x141de7ef7: or sil, r9b
    rsi = t149;

    // 0x141de7f01: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5102;

    // 0x141de7f05: or rsi, rbx
    rsi = v7470;

    // 0x141de7f08: imul rsi, r10
    rsi = t150;

    // 0x141de7f0c: add rdx, rsi
    rdx = t151;

    // 0x141de7f0f: sub rax, rdx
    rax = t152;

    // 0x141de7f1c: add r8, rax
    r8 = t153;

    // 0x141de7f1f: imul r8, r13
    r8 = v7501;

    // 0x141de7f23: sub r10, r8
    r10 = t154;

    // 0x141de7f26: sub r10, rsi
    r10 = t155;

    // 0x141de7f2d: sub rcx, rdx
    rcx = t156;

    // 0x141de7f30: sub rcx, r8
    rcx = t157;

    // 0x141de7f33: sub rcx, r10
    rcx = v7541;

    // 0x141de7f40: add rax, rcx
    rax = t158;

    // 0x141de7f43: add r8, rdx
    r8 = t159;

    // 0x141de7f46: add r8, r10
    r8 = v7567;

    // 0x141de7f53: add rcx, r8
    rcx = t160;

    // 0x141de7f56: imul rax, r14
    rax = v7559;

    // 0x141de7f5a: add rcx, rax
    rcx = t161;

    // 0x141de7f65: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3470;

    // 0x141de7f6c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4210;

    // 0x141de7f8e: or rcx, r15
    rcx = v7282;

    // 0x141de7f95: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3512;

    // 0x141de7f9c: mov rax, r9
    rax = v7665;

    // 0x141de7fa2: sub rax, rcx
    rax = v7669;

    // 0x141de7fb2: add rcx, r8
    rcx = v7616;

    // 0x141de7fc2: imul rdx, r14
    rdx = v7687;

    // 0x141de7fd1: mov rax, r13
    rax = v6845;

    // 0x141de7fd4: mov r10, qword ptr [rbp - 0x38]
    r10 = v5073;

    // 0x141de7fdb: or rax, rbx
    rax = t162;

    // 0x141de7fde: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4794;

    // 0x141de7fe2: or rax, rsi
    rax = v7747;

    // 0x141de7fe5: or rax, r15
    rax = v7756;

    // 0x141de7fe8: or rax, r14
    rax = t163;

    // 0x141de7feb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4619;

    // 0x141de7ff2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6635;

    // 0x141de7ff6: sub rcx, rdx
    rcx = t164;

    // 0x141de7ff9: imul rcx, rax
    rcx = t165;

    // 0x141de7ffd: add rcx, rdx
    rcx = t166;

    // 0x141de8008: mov rax, qword ptr [rbp - 0x90]
    rax = v4632;

    // 0x141de800f: sub rax, rdi
    rax = t167;

    // 0x141de801c: add rcx, rax
    rcx = t168;

    // 0x141de801f: mov rax, rsi
    rax = v7754;

    // 0x141de8026: add rdi, rax
    rdi = v7436;

    // 0x141de8029: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3450;

    // 0x141de8040: imul rdx, r10
    rdx = v7858;

    // 0x141de8044: add rax, rdx
    rax = v7866;

    // 0x141de8047: sub rcx, rax
    rcx = t169;

    // 0x141de804a: mov rax, rcx
    rax = v7878;

    // 0x141de804d: imul rax, rbx
    rax = t170;

    // 0x141de8057: sub r8, rax
    r8 = t171;

    // 0x141de8064: add rsi, r8
    rsi = t172;

    // 0x141de8067: imul rsi, r13
    rsi = v7918;

    // 0x141de806b: sub rcx, rax
    rcx = t173;

    // 0x141de806e: sub rcx, rsi
    rcx = t174;

    // 0x141de8075: mov r8, r9
    r8 = v7665;

    // 0x141de807e: sub r8, rax
    r8 = t175;

    // 0x141de8081: sub r8, rsi
    r8 = t176;

    // 0x141de8084: sub r8, rcx
    r8 = v7976;

    // 0x141de8087: mov r9, r8
    r9 = v7984;

    // 0x141de8094: add r8, r9
    r8 = t177;

    // 0x141de8097: imul r8, r14
    r8 = v7996;

    // 0x141de809e: add rdx, rax
    rdx = t178;

    // 0x141de80a1: add rdx, rsi
    rdx = t179;

    // 0x141de80a4: add rdx, rcx
    rdx = v8024;

    // 0x141de80b1: add rax, rdx
    rax = t180;

    // 0x141de80b4: add rax, r8
    rax = t181;

    // 0x141de80bf: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5173;

    // 0x141de80c6: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5655;

    // 0x141de80ca: sub rdx, rcx
    rdx = t182;

    // 0x141de80d7: add rax, rdx
    rax = t183;

    // 0x141de80de: add rcx, qword ptr [rbp - 0x40]
    rcx = t184;

    // 0x141de80e2: mov rdx, rcx
    rdx = v8095;

    // 0x141de80ef: add rcx, rdx
    rcx = t185;

    // 0x141de80f2: add rcx, rax
    rcx = v8107;

    // 0x141de8101: add r11, qword ptr [rbp - 0x70]
    r11 = t186;

    // 0x141de8105: add r11, qword ptr [rbp - 0x68]
    r11 = t187;

    // 0x141de8109: add r11, qword ptr [rbp - 0x60]
    r11 = v8150;

    // 0x141de810d: add r11, qword ptr [rbp - 0x48]
    r11 = t188;

    // 0x141de8111: add r11, qword ptr [rbp - 0x50]
    r11 = v8166;

    // 0x141de811f: add rax, r11
    rax = t189;

    // 0x141de8122: add rax, qword ptr [rbp - 0x10]
    rax = t190;

    // 0x141de812d: pop rbp
    rbp = v2057;

    // 0x14047130f: mov rsp, r12
    rsp = v7038;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7030;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7368;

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
    r9 = v7597;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7717;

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
    rbx = v7793;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8050;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8256;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8232;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8226;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t4;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v4617;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8427;

    // 0x1401c0827: imul r8, rdx
    r8 = t191;

    // 0x1401c082b: mov r13, r8
    r13 = v8437;

    // 0x1401c082e: shr r13, 0x20
    r13 = t192;

    // 0x1401c0832: mov rcx, r8
    rcx = v8437;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t193;

    // 0x1401c0839: shr r13, cl
    r13 = t194;

    // 0x1401c083c: xor r13, r8
    r13 = t195;

    // 0x1401c083f: imul r13, rdx
    r13 = t196;

    // 0x1401c0843: xor r13, rbx
    r13 = t197;

    // 0x1401c0850: imul rcx, r13
    rcx = t198;

    // 0x1401c085e: xor r14, rcx
    r14 = t199;

    // 0x1401c0861: imul r14, rax
    r14 = t200;

    // 0x1401c086f: imul rax, r13
    rax = t201;

    // 0x1401c087a: neg rax
    rax = t202;

    // 0x1401c088b: imul rax, r13
    rax = t203;

    // 0x1401c0896: neg rax
    rax = t204;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t205;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t206;

    // 0x1401c08b8: xor rbp, rax
    rbp = t207;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8519;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t208;

    // 0x1401c08d0: sub rax, r12
    rax = t209;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8554;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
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
    *(uint8_t*)0x7fff001fee77 = t217;
    *(uint8_t*)0x7fff001fee76 = t218;
    *(uint8_t*)0x7fff001fee75 = t219;
    *(uint8_t*)0x7fff001fee74 = t220;
    *(uint8_t*)0x7fff001fee73 = t221;
    *(uint8_t*)0x7fff001fee72 = t222;
    *(uint8_t*)0x7fff001fee71 = t223;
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
    *(uint8_t*)0x7fff001fee97 = t224;
    *(uint8_t*)0x7fff001fee96 = t225;
    *(uint8_t*)0x7fff001fee95 = t226;
    *(uint8_t*)0x7fff001fee94 = t227;
    *(uint8_t*)0x7fff001fee93 = t228;
    *(uint8_t*)0x7fff001fee92 = t229;
    *(uint8_t*)0x7fff001fee91 = t230;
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
    *(uint8_t*)0x7fff001feecf = t231;
    *(uint8_t*)0x7fff001feece = t232;
    *(uint8_t*)0x7fff001feecd = t233;
    *(uint8_t*)0x7fff001feecc = t234;
    *(uint8_t*)0x7fff001feecb = t235;
    *(uint8_t*)0x7fff001feeca = t236;
    *(uint8_t*)0x7fff001feec9 = t237;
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
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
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
    *(uint8_t*)0x7fff001fef2f = t245;
    *(uint8_t*)0x7fff001fef2e = t246;
    *(uint8_t*)0x7fff001fef2d = t247;
    *(uint8_t*)0x7fff001fef2c = t248;
    *(uint8_t*)0x7fff001fef2b = t249;
    *(uint8_t*)0x7fff001fef2a = t250;
    *(uint8_t*)0x7fff001fef29 = t251;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t252;
    *(uint8_t*)0x7fff001fef3e = t253;
    *(uint8_t*)0x7fff001fef3d = t254;
    *(uint8_t*)0x7fff001fef3c = t255;
    *(uint8_t*)0x7fff001fef3b = t256;
    *(uint8_t*)0x7fff001fef3a = t257;
    *(uint8_t*)0x7fff001fef39 = t258;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t259;
    *(uint8_t*)0x7fff001fef46 = t260;
    *(uint8_t*)0x7fff001fef45 = t261;
    *(uint8_t*)0x7fff001fef44 = t262;
    *(uint8_t*)0x7fff001fef43 = t263;
    *(uint8_t*)0x7fff001fef42 = t264;
    *(uint8_t*)0x7fff001fef41 = t265;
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
    *(uint8_t*)0x7fff001fef67 = t266;
    *(uint8_t*)0x7fff001fef66 = t267;
    *(uint8_t*)0x7fff001fef65 = t268;
    *(uint8_t*)0x7fff001fef64 = t269;
    *(uint8_t*)0x7fff001fef63 = t270;
    *(uint8_t*)0x7fff001fef62 = t271;
    *(uint8_t*)0x7fff001fef61 = t272;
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
    *(uint8_t*)0x7fff001fef97 = t273;
    *(uint8_t*)0x7fff001fef96 = t274;
    *(uint8_t*)0x7fff001fef95 = t275;
    *(uint8_t*)0x7fff001fef94 = t276;
    *(uint8_t*)0x7fff001fef93 = t277;
    *(uint8_t*)0x7fff001fef92 = t278;
    *(uint8_t*)0x7fff001fef91 = t279;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t280;
    *(uint8_t*)0x7fff001fef9e = t281;
    *(uint8_t*)0x7fff001fef9d = t282;
    *(uint8_t*)0x7fff001fef9c = t283;
    *(uint8_t*)0x7fff001fef9b = t284;
    *(uint8_t*)0x7fff001fef9a = t285;
    *(uint8_t*)0x7fff001fef99 = t286;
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
    *(uint8_t*)0x7fff001fefb7 = t287;
    *(uint8_t*)0x7fff001fefb6 = t288;
    *(uint8_t*)0x7fff001fefb5 = t289;
    *(uint8_t*)0x7fff001fefb4 = t290;
    *(uint8_t*)0x7fff001fefb3 = t291;
    *(uint8_t*)0x7fff001fefb2 = t292;
    *(uint8_t*)0x7fff001fefb1 = t293;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14049216d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141dab9e2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141dab9f3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141de6ff0: push rbp
    *(uint8_t*)0x7fff001fee37 = t266;
    *(uint8_t*)0x7fff001fee36 = t267;
    *(uint8_t*)0x7fff001fee35 = t268;
    *(uint8_t*)0x7fff001fee34 = t269;
    *(uint8_t*)0x7fff001fee33 = t270;
    *(uint8_t*)0x7fff001fee32 = t271;
    *(uint8_t*)0x7fff001fee31 = t272;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141de7010: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa730da78541ca2ad;

    // 0x141de7013: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141de7023: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa730da78541ca2ae;

    // 0x141de7031: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2829;

    // 0x141de7071: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x696611daca016417;

    // 0x141de7074: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141de7085: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x696611daca016418;

    // 0x141de70b3: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2957;

    // 0x141de70c3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3881a48d24e3b70;

    // 0x141de70ca: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2993;

    // 0x141de70ee: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3033;

    // 0x141de71b4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3253;

    // 0x141de71bb: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141de71cf: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3293;

    // 0x141de7247: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3429;

    // 0x141de725b: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0xa5;
    *(uint8_t*)0x7fff001fed3e = 0x2b;
    *(uint8_t*)0x7fff001fed3d = 0x96;
    *(uint8_t*)0x7fff001fed3c = 0x18;
    *(uint8_t*)0x7fff001fed3b = 0x1e;
    *(uint8_t*)0x7fff001fed3a = 0x4a;
    *(uint8_t*)0x7fff001fed39 = 0xd;
    *(uint64_t*)0x7fff001fed38 = v3450;

    // 0x141de726f: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x52;
    *(uint8_t*)0x7fff001fed4e = 0xb3;
    *(uint8_t*)0x7fff001fed4d = 0x7b;
    *(uint8_t*)0x7fff001fed4c = 0xd0;
    *(uint8_t*)0x7fff001fed4b = 0x90;
    *(uint8_t*)0x7fff001fed4a = 0xa5;
    *(uint8_t*)0x7fff001fed49 = 0xc4;
    *(uint64_t*)0x7fff001fed48 = v3470;

    // 0x141de7297: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x81;
    *(uint8_t*)0x7fff001fed46 = 0xae;
    *(uint8_t*)0x7fff001fed45 = 0xa3;
    *(uint8_t*)0x7fff001fed44 = 0xc5;
    *(uint8_t*)0x7fff001fed43 = 0xb6;
    *(uint8_t*)0x7fff001fed42 = 0x56;
    *(uint8_t*)0x7fff001fed41 = 0xc1;
    *(uint64_t*)0x7fff001fed40 = v3512;

    // 0x141de72cc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3580;

    // 0x141de732e: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3696;

    // 0x141de7342: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3725;

    // 0x141de736a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x141de73af: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3854;

    // 0x141de73d4: mov eax, dword ptr [rax + 0x158]
    *(bytes<0>*)<sym> = t294;

    // 0x141de73ed: sub ebx, eax
    *(bytes<0>*)<sym> = t295;

    // 0x141de73f4: add ebx, 0x87d3a02
    *(bytes<0>*)<sym> = t296;

    // 0x141de7401: add ebx, eax
    *(bytes<0>*)<sym> = t297;

    // 0x141de7403: mov dword ptr [rbp - 0x50], ebx
    *(uint8_t*)0x7fff001fede3 = t298;
    *(uint8_t*)0x7fff001fede2 = t299;
    *(uint8_t*)0x7fff001fede1 = t300;
    *(uint32_t*)0x7fff001fede0 = v3965;

    // 0x141de7417: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3912;

    // 0x141de7435: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4036;

    // 0x141de7474: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xe2;
    *(uint8_t*)0x7fff001fed96 = 0x31;
    *(uint8_t*)0x7fff001fed95 = 0x2;
    *(uint8_t*)0x7fff001fed94 = 0xe4;
    *(uint8_t*)0x7fff001fed93 = 0x9;
    *(uint8_t*)0x7fff001fed92 = 0x77;
    *(uint8_t*)0x7fff001fed91 = 0xdd;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x141de74f8: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4252;

    // 0x141de757b: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4210;

    // 0x141de75e7: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4517;

    // 0x141de75ef: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v4532;

    // 0x141de7603: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x9;
    *(uint8_t*)0x7fff001fedf6 = 0x19;
    *(uint8_t*)0x7fff001fedf5 = 0x4c;
    *(uint8_t*)0x7fff001fedf4 = 0x8e;
    *(uint8_t*)0x7fff001fedf3 = 0xb7;
    *(uint8_t*)0x7fff001fedf2 = 0x85;
    *(uint8_t*)0x7fff001fedf1 = 0x92;
    *(uint64_t*)0x7fff001fedf0 = v4563;

    // 0x141de760b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t301;
    *(uint8_t*)0x7fff001fedce = t302;
    *(uint8_t*)0x7fff001fedcd = t303;
    *(uint8_t*)0x7fff001fedcc = t304;
    *(uint8_t*)0x7fff001fedcb = t305;
    *(uint8_t*)0x7fff001fedca = t306;
    *(uint8_t*)0x7fff001fedc9 = t307;
    *(uint64_t*)0x7fff001fedc8 = v4576;

    // 0x141de7613: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t308;
    *(uint8_t*)0x7fff001fed66 = t309;
    *(uint8_t*)0x7fff001fed65 = t310;
    *(uint8_t*)0x7fff001fed64 = t311;
    *(uint8_t*)0x7fff001fed63 = t312;
    *(uint8_t*)0x7fff001fed62 = t313;
    *(uint8_t*)0x7fff001fed61 = t314;
    *(uint64_t*)0x7fff001fed60 = v4589;

    // 0x141de7628: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t315;
    *(uint8_t*)0x7fff001fed5e = t316;
    *(uint8_t*)0x7fff001fed5d = t317;
    *(uint8_t*)0x7fff001fed5c = t318;
    *(uint8_t*)0x7fff001fed5b = t319;
    *(uint8_t*)0x7fff001fed5a = t320;
    *(uint8_t*)0x7fff001fed59 = t321;
    *(uint64_t*)0x7fff001fed58 = v4604;

    // 0x141de763d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t322;
    *(uint8_t*)0x7fff001fedae = t323;
    *(uint8_t*)0x7fff001fedad = t324;
    *(uint8_t*)0x7fff001fedac = t325;
    *(uint8_t*)0x7fff001fedab = t326;
    *(uint8_t*)0x7fff001fedaa = t327;
    *(uint8_t*)0x7fff001feda9 = t328;
    *(uint64_t*)0x7fff001feda8 = v4619;

    // 0x141de764b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t329;
    *(uint8_t*)0x7fff001feda6 = t330;
    *(uint8_t*)0x7fff001feda5 = t331;
    *(uint8_t*)0x7fff001feda4 = t332;
    *(uint8_t*)0x7fff001feda3 = t333;
    *(uint8_t*)0x7fff001feda2 = t334;
    *(uint8_t*)0x7fff001feda1 = t335;
    *(uint64_t*)0x7fff001feda0 = v4632;

    // 0x141de7684: mov qword ptr [r13 + rcx], r8
    *(uint8_t*)0x7fff001ff03f = t336;
    *(uint8_t*)0x7fff001ff03e = t337;
    *(uint8_t*)0x7fff001ff03d = t338;
    *(uint8_t*)0x7fff001ff03c = t339;
    *(uint8_t*)0x7fff001ff03b = t340;
    *(uint8_t*)0x7fff001ff03a = t341;
    *(uint8_t*)0x7fff001ff039 = t342;
    *(uint64_t*)0x7fff001ff038 = v4617;

    // 0x141de769f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x659b43bb2cd9ff9b;

    // 0x141de76d1: mov qword ptr [r11 + r14], rcx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4781;

    // 0x141de76db: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4794;

    // 0x141de7771: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t343;
    *(uint8_t*)0x7fff001fed7e = t344;
    *(uint8_t*)0x7fff001fed7d = t345;
    *(uint8_t*)0x7fff001fed7c = t346;
    *(uint8_t*)0x7fff001fed7b = t347;
    *(uint8_t*)0x7fff001fed7a = t348;
    *(uint8_t*)0x7fff001fed79 = t349;
    *(uint64_t*)0x7fff001fed78 = v4602;

    // 0x141de77cc: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5073;

    // 0x141de77df: and ecx, r9d
    *(bytes<0>*)<sym> = t350;

    // 0x141de77e5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t351;
    *(uint8_t*)0x7fff001fee0e = t352;
    *(uint8_t*)0x7fff001fee0d = t353;
    *(uint8_t*)0x7fff001fee0c = t354;
    *(uint8_t*)0x7fff001fee0b = t355;
    *(uint8_t*)0x7fff001fee0a = t356;
    *(uint8_t*)0x7fff001fee09 = t357;
    *(uint64_t*)0x7fff001fee08 = v5102;

    // 0x141de7818: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t358;
    *(uint8_t*)0x7fff001fed6e = t359;
    *(uint8_t*)0x7fff001fed6d = t360;
    *(uint8_t*)0x7fff001fed6c = t361;
    *(uint8_t*)0x7fff001fed6b = t362;
    *(uint8_t*)0x7fff001fed6a = t363;
    *(uint8_t*)0x7fff001fed69 = t364;
    *(uint64_t*)0x7fff001fed68 = v5173;

    // 0x141de78b1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5356;

    // 0x141de78ce: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x37fc03e55f539c40;

    // 0x141de7914: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdb48a3f311536a7d;

    // 0x141de794c: mov qword ptr [rbx + r11], rcx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v5525;

    // 0x141de7967: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe3d574f40f424fdc;

    // 0x141de7999: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5626;

    // 0x141de79a7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xc9;
    *(uint8_t*)0x7fff001fedb6 = 0xb6;
    *(uint8_t*)0x7fff001fedb5 = 0xd5;
    *(uint8_t*)0x7fff001fedb4 = 0xef;
    *(uint8_t*)0x7fff001fedb3 = 0xc2;
    *(uint8_t*)0x7fff001fedb2 = 0x72;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v5655;

    // 0x141de79b4: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t365;
    *(uint8_t*)0x7fff001fed86 = t366;
    *(uint8_t*)0x7fff001fed85 = t367;
    *(uint8_t*)0x7fff001fed84 = t368;
    *(uint8_t*)0x7fff001fed83 = t369;
    *(uint8_t*)0x7fff001fed82 = t370;
    *(uint8_t*)0x7fff001fed81 = t371;
    *(uint64_t*)0x7fff001fed80 = v5373;

    // 0x141de7a48: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5851;

    // 0x141de7a60: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x536d43a9090f76ae;

    // 0x141de7aa6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x85c5726c40a2fca1;

    // 0x141de7ade: mov dword ptr [r12 + rcx], r14d
    *(uint8_t*)0x7fff001ff023 = t298;
    *(uint8_t*)0x7fff001ff022 = t299;
    *(uint8_t*)0x7fff001ff021 = t300;
    *(uint8_t*)0x7fff001ff020 = t372;
    *(uint32_t*)0x7fff001ff020 = v3965;

    // 0x141de7af8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x67d3035fe5842c6f;

    // 0x141de7b6c: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
    *(uint64_t*)0x7fff001fee20 = v6212;

    // 0x141de7b77: mov eax, r10d
    *(bytes<0>*)<sym> = t380;

    // 0x141de7b7a: and eax, 0x11b2ac
    *(bytes<0>*)<sym> = t381;

    // 0x141de7b7f: add eax, eax
    *(bytes<0>*)<sym> = t382;

    // 0x141de7b86: lea ebx, [r10 + rdx]
    *(bytes<0>*)<sym> = t383;

    // 0x141de7b8f: and ebx, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x141de7b91: neg eax
    *(bytes<0>*)<sym> = t385;

    // 0x141de7b93: add eax, r10d
    *(bytes<0>*)<sym> = t386;

    // 0x141de7b96: add eax, 0x31b2ac
    *(bytes<0>*)<sym> = t387;

    // 0x141de7b9b: and eax, ecx
    *(bytes<0>*)<sym> = t388;

    // 0x141de7bab: and esi, 0x2f6b97
    *(bytes<0>*)<sym> = t389;

    // 0x141de7bb4: cmp ebx, edx
    *(bytes<0>*)<sym> = t390;

    // 0x141de7bbd: cmp eax, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x141de7bc3: add r11d, r13d
    *(bytes<0>*)<sym> = t392;

    // 0x141de7bcb: lea ebx, [r11 + rdx]
    *(bytes<0>*)<sym> = t393;

    // 0x141de7bd2: and r9d, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x141de7bd5: sub ebx, esi
    *(bytes<0>*)<sym> = t395;

    // 0x141de7bd7: sub ebx, r8d
    *(bytes<0>*)<sym> = t396;

    // 0x141de7bda: and ecx, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x141de7bee: and r10d, 0x97c1a
    *(bytes<0>*)<sym> = t398;

    // 0x141de7bf7: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t399;

    // 0x141de7c01: and ebx, r13d
    *(bytes<0>*)<sym> = t400;

    // 0x141de7c07: cmp r9d, edx
    *(bytes<0>*)<sym> = t401;

    // 0x141de7c0e: or r11d, ebx
    *(bytes<0>*)<sym> = t402;

    // 0x141de7c11: add esi, r8d
    *(bytes<0>*)<sym> = t403;

    // 0x141de7c14: neg esi
    *(bytes<0>*)<sym> = t404;

    // 0x141de7c18: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t405;

    // 0x141de7c21: and edx, r8d
    *(bytes<0>*)<sym> = t406;

    // 0x141de7c26: cmp ecx, r9d
    *(bytes<0>*)<sym> = t407;

    // 0x141de7c3f: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6563;

    // 0x141de7c43: or esi, edx
    *(bytes<0>*)<sym> = t408;

    // 0x141de7c45: or esi, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x141de7c48: add r11d, r14d
    *(bytes<0>*)<sym> = t410;

    // 0x141de7c4b: sub r11d, esi
    *(bytes<0>*)<sym> = t411;

    // 0x141de7c5b: add r11d, 0xcbe0d
    *(bytes<0>*)<sym> = t412;

    // 0x141de7c81: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t413;
    *(uint8_t*)0x7fff001fee16 = t414;
    *(uint8_t*)0x7fff001fee15 = t415;
    *(uint8_t*)0x7fff001fee14 = t416;
    *(uint8_t*)0x7fff001fee13 = t417;
    *(uint8_t*)0x7fff001fee12 = t418;
    *(uint8_t*)0x7fff001fee11 = t419;
    *(uint64_t*)0x7fff001fee10 = v6635;

    // 0x141de7cd6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x88;
    *(uint8_t*)0x7fff001fedbe = 0x87;
    *(uint8_t*)0x7fff001fedbd = 0x27;
    *(uint8_t*)0x7fff001fedbc = 0xd8;
    *(uint8_t*)0x7fff001fedbb = 0xd;
    *(uint8_t*)0x7fff001fedba = 0x83;
    *(uint8_t*)0x7fff001fedb9 = 0x19;
    *(uint64_t*)0x7fff001fedb8 = v6779;

    // 0x141de7ceb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t420;
    *(uint8_t*)0x7fff001fedc6 = t421;
    *(uint8_t*)0x7fff001fedc5 = t422;
    *(uint8_t*)0x7fff001fedc4 = t423;
    *(uint8_t*)0x7fff001fedc3 = t424;
    *(uint8_t*)0x7fff001fedc2 = t425;
    *(uint8_t*)0x7fff001fedc1 = t426;
    *(uint64_t*)0x7fff001fedc0 = v6812;

    // 0x141de7d0a: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t427;
    *(uint8_t*)0x7fff001fedce = t428;
    *(uint8_t*)0x7fff001fedcd = t429;
    *(uint8_t*)0x7fff001fedcc = t430;
    *(uint8_t*)0x7fff001fedcb = t431;
    *(uint8_t*)0x7fff001fedca = t432;
    *(uint8_t*)0x7fff001fedc9 = t433;
    *(uint64_t*)0x7fff001fedc8 = v6847;

    // 0x141de7d26: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6882;

    // 0x141de7d42: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t434;
    *(uint8_t*)0x7fff001fedee = t435;
    *(uint8_t*)0x7fff001feded = t436;
    *(uint8_t*)0x7fff001fedec = t437;
    *(uint8_t*)0x7fff001fedeb = t438;
    *(uint8_t*)0x7fff001fedea = t439;
    *(uint8_t*)0x7fff001fede9 = t440;
    *(uint64_t*)0x7fff001fede8 = v6917;

    // 0x141de7d5a: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6950;

    // 0x141de7d93: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t441;
    *(uint8_t*)0x7fff001fee46 = t442;
    *(uint8_t*)0x7fff001fee45 = t443;
    *(uint8_t*)0x7fff001fee44 = t444;
    *(uint8_t*)0x7fff001fee43 = t445;
    *(uint8_t*)0x7fff001fee42 = t446;
    *(uint8_t*)0x7fff001fee41 = t447;
    *(uint64_t*)0x7fff001fee40 = v7040;

    // 0x141de7d97: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t448;
    *(uint8_t*)0x7fff001fee4e = t449;
    *(uint8_t*)0x7fff001fee4d = t450;
    *(uint8_t*)0x7fff001fee4c = t451;
    *(uint8_t*)0x7fff001fee4b = t452;
    *(uint8_t*)0x7fff001fee4a = t453;
    *(uint8_t*)0x7fff001fee49 = t454;
    *(uint64_t*)0x7fff001fee48 = v7030;

    // 0x141de7e9c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t455;
    *(uint8_t*)0x7fff001fee76 = t456;
    *(uint8_t*)0x7fff001fee75 = t457;
    *(uint8_t*)0x7fff001fee74 = t458;
    *(uint8_t*)0x7fff001fee73 = t459;
    *(uint8_t*)0x7fff001fee72 = t460;
    *(uint8_t*)0x7fff001fee71 = t461;
    *(uint64_t*)0x7fff001fee70 = v7368;

    // 0x141de7f5d: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t462;
    *(uint8_t*)0x7fff001fef2e = t463;
    *(uint8_t*)0x7fff001fef2d = t464;
    *(uint8_t*)0x7fff001fef2c = t465;
    *(uint8_t*)0x7fff001fef2b = t466;
    *(uint8_t*)0x7fff001fef2a = t467;
    *(uint8_t*)0x7fff001fef29 = t468;
    *(uint64_t*)0x7fff001fef28 = v7597;

    // 0x141de7fc9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7717;

    // 0x141de8000: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t469;
    *(uint8_t*)0x7fff001fef96 = t470;
    *(uint8_t*)0x7fff001fef95 = t471;
    *(uint8_t*)0x7fff001fef94 = t472;
    *(uint8_t*)0x7fff001fef93 = t473;
    *(uint8_t*)0x7fff001fef92 = t474;
    *(uint8_t*)0x7fff001fef91 = t475;
    *(uint64_t*)0x7fff001fef90 = v7793;

    // 0x141de80b7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t476;
    *(uint8_t*)0x7fff001fefb6 = t477;
    *(uint8_t*)0x7fff001fefb5 = t478;
    *(uint8_t*)0x7fff001fefb4 = t479;
    *(uint8_t*)0x7fff001fefb3 = t480;
    *(uint8_t*)0x7fff001fefb2 = t481;
    *(uint8_t*)0x7fff001fefb1 = t482;
    *(uint64_t*)0x7fff001fefb0 = v8050;

    // 0x141de80f5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t483;
    *(uint8_t*)0x7fff001fefde = t484;
    *(uint8_t*)0x7fff001fefdd = t485;
    *(uint8_t*)0x7fff001fefdc = t486;
    *(uint8_t*)0x7fff001fefdb = t487;
    *(uint8_t*)0x7fff001fefda = t488;
    *(uint8_t*)0x7fff001fefd9 = t489;
    *(uint64_t*)0x7fff001fefd8 = v8115;

    // 0x140471312: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x140471317;

    // 0x14047131f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x140471323;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t490;
    *(uint8_t*)0x7fff001feff6 = t491;
    *(uint8_t*)0x7fff001feff5 = t492;
    *(uint8_t*)0x7fff001feff4 = t493;
    *(uint8_t*)0x7fff001feff3 = t494;
    *(uint8_t*)0x7fff001feff2 = t495;
    *(uint8_t*)0x7fff001feff1 = t496;
    *(uint64_t*)0x7fff001feff0 = v8262;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t497;
    *(uint8_t*)0x7fff001fefee = t498;
    *(uint8_t*)0x7fff001fefed = t499;
    *(uint8_t*)0x7fff001fefec = t500;
    *(uint8_t*)0x7fff001fefeb = t501;
    *(uint8_t*)0x7fff001fefea = t502;
    *(uint8_t*)0x7fff001fefe9 = t503;
    *(uint64_t*)0x7fff001fefe8 = v8238;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t504;
    *(uint8_t*)0x7fff001fefe6 = t505;
    *(uint8_t*)0x7fff001fefe5 = t506;
    *(uint8_t*)0x7fff001fefe4 = t507;
    *(uint8_t*)0x7fff001fefe3 = t508;
    *(uint8_t*)0x7fff001fefe2 = t509;
    *(uint8_t*)0x7fff001fefe1 = t510;
    *(uint64_t*)0x7fff001fefe0 = v8260;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8236;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t511;
    *(uint8_t*)0x7fff001fefd6 = t512;
    *(uint8_t*)0x7fff001fefd5 = t513;
    *(uint8_t*)0x7fff001fefd4 = t514;
    *(uint8_t*)0x7fff001fefd3 = t515;
    *(uint8_t*)0x7fff001fefd2 = t516;
    *(uint8_t*)0x7fff001fefd1 = t517;
    *(uint64_t*)0x7fff001fefd0 = v8246;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t518;
    *(uint8_t*)0x7fff001fefce = t519;
    *(uint8_t*)0x7fff001fefcd = t520;
    *(uint8_t*)0x7fff001fefcc = t521;
    *(uint8_t*)0x7fff001fefcb = t522;
    *(uint8_t*)0x7fff001fefca = t523;
    *(uint8_t*)0x7fff001fefc9 = t524;
    *(uint64_t*)0x7fff001fefc8 = v8278;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t525;
    *(uint8_t*)0x7fff001fefc6 = t526;
    *(uint8_t*)0x7fff001fefc5 = t527;
    *(uint8_t*)0x7fff001fefc4 = t528;
    *(uint8_t*)0x7fff001fefc3 = t529;
    *(uint8_t*)0x7fff001fefc2 = t530;
    *(uint8_t*)0x7fff001fefc1 = t531;
    *(uint64_t*)0x7fff001fefc0 = v8268;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t532;
    *(uint8_t*)0x7fff001fefbe = t533;
    *(uint8_t*)0x7fff001fefbd = t534;
    *(uint8_t*)0x7fff001fefbc = t535;
    *(uint8_t*)0x7fff001fefbb = t536;
    *(uint8_t*)0x7fff001fefba = t537;
    *(uint8_t*)0x7fff001fefb9 = t538;
    *(uint64_t*)0x7fff001fefb8 = v8276;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t539;
    *(uint8_t*)0x7fff001fef16 = t540;
    *(uint8_t*)0x7fff001fef15 = t541;
    *(uint8_t*)0x7fff001fef14 = t542;
    *(uint8_t*)0x7fff001fef13 = t543;
    *(uint8_t*)0x7fff001fef12 = t544;
    *(uint8_t*)0x7fff001fef11 = t545;
    *(uint64_t*)0x7fff001fef10 = v8282;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t546;
    *(uint8_t*)0xc7ac146427047829 = t546;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t547;
    *(uint8_t*)0xc7ac146427047829 = t547;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t548;
    *(uint8_t*)0xc7ac146427047829 = t548;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t549;
    *(uint8_t*)0xc7ac146427047829 = t549;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t550;
    *(uint8_t*)0xc7ac146427047829 = t550;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t551;
    *(uint8_t*)0xc7ac146427047829 = t551;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t552;
    *(uint8_t*)0xc7ac146427047829 = t552;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t553;
    *(uint8_t*)0xc7ac146427047829 = t553;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t554;
    *(uint8_t*)0xc7ac146427047829 = t554;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t555;
    *(uint8_t*)0xc7ac146427047829 = t555;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t556;
    *(uint8_t*)0xc7ac146427047829 = t556;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t557;
    *(uint8_t*)0xc7ac146427047829 = t557;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t558;
    *(uint8_t*)0xc7ac146427047829 = t558;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t559;
    *(uint8_t*)0xc7ac146427047829 = t559;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t560;
    *(uint8_t*)0xc7ac146427047829 = t560;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t561;
    *(uint8_t*)0xc7ac146427047829 = t561;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t562;
    *(uint8_t*)0xc7ac146427047829 = t562;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t563;
    *(uint8_t*)0xc7ac146427047829 = t563;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t564;
    *(uint8_t*)0xc7ac146427047829 = t564;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t565;
    *(uint8_t*)0xc7ac146427047829 = t565;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t566;
    *(uint8_t*)0xc7ac146427047829 = t566;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t567;
    *(uint8_t*)0xc7ac146427047829 = t567;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t568;
    *(uint8_t*)0xc7ac146427047829 = t568;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t569;
    *(uint8_t*)0xc7ac146427047829 = t569;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t570;
    *(uint8_t*)0xc7ac146427047829 = t570;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t571;
    *(uint8_t*)0xc7ac146427047829 = t571;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t572;
    *(uint8_t*)0xc7ac146427047829 = t572;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t573;
    *(uint8_t*)0xc7ac146427047829 = t573;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t574;
    *(uint8_t*)0xc7ac146427047829 = t574;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t575;
    *(uint8_t*)0xc7ac146427047829 = t575;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t576;
    *(uint8_t*)0xc7ac146427047829 = t576;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t577;
    *(uint8_t*)0xc7ac146427047829 = t577;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t578;
    *(uint8_t*)0xc7ac146427047829 = t578;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t579;
    *(uint8_t*)0xc7ac146427047829 = t579;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t580;
    *(uint8_t*)0xc7ac146427047829 = t580;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t581;
    *(uint8_t*)0xc7ac146427047829 = t581;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t582;
    *(uint8_t*)0xc7ac146427047829 = t582;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t583;
    *(uint8_t*)0xc7ac146427047829 = t583;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t584;
    *(uint8_t*)0xc7ac146427047829 = t584;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t585;
    *(uint8_t*)0xc7ac146427047829 = t585;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t586;
    *(uint8_t*)0xc7ac146427047829 = t586;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t587;
    *(uint8_t*)0xc7ac146427047829 = t587;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t588;
    *(uint8_t*)0xc7ac146427047829 = t588;
```
