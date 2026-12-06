# Devirtualized pseudocode — chain driver_1403b1927

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b1927` |
| seed | `0x17d84f3489eec041` |
| insns_emulated | `3482` |
| expected_insns | `1063` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef220` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1005 |
| raw mem_writes | 5838 |
| stmts after lifting | 2213 |
| constant-only writes before fold | 1281 |
| constant-only writes after fold  | 1281 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 714 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef222
```

## CSE common sub-expressions

```
    t1 = (v2870 & v2868)
    t2 = (0x10 + v2818)
    t3 = (v2879 & v2868)
    t4 = (v2888 >> 0x27)
    t5 = zext<?>(v2916)
    t6 = (v2917 << 0x27)
    t7 = (v2881 - v2932)
    t8 = (v2934 + v2925)
    t9 = (v3013 * v2818)
   t10 = (v3020 - v2932)
   t11 = (v5034 ^ v5030)
   t12 = (v5036 * v5030)
   t13 = (v5047 >> 0x3c)
   t14 = (v5056 >> 0x20)
   t15 = (v5058 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
   t16 = (v5074 ^ v5072)
   t17 = (v5076 * v5072)
   t18 = (v5087 >> 0x3c)
   t19 = (v5096 >> 0x20)
   t20 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
   t21 = (v5065 ^ v5043)
   t22 = (v5112 * v5030)
   t23 = (v5105 ^ v5083)
   t24 = (v5123 * v5072)
   t25 = (v5136 ^ v5134)
   t26 = (v5138 * v5134)
   t27 = (v5149 >> 0x3c)
   t28 = (v5158 >> 0x20)
   t29 = (v5160 >> (zext<64>(extract<7:0>(v5151)) & 0x3f))
   t30 = (v5167 ^ v5145)
   t31 = (v5174 * v5134)
   t32 = (v5181 ^ v5130)
   t33 = (v5194 ^ v5192)
   t34 = (v5196 * v5192)
   t35 = (v5207 >> 0x3c)
   t36 = (v5216 >> 0x20)
   t37 = (v5218 >> (zext<64>(extract<7:0>(v5209)) & 0x3f))
   t38 = (v5232 ^ v5185)
   t39 = (v5225 ^ v5203)
   t40 = (v5241 * v5192)
   t41 = (v5248 ^ v5130)
   t42 = (v5259 ^ v5252)
   t43 = (v5119 ^ v5130)
   t44 = (v5286 + v5268)
   t45 = (v5261 | v5234)
   t46 = concat(0x0, ((v5308 == 1) ? 0x1 : 0x0))
   t47 = (v5314 ^ v5312)
   t48 = (v5316 * v5312)
   t49 = (v5327 >> 0x3c)
   t50 = (v5336 >> 0x20)
   t51 = (v5338 >> (zext<64>(extract<7:0>(v5329)) & 0x3f))
   t52 = (v5345 ^ v5323)
   t53 = (v5352 * v5312)
   t54 = (v5359 ^ v5130)
   t55 = concat(0x0, ((v5378 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v5384)
   t57 = (v5288 * v5392)
   t58 = (v5548 - v5509)
   t59 = (v5889 - v5881)
   t60 = (v5899 + v5891)
   t61 = (v6012 - v6004)
   t62 = (v6070 + v6014)
   t63 = (v6257 - v6244)
   t64 = (v6452 - v6004)
   t65 = (v6483 + v6475)
   t66 = (v6560 - v6004)
   t67 = (v6609 + v6601)
   t68 = (v6619 + v2792)
   t69 = (v6681 - v6683)
   t70 = (v6721 * v6685)
   t71 = (v6683 + v6723)
   t72 = -(v6727)
   t73 = (v6685 - v6747)
   t74 = (v6917 - v6919)
   t75 = (v6997 + v6919)
   t76 = (v7022 - v7013)
   t77 = (v7043 & v7034)
   t78 = (v7061 >> 0x27)
   t79 = zext<?>(v7072)
   t80 = zext<?>(v7088)
   t81 = (v7097 & v7024)
   t82 = zext<?>(v7114)
   t83 = (v7115 << 0x27)
   t84 = (v7123 | v7099)
   t85 = (v7137 - v7130)
   t86 = (v7020 & v7151)
   t87 = (v7011 >> 0x22)
   t88 = zext<?>(v7185)
   t89 = zext<?>(v7201)
   t90 = (v7024 & v7151)
   t91 = zext<?>(v7225)
   t92 = (v7226 << 0x22)
   t93 = (v7234 | v7210)
   t94 = (v7241 - v7130)
   t95 = (v7147 + v7130)
   t96 = (v7248 - v7147)
   t97 = (v7336 * v7325)
   t98 = (v7344 + v7334)
   t99 = (v7350 - v7344)
  t100 = (v7393 * v7391)
  t101 = (0x50749 + (v7432 + v7434))
  t102 = (v7601 - v7594)
  t103 = (v7603 + v7611)
  t104 = (v7613 * v7316)
  t105 = (v7621 - v7615)
  t106 = (v7629 + v7611)
  t107 = (v7603 - v7615)
  t108 = (v7661 + v7611)
  t109 = (v7615 + v7594)
  t110 = (v7757 + v7749)
  t111 = (v7786 + v7788)
  t112 = (v7792 - v7790)
  t113 = (v7814 - v7806)
  t114 = (v7826 + v7816)
  t115 = (v6553 - v7824)
  t116 = (v7858 + v7850)
  t117 = (v7884 + v7876)
  t118 = (v7948 * v7316)
  t119 = (v7954 * v7316)
  t120 = (v7960 + v7956)
  t121 = (v7982 + v7974)
  t122 = (v8004 + v7996)
  t123 = (v8026 + v8018)
  t124 = (v8048 + v8040)
  t125 = (v8062 + v8070)
  t126 = (v7950 + v3098)
  t127 = (v8140 + v8132)
  t128 = (v8142 + v7436)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2050)
  t137 = extract<55:48>(v2050)
  t138 = extract<47:40>(v2050)
  t139 = extract<39:32>(v2050)
  t140 = extract<31:24>(v2050)
  t141 = extract<23:16>(v2050)
  t142 = extract<15:8>(v2050)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2051)
  t165 = extract<55:48>(v2051)
  t166 = extract<47:40>(v2051)
  t167 = extract<39:32>(v2051)
  t168 = extract<31:24>(v2051)
  t169 = extract<23:16>(v2051)
  t170 = extract<15:8>(v2051)
  t171 = extract<63:56>(v2053)
  t172 = extract<55:48>(v2053)
  t173 = extract<47:40>(v2053)
  t174 = extract<39:32>(v2053)
  t175 = extract<31:24>(v2053)
  t176 = extract<23:16>(v2053)
  t177 = extract<15:8>(v2053)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2403)
  t193 = extract<55:48>(v2403)
  t194 = extract<47:40>(v2403)
  t195 = extract<39:32>(v2403)
  t196 = extract<31:24>(v2403)
  t197 = extract<23:16>(v2403)
  t198 = extract<15:8>(v2403)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2049)
  t207 = extract<55:48>(v2049)
  t208 = extract<47:40>(v2049)
  t209 = extract<39:32>(v2049)
  t210 = extract<31:24>(v2049)
  t211 = extract<23:16>(v2049)
  t212 = extract<15:8>(v2049)
  t213 = extract<63:56>(v2805)
  t214 = extract<55:48>(v2805)
  t215 = extract<47:40>(v2805)
  t216 = extract<39:32>(v2805)
  t217 = extract<31:24>(v2805)
  t218 = extract<23:16>(v2805)
  t219 = extract<15:8>(v2805)
  t220 = extract<63:56>(v2818)
  t221 = extract<55:48>(v2818)
  t222 = extract<47:40>(v2818)
  t223 = extract<39:32>(v2818)
  t224 = extract<31:24>(v2818)
  t225 = extract<23:16>(v2818)
  t226 = extract<15:8>(v2818)
  t227 = (v2881 - v2872)
  t228 = (extract<31:0>(v2901) + zext<?>(v2910))
  t229 = extract<63:56>(v3046)
  t230 = extract<55:48>(v3046)
  t231 = extract<47:40>(v3046)
  t232 = extract<39:32>(v3046)
  t233 = extract<31:24>(v3046)
  t234 = extract<23:16>(v3046)
  t235 = extract<15:8>(v3046)
  t236 = extract<63:56>(v3059)
  t237 = extract<55:48>(v3059)
  t238 = extract<47:40>(v3059)
  t239 = extract<39:32>(v3059)
  t240 = extract<31:24>(v3059)
  t241 = extract<23:16>(v3059)
  t242 = extract<15:8>(v3059)
  t243 = extract<63:56>(v3072)
  t244 = extract<55:48>(v3072)
  t245 = extract<47:40>(v3072)
  t246 = extract<39:32>(v3072)
  t247 = extract<31:24>(v3072)
  t248 = extract<23:16>(v3072)
  t249 = extract<15:8>(v3072)
  t250 = extract<63:56>(v3100)
  t251 = extract<55:48>(v3100)
  t252 = extract<47:40>(v3100)
  t253 = extract<39:32>(v3100)
  t254 = extract<31:24>(v3100)
  t255 = extract<23:16>(v3100)
  t256 = extract<15:8>(v3100)
  t257 = extract<63:56>(v3126)
  t258 = extract<55:48>(v3126)
  t259 = extract<47:40>(v3126)
  t260 = extract<39:32>(v3126)
  t261 = extract<31:24>(v3126)
  t262 = extract<23:16>(v3126)
  t263 = extract<15:8>(v3126)
  t264 = extract<63:56>(v3139)
  t265 = extract<55:48>(v3139)
  t266 = extract<47:40>(v3139)
  t267 = extract<39:32>(v3139)
  t268 = extract<31:24>(v3139)
  t269 = extract<23:16>(v3139)
  t270 = extract<15:8>(v3139)
  t271 = extract<63:56>(v3152)
  t272 = extract<55:48>(v3152)
  t273 = extract<47:40>(v3152)
  t274 = extract<39:32>(v3152)
  t275 = extract<31:24>(v3152)
  t276 = extract<23:16>(v3152)
  t277 = extract<15:8>(v3152)
  t278 = extract<63:56>(v3165)
  t279 = extract<55:48>(v3165)
  t280 = extract<47:40>(v3165)
  t281 = extract<39:32>(v3165)
  t282 = extract<31:24>(v3165)
  t283 = extract<23:16>(v3165)
  t284 = extract<15:8>(v3165)
  t285 = extract<63:56>(v5268)
  t286 = extract<55:48>(v5268)
  t287 = extract<47:40>(v5268)
  t288 = extract<39:32>(v5268)
  t289 = extract<31:24>(v5268)
  t290 = extract<23:16>(v5268)
  t291 = extract<15:8>(v5268)
  t292 = (v5363 - v5370)
  t293 = (extract<31:0>(v5382) & extract<31:0>(v5310))
  t294 = extract<63:56>(v5385)
  t295 = extract<55:48>(v5385)
  t296 = extract<47:40>(v5385)
  t297 = extract<39:32>(v5385)
  t298 = extract<31:24>(v5384)
  t299 = extract<23:16>(v5384)
  t300 = extract<15:8>(v5384)
  t301 = extract<63:56>(v6244)
  t302 = extract<55:48>(v6244)
  t303 = extract<47:40>(v6244)
  t304 = extract<39:32>(v6244)
  t305 = extract<31:24>(v6244)
  t306 = extract<23:16>(v6244)
  t307 = extract<15:8>(v6244)
  t308 = extract<63:56>(v6662)
  t309 = extract<55:48>(v6662)
  t310 = extract<47:40>(v6662)
  t311 = extract<39:32>(v6662)
  t312 = extract<31:24>(v6662)
  t313 = extract<23:16>(v6662)
  t314 = extract<15:8>(v6662)
  t315 = extract<31:0>(v7063)
  t316 = (extract<31:0>(v7063) + zext<?>(v7082))
  t317 = (v7045 - v7099)
  t318 = (v7088 - (v7072 + zext<?>(v7108)))
  t319 = extract<31:0>(v7176)
  t320 = (extract<31:0>(v7176) + zext<?>(v7195))
  t321 = (v7162 - v7210)
  t322 = (v7201 - (v7185 + zext<?>(v7219)))
  t323 = extract<63:56>(v7436)
  t324 = extract<55:48>(v7436)
  t325 = extract<47:40>(v7436)
  t326 = extract<39:32>(v7436)
  t327 = extract<31:24>(v7436)
  t328 = extract<23:16>(v7436)
  t329 = extract<15:8>(v7436)
  t330 = extract<63:56>(v6909)
  t331 = extract<55:48>(v6909)
  t332 = extract<47:40>(v6909)
  t333 = extract<39:32>(v6909)
  t334 = extract<31:24>(v6909)
  t335 = extract<23:16>(v6909)
  t336 = extract<15:8>(v6909)
  t337 = extract<63:56>(v7001)
  t338 = extract<55:48>(v7001)
  t339 = extract<47:40>(v7001)
  t340 = extract<39:32>(v7001)
  t341 = extract<31:24>(v7001)
  t342 = extract<23:16>(v7001)
  t343 = extract<15:8>(v7001)
  t344 = extract<63:56>(v7304)
  t345 = extract<55:48>(v7304)
  t346 = extract<47:40>(v7304)
  t347 = extract<39:32>(v7304)
  t348 = extract<31:24>(v7304)
  t349 = extract<23:16>(v7304)
  t350 = extract<15:8>(v7304)
  t351 = extract<63:56>(v7389)
  t352 = extract<55:48>(v7389)
  t353 = extract<47:40>(v7389)
  t354 = extract<39:32>(v7389)
  t355 = extract<31:24>(v7389)
  t356 = extract<23:16>(v7389)
  t357 = extract<15:8>(v7389)
  t358 = extract<63:56>(v7403)
  t359 = extract<55:48>(v7403)
  t360 = extract<47:40>(v7403)
  t361 = extract<39:32>(v7403)
  t362 = extract<31:24>(v7403)
  t363 = extract<23:16>(v7403)
  t364 = extract<15:8>(v7403)
  t365 = extract<63:56>(v7573)
  t366 = extract<55:48>(v7573)
  t367 = extract<47:40>(v7573)
  t368 = extract<39:32>(v7573)
  t369 = extract<31:24>(v7573)
  t370 = extract<23:16>(v7573)
  t371 = extract<15:8>(v7573)
  t372 = extract<63:56>(v7767)
  t373 = extract<55:48>(v7767)
  t374 = extract<47:40>(v7767)
  t375 = extract<39:32>(v7767)
  t376 = extract<31:24>(v7767)
  t377 = extract<23:16>(v7767)
  t378 = extract<15:8>(v7767)
  t379 = extract<63:56>(v7900)
  t380 = extract<55:48>(v7900)
  t381 = extract<47:40>(v7900)
  t382 = extract<39:32>(v7900)
  t383 = extract<31:24>(v7900)
  t384 = extract<23:16>(v7900)
  t385 = extract<15:8>(v7900)
  t386 = extract<7:0>(v8216)
  t387 = (0x2 * extract<7:0>(v8216))
  t388 = (0x3 * extract<7:0>(v8216))
  t389 = (0x4 * extract<7:0>(v8216))
  t390 = (0x5 * extract<7:0>(v8216))
  t391 = (0x6 * extract<7:0>(v8216))
  t392 = (0x7 * extract<7:0>(v8216))
  t393 = (0x8 * extract<7:0>(v8216))
  t394 = (0x9 * extract<7:0>(v8216))
  t395 = (0xa * extract<7:0>(v8216))
  t396 = (0xb * extract<7:0>(v8216))
  t397 = (0xc * extract<7:0>(v8216))
  t398 = (0xd * extract<7:0>(v8216))
  t399 = (0xe * extract<7:0>(v8216))
  t400 = (0xf * extract<7:0>(v8216))
  t401 = (0x10 * extract<7:0>(v8216))
  t402 = (0x11 * extract<7:0>(v8216))
  t403 = (0x12 * extract<7:0>(v8216))
  t404 = (0x13 * extract<7:0>(v8216))
  t405 = (0x14 * extract<7:0>(v8216))
  t406 = (0x15 * extract<7:0>(v8216))
  t407 = (0x16 * extract<7:0>(v8216))
  t408 = (0x17 * extract<7:0>(v8216))
  t409 = (0x18 * extract<7:0>(v8216))
  t410 = (0x19 * extract<7:0>(v8216))
  t411 = (0x1a * extract<7:0>(v8216))
  t412 = (0x1b * extract<7:0>(v8216))
  t413 = (0x1c * extract<7:0>(v8216))
  t414 = (0x1d * extract<7:0>(v8216))
  t415 = (0x1e * extract<7:0>(v8216))
  t416 = (0x1f * extract<7:0>(v8216))
  t417 = (0x20 * extract<7:0>(v8216))
  t418 = (0x21 * extract<7:0>(v8216))
  t419 = (0x22 * extract<7:0>(v8216))
  t420 = (0x23 * extract<7:0>(v8216))
  t421 = (0x24 * extract<7:0>(v8216))
  t422 = (0x25 * extract<7:0>(v8216))
  t423 = (0x26 * extract<7:0>(v8216))
  t424 = (0x27 * extract<7:0>(v8216))
  t425 = (0x28 * extract<7:0>(v8216))
  t426 = (0x29 * extract<7:0>(v8216))
  t427 = (0x2a * extract<7:0>(v8216))
  t428 = (0x2b * extract<7:0>(v8216))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414f57ff: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406907e0: mov rbp, rsp
    rbp = v2770;

    // 0x1406907ea: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1406907f5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1406907fe: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140690806: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140690831: mov r8, rcx
    r8 = v2853;

    // 0x140690842: mov rcx, rsi
    rcx = v2818;

    // 0x140690845: and rcx, rdx
    rcx = t1;

    // 0x140690848: lea rax, [rsi + 0x10]
    rax = t2;

    // 0x14069084c: and rax, rdx
    rax = t3;

    // 0x14069084f: mov rdx, rsi
    rdx = v2818;

    // 0x140690859: shr rdx, 0x27
    rdx = t4;

    // 0x140690860: adc edx, 0
    rdx = t5;

    // 0x140690863: shl rdx, 0x27
    rdx = t6;

    // 0x14069086e: sub rax, r15
    rax = t7;

    // 0x140690871: add rax, rdx
    rax = t8;

    // 0x14069089f: mov rdi, rdx
    rdi = v2996;

    // 0x1406908b3: imul rcx, rsi
    rcx = t9;

    // 0x1406908b7: sub rcx, r15
    rcx = t10;

    // 0x1406908ba: sub rcx, rax
    rcx = v3024;

    // 0x1406908bd: lea rdx, [rax + r15]
    rdx = v2932;

    // 0x1406908c5: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1406908d1: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1406908dd: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1406908ec: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1406908f8: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140690900: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14069090f: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14069091b: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14069092a: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140690939: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140690945: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140690976: mov rcx, r13
    rcx = v3191;

    // 0x140690993: mov rbx, r8
    rbx = v3178;

    // 0x140690996: xor rbx, r9
    rbx = v3230;

    // 0x14069099d: mov rcx, rbx
    rcx = v3241;

    // 0x1406909a4: mov rsi, rbx
    rsi = v3241;

    // 0x1406909bb: mov r14, r8
    r14 = v3178;

    // 0x1406909be: xor r14, rbx
    r14 = v3277;

    // 0x1406909c5: mov rcx, r14
    rcx = v3288;

    // 0x1406909cc: mov rdx, r14
    rdx = v3288;

    // 0x1406909ee: mov rbx, r8
    rbx = v3178;

    // 0x1406909f1: xor rbx, r9
    rbx = v3339;

    // 0x1406909f8: mov rcx, rbx
    rcx = v3350;

    // 0x1406909ff: mov r14, rbx
    r14 = v3350;

    // 0x140690a31: mov rsi, rax
    rsi = v3098;

    // 0x140690a39: or rdi, rcx
    rdi = v3381;

    // 0x140690a50: mov r14, r8
    r14 = v3178;

    // 0x140690a53: xor r14, r9
    r14 = v3463;

    // 0x140690a5a: mov rcx, r14
    rcx = v3474;

    // 0x140690a61: mov r15, r14
    r15 = v3474;

    // 0x140690aa7: imul r11, rax
    r11 = v3222;

    // 0x140690ab8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2820;

    // 0x140690abf: mov rcx, r13
    rcx = v3191;

    // 0x140690adc: mov r15, r8
    r15 = v3178;

    // 0x140690adf: xor r15, r14
    r15 = v3624;

    // 0x140690ae6: mov rcx, r15
    rcx = v3635;

    // 0x140690aed: mov rbx, r15
    rbx = v3635;

    // 0x140690b08: mov rdx, r8
    rdx = v3178;

    // 0x140690b0b: xor rdx, r12
    rdx = v3675;

    // 0x140690b12: mov rcx, rdx
    rcx = v3686;

    // 0x140690b19: mov rax, rdx
    rax = v3686;

    // 0x140690b34: mov rdx, rax
    rdx = v3733;

    // 0x140690b4e: mov r14, r8
    r14 = v3178;

    // 0x140690b58: xor r14, rbx
    r14 = v3755;

    // 0x140690b5f: mov rcx, r14
    rcx = v3777;

    // 0x140690b66: mov r15, r14
    r15 = v3777;

    // 0x140690b6d: shr r15, cl
    r15 = v3792;

    // 0x140690b8e: mov r12, qword ptr [rbp - 0x50]
    r12 = v2853;

    // 0x140690b98: or rcx, rax
    rcx = v3748;

    // 0x140690ba8: xor r8, rax
    r8 = v3866;

    // 0x140690baf: mov rcx, r8
    rcx = v3875;

    // 0x140690bb6: mov r15, r8
    r15 = v3875;

    // 0x140690be1: imul r11, rax
    r11 = v3616;

    // 0x140690be5: mov rdx, rax
    rdx = v3936;

    // 0x140690bee: sub r10, r9
    r10 = v3957;

    // 0x140690bfe: mov r11, rax
    r11 = v3975;

    // 0x140690c0b: mov rbx, rdi
    rbx = v3595;

    // 0x140690c11: mov rcx, r13
    rcx = v3191;

    // 0x140690c34: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3545;

    // 0x140690c38: imul r10, rdi
    r10 = v4008;

    // 0x140690c5f: mov r8, rdx
    r8 = v3947;

    // 0x140690c66: imul r10, rdx
    r10 = v4067;

    // 0x140690c74: lea rsi, [r9 + rdx]
    rsi = v4108;

    // 0x140690c80: add rdx, rcx
    rdx = v4108;

    // 0x140690c87: sub rax, rcx
    rax = v4100;

    // 0x140690c97: mov r15, rcx
    r15 = v4156;

    // 0x140690ca4: mov r9, rbx
    r9 = v3987;

    // 0x140690caa: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3085;

    // 0x140690cb8: mov rcx, rdx
    rcx = v4181;

    // 0x140690cbb: mov r14, rdx
    r14 = v4181;

    // 0x140690ceb: imul rsi, rdi
    rsi = v4203;

    // 0x140690d0f: imul rsi, r8
    rsi = v4269;

    // 0x140690d1d: sub rax, rcx
    rax = v4289;

    // 0x140690d30: add rdx, rcx
    rdx = v4319;

    // 0x140690d33: mov r14, qword ptr [rbp - 0x10]
    r14 = v2996;

    // 0x140690d3b: add rdx, rsi
    rdx = v4327;

    // 0x140690d47: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3113;

    // 0x140690d4b: mov rcx, rdi
    rcx = v4362;

    // 0x140690d51: mov rsi, rdi
    rsi = v4362;

    // 0x140690d54: mov r8, rdi
    r8 = v4362;

    // 0x140690d73: mov rdi, rax
    rdi = v4407;

    // 0x140690d83: mov r10, rsi
    r10 = v4428;

    // 0x140690dab: mov r13, r14
    r13 = v4335;

    // 0x140690db9: add r10, rax
    r10 = v4500;

    // 0x140690dc0: add rdi, r10
    rdi = v4511;

    // 0x140690dfd: mov r11, rsi
    r11 = v4543;

    // 0x140690ebf: mov rax, qword ptr [rbp - 0x98]
    rax = v3098;

    // 0x140690ee7: sub rdi, rcx
    rdi = v4980;

    // 0x140690efb: add rdx, rsi
    rdx = v4916;

    // 0x140690efe: add rdx, rcx
    rdx = v5014;

    // 0x140690f0b: mov r14, qword ptr [rbp - 0x18]
    r14 = v3152;

    // 0x140690f0f: mov r10, r14
    r10 = v5032;

    // 0x140690f12: xor r10, r8
    r10 = t11;

    // 0x140690f15: imul r10, r8
    r10 = t12;

    // 0x140690f19: mov rcx, r10
    rcx = v5043;

    // 0x140690f1c: shr rcx, 0x3c
    rcx = t13;

    // 0x140690f20: mov rbx, r10
    rbx = v5043;

    // 0x140690f23: shr rbx, 0x20
    rbx = t14;

    // 0x140690f27: shr rbx, cl
    rbx = t15;

    // 0x140690f34: mov r11, r14
    r11 = v5032;

    // 0x140690f37: xor r11, rax
    r11 = t16;

    // 0x140690f3a: imul r11, rax
    r11 = t17;

    // 0x140690f3e: mov rcx, r11
    rcx = v5083;

    // 0x140690f41: shr rcx, 0x3c
    rcx = t18;

    // 0x140690f45: mov rdi, r11
    rdi = v5083;

    // 0x140690f48: shr rdi, 0x20
    rdi = t19;

    // 0x140690f4c: shr rdi, cl
    rdi = t20;

    // 0x140690f4f: xor rbx, r10
    rbx = t21;

    // 0x140690f52: imul rbx, r8
    rbx = t22;

    // 0x140690f56: xor rdi, r11
    rdi = t23;

    // 0x140690f59: imul rdi, rax
    rdi = t24;

    // 0x140690f67: mov r10, r14
    r10 = v5032;

    // 0x140690f6a: xor r10, rax
    r10 = t25;

    // 0x140690f6d: imul r10, rax
    r10 = t26;

    // 0x140690f71: mov rcx, r10
    rcx = v5145;

    // 0x140690f74: shr rcx, 0x3c
    rcx = t27;

    // 0x140690f78: mov r8, r10
    r8 = v5145;

    // 0x140690f7b: shr r8, 0x20
    r8 = t28;

    // 0x140690f7f: shr r8, cl
    r8 = t29;

    // 0x140690f82: xor r8, r10
    r8 = t30;

    // 0x140690f85: imul r8, rax
    r8 = t31;

    // 0x140690f89: xor r8, rdi
    r8 = t32;

    // 0x140690f96: mov r10, r14
    r10 = v5032;

    // 0x140690f99: xor r10, rax
    r10 = t33;

    // 0x140690f9c: imul r10, rax
    r10 = t34;

    // 0x140690fa0: mov rcx, r10
    rcx = v5203;

    // 0x140690fa3: shr rcx, 0x3c
    rcx = t35;

    // 0x140690fa7: mov r11, r10
    r11 = v5203;

    // 0x140690faa: shr r11, 0x20
    r11 = t36;

    // 0x140690fae: shr r11, cl
    r11 = t37;

    // 0x140690fbb: xor rcx, r8
    rcx = t38;

    // 0x140690fbe: xor r11, r10
    r11 = t39;

    // 0x140690fc1: imul r11, rax
    r11 = t40;

    // 0x140690fc5: xor r11, rdi
    r11 = t41;

    // 0x140690fd2: xor rax, r11
    rax = t42;

    // 0x140690fd5: xor rbx, rdi
    rbx = t43;

    // 0x140690fe9: add r8, rbx
    r8 = t44;

    // 0x140690fee: or rax, rcx
    rax = t45;

    // 0x140690ff1: sete bl
    rbx = t46;

    // 0x140690ffe: mov r11, r14
    r11 = v5032;

    // 0x140691001: xor r11, rax
    r11 = t47;

    // 0x140691004: imul r11, rax
    r11 = t48;

    // 0x140691008: mov rcx, r11
    rcx = v5323;

    // 0x14069100b: shr rcx, 0x3c
    rcx = t49;

    // 0x14069100f: mov r10, r11
    r10 = v5323;

    // 0x140691012: shr r10, 0x20
    r10 = t50;

    // 0x140691016: shr r10, cl
    r10 = t51;

    // 0x140691019: xor r10, r11
    r10 = t52;

    // 0x14069101c: imul r10, rax
    r10 = t53;

    // 0x140691020: xor r10, rdi
    r10 = t54;

    // 0x140691035: sete al
    rax = t55;

    // 0x140691038: and eax, ebx
    rax = t56;

    // 0x14069103a: mov r15, rax
    r15 = v5385;

    // 0x14069104b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3178;

    // 0x140691052: mov r10, rsi
    r10 = v5407;

    // 0x140691055: xor r10, rax
    r10 = v5405;

    // 0x14069105c: mov rcx, r10
    rcx = v5418;

    // 0x140691063: mov rdi, r10
    rdi = v5418;

    // 0x14069107a: mov rbx, rsi
    rbx = v5407;

    // 0x14069107d: xor rbx, r11
    rbx = v5454;

    // 0x140691084: mov rcx, rbx
    rcx = v5465;

    // 0x14069108b: mov r10, rbx
    r10 = v5465;

    // 0x140691092: shr r10, cl
    r10 = v5480;

    // 0x1406910a0: imul r8, r15
    r8 = t57;

    // 0x1406910af: mov rcx, rax
    rcx = v5526;

    // 0x1406910c6: sub rax, r8
    rax = t58;

    // 0x1406910ec: mov r11, rsi
    r11 = v5407;

    // 0x1406910ef: xor r11, rdi
    r11 = v5588;

    // 0x1406910f6: mov rcx, r11
    rcx = v5599;

    // 0x1406910fd: mov r14, r11
    r14 = v5599;

    // 0x140691123: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4110;

    // 0x140691127: mov r9, qword ptr [rbp - 0x58]
    r9 = v4468;

    // 0x14069112f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4127;

    // 0x140691133: mov r9, qword ptr [rbp - 0x68]
    r9 = v4483;

    // 0x14069114d: mov r14, rsi
    r14 = v5407;

    // 0x140691150: xor r14, r9
    r14 = v5695;

    // 0x140691157: mov rcx, r14
    rcx = v5706;

    // 0x14069115e: mov r15, r14
    r15 = v5706;

    // 0x140691172: mov r11, qword ptr [rbp - 0x60]
    r11 = v4341;

    // 0x1406911a2: mov r14, rsi
    r14 = v5407;

    // 0x1406911a5: xor rsi, rdx
    rsi = v5787;

    // 0x1406911ac: mov rcx, rsi
    rcx = v5798;

    // 0x1406911b3: mov r11, rsi
    r11 = v5798;

    // 0x1406911d5: add rax, r8
    rax = v5509;

    // 0x1406911d8: mov rcx, r11
    rcx = v5863;

    // 0x1406911db: sub rcx, rax
    rcx = t59;

    // 0x1406911e8: add rsi, rcx
    rsi = t60;

    // 0x1406911eb: mov r11, qword ptr [rbp - 0x30]
    r11 = v3545;

    // 0x140691200: mov rdi, r14
    rdi = v5789;

    // 0x140691203: mov r15, r14
    r15 = v5789;

    // 0x140691206: xor rdi, rdx
    rdi = v5929;

    // 0x14069120d: mov rcx, rdi
    rcx = v5942;

    // 0x140691214: mov r8, rdi
    r8 = v5942;

    // 0x140691231: add rsi, rax
    rsi = v5881;

    // 0x140691234: mov rdi, r8
    rdi = v5982;

    // 0x140691237: sub rdi, rsi
    rdi = t61;

    // 0x140691253: mov r9, rax
    r9 = v6024;

    // 0x140691256: mov r10, rax
    r10 = v6024;

    // 0x140691259: xor r9, r8
    r9 = v6028;

    // 0x140691260: mov rcx, r9
    rcx = v6041;

    // 0x140691267: mov rdx, r9
    rdx = v6041;

    // 0x14069127b: add rax, rdi
    rax = t62;

    // 0x14069128f: mov r9, r10
    r9 = v6032;

    // 0x140691292: xor r9, rdi
    r9 = v6091;

    // 0x140691299: mov rcx, r9
    rcx = v6102;

    // 0x1406912a0: mov r8, r9
    r8 = v6102;

    // 0x1406912be: mov r9, r10
    r9 = v6032;

    // 0x1406912c1: mov rbx, r10
    rbx = v6032;

    // 0x1406912c4: xor r9, rdi
    r9 = v6149;

    // 0x1406912cb: mov rcx, r9
    rcx = v6162;

    // 0x1406912d2: mov r10, r9
    r10 = v6162;

    // 0x140691304: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2820;

    // 0x14069130b: mov r11, qword ptr [rbp - 0x10]
    r11 = v2996;

    // 0x140691312: lea r10, [rsi + rax]
    r10 = v6004;

    // 0x140691324: sub rdx, r10
    rdx = t63;

    // 0x140691344: mov r10, rbx
    r10 = v6153;

    // 0x140691347: mov r12, rbx
    r12 = v6153;

    // 0x14069134e: xor r10, r9
    r10 = v6293;

    // 0x140691355: mov rcx, r10
    rcx = v6317;

    // 0x14069135c: mov r14, r10
    r14 = v6317;

    // 0x140691387: mov rbx, r9
    rbx = v6388;

    // 0x140691394: mov r10, r12
    r10 = v6297;

    // 0x140691397: xor r10, r9
    r10 = v6392;

    // 0x14069139e: mov rcx, r10
    rcx = v6403;

    // 0x1406913a5: mov r14, r10
    r14 = v6403;

    // 0x1406913bf: sub r14, rsi
    r14 = t64;

    // 0x1406913c2: sub r14, rax
    r14 = v6459;

    // 0x1406913c5: sub r14, rdx
    r14 = v6467;

    // 0x1406913d2: add rdi, r14
    rdi = t65;

    // 0x1406913d5: mov r12, qword ptr [rbp - 0x80]
    r12 = v3947;

    // 0x1406913e6: mov r9, r15
    r9 = v5933;

    // 0x1406913e9: xor r9, r8
    r9 = v6502;

    // 0x1406913f0: mov rcx, r9
    rcx = v6513;

    // 0x1406913f7: mov r15, r9
    r15 = v6513;

    // 0x14069140f: mov rcx, r15
    rcx = v6553;

    // 0x140691412: sub rcx, rsi
    rcx = t66;

    // 0x140691415: sub rcx, rax
    rcx = v6562;

    // 0x140691420: sub rcx, rdx
    rcx = v6570;

    // 0x140691423: sub rcx, rdi
    rcx = v6593;

    // 0x140691430: add rax, rcx
    rax = t67;

    // 0x140691433: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6244;

    // 0x140691437: add rcx, qword ptr [rbp - 0xa0]
    rcx = t68;

    // 0x14069143e: add rcx, rdx
    rcx = v6621;

    // 0x140691441: add rcx, rdi
    rcx = v6629;

    // 0x140691448: mov r8, r12
    r8 = v6495;

    // 0x14069144f: add rcx, rax
    rcx = v6637;

    // 0x140691456: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2805;

    // 0x14069145a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3059;

    // 0x140691461: sub rdx, rsi
    rdx = t69;

    // 0x140691464: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2820;

    // 0x140691470: mov r12, r13
    r12 = v5674;

    // 0x140691476: mov rax, qword ptr [rbp - 0x40]
    rax = v5385;

    // 0x14069147a: imul rax, rdx
    rax = t70;

    // 0x14069147e: add rsi, rax
    rsi = t71;

    // 0x140691481: sub r12, rsi
    r12 = t72;

    // 0x14069148c: add rax, r12
    rax = v6723;

    // 0x14069148f: sub rdx, rax
    rdx = t73;

    // 0x14069149a: mov rax, r13
    rax = v5674;

    // 0x1406914a0: sub rax, rsi
    rax = t72;

    // 0x1406914a3: sub rax, r12
    rax = v6789;

    // 0x1406914a6: add r12, rsi
    r12 = v6727;

    // 0x1406914a9: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5834;

    // 0x1406914ad: or rsi, qword ptr [rbp - 0x30]
    rsi = v5911;

    // 0x1406914b1: mov rcx, rsi
    rcx = v6815;

    // 0x1406914bc: sub rax, rcx
    rax = v6797;

    // 0x1406914bf: sub rdx, rcx
    rdx = v6755;

    // 0x1406914c2: add r12, rcx
    r12 = v6805;

    // 0x1406914ca: mov rcx, rdx
    rcx = v6847;

    // 0x1406914cd: sub rcx, rax
    rcx = v6867;

    // 0x1406914d0: add r12, rax
    r12 = v6855;

    // 0x1406914d3: or r8, rbx
    r8 = v6434;

    // 0x1406914da: mov rdi, r8
    rdi = v6885;

    // 0x1406914e1: add r12, rcx
    r12 = v6877;

    // 0x1406914e4: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3046;

    // 0x1406914eb: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3139;

    // 0x1406914f2: sub rcx, rdx
    rcx = t74;

    // 0x14069150a: or r8, rsi
    r8 = v6951;

    // 0x14069151d: or r14, rdi
    r14 = v6983;

    // 0x140691520: imul r14, rcx
    r14 = v6921;

    // 0x140691524: add r14, rdx
    r14 = t75;

    // 0x140691527: mov r9, r13
    r9 = v5674;

    // 0x14069152a: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3072;

    // 0x140691531: or r9, r10
    r9 = v7011;

    // 0x140691534: lea rdi, [r10 + r13]
    rdi = v7011;

    // 0x140691538: mov rsi, rdi
    rsi = v7020;

    // 0x14069153b: sub rsi, r9
    rsi = t76;

    // 0x14069153e: mov r11, r13
    r11 = v5674;

    // 0x14069154e: mov rcx, rdi
    rcx = v7020;

    // 0x140691551: and rcx, rax
    rcx = t77;

    // 0x140691554: mov r9, r13
    r9 = v5674;

    // 0x14069155b: mov rax, r10
    rax = v7011;

    // 0x14069155e: shr rax, 0x27
    rax = t78;

    // 0x140691565: or edx, eax
    rdx = t79;

    // 0x14069156a: adc r9d, eax
    r9 = t80;

    // 0x140691577: and rax, rsi
    rax = t81;

    // 0x14069157d: sbb r9d, edx
    r9 = t82;

    // 0x140691580: shl r9, 0x27
    r9 = t83;

    // 0x140691584: or r9, rax
    r9 = t84;

    // 0x140691587: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3100;

    // 0x14069158e: sub r11, r9
    r11 = t85;

    // 0x140691591: imul r8, r11
    r8 = v7139;

    // 0x14069159f: mov rcx, r13
    rcx = v5674;

    // 0x1406915a5: and rdi, rax
    rdi = t86;

    // 0x1406915ac: shr r10, 0x22
    r10 = t87;

    // 0x1406915b3: or edx, r10d
    rdx = t88;

    // 0x1406915b9: adc r13d, r10d
    r13 = t89;

    // 0x1406915bc: and rsi, rax
    rsi = t90;

    // 0x1406915c2: sbb r13d, edx
    r13 = t91;

    // 0x1406915c5: shl r13, 0x22
    r13 = t92;

    // 0x1406915c9: or r13, rsi
    r13 = t93;

    // 0x1406915cc: sub r13, r9
    r13 = t94;

    // 0x1406915cf: lea rax, [r8 + r9]
    rax = t95;

    // 0x1406915d3: sub r13, r8
    r13 = t96;

    // 0x1406915d6: mov rdi, r11
    rdi = v7139;

    // 0x1406915dc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6267;

    // 0x1406915e4: add rax, r13
    rax = v7256;

    // 0x1406915e7: sub rdi, r13
    rdi = v7268;

    // 0x1406915ea: mov r13, qword ptr [rbp - 0x78]
    r13 = v6885;

    // 0x1406915f2: add rdi, rax
    rdi = v7282;

    // 0x1406915f5: mov r9, qword ptr [rbp - 0x90]
    r9 = v5530;

    // 0x1406915fc: mov rax, r9
    rax = v7312;

    // 0x1406915ff: mov r10, qword ptr [rbp - 0x40]
    r10 = v5385;

    // 0x140691603: or rax, r10
    rax = v7316;

    // 0x140691606: or rax, qword ptr [rbp - 0x10]
    rax = v7318;

    // 0x14069160a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3113;

    // 0x14069160e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4916;

    // 0x140691618: imul rcx, rax
    rcx = t97;

    // 0x14069161c: mov r8, qword ptr [rbp - 0x50]
    r8 = v6153;

    // 0x140691623: lea rax, [rcx + rdx]
    rax = t98;

    // 0x140691627: sub r8, rcx
    r8 = t99;

    // 0x14069162a: mov rcx, r13
    rcx = v7298;

    // 0x14069162d: or rcx, rsi
    rcx = v7276;

    // 0x140691634: add r8, rax
    r8 = v7358;

    // 0x140691637: mov r11, r8
    r11 = v7381;

    // 0x14069163a: mov rax, qword ptr [rbp - 0x108]
    rax = v2818;

    // 0x14069164b: imul rdx, rax
    rdx = t100;

    // 0x140691653: add rdx, rax
    rdx = v7391;

    // 0x140691656: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3126;

    // 0x14069165d: mov r8, qword ptr [rbp - 0x88]
    r8 = v3178;

    // 0x140691664: sub rsi, r8
    rsi = v7411;

    // 0x140691667: mov rax, qword ptr [rbp - 0xe0]
    rax = v3523;

    // 0x14069166e: or rax, qword ptr [rbp - 0xf0]
    rax = v3443;

    // 0x14069167f: mov rax, qword ptr [rbp - 0x18]
    rax = v6662;

    // 0x140691683: lea rax, [rcx + rax + 0x50749]
    rax = t101;

    // 0x14069168f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x1406916b6: mov r12, rcx
    r12 = v7449;

    // 0x1406916ca: mov r14, qword ptr [rbp - 0x38]
    r14 = v5834;

    // 0x1406916d3: or rbx, r13
    rbx = v7555;

    // 0x1406916d6: imul rbx, rsi
    rbx = v7415;

    // 0x1406916da: add rbx, r8
    rbx = v7569;

    // 0x1406916f3: mov r8, qword ptr [rbp - 0x110]
    r8 = v3165;

    // 0x1406916fa: sub r8, rdx
    r8 = t102;

    // 0x140691707: lea rcx, [r8 + rsi]
    rcx = t103;

    // 0x14069170b: imul rcx, r10
    rcx = t104;

    // 0x14069170f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5680;

    // 0x140691716: sub rbx, rcx
    rbx = t105;

    // 0x140691719: add rbx, rsi
    rbx = t106;

    // 0x14069171c: mov rdi, rbx
    rdi = v7637;

    // 0x140691723: mov r11, r9
    r11 = v7312;

    // 0x140691726: sub r8, rcx
    r8 = t107;

    // 0x140691729: sub r8, rdi
    r8 = v7653;

    // 0x14069172c: add r8, rsi
    r8 = t108;

    // 0x14069172f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6815;

    // 0x140691737: sub rbx, rdi
    rbx = v7637;

    // 0x14069173a: sub rbx, rsi
    rbx = v7683;

    // 0x14069173d: mov rax, qword ptr [rbp - 0x20]
    rax = v6267;

    // 0x140691745: sub r8, rsi
    r8 = v7669;

    // 0x140691748: sub r8, rbx
    r8 = v7705;

    // 0x14069174f: add rcx, rdx
    rcx = t109;

    // 0x140691752: add rcx, rdi
    rcx = v7725;

    // 0x140691755: add rcx, rsi
    rcx = v7733;

    // 0x140691758: add rcx, rbx
    rcx = v7741;

    // 0x140691765: add rdx, rcx
    rdx = t110;

    // 0x140691768: add rdx, r8
    rdx = v7759;

    // 0x140691773: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2792;

    // 0x14069177a: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5268;

    // 0x140691781: lea rdx, [r8 + rsi]
    rdx = t111;

    // 0x14069178f: sub rcx, rdx
    rcx = t112;

    // 0x140691796: add rsi, rcx
    rsi = v7788;

    // 0x140691799: mov r9, qword ptr [rbp - 0x60]
    r9 = v5982;

    // 0x14069179d: sub r9, rsi
    r9 = t113;

    // 0x1406917a0: mov rdi, rsi
    rdi = v7806;

    // 0x1406917ad: add rsi, r9
    rsi = t114;

    // 0x1406917b0: sub r15, rdi
    r15 = t115;

    // 0x1406917b3: mov r9, qword ptr [rbp - 0x30]
    r9 = v5911;

    // 0x1406917bb: sub r15, rsi
    r15 = v7836;

    // 0x1406917c8: add rdi, r15
    rdi = t116;

    // 0x1406917cb: add rcx, rdx
    rcx = v7790;

    // 0x1406917ce: add rcx, rsi
    rcx = v7868;

    // 0x1406917db: add rdx, rcx
    rdx = t117;

    // 0x1406917de: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6495;

    // 0x1406917e6: add rdx, rdi
    rdx = v7886;

    // 0x140691814: imul rcx, r10
    rcx = t118;

    // 0x140691822: imul rdx, r10
    rdx = t119;

    // 0x140691830: add rsi, rdx
    rsi = t120;

    // 0x140691837: sub rdx, rsi
    rdx = v7956;

    // 0x140691844: add rdi, rdx
    rdi = t121;

    // 0x14069184b: sub rdx, rdi
    rdx = v7974;

    // 0x140691858: add r8, rdx
    r8 = t122;

    // 0x14069185f: sub rdx, r8
    rdx = v7996;

    // 0x14069186c: add r9, rdx
    r9 = t123;

    // 0x140691873: sub rdx, r9
    rdx = v8018;

    // 0x140691880: add r10, rdx
    r10 = t124;

    // 0x140691888: sub rdx, r10
    rdx = v8040;

    // 0x140691895: add rdx, rax
    rdx = t125;

    // 0x14069189c: add rcx, qword ptr [rbp - 0x98]
    rcx = t126;

    // 0x1406918a3: add rcx, rsi
    rcx = v8084;

    // 0x1406918a6: add rcx, rdi
    rcx = v8092;

    // 0x1406918a9: add rcx, r8
    rcx = v8100;

    // 0x1406918ac: add rcx, r9
    rcx = v8108;

    // 0x1406918af: add rcx, r10
    rcx = v8116;

    // 0x1406918b2: add rcx, rdx
    rcx = v8124;

    // 0x1406918bf: add rdx, rcx
    rdx = t127;

    // 0x1406918c2: add rdx, qword ptr [rbp - 0x28]
    rdx = t128;

    // 0x1406918cd: pop rbp
    rbp = v2057;

    // 0x1403eff43: mov rsp, r12
    rsp = v7517;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6909;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7001;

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
    r9 = v7304;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7389;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7403;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7573;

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
    rdx = v7767;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403eff53: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t129;
    *(uint8_t*)0x7fff001fee4e = t130;
    *(uint8_t*)0x7fff001fee4d = t131;
    *(uint8_t*)0x7fff001fee4c = t132;
    *(uint8_t*)0x7fff001fee4b = t133;
    *(uint8_t*)0x7fff001fee4a = t134;
    *(uint8_t*)0x7fff001fee49 = t135;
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
    *(uint8_t*)0x7fff001fee77 = t136;
    *(uint8_t*)0x7fff001fee76 = t137;
    *(uint8_t*)0x7fff001fee75 = t138;
    *(uint8_t*)0x7fff001fee74 = t139;
    *(uint8_t*)0x7fff001fee73 = t140;
    *(uint8_t*)0x7fff001fee72 = t141;
    *(uint8_t*)0x7fff001fee71 = t142;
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
    *(uint8_t*)0x7fff001fee97 = t143;
    *(uint8_t*)0x7fff001fee96 = t144;
    *(uint8_t*)0x7fff001fee95 = t145;
    *(uint8_t*)0x7fff001fee94 = t146;
    *(uint8_t*)0x7fff001fee93 = t147;
    *(uint8_t*)0x7fff001fee92 = t148;
    *(uint8_t*)0x7fff001fee91 = t149;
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
    *(uint8_t*)0x7fff001feecf = t150;
    *(uint8_t*)0x7fff001feece = t151;
    *(uint8_t*)0x7fff001feecd = t152;
    *(uint8_t*)0x7fff001feecc = t153;
    *(uint8_t*)0x7fff001feecb = t154;
    *(uint8_t*)0x7fff001feeca = t155;
    *(uint8_t*)0x7fff001feec9 = t156;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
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
    *(uint8_t*)0x7fff001fef2f = t164;
    *(uint8_t*)0x7fff001fef2e = t165;
    *(uint8_t*)0x7fff001fef2d = t166;
    *(uint8_t*)0x7fff001fef2c = t167;
    *(uint8_t*)0x7fff001fef2b = t168;
    *(uint8_t*)0x7fff001fef2a = t169;
    *(uint8_t*)0x7fff001fef29 = t170;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t171;
    *(uint8_t*)0x7fff001fef3e = t172;
    *(uint8_t*)0x7fff001fef3d = t173;
    *(uint8_t*)0x7fff001fef3c = t174;
    *(uint8_t*)0x7fff001fef3b = t175;
    *(uint8_t*)0x7fff001fef3a = t176;
    *(uint8_t*)0x7fff001fef39 = t177;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t178;
    *(uint8_t*)0x7fff001fef46 = t179;
    *(uint8_t*)0x7fff001fef45 = t180;
    *(uint8_t*)0x7fff001fef44 = t181;
    *(uint8_t*)0x7fff001fef43 = t182;
    *(uint8_t*)0x7fff001fef42 = t183;
    *(uint8_t*)0x7fff001fef41 = t184;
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
    *(uint8_t*)0x7fff001fef67 = t185;
    *(uint8_t*)0x7fff001fef66 = t186;
    *(uint8_t*)0x7fff001fef65 = t187;
    *(uint8_t*)0x7fff001fef64 = t188;
    *(uint8_t*)0x7fff001fef63 = t189;
    *(uint8_t*)0x7fff001fef62 = t190;
    *(uint8_t*)0x7fff001fef61 = t191;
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
    *(uint8_t*)0x7fff001fef97 = t192;
    *(uint8_t*)0x7fff001fef96 = t193;
    *(uint8_t*)0x7fff001fef95 = t194;
    *(uint8_t*)0x7fff001fef94 = t195;
    *(uint8_t*)0x7fff001fef93 = t196;
    *(uint8_t*)0x7fff001fef92 = t197;
    *(uint8_t*)0x7fff001fef91 = t198;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t199;
    *(uint8_t*)0x7fff001fef9e = t200;
    *(uint8_t*)0x7fff001fef9d = t201;
    *(uint8_t*)0x7fff001fef9c = t202;
    *(uint8_t*)0x7fff001fef9b = t203;
    *(uint8_t*)0x7fff001fef9a = t204;
    *(uint8_t*)0x7fff001fef99 = t205;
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
    *(uint8_t*)0x7fff001fefb7 = t206;
    *(uint8_t*)0x7fff001fefb6 = t207;
    *(uint8_t*)0x7fff001fefb5 = t208;
    *(uint8_t*)0x7fff001fefb4 = t209;
    *(uint8_t*)0x7fff001fefb3 = t210;
    *(uint8_t*)0x7fff001fefb2 = t211;
    *(uint8_t*)0x7fff001fefb1 = t212;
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

    // 0x1403b193e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414f5810: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414f5821: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406907df: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406907ee: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x27;
    *(uint8_t*)0x7fff001fed96 = 0x31;
    *(uint8_t*)0x7fff001fed95 = 0x1e;
    *(uint8_t*)0x7fff001fed94 = 0x94;
    *(uint8_t*)0x7fff001fed93 = 0x9e;
    *(uint8_t*)0x7fff001fed92 = 0x6a;
    *(uint8_t*)0x7fff001fed91 = 0x65;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1406907fa: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t213;
    *(uint8_t*)0x7fff001fedbe = t214;
    *(uint8_t*)0x7fff001fedbd = t215;
    *(uint8_t*)0x7fff001fedbc = t216;
    *(uint8_t*)0x7fff001fedbb = t217;
    *(uint8_t*)0x7fff001fedba = t218;
    *(uint8_t*)0x7fff001fedb9 = t219;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x140690818: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb0ffc2cf574ba36b;

    // 0x14069081b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14069082b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb0ffc2cf574ba36c;

    // 0x140690834: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2853;

    // 0x140690852: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t220;
    *(uint8_t*)0x7fff001fed2e = t221;
    *(uint8_t*)0x7fff001fed2d = t222;
    *(uint8_t*)0x7fff001fed2c = t223;
    *(uint8_t*)0x7fff001fed2b = t224;
    *(uint8_t*)0x7fff001fed2a = t225;
    *(uint8_t*)0x7fff001fed29 = t226;
    *(uint64_t*)0x7fff001fed28 = v2818;

    // 0x14069085d: cmp rax, rcx
    *(bytes<0>*)<sym> = t227;

    // 0x140690860: adc edx, 0
    *(bytes<0>*)<sym> = t228;

    // 0x140690882: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6449ea44e633ff83;

    // 0x140690895: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6449ea44e633ff84;

    // 0x140690898: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x4f;
    *(uint8_t*)0x7fff001fedee = 0x1;
    *(uint8_t*)0x7fff001feded = 0x78;
    *(uint8_t*)0x7fff001fedec = 0xb6;
    *(uint8_t*)0x7fff001fedeb = 0x72;
    *(uint8_t*)0x7fff001fedea = 0xfa;
    *(uint8_t*)0x7fff001fede9 = 0x20;
    *(uint64_t*)0x7fff001fede8 = v2820;

    // 0x1406908a2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2996;

    // 0x1406908ca: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t229;
    *(uint8_t*)0x7fff001fed5e = t230;
    *(uint8_t*)0x7fff001fed5d = t231;
    *(uint8_t*)0x7fff001fed5c = t232;
    *(uint8_t*)0x7fff001fed5b = t233;
    *(uint8_t*)0x7fff001fed5a = t234;
    *(uint8_t*)0x7fff001fed59 = t235;
    *(uint64_t*)0x7fff001fed58 = v3046;

    // 0x1406908d6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t236;
    *(uint8_t*)0x7fff001fed76 = t237;
    *(uint8_t*)0x7fff001fed75 = t238;
    *(uint8_t*)0x7fff001fed74 = t239;
    *(uint8_t*)0x7fff001fed73 = t240;
    *(uint8_t*)0x7fff001fed72 = t241;
    *(uint8_t*)0x7fff001fed71 = t242;
    *(uint64_t*)0x7fff001fed70 = v3059;

    // 0x1406908e5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t243;
    *(uint8_t*)0x7fff001fed4e = t244;
    *(uint8_t*)0x7fff001fed4d = t245;
    *(uint8_t*)0x7fff001fed4c = t246;
    *(uint8_t*)0x7fff001fed4b = t247;
    *(uint8_t*)0x7fff001fed4a = t248;
    *(uint8_t*)0x7fff001fed49 = t249;
    *(uint64_t*)0x7fff001fed48 = v3072;

    // 0x1406908f4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3085;

    // 0x140690908: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t250;
    *(uint8_t*)0x7fff001fed3e = t251;
    *(uint8_t*)0x7fff001fed3d = t252;
    *(uint8_t*)0x7fff001fed3c = t253;
    *(uint8_t*)0x7fff001fed3b = t254;
    *(uint8_t*)0x7fff001fed3a = t255;
    *(uint8_t*)0x7fff001fed39 = t256;
    *(uint64_t*)0x7fff001fed38 = v3100;

    // 0x140690917: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3113;

    // 0x140690923: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t257;
    *(uint8_t*)0x7fff001fed36 = t258;
    *(uint8_t*)0x7fff001fed35 = t259;
    *(uint8_t*)0x7fff001fed34 = t260;
    *(uint8_t*)0x7fff001fed33 = t261;
    *(uint8_t*)0x7fff001fed32 = t262;
    *(uint8_t*)0x7fff001fed31 = t263;
    *(uint64_t*)0x7fff001fed30 = v3126;

    // 0x140690932: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t264;
    *(uint8_t*)0x7fff001fed66 = t265;
    *(uint8_t*)0x7fff001fed65 = t266;
    *(uint8_t*)0x7fff001fed64 = t267;
    *(uint8_t*)0x7fff001fed63 = t268;
    *(uint8_t*)0x7fff001fed62 = t269;
    *(uint8_t*)0x7fff001fed61 = t270;
    *(uint64_t*)0x7fff001fed60 = v3139;

    // 0x140690941: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t271;
    *(uint8_t*)0x7fff001fee1e = t272;
    *(uint8_t*)0x7fff001fee1d = t273;
    *(uint8_t*)0x7fff001fee1c = t274;
    *(uint8_t*)0x7fff001fee1b = t275;
    *(uint8_t*)0x7fff001fee1a = t276;
    *(uint8_t*)0x7fff001fee19 = t277;
    *(uint64_t*)0x7fff001fee18 = v3152;

    // 0x14069094d: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t278;
    *(uint8_t*)0x7fff001fed26 = t279;
    *(uint8_t*)0x7fff001fed25 = t280;
    *(uint8_t*)0x7fff001fed24 = t281;
    *(uint8_t*)0x7fff001fed23 = t282;
    *(uint8_t*)0x7fff001fed22 = t283;
    *(uint8_t*)0x7fff001fed21 = t284;
    *(uint64_t*)0x7fff001fed20 = v3165;

    // 0x14069096f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3098;

    // 0x140690a20: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3328;

    // 0x140690a3c: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3443;

    // 0x140690a82: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3523;

    // 0x140690a93: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3545;

    // 0x140690af7: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x140690b51: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3178;

    // 0x140690b7a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x2;
    *(uint8_t*)0x7fff001fed7e = 0xef;
    *(uint8_t*)0x7fff001fed7d = 0xa1;
    *(uint8_t*)0x7fff001fed7c = 0xed;
    *(uint8_t*)0x7fff001fed7b = 0x58;
    *(uint8_t*)0x7fff001fed7a = 0x70;
    *(uint8_t*)0x7fff001fed79 = 0x3a;
    *(uint64_t*)0x7fff001fed78 = v3744;

    // 0x140690bd4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140690c62: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3947;

    // 0x140690c78: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4110;

    // 0x140690c83: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4127;

    // 0x140690d3e: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4341;

    // 0x140690d9f: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4468;

    // 0x140690da7: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v4483;

    // 0x140690e06: cmp rax, r10
    *(bytes<0>*)<sym> = v4500;

    // 0x140690e0d: cmp rsi, r10
    *(bytes<0>*)<sym> = v4543;

    // 0x140690e21: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x46edfb6;

    // 0x140690e2e: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140690e6a: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140690e7f: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x8b65c30;

    // 0x140690ec9: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x45;
    *(uint8_t*)0x7fff001fed8e = 0x8b;
    *(uint8_t*)0x7fff001fed8d = 0x65;
    *(uint8_t*)0x7fff001fed8c = 0xc3;
    *(uint8_t*)0x7fff001fed8b = 0x4;
    *(uint8_t*)0x7fff001fed8a = 0x6e;
    *(uint8_t*)0x7fff001fed89 = 0xdf;
    *(uint64_t*)0x7fff001fed88 = v4916;

    // 0x140690fd8: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t285;
    *(uint8_t*)0x7fff001fed86 = t286;
    *(uint8_t*)0x7fff001fed85 = t287;
    *(uint8_t*)0x7fff001fed84 = t288;
    *(uint8_t*)0x7fff001fed83 = t289;
    *(uint8_t*)0x7fff001fed82 = t290;
    *(uint8_t*)0x7fff001fed81 = t291;
    *(uint64_t*)0x7fff001fed80 = v5268;

    // 0x14069102d: cmp r10, rax
    *(bytes<0>*)<sym> = t292;

    // 0x140691038: and eax, ebx
    *(bytes<0>*)<sym> = t293;

    // 0x14069103d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t294;
    *(uint8_t*)0x7fff001fedf6 = t295;
    *(uint8_t*)0x7fff001fedf5 = t296;
    *(uint8_t*)0x7fff001fedf4 = t297;
    *(uint8_t*)0x7fff001fedf3 = t298;
    *(uint8_t*)0x7fff001fedf2 = t299;
    *(uint8_t*)0x7fff001fedf1 = t300;
    *(uint64_t*)0x7fff001fedf0 = v5385;

    // 0x1406910a9: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0xb8;

    // 0x1406910b5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5530;

    // 0x1406910dc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7799f37e62e0ba0b;

    // 0x140691120: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8b268eb97ad7fb;

    // 0x14069113b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5680;

    // 0x140691176: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v5022;

    // 0x140691191: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5c7d9ae05cbaff74;

    // 0x1406911c3: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5834;

    // 0x1406911d1: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xf8;
    *(uint8_t*)0x7fff001fedc6 = 0x49;
    *(uint8_t*)0x7fff001fedc5 = 0x4d;
    *(uint8_t*)0x7fff001fedc4 = 0x95;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0x53;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v5863;

    // 0x1406911f2: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5911;

    // 0x140691229: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x3e;
    *(uint8_t*)0x7fff001fedd6 = 0xfb;
    *(uint8_t*)0x7fff001fedd5 = 0xce;
    *(uint8_t*)0x7fff001fedd4 = 0x5c;
    *(uint8_t*)0x7fff001fedd3 = 0x9b;
    *(uint8_t*)0x7fff001fedd2 = 0x6;
    *(uint8_t*)0x7fff001fedd1 = 0xd9;
    *(uint64_t*)0x7fff001fedd0 = v5982;

    // 0x140691316: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t301;
    *(uint8_t*)0x7fff001fee1e = t302;
    *(uint8_t*)0x7fff001fee1d = t303;
    *(uint8_t*)0x7fff001fee1c = t304;
    *(uint8_t*)0x7fff001fee1b = t305;
    *(uint8_t*)0x7fff001fee1a = t306;
    *(uint8_t*)0x7fff001fee19 = t307;
    *(uint64_t*)0x7fff001fee18 = v6244;

    // 0x14069132b: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6267;

    // 0x14069134a: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6153;

    // 0x140691380: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x16eafc357be205b4;

    // 0x14069141c: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6434;

    // 0x14069144b: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6495;

    // 0x140691452: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t308;
    *(uint8_t*)0x7fff001fee1e = t309;
    *(uint8_t*)0x7fff001fee1d = t310;
    *(uint8_t*)0x7fff001fee1c = t311;
    *(uint8_t*)0x7fff001fee1b = t312;
    *(uint8_t*)0x7fff001fee1a = t313;
    *(uint8_t*)0x7fff001fee19 = t314;
    *(uint64_t*)0x7fff001fee18 = v6662;

    // 0x1406914b4: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6815;

    // 0x1406914dd: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6885;

    // 0x140691510: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0xb9;

    // 0x140691565: or edx, eax
    *(bytes<0>*)<sym> = t315;

    // 0x140691567: cmp rcx, r11
    *(bytes<0>*)<sym> = v7045;

    // 0x14069156a: adc r9d, eax
    *(bytes<0>*)<sym> = t316;

    // 0x14069157a: cmp rcx, rax
    *(bytes<0>*)<sym> = t317;

    // 0x14069157d: sbb r9d, edx
    *(bytes<0>*)<sym> = t318;

    // 0x1406915b3: or edx, r10d
    *(bytes<0>*)<sym> = t319;

    // 0x1406915b6: cmp rdi, rcx
    *(bytes<0>*)<sym> = v7162;

    // 0x1406915b9: adc r13d, r10d
    *(bytes<0>*)<sym> = t320;

    // 0x1406915bf: cmp rdi, rsi
    *(bytes<0>*)<sym> = t321;

    // 0x1406915c2: sbb r13d, edx
    *(bytes<0>*)<sym> = t322;

    // 0x14069168b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t323;
    *(uint8_t*)0x7fff001fee0e = t324;
    *(uint8_t*)0x7fff001fee0d = t325;
    *(uint8_t*)0x7fff001fee0c = t326;
    *(uint8_t*)0x7fff001fee0b = t327;
    *(uint8_t*)0x7fff001fee0a = t328;
    *(uint8_t*)0x7fff001fee09 = t329;
    *(uint64_t*)0x7fff001fee08 = v7436;

    // 0x140691696: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t323;
    *(uint8_t*)0x7fff001fee46 = t324;
    *(uint8_t*)0x7fff001fee45 = t325;
    *(uint8_t*)0x7fff001fee44 = t326;
    *(uint8_t*)0x7fff001fee43 = t327;
    *(uint8_t*)0x7fff001fee42 = t328;
    *(uint8_t*)0x7fff001fee41 = t329;
    *(uint64_t*)0x7fff001fee40 = v7436;

    // 0x140691699: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
    *(uint64_t*)0x7fff001fee48 = v6909;

    // 0x14069169d: mov qword ptr [rcx + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
    *(uint64_t*)0x7fff001fee70 = v7001;

    // 0x1406916a1: mov qword ptr [rcx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t344;
    *(uint8_t*)0x7fff001fef2e = t345;
    *(uint8_t*)0x7fff001fef2d = t346;
    *(uint8_t*)0x7fff001fef2c = t347;
    *(uint8_t*)0x7fff001fef2b = t348;
    *(uint8_t*)0x7fff001fef2a = t349;
    *(uint8_t*)0x7fff001fef29 = t350;
    *(uint64_t*)0x7fff001fef28 = v7304;

    // 0x1406916a8: mov qword ptr [rcx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t351;
    *(uint8_t*)0x7fff001fef36 = t352;
    *(uint8_t*)0x7fff001fef35 = t353;
    *(uint8_t*)0x7fff001fef34 = t354;
    *(uint8_t*)0x7fff001fef33 = t355;
    *(uint8_t*)0x7fff001fef32 = t356;
    *(uint8_t*)0x7fff001fef31 = t357;
    *(uint64_t*)0x7fff001fef30 = v7389;

    // 0x1406916af: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t358;
    *(uint8_t*)0x7fff001fef3e = t359;
    *(uint8_t*)0x7fff001fef3d = t360;
    *(uint8_t*)0x7fff001fef3c = t361;
    *(uint8_t*)0x7fff001fef3b = t362;
    *(uint8_t*)0x7fff001fef3a = t363;
    *(uint8_t*)0x7fff001fef39 = t364;
    *(uint64_t*)0x7fff001fef38 = v7403;

    // 0x1406916dd: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t365;
    *(uint8_t*)0x7fff001fef46 = t366;
    *(uint8_t*)0x7fff001fef45 = t367;
    *(uint8_t*)0x7fff001fef44 = t368;
    *(uint8_t*)0x7fff001fef43 = t369;
    *(uint8_t*)0x7fff001fef42 = t370;
    *(uint8_t*)0x7fff001fef41 = t371;
    *(uint64_t*)0x7fff001fef40 = v7573;

    // 0x14069176b: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
    *(uint64_t*)0x7fff001fefb0 = v7767;

    // 0x1406917e9: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t379;
    *(uint8_t*)0x7fff001fefde = t380;
    *(uint8_t*)0x7fff001fefdd = t381;
    *(uint8_t*)0x7fff001fefdc = t382;
    *(uint8_t*)0x7fff001fefdb = t383;
    *(uint8_t*)0x7fff001fefda = t384;
    *(uint8_t*)0x7fff001fefd9 = t385;
    *(uint64_t*)0x7fff001fefd8 = v7900;

    // 0x140691802: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x77;
    *(uint8_t*)0x7fff001fefe6 = 0x3f;
    *(uint8_t*)0x7fff001fefe5 = 0x99;
    *(uint8_t*)0x7fff001fefe4 = 0x17;
    *(uint8_t*)0x7fff001fefe3 = 0x1;
    *(uint8_t*)0x7fff001fefe2 = 0x66;
    *(uint8_t*)0x7fff001fefe1 = 0xcc;
    *(uint64_t*)0x7fff001fefe0 = v7929;

    // 0x1403eff46: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xff;
    *(uint64_t*)0x7fff001fee38 = 0x1403eff4b;

    // 0x1403eff53: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x1403eff57;

    // 0x458b65c3046edfb6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t386;
    *(uint8_t*)0x458b65c3046edfb6 = t386;

    // 0x458b65c3046edfb8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t387;
    *(uint8_t*)0x458b65c3046edfb6 = t387;

    // 0x458b65c3046edfba: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t388;
    *(uint8_t*)0x458b65c3046edfb6 = t388;

    // 0x458b65c3046edfbc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t389;
    *(uint8_t*)0x458b65c3046edfb6 = t389;

    // 0x458b65c3046edfbe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t390;
    *(uint8_t*)0x458b65c3046edfb6 = t390;

    // 0x458b65c3046edfc0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t391;
    *(uint8_t*)0x458b65c3046edfb6 = t391;

    // 0x458b65c3046edfc2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t392;
    *(uint8_t*)0x458b65c3046edfb6 = t392;

    // 0x458b65c3046edfc4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t393;
    *(uint8_t*)0x458b65c3046edfb6 = t393;

    // 0x458b65c3046edfc6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t394;
    *(uint8_t*)0x458b65c3046edfb6 = t394;

    // 0x458b65c3046edfc8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t395;
    *(uint8_t*)0x458b65c3046edfb6 = t395;

    // 0x458b65c3046edfca: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t396;
    *(uint8_t*)0x458b65c3046edfb6 = t396;

    // 0x458b65c3046edfcc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t397;
    *(uint8_t*)0x458b65c3046edfb6 = t397;

    // 0x458b65c3046edfce: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t398;
    *(uint8_t*)0x458b65c3046edfb6 = t398;

    // 0x458b65c3046edfd0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t399;
    *(uint8_t*)0x458b65c3046edfb6 = t399;

    // 0x458b65c3046edfd2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t400;
    *(uint8_t*)0x458b65c3046edfb6 = t400;

    // 0x458b65c3046edfd4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t401;
    *(uint8_t*)0x458b65c3046edfb6 = t401;

    // 0x458b65c3046edfd6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t402;
    *(uint8_t*)0x458b65c3046edfb6 = t402;

    // 0x458b65c3046edfd8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t403;
    *(uint8_t*)0x458b65c3046edfb6 = t403;

    // 0x458b65c3046edfda: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t404;
    *(uint8_t*)0x458b65c3046edfb6 = t404;

    // 0x458b65c3046edfdc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t405;
    *(uint8_t*)0x458b65c3046edfb6 = t405;

    // 0x458b65c3046edfde: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t406;
    *(uint8_t*)0x458b65c3046edfb6 = t406;

    // 0x458b65c3046edfe0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t407;
    *(uint8_t*)0x458b65c3046edfb6 = t407;

    // 0x458b65c3046edfe2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t408;
    *(uint8_t*)0x458b65c3046edfb6 = t408;

    // 0x458b65c3046edfe4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t409;
    *(uint8_t*)0x458b65c3046edfb6 = t409;

    // 0x458b65c3046edfe6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t410;
    *(uint8_t*)0x458b65c3046edfb6 = t410;

    // 0x458b65c3046edfe8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t411;
    *(uint8_t*)0x458b65c3046edfb6 = t411;

    // 0x458b65c3046edfea: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t412;
    *(uint8_t*)0x458b65c3046edfb6 = t412;

    // 0x458b65c3046edfec: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t413;
    *(uint8_t*)0x458b65c3046edfb6 = t413;

    // 0x458b65c3046edfee: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t414;
    *(uint8_t*)0x458b65c3046edfb6 = t414;

    // 0x458b65c3046edff0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t415;
    *(uint8_t*)0x458b65c3046edfb6 = t415;

    // 0x458b65c3046edff2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t416;
    *(uint8_t*)0x458b65c3046edfb6 = t416;

    // 0x458b65c3046edff4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t417;
    *(uint8_t*)0x458b65c3046edfb6 = t417;

    // 0x458b65c3046edff6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t418;
    *(uint8_t*)0x458b65c3046edfb6 = t418;

    // 0x458b65c3046edff8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t419;
    *(uint8_t*)0x458b65c3046edfb6 = t419;

    // 0x458b65c3046edffa: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t420;
    *(uint8_t*)0x458b65c3046edfb6 = t420;

    // 0x458b65c3046edffc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t421;
    *(uint8_t*)0x458b65c3046edfb6 = t421;

    // 0x458b65c3046edffe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t422;
    *(uint8_t*)0x458b65c3046edfb6 = t422;

    // 0x458b65c3046ee000: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t423;
    *(uint8_t*)0x458b65c3046edfb6 = t423;

    // 0x458b65c3046ee002: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t424;
    *(uint8_t*)0x458b65c3046edfb6 = t424;

    // 0x458b65c3046ee004: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t425;
    *(uint8_t*)0x458b65c3046edfb6 = t425;

    // 0x458b65c3046ee006: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t426;
    *(uint8_t*)0x458b65c3046edfb6 = t426;

    // 0x458b65c3046ee008: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t427;
    *(uint8_t*)0x458b65c3046edfb6 = t427;

    // 0x458b65c3046ee00a: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t428;
    *(uint8_t*)0x458b65c3046edfb6 = t428;
```
