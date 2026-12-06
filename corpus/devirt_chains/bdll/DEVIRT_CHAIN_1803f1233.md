# Devirtualized pseudocode — chain bdll_1803f1233

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f1233` |
| seed | `0xd24097a15b59391b` |
| insns_emulated | `3599` |
| expected_insns | `873` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd746` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 876 |
| raw mem_writes | 6327 |
| stmts after lifting | 2059 |
| constant-only writes before fold | 1169 |
| constant-only writes after fold  | 1169 |
| byte-stores coalesced | 194 |
| stmts killed by DCE | 604 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd748
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = zext<?>(v4558)
    t3 = zext<?>(v4571)
    t4 = -(v4821)
    t5 = (v4831 + v4821)
    t6 = (v5268 ^ v5264)
    t7 = (v5270 * v5264)
    t8 = (v5281 >> 0x3c)
    t9 = (v5290 >> 0x20)
   t10 = (v5292 >> (zext<64>(extract<7:0>(v5283)) & 0x3f))
   t11 = (v5299 ^ v5277)
   t12 = (v5324 * v5264)
   t13 = (v5337 ^ v5335)
   t14 = (v5339 * v5335)
   t15 = (v5350 >> 0x3c)
   t16 = (v5359 >> 0x20)
   t17 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
   t18 = (v5368 ^ v5346)
   t19 = (v5375 * v5335)
   t20 = (v5331 ^ v5382)
   t21 = (v5393 ^ v5386)
   t22 = (v5404 ^ v5402)
   t23 = (v5406 * v5402)
   t24 = (v5417 >> 0x3c)
   t25 = (v5426 >> 0x20)
   t26 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
   t27 = (v5435 ^ v5413)
   t28 = (v5442 * v5402)
   t29 = (v5449 ^ v5382)
   t30 = (v5462 ^ v5460)
   t31 = (v5464 * v5460)
   t32 = (v5475 >> 0x3c)
   t33 = (v5484 >> 0x20)
   t34 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
   t35 = (v5500 ^ v5453)
   t36 = (v5502 | v5395)
   t37 = (v5493 ^ v5471)
   t38 = (v5516 * v5460)
   t39 = (v5523 ^ v5382)
   t40 = (v5534 ^ v5527)
   t41 = (v5536 | v5509)
   t42 = concat(0x0, ((v5597 == 1) ? 0x1 : 0x0))
   t43 = (v5603 ^ v5601)
   t44 = (v5605 * v5601)
   t45 = (v5616 >> 0x3c)
   t46 = (v5625 >> 0x20)
   t47 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
   t48 = zext<?>(v5643)
   t49 = (v5634 ^ v5612)
   t50 = (v5651 * v5601)
   t51 = (v5658 ^ v5382)
   t52 = (v5677 - v5669)
   t53 = (v5687 + v5679)
   t54 = (v5689 * v5644)
   t55 = (v5697 + v5669)
   t56 = (v5787 - v5712)
   t57 = (v5771 - v5712)
   t58 = (v5814 - v5799)
   t59 = (v5868 + v5822)
   t60 = (v5902 + v5712)
   t61 = (v5889 - v5712)
   t62 = (v5912 - v5799)
   t63 = (v5936 - v5904)
   t64 = (v5928 - v5948)
   t65 = (v5960 + v5952)
   t66 = (v5904 + v3757)
   t67 = (v5970 + v5948)
   t68 = (v5986 + v5978)
   t69 = (v6023 - v6025)
   t70 = (v6035 | v5553)
   t71 = (v6027 * v6037)
   t72 = (v6057 - v6025)
   t73 = (v6059 - v6044)
   t74 = (v6044 + v6077)
   t75 = (v6067 - v6077)
   t76 = (v6025 + v6081)
   t77 = -(v6081)
   t78 = (v6097 + v6113)
   t79 = (v6089 - v6113)
   t80 = (v6021 - v6149)
   t81 = (v6164 + v6156)
   t82 = (v6050 | v6037)
   t83 = (v6174 * v6166)
   t84 = (v6194 - v6181)
   t85 = (v6210 + v6202)
   t86 = (v6166 - v6181)
   t87 = (v6181 + v6149)
   t88 = (v6220 - v6247)
   t89 = (v6228 + v6247)
   t90 = (v6267 + v6259)
   t91 = (v6298 - v6291)
   t92 = (v6308 + v6300)
   t93 = concat(extract<63:8>(v6281), 0x1)
   t94 = concat(extract<63:8>(v6281), 0x0)
   t95 = (v6431 + v6425)
   t96 = (v6477 - v6479)
   t97 = (v6481 * v6037)
   t98 = (v6493 * v6479)
   t99 = (v6495 - v6489)
  t100 = (v6509 + v6489)
  t101 = (v6479 + v6513)
  t102 = -(v6513)
  t103 = (v6544 + v6521)
  t104 = (v6469 - v6580)
  t105 = (v6582 * v6037)
  t106 = (v6594 * v6580)
  t107 = (v6596 - v6590)
  t108 = (v6608 + v6590)
  t109 = (v6580 + v6614)
  t110 = -(v6614)
  t111 = (v6638 + v6622)
  t112 = (v6665 & 0xffffffffffff0000)
  t113 = (v6661 | v6667)
  t114 = (v6663 - v6674)
  t115 = (v6769 * v6037)
  t116 = (v6777 + v5133)
  t117 = (v6789 - v6781)
  t118 = (v6781 + v6741)
  t119 = (v6807 + v6799)
  t120 = (v6809 + v6817)
  t121 = (v6840 + v5662)
  t122 = (v6842 * v6872)
  t123 = (v6864 + v6874)
  t124 = (v6935 * v6872)
  t125 = (v6925 - v6943)
  t126 = (v6955 + v6947)
  t127 = (v6947 - v6965)
  t128 = (v6977 + v6969)
  t129 = (v6999 + v6991)
  t130 = (v6991 - v7009)
  t131 = (v7021 + v7013)
  t132 = (v7043 + v6943)
  t133 = (v7051 + v6965)
  t134 = (v7067 + v7009)
  t135 = (v7091 + v7083)
  t136 = (v7093 + v6002)
  t137 = (v7301 * v7299)
  t138 = (v7307 >> 0x20)
  t139 = (v7316 >> 0x3c)
  t140 = (v7309 >> (zext<64>(extract<7:0>(v7318)) & 0x3f))
  t141 = (v7325 ^ v7303)
  t142 = (v7332 * v7299)
  t143 = (v7339 ^ v7297)
  t144 = (v7350 * v7343)
  t145 = -(v7352)
  t146 = (v7368 * v7343)
  t147 = -(v7370)
  t148 = (v7386 * v7343)
  t149 = -(v7388)
  t150 = (v7404 * v7343)
  t151 = -(v7406)
  t152 = (v7422 * v7343)
  t153 = (v7428 ^ v7297)
  t154 = (v7430 ^ v7424)
  t155 = (v7444 * v7343)
  t156 = (v7450 - v7446)
  t157 = extract<63:56>(v2059)
  t158 = extract<55:48>(v2059)
  t159 = extract<47:40>(v2059)
  t160 = extract<39:32>(v2059)
  t161 = extract<31:24>(v2059)
  t162 = extract<23:16>(v2059)
  t163 = extract<15:8>(v2059)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2056)
  t172 = extract<55:48>(v2056)
  t173 = extract<47:40>(v2056)
  t174 = extract<39:32>(v2056)
  t175 = extract<31:24>(v2056)
  t176 = extract<23:16>(v2056)
  t177 = extract<15:8>(v2056)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2049)
  t186 = extract<55:48>(v2049)
  t187 = extract<47:40>(v2049)
  t188 = extract<39:32>(v2049)
  t189 = extract<31:24>(v2049)
  t190 = extract<23:16>(v2049)
  t191 = extract<15:8>(v2049)
  t192 = extract<63:56>(v2055)
  t193 = extract<55:48>(v2055)
  t194 = extract<47:40>(v2055)
  t195 = extract<39:32>(v2055)
  t196 = extract<31:24>(v2055)
  t197 = extract<23:16>(v2055)
  t198 = extract<15:8>(v2055)
  t199 = extract<63:56>(v2054)
  t200 = extract<55:48>(v2054)
  t201 = extract<47:40>(v2054)
  t202 = extract<39:32>(v2054)
  t203 = extract<31:24>(v2054)
  t204 = extract<23:16>(v2054)
  t205 = extract<15:8>(v2054)
  t206 = extract<63:56>(v2051)
  t207 = extract<55:48>(v2051)
  t208 = extract<47:40>(v2051)
  t209 = extract<39:32>(v2051)
  t210 = extract<31:24>(v2051)
  t211 = extract<23:16>(v2051)
  t212 = extract<15:8>(v2051)
  t213 = extract<63:56>(v2247)
  t214 = extract<55:48>(v2247)
  t215 = extract<47:40>(v2247)
  t216 = extract<39:32>(v2247)
  t217 = extract<31:24>(v2247)
  t218 = extract<23:16>(v2247)
  t219 = extract<15:8>(v2247)
  t220 = extract<63:56>(v2058)
  t221 = extract<55:48>(v2058)
  t222 = extract<47:40>(v2058)
  t223 = extract<39:32>(v2058)
  t224 = extract<31:24>(v2058)
  t225 = extract<23:16>(v2058)
  t226 = extract<15:8>(v2058)
  t227 = extract<63:56>(v2053)
  t228 = extract<55:48>(v2053)
  t229 = extract<47:40>(v2053)
  t230 = extract<39:32>(v2053)
  t231 = extract<31:24>(v2053)
  t232 = extract<23:16>(v2053)
  t233 = extract<15:8>(v2053)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v3727)
  t242 = extract<55:48>(v3727)
  t243 = extract<47:40>(v3727)
  t244 = extract<39:32>(v3727)
  t245 = extract<31:24>(v3727)
  t246 = extract<23:16>(v3727)
  t247 = extract<15:8>(v3727)
  t248 = extract<63:56>(v3783)
  t249 = extract<55:48>(v3783)
  t250 = extract<47:40>(v3783)
  t251 = extract<39:32>(v3783)
  t252 = extract<31:24>(v3783)
  t253 = extract<23:16>(v3783)
  t254 = extract<15:8>(v3783)
  t255 = extract<63:56>(v3796)
  t256 = extract<55:48>(v3796)
  t257 = extract<47:40>(v3796)
  t258 = extract<39:32>(v3796)
  t259 = extract<31:24>(v3796)
  t260 = extract<23:16>(v3796)
  t261 = extract<15:8>(v3796)
  t262 = extract<63:56>(v3809)
  t263 = extract<55:48>(v3809)
  t264 = extract<47:40>(v3809)
  t265 = extract<39:32>(v3809)
  t266 = extract<31:24>(v3809)
  t267 = extract<23:16>(v3809)
  t268 = extract<15:8>(v3809)
  t269 = extract<63:56>(v3822)
  t270 = extract<55:48>(v3822)
  t271 = extract<47:40>(v3822)
  t272 = extract<39:32>(v3822)
  t273 = extract<31:24>(v3822)
  t274 = extract<23:16>(v3822)
  t275 = extract<15:8>(v3822)
  t276 = extract<63:56>(v3837)
  t277 = extract<55:48>(v3837)
  t278 = extract<47:40>(v3837)
  t279 = extract<39:32>(v3837)
  t280 = extract<31:24>(v3837)
  t281 = extract<23:16>(v3837)
  t282 = extract<15:8>(v3837)
  t283 = extract<63:56>(v3850)
  t284 = extract<55:48>(v3850)
  t285 = extract<47:40>(v3850)
  t286 = extract<39:32>(v3850)
  t287 = extract<31:24>(v3850)
  t288 = extract<23:16>(v3850)
  t289 = extract<15:8>(v3850)
  t290 = extract<63:56>(v3863)
  t291 = extract<55:48>(v3863)
  t292 = extract<47:40>(v3863)
  t293 = extract<39:32>(v3863)
  t294 = extract<31:24>(v3863)
  t295 = extract<23:16>(v3863)
  t296 = extract<15:8>(v3863)
  t297 = (0x3ca90101 - extract<31:0>(v4556))
  t298 = (v4558 + extract<31:0>(v4556))
  t299 = extract<15:8>(v4571)
  t300 = extract<7:0>(v4571)
  t301 = extract<15:0>(v4571)
  t302 = extract<63:56>(v4712)
  t303 = extract<55:48>(v4712)
  t304 = extract<47:40>(v4712)
  t305 = extract<39:32>(v4712)
  t306 = extract<31:24>(v4712)
  t307 = extract<23:16>(v4712)
  t308 = extract<15:8>(v4712)
  t309 = extract<63:56>(v4835)
  t310 = extract<55:48>(v4835)
  t311 = extract<47:40>(v4835)
  t312 = extract<39:32>(v4835)
  t313 = extract<31:24>(v4835)
  t314 = extract<23:16>(v4835)
  t315 = extract<15:8>(v4835)
  t316 = (extract<31:0>(v5641) & 0x1)
  t317 = extract<63:56>(v5644)
  t318 = extract<55:48>(v5644)
  t319 = extract<47:40>(v5644)
  t320 = extract<39:32>(v5644)
  t321 = extract<31:24>(v5643)
  t322 = extract<23:16>(v5643)
  t323 = extract<15:8>(v5643)
  t324 = extract<63:56>(v6002)
  t325 = extract<55:48>(v6002)
  t326 = extract<47:40>(v6002)
  t327 = extract<39:32>(v6002)
  t328 = extract<31:24>(v6002)
  t329 = extract<23:16>(v6002)
  t330 = extract<15:8>(v6002)
  t331 = extract<63:56>(v6365)
  t332 = extract<55:48>(v6365)
  t333 = extract<47:40>(v6365)
  t334 = extract<39:32>(v6365)
  t335 = extract<31:24>(v6365)
  t336 = extract<23:16>(v6365)
  t337 = extract<15:8>(v6365)
  t338 = extract<63:56>(v6137)
  t339 = extract<55:48>(v6137)
  t340 = extract<47:40>(v6137)
  t341 = extract<39:32>(v6137)
  t342 = extract<31:24>(v6137)
  t343 = extract<23:16>(v6137)
  t344 = extract<15:8>(v6137)
  t345 = extract<63:56>(v6281)
  t346 = extract<55:48>(v6281)
  t347 = extract<47:40>(v6281)
  t348 = extract<39:32>(v6281)
  t349 = extract<31:24>(v6281)
  t350 = extract<23:16>(v6281)
  t351 = extract<15:8>(v6281)
  t352 = extract<63:56>(v6439)
  t353 = extract<55:48>(v6439)
  t354 = extract<47:40>(v6439)
  t355 = extract<39:32>(v6439)
  t356 = extract<31:24>(v6439)
  t357 = extract<23:16>(v6439)
  t358 = extract<15:8>(v6439)
  t359 = extract<63:56>(v6548)
  t360 = extract<55:48>(v6548)
  t361 = extract<47:40>(v6548)
  t362 = extract<39:32>(v6548)
  t363 = extract<31:24>(v6548)
  t364 = extract<23:16>(v6548)
  t365 = extract<15:8>(v6548)
  t366 = extract<63:56>(v6642)
  t367 = extract<55:48>(v6642)
  t368 = extract<47:40>(v6642)
  t369 = extract<39:32>(v6642)
  t370 = extract<31:24>(v6642)
  t371 = extract<23:16>(v6642)
  t372 = extract<15:8>(v6642)
  t373 = extract<63:56>(v6709)
  t374 = extract<55:48>(v6709)
  t375 = extract<47:40>(v6709)
  t376 = extract<39:32>(v6709)
  t377 = extract<31:24>(v6709)
  t378 = extract<23:16>(v6709)
  t379 = extract<15:8>(v6709)
  t380 = extract<63:56>(v6821)
  t381 = extract<55:48>(v6821)
  t382 = extract<47:40>(v6821)
  t383 = extract<39:32>(v6821)
  t384 = extract<31:24>(v6821)
  t385 = extract<23:16>(v6821)
  t386 = extract<15:8>(v6821)
  t387 = extract<63:56>(v6878)
  t388 = extract<55:48>(v6878)
  t389 = extract<47:40>(v6878)
  t390 = extract<39:32>(v6878)
  t391 = extract<31:24>(v6878)
  t392 = extract<23:16>(v6878)
  t393 = extract<15:8>(v6878)
  t394 = extract<63:56>(v7159)
  t395 = extract<55:48>(v7159)
  t396 = extract<47:40>(v7159)
  t397 = extract<39:32>(v7159)
  t398 = extract<31:24>(v7159)
  t399 = extract<23:16>(v7159)
  t400 = extract<15:8>(v7159)
  t401 = extract<63:56>(v7163)
  t402 = extract<55:48>(v7163)
  t403 = extract<47:40>(v7163)
  t404 = extract<39:32>(v7163)
  t405 = extract<31:24>(v7163)
  t406 = extract<23:16>(v7163)
  t407 = extract<15:8>(v7163)
  t408 = extract<63:56>(v7179)
  t409 = extract<55:48>(v7179)
  t410 = extract<47:40>(v7179)
  t411 = extract<39:32>(v7179)
  t412 = extract<31:24>(v7179)
  t413 = extract<23:16>(v7179)
  t414 = extract<15:8>(v7179)
  t415 = extract<63:56>(v7137)
  t416 = extract<55:48>(v7137)
  t417 = extract<47:40>(v7137)
  t418 = extract<39:32>(v7137)
  t419 = extract<31:24>(v7137)
  t420 = extract<23:16>(v7137)
  t421 = extract<15:8>(v7137)
  t422 = extract<63:56>(v7171)
  t423 = extract<55:48>(v7171)
  t424 = extract<47:40>(v7171)
  t425 = extract<39:32>(v7171)
  t426 = extract<31:24>(v7171)
  t427 = extract<23:16>(v7171)
  t428 = extract<15:8>(v7171)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811a54c8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18108f2d1: mov rbp, rsp
    rbp = v2770;

    // 0x18108f2db: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x18108f2e3: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x18108f2ef: mov rax, r11
    rax = v2792;

    // 0x18108f34f: imul r9, rax
    r9 = v2800;

    // 0x18108f353: mov rdx, rsi
    rdx = v2794;

    // 0x18108f36a: setb bl
    rbx = t1;

    // 0x18108f393: mov rsi, r11
    rsi = v2792;

    // 0x18108f396: xor rsi, rax
    rsi = v2970;

    // 0x18108f39d: mov rcx, rsi
    rcx = v2981;

    // 0x18108f3a4: mov rdi, rsi
    rdi = v2981;

    // 0x18108f3b5: mov r8, rdi
    r8 = v3017;

    // 0x18108f3c2: mov rsi, r11
    rsi = v2792;

    // 0x18108f3c5: xor rsi, rax
    rsi = v3023;

    // 0x18108f3cc: mov rcx, rsi
    rcx = v3034;

    // 0x18108f3d3: mov rdi, rsi
    rdi = v3034;

    // 0x18108f3e7: mov r14, r8
    r14 = v3021;

    // 0x18108f3f7: mov r8, rax
    r8 = v3085;

    // 0x18108f40b: mov rsi, r11
    rsi = v2792;

    // 0x18108f40e: xor rsi, rax
    rsi = v3105;

    // 0x18108f415: mov rcx, rsi
    rcx = v3116;

    // 0x18108f41c: mov rdi, rsi
    rdi = v3116;

    // 0x18108f448: mov rax, r8
    rax = v3092;

    // 0x18108f45b: mov rdi, r11
    rdi = v2792;

    // 0x18108f45e: xor rdi, rsi
    rdi = v3205;

    // 0x18108f465: mov rcx, rdi
    rcx = v3216;

    // 0x18108f46c: mov r8, rdi
    r8 = v3216;

    // 0x18108f4a4: mov r10, rcx
    r10 = v3296;

    // 0x18108f4b5: mov rsi, r11
    rsi = v2792;

    // 0x18108f4b8: xor rsi, rax
    rsi = v3316;

    // 0x18108f4bf: mov rcx, rsi
    rcx = v3327;

    // 0x18108f4c6: mov rdi, rsi
    rdi = v3327;

    // 0x18108f4d3: mov r14, rdi
    r14 = v3356;

    // 0x18108f4e0: mov r8, r11
    r8 = v2792;

    // 0x18108f4e3: xor r8, rdi
    r8 = v3365;

    // 0x18108f4ea: mov rcx, r8
    rcx = v3376;

    // 0x18108f4f1: mov rsi, r8
    rsi = v3376;

    // 0x18108f513: mov rdi, r11
    rdi = v2792;

    // 0x18108f516: xor rdi, rax
    rdi = v3427;

    // 0x18108f51d: mov rcx, rdi
    rcx = v3438;

    // 0x18108f524: mov r8, rdi
    r8 = v3438;

    // 0x18108f545: mov r15, r14
    r15 = v3405;

    // 0x18108f57c: mov rdi, r11
    rdi = v2792;

    // 0x18108f57f: xor rdi, rsi
    rdi = v3551;

    // 0x18108f586: mov rcx, rdi
    rcx = v3562;

    // 0x18108f58d: mov r8, rdi
    r8 = v3562;

    // 0x18108f5d6: or rax, rcx
    rax = v3672;

    // 0x18108f5d9: or rax, r10
    rax = v3679;

    // 0x18108f5e6: imul rcx, rax
    rcx = v3693;

    // 0x18108f601: imul rcx, rax
    rcx = v3709;

    // 0x18108f61b: imul rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x18108f638: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18108f640: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18108f64c: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18108f655: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18108f664: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18108f670: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18108f67f: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18108f687: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18108f693: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18108f6a2: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18108f6c9: mov r8, r11
    r8 = v2792;

    // 0x18108f6e9: mov rsi, rdx
    rsi = v3962;

    // 0x18108f6f0: or rax, rsi
    rax = v3909;

    // 0x18108f6f3: mov r13, r11
    r13 = v2792;

    // 0x18108f71c: or rax, rcx
    rax = v4024;

    // 0x18108f71f: mov rcx, rdi
    rcx = v3876;

    // 0x18108f725: mov r10, qword ptr [rbp - 0x10]
    r10 = v2874;

    // 0x18108f729: imul rcx, r10
    rcx = v4040;

    // 0x18108f737: mov rdx, r11
    rdx = v2792;

    // 0x18108f744: mov r9, r11
    r9 = v2792;

    // 0x18108f758: or rdi, rsi
    rdi = v4067;

    // 0x18108f768: mov r14, qword ptr [rbp - 0x20]
    r14 = v2855;

    // 0x18108f76c: imul rdi, r14
    rdi = v4142;

    // 0x18108f782: mov rsi, rdx
    rsi = v4182;

    // 0x18108f789: or rcx, rsi
    rcx = v4158;

    // 0x18108f7ae: or rcx, rax
    rcx = v4235;

    // 0x18108f7b8: imul rdx, r10
    rdx = v4251;

    // 0x18108f7db: or rsi, rax
    rsi = v4267;

    // 0x18108f7e4: mov r10, r14
    r10 = v4150;

    // 0x18108f7e7: imul rsi, r14
    rsi = v4314;

    // 0x18108f7f8: mov r14, qword ptr [rbp - 0x28]
    r14 = v4123;

    // 0x18108f807: or rax, r8
    rax = v4330;

    // 0x18108f82a: or rax, rdx
    rax = v4407;

    // 0x18108f842: mov rdi, r8
    rdi = v4441;

    // 0x18108f848: mov r13, qword ptr [rbp - 0x10]
    r13 = v2874;

    // 0x18108f84c: imul rdi, r13
    rdi = v4445;

    // 0x18108f860: or r9, rdx
    r9 = v4434;

    // 0x18108f86c: mov rbx, r10
    rbx = v4322;

    // 0x18108f86f: imul r9, r10
    r9 = v4516;

    // 0x18108f873: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x18108f888: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3863;

    // 0x18108f88c: sub ecx, edx
    rcx = t2;

    // 0x18108f88e: imul ecx, ebx
    rcx = t2;

    // 0x18108f891: add ecx, edx
    rcx = t3;

    // 0x18108f8a5: mov r9, rsi
    r9 = v4530;

    // 0x18108f8a8: mov rax, r8
    rax = v4441;

    // 0x18108f8ab: mov rdi, r8
    rdi = v4441;

    // 0x18108f8b1: mov rdx, rax
    rdx = v4600;

    // 0x18108f8c4: imul rsi, r13
    rsi = v4620;

    // 0x18108f8e9: mov rdx, rax
    rdx = v4600;

    // 0x18108f8fc: imul rsi, r13
    rsi = v4682;

    // 0x18108f910: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3837;

    // 0x18108f935: imul rdx, r13
    rdx = v4744;

    // 0x18108f95f: imul rsi, r10
    rsi = v4783;

    // 0x18108f966: mov rax, r11
    rax = v2792;

    // 0x18108f969: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3809;

    // 0x18108f96d: sub rax, rdx
    rax = t4;

    // 0x18108f970: imul rax, r10
    rax = v4823;

    // 0x18108f974: add rax, rdx
    rax = t5;

    // 0x18108f992: mov r12, r9
    r12 = v4594;

    // 0x18108f9a8: imul rdx, r10
    rdx = v4885;

    // 0x18108f9b6: mov rsi, r11
    rsi = v2792;

    // 0x18108f9b9: xor rsi, rax
    rsi = v4897;

    // 0x18108f9c0: mov rcx, rsi
    rcx = v4908;

    // 0x18108f9c7: mov r13, rsi
    r13 = v4908;

    // 0x18108f9db: mov r10, r11
    r10 = v2792;

    // 0x18108f9de: xor r10, r9
    r10 = v4937;

    // 0x18108f9e5: mov rcx, r10
    rcx = v4948;

    // 0x18108f9ec: mov r8, r10
    r8 = v4948;

    // 0x18108fa0e: mov r9, r11
    r9 = v2792;

    // 0x18108fa11: xor r9, rsi
    r9 = v4999;

    // 0x18108fa18: mov rcx, r9
    rcx = v5010;

    // 0x18108fa1f: mov rax, r9
    rax = v5010;

    // 0x18108fa3d: mov r9, r11
    r9 = v2792;

    // 0x18108fa40: xor r9, rsi
    r9 = v5057;

    // 0x18108fa47: mov rcx, r9
    rcx = v5068;

    // 0x18108fa4e: mov r10, r9
    r10 = v5068;

    // 0x18108fa9f: mov r10, r11
    r10 = v2792;

    // 0x18108faa2: xor r10, r9
    r10 = v5166;

    // 0x18108faa9: mov rcx, r10
    rcx = v5177;

    // 0x18108fab0: mov rbx, r10
    rbx = v5177;

    // 0x18108fada: mov r9, rdx
    r9 = v5260;

    // 0x18108fae7: mov r14, qword ptr [rbp - 0x58]
    r14 = v3783;

    // 0x18108faeb: mov r10, r14
    r10 = v5266;

    // 0x18108faee: xor r10, rdx
    r10 = t6;

    // 0x18108faf1: imul r10, rdx
    r10 = t7;

    // 0x18108faf5: mov rcx, r10
    rcx = v5277;

    // 0x18108faf8: shr rcx, 0x3c
    rcx = t8;

    // 0x18108fafc: mov r8, r10
    r8 = v5277;

    // 0x18108faff: shr r8, 0x20
    r8 = t9;

    // 0x18108fb03: shr r8, cl
    r8 = t10;

    // 0x18108fb0d: xor r8, r10
    r8 = t11;

    // 0x18108fb10: imul r8, rdx
    r8 = t12;

    // 0x18108fb1e: mov rsi, r14
    rsi = v5266;

    // 0x18108fb21: xor rsi, rdx
    rsi = t13;

    // 0x18108fb24: imul rsi, rdx
    rsi = t14;

    // 0x18108fb28: mov rcx, rsi
    rcx = v5346;

    // 0x18108fb2b: shr rcx, 0x3c
    rcx = t15;

    // 0x18108fb2f: mov r10, rsi
    r10 = v5346;

    // 0x18108fb32: shr r10, 0x20
    r10 = t16;

    // 0x18108fb36: shr r10, cl
    r10 = t17;

    // 0x18108fb39: xor r10, rsi
    r10 = t18;

    // 0x18108fb3c: imul r10, rdx
    r10 = t19;

    // 0x18108fb40: xor r8, r10
    r8 = t20;

    // 0x18108fb4d: xor rdx, r8
    rdx = t21;

    // 0x18108fb5a: mov rbx, r14
    rbx = v5266;

    // 0x18108fb5d: xor rbx, r8
    rbx = t22;

    // 0x18108fb60: imul rbx, r8
    rbx = t23;

    // 0x18108fb64: mov rcx, rbx
    rcx = v5413;

    // 0x18108fb67: shr rcx, 0x3c
    rcx = t24;

    // 0x18108fb6b: mov rsi, rbx
    rsi = v5413;

    // 0x18108fb6e: shr rsi, 0x20
    rsi = t25;

    // 0x18108fb72: shr rsi, cl
    rsi = t26;

    // 0x18108fb75: xor rsi, rbx
    rsi = t27;

    // 0x18108fb78: imul rsi, r8
    rsi = t28;

    // 0x18108fb7c: xor rsi, r10
    rsi = t29;

    // 0x18108fb89: mov rbx, r14
    rbx = v5266;

    // 0x18108fb8c: xor rbx, r8
    rbx = t30;

    // 0x18108fb8f: imul rbx, r8
    rbx = t31;

    // 0x18108fb93: mov rcx, rbx
    rcx = v5471;

    // 0x18108fb96: shr rcx, 0x3c
    rcx = t32;

    // 0x18108fb9a: mov r15, rbx
    r15 = v5471;

    // 0x18108fb9d: shr r15, 0x20
    r15 = t33;

    // 0x18108fba1: shr r15, cl
    r15 = t34;

    // 0x18108fbae: xor rcx, rsi
    rcx = t35;

    // 0x18108fbb1: or rcx, rdx
    rcx = t36;

    // 0x18108fbb4: xor r15, rbx
    r15 = t37;

    // 0x18108fbb7: imul r15, r8
    r15 = t38;

    // 0x18108fbbb: xor r15, r10
    r15 = t39;

    // 0x18108fbc8: xor rdx, r15
    rdx = t40;

    // 0x18108fbcf: mov r9, r12
    r9 = v4865;

    // 0x18108fbd5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2874;

    // 0x18108fbe9: sub rsi, rax
    rsi = v5571;

    // 0x18108fbec: imul rsi, rdi
    rsi = v5573;

    // 0x18108fbf3: or rdx, rcx
    rdx = t41;

    // 0x18108fbf6: sete r8b
    r8 = t42;

    // 0x18108fc04: mov r12, r14
    r12 = v5266;

    // 0x18108fc07: xor r12, r15
    r12 = t43;

    // 0x18108fc0a: imul r12, r15
    r12 = t44;

    // 0x18108fc0e: mov rcx, r12
    rcx = v5612;

    // 0x18108fc11: shr rcx, 0x3c
    rcx = t45;

    // 0x18108fc15: mov rdx, r12
    rdx = v5612;

    // 0x18108fc18: shr rdx, 0x20
    rdx = t46;

    // 0x18108fc1c: shr rdx, cl
    rdx = t47;

    // 0x18108fc1f: mov r14, r8
    r14 = v5599;

    // 0x18108fc22: and r14d, ebx
    r14 = t48;

    // 0x18108fc25: xor rdx, r12
    rdx = t49;

    // 0x18108fc28: imul rdx, r15
    rdx = t50;

    // 0x18108fc2c: xor rdx, r10
    rdx = t51;

    // 0x18108fc2f: add rsi, rax
    rsi = v5581;

    // 0x18108fc32: mov rax, rdx
    rax = v5662;

    // 0x18108fc35: sub rax, rsi
    rax = t52;

    // 0x18108fc42: add r10, rax
    r10 = t53;

    // 0x18108fc45: imul r10, r14
    r10 = t54;

    // 0x18108fc4d: add r10, rsi
    r10 = t55;

    // 0x18108fc5a: mov r15, r11
    r15 = v2792;

    // 0x18108fc5d: xor r15, rax
    r15 = v5720;

    // 0x18108fc64: mov rcx, r15
    rcx = v5731;

    // 0x18108fc6b: mov rsi, r15
    rsi = v5731;

    // 0x18108fc90: sub rax, r10
    rax = t56;

    // 0x18108fc96: imul rax, rdi
    rax = v5789;

    // 0x18108fca1: sub rsi, r10
    rsi = t57;

    // 0x18108fca4: sub rsi, rax
    rsi = t58;

    // 0x18108fcb1: xor r11, r12
    r11 = v5830;

    // 0x18108fcb8: mov rcx, r11
    rcx = v5839;

    // 0x18108fcbf: mov r15, r11
    r15 = v5839;

    // 0x18108fcd3: add rcx, rsi
    rcx = t59;

    // 0x18108fce4: mov r11, qword ptr [rbp - 0x40]
    r11 = v3296;

    // 0x18108fcec: lea rsi, [rax + rcx]
    rsi = v5799;

    // 0x18108fcf0: add rsi, r10
    rsi = t60;

    // 0x18108fcf3: sub r15, r10
    r15 = t61;

    // 0x18108fcf6: sub r15, rax
    r15 = t62;

    // 0x18108fcf9: sub r15, rcx
    r15 = v5920;

    // 0x18108fd06: sub rcx, rsi
    rcx = t63;

    // 0x18108fd0e: imul rcx, r8
    rcx = v5938;

    // 0x18108fd12: sub r15, rcx
    r15 = t64;

    // 0x18108fd1f: add r10, r15
    r10 = t65;

    // 0x18108fd22: add rsi, qword ptr [rbp - 0x70]
    rsi = t66;

    // 0x18108fd26: add rsi, rcx
    rsi = t67;

    // 0x18108fd33: add r9, rsi
    r9 = t68;

    // 0x18108fd36: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3632;

    // 0x18108fd41: add r9, r10
    r9 = v5988;

    // 0x18108fd48: mov rax, qword ptr [rbp - 0x90]
    rax = v3796;

    // 0x18108fd4f: mov r10, rax
    r10 = v6021;

    // 0x18108fd52: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3809;

    // 0x18108fd56: sub r10, rcx
    r10 = t69;

    // 0x18108fd59: mov r15, r14
    r15 = v5644;

    // 0x18108fd5c: or r15, qword ptr [rbp - 0x18]
    r15 = t70;

    // 0x18108fd60: imul r10, r15
    r10 = t71;

    // 0x18108fd64: mov rsi, r11
    rsi = v5896;

    // 0x18108fd67: or rsi, rdi
    rsi = v5797;

    // 0x18108fd6a: mov r14, qword ptr [rbp - 0x58]
    r14 = v3783;

    // 0x18108fd6e: sub r14, rcx
    r14 = t72;

    // 0x18108fd71: sub r14, r10
    r14 = t73;

    // 0x18108fd74: mov r11, rsi
    r11 = v6050;

    // 0x18108fd77: imul r11, r14
    r11 = v6067;

    // 0x18108fd7b: add r10, r11
    r10 = t74;

    // 0x18108fd7e: sub r14, r11
    r14 = t75;

    // 0x18108fd81: add rcx, r10
    rcx = t76;

    // 0x18108fd84: neg r10
    r10 = t77;

    // 0x18108fd87: imul r10, r8
    r10 = v6105;

    // 0x18108fd8b: add rcx, r10
    rcx = t78;

    // 0x18108fd8e: sub r14, r10
    r14 = t79;

    // 0x18108fd95: add r14, rcx
    r14 = v6117;

    // 0x18108fda2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2794;

    // 0x18108fda9: sub rax, r11
    rax = t80;

    // 0x18108fdb6: add r10, rax
    r10 = t81;

    // 0x18108fdb9: or rsi, r15
    rsi = t82;

    // 0x18108fdbc: imul rsi, r10
    rsi = t83;

    // 0x18108fdd0: sub r12, rsi
    r12 = t84;

    // 0x18108fddd: add rax, r12
    rax = t85;

    // 0x18108fde0: sub r10, rsi
    r10 = t86;

    // 0x18108fde3: add rsi, r11
    rsi = t87;

    // 0x18108fdea: imul rax, r8
    rax = v6212;

    // 0x18108fdee: sub r10, rax
    r10 = t88;

    // 0x18108fdf1: add rsi, rax
    rsi = t89;

    // 0x18108fdfe: add rax, rsi
    rax = t90;

    // 0x18108fe05: add rax, r10
    rax = v6269;

    // 0x18108fe15: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3822;

    // 0x18108fe1c: sub rcx, r11
    rcx = t91;

    // 0x18108fe29: add r12, rcx
    r12 = t92;

    // 0x18108fe2c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3272;

    // 0x18108fe43: mov rsi, rbx
    rsi = v5996;

    // 0x18108fe46: or rsi, r8
    rsi = v5946;

    // 0x18108fe50: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x18108fe5a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3727;

    // 0x18108fe70: setne al
    rax = t93;

    // 0x18108fe73: or al, byte ptr [rbp - 3]
    rax = t93;

    // 0x18108fe76: and al, byte ptr [rbp - 4]
    rax = t94;

    // 0x18108fe7c: or rax, rsi
    rax = v6338;

    // 0x18108fe7f: imul rax, r12
    rax = v6310;

    // 0x18108fe90: add r14, rax
    r14 = t95;

    // 0x18108feb4: mov rax, r11
    rax = v6469;

    // 0x18108feb7: mov r12, qword ptr [rbp - 0x68]
    r12 = v3837;

    // 0x18108febb: sub rax, r12
    rax = t96;

    // 0x18108febe: imul rax, r15
    rax = t97;

    // 0x18108fecc: imul r14, r12
    r14 = t98;

    // 0x18108fed0: sub r14, rax
    r14 = t99;

    // 0x18108fed3: mov r9, qword ptr [rbp - 0x88]
    r9 = v5797;

    // 0x18108feda: imul r14, r9
    r14 = v6499;

    // 0x18108fede: add r14, rax
    r14 = t100;

    // 0x18108fee1: add r12, r14
    r12 = t101;

    // 0x18108fee4: or rsi, qword ptr [rbp - 0x40]
    rsi = v6338;

    // 0x18108fee8: neg r14
    r14 = t102;

    // 0x18108feeb: imul r14, rsi
    r14 = v6536;

    // 0x18108feef: add r14, r12
    r14 = t103;

    // 0x18108fef9: mov rax, qword ptr [rbp - 0xc8]
    rax = v3742;

    // 0x18108ff07: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3850;

    // 0x18108ff0e: sub r11, r14
    r11 = t104;

    // 0x18108ff11: imul r11, r15
    r11 = t105;

    // 0x18108ff1f: imul rax, r14
    rax = t106;

    // 0x18108ff23: sub rax, r11
    rax = t107;

    // 0x18108ff26: imul rax, r9
    rax = v6600;

    // 0x18108ff2a: mov r12, r9
    r12 = v6507;

    // 0x18108ff2d: add rax, r11
    rax = t108;

    // 0x18108ff30: add r14, rax
    r14 = t109;

    // 0x18108ff33: neg rax
    rax = t110;

    // 0x18108ff36: imul rax, rsi
    rax = v6630;

    // 0x18108ff3a: add rax, r14
    rax = t111;

    // 0x18108ff48: mov r9, qword ptr [rbp - 0x60]
    r9 = v3863;

    // 0x18108ff4c: mov rsi, r9
    rsi = v6663;

    // 0x18108ff4f: and rsi, 0xffffffffffff0000
    rsi = t112;

    // 0x18108ff56: or rax, rsi
    rax = t113;

    // 0x18108ff59: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2825;

    // 0x18108ff60: or rsi, r10
    rsi = v6329;

    // 0x18108ff63: sub r9, rax
    r9 = t114;

    // 0x18108ff66: or rsi, rbx
    rsi = v5996;

    // 0x18108ff6d: add rsi, rax
    rsi = v6674;

    // 0x18108ff84: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3770;

    // 0x18108ff8b: mov rsi, r10
    rsi = v6737;

    // 0x18108ff8e: mov r11, qword ptr [rbp - 0x70]
    r11 = v3757;

    // 0x18108ffa8: imul rax, r15
    rax = t115;

    // 0x18108ffac: add rax, r13
    rax = t116;

    // 0x18108ffb9: sub rsi, rax
    rsi = t117;

    // 0x18108ffbc: add rax, r11
    rax = t118;

    // 0x18108ffc9: add rdi, rax
    rdi = t119;

    // 0x18108ffcc: imul rsi, r12
    rsi = v6791;

    // 0x18108ffd0: add rdi, rsi
    rdi = t120;

    // 0x18108ffe4: add rax, rdx
    rax = t121;

    // 0x18108ffe7: mov rsi, r11
    rsi = v6741;

    // 0x18108ffed: mov r14, r10
    r14 = v6737;

    // 0x18108fffd: mov r8, qword ptr [rbp - 0x10]
    r8 = v5644;

    // 0x181090001: imul rax, r8
    rax = t122;

    // 0x181090005: add rdx, rax
    rdx = t123;

    // 0x181090019: mov rax, qword ptr [rbp - 0x20]
    rax = v5306;

    // 0x181090039: add rsi, rdi
    rsi = v6911;

    // 0x18109003c: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6913;

    // 0x181090051: imul r9, r8
    r9 = t124;

    // 0x181090055: sub rdi, r9
    rdi = t125;

    // 0x181090062: add r8, rdi
    r8 = t126;

    // 0x181090065: imul r8, r12
    r8 = v6957;

    // 0x181090069: sub rdi, r8
    rdi = t127;

    // 0x181090076: add rax, rdi
    rax = t128;

    // 0x18109007e: sub rdi, rax
    rdi = v6969;

    // 0x18109008b: add r10, rdi
    r10 = t129;

    // 0x18109008e: imul r10, qword ptr [rbp - 0x30]
    r10 = v7001;

    // 0x181090093: sub rdi, r10
    rdi = t130;

    // 0x1810900a0: add r11, rdi
    r11 = t131;

    // 0x1810900a7: add rdx, r14
    rdx = v6860;

    // 0x1810900ad: add rdx, r9
    rdx = t132;

    // 0x1810900b0: add rdx, r8
    rdx = t133;

    // 0x1810900b3: add rdx, rax
    rdx = v7059;

    // 0x1810900b6: add rdx, r10
    rdx = t134;

    // 0x1810900b9: add rdx, r11
    rdx = v7075;

    // 0x1810900c6: add rax, rdx
    rax = t135;

    // 0x1810900c9: add rax, qword ptr [rbp - 0x38]
    rax = t136;

    // 0x1810900cd: mov r12, rcx
    r12 = v6352;

    // 0x1810900d7: pop rbp
    rbp = v2057;

    // 0x180406879: mov rsp, r12
    rsp = v7109;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6365;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6137;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6281;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6439;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6548;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6567;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6642;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6709;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7153;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7151;

    // 0x180185aad: mov rdx, rcx
    rdx = v7151;

    // 0x180185ab0: imul rdx, rax
    rdx = t137;

    // 0x180185ab4: mov r15, rdx
    r15 = v7303;

    // 0x180185ab7: shr r15, 0x20
    r15 = t138;

    // 0x180185abb: mov rcx, rdx
    rcx = v7303;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t139;

    // 0x180185ac2: shr r15, cl
    r15 = t140;

    // 0x180185ac5: xor r15, rdx
    r15 = t141;

    // 0x180185ac8: imul r15, rax
    r15 = t142;

    // 0x180185acc: xor r15, rbx
    r15 = t143;

    // 0x180185ad9: imul rax, r15
    rax = t144;

    // 0x180185ae4: neg rax
    rax = t145;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t146;

    // 0x180185b00: neg rax
    rax = t147;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t148;

    // 0x180185b1c: neg rax
    rax = t149;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t150;

    // 0x180185b38: neg rax
    rax = t151;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t152;

    // 0x180185b57: xor r8, rbx
    r8 = t153;

    // 0x180185b5a: xor r8, rax
    r8 = t154;

    // 0x180185b67: imul rax, r15
    rax = t155;

    // 0x180185b72: sub r9, rax
    r9 = t156;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee7f = t164;
    *(uint8_t*)0x7fff001fee7e = t165;
    *(uint8_t*)0x7fff001fee7d = t166;
    *(uint8_t*)0x7fff001fee7c = t167;
    *(uint8_t*)0x7fff001fee7b = t168;
    *(uint8_t*)0x7fff001fee7a = t169;
    *(uint8_t*)0x7fff001fee79 = t170;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t171;
    *(uint8_t*)0x7fff001fee26 = t172;
    *(uint8_t*)0x7fff001fee25 = t173;
    *(uint8_t*)0x7fff001fee24 = t174;
    *(uint8_t*)0x7fff001fee23 = t175;
    *(uint8_t*)0x7fff001fee22 = t176;
    *(uint8_t*)0x7fff001fee21 = t177;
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
    *(uint8_t*)0x7fff001feebf = t178;
    *(uint8_t*)0x7fff001feebe = t179;
    *(uint8_t*)0x7fff001feebd = t180;
    *(uint8_t*)0x7fff001feebc = t181;
    *(uint8_t*)0x7fff001feebb = t182;
    *(uint8_t*)0x7fff001feeba = t183;
    *(uint8_t*)0x7fff001feeb9 = t184;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t185;
    *(uint8_t*)0x7fff001feec6 = t186;
    *(uint8_t*)0x7fff001feec5 = t187;
    *(uint8_t*)0x7fff001feec4 = t188;
    *(uint8_t*)0x7fff001feec3 = t189;
    *(uint8_t*)0x7fff001feec2 = t190;
    *(uint8_t*)0x7fff001feec1 = t191;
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
    *(uint8_t*)0x7fff001feee7 = t192;
    *(uint8_t*)0x7fff001feee6 = t193;
    *(uint8_t*)0x7fff001feee5 = t194;
    *(uint8_t*)0x7fff001feee4 = t195;
    *(uint8_t*)0x7fff001feee3 = t196;
    *(uint8_t*)0x7fff001feee2 = t197;
    *(uint8_t*)0x7fff001feee1 = t198;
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
    *(uint8_t*)0x7fff001feeff = t199;
    *(uint8_t*)0x7fff001feefe = t200;
    *(uint8_t*)0x7fff001feefd = t201;
    *(uint8_t*)0x7fff001feefc = t202;
    *(uint8_t*)0x7fff001feefb = t203;
    *(uint8_t*)0x7fff001feefa = t204;
    *(uint8_t*)0x7fff001feef9 = t205;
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
    *(uint8_t*)0x7fff001fef0f = t206;
    *(uint8_t*)0x7fff001fef0e = t207;
    *(uint8_t*)0x7fff001fef0d = t208;
    *(uint8_t*)0x7fff001fef0c = t209;
    *(uint8_t*)0x7fff001fef0b = t210;
    *(uint8_t*)0x7fff001fef0a = t211;
    *(uint8_t*)0x7fff001fef09 = t212;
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
    *(uint8_t*)0x7fff001fef37 = t213;
    *(uint8_t*)0x7fff001fef36 = t214;
    *(uint8_t*)0x7fff001fef35 = t215;
    *(uint8_t*)0x7fff001fef34 = t216;
    *(uint8_t*)0x7fff001fef33 = t217;
    *(uint8_t*)0x7fff001fef32 = t218;
    *(uint8_t*)0x7fff001fef31 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef7f = t227;
    *(uint8_t*)0x7fff001fef7e = t228;
    *(uint8_t*)0x7fff001fef7d = t229;
    *(uint8_t*)0x7fff001fef7c = t230;
    *(uint8_t*)0x7fff001fef7b = t231;
    *(uint8_t*)0x7fff001fef7a = t232;
    *(uint8_t*)0x7fff001fef79 = t233;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t234;
    *(uint8_t*)0x7fff001fefbe = t235;
    *(uint8_t*)0x7fff001fefbd = t236;
    *(uint8_t*)0x7fff001fefbc = t237;
    *(uint8_t*)0x7fff001fefbb = t238;
    *(uint8_t*)0x7fff001fefba = t239;
    *(uint8_t*)0x7fff001fefb9 = t240;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f124a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811a54d9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811a54ea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18108f2d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18108f301: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2936fa0d6097a5bf;

    // 0x18108f307: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2825;

    // 0x18108f31b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2936fa0d6097a5c0;

    // 0x18108f32e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x64b68876639d4af0;

    // 0x18108f334: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2874;

    // 0x18108f342: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x64b68876639d4aef;

    // 0x18108f35a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x62;

    // 0x18108f367: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x48bb46ca142d9869;

    // 0x18108f36d: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18108f37a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x48bb46ca142d986a;

    // 0x18108f37d: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xe4;
    *(uint8_t*)0x7fff001fedee = 0x48;
    *(uint8_t*)0x7fff001feded = 0xac;
    *(uint8_t*)0x7fff001fedec = 0xb0;
    *(uint8_t*)0x7fff001fedeb = 0xc3;
    *(uint8_t*)0x7fff001fedea = 0x57;
    *(uint8_t*)0x7fff001fede9 = 0x31;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x18108f3fa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x90;
    *(uint8_t*)0x7fff001fed4e = 0x7d;
    *(uint8_t*)0x7fff001fed4d = 0xb1;
    *(uint8_t*)0x7fff001fed4c = 0x37;
    *(uint8_t*)0x7fff001fed4b = 0xcc;
    *(uint8_t*)0x7fff001fed4a = 0x5a;
    *(uint8_t*)0x7fff001fed49 = 0x39;
    *(uint64_t*)0x7fff001fed48 = v3085;

    // 0x18108f430: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3081;

    // 0x18108f441: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x5b;
    *(uint8_t*)0x7fff001fed56 = 0xd5;
    *(uint8_t*)0x7fff001fed55 = 0x76;
    *(uint8_t*)0x7fff001fed54 = 0xbd;
    *(uint8_t*)0x7fff001fed53 = 0x4b;
    *(uint8_t*)0x7fff001fed52 = 0xda;
    *(uint8_t*)0x7fff001fed51 = 0x9e;
    *(uint64_t*)0x7fff001fed50 = v3176;

    // 0x18108f490: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x6a;
    *(uint8_t*)0x7fff001fed5e = 0x28;
    *(uint8_t*)0x7fff001fed5d = 0x3a;
    *(uint8_t*)0x7fff001fed5c = 0x13;
    *(uint8_t*)0x7fff001fed5b = 0x85;
    *(uint8_t*)0x7fff001fed5a = 0x3f;
    *(uint8_t*)0x7fff001fed59 = 0x47;
    *(uint64_t*)0x7fff001fed58 = v3272;

    // 0x18108f4a7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3296;

    // 0x18108f548: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x3a;
    *(uint8_t*)0x7fff001fed9e = 0xa6;
    *(uint8_t*)0x7fff001fed9d = 0x63;
    *(uint8_t*)0x7fff001fed9c = 0x12;
    *(uint8_t*)0x7fff001fed9b = 0x13;
    *(uint8_t*)0x7fff001fed9a = 0x2b;
    *(uint8_t*)0x7fff001fed99 = 0x3f;
    *(uint64_t*)0x7fff001fed98 = v3405;

    // 0x18108f55e: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2855;

    // 0x18108f568: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18108f5ae: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x71b978fead8f1d07;

    // 0x18108f5be: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3632;

    // 0x18108f5ca: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x62;

    // 0x18108f621: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t241;
    *(uint8_t*)0x7fff001fed7e = t242;
    *(uint8_t*)0x7fff001fed7d = t243;
    *(uint8_t*)0x7fff001fed7c = t244;
    *(uint8_t*)0x7fff001fed7b = t245;
    *(uint8_t*)0x7fff001fed7a = t246;
    *(uint8_t*)0x7fff001fed79 = t247;
    *(uint64_t*)0x7fff001fed78 = v3727;

    // 0x18108f631: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3742;

    // 0x18108f63c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe9;
    *(uint8_t*)0x7fff001fedc6 = 0x50;
    *(uint8_t*)0x7fff001fedc5 = 0x9c;
    *(uint8_t*)0x7fff001fedc4 = 0x69;
    *(uint8_t*)0x7fff001fedc3 = 0xd8;
    *(uint8_t*)0x7fff001fedc2 = 0x8b;
    *(uint8_t*)0x7fff001fedc1 = 0x42;
    *(uint64_t*)0x7fff001fedc0 = v3757;

    // 0x18108f645: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v3770;

    // 0x18108f651: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t248;
    *(uint8_t*)0x7fff001fedde = t249;
    *(uint8_t*)0x7fff001feddd = t250;
    *(uint8_t*)0x7fff001feddc = t251;
    *(uint8_t*)0x7fff001feddb = t252;
    *(uint8_t*)0x7fff001fedda = t253;
    *(uint8_t*)0x7fff001fedd9 = t254;
    *(uint64_t*)0x7fff001fedd8 = v3783;

    // 0x18108f65d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t255;
    *(uint8_t*)0x7fff001feda6 = t256;
    *(uint8_t*)0x7fff001feda5 = t257;
    *(uint8_t*)0x7fff001feda4 = t258;
    *(uint8_t*)0x7fff001feda3 = t259;
    *(uint8_t*)0x7fff001feda2 = t260;
    *(uint8_t*)0x7fff001feda1 = t261;
    *(uint64_t*)0x7fff001feda0 = v3796;

    // 0x18108f66c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t262;
    *(uint8_t*)0x7fff001fede6 = t263;
    *(uint8_t*)0x7fff001fede5 = t264;
    *(uint8_t*)0x7fff001fede4 = t265;
    *(uint8_t*)0x7fff001fede3 = t266;
    *(uint8_t*)0x7fff001fede2 = t267;
    *(uint8_t*)0x7fff001fede1 = t268;
    *(uint64_t*)0x7fff001fede0 = v3809;

    // 0x18108f678: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t269;
    *(uint8_t*)0x7fff001fed86 = t270;
    *(uint8_t*)0x7fff001fed85 = t271;
    *(uint8_t*)0x7fff001fed84 = t272;
    *(uint8_t*)0x7fff001fed83 = t273;
    *(uint8_t*)0x7fff001fed82 = t274;
    *(uint8_t*)0x7fff001fed81 = t275;
    *(uint64_t*)0x7fff001fed80 = v3822;

    // 0x18108f68f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t276;
    *(uint8_t*)0x7fff001fedce = t277;
    *(uint8_t*)0x7fff001fedcd = t278;
    *(uint8_t*)0x7fff001fedcc = t279;
    *(uint8_t*)0x7fff001fedcb = t280;
    *(uint8_t*)0x7fff001fedca = t281;
    *(uint8_t*)0x7fff001fedc9 = t282;
    *(uint64_t*)0x7fff001fedc8 = v3837;

    // 0x18108f69b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t283;
    *(uint8_t*)0x7fff001fed76 = t284;
    *(uint8_t*)0x7fff001fed75 = t285;
    *(uint8_t*)0x7fff001fed74 = t286;
    *(uint8_t*)0x7fff001fed73 = t287;
    *(uint8_t*)0x7fff001fed72 = t288;
    *(uint8_t*)0x7fff001fed71 = t289;
    *(uint64_t*)0x7fff001fed70 = v3850;

    // 0x18108f6aa: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t290;
    *(uint8_t*)0x7fff001fedd6 = t291;
    *(uint8_t*)0x7fff001fedd5 = t292;
    *(uint8_t*)0x7fff001fedd4 = t293;
    *(uint8_t*)0x7fff001fedd3 = t294;
    *(uint8_t*)0x7fff001fedd2 = t295;
    *(uint8_t*)0x7fff001fedd1 = t296;
    *(uint64_t*)0x7fff001fedd0 = v3863;

    // 0x18108f6b2: mov qword ptr [r9 + rdi], r11
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2792;

    // 0x18108f6c0: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18108f6d0: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x18108f6df: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f6fa: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f74b: cmp rsi, rdx
    *(bytes<0>*)<sym> = v4067;

    // 0x18108f761: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint64_t*)0x7fff001fee08 = v4123;

    // 0x18108f778: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f78c: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f7cd: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f7f1: cmp eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x18;

    // 0x18108f7fc: mov qword ptr [rdi + r14], r11
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v2792;

    // 0x18108f80a: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f850: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18108f858: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v2792;

    // 0x18108f885: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x3c;
    *(uint8_t*)0x7fff001fee0a = 0xa9;
    *(uint8_t*)0x7fff001fee09 = 0x1;
    *(uint32_t*)0x7fff001fee08 = 0x3ca90101;

    // 0x18108f88c: sub ecx, edx
    *(bytes<0>*)<sym> = t297;

    // 0x18108f891: add ecx, edx
    *(bytes<0>*)<sym> = t298;

    // 0x18108f893: mov word ptr [r9 + rax], cx
    *(uint8_t*)0x19 = t299;
    *(uint8_t*)0x18 = t300;
    *(uint16_t*)0x18 = t301;

    // 0x18108f8d8: mov qword ptr [rdx + rcx], r11
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x18108f914: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fedb7 = t302;
    *(uint8_t*)0x7fff001fedb6 = t303;
    *(uint8_t*)0x7fff001fedb5 = t304;
    *(uint8_t*)0x7fff001fedb4 = t305;
    *(uint8_t*)0x7fff001fedb3 = t306;
    *(uint8_t*)0x7fff001fedb2 = t307;
    *(uint8_t*)0x7fff001fedb1 = t308;
    *(uint64_t*)0x7fff001fedb0 = v4712;

    // 0x18108f981: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff057 = t309;
    *(uint8_t*)0x7fff001ff056 = t310;
    *(uint8_t*)0x7fff001ff055 = t311;
    *(uint8_t*)0x7fff001ff054 = t312;
    *(uint8_t*)0x7fff001ff053 = t313;
    *(uint8_t*)0x7fff001ff052 = t314;
    *(uint8_t*)0x7fff001ff051 = t315;
    *(uint64_t*)0x7fff001ff050 = v4835;

    // 0x18108faba: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x18108fad4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5ea5dbdc70b8daf9;

    // 0x18108fb09: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5306;

    // 0x18108fbdb: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5553;

    // 0x18108fc22: and r14d, ebx
    *(bytes<0>*)<sym> = t316;

    // 0x18108fc49: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t317;
    *(uint8_t*)0x7fff001fee26 = t318;
    *(uint8_t*)0x7fff001fee25 = t319;
    *(uint8_t*)0x7fff001fee24 = t320;
    *(uint8_t*)0x7fff001fee23 = t321;
    *(uint8_t*)0x7fff001fee22 = t322;
    *(uint8_t*)0x7fff001fee21 = t323;
    *(uint64_t*)0x7fff001fee20 = v5644;

    // 0x18108fc9a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5797;

    // 0x18108fd44: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t324;
    *(uint8_t*)0x7fff001fedfe = t325;
    *(uint8_t*)0x7fff001fedfd = t326;
    *(uint8_t*)0x7fff001fedfc = t327;
    *(uint8_t*)0x7fff001fedfb = t328;
    *(uint8_t*)0x7fff001fedfa = t329;
    *(uint8_t*)0x7fff001fedf9 = t330;
    *(uint64_t*)0x7fff001fedf8 = v6002;

    // 0x18108fde6: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5946;

    // 0x18108fe57: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t324;
    *(uint8_t*)0x7fff001fee46 = t325;
    *(uint8_t*)0x7fff001fee45 = t326;
    *(uint8_t*)0x7fff001fee44 = t327;
    *(uint8_t*)0x7fff001fee43 = t328;
    *(uint8_t*)0x7fff001fee42 = t329;
    *(uint8_t*)0x7fff001fee41 = t330;
    *(uint64_t*)0x7fff001fee40 = v6002;

    // 0x18108fe61: mov qword ptr [rcx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t331;
    *(uint8_t*)0x7fff001fee4e = t332;
    *(uint8_t*)0x7fff001fee4d = t333;
    *(uint8_t*)0x7fff001fee4c = t334;
    *(uint8_t*)0x7fff001fee4b = t335;
    *(uint8_t*)0x7fff001fee4a = t336;
    *(uint8_t*)0x7fff001fee49 = t337;
    *(uint64_t*)0x7fff001fee48 = v6365;

    // 0x18108fe65: mov qword ptr [rcx + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t338;
    *(uint8_t*)0x7fff001feebe = t339;
    *(uint8_t*)0x7fff001feebd = t340;
    *(uint8_t*)0x7fff001feebc = t341;
    *(uint8_t*)0x7fff001feebb = t342;
    *(uint8_t*)0x7fff001feeba = t343;
    *(uint8_t*)0x7fff001feeb9 = t344;
    *(uint64_t*)0x7fff001feeb8 = v6137;

    // 0x18108fe69: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t345;
    *(uint8_t*)0x7fff001feec6 = t346;
    *(uint8_t*)0x7fff001feec5 = t347;
    *(uint8_t*)0x7fff001feec4 = t348;
    *(uint8_t*)0x7fff001feec3 = t349;
    *(uint8_t*)0x7fff001feec2 = t350;
    *(uint8_t*)0x7fff001feec1 = t351;
    *(uint64_t*)0x7fff001feec0 = v6281;

    // 0x18108fe93: mov qword ptr [rcx + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t352;
    *(uint8_t*)0x7fff001feefe = t353;
    *(uint8_t*)0x7fff001feefd = t354;
    *(uint8_t*)0x7fff001feefc = t355;
    *(uint8_t*)0x7fff001feefb = t356;
    *(uint8_t*)0x7fff001feefa = t357;
    *(uint8_t*)0x7fff001feef9 = t358;
    *(uint64_t*)0x7fff001feef8 = v6439;

    // 0x18108fef2: mov qword ptr [rcx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t359;
    *(uint8_t*)0x7fff001fef36 = t360;
    *(uint8_t*)0x7fff001fef35 = t361;
    *(uint8_t*)0x7fff001fef34 = t362;
    *(uint8_t*)0x7fff001fef33 = t363;
    *(uint8_t*)0x7fff001fef32 = t364;
    *(uint8_t*)0x7fff001fef31 = t365;
    *(uint64_t*)0x7fff001fef30 = v6548;

    // 0x18108ff00: mov qword ptr [rcx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6567;

    // 0x18108ff3d: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t366;
    *(uint8_t*)0x7fff001fef66 = t367;
    *(uint8_t*)0x7fff001fef65 = t368;
    *(uint8_t*)0x7fff001fef64 = t369;
    *(uint8_t*)0x7fff001fef63 = t370;
    *(uint8_t*)0x7fff001fef62 = t371;
    *(uint8_t*)0x7fff001fef61 = t372;
    *(uint64_t*)0x7fff001fef60 = v6642;

    // 0x18108ff70: mov qword ptr [rcx + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t373;
    *(uint8_t*)0x7fff001fefbe = t374;
    *(uint8_t*)0x7fff001fefbd = t375;
    *(uint8_t*)0x7fff001fefbc = t376;
    *(uint8_t*)0x7fff001fefbb = t377;
    *(uint8_t*)0x7fff001fefba = t378;
    *(uint8_t*)0x7fff001fefb9 = t379;
    *(uint64_t*)0x7fff001fefb8 = v6709;

    // 0x18108ffd3: mov qword ptr [rcx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t380;
    *(uint8_t*)0x7fff001fefde = t381;
    *(uint8_t*)0x7fff001fefdd = t382;
    *(uint8_t*)0x7fff001fefdc = t383;
    *(uint8_t*)0x7fff001fefdb = t384;
    *(uint8_t*)0x7fff001fefda = t385;
    *(uint8_t*)0x7fff001fefd9 = t386;
    *(uint64_t*)0x7fff001fefd8 = v6821;

    // 0x181090008: mov qword ptr [rcx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t387;
    *(uint8_t*)0x7fff001fefe6 = t388;
    *(uint8_t*)0x7fff001fefe5 = t389;
    *(uint8_t*)0x7fff001fefe4 = t390;
    *(uint8_t*)0x7fff001fefe3 = t391;
    *(uint8_t*)0x7fff001fefe2 = t392;
    *(uint8_t*)0x7fff001fefe1 = t393;
    *(uint64_t*)0x7fff001fefe0 = v6878;

    // 0x18040687c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x180406881;

    // 0x180406889: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x18040688e;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t394;
    *(uint8_t*)0x7fff001feff6 = t395;
    *(uint8_t*)0x7fff001feff5 = t396;
    *(uint8_t*)0x7fff001feff4 = t397;
    *(uint8_t*)0x7fff001feff3 = t398;
    *(uint8_t*)0x7fff001feff2 = t399;
    *(uint8_t*)0x7fff001feff1 = t400;
    *(uint64_t*)0x7fff001feff0 = v7159;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t401;
    *(uint8_t*)0x7fff001fefee = t402;
    *(uint8_t*)0x7fff001fefed = t403;
    *(uint8_t*)0x7fff001fefec = t404;
    *(uint8_t*)0x7fff001fefeb = t405;
    *(uint8_t*)0x7fff001fefea = t406;
    *(uint8_t*)0x7fff001fefe9 = t407;
    *(uint64_t*)0x7fff001fefe8 = v7163;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7173;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t408;
    *(uint8_t*)0x7fff001fefde = t409;
    *(uint8_t*)0x7fff001fefdd = t410;
    *(uint8_t*)0x7fff001fefdc = t411;
    *(uint8_t*)0x7fff001fefdb = t412;
    *(uint8_t*)0x7fff001fefda = t413;
    *(uint8_t*)0x7fff001fefd9 = t414;
    *(uint64_t*)0x7fff001fefd8 = v7179;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t415;
    *(uint8_t*)0x7fff001fefd6 = t416;
    *(uint8_t*)0x7fff001fefd5 = t417;
    *(uint8_t*)0x7fff001fefd4 = t418;
    *(uint8_t*)0x7fff001fefd3 = t419;
    *(uint8_t*)0x7fff001fefd2 = t420;
    *(uint8_t*)0x7fff001fefd1 = t421;
    *(uint64_t*)0x7fff001fefd0 = v7137;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t422;
    *(uint8_t*)0x7fff001fefce = t423;
    *(uint8_t*)0x7fff001fefcd = t424;
    *(uint8_t*)0x7fff001fefcc = t425;
    *(uint8_t*)0x7fff001fefcb = t426;
    *(uint8_t*)0x7fff001fefca = t427;
    *(uint8_t*)0x7fff001fefc9 = t428;
    *(uint64_t*)0x7fff001fefc8 = v7171;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;
```
