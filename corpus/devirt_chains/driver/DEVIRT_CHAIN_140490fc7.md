# Devirtualized pseudocode — chain driver_140490fc7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140490fc7` |
| seed | `0xe7531eb3c3ab49e1` |
| insns_emulated | `3932` |
| expected_insns | `1030` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xea233464a2156938` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 956 |
| raw mem_writes | 6903 |
| stmts after lifting | 2263 |
| constant-only writes before fold | 1382 |
| constant-only writes after fold  | 1382 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 719 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.29 |

## Final register state (meta.final_regs)

```
   rax = 0xea233464a2155308
   rcx = 0x14032df60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xea233464a215693a
```

## CSE common sub-expressions

```
    t1 = (v2975 ^ v2403)
    t2 = (v5171 ^ v5169)
    t3 = (v5173 * v5169)
    t4 = (v5184 >> 0x3c)
    t5 = (v5193 >> 0x20)
    t6 = (v5195 >> (zext<64>(extract<7:0>(v5186)) & 0x3f))
    t7 = (v5211 ^ v5209)
    t8 = (v5215 * v5209)
    t9 = (v5226 >> 0x3c)
   t10 = (v5235 >> 0x20)
   t11 = (v5237 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
   t12 = (v5202 ^ v5180)
   t13 = (v5251 * v5169)
   t14 = (v5244 ^ v5222)
   t15 = (v5262 * v5209)
   t16 = (v5258 ^ v5269)
   t17 = concat(0x0, ((v5337 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v5341)
   t19 = (v5355 ^ v5351)
   t20 = (v5357 * v5351)
   t21 = (v5368 >> 0x3c)
   t22 = (v5377 >> 0x20)
   t23 = (v5379 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
   t24 = (v5386 ^ v5364)
   t25 = (v5393 * v5351)
   t26 = zext<?>(v5406)
   t27 = (v5400 ^ v5269)
   t28 = concat(0x0, ((v5436 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v5440)
   t30 = (v5452 ^ v5450)
   t31 = (v5465 * v5450)
   t32 = (v5476 >> 0x3c)
   t33 = (v5485 >> 0x20)
   t34 = (v5487 >> (zext<64>(extract<7:0>(v5478)) & 0x3f))
   t35 = (v5494 ^ v5472)
   t36 = (v5501 * v5450)
   t37 = (v5508 ^ v5269)
   t38 = concat(0x0, ((v5534 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5538)
   t40 = (v5550 ^ v5548)
   t41 = (v5552 * v5548)
   t42 = (v5563 >> 0x3c)
   t43 = (v5572 >> 0x20)
   t44 = (v5574 >> (zext<64>(extract<7:0>(v5565)) & 0x3f))
   t45 = zext<?>(v5590)
   t46 = zext<?>(v5598)
   t47 = (v5581 ^ v5559)
   t48 = (v5619 * v5548)
   t49 = (v5626 ^ v5269)
   t50 = (v5648 - v5161)
   t51 = (v5650 - v5313)
   t52 = (v5719 + v5669)
   t53 = (v5721 * v5606)
   t54 = (v5313 + v5791)
   t55 = (v5806 + v5161)
   t56 = (v5816 - v5808)
   t57 = (v6177 - v5791)
   t58 = (v6185 - v5839)
   t59 = (v6201 + v6193)
   t60 = (v5808 + v4549)
   t61 = (v6211 + v5839)
   t62 = (v6219 + v6233)
   t63 = -(v6282)
   t64 = (v6315 + v6294)
   t65 = (v6340 + v6294)
   t66 = (v6284 + v6380)
   t67 = -(v6380)
   t68 = (v6348 - v6380)
   t69 = (v6410 | v6412)
   t70 = (v6432 * v6414)
   t71 = (v6400 - v6434)
   t72 = (v6446 + v6438)
   t73 = (v6384 + v6434)
   t74 = (v6392 - v6434)
   t75 = (v6456 + v6474)
   t76 = (v6464 - v6474)
   t77 = (v6670 | v6663)
   t78 = concat(extract<63:8>(v6511), 0x1)
   t79 = concat(extract<63:8>(v6511), 0x0)
   t80 = (v6646 * v6737)
   t81 = (v6796 | v6654)
   t82 = (v6810 | v6803)
   t83 = (v6826 * v6824)
   t84 = (v6832 + v6828)
   t85 = (v6834 * v2792)
   t86 = -(v6894)
   t87 = (v6930 + v6960)
   t88 = -(v6960)
   t89 = (v6972 * v6672)
   t90 = (v6980 + v6964)
   t91 = (v7005 * v4592)
   t92 = (v7007 + v7013)
   t93 = (v7155 * v6414)
   t94 = (v7147 - v7157)
   t95 = (v7161 + v4029)
   t96 = (v7139 + v7157)
   t97 = (v7123 - v7157)
   t98 = (v7177 + v7193)
   t99 = (v7185 - v7193)
  t100 = (v7013 + v4592)
  t101 = (v7251 * v7244)
  t102 = (v7273 + v7259)
  t103 = (v7302 - v7300)
  t104 = (v7304 * v6737)
  t105 = (v7312 + v7300)
  t106 = zext<?>(v7360)
  t107 = zext<?>(v7363)
  t108 = zext<?>(v7371)
  t109 = zext<?>(v7374)
  t110 = zext<?>(v7382)
  t111 = (v7408 + v5630)
  t112 = zext<?>(v7434)
  t113 = zext<?>(v7437)
  t114 = zext<?>(v7446)
  t115 = (v7416 >> 0x20)
  t116 = zext<?>(v7483)
  t117 = zext<?>(v7492)
  t118 = zext<?>(v7501)
  t119 = zext<?>(v7506)
  t120 = zext<?>(v7511)
  t121 = zext<?>(v7621)
  t122 = zext<?>(v7636)
  t123 = zext<?>(v7645)
  t124 = zext<?>(v7721)
  t125 = zext<?>(v7741)
  t126 = zext<?>(v7750)
  t127 = zext<?>(v7780)
  t128 = zext<?>(v7789)
  t129 = zext<?>(v7805)
  t130 = zext<?>(v7814)
  t131 = (v7905 * v6414)
  t132 = (v7895 - v7913)
  t133 = (v7925 + v7917)
  t134 = (v7917 - v7935)
  t135 = (v7947 + v7939)
  t136 = (v7949 + 0x16f6c)
  t137 = (v7979 + v7913)
  t138 = (v7987 + v7935)
  t139 = (v8011 + v8003)
  t140 = (v8013 + v6243)
  t141 = extract<63:56>(v2048)
  t142 = extract<55:48>(v2048)
  t143 = extract<47:40>(v2048)
  t144 = extract<39:32>(v2048)
  t145 = extract<31:24>(v2048)
  t146 = extract<23:16>(v2048)
  t147 = extract<15:8>(v2048)
  t148 = extract<63:56>(v2050)
  t149 = extract<55:48>(v2050)
  t150 = extract<47:40>(v2050)
  t151 = extract<39:32>(v2050)
  t152 = extract<31:24>(v2050)
  t153 = extract<23:16>(v2050)
  t154 = extract<15:8>(v2050)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2058)
  t163 = extract<55:48>(v2058)
  t164 = extract<47:40>(v2058)
  t165 = extract<39:32>(v2058)
  t166 = extract<31:24>(v2058)
  t167 = extract<23:16>(v2058)
  t168 = extract<15:8>(v2058)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2051)
  t177 = extract<55:48>(v2051)
  t178 = extract<47:40>(v2051)
  t179 = extract<39:32>(v2051)
  t180 = extract<31:24>(v2051)
  t181 = extract<23:16>(v2051)
  t182 = extract<15:8>(v2051)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2057)
  t198 = extract<55:48>(v2057)
  t199 = extract<47:40>(v2057)
  t200 = extract<39:32>(v2057)
  t201 = extract<31:24>(v2057)
  t202 = extract<23:16>(v2057)
  t203 = extract<15:8>(v2057)
  t204 = extract<63:56>(v2403)
  t205 = extract<55:48>(v2403)
  t206 = extract<47:40>(v2403)
  t207 = extract<39:32>(v2403)
  t208 = extract<31:24>(v2403)
  t209 = extract<23:16>(v2403)
  t210 = extract<15:8>(v2403)
  t211 = extract<63:56>(v2059)
  t212 = extract<55:48>(v2059)
  t213 = extract<47:40>(v2059)
  t214 = extract<39:32>(v2059)
  t215 = extract<31:24>(v2059)
  t216 = extract<23:16>(v2059)
  t217 = extract<15:8>(v2059)
  t218 = extract<63:56>(v2049)
  t219 = extract<55:48>(v2049)
  t220 = extract<47:40>(v2049)
  t221 = extract<39:32>(v2049)
  t222 = extract<31:24>(v2049)
  t223 = extract<23:16>(v2049)
  t224 = extract<15:8>(v2049)
  t225 = extract<63:56>(v3279)
  t226 = extract<55:48>(v3279)
  t227 = extract<47:40>(v3279)
  t228 = extract<39:32>(v3279)
  t229 = extract<31:24>(v3279)
  t230 = extract<23:16>(v3279)
  t231 = extract<15:8>(v3279)
  t232 = extract<63:56>(v4562)
  t233 = extract<55:48>(v4562)
  t234 = extract<47:40>(v4562)
  t235 = extract<39:32>(v4562)
  t236 = extract<31:24>(v4562)
  t237 = extract<23:16>(v4562)
  t238 = extract<15:8>(v4562)
  t239 = extract<63:56>(v4575)
  t240 = extract<55:48>(v4575)
  t241 = extract<47:40>(v4575)
  t242 = extract<39:32>(v4575)
  t243 = extract<31:24>(v4575)
  t244 = extract<23:16>(v4575)
  t245 = extract<15:8>(v4575)
  t246 = extract<63:56>(v4592)
  t247 = extract<55:48>(v4592)
  t248 = extract<47:40>(v4592)
  t249 = extract<39:32>(v4592)
  t250 = extract<31:24>(v4592)
  t251 = extract<23:16>(v4592)
  t252 = extract<15:8>(v4592)
  t253 = extract<63:56>(v4605)
  t254 = extract<55:48>(v4605)
  t255 = extract<47:40>(v4605)
  t256 = extract<39:32>(v4605)
  t257 = extract<31:24>(v4605)
  t258 = extract<23:16>(v4605)
  t259 = extract<15:8>(v4605)
  t260 = extract<63:56>(v4588)
  t261 = extract<55:48>(v4588)
  t262 = extract<47:40>(v4588)
  t263 = extract<39:32>(v4588)
  t264 = extract<31:24>(v4588)
  t265 = extract<23:16>(v4588)
  t266 = extract<15:8>(v4588)
  t267 = (v5315 - v5322)
  t268 = extract<31:0>(v5339)
  t269 = ((v5337 == 1) ? 0x1 : 0x0)
  t270 = (v5341 & 0x1)
  t271 = (v5414 - v5421)
  t272 = extract<31:0>(v5438)
  t273 = ((v5436 == 1) ? 0x1 : 0x0)
  t274 = extract<63:56>(v5353)
  t275 = extract<55:48>(v5353)
  t276 = extract<47:40>(v5353)
  t277 = extract<39:32>(v5353)
  t278 = extract<31:24>(v5353)
  t279 = extract<23:16>(v5353)
  t280 = extract<15:8>(v5353)
  t281 = (v5512 - v5519)
  t282 = extract<31:0>(v5536)
  t283 = ((v5534 == 1) ? 0x1 : 0x0)
  t284 = (v5440 & v5538)
  t285 = (v5590 & v5406)
  t286 = extract<63:56>(v5599)
  t287 = extract<55:48>(v5599)
  t288 = extract<47:40>(v5599)
  t289 = extract<39:32>(v5599)
  t290 = extract<31:24>(v5598)
  t291 = extract<23:16>(v5598)
  t292 = extract<15:8>(v5598)
  t293 = extract<63:56>(v5630)
  t294 = extract<55:48>(v5630)
  t295 = extract<47:40>(v5630)
  t296 = extract<39:32>(v5630)
  t297 = extract<31:24>(v5630)
  t298 = extract<23:16>(v5630)
  t299 = extract<15:8>(v5630)
  t300 = extract<63:56>(v6243)
  t301 = extract<55:48>(v6243)
  t302 = extract<47:40>(v6243)
  t303 = extract<39:32>(v6243)
  t304 = extract<31:24>(v6243)
  t305 = extract<23:16>(v6243)
  t306 = extract<15:8>(v6243)
  t307 = extract<63:56>(v6414)
  t308 = extract<55:48>(v6414)
  t309 = extract<47:40>(v6414)
  t310 = extract<39:32>(v6414)
  t311 = extract<31:24>(v6414)
  t312 = extract<23:16>(v6414)
  t313 = extract<15:8>(v6414)
  t314 = extract<63:56>(v6511)
  t315 = extract<55:48>(v6511)
  t316 = extract<47:40>(v6511)
  t317 = extract<39:32>(v6511)
  t318 = extract<31:24>(v6511)
  t319 = extract<23:16>(v6511)
  t320 = extract<15:8>(v6511)
  t321 = extract<63:56>(v6737)
  t322 = extract<55:48>(v6737)
  t323 = extract<47:40>(v6737)
  t324 = extract<39:32>(v6737)
  t325 = extract<31:24>(v6737)
  t326 = extract<23:16>(v6737)
  t327 = extract<15:8>(v6737)
  t328 = extract<63:56>(v6759)
  t329 = extract<55:48>(v6759)
  t330 = extract<47:40>(v6759)
  t331 = extract<39:32>(v6759)
  t332 = extract<31:24>(v6759)
  t333 = extract<23:16>(v6759)
  t334 = extract<15:8>(v6759)
  t335 = extract<63:56>(v6842)
  t336 = extract<55:48>(v6842)
  t337 = extract<47:40>(v6842)
  t338 = extract<39:32>(v6842)
  t339 = extract<31:24>(v6842)
  t340 = extract<23:16>(v6842)
  t341 = extract<15:8>(v6842)
  t342 = extract<63:56>(v6984)
  t343 = extract<55:48>(v6984)
  t344 = extract<47:40>(v6984)
  t345 = extract<39:32>(v6984)
  t346 = extract<31:24>(v6984)
  t347 = extract<23:16>(v6984)
  t348 = extract<15:8>(v6984)
  t349 = extract<63:56>(v7217)
  t350 = extract<55:48>(v7217)
  t351 = extract<47:40>(v7217)
  t352 = extract<39:32>(v7217)
  t353 = extract<31:24>(v7217)
  t354 = extract<23:16>(v7217)
  t355 = extract<15:8>(v7217)
  t356 = extract<63:56>(v7281)
  t357 = extract<55:48>(v7281)
  t358 = extract<47:40>(v7281)
  t359 = extract<39:32>(v7281)
  t360 = extract<31:24>(v7281)
  t361 = extract<23:16>(v7281)
  t362 = extract<15:8>(v7281)
  t363 = extract<63:56>(v7316)
  t364 = extract<55:48>(v7316)
  t365 = extract<47:40>(v7316)
  t366 = extract<39:32>(v7316)
  t367 = extract<31:24>(v7316)
  t368 = extract<23:16>(v7316)
  t369 = extract<15:8>(v7316)
  t370 = (v7360 & 0x1)
  t371 = (v7371 & extract<31:0>(v5438))
  t372 = (v7374 & v7363)
  t373 = extract<31:0>(v7416)
  t374 = (v7434 - 0x8c45cda6)
  t375 = (v7437 + 0x4c069f82)
  t376 = (extract<31:0>(v7476) - 0xec42ed10)
  t377 = (v7483 + 0xec42ed0f)
  t378 = (v7446 * v7382)
  t379 = (v7492 * v7382)
  t380 = (v7382 | 0x1)
  t381 = (0x2dcaeaa5 * v7511)
  t382 = (0x7912447f + v7621)
  t383 = (0x79a7742 - v7621)
  t384 = extract<31:24>(v7636)
  t385 = extract<23:16>(v7636)
  t386 = extract<15:8>(v7636)
  t387 = (0x6bf6cf0f * v7511)
  t388 = (0xc689a36c + v7721)
  t389 = (0xd1d996fc - v7721)
  t390 = extract<31:24>(v7741)
  t391 = extract<23:16>(v7741)
  t392 = extract<15:8>(v7741)
  t393 = extract<7:0>(v7741)
  t394 = (0x8c45cda6 + v7501)
  t395 = (v7780 + 0xb3f9607e)
  t396 = extract<31:24>(v7789)
  t397 = extract<23:16>(v7789)
  t398 = extract<15:8>(v7789)
  t399 = extract<7:0>(v7789)
  t400 = (0xec42ed10 + v7506)
  t401 = (v7805 + 0x13bd12f1)
  t402 = extract<31:24>(v7814)
  t403 = extract<23:16>(v7814)
  t404 = extract<15:8>(v7814)
  t405 = extract<7:0>(v7814)
  t406 = extract<7:0>(v8087)
  t407 = (0x2 * extract<7:0>(v8087))
  t408 = (0x3 * extract<7:0>(v8087))
  t409 = (0x4 * extract<7:0>(v8087))
  t410 = (0x5 * extract<7:0>(v8087))
  t411 = (0x6 * extract<7:0>(v8087))
  t412 = (0x7 * extract<7:0>(v8087))
  t413 = (0x8 * extract<7:0>(v8087))
  t414 = (0x9 * extract<7:0>(v8087))
  t415 = (0xa * extract<7:0>(v8087))
  t416 = (0xb * extract<7:0>(v8087))
  t417 = (0xc * extract<7:0>(v8087))
  t418 = (0xd * extract<7:0>(v8087))
  t419 = (0xe * extract<7:0>(v8087))
  t420 = (0xf * extract<7:0>(v8087))
  t421 = (0x10 * extract<7:0>(v8087))
  t422 = (0x11 * extract<7:0>(v8087))
  t423 = (0x12 * extract<7:0>(v8087))
  t424 = (0x13 * extract<7:0>(v8087))
  t425 = (0x14 * extract<7:0>(v8087))
  t426 = (0x15 * extract<7:0>(v8087))
  t427 = (0x16 * extract<7:0>(v8087))
  t428 = (0x17 * extract<7:0>(v8087))
  t429 = (0x18 * extract<7:0>(v8087))
  t430 = (0x19 * extract<7:0>(v8087))
  t431 = (0x1a * extract<7:0>(v8087))
  t432 = (0x1b * extract<7:0>(v8087))
  t433 = (0x1c * extract<7:0>(v8087))
  t434 = (0x1d * extract<7:0>(v8087))
  t435 = (0x1e * extract<7:0>(v8087))
  t436 = (0x1f * extract<7:0>(v8087))
  t437 = (0x20 * extract<7:0>(v8087))
  t438 = (0x21 * extract<7:0>(v8087))
  t439 = (0x22 * extract<7:0>(v8087))
  t440 = (0x23 * extract<7:0>(v8087))
  t441 = (0x24 * extract<7:0>(v8087))
  t442 = (0x25 * extract<7:0>(v8087))
  t443 = (0x26 * extract<7:0>(v8087))
  t444 = (0x27 * extract<7:0>(v8087))
  t445 = (0x28 * extract<7:0>(v8087))
  t446 = (0x29 * extract<7:0>(v8087))
  t447 = (0x2a * extract<7:0>(v8087))
  t448 = (0x2b * extract<7:0>(v8087))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ed4d5b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14110e5d2: mov rbp, rsp
    rbp = v2770;

    // 0x14110e5dc: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14110e5e4: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14110e5ec: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14110e64b: mov rax, rdi
    rax = v2884;

    // 0x14110e661: imul rdx, rcx
    rdx = v2906;

    // 0x14110e68d: mov r8, rdx
    r8 = v2967;

    // 0x14110e6a0: mov rax, rdi
    rax = v2986;

    // 0x14110e6b3: imul rdx, rcx
    rdx = v3006;

    // 0x14110e6ce: mov rax, rdi
    rax = v2986;

    // 0x14110e6e1: imul rdx, rcx
    rdx = v3066;

    // 0x14110e71d: mov rax, rdi
    rax = v2986;

    // 0x14110e730: imul rdx, rcx
    rdx = v3164;

    // 0x14110e783: xor r8, qword ptr [r12 + 0x150]
    r8 = t1;

    // 0x14110e792: imul rax, rcx
    rax = v3271;

    // 0x14110e7a8: mov rsi, rdx
    rsi = v3318;

    // 0x14110e7bc: mov rdi, r9
    rdi = v2796;

    // 0x14110e7df: imul rdx, rsi
    rdx = v3373;

    // 0x14110e7ed: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14110e7fe: mov rcx, r14
    rcx = v3420;

    // 0x14110e81d: mov rcx, r9
    rcx = v3473;

    // 0x14110e82b: mov r11, rdx
    r11 = v3486;

    // 0x14110e832: add r11, rax
    r11 = v3458;

    // 0x14110e835: mov r13, r11
    r13 = v3499;

    // 0x14110e838: add r11, rcx
    r11 = v3479;

    // 0x14110e885: mov rcx, r11
    rcx = v3509;

    // 0x14110e8cc: mov r14, qword ptr [rbp - 0x70]
    r14 = v3420;

    // 0x14110e8ec: mov rax, r8
    rax = v3546;

    // 0x14110e985: mov rax, rcx
    rax = v4029;

    // 0x14110e9a5: imul rcx, qword ptr [rbp - 0x80]
    rcx = v4067;

    // 0x14110e9be: mov r8, qword ptr [rbp - 0x70]
    r8 = v3420;

    // 0x14110e9c2: mov rax, r8
    rax = v4110;

    // 0x14110e9c5: xor rax, rdx
    rax = v4108;

    // 0x14110e9cc: mov rcx, rax
    rcx = v4121;

    // 0x14110e9d3: mov rsi, rax
    rsi = v4121;

    // 0x14110e9e0: mov r9, rsi
    r9 = v4150;

    // 0x14110e9ed: mov rdi, r8
    rdi = v4110;

    // 0x14110e9f0: mov r10, r8
    r10 = v4110;

    // 0x14110e9f3: xor rdi, rsi
    rdi = v4159;

    // 0x14110e9fa: mov rcx, rdi
    rcx = v4172;

    // 0x14110ea01: mov rax, rdi
    rax = v4172;

    // 0x14110ea08: shr rax, cl
    rax = v4187;

    // 0x14110ea20: mov rsi, r8
    rsi = v4110;

    // 0x14110ea23: xor rsi, rdx
    rsi = v4216;

    // 0x14110ea2a: mov rcx, rsi
    rcx = v4227;

    // 0x14110ea31: mov rdi, rsi
    rdi = v4227;

    // 0x14110ea8d: mov rsi, r10
    rsi = v4163;

    // 0x14110ea90: xor rsi, rdx
    rsi = v4350;

    // 0x14110ea97: mov rcx, rsi
    rcx = v4361;

    // 0x14110ea9e: mov rdi, rsi
    rdi = v4361;

    // 0x14110eae4: mov rsi, r10
    rsi = v4163;

    // 0x14110eae7: xor rsi, rdx
    rsi = v4456;

    // 0x14110eaee: mov rcx, rsi
    rcx = v4467;

    // 0x14110eaf5: mov rdi, rsi
    rdi = v4467;

    // 0x14110eb20: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x14110eb24: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14110eb2b: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14110eb33: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14110eb3e: mov rdi, qword ptr [rax + 0x50]
    rdi = v2054;

    // 0x14110eb42: mov r15, qword ptr [rax + 0xe8]
    r15 = v2051;

    // 0x14110eb49: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14110eb57: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14110eb6f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2937;

    // 0x14110eb9b: mov rsi, r10
    rsi = v4163;

    // 0x14110eb9e: mov r9, r10
    r9 = v4163;

    // 0x14110eba1: xor r9, rdx
    r9 = v4659;

    // 0x14110eba8: mov rcx, r9
    rcx = v4672;

    // 0x14110ebaf: mov rax, r9
    rax = v4672;

    // 0x14110ebb6: shr rax, cl
    rax = v4687;

    // 0x14110ebc3: mov r11, rsi
    r11 = v4661;

    // 0x14110ebc6: mov r12, rsi
    r12 = v4661;

    // 0x14110ebc9: xor r11, r10
    r11 = v4701;

    // 0x14110ebd0: mov rcx, r11
    rcx = v4714;

    // 0x14110ebd7: mov rsi, r11
    rsi = v4714;

    // 0x14110ebff: mov r10, rcx
    r10 = v4774;

    // 0x14110ec13: mov rdx, r12
    rdx = v4705;

    // 0x14110ec16: xor rdx, rax
    rdx = v4794;

    // 0x14110ec1d: mov rcx, rdx
    rcx = v4805;

    // 0x14110ec24: mov r9, rdx
    r9 = v4805;

    // 0x14110ec5a: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2796;

    // 0x14110ec7e: sub rax, r8
    rax = v4920;

    // 0x14110ec81: imul rax, rcx
    rax = v4922;

    // 0x14110ec85: mov rcx, r10
    rcx = v4781;

    // 0x14110ec98: mov r10, r12
    r10 = v4705;

    // 0x14110ec9b: xor r10, r9
    r10 = v4945;

    // 0x14110eca2: mov rcx, r10
    rcx = v4956;

    // 0x14110eca9: mov r11, r10
    r11 = v4956;

    // 0x14110ecbd: mov r13, qword ptr [rbp - 8]
    r13 = v3026;

    // 0x14110ecf5: mov r10, rdx
    r10 = v5053;

    // 0x14110ed06: mov rdi, r12
    rdi = v4705;

    // 0x14110ed09: xor rdi, rdx
    rdi = v5073;

    // 0x14110ed10: mov rcx, rdi
    rcx = v5084;

    // 0x14110ed17: mov r9, rdi
    r9 = v5084;

    // 0x14110ed2b: add rax, r8
    rax = v4930;

    // 0x14110ed42: add r13, rax
    r13 = v5131;

    // 0x14110ed4f: mov r8, r15
    r8 = v4590;

    // 0x14110ed52: xor r8, rsi
    r8 = t2;

    // 0x14110ed55: imul r8, rsi
    r8 = t3;

    // 0x14110ed59: mov rcx, r8
    rcx = v5180;

    // 0x14110ed5c: shr rcx, 0x3c
    rcx = t4;

    // 0x14110ed60: mov rdx, r8
    rdx = v5180;

    // 0x14110ed63: shr rdx, 0x20
    rdx = t5;

    // 0x14110ed67: shr rdx, cl
    rdx = t6;

    // 0x14110ed74: mov r10, r15
    r10 = v4590;

    // 0x14110ed77: mov rdi, r15
    rdi = v4590;

    // 0x14110ed7a: xor r10, r9
    r10 = t7;

    // 0x14110ed7d: imul r10, r9
    r10 = t8;

    // 0x14110ed81: mov rcx, r10
    rcx = v5222;

    // 0x14110ed84: shr rcx, 0x3c
    rcx = t9;

    // 0x14110ed88: mov rax, r10
    rax = v5222;

    // 0x14110ed8b: shr rax, 0x20
    rax = t10;

    // 0x14110ed8f: shr rax, cl
    rax = t11;

    // 0x14110ed92: xor rdx, r8
    rdx = t12;

    // 0x14110ed95: imul rdx, rsi
    rdx = t13;

    // 0x14110ed99: xor rax, r10
    rax = t14;

    // 0x14110ed9c: imul rax, r9
    rax = t15;

    // 0x14110eda9: mov r14, rbx
    r14 = v4894;

    // 0x14110edc3: imul rsi, rcx
    rsi = v5288;

    // 0x14110edc7: mov r15, rsi
    r15 = v5309;

    // 0x14110edca: xor rdx, rax
    rdx = t16;

    // 0x14110eddc: sete sil
    rsi = t17;

    // 0x14110ede0: mov ebx, esi
    rbx = t18;

    // 0x14110edf2: mov r9, rdi
    r9 = v5213;

    // 0x14110edf5: mov rsi, rdi
    rsi = v5213;

    // 0x14110edf8: xor rsi, rdx
    rsi = t19;

    // 0x14110edfb: imul rsi, rdx
    rsi = t20;

    // 0x14110edff: mov rcx, rsi
    rcx = v5364;

    // 0x14110ee02: shr rcx, 0x3c
    rcx = t21;

    // 0x14110ee06: mov r8, rsi
    r8 = v5364;

    // 0x14110ee09: shr r8, 0x20
    r8 = t22;

    // 0x14110ee0d: shr r8, cl
    r8 = t23;

    // 0x14110ee10: xor r8, rsi
    r8 = t24;

    // 0x14110ee13: imul r8, rdx
    r8 = t25;

    // 0x14110ee17: mov edx, ebx
    rdx = t18;

    // 0x14110ee19: and edx, r10d
    rdx = t26;

    // 0x14110ee1c: xor r8, rax
    r8 = t27;

    // 0x14110ee2e: sete sil
    rsi = t28;

    // 0x14110ee32: mov edi, esi
    rdi = t29;

    // 0x14110ee44: mov r8, r9
    r8 = v5353;

    // 0x14110ee4e: xor r8, rsi
    r8 = t30;

    // 0x14110ee51: imul r8, rsi
    r8 = t31;

    // 0x14110ee55: mov rcx, r8
    rcx = v5472;

    // 0x14110ee58: shr rcx, 0x3c
    rcx = t32;

    // 0x14110ee5c: mov r10, r8
    r10 = v5472;

    // 0x14110ee5f: shr r10, 0x20
    r10 = t33;

    // 0x14110ee63: shr r10, cl
    r10 = t34;

    // 0x14110ee66: xor r10, r8
    r10 = t35;

    // 0x14110ee69: imul r10, rsi
    r10 = t36;

    // 0x14110ee6d: xor r10, rax
    r10 = t37;

    // 0x14110ee7f: sete sil
    rsi = t38;

    // 0x14110ee83: mov r8d, esi
    r8 = t39;

    // 0x14110ee96: mov r10, r9
    r10 = v5353;

    // 0x14110ee99: xor r10, rsi
    r10 = t40;

    // 0x14110ee9c: imul r10, rsi
    r10 = t41;

    // 0x14110eea0: mov rcx, r10
    rcx = v5559;

    // 0x14110eea3: shr rcx, 0x3c
    rcx = t42;

    // 0x14110eea7: mov r11, r10
    r11 = v5559;

    // 0x14110eeaa: shr r11, 0x20
    r11 = t43;

    // 0x14110eeae: shr r11, cl
    r11 = t44;

    // 0x14110eeb1: mov ecx, edi
    rcx = t29;

    // 0x14110eeb3: and ecx, r8d
    rcx = t45;

    // 0x14110eeb6: and ecx, edx
    rcx = t46;

    // 0x14110eeb8: mov r8, rcx
    r8 = v5599;

    // 0x14110eec2: xor r11, r10
    r11 = t47;

    // 0x14110eec5: imul r11, rsi
    r11 = t48;

    // 0x14110eec9: xor r11, rax
    r11 = t49;

    // 0x14110eed3: mov rdx, r11
    rdx = v5630;

    // 0x14110eed6: sub rdx, r13
    rdx = t50;

    // 0x14110eedd: sub rdx, r15
    rdx = t51;

    // 0x14110eeea: mov rsi, r12
    rsi = v4705;

    // 0x14110eeed: mov r11, r12
    r11 = v4705;

    // 0x14110eef0: xor r11, r10
    r11 = v5677;

    // 0x14110eef7: mov rcx, r11
    rcx = v5690;

    // 0x14110eefe: mov rax, r11
    rax = v5690;

    // 0x14110ef12: add rdi, rdx
    rdi = t52;

    // 0x14110ef26: mov r10, r12
    r10 = v4705;

    // 0x14110ef29: xor r10, rdx
    r10 = v5740;

    // 0x14110ef30: mov rcx, r10
    rcx = v5751;

    // 0x14110ef37: mov r11, r10
    r11 = v5751;

    // 0x14110ef48: imul rdi, r8
    rdi = t53;

    // 0x14110ef4c: mov r8, qword ptr [rbp - 0x80]
    r8 = v3318;

    // 0x14110ef56: lea rbx, [r15 + rdi]
    rbx = t54;

    // 0x14110ef5a: add rbx, r13
    rbx = t55;

    // 0x14110ef67: sub r9, rbx
    r9 = t56;

    // 0x14110ef71: imul r9, rcx
    r9 = v5818;

    // 0x14110ef9a: mov r11, r12
    r11 = v4705;

    // 0x14110ef9d: xor r11, r10
    r11 = v5876;

    // 0x14110efa4: mov rcx, r11
    rcx = v5887;

    // 0x14110efab: mov r14, r11
    r14 = v5887;

    // 0x14110efbf: mov r15, qword ptr [rbp - 0x48]
    r15 = v3086;

    // 0x14110efc3: mov r12, qword ptr [rbp - 0x40]
    r12 = v3124;

    // 0x14110effd: mov r14, rsi
    r14 = v5679;

    // 0x14110f000: xor r14, r11
    r14 = v5986;

    // 0x14110f007: mov rcx, r14
    rcx = v5997;

    // 0x14110f00e: mov r12, r14
    r12 = v5997;

    // 0x14110f022: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3233;

    // 0x14110f029: mov r15, qword ptr [rbp - 0x18]
    r15 = v3195;

    // 0x14110f05e: mov r8, rcx
    r8 = v6091;

    // 0x14110f06b: xor rsi, r10
    rsi = v6100;

    // 0x14110f072: mov rcx, rsi
    rcx = v6109;

    // 0x14110f079: mov rdx, rsi
    rdx = v6109;

    // 0x14110f094: mov rax, rdx
    rax = v6149;

    // 0x14110f09e: sub rax, rdi
    rax = t57;

    // 0x14110f0a1: sub rax, r9
    rax = t58;

    // 0x14110f0ae: add rcx, rax
    rcx = t59;

    // 0x14110f0b1: add rbx, qword ptr [rbp - 0x28]
    rbx = t60;

    // 0x14110f0b5: add rbx, r9
    rbx = t61;

    // 0x14110f0bc: mov r9, r8
    r9 = v6098;

    // 0x14110f0c9: add rbx, rax
    rbx = t62;

    // 0x14110f0cc: add rbx, rcx
    rbx = v6235;

    // 0x14110f0d3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4872;

    // 0x14110f0da: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4562;

    // 0x14110f0fe: mov rdx, rsi
    rdx = v6264;

    // 0x14110f101: add rax, rsi
    rax = v6264;

    // 0x14110f104: mov rsi, rcx
    rsi = v6278;

    // 0x14110f107: sub rsi, rdx
    rsi = t63;

    // 0x14110f114: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2796;

    // 0x14110f12b: add rdx, rsi
    rdx = t64;

    // 0x14110f13f: add rdi, rsi
    rdi = t65;

    // 0x14110f142: mov r15, qword ptr [rbp - 8]
    r15 = v5053;

    // 0x14110f146: mov rsi, r15
    rsi = v6356;

    // 0x14110f149: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4907;

    // 0x14110f150: or rsi, r14
    rsi = v6360;

    // 0x14110f157: imul rdx, rsi
    rdx = v6323;

    // 0x14110f15b: add rax, rdx
    rax = t66;

    // 0x14110f15e: sub rcx, rdx
    rcx = t67;

    // 0x14110f161: sub rdi, rdx
    rdi = t68;

    // 0x14110f164: mov r10, qword ptr [rbp - 0xe0]
    r10 = v5599;

    // 0x14110f16b: mov rsi, r10
    rsi = v6408;

    // 0x14110f16e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5296;

    // 0x14110f175: or rsi, r8
    rsi = t69;

    // 0x14110f17c: mov rdx, rcx
    rdx = v6392;

    // 0x14110f17f: imul rdx, rsi
    rdx = t70;

    // 0x14110f183: sub rdi, rdx
    rdi = t71;

    // 0x14110f190: add rsi, rdi
    rsi = t72;

    // 0x14110f193: add rax, rdx
    rax = t73;

    // 0x14110f196: sub rcx, rdx
    rcx = t74;

    // 0x14110f199: mov r12, qword ptr [rbp - 0x10]
    r12 = v5826;

    // 0x14110f19d: imul rsi, r12
    rsi = v6448;

    // 0x14110f1a1: add rax, rsi
    rax = t75;

    // 0x14110f1a4: sub rcx, rsi
    rcx = t76;

    // 0x14110f1a7: mov r11, r9
    r11 = v6231;

    // 0x14110f1b2: add rcx, rax
    rcx = v6478;

    // 0x14110f1c0: mov rsi, rax
    rsi = v6519;

    // 0x14110f1c3: or rsi, rdx
    rsi = v6521;

    // 0x14110f1c6: add rdx, rax
    rdx = v6521;

    // 0x14110f1cc: lea rdi, [rax + rsi]
    rdi = v6540;

    // 0x14110f1f2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3401;

    // 0x14110f1f9: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4089;

    // 0x14110f215: or rsi, r9
    rsi = v6617;

    // 0x14110f218: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5029;

    // 0x14110f22c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4575;

    // 0x14110f233: sub rdx, rsi
    rdx = v6644;

    // 0x14110f236: or r10, r11
    r10 = v6408;

    // 0x14110f239: mov r11, r8
    r11 = v6412;

    // 0x14110f23f: mov r8, r10
    r8 = v6654;

    // 0x14110f242: or r8, r11
    r8 = t77;

    // 0x14110f252: mov r9, qword ptr [rbp - 0x78]
    r9 = v2673;

    // 0x14110f25d: setne cl
    rcx = t78;

    // 0x14110f260: or cl, al
    rcx = t78;

    // 0x14110f262: and cl, dil
    rcx = t79;

    // 0x14110f268: or rcx, r8
    rcx = v6672;

    // 0x14110f26f: imul rdx, rcx
    rdx = t80;

    // 0x14110f273: add rdx, rsi
    rdx = v6755;

    // 0x14110f27a: mov rax, qword ptr [rbp - 0x128]
    rax = v4326;

    // 0x14110f288: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4635;

    // 0x14110f295: or r11, r10
    r11 = t81;

    // 0x14110f298: or rcx, r15
    rcx = v6789;

    // 0x14110f29b: or rcx, r11
    rcx = t82;

    // 0x14110f29e: mov rax, rcx
    rax = v6817;

    // 0x14110f2ab: imul rcx, rax
    rcx = t83;

    // 0x14110f2b9: add rsi, rcx
    rsi = t84;

    // 0x14110f2bc: imul rsi, qword ptr [rbp - 0x60]
    rsi = t85;

    // 0x14110f2c8: mov rdx, r9
    rdx = v6695;

    // 0x14110f2ec: mov rax, qword ptr [rbp - 0xc8]
    rax = v4872;

    // 0x14110f2f3: mov rsi, rax
    rsi = v6890;

    // 0x14110f2f6: mov r9, qword ptr [rbp - 0x100]
    r9 = v5353;

    // 0x14110f307: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4622;

    // 0x14110f31f: add rcx, r9
    rcx = v6894;

    // 0x14110f322: sub rdi, r9
    rdi = t86;

    // 0x14110f333: add rdi, r9
    rdi = v6938;

    // 0x14110f336: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6952;

    // 0x14110f33b: add rcx, rdi
    rcx = t87;

    // 0x14110f33e: sub r9, rdi
    r9 = t88;

    // 0x14110f341: imul r9, r8
    r9 = t89;

    // 0x14110f345: add r9, rcx
    r9 = t90;

    // 0x14110f348: mov r8, rdx
    r8 = v6857;

    // 0x14110f35c: imul rdi, qword ptr [rbp - 0xd0]
    rdi = t91;

    // 0x14110f371: add rdi, r10
    rdi = t92;

    // 0x14110f378: mov rdx, rax
    rdx = v6890;

    // 0x14110f3a5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3420;

    // 0x14110f3bb: mov rcx, rdx
    rcx = v7057;

    // 0x14110f3c2: add rcx, r14
    rcx = v7053;

    // 0x14110f3d2: mov rax, qword ptr [rbp - 0xd8]
    rax = v3233;

    // 0x14110f3d9: add rax, r9
    rax = v7087;

    // 0x14110f3dc: add rax, rdx
    rax = v7089;

    // 0x14110f3df: imul rax, qword ptr [rbp - 0x38]
    rax = v7097;

    // 0x14110f3e8: mov r14, rdx
    r14 = v7077;

    // 0x14110f3ee: add r14, rsi
    r14 = v7115;

    // 0x14110f3f1: add rdx, r9
    rdx = v7083;

    // 0x14110f3f4: add rcx, rax
    rcx = v7105;

    // 0x14110f3fa: mov r9, r14
    r9 = v7123;

    // 0x14110f3fd: imul r9, qword ptr [rbp - 0x48]
    r9 = t93;

    // 0x14110f402: sub rdx, r9
    rdx = t94;

    // 0x14110f405: add rdx, qword ptr [rbp - 0x150]
    rdx = t95;

    // 0x14110f40c: add rcx, r9
    rcx = t96;

    // 0x14110f40f: sub r14, r9
    r14 = t97;

    // 0x14110f412: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7169;

    // 0x14110f417: add rcx, rdx
    rcx = t98;

    // 0x14110f41a: sub r14, rdx
    r14 = t99;

    // 0x14110f422: add r14, rcx
    r14 = v7197;

    // 0x14110f42c: add r10, qword ptr [rbp - 0xd0]
    r10 = t100;

    // 0x14110f433: or r11, qword ptr [rbp - 8]
    r11 = v6803;

    // 0x14110f437: sub r10, rdi
    r10 = v7236;

    // 0x14110f43a: imul r10, r11
    r10 = t101;

    // 0x14110f43e: add rdi, rbx
    rdi = v6861;

    // 0x14110f44e: add rax, r10
    rax = t102;

    // 0x14110f458: mov rax, qword ptr [rbp - 0x160]
    rax = v3279;

    // 0x14110f45f: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4605;

    // 0x14110f466: sub rcx, rax
    rcx = t103;

    // 0x14110f469: imul rcx, qword ptr [rbp - 0x68]
    rcx = t104;

    // 0x14110f46e: add rcx, rax
    rcx = t105;

    // 0x14110f48d: mov eax, dword ptr [rbp - 0x8c]
    rax = t106;

    // 0x14110f493: and eax, dword ptr [rbp - 0x2c]
    rax = t107;

    // 0x14110f496: mov r10d, dword ptr [rbp - 0x94]
    r10 = t108;

    // 0x14110f49d: and r10d, dword ptr [rbp - 0x90]
    r10 = t109;

    // 0x14110f4a4: and r10d, eax
    r10 = t110;

    // 0x14110f4a7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4549;

    // 0x14110f4ab: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x14110f4cd: add rdx, qword ptr [rbp - 0x130]
    rdx = t111;

    // 0x14110f4de: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5296;

    // 0x14110f4e9: mov edi, edx
    rdi = t112;

    // 0x14110f4eb: sub edi, esi
    rdi = t113;

    // 0x14110f4ed: add edi, r8d
    rdi = t114;

    // 0x14110f501: shr rdx, 0x20
    rdx = t115;

    // 0x14110f505: sub edx, eax
    rdx = t116;

    // 0x14110f507: add edx, r8d
    rdx = t117;

    // 0x14110f50a: imul edi, r10d
    rdi = t118;

    // 0x14110f50e: imul edx, r10d
    rdx = t119;

    // 0x14110f512: or r10d, r9d
    r10 = t120;

    // 0x14110f573: imul r14d, r10d
    r14 = t121;

    // 0x14110f57d: add ebx, r14d
    rbx = t122;

    // 0x14110f580: sub r12d, r14d
    r12 = t123;

    // 0x14110f58a: add r12d, ebx
    r12 = t122;

    // 0x14110f58d: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x14110f5b2: imul r9d, r10d
    r9 = t124;

    // 0x14110f5bd: add ebx, r9d
    rbx = t125;

    // 0x14110f5c0: sub r8d, r9d
    r8 = t126;

    // 0x14110f5c7: add r8d, ebx
    r8 = t125;

    // 0x14110f5ca: mov r12, r14
    r12 = v7668;

    // 0x14110f5d4: add esi, edi
    rsi = t127;

    // 0x14110f5d6: add esi, 0xb3f9607e
    rsi = t128;

    // 0x14110f5e3: add eax, edx
    rax = t129;

    // 0x14110f5e5: add eax, 0x13bd12f1
    rax = t130;

    // 0x14110f617: add rax, r13
    rax = v7859;

    // 0x14110f61a: imul rax, qword ptr [rbp - 0xb8]
    rax = v7861;

    // 0x14110f637: sub r13, rdx
    r13 = v7873;

    // 0x14110f647: imul rsi, qword ptr [rbp - 0x48]
    rsi = t131;

    // 0x14110f64c: sub r13, rsi
    r13 = t132;

    // 0x14110f659: add rdi, r13
    rdi = t133;

    // 0x14110f65c: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7927;

    // 0x14110f661: sub r13, rdi
    r13 = t134;

    // 0x14110f66e: lea r8, [rcx + r13]
    r8 = t135;

    // 0x14110f672: add r8, 0x16f6c
    r8 = t136;

    // 0x14110f67e: add r15, qword ptr [rbp - 0x50]
    r15 = v2794;

    // 0x14110f685: add r15, rdx
    r15 = v7971;

    // 0x14110f688: add r15, rsi
    r15 = t137;

    // 0x14110f68b: add r15, rdi
    r15 = t138;

    // 0x14110f68e: add r15, r8
    r15 = v7995;

    // 0x14110f69b: add rax, r15
    rax = t139;

    // 0x14110f69e: add rax, qword ptr [rbp - 0x58]
    rax = t140;

    // 0x14110f6a9: pop rbp
    rbp = v2057;

    // 0x1403a7133: mov rsp, r12
    rsp = v7771;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6511;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6759;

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
    r9 = v6984;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7217;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7281;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7316;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a7143: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t141;
    *(uint8_t*)0x7fff001fee4e = t142;
    *(uint8_t*)0x7fff001fee4d = t143;
    *(uint8_t*)0x7fff001fee4c = t144;
    *(uint8_t*)0x7fff001fee4b = t145;
    *(uint8_t*)0x7fff001fee4a = t146;
    *(uint8_t*)0x7fff001fee49 = t147;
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
    *(uint8_t*)0x7fff001fee77 = t148;
    *(uint8_t*)0x7fff001fee76 = t149;
    *(uint8_t*)0x7fff001fee75 = t150;
    *(uint8_t*)0x7fff001fee74 = t151;
    *(uint8_t*)0x7fff001fee73 = t152;
    *(uint8_t*)0x7fff001fee72 = t153;
    *(uint8_t*)0x7fff001fee71 = t154;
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
    *(uint8_t*)0x7fff001fee97 = t155;
    *(uint8_t*)0x7fff001fee96 = t156;
    *(uint8_t*)0x7fff001fee95 = t157;
    *(uint8_t*)0x7fff001fee94 = t158;
    *(uint8_t*)0x7fff001fee93 = t159;
    *(uint8_t*)0x7fff001fee92 = t160;
    *(uint8_t*)0x7fff001fee91 = t161;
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
    *(uint8_t*)0x7fff001feecf = t162;
    *(uint8_t*)0x7fff001feece = t163;
    *(uint8_t*)0x7fff001feecd = t164;
    *(uint8_t*)0x7fff001feecc = t165;
    *(uint8_t*)0x7fff001feecb = t166;
    *(uint8_t*)0x7fff001feeca = t167;
    *(uint8_t*)0x7fff001feec9 = t168;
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
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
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
    *(uint8_t*)0x7fff001fef2f = t176;
    *(uint8_t*)0x7fff001fef2e = t177;
    *(uint8_t*)0x7fff001fef2d = t178;
    *(uint8_t*)0x7fff001fef2c = t179;
    *(uint8_t*)0x7fff001fef2b = t180;
    *(uint8_t*)0x7fff001fef2a = t181;
    *(uint8_t*)0x7fff001fef29 = t182;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t183;
    *(uint8_t*)0x7fff001fef3e = t184;
    *(uint8_t*)0x7fff001fef3d = t185;
    *(uint8_t*)0x7fff001fef3c = t186;
    *(uint8_t*)0x7fff001fef3b = t187;
    *(uint8_t*)0x7fff001fef3a = t188;
    *(uint8_t*)0x7fff001fef39 = t189;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t190;
    *(uint8_t*)0x7fff001fef46 = t191;
    *(uint8_t*)0x7fff001fef45 = t192;
    *(uint8_t*)0x7fff001fef44 = t193;
    *(uint8_t*)0x7fff001fef43 = t194;
    *(uint8_t*)0x7fff001fef42 = t195;
    *(uint8_t*)0x7fff001fef41 = t196;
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
    *(uint8_t*)0x7fff001fef67 = t197;
    *(uint8_t*)0x7fff001fef66 = t198;
    *(uint8_t*)0x7fff001fef65 = t199;
    *(uint8_t*)0x7fff001fef64 = t200;
    *(uint8_t*)0x7fff001fef63 = t201;
    *(uint8_t*)0x7fff001fef62 = t202;
    *(uint8_t*)0x7fff001fef61 = t203;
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
    *(uint8_t*)0x7fff001fef97 = t204;
    *(uint8_t*)0x7fff001fef96 = t205;
    *(uint8_t*)0x7fff001fef95 = t206;
    *(uint8_t*)0x7fff001fef94 = t207;
    *(uint8_t*)0x7fff001fef93 = t208;
    *(uint8_t*)0x7fff001fef92 = t209;
    *(uint8_t*)0x7fff001fef91 = t210;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t211;
    *(uint8_t*)0x7fff001fef9e = t212;
    *(uint8_t*)0x7fff001fef9d = t213;
    *(uint8_t*)0x7fff001fef9c = t214;
    *(uint8_t*)0x7fff001fef9b = t215;
    *(uint8_t*)0x7fff001fef9a = t216;
    *(uint8_t*)0x7fff001fef99 = t217;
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
    *(uint8_t*)0x7fff001fefb7 = t218;
    *(uint8_t*)0x7fff001fefb6 = t219;
    *(uint8_t*)0x7fff001fefb5 = t220;
    *(uint8_t*)0x7fff001fefb4 = t221;
    *(uint8_t*)0x7fff001fefb3 = t222;
    *(uint8_t*)0x7fff001fefb2 = t223;
    *(uint8_t*)0x7fff001fefb1 = t224;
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

    // 0x140490fde: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ed4d6c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ed4d7d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14110e5d1: push rbp
    *(uint8_t*)0x7fff001fee37 = t197;
    *(uint8_t*)0x7fff001fee36 = t198;
    *(uint8_t*)0x7fff001fee35 = t199;
    *(uint8_t*)0x7fff001fee34 = t200;
    *(uint8_t*)0x7fff001fee33 = t201;
    *(uint8_t*)0x7fff001fee32 = t202;
    *(uint8_t*)0x7fff001fee31 = t203;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14110e60d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe9b46f3fa9a93f2;

    // 0x14110e613: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x14110e622: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1a55815e05662d3c;

    // 0x14110e629: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x14110e636: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1a55815e05662d3b;

    // 0x14110e668: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x14110e66f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0xdf;
    *(uint8_t*)0x7fff001fee16 = 0xbe;
    *(uint8_t*)0x7fff001fee15 = 0x7e;
    *(uint8_t*)0x7fff001fee14 = 0x75;
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x14110e6bd: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3026;

    // 0x14110e6eb: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3086;

    // 0x14110e70c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3124;

    // 0x14110e737: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x14110e73e: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x6e;
    *(uint8_t*)0x7fff001fee1e = 0x14;
    *(uint8_t*)0x7fff001fee1d = 0x73;
    *(uint8_t*)0x7fff001fee1c = 0xe;
    *(uint64_t*)0x7fff001fee18 = v3195;

    // 0x14110e75f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x19;
    *(uint8_t*)0x7fff001fed5e = 0x2b;
    *(uint8_t*)0x7fff001fed5d = 0xcc;
    *(uint8_t*)0x7fff001fed5c = 0xfe;
    *(uint8_t*)0x7fff001fed5b = 0x22;
    *(uint8_t*)0x7fff001fed5a = 0x7c;
    *(uint8_t*)0x7fff001fed59 = 0x8;
    *(uint64_t*)0x7fff001fed58 = v3233;

    // 0x14110e78b: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t225;
    *(uint8_t*)0x7fff001fecd6 = t226;
    *(uint8_t*)0x7fff001fecd5 = t227;
    *(uint8_t*)0x7fff001fecd4 = t228;
    *(uint8_t*)0x7fff001fecd3 = t229;
    *(uint8_t*)0x7fff001fecd2 = t230;
    *(uint8_t*)0x7fff001fecd1 = t231;
    *(uint64_t*)0x7fff001fecd0 = v3279;

    // 0x14110e7a2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc5061084be4cb6e;

    // 0x14110e7ab: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3318;

    // 0x14110e7bf: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xe7;
    *(uint8_t*)0x7fff001fed8e = 0x94;
    *(uint8_t*)0x7fff001fed8d = 0x82;
    *(uint8_t*)0x7fff001fed8c = 0xa1;
    *(uint8_t*)0x7fff001fed8b = 0xd4;
    *(uint8_t*)0x7fff001fed8a = 0xd1;
    *(uint8_t*)0x7fff001fed89 = 0xc6;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x14110e7e6: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xeb;
    *(uint8_t*)0x7fff001fecf6 = 0x1b;
    *(uint8_t*)0x7fff001fecf5 = 0x32;
    *(uint8_t*)0x7fff001fecf4 = 0x71;
    *(uint8_t*)0x7fff001fecf3 = 0x66;
    *(uint8_t*)0x7fff001fecf2 = 0x69;
    *(uint8_t*)0x7fff001fecf1 = 0x8;
    *(uint64_t*)0x7fff001fecf0 = v3401;

    // 0x14110e7f5: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3420;

    // 0x14110e812: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3458;

    // 0x14110e83b: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14110e899: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e8a1: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e8f6: cmp qword ptr [rbp - 0x28], r13
    *(bytes<0>*)<sym> = v3458;

    // 0x14110e8fe: cmp r8, r13
    *(bytes<0>*)<sym> = v3546;

    // 0x14110e90d: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e91f: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e940: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e94e: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e97a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xea;
    *(uint8_t*)0x7fff001fece6 = 0x23;
    *(uint8_t*)0x7fff001fece5 = 0x34;
    *(uint8_t*)0x7fff001fece4 = 0x64;
    *(uint8_t*)0x7fff001fece3 = 0xa2;
    *(uint8_t*)0x7fff001fece2 = 0x15;
    *(uint8_t*)0x7fff001fece1 = 0x53;
    *(uint64_t*)0x7fff001fece0 = v4029;

    // 0x14110e9ad: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xea;
    *(uint8_t*)0x7fff001fecfe = 0x23;
    *(uint8_t*)0x7fff001fecfd = 0x34;
    *(uint8_t*)0x7fff001fecfc = 0x64;
    *(uint8_t*)0x7fff001fecfb = 0xa2;
    *(uint8_t*)0x7fff001fecfa = 0x15;
    *(uint8_t*)0x7fff001fecf9 = 0x53;
    *(uint64_t*)0x7fff001fecf8 = v4089;

    // 0x14110ea45: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x6d;
    *(uint8_t*)0x7fff001fecde = 0x51;
    *(uint8_t*)0x7fff001fecdd = 0x4a;
    *(uint8_t*)0x7fff001fecdc = 0xbd;
    *(uint8_t*)0x7fff001fecdb = 0x9f;
    *(uint8_t*)0x7fff001fecda = 0xbe;
    *(uint8_t*)0x7fff001fecd9 = 0x92;
    *(uint64_t*)0x7fff001fecd8 = v4267;

    // 0x14110ea6a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5651fe198924446f;

    // 0x14110ea71: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4326;

    // 0x14110ea7d: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x14110eac0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x58865a63f9f095a4;

    // 0x14110eac7: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4432;

    // 0x14110ead4: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x14110eb1d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4e630a177c31cd59;

    // 0x14110eb27: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x13;
    *(uint8_t*)0x7fff001fee0e = 0x38;
    *(uint8_t*)0x7fff001fee0d = 0xac;
    *(uint8_t*)0x7fff001fee0c = 0x52;
    *(uint8_t*)0x7fff001fee0b = 0x14;
    *(uint8_t*)0x7fff001fee0a = 0x7b;
    *(uint8_t*)0x7fff001fee09 = 0x30;
    *(uint64_t*)0x7fff001fee08 = v4549;

    // 0x14110eb2f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t232;
    *(uint8_t*)0x7fff001fedfe = t233;
    *(uint8_t*)0x7fff001fedfd = t234;
    *(uint8_t*)0x7fff001fedfc = t235;
    *(uint8_t*)0x7fff001fedfb = t236;
    *(uint8_t*)0x7fff001fedfa = t237;
    *(uint8_t*)0x7fff001fedf9 = t238;
    *(uint64_t*)0x7fff001fedf8 = v4562;

    // 0x14110eb37: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t239;
    *(uint8_t*)0x7fff001fed26 = t240;
    *(uint8_t*)0x7fff001fed25 = t241;
    *(uint8_t*)0x7fff001fed24 = t242;
    *(uint8_t*)0x7fff001fed23 = t243;
    *(uint8_t*)0x7fff001fed22 = t244;
    *(uint8_t*)0x7fff001fed21 = t245;
    *(uint64_t*)0x7fff001fed20 = v4575;

    // 0x14110eb50: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t246;
    *(uint8_t*)0x7fff001fed66 = t247;
    *(uint8_t*)0x7fff001fed65 = t248;
    *(uint8_t*)0x7fff001fed64 = t249;
    *(uint8_t*)0x7fff001fed63 = t250;
    *(uint8_t*)0x7fff001fed62 = t251;
    *(uint8_t*)0x7fff001fed61 = t252;
    *(uint64_t*)0x7fff001fed60 = v4592;

    // 0x14110eb5e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t253;
    *(uint8_t*)0x7fff001fecee = t254;
    *(uint8_t*)0x7fff001feced = t255;
    *(uint8_t*)0x7fff001fecec = t256;
    *(uint8_t*)0x7fff001feceb = t257;
    *(uint8_t*)0x7fff001fecea = t258;
    *(uint8_t*)0x7fff001fece9 = t259;
    *(uint64_t*)0x7fff001fece8 = v4605;

    // 0x14110eb77: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4622;

    // 0x14110eb82: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4635;

    // 0x14110ec02: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x97;
    *(uint8_t*)0x7fff001fed46 = 0x36;
    *(uint8_t*)0x7fff001fed45 = 0xf1;
    *(uint8_t*)0x7fff001fed44 = 0x10;
    *(uint8_t*)0x7fff001fed43 = 0xd6;
    *(uint8_t*)0x7fff001fed42 = 0xc;
    *(uint8_t*)0x7fff001fed41 = 0xae;
    *(uint64_t*)0x7fff001fed40 = v4774;

    // 0x14110ec45: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xf3;
    *(uint8_t*)0x7fff001fed3e = 0x99;
    *(uint8_t*)0x7fff001fed3d = 0x2f;
    *(uint8_t*)0x7fff001fed3c = 0x70;
    *(uint8_t*)0x7fff001fed3b = 0x9a;
    *(uint8_t*)0x7fff001fed3a = 0x86;
    *(uint8_t*)0x7fff001fed39 = 0xe1;
    *(uint64_t*)0x7fff001fed38 = v4854;

    // 0x14110ec4f: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4872;

    // 0x14110ec6d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4907;

    // 0x14110ecc1: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001feccf = t260;
    *(uint8_t*)0x7fff001fecce = t261;
    *(uint8_t*)0x7fff001feccd = t262;
    *(uint8_t*)0x7fff001feccc = t263;
    *(uint8_t*)0x7fff001feccb = t264;
    *(uint8_t*)0x7fff001fecca = t265;
    *(uint8_t*)0x7fff001fecc9 = t266;
    *(uint64_t*)0x7fff001fecc8 = v4588;

    // 0x14110ece1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x92;
    *(uint8_t*)0x7fff001fed4e = 0xa8;
    *(uint8_t*)0x7fff001fed4d = 0xfc;
    *(uint8_t*)0x7fff001fed4c = 0x60;
    *(uint8_t*)0x7fff001fed4b = 0x8f;
    *(uint8_t*)0x7fff001fed4a = 0x6b;
    *(uint8_t*)0x7fff001fed49 = 0x48;
    *(uint64_t*)0x7fff001fed48 = v5029;

    // 0x14110ecf8: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5053;

    // 0x14110edbc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5296;

    // 0x14110edd9: cmp rdx, rcx
    *(bytes<0>*)<sym> = t267;

    // 0x14110ede0: mov ebx, esi
    *(bytes<0>*)<sym> = t268;

    // 0x14110ede2: mov dword ptr [rbp - 0x94], esi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t269;
    *(uint32_t*)0x7fff001fed9c = t268;

    // 0x14110ee19: and edx, r10d
    *(bytes<0>*)<sym> = t270;

    // 0x14110ee2b: cmp r8, rcx
    *(bytes<0>*)<sym> = t271;

    // 0x14110ee32: mov edi, esi
    *(bytes<0>*)<sym> = t272;

    // 0x14110ee34: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t273;
    *(uint32_t*)0x7fff001feda0 = t272;

    // 0x14110ee47: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t274;
    *(uint8_t*)0x7fff001fed36 = t275;
    *(uint8_t*)0x7fff001fed35 = t276;
    *(uint8_t*)0x7fff001fed34 = t277;
    *(uint8_t*)0x7fff001fed33 = t278;
    *(uint8_t*)0x7fff001fed32 = t279;
    *(uint8_t*)0x7fff001fed31 = t280;
    *(uint64_t*)0x7fff001fed30 = v5353;

    // 0x14110ee7c: cmp r10, rcx
    *(bytes<0>*)<sym> = t281;

    // 0x14110ee83: mov r8d, esi
    *(bytes<0>*)<sym> = t282;

    // 0x14110ee86: mov dword ptr [rbp - 0x8c], esi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t283;
    *(uint32_t*)0x7fff001feda4 = t282;

    // 0x14110eeb3: and ecx, r8d
    *(bytes<0>*)<sym> = t284;

    // 0x14110eeb6: and ecx, edx
    *(bytes<0>*)<sym> = t285;

    // 0x14110eebb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t286;
    *(uint8_t*)0x7fff001fed56 = t287;
    *(uint8_t*)0x7fff001fed55 = t288;
    *(uint8_t*)0x7fff001fed54 = t289;
    *(uint8_t*)0x7fff001fed53 = t290;
    *(uint8_t*)0x7fff001fed52 = t291;
    *(uint8_t*)0x7fff001fed51 = t292;
    *(uint64_t*)0x7fff001fed50 = v5599;

    // 0x14110eecc: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t293;
    *(uint8_t*)0x7fff001fed06 = t294;
    *(uint8_t*)0x7fff001fed05 = t295;
    *(uint8_t*)0x7fff001fed04 = t296;
    *(uint8_t*)0x7fff001fed03 = t297;
    *(uint8_t*)0x7fff001fed02 = t298;
    *(uint8_t*)0x7fff001fed01 = t299;
    *(uint64_t*)0x7fff001fed00 = v5630;

    // 0x14110eed9: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v5313;

    // 0x14110ef6d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5826;

    // 0x14110ef84: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x48224f7d3b4fe1de;

    // 0x14110ef8a: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14110efc7: mov qword ptr [rcx + r15], r12
    *(uint64_t*)0x7fff001fecc8 = v5920;

    // 0x14110efe7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5404f43ec46e1d67;

    // 0x14110efed: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x14110f02d: mov qword ptr [rcx + r15], r8
    *(uint8_t*)0x7fff001feccf = 0x19;
    *(uint8_t*)0x7fff001fecce = 0x2b;
    *(uint8_t*)0x7fff001feccd = 0xcc;
    *(uint8_t*)0x7fff001feccc = 0xfe;
    *(uint8_t*)0x7fff001feccb = 0x22;
    *(uint8_t*)0x7fff001fecca = 0x7c;
    *(uint8_t*)0x7fff001fecc9 = 0x8;
    *(uint64_t*)0x7fff001fecc8 = v6028;

    // 0x14110f045: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x50548675ec0c67b;

    // 0x14110f08d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x1f;
    *(uint8_t*)0x7fff001fed2e = 0xdc;
    *(uint8_t*)0x7fff001fed2d = 0x35;
    *(uint8_t*)0x7fff001fed2c = 0x8a;
    *(uint8_t*)0x7fff001fed2b = 0xb4;
    *(uint8_t*)0x7fff001fed2a = 0x31;
    *(uint8_t*)0x7fff001fed29 = 0xc8;
    *(uint64_t*)0x7fff001fed28 = v6149;

    // 0x14110f0cf: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t300;
    *(uint8_t*)0x7fff001fedde = t301;
    *(uint8_t*)0x7fff001feddd = t302;
    *(uint8_t*)0x7fff001feddc = t303;
    *(uint8_t*)0x7fff001feddb = t304;
    *(uint8_t*)0x7fff001fedda = t305;
    *(uint8_t*)0x7fff001fedd9 = t306;
    *(uint64_t*)0x7fff001fedd8 = v6243;

    // 0x14110f153: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6362;

    // 0x14110f178: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t307;
    *(uint8_t*)0x7fff001fedee = t308;
    *(uint8_t*)0x7fff001feded = t309;
    *(uint8_t*)0x7fff001fedec = t310;
    *(uint8_t*)0x7fff001fedeb = t311;
    *(uint8_t*)0x7fff001fedea = t312;
    *(uint8_t*)0x7fff001fede9 = t313;
    *(uint64_t*)0x7fff001fede8 = v6414;

    // 0x14110f1aa: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6231;

    // 0x14110f1da: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xfffffffffff80001;

    // 0x14110f1e1: cmp rdx, rdi
    *(bytes<0>*)<sym> = v6532;

    // 0x14110f200: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xea;
    *(uint8_t*)0x7fff001ff00e = 0x23;
    *(uint8_t*)0x7fff001ff00d = 0x34;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0xa2;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0x53;
    *(uint64_t*)0x7fff001ff008 = v6595;

    // 0x14110f256: mov qword ptr [r9], rbx
    *(uint8_t*)0x7fff001fee47 = t300;
    *(uint8_t*)0x7fff001fee46 = t301;
    *(uint8_t*)0x7fff001fee45 = t302;
    *(uint8_t*)0x7fff001fee44 = t303;
    *(uint8_t*)0x7fff001fee43 = t304;
    *(uint8_t*)0x7fff001fee42 = t305;
    *(uint8_t*)0x7fff001fee41 = t306;
    *(uint64_t*)0x7fff001fee40 = v6243;

    // 0x14110f259: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
    *(uint64_t*)0x7fff001fee48 = v6511;

    // 0x14110f26b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t321;
    *(uint8_t*)0x7fff001fedce = t322;
    *(uint8_t*)0x7fff001fedcd = t323;
    *(uint8_t*)0x7fff001fedcc = t324;
    *(uint8_t*)0x7fff001fedcb = t325;
    *(uint8_t*)0x7fff001fedca = t326;
    *(uint8_t*)0x7fff001fedc9 = t327;
    *(uint64_t*)0x7fff001fedc8 = v6737;

    // 0x14110f276: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t328;
    *(uint8_t*)0x7fff001fee76 = t329;
    *(uint8_t*)0x7fff001fee75 = t330;
    *(uint8_t*)0x7fff001fee74 = t331;
    *(uint8_t*)0x7fff001fee73 = t332;
    *(uint8_t*)0x7fff001fee72 = t333;
    *(uint8_t*)0x7fff001fee71 = t334;
    *(uint64_t*)0x7fff001fee70 = v6759;

    // 0x14110f2c1: mov qword ptr [r9 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t335;
    *(uint8_t*)0x7fff001feeee = t336;
    *(uint8_t*)0x7fff001feeed = t337;
    *(uint8_t*)0x7fff001feeec = t338;
    *(uint8_t*)0x7fff001feeeb = t339;
    *(uint8_t*)0x7fff001feeea = t340;
    *(uint8_t*)0x7fff001feee9 = t341;
    *(uint64_t*)0x7fff001feee8 = v6842;

    // 0x14110f2e5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x78;
    *(uint8_t*)0x7fff001fedd6 = 0x61;
    *(uint8_t*)0x7fff001fedd5 = 0xbd;
    *(uint8_t*)0x7fff001fedd4 = 0x77;
    *(uint8_t*)0x7fff001fedd3 = 0xbd;
    *(uint8_t*)0x7fff001fedd2 = 0x9;
    *(uint8_t*)0x7fff001fedd1 = 0xdf;
    *(uint64_t*)0x7fff001fedd0 = v6870;

    // 0x14110f34b: mov qword ptr [rdx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t342;
    *(uint8_t*)0x7fff001fef2e = t343;
    *(uint8_t*)0x7fff001fef2d = t344;
    *(uint8_t*)0x7fff001fef2c = t345;
    *(uint8_t*)0x7fff001fef2b = t346;
    *(uint8_t*)0x7fff001fef2a = t347;
    *(uint8_t*)0x7fff001fef29 = t348;
    *(uint64_t*)0x7fff001fef28 = v6984;

    // 0x14110f425: mov qword ptr [r8 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t349;
    *(uint8_t*)0x7fff001fef36 = t350;
    *(uint8_t*)0x7fff001fef35 = t351;
    *(uint8_t*)0x7fff001fef34 = t352;
    *(uint8_t*)0x7fff001fef33 = t353;
    *(uint8_t*)0x7fff001fef32 = t354;
    *(uint8_t*)0x7fff001fef31 = t355;
    *(uint64_t*)0x7fff001fef30 = v7217;

    // 0x14110f451: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t356;
    *(uint8_t*)0x7fff001fef46 = t357;
    *(uint8_t*)0x7fff001fef45 = t358;
    *(uint8_t*)0x7fff001fef44 = t359;
    *(uint8_t*)0x7fff001fef43 = t360;
    *(uint8_t*)0x7fff001fef42 = t361;
    *(uint8_t*)0x7fff001fef41 = t362;
    *(uint64_t*)0x7fff001fef40 = v7281;

    // 0x14110f471: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
    *(uint64_t*)0x7fff001fefb0 = v7316;

    // 0x14110f48a: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x14110f48d: mov eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t282;

    // 0x14110f493: and eax, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t370;

    // 0x14110f496: mov r10d, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t268;

    // 0x14110f49d: and r10d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t371;

    // 0x14110f4a4: and r10d, eax
    *(bytes<0>*)<sym> = t372;

    // 0x14110f4e9: mov edi, edx
    *(bytes<0>*)<sym> = t373;

    // 0x14110f4eb: sub edi, esi
    *(bytes<0>*)<sym> = t374;

    // 0x14110f4ed: add edi, r8d
    *(bytes<0>*)<sym> = t375;

    // 0x14110f505: sub edx, eax
    *(bytes<0>*)<sym> = t376;

    // 0x14110f507: add edx, r8d
    *(bytes<0>*)<sym> = t377;

    // 0x14110f50a: imul edi, r10d
    *(bytes<0>*)<sym> = t378;

    // 0x14110f50e: imul edx, r10d
    *(bytes<0>*)<sym> = t379;

    // 0x14110f512: or r10d, r9d
    *(bytes<0>*)<sym> = t380;

    // 0x14110f53a: mov dword ptr [rbp - 0x18], ebx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14110f573: imul r14d, r10d
    *(bytes<0>*)<sym> = t381;

    // 0x14110f57d: add ebx, r14d
    *(bytes<0>*)<sym> = t382;

    // 0x14110f580: sub r12d, r14d
    *(bytes<0>*)<sym> = t383;

    // 0x14110f591: mov dword ptr [r14 + 0x198], r12d
    *(uint8_t*)0x7fff001fefdb = t384;
    *(uint8_t*)0x7fff001fefda = t385;
    *(uint8_t*)0x7fff001fefd9 = t386;
    *(uint32_t*)0x7fff001fefd8 = v7636;

    // 0x14110f5b2: imul r9d, r10d
    *(bytes<0>*)<sym> = t387;

    // 0x14110f5bd: add ebx, r9d
    *(bytes<0>*)<sym> = t388;

    // 0x14110f5c0: sub r8d, r9d
    *(bytes<0>*)<sym> = t389;

    // 0x14110f5cd: mov dword ptr [r14 + 0x19c], r8d
    *(uint8_t*)0x7fff001fefdf = t390;
    *(uint8_t*)0x7fff001fefde = t391;
    *(uint8_t*)0x7fff001fefdd = t392;
    *(uint8_t*)0x7fff001fefdc = t393;
    *(uint32_t*)0x7fff001fefdc = v7741;

    // 0x14110f5d4: add esi, edi
    *(bytes<0>*)<sym> = t394;

    // 0x14110f5d6: add esi, 0xb3f9607e
    *(bytes<0>*)<sym> = t395;

    // 0x14110f5dc: mov dword ptr [r14 + 0x1a0], esi
    *(uint8_t*)0x7fff001fefe3 = t396;
    *(uint8_t*)0x7fff001fefe2 = t397;
    *(uint8_t*)0x7fff001fefe1 = t398;
    *(uint8_t*)0x7fff001fefe0 = t399;
    *(uint32_t*)0x7fff001fefe0 = v7789;

    // 0x14110f5e3: add eax, edx
    *(bytes<0>*)<sym> = t400;

    // 0x14110f5e5: add eax, 0x13bd12f1
    *(bytes<0>*)<sym> = t401;

    // 0x14110f5ea: mov dword ptr [r14 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = t402;
    *(uint8_t*)0x7fff001fefe6 = t403;
    *(uint8_t*)0x7fff001fefe5 = t404;
    *(uint8_t*)0x7fff001fefe4 = t405;
    *(uint32_t*)0x7fff001fefe4 = v7814;

    // 0x14110f606: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x7f;
    *(uint8_t*)0x7fff001fefee = 0x9b;
    *(uint8_t*)0x7fff001fefed = 0xb5;
    *(uint8_t*)0x7fff001fefec = 0x95;
    *(uint8_t*)0x7fff001fefeb = 0x96;
    *(uint8_t*)0x7fff001fefea = 0xdc;
    *(uint8_t*)0x7fff001fefe9 = 0x6f;
    *(uint64_t*)0x7fff001fefe8 = v7840;

    // 0x1403a7136: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x71;
    *(uint64_t*)0x7fff001fee38 = 0x1403a713b;

    // 0x1403a7143: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x71;
    *(uint64_t*)0x7fff001feff8 = 0x1403a7147;

    // 0xea233464a2155308: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t406;
    *(uint8_t*)0xea233464a2155308 = t406;

    // 0xea233464a215530a: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t407;
    *(uint8_t*)0xea233464a2155308 = t407;

    // 0xea233464a215530c: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t408;
    *(uint8_t*)0xea233464a2155308 = t408;

    // 0xea233464a215530e: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t409;
    *(uint8_t*)0xea233464a2155308 = t409;

    // 0xea233464a2155310: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t410;
    *(uint8_t*)0xea233464a2155308 = t410;

    // 0xea233464a2155312: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t411;
    *(uint8_t*)0xea233464a2155308 = t411;

    // 0xea233464a2155314: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t412;
    *(uint8_t*)0xea233464a2155308 = t412;

    // 0xea233464a2155316: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t413;
    *(uint8_t*)0xea233464a2155308 = t413;

    // 0xea233464a2155318: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t414;
    *(uint8_t*)0xea233464a2155308 = t414;

    // 0xea233464a215531a: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t415;
    *(uint8_t*)0xea233464a2155308 = t415;

    // 0xea233464a215531c: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t416;
    *(uint8_t*)0xea233464a2155308 = t416;

    // 0xea233464a215531e: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t417;
    *(uint8_t*)0xea233464a2155308 = t417;

    // 0xea233464a2155320: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t418;
    *(uint8_t*)0xea233464a2155308 = t418;

    // 0xea233464a2155322: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t419;
    *(uint8_t*)0xea233464a2155308 = t419;

    // 0xea233464a2155324: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t420;
    *(uint8_t*)0xea233464a2155308 = t420;

    // 0xea233464a2155326: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t421;
    *(uint8_t*)0xea233464a2155308 = t421;

    // 0xea233464a2155328: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t422;
    *(uint8_t*)0xea233464a2155308 = t422;

    // 0xea233464a215532a: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t423;
    *(uint8_t*)0xea233464a2155308 = t423;

    // 0xea233464a215532c: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t424;
    *(uint8_t*)0xea233464a2155308 = t424;

    // 0xea233464a215532e: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t425;
    *(uint8_t*)0xea233464a2155308 = t425;

    // 0xea233464a2155330: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t426;
    *(uint8_t*)0xea233464a2155308 = t426;

    // 0xea233464a2155332: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t427;
    *(uint8_t*)0xea233464a2155308 = t427;

    // 0xea233464a2155334: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t428;
    *(uint8_t*)0xea233464a2155308 = t428;

    // 0xea233464a2155336: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t429;
    *(uint8_t*)0xea233464a2155308 = t429;

    // 0xea233464a2155338: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t430;
    *(uint8_t*)0xea233464a2155308 = t430;

    // 0xea233464a215533a: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t431;
    *(uint8_t*)0xea233464a2155308 = t431;

    // 0xea233464a215533c: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t432;
    *(uint8_t*)0xea233464a2155308 = t432;

    // 0xea233464a215533e: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t433;
    *(uint8_t*)0xea233464a2155308 = t433;

    // 0xea233464a2155340: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t434;
    *(uint8_t*)0xea233464a2155308 = t434;

    // 0xea233464a2155342: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t435;
    *(uint8_t*)0xea233464a2155308 = t435;

    // 0xea233464a2155344: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t436;
    *(uint8_t*)0xea233464a2155308 = t436;

    // 0xea233464a2155346: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t437;
    *(uint8_t*)0xea233464a2155308 = t437;

    // 0xea233464a2155348: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t438;
    *(uint8_t*)0xea233464a2155308 = t438;

    // 0xea233464a215534a: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t439;
    *(uint8_t*)0xea233464a2155308 = t439;

    // 0xea233464a215534c: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t440;
    *(uint8_t*)0xea233464a2155308 = t440;

    // 0xea233464a215534e: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t441;
    *(uint8_t*)0xea233464a2155308 = t441;

    // 0xea233464a2155350: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t442;
    *(uint8_t*)0xea233464a2155308 = t442;

    // 0xea233464a2155352: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t443;
    *(uint8_t*)0xea233464a2155308 = t443;

    // 0xea233464a2155354: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t444;
    *(uint8_t*)0xea233464a2155308 = t444;

    // 0xea233464a2155356: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t445;
    *(uint8_t*)0xea233464a2155308 = t445;

    // 0xea233464a2155358: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t446;
    *(uint8_t*)0xea233464a2155308 = t446;

    // 0xea233464a215535a: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t447;
    *(uint8_t*)0xea233464a2155308 = t447;

    // 0xea233464a215535c: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t448;
    *(uint8_t*)0xea233464a2155308 = t448;
```
