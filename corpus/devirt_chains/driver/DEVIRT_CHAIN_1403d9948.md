# Devirtualized pseudocode — chain driver_1403d9948

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d9948` |
| seed | `0x66743f4acb7c3729` |
| insns_emulated | `3132` |
| expected_insns | `727` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fdf3c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 686 |
| raw mem_writes | 5746 |
| stmts after lifting | 1830 |
| constant-only writes before fold | 1030 |
| constant-only writes after fold  | 1030 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 513 |
| CSE duplicate RHS avoided | 93 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.73 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fdf3e
```

## CSE common sub-expressions

```
    t1 = (v3043 + v3468)
    t2 = (v4679 ^ v4675)
    t3 = (v4681 * v4675)
    t4 = (v4692 >> 0x3c)
    t5 = (v4701 >> 0x20)
    t6 = (v4703 >> (zext<64>(extract<7:0>(v4694)) & 0x3f))
    t7 = (v4710 ^ v4688)
    t8 = (v4726 ^ v4724)
    t9 = (v4728 * v4724)
   t10 = (v4739 >> 0x3c)
   t11 = (v4748 >> 0x20)
   t12 = (v4750 >> (zext<64>(extract<7:0>(v4741)) & 0x3f))
   t13 = (v4717 * v4675)
   t14 = (v4757 ^ v4735)
   t15 = (v4768 * v4724)
   t16 = (v4764 ^ v4775)
   t17 = (v4788 ^ v4786)
   t18 = (v4790 * v4786)
   t19 = (v4801 >> 0x3c)
   t20 = (v4810 >> 0x20)
   t21 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
   t22 = (v4826 ^ v4779)
   t23 = (v4819 ^ v4797)
   t24 = (v4835 * v4786)
   t25 = (v4842 ^ v4775)
   t26 = (v4853 ^ v4846)
   t27 = (v4855 | v4828)
   t28 = concat(0x0, ((v4907 == 1) ? 0x1 : 0x0))
   t29 = (v4913 ^ v4911)
   t30 = (v4915 * v4911)
   t31 = (v4926 >> 0x3c)
   t32 = (v4935 >> 0x20)
   t33 = (v4937 >> (zext<64>(extract<7:0>(v4928)) & 0x3f))
   t34 = concat(0x0, (((v4907 == 1) ? 0x1 : 0x0) & 0x1))
   t35 = (v4944 ^ v4922)
   t36 = (v4973 * v4911)
   t37 = (v4980 ^ v4775)
   t38 = concat(0x0, ((v5006 == 1) ? 0x1 : 0x0))
   t39 = (v5012 ^ v5010)
   t40 = (v5014 * v5010)
   t41 = (v5025 >> 0x3c)
   t42 = (v5034 >> 0x20)
   t43 = (v5036 >> (zext<64>(extract<7:0>(v5027)) & 0x3f))
   t44 = zext<?>(v5051)
   t45 = zext<?>(v5054)
   t46 = (v5043 ^ v5021)
   t47 = (v5062 * v5010)
   t48 = (v5069 ^ v4775)
   t49 = (v5073 - v5080)
   t50 = (v5100 ^ v5096)
   t51 = (v5102 * v5096)
   t52 = (v5113 >> 0x3c)
   t53 = (v5122 >> 0x20)
   t54 = (v5124 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
   t55 = (v5138 + v5088)
   t56 = (v5140 * v5055)
   t57 = (v5154 - v5148)
   t58 = (v5131 ^ v5109)
   t59 = (v5170 * v5096)
   t60 = (v5183 ^ v5181)
   t61 = (v5185 * v5181)
   t62 = (v5196 >> 0x3c)
   t63 = (v5205 >> 0x20)
   t64 = (v5207 >> (zext<64>(extract<7:0>(v5198)) & 0x3f))
   t65 = (v5214 ^ v5192)
   t66 = (v5221 * v5181)
   t67 = (v5177 ^ v5228)
   t68 = (v5239 ^ v5232)
   t69 = (v5250 ^ v5248)
   t70 = (v5252 * v5248)
   t71 = (v5263 >> 0x3c)
   t72 = (v5272 >> 0x20)
   t73 = (v5274 >> (zext<64>(extract<7:0>(v5265)) & 0x3f))
   t74 = (v5281 ^ v5259)
   t75 = (v5288 * v5248)
   t76 = (v5295 ^ v5228)
   t77 = (v5308 ^ v5306)
   t78 = (v5310 * v5306)
   t79 = (v5321 >> 0x3c)
   t80 = (v5330 >> 0x20)
   t81 = (v5332 >> (zext<64>(extract<7:0>(v5323)) & 0x3f))
   t82 = (v5346 ^ v5299)
   t83 = (v5348 | v5241)
   t84 = (v5339 ^ v5317)
   t85 = (v5362 * v5306)
   t86 = (v5369 ^ v5228)
   t87 = (v5380 ^ v5373)
   t88 = (v5382 | v5355)
   t89 = concat(0x0, ((v5455 == 1) ? 0x1 : 0x0))
   t90 = (v5098 ^ v5461)
   t91 = (v5463 * v5461)
   t92 = (v5474 >> 0x3c)
   t93 = (v5483 >> 0x20)
   t94 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
   t95 = (v5492 ^ v5470)
   t96 = (v5523 * v5461)
   t97 = (v5530 ^ v5228)
   t98 = (v5545 + v5534)
   t99 = (v5534 - v5080)
  t100 = (v5572 - v5148)
  t101 = (v5596 + v5588)
  t102 = (v5606 + v5148)
  t103 = (v5630 + v5622)
  t104 = (v5680 - v5673)
  t105 = (v5720 + v5718)
  t106 = (v5738 - v5732)
  t107 = (v5746 * v5055)
  t108 = (v5710 - v5732)
  t109 = (v5769 - v5765)
  t110 = (v5787 + v5777)
  t111 = (v5807 + v5732)
  t112 = (v5815 + v5785)
  t113 = (v5887 + v5682)
  t114 = concat(extract<63:8>(v5682), 0xae)
  t115 = (v5692 + v5924)
  t116 = (v5974 * v5963)
  t117 = (v5988 - v5982)
  t118 = (v6010 + v5972)
  t119 = (v6039 - v6037)
  t120 = (v6049 + v6037)
  t121 = (v5720 + v2991)
  t122 = (v6134 * v6142)
  t123 = (v6124 - v6144)
  t124 = (v6156 + v6148)
  t125 = (v6178 + v6170)
  t126 = (v6194 | v6117)
  t127 = (v6201 * v6080)
  t128 = (v6208 + v5799)
  t129 = (v6106 | v6142)
  t130 = (v6037 - v6238)
  t131 = (v6231 * v6240)
  t132 = (v6254 - v6238)
  t133 = (v6238 + v6248)
  t134 = (v6261 - v6248)
  t135 = (v6285 + v6277)
  t136 = (v6360 + v6144)
  t137 = (v6392 + v6384)
  t138 = (v6394 + v5644)
  t139 = extract<63:56>(v2048)
  t140 = extract<55:48>(v2048)
  t141 = extract<47:40>(v2048)
  t142 = extract<39:32>(v2048)
  t143 = extract<31:24>(v2048)
  t144 = extract<23:16>(v2048)
  t145 = extract<15:8>(v2048)
  t146 = extract<63:56>(v2050)
  t147 = extract<55:48>(v2050)
  t148 = extract<47:40>(v2050)
  t149 = extract<39:32>(v2050)
  t150 = extract<31:24>(v2050)
  t151 = extract<23:16>(v2050)
  t152 = extract<15:8>(v2050)
  t153 = extract<63:56>(v2054)
  t154 = extract<55:48>(v2054)
  t155 = extract<47:40>(v2054)
  t156 = extract<39:32>(v2054)
  t157 = extract<31:24>(v2054)
  t158 = extract<23:16>(v2054)
  t159 = extract<15:8>(v2054)
  t160 = extract<63:56>(v2058)
  t161 = extract<55:48>(v2058)
  t162 = extract<47:40>(v2058)
  t163 = extract<39:32>(v2058)
  t164 = extract<31:24>(v2058)
  t165 = extract<23:16>(v2058)
  t166 = extract<15:8>(v2058)
  t167 = extract<63:56>(v2056)
  t168 = extract<55:48>(v2056)
  t169 = extract<47:40>(v2056)
  t170 = extract<39:32>(v2056)
  t171 = extract<31:24>(v2056)
  t172 = extract<23:16>(v2056)
  t173 = extract<15:8>(v2056)
  t174 = extract<63:56>(v2051)
  t175 = extract<55:48>(v2051)
  t176 = extract<47:40>(v2051)
  t177 = extract<39:32>(v2051)
  t178 = extract<31:24>(v2051)
  t179 = extract<23:16>(v2051)
  t180 = extract<15:8>(v2051)
  t181 = extract<63:56>(v2053)
  t182 = extract<55:48>(v2053)
  t183 = extract<47:40>(v2053)
  t184 = extract<39:32>(v2053)
  t185 = extract<31:24>(v2053)
  t186 = extract<23:16>(v2053)
  t187 = extract<15:8>(v2053)
  t188 = extract<63:56>(v2055)
  t189 = extract<55:48>(v2055)
  t190 = extract<47:40>(v2055)
  t191 = extract<39:32>(v2055)
  t192 = extract<31:24>(v2055)
  t193 = extract<23:16>(v2055)
  t194 = extract<15:8>(v2055)
  t195 = extract<63:56>(v2057)
  t196 = extract<55:48>(v2057)
  t197 = extract<47:40>(v2057)
  t198 = extract<39:32>(v2057)
  t199 = extract<31:24>(v2057)
  t200 = extract<23:16>(v2057)
  t201 = extract<15:8>(v2057)
  t202 = extract<63:56>(v2403)
  t203 = extract<55:48>(v2403)
  t204 = extract<47:40>(v2403)
  t205 = extract<39:32>(v2403)
  t206 = extract<31:24>(v2403)
  t207 = extract<23:16>(v2403)
  t208 = extract<15:8>(v2403)
  t209 = extract<63:56>(v2059)
  t210 = extract<55:48>(v2059)
  t211 = extract<47:40>(v2059)
  t212 = extract<39:32>(v2059)
  t213 = extract<31:24>(v2059)
  t214 = extract<23:16>(v2059)
  t215 = extract<15:8>(v2059)
  t216 = extract<63:56>(v2049)
  t217 = extract<55:48>(v2049)
  t218 = extract<47:40>(v2049)
  t219 = extract<39:32>(v2049)
  t220 = extract<31:24>(v2049)
  t221 = extract<23:16>(v2049)
  t222 = extract<15:8>(v2049)
  t223 = extract<63:56>(v2820)
  t224 = extract<55:48>(v2820)
  t225 = extract<47:40>(v2820)
  t226 = extract<39:32>(v2820)
  t227 = extract<31:24>(v2820)
  t228 = extract<23:16>(v2820)
  t229 = extract<15:8>(v2820)
  t230 = extract<63:56>(v2939)
  t231 = extract<55:48>(v2939)
  t232 = extract<47:40>(v2939)
  t233 = extract<39:32>(v2939)
  t234 = extract<31:24>(v2939)
  t235 = extract<23:16>(v2939)
  t236 = extract<15:8>(v2939)
  t237 = extract<63:56>(v2965)
  t238 = extract<55:48>(v2965)
  t239 = extract<47:40>(v2965)
  t240 = extract<39:32>(v2965)
  t241 = extract<31:24>(v2965)
  t242 = extract<23:16>(v2965)
  t243 = extract<15:8>(v2965)
  t244 = extract<63:56>(v2978)
  t245 = extract<55:48>(v2978)
  t246 = extract<47:40>(v2978)
  t247 = extract<39:32>(v2978)
  t248 = extract<31:24>(v2978)
  t249 = extract<23:16>(v2978)
  t250 = extract<15:8>(v2978)
  t251 = extract<63:56>(v2991)
  t252 = extract<55:48>(v2991)
  t253 = extract<47:40>(v2991)
  t254 = extract<39:32>(v2991)
  t255 = extract<31:24>(v2991)
  t256 = extract<23:16>(v2991)
  t257 = extract<15:8>(v2991)
  t258 = extract<63:56>(v3004)
  t259 = extract<55:48>(v3004)
  t260 = extract<47:40>(v3004)
  t261 = extract<39:32>(v3004)
  t262 = extract<31:24>(v3004)
  t263 = extract<23:16>(v3004)
  t264 = extract<15:8>(v3004)
  t265 = extract<63:56>(v3017)
  t266 = extract<55:48>(v3017)
  t267 = extract<47:40>(v3017)
  t268 = extract<39:32>(v3017)
  t269 = extract<31:24>(v3017)
  t270 = extract<23:16>(v3017)
  t271 = extract<15:8>(v3017)
  t272 = extract<63:56>(v3030)
  t273 = extract<55:48>(v3030)
  t274 = extract<47:40>(v3030)
  t275 = extract<39:32>(v3030)
  t276 = extract<31:24>(v3030)
  t277 = extract<23:16>(v3030)
  t278 = extract<15:8>(v3030)
  t279 = extract<63:56>(v2818)
  t280 = extract<55:48>(v2818)
  t281 = extract<47:40>(v2818)
  t282 = extract<39:32>(v2818)
  t283 = extract<31:24>(v2818)
  t284 = extract<23:16>(v2818)
  t285 = extract<15:8>(v2818)
  t286 = extract<63:56>(v3487)
  t287 = extract<55:48>(v3487)
  t288 = extract<47:40>(v3487)
  t289 = extract<39:32>(v3487)
  t290 = extract<31:24>(v3487)
  t291 = extract<23:16>(v3487)
  t292 = extract<15:8>(v3487)
  t293 = extract<63:56>(v3925)
  t294 = extract<55:48>(v3925)
  t295 = extract<47:40>(v3925)
  t296 = extract<39:32>(v3925)
  t297 = extract<31:24>(v3925)
  t298 = extract<23:16>(v3925)
  t299 = extract<15:8>(v3925)
  t300 = (v4984 - v4991)
  t301 = (((v4907 == 1) ? 0x1 : 0x0) & 0x1)
  t302 = zext<?>(v5050)
  t303 = (extract<31:0>(v5008) & v5051)
  t304 = extract<63:56>(v5553)
  t305 = extract<55:48>(v5553)
  t306 = extract<47:40>(v5553)
  t307 = extract<39:32>(v5553)
  t308 = extract<31:24>(v5553)
  t309 = extract<23:16>(v5553)
  t310 = extract<15:8>(v5553)
  t311 = extract<63:56>(v5644)
  t312 = extract<55:48>(v5644)
  t313 = extract<47:40>(v5644)
  t314 = extract<39:32>(v5644)
  t315 = extract<31:24>(v5644)
  t316 = extract<23:16>(v5644)
  t317 = extract<15:8>(v5644)
  t318 = extract<63:56>(v5055)
  t319 = extract<55:48>(v5055)
  t320 = extract<47:40>(v5055)
  t321 = extract<39:32>(v5055)
  t322 = extract<31:24>(v5054)
  t323 = extract<23:16>(v5054)
  t324 = extract<15:8>(v5054)
  t325 = extract<63:56>(v5855)
  t326 = extract<55:48>(v5855)
  t327 = extract<47:40>(v5855)
  t328 = extract<39:32>(v5855)
  t329 = extract<31:24>(v5855)
  t330 = extract<23:16>(v5855)
  t331 = extract<15:8>(v5855)
  t332 = extract<63:56>(v5928)
  t333 = extract<55:48>(v5928)
  t334 = extract<47:40>(v5928)
  t335 = extract<39:32>(v5928)
  t336 = extract<31:24>(v5928)
  t337 = extract<23:16>(v5928)
  t338 = extract<15:8>(v5928)
  t339 = extract<63:56>(v6018)
  t340 = extract<55:48>(v6018)
  t341 = extract<47:40>(v6018)
  t342 = extract<39:32>(v6018)
  t343 = extract<31:24>(v6018)
  t344 = extract<23:16>(v6018)
  t345 = extract<15:8>(v6018)
  t346 = extract<63:56>(v6053)
  t347 = extract<55:48>(v6053)
  t348 = extract<47:40>(v6053)
  t349 = extract<39:32>(v6053)
  t350 = extract<31:24>(v6053)
  t351 = extract<23:16>(v6053)
  t352 = extract<15:8>(v6053)
  t353 = extract<63:56>(v6212)
  t354 = extract<55:48>(v6212)
  t355 = extract<47:40>(v6212)
  t356 = extract<39:32>(v6212)
  t357 = extract<31:24>(v6212)
  t358 = extract<23:16>(v6212)
  t359 = extract<15:8>(v6212)
  t360 = extract<63:56>(v6299)
  t361 = extract<55:48>(v6299)
  t362 = extract<47:40>(v6299)
  t363 = extract<39:32>(v6299)
  t364 = extract<31:24>(v6299)
  t365 = extract<23:16>(v6299)
  t366 = extract<15:8>(v6299)
  t367 = extract<63:56>(v6333)
  t368 = extract<55:48>(v6333)
  t369 = extract<47:40>(v6333)
  t370 = extract<39:32>(v6333)
  t371 = extract<31:24>(v6333)
  t372 = extract<23:16>(v6333)
  t373 = extract<15:8>(v6333)
  t374 = extract<7:0>(v6470)
  t375 = (0x2 * extract<7:0>(v6470))
  t376 = (0x3 * extract<7:0>(v6470))
  t377 = (0x4 * extract<7:0>(v6470))
  t378 = (0x5 * extract<7:0>(v6470))
  t379 = (0x6 * extract<7:0>(v6470))
  t380 = (0x7 * extract<7:0>(v6470))
  t381 = (0x8 * extract<7:0>(v6470))
  t382 = (0x9 * extract<7:0>(v6470))
  t383 = (0xa * extract<7:0>(v6470))
  t384 = (0xb * extract<7:0>(v6470))
  t385 = (0xc * extract<7:0>(v6470))
  t386 = (0xd * extract<7:0>(v6470))
  t387 = (0xe * extract<7:0>(v6470))
  t388 = (0xf * extract<7:0>(v6470))
  t389 = (0x10 * extract<7:0>(v6470))
  t390 = (0x11 * extract<7:0>(v6470))
  t391 = (0x12 * extract<7:0>(v6470))
  t392 = (0x13 * extract<7:0>(v6470))
  t393 = (0x14 * extract<7:0>(v6470))
  t394 = (0x15 * extract<7:0>(v6470))
  t395 = (0x16 * extract<7:0>(v6470))
  t396 = (0x17 * extract<7:0>(v6470))
  t397 = (0x18 * extract<7:0>(v6470))
  t398 = (0x19 * extract<7:0>(v6470))
  t399 = (0x1a * extract<7:0>(v6470))
  t400 = (0x1b * extract<7:0>(v6470))
  t401 = (0x1c * extract<7:0>(v6470))
  t402 = (0x1d * extract<7:0>(v6470))
  t403 = (0x1e * extract<7:0>(v6470))
  t404 = (0x1f * extract<7:0>(v6470))
  t405 = (0x20 * extract<7:0>(v6470))
  t406 = (0x21 * extract<7:0>(v6470))
  t407 = (0x22 * extract<7:0>(v6470))
  t408 = (0x23 * extract<7:0>(v6470))
  t409 = (0x24 * extract<7:0>(v6470))
  t410 = (0x25 * extract<7:0>(v6470))
  t411 = (0x26 * extract<7:0>(v6470))
  t412 = (0x27 * extract<7:0>(v6470))
  t413 = (0x28 * extract<7:0>(v6470))
  t414 = (0x29 * extract<7:0>(v6470))
  t415 = (0x2a * extract<7:0>(v6470))
  t416 = (0x2b * extract<7:0>(v6470))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426d7efa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420cd2f4: mov rbp, rsp
    rbp = v2770;

    // 0x1420cd2fe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1420cd30f: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1420cd314: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x1420cd323: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1420cd32f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1420cd370: mov rcx, rax
    rcx = v2833;

    // 0x1420cd376: mov rax, rdi
    rax = v2890;

    // 0x1420cd389: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1420cd399: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1420cd3a5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1420cd3b1: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1420cd3c0: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1420cd3cf: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x1420cd3de: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1420cd3ea: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1420cd3f6: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x1420cd405: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x1420cd520: mov r8, qword ptr [rbp - 0x58]
    r8 = v2833;

    // 0x1420cd52a: mov rsi, rdx
    rsi = v3356;

    // 0x1420cd55c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2922;

    // 0x1420cd573: mov rdi, rcx
    rdi = v3436;

    // 0x1420cd59e: add r11, rcx
    r11 = t1;

    // 0x1420cd5af: mov r15, rax
    r15 = v2902;

    // 0x1420cd61a: imul rdx, rax
    rdx = v3633;

    // 0x1420cd644: mov r8, rsi
    r8 = v3688;

    // 0x1420cd64b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2952;

    // 0x1420cd64f: mov rcx, rbx
    rcx = v3702;

    // 0x1420cd660: mov rax, rcx
    rax = v3706;

    // 0x1420cd666: mov rsi, rax
    rsi = v3717;

    // 0x1420cd669: add r8, rdi
    r8 = v3696;

    // 0x1420cd68f: mov rcx, rax
    rcx = v3766;

    // 0x1420cd692: mov r8, rdx
    r8 = v3767;

    // 0x1420cd6a2: add rcx, rsi
    rcx = v3722;

    // 0x1420cd6cc: mov r13, rcx
    r13 = v3784;

    // 0x1420cd6d3: mov rax, rcx
    rax = v3784;

    // 0x1420cd6f6: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3004;

    // 0x1420cd723: mov rdx, rcx
    rdx = v3784;

    // 0x1420cd76b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3388;

    // 0x1420cd76f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3520;

    // 0x1420cd7a2: mov rax, qword ptr [rbp - 0x68]
    rax = v2922;

    // 0x1420cd7c9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3601;

    // 0x1420cd7cd: imul rdx, rbx
    rdx = v4220;

    // 0x1420cd7f1: mov r12, qword ptr [rbp - 0x88]
    r12 = v2879;

    // 0x1420cd7fc: add rax, rsi
    rax = v4279;

    // 0x1420cd80d: mov r10, qword ptr [rbp - 0x10]
    r10 = v2805;

    // 0x1420cd811: mov rdi, r10
    rdi = v4314;

    // 0x1420cd81b: mov rcx, rdi
    rcx = v4325;

    // 0x1420cd822: mov rsi, rdi
    rsi = v4325;

    // 0x1420cd836: mov r9, r10
    r9 = v4314;

    // 0x1420cd840: mov rcx, r9
    rcx = v4365;

    // 0x1420cd847: mov rdx, r9
    rdx = v4365;

    // 0x1420cd879: mov rdi, r10
    rdi = v4314;

    // 0x1420cd883: mov rcx, rdi
    rcx = v4444;

    // 0x1420cd88a: mov r8, rdi
    r8 = v4444;

    // 0x1420cd8b5: mov r8, r10
    r8 = v4314;

    // 0x1420cd8bf: mov rcx, r8
    rcx = v4511;

    // 0x1420cd8c6: mov r9, r8
    r9 = v4511;

    // 0x1420cd8cd: shr r9, cl
    r9 = v4526;

    // 0x1420cd8fa: mov r9, r10
    r9 = v4314;

    // 0x1420cd904: mov rcx, r9
    rcx = v4594;

    // 0x1420cd90b: mov r8, r9
    r8 = v4594;

    // 0x1420cd936: mov rax, rcx
    rax = v4655;

    // 0x1420cd947: mov r11, qword ptr [rbp - 0x38]
    r11 = v3017;

    // 0x1420cd94b: mov rsi, r11
    rsi = v4677;

    // 0x1420cd94e: xor rsi, rdi
    rsi = t2;

    // 0x1420cd951: imul rsi, rdi
    rsi = t3;

    // 0x1420cd955: mov rcx, rsi
    rcx = v4688;

    // 0x1420cd958: shr rcx, 0x3c
    rcx = t4;

    // 0x1420cd95c: mov rdx, rsi
    rdx = v4688;

    // 0x1420cd95f: shr rdx, 0x20
    rdx = t5;

    // 0x1420cd963: shr rdx, cl
    rdx = t6;

    // 0x1420cd966: xor rdx, rsi
    rdx = t7;

    // 0x1420cd973: mov r9, r11
    r9 = v4677;

    // 0x1420cd976: xor r9, r8
    r9 = t8;

    // 0x1420cd979: imul r9, r8
    r9 = t9;

    // 0x1420cd97d: mov rcx, r9
    rcx = v4735;

    // 0x1420cd980: shr rcx, 0x3c
    rcx = t10;

    // 0x1420cd984: mov rsi, r9
    rsi = v4735;

    // 0x1420cd987: shr rsi, 0x20
    rsi = t11;

    // 0x1420cd98b: shr rsi, cl
    rsi = t12;

    // 0x1420cd98e: imul rdx, rdi
    rdx = t13;

    // 0x1420cd992: xor rsi, r9
    rsi = t14;

    // 0x1420cd995: imul rsi, r8
    rsi = t15;

    // 0x1420cd999: xor rdx, rsi
    rdx = t16;

    // 0x1420cd9a6: mov r8, r11
    r8 = v4677;

    // 0x1420cd9a9: xor r8, rdi
    r8 = t17;

    // 0x1420cd9ac: imul r8, rdi
    r8 = t18;

    // 0x1420cd9b0: mov rcx, r8
    rcx = v4797;

    // 0x1420cd9b3: shr rcx, 0x3c
    rcx = t19;

    // 0x1420cd9b7: mov r9, r8
    r9 = v4797;

    // 0x1420cd9ba: shr r9, 0x20
    r9 = t20;

    // 0x1420cd9be: shr r9, cl
    r9 = t21;

    // 0x1420cd9cb: xor rcx, rdx
    rcx = t22;

    // 0x1420cd9ce: xor r9, r8
    r9 = t23;

    // 0x1420cd9d1: imul r9, rdi
    r9 = t24;

    // 0x1420cd9d5: xor r9, rsi
    r9 = t25;

    // 0x1420cd9e2: xor rdx, r9
    rdx = t26;

    // 0x1420cd9e9: mov rax, rbx
    rax = v4245;

    // 0x1420cd9f9: sub rdi, r15
    rdi = v4875;

    // 0x1420cda04: imul rdi, r8
    rdi = v4877;

    // 0x1420cda08: or rdx, rcx
    rdx = t27;

    // 0x1420cda0b: sete bl
    rbx = t28;

    // 0x1420cda18: mov r8, r11
    r8 = v4677;

    // 0x1420cda1b: xor r8, rdx
    r8 = t29;

    // 0x1420cda1e: imul r8, rdx
    r8 = t30;

    // 0x1420cda22: mov rcx, r8
    rcx = v4922;

    // 0x1420cda25: shr rcx, 0x3c
    rcx = t31;

    // 0x1420cda29: mov r10, r8
    r10 = v4922;

    // 0x1420cda2c: shr r10, 0x20
    r10 = t32;

    // 0x1420cda30: shr r10, cl
    r10 = t33;

    // 0x1420cda33: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3356;

    // 0x1420cda37: mov r9, qword ptr [rbp - 0x18]
    r9 = v3535;

    // 0x1420cda3f: and bl, al
    rbx = t34;

    // 0x1420cda41: xor r10, r8
    r10 = t35;

    // 0x1420cda44: imul r10, rdx
    r10 = t36;

    // 0x1420cda48: xor r10, rsi
    r10 = t37;

    // 0x1420cda5b: sete r13b
    r13 = t38;

    // 0x1420cda69: mov r9, r11
    r9 = v4677;

    // 0x1420cda6c: xor r9, r8
    r9 = t39;

    // 0x1420cda6f: imul r9, r8
    r9 = t40;

    // 0x1420cda73: mov rcx, r9
    rcx = v5021;

    // 0x1420cda76: shr rcx, 0x3c
    rcx = t41;

    // 0x1420cda7a: mov rdx, r9
    rdx = v5021;

    // 0x1420cda7d: shr rdx, 0x20
    rdx = t42;

    // 0x1420cda81: shr rdx, cl
    rdx = t43;

    // 0x1420cda84: movzx ecx, bl
    rcx = t44;

    // 0x1420cda87: and r13d, ecx
    r13 = t45;

    // 0x1420cda8a: xor rdx, r9
    rdx = t46;

    // 0x1420cda8d: imul rdx, r8
    rdx = t47;

    // 0x1420cda91: xor rdx, rsi
    rdx = t48;

    // 0x1420cda94: add rdi, r15
    rdi = v4898;

    // 0x1420cda97: sub rdx, rdi
    rdx = t49;

    // 0x1420cdaa4: mov r9, qword ptr [rbp - 0x48]
    r9 = v2939;

    // 0x1420cdaa8: mov r11, r9
    r11 = v5098;

    // 0x1420cdaab: xor r11, rax
    r11 = t50;

    // 0x1420cdaae: imul r11, rax
    r11 = t51;

    // 0x1420cdab2: mov rcx, r11
    rcx = v5109;

    // 0x1420cdab5: shr rcx, 0x3c
    rcx = t52;

    // 0x1420cdab9: mov r10, r11
    r10 = v5109;

    // 0x1420cdabc: shr r10, 0x20
    r10 = t53;

    // 0x1420cdac0: shr r10, cl
    r10 = t54;

    // 0x1420cdacd: add rsi, rdx
    rsi = t55;

    // 0x1420cdad0: imul rsi, r13
    rsi = t56;

    // 0x1420cdae1: sub r8, rsi
    r8 = t57;

    // 0x1420cdae4: xor r10, r11
    r10 = t58;

    // 0x1420cdae7: imul r10, rax
    r10 = t59;

    // 0x1420cdaf5: mov r11, r9
    r11 = v5098;

    // 0x1420cdaf8: xor r11, rdx
    r11 = t60;

    // 0x1420cdafb: imul r11, rdx
    r11 = t61;

    // 0x1420cdaff: mov rcx, r11
    rcx = v5192;

    // 0x1420cdb02: shr rcx, 0x3c
    rcx = t62;

    // 0x1420cdb06: mov rax, r11
    rax = v5192;

    // 0x1420cdb09: shr rax, 0x20
    rax = t63;

    // 0x1420cdb0d: shr rax, cl
    rax = t64;

    // 0x1420cdb10: xor rax, r11
    rax = t65;

    // 0x1420cdb13: imul rax, rdx
    rax = t66;

    // 0x1420cdb17: xor r10, rax
    r10 = t67;

    // 0x1420cdb24: xor rdx, r10
    rdx = t68;

    // 0x1420cdb31: mov rbx, r9
    rbx = v5098;

    // 0x1420cdb34: xor rbx, r11
    rbx = t69;

    // 0x1420cdb37: imul rbx, r11
    rbx = t70;

    // 0x1420cdb3b: mov rcx, rbx
    rcx = v5259;

    // 0x1420cdb3e: shr rcx, 0x3c
    rcx = t71;

    // 0x1420cdb42: mov r10, rbx
    r10 = v5259;

    // 0x1420cdb45: shr r10, 0x20
    r10 = t72;

    // 0x1420cdb49: shr r10, cl
    r10 = t73;

    // 0x1420cdb4c: xor r10, rbx
    r10 = t74;

    // 0x1420cdb4f: imul r10, r11
    r10 = t75;

    // 0x1420cdb53: xor r10, rax
    r10 = t76;

    // 0x1420cdb60: mov rbx, r9
    rbx = v5098;

    // 0x1420cdb63: xor rbx, r11
    rbx = t77;

    // 0x1420cdb66: imul rbx, r11
    rbx = t78;

    // 0x1420cdb6a: mov rcx, rbx
    rcx = v5317;

    // 0x1420cdb6d: shr rcx, 0x3c
    rcx = t79;

    // 0x1420cdb71: mov r15, rbx
    r15 = v5317;

    // 0x1420cdb74: shr r15, 0x20
    r15 = t80;

    // 0x1420cdb78: shr r15, cl
    r15 = t81;

    // 0x1420cdb85: xor rcx, r10
    rcx = t82;

    // 0x1420cdb88: or rcx, rdx
    rcx = t83;

    // 0x1420cdb8b: xor r15, rbx
    r15 = t84;

    // 0x1420cdb8e: imul r15, r11
    r15 = t85;

    // 0x1420cdb92: xor r15, rax
    r15 = t86;

    // 0x1420cdb9f: xor rdx, r15
    rdx = t87;

    // 0x1420cdbab: mov r15, r12
    r15 = v4287;

    // 0x1420cdbb4: mov r12, r14
    r12 = v2846;

    // 0x1420cdbca: or rdx, rcx
    rdx = t88;

    // 0x1420cdbcd: sete r10b
    r10 = t89;

    // 0x1420cdbd1: mov rbx, r10
    rbx = v5457;

    // 0x1420cdbde: xor r9, r11
    r9 = t90;

    // 0x1420cdbe1: imul r9, r11
    r9 = t91;

    // 0x1420cdbe5: mov rcx, r9
    rcx = v5470;

    // 0x1420cdbe8: shr rcx, 0x3c
    rcx = t92;

    // 0x1420cdbec: mov rdx, r9
    rdx = v5470;

    // 0x1420cdbef: shr rdx, 0x20
    rdx = t93;

    // 0x1420cdbf3: shr rdx, cl
    rdx = t94;

    // 0x1420cdc00: mov r14, qword ptr [rbp - 0x40]
    r14 = v3724;

    // 0x1420cdc04: mov r10, qword ptr [rbp - 0x30]
    r10 = v4293;

    // 0x1420cdc0f: xor rdx, r9
    rdx = t95;

    // 0x1420cdc12: imul rdx, r11
    rdx = t96;

    // 0x1420cdc16: xor rdx, rax
    rdx = t97;

    // 0x1420cdc23: mov rax, qword ptr [rbp - 0x60]
    rax = v2792;

    // 0x1420cdc2a: add rcx, rdx
    rcx = t98;

    // 0x1420cdc31: sub rdx, rdi
    rdx = t99;

    // 0x1420cdc34: sub rdx, rsi
    rdx = t100;

    // 0x1420cdc37: sub rdx, r8
    rdx = v5580;

    // 0x1420cdc44: add r11, rdx
    r11 = t101;

    // 0x1420cdc4a: add rdi, rsi
    rdi = t102;

    // 0x1420cdc4d: add rdi, r8
    rdi = v5614;

    // 0x1420cdc5a: add r10, rdi
    r10 = t103;

    // 0x1420cdc61: add r10, r11
    r10 = v5632;

    // 0x1420cdc68: mov r15, qword ptr [rbp - 0x90]
    r15 = v3487;

    // 0x1420cdc6f: mov r8, r15
    r8 = v5663;

    // 0x1420cdc84: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2820;

    // 0x1420cdc8b: sub rcx, rdx
    rcx = t104;

    // 0x1420cdc9b: mov rax, qword ptr [rbp - 0x98]
    rax = v3448;

    // 0x1420cdca5: sub rdx, r8
    rdx = v5702;

    // 0x1420cdca8: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2978;

    // 0x1420cdcaf: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3468;

    // 0x1420cdcb6: lea r11, [r9 + r12]
    r11 = t105;

    // 0x1420cdcba: sub r11, r8
    r11 = v5722;

    // 0x1420cdcbd: imul r11, qword ptr [rbp - 0x20]
    r11 = v5724;

    // 0x1420cdcc2: mov rsi, r15
    rsi = v5663;

    // 0x1420cdcc5: sub rsi, r8
    rsi = v5736;

    // 0x1420cdcc8: sub rsi, r11
    rsi = t106;

    // 0x1420cdccf: imul rsi, r13
    rsi = t107;

    // 0x1420cdcd3: sub rdx, r11
    rdx = t108;

    // 0x1420cdcd6: sub rdx, rsi
    rdx = t109;

    // 0x1420cdcd9: mov r14, rsi
    r14 = v5765;

    // 0x1420cdce6: add r15, rdx
    r15 = t110;

    // 0x1420cdcf6: add r8, rsi
    r8 = v5799;

    // 0x1420cdcf9: add r8, r11
    r8 = t111;

    // 0x1420cdcfc: add r8, r14
    r8 = t112;

    // 0x1420cdcff: mov r14, rbx
    r14 = v5516;

    // 0x1420cdd06: or rbx, qword ptr [rbp - 0x18]
    rbx = v5426;

    // 0x1420cdd0e: add r8, r15
    r8 = v5823;

    // 0x1420cdd11: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2673;

    // 0x1420cdd26: add r8, rcx
    r8 = t113;

    // 0x1420cdd2c: mov cl, byte ptr [rbp - 0x38]
    rcx = t114;

    // 0x1420cdd39: or r11, r14
    r11 = v5910;

    // 0x1420cdd3c: imul r8, r11
    r8 = v5889;

    // 0x1420cdd40: add rdi, r8
    rdi = t115;

    // 0x1420cdd4a: or cl, byte ptr [rbp - 1]
    rcx = t114;

    // 0x1420cdd53: or rdi, r13
    rdi = v5055;

    // 0x1420cdd56: mov rax, qword ptr [rbp - 0x70]
    rax = v2952;

    // 0x1420cdd5a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4182;

    // 0x1420cdd61: imul rax, rdi
    rax = t116;

    // 0x1420cdd65: mov r8, qword ptr [rbp - 0x78]
    r8 = v3356;

    // 0x1420cdd6c: sub r8, rax
    r8 = t117;

    // 0x1420cdd6f: mov r14, rbx
    r14 = v5844;

    // 0x1420cdd76: add r8, rax
    r8 = v5982;

    // 0x1420cdd79: add r8, rcx
    r8 = t118;

    // 0x1420cdd83: mov rax, qword ptr [rbp - 0xc0]
    rax = v3030;

    // 0x1420cdd8a: mov rdi, r12
    rdi = v5718;

    // 0x1420cdd8d: sub rdi, rax
    rdi = t119;

    // 0x1420cdd90: imul rdi, r11
    rdi = v6041;

    // 0x1420cdd94: add rdi, rax
    rdi = t120;

    // 0x1420cdd9e: add r9, qword ptr [rbp - 0xb0]
    r9 = t121;

    // 0x1420cdda5: mov rcx, r9
    rcx = v6072;

    // 0x1420cddb2: mov r8, qword ptr [rbp - 0x10]
    r8 = v4655;

    // 0x1420cddc4: add rdi, r11
    rdi = v6090;

    // 0x1420cddc7: mov r15, qword ptr [rbp - 0x20]
    r15 = v4885;

    // 0x1420cddcb: imul rdi, r15
    rdi = v6092;

    // 0x1420cddcf: or r15, r8
    r15 = v6100;

    // 0x1420cddd2: mov r13, r15
    r13 = v6106;

    // 0x1420cddd5: mov r10, qword ptr [rbp - 0x18]
    r10 = v5426;

    // 0x1420cddd9: or r13, r10
    r13 = v6113;

    // 0x1420cddec: mov r9, qword ptr [rbp - 0x28]
    r9 = v5055;

    // 0x1420cddf0: imul r8, r9
    r8 = t122;

    // 0x1420cddf4: sub r11, r8
    r11 = t123;

    // 0x1420cde01: add rbx, r11
    rbx = t124;

    // 0x1420cde08: sub r11, rbx
    r11 = v6148;

    // 0x1420cde15: add r12, r11
    r12 = t125;

    // 0x1420cde18: mov r10, qword ptr [rbp - 0x40]
    r10 = v5516;

    // 0x1420cde20: or r10, r9
    r10 = v6142;

    // 0x1420cde23: or r10, r13
    r10 = t126;

    // 0x1420cde26: imul r10, rcx
    r10 = t127;

    // 0x1420cde2a: add r10, rsi
    r10 = t128;

    // 0x1420cde34: or r15, r9
    r15 = t129;

    // 0x1420cde37: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2965;

    // 0x1420cde3e: sub rax, r9
    rax = t130;

    // 0x1420cde41: imul r15, rax
    r15 = t131;

    // 0x1420cde53: sub rsi, r9
    rsi = t132;

    // 0x1420cde56: add r9, r15
    r9 = t133;

    // 0x1420cde59: sub rsi, r15
    rsi = t134;

    // 0x1420cde66: add r10, rsi
    r10 = t135;

    // 0x1420cde6d: add r10, r9
    r10 = v6269;

    // 0x1420cde70: mov rax, rdx
    rax = v5863;

    // 0x1420cde8b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5553;

    // 0x1420cdea5: add rcx, qword ptr [rbp - 0x68]
    rcx = v2922;

    // 0x1420cdeac: add rcx, r8
    rcx = t136;

    // 0x1420cdeaf: add rcx, rbx
    rcx = v6368;

    // 0x1420cdeb2: add rcx, r12
    rcx = v6376;

    // 0x1420cdebf: add rdx, rcx
    rdx = t137;

    // 0x1420cdec2: add rdx, qword ptr [rbp - 0x60]
    rdx = t138;

    // 0x1420cdec6: mov r12, rax
    r12 = v6307;

    // 0x1420cded0: pop rbp
    rbp = v2057;

    // 0x1403f4396: mov rsp, r12
    rsp = v6410;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5855;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v5928;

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
    rax = v6018;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6053;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6212;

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
    rdx = v6299;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f43a6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t139;
    *(uint8_t*)0x7fff001fee4e = t140;
    *(uint8_t*)0x7fff001fee4d = t141;
    *(uint8_t*)0x7fff001fee4c = t142;
    *(uint8_t*)0x7fff001fee4b = t143;
    *(uint8_t*)0x7fff001fee4a = t144;
    *(uint8_t*)0x7fff001fee49 = t145;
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
    *(uint8_t*)0x7fff001fee77 = t146;
    *(uint8_t*)0x7fff001fee76 = t147;
    *(uint8_t*)0x7fff001fee75 = t148;
    *(uint8_t*)0x7fff001fee74 = t149;
    *(uint8_t*)0x7fff001fee73 = t150;
    *(uint8_t*)0x7fff001fee72 = t151;
    *(uint8_t*)0x7fff001fee71 = t152;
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
    *(uint8_t*)0x7fff001fee97 = t153;
    *(uint8_t*)0x7fff001fee96 = t154;
    *(uint8_t*)0x7fff001fee95 = t155;
    *(uint8_t*)0x7fff001fee94 = t156;
    *(uint8_t*)0x7fff001fee93 = t157;
    *(uint8_t*)0x7fff001fee92 = t158;
    *(uint8_t*)0x7fff001fee91 = t159;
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
    *(uint8_t*)0x7fff001feecf = t160;
    *(uint8_t*)0x7fff001feece = t161;
    *(uint8_t*)0x7fff001feecd = t162;
    *(uint8_t*)0x7fff001feecc = t163;
    *(uint8_t*)0x7fff001feecb = t164;
    *(uint8_t*)0x7fff001feeca = t165;
    *(uint8_t*)0x7fff001feec9 = t166;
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
    *(uint8_t*)0x7fff001fee27 = t167;
    *(uint8_t*)0x7fff001fee26 = t168;
    *(uint8_t*)0x7fff001fee25 = t169;
    *(uint8_t*)0x7fff001fee24 = t170;
    *(uint8_t*)0x7fff001fee23 = t171;
    *(uint8_t*)0x7fff001fee22 = t172;
    *(uint8_t*)0x7fff001fee21 = t173;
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
    *(uint8_t*)0x7fff001fef2f = t174;
    *(uint8_t*)0x7fff001fef2e = t175;
    *(uint8_t*)0x7fff001fef2d = t176;
    *(uint8_t*)0x7fff001fef2c = t177;
    *(uint8_t*)0x7fff001fef2b = t178;
    *(uint8_t*)0x7fff001fef2a = t179;
    *(uint8_t*)0x7fff001fef29 = t180;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t181;
    *(uint8_t*)0x7fff001fef3e = t182;
    *(uint8_t*)0x7fff001fef3d = t183;
    *(uint8_t*)0x7fff001fef3c = t184;
    *(uint8_t*)0x7fff001fef3b = t185;
    *(uint8_t*)0x7fff001fef3a = t186;
    *(uint8_t*)0x7fff001fef39 = t187;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t188;
    *(uint8_t*)0x7fff001fef46 = t189;
    *(uint8_t*)0x7fff001fef45 = t190;
    *(uint8_t*)0x7fff001fef44 = t191;
    *(uint8_t*)0x7fff001fef43 = t192;
    *(uint8_t*)0x7fff001fef42 = t193;
    *(uint8_t*)0x7fff001fef41 = t194;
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
    *(uint8_t*)0x7fff001fef67 = t195;
    *(uint8_t*)0x7fff001fef66 = t196;
    *(uint8_t*)0x7fff001fef65 = t197;
    *(uint8_t*)0x7fff001fef64 = t198;
    *(uint8_t*)0x7fff001fef63 = t199;
    *(uint8_t*)0x7fff001fef62 = t200;
    *(uint8_t*)0x7fff001fef61 = t201;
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
    *(uint8_t*)0x7fff001fef97 = t202;
    *(uint8_t*)0x7fff001fef96 = t203;
    *(uint8_t*)0x7fff001fef95 = t204;
    *(uint8_t*)0x7fff001fef94 = t205;
    *(uint8_t*)0x7fff001fef93 = t206;
    *(uint8_t*)0x7fff001fef92 = t207;
    *(uint8_t*)0x7fff001fef91 = t208;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t209;
    *(uint8_t*)0x7fff001fef9e = t210;
    *(uint8_t*)0x7fff001fef9d = t211;
    *(uint8_t*)0x7fff001fef9c = t212;
    *(uint8_t*)0x7fff001fef9b = t213;
    *(uint8_t*)0x7fff001fef9a = t214;
    *(uint8_t*)0x7fff001fef99 = t215;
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
    *(uint8_t*)0x7fff001fefb7 = t216;
    *(uint8_t*)0x7fff001fefb6 = t217;
    *(uint8_t*)0x7fff001fefb5 = t218;
    *(uint8_t*)0x7fff001fefb4 = t219;
    *(uint8_t*)0x7fff001fefb3 = t220;
    *(uint8_t*)0x7fff001fefb2 = t221;
    *(uint8_t*)0x7fff001fefb1 = t222;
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

    // 0x1403d995f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426d7f0b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426d7f1c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420cd2f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t195;
    *(uint8_t*)0x7fff001fee36 = t196;
    *(uint8_t*)0x7fff001fee35 = t197;
    *(uint8_t*)0x7fff001fee34 = t198;
    *(uint8_t*)0x7fff001fee33 = t199;
    *(uint8_t*)0x7fff001fee32 = t200;
    *(uint8_t*)0x7fff001fee31 = t201;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420cd302: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1420cd30b: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x1420cd31c: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t223;
    *(uint8_t*)0x7fff001fed8e = t224;
    *(uint8_t*)0x7fff001fed8d = t225;
    *(uint8_t*)0x7fff001fed8c = t226;
    *(uint8_t*)0x7fff001fed8b = t227;
    *(uint8_t*)0x7fff001fed8a = t228;
    *(uint8_t*)0x7fff001fed89 = t229;
    *(uint64_t*)0x7fff001fed88 = v2820;

    // 0x1420cd32b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2833;

    // 0x1420cd341: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf4a3492ee4996b6f;

    // 0x1420cd344: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1420cd355: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf4a3492ee4996b70;

    // 0x1420cd391: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2922;

    // 0x1420cd3a1: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t230;
    *(uint8_t*)0x7fff001fedee = t231;
    *(uint8_t*)0x7fff001feded = t232;
    *(uint8_t*)0x7fff001fedec = t233;
    *(uint8_t*)0x7fff001fedeb = t234;
    *(uint8_t*)0x7fff001fedea = t235;
    *(uint8_t*)0x7fff001fede9 = t236;
    *(uint64_t*)0x7fff001fede8 = v2939;

    // 0x1420cd3ad: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2952;

    // 0x1420cd3b9: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t237;
    *(uint8_t*)0x7fff001fed6e = t238;
    *(uint8_t*)0x7fff001fed6d = t239;
    *(uint8_t*)0x7fff001fed6c = t240;
    *(uint8_t*)0x7fff001fed6b = t241;
    *(uint8_t*)0x7fff001fed6a = t242;
    *(uint8_t*)0x7fff001fed69 = t243;
    *(uint64_t*)0x7fff001fed68 = v2965;

    // 0x1420cd3c8: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t244;
    *(uint8_t*)0x7fff001fed7e = t245;
    *(uint8_t*)0x7fff001fed7d = t246;
    *(uint8_t*)0x7fff001fed7c = t247;
    *(uint8_t*)0x7fff001fed7b = t248;
    *(uint8_t*)0x7fff001fed7a = t249;
    *(uint8_t*)0x7fff001fed79 = t250;
    *(uint64_t*)0x7fff001fed78 = v2978;

    // 0x1420cd3d7: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t251;
    *(uint8_t*)0x7fff001fed86 = t252;
    *(uint8_t*)0x7fff001fed85 = t253;
    *(uint8_t*)0x7fff001fed84 = t254;
    *(uint8_t*)0x7fff001fed83 = t255;
    *(uint8_t*)0x7fff001fed82 = t256;
    *(uint8_t*)0x7fff001fed81 = t257;
    *(uint64_t*)0x7fff001fed80 = v2991;

    // 0x1420cd3e6: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t258;
    *(uint8_t*)0x7fff001fee16 = t259;
    *(uint8_t*)0x7fff001fee15 = t260;
    *(uint8_t*)0x7fff001fee14 = t261;
    *(uint8_t*)0x7fff001fee13 = t262;
    *(uint8_t*)0x7fff001fee12 = t263;
    *(uint8_t*)0x7fff001fee11 = t264;
    *(uint64_t*)0x7fff001fee10 = v3004;

    // 0x1420cd3f2: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t265;
    *(uint8_t*)0x7fff001fedfe = t266;
    *(uint8_t*)0x7fff001fedfd = t267;
    *(uint8_t*)0x7fff001fedfc = t268;
    *(uint8_t*)0x7fff001fedfb = t269;
    *(uint8_t*)0x7fff001fedfa = t270;
    *(uint8_t*)0x7fff001fedf9 = t271;
    *(uint64_t*)0x7fff001fedf8 = v3017;

    // 0x1420cd3fe: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t272;
    *(uint8_t*)0x7fff001fed76 = t273;
    *(uint8_t*)0x7fff001fed75 = t274;
    *(uint8_t*)0x7fff001fed74 = t275;
    *(uint8_t*)0x7fff001fed73 = t276;
    *(uint8_t*)0x7fff001fed72 = t277;
    *(uint8_t*)0x7fff001fed71 = t278;
    *(uint64_t*)0x7fff001fed70 = v3030;

    // 0x1420cd40a: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001fed67 = t244;
    *(uint8_t*)0x7fff001fed66 = t245;
    *(uint8_t*)0x7fff001fed65 = t246;
    *(uint8_t*)0x7fff001fed64 = t247;
    *(uint8_t*)0x7fff001fed63 = t248;
    *(uint8_t*)0x7fff001fed62 = t249;
    *(uint8_t*)0x7fff001fed61 = t250;
    *(uint64_t*)0x7fff001fed60 = v2978;

    // 0x1420cd42f: mov qword ptr [rdi + rax], rdx
    *(uint8_t*)0x7fff001fed67 = t279;
    *(uint8_t*)0x7fff001fed66 = t280;
    *(uint8_t*)0x7fff001fed65 = t281;
    *(uint8_t*)0x7fff001fed64 = t282;
    *(uint8_t*)0x7fff001fed63 = t283;
    *(uint8_t*)0x7fff001fed62 = t284;
    *(uint8_t*)0x7fff001fed61 = t285;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x1420cd454: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001fed67 = t237;
    *(uint8_t*)0x7fff001fed66 = t238;
    *(uint8_t*)0x7fff001fed65 = t239;
    *(uint8_t*)0x7fff001fed64 = t240;
    *(uint8_t*)0x7fff001fed63 = t241;
    *(uint8_t*)0x7fff001fed62 = t242;
    *(uint8_t*)0x7fff001fed61 = t243;
    *(uint64_t*)0x7fff001fed60 = v2965;

    // 0x1420cd479: mov qword ptr [rsi + rax], rbx
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x1420cd49e: mov qword ptr [rsi + rax], r15
    *(uint8_t*)0x7fff001fed67 = t223;
    *(uint8_t*)0x7fff001fed66 = t224;
    *(uint8_t*)0x7fff001fed65 = t225;
    *(uint8_t*)0x7fff001fed64 = t226;
    *(uint8_t*)0x7fff001fed63 = t227;
    *(uint8_t*)0x7fff001fed62 = t228;
    *(uint8_t*)0x7fff001fed61 = t229;
    *(uint64_t*)0x7fff001fed60 = v2820;

    // 0x1420cd4c3: mov qword ptr [rsi + rax], r8
    *(uint8_t*)0x7fff001fed67 = t265;
    *(uint8_t*)0x7fff001fed66 = t266;
    *(uint8_t*)0x7fff001fed65 = t267;
    *(uint8_t*)0x7fff001fed64 = t268;
    *(uint8_t*)0x7fff001fed63 = t269;
    *(uint8_t*)0x7fff001fed62 = t270;
    *(uint8_t*)0x7fff001fed61 = t271;
    *(uint64_t*)0x7fff001fed60 = v3017;

    // 0x1420cd4e8: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001fed67 = t251;
    *(uint8_t*)0x7fff001fed66 = t252;
    *(uint8_t*)0x7fff001fed65 = t253;
    *(uint8_t*)0x7fff001fed64 = t254;
    *(uint8_t*)0x7fff001fed63 = t255;
    *(uint8_t*)0x7fff001fed62 = t256;
    *(uint8_t*)0x7fff001fed61 = t257;
    *(uint64_t*)0x7fff001fed60 = v2991;

    // 0x1420cd52d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xcc;
    *(uint8_t*)0x7fff001fedbe = 0x5d;
    *(uint8_t*)0x7fff001fedbd = 0xba;
    *(uint8_t*)0x7fff001fedbc = 0xbb;
    *(uint8_t*)0x7fff001fedbb = 0x3a;
    *(uint8_t*)0x7fff001fedba = 0xe3;
    *(uint8_t*)0x7fff001fedb9 = 0x96;
    *(uint64_t*)0x7fff001fedb8 = v3356;

    // 0x1420cd54b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3388;

    // 0x1420cd583: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xcf;
    *(uint8_t*)0x7fff001fed9e = 0x35;
    *(uint8_t*)0x7fff001fed9d = 0x38;
    *(uint8_t*)0x7fff001fed9c = 0xad;
    *(uint8_t*)0x7fff001fed9b = 0xeb;
    *(uint8_t*)0x7fff001fed9a = 0xc1;
    *(uint8_t*)0x7fff001fed99 = 0xdd;
    *(uint64_t*)0x7fff001fed98 = v3448;

    // 0x1420cd597: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x42;
    *(uint8_t*)0x7fff001fed96 = 0x53;
    *(uint8_t*)0x7fff001fed95 = 0xb;
    *(uint8_t*)0x7fff001fed94 = 0xb5;
    *(uint8_t*)0x7fff001fed93 = 0xa7;
    *(uint8_t*)0x7fff001fed92 = 0x62;
    *(uint8_t*)0x7fff001fed91 = 0x35;
    *(uint64_t*)0x7fff001fed90 = v3468;

    // 0x1420cd5a1: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t286;
    *(uint8_t*)0x7fff001feda6 = t287;
    *(uint8_t*)0x7fff001feda5 = t288;
    *(uint8_t*)0x7fff001feda4 = t289;
    *(uint8_t*)0x7fff001feda3 = t290;
    *(uint8_t*)0x7fff001feda2 = t291;
    *(uint8_t*)0x7fff001feda1 = t292;
    *(uint64_t*)0x7fff001feda0 = v3487;

    // 0x1420cd5b6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3520;

    // 0x1420cd5be: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3535;

    // 0x1420cd5c2: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2879;

    // 0x1420cd5e0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4eec49ab1c23ff;

    // 0x1420cd5e3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1420cd5f3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4eec49ab1c2400;

    // 0x1420cd5f9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3601;

    // 0x1420cd66c: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3724;

    // 0x1420cd6e1: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420cd6e8: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1420cd6ef: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420cd6fa: mov qword ptr [r9 + r15], rdi
    *(uint8_t*)0x7fff001fed67 = t293;
    *(uint8_t*)0x7fff001fed66 = t294;
    *(uint8_t*)0x7fff001fed65 = t295;
    *(uint8_t*)0x7fff001fed64 = t296;
    *(uint8_t*)0x7fff001fed63 = t297;
    *(uint8_t*)0x7fff001fed62 = t298;
    *(uint8_t*)0x7fff001fed61 = t299;
    *(uint64_t*)0x7fff001fed60 = v3925;

    // 0x1420cd738: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420cd73e: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420cd753: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420cd75e: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420cd773: mov qword ptr [rdi + r13], rdx
    *(uint64_t*)0x7fff001fed60 = v4111;

    // 0x1420cd79e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xe1;
    *(uint8_t*)0x7fff001fede6 = 0x9d;
    *(uint8_t*)0x7fff001fede5 = 0x4d;
    *(uint8_t*)0x7fff001fede4 = 0x24;
    *(uint8_t*)0x7fff001fede3 = 0x66;
    *(uint8_t*)0x7fff001fede2 = 0x3f;
    *(uint8_t*)0x7fff001fede1 = 0xcc;
    *(uint64_t*)0x7fff001fede0 = v4182;

    // 0x1420cd7ff: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xe1;
    *(uint8_t*)0x7fff001fee06 = 0x9d;
    *(uint8_t*)0x7fff001fee05 = 0x4d;
    *(uint8_t*)0x7fff001fee04 = 0x24;
    *(uint8_t*)0x7fff001fee03 = 0x66;
    *(uint8_t*)0x7fff001fee02 = 0x3f;
    *(uint8_t*)0x7fff001fee01 = 0xcc;
    *(uint64_t*)0x7fff001fee00 = v4293;

    // 0x1420cd929: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2fc2e3743683b066;

    // 0x1420cd939: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4655;

    // 0x1420cda00: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4885;

    // 0x1420cda3b: mov qword ptr [r9 + r13], rcx
    *(uint8_t*)0x7fff001fed67 = 0xcc;
    *(uint8_t*)0x7fff001fed66 = 0x5d;
    *(uint8_t*)0x7fff001fed65 = 0xba;
    *(uint8_t*)0x7fff001fed64 = 0xbb;
    *(uint8_t*)0x7fff001fed63 = 0x3a;
    *(uint8_t*)0x7fff001fed62 = 0xe3;
    *(uint8_t*)0x7fff001fed61 = 0x96;
    *(uint64_t*)0x7fff001fed60 = v4951;

    // 0x1420cda58: cmp r10, rcx
    *(bytes<0>*)<sym> = t300;

    // 0x1420cda84: movzx ecx, bl
    *(bytes<0>*)<sym> = t301;
    *(bytes<0>*)<sym> = t302;

    // 0x1420cda87: and r13d, ecx
    *(bytes<0>*)<sym> = t303;

    // 0x1420cdbb7: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x8f;
    *(uint8_t*)0x7fff001fedb6 = 0xce;
    *(uint8_t*)0x7fff001fedb5 = 0xd7;
    *(uint8_t*)0x7fff001fedb4 = 0x2a;
    *(uint8_t*)0x7fff001fedb3 = 0xc0;
    *(uint8_t*)0x7fff001fedb2 = 0xc6;
    *(uint8_t*)0x7fff001fedb1 = 0x8;
    *(uint64_t*)0x7fff001fedb0 = v2846;

    // 0x1420cdbbf: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5426;

    // 0x1420cdc08: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v5503;

    // 0x1420cdc2d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t304;
    *(uint8_t*)0x7fff001fedee = t305;
    *(uint8_t*)0x7fff001feded = t306;
    *(uint8_t*)0x7fff001fedec = t307;
    *(uint8_t*)0x7fff001fedeb = t308;
    *(uint8_t*)0x7fff001fedea = t309;
    *(uint8_t*)0x7fff001fede9 = t310;
    *(uint64_t*)0x7fff001fede8 = v5553;

    // 0x1420cdc64: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t311;
    *(uint8_t*)0x7fff001fedd6 = t312;
    *(uint8_t*)0x7fff001fedd5 = t313;
    *(uint8_t*)0x7fff001fedd4 = t314;
    *(uint8_t*)0x7fff001fedd3 = t315;
    *(uint8_t*)0x7fff001fedd2 = t316;
    *(uint8_t*)0x7fff001fedd1 = t317;
    *(uint64_t*)0x7fff001fedd0 = v5644;

    // 0x1420cdccb: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t318;
    *(uint8_t*)0x7fff001fee0e = t319;
    *(uint8_t*)0x7fff001fee0d = t320;
    *(uint8_t*)0x7fff001fee0c = t321;
    *(uint8_t*)0x7fff001fee0b = t322;
    *(uint8_t*)0x7fff001fee0a = t323;
    *(uint8_t*)0x7fff001fee09 = t324;
    *(uint64_t*)0x7fff001fee08 = v5055;

    // 0x1420cdd02: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5516;

    // 0x1420cdd15: mov qword ptr [rdx], r10
    *(uint8_t*)0x7fff001fee47 = t311;
    *(uint8_t*)0x7fff001fee46 = t312;
    *(uint8_t*)0x7fff001fee45 = t313;
    *(uint8_t*)0x7fff001fee44 = t314;
    *(uint8_t*)0x7fff001fee43 = t315;
    *(uint8_t*)0x7fff001fee42 = t316;
    *(uint8_t*)0x7fff001fee41 = t317;
    *(uint64_t*)0x7fff001fee40 = v5644;

    // 0x1420cdd18: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t325;
    *(uint8_t*)0x7fff001fee4e = t326;
    *(uint8_t*)0x7fff001fee4d = t327;
    *(uint8_t*)0x7fff001fee4c = t328;
    *(uint8_t*)0x7fff001fee4b = t329;
    *(uint8_t*)0x7fff001fee4a = t330;
    *(uint8_t*)0x7fff001fee49 = t331;
    *(uint64_t*)0x7fff001fee48 = v5855;

    // 0x1420cdd43: mov qword ptr [rdx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t332;
    *(uint8_t*)0x7fff001feece = t333;
    *(uint8_t*)0x7fff001feecd = t334;
    *(uint8_t*)0x7fff001feecc = t335;
    *(uint8_t*)0x7fff001feecb = t336;
    *(uint8_t*)0x7fff001feeca = t337;
    *(uint8_t*)0x7fff001feec9 = t338;
    *(uint64_t*)0x7fff001feec8 = v5928;

    // 0x1420cdd7c: mov qword ptr [rdx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t339;
    *(uint8_t*)0x7fff001fef36 = t340;
    *(uint8_t*)0x7fff001fef35 = t341;
    *(uint8_t*)0x7fff001fef34 = t342;
    *(uint8_t*)0x7fff001fef33 = t343;
    *(uint8_t*)0x7fff001fef32 = t344;
    *(uint8_t*)0x7fff001fef31 = t345;
    *(uint64_t*)0x7fff001fef30 = v6018;

    // 0x1420cdd97: mov qword ptr [rdx + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t346;
    *(uint8_t*)0x7fff001fef46 = t347;
    *(uint8_t*)0x7fff001fef45 = t348;
    *(uint8_t*)0x7fff001fef44 = t349;
    *(uint8_t*)0x7fff001fef43 = t350;
    *(uint8_t*)0x7fff001fef42 = t351;
    *(uint8_t*)0x7fff001fef41 = t352;
    *(uint64_t*)0x7fff001fef40 = v6053;

    // 0x1420cde2d: mov qword ptr [rdx + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t353;
    *(uint8_t*)0x7fff001fef66 = t354;
    *(uint8_t*)0x7fff001fef65 = t355;
    *(uint8_t*)0x7fff001fef64 = t356;
    *(uint8_t*)0x7fff001fef63 = t357;
    *(uint8_t*)0x7fff001fef62 = t358;
    *(uint8_t*)0x7fff001fef61 = t359;
    *(uint64_t*)0x7fff001fef60 = v6212;

    // 0x1420cde73: mov qword ptr [rdx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t360;
    *(uint8_t*)0x7fff001fefb6 = t361;
    *(uint8_t*)0x7fff001fefb5 = t362;
    *(uint8_t*)0x7fff001fefb4 = t363;
    *(uint8_t*)0x7fff001fefb3 = t364;
    *(uint8_t*)0x7fff001fefb2 = t365;
    *(uint8_t*)0x7fff001fefb1 = t366;
    *(uint64_t*)0x7fff001fefb0 = v6299;

    // 0x1420cde84: mov qword ptr [rax + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe;
    *(uint8_t*)0x7fff001fefde = 0xa1;
    *(uint8_t*)0x7fff001fefdd = 0x5c;
    *(uint8_t*)0x7fff001fefdc = 0x18;
    *(uint8_t*)0x7fff001fefdb = 0xcc;
    *(uint8_t*)0x7fff001fefda = 0x31;
    *(uint8_t*)0x7fff001fefd9 = 0x9e;
    *(uint64_t*)0x7fff001fefd8 = v6320;

    // 0x1420cde8f: mov qword ptr [rax + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t367;
    *(uint8_t*)0x7fff001fefe6 = t368;
    *(uint8_t*)0x7fff001fefe5 = t369;
    *(uint8_t*)0x7fff001fefe4 = t370;
    *(uint8_t*)0x7fff001fefe3 = t371;
    *(uint8_t*)0x7fff001fefe2 = t372;
    *(uint8_t*)0x7fff001fefe1 = t373;
    *(uint64_t*)0x7fff001fefe0 = v6333;

    // 0x1403f4399: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x43;
    *(uint64_t*)0x7fff001fee38 = 0x1403f439e;

    // 0x1403f43a6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x43;
    *(uint64_t*)0x7fff001feff8 = 0x1403f43aa;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t374;
    *(uint8_t*)0xe19d4d24663fccee = t374;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t375;
    *(uint8_t*)0xe19d4d24663fccee = t375;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t376;
    *(uint8_t*)0xe19d4d24663fccee = t376;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t377;
    *(uint8_t*)0xe19d4d24663fccee = t377;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t378;
    *(uint8_t*)0xe19d4d24663fccee = t378;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t379;
    *(uint8_t*)0xe19d4d24663fccee = t379;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t380;
    *(uint8_t*)0xe19d4d24663fccee = t380;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t381;
    *(uint8_t*)0xe19d4d24663fccee = t381;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t382;
    *(uint8_t*)0xe19d4d24663fccee = t382;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t383;
    *(uint8_t*)0xe19d4d24663fccee = t383;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t384;
    *(uint8_t*)0xe19d4d24663fccee = t384;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t385;
    *(uint8_t*)0xe19d4d24663fccee = t385;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t386;
    *(uint8_t*)0xe19d4d24663fccee = t386;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t387;
    *(uint8_t*)0xe19d4d24663fccee = t387;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t388;
    *(uint8_t*)0xe19d4d24663fccee = t388;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t389;
    *(uint8_t*)0xe19d4d24663fccee = t389;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t390;
    *(uint8_t*)0xe19d4d24663fccee = t390;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t391;
    *(uint8_t*)0xe19d4d24663fccee = t391;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t392;
    *(uint8_t*)0xe19d4d24663fccee = t392;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t393;
    *(uint8_t*)0xe19d4d24663fccee = t393;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t394;
    *(uint8_t*)0xe19d4d24663fccee = t394;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t395;
    *(uint8_t*)0xe19d4d24663fccee = t395;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t396;
    *(uint8_t*)0xe19d4d24663fccee = t396;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t397;
    *(uint8_t*)0xe19d4d24663fccee = t397;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t398;
    *(uint8_t*)0xe19d4d24663fccee = t398;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t399;
    *(uint8_t*)0xe19d4d24663fccee = t399;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t400;
    *(uint8_t*)0xe19d4d24663fccee = t400;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t401;
    *(uint8_t*)0xe19d4d24663fccee = t401;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t402;
    *(uint8_t*)0xe19d4d24663fccee = t402;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t403;
    *(uint8_t*)0xe19d4d24663fccee = t403;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t404;
    *(uint8_t*)0xe19d4d24663fccee = t404;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t405;
    *(uint8_t*)0xe19d4d24663fccee = t405;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t406;
    *(uint8_t*)0xe19d4d24663fccee = t406;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t407;
    *(uint8_t*)0xe19d4d24663fccee = t407;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t408;
    *(uint8_t*)0xe19d4d24663fccee = t408;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t409;
    *(uint8_t*)0xe19d4d24663fccee = t409;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t410;
    *(uint8_t*)0xe19d4d24663fccee = t410;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t411;
    *(uint8_t*)0xe19d4d24663fccee = t411;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t412;
    *(uint8_t*)0xe19d4d24663fccee = t412;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t413;
    *(uint8_t*)0xe19d4d24663fccee = t413;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t414;
    *(uint8_t*)0xe19d4d24663fccee = t414;

    // 0xe19d4d24663fcd40: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t415;
    *(uint8_t*)0xe19d4d24663fccee = t415;

    // 0xe19d4d24663fcd42: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t416;
    *(uint8_t*)0xe19d4d24663fccee = t416;
```
