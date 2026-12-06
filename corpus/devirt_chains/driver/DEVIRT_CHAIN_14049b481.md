# Devirtualized pseudocode — chain driver_14049b481

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049b481` |
| seed | `0x1045dd01721dcb0c` |
| insns_emulated | `4000` |
| expected_insns | `7215` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf2f3326b645f6ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1285 |
| raw mem_writes | 6598 |
| stmts after lifting | 2847 |
| constant-only writes before fold | 1853 |
| constant-only writes after fold  | 1853 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 1079 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.91 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x12a79bce1fb4ac33
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xf2f3326b645f6ec
```

## CSE common sub-expressions

```
    t1 = (v2917 - v2883)
    t2 = (v2927 - v2889)
    t3 = (v2937 + v2929)
    t4 = (v2953 + v2883)
    t5 = (v2919 - v3311)
    t6 = (v3326 + v3318)
    t7 = (v3311 + v2883)
    t8 = (v3340 - v3382)
    t9 = (v3375 + v3384)
   t10 = (v3411 + v3403)
   t11 = (v3835 - v3821)
   t12 = (v3821 + v3825)
   t13 = (v3868 + v2883)
   t14 = (v3870 + v3861)
   t15 = (v3897 - v3825)
   t16 = (v3911 - v3907)
   t17 = (v3907 + v3825)
   t18 = (v3946 + v3953)
   t19 = (v3963 + v3955)
   t20 = (v3977 - v3973)
   t21 = (v3973 + v3825)
   t22 = (v4003 + v3953)
   t23 = (v4020 + v4010)
   t24 = (v4034 - v4030)
   t25 = (v4030 + v3825)
   t26 = (v4282 + v4018)
   t27 = (v4297 + v4289)
   t28 = (v4359 + v4018)
   t29 = (v4374 + v4366)
   t30 = (v4386 + v4018)
   t31 = (v4401 + v4393)
   t32 = (v4426 - v4422)
   t33 = (v4422 + v4318)
   t34 = (v4522 - v4518)
   t35 = (v4518 + v4318)
   t36 = (v4581 - v4577)
   t37 = (v4577 + v4318)
   t38 = (v4648 + v4018)
   t39 = (v4676 + v4668)
   t40 = -(v4577)
   t41 = concat(extract<63:8>(v5056), 0x20)
   t42 = zext<?>(v5277)
   t43 = zext<?>(v5341)
   t44 = zext<?>(v5415)
   t45 = zext<?>(v5488)
   t46 = zext<?>(v5619)
   t47 = zext<?>(v5713)
   t48 = (v5811 ^ v5807)
   t49 = (v5813 * v5807)
   t50 = (v5824 >> 0x3c)
   t51 = (v5850 >> 0x32)
   t52 = zext<?>(v5861)
   t53 = (v5854 >> (zext<64>(extract<7:0>(v5826)) & 0x3f))
   t54 = (v5864 ^ v5820)
   t55 = (v5871 * v5807)
   t56 = (v5884 ^ v5882)
   t57 = (v5886 * v5882)
   t58 = (v5897 >> 0x3c)
   t59 = (v5906 >> 0x32)
   t60 = zext<?>(v5917)
   t61 = (v5910 >> (zext<64>(extract<7:0>(v5899)) & 0x3f))
   t62 = (v5920 ^ v5893)
   t63 = (v5927 * v5882)
   t64 = (v5934 ^ v5878)
   t65 = concat(0x0, ((v5964 == 0) ? 0x1 : 0x0))
   t66 = zext<?>(v5968)
   t67 = (v5980 ^ v5978)
   t68 = (v5982 * v5978)
   t69 = (v5993 >> 0x3c)
   t70 = (v6002 >> 0x32)
   t71 = zext<?>(v6013)
   t72 = (v6006 >> (zext<64>(extract<7:0>(v5995)) & 0x3f))
   t73 = (v6016 ^ v5989)
   t74 = (v6023 * v5978)
   t75 = (v6030 ^ v5878)
   t76 = concat(0x0, ((v6056 == 0) ? 0x1 : 0x0))
   t77 = zext<?>(v6060)
   t78 = (v6072 ^ v6070)
   t79 = (v6074 * v6070)
   t80 = (v6085 >> 0x3c)
   t81 = (v6094 >> 0x32)
   t82 = zext<?>(v6107)
   t83 = (v6100 >> (zext<64>(extract<7:0>(v6087)) & 0x3f))
   t84 = (v6110 ^ v6096)
   t85 = (v6149 * v6070)
   t86 = (v6156 ^ v5878)
   t87 = zext<?>(v6169)
   t88 = concat(0x0, ((v6192 == 0) ? 0x1 : 0x0))
   t89 = zext<?>(v6196)
   t90 = zext<?>(v6326)
   t91 = (v7507 >> 0x14)
   t92 = (v7509 - v7541)
   t93 = (v7541 + v7560)
   t94 = (v7572 - v7564)
   t95 = -(v7582)
   t96 = -(v7590)
   t97 = -(v7903)
   t98 = (v7919 - v7903)
   t99 = (v7926 - v7913)
  t100 = (v7942 + v7934)
  t101 = (v7903 + v7956)
  t102 = -(v7956)
  t103 = zext<?>(v8084)
  t104 = (v8085 - v8092)
  t105 = (v8092 + v8102)
  t106 = (v8126 - v8116)
  t107 = (v8108 + v8128)
  t108 = (v8350 - v8116)
  t109 = -(v8342)
  t110 = zext<?>(v8473)
  t111 = zext<?>(v8476)
  t112 = zext<?>(v8484)
  t113 = (v9626 << 0x28)
  t114 = (v9650 * v9648)
  t115 = (v9656 >> 0x20)
  t116 = (v9665 >> 0x3c)
  t117 = (v9658 >> (zext<64>(extract<7:0>(v9667)) & 0x3f))
  t118 = (v9674 ^ v9652)
  t119 = (v9685 * v9648)
  t120 = (v9692 ^ v9639)
  t121 = (v9714 * v9696)
  t122 = (v9720 ^ v9716)
  t123 = (v9681 * v9696)
  t124 = (v9733 ^ v9683)
  t125 = zext<?>(v9744)
  t126 = (v9760 * v9696)
  t127 = (v9766 ^ v9639)
  t128 = (v9768 ^ v9762)
  t129 = (v9782 * v9696)
  t130 = (v9788 - v9784)
  t131 = extract<63:56>(v2048)
  t132 = extract<55:48>(v2048)
  t133 = extract<47:40>(v2048)
  t134 = extract<39:32>(v2048)
  t135 = extract<31:24>(v2048)
  t136 = extract<23:16>(v2048)
  t137 = extract<15:8>(v2048)
  t138 = extract<63:56>(v2050)
  t139 = extract<55:48>(v2050)
  t140 = extract<47:40>(v2050)
  t141 = extract<39:32>(v2050)
  t142 = extract<31:24>(v2050)
  t143 = extract<23:16>(v2050)
  t144 = extract<15:8>(v2050)
  t145 = extract<63:56>(v2054)
  t146 = extract<55:48>(v2054)
  t147 = extract<47:40>(v2054)
  t148 = extract<39:32>(v2054)
  t149 = extract<31:24>(v2054)
  t150 = extract<23:16>(v2054)
  t151 = extract<15:8>(v2054)
  t152 = extract<63:56>(v2058)
  t153 = extract<55:48>(v2058)
  t154 = extract<47:40>(v2058)
  t155 = extract<39:32>(v2058)
  t156 = extract<31:24>(v2058)
  t157 = extract<23:16>(v2058)
  t158 = extract<15:8>(v2058)
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2051)
  t167 = extract<55:48>(v2051)
  t168 = extract<47:40>(v2051)
  t169 = extract<39:32>(v2051)
  t170 = extract<31:24>(v2051)
  t171 = extract<23:16>(v2051)
  t172 = extract<15:8>(v2051)
  t173 = extract<63:56>(v2053)
  t174 = extract<55:48>(v2053)
  t175 = extract<47:40>(v2053)
  t176 = extract<39:32>(v2053)
  t177 = extract<31:24>(v2053)
  t178 = extract<23:16>(v2053)
  t179 = extract<15:8>(v2053)
  t180 = extract<63:56>(v2055)
  t181 = extract<55:48>(v2055)
  t182 = extract<47:40>(v2055)
  t183 = extract<39:32>(v2055)
  t184 = extract<31:24>(v2055)
  t185 = extract<23:16>(v2055)
  t186 = extract<15:8>(v2055)
  t187 = extract<63:56>(v2057)
  t188 = extract<55:48>(v2057)
  t189 = extract<47:40>(v2057)
  t190 = extract<39:32>(v2057)
  t191 = extract<31:24>(v2057)
  t192 = extract<23:16>(v2057)
  t193 = extract<15:8>(v2057)
  t194 = extract<63:56>(v2403)
  t195 = extract<55:48>(v2403)
  t196 = extract<47:40>(v2403)
  t197 = extract<39:32>(v2403)
  t198 = extract<31:24>(v2403)
  t199 = extract<23:16>(v2403)
  t200 = extract<15:8>(v2403)
  t201 = extract<63:56>(v2059)
  t202 = extract<55:48>(v2059)
  t203 = extract<47:40>(v2059)
  t204 = extract<39:32>(v2059)
  t205 = extract<31:24>(v2059)
  t206 = extract<23:16>(v2059)
  t207 = extract<15:8>(v2059)
  t208 = extract<63:56>(v2049)
  t209 = extract<55:48>(v2049)
  t210 = extract<47:40>(v2049)
  t211 = extract<39:32>(v2049)
  t212 = extract<31:24>(v2049)
  t213 = extract<23:16>(v2049)
  t214 = extract<15:8>(v2049)
  t215 = extract<63:56>(v2844)
  t216 = extract<55:48>(v2844)
  t217 = extract<47:40>(v2844)
  t218 = extract<39:32>(v2844)
  t219 = extract<31:24>(v2844)
  t220 = extract<23:16>(v2844)
  t221 = extract<15:8>(v2844)
  t222 = extract<63:56>(v2857)
  t223 = extract<55:48>(v2857)
  t224 = extract<47:40>(v2857)
  t225 = extract<39:32>(v2857)
  t226 = extract<31:24>(v2857)
  t227 = extract<23:16>(v2857)
  t228 = extract<15:8>(v2857)
  t229 = extract<63:56>(v2989)
  t230 = extract<55:48>(v2989)
  t231 = extract<47:40>(v2989)
  t232 = extract<39:32>(v2989)
  t233 = extract<31:24>(v2989)
  t234 = extract<23:16>(v2989)
  t235 = extract<15:8>(v2989)
  t236 = extract<63:56>(v3028)
  t237 = extract<55:48>(v3028)
  t238 = extract<47:40>(v3028)
  t239 = extract<39:32>(v3028)
  t240 = extract<31:24>(v3028)
  t241 = extract<23:16>(v3028)
  t242 = extract<15:8>(v3028)
  t243 = extract<63:56>(v3054)
  t244 = extract<55:48>(v3054)
  t245 = extract<47:40>(v3054)
  t246 = extract<39:32>(v3054)
  t247 = extract<31:24>(v3054)
  t248 = extract<23:16>(v3054)
  t249 = extract<15:8>(v3054)
  t250 = extract<63:56>(v2883)
  t251 = extract<55:48>(v2883)
  t252 = extract<47:40>(v2883)
  t253 = extract<39:32>(v2883)
  t254 = extract<31:24>(v2883)
  t255 = extract<23:16>(v2883)
  t256 = extract<15:8>(v2883)
  t257 = extract<63:56>(v3384)
  t258 = extract<55:48>(v3384)
  t259 = extract<47:40>(v3384)
  t260 = extract<39:32>(v3384)
  t261 = extract<31:24>(v3384)
  t262 = extract<23:16>(v3384)
  t263 = extract<15:8>(v3384)
  t264 = extract<63:56>(v3878)
  t265 = extract<55:48>(v3878)
  t266 = extract<47:40>(v3878)
  t267 = extract<39:32>(v3878)
  t268 = extract<31:24>(v3878)
  t269 = extract<23:16>(v3878)
  t270 = extract<15:8>(v3878)
  t271 = extract<63:56>(v4044)
  t272 = extract<55:48>(v4044)
  t273 = extract<47:40>(v4044)
  t274 = extract<39:32>(v4044)
  t275 = extract<31:24>(v4044)
  t276 = extract<23:16>(v4044)
  t277 = extract<15:8>(v4044)
  t278 = extract<63:56>(v4436)
  t279 = extract<55:48>(v4436)
  t280 = extract<47:40>(v4436)
  t281 = extract<39:32>(v4436)
  t282 = extract<31:24>(v4436)
  t283 = extract<23:16>(v4436)
  t284 = extract<15:8>(v4436)
  t285 = extract<63:56>(v4532)
  t286 = extract<55:48>(v4532)
  t287 = extract<47:40>(v4532)
  t288 = extract<39:32>(v4532)
  t289 = extract<31:24>(v4532)
  t290 = extract<23:16>(v4532)
  t291 = extract<15:8>(v4532)
  t292 = extract<63:56>(v4597)
  t293 = extract<55:48>(v4597)
  t294 = extract<47:40>(v4597)
  t295 = extract<39:32>(v4597)
  t296 = extract<31:24>(v4597)
  t297 = extract<23:16>(v4597)
  t298 = extract<15:8>(v4597)
  t299 = extract<63:56>(v5056)
  t300 = extract<55:48>(v5056)
  t301 = extract<47:40>(v5056)
  t302 = extract<39:32>(v5056)
  t303 = extract<31:24>(v5056)
  t304 = extract<23:16>(v5056)
  t305 = extract<15:8>(v5056)
  t306 = extract<31:0>(v5275)
  t307 = extract<31:0>(v5826)
  t308 = extract<31:0>(v5899)
  t309 = (v5942 - v5949)
  t310 = extract<31:0>(v5966)
  t311 = extract<31:0>(v5995)
  t312 = (v6034 - v6041)
  t313 = extract<31:0>(v6058)
  t314 = extract<31:0>(v6087)
  t315 = (v6060 | v5968)
  t316 = (v6160 - v6177)
  t317 = extract<31:0>(v6194)
  t318 = (v6169 | v6196)
  t319 = extract<63:56>(v7699)
  t320 = extract<55:48>(v7699)
  t321 = extract<47:40>(v7699)
  t322 = extract<39:32>(v7699)
  t323 = extract<31:24>(v7699)
  t324 = extract<23:16>(v7699)
  t325 = extract<15:8>(v7699)
  t326 = extract<63:56>(v7984)
  t327 = extract<55:48>(v7984)
  t328 = extract<47:40>(v7984)
  t329 = extract<39:32>(v7984)
  t330 = extract<31:24>(v7984)
  t331 = extract<23:16>(v7984)
  t332 = extract<15:8>(v7984)
  t333 = (extract<31:0>(v8082) & 0xfffff)
  t334 = extract<63:56>(v8436)
  t335 = extract<55:48>(v8436)
  t336 = extract<47:40>(v8436)
  t337 = extract<39:32>(v8436)
  t338 = extract<31:24>(v8436)
  t339 = extract<23:16>(v8436)
  t340 = extract<15:8>(v8436)
  t341 = (v8473 | extract<31:0>(v6194))
  t342 = (v8476 | extract<31:0>(v5966))
  t343 = extract<63:56>(v9480)
  t344 = extract<55:48>(v9480)
  t345 = extract<47:40>(v9480)
  t346 = extract<39:32>(v9480)
  t347 = extract<31:24>(v9480)
  t348 = extract<23:16>(v9480)
  t349 = extract<15:8>(v9480)
  t350 = extract<63:56>(v9456)
  t351 = extract<55:48>(v9456)
  t352 = extract<47:40>(v9456)
  t353 = extract<39:32>(v9456)
  t354 = extract<31:24>(v9456)
  t355 = extract<23:16>(v9456)
  t356 = extract<15:8>(v9456)
  t357 = extract<63:56>(v9478)
  t358 = extract<55:48>(v9478)
  t359 = extract<47:40>(v9478)
  t360 = extract<39:32>(v9478)
  t361 = extract<31:24>(v9478)
  t362 = extract<23:16>(v9478)
  t363 = extract<15:8>(v9478)
  t364 = extract<63:56>(v9464)
  t365 = extract<55:48>(v9464)
  t366 = extract<47:40>(v9464)
  t367 = extract<39:32>(v9464)
  t368 = extract<31:24>(v9464)
  t369 = extract<23:16>(v9464)
  t370 = extract<15:8>(v9464)
  t371 = extract<63:56>(v9496)
  t372 = extract<55:48>(v9496)
  t373 = extract<47:40>(v9496)
  t374 = extract<39:32>(v9496)
  t375 = extract<31:24>(v9496)
  t376 = extract<23:16>(v9496)
  t377 = extract<15:8>(v9496)
  t378 = extract<63:56>(v9486)
  t379 = extract<55:48>(v9486)
  t380 = extract<47:40>(v9486)
  t381 = extract<39:32>(v9486)
  t382 = extract<31:24>(v9486)
  t383 = extract<23:16>(v9486)
  t384 = extract<15:8>(v9486)
  t385 = extract<63:56>(v9494)
  t386 = extract<55:48>(v9494)
  t387 = extract<47:40>(v9494)
  t388 = extract<39:32>(v9494)
  t389 = extract<31:24>(v9494)
  t390 = extract<23:16>(v9494)
  t391 = extract<15:8>(v9494)
  t392 = extract<31:0>(v9737)
  t393 = extract<7:0>(v9784)
  t394 = (0x2 * extract<7:0>(v9784))
  t395 = (0x3 * extract<7:0>(v9784))
  t396 = (0x4 * extract<7:0>(v9784))
  t397 = (0x5 * extract<7:0>(v9784))
  t398 = (0x6 * extract<7:0>(v9784))
  t399 = (0x7 * extract<7:0>(v9784))
  t400 = (0x8 * extract<7:0>(v9784))
  t401 = (0x9 * extract<7:0>(v9784))
  t402 = (0xa * extract<7:0>(v9784))
  t403 = (0xb * extract<7:0>(v9784))
  t404 = (0xc * extract<7:0>(v9784))
  t405 = (0xd * extract<7:0>(v9784))
  t406 = (0xe * extract<7:0>(v9784))
  t407 = (0xf * extract<7:0>(v9784))
  t408 = (0x10 * extract<7:0>(v9784))
  t409 = (0x11 * extract<7:0>(v9784))
  t410 = (0x12 * extract<7:0>(v9784))
  t411 = (0x13 * extract<7:0>(v9784))
  t412 = (0x14 * extract<7:0>(v9784))
  t413 = (0x15 * extract<7:0>(v9784))
  t414 = (0x16 * extract<7:0>(v9784))
  t415 = (0x17 * extract<7:0>(v9784))
  t416 = (0x18 * extract<7:0>(v9784))
  t417 = (0x19 * extract<7:0>(v9784))
  t418 = (0x1a * extract<7:0>(v9784))
  t419 = (0x1b * extract<7:0>(v9784))
  t420 = (0x1c * extract<7:0>(v9784))
  t421 = (0x1d * extract<7:0>(v9784))
  t422 = (0x1e * extract<7:0>(v9784))
  t423 = (0x1f * extract<7:0>(v9784))
  t424 = (0x20 * extract<7:0>(v9784))
  t425 = (0x21 * extract<7:0>(v9784))
  t426 = (0x22 * extract<7:0>(v9784))
  t427 = (0x23 * extract<7:0>(v9784))
  t428 = (0x24 * extract<7:0>(v9784))
  t429 = (0x25 * extract<7:0>(v9784))
  t430 = (0x26 * extract<7:0>(v9784))
  t431 = (0x27 * extract<7:0>(v9784))
  t432 = (0x28 * extract<7:0>(v9784))
  t433 = (0x29 * extract<7:0>(v9784))
  t434 = (0x2a * extract<7:0>(v9784))
  t435 = (0x2b * extract<7:0>(v9784))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401fe0e5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141808c89: mov rbp, rsp
    rbp = v2809;

    // 0x141808c93: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141808c9e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141808caa: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141808cc2: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x141808cca: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v2770;

    // 0x141808cfa: mov rax, r15
    rax = v2915;

    // 0x141808cfd: sub rax, r14
    rax = t1;

    // 0x141808d00: mov rdx, rax
    rdx = v2919;

    // 0x141808d03: sub rdx, rcx
    rdx = t2;

    // 0x141808d10: add rsi, rdx
    rsi = t3;

    // 0x141808d42: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141808d4b: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141808d5a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141808d69: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141808d78: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141808d87: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141808d96: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x141808da5: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x141808db1: lea rcx, [rdx + r14]
    rcx = t4;

    // 0x141808dc3: mov rdx, rsi
    rdx = v3095;

    // 0x141808dc6: mov r10, rsi
    r10 = v3095;

    // 0x141808ddf: mov r8, rdx
    r8 = v3147;

    // 0x141808de6: or rcx, r8
    rcx = v3101;

    // 0x141808de9: mov r8, r10
    r8 = v3110;

    // 0x141808e14: or rcx, rdx
    rcx = v3215;

    // 0x141808e17: mov rdx, r15
    rdx = v2915;

    // 0x141808e56: sub rax, rcx
    rax = t5;

    // 0x141808e63: add rdx, rax
    rdx = t6;

    // 0x141808e6a: mov rsi, r14
    rsi = v2883;

    // 0x141808e74: add rcx, r14
    rcx = t7;

    // 0x141808e77: add rcx, rdx
    rcx = v3353;

    // 0x141808e9b: sub rsi, rdx
    rsi = t8;

    // 0x141808ea2: add rcx, rsi
    rcx = t9;

    // 0x141808eaf: add r8, rcx
    r8 = t10;

    // 0x141808ec2: mov r14, rdi
    r14 = v3428;

    // 0x141808ec5: xor r14, rbx
    r14 = v3430;

    // 0x141808ecc: mov rax, r14
    rax = v3441;

    // 0x141808ede: mov r10, r14
    r10 = v3441;

    // 0x141808f03: mov r12, rdi
    r12 = v3428;

    // 0x141808f06: xor r12, r14
    r12 = v3502;

    // 0x141808f0d: mov rax, r12
    rax = v3524;

    // 0x141808f14: mov rbx, r12
    rbx = v3524;

    // 0x141808f2b: mov r13, rbx
    r13 = v3564;

    // 0x141808f3b: mov rbx, rax
    rbx = v3579;

    // 0x141808f4f: mov r14, rdi
    r14 = v3428;

    // 0x141808f56: xor r14, r10
    r14 = v3599;

    // 0x141808f5d: mov rax, r14
    rax = v3621;

    // 0x141808f64: mov r12, r14
    r12 = v3621;

    // 0x141808f72: shr r12, cl
    r12 = v3642;

    // 0x141808f7f: mov rdx, r13
    rdx = v3575;

    // 0x141808fa0: or rax, rbx
    rax = v3586;

    // 0x141808fb1: xor rdi, r14
    rdi = v3725;

    // 0x141808fb8: mov rax, rdi
    rax = v3734;

    // 0x141808fbf: mov r13, rdi
    r13 = v3734;

    // 0x141808ff2: imul r8, rbx
    r8 = v3413;

    // 0x141809000: mov rax, r15
    rax = v3827;

    // 0x141809003: sub rax, r8
    rax = t11;

    // 0x141809006: add r8, rsi
    r8 = t12;

    // 0x141809028: add r8, qword ptr [rbp - 0x110]
    r8 = t13;

    // 0x14180902f: add r8, rax
    r8 = t14;

    // 0x141809039: mov rax, r8
    rax = v3878;

    // 0x14180903c: sub rax, rsi
    rax = t15;

    // 0x14180903f: imul rax, rbx
    rax = v3899;

    // 0x141809043: mov r8, r15
    r8 = v3827;

    // 0x141809046: sub r8, rax
    r8 = t16;

    // 0x141809049: add rax, rsi
    rax = t17;

    // 0x141809061: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3384;

    // 0x141809065: add rax, rdx
    rax = t18;

    // 0x141809072: add r8, rax
    r8 = t19;

    // 0x141809075: imul r8, rbx
    r8 = v3965;

    // 0x141809079: mov rax, r15
    rax = v3827;

    // 0x14180907c: sub rax, r8
    rax = t20;

    // 0x14180907f: add r8, rsi
    r8 = t21;

    // 0x141809097: add rax, rdx
    rax = t22;

    // 0x14180909a: mov r8, rdx
    r8 = v3953;

    // 0x1418090a7: add rdx, rax
    rdx = t23;

    // 0x1418090aa: imul rdx, rbx
    rdx = v4022;

    // 0x1418090ae: mov rax, r15
    rax = v3827;

    // 0x1418090b1: sub rax, rdx
    rax = t24;

    // 0x1418090b4: add rdx, rsi
    rdx = t25;

    // 0x1418090df: mov rax, r10
    rax = v3999;

    // 0x1418090e6: mov r13, rcx
    r13 = v3857;

    // 0x141809109: or rsi, r13
    rsi = v4167;

    // 0x141809142: or rsi, rax
    rsi = v4255;

    // 0x141809156: add rax, r8
    rax = t26;

    // 0x141809163: add rdx, rax
    rdx = t27;

    // 0x141809173: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3002;

    // 0x1418091a5: add rax, r8
    rax = t28;

    // 0x1418091b2: add rcx, rax
    rcx = t29;

    // 0x1418091c2: add rax, r8
    rax = t30;

    // 0x1418091cf: add r10, rax
    r10 = t31;

    // 0x1418091d6: imul rdx, rbx
    rdx = v4299;

    // 0x1418091da: mov rdi, r15
    rdi = v3827;

    // 0x1418091dd: sub rdi, rdx
    rdi = t32;

    // 0x1418091e0: add rdx, r14
    rdx = t33;

    // 0x1418091f5: imul rsi, rbx
    rsi = v4349;

    // 0x1418091f9: mov rdx, r15
    rdx = v3827;

    // 0x14180920e: imul rcx, rbx
    rcx = v4376;

    // 0x141809212: mov rdx, r15
    rdx = v3827;

    // 0x141809215: sub rdx, rcx
    rdx = t34;

    // 0x141809218: add rcx, r14
    rcx = t35;

    // 0x141809234: imul r10, rbx
    r10 = v4403;

    // 0x141809238: mov r13, r15
    r13 = v3827;

    // 0x14180923b: sub r13, r10
    r13 = t36;

    // 0x141809242: lea rax, [r10 + r14]
    rax = t37;

    // 0x141809246: add rax, r13
    rax = v4595;

    // 0x141809273: mov rcx, r11
    rcx = v2885;

    // 0x14180927d: add rax, r8
    rax = t38;

    // 0x14180928a: add r14, rax
    r14 = t39;

    // 0x14180929e: mov rdx, rbx
    rdx = v4686;

    // 0x1418092a1: xor rdx, r11
    rdx = v4688;

    // 0x1418092a8: mov rsi, rdx
    rsi = v4699;

    // 0x1418092b5: mov r9, rdx
    r9 = v4699;

    // 0x1418092cf: mov r12, rbx
    r12 = v4686;

    // 0x1418092d2: xor r12, rdx
    r12 = v4756;

    // 0x1418092d9: mov rdi, r12
    rdi = v4767;

    // 0x1418092e0: mov r8, r12
    r8 = v4767;

    // 0x141809305: mov rdi, rbx
    rdi = v4686;

    // 0x14180930c: mov rdx, rbx
    rdx = v4686;

    // 0x14180930f: xor rdx, r11
    rdx = v4822;

    // 0x141809316: mov rsi, rdx
    rsi = v4846;

    // 0x14180931d: mov r12, rdx
    r12 = v4846;

    // 0x141809369: mov r9, rdi
    r9 = v4824;

    // 0x14180936c: xor r9, rdx
    r9 = v4948;

    // 0x141809373: mov rsi, r9
    rsi = v4959;

    // 0x14180937a: mov r12, r9
    r12 = v4959;

    // 0x1418093ac: mov rsi, rcx
    rsi = v5024;

    // 0x1418093b3: sub r14, r10
    r14 = t40;

    // 0x1418093b6: sub r14, r13
    r14 = v5048;

    // 0x1418093bd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2953;

    // 0x1418093c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4320;

    // 0x1418093d2: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2885;

    // 0x1418093ec: mov r12, qword ptr [rbp - 0x38]
    r12 = v3814;

    // 0x1418093f0: imul rdx, r12
    rdx = v5079;

    // 0x141809410: add rax, r15
    rax = v5124;

    // 0x141809417: sub rcx, r15
    rcx = v5144;

    // 0x14180941a: mov r8, rcx
    r8 = v5175;

    // 0x14180945b: mov rdx, rcx
    rdx = v5231;

    // 0x14180945e: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4633;

    // 0x141809473: mov r11, qword ptr [rbp - 0x100]
    r11 = v2870;

    // 0x14180947a: mov r9, r11
    r9 = v5249;

    // 0x141809484: mov rsi, r9
    rsi = v5260;

    // 0x14180948b: mov rdi, r9
    rdi = v5260;

    // 0x14180948e: mov r14b, byte ptr [rbp - 0x58]
    r14 = t41;

    // 0x141809492: mov ecx, r14d
    rcx = t42;

    // 0x14180949d: add rdx, r10
    rdx = v5239;

    // 0x1418094ae: mov r15, r11
    r15 = v5249;

    // 0x1418094b8: mov rsi, r15
    rsi = v5326;

    // 0x1418094bf: mov r10, r15
    r10 = v5326;

    // 0x1418094c2: mov ecx, r14d
    rcx = t43;

    // 0x1418094e8: mov r9, r11
    r9 = v5249;

    // 0x1418094f2: mov rsi, r9
    rsi = v5400;

    // 0x1418094f9: mov rax, r9
    rax = v5400;

    // 0x1418094fc: mov ecx, r14d
    rcx = t44;

    // 0x141809528: mov r9, r11
    r9 = v5249;

    // 0x141809532: mov rsi, r9
    rsi = v5473;

    // 0x141809539: mov r10, r9
    r10 = v5473;

    // 0x14180953c: mov ecx, r14d
    rcx = t45;

    // 0x14180956b: mov rax, rbx
    rax = v5241;

    // 0x14180956e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5056;

    // 0x141809599: mov rdx, r11
    rdx = v5249;

    // 0x1418095a3: mov rsi, rdx
    rsi = v5604;

    // 0x1418095aa: mov r10, rdx
    r10 = v5604;

    // 0x1418095ad: mov ecx, r14d
    rcx = t46;

    // 0x1418095e6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3428;

    // 0x1418095ea: xor rcx, rax
    rcx = v5685;

    // 0x1418095f1: mov rsi, rcx
    rsi = v5696;

    // 0x1418095f8: mov rdx, rcx
    rdx = v5696;

    // 0x1418095fb: mov r10, rcx
    r10 = v5696;

    // 0x1418095fe: mov ecx, r14d
    rcx = t47;

    // 0x141809609: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4044;

    // 0x141809610: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4063;

    // 0x141809617: mov r8, qword ptr [rbp - 0x48]
    r8 = v4262;

    // 0x141809638: sub rdx, r15
    rdx = v5778;

    // 0x141809652: mov r11, qword ptr [rbp - 0x40]
    r11 = v2989;

    // 0x141809656: mov r9, r11
    r9 = v5809;

    // 0x141809659: xor r9, r8
    r9 = t48;

    // 0x14180965c: imul r9, r8
    r9 = t49;

    // 0x141809660: mov rsi, r9
    rsi = v5820;

    // 0x141809663: shr rsi, 0x3c
    rsi = t50;

    // 0x141809670: mov rax, r9
    rax = v5820;

    // 0x141809675: shr rax, cl
    rax = t51;

    // 0x141809678: mov ecx, esi
    rcx = t52;

    // 0x14180967a: shr rax, cl
    rax = t53;

    // 0x14180967d: xor rax, r9
    rax = t54;

    // 0x141809680: imul rax, r8
    rax = t55;

    // 0x14180968e: mov r9, r11
    r9 = v5809;

    // 0x141809691: xor r9, r8
    r9 = t56;

    // 0x141809694: imul r9, r8
    r9 = t57;

    // 0x141809698: mov rsi, r9
    rsi = v5893;

    // 0x14180969b: shr rsi, 0x3c
    rsi = t58;

    // 0x14180969f: mov r10, r9
    r10 = v5893;

    // 0x1418096a4: shr r10, cl
    r10 = t59;

    // 0x1418096a7: mov ecx, esi
    rcx = t60;

    // 0x1418096a9: shr r10, cl
    r10 = t61;

    // 0x1418096ac: xor r10, r9
    r10 = t62;

    // 0x1418096af: imul r10, r8
    r10 = t63;

    // 0x1418096b3: imul r14, r12
    r14 = v5799;

    // 0x1418096b7: xor r10, rax
    r10 = t64;

    // 0x1418096c9: setne sil
    rsi = t65;

    // 0x1418096cd: mov edi, esi
    rdi = t66;

    // 0x1418096df: mov r9, r11
    r9 = v5809;

    // 0x1418096e2: xor r9, r8
    r9 = t67;

    // 0x1418096e5: imul r9, r8
    r9 = t68;

    // 0x1418096e9: mov rsi, r9
    rsi = v5989;

    // 0x1418096ec: shr rsi, 0x3c
    rsi = t69;

    // 0x1418096f0: mov r10, r9
    r10 = v5989;

    // 0x1418096f5: shr r10, cl
    r10 = t70;

    // 0x1418096f8: mov ecx, esi
    rcx = t71;

    // 0x1418096fa: shr r10, cl
    r10 = t72;

    // 0x1418096fd: xor r10, r9
    r10 = t73;

    // 0x141809700: imul r10, r8
    r10 = t74;

    // 0x141809704: xor r10, rax
    r10 = t75;

    // 0x141809716: setne sil
    rsi = t76;

    // 0x14180971a: mov r10d, esi
    r10 = t77;

    // 0x14180972d: mov rcx, r11
    rcx = v5809;

    // 0x141809730: xor rcx, r8
    rcx = t78;

    // 0x141809733: imul rcx, r8
    rcx = t79;

    // 0x141809737: mov rsi, rcx
    rsi = v6081;

    // 0x14180973a: shr rsi, 0x3c
    rsi = t80;

    // 0x14180973e: mov r9, rcx
    r9 = v6081;

    // 0x141809741: mov r11, rcx
    r11 = v6081;

    // 0x141809746: shr r9, cl
    r9 = t81;

    // 0x141809749: mov ecx, esi
    rcx = t82;

    // 0x14180974b: shr r9, cl
    r9 = t83;

    // 0x14180974e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4436;

    // 0x141809755: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4455;

    // 0x141809764: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4484;

    // 0x141809768: mov r12, qword ptr [rbp - 0x50]
    r12 = v4503;

    // 0x141809770: xor r9, r11
    r9 = t84;

    // 0x141809773: imul r9, r8
    r9 = t85;

    // 0x141809777: xor r9, rax
    r9 = t86;

    // 0x14180977a: mov r12d, r10d
    r12 = t77;

    // 0x14180977d: or r12d, edi
    r12 = t87;

    // 0x14180978f: setne cl
    rcx = t88;

    // 0x141809792: mov edi, ecx
    rdi = t89;

    // 0x14180979a: add r14, r15
    r14 = v5938;

    // 0x1418097a7: mov r11, qword ptr [rbp - 0x30]
    r11 = v3080;

    // 0x1418097ab: mov r9, r11
    r9 = v6216;

    // 0x1418097b5: mov rsi, r9
    rsi = v6227;

    // 0x1418097bc: mov r8, r9
    r8 = v6227;

    // 0x1418097da: mov r10, r11
    r10 = v6216;

    // 0x1418097e4: mov rsi, r10
    rsi = v6282;

    // 0x1418097eb: mov rax, r10
    rax = v6282;

    // 0x1418097ff: or r12d, edi
    r12 = t90;

    // 0x141809802: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2913;

    // 0x141809821: mov r13, rcx
    r13 = v6364;

    // 0x14180984d: mov r10, r11
    r10 = v6216;

    // 0x141809857: mov rsi, r10
    rsi = v6416;

    // 0x14180985e: mov r15, r10
    r15 = v6416;

    // 0x1418098a0: mov r15, r11
    r15 = v6216;

    // 0x1418098aa: mov rsi, r15
    rsi = v6515;

    // 0x1418098b1: mov r12, r15
    r12 = v6515;

    // 0x1418098d5: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4532;

    // 0x1418098dc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4551;

    // 0x1418098eb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4597;

    // 0x141809906: mov r8, rcx
    r8 = v6610;

    // 0x141809913: mov rcx, r11
    rcx = v6216;

    // 0x14180991d: mov rsi, rcx
    rsi = v6630;

    // 0x141809924: mov r9, rcx
    r9 = v6630;

    // 0x141809927: mov rdi, rcx
    rdi = v6630;

    // 0x141809931: shr r9, cl
    r9 = v6649;

    // 0x141809934: mov rdx, r8
    rdx = v6617;

    // 0x14180994f: mov rcx, r9
    rcx = v6696;

    // 0x141809955: sub rcx, r13
    rcx = v6716;

    // 0x14180996d: mov r8, rsi
    r8 = v6742;

    // 0x14180997e: mov r10, r13
    r10 = v6368;

    // 0x141809992: sub r13, rax
    r13 = v6785;

    // 0x1418099a2: mov rax, qword ptr [rbp - 0x78]
    rax = v4686;

    // 0x1418099a6: xor rax, rsi
    rax = v6803;

    // 0x1418099ad: mov rdx, rax
    rdx = v6814;

    // 0x1418099b4: mov rbx, rax
    rbx = v6814;

    // 0x1418099d1: mov rax, qword ptr [rbp - 0xd0]
    rax = v2885;

    // 0x1418099d8: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4633;

    // 0x1418099ec: sub rbx, r10
    rbx = v6893;

    // 0x1418099ef: sub rbx, r8
    rbx = v6901;

    // 0x1418099f2: sub rbx, r13
    rbx = v6909;

    // 0x141809a0c: mov rbx, r12
    rbx = v6595;

    // 0x141809a0f: xor rbx, rsi
    rbx = v6935;

    // 0x141809a16: mov rdx, rbx
    rdx = v6946;

    // 0x141809a1d: mov r15, rbx
    r15 = v6946;

    // 0x141809a2b: xor r15, rbx
    r15 = v6946;

    // 0x141809a3c: mov r11, r12
    r11 = v6595;

    // 0x141809a3f: xor r11, rsi
    r11 = v6990;

    // 0x141809a46: mov rdx, r11
    rdx = v7001;

    // 0x141809a4d: mov rbx, r11
    rbx = v7001;

    // 0x141809a62: mov rax, qword ptr [rbp - 0x10]
    rax = v5024;

    // 0x141809a93: mov rdx, r12
    rdx = v6595;

    // 0x141809a96: xor rdx, r8
    rdx = v7102;

    // 0x141809a9d: mov rax, rdx
    rax = v7113;

    // 0x141809aa4: mov rbx, rdx
    rbx = v7113;

    // 0x141809ae3: mov rdx, r12
    rdx = v6595;

    // 0x141809ae6: xor rdx, rdi
    rdx = v7201;

    // 0x141809aed: mov rax, rdx
    rax = v7212;

    // 0x141809af4: mov rbx, rdx
    rbx = v7212;

    // 0x141809b02: mov rax, qword ptr [rbp - 0x18]
    rax = v5156;

    // 0x141809b06: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5296;

    // 0x141809b0a: mov r11, qword ptr [rbp - 0x148]
    r11 = v5551;

    // 0x141809b15: xor rbx, rdx
    rbx = v7212;

    // 0x141809b3e: mov rbx, rax
    rbx = v7310;

    // 0x141809b4b: mov rdi, r12
    rdi = v6595;

    // 0x141809b4e: xor rdi, rax
    rdi = v7319;

    // 0x141809b55: mov rdx, rdi
    rdx = v7330;

    // 0x141809b5c: mov rsi, rdi
    rsi = v7330;

    // 0x141809b78: mov rax, rsi
    rax = v7374;

    // 0x141809b7e: sub rax, qword ptr [rbp - 0x130]
    rax = v7394;

    // 0x141809b85: sub rax, qword ptr [rbp - 0x138]
    rax = v7402;

    // 0x141809b8c: sub rax, r13
    rax = v7410;

    // 0x141809b8f: sub rax, r10
    rax = v7418;

    // 0x141809ba6: add r14, qword ptr [rbp - 0x140]
    r14 = v7444;

    // 0x141809bad: add r14, r13
    r14 = v7452;

    // 0x141809bb0: add r14, r10
    r14 = v7460;

    // 0x141809bc0: mov rdi, rax
    rdi = v7478;

    // 0x141809bc3: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2885;

    // 0x141809bd3: mov rax, qword ptr [rbp - 0xf8]
    rax = v3878;

    // 0x141809bda: shr rax, cl
    rax = t91;

    // 0x141809be1: add rdi, rdx
    rdi = v7486;

    // 0x141809be4: mov r9, rdi
    r9 = v7520;

    // 0x141809beb: mov rcx, qword ptr [rbp - 0x178]
    rcx = v2844;

    // 0x141809bf2: sub rax, rcx
    rax = t92;

    // 0x141809bf5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3814;

    // 0x141809bf9: or rdi, qword ptr [rbp - 0x28]
    rdi = v7551;

    // 0x141809bfd: imul rax, rdi
    rax = v7543;

    // 0x141809c01: add rcx, rax
    rcx = t93;

    // 0x141809c04: mov r10, qword ptr [rbp - 0x170]
    r10 = v3067;

    // 0x141809c0b: sub r10, rcx
    r10 = t94;

    // 0x141809c0e: mov rdx, rcx
    rdx = v7564;

    // 0x141809c11: mov r13, qword ptr [rbp - 0x50]
    r13 = v6336;

    // 0x141809c19: add rax, r10
    rax = v7560;

    // 0x141809c1c: mov rcx, r12
    rcx = v6595;

    // 0x141809c1f: mov r15, r12
    r15 = v6595;

    // 0x141809c22: sub rcx, rdx
    rcx = t95;

    // 0x141809c25: sub rcx, r10
    rcx = v7602;

    // 0x141809c28: add r10, rdx
    r10 = v7582;

    // 0x141809c2b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6667;

    // 0x141809c2f: or rdx, qword ptr [rbp - 0x40]
    rdx = v6871;

    // 0x141809c33: neg rax
    rax = t96;

    // 0x141809c36: mov r8, rax
    r8 = v7635;

    // 0x141809c3d: sub rcx, r8
    rcx = v7610;

    // 0x141809c40: sub rax, r8
    rax = v7635;

    // 0x141809c43: add r10, r8
    r10 = v7618;

    // 0x141809c46: mov r11, qword ptr [rbp - 0x10]
    r11 = v7047;

    // 0x141809c4e: sub rax, rcx
    rax = v7657;

    // 0x141809c51: add r10, rcx
    r10 = v7665;

    // 0x141809c58: add r10, rax
    r10 = v7687;

    // 0x141809c5b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2857;

    // 0x141809c62: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6580;

    // 0x141809c66: sub r8, rsi
    r8 = v7707;

    // 0x141809c69: mov rax, rbx
    rax = v7317;

    // 0x141809c6c: mov r12, rbx
    r12 = v7317;

    // 0x141809c73: or rax, r11
    rax = v7673;

    // 0x141809c7d: or rax, rdx
    rax = v7628;

    // 0x141809c82: mov r11, qword ptr [rbp - 0x150]
    r11 = v5665;

    // 0x141809c90: mov r11, qword ptr [rbp - 0x158]
    r11 = v3794;

    // 0x141809c97: or r11, qword ptr [rbp - 0x160]
    r11 = v3579;

    // 0x141809ca0: or r11, qword ptr [rbp - 0x168]
    r11 = v3691;

    // 0x141809ca7: mov r11, qword ptr [rbp - 0x108]
    r11 = v2673;

    // 0x141809cba: mov rbx, r13
    rbx = v7584;

    // 0x141809cbf: or rcx, rax
    rcx = v7752;

    // 0x141809cc6: add rcx, rsi
    rcx = v7709;

    // 0x141809cd7: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3002;

    // 0x141809ce6: add rcx, r8
    rcx = v7874;

    // 0x141809cf0: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3028;

    // 0x141809cf7: sub r15, r10
    r15 = t97;

    // 0x141809cfa: imul r15, rdi
    r15 = v7905;

    // 0x141809d0b: sub rcx, r10
    rcx = t98;

    // 0x141809d0e: sub rcx, r15
    rcx = t99;

    // 0x141809d1b: add r8, rcx
    r8 = t100;

    // 0x141809d22: add r8, r15
    r8 = v7913;

    // 0x141809d25: add r10, r8
    r10 = t101;

    // 0x141809d28: neg r8
    r8 = t102;

    // 0x141809d2f: add r8, r10
    r8 = v7964;

    // 0x141809d39: mov rax, qword ptr [rbp - 0x180]
    rax = v3095;

    // 0x141809d40: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6121;

    // 0x141809d44: sub rsi, rax
    rsi = v8005;

    // 0x141809d4b: add rsi, rax
    rsi = v8003;

    // 0x141809d89: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3878;

    // 0x141809d90: and r11d, eax
    r11 = t103;

    // 0x141809d93: mov r8, qword ptr [rbp - 0x188]
    r8 = v3054;

    // 0x141809d9a: sub r11, r8
    r11 = t104;

    // 0x141809d9d: imul r11, rdi
    r11 = v8094;

    // 0x141809dae: add r8, r11
    r8 = t105;

    // 0x141809db1: mov rdi, r11
    rdi = v8102;

    // 0x141809db4: mov rax, qword ptr [rbp - 0x110]
    rax = v2883;

    // 0x141809dbb: sub rax, r8
    rax = t106;

    // 0x141809dbe: add rcx, rax
    rcx = t107;

    // 0x141809dda: add rax, r12
    rax = v8150;

    // 0x141809ddd: imul rax, qword ptr [rbp - 0x38]
    rax = v8152;

    // 0x141809df0: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3041;

    // 0x141809dfb: sub rbx, rsi
    rbx = v8177;

    // 0x141809dfe: mov r14, r13
    r14 = v7584;

    // 0x141809e1d: mov rax, qword ptr [rbp - 0x190]
    rax = v2974;

    // 0x141809e24: sub rax, rsi
    rax = v8223;

    // 0x141809e27: sub rax, r14
    rax = v8225;

    // 0x141809e2f: sub r9, rsi
    r9 = v8179;

    // 0x141809e32: sub r9, r14
    r9 = v8245;

    // 0x141809e35: sub r9, rax
    r9 = v8253;

    // 0x141809e38: add rax, r14
    rax = v8219;

    // 0x141809e3b: mov r13, qword ptr [rbp - 0x40]
    r13 = v6871;

    // 0x141809e43: sub rbx, rax
    rbx = v8183;

    // 0x141809e46: sub rbx, r9
    rbx = v8283;

    // 0x141809e51: add rax, rsi
    rax = v8019;

    // 0x141809e54: add rax, r9
    rax = v8279;

    // 0x141809e57: add rax, rbx
    rax = v8299;

    // 0x141809e5a: mov r11, qword ptr [rbp - 0x108]
    r11 = v2673;

    // 0x141809e68: mov rax, rdi
    rax = v8124;

    // 0x141809e6b: add rax, rcx
    rax = v8340;

    // 0x141809e6e: mov r9, qword ptr [rbp - 0x100]
    r9 = v2870;

    // 0x141809e75: sub r9, r8
    r9 = t108;

    // 0x141809e78: sub r9, rcx
    r9 = v8352;

    // 0x141809e7b: add rcx, r8
    rcx = v8116;

    // 0x141809e7e: neg rax
    rax = t109;

    // 0x141809e85: sub r9, rdx
    r9 = v8360;

    // 0x141809e88: sub rax, rdx
    rax = v8376;

    // 0x141809e8b: add rcx, rdx
    rcx = v8368;

    // 0x141809e93: sub rax, r9
    rax = v8396;

    // 0x141809e96: add rcx, r9
    rcx = v8404;

    // 0x141809e9e: add rcx, rax
    rcx = v8424;

    // 0x141809ebc: mov esi, dword ptr [rbp - 0xb0]
    rsi = t110;

    // 0x141809ec2: or esi, dword ptr [rbp - 0xa8]
    rsi = t111;

    // 0x141809ec8: or esi, dword ptr [rbp - 0xb8]
    rsi = t112;

    // 0x141809ece: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2913;

    // 0x141809ef7: mov r14, qword ptr [rbp - 0x120]
    r14 = v2831;

    // 0x141809f86: mov rcx, r13
    rcx = v8277;

    // 0x141809fb0: mov r10, qword ptr [rbp - 0x128]
    r10 = v3015;

    // 0x14180a110: sub r12, r15
    r12 = v8197;

    // 0x14180a125: sub r12, rdx
    r12 = v9254;

    // 0x14180a139: sub r12, rsi
    r12 = v9276;

    // 0x14180a14e: sub r12, r8
    r12 = v9298;

    // 0x14180a163: add rax, r10
    rax = v8781;

    // 0x14180a16a: add rax, r15
    rax = v9350;

    // 0x14180a16d: add rax, rdx
    rax = v9358;

    // 0x14180a170: add rax, rsi
    rax = v9366;

    // 0x14180a173: add rax, r8
    rax = v9374;

    // 0x14180a176: add rax, r9
    rax = v9382;

    // 0x14180a18a: mov r12, r11
    r12 = v8327;

    // 0x14180a194: pop rbp
    rbp = v2057;

    // 0x14047fa93: mov rsp, r12
    rsp = v9416;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7699;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7853;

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
    r9 = v7984;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8319;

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
    rdx = v8436;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14015fd25: mov r12, r9
    r12 = v9474;

    // 0x14015fd28: mov rsi, r8
    rsi = v9450;

    // 0x14015fd2b: mov rdi, rdx
    rdi = v9500;

    // 0x14015fd2e: shl r12, 0x28
    r12 = t113;

    // 0x14015fd32: or r12, qword ptr [rsp + 0x90]
    r12 = v9632;

    // 0x14015fd3a: mov rbx, rcx
    rbx = v9444;

    // 0x14015fd47: mov r8, r12
    r8 = v9639;

    // 0x14015fd4a: imul r8, rdx
    r8 = t114;

    // 0x14015fd4e: mov rbp, r8
    rbp = v9652;

    // 0x14015fd51: shr rbp, 0x20
    rbp = t115;

    // 0x14015fd55: mov rcx, r8
    rcx = v9652;

    // 0x14015fd58: shr rcx, 0x3c
    rcx = t116;

    // 0x14015fd5c: shr rbp, cl
    rbp = t117;

    // 0x14015fd73: xor rbp, r8
    rbp = t118;

    // 0x14015fd76: imul rbp, rdx
    rbp = t119;

    // 0x14015fd7a: xor rbp, r12
    rbp = t120;

    // 0x14015fd95: imul rcx, rbp
    rcx = t121;

    // 0x14015fda3: xor rdx, rcx
    rdx = t122;

    // 0x14015fdaa: imul r14, rbp
    r14 = t123;

    // 0x14015fdae: xor r14, rax
    r14 = t124;

    // 0x14015fdb1: mov ecx, r14d
    rcx = t125;

    // 0x14015fdb4: shr r15, cl
    r15 = 0x0;

    // 0x14015fdba: imul rdx, r15
    rdx = 0x0;

    // 0x14015fdc8: imul rax, rbp
    rax = t126;

    // 0x14015fdd6: xor rcx, r12
    rcx = t127;

    // 0x14015fdd9: xor rcx, rax
    rcx = t128;

    // 0x14015fde6: imul rax, rbp
    rax = t129;

    // 0x14015fdf1: sub r8, rax
    r8 = t130;

    // 0x14015fdf4: call r8
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t131;
    *(uint8_t*)0x7fff001fee4e = t132;
    *(uint8_t*)0x7fff001fee4d = t133;
    *(uint8_t*)0x7fff001fee4c = t134;
    *(uint8_t*)0x7fff001fee4b = t135;
    *(uint8_t*)0x7fff001fee4a = t136;
    *(uint8_t*)0x7fff001fee49 = t137;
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
    *(uint8_t*)0x7fff001fee77 = t138;
    *(uint8_t*)0x7fff001fee76 = t139;
    *(uint8_t*)0x7fff001fee75 = t140;
    *(uint8_t*)0x7fff001fee74 = t141;
    *(uint8_t*)0x7fff001fee73 = t142;
    *(uint8_t*)0x7fff001fee72 = t143;
    *(uint8_t*)0x7fff001fee71 = t144;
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
    *(uint8_t*)0x7fff001fee97 = t145;
    *(uint8_t*)0x7fff001fee96 = t146;
    *(uint8_t*)0x7fff001fee95 = t147;
    *(uint8_t*)0x7fff001fee94 = t148;
    *(uint8_t*)0x7fff001fee93 = t149;
    *(uint8_t*)0x7fff001fee92 = t150;
    *(uint8_t*)0x7fff001fee91 = t151;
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
    *(uint8_t*)0x7fff001feecf = t152;
    *(uint8_t*)0x7fff001feece = t153;
    *(uint8_t*)0x7fff001feecd = t154;
    *(uint8_t*)0x7fff001feecc = t155;
    *(uint8_t*)0x7fff001feecb = t156;
    *(uint8_t*)0x7fff001feeca = t157;
    *(uint8_t*)0x7fff001feec9 = t158;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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
    *(uint8_t*)0x7fff001fef2f = t166;
    *(uint8_t*)0x7fff001fef2e = t167;
    *(uint8_t*)0x7fff001fef2d = t168;
    *(uint8_t*)0x7fff001fef2c = t169;
    *(uint8_t*)0x7fff001fef2b = t170;
    *(uint8_t*)0x7fff001fef2a = t171;
    *(uint8_t*)0x7fff001fef29 = t172;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t173;
    *(uint8_t*)0x7fff001fef3e = t174;
    *(uint8_t*)0x7fff001fef3d = t175;
    *(uint8_t*)0x7fff001fef3c = t176;
    *(uint8_t*)0x7fff001fef3b = t177;
    *(uint8_t*)0x7fff001fef3a = t178;
    *(uint8_t*)0x7fff001fef39 = t179;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t180;
    *(uint8_t*)0x7fff001fef46 = t181;
    *(uint8_t*)0x7fff001fef45 = t182;
    *(uint8_t*)0x7fff001fef44 = t183;
    *(uint8_t*)0x7fff001fef43 = t184;
    *(uint8_t*)0x7fff001fef42 = t185;
    *(uint8_t*)0x7fff001fef41 = t186;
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
    *(uint8_t*)0x7fff001fef67 = t187;
    *(uint8_t*)0x7fff001fef66 = t188;
    *(uint8_t*)0x7fff001fef65 = t189;
    *(uint8_t*)0x7fff001fef64 = t190;
    *(uint8_t*)0x7fff001fef63 = t191;
    *(uint8_t*)0x7fff001fef62 = t192;
    *(uint8_t*)0x7fff001fef61 = t193;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t194;
    *(uint8_t*)0x7fff001fef96 = t195;
    *(uint8_t*)0x7fff001fef95 = t196;
    *(uint8_t*)0x7fff001fef94 = t197;
    *(uint8_t*)0x7fff001fef93 = t198;
    *(uint8_t*)0x7fff001fef92 = t199;
    *(uint8_t*)0x7fff001fef91 = t200;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t201;
    *(uint8_t*)0x7fff001fef9e = t202;
    *(uint8_t*)0x7fff001fef9d = t203;
    *(uint8_t*)0x7fff001fef9c = t204;
    *(uint8_t*)0x7fff001fef9b = t205;
    *(uint8_t*)0x7fff001fef9a = t206;
    *(uint8_t*)0x7fff001fef99 = t207;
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
    *(uint8_t*)0x7fff001fefb7 = t208;
    *(uint8_t*)0x7fff001fefb6 = t209;
    *(uint8_t*)0x7fff001fefb5 = t210;
    *(uint8_t*)0x7fff001fefb4 = t211;
    *(uint8_t*)0x7fff001fefb3 = t212;
    *(uint8_t*)0x7fff001fefb2 = t213;
    *(uint8_t*)0x7fff001fefb1 = t214;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14049b498: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401fe0f6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401fe104: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401fe116: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1401fe128: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1401fe13d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141808c88: push rbp
    *(uint8_t*)0x7fff001fee37 = t187;
    *(uint8_t*)0x7fff001fee36 = t188;
    *(uint8_t*)0x7fff001fee35 = t189;
    *(uint8_t*)0x7fff001fee34 = t190;
    *(uint8_t*)0x7fff001fee33 = t191;
    *(uint8_t*)0x7fff001fee32 = t192;
    *(uint8_t*)0x7fff001fee31 = t193;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141808c97: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x1;
    *(uint8_t*)0x7fff001fed16 = 0xdf;
    *(uint8_t*)0x7fff001fed15 = 0xc5;
    *(uint8_t*)0x7fff001fed14 = 0x89;
    *(uint8_t*)0x7fff001fed13 = 0x92;
    *(uint8_t*)0x7fff001fed12 = 0x6;
    *(uint8_t*)0x7fff001fed11 = 0x93;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x141808ca3: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t215;
    *(uint8_t*)0x7fff001fecbe = t216;
    *(uint8_t*)0x7fff001fecbd = t217;
    *(uint8_t*)0x7fff001fecbc = t218;
    *(uint8_t*)0x7fff001fecbb = t219;
    *(uint8_t*)0x7fff001fecba = t220;
    *(uint8_t*)0x7fff001fecb9 = t221;
    *(uint64_t*)0x7fff001fecb8 = v2844;

    // 0x141808caf: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t222;
    *(uint8_t*)0x7fff001fed6e = t223;
    *(uint8_t*)0x7fff001fed6d = t224;
    *(uint8_t*)0x7fff001fed6c = t225;
    *(uint8_t*)0x7fff001fed6b = t226;
    *(uint8_t*)0x7fff001fed6a = t227;
    *(uint8_t*)0x7fff001fed69 = t228;
    *(uint64_t*)0x7fff001fed68 = v2857;

    // 0x141808cbb: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v2870;

    // 0x141808cec: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfc77037076db8c58;

    // 0x141808d24: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2953;

    // 0x141808d3b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x40;
    *(uint8_t*)0x7fff001feca6 = 0xe5;
    *(uint8_t*)0x7fff001feca5 = 0x28;
    *(uint8_t*)0x7fff001feca4 = 0x90;
    *(uint8_t*)0x7fff001feca3 = 0x71;
    *(uint8_t*)0x7fff001feca2 = 0x90;
    *(uint8_t*)0x7fff001feca1 = 0x5b;
    *(uint64_t*)0x7fff001feca0 = v2974;

    // 0x141808d47: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t229;
    *(uint8_t*)0x7fff001fedf6 = t230;
    *(uint8_t*)0x7fff001fedf5 = t231;
    *(uint8_t*)0x7fff001fedf4 = t232;
    *(uint8_t*)0x7fff001fedf3 = t233;
    *(uint8_t*)0x7fff001fedf2 = t234;
    *(uint8_t*)0x7fff001fedf1 = t235;
    *(uint64_t*)0x7fff001fedf0 = v2989;

    // 0x141808d53: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3002;

    // 0x141808d62: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3015;

    // 0x141808d71: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t236;
    *(uint8_t*)0x7fff001fed76 = t237;
    *(uint8_t*)0x7fff001fed75 = t238;
    *(uint8_t*)0x7fff001fed74 = t239;
    *(uint8_t*)0x7fff001fed73 = t240;
    *(uint8_t*)0x7fff001fed72 = t241;
    *(uint8_t*)0x7fff001fed71 = t242;
    *(uint64_t*)0x7fff001fed70 = v3028;

    // 0x141808d80: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3041;

    // 0x141808d8f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t243;
    *(uint8_t*)0x7fff001fecae = t244;
    *(uint8_t*)0x7fff001fecad = t245;
    *(uint8_t*)0x7fff001fecac = t246;
    *(uint8_t*)0x7fff001fecab = t247;
    *(uint8_t*)0x7fff001fecaa = t248;
    *(uint8_t*)0x7fff001feca9 = t249;
    *(uint64_t*)0x7fff001feca8 = v3054;

    // 0x141808d9e: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x88;
    *(uint8_t*)0x7fff001fecc6 = 0xd7;
    *(uint8_t*)0x7fff001fecc5 = 0x50;
    *(uint8_t*)0x7fff001fecc4 = 0x75;
    *(uint8_t*)0x7fff001fecc3 = 0xf7;
    *(uint8_t*)0x7fff001fecc2 = 0xa4;
    *(uint8_t*)0x7fff001fecc1 = 0x42;
    *(uint64_t*)0x7fff001fecc0 = v3067;

    // 0x141808dad: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3080;

    // 0x141808dc9: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3095;

    // 0x141808dd6: cmp ecx, 0x78
    *(bytes<0>*)<sym> = 0x0;

    // 0x141808df0: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141808e39: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x141808e46: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7b = 0x0;
    *(uint8_t*)0x7a = 0x0;
    *(uint8_t*)0x79 = 0x0;
    *(uint8_t*)0x78 = 0x1;
    *(uint32_t*)0x78 = 0x1;

    // 0x141808e6d: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t250;
    *(uint8_t*)0x7fff001fed26 = t251;
    *(uint8_t*)0x7fff001fed25 = t252;
    *(uint8_t*)0x7fff001fed24 = t253;
    *(uint8_t*)0x7fff001fed23 = t254;
    *(uint8_t*)0x7fff001fed22 = t255;
    *(uint8_t*)0x7fff001fed21 = t256;
    *(uint64_t*)0x7fff001fed20 = v2883;

    // 0x141808e9e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t257;
    *(uint8_t*)0x7fff001fee26 = t258;
    *(uint8_t*)0x7fff001fee25 = t259;
    *(uint8_t*)0x7fff001fee24 = t260;
    *(uint8_t*)0x7fff001fee23 = t261;
    *(uint8_t*)0x7fff001fee22 = t262;
    *(uint8_t*)0x7fff001fee21 = t263;
    *(uint64_t*)0x7fff001fee20 = v3384;

    // 0x141808efc: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x141808f3e: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3579;

    // 0x141808f52: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3428;

    // 0x141808f82: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x5d;
    *(uint8_t*)0x7fff001fed7e = 0xa5;
    *(uint8_t*)0x7fff001fed7d = 0xd1;
    *(uint8_t*)0x7fff001fed7c = 0xb8;
    *(uint64_t*)0x7fff001fed78 = v3575;

    // 0x141808f96: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3691;

    // 0x141808fe5: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3794;

    // 0x141809032: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t264;
    *(uint8_t*)0x7fff001fed3e = t265;
    *(uint8_t*)0x7fff001fed3d = t266;
    *(uint8_t*)0x7fff001fed3c = t267;
    *(uint8_t*)0x7fff001fed3b = t268;
    *(uint8_t*)0x7fff001fed3a = t269;
    *(uint8_t*)0x7fff001fed39 = t270;
    *(uint64_t*)0x7fff001fed38 = v3878;

    // 0x141809050: mov qword ptr [r8 + rax], rcx
    *(uint8_t*)0x457 = 0x0;
    *(uint8_t*)0x456 = 0x0;
    *(uint8_t*)0x455 = 0x0;
    *(uint8_t*)0x454 = 0x0;
    *(uint8_t*)0x453 = 0x0;
    *(uint8_t*)0x452 = 0x0;
    *(uint8_t*)0x451 = 0x0;
    *(uint64_t*)0x450 = v3857;

    // 0x1418090b7: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t271;
    *(uint8_t*)0x7fff001fed86 = t272;
    *(uint8_t*)0x7fff001fed85 = t273;
    *(uint8_t*)0x7fff001fed84 = t274;
    *(uint8_t*)0x7fff001fed83 = t275;
    *(uint8_t*)0x7fff001fed82 = t276;
    *(uint8_t*)0x7fff001fed81 = t277;
    *(uint64_t*)0x7fff001fed80 = v4044;

    // 0x1418090c2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4063;

    // 0x1418090f5: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141809117: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14180911c: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141809145: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4262;

    // 0x141809184: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4320;

    // 0x1418091d2: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3814;

    // 0x1418091e3: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t278;
    *(uint8_t*)0x7fff001fed96 = t279;
    *(uint8_t*)0x7fff001fed95 = t280;
    *(uint8_t*)0x7fff001fed94 = t281;
    *(uint8_t*)0x7fff001fed93 = t282;
    *(uint8_t*)0x7fff001fed92 = t283;
    *(uint8_t*)0x7fff001fed91 = t284;
    *(uint64_t*)0x7fff001fed90 = v4436;

    // 0x1418091ee: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4455;

    // 0x141809202: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v4484;

    // 0x14180920a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4503;

    // 0x14180921b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t285;
    *(uint8_t*)0x7fff001fed9e = t286;
    *(uint8_t*)0x7fff001fed9d = t287;
    *(uint8_t*)0x7fff001fed9c = t288;
    *(uint8_t*)0x7fff001fed9b = t289;
    *(uint8_t*)0x7fff001fed9a = t290;
    *(uint8_t*)0x7fff001fed99 = t291;
    *(uint64_t*)0x7fff001fed98 = v4532;

    // 0x141809226: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4551;

    // 0x14180922d: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2913;

    // 0x141809249: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t292;
    *(uint8_t*)0x7fff001fedb6 = t293;
    *(uint8_t*)0x7fff001fedb5 = t294;
    *(uint8_t*)0x7fff001fedb4 = t295;
    *(uint8_t*)0x7fff001fedb3 = t296;
    *(uint8_t*)0x7fff001fedb2 = t297;
    *(uint8_t*)0x7fff001fedb1 = t298;
    *(uint64_t*)0x7fff001fedb0 = v4597;

    // 0x141809259: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa383cb3b95e6ee5e;

    // 0x14180925f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4633;

    // 0x141809276: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x46;
    *(uint8_t*)0x7fff001fed66 = 0xb0;
    *(uint8_t*)0x7fff001fed65 = 0x91;
    *(uint8_t*)0x7fff001fed64 = 0xc2;
    *(uint8_t*)0x7fff001fed63 = 0xe2;
    *(uint8_t*)0x7fff001fed62 = 0x9c;
    *(uint8_t*)0x7fff001fed61 = 0x86;
    *(uint64_t*)0x7fff001fed60 = v2885;

    // 0x141809308: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4686;

    // 0x141809324: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x36;

    // 0x141809346: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x81;
    *(uint8_t*)0x7fff001fedce = 0x4c;
    *(uint8_t*)0x7fff001fedcd = 0x65;
    *(uint8_t*)0x7fff001fedcc = 0x4e;
    *(uint64_t*)0x7fff001fedc8 = v4811;

    // 0x14180939b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x30a384351e1513a8;

    // 0x1418093af: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5024;

    // 0x1418093b9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t299;
    *(uint8_t*)0x7fff001fedc6 = t300;
    *(uint8_t*)0x7fff001fedc5 = t301;
    *(uint8_t*)0x7fff001fedc4 = t302;
    *(uint8_t*)0x7fff001fedc3 = t303;
    *(uint8_t*)0x7fff001fedc2 = t304;
    *(uint8_t*)0x7fff001fedc1 = t305;
    *(uint64_t*)0x7fff001fedc0 = v5056;

    // 0x141809413: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5156;

    // 0x141809492: mov ecx, r14d
    *(bytes<0>*)<sym> = t306;

    // 0x1418094a0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5296;

    // 0x1418094c2: mov ecx, r14d
    *(bytes<0>*)<sym> = t306;

    // 0x1418094fc: mov ecx, r14d
    *(bytes<0>*)<sym> = t306;

    // 0x14180953c: mov ecx, r14d
    *(bytes<0>*)<sym> = t306;

    // 0x14180957a: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5551;

    // 0x141809587: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xaf;
    *(uint8_t*)0x7fff001fedc6 = 0xfb;
    *(uint8_t*)0x7fff001fedc5 = 0xb7;
    *(uint8_t*)0x7fff001fedc4 = 0x7b;
    *(uint8_t*)0x7fff001fedc3 = 0xfb;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xfd;
    *(uint64_t*)0x7fff001fedc0 = v5573;

    // 0x1418095ad: mov ecx, r14d
    *(bytes<0>*)<sym> = t306;

    // 0x1418095d1: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xec;
    *(uint8_t*)0x7fff001fece6 = 0x1a;
    *(uint8_t*)0x7fff001fece5 = 0xfa;
    *(uint8_t*)0x7fff001fece4 = 0x93;
    *(uint8_t*)0x7fff001fece3 = 0x43;
    *(uint8_t*)0x7fff001fece2 = 0x3c;
    *(uint8_t*)0x7fff001fece1 = 0xc8;
    *(uint64_t*)0x7fff001fece0 = v5665;

    // 0x1418095fe: mov ecx, r14d
    *(bytes<0>*)<sym> = t306;

    // 0x14180961b: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x45f = 0x0;
    *(uint8_t*)0x45e = 0x0;
    *(uint8_t*)0x45d = 0x0;
    *(uint8_t*)0x45c = 0x0;
    *(uint8_t*)0x45b = 0x0;
    *(uint8_t*)0x45a = 0x0;
    *(uint8_t*)0x459 = 0x0;
    *(uint64_t*)0x458 = v5736;

    // 0x141809622: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5749;

    // 0x141809678: mov ecx, esi
    *(bytes<0>*)<sym> = t307;

    // 0x1418096a7: mov ecx, esi
    *(bytes<0>*)<sym> = t308;

    // 0x1418096c6: cmp r10, rcx
    *(bytes<0>*)<sym> = t309;

    // 0x1418096cd: mov edi, esi
    *(bytes<0>*)<sym> = t310;

    // 0x1418096cf: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = t310;

    // 0x1418096f8: mov ecx, esi
    *(bytes<0>*)<sym> = t311;

    // 0x141809713: cmp r10, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x14180971a: mov r10d, esi
    *(bytes<0>*)<sym> = t313;

    // 0x14180971d: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = t313;

    // 0x141809749: mov ecx, esi
    *(bytes<0>*)<sym> = t314;

    // 0x141809760: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6121;

    // 0x14180976c: mov qword ptr [r12 + rsi], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6121;

    // 0x14180977d: or r12d, edi
    *(bytes<0>*)<sym> = t315;

    // 0x14180978c: cmp r9, rax
    *(bytes<0>*)<sym> = t316;

    // 0x141809792: mov edi, ecx
    *(bytes<0>*)<sym> = t317;

    // 0x141809794: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = t317;

    // 0x1418097ff: or r12d, edi
    *(bytes<0>*)<sym> = t318;

    // 0x14180980c: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6336;

    // 0x141809833: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbec80c213d77fbae;

    // 0x14180983d: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141809887: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4d8823ad5890781c;

    // 0x141809890: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1418098d2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4178a8e61b72fce9;

    // 0x1418098e7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6580;

    // 0x1418098fc: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x14180993a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6667;

    // 0x141809948: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0xbe;
    *(uint8_t*)0x7fff001fedae = 0x76;
    *(uint8_t*)0x7fff001fedad = 0x1a;
    *(uint8_t*)0x7fff001fedac = 0xc6;
    *(uint8_t*)0x7fff001fedab = 0xc4;
    *(uint8_t*)0x7fff001fedaa = 0x7c;
    *(uint8_t*)0x7fff001feda9 = 0x7c;
    *(uint64_t*)0x7fff001feda8 = v6696;

    // 0x141809970: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6742;

    // 0x141809977: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6746;

    // 0x141809981: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6368;

    // 0x1418099e1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6871;

    // 0x141809a68: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7047;

    // 0x141809a7f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x28a8b46a6ae79add;

    // 0x141809a86: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141809ace: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x76dd889fe1b742c2;

    // 0x141809ad6: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141809b11: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0xfd;
    *(uint64_t*)0x7fff001ff008 = v7247;

    // 0x141809b29: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x35a21a7ab9057376;

    // 0x141809b34: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141809b74: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x42;
    *(uint8_t*)0x7fff001fedb6 = 0xd9;
    *(uint8_t*)0x7fff001fedb5 = 0xea;
    *(uint8_t*)0x7fff001fedb4 = 0x7;
    *(uint8_t*)0x7fff001fedb3 = 0xe;
    *(uint8_t*)0x7fff001fedb2 = 0x4f;
    *(uint8_t*)0x7fff001fedb1 = 0x62;
    *(uint64_t*)0x7fff001fedb0 = v7374;

    // 0x141809be7: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x77;
    *(uint8_t*)0x7fff001fee16 = 0x30;
    *(uint8_t*)0x7fff001fee15 = 0x57;
    *(uint8_t*)0x7fff001fee14 = 0x3e;
    *(uint8_t*)0x7fff001fee13 = 0xd7;
    *(uint8_t*)0x7fff001fee12 = 0x88;
    *(uint8_t*)0x7fff001fee11 = 0x1c;
    *(uint64_t*)0x7fff001fee10 = v7520;

    // 0x141809c6f: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7317;

    // 0x141809c76: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7734;

    // 0x141809cae: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fee47 = 0x77;
    *(uint8_t*)0x7fff001fee46 = 0x30;
    *(uint8_t*)0x7fff001fee45 = 0x57;
    *(uint8_t*)0x7fff001fee44 = 0x3e;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0x88;
    *(uint8_t*)0x7fff001fee41 = 0x1c;
    *(uint64_t*)0x7fff001fee40 = v7528;

    // 0x141809cb1: mov qword ptr [r11 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
    *(uint64_t*)0x7fff001fee48 = v7699;

    // 0x141809cc9: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7853;

    // 0x141809ce9: mov qword ptr [r11 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7884;

    // 0x141809d32: mov qword ptr [r11 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t326;
    *(uint8_t*)0x7fff001fef2e = t327;
    *(uint8_t*)0x7fff001fef2d = t328;
    *(uint8_t*)0x7fff001fef2c = t329;
    *(uint8_t*)0x7fff001fef2b = t330;
    *(uint8_t*)0x7fff001fef2a = t331;
    *(uint8_t*)0x7fff001fef29 = t332;
    *(uint64_t*)0x7fff001fef28 = v7984;

    // 0x141809d75: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x6c;
    *(uint8_t*)0x7fff001fed76 = 0xc5;
    *(uint8_t*)0x7fff001fed75 = 0x2c;
    *(uint8_t*)0x7fff001fed74 = 0xb7;
    *(uint8_t*)0x7fff001fed73 = 0x96;
    *(uint8_t*)0x7fff001fed72 = 0x6b;
    *(uint8_t*)0x7fff001fed71 = 0x6b;
    *(uint64_t*)0x7fff001fed70 = v8047;

    // 0x141809d90: and r11d, eax
    *(bytes<0>*)<sym> = t333;

    // 0x141809de2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xb8;
    *(uint8_t*)0x7fff001fedfe = 0xb2;
    *(uint8_t*)0x7fff001fedfd = 0x37;
    *(uint8_t*)0x7fff001fedfc = 0x9;
    *(uint8_t*)0x7fff001fedfb = 0x60;
    *(uint8_t*)0x7fff001fedfa = 0xe9;
    *(uint8_t*)0x7fff001fedf9 = 0x9a;
    *(uint64_t*)0x7fff001fedf8 = v8160;

    // 0x141809e61: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8319;

    // 0x141809ea1: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
    *(uint64_t*)0x7fff001fefb0 = v8436;

    // 0x141809ebc: mov esi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t313;

    // 0x141809ec2: or esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t341;

    // 0x141809ec8: or esi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t342;

    // 0x141809f5d: mov dword ptr [r11 + 0x198], ebx
    *(uint32_t*)0x7fff001fefd8 = 0x150878af;

    // 0x141809f9f: mov dword ptr [r11 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x3373c653;

    // 0x141809fee: mov dword ptr [r11 + 0x1a0], edx
    *(uint32_t*)0x7fff001fefe0 = 0x760d1d94;

    // 0x14180a01e: mov dword ptr [r11 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x139a3258;

    // 0x14180a061: mov dword ptr [r11 + 0x1a8], eax
    *(uint32_t*)0x7fff001fefe8 = 0x82a97043;

    // 0x14180a0a6: mov dword ptr [r11 + 0x1ac], eax
    *(uint32_t*)0x7fff001fefec = 0x15b79a49;

    // 0x14180a0e4: mov dword ptr [r11 + 0x1b0], esi
    *(uint32_t*)0x7fff001feff0 = 0x572596eb;

    // 0x14180a0fa: mov dword ptr [r11 + 0x1b4], edx
    *(uint32_t*)0x7fff001feff4 = 0xd7ae7838;

    // 0x14047fa96: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x14047fa9b;

    // 0x14047faa3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xfa;
    *(uint64_t*)0x7fff001feff8 = 0x14047faa7;

    // 0x14015fd15: push r15
    *(uint8_t*)0x7fff001feff7 = t343;
    *(uint8_t*)0x7fff001feff6 = t344;
    *(uint8_t*)0x7fff001feff5 = t345;
    *(uint8_t*)0x7fff001feff4 = t346;
    *(uint8_t*)0x7fff001feff3 = t347;
    *(uint8_t*)0x7fff001feff2 = t348;
    *(uint8_t*)0x7fff001feff1 = t349;
    *(uint64_t*)0x7fff001feff0 = v9480;

    // 0x14015fd17: push r14
    *(uint8_t*)0x7fff001fefef = t350;
    *(uint8_t*)0x7fff001fefee = t351;
    *(uint8_t*)0x7fff001fefed = t352;
    *(uint8_t*)0x7fff001fefec = t353;
    *(uint8_t*)0x7fff001fefeb = t354;
    *(uint8_t*)0x7fff001fefea = t355;
    *(uint8_t*)0x7fff001fefe9 = t356;
    *(uint64_t*)0x7fff001fefe8 = v9456;

    // 0x14015fd19: push r13
    *(uint8_t*)0x7fff001fefe7 = t357;
    *(uint8_t*)0x7fff001fefe6 = t358;
    *(uint8_t*)0x7fff001fefe5 = t359;
    *(uint8_t*)0x7fff001fefe4 = t360;
    *(uint8_t*)0x7fff001fefe3 = t361;
    *(uint8_t*)0x7fff001fefe2 = t362;
    *(uint8_t*)0x7fff001fefe1 = t363;
    *(uint64_t*)0x7fff001fefe0 = v9478;

    // 0x14015fd1b: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9454;

    // 0x14015fd1d: push rsi
    *(uint8_t*)0x7fff001fefd7 = t364;
    *(uint8_t*)0x7fff001fefd6 = t365;
    *(uint8_t*)0x7fff001fefd5 = t366;
    *(uint8_t*)0x7fff001fefd4 = t367;
    *(uint8_t*)0x7fff001fefd3 = t368;
    *(uint8_t*)0x7fff001fefd2 = t369;
    *(uint8_t*)0x7fff001fefd1 = t370;
    *(uint64_t*)0x7fff001fefd0 = v9464;

    // 0x14015fd1e: push rdi
    *(uint8_t*)0x7fff001fefcf = t371;
    *(uint8_t*)0x7fff001fefce = t372;
    *(uint8_t*)0x7fff001fefcd = t373;
    *(uint8_t*)0x7fff001fefcc = t374;
    *(uint8_t*)0x7fff001fefcb = t375;
    *(uint8_t*)0x7fff001fefca = t376;
    *(uint8_t*)0x7fff001fefc9 = t377;
    *(uint64_t*)0x7fff001fefc8 = v9496;

    // 0x14015fd1f: push rbp
    *(uint8_t*)0x7fff001fefc7 = t378;
    *(uint8_t*)0x7fff001fefc6 = t379;
    *(uint8_t*)0x7fff001fefc5 = t380;
    *(uint8_t*)0x7fff001fefc4 = t381;
    *(uint8_t*)0x7fff001fefc3 = t382;
    *(uint8_t*)0x7fff001fefc2 = t383;
    *(uint8_t*)0x7fff001fefc1 = t384;
    *(uint64_t*)0x7fff001fefc0 = v9486;

    // 0x14015fd20: push rbx
    *(uint8_t*)0x7fff001fefbf = t385;
    *(uint8_t*)0x7fff001fefbe = t386;
    *(uint8_t*)0x7fff001fefbd = t387;
    *(uint8_t*)0x7fff001fefbc = t388;
    *(uint8_t*)0x7fff001fefbb = t389;
    *(uint8_t*)0x7fff001fefba = t390;
    *(uint8_t*)0x7fff001fefb9 = t391;
    *(uint64_t*)0x7fff001fefb8 = v9494;

    // 0x14015fd81: cmp r15, qword ptr [rsi + 0x10]
    *(bytes<0>*)<sym> = v9703;

    // 0x14015fdb1: mov ecx, r14d
    *(bytes<0>*)<sym> = t392;

    // 0x14015fdf4: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x15;
    *(uint8_t*)0x7fff001fef89 = 0xfd;
    *(uint64_t*)0x7fff001fef88 = 0x14015fdf7;

    // 0xf2f3326b645e2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0xf2f3326b645e2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0xf2f3326b645e2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0xf2f3326b645e2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0xf2f3326b645e2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0xf2f3326b645e2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0xf2f3326b645e2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0xf2f3326b645e2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0xf2f3326b645e2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0xf2f3326b645e2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0xf2f3326b645e2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0xf2f3326b645e300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0xf2f3326b645e302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0xf2f3326b645e304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0xf2f3326b645e306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0xf2f3326b645e308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0xf2f3326b645e30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0xf2f3326b645e30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0xf2f3326b645e30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0xf2f3326b645e310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0xf2f3326b645e312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0xf2f3326b645e314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0xf2f3326b645e316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0xf2f3326b645e318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0xf2f3326b645e31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0xf2f3326b645e31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0xf2f3326b645e31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0xf2f3326b645e320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0xf2f3326b645e322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0xf2f3326b645e324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0xf2f3326b645e326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0xf2f3326b645e328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0xf2f3326b645e32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0xf2f3326b645e32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0xf2f3326b645e32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0xf2f3326b645e330: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0xf2f3326b645e332: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0xf2f3326b645e334: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0xf2f3326b645e336: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0xf2f3326b645e338: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0xf2f3326b645e33a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0xf2f3326b645e33c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0xf2f3326b645e33e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;
```
