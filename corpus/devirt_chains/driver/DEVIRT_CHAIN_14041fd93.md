# Devirtualized pseudocode — chain driver_14041fd93

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041fd93` |
| seed | `0x2ad06a56233dab67` |
| insns_emulated | `4000` |
| expected_insns | `897` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 851 |
| raw mem_writes | 7154 |
| stmts after lifting | 8005 |
| constant-only writes before fold | 7272 |
| constant-only writes after fold  | 7272 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 6623 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffffffffffffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x17c4
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3252 - v3076)
    t3 = (v3265 - v3224)
    t4 = (v3281 + v3273)
    t5 = (v3224 + v3076)
    t6 = (v3306 + v3302)
    t7 = (v3337 - v3250)
    t8 = (v3349 + v3339)
    t9 = (v3364 + v3356)
   t10 = (v3380 + v3339)
   t11 = (v3387 - v3374)
   t12 = (v3403 + v3395)
   t13 = (v3417 + v2782)
   t14 = (v3425 + 0xffffffffffffffe0)
   t15 = -(v3417)
   t16 = (v3462 + v3339)
   t17 = (v3477 + v3469)
   t18 = (v3489 + v3339)
   t19 = (v3496 - v3504)
   t20 = (v3527 + v3519)
   t21 = (v3541 + v2782)
   t22 = (v3549 + 0xffffffffffffffe0)
   t23 = -(v3541)
   t24 = (v3867 ^ v3863)
   t25 = (v3869 * v3863)
   t26 = (v3880 >> 0x3c)
   t27 = (v3906 >> 0x8)
   t28 = zext<?>(v3917)
   t29 = (v3910 >> (zext<64>(extract<7:0>(v3882)) & 0x3f))
   t30 = (v3920 ^ v3876)
   t31 = (v3927 * v3863)
   t32 = (v3940 ^ v3938)
   t33 = (v3942 * v3938)
   t34 = (v3953 >> 0x3c)
   t35 = (v3962 >> 0x8)
   t36 = zext<?>(v3973)
   t37 = (v3966 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t38 = (v3976 ^ v3949)
   t39 = (v3983 * v3938)
   t40 = (v3934 ^ v3990)
   t41 = (v4001 + v3994)
   t42 = (v4013 ^ v4011)
   t43 = (v4015 * v4011)
   t44 = (v4026 >> 0x3c)
   t45 = (v4035 >> 0x8)
   t46 = zext<?>(v4046)
   t47 = (v4039 >> (zext<64>(extract<7:0>(v4028)) & 0x3f))
   t48 = (v4049 ^ v4022)
   t49 = (v4056 * v4011)
   t50 = (v4063 ^ v3990)
   t51 = (v4074 ^ v4067)
   t52 = (v4085 ^ v4083)
   t53 = (v4087 * v4083)
   t54 = (v4098 >> 0x3c)
   t55 = (v4118 >> 0x8)
   t56 = zext<?>(v4129)
   t57 = (v4122 >> (zext<64>(extract<7:0>(v4100)) & 0x3f))
   t58 = (v4132 ^ v4094)
   t59 = (v4139 * v4083)
   t60 = (v4146 ^ v3990)
   t61 = (v4157 ^ v4150)
   t62 = (v4159 | v4076)
   t63 = concat(0x0, ((v4193 == 1) ? 0x1 : 0x0))
   t64 = (v4199 ^ v4197)
   t65 = (v4201 * v4197)
   t66 = (v4212 >> 0x3c)
   t67 = (v4221 >> 0x8)
   t68 = zext<?>(v4232)
   t69 = (v4225 >> (zext<64>(extract<7:0>(v4214)) & 0x3f))
   t70 = (v4235 ^ v4208)
   t71 = (v4242 * v4197)
   t72 = (v4249 ^ v3990)
   t73 = concat(0x0, ((v4268 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4274)
   t75 = (v4003 * v4282)
   t76 = (v4574 - v4533)
   t77 = (v4584 + v4533)
   t78 = (v4769 - v4776)
   t79 = (v4792 + v4784)
   t80 = (v4967 - v4806)
   t81 = (v5320 - v4806)
   t82 = (v5362 + v5341)
   t83 = (v5376 ^ v5372)
   t84 = (v5378 * v5372)
   t85 = (v5389 >> 0x3c)
   t86 = (v5417 >> 0x20)
   t87 = zext<?>(v5428)
   t88 = (v5421 >> (zext<64>(extract<7:0>(v5391)) & 0x3f))
   t89 = (v5431 ^ v5385)
   t90 = (v5447 ^ v5445)
   t91 = (v5451 * v5445)
   t92 = (v5462 >> 0x3c)
   t93 = (v5471 >> 0x20)
   t94 = zext<?>(v5482)
   t95 = (v5475 >> (zext<64>(extract<7:0>(v5464)) & 0x3f))
   t96 = (v5438 * v5372)
   t97 = (v5485 ^ v5458)
   t98 = (v5496 * v5445)
   t99 = (v5532 - v5524)
  t100 = (v5492 ^ v5503)
  t101 = concat(0x0, ((v5581 == 1) ? 0x1 : 0x0))
  t102 = (v5587 ^ v5585)
  t103 = (v5589 * v5585)
  t104 = (v5600 >> 0x3c)
  t105 = (v5609 >> 0x20)
  t106 = zext<?>(v5620)
  t107 = (v5613 >> (zext<64>(extract<7:0>(v5602)) & 0x3f))
  t108 = (v5623 ^ v5596)
  t109 = (v5637 * v5585)
  t110 = (v5644 ^ v5503)
  t111 = concat(0x0, ((v5670 == 1) ? 0x1 : 0x0))
  t112 = (v5676 ^ v5674)
  t113 = (v5680 * v5674)
  t114 = (v5691 >> 0x3c)
  t115 = (v5700 >> 0x20)
  t116 = zext<?>(v5711)
  t117 = (v5704 >> (zext<64>(extract<7:0>(v5693)) & 0x3f))
  t118 = (v5714 ^ v5687)
  t119 = (v5738 * v5674)
  t120 = (v5745 ^ v5503)
  t121 = concat(0x0, ((v5771 == 1) ? 0x1 : 0x0))
  t122 = (v5777 ^ v5775)
  t123 = (v5779 * v5775)
  t124 = (v5790 >> 0x3c)
  t125 = (v5799 >> 0x20)
  t126 = zext<?>(v5810)
  t127 = (v5803 >> (zext<64>(extract<7:0>(v5792)) & 0x3f))
  t128 = zext<?>(v5820)
  t129 = (v5813 ^ v5786)
  t130 = (v5835 * v5775)
  t131 = (v5842 ^ v5503)
  t132 = (v5853 - v4806)
  t133 = (v5887 + v5879)
  t134 = (v5524 + v2891)
  t135 = (v5913 + v5905)
  t136 = (v5950 - v5957)
  t137 = (v5967 + v5959)
  t138 = (v5957 + v5986)
  t139 = -(v5990)
  t140 = -(v6016)
  t141 = (v6049 - v6008)
  t142 = -(v6103)
  t143 = (v6121 - v6115)
  t144 = (v6149 * v6103)
  t145 = (v6141 + v6103)
  t146 = (v6151 - v6141)
  t147 = -(v6141)
  t148 = (v6232 - v3076)
  t149 = (v6234 + v6242)
  t150 = (v6244 - v6216)
  t151 = concat(extract<63:8>(v6103), 0xa6)
  t152 = zext<?>(v6256)
  t153 = concat(extract<63:8>(v6257), 0xa6)
  t154 = concat(extract<63:8>(v6095), 0x1)
  t155 = concat(extract<63:8>(v6095), 0x0)
  t156 = concat(extract<63:8>(v6103), 0xa7)
  t157 = (v6366 * v6242)
  t158 = (v6368 + v6234)
  t159 = (v6372 - v6216)
  t160 = (v6216 + v3076)
  t161 = (v6412 + v6404)
  t162 = (v6538 * v6540)
  t163 = (v6602 * v6604)
  t164 = (v6782 + v5846)
  t165 = zext<?>(v6798)
  t166 = zext<?>(v6809)
  t167 = (v6790 >> 0x20)
  t168 = zext<?>(v6862)
  t169 = (v6904 * v6906)
  t170 = (v6912 * v6906)
  t171 = (v6918 + v6914)
  t172 = (v6914 - v6928)
  t173 = (v6940 + v6932)
  t174 = (v6962 + v6954)
  t175 = (v6984 + v6976)
  t176 = (v7006 + v6998)
  t177 = (v7028 + v7020)
  t178 = (v6908 + v3024)
  t179 = (v7042 + v6928)
  t180 = (v7098 + v7090)
  t181 = (v7100 + v5927)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2050)
  t190 = extract<55:48>(v2050)
  t191 = extract<47:40>(v2050)
  t192 = extract<39:32>(v2050)
  t193 = extract<31:24>(v2050)
  t194 = extract<23:16>(v2050)
  t195 = extract<15:8>(v2050)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2058)
  t204 = extract<55:48>(v2058)
  t205 = extract<47:40>(v2058)
  t206 = extract<39:32>(v2058)
  t207 = extract<31:24>(v2058)
  t208 = extract<23:16>(v2058)
  t209 = extract<15:8>(v2058)
  t210 = extract<63:56>(v2056)
  t211 = extract<55:48>(v2056)
  t212 = extract<47:40>(v2056)
  t213 = extract<39:32>(v2056)
  t214 = extract<31:24>(v2056)
  t215 = extract<23:16>(v2056)
  t216 = extract<15:8>(v2056)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2055)
  t232 = extract<55:48>(v2055)
  t233 = extract<47:40>(v2055)
  t234 = extract<39:32>(v2055)
  t235 = extract<31:24>(v2055)
  t236 = extract<23:16>(v2055)
  t237 = extract<15:8>(v2055)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v2403)
  t246 = extract<55:48>(v2403)
  t247 = extract<47:40>(v2403)
  t248 = extract<39:32>(v2403)
  t249 = extract<31:24>(v2403)
  t250 = extract<23:16>(v2403)
  t251 = extract<15:8>(v2403)
  t252 = extract<63:56>(v2059)
  t253 = extract<55:48>(v2059)
  t254 = extract<47:40>(v2059)
  t255 = extract<39:32>(v2059)
  t256 = extract<31:24>(v2059)
  t257 = extract<23:16>(v2059)
  t258 = extract<15:8>(v2059)
  t259 = extract<63:56>(v2049)
  t260 = extract<55:48>(v2049)
  t261 = extract<47:40>(v2049)
  t262 = extract<39:32>(v2049)
  t263 = extract<31:24>(v2049)
  t264 = extract<23:16>(v2049)
  t265 = extract<15:8>(v2049)
  t266 = extract<63:56>(v2983)
  t267 = extract<55:48>(v2983)
  t268 = extract<47:40>(v2983)
  t269 = extract<39:32>(v2983)
  t270 = extract<31:24>(v2983)
  t271 = extract<23:16>(v2983)
  t272 = extract<15:8>(v2983)
  t273 = extract<63:56>(v2996)
  t274 = extract<55:48>(v2996)
  t275 = extract<47:40>(v2996)
  t276 = extract<39:32>(v2996)
  t277 = extract<31:24>(v2996)
  t278 = extract<23:16>(v2996)
  t279 = extract<15:8>(v2996)
  t280 = extract<63:56>(v3011)
  t281 = extract<55:48>(v3011)
  t282 = extract<47:40>(v3011)
  t283 = extract<39:32>(v3011)
  t284 = extract<31:24>(v3011)
  t285 = extract<23:16>(v3011)
  t286 = extract<15:8>(v3011)
  t287 = extract<63:56>(v3037)
  t288 = extract<55:48>(v3037)
  t289 = extract<47:40>(v3037)
  t290 = extract<39:32>(v3037)
  t291 = extract<31:24>(v3037)
  t292 = extract<23:16>(v3037)
  t293 = extract<15:8>(v3037)
  t294 = extract<63:56>(v3091)
  t295 = extract<55:48>(v3091)
  t296 = extract<47:40>(v3091)
  t297 = extract<39:32>(v3091)
  t298 = extract<31:24>(v3091)
  t299 = extract<23:16>(v3091)
  t300 = extract<15:8>(v3091)
  t301 = extract<63:56>(v3104)
  t302 = extract<55:48>(v3104)
  t303 = extract<47:40>(v3104)
  t304 = extract<39:32>(v3104)
  t305 = extract<31:24>(v3104)
  t306 = extract<23:16>(v3104)
  t307 = extract<15:8>(v3104)
  t308 = extract<63:56>(v3117)
  t309 = extract<55:48>(v3117)
  t310 = extract<47:40>(v3117)
  t311 = extract<39:32>(v3117)
  t312 = extract<31:24>(v3117)
  t313 = extract<23:16>(v3117)
  t314 = extract<15:8>(v3117)
  t315 = extract<63:56>(v3076)
  t316 = extract<55:48>(v3076)
  t317 = extract<47:40>(v3076)
  t318 = extract<39:32>(v3076)
  t319 = extract<31:24>(v3076)
  t320 = extract<23:16>(v3076)
  t321 = extract<15:8>(v3076)
  t322 = extract<31:0>(v3882)
  t323 = extract<31:0>(v3955)
  t324 = extract<31:0>(v4028)
  t325 = extract<31:0>(v4100)
  t326 = extract<31:0>(v4214)
  t327 = (v4253 - v4260)
  t328 = (extract<31:0>(v4272) & extract<31:0>(v4195))
  t329 = extract<63:56>(v4275)
  t330 = extract<55:48>(v4275)
  t331 = extract<47:40>(v4275)
  t332 = extract<39:32>(v4275)
  t333 = extract<31:24>(v4274)
  t334 = extract<23:16>(v4274)
  t335 = extract<15:8>(v4274)
  t336 = extract<63:56>(v4806)
  t337 = extract<55:48>(v4806)
  t338 = extract<47:40>(v4806)
  t339 = extract<39:32>(v4806)
  t340 = extract<31:24>(v4806)
  t341 = extract<23:16>(v4806)
  t342 = extract<15:8>(v4806)
  t343 = extract<31:0>(v5391)
  t344 = extract<31:0>(v5464)
  t345 = (v5559 - v5566)
  t346 = extract<31:0>(v5602)
  t347 = (v5648 - v5655)
  t348 = extract<31:0>(v5693)
  t349 = (v5749 - v5756)
  t350 = extract<31:0>(v5792)
  t351 = (extract<31:0>(v5773) & extract<31:0>(v5672))
  t352 = extract<63:56>(v5927)
  t353 = extract<55:48>(v5927)
  t354 = extract<47:40>(v5927)
  t355 = extract<39:32>(v5927)
  t356 = extract<31:24>(v5927)
  t357 = extract<23:16>(v5927)
  t358 = extract<15:8>(v5927)
  t359 = extract<31:0>(v6254)
  t360 = extract<63:56>(v6277)
  t361 = extract<55:48>(v6277)
  t362 = extract<47:40>(v6277)
  t363 = extract<39:32>(v6277)
  t364 = extract<31:24>(v6277)
  t365 = extract<23:16>(v6277)
  t366 = extract<15:8>(v6277)
  t367 = extract<63:56>(v6095)
  t368 = extract<55:48>(v6095)
  t369 = extract<47:40>(v6095)
  t370 = extract<39:32>(v6095)
  t371 = extract<31:24>(v6095)
  t372 = extract<23:16>(v6095)
  t373 = extract<15:8>(v6095)
  t374 = extract<63:56>(v6206)
  t375 = extract<55:48>(v6206)
  t376 = extract<47:40>(v6206)
  t377 = extract<39:32>(v6206)
  t378 = extract<31:24>(v6206)
  t379 = extract<23:16>(v6206)
  t380 = extract<15:8>(v6206)
  t381 = extract<63:56>(v6426)
  t382 = extract<55:48>(v6426)
  t383 = extract<47:40>(v6426)
  t384 = extract<39:32>(v6426)
  t385 = extract<31:24>(v6426)
  t386 = extract<23:16>(v6426)
  t387 = extract<15:8>(v6426)
  t388 = extract<63:56>(v6550)
  t389 = extract<55:48>(v6550)
  t390 = extract<47:40>(v6550)
  t391 = extract<39:32>(v6550)
  t392 = extract<31:24>(v6550)
  t393 = extract<23:16>(v6550)
  t394 = extract<15:8>(v6550)
  t395 = extract<31:0>(v6790)
  t396 = (v6798 + 0xa5d92b31)
  t397 = (extract<31:0>(v6855) - 0xa6508dab)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423285eb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142615a73: mov rbp, rsp
    rbp = v2770;

    // 0x142615a7d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142615a85: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142615aa1: mov rsi, rcx
    rsi = v2807;

    // 0x142615add: mov r9, r8
    r9 = v2868;

    // 0x142615af4: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x142615b09: setb bl
    rbx = t1;

    // 0x142615b0f: or bl, r9b
    rbx = t1;

    // 0x142615b12: mov r14, r9
    r14 = v2870;

    // 0x142615b20: add rdx, rdi
    rdx = v2935;

    // 0x142615b3d: mov r15, r9
    r15 = v2962;

    // 0x142615b47: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x142615b53: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x142615b64: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x142615b70: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142615b7f: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x142615b8e: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142615bac: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x142615bc3: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x142615bcf: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x142615bde: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x142615c1f: add rdx, r9
    rdx = v3174;

    // 0x142615c6e: mov rdx, r15
    rdx = v3250;

    // 0x142615c78: sub rdx, rbx
    rdx = t2;

    // 0x142615c7b: sub rdx, rcx
    rdx = t3;

    // 0x142615c88: add r9, rdx
    r9 = t4;

    // 0x142615c94: imul r9, rdx
    r9 = v3283;

    // 0x142615c98: add rcx, rbx
    rcx = t5;

    // 0x142615c9b: add rcx, r9
    rcx = t6;

    // 0x142615cb3: mov rcx, rbx
    rcx = v3076;

    // 0x142615cb6: sub rcx, r15
    rcx = t7;

    // 0x142615cc6: add rdx, rcx
    rdx = t8;

    // 0x142615cd3: add r9, rdx
    r9 = t9;

    // 0x142615cd6: imul r9, r11
    r9 = v3366;

    // 0x142615ce7: add rdx, rcx
    rdx = t10;

    // 0x142615cea: sub rdx, r9
    rdx = t11;

    // 0x142615cf7: add r10, rdx
    r10 = t12;

    // 0x142615cfe: add r10, r9
    r10 = v3374;

    // 0x142615d01: lea rdx, [r10 + rbp]
    rdx = t13;

    // 0x142615d05: add rdx, -0x20
    rdx = t14;

    // 0x142615d09: neg r10
    r10 = t15;

    // 0x142615d28: add rdx, rcx
    rdx = t16;

    // 0x142615d35: add r9, rdx
    r9 = t17;

    // 0x142615d45: add rdx, rcx
    rdx = t18;

    // 0x142615d48: imul r9, r11
    r9 = v3479;

    // 0x142615d50: sub rdx, r9
    rdx = t19;

    // 0x142615d5d: add rcx, rdx
    rcx = t20;

    // 0x142615d64: add rcx, r9
    rcx = v3504;

    // 0x142615d67: lea rdx, [rcx + rbp]
    rdx = t21;

    // 0x142615d6b: add rdx, -0x20
    rdx = t22;

    // 0x142615d6f: neg rcx
    rcx = t23;

    // 0x142615d76: mov r8, rsi
    r8 = v3248;

    // 0x142615d9d: imul rdx, r11
    rdx = v3602;

    // 0x142615ddf: add r15, r9
    r15 = v3666;

    // 0x142615de6: sub rcx, r9
    rcx = v3674;

    // 0x142615e10: mov rax, qword ptr [rbp - 0x90]
    rax = v3024;

    // 0x142615e1b: sub rax, r10
    rax = v3753;

    // 0x142615e35: sub rdx, rcx
    rdx = v3791;

    // 0x142615e45: add rcx, r10
    rcx = v3573;

    // 0x142615e53: add rax, rcx
    rax = v3821;

    // 0x142615e67: mov r14, qword ptr [rbp - 0x60]
    r14 = v3011;

    // 0x142615e6b: mov r10, r14
    r10 = v3865;

    // 0x142615e6e: xor r10, r9
    r10 = t24;

    // 0x142615e71: imul r10, r9
    r10 = t25;

    // 0x142615e75: mov rdx, r10
    rdx = v3876;

    // 0x142615e78: shr rdx, 0x3c
    rdx = t26;

    // 0x142615e83: mov r11, r10
    r11 = v3876;

    // 0x142615e88: shr r11, cl
    r11 = t27;

    // 0x142615e8b: mov ecx, edx
    rcx = t28;

    // 0x142615e8d: shr r11, cl
    r11 = t29;

    // 0x142615e90: xor r11, r10
    r11 = t30;

    // 0x142615e93: imul r11, r9
    r11 = t31;

    // 0x142615ea1: mov rbx, r14
    rbx = v3865;

    // 0x142615ea4: xor rbx, r10
    rbx = t32;

    // 0x142615ea7: imul rbx, r10
    rbx = t33;

    // 0x142615eab: mov rdx, rbx
    rdx = v3949;

    // 0x142615eae: shr rdx, 0x3c
    rdx = t34;

    // 0x142615eb2: mov r9, rbx
    r9 = v3949;

    // 0x142615eb7: shr r9, cl
    r9 = t35;

    // 0x142615eba: mov ecx, edx
    rcx = t36;

    // 0x142615ebc: shr r9, cl
    r9 = t37;

    // 0x142615ebf: xor r9, rbx
    r9 = t38;

    // 0x142615ec2: imul r9, r10
    r9 = t39;

    // 0x142615ec6: xor r11, r9
    r11 = t40;

    // 0x142615ed3: add r10, r11
    r10 = t41;

    // 0x142615ee0: mov rbx, r14
    rbx = v3865;

    // 0x142615ee3: xor rbx, r11
    rbx = t42;

    // 0x142615ee6: imul rbx, r11
    rbx = t43;

    // 0x142615eea: mov rdx, rbx
    rdx = v4022;

    // 0x142615eed: shr rdx, 0x3c
    rdx = t44;

    // 0x142615ef1: mov r15, rbx
    r15 = v4022;

    // 0x142615ef6: shr r15, cl
    r15 = t45;

    // 0x142615ef9: mov ecx, edx
    rcx = t46;

    // 0x142615efb: shr r15, cl
    r15 = t47;

    // 0x142615efe: xor r15, rbx
    r15 = t48;

    // 0x142615f01: imul r15, r11
    r15 = t49;

    // 0x142615f05: xor r15, r9
    r15 = t50;

    // 0x142615f12: xor r11, r15
    r11 = t51;

    // 0x142615f1f: mov r15, r14
    r15 = v3865;

    // 0x142615f22: xor r15, rbx
    r15 = t52;

    // 0x142615f25: imul r15, rbx
    r15 = t53;

    // 0x142615f29: mov rdx, r15
    rdx = v4094;

    // 0x142615f2c: shr rdx, 0x3c
    rdx = t54;

    // 0x142615f37: mov r12, r15
    r12 = v4094;

    // 0x142615f3c: shr r12, cl
    r12 = t55;

    // 0x142615f3f: mov ecx, edx
    rcx = t56;

    // 0x142615f41: shr r12, cl
    r12 = t57;

    // 0x142615f44: xor r12, r15
    r12 = t58;

    // 0x142615f47: imul r12, rbx
    r12 = t59;

    // 0x142615f4b: xor r12, r9
    r12 = t60;

    // 0x142615f58: xor rcx, r12
    rcx = t61;

    // 0x142615f68: or rcx, r11
    rcx = t62;

    // 0x142615f6b: sete bl
    rbx = t63;

    // 0x142615f78: mov r15, r14
    r15 = v3865;

    // 0x142615f7b: xor r15, r11
    r15 = t64;

    // 0x142615f7e: imul r15, r11
    r15 = t65;

    // 0x142615f82: mov rdx, r15
    rdx = v4208;

    // 0x142615f85: shr rdx, 0x3c
    rdx = t66;

    // 0x142615f89: mov r12, r15
    r12 = v4208;

    // 0x142615f8e: shr r12, cl
    r12 = t67;

    // 0x142615f91: mov ecx, edx
    rcx = t68;

    // 0x142615f93: shr r12, cl
    r12 = t69;

    // 0x142615f96: xor r12, r15
    r12 = t70;

    // 0x142615f99: imul r12, r11
    r12 = t71;

    // 0x142615f9d: xor r12, r9
    r12 = t72;

    // 0x142615fb2: sete al
    rax = t73;

    // 0x142615fb5: and eax, ebx
    rax = t74;

    // 0x142615fb7: mov r14, rax
    r14 = v4275;

    // 0x142615fcb: mov rbx, rdi
    rbx = v3009;

    // 0x142615fd5: mov rdx, rbx
    rdx = v4306;

    // 0x142615fe3: mov r11, rbx
    r11 = v4306;

    // 0x142615ffd: mov r12, rdi
    r12 = v3009;

    // 0x142616007: mov rdx, r12
    rdx = v4374;

    // 0x14261600e: mov rbx, r12
    rbx = v4374;

    // 0x142616033: mov r15, rdi
    r15 = v3009;

    // 0x14261603d: mov rdx, r15
    rdx = v4440;

    // 0x142616044: mov r12, r15
    r12 = v4440;

    // 0x14261604e: shr r12, cl
    r12 = v4457;

    // 0x14261605e: mov rsi, rcx
    rsi = v4475;

    // 0x142616086: imul r10, r14
    r10 = t75;

    // 0x14261608a: mov r8, r13
    r8 = v2794;

    // 0x142616099: mov r14, qword ptr [rbp - 0x10]
    r14 = v2889;

    // 0x1426160ae: sub r9, r10
    r9 = t76;

    // 0x1426160b1: imul r9, rcx
    r9 = v4576;

    // 0x1426160b5: mov rcx, rsi
    rcx = v4482;

    // 0x1426160c8: mov r12, rdi
    r12 = v3009;

    // 0x1426160d2: mov rdx, r12
    rdx = v4610;

    // 0x1426160d9: mov r13, r12
    r13 = v4610;

    // 0x1426160ed: mov rcx, r14
    rcx = v4554;

    // 0x142616116: mov r15, rdx
    r15 = v4696;

    // 0x14261612e: mov rdx, rdi
    rdx = v4725;

    // 0x142616135: mov rbx, rdi
    rbx = v4725;

    // 0x14261614c: add r9, r10
    r9 = t77;

    // 0x14261614f: sub rbx, r9
    rbx = t78;

    // 0x14261615c: add r14, rbx
    r14 = t79;

    // 0x142616163: add r14, r9
    r14 = v4776;

    // 0x142616170: mov r9, qword ptr [rbp - 0x50]
    r9 = v3573;

    // 0x142616174: mov rdi, r9
    rdi = v4816;

    // 0x142616177: xor rdi, rsi
    rdi = v4814;

    // 0x14261617e: mov rdx, rdi
    rdx = v4827;

    // 0x142616190: mov r15, rdi
    r15 = v4827;

    // 0x1426161ae: mov rdi, r9
    rdi = v4816;

    // 0x1426161b1: mov r11, r9
    r11 = v4816;

    // 0x1426161b4: xor rdi, rsi
    rdi = v4899;

    // 0x1426161bb: mov rdx, rdi
    rdx = v4912;

    // 0x1426161c2: mov r9, rdi
    r9 = v4912;

    // 0x1426161d9: mov r10, qword ptr [rbp - 0x58]
    r10 = v2927;

    // 0x1426161ea: sub r12, r14
    r12 = t80;

    // 0x14261621c: mov rdi, r11
    rdi = v4903;

    // 0x14261621f: xor rdi, rsi
    rdi = v5029;

    // 0x142616226: mov rdx, rdi
    rdx = v5040;

    // 0x14261622d: mov r9, rdi
    r9 = v5040;

    // 0x14261626a: mov r9, r11
    r9 = v4903;

    // 0x14261626d: mov r8, r11
    r8 = v4903;

    // 0x142616270: xor r9, rdi
    r9 = v5128;

    // 0x142616277: mov rdx, r9
    rdx = v5141;

    // 0x14261627e: mov r11, r9
    r11 = v5141;

    // 0x1426162b6: mov r11, r8
    r11 = v5132;

    // 0x1426162b9: xor r11, r9
    r11 = v5220;

    // 0x1426162c0: mov rdx, r11
    rdx = v5231;

    // 0x1426162c7: mov r8, r11
    r8 = v5231;

    // 0x1426162ef: mov rax, r8
    rax = v5302;

    // 0x1426162f2: sub rax, r14
    rax = t81;

    // 0x1426162fc: sub rax, r12
    rax = v5322;

    // 0x1426162ff: mov r13, r12
    r13 = v4990;

    // 0x142616313: add r15, rax
    r15 = t82;

    // 0x142616320: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3091;

    // 0x142616324: mov r9, rdi
    r9 = v5374;

    // 0x142616327: xor r9, rsi
    r9 = t83;

    // 0x14261632a: imul r9, rsi
    r9 = t84;

    // 0x14261632e: mov rdx, r9
    rdx = v5385;

    // 0x142616331: shr rdx, 0x3c
    rdx = t85;

    // 0x142616335: mov r8, qword ptr [rbp - 0x38]
    r8 = v4537;

    // 0x142616340: mov r12, r9
    r12 = v5385;

    // 0x142616345: shr r12, cl
    r12 = t86;

    // 0x142616348: mov ecx, edx
    rcx = t87;

    // 0x14261634a: shr r12, cl
    r12 = t88;

    // 0x14261634d: xor r12, r9
    r12 = t89;

    // 0x14261635a: mov rbx, rdi
    rbx = v5374;

    // 0x14261635d: mov r10, rdi
    r10 = v5374;

    // 0x142616360: xor rbx, r11
    rbx = t90;

    // 0x142616363: imul rbx, r11
    rbx = t91;

    // 0x142616367: mov rdx, rbx
    rdx = v5458;

    // 0x14261636a: shr rdx, 0x3c
    rdx = t92;

    // 0x14261636e: mov r9, rbx
    r9 = v5458;

    // 0x142616373: shr r9, cl
    r9 = t93;

    // 0x142616376: mov ecx, edx
    rcx = t94;

    // 0x142616378: shr r9, cl
    r9 = t95;

    // 0x14261637b: imul r12, rsi
    r12 = t96;

    // 0x14261637f: xor r9, rbx
    r9 = t97;

    // 0x142616382: imul r9, r11
    r9 = t98;

    // 0x14261638e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3571;

    // 0x14261639c: add rsi, r14
    rsi = v4806;

    // 0x1426163a9: sub rbx, rsi
    rbx = t99;

    // 0x1426163b7: xor r12, r9
    r12 = t100;

    // 0x1426163ca: sete r11b
    r11 = t101;

    // 0x1426163d8: mov rdx, r10
    rdx = v5449;

    // 0x1426163db: xor rdx, rdi
    rdx = t102;

    // 0x1426163de: imul rdx, rdi
    rdx = t103;

    // 0x1426163e2: mov r12, rdx
    r12 = v5596;

    // 0x1426163e5: shr r12, 0x3c
    r12 = t104;

    // 0x1426163e9: mov r13, rdx
    r13 = v5596;

    // 0x1426163ee: shr r13, cl
    r13 = t105;

    // 0x1426163f1: mov ecx, r12d
    rcx = t106;

    // 0x1426163f4: shr r13, cl
    r13 = t107;

    // 0x1426163fa: xor r13, rdx
    r13 = t108;

    // 0x1426163fd: imul r13, rdi
    r13 = t109;

    // 0x142616401: xor r13, r9
    r13 = t110;

    // 0x142616414: sete r12b
    r12 = t111;

    // 0x142616422: mov r8, r10
    r8 = v5449;

    // 0x142616425: mov rdi, r10
    rdi = v5449;

    // 0x142616428: xor r8, r14
    r8 = t112;

    // 0x14261642b: imul r8, r14
    r8 = t113;

    // 0x14261642f: mov rdx, r8
    rdx = v5687;

    // 0x142616432: shr rdx, 0x3c
    rdx = t114;

    // 0x142616436: mov r13, r8
    r13 = v5687;

    // 0x14261643b: shr r13, cl
    r13 = t115;

    // 0x14261643e: mov ecx, edx
    rcx = t116;

    // 0x142616440: shr r13, cl
    r13 = t117;

    // 0x142616443: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3697;

    // 0x142616447: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3844;

    // 0x14261644e: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4166;

    // 0x142616459: xor r13, r8
    r13 = t118;

    // 0x14261645c: imul r13, r14
    r13 = t119;

    // 0x142616460: xor r13, r9
    r13 = t120;

    // 0x142616473: sete r8b
    r8 = t121;

    // 0x142616481: mov rdx, rdi
    rdx = v5678;

    // 0x142616484: xor rdx, r10
    rdx = t122;

    // 0x142616487: imul rdx, r10
    rdx = t123;

    // 0x14261648b: mov rdi, rdx
    rdi = v5786;

    // 0x14261648e: shr rdi, 0x3c
    rdi = t124;

    // 0x142616492: mov r13, rdx
    r13 = v5786;

    // 0x142616497: shr r13, cl
    r13 = t125;

    // 0x14261649a: mov ecx, edi
    rcx = t126;

    // 0x14261649c: shr r13, cl
    r13 = t127;

    // 0x14261649f: and r8d, r12d
    r8 = t128;

    // 0x1426164a5: xor r13, rdx
    r13 = t129;

    // 0x1426164a8: imul r13, r10
    r13 = t130;

    // 0x1426164ac: xor r13, r9
    r13 = t131;

    // 0x1426164af: mov rax, r13
    rax = v5846;

    // 0x1426164b2: sub rax, qword ptr [rbp - 0x98]
    rax = t132;

    // 0x1426164b9: sub rax, qword ptr [rbp - 0xa0]
    rax = v5855;

    // 0x1426164c0: sub rax, r15
    rax = v5863;

    // 0x1426164c3: sub rax, rbx
    rax = v5871;

    // 0x1426164d0: add rcx, rax
    rcx = t133;

    // 0x1426164d3: add rsi, qword ptr [rbp - 0x80]
    rsi = t134;

    // 0x1426164d7: add rsi, rbx
    rsi = v5897;

    // 0x1426164e4: add rax, rsi
    rax = t135;

    // 0x1426164eb: add rax, rcx
    rax = v5915;

    // 0x1426164fc: mov r15, qword ptr [rbp - 0x38]
    r15 = v4537;

    // 0x142616503: mov rax, qword ptr [rbp - 0xf8]
    rax = v2983;

    // 0x14261650a: sub rcx, rax
    rcx = t136;

    // 0x142616517: add rdx, rcx
    rdx = t137;

    // 0x14261651a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4696;

    // 0x14261651e: or rcx, qword ptr [rbp - 0x78]
    rcx = v4556;

    // 0x142616522: imul rdx, rcx
    rdx = v5969;

    // 0x142616526: add rax, rdx
    rax = t138;

    // 0x142616529: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3324;

    // 0x142616530: sub rbx, rax
    rbx = t139;

    // 0x142616533: mov rdi, rax
    rdi = v5990;

    // 0x142616536: mov r9, qword ptr [rbp - 0x48]
    r9 = v4977;

    // 0x14261653e: add rdx, rbx
    rdx = v5986;

    // 0x142616541: neg rdx
    rdx = t140;

    // 0x142616544: mov r11, qword ptr [rbp - 0x10]
    r11 = v5273;

    // 0x14261654c: mov rsi, r8
    rsi = v5828;

    // 0x14261654f: mov r14, qword ptr [rbp - 0x40]
    r14 = v5542;

    // 0x142616553: or rsi, r14
    rsi = v6040;

    // 0x142616556: mov rax, qword ptr [rbp - 0x60]
    rax = v3011;

    // 0x14261655a: sub rax, rdi
    rax = t141;

    // 0x14261655d: sub rax, rbx
    rax = v6051;

    // 0x142616560: sub rax, rdx
    rax = v6059;

    // 0x142616567: add rbx, rdi
    rbx = v6008;

    // 0x14261656a: add rbx, rdx
    rbx = v6079;

    // 0x14261656d: add rbx, rax
    rbx = v6087;

    // 0x142616570: mov rax, qword ptr [rbp - 0x108]
    rax = v2996;

    // 0x142616577: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2962;

    // 0x14261657e: sub rdx, rax
    rdx = t142;

    // 0x142616581: imul rdx, rcx
    rdx = v6107;

    // 0x142616585: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3573;

    // 0x142616589: sub rsi, rax
    rsi = t142;

    // 0x14261658c: sub rsi, rdx
    rsi = t143;

    // 0x142616593: add rsi, rdx
    rsi = v6115;

    // 0x1426165a0: imul r10, rax
    r10 = t144;

    // 0x1426165a4: lea rdx, [rsi + rax]
    rdx = t145;

    // 0x1426165a8: mov rcx, r11
    rcx = v6032;

    // 0x1426165ab: or rcx, r14
    rcx = v6040;

    // 0x1426165ae: sub r10, rsi
    r10 = t146;

    // 0x1426165b1: neg rsi
    rsi = t147;

    // 0x1426165b8: add rdx, rsi
    rdx = v6155;

    // 0x1426165bb: sub r10, rsi
    r10 = v6166;

    // 0x1426165c2: add r10, rdx
    r10 = v6186;

    // 0x1426165d2: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4672;

    // 0x1426165ea: sub rsi, qword ptr [rbp - 0x88]
    rsi = t148;

    // 0x1426165f1: mov r14, qword ptr [rbp - 0x110]
    r14 = v3037;

    // 0x1426165f8: lea r9, [rsi + r14]
    r9 = t149;

    // 0x1426165fc: sub r9, rdx
    r9 = t150;

    // 0x1426165ff: mov al, byte ptr [rbp - 1]
    rax = t151;

    // 0x142616602: mov edi, eax
    rdi = t152;

    // 0x142616608: or dil, r15b
    rdi = t153;

    // 0x142616612: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x142616619: mov r11, qword ptr [rbp - 0x18]
    r11 = v5927;

    // 0x14261662b: setne bl
    rbx = t154;

    // 0x14261662e: or bl, r15b
    rbx = t154;

    // 0x142616631: and bl, dil
    rbx = t155;

    // 0x142616634: or al, byte ptr [rbp - 3]
    rax = t156;

    // 0x142616641: mov r11, qword ptr [rbp - 0x48]
    r11 = v4977;

    // 0x142616645: or rdi, r11
    rdi = v6346;

    // 0x142616648: or rdi, rcx
    rdi = v6159;

    // 0x142616659: imul rcx, r14
    rcx = t157;

    // 0x14261665d: add rcx, rsi
    rcx = t158;

    // 0x142616660: sub rcx, rdx
    rcx = t159;

    // 0x142616663: add rdx, qword ptr [rbp - 0x88]
    rdx = t160;

    // 0x14261666a: sub rcx, rdi
    rcx = v6380;

    // 0x14261666d: add rdx, rdi
    rdx = v6388;

    // 0x14261667a: add rsi, rdx
    rsi = t161;

    // 0x142616681: add rsi, rcx
    rsi = v6414;

    // 0x142616696: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3050;

    // 0x1426166a5: add rcx, rdx
    rcx = v6447;

    // 0x1426166ba: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3063;

    // 0x1426166c9: add rcx, rdx
    rcx = v6478;

    // 0x1426166de: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3078;

    // 0x1426166ed: add rcx, rdx
    rcx = v6509;

    // 0x142616702: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3091;

    // 0x142616706: imul rcx, rdx
    rcx = t162;

    // 0x14261670e: add rcx, rdx
    rcx = v6540;

    // 0x142616719: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3117;

    // 0x142616720: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3447;

    // 0x142616727: sub rcx, rdx
    rcx = v6569;

    // 0x14261672a: mov r14, qword ptr [rbp - 0x10]
    r14 = v5273;

    // 0x142616735: add r10, rdx
    r10 = v6571;

    // 0x142616742: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3104;

    // 0x142616749: imul rcx, rdx
    rcx = t163;

    // 0x14261674d: sub rdx, r10
    rdx = v6604;

    // 0x142616750: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5542;

    // 0x142616758: sub rcx, r10
    rcx = v6606;

    // 0x14261675b: sub rcx, rdx
    rcx = v6624;

    // 0x14261675e: add rdx, r10
    rdx = v6594;

    // 0x142616765: add rdx, rcx
    rdx = v6648;

    // 0x14261677a: mov r9, qword ptr [rbp - 0x80]
    r9 = v2891;

    // 0x1426167d5: add rdx, r13
    rdx = t164;

    // 0x1426167d8: mov edi, edx
    rdi = t165;

    // 0x1426167da: sub edi, ecx
    rdi = t165;

    // 0x1426167dc: add edi, esi
    rdi = t166;

    // 0x1426167ff: shr rdx, 0x20
    rdx = t167;

    // 0x142616803: sub edx, ecx
    rdx = t168;

    // 0x142616829: mov rax, qword ptr [rbp - 0xe8]
    rax = v4275;

    // 0x142616830: imul rcx, rax
    rcx = t169;

    // 0x14261683e: imul rsi, rax
    rsi = t170;

    // 0x14261684c: add rdx, rsi
    rdx = t171;

    // 0x14261684f: imul rdx, qword ptr [rbp - 0x78]
    rdx = v6920;

    // 0x142616854: sub rsi, rdx
    rsi = t172;

    // 0x142616861: add rdi, rsi
    rdi = t173;

    // 0x142616869: sub rsi, rdi
    rsi = v6932;

    // 0x142616876: add r9, rsi
    r9 = t174;

    // 0x14261687d: sub rsi, r9
    rsi = v6954;

    // 0x14261688a: add r10, rsi
    r10 = t175;

    // 0x142616891: sub rsi, r10
    rsi = v6976;

    // 0x14261689e: add r11, rsi
    r11 = t176;

    // 0x1426168a5: sub rsi, r11
    rsi = v6998;

    // 0x1426168b2: add rbx, rsi
    rbx = t177;

    // 0x1426168b9: add rcx, qword ptr [rbp - 0x90]
    rcx = t178;

    // 0x1426168c0: add rcx, rdx
    rcx = t179;

    // 0x1426168c3: add rcx, rdi
    rcx = v7050;

    // 0x1426168c6: add rcx, r9
    rcx = v7058;

    // 0x1426168c9: add rcx, r10
    rcx = v7066;

    // 0x1426168cc: add rcx, r11
    rcx = v7074;

    // 0x1426168cf: add rcx, rbx
    rcx = v7082;

    // 0x1426168dc: add rdx, rcx
    rdx = t180;

    // 0x1426168df: add rdx, qword ptr [rbp - 0x18]
    rdx = t181;

    // 0x1426168ea: pop rbp
    rbp = v2057;

    // 0x1403d0a8a: mov rsp, r12
    rsp = v6275;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6095;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6206;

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
    r9 = v6426;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6457;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6488;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6519;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6550;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6652;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d0a9a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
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
    *(uint8_t*)0x7fff001fee77 = t189;
    *(uint8_t*)0x7fff001fee76 = t190;
    *(uint8_t*)0x7fff001fee75 = t191;
    *(uint8_t*)0x7fff001fee74 = t192;
    *(uint8_t*)0x7fff001fee73 = t193;
    *(uint8_t*)0x7fff001fee72 = t194;
    *(uint8_t*)0x7fff001fee71 = t195;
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
    *(uint8_t*)0x7fff001fee97 = t196;
    *(uint8_t*)0x7fff001fee96 = t197;
    *(uint8_t*)0x7fff001fee95 = t198;
    *(uint8_t*)0x7fff001fee94 = t199;
    *(uint8_t*)0x7fff001fee93 = t200;
    *(uint8_t*)0x7fff001fee92 = t201;
    *(uint8_t*)0x7fff001fee91 = t202;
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
    *(uint8_t*)0x7fff001feecf = t203;
    *(uint8_t*)0x7fff001feece = t204;
    *(uint8_t*)0x7fff001feecd = t205;
    *(uint8_t*)0x7fff001feecc = t206;
    *(uint8_t*)0x7fff001feecb = t207;
    *(uint8_t*)0x7fff001feeca = t208;
    *(uint8_t*)0x7fff001feec9 = t209;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t210;
    *(uint8_t*)0x7fff001fee26 = t211;
    *(uint8_t*)0x7fff001fee25 = t212;
    *(uint8_t*)0x7fff001fee24 = t213;
    *(uint8_t*)0x7fff001fee23 = t214;
    *(uint8_t*)0x7fff001fee22 = t215;
    *(uint8_t*)0x7fff001fee21 = t216;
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
    *(uint8_t*)0x7fff001fef2f = t217;
    *(uint8_t*)0x7fff001fef2e = t218;
    *(uint8_t*)0x7fff001fef2d = t219;
    *(uint8_t*)0x7fff001fef2c = t220;
    *(uint8_t*)0x7fff001fef2b = t221;
    *(uint8_t*)0x7fff001fef2a = t222;
    *(uint8_t*)0x7fff001fef29 = t223;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t224;
    *(uint8_t*)0x7fff001fef3e = t225;
    *(uint8_t*)0x7fff001fef3d = t226;
    *(uint8_t*)0x7fff001fef3c = t227;
    *(uint8_t*)0x7fff001fef3b = t228;
    *(uint8_t*)0x7fff001fef3a = t229;
    *(uint8_t*)0x7fff001fef39 = t230;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t231;
    *(uint8_t*)0x7fff001fef46 = t232;
    *(uint8_t*)0x7fff001fef45 = t233;
    *(uint8_t*)0x7fff001fef44 = t234;
    *(uint8_t*)0x7fff001fef43 = t235;
    *(uint8_t*)0x7fff001fef42 = t236;
    *(uint8_t*)0x7fff001fef41 = t237;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t238;
    *(uint8_t*)0x7fff001fef66 = t239;
    *(uint8_t*)0x7fff001fef65 = t240;
    *(uint8_t*)0x7fff001fef64 = t241;
    *(uint8_t*)0x7fff001fef63 = t242;
    *(uint8_t*)0x7fff001fef62 = t243;
    *(uint8_t*)0x7fff001fef61 = t244;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t245;
    *(uint8_t*)0x7fff001fef96 = t246;
    *(uint8_t*)0x7fff001fef95 = t247;
    *(uint8_t*)0x7fff001fef94 = t248;
    *(uint8_t*)0x7fff001fef93 = t249;
    *(uint8_t*)0x7fff001fef92 = t250;
    *(uint8_t*)0x7fff001fef91 = t251;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t252;
    *(uint8_t*)0x7fff001fef9e = t253;
    *(uint8_t*)0x7fff001fef9d = t254;
    *(uint8_t*)0x7fff001fef9c = t255;
    *(uint8_t*)0x7fff001fef9b = t256;
    *(uint8_t*)0x7fff001fef9a = t257;
    *(uint8_t*)0x7fff001fef99 = t258;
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
    *(uint8_t*)0x7fff001fefb7 = t259;
    *(uint8_t*)0x7fff001fefb6 = t260;
    *(uint8_t*)0x7fff001fefb5 = t261;
    *(uint8_t*)0x7fff001fefb4 = t262;
    *(uint8_t*)0x7fff001fefb3 = t263;
    *(uint8_t*)0x7fff001fefb2 = t264;
    *(uint8_t*)0x7fff001fefb1 = t265;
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

    // 0x14041fdaa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423285fc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14232860d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142615a72: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142615abe: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xbdef53883a0d69e9;

    // 0x142615ac5: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x142615ad6: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xbdef53883a0d69ea;

    // 0x142615aed: cmp r13, r8
    *(bytes<0>*)<sym> = 0x15a98a36aa9aed8;

    // 0x142615af8: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x7e;
    *(uint8_t*)0x7fff001fedb6 = 0x2;
    *(uint8_t*)0x7fff001fedb5 = 0x8;
    *(uint8_t*)0x7fff001fedb4 = 0x8a;
    *(uint8_t*)0x7fff001fedb3 = 0x75;
    *(uint8_t*)0x7fff001fedb2 = 0xbb;
    *(uint8_t*)0x7fff001fedb1 = 0x11;
    *(uint64_t*)0x7fff001fedb0 = v2891;

    // 0x142615b06: cmp r13, r8
    *(bytes<0>*)<sym> = 0x15a98a36aa9aed7;

    // 0x142615b0c: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142615b40: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2962;

    // 0x142615b4c: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t266;
    *(uint8_t*)0x7fff001fed3e = t267;
    *(uint8_t*)0x7fff001fed3d = t268;
    *(uint8_t*)0x7fff001fed3c = t269;
    *(uint8_t*)0x7fff001fed3b = t270;
    *(uint8_t*)0x7fff001fed3a = t271;
    *(uint8_t*)0x7fff001fed39 = t272;
    *(uint64_t*)0x7fff001fed38 = v2983;

    // 0x142615b58: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t273;
    *(uint8_t*)0x7fff001fed2e = t274;
    *(uint8_t*)0x7fff001fed2d = t275;
    *(uint8_t*)0x7fff001fed2c = t276;
    *(uint8_t*)0x7fff001fed2b = t277;
    *(uint8_t*)0x7fff001fed2a = t278;
    *(uint8_t*)0x7fff001fed29 = t279;
    *(uint64_t*)0x7fff001fed28 = v2996;

    // 0x142615b6c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t280;
    *(uint8_t*)0x7fff001fedd6 = t281;
    *(uint8_t*)0x7fff001fedd5 = t282;
    *(uint8_t*)0x7fff001fedd4 = t283;
    *(uint8_t*)0x7fff001fedd3 = t284;
    *(uint8_t*)0x7fff001fedd2 = t285;
    *(uint8_t*)0x7fff001fedd1 = t286;
    *(uint64_t*)0x7fff001fedd0 = v3011;

    // 0x142615b78: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3024;

    // 0x142615b87: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t287;
    *(uint8_t*)0x7fff001fed26 = t288;
    *(uint8_t*)0x7fff001fed25 = t289;
    *(uint8_t*)0x7fff001fed24 = t290;
    *(uint8_t*)0x7fff001fed23 = t291;
    *(uint8_t*)0x7fff001fed22 = t292;
    *(uint8_t*)0x7fff001fed21 = t293;
    *(uint64_t*)0x7fff001fed20 = v3037;

    // 0x142615b96: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3050;

    // 0x142615ba5: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3063;

    // 0x142615bbc: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3078;

    // 0x142615bcb: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t294;
    *(uint8_t*)0x7fff001fedc6 = t295;
    *(uint8_t*)0x7fff001fedc5 = t296;
    *(uint8_t*)0x7fff001fedc4 = t297;
    *(uint8_t*)0x7fff001fedc3 = t298;
    *(uint8_t*)0x7fff001fedc2 = t299;
    *(uint8_t*)0x7fff001fedc1 = t300;
    *(uint64_t*)0x7fff001fedc0 = v3091;

    // 0x142615bd7: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t301;
    *(uint8_t*)0x7fff001fecf6 = t302;
    *(uint8_t*)0x7fff001fecf5 = t303;
    *(uint8_t*)0x7fff001fecf4 = t304;
    *(uint8_t*)0x7fff001fecf3 = t305;
    *(uint8_t*)0x7fff001fecf2 = t306;
    *(uint8_t*)0x7fff001fecf1 = t307;
    *(uint64_t*)0x7fff001fecf0 = v3104;

    // 0x142615be6: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t308;
    *(uint8_t*)0x7fff001fecfe = t309;
    *(uint8_t*)0x7fff001fecfd = t310;
    *(uint8_t*)0x7fff001fecfc = t311;
    *(uint8_t*)0x7fff001fecfb = t312;
    *(uint8_t*)0x7fff001fecfa = t313;
    *(uint8_t*)0x7fff001fecf9 = t314;
    *(uint64_t*)0x7fff001fecf8 = v3117;

    // 0x142615bf7: mov qword ptr [r9 + rdx], r15
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v2970;

    // 0x142615c46: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3201;

    // 0x142615c63: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x77913d138d084a86;

    // 0x142615c71: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t315;
    *(uint8_t*)0x7fff001fedae = t316;
    *(uint8_t*)0x7fff001fedad = t317;
    *(uint8_t*)0x7fff001fedac = t318;
    *(uint8_t*)0x7fff001fedab = t319;
    *(uint8_t*)0x7fff001fedaa = t320;
    *(uint8_t*)0x7fff001feda9 = t321;
    *(uint64_t*)0x7fff001feda8 = v3076;

    // 0x142615cac: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3324;

    // 0x142615d14: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3447;

    // 0x142615d4c: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2889;

    // 0x142615dd7: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2927;

    // 0x142615de2: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3697;

    // 0x142615e17: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3573;

    // 0x142615e4c: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3571;

    // 0x142615e56: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3844;

    // 0x142615e8b: mov ecx, edx
    *(bytes<0>*)<sym> = t322;

    // 0x142615eba: mov ecx, edx
    *(bytes<0>*)<sym> = t323;

    // 0x142615ef9: mov ecx, edx
    *(bytes<0>*)<sym> = t324;

    // 0x142615f30: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x142615f3f: mov ecx, edx
    *(bytes<0>*)<sym> = t325;

    // 0x142615f5f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4166;

    // 0x142615f91: mov ecx, edx
    *(bytes<0>*)<sym> = t326;

    // 0x142615faa: cmp r12, rax
    *(bytes<0>*)<sym> = t327;

    // 0x142615fb5: and eax, ebx
    *(bytes<0>*)<sym> = t328;

    // 0x142615fba: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t329;
    *(uint8_t*)0x7fff001fed4e = t330;
    *(uint8_t*)0x7fff001fed4d = t331;
    *(uint8_t*)0x7fff001fed4c = t332;
    *(uint8_t*)0x7fff001fed4b = t333;
    *(uint8_t*)0x7fff001fed4a = t334;
    *(uint8_t*)0x7fff001fed49 = t335;
    *(uint64_t*)0x7fff001fed48 = v4275;

    // 0x142616061: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x8d;
    *(uint8_t*)0x7fff001fed6e = 0x79;
    *(uint8_t*)0x7fff001fed6d = 0x1e;
    *(uint8_t*)0x7fff001fed6c = 0x63;
    *(uint8_t*)0x7fff001fed6b = 0x17;
    *(uint8_t*)0x7fff001fed6a = 0x6;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v4475;

    // 0x14261607f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xea;
    *(uint8_t*)0x7fff001fed66 = 0xa6;
    *(uint8_t*)0x7fff001fed65 = 0x1;
    *(uint8_t*)0x7fff001fed64 = 0xe0;
    *(uint8_t*)0x7fff001fed63 = 0x6a;
    *(uint8_t*)0x7fff001fed62 = 0xb7;
    *(uint8_t*)0x7fff001fed61 = 0x1e;
    *(uint64_t*)0x7fff001fed60 = v4515;

    // 0x142616093: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xa6;

    // 0x1426160a0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4556;

    // 0x142616102: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x5e;
    *(uint8_t*)0x7fff001fed7e = 0x27;
    *(uint8_t*)0x7fff001fed7d = 0xc4;
    *(uint8_t*)0x7fff001fed7c = 0x50;
    *(uint8_t*)0x7fff001fed7b = 0x11;
    *(uint8_t*)0x7fff001fed7a = 0x6b;
    *(uint8_t*)0x7fff001fed79 = 0x26;
    *(uint64_t*)0x7fff001fed78 = v4672;

    // 0x142616119: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4696;

    // 0x142616185: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x62;
    *(uint8_t*)0x7fff001fedfe = 0x74;
    *(uint8_t*)0x7fff001fedfd = 0xa2;
    *(uint8_t*)0x7fff001fedfc = 0x1a;
    *(uint8_t*)0x7fff001fedfb = 0x29;
    *(uint8_t*)0x7fff001fedfa = 0xa2;
    *(uint8_t*)0x7fff001fedf9 = 0x4c;
    *(uint64_t*)0x7fff001fedf8 = v4537;

    // 0x1426161f0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4977;

    // 0x142616207: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x56d20ecd7eac4f02;

    // 0x14261620f: mov dword ptr [rbp - 0x2c], edx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x142616255: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2fb8526f986bbc31;

    // 0x14261625d: mov dword ptr [rbp - 0x24], edx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1426162a1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7557bcf27373d211;

    // 0x1426162a9: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1426162da: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5273;

    // 0x1426162e8: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x3e;
    *(uint8_t*)0x7fff001fed86 = 0xfb;
    *(uint8_t*)0x7fff001fed85 = 0x67;
    *(uint8_t*)0x7fff001fed84 = 0x33;
    *(uint8_t*)0x7fff001fed83 = 0xe0;
    *(uint8_t*)0x7fff001fed82 = 0x31;
    *(uint8_t*)0x7fff001fed81 = 0x9e;
    *(uint64_t*)0x7fff001fed80 = v5302;

    // 0x1426162f5: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t336;
    *(uint8_t*)0x7fff001fed9e = t337;
    *(uint8_t*)0x7fff001fed9d = t338;
    *(uint8_t*)0x7fff001fed9c = t339;
    *(uint8_t*)0x7fff001fed9b = t340;
    *(uint8_t*)0x7fff001fed9a = t341;
    *(uint8_t*)0x7fff001fed99 = t342;
    *(uint64_t*)0x7fff001fed98 = v4806;

    // 0x142616302: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4990;

    // 0x142616348: mov ecx, edx
    *(bytes<0>*)<sym> = t343;

    // 0x142616376: mov ecx, edx
    *(bytes<0>*)<sym> = t344;

    // 0x1426163af: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5542;

    // 0x1426163c7: cmp r12, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x1426163f1: mov ecx, r12d
    *(bytes<0>*)<sym> = t346;

    // 0x142616411: cmp r13, rcx
    *(bytes<0>*)<sym> = t347;

    // 0x14261643e: mov ecx, edx
    *(bytes<0>*)<sym> = t348;

    // 0x142616455: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5723;

    // 0x142616470: cmp r13, rcx
    *(bytes<0>*)<sym> = t349;

    // 0x14261649a: mov ecx, edi
    *(bytes<0>*)<sym> = t350;

    // 0x14261649f: and r8d, r12d
    *(bytes<0>*)<sym> = t351;

    // 0x1426164ee: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t352;
    *(uint8_t*)0x7fff001fee1e = t353;
    *(uint8_t*)0x7fff001fee1d = t354;
    *(uint8_t*)0x7fff001fee1c = t355;
    *(uint8_t*)0x7fff001fee1b = t356;
    *(uint8_t*)0x7fff001fee1a = t357;
    *(uint8_t*)0x7fff001fee19 = t358;
    *(uint64_t*)0x7fff001fee18 = v5927;

    // 0x142616602: mov edi, eax
    *(bytes<0>*)<sym> = t359;

    // 0x14261661d: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t360;
    *(uint8_t*)0x7fff001fee46 = t361;
    *(uint8_t*)0x7fff001fee45 = t362;
    *(uint8_t*)0x7fff001fee44 = t363;
    *(uint8_t*)0x7fff001fee43 = t364;
    *(uint8_t*)0x7fff001fee42 = t365;
    *(uint8_t*)0x7fff001fee41 = t366;
    *(uint64_t*)0x7fff001fee40 = v6277;

    // 0x142616621: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
    *(uint64_t*)0x7fff001fee48 = v6095;

    // 0x142616626: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t374;
    *(uint8_t*)0x7fff001fee76 = t375;
    *(uint8_t*)0x7fff001fee75 = t376;
    *(uint8_t*)0x7fff001fee74 = t377;
    *(uint8_t*)0x7fff001fee73 = t378;
    *(uint8_t*)0x7fff001fee72 = t379;
    *(uint8_t*)0x7fff001fee71 = t380;
    *(uint64_t*)0x7fff001fee70 = v6206;

    // 0x142616684: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t381;
    *(uint8_t*)0x7fff001fef2e = t382;
    *(uint8_t*)0x7fff001fef2d = t383;
    *(uint8_t*)0x7fff001fef2c = t384;
    *(uint8_t*)0x7fff001fef2b = t385;
    *(uint8_t*)0x7fff001fef2a = t386;
    *(uint8_t*)0x7fff001fef29 = t387;
    *(uint64_t*)0x7fff001fef28 = v6426;

    // 0x1426166a8: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6457;

    // 0x1426166cc: mov qword ptr [r12 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6488;

    // 0x1426166f0: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6519;

    // 0x142616711: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t388;
    *(uint8_t*)0x7fff001fef96 = t389;
    *(uint8_t*)0x7fff001fef95 = t390;
    *(uint8_t*)0x7fff001fef94 = t391;
    *(uint8_t*)0x7fff001fef93 = t392;
    *(uint8_t*)0x7fff001fef92 = t393;
    *(uint8_t*)0x7fff001fef91 = t394;
    *(uint64_t*)0x7fff001fef90 = v6550;

    // 0x142616768: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6652;

    // 0x1426167b2: mov dword ptr [r12 + 0x198], edx
    *(uint8_t*)0x7fff001fefdb = 0xbf;
    *(uint8_t*)0x7fff001fefda = 0x35;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint32_t*)0x7fff001fefd8 = 0xbf3500f4;

    // 0x1426167d8: mov edi, edx
    *(bytes<0>*)<sym> = t395;

    // 0x1426167dc: add edi, esi
    *(bytes<0>*)<sym> = t396;

    // 0x1426167ea: mov dword ptr [r12 + 0x19c], ecx
    *(uint8_t*)0x7fff001fefdf = 0x5a;
    *(uint8_t*)0x7fff001fefde = 0x26;
    *(uint8_t*)0x7fff001fefdd = 0xd4;
    *(uint8_t*)0x7fff001fefdc = 0xcf;
    *(uint32_t*)0x7fff001fefdc = 0x5a26d4cf;

    // 0x142616803: sub edx, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x14261680b: mov dword ptr [r12 + 0x1a0], edx
    *(uint8_t*)0x7fff001fefe3 = 0xa6;
    *(uint8_t*)0x7fff001fefe2 = 0x50;
    *(uint8_t*)0x7fff001fefe1 = 0x8d;
    *(uint8_t*)0x7fff001fefe0 = 0xab;
    *(uint32_t*)0x7fff001fefe0 = 0xa6508dab;

    // 0x142616817: mov dword ptr [r12 + 0x1a4], ecx
    *(uint8_t*)0x7fff001fefe7 = 0xe;
    *(uint8_t*)0x7fff001fefe6 = 0x1e;
    *(uint8_t*)0x7fff001fefe5 = 0xd9;
    *(uint8_t*)0x7fff001fefe4 = 0x2f;
    *(uint32_t*)0x7fff001fefe4 = 0xe1ed92f;

    // 0x1403d0a8d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa;
    *(uint64_t*)0x7fff001fee38 = 0x1403d0a92;

    // 0x1403d0a9a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa;
    *(uint64_t*)0x7fff001feff8 = 0x1403d0a9e;

    // 0x17c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
