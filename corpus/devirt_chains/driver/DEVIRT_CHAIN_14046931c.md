# Devirtualized pseudocode — chain driver_14046931c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046931c` |
| seed | `0xf7d6fe57950a3053` |
| insns_emulated | `3694` |
| expected_insns | `986` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a74` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 963 |
| raw mem_writes | 6443 |
| stmts after lifting | 2272 |
| constant-only writes before fold | 1392 |
| constant-only writes after fold  | 1392 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 685 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.30 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a76
```

## CSE common sub-expressions

```
    t1 = (v3796 + v3447)
    t2 = (v4180 & v4176)
    t3 = (0x90 + v4178)
    t4 = (v4189 & v4176)
    t5 = (v4198 >> 0x25)
    t6 = zext<?>(v4215)
    t7 = (v4216 << 0x25)
    t8 = (v4224 | v4191)
    t9 = concat(extract<63:8>(v4231), 0x1)
   t10 = (v4260 - v4238)
   t11 = (v5170 ^ v5166)
   t12 = (v5172 * v5166)
   t13 = (v5183 >> 0x3c)
   t14 = (v5192 >> 0x20)
   t15 = (v5194 >> (zext<64>(extract<7:0>(v5185)) & 0x3f))
   t16 = (v5201 ^ v5179)
   t17 = (v5216 * v5166)
   t18 = (v5229 ^ v5227)
   t19 = (v5231 * v5227)
   t20 = (v5242 >> 0x3c)
   t21 = (v5251 >> 0x20)
   t22 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
   t23 = (v5260 ^ v5238)
   t24 = (v5267 * v5227)
   t25 = (v5223 ^ v5274)
   t26 = concat(0x0, ((v5340 == 1) ? 0x1 : 0x0))
   t27 = (v5359 ^ v5357)
   t28 = (v5361 * v5357)
   t29 = (v5372 >> 0x3c)
   t30 = (v5381 >> 0x20)
   t31 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t32 = (v5390 ^ v5368)
   t33 = (v5397 * v5357)
   t34 = (v5404 ^ v5274)
   t35 = concat(0xd69145a71bb624, ((v5423 == 1) ? 0x1 : 0x0))
   t36 = (v5433 ^ v5431)
   t37 = (v5435 * v5431)
   t38 = (v5446 >> 0x3c)
   t39 = (v5455 >> 0x20)
   t40 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
   t41 = (v5464 ^ v5442)
   t42 = (v5471 * v5431)
   t43 = zext<?>(v5482)
   t44 = concat(extract<63:8>(v5483), (((v5340 == 1) ? 0x1 : 0x0) & ((v5423 == 1) ? 0x1 : 0x0)))
   t45 = concat(extract<63:8>(v5483), 0x0)
   t46 = (v5478 ^ v5274)
   t47 = concat(0x0, ((v5521 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v5525)
   t49 = (v5537 ^ v5535)
   t50 = (v5539 * v5535)
   t51 = (v5550 >> 0x3c)
   t52 = (v5559 >> 0x20)
   t53 = (v5561 >> (zext<64>(extract<7:0>(v5552)) & 0x3f))
   t54 = (v5568 ^ v5546)
   t55 = (v5575 * v5535)
   t56 = (v5582 ^ v5274)
   t57 = (v5664 + v5601)
   t58 = (v6328 * v3447)
   t59 = (v6394 - v6401)
   t60 = (v6411 + v6403)
   t61 = (v6425 - v6401)
   t62 = zext<?>(v6527)
   t63 = zext<?>(v6535)
   t64 = zext<?>(v6548)
   t65 = zext<?>(v6553)
   t66 = zext<?>(v6561)
   t67 = (v6587 >> 0x16)
   t68 = zext<?>(v6596)
   t69 = zext<?>(v6599)
   t70 = zext<?>(v6607)
   t71 = zext<?>(v6610)
   t72 = concat(0x0, (((~(v6644) & ~(v6648)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v6662)
   t74 = zext<?>(v6678)
   t75 = zext<?>(v6687)
   t76 = (v6679 << 0x16)
   t77 = (v6525 >> 0x2c)
   t78 = zext<?>(v6736)
   t79 = concat(0x0, (((~(v6808) & ~(v6812)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v6883)
   t81 = zext<?>(v6892)
   t82 = concat(0x0, ((v6913 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v6917)
   t84 = zext<?>(v6925)
   t85 = zext<?>(v6933)
   t86 = zext<?>(v6944)
   t87 = zext<?>(v6961)
   t88 = (v6702 & v6970)
   t89 = (v6962 << 0x2c)
   t90 = (v6972 | v6979)
   t91 = (v6995 - v6986)
   t92 = (v7011 - v6986)
   t93 = (v7140 * v7142)
   t94 = (v7172 * v7168)
   t95 = (v7174 + v7144)
   t96 = (v7186 * v7142)
   t97 = (v7168 * v7138)
   t98 = (v7192 + v7188)
   t99 = zext<?>(v7287)
  t100 = concat(extract<63:8>(v7288), (((v5521 == 1) ? 0x1 : 0x0) & ((v5423 == 1) ? 0x1 : 0x0)))
  t101 = concat(extract<63:8>(v7288), 0x0)
  t102 = (v7950 * v7948)
  t103 = (v7956 >> 0x20)
  t104 = (v7965 >> 0x3c)
  t105 = (v7958 >> (zext<64>(extract<7:0>(v7967)) & 0x3f))
  t106 = (v7974 ^ v7952)
  t107 = (v7983 * v7948)
  t108 = (v7990 ^ v7944)
  t109 = (v8015 * v7994)
  t110 = -(v8017)
  t111 = (v8033 * v7994)
  t112 = (v8039 ^ v7944)
  t113 = (v8041 ^ v8035)
  t114 = (v8055 * v7994)
  t115 = (v8061 - v8057)
  t116 = extract<63:56>(v2048)
  t117 = extract<55:48>(v2048)
  t118 = extract<47:40>(v2048)
  t119 = extract<39:32>(v2048)
  t120 = extract<31:24>(v2048)
  t121 = extract<23:16>(v2048)
  t122 = extract<15:8>(v2048)
  t123 = extract<63:56>(v2050)
  t124 = extract<55:48>(v2050)
  t125 = extract<47:40>(v2050)
  t126 = extract<39:32>(v2050)
  t127 = extract<31:24>(v2050)
  t128 = extract<23:16>(v2050)
  t129 = extract<15:8>(v2050)
  t130 = extract<63:56>(v2054)
  t131 = extract<55:48>(v2054)
  t132 = extract<47:40>(v2054)
  t133 = extract<39:32>(v2054)
  t134 = extract<31:24>(v2054)
  t135 = extract<23:16>(v2054)
  t136 = extract<15:8>(v2054)
  t137 = extract<63:56>(v2058)
  t138 = extract<55:48>(v2058)
  t139 = extract<47:40>(v2058)
  t140 = extract<39:32>(v2058)
  t141 = extract<31:24>(v2058)
  t142 = extract<23:16>(v2058)
  t143 = extract<15:8>(v2058)
  t144 = extract<63:56>(v2056)
  t145 = extract<55:48>(v2056)
  t146 = extract<47:40>(v2056)
  t147 = extract<39:32>(v2056)
  t148 = extract<31:24>(v2056)
  t149 = extract<23:16>(v2056)
  t150 = extract<15:8>(v2056)
  t151 = extract<63:56>(v2051)
  t152 = extract<55:48>(v2051)
  t153 = extract<47:40>(v2051)
  t154 = extract<39:32>(v2051)
  t155 = extract<31:24>(v2051)
  t156 = extract<23:16>(v2051)
  t157 = extract<15:8>(v2051)
  t158 = extract<63:56>(v2053)
  t159 = extract<55:48>(v2053)
  t160 = extract<47:40>(v2053)
  t161 = extract<39:32>(v2053)
  t162 = extract<31:24>(v2053)
  t163 = extract<23:16>(v2053)
  t164 = extract<15:8>(v2053)
  t165 = extract<63:56>(v2055)
  t166 = extract<55:48>(v2055)
  t167 = extract<47:40>(v2055)
  t168 = extract<39:32>(v2055)
  t169 = extract<31:24>(v2055)
  t170 = extract<23:16>(v2055)
  t171 = extract<15:8>(v2055)
  t172 = extract<63:56>(v2057)
  t173 = extract<55:48>(v2057)
  t174 = extract<47:40>(v2057)
  t175 = extract<39:32>(v2057)
  t176 = extract<31:24>(v2057)
  t177 = extract<23:16>(v2057)
  t178 = extract<15:8>(v2057)
  t179 = extract<63:56>(v2403)
  t180 = extract<55:48>(v2403)
  t181 = extract<47:40>(v2403)
  t182 = extract<39:32>(v2403)
  t183 = extract<31:24>(v2403)
  t184 = extract<23:16>(v2403)
  t185 = extract<15:8>(v2403)
  t186 = extract<63:56>(v2059)
  t187 = extract<55:48>(v2059)
  t188 = extract<47:40>(v2059)
  t189 = extract<39:32>(v2059)
  t190 = extract<31:24>(v2059)
  t191 = extract<23:16>(v2059)
  t192 = extract<15:8>(v2059)
  t193 = extract<63:56>(v2049)
  t194 = extract<55:48>(v2049)
  t195 = extract<47:40>(v2049)
  t196 = extract<39:32>(v2049)
  t197 = extract<31:24>(v2049)
  t198 = extract<23:16>(v2049)
  t199 = extract<15:8>(v2049)
  t200 = extract<63:56>(v3367)
  t201 = extract<55:48>(v3367)
  t202 = extract<47:40>(v3367)
  t203 = extract<39:32>(v3367)
  t204 = extract<31:24>(v3367)
  t205 = extract<23:16>(v3367)
  t206 = extract<15:8>(v3367)
  t207 = extract<63:56>(v3380)
  t208 = extract<55:48>(v3380)
  t209 = extract<47:40>(v3380)
  t210 = extract<39:32>(v3380)
  t211 = extract<31:24>(v3380)
  t212 = extract<23:16>(v3380)
  t213 = extract<15:8>(v3380)
  t214 = extract<63:56>(v3406)
  t215 = extract<55:48>(v3406)
  t216 = extract<47:40>(v3406)
  t217 = extract<39:32>(v3406)
  t218 = extract<31:24>(v3406)
  t219 = extract<23:16>(v3406)
  t220 = extract<15:8>(v3406)
  t221 = extract<63:56>(v3419)
  t222 = extract<55:48>(v3419)
  t223 = extract<47:40>(v3419)
  t224 = extract<39:32>(v3419)
  t225 = extract<31:24>(v3419)
  t226 = extract<23:16>(v3419)
  t227 = extract<15:8>(v3419)
  t228 = extract<63:56>(v3434)
  t229 = extract<55:48>(v3434)
  t230 = extract<47:40>(v3434)
  t231 = extract<39:32>(v3434)
  t232 = extract<31:24>(v3434)
  t233 = extract<23:16>(v3434)
  t234 = extract<15:8>(v3434)
  t235 = extract<63:56>(v3447)
  t236 = extract<55:48>(v3447)
  t237 = extract<47:40>(v3447)
  t238 = extract<39:32>(v3447)
  t239 = extract<31:24>(v3447)
  t240 = extract<23:16>(v3447)
  t241 = extract<15:8>(v3447)
  t242 = extract<63:56>(v3460)
  t243 = extract<55:48>(v3460)
  t244 = extract<47:40>(v3460)
  t245 = extract<39:32>(v3460)
  t246 = extract<31:24>(v3460)
  t247 = extract<23:16>(v3460)
  t248 = extract<15:8>(v3460)
  t249 = extract<63:56>(v3499)
  t250 = extract<55:48>(v3499)
  t251 = extract<47:40>(v3499)
  t252 = extract<39:32>(v3499)
  t253 = extract<31:24>(v3499)
  t254 = extract<23:16>(v3499)
  t255 = extract<15:8>(v3499)
  t256 = (v4191 - v4182)
  t257 = (extract<31:0>(v4200) + zext<?>(v4209))
  t258 = extract<63:56>(v4231)
  t259 = extract<55:48>(v4231)
  t260 = extract<47:40>(v4231)
  t261 = extract<39:32>(v4231)
  t262 = extract<31:24>(v4231)
  t263 = extract<23:16>(v4231)
  t264 = extract<15:8>(v4231)
  t265 = extract<63:56>(v4272)
  t266 = extract<55:48>(v4272)
  t267 = extract<47:40>(v4272)
  t268 = extract<39:32>(v4272)
  t269 = extract<31:24>(v4272)
  t270 = extract<23:16>(v4272)
  t271 = extract<15:8>(v4272)
  t272 = (v5318 - v5325)
  t273 = (v5408 - v5415)
  t274 = ((v5423 == 1) ? 0x1 : 0x0)
  t275 = extract<31:0>(v5344)
  t276 = (v5499 - v5506)
  t277 = extract<31:0>(v5523)
  t278 = ((v5521 == 1) ? 0x1 : 0x0)
  t279 = extract<63:56>(v6469)
  t280 = extract<55:48>(v6469)
  t281 = extract<47:40>(v6469)
  t282 = extract<39:32>(v6469)
  t283 = extract<31:24>(v6469)
  t284 = extract<23:16>(v6469)
  t285 = extract<15:8>(v6469)
  t286 = extract<31:0>(v6525)
  t287 = (v6548 & 0x3fffff)
  t288 = (v6535 & 0x3fffff)
  t289 = extract<31:0>(v6589)
  t290 = (v6596 & 0x3fffff)
  t291 = -(v6561)
  t292 = (v6607 & 0x3fffff)
  t293 = -(extract<31:0>(v6650))
  t294 = (0x3fffff & v6678)
  t295 = extract<31:0>(v6727)
  t296 = (v6687 - v6662)
  t297 = extract<63:56>(v6855)
  t298 = extract<55:48>(v6855)
  t299 = extract<47:40>(v6855)
  t300 = extract<39:32>(v6855)
  t301 = extract<31:24>(v6855)
  t302 = extract<23:16>(v6855)
  t303 = extract<15:8>(v6855)
  t304 = (v6610 + extract<31:0>(v6650))
  t305 = -(v6883)
  t306 = (v6892 & 0x3fffff)
  t307 = (extract<31:0>(v6915) & extract<31:0>(v6650))
  t308 = (v6917 | extract<31:0>(v6881))
  t309 = (v6925 + v6736)
  t310 = (v6944 - v6933)
  t311 = extract<63:56>(v7041)
  t312 = extract<55:48>(v7041)
  t313 = extract<47:40>(v7041)
  t314 = extract<39:32>(v7041)
  t315 = extract<31:24>(v7041)
  t316 = extract<23:16>(v7041)
  t317 = extract<15:8>(v7041)
  t318 = extract<63:56>(v7210)
  t319 = extract<55:48>(v7210)
  t320 = extract<47:40>(v7210)
  t321 = extract<39:32>(v7210)
  t322 = extract<31:24>(v7210)
  t323 = extract<23:16>(v7210)
  t324 = extract<15:8>(v7210)
  t325 = extract<63:56>(v7822)
  t326 = extract<55:48>(v7822)
  t327 = extract<47:40>(v7822)
  t328 = extract<39:32>(v7822)
  t329 = extract<31:24>(v7822)
  t330 = extract<23:16>(v7822)
  t331 = extract<15:8>(v7822)
  t332 = extract<63:56>(v7830)
  t333 = extract<55:48>(v7830)
  t334 = extract<47:40>(v7830)
  t335 = extract<39:32>(v7830)
  t336 = extract<31:24>(v7830)
  t337 = extract<23:16>(v7830)
  t338 = extract<15:8>(v7830)
  t339 = extract<63:56>(v7862)
  t340 = extract<55:48>(v7862)
  t341 = extract<47:40>(v7862)
  t342 = extract<39:32>(v7862)
  t343 = extract<31:24>(v7862)
  t344 = extract<23:16>(v7862)
  t345 = extract<15:8>(v7862)
  t346 = extract<63:56>(v7860)
  t347 = extract<55:48>(v7860)
  t348 = extract<47:40>(v7860)
  t349 = extract<39:32>(v7860)
  t350 = extract<31:24>(v7860)
  t351 = extract<23:16>(v7860)
  t352 = extract<15:8>(v7860)
  t353 = extract<7:0>(v8008)
  t354 = (0x2 * extract<7:0>(v8008))
  t355 = (0x3 * extract<7:0>(v8008))
  t356 = (0x4 * extract<7:0>(v8008))
  t357 = (0x5 * extract<7:0>(v8008))
  t358 = (0x6 * extract<7:0>(v8008))
  t359 = (0x7 * extract<7:0>(v8008))
  t360 = (0x8 * extract<7:0>(v8008))
  t361 = (0x9 * extract<7:0>(v8008))
  t362 = (0xa * extract<7:0>(v8008))
  t363 = (0xb * extract<7:0>(v8008))
  t364 = (0xc * extract<7:0>(v8008))
  t365 = (0xd * extract<7:0>(v8008))
  t366 = (0xe * extract<7:0>(v8008))
  t367 = (0xf * extract<7:0>(v8008))
  t368 = (0x10 * extract<7:0>(v8008))
  t369 = (0x11 * extract<7:0>(v8008))
  t370 = (0x12 * extract<7:0>(v8008))
  t371 = (0x13 * extract<7:0>(v8008))
  t372 = (0x14 * extract<7:0>(v8008))
  t373 = (0x15 * extract<7:0>(v8008))
  t374 = (0x16 * extract<7:0>(v8008))
  t375 = (0x17 * extract<7:0>(v8008))
  t376 = (0x18 * extract<7:0>(v8008))
  t377 = (0x19 * extract<7:0>(v8008))
  t378 = (0x1a * extract<7:0>(v8008))
  t379 = (0x1b * extract<7:0>(v8008))
  t380 = (0x1c * extract<7:0>(v8008))
  t381 = (0x1d * extract<7:0>(v8008))
  t382 = (0x1e * extract<7:0>(v8008))
  t383 = (0x1f * extract<7:0>(v8008))
  t384 = (0x20 * extract<7:0>(v8008))
  t385 = (0x21 * extract<7:0>(v8008))
  t386 = (0x22 * extract<7:0>(v8008))
  t387 = (0x23 * extract<7:0>(v8008))
  t388 = (0x24 * extract<7:0>(v8008))
  t389 = (0x25 * extract<7:0>(v8008))
  t390 = (0x26 * extract<7:0>(v8008))
  t391 = (0x27 * extract<7:0>(v8008))
  t392 = (0x28 * extract<7:0>(v8008))
  t393 = (0x29 * extract<7:0>(v8008))
  t394 = (0x2a * extract<7:0>(v8008))
  t395 = (0x2b * extract<7:0>(v8008))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14181094e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14072e9bf: mov rbp, rsp
    rbp = v2770;

    // 0x14072e9c9: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14072e9d1: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14072e9fb: mov rax, rsi
    rax = v2816;

    // 0x14072ea01: mov rdi, rax
    rdi = v2827;

    // 0x14072ea13: mov rax, rcx
    rax = v2809;

    // 0x14072ea19: add rax, rdi
    rax = v2832;

    // 0x14072ea50: mov rdx, rax
    rdx = v2855;

    // 0x14072ea5c: mov rdi, rax
    rdi = v2855;

    // 0x14072ea90: mov r8, rax
    r8 = v2855;

    // 0x14072eaef: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14072eb30: mov rcx, rax
    rcx = v3253;

    // 0x14072eb33: mov rsi, rax
    rsi = v3253;

    // 0x14072eb39: mov rax, rcx
    rax = v3268;

    // 0x14072eb53: add rdx, r8
    rdx = v3300;

    // 0x14072eb56: mov r8, rsi
    r8 = v3266;

    // 0x14072eb59: mov r11, rsi
    r11 = v3266;

    // 0x14072eb71: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14072eb7c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14072eb85: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14072eb9a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14072eba6: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14072ebb2: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14072ebba: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14072ebc9: mov r14, qword ptr [r12 + 0x150]
    r14 = v2403;

    // 0x14072ebd8: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14072ec02: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14072ec5f: mov rdx, r11
    rdx = v3318;

    // 0x14072ec65: mov r9, rdx
    r9 = v3584;

    // 0x14072ec7f: imul r10, rdi
    r10 = v3604;

    // 0x14072ecc8: mov r9, rdx
    r9 = v3584;

    // 0x14072ecdb: imul r10, rdi
    r10 = v3713;

    // 0x14072ed1b: mov r9, r8
    r9 = v3778;

    // 0x14072ed24: add r9, r14
    r9 = t1;

    // 0x14072ed2b: sub r8, r9
    r8 = v3788;

    // 0x14072ed38: add rdi, r9
    rdi = v3824;

    // 0x14072ed43: add rdi, r8
    rdi = v3843;

    // 0x14072ed74: add r10, rcx
    r10 = v3876;

    // 0x14072ed9e: mov r8, rsi
    r8 = v3961;

    // 0x14072edc6: sub rdx, rcx
    rdx = v3989;

    // 0x14072edd9: add r10, rcx
    r10 = v4015;

    // 0x14072ede0: add r10, rdi
    r10 = v4023;

    // 0x14072edf8: mov rdx, rsi
    rdx = v3967;

    // 0x14072ee1f: sub rdx, rdi
    rdx = v4094;

    // 0x14072ee2f: add rdi, rcx
    rdi = v4063;

    // 0x14072ee4a: add rcx, rax
    rcx = v4134;

    // 0x14072ee5b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3460;

    // 0x14072ee5f: mov rcx, rsi
    rcx = v4178;

    // 0x14072ee62: and rcx, rax
    rcx = t2;

    // 0x14072ee65: lea rdx, [rsi + 0x90]
    rdx = t3;

    // 0x14072ee6c: and rdx, rax
    rdx = t4;

    // 0x14072ee6f: mov rax, rsi
    rax = v4178;

    // 0x14072ee72: shr rax, 0x25
    rax = t5;

    // 0x14072ee79: adc eax, 0
    rax = t6;

    // 0x14072ee7c: shl rax, 0x25
    rax = t7;

    // 0x14072ee80: or rax, rdx
    rax = t8;

    // 0x14072ee83: mov rdx, rax
    rdx = v4231;

    // 0x14072ee8a: mov al, byte ptr [rbp - 1]
    rax = t9;

    // 0x14072ee8d: or al, r8b
    rax = t9;

    // 0x14072ee97: sub rcx, rdx
    rcx = t10;

    // 0x14072ee9d: imul rcx, rax
    rcx = v4262;

    // 0x14072eee4: mov r13, qword ptr [rbp - 0x10]
    r13 = v3527;

    // 0x14072eee8: mov rdi, r13
    rdi = v4356;

    // 0x14072eeeb: xor rdi, rax
    rdi = v4354;

    // 0x14072eef2: mov rcx, rdi
    rcx = v4367;

    // 0x14072eef9: mov rdx, rdi
    rdx = v4367;

    // 0x14072ef10: mov r9, r13
    r9 = v4356;

    // 0x14072ef13: xor r9, r8
    r9 = v4403;

    // 0x14072ef1a: mov rcx, r9
    rcx = v4414;

    // 0x14072ef21: mov rdi, r9
    rdi = v4414;

    // 0x14072ef43: mov r9, r13
    r9 = v4356;

    // 0x14072ef46: xor r9, r8
    r9 = v4465;

    // 0x14072ef4d: mov rcx, r9
    rcx = v4476;

    // 0x14072ef54: mov r10, r9
    r10 = v4476;

    // 0x14072ef8c: mov r9, r13
    r9 = v4356;

    // 0x14072ef8f: xor r9, rdi
    r9 = v4542;

    // 0x14072ef96: mov rcx, r9
    rcx = v4553;

    // 0x14072ef9d: mov r10, r9
    r10 = v4553;

    // 0x14072efd1: mov r9, r13
    r9 = v4356;

    // 0x14072efd4: xor r9, r8
    r9 = v4625;

    // 0x14072efdb: mov rcx, r9
    rcx = v4636;

    // 0x14072efe2: mov r10, r9
    r10 = v4636;

    // 0x14072f00d: mov rsi, rcx
    rsi = v4697;

    // 0x14072f021: mov r14, qword ptr [rbp - 0x90]
    r14 = v2794;

    // 0x14072f028: mov r8, r14
    r8 = v4719;

    // 0x14072f02b: xor r8, rdi
    r8 = v4717;

    // 0x14072f032: mov rcx, r8
    rcx = v4730;

    // 0x14072f039: mov rdx, r8
    rdx = v4730;

    // 0x14072f050: mov r10, r14
    r10 = v4719;

    // 0x14072f053: xor r10, r9
    r10 = v4766;

    // 0x14072f05a: mov rcx, r10
    rcx = v4777;

    // 0x14072f061: mov r8, r10
    r8 = v4777;

    // 0x14072f083: mov r9, r14
    r9 = v4719;

    // 0x14072f086: xor r9, rdi
    r9 = v4828;

    // 0x14072f08d: mov rcx, r9
    rcx = v4839;

    // 0x14072f094: mov r10, r9
    r10 = v4839;

    // 0x14072f0da: sub r8, rax
    r8 = v4928;

    // 0x14072f0fa: mov r10, r14
    r10 = v4719;

    // 0x14072f0fd: xor r10, r9
    r10 = v4964;

    // 0x14072f104: mov rcx, r10
    rcx = v4975;

    // 0x14072f10b: mov r11, r10
    r11 = v4975;

    // 0x14072f13e: mov r9, rsi
    r9 = v5045;

    // 0x14072f152: mov rdi, r14
    rdi = v4719;

    // 0x14072f155: xor rdi, rsi
    rdi = v5065;

    // 0x14072f15c: mov rcx, rdi
    rcx = v5076;

    // 0x14072f163: mov r10, rdi
    r10 = v5076;

    // 0x14072f17e: add r8, rax
    r8 = v4904;

    // 0x14072f181: mov rax, r10
    rax = v5116;

    // 0x14072f184: sub rax, r8
    rax = v5142;

    // 0x14072f1a2: mov r9, qword ptr [rbp - 0x50]
    r9 = v3460;

    // 0x14072f1a6: mov rsi, r9
    rsi = v5168;

    // 0x14072f1a9: xor rsi, rax
    rsi = t11;

    // 0x14072f1ac: imul rsi, rax
    rsi = t12;

    // 0x14072f1b0: mov rcx, rsi
    rcx = v5179;

    // 0x14072f1b3: shr rcx, 0x3c
    rcx = t13;

    // 0x14072f1b7: mov rdx, rsi
    rdx = v5179;

    // 0x14072f1ba: shr rdx, 0x20
    rdx = t14;

    // 0x14072f1be: shr rdx, cl
    rdx = t15;

    // 0x14072f1c1: add r13, r8
    r13 = v5134;

    // 0x14072f1c4: xor rdx, rsi
    rdx = t16;

    // 0x14072f1c7: imul rdx, rax
    rdx = t17;

    // 0x14072f1d5: mov r8, r9
    r8 = v5168;

    // 0x14072f1d8: xor r8, rsi
    r8 = t18;

    // 0x14072f1db: imul r8, rsi
    r8 = t19;

    // 0x14072f1df: mov rcx, r8
    rcx = v5238;

    // 0x14072f1e2: shr rcx, 0x3c
    rcx = t20;

    // 0x14072f1e6: mov rax, r8
    rax = v5238;

    // 0x14072f1e9: shr rax, 0x20
    rax = t21;

    // 0x14072f1ed: shr rax, cl
    rax = t22;

    // 0x14072f1f0: xor rax, r8
    rax = t23;

    // 0x14072f1f3: imul rax, rsi
    rax = t24;

    // 0x14072f1f7: mov r10, qword ptr [rbp - 0x80]
    r10 = v3580;

    // 0x14072f20a: sub rsi, r13
    rsi = v5289;

    // 0x14072f21b: mov rdi, rsi
    rdi = v5312;

    // 0x14072f21e: xor rdx, rax
    rdx = t25;

    // 0x14072f230: sete sil
    rsi = t26;

    // 0x14072f234: mov r15, rsi
    r15 = v5342;

    // 0x14072f248: mov rsi, r9
    rsi = v5168;

    // 0x14072f24b: xor rsi, rdx
    rsi = t27;

    // 0x14072f24e: imul rsi, rdx
    rsi = t28;

    // 0x14072f252: mov rcx, rsi
    rcx = v5368;

    // 0x14072f255: shr rcx, 0x3c
    rcx = t29;

    // 0x14072f259: mov r8, rsi
    r8 = v5368;

    // 0x14072f25c: shr r8, 0x20
    r8 = t30;

    // 0x14072f260: shr r8, cl
    r8 = t31;

    // 0x14072f263: xor r8, rsi
    r8 = t32;

    // 0x14072f266: imul r8, rdx
    r8 = t33;

    // 0x14072f26a: xor r8, rax
    r8 = t34;

    // 0x14072f27a: sete dl
    rdx = t35;

    // 0x14072f28a: mov rsi, r9
    rsi = v5168;

    // 0x14072f28d: xor rsi, rbx
    rsi = t36;

    // 0x14072f290: imul rsi, rbx
    rsi = t37;

    // 0x14072f294: mov rcx, rsi
    rcx = v5442;

    // 0x14072f297: shr rcx, 0x3c
    rcx = t38;

    // 0x14072f29b: mov r8, rsi
    r8 = v5442;

    // 0x14072f29e: shr r8, 0x20
    r8 = t39;

    // 0x14072f2a2: shr r8, cl
    r8 = t40;

    // 0x14072f2a5: xor r8, rsi
    r8 = t41;

    // 0x14072f2a8: imul r8, rbx
    r8 = t42;

    // 0x14072f2ac: mov ebx, r15d
    rbx = t43;

    // 0x14072f2af: and bl, dl
    rbx = t44;

    // 0x14072f2b1: and bl, r10b
    rbx = t45;

    // 0x14072f2b4: xor r8, rax
    r8 = t46;

    // 0x14072f2c6: sete dl
    rdx = t47;

    // 0x14072f2c9: mov r15d, edx
    r15 = t48;

    // 0x14072f2d9: mov r10, r9
    r10 = v5168;

    // 0x14072f2dc: xor r10, rsi
    r10 = t49;

    // 0x14072f2df: imul r10, rsi
    r10 = t50;

    // 0x14072f2e3: mov rcx, r10
    rcx = v5546;

    // 0x14072f2e6: shr rcx, 0x3c
    rcx = t51;

    // 0x14072f2ea: mov r8, r10
    r8 = v5546;

    // 0x14072f2ed: shr r8, 0x20
    r8 = t52;

    // 0x14072f2f1: shr r8, cl
    r8 = t53;

    // 0x14072f2f4: xor r8, r10
    r8 = t54;

    // 0x14072f2f7: imul r8, rsi
    r8 = t55;

    // 0x14072f2fb: xor r8, rax
    r8 = t56;

    // 0x14072f2fe: sub r8, r13
    r8 = v5586;

    // 0x14072f301: sub r8, rdi
    r8 = v5593;

    // 0x14072f304: mov rsi, rdi
    rsi = v5316;

    // 0x14072f318: mov rdi, r14
    rdi = v4719;

    // 0x14072f31b: mov r11, r14
    r11 = v4719;

    // 0x14072f31e: xor r11, rax
    r11 = v5622;

    // 0x14072f325: mov rcx, r11
    rcx = v5635;

    // 0x14072f32c: mov r10, r11
    r10 = v5635;

    // 0x14072f340: add r9, r8
    r9 = t57;

    // 0x14072f354: mov r11, r14
    r11 = v4719;

    // 0x14072f357: xor r11, r8
    r11 = v5685;

    // 0x14072f35e: mov rcx, r11
    rcx = v5696;

    // 0x14072f365: mov rax, r11
    rax = v5696;

    // 0x14072f383: mov r11, r14
    r11 = v4719;

    // 0x14072f386: xor r11, r8
    r11 = v5743;

    // 0x14072f38d: mov rcx, r11
    rcx = v5754;

    // 0x14072f394: mov r14, r11
    r14 = v5754;

    // 0x14072f3d0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3220;

    // 0x14072f3d7: mov r15, qword ptr [rbp - 0x88]
    r15 = v3963;

    // 0x14072f3e1: add rsi, r9
    rsi = v5839;

    // 0x14072f3e4: add rsi, r13
    rsi = v5208;

    // 0x14072f3f1: sub rdx, rsi
    rdx = v5872;

    // 0x14072f411: mov r10, rdi
    r10 = v5624;

    // 0x14072f414: xor r10, r8
    r10 = v5908;

    // 0x14072f41b: mov rcx, r10
    rcx = v5919;

    // 0x14072f422: mov r14, r10
    r14 = v5919;

    // 0x14072f436: mov r12, qword ptr [rbp - 0x20]
    r12 = v4157;

    // 0x14072f43a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4035;

    // 0x14072f480: xor rdi, r8
    rdi = v6015;

    // 0x14072f487: mov rcx, rdi
    rcx = v6024;

    // 0x14072f48e: mov r14, rdi
    r14 = v6024;

    // 0x14072f498: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4231;

    // 0x14072f49c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4272;

    // 0x14072f4b2: mov rcx, r14
    rcx = v6087;

    // 0x14072f4b5: sub rcx, r13
    rcx = v6105;

    // 0x14072f4b8: sub rcx, qword ptr [rbp - 0xc8]
    rcx = v6107;

    // 0x14072f4bf: sub rcx, r9
    rcx = v6115;

    // 0x14072f4c2: sub rcx, rdx
    rcx = v6123;

    // 0x14072f4d9: add rsi, qword ptr [rbp - 0xc0]
    rsi = v3354;

    // 0x14072f4e0: add rsi, rdx
    rsi = v6158;

    // 0x14072f4e3: mov rdi, rsi
    rdi = v6166;

    // 0x14072f4ea: mov r10, r15
    r10 = v6151;

    // 0x14072f4f1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3220;

    // 0x14072f4fd: mov r8, qword ptr [rbp - 0x10]
    r8 = v3527;

    // 0x14072f501: mov rdx, r8
    rdx = v6212;

    // 0x14072f507: add rdi, rax
    rdi = v6174;

    // 0x14072f51b: sub rcx, rdx
    rcx = v6244;

    // 0x14072f52b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4938;

    // 0x14072f533: add rax, rdx
    rax = v6216;

    // 0x14072f536: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3367;

    // 0x14072f53a: sub rcx, rax
    rcx = v6283;

    // 0x14072f53d: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5045;

    // 0x14072f544: or r15, qword ptr [rbp - 0x98]
    r15 = v5299;

    // 0x14072f54b: mov rdx, r15
    rdx = v6295;

    // 0x14072f54e: mov r11, qword ptr [rbp - 0x68]
    r11 = v5821;

    // 0x14072f552: or rdx, r11
    rdx = v6304;

    // 0x14072f567: imul r9, qword ptr [rbp - 0xb8]
    r9 = t58;

    // 0x14072f56f: sub r9, rax
    r9 = v6330;

    // 0x14072f572: add rax, rcx
    rax = v6324;

    // 0x14072f575: sub r9, rcx
    r9 = v6334;

    // 0x14072f578: mov rcx, r10
    rcx = v6180;

    // 0x14072f57b: or rcx, qword ptr [rbp - 0x78]
    rcx = v5882;

    // 0x14072f583: mov r10, rcx
    r10 = v6360;

    // 0x14072f58a: add r9, rax
    r9 = v6342;

    // 0x14072f59a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3406;

    // 0x14072f5a1: sub rax, rsi
    rax = t59;

    // 0x14072f5ae: add rcx, rax
    rcx = t60;

    // 0x14072f5b5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3380;

    // 0x14072f5b9: sub rdx, rsi
    rdx = t61;

    // 0x14072f5bc: sub rdx, rcx
    rdx = v6427;

    // 0x14072f5bf: or r15, r10
    r15 = v6371;

    // 0x14072f5c2: or r15, r11
    r15 = v6304;

    // 0x14072f5c9: add rdx, rcx
    rdx = v6421;

    // 0x14072f5cc: add rdx, rsi
    rdx = v6401;

    // 0x14072f5d3: mov rax, qword ptr [rbp - 0x108]
    rax = v3393;

    // 0x14072f5da: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3512;

    // 0x14072f5e1: sub rax, rcx
    rax = v6488;

    // 0x14072f5e4: mov r14, r15
    r14 = v6450;

    // 0x14072f5e7: or r14, rdi
    r14 = v6269;

    // 0x14072f5ee: add r14, rcx
    r14 = v6490;

    // 0x14072f5f1: mov rdx, r8
    rdx = v6212;

    // 0x14072f5f6: mov r12, qword ptr [rbp - 0x40]
    r12 = v3419;

    // 0x14072f5fa: or eax, r12d
    rax = t62;

    // 0x14072f5fd: lea ecx, [r8 + r12]
    rcx = t63;

    // 0x14072f601: mov esi, ecx
    rsi = t63;

    // 0x14072f605: mov ebx, r12d
    rbx = t64;

    // 0x14072f60d: and ebx, eax
    rbx = t65;

    // 0x14072f60f: and esi, eax
    rsi = t66;

    // 0x14072f619: mov r11, r8
    r11 = v6212;

    // 0x14072f620: mov rax, r12
    rax = v6525;

    // 0x14072f623: shr rax, 0x16
    rax = t67;

    // 0x14072f627: mov r8d, eax
    r8 = t68;

    // 0x14072f62a: and r8d, r10d
    r8 = t69;

    // 0x14072f62d: lea r13d, [r11 + rax]
    r13 = t70;

    // 0x14072f631: or eax, r11d
    rax = t71;

    // 0x14072f640: seta bl
    rbx = t72;

    // 0x14072f643: add r13d, edi
    r13 = t70;

    // 0x14072f646: mov esi, r13d
    rsi = t70;

    // 0x14072f649: and esi, r10d
    rsi = t73;

    // 0x14072f64f: sub r13d, ebx
    r13 = t74;

    // 0x14072f652: and r10d, r13d
    r10 = t75;

    // 0x14072f655: shl r13, 0x16
    r13 = t76;

    // 0x14072f659: or rcx, r13
    rcx = v6695;

    // 0x14072f664: shr r12, 0x2c
    r12 = t77;

    // 0x14072f66b: or r13d, r12d
    r13 = t78;

    // 0x14072f69c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6223;

    // 0x14072f6ac: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2673;

    // 0x14072f6ba: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6469;

    // 0x14072f6c6: mov r14, rsi
    r14 = v6831;

    // 0x14072f6c9: seta dl
    rdx = t79;

    // 0x14072f6cc: add eax, ebx
    rax = t80;

    // 0x14072f6ce: neg eax
    rax = t81;

    // 0x14072f6d7: sete sil
    rsi = t82;

    // 0x14072f6db: and esi, ebx
    rsi = t83;

    // 0x14072f6dd: or esi, edx
    rsi = t84;

    // 0x14072f6df: add esi, r13d
    rsi = t85;

    // 0x14072f6e2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6709;

    // 0x14072f6e6: add edx, r12d
    rdx = t86;

    // 0x14072f6e9: add edx, r8d
    rdx = t86;

    // 0x14072f6ec: sub edx, esi
    rdx = t87;

    // 0x14072f6f8: and rcx, rax
    rcx = t88;

    // 0x14072f6fb: shl rdx, 0x2c
    rdx = t89;

    // 0x14072f6ff: or rcx, rdx
    rcx = t90;

    // 0x14072f702: mov r10, qword ptr [rbp - 0x50]
    r10 = v3460;

    // 0x14072f706: mov rax, r10
    rax = v6993;

    // 0x14072f709: sub rax, rcx
    rax = t91;

    // 0x14072f70c: mov r9, qword ptr [rbp - 0x70]
    r9 = v4938;

    // 0x14072f714: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3434;

    // 0x14072f71b: sub rdx, rcx
    rdx = t92;

    // 0x14072f71e: add rcx, rax
    rcx = v6986;

    // 0x14072f721: sub rdx, rax
    rdx = v7013;

    // 0x14072f728: add rdx, rcx
    rdx = v7021;

    // 0x14072f732: mov rax, qword ptr [rbp - 0x128]
    rax = v3213;

    // 0x14072f739: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3660;

    // 0x14072f747: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2794;

    // 0x14072f751: add rax, rdx
    rax = v7060;

    // 0x14072f754: sub rcx, rdx
    rcx = v7078;

    // 0x14072f75b: add rcx, rax
    rcx = v7086;

    // 0x14072f765: mov r12, qword ptr [rbp - 0x48]
    r12 = v3220;

    // 0x14072f77f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3447;

    // 0x14072f786: imul rdx, r8
    rdx = t93;

    // 0x14072f790: mov rsi, rax
    rsi = v7150;

    // 0x14072f793: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5821;

    // 0x14072f797: or rsi, rbx
    rsi = v7157;

    // 0x14072f79a: imul rsi, r8
    rsi = v7142;

    // 0x14072f7a8: imul rdi, rsi
    rdi = t94;

    // 0x14072f7ac: add rdi, rdx
    rdi = t95;

    // 0x14072f7b9: imul rdx, r8
    rdx = t96;

    // 0x14072f7bd: imul rsi, rcx
    rsi = t97;

    // 0x14072f7c1: add rsi, rdx
    rsi = t98;

    // 0x14072f7c4: mov r15, qword ptr [rbp - 0x20]
    r15 = v6360;

    // 0x14072f7cc: add rsi, rdi
    rsi = v7178;

    // 0x14072f7d6: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3486;

    // 0x14072f7ee: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3473;

    // 0x14072f808: mov rcx, rsi
    rcx = v7261;

    // 0x14072f80b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3963;

    // 0x14072f815: or rsi, rax
    rsi = v7150;

    // 0x14072f818: mov eax, dword ptr [rbp - 0x5c]
    rax = t99;

    // 0x14072f81b: and al, byte ptr [rbp - 2]
    rax = t100;

    // 0x14072f81e: and al, byte ptr [rbp - 0x80]
    rax = t101;

    // 0x14072f824: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5342;

    // 0x14072f82d: mov rax, rsi
    rax = v7280;

    // 0x14072f830: mov r8, qword ptr [rbp - 0x28]
    r8 = v6151;

    // 0x14072f834: or rax, r8
    rax = v7315;

    // 0x14072f837: or rax, rdi
    rax = v7319;

    // 0x14072f83a: imul rcx, rax
    rcx = v7269;

    // 0x14072f83e: mul rdx
    rax = v7253;

    // 0x14072f841: add rdx, rcx
    rdx = v7333;

    // 0x14072f860: mov rdx, r10
    rdx = v6993;

    // 0x14072f863: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3967;

    // 0x14072f86a: sub rdx, rcx
    rdx = v7388;

    // 0x14072f86d: mov rax, rdx
    rax = v7392;

    // 0x14072f874: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3499;

    // 0x14072f87b: sub rsi, rcx
    rsi = v7406;

    // 0x14072f87e: sub rsi, rax
    rsi = v7408;

    // 0x14072f886: add rcx, rax
    rcx = v7402;

    // 0x14072f889: sub rdx, rax
    rdx = v7392;

    // 0x14072f88c: add rcx, rsi
    rcx = v7424;

    // 0x14072f88f: sub rdx, rsi
    rdx = v7436;

    // 0x14072f896: add rdx, rcx
    rdx = v7444;

    // 0x14072f8aa: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3354;

    // 0x14072f8b4: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5299;

    // 0x14072f8bf: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6087;

    // 0x14072f8c6: sub rdx, rax
    rdx = v7503;

    // 0x14072f8e0: add rdx, rax
    rdx = v7529;

    // 0x14072f8e7: mov r10, r8
    r10 = v7317;

    // 0x14072f8ea: add rdx, rcx
    rdx = v7531;

    // 0x14072f919: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4697;

    // 0x14072f93c: add rcx, rdx
    rcx = v7607;

    // 0x14072f943: sub rdx, rcx
    rdx = v7603;

    // 0x14072f950: add rsi, rdx
    rsi = v7629;

    // 0x14072f95b: sub rdx, rsi
    rdx = v7621;

    // 0x14072f95e: add r11, rdx
    r11 = v6814;

    // 0x14072f965: mov r8, rbx
    r8 = v7159;

    // 0x14072f968: or r8, qword ptr [rbp - 0x78]
    r8 = v5882;

    // 0x14072f96c: sub rdx, r11
    rdx = v7643;

    // 0x14072f979: add rdi, rdx
    rdi = v7680;

    // 0x14072f980: sub rdx, rdi
    rdx = v7672;

    // 0x14072f98d: add r8, rdx
    r8 = v7702;

    // 0x14072f994: add rax, qword ptr [rbp - 0x130]
    rax = v2792;

    // 0x14072f99b: add rax, rcx
    rax = v7716;

    // 0x14072f99e: add rax, rsi
    rax = v7724;

    // 0x14072f9a1: add rax, r11
    rax = v7732;

    // 0x14072f9a4: add rax, rdi
    rax = v7740;

    // 0x14072f9a7: add rax, r8
    rax = v7748;

    // 0x14072f9bb: mov r12, r14
    r12 = v6879;

    // 0x14072f9c5: pop rbp
    rbp = v2057;

    // 0x140468ba8: mov rsp, r12
    rsp = v7782;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6384;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6855;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6513;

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
    r9 = v7041;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7106;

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
    rbx = v7210;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7464;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7816;

    // 0x14014ff7b: mov rax, rcx
    rax = v7810;

    // 0x14014ff88: mov r10, rsi
    r10 = v7944;

    // 0x14014ff8b: imul r10, r8
    r10 = t102;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7952;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t103;

    // 0x14014ff96: mov rcx, r10
    rcx = v7952;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t104;

    // 0x14014ff9d: shr rbx, cl
    rbx = t105;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7866;

    // 0x14014ffa3: xor rbx, r10
    rbx = t106;

    // 0x14014ffa6: imul rbx, r8
    rbx = t107;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t108;

    // 0x14014ffb1: or rax, r9
    rax = v7840;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t109;

    // 0x14014ffc9: neg rcx
    rcx = t110;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t111;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t112;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t113;

    // 0x14014fff8: imul rdx, rbx
    rdx = t114;

    // 0x140150003: sub r9, rdx
    r9 = t115;

    // 0x140150006: mov rdx, rax
    rdx = v8008;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t116;
    *(uint8_t*)0x7fff001fee4e = t117;
    *(uint8_t*)0x7fff001fee4d = t118;
    *(uint8_t*)0x7fff001fee4c = t119;
    *(uint8_t*)0x7fff001fee4b = t120;
    *(uint8_t*)0x7fff001fee4a = t121;
    *(uint8_t*)0x7fff001fee49 = t122;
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
    *(uint8_t*)0x7fff001fee77 = t123;
    *(uint8_t*)0x7fff001fee76 = t124;
    *(uint8_t*)0x7fff001fee75 = t125;
    *(uint8_t*)0x7fff001fee74 = t126;
    *(uint8_t*)0x7fff001fee73 = t127;
    *(uint8_t*)0x7fff001fee72 = t128;
    *(uint8_t*)0x7fff001fee71 = t129;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t130;
    *(uint8_t*)0x7fff001fee96 = t131;
    *(uint8_t*)0x7fff001fee95 = t132;
    *(uint8_t*)0x7fff001fee94 = t133;
    *(uint8_t*)0x7fff001fee93 = t134;
    *(uint8_t*)0x7fff001fee92 = t135;
    *(uint8_t*)0x7fff001fee91 = t136;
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
    *(uint8_t*)0x7fff001feecf = t137;
    *(uint8_t*)0x7fff001feece = t138;
    *(uint8_t*)0x7fff001feecd = t139;
    *(uint8_t*)0x7fff001feecc = t140;
    *(uint8_t*)0x7fff001feecb = t141;
    *(uint8_t*)0x7fff001feeca = t142;
    *(uint8_t*)0x7fff001feec9 = t143;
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
    *(uint8_t*)0x7fff001fee27 = t144;
    *(uint8_t*)0x7fff001fee26 = t145;
    *(uint8_t*)0x7fff001fee25 = t146;
    *(uint8_t*)0x7fff001fee24 = t147;
    *(uint8_t*)0x7fff001fee23 = t148;
    *(uint8_t*)0x7fff001fee22 = t149;
    *(uint8_t*)0x7fff001fee21 = t150;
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
    *(uint8_t*)0x7fff001fef2f = t151;
    *(uint8_t*)0x7fff001fef2e = t152;
    *(uint8_t*)0x7fff001fef2d = t153;
    *(uint8_t*)0x7fff001fef2c = t154;
    *(uint8_t*)0x7fff001fef2b = t155;
    *(uint8_t*)0x7fff001fef2a = t156;
    *(uint8_t*)0x7fff001fef29 = t157;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t158;
    *(uint8_t*)0x7fff001fef3e = t159;
    *(uint8_t*)0x7fff001fef3d = t160;
    *(uint8_t*)0x7fff001fef3c = t161;
    *(uint8_t*)0x7fff001fef3b = t162;
    *(uint8_t*)0x7fff001fef3a = t163;
    *(uint8_t*)0x7fff001fef39 = t164;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t165;
    *(uint8_t*)0x7fff001fef46 = t166;
    *(uint8_t*)0x7fff001fef45 = t167;
    *(uint8_t*)0x7fff001fef44 = t168;
    *(uint8_t*)0x7fff001fef43 = t169;
    *(uint8_t*)0x7fff001fef42 = t170;
    *(uint8_t*)0x7fff001fef41 = t171;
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
    *(uint8_t*)0x7fff001fef67 = t172;
    *(uint8_t*)0x7fff001fef66 = t173;
    *(uint8_t*)0x7fff001fef65 = t174;
    *(uint8_t*)0x7fff001fef64 = t175;
    *(uint8_t*)0x7fff001fef63 = t176;
    *(uint8_t*)0x7fff001fef62 = t177;
    *(uint8_t*)0x7fff001fef61 = t178;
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
    *(uint8_t*)0x7fff001fef97 = t179;
    *(uint8_t*)0x7fff001fef96 = t180;
    *(uint8_t*)0x7fff001fef95 = t181;
    *(uint8_t*)0x7fff001fef94 = t182;
    *(uint8_t*)0x7fff001fef93 = t183;
    *(uint8_t*)0x7fff001fef92 = t184;
    *(uint8_t*)0x7fff001fef91 = t185;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t186;
    *(uint8_t*)0x7fff001fef9e = t187;
    *(uint8_t*)0x7fff001fef9d = t188;
    *(uint8_t*)0x7fff001fef9c = t189;
    *(uint8_t*)0x7fff001fef9b = t190;
    *(uint8_t*)0x7fff001fef9a = t191;
    *(uint8_t*)0x7fff001fef99 = t192;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t193;
    *(uint8_t*)0x7fff001fefb6 = t194;
    *(uint8_t*)0x7fff001fefb5 = t195;
    *(uint8_t*)0x7fff001fefb4 = t196;
    *(uint8_t*)0x7fff001fefb3 = t197;
    *(uint8_t*)0x7fff001fefb2 = t198;
    *(uint8_t*)0x7fff001fefb1 = t199;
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

    // 0x140469333: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14181095f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141810970: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14072e9be: push rbp
    *(uint8_t*)0x7fff001fee37 = t172;
    *(uint8_t*)0x7fff001fee36 = t173;
    *(uint8_t*)0x7fff001fee35 = t174;
    *(uint8_t*)0x7fff001fee34 = t175;
    *(uint8_t*)0x7fff001fee33 = t176;
    *(uint8_t*)0x7fff001fee32 = t177;
    *(uint8_t*)0x7fff001fee31 = t178;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14072e9d9: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x14072ea6b: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072ea71: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x2c1f0;

    // 0x14072eaac: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072eaba: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072eacd: cmp edx, esi
    *(bytes<0>*)<sym> = 0x2c1ea6;

    // 0x14072eb01: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd27595cb50d832e1;

    // 0x14072eb15: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd27595cb50d832e2;

    // 0x14072eb5c: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x14;
    *(uint8_t*)0x7fff001fed0e = 0xa;
    *(uint8_t*)0x7fff001fed0d = 0x4b;
    *(uint8_t*)0x7fff001fed0c = 0x7;
    *(uint8_t*)0x7fff001fed0b = 0xa9;
    *(uint8_t*)0x7fff001fed0a = 0x82;
    *(uint8_t*)0x7fff001fed09 = 0xc1;
    *(uint64_t*)0x7fff001fed08 = v3213;

    // 0x14072eb6a: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x14072eb75: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xe3;
    *(uint8_t*)0x7fff001fed76 = 0x46;
    *(uint8_t*)0x7fff001fed75 = 0x97;
    *(uint8_t*)0x7fff001fed74 = 0x97;
    *(uint8_t*)0x7fff001fed73 = 0x8f;
    *(uint8_t*)0x7fff001fed72 = 0xab;
    *(uint8_t*)0x7fff001fed71 = 0x76;
    *(uint64_t*)0x7fff001fed70 = v3354;

    // 0x14072eb81: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t200;
    *(uint8_t*)0x7fff001fedfe = t201;
    *(uint8_t*)0x7fff001fedfd = t202;
    *(uint8_t*)0x7fff001fedfc = t203;
    *(uint8_t*)0x7fff001fedfb = t204;
    *(uint8_t*)0x7fff001fedfa = t205;
    *(uint8_t*)0x7fff001fedf9 = t206;
    *(uint64_t*)0x7fff001fedf8 = v3367;

    // 0x14072eb8a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t207;
    *(uint8_t*)0x7fff001fedde = t208;
    *(uint8_t*)0x7fff001feddd = t209;
    *(uint8_t*)0x7fff001feddc = t210;
    *(uint8_t*)0x7fff001feddb = t211;
    *(uint8_t*)0x7fff001fedda = t212;
    *(uint8_t*)0x7fff001fedd9 = t213;
    *(uint64_t*)0x7fff001fedd8 = v3380;

    // 0x14072eb93: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3393;

    // 0x14072eb9f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t214;
    *(uint8_t*)0x7fff001fed3e = t215;
    *(uint8_t*)0x7fff001fed3d = t216;
    *(uint8_t*)0x7fff001fed3c = t217;
    *(uint8_t*)0x7fff001fed3b = t218;
    *(uint8_t*)0x7fff001fed3a = t219;
    *(uint8_t*)0x7fff001fed39 = t220;
    *(uint64_t*)0x7fff001fed38 = v3406;

    // 0x14072ebae: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t221;
    *(uint8_t*)0x7fff001fedf6 = t222;
    *(uint8_t*)0x7fff001fedf5 = t223;
    *(uint8_t*)0x7fff001fedf4 = t224;
    *(uint8_t*)0x7fff001fedf3 = t225;
    *(uint8_t*)0x7fff001fedf2 = t226;
    *(uint8_t*)0x7fff001fedf1 = t227;
    *(uint64_t*)0x7fff001fedf0 = v3419;

    // 0x14072ebc2: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t228;
    *(uint8_t*)0x7fff001fed16 = t229;
    *(uint8_t*)0x7fff001fed15 = t230;
    *(uint8_t*)0x7fff001fed14 = t231;
    *(uint8_t*)0x7fff001fed13 = t232;
    *(uint8_t*)0x7fff001fed12 = t233;
    *(uint8_t*)0x7fff001fed11 = t234;
    *(uint64_t*)0x7fff001fed10 = v3434;

    // 0x14072ebd1: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t235;
    *(uint8_t*)0x7fff001fed7e = t236;
    *(uint8_t*)0x7fff001fed7d = t237;
    *(uint8_t*)0x7fff001fed7c = t238;
    *(uint8_t*)0x7fff001fed7b = t239;
    *(uint8_t*)0x7fff001fed7a = t240;
    *(uint8_t*)0x7fff001fed79 = t241;
    *(uint64_t*)0x7fff001fed78 = v3447;

    // 0x14072ebe0: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t242;
    *(uint8_t*)0x7fff001fede6 = t243;
    *(uint8_t*)0x7fff001fede5 = t244;
    *(uint8_t*)0x7fff001fede4 = t245;
    *(uint8_t*)0x7fff001fede3 = t246;
    *(uint8_t*)0x7fff001fede2 = t247;
    *(uint8_t*)0x7fff001fede1 = t248;
    *(uint64_t*)0x7fff001fede0 = v3460;

    // 0x14072ebec: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3473;

    // 0x14072ebfb: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3486;

    // 0x14072ec0a: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t249;
    *(uint8_t*)0x7fff001fecee = t250;
    *(uint8_t*)0x7fff001feced = t251;
    *(uint8_t*)0x7fff001fecec = t252;
    *(uint8_t*)0x7fff001feceb = t253;
    *(uint8_t*)0x7fff001fecea = t254;
    *(uint8_t*)0x7fff001fece9 = t255;
    *(uint64_t*)0x7fff001fece8 = v3499;

    // 0x14072ec15: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3512;

    // 0x14072ec2a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3527;

    // 0x14072ec45: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x78fc3408d1aa5b41;

    // 0x14072ec48: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14072ec58: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x78fc3408d1aa5b42;

    // 0x14072eca6: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x33;
    *(uint8_t*)0x7fff001fed1e = 0x46;
    *(uint8_t*)0x7fff001fed1d = 0xa4;
    *(uint8_t*)0x7fff001fed1c = 0x35;
    *(uint8_t*)0x7fff001fed1b = 0xec;
    *(uint8_t*)0x7fff001fed1a = 0xa8;
    *(uint8_t*)0x7fff001fed19 = 0xae;
    *(uint64_t*)0x7fff001fed18 = v3660;

    // 0x14072ecb7: mov qword ptr [r9 + r8], r10
    *(uint64_t*)0x7fff001fecd0 = v3660;

    // 0x14072ecfd: mov dword ptr [r9 + r8], edi
    *(uint32_t*)0x7fff001fecd0 = 0x7b794b24;

    // 0x14072ed31: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x14072ed3b: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3580;

    // 0x14072ed97: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x5a047add1a85db12;

    // 0x14072edaf: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3967;

    // 0x14072ede3: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4035;

    // 0x14072ee3f: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3963;

    // 0x14072ee4d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4157;

    // 0x14072ee76: cmp rdx, rcx
    *(bytes<0>*)<sym> = t256;

    // 0x14072ee79: adc eax, 0
    *(bytes<0>*)<sym> = t257;

    // 0x14072ee86: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t258;
    *(uint8_t*)0x7fff001fee06 = t259;
    *(uint8_t*)0x7fff001fee05 = t260;
    *(uint8_t*)0x7fff001fee04 = t261;
    *(uint8_t*)0x7fff001fee03 = t262;
    *(uint8_t*)0x7fff001fee02 = t263;
    *(uint8_t*)0x7fff001fee01 = t264;
    *(uint64_t*)0x7fff001fee00 = v4231;

    // 0x14072eea1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t265;
    *(uint8_t*)0x7fff001fee0e = t266;
    *(uint8_t*)0x7fff001fee0d = t267;
    *(uint8_t*)0x7fff001fee0c = t268;
    *(uint8_t*)0x7fff001fee0b = t269;
    *(uint8_t*)0x7fff001fee0a = t270;
    *(uint8_t*)0x7fff001fee09 = t271;
    *(uint64_t*)0x7fff001fee08 = v4272;

    // 0x14072eeb2: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x8b;
    *(uint8_t*)0x7fff001fed46 = 0x18;
    *(uint8_t*)0x7fff001fed45 = 0x5b;
    *(uint8_t*)0x7fff001fed44 = 0x10;
    *(uint8_t*)0x7fff001fed43 = 0xc1;
    *(uint8_t*)0x7fff001fed42 = 0x7;
    *(uint8_t*)0x7fff001fed41 = 0x5f;
    *(uint64_t*)0x7fff001fed40 = v4289;

    // 0x14072eec8: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x5d;
    *(uint8_t*)0x7fff001fed8e = 0x85;
    *(uint8_t*)0x7fff001fed8d = 0x69;
    *(uint8_t*)0x7fff001fed8c = 0x72;
    *(uint8_t*)0x7fff001fed8b = 0xe5;
    *(uint8_t*)0x7fff001fed8a = 0xb6;
    *(uint8_t*)0x7fff001fed89 = 0xbe;
    *(uint64_t*)0x7fff001fed88 = v4316;

    // 0x14072eed3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4335;

    // 0x14072f000: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7b70bd06d68cc9fb;

    // 0x14072f010: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4697;

    // 0x14072f0c9: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x46;
    *(uint8_t*)0x7fff001fedee = 0xdb;
    *(uint8_t*)0x7fff001feded = 0x86;
    *(uint8_t*)0x7fff001fedec = 0xb8;
    *(uint8_t*)0x7fff001fedeb = 0x28;
    *(uint8_t*)0x7fff001fedea = 0xea;
    *(uint8_t*)0x7fff001fede9 = 0x96;
    *(uint64_t*)0x7fff001fede8 = v3220;

    // 0x14072f0e1: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4938;

    // 0x14072f12c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xedfc0db3642a2ef6;

    // 0x14072f141: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5045;

    // 0x14072f177: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x3f;
    *(uint8_t*)0x7fff001fed56 = 0xca;
    *(uint8_t*)0x7fff001fed55 = 0x29;
    *(uint8_t*)0x7fff001fed54 = 0xed;
    *(uint8_t*)0x7fff001fed53 = 0x19;
    *(uint8_t*)0x7fff001fed52 = 0x7e;
    *(uint8_t*)0x7fff001fed51 = 0x80;
    *(uint64_t*)0x7fff001fed50 = v5116;

    // 0x14072f210: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5299;

    // 0x14072f22d: cmp rdx, rcx
    *(bytes<0>*)<sym> = t272;

    // 0x14072f237: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5342;

    // 0x14072f277: cmp r8, rcx
    *(bytes<0>*)<sym> = t273;

    // 0x14072f27d: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t274;
    *(uint8_t*)0x7fff001fee2e = t274;

    // 0x14072f2ac: mov ebx, r15d
    *(bytes<0>*)<sym> = t275;

    // 0x14072f2c3: cmp r8, rcx
    *(bytes<0>*)<sym> = t276;

    // 0x14072f2c9: mov r15d, edx
    *(bytes<0>*)<sym> = t277;

    // 0x14072f2cc: mov dword ptr [rbp - 0x5c], edx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t278;
    *(uint32_t*)0x7fff001fedd4 = t277;

    // 0x14072f307: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5316;

    // 0x14072f3c8: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5821;

    // 0x14072f3f8: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5882;

    // 0x14072f43e: mov qword ptr [rcx + rbx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5950;

    // 0x14072f45c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfa51e49611f37411;

    // 0x14072f4a0: movups xmmword ptr [rbx + rcx], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x5d;
    *(uint8_t*)0x7fff001fecd6 = 0x85;
    *(uint8_t*)0x7fff001fecd5 = 0x69;
    *(uint8_t*)0x7fff001fecd4 = 0x72;
    *(uint8_t*)0x7fff001fecd3 = 0xe5;
    *(uint8_t*)0x7fff001fecd2 = 0xb6;
    *(uint8_t*)0x7fff001fecd1 = 0xbe;
    *(uint128_t*)0x7fff001fecd0 = 0x5d856972e5b6be2c;

    // 0x14072f4ae: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x2d;
    *(uint8_t*)0x7fff001fee06 = 0x68;
    *(uint8_t*)0x7fff001fee05 = 0x6f;
    *(uint8_t*)0x7fff001fee04 = 0x42;
    *(uint8_t*)0x7fff001fee03 = 0x16;
    *(uint8_t*)0x7fff001fee02 = 0x34;
    *(uint8_t*)0x7fff001fee01 = 0xb7;
    *(uint64_t*)0x7fff001fee00 = v6087;

    // 0x14072f4ed: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6151;

    // 0x14072f50a: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xe3;
    *(uint8_t*)0x7fff001fee1e = 0x46;
    *(uint8_t*)0x7fff001fee1d = 0x97;
    *(uint8_t*)0x7fff001fee1c = 0x97;
    *(uint8_t*)0x7fff001fee1b = 0x8f;
    *(uint8_t*)0x7fff001fee1a = 0xab;
    *(uint8_t*)0x7fff001fee19 = 0x76;
    *(uint64_t*)0x7fff001fee18 = v6223;

    // 0x14072f555: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6306;

    // 0x14072f586: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6360;

    // 0x14072f5cf: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t279;
    *(uint8_t*)0x7fff001fedde = t280;
    *(uint8_t*)0x7fff001feddd = t281;
    *(uint8_t*)0x7fff001feddc = t282;
    *(uint8_t*)0x7fff001feddb = t283;
    *(uint8_t*)0x7fff001fedda = t284;
    *(uint8_t*)0x7fff001fedd9 = t285;
    *(uint64_t*)0x7fff001fedd8 = v6469;

    // 0x14072f5fa: or eax, r12d
    *(bytes<0>*)<sym> = t286;

    // 0x14072f5fd: lea ecx, [r8 + r12]
    *(bytes<0>*)<sym> = t286;

    // 0x14072f605: mov ebx, r12d
    *(bytes<0>*)<sym> = t286;

    // 0x14072f60d: and ebx, eax
    *(bytes<0>*)<sym> = t287;

    // 0x14072f60f: and esi, eax
    *(bytes<0>*)<sym> = t288;

    // 0x14072f627: mov r8d, eax
    *(bytes<0>*)<sym> = t289;

    // 0x14072f62a: and r8d, r10d
    *(bytes<0>*)<sym> = t290;

    // 0x14072f62d: lea r13d, [r11 + rax]
    *(bytes<0>*)<sym> = t289;

    // 0x14072f631: or eax, r11d
    *(bytes<0>*)<sym> = t289;

    // 0x14072f636: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072f63e: cmp ecx, esi
    *(bytes<0>*)<sym> = t291;

    // 0x14072f649: and esi, r10d
    *(bytes<0>*)<sym> = t292;

    // 0x14072f64f: sub r13d, ebx
    *(bytes<0>*)<sym> = t293;

    // 0x14072f652: and r10d, r13d
    *(bytes<0>*)<sym> = t294;

    // 0x14072f660: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6709;

    // 0x14072f66b: or r13d, r12d
    *(bytes<0>*)<sym> = t295;

    // 0x14072f670: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072f67c: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072f68f: cmp r10d, esi
    *(bytes<0>*)<sym> = t296;

    // 0x14072f6a8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x92;
    *(uint8_t*)0x7fff001fedf6 = 0x7a;
    *(uint8_t*)0x7fff001fedf5 = 0xf;
    *(uint8_t*)0x7fff001fedf4 = 0x64;
    *(uint8_t*)0x7fff001fedf3 = 0xf1;
    *(uint8_t*)0x7fff001fedf2 = 0xa;
    *(uint8_t*)0x7fff001fedf1 = 0x26;
    *(uint64_t*)0x7fff001fedf0 = v6818;

    // 0x14072f6b3: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = 0x92;
    *(uint8_t*)0x7fff001fee46 = 0x7a;
    *(uint8_t*)0x7fff001fee45 = 0xf;
    *(uint8_t*)0x7fff001fee44 = 0x64;
    *(uint8_t*)0x7fff001fee43 = 0xf1;
    *(uint8_t*)0x7fff001fee42 = 0xa;
    *(uint8_t*)0x7fff001fee41 = 0x26;
    *(uint64_t*)0x7fff001fee40 = v6818;

    // 0x14072f6b6: mov qword ptr [rsi + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6384;

    // 0x14072f6be: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
    *(uint64_t*)0x7fff001fee70 = v6855;

    // 0x14072f6c2: mov qword ptr [rsi + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6513;

    // 0x14072f6cc: add eax, ebx
    *(bytes<0>*)<sym> = t304;

    // 0x14072f6ce: neg eax
    *(bytes<0>*)<sym> = t305;

    // 0x14072f6d2: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t306;

    // 0x14072f6db: and esi, ebx
    *(bytes<0>*)<sym> = t307;

    // 0x14072f6dd: or esi, edx
    *(bytes<0>*)<sym> = t308;

    // 0x14072f6df: add esi, r13d
    *(bytes<0>*)<sym> = t309;

    // 0x14072f6e6: add edx, r12d
    *(bytes<0>*)<sym> = t295;

    // 0x14072f6ec: sub edx, esi
    *(bytes<0>*)<sym> = t310;

    // 0x14072f72b: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t311;
    *(uint8_t*)0x7fff001fef2e = t312;
    *(uint8_t*)0x7fff001fef2d = t313;
    *(uint8_t*)0x7fff001fef2c = t314;
    *(uint8_t*)0x7fff001fef2b = t315;
    *(uint8_t*)0x7fff001fef2a = t316;
    *(uint8_t*)0x7fff001fef29 = t317;
    *(uint64_t*)0x7fff001fef28 = v7041;

    // 0x14072f75e: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x14;
    *(uint8_t*)0x7fff001fef36 = 0xa;
    *(uint8_t*)0x7fff001fef35 = 0x4b;
    *(uint8_t*)0x7fff001fef34 = 0x7;
    *(uint8_t*)0x7fff001fef33 = 0xa9;
    *(uint8_t*)0x7fff001fef32 = 0x82;
    *(uint8_t*)0x7fff001fef31 = 0xc1;
    *(uint64_t*)0x7fff001fef30 = v7106;

    // 0x14072f7cf: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t318;
    *(uint8_t*)0x7fff001fef96 = t319;
    *(uint8_t*)0x7fff001fef95 = t320;
    *(uint8_t*)0x7fff001fef94 = t321;
    *(uint8_t*)0x7fff001fef93 = t322;
    *(uint8_t*)0x7fff001fef92 = t323;
    *(uint8_t*)0x7fff001fef91 = t324;
    *(uint64_t*)0x7fff001fef90 = v7210;

    // 0x14072f818: mov eax, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t277;

    // 0x14072f852: mov qword ptr [r14 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7358;

    // 0x14072f859: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7350;

    // 0x14072f899: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7464;

    // 0x14072f8ed: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7545;

    // 0x14072f908: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7574;

    // 0x140468bab: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x140468bb0;

    // 0x140468bb8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x8b;
    *(uint64_t*)0x7fff001feff8 = 0x140468bbc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t325;
    *(uint8_t*)0x7fff001feff6 = t326;
    *(uint8_t*)0x7fff001feff5 = t327;
    *(uint8_t*)0x7fff001feff4 = t328;
    *(uint8_t*)0x7fff001feff3 = t329;
    *(uint8_t*)0x7fff001feff2 = t330;
    *(uint8_t*)0x7fff001feff1 = t331;
    *(uint64_t*)0x7fff001feff0 = v7822;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t332;
    *(uint8_t*)0x7fff001fefee = t333;
    *(uint8_t*)0x7fff001fefed = t334;
    *(uint8_t*)0x7fff001fefec = t335;
    *(uint8_t*)0x7fff001fefeb = t336;
    *(uint8_t*)0x7fff001fefea = t337;
    *(uint8_t*)0x7fff001fefe9 = t338;
    *(uint64_t*)0x7fff001fefe8 = v7830;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t339;
    *(uint8_t*)0x7fff001fefe6 = t340;
    *(uint8_t*)0x7fff001fefe5 = t341;
    *(uint8_t*)0x7fff001fefe4 = t342;
    *(uint8_t*)0x7fff001fefe3 = t343;
    *(uint8_t*)0x7fff001fefe2 = t344;
    *(uint8_t*)0x7fff001fefe1 = t345;
    *(uint64_t*)0x7fff001fefe0 = v7862;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t346;
    *(uint8_t*)0x7fff001fefde = t347;
    *(uint8_t*)0x7fff001fefdd = t348;
    *(uint8_t*)0x7fff001fefdc = t349;
    *(uint8_t*)0x7fff001fefdb = t350;
    *(uint8_t*)0x7fff001fefda = t351;
    *(uint8_t*)0x7fff001fefd9 = t352;
    *(uint64_t*)0x7fff001fefd8 = v7860;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;
```
