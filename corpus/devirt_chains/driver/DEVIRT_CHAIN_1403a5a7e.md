# Devirtualized pseudocode — chain driver_1403a5a7e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a5a7e` |
| seed | `0xe396cf0b91eb75e5` |
| insns_emulated | `10000` |
| expected_insns | `1130` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3b2bad18e888e32f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1061 |
| raw mem_writes | 18905 |
| stmts after lifting | 19966 |
| constant-only writes before fold | 19172 |
| constant-only writes after fold  | 19172 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 18423 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.85 |

## Final register state (meta.final_regs)

```
   rax = 0x3b2bad18e8889e5f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3b2bad18e888e331
```

## CSE common sub-expressions

```
    t1 = (v6225 ^ v6221)
    t2 = (v6227 * v6221)
    t3 = (v6238 >> 0x3c)
    t4 = (v6247 >> 0x20)
    t5 = (v6249 >> (zext<64>(extract<7:0>(v6240)) & 0x3f))
    t6 = (v6256 ^ v6234)
    t7 = (v6273 * v6221)
    t8 = (v6286 ^ v6284)
    t9 = (v6288 * v6284)
   t10 = (v6299 >> 0x3c)
   t11 = (v6308 >> 0x20)
   t12 = (v6310 >> (zext<64>(extract<7:0>(v6301)) & 0x3f))
   t13 = (v6317 ^ v6295)
   t14 = (v6324 * v6284)
   t15 = (v6280 ^ v6331)
   t16 = (v6382 ^ v6380)
   t17 = (v6384 * v6380)
   t18 = (v6395 >> 0x3c)
   t19 = (v6404 >> 0x20)
   t20 = (v6406 >> (zext<64>(extract<7:0>(v6397)) & 0x3f))
   t21 = (v6413 ^ v6391)
   t22 = (v6420 * v6380)
   t23 = (v6427 ^ v6331)
   t24 = concat(0x9c1711488180f0, ((v6446 == 1) ? 0x1 : 0x0))
   t25 = (v6456 ^ v6454)
   t26 = (v6458 * v6454)
   t27 = (v6469 >> 0x3c)
   t28 = (v6478 >> 0x20)
   t29 = (v6480 >> (zext<64>(extract<7:0>(v6471)) & 0x3f))
   t30 = (v6487 ^ v6465)
   t31 = (v6494 * v6454)
   t32 = (v6501 ^ v6331)
   t33 = concat(0xd95ad76892b3b6, ((v6520 == 1) ? 0x1 : 0x0))
   t34 = (v6530 ^ v6528)
   t35 = (v6532 * v6528)
   t36 = (v6543 >> 0x3c)
   t37 = (v6552 >> 0x20)
   t38 = (v6554 >> (zext<64>(extract<7:0>(v6545)) & 0x3f))
   t39 = (v6561 ^ v6539)
   t40 = (v6568 * v6528)
   t41 = (v6575 ^ v6331)
   t42 = (v6058 + v6579)
   t43 = (v6629 + v6621)
   t44 = concat(0x9c1711488180f0, (((v6446 == 1) ? 0x1 : 0x0) & ((v6374 == 1) ? 0x1 : 0x0)))
   t45 = concat(0x9c1711488180f0, ((((v6446 == 1) ? 0x1 : 0x0) & ((v6374 == 1) ? 0x1 : 0x0)) & ((v6520 == 1) ? 0x1 : 0x0)))
   t46 = zext<?>(v6704)
   t47 = (v6752 - v6750)
   t48 = -(v6836)
   t49 = (v6938 - v4820)
   t50 = (v6954 - v4820)
   t51 = (v7036 + v6750)
   t52 = (v7038 - v3018)
   t53 = (v7081 + v4117)
   t54 = zext<?>(v7108)
   t55 = zext<?>(v7116)
   t56 = zext<?>(v7140)
   t57 = (v7155 >> 0x1c)
   t58 = zext<?>(v7182)
   t59 = zext<?>(v7185)
   t60 = concat(0x0, (((~(v7202) & ~(v7206)) == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, (((~(v7219) & ~(v7223)) == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v7244)
   t63 = zext<?>(v7255)
   t64 = zext<?>(v7263)
   t65 = zext<?>(v7272)
   t66 = zext<?>(v7281)
   t67 = (v7273 << 0x1c)
   t68 = (v7106 >> 0x38)
   t69 = concat(0x0, extract<7:0>(v7310))
   t70 = concat(0x0, (((~(v7328) & ~(v7332)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v7336)
   t72 = concat(extract<63:8>(v7337), ((v7350 == 1) ? 0x1 : 0x0))
   t73 = concat(0x0, ((((~(v7202) & ~(v7206)) == 1) ? 0x1 : 0x0) & ((v7350 == 1) ? 0x1 : 0x0)))
   t74 = concat(0x0, (((((~(v7202) & ~(v7206)) == 1) ? 0x1 : 0x0) & ((v7350 == 1) ? 0x1 : 0x0)) | (((~(v7328) & ~(v7332)) == 1) ? 0x1 : 0x0)))
   t75 = concat(extract<63:8>(v7417), (((~(v7370) & ~(v7374)) == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v7432)
   t77 = zext<?>(v7441)
   t78 = concat(extract<63:8>(v7256), ((v7455 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, (extract<7:0>(v7310) + (((((~(v7202) & ~(v7206)) == 1) ? 0x1 : 0x0) & ((v7350 == 1) ? 0x1 : 0x0)) | (((~(v7328) & ~(v7332)) == 1) ? 0x1 : 0x0))))
   t80 = concat(0x0, ((((~(v7219) & ~(v7223)) == 1) ? 0x1 : 0x0) & ((v7455 == 1) ? 0x1 : 0x0)))
   t81 = concat(0x0, (((((~(v7219) & ~(v7223)) == 1) ? 0x1 : 0x0) & ((v7455 == 1) ? 0x1 : 0x0)) | (((~(v7370) & ~(v7374)) == 1) ? 0x1 : 0x0)))
   t82 = concat(0x0, ((((((~(v7219) & ~(v7223)) == 1) ? 0x1 : 0x0) & ((v7455 == 1) ? 0x1 : 0x0)) | (((~(v7370) & ~(v7374)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7310)))
   t83 = concat(0x0, ((extract<7:0>(v7310) + (((((~(v7202) & ~(v7206)) == 1) ? 0x1 : 0x0) & ((v7350 == 1) ? 0x1 : 0x0)) | (((~(v7328) & ~(v7332)) == 1) ? 0x1 : 0x0))) - ((((((~(v7219) & ~(v7223)) == 1) ? 0x1 : 0x0) & ((v7455 == 1) ? 0x1 : 0x0)) | (((~(v7370) & ~(v7374)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7310))))
   t84 = (v7507 & v7296)
   t85 = zext<?>(v7517)
   t86 = (v7518 << 0x38)
   t87 = (v7509 | v7520)
   t88 = (v7534 - v7527)
   t89 = (v7544 + v7527)
   t90 = (v7667 * v7674)
   t91 = (v7688 - v7720)
   t92 = (v7680 - v7720)
   t93 = concat(0x0, ((v6374 == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, (((v6374 == 1) ? 0x1 : 0x0) & ((v6520 == 1) ? 0x1 : 0x0)))
   t95 = concat(0x0, ((((v6374 == 1) ? 0x1 : 0x0) & ((v6520 == 1) ? 0x1 : 0x0)) & ((v6446 == 1) ? 0x1 : 0x0)))
   t96 = zext<?>(v7890)
   t97 = (v7972 - v7965)
   t98 = (v7974 + v7982)
   t99 = (v8301 - v8190)
  t100 = (v8321 + v8319)
  t101 = extract<63:56>(v2048)
  t102 = extract<55:48>(v2048)
  t103 = extract<47:40>(v2048)
  t104 = extract<39:32>(v2048)
  t105 = extract<31:24>(v2048)
  t106 = extract<23:16>(v2048)
  t107 = extract<15:8>(v2048)
  t108 = extract<63:56>(v2050)
  t109 = extract<55:48>(v2050)
  t110 = extract<47:40>(v2050)
  t111 = extract<39:32>(v2050)
  t112 = extract<31:24>(v2050)
  t113 = extract<23:16>(v2050)
  t114 = extract<15:8>(v2050)
  t115 = extract<63:56>(v2054)
  t116 = extract<55:48>(v2054)
  t117 = extract<47:40>(v2054)
  t118 = extract<39:32>(v2054)
  t119 = extract<31:24>(v2054)
  t120 = extract<23:16>(v2054)
  t121 = extract<15:8>(v2054)
  t122 = extract<63:56>(v2058)
  t123 = extract<55:48>(v2058)
  t124 = extract<47:40>(v2058)
  t125 = extract<39:32>(v2058)
  t126 = extract<31:24>(v2058)
  t127 = extract<23:16>(v2058)
  t128 = extract<15:8>(v2058)
  t129 = extract<63:56>(v2056)
  t130 = extract<55:48>(v2056)
  t131 = extract<47:40>(v2056)
  t132 = extract<39:32>(v2056)
  t133 = extract<31:24>(v2056)
  t134 = extract<23:16>(v2056)
  t135 = extract<15:8>(v2056)
  t136 = extract<63:56>(v2051)
  t137 = extract<55:48>(v2051)
  t138 = extract<47:40>(v2051)
  t139 = extract<39:32>(v2051)
  t140 = extract<31:24>(v2051)
  t141 = extract<23:16>(v2051)
  t142 = extract<15:8>(v2051)
  t143 = extract<63:56>(v2053)
  t144 = extract<55:48>(v2053)
  t145 = extract<47:40>(v2053)
  t146 = extract<39:32>(v2053)
  t147 = extract<31:24>(v2053)
  t148 = extract<23:16>(v2053)
  t149 = extract<15:8>(v2053)
  t150 = extract<63:56>(v2055)
  t151 = extract<55:48>(v2055)
  t152 = extract<47:40>(v2055)
  t153 = extract<39:32>(v2055)
  t154 = extract<31:24>(v2055)
  t155 = extract<23:16>(v2055)
  t156 = extract<15:8>(v2055)
  t157 = extract<63:56>(v2057)
  t158 = extract<55:48>(v2057)
  t159 = extract<47:40>(v2057)
  t160 = extract<39:32>(v2057)
  t161 = extract<31:24>(v2057)
  t162 = extract<23:16>(v2057)
  t163 = extract<15:8>(v2057)
  t164 = extract<63:56>(v2403)
  t165 = extract<55:48>(v2403)
  t166 = extract<47:40>(v2403)
  t167 = extract<39:32>(v2403)
  t168 = extract<31:24>(v2403)
  t169 = extract<23:16>(v2403)
  t170 = extract<15:8>(v2403)
  t171 = extract<63:56>(v2059)
  t172 = extract<55:48>(v2059)
  t173 = extract<47:40>(v2059)
  t174 = extract<39:32>(v2059)
  t175 = extract<31:24>(v2059)
  t176 = extract<23:16>(v2059)
  t177 = extract<15:8>(v2059)
  t178 = extract<63:56>(v2049)
  t179 = extract<55:48>(v2049)
  t180 = extract<47:40>(v2049)
  t181 = extract<39:32>(v2049)
  t182 = extract<31:24>(v2049)
  t183 = extract<23:16>(v2049)
  t184 = extract<15:8>(v2049)
  t185 = extract<63:56>(v3466)
  t186 = extract<55:48>(v3466)
  t187 = extract<47:40>(v3466)
  t188 = extract<39:32>(v3466)
  t189 = extract<31:24>(v3466)
  t190 = extract<23:16>(v3466)
  t191 = extract<15:8>(v3466)
  t192 = extract<63:56>(v3479)
  t193 = extract<55:48>(v3479)
  t194 = extract<47:40>(v3479)
  t195 = extract<39:32>(v3479)
  t196 = extract<31:24>(v3479)
  t197 = extract<23:16>(v3479)
  t198 = extract<15:8>(v3479)
  t199 = extract<63:56>(v3492)
  t200 = extract<55:48>(v3492)
  t201 = extract<47:40>(v3492)
  t202 = extract<39:32>(v3492)
  t203 = extract<31:24>(v3492)
  t204 = extract<23:16>(v3492)
  t205 = extract<15:8>(v3492)
  t206 = extract<63:56>(v3505)
  t207 = extract<55:48>(v3505)
  t208 = extract<47:40>(v3505)
  t209 = extract<39:32>(v3505)
  t210 = extract<31:24>(v3505)
  t211 = extract<23:16>(v3505)
  t212 = extract<15:8>(v3505)
  t213 = extract<63:56>(v3520)
  t214 = extract<55:48>(v3520)
  t215 = extract<47:40>(v3520)
  t216 = extract<39:32>(v3520)
  t217 = extract<31:24>(v3520)
  t218 = extract<23:16>(v3520)
  t219 = extract<15:8>(v3520)
  t220 = extract<63:56>(v3533)
  t221 = extract<55:48>(v3533)
  t222 = extract<47:40>(v3533)
  t223 = extract<39:32>(v3533)
  t224 = extract<31:24>(v3533)
  t225 = extract<23:16>(v3533)
  t226 = extract<15:8>(v3533)
  t227 = extract<63:56>(v3546)
  t228 = extract<55:48>(v3546)
  t229 = extract<47:40>(v3546)
  t230 = extract<39:32>(v3546)
  t231 = extract<31:24>(v3546)
  t232 = extract<23:16>(v3546)
  t233 = extract<15:8>(v3546)
  t234 = extract<63:56>(v3559)
  t235 = extract<55:48>(v3559)
  t236 = extract<47:40>(v3559)
  t237 = extract<39:32>(v3559)
  t238 = extract<31:24>(v3559)
  t239 = extract<23:16>(v3559)
  t240 = extract<15:8>(v3559)
  t241 = extract<63:56>(v3598)
  t242 = extract<55:48>(v3598)
  t243 = extract<47:40>(v3598)
  t244 = extract<39:32>(v3598)
  t245 = extract<31:24>(v3598)
  t246 = extract<23:16>(v3598)
  t247 = extract<15:8>(v3598)
  t248 = (v6359 - v6366)
  t249 = (v6431 - v6438)
  t250 = ((v6446 == 1) ? 0x1 : 0x0)
  t251 = (v6505 - v6512)
  t252 = ((v6520 == 1) ? 0x1 : 0x0)
  t253 = extract<63:56>(v6579)
  t254 = extract<55:48>(v6579)
  t255 = extract<47:40>(v6579)
  t256 = extract<39:32>(v6579)
  t257 = extract<31:24>(v6579)
  t258 = extract<23:16>(v6579)
  t259 = extract<15:8>(v6579)
  t260 = ((((v6446 == 1) ? 0x1 : 0x0) & ((v6374 == 1) ? 0x1 : 0x0)) & ((v6520 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v6703)
  t262 = extract<63:56>(v6919)
  t263 = extract<55:48>(v6919)
  t264 = extract<47:40>(v6919)
  t265 = extract<39:32>(v6919)
  t266 = extract<31:24>(v6919)
  t267 = extract<23:16>(v6919)
  t268 = extract<15:8>(v6919)
  t269 = extract<63:56>(v7085)
  t270 = extract<55:48>(v7085)
  t271 = extract<47:40>(v7085)
  t272 = extract<39:32>(v7085)
  t273 = extract<31:24>(v7085)
  t274 = extract<23:16>(v7085)
  t275 = extract<15:8>(v7085)
  t276 = extract<31:0>(v7106)
  t277 = (v7116 & 0xfffffff)
  t278 = extract<31:0>(v7157)
  t279 = -(v7140)
  t280 = (v7182 + extract<31:0>(v7208))
  t281 = (v7244 & 0xfffffff)
  t282 = (v7244 - v7185)
  t283 = (v7263 - extract<31:0>(v7225))
  t284 = (0xfffffff & v7272)
  t285 = -(v7255)
  t286 = (extract<31:0>(v7157) + extract<31:0>(v7208))
  t287 = (v7336 & 0xfffffff)
  t288 = (v7281 - v7255)
  t289 = extract<63:56>(v7391)
  t290 = extract<55:48>(v7391)
  t291 = extract<47:40>(v7391)
  t292 = extract<39:32>(v7391)
  t293 = extract<31:24>(v7391)
  t294 = extract<23:16>(v7391)
  t295 = extract<15:8>(v7391)
  t296 = extract<63:56>(v7417)
  t297 = extract<55:48>(v7417)
  t298 = extract<47:40>(v7417)
  t299 = extract<39:32>(v7417)
  t300 = extract<31:24>(v7417)
  t301 = extract<23:16>(v7417)
  t302 = extract<15:8>(v7417)
  t303 = (v7185 + extract<31:0>(v7225))
  t304 = -(v7432)
  t305 = (v7441 & 0xfffffff)
  t306 = ((extract<7:0>(v7310) + (((((~(v7202) & ~(v7206)) == 1) ? 0x1 : 0x0) & ((v7350 == 1) ? 0x1 : 0x0)) | (((~(v7328) & ~(v7332)) == 1) ? 0x1 : 0x0))) - ((((((~(v7219) & ~(v7223)) == 1) ? 0x1 : 0x0) & ((v7455 == 1) ? 0x1 : 0x0)) | (((~(v7370) & ~(v7374)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7310)))
  t307 = zext<?>(v7516)
  t308 = extract<63:56>(v7548)
  t309 = extract<55:48>(v7548)
  t310 = extract<47:40>(v7548)
  t311 = extract<39:32>(v7548)
  t312 = extract<31:24>(v7548)
  t313 = extract<23:16>(v7548)
  t314 = extract<15:8>(v7548)
  t315 = extract<63:56>(v7776)
  t316 = extract<55:48>(v7776)
  t317 = extract<47:40>(v7776)
  t318 = extract<39:32>(v7776)
  t319 = extract<31:24>(v7776)
  t320 = extract<23:16>(v7776)
  t321 = extract<15:8>(v7776)
  t322 = ((((v6374 == 1) ? 0x1 : 0x0) & ((v6520 == 1) ? 0x1 : 0x0)) & ((v6446 == 1) ? 0x1 : 0x0))
  t323 = zext<?>(v7889)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b21a79: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a2b732: mov rbp, rsp
    rbp = v2770;

    // 0x142a2b73c: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142a2b77c: mov rsi, rdx
    rsi = v2850;

    // 0x142a2b799: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142a2b7a1: mov r10, r12
    r10 = v2673;

    // 0x142a2b7c7: or rax, rsi
    rax = v2852;

    // 0x142a2b7d1: mov rcx, rdx
    rcx = v2942;

    // 0x142a2b7d4: mov rsi, rdx
    rsi = v2942;

    // 0x142a2b7f1: add r9, rdx
    r9 = v2978;

    // 0x142a2b7fe: mov rdx, r8
    rdx = v2792;

    // 0x142a2b808: mov rax, rdi
    rax = v2895;

    // 0x142a2b80b: mov r8, rdi
    r8 = v2895;

    // 0x142a2b83c: mov r13, r8
    r13 = v3018;

    // 0x142a2b843: mov rcx, rsi
    rcx = v3068;

    // 0x142a2b856: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x142a2b867: mov rbx, rax
    rbx = v3109;

    // 0x142a2b86a: xor rbx, r11
    rbx = v3111;

    // 0x142a2b871: mov rcx, rbx
    rcx = v3122;

    // 0x142a2b878: mov r10, rbx
    r10 = v3122;

    // 0x142a2b88c: mov r15, rax
    r15 = v3109;

    // 0x142a2b88f: mov rdx, rax
    rdx = v3109;

    // 0x142a2b892: xor r15, r14
    r15 = v3151;

    // 0x142a2b899: mov rcx, r15
    rcx = v3164;

    // 0x142a2b8a0: mov rax, r15
    rax = v3164;

    // 0x142a2b8b8: mov rcx, r13
    rcx = v3076;

    // 0x142a2b8c5: mov r15, qword ptr [rbp - 0x60]
    r15 = v2850;

    // 0x142a2b8f2: mov r13, rdx
    r13 = v3155;

    // 0x142a2b8f5: mov r11, rdx
    r11 = v3155;

    // 0x142a2b8f8: xor r11, r10
    r11 = v3277;

    // 0x142a2b8ff: mov rcx, r11
    rcx = v3290;

    // 0x142a2b906: mov rbx, r11
    rbx = v3290;

    // 0x142a2b940: mov r11, r13
    r11 = v3279;

    // 0x142a2b943: xor r11, rdx
    r11 = v3374;

    // 0x142a2b94a: mov rcx, r11
    rcx = v3385;

    // 0x142a2b951: mov rbx, r11
    rbx = v3385;

    // 0x142a2b958: shr rbx, cl
    rbx = v3400;

    // 0x142a2b978: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x142a2b97f: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x142a2b989: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x142a2b991: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x142a2b999: mov rax, qword ptr [rdx + 0x50]
    rax = v2054;

    // 0x142a2b9a4: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x142a2b9af: mov rcx, qword ptr [rdx + 0xa8]
    rcx = v2315;

    // 0x142a2b9b6: mov rax, qword ptr [rdx + 0xe8]
    rax = v2051;

    // 0x142a2b9c4: mov rax, qword ptr [rdx + 0x120]
    rax = v2057;

    // 0x142a2b9d2: mov rax, qword ptr [rdx + 0x150]
    rax = v2403;

    // 0x142a2b9dd: mov rax, qword ptr [rdx + 0x158]
    rax = v2059;

    // 0x142a2ba07: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x142a2ba42: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3020;

    // 0x142a2ba59: imul r8, r11
    r8 = v3101;

    // 0x142a2ba73: mov r14, qword ptr [rbp - 0x58]
    r14 = v2792;

    // 0x142a2ba7a: mov r8, rsi
    r8 = v3068;

    // 0x142a2ba9d: imul r9, r11
    r9 = v3722;

    // 0x142a2baba: mov r8, rsi
    r8 = v3068;

    // 0x142a2badd: imul r9, r11
    r9 = v3804;

    // 0x142a2bafa: mov r8, rsi
    r8 = v3068;

    // 0x142a2bb1d: imul r9, r11
    r9 = v3869;

    // 0x142a2bb3a: mov r8, rsi
    r8 = v3068;

    // 0x142a2bb5d: imul r9, r11
    r9 = v3951;

    // 0x142a2bb7a: mov r8, rsi
    r8 = v3068;

    // 0x142a2bb9d: imul r9, r11
    r9 = v4016;

    // 0x142a2bbe7: imul rdi, r11
    rdi = v4136;

    // 0x142a2bbeb: mov r8, rax
    r8 = v4117;

    // 0x142a2bc0b: mov r8, rsi
    r8 = v3068;

    // 0x142a2bc2e: imul r9, r11
    r9 = v4187;

    // 0x142a2bc4c: mov rdi, rsi
    rdi = v3068;

    // 0x142a2bc6f: imul r9, r11
    r9 = v4269;

    // 0x142a2bca3: imul r9, r11
    r9 = v4326;

    // 0x142a2bcbb: mov r9, rcx
    r9 = v3518;

    // 0x142a2bd02: mov rcx, rbx
    rcx = v3626;

    // 0x142a2bd1f: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4404;

    // 0x142a2bd3e: imul r10, r11
    r10 = v4455;

    // 0x142a2bd45: mov rsi, rax
    rsi = v4552;

    // 0x142a2bd48: mov rdi, r13
    rdi = v3279;

    // 0x142a2bd59: mov rax, rdi
    rax = v4564;

    // 0x142a2bd5f: mov rcx, rax
    rcx = v4575;

    // 0x142a2bd73: mov rdi, r13
    rdi = v3279;

    // 0x142a2bd83: mov rax, rdi
    rax = v4590;

    // 0x142a2bd9f: mov r12, r15
    r12 = v3236;

    // 0x142a2bdaf: add rax, rcx
    rax = v4580;

    // 0x142a2bdc4: add rcx, rax
    rcx = v4669;

    // 0x142a2bdc7: add r10, r10
    r10 = v4662;

    // 0x142a2bdca: mov rdx, rcx
    rdx = v4671;

    // 0x142a2bdcd: sub rcx, r10
    rcx = v4671;

    // 0x142a2bdd4: mov r15, rax
    r15 = v4644;

    // 0x142a2bdde: mov r9, rax
    r9 = v4644;

    // 0x142a2be15: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3613;

    // 0x142a2be2f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3217;

    // 0x142a2be46: mov r9, rax
    r9 = v4876;

    // 0x142a2be50: mov rcx, r9
    rcx = v4889;

    // 0x142a2be57: mov rsi, r9
    rsi = v4889;

    // 0x142a2be6e: mov rbx, rcx
    rbx = v4920;

    // 0x142a2be89: mov r9, rax
    r9 = v4876;

    // 0x142a2be93: mov rcx, r9
    rcx = v4963;

    // 0x142a2be9a: mov rdx, r9
    rdx = v4963;

    // 0x142a2beb8: mov r9, rax
    r9 = v4876;

    // 0x142a2bec2: mov rcx, r9
    rcx = v5021;

    // 0x142a2bec9: mov r10, r9
    r10 = v5021;

    // 0x142a2bef9: or r8, rcx
    r8 = v5052;

    // 0x142a2bf11: mov rcx, rax
    rcx = v5111;

    // 0x142a2bf18: mov r9, rax
    r9 = v5111;

    // 0x142a2bf47: imul rcx, rax
    rcx = v5179;

    // 0x142a2bf80: mov r8, rax
    r8 = v5233;

    // 0x142a2bf8d: mov rsi, r13
    rsi = v3279;

    // 0x142a2bf90: xor rsi, rdx
    rsi = v5243;

    // 0x142a2bf97: mov rcx, rsi
    rcx = v5254;

    // 0x142a2bf9e: mov rax, rsi
    rax = v5254;

    // 0x142a2bfab: mov r9, r8
    r9 = v5283;

    // 0x142a2bfc6: mov rdi, r13
    rdi = v3279;

    // 0x142a2bfc9: xor rdi, rdx
    rdi = v5315;

    // 0x142a2bfd0: mov rcx, rdi
    rcx = v5326;

    // 0x142a2bfd7: mov rsi, rdi
    rsi = v5326;

    // 0x142a2c002: mov rdx, r13
    rdx = v3279;

    // 0x142a2c005: xor rdx, rax
    rdx = v5382;

    // 0x142a2c00c: mov rcx, rdx
    rcx = v5393;

    // 0x142a2c013: mov r8, rdx
    r8 = v5393;

    // 0x142a2c038: add r10, r9
    r10 = v5291;

    // 0x142a2c05a: mov r8, r13
    r8 = v3279;

    // 0x142a2c05d: xor r8, rdi
    r8 = v5497;

    // 0x142a2c064: mov rcx, r8
    rcx = v5508;

    // 0x142a2c06b: mov r9, r8
    r9 = v5508;

    // 0x142a2c09d: mov r8, r13
    r8 = v3279;

    // 0x142a2c0a0: xor r8, rdi
    r8 = v5574;

    // 0x142a2c0a7: mov rcx, r8
    rcx = v5585;

    // 0x142a2c0ae: mov rsi, r8
    rsi = v5585;

    // 0x142a2c0cf: mov rdi, r13
    rdi = v3279;

    // 0x142a2c0d2: mov r11, r13
    r11 = v3279;

    // 0x142a2c0d5: xor rdi, rax
    rdi = v5639;

    // 0x142a2c0dc: mov rcx, rdi
    rcx = v5652;

    // 0x142a2c0e3: mov rdx, rdi
    rdx = v5652;

    // 0x142a2c101: mov rdi, r13
    rdi = v3279;

    // 0x142a2c104: xor rdi, rax
    rdi = v5699;

    // 0x142a2c10b: mov rcx, rdi
    rcx = v5710;

    // 0x142a2c112: mov r8, rdi
    r8 = v5710;

    // 0x142a2c151: mov rdi, r10
    rdi = v5621;

    // 0x142a2c15f: mov r10, qword ptr [rbp - 0x10]
    r10 = v2882;

    // 0x142a2c188: add r8, rsi
    r8 = v5821;

    // 0x142a2c192: imul r8, rdi
    r8 = v5823;

    // 0x142a2c196: mov r13, r8
    r13 = v5844;

    // 0x142a2c1ad: mov rbx, r11
    rbx = v5643;

    // 0x142a2c1b0: mov r8, r11
    r8 = v5643;

    // 0x142a2c1b3: xor r8, rdi
    r8 = v5870;

    // 0x142a2c1ba: mov rcx, r8
    rcx = v5883;

    // 0x142a2c1c1: mov r11, r8
    r11 = v5883;

    // 0x142a2c1eb: mov r10, rdi
    r10 = v5954;

    // 0x142a2c1f8: mov r8, rbx
    r8 = v5872;

    // 0x142a2c202: xor r8, rdi
    r8 = v5958;

    // 0x142a2c209: mov rcx, r8
    rcx = v5980;

    // 0x142a2c210: mov r11, r8
    r11 = v5980;

    // 0x142a2c24c: mov rax, rsi
    rax = v6058;

    // 0x142a2c24f: sub rax, rdx
    rax = v6088;

    // 0x142a2c25c: mov r11, rbx
    r11 = v5872;

    // 0x142a2c25f: xor r11, rdi
    r11 = v6098;

    // 0x142a2c266: mov rcx, r11
    rcx = v6109;

    // 0x142a2c26d: mov r10, r11
    r10 = v6109;

    // 0x142a2c2ab: sub rax, rdx
    rax = v6203;

    // 0x142a2c2ae: sub rax, r8
    rax = v6205;

    // 0x142a2c2bb: mov r10, qword ptr [rbp - 0x20]
    r10 = v3505;

    // 0x142a2c2bf: mov r13, r10
    r13 = v6223;

    // 0x142a2c2c2: xor r13, rbx
    r13 = t1;

    // 0x142a2c2c5: imul r13, rbx
    r13 = t2;

    // 0x142a2c2c9: mov rcx, r13
    rcx = v6234;

    // 0x142a2c2cc: shr rcx, 0x3c
    rcx = t3;

    // 0x142a2c2d0: mov r11, r13
    r11 = v6234;

    // 0x142a2c2d3: shr r11, 0x20
    r11 = t4;

    // 0x142a2c2d7: shr r11, cl
    r11 = t5;

    // 0x142a2c2e7: xor r11, r13
    r11 = t6;

    // 0x142a2c2ea: imul r11, rbx
    r11 = t7;

    // 0x142a2c2f8: mov r13, r10
    r13 = v6223;

    // 0x142a2c2fb: xor r13, rbx
    r13 = t8;

    // 0x142a2c2fe: imul r13, rbx
    r13 = t9;

    // 0x142a2c302: mov rcx, r13
    rcx = v6295;

    // 0x142a2c305: shr rcx, 0x3c
    rcx = t10;

    // 0x142a2c309: mov rax, r13
    rax = v6295;

    // 0x142a2c30c: shr rax, 0x20
    rax = t11;

    // 0x142a2c310: shr rax, cl
    rax = t12;

    // 0x142a2c313: xor rax, r13
    rax = t13;

    // 0x142a2c316: imul rax, rbx
    rax = t14;

    // 0x142a2c31a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3674;

    // 0x142a2c329: xor r11, rax
    r11 = t15;

    // 0x142a2c347: mov rbx, r10
    rbx = v6223;

    // 0x142a2c34a: xor rbx, r11
    rbx = t16;

    // 0x142a2c34d: imul rbx, r11
    rbx = t17;

    // 0x142a2c351: mov rcx, rbx
    rcx = v6391;

    // 0x142a2c354: shr rcx, 0x3c
    rcx = t18;

    // 0x142a2c358: mov r13, rbx
    r13 = v6391;

    // 0x142a2c35b: shr r13, 0x20
    r13 = t19;

    // 0x142a2c35f: shr r13, cl
    r13 = t20;

    // 0x142a2c362: xor r13, rbx
    r13 = t21;

    // 0x142a2c365: imul r13, r11
    r13 = t22;

    // 0x142a2c369: xor r13, rax
    r13 = t23;

    // 0x142a2c379: sete r14b
    r14 = t24;

    // 0x142a2c38b: mov rbx, r10
    rbx = v6223;

    // 0x142a2c38e: xor rbx, r11
    rbx = t25;

    // 0x142a2c391: imul rbx, r11
    rbx = t26;

    // 0x142a2c395: mov rcx, rbx
    rcx = v6465;

    // 0x142a2c398: shr rcx, 0x3c
    rcx = t27;

    // 0x142a2c39c: mov r13, rbx
    r13 = v6465;

    // 0x142a2c39f: shr r13, 0x20
    r13 = t28;

    // 0x142a2c3a3: shr r13, cl
    r13 = t29;

    // 0x142a2c3a6: xor r13, rbx
    r13 = t30;

    // 0x142a2c3a9: imul r13, r11
    r13 = t31;

    // 0x142a2c3ad: xor r13, rax
    r13 = t32;

    // 0x142a2c3bd: sete r11b
    r11 = t33;

    // 0x142a2c3cf: mov r12, r10
    r12 = v6223;

    // 0x142a2c3d2: xor r12, rbx
    r12 = t34;

    // 0x142a2c3d5: imul r12, rbx
    r12 = t35;

    // 0x142a2c3d9: mov rcx, r12
    rcx = v6539;

    // 0x142a2c3dc: shr rcx, 0x3c
    rcx = t36;

    // 0x142a2c3e0: mov r10, r12
    r10 = v6539;

    // 0x142a2c3e3: shr r10, 0x20
    r10 = t37;

    // 0x142a2c3e7: shr r10, cl
    r10 = t38;

    // 0x142a2c3ea: xor r10, r12
    r10 = t39;

    // 0x142a2c3ed: imul r10, rbx
    r10 = t40;

    // 0x142a2c3f1: xor r10, rax
    r10 = t41;

    // 0x142a2c3fb: add rsi, r10
    rsi = t42;

    // 0x142a2c3fe: sub rsi, rdx
    rsi = v6597;

    // 0x142a2c401: sub rsi, r8
    rsi = v6605;

    // 0x142a2c404: sub rsi, rdi
    rsi = v6613;

    // 0x142a2c411: add rax, rsi
    rax = t43;

    // 0x142a2c414: add r9, qword ptr [rbp - 0xa0]
    r9 = v3453;

    // 0x142a2c41f: add r9, rdx
    r9 = v6647;

    // 0x142a2c422: add r9, r8
    r9 = v6655;

    // 0x142a2c425: add r9, rdi
    r9 = v6663;

    // 0x142a2c435: and r14b, byte ptr [rbp - 0x10]
    r14 = t44;

    // 0x142a2c439: and r14b, r11b
    r14 = t45;

    // 0x142a2c43c: movzx ecx, r14b
    rcx = t46;

    // 0x142a2c447: mov r9, rcx
    r9 = v6707;

    // 0x142a2c451: add rdx, rax
    rdx = v6681;

    // 0x142a2c458: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3492;

    // 0x142a2c45f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3466;

    // 0x142a2c463: sub rdi, rsi
    rdi = t47;

    // 0x142a2c466: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2792;

    // 0x142a2c47b: mov rcx, rbx
    rcx = v6786;

    // 0x142a2c47e: or rcx, qword ptr [rbp - 0x98]
    rcx = v2922;

    // 0x142a2c485: or rcx, qword ptr [rbp - 0x28]
    rcx = v6011;

    // 0x142a2c489: mov rax, rcx
    rax = v6802;

    // 0x142a2c48c: mov r11, rcx
    r11 = v6802;

    // 0x142a2c497: sub rdi, rax
    rdi = v6754;

    // 0x142a2c49a: add rax, rsi
    rax = v6750;

    // 0x142a2c4a5: mov r10, qword ptr [rbp - 0x110]
    r10 = v4477;

    // 0x142a2c4ac: mov rdx, r10
    rdx = v6861;

    // 0x142a2c4b2: sub rdx, rax
    rdx = t48;

    // 0x142a2c4b5: mov r8, qword ptr [rbp - 0x18]
    r8 = v6186;

    // 0x142a2c4bd: add rax, rdx
    rax = v6836;

    // 0x142a2c4c0: mov rcx, rdi
    rcx = v6828;

    // 0x142a2c4c3: sub rcx, rdx
    rcx = v6894;

    // 0x142a2c4c6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6337;

    // 0x142a2c4ca: or rdx, r9
    rdx = v6718;

    // 0x142a2c4d1: mov r9, rdx
    r9 = v6906;

    // 0x142a2c4d4: add rcx, rax
    rcx = v6886;

    // 0x142a2c4db: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3479;

    // 0x142a2c4df: sub rdx, r15
    rdx = t49;

    // 0x142a2c4e2: mov rax, rdx
    rax = v6940;

    // 0x142a2c4e9: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3546;

    // 0x142a2c4ed: sub rdi, r15
    rdi = t50;

    // 0x142a2c4f0: lea rcx, [rax + r15]
    rcx = v4820;

    // 0x142a2c4f4: sub rdi, rax
    rdi = v6956;

    // 0x142a2c4f7: sub rdx, rax
    rdx = v6940;

    // 0x142a2c4fe: add rcx, rdi
    rcx = v6964;

    // 0x142a2c501: sub rdx, rdi
    rdx = v6974;

    // 0x142a2c50f: add rdx, rcx
    rdx = v6986;

    // 0x142a2c516: mov rax, qword ptr [rbp - 0x68]
    rax = v4088;

    // 0x142a2c51a: add rax, rsi
    rax = t51;

    // 0x142a2c51d: sub rax, qword ptr [rbp - 0x40]
    rax = t52;

    // 0x142a2c521: or rbx, r9
    rbx = v6917;

    // 0x142a2c524: mov rcx, rbx
    rcx = v7054;

    // 0x142a2c527: or rcx, qword ptr [rbp - 0xa8]
    rcx = v2820;

    // 0x142a2c532: imul rax, rcx
    rax = v7046;

    // 0x142a2c536: add rax, qword ptr [rbp - 0x128]
    rax = t53;

    // 0x142a2c544: mov r9, qword ptr [rbp - 0x138]
    r9 = v3559;

    // 0x142a2c54b: or eax, r9d
    rax = t54;

    // 0x142a2c54e: lea edi, [r10 + r9]
    rdi = t55;

    // 0x142a2c552: mov ecx, edi
    rcx = t55;

    // 0x142a2c562: and ecx, r13d
    rcx = t56;

    // 0x142a2c568: mov rax, r9
    rax = v7106;

    // 0x142a2c56b: shr rax, 0x1c
    rax = t57;

    // 0x142a2c56f: mov r15, r10
    r15 = v6861;

    // 0x142a2c57c: lea edx, [r15 + rax]
    rdx = t58;

    // 0x142a2c580: or r15d, eax
    r15 = t59;

    // 0x142a2c589: seta r8b
    r8 = t60;

    // 0x142a2c592: seta r14b
    r14 = t61;

    // 0x142a2c596: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4511;

    // 0x142a2c59d: mov r12, qword ptr [rbp - 0x118]
    r12 = v4618;

    // 0x142a2c5a4: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5453;

    // 0x142a2c5af: add edx, r8d
    rdx = t62;

    // 0x142a2c5b2: mov ecx, edx
    rcx = t62;

    // 0x142a2c5b4: and ecx, r13d
    rcx = t63;

    // 0x142a2c5b7: sub edx, r15d
    rdx = t64;

    // 0x142a2c5ba: sub edx, r14d
    rdx = t65;

    // 0x142a2c5bd: and r13d, edx
    r13 = t66;

    // 0x142a2c5c0: shl rdx, 0x1c
    rdx = t67;

    // 0x142a2c5c4: or rdi, rdx
    rdi = v7289;

    // 0x142a2c5cb: shr r9, 0x38
    r9 = t68;

    // 0x142a2c5d2: or dl, r9b
    rdx = t69;

    // 0x142a2c5d7: seta sil
    rsi = t70;

    // 0x142a2c5db: add eax, r8d
    rax = t71;

    // 0x142a2c5e3: sete al
    rax = t72;

    // 0x142a2c5e6: and r8b, al
    r8 = t73;

    // 0x142a2c5e9: or r8b, sil
    r8 = t74;

    // 0x142a2c5ef: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x142a2c5f6: mov rax, qword ptr [rbp - 0x20]
    rax = v6731;

    // 0x142a2c5fe: mov rax, qword ptr [rbp - 0x70]
    rax = v6919;

    // 0x142a2c607: mov rax, qword ptr [rbp - 0x78]
    rax = v7017;

    // 0x142a2c610: mov rax, qword ptr [rbp - 0x68]
    rax = v7085;

    // 0x142a2c619: seta al
    rax = t75;

    // 0x142a2c61c: add r15d, r14d
    r15 = t76;

    // 0x142a2c61f: neg r15d
    r15 = t77;

    // 0x142a2c629: sete cl
    rcx = t78;

    // 0x142a2c62c: mov rsi, r10
    rsi = v7303;

    // 0x142a2c62f: add sil, r9b
    rsi = t69;

    // 0x142a2c632: add sil, r8b
    rsi = t79;

    // 0x142a2c635: and r14b, cl
    r14 = t80;

    // 0x142a2c638: or r14b, al
    r14 = t81;

    // 0x142a2c63b: add r14b, dl
    r14 = t82;

    // 0x142a2c63e: sub sil, r14b
    rsi = t83;

    // 0x142a2c64b: and rax, rdi
    rax = t84;

    // 0x142a2c64e: movzx ecx, sil
    rcx = t85;

    // 0x142a2c652: shl rcx, 0x38
    rcx = t86;

    // 0x142a2c656: or rax, rcx
    rax = t87;

    // 0x142a2c659: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3520;

    // 0x142a2c660: sub rcx, rax
    rcx = t88;

    // 0x142a2c663: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7536;

    // 0x142a2c668: add rcx, rax
    rcx = t89;

    // 0x142a2c673: mov rax, qword ptr [rbp - 0x98]
    rax = v2922;

    // 0x142a2c67a: mov r10, qword ptr [rbp - 0x18]
    r10 = v6186;

    // 0x142a2c67e: or rax, r10
    rax = v7569;

    // 0x142a2c681: mov r14, qword ptr [rbp - 0x28]
    r14 = v6011;

    // 0x142a2c685: or rax, r14
    rax = v7578;

    // 0x142a2c688: or rax, rbx
    rax = v7054;

    // 0x142a2c68b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5872;

    // 0x142a2c692: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4920;

    // 0x142a2c699: add rdx, rcx
    rdx = v7596;

    // 0x142a2c6a7: add rdx, qword ptr [rbp - 0xf0]
    rdx = v5283;

    // 0x142a2c6b8: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5621;

    // 0x142a2c6bf: mov rax, r15
    rax = v7639;

    // 0x142a2c6e2: sub rdi, rcx
    rdi = v7649;

    // 0x142a2c6e8: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3533;

    // 0x142a2c6ef: imul rdx, rsi
    rdx = t90;

    // 0x142a2c6f3: add rsi, rdi
    rsi = v7674;

    // 0x142a2c6f6: add rdx, rdi
    rdx = v7676;

    // 0x142a2c6f9: add rax, rcx
    rax = v7637;

    // 0x142a2c6fc: mov rcx, r10
    rcx = v7569;

    // 0x142a2c6ff: or rcx, qword ptr [rbp - 0x30]
    rcx = v5831;

    // 0x142a2c703: or rcx, r14
    rcx = v7706;

    // 0x142a2c706: imul rcx, rsi
    rcx = v7680;

    // 0x142a2c70a: sub rdx, rcx
    rdx = t91;

    // 0x142a2c70d: sub rsi, rcx
    rsi = t92;

    // 0x142a2c710: add rax, rcx
    rax = v7720;

    // 0x142a2c713: mov r13, qword ptr [rbp - 0x38]
    r13 = v6337;

    // 0x142a2c71b: sub rsi, rdx
    rsi = v7732;

    // 0x142a2c71e: add rax, rdx
    rax = v7740;

    // 0x142a2c721: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6707;

    // 0x142a2c72c: add rax, rsi
    rax = v7762;

    // 0x142a2c741: mov rax, qword ptr [rbp - 0x160]
    rax = v3585;

    // 0x142a2c748: sub rax, rdi
    rax = v7799;

    // 0x142a2c750: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3572;

    // 0x142a2c757: sbb rsi, r8
    rsi = v7811;

    // 0x142a2c75a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2820;

    // 0x142a2c768: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3641;

    // 0x142a2c775: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2850;

    // 0x142a2c784: or rdx, rcx
    rdx = v7859;

    // 0x142a2c787: mov cl, byte ptr [rbp - 0x10]
    rcx = t93;

    // 0x142a2c78a: and cl, byte ptr [rbp - 1]
    rcx = t94;

    // 0x142a2c78d: and cl, byte ptr [rbp - 2]
    rcx = t95;

    // 0x142a2c790: movzx ecx, cl
    rcx = t96;

    // 0x142a2c795: or rcx, rdx
    rcx = v7866;

    // 0x142a2c79f: or rdx, rsi
    rdx = v7907;

    // 0x142a2c7a2: add rax, rdi
    rax = v7797;

    // 0x142a2c7c2: mov r8, qword ptr [rbp - 0x58]
    r8 = v2792;

    // 0x142a2c7c9: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3598;

    // 0x142a2c7d0: sub rdx, rax
    rdx = t97;

    // 0x142a2c7dd: add rdx, rcx
    rdx = t98;

    // 0x142a2c7e0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6802;

    // 0x142a2c7e8: add rax, rsi
    rax = v7965;

    // 0x142a2c7eb: mov rdi, rsi
    rdi = v7994;

    // 0x142a2c7ee: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4494;

    // 0x142a2c7fb: sub rdx, rdi
    rdx = v7984;

    // 0x142a2c802: sub rdx, rsi
    rdx = v8026;

    // 0x142a2c80d: add rsi, rax
    rsi = v7998;

    // 0x142a2c81d: add rax, rdx
    rax = v8046;

    // 0x142a2c835: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3217;

    // 0x142a2c83f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3453;

    // 0x142a2c857: mov rbx, r15
    rbx = v7639;

    // 0x142a2c85e: sub rcx, rdx
    rcx = v8098;

    // 0x142a2c861: mov rdi, rcx
    rdi = v8126;

    // 0x142a2c871: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6159;

    // 0x142a2c87b: mov rsi, rcx
    rsi = v8138;

    // 0x142a2c882: sub rdi, rdx
    rdi = v8148;

    // 0x142a2c885: sub rdi, rsi
    rdi = v8162;

    // 0x142a2c888: mov r8, rdi
    r8 = v8170;

    // 0x142a2c898: mov r8, qword ptr [rbp - 0x40]
    r8 = v3018;

    // 0x142a2c89f: add rax, rdx
    rax = v8192;

    // 0x142a2c8a2: sub rcx, rsi
    rcx = v8138;

    // 0x142a2c8a5: add rax, rsi
    rax = v8200;

    // 0x142a2c8ac: sub rcx, rdi
    rcx = v8208;

    // 0x142a2c8af: add rax, rdi
    rax = v8216;

    // 0x142a2c8c3: add rdx, rcx
    rdx = v8246;

    // 0x142a2c8ce: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6040;

    // 0x142a2c8e9: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6579;

    // 0x142a2c8f0: sub rcx, r8
    rcx = t99;

    // 0x142a2c8f3: sub rcx, rax
    rcx = v8303;

    // 0x142a2c8f6: mov rdx, rcx
    rdx = v8311;

    // 0x142a2c903: add rcx, rdx
    rcx = t100;

    // 0x142a2c906: mov rdx, r9
    rdx = v8106;

    // 0x142a2c90c: add rdx, rax
    rdx = v8333;

    // 0x142a2c920: add rax, rcx
    rax = v8351;

    // 0x142a2c92b: mov r9, r15
    r9 = v7639;

    // 0x142a2c92e: mov rax, rbx
    rax = v8120;

    // 0x142a2c949: add rcx, r9
    rcx = v8392;

    // 0x142a2c94c: imul rcx, qword ptr [rbp - 0x30]
    rcx = v8394;

    // 0x142a2c966: sub r9, rsi
    r9 = v8406;

    // 0x142a2c988: sub r9, rdi
    r9 = v8422;

    // 0x142a2c992: sub r9, r10
    r9 = v8450;

    // 0x142a2c99c: add rax, r8
    rax = v8190;

    // 0x142a2c9a2: add rax, rsi
    rax = v8498;

    // 0x142a2c9a5: add rax, rdi
    rax = v8506;

    // 0x142a2c9a8: add rax, r10
    rax = v8514;

    // 0x142a2c9ab: add rax, r9
    rax = v8522;

    // 0x142a2c9c6: pop rbp
    rbp = v2057;

    // 0x1403b1a25: mov rsp, r12
    rsp = v7376;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7391;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7404;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7417;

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
    r9 = v7548;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7618;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7776;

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
    rdx = v8068;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b1a35: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t101;
    *(uint8_t*)0x7fff001fee4e = t102;
    *(uint8_t*)0x7fff001fee4d = t103;
    *(uint8_t*)0x7fff001fee4c = t104;
    *(uint8_t*)0x7fff001fee4b = t105;
    *(uint8_t*)0x7fff001fee4a = t106;
    *(uint8_t*)0x7fff001fee49 = t107;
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
    *(uint8_t*)0x7fff001fee77 = t108;
    *(uint8_t*)0x7fff001fee76 = t109;
    *(uint8_t*)0x7fff001fee75 = t110;
    *(uint8_t*)0x7fff001fee74 = t111;
    *(uint8_t*)0x7fff001fee73 = t112;
    *(uint8_t*)0x7fff001fee72 = t113;
    *(uint8_t*)0x7fff001fee71 = t114;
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
    *(uint8_t*)0x7fff001fee97 = t115;
    *(uint8_t*)0x7fff001fee96 = t116;
    *(uint8_t*)0x7fff001fee95 = t117;
    *(uint8_t*)0x7fff001fee94 = t118;
    *(uint8_t*)0x7fff001fee93 = t119;
    *(uint8_t*)0x7fff001fee92 = t120;
    *(uint8_t*)0x7fff001fee91 = t121;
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
    *(uint8_t*)0x7fff001feecf = t122;
    *(uint8_t*)0x7fff001feece = t123;
    *(uint8_t*)0x7fff001feecd = t124;
    *(uint8_t*)0x7fff001feecc = t125;
    *(uint8_t*)0x7fff001feecb = t126;
    *(uint8_t*)0x7fff001feeca = t127;
    *(uint8_t*)0x7fff001feec9 = t128;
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
    *(uint8_t*)0x7fff001fee27 = t129;
    *(uint8_t*)0x7fff001fee26 = t130;
    *(uint8_t*)0x7fff001fee25 = t131;
    *(uint8_t*)0x7fff001fee24 = t132;
    *(uint8_t*)0x7fff001fee23 = t133;
    *(uint8_t*)0x7fff001fee22 = t134;
    *(uint8_t*)0x7fff001fee21 = t135;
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
    *(uint8_t*)0x7fff001fef2f = t136;
    *(uint8_t*)0x7fff001fef2e = t137;
    *(uint8_t*)0x7fff001fef2d = t138;
    *(uint8_t*)0x7fff001fef2c = t139;
    *(uint8_t*)0x7fff001fef2b = t140;
    *(uint8_t*)0x7fff001fef2a = t141;
    *(uint8_t*)0x7fff001fef29 = t142;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t143;
    *(uint8_t*)0x7fff001fef3e = t144;
    *(uint8_t*)0x7fff001fef3d = t145;
    *(uint8_t*)0x7fff001fef3c = t146;
    *(uint8_t*)0x7fff001fef3b = t147;
    *(uint8_t*)0x7fff001fef3a = t148;
    *(uint8_t*)0x7fff001fef39 = t149;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t150;
    *(uint8_t*)0x7fff001fef46 = t151;
    *(uint8_t*)0x7fff001fef45 = t152;
    *(uint8_t*)0x7fff001fef44 = t153;
    *(uint8_t*)0x7fff001fef43 = t154;
    *(uint8_t*)0x7fff001fef42 = t155;
    *(uint8_t*)0x7fff001fef41 = t156;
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
    *(uint8_t*)0x7fff001fef67 = t157;
    *(uint8_t*)0x7fff001fef66 = t158;
    *(uint8_t*)0x7fff001fef65 = t159;
    *(uint8_t*)0x7fff001fef64 = t160;
    *(uint8_t*)0x7fff001fef63 = t161;
    *(uint8_t*)0x7fff001fef62 = t162;
    *(uint8_t*)0x7fff001fef61 = t163;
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
    *(uint8_t*)0x7fff001fef97 = t164;
    *(uint8_t*)0x7fff001fef96 = t165;
    *(uint8_t*)0x7fff001fef95 = t166;
    *(uint8_t*)0x7fff001fef94 = t167;
    *(uint8_t*)0x7fff001fef93 = t168;
    *(uint8_t*)0x7fff001fef92 = t169;
    *(uint8_t*)0x7fff001fef91 = t170;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t171;
    *(uint8_t*)0x7fff001fef9e = t172;
    *(uint8_t*)0x7fff001fef9d = t173;
    *(uint8_t*)0x7fff001fef9c = t174;
    *(uint8_t*)0x7fff001fef9b = t175;
    *(uint8_t*)0x7fff001fef9a = t176;
    *(uint8_t*)0x7fff001fef99 = t177;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t178;
    *(uint8_t*)0x7fff001fefb6 = t179;
    *(uint8_t*)0x7fff001fefb5 = t180;
    *(uint8_t*)0x7fff001fefb4 = t181;
    *(uint8_t*)0x7fff001fefb3 = t182;
    *(uint8_t*)0x7fff001fefb2 = t183;
    *(uint8_t*)0x7fff001fefb1 = t184;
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

    // 0x1403a5a95: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b21a8a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b21a9b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a2b731: push rbp
    *(uint8_t*)0x7fff001fee37 = t157;
    *(uint8_t*)0x7fff001fee36 = t158;
    *(uint8_t*)0x7fff001fee35 = t159;
    *(uint8_t*)0x7fff001fee34 = t160;
    *(uint8_t*)0x7fff001fee33 = t161;
    *(uint8_t*)0x7fff001fee32 = t162;
    *(uint8_t*)0x7fff001fee31 = t163;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a2b75d: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe646c52d0a191049;

    // 0x142a2b763: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2820;

    // 0x142a2b776: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe646c52d0a19104a;

    // 0x142a2b77f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2850;

    // 0x142a2b78f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x81e3e92807eff9e;

    // 0x142a2b795: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x142a2b7a4: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x142a2b7b5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x81e3e92807eff9d;

    // 0x142a2b7c0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2922;

    // 0x142a2b801: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x9c;
    *(uint8_t*)0x7fff001fedde = 0x17;
    *(uint8_t*)0x7fff001feddd = 0x11;
    *(uint8_t*)0x7fff001feddc = 0x48;
    *(uint8_t*)0x7fff001feddb = 0x81;
    *(uint8_t*)0x7fff001fedda = 0x80;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x142a2b811: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3020;

    // 0x142a2b83f: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v3018;

    // 0x142a2b8be: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xff;
    *(uint8_t*)0x7fff001feda6 = 0xff;
    *(uint8_t*)0x7fff001feda5 = 0xff;
    *(uint8_t*)0x7fff001feda4 = 0xfe;
    *(uint8_t*)0x7fff001feda3 = 0xbf;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xc2;
    *(uint64_t*)0x7fff001feda0 = v3217;

    // 0x142a2b8dc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2b8e5: mov dword ptr [rbp - 0x7c], ebx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x142a2b91a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3211;

    // 0x142a2b92b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2b932: mov dword ptr [rbp - 0x80], r10d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x1;
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x142a2b975: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2b982: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x4f;
    *(uint8_t*)0x7fff001fed96 = 0x9c;
    *(uint8_t*)0x7fff001fed95 = 0x69;
    *(uint8_t*)0x7fff001fed94 = 0xea;
    *(uint8_t*)0x7fff001fed93 = 0xb4;
    *(uint8_t*)0x7fff001fed92 = 0x27;
    *(uint8_t*)0x7fff001fed91 = 0xbb;
    *(uint64_t*)0x7fff001fed90 = v3453;

    // 0x142a2b98d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t185;
    *(uint8_t*)0x7fff001fedc6 = t186;
    *(uint8_t*)0x7fff001fedc5 = t187;
    *(uint8_t*)0x7fff001fedc4 = t188;
    *(uint8_t*)0x7fff001fedc3 = t189;
    *(uint8_t*)0x7fff001fedc2 = t190;
    *(uint8_t*)0x7fff001fedc1 = t191;
    *(uint64_t*)0x7fff001fedc0 = v3466;

    // 0x142a2b995: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t192;
    *(uint8_t*)0x7fff001fedbe = t193;
    *(uint8_t*)0x7fff001fedbd = t194;
    *(uint8_t*)0x7fff001fedbc = t195;
    *(uint8_t*)0x7fff001fedbb = t196;
    *(uint8_t*)0x7fff001fedba = t197;
    *(uint8_t*)0x7fff001fedb9 = t198;
    *(uint64_t*)0x7fff001fedb8 = v3479;

    // 0x142a2b99d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t199;
    *(uint8_t*)0x7fff001fed06 = t200;
    *(uint8_t*)0x7fff001fed05 = t201;
    *(uint8_t*)0x7fff001fed04 = t202;
    *(uint8_t*)0x7fff001fed03 = t203;
    *(uint8_t*)0x7fff001fed02 = t204;
    *(uint8_t*)0x7fff001fed01 = t205;
    *(uint64_t*)0x7fff001fed00 = v3492;

    // 0x142a2b9ab: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t206;
    *(uint8_t*)0x7fff001fee16 = t207;
    *(uint8_t*)0x7fff001fee15 = t208;
    *(uint8_t*)0x7fff001fee14 = t209;
    *(uint8_t*)0x7fff001fee13 = t210;
    *(uint8_t*)0x7fff001fee12 = t211;
    *(uint8_t*)0x7fff001fee11 = t212;
    *(uint64_t*)0x7fff001fee10 = v3505;

    // 0x142a2b9bd: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t213;
    *(uint8_t*)0x7fff001fecee = t214;
    *(uint8_t*)0x7fff001feced = t215;
    *(uint8_t*)0x7fff001fecec = t216;
    *(uint8_t*)0x7fff001feceb = t217;
    *(uint8_t*)0x7fff001fecea = t218;
    *(uint8_t*)0x7fff001fece9 = t219;
    *(uint64_t*)0x7fff001fece8 = v3520;

    // 0x142a2b9cb: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t220;
    *(uint8_t*)0x7fff001fece6 = t221;
    *(uint8_t*)0x7fff001fece5 = t222;
    *(uint8_t*)0x7fff001fece4 = t223;
    *(uint8_t*)0x7fff001fece3 = t224;
    *(uint8_t*)0x7fff001fece2 = t225;
    *(uint8_t*)0x7fff001fece1 = t226;
    *(uint64_t*)0x7fff001fece0 = v3533;

    // 0x142a2b9d9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t227;
    *(uint8_t*)0x7fff001fede6 = t228;
    *(uint8_t*)0x7fff001fede5 = t229;
    *(uint8_t*)0x7fff001fede4 = t230;
    *(uint8_t*)0x7fff001fede3 = t231;
    *(uint8_t*)0x7fff001fede2 = t232;
    *(uint8_t*)0x7fff001fede1 = t233;
    *(uint64_t*)0x7fff001fede0 = v3546;

    // 0x142a2b9e4: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t234;
    *(uint8_t*)0x7fff001fecfe = t235;
    *(uint8_t*)0x7fff001fecfd = t236;
    *(uint8_t*)0x7fff001fecfc = t237;
    *(uint8_t*)0x7fff001fecfb = t238;
    *(uint8_t*)0x7fff001fecfa = t239;
    *(uint8_t*)0x7fff001fecf9 = t240;
    *(uint64_t*)0x7fff001fecf8 = v3559;

    // 0x142a2b9f2: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3572;

    // 0x142a2ba00: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3585;

    // 0x142a2ba0e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t241;
    *(uint8_t*)0x7fff001fecc6 = t242;
    *(uint8_t*)0x7fff001fecc5 = t243;
    *(uint8_t*)0x7fff001fecc4 = t244;
    *(uint8_t*)0x7fff001fecc3 = t245;
    *(uint8_t*)0x7fff001fecc2 = t246;
    *(uint8_t*)0x7fff001fecc1 = t247;
    *(uint64_t*)0x7fff001fecc0 = v3598;

    // 0x142a2ba24: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3613;

    // 0x142a2ba2f: mov qword ptr [r12 + rbx], r13
    *(uint64_t*)0x7fff001feca0 = v3279;

    // 0x142a2ba3b: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3641;

    // 0x142a2bbc7: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4088;

    // 0x142a2bbdc: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xeb;
    *(uint8_t*)0x7fff001fed0e = 0x2a;
    *(uint8_t*)0x7fff001fed0d = 0x10;
    *(uint8_t*)0x7fff001fed0c = 0x3c;
    *(uint8_t*)0x7fff001fed0b = 0x69;
    *(uint8_t*)0x7fff001fed0a = 0xdd;
    *(uint8_t*)0x7fff001fed09 = 0xfc;
    *(uint64_t*)0x7fff001fed08 = v4117;

    // 0x142a2bc39: movdqu xmmword ptr [r8 + rbx], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x142a2bca7: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3674;

    // 0x142a2bd09: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4477;

    // 0x142a2bd18: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4494;

    // 0x142a2bd27: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v4511;

    // 0x142a2bd98: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4618;

    // 0x142a2bdf5: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2bdfd: cmp rdx, r9
    *(bytes<0>*)<sym> = v4729;

    // 0x142a2be71: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xfe;
    *(uint8_t*)0x7fff001fed2b = 0xbf;
    *(uint8_t*)0x7fff001fed2a = 0xee;
    *(uint8_t*)0x7fff001fed29 = 0xeb;
    *(uint64_t*)0x7fff001fed28 = v4920;

    // 0x142a2bf36: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2bf4b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x3b;
    *(uint8_t*)0x7fff001fed36 = 0x2b;
    *(uint8_t*)0x7fff001fed35 = 0xad;
    *(uint8_t*)0x7fff001fed34 = 0x17;
    *(uint8_t*)0x7fff001fed33 = 0xa8;
    *(uint8_t*)0x7fff001fed32 = 0x77;
    *(uint8_t*)0x7fff001fed31 = 0x8a;
    *(uint64_t*)0x7fff001fed30 = v5181;

    // 0x142a2bfae: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x3b;
    *(uint8_t*)0x7fff001fed46 = 0x2b;
    *(uint8_t*)0x7fff001fed45 = 0xad;
    *(uint8_t*)0x7fff001fed44 = 0x18;
    *(uint8_t*)0x7fff001fed43 = 0xe8;
    *(uint8_t*)0x7fff001fed42 = 0x88;
    *(uint8_t*)0x7fff001fed41 = 0x9e;
    *(uint64_t*)0x7fff001fed40 = v5283;

    // 0x142a2c03b: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x3b;
    *(uint8_t*)0x7fff001fed56 = 0x2b;
    *(uint8_t*)0x7fff001fed55 = 0xad;
    *(uint8_t*)0x7fff001fed54 = 0x18;
    *(uint8_t*)0x7fff001fed53 = 0xe8;
    *(uint8_t*)0x7fff001fed52 = 0x88;
    *(uint8_t*)0x7fff001fed51 = 0x9e;
    *(uint64_t*)0x7fff001fed50 = v5453;

    // 0x142a2c08c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1814bbb9bdda480d;

    // 0x142a2c154: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5621;

    // 0x142a2c18e: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5831;

    // 0x142a2c199: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5844;

    // 0x142a2c1e4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfc9dfbe4ad428128;

    // 0x142a2c1fb: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5872;

    // 0x142a2c220: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6011;

    // 0x142a2c22e: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xeb;
    *(uint8_t*)0x7fff001fed3e = 0x6c;
    *(uint8_t*)0x7fff001fed3d = 0x77;
    *(uint8_t*)0x7fff001fed3c = 0xae;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0xa2;
    *(uint8_t*)0x7fff001fed39 = 0xef;
    *(uint64_t*)0x7fff001fed38 = v6040;

    // 0x142a2c28f: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x24;
    *(uint8_t*)0x7fff001fed4e = 0xd0;
    *(uint8_t*)0x7fff001fed4d = 0x51;
    *(uint8_t*)0x7fff001fed4c = 0x71;
    *(uint8_t*)0x7fff001fed4b = 0x9b;
    *(uint8_t*)0x7fff001fed4a = 0x82;
    *(uint8_t*)0x7fff001fed49 = 0xe2;
    *(uint64_t*)0x7fff001fed48 = v6159;

    // 0x142a2c29f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6186;

    // 0x142a2c321: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6337;

    // 0x142a2c336: cmp r11, rcx
    *(bytes<0>*)<sym> = t248;

    // 0x142a2c376: cmp r13, rcx
    *(bytes<0>*)<sym> = t249;

    // 0x142a2c37d: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = t250;
    *(uint8_t*)0x7fff001fee2e = t250;

    // 0x142a2c3ba: cmp r13, rcx
    *(bytes<0>*)<sym> = t251;

    // 0x142a2c3c1: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = t252;
    *(uint8_t*)0x7fff001fee2f = t252;

    // 0x142a2c3f4: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t253;
    *(uint8_t*)0x7fff001fed66 = t254;
    *(uint8_t*)0x7fff001fed65 = t255;
    *(uint8_t*)0x7fff001fed64 = t256;
    *(uint8_t*)0x7fff001fed63 = t257;
    *(uint8_t*)0x7fff001fed62 = t258;
    *(uint8_t*)0x7fff001fed61 = t259;
    *(uint64_t*)0x7fff001fed60 = v6579;

    // 0x142a2c43c: movzx ecx, r14b
    *(bytes<0>*)<sym> = t260;
    *(bytes<0>*)<sym> = t261;

    // 0x142a2c44a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6707;

    // 0x142a2c454: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xcf;
    *(uint8_t*)0x7fff001fee16 = 0xdf;
    *(uint8_t*)0x7fff001fee15 = 0xaf;
    *(uint8_t*)0x7fff001fee14 = 0x8d;
    *(uint8_t*)0x7fff001fee13 = 0x8b;
    *(uint8_t*)0x7fff001fee12 = 0x14;
    *(uint8_t*)0x7fff001fee11 = 0xcc;
    *(uint64_t*)0x7fff001fee10 = v6731;

    // 0x142a2c471: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6773;

    // 0x142a2c48f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6802;

    // 0x142a2c4d7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t262;
    *(uint8_t*)0x7fff001fedc6 = t263;
    *(uint8_t*)0x7fff001fedc5 = t264;
    *(uint8_t*)0x7fff001fedc4 = t265;
    *(uint8_t*)0x7fff001fedc3 = t266;
    *(uint8_t*)0x7fff001fedc2 = t267;
    *(uint8_t*)0x7fff001fedc1 = t268;
    *(uint64_t*)0x7fff001fedc0 = v6919;

    // 0x142a2c504: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6917;

    // 0x142a2c512: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x3b;
    *(uint8_t*)0x7fff001fedbe = 0x2b;
    *(uint8_t*)0x7fff001fedbd = 0xad;
    *(uint8_t*)0x7fff001fedbc = 0x18;
    *(uint8_t*)0x7fff001fedbb = 0xe8;
    *(uint8_t*)0x7fff001fedba = 0x88;
    *(uint8_t*)0x7fff001fedb9 = 0x9e;
    *(uint64_t*)0x7fff001fedb8 = v7017;

    // 0x142a2c52e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7063;

    // 0x142a2c53d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t269;
    *(uint8_t*)0x7fff001fedce = t270;
    *(uint8_t*)0x7fff001fedcd = t271;
    *(uint8_t*)0x7fff001fedcc = t272;
    *(uint8_t*)0x7fff001fedcb = t273;
    *(uint8_t*)0x7fff001fedca = t274;
    *(uint8_t*)0x7fff001fedc9 = t275;
    *(uint64_t*)0x7fff001fedc8 = v7085;

    // 0x142a2c54b: or eax, r9d
    *(bytes<0>*)<sym> = t276;

    // 0x142a2c54e: lea edi, [r10 + r9]
    *(bytes<0>*)<sym> = t276;

    // 0x142a2c562: and ecx, r13d
    *(bytes<0>*)<sym> = t277;

    // 0x142a2c57c: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t278;

    // 0x142a2c580: or r15d, eax
    *(bytes<0>*)<sym> = t278;

    // 0x142a2c586: cmp r14d, ecx
    *(bytes<0>*)<sym> = t279;

    // 0x142a2c590: cmp edi, ecx
    *(bytes<0>*)<sym> = t279;

    // 0x142a2c5ab: mov qword ptr [r12 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x3b;
    *(uint8_t*)0x7fff001ff00e = 0x2b;
    *(uint8_t*)0x7fff001ff00d = 0xad;
    *(uint8_t*)0x7fff001ff00c = 0x18;
    *(uint8_t*)0x7fff001ff00b = 0xe8;
    *(uint8_t*)0x7fff001ff00a = 0x88;
    *(uint8_t*)0x7fff001ff009 = 0x9e;
    *(uint64_t*)0x7fff001ff008 = v7231;

    // 0x142a2c5af: add edx, r8d
    *(bytes<0>*)<sym> = t280;

    // 0x142a2c5b4: and ecx, r13d
    *(bytes<0>*)<sym> = t281;

    // 0x142a2c5b7: sub edx, r15d
    *(bytes<0>*)<sym> = t282;

    // 0x142a2c5ba: sub edx, r14d
    *(bytes<0>*)<sym> = t283;

    // 0x142a2c5bd: and r13d, edx
    *(bytes<0>*)<sym> = t284;

    // 0x142a2c5d5: cmp esi, ecx
    *(bytes<0>*)<sym> = t285;

    // 0x142a2c5db: add eax, r8d
    *(bytes<0>*)<sym> = t286;

    // 0x142a2c5de: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t287;

    // 0x142a2c5ec: cmp r13d, ecx
    *(bytes<0>*)<sym> = t288;

    // 0x142a2c5fa: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xcf;
    *(uint8_t*)0x7fff001fee46 = 0xdf;
    *(uint8_t*)0x7fff001fee45 = 0xaf;
    *(uint8_t*)0x7fff001fee44 = 0x8d;
    *(uint8_t*)0x7fff001fee43 = 0x8b;
    *(uint8_t*)0x7fff001fee42 = 0x14;
    *(uint8_t*)0x7fff001fee41 = 0xcc;
    *(uint64_t*)0x7fff001fee40 = v7378;

    // 0x142a2c602: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t289;
    *(uint8_t*)0x7fff001fee4e = t290;
    *(uint8_t*)0x7fff001fee4d = t291;
    *(uint8_t*)0x7fff001fee4c = t292;
    *(uint8_t*)0x7fff001fee4b = t293;
    *(uint8_t*)0x7fff001fee4a = t294;
    *(uint8_t*)0x7fff001fee49 = t295;
    *(uint64_t*)0x7fff001fee48 = v7391;

    // 0x142a2c60b: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x3b;
    *(uint8_t*)0x7fff001fee76 = 0x2b;
    *(uint8_t*)0x7fff001fee75 = 0xad;
    *(uint8_t*)0x7fff001fee74 = 0x18;
    *(uint8_t*)0x7fff001fee73 = 0xe8;
    *(uint8_t*)0x7fff001fee72 = 0x88;
    *(uint8_t*)0x7fff001fee71 = 0x9e;
    *(uint64_t*)0x7fff001fee70 = v7404;

    // 0x142a2c614: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t296;
    *(uint8_t*)0x7fff001fee96 = t297;
    *(uint8_t*)0x7fff001fee95 = t298;
    *(uint8_t*)0x7fff001fee94 = t299;
    *(uint8_t*)0x7fff001fee93 = t300;
    *(uint8_t*)0x7fff001fee92 = t301;
    *(uint8_t*)0x7fff001fee91 = t302;
    *(uint64_t*)0x7fff001fee90 = v7417;

    // 0x142a2c61c: add r15d, r14d
    *(bytes<0>*)<sym> = t303;

    // 0x142a2c61f: neg r15d
    *(bytes<0>*)<sym> = t304;

    // 0x142a2c622: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = t305;

    // 0x142a2c64e: movzx ecx, sil
    *(bytes<0>*)<sym> = t306;
    *(bytes<0>*)<sym> = t307;

    // 0x142a2c66b: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v7548;

    // 0x142a2c6ae: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x3b;
    *(uint8_t*)0x7fff001fef36 = 0x2b;
    *(uint8_t*)0x7fff001fef35 = 0xad;
    *(uint8_t*)0x7fff001fef34 = 0x18;
    *(uint8_t*)0x7fff001fef33 = 0xe8;
    *(uint8_t*)0x7fff001fef32 = 0x88;
    *(uint8_t*)0x7fff001fef31 = 0x9e;
    *(uint64_t*)0x7fff001fef30 = v7618;

    // 0x142a2c72f: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
    *(uint64_t*)0x7fff001fef60 = v7776;

    // 0x142a2c790: movzx ecx, cl
    *(bytes<0>*)<sym> = t322;
    *(bytes<0>*)<sym> = t323;

    // 0x142a2c7a8: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7931;

    // 0x142a2c7b0: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7923;

    // 0x142a2c820: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8068;

    // 0x142a2c8c6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x75;
    *(uint8_t*)0x7fff001fefde = 0xda;
    *(uint8_t*)0x7fff001fefdd = 0x3e;
    *(uint8_t*)0x7fff001fefdc = 0x8c;
    *(uint8_t*)0x7fff001fefdb = 0x8;
    *(uint8_t*)0x7fff001fefda = 0xeb;
    *(uint8_t*)0x7fff001fefd9 = 0x4c;
    *(uint64_t*)0x7fff001fefd8 = v8258;

    // 0x142a2c923: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x42;
    *(uint8_t*)0x7fff001fefe1 = 0x40;
    *(uint64_t*)0x7fff001fefe0 = v8363;

    // 0x1403b1a28: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x1403b1a2d;

    // 0x1403b1a35: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x1403b1a39;

    // 0x3b2bad18e888e32f: add byte ptr [rax], al
    *(uint8_t*)0x3b2bad18e8889e5f = 0xf7;
```
