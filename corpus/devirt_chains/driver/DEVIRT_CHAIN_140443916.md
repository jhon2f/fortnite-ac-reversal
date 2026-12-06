# Devirtualized pseudocode — chain driver_140443916

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140443916` |
| seed | `0x1135b44155f9cdc4` |
| insns_emulated | `1354` |
| expected_insns | `1210` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1212 |
| raw mem_writes | 1398 |
| stmts after lifting | 2610 |
| constant-only writes before fold | 1807 |
| constant-only writes after fold  | 1807 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 1134 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3288 ^ v3286)
    t2 = (v3290 * v3286)
    t3 = (v3301 >> 0x3c)
    t4 = (v3310 >> 0x20)
    t5 = (v3312 >> (zext<64>(extract<7:0>(v3303)) & 0x3f))
    t6 = (v3328 ^ v3326)
    t7 = (v3330 * v3326)
    t8 = (v3341 >> 0x3c)
    t9 = (v3350 >> 0x20)
   t10 = (v3352 >> (zext<64>(extract<7:0>(v3343)) & 0x3f))
   t11 = (v3319 ^ v3297)
   t12 = (v3366 * v3286)
   t13 = (v3359 ^ v3337)
   t14 = (v3377 * v3326)
   t15 = (v3384 ^ v3373)
   t16 = (v3395 ^ v3388)
   t17 = (v3417 ^ v3404)
   t18 = (v3419 * v3404)
   t19 = (v3430 >> 0x3c)
   t20 = (v3439 >> 0x20)
   t21 = (v3441 >> (zext<64>(extract<7:0>(v3432)) & 0x3f))
   t22 = (v3448 ^ v3426)
   t23 = (v3455 * v3404)
   t24 = (v3462 ^ v3373)
   t25 = (v3484 ^ v3466)
   t26 = (v3495 ^ v3493)
   t27 = (v3497 * v3493)
   t28 = (v3508 >> 0x3c)
   t29 = (v3517 >> 0x20)
   t30 = (v3519 >> (zext<64>(extract<7:0>(v3510)) & 0x3f))
   t31 = (v3486 | v3397)
   t32 = (v3526 ^ v3504)
   t33 = (v3540 * v3493)
   t34 = (v3547 ^ v3373)
   t35 = (v3558 ^ v3551)
   t36 = (v3560 | v3533)
   t37 = concat(0x0, ((v3612 == 1) ? 0x1 : 0x0))
   t38 = (v3753 + v3734)
   t39 = (v6029 ^ v6025)
   t40 = (v6031 * v6025)
   t41 = (v6042 >> 0x3c)
   t42 = (v6051 >> 0x20)
   t43 = (v6053 >> (zext<64>(extract<7:0>(v6044)) & 0x3f))
   t44 = (v6060 ^ v6038)
   t45 = (v6085 * v6025)
   t46 = (v6092 ^ v3373)
   t47 = (v6150 + v6142)
   t48 = (v6299 ^ v6297)
   t49 = (v6301 * v6297)
   t50 = (v6312 >> 0x3c)
   t51 = (v6321 >> 0x20)
   t52 = (v6323 >> (zext<64>(extract<7:0>(v6314)) & 0x3f))
   t53 = (v6330 ^ v6308)
   t54 = (v6347 * v6297)
   t55 = (v6360 ^ v6358)
   t56 = (v6362 * v6358)
   t57 = (v6373 >> 0x3c)
   t58 = (v6382 >> 0x20)
   t59 = (v6384 >> (zext<64>(extract<7:0>(v6375)) & 0x3f))
   t60 = (v6391 ^ v6369)
   t61 = (v6398 * v6358)
   t62 = (v6405 ^ v6354)
   t63 = (v6416 ^ v6409)
   t64 = (v6427 ^ v6425)
   t65 = (v6429 * v6425)
   t66 = (v6440 >> 0x3c)
   t67 = (v6449 >> 0x20)
   t68 = (v6451 >> (zext<64>(extract<7:0>(v6442)) & 0x3f))
   t69 = (v6458 ^ v6436)
   t70 = (v6465 * v6425)
   t71 = (v6472 ^ v6354)
   t72 = (v6483 ^ v6476)
   t73 = (v6494 ^ v6492)
   t74 = (v6496 * v6492)
   t75 = (v6507 >> 0x3c)
   t76 = (v6503 >> 0x20)
   t77 = (v6518 >> (zext<64>(extract<7:0>(v6511)) & 0x3f))
   t78 = (v6485 | v6418)
   t79 = (v6525 ^ v6509)
   t80 = (v6539 * v6492)
   t81 = (v6546 ^ v6354)
   t82 = (v6557 ^ v6550)
   t83 = (v6559 | v6532)
   t84 = concat(0x0, ((v6571 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v6583)
   t86 = (v7391 - v7389)
   t87 = (v7432 * v7434)
   t88 = (v8156 * v8158)
   t89 = (v8198 - v8202)
   t90 = (v8254 + v8204)
   t91 = (v8342 - v8202)
   t92 = (v8368 + v8360)
   t93 = (v8412 - v8416)
   t94 = (v8426 + v8418)
   t95 = (v8445 - v8416)
   t96 = (v8469 + v8461)
   t97 = (v8622 - v8620)
   t98 = (v8632 + v8624)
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
  t183 = extract<63:56>(v3284)
  t184 = extract<55:48>(v3284)
  t185 = extract<47:40>(v3284)
  t186 = extract<39:32>(v3284)
  t187 = extract<31:24>(v3284)
  t188 = extract<23:16>(v3284)
  t189 = extract<15:8>(v3284)
  t190 = extract<63:56>(v3373)
  t191 = extract<55:48>(v3373)
  t192 = extract<47:40>(v3373)
  t193 = extract<39:32>(v3373)
  t194 = extract<31:24>(v3373)
  t195 = extract<23:16>(v3373)
  t196 = extract<15:8>(v3373)
  t197 = extract<63:56>(v3755)
  t198 = extract<55:48>(v3755)
  t199 = extract<47:40>(v3755)
  t200 = extract<39:32>(v3755)
  t201 = extract<31:24>(v3755)
  t202 = extract<23:16>(v3755)
  t203 = extract<15:8>(v3755)
  t204 = extract<63:56>(v3787)
  t205 = extract<55:48>(v3787)
  t206 = extract<47:40>(v3787)
  t207 = extract<39:32>(v3787)
  t208 = extract<31:24>(v3787)
  t209 = extract<23:16>(v3787)
  t210 = extract<15:8>(v3787)
  t211 = extract<63:56>(v3800)
  t212 = extract<55:48>(v3800)
  t213 = extract<47:40>(v3800)
  t214 = extract<39:32>(v3800)
  t215 = extract<31:24>(v3800)
  t216 = extract<23:16>(v3800)
  t217 = extract<15:8>(v3800)
  t218 = extract<63:56>(v3826)
  t219 = extract<55:48>(v3826)
  t220 = extract<47:40>(v3826)
  t221 = extract<39:32>(v3826)
  t222 = extract<31:24>(v3826)
  t223 = extract<23:16>(v3826)
  t224 = extract<15:8>(v3826)
  t225 = extract<63:56>(v3839)
  t226 = extract<55:48>(v3839)
  t227 = extract<47:40>(v3839)
  t228 = extract<39:32>(v3839)
  t229 = extract<31:24>(v3839)
  t230 = extract<23:16>(v3839)
  t231 = extract<15:8>(v3839)
  t232 = extract<63:56>(v3852)
  t233 = extract<55:48>(v3852)
  t234 = extract<47:40>(v3852)
  t235 = extract<39:32>(v3852)
  t236 = extract<31:24>(v3852)
  t237 = extract<23:16>(v3852)
  t238 = extract<15:8>(v3852)
  t239 = extract<63:56>(v3865)
  t240 = extract<55:48>(v3865)
  t241 = extract<47:40>(v3865)
  t242 = extract<39:32>(v3865)
  t243 = extract<31:24>(v3865)
  t244 = extract<23:16>(v3865)
  t245 = extract<15:8>(v3865)
  t246 = extract<63:56>(v6096)
  t247 = extract<55:48>(v6096)
  t248 = extract<47:40>(v6096)
  t249 = extract<39:32>(v6096)
  t250 = extract<31:24>(v6096)
  t251 = extract<23:16>(v6096)
  t252 = extract<15:8>(v6096)
  t253 = extract<31:0>(v6581)
  t254 = extract<63:56>(v7444)
  t255 = extract<55:48>(v7444)
  t256 = extract<47:40>(v7444)
  t257 = extract<39:32>(v7444)
  t258 = extract<31:24>(v7444)
  t259 = extract<23:16>(v7444)
  t260 = extract<15:8>(v7444)
  t261 = extract<63:56>(v7659)
  t262 = extract<55:48>(v7659)
  t263 = extract<47:40>(v7659)
  t264 = extract<39:32>(v7659)
  t265 = extract<31:24>(v7659)
  t266 = extract<23:16>(v7659)
  t267 = extract<15:8>(v7659)
  t268 = extract<63:56>(v7993)
  t269 = extract<55:48>(v7993)
  t270 = extract<47:40>(v7993)
  t271 = extract<39:32>(v7993)
  t272 = extract<31:24>(v7993)
  t273 = extract<23:16>(v7993)
  t274 = extract<15:8>(v7993)
  t275 = extract<63:56>(v8168)
  t276 = extract<55:48>(v8168)
  t277 = extract<47:40>(v8168)
  t278 = extract<39:32>(v8168)
  t279 = extract<31:24>(v8168)
  t280 = extract<23:16>(v8168)
  t281 = extract<15:8>(v8168)
  t282 = extract<63:56>(v8382)
  t283 = extract<55:48>(v8382)
  t284 = extract<47:40>(v8382)
  t285 = extract<39:32>(v8382)
  t286 = extract<31:24>(v8382)
  t287 = extract<23:16>(v8382)
  t288 = extract<15:8>(v8382)
  t289 = extract<63:56>(v8491)
  t290 = extract<55:48>(v8491)
  t291 = extract<47:40>(v8491)
  t292 = extract<39:32>(v8491)
  t293 = extract<31:24>(v8491)
  t294 = extract<23:16>(v8491)
  t295 = extract<15:8>(v8491)
  t296 = extract<63:56>(v8973)
  t297 = extract<55:48>(v8973)
  t298 = extract<47:40>(v8973)
  t299 = extract<39:32>(v8973)
  t300 = extract<31:24>(v8973)
  t301 = extract<23:16>(v8973)
  t302 = extract<15:8>(v8973)
  t303 = extract<63:56>(v8949)
  t304 = extract<55:48>(v8949)
  t305 = extract<47:40>(v8949)
  t306 = extract<39:32>(v8949)
  t307 = extract<31:24>(v8949)
  t308 = extract<23:16>(v8949)
  t309 = extract<15:8>(v8949)
  t310 = extract<63:56>(v8971)
  t311 = extract<55:48>(v8971)
  t312 = extract<47:40>(v8971)
  t313 = extract<39:32>(v8971)
  t314 = extract<31:24>(v8971)
  t315 = extract<23:16>(v8971)
  t316 = extract<15:8>(v8971)
  t317 = extract<63:56>(v8957)
  t318 = extract<55:48>(v8957)
  t319 = extract<47:40>(v8957)
  t320 = extract<39:32>(v8957)
  t321 = extract<31:24>(v8957)
  t322 = extract<23:16>(v8957)
  t323 = extract<15:8>(v8957)
  t324 = extract<63:56>(v8989)
  t325 = extract<55:48>(v8989)
  t326 = extract<47:40>(v8989)
  t327 = extract<39:32>(v8989)
  t328 = extract<31:24>(v8989)
  t329 = extract<23:16>(v8989)
  t330 = extract<15:8>(v8989)
  t331 = extract<63:56>(v8987)
  t332 = extract<55:48>(v8987)
  t333 = extract<47:40>(v8987)
  t334 = extract<39:32>(v8987)
  t335 = extract<31:24>(v8987)
  t336 = extract<23:16>(v8987)
  t337 = extract<15:8>(v8987)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14284d66b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14109982c: mov rbp, rsp
    rbp = v2770;

    // 0x141099836: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14109983e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14109984d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141099867: mov r14, rax
    r14 = v2826;

    // 0x141099882: mov r10, rsi
    r10 = v2850;

    // 0x1410998a0: mov rbx, rax
    rbx = v2892;

    // 0x1410998a3: xor rbx, r11
    rbx = v2894;

    // 0x1410998aa: mov rcx, rbx
    rcx = v2905;

    // 0x1410998b1: mov rdi, rbx
    rdi = v2905;

    // 0x1410998b8: shr rdi, cl
    rdi = v2920;

    // 0x1410998d9: mov r11, rax
    r11 = v2892;

    // 0x1410998dc: xor r11, r10
    r11 = v2955;

    // 0x1410998e3: mov rcx, r11
    rcx = v2966;

    // 0x1410998ea: mov rdx, r11
    rdx = v2966;

    // 0x141099915: mov r11, rax
    r11 = v2892;

    // 0x14109991f: xor r11, rdi
    r11 = v3022;

    // 0x141099926: mov rcx, r11
    rcx = v3044;

    // 0x14109992d: mov rbx, r11
    rbx = v3044;

    // 0x141099954: or rcx, r10
    rcx = v3015;

    // 0x141099965: mov r11, rax
    r11 = v2892;

    // 0x141099968: xor r11, r10
    r11 = v3127;

    // 0x14109996f: mov rcx, r11
    rcx = v3138;

    // 0x141099976: mov rbx, r11
    rbx = v3138;

    // 0x1410999ac: mov rcx, r13
    rcx = v2792;

    // 0x1410999c2: imul r9, rax
    r9 = v2936;

    // 0x1410999df: mov r13, rax
    r13 = v3280;

    // 0x1410999e2: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1410999f4: mov r10, rax
    r10 = v3284;

    // 0x1410999f7: xor r10, r9
    r10 = t1;

    // 0x1410999fa: imul r10, r9
    r10 = t2;

    // 0x1410999fe: mov rcx, r10
    rcx = v3297;

    // 0x141099a01: shr rcx, 0x3c
    rcx = t3;

    // 0x141099a05: mov rdx, r10
    rdx = v3297;

    // 0x141099a08: shr rdx, 0x20
    rdx = t4;

    // 0x141099a0c: shr rdx, cl
    rdx = t5;

    // 0x141099a19: mov rbx, rax
    rbx = v3284;

    // 0x141099a1c: xor rbx, r11
    rbx = t6;

    // 0x141099a1f: imul rbx, r11
    rbx = t7;

    // 0x141099a23: mov rcx, rbx
    rcx = v3337;

    // 0x141099a26: shr rcx, 0x3c
    rcx = t8;

    // 0x141099a2a: mov r14, rbx
    r14 = v3337;

    // 0x141099a2d: shr r14, 0x20
    r14 = t9;

    // 0x141099a31: shr r14, cl
    r14 = t10;

    // 0x141099a34: xor rdx, r10
    rdx = t11;

    // 0x141099a37: imul rdx, r9
    rdx = t12;

    // 0x141099a3b: xor r14, rbx
    r14 = t13;

    // 0x141099a3e: imul r14, r11
    r14 = t14;

    // 0x141099a42: xor r14, rdx
    r14 = t15;

    // 0x141099a4f: xor r9, r14
    r9 = t16;

    // 0x141099a60: mov r11, rax
    r11 = v3284;

    // 0x141099a63: xor r11, r10
    r11 = t17;

    // 0x141099a66: imul r11, r10
    r11 = t18;

    // 0x141099a6a: mov rcx, r11
    rcx = v3426;

    // 0x141099a6d: shr rcx, 0x3c
    rcx = t19;

    // 0x141099a71: mov rbx, r11
    rbx = v3426;

    // 0x141099a74: shr rbx, 0x20
    rbx = t20;

    // 0x141099a78: shr rbx, cl
    rbx = t21;

    // 0x141099a7b: xor rbx, r11
    rbx = t22;

    // 0x141099a7e: imul rbx, r10
    rbx = t23;

    // 0x141099a82: xor rbx, rdx
    rbx = t24;

    // 0x141099a93: xor r10, rbx
    r10 = t25;

    // 0x141099aa0: mov rbx, rax
    rbx = v3284;

    // 0x141099aa3: xor rbx, r11
    rbx = t26;

    // 0x141099aa6: imul rbx, r11
    rbx = t27;

    // 0x141099aaa: mov rcx, rbx
    rcx = v3504;

    // 0x141099aad: shr rcx, 0x3c
    rcx = t28;

    // 0x141099ab1: mov r14, rbx
    r14 = v3504;

    // 0x141099ab4: shr r14, 0x20
    r14 = t29;

    // 0x141099ab8: shr r14, cl
    r14 = t30;

    // 0x141099abb: or r10, r9
    r10 = t31;

    // 0x141099abe: xor r14, rbx
    r14 = t32;

    // 0x141099ac1: imul r14, r11
    r14 = t33;

    // 0x141099ac5: xor r14, rdx
    r14 = t34;

    // 0x141099ad2: xor rcx, r14
    rcx = t35;

    // 0x141099adf: mov rdx, rax
    rdx = v3580;

    // 0x141099aeb: or rcx, r10
    rcx = t36;

    // 0x141099aee: sete al
    rax = t37;

    // 0x141099b0f: mov r15, qword ptr [rbp - 0x30]
    r15 = v2792;

    // 0x141099b30: or rax, rdx
    rax = v3587;

    // 0x141099b3e: add r10, rcx
    r10 = v3647;

    // 0x141099b59: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141099b5e: add rax, rcx
    rax = t38;

    // 0x141099b68: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141099b73: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141099b7c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141099b85: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141099b91: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141099ba0: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141099baf: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141099bbe: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141099bdc: mov r9, r8
    r9 = v3878;

    // 0x141099bee: mov r10, r9
    r10 = v3917;

    // 0x141099bf5: or rcx, r10
    rcx = v3884;

    // 0x141099bf8: mov r10, r8
    r10 = v3878;

    // 0x141099c27: or rcx, r11
    rcx = v3997;

    // 0x141099c47: btr rcx, 0x3f
    rcx = v4004;

    // 0x141099c4c: or rcx, r8
    rcx = v4051;

    // 0x141099c55: imul rsi, qword ptr [rbp - 0x28]
    rsi = v4060;

    // 0x141099c70: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x141099c9b: mov r8, qword ptr [rbp - 0x20]
    r8 = v2854;

    // 0x141099cec: mov r8, rsi
    r8 = v4092;

    // 0x141099cf3: mov r14, r15
    r14 = v4205;

    // 0x141099d1a: mov rcx, rsi
    rcx = v4092;

    // 0x141099d21: mov r14, r15
    r14 = v4205;

    // 0x141099da5: mov rcx, rdx
    rcx = v4435;

    // 0x141099da8: btr rcx, 0x3f
    rcx = v4533;

    // 0x141099dad: or rcx, rax
    rcx = v4536;

    // 0x141099dba: mov rdx, rcx
    rdx = v4538;

    // 0x141099dbd: mov rsi, rcx
    rsi = v4538;

    // 0x141099dc7: mov rcx, rdx
    rcx = v4558;

    // 0x141099dce: mov r8, rdx
    r8 = v4558;

    // 0x141099ddf: mov r9, r8
    r9 = v4594;

    // 0x141099dec: mov rdx, rsi
    rdx = v4549;

    // 0x141099df6: mov rcx, rdx
    rcx = v4611;

    // 0x141099dfd: mov r8, rdx
    r8 = v4611;

    // 0x141099e11: mov r11, r9
    r11 = v4598;

    // 0x141099e2b: mov r8, rsi
    r8 = v4549;

    // 0x141099e3c: mov rcx, r8
    rcx = v4691;

    // 0x141099e43: mov r9, r8
    r9 = v4691;

    // 0x141099e7a: mov rdx, rsi
    rdx = v4549;

    // 0x141099e84: mov rcx, rdx
    rcx = v4785;

    // 0x141099e8b: mov r8, rdx
    r8 = v4785;

    // 0x141099ebe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4098;

    // 0x141099ec5: sub r10, r13
    r10 = v4864;

    // 0x141099ed8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4163;

    // 0x141099edc: imul rsi, rcx
    rsi = v4897;

    // 0x141099ee3: mov r10, qword ptr [rbp - 0x30]
    r10 = v2792;

    // 0x141099eea: add rdx, r13
    rdx = v4913;

    // 0x141099eed: mov r8, qword ptr [rbp - 0x10]
    r8 = v2826;

    // 0x141099ef5: add rdx, rax
    rdx = v4921;

    // 0x141099f06: mov r9, qword ptr [rbp - 0x38]
    r9 = v2807;

    // 0x141099f37: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2854;

    // 0x141099f4b: imul rdx, rcx
    rdx = v5013;

    // 0x141099f57: sub rax, rsi
    rax = v5029;

    // 0x141099f6d: add r11, rsi
    r11 = v5063;

    // 0x141099f74: mov r8, qword ptr [rbp - 0x88]
    r8 = v2794;

    // 0x141099f7b: mov rsi, r8
    rsi = v5083;

    // 0x141099f8c: mov rax, rsi
    rax = v5087;

    // 0x141099f92: mov rcx, rax
    rcx = v5098;

    // 0x141099f95: add r11, rdi
    r11 = v5071;

    // 0x141099fb1: mov rdx, r8
    rdx = v5083;

    // 0x141099fbe: mov r13, r8
    r13 = v5083;

    // 0x141099fdd: add rax, rcx
    rax = v5103;

    // 0x14109a008: mov r15, rax
    r15 = v5190;

    // 0x14109a00f: mov r10, rax
    r10 = v5190;

    // 0x14109a055: mov rsi, rax
    rsi = v5190;

    // 0x14109a0b9: mov rax, qword ptr [rbp - 0x40]
    rax = v3813;

    // 0x14109a0c0: mov rcx, rsi
    rcx = v5547;

    // 0x14109a0e2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2807;

    // 0x14109a0ec: sub rcx, rdx
    rcx = v5610;

    // 0x14109a0fc: add rdx, rax
    rdx = v5567;

    // 0x14109a10c: mov r15, qword ptr [rbp - 0x10]
    r15 = v2826;

    // 0x14109a114: add rax, rsi
    rax = v5646;

    // 0x14109a121: mov rdi, r13
    rdi = v5164;

    // 0x14109a124: xor rdi, rsi
    rdi = v5668;

    // 0x14109a12b: mov rcx, rdi
    rcx = v5679;

    // 0x14109a132: mov r10, rdi
    r10 = v5679;

    // 0x14109a146: mov r9, r13
    r9 = v5164;

    // 0x14109a149: xor r9, r8
    r9 = v5708;

    // 0x14109a150: mov rcx, r9
    rcx = v5719;

    // 0x14109a157: mov rdx, r9
    rdx = v5719;

    // 0x14109a179: mov r8, r13
    r8 = v5164;

    // 0x14109a17c: xor r8, rdi
    r8 = v5770;

    // 0x14109a183: mov rcx, r8
    rcx = v5781;

    // 0x14109a18a: mov rsi, r8
    rsi = v5781;

    // 0x14109a1a8: mov r8, r13
    r8 = v5164;

    // 0x14109a1ab: xor r8, rdi
    r8 = v5828;

    // 0x14109a1b2: mov rcx, r8
    rcx = v5839;

    // 0x14109a1b9: mov r9, r8
    r9 = v5839;

    // 0x14109a20e: mov r9, r13
    r9 = v5164;

    // 0x14109a211: xor r9, r8
    r9 = v5948;

    // 0x14109a218: mov rcx, r9
    rcx = v5959;

    // 0x14109a21f: mov r10, r9
    r10 = v5959;

    // 0x14109a251: mov r14, qword ptr [rbp - 0x50]
    r14 = v3284;

    // 0x14109a255: mov r8, r14
    r8 = v6027;

    // 0x14109a258: xor r8, rdx
    r8 = t39;

    // 0x14109a25b: imul r8, rdx
    r8 = t40;

    // 0x14109a25f: mov rcx, r8
    rcx = v6038;

    // 0x14109a262: shr rcx, 0x3c
    rcx = t41;

    // 0x14109a266: mov r10, r8
    r10 = v6038;

    // 0x14109a269: shr r10, 0x20
    r10 = t42;

    // 0x14109a26d: shr r10, cl
    r10 = t43;

    // 0x14109a27a: xor r10, r8
    r10 = t44;

    // 0x14109a27d: imul r10, rdx
    r10 = t45;

    // 0x14109a281: xor r10, qword ptr [rbp - 0x58]
    r10 = t46;

    // 0x14109a285: mov rdx, r10
    rdx = v6096;

    // 0x14109a29a: sub rcx, rsi
    rcx = v6120;

    // 0x14109a2a5: add rcx, rsi
    rcx = v6116;

    // 0x14109a2a8: sub rdx, rcx
    rdx = v6103;

    // 0x14109a2b5: add r11, rdx
    r11 = t47;

    // 0x14109a2c0: add r11, rcx
    r11 = v6134;

    // 0x14109a2cd: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4549;

    // 0x14109a2d4: mov rsi, r13
    rsi = v6174;

    // 0x14109a2de: mov rcx, rsi
    rcx = v6185;

    // 0x14109a2e5: mov rdi, rsi
    rdi = v6185;

    // 0x14109a2fa: mov r8, rdi
    r8 = v6225;

    // 0x14109a310: sub rdx, r11
    rdx = v6254;

    // 0x14109a31e: sub r8, r11
    r8 = v6232;

    // 0x14109a321: sub r8, rdx
    r8 = v6281;

    // 0x14109a32e: mov r10, r14
    r10 = v6027;

    // 0x14109a331: xor r10, r9
    r10 = t48;

    // 0x14109a334: imul r10, r9
    r10 = t49;

    // 0x14109a338: mov rcx, r10
    rcx = v6308;

    // 0x14109a33b: shr rcx, 0x3c
    rcx = t50;

    // 0x14109a33f: mov rdi, r10
    rdi = v6308;

    // 0x14109a342: shr rdi, 0x20
    rdi = t51;

    // 0x14109a346: shr rdi, cl
    rdi = t52;

    // 0x14109a356: xor rdi, r10
    rdi = t53;

    // 0x14109a359: imul rdi, r9
    rdi = t54;

    // 0x14109a367: mov r9, r14
    r9 = v6027;

    // 0x14109a36a: xor r9, r8
    r9 = t55;

    // 0x14109a36d: imul r9, r8
    r9 = t56;

    // 0x14109a371: mov rcx, r9
    rcx = v6369;

    // 0x14109a374: shr rcx, 0x3c
    rcx = t57;

    // 0x14109a378: mov r10, r9
    r10 = v6369;

    // 0x14109a37b: shr r10, 0x20
    r10 = t58;

    // 0x14109a37f: shr r10, cl
    r10 = t59;

    // 0x14109a382: xor r10, r9
    r10 = t60;

    // 0x14109a385: imul r10, r8
    r10 = t61;

    // 0x14109a389: xor r10, rdi
    r10 = t62;

    // 0x14109a396: xor r8, r10
    r8 = t63;

    // 0x14109a3a3: mov r10, r14
    r10 = v6027;

    // 0x14109a3a6: xor r10, r9
    r10 = t64;

    // 0x14109a3a9: imul r10, r9
    r10 = t65;

    // 0x14109a3ad: mov rcx, r10
    rcx = v6436;

    // 0x14109a3b0: shr rcx, 0x3c
    rcx = t66;

    // 0x14109a3b4: mov rbx, r10
    rbx = v6436;

    // 0x14109a3b7: shr rbx, 0x20
    rbx = t67;

    // 0x14109a3bb: shr rbx, cl
    rbx = t68;

    // 0x14109a3be: xor rbx, r10
    rbx = t69;

    // 0x14109a3c1: imul rbx, r9
    rbx = t70;

    // 0x14109a3c5: xor rbx, rdi
    rbx = t71;

    // 0x14109a3d2: xor r9, rbx
    r9 = t72;

    // 0x14109a3df: mov rbx, r14
    rbx = v6027;

    // 0x14109a3e2: xor rbx, r10
    rbx = t73;

    // 0x14109a3e5: imul rbx, r10
    rbx = t74;

    // 0x14109a3e9: mov rcx, rbx
    rcx = v6503;

    // 0x14109a3ec: mov r14, rbx
    r14 = v6503;

    // 0x14109a3ef: shr rcx, 0x3c
    rcx = t75;

    // 0x14109a3f3: shr rbx, 0x20
    rbx = t76;

    // 0x14109a3f7: shr rbx, cl
    rbx = t77;

    // 0x14109a3fa: or r9, r8
    r9 = t78;

    // 0x14109a3fd: xor rbx, r14
    rbx = t79;

    // 0x14109a400: imul rbx, r10
    rbx = t80;

    // 0x14109a404: xor rbx, rdi
    rbx = t81;

    // 0x14109a411: xor rcx, rbx
    rcx = t82;

    // 0x14109a414: or rcx, r9
    rcx = t83;

    // 0x14109a421: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4935;

    // 0x14109a42e: sete cl
    rcx = t84;

    // 0x14109a431: or ecx, dword ptr [rbp - 0x8c]
    rcx = t85;

    // 0x14109a437: mov rbx, rcx
    rbx = v6584;

    // 0x14109a444: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2892;

    // 0x14109a44b: xor r8, rdi
    r8 = v6593;

    // 0x14109a452: mov rcx, r8
    rcx = v6604;

    // 0x14109a459: mov r9, r8
    r9 = v6604;

    // 0x14109a463: mov rcx, r15
    rcx = v5654;

    // 0x14109a46c: mov r14, qword ptr [rbp - 0x28]
    r14 = v3199;

    // 0x14109a48a: mov rcx, r9
    rcx = v6684;

    // 0x14109a48d: sub rcx, r11
    rcx = v6706;

    // 0x14109a490: sub rcx, rdx
    rcx = v6708;

    // 0x14109a493: sub rcx, rsi
    rcx = v6716;

    // 0x14109a4a3: add r11, qword ptr [rbp - 0xb0]
    r11 = v3774;

    // 0x14109a4aa: add r11, rdx
    r11 = v6742;

    // 0x14109a4ad: add r11, rsi
    r11 = v6750;

    // 0x14109a4c1: add rcx, rdi
    rcx = v6768;

    // 0x14109a4c8: mov r14, r10
    r14 = v6577;

    // 0x14109a4f6: mov rsi, r10
    rsi = v6577;

    // 0x14109a52d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5105;

    // 0x14109a54c: mov r9, r14
    r9 = v6799;

    // 0x14109a559: mov rbx, r14
    rbx = v6799;

    // 0x14109a5ba: mov rsi, r14
    rsi = v6799;

    // 0x14109a5ed: btr rcx, 0x3f
    rcx = v7150;

    // 0x14109a606: add rcx, rax
    rcx = v7265;

    // 0x14109a609: mov rsi, qword ptr [rbp - 8]
    rsi = v6264;

    // 0x14109a611: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3755;

    // 0x14109a618: sub rdx, rcx
    rdx = v7310;

    // 0x14109a61b: add rcx, qword ptr [rbp - 0x70]
    rcx = v3713;

    // 0x14109a62c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6635;

    // 0x14109a630: mov r8, rdi
    r8 = v7338;

    // 0x14109a633: mov rax, qword ptr [rbp - 0x28]
    rax = v6655;

    // 0x14109a637: or r8, rax
    r8 = v7342;

    // 0x14109a63a: mov rcx, rdx
    rcx = v7312;

    // 0x14109a641: mov r9, r8
    r9 = v7344;

    // 0x14109a648: add r10, rcx
    r10 = v7330;

    // 0x14109a64f: mov r8, qword ptr [rbp - 0x98]
    r8 = v3826;

    // 0x14109a656: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3787;

    // 0x14109a65a: sub rdx, r8
    rdx = t86;

    // 0x14109a65d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3691;

    // 0x14109a664: mov r14, rcx
    r14 = v7401;

    // 0x14109a667: or r14, rsi
    r14 = v7304;

    // 0x14109a66a: mov r10, rsi
    r10 = v7304;

    // 0x14109a66d: or r14, rax
    r14 = v7342;

    // 0x14109a670: or r14, rdi
    r14 = v7338;

    // 0x14109a681: mov rax, qword ptr [rbp - 0x80]
    rax = v3800;

    // 0x14109a685: imul rdx, rax
    rdx = t87;

    // 0x14109a68d: add rdx, rax
    rdx = v7434;

    // 0x14109a6af: mov rax, qword ptr [rbp - 0x88]
    rax = v2794;

    // 0x14109a6b6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5547;

    // 0x14109a6ba: sub rdx, rax
    rdx = v7484;

    // 0x14109a6c9: mov r9, qword ptr [rbp - 0x40]
    r9 = v3813;

    // 0x14109a6cd: mov rdi, r9
    rdi = v7511;

    // 0x14109a6d0: sub rdi, r11
    rdi = v7513;

    // 0x14109a6dd: mov rbx, r13
    rbx = v6174;

    // 0x14109a6e0: mov rsi, r13
    rsi = v6174;

    // 0x14109a6ea: mov rcx, rsi
    rcx = v7536;

    // 0x14109a6f1: mov rdx, rsi
    rdx = v7536;

    // 0x14109a70f: mov rcx, rbx
    rcx = v7582;

    // 0x14109a716: mov r12, rbx
    r12 = v7582;

    // 0x14109a74b: add r14, r8
    r14 = v7389;

    // 0x14109a752: add r11, r15
    r11 = v7667;

    // 0x14109a759: mov rdx, r9
    rdx = v7511;

    // 0x14109a76b: mov rsi, r9
    rsi = v7511;

    // 0x14109a76e: mov r8, r9
    r8 = v7511;

    // 0x14109a781: mov rbx, rdi
    rbx = v7651;

    // 0x14109a7a2: mov rax, r8
    rax = v7714;

    // 0x14109a7af: mov r8, rdi
    r8 = v7651;

    // 0x14109a7ed: mov rax, qword ptr [rbp - 0x40]
    rax = v3813;

    // 0x14109a7fe: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2673;

    // 0x14109a805: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6780;

    // 0x14109a80d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7370;

    // 0x14109a81d: mov r9, qword ptr [rbp - 0x80]
    r9 = v7444;

    // 0x14109a85d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2794;

    // 0x14109a868: add r15, qword ptr [rbp - 0x20]
    r15 = v7494;

    // 0x14109a86c: sub rcx, r15
    rcx = v8079;

    // 0x14109a86f: mov rax, qword ptr [rbp - 0x78]
    rax = v7671;

    // 0x14109a873: sub rdx, rax
    rdx = v8073;

    // 0x14109a876: mov r14, qword ptr [rbp - 0x30]
    r14 = v6635;

    // 0x14109a87e: sub rcx, rdx
    rcx = v8091;

    // 0x14109a881: add rdx, rax
    rdx = v8099;

    // 0x14109a884: mov r15, qword ptr [rbp - 0x28]
    r15 = v6655;

    // 0x14109a88c: add rdx, rcx
    rdx = v8133;

    // 0x14109a8a0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3826;

    // 0x14109a8a7: imul rax, rcx
    rax = t88;

    // 0x14109a8b0: add rax, rcx
    rax = v8158;

    // 0x14109a8d5: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3839;

    // 0x14109a8dc: sub rdx, rbx
    rdx = t89;

    // 0x14109a8e9: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2892;

    // 0x14109a8f0: mov r9, r11
    r9 = v8214;

    // 0x14109a8f3: xor r9, rdi
    r9 = v8212;

    // 0x14109a8fa: mov rcx, r9
    rcx = v8225;

    // 0x14109a901: mov r8, r9
    r8 = v8225;

    // 0x14109a908: shr r8, cl
    r8 = v8240;

    // 0x14109a915: add rsi, rdx
    rsi = t90;

    // 0x14109a922: mov rdx, r11
    rdx = v8214;

    // 0x14109a925: xor rdx, r10
    rdx = v8264;

    // 0x14109a92c: mov rcx, rdx
    rcx = v8275;

    // 0x14109a92f: mov r11, rdx
    r11 = v8275;

    // 0x14109a963: sub rcx, rbx
    rcx = t91;

    // 0x14109a966: lea rax, [rsi + rbx]
    rax = v8202;

    // 0x14109a96a: sub rcx, rsi
    rcx = v8350;

    // 0x14109a977: add rsi, rcx
    rsi = t92;

    // 0x14109a97e: add rsi, rax
    rsi = v8358;

    // 0x14109a9a3: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3852;

    // 0x14109a9aa: sub rax, rdi
    rax = t93;

    // 0x14109a9b7: add rsi, rax
    rsi = t94;

    // 0x14109a9cf: sub rax, rdi
    rax = t95;

    // 0x14109a9d2: sub rax, rsi
    rax = v8453;

    // 0x14109a9df: add rdx, rax
    rdx = t96;

    // 0x14109a9e6: add rdx, rsi
    rdx = v8449;

    // 0x14109a9e9: add rdx, rdi
    rdx = v8416;

    // 0x14109aa01: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3865;

    // 0x14109aa08: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6799;

    // 0x14109aa0c: sub rsi, rdi
    rsi = v8519;

    // 0x14109aa0f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3691;

    // 0x14109aa1a: sub rax, rdi
    rax = v8512;

    // 0x14109aa1d: sub rax, rdx
    rax = v8537;

    // 0x14109aa31: sub rsi, rdx
    rsi = v8523;

    // 0x14109aa34: mov r8, qword ptr [rbp - 8]
    r8 = v6264;

    // 0x14109aa3c: add rax, rcx
    rax = v8575;

    // 0x14109aa3f: sub rsi, rcx
    rsi = v8565;

    // 0x14109aa42: mov r9, qword ptr [rbp - 0x10]
    r9 = v7344;

    // 0x14109aa4a: add rsi, rax
    rsi = v8579;

    // 0x14109aa54: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5904;

    // 0x14109aa58: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6096;

    // 0x14109aa5c: sub rdx, rcx
    rdx = t97;

    // 0x14109aa69: add rax, rdx
    rax = t98;

    // 0x14109aa6c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3673;

    // 0x14109aa77: add rax, rcx
    rax = v8620;

    // 0x14109aa7a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6225;

    // 0x14109aa92: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6684;

    // 0x14109aa99: sub rdx, rcx
    rdx = v8682;

    // 0x14109aa9c: mov rsi, rdx
    rsi = v8690;

    // 0x14109aab7: add rax, rcx
    rax = v8714;

    // 0x14109aac7: add rcx, rdx
    rcx = v8732;

    // 0x14109aadb: mov rax, qword ptr [rbp - 0xd8]
    rax = v6067;

    // 0x14109aaf0: add rcx, rdx
    rcx = v8767;

    // 0x14109ab09: sub rdx, rcx
    rdx = v8763;

    // 0x14109ab0c: add rsi, rdx
    rsi = v8781;

    // 0x14109ab13: sub rdx, rsi
    rdx = v8787;

    // 0x14109ab20: add rdi, rdx
    rdi = v8815;

    // 0x14109ab27: sub rdx, rdi
    rdx = v8807;

    // 0x14109ab34: add r8, rdx
    r8 = v8837;

    // 0x14109ab3b: add rax, qword ptr [rbp - 0x40]
    rax = v3813;

    // 0x14109ab3f: add rax, rcx
    rax = v8851;

    // 0x14109ab42: add rax, rsi
    rax = v8859;

    // 0x14109ab45: add rax, rdi
    rax = v8867;

    // 0x14109ab48: add rax, r8
    rax = v8875;

    // 0x14109ab5c: mov r12, r13
    r12 = v7952;

    // 0x14109ab66: pop rbp
    rbp = v2057;

    // 0x14042d12c: mov rsp, r12
    rsp = v8909;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7967;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7659;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7993;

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
    rax = v8137;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8168;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8382;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8491;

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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8601;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v8943;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v8993;

    // 0x14001ac30: mov rdi, rcx
    rdi = v8937;

    // 0x14001ac41: mov r15, rdx
    r15 = v9210;

    // 0x14001ac48: mov rcx, rdx
    rcx = v9210;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = v9232;

    // 0x14001ac63: xor r15, rbx
    r15 = v9248;

    // 0x14001ac7e: xor r8, rax
    r8 = v9265;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v9281;

    // 0x14027c200: mov rax, rcx
    rax = v9283;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = 0xb1b83668ae027f08;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t99;
    *(uint8_t*)0x7fff001fee4e = t100;
    *(uint8_t*)0x7fff001fee4d = t101;
    *(uint8_t*)0x7fff001fee4c = t102;
    *(uint8_t*)0x7fff001fee4b = t103;
    *(uint8_t*)0x7fff001fee4a = t104;
    *(uint8_t*)0x7fff001fee49 = t105;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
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
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14044392d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14284d67c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14284d68d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14109982b: push rbp
    *(uint8_t*)0x7fff001fee37 = t155;
    *(uint8_t*)0x7fff001fee36 = t156;
    *(uint8_t*)0x7fff001fee35 = t157;
    *(uint8_t*)0x7fff001fee34 = t158;
    *(uint8_t*)0x7fff001fee33 = t159;
    *(uint8_t*)0x7fff001fee32 = t160;
    *(uint8_t*)0x7fff001fee31 = t161;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141099846: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x141099861: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x496c9d5a0d9760fc;

    // 0x14109986a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2826;

    // 0x141099888: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x14109988c: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141099918: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2892;

    // 0x141099941: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3002;

    // 0x141099994: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410999a1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3199;

    // 0x1410999d9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x715985f7aac0330c;

    // 0x141099a5c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t183;
    *(uint8_t*)0x7fff001fede6 = t184;
    *(uint8_t*)0x7fff001fede5 = t185;
    *(uint8_t*)0x7fff001fede4 = t186;
    *(uint8_t*)0x7fff001fede3 = t187;
    *(uint8_t*)0x7fff001fede2 = t188;
    *(uint8_t*)0x7fff001fede1 = t189;
    *(uint64_t*)0x7fff001fede0 = v3284;

    // 0x141099a85: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t190;
    *(uint8_t*)0x7fff001fedde = t191;
    *(uint8_t*)0x7fff001feddd = t192;
    *(uint8_t*)0x7fff001feddc = t193;
    *(uint8_t*)0x7fff001feddb = t194;
    *(uint8_t*)0x7fff001fedda = t195;
    *(uint8_t*)0x7fff001fedd9 = t196;
    *(uint64_t*)0x7fff001fedd8 = v3373;

    // 0x141099ad8: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3282;

    // 0x141099ae2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3580;

    // 0x141099afb: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x30;
    *(uint8_t*)0x7fff001fedfe = 0x1c;
    *(uint8_t*)0x7fff001fedfd = 0x14;
    *(uint8_t*)0x7fff001fedfc = 0xd1;
    *(uint8_t*)0x7fff001fedfb = 0x6c;
    *(uint8_t*)0x7fff001fedfa = 0xb6;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x141099b29: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3673;

    // 0x141099b33: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3691;

    // 0x141099b41: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3713;

    // 0x141099b52: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0x80;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xe0;
    *(uint8_t*)0x7fff001fed51 = 0xf;
    *(uint64_t*)0x7fff001fed50 = v3734;

    // 0x141099b61: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t197;
    *(uint8_t*)0x7fff001fed4e = t198;
    *(uint8_t*)0x7fff001fed4d = t199;
    *(uint8_t*)0x7fff001fed4c = t200;
    *(uint8_t*)0x7fff001fed4b = t201;
    *(uint8_t*)0x7fff001fed4a = t202;
    *(uint8_t*)0x7fff001fed49 = t203;
    *(uint64_t*)0x7fff001fed48 = v3755;

    // 0x141099b6c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x1c;
    *(uint8_t*)0x7fff001fed86 = 0x6f;
    *(uint8_t*)0x7fff001fed85 = 0xa5;
    *(uint8_t*)0x7fff001fed84 = 0x11;
    *(uint8_t*)0x7fff001fed83 = 0x2a;
    *(uint8_t*)0x7fff001fed82 = 0x22;
    *(uint8_t*)0x7fff001fed81 = 0x6e;
    *(uint64_t*)0x7fff001fed80 = v3774;

    // 0x141099b78: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t204;
    *(uint8_t*)0x7fff001fedbe = t205;
    *(uint8_t*)0x7fff001fedbd = t206;
    *(uint8_t*)0x7fff001fedbc = t207;
    *(uint8_t*)0x7fff001fedbb = t208;
    *(uint8_t*)0x7fff001fedba = t209;
    *(uint8_t*)0x7fff001fedb9 = t210;
    *(uint64_t*)0x7fff001fedb8 = v3787;

    // 0x141099b81: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t211;
    *(uint8_t*)0x7fff001fedb6 = t212;
    *(uint8_t*)0x7fff001fedb5 = t213;
    *(uint8_t*)0x7fff001fedb4 = t214;
    *(uint8_t*)0x7fff001fedb3 = t215;
    *(uint8_t*)0x7fff001fedb2 = t216;
    *(uint8_t*)0x7fff001fedb1 = t217;
    *(uint64_t*)0x7fff001fedb0 = v3800;

    // 0x141099b8d: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v3813;

    // 0x141099b99: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t218;
    *(uint8_t*)0x7fff001fed9e = t219;
    *(uint8_t*)0x7fff001fed9d = t220;
    *(uint8_t*)0x7fff001fed9c = t221;
    *(uint8_t*)0x7fff001fed9b = t222;
    *(uint8_t*)0x7fff001fed9a = t223;
    *(uint8_t*)0x7fff001fed99 = t224;
    *(uint64_t*)0x7fff001fed98 = v3826;

    // 0x141099ba8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t225;
    *(uint8_t*)0x7fff001fed3e = t226;
    *(uint8_t*)0x7fff001fed3d = t227;
    *(uint8_t*)0x7fff001fed3c = t228;
    *(uint8_t*)0x7fff001fed3b = t229;
    *(uint8_t*)0x7fff001fed3a = t230;
    *(uint8_t*)0x7fff001fed39 = t231;
    *(uint64_t*)0x7fff001fed38 = v3839;

    // 0x141099bb7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t232;
    *(uint8_t*)0x7fff001fed36 = t233;
    *(uint8_t*)0x7fff001fed35 = t234;
    *(uint8_t*)0x7fff001fed34 = t235;
    *(uint8_t*)0x7fff001fed33 = t236;
    *(uint8_t*)0x7fff001fed32 = t237;
    *(uint8_t*)0x7fff001fed31 = t238;
    *(uint64_t*)0x7fff001fed30 = v3852;

    // 0x141099bc6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t239;
    *(uint8_t*)0x7fff001fed2e = t240;
    *(uint8_t*)0x7fff001fed2d = t241;
    *(uint8_t*)0x7fff001fed2c = t242;
    *(uint8_t*)0x7fff001fed2b = t243;
    *(uint8_t*)0x7fff001fed2a = t244;
    *(uint8_t*)0x7fff001fed29 = t245;
    *(uint64_t*)0x7fff001fed28 = v3865;

    // 0x141099be5: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099c02: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099c2e: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099c77: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4098;

    // 0x141099caf: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4163;

    // 0x141099d02: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099d2e: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141099d38: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099d42: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099d80: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099d8c: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099e2e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x28;
    *(uint8_t*)0x7fff001fed6e = 0xc5;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0x6f;
    *(uint8_t*)0x7fff001fed6b = 0x55;
    *(uint8_t*)0x7fff001fed6a = 0x18;
    *(uint8_t*)0x7fff001fed69 = 0x73;
    *(uint64_t*)0x7fff001fed68 = v4549;

    // 0x141099e57: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4658;

    // 0x141099ea9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc35a87e2daf65660;

    // 0x141099eb8: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x141099ef8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4935;

    // 0x141099f98: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x77;
    *(uint8_t*)0x7fff001fed66 = 0x64;
    *(uint8_t*)0x7fff001fed65 = 0x65;
    *(uint8_t*)0x7fff001fed64 = 0xc0;
    *(uint8_t*)0x7fff001fed63 = 0x1e;
    *(uint8_t*)0x7fff001fed62 = 0x77;
    *(uint8_t*)0x7fff001fed61 = 0xfc;
    *(uint64_t*)0x7fff001fed60 = v5105;

    // 0x14109a01f: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a027: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a064: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a06a: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a080: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a08c: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a0b5: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5547;

    // 0x14109a1ea: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x69;
    *(uint8_t*)0x7fff001fedd6 = 0xb1;
    *(uint8_t*)0x7fff001fedd5 = 0xbb;
    *(uint8_t*)0x7fff001fedd4 = 0x10;
    *(uint8_t*)0x7fff001fedd3 = 0x88;
    *(uint8_t*)0x7fff001fedd2 = 0x5d;
    *(uint8_t*)0x7fff001fedd1 = 0xb2;
    *(uint64_t*)0x7fff001fedd0 = v5904;

    // 0x14109a240: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb0bec583c0a78ef1;

    // 0x14109a273: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6067;

    // 0x14109a288: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t246;
    *(uint8_t*)0x7fff001fedde = t247;
    *(uint8_t*)0x7fff001feddd = t248;
    *(uint8_t*)0x7fff001feddc = t249;
    *(uint8_t*)0x7fff001feddb = t250;
    *(uint8_t*)0x7fff001fedda = t251;
    *(uint8_t*)0x7fff001fedd9 = t252;
    *(uint64_t*)0x7fff001fedd8 = v6096;

    // 0x14109a2fd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xef;
    *(uint8_t*)0x7fff001fedee = 0x42;
    *(uint8_t*)0x7fff001feded = 0x30;
    *(uint8_t*)0x7fff001fedec = 0x27;
    *(uint8_t*)0x7fff001fedeb = 0x85;
    *(uint8_t*)0x7fff001fedea = 0xa8;
    *(uint8_t*)0x7fff001fede9 = 0x11;
    *(uint64_t*)0x7fff001fede8 = v6225;

    // 0x14109a316: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6264;

    // 0x14109a431: or ecx, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t253;

    // 0x14109a468: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6635;

    // 0x14109a473: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6655;

    // 0x14109a482: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xfd;
    *(uint8_t*)0x7fff001fedce = 0xfb;
    *(uint8_t*)0x7fff001fedcd = 0x7d;
    *(uint8_t*)0x7fff001fedcc = 0x2d;
    *(uint8_t*)0x7fff001fedcb = 0x28;
    *(uint8_t*)0x7fff001fedca = 0x3e;
    *(uint8_t*)0x7fff001fedc9 = 0x74;
    *(uint64_t*)0x7fff001fedc8 = v6684;

    // 0x14109a4c4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6780;

    // 0x14109a516: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a51b: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x12701b;

    // 0x14109a534: mov qword ptr [rdi + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v5660;

    // 0x14109a56b: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a57a: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a58d: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x6e125;

    // 0x14109a5b6: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6799;

    // 0x14109a5ce: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0xffedefe4;

    // 0x14109a5d8: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a644: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7344;

    // 0x14109a64b: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v7370;

    // 0x14109a690: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t254;
    *(uint8_t*)0x7fff001fedb6 = t255;
    *(uint8_t*)0x7fff001fedb5 = t256;
    *(uint8_t*)0x7fff001fedb4 = t257;
    *(uint8_t*)0x7fff001fedb3 = t258;
    *(uint8_t*)0x7fff001fedb2 = t259;
    *(uint8_t*)0x7fff001fedb1 = t260;
    *(uint64_t*)0x7fff001fedb0 = v7444;

    // 0x14109a6c1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7494;

    // 0x14109a755: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7671;

    // 0x14109a78b: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xffe44596;

    // 0x14109a7b8: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xffee7d87;

    // 0x14109a7c1: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x118279;

    // 0x14109a7fb: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0xfff4f215;

    // 0x14109a809: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = 0xb9;
    *(uint8_t*)0x7fff001fee46 = 0x97;
    *(uint8_t*)0x7fff001fee45 = 0x81;
    *(uint8_t*)0x7fff001fee44 = 0xa7;
    *(uint8_t*)0x7fff001fee43 = 0x23;
    *(uint8_t*)0x7fff001fee42 = 0x6a;
    *(uint8_t*)0x7fff001fee41 = 0x8e;
    *(uint64_t*)0x7fff001fee40 = v7954;

    // 0x14109a811: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v7967;

    // 0x14109a815: mov qword ptr [r13 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
    *(uint64_t*)0x7fff001fee70 = v7659;

    // 0x14109a821: mov qword ptr [r13 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
    *(uint64_t*)0x7fff001fee90 = v7993;

    // 0x14109a82b: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0xb0deb;

    // 0x14109a88f: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8137;

    // 0x14109a8b3: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t275;
    *(uint8_t*)0x7fff001fef3e = t276;
    *(uint8_t*)0x7fff001fef3d = t277;
    *(uint8_t*)0x7fff001fef3c = t278;
    *(uint8_t*)0x7fff001fef3b = t279;
    *(uint8_t*)0x7fff001fef3a = t280;
    *(uint8_t*)0x7fff001fef39 = t281;
    *(uint64_t*)0x7fff001fef38 = v8168;

    // 0x14109a981: mov qword ptr [r13 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t282;
    *(uint8_t*)0x7fff001fef46 = t283;
    *(uint8_t*)0x7fff001fef45 = t284;
    *(uint8_t*)0x7fff001fef44 = t285;
    *(uint8_t*)0x7fff001fef43 = t286;
    *(uint8_t*)0x7fff001fef42 = t287;
    *(uint8_t*)0x7fff001fef41 = t288;
    *(uint64_t*)0x7fff001fef40 = v8382;

    // 0x14109a9ec: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
    *(uint64_t*)0x7fff001fef60 = v8491;

    // 0x14109aa4d: mov qword ptr [r13 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8601;

    // 0x14109aaca: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8740;

    // 0x14042d12f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x14042d134;

    // 0x14042d13c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x14042d140;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t296;
    *(uint8_t*)0x7fff001feff6 = t297;
    *(uint8_t*)0x7fff001feff5 = t298;
    *(uint8_t*)0x7fff001feff4 = t299;
    *(uint8_t*)0x7fff001feff3 = t300;
    *(uint8_t*)0x7fff001feff2 = t301;
    *(uint8_t*)0x7fff001feff1 = t302;
    *(uint64_t*)0x7fff001feff0 = v8973;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t303;
    *(uint8_t*)0x7fff001fefee = t304;
    *(uint8_t*)0x7fff001fefed = t305;
    *(uint8_t*)0x7fff001fefec = t306;
    *(uint8_t*)0x7fff001fefeb = t307;
    *(uint8_t*)0x7fff001fefea = t308;
    *(uint8_t*)0x7fff001fefe9 = t309;
    *(uint64_t*)0x7fff001fefe8 = v8949;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t310;
    *(uint8_t*)0x7fff001fefe6 = t311;
    *(uint8_t*)0x7fff001fefe5 = t312;
    *(uint8_t*)0x7fff001fefe4 = t313;
    *(uint8_t*)0x7fff001fefe3 = t314;
    *(uint8_t*)0x7fff001fefe2 = t315;
    *(uint8_t*)0x7fff001fefe1 = t316;
    *(uint64_t*)0x7fff001fefe0 = v8971;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8947;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t317;
    *(uint8_t*)0x7fff001fefd6 = t318;
    *(uint8_t*)0x7fff001fefd5 = t319;
    *(uint8_t*)0x7fff001fefd4 = t320;
    *(uint8_t*)0x7fff001fefd3 = t321;
    *(uint8_t*)0x7fff001fefd2 = t322;
    *(uint8_t*)0x7fff001fefd1 = t323;
    *(uint64_t*)0x7fff001fefd0 = v8957;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t324;
    *(uint8_t*)0x7fff001fefce = t325;
    *(uint8_t*)0x7fff001fefcd = t326;
    *(uint8_t*)0x7fff001fefcc = t327;
    *(uint8_t*)0x7fff001fefcb = t328;
    *(uint8_t*)0x7fff001fefca = t329;
    *(uint8_t*)0x7fff001fefc9 = t330;
    *(uint64_t*)0x7fff001fefc8 = v8989;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t331;
    *(uint8_t*)0x7fff001fefc6 = t332;
    *(uint8_t*)0x7fff001fefc5 = t333;
    *(uint8_t*)0x7fff001fefc4 = t334;
    *(uint8_t*)0x7fff001fefc3 = t335;
    *(uint8_t*)0x7fff001fefc2 = t336;
    *(uint8_t*)0x7fff001fefc1 = t337;
    *(uint64_t*)0x7fff001fefc0 = v8987;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0xb1b83668ae027f5b;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xb1b83668ae027c7b;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v9206;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v9308;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = 0xb1;
    *(uint8_t*)0x7fff001fee7e = 0xb8;
    *(uint8_t*)0x7fff001fee7d = 0x36;
    *(uint8_t*)0x7fff001fee7c = 0x68;
    *(uint8_t*)0x7fff001fee7b = 0xae;
    *(uint8_t*)0x7fff001fee7a = 0x2;
    *(uint8_t*)0x7fff001fee79 = 0x7f;
    *(uint64_t*)0x7fff001fee78 = v9267;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9310;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v9283;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v9304;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9204;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
