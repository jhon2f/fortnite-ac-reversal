# Devirtualized pseudocode — chain driver_140431797

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140431797` |
| seed | `0xe845d9bd79188ad9` |
| insns_emulated | `4000` |
| expected_insns | `1541` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1412 |
| raw mem_writes | 6443 |
| stmts after lifting | 7855 |
| constant-only writes before fold | 6808 |
| constant-only writes after fold  | 6808 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 5841 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff090
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12bc
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3500)
    t2 = (v3804 - v3529)
    t3 = (v3841 + v3833)
    t4 = (v4328 & v4324)
    t5 = (v4330 + v4330)
    t6 = (v4324 + v4326)
    t7 = (v4345 - v4337)
    t8 = (v4382 & v4380)
    t9 = (v4353 & v4380)
   t10 = (v4398 >> 0x23)
   t11 = (v4326 >> 0x22)
   t12 = zext<?>(v4414)
   t13 = (v4355 & v4380)
   t14 = concat(0x0, (((~(v4438) & ~(v4442)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v4446)
   t16 = zext<?>(v4462)
   t17 = zext<?>(v4471)
   t18 = zext<?>(v4480)
   t19 = (v4481 << 0x23)
   t20 = (v4489 | v4422)
   t21 = (v4524 + v4496)
   t22 = (v5840 - v5847)
   t23 = (v5849 + v5831)
   t24 = (v5871 - v5847)
   t25 = (v7083 ^ v7079)
   t26 = (v7085 * v7079)
   t27 = (v7096 >> 0x3c)
   t28 = (v7122 >> 0x24)
   t29 = zext<?>(v7133)
   t30 = (v7126 >> (zext<64>(extract<7:0>(v7098)) & 0x3f))
   t31 = (v7136 ^ v7092)
   t32 = (v7157 * v7079)
   t33 = (v7170 ^ v7168)
   t34 = (v7174 * v7168)
   t35 = (v7185 >> 0x3c)
   t36 = (v7194 >> 0x24)
   t37 = zext<?>(v7205)
   t38 = (v7198 >> (zext<64>(extract<7:0>(v7187)) & 0x3f))
   t39 = (v7208 ^ v7181)
   t40 = (v7215 * v7168)
   t41 = (v7164 ^ v7222)
   t42 = concat(0x58a94ee0b82525, ((v7307 == 1) ? 0x1 : 0x0))
   t43 = (v7317 ^ v7315)
   t44 = (v7319 * v7315)
   t45 = (v7330 >> 0x3c)
   t46 = (v7339 >> 0x24)
   t47 = zext<?>(v7350)
   t48 = (v7343 >> (zext<64>(extract<7:0>(v7332)) & 0x3f))
   t49 = (v7353 ^ v7326)
   t50 = (v7360 * v7315)
   t51 = (v7367 ^ v7222)
   t52 = concat(0x0, ((v7393 == 1) ? 0x1 : 0x0))
   t53 = (v7412 ^ v7410)
   t54 = (v7416 * v7410)
   t55 = (v7427 >> 0x3c)
   t56 = (v7436 >> 0x24)
   t57 = zext<?>(v7447)
   t58 = (v7440 >> (zext<64>(extract<7:0>(v7429)) & 0x3f))
   t59 = (v7450 ^ v7423)
   t60 = (v7457 * v7410)
   t61 = zext<?>(v7468)
   t62 = concat(extract<63:8>(v7469), (((v7307 == 1) ? 0x1 : 0x0) & ((v7393 == 1) ? 0x1 : 0x0)))
   t63 = concat(extract<63:8>(v7469), 0x0)
   t64 = (v7464 ^ v7222)
   t65 = concat(0x0, ((v7507 == 1) ? 0x1 : 0x0))
   t66 = (v7520 ^ v7518)
   t67 = (v7522 * v7518)
   t68 = (v7533 >> 0x3c)
   t69 = (v7542 >> 0x24)
   t70 = zext<?>(v7553)
   t71 = (v7546 >> (zext<64>(extract<7:0>(v7535)) & 0x3f))
   t72 = (v7556 ^ v7529)
   t73 = (v7563 * v7518)
   t74 = (v7570 ^ v7222)
   t75 = (v7603 ^ v7599)
   t76 = (v7605 * v7599)
   t77 = (v7616 >> 0x3c)
   t78 = (v7644 >> 0x2e)
   t79 = zext<?>(v7655)
   t80 = (v7648 >> (zext<64>(extract<7:0>(v7618)) & 0x3f))
   t81 = (v7665 + v7589)
   t82 = (v7658 ^ v7612)
   t83 = (v7675 * v7599)
   t84 = (v7688 ^ v7686)
   t85 = (v7690 * v7686)
   t86 = (v7701 >> 0x3c)
   t87 = (v7710 >> 0x2e)
   t88 = zext<?>(v7721)
   t89 = (v7714 >> (zext<64>(extract<7:0>(v7703)) & 0x3f))
   t90 = (v7724 ^ v7697)
   t91 = (v7731 * v7686)
   t92 = (v7682 ^ v7738)
   t93 = (v7749 ^ v7742)
   t94 = (v7760 ^ v7758)
   t95 = (v7762 * v7758)
   t96 = (v7773 >> 0x3c)
   t97 = (v7782 >> 0x2e)
   t98 = zext<?>(v7793)
   t99 = (v7786 >> (zext<64>(extract<7:0>(v7775)) & 0x3f))
  t100 = (v7796 ^ v7769)
  t101 = (v7803 * v7758)
  t102 = (v7810 ^ v7738)
  t103 = (v7821 ^ v7814)
  t104 = (v7823 | v7751)
  t105 = concat(extract<63:8>(v7469), ((v7907 == 1) ? 0x1 : 0x0))
  t106 = (v7913 ^ v7911)
  t107 = (v7915 * v7911)
  t108 = (v7926 >> 0x3c)
  t109 = (v7935 >> 0x2e)
  t110 = zext<?>(v7946)
  t111 = (v7939 >> (zext<64>(extract<7:0>(v7928)) & 0x3f))
  t112 = (v7949 ^ v7922)
  t113 = (v7956 * v7911)
  t114 = (v7963 ^ v7738)
  t115 = concat(0x0, ((v7996 == 1) ? 0x1 : 0x0))
  t116 = (v7601 ^ v8000)
  t117 = (v8002 * v8000)
  t118 = (v8013 >> 0x3c)
  t119 = (v8022 >> 0x2e)
  t120 = zext<?>(v8033)
  t121 = (v8026 >> (zext<64>(extract<7:0>(v8015)) & 0x3f))
  t122 = (v8036 ^ v8009)
  t123 = (v8043 * v8000)
  t124 = (v8050 ^ v7738)
  t125 = (v8106 + v8098)
  t126 = (v8185 * v8187)
  t127 = (v8189 - v8193)
  t128 = (v8240 - v8227)
  t129 = (v8258 - v8227)
  t130 = (v8278 + v8270)
  t131 = (v8345 & v8330)
  t132 = (v8343 >> 0x18)
  t133 = (v8368 & v8330)
  t134 = (v8605 >> 0x30)
  t135 = (v8815 - v8227)
  t136 = (v9259 - v9261)
  t137 = (v9275 - v9261)
  t138 = (v9261 + v9271)
  t139 = (v9277 - v9271)
  t140 = (v9324 - v9326)
  t141 = (v9336 + v9326)
  t142 = zext<?>(v9436)
  t143 = concat(extract<63:8>(v9437), (((v7507 == 1) ? 0x1 : 0x0) & ((v7307 == 1) ? 0x1 : 0x0)))
  t144 = concat(extract<63:8>(v9437), 0x0)
  t145 = (v9872 - v9874)
  t146 = (v9874 + v9884)
  t147 = (v9888 - v9884)
  t148 = (v9912 + v9904)
  t149 = (v9945 - v9947)
  t150 = (v9957 + v9947)
  t151 = (v9980 - v9982)
  t152 = (v9992 + v9982)
  t153 = (v10015 - v10017)
  t154 = (v10027 + v10017)
  t155 = (v10375 - v10353)
  t156 = (v10395 + v10393)
  t157 = extract<63:56>(v2048)
  t158 = extract<55:48>(v2048)
  t159 = extract<47:40>(v2048)
  t160 = extract<39:32>(v2048)
  t161 = extract<31:24>(v2048)
  t162 = extract<23:16>(v2048)
  t163 = extract<15:8>(v2048)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2054)
  t172 = extract<55:48>(v2054)
  t173 = extract<47:40>(v2054)
  t174 = extract<39:32>(v2054)
  t175 = extract<31:24>(v2054)
  t176 = extract<23:16>(v2054)
  t177 = extract<15:8>(v2054)
  t178 = extract<63:56>(v2058)
  t179 = extract<55:48>(v2058)
  t180 = extract<47:40>(v2058)
  t181 = extract<39:32>(v2058)
  t182 = extract<31:24>(v2058)
  t183 = extract<23:16>(v2058)
  t184 = extract<15:8>(v2058)
  t185 = extract<63:56>(v2056)
  t186 = extract<55:48>(v2056)
  t187 = extract<47:40>(v2056)
  t188 = extract<39:32>(v2056)
  t189 = extract<31:24>(v2056)
  t190 = extract<23:16>(v2056)
  t191 = extract<15:8>(v2056)
  t192 = extract<63:56>(v2051)
  t193 = extract<55:48>(v2051)
  t194 = extract<47:40>(v2051)
  t195 = extract<39:32>(v2051)
  t196 = extract<31:24>(v2051)
  t197 = extract<23:16>(v2051)
  t198 = extract<15:8>(v2051)
  t199 = extract<63:56>(v2053)
  t200 = extract<55:48>(v2053)
  t201 = extract<47:40>(v2053)
  t202 = extract<39:32>(v2053)
  t203 = extract<31:24>(v2053)
  t204 = extract<23:16>(v2053)
  t205 = extract<15:8>(v2053)
  t206 = extract<63:56>(v2055)
  t207 = extract<55:48>(v2055)
  t208 = extract<47:40>(v2055)
  t209 = extract<39:32>(v2055)
  t210 = extract<31:24>(v2055)
  t211 = extract<23:16>(v2055)
  t212 = extract<15:8>(v2055)
  t213 = extract<63:56>(v2057)
  t214 = extract<55:48>(v2057)
  t215 = extract<47:40>(v2057)
  t216 = extract<39:32>(v2057)
  t217 = extract<31:24>(v2057)
  t218 = extract<23:16>(v2057)
  t219 = extract<15:8>(v2057)
  t220 = extract<63:56>(v2403)
  t221 = extract<55:48>(v2403)
  t222 = extract<47:40>(v2403)
  t223 = extract<39:32>(v2403)
  t224 = extract<31:24>(v2403)
  t225 = extract<23:16>(v2403)
  t226 = extract<15:8>(v2403)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2049)
  t235 = extract<55:48>(v2049)
  t236 = extract<47:40>(v2049)
  t237 = extract<39:32>(v2049)
  t238 = extract<31:24>(v2049)
  t239 = extract<23:16>(v2049)
  t240 = extract<15:8>(v2049)
  t241 = extract<63:56>(v3033)
  t242 = extract<55:48>(v3033)
  t243 = extract<47:40>(v3033)
  t244 = extract<39:32>(v3033)
  t245 = extract<31:24>(v3033)
  t246 = extract<23:16>(v3033)
  t247 = extract<15:8>(v3033)
  t248 = extract<63:56>(v3054)
  t249 = extract<55:48>(v3054)
  t250 = extract<47:40>(v3054)
  t251 = extract<39:32>(v3054)
  t252 = extract<31:24>(v3054)
  t253 = extract<23:16>(v3054)
  t254 = extract<15:8>(v3054)
  t255 = extract<63:56>(v3075)
  t256 = extract<55:48>(v3075)
  t257 = extract<47:40>(v3075)
  t258 = extract<39:32>(v3075)
  t259 = extract<31:24>(v3075)
  t260 = extract<23:16>(v3075)
  t261 = extract<15:8>(v3075)
  t262 = extract<63:56>(v3409)
  t263 = extract<55:48>(v3409)
  t264 = extract<47:40>(v3409)
  t265 = extract<39:32>(v3409)
  t266 = extract<31:24>(v3409)
  t267 = extract<23:16>(v3409)
  t268 = extract<15:8>(v3409)
  t269 = extract<63:56>(v3435)
  t270 = extract<55:48>(v3435)
  t271 = extract<47:40>(v3435)
  t272 = extract<39:32>(v3435)
  t273 = extract<31:24>(v3435)
  t274 = extract<23:16>(v3435)
  t275 = extract<15:8>(v3435)
  t276 = extract<63:56>(v3448)
  t277 = extract<55:48>(v3448)
  t278 = extract<47:40>(v3448)
  t279 = extract<39:32>(v3448)
  t280 = extract<31:24>(v3448)
  t281 = extract<23:16>(v3448)
  t282 = extract<15:8>(v3448)
  t283 = extract<63:56>(v3487)
  t284 = extract<55:48>(v3487)
  t285 = extract<47:40>(v3487)
  t286 = extract<39:32>(v3487)
  t287 = extract<31:24>(v3487)
  t288 = extract<23:16>(v3487)
  t289 = extract<15:8>(v3487)
  t290 = extract<31:0>(v2055)
  t291 = extract<63:56>(v3503)
  t292 = extract<55:48>(v3503)
  t293 = extract<47:40>(v3503)
  t294 = extract<39:32>(v3503)
  t295 = extract<31:24>(v3503)
  t296 = extract<23:16>(v3503)
  t297 = extract<15:8>(v3503)
  t298 = extract<63:56>(v3516)
  t299 = extract<55:48>(v3516)
  t300 = extract<47:40>(v3516)
  t301 = extract<39:32>(v3516)
  t302 = extract<31:24>(v3516)
  t303 = extract<23:16>(v3516)
  t304 = extract<15:8>(v3516)
  t305 = extract<7:0>(v2055)
  t306 = extract<63:56>(v3529)
  t307 = extract<55:48>(v3529)
  t308 = extract<47:40>(v3529)
  t309 = extract<39:32>(v3529)
  t310 = extract<31:24>(v3529)
  t311 = extract<23:16>(v3529)
  t312 = extract<15:8>(v3529)
  t313 = extract<63:56>(v3855)
  t314 = extract<55:48>(v3855)
  t315 = extract<47:40>(v3855)
  t316 = extract<39:32>(v3855)
  t317 = extract<31:24>(v3855)
  t318 = extract<23:16>(v3855)
  t319 = extract<15:8>(v3855)
  t320 = (extract<31:0>(v4407) & 0x108365f6)
  t321 = (v4422 - v4391)
  t322 = (extract<31:0>(v4444) | v4414)
  t323 = (v4391 - v4384)
  t324 = (extract<31:0>(v4400) + zext<?>(v4456))
  t325 = (v4462 - v4446)
  t326 = (v4471 + 0x1841b2fb)
  t327 = extract<63:56>(v4496)
  t328 = extract<55:48>(v4496)
  t329 = extract<47:40>(v4496)
  t330 = extract<39:32>(v4496)
  t331 = extract<31:24>(v4496)
  t332 = extract<23:16>(v4496)
  t333 = extract<15:8>(v4496)
  t334 = extract<31:0>(v7098)
  t335 = extract<31:0>(v7187)
  t336 = (v7292 - v7299)
  t337 = ((v7307 == 1) ? 0x1 : 0x0)
  t338 = extract<31:0>(v7332)
  t339 = (v7371 - v7378)
  t340 = extract<31:0>(v7429)
  t341 = extract<31:0>(v7309)
  t342 = (v7485 - v7492)
  t343 = ((v7507 == 1) ? 0x1 : 0x0)
  t344 = extract<31:0>(v7509)
  t345 = extract<31:0>(v7535)
  t346 = extract<31:0>(v7618)
  t347 = extract<31:0>(v7703)
  t348 = extract<31:0>(v7775)
  t349 = extract<31:0>(v7928)
  t350 = (v7974 - v7981)
  t351 = extract<31:0>(v8015)
  t352 = extract<63:56>(v8054)
  t353 = extract<55:48>(v8054)
  t354 = extract<47:40>(v8054)
  t355 = extract<39:32>(v8054)
  t356 = extract<31:24>(v8054)
  t357 = extract<23:16>(v8054)
  t358 = extract<15:8>(v8054)
  t359 = extract<63:56>(v8227)
  t360 = extract<55:48>(v8227)
  t361 = extract<47:40>(v8227)
  t362 = extract<39:32>(v8227)
  t363 = extract<31:24>(v8227)
  t364 = extract<23:16>(v8227)
  t365 = extract<15:8>(v8227)
  t366 = extract<63:56>(v8311)
  t367 = extract<55:48>(v8311)
  t368 = extract<47:40>(v8311)
  t369 = extract<39:32>(v8311)
  t370 = extract<31:24>(v8311)
  t371 = extract<23:16>(v8311)
  t372 = extract<15:8>(v8311)
  t373 = extract<63:56>(v8891)
  t374 = extract<55:48>(v8891)
  t375 = extract<47:40>(v8891)
  t376 = extract<39:32>(v8891)
  t377 = extract<31:24>(v8891)
  t378 = extract<23:16>(v8891)
  t379 = extract<15:8>(v8891)
  t380 = extract<63:56>(v9305)
  t381 = extract<55:48>(v9305)
  t382 = extract<47:40>(v9305)
  t383 = extract<39:32>(v9305)
  t384 = extract<31:24>(v9305)
  t385 = extract<23:16>(v9305)
  t386 = extract<15:8>(v9305)
  t387 = extract<63:56>(v9340)
  t388 = extract<55:48>(v9340)
  t389 = extract<47:40>(v9340)
  t390 = extract<39:32>(v9340)
  t391 = extract<31:24>(v9340)
  t392 = extract<23:16>(v9340)
  t393 = extract<15:8>(v9340)
  t394 = extract<63:56>(v9926)
  t395 = extract<55:48>(v9926)
  t396 = extract<47:40>(v9926)
  t397 = extract<39:32>(v9926)
  t398 = extract<31:24>(v9926)
  t399 = extract<23:16>(v9926)
  t400 = extract<15:8>(v9926)
  t401 = extract<63:56>(v9961)
  t402 = extract<55:48>(v9961)
  t403 = extract<47:40>(v9961)
  t404 = extract<39:32>(v9961)
  t405 = extract<31:24>(v9961)
  t406 = extract<23:16>(v9961)
  t407 = extract<15:8>(v9961)
  t408 = extract<63:56>(v9996)
  t409 = extract<55:48>(v9996)
  t410 = extract<47:40>(v9996)
  t411 = extract<39:32>(v9996)
  t412 = extract<31:24>(v9996)
  t413 = extract<23:16>(v9996)
  t414 = extract<15:8>(v9996)
  t415 = extract<63:56>(v10031)
  t416 = extract<55:48>(v10031)
  t417 = extract<47:40>(v10031)
  t418 = extract<39:32>(v10031)
  t419 = extract<31:24>(v10031)
  t420 = extract<23:16>(v10031)
  t421 = extract<15:8>(v10031)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142775455: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414d608d: mov rbp, rsp
    rbp = v2770;

    // 0x1414d6097: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1414d609f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1414d60be: mov rcx, r15
    rcx = v2807;

    // 0x1414d611f: imul rcx, rdx
    rcx = v2827;

    // 0x1414d6179: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1414d617e: add rdx, rcx
    rdx = v3031;

    // 0x1414d6188: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1414d6190: add rdx, rcx
    rdx = v3052;

    // 0x1414d619a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1414d61a2: add rdx, rcx
    rdx = v3073;

    // 0x1414d61e6: mov rsi, r15
    rsi = v2807;

    // 0x1414d61f9: mov rsi, rdx
    rsi = v3171;

    // 0x1414d6214: sub rdi, rsi
    rdi = v3205;

    // 0x1414d6224: sub rdx, rsi
    rdx = v3171;

    // 0x1414d622a: add rcx, rsi
    rcx = v3239;

    // 0x1414d6231: sub rdx, r8
    rdx = v3231;

    // 0x1414d6234: add rcx, r8
    rcx = v3247;

    // 0x1414d623b: add rcx, rdx
    rcx = v3267;

    // 0x1414d623e: mov rdx, r10
    rdx = v2974;

    // 0x1414d624d: mov rdi, r9
    rdi = v2982;

    // 0x1414d626b: sub rdx, r8
    rdx = v3287;

    // 0x1414d627d: sbb rdi, rsi
    rdi = v3302;

    // 0x1414d6288: add rdx, r8
    rdx = v3317;

    // 0x1414d6299: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1414d62a4: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1414d62b9: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1414d62c2: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1414d62ce: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1414d62dd: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1414d62ec: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1414d62fb: mov esi, dword ptr [r12 + 0x100]
    rsi = t1;

    // 0x1414d6303: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1414d6312: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1414d6321: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1414d6385: mov rcx, r15
    rcx = v2807;

    // 0x1414d6398: mov r14, qword ptr [rbp - 0x20]
    r14 = v3146;

    // 0x1414d63a3: add rax, rdx
    rax = v3651;

    // 0x1414d63d0: mov rdx, rcx
    rdx = v3695;

    // 0x1414d63e7: sub rsi, rdx
    rsi = v3718;

    // 0x1414d63f7: sub rcx, rdx
    rcx = v3695;

    // 0x1414d63fd: add rax, rdx
    rax = v3752;

    // 0x1414d6404: sub rcx, rdi
    rcx = v3744;

    // 0x1414d6407: add rax, rdi
    rax = v3760;

    // 0x1414d640a: mov r15, qword ptr [rbp - 0x48]
    r15 = v2852;

    // 0x1414d6412: add rax, rcx
    rax = v3780;

    // 0x1414d6430: sub rcx, r10
    rcx = t2;

    // 0x1414d643d: add rdx, rcx
    rdx = t3;

    // 0x1414d6444: add rdx, r10
    rdx = v3529;

    // 0x1414d6486: mov r10, rsi
    r10 = v3887;

    // 0x1414d6489: mov r8, rsi
    r8 = v3887;

    // 0x1414d64a8: mov rdi, rax
    rdi = v3975;

    // 0x1414d64b2: mov rdi, r8
    rdi = v3922;

    // 0x1414d64b5: mov r12, r8
    r12 = v3922;

    // 0x1414d64bc: mov r8, rdi
    r8 = v3997;

    // 0x1414d6501: add rax, rcx
    rax = v3878;

    // 0x1414d6535: sub rcx, rdx
    rcx = v4150;

    // 0x1414d654f: add rax, rdx
    rax = v4187;

    // 0x1414d6556: add rax, rsi
    rax = v4195;

    // 0x1414d659f: mov rdi, r9
    rdi = v3461;

    // 0x1414d65ac: sub rdi, rcx
    rdi = v4294;

    // 0x1414d65c6: mov r10, qword ptr [rbp - 0x58]
    r10 = v3448;

    // 0x1414d65ca: mov r8, r10
    r8 = v4326;

    // 0x1414d65cd: and r8, rdi
    r8 = t4;

    // 0x1414d65d0: add r8, r8
    r8 = t5;

    // 0x1414d65d3: add rdi, r10
    rdi = t6;

    // 0x1414d65d6: mov r9, rdi
    r9 = v4345;

    // 0x1414d65d9: sub rdi, r8
    rdi = t7;

    // 0x1414d65dc: mov r14, r11
    r14 = v2871;

    // 0x1414d65f4: mov r8, r10
    r8 = v4326;

    // 0x1414d65f7: and r8, r13
    r8 = t8;

    // 0x1414d65fa: and r9, r13
    r9 = t9;

    // 0x1414d65fd: mov r11, r10
    r11 = v4326;

    // 0x1414d6600: shr r11, 0x23
    r11 = t10;

    // 0x1414d6604: shr r10, 0x22
    r10 = t11;

    // 0x1414d6608: and r10d, 0x108365f6
    r10 = t12;

    // 0x1414d660f: and rdi, r13
    rdi = t13;

    // 0x1414d6617: seta bl
    rbx = t14;

    // 0x1414d661a: or ebx, r10d
    rbx = t15;

    // 0x1414d6620: adc r11d, 0
    r11 = t16;

    // 0x1414d6624: sub r11d, ebx
    r11 = t17;

    // 0x1414d6627: add r11d, 0x1841b2fb
    r11 = t18;

    // 0x1414d662e: shl r11, 0x23
    r11 = t19;

    // 0x1414d6632: or r11, rdi
    r11 = t20;

    // 0x1414d6649: mov r8, rdi
    r8 = v4516;

    // 0x1414d6667: lea rdx, [r8 + r11]
    rdx = t21;

    // 0x1414d666b: sub rdx, rcx
    rdx = v4558;

    // 0x1414d666e: sub rdx, rsi
    rdx = v4560;

    // 0x1414d6671: add rcx, rdi
    rcx = v4539;

    // 0x1414d6674: add rcx, rsi
    rcx = v4576;

    // 0x1414d667b: add rcx, rdx
    rcx = v4584;

    // 0x1414d6691: mov rdi, r12
    rdi = v3995;

    // 0x1414d66a8: mov rax, qword ptr [rbp - 0x40]
    rax = v3924;

    // 0x1414d66af: mov rsi, rcx
    rsi = v4651;

    // 0x1414d66c7: mov r12, qword ptr [rbp - 0x90]
    r12 = v3997;

    // 0x1414d66f8: imul r13, rcx
    r13 = v4736;

    // 0x1414d66fc: mov r14, rcx
    r14 = v4744;

    // 0x1414d6718: mov rsi, rcx
    rsi = v4782;

    // 0x1414d6748: mov rcx, rsi
    rcx = v4863;

    // 0x1414d674e: imul rcx, r14
    rcx = v4867;

    // 0x1414d6759: mov r10, r14
    r10 = v4750;

    // 0x1414d675c: mov r8, rdi
    r8 = v4619;

    // 0x1414d679f: mov rcx, rsi
    rcx = v4863;

    // 0x1414d67a5: imul rcx, r10
    rcx = v4993;

    // 0x1414d67a9: mov rdi, r10
    rdi = v4890;

    // 0x1414d67d3: mov r10, rax
    r10 = v4649;

    // 0x1414d67d6: mov rsi, rcx
    rsi = v5059;

    // 0x1414d680f: imul rax, rdi
    rax = v5135;

    // 0x1414d681a: mov rsi, r8
    rsi = v4892;

    // 0x1414d6848: mov r10, r12
    r10 = v4692;

    // 0x1414d6877: mov rax, r9
    rax = v5269;

    // 0x1414d687d: mov r13, qword ptr [rbp - 0x38]
    r13 = v4890;

    // 0x1414d6881: imul rax, r13
    rax = v5273;

    // 0x1414d68a1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3924;

    // 0x1414d68bb: mov r15, r10
    r15 = v5230;

    // 0x1414d68cf: mov r12, r9
    r12 = v5269;

    // 0x1414d68d5: imul r12, r13
    r12 = v5408;

    // 0x1414d68ef: mov r10, rdi
    r10 = v5328;

    // 0x1414d68f5: mov rsi, rax
    rsi = v5452;

    // 0x1414d6923: mov rdi, r9
    rdi = v5269;

    // 0x1414d6929: imul rdi, r13
    rdi = v5526;

    // 0x1414d6933: mov r13, qword ptr [rbp - 0x110]
    r13 = v5158;

    // 0x1414d6951: mov r9, rsi
    r9 = v5570;

    // 0x1414d698c: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5644;

    // 0x1414d69a5: mov rsi, r10
    rsi = v5450;

    // 0x1414d69b9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4875;

    // 0x1414d69c0: mov r9, qword ptr [rbp - 0x78]
    r9 = v4845;

    // 0x1414d69cf: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5001;

    // 0x1414d69e1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5143;

    // 0x1414d69f3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5283;

    // 0x1414d6a3d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3487;

    // 0x1414d6a44: sub r13, rcx
    r13 = t22;

    // 0x1414d6a47: add r13, rax
    r13 = t23;

    // 0x1414d6a4a: mov r12, qword ptr [rbp - 0x20]
    r12 = v3146;

    // 0x1414d6a59: sub rax, rcx
    rax = t24;

    // 0x1414d6a5c: sub rax, r13
    rax = v5873;

    // 0x1414d6a5f: add r13, rcx
    r13 = v5847;

    // 0x1414d6a62: mov r8, qword ptr [rbp - 0x100]
    r8 = v2871;

    // 0x1414d6a7b: mov r15, qword ptr [rbp - 0x68]
    r15 = v2794;

    // 0x1414d6a82: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2807;

    // 0x1414d6a9a: add r9, rax
    r9 = v5909;

    // 0x1414d6ace: sub rax, rcx
    rax = v5988;

    // 0x1414d6ade: mov rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x1414d6ae8: add r9, rcx
    r9 = v6016;

    // 0x1414d6aeb: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2852;

    // 0x1414d6af3: add r9, rdx
    r9 = v6024;

    // 0x1414d6afd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3187;

    // 0x1414d6b04: sub rcx, rdi
    rcx = v6059;

    // 0x1414d6b18: mov r13, r8
    r13 = v5897;

    // 0x1414d6b2f: sub rcx, rdi
    rcx = v6100;

    // 0x1414d6b32: sub rcx, rax
    rcx = v6108;

    // 0x1414d6b42: add rax, rdi
    rax = v5903;

    // 0x1414d6b49: add rdx, rax
    rdx = v6134;

    // 0x1414d6b5d: mov rsi, rdi
    rsi = v5903;

    // 0x1414d6b60: mov rbx, rdi
    rbx = v5903;

    // 0x1414d6b63: xor rsi, r8
    rsi = v6165;

    // 0x1414d6b6a: mov rdx, rsi
    rdx = v6178;

    // 0x1414d6b78: mov rdi, rsi
    rdi = v6178;

    // 0x1414d6b92: mov r9, rbx
    r9 = v6169;

    // 0x1414d6b95: xor r9, rsi
    r9 = v6235;

    // 0x1414d6b9c: mov rdx, r9
    rdx = v6246;

    // 0x1414d6ba3: mov r14, r9
    r14 = v6246;

    // 0x1414d6bad: shr r14, cl
    r14 = v6263;

    // 0x1414d6bbe: mov r11, rbx
    r11 = v6169;

    // 0x1414d6bc1: xor r11, r10
    r11 = v6283;

    // 0x1414d6bc8: mov rdx, r11
    rdx = v6294;

    // 0x1414d6bcf: mov r8, r11
    r8 = v6294;

    // 0x1414d6bf7: mov r11, rbx
    r11 = v6169;

    // 0x1414d6c01: mov r9, rbx
    r9 = v6169;

    // 0x1414d6c04: xor r9, rsi
    r9 = v6356;

    // 0x1414d6c0b: mov rdx, r9
    rdx = v6380;

    // 0x1414d6c12: mov r10, r9
    r10 = v6380;

    // 0x1414d6c6c: mov r9, r11
    r9 = v6358;

    // 0x1414d6c6f: xor r9, r8
    r9 = v6493;

    // 0x1414d6c76: mov rdx, r9
    rdx = v6504;

    // 0x1414d6c7d: mov r10, r9
    r10 = v6504;

    // 0x1414d6cab: mov rbx, rax
    rbx = v6569;

    // 0x1414d6cbc: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3422;

    // 0x1414d6cc3: mov r8, r11
    r8 = v6591;

    // 0x1414d6ccd: mov rdx, r8
    rdx = v6602;

    // 0x1414d6cdb: mov r9, r8
    r9 = v6602;

    // 0x1414d6cf9: mov r10, r11
    r10 = v6591;

    // 0x1414d6cfc: mov r14, r11
    r14 = v6591;

    // 0x1414d6d06: mov rdx, r10
    rdx = v6676;

    // 0x1414d6d0d: mov r8, r10
    r8 = v6676;

    // 0x1414d6d35: sub rdi, rsi
    rdi = v6733;

    // 0x1414d6d6b: mov rdx, r11
    rdx = v6789;

    // 0x1414d6d72: mov rbx, r11
    rbx = v6789;

    // 0x1414d6dad: mov r10, r14
    r10 = v6667;

    // 0x1414d6db7: mov rdx, r10
    rdx = v6873;

    // 0x1414d6dbe: mov r11, r10
    r11 = v6873;

    // 0x1414d6dea: mov r11, rdx
    r11 = v6948;

    // 0x1414d6dfe: mov r10, r14
    r10 = v6667;

    // 0x1414d6e08: mov rdx, r10
    rdx = v6967;

    // 0x1414d6e0f: mov r14, r10
    r14 = v6967;

    // 0x1414d6e22: mov rbx, r11
    rbx = v7002;

    // 0x1414d6e3d: add rdi, rsi
    rdi = v6720;

    // 0x1414d6e40: mov rax, r14
    rax = v7033;

    // 0x1414d6e43: sub rax, rdi
    rax = v7059;

    // 0x1414d6e5d: mov r11, qword ptr [rbp - 0x108]
    r11 = v3529;

    // 0x1414d6e64: mov r10, r11
    r10 = v7081;

    // 0x1414d6e67: xor r10, rsi
    r10 = t25;

    // 0x1414d6e6a: imul r10, rsi
    r10 = t26;

    // 0x1414d6e6e: mov rdx, r10
    rdx = v7092;

    // 0x1414d6e71: shr rdx, 0x3c
    rdx = t27;

    // 0x1414d6e7c: mov r8, r10
    r8 = v7092;

    // 0x1414d6e81: shr r8, cl
    r8 = t28;

    // 0x1414d6e84: mov ecx, edx
    rcx = t29;

    // 0x1414d6e86: shr r8, cl
    r8 = t30;

    // 0x1414d6e8d: add r9, rdi
    r9 = v7051;

    // 0x1414d6e90: mov rbx, r9
    rbx = v7147;

    // 0x1414d6e93: xor r8, r10
    r8 = t31;

    // 0x1414d6e96: imul r8, rsi
    r8 = t32;

    // 0x1414d6ea4: mov r10, r11
    r10 = v7081;

    // 0x1414d6ea7: mov r9, r11
    r9 = v7081;

    // 0x1414d6eaa: xor r10, rdi
    r10 = t33;

    // 0x1414d6ead: imul r10, rdi
    r10 = t34;

    // 0x1414d6eb1: mov rdx, r10
    rdx = v7181;

    // 0x1414d6eb4: shr rdx, 0x3c
    rdx = t35;

    // 0x1414d6eb8: mov rsi, r10
    rsi = v7181;

    // 0x1414d6ebd: shr rsi, cl
    rsi = t36;

    // 0x1414d6ec0: mov ecx, edx
    rcx = t37;

    // 0x1414d6ec2: shr rsi, cl
    rsi = t38;

    // 0x1414d6ec5: xor rsi, r10
    rsi = t39;

    // 0x1414d6ec8: imul rsi, rdi
    rsi = t40;

    // 0x1414d6ed8: mov r11, r13
    r11 = v6089;

    // 0x1414d6ee8: sub rdx, rbx
    rdx = v7250;

    // 0x1414d6eeb: mov r12, rbx
    r12 = v7155;

    // 0x1414d6efd: mov r13, rdx
    r13 = v7286;

    // 0x1414d6f00: xor r8, rsi
    r8 = t41;

    // 0x1414d6f10: sete r15b
    r15 = t42;

    // 0x1414d6f22: mov r8, r9
    r8 = v7172;

    // 0x1414d6f25: xor r8, rdi
    r8 = t43;

    // 0x1414d6f28: imul r8, rdi
    r8 = t44;

    // 0x1414d6f2c: mov rdx, r8
    rdx = v7326;

    // 0x1414d6f2f: shr rdx, 0x3c
    rdx = t45;

    // 0x1414d6f33: mov r10, r8
    r10 = v7326;

    // 0x1414d6f38: shr r10, cl
    r10 = t46;

    // 0x1414d6f3b: mov ecx, edx
    rcx = t47;

    // 0x1414d6f3d: shr r10, cl
    r10 = t48;

    // 0x1414d6f40: xor r10, r8
    r10 = t49;

    // 0x1414d6f43: imul r10, rdi
    r10 = t50;

    // 0x1414d6f47: xor r10, rsi
    r10 = t51;

    // 0x1414d6f59: sete dl
    rdx = t52;

    // 0x1414d6f5c: mov rbx, rdx
    rbx = v7395;

    // 0x1414d6f6d: mov r8, r9
    r8 = v7172;

    // 0x1414d6f70: mov r14, r9
    r14 = v7172;

    // 0x1414d6f73: xor r8, rdi
    r8 = t53;

    // 0x1414d6f76: imul r8, rdi
    r8 = t54;

    // 0x1414d6f7a: mov rdx, r8
    rdx = v7423;

    // 0x1414d6f7d: shr rdx, 0x3c
    rdx = t55;

    // 0x1414d6f81: mov r10, r8
    r10 = v7423;

    // 0x1414d6f86: shr r10, cl
    r10 = t56;

    // 0x1414d6f89: mov ecx, edx
    rcx = t57;

    // 0x1414d6f8b: shr r10, cl
    r10 = t58;

    // 0x1414d6f8e: xor r10, r8
    r10 = t59;

    // 0x1414d6f91: imul r10, rdi
    r10 = t60;

    // 0x1414d6f95: mov r9d, r15d
    r9 = t61;

    // 0x1414d6f98: and r9b, bl
    r9 = t62;

    // 0x1414d6f9b: and r9b, r11b
    r9 = t63;

    // 0x1414d6f9e: xor r10, rsi
    r10 = t64;

    // 0x1414d6fb0: sete dl
    rdx = t65;

    // 0x1414d6fc0: mov r10, r14
    r10 = v7414;

    // 0x1414d6fc3: xor r10, r8
    r10 = t66;

    // 0x1414d6fc6: imul r10, r8
    r10 = t67;

    // 0x1414d6fca: mov rdx, r10
    rdx = v7529;

    // 0x1414d6fcd: shr rdx, 0x3c
    rdx = t68;

    // 0x1414d6fd1: mov rdi, r10
    rdi = v7529;

    // 0x1414d6fd6: shr rdi, cl
    rdi = t69;

    // 0x1414d6fd9: mov ecx, edx
    rcx = t70;

    // 0x1414d6fdb: shr rdi, cl
    rdi = t71;

    // 0x1414d6fde: xor rdi, r10
    rdi = t72;

    // 0x1414d6fe1: imul rdi, r8
    rdi = t73;

    // 0x1414d6fe5: xor rdi, rsi
    rdi = t74;

    // 0x1414d6fe8: sub rdi, r12
    rdi = v7574;

    // 0x1414d6feb: sub rdi, r13
    rdi = v7581;

    // 0x1414d6fee: mov r12, r13
    r12 = v7290;

    // 0x1414d6ffb: mov r13, qword ptr [rbp - 0x58]
    r13 = v3448;

    // 0x1414d6fff: mov r11, r13
    r11 = v7601;

    // 0x1414d7002: xor r11, r8
    r11 = t75;

    // 0x1414d7005: imul r11, r8
    r11 = t76;

    // 0x1414d7009: mov rdx, r11
    rdx = v7612;

    // 0x1414d700c: shr rdx, 0x3c
    rdx = t77;

    // 0x1414d7010: mov r15, qword ptr [rbp - 0x68]
    r15 = v2794;

    // 0x1414d701d: mov r10, r11
    r10 = v7612;

    // 0x1414d7022: shr r10, cl
    r10 = t78;

    // 0x1414d7025: mov ecx, edx
    rcx = t79;

    // 0x1414d7027: shr r10, cl
    r10 = t80;

    // 0x1414d7034: add rsi, rdi
    rsi = t81;

    // 0x1414d7037: xor r10, r11
    r10 = t82;

    // 0x1414d703a: imul r10, r8
    r10 = t83;

    // 0x1414d7048: mov r11, r13
    r11 = v7601;

    // 0x1414d704b: xor r11, r8
    r11 = t84;

    // 0x1414d704e: imul r11, r8
    r11 = t85;

    // 0x1414d7052: mov rdx, r11
    rdx = v7697;

    // 0x1414d7055: shr rdx, 0x3c
    rdx = t86;

    // 0x1414d7059: mov rdi, r11
    rdi = v7697;

    // 0x1414d705e: shr rdi, cl
    rdi = t87;

    // 0x1414d7061: mov ecx, edx
    rcx = t88;

    // 0x1414d7063: shr rdi, cl
    rdi = t89;

    // 0x1414d7066: xor rdi, r11
    rdi = t90;

    // 0x1414d7069: imul rdi, r8
    rdi = t91;

    // 0x1414d706d: xor r10, rdi
    r10 = t92;

    // 0x1414d707a: xor r8, r10
    r8 = t93;

    // 0x1414d7087: mov r11, r13
    r11 = v7601;

    // 0x1414d708a: xor r11, r10
    r11 = t94;

    // 0x1414d708d: imul r11, r10
    r11 = t95;

    // 0x1414d7091: mov rdx, r11
    rdx = v7769;

    // 0x1414d7094: shr rdx, 0x3c
    rdx = t96;

    // 0x1414d7098: mov r14, r11
    r14 = v7769;

    // 0x1414d709d: shr r14, cl
    r14 = t97;

    // 0x1414d70a0: mov ecx, edx
    rcx = t98;

    // 0x1414d70a2: shr r14, cl
    r14 = t99;

    // 0x1414d70a5: xor r14, r11
    r14 = t100;

    // 0x1414d70a8: imul r14, r10
    r14 = t101;

    // 0x1414d70ac: xor r14, rdi
    r14 = t102;

    // 0x1414d70b9: xor rcx, r14
    rcx = t103;

    // 0x1414d70ce: mov rax, qword ptr [rbp - 0x48]
    rax = v2852;

    // 0x1414d70d8: add r10, qword ptr [rbp - 0x10]
    r10 = v7155;

    // 0x1414d70e6: sub r11, r10
    r11 = v7875;

    // 0x1414d70f4: or rcx, r8
    rcx = t104;

    // 0x1414d70f7: sete r9b
    r9 = t105;

    // 0x1414d7105: mov r14, r13
    r14 = v7601;

    // 0x1414d7108: xor r14, r8
    r14 = t106;

    // 0x1414d710b: imul r14, r8
    r14 = t107;

    // 0x1414d710f: mov rdx, r14
    rdx = v7922;

    // 0x1414d7112: shr rdx, 0x3c
    rdx = t108;

    // 0x1414d7116: mov r15, r14
    r15 = v7922;

    // 0x1414d711b: shr r15, cl
    r15 = t109;

    // 0x1414d711e: mov ecx, edx
    rcx = t110;

    // 0x1414d7120: shr r15, cl
    r15 = t111;

    // 0x1414d7123: xor r15, r14
    r15 = t112;

    // 0x1414d7126: imul r15, r8
    r15 = t113;

    // 0x1414d712a: and r9b, al
    r9 = t63;

    // 0x1414d712d: xor r15, rdi
    r15 = t114;

    // 0x1414d7140: sete r8b
    r8 = t115;

    // 0x1414d714e: xor r13, rax
    r13 = t116;

    // 0x1414d7151: imul r13, rax
    r13 = t117;

    // 0x1414d7155: mov rdx, r13
    rdx = v8009;

    // 0x1414d7158: shr rdx, 0x3c
    rdx = t118;

    // 0x1414d715c: mov r15, r13
    r15 = v8009;

    // 0x1414d7161: shr r15, cl
    r15 = t119;

    // 0x1414d7164: mov ecx, edx
    rcx = t120;

    // 0x1414d7166: shr r15, cl
    r15 = t121;

    // 0x1414d7169: xor r15, r13
    r15 = t122;

    // 0x1414d716c: imul r15, rax
    r15 = t123;

    // 0x1414d7170: xor r15, rdi
    r15 = t124;

    // 0x1414d717a: mov rax, r15
    rax = v8054;

    // 0x1414d717d: sub rax, qword ptr [rbp - 0x10]
    rax = v8072;

    // 0x1414d7181: sub rax, r12
    rax = v8074;

    // 0x1414d7184: sub rax, rsi
    rax = v8082;

    // 0x1414d7187: sub rax, r11
    rax = v8090;

    // 0x1414d7194: add rcx, rax
    rcx = t125;

    // 0x1414d71a2: add r10, qword ptr [rbp - 0x118]
    r10 = v3396;

    // 0x1414d71a9: add r10, r11
    r10 = v8136;

    // 0x1414d71bd: add rax, rcx
    rax = v8154;

    // 0x1414d71ce: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3409;

    // 0x1414d71d2: imul r15, rcx
    r15 = t126;

    // 0x1414d71d6: mov rax, qword ptr [rbp - 0x60]
    rax = v3435;

    // 0x1414d71da: sub r15, rax
    r15 = t127;

    // 0x1414d71e2: mov r14, qword ptr [rbp - 0x18]
    r14 = v6743;

    // 0x1414d71e6: or r14, qword ptr [rbp - 0xa8]
    r14 = v7002;

    // 0x1414d71f1: lea rsi, [rax + r15]
    rsi = v8193;

    // 0x1414d71fc: mov rax, rcx
    rax = v8187;

    // 0x1414d71ff: sub rax, rsi
    rax = t128;

    // 0x1414d7206: mov rdx, rax
    rdx = v8242;

    // 0x1414d721b: sub rax, rsi
    rax = t129;

    // 0x1414d721e: sub rax, r14
    rax = v8262;

    // 0x1414d722b: add rcx, rax
    rcx = t130;

    // 0x1414d723a: sub rdx, r14
    rdx = v8254;

    // 0x1414d723d: sub rdx, rcx
    rdx = v8303;

    // 0x1414d7249: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3474;

    // 0x1414d7250: mov r10, rdx
    r10 = v8332;

    // 0x1414d7256: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3503;

    // 0x1414d725d: mov rbx, r12
    rbx = v8343;

    // 0x1414d7260: and rbx, rax
    rbx = t131;

    // 0x1414d726a: shr r12, 0x18
    r12 = t132;

    // 0x1414d726e: and r12, rax
    r12 = t133;

    // 0x1414d7271: mov r9, rbx
    r9 = v8347;

    // 0x1414d7278: mov r13, rbx
    r13 = v8347;

    // 0x1414d727f: mov rsi, r13
    rsi = v8390;

    // 0x1414d7286: add rsi, r9
    rsi = v8384;

    // 0x1414d7289: mov rcx, r12
    rcx = v8375;

    // 0x1414d7290: mov rdi, rcx
    rdi = v8413;

    // 0x1414d7297: add rdi, rsi
    rdi = v8403;

    // 0x1414d72bb: mov r11, rdi
    r11 = v8426;

    // 0x1414d72c1: mov rax, rdi
    rax = v8426;

    // 0x1414d72c4: add rdi, r8
    rdi = v8461;

    // 0x1414d72c7: add r11, r11
    r11 = v8465;

    // 0x1414d72ca: mov r8, rdi
    r8 = v8474;

    // 0x1414d72cd: sub rdi, r11
    rdi = v8474;

    // 0x1414d72ea: mov r11, qword ptr [rbp - 0x30]
    r11 = v8311;

    // 0x1414d72f7: mov r11, qword ptr [rbp - 0x10]
    r11 = v8118;

    // 0x1414d72fb: or r11, qword ptr [rbp - 0x40]
    r11 = v7885;

    // 0x1414d7314: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3474;

    // 0x1414d7322: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3503;

    // 0x1414d7329: shr rbx, 0x30
    rbx = t134;

    // 0x1414d7344: mov r10, qword ptr [rbp - 0x120]
    r10 = v8443;

    // 0x1414d734b: mov r13, r10
    r13 = v8664;

    // 0x1414d7369: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6038;

    // 0x1414d7370: mov r9, qword ptr [rbp - 0x148]
    r9 = v6146;

    // 0x1414d73af: mov rax, r13
    rax = v8808;

    // 0x1414d73b2: sub rax, qword ptr [rbp - 0x138]
    rax = t135;

    // 0x1414d73b9: sub rax, r14
    rax = v8817;

    // 0x1414d73bc: add r14, qword ptr [rbp - 0x60]
    r14 = v3435;

    // 0x1414d73c0: add r14, r15
    r14 = v8833;

    // 0x1414d73c3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8536;

    // 0x1414d73c7: sub rax, rdx
    rax = v8825;

    // 0x1414d73ca: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8288;

    // 0x1414d73d1: sub rax, rcx
    rax = v8851;

    // 0x1414d73d4: add r14, rcx
    r14 = v8841;

    // 0x1414d73d7: add r14, rdx
    r14 = v8869;

    // 0x1414d73da: mov r9, qword ptr [rbp - 0xf8]
    r9 = v8553;

    // 0x1414d73e5: add r14, rax
    r14 = v8877;

    // 0x1414d73e8: mov r12, qword ptr [rbp - 0x168]
    r12 = v2673;

    // 0x1414d73ef: mov rax, qword ptr [rbp - 0x80]
    rax = v8166;

    // 0x1414d7406: mov rax, qword ptr [rbp - 0x1c8]
    rax = v2992;

    // 0x1414d7410: mov r8, rcx
    r8 = v8929;

    // 0x1414d741a: mov rcx, rax
    rcx = v8927;

    // 0x1414d7424: mov r15, qword ptr [rbp - 0x18]
    r15 = v8209;

    // 0x1414d7428: or r15, qword ptr [rbp - 0x28]
    r15 = v6569;

    // 0x1414d742c: mov rax, r15
    rax = v8973;

    // 0x1414d742f: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v3033;

    // 0x1414d743a: sub rcx, rax
    rcx = v8952;

    // 0x1414d744a: mov r11, qword ptr [rbp - 0x20]
    r11 = v7273;

    // 0x1414d7452: sub rsi, rax
    rsi = v8982;

    // 0x1414d7455: sub rsi, rdx
    rsi = v9012;

    // 0x1414d7458: mov r14, qword ptr [rbp - 0x50]
    r14 = v7832;

    // 0x1414d746e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2792;

    // 0x1414d747b: sub rcx, rdx
    rcx = v9053;

    // 0x1414d747e: sub rcx, rsi
    rcx = v9061;

    // 0x1414d748e: add rax, r8
    rax = v8937;

    // 0x1414d7491: add rax, rdx
    rax = v9008;

    // 0x1414d7494: add rax, rsi
    rax = v9030;

    // 0x1414d749b: add rax, rdi
    rax = v9111;

    // 0x1414d74c6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3422;

    // 0x1414d74cd: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5782;

    // 0x1414d74d7: mov rax, r14
    rax = v9028;

    // 0x1414d74da: or rax, r11
    rax = v9006;

    // 0x1414d74dd: mov r11, rax
    r11 = v9191;

    // 0x1414d74e0: mov r14, rax
    r14 = v9191;

    // 0x1414d74e3: or r11, r9
    r11 = v8885;

    // 0x1414d74e9: or r11, rax
    r11 = v9209;

    // 0x1414d74ec: imul rcx, r11
    rcx = v9181;

    // 0x1414d74f8: or r14, rax
    r14 = v9209;

    // 0x1414d7502: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3435;

    // 0x1414d7506: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5816;

    // 0x1414d750d: sub rcx, rdx
    rcx = t136;

    // 0x1414d7510: imul rcx, r14
    rcx = v9263;

    // 0x1414d7514: mov rax, qword ptr [rbp - 0xc8]
    rax = v3487;

    // 0x1414d751b: sub rax, rdx
    rax = t137;

    // 0x1414d751e: add rdx, rcx
    rdx = t138;

    // 0x1414d7521: sub rax, rcx
    rax = t139;

    // 0x1414d7528: add rax, rdx
    rax = v9285;

    // 0x1414d7530: mov rax, qword ptr [rbp - 0x58]
    rax = v3448;

    // 0x1414d7534: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5769;

    // 0x1414d753b: sub rax, rcx
    rax = t140;

    // 0x1414d753e: imul rax, r11
    rax = v9328;

    // 0x1414d7542: add rax, rcx
    rax = t141;

    // 0x1414d755b: imul rax, r11
    rax = v9361;

    // 0x1414d7574: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v3317;

    // 0x1414d7587: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v3338;

    // 0x1414d758e: sbb rdi, rcx
    rdi = v9415;

    // 0x1414d7599: mov eax, dword ptr [rbp - 0x6c]
    rax = t142;

    // 0x1414d759c: and al, byte ptr [rbp - 1]
    rax = t143;

    // 0x1414d759f: mov r14, qword ptr [rbp - 0x100]
    r14 = v2871;

    // 0x1414d75a6: and al, r14b
    rax = t144;

    // 0x1414d75ac: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7395;

    // 0x1414d75e1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x1414d75ed: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2852;

    // 0x1414d75f3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8118;

    // 0x1414d7605: mul r9
    rax = v9394;

    // 0x1414d7608: add rdx, rdi
    rdx = v9592;

    // 0x1414d7623: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7273;

    // 0x1414d7627: mov rax, rdi
    rax = v9647;

    // 0x1414d762a: or rax, qword ptr [rbp - 0x40]
    rax = v7885;

    // 0x1414d762e: or rax, rcx
    rax = v9558;

    // 0x1414d7631: or rax, qword ptr [rbp - 0x18]
    rax = v8209;

    // 0x1414d7635: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7832;

    // 0x1414d7639: or rax, rsi
    rax = v9672;

    // 0x1414d763c: or rax, qword ptr [rbp - 0x28]
    rax = v6569;

    // 0x1414d7648: mov r14, qword ptr [rbp - 0xb0]
    r14 = v8929;

    // 0x1414d764f: add rax, r14
    rax = v9692;

    // 0x1414d7673: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3474;

    // 0x1414d767a: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4516;

    // 0x1414d7681: add r9, rcx
    r9 = v9729;

    // 0x1414d7684: mov rax, r15
    rax = v8973;

    // 0x1414d768b: sub rdx, rax
    rdx = v9719;

    // 0x1414d769e: sub r9, rax
    r9 = v9731;

    // 0x1414d76a1: sub r13, rax
    r13 = v9763;

    // 0x1414d76a4: add rax, qword ptr [rbp - 0x1b0]
    rax = v4539;

    // 0x1414d76af: sub r9, r8
    r9 = v9771;

    // 0x1414d76b2: sub r13, r8
    r13 = v9779;

    // 0x1414d76b5: add rax, r8
    rax = v9787;

    // 0x1414d76b8: mov rdx, r9
    rdx = v9799;

    // 0x1414d76bf: mov r9, rsi
    r9 = v9672;

    // 0x1414d76c2: sub r13, rdx
    r13 = v9807;

    // 0x1414d76c5: add rax, rdx
    rax = v9815;

    // 0x1414d76c8: mov r8, qword ptr [rbp - 0xf8]
    r8 = v8553;

    // 0x1414d76d3: add rax, r13
    rax = v9839;

    // 0x1414d76de: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3487;

    // 0x1414d76e5: mov rax, qword ptr [rbp - 0x188]
    rax = v5795;

    // 0x1414d76ec: sub rdx, rax
    rdx = t145;

    // 0x1414d76ef: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v9876;

    // 0x1414d76fa: add rax, rdx
    rax = t146;

    // 0x1414d76fd: sub r10, rdx
    r10 = t147;

    // 0x1414d770a: add rdx, r10
    rdx = t148;

    // 0x1414d7711: add rdx, rax
    rdx = v9896;

    // 0x1414d771c: mov rax, qword ptr [rbp - 0xd0]
    rax = v3503;

    // 0x1414d7723: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5739;

    // 0x1414d772a: sub rax, rcx
    rax = t149;

    // 0x1414d772d: imul rax, r11
    rax = v9949;

    // 0x1414d7731: add rax, rcx
    rax = t150;

    // 0x1414d773c: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3516;

    // 0x1414d7743: mov rcx, qword ptr [rbp - 0x198]
    rcx = v5724;

    // 0x1414d774a: sub rax, rcx
    rax = t151;

    // 0x1414d774d: imul rax, r11
    rax = v9984;

    // 0x1414d7751: add rax, rcx
    rax = t152;

    // 0x1414d775c: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3529;

    // 0x1414d7763: mov rax, qword ptr [rbp - 0x1a0]
    rax = v5754;

    // 0x1414d776a: sub rsi, rax
    rsi = t153;

    // 0x1414d776d: imul rsi, r11
    rsi = v10019;

    // 0x1414d7771: add rsi, rax
    rsi = t154;

    // 0x1414d7774: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3544;

    // 0x1414d778c: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3531;

    // 0x1414d77a6: mov rdi, rdx
    rdi = v10071;

    // 0x1414d77a9: mov rax, qword ptr [rbp - 0x230]
    rax = v2890;

    // 0x1414d77b0: or rax, rbx
    rax = v10081;

    // 0x1414d77b3: or rax, qword ptr [rbp - 0x38]
    rax = v10083;

    // 0x1414d77b7: or rax, qword ptr [rbp - 0x48]
    rax = v10090;

    // 0x1414d77bf: mul rcx
    rax = v10063;

    // 0x1414d77c2: add rdx, rdi
    rdx = v10104;

    // 0x1414d77fc: mov rcx, qword ptr [rbp - 0x228]
    rcx = v3075;

    // 0x1414d7807: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8952;

    // 0x1414d780b: sub rdx, r15
    rdx = v10186;

    // 0x1414d7811: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4496;

    // 0x1414d7818: add rdx, qword ptr [rbp - 0x238]
    rdx = v10204;

    // 0x1414d781f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7273;

    // 0x1414d7827: sub rcx, rax
    rcx = v10180;

    // 0x1414d782a: sub rcx, r15
    rcx = v10220;

    // 0x1414d782d: mov rbx, r9
    rbx = v9829;

    // 0x1414d7834: sub rdx, rax
    rdx = v10206;

    // 0x1414d7837: sub rdx, r15
    rdx = v10242;

    // 0x1414d783a: sub rdx, rcx
    rdx = v10250;

    // 0x1414d7841: add r15, r14
    r15 = v9692;

    // 0x1414d7844: add r15, rax
    r15 = v10216;

    // 0x1414d7847: add r15, rcx
    r15 = v10238;

    // 0x1414d784a: add r15, rdx
    r15 = v10266;

    // 0x1414d7855: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3396;

    // 0x1414d785c: mov rax, qword ptr [rbp - 0x178]
    rax = v6169;

    // 0x1414d7866: mov rdx, qword ptr [rbp - 0x180]
    rdx = v6449;

    // 0x1414d7870: mov rcx, rax
    rcx = v10327;

    // 0x1414d7880: mov r8, qword ptr [rbp - 0x18]
    r8 = v8209;

    // 0x1414d7888: add rax, rdx
    rax = v10325;

    // 0x1414d789c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v8054;

    // 0x1414d78a3: sub rdx, rax
    rdx = t155;

    // 0x1414d78a6: sub rdx, rcx
    rdx = v10377;

    // 0x1414d78a9: mov r9, rdx
    r9 = v10385;

    // 0x1414d78b6: add rdx, r9
    rdx = t156;

    // 0x1414d78bc: add rax, rcx
    rax = v10405;

    // 0x1414d78cc: mov r11, qword ptr [rbp - 0x10]
    r11 = v8118;

    // 0x1414d78d4: add rcx, rdx
    rcx = v10423;

    // 0x1414d791b: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3461;

    // 0x1414d7922: mov rdx, rsi
    rdx = v10313;

    // 0x1414d7935: add rcx, rax
    rcx = v10514;

    // 0x1414d794a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6569;

    // 0x1414d796a: add rcx, rdx
    rcx = v10555;

    // 0x1414d7971: sub rdx, rcx
    rdx = v10551;

    // 0x1414d797e: add rsi, rdx
    rsi = v10577;

    // 0x1414d7985: sub rdx, rsi
    rdx = v10569;

    // 0x1414d7992: add rdi, rdx
    rdi = v10599;

    // 0x1414d7999: sub rdx, rdi
    rdx = v10591;

    // 0x1414d79a6: add r8, rdx
    r8 = v10621;

    // 0x1414d79ae: sub rdx, r8
    rdx = v10613;

    // 0x1414d79bb: add r9, rdx
    r9 = v10643;

    // 0x1414d79c2: add rax, r10
    rax = v10500;

    // 0x1414d79c5: add rax, rcx
    rax = v10657;

    // 0x1414d79c8: add rax, rsi
    rax = v10665;

    // 0x1414d79cb: add rax, rdi
    rax = v10673;

    // 0x1414d79ce: add rax, r8
    rax = v10681;

    // 0x1414d79d1: add rax, r9
    rax = v10689;

    // 0x1414d79ec: pop rbp
    rbp = v2057;

    // 0x1404127d4: mov rsp, r12
    rsp = v8899;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8891;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9115;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9222;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9305;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9340;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9694;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9853;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9926;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9961;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9996;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10031;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10294;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404127e4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee77 = t164;
    *(uint8_t*)0x7fff001fee76 = t165;
    *(uint8_t*)0x7fff001fee75 = t166;
    *(uint8_t*)0x7fff001fee74 = t167;
    *(uint8_t*)0x7fff001fee73 = t168;
    *(uint8_t*)0x7fff001fee72 = t169;
    *(uint8_t*)0x7fff001fee71 = t170;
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
    *(uint8_t*)0x7fff001fee97 = t171;
    *(uint8_t*)0x7fff001fee96 = t172;
    *(uint8_t*)0x7fff001fee95 = t173;
    *(uint8_t*)0x7fff001fee94 = t174;
    *(uint8_t*)0x7fff001fee93 = t175;
    *(uint8_t*)0x7fff001fee92 = t176;
    *(uint8_t*)0x7fff001fee91 = t177;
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
    *(uint8_t*)0x7fff001feecf = t178;
    *(uint8_t*)0x7fff001feece = t179;
    *(uint8_t*)0x7fff001feecd = t180;
    *(uint8_t*)0x7fff001feecc = t181;
    *(uint8_t*)0x7fff001feecb = t182;
    *(uint8_t*)0x7fff001feeca = t183;
    *(uint8_t*)0x7fff001feec9 = t184;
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
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t192;
    *(uint8_t*)0x7fff001fef2e = t193;
    *(uint8_t*)0x7fff001fef2d = t194;
    *(uint8_t*)0x7fff001fef2c = t195;
    *(uint8_t*)0x7fff001fef2b = t196;
    *(uint8_t*)0x7fff001fef2a = t197;
    *(uint8_t*)0x7fff001fef29 = t198;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t199;
    *(uint8_t*)0x7fff001fef3e = t200;
    *(uint8_t*)0x7fff001fef3d = t201;
    *(uint8_t*)0x7fff001fef3c = t202;
    *(uint8_t*)0x7fff001fef3b = t203;
    *(uint8_t*)0x7fff001fef3a = t204;
    *(uint8_t*)0x7fff001fef39 = t205;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t206;
    *(uint8_t*)0x7fff001fef46 = t207;
    *(uint8_t*)0x7fff001fef45 = t208;
    *(uint8_t*)0x7fff001fef44 = t209;
    *(uint8_t*)0x7fff001fef43 = t210;
    *(uint8_t*)0x7fff001fef42 = t211;
    *(uint8_t*)0x7fff001fef41 = t212;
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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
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
    *(uint8_t*)0x7fff001fef97 = t220;
    *(uint8_t*)0x7fff001fef96 = t221;
    *(uint8_t*)0x7fff001fef95 = t222;
    *(uint8_t*)0x7fff001fef94 = t223;
    *(uint8_t*)0x7fff001fef93 = t224;
    *(uint8_t*)0x7fff001fef92 = t225;
    *(uint8_t*)0x7fff001fef91 = t226;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t227;
    *(uint8_t*)0x7fff001fef9e = t228;
    *(uint8_t*)0x7fff001fef9d = t229;
    *(uint8_t*)0x7fff001fef9c = t230;
    *(uint8_t*)0x7fff001fef9b = t231;
    *(uint8_t*)0x7fff001fef9a = t232;
    *(uint8_t*)0x7fff001fef99 = t233;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t234;
    *(uint8_t*)0x7fff001fefb6 = t235;
    *(uint8_t*)0x7fff001fefb5 = t236;
    *(uint8_t*)0x7fff001fefb4 = t237;
    *(uint8_t*)0x7fff001fefb3 = t238;
    *(uint8_t*)0x7fff001fefb2 = t239;
    *(uint8_t*)0x7fff001fefb1 = t240;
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

    // 0x1404317ae: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142775466: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142775477: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414d608c: push rbp
    *(uint8_t*)0x7fff001fee37 = t213;
    *(uint8_t*)0x7fff001fee36 = t214;
    *(uint8_t*)0x7fff001fee35 = t215;
    *(uint8_t*)0x7fff001fee34 = t216;
    *(uint8_t*)0x7fff001fee33 = t217;
    *(uint8_t*)0x7fff001fee32 = t218;
    *(uint8_t*)0x7fff001fee31 = t219;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414d60de: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa0c39ef5f8b8eba8;

    // 0x1414d60f2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcebef1dc9b1d307c;

    // 0x1414d6105: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcebef1dc9b1d307b;

    // 0x1414d610c: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v2890;

    // 0x1414d6118: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2852;

    // 0x1414d6136: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x56;
    *(uint8_t*)0x7fff001fec16 = 0xe4;
    *(uint8_t*)0x7fff001fec15 = 0xc4;
    *(uint8_t*)0x7fff001fec14 = 0x41;
    *(uint8_t*)0x7fff001fec13 = 0xf3;
    *(uint8_t*)0x7fff001fec12 = 0x8f;
    *(uint8_t*)0x7fff001fec11 = 0xdd;
    *(uint64_t*)0x7fff001fec10 = v2947;

    // 0x1414d615e: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x67;
    *(uint8_t*)0x7fff001fec6e = 0x45;
    *(uint8_t*)0x7fff001fec6d = 0x25;
    *(uint8_t*)0x7fff001fec6c = 0x36;
    *(uint8_t*)0x7fff001fec6b = 0x38;
    *(uint8_t*)0x7fff001fec6a = 0x7b;
    *(uint8_t*)0x7fff001fec69 = 0xcb;
    *(uint64_t*)0x7fff001fec68 = v2992;

    // 0x1414d6172: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3012;

    // 0x1414d6181: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t241;
    *(uint8_t*)0x7fff001fec66 = t242;
    *(uint8_t*)0x7fff001fec65 = t243;
    *(uint8_t*)0x7fff001fec64 = t244;
    *(uint8_t*)0x7fff001fec63 = t245;
    *(uint8_t*)0x7fff001fec62 = t246;
    *(uint8_t*)0x7fff001fec61 = t247;
    *(uint64_t*)0x7fff001fec60 = v3033;

    // 0x1414d6193: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t248;
    *(uint8_t*)0x7fff001fec3e = t249;
    *(uint8_t*)0x7fff001fec3d = t250;
    *(uint8_t*)0x7fff001fec3c = t251;
    *(uint8_t*)0x7fff001fec3b = t252;
    *(uint8_t*)0x7fff001fec3a = t253;
    *(uint8_t*)0x7fff001fec39 = t254;
    *(uint64_t*)0x7fff001fec38 = v3054;

    // 0x1414d61a5: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = t255;
    *(uint8_t*)0x7fff001fec0e = t256;
    *(uint8_t*)0x7fff001fec0d = t257;
    *(uint8_t*)0x7fff001fec0c = t258;
    *(uint8_t*)0x7fff001fec0b = t259;
    *(uint8_t*)0x7fff001fec0a = t260;
    *(uint8_t*)0x7fff001fec09 = t261;
    *(uint64_t*)0x7fff001fec08 = v3075;

    // 0x1414d61c5: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xfb6aa940bb3bdb63;

    // 0x1414d61cc: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1414d61db: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xfb6aa940bb3bdb64;

    // 0x1414d61e2: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3146;

    // 0x1414d620d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3187;

    // 0x1414d6241: mov qword ptr [rbp - 0x218], r10
    *(uint8_t*)0x7fff001fec1f = 0x97;
    *(uint8_t*)0x7fff001fec1e = 0x79;
    *(uint8_t*)0x7fff001fec1d = 0xec;
    *(uint8_t*)0x7fff001fec1c = 0x69;
    *(uint8_t*)0x7fff001fec1b = 0x51;
    *(uint8_t*)0x7fff001fec1a = 0xe2;
    *(uint8_t*)0x7fff001fec19 = 0x41;
    *(uint64_t*)0x7fff001fec18 = v2974;

    // 0x1414d6250: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = 0xff;
    *(uint8_t*)0x7fff001fec26 = 0xff;
    *(uint8_t*)0x7fff001fec25 = 0xff;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0xff;
    *(uint8_t*)0x7fff001fec22 = 0xff;
    *(uint8_t*)0x7fff001fec21 = 0xff;
    *(uint64_t*)0x7fff001fec20 = v2982;

    // 0x1414d6264: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3317;

    // 0x1414d6276: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3338;

    // 0x1414d6292: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x1414d629d: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xe7;
    *(uint8_t*)0x7fff001fed1e = 0x6e;
    *(uint8_t*)0x7fff001fed1d = 0x92;
    *(uint8_t*)0x7fff001fed1c = 0x66;
    *(uint8_t*)0x7fff001fed1b = 0xdc;
    *(uint8_t*)0x7fff001fed1a = 0x80;
    *(uint8_t*)0x7fff001fed19 = 0xe4;
    *(uint64_t*)0x7fff001fed18 = v3396;

    // 0x1414d62a9: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t262;
    *(uint8_t*)0x7fff001fee06 = t263;
    *(uint8_t*)0x7fff001fee05 = t264;
    *(uint8_t*)0x7fff001fee04 = t265;
    *(uint8_t*)0x7fff001fee03 = t266;
    *(uint8_t*)0x7fff001fee02 = t267;
    *(uint8_t*)0x7fff001fee01 = t268;
    *(uint64_t*)0x7fff001fee00 = v3409;

    // 0x1414d62b2: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3422;

    // 0x1414d62be: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t269;
    *(uint8_t*)0x7fff001fedd6 = t270;
    *(uint8_t*)0x7fff001fedd5 = t271;
    *(uint8_t*)0x7fff001fedd4 = t272;
    *(uint8_t*)0x7fff001fedd3 = t273;
    *(uint8_t*)0x7fff001fedd2 = t274;
    *(uint8_t*)0x7fff001fedd1 = t275;
    *(uint64_t*)0x7fff001fedd0 = v3435;

    // 0x1414d62ca: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t276;
    *(uint8_t*)0x7fff001fedde = t277;
    *(uint8_t*)0x7fff001feddd = t278;
    *(uint8_t*)0x7fff001feddc = t279;
    *(uint8_t*)0x7fff001feddb = t280;
    *(uint8_t*)0x7fff001fedda = t281;
    *(uint8_t*)0x7fff001fedd9 = t282;
    *(uint64_t*)0x7fff001fedd8 = v3448;

    // 0x1414d62d6: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3461;

    // 0x1414d62e5: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3474;

    // 0x1414d62f4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t283;
    *(uint8_t*)0x7fff001fed6e = t284;
    *(uint8_t*)0x7fff001fed6d = t285;
    *(uint8_t*)0x7fff001fed6c = t286;
    *(uint8_t*)0x7fff001fed6b = t287;
    *(uint8_t*)0x7fff001fed6a = t288;
    *(uint8_t*)0x7fff001fed69 = t289;
    *(uint64_t*)0x7fff001fed68 = v3487;

    // 0x1414d62fb: mov esi, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t290;

    // 0x1414d630b: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t291;
    *(uint8_t*)0x7fff001fed66 = t292;
    *(uint8_t*)0x7fff001fed65 = t293;
    *(uint8_t*)0x7fff001fed64 = t294;
    *(uint8_t*)0x7fff001fed63 = t295;
    *(uint8_t*)0x7fff001fed62 = t296;
    *(uint8_t*)0x7fff001fed61 = t297;
    *(uint64_t*)0x7fff001fed60 = v3503;

    // 0x1414d631a: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = t298;
    *(uint8_t*)0x7fff001fec46 = t299;
    *(uint8_t*)0x7fff001fec45 = t300;
    *(uint8_t*)0x7fff001fec44 = t301;
    *(uint8_t*)0x7fff001fec43 = t302;
    *(uint8_t*)0x7fff001fec42 = t303;
    *(uint8_t*)0x7fff001fec41 = t304;
    *(uint64_t*)0x7fff001fec40 = v3516;

    // 0x1414d6331: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3531;

    // 0x1414d6340: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3544;

    // 0x1414d6351: movdqu xmmword ptr [r8 + rax], xmm0
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint8_t*)0x7fff001fed48 = 0xff;
    *(uint8_t*)0x7fff001fed47 = 0x97;
    *(uint8_t*)0x7fff001fed46 = 0x79;
    *(uint8_t*)0x7fff001fed45 = 0xec;
    *(uint8_t*)0x7fff001fed44 = 0x69;
    *(uint8_t*)0x7fff001fed43 = 0x51;
    *(uint8_t*)0x7fff001fed42 = 0xe2;
    *(uint8_t*)0x7fff001fed41 = 0x41;
    *(uint128_t*)0x7fff001fed40 = 0xffffffffffffffff9779ec6951e241bc;

    // 0x1414d636f: movdqu xmmword ptr [rax + rcx], xmm1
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

    // 0x1414d6381: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1414d63b0: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x7fff001ff033 = t210;
    *(uint8_t*)0x7fff001ff032 = t211;
    *(uint8_t*)0x7fff001ff031 = t212;
    *(uint8_t*)0x7fff001ff030 = t305;
    *(uint32_t*)0x7fff001ff030 = v3500;

    // 0x1414d6422: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x96;
    *(uint8_t*)0x7fff001fec4e = 0x3a;
    *(uint8_t*)0x7fff001fec4d = 0x26;
    *(uint8_t*)0x7fff001fec4c = 0x9a;
    *(uint8_t*)0x7fff001fec4b = 0x3;
    *(uint8_t*)0x7fff001fec4a = 0xf6;
    *(uint8_t*)0x7fff001fec49 = 0x81;
    *(uint64_t*)0x7fff001fec48 = v3804;

    // 0x1414d6429: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t306;
    *(uint8_t*)0x7fff001fed2e = t307;
    *(uint8_t*)0x7fff001fed2d = t308;
    *(uint8_t*)0x7fff001fed2c = t309;
    *(uint8_t*)0x7fff001fed2b = t310;
    *(uint8_t*)0x7fff001fed2a = t311;
    *(uint8_t*)0x7fff001fed29 = t312;
    *(uint64_t*)0x7fff001fed28 = v3529;

    // 0x1414d6451: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff02f = t313;
    *(uint8_t*)0x7fff001ff02e = t314;
    *(uint8_t*)0x7fff001ff02d = t315;
    *(uint8_t*)0x7fff001ff02c = t316;
    *(uint8_t*)0x7fff001ff02b = t317;
    *(uint8_t*)0x7fff001ff02a = t318;
    *(uint8_t*)0x7fff001ff029 = t319;
    *(uint64_t*)0x7fff001ff028 = v3855;

    // 0x1414d6479: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x807000;

    // 0x1414d6493: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3924;

    // 0x1414d6499: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x38ba26;

    // 0x1414d649e: cmp edx, eax
    *(bytes<0>*)<sym> = 0x807000;

    // 0x1414d64bf: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x2d;
    *(uint64_t*)0x7fff001feda0 = v3997;

    // 0x1414d64c8: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x38ba26;

    // 0x1414d6545: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1414d6566: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x4c;
    *(uint8_t*)0x7fff001fec7e = 0x61;
    *(uint8_t*)0x7fff001fec7d = 0x78;
    *(uint8_t*)0x7fff001fec7c = 0x2;
    *(uint8_t*)0x7fff001fec7b = 0x7b;
    *(uint8_t*)0x7fff001fec7a = 0x80;
    *(uint8_t*)0x7fff001fec79 = 0xe8;
    *(uint64_t*)0x7fff001fec78 = v4217;

    // 0x1414d657a: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x58;
    *(uint8_t*)0x7fff001fedce = 0xa9;
    *(uint8_t*)0x7fff001fedcd = 0x4e;
    *(uint8_t*)0x7fff001fedcc = 0xe0;
    *(uint8_t*)0x7fff001fedcb = 0xb8;
    *(uint8_t*)0x7fff001fedca = 0x25;
    *(uint8_t*)0x7fff001fedc9 = 0x25;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1414d65df: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2871;

    // 0x1414d6608: and r10d, 0x108365f6
    *(bytes<0>*)<sym> = t320;

    // 0x1414d6614: cmp rdi, r9
    *(bytes<0>*)<sym> = t321;

    // 0x1414d661a: or ebx, r10d
    *(bytes<0>*)<sym> = t322;

    // 0x1414d661d: cmp r9, r8
    *(bytes<0>*)<sym> = t323;

    // 0x1414d6620: adc r11d, 0
    *(bytes<0>*)<sym> = t324;

    // 0x1414d6624: sub r11d, ebx
    *(bytes<0>*)<sym> = t325;

    // 0x1414d6627: add r11d, 0x1841b2fb
    *(bytes<0>*)<sym> = t326;

    // 0x1414d6635: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = t327;
    *(uint8_t*)0x7fff001fec76 = t328;
    *(uint8_t*)0x7fff001fec75 = t329;
    *(uint8_t*)0x7fff001fec74 = t330;
    *(uint8_t*)0x7fff001fec73 = t331;
    *(uint8_t*)0x7fff001fec72 = t332;
    *(uint8_t*)0x7fff001fec71 = t333;
    *(uint64_t*)0x7fff001fec70 = v4496;

    // 0x1414d664c: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0x80;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xe0;
    *(uint8_t*)0x7fff001fec89 = 0xf;
    *(uint64_t*)0x7fff001fec88 = v4516;

    // 0x1414d6660: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xf0;
    *(uint64_t*)0x7fff001fec80 = v4539;

    // 0x1414d6688: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4596;

    // 0x1414d66a2: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x807000;

    // 0x1414d66bb: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x38ba26;

    // 0x1414d6710: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x807000;

    // 0x1414d6724: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x38ba26;

    // 0x1414d673d: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x2d;
    *(uint8_t*)0x7fff001fedbe = 0x5b;
    *(uint8_t*)0x7fff001fedbd = 0x38;
    *(uint8_t*)0x7fff001fedbc = 0xba;
    *(uint8_t*)0x7fff001fedbb = 0x26;
    *(uint8_t*)0x7fff001fedba = 0x80;
    *(uint8_t*)0x7fff001fedb9 = 0x71;
    *(uint64_t*)0x7fff001fedb8 = v4845;

    // 0x1414d6752: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4875;

    // 0x1414d6771: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x170;

    // 0x1414d6788: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d67ac: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4890;

    // 0x1414d67b0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xd2;
    *(uint8_t*)0x7fff001fed9e = 0xa5;
    *(uint8_t*)0x7fff001fed9d = 0x47;
    *(uint8_t*)0x7fff001fed9c = 0x44;
    *(uint8_t*)0x7fff001fed9b = 0xd9;
    *(uint8_t*)0x7fff001fed9a = 0x9f;
    *(uint8_t*)0x7fff001fed99 = 0x7b;
    *(uint64_t*)0x7fff001fed98 = v5001;

    // 0x1414d67ca: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x807000;

    // 0x1414d67e2: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x38ba26;

    // 0x1414d6813: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd2;
    *(uint8_t*)0x7fff001fedae = 0xa5;
    *(uint8_t*)0x7fff001fedad = 0x47;
    *(uint8_t*)0x7fff001fedac = 0x44;
    *(uint8_t*)0x7fff001fedab = 0xd9;
    *(uint8_t*)0x7fff001fedaa = 0x9f;
    *(uint8_t*)0x7fff001feda9 = 0x7b;
    *(uint64_t*)0x7fff001feda8 = v5143;

    // 0x1414d682c: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x180;

    // 0x1414d6842: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d6885: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5283;

    // 0x1414d688f: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x2d;
    *(uint8_t*)0x7fff001fed26 = 0x5b;
    *(uint8_t*)0x7fff001fed25 = 0x38;
    *(uint8_t*)0x7fff001fed24 = 0xba;
    *(uint8_t*)0x7fff001fed23 = 0x26;
    *(uint8_t*)0x7fff001fed22 = 0x80;
    *(uint8_t*)0x7fff001fed21 = 0x70;
    *(uint64_t*)0x7fff001fed20 = v5158;

    // 0x1414d689f: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x188;

    // 0x1414d68b6: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d68ea: cmp edx, eax
    *(bytes<0>*)<sym> = 0x807000;

    // 0x1414d6901: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x38ba26;

    // 0x1414d6947: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x807000;

    // 0x1414d695e: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x38ba26;

    // 0x1414d69a1: cmp r13d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x1a0;

    // 0x1414d69b5: cmp r9d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d69c8: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x97;
    *(uint8_t*)0x7fff001fec9e = 0x79;
    *(uint8_t*)0x7fff001fec9d = 0xec;
    *(uint8_t*)0x7fff001fec9c = 0x69;
    *(uint8_t*)0x7fff001fec9b = 0x51;
    *(uint8_t*)0x7fff001fec9a = 0xe2;
    *(uint8_t*)0x7fff001fec99 = 0x41;
    *(uint64_t*)0x7fff001fec98 = v5724;

    // 0x1414d69da: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x97;
    *(uint8_t*)0x7fff001feca6 = 0x79;
    *(uint8_t*)0x7fff001feca5 = 0xec;
    *(uint8_t*)0x7fff001feca4 = 0x69;
    *(uint8_t*)0x7fff001feca3 = 0x51;
    *(uint8_t*)0x7fff001feca2 = 0xe2;
    *(uint8_t*)0x7fff001feca1 = 0x41;
    *(uint64_t*)0x7fff001feca0 = v5739;

    // 0x1414d69ec: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x97;
    *(uint8_t*)0x7fff001fec96 = 0x79;
    *(uint8_t*)0x7fff001fec95 = 0xec;
    *(uint8_t*)0x7fff001fec94 = 0x69;
    *(uint8_t*)0x7fff001fec93 = 0x51;
    *(uint8_t*)0x7fff001fec92 = 0xe2;
    *(uint8_t*)0x7fff001fec91 = 0x41;
    *(uint64_t*)0x7fff001fec90 = v5754;

    // 0x1414d69fb: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x97;
    *(uint8_t*)0x7fff001fecc6 = 0x79;
    *(uint8_t*)0x7fff001fecc5 = 0xec;
    *(uint8_t*)0x7fff001fecc4 = 0x69;
    *(uint8_t*)0x7fff001fecc3 = 0x51;
    *(uint8_t*)0x7fff001fecc2 = 0xe2;
    *(uint8_t*)0x7fff001fecc1 = 0x41;
    *(uint64_t*)0x7fff001fecc0 = v5769;

    // 0x1414d6a06: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x97;
    *(uint8_t*)0x7fff001fecde = 0x79;
    *(uint8_t*)0x7fff001fecdd = 0xec;
    *(uint8_t*)0x7fff001fecdc = 0x69;
    *(uint8_t*)0x7fff001fecdb = 0x51;
    *(uint8_t*)0x7fff001fecda = 0xe2;
    *(uint8_t*)0x7fff001fecd9 = 0x41;
    *(uint64_t*)0x7fff001fecd8 = v5782;

    // 0x1414d6a11: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x97;
    *(uint8_t*)0x7fff001fecae = 0x79;
    *(uint8_t*)0x7fff001fecad = 0xec;
    *(uint8_t*)0x7fff001fecac = 0x69;
    *(uint8_t*)0x7fff001fecab = 0x51;
    *(uint8_t*)0x7fff001fecaa = 0xe2;
    *(uint8_t*)0x7fff001feca9 = 0x41;
    *(uint64_t*)0x7fff001feca8 = v5795;

    // 0x1414d6a21: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x97;
    *(uint8_t*)0x7fff001fecd6 = 0x79;
    *(uint8_t*)0x7fff001fecd5 = 0xec;
    *(uint8_t*)0x7fff001fecd4 = 0x69;
    *(uint8_t*)0x7fff001fecd3 = 0x51;
    *(uint8_t*)0x7fff001fecd2 = 0xe2;
    *(uint8_t*)0x7fff001fecd1 = 0x41;
    *(uint64_t*)0x7fff001fecd0 = v5816;

    // 0x1414d6af6: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v6038;

    // 0x1414d6b4c: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6146;

    // 0x1414d6bfa: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6169;

    // 0x1414d6c46: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x42;
    *(uint8_t*)0x7fff001fecb6 = 0x61;
    *(uint8_t*)0x7fff001fecb5 = 0xbd;
    *(uint8_t*)0x7fff001fecb4 = 0x9;
    *(uint8_t*)0x7fff001fecb3 = 0xb3;
    *(uint8_t*)0x7fff001fecb2 = 0xf8;
    *(uint8_t*)0x7fff001fecb1 = 0xc6;
    *(uint64_t*)0x7fff001fecb0 = v6449;

    // 0x1414d6c9e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5588c01346f1627c;

    // 0x1414d6cae: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6569;

    // 0x1414d6d3b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6743;

    // 0x1414d6de4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x26e47b28979c9270;

    // 0x1414d6e25: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7002;

    // 0x1414d6e36: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x97;
    *(uint8_t*)0x7fff001fece6 = 0x21;
    *(uint8_t*)0x7fff001fece5 = 0xcb;
    *(uint8_t*)0x7fff001fece4 = 0x84;
    *(uint8_t*)0x7fff001fece3 = 0x21;
    *(uint8_t*)0x7fff001fece2 = 0x4;
    *(uint8_t*)0x7fff001fece1 = 0x79;
    *(uint64_t*)0x7fff001fece0 = v7033;

    // 0x1414d6e84: mov ecx, edx
    *(bytes<0>*)<sym> = t334;

    // 0x1414d6ec0: mov ecx, edx
    *(bytes<0>*)<sym> = t335;

    // 0x1414d6eee: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v7155;

    // 0x1414d6ef5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7273;

    // 0x1414d6f0d: cmp r8, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x1414d6f14: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t337;
    *(uint8_t*)0x7fff001fee2f = t337;

    // 0x1414d6f3b: mov ecx, edx
    *(bytes<0>*)<sym> = t338;

    // 0x1414d6f56: cmp r10, rcx
    *(bytes<0>*)<sym> = t339;

    // 0x1414d6f5f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7395;

    // 0x1414d6f89: mov ecx, edx
    *(bytes<0>*)<sym> = t340;

    // 0x1414d6f95: mov r9d, r15d
    *(bytes<0>*)<sym> = t341;

    // 0x1414d6fad: cmp r10, rcx
    *(bytes<0>*)<sym> = t342;

    // 0x1414d6fb3: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t343;
    *(uint32_t*)0x7fff001fedc4 = t344;

    // 0x1414d6fd9: mov ecx, edx
    *(bytes<0>*)<sym> = t345;

    // 0x1414d7025: mov ecx, edx
    *(bytes<0>*)<sym> = t346;

    // 0x1414d7061: mov ecx, edx
    *(bytes<0>*)<sym> = t347;

    // 0x1414d70a0: mov ecx, edx
    *(bytes<0>*)<sym> = t348;

    // 0x1414d70c3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7832;

    // 0x1414d70ec: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7885;

    // 0x1414d711e: mov ecx, edx
    *(bytes<0>*)<sym> = t349;

    // 0x1414d713d: cmp r15, rcx
    *(bytes<0>*)<sym> = t350;

    // 0x1414d7164: mov ecx, edx
    *(bytes<0>*)<sym> = t351;

    // 0x1414d7173: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t352;
    *(uint8_t*)0x7fff001fecf6 = t353;
    *(uint8_t*)0x7fff001fecf5 = t354;
    *(uint8_t*)0x7fff001fecf4 = t355;
    *(uint8_t*)0x7fff001fecf3 = t356;
    *(uint8_t*)0x7fff001fecf2 = t357;
    *(uint8_t*)0x7fff001fecf1 = t358;
    *(uint64_t*)0x7fff001fecf0 = v8054;

    // 0x1414d719e: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8118;

    // 0x1414d71c0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xcf;
    *(uint8_t*)0x7fff001fedb6 = 0xd4;
    *(uint8_t*)0x7fff001fedb5 = 0x45;
    *(uint8_t*)0x7fff001fedb4 = 0x9c;
    *(uint8_t*)0x7fff001fedb3 = 0xb4;
    *(uint8_t*)0x7fff001fedb2 = 0x44;
    *(uint8_t*)0x7fff001fedb1 = 0x61;
    *(uint64_t*)0x7fff001fedb0 = v8166;

    // 0x1414d71ed: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8209;

    // 0x1414d71f5: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t359;
    *(uint8_t*)0x7fff001fecfe = t360;
    *(uint8_t*)0x7fff001fecfd = t361;
    *(uint8_t*)0x7fff001fecfc = t362;
    *(uint8_t*)0x7fff001fecfb = t363;
    *(uint8_t*)0x7fff001fecfa = t364;
    *(uint8_t*)0x7fff001fecf9 = t365;
    *(uint64_t*)0x7fff001fecf8 = v8227;

    // 0x1414d7233: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8288;

    // 0x1414d7240: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t366;
    *(uint8_t*)0x7fff001fee06 = t367;
    *(uint8_t*)0x7fff001fee05 = t368;
    *(uint8_t*)0x7fff001fee04 = t369;
    *(uint8_t*)0x7fff001fee03 = t370;
    *(uint8_t*)0x7fff001fee02 = t371;
    *(uint8_t*)0x7fff001fee01 = t372;
    *(uint64_t*)0x7fff001fee00 = v8311;

    // 0x1414d72aa: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8443;

    // 0x1414d72dd: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8502;

    // 0x1414d72f3: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v8536;

    // 0x1414d72ff: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8553;

    // 0x1414d7309: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d7354: cmp r9, rsi
    *(bytes<0>*)<sym> = v8384;

    // 0x1414d735a: cmp r10, rsi
    *(bytes<0>*)<sym> = v8664;

    // 0x1414d7377: mov qword ptr [rax + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v8712;

    // 0x1414d7394: cmp r8, qword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = v8520;

    // 0x1414d73f3: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xcf;
    *(uint8_t*)0x7fff001fee46 = 0xd4;
    *(uint8_t*)0x7fff001fee45 = 0x45;
    *(uint8_t*)0x7fff001fee44 = 0x9c;
    *(uint8_t*)0x7fff001fee43 = 0xb4;
    *(uint8_t*)0x7fff001fee42 = 0x44;
    *(uint8_t*)0x7fff001fee41 = 0x61;
    *(uint64_t*)0x7fff001fee40 = v8901;

    // 0x1414d73f7: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t373;
    *(uint8_t*)0x7fff001fee4e = t374;
    *(uint8_t*)0x7fff001fee4d = t375;
    *(uint8_t*)0x7fff001fee4c = t376;
    *(uint8_t*)0x7fff001fee4b = t377;
    *(uint8_t*)0x7fff001fee4a = t378;
    *(uint8_t*)0x7fff001fee49 = t379;
    *(uint64_t*)0x7fff001fee48 = v8891;

    // 0x1414d7413: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8929;

    // 0x1414d7420: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x98;
    *(uint8_t*)0x7fff001fee06 = 0xba;
    *(uint8_t*)0x7fff001fee05 = 0xda;
    *(uint8_t*)0x7fff001fee04 = 0xc9;
    *(uint8_t*)0x7fff001fee03 = 0xc7;
    *(uint8_t*)0x7fff001fee02 = 0x84;
    *(uint8_t*)0x7fff001fee01 = 0x34;
    *(uint64_t*)0x7fff001fee00 = v8952;

    // 0x1414d749e: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9115;

    // 0x1414d74f3: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9222;

    // 0x1414d74fb: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9241;

    // 0x1414d752b: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t380;
    *(uint8_t*)0x7fff001fee96 = t381;
    *(uint8_t*)0x7fff001fee95 = t382;
    *(uint8_t*)0x7fff001fee94 = t383;
    *(uint8_t*)0x7fff001fee93 = t384;
    *(uint8_t*)0x7fff001fee92 = t385;
    *(uint8_t*)0x7fff001fee91 = t386;
    *(uint64_t*)0x7fff001fee90 = v9305;

    // 0x1414d7545: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t387;
    *(uint8_t*)0x7fff001feece = t388;
    *(uint8_t*)0x7fff001feecd = t389;
    *(uint8_t*)0x7fff001feecc = t390;
    *(uint8_t*)0x7fff001feecb = t391;
    *(uint8_t*)0x7fff001feeca = t392;
    *(uint8_t*)0x7fff001feec9 = t393;
    *(uint64_t*)0x7fff001feec8 = v9340;

    // 0x1414d7570: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x97;
    *(uint8_t*)0x7fff001fedd6 = 0x79;
    *(uint8_t*)0x7fff001fedd5 = 0xec;
    *(uint8_t*)0x7fff001fedd4 = 0x69;
    *(uint8_t*)0x7fff001fedd3 = 0x51;
    *(uint8_t*)0x7fff001fedd2 = 0xe2;
    *(uint8_t*)0x7fff001fedd1 = 0x41;
    *(uint64_t*)0x7fff001fedd0 = v9379;

    // 0x1414d7583: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v9402;

    // 0x1414d7591: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9369;

    // 0x1414d7599: mov eax, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t344;

    // 0x1414d75b2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9459;

    // 0x1414d75f9: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9560;

    // 0x1414d7613: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v9617;

    // 0x1414d761b: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v9609;

    // 0x1414d7652: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9694;

    // 0x1414d76d6: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v9853;

    // 0x1414d7714: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t394;
    *(uint8_t*)0x7fff001fef3e = t395;
    *(uint8_t*)0x7fff001fef3d = t396;
    *(uint8_t*)0x7fff001fef3c = t397;
    *(uint8_t*)0x7fff001fef3b = t398;
    *(uint8_t*)0x7fff001fef3a = t399;
    *(uint8_t*)0x7fff001fef39 = t400;
    *(uint64_t*)0x7fff001fef38 = v9926;

    // 0x1414d7734: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
    *(uint64_t*)0x7fff001fef60 = v9961;

    // 0x1414d7754: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t408;
    *(uint8_t*)0x7fff001fef96 = t409;
    *(uint8_t*)0x7fff001fef95 = t410;
    *(uint8_t*)0x7fff001fef94 = t411;
    *(uint8_t*)0x7fff001fef93 = t412;
    *(uint8_t*)0x7fff001fef92 = t413;
    *(uint8_t*)0x7fff001fef91 = t414;
    *(uint64_t*)0x7fff001fef90 = v9996;

    // 0x1414d77d3: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t415;
    *(uint8_t*)0x7fff001fef9e = t416;
    *(uint8_t*)0x7fff001fef9d = t417;
    *(uint8_t*)0x7fff001fef9c = t418;
    *(uint8_t*)0x7fff001fef9b = t419;
    *(uint8_t*)0x7fff001fef9a = t420;
    *(uint8_t*)0x7fff001fef99 = t421;
    *(uint64_t*)0x7fff001fef98 = v10031;

    // 0x1414d77db: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10129;

    // 0x1414d77e3: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10121;

    // 0x1414d784d: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10294;

    // 0x1414d78d7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x74;
    *(uint8_t*)0x7fff001fefde = 0xc1;
    *(uint8_t*)0x7fff001fefdd = 0x58;
    *(uint8_t*)0x7fff001fefdc = 0x76;
    *(uint8_t*)0x7fff001fefdb = 0xcb;
    *(uint8_t*)0x7fff001fefda = 0x4a;
    *(uint8_t*)0x7fff001fefd9 = 0xe2;
    *(uint64_t*)0x7fff001fefd8 = v10437;

    // 0x1414d78fa: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x2c;
    *(uint8_t*)0x7fff001fefe6 = 0xfd;
    *(uint8_t*)0x7fff001fefe5 = 0x62;
    *(uint8_t*)0x7fff001fefe4 = 0xcc;
    *(uint8_t*)0x7fff001fefe3 = 0xb;
    *(uint8_t*)0x7fff001fefe2 = 0xc2;
    *(uint8_t*)0x7fff001fefe1 = 0x1e;
    *(uint64_t*)0x7fff001fefe0 = v10467;

    // 0x1414d7938: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x47;
    *(uint8_t*)0x7fff001fefe9 = 0xb5;
    *(uint64_t*)0x7fff001fefe8 = v10522;

    // 0x1404127d7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x27;
    *(uint64_t*)0x7fff001fee38 = 0x1404127dc;

    // 0x1404127e4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x27;
    *(uint64_t*)0x7fff001feff8 = 0x1404127e8;

    // 0x12ba: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff090 = 0xe0;
```
