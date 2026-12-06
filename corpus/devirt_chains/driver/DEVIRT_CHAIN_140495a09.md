# Devirtualized pseudocode — chain driver_140495a09

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140495a09` |
| seed | `0x6bec9f96d1ca38f7` |
| insns_emulated | `4000` |
| expected_insns | `1853` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25612` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1781 |
| raw mem_writes | 5557 |
| stmts after lifting | 7338 |
| constant-only writes before fold | 6207 |
| constant-only writes after fold  | 6207 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 5530 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25614
```

## CSE common sub-expressions

```
    t1 = (v3294 * v3377)
    t2 = (v3352 + v3379)
    t3 = zext<?>(v3415)
    t4 = zext<?>(v3420)
    t5 = (v3428 >> 0x1a)
    t6 = concat(0x0, ((v3457 == 1) ? 0x1 : 0x0))
    t7 = zext<?>(v3465)
    t8 = (v3474 << 0x1a)
    t9 = (v3421 | v3476)
   t10 = (v3490 >> 0x34)
   t11 = concat(0x0, ((v3511 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3515)
   t13 = zext<?>(v3523)
   t14 = (v3524 << 0x34)
   t15 = (v3483 & v3539)
   t16 = (v3541 | v3532)
   t17 = (v3848 - v3588)
   t18 = (v3873 - v3588)
   t19 = (v3588 + v3858)
   t20 = (v3875 - v3858)
   t21 = (v5813 ^ v5809)
   t22 = (v5815 * v5809)
   t23 = (v5826 >> 0x3c)
   t24 = (v5835 >> 0x20)
   t25 = (v5837 >> (zext<64>(extract<7:0>(v5828)) & 0x3f))
   t26 = (v5844 ^ v5822)
   t27 = (v5861 * v5809)
   t28 = (v5874 ^ v5872)
   t29 = (v5876 * v5872)
   t30 = (v5887 >> 0x3c)
   t31 = (v5896 >> 0x20)
   t32 = (v5898 >> (zext<64>(extract<7:0>(v5889)) & 0x3f))
   t33 = (v5905 ^ v5883)
   t34 = (v5912 * v5872)
   t35 = (v5868 ^ v5919)
   t36 = (v5932 ^ v5930)
   t37 = (v5934 * v5930)
   t38 = (v5945 >> 0x3c)
   t39 = (v5954 >> 0x20)
   t40 = (v5956 >> (zext<64>(extract<7:0>(v5947)) & 0x3f))
   t41 = (v5970 ^ v5923)
   t42 = (v5963 ^ v5941)
   t43 = (v5979 * v5930)
   t44 = (v5986 ^ v5919)
   t45 = (v5997 ^ v5990)
   t46 = (v5999 | v5972)
   t47 = concat(0x54d51, ((v6065 == 1) ? 0x1 : 0x0))
   t48 = (v6071 ^ v6069)
   t49 = (v6073 * v6069)
   t50 = (v6084 >> 0x3c)
   t51 = (v6093 >> 0x20)
   t52 = (v6095 >> (zext<64>(extract<7:0>(v6086)) & 0x3f))
   t53 = (v6102 ^ v6080)
   t54 = (v6131 * v6069)
   t55 = (v6138 ^ v5919)
   t56 = concat(0x0, ((v6164 == 1) ? 0x1 : 0x0))
   t57 = (v5811 ^ v6168)
   t58 = (v6170 * v6168)
   t59 = (v6181 >> 0x3c)
   t60 = (v6190 >> 0x20)
   t61 = (v6192 >> (zext<64>(extract<7:0>(v6183)) & 0x3f))
   t62 = (v6199 ^ v6177)
   t63 = (v6215 * v6168)
   t64 = (v6222 ^ v5919)
   t65 = (v6241 - v5748)
   t66 = (v6267 + v6259)
   t67 = (v6344 * v6346)
   t68 = (v6354 * v6346)
   t69 = (v6348 + v6367)
   t70 = (v6361 - v6367)
   t71 = (v6371 + v6575)
   t72 = (v3394 - v6367)
   t73 = (v6587 - v6575)
   t74 = (v6379 - v6575)
   t75 = (v6821 * v6817)
   t76 = (v6809 + v6823)
   t77 = (v6835 * v6819)
   t78 = (v6841 * v6819)
   t79 = (v6837 + v6854)
   t80 = (v6848 - v6854)
   t81 = (v6874 + v6858)
   t82 = (v6233 - v6509)
   t83 = (v6937 + v6929)
   t84 = (v7150 & v7148)
   t85 = (0x1240 + v7133)
   t86 = (v7159 & v7148)
   t87 = (v7168 >> 0x26)
   t88 = zext<?>(v7185)
   t89 = (v7186 << 0x26)
   t90 = (v7194 | v7161)
   t91 = (v7245 - v7201)
   t92 = (v9975 ^ v9971)
   t93 = (v9977 * v9971)
   t94 = (v9988 >> 0x3c)
   t95 = (v9997 >> 0x20)
   t96 = (v9999 >> (zext<64>(extract<7:0>(v9990)) & 0x3f))
   t97 = (v10015 ^ v10013)
   t98 = (v10019 * v10013)
   t99 = (v10030 >> 0x3c)
  t100 = (v10039 >> 0x20)
  t101 = (v10041 >> (zext<64>(extract<7:0>(v10032)) & 0x3f))
  t102 = (v10006 ^ v9984)
  t103 = (v10055 * v9971)
  t104 = (v10048 ^ v10026)
  t105 = (v10066 * v10013)
  t106 = (v10062 ^ v10073)
  t107 = concat(0x0, ((v10125 == 1) ? 0x1 : 0x0))
  t108 = (v10138 ^ v10136)
  t109 = (v10140 * v10136)
  t110 = (v10151 >> 0x3c)
  t111 = (v10160 >> 0x20)
  t112 = (v10162 >> (zext<64>(extract<7:0>(v10153)) & 0x3f))
  t113 = (v10169 ^ v10147)
  t114 = (v10176 * v10136)
  t115 = (v10183 ^ v10073)
  t116 = concat(0x0, ((v10209 == 1) ? 0x1 : 0x0))
  t117 = (v10215 ^ v10213)
  t118 = (v10217 * v10213)
  t119 = (v10228 >> 0x3c)
  t120 = (v10237 >> 0x20)
  t121 = (v10239 >> (zext<64>(extract<7:0>(v10230)) & 0x3f))
  t122 = (v10246 ^ v10224)
  t123 = (v10253 * v10213)
  t124 = (v10260 ^ v10073)
  t125 = concat(0x0, ((v10279 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v10285)
  t127 = (v10304 ^ v10302)
  t128 = (v10306 * v10302)
  t129 = (v10317 >> 0x3c)
  t130 = (v10326 >> 0x20)
  t131 = (v10328 >> (zext<64>(extract<7:0>(v10319)) & 0x3f))
  t132 = (v10335 ^ v10313)
  t133 = (v10342 * v10302)
  t134 = (v10349 ^ v10073)
  t135 = (v10405 + v10397)
  t136 = (v11160 & v11158)
  t137 = (v11162 - v11169)
  t138 = (v11343 - v11169)
  t139 = (v11372 + v11364)
  t140 = (v10840 - v11384)
  t141 = (v11872 & v11874)
  t142 = (v11902 + v11900)
  t143 = (v12073 - v12039)
  t144 = (v12093 + v12091)
  t145 = extract<63:56>(v2048)
  t146 = extract<55:48>(v2048)
  t147 = extract<47:40>(v2048)
  t148 = extract<39:32>(v2048)
  t149 = extract<31:24>(v2048)
  t150 = extract<23:16>(v2048)
  t151 = extract<15:8>(v2048)
  t152 = extract<63:56>(v2050)
  t153 = extract<55:48>(v2050)
  t154 = extract<47:40>(v2050)
  t155 = extract<39:32>(v2050)
  t156 = extract<31:24>(v2050)
  t157 = extract<23:16>(v2050)
  t158 = extract<15:8>(v2050)
  t159 = extract<63:56>(v2054)
  t160 = extract<55:48>(v2054)
  t161 = extract<47:40>(v2054)
  t162 = extract<39:32>(v2054)
  t163 = extract<31:24>(v2054)
  t164 = extract<23:16>(v2054)
  t165 = extract<15:8>(v2054)
  t166 = extract<63:56>(v2058)
  t167 = extract<55:48>(v2058)
  t168 = extract<47:40>(v2058)
  t169 = extract<39:32>(v2058)
  t170 = extract<31:24>(v2058)
  t171 = extract<23:16>(v2058)
  t172 = extract<15:8>(v2058)
  t173 = extract<63:56>(v2056)
  t174 = extract<55:48>(v2056)
  t175 = extract<47:40>(v2056)
  t176 = extract<39:32>(v2056)
  t177 = extract<31:24>(v2056)
  t178 = extract<23:16>(v2056)
  t179 = extract<15:8>(v2056)
  t180 = extract<63:56>(v2051)
  t181 = extract<55:48>(v2051)
  t182 = extract<47:40>(v2051)
  t183 = extract<39:32>(v2051)
  t184 = extract<31:24>(v2051)
  t185 = extract<23:16>(v2051)
  t186 = extract<15:8>(v2051)
  t187 = extract<63:56>(v2053)
  t188 = extract<55:48>(v2053)
  t189 = extract<47:40>(v2053)
  t190 = extract<39:32>(v2053)
  t191 = extract<31:24>(v2053)
  t192 = extract<23:16>(v2053)
  t193 = extract<15:8>(v2053)
  t194 = extract<63:56>(v2055)
  t195 = extract<55:48>(v2055)
  t196 = extract<47:40>(v2055)
  t197 = extract<39:32>(v2055)
  t198 = extract<31:24>(v2055)
  t199 = extract<23:16>(v2055)
  t200 = extract<15:8>(v2055)
  t201 = extract<63:56>(v2057)
  t202 = extract<55:48>(v2057)
  t203 = extract<47:40>(v2057)
  t204 = extract<39:32>(v2057)
  t205 = extract<31:24>(v2057)
  t206 = extract<23:16>(v2057)
  t207 = extract<15:8>(v2057)
  t208 = extract<63:56>(v2403)
  t209 = extract<55:48>(v2403)
  t210 = extract<47:40>(v2403)
  t211 = extract<39:32>(v2403)
  t212 = extract<31:24>(v2403)
  t213 = extract<23:16>(v2403)
  t214 = extract<15:8>(v2403)
  t215 = extract<63:56>(v2059)
  t216 = extract<55:48>(v2059)
  t217 = extract<47:40>(v2059)
  t218 = extract<39:32>(v2059)
  t219 = extract<31:24>(v2059)
  t220 = extract<23:16>(v2059)
  t221 = extract<15:8>(v2059)
  t222 = extract<63:56>(v2049)
  t223 = extract<55:48>(v2049)
  t224 = extract<47:40>(v2049)
  t225 = extract<39:32>(v2049)
  t226 = extract<31:24>(v2049)
  t227 = extract<23:16>(v2049)
  t228 = extract<15:8>(v2049)
  t229 = extract<63:56>(v3294)
  t230 = extract<55:48>(v3294)
  t231 = extract<47:40>(v3294)
  t232 = extract<39:32>(v3294)
  t233 = extract<31:24>(v3294)
  t234 = extract<23:16>(v3294)
  t235 = extract<15:8>(v3294)
  t236 = extract<63:56>(v3337)
  t237 = extract<55:48>(v3337)
  t238 = extract<47:40>(v3337)
  t239 = extract<39:32>(v3337)
  t240 = extract<31:24>(v3337)
  t241 = extract<23:16>(v3337)
  t242 = extract<15:8>(v3337)
  t243 = extract<63:56>(v3379)
  t244 = extract<55:48>(v3379)
  t245 = extract<47:40>(v3379)
  t246 = extract<39:32>(v3379)
  t247 = extract<31:24>(v3379)
  t248 = extract<23:16>(v3379)
  t249 = extract<15:8>(v3379)
  t250 = extract<63:56>(v3394)
  t251 = extract<55:48>(v3394)
  t252 = extract<47:40>(v3394)
  t253 = extract<39:32>(v3394)
  t254 = extract<31:24>(v3394)
  t255 = extract<23:16>(v3394)
  t256 = extract<15:8>(v3394)
  t257 = extract<31:0>((v3316 + v3413))
  t258 = (v3415 & 0x3ffffff)
  t259 = extract<63:56>(v3316)
  t260 = extract<55:48>(v3316)
  t261 = extract<47:40>(v3316)
  t262 = extract<39:32>(v3316)
  t263 = extract<31:24>(v3316)
  t264 = extract<23:16>(v3316)
  t265 = extract<15:8>(v3316)
  t266 = (v3420 - 0x1240)
  t267 = (extract<31:0>(v3441) + extract<31:0>(v3463))
  t268 = (v3465 & 0x3ffffff)
  t269 = (extract<31:0>(v3513) & extract<31:0>(v3463))
  t270 = (v3515 + extract<31:0>(v3492))
  t271 = (v6142 - v6149)
  t272 = extract<63:56>((v3394 - v6367))
  t273 = extract<55:48>((v3394 - v6367))
  t274 = extract<47:40>((v3394 - v6367))
  t275 = extract<39:32>((v3394 - v6367))
  t276 = extract<31:24>((v3394 - v6367))
  t277 = extract<23:16>((v3394 - v6367))
  t278 = extract<15:8>((v3394 - v6367))
  t279 = extract<63:56>(v6639)
  t280 = extract<55:48>(v6639)
  t281 = extract<47:40>(v6639)
  t282 = extract<39:32>(v6639)
  t283 = extract<31:24>(v6639)
  t284 = extract<23:16>(v6639)
  t285 = extract<15:8>(v6639)
  t286 = extract<63:56>(v6878)
  t287 = extract<55:48>(v6878)
  t288 = extract<47:40>(v6878)
  t289 = extract<39:32>(v6878)
  t290 = extract<31:24>(v6878)
  t291 = extract<23:16>(v6878)
  t292 = extract<15:8>(v6878)
  t293 = extract<63:56>(v7106)
  t294 = extract<55:48>(v7106)
  t295 = extract<47:40>(v7106)
  t296 = extract<39:32>(v7106)
  t297 = extract<31:24>(v7106)
  t298 = extract<23:16>(v7106)
  t299 = extract<15:8>(v7106)
  t300 = extract<63:56>(v7133)
  t301 = extract<55:48>(v7133)
  t302 = extract<47:40>(v7133)
  t303 = extract<39:32>(v7133)
  t304 = extract<31:24>(v7133)
  t305 = extract<23:16>(v7133)
  t306 = extract<15:8>(v7133)
  t307 = (v7161 - v7152)
  t308 = (extract<31:0>(v7170) + zext<?>(v7179))
  t309 = extract<63:56>(v8013)
  t310 = extract<55:48>(v8013)
  t311 = extract<47:40>(v8013)
  t312 = extract<39:32>(v8013)
  t313 = extract<31:24>(v8013)
  t314 = extract<23:16>(v8013)
  t315 = extract<15:8>(v8013)
  t316 = extract<63:56>(v8026)
  t317 = extract<55:48>(v8026)
  t318 = extract<47:40>(v8026)
  t319 = extract<39:32>(v8026)
  t320 = extract<31:24>(v8026)
  t321 = extract<23:16>(v8026)
  t322 = extract<15:8>(v8026)
  t323 = extract<63:56>(v8039)
  t324 = extract<55:48>(v8039)
  t325 = extract<47:40>(v8039)
  t326 = extract<39:32>(v8039)
  t327 = extract<31:24>(v8039)
  t328 = extract<23:16>(v8039)
  t329 = extract<15:8>(v8039)
  t330 = extract<63:56>(v8052)
  t331 = extract<55:48>(v8052)
  t332 = extract<47:40>(v8052)
  t333 = extract<39:32>(v8052)
  t334 = extract<31:24>(v8052)
  t335 = extract<23:16>(v8052)
  t336 = extract<15:8>(v8052)
  t337 = extract<63:56>(v8065)
  t338 = extract<55:48>(v8065)
  t339 = extract<47:40>(v8065)
  t340 = extract<39:32>(v8065)
  t341 = extract<31:24>(v8065)
  t342 = extract<23:16>(v8065)
  t343 = extract<15:8>(v8065)
  t344 = (v10103 - v10110)
  t345 = (v10187 - v10194)
  t346 = (v10264 - v10271)
  t347 = (extract<31:0>(v10283) & extract<31:0>(v10211))
  t348 = extract<63:56>(v10353)
  t349 = extract<55:48>(v10353)
  t350 = extract<47:40>(v10353)
  t351 = extract<39:32>(v10353)
  t352 = extract<31:24>(v10353)
  t353 = extract<23:16>(v10353)
  t354 = extract<15:8>(v10353)
  t355 = extract<63:56>(v11428)
  t356 = extract<55:48>(v11428)
  t357 = extract<47:40>(v11428)
  t358 = extract<39:32>(v11428)
  t359 = extract<31:24>(v11428)
  t360 = extract<23:16>(v11428)
  t361 = extract<15:8>(v11428)
  t362 = extract<63:56>(v12370)
  t363 = extract<55:48>(v12370)
  t364 = extract<47:40>(v12370)
  t365 = extract<39:32>(v12370)
  t366 = extract<31:24>(v12370)
  t367 = extract<23:16>(v12370)
  t368 = extract<15:8>(v12370)
  t369 = extract<63:56>(v12378)
  t370 = extract<55:48>(v12378)
  t371 = extract<47:40>(v12378)
  t372 = extract<39:32>(v12378)
  t373 = extract<31:24>(v12378)
  t374 = extract<23:16>(v12378)
  t375 = extract<15:8>(v12378)
  t376 = extract<63:56>(v12410)
  t377 = extract<55:48>(v12410)
  t378 = extract<47:40>(v12410)
  t379 = extract<39:32>(v12410)
  t380 = extract<31:24>(v12410)
  t381 = extract<23:16>(v12410)
  t382 = extract<15:8>(v12410)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ecc21c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426c4f6c: mov rbp, rsp
    rbp = v2770;

    // 0x1426c4f76: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1426c4f85: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1426c4fb1: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1426c5003: add rdx, rcx
    rdx = v2899;

    // 0x1426c5010: mov rax, r11
    rax = v2846;

    // 0x1426c5013: mov r8, r11
    r8 = v2846;

    // 0x1426c5016: xor r8, rdi
    r8 = v2939;

    // 0x1426c501d: mov rcx, r8
    rcx = v2952;

    // 0x1426c5024: mov rsi, r8
    rsi = v2952;

    // 0x1426c503b: mov r10, r11
    r10 = v2846;

    // 0x1426c503e: xor r10, r9
    r10 = v2988;

    // 0x1426c5045: mov rcx, r10
    rcx = v2999;

    // 0x1426c504c: mov r8, r10
    r8 = v2999;

    // 0x1426c506e: mov r10, r11
    r10 = v2846;

    // 0x1426c5071: xor r10, r9
    r10 = v3050;

    // 0x1426c5078: mov rcx, r10
    rcx = v3061;

    // 0x1426c507f: mov r11, r10
    r11 = v3061;

    // 0x1426c50b7: mov r10, rax
    r10 = v2941;

    // 0x1426c50be: xor r10, r9
    r10 = v3127;

    // 0x1426c50c5: mov rcx, r10
    rcx = v3149;

    // 0x1426c50cc: mov r11, r10
    r11 = v3149;

    // 0x1426c50ff: xor rax, r8
    rax = v3221;

    // 0x1426c5106: mov rcx, rax
    rcx = v3230;

    // 0x1426c510d: mov r10, rax
    r10 = v3230;

    // 0x1426c5130: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x1426c5142: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x1426c514b: mov rbx, rsi
    rbx = v3318;

    // 0x1426c5152: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1426c515a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1426c5169: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1426c516d: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1426c5183: add rsi, rbx
    rsi = v3350;

    // 0x1426c5194: imul r9, rax
    r9 = t1;

    // 0x1426c519f: add r8, r9
    r8 = t2;

    // 0x1426c51ab: lea esi, [r10 + rax]
    rsi = t3;

    // 0x1426c51b4: and esi, ecx
    rsi = t4;

    // 0x1426c51b6: mov rcx, r10
    rcx = v3316;

    // 0x1426c51c0: shr rcx, 0x1a
    rcx = t5;

    // 0x1426c51c8: setb bl
    rbx = t6;

    // 0x1426c51cb: add ecx, ebx
    rcx = t7;

    // 0x1426c51cd: mov rax, rcx
    rax = v3466;

    // 0x1426c51d0: shl rax, 0x1a
    rax = t8;

    // 0x1426c51d4: or rsi, rax
    rsi = t9;

    // 0x1426c51d7: mov rax, r10
    rax = v3316;

    // 0x1426c51da: shr rax, 0x34
    rax = t10;

    // 0x1426c51e7: sete r8b
    r8 = t11;

    // 0x1426c51eb: and r8d, ebx
    r8 = t12;

    // 0x1426c51ee: add r8d, eax
    r8 = t13;

    // 0x1426c51f1: shl r8, 0x34
    r8 = t14;

    // 0x1426c51ff: and rsi, rax
    rsi = t15;

    // 0x1426c520c: mov r10, r11
    r10 = v3356;

    // 0x1426c5216: mov rcx, r10
    rcx = v3559;

    // 0x1426c521d: mov rax, r10
    rax = v3559;

    // 0x1426c5227: or rsi, r8
    rsi = t16;

    // 0x1426c523b: mov r9, r11
    r9 = v3356;

    // 0x1426c5245: mov rcx, r9
    rcx = v3617;

    // 0x1426c524c: mov r10, r9
    r10 = v3617;

    // 0x1426c5260: mov rbx, r10
    rbx = v3653;

    // 0x1426c527a: mov r9, r11
    r9 = v3356;

    // 0x1426c5284: mov rcx, r9
    rcx = v3686;

    // 0x1426c528b: mov r10, r9
    r10 = v3686;

    // 0x1426c52b5: or rcx, r8
    rcx = v3668;

    // 0x1426c52c5: mov r9, r11
    r9 = v3356;

    // 0x1426c52cf: mov rcx, r9
    rcx = v3780;

    // 0x1426c52d6: mov r10, r9
    r10 = v3780;

    // 0x1426c5309: sub rax, rsi
    rax = t17;

    // 0x1426c530c: imul rax, rdi
    rax = v3850;

    // 0x1426c5318: sub rcx, rsi
    rcx = t18;

    // 0x1426c531b: add rsi, rax
    rsi = t19;

    // 0x1426c531e: sub rcx, rax
    rcx = t20;

    // 0x1426c5333: mov r14, r15
    r14 = v2805;

    // 0x1426c5357: mov r9, rcx
    r9 = v3903;

    // 0x1426c535a: mov r10, rcx
    r10 = v3903;

    // 0x1426c535d: xor r9, rsi
    r9 = v3953;

    // 0x1426c5364: mov rcx, r9
    rcx = v3966;

    // 0x1426c536b: mov rbx, r9
    rbx = v3966;

    // 0x1426c5393: mov rsi, r10
    rsi = v3957;

    // 0x1426c5396: xor rsi, rax
    rsi = v4016;

    // 0x1426c539d: mov rcx, rsi
    rcx = v4027;

    // 0x1426c53a4: mov r9, rsi
    r9 = v4027;

    // 0x1426c53b8: mov r15, rbx
    r15 = v4012;

    // 0x1426c53d2: mov r9, r10
    r9 = v3957;

    // 0x1426c53d5: mov rbx, r10
    rbx = v3957;

    // 0x1426c53dc: xor r9, rax
    r9 = v4085;

    // 0x1426c53e3: mov rcx, r9
    rcx = v4109;

    // 0x1426c53ea: mov r10, r9
    r10 = v4109;

    // 0x1426c5411: or rcx, rsi
    rcx = v4078;

    // 0x1426c5421: mov r9, rbx
    r9 = v4089;

    // 0x1426c5424: xor r9, rsi
    r9 = v4192;

    // 0x1426c542b: mov rcx, r9
    rcx = v4203;

    // 0x1426c5432: mov r10, r9
    r10 = v4203;

    // 0x1426c5465: imul rax, r8
    rax = v3997;

    // 0x1426c5493: imul rcx, qword ptr [rbp - 0x40]
    rcx = v4323;

    // 0x1426c54be: mov r10, r11
    r10 = v3356;

    // 0x1426c556e: or rdx, rax
    rdx = v4671;

    // 0x1426c557d: mov r15, rdx
    r15 = v4678;

    // 0x1426c5583: mov rax, rdx
    rax = v4678;

    // 0x1426c5594: mov r10, rdx
    r10 = v4723;

    // 0x1426c55a2: mov rsi, rcx
    rsi = v4736;

    // 0x1426c55b0: add rsi, r13
    rsi = v4749;

    // 0x1426c55b3: mov r11, rsi
    r11 = v4753;

    // 0x1426c55b6: add rsi, r10
    rsi = v4729;

    // 0x1426c55f9: mov r13, qword ptr [rbp - 0x20]
    r13 = v3356;

    // 0x1426c5682: or rcx, rsi
    rcx = v4780;

    // 0x1426c568e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2941;

    // 0x1426c5692: mov r14, rcx
    r14 = v5133;

    // 0x1426c5698: mov r12, rcx
    r12 = v5133;

    // 0x1426c569b: mov r8, rcx
    r8 = v5133;

    // 0x1426c56ac: mov rbx, r15
    rbx = v5162;

    // 0x1426c56ba: add rbx, r11
    rbx = v5175;

    // 0x1426c56c4: mov rax, r9
    rax = v5187;

    // 0x1426c56cb: add rax, rbx
    rax = v5179;

    // 0x1426c56d8: mov r13, rax
    r13 = v5200;

    // 0x1426c56de: mov rcx, rax
    rcx = v5200;

    // 0x1426c56e1: mov rdx, rax
    rdx = v5200;

    // 0x1426c56e4: add rax, rsi
    rax = v5208;

    // 0x1426c56e7: add r13, r13
    r13 = v5212;

    // 0x1426c56ea: mov rdi, rax
    rdi = v5223;

    // 0x1426c56ed: sub rax, r13
    rax = v5223;

    // 0x1426c5706: mov rsi, r8
    rsi = v5146;

    // 0x1426c5740: mov r8, rcx
    r8 = v5330;

    // 0x1426c57a0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3957;

    // 0x1426c57a4: xor rdx, rax
    rdx = v5520;

    // 0x1426c57ab: mov rcx, rdx
    rcx = v5531;

    // 0x1426c57b2: mov r11, rdx
    r11 = v5531;

    // 0x1426c57c7: mov r8, qword ptr [rbp - 0x58]
    r8 = v2805;

    // 0x1426c57ce: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2865;

    // 0x1426c57e2: mov r14, qword ptr [rbp - 0x38]
    r14 = v3318;

    // 0x1426c57e6: sub rax, r14
    rax = v5602;

    // 0x1426c57e9: imul rax, rsi
    rax = v5606;

    // 0x1426c57ed: sub r11, r14
    r11 = v5571;

    // 0x1426c57f0: mov rcx, r11
    rcx = v5618;

    // 0x1426c5803: mov r9, qword ptr [rbp - 0x10]
    r9 = v4264;

    // 0x1426c580e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3841;

    // 0x1426c5822: mov r10, qword ptr [rbp - 0x20]
    r10 = v3356;

    // 0x1426c582d: mov rcx, r10
    rcx = v5697;

    // 0x1426c5834: mov rbx, r10
    rbx = v5697;

    // 0x1426c584c: imul rsi, r9
    rsi = v5638;

    // 0x1426c5853: sub rbx, r14
    rbx = v5737;

    // 0x1426c585a: mov rax, rbx
    rax = v5756;

    // 0x1426c5871: lea rax, [r14 + rsi]
    rax = v5748;

    // 0x1426c5875: add rax, r9
    rax = v5799;

    // 0x1426c5882: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3316;

    // 0x1426c5889: mov r12, rbx
    r12 = v5811;

    // 0x1426c588c: xor r12, r14
    r12 = t21;

    // 0x1426c588f: imul r12, r14
    r12 = t22;

    // 0x1426c5893: mov rcx, r12
    rcx = v5822;

    // 0x1426c5896: shr rcx, 0x3c
    rcx = t23;

    // 0x1426c589a: mov r15, r12
    r15 = v5822;

    // 0x1426c589d: shr r15, 0x20
    r15 = t24;

    // 0x1426c58a1: shr r15, cl
    r15 = t25;

    // 0x1426c58b1: xor r15, r12
    r15 = t26;

    // 0x1426c58b4: imul r15, r14
    r15 = t27;

    // 0x1426c58c2: mov r12, rbx
    r12 = v5811;

    // 0x1426c58c5: xor r12, r14
    r12 = t28;

    // 0x1426c58c8: imul r12, r14
    r12 = t29;

    // 0x1426c58cc: mov rcx, r12
    rcx = v5883;

    // 0x1426c58cf: shr rcx, 0x3c
    rcx = t30;

    // 0x1426c58d3: mov rdx, r12
    rdx = v5883;

    // 0x1426c58d6: shr rdx, 0x20
    rdx = t31;

    // 0x1426c58da: shr rdx, cl
    rdx = t32;

    // 0x1426c58dd: xor rdx, r12
    rdx = t33;

    // 0x1426c58e0: imul rdx, r14
    rdx = t34;

    // 0x1426c58e4: xor r15, rdx
    r15 = t35;

    // 0x1426c58f1: mov r12, rbx
    r12 = v5811;

    // 0x1426c58f4: xor r12, r14
    r12 = t36;

    // 0x1426c58f7: imul r12, r14
    r12 = t37;

    // 0x1426c58fb: mov rcx, r12
    rcx = v5941;

    // 0x1426c58fe: shr rcx, 0x3c
    rcx = t38;

    // 0x1426c5902: mov r13, r12
    r13 = v5941;

    // 0x1426c5905: shr r13, 0x20
    r13 = t39;

    // 0x1426c5909: shr r13, cl
    r13 = t40;

    // 0x1426c5916: xor rcx, r15
    rcx = t41;

    // 0x1426c5919: xor r13, r12
    r13 = t42;

    // 0x1426c591c: imul r13, r14
    r13 = t43;

    // 0x1426c5920: xor r13, rdx
    r13 = t44;

    // 0x1426c592d: xor r14, r13
    r14 = t45;

    // 0x1426c5930: mov r15, qword ptr [rbp - 0x28]
    r15 = v5502;

    // 0x1426c5934: mov r10, qword ptr [rbp - 8]
    r10 = v5113;

    // 0x1426c5938: sub r15, r10
    r15 = v6006;

    // 0x1426c593b: mov rax, qword ptr [rbp - 0x60]
    rax = v2833;

    // 0x1426c5943: add r15, r10
    r15 = v6008;

    // 0x1426c594c: mov r8, rax
    r8 = v6018;

    // 0x1426c595b: or r14, rcx
    r14 = t46;

    // 0x1426c595e: sete r12b
    r12 = t47;

    // 0x1426c596c: mov rax, rbx
    rax = v5811;

    // 0x1426c596f: xor rax, r14
    rax = t48;

    // 0x1426c5972: imul rax, r14
    rax = t49;

    // 0x1426c5976: mov rcx, rax
    rcx = v6080;

    // 0x1426c5979: shr rcx, 0x3c
    rcx = t50;

    // 0x1426c597d: mov r13, rax
    r13 = v6080;

    // 0x1426c5980: shr r13, 0x20
    r13 = t51;

    // 0x1426c5984: shr r13, cl
    r13 = t52;

    // 0x1426c5987: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4352;

    // 0x1426c598e: mov r10, qword ptr [rbp - 0x88]
    r10 = v4389;

    // 0x1426c599c: xor r13, rax
    r13 = t53;

    // 0x1426c599f: imul r13, r14
    r13 = t54;

    // 0x1426c59a3: xor r13, rdx
    r13 = t55;

    // 0x1426c59b6: sete r14b
    r14 = t56;

    // 0x1426c59c4: xor rbx, rax
    rbx = t57;

    // 0x1426c59c7: imul rbx, rax
    rbx = t58;

    // 0x1426c59cb: mov rcx, rbx
    rcx = v6177;

    // 0x1426c59ce: shr rcx, 0x3c
    rcx = t59;

    // 0x1426c59d2: mov r15, rbx
    r15 = v6177;

    // 0x1426c59d5: shr r15, 0x20
    r15 = t60;

    // 0x1426c59d9: shr r15, cl
    r15 = t61;

    // 0x1426c59e3: xor r15, rbx
    r15 = t62;

    // 0x1426c59e6: imul r15, rax
    r15 = t63;

    // 0x1426c59ea: xor r15, rdx
    r15 = t64;

    // 0x1426c59ed: sub r15, qword ptr [rbp - 0x38]
    r15 = v6226;

    // 0x1426c59f1: mov rax, r15
    rax = v6233;

    // 0x1426c59f4: sub rax, rsi
    rax = t65;

    // 0x1426c59f7: sub rax, r9
    rax = v6243;

    // 0x1426c59fa: sub rax, rdi
    rax = v6251;

    // 0x1426c5a07: add rcx, rax
    rcx = t66;

    // 0x1426c5a0e: add rsi, r9
    rsi = v6277;

    // 0x1426c5a11: add rsi, rdi
    rsi = v6285;

    // 0x1426c5a25: add rax, rcx
    rax = v6303;

    // 0x1426c5a2c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3379;

    // 0x1426c5a33: add rcx, qword ptr [rbp - 0x30]
    rcx = v6334;

    // 0x1426c5a41: mov rax, qword ptr [rbp - 0xc0]
    rax = v3294;

    // 0x1426c5a48: imul rbx, rax
    rbx = t67;

    // 0x1426c5a59: imul r12, rax
    r12 = t68;

    // 0x1426c5a5d: mov r8, qword ptr [rbp - 0x18]
    r8 = v5584;

    // 0x1426c5a61: imul rcx, r8
    rcx = v6336;

    // 0x1426c5a65: add rbx, rcx
    rbx = t69;

    // 0x1426c5a68: sub r12, rcx
    r12 = t70;

    // 0x1426c5a6f: mov rax, qword ptr [rbp - 0x98]
    rax = v4678;

    // 0x1426c5a83: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5059;

    // 0x1426c5a8b: or rax, rcx
    rax = v6417;

    // 0x1426c5aad: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2941;

    // 0x1426c5ab1: mov rax, qword ptr [rbp - 8]
    rax = v5113;

    // 0x1426c5ab5: sub rax, rcx
    rax = v6451;

    // 0x1426c5ac0: add rax, rcx
    rax = v6449;

    // 0x1426c5ac7: sub rsi, rax
    rsi = v6435;

    // 0x1426c5aca: mov rax, qword ptr [rbp - 0x10]
    rax = v5648;

    // 0x1426c5ad2: imul rdi, rax
    rdi = v6441;

    // 0x1426c5ad6: mov r13, qword ptr [rbp - 0x48]
    r13 = v5668;

    // 0x1426c5ada: or rax, r13
    rax = v6503;

    // 0x1426c5add: mov r11, qword ptr [rbp - 0x20]
    r11 = v6043;

    // 0x1426c5ae1: mov rdx, r11
    rdx = v6522;

    // 0x1426c5ae4: or rdx, r14
    rdx = v6208;

    // 0x1426c5ae7: or rdx, rax
    rdx = v6515;

    // 0x1426c5afb: imul rcx, r8
    rcx = v6542;

    // 0x1426c5b11: imul r9, rax
    r9 = v6567;

    // 0x1426c5b15: mov rcx, rax
    rcx = v6515;

    // 0x1426c5b18: imul rcx, r12
    rcx = v6379;

    // 0x1426c5b1c: add rbx, rcx
    rbx = t71;

    // 0x1426c5b1f: mov rax, qword ptr [rbp - 0x68]
    rax = t72;

    // 0x1426c5b23: sub rax, rcx
    rax = t73;

    // 0x1426c5b26: sub r12, rcx
    r12 = t74;

    // 0x1426c5b2d: mov r8, r11
    r8 = v6522;

    // 0x1426c5b30: add rbx, rax
    rbx = v6579;

    // 0x1426c5b33: sub r12, rax
    r12 = v6597;

    // 0x1426c5b3a: add r12, rbx
    r12 = v6611;

    // 0x1426c5b3d: mov rcx, r12
    rcx = v6631;

    // 0x1426c5b40: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1426c5b47: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6315;

    // 0x1426c5b54: mov r11, qword ptr [rbp - 0x50]
    r11 = v2941;

    // 0x1426c5b5c: mov rcx, qword ptr [rbp - 8]
    rcx = v6461;

    // 0x1426c5b60: add rcx, rsi
    rcx = v6505;

    // 0x1426c5b63: sub r10, rcx
    r10 = v6669;

    // 0x1426c5b69: mov rax, rcx
    rax = v6691;

    // 0x1426c5b6c: sub rax, r11
    rax = v6699;

    // 0x1426c5b6f: add rax, qword ptr [rbp - 0x28]
    rax = v5502;

    // 0x1426c5b73: add rsi, qword ptr [rbp - 0x30]
    rsi = v6476;

    // 0x1426c5b7b: sub rax, r10
    rax = v6709;

    // 0x1426c5b7e: sub rcx, r10
    rcx = v6691;

    // 0x1426c5b81: add rsi, r10
    rsi = v6725;

    // 0x1426c5b84: mov r10, r8
    r10 = v6609;

    // 0x1426c5b8b: sub rcx, rax
    rcx = v6737;

    // 0x1426c5b8e: add rsi, rax
    rsi = v6755;

    // 0x1426c5b95: add rsi, rcx
    rsi = v6775;

    // 0x1426c5bc5: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3337;

    // 0x1426c5bcc: mov rsi, r8
    rsi = v6819;

    // 0x1426c5bcf: imul rsi, rax
    rsi = t75;

    // 0x1426c5bd3: add rcx, rsi
    rcx = t76;

    // 0x1426c5be0: imul rsi, r8
    rsi = t77;

    // 0x1426c5be7: imul rax, r8
    rax = t78;

    // 0x1426c5beb: mov r8, qword ptr [rbp - 0x18]
    r8 = v5584;

    // 0x1426c5bef: imul rcx, r8
    rcx = v6827;

    // 0x1426c5bf3: add rsi, rcx
    rsi = t79;

    // 0x1426c5bf6: sub rax, rcx
    rax = t80;

    // 0x1426c5bf9: imul rdx, rax
    rdx = v6866;

    // 0x1426c5bfd: add rdx, rsi
    rdx = t81;

    // 0x1426c5c08: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5756;

    // 0x1426c5c20: sub r15, rdi
    r15 = t82;

    // 0x1426c5c23: sub r15, rax
    r15 = v6921;

    // 0x1426c5c30: add rcx, r15
    rcx = t83;

    // 0x1426c5c37: add rdi, rax
    rdi = v6947;

    // 0x1426c5c4b: add rax, rcx
    rax = v6965;

    // 0x1426c5c60: imul rax, r8
    rax = v6996;

    // 0x1426c5c64: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6550;

    // 0x1426c5c7c: sub rdx, rcx
    rdx = v7004;

    // 0x1426c5c9a: add rax, rcx
    rax = v7056;

    // 0x1426c5c9d: add rax, rdx
    rax = v7064;

    // 0x1426c5cb7: pop rbp
    rbp = v2057;

    // 0x1428f56e3: mov rbp, rsp
    rbp = v7111;

    // 0x1428f56ed: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1428f56f6: mov rdi, qword ptr [r12 + 0x198]
    rdi = v6977;

    // 0x1428f5708: mov rcx, rsi
    rcx = v7133;

    // 0x1428f570b: and rcx, rax
    rcx = t84;

    // 0x1428f570e: lea rdx, [rsi + 0x1240]
    rdx = t85;

    // 0x1428f5715: and rdx, rax
    rdx = t86;

    // 0x1428f5718: mov rax, rsi
    rax = v7133;

    // 0x1428f571b: shr rax, 0x26
    rax = t87;

    // 0x1428f5722: adc eax, 0
    rax = t88;

    // 0x1428f5725: shl rax, 0x26
    rax = t89;

    // 0x1428f5729: or rax, rdx
    rax = t90;

    // 0x1428f574d: mov rcx, rdi
    rcx = v7146;

    // 0x1428f5754: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1428f5770: mov r11, rcx
    r11 = v7239;

    // 0x1428f5773: mov rcx, rdi
    rcx = v7245;

    // 0x1428f5779: mov rsi, rcx
    rsi = v7260;

    // 0x1428f579a: add rdx, r8
    rdx = v7292;

    // 0x1428f57aa: mov rbx, r11
    rbx = v7256;

    // 0x1428f57bd: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1428f57d0: add rsi, r8
    rsi = v7365;

    // 0x1428f57e4: mov r9, r11
    r9 = v7348;

    // 0x1428f5802: add r8, rdi
    r8 = v7245;

    // 0x1428f5805: sub rdi, rax
    rdi = t91;

    // 0x1428f5824: mov r10, qword ptr [r12 + 0xf0]
    r10 = v6779;

    // 0x1428f583d: mov r9, r10
    r9 = v7494;

    // 0x1428f5840: mov r13, r10
    r13 = v7494;

    // 0x1428f585b: or r11, r9
    r11 = v7509;

    // 0x1428f5860: mov r15, r10
    r15 = v7494;

    // 0x1428f5867: mov r10, r12
    r10 = v6641;

    // 0x1428f588b: or r9, r15
    r9 = v7613;

    // 0x1428f588e: mov r11, r13
    r11 = v7518;

    // 0x1428f58a5: btr r9, 0x3f
    r9 = v7634;

    // 0x1428f58aa: or r9, rcx
    r9 = v7677;

    // 0x1428f58b7: mov rbx, r13
    rbx = v7518;

    // 0x1428f58ba: xor rbx, r11
    rbx = v7686;

    // 0x1428f58c1: mov rcx, rbx
    rcx = v7697;

    // 0x1428f58c8: mov r14, rbx
    r14 = v7697;

    // 0x1428f58d5: mov r15, r14
    r15 = v7726;

    // 0x1428f58e2: mov r12, r13
    r12 = v7518;

    // 0x1428f58e5: xor r12, r14
    r12 = v7735;

    // 0x1428f58ec: mov rcx, r12
    rcx = v7746;

    // 0x1428f58f3: mov rbx, r12
    rbx = v7746;

    // 0x1428f5915: mov r14, r13
    r14 = v7518;

    // 0x1428f591f: xor r14, r11
    r14 = v7797;

    // 0x1428f5926: mov rcx, r14
    rcx = v7819;

    // 0x1428f592d: mov r12, r14
    r12 = v7819;

    // 0x1428f595f: mov r11, r9
    r11 = v7679;

    // 0x1428f5967: or r14, rcx
    r14 = v7850;

    // 0x1428f5977: mov r12, r13
    r12 = v7518;

    // 0x1428f597a: xor r12, r14
    r12 = v7921;

    // 0x1428f5981: mov rcx, r12
    rcx = v7932;

    // 0x1428f5988: mov r13, r12
    r13 = v7932;

    // 0x1428f59ad: mov rcx, qword ptr [r10]
    rcx = v6643;

    // 0x1428f59b7: mov rcx, qword ptr [r10 + 8]
    rcx = v6639;

    // 0x1428f59c2: mov rcx, qword ptr [r10 + 0x30]
    rcx = v2050;

    // 0x1428f59cd: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v2051;

    // 0x1428f59db: mov rcx, qword ptr [r10 + 0x150]
    rcx = v2403;

    // 0x1428f59e9: mov rcx, qword ptr [r10 + 0x170]
    rcx = v6878;

    // 0x1428f5a41: imul rax, rcx
    rax = v8145;

    // 0x1428f5a48: mov r9, qword ptr [rbp - 0x10]
    r9 = v7481;

    // 0x1428f5a5f: mov r10, qword ptr [rbp - 0x20]
    r10 = v7328;

    // 0x1428f5a98: sub rax, rcx
    rax = v8224;

    // 0x1428f5aa8: mov r14, qword ptr [rbp - 0x30]
    r14 = v7348;

    // 0x1428f5aaf: add rdx, rcx
    rdx = v8252;

    // 0x1428f5ab6: add rdx, rsi
    rdx = v8260;

    // 0x1428f5aee: mov r9, rbx
    r9 = v8171;

    // 0x1428f5af1: xor r9, r8
    r9 = v8325;

    // 0x1428f5af8: mov rcx, r9
    rcx = v8336;

    // 0x1428f5aff: mov rdi, r9
    rdi = v8336;

    // 0x1428f5b16: mov r11, rbx
    r11 = v8171;

    // 0x1428f5b19: xor r11, r9
    r11 = v8372;

    // 0x1428f5b20: mov rcx, r11
    rcx = v8383;

    // 0x1428f5b27: mov r13, r11
    r13 = v8383;

    // 0x1428f5b49: mov r9, rbx
    r9 = v8171;

    // 0x1428f5b4c: xor r9, r8
    r9 = v8434;

    // 0x1428f5b53: mov rcx, r9
    rcx = v8445;

    // 0x1428f5b5a: mov r11, r9
    r11 = v8445;

    // 0x1428f5b97: or r9, rcx
    r9 = v8476;

    // 0x1428f5baf: mov r11, rbx
    r11 = v8171;

    // 0x1428f5bb2: mov r12, rbx
    r12 = v8171;

    // 0x1428f5bbc: xor r11, r9
    r11 = v8546;

    // 0x1428f5bc3: mov rcx, r11
    rcx = v8570;

    // 0x1428f5bca: mov rbx, r11
    rbx = v8570;

    // 0x1428f5c0c: imul rsi, r15
    rsi = v8317;

    // 0x1428f5c13: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7241;

    // 0x1428f5c2b: sub rax, rcx
    rax = v8698;

    // 0x1428f5c3e: add r8, rcx
    r8 = v8724;

    // 0x1428f5c41: mov r9, qword ptr [rbp - 0x10]
    r9 = v7481;

    // 0x1428f5c49: add r8, rsi
    r8 = v8732;

    // 0x1428f5c8a: sub rax, rsi
    rax = v8803;

    // 0x1428f5ca1: add rcx, rsi
    rcx = v8829;

    // 0x1428f5cb5: add r10, rdi
    r10 = v8847;

    // 0x1428f5cc2: mov rax, qword ptr [rbp - 0x40]
    rax = v8093;

    // 0x1428f5cc6: mov r9, rax
    r9 = v8869;

    // 0x1428f5cc9: xor r9, rdi
    r9 = v8867;

    // 0x1428f5cd0: mov rcx, r9
    rcx = v8880;

    // 0x1428f5cd7: mov rsi, r9
    rsi = v8880;

    // 0x1428f5ceb: mov rbx, rax
    rbx = v8869;

    // 0x1428f5cee: mov r14, rax
    r14 = v8869;

    // 0x1428f5cf1: xor rbx, r11
    rbx = v8909;

    // 0x1428f5cf8: mov rcx, rbx
    rcx = v8922;

    // 0x1428f5cff: mov rax, rbx
    rax = v8922;

    // 0x1428f5d21: mov r11, r14
    r11 = v8913;

    // 0x1428f5d24: xor r11, r9
    r11 = v8973;

    // 0x1428f5d2b: mov rcx, r11
    rcx = v8984;

    // 0x1428f5d32: mov rdi, r11
    rdi = v8984;

    // 0x1428f5d50: mov r11, r14
    r11 = v8913;

    // 0x1428f5d53: xor r11, r9
    r11 = v9031;

    // 0x1428f5d5a: mov rcx, r11
    rcx = v9042;

    // 0x1428f5d61: mov rbx, r11
    rbx = v9042;

    // 0x1428f5db8: mov r11, r14
    r11 = v8913;

    // 0x1428f5dbb: xor r11, r9
    r11 = v9151;

    // 0x1428f5dc2: mov rcx, r11
    rcx = v9162;

    // 0x1428f5dc9: mov r14, r11
    r14 = v9162;

    // 0x1428f5def: mov r11, rax
    r11 = v9226;

    // 0x1428f5dfc: mov r9, r12
    r9 = v8550;

    // 0x1428f5dff: xor r9, rsi
    r9 = v9230;

    // 0x1428f5e06: mov rcx, r9
    rcx = v9241;

    // 0x1428f5e0d: mov rax, r9
    rax = v9241;

    // 0x1428f5e36: mov rcx, rax
    rcx = v9303;

    // 0x1428f5e44: mov rax, qword ptr [rbp - 0x20]
    rax = v7328;

    // 0x1428f5e48: mov r12, qword ptr [rbp - 0x18]
    r12 = v7241;

    // 0x1428f5e5d: sub rdx, rdi
    rdx = v9349;

    // 0x1428f5e64: add rdx, rdi
    rdx = v9323;

    // 0x1428f5e67: sub rcx, rdx
    rcx = v9310;

    // 0x1428f5e81: mov rax, r14
    rax = v9272;

    // 0x1428f5e84: mov rbx, r14
    rbx = v9272;

    // 0x1428f5e87: xor rbx, r9
    rbx = v9389;

    // 0x1428f5e8e: mov rcx, rbx
    rcx = v9402;

    // 0x1428f5e95: mov rdi, rbx
    rdi = v9402;

    // 0x1428f5ea9: mov rsi, rax
    rsi = v9391;

    // 0x1428f5eac: mov r11, rax
    r11 = v9391;

    // 0x1428f5eaf: xor rsi, r14
    rsi = v9431;

    // 0x1428f5eb6: mov rcx, rsi
    rcx = v9444;

    // 0x1428f5ebd: mov rax, rsi
    rax = v9444;

    // 0x1428f5eef: mov r9, r11
    r9 = v9435;

    // 0x1428f5ef2: xor r9, rdi
    r9 = v9511;

    // 0x1428f5ef9: mov rcx, r9
    rcx = v9522;

    // 0x1428f5f00: mov rbx, r9
    rbx = v9522;

    // 0x1428f5f21: mov r14, r12
    r14 = v9329;

    // 0x1428f5f43: mov rdi, r11
    rdi = v9435;

    // 0x1428f5f46: xor rdi, rsi
    rdi = v9611;

    // 0x1428f5f4d: mov rcx, rdi
    rcx = v9633;

    // 0x1428f5f54: mov r9, rdi
    r9 = v9633;

    // 0x1428f5f73: mov rdi, r12
    rdi = v9329;

    // 0x1428f5f98: mov r9, rsi
    r9 = v9718;

    // 0x1428f5fa9: mov rdi, r11
    rdi = v9435;

    // 0x1428f5fac: xor rdi, rsi
    rdi = v9738;

    // 0x1428f5fb3: mov rcx, rdi
    rcx = v9749;

    // 0x1428f5fba: mov r8, rdi
    r8 = v9749;

    // 0x1428f5fd5: add r13, rdx
    r13 = v9363;

    // 0x1428f5fd8: mov rax, r8
    rax = v9789;

    // 0x1428f5fdb: sub rax, r13
    rax = v9815;

    // 0x1428f5ff5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7518;

    // 0x1428f5ffc: xor rdx, rax
    rdx = v9835;

    // 0x1428f6003: mov rcx, rdx
    rcx = v9846;

    // 0x1428f600a: mov r8, rdx
    r8 = v9846;

    // 0x1428f6023: mov r14, qword ptr [rbp - 0x10]
    r14 = v7481;

    // 0x1428f603b: sub rdi, r10
    rdi = v9910;

    // 0x1428f6049: sub r8, r13
    r8 = v9886;

    // 0x1428f604c: sub r8, r11
    r8 = v9937;

    // 0x1428f604f: sub r8, rdi
    r8 = v9945;

    // 0x1428f6069: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7133;

    // 0x1428f606d: mov r15, rdx
    r15 = v9973;

    // 0x1428f6070: xor r15, r8
    r15 = t92;

    // 0x1428f6073: imul r15, r8
    r15 = t93;

    // 0x1428f6077: mov rcx, r15
    rcx = v9984;

    // 0x1428f607a: shr rcx, 0x3c
    rcx = t94;

    // 0x1428f607e: mov rbx, r15
    rbx = v9984;

    // 0x1428f6081: shr rbx, 0x20
    rbx = t95;

    // 0x1428f6085: shr rbx, cl
    rbx = t96;

    // 0x1428f6092: mov rax, rdx
    rax = v9973;

    // 0x1428f6095: mov r12, rdx
    r12 = v9973;

    // 0x1428f6098: xor rax, rsi
    rax = t97;

    // 0x1428f609b: imul rax, rsi
    rax = t98;

    // 0x1428f609f: mov rcx, rax
    rcx = v10026;

    // 0x1428f60a2: shr rcx, 0x3c
    rcx = t99;

    // 0x1428f60a6: mov rdx, rax
    rdx = v10026;

    // 0x1428f60a9: shr rdx, 0x20
    rdx = t100;

    // 0x1428f60ad: shr rdx, cl
    rdx = t101;

    // 0x1428f60b0: xor rbx, r15
    rbx = t102;

    // 0x1428f60b3: imul rbx, r8
    rbx = t103;

    // 0x1428f60b7: xor rdx, rax
    rdx = t104;

    // 0x1428f60ba: imul rdx, rsi
    rdx = t105;

    // 0x1428f60be: mov rax, qword ptr [rbp - 0x38]
    rax = v8125;

    // 0x1428f60c2: mov rcx, r14
    rcx = v9897;

    // 0x1428f60cf: xor rbx, rdx
    rbx = t106;

    // 0x1428f60e2: sete r8b
    r8 = t107;

    // 0x1428f60f3: mov rsi, r12
    rsi = v10017;

    // 0x1428f60f6: xor rsi, rax
    rsi = t108;

    // 0x1428f60f9: imul rsi, rax
    rsi = t109;

    // 0x1428f60fd: mov rcx, rsi
    rcx = v10147;

    // 0x1428f6100: shr rcx, 0x3c
    rcx = t110;

    // 0x1428f6104: mov rbx, rsi
    rbx = v10147;

    // 0x1428f6107: shr rbx, 0x20
    rbx = t111;

    // 0x1428f610b: shr rbx, cl
    rbx = t112;

    // 0x1428f610e: xor rbx, rsi
    rbx = t113;

    // 0x1428f6111: imul rbx, rax
    rbx = t114;

    // 0x1428f6115: xor rbx, rdx
    rbx = t115;

    // 0x1428f6128: sete r15b
    r15 = t116;

    // 0x1428f6136: mov rbx, r12
    rbx = v10017;

    // 0x1428f6139: xor rbx, rax
    rbx = t117;

    // 0x1428f613c: imul rbx, rax
    rbx = t118;

    // 0x1428f6140: mov rcx, rbx
    rcx = v10224;

    // 0x1428f6143: shr rcx, 0x3c
    rcx = t119;

    // 0x1428f6147: mov rsi, rbx
    rsi = v10224;

    // 0x1428f614a: shr rsi, 0x20
    rsi = t120;

    // 0x1428f614e: shr rsi, cl
    rsi = t121;

    // 0x1428f6151: xor rsi, rbx
    rsi = t122;

    // 0x1428f6154: imul rsi, rax
    rsi = t123;

    // 0x1428f6158: xor rsi, rdx
    rsi = t124;

    // 0x1428f616d: sete al
    rax = t125;

    // 0x1428f6170: and eax, r15d
    rax = t126;

    // 0x1428f6176: mov rbx, rax
    rbx = v10293;

    // 0x1428f6183: mov rsi, r12
    rsi = v10017;

    // 0x1428f6186: xor rsi, rax
    rsi = t127;

    // 0x1428f6189: imul rsi, rax
    rsi = t128;

    // 0x1428f618d: mov rcx, rsi
    rcx = v10313;

    // 0x1428f6190: shr rcx, 0x3c
    rcx = t129;

    // 0x1428f6194: mov r8, rsi
    r8 = v10313;

    // 0x1428f6197: shr r8, 0x20
    r8 = t130;

    // 0x1428f619b: shr r8, cl
    r8 = t131;

    // 0x1428f619e: xor r8, rsi
    r8 = t132;

    // 0x1428f61a1: imul r8, rax
    r8 = t133;

    // 0x1428f61a5: xor r8, rdx
    r8 = t134;

    // 0x1428f61af: mov rax, r8
    rax = v10353;

    // 0x1428f61b2: sub rax, r13
    rax = v10371;

    // 0x1428f61b5: sub rax, r11
    rax = v10373;

    // 0x1428f61b8: sub rax, rdi
    rax = v10381;

    // 0x1428f61bb: sub rax, r9
    rax = v10389;

    // 0x1428f61c8: add rsi, rax
    rsi = t135;

    // 0x1428f61cb: add r10, qword ptr [rbp - 0x98]
    r10 = v8000;

    // 0x1428f61d2: add r10, rdi
    r10 = v10415;

    // 0x1428f61d5: add r10, r9
    r10 = v10423;

    // 0x1428f61e5: mov rdi, rax
    rdi = v10441;

    // 0x1428f61ec: mov r12, rbx
    r12 = v10300;

    // 0x1428f61ef: mov r15, qword ptr [rbp - 0x20]
    r15 = v7328;

    // 0x1428f61fc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8093;

    // 0x1428f6203: add rdi, rsi
    rdi = v10449;

    // 0x1428f6224: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v8013;

    // 0x1428f622b: sub rdi, rdx
    rdi = v10523;

    // 0x1428f622e: mov r10, qword ptr [rbp - 0x60]
    r10 = v9274;

    // 0x1428f6232: mov rcx, r10
    rcx = v10533;

    // 0x1428f6239: add rdx, rcx
    rdx = v10537;

    // 0x1428f623c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7348;

    // 0x1428f6240: sub rsi, rdx
    rsi = v10549;

    // 0x1428f6246: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9331;

    // 0x1428f624e: add rcx, rax
    rcx = v10569;

    // 0x1428f6251: sub rdi, rcx
    rdi = v10525;

    // 0x1428f6254: mov r11, qword ptr [rbp - 0x50]
    r11 = v9435;

    // 0x1428f6258: mov rcx, r11
    rcx = v10589;

    // 0x1428f625b: sub rcx, rdx
    rcx = v10591;

    // 0x1428f625e: sub rcx, rax
    rcx = v10593;

    // 0x1428f6261: add rax, rdx
    rax = v10541;

    // 0x1428f6264: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9580;

    // 0x1428f6268: mov r9, qword ptr [rbp - 0x58]
    r9 = v9718;

    // 0x1428f626c: or rbx, r9
    rbx = v10619;

    // 0x1428f626f: mov rdx, rbx
    rdx = v10621;

    // 0x1428f6272: mov r13, rbx
    r13 = v10621;

    // 0x1428f627d: sub rcx, rdx
    rcx = v10601;

    // 0x1428f6280: sub rdi, rdx
    rdi = v10581;

    // 0x1428f6283: add rax, rdx
    rax = v10643;

    // 0x1428f6286: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10081;

    // 0x1428f628a: or rdx, qword ptr [rbp - 0x28]
    rdx = v9920;

    // 0x1428f6292: mov rbx, rdx
    rbx = v10673;

    // 0x1428f6299: sub rdi, rcx
    rdi = v10655;

    // 0x1428f629c: add rax, rcx
    rax = v10680;

    // 0x1428f62a7: add rax, rdi
    rax = v10724;

    // 0x1428f62aa: mov r14, qword ptr [rbp - 0xe0]
    r14 = v8026;

    // 0x1428f62b1: sub r14, r11
    r14 = v10736;

    // 0x1428f62b4: mov rcx, rsi
    rcx = v10567;

    // 0x1428f62b7: or rcx, r10
    rcx = v10533;

    // 0x1428f62ba: or rcx, r13
    rcx = v10630;

    // 0x1428f62c1: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8052;

    // 0x1428f62c8: sub rdx, r11
    rdx = v10766;

    // 0x1428f62cb: sub rdx, rcx
    rdx = v10768;

    // 0x1428f62ce: sub r14, rcx
    r14 = v10738;

    // 0x1428f62d1: add rcx, r11
    rcx = v10589;

    // 0x1428f62d8: add rcx, rdx
    rcx = v10800;

    // 0x1428f62db: sub r14, rdx
    r14 = v10784;

    // 0x1428f62e2: add r14, rcx
    r14 = v10804;

    // 0x1428f62ea: mov r13, qword ptr [rbp - 0x78]
    r13 = v7133;

    // 0x1428f62ee: mov r10, r13
    r10 = v10836;

    // 0x1428f62f1: sub r10, r11
    r10 = v10838;

    // 0x1428f62f4: mov r8, r11
    r8 = v10589;

    // 0x1428f62fc: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8626;

    // 0x1428f6303: or rdx, qword ptr [rbp - 0xc8]
    rdx = v8526;

    // 0x1428f630a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7584;

    // 0x1428f630e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10485;

    // 0x1428f6320: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8171;

    // 0x1428f633c: imul r15, r10
    r15 = v10840;

    // 0x1428f63b3: mov rbx, r13
    rbx = v10836;

    // 0x1428f63b6: and rbx, rax
    rbx = t136;

    // 0x1428f63b9: lea r13, [r15 + r8]
    r13 = v10942;

    // 0x1428f63bd: sub rbx, r13
    rbx = t137;

    // 0x1428f63ca: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7518;

    // 0x1428f63d1: mov r9, rdx
    r9 = v11181;

    // 0x1428f63d4: xor r9, rax
    r9 = v11179;

    // 0x1428f63db: mov rcx, r9
    rcx = v11192;

    // 0x1428f63e2: mov rsi, r9
    rsi = v11192;

    // 0x1428f63f0: add rbx, rcx
    rbx = v11171;

    // 0x1428f6404: mov rax, rdx
    rax = v11181;

    // 0x1428f6426: add rdi, r12
    rdi = v11261;

    // 0x1428f6429: add r12, rdx
    r12 = v11261;

    // 0x1428f6436: xor rax, r11
    rax = v11285;

    // 0x1428f643d: mov rcx, rax
    rcx = v11294;

    // 0x1428f6444: mov r9, rax
    r9 = v11294;

    // 0x1428f6465: mov r14, qword ptr [rbp - 0x28]
    r14 = v9920;

    // 0x1428f646d: sub rax, r13
    rax = t138;

    // 0x1428f6470: sub rax, rbx
    rax = v11356;

    // 0x1428f647d: add rcx, rax
    rcx = t139;

    // 0x1428f6480: lea rax, [rbx + r13]
    rax = v11169;

    // 0x1428f6484: add rbx, r15
    rbx = v10942;

    // 0x1428f6487: sub r10, rbx
    r10 = t140;

    // 0x1428f648a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10081;

    // 0x1428f6492: add rax, rcx
    rax = v11382;

    // 0x1428f6495: sub r10, rcx
    r10 = v11392;

    // 0x1428f6498: mov r11, qword ptr [rbp - 0x48]
    r11 = v10455;

    // 0x1428f64a0: add r10, rax
    r10 = v11406;

    // 0x1428f64a3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7584;

    // 0x1428f64ab: mov r9, qword ptr [rbp - 0x40]
    r9 = v8093;

    // 0x1428f64af: mov rax, r9
    rax = v11449;

    // 0x1428f64d4: or r9, rax
    r9 = v11496;

    // 0x1428f64d7: mov r13, qword ptr [rbp - 0x68]
    r13 = v9331;

    // 0x1428f64db: or r14, r13
    r14 = v11510;

    // 0x1428f64de: or r14, r11
    r14 = v11422;

    // 0x1428f64e1: or r14, rbx
    r14 = v11400;

    // 0x1428f64e4: mov rax, qword ptr [rbp - 0xf0]
    rax = v8039;

    // 0x1428f64eb: sub rax, r9
    rax = v11533;

    // 0x1428f64ee: or r14, qword ptr [rbp - 0x10]
    r14 = v10621;

    // 0x1428f64f2: mov r15, qword ptr [rbp - 0x60]
    r15 = v9274;

    // 0x1428f64fa: sub r12, rdi
    r12 = v11277;

    // 0x1428f6501: or r14, r15
    r14 = v11550;

    // 0x1428f6508: add rax, r9
    rax = v11503;

    // 0x1428f6512: add rdi, r8
    rdi = v11252;

    // 0x1428f6522: add rax, r12
    rax = v11608;

    // 0x1428f652c: mov rax, qword ptr [rbp - 0x90]
    rax = v8052;

    // 0x1428f6533: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8078;

    // 0x1428f653a: sub rax, rcx
    rax = v11635;

    // 0x1428f6541: add rax, rcx
    rax = v11637;

    // 0x1428f654b: mov r12, rdx
    r12 = v11436;

    // 0x1428f6558: mov r10, qword ptr [rbp - 0x50]
    r10 = v9435;

    // 0x1428f655f: add rax, rax
    rax = v11676;

    // 0x1428f656c: add rcx, r10
    rcx = v11691;

    // 0x1428f656f: mov rsi, rcx
    rsi = v11693;

    // 0x1428f6572: sub rcx, rax
    rcx = v11693;

    // 0x1428f6575: mov rbx, qword ptr [rbp - 0x108]
    rbx = v8065;

    // 0x1428f657c: mov rdx, rbx
    rdx = v11711;

    // 0x1428f657f: mov r11, qword ptr [rbp - 0x100]
    r11 = v8108;

    // 0x1428f6586: sub rdx, r11
    rdx = v11713;

    // 0x1428f6589: mov rax, r15
    rax = v11550;

    // 0x1428f6590: add r11, rax
    r11 = v11727;

    // 0x1428f65a0: mov r9, r10
    r9 = v11674;

    // 0x1428f65b2: mov r14, r10
    r14 = v11764;

    // 0x1428f65b5: mov r10, rsi
    r10 = v11741;

    // 0x1428f65db: sub rcx, r11
    rcx = v11798;

    // 0x1428f65e5: add rax, rcx
    rax = v11852;

    // 0x1428f65e8: sub rdx, rax
    rdx = v11717;

    // 0x1428f65eb: mov rsi, rbx
    rsi = v11711;

    // 0x1428f65f5: and rsi, rax
    rsi = t141;

    // 0x1428f65f8: mov rax, qword ptr [rbp - 0x20]
    rax = v7328;

    // 0x1428f6603: sub rsi, r11
    rsi = v11876;

    // 0x1428f6606: add rsi, rax
    rsi = t142;

    // 0x1428f6609: mov rax, qword ptr [rbp - 0x10]
    rax = v10621;

    // 0x1428f6611: sub rsi, rax
    rsi = v11910;

    // 0x1428f6614: sub rsi, rcx
    rsi = v11924;

    // 0x1428f6617: add rcx, r11
    rcx = v11731;

    // 0x1428f661a: sub rdx, rax
    rdx = v11864;

    // 0x1428f661d: add rcx, rax
    rcx = v11920;

    // 0x1428f6620: mov r10, qword ptr [rbp - 0x30]
    r10 = v10673;

    // 0x1428f6628: sub rdx, rsi
    rdx = v11948;

    // 0x1428f662b: add rcx, rsi
    rcx = v11966;

    // 0x1428f662e: mov r11, qword ptr [rbp - 0x48]
    r11 = v10455;

    // 0x1428f6636: add rcx, rdx
    rcx = v11988;

    // 0x1428f6641: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9107;

    // 0x1428f6648: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9303;

    // 0x1428f665f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9580;

    // 0x1428f6667: add rax, rcx
    rax = v12011;

    // 0x1428f666a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9789;

    // 0x1428f6681: mov r9, qword ptr [rbp - 0x58]
    r9 = v9718;

    // 0x1428f6689: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10353;

    // 0x1428f6690: sub rdx, rax
    rdx = t143;

    // 0x1428f6693: sub rdx, rcx
    rdx = v12075;

    // 0x1428f6696: mov rsi, rdx
    rsi = v12083;

    // 0x1428f66a3: add rdx, rsi
    rdx = t144;

    // 0x1428f66ad: add rax, rcx
    rax = v12103;

    // 0x1428f66c1: add rcx, rdx
    rcx = v12121;

    // 0x1428f66e4: add rax, rdx
    rax = v12158;

    // 0x1428f66eb: sub rdx, rax
    rdx = v12154;

    // 0x1428f66f8: add rsi, rdx
    rsi = v12180;

    // 0x1428f6709: mov rcx, r15
    rcx = v11550;

    // 0x1428f6710: sub rdx, rsi
    rdx = v12172;

    // 0x1428f6713: add rdi, rdx
    rdi = v12194;

    // 0x1428f671a: sub rdx, rdi
    rdx = v12202;

    // 0x1428f6727: add r8, rdx
    r8 = v12230;

    // 0x1428f672e: sub rdx, r8
    rdx = v12222;

    // 0x1428f673b: add r9, rdx
    r9 = v12252;

    // 0x1428f6742: add rcx, qword ptr [rbp - 0xa0]
    rcx = v7243;

    // 0x1428f6749: add rcx, rax
    rcx = v12266;

    // 0x1428f674c: add rcx, rsi
    rcx = v12274;

    // 0x1428f674f: add rcx, rdi
    rcx = v12282;

    // 0x1428f6752: add rcx, r8
    rcx = v12290;

    // 0x1428f6755: add rcx, r9
    rcx = v12298;

    // 0x1428f6770: pop rbp
    rbp = v7106;

    // 0x1403d3ecf: mov rsp, r12
    rsp = v11670;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10728;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10824;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11428;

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
    r9 = v11579;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11616;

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
    rbx = v11651;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11992;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12364;

    // 0x14014ff7b: mov rax, rcx
    rax = v12358;

    // 0x14014ff88: mov r10, rsi
    r10 = v12492;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12500;

    // 0x14014ff96: mov rcx, r10
    rcx = v12500;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12414;

    // 0x14014ffa3: xor rbx, r10
    rbx = v12522;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v12538;

    // 0x14014ffb1: or rax, r9
    rax = v12388;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v12587;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v12589;

    // 0x140150003: sub r9, rdx
    r9 = v12609;

    // 0x140150006: mov rdx, rax
    rdx = v12556;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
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
    *(uint8_t*)0x7fff001fee77 = t152;
    *(uint8_t*)0x7fff001fee76 = t153;
    *(uint8_t*)0x7fff001fee75 = t154;
    *(uint8_t*)0x7fff001fee74 = t155;
    *(uint8_t*)0x7fff001fee73 = t156;
    *(uint8_t*)0x7fff001fee72 = t157;
    *(uint8_t*)0x7fff001fee71 = t158;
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
    *(uint8_t*)0x7fff001fee97 = t159;
    *(uint8_t*)0x7fff001fee96 = t160;
    *(uint8_t*)0x7fff001fee95 = t161;
    *(uint8_t*)0x7fff001fee94 = t162;
    *(uint8_t*)0x7fff001fee93 = t163;
    *(uint8_t*)0x7fff001fee92 = t164;
    *(uint8_t*)0x7fff001fee91 = t165;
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
    *(uint8_t*)0x7fff001feecf = t166;
    *(uint8_t*)0x7fff001feece = t167;
    *(uint8_t*)0x7fff001feecd = t168;
    *(uint8_t*)0x7fff001feecc = t169;
    *(uint8_t*)0x7fff001feecb = t170;
    *(uint8_t*)0x7fff001feeca = t171;
    *(uint8_t*)0x7fff001feec9 = t172;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t173;
    *(uint8_t*)0x7fff001fee26 = t174;
    *(uint8_t*)0x7fff001fee25 = t175;
    *(uint8_t*)0x7fff001fee24 = t176;
    *(uint8_t*)0x7fff001fee23 = t177;
    *(uint8_t*)0x7fff001fee22 = t178;
    *(uint8_t*)0x7fff001fee21 = t179;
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
    *(uint8_t*)0x7fff001fef2f = t180;
    *(uint8_t*)0x7fff001fef2e = t181;
    *(uint8_t*)0x7fff001fef2d = t182;
    *(uint8_t*)0x7fff001fef2c = t183;
    *(uint8_t*)0x7fff001fef2b = t184;
    *(uint8_t*)0x7fff001fef2a = t185;
    *(uint8_t*)0x7fff001fef29 = t186;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t187;
    *(uint8_t*)0x7fff001fef3e = t188;
    *(uint8_t*)0x7fff001fef3d = t189;
    *(uint8_t*)0x7fff001fef3c = t190;
    *(uint8_t*)0x7fff001fef3b = t191;
    *(uint8_t*)0x7fff001fef3a = t192;
    *(uint8_t*)0x7fff001fef39 = t193;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t194;
    *(uint8_t*)0x7fff001fef46 = t195;
    *(uint8_t*)0x7fff001fef45 = t196;
    *(uint8_t*)0x7fff001fef44 = t197;
    *(uint8_t*)0x7fff001fef43 = t198;
    *(uint8_t*)0x7fff001fef42 = t199;
    *(uint8_t*)0x7fff001fef41 = t200;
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
    *(uint8_t*)0x7fff001fef67 = t201;
    *(uint8_t*)0x7fff001fef66 = t202;
    *(uint8_t*)0x7fff001fef65 = t203;
    *(uint8_t*)0x7fff001fef64 = t204;
    *(uint8_t*)0x7fff001fef63 = t205;
    *(uint8_t*)0x7fff001fef62 = t206;
    *(uint8_t*)0x7fff001fef61 = t207;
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
    *(uint8_t*)0x7fff001fef97 = t208;
    *(uint8_t*)0x7fff001fef96 = t209;
    *(uint8_t*)0x7fff001fef95 = t210;
    *(uint8_t*)0x7fff001fef94 = t211;
    *(uint8_t*)0x7fff001fef93 = t212;
    *(uint8_t*)0x7fff001fef92 = t213;
    *(uint8_t*)0x7fff001fef91 = t214;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t215;
    *(uint8_t*)0x7fff001fef9e = t216;
    *(uint8_t*)0x7fff001fef9d = t217;
    *(uint8_t*)0x7fff001fef9c = t218;
    *(uint8_t*)0x7fff001fef9b = t219;
    *(uint8_t*)0x7fff001fef9a = t220;
    *(uint8_t*)0x7fff001fef99 = t221;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t222;
    *(uint8_t*)0x7fff001fefb6 = t223;
    *(uint8_t*)0x7fff001fefb5 = t224;
    *(uint8_t*)0x7fff001fefb4 = t225;
    *(uint8_t*)0x7fff001fefb3 = t226;
    *(uint8_t*)0x7fff001fefb2 = t227;
    *(uint8_t*)0x7fff001fefb1 = t228;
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

    // 0x140495a20: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ecc22d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ecc23e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426c4f6b: push rbp
    *(uint8_t*)0x7fff001fee37 = t201;
    *(uint8_t*)0x7fff001fee36 = t202;
    *(uint8_t*)0x7fff001fee35 = t203;
    *(uint8_t*)0x7fff001fee34 = t204;
    *(uint8_t*)0x7fff001fee33 = t205;
    *(uint8_t*)0x7fff001fee32 = t206;
    *(uint8_t*)0x7fff001fee31 = t207;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426c4f7e: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1426c4fa6: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcd8cf64fcddc3e3e;

    // 0x1426c4fad: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2833;

    // 0x1426c4fc6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1df78a072f028c1c;

    // 0x1426c4fcd: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2865;

    // 0x1426c4fdb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1df78a072f028c1b;

    // 0x1426c50ba: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2941;

    // 0x1426c512d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7965cac70a65f69;

    // 0x1426c5135: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t229;
    *(uint8_t*)0x7fff001fed76 = t230;
    *(uint8_t*)0x7fff001fed75 = t231;
    *(uint8_t*)0x7fff001fed74 = t232;
    *(uint8_t*)0x7fff001fed73 = t233;
    *(uint8_t*)0x7fff001fed72 = t234;
    *(uint8_t*)0x7fff001fed71 = t235;
    *(uint64_t*)0x7fff001fed70 = v3294;

    // 0x1426c514e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3318;

    // 0x1426c5162: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t236;
    *(uint8_t*)0x7fff001fed6e = t237;
    *(uint8_t*)0x7fff001fed6d = t238;
    *(uint8_t*)0x7fff001fed6c = t239;
    *(uint8_t*)0x7fff001fed6b = t240;
    *(uint8_t*)0x7fff001fed6a = t241;
    *(uint8_t*)0x7fff001fed69 = t242;
    *(uint64_t*)0x7fff001fed68 = v3337;

    // 0x1426c5186: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3358;

    // 0x1426c5198: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t243;
    *(uint8_t*)0x7fff001fed7e = t244;
    *(uint8_t*)0x7fff001fed7d = t245;
    *(uint8_t*)0x7fff001fed7c = t246;
    *(uint8_t*)0x7fff001fed7b = t247;
    *(uint8_t*)0x7fff001fed7a = t248;
    *(uint8_t*)0x7fff001fed79 = t249;
    *(uint64_t*)0x7fff001fed78 = v3379;

    // 0x1426c51a2: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t250;
    *(uint8_t*)0x7fff001fedce = t251;
    *(uint8_t*)0x7fff001fedcd = t252;
    *(uint8_t*)0x7fff001fedcc = t253;
    *(uint8_t*)0x7fff001fedcb = t254;
    *(uint8_t*)0x7fff001fedca = t255;
    *(uint8_t*)0x7fff001fedc9 = t256;
    *(uint64_t*)0x7fff001fedc8 = v3394;

    // 0x1426c51ab: lea esi, [r10 + rax]
    *(bytes<0>*)<sym> = t257;

    // 0x1426c51b4: and esi, ecx
    *(bytes<0>*)<sym> = t258;

    // 0x1426c51b9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t259;
    *(uint8_t*)0x7fff001fed8e = t260;
    *(uint8_t*)0x7fff001fed8d = t261;
    *(uint8_t*)0x7fff001fed8c = t262;
    *(uint8_t*)0x7fff001fed8b = t263;
    *(uint8_t*)0x7fff001fed8a = t264;
    *(uint8_t*)0x7fff001fed89 = t265;
    *(uint64_t*)0x7fff001fed88 = v3316;

    // 0x1426c51c6: cmp esi, eax
    *(bytes<0>*)<sym> = t266;

    // 0x1426c51cb: add ecx, ebx
    *(bytes<0>*)<sym> = t267;

    // 0x1426c51e1: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t268;

    // 0x1426c51eb: and r8d, ebx
    *(bytes<0>*)<sym> = t269;

    // 0x1426c51ee: add r8d, eax
    *(bytes<0>*)<sym> = t270;

    // 0x1426c529f: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v3664;

    // 0x1426c52f4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426c5310: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3841;

    // 0x1426c5336: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x1426c53d8: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3957;

    // 0x1426c53fe: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v4074;

    // 0x1426c5450: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426c545d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4264;

    // 0x1426c549b: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4352;

    // 0x1426c54b7: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4389;

    // 0x1426c54c1: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3356;

    // 0x1426c5501: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x22dc865;

    // 0x1426c550a: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1839903;

    // 0x1426c5513: cmp ebx, 0x25dd613
    *(bytes<0>*)<sym> = 0xfe5dd613;

    // 0x1426c551d: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1426c552b: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x22dc866;

    // 0x1426c554e: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xff4453da;

    // 0x1426c5571: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4678;

    // 0x1426c55e7: cmp r13, r11
    *(bytes<0>*)<sym> = v4749;

    // 0x1426c55ed: cmp rsi, r11
    *(bytes<0>*)<sym> = v4780;

    // 0x1426c5601: cmp r9d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x12cecb3;

    // 0x1426c560c: cmp ebx, 0x35ab518
    *(bytes<0>*)<sym> = 0xff5ab519;

    // 0x1426c5618: cmp dword ptr [rbp - 0x28], 0x2d3134d
    *(bytes<0>*)<sym> = 0xff5ab519;

    // 0x1426c563f: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xfd4a95cf;

    // 0x1426c564c: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x14a95cf;

    // 0x1426c5669: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5059;

    // 0x1426c5685: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5113;

    // 0x1426c574a: cmp r11, rbx
    *(bytes<0>*)<sym> = v5175;

    // 0x1426c5751: cmp rcx, rbx
    *(bytes<0>*)<sym> = v5330;

    // 0x1426c5762: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426c577b: cmp rdi, rdx
    *(bytes<0>*)<sym> = v5346;

    // 0x1426c5792: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5502;

    // 0x1426c57d4: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5584;

    // 0x1426c580a: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5648;

    // 0x1426c5814: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5668;

    // 0x1426c5856: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v5756;

    // 0x1426c5953: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6043;

    // 0x1426c5995: mov qword ptr [r10 + rcx], r15
    *(uint64_t*)0x7fff001fed58 = v6024;

    // 0x1426c59b3: cmp r13, rax
    *(bytes<0>*)<sym> = t271;

    // 0x1426c5a28: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6315;

    // 0x1426c5a6b: sub qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t272;
    *(uint8_t*)0x7fff001fedce = t273;
    *(uint8_t*)0x7fff001fedcd = t274;
    *(uint8_t*)0x7fff001fedcc = t275;
    *(uint8_t*)0x7fff001fedcb = t276;
    *(uint8_t*)0x7fff001fedca = t277;
    *(uint8_t*)0x7fff001fedc9 = t278;
    *(uint64_t*)0x7fff001fedc8 = t72;

    // 0x1426c5abc: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6461;

    // 0x1426c5ac3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6476;

    // 0x1426c5aff: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6550;

    // 0x1426c5b4b: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v6643;

    // 0x1426c5b4f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
    *(uint64_t*)0x7fff001fee48 = v6639;

    // 0x1426c5b98: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v6779;

    // 0x1426c5c00: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t286;
    *(uint8_t*)0x7fff001fefb6 = t287;
    *(uint8_t*)0x7fff001fefb5 = t288;
    *(uint8_t*)0x7fff001fefb4 = t289;
    *(uint8_t*)0x7fff001fefb3 = t290;
    *(uint8_t*)0x7fff001fefb2 = t291;
    *(uint8_t*)0x7fff001fefb1 = t292;
    *(uint64_t*)0x7fff001fefb0 = v6878;

    // 0x1426c5c4e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6977;

    // 0x1428f56e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v7106;

    // 0x1428f56f2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t300;
    *(uint8_t*)0x7fff001fedbe = t301;
    *(uint8_t*)0x7fff001fedbd = t302;
    *(uint8_t*)0x7fff001fedbc = t303;
    *(uint8_t*)0x7fff001fedbb = t304;
    *(uint8_t*)0x7fff001fedba = t305;
    *(uint8_t*)0x7fff001fedb9 = t306;
    *(uint64_t*)0x7fff001fedb8 = v7133;

    // 0x1428f571f: cmp rdx, rcx
    *(bytes<0>*)<sym> = t307;

    // 0x1428f5722: adc eax, 0
    *(bytes<0>*)<sym> = t308;

    // 0x1428f5736: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe2e59b93a5a6bef5;

    // 0x1428f5739: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1428f574a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe2e59b93a5a6bef6;

    // 0x1428f5793: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v7243;

    // 0x1428f57c5: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v7348;

    // 0x1428f57e0: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x6d;
    *(uint8_t*)0x7fff001fee16 = 0xc3;
    *(uint8_t*)0x7fff001fee15 = 0x3a;
    *(uint8_t*)0x7fff001fee14 = 0xf4;
    *(uint8_t*)0x7fff001fee13 = 0x2;
    *(uint8_t*)0x7fff001fee12 = 0x9c;
    *(uint8_t*)0x7fff001fee11 = 0x1f;
    *(uint64_t*)0x7fff001fee10 = v7328;

    // 0x1428f57fa: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7241;

    // 0x1428f5819: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x992a8c67bf60ce2a;

    // 0x1428f5820: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7481;

    // 0x1428f584d: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x2;

    // 0x1428f5870: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f5895: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f5918: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7518;

    // 0x1428f594e: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v7775;

    // 0x1428f59a6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f59a9: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v7584;

    // 0x1428f59b0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xf9;
    *(uint8_t*)0x7fff001fed9e = 0xf4;
    *(uint8_t*)0x7fff001fed9d = 0x9f;
    *(uint8_t*)0x7fff001fed9c = 0xfe;
    *(uint8_t*)0x7fff001fed9b = 0x96;
    *(uint8_t*)0x7fff001fed9a = 0x70;
    *(uint8_t*)0x7fff001fed99 = 0x39;
    *(uint64_t*)0x7fff001fed98 = v8000;

    // 0x1428f59bb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t309;
    *(uint8_t*)0x7fff001fed66 = t310;
    *(uint8_t*)0x7fff001fed65 = t311;
    *(uint8_t*)0x7fff001fed64 = t312;
    *(uint8_t*)0x7fff001fed63 = t313;
    *(uint8_t*)0x7fff001fed62 = t314;
    *(uint8_t*)0x7fff001fed61 = t315;
    *(uint64_t*)0x7fff001fed60 = v8013;

    // 0x1428f59c6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t316;
    *(uint8_t*)0x7fff001fed56 = t317;
    *(uint8_t*)0x7fff001fed55 = t318;
    *(uint8_t*)0x7fff001fed54 = t319;
    *(uint8_t*)0x7fff001fed53 = t320;
    *(uint8_t*)0x7fff001fed52 = t321;
    *(uint8_t*)0x7fff001fed51 = t322;
    *(uint64_t*)0x7fff001fed50 = v8026;

    // 0x1428f59d4: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t323;
    *(uint8_t*)0x7fff001fed46 = t324;
    *(uint8_t*)0x7fff001fed45 = t325;
    *(uint8_t*)0x7fff001fed44 = t326;
    *(uint8_t*)0x7fff001fed43 = t327;
    *(uint8_t*)0x7fff001fed42 = t328;
    *(uint8_t*)0x7fff001fed41 = t329;
    *(uint64_t*)0x7fff001fed40 = v8039;

    // 0x1428f59e2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t330;
    *(uint8_t*)0x7fff001feda6 = t331;
    *(uint8_t*)0x7fff001feda5 = t332;
    *(uint8_t*)0x7fff001feda4 = t333;
    *(uint8_t*)0x7fff001feda3 = t334;
    *(uint8_t*)0x7fff001feda2 = t335;
    *(uint8_t*)0x7fff001feda1 = t336;
    *(uint64_t*)0x7fff001feda0 = v8052;

    // 0x1428f59f0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t337;
    *(uint8_t*)0x7fff001fed2e = t338;
    *(uint8_t*)0x7fff001fed2d = t339;
    *(uint8_t*)0x7fff001fed2c = t340;
    *(uint8_t*)0x7fff001fed2b = t341;
    *(uint8_t*)0x7fff001fed2a = t342;
    *(uint8_t*)0x7fff001fed29 = t343;
    *(uint64_t*)0x7fff001fed28 = v8065;

    // 0x1428f59fb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8078;

    // 0x1428f5a10: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8093;

    // 0x1428f5a22: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8108;

    // 0x1428f5a33: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8125;

    // 0x1428f5b9a: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8526;

    // 0x1428f5bb5: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8171;

    // 0x1428f5bee: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8626;

    // 0x1428f5d92: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x25;
    *(uint8_t*)0x7fff001fed4e = 0x91;
    *(uint8_t*)0x7fff001fed4d = 0x91;
    *(uint8_t*)0x7fff001fed4c = 0xbf;
    *(uint8_t*)0x7fff001fed4b = 0xdc;
    *(uint8_t*)0x7fff001fed4a = 0x9f;
    *(uint8_t*)0x7fff001fed49 = 0x27;
    *(uint64_t*)0x7fff001fed48 = v9107;

    // 0x1428f5de9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe45fb7540241cef4;

    // 0x1428f5e28: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9274;

    // 0x1428f5e39: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x7c;
    *(uint8_t*)0x7fff001fed5e = 0xb3;
    *(uint8_t*)0x7fff001fed5d = 0xbe;
    *(uint8_t*)0x7fff001fed5c = 0x5a;
    *(uint8_t*)0x7fff001fed5b = 0x93;
    *(uint8_t*)0x7fff001fed5a = 0xa3;
    *(uint8_t*)0x7fff001fed59 = 0x6d;
    *(uint64_t*)0x7fff001fed58 = v9303;

    // 0x1428f5e4f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9331;

    // 0x1428f5f27: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9580;

    // 0x1428f5f3f: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9435;

    // 0x1428f5f68: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8859;

    // 0x1428f5f86: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb54f11080633dcc1;

    // 0x1428f5f9b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9718;

    // 0x1428f5fce: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x3c;
    *(uint8_t*)0x7fff001fed76 = 0xcc;
    *(uint8_t*)0x7fff001fed75 = 0x1a;
    *(uint8_t*)0x7fff001fed74 = 0xc0;
    *(uint8_t*)0x7fff001fed73 = 0x83;
    *(uint8_t*)0x7fff001fed72 = 0x35;
    *(uint8_t*)0x7fff001fed71 = 0xf7;
    *(uint64_t*)0x7fff001fed70 = v9789;

    // 0x1428f6041: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9920;

    // 0x1428f60c7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10081;

    // 0x1428f60df: cmp rbx, rax
    *(bytes<0>*)<sym> = t344;

    // 0x1428f6125: cmp rbx, rax
    *(bytes<0>*)<sym> = t345;

    // 0x1428f6165: cmp rsi, rax
    *(bytes<0>*)<sym> = t346;

    // 0x1428f6170: and eax, r15d
    *(bytes<0>*)<sym> = t347;

    // 0x1428f61a8: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t348;
    *(uint8_t*)0x7fff001fed8e = t349;
    *(uint8_t*)0x7fff001fed8d = t350;
    *(uint8_t*)0x7fff001fed8c = t351;
    *(uint8_t*)0x7fff001fed8b = t352;
    *(uint8_t*)0x7fff001fed8a = t353;
    *(uint8_t*)0x7fff001fed89 = t354;
    *(uint64_t*)0x7fff001fed88 = v10353;

    // 0x1428f6206: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xcd;
    *(uint8_t*)0x7fff001fee1e = 0xd3;
    *(uint8_t*)0x7fff001fee1d = 0x70;
    *(uint8_t*)0x7fff001fee1c = 0xe7;
    *(uint8_t*)0x7fff001fee1b = 0x65;
    *(uint8_t*)0x7fff001fee1a = 0xde;
    *(uint8_t*)0x7fff001fee19 = 0x71;
    *(uint64_t*)0x7fff001fee18 = v10485;

    // 0x1428f6275: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10621;

    // 0x1428f6295: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10673;

    // 0x1428f629f: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10455;

    // 0x1428f6312: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = 0xcd;
    *(uint8_t*)0x7fff001fee46 = 0xd3;
    *(uint8_t*)0x7fff001fee45 = 0x70;
    *(uint8_t*)0x7fff001fee44 = 0xe7;
    *(uint8_t*)0x7fff001fee43 = 0x65;
    *(uint8_t*)0x7fff001fee42 = 0xde;
    *(uint8_t*)0x7fff001fee41 = 0x71;
    *(uint64_t*)0x7fff001fee40 = v10870;

    // 0x1428f6315: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10728;

    // 0x1428f6349: cmp al, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x1428f6352: cmp dl, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x1428f6358: mov qword ptr [rdi + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v10824;

    // 0x1428f637d: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f638a: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f6398: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f64a7: mov qword ptr [rdx + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t355;
    *(uint8_t*)0x7fff001fee96 = t356;
    *(uint8_t*)0x7fff001fee95 = t357;
    *(uint8_t*)0x7fff001fee94 = t358;
    *(uint8_t*)0x7fff001fee93 = t359;
    *(uint8_t*)0x7fff001fee92 = t360;
    *(uint8_t*)0x7fff001fee91 = t361;
    *(uint64_t*)0x7fff001fee90 = v11428;

    // 0x1428f650b: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v11579;

    // 0x1428f6525: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v11616;

    // 0x1428f6544: mov qword ptr [rdx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v11651;

    // 0x1428f65bc: cmp r10d, 0x6cb7acc5
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f65ca: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428f6639: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11992;

    // 0x1428f66c4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12133;

    // 0x1403d3ed2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x1403d3ed7;

    // 0x1403d3edf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x1403d3ee3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t362;
    *(uint8_t*)0x7fff001feff6 = t363;
    *(uint8_t*)0x7fff001feff5 = t364;
    *(uint8_t*)0x7fff001feff4 = t365;
    *(uint8_t*)0x7fff001feff3 = t366;
    *(uint8_t*)0x7fff001feff2 = t367;
    *(uint8_t*)0x7fff001feff1 = t368;
    *(uint64_t*)0x7fff001feff0 = v12370;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t369;
    *(uint8_t*)0x7fff001fefee = t370;
    *(uint8_t*)0x7fff001fefed = t371;
    *(uint8_t*)0x7fff001fefec = t372;
    *(uint8_t*)0x7fff001fefeb = t373;
    *(uint8_t*)0x7fff001fefea = t374;
    *(uint8_t*)0x7fff001fefe9 = t375;
    *(uint64_t*)0x7fff001fefe8 = v12378;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t376;
    *(uint8_t*)0x7fff001fefe6 = t377;
    *(uint8_t*)0x7fff001fefe5 = t378;
    *(uint8_t*)0x7fff001fefe4 = t379;
    *(uint8_t*)0x7fff001fefe3 = t380;
    *(uint8_t*)0x7fff001fefe2 = t381;
    *(uint8_t*)0x7fff001fefe1 = t382;
    *(uint64_t*)0x7fff001fefe0 = v12410;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v12408;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25612: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
