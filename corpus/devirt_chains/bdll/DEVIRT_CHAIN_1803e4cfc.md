# Devirtualized pseudocode — chain bdll_1803e4cfc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e4cfc` |
| seed | `0xa6fa0d20fc37a703` |
| insns_emulated | `2491` |
| expected_insns | `2430` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180398d28` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2188 |
| raw mem_writes | 2496 |
| stmts after lifting | 4684 |
| constant-only writes before fold | 3217 |
| constant-only writes after fold  | 3217 |
| byte-stores coalesced | 271 |
| stmts killed by DCE | 2326 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff0f0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x0)
    t2 = (v5210 ^ v5229)
    t3 = (v5238 - v5231)
    t4 = -(v5231)
    t5 = (v5231 + v5293)
    t6 = (v5310 - v5293)
    t7 = (v5240 - v5293)
    t8 = -(v5429)
    t9 = -(v5452)
   t10 = (v5419 ^ v5229)
   t11 = (v5400 & v5482)
   t12 = (v5489 - v5452)
   t13 = (v5601 ^ v5229)
   t14 = (v5609 - v5616)
   t15 = -(v5630)
   t16 = (v5482 >> 0x34)
   t17 = (v5669 - v5630)
   t18 = concat(extract<63:8>(v5582), 0x1)
   t19 = (v8172 ^ v8168)
   t20 = (v8174 * v8168)
   t21 = (v8185 >> 0x3c)
   t22 = (v8194 >> 0x20)
   t23 = (v8196 >> (zext<64>(extract<7:0>(v8187)) & 0x3f))
   t24 = (v8203 ^ v8181)
   t25 = (v8219 ^ v8217)
   t26 = (v8221 * v8217)
   t27 = (v8232 >> 0x3c)
   t28 = (v8241 >> 0x20)
   t29 = (v8243 >> (zext<64>(extract<7:0>(v8234)) & 0x3f))
   t30 = (v8210 * v8168)
   t31 = (v8250 ^ v8228)
   t32 = (v8261 * v8217)
   t33 = (v8257 ^ v8268)
   t34 = (v8281 ^ v8279)
   t35 = (v8285 * v8279)
   t36 = (v8296 >> 0x3c)
   t37 = (v8305 >> 0x20)
   t38 = (v8307 >> (zext<64>(extract<7:0>(v8298)) & 0x3f))
   t39 = (v8321 ^ v8272)
   t40 = (v8314 ^ v8292)
   t41 = (v8330 * v8279)
   t42 = (v8337 ^ v8268)
   t43 = (v8348 ^ v8341)
   t44 = concat(extract<63:8>(v8170), 0x0)
   t45 = (v8357 | v8323)
   t46 = concat(0x0, ((v8449 == 1) ? 0x1 : 0x0))
   t47 = (v8466 ^ v8464)
   t48 = (v8468 * v8464)
   t49 = (v8479 >> 0x3c)
   t50 = (v8488 >> 0x20)
   t51 = (v8490 >> (zext<64>(extract<7:0>(v8481)) & 0x3f))
   t52 = (v8497 ^ v8475)
   t53 = (v8515 * v8464)
   t54 = (v8522 ^ v8268)
   t55 = (v8540 ^ v8533)
   t56 = concat(0x0, ((v8547 == 1) ? 0x1 : 0x0))
   t57 = (v8588 ^ v8586)
   t58 = (v8590 * v8586)
   t59 = (v8601 >> 0x3c)
   t60 = (v8610 >> 0x20)
   t61 = (v8612 >> (zext<64>(extract<7:0>(v8603)) & 0x3f))
   t62 = (v8619 ^ v8597)
   t63 = (v8626 * v8586)
   t64 = (v8633 ^ v8268)
   t65 = (v8713 + v8652)
   t66 = (v9326 * v9328)
   t67 = (v9383 ^ v6526)
   t68 = (v9392 - v9385)
   t69 = (v9430 + v9385)
   t70 = (v9442 * v9444)
   t71 = (v9482 - v9484)
   t72 = (v9503 | v8444)
   t73 = concat(extract<63:8>(v9338), ((v9510 == 0) ? 0x1 : 0x0))
   t74 = concat(extract<63:8>(v9338), (((v9510 == 0) ? 0x1 : 0x0) | 0x1))
   t75 = concat(extract<63:8>(v9338), ((((v9510 == 0) ? 0x1 : 0x0) | 0x1) & 0xaf))
   t76 = zext<?>(v9601)
   t77 = (v9604 * v9486)
   t78 = (v9611 + v9484)
   t79 = concat(extract<63:8>(v9434), 0x0)
   t80 = concat(extract<63:8>(v9454), 0x0)
   t81 = zext<?>(v9795)
   t82 = concat(extract<63:8>(v9796), 0x0)
   t83 = zext<?>(v9806)
   t84 = concat(extract<63:8>(v9796), 0x1)
   t85 = concat(extract<63:8>(v9807), 0x0)
   t86 = zext<?>(v10622)
   t87 = zext<?>(v10833)
   t88 = zext<?>(v10894)
   t89 = zext<?>(v10955)
   t90 = zext<?>(v10986)
   t91 = zext<?>(v11107)
   t92 = (v14401 * v14403)
   t93 = (v14467 - v14460)
   t94 = (v14505 + v14460)
   t95 = (v14517 * v14519)
   t96 = concat(extract<63:8>(v14413), 0x1)
   t97 = concat(extract<63:8>(v14413), 0x0)
   t98 = concat(extract<63:8>(v14509), 0x0)
   t99 = concat(extract<63:8>(v14529), 0x0)
  t100 = zext<?>(v14868)
  t101 = concat(extract<63:8>(v14869), 0x0)
  t102 = zext<?>(v14879)
  t103 = concat(extract<63:8>(v14880), 0x0)
  t104 = concat(extract<63:8>(v14509), 0x1c)
  t105 = concat(extract<63:8>(v14509), 0x4)
  t106 = extract<63:56>(v2059)
  t107 = extract<55:48>(v2059)
  t108 = extract<47:40>(v2059)
  t109 = extract<39:32>(v2059)
  t110 = extract<31:24>(v2059)
  t111 = extract<23:16>(v2059)
  t112 = extract<15:8>(v2059)
  t113 = extract<63:56>(v2050)
  t114 = extract<55:48>(v2050)
  t115 = extract<47:40>(v2050)
  t116 = extract<39:32>(v2050)
  t117 = extract<31:24>(v2050)
  t118 = extract<23:16>(v2050)
  t119 = extract<15:8>(v2050)
  t120 = extract<63:56>(v2056)
  t121 = extract<55:48>(v2056)
  t122 = extract<47:40>(v2056)
  t123 = extract<39:32>(v2056)
  t124 = extract<31:24>(v2056)
  t125 = extract<23:16>(v2056)
  t126 = extract<15:8>(v2056)
  t127 = extract<63:56>(v2048)
  t128 = extract<55:48>(v2048)
  t129 = extract<47:40>(v2048)
  t130 = extract<39:32>(v2048)
  t131 = extract<31:24>(v2048)
  t132 = extract<23:16>(v2048)
  t133 = extract<15:8>(v2048)
  t134 = extract<63:56>(v2049)
  t135 = extract<55:48>(v2049)
  t136 = extract<47:40>(v2049)
  t137 = extract<39:32>(v2049)
  t138 = extract<31:24>(v2049)
  t139 = extract<23:16>(v2049)
  t140 = extract<15:8>(v2049)
  t141 = extract<63:56>(v2055)
  t142 = extract<55:48>(v2055)
  t143 = extract<47:40>(v2055)
  t144 = extract<39:32>(v2055)
  t145 = extract<31:24>(v2055)
  t146 = extract<23:16>(v2055)
  t147 = extract<15:8>(v2055)
  t148 = extract<63:56>(v2054)
  t149 = extract<55:48>(v2054)
  t150 = extract<47:40>(v2054)
  t151 = extract<39:32>(v2054)
  t152 = extract<31:24>(v2054)
  t153 = extract<23:16>(v2054)
  t154 = extract<15:8>(v2054)
  t155 = extract<63:56>(v2051)
  t156 = extract<55:48>(v2051)
  t157 = extract<47:40>(v2051)
  t158 = extract<39:32>(v2051)
  t159 = extract<31:24>(v2051)
  t160 = extract<23:16>(v2051)
  t161 = extract<15:8>(v2051)
  t162 = extract<63:56>(v2247)
  t163 = extract<55:48>(v2247)
  t164 = extract<47:40>(v2247)
  t165 = extract<39:32>(v2247)
  t166 = extract<31:24>(v2247)
  t167 = extract<23:16>(v2247)
  t168 = extract<15:8>(v2247)
  t169 = extract<63:56>(v2058)
  t170 = extract<55:48>(v2058)
  t171 = extract<47:40>(v2058)
  t172 = extract<39:32>(v2058)
  t173 = extract<31:24>(v2058)
  t174 = extract<23:16>(v2058)
  t175 = extract<15:8>(v2058)
  t176 = extract<63:56>(v2053)
  t177 = extract<55:48>(v2053)
  t178 = extract<47:40>(v2053)
  t179 = extract<39:32>(v2053)
  t180 = extract<31:24>(v2053)
  t181 = extract<23:16>(v2053)
  t182 = extract<15:8>(v2053)
  t183 = extract<63:56>(v2057)
  t184 = extract<55:48>(v2057)
  t185 = extract<47:40>(v2057)
  t186 = extract<39:32>(v2057)
  t187 = extract<31:24>(v2057)
  t188 = extract<23:16>(v2057)
  t189 = extract<15:8>(v2057)
  t190 = extract<63:56>(v2807)
  t191 = extract<55:48>(v2807)
  t192 = extract<47:40>(v2807)
  t193 = extract<39:32>(v2807)
  t194 = extract<31:24>(v2807)
  t195 = extract<23:16>(v2807)
  t196 = extract<15:8>(v2807)
  t197 = extract<63:56>(v2820)
  t198 = extract<55:48>(v2820)
  t199 = extract<47:40>(v2820)
  t200 = extract<39:32>(v2820)
  t201 = extract<31:24>(v2820)
  t202 = extract<23:16>(v2820)
  t203 = extract<15:8>(v2820)
  t204 = extract<63:56>(v2981)
  t205 = extract<55:48>(v2981)
  t206 = extract<47:40>(v2981)
  t207 = extract<39:32>(v2981)
  t208 = extract<31:24>(v2981)
  t209 = extract<23:16>(v2981)
  t210 = extract<15:8>(v2981)
  t211 = extract<63:56>(v2994)
  t212 = extract<55:48>(v2994)
  t213 = extract<47:40>(v2994)
  t214 = extract<39:32>(v2994)
  t215 = extract<31:24>(v2994)
  t216 = extract<23:16>(v2994)
  t217 = extract<15:8>(v2994)
  t218 = extract<63:56>(v5368)
  t219 = extract<55:48>(v5368)
  t220 = extract<47:40>(v5368)
  t221 = extract<39:32>(v5368)
  t222 = extract<31:24>(v5368)
  t223 = extract<23:16>(v5368)
  t224 = extract<15:8>(v5368)
  t225 = extract<63:56>(v5837)
  t226 = extract<55:48>(v5837)
  t227 = extract<47:40>(v5837)
  t228 = extract<39:32>(v5837)
  t229 = extract<31:24>(v5837)
  t230 = extract<23:16>(v5837)
  t231 = extract<15:8>(v5837)
  t232 = extract<63:56>(v5582)
  t233 = extract<55:48>(v5582)
  t234 = extract<47:40>(v5582)
  t235 = extract<39:32>(v5582)
  t236 = extract<31:24>(v5582)
  t237 = extract<23:16>(v5582)
  t238 = extract<15:8>(v5582)
  t239 = extract<63:56>(v5772)
  t240 = extract<55:48>(v5772)
  t241 = extract<47:40>(v5772)
  t242 = extract<39:32>(v5772)
  t243 = extract<31:24>(v5772)
  t244 = extract<23:16>(v5772)
  t245 = extract<15:8>(v5772)
  t246 = extract<63:56>(v6232)
  t247 = extract<55:48>(v6232)
  t248 = extract<47:40>(v6232)
  t249 = extract<39:32>(v6232)
  t250 = extract<31:24>(v6232)
  t251 = extract<23:16>(v6232)
  t252 = extract<15:8>(v6232)
  t253 = extract<63:56>(v6272)
  t254 = extract<55:48>(v6272)
  t255 = extract<47:40>(v6272)
  t256 = extract<39:32>(v6272)
  t257 = extract<31:24>(v6272)
  t258 = extract<23:16>(v6272)
  t259 = extract<15:8>(v6272)
  t260 = extract<63:56>(v6285)
  t261 = extract<55:48>(v6285)
  t262 = extract<47:40>(v6285)
  t263 = extract<39:32>(v6285)
  t264 = extract<31:24>(v6285)
  t265 = extract<23:16>(v6285)
  t266 = extract<15:8>(v6285)
  t267 = extract<63:56>(v6448)
  t268 = extract<55:48>(v6448)
  t269 = extract<47:40>(v6448)
  t270 = extract<39:32>(v6448)
  t271 = extract<31:24>(v6448)
  t272 = extract<23:16>(v6448)
  t273 = extract<15:8>(v6448)
  t274 = extract<63:56>(v6461)
  t275 = extract<55:48>(v6461)
  t276 = extract<47:40>(v6461)
  t277 = extract<39:32>(v6461)
  t278 = extract<31:24>(v6461)
  t279 = extract<23:16>(v6461)
  t280 = extract<15:8>(v6461)
  t281 = extract<63:56>(v6487)
  t282 = extract<55:48>(v6487)
  t283 = extract<47:40>(v6487)
  t284 = extract<39:32>(v6487)
  t285 = extract<31:24>(v6487)
  t286 = extract<23:16>(v6487)
  t287 = extract<15:8>(v6487)
  t288 = extract<63:56>(v6500)
  t289 = extract<55:48>(v6500)
  t290 = extract<47:40>(v6500)
  t291 = extract<39:32>(v6500)
  t292 = extract<31:24>(v6500)
  t293 = extract<23:16>(v6500)
  t294 = extract<15:8>(v6500)
  t295 = extract<63:56>(v6513)
  t296 = extract<55:48>(v6513)
  t297 = extract<47:40>(v6513)
  t298 = extract<39:32>(v6513)
  t299 = extract<31:24>(v6513)
  t300 = extract<23:16>(v6513)
  t301 = extract<15:8>(v6513)
  t302 = extract<63:56>(v6526)
  t303 = extract<55:48>(v6526)
  t304 = extract<47:40>(v6526)
  t305 = extract<39:32>(v6526)
  t306 = extract<31:24>(v6526)
  t307 = extract<23:16>(v6526)
  t308 = extract<15:8>(v6526)
  t309 = extract<63:56>(v6541)
  t310 = extract<55:48>(v6541)
  t311 = extract<47:40>(v6541)
  t312 = extract<39:32>(v6541)
  t313 = extract<31:24>(v6541)
  t314 = extract<23:16>(v6541)
  t315 = extract<15:8>(v6541)
  t316 = extract<63:56>(v8444)
  t317 = extract<55:48>(v8444)
  t318 = extract<47:40>(v8444)
  t319 = extract<39:32>(v8444)
  t320 = extract<31:24>(v8444)
  t321 = extract<23:16>(v8444)
  t322 = extract<15:8>(v8444)
  t323 = extract<63:56>(v8542)
  t324 = extract<55:48>(v8542)
  t325 = extract<47:40>(v8542)
  t326 = extract<39:32>(v8542)
  t327 = extract<31:24>(v8542)
  t328 = extract<23:16>(v8542)
  t329 = extract<15:8>(v8542)
  t330 = extract<63:56>(v9338)
  t331 = extract<55:48>(v9338)
  t332 = extract<47:40>(v9338)
  t333 = extract<39:32>(v9338)
  t334 = extract<31:24>(v9338)
  t335 = extract<23:16>(v9338)
  t336 = extract<15:8>(v9338)
  t337 = extract<63:56>(v9434)
  t338 = extract<55:48>(v9434)
  t339 = extract<47:40>(v9434)
  t340 = extract<39:32>(v9434)
  t341 = extract<31:24>(v9434)
  t342 = extract<23:16>(v9434)
  t343 = extract<15:8>(v9434)
  t344 = extract<63:56>(v9454)
  t345 = extract<55:48>(v9454)
  t346 = extract<47:40>(v9454)
  t347 = extract<39:32>(v9454)
  t348 = extract<31:24>(v9454)
  t349 = extract<23:16>(v9454)
  t350 = extract<15:8>(v9454)
  t351 = ((((v9510 == 0) ? 0x1 : 0x0) | 0x1) & 0xaf)
  t352 = zext<?>(v9600)
  t353 = extract<63:56>(v9615)
  t354 = extract<55:48>(v9615)
  t355 = extract<47:40>(v9615)
  t356 = extract<39:32>(v9615)
  t357 = extract<31:24>(v9615)
  t358 = extract<23:16>(v9615)
  t359 = extract<15:8>(v9615)
  t360 = extract<31:0>(v9776)
  t361 = extract<31:0>(v9798)
  t362 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t363 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t364 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v9624, v9625, v9626, v9627, v9628, v9629, v9630, v9631)
  t365 = concat(v9574, v9575, v9576, v9577, v9578, v9579, v9580, v9581, v9563, v9564, v9565, v9566, v9567, v9568, v9569, v9570)
  t366 = concat(v9552, v9553, v9554, v9555, v9556, v9557, v9558, v9559, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t367 = concat(v9541, v9542, v9543, v9544, v9545, v9546, v9547, v9548, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t368 = extract<63:56>(v10412)
  t369 = extract<55:48>(v10412)
  t370 = extract<47:40>(v10412)
  t371 = extract<39:32>(v10412)
  t372 = extract<31:24>(v10412)
  t373 = extract<23:16>(v10412)
  t374 = extract<15:8>(v10412)
  t375 = extract<63:56>(v11360)
  t376 = extract<55:48>(v11360)
  t377 = extract<47:40>(v11360)
  t378 = extract<39:32>(v11360)
  t379 = extract<31:24>(v11360)
  t380 = extract<23:16>(v11360)
  t381 = extract<15:8>(v11360)
  t382 = extract<63:56>(v11523)
  t383 = extract<55:48>(v11523)
  t384 = extract<47:40>(v11523)
  t385 = extract<39:32>(v11523)
  t386 = extract<31:24>(v11523)
  t387 = extract<23:16>(v11523)
  t388 = extract<15:8>(v11523)
  t389 = extract<63:56>(v11536)
  t390 = extract<55:48>(v11536)
  t391 = extract<47:40>(v11536)
  t392 = extract<39:32>(v11536)
  t393 = extract<31:24>(v11536)
  t394 = extract<23:16>(v11536)
  t395 = extract<15:8>(v11536)
  t396 = extract<63:56>(v11562)
  t397 = extract<55:48>(v11562)
  t398 = extract<47:40>(v11562)
  t399 = extract<39:32>(v11562)
  t400 = extract<31:24>(v11562)
  t401 = extract<23:16>(v11562)
  t402 = extract<15:8>(v11562)
  t403 = extract<63:56>(v14413)
  t404 = extract<55:48>(v14413)
  t405 = extract<47:40>(v14413)
  t406 = extract<39:32>(v14413)
  t407 = extract<31:24>(v14413)
  t408 = extract<23:16>(v14413)
  t409 = extract<15:8>(v14413)
  t410 = extract<63:56>(v14509)
  t411 = extract<55:48>(v14509)
  t412 = extract<47:40>(v14509)
  t413 = extract<39:32>(v14509)
  t414 = extract<31:24>(v14509)
  t415 = extract<23:16>(v14509)
  t416 = extract<15:8>(v14509)
  t417 = extract<63:56>(v14529)
  t418 = extract<55:48>(v14529)
  t419 = extract<47:40>(v14529)
  t420 = extract<39:32>(v14529)
  t421 = extract<31:24>(v14529)
  t422 = extract<23:16>(v14529)
  t423 = extract<15:8>(v14529)
  t424 = extract<31:0>(v14849)
  t425 = extract<31:0>(v14871)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801cb433: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180214241: mov rbp, rsp
    rbp = v2770;

    // 0x18021424b: mov r13, r12
    r13 = v2673;

    // 0x18021424e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180214256: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18021425f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18021426b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180214273: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1802142a1: mov rdx, r10
    rdx = v2865;

    // 0x1802142a7: mov rdi, rdx
    rdi = v2869;

    // 0x1802142c1: add rsi, r8
    rsi = v2901;

    // 0x1802142e8: add rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1802142f4: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180214303: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x180214312: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180214334: mov rsi, rdx
    rsi = v2869;

    // 0x18021434e: add rdi, r8
    rdi = v3048;

    // 0x18021436d: mov r11, r9
    r11 = v2835;

    // 0x18021437d: seta r14b
    r14 = t1;

    // 0x1802143bd: mov rdi, rdx
    rdi = v2869;

    // 0x1802143d6: imul r9, rdi
    r9 = v3175;

    // 0x18021440e: imul r9, rdi
    r9 = v3244;

    // 0x18021441f: mov r8, qword ptr [rcx + r8]
    r8 = v3007;

    // 0x18021442d: mov rdx, r8
    rdx = v3274;

    // 0x18021443a: mov rcx, r10
    rcx = v2865;

    // 0x18021443d: sub rcx, r8
    rcx = v3296;

    // 0x180214440: imul rcx, rdi
    rcx = v3298;

    // 0x180214444: mov rcx, qword ptr [rcx + r8]
    rcx = v3007;

    // 0x18021445b: or r8, r9
    r8 = v3289;

    // 0x180214461: imul r10, rdi
    r10 = v3360;

    // 0x180214473: mov rdx, r12
    rdx = v3007;

    // 0x180214476: xor rdx, rdi
    rdx = v3383;

    // 0x18021447d: mov rcx, rdx
    rcx = v3394;

    // 0x180214484: mov r9, rdx
    r9 = v3394;

    // 0x18021449b: mov r11, r12
    r11 = v3007;

    // 0x18021449e: xor r11, r10
    r11 = v3430;

    // 0x1802144a5: mov rcx, r11
    rcx = v3441;

    // 0x1802144ac: mov rdx, r11
    rdx = v3441;

    // 0x1802144ce: mov r11, r12
    r11 = v3007;

    // 0x1802144d1: xor r11, r10
    r11 = v3492;

    // 0x1802144d8: mov rcx, r11
    rcx = v3503;

    // 0x1802144df: mov rbx, r11
    rbx = v3503;

    // 0x180214517: mov r11, r12
    r11 = v3007;

    // 0x18021451a: xor r11, r10
    r11 = v3569;

    // 0x180214521: mov rcx, r11
    rcx = v3580;

    // 0x180214528: mov rbx, r11
    rbx = v3580;

    // 0x18021455b: mov r10, r12
    r10 = v3007;

    // 0x18021455e: xor r10, r9
    r10 = v3652;

    // 0x180214565: mov rcx, r10
    rcx = v3663;

    // 0x18021456c: mov r11, r10
    r11 = v3663;

    // 0x1802145a5: mov r10, r12
    r10 = v3007;

    // 0x1802145a8: xor r10, rdi
    r10 = v3740;

    // 0x1802145af: mov rcx, r10
    rcx = v3751;

    // 0x1802145b6: mov rdx, r10
    rdx = v3751;

    // 0x1802145ca: mov rbx, r12
    rbx = v3007;

    // 0x1802145cd: xor rbx, r11
    rbx = v3780;

    // 0x1802145d4: mov rcx, rbx
    rcx = v3791;

    // 0x1802145db: mov r14, rbx
    r14 = v3791;

    // 0x18021460d: mov r11, r12
    r11 = v3007;

    // 0x180214610: xor r11, r10
    r11 = v3858;

    // 0x180214617: mov rcx, r11
    rcx = v3869;

    // 0x18021461e: mov rbx, r11
    rbx = v3869;

    // 0x180214650: sub r13, r15
    r13 = v3936;

    // 0x180214675: mov rdi, r12
    rdi = v3007;

    // 0x180214678: xor rdi, rax
    rdi = v3985;

    // 0x18021467f: mov rcx, rdi
    rcx = v3996;

    // 0x180214686: mov r10, rdi
    r10 = v3996;

    // 0x1802146ac: mov r9, rcx
    r9 = v4060;

    // 0x1802146b9: mov rdi, r12
    rdi = v3007;

    // 0x1802146bc: xor rdi, rax
    rdi = v4064;

    // 0x1802146c3: mov rcx, rdi
    rcx = v4075;

    // 0x1802146ca: mov r10, rdi
    r10 = v4075;

    // 0x1802146da: mov rbx, r9
    rbx = v4106;

    // 0x1802146f2: mov rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x1802146f6: add rax, r15
    rax = v4155;

    // 0x1802146fd: add r15, r13
    r15 = v3954;

    // 0x180214700: mov rdx, r10
    rdx = v4137;

    // 0x180214703: sub rdx, r15
    rdx = v4184;

    // 0x180214710: mov r9, qword ptr [rbp - 0x48]
    r9 = v3310;

    // 0x180214714: mov r10, r9
    r10 = v4196;

    // 0x180214717: xor r10, rdi
    r10 = v4194;

    // 0x18021471e: mov rcx, r10
    rcx = v4207;

    // 0x180214725: mov rax, r10
    rax = v4207;

    // 0x18021474d: mov r10, r9
    r10 = v4196;

    // 0x180214750: xor r10, rdi
    r10 = v4257;

    // 0x180214757: mov rcx, r10
    rcx = v4268;

    // 0x18021475e: mov rdx, r10
    rdx = v4268;

    // 0x18021477c: mov r10, r9
    r10 = v4196;

    // 0x18021477f: xor r10, rdi
    r10 = v4315;

    // 0x180214786: mov rcx, r10
    rcx = v4326;

    // 0x18021478d: mov r11, r10
    r11 = v4326;

    // 0x1802147bb: mov rdi, rdx
    rdi = v4384;

    // 0x1802147be: mov r10, r14
    r10 = v4238;

    // 0x1802147cc: mov r14, qword ptr [rbp - 0x50]
    r14 = v3090;

    // 0x1802147dc: add r15, r10
    r15 = v4395;

    // 0x1802147e9: sub r10, r15
    r10 = v4442;

    // 0x180214807: mov r11, r9
    r11 = v4196;

    // 0x18021480a: xor r11, rdi
    r11 = v4476;

    // 0x180214811: mov rcx, r11
    rcx = v4487;

    // 0x180214818: mov rbx, r11
    rbx = v4487;

    // 0x180214851: mov rdi, rdx
    rdi = v4567;

    // 0x180214862: mov rsi, r9
    rsi = v4196;

    // 0x180214865: xor rsi, rdx
    rsi = v4587;

    // 0x18021486c: mov rcx, rsi
    rcx = v4598;

    // 0x180214873: mov r9, rsi
    r9 = v4598;

    // 0x18021488e: mov rax, r9
    rax = v4638;

    // 0x180214891: sub rax, r15
    rax = v4656;

    // 0x180214894: sub rax, r10
    rax = v4658;

    // 0x1802148ae: mov r11, r12
    r11 = v3007;

    // 0x1802148b1: xor r11, rax
    r11 = v4684;

    // 0x1802148b8: mov rcx, r11
    rcx = v4695;

    // 0x1802148bf: mov rdx, r11
    rdx = v4695;

    // 0x1802148d5: add rcx, r15
    rcx = v4434;

    // 0x1802148e2: sub rdi, rcx
    rdi = v4749;

    // 0x1802148f6: mov rbx, r12
    rbx = v3007;

    // 0x1802148f9: xor rbx, r11
    rbx = v4770;

    // 0x180214900: mov rcx, rbx
    rcx = v4781;

    // 0x180214907: mov rsi, rbx
    rsi = v4781;

    // 0x180214932: mov rax, r12
    rax = v3007;

    // 0x180214935: xor rax, rdx
    rax = v4837;

    // 0x18021493c: mov rcx, rax
    rcx = v4848;

    // 0x180214943: mov rbx, rax
    rbx = v4848;

    // 0x180214987: mov r11, r12
    r11 = v3007;

    // 0x18021498a: xor r11, r14
    r11 = v4941;

    // 0x180214991: mov rcx, r11
    rcx = v4952;

    // 0x180214998: mov rdx, r11
    rdx = v4952;

    // 0x1802149be: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3368;

    // 0x1802149c2: mov rdx, qword ptr [rcx + r8]
    rdx = v3007;

    // 0x1802149d4: mov r8, r12
    r8 = v3007;

    // 0x1802149d7: xor r8, rbx
    r8 = v5029;

    // 0x1802149de: mov rcx, r8
    rcx = v5040;

    // 0x1802149e5: mov r11, r8
    r11 = v5040;

    // 0x1802149ff: mov rax, r11
    rax = v5089;

    // 0x180214a02: sub rax, r15
    rax = v5096;

    // 0x180214a05: sub rax, r10
    rax = v5098;

    // 0x180214a08: sub rax, r9
    rax = v5106;

    // 0x180214a0b: sub rax, rdi
    rax = v5114;

    // 0x180214a1b: mov rax, qword ptr [rbp - 0x20]
    rax = v3954;

    // 0x180214a1f: add rax, qword ptr [rbp - 0x60]
    rax = v4157;

    // 0x180214a23: add rax, qword ptr [rbp - 0x88]
    rax = v5142;

    // 0x180214a2a: add rax, qword ptr [rbp - 0x78]
    rax = v5150;

    // 0x180214a2e: add rax, rdi
    rax = v5158;

    // 0x180214a35: add rax, rcx
    rax = v5166;

    // 0x180214a46: mov r10, qword ptr [rbp - 0x50]
    r10 = v3090;

    // 0x180214a5e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2994;

    // 0x180214a65: xor rcx, rdi
    rcx = t2;

    // 0x180214a68: mov rax, qword ptr [rbp - 0x28]
    rax = v2807;

    // 0x180214a6c: sub rax, rcx
    rax = t3;

    // 0x180214a84: mov r14, qword ptr [rbp - 0x80]
    r14 = v4567;

    // 0x180214a88: or r8, r14
    r8 = v5277;

    // 0x180214a8b: imul r8, rax
    r8 = v5240;

    // 0x180214a8f: mov r9, r12
    r9 = v3007;

    // 0x180214a96: sub r9, rcx
    r9 = t4;

    // 0x180214a99: add rcx, r8
    rcx = t5;

    // 0x180214a9c: sub r9, r8
    r9 = t6;

    // 0x180214a9f: sub rax, r8
    rax = t7;

    // 0x180214aa2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4915;

    // 0x180214aaa: add rcx, r9
    rcx = v5318;

    // 0x180214aad: sub rax, r9
    rax = v5334;

    // 0x180214ab4: add rax, rcx
    rax = v5348;

    // 0x180214ac5: mov rax, r10
    rax = v5199;

    // 0x180214af5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2820;

    // 0x180214afc: sub rbx, r8
    rbx = t8;

    // 0x180214aff: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4106;

    // 0x180214b03: or rcx, qword ptr [rbp - 0x30]
    rcx = v2943;

    // 0x180214b0b: add r8, rbx
    r8 = v5429;

    // 0x180214b0e: sub rdx, r8
    rdx = t9;

    // 0x180214b11: mov r12, qword ptr [rbp - 0x40]
    r12 = v4421;

    // 0x180214b19: add rbx, rdx
    rbx = v5470;

    // 0x180214b1c: xor r9, rdi
    r9 = t10;

    // 0x180214b1f: and r10, r9
    r10 = t11;

    // 0x180214b22: sub r10, r8
    r10 = t12;

    // 0x180214b25: sub r10, rdx
    r10 = v5496;

    // 0x180214b28: add rdx, r8
    rdx = v5452;

    // 0x180214b2e: mov r8, r14
    r8 = v5284;

    // 0x180214b35: sub r10, r8
    r10 = v5504;

    // 0x180214b38: sub rbx, r8
    rbx = v5520;

    // 0x180214b3b: add rdx, r8
    rdx = v5512;

    // 0x180214b42: sub rbx, r10
    rbx = v5542;

    // 0x180214b45: add rdx, r10
    rdx = v5550;

    // 0x180214b4c: add rdx, rbx
    rdx = v5570;

    // 0x180214b69: xor r10, rdi
    r10 = t13;

    // 0x180214b6c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2981;

    // 0x180214b73: sub r10, r8
    r10 = t14;

    // 0x180214b7a: add r8, r10
    r8 = v5616;

    // 0x180214b7d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3310;

    // 0x180214b81: sub rsi, r8
    rsi = t15;

    // 0x180214b8e: shr r9, cl
    r9 = t16;

    // 0x180214b91: add r10, rsi
    r10 = v5648;

    // 0x180214b94: sub r9, r8
    r9 = t17;

    // 0x180214b97: sub r9, rsi
    r9 = v5684;

    // 0x180214b9a: add rsi, r8
    rsi = v5630;

    // 0x180214ba0: mov rcx, r14
    rcx = v5284;

    // 0x180214ba7: sub r9, rcx
    r9 = v5692;

    // 0x180214baa: sub r10, rcx
    r10 = v5708;

    // 0x180214bad: add rsi, rcx
    rsi = v5700;

    // 0x180214bb0: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4915;

    // 0x180214bb8: sub r10, r9
    r10 = v5730;

    // 0x180214bbb: add rsi, r9
    rsi = v5738;

    // 0x180214bc2: add rsi, r10
    rsi = v5760;

    // 0x180214bc5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3007;

    // 0x180214bd9: mov r9, r13
    r9 = v5071;

    // 0x180214bdc: or r9, rbx
    r9 = v5746;

    // 0x180214bdf: mov rax, qword ptr [rbp - 0x90]
    rax = v4543;

    // 0x180214bf7: mov rax, qword ptr [rbp - 0x20]
    rax = v5178;

    // 0x180214c03: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2792;

    // 0x180214c0e: mov rax, qword ptr [rbp - 0x28]
    rax = v5368;

    // 0x180214c24: setne dl
    rdx = t18;

    // 0x180214c27: or dl, byte ptr [rbp - 1]
    rdx = t18;

    // 0x180214c2a: mov rax, qword ptr [rbp - 0x10]
    rax = v5264;

    // 0x180214c33: or rdx, r9
    rdx = v5890;

    // 0x180214c36: imul rdx, r8
    rdx = v5792;

    // 0x180214c50: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2794;

    // 0x180214c5e: mov r9, qword ptr [rbp - 0x58]
    r9 = v4106;

    // 0x180214c66: sub rsi, rax
    rsi = v5924;

    // 0x180214c84: sub rsi, rdx
    rsi = v5974;

    // 0x180214c87: mov r8, rsi
    r8 = v5986;

    // 0x180214c97: add rdx, rax
    rdx = v5944;

    // 0x180214ca4: add rax, rdx
    rax = v6014;

    // 0x180214cab: add rax, rsi
    rax = v6016;

    // 0x180214cdb: add rdi, r11
    rdi = v5818;

    // 0x180214ce2: sub r11, rdi
    r11 = v6070;

    // 0x180214cef: add rax, r11
    rax = v6094;

    // 0x180214cf7: sub r11, rax
    r11 = v6086;

    // 0x180214d04: lea rsi, [r11 + rdx]
    rsi = v6116;

    // 0x180214d0c: sub r11, rsi
    r11 = v6108;

    // 0x180214d19: add r8, r11
    r8 = v6132;

    // 0x180214d20: sub r11, r8
    r11 = v6124;

    // 0x180214d23: add r11, rdx
    r11 = v6116;

    // 0x180214d2a: add rdi, qword ptr [rbp - 0xd0]
    rdi = v2962;

    // 0x180214d31: add rdi, rax
    rdi = v6166;

    // 0x180214d34: add rdi, rsi
    rdi = v6174;

    // 0x180214d37: add rdi, r8
    rdi = v6182;

    // 0x180214d3a: add rdi, r11
    rdi = v6190;

    // 0x180214d54: pop rbp
    rbp = v2057;

    // 0x1813810a4: mov rbp, rsp
    rbp = v6237;

    // 0x1813810ae: mov rax, qword ptr [r12]
    rax = v5822;

    // 0x1813810b6: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1813810bf: mov rax, qword ptr [r12 + 0x38]
    rax = v5837;

    // 0x1813810cb: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1813810d3: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v6049;

    // 0x1813810fa: mov r10, rdx
    r10 = v6328;

    // 0x18138111e: mov rdx, rax
    rdx = v6362;

    // 0x181381121: mov r11, rax
    r11 = v6362;

    // 0x181381127: mov r8, rdx
    r8 = v6368;

    // 0x181381141: add rdi, r9
    rdi = v6400;

    // 0x18138115e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18138116a: mov rax, qword ptr [r12 + 0x78]
    rax = v5582;

    // 0x181381176: mov rax, qword ptr [r12 + 0x80]
    rax = v5772;

    // 0x181381194: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1813811a3: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1813811b2: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1813811c1: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1813811cd: mov r13, qword ptr [r12 + 0x170]
    r13 = v5903;

    // 0x1813811d5: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1813811f0: mov rax, qword ptr [r12 + 0x198]
    rax = v6028;

    // 0x18138121a: mov r8, rdx
    r8 = v6368;

    // 0x181381234: add rdi, r9
    rdi = v6626;

    // 0x181381259: mov r8, rdx
    r8 = v6368;

    // 0x181381273: add rdi, r9
    rdi = v6690;

    // 0x181381298: mov r8, rdx
    r8 = v6368;

    // 0x1813812b2: add rdi, r9
    rdi = v6754;

    // 0x1813812d7: mov r8, rdx
    r8 = v6368;

    // 0x1813812f1: add rdi, r9
    rdi = v6818;

    // 0x181381316: mov r8, rdx
    r8 = v6368;

    // 0x181381330: add rdi, r9
    rdi = v6882;

    // 0x181381355: mov r8, rdx
    r8 = v6368;

    // 0x18138136f: add rdi, r9
    rdi = v6946;

    // 0x181381394: mov r8, rdx
    r8 = v6368;

    // 0x1813813ae: add rdi, r9
    rdi = v7010;

    // 0x1813813c3: mov r9, rax
    r9 = v7043;

    // 0x1813813e1: mov r8, rcx
    r8 = v6298;

    // 0x1813813f7: mov r11, rdi
    r11 = v7080;

    // 0x18138141f: mov rdx, r9
    rdx = v7045;

    // 0x18138145e: imul r9, rdi
    r9 = v7109;

    // 0x181381492: mov r11, rax
    r11 = v7049;

    // 0x181381495: xor r11, r10
    r11 = v7251;

    // 0x18138149c: mov rcx, r11
    rcx = v7262;

    // 0x1813814a3: mov r9, r11
    r9 = v7262;

    // 0x1813814aa: shr r9, cl
    r9 = v7277;

    // 0x1813814b5: add r8, rdi
    r8 = v7243;

    // 0x1813814cd: mov r10, rax
    r10 = v7049;

    // 0x1813814d0: xor r10, rdi
    r10 = v7336;

    // 0x1813814d7: mov rcx, r10
    rcx = v7347;

    // 0x1813814de: mov r11, r10
    r11 = v7347;

    // 0x1813814fc: mov r14, rax
    r14 = v7049;

    // 0x1813814ff: xor r14, rbx
    r14 = v7394;

    // 0x181381506: mov rcx, r14
    rcx = v7405;

    // 0x18138150d: mov rdi, r14
    rdi = v7405;

    // 0x181381538: mov rbx, rax
    rbx = v7049;

    // 0x181381542: xor rbx, r11
    rbx = v7462;

    // 0x181381549: mov rcx, rbx
    rcx = v7484;

    // 0x181381550: mov r14, rbx
    r14 = v7484;

    // 0x181381599: mov rdx, r13
    rdx = v6539;

    // 0x1813815b0: mov r14, rax
    r14 = v7049;

    // 0x1813815b3: xor r14, rbx
    r14 = v7604;

    // 0x1813815ba: mov rcx, r14
    rcx = v7615;

    // 0x1813815c1: mov r13, r14
    r13 = v7615;

    // 0x1813815f1: mov r13, rdx
    r13 = v7586;

    // 0x1813815f4: xor r13, r9
    r13 = v7681;

    // 0x1813815fb: mov rcx, r13
    rcx = v7692;

    // 0x181381602: mov r14, r13
    r14 = v7692;

    // 0x181381624: mov r11, rdx
    r11 = v7586;

    // 0x181381627: xor r11, r9
    r11 = v7743;

    // 0x18138162e: mov rcx, r11
    rcx = v7754;

    // 0x181381635: mov r10, r11
    r10 = v7754;

    // 0x181381653: mov r11, rdx
    r11 = v7586;

    // 0x181381656: xor r11, r9
    r11 = v7801;

    // 0x18138165d: mov rcx, r11
    rcx = v7812;

    // 0x181381664: mov r13, r11
    r13 = v7812;

    // 0x1813816a9: mov r12, rax
    r12 = v7886;

    // 0x1813816ac: sub r12, rbx
    r12 = v7899;

    // 0x1813816da: mov rax, rdx
    rax = v7586;

    // 0x1813816dd: xor rax, r11
    rax = v7943;

    // 0x1813816e4: mov rcx, rax
    rcx = v7965;

    // 0x1813816eb: mov r13, rax
    r13 = v7965;

    // 0x1813816fc: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7117;

    // 0x181381730: mov r14, rcx
    r14 = v8045;

    // 0x181381741: xor rdx, rax
    rdx = v8065;

    // 0x181381748: mov rcx, rdx
    rcx = v8074;

    // 0x18138174f: mov rsi, rdx
    rsi = v8074;

    // 0x181381763: mov rax, qword ptr [rbp - 0x60]
    rax = v6259;

    // 0x181381767: add rax, rbx
    rax = v8121;

    // 0x18138176e: add rbx, r12
    rbx = v7930;

    // 0x181381771: sub rsi, rbx
    rsi = v8114;

    // 0x18138178b: mov r11, qword ptr [rbp - 0x38]
    r11 = v6526;

    // 0x18138178f: mov rax, r11
    rax = v8170;

    // 0x181381792: xor rax, rsi
    rax = t19;

    // 0x181381795: imul rax, rsi
    rax = t20;

    // 0x181381799: mov rcx, rax
    rcx = v8181;

    // 0x18138179c: shr rcx, 0x3c
    rcx = t21;

    // 0x1813817a0: mov rdx, rax
    rdx = v8181;

    // 0x1813817a3: shr rdx, 0x20
    rdx = t22;

    // 0x1813817a7: shr rdx, cl
    rdx = t23;

    // 0x1813817aa: xor rdx, rax
    rdx = t24;

    // 0x1813817b7: mov r10, r11
    r10 = v8170;

    // 0x1813817ba: xor r10, r9
    r10 = t25;

    // 0x1813817bd: imul r10, r9
    r10 = t26;

    // 0x1813817c1: mov rcx, r10
    rcx = v8228;

    // 0x1813817c4: shr rcx, 0x3c
    rcx = t27;

    // 0x1813817c8: mov rax, r10
    rax = v8228;

    // 0x1813817cb: shr rax, 0x20
    rax = t28;

    // 0x1813817cf: shr rax, cl
    rax = t29;

    // 0x1813817d2: imul rdx, rsi
    rdx = t30;

    // 0x1813817d6: xor rax, r10
    rax = t31;

    // 0x1813817d9: imul rax, r9
    rax = t32;

    // 0x1813817dd: xor rdx, rax
    rdx = t33;

    // 0x1813817ea: mov r9, r11
    r9 = v8170;

    // 0x1813817ed: mov r13, r11
    r13 = v8170;

    // 0x1813817f0: xor r9, rsi
    r9 = t34;

    // 0x1813817f3: imul r9, rsi
    r9 = t35;

    // 0x1813817f7: mov rcx, r9
    rcx = v8292;

    // 0x1813817fa: shr rcx, 0x3c
    rcx = t36;

    // 0x1813817fe: mov r10, r9
    r10 = v8292;

    // 0x181381801: shr r10, 0x20
    r10 = t37;

    // 0x181381805: shr r10, cl
    r10 = t38;

    // 0x181381812: xor rcx, rdx
    rcx = t39;

    // 0x181381815: xor r10, r9
    r10 = t40;

    // 0x181381818: imul r10, rsi
    r10 = t41;

    // 0x18138181c: xor r10, rax
    r10 = t42;

    // 0x181381829: xor rdx, r10
    rdx = t43;

    // 0x18138182c: mov rsi, rdx
    rsi = v8350;

    // 0x181381847: mov r11b, byte ptr [rbp - 0x10]
    r11 = t44;

    // 0x18138184e: add rbx, rdi
    rbx = v8359;

    // 0x18138185b: sub r14, rbx
    r14 = v8417;

    // 0x18138186c: or rsi, rcx
    rsi = t45;

    // 0x181381876: sete dl
    rdx = t46;

    // 0x181381883: mov r9, r13
    r9 = v8283;

    // 0x181381886: xor r9, rsi
    r9 = t47;

    // 0x181381889: imul r9, rsi
    r9 = t48;

    // 0x18138188d: mov rcx, r9
    rcx = v8475;

    // 0x181381890: shr rcx, 0x3c
    rcx = t49;

    // 0x181381894: mov r10, r9
    r10 = v8475;

    // 0x181381897: shr r10, 0x20
    r10 = t50;

    // 0x18138189b: shr r10, cl
    r10 = t51;

    // 0x1813818a8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7306;

    // 0x1813818b0: xor r10, r9
    r10 = t52;

    // 0x1813818b3: imul r10, rsi
    r10 = t53;

    // 0x1813818ba: xor r10, rax
    r10 = t54;

    // 0x1813818c7: xor rcx, r10
    rcx = t55;

    // 0x1813818d3: sete sil
    rsi = t56;

    // 0x1813818dc: mov r10, rsi
    r10 = v8566;

    // 0x1813818ed: mov rsi, r13
    rsi = v8283;

    // 0x1813818f0: xor rsi, rdx
    rsi = t57;

    // 0x1813818f3: imul rsi, rdx
    rsi = t58;

    // 0x1813818f7: mov rcx, rsi
    rcx = v8597;

    // 0x1813818fa: shr rcx, 0x3c
    rcx = t59;

    // 0x1813818fe: mov rdi, rsi
    rdi = v8597;

    // 0x181381901: shr rdi, 0x20
    rdi = t60;

    // 0x181381905: shr rdi, cl
    rdi = t61;

    // 0x181381908: xor rdi, rsi
    rdi = t62;

    // 0x18138190b: imul rdi, rdx
    rdi = t63;

    // 0x18138190f: xor rdi, rax
    rdi = t64;

    // 0x181381912: sub rdi, rbx
    rdi = v8637;

    // 0x181381915: sub rdi, r14
    rdi = v8644;

    // 0x181381934: mov r8, rax
    r8 = v8669;

    // 0x181381937: xor r8, rdx
    r8 = v8673;

    // 0x18138193e: mov rcx, r8
    rcx = v8684;

    // 0x181381945: mov rsi, r8
    rsi = v8684;

    // 0x181381959: add r9, rdi
    r9 = t65;

    // 0x181381968: add rcx, rbx
    rcx = v8409;

    // 0x181381975: sub r11, rcx
    r11 = v8748;

    // 0x181381989: mov r8, rax
    r8 = v8669;

    // 0x18138198c: xor r8, rdx
    r8 = v8769;

    // 0x181381993: mov rcx, r8
    rcx = v8780;

    // 0x18138199a: mov r10, r8
    r10 = v8780;

    // 0x1813819ab: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7132;

    // 0x1813819bb: mov r15, rcx
    r15 = v8831;

    // 0x1813819e2: mov r10, rax
    r10 = v8669;

    // 0x1813819e5: xor r10, rdx
    r10 = v8872;

    // 0x1813819ec: mov rcx, r10
    rcx = v8883;

    // 0x1813819f3: mov r13, r10
    r13 = v8883;

    // 0x181381a24: mov rdx, rax
    rdx = v8669;

    // 0x181381a27: xor rdx, r10
    rdx = v8949;

    // 0x181381a2e: mov rcx, rdx
    rcx = v8960;

    // 0x181381a35: mov r13, rdx
    r13 = v8960;

    // 0x181381a63: mov rdi, rcx
    rdi = v9028;

    // 0x181381a70: xor rax, rdx
    rax = v9037;

    // 0x181381a77: mov rcx, rax
    rcx = v9046;

    // 0x181381a7e: mov r8, rax
    r8 = v9046;

    // 0x181381a85: shr r8, cl
    r8 = v9061;

    // 0x181381a92: mov rax, r8
    rax = v9086;

    // 0x181381a95: sub rax, rbx
    rax = v9093;

    // 0x181381a98: sub rax, r14
    rax = v9095;

    // 0x181381a9b: sub rax, r9
    rax = v9103;

    // 0x181381a9e: sub rax, r11
    rax = v9111;

    // 0x181381aae: add r12, qword ptr [rbp - 0x28]
    r12 = v8123;

    // 0x181381ab2: add r12, qword ptr [rbp - 0x80]
    r12 = v9137;

    // 0x181381ab6: add r12, qword ptr [rbp - 0x68]
    r12 = v9145;

    // 0x181381aba: add r12, r11
    r12 = v9153;

    // 0x181381ace: add r12, rdx
    r12 = v9175;

    // 0x181381ad5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8566;

    // 0x181381ad9: or rdx, qword ptr [rbp - 0x88]
    rdx = v8427;

    // 0x181381ae0: mov r9, qword ptr [rbp - 0x40]
    r9 = v6272;

    // 0x181381ae4: mov rax, qword ptr [rbp - 0xb8]
    rax = v6836;

    // 0x181381aeb: sub r9, rax
    r9 = v9211;

    // 0x181381aee: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7917;

    // 0x181381af2: or rsi, r15
    rsi = v8837;

    // 0x181381af5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8045;

    // 0x181381af9: or rsi, rcx
    rsi = v9232;

    // 0x181381afc: or rsi, rdx
    rsi = v9204;

    // 0x181381aff: mov rbx, rdx
    rbx = v9204;

    // 0x181381b06: or rsi, rdi
    rsi = v9035;

    // 0x181381b0d: add r9, rax
    r9 = v9213;

    // 0x181381b14: mov r10, rdi
    r10 = v9035;

    // 0x181381b17: mov r14, rdi
    r14 = v9035;

    // 0x181381b1e: or r10, r15
    r10 = v8837;

    // 0x181381b21: mov r12, r15
    r12 = v8837;

    // 0x181381b32: mov rax, qword ptr [rbp - 0xf8]
    rax = v6285;

    // 0x181381b39: imul rdx, rax
    rdx = t66;

    // 0x181381b41: add rdx, rax
    rdx = v9328;

    // 0x181381b6a: or r9, qword ptr [rbp - 0xa8]
    r9 = v6328;

    // 0x181381b71: mov r11, r15
    r11 = v9357;

    // 0x181381b74: xor r11, qword ptr [rbp - 0x38]
    r11 = t67;

    // 0x181381b78: mov rax, qword ptr [rbp - 0xd0]
    rax = v6448;

    // 0x181381b7f: sub rax, r11
    rax = t68;

    // 0x181381b82: or r9, r12
    r9 = v9376;

    // 0x181381b85: or r9, rcx
    r9 = v9402;

    // 0x181381b88: or r9, rbx
    r9 = v9409;

    // 0x181381b8b: or r9, r14
    r9 = v9416;

    // 0x181381b8e: imul r9, rax
    r9 = v9394;

    // 0x181381b92: add r9, r11
    r9 = t69;

    // 0x181381b9f: mov rax, qword ptr [rbp - 0xd8]
    rax = v6461;

    // 0x181381ba6: imul r11, rax
    r11 = t70;

    // 0x181381bae: add r11, rax
    r11 = v9444;

    // 0x181381bbb: mov rax, qword ptr [rbp - 0xf0]
    rax = v6474;

    // 0x181381bca: add rbx, rax
    rbx = v9464;

    // 0x181381bcd: mov r13, qword ptr [rbp - 0x100]
    r13 = v6487;

    // 0x181381bd4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6567;

    // 0x181381bdb: sub r13, rcx
    r13 = t71;

    // 0x181381be4: mov r14, qword ptr [rbp - 0x30]
    r14 = v8542;

    // 0x181381be8: or r14, qword ptr [rbp - 0x90]
    r14 = t72;

    // 0x181381bef: mov r12, qword ptr [rbp - 0x98]
    r12 = v5824;

    // 0x181381bf6: mov r14, qword ptr [rbp - 0x20]
    r14 = v9183;

    // 0x181381bfe: mov r14, qword ptr [rbp - 0x40]
    r14 = v9272;

    // 0x181381c21: setne dl
    rdx = t73;

    // 0x181381c24: or dl, al
    rdx = t74;

    // 0x181381c26: and dl, dil
    rdx = t75;

    // 0x181381c29: movzx edx, dl
    rdx = t76;

    // 0x181381c2c: or rdx, r10
    rdx = v9602;

    // 0x181381c2f: imul rdx, r13
    rdx = t77;

    // 0x181381c33: add rdx, rcx
    rdx = t78;

    // 0x181381c3e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6500;

    // 0x181381c45: mov rax, qword ptr [rbp - 0xc0]
    rax = v6964;

    // 0x181381c4c: sub rdx, rax
    rdx = v9634;

    // 0x181381c53: add rdx, rax
    rdx = v9636;

    // 0x181381c5e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6513;

    // 0x181381c65: mov rax, qword ptr [rbp - 0xe0]
    rax = v6708;

    // 0x181381c6c: sub rdx, rax
    rdx = v9669;

    // 0x181381c73: add rdx, rax
    rdx = v9671;

    // 0x181381c7e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6526;

    // 0x181381c82: mov rax, qword ptr [rbp - 0xc8]
    rax = v6900;

    // 0x181381c89: sub rdx, rax
    rdx = v9704;

    // 0x181381c90: add rdx, rax
    rdx = v9706;

    // 0x181381c9b: mov r13, qword ptr [rbp - 0x108]
    r13 = v6644;

    // 0x181381cb6: sete r9b
    r9 = t79;

    // 0x181381cc1: seta r11b
    r11 = t80;

    // 0x181381cc5: mov edx, r9d
    rdx = t81;

    // 0x181381cc8: sub dl, r11b
    rdx = t82;

    // 0x181381ccb: mov r14d, edx
    r14 = t83;

    // 0x181381cce: shl dl, 3
    rdx = t82;

    // 0x181381cd1: or dl, dil
    rdx = t84;

    // 0x181381cd4: and r14b, 7
    r14 = t85;

    // 0x181381cdc: add r9b, r13b
    r9 = t79;

    // 0x181381cdf: and r9b, 7
    r9 = t79;

    // 0x181381cf0: mov r9, r13
    r9 = v9830;

    // 0x181381d0d: and dl, 0x3f
    rdx = t84;

    // 0x181381d10: or dl, bl
    rdx = t84;

    // 0x181381d12: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7586;

    // 0x181381d19: mov rdi, rcx
    rdi = v9941;

    // 0x181381d26: or rdx, rdi
    rdx = v9952;

    // 0x181381d2c: mov rax, qword ptr [rbp - 0x50]
    rax = v7917;

    // 0x181381d34: add r15, rdx
    r15 = v9954;

    // 0x181381d41: mov rdi, rcx
    rdi = v9941;

    // 0x181381d48: mov r11, qword ptr [rbp - 0x10]
    r11 = v9204;

    // 0x181381d4c: mov r9, r11
    r9 = v9991;

    // 0x181381d4f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8045;

    // 0x181381d53: or r9, rbx
    r9 = v9995;

    // 0x181381d60: add r15, rdi
    r15 = v9975;

    // 0x181381d63: sub rdx, rdi
    rdx = v10016;

    // 0x181381d6a: add rdx, r15
    rdx = v10024;

    // 0x181381d75: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6541;

    // 0x181381d7c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v6772;

    // 0x181381d83: sub rdx, rdi
    rdx = v10063;

    // 0x181381d8a: add rdx, rdi
    rdx = v10065;

    // 0x181381d95: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6554;

    // 0x181381dab: add rcx, rdx
    rcx = v10098;

    // 0x181381dc0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7049;

    // 0x181381dc7: sub rdx, rsi
    rdx = v10129;

    // 0x181381dce: add rdx, rsi
    rdx = v10131;

    // 0x181381de7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6259;

    // 0x181381e00: sub rdi, rsi
    rdi = v10175;

    // 0x181381e03: mov r9, rdi
    r9 = v10197;

    // 0x181381e1b: add rsi, rdx
    rsi = v10166;

    // 0x181381e2b: add rdx, rdi
    rdx = v10239;

    // 0x181381e40: mov rdi, qword ptr [rbp - 0x130]
    rdi = v6435;

    // 0x181381e56: mov rcx, rbx
    rcx = v9995;

    // 0x181381e59: or rcx, rax
    rcx = v9969;

    // 0x181381e82: add rsi, rcx
    rsi = v10318;

    // 0x181381e89: sub rcx, rsi
    rcx = v10314;

    // 0x181381e96: add rcx, rax
    rcx = v10340;

    // 0x181381ea4: add rdx, rdi
    rdx = v10268;

    // 0x181381ea7: add rdx, rsi
    rdx = v10362;

    // 0x181381eaa: add rdx, rcx
    rdx = v10370;

    // 0x181381ec5: pop rbp
    rbp = v6232;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10247;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10278;

    // 0x180390c4e: mov rsp, r12
    rsp = v9512;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t86;
    zmm0 = t87;
    zmm0 = t88;
    zmm0 = t89;
    zmm0 = t90;
    zmm0 = t91;

    // 0x180390c85: mov r12, rsp
    r12 = v11220;

    // 0x1813810a4: mov rbp, rsp
    rbp = v11312;

    // 0x1813810ae: mov rax, qword ptr [r12]
    rax = v11252;

    // 0x1813810bf: mov rax, qword ptr [r12 + 0x38]
    rax = v9338;

    // 0x1813810d3: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v11273;

    // 0x1813810fa: mov r10, rdx
    r10 = v11403;

    // 0x18138111e: mov rdx, rax
    rdx = v11437;

    // 0x181381121: mov r11, rax
    r11 = v11437;

    // 0x181381127: mov r8, rdx
    r8 = v11443;

    // 0x18138113a: imul r9, rsi
    r9 = v11463;

    // 0x18138116a: mov rax, qword ptr [r12 + 0x78]
    rax = v9434;

    // 0x181381176: mov rax, qword ptr [r12 + 0x80]
    rax = v9454;

    // 0x181381194: mov rax, qword ptr [r12 + 0xa0]
    rax = v9615;

    // 0x18138121a: mov r8, rdx
    r8 = v11443;

    // 0x18138122d: imul r9, rsi
    r9 = v11689;

    // 0x181381259: mov r8, rdx
    r8 = v11443;

    // 0x18138126c: imul r9, rsi
    r9 = v11753;

    // 0x181381280: mov rax, qword ptr [r8 + rdi]
    rax = v11502;

    // 0x181381298: mov r8, rdx
    r8 = v11443;

    // 0x1813812ab: imul r9, rsi
    r9 = v11817;

    // 0x1813812bf: mov rax, qword ptr [r8 + rdi]
    rax = v11502;

    // 0x1813812d7: mov r8, rdx
    r8 = v11443;

    // 0x1813812ea: imul r9, rsi
    r9 = v11881;

    // 0x1813812fe: mov rax, qword ptr [r8 + rdi]
    rax = v11502;

    // 0x181381316: mov r8, rdx
    r8 = v11443;

    // 0x181381329: imul r9, rsi
    r9 = v11945;

    // 0x18138133d: mov rax, qword ptr [r8 + rdi]
    rax = v11502;

    // 0x181381355: mov r8, rdx
    r8 = v11443;

    // 0x181381368: imul r9, rsi
    r9 = v12009;

    // 0x18138137c: mov rax, qword ptr [r8 + rdi]
    rax = v11502;

    // 0x181381394: mov r8, rdx
    r8 = v11443;

    // 0x1813813a7: imul r9, rsi
    r9 = v12073;

    // 0x1813813c3: mov r9, rax
    r9 = v12118;

    // 0x1813813d0: mov rax, qword ptr [r8 + rdi]
    rax = v11502;

    // 0x1813813e1: mov r8, rcx
    r8 = v11373;

    // 0x1813813f7: mov r11, rdi
    r11 = v12155;

    // 0x18138141f: mov rdx, r9
    rdx = v12120;

    // 0x18138145e: imul r9, rdi
    r9 = v12184;

    // 0x181381492: mov r11, rax
    r11 = v12124;

    // 0x18138149c: mov rcx, r11
    rcx = v12337;

    // 0x1813814a3: mov r9, r11
    r9 = v12337;

    // 0x1813814b5: add r8, rdi
    r8 = v12318;

    // 0x1813814cd: mov r10, rax
    r10 = v12124;

    // 0x1813814d7: mov rcx, r10
    rcx = v12422;

    // 0x1813814de: mov r11, r10
    r11 = v12422;

    // 0x1813814fc: mov r14, rax
    r14 = v12124;

    // 0x181381506: mov rcx, r14
    rcx = v12480;

    // 0x18138150d: mov rdi, r14
    rdi = v12480;

    // 0x181381514: shr rdi, cl
    rdi = v12495;

    // 0x181381538: mov rbx, rax
    rbx = v12124;

    // 0x181381549: mov rcx, rbx
    rcx = v12559;

    // 0x181381550: mov r14, rbx
    r14 = v12559;

    // 0x181381599: mov rdx, r13
    rdx = v11614;

    // 0x1813815b0: mov r14, rax
    r14 = v12124;

    // 0x1813815ba: mov rcx, r14
    rcx = v12690;

    // 0x1813815c1: mov r13, r14
    r13 = v12690;

    // 0x1813815f1: mov r13, rdx
    r13 = v12661;

    // 0x1813815fb: mov rcx, r13
    rcx = v12767;

    // 0x181381602: mov r14, r13
    r14 = v12767;

    // 0x181381624: mov r11, rdx
    r11 = v12661;

    // 0x18138162e: mov rcx, r11
    rcx = v12829;

    // 0x181381635: mov r10, r11
    r10 = v12829;

    // 0x181381653: mov r11, rdx
    r11 = v12661;

    // 0x18138165d: mov rcx, r11
    rcx = v12887;

    // 0x181381664: mov r13, r11
    r13 = v12887;

    // 0x1813816a9: mov r12, rax
    r12 = v12961;

    // 0x1813816ac: sub r12, rbx
    r12 = v12974;

    // 0x1813816be: imul r12, rax
    r12 = v12984;

    // 0x1813816da: mov rax, rdx
    rax = v12661;

    // 0x1813816e4: mov rcx, rax
    rcx = v13040;

    // 0x1813816eb: mov r13, rax
    r13 = v13040;

    // 0x1813816fc: mov rdi, qword ptr [rbp - 0x28]
    rdi = v12192;

    // 0x181381730: mov r14, rcx
    r14 = v13120;

    // 0x181381748: mov rcx, rdx
    rcx = v13149;

    // 0x18138174f: mov rsi, rdx
    rsi = v13149;

    // 0x181381763: mov rax, qword ptr [rbp - 0x60]
    rax = v11334;

    // 0x181381767: add rax, rbx
    rax = v13196;

    // 0x18138176e: add rbx, r12
    rbx = v13005;

    // 0x18138178b: mov r11, qword ptr [rbp - 0x38]
    r11 = v11601;

    // 0x18138178f: mov rax, r11
    rax = v13245;

    // 0x181381792: xor rax, rsi
    rax = v13243;

    // 0x181381799: mov rcx, rax
    rcx = v13256;

    // 0x1813817a0: mov rdx, rax
    rdx = v13256;

    // 0x1813817b7: mov r10, r11
    r10 = v13245;

    // 0x1813817ba: xor r10, r9
    r10 = v13292;

    // 0x1813817c1: mov rcx, r10
    rcx = v13303;

    // 0x1813817c8: mov rax, r10
    rax = v13303;

    // 0x1813817ea: mov r9, r11
    r9 = v13245;

    // 0x1813817ed: mov r13, r11
    r13 = v13245;

    // 0x1813817f0: xor r9, rsi
    r9 = v13354;

    // 0x1813817f7: mov rcx, r9
    rcx = v13367;

    // 0x1813817fe: mov r10, r9
    r10 = v13367;

    // 0x18138182c: mov rsi, rdx
    rsi = v13425;

    // 0x18138184e: add rbx, rdi
    rbx = v13217;

    // 0x181381868: imul r14, rdx
    r14 = v13494;

    // 0x181381883: mov r9, r13
    r9 = v13358;

    // 0x181381886: xor r9, rsi
    r9 = v13539;

    // 0x18138188d: mov rcx, r9
    rcx = v13550;

    // 0x181381894: mov r10, r9
    r10 = v13550;

    // 0x1813818a8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12381;

    // 0x1813818dc: mov r10, rsi
    r10 = v13641;

    // 0x1813818ed: mov rsi, r13
    rsi = v13358;

    // 0x1813818f0: xor rsi, rdx
    rsi = v13661;

    // 0x1813818f7: mov rcx, rsi
    rcx = v13672;

    // 0x1813818fe: mov rdi, rsi
    rdi = v13672;

    // 0x181381934: mov r8, rax
    r8 = v13744;

    // 0x181381937: xor r8, rdx
    r8 = v13748;

    // 0x18138193e: mov rcx, r8
    rcx = v13759;

    // 0x181381945: mov rsi, r8
    rsi = v13759;

    // 0x181381960: lea rcx, [r14 + r9]
    rcx = v13515;

    // 0x181381989: mov r8, rax
    r8 = v13744;

    // 0x18138198c: xor r8, rdx
    r8 = v13844;

    // 0x181381993: mov rcx, r8
    rcx = v13855;

    // 0x18138199a: mov r10, r8
    r10 = v13855;

    // 0x1813819ab: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12207;

    // 0x1813819bb: mov r15, rcx
    r15 = v13906;

    // 0x1813819e2: mov r10, rax
    r10 = v13744;

    // 0x1813819e5: xor r10, rdx
    r10 = v13947;

    // 0x1813819ec: mov rcx, r10
    rcx = v13958;

    // 0x1813819f3: mov r13, r10
    r13 = v13958;

    // 0x181381a24: mov rdx, rax
    rdx = v13744;

    // 0x181381a27: xor rdx, r10
    rdx = v14024;

    // 0x181381a2e: mov rcx, rdx
    rcx = v14035;

    // 0x181381a35: mov r13, rdx
    r13 = v14035;

    // 0x181381a63: mov rdi, rcx
    rdi = v14103;

    // 0x181381a70: xor rax, rdx
    rax = v14112;

    // 0x181381a77: mov rcx, rax
    rcx = v14121;

    // 0x181381a7e: mov r8, rax
    r8 = v14121;

    // 0x181381a85: shr r8, cl
    r8 = v14136;

    // 0x181381a92: mov rax, r8
    rax = v14161;

    // 0x181381a9b: sub rax, r9
    rax = v14178;

    // 0x181381a9e: sub rax, r11
    rax = v14186;

    // 0x181381ab2: add r12, qword ptr [rbp - 0x80]
    r12 = v14212;

    // 0x181381aba: add r12, r11
    r12 = v14228;

    // 0x181381ace: add r12, rdx
    r12 = v14250;

    // 0x181381ad5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13641;

    // 0x181381ad9: or rdx, qword ptr [rbp - 0x88]
    rdx = v13502;

    // 0x181381ae0: mov r9, qword ptr [rbp - 0x40]
    r9 = v11347;

    // 0x181381ae4: mov rax, qword ptr [rbp - 0xb8]
    rax = v11911;

    // 0x181381aee: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12992;

    // 0x181381af2: or rsi, r15
    rsi = v14298;

    // 0x181381af5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13120;

    // 0x181381af9: or rsi, rcx
    rsi = v14300;

    // 0x181381aff: mov rbx, rdx
    rbx = v14279;

    // 0x181381b06: or rsi, rdi
    rsi = v14316;

    // 0x181381b09: imul r9, rsi
    r9 = v14290;

    // 0x181381b14: mov r10, rdi
    r10 = v14110;

    // 0x181381b17: mov r14, rdi
    r14 = v14110;

    // 0x181381b1e: or r10, r15
    r10 = v13912;

    // 0x181381b21: mov r12, r15
    r12 = v13912;

    // 0x181381b32: mov rax, qword ptr [rbp - 0xf8]
    rax = v11360;

    // 0x181381b39: imul rdx, rax
    rdx = t92;

    // 0x181381b41: add rdx, rax
    rdx = v14403;

    // 0x181381b6a: or r9, qword ptr [rbp - 0xa8]
    r9 = v11403;

    // 0x181381b71: mov r11, r15
    r11 = v14432;

    // 0x181381b74: xor r11, qword ptr [rbp - 0x38]
    r11 = v14458;

    // 0x181381b78: mov rax, qword ptr [rbp - 0xd0]
    rax = v11523;

    // 0x181381b7f: sub rax, r11
    rax = t93;

    // 0x181381b82: or r9, r12
    r9 = v14388;

    // 0x181381b85: or r9, rcx
    r9 = v14307;

    // 0x181381b88: or r9, rbx
    r9 = v14323;

    // 0x181381b8b: or r9, r14
    r9 = v14491;

    // 0x181381b8e: imul r9, rax
    r9 = v14469;

    // 0x181381b92: add r9, r11
    r9 = t94;

    // 0x181381b9f: mov rax, qword ptr [rbp - 0xd8]
    rax = v11536;

    // 0x181381ba6: imul r11, rax
    r11 = t95;

    // 0x181381bae: add r11, rax
    r11 = v14519;

    // 0x181381bbb: mov rax, qword ptr [rbp - 0xf0]
    rax = v11549;

    // 0x181381bca: add rbx, rax
    rbx = v14539;

    // 0x181381bcd: mov r13, qword ptr [rbp - 0x100]
    r13 = v11562;

    // 0x181381bd4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v11642;

    // 0x181381bdb: sub r13, rcx
    r13 = v14557;

    // 0x181381be4: mov r14, qword ptr [rbp - 0x30]
    r14 = v13617;

    // 0x181381bef: mov r12, qword ptr [rbp - 0x98]
    r12 = v11229;

    // 0x181381bf6: mov r14, qword ptr [rbp - 0x20]
    r14 = v14258;

    // 0x181381bfe: mov r14, qword ptr [rbp - 0x40]
    r14 = v14347;

    // 0x181381c21: setne dl
    rdx = t96;

    // 0x181381c24: or dl, al
    rdx = t96;

    // 0x181381c26: and dl, dil
    rdx = t97;

    // 0x181381c2c: or rdx, r10
    rdx = v14381;

    // 0x181381c33: add rdx, rcx
    rdx = v14559;

    // 0x181381c3e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v11575;

    // 0x181381c45: mov rax, qword ptr [rbp - 0xc0]
    rax = v12039;

    // 0x181381c4f: imul rdx, rsi
    rdx = v14711;

    // 0x181381c5e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v11588;

    // 0x181381c65: mov rax, qword ptr [rbp - 0xe0]
    rax = v11783;

    // 0x181381c6f: imul rdx, rsi
    rdx = v14746;

    // 0x181381c7e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11601;

    // 0x181381c82: mov rax, qword ptr [rbp - 0xc8]
    rax = v11975;

    // 0x181381c8c: imul rdx, rsi
    rdx = v14781;

    // 0x181381c9b: mov r13, qword ptr [rbp - 0x108]
    r13 = v11719;

    // 0x181381cb6: sete r9b
    r9 = t98;

    // 0x181381cc1: seta r11b
    r11 = t99;

    // 0x181381cc5: mov edx, r9d
    rdx = t100;

    // 0x181381cc8: sub dl, r11b
    rdx = t101;

    // 0x181381ccb: mov r14d, edx
    r14 = t102;

    // 0x181381cce: shl dl, 3
    rdx = t101;

    // 0x181381cd1: or dl, dil
    rdx = t101;

    // 0x181381cd4: and r14b, 7
    r14 = t103;

    // 0x181381cdc: add r9b, r13b
    r9 = t104;

    // 0x181381cdf: and r9b, 7
    r9 = t105;

    // 0x181381cf0: mov r9, r13
    r9 = v14903;

    // 0x181381d0d: and dl, 0x3f
    rdx = t101;

    // 0x181381d10: or dl, bl
    rdx = t101;

    // 0x181381d12: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12661;

    // 0x181381d19: mov rdi, rcx
    rdi = v15014;

    // 0x181381d26: or rdx, rdi
    rdx = v15018;

    // 0x181381d29: sub r15, rdx
    r15 = v14432;

    // 0x181381d2c: mov rax, qword ptr [rbp - 0x50]
    rax = v12992;

    // 0x181381d30: imul r15, rax
    r15 = v15034;

    // 0x181381d34: add r15, rdx
    r15 = v15044;

    // 0x181381d41: mov rdi, rcx
    rdi = v15014;

    // 0x181381d44: imul rdx, rcx
    rdx = v15056;

    // 0x181381d48: mov r11, qword ptr [rbp - 0x10]
    r11 = v14279;

    // 0x181381d4c: mov r9, r11
    r9 = v15064;

    // 0x181381d4f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v13120;

    // 0x181381d53: or r9, rbx
    r9 = v15066;

    // 0x181381d59: imul rdi, r9
    rdi = v15077;

    // 0x181381d6a: add rdx, r15
    rdx = v15097;

    // 0x181381d75: mov rdx, qword ptr [rbp - 0x128]
    rdx = v11616;

    // 0x181381d7c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v11847;

    // 0x181381d86: imul rdx, rsi
    rdx = v15140;

    // 0x181381d95: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11629;

    // 0x181381dab: add rcx, rdx
    rcx = v15171;

    // 0x181381dc0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v12124;

    // 0x181381dce: add rdx, rsi
    rdx = v15204;

    // 0x181381de7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11334;

    // 0x181381e00: sub rdi, rsi
    rdi = v15248;

    // 0x181381e03: mov r9, rdi
    r9 = v15270;

    // 0x181381e1b: add rsi, rdx
    rsi = v15239;

    // 0x181381e2b: add rdx, rdi
    rdx = v15312;

    // 0x181381e40: mov rdi, qword ptr [rbp - 0x130]
    rdi = v11510;

    // 0x181381e56: mov rcx, rbx
    rcx = v15068;

    // 0x181381e59: or rcx, rax
    rcx = v15042;

    // 0x181381e66: imul rdx, rcx
    rdx = v15379;

    // 0x181381e74: imul rcx, rax
    rcx = v15385;

    // 0x181381e85: imul rsi, r11
    rsi = v15393;

    // 0x181381eaa: add rdx, rcx
    rdx = v15443;

    // 0x181381ec5: pop rbp
    rbp = v10412;

    // 0x180398d18: mov rsp, r12
    rsp = v14587;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14602;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14413;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14509;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14529;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14549;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14688;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14723;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14758;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14793;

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
    rax = v15117;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v15152;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v15183;

    // 0x180398d28: ret
    rsp = 0x7fff001ff0f0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t106;
    *(uint8_t*)0x7fff001fee4e = t107;
    *(uint8_t*)0x7fff001fee4d = t108;
    *(uint8_t*)0x7fff001fee4c = t109;
    *(uint8_t*)0x7fff001fee4b = t110;
    *(uint8_t*)0x7fff001fee4a = t111;
    *(uint8_t*)0x7fff001fee49 = t112;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t113;
    *(uint8_t*)0x7fff001fee7e = t114;
    *(uint8_t*)0x7fff001fee7d = t115;
    *(uint8_t*)0x7fff001fee7c = t116;
    *(uint8_t*)0x7fff001fee7b = t117;
    *(uint8_t*)0x7fff001fee7a = t118;
    *(uint8_t*)0x7fff001fee79 = t119;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t120;
    *(uint8_t*)0x7fff001fee26 = t121;
    *(uint8_t*)0x7fff001fee25 = t122;
    *(uint8_t*)0x7fff001fee24 = t123;
    *(uint8_t*)0x7fff001fee23 = t124;
    *(uint8_t*)0x7fff001fee22 = t125;
    *(uint8_t*)0x7fff001fee21 = t126;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t127;
    *(uint8_t*)0x7fff001feebe = t128;
    *(uint8_t*)0x7fff001feebd = t129;
    *(uint8_t*)0x7fff001feebc = t130;
    *(uint8_t*)0x7fff001feebb = t131;
    *(uint8_t*)0x7fff001feeba = t132;
    *(uint8_t*)0x7fff001feeb9 = t133;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t134;
    *(uint8_t*)0x7fff001feec6 = t135;
    *(uint8_t*)0x7fff001feec5 = t136;
    *(uint8_t*)0x7fff001feec4 = t137;
    *(uint8_t*)0x7fff001feec3 = t138;
    *(uint8_t*)0x7fff001feec2 = t139;
    *(uint8_t*)0x7fff001feec1 = t140;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t141;
    *(uint8_t*)0x7fff001feee6 = t142;
    *(uint8_t*)0x7fff001feee5 = t143;
    *(uint8_t*)0x7fff001feee4 = t144;
    *(uint8_t*)0x7fff001feee3 = t145;
    *(uint8_t*)0x7fff001feee2 = t146;
    *(uint8_t*)0x7fff001feee1 = t147;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t148;
    *(uint8_t*)0x7fff001feefe = t149;
    *(uint8_t*)0x7fff001feefd = t150;
    *(uint8_t*)0x7fff001feefc = t151;
    *(uint8_t*)0x7fff001feefb = t152;
    *(uint8_t*)0x7fff001feefa = t153;
    *(uint8_t*)0x7fff001feef9 = t154;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t155;
    *(uint8_t*)0x7fff001fef0e = t156;
    *(uint8_t*)0x7fff001fef0d = t157;
    *(uint8_t*)0x7fff001fef0c = t158;
    *(uint8_t*)0x7fff001fef0b = t159;
    *(uint8_t*)0x7fff001fef0a = t160;
    *(uint8_t*)0x7fff001fef09 = t161;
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
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t162;
    *(uint8_t*)0x7fff001fef36 = t163;
    *(uint8_t*)0x7fff001fef35 = t164;
    *(uint8_t*)0x7fff001fef34 = t165;
    *(uint8_t*)0x7fff001fef33 = t166;
    *(uint8_t*)0x7fff001fef32 = t167;
    *(uint8_t*)0x7fff001fef31 = t168;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t169;
    *(uint8_t*)0x7fff001fef66 = t170;
    *(uint8_t*)0x7fff001fef65 = t171;
    *(uint8_t*)0x7fff001fef64 = t172;
    *(uint8_t*)0x7fff001fef63 = t173;
    *(uint8_t*)0x7fff001fef62 = t174;
    *(uint8_t*)0x7fff001fef61 = t175;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t176;
    *(uint8_t*)0x7fff001fef7e = t177;
    *(uint8_t*)0x7fff001fef7d = t178;
    *(uint8_t*)0x7fff001fef7c = t179;
    *(uint8_t*)0x7fff001fef7b = t180;
    *(uint8_t*)0x7fff001fef7a = t181;
    *(uint8_t*)0x7fff001fef79 = t182;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t183;
    *(uint8_t*)0x7fff001fefbe = t184;
    *(uint8_t*)0x7fff001fefbd = t185;
    *(uint8_t*)0x7fff001fefbc = t186;
    *(uint8_t*)0x7fff001fefbb = t187;
    *(uint8_t*)0x7fff001fefba = t188;
    *(uint8_t*)0x7fff001fefb9 = t189;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e4d13: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801cb444: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801cb455: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180214240: push rbp
    *(uint8_t*)0x7fff001fee37 = t183;
    *(uint8_t*)0x7fff001fee36 = t184;
    *(uint8_t*)0x7fff001fee35 = t185;
    *(uint8_t*)0x7fff001fee34 = t186;
    *(uint8_t*)0x7fff001fee33 = t187;
    *(uint8_t*)0x7fff001fee32 = t188;
    *(uint8_t*)0x7fff001fee31 = t189;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180214252: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x18021425b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t190;
    *(uint8_t*)0x7fff001fee0e = t191;
    *(uint8_t*)0x7fff001fee0d = t192;
    *(uint8_t*)0x7fff001fee0c = t193;
    *(uint8_t*)0x7fff001fee0b = t194;
    *(uint8_t*)0x7fff001fee0a = t195;
    *(uint8_t*)0x7fff001fee09 = t196;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x180214264: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t197;
    *(uint8_t*)0x7fff001fed76 = t198;
    *(uint8_t*)0x7fff001fed75 = t199;
    *(uint8_t*)0x7fff001fed74 = t200;
    *(uint8_t*)0x7fff001fed73 = t201;
    *(uint8_t*)0x7fff001fed72 = t202;
    *(uint8_t*)0x7fff001fed71 = t203;
    *(uint64_t*)0x7fff001fed70 = v2820;

    // 0x180214294: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe94fd1979720f172;

    // 0x1802142d6: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2943;

    // 0x1802142ed: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v2962;

    // 0x1802142fc: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t204;
    *(uint8_t*)0x7fff001fed6e = t205;
    *(uint8_t*)0x7fff001fed6d = t206;
    *(uint8_t*)0x7fff001fed6c = t207;
    *(uint8_t*)0x7fff001fed6b = t208;
    *(uint8_t*)0x7fff001fed6a = t209;
    *(uint8_t*)0x7fff001fed69 = t210;
    *(uint64_t*)0x7fff001fed68 = v2981;

    // 0x18021430b: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t211;
    *(uint8_t*)0x7fff001fed7e = t212;
    *(uint8_t*)0x7fff001fed7d = t213;
    *(uint8_t*)0x7fff001fed7c = t214;
    *(uint8_t*)0x7fff001fed7b = t215;
    *(uint8_t*)0x7fff001fed7a = t216;
    *(uint8_t*)0x7fff001fed79 = t217;
    *(uint64_t*)0x7fff001fed78 = v2994;

    // 0x18021437a: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x6b1a2241ce86dbfa;

    // 0x180214391: cmp r11, r9
    *(bytes<0>*)<sym> = 0x9371d9874ceae2fe;

    // 0x1802143a2: mov dword ptr [r9 + rdi], ebx
    *(uint32_t*)0x7fff001ff070 = 0x1;

    // 0x1802143b0: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x9371d9874ceae2fd;

    // 0x1802143b3: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3090;

    // 0x1802143ea: mov qword ptr [r9 + r8], r12
    *(uint64_t*)0x7fff001fed58 = v3007;

    // 0x180214448: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3310;

    // 0x180214450: cmp r9, rdx
    *(bytes<0>*)<sym> = v3289;

    // 0x180214465: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3368;

    // 0x18021458d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcc5066704b18f9e;

    // 0x18021463f: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x18021465f: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3954;

    // 0x1802146a6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x475a00740554260d;

    // 0x1802146dd: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4106;

    // 0x1802146eb: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v4137;

    // 0x1802146f9: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4157;

    // 0x1802147c5: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4395;

    // 0x1802147d8: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4421;

    // 0x1802147f3: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4456;

    // 0x18021483c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4543;

    // 0x180214854: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4567;

    // 0x180214887: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4638;

    // 0x1802148d1: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4728;

    // 0x18021496f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4915;

    // 0x1802149bb: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xaad887958be3599c;

    // 0x180214a38: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5178;

    // 0x180214a5a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5210;

    // 0x180214a7c: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5264;

    // 0x180214a92: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v3007;

    // 0x180214ab7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t218;
    *(uint8_t*)0x7fff001fee0e = t219;
    *(uint8_t*)0x7fff001fee0d = t220;
    *(uint8_t*)0x7fff001fee0c = t221;
    *(uint8_t*)0x7fff001fee0b = t222;
    *(uint8_t*)0x7fff001fee0a = t223;
    *(uint8_t*)0x7fff001fee09 = t224;
    *(uint64_t*)0x7fff001fee08 = v5368;

    // 0x180214c0a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v5822;

    // 0x180214c12: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t225;
    *(uint8_t*)0x7fff001fee7e = t226;
    *(uint8_t*)0x7fff001fee7d = t227;
    *(uint8_t*)0x7fff001fee7c = t228;
    *(uint8_t*)0x7fff001fee7b = t229;
    *(uint8_t*)0x7fff001fee7a = t230;
    *(uint8_t*)0x7fff001fee79 = t231;
    *(uint64_t*)0x7fff001fee78 = v5837;

    // 0x180214c17: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t232;
    *(uint8_t*)0x7fff001feebe = t233;
    *(uint8_t*)0x7fff001feebd = t234;
    *(uint8_t*)0x7fff001feebc = t235;
    *(uint8_t*)0x7fff001feebb = t236;
    *(uint8_t*)0x7fff001feeba = t237;
    *(uint8_t*)0x7fff001feeb9 = t238;
    *(uint64_t*)0x7fff001feeb8 = v5582;

    // 0x180214c1c: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t239;
    *(uint8_t*)0x7fff001feec6 = t240;
    *(uint8_t*)0x7fff001feec5 = t241;
    *(uint8_t*)0x7fff001feec4 = t242;
    *(uint8_t*)0x7fff001feec3 = t243;
    *(uint8_t*)0x7fff001feec2 = t244;
    *(uint8_t*)0x7fff001feec1 = t245;
    *(uint64_t*)0x7fff001feec0 = v5772;

    // 0x180214c3e: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v5903;

    // 0x180214cae: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6028;

    // 0x180214cc4: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6049;

    // 0x1813810a3: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v6232;

    // 0x1813810b2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x9d;
    *(uint8_t*)0x7fff001fedd6 = 0x43;
    *(uint8_t*)0x7fff001fedd5 = 0x77;
    *(uint8_t*)0x7fff001fedd4 = 0x12;
    *(uint8_t*)0x7fff001fedd3 = 0x1e;
    *(uint8_t*)0x7fff001fedd2 = 0xc3;
    *(uint8_t*)0x7fff001fedd1 = 0x5f;
    *(uint64_t*)0x7fff001fedd0 = v6259;

    // 0x1813810bb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t253;
    *(uint8_t*)0x7fff001fedf6 = t254;
    *(uint8_t*)0x7fff001fedf5 = t255;
    *(uint8_t*)0x7fff001fedf4 = t256;
    *(uint8_t*)0x7fff001fedf3 = t257;
    *(uint8_t*)0x7fff001fedf2 = t258;
    *(uint8_t*)0x7fff001fedf1 = t259;
    *(uint64_t*)0x7fff001fedf0 = v6272;

    // 0x1813810c4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t260;
    *(uint8_t*)0x7fff001fed3e = t261;
    *(uint8_t*)0x7fff001fed3d = t262;
    *(uint8_t*)0x7fff001fed3c = t263;
    *(uint8_t*)0x7fff001fed3b = t264;
    *(uint8_t*)0x7fff001fed3a = t265;
    *(uint8_t*)0x7fff001fed39 = t266;
    *(uint64_t*)0x7fff001fed38 = v6285;

    // 0x1813810f4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xed39f10766a253dd;

    // 0x1813810fd: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6328;

    // 0x181381110: cmp r15, rax
    *(bytes<0>*)<sym> = 0xed39f10766a253de;

    // 0x181381163: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v6435;

    // 0x18138116f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t267;
    *(uint8_t*)0x7fff001fed66 = t268;
    *(uint8_t*)0x7fff001fed65 = t269;
    *(uint8_t*)0x7fff001fed64 = t270;
    *(uint8_t*)0x7fff001fed63 = t271;
    *(uint8_t*)0x7fff001fed62 = t272;
    *(uint8_t*)0x7fff001fed61 = t273;
    *(uint64_t*)0x7fff001fed60 = v6448;

    // 0x18138117e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t274;
    *(uint8_t*)0x7fff001fed5e = t275;
    *(uint8_t*)0x7fff001fed5d = t276;
    *(uint8_t*)0x7fff001fed5c = t277;
    *(uint8_t*)0x7fff001fed5b = t278;
    *(uint8_t*)0x7fff001fed5a = t279;
    *(uint8_t*)0x7fff001fed59 = t280;
    *(uint64_t*)0x7fff001fed58 = v6461;

    // 0x18138118d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6474;

    // 0x18138119c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t281;
    *(uint8_t*)0x7fff001fed36 = t282;
    *(uint8_t*)0x7fff001fed35 = t283;
    *(uint8_t*)0x7fff001fed34 = t284;
    *(uint8_t*)0x7fff001fed33 = t285;
    *(uint8_t*)0x7fff001fed32 = t286;
    *(uint8_t*)0x7fff001fed31 = t287;
    *(uint64_t*)0x7fff001fed30 = v6487;

    // 0x1813811ab: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t288;
    *(uint8_t*)0x7fff001fed26 = t289;
    *(uint8_t*)0x7fff001fed25 = t290;
    *(uint8_t*)0x7fff001fed24 = t291;
    *(uint8_t*)0x7fff001fed23 = t292;
    *(uint8_t*)0x7fff001fed22 = t293;
    *(uint8_t*)0x7fff001fed21 = t294;
    *(uint64_t*)0x7fff001fed20 = v6500;

    // 0x1813811ba: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t295;
    *(uint8_t*)0x7fff001fed1e = t296;
    *(uint8_t*)0x7fff001fed1d = t297;
    *(uint8_t*)0x7fff001fed1c = t298;
    *(uint8_t*)0x7fff001fed1b = t299;
    *(uint8_t*)0x7fff001fed1a = t300;
    *(uint8_t*)0x7fff001fed19 = t301;
    *(uint64_t*)0x7fff001fed18 = v6513;

    // 0x1813811c9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t302;
    *(uint8_t*)0x7fff001fedfe = t303;
    *(uint8_t*)0x7fff001fedfd = t304;
    *(uint8_t*)0x7fff001fedfc = t305;
    *(uint8_t*)0x7fff001fedfb = t306;
    *(uint8_t*)0x7fff001fedfa = t307;
    *(uint8_t*)0x7fff001fedf9 = t308;
    *(uint64_t*)0x7fff001fedf8 = v6526;

    // 0x1813811dd: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t309;
    *(uint8_t*)0x7fff001fed0e = t310;
    *(uint8_t*)0x7fff001fed0d = t311;
    *(uint8_t*)0x7fff001fed0c = t312;
    *(uint8_t*)0x7fff001fed0b = t313;
    *(uint8_t*)0x7fff001fed0a = t314;
    *(uint8_t*)0x7fff001fed09 = t315;
    *(uint64_t*)0x7fff001fed08 = v6541;

    // 0x1813811ec: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6554;

    // 0x1813811f8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x18;
    *(uint8_t*)0x7fff001fed4e = 0xd0;
    *(uint8_t*)0x7fff001fed4d = 0x44;
    *(uint8_t*)0x7fff001fed4c = 0x30;
    *(uint8_t*)0x7fff001fed4b = 0xd3;
    *(uint8_t*)0x7fff001fed4a = 0x5e;
    *(uint8_t*)0x7fff001fed49 = 0xe4;
    *(uint64_t*)0x7fff001fed48 = v6567;

    // 0x181381209: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001ff0b0 = v6427;

    // 0x181381245: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x18;
    *(uint8_t*)0x7fff001fed2e = 0xd0;
    *(uint8_t*)0x7fff001fed2d = 0x44;
    *(uint8_t*)0x7fff001fed2c = 0x30;
    *(uint8_t*)0x7fff001fed2b = 0xd3;
    *(uint8_t*)0x7fff001fed2a = 0x5e;
    *(uint8_t*)0x7fff001fed29 = 0xe4;
    *(uint64_t*)0x7fff001fed28 = v6644;

    // 0x181381284: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6708;

    // 0x1813812c3: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6772;

    // 0x181381302: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6836;

    // 0x181381341: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6900;

    // 0x181381380: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6964;

    // 0x1813813bd: cmp r15, r8
    *(bytes<0>*)<sym> = 0x5e1edd4462170612;

    // 0x18138141b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v7117;

    // 0x181381438: cmp r15, r9
    *(bytes<0>*)<sym> = 0xc3b713dd337e7391;

    // 0x181381449: cmp r15, r9
    *(bytes<0>*)<sym> = 0xc3b713dd337e7392;

    // 0x1813814b1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7132;

    // 0x1813814b8: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v7306;

    // 0x18138153b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7049;

    // 0x1813815e1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2948fff202eb702a;

    // 0x1813816a2: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v5824;

    // 0x1813816ba: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7917;

    // 0x1813816d3: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7586;

    // 0x18138171f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1f00673338ca0f9a;

    // 0x181381733: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8045;

    // 0x18138176a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8123;

    // 0x181381833: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8359;

    // 0x181381843: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v6300;

    // 0x181381861: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8427;

    // 0x18138186f: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t316;
    *(uint8_t*)0x7fff001feda6 = t317;
    *(uint8_t*)0x7fff001feda5 = t318;
    *(uint8_t*)0x7fff001feda4 = t319;
    *(uint8_t*)0x7fff001feda3 = t320;
    *(uint8_t*)0x7fff001feda2 = t321;
    *(uint8_t*)0x7fff001feda1 = t322;
    *(uint64_t*)0x7fff001feda0 = v8444;

    // 0x1813818ac: mov dword ptr [rcx + rdi], r8d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1813818ca: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t323;
    *(uint8_t*)0x7fff001fee06 = t324;
    *(uint8_t*)0x7fff001fee05 = t325;
    *(uint8_t*)0x7fff001fee04 = t326;
    *(uint8_t*)0x7fff001fee03 = t327;
    *(uint8_t*)0x7fff001fee02 = t328;
    *(uint8_t*)0x7fff001fee01 = t329;
    *(uint64_t*)0x7fff001fee00 = v8542;

    // 0x1813818df: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8566;

    // 0x181381964: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8727;

    // 0x1813819ce: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbea3b315bb7ee051;

    // 0x181381a13: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xceeb38a467c1e3ac;

    // 0x181381a53: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc1173d4d0636b375;

    // 0x181381ad1: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v9183;

    // 0x181381b02: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9204;

    // 0x181381b10: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v9272;

    // 0x181381b1a: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9035;

    // 0x181381b24: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8837;

    // 0x181381bfa: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v9514;

    // 0x181381c02: mov qword ptr [r12 + 8], r14
    *(uint64_t*)0x7fff001fee48 = v9527;

    // 0x181381c07: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t330;
    *(uint8_t*)0x7fff001fee7e = t331;
    *(uint8_t*)0x7fff001fee7d = t332;
    *(uint8_t*)0x7fff001fee7c = t333;
    *(uint8_t*)0x7fff001fee7b = t334;
    *(uint8_t*)0x7fff001fee7a = t335;
    *(uint8_t*)0x7fff001fee79 = t336;
    *(uint64_t*)0x7fff001fee78 = v9338;

    // 0x181381c0c: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t337;
    *(uint8_t*)0x7fff001feebe = t338;
    *(uint8_t*)0x7fff001feebd = t339;
    *(uint8_t*)0x7fff001feebc = t340;
    *(uint8_t*)0x7fff001feebb = t341;
    *(uint8_t*)0x7fff001feeba = t342;
    *(uint8_t*)0x7fff001feeb9 = t343;
    *(uint64_t*)0x7fff001feeb8 = v9434;

    // 0x181381c11: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t344;
    *(uint8_t*)0x7fff001feec6 = t345;
    *(uint8_t*)0x7fff001feec5 = t346;
    *(uint8_t*)0x7fff001feec4 = t347;
    *(uint8_t*)0x7fff001feec3 = t348;
    *(uint8_t*)0x7fff001feec2 = t349;
    *(uint8_t*)0x7fff001feec1 = t350;
    *(uint64_t*)0x7fff001feec0 = v9454;

    // 0x181381c19: mov qword ptr [r12 + 0x88], rbx
    *(uint64_t*)0x7fff001feec8 = v9474;

    // 0x181381c29: movzx edx, dl
    *(bytes<0>*)<sym> = t351;
    *(bytes<0>*)<sym> = t352;

    // 0x181381c36: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t353;
    *(uint8_t*)0x7fff001feee6 = t354;
    *(uint8_t*)0x7fff001feee5 = t355;
    *(uint8_t*)0x7fff001feee4 = t356;
    *(uint8_t*)0x7fff001feee3 = t357;
    *(uint8_t*)0x7fff001feee2 = t358;
    *(uint8_t*)0x7fff001feee1 = t359;
    *(uint64_t*)0x7fff001feee0 = v9615;

    // 0x181381c56: mov qword ptr [r12 + 0xb8], rdx
    *(uint64_t*)0x7fff001feef8 = v9650;

    // 0x181381c76: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v9685;

    // 0x181381c93: mov qword ptr [r12 + 0x120], rdx
    *(uint64_t*)0x7fff001fef60 = v9720;

    // 0x181381cb4: test bl, bl
    *(bytes<0>*)<sym> = 0x2;

    // 0x181381cbe: cmp dil, bl
    *(bytes<0>*)<sym> = 0xff;

    // 0x181381cc5: mov edx, r9d
    *(bytes<0>*)<sym> = t360;

    // 0x181381ccb: mov r14d, edx
    *(bytes<0>*)<sym> = t361;

    // 0x181381ce9: cmp r14b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181381cf9: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181381d6d: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v10044;

    // 0x181381d8d: mov qword ptr [r12 + 0x178], rdx
    *(uint64_t*)0x7fff001fefb8 = v10079;

    // 0x181381dae: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v10110;

    // 0x181381dd1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10145;

    // 0x181381e2e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v10247;

    // 0x181381e4e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10278;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v10416;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x1;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t362;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2554;
    *(uint8_t*)0x7fff001ff066 = v2555;
    *(uint8_t*)0x7fff001ff065 = v2556;
    *(uint8_t*)0x7fff001ff064 = v2557;
    *(uint8_t*)0x7fff001ff063 = v2558;
    *(uint8_t*)0x7fff001ff062 = v2559;
    *(uint8_t*)0x7fff001ff061 = v2560;
    *(uint8_t*)0x7fff001ff060 = v2561;
    *(uint8_t*)0x7fff001ff05f = v2535;
    *(uint8_t*)0x7fff001ff05e = v2536;
    *(uint8_t*)0x7fff001ff05d = v2537;
    *(uint8_t*)0x7fff001ff05c = v2538;
    *(uint8_t*)0x7fff001ff05b = v2539;
    *(uint8_t*)0x7fff001ff05a = v2540;
    *(uint8_t*)0x7fff001ff059 = v2541;
    *(uint128_t*)0x7fff001ff058 = v10622;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x60;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x6000000004000000000000000000;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t363;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2415;
    *(uint8_t*)0x7fff001feff6 = v2416;
    *(uint8_t*)0x7fff001feff5 = v2417;
    *(uint8_t*)0x7fff001feff4 = v2418;
    *(uint8_t*)0x7fff001feff3 = v2419;
    *(uint8_t*)0x7fff001feff2 = v2420;
    *(uint8_t*)0x7fff001feff1 = v2421;
    *(uint8_t*)0x7fff001feff0 = v2422;
    *(uint8_t*)0x7fff001fefef = v2401;
    *(uint8_t*)0x7fff001fefee = v2402;
    *(uint8_t*)0x7fff001fefed = v2403;
    *(uint8_t*)0x7fff001fefec = v2404;
    *(uint8_t*)0x7fff001fefeb = v2405;
    *(uint8_t*)0x7fff001fefea = v2406;
    *(uint8_t*)0x7fff001fefe9 = v2407;
    *(uint128_t*)0x7fff001fefe8 = v10833;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t364;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2365;
    *(uint8_t*)0x7fff001fefd6 = v2366;
    *(uint8_t*)0x7fff001fefd5 = v2367;
    *(uint8_t*)0x7fff001fefd4 = v2368;
    *(uint8_t*)0x7fff001fefd3 = v2369;
    *(uint8_t*)0x7fff001fefd2 = v2370;
    *(uint8_t*)0x7fff001fefd1 = v2371;
    *(uint8_t*)0x7fff001fefcf = v9624;
    *(uint8_t*)0x7fff001fefce = v9625;
    *(uint8_t*)0x7fff001fefcd = v9626;
    *(uint8_t*)0x7fff001fefcc = v9627;
    *(uint8_t*)0x7fff001fefcb = v9628;
    *(uint8_t*)0x7fff001fefca = v9629;
    *(uint8_t*)0x7fff001fefc9 = v9630;
    *(uint128_t*)0x7fff001fefc8 = v10894;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t365;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v9574;
    *(uint8_t*)0x7fff001fefb6 = v9575;
    *(uint8_t*)0x7fff001fefb5 = v9576;
    *(uint8_t*)0x7fff001fefb4 = v9577;
    *(uint8_t*)0x7fff001fefb3 = v9578;
    *(uint8_t*)0x7fff001fefb2 = v9579;
    *(uint8_t*)0x7fff001fefb1 = v9580;
    *(uint8_t*)0x7fff001fefaf = v9563;
    *(uint8_t*)0x7fff001fefae = v9564;
    *(uint8_t*)0x7fff001fefad = v9565;
    *(uint8_t*)0x7fff001fefac = v9566;
    *(uint8_t*)0x7fff001fefab = v9567;
    *(uint8_t*)0x7fff001fefaa = v9568;
    *(uint8_t*)0x7fff001fefa9 = v9569;
    *(uint128_t*)0x7fff001fefa8 = v10955;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t366;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v9552;
    *(uint8_t*)0x7fff001fefa6 = v9553;
    *(uint8_t*)0x7fff001fefa5 = v9554;
    *(uint8_t*)0x7fff001fefa4 = v9555;
    *(uint8_t*)0x7fff001fefa3 = v9556;
    *(uint8_t*)0x7fff001fefa2 = v9557;
    *(uint8_t*)0x7fff001fefa1 = v9558;
    *(uint8_t*)0x7fff001fef9f = v2275;
    *(uint8_t*)0x7fff001fef9e = v2276;
    *(uint8_t*)0x7fff001fef9d = v2277;
    *(uint8_t*)0x7fff001fef9c = v2278;
    *(uint8_t*)0x7fff001fef9b = v2279;
    *(uint8_t*)0x7fff001fef9a = v2280;
    *(uint8_t*)0x7fff001fef99 = v2281;
    *(uint128_t*)0x7fff001fef98 = v10986;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xff;
    *(uint8_t*)0x7fff001fef79 = 0xb6;
    *(uint128_t*)0x7fff001fef78 = 0x17fffb669;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t367;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v9541;
    *(uint8_t*)0x7fff001fef66 = v9542;
    *(uint8_t*)0x7fff001fef65 = v9543;
    *(uint8_t*)0x7fff001fef64 = v9544;
    *(uint8_t*)0x7fff001fef63 = v9545;
    *(uint8_t*)0x7fff001fef62 = v9546;
    *(uint8_t*)0x7fff001fef61 = v9547;
    *(uint8_t*)0x7fff001fef5f = v2146;
    *(uint8_t*)0x7fff001fef5e = v2147;
    *(uint8_t*)0x7fff001fef5d = v2148;
    *(uint8_t*)0x7fff001fef5c = v2149;
    *(uint8_t*)0x7fff001fef5b = v2150;
    *(uint8_t*)0x7fff001fef5a = v2151;
    *(uint8_t*)0x7fff001fef59 = v2152;
    *(uint128_t*)0x7fff001fef58 = v11107;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x2;
    *(uint128_t*)0x7fff001fef28 = 0xd6860b443af776ea;

    // 0x18105a6fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef28 = v11252;

    // 0x18105a70f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff0c8 = v11273;

    // 0x1813810a3: push rbp
    *(uint8_t*)0x7fff001fef17 = t368;
    *(uint8_t*)0x7fff001fef16 = t369;
    *(uint8_t*)0x7fff001fef15 = t370;
    *(uint8_t*)0x7fff001fef14 = t371;
    *(uint8_t*)0x7fff001fef13 = t372;
    *(uint8_t*)0x7fff001fef12 = t373;
    *(uint8_t*)0x7fff001fef11 = t374;
    *(uint64_t*)0x7fff001fef10 = v10412;

    // 0x1813810b2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001feeb7 = 0x9d;
    *(uint8_t*)0x7fff001feeb6 = 0x43;
    *(uint8_t*)0x7fff001feeb5 = 0x77;
    *(uint8_t*)0x7fff001feeb4 = 0x12;
    *(uint8_t*)0x7fff001feeb3 = 0x1e;
    *(uint8_t*)0x7fff001feeb2 = 0xc3;
    *(uint8_t*)0x7fff001feeb1 = 0x5f;
    *(uint64_t*)0x7fff001feeb0 = v11334;

    // 0x1813810bb: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001feed0 = v11347;

    // 0x1813810c4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fee1f = t375;
    *(uint8_t*)0x7fff001fee1e = t376;
    *(uint8_t*)0x7fff001fee1d = t377;
    *(uint8_t*)0x7fff001fee1c = t378;
    *(uint8_t*)0x7fff001fee1b = t379;
    *(uint8_t*)0x7fff001fee1a = t380;
    *(uint8_t*)0x7fff001fee19 = t381;
    *(uint64_t*)0x7fff001fee18 = v11360;

    // 0x1813810f4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2e791c74c11842b9;

    // 0x1813810fd: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v11403;

    // 0x181381110: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2e791c74c11842ba;

    // 0x181381163: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xb6;
    *(uint64_t*)0x7fff001fede0 = v11510;

    // 0x18138116f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fee47 = t382;
    *(uint8_t*)0x7fff001fee46 = t383;
    *(uint8_t*)0x7fff001fee45 = t384;
    *(uint8_t*)0x7fff001fee44 = t385;
    *(uint8_t*)0x7fff001fee43 = t386;
    *(uint8_t*)0x7fff001fee42 = t387;
    *(uint8_t*)0x7fff001fee41 = t388;
    *(uint64_t*)0x7fff001fee40 = v11523;

    // 0x18138117e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fee3f = t389;
    *(uint8_t*)0x7fff001fee3e = t390;
    *(uint8_t*)0x7fff001fee3d = t391;
    *(uint8_t*)0x7fff001fee3c = t392;
    *(uint8_t*)0x7fff001fee3b = t393;
    *(uint8_t*)0x7fff001fee3a = t394;
    *(uint8_t*)0x7fff001fee39 = t395;
    *(uint64_t*)0x7fff001fee38 = v11536;

    // 0x18138118d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11549;

    // 0x18138119c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fee17 = t396;
    *(uint8_t*)0x7fff001fee16 = t397;
    *(uint8_t*)0x7fff001fee15 = t398;
    *(uint8_t*)0x7fff001fee14 = t399;
    *(uint8_t*)0x7fff001fee13 = t400;
    *(uint8_t*)0x7fff001fee12 = t401;
    *(uint8_t*)0x7fff001fee11 = t402;
    *(uint64_t*)0x7fff001fee10 = v11562;

    // 0x1813811ab: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11575;

    // 0x1813811ba: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11588;

    // 0x1813811c9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v11601;

    // 0x1813811dd: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11616;

    // 0x1813811ec: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v11629;

    // 0x1813811f8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11642;

    // 0x181381209: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001feddf = 0x43;
    *(uint8_t*)0x7fff001fedde = 0x3f;
    *(uint8_t*)0x7fff001feddd = 0xb5;
    *(uint8_t*)0x7fff001feddc = 0x9d;
    *(uint64_t*)0x7fff001fedd8 = v11502;

    // 0x181381245: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11719;

    // 0x181381284: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fee37 = 0x43;
    *(uint8_t*)0x7fff001fee36 = 0x3f;
    *(uint8_t*)0x7fff001fee35 = 0xb5;
    *(uint8_t*)0x7fff001fee34 = 0x9d;
    *(uint8_t*)0x7fff001fee33 = 0x3a;
    *(uint8_t*)0x7fff001fee32 = 0x7a;
    *(uint8_t*)0x7fff001fee31 = 0x10;
    *(uint64_t*)0x7fff001fee30 = v11783;

    // 0x1813812c3: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fedf7 = 0x43;
    *(uint8_t*)0x7fff001fedf6 = 0x3f;
    *(uint8_t*)0x7fff001fedf5 = 0xb5;
    *(uint8_t*)0x7fff001fedf4 = 0x9d;
    *(uint8_t*)0x7fff001fedf3 = 0x3a;
    *(uint8_t*)0x7fff001fedf2 = 0x7a;
    *(uint8_t*)0x7fff001fedf1 = 0x10;
    *(uint64_t*)0x7fff001fedf0 = v11847;

    // 0x181381302: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fee5f = 0x43;
    *(uint8_t*)0x7fff001fee5e = 0x3f;
    *(uint8_t*)0x7fff001fee5d = 0xb5;
    *(uint8_t*)0x7fff001fee5c = 0x9d;
    *(uint8_t*)0x7fff001fee5b = 0x3a;
    *(uint8_t*)0x7fff001fee5a = 0x7a;
    *(uint8_t*)0x7fff001fee59 = 0x10;
    *(uint64_t*)0x7fff001fee58 = v11911;

    // 0x181381341: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fee4f = 0x43;
    *(uint8_t*)0x7fff001fee4e = 0x3f;
    *(uint8_t*)0x7fff001fee4d = 0xb5;
    *(uint8_t*)0x7fff001fee4c = 0x9d;
    *(uint8_t*)0x7fff001fee4b = 0x3a;
    *(uint8_t*)0x7fff001fee4a = 0x7a;
    *(uint8_t*)0x7fff001fee49 = 0x10;
    *(uint64_t*)0x7fff001fee48 = v11975;

    // 0x181381380: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fee57 = 0x43;
    *(uint8_t*)0x7fff001fee56 = 0x3f;
    *(uint8_t*)0x7fff001fee55 = 0xb5;
    *(uint8_t*)0x7fff001fee54 = 0x9d;
    *(uint8_t*)0x7fff001fee53 = 0x3a;
    *(uint8_t*)0x7fff001fee52 = 0x7a;
    *(uint8_t*)0x7fff001fee51 = 0x10;
    *(uint64_t*)0x7fff001fee50 = v12039;

    // 0x1813813bd: cmp r15, r8
    *(bytes<0>*)<sym> = 0x9f5e08b1bc8cf4ee;

    // 0x18138141b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001feee8 = v12192;

    // 0x181381438: cmp r15, r9
    *(bytes<0>*)<sym> = 0x4f63f4a8df4626d;

    // 0x18138143b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fef0e = 0x0;

    // 0x181381449: cmp r15, r9
    *(bytes<0>*)<sym> = 0x4f63f4a8df4626e;

    // 0x1813814b1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001feef0 = v12207;

    // 0x1813814b8: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001feee0 = v12381;

    // 0x18138153b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fee67 = 0x43;
    *(uint8_t*)0x7fff001fee66 = 0x3f;
    *(uint8_t*)0x7fff001fee65 = 0xb5;
    *(uint8_t*)0x7fff001fee64 = 0x9d;
    *(uint8_t*)0x7fff001fee63 = 0x3a;
    *(uint8_t*)0x7fff001fee62 = 0x7a;
    *(uint8_t*)0x7fff001fee61 = 0x10;
    *(uint64_t*)0x7fff001fee60 = v12124;

    // 0x1813815e1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xac4a9c80b03a29cd;

    // 0x1813816a2: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xef;
    *(uint64_t*)0x7fff001fee78 = v11229;

    // 0x1813816ba: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v12992;

    // 0x1813816d3: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v12661;

    // 0x18138171f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6190bdfe709365bf;

    // 0x181381733: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v13120;

    // 0x18138176a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001feeef = 0x9d;
    *(uint8_t*)0x7fff001feeee = 0x43;
    *(uint8_t*)0x7fff001feeed = 0x77;
    *(uint8_t*)0x7fff001feeec = 0x12;
    *(uint8_t*)0x7fff001feeeb = 0x1e;
    *(uint8_t*)0x7fff001feeea = 0xc3;
    *(uint8_t*)0x7fff001feee9 = 0x5f;
    *(uint64_t*)0x7fff001feee8 = v13198;

    // 0x181381833: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v13434;

    // 0x18138183d: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fef0f = 0x8a;

    // 0x181381843: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001feecf = 0x4a;
    *(uint8_t*)0x7fff001feece = 0x76;
    *(uint8_t*)0x7fff001feecd = 0xa7;
    *(uint8_t*)0x7fff001feecc = 0xcf;
    *(uint8_t*)0x7fff001feecb = 0xfb;
    *(uint8_t*)0x7fff001feeca = 0xe1;
    *(uint8_t*)0x7fff001feec9 = 0x1;
    *(uint64_t*)0x7fff001feec8 = v11375;

    // 0x181381861: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v13502;

    // 0x18138186f: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001fee87 = 0xfe;
    *(uint8_t*)0x7fff001fee86 = 0x3f;
    *(uint8_t*)0x7fff001fee85 = 0xff;
    *(uint8_t*)0x7fff001fee84 = 0x5f;
    *(uint8_t*)0x7fff001fee83 = 0xf7;
    *(uint8_t*)0x7fff001fee82 = 0x1d;
    *(uint8_t*)0x7fff001fee81 = 0x5e;
    *(uint64_t*)0x7fff001fee80 = v13519;

    // 0x1813818ac: mov dword ptr [rcx + rdi], r8d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x1813818ca: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001feee7 = 0xf9;
    *(uint8_t*)0x7fff001feee6 = 0x41;
    *(uint8_t*)0x7fff001feee5 = 0xfe;
    *(uint8_t*)0x7fff001feee4 = 0x9a;
    *(uint8_t*)0x7fff001feee3 = 0x18;
    *(uint8_t*)0x7fff001feee2 = 0xa8;
    *(uint8_t*)0x7fff001feee1 = 0xf8;
    *(uint64_t*)0x7fff001feee0 = v13617;

    // 0x1813818df: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fef00 = v13641;

    // 0x181381964: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x3e;
    *(uint8_t*)0x7fff001feeae = 0x60;
    *(uint8_t*)0x7fff001feead = 0x26;
    *(uint8_t*)0x7fff001feeac = 0xf7;
    *(uint8_t*)0x7fff001feeab = 0x3a;
    *(uint8_t*)0x7fff001feeaa = 0xa4;
    *(uint8_t*)0x7fff001feea9 = 0xaf;
    *(uint64_t*)0x7fff001feea8 = v13802;

    // 0x1813819ce: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbea3b315bb7ee051;

    // 0x181381a13: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xceeb38a467c1e3ac;

    // 0x181381a53: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc1173d4d0636b375;

    // 0x181381ad1: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001feef7 = 0x80;
    *(uint8_t*)0x7fff001feef6 = 0x50;
    *(uint8_t*)0x7fff001feef5 = 0x47;
    *(uint8_t*)0x7fff001feef4 = 0x58;
    *(uint8_t*)0x7fff001feef3 = 0xa6;
    *(uint8_t*)0x7fff001feef2 = 0x8f;
    *(uint8_t*)0x7fff001feef1 = 0x7e;
    *(uint64_t*)0x7fff001feef0 = v14258;

    // 0x181381b02: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v14279;

    // 0x181381b10: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v14347;

    // 0x181381b1a: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v14110;

    // 0x181381b24: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v13912;

    // 0x181381bfa: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fef2f = 0x80;
    *(uint8_t*)0x7fff001fef2e = 0x50;
    *(uint8_t*)0x7fff001fef2d = 0x47;
    *(uint8_t*)0x7fff001fef2c = 0x58;
    *(uint8_t*)0x7fff001fef2b = 0xa6;
    *(uint8_t*)0x7fff001fef2a = 0x8f;
    *(uint8_t*)0x7fff001fef29 = 0x7e;
    *(uint64_t*)0x7fff001fef28 = v14589;

    // 0x181381c02: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14602;

    // 0x181381c07: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fef67 = t403;
    *(uint8_t*)0x7fff001fef66 = t404;
    *(uint8_t*)0x7fff001fef65 = t405;
    *(uint8_t*)0x7fff001fef64 = t406;
    *(uint8_t*)0x7fff001fef63 = t407;
    *(uint8_t*)0x7fff001fef62 = t408;
    *(uint8_t*)0x7fff001fef61 = t409;
    *(uint64_t*)0x7fff001fef60 = v14413;

    // 0x181381c0c: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001fefa7 = t410;
    *(uint8_t*)0x7fff001fefa6 = t411;
    *(uint8_t*)0x7fff001fefa5 = t412;
    *(uint8_t*)0x7fff001fefa4 = t413;
    *(uint8_t*)0x7fff001fefa3 = t414;
    *(uint8_t*)0x7fff001fefa2 = t415;
    *(uint8_t*)0x7fff001fefa1 = t416;
    *(uint64_t*)0x7fff001fefa0 = v14509;

    // 0x181381c11: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fefaf = t417;
    *(uint8_t*)0x7fff001fefae = t418;
    *(uint8_t*)0x7fff001fefad = t419;
    *(uint8_t*)0x7fff001fefac = t420;
    *(uint8_t*)0x7fff001fefab = t421;
    *(uint8_t*)0x7fff001fefaa = t422;
    *(uint8_t*)0x7fff001fefa9 = t423;
    *(uint64_t*)0x7fff001fefa8 = v14529;

    // 0x181381c19: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14549;

    // 0x181381c36: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v14688;

    // 0x181381c56: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v14723;

    // 0x181381c76: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v14758;

    // 0x181381c93: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v14793;

    // 0x181381cb4: test bl, bl
    *(bytes<0>*)<sym> = 0x5;

    // 0x181381cbe: cmp dil, bl
    *(bytes<0>*)<sym> = 0xfb;

    // 0x181381cc5: mov edx, r9d
    *(bytes<0>*)<sym> = t424;

    // 0x181381ccb: mov r14d, edx
    *(bytes<0>*)<sym> = t425;

    // 0x181381ce9: cmp r14b, r9b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x181381cf9: test r9b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x181381d6d: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v15117;

    // 0x181381d8d: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v15152;

    // 0x181381dae: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v15183;

    // 0x181381dd1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff0c7 = 0x43;
    *(uint8_t*)0x7fff001ff0c6 = 0x3f;
    *(uint8_t*)0x7fff001ff0c5 = 0xb5;
    *(uint8_t*)0x7fff001ff0c4 = 0x9d;
    *(uint8_t*)0x7fff001ff0c3 = 0x3a;
    *(uint8_t*)0x7fff001ff0c2 = 0x7a;
    *(uint8_t*)0x7fff001ff0c1 = 0x10;
    *(uint64_t*)0x7fff001ff0c0 = v15218;

    // 0x181381e2e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0cf = 0xc1;
    *(uint8_t*)0x7fff001ff0ce = 0x40;
    *(uint8_t*)0x7fff001ff0cd = 0x59;
    *(uint8_t*)0x7fff001ff0cc = 0x65;
    *(uint8_t*)0x7fff001ff0cb = 0x45;
    *(uint8_t*)0x7fff001ff0ca = 0x85;
    *(uint8_t*)0x7fff001ff0c9 = 0xf4;
    *(uint64_t*)0x7fff001ff0c8 = v15320;

    // 0x181381e4e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x1;
    *(uint8_t*)0x7fff001ff0d3 = 0x80;
    *(uint8_t*)0x7fff001ff0d2 = 0x3d;
    *(uint8_t*)0x7fff001ff0d1 = 0xf7;
    *(uint64_t*)0x7fff001ff0d0 = v15351;

    // 0x180398d1b: call 0x180390039
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x80;
    *(uint8_t*)0x7fff001fef22 = 0x39;
    *(uint8_t*)0x7fff001fef21 = 0x8d;
    *(uint64_t*)0x7fff001fef20 = 0x180398d20;
```
