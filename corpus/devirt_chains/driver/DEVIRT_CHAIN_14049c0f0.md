# Devirtualized pseudocode — chain driver_14049c0f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049c0f0` |
| seed | `0x2a108bffa44841e0` |
| insns_emulated | `4000` |
| expected_insns | `1206` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1558` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1135 |
| raw mem_writes | 6712 |
| stmts after lifting | 7847 |
| constant-only writes before fold | 6982 |
| constant-only writes after fold  | 6982 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6257 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff070
   rdx = 0x120089
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x155a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3324 - v3033)
    t3 = (v3326 + v3317)
    t4 = (v3342 + v3334)
    t5 = (v3511 - v3033)
    t6 = (v4421 - v4423)
    t7 = (v4425 + v4414)
    t8 = (v4441 - v4423)
    t9 = (v4433 - v4453)
   t10 = (v4465 + v4457)
   t11 = (v4443 - v4453)
   t12 = (v4453 + v4423)
   t13 = (v6231 ^ v6227)
   t14 = (v6233 * v6227)
   t15 = (v6244 >> 0x3c)
   t16 = (v6272 >> 0x20)
   t17 = zext<?>(v6283)
   t18 = (v6276 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
   t19 = (v6286 ^ v6240)
   t20 = (v6302 ^ v6300)
   t21 = (v6306 * v6300)
   t22 = (v6317 >> 0x3c)
   t23 = (v6326 >> 0x20)
   t24 = zext<?>(v6337)
   t25 = (v6330 >> (zext<64>(extract<7:0>(v6319)) & 0x3f))
   t26 = (v6293 * v6227)
   t27 = (v6340 ^ v6313)
   t28 = (v6351 * v6300)
   t29 = (v6347 ^ v6358)
   t30 = concat(0x0, ((v6438 == 1) ? 0x1 : 0x0))
   t31 = (v6444 ^ v6442)
   t32 = (v6448 * v6442)
   t33 = (v6459 >> 0x3c)
   t34 = (v6468 >> 0x20)
   t35 = zext<?>(v6479)
   t36 = (v6472 >> (zext<64>(extract<7:0>(v6461)) & 0x3f))
   t37 = (v6482 ^ v6455)
   t38 = (v6496 * v6442)
   t39 = (v6503 ^ v6358)
   t40 = concat(0x0, ((v6529 == 1) ? 0x1 : 0x0))
   t41 = (v6535 ^ v6533)
   t42 = (v6537 * v6533)
   t43 = (v6548 >> 0x3c)
   t44 = (v6557 >> 0x20)
   t45 = zext<?>(v6568)
   t46 = (v6561 >> (zext<64>(extract<7:0>(v6550)) & 0x3f))
   t47 = (v6571 ^ v6544)
   t48 = (v6578 * v6533)
   t49 = (v6585 ^ v6358)
   t50 = concat(0x0, ((v6604 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v6610)
   t52 = (v6629 ^ v6627)
   t53 = (v6631 * v6627)
   t54 = (v6642 >> 0x3c)
   t55 = (v6651 >> 0x20)
   t56 = zext<?>(v6662)
   t57 = (v6655 >> (zext<64>(extract<7:0>(v6644)) & 0x3f))
   t58 = (v6665 ^ v6638)
   t59 = (v6672 * v6627)
   t60 = (v6679 ^ v6358)
   t61 = (v6683 - v5636)
   t62 = (v6722 + v6714)
   t63 = (v6802 - v6804)
   t64 = (v6837 - v6820)
   t65 = (v6794 + v6858)
   t66 = (v6806 - v6878)
   t67 = (v6874 + v6820)
   t68 = -(v6894)
   t69 = (v6992 - v6894)
   t70 = (v7108 - v6990)
   t71 = (v7177 - v7167)
   t72 = (v7179 - v7167)
   t73 = (v7236 - v7167)
   t74 = (v7266 + v7290)
   t75 = (v7345 - v7229)
   t76 = (v7366 + v7358)
   t77 = (v7403 + v7399)
   t78 = zext<?>(v7436)
   t79 = zext<?>(v7444)
   t80 = zext<?>(v7449)
   t81 = (v7458 - v6839)
   t82 = (v7460 + v7479)
   t83 = zext<?>(v7515)
   t84 = zext<?>(v7523)
   t85 = (v7434 >> 0x1c)
   t86 = zext<?>(v7556)
   t87 = zext<?>(v7559)
   t88 = concat(0x0, (((~(v7576) & ~(v7580)) == 1) ? 0x1 : 0x0))
   t89 = concat(0x0, (((~(v7593) & ~(v7597)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v7601)
   t91 = zext<?>(v7612)
   t92 = zext<?>(v7620)
   t93 = zext<?>(v7629)
   t94 = zext<?>(v7638)
   t95 = (v7630 << 0x1c)
   t96 = (v7524 | v7646)
   t97 = (v7678 >> 0x38)
   t98 = concat(0x0, (0xb | extract<7:0>(v7680)))
   t99 = concat(0x0, (((~(v7713) & ~(v7717)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v7738)
  t101 = concat(extract<63:8>(v7739), ((v7752 == 1) ? 0x1 : 0x0))
  t102 = concat(0x0, ((((~(v7576) & ~(v7580)) == 1) ? 0x1 : 0x0) & ((v7752 == 1) ? 0x1 : 0x0)))
  t103 = concat(0x0, (((((~(v7576) & ~(v7580)) == 1) ? 0x1 : 0x0) & ((v7752 == 1) ? 0x1 : 0x0)) | (((~(v7713) & ~(v7717)) == 1) ? 0x1 : 0x0)))
  t104 = concat(extract<63:8>(v7337), (((~(v7772) & ~(v7776)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v7832)
  t106 = zext<?>(v7841)
  t107 = concat(0x0, ((v7855 == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, (0xb + v7695))
  t109 = concat(0x0, ((0xb + v7695) + (((((~(v7576) & ~(v7580)) == 1) ? 0x1 : 0x0) & ((v7752 == 1) ? 0x1 : 0x0)) | (((~(v7713) & ~(v7717)) == 1) ? 0x1 : 0x0))))
  t110 = concat(0x0, ((((~(v7593) & ~(v7597)) == 1) ? 0x1 : 0x0) & ((v7855 == 1) ? 0x1 : 0x0)))
  t111 = concat(0x0, (((((~(v7593) & ~(v7597)) == 1) ? 0x1 : 0x0) & ((v7855 == 1) ? 0x1 : 0x0)) | (((~(v7772) & ~(v7776)) == 1) ? 0x1 : 0x0)))
  t112 = concat(0x0, ((((((~(v7593) & ~(v7597)) == 1) ? 0x1 : 0x0) & ((v7855 == 1) ? 0x1 : 0x0)) | (((~(v7772) & ~(v7776)) == 1) ? 0x1 : 0x0)) + (0xb | extract<7:0>(v7680))))
  t113 = concat(0x0, (((0xb + v7695) + (((((~(v7576) & ~(v7580)) == 1) ? 0x1 : 0x0) & ((v7752 == 1) ? 0x1 : 0x0)) | (((~(v7713) & ~(v7717)) == 1) ? 0x1 : 0x0))) - ((((((~(v7593) & ~(v7597)) == 1) ? 0x1 : 0x0) & ((v7855 == 1) ? 0x1 : 0x0)) | (((~(v7772) & ~(v7776)) == 1) ? 0x1 : 0x0)) + (0xb | extract<7:0>(v7680)))))
  t114 = (v7907 & v7653)
  t115 = zext<?>(v7917)
  t116 = (v7918 << 0x38)
  t117 = (v7909 | v7920)
  t118 = (v7956 * v7927)
  t119 = (v7927 + v7948)
  t120 = (v7958 + v7948)
  t121 = (v7936 + v7460)
  t122 = (v8325 - v8318)
  t123 = (v8327 + v8346)
  t124 = (v8547 - v8545)
  t125 = (v8561 - v8545)
  t126 = (v8354 + v8327)
  t127 = extract<63:56>(v2048)
  t128 = extract<55:48>(v2048)
  t129 = extract<47:40>(v2048)
  t130 = extract<39:32>(v2048)
  t131 = extract<31:24>(v2048)
  t132 = extract<23:16>(v2048)
  t133 = extract<15:8>(v2048)
  t134 = extract<63:56>(v2050)
  t135 = extract<55:48>(v2050)
  t136 = extract<47:40>(v2050)
  t137 = extract<39:32>(v2050)
  t138 = extract<31:24>(v2050)
  t139 = extract<23:16>(v2050)
  t140 = extract<15:8>(v2050)
  t141 = extract<63:56>(v2054)
  t142 = extract<55:48>(v2054)
  t143 = extract<47:40>(v2054)
  t144 = extract<39:32>(v2054)
  t145 = extract<31:24>(v2054)
  t146 = extract<23:16>(v2054)
  t147 = extract<15:8>(v2054)
  t148 = extract<63:56>(v2058)
  t149 = extract<55:48>(v2058)
  t150 = extract<47:40>(v2058)
  t151 = extract<39:32>(v2058)
  t152 = extract<31:24>(v2058)
  t153 = extract<23:16>(v2058)
  t154 = extract<15:8>(v2058)
  t155 = extract<63:56>(v2056)
  t156 = extract<55:48>(v2056)
  t157 = extract<47:40>(v2056)
  t158 = extract<39:32>(v2056)
  t159 = extract<31:24>(v2056)
  t160 = extract<23:16>(v2056)
  t161 = extract<15:8>(v2056)
  t162 = extract<63:56>(v2051)
  t163 = extract<55:48>(v2051)
  t164 = extract<47:40>(v2051)
  t165 = extract<39:32>(v2051)
  t166 = extract<31:24>(v2051)
  t167 = extract<23:16>(v2051)
  t168 = extract<15:8>(v2051)
  t169 = extract<63:56>(v2053)
  t170 = extract<55:48>(v2053)
  t171 = extract<47:40>(v2053)
  t172 = extract<39:32>(v2053)
  t173 = extract<31:24>(v2053)
  t174 = extract<23:16>(v2053)
  t175 = extract<15:8>(v2053)
  t176 = extract<63:56>(v2055)
  t177 = extract<55:48>(v2055)
  t178 = extract<47:40>(v2055)
  t179 = extract<39:32>(v2055)
  t180 = extract<31:24>(v2055)
  t181 = extract<23:16>(v2055)
  t182 = extract<15:8>(v2055)
  t183 = extract<63:56>(v2057)
  t184 = extract<55:48>(v2057)
  t185 = extract<47:40>(v2057)
  t186 = extract<39:32>(v2057)
  t187 = extract<31:24>(v2057)
  t188 = extract<23:16>(v2057)
  t189 = extract<15:8>(v2057)
  t190 = extract<63:56>(v2403)
  t191 = extract<55:48>(v2403)
  t192 = extract<47:40>(v2403)
  t193 = extract<39:32>(v2403)
  t194 = extract<31:24>(v2403)
  t195 = extract<23:16>(v2403)
  t196 = extract<15:8>(v2403)
  t197 = extract<63:56>(v2059)
  t198 = extract<55:48>(v2059)
  t199 = extract<47:40>(v2059)
  t200 = extract<39:32>(v2059)
  t201 = extract<31:24>(v2059)
  t202 = extract<23:16>(v2059)
  t203 = extract<15:8>(v2059)
  t204 = extract<63:56>(v2049)
  t205 = extract<55:48>(v2049)
  t206 = extract<47:40>(v2049)
  t207 = extract<39:32>(v2049)
  t208 = extract<31:24>(v2049)
  t209 = extract<23:16>(v2049)
  t210 = extract<15:8>(v2049)
  t211 = extract<63:56>(v2994)
  t212 = extract<55:48>(v2994)
  t213 = extract<47:40>(v2994)
  t214 = extract<39:32>(v2994)
  t215 = extract<31:24>(v2994)
  t216 = extract<23:16>(v2994)
  t217 = extract<15:8>(v2994)
  t218 = extract<63:56>(v3007)
  t219 = extract<55:48>(v3007)
  t220 = extract<47:40>(v3007)
  t221 = extract<39:32>(v3007)
  t222 = extract<31:24>(v3007)
  t223 = extract<23:16>(v3007)
  t224 = extract<15:8>(v3007)
  t225 = extract<63:56>(v3048)
  t226 = extract<55:48>(v3048)
  t227 = extract<47:40>(v3048)
  t228 = extract<39:32>(v3048)
  t229 = extract<31:24>(v3048)
  t230 = extract<23:16>(v3048)
  t231 = extract<15:8>(v3048)
  t232 = extract<63:56>(v3074)
  t233 = extract<55:48>(v3074)
  t234 = extract<47:40>(v3074)
  t235 = extract<39:32>(v3074)
  t236 = extract<31:24>(v3074)
  t237 = extract<23:16>(v3074)
  t238 = extract<15:8>(v3074)
  t239 = extract<63:56>(v3087)
  t240 = extract<55:48>(v3087)
  t241 = extract<47:40>(v3087)
  t242 = extract<39:32>(v3087)
  t243 = extract<31:24>(v3087)
  t244 = extract<23:16>(v3087)
  t245 = extract<15:8>(v3087)
  t246 = extract<63:56>(v3100)
  t247 = extract<55:48>(v3100)
  t248 = extract<47:40>(v3100)
  t249 = extract<39:32>(v3100)
  t250 = extract<31:24>(v3100)
  t251 = extract<23:16>(v3100)
  t252 = extract<15:8>(v3100)
  t253 = extract<63:56>(v3113)
  t254 = extract<55:48>(v3113)
  t255 = extract<47:40>(v3113)
  t256 = extract<39:32>(v3113)
  t257 = extract<31:24>(v3113)
  t258 = extract<23:16>(v3113)
  t259 = extract<15:8>(v3113)
  t260 = extract<63:56>(v3126)
  t261 = extract<55:48>(v3126)
  t262 = extract<47:40>(v3126)
  t263 = extract<39:32>(v3126)
  t264 = extract<31:24>(v3126)
  t265 = extract<23:16>(v3126)
  t266 = extract<15:8>(v3126)
  t267 = extract<63:56>(v3139)
  t268 = extract<55:48>(v3139)
  t269 = extract<47:40>(v3139)
  t270 = extract<39:32>(v3139)
  t271 = extract<31:24>(v3139)
  t272 = extract<23:16>(v3139)
  t273 = extract<15:8>(v3139)
  t274 = extract<63:56>(v3356)
  t275 = extract<55:48>(v3356)
  t276 = extract<47:40>(v3356)
  t277 = extract<39:32>(v3356)
  t278 = extract<31:24>(v3356)
  t279 = extract<23:16>(v3356)
  t280 = extract<15:8>(v3356)
  t281 = extract<63:56>(v3033)
  t282 = extract<55:48>(v3033)
  t283 = extract<47:40>(v3033)
  t284 = extract<39:32>(v3033)
  t285 = extract<31:24>(v3033)
  t286 = extract<23:16>(v3033)
  t287 = extract<15:8>(v3033)
  t288 = extract<63:56>(v3536)
  t289 = extract<55:48>(v3536)
  t290 = extract<47:40>(v3536)
  t291 = extract<39:32>(v3536)
  t292 = extract<31:24>(v3536)
  t293 = extract<23:16>(v3536)
  t294 = extract<15:8>(v3536)
  t295 = extract<31:0>(v6246)
  t296 = extract<31:0>(v6319)
  t297 = (v6416 - v6423)
  t298 = extract<31:0>(v6461)
  t299 = (v6507 - v6514)
  t300 = extract<31:0>(v6550)
  t301 = (v6589 - v6596)
  t302 = (extract<31:0>(v6608) & extract<31:0>(v6531))
  t303 = extract<31:0>(v6644)
  t304 = extract<63:56>(v7411)
  t305 = extract<55:48>(v7411)
  t306 = extract<47:40>(v7411)
  t307 = extract<39:32>(v7411)
  t308 = extract<31:24>(v7411)
  t309 = extract<23:16>(v7411)
  t310 = extract<15:8>(v7411)
  t311 = (0xd9c37518 | extract<31:0>(v7434))
  t312 = extract<31:0>((v7430 + v7434))
  t313 = (v7444 - v7436)
  t314 = extract<63:56>(v7460)
  t315 = extract<55:48>(v7460)
  t316 = extract<47:40>(v7460)
  t317 = extract<39:32>(v7460)
  t318 = extract<31:24>(v7460)
  t319 = extract<23:16>(v7460)
  t320 = extract<15:8>(v7460)
  t321 = (v7444 & 0xfffffff)
  t322 = (v7449 & 0xfffffff)
  t323 = extract<31:0>((v7540 + v7531))
  t324 = (0xb5a36a9d | extract<31:0>(v7531))
  t325 = (0x9c37518 - v7515)
  t326 = (v7523 - v7515)
  t327 = (v7556 + extract<31:0>(v7582))
  t328 = (v7601 & 0xfffffff)
  t329 = (v7601 - v7559)
  t330 = (v7620 - extract<31:0>(v7599))
  t331 = (0xfffffff & v7629)
  t332 = extract<63:56>(v7680)
  t333 = extract<55:48>(v7680)
  t334 = extract<47:40>(v7680)
  t335 = extract<39:32>(v7680)
  t336 = extract<31:24>(v7680)
  t337 = extract<23:16>(v7680)
  t338 = extract<15:8>(v7680)
  t339 = (0xb | extract<7:0>(v7680))
  t340 = (0x5a36a9d - v7612)
  t341 = (extract<31:0>(v7531) + extract<31:0>(v7582))
  t342 = (v7738 & 0xfffffff)
  t343 = (v7638 - v7612)
  t344 = extract<63:56>(v7100)
  t345 = extract<55:48>(v7100)
  t346 = extract<47:40>(v7100)
  t347 = extract<39:32>(v7100)
  t348 = extract<31:24>(v7100)
  t349 = extract<23:16>(v7100)
  t350 = extract<15:8>(v7100)
  t351 = extract<63:56>(v7337)
  t352 = extract<55:48>(v7337)
  t353 = extract<47:40>(v7337)
  t354 = extract<39:32>(v7337)
  t355 = extract<31:24>(v7337)
  t356 = extract<23:16>(v7337)
  t357 = extract<15:8>(v7337)
  t358 = extract<63:56>(v7817)
  t359 = extract<55:48>(v7817)
  t360 = extract<47:40>(v7817)
  t361 = extract<39:32>(v7817)
  t362 = extract<31:24>(v7817)
  t363 = extract<23:16>(v7817)
  t364 = extract<15:8>(v7817)
  t365 = (v7559 + extract<31:0>(v7599))
  t366 = -(v7832)
  t367 = (v7841 & 0xfffffff)
  t368 = (((0xb + v7695) + (((((~(v7576) & ~(v7580)) == 1) ? 0x1 : 0x0) & ((v7752 == 1) ? 0x1 : 0x0)) | (((~(v7713) & ~(v7717)) == 1) ? 0x1 : 0x0))) - ((((((~(v7593) & ~(v7597)) == 1) ? 0x1 : 0x0) & ((v7855 == 1) ? 0x1 : 0x0)) | (((~(v7772) & ~(v7776)) == 1) ? 0x1 : 0x0)) + (0xb | extract<7:0>(v7680))))
  t369 = zext<?>(v7916)
  t370 = extract<63:56>(v8301)
  t371 = extract<55:48>(v8301)
  t372 = extract<47:40>(v8301)
  t373 = extract<39:32>(v8301)
  t374 = extract<31:24>(v8301)
  t375 = extract<23:16>(v8301)
  t376 = extract<15:8>(v8301)
  t377 = extract<63:56>(v8327)
  t378 = extract<55:48>(v8327)
  t379 = extract<47:40>(v8327)
  t380 = extract<39:32>(v8327)
  t381 = extract<31:24>(v8327)
  t382 = extract<23:16>(v8327)
  t383 = extract<15:8>(v8327)
  t384 = extract<63:56>(v8615)
  t385 = extract<55:48>(v8615)
  t386 = extract<47:40>(v8615)
  t387 = extract<39:32>(v8615)
  t388 = extract<31:24>(v8615)
  t389 = extract<23:16>(v8615)
  t390 = extract<15:8>(v8615)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14142d57f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141993472: mov rbp, rsp
    rbp = v2770;

    // 0x14199347c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1419934a9: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1419934c5: mov r13, rdx
    r13 = v2827;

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
    rbx = t1;

    // 0x14199364d: sub rbx, r8
    rbx = v3261;

    // 0x141993660: add rax, r8
    rax = v3287;

    // 0x141993667: add rax, r14
    rax = v3295;

    // 0x141993677: mov rbx, rdx
    rbx = v2827;

    // 0x14199367a: sub rbx, r15
    rbx = t2;

    // 0x14199367d: add rbx, r8
    rbx = t3;

    // 0x14199368a: add r8, rbx
    r8 = t4;

    // 0x141993691: add r8, r15
    r8 = v3033;

    // 0x1419936af: mov r8, rsi
    r8 = v3211;

    // 0x1419936d6: sub r8, rbx
    r8 = v3419;

    // 0x1419936e9: add rax, rbx
    rax = v3445;

    // 0x1419936f0: add rax, r14
    rax = v3453;

    // 0x141993717: mov r8, rbx
    r8 = v3492;

    // 0x141993721: sub r8, r15
    r8 = t5;

    // 0x141993728: add r8, r15
    r8 = v3033;

    // 0x141993746: mov r8, rsi
    r8 = v3211;

    // 0x14199375d: mov r10, rdx
    r10 = v2827;

    // 0x141993763: add rax, rbx
    rax = v3592;

    // 0x14199378f: mov rax, rsi
    rax = v3211;

    // 0x1419937a9: add r8, rbx
    r8 = v3667;

    // 0x1419937d8: mov rbx, rsi
    rbx = v3211;

    // 0x1419937ff: sub rbx, r14
    rbx = v3756;

    // 0x141993812: add r8, r14
    r8 = v3782;

    // 0x141993819: add r8, r15
    r8 = v3790;

    // 0x141993860: mov rbx, rsi
    rbx = v3211;

    // 0x141993887: sub rdi, r14
    rdi = v3915;

    // 0x14199389a: add r8, r14
    r8 = v3941;

    // 0x1419938a1: add r8, rbx
    r8 = v3949;

    // 0x1419938ae: mov r15, rcx
    r15 = v2792;

    // 0x1419938f6: mov rax, qword ptr [rbp - 0x18]
    rax = v3180;

    // 0x1419938fa: imul r8, rax
    r8 = v4053;

    // 0x141993935: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2981;

    // 0x14199393d: add rdx, rbx
    rdx = v4127;

    // 0x141993940: sub r14, rbx
    r14 = v4119;

    // 0x141993959: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3061;

    // 0x1419939ba: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2938;

    // 0x1419939c1: or rdx, r9
    rdx = v4285;

    // 0x1419939c4: imul r8, rdx
    r8 = v4277;

    // 0x1419939df: mov rcx, qword ptr [rsi + rdi]
    rcx = v2899;

    // 0x1419939f7: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3035;

    // 0x141993a11: imul rdi, rdx
    rdi = v4369;

    // 0x141993a25: mov rcx, qword ptr [rcx + rsi]
    rcx = v2899;

    // 0x141993a3a: mov rsi, r13
    rsi = v4349;

    // 0x141993a3d: mov r11, qword ptr [rbp - 0x10]
    r11 = v3126;

    // 0x141993a41: sub rsi, r11
    rsi = t6;

    // 0x141993a44: add rsi, rcx
    rsi = t7;

    // 0x141993a47: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3074;

    // 0x141993a4e: sub rcx, r11
    rcx = t8;

    // 0x141993a51: mov rdi, rax
    rdi = v4061;

    // 0x141993a54: imul rdi, rcx
    rdi = v4443;

    // 0x141993a58: sub rsi, rdi
    rsi = t9;

    // 0x141993a65: add r8, rsi
    r8 = t10;

    // 0x141993a68: sub rcx, rdi
    rcx = t11;

    // 0x141993a6b: lea rsi, [rdi + r11]
    rsi = t12;

    // 0x141993a6f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2981;

    // 0x141993a77: add rsi, r8
    rsi = v4483;

    // 0x141993a7a: sub rcx, r8
    rcx = v4475;

    // 0x141993a81: mov r11, r9
    r11 = v2825;

    // 0x141993ab6: imul r9, rax
    r9 = v4554;

    // 0x141993aee: sub rcx, rsi
    rcx = v4614;

    // 0x141993b01: add r9, rsi
    r9 = v4640;

    // 0x141993b08: add r9, rdi
    r9 = v4648;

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

    // 0x141993ff2: sub rax, r13
    rax = v6201;

    // 0x14199400c: mov r11, qword ptr [rbp - 0x10]
    r11 = v3126;

    // 0x141994010: mov r10, r11
    r10 = v6229;

    // 0x141994013: xor r10, r9
    r10 = t13;

    // 0x141994016: imul r10, r9
    r10 = t14;

    // 0x14199401a: mov rdx, r10
    rdx = v6240;

    // 0x14199401d: shr rdx, 0x3c
    rdx = t15;

    // 0x141994021: mov r13, qword ptr [rbp - 0x68]
    r13 = v4777;

    // 0x14199402c: mov r14, r10
    r14 = v6240;

    // 0x141994031: shr r14, cl
    r14 = t16;

    // 0x141994034: mov ecx, edx
    rcx = t17;

    // 0x141994036: shr r14, cl
    r14 = t18;

    // 0x141994039: xor r14, r10
    r14 = t19;

    // 0x141994046: mov r15, r11
    r15 = v6229;

    // 0x141994049: mov r12, r11
    r12 = v6229;

    // 0x14199404c: xor r15, rbx
    r15 = t20;

    // 0x14199404f: imul r15, rbx
    r15 = t21;

    // 0x141994053: mov rdx, r15
    rdx = v6313;

    // 0x141994056: shr rdx, 0x3c
    rdx = t22;

    // 0x14199405a: mov r10, r15
    r10 = v6313;

    // 0x14199405f: shr r10, cl
    r10 = t23;

    // 0x141994062: mov ecx, edx
    rcx = t24;

    // 0x141994064: shr r10, cl
    r10 = t25;

    // 0x141994067: imul r14, r9
    r14 = t26;

    // 0x14199406b: xor r10, r15
    r10 = t27;

    // 0x14199406e: imul r10, rbx
    r10 = t28;

    // 0x141994076: mov r11, qword ptr [rbp - 0x50]
    r11 = v2825;

    // 0x141994080: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5820;

    // 0x14199408b: add r9, rsi
    r9 = v5636;

    // 0x1419940a6: xor r14, r10
    r14 = t29;

    // 0x1419940b8: sete bl
    rbx = t30;

    // 0x1419940c5: mov r15, r12
    r15 = v6304;

    // 0x1419940c8: mov rsi, r12
    rsi = v6304;

    // 0x1419940cb: xor r15, r14
    r15 = t31;

    // 0x1419940ce: imul r15, r14
    r15 = t32;

    // 0x1419940d2: mov rdx, r15
    rdx = v6455;

    // 0x1419940d5: shr rdx, 0x3c
    rdx = t33;

    // 0x1419940d9: mov r12, r15
    r12 = v6455;

    // 0x1419940de: shr r12, cl
    r12 = t34;

    // 0x1419940e1: mov ecx, edx
    rcx = t35;

    // 0x1419940e3: shr r12, cl
    r12 = t36;

    // 0x1419940e9: xor r12, r15
    r12 = t37;

    // 0x1419940ec: imul r12, r14
    r12 = t38;

    // 0x1419940f0: xor r12, r10
    r12 = t39;

    // 0x141994103: sete r11b
    r11 = t40;

    // 0x141994111: mov r15, rsi
    r15 = v6446;

    // 0x141994114: xor r15, r14
    r15 = t41;

    // 0x141994117: imul r15, r14
    r15 = t42;

    // 0x14199411b: mov rdx, r15
    rdx = v6544;

    // 0x14199411e: shr rdx, 0x3c
    rdx = t43;

    // 0x141994122: mov r12, r15
    r12 = v6544;

    // 0x141994127: shr r12, cl
    r12 = t44;

    // 0x14199412a: mov ecx, edx
    rcx = t45;

    // 0x14199412c: shr r12, cl
    r12 = t46;

    // 0x14199412f: xor r12, r15
    r12 = t47;

    // 0x141994132: imul r12, r14
    r12 = t48;

    // 0x141994136: xor r12, r10
    r12 = t49;

    // 0x14199414b: sete cl
    rcx = t50;

    // 0x14199414e: and ecx, r11d
    rcx = t51;

    // 0x141994153: mov r15, rcx
    r15 = v6618;

    // 0x141994160: mov rbx, rsi
    rbx = v6446;

    // 0x141994163: xor rbx, r11
    rbx = t52;

    // 0x141994166: imul rbx, r11
    rbx = t53;

    // 0x14199416a: mov rdx, rbx
    rdx = v6638;

    // 0x14199416d: shr rdx, 0x3c
    rdx = t54;

    // 0x141994171: mov r14, rbx
    r14 = v6638;

    // 0x141994176: shr r14, cl
    r14 = t55;

    // 0x141994179: mov ecx, edx
    rcx = t56;

    // 0x14199417b: shr r14, cl
    r14 = t57;

    // 0x14199417e: xor r14, rbx
    r14 = t58;

    // 0x141994181: imul r14, r11
    r14 = t59;

    // 0x141994185: xor r14, r10
    r14 = t60;

    // 0x141994188: sub r14, qword ptr [rbp - 0x18]
    r14 = t61;

    // 0x14199418c: sub r14, r8
    r14 = v6690;

    // 0x14199418f: sub r14, rdi
    r14 = v6698;

    // 0x141994192: sub r14, r13
    r14 = v6706;

    // 0x14199419f: add rax, r14
    rax = t62;

    // 0x1419941a9: add r9, r13
    r9 = v6732;

    // 0x1419941bd: add rcx, rax
    rcx = v6750;

    // 0x1419941ce: mov r8, qword ptr [rbp - 0x68]
    r8 = v4777;

    // 0x1419941e2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2994;

    // 0x1419941e6: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3087;

    // 0x1419941ed: sub rdi, rsi
    rdi = t63;

    // 0x1419941f0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5164;

    // 0x1419941f8: add rsi, rcx
    rsi = v6804;

    // 0x141994208: mov rax, qword ptr [rbp - 0x100]
    rax = v3590;

    // 0x141994216: sub rax, rsi
    rax = t64;

    // 0x141994219: add rdx, rax
    rdx = t65;

    // 0x14199421c: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v6866;

    // 0x141994224: add rcx, rdx
    rcx = v6874;

    // 0x141994227: sub rdi, rcx
    rdi = t66;

    // 0x14199422a: add rdx, rsi
    rdx = t67;

    // 0x14199422d: mov rax, rdi
    rax = v6886;

    // 0x141994230: mov r11, qword ptr [rbp - 0x48]
    r11 = v5570;

    // 0x14199423b: mov r13, r8
    r13 = v6783;

    // 0x141994244: mov r8, qword ptr [rbp - 0x28]
    r8 = v4399;

    // 0x141994259: sub r8, rdx
    r8 = t68;

    // 0x14199425c: sub r8, rax
    r8 = v6944;

    // 0x14199425f: mov r10, qword ptr [rbp - 0x90]
    r10 = v5807;

    // 0x14199426a: sub rcx, rdx
    rcx = t68;

    // 0x14199426d: sub rcx, rax
    rcx = v6966;

    // 0x141994270: sub rcx, r8
    rcx = v6974;

    // 0x141994273: mov r9, qword ptr [rbp - 0x58]
    r9 = v3100;

    // 0x141994277: mov rsi, r9
    rsi = v6990;

    // 0x14199427a: sub rsi, rdx
    rsi = t69;

    // 0x14199427d: sub rsi, rax
    rsi = v6994;

    // 0x141994280: sub rsi, r8
    rsi = v7002;

    // 0x141994283: add r8, rax
    r8 = v6906;

    // 0x141994286: mov rax, rdi
    rax = v6886;

    // 0x141994289: sub rax, r8
    rax = v7026;

    // 0x14199428c: add r8, rdx
    r8 = v6894;

    // 0x14199428f: mov r14, qword ptr [rbp - 0x88]
    r14 = v6141;

    // 0x14199429a: sub rsi, rcx
    rsi = v7010;

    // 0x14199429d: sub rax, rcx
    rax = v7028;

    // 0x1419942a0: add r8, rcx
    r8 = v7036;

    // 0x1419942a3: mov r12, qword ptr [rbp - 0x20]
    r12 = v6399;

    // 0x1419942ab: sub rax, rsi
    rax = v7058;

    // 0x1419942ae: add r8, rsi
    r8 = v7066;

    // 0x1419942b5: add r8, rax
    r8 = v7088;

    // 0x1419942b8: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3007;

    // 0x1419942bc: sub rdi, r9
    rdi = t70;

    // 0x1419942cf: or rcx, r11
    rcx = v6904;

    // 0x1419942da: add r9, rcx
    r9 = v6990;

    // 0x1419942e7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3020;

    // 0x1419942ef: sub rbx, r9
    rbx = t71;

    // 0x1419942f6: add rcx, rbx
    rcx = v7191;

    // 0x1419942f9: sub rdi, rcx
    rdi = v7110;

    // 0x1419942fc: sub rsi, r9
    rsi = t72;

    // 0x1419942ff: sub rsi, rbx
    rsi = v7211;

    // 0x14199430f: mov rcx, r11
    rcx = v7229;

    // 0x141994312: sub rcx, r9
    rcx = t73;

    // 0x141994315: sub rcx, rbx
    rcx = v7238;

    // 0x141994318: add rbx, r9
    rbx = v7167;

    // 0x14199431f: sub rcx, rsi
    rcx = v7246;

    // 0x141994322: sub rdi, rsi
    rdi = v7203;

    // 0x141994325: add rbx, rsi
    rbx = v7254;

    // 0x141994332: add rcx, r9
    rcx = t74;

    // 0x141994339: mov rsi, rdi
    rsi = v7274;

    // 0x14199433c: sub rsi, rcx
    rsi = v7304;

    // 0x14199433f: add rbx, rcx
    rbx = v7282;

    // 0x14199434a: add rbx, rsi
    rbx = v7314;

    // 0x14199434d: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3033;

    // 0x141994358: sub rsi, r11
    rsi = t75;

    // 0x141994365: add rcx, rsi
    rcx = t76;

    // 0x141994371: or rax, r15
    rax = v7385;

    // 0x141994374: imul rax, rcx
    rax = v7368;

    // 0x14199437b: add r9, rax
    r9 = t77;

    // 0x141994382: mov r12, qword ptr [rbp - 0x28]
    r12 = v4399;

    // 0x141994389: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3126;

    // 0x14199438d: or eax, edi
    rax = t78;

    // 0x14199438f: lea r13d, [r12 + rdi]
    r13 = t79;

    // 0x141994393: mov r10d, r13d
    r10 = t79;

    // 0x141994396: sub r13d, eax
    r13 = t80;

    // 0x141994399: mov rax, qword ptr [rbp - 0x78]
    rax = v3048;

    // 0x14199439d: sub rax, qword ptr [rbp - 0x38]
    rax = t81;

    // 0x1419943af: add rax, r11
    rax = t82;

    // 0x1419943c7: and r10d, r9d
    r10 = t83;

    // 0x1419943ca: and r13d, r9d
    r13 = t84;

    // 0x1419943cd: shr rdi, 0x1c
    rdi = t85;

    // 0x1419943d1: mov rcx, r12
    rcx = v7430;

    // 0x1419943de: lea r14d, [rcx + rdi]
    r14 = t86;

    // 0x1419943e2: or ecx, edi
    rcx = t87;

    // 0x1419943e9: seta sil
    rsi = t88;

    // 0x1419943f2: seta dl
    rdx = t89;

    // 0x1419943f5: add r14d, esi
    r14 = t90;

    // 0x1419943f8: mov r10d, r14d
    r10 = t90;

    // 0x1419943fb: and r10d, r9d
    r10 = t91;

    // 0x1419943fe: sub r14d, ecx
    r14 = t92;

    // 0x141994401: sub r14d, edx
    r14 = t93;

    // 0x141994404: and r9d, r14d
    r9 = t94;

    // 0x141994407: shl r14, 0x1c
    r14 = t95;

    // 0x14199440b: or r13, r14
    r13 = t96;

    // 0x141994416: mov r14, qword ptr [rbp - 0x10]
    r14 = v3126;

    // 0x14199441a: shr r14, 0x38
    r14 = t97;

    // 0x141994425: or al, r14b
    rax = t98;

    // 0x14199442e: seta al
    rax = t99;

    // 0x14199443b: mov r15, qword ptr [rbp - 0x110]
    r15 = v4660;

    // 0x141994442: mov r14, qword ptr [rbp - 0x108]
    r14 = v4730;

    // 0x14199444d: add edi, esi
    rdi = t100;

    // 0x141994455: sete dil
    rdi = t101;

    // 0x141994459: and sil, dil
    rsi = t102;

    // 0x14199445c: or sil, al
    rsi = t103;

    // 0x141994462: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x141994469: mov r10, qword ptr [rbp - 0x18]
    r10 = v6762;

    // 0x141994478: seta bl
    rbx = t104;

    // 0x14199447b: mov r8, qword ptr [rbp - 0x60]
    r8 = v7411;

    // 0x141994483: mov r8, rdi
    r8 = v7778;

    // 0x141994486: add ecx, edx
    rcx = t105;

    // 0x141994488: neg ecx
    rcx = t106;

    // 0x141994490: sete al
    rax = t107;

    // 0x141994493: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7660;

    // 0x141994497: add dil, byte ptr [rbp - 0x10]
    rdi = t108;

    // 0x14199449b: add dil, sil
    rdi = t109;

    // 0x14199449e: and dl, al
    rdx = t110;

    // 0x1419944a0: or dl, bl
    rdx = t111;

    // 0x1419944a2: add dl, byte ptr [rbp - 1]
    rdx = t112;

    // 0x1419944a5: sub dil, dl
    rdi = t113;

    // 0x1419944b2: and rcx, r13
    rcx = t114;

    // 0x1419944b5: movzx eax, dil
    rax = t115;

    // 0x1419944b9: shl rax, 0x38
    rax = t116;

    // 0x1419944bd: or rcx, rax
    rcx = t117;

    // 0x1419944c0: mov r9, qword ptr [rbp - 0x58]
    r9 = v7489;

    // 0x1419944c4: sub r11, r9
    r11 = v7479;

    // 0x1419944c7: mov rdx, r11
    rdx = v7936;

    // 0x1419944ca: mov r10, qword ptr [rbp - 0x38]
    r10 = v6839;

    // 0x1419944db: imul rax, rcx
    rax = t118;

    // 0x1419944df: add rcx, rdx
    rcx = t119;

    // 0x1419944e2: add rax, rdx
    rax = t120;

    // 0x1419944e5: mov r15, qword ptr [rbp - 0x90]
    r15 = v5807;

    // 0x1419944f0: sub rax, rcx
    rax = v7970;

    // 0x1419944f3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6141;

    // 0x1419944fe: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7229;

    // 0x141994505: sub rdx, r9
    rdx = v8000;

    // 0x141994508: sub rdx, rcx
    rdx = v8008;

    // 0x14199450b: sub rdx, rax
    rdx = v8016;

    // 0x14199451b: add r11, qword ptr [rbp - 0x78]
    r11 = t121;

    // 0x14199451f: mov rdx, r9
    rdx = v7934;

    // 0x141994522: add rdx, r10
    rdx = v7946;

    // 0x141994525: sub r11, rcx
    r11 = v8042;

    // 0x141994528: add rdx, rcx
    rdx = v8052;

    // 0x14199452b: sub r11, rax
    r11 = v8060;

    // 0x14199452e: add rdx, rax
    rdx = v8068;

    // 0x141994531: mov r10, qword ptr [rbp - 0x20]
    r10 = v6399;

    // 0x141994539: sub r11, rsi
    r11 = v8076;

    // 0x14199453c: add rdx, rsi
    rdx = v8084;

    // 0x14199454c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6625;

    // 0x141994554: add rax, r11
    rax = v8116;

    // 0x14199455e: mov rax, rdi
    rax = v7992;

    // 0x141994561: mov r11, rdi
    r11 = v7992;

    // 0x141994564: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3061;

    // 0x14199458b: add rcx, rsi
    rcx = v8153;

    // 0x14199458e: mov rax, qword ptr [rbp - 0x138]
    rax = v3492;

    // 0x141994595: sub rax, rsi
    rax = v8179;

    // 0x141994598: add rax, rdx
    rax = v8181;

    // 0x14199459f: add rcx, rax
    rcx = v8197;

    // 0x1419945a2: sub rdx, rax
    rdx = v8167;

    // 0x1419945a9: add rdx, rcx
    rdx = v8201;

    // 0x1419945b3: mov rax, qword ptr [rbp - 0xc0]
    rax = v2938;

    // 0x1419945ba: or rax, r10
    rax = v8240;

    // 0x1419945bd: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5866;

    // 0x1419945c7: mov rax, qword ptr [rbp - 0xe8]
    rax = v5974;

    // 0x1419945d5: or rax, rcx
    rax = v8260;

    // 0x1419945d8: or rax, rbx
    rax = v8267;

    // 0x1419945db: mov r10, rbx
    r10 = v8124;

    // 0x1419945de: mov rcx, rax
    rcx = v8274;

    // 0x1419945eb: imul rax, rcx
    rax = v8285;

    // 0x1419945fc: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v3074;

    // 0x141994619: mov rax, qword ptr [rbp - 0x80]
    rax = v3139;

    // 0x14199461d: sub rax, rcx
    rax = t122;

    // 0x14199462e: lea rsi, [rax + rdx]
    rsi = t123;

    // 0x141994637: sub rdx, rsi
    rdx = v8346;

    // 0x14199463a: mov r8, rdx
    r8 = v8354;

    // 0x14199464a: mov rax, qword ptr [rbp - 0x118]
    rax = v4753;

    // 0x141994655: lea r13, [r8 + rax]
    r13 = v8364;

    // 0x141994659: add rdi, r8
    rdi = v8364;

    // 0x14199465c: mov rax, qword ptr [rbp - 0xf8]
    rax = v6170;

    // 0x141994690: add rax, rbx
    rax = v8416;

    // 0x141994693: imul rax, qword ptr [rbp - 0xa0]
    rax = v8418;

    // 0x1419946b8: sub rdi, r13
    rdi = v8382;

    // 0x1419946c7: sub rbx, r14
    rbx = v8441;

    // 0x1419946db: sub rbx, r12
    rbx = v8494;

    // 0x1419946ef: or r11, r15
    r11 = v7978;

    // 0x1419946f2: mov rax, qword ptr [rbp - 0x148]
    rax = v3113;

    // 0x1419946f9: mov r15, qword ptr [rbp - 0x130]
    r15 = v4327;

    // 0x141994700: sub r15, rax
    r15 = t124;

    // 0x141994707: mov r15, qword ptr [rbp - 0x140]
    r15 = v2891;

    // 0x14199470e: sub r15, rax
    r15 = t125;

    // 0x141994711: sub r15, r11
    r15 = v8563;

    // 0x141994714: mov r8, qword ptr [rbp - 0x20]
    r8 = v6399;

    // 0x14199471c: add r15, r11
    r15 = v8557;

    // 0x14199471f: add rax, r15
    rax = v8545;

    // 0x141994725: mov r11, r10
    r11 = v8281;

    // 0x14199472c: add r15, rax
    r15 = v8593;

    // 0x14199472f: mov r10, qword ptr [rbp - 0x98]
    r10 = v2673;

    // 0x14199473d: add rsi, rcx
    rsi = v8318;

    // 0x141994740: mov rax, qword ptr [rbp - 0x30]
    rax = v7229;

    // 0x141994747: sub rax, r13
    rax = v8646;

    // 0x14199474a: sub rax, rdi
    rax = v8654;

    // 0x14199475a: add rdx, qword ptr [rbp - 0x80]
    rdx = t126;

    // 0x14199475e: sub rdx, r13
    rdx = v8680;

    // 0x141994761: add rsi, r13
    rsi = v8636;

    // 0x141994764: sub rdx, rdi
    rdx = v8688;

    // 0x141994767: add rsi, rdi
    rsi = v8696;

    // 0x14199476e: sub rdx, rcx
    rdx = v8704;

    // 0x141994771: add rsi, rcx
    rsi = v8712;

    // 0x141994785: add rcx, rdx
    rcx = v8742;

    // 0x14199478f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5044;

    // 0x1419947aa: add rax, qword ptr [rbp - 0x28]
    rax = v8785;

    // 0x1419947c4: sub rbx, r9
    rbx = v8516;

    // 0x1419947d8: sub rbx, rcx
    rbx = v8818;

    // 0x1419947ec: add rax, qword ptr [rbp - 0xb8]
    rax = v3035;

    // 0x1419947f7: add rax, r14
    rax = v8870;

    // 0x1419947fa: add rax, r12
    rax = v8878;

    // 0x1419947fd: add rax, r9
    rax = v8886;

    // 0x141994800: add rax, rcx
    rax = v8894;

    // 0x141994803: add rax, rdx
    rax = v8902;

    // 0x141994817: mov r12, r10
    r12 = v8623;

    // 0x141994821: pop rbp
    rbp = v2057;

    // 0x1403f26e2: mov rsp, r12
    rsp = v8936;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7100;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7337;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7817;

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
    r9 = v8130;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8221;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8301;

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
    rbx = v8615;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8754;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f26f2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t127;
    *(uint8_t*)0x7fff001fee4e = t128;
    *(uint8_t*)0x7fff001fee4d = t129;
    *(uint8_t*)0x7fff001fee4c = t130;
    *(uint8_t*)0x7fff001fee4b = t131;
    *(uint8_t*)0x7fff001fee4a = t132;
    *(uint8_t*)0x7fff001fee49 = t133;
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
    *(uint8_t*)0x7fff001fee77 = t134;
    *(uint8_t*)0x7fff001fee76 = t135;
    *(uint8_t*)0x7fff001fee75 = t136;
    *(uint8_t*)0x7fff001fee74 = t137;
    *(uint8_t*)0x7fff001fee73 = t138;
    *(uint8_t*)0x7fff001fee72 = t139;
    *(uint8_t*)0x7fff001fee71 = t140;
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
    *(uint8_t*)0x7fff001fee97 = t141;
    *(uint8_t*)0x7fff001fee96 = t142;
    *(uint8_t*)0x7fff001fee95 = t143;
    *(uint8_t*)0x7fff001fee94 = t144;
    *(uint8_t*)0x7fff001fee93 = t145;
    *(uint8_t*)0x7fff001fee92 = t146;
    *(uint8_t*)0x7fff001fee91 = t147;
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
    *(uint8_t*)0x7fff001feecf = t148;
    *(uint8_t*)0x7fff001feece = t149;
    *(uint8_t*)0x7fff001feecd = t150;
    *(uint8_t*)0x7fff001feecc = t151;
    *(uint8_t*)0x7fff001feecb = t152;
    *(uint8_t*)0x7fff001feeca = t153;
    *(uint8_t*)0x7fff001feec9 = t154;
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
    *(uint8_t*)0x7fff001fee27 = t155;
    *(uint8_t*)0x7fff001fee26 = t156;
    *(uint8_t*)0x7fff001fee25 = t157;
    *(uint8_t*)0x7fff001fee24 = t158;
    *(uint8_t*)0x7fff001fee23 = t159;
    *(uint8_t*)0x7fff001fee22 = t160;
    *(uint8_t*)0x7fff001fee21 = t161;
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
    *(uint8_t*)0x7fff001fef2f = t162;
    *(uint8_t*)0x7fff001fef2e = t163;
    *(uint8_t*)0x7fff001fef2d = t164;
    *(uint8_t*)0x7fff001fef2c = t165;
    *(uint8_t*)0x7fff001fef2b = t166;
    *(uint8_t*)0x7fff001fef2a = t167;
    *(uint8_t*)0x7fff001fef29 = t168;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t169;
    *(uint8_t*)0x7fff001fef3e = t170;
    *(uint8_t*)0x7fff001fef3d = t171;
    *(uint8_t*)0x7fff001fef3c = t172;
    *(uint8_t*)0x7fff001fef3b = t173;
    *(uint8_t*)0x7fff001fef3a = t174;
    *(uint8_t*)0x7fff001fef39 = t175;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t176;
    *(uint8_t*)0x7fff001fef46 = t177;
    *(uint8_t*)0x7fff001fef45 = t178;
    *(uint8_t*)0x7fff001fef44 = t179;
    *(uint8_t*)0x7fff001fef43 = t180;
    *(uint8_t*)0x7fff001fef42 = t181;
    *(uint8_t*)0x7fff001fef41 = t182;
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
    *(uint8_t*)0x7fff001fef67 = t183;
    *(uint8_t*)0x7fff001fef66 = t184;
    *(uint8_t*)0x7fff001fef65 = t185;
    *(uint8_t*)0x7fff001fef64 = t186;
    *(uint8_t*)0x7fff001fef63 = t187;
    *(uint8_t*)0x7fff001fef62 = t188;
    *(uint8_t*)0x7fff001fef61 = t189;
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
    *(uint8_t*)0x7fff001fef97 = t190;
    *(uint8_t*)0x7fff001fef96 = t191;
    *(uint8_t*)0x7fff001fef95 = t192;
    *(uint8_t*)0x7fff001fef94 = t193;
    *(uint8_t*)0x7fff001fef93 = t194;
    *(uint8_t*)0x7fff001fef92 = t195;
    *(uint8_t*)0x7fff001fef91 = t196;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t197;
    *(uint8_t*)0x7fff001fef9e = t198;
    *(uint8_t*)0x7fff001fef9d = t199;
    *(uint8_t*)0x7fff001fef9c = t200;
    *(uint8_t*)0x7fff001fef9b = t201;
    *(uint8_t*)0x7fff001fef9a = t202;
    *(uint8_t*)0x7fff001fef99 = t203;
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
    *(uint8_t*)0x7fff001fefb7 = t204;
    *(uint8_t*)0x7fff001fefb6 = t205;
    *(uint8_t*)0x7fff001fefb5 = t206;
    *(uint8_t*)0x7fff001fefb4 = t207;
    *(uint8_t*)0x7fff001fefb3 = t208;
    *(uint8_t*)0x7fff001fefb2 = t209;
    *(uint8_t*)0x7fff001fefb1 = t210;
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

    // 0x14049c107: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14142d590: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14142d5a1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141993471: push rbp
    *(uint8_t*)0x7fff001fee37 = t183;
    *(uint8_t*)0x7fff001fee36 = t184;
    *(uint8_t*)0x7fff001fee35 = t185;
    *(uint8_t*)0x7fff001fee34 = t186;
    *(uint8_t*)0x7fff001fee33 = t187;
    *(uint8_t*)0x7fff001fee32 = t188;
    *(uint8_t*)0x7fff001fee31 = t189;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14199348e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe26aa81717d26a81;

    // 0x1419934a2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe26aa81717d26a82;

    // 0x1419934ff: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xb;
    *(uint8_t*)0x7fff001fecf6 = 0x5a;
    *(uint8_t*)0x7fff001fecf5 = 0x36;
    *(uint8_t*)0x7fff001fecf4 = 0xa9;
    *(uint8_t*)0x7fff001fecf3 = 0xd9;
    *(uint8_t*)0x7fff001fecf2 = 0xc3;
    *(uint8_t*)0x7fff001fecf1 = 0x75;
    *(uint64_t*)0x7fff001fecf0 = v2891;

    // 0x141993520: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xe8d4adc428a7a53f;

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
    *(bytes<0>*)<sym> = 0xe8d4adc428a7a540;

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
    *(uint8_t*)0x7fff001fedff = t211;
    *(uint8_t*)0x7fff001fedfe = t212;
    *(uint8_t*)0x7fff001fedfd = t213;
    *(uint8_t*)0x7fff001fedfc = t214;
    *(uint8_t*)0x7fff001fedfb = t215;
    *(uint8_t*)0x7fff001fedfa = t216;
    *(uint8_t*)0x7fff001fedf9 = t217;
    *(uint64_t*)0x7fff001fedf8 = v2994;

    // 0x14199355f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t218;
    *(uint8_t*)0x7fff001fedf6 = t219;
    *(uint8_t*)0x7fff001fedf5 = t220;
    *(uint8_t*)0x7fff001fedf4 = t221;
    *(uint8_t*)0x7fff001fedf3 = t222;
    *(uint8_t*)0x7fff001fedf2 = t223;
    *(uint8_t*)0x7fff001fedf1 = t224;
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
    *(uint8_t*)0x7fff001fedbf = t225;
    *(uint8_t*)0x7fff001fedbe = t226;
    *(uint8_t*)0x7fff001fedbd = t227;
    *(uint8_t*)0x7fff001fedbc = t228;
    *(uint8_t*)0x7fff001fedbb = t229;
    *(uint8_t*)0x7fff001fedba = t230;
    *(uint8_t*)0x7fff001fedb9 = t231;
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
    *(uint8_t*)0x7fff001fed6f = t232;
    *(uint8_t*)0x7fff001fed6e = t233;
    *(uint8_t*)0x7fff001fed6d = t234;
    *(uint8_t*)0x7fff001fed6c = t235;
    *(uint8_t*)0x7fff001fed6b = t236;
    *(uint8_t*)0x7fff001fed6a = t237;
    *(uint8_t*)0x7fff001fed69 = t238;
    *(uint64_t*)0x7fff001fed68 = v3074;

    // 0x1419935b2: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t239;
    *(uint8_t*)0x7fff001fed16 = t240;
    *(uint8_t*)0x7fff001fed15 = t241;
    *(uint8_t*)0x7fff001fed14 = t242;
    *(uint8_t*)0x7fff001fed13 = t243;
    *(uint8_t*)0x7fff001fed12 = t244;
    *(uint8_t*)0x7fff001fed11 = t245;
    *(uint64_t*)0x7fff001fed10 = v3087;

    // 0x1419935c1: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t246;
    *(uint8_t*)0x7fff001fedde = t247;
    *(uint8_t*)0x7fff001feddd = t248;
    *(uint8_t*)0x7fff001feddc = t249;
    *(uint8_t*)0x7fff001feddb = t250;
    *(uint8_t*)0x7fff001fedda = t251;
    *(uint8_t*)0x7fff001fedd9 = t252;
    *(uint64_t*)0x7fff001fedd8 = v3100;

    // 0x1419935cd: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t253;
    *(uint8_t*)0x7fff001fecee = t254;
    *(uint8_t*)0x7fff001feced = t255;
    *(uint8_t*)0x7fff001fecec = t256;
    *(uint8_t*)0x7fff001feceb = t257;
    *(uint8_t*)0x7fff001fecea = t258;
    *(uint8_t*)0x7fff001fece9 = t259;
    *(uint64_t*)0x7fff001fece8 = v3113;

    // 0x1419935dc: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t260;
    *(uint8_t*)0x7fff001fee26 = t261;
    *(uint8_t*)0x7fff001fee25 = t262;
    *(uint8_t*)0x7fff001fee24 = t263;
    *(uint8_t*)0x7fff001fee23 = t264;
    *(uint8_t*)0x7fff001fee22 = t265;
    *(uint8_t*)0x7fff001fee21 = t266;
    *(uint64_t*)0x7fff001fee20 = v3126;

    // 0x1419935e8: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t267;
    *(uint8_t*)0x7fff001fedb6 = t268;
    *(uint8_t*)0x7fff001fedb5 = t269;
    *(uint8_t*)0x7fff001fedb4 = t270;
    *(uint8_t*)0x7fff001fedb3 = t271;
    *(uint8_t*)0x7fff001fedb2 = t272;
    *(uint8_t*)0x7fff001fedb1 = t273;
    *(uint64_t*)0x7fff001fedb0 = v3139;

    // 0x1419935ec: mov qword ptr [rsi + r11], r8
    *(uint8_t*)0x7fff001fece7 = 0xb;
    *(uint8_t*)0x7fff001fece6 = 0x5a;
    *(uint8_t*)0x7fff001fece5 = 0x36;
    *(uint8_t*)0x7fff001fece4 = 0xa9;
    *(uint8_t*)0x7fff001fece3 = 0xd9;
    *(uint8_t*)0x7fff001fece2 = 0xc3;
    *(uint8_t*)0x7fff001fece1 = 0x75;
    *(uint64_t*)0x7fff001fece0 = v2899;

    // 0x1419935fc: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x85471d273117d1a;

    // 0x141993603: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3180;

    // 0x141993611: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x85471d273117d19;

    // 0x14199369e: mov qword ptr [rbx + rax], r8
    *(uint8_t*)0x7fff001ff04f = t274;
    *(uint8_t*)0x7fff001ff04e = t275;
    *(uint8_t*)0x7fff001ff04d = t276;
    *(uint8_t*)0x7fff001ff04c = t277;
    *(uint8_t*)0x7fff001ff04b = t278;
    *(uint8_t*)0x7fff001ff04a = t279;
    *(uint8_t*)0x7fff001ff049 = t280;
    *(uint64_t*)0x7fff001ff048 = v3356;

    // 0x141993710: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0xeb;
    *(uint8_t*)0x7fff001fecfe = 0x56;
    *(uint8_t*)0x7fff001fecfd = 0xc2;
    *(uint8_t*)0x7fff001fecfc = 0xfb;
    *(uint8_t*)0x7fff001fecfb = 0x59;
    *(uint8_t*)0x7fff001fecfa = 0xbb;
    *(uint8_t*)0x7fff001fecf9 = 0x6f;
    *(uint64_t*)0x7fff001fecf8 = v3492;

    // 0x14199371a: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t281;
    *(uint8_t*)0x7fff001fed0e = t282;
    *(uint8_t*)0x7fff001fed0d = t283;
    *(uint8_t*)0x7fff001fed0c = t284;
    *(uint8_t*)0x7fff001fed0b = t285;
    *(uint8_t*)0x7fff001fed0a = t286;
    *(uint8_t*)0x7fff001fed09 = t287;
    *(uint64_t*)0x7fff001fed08 = v3033;

    // 0x141993735: mov qword ptr [rbx + rax], r8
    *(uint8_t*)0x7fff001ff027 = t288;
    *(uint8_t*)0x7fff001ff026 = t289;
    *(uint8_t*)0x7fff001ff025 = t290;
    *(uint8_t*)0x7fff001ff024 = t291;
    *(uint8_t*)0x7fff001ff023 = t292;
    *(uint8_t*)0x7fff001ff022 = t293;
    *(uint8_t*)0x7fff001ff021 = t294;
    *(uint64_t*)0x7fff001ff020 = v3536;

    // 0x14199377e: mov dword ptr [r8 + rax], ebx
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint32_t*)0x7fff001ff050 = 0x0;

    // 0x1419937b3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3685;

    // 0x1419937c7: mov dword ptr [r14 + r8], ebx
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x20;
    *(uint32_t*)0x7fff001ff040 = 0x20;

    // 0x14199384f: mov dword ptr [r14 + r8], ebx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x1419938d5: mov dword ptr [rbx + r8], edi
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x7;
    *(uint32_t*)0x7fff001ff030 = 0x7;

    // 0x14199399a: mov dword ptr [rdi + rdx], ebx
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x80;
    *(uint32_t*)0x7fff001ff028 = 0x80;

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
    *(uint8_t*)0x7fff001fed07 = 0xb;
    *(uint8_t*)0x7fff001fed06 = 0x5a;
    *(uint8_t*)0x7fff001fed05 = 0x36;
    *(uint8_t*)0x7fff001fed04 = 0xa9;
    *(uint8_t*)0x7fff001fed03 = 0xd9;
    *(uint8_t*)0x7fff001fed02 = 0xc3;
    *(uint8_t*)0x7fff001fed01 = 0x75;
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
    *(uint8_t*)0x7fff001fedcf = 0xc0;
    *(uint8_t*)0x7fff001fedce = 0x9f;
    *(uint8_t*)0x7fff001fedcd = 0xf9;
    *(uint8_t*)0x7fff001fedcc = 0x81;
    *(uint8_t*)0x7fff001fedcb = 0xc3;
    *(uint8_t*)0x7fff001fedca = 0x14;
    *(uint8_t*)0x7fff001fedc9 = 0xc9;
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
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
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
    *(bytes<0>*)<sym> = t295;

    // 0x141994062: mov ecx, edx
    *(bytes<0>*)<sym> = t296;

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
    *(bytes<0>*)<sym> = t297;

    // 0x1419940e1: mov ecx, edx
    *(bytes<0>*)<sym> = t298;

    // 0x141994100: cmp r12, rcx
    *(bytes<0>*)<sym> = t299;

    // 0x14199412a: mov ecx, edx
    *(bytes<0>*)<sym> = t300;

    // 0x141994143: cmp r12, rcx
    *(bytes<0>*)<sym> = t301;

    // 0x14199414e: and ecx, r11d
    *(bytes<0>*)<sym> = t302;

    // 0x141994179: mov ecx, edx
    *(bytes<0>*)<sym> = t303;

    // 0x1419941c0: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x3;
    *(uint8_t*)0x7fff001fee1e = 0xcc;
    *(uint8_t*)0x7fff001fee1d = 0x9d;
    *(uint8_t*)0x7fff001fee1c = 0x2c;
    *(uint8_t*)0x7fff001fee1b = 0x5e;
    *(uint8_t*)0x7fff001fee1a = 0xec;
    *(uint8_t*)0x7fff001fee19 = 0x62;
    *(uint64_t*)0x7fff001fee18 = v6762;

    // 0x141994212: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xda;
    *(uint8_t*)0x7fff001fedfe = 0x7c;
    *(uint8_t*)0x7fff001fedfd = 0x30;
    *(uint8_t*)0x7fff001fedfc = 0x80;
    *(uint8_t*)0x7fff001fedfb = 0xb8;
    *(uint8_t*)0x7fff001fedfa = 0x30;
    *(uint8_t*)0x7fff001fedf9 = 0x1c;
    *(uint64_t*)0x7fff001fedf8 = v6839;

    // 0x1419942d2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7145;

    // 0x141994342: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6625;

    // 0x141994354: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x41;
    *(uint8_t*)0x7fff001fee06 = 0x23;
    *(uint8_t*)0x7fff001fee05 = 0x92;
    *(uint8_t*)0x7fff001fee04 = 0x4d;
    *(uint8_t*)0x7fff001fee03 = 0x2d;
    *(uint8_t*)0x7fff001fee02 = 0xe9;
    *(uint8_t*)0x7fff001fee01 = 0x2e;
    *(uint64_t*)0x7fff001fee00 = v7229;

    // 0x14199437e: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t304;
    *(uint8_t*)0x7fff001fedd6 = t305;
    *(uint8_t*)0x7fff001fedd5 = t306;
    *(uint8_t*)0x7fff001fedd4 = t307;
    *(uint8_t*)0x7fff001fedd3 = t308;
    *(uint8_t*)0x7fff001fedd2 = t309;
    *(uint8_t*)0x7fff001fedd1 = t310;
    *(uint64_t*)0x7fff001fedd0 = v7411;

    // 0x14199438d: or eax, edi
    *(bytes<0>*)<sym> = t311;

    // 0x14199438f: lea r13d, [r12 + rdi]
    *(bytes<0>*)<sym> = t312;

    // 0x141994396: sub r13d, eax
    *(bytes<0>*)<sym> = t313;

    // 0x1419943a1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t314;
    *(uint8_t*)0x7fff001fedbe = t315;
    *(uint8_t*)0x7fff001fedbd = t316;
    *(uint8_t*)0x7fff001fedbc = t317;
    *(uint8_t*)0x7fff001fedbb = t318;
    *(uint8_t*)0x7fff001fedba = t319;
    *(uint8_t*)0x7fff001fedb9 = t320;
    *(uint64_t*)0x7fff001fedb8 = v7460;

    // 0x1419943b7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7489;

    // 0x1419943c7: and r10d, r9d
    *(bytes<0>*)<sym> = t321;

    // 0x1419943ca: and r13d, r9d
    *(bytes<0>*)<sym> = t322;

    // 0x1419943de: lea r14d, [rcx + rdi]
    *(bytes<0>*)<sym> = t323;

    // 0x1419943e2: or ecx, edi
    *(bytes<0>*)<sym> = t324;

    // 0x1419943e6: cmp eax, r10d
    *(bytes<0>*)<sym> = t325;

    // 0x1419943ef: cmp r13d, r10d
    *(bytes<0>*)<sym> = t326;

    // 0x1419943f5: add r14d, esi
    *(bytes<0>*)<sym> = t327;

    // 0x1419943fb: and r10d, r9d
    *(bytes<0>*)<sym> = t328;

    // 0x1419943fe: sub r14d, ecx
    *(bytes<0>*)<sym> = t329;

    // 0x141994401: sub r14d, edx
    *(bytes<0>*)<sym> = t330;

    // 0x141994404: and r9d, r14d
    *(bytes<0>*)<sym> = t331;

    // 0x141994412: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v7660;

    // 0x14199441e: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
    *(uint64_t*)0x7fff001fee20 = v7680;

    // 0x141994428: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t339;
    *(uint8_t*)0x7fff001fee2f = t339;

    // 0x14199442b: cmp r15d, r10d
    *(bytes<0>*)<sym> = t340;

    // 0x141994449: mov qword ptr [r12 + r15], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7725;

    // 0x14199444d: add edi, esi
    *(bytes<0>*)<sym> = t341;

    // 0x14199444f: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t342;

    // 0x14199445f: cmp r9d, r10d
    *(bytes<0>*)<sym> = t343;

    // 0x14199446d: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = 0x3;
    *(uint8_t*)0x7fff001fee46 = 0xcc;
    *(uint8_t*)0x7fff001fee45 = 0x9d;
    *(uint8_t*)0x7fff001fee44 = 0x2c;
    *(uint8_t*)0x7fff001fee43 = 0x5e;
    *(uint8_t*)0x7fff001fee42 = 0xec;
    *(uint8_t*)0x7fff001fee41 = 0x62;
    *(uint64_t*)0x7fff001fee40 = v7780;

    // 0x141994470: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
    *(uint64_t*)0x7fff001fee48 = v7100;

    // 0x141994474: mov qword ptr [rdi + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
    *(uint64_t*)0x7fff001fee70 = v7337;

    // 0x14199447f: mov qword ptr [rdi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t358;
    *(uint8_t*)0x7fff001fee96 = t359;
    *(uint8_t*)0x7fff001fee95 = t360;
    *(uint8_t*)0x7fff001fee94 = t361;
    *(uint8_t*)0x7fff001fee93 = t362;
    *(uint8_t*)0x7fff001fee92 = t363;
    *(uint8_t*)0x7fff001fee91 = t364;
    *(uint64_t*)0x7fff001fee90 = v7817;

    // 0x141994486: add ecx, edx
    *(bytes<0>*)<sym> = t365;

    // 0x141994488: neg ecx
    *(bytes<0>*)<sym> = t366;

    // 0x14199448a: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t367;

    // 0x1419944b5: movzx eax, dil
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x141994557: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v8130;

    // 0x1419945ac: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8221;

    // 0x141994604: mov qword ptr [r8 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t370;
    *(uint8_t*)0x7fff001fef3e = t371;
    *(uint8_t*)0x7fff001fef3d = t372;
    *(uint8_t*)0x7fff001fef3c = t373;
    *(uint8_t*)0x7fff001fef3b = t374;
    *(uint8_t*)0x7fff001fef3a = t375;
    *(uint8_t*)0x7fff001fef39 = t376;
    *(uint64_t*)0x7fff001fef38 = v8301;

    // 0x141994620: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t377;
    *(uint8_t*)0x7fff001fedb6 = t378;
    *(uint8_t*)0x7fff001fedb5 = t379;
    *(uint8_t*)0x7fff001fedb4 = t380;
    *(uint8_t*)0x7fff001fedb3 = t381;
    *(uint8_t*)0x7fff001fedb2 = t382;
    *(uint8_t*)0x7fff001fedb1 = t383;
    *(uint64_t*)0x7fff001fedb0 = v8327;

    // 0x14199469b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xb3;
    *(uint8_t*)0x7fff001fee26 = 0x65;
    *(uint8_t*)0x7fff001fee25 = 0x97;
    *(uint8_t*)0x7fff001fee24 = 0xd3;
    *(uint8_t*)0x7fff001fee23 = 0x1d;
    *(uint8_t*)0x7fff001fee22 = 0x8c;
    *(uint8_t*)0x7fff001fee21 = 0x4f;
    *(uint64_t*)0x7fff001fee20 = v8426;

    // 0x1419946c3: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8479;

    // 0x141994736: mov qword ptr [r10 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t384;
    *(uint8_t*)0x7fff001fef96 = t385;
    *(uint8_t*)0x7fff001fef95 = t386;
    *(uint8_t*)0x7fff001fef94 = t387;
    *(uint8_t*)0x7fff001fef93 = t388;
    *(uint8_t*)0x7fff001fef92 = t389;
    *(uint8_t*)0x7fff001fef91 = t390;
    *(uint64_t*)0x7fff001fef90 = v8615;

    // 0x141994788: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x12;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8754;

    // 0x1419947ae: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x17;
    *(uint8_t*)0x7fff001fefde = 0x7b;
    *(uint8_t*)0x7fff001fefdd = 0xb;
    *(uint8_t*)0x7fff001fefdc = 0xd0;
    *(uint8_t*)0x7fff001fefdb = 0x43;
    *(uint8_t*)0x7fff001fefda = 0xa3;
    *(uint8_t*)0x7fff001fefd9 = 0x15;
    *(uint64_t*)0x7fff001fefd8 = v8793;

    // 0x1403f26e5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x26;
    *(uint64_t*)0x7fff001fee38 = 0x1403f26ea;

    // 0x1403f26f2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x26;
    *(uint64_t*)0x7fff001feff8 = 0x1403f26f6;

    // 0x1558: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
