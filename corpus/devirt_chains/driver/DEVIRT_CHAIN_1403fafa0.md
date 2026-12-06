# Devirtualized pseudocode — chain driver_1403fafa0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fafa0` |
| seed | `0xd1bf1bb4e3af0d0b` |
| insns_emulated | `3934` |
| expected_insns | `1319` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1268 |
| raw mem_writes | 6362 |
| stmts after lifting | 2682 |
| constant-only writes before fold | 1666 |
| constant-only writes after fold  | 1666 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 935 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259bc
```

## CSE common sub-expressions

```
    t1 = (v2837 - v2831)
    t2 = (v3070 - v3005)
    t3 = (v3085 - v3063)
    t4 = (v3112 + v3104)
    t5 = (v3063 + v3005)
    t6 = (v3126 + v3122)
    t7 = (v3653 >> 0x24)
    t8 = (v3684 & v3496)
    t9 = (v3708 & v3496)
   t10 = (v3642 + v3717)
   t11 = (v3717 >> 0x25)
   t12 = (v3640 >> 0x25)
   t13 = concat(0x0, (((~(v3759) & ~(v3763)) == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3775)
   t15 = (v3767 & v3792)
   t16 = (v3721 & v3792)
   t17 = zext<?>(v3816)
   t18 = (v3801 - v3677)
   t19 = (v3849 + v3841)
   t20 = (v3833 << 0x25)
   t21 = (v3851 + v3859)
   t22 = (v3918 - v3911)
   t23 = (v3928 + v3920)
   t24 = (v3911 + v3005)
   t25 = (v3938 + v3948)
   t26 = (v6834 ^ v6830)
   t27 = (v6836 * v6830)
   t28 = (v6847 >> 0x3c)
   t29 = (v6856 >> 0x20)
   t30 = (v6858 >> (zext<64>(extract<7:0>(v6849)) & 0x3f))
   t31 = (v6865 ^ v6843)
   t32 = (v6882 * v6830)
   t33 = (v6895 ^ v6893)
   t34 = (v6897 * v6893)
   t35 = (v6908 >> 0x3c)
   t36 = (v6917 >> 0x20)
   t37 = (v6919 >> (zext<64>(extract<7:0>(v6910)) & 0x3f))
   t38 = (v6926 ^ v6904)
   t39 = (v6933 * v6893)
   t40 = (v6889 ^ v6940)
   t41 = (v6953 ^ v6951)
   t42 = (v6955 * v6951)
   t43 = (v6966 >> 0x3c)
   t44 = (v6975 >> 0x20)
   t45 = (v6977 >> (zext<64>(extract<7:0>(v6968)) & 0x3f))
   t46 = (v6991 ^ v6944)
   t47 = (v6984 ^ v6962)
   t48 = (v7000 * v6951)
   t49 = (v7007 ^ v6940)
   t50 = (v7018 ^ v7011)
   t51 = (v7020 | v6993)
   t52 = (v7036 ^ v7034)
   t53 = (v7038 * v7034)
   t54 = (v7049 >> 0x3c)
   t55 = (v7058 >> 0x20)
   t56 = (v7060 >> (zext<64>(extract<7:0>(v7051)) & 0x3f))
   t57 = (v7067 ^ v7045)
   t58 = (v7074 * v7034)
   t59 = (v7081 ^ v6940)
   t60 = (v7092 ^ v7085)
   t61 = (v7094 | v7027)
   t62 = concat(0x0, ((v7165 == 1) ? 0x1 : 0x0))
   t63 = (v7171 ^ v7169)
   t64 = (v7173 * v7169)
   t65 = (v7184 >> 0x3c)
   t66 = (v7193 >> 0x20)
   t67 = (v7195 >> (zext<64>(extract<7:0>(v7186)) & 0x3f))
   t68 = (v7202 ^ v7180)
   t69 = (v7216 * v7169)
   t70 = (v7223 ^ v6940)
   t71 = (v7277 + v7269)
   t72 = (v7381 * v6832)
   t73 = (v7601 - v7599)
   t74 = (v7625 - v7617)
   t75 = -(v7617)
   t76 = (v7766 & v7764)
   t77 = (v7754 & v7764)
   t78 = (v7782 >> 0x29)
   t79 = zext<?>(v7802)
   t80 = zext<?>(v7818)
   t81 = zext<?>(v7842)
   t82 = (v7843 << 0x29)
   t83 = (v7743 - v7858)
   t84 = (v8038 - v7858)
   t85 = -(v7858)
   t86 = concat(extract<63:8>(v8934), 0x1)
   t87 = (v8983 - v8833)
   t88 = (v8993 + v8833)
   t89 = (v9016 + v9018)
   t90 = (v9018 + v3033)
   t91 = (v9380 + v7227)
   t92 = (v9779 * v9777)
   t93 = (v9785 >> 0x20)
   t94 = (v9794 >> 0x3c)
   t95 = (v9787 >> (zext<64>(extract<7:0>(v9796)) & 0x3f))
   t96 = (v9803 ^ v9781)
   t97 = (v9812 * v9777)
   t98 = (v9819 ^ v9773)
   t99 = (v9844 * v9823)
  t100 = -(v9846)
  t101 = (v9862 * v9823)
  t102 = (v9868 ^ v9773)
  t103 = (v9870 ^ v9864)
  t104 = (v9884 * v9823)
  t105 = (v9890 - v9886)
  t106 = extract<63:56>(v2048)
  t107 = extract<55:48>(v2048)
  t108 = extract<47:40>(v2048)
  t109 = extract<39:32>(v2048)
  t110 = extract<31:24>(v2048)
  t111 = extract<23:16>(v2048)
  t112 = extract<15:8>(v2048)
  t113 = extract<63:56>(v2050)
  t114 = extract<55:48>(v2050)
  t115 = extract<47:40>(v2050)
  t116 = extract<39:32>(v2050)
  t117 = extract<31:24>(v2050)
  t118 = extract<23:16>(v2050)
  t119 = extract<15:8>(v2050)
  t120 = extract<63:56>(v2054)
  t121 = extract<55:48>(v2054)
  t122 = extract<47:40>(v2054)
  t123 = extract<39:32>(v2054)
  t124 = extract<31:24>(v2054)
  t125 = extract<23:16>(v2054)
  t126 = extract<15:8>(v2054)
  t127 = extract<63:56>(v2058)
  t128 = extract<55:48>(v2058)
  t129 = extract<47:40>(v2058)
  t130 = extract<39:32>(v2058)
  t131 = extract<31:24>(v2058)
  t132 = extract<23:16>(v2058)
  t133 = extract<15:8>(v2058)
  t134 = extract<63:56>(v2056)
  t135 = extract<55:48>(v2056)
  t136 = extract<47:40>(v2056)
  t137 = extract<39:32>(v2056)
  t138 = extract<31:24>(v2056)
  t139 = extract<23:16>(v2056)
  t140 = extract<15:8>(v2056)
  t141 = extract<63:56>(v2051)
  t142 = extract<55:48>(v2051)
  t143 = extract<47:40>(v2051)
  t144 = extract<39:32>(v2051)
  t145 = extract<31:24>(v2051)
  t146 = extract<23:16>(v2051)
  t147 = extract<15:8>(v2051)
  t148 = extract<63:56>(v2053)
  t149 = extract<55:48>(v2053)
  t150 = extract<47:40>(v2053)
  t151 = extract<39:32>(v2053)
  t152 = extract<31:24>(v2053)
  t153 = extract<23:16>(v2053)
  t154 = extract<15:8>(v2053)
  t155 = extract<63:56>(v2055)
  t156 = extract<55:48>(v2055)
  t157 = extract<47:40>(v2055)
  t158 = extract<39:32>(v2055)
  t159 = extract<31:24>(v2055)
  t160 = extract<23:16>(v2055)
  t161 = extract<15:8>(v2055)
  t162 = extract<63:56>(v2057)
  t163 = extract<55:48>(v2057)
  t164 = extract<47:40>(v2057)
  t165 = extract<39:32>(v2057)
  t166 = extract<31:24>(v2057)
  t167 = extract<23:16>(v2057)
  t168 = extract<15:8>(v2057)
  t169 = extract<63:56>(v2403)
  t170 = extract<55:48>(v2403)
  t171 = extract<47:40>(v2403)
  t172 = extract<39:32>(v2403)
  t173 = extract<31:24>(v2403)
  t174 = extract<23:16>(v2403)
  t175 = extract<15:8>(v2403)
  t176 = extract<63:56>(v2059)
  t177 = extract<55:48>(v2059)
  t178 = extract<47:40>(v2059)
  t179 = extract<39:32>(v2059)
  t180 = extract<31:24>(v2059)
  t181 = extract<23:16>(v2059)
  t182 = extract<15:8>(v2059)
  t183 = extract<63:56>(v2049)
  t184 = extract<55:48>(v2049)
  t185 = extract<47:40>(v2049)
  t186 = extract<39:32>(v2049)
  t187 = extract<31:24>(v2049)
  t188 = extract<23:16>(v2049)
  t189 = extract<15:8>(v2049)
  t190 = extract<63:56>(v2805)
  t191 = extract<55:48>(v2805)
  t192 = extract<47:40>(v2805)
  t193 = extract<39:32>(v2805)
  t194 = extract<31:24>(v2805)
  t195 = extract<23:16>(v2805)
  t196 = extract<15:8>(v2805)
  t197 = extract<63:56>(v2818)
  t198 = extract<55:48>(v2818)
  t199 = extract<47:40>(v2818)
  t200 = extract<39:32>(v2818)
  t201 = extract<31:24>(v2818)
  t202 = extract<23:16>(v2818)
  t203 = extract<15:8>(v2818)
  t204 = extract<63:56>(v2879)
  t205 = extract<55:48>(v2879)
  t206 = extract<47:40>(v2879)
  t207 = extract<39:32>(v2879)
  t208 = extract<31:24>(v2879)
  t209 = extract<23:16>(v2879)
  t210 = extract<15:8>(v2879)
  t211 = extract<63:56>(v2979)
  t212 = extract<55:48>(v2979)
  t213 = extract<47:40>(v2979)
  t214 = extract<39:32>(v2979)
  t215 = extract<31:24>(v2979)
  t216 = extract<23:16>(v2979)
  t217 = extract<15:8>(v2979)
  t218 = extract<63:56>(v3007)
  t219 = extract<55:48>(v3007)
  t220 = extract<47:40>(v3007)
  t221 = extract<39:32>(v3007)
  t222 = extract<31:24>(v3007)
  t223 = extract<23:16>(v3007)
  t224 = extract<15:8>(v3007)
  t225 = extract<63:56>(v3020)
  t226 = extract<55:48>(v3020)
  t227 = extract<47:40>(v3020)
  t228 = extract<39:32>(v3020)
  t229 = extract<31:24>(v3020)
  t230 = extract<23:16>(v3020)
  t231 = extract<15:8>(v3020)
  t232 = extract<63:56>(v3033)
  t233 = extract<55:48>(v3033)
  t234 = extract<47:40>(v3033)
  t235 = extract<39:32>(v3033)
  t236 = extract<31:24>(v3033)
  t237 = extract<23:16>(v3033)
  t238 = extract<15:8>(v3033)
  t239 = extract<63:56>(v3046)
  t240 = extract<55:48>(v3046)
  t241 = extract<47:40>(v3046)
  t242 = extract<39:32>(v3046)
  t243 = extract<31:24>(v3046)
  t244 = extract<23:16>(v3046)
  t245 = extract<15:8>(v3046)
  t246 = extract<63:56>(v3005)
  t247 = extract<55:48>(v3005)
  t248 = extract<47:40>(v3005)
  t249 = extract<39:32>(v3005)
  t250 = extract<31:24>(v3005)
  t251 = extract<23:16>(v3005)
  t252 = extract<15:8>(v3005)
  t253 = extract<63:56>(v3085)
  t254 = extract<55:48>(v3085)
  t255 = extract<47:40>(v3085)
  t256 = extract<39:32>(v3085)
  t257 = extract<31:24>(v3085)
  t258 = extract<23:16>(v3085)
  t259 = extract<15:8>(v3085)
  t260 = (v3686 - v3710)
  t261 = (extract<31:0>(v3736) + extract<31:0>(v3729))
  t262 = (v3801 - v3794)
  t263 = ((v3775 + extract<31:0>(v3765)) + zext<?>(v3810))
  t264 = extract<63:56>(v3952)
  t265 = extract<55:48>(v3952)
  t266 = extract<47:40>(v3952)
  t267 = extract<39:32>(v3952)
  t268 = extract<31:24>(v3952)
  t269 = extract<23:16>(v3952)
  t270 = extract<15:8>(v3952)
  t271 = extract<63:56>(v7227)
  t272 = extract<55:48>(v7227)
  t273 = extract<47:40>(v7227)
  t274 = extract<39:32>(v7227)
  t275 = extract<31:24>(v7227)
  t276 = extract<23:16>(v7227)
  t277 = extract<15:8>(v7227)
  t278 = extract<63:56>(v7720)
  t279 = extract<55:48>(v7720)
  t280 = extract<47:40>(v7720)
  t281 = extract<39:32>(v7720)
  t282 = extract<31:24>(v7720)
  t283 = extract<23:16>(v7720)
  t284 = extract<15:8>(v7720)
  t285 = extract<31:0>(v7784)
  t286 = (v7775 - v7768)
  t287 = (extract<31:0>(v7784) + zext<?>(v7812))
  t288 = (v7818 - (v7802 + zext<?>(v7836)))
  t289 = extract<63:56>(v8232)
  t290 = extract<55:48>(v8232)
  t291 = extract<47:40>(v8232)
  t292 = extract<39:32>(v8232)
  t293 = extract<31:24>(v8232)
  t294 = extract<23:16>(v8232)
  t295 = extract<15:8>(v8232)
  t296 = extract<63:56>(v8897)
  t297 = extract<55:48>(v8897)
  t298 = extract<47:40>(v8897)
  t299 = extract<39:32>(v8897)
  t300 = extract<31:24>(v8897)
  t301 = extract<23:16>(v8897)
  t302 = extract<15:8>(v8897)
  t303 = extract<63:56>(v7931)
  t304 = extract<55:48>(v7931)
  t305 = extract<47:40>(v7931)
  t306 = extract<39:32>(v7931)
  t307 = extract<31:24>(v7931)
  t308 = extract<23:16>(v7931)
  t309 = extract<15:8>(v7931)
  t310 = extract<63:56>(v8934)
  t311 = extract<55:48>(v8934)
  t312 = extract<47:40>(v8934)
  t313 = extract<39:32>(v8934)
  t314 = extract<31:24>(v8934)
  t315 = extract<23:16>(v8934)
  t316 = extract<15:8>(v8934)
  t317 = extract<63:56>(v8997)
  t318 = extract<55:48>(v8997)
  t319 = extract<47:40>(v8997)
  t320 = extract<39:32>(v8997)
  t321 = extract<31:24>(v8997)
  t322 = extract<23:16>(v8997)
  t323 = extract<15:8>(v8997)
  t324 = extract<63:56>(v9651)
  t325 = extract<55:48>(v9651)
  t326 = extract<47:40>(v9651)
  t327 = extract<39:32>(v9651)
  t328 = extract<31:24>(v9651)
  t329 = extract<23:16>(v9651)
  t330 = extract<15:8>(v9651)
  t331 = extract<63:56>(v9659)
  t332 = extract<55:48>(v9659)
  t333 = extract<47:40>(v9659)
  t334 = extract<39:32>(v9659)
  t335 = extract<31:24>(v9659)
  t336 = extract<23:16>(v9659)
  t337 = extract<15:8>(v9659)
  t338 = extract<63:56>(v9691)
  t339 = extract<55:48>(v9691)
  t340 = extract<47:40>(v9691)
  t341 = extract<39:32>(v9691)
  t342 = extract<31:24>(v9691)
  t343 = extract<23:16>(v9691)
  t344 = extract<15:8>(v9691)
  t345 = extract<7:0>(v9837)
  t346 = (0x2 * extract<7:0>(v9837))
  t347 = (0x3 * extract<7:0>(v9837))
  t348 = (0x4 * extract<7:0>(v9837))
  t349 = (0x5 * extract<7:0>(v9837))
  t350 = (0x6 * extract<7:0>(v9837))
  t351 = (0x7 * extract<7:0>(v9837))
  t352 = (0x8 * extract<7:0>(v9837))
  t353 = (0x9 * extract<7:0>(v9837))
  t354 = (0xa * extract<7:0>(v9837))
  t355 = (0xb * extract<7:0>(v9837))
  t356 = (0xc * extract<7:0>(v9837))
  t357 = (0xd * extract<7:0>(v9837))
  t358 = (0xe * extract<7:0>(v9837))
  t359 = (0xf * extract<7:0>(v9837))
  t360 = (0x10 * extract<7:0>(v9837))
  t361 = (0x11 * extract<7:0>(v9837))
  t362 = (0x12 * extract<7:0>(v9837))
  t363 = (0x13 * extract<7:0>(v9837))
  t364 = (0x14 * extract<7:0>(v9837))
  t365 = (0x15 * extract<7:0>(v9837))
  t366 = (0x16 * extract<7:0>(v9837))
  t367 = (0x17 * extract<7:0>(v9837))
  t368 = (0x18 * extract<7:0>(v9837))
  t369 = (0x19 * extract<7:0>(v9837))
  t370 = (0x1a * extract<7:0>(v9837))
  t371 = (0x1b * extract<7:0>(v9837))
  t372 = (0x1c * extract<7:0>(v9837))
  t373 = (0x1d * extract<7:0>(v9837))
  t374 = (0x1e * extract<7:0>(v9837))
  t375 = (0x1f * extract<7:0>(v9837))
  t376 = (0x20 * extract<7:0>(v9837))
  t377 = (0x21 * extract<7:0>(v9837))
  t378 = (0x22 * extract<7:0>(v9837))
  t379 = (0x23 * extract<7:0>(v9837))
  t380 = (0x24 * extract<7:0>(v9837))
  t381 = (0x25 * extract<7:0>(v9837))
  t382 = (0x26 * extract<7:0>(v9837))
  t383 = (0x27 * extract<7:0>(v9837))
  t384 = (0x28 * extract<7:0>(v9837))
  t385 = (0x29 * extract<7:0>(v9837))
  t386 = (0x2a * extract<7:0>(v9837))
  t387 = (0x2b * extract<7:0>(v9837))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141803984: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a00f34: mov rbp, rsp
    rbp = v2770;

    // 0x140a00f3e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a00f49: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140a00f55: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140a00f61: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140a00f69: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140a00f78: mov rcx, rdx
    rcx = v2835;

    // 0x140a00f7b: mov r10, rdx
    r10 = v2835;

    // 0x140a00f7e: sub rcx, rax
    rcx = t1;

    // 0x140a00f98: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140a00fd5: imul rcx, rdx
    rcx = v2841;

    // 0x140a00fd9: mov rdi, rdx
    rdi = v2945;

    // 0x140a00fe0: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140a00fe8: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140a00ff7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140a01006: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140a01012: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x140a0101a: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140a01029: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140a01038: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140a01047: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140a01067: mov rdx, r10
    rdx = v2839;

    // 0x140a0106a: mov rcx, r10
    rcx = v2839;

    // 0x140a01071: sub rdx, r11
    rdx = t2;

    // 0x140a01078: sub rdx, rax
    rdx = t3;

    // 0x140a01085: add r10, rdx
    r10 = t4;

    // 0x140a01088: imul r10, rdi
    r10 = v3114;

    // 0x140a0108c: add rax, r11
    rax = t5;

    // 0x140a0108f: add rax, r10
    rax = t6;

    // 0x140a010d4: mov rsi, rax
    rsi = v3197;

    // 0x140a010e0: mov rdx, r10
    rdx = v3144;

    // 0x140a010e6: mov r11, r10
    r11 = v3144;

    // 0x140a0111d: mov r12, r10
    r12 = v3274;

    // 0x140a0112e: mov r14, r15
    r14 = v3306;

    // 0x140a01138: mov r11, rcx
    r11 = v3072;

    // 0x140a0113b: mov r10, r9
    r10 = v2964;

    // 0x140a01159: mov rbx, r11
    rbx = v3371;

    // 0x140a0116b: add r12, r13
    r12 = v3385;

    // 0x140a01172: add r14, r12
    r14 = v3396;

    // 0x140a01182: mov rcx, r14
    rcx = v3411;

    // 0x140a01192: add r14, rsi
    r14 = v3437;

    // 0x140a01195: mov rdx, rcx
    rdx = v3430;

    // 0x140a011cd: sub r9, rbx
    r9 = v3523;

    // 0x140a011f9: sub r11, rbx
    r11 = v3371;

    // 0x140a011fc: sub r11, r9
    r11 = v3606;

    // 0x140a011ff: add rbx, rdx
    rbx = v3583;

    // 0x140a01202: add rbx, r9
    rbx = v3622;

    // 0x140a01205: mov rdx, r8
    rdx = v3059;

    // 0x140a01208: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3007;

    // 0x140a0120f: lea rax, [r8 + r13]
    rax = v3640;

    // 0x140a01213: mov r15, r8
    r15 = v3059;

    // 0x140a0121a: mov r14, r13
    r14 = v3640;

    // 0x140a0121d: shr r14, 0x24
    r14 = t7;

    // 0x140a01233: mov r9, qword ptr [rbp - 0x68]
    r9 = v2833;

    // 0x140a0123a: mov rsi, r13
    rsi = v3640;

    // 0x140a0123d: and rsi, r12
    rsi = t8;

    // 0x140a01243: add rdx, rdx
    rdx = v3693;

    // 0x140a01246: mov rdi, rax
    rdi = v3642;

    // 0x140a01249: and rdi, r12
    rdi = t9;

    // 0x140a0124c: mov r8, qword ptr [rbp - 0x90]
    r8 = v3033;

    // 0x140a01253: lea r12, [rax + r8]
    r12 = t10;

    // 0x140a01257: sub r12, rdx
    r12 = v3719;

    // 0x140a0125a: shr r8, 0x25
    r8 = t11;

    // 0x140a0125e: shr r13, 0x25
    r13 = t12;

    // 0x140a0126b: seta cl
    rcx = t13;

    // 0x140a0126e: sub rax, rdx
    rax = v3642;

    // 0x140a01271: add r13d, r8d
    r13 = t14;

    // 0x140a01274: add r13d, r15d
    r13 = t14;

    // 0x140a01281: and rax, rdx
    rax = t15;

    // 0x140a01284: and r12, rdx
    r12 = t16;

    // 0x140a0128a: adc r13d, ecx
    r13 = t17;

    // 0x140a01290: sbb r13d, r14d
    r13 = t17;

    // 0x140a01293: sub r12, r10
    r12 = t18;

    // 0x140a012a0: add rax, r12
    rax = t19;

    // 0x140a012a3: shl r13, 0x25
    r13 = t20;

    // 0x140a012a7: add rax, r13
    rax = t21;

    // 0x140a012b7: mov r8, qword ptr [rbp - 0x18]
    r8 = v2909;

    // 0x140a012bf: add rcx, rax
    rcx = v3876;

    // 0x140a012d3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3085;

    // 0x140a012d7: sub rdx, rcx
    rdx = t22;

    // 0x140a012e4: add rax, rdx
    rax = t23;

    // 0x140a012e7: add rcx, qword ptr [rbp - 0x28]
    rcx = t24;

    // 0x140a012eb: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2945;

    // 0x140a012ef: imul rax, rdi
    rax = v3930;

    // 0x140a012f3: add rcx, rax
    rcx = t25;

    // 0x140a01307: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2966;

    // 0x140a01318: mov rax, r10
    rax = v3984;

    // 0x140a0132b: imul rcx, rdi
    rcx = v4004;

    // 0x140a01332: mov rdi, rdx
    rdi = v3980;

    // 0x140a01346: mov r15, r9
    r15 = v3675;

    // 0x140a0134c: mov rcx, r10
    rcx = v3984;

    // 0x140a0135f: mov rcx, rax
    rcx = v4068;

    // 0x140a01362: mov r9, qword ptr [rbp - 0x38]
    r9 = v3197;

    // 0x140a0137a: sub rdx, rcx
    rdx = v4093;

    // 0x140a0138a: sub rax, rcx
    rax = v4068;

    // 0x140a01390: add r11, rcx
    r11 = v4127;

    // 0x140a01397: mov rbx, r8
    rbx = v3884;

    // 0x140a0139a: sub rax, rsi
    rax = v4119;

    // 0x140a0139d: add r11, rsi
    r11 = v4135;

    // 0x140a013a0: mov r14, qword ptr [rbp - 0x40]
    r14 = v2866;

    // 0x140a013a8: add r11, rax
    r11 = v4157;

    // 0x140a013d9: mov r8, qword ptr [rbp - 0x60]
    r8 = v2964;

    // 0x140a013dd: mov rdx, r8
    rdx = v4226;

    // 0x140a013e6: mov rcx, rax
    rcx = v4209;

    // 0x140a013ed: mov r10, r9
    r10 = v4078;

    // 0x140a013f3: sub rdx, rcx
    rdx = v4254;

    // 0x140a01403: sub rax, rcx
    rax = v4209;

    // 0x140a01409: add r11, rcx
    r11 = v4288;

    // 0x140a01410: sub rax, rsi
    rax = v4280;

    // 0x140a01413: add r11, rsi
    r11 = v4296;

    // 0x140a0141a: add r11, rax
    r11 = v4316;

    // 0x140a0143b: mov r9, r15
    r9 = v4047;

    // 0x140a01452: add rdx, rax
    rdx = v4349;

    // 0x140a01476: mov rax, qword ptr [rbp - 0x10]
    rax = v3342;

    // 0x140a0147d: sub rax, rcx
    rax = v4430;

    // 0x140a01480: mov rdi, rax
    rdi = v4438;

    // 0x140a01493: add rdx, rcx
    rdx = v4458;

    // 0x140a0149a: add rdx, rax
    rdx = v4466;

    // 0x140a014a9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2992;

    // 0x140a014ad: mov rsi, rdx
    rsi = v4499;

    // 0x140a014c1: mov rdi, r11
    rdi = v4524;

    // 0x140a014cf: mov r15, rax
    r15 = v4537;

    // 0x140a014e1: add r15, rcx
    r15 = v4550;

    // 0x140a014e4: mov rcx, r15
    rcx = v4565;

    // 0x140a014e7: add r15, rdi
    r15 = v4530;

    // 0x140a01539: mov r8, r15
    r8 = v4575;

    // 0x140a015c1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2992;

    // 0x140a015db: mov rdx, r10
    rdx = v4623;

    // 0x140a015e4: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4605;

    // 0x140a0166d: mov r13, qword ptr [rbp - 0x68]
    r13 = v2833;

    // 0x140a016ae: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3952;

    // 0x140a016c4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4026;

    // 0x140a016da: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4171;

    // 0x140a016f0: btr r9, 0x3f
    r9 = v5156;

    // 0x140a016ff: mov rax, qword ptr [rbp - 0x98]
    rax = v2966;

    // 0x140a01706: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4585;

    // 0x140a0172a: mov r12, r13
    r12 = v5170;

    // 0x140a01730: mov r15, qword ptr [rbp - 0x38]
    r15 = v3197;

    // 0x140a01738: sub rcx, rdx
    rcx = v5398;

    // 0x140a01748: add rdx, rax
    rdx = v5361;

    // 0x140a01758: mov r8, rax
    r8 = v5440;

    // 0x140a01765: mov r9, rdi
    r9 = v5309;

    // 0x140a01768: xor rdi, rdx
    rdi = v5450;

    // 0x140a0176f: mov rcx, rdi
    rcx = v5461;

    // 0x140a01776: mov rax, rdi
    rax = v5461;

    // 0x140a01780: mov r14, qword ptr [rbp - 0x18]
    r14 = v2909;

    // 0x140a01788: add r8, rsi
    r8 = v5448;

    // 0x140a017a3: mov rsi, r9
    rsi = v5452;

    // 0x140a017a6: mov r11, r9
    r11 = v5452;

    // 0x140a017a9: xor rsi, rdx
    rsi = v5526;

    // 0x140a017b0: mov rcx, rsi
    rcx = v5539;

    // 0x140a017b7: mov r10, rsi
    r10 = v5539;

    // 0x140a017cb: mov r8, r9
    r8 = v5452;

    // 0x140a017ce: xor r8, rdi
    r8 = v5568;

    // 0x140a017d5: mov rcx, r8
    rcx = v5579;

    // 0x140a017dc: mov r9, r8
    r9 = v5579;

    // 0x140a0182a: mov r8, r11
    r8 = v5530;

    // 0x140a0182d: xor r8, rdx
    r8 = v5678;

    // 0x140a01834: mov rcx, r8
    rcx = v5700;

    // 0x140a0183b: mov r9, r8
    r9 = v5700;

    // 0x140a01872: mov r8, r11
    r8 = v5530;

    // 0x140a01875: xor r8, rsi
    r8 = v5776;

    // 0x140a0187c: mov rcx, r8
    rcx = v5787;

    // 0x140a01883: mov r9, r8
    r9 = v5787;

    // 0x140a018b0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4328;

    // 0x140a018bb: mov r11, rcx
    r11 = v5857;

    // 0x140a018cc: mov r9, qword ptr [rbp - 0x70]
    r9 = v2992;

    // 0x140a018d0: mov r8, r9
    r8 = v5867;

    // 0x140a018d3: xor r8, rsi
    r8 = v5865;

    // 0x140a018da: mov rcx, r8
    rcx = v5878;

    // 0x140a018e1: mov rax, r8
    rax = v5878;

    // 0x140a018ee: mov r13, r11
    r13 = v5907;

    // 0x140a01906: mov rsi, r9
    rsi = v5867;

    // 0x140a01909: xor rsi, rdx
    rsi = v5938;

    // 0x140a01910: mov rcx, rsi
    rcx = v5949;

    // 0x140a01917: mov r8, rsi
    r8 = v5949;

    // 0x140a01938: mov r11, rcx
    r11 = v5998;

    // 0x140a0194c: mov rsi, r9
    rsi = v5867;

    // 0x140a0194f: xor rsi, rdx
    rsi = v6018;

    // 0x140a01956: mov rcx, rsi
    rcx = v6029;

    // 0x140a0195d: mov r8, rsi
    r8 = v6029;

    // 0x140a01989: mov rsi, r15
    rsi = v5406;

    // 0x140a0199b: sub rdx, rdi
    rdx = v6111;

    // 0x140a019a9: mov rcx, r11
    rcx = v6005;

    // 0x140a019bf: mov r8, r9
    r8 = v5867;

    // 0x140a019c2: mov r11, r9
    r11 = v5867;

    // 0x140a019c5: xor r8, rsi
    r8 = v6156;

    // 0x140a019cc: mov rcx, r8
    rcx = v6169;

    // 0x140a019d3: mov r9, r8
    r9 = v6169;

    // 0x140a01a00: mov r9, rcx
    r9 = v6243;

    // 0x140a01a0d: mov r8, r11
    r8 = v6160;

    // 0x140a01a10: xor r8, rsi
    r8 = v6247;

    // 0x140a01a17: mov rcx, r8
    rcx = v6258;

    // 0x140a01a1e: mov r11, r8
    r11 = v6258;

    // 0x140a01a43: add rdx, rdi
    rdx = v6096;

    // 0x140a01a46: mov rcx, r11
    rcx = v6318;

    // 0x140a01a49: sub rcx, rdx
    rcx = v6344;

    // 0x140a01a5d: add r15, rdx
    r15 = v6336;

    // 0x140a01a6a: mov rdx, r10
    rdx = v5855;

    // 0x140a01a6d: xor rdx, rdi
    rdx = v6376;

    // 0x140a01a74: mov rcx, rdx
    rcx = v6387;

    // 0x140a01a7b: mov rsi, rdx
    rsi = v6387;

    // 0x140a01a92: mov r9, r10
    r9 = v5855;

    // 0x140a01a95: xor r9, r8
    r9 = v6423;

    // 0x140a01a9c: mov rcx, r9
    rcx = v6434;

    // 0x140a01aa3: mov rdx, r9
    rdx = v6434;

    // 0x140a01aaa: shr rdx, cl
    rdx = v6449;

    // 0x140a01ac5: mov r8, r10
    r8 = v5855;

    // 0x140a01ac8: xor r8, rdi
    r8 = v6485;

    // 0x140a01acf: mov rcx, r8
    rcx = v6496;

    // 0x140a01ad6: mov r9, r8
    r9 = v6496;

    // 0x140a01aed: mov r11, rcx
    r11 = v6527;

    // 0x140a01b18: mov r13, r12
    r13 = v5396;

    // 0x140a01b28: sub r12, r15
    r12 = v6596;

    // 0x140a01b36: mov rcx, r11
    rcx = v6534;

    // 0x140a01b49: mov r8, r10
    r8 = v5855;

    // 0x140a01b50: xor r8, rdi
    r8 = v6634;

    // 0x140a01b57: mov rcx, r8
    rcx = v6656;

    // 0x140a01b5e: mov r9, r8
    r9 = v6656;

    // 0x140a01b97: mov rbx, rdi
    rbx = v6736;

    // 0x140a01ba8: mov r9, r10
    r9 = v5855;

    // 0x140a01bab: xor r9, r8
    r9 = v6756;

    // 0x140a01bb2: mov rcx, r9
    rcx = v6767;

    // 0x140a01bb9: mov rdi, r9
    rdi = v6767;

    // 0x140a01bcd: sub rdi, r15
    rdi = v6807;

    // 0x140a01bd0: sub rdi, r12
    rdi = v6814;

    // 0x140a01bdd: mov r14, qword ptr [rbp - 0x130]
    r14 = v2805;

    // 0x140a01be4: mov r10, r14
    r10 = v6832;

    // 0x140a01be7: xor r10, r9
    r10 = t26;

    // 0x140a01bea: imul r10, r9
    r10 = t27;

    // 0x140a01bee: mov rcx, r10
    rcx = v6843;

    // 0x140a01bf1: shr rcx, 0x3c
    rcx = t28;

    // 0x140a01bf5: mov r8, r10
    r8 = v6843;

    // 0x140a01bf8: shr r8, 0x20
    r8 = t29;

    // 0x140a01bfc: shr r8, cl
    r8 = t30;

    // 0x140a01c0c: xor r8, r10
    r8 = t31;

    // 0x140a01c0f: imul r8, r9
    r8 = t32;

    // 0x140a01c1d: mov r10, r14
    r10 = v6832;

    // 0x140a01c20: xor r10, r9
    r10 = t33;

    // 0x140a01c23: imul r10, r9
    r10 = t34;

    // 0x140a01c27: mov rcx, r10
    rcx = v6904;

    // 0x140a01c2a: shr rcx, 0x3c
    rcx = t35;

    // 0x140a01c2e: mov rdi, r10
    rdi = v6904;

    // 0x140a01c31: shr rdi, 0x20
    rdi = t36;

    // 0x140a01c35: shr rdi, cl
    rdi = t37;

    // 0x140a01c38: xor rdi, r10
    rdi = t38;

    // 0x140a01c3b: imul rdi, r9
    rdi = t39;

    // 0x140a01c3f: xor r8, rdi
    r8 = t40;

    // 0x140a01c4c: mov r10, r14
    r10 = v6832;

    // 0x140a01c4f: xor r10, r9
    r10 = t41;

    // 0x140a01c52: imul r10, r9
    r10 = t42;

    // 0x140a01c56: mov rcx, r10
    rcx = v6962;

    // 0x140a01c59: shr rcx, 0x3c
    rcx = t43;

    // 0x140a01c5d: mov r11, r10
    r11 = v6962;

    // 0x140a01c60: shr r11, 0x20
    r11 = t44;

    // 0x140a01c64: shr r11, cl
    r11 = t45;

    // 0x140a01c71: xor rcx, r8
    rcx = t46;

    // 0x140a01c74: xor r11, r10
    r11 = t47;

    // 0x140a01c77: imul r11, r9
    r11 = t48;

    // 0x140a01c7b: xor r11, rdi
    r11 = t49;

    // 0x140a01c88: xor r8, r11
    r8 = t50;

    // 0x140a01c8b: or r8, rcx
    r8 = t51;

    // 0x140a01c98: mov r10, r14
    r10 = v6832;

    // 0x140a01c9b: xor r10, r9
    r10 = t52;

    // 0x140a01c9e: imul r10, r9
    r10 = t53;

    // 0x140a01ca2: mov rcx, r10
    rcx = v7045;

    // 0x140a01ca5: shr rcx, 0x3c
    rcx = t54;

    // 0x140a01ca9: mov r11, r10
    r11 = v7045;

    // 0x140a01cac: shr r11, 0x20
    r11 = t55;

    // 0x140a01cb0: shr r11, cl
    r11 = t56;

    // 0x140a01cb3: xor r11, r10
    r11 = t57;

    // 0x140a01cb6: imul r11, r9
    r11 = t58;

    // 0x140a01cba: xor r11, rdi
    r11 = t59;

    // 0x140a01cc7: xor rcx, r11
    rcx = t60;

    // 0x140a01cd1: mov r11, qword ptr [rbp - 0x40]
    r11 = v2866;

    // 0x140a01cdc: add r10, r15
    r10 = v6368;

    // 0x140a01ce9: sub rbx, r10
    rbx = v7126;

    // 0x140a01cfa: or rcx, r8
    rcx = t61;

    // 0x140a01cfd: sete dl
    rdx = t62;

    // 0x140a01d0a: mov rax, r14
    rax = v6832;

    // 0x140a01d0d: xor rax, r8
    rax = t63;

    // 0x140a01d10: imul rax, r8
    rax = t64;

    // 0x140a01d14: mov rcx, rax
    rcx = v7180;

    // 0x140a01d17: shr rcx, 0x3c
    rcx = t65;

    // 0x140a01d1b: mov r9, rax
    r9 = v7180;

    // 0x140a01d1e: shr r9, 0x20
    r9 = t66;

    // 0x140a01d22: shr r9, cl
    r9 = t67;

    // 0x140a01d28: xor r9, rax
    r9 = t68;

    // 0x140a01d2b: imul r9, r8
    r9 = t69;

    // 0x140a01d2f: xor r9, rdi
    r9 = t70;

    // 0x140a01d39: sub r9, r15
    r9 = v7227;

    // 0x140a01d3c: sub r9, r12
    r9 = v7245;

    // 0x140a01d3f: sub r9, rsi
    r9 = v7253;

    // 0x140a01d42: sub r9, rbx
    r9 = v7261;

    // 0x140a01d4f: add rax, r9
    rax = t71;

    // 0x140a01d52: add r10, qword ptr [rbp - 0xb8]
    r10 = v2792;

    // 0x140a01d59: add r10, rbx
    r10 = v7287;

    // 0x140a01d69: mov rdi, rcx
    rdi = v7305;

    // 0x140a01d70: mov r9, rdx
    r9 = v7209;

    // 0x140a01d7a: mov rsi, r13
    rsi = v6587;

    // 0x140a01d85: mov r8, qword ptr [rbp - 0x58]
    r8 = v5530;

    // 0x140a01d89: mov rdx, r8
    rdx = v7351;

    // 0x140a01d8f: add rdi, rax
    rdi = v7313;

    // 0x140a01da3: imul rax, r14
    rax = t72;

    // 0x140a01da7: sub rax, rdx
    rax = v7383;

    // 0x140a01daa: mov r11, qword ptr [rbp - 0x20]
    r11 = v5907;

    // 0x140a01db2: add rax, rdx
    rax = v7355;

    // 0x140a01db5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6289;

    // 0x140a01db9: or rcx, qword ptr [rbp - 0x10]
    rcx = v6121;

    // 0x140a01dc7: mov rdx, rsi
    rdx = v7332;

    // 0x140a01dd4: sub r13, rax
    r13 = v7422;

    // 0x140a01de8: mov rbx, rcx
    rbx = v7411;

    // 0x140a01df3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5292;

    // 0x140a01dfa: sub rdx, rax
    rdx = v7483;

    // 0x140a01dfd: sub rdx, r13
    rdx = v7490;

    // 0x140a01e00: mov rcx, r14
    rcx = v6832;

    // 0x140a01e03: sub rcx, rax
    rcx = v7506;

    // 0x140a01e06: sub rcx, r13
    rcx = v7508;

    // 0x140a01e09: add r13, rax
    r13 = v7401;

    // 0x140a01e0c: mov r10, qword ptr [rbp - 0x48]
    r10 = v6736;

    // 0x140a01e10: mov rax, r10
    rax = v7532;

    // 0x140a01e13: mov r14, qword ptr [rbp - 0x50]
    r14 = v6606;

    // 0x140a01e17: or rax, r14
    rax = v7536;

    // 0x140a01e1e: mov rdi, rax
    rdi = v7538;

    // 0x140a01e25: sub rcx, rdx
    rcx = v7516;

    // 0x140a01e28: add r13, rdx
    r13 = v7545;

    // 0x140a01e2b: mov r12, qword ptr [rbp - 0x18]
    r12 = v7136;

    // 0x140a01e2f: or r12, r9
    r12 = v7319;

    // 0x140a01e36: add r13, rcx
    r13 = v7587;

    // 0x140a01e39: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3033;

    // 0x140a01e40: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2818;

    // 0x140a01e47: sub rsi, rcx
    rsi = t73;

    // 0x140a01e4a: mov rax, r11
    rax = v7395;

    // 0x140a01e51: add rcx, rax
    rcx = v7599;

    // 0x140a01e54: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3020;

    // 0x140a01e5b: sub rdx, rcx
    rdx = t74;

    // 0x140a01e62: mov r11, rbx
    r11 = v7462;

    // 0x140a01e65: add rax, rdx
    rax = v7635;

    // 0x140a01e68: sub rsi, rax
    rsi = v7603;

    // 0x140a01e6b: mov rax, qword ptr [rbp - 0x30]
    rax = v5855;

    // 0x140a01e6f: sub rax, rcx
    rax = t75;

    // 0x140a01e72: sub rax, rdx
    rax = v7659;

    // 0x140a01e75: add rdx, rcx
    rdx = v7617;

    // 0x140a01e7c: sub rsi, rax
    rsi = v7649;

    // 0x140a01e7f: add rdx, rax
    rdx = v7675;

    // 0x140a01e86: mov r15, r12
    r15 = v7580;

    // 0x140a01e8d: add rdx, rsi
    rdx = v7695;

    // 0x140a01e97: mov r12, r8
    r12 = v7351;

    // 0x140a01e9a: mov rax, r8
    rax = v7351;

    // 0x140a01e9d: mov r9, qword ptr [rbp - 0x140]
    r9 = v2879;

    // 0x140a01ea4: or rax, r9
    rax = v7743;

    // 0x140a01ea7: lea rcx, [r8 + r9]
    rcx = v7743;

    // 0x140a01eab: mov rdx, rcx
    rdx = v7752;

    // 0x140a01ebb: mov rdi, r9
    rdi = v7743;

    // 0x140a01ebe: and rdi, rsi
    rdi = t76;

    // 0x140a01ec1: and rdx, rsi
    rdx = t77;

    // 0x140a01ec4: mov r8, r9
    r8 = v7743;

    // 0x140a01ec7: shr r8, 0x29
    r8 = t78;

    // 0x140a01ecb: mov rax, r12
    rax = v7739;

    // 0x140a01ed4: or ebx, r8d
    rbx = t79;

    // 0x140a01eda: adc eax, r8d
    rax = t80;

    // 0x140a01ee3: sbb eax, ebx
    rax = t81;

    // 0x140a01ee5: shl rax, 0x29
    rax = t82;

    // 0x140a01ee9: or rax, rcx
    rax = v7851;

    // 0x140a01eec: sub r9, rax
    r9 = t83;

    // 0x140a01eef: mov rcx, r15
    rcx = v7707;

    // 0x140a01ef2: or rcx, r14
    rcx = v7536;

    // 0x140a01ef5: mov r15, rcx
    r15 = v7875;

    // 0x140a01eff: or r15, r11
    r15 = v7639;

    // 0x140a01f02: mov r14, qword ptr [rbp - 0x20]
    r14 = v5907;

    // 0x140a01f06: or r15, r14
    r15 = v7902;

    // 0x140a01f09: or r15, r10
    r15 = v7532;

    // 0x140a01f10: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6225;

    // 0x140a01f1e: add r15, rax
    r15 = v7858;

    // 0x140a01f2e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6121;

    // 0x140a01f4b: or rcx, r10
    rcx = v7532;

    // 0x140a01f4e: or rcx, rdx
    rcx = v7986;

    // 0x140a01f5b: imul rdx, rcx
    rdx = v8007;

    // 0x140a01f6c: imul rcx, qword ptr [rbp - 0x60]
    rcx = v2964;

    // 0x140a01f75: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2979;

    // 0x140a01f7c: sub r10, rax
    r10 = t84;

    // 0x140a01f7f: mov rbx, r11
    rbx = v7639;

    // 0x140a01f82: or rbx, r14
    rbx = v7902;

    // 0x140a01f85: mov rcx, r10
    rcx = v8040;

    // 0x140a01f8c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5292;

    // 0x140a01f90: mov rsi, rdx
    rsi = v8063;

    // 0x140a01fa6: mov r12, rdx
    r12 = v8063;

    // 0x140a01fb3: and r9, r11
    r9 = v8089;

    // 0x140a01fc0: mov rsi, r12
    rsi = v8087;

    // 0x140a01fd2: or rdx, rsi
    rdx = v8125;

    // 0x140a01fd5: sub rdx, rax
    rdx = t85;

    // 0x140a01fd8: add rax, rcx
    rax = v7858;

    // 0x140a01fdb: sub rdx, rcx
    rdx = v8170;

    // 0x140a01fde: mov rsi, r10
    rsi = v8040;

    // 0x140a01fe1: sub rsi, rcx
    rsi = v8194;

    // 0x140a01fe4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7538;

    // 0x140a01fec: add rax, rdx
    rax = v8178;

    // 0x140a01fef: sub rsi, rdx
    rsi = v8196;

    // 0x140a01ff2: mov r8, qword ptr [rbp - 0x18]
    r8 = v7580;

    // 0x140a01ffa: add rsi, rax
    rsi = v8210;

    // 0x140a02004: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2992;

    // 0x140a0201a: mov r12, r14
    r12 = v8253;

    // 0x140a0202b: add r12, rcx
    r12 = v8251;

    // 0x140a0202e: mov rdx, r10
    rdx = v8259;

    // 0x140a02031: sub rdx, rcx
    rdx = v8279;

    // 0x140a02037: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5339;

    // 0x140a02042: add rcx, rdx
    rcx = v8296;

    // 0x140a02045: add rax, rdx
    rax = v8298;

    // 0x140a02056: add rsi, rdx
    rsi = v8320;

    // 0x140a0205e: sub rax, rcx
    rax = v8310;

    // 0x140a02066: sub rsi, rcx
    rsi = v8327;

    // 0x140a02069: sub rsi, rax
    rsi = v8351;

    // 0x140a02079: add r12, rcx
    r12 = v8335;

    // 0x140a0207c: sub r10, rcx
    r10 = v8259;

    // 0x140a0207f: add r12, rax
    r12 = v8347;

    // 0x140a02082: sub r10, rax
    r10 = v8385;

    // 0x140a02089: add r12, rdx
    r12 = v8409;

    // 0x140a0208c: sub r10, rdx
    r10 = v8401;

    // 0x140a02093: mov r14, r8
    r14 = v8226;

    // 0x140a02096: add r10, r12
    r10 = v8413;

    // 0x140a020a3: mov r9, qword ptr [rbp - 0x78]
    r9 = v5275;

    // 0x140a020a7: lea rsi, [r9 + rdx]
    rsi = v8443;

    // 0x140a020c5: add rax, r9
    rax = v8466;

    // 0x140a020c8: mov rcx, rax
    rcx = v8468;

    // 0x140a020e2: mov rdx, rsi
    rdx = v8486;

    // 0x140a02115: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4478;

    // 0x140a0211c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5496;

    // 0x140a02138: mov rsi, r12
    rsi = v8625;

    // 0x140a02151: mov rcx, rdx
    rcx = v8657;

    // 0x140a0215f: mov rax, r8
    rax = v8670;

    // 0x140a02170: mov r9, rax
    r9 = v8687;

    // 0x140a021c8: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6712;

    // 0x140a021d6: mov r8, qword ptr [rbp - 0x68]
    r8 = v2833;

    // 0x140a021ed: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x140a021f4: mov r11, qword ptr [rbp - 0xc8]
    r11 = v7362;

    // 0x140a02204: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7720;

    // 0x140a02215: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8023;

    // 0x140a02221: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8232;

    // 0x140a02238: setne cl
    rcx = t86;

    // 0x140a0223b: or cl, sil
    rcx = t86;

    // 0x140a0223e: and cl, al
    rcx = t86;

    // 0x140a02243: or rax, r14
    rax = v8974;

    // 0x140a02246: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3007;

    // 0x140a0224d: sub rcx, rdx
    rcx = t87;

    // 0x140a02250: imul rcx, rax
    rcx = v8985;

    // 0x140a02254: add rcx, rdx
    rcx = t88;

    // 0x140a0225f: mov rax, qword ptr [rbp - 0xb0]
    rax = v3020;

    // 0x140a02266: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3523;

    // 0x140a0226d: add rax, rcx
    rax = t89;

    // 0x140a02270: add rcx, qword ptr [rbp - 0x90]
    rcx = t90;

    // 0x140a0227b: sub rcx, rbx
    rcx = v9028;

    // 0x140a0227e: sub rax, rbx
    rax = v9020;

    // 0x140a02281: add rbx, qword ptr [rbp - 0x148]
    rbx = v3583;

    // 0x140a02288: mov r9, qword ptr [rbp - 0x40]
    r9 = v7538;

    // 0x140a02290: sub rax, rcx
    rax = v9048;

    // 0x140a02293: add rbx, rcx
    rbx = v9056;

    // 0x140a0229a: add rbx, rax
    rbx = v9078;

    // 0x140a022a5: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3046;

    // 0x140a022ac: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5855;

    // 0x140a022b0: sub rdx, rcx
    rdx = v9109;

    // 0x140a022b3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5907;

    // 0x140a022b7: mov rax, rbx
    rax = v9121;

    // 0x140a022be: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7422;

    // 0x140a022c5: sub rdi, rcx
    rdi = v9129;

    // 0x140a022c8: sub rdi, rax
    rdi = v9131;

    // 0x140a022e0: add rcx, rax
    rcx = v9125;

    // 0x140a022e3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5530;

    // 0x140a022e7: sub rsi, rcx
    rsi = v9169;

    // 0x140a022ea: sub rsi, rdi
    rsi = v9171;

    // 0x140a022f1: add rcx, rdi
    rcx = v9157;

    // 0x140a022f4: add rdi, rax
    rdi = v9125;

    // 0x140a022f7: mov rax, rdx
    rax = v9113;

    // 0x140a022fa: sub rax, rdi
    rax = v9207;

    // 0x140a022fd: add rcx, rsi
    rcx = v9187;

    // 0x140a02300: sub rax, rsi
    rax = v9209;

    // 0x140a02307: add rax, rcx
    rax = v9217;

    // 0x140a02312: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5630;

    // 0x140a02316: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6318;

    // 0x140a0233a: mov r8, qword ptr [rbp - 0x38]
    r8 = v6289;

    // 0x140a02345: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2792;

    // 0x140a0234c: sub rcx, rax
    rcx = v9293;

    // 0x140a0235f: mov rcx, rdi
    rcx = v9256;

    // 0x140a02365: add rcx, rax
    rcx = v9331;

    // 0x140a02379: add rax, rdx
    rax = v9349;

    // 0x140a0238e: add rax, qword ptr [rbp - 0xf8]
    rax = t91;

    // 0x140a0239d: mov r10, qword ptr [rbp - 0x98]
    r10 = v2966;

    // 0x140a023b4: add rcx, rax
    rcx = v9406;

    // 0x140a023c1: mov rax, rbx
    rax = v9121;

    // 0x140a023da: add rcx, rdx
    rcx = v9441;

    // 0x140a023f0: sub rdx, rcx
    rdx = v9426;

    // 0x140a023f3: add rsi, rdx
    rsi = v9455;

    // 0x140a023fa: sub rdx, rsi
    rdx = v9461;

    // 0x140a02407: add rdi, rdx
    rdi = v9489;

    // 0x140a0240f: sub rdx, rdi
    rdx = v9481;

    // 0x140a0241c: add r8, rdx
    r8 = v9511;

    // 0x140a02424: sub rdx, r8
    rdx = v9503;

    // 0x140a02431: add r9, rdx
    r9 = v9533;

    // 0x140a02438: add rax, r10
    rax = v9394;

    // 0x140a0243b: add rax, rcx
    rax = v9547;

    // 0x140a0243e: add rax, rsi
    rax = v9555;

    // 0x140a02441: add rax, rdi
    rax = v9563;

    // 0x140a02444: add rax, r8
    rax = v9571;

    // 0x140a02447: add rax, r9
    rax = v9579;

    // 0x140a02461: pop rbp
    rbp = v2057;

    // 0x14040a575: mov rsp, r12
    rsp = v8871;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7591;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8897;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7931;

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
    r9 = v8934;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8435;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8997;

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
    rbx = v9090;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9237;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9645;

    // 0x14014ff7b: mov rax, rcx
    rax = v9639;

    // 0x14014ff88: mov r10, rsi
    r10 = v9773;

    // 0x14014ff8b: imul r10, r8
    r10 = t92;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9781;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t93;

    // 0x14014ff96: mov rcx, r10
    rcx = v9781;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t94;

    // 0x14014ff9d: shr rbx, cl
    rbx = t95;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9695;

    // 0x14014ffa3: xor rbx, r10
    rbx = t96;

    // 0x14014ffa6: imul rbx, r8
    rbx = t97;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t98;

    // 0x14014ffb1: or rax, r9
    rax = v9669;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t99;

    // 0x14014ffc9: neg rcx
    rcx = t100;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t101;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t102;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t103;

    // 0x14014fff8: imul rdx, rbx
    rdx = t104;

    // 0x140150003: sub r9, rdx
    r9 = t105;

    // 0x140150006: mov rdx, rax
    rdx = v9837;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t106;
    *(uint8_t*)0x7fff001fee4e = t107;
    *(uint8_t*)0x7fff001fee4d = t108;
    *(uint8_t*)0x7fff001fee4c = t109;
    *(uint8_t*)0x7fff001fee4b = t110;
    *(uint8_t*)0x7fff001fee4a = t111;
    *(uint8_t*)0x7fff001fee49 = t112;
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
    *(uint8_t*)0x7fff001fee77 = t113;
    *(uint8_t*)0x7fff001fee76 = t114;
    *(uint8_t*)0x7fff001fee75 = t115;
    *(uint8_t*)0x7fff001fee74 = t116;
    *(uint8_t*)0x7fff001fee73 = t117;
    *(uint8_t*)0x7fff001fee72 = t118;
    *(uint8_t*)0x7fff001fee71 = t119;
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
    *(uint8_t*)0x7fff001fee97 = t120;
    *(uint8_t*)0x7fff001fee96 = t121;
    *(uint8_t*)0x7fff001fee95 = t122;
    *(uint8_t*)0x7fff001fee94 = t123;
    *(uint8_t*)0x7fff001fee93 = t124;
    *(uint8_t*)0x7fff001fee92 = t125;
    *(uint8_t*)0x7fff001fee91 = t126;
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
    *(uint8_t*)0x7fff001feecf = t127;
    *(uint8_t*)0x7fff001feece = t128;
    *(uint8_t*)0x7fff001feecd = t129;
    *(uint8_t*)0x7fff001feecc = t130;
    *(uint8_t*)0x7fff001feecb = t131;
    *(uint8_t*)0x7fff001feeca = t132;
    *(uint8_t*)0x7fff001feec9 = t133;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t134;
    *(uint8_t*)0x7fff001fee26 = t135;
    *(uint8_t*)0x7fff001fee25 = t136;
    *(uint8_t*)0x7fff001fee24 = t137;
    *(uint8_t*)0x7fff001fee23 = t138;
    *(uint8_t*)0x7fff001fee22 = t139;
    *(uint8_t*)0x7fff001fee21 = t140;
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
    *(uint8_t*)0x7fff001fef2f = t141;
    *(uint8_t*)0x7fff001fef2e = t142;
    *(uint8_t*)0x7fff001fef2d = t143;
    *(uint8_t*)0x7fff001fef2c = t144;
    *(uint8_t*)0x7fff001fef2b = t145;
    *(uint8_t*)0x7fff001fef2a = t146;
    *(uint8_t*)0x7fff001fef29 = t147;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t148;
    *(uint8_t*)0x7fff001fef3e = t149;
    *(uint8_t*)0x7fff001fef3d = t150;
    *(uint8_t*)0x7fff001fef3c = t151;
    *(uint8_t*)0x7fff001fef3b = t152;
    *(uint8_t*)0x7fff001fef3a = t153;
    *(uint8_t*)0x7fff001fef39 = t154;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t155;
    *(uint8_t*)0x7fff001fef46 = t156;
    *(uint8_t*)0x7fff001fef45 = t157;
    *(uint8_t*)0x7fff001fef44 = t158;
    *(uint8_t*)0x7fff001fef43 = t159;
    *(uint8_t*)0x7fff001fef42 = t160;
    *(uint8_t*)0x7fff001fef41 = t161;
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
    *(uint8_t*)0x7fff001fef67 = t162;
    *(uint8_t*)0x7fff001fef66 = t163;
    *(uint8_t*)0x7fff001fef65 = t164;
    *(uint8_t*)0x7fff001fef64 = t165;
    *(uint8_t*)0x7fff001fef63 = t166;
    *(uint8_t*)0x7fff001fef62 = t167;
    *(uint8_t*)0x7fff001fef61 = t168;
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
    *(uint8_t*)0x7fff001fef97 = t169;
    *(uint8_t*)0x7fff001fef96 = t170;
    *(uint8_t*)0x7fff001fef95 = t171;
    *(uint8_t*)0x7fff001fef94 = t172;
    *(uint8_t*)0x7fff001fef93 = t173;
    *(uint8_t*)0x7fff001fef92 = t174;
    *(uint8_t*)0x7fff001fef91 = t175;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t176;
    *(uint8_t*)0x7fff001fef9e = t177;
    *(uint8_t*)0x7fff001fef9d = t178;
    *(uint8_t*)0x7fff001fef9c = t179;
    *(uint8_t*)0x7fff001fef9b = t180;
    *(uint8_t*)0x7fff001fef9a = t181;
    *(uint8_t*)0x7fff001fef99 = t182;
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
    *(uint8_t*)0x7fff001fefb7 = t183;
    *(uint8_t*)0x7fff001fefb6 = t184;
    *(uint8_t*)0x7fff001fefb5 = t185;
    *(uint8_t*)0x7fff001fefb4 = t186;
    *(uint8_t*)0x7fff001fefb3 = t187;
    *(uint8_t*)0x7fff001fefb2 = t188;
    *(uint8_t*)0x7fff001fefb1 = t189;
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

    // 0x1403fafb7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141803995: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418039a6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a00f33: push rbp
    *(uint8_t*)0x7fff001fee37 = t162;
    *(uint8_t*)0x7fff001fee36 = t163;
    *(uint8_t*)0x7fff001fee35 = t164;
    *(uint8_t*)0x7fff001fee34 = t165;
    *(uint8_t*)0x7fff001fee33 = t166;
    *(uint8_t*)0x7fff001fee32 = t167;
    *(uint8_t*)0x7fff001fee31 = t168;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a00f42: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xc5;
    *(uint8_t*)0x7fff001fed7e = 0xe2;
    *(uint8_t*)0x7fff001fed7d = 0xe4;
    *(uint8_t*)0x7fff001fed7c = 0xda;
    *(uint8_t*)0x7fff001fed7b = 0x53;
    *(uint8_t*)0x7fff001fed7a = 0x7f;
    *(uint8_t*)0x7fff001fed79 = 0xac;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x140a00f4e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t190;
    *(uint8_t*)0x7fff001fed06 = t191;
    *(uint8_t*)0x7fff001fed05 = t192;
    *(uint8_t*)0x7fff001fed04 = t193;
    *(uint8_t*)0x7fff001fed03 = t194;
    *(uint8_t*)0x7fff001fed02 = t195;
    *(uint8_t*)0x7fff001fed01 = t196;
    *(uint64_t*)0x7fff001fed00 = v2805;

    // 0x140a00f5a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t197;
    *(uint8_t*)0x7fff001fedae = t198;
    *(uint8_t*)0x7fff001fedad = t199;
    *(uint8_t*)0x7fff001fedac = t200;
    *(uint8_t*)0x7fff001fedab = t201;
    *(uint8_t*)0x7fff001fedaa = t202;
    *(uint8_t*)0x7fff001feda9 = t203;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x140a00f8d: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x528a5631de9f41d6;

    // 0x140a00f94: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2866;

    // 0x140a00f9d: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t204;
    *(uint8_t*)0x7fff001fecf6 = t205;
    *(uint8_t*)0x7fff001fecf5 = t206;
    *(uint8_t*)0x7fff001fecf4 = t207;
    *(uint8_t*)0x7fff001fecf3 = t208;
    *(uint8_t*)0x7fff001fecf2 = t209;
    *(uint8_t*)0x7fff001fecf1 = t210;
    *(uint64_t*)0x7fff001fecf0 = v2879;

    // 0x140a00fb1: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xa63069993d65ffde;

    // 0x140a00fb8: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2909;

    // 0x140a00fc6: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xa63069993d65ffdd;

    // 0x140a00fcc: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x140a00fdc: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2945;

    // 0x140a00ff0: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2966;

    // 0x140a00fff: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t211;
    *(uint8_t*)0x7fff001fed96 = t212;
    *(uint8_t*)0x7fff001fed95 = t213;
    *(uint8_t*)0x7fff001fed94 = t214;
    *(uint8_t*)0x7fff001fed93 = t215;
    *(uint8_t*)0x7fff001fed92 = t216;
    *(uint8_t*)0x7fff001fed91 = t217;
    *(uint64_t*)0x7fff001fed90 = v2979;

    // 0x140a0100e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2992;

    // 0x140a01022: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t218;
    *(uint8_t*)0x7fff001fed8e = t219;
    *(uint8_t*)0x7fff001fed8d = t220;
    *(uint8_t*)0x7fff001fed8c = t221;
    *(uint8_t*)0x7fff001fed8b = t222;
    *(uint8_t*)0x7fff001fed8a = t223;
    *(uint8_t*)0x7fff001fed89 = t224;
    *(uint64_t*)0x7fff001fed88 = v3007;

    // 0x140a01031: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t225;
    *(uint8_t*)0x7fff001fed86 = t226;
    *(uint8_t*)0x7fff001fed85 = t227;
    *(uint8_t*)0x7fff001fed84 = t228;
    *(uint8_t*)0x7fff001fed83 = t229;
    *(uint8_t*)0x7fff001fed82 = t230;
    *(uint8_t*)0x7fff001fed81 = t231;
    *(uint64_t*)0x7fff001fed80 = v3020;

    // 0x140a01040: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t232;
    *(uint8_t*)0x7fff001feda6 = t233;
    *(uint8_t*)0x7fff001feda5 = t234;
    *(uint8_t*)0x7fff001feda4 = t235;
    *(uint8_t*)0x7fff001feda3 = t236;
    *(uint8_t*)0x7fff001feda2 = t237;
    *(uint8_t*)0x7fff001feda1 = t238;
    *(uint64_t*)0x7fff001feda0 = v3033;

    // 0x140a0104f: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t239;
    *(uint8_t*)0x7fff001fecd6 = t240;
    *(uint8_t*)0x7fff001fecd5 = t241;
    *(uint8_t*)0x7fff001fecd4 = t242;
    *(uint8_t*)0x7fff001fecd3 = t243;
    *(uint8_t*)0x7fff001fecd2 = t244;
    *(uint8_t*)0x7fff001fecd1 = t245;
    *(uint64_t*)0x7fff001fecd0 = v3046;

    // 0x140a0106d: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t246;
    *(uint8_t*)0x7fff001fee0e = t247;
    *(uint8_t*)0x7fff001fee0d = t248;
    *(uint8_t*)0x7fff001fee0c = t249;
    *(uint8_t*)0x7fff001fee0b = t250;
    *(uint8_t*)0x7fff001fee0a = t251;
    *(uint8_t*)0x7fff001fee09 = t252;
    *(uint64_t*)0x7fff001fee08 = v3005;

    // 0x140a01074: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t253;
    *(uint8_t*)0x7fff001fee06 = t254;
    *(uint8_t*)0x7fff001fee05 = t255;
    *(uint8_t*)0x7fff001fee04 = t256;
    *(uint8_t*)0x7fff001fee03 = t257;
    *(uint8_t*)0x7fff001fee02 = t258;
    *(uint8_t*)0x7fff001fee01 = t259;
    *(uint64_t*)0x7fff001fee00 = v3085;

    // 0x140a010aa: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x33;
    *(uint8_t*)0x7fff001fedce = 0x8d;
    *(uint8_t*)0x7fff001fedcd = 0x54;
    *(uint8_t*)0x7fff001fedcc = 0xe6;
    *(uint8_t*)0x7fff001fedcb = 0xf;
    *(uint8_t*)0x7fff001fedca = 0x2b;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x140a010bb: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf97baaad46860563;

    // 0x140a010be: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140a010ce: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf97baaad46860564;

    // 0x140a010d7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3197;

    // 0x140a01116: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x140a0113e: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2964;

    // 0x140a01145: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3342;

    // 0x140a0119e: cmp r13, r12
    *(bytes<0>*)<sym> = v3385;

    // 0x140a011a4: cmp rcx, r12
    *(bytes<0>*)<sym> = v3430;

    // 0x140a011ba: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a011c6: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xff;
    *(uint8_t*)0x7fff001fece6 = 0xff;
    *(uint8_t*)0x7fff001fece5 = 0x80;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0xe0;
    *(uint8_t*)0x7fff001fece1 = 0xf;
    *(uint64_t*)0x7fff001fece0 = v3523;

    // 0x140a011ed: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v3583;

    // 0x140a01268: cmp rsi, rdi
    *(bytes<0>*)<sym> = t260;

    // 0x140a01271: add r13d, r8d
    *(bytes<0>*)<sym> = t261;

    // 0x140a01287: cmp r12, rax
    *(bytes<0>*)<sym> = t262;

    // 0x140a0128a: adc r13d, ecx
    *(bytes<0>*)<sym> = t263;

    // 0x140a0128d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a012c2: mov qword ptr [r11 + rbx], rcx
    *(uint8_t*)0x7fff001ff05f = 0xff;
    *(uint8_t*)0x7fff001ff05e = 0xff;
    *(uint8_t*)0x7fff001ff05d = 0xff;
    *(uint8_t*)0x7fff001ff05c = 0xff;
    *(uint8_t*)0x7fff001ff05b = 0xff;
    *(uint8_t*)0x7fff001ff05a = 0xf8;
    *(uint8_t*)0x7fff001ff059 = 0x5e;
    *(uint64_t*)0x7fff001ff058 = v3890;

    // 0x140a012f6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t264;
    *(uint8_t*)0x7fff001fee06 = t265;
    *(uint8_t*)0x7fff001fee05 = t266;
    *(uint8_t*)0x7fff001fee04 = t267;
    *(uint8_t*)0x7fff001fee03 = t268;
    *(uint8_t*)0x7fff001fee02 = t269;
    *(uint8_t*)0x7fff001fee01 = t270;
    *(uint64_t*)0x7fff001fee00 = v3952;

    // 0x140a01338: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4026;

    // 0x140a013ab: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4171;

    // 0x140a0141d: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4328;

    // 0x140a0149d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x75;
    *(uint8_t*)0x7fff001fecfe = 0xe5;
    *(uint8_t*)0x7fff001fecfd = 0x90;
    *(uint8_t*)0x7fff001fecfc = 0x16;
    *(uint8_t*)0x7fff001fecfb = 0x65;
    *(uint8_t*)0x7fff001fecfa = 0x1e;
    *(uint8_t*)0x7fff001fecf9 = 0x34;
    *(uint64_t*)0x7fff001fecf8 = v4478;

    // 0x140a014dd: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4550;

    // 0x140a014f7: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4585;

    // 0x140a01508: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4605;

    // 0x140a0154d: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a01554: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a0155d: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140a01563: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140a0158f: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a015a7: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a015e8: cmp qword ptr [rbp - 0x80], rsi
    *(bytes<0>*)<sym> = v4550;

    // 0x140a015ef: cmp r10, rsi
    *(bytes<0>*)<sym> = v4623;

    // 0x140a01613: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a01625: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a01674: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a01682: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a016a1: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a016b6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5275;

    // 0x140a016cc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5292;

    // 0x140a016f8: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x84;
    *(uint8_t*)0x7fff001fed16 = 0x3e;
    *(uint8_t*)0x7fff001fed15 = 0x5;
    *(uint8_t*)0x7fff001fed14 = 0x99;
    *(uint8_t*)0x7fff001fed13 = 0x25;
    *(uint8_t*)0x7fff001fed12 = 0xcd;
    *(uint8_t*)0x7fff001fed11 = 0x80;
    *(uint64_t*)0x7fff001fed10 = v5339;

    // 0x140a0178b: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v5496;

    // 0x140a017f7: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x21;
    *(uint8_t*)0x7fff001fedb6 = 0x3e;
    *(uint8_t*)0x7fff001fedb5 = 0x77;
    *(uint8_t*)0x7fff001fedb4 = 0x8c;
    *(uint8_t*)0x7fff001fedb3 = 0x37;
    *(uint8_t*)0x7fff001fedb2 = 0xbc;
    *(uint8_t*)0x7fff001fedb1 = 0x63;
    *(uint64_t*)0x7fff001fedb0 = v5630;

    // 0x140a01818: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140a01826: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5530;

    // 0x140a0185c: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140a018a3: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf5919a98058f310d;

    // 0x140a018be: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140a018f1: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5907;

    // 0x140a0193b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x25;
    *(uint8_t*)0x7fff001fed4e = 0x7d;
    *(uint8_t*)0x7fff001fed4d = 0xd0;
    *(uint8_t*)0x7fff001fed4c = 0x8a;
    *(uint8_t*)0x7fff001fed4b = 0x9;
    *(uint8_t*)0x7fff001fed4a = 0x4d;
    *(uint8_t*)0x7fff001fed49 = 0xbe;
    *(uint64_t*)0x7fff001fed48 = v5998;

    // 0x140a0197e: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0xf3;
    *(uint8_t*)0x7fff001fed46 = 0x9b;
    *(uint8_t*)0x7fff001fed45 = 0x75;
    *(uint8_t*)0x7fff001fed44 = 0x12;
    *(uint8_t*)0x7fff001fed43 = 0x50;
    *(uint8_t*)0x7fff001fed42 = 0xcd;
    *(uint8_t*)0x7fff001fed41 = 0x9a;
    *(uint64_t*)0x7fff001fed40 = v6078;

    // 0x140a019a1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6121;

    // 0x140a019f6: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x1c;
    *(uint8_t*)0x7fff001fed56 = 0x90;
    *(uint8_t*)0x7fff001fed55 = 0xd0;
    *(uint8_t*)0x7fff001fed54 = 0xac;
    *(uint8_t*)0x7fff001fed53 = 0xb2;
    *(uint8_t*)0x7fff001fed52 = 0x68;
    *(uint8_t*)0x7fff001fed51 = 0x9c;
    *(uint64_t*)0x7fff001fed50 = v6225;

    // 0x140a01a2e: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6289;

    // 0x140a01a3c: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x4a;
    *(uint8_t*)0x7fff001fed1d = 0x47;
    *(uint8_t*)0x7fff001fed1c = 0xf;
    *(uint8_t*)0x7fff001fed1b = 0xb8;
    *(uint8_t*)0x7fff001fed1a = 0x75;
    *(uint8_t*)0x7fff001fed19 = 0x4c;
    *(uint64_t*)0x7fff001fed18 = v6318;

    // 0x140a01af0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xaa;
    *(uint8_t*)0x7fff001fed26 = 0x4a;
    *(uint8_t*)0x7fff001fed25 = 0xfc;
    *(uint8_t*)0x7fff001fed24 = 0x5f;
    *(uint8_t*)0x7fff001fed23 = 0x8c;
    *(uint8_t*)0x7fff001fed22 = 0xf7;
    *(uint8_t*)0x7fff001fed21 = 0xd9;
    *(uint64_t*)0x7fff001fed20 = v6527;

    // 0x140a01b0e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xee;
    *(uint8_t*)0x7fff001fed2e = 0x87;
    *(uint8_t*)0x7fff001fed2d = 0x46;
    *(uint8_t*)0x7fff001fed2c = 0x1f;
    *(uint8_t*)0x7fff001fed2b = 0x67;
    *(uint8_t*)0x7fff001fed2a = 0x53;
    *(uint8_t*)0x7fff001fed29 = 0x47;
    *(uint64_t*)0x7fff001fed28 = v6567;

    // 0x140a01b2e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6606;

    // 0x140a01b4c: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5855;

    // 0x140a01b82: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x58;
    *(uint8_t*)0x7fff001fed36 = 0x47;
    *(uint8_t*)0x7fff001fed35 = 0x43;
    *(uint8_t*)0x7fff001fed34 = 0x3;
    *(uint8_t*)0x7fff001fed33 = 0x45;
    *(uint8_t*)0x7fff001fed32 = 0x81;
    *(uint8_t*)0x7fff001fed31 = 0xc4;
    *(uint64_t*)0x7fff001fed30 = v6712;

    // 0x140a01b9a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6736;

    // 0x140a01cf0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7136;

    // 0x140a01d32: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t271;
    *(uint8_t*)0x7fff001fed3e = t272;
    *(uint8_t*)0x7fff001fed3d = t273;
    *(uint8_t*)0x7fff001fed3c = t274;
    *(uint8_t*)0x7fff001fed3b = t275;
    *(uint8_t*)0x7fff001fed3a = t276;
    *(uint8_t*)0x7fff001fed39 = t277;
    *(uint64_t*)0x7fff001fed38 = v7227;

    // 0x140a01d73: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7209;

    // 0x140a01d92: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xa1;
    *(uint8_t*)0x7fff001fed6e = 0x5;
    *(uint8_t*)0x7fff001fed6d = 0x70;
    *(uint8_t*)0x7fff001fed6c = 0xf8;
    *(uint8_t*)0x7fff001fed6b = 0x6;
    *(uint8_t*)0x7fff001fed6a = 0x25;
    *(uint8_t*)0x7fff001fed69 = 0x9d;
    *(uint64_t*)0x7fff001fed68 = v7362;

    // 0x140a01dcd: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0xe8;
    *(uint8_t*)0x7fff001fed66 = 0x41;
    *(uint8_t*)0x7fff001fed65 = 0xa;
    *(uint8_t*)0x7fff001fed64 = 0xa9;
    *(uint8_t*)0x7fff001fed63 = 0xc2;
    *(uint8_t*)0x7fff001fed62 = 0x84;
    *(uint8_t*)0x7fff001fed61 = 0xce;
    *(uint64_t*)0x7fff001fed60 = v7422;

    // 0x140a01e21: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7538;

    // 0x140a01e89: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7580;

    // 0x140a01e90: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t278;
    *(uint8_t*)0x7fff001fedae = t279;
    *(uint8_t*)0x7fff001fedad = t280;
    *(uint8_t*)0x7fff001fedac = t281;
    *(uint8_t*)0x7fff001fedab = t282;
    *(uint8_t*)0x7fff001fedaa = t283;
    *(uint8_t*)0x7fff001feda9 = t284;
    *(uint64_t*)0x7fff001feda8 = v7720;

    // 0x140a01ed4: or ebx, r8d
    *(bytes<0>*)<sym> = t285;

    // 0x140a01ed7: cmp rdx, rdi
    *(bytes<0>*)<sym> = t286;

    // 0x140a01eda: adc eax, r8d
    *(bytes<0>*)<sym> = t287;

    // 0x140a01ee0: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7775;

    // 0x140a01ee3: sbb eax, ebx
    *(bytes<0>*)<sym> = t288;

    // 0x140a01ef8: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7639;

    // 0x140a01f71: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v8023;

    // 0x140a01fb8: cmp r9, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a01fc6: cmp r9, rsi
    *(bytes<0>*)<sym> = v8091;

    // 0x140a01ffd: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t289;
    *(uint8_t*)0x7fff001fed96 = t290;
    *(uint8_t*)0x7fff001fed95 = t291;
    *(uint8_t*)0x7fff001fed94 = t292;
    *(uint8_t*)0x7fff001fed93 = t293;
    *(uint8_t*)0x7fff001fed92 = t294;
    *(uint8_t*)0x7fff001fed91 = t295;
    *(uint64_t*)0x7fff001fed90 = v8232;

    // 0x140a020db: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a020fc: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffff86becf2d3;

    // 0x140a02105: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1084d1e186;

    // 0x140a02123: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8595;

    // 0x140a021b5: cmp r11, r9
    *(bytes<0>*)<sym> = 0x15c8a0000000;

    // 0x140a021bb: cmp rax, r9
    *(bytes<0>*)<sym> = 0xc44bf1000000;

    // 0x140a021fb: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xa1;
    *(uint8_t*)0x7fff001fee46 = 0x5;
    *(uint8_t*)0x7fff001fee45 = 0x70;
    *(uint8_t*)0x7fff001fee44 = 0xf8;
    *(uint8_t*)0x7fff001fee43 = 0x6;
    *(uint8_t*)0x7fff001fee42 = 0x25;
    *(uint8_t*)0x7fff001fee41 = 0x9d;
    *(uint64_t*)0x7fff001fee40 = v8873;

    // 0x140a021ff: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7591;

    // 0x140a0220b: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t296;
    *(uint8_t*)0x7fff001fee76 = t297;
    *(uint8_t*)0x7fff001fee75 = t298;
    *(uint8_t*)0x7fff001fee74 = t299;
    *(uint8_t*)0x7fff001fee73 = t300;
    *(uint8_t*)0x7fff001fee72 = t301;
    *(uint8_t*)0x7fff001fee71 = t302;
    *(uint64_t*)0x7fff001fee70 = v8897;

    // 0x140a02210: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t303;
    *(uint8_t*)0x7fff001fee96 = t304;
    *(uint8_t*)0x7fff001fee95 = t305;
    *(uint8_t*)0x7fff001fee94 = t306;
    *(uint8_t*)0x7fff001fee93 = t307;
    *(uint8_t*)0x7fff001fee92 = t308;
    *(uint8_t*)0x7fff001fee91 = t309;
    *(uint64_t*)0x7fff001fee90 = v7931;

    // 0x140a02219: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8921;

    // 0x140a02228: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t310;
    *(uint8_t*)0x7fff001fef2e = t311;
    *(uint8_t*)0x7fff001fef2d = t312;
    *(uint8_t*)0x7fff001fef2c = t313;
    *(uint8_t*)0x7fff001fef2b = t314;
    *(uint8_t*)0x7fff001fef2a = t315;
    *(uint8_t*)0x7fff001fef29 = t316;
    *(uint64_t*)0x7fff001fef28 = v8934;

    // 0x140a02230: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8435;

    // 0x140a02257: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t317;
    *(uint8_t*)0x7fff001fef46 = t318;
    *(uint8_t*)0x7fff001fef45 = t319;
    *(uint8_t*)0x7fff001fef44 = t320;
    *(uint8_t*)0x7fff001fef43 = t321;
    *(uint8_t*)0x7fff001fef42 = t322;
    *(uint8_t*)0x7fff001fef41 = t323;
    *(uint64_t*)0x7fff001fef40 = v8997;

    // 0x140a0229d: mov qword ptr [r12 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint64_t*)0x7fff001fef90 = v9090;

    // 0x140a0230a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9237;

    // 0x140a0237c: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9361;

    // 0x140a023c8: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9414;

    // 0x14040a578: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x14040a57d;

    // 0x14040a585: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xa5;
    *(uint64_t*)0x7fff001feff8 = 0x14040a589;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t324;
    *(uint8_t*)0x7fff001feff6 = t325;
    *(uint8_t*)0x7fff001feff5 = t326;
    *(uint8_t*)0x7fff001feff4 = t327;
    *(uint8_t*)0x7fff001feff3 = t328;
    *(uint8_t*)0x7fff001feff2 = t329;
    *(uint8_t*)0x7fff001feff1 = t330;
    *(uint64_t*)0x7fff001feff0 = v9651;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t331;
    *(uint8_t*)0x7fff001fefee = t332;
    *(uint8_t*)0x7fff001fefed = t333;
    *(uint8_t*)0x7fff001fefec = t334;
    *(uint8_t*)0x7fff001fefeb = t335;
    *(uint8_t*)0x7fff001fefea = t336;
    *(uint8_t*)0x7fff001fefe9 = t337;
    *(uint64_t*)0x7fff001fefe8 = v9659;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t338;
    *(uint8_t*)0x7fff001fefe6 = t339;
    *(uint8_t*)0x7fff001fefe5 = t340;
    *(uint8_t*)0x7fff001fefe4 = t341;
    *(uint8_t*)0x7fff001fefe3 = t342;
    *(uint8_t*)0x7fff001fefe2 = t343;
    *(uint8_t*)0x7fff001fefe1 = t344;
    *(uint64_t*)0x7fff001fefe0 = v9691;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v9689;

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
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;
```
