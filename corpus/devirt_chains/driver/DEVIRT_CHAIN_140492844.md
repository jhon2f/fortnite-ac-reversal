# Devirtualized pseudocode — chain driver_140492844

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140492844` |
| seed | `0x48710abb5ca20749` |
| insns_emulated | `4000` |
| expected_insns | `1156` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25b84` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1119 |
| raw mem_writes | 6811 |
| stmts after lifting | 2524 |
| constant-only writes before fold | 1540 |
| constant-only writes after fold  | 1540 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 862 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25b86
```

## CSE common sub-expressions

```
    t1 = (v2809 * v2794)
    t2 = zext<?>(v2815)
    t3 = zext<?>(v2818)
    t4 = zext<?>(v2823)
    t5 = zext<?>(v2831)
    t6 = (v2839 >> 0x18)
    t7 = zext<?>(v2848)
    t8 = zext<?>(v2851)
    t9 = (v2859 >> 0x18)
   t10 = concat(0x0, (((~(v2877) & ~(v2881)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v2885)
   t12 = zext<?>(v2894)
   t13 = zext<?>(v2905)
   t14 = (v2895 << 0x18)
   t15 = (v2832 | v2913)
   t16 = (v2792 >> 0x30)
   t17 = (v2811 >> 0x30)
   t18 = zext<?>(v2941)
   t19 = concat(0x0, (((~(v2959) & ~(v2963)) == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, ((v2979 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v2983)
   t22 = zext<?>(v2991)
   t23 = zext<?>(v2999)
   t24 = (v3000 << 0x30)
   t25 = (v2920 & v3015)
   t26 = (v3017 | v3008)
   t27 = (v3080 - v3024)
   t28 = (v7035 - v7037)
   t29 = -(v7037)
   t30 = concat(extract<63:8>(v7039), 0x1)
   t31 = zext<?>(v7300)
   t32 = zext<?>(v7308)
   t33 = zext<?>(v7332)
   t34 = (v7367 >> 0x18)
   t35 = zext<?>(v7376)
   t36 = zext<?>(v7379)
   t37 = concat(0x0, (((~(v7396) & ~(v7400)) == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, (((~(v7413) & ~(v7417)) == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v7421)
   t40 = zext<?>(v7434)
   t41 = zext<?>(v7442)
   t42 = zext<?>(v7451)
   t43 = zext<?>(v7460)
   t44 = (v7452 << 0x18)
   t45 = (v7489 >> 0x30)
   t46 = zext<?>(v7509)
   t47 = concat(0x0, (((~(v7533) & ~(v7537)) == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v7558)
   t49 = concat(0x0, ((v7579 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v7583)
   t51 = zext<?>(v7591)
   t52 = concat(0x0, (((~(v7608) & ~(v7612)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v7679)
   t54 = zext<?>(v7688)
   t55 = concat(0x0, ((v7709 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v7713)
   t57 = zext<?>(v7721)
   t58 = zext<?>(v7729)
   t59 = zext<?>(v7738)
   t60 = zext<?>(v7747)
   t61 = zext<?>(v7756)
   t62 = (v7482 & v7765)
   t63 = (v7757 << 0x30)
   t64 = (v7767 | v7774)
   t65 = (v7813 - v7781)
   t66 = (v7833 & v7831)
   t67 = (v7803 & v7831)
   t68 = (v7856 >> 0x24)
   t69 = zext<?>(v7869)
   t70 = zext<?>(v7885)
   t71 = zext<?>(v7909)
   t72 = (v7910 << 0x24)
   t73 = (v7858 - v7925)
   t74 = (v7932 - v7781)
   t75 = (v8003 + v8025)
   t76 = (v8015 - v8025)
   t77 = (v8189 * v8191)
   t78 = (v8203 * v8201)
   t79 = (v8205 + v8193)
   t80 = (v8197 * v8187)
   t81 = (v8221 * v8191)
   t82 = (v8191 * v8201)
   t83 = (v8223 + v8217)
   t84 = (v8227 + v8217)
   t85 = (v8881 * v8879)
   t86 = (v8887 >> 0x20)
   t87 = (v8896 >> 0x3c)
   t88 = (v8889 >> (zext<64>(extract<7:0>(v8898)) & 0x3f))
   t89 = (v8905 ^ v8883)
   t90 = (v8914 * v8879)
   t91 = (v8921 ^ v8875)
   t92 = (v8946 * v8925)
   t93 = -(v8948)
   t94 = (v8964 * v8925)
   t95 = (v8970 ^ v8875)
   t96 = (v8972 ^ v8966)
   t97 = (v8986 * v8925)
   t98 = (v8992 - v8988)
   t99 = extract<63:56>(v2048)
  t100 = extract<55:48>(v2048)
  t101 = extract<47:40>(v2048)
  t102 = extract<39:32>(v2048)
  t103 = extract<31:24>(v2048)
  t104 = extract<23:16>(v2048)
  t105 = extract<15:8>(v2048)
  t106 = extract<63:56>(v2050)
  t107 = extract<55:48>(v2050)
  t108 = extract<47:40>(v2050)
  t109 = extract<39:32>(v2050)
  t110 = extract<31:24>(v2050)
  t111 = extract<23:16>(v2050)
  t112 = extract<15:8>(v2050)
  t113 = extract<63:56>(v2054)
  t114 = extract<55:48>(v2054)
  t115 = extract<47:40>(v2054)
  t116 = extract<39:32>(v2054)
  t117 = extract<31:24>(v2054)
  t118 = extract<23:16>(v2054)
  t119 = extract<15:8>(v2054)
  t120 = extract<63:56>(v2058)
  t121 = extract<55:48>(v2058)
  t122 = extract<47:40>(v2058)
  t123 = extract<39:32>(v2058)
  t124 = extract<31:24>(v2058)
  t125 = extract<23:16>(v2058)
  t126 = extract<15:8>(v2058)
  t127 = extract<63:56>(v2056)
  t128 = extract<55:48>(v2056)
  t129 = extract<47:40>(v2056)
  t130 = extract<39:32>(v2056)
  t131 = extract<31:24>(v2056)
  t132 = extract<23:16>(v2056)
  t133 = extract<15:8>(v2056)
  t134 = extract<63:56>(v2051)
  t135 = extract<55:48>(v2051)
  t136 = extract<47:40>(v2051)
  t137 = extract<39:32>(v2051)
  t138 = extract<31:24>(v2051)
  t139 = extract<23:16>(v2051)
  t140 = extract<15:8>(v2051)
  t141 = extract<63:56>(v2053)
  t142 = extract<55:48>(v2053)
  t143 = extract<47:40>(v2053)
  t144 = extract<39:32>(v2053)
  t145 = extract<31:24>(v2053)
  t146 = extract<23:16>(v2053)
  t147 = extract<15:8>(v2053)
  t148 = extract<63:56>(v2055)
  t149 = extract<55:48>(v2055)
  t150 = extract<47:40>(v2055)
  t151 = extract<39:32>(v2055)
  t152 = extract<31:24>(v2055)
  t153 = extract<23:16>(v2055)
  t154 = extract<15:8>(v2055)
  t155 = extract<63:56>(v2057)
  t156 = extract<55:48>(v2057)
  t157 = extract<47:40>(v2057)
  t158 = extract<39:32>(v2057)
  t159 = extract<31:24>(v2057)
  t160 = extract<23:16>(v2057)
  t161 = extract<15:8>(v2057)
  t162 = extract<63:56>(v2403)
  t163 = extract<55:48>(v2403)
  t164 = extract<47:40>(v2403)
  t165 = extract<39:32>(v2403)
  t166 = extract<31:24>(v2403)
  t167 = extract<23:16>(v2403)
  t168 = extract<15:8>(v2403)
  t169 = extract<63:56>(v2059)
  t170 = extract<55:48>(v2059)
  t171 = extract<47:40>(v2059)
  t172 = extract<39:32>(v2059)
  t173 = extract<31:24>(v2059)
  t174 = extract<23:16>(v2059)
  t175 = extract<15:8>(v2059)
  t176 = extract<63:56>(v2049)
  t177 = extract<55:48>(v2049)
  t178 = extract<47:40>(v2049)
  t179 = extract<39:32>(v2049)
  t180 = extract<31:24>(v2049)
  t181 = extract<23:16>(v2049)
  t182 = extract<15:8>(v2049)
  t183 = extract<63:56>(v2794)
  t184 = extract<55:48>(v2794)
  t185 = extract<47:40>(v2794)
  t186 = extract<39:32>(v2794)
  t187 = extract<31:24>(v2794)
  t188 = extract<23:16>(v2794)
  t189 = extract<15:8>(v2794)
  t190 = extract<31:0>((v2811 + v2792))
  t191 = extract<31:0>(v2792)
  t192 = (v2818 & 0xffffff)
  t193 = (v2815 & 0xffffff)
  t194 = extract<31:0>(v2841)
  t195 = (v2848 & 0xffffff)
  t196 = (v2823 - v2831)
  t197 = (extract<31:0>(v2861) + extract<31:0>(v2883))
  t198 = (extract<31:0>(v2841) + v2885)
  t199 = (v2894 & 0xffffff)
  t200 = (extract<31:0>(v2934) + extract<31:0>(v2927))
  t201 = (v2851 - v2905)
  t202 = (v2885 & 0xffffff)
  t203 = (extract<31:0>(v2981) & extract<31:0>(v2883))
  t204 = (v2983 | extract<31:0>(v2965))
  t205 = (v2991 + v2941)
  t206 = extract<63:56>(v3090)
  t207 = extract<55:48>(v3090)
  t208 = extract<47:40>(v3090)
  t209 = extract<39:32>(v3090)
  t210 = extract<31:24>(v3090)
  t211 = extract<23:16>(v3090)
  t212 = extract<15:8>(v3090)
  t213 = extract<63:56>(v4318)
  t214 = extract<55:48>(v4318)
  t215 = extract<47:40>(v4318)
  t216 = extract<39:32>(v4318)
  t217 = extract<31:24>(v4318)
  t218 = extract<23:16>(v4318)
  t219 = extract<15:8>(v4318)
  t220 = extract<63:56>(v4346)
  t221 = extract<55:48>(v4346)
  t222 = extract<47:40>(v4346)
  t223 = extract<39:32>(v4346)
  t224 = extract<31:24>(v4346)
  t225 = extract<23:16>(v4346)
  t226 = extract<15:8>(v4346)
  t227 = extract<63:56>(v4359)
  t228 = extract<55:48>(v4359)
  t229 = extract<47:40>(v4359)
  t230 = extract<39:32>(v4359)
  t231 = extract<31:24>(v4359)
  t232 = extract<23:16>(v4359)
  t233 = extract<15:8>(v4359)
  t234 = extract<63:56>(v4372)
  t235 = extract<55:48>(v4372)
  t236 = extract<47:40>(v4372)
  t237 = extract<39:32>(v4372)
  t238 = extract<31:24>(v4372)
  t239 = extract<23:16>(v4372)
  t240 = extract<15:8>(v4372)
  t241 = extract<63:56>(v4411)
  t242 = extract<55:48>(v4411)
  t243 = extract<47:40>(v4411)
  t244 = extract<39:32>(v4411)
  t245 = extract<31:24>(v4411)
  t246 = extract<23:16>(v4411)
  t247 = extract<15:8>(v4411)
  t248 = extract<63:56>(v4424)
  t249 = extract<55:48>(v4424)
  t250 = extract<47:40>(v4424)
  t251 = extract<39:32>(v4424)
  t252 = extract<31:24>(v4424)
  t253 = extract<23:16>(v4424)
  t254 = extract<15:8>(v4424)
  t255 = extract<63:56>(v4437)
  t256 = extract<55:48>(v4437)
  t257 = extract<47:40>(v4437)
  t258 = extract<39:32>(v4437)
  t259 = extract<31:24>(v4437)
  t260 = extract<23:16>(v4437)
  t261 = extract<15:8>(v4437)
  t262 = extract<63:56>(v4450)
  t263 = extract<55:48>(v4450)
  t264 = extract<47:40>(v4450)
  t265 = extract<39:32>(v4450)
  t266 = extract<31:24>(v4450)
  t267 = extract<23:16>(v4450)
  t268 = extract<15:8>(v4450)
  t269 = extract<63:56>(v7275)
  t270 = extract<55:48>(v7275)
  t271 = extract<47:40>(v7275)
  t272 = extract<39:32>(v7275)
  t273 = extract<31:24>(v7275)
  t274 = extract<23:16>(v7275)
  t275 = extract<15:8>(v7275)
  t276 = extract<31:0>(v7298)
  t277 = (v7308 & 0xffffff)
  t278 = extract<31:0>(v7369)
  t279 = -(v7332)
  t280 = (v7376 + extract<31:0>(v7402))
  t281 = (v7421 & 0xffffff)
  t282 = (v7421 - v7379)
  t283 = (v7442 - extract<31:0>(v7419))
  t284 = (0xffffff & v7451)
  t285 = extract<31:24>(v7460)
  t286 = extract<23:16>(v7460)
  t287 = extract<15:8>(v7460)
  t288 = extract<31:0>(v7491)
  t289 = extract<31:24>(v7491)
  t290 = extract<23:16>(v7491)
  t291 = extract<15:8>(v7491)
  t292 = -(v7434)
  t293 = (extract<31:0>(v7369) + extract<31:0>(v7402))
  t294 = (v7558 & 0xffffff)
  t295 = (extract<31:0>(v7581) & extract<31:0>(v7402))
  t296 = (v7583 | extract<31:0>(v7539))
  t297 = (v7460 - v7434)
  t298 = extract<63:56>(v7157)
  t299 = extract<55:48>(v7157)
  t300 = extract<47:40>(v7157)
  t301 = extract<39:32>(v7157)
  t302 = extract<31:24>(v7157)
  t303 = extract<23:16>(v7157)
  t304 = extract<15:8>(v7157)
  t305 = extract<63:56>(v7664)
  t306 = extract<55:48>(v7664)
  t307 = extract<47:40>(v7664)
  t308 = extract<39:32>(v7664)
  t309 = extract<31:24>(v7664)
  t310 = extract<23:16>(v7664)
  t311 = extract<15:8>(v7664)
  t312 = (v7379 + extract<31:0>(v7419))
  t313 = -(v7679)
  t314 = (v7688 & 0xffffff)
  t315 = (extract<31:0>(v7711) & extract<31:0>(v7419))
  t316 = (v7713 | extract<31:0>(v7677))
  t317 = (v7721 + v7509)
  t318 = (v7738 + v7591)
  t319 = (v7747 - v7729)
  t320 = extract<31:0>(v7860)
  t321 = (v7842 - v7835)
  t322 = (extract<31:0>(v7860) + zext<?>(v7879))
  t323 = (v7885 - (v7869 + zext<?>(v7903)))
  t324 = extract<63:56>(v7976)
  t325 = extract<55:48>(v7976)
  t326 = extract<47:40>(v7976)
  t327 = extract<39:32>(v7976)
  t328 = extract<31:24>(v7976)
  t329 = extract<23:16>(v7976)
  t330 = extract<15:8>(v7976)
  t331 = extract<63:56>(v8049)
  t332 = extract<55:48>(v8049)
  t333 = extract<47:40>(v8049)
  t334 = extract<39:32>(v8049)
  t335 = extract<31:24>(v8049)
  t336 = extract<23:16>(v8049)
  t337 = extract<15:8>(v8049)
  t338 = extract<63:56>(v8097)
  t339 = extract<55:48>(v8097)
  t340 = extract<47:40>(v8097)
  t341 = extract<39:32>(v8097)
  t342 = extract<31:24>(v8097)
  t343 = extract<23:16>(v8097)
  t344 = extract<15:8>(v8097)
  t345 = extract<63:56>(v8275)
  t346 = extract<55:48>(v8275)
  t347 = extract<47:40>(v8275)
  t348 = extract<39:32>(v8275)
  t349 = extract<31:24>(v8275)
  t350 = extract<23:16>(v8275)
  t351 = extract<15:8>(v8275)
  t352 = extract<63:56>(v8294)
  t353 = extract<55:48>(v8294)
  t354 = extract<47:40>(v8294)
  t355 = extract<39:32>(v8294)
  t356 = extract<31:24>(v8294)
  t357 = extract<23:16>(v8294)
  t358 = extract<15:8>(v8294)
  t359 = extract<63:56>(v8753)
  t360 = extract<55:48>(v8753)
  t361 = extract<47:40>(v8753)
  t362 = extract<39:32>(v8753)
  t363 = extract<31:24>(v8753)
  t364 = extract<23:16>(v8753)
  t365 = extract<15:8>(v8753)
  t366 = extract<63:56>(v8761)
  t367 = extract<55:48>(v8761)
  t368 = extract<47:40>(v8761)
  t369 = extract<39:32>(v8761)
  t370 = extract<31:24>(v8761)
  t371 = extract<23:16>(v8761)
  t372 = extract<15:8>(v8761)
  t373 = extract<63:56>(v8793)
  t374 = extract<55:48>(v8793)
  t375 = extract<47:40>(v8793)
  t376 = extract<39:32>(v8793)
  t377 = extract<31:24>(v8793)
  t378 = extract<23:16>(v8793)
  t379 = extract<15:8>(v8793)
  t380 = extract<63:56>(v8791)
  t381 = extract<55:48>(v8791)
  t382 = extract<47:40>(v8791)
  t383 = extract<39:32>(v8791)
  t384 = extract<31:24>(v8791)
  t385 = extract<23:16>(v8791)
  t386 = extract<15:8>(v8791)
  t387 = extract<7:0>(v8939)
  t388 = (0x2 * extract<7:0>(v8939))
  t389 = (0x3 * extract<7:0>(v8939))
  t390 = (0x4 * extract<7:0>(v8939))
  t391 = (0x5 * extract<7:0>(v8939))
  t392 = (0x6 * extract<7:0>(v8939))
  t393 = (0x7 * extract<7:0>(v8939))
  t394 = (0x8 * extract<7:0>(v8939))
  t395 = (0x9 * extract<7:0>(v8939))
  t396 = (0xa * extract<7:0>(v8939))
  t397 = (0xb * extract<7:0>(v8939))
  t398 = (0xc * extract<7:0>(v8939))
  t399 = (0xd * extract<7:0>(v8939))
  t400 = (0xe * extract<7:0>(v8939))
  t401 = (0xf * extract<7:0>(v8939))
  t402 = (0x10 * extract<7:0>(v8939))
  t403 = (0x11 * extract<7:0>(v8939))
  t404 = (0x12 * extract<7:0>(v8939))
  t405 = (0x13 * extract<7:0>(v8939))
  t406 = (0x14 * extract<7:0>(v8939))
  t407 = (0x15 * extract<7:0>(v8939))
  t408 = (0x16 * extract<7:0>(v8939))
  t409 = (0x17 * extract<7:0>(v8939))
  t410 = (0x18 * extract<7:0>(v8939))
  t411 = (0x19 * extract<7:0>(v8939))
  t412 = (0x1a * extract<7:0>(v8939))
  t413 = (0x1b * extract<7:0>(v8939))
  t414 = (0x1c * extract<7:0>(v8939))
  t415 = (0x1d * extract<7:0>(v8939))
  t416 = (0x1e * extract<7:0>(v8939))
  t417 = (0x1f * extract<7:0>(v8939))
  t418 = (0x20 * extract<7:0>(v8939))
  t419 = (0x21 * extract<7:0>(v8939))
  t420 = (0x22 * extract<7:0>(v8939))
  t421 = (0x23 * extract<7:0>(v8939))
  t422 = (0x24 * extract<7:0>(v8939))
  t423 = (0x25 * extract<7:0>(v8939))
  t424 = (0x26 * extract<7:0>(v8939))
  t425 = (0x27 * extract<7:0>(v8939))
  t426 = (0x28 * extract<7:0>(v8939))
  t427 = (0x29 * extract<7:0>(v8939))
  t428 = (0x2a * extract<7:0>(v8939))
  t429 = (0x2b * extract<7:0>(v8939))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414aefa3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141da05f4: mov rbp, rsp
    rbp = v2770;

    // 0x141da05fe: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141da0603: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141da0612: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141da0624: imul rax, rdx
    rax = t1;

    // 0x141da0628: lea r14d, [rax + rcx]
    r14 = t2;

    // 0x141da062c: mov r8d, ecx
    r8 = t3;

    // 0x141da0634: and r8d, edx
    r8 = t4;

    // 0x141da0637: and r14d, edx
    r14 = t5;

    // 0x141da063a: mov r9, rcx
    r9 = v2792;

    // 0x141da063d: shr r9, 0x18
    r9 = t6;

    // 0x141da0641: mov ebx, r9d
    rbx = t7;

    // 0x141da0644: and ebx, edx
    rbx = t8;

    // 0x141da0646: mov rdi, rax
    rdi = v2811;

    // 0x141da0649: shr rdi, 0x18
    rdi = t9;

    // 0x141da0652: seta sil
    rsi = t10;

    // 0x141da0656: add edi, esi
    rdi = t11;

    // 0x141da0658: add r9d, edi
    r9 = t12;

    // 0x141da065b: mov r8d, r9d
    r8 = t12;

    // 0x141da065e: and r8d, edx
    r8 = t13;

    // 0x141da0661: shl r9, 0x18
    r9 = t14;

    // 0x141da0665: or r14, r9
    r14 = t15;

    // 0x141da0668: shr rcx, 0x30
    rcx = t16;

    // 0x141da066c: shr rax, 0x30
    rax = t17;

    // 0x141da0670: add eax, ecx
    rax = t18;

    // 0x141da0677: seta cl
    rcx = t19;

    // 0x141da0683: sete r8b
    r8 = t20;

    // 0x141da0687: and r8d, esi
    r8 = t21;

    // 0x141da068a: or r8d, ecx
    r8 = t22;

    // 0x141da068d: add r8d, eax
    r8 = t23;

    // 0x141da0690: shl r8, 0x30
    r8 = t24;

    // 0x141da069e: and r14, rax
    r14 = t25;

    // 0x141da06a1: or r14, r8
    r14 = t26;

    // 0x141da06d6: sub rax, r14
    rax = t27;

    // 0x141da06d9: imul rax, rcx
    rax = v3082;

    // 0x141da06e1: mov rdx, rcx
    rdx = v3078;

    // 0x141da06f6: mov r15, rax
    r15 = v3124;

    // 0x141da071e: mov rdi, rcx
    rdi = v3145;

    // 0x141da0721: mov rax, rcx
    rax = v3145;

    // 0x141da072b: mov rcx, rdi
    rcx = v3173;

    // 0x141da0732: mov r8, rdi
    r8 = v3173;

    // 0x141da073f: mov r10, r8
    r10 = v3202;

    // 0x141da074c: mov r9, rax
    r9 = v3164;

    // 0x141da0756: mov rcx, r9
    rcx = v3222;

    // 0x141da075d: mov rdi, r9
    rdi = v3222;

    // 0x141da077f: mov r8, rax
    r8 = v3164;

    // 0x141da078d: mov rcx, r8
    rcx = v3295;

    // 0x141da0794: mov r9, r8
    r9 = v3295;

    // 0x141da07d3: mov r8, rax
    r8 = v3164;

    // 0x141da07dd: mov rcx, r8
    rcx = v3389;

    // 0x141da07e4: mov r9, r8
    r9 = v3389;

    // 0x141da0808: mov r13, r11
    r13 = v2807;

    // 0x141da0828: mov r11, rdi
    r11 = v3503;

    // 0x141da082b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141da083d: mov rdi, rax
    rdi = v3507;

    // 0x141da0840: xor rdi, rsi
    rdi = v3509;

    // 0x141da0847: mov rcx, rdi
    rcx = v3520;

    // 0x141da084e: mov r8, rdi
    r8 = v3520;

    // 0x141da085b: mov rbx, r8
    rbx = v3549;

    // 0x141da0868: mov r9, rax
    r9 = v3507;

    // 0x141da086b: xor r9, r8
    r9 = v3558;

    // 0x141da0872: mov rcx, r9
    rcx = v3569;

    // 0x141da0879: mov rdi, r9
    rdi = v3569;

    // 0x141da089b: mov r8, rax
    r8 = v3507;

    // 0x141da089e: xor r8, rsi
    r8 = v3620;

    // 0x141da08a5: mov rcx, r8
    rcx = v3631;

    // 0x141da08ac: mov r9, r8
    r9 = v3631;

    // 0x141da08ca: mov r10, rbx
    r10 = v3598;

    // 0x141da08eb: mov rdx, r15
    rdx = v3126;

    // 0x141da090c: mov r8, rax
    r8 = v3507;

    // 0x141da090f: xor r8, rsi
    r8 = v3767;

    // 0x141da0916: mov rcx, r8
    rcx = v3778;

    // 0x141da091d: mov r9, r8
    r9 = v3778;

    // 0x141da0965: mov rdx, rax
    rdx = v3507;

    // 0x141da0968: mov r9, rax
    r9 = v3507;

    // 0x141da096b: xor r9, r8
    r9 = v3876;

    // 0x141da0972: mov rcx, r9
    rcx = v3889;

    // 0x141da0979: mov rsi, r9
    rsi = v3889;

    // 0x141da098d: mov rbx, rax
    rbx = v3507;

    // 0x141da0990: xor rbx, r11
    rbx = v3918;

    // 0x141da0997: mov rcx, rbx
    rcx = v3929;

    // 0x141da099e: mov rdi, rbx
    rdi = v3929;

    // 0x141da09d0: mov r9, rax
    r9 = v3507;

    // 0x141da09da: xor r9, rsi
    r9 = v3996;

    // 0x141da09e1: mov rcx, r9
    rcx = v4018;

    // 0x141da09e8: mov r11, r9
    r11 = v4018;

    // 0x141da0a0d: mov rax, qword ptr [rbp - 0x18]
    rax = v3147;

    // 0x141da0a13: mov r10, qword ptr [rbp - 0x98]
    r10 = v2807;

    // 0x141da0a2e: xor rdx, r8
    rdx = v4107;

    // 0x141da0a35: mov rcx, rdx
    rcx = v4116;

    // 0x141da0a3c: mov r11, rdx
    r11 = v4116;

    // 0x141da0a8d: mov rdi, rax
    rdi = v4217;

    // 0x141da0a90: or rdi, rcx
    rdi = v4204;

    // 0x141da0a93: or rdi, qword ptr [rbp - 0xa0]
    rdi = v3709;

    // 0x141da0aa1: mov rsi, rdi
    rsi = v4239;

    // 0x141da0aa4: or rsi, r8
    rsi = v4186;

    // 0x141da0aa7: or rsi, r13
    rsi = v3858;

    // 0x141da0ab1: or rsi, qword ptr [rbp - 0xb8]
    rsi = v3460;

    // 0x141da0ac9: imul rcx, rsi
    rcx = v4302;

    // 0x141da0ada: imul rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141da0aea: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141da0af5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141da0afe: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141da0b07: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141da0b16: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141da0b22: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141da0b31: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141da0b40: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141da0b4f: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141da0b5e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141da0b6d: mov rax, qword ptr [rbp - 0x10]
    rax = v3090;

    // 0x141da0b8d: mov rbx, r10
    rbx = v4487;

    // 0x141da0ba3: mov r9, qword ptr [rbp - 0x28]
    r9 = v3164;

    // 0x141da0bc1: mov rdi, rax
    rdi = v4465;

    // 0x141da0bcf: mov rdx, r9
    rdx = v4511;

    // 0x141da0c05: mov r8, rax
    r8 = v4465;

    // 0x141da0c6d: mov rdi, r11
    rdi = v4836;

    // 0x141da0c77: mov rcx, rdi
    rcx = v4854;

    // 0x141da0c7e: mov r9, rdi
    r9 = v4854;

    // 0x141da0c92: mov r8, r11
    r8 = v4836;

    // 0x141da0c9c: mov rcx, r8
    rcx = v4894;

    // 0x141da0ca3: mov r12, r8
    r12 = v4894;

    // 0x141da0cd8: mov rdi, r11
    rdi = v4836;

    // 0x141da0ce2: mov rcx, rdi
    rcx = v4975;

    // 0x141da0ce9: mov r8, rdi
    r8 = v4975;

    // 0x141da0d1b: mov r8, r11
    r8 = v4836;

    // 0x141da0d25: mov rcx, r8
    rcx = v5056;

    // 0x141da0d2c: mov r12, r8
    r12 = v5056;

    // 0x141da0d64: mov rdi, rdx
    rdi = v5126;

    // 0x141da0d71: mov r15, qword ptr [rbp - 0x98]
    r15 = v2807;

    // 0x141da0d7b: mov r8, qword ptr [rbp - 0x10]
    r8 = v4469;

    // 0x141da0d82: sub rax, rcx
    rax = v5154;

    // 0x141da0d92: mov r12, qword ptr [rbp - 0x40]
    r12 = v3105;

    // 0x141da0d96: imul rdx, r12
    rdx = v5172;

    // 0x141da0db5: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4398;

    // 0x141da0dc2: sub rsi, rcx
    rsi = v5220;

    // 0x141da0dc8: add r8, rcx
    r8 = v5236;

    // 0x141da0dd3: add r8, rsi
    r8 = v5252;

    // 0x141da0df7: mov rsi, rdi
    rsi = v5139;

    // 0x141da0e0f: lea r8, [r14 + rcx]
    r8 = v5285;

    // 0x141da0e30: mov rax, qword ptr [rbp - 0x38]
    rax = v4385;

    // 0x141da0e4b: lea rsi, [rdx + rdi]
    rsi = v5358;

    // 0x141da0e53: mov rsi, rax
    rsi = v5365;

    // 0x141da0e5f: mov rax, r12
    rax = v5180;

    // 0x141da0e62: imul r9, r12
    r9 = v5348;

    // 0x141da0e96: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3126;

    // 0x141da0ea1: sub r8, r12
    r8 = v5500;

    // 0x141da0eb4: add r14, rcx
    r14 = v5526;

    // 0x141da0eba: add r14, r12
    r14 = v5542;

    // 0x141da0ebd: mov r10, qword ptr [rbp - 0x18]
    r10 = v3147;

    // 0x141da0ec5: add r14, rsi
    r14 = v5550;

    // 0x141da0ed5: mov r8, qword ptr [rbp - 0x58]
    r8 = v5397;

    // 0x141da0ee9: imul rsi, rax
    rsi = v5593;

    // 0x141da0eed: mov r12, rax
    r12 = v5436;

    // 0x141da0f00: mov rax, r8
    rax = v5581;

    // 0x141da0f2a: sub rcx, r8
    rcx = v5665;

    // 0x141da0f3a: add rdx, rdi
    rdx = v5412;

    // 0x141da0f40: add rdx, r8
    rdx = v5699;

    // 0x141da0f47: add rdx, r9
    rdx = v5707;

    // 0x141da0f7b: imul rax, r12
    rax = v5766;

    // 0x141da0fb3: sub rcx, rsi
    rcx = v5826;

    // 0x141da0fca: add rax, rsi
    rax = v5856;

    // 0x141da0fda: add rcx, r8
    rcx = v5874;

    // 0x141da0ff5: mov rcx, r11
    rcx = v5910;

    // 0x141da0ffc: mov rsi, r11
    rsi = v5910;

    // 0x141da1011: mov rdi, rsi
    rdi = v5950;

    // 0x141da1022: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3507;

    // 0x141da1037: mov r9, rax
    r9 = v5974;

    // 0x141da103a: mov rdx, rax
    rdx = v5974;

    // 0x141da103d: xor r9, r8
    r9 = v5978;

    // 0x141da1044: mov rcx, r9
    rcx = v5991;

    // 0x141da104b: mov rax, r9
    rax = v5991;

    // 0x141da105f: mov r11, rdx
    r11 = v5982;

    // 0x141da1062: xor r11, rsi
    r11 = v6020;

    // 0x141da1069: mov rcx, r11
    rcx = v6031;

    // 0x141da1070: mov rbx, r11
    rbx = v6031;

    // 0x141da10a6: mov r9, rdx
    r9 = v5982;

    // 0x141da10a9: xor r9, rsi
    r9 = v6098;

    // 0x141da10b0: mov rcx, r9
    rcx = v6120;

    // 0x141da10b7: mov r11, r9
    r11 = v6120;

    // 0x141da10e2: mov r11, rdx
    r11 = v5982;

    // 0x141da10e5: xor r11, rsi
    r11 = v6176;

    // 0x141da10ec: mov rcx, r11
    rcx = v6187;

    // 0x141da10f3: mov rbx, r11
    rbx = v6187;

    // 0x141da1131: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5264;

    // 0x141da1156: mov rdi, rcx
    rdi = v6292;

    // 0x141da1167: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3164;

    // 0x141da1172: mov rcx, rsi
    rcx = v6323;

    // 0x141da1179: mov r8, rsi
    r8 = v6323;

    // 0x141da118e: mov rcx, r8
    rcx = v6363;

    // 0x141da11a3: sub rdx, rax
    rdx = v6387;

    // 0x141da11a6: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3460;

    // 0x141da11ad: imul rdx, r9
    rdx = v6389;

    // 0x141da11b1: add rdx, rax
    rdx = v6399;

    // 0x141da11ce: mov rdi, r10
    rdi = v5972;

    // 0x141da11d1: xor rdi, rsi
    rdi = v6429;

    // 0x141da11d8: mov rcx, rdi
    rcx = v6440;

    // 0x141da11df: mov r8, rdi
    r8 = v6440;

    // 0x141da11e9: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3709;

    // 0x141da11f4: add rax, rdx
    rax = v6403;

    // 0x141da1213: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4204;

    // 0x141da121e: mov rsi, r8
    rsi = v6494;

    // 0x141da1224: sub rsi, rdx
    rsi = v6530;

    // 0x141da1231: mov r8, r10
    r8 = v5972;

    // 0x141da1234: xor r8, rdi
    r8 = v6546;

    // 0x141da123b: mov rcx, r8
    rcx = v6557;

    // 0x141da1242: mov r10, r8
    r10 = v6557;

    // 0x141da1271: add rsi, rax
    rsi = v6475;

    // 0x141da1274: mov rdi, r10
    rdi = v6607;

    // 0x141da127a: sub rdi, rdx
    rdi = v6641;

    // 0x141da127d: sub rdi, rcx
    rdi = v6649;

    // 0x141da128d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4217;

    // 0x141da1298: sub rdi, rax
    rdi = v6657;

    // 0x141da12af: add rsi, rax
    rsi = v6699;

    // 0x141da12bf: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4186;

    // 0x141da12ca: add rax, rcx
    rax = v6717;

    // 0x141da12d1: mov r12, r15
    r12 = v5143;

    // 0x141da12e1: mov rax, r11
    rax = v6271;

    // 0x141da12e7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4346;

    // 0x141da12eb: sub rdx, rax
    rdx = v6789;

    // 0x141da12fa: mov r8, qword ptr [rbp - 0x38]
    r8 = v6292;

    // 0x141da12fe: mov rcx, r8
    rcx = v6823;

    // 0x141da1301: mov r15, rdx
    r15 = v6791;

    // 0x141da1308: add rax, rcx
    rax = v6829;

    // 0x141da130b: sub r11, rax
    r11 = v6816;

    // 0x141da1312: add rcx, r11
    rcx = v6849;

    // 0x141da1315: sub r15, rcx
    r15 = v6827;

    // 0x141da1318: mov rcx, r15
    rcx = v6861;

    // 0x141da131b: mov rdi, rbx
    rdi = v6469;

    // 0x141da1322: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6275;

    // 0x141da1326: mov rdx, rbx
    rdx = v6877;

    // 0x141da1329: sub rdx, rax
    rdx = v6879;

    // 0x141da132c: sub rdx, r11
    rdx = v6881;

    // 0x141da132f: sub rdx, rcx
    rdx = v6889;

    // 0x141da1332: mov r9, r13
    r9 = v6522;

    // 0x141da1339: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4372;

    // 0x141da1340: mov rsi, r13
    rsi = v6911;

    // 0x141da1343: sub rsi, rax
    rsi = v6913;

    // 0x141da1346: sub rsi, r11
    rsi = v6915;

    // 0x141da1349: sub rsi, rcx
    rsi = v6923;

    // 0x141da134c: add rcx, rdx
    rcx = v6907;

    // 0x141da134f: sub rsi, rdx
    rsi = v6931;

    // 0x141da1352: add r11, rax
    r11 = v6833;

    // 0x141da1355: mov rax, r15
    rax = v6861;

    // 0x141da1358: sub rax, rcx
    rax = v6963;

    // 0x141da135b: add r11, rcx
    r11 = v6939;

    // 0x141da135e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3858;

    // 0x141da1366: sub rsi, rax
    rsi = v6947;

    // 0x141da1369: add r11, rax
    r11 = v6983;

    // 0x141da136c: mov rax, r10
    rax = v6725;

    // 0x141da136f: or rax, r14
    rax = v6675;

    // 0x141da1376: mov r15, rax
    r15 = v7005;

    // 0x141da1379: add r11, rsi
    r11 = v7012;

    // 0x141da1381: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4359;

    // 0x141da1385: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4437;

    // 0x141da138c: sub rdx, rsi
    rdx = t28;

    // 0x141da138f: mov r10, rcx
    r10 = v6981;

    // 0x141da1392: or r10, r9
    r10 = v6905;

    // 0x141da139c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3048;

    // 0x141da13b1: or rcx, r10
    rcx = v7049;

    // 0x141da13b8: mov r10, rbx
    r10 = v6877;

    // 0x141da13bb: sub r10, rsi
    r10 = t29;

    // 0x141da13be: sub r10, rcx
    r10 = v7118;

    // 0x141da13c9: add r10, rcx
    r10 = v7112;

    // 0x141da13cc: add r10, rsi
    r10 = v7037;

    // 0x141da13d8: mov dl, byte ptr [rbp - 1]
    rdx = t30;

    // 0x141da13dd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3834;

    // 0x141da13f5: or rax, r15
    rax = v7219;

    // 0x141da1402: imul rcx, rax
    rcx = v7228;

    // 0x141da1413: imul rax, qword ptr [rbp - 0x28]
    rax = v3164;

    // 0x141da141c: mov rax, r13
    rax = v6911;

    // 0x141da141f: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4465;

    // 0x141da1426: sub rax, rcx
    rax = v7259;

    // 0x141da1429: imul rax, qword ptr [rbp - 0xe8]
    rax = v7263;

    // 0x141da1431: add rax, rcx
    rax = v7271;

    // 0x141da143b: mov r8, qword ptr [rbp - 0x30]
    r8 = v6271;

    // 0x141da1442: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4424;

    // 0x141da1449: or eax, ecx
    rax = t31;

    // 0x141da144b: lea r15d, [r8 + rcx]
    r15 = t32;

    // 0x141da144f: mov esi, r15d
    rsi = t32;

    // 0x141da145f: and esi, eax
    rsi = t33;

    // 0x141da1464: mov rdx, r8
    rdx = v7294;

    // 0x141da1467: mov r12, r8
    r12 = v7294;

    // 0x141da1474: mov rax, rcx
    rax = v7298;

    // 0x141da1477: shr rax, 0x18
    rax = t34;

    // 0x141da147b: lea r8d, [rdx + rax]
    r8 = t35;

    // 0x141da147f: or edx, eax
    rdx = t36;

    // 0x141da1485: seta bl
    rbx = t37;

    // 0x141da148e: seta r9b
    r9 = t38;

    // 0x141da1492: add r8d, ebx
    r8 = t39;

    // 0x141da1495: mov esi, r8d
    rsi = t39;

    // 0x141da149d: and esi, edi
    rsi = t40;

    // 0x141da149f: sub r8d, edx
    r8 = t41;

    // 0x141da14a2: sub r8d, r9d
    r8 = t42;

    // 0x141da14a5: and edi, r8d
    rdi = t43;

    // 0x141da14ae: shl r8, 0x18
    r8 = t44;

    // 0x141da14b2: or r15, r8
    r15 = v7475;

    // 0x141da14b5: mov r8, rcx
    r8 = v7298;

    // 0x141da14b8: shr r8, 0x30
    r8 = t45;

    // 0x141da14bc: mov rdi, r12
    rdi = v7349;

    // 0x141da14c5: or ecx, r8d
    rcx = t46;

    // 0x141da14d3: seta cl
    rcx = t47;

    // 0x141da14e0: mov r13, qword ptr [rbp - 0x108]
    r13 = v5719;

    // 0x141da14e7: mov r12, qword ptr [rbp - 0x100]
    r12 = v5882;

    // 0x141da14f2: add eax, ebx
    rax = t48;

    // 0x141da14fc: sete r14b
    r14 = t49;

    // 0x141da1500: and r14d, ebx
    r14 = t50;

    // 0x141da1503: or r14d, ecx
    r14 = t51;

    // 0x141da150e: mov r13, qword ptr [rbp - 0x120]
    r13 = v2673;

    // 0x141da1515: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6731;

    // 0x141da1525: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7244;

    // 0x141da152d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7275;

    // 0x141da153b: seta al
    rax = t52;

    // 0x141da153e: add edx, r9d
    rdx = t53;

    // 0x141da1541: neg edx
    rdx = t54;

    // 0x141da154b: sete cl
    rcx = t55;

    // 0x141da154e: and ecx, r9d
    rcx = t56;

    // 0x141da1551: or ecx, eax
    rcx = t57;

    // 0x141da1553: add ecx, dword ptr [rbp - 0x90]
    rcx = t58;

    // 0x141da1559: add edi, r8d
    rdi = t59;

    // 0x141da155c: add edi, r14d
    rdi = t60;

    // 0x141da155f: sub edi, ecx
    rdi = t61;

    // 0x141da156b: and r15, rax
    r15 = t62;

    // 0x141da156e: shl rdi, 0x30
    rdi = t63;

    // 0x141da1572: or r15, rdi
    r15 = t64;

    // 0x141da1575: mov r11, qword ptr [rbp - 0x30]
    r11 = v6271;

    // 0x141da1579: mov rax, r11
    rax = v7788;

    // 0x141da157c: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4424;

    // 0x141da1583: or rax, rbx
    rax = v7792;

    // 0x141da1586: lea rcx, [r11 + rbx]
    rcx = v7792;

    // 0x141da158a: mov rdx, rcx
    rdx = v7801;

    // 0x141da1590: mov r9, qword ptr [rbp - 0x128]
    r9 = v4411;

    // 0x141da1597: sub r9, r15
    r9 = t65;

    // 0x141da159a: mov r12, qword ptr [rbp - 0x38]
    r12 = v6292;

    // 0x141da159e: mov rax, r12
    rax = v7823;

    // 0x141da15af: mov rdi, rbx
    rdi = v7792;

    // 0x141da15b2: and rdi, rsi
    rdi = t66;

    // 0x141da15b5: and rdx, rsi
    rdx = t67;

    // 0x141da15bc: mov r8, rbx
    r8 = v7792;

    // 0x141da15bf: mov r14, rbx
    r14 = v7792;

    // 0x141da15c2: shr r8, 0x24
    r8 = t68;

    // 0x141da15c9: or ebx, r8d
    rbx = t69;

    // 0x141da15cf: adc r11d, r8d
    r11 = t70;

    // 0x141da15d8: sbb r11d, ebx
    r11 = t71;

    // 0x141da15db: shl r11, 0x24
    r11 = t72;

    // 0x141da15df: or r11, rcx
    r11 = v7918;

    // 0x141da15e2: mov rcx, r11
    rcx = v7925;

    // 0x141da15e5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7167;

    // 0x141da15e9: or rdx, qword ptr [rbp - 0xf8]
    rdx = v3048;

    // 0x141da15f0: or rdx, qword ptr [rbp - 0xa8]
    rdx = v4186;

    // 0x141da15f7: or rdx, qword ptr [rbp - 0x130]
    rdx = v4239;

    // 0x141da15fe: sub r14, r11
    r14 = t73;

    // 0x141da1601: or rdx, qword ptr [rbp - 0x48]
    rdx = v3858;

    // 0x141da1609: add rdx, r11
    rdx = v7925;

    // 0x141da1610: sub rcx, r15
    rcx = t74;

    // 0x141da1613: lea rdx, [rax + r15]
    rdx = v7781;

    // 0x141da1617: sub rcx, rax
    rcx = v7995;

    // 0x141da161a: mov rdi, r9
    rdi = v7815;

    // 0x141da161d: sub rdi, rax
    rdi = v8013;

    // 0x141da1620: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3460;

    // 0x141da1627: imul rcx, r8
    rcx = v8005;

    // 0x141da162b: add rdx, rcx
    rdx = t75;

    // 0x141da162e: sub rdi, rcx
    rdi = t76;

    // 0x141da1639: add rdi, rdx
    rdi = v8029;

    // 0x141da165d: add rax, qword ptr [rbp - 0x58]
    rax = v5982;

    // 0x141da1668: mov rax, qword ptr [rbp - 0x138]
    rax = v4318;

    // 0x141da1676: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6363;

    // 0x141da168b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3709;

    // 0x141da16ae: add r15, rdx
    r15 = v8142;

    // 0x141da16b1: imul r15, r8
    r15 = v8144;

    // 0x141da16c5: mov rsi, r9
    rsi = v8130;

    // 0x141da16cc: or rsi, r8
    rsi = v8023;

    // 0x141da16dd: mov rbx, qword ptr [rbp - 0x150]
    rbx = v2794;

    // 0x141da16e4: imul r9, rbx
    r9 = t77;

    // 0x141da16e8: imul rsi, rbx
    rsi = v8191;

    // 0x141da16f6: mov r11, rsi
    r11 = v8197;

    // 0x141da16f9: imul r11, r10
    r11 = t78;

    // 0x141da16fd: add r11, r9
    r11 = t79;

    // 0x141da1700: imul rsi, r8
    rsi = t80;

    // 0x141da170e: imul r8, rbx
    r8 = t81;

    // 0x141da1712: imul rbx, r10
    rbx = t82;

    // 0x141da1716: add r8, rsi
    r8 = t83;

    // 0x141da1719: add rbx, rsi
    rbx = t84;

    // 0x141da171c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7049;

    // 0x141da1724: add r11, r8
    r11 = v8209;

    // 0x141da1727: sub rbx, r8
    rbx = v8239;

    // 0x141da172a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7016;

    // 0x141da1732: add rbx, r11
    rbx = v8253;

    // 0x141da173c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7976;

    // 0x141da1747: mov r9, qword ptr [rbp - 0x148]
    r9 = v4450;

    // 0x141da174e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6275;

    // 0x141da1752: sub r9, rsi
    r9 = v8307;

    // 0x141da175a: add r9, rsi
    r9 = v8309;

    // 0x141da1767: mov r10, qword ptr [rbp - 0x98]
    r10 = v2807;

    // 0x141da1771: sub rsi, r9
    rsi = v8335;

    // 0x141da1792: sub rsi, r9
    rsi = v8366;

    // 0x141da1795: mov r10, r9
    r10 = v8323;

    // 0x141da1798: sub rsi, r8
    rsi = v8373;

    // 0x141da17ac: add r8, r10
    r8 = v8381;

    // 0x141da17af: add r8, r9
    r8 = v8401;

    // 0x141da17b9: add rax, qword ptr [rbp - 0x18]
    rax = v5950;

    // 0x141da17bd: mov r8, qword ptr [rbp - 0x80]
    r8 = v6494;

    // 0x141da17d1: mov r10, qword ptr [rbp - 0x48]
    r10 = v3858;

    // 0x141da17d9: mov r8, qword ptr [rbp - 0x70]
    r8 = v6607;

    // 0x141da17e0: sub r8, rsi
    r8 = v8468;

    // 0x141da17e3: mov r9, r8
    r9 = v8476;

    // 0x141da17fa: add rax, rsi
    rax = v8496;

    // 0x141da180a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4186;

    // 0x141da1815: add rsi, r8
    rsi = v8514;

    // 0x141da181f: sub rdx, r14
    rdx = v8156;

    // 0x141da1845: sub rdx, rsi
    rdx = v8547;

    // 0x141da184f: sub rdx, r8
    rdx = v8575;

    // 0x141da1867: sub rdx, r9
    rdx = v8595;

    // 0x141da187b: add r12, qword ptr [rbp - 0xd8]
    r12 = v4398;

    // 0x141da1885: add r12, r14
    r12 = v8647;

    // 0x141da1888: add r12, rsi
    r12 = v8655;

    // 0x141da188b: add r12, r8
    r12 = v8663;

    // 0x141da188e: add r12, r9
    r12 = v8671;

    // 0x141da1891: add r12, r10
    r12 = v8679;

    // 0x141da18a5: mov r12, r13
    r12 = v7614;

    // 0x141da18af: pop rbp
    rbp = v2057;

    // 0x14043f806: mov rsp, r12
    rsp = v8713;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7018;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7157;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7651;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7664;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8049;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8078;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8097;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8275;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8294;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8413;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8747;

    // 0x14014ff7b: mov rax, rcx
    rax = v8741;

    // 0x14014ff88: mov r10, rsi
    r10 = v8875;

    // 0x14014ff8b: imul r10, r8
    r10 = t85;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8883;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t86;

    // 0x14014ff96: mov rcx, r10
    rcx = v8883;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t87;

    // 0x14014ff9d: shr rbx, cl
    rbx = t88;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8797;

    // 0x14014ffa3: xor rbx, r10
    rbx = t89;

    // 0x14014ffa6: imul rbx, r8
    rbx = t90;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t91;

    // 0x14014ffb1: or rax, r9
    rax = v8771;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t92;

    // 0x14014ffc9: neg rcx
    rcx = t93;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t94;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t95;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t96;

    // 0x14014fff8: imul rdx, rbx
    rdx = t97;

    // 0x140150003: sub r9, rdx
    r9 = t98;

    // 0x140150006: mov rdx, rax
    rdx = v8939;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t99;
    *(uint8_t*)0x7fff001fee4e = t100;
    *(uint8_t*)0x7fff001fee4d = t101;
    *(uint8_t*)0x7fff001fee4c = t102;
    *(uint8_t*)0x7fff001fee4b = t103;
    *(uint8_t*)0x7fff001fee4a = t104;
    *(uint8_t*)0x7fff001fee49 = t105;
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
    *(uint8_t*)0x7fff001fee77 = t106;
    *(uint8_t*)0x7fff001fee76 = t107;
    *(uint8_t*)0x7fff001fee75 = t108;
    *(uint8_t*)0x7fff001fee74 = t109;
    *(uint8_t*)0x7fff001fee73 = t110;
    *(uint8_t*)0x7fff001fee72 = t111;
    *(uint8_t*)0x7fff001fee71 = t112;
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
    *(uint8_t*)0x7fff001fee97 = t113;
    *(uint8_t*)0x7fff001fee96 = t114;
    *(uint8_t*)0x7fff001fee95 = t115;
    *(uint8_t*)0x7fff001fee94 = t116;
    *(uint8_t*)0x7fff001fee93 = t117;
    *(uint8_t*)0x7fff001fee92 = t118;
    *(uint8_t*)0x7fff001fee91 = t119;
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
    *(uint8_t*)0x7fff001feecf = t120;
    *(uint8_t*)0x7fff001feece = t121;
    *(uint8_t*)0x7fff001feecd = t122;
    *(uint8_t*)0x7fff001feecc = t123;
    *(uint8_t*)0x7fff001feecb = t124;
    *(uint8_t*)0x7fff001feeca = t125;
    *(uint8_t*)0x7fff001feec9 = t126;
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
    *(uint8_t*)0x7fff001fee27 = t127;
    *(uint8_t*)0x7fff001fee26 = t128;
    *(uint8_t*)0x7fff001fee25 = t129;
    *(uint8_t*)0x7fff001fee24 = t130;
    *(uint8_t*)0x7fff001fee23 = t131;
    *(uint8_t*)0x7fff001fee22 = t132;
    *(uint8_t*)0x7fff001fee21 = t133;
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
    *(uint8_t*)0x7fff001fef2f = t134;
    *(uint8_t*)0x7fff001fef2e = t135;
    *(uint8_t*)0x7fff001fef2d = t136;
    *(uint8_t*)0x7fff001fef2c = t137;
    *(uint8_t*)0x7fff001fef2b = t138;
    *(uint8_t*)0x7fff001fef2a = t139;
    *(uint8_t*)0x7fff001fef29 = t140;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t141;
    *(uint8_t*)0x7fff001fef3e = t142;
    *(uint8_t*)0x7fff001fef3d = t143;
    *(uint8_t*)0x7fff001fef3c = t144;
    *(uint8_t*)0x7fff001fef3b = t145;
    *(uint8_t*)0x7fff001fef3a = t146;
    *(uint8_t*)0x7fff001fef39 = t147;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t148;
    *(uint8_t*)0x7fff001fef46 = t149;
    *(uint8_t*)0x7fff001fef45 = t150;
    *(uint8_t*)0x7fff001fef44 = t151;
    *(uint8_t*)0x7fff001fef43 = t152;
    *(uint8_t*)0x7fff001fef42 = t153;
    *(uint8_t*)0x7fff001fef41 = t154;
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
    *(uint8_t*)0x7fff001fef67 = t155;
    *(uint8_t*)0x7fff001fef66 = t156;
    *(uint8_t*)0x7fff001fef65 = t157;
    *(uint8_t*)0x7fff001fef64 = t158;
    *(uint8_t*)0x7fff001fef63 = t159;
    *(uint8_t*)0x7fff001fef62 = t160;
    *(uint8_t*)0x7fff001fef61 = t161;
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
    *(uint8_t*)0x7fff001fef97 = t162;
    *(uint8_t*)0x7fff001fef96 = t163;
    *(uint8_t*)0x7fff001fef95 = t164;
    *(uint8_t*)0x7fff001fef94 = t165;
    *(uint8_t*)0x7fff001fef93 = t166;
    *(uint8_t*)0x7fff001fef92 = t167;
    *(uint8_t*)0x7fff001fef91 = t168;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t169;
    *(uint8_t*)0x7fff001fef9e = t170;
    *(uint8_t*)0x7fff001fef9d = t171;
    *(uint8_t*)0x7fff001fef9c = t172;
    *(uint8_t*)0x7fff001fef9b = t173;
    *(uint8_t*)0x7fff001fef9a = t174;
    *(uint8_t*)0x7fff001fef99 = t175;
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
    *(uint8_t*)0x7fff001fefb7 = t176;
    *(uint8_t*)0x7fff001fefb6 = t177;
    *(uint8_t*)0x7fff001fefb5 = t178;
    *(uint8_t*)0x7fff001fefb4 = t179;
    *(uint8_t*)0x7fff001fefb3 = t180;
    *(uint8_t*)0x7fff001fefb2 = t181;
    *(uint8_t*)0x7fff001fefb1 = t182;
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

    // 0x14049285b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414aefb4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414aefc5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141da05f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t155;
    *(uint8_t*)0x7fff001fee36 = t156;
    *(uint8_t*)0x7fff001fee35 = t157;
    *(uint8_t*)0x7fff001fee34 = t158;
    *(uint8_t*)0x7fff001fee33 = t159;
    *(uint8_t*)0x7fff001fee32 = t160;
    *(uint8_t*)0x7fff001fee31 = t161;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141da060b: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t183;
    *(uint8_t*)0x7fff001fece6 = t184;
    *(uint8_t*)0x7fff001fece5 = t185;
    *(uint8_t*)0x7fff001fece4 = t186;
    *(uint8_t*)0x7fff001fece3 = t187;
    *(uint8_t*)0x7fff001fece2 = t188;
    *(uint8_t*)0x7fff001fece1 = t189;
    *(uint64_t*)0x7fff001fece0 = v2794;

    // 0x141da0628: lea r14d, [rax + rcx]
    *(bytes<0>*)<sym> = t190;

    // 0x141da062c: mov r8d, ecx
    *(bytes<0>*)<sym> = t191;

    // 0x141da0634: and r8d, edx
    *(bytes<0>*)<sym> = t192;

    // 0x141da0637: and r14d, edx
    *(bytes<0>*)<sym> = t193;

    // 0x141da0641: mov ebx, r9d
    *(bytes<0>*)<sym> = t194;

    // 0x141da0644: and ebx, edx
    *(bytes<0>*)<sym> = t195;

    // 0x141da064f: cmp r8d, r14d
    *(bytes<0>*)<sym> = t196;

    // 0x141da0656: add edi, esi
    *(bytes<0>*)<sym> = t197;

    // 0x141da0658: add r9d, edi
    *(bytes<0>*)<sym> = t198;

    // 0x141da065e: and r8d, edx
    *(bytes<0>*)<sym> = t199;

    // 0x141da0670: add eax, ecx
    *(bytes<0>*)<sym> = t200;

    // 0x141da0674: cmp ebx, r8d
    *(bytes<0>*)<sym> = t201;

    // 0x141da067d: test edi, 0xffffff
    *(bytes<0>*)<sym> = t202;

    // 0x141da0687: and r8d, esi
    *(bytes<0>*)<sym> = t203;

    // 0x141da068a: or r8d, ecx
    *(bytes<0>*)<sym> = t204;

    // 0x141da068d: add r8d, eax
    *(bytes<0>*)<sym> = t205;

    // 0x141da06b0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x790aae4101c8209;

    // 0x141da06b6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3048;

    // 0x141da06c9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x790aae4101c820a;

    // 0x141da06dd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t206;
    *(uint8_t*)0x7fff001fee26 = t207;
    *(uint8_t*)0x7fff001fee25 = t208;
    *(uint8_t*)0x7fff001fee24 = t209;
    *(uint8_t*)0x7fff001fee23 = t210;
    *(uint8_t*)0x7fff001fee22 = t211;
    *(uint8_t*)0x7fff001fee21 = t212;
    *(uint64_t*)0x7fff001fee20 = v3090;

    // 0x141da06f0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf24e1d0b09ea247a;

    // 0x141da0705: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd1b8d812df9818d4;

    // 0x141da0710: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3147;

    // 0x141da0782: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3164;

    // 0x141da07b5: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3251;

    // 0x141da080b: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x8b;
    *(uint8_t*)0x7fff001fed9e = 0xe3;
    *(uint8_t*)0x7fff001fed9d = 0x1b;
    *(uint8_t*)0x7fff001fed9c = 0xc5;
    *(uint8_t*)0x7fff001fed9b = 0x1e;
    *(uint8_t*)0x7fff001fed9a = 0x84;
    *(uint8_t*)0x7fff001fed99 = 0x8e;
    *(uint64_t*)0x7fff001fed98 = v2807;

    // 0x141da0814: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3105;

    // 0x141da0818: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3460;

    // 0x141da08cd: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3598;

    // 0x141da08e4: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3709;

    // 0x141da08ee: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3126;

    // 0x141da08f8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xaf;
    *(uint8_t*)0x7fff001feda6 = 0xff;
    *(uint8_t*)0x7fff001feda5 = 0xff;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint64_t*)0x7fff001feda0 = v3747;

    // 0x141da0940: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x8e;
    *(uint8_t*)0x7fff001fedae = 0x87;
    *(uint8_t*)0x7fff001fedad = 0xfd;
    *(uint8_t*)0x7fff001fedac = 0xd2;
    *(uint64_t*)0x7fff001feda8 = v3834;

    // 0x141da0957: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3858;

    // 0x141da09d3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3507;

    // 0x141da09fc: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3976;

    // 0x141da0a5d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcaa0dde356768a51;

    // 0x141da0a71: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4186;

    // 0x141da0a7c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4204;

    // 0x141da0a86: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4217;

    // 0x141da0a9a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4239;

    // 0x141da0aaa: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4266;

    // 0x141da0ab8: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4284;

    // 0x141da0ae3: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t213;
    *(uint8_t*)0x7fff001fecfe = t214;
    *(uint8_t*)0x7fff001fecfd = t215;
    *(uint8_t*)0x7fff001fecfc = t216;
    *(uint8_t*)0x7fff001fecfb = t217;
    *(uint8_t*)0x7fff001fecfa = t218;
    *(uint8_t*)0x7fff001fecf9 = t219;
    *(uint64_t*)0x7fff001fecf8 = v4318;

    // 0x141da0aee: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x47;
    *(uint8_t*)0x7fff001fed46 = 0x98;
    *(uint8_t*)0x7fff001fed45 = 0x34;
    *(uint8_t*)0x7fff001fed44 = 0xfa;
    *(uint8_t*)0x7fff001fed43 = 0x23;
    *(uint8_t*)0x7fff001fed42 = 0x6e;
    *(uint8_t*)0x7fff001fed41 = 0xb3;
    *(uint64_t*)0x7fff001fed40 = v4333;

    // 0x141da0afa: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t220;
    *(uint8_t*)0x7fff001fedce = t221;
    *(uint8_t*)0x7fff001fedcd = t222;
    *(uint8_t*)0x7fff001fedcc = t223;
    *(uint8_t*)0x7fff001fedcb = t224;
    *(uint8_t*)0x7fff001fedca = t225;
    *(uint8_t*)0x7fff001fedc9 = t226;
    *(uint64_t*)0x7fff001fedc8 = v4346;

    // 0x141da0b03: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t227;
    *(uint8_t*)0x7fff001fedbe = t228;
    *(uint8_t*)0x7fff001fedbd = t229;
    *(uint8_t*)0x7fff001fedbc = t230;
    *(uint8_t*)0x7fff001fedbb = t231;
    *(uint8_t*)0x7fff001fedba = t232;
    *(uint8_t*)0x7fff001fedb9 = t233;
    *(uint64_t*)0x7fff001fedb8 = v4359;

    // 0x141da0b0f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t234;
    *(uint8_t*)0x7fff001fed86 = t235;
    *(uint8_t*)0x7fff001fed85 = t236;
    *(uint8_t*)0x7fff001fed84 = t237;
    *(uint8_t*)0x7fff001fed83 = t238;
    *(uint8_t*)0x7fff001fed82 = t239;
    *(uint8_t*)0x7fff001fed81 = t240;
    *(uint64_t*)0x7fff001fed80 = v4372;

    // 0x141da0b1e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4385;

    // 0x141da0b2a: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v4398;

    // 0x141da0b39: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t241;
    *(uint8_t*)0x7fff001fed0e = t242;
    *(uint8_t*)0x7fff001fed0d = t243;
    *(uint8_t*)0x7fff001fed0c = t244;
    *(uint8_t*)0x7fff001fed0b = t245;
    *(uint8_t*)0x7fff001fed0a = t246;
    *(uint8_t*)0x7fff001fed09 = t247;
    *(uint64_t*)0x7fff001fed08 = v4411;

    // 0x141da0b48: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t248;
    *(uint8_t*)0x7fff001fed56 = t249;
    *(uint8_t*)0x7fff001fed55 = t250;
    *(uint8_t*)0x7fff001fed54 = t251;
    *(uint8_t*)0x7fff001fed53 = t252;
    *(uint8_t*)0x7fff001fed52 = t253;
    *(uint8_t*)0x7fff001fed51 = t254;
    *(uint64_t*)0x7fff001fed50 = v4424;

    // 0x141da0b57: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t255;
    *(uint8_t*)0x7fff001fed26 = t256;
    *(uint8_t*)0x7fff001fed25 = t257;
    *(uint8_t*)0x7fff001fed24 = t258;
    *(uint8_t*)0x7fff001fed23 = t259;
    *(uint8_t*)0x7fff001fed22 = t260;
    *(uint8_t*)0x7fff001fed21 = t261;
    *(uint64_t*)0x7fff001fed20 = v4437;

    // 0x141da0b66: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t262;
    *(uint8_t*)0x7fff001fecee = t263;
    *(uint8_t*)0x7fff001feced = t264;
    *(uint8_t*)0x7fff001fecec = t265;
    *(uint8_t*)0x7fff001feceb = t266;
    *(uint8_t*)0x7fff001fecea = t267;
    *(uint8_t*)0x7fff001fece9 = t268;
    *(uint64_t*)0x7fff001fece8 = v4450;

    // 0x141da0b82: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4469;

    // 0x141da0bc4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4465;

    // 0x141da0bd8: test r8d, r8d
    *(bytes<0>*)<sym> = 0xfffc00;

    // 0x141da0be1: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141da0c0c: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141da0c19: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141da0c25: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141da0c39: test edx, edx
    *(bytes<0>*)<sym> = 0x9fffff;

    // 0x141da0cc8: cmp r12, rax
    *(bytes<0>*)<sym> = 0x353c23bff2a2763a;

    // 0x141da0cfd: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4930;

    // 0x141da0d0b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd905f09d77fb2060;

    // 0x141da0d4c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd2bb1e218cb08084;

    // 0x141da0da4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf24e1d0b09ea2479;

    // 0x141da0da7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141da0dd6: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5264;

    // 0x141da0dfa: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5139;

    // 0x141da0e4f: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5397;

    // 0x141da0f4a: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x62;
    *(uint8_t*)0x7fff001fed2e = 0x2c;
    *(uint8_t*)0x7fff001fed2d = 0xcb;
    *(uint8_t*)0x7fff001fed2c = 0xd5;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0x65;
    *(uint8_t*)0x7fff001fed29 = 0x80;
    *(uint64_t*)0x7fff001fed28 = v5719;

    // 0x141da0fdd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x14;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v5882;

    // 0x141da1014: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x45;
    *(uint8_t*)0x7fff001fee1e = 0x14;
    *(uint8_t*)0x7fff001fee1d = 0xf3;
    *(uint8_t*)0x7fff001fee1c = 0x83;
    *(uint8_t*)0x7fff001fee1b = 0xce;
    *(uint8_t*)0x7fff001fee1a = 0x6;
    *(uint8_t*)0x7fff001fee19 = 0x3a;
    *(uint64_t*)0x7fff001fee18 = v5950;

    // 0x141da10a2: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5982;

    // 0x141da1147: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6275;

    // 0x141da1159: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6292;

    // 0x141da1191: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0xc0;
    *(uint8_t*)0x7fff001fede6 = 0x37;
    *(uint8_t*)0x7fff001fede5 = 0x10;
    *(uint8_t*)0x7fff001fede4 = 0x87;
    *(uint8_t*)0x7fff001fede3 = 0xba;
    *(uint8_t*)0x7fff001fede2 = 0xd0;
    *(uint8_t*)0x7fff001fede1 = 0x79;
    *(uint64_t*)0x7fff001fede0 = v6363;

    // 0x141da1202: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x66;
    *(uint8_t*)0x7fff001fedb6 = 0x7e;
    *(uint8_t*)0x7fff001fedb5 = 0xc9;
    *(uint8_t*)0x7fff001fedb4 = 0x43;
    *(uint8_t*)0x7fff001fedb3 = 0x62;
    *(uint8_t*)0x7fff001fedb2 = 0xcd;
    *(uint8_t*)0x7fff001fedb1 = 0xe;
    *(uint64_t*)0x7fff001fedb0 = v6494;

    // 0x141da1264: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xca;
    *(uint8_t*)0x7fff001fedc6 = 0xd2;
    *(uint8_t*)0x7fff001fedc5 = 0xf;
    *(uint8_t*)0x7fff001fedc4 = 0x6;
    *(uint8_t*)0x7fff001fedc3 = 0xf1;
    *(uint8_t*)0x7fff001fedc2 = 0xa9;
    *(uint8_t*)0x7fff001fedc1 = 0x30;
    *(uint64_t*)0x7fff001fedc0 = v6607;

    // 0x141da12cd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x76;
    *(uint8_t*)0x7fff001fee16 = 0xa6;
    *(uint8_t*)0x7fff001fee15 = 0xbf;
    *(uint8_t*)0x7fff001fee14 = 0x68;
    *(uint8_t*)0x7fff001fee13 = 0x58;
    *(uint8_t*)0x7fff001fee12 = 0x11;
    *(uint8_t*)0x7fff001fee11 = 0x2;
    *(uint64_t*)0x7fff001fee10 = v6731;

    // 0x141da12dd: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6271;

    // 0x141da1395: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7049;

    // 0x141da13ad: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7087;

    // 0x141da13c1: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7016;

    // 0x141da13d4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7167;

    // 0x141da1418: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x60;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x4;
    *(uint64_t*)0x7fff001fee08 = v7244;

    // 0x141da1434: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t269;
    *(uint8_t*)0x7fff001fed86 = t270;
    *(uint8_t*)0x7fff001fed85 = t271;
    *(uint8_t*)0x7fff001fed84 = t272;
    *(uint8_t*)0x7fff001fed83 = t273;
    *(uint8_t*)0x7fff001fed82 = t274;
    *(uint8_t*)0x7fff001fed81 = t275;
    *(uint64_t*)0x7fff001fed80 = v7275;

    // 0x141da1449: or eax, ecx
    *(bytes<0>*)<sym> = t276;

    // 0x141da144b: lea r15d, [r8 + rcx]
    *(bytes<0>*)<sym> = t276;

    // 0x141da145f: and esi, eax
    *(bytes<0>*)<sym> = t277;

    // 0x141da147b: lea r8d, [rdx + rax]
    *(bytes<0>*)<sym> = t278;

    // 0x141da147f: or edx, eax
    *(bytes<0>*)<sym> = t278;

    // 0x141da1483: cmp edi, esi
    *(bytes<0>*)<sym> = t279;

    // 0x141da148b: cmp r15d, esi
    *(bytes<0>*)<sym> = t279;

    // 0x141da1492: add r8d, ebx
    *(bytes<0>*)<sym> = t280;

    // 0x141da149d: and esi, edi
    *(bytes<0>*)<sym> = t281;

    // 0x141da149f: sub r8d, edx
    *(bytes<0>*)<sym> = t282;

    // 0x141da14a2: sub r8d, r9d
    *(bytes<0>*)<sym> = t283;

    // 0x141da14a5: and edi, r8d
    *(bytes<0>*)<sym> = t284;

    // 0x141da14a8: mov dword ptr [rbp - 0x88], edi
    *(uint8_t*)0x7fff001fedab = t285;
    *(uint8_t*)0x7fff001fedaa = t286;
    *(uint8_t*)0x7fff001feda9 = t287;
    *(uint32_t*)0x7fff001feda8 = v7460;

    // 0x141da14c5: or ecx, r8d
    *(bytes<0>*)<sym> = t288;

    // 0x141da14c8: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = t289;
    *(uint8_t*)0x7fff001feda2 = t290;
    *(uint8_t*)0x7fff001feda1 = t291;
    *(uint32_t*)0x7fff001feda0 = v7509;

    // 0x141da14d0: cmp r14d, esi
    *(bytes<0>*)<sym> = t292;

    // 0x141da14ee: mov qword ptr [r14 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7545;

    // 0x141da14f2: add eax, ebx
    *(bytes<0>*)<sym> = t293;

    // 0x141da14f7: test eax, 0xffffff
    *(bytes<0>*)<sym> = t294;

    // 0x141da1500: and r14d, ebx
    *(bytes<0>*)<sym> = t295;

    // 0x141da1503: or r14d, ecx
    *(bytes<0>*)<sym> = t296;

    // 0x141da1508: cmp dword ptr [rbp - 0x88], esi
    *(bytes<0>*)<sym> = t297;

    // 0x141da1519: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = 0x76;
    *(uint8_t*)0x7fff001fee46 = 0xa6;
    *(uint8_t*)0x7fff001fee45 = 0xbf;
    *(uint8_t*)0x7fff001fee44 = 0x68;
    *(uint8_t*)0x7fff001fee43 = 0x58;
    *(uint8_t*)0x7fff001fee42 = 0x11;
    *(uint8_t*)0x7fff001fee41 = 0x2;
    *(uint64_t*)0x7fff001fee40 = v7616;

    // 0x141da151d: mov qword ptr [r13 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7018;

    // 0x141da1521: mov qword ptr [r13 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t298;
    *(uint8_t*)0x7fff001fee76 = t299;
    *(uint8_t*)0x7fff001fee75 = t300;
    *(uint8_t*)0x7fff001fee74 = t301;
    *(uint8_t*)0x7fff001fee73 = t302;
    *(uint8_t*)0x7fff001fee72 = t303;
    *(uint8_t*)0x7fff001fee71 = t304;
    *(uint64_t*)0x7fff001fee70 = v7157;

    // 0x141da1529: mov qword ptr [r13 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7651;

    // 0x141da1534: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t305;
    *(uint8_t*)0x7fff001feece = t306;
    *(uint8_t*)0x7fff001feecd = t307;
    *(uint8_t*)0x7fff001feecc = t308;
    *(uint8_t*)0x7fff001feecb = t309;
    *(uint8_t*)0x7fff001feeca = t310;
    *(uint8_t*)0x7fff001feec9 = t311;
    *(uint64_t*)0x7fff001feec8 = v7664;

    // 0x141da153e: add edx, r9d
    *(bytes<0>*)<sym> = t312;

    // 0x141da1541: neg edx
    *(bytes<0>*)<sym> = t313;

    // 0x141da1545: test edx, 0xffffff
    *(bytes<0>*)<sym> = t314;

    // 0x141da154e: and ecx, r9d
    *(bytes<0>*)<sym> = t315;

    // 0x141da1551: or ecx, eax
    *(bytes<0>*)<sym> = t316;

    // 0x141da1553: add ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t317;

    // 0x141da1559: add edi, r8d
    *(bytes<0>*)<sym> = t288;

    // 0x141da155c: add edi, r14d
    *(bytes<0>*)<sym> = t318;

    // 0x141da155f: sub edi, ecx
    *(bytes<0>*)<sym> = t319;

    // 0x141da15c9: or ebx, r8d
    *(bytes<0>*)<sym> = t320;

    // 0x141da15cc: cmp rdx, rdi
    *(bytes<0>*)<sym> = t321;

    // 0x141da15cf: adc r11d, r8d
    *(bytes<0>*)<sym> = t322;

    // 0x141da15d5: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7842;

    // 0x141da15d8: sbb r11d, ebx
    *(bytes<0>*)<sym> = t323;

    // 0x141da160c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
    *(uint64_t*)0x7fff001fee20 = v7976;

    // 0x141da163c: mov qword ptr [r13 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
    *(uint64_t*)0x7fff001fef28 = v8049;

    // 0x141da1661: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8078;

    // 0x141da166f: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t338;
    *(uint8_t*)0x7fff001fef46 = t339;
    *(uint8_t*)0x7fff001fef45 = t340;
    *(uint8_t*)0x7fff001fef44 = t341;
    *(uint8_t*)0x7fff001fef43 = t342;
    *(uint8_t*)0x7fff001fef42 = t343;
    *(uint8_t*)0x7fff001fef41 = t344;
    *(uint64_t*)0x7fff001fef40 = v8097;

    // 0x141da1735: mov qword ptr [r13 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t345;
    *(uint8_t*)0x7fff001fef66 = t346;
    *(uint8_t*)0x7fff001fef65 = t347;
    *(uint8_t*)0x7fff001fef64 = t348;
    *(uint8_t*)0x7fff001fef63 = t349;
    *(uint8_t*)0x7fff001fef62 = t350;
    *(uint8_t*)0x7fff001fef61 = t351;
    *(uint64_t*)0x7fff001fef60 = v8275;

    // 0x141da1740: mov qword ptr [r13 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t352;
    *(uint8_t*)0x7fff001fef96 = t353;
    *(uint8_t*)0x7fff001fef95 = t354;
    *(uint8_t*)0x7fff001fef94 = t355;
    *(uint8_t*)0x7fff001fef93 = t356;
    *(uint8_t*)0x7fff001fef92 = t357;
    *(uint8_t*)0x7fff001fef91 = t358;
    *(uint64_t*)0x7fff001fef90 = v8294;

    // 0x141da17b2: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8413;

    // 0x141da1818: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8528;

    // 0x14043f809: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14043f80e;

    // 0x14043f816: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x14043f81a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t359;
    *(uint8_t*)0x7fff001feff6 = t360;
    *(uint8_t*)0x7fff001feff5 = t361;
    *(uint8_t*)0x7fff001feff4 = t362;
    *(uint8_t*)0x7fff001feff3 = t363;
    *(uint8_t*)0x7fff001feff2 = t364;
    *(uint8_t*)0x7fff001feff1 = t365;
    *(uint64_t*)0x7fff001feff0 = v8753;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t366;
    *(uint8_t*)0x7fff001fefee = t367;
    *(uint8_t*)0x7fff001fefed = t368;
    *(uint8_t*)0x7fff001fefec = t369;
    *(uint8_t*)0x7fff001fefeb = t370;
    *(uint8_t*)0x7fff001fefea = t371;
    *(uint8_t*)0x7fff001fefe9 = t372;
    *(uint64_t*)0x7fff001fefe8 = v8761;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t373;
    *(uint8_t*)0x7fff001fefe6 = t374;
    *(uint8_t*)0x7fff001fefe5 = t375;
    *(uint8_t*)0x7fff001fefe4 = t376;
    *(uint8_t*)0x7fff001fefe3 = t377;
    *(uint8_t*)0x7fff001fefe2 = t378;
    *(uint8_t*)0x7fff001fefe1 = t379;
    *(uint64_t*)0x7fff001fefe0 = v8793;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t380;
    *(uint8_t*)0x7fff001fefde = t381;
    *(uint8_t*)0x7fff001fefdd = t382;
    *(uint8_t*)0x7fff001fefdc = t383;
    *(uint8_t*)0x7fff001fefdb = t384;
    *(uint8_t*)0x7fff001fefda = t385;
    *(uint8_t*)0x7fff001fefd9 = t386;
    *(uint64_t*)0x7fff001fefd8 = v8791;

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
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;
```
