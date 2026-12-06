# Devirtualized pseudocode — chain driver_1403b7b0d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b7b0d` |
| seed | `0x72e28ccbabe1e724` |
| insns_emulated | `3228` |
| expected_insns | `1002` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x10e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 968 |
| raw mem_writes | 5273 |
| stmts after lifting | 1997 |
| constant-only writes before fold | 1195 |
| constant-only writes after fold  | 1195 |
| byte-stores coalesced | 87 |
| stmts killed by DCE | 652 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x10ea
```

## CSE common sub-expressions

```
    t1 = (v2909 & v2896)
    t2 = (v2965 >> 0x1e)
    t3 = (v2967 & v2896)
    t4 = zext<?>(v3092)
    t5 = (v3132 >> 0x16)
    t6 = zext<?>(v3183)
    t7 = zext<?>(v3191)
    t8 = (v3199 >> 0x17)
    t9 = zext<?>(v3235)
   t10 = concat(0x0, (((~(v3253) & ~(v3257)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3285)
   t12 = zext<?>(v3296)
   t13 = zext<?>(v3320)
   t14 = (v3312 << 0x17)
   t15 = (v3192 | v3328)
   t16 = (v3073 >> 0x2e)
   t17 = concat(0x0, (((~(v3380) & ~(v3384)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3388)
   t19 = concat(0x0, ((v3409 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3413)
   t21 = zext<?>(v3421)
   t22 = (v3435 >> 0x3c)
   t23 = (v3576 >> 0x2d)
   t24 = zext<?>(v3672)
   t25 = zext<?>(v3689)
   t26 = (v3698 << 0x2e)
   t27 = (v3713 & v3335)
   t28 = (v3715 | v3706)
   t29 = (v6013 ^ v6011)
   t30 = (v6015 * v6011)
   t31 = (v6026 >> 0x3c)
   t32 = (v6035 >> 0x20)
   t33 = (v6037 >> (zext<64>(extract<7:0>(v6028)) & 0x3f))
   t34 = (v6044 ^ v6022)
   t35 = (v6061 * v6011)
   t36 = (v6074 ^ v6072)
   t37 = (v6076 * v6072)
   t38 = (v6087 >> 0x3c)
   t39 = (v6096 >> 0x20)
   t40 = (v6098 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
   t41 = (v6105 ^ v6083)
   t42 = (v6112 * v6072)
   t43 = (v6068 ^ v6119)
   t44 = (v6132 ^ v6130)
   t45 = (v6134 * v6130)
   t46 = (v6145 >> 0x3c)
   t47 = (v6154 >> 0x20)
   t48 = (v6156 >> (zext<64>(extract<7:0>(v6147)) & 0x3f))
   t49 = (v6170 ^ v6123)
   t50 = (v6163 ^ v6141)
   t51 = (v6179 * v6130)
   t52 = (v6186 ^ v6119)
   t53 = (v6197 ^ v6190)
   t54 = (v6199 | v6172)
   t55 = concat(extract<63:8>(v6232), ((v6237 == 1) ? 0x1 : 0x0))
   t56 = (v6243 ^ v6241)
   t57 = (v6245 * v6241)
   t58 = (v6256 >> 0x3c)
   t59 = (v6265 >> 0x20)
   t60 = (v6267 >> (zext<64>(extract<7:0>(v6258)) & 0x3f))
   t61 = (v6274 ^ v6252)
   t62 = (v6281 * v6241)
   t63 = concat(0x0, (0x1 & ((v6237 == 1) ? 0x1 : 0x0)))
   t64 = (v6288 ^ v6119)
   t65 = concat(0x0, ((v6316 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v6370)
   t67 = zext<?>(v6373)
   t68 = (v6009 ^ v6394)
   t69 = (v6396 * v6394)
   t70 = (v6407 >> 0x3c)
   t71 = (v6416 >> 0x20)
   t72 = (v6418 >> (zext<64>(extract<7:0>(v6409)) & 0x3f))
   t73 = (v6425 ^ v6403)
   t74 = (v6432 * v6394)
   t75 = (v6439 ^ v6119)
   t76 = (v6482 - v6228)
   t77 = (v6498 + v6490)
   t78 = (v6500 * v6381)
   t79 = (v6542 + v6584)
   t80 = (v6719 & 0xffffffffffffff00)
   t81 = (v6728 | v6721)
   t82 = (v6737 * v6730)
   t83 = (v6751 | v6721)
   t84 = (v6762 * v6760)
   t85 = (v6764 + v6739)
   t86 = (v6921 | v6721)
   t87 = (v6923 * v6760)
   t88 = (v6930 + v6898)
   t89 = (v6730 * v6760)
   t90 = (v7104 | v6721)
   t91 = (v7106 * v6760)
   t92 = (v7113 + v6898)
   t93 = (v7269 | v6721)
   t94 = (v7271 * v7278)
   t95 = (v6333 + v6898)
   t96 = (v6753 + v6898)
   t97 = (v7280 + v6898)
   t98 = (v6898 + v6320)
   t99 = (v7472 + v7498)
  t100 = (v7488 - v7498)
  t101 = (v7510 * v7518)
  t102 = (v7520 + v7502)
  t103 = -(v7561)
  t104 = (v7563 * v7552)
  t105 = (v7571 + v7561)
  t106 = (v7627 + v7629)
  t107 = (v7758 * v7518)
  t108 = (v7770 + v7766)
  t109 = (v7786 + v7778)
  t110 = (v7788 + v7631)
  t111 = extract<63:56>(v2048)
  t112 = extract<55:48>(v2048)
  t113 = extract<47:40>(v2048)
  t114 = extract<39:32>(v2048)
  t115 = extract<31:24>(v2048)
  t116 = extract<23:16>(v2048)
  t117 = extract<15:8>(v2048)
  t118 = extract<63:56>(v2050)
  t119 = extract<55:48>(v2050)
  t120 = extract<47:40>(v2050)
  t121 = extract<39:32>(v2050)
  t122 = extract<31:24>(v2050)
  t123 = extract<23:16>(v2050)
  t124 = extract<15:8>(v2050)
  t125 = extract<63:56>(v2054)
  t126 = extract<55:48>(v2054)
  t127 = extract<47:40>(v2054)
  t128 = extract<39:32>(v2054)
  t129 = extract<31:24>(v2054)
  t130 = extract<23:16>(v2054)
  t131 = extract<15:8>(v2054)
  t132 = extract<63:56>(v2058)
  t133 = extract<55:48>(v2058)
  t134 = extract<47:40>(v2058)
  t135 = extract<39:32>(v2058)
  t136 = extract<31:24>(v2058)
  t137 = extract<23:16>(v2058)
  t138 = extract<15:8>(v2058)
  t139 = extract<63:56>(v2056)
  t140 = extract<55:48>(v2056)
  t141 = extract<47:40>(v2056)
  t142 = extract<39:32>(v2056)
  t143 = extract<31:24>(v2056)
  t144 = extract<23:16>(v2056)
  t145 = extract<15:8>(v2056)
  t146 = extract<63:56>(v2051)
  t147 = extract<55:48>(v2051)
  t148 = extract<47:40>(v2051)
  t149 = extract<39:32>(v2051)
  t150 = extract<31:24>(v2051)
  t151 = extract<23:16>(v2051)
  t152 = extract<15:8>(v2051)
  t153 = extract<63:56>(v2053)
  t154 = extract<55:48>(v2053)
  t155 = extract<47:40>(v2053)
  t156 = extract<39:32>(v2053)
  t157 = extract<31:24>(v2053)
  t158 = extract<23:16>(v2053)
  t159 = extract<15:8>(v2053)
  t160 = extract<63:56>(v2055)
  t161 = extract<55:48>(v2055)
  t162 = extract<47:40>(v2055)
  t163 = extract<39:32>(v2055)
  t164 = extract<31:24>(v2055)
  t165 = extract<23:16>(v2055)
  t166 = extract<15:8>(v2055)
  t167 = extract<63:56>(v2057)
  t168 = extract<55:48>(v2057)
  t169 = extract<47:40>(v2057)
  t170 = extract<39:32>(v2057)
  t171 = extract<31:24>(v2057)
  t172 = extract<23:16>(v2057)
  t173 = extract<15:8>(v2057)
  t174 = extract<63:56>(v2403)
  t175 = extract<55:48>(v2403)
  t176 = extract<47:40>(v2403)
  t177 = extract<39:32>(v2403)
  t178 = extract<31:24>(v2403)
  t179 = extract<23:16>(v2403)
  t180 = extract<15:8>(v2403)
  t181 = extract<63:56>(v2059)
  t182 = extract<55:48>(v2059)
  t183 = extract<47:40>(v2059)
  t184 = extract<39:32>(v2059)
  t185 = extract<31:24>(v2059)
  t186 = extract<23:16>(v2059)
  t187 = extract<15:8>(v2059)
  t188 = extract<63:56>(v2049)
  t189 = extract<55:48>(v2049)
  t190 = extract<47:40>(v2049)
  t191 = extract<39:32>(v2049)
  t192 = extract<31:24>(v2049)
  t193 = extract<23:16>(v2049)
  t194 = extract<15:8>(v2049)
  t195 = extract<63:56>(v2796)
  t196 = extract<55:48>(v2796)
  t197 = extract<47:40>(v2796)
  t198 = extract<39:32>(v2796)
  t199 = extract<31:24>(v2796)
  t200 = extract<23:16>(v2796)
  t201 = extract<15:8>(v2796)
  t202 = extract<63:56>(v2974)
  t203 = extract<55:48>(v2974)
  t204 = extract<47:40>(v2974)
  t205 = extract<39:32>(v2974)
  t206 = extract<31:24>(v2974)
  t207 = extract<23:16>(v2974)
  t208 = extract<15:8>(v2974)
  t209 = extract<63:56>(v2911)
  t210 = extract<55:48>(v2911)
  t211 = extract<47:40>(v2911)
  t212 = extract<39:32>(v2911)
  t213 = extract<31:24>(v2911)
  t214 = extract<23:16>(v2911)
  t215 = extract<15:8>(v2911)
  t216 = extract<31:0>(v3073)
  t217 = (v3092 & 0x7fffff)
  t218 = extract<63:56>(v3073)
  t219 = extract<55:48>(v3073)
  t220 = extract<47:40>(v3073)
  t221 = extract<39:32>(v3073)
  t222 = extract<31:24>(v3073)
  t223 = extract<23:16>(v3073)
  t224 = extract<15:8>(v3073)
  t225 = extract<31:0>(v3212)
  t226 = -(v3183)
  t227 = (v3235 + extract<31:0>(v3259))
  t228 = (v3285 & 0x7fffff)
  t229 = (0x7fffff & v3285)
  t230 = extract<63:56>(v3335)
  t231 = extract<55:48>(v3335)
  t232 = extract<47:40>(v3335)
  t233 = extract<39:32>(v3335)
  t234 = extract<31:24>(v3335)
  t235 = extract<23:16>(v3335)
  t236 = extract<15:8>(v3335)
  t237 = extract<63:56>(v3353)
  t238 = extract<55:48>(v3353)
  t239 = extract<47:40>(v3353)
  t240 = extract<39:32>(v3353)
  t241 = extract<31:24>(v3353)
  t242 = extract<23:16>(v3353)
  t243 = extract<15:8>(v3353)
  t244 = -(v3296)
  t245 = (extract<31:0>(v3212) + extract<31:0>(v3259))
  t246 = (v3388 & 0x7fffff)
  t247 = (extract<31:0>(v3411) & extract<31:0>(v3259))
  t248 = (v3413 | extract<31:0>(v3386))
  t249 = extract<31:0>(v3353)
  t250 = (v3672 + v3421)
  t251 = extract<63:56>(v3722)
  t252 = extract<55:48>(v3722)
  t253 = extract<47:40>(v3722)
  t254 = extract<39:32>(v3722)
  t255 = extract<31:24>(v3722)
  t256 = extract<23:16>(v3722)
  t257 = extract<15:8>(v3722)
  t258 = (v6301 - v6308)
  t259 = extract<63:56>(v6320)
  t260 = extract<55:48>(v6320)
  t261 = extract<47:40>(v6320)
  t262 = extract<39:32>(v6320)
  t263 = extract<31:24>(v6320)
  t264 = extract<23:16>(v6320)
  t265 = extract<15:8>(v6320)
  t266 = extract<63:56>(v6348)
  t267 = extract<55:48>(v6348)
  t268 = extract<47:40>(v6348)
  t269 = extract<39:32>(v6348)
  t270 = extract<31:24>(v6348)
  t271 = extract<23:16>(v6348)
  t272 = extract<15:8>(v6348)
  t273 = (0x1 & ((v6237 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v6369)
  t275 = (extract<31:0>(v6367) & v6370)
  t276 = extract<63:56>(v6374)
  t277 = extract<55:48>(v6374)
  t278 = extract<47:40>(v6374)
  t279 = extract<39:32>(v6374)
  t280 = extract<31:24>(v6373)
  t281 = extract<23:16>(v6373)
  t282 = extract<15:8>(v6373)
  t283 = extract<63:56>(v6588)
  t284 = extract<55:48>(v6588)
  t285 = extract<47:40>(v6588)
  t286 = extract<39:32>(v6588)
  t287 = extract<31:24>(v6588)
  t288 = extract<23:16>(v6588)
  t289 = extract<15:8>(v6588)
  t290 = extract<63:56>(v7629)
  t291 = extract<55:48>(v7629)
  t292 = extract<47:40>(v7629)
  t293 = extract<39:32>(v7629)
  t294 = extract<31:24>(v7629)
  t295 = extract<23:16>(v7629)
  t296 = extract<15:8>(v7629)
  t297 = extract<63:56>(v7524)
  t298 = extract<55:48>(v7524)
  t299 = extract<47:40>(v7524)
  t300 = extract<39:32>(v7524)
  t301 = extract<31:24>(v7524)
  t302 = extract<23:16>(v7524)
  t303 = extract<15:8>(v7524)
  t304 = extract<63:56>(v7583)
  t305 = extract<55:48>(v7583)
  t306 = extract<47:40>(v7583)
  t307 = extract<39:32>(v7583)
  t308 = extract<31:24>(v7583)
  t309 = extract<23:16>(v7583)
  t310 = extract<15:8>(v7583)
  t311 = extract<7:0>(v7862)
  t312 = (0x2 * extract<7:0>(v7862))
  t313 = (0x3 * extract<7:0>(v7862))
  t314 = (0x4 * extract<7:0>(v7862))
  t315 = (0x5 * extract<7:0>(v7862))
  t316 = (0x6 * extract<7:0>(v7862))
  t317 = (0x7 * extract<7:0>(v7862))
  t318 = (0x8 * extract<7:0>(v7862))
  t319 = (0x9 * extract<7:0>(v7862))
  t320 = (0xa * extract<7:0>(v7862))
  t321 = (0xb * extract<7:0>(v7862))
  t322 = (0xc * extract<7:0>(v7862))
  t323 = (0xd * extract<7:0>(v7862))
  t324 = (0xe * extract<7:0>(v7862))
  t325 = (0xf * extract<7:0>(v7862))
  t326 = (0x10 * extract<7:0>(v7862))
  t327 = (0x11 * extract<7:0>(v7862))
  t328 = (0x12 * extract<7:0>(v7862))
  t329 = (0x13 * extract<7:0>(v7862))
  t330 = (0x14 * extract<7:0>(v7862))
  t331 = (0x15 * extract<7:0>(v7862))
  t332 = (0x16 * extract<7:0>(v7862))
  t333 = (0x17 * extract<7:0>(v7862))
  t334 = (0x18 * extract<7:0>(v7862))
  t335 = (0x19 * extract<7:0>(v7862))
  t336 = (0x1a * extract<7:0>(v7862))
  t337 = (0x1b * extract<7:0>(v7862))
  t338 = (0x1c * extract<7:0>(v7862))
  t339 = (0x1d * extract<7:0>(v7862))
  t340 = (0x1e * extract<7:0>(v7862))
  t341 = (0x1f * extract<7:0>(v7862))
  t342 = (0x20 * extract<7:0>(v7862))
  t343 = (0x21 * extract<7:0>(v7862))
  t344 = (0x22 * extract<7:0>(v7862))
  t345 = (0x23 * extract<7:0>(v7862))
  t346 = (0x24 * extract<7:0>(v7862))
  t347 = (0x25 * extract<7:0>(v7862))
  t348 = (0x26 * extract<7:0>(v7862))
  t349 = (0x27 * extract<7:0>(v7862))
  t350 = (0x28 * extract<7:0>(v7862))
  t351 = (0x29 * extract<7:0>(v7862))
  t352 = (0x2a * extract<7:0>(v7862))
  t353 = (0x2b * extract<7:0>(v7862))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d5d02: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bd2175: mov rbp, rsp
    rbp = v2770;

    // 0x142bd217f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142bd2187: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142bd218f: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x142bd2197: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142bd21c7: mov r8, rsi
    r8 = v2842;

    // 0x142bd21f5: mov rsi, rcx
    rsi = v2886;

    // 0x142bd2201: mov r11, r9
    r11 = v2796;

    // 0x142bd2204: and r11, rax
    r11 = t1;

    // 0x142bd220b: mov r10, r15
    r10 = v2794;

    // 0x142bd2218: mov rcx, r12
    rcx = v2673;

    // 0x142bd221f: mov r12, r9
    r12 = v2796;

    // 0x142bd2222: shr r12, 0x1e
    r12 = t2;

    // 0x142bd2226: and r12, rax
    r12 = t3;

    // 0x142bd2231: mov rdx, r11
    rdx = v2911;

    // 0x142bd2244: mov rax, r11
    rax = v3031;

    // 0x142bd224b: add rax, rdx
    rax = v3016;

    // 0x142bd2252: mov rbx, r12
    rbx = v3052;

    // 0x142bd2259: add rbx, rax
    rbx = v3044;

    // 0x142bd225c: mov r13, qword ptr [rcx + 0x150]
    r13 = v2403;

    // 0x142bd226a: lea r10d, [rbx + r13]
    r10 = t4;

    // 0x142bd226e: mov r14d, r10d
    r14 = t4;

    // 0x142bd2271: sub r10d, ecx
    r10 = t4;

    // 0x142bd2288: mov rax, r13
    rax = v3073;

    // 0x142bd228b: shr rax, 0x16
    rax = t5;

    // 0x142bd2291: mov rdx, rbx
    rdx = v3065;

    // 0x142bd229a: imul rsi, r8
    rsi = v2894;

    // 0x142bd22ab: and r14d, r9d
    r14 = t6;

    // 0x142bd22ae: and r10d, r9d
    r10 = t7;

    // 0x142bd22b1: mov rsi, r13
    rsi = v3073;

    // 0x142bd22b8: shr rsi, 0x17
    rsi = t8;

    // 0x142bd22c6: add edx, esi
    rdx = t9;

    // 0x142bd22cd: seta al
    rax = t10;

    // 0x142bd22db: add edx, eax
    rdx = t11;

    // 0x142bd22dd: mov r14d, edx
    r14 = t11;

    // 0x142bd22e0: and r14d, r9d
    r14 = t12;

    // 0x142bd22e3: sub edx, ebx
    rdx = t11;

    // 0x142bd22e5: sub edx, ecx
    rdx = t11;

    // 0x142bd22e7: and r9d, edx
    r9 = t13;

    // 0x142bd22ea: shl rdx, 0x17
    rdx = t14;

    // 0x142bd22ee: or r10, rdx
    r10 = t15;

    // 0x142bd22f5: shr r13, 0x2e
    r13 = t16;

    // 0x142bd2302: seta cl
    rcx = t17;

    // 0x142bd2305: add esi, eax
    rsi = t18;

    // 0x142bd2310: sete r8b
    r8 = t19;

    // 0x142bd2314: and r8d, eax
    r8 = t20;

    // 0x142bd2317: or r8d, ecx
    r8 = t21;

    // 0x142bd231a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2974;

    // 0x142bd2322: mov r10, qword ptr [rbp - 0x10]
    r10 = v2796;

    // 0x142bd2326: shr r10, 0x3c
    r10 = t22;

    // 0x142bd232f: mov r13, qword ptr [rbp - 0x80]
    r13 = v2794;

    // 0x142bd2333: mov rax, r13
    rax = v3448;

    // 0x142bd233e: mov r15, rdi
    r15 = v3125;

    // 0x142bd234f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3107;

    // 0x142bd2376: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3073;

    // 0x142bd237a: shr rcx, 0x2d
    rcx = t23;

    // 0x142bd23a4: add r15d, dword ptr [rbp - 0x38]
    r15 = t24;

    // 0x142bd23a8: add r15d, eax
    r15 = t24;

    // 0x142bd23ab: add r15d, r8d
    r15 = t25;

    // 0x142bd23ae: sub r15d, esi
    r15 = t25;

    // 0x142bd23b1: shl r15, 0x2e
    r15 = t26;

    // 0x142bd23bf: and rax, qword ptr [rbp - 0x50]
    rax = t27;

    // 0x142bd23c3: or rax, r15
    rax = t28;

    // 0x142bd23d7: mov rdx, r15
    rdx = v3740;

    // 0x142bd23da: xor rdx, rax
    rdx = v3742;

    // 0x142bd23e1: mov rcx, rdx
    rcx = v3753;

    // 0x142bd23e8: mov rdi, rdx
    rdi = v3753;

    // 0x142bd23ff: mov r8, r15
    r8 = v3740;

    // 0x142bd2402: xor r8, rsi
    r8 = v3789;

    // 0x142bd2409: mov rcx, r8
    rcx = v3800;

    // 0x142bd2410: mov rdx, r8
    rdx = v3800;

    // 0x142bd2432: mov r8, r15
    r8 = v3740;

    // 0x142bd2435: xor r8, rax
    r8 = v3851;

    // 0x142bd243c: mov rcx, r8
    rcx = v3862;

    // 0x142bd2443: mov r9, r8
    r9 = v3862;

    // 0x142bd247b: mov r8, r15
    r8 = v3740;

    // 0x142bd247e: xor r8, rdx
    r8 = v3928;

    // 0x142bd2485: mov rcx, r8
    rcx = v3939;

    // 0x142bd248c: mov r9, r8
    r9 = v3939;

    // 0x142bd24af: mov rcx, rdx
    rcx = v3988;

    // 0x142bd24c2: mov r9, r15
    r9 = v3740;

    // 0x142bd24c5: xor r9, r8
    r9 = v4013;

    // 0x142bd24cc: mov rcx, r9
    rcx = v4024;

    // 0x142bd24d3: mov r10, r9
    r10 = v4024;

    // 0x142bd24da: shr r10, cl
    r10 = v4039;

    // 0x142bd24fe: mov r12, rcx
    r12 = v4084;

    // 0x142bd250f: mov r11, r15
    r11 = v3740;

    // 0x142bd2512: xor r11, r10
    r11 = v4104;

    // 0x142bd2519: mov rcx, r11
    rcx = v4115;

    // 0x142bd2520: mov r8, r11
    r8 = v4115;

    // 0x142bd2534: mov r14, r15
    r14 = v3740;

    // 0x142bd2537: xor r14, rbx
    r14 = v4144;

    // 0x142bd253e: mov rcx, r14
    rcx = v4155;

    // 0x142bd2545: mov r9, r14
    r9 = v4155;

    // 0x142bd2577: mov r11, r15
    r11 = v3740;

    // 0x142bd257a: xor r11, r8
    r11 = v4222;

    // 0x142bd2581: mov rcx, r11
    rcx = v4233;

    // 0x142bd2588: mov rbx, r11
    rbx = v4233;

    // 0x142bd25bf: mov r10, r15
    r10 = v3740;

    // 0x142bd25c2: xor r10, r8
    r10 = v4309;

    // 0x142bd25c9: mov rcx, r10
    rcx = v4320;

    // 0x142bd25d0: mov r11, r10
    r11 = v4320;

    // 0x142bd25fb: mov rbx, rcx
    rbx = v4381;

    // 0x142bd260c: mov r10, r15
    r10 = v3740;

    // 0x142bd260f: xor r10, r8
    r10 = v4401;

    // 0x142bd2616: mov rcx, r10
    rcx = v4412;

    // 0x142bd261d: mov r11, r10
    r11 = v4412;

    // 0x142bd2631: sub r11, rsi
    r11 = v4452;

    // 0x142bd2645: add r12, rsi
    r12 = v4289;

    // 0x142bd265b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x142bd265f: mov rcx, qword ptr [rcx]
    rcx = v2710;

    // 0x142bd2662: add rcx, r12
    rcx = v4511;

    // 0x142bd2665: mov r10, rcx
    r10 = v4513;

    // 0x142bd266b: mov r11, r13
    r11 = v3448;

    // 0x142bd26a1: mov rbx, rcx
    rbx = v4635;

    // 0x142bd26ae: mov rsi, r15
    rsi = v3740;

    // 0x142bd26b1: xor rsi, rdx
    rsi = v4644;

    // 0x142bd26b8: mov rcx, rsi
    rcx = v4655;

    // 0x142bd26bf: mov rax, rsi
    rax = v4655;

    // 0x142bd26d3: mov r8, r15
    r8 = v3740;

    // 0x142bd26d6: xor r8, rdi
    r8 = v4684;

    // 0x142bd26dd: mov rcx, r8
    rcx = v4695;

    // 0x142bd26e4: mov r9, r8
    r9 = v4695;

    // 0x142bd26fc: mov rcx, r12
    rcx = v4481;

    // 0x142bd2706: mov r13, rcx
    r13 = v4756;

    // 0x142bd2728: mov rdi, r15
    rdi = v3740;

    // 0x142bd272b: xor rdi, rsi
    rdi = v4788;

    // 0x142bd2732: mov rcx, rdi
    rcx = v4799;

    // 0x142bd2739: mov r8, rdi
    r8 = v4799;

    // 0x142bd276a: mov r8, r15
    r8 = v3740;

    // 0x142bd276d: xor r8, rdi
    r8 = v4865;

    // 0x142bd2774: mov rcx, r8
    rcx = v4876;

    // 0x142bd277b: mov r9, r8
    r9 = v4876;

    // 0x142bd27ad: mov r9, r15
    r9 = v3740;

    // 0x142bd27b0: xor r9, r8
    r9 = v4942;

    // 0x142bd27b7: mov rcx, r9
    rcx = v4953;

    // 0x142bd27be: mov rdi, r9
    rdi = v4953;

    // 0x142bd27d7: sub rdi, r12
    rdi = v5007;

    // 0x142bd27da: sub rdi, r13
    rdi = v5014;

    // 0x142bd27e7: mov r8, r11
    r8 = v4525;

    // 0x142bd27ea: mov rsi, r11
    rsi = v4525;

    // 0x142bd27ed: xor rsi, rdx
    rsi = v5030;

    // 0x142bd27f4: mov rcx, rsi
    rcx = v5043;

    // 0x142bd27fb: mov rax, rsi
    rax = v5043;

    // 0x142bd2823: mov rdi, r8
    rdi = v5032;

    // 0x142bd2826: xor rdi, rsi
    rdi = v5093;

    // 0x142bd282d: mov rcx, rdi
    rcx = v5104;

    // 0x142bd2834: mov rdx, rdi
    rdx = v5104;

    // 0x142bd285f: mov rsi, r8
    rsi = v5032;

    // 0x142bd2862: mov r9, r8
    r9 = v5032;

    // 0x142bd2865: xor rsi, rax
    rsi = v5160;

    // 0x142bd286c: mov rcx, rsi
    rcx = v5173;

    // 0x142bd2873: mov r8, rsi
    r8 = v5173;

    // 0x142bd287a: shr r8, cl
    r8 = v5188;

    // 0x142bd289f: mov rbx, r11
    rbx = v5074;

    // 0x142bd28aa: add r10, rax
    r10 = v4521;

    // 0x142bd28c8: mov r8, r9
    r8 = v5164;

    // 0x142bd28cb: mov r10, r9
    r10 = v5164;

    // 0x142bd28ce: xor r8, rdi
    r8 = v5312;

    // 0x142bd28d5: mov rcx, r8
    rcx = v5325;

    // 0x142bd28dc: mov r9, r8
    r9 = v5325;

    // 0x142bd2907: mov r9, rdi
    r9 = v5399;

    // 0x142bd2914: mov r8, r10
    r8 = v5316;

    // 0x142bd2917: xor r8, rdi
    r8 = v5403;

    // 0x142bd291e: mov rcx, r8
    rcx = v5414;

    // 0x142bd2925: mov r10, r8
    r10 = v5414;

    // 0x142bd2947: mov r8, r15
    r8 = v3740;

    // 0x142bd294a: xor r8, rsi
    r8 = v5472;

    // 0x142bd2951: mov rcx, r8
    rcx = v5483;

    // 0x142bd2958: mov rdi, r8
    rdi = v5483;

    // 0x142bd2976: mov rsi, r15
    rsi = v3740;

    // 0x142bd2979: xor rsi, rdx
    rsi = v5530;

    // 0x142bd2980: mov rcx, rsi
    rcx = v5541;

    // 0x142bd2987: mov r8, rsi
    r8 = v5541;

    // 0x142bd298e: shr r8, cl
    r8 = v5556;

    // 0x142bd2998: mov rcx, r10
    rcx = v5512;

    // 0x142bd299b: sub rcx, r12
    rcx = v5581;

    // 0x142bd299e: sub rcx, r13
    rcx = v5583;

    // 0x142bd29a1: mov r11, r13
    r11 = v4760;

    // 0x142bd29ab: sub rcx, rbx
    rcx = v5591;

    // 0x142bd29e9: mov r9, r15
    r9 = v3740;

    // 0x142bd29ec: xor r9, r8
    r9 = v5682;

    // 0x142bd29f3: mov rcx, r9
    rcx = v5693;

    // 0x142bd29fa: mov r14, r9
    r14 = v5693;

    // 0x142bd2a2c: mov r14, r15
    r14 = v3740;

    // 0x142bd2a2f: xor r14, r9
    r14 = v5759;

    // 0x142bd2a36: mov rcx, r14
    rcx = v5770;

    // 0x142bd2a3d: mov r13, r14
    r13 = v5770;

    // 0x142bd2a74: mov r8, r15
    r8 = v3740;

    // 0x142bd2a77: xor r8, rdx
    r8 = v5850;

    // 0x142bd2a7e: mov rcx, r8
    rcx = v5861;

    // 0x142bd2a85: mov r9, r8
    r9 = v5861;

    // 0x142bd2a99: sub r9, r12
    r9 = v5901;

    // 0x142bd2a9c: sub r9, r11
    r9 = v5908;

    // 0x142bd2a9f: sub r9, rbx
    r9 = v5916;

    // 0x142bd2ac0: sub rbx, r10
    rbx = v5934;

    // 0x142bd2ac7: add rax, r12
    rax = v4481;

    // 0x142bd2aca: add rax, r10
    rax = v5652;

    // 0x142bd2acd: add rax, rbx
    rax = v5979;

    // 0x142bd2ad0: mov r11, qword ptr [rbp - 0x70]
    r11 = v2673;

    // 0x142bd2ad4: mov rsi, qword ptr [r11 + 0x88]
    rsi = v2058;

    // 0x142bd2ae5: mov r13, rsi
    r13 = v6009;

    // 0x142bd2ae8: xor r13, r8
    r13 = t29;

    // 0x142bd2aeb: imul r13, r8
    r13 = t30;

    // 0x142bd2aef: mov rcx, r13
    rcx = v6022;

    // 0x142bd2af2: shr rcx, 0x3c
    rcx = t31;

    // 0x142bd2af6: mov rdi, r13
    rdi = v6022;

    // 0x142bd2af9: shr rdi, 0x20
    rdi = t32;

    // 0x142bd2afd: shr rdi, cl
    rdi = t33;

    // 0x142bd2b0a: sub r9, rax
    r9 = v6051;

    // 0x142bd2b0d: xor rdi, r13
    rdi = t34;

    // 0x142bd2b10: imul rdi, r8
    rdi = t35;

    // 0x142bd2b1e: mov r13, rsi
    r13 = v6009;

    // 0x142bd2b21: xor r13, r8
    r13 = t36;

    // 0x142bd2b24: imul r13, r8
    r13 = t37;

    // 0x142bd2b28: mov rcx, r13
    rcx = v6083;

    // 0x142bd2b2b: shr rcx, 0x3c
    rcx = t38;

    // 0x142bd2b2f: mov rax, r13
    rax = v6083;

    // 0x142bd2b32: shr rax, 0x20
    rax = t39;

    // 0x142bd2b36: shr rax, cl
    rax = t40;

    // 0x142bd2b39: xor rax, r13
    rax = t41;

    // 0x142bd2b3c: imul rax, r8
    rax = t42;

    // 0x142bd2b40: xor rdi, rax
    rdi = t43;

    // 0x142bd2b4d: mov rdx, rsi
    rdx = v6009;

    // 0x142bd2b50: xor rdx, r8
    rdx = t44;

    // 0x142bd2b53: imul rdx, r8
    rdx = t45;

    // 0x142bd2b57: mov rcx, rdx
    rcx = v6141;

    // 0x142bd2b5a: shr rcx, 0x3c
    rcx = t46;

    // 0x142bd2b5e: mov r13, rdx
    r13 = v6141;

    // 0x142bd2b61: shr r13, 0x20
    r13 = t47;

    // 0x142bd2b65: shr r13, cl
    r13 = t48;

    // 0x142bd2b72: xor rcx, rdi
    rcx = t49;

    // 0x142bd2b75: xor r13, rdx
    r13 = t50;

    // 0x142bd2b78: imul r13, r8
    r13 = t51;

    // 0x142bd2b7c: xor r13, rax
    r13 = t52;

    // 0x142bd2b89: xor rdx, r13
    rdx = t53;

    // 0x142bd2b8c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2798;

    // 0x142bd2b90: mov r14, qword ptr [rbp - 0x60]
    r14 = v2842;

    // 0x142bd2b9e: imul r9, rdi
    r9 = v6053;

    // 0x142bd2ba2: or rdx, rcx
    rdx = t54;

    // 0x142bd2ba5: sete dl
    rdx = t55;

    // 0x142bd2bb2: mov r8, rsi
    r8 = v6009;

    // 0x142bd2bb5: xor r8, rdi
    r8 = t56;

    // 0x142bd2bb8: imul r8, rdi
    r8 = t57;

    // 0x142bd2bbc: mov rcx, r8
    rcx = v6252;

    // 0x142bd2bbf: shr rcx, 0x3c
    rcx = t58;

    // 0x142bd2bc3: mov r13, r8
    r13 = v6252;

    // 0x142bd2bc6: shr r13, 0x20
    r13 = t59;

    // 0x142bd2bca: shr r13, cl
    r13 = t60;

    // 0x142bd2bcd: xor r13, r8
    r13 = t61;

    // 0x142bd2bd0: imul r13, rdi
    r13 = t62;

    // 0x142bd2bd4: and r14b, dl
    r14 = t63;

    // 0x142bd2bd7: mov rdx, r14
    rdx = v6292;

    // 0x142bd2bda: xor r13, rax
    r13 = t64;

    // 0x142bd2bea: mov rcx, r11
    rcx = v6007;

    // 0x142bd2bed: mov r11, qword ptr [r11 + 8]
    r11 = v2048;

    // 0x142bd2bf8: mov r14, qword ptr [rcx + 0x100]
    r14 = v2055;

    // 0x142bd2bff: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x142bd2c0a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3722;

    // 0x142bd2c15: mov r8, qword ptr [rbp - 0x68]
    r8 = v3159;

    // 0x142bd2c22: sete dil
    rdi = t65;

    // 0x142bd2c26: movzx ecx, dl
    rcx = t66;

    // 0x142bd2c29: and edi, ecx
    rdi = t67;

    // 0x142bd2c2b: mov r13, rdi
    r13 = v6374;

    // 0x142bd2c3f: xor rsi, rdx
    rsi = t68;

    // 0x142bd2c42: imul rsi, rdx
    rsi = t69;

    // 0x142bd2c46: mov rcx, rsi
    rcx = v6403;

    // 0x142bd2c49: shr rcx, 0x3c
    rcx = t70;

    // 0x142bd2c4d: mov rdi, rsi
    rdi = v6403;

    // 0x142bd2c50: shr rdi, 0x20
    rdi = t71;

    // 0x142bd2c54: shr rdi, cl
    rdi = t72;

    // 0x142bd2c57: xor rdi, rsi
    rdi = t73;

    // 0x142bd2c5a: imul rdi, rdx
    rdi = t74;

    // 0x142bd2c5e: xor rdi, rax
    rdi = t75;

    // 0x142bd2c61: sub rdi, r12
    rdi = v6443;

    // 0x142bd2c64: sub rdi, qword ptr [rbp - 0xa0]
    rdi = v6450;

    // 0x142bd2c6b: sub rdi, qword ptr [rbp - 0x98]
    rdi = v6458;

    // 0x142bd2c72: sub rdi, r10
    rdi = v6466;

    // 0x142bd2c75: sub rdi, rbx
    rdi = v6474;

    // 0x142bd2c78: sub rdi, r9
    rdi = t76;

    // 0x142bd2c85: add rdx, rdi
    rdx = t77;

    // 0x142bd2c88: add r10, qword ptr [rbp - 0x18]
    r10 = v5266;

    // 0x142bd2c8c: add r10, rbx
    r10 = v6508;

    // 0x142bd2c9f: mov r8, rax
    r8 = v6534;

    // 0x142bd2cac: mov rsi, r15
    rsi = v3740;

    // 0x142bd2caf: xor rsi, rax
    rsi = v6544;

    // 0x142bd2cb6: mov rcx, rsi
    rcx = v6555;

    // 0x142bd2cbd: mov rdi, rsi
    rdi = v6555;

    // 0x142bd2cc7: imul rdx, r13
    rdx = t78;

    // 0x142bd2ccb: add r8, rdx
    r8 = t79;

    // 0x142bd2ce1: mov rsi, r15
    rsi = v3740;

    // 0x142bd2ce4: xor rsi, rdx
    rsi = v6618;

    // 0x142bd2ceb: mov rcx, rsi
    rcx = v6629;

    // 0x142bd2cf2: mov rdi, rsi
    rdi = v6629;

    // 0x142bd2d01: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2798;

    // 0x142bd2d17: mov r13, r11
    r13 = v6320;

    // 0x142bd2d1a: and r13, 0xffffffffffffff00
    r13 = t80;

    // 0x142bd2d24: or rbx, r13
    rbx = t81;

    // 0x142bd2d31: imul r8, rbx
    r8 = t82;

    // 0x142bd2d3c: or r9, r13
    r9 = t83;

    // 0x142bd2d49: mov r11, r9
    r11 = v6753;

    // 0x142bd2d4c: imul r11, rdi
    r11 = t84;

    // 0x142bd2d50: add r11, r8
    r11 = t85;

    // 0x142bd2d69: mov rdx, r15
    rdx = v3740;

    // 0x142bd2d6c: xor rdx, rsi
    rdx = v6780;

    // 0x142bd2d73: mov rcx, rdx
    rcx = v6802;

    // 0x142bd2d7a: mov r12, rdx
    r12 = v6802;

    // 0x142bd2d8e: xor r15, r10
    r15 = v6831;

    // 0x142bd2d95: mov rcx, r15
    rcx = v6840;

    // 0x142bd2d9c: mov rax, r15
    rax = v6840;

    // 0x142bd2db6: sub r8, r11
    r8 = v6739;

    // 0x142bd2dc5: or r12, r13
    r12 = t86;

    // 0x142bd2dc8: imul r12, rdi
    r12 = t87;

    // 0x142bd2dcc: add r12, r8
    r12 = t88;

    // 0x142bd2dd4: imul rbx, rdi
    rbx = t89;

    // 0x142bd2dd8: add r11, r12
    r11 = v6942;

    // 0x142bd2ddb: add rbx, r11
    rbx = v6946;

    // 0x142bd2de8: mov r15, qword ptr [rbp - 0x88]
    r15 = v3740;

    // 0x142bd2def: mov rdx, r15
    rdx = v6968;

    // 0x142bd2df2: xor rdx, rax
    rdx = v6966;

    // 0x142bd2df9: mov rcx, rdx
    rcx = v6979;

    // 0x142bd2e00: mov rsi, rdx
    rsi = v6979;

    // 0x142bd2e21: mov rsi, r15
    rsi = v6968;

    // 0x142bd2e24: xor rsi, rdx
    rsi = v7031;

    // 0x142bd2e2b: mov rcx, rsi
    rcx = v7042;

    // 0x142bd2e32: mov r10, rsi
    r10 = v7042;

    // 0x142bd2e4d: or rdx, r13
    rdx = t90;

    // 0x142bd2e50: imul rdx, rdi
    rdx = t91;

    // 0x142bd2e54: add rdx, r8
    rdx = t92;

    // 0x142bd2e57: sub rdx, r12
    rdx = v7117;

    // 0x142bd2e5a: sub rdx, r11
    rdx = v7125;

    // 0x142bd2e6c: mov r10, r15
    r10 = v6968;

    // 0x142bd2e6f: xor r10, rdi
    r10 = v7145;

    // 0x142bd2e76: mov rcx, r10
    rcx = v7156;

    // 0x142bd2e7d: mov rsi, r10
    rsi = v7156;

    // 0x142bd2e94: mov rax, r15
    rax = v6968;

    // 0x142bd2e97: xor rax, rsi
    rax = v7192;

    // 0x142bd2e9e: mov rcx, rax
    rcx = v7203;

    // 0x142bd2ea5: mov r15, rax
    r15 = v7203;

    // 0x142bd2ec7: or rcx, r13
    rcx = t93;

    // 0x142bd2ed4: imul rcx, rax
    rcx = t94;

    // 0x142bd2ed8: add r14, r8
    r14 = t95;

    // 0x142bd2edb: add r9, r8
    r9 = t96;

    // 0x142bd2ede: add rcx, r8
    rcx = t97;

    // 0x142bd2ee1: add r8, qword ptr [rbp - 0x90]
    r8 = t98;

    // 0x142bd2ee8: sub r9, r12
    r9 = v7292;

    // 0x142bd2eeb: sub rcx, r12
    rcx = v7300;

    // 0x142bd2eee: sub r14, r12
    r14 = v7284;

    // 0x142bd2ef1: sub r8, r12
    r8 = v7308;

    // 0x142bd2ef4: add rbx, r11
    rbx = v6958;

    // 0x142bd2ef7: sub r9, r11
    r9 = v7316;

    // 0x142bd2efa: sub rcx, r11
    rcx = v7324;

    // 0x142bd2efd: sub r14, r11
    r14 = v7332;

    // 0x142bd2f00: sub r8, r11
    r8 = v7340;

    // 0x142bd2f03: add rbx, rdx
    rbx = v7348;

    // 0x142bd2f06: sub r9, rdx
    r9 = v7356;

    // 0x142bd2f09: sub rcx, rdx
    rcx = v7364;

    // 0x142bd2f0c: sub r14, rdx
    r14 = v7372;

    // 0x142bd2f0f: sub r8, rdx
    r8 = v7380;

    // 0x142bd2f12: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5443;

    // 0x142bd2f1a: add rbx, r9
    rbx = v7388;

    // 0x142bd2f1d: sub rcx, r9
    rcx = v7404;

    // 0x142bd2f20: sub r14, r9
    r14 = v7412;

    // 0x142bd2f23: sub r8, r9
    r8 = v7420;

    // 0x142bd2f26: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5953;

    // 0x142bd2f31: add rbx, rcx
    rbx = v7434;

    // 0x142bd2f34: sub r14, rcx
    r14 = v7450;

    // 0x142bd2f37: sub r8, rcx
    r8 = v7458;

    // 0x142bd2f3a: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6210;

    // 0x142bd2f41: imul r14, r9
    r14 = v7480;

    // 0x142bd2f45: add rbx, r14
    rbx = t99;

    // 0x142bd2f48: sub r8, r14
    r8 = t100;

    // 0x142bd2f4b: mov r11, qword ptr [rbp - 0xa8]
    r11 = v6374;

    // 0x142bd2f52: imul r8, r11
    r8 = t101;

    // 0x142bd2f56: add r8, rbx
    r8 = t102;

    // 0x142bd2f59: mov rax, qword ptr [rbp - 0x78]
    rax = v2798;

    // 0x142bd2f68: or rax, r11
    rax = v7518;

    // 0x142bd2f6b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2794;

    // 0x142bd2f6f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3722;

    // 0x142bd2f73: sub rcx, rdx
    rcx = t103;

    // 0x142bd2f76: imul rcx, rax
    rcx = t104;

    // 0x142bd2f7a: add rcx, rdx
    rcx = t105;

    // 0x142bd2f7d: mov rdx, rcx
    rdx = v7575;

    // 0x142bd2f92: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5934;

    // 0x142bd2f99: sub rsi, rax
    rsi = v7599;

    // 0x142bd2f9c: add rax, qword ptr [rbp - 0x18]
    rax = v5266;

    // 0x142bd2fad: mov r10, qword ptr [rbp - 0x60]
    r10 = v6335;

    // 0x142bd2fb1: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6588;

    // 0x142bd2fb5: add r10, rbx
    r10 = t106;

    // 0x142bd2fbc: add rcx, rsi
    rcx = v7619;

    // 0x142bd2fc1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5381;

    // 0x142bd2fc9: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x142bd2fe9: or rax, rdi
    rax = v7713;

    // 0x142bd2ff6: imul rcx, rax
    rcx = v7722;

    // 0x142bd3004: imul rdx, rax
    rdx = v7728;

    // 0x142bd3015: imul rax, r9
    rax = v7736;

    // 0x142bd3029: imul rsi, r11
    rsi = t107;

    // 0x142bd3030: add rax, rsi
    rax = t108;

    // 0x142bd303d: add rcx, rax
    rcx = t109;

    // 0x142bd3040: add rcx, r10
    rcx = t110;

    // 0x142bd304a: pop rbp
    rbp = v2057;

    // 0x1403dd0c5: mov rsp, r12
    rsp = v7667;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7524;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7583;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dd0d5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t111;
    *(uint8_t*)0x7fff001fee4e = t112;
    *(uint8_t*)0x7fff001fee4d = t113;
    *(uint8_t*)0x7fff001fee4c = t114;
    *(uint8_t*)0x7fff001fee4b = t115;
    *(uint8_t*)0x7fff001fee4a = t116;
    *(uint8_t*)0x7fff001fee49 = t117;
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
    *(uint8_t*)0x7fff001fee77 = t118;
    *(uint8_t*)0x7fff001fee76 = t119;
    *(uint8_t*)0x7fff001fee75 = t120;
    *(uint8_t*)0x7fff001fee74 = t121;
    *(uint8_t*)0x7fff001fee73 = t122;
    *(uint8_t*)0x7fff001fee72 = t123;
    *(uint8_t*)0x7fff001fee71 = t124;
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
    *(uint8_t*)0x7fff001fee97 = t125;
    *(uint8_t*)0x7fff001fee96 = t126;
    *(uint8_t*)0x7fff001fee95 = t127;
    *(uint8_t*)0x7fff001fee94 = t128;
    *(uint8_t*)0x7fff001fee93 = t129;
    *(uint8_t*)0x7fff001fee92 = t130;
    *(uint8_t*)0x7fff001fee91 = t131;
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
    *(uint8_t*)0x7fff001feecf = t132;
    *(uint8_t*)0x7fff001feece = t133;
    *(uint8_t*)0x7fff001feecd = t134;
    *(uint8_t*)0x7fff001feecc = t135;
    *(uint8_t*)0x7fff001feecb = t136;
    *(uint8_t*)0x7fff001feeca = t137;
    *(uint8_t*)0x7fff001feec9 = t138;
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
    *(uint8_t*)0x7fff001fee27 = t139;
    *(uint8_t*)0x7fff001fee26 = t140;
    *(uint8_t*)0x7fff001fee25 = t141;
    *(uint8_t*)0x7fff001fee24 = t142;
    *(uint8_t*)0x7fff001fee23 = t143;
    *(uint8_t*)0x7fff001fee22 = t144;
    *(uint8_t*)0x7fff001fee21 = t145;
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
    *(uint8_t*)0x7fff001fef2f = t146;
    *(uint8_t*)0x7fff001fef2e = t147;
    *(uint8_t*)0x7fff001fef2d = t148;
    *(uint8_t*)0x7fff001fef2c = t149;
    *(uint8_t*)0x7fff001fef2b = t150;
    *(uint8_t*)0x7fff001fef2a = t151;
    *(uint8_t*)0x7fff001fef29 = t152;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t153;
    *(uint8_t*)0x7fff001fef3e = t154;
    *(uint8_t*)0x7fff001fef3d = t155;
    *(uint8_t*)0x7fff001fef3c = t156;
    *(uint8_t*)0x7fff001fef3b = t157;
    *(uint8_t*)0x7fff001fef3a = t158;
    *(uint8_t*)0x7fff001fef39 = t159;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t160;
    *(uint8_t*)0x7fff001fef46 = t161;
    *(uint8_t*)0x7fff001fef45 = t162;
    *(uint8_t*)0x7fff001fef44 = t163;
    *(uint8_t*)0x7fff001fef43 = t164;
    *(uint8_t*)0x7fff001fef42 = t165;
    *(uint8_t*)0x7fff001fef41 = t166;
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
    *(uint8_t*)0x7fff001fef67 = t167;
    *(uint8_t*)0x7fff001fef66 = t168;
    *(uint8_t*)0x7fff001fef65 = t169;
    *(uint8_t*)0x7fff001fef64 = t170;
    *(uint8_t*)0x7fff001fef63 = t171;
    *(uint8_t*)0x7fff001fef62 = t172;
    *(uint8_t*)0x7fff001fef61 = t173;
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
    *(uint8_t*)0x7fff001fef97 = t174;
    *(uint8_t*)0x7fff001fef96 = t175;
    *(uint8_t*)0x7fff001fef95 = t176;
    *(uint8_t*)0x7fff001fef94 = t177;
    *(uint8_t*)0x7fff001fef93 = t178;
    *(uint8_t*)0x7fff001fef92 = t179;
    *(uint8_t*)0x7fff001fef91 = t180;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t181;
    *(uint8_t*)0x7fff001fef9e = t182;
    *(uint8_t*)0x7fff001fef9d = t183;
    *(uint8_t*)0x7fff001fef9c = t184;
    *(uint8_t*)0x7fff001fef9b = t185;
    *(uint8_t*)0x7fff001fef9a = t186;
    *(uint8_t*)0x7fff001fef99 = t187;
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
    *(uint8_t*)0x7fff001fefb7 = t188;
    *(uint8_t*)0x7fff001fefb6 = t189;
    *(uint8_t*)0x7fff001fefb5 = t190;
    *(uint8_t*)0x7fff001fefb4 = t191;
    *(uint8_t*)0x7fff001fefb3 = t192;
    *(uint8_t*)0x7fff001fefb2 = t193;
    *(uint8_t*)0x7fff001fefb1 = t194;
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

    // 0x1403b7b24: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d5d13: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d5d24: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bd2174: push rbp
    *(uint8_t*)0x7fff001fee37 = t167;
    *(uint8_t*)0x7fff001fee36 = t168;
    *(uint8_t*)0x7fff001fee35 = t169;
    *(uint8_t*)0x7fff001fee34 = t170;
    *(uint8_t*)0x7fff001fee33 = t171;
    *(uint8_t*)0x7fff001fee32 = t172;
    *(uint8_t*)0x7fff001fee31 = t173;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bd219f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xeb;
    *(uint8_t*)0x7fff001fedbe = 0x19;
    *(uint8_t*)0x7fff001fedbd = 0x46;
    *(uint8_t*)0x7fff001fedbc = 0x29;
    *(uint8_t*)0x7fff001fedbb = 0xb4;
    *(uint8_t*)0x7fff001fedba = 0xaa;
    *(uint8_t*)0x7fff001fedb9 = 0x3e;
    *(uint64_t*)0x7fff001fedb8 = v2798;

    // 0x142bd21ad: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x17f416238c0e8729;

    // 0x142bd21b0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142bd21c0: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x17f416238c0e872a;

    // 0x142bd21ca: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2842;

    // 0x142bd21fd: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t195;
    *(uint8_t*)0x7fff001fee26 = t196;
    *(uint8_t*)0x7fff001fee25 = t197;
    *(uint8_t*)0x7fff001fee24 = t198;
    *(uint8_t*)0x7fff001fee23 = t199;
    *(uint8_t*)0x7fff001fee22 = t200;
    *(uint8_t*)0x7fff001fee21 = t201;
    *(uint64_t*)0x7fff001fee20 = v2796;

    // 0x142bd2207: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x142bd221b: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x142bd2229: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t202;
    *(uint8_t*)0x7fff001fedee = t203;
    *(uint8_t*)0x7fff001feded = t204;
    *(uint8_t*)0x7fff001fedec = t205;
    *(uint8_t*)0x7fff001fedeb = t206;
    *(uint8_t*)0x7fff001fedea = t207;
    *(uint8_t*)0x7fff001fede9 = t208;
    *(uint64_t*)0x7fff001fede8 = v2974;

    // 0x142bd222d: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t209;
    *(uint8_t*)0x7fff001fee1e = t210;
    *(uint8_t*)0x7fff001fee1d = t211;
    *(uint8_t*)0x7fff001fee1c = t212;
    *(uint8_t*)0x7fff001fee1b = t213;
    *(uint8_t*)0x7fff001fee1a = t214;
    *(uint8_t*)0x7fff001fee19 = t215;
    *(uint64_t*)0x7fff001fee18 = v2911;

    // 0x142bd2234: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v2931;

    // 0x142bd223c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3016;

    // 0x142bd226a: lea r10d, [rbx + r13]
    *(bytes<0>*)<sym> = t216;

    // 0x142bd2281: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3107;

    // 0x142bd229e: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3159;

    // 0x142bd22ab: and r14d, r9d
    *(bytes<0>*)<sym> = t217;

    // 0x142bd22ae: and r10d, r9d
    *(bytes<0>*)<sym> = t217;

    // 0x142bd22b4: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t218;
    *(uint8_t*)0x7fff001fee0e = t219;
    *(uint8_t*)0x7fff001fee0d = t220;
    *(uint8_t*)0x7fff001fee0c = t221;
    *(uint8_t*)0x7fff001fee0b = t222;
    *(uint8_t*)0x7fff001fee0a = t223;
    *(uint8_t*)0x7fff001fee09 = t224;
    *(uint64_t*)0x7fff001fee08 = v3073;

    // 0x142bd22c6: add edx, esi
    *(bytes<0>*)<sym> = t225;

    // 0x142bd22ca: cmp ecx, r14d
    *(bytes<0>*)<sym> = t226;

    // 0x142bd22d2: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bd22d8: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x142bd22db: add edx, eax
    *(bytes<0>*)<sym> = t227;

    // 0x142bd22e0: and r14d, r9d
    *(bytes<0>*)<sym> = t228;

    // 0x142bd22e7: and r9d, edx
    *(bytes<0>*)<sym> = t229;

    // 0x142bd22f1: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t230;
    *(uint8_t*)0x7fff001fede6 = t231;
    *(uint8_t*)0x7fff001fede5 = t232;
    *(uint8_t*)0x7fff001fede4 = t233;
    *(uint8_t*)0x7fff001fede3 = t234;
    *(uint8_t*)0x7fff001fede2 = t235;
    *(uint8_t*)0x7fff001fede1 = t236;
    *(uint64_t*)0x7fff001fede0 = v3335;

    // 0x142bd22f9: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t237;
    *(uint8_t*)0x7fff001fedfe = t238;
    *(uint8_t*)0x7fff001fedfd = t239;
    *(uint8_t*)0x7fff001fedfc = t240;
    *(uint8_t*)0x7fff001fedfb = t241;
    *(uint8_t*)0x7fff001fedfa = t242;
    *(uint8_t*)0x7fff001fedf9 = t243;
    *(uint64_t*)0x7fff001fedf8 = v3353;

    // 0x142bd22ff: cmp r8d, r14d
    *(bytes<0>*)<sym> = t244;

    // 0x142bd2305: add esi, eax
    *(bytes<0>*)<sym> = t245;

    // 0x142bd230a: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t246;

    // 0x142bd2314: and r8d, eax
    *(bytes<0>*)<sym> = t247;

    // 0x142bd2317: or r8d, ecx
    *(bytes<0>*)<sym> = t248;

    // 0x142bd2353: cmp qword ptr [rbp - 0x20], rsi
    *(bytes<0>*)<sym> = v3016;

    // 0x142bd2365: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3125;

    // 0x142bd2385: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bd2394: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bd23a4: add r15d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t249;

    // 0x142bd23ab: add r15d, r8d
    *(bytes<0>*)<sym> = t250;

    // 0x142bd23c6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t251;
    *(uint8_t*)0x7fff001fee16 = t252;
    *(uint8_t*)0x7fff001fee15 = t253;
    *(uint8_t*)0x7fff001fee14 = t254;
    *(uint8_t*)0x7fff001fee13 = t255;
    *(uint8_t*)0x7fff001fee12 = t256;
    *(uint8_t*)0x7fff001fee11 = t257;
    *(uint64_t*)0x7fff001fee10 = v3722;

    // 0x142bd2501: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4084;

    // 0x142bd25ee: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9d8d2c90ebdf7981;

    // 0x142bd25fe: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4381;

    // 0x142bd2671: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x3b59c;

    // 0x142bd2718: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x455bbf705e3f2f1d;

    // 0x142bd2759: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbaf1e86e17363467;

    // 0x142bd279c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x22b75dba6ba2f74e;

    // 0x142bd2894: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4642;

    // 0x142bd289b: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5240;

    // 0x142bd28ad: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0xfb;
    *(uint8_t*)0x7fff001fee1e = 0x16;
    *(uint8_t*)0x7fff001fee1d = 0xc7;
    *(uint8_t*)0x7fff001fee1c = 0xba;
    *(uint8_t*)0x7fff001fee1b = 0x3e;
    *(uint8_t*)0x7fff001fee1a = 0xa;
    *(uint8_t*)0x7fff001fee19 = 0x44;
    *(uint64_t*)0x7fff001fee18 = v5266;

    // 0x142bd28b6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x5f;
    *(uint8_t*)0x7fff001fedee = 0xe9;
    *(uint8_t*)0x7fff001feded = 0xd5;
    *(uint8_t*)0x7fff001fedec = 0x7c;
    *(uint8_t*)0x7fff001fedeb = 0xeb;
    *(uint8_t*)0x7fff001fedea = 0xfb;
    *(uint8_t*)0x7fff001fede9 = 0x7f;
    *(uint64_t*)0x7fff001fede8 = v5292;

    // 0x142bd28ff: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x80;
    *(uint8_t*)0x7fff001fedf6 = 0x2f;
    *(uint8_t*)0x7fff001fedf5 = 0x4;
    *(uint8_t*)0x7fff001fedf4 = 0x40;
    *(uint8_t*)0x7fff001fedf3 = 0xa0;
    *(uint8_t*)0x7fff001fedf2 = 0xec;
    *(uint8_t*)0x7fff001fedf1 = 0x90;
    *(uint64_t*)0x7fff001fedf0 = v5381;

    // 0x142bd2932: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5443;

    // 0x142bd29a4: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4760;

    // 0x142bd29ae: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5260;

    // 0x142bd29b5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xa2;
    *(uint8_t*)0x7fff001fedfe = 0xe0;
    *(uint8_t*)0x7fff001fedfd = 0x1c;
    *(uint8_t*)0x7fff001fedfc = 0xcd;
    *(uint8_t*)0x7fff001fedfb = 0x6d;
    *(uint8_t*)0x7fff001fedfa = 0xcb;
    *(uint8_t*)0x7fff001fedf9 = 0x4b;
    *(uint64_t*)0x7fff001fedf8 = v5612;

    // 0x142bd29d9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xede372caacfc6a59;

    // 0x142bd2a1b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x923e5dc0d975a2ab;

    // 0x142bd2a5d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x32b6d3208e97ff54;

    // 0x142bd2aaf: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x25;
    *(uint8_t*)0x7fff001fed76 = 0x12;
    *(uint8_t*)0x7fff001fed75 = 0xef;
    *(uint8_t*)0x7fff001fed74 = 0xfb;
    *(uint8_t*)0x7fff001fed73 = 0x60;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x6b;
    *(uint64_t*)0x7fff001fed70 = v5934;

    // 0x142bd2ab9: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5953;

    // 0x142bd2b97: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6210;

    // 0x142bd2be7: cmp r13, rcx
    *(bytes<0>*)<sym> = t258;

    // 0x142bd2bf1: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t259;
    *(uint8_t*)0x7fff001feda6 = t260;
    *(uint8_t*)0x7fff001feda5 = t261;
    *(uint8_t*)0x7fff001feda4 = t262;
    *(uint8_t*)0x7fff001feda3 = t263;
    *(uint8_t*)0x7fff001feda2 = t264;
    *(uint8_t*)0x7fff001feda1 = t265;
    *(uint64_t*)0x7fff001feda0 = v6320;

    // 0x142bd2c06: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v6335;

    // 0x142bd2c19: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001ff00f = t266;
    *(uint8_t*)0x7fff001ff00e = t267;
    *(uint8_t*)0x7fff001ff00d = t268;
    *(uint8_t*)0x7fff001ff00c = t269;
    *(uint8_t*)0x7fff001ff00b = t270;
    *(uint8_t*)0x7fff001ff00a = t271;
    *(uint8_t*)0x7fff001ff009 = t272;
    *(uint64_t*)0x7fff001ff008 = v6348;

    // 0x142bd2c26: movzx ecx, dl
    *(bytes<0>*)<sym> = t273;
    *(bytes<0>*)<sym> = t274;

    // 0x142bd2c29: and edi, ecx
    *(bytes<0>*)<sym> = t275;

    // 0x142bd2c2e: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t276;
    *(uint8_t*)0x7fff001fed8e = t277;
    *(uint8_t*)0x7fff001fed8d = t278;
    *(uint8_t*)0x7fff001fed8c = t279;
    *(uint8_t*)0x7fff001fed8b = t280;
    *(uint8_t*)0x7fff001fed8a = t281;
    *(uint8_t*)0x7fff001fed89 = t282;
    *(uint64_t*)0x7fff001fed88 = v6374;

    // 0x142bd2cce: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t283;
    *(uint8_t*)0x7fff001fedce = t284;
    *(uint8_t*)0x7fff001fedcd = t285;
    *(uint8_t*)0x7fff001fedcc = t286;
    *(uint8_t*)0x7fff001fedcb = t287;
    *(uint8_t*)0x7fff001fedca = t288;
    *(uint8_t*)0x7fff001fedc9 = t289;
    *(uint64_t*)0x7fff001fedc8 = v6588;

    // 0x142bd2d62: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3740;

    // 0x142bd2fcd: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t290;
    *(uint8_t*)0x7fff001fee46 = t291;
    *(uint8_t*)0x7fff001fee45 = t292;
    *(uint8_t*)0x7fff001fee44 = t293;
    *(uint8_t*)0x7fff001fee43 = t294;
    *(uint8_t*)0x7fff001fee42 = t295;
    *(uint8_t*)0x7fff001fee41 = t296;
    *(uint64_t*)0x7fff001fee40 = v7629;

    // 0x142bd2fd1: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
    *(uint64_t*)0x7fff001fee48 = v7524;

    // 0x142bd2fd6: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t304;
    *(uint8_t*)0x7fff001fef36 = t305;
    *(uint8_t*)0x7fff001fef35 = t306;
    *(uint8_t*)0x7fff001fef34 = t307;
    *(uint8_t*)0x7fff001fef33 = t308;
    *(uint8_t*)0x7fff001fef32 = t309;
    *(uint8_t*)0x7fff001fef31 = t310;
    *(uint64_t*)0x7fff001fef30 = v7583;

    // 0x142bd2fde: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xa1;
    *(uint8_t*)0x7fff001fefde = 0x47;
    *(uint8_t*)0x7fff001fefdd = 0x65;
    *(uint8_t*)0x7fff001fefdc = 0xc9;
    *(uint8_t*)0x7fff001fefdb = 0x5e;
    *(uint8_t*)0x7fff001fefda = 0x1c;
    *(uint8_t*)0x7fff001fefd9 = 0x8a;
    *(uint64_t*)0x7fff001fefd8 = v7643;

    // 0x1403dd0c8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x1403dd0cd;

    // 0x1403dd0d5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd0;
    *(uint64_t*)0x7fff001feff8 = 0x1403dd0d9;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;
```
