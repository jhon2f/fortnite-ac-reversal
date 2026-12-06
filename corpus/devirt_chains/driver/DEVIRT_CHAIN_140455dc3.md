# Devirtualized pseudocode — chain driver_140455dc3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140455dc3` |
| seed | `0x8d2bc9defb6e35a5` |
| insns_emulated | `4000` |
| expected_insns | `1149` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xad1307366860011f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1079 |
| raw mem_writes | 6876 |
| stmts after lifting | 7955 |
| constant-only writes before fold | 7123 |
| constant-only writes after fold  | 7123 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 6393 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xad130736685feb55
   rcx = 0xad130736685feb55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xad13073668600121
```

## CSE common sub-expressions

```
    t1 = (v2890 - v2831)
    t2 = (v2904 - v2837)
    t3 = (v2914 + v2906)
    t4 = (v2837 + v2894)
    t5 = (v2928 + v2924)
    t6 = (v3220 - v2892)
    t7 = (v3222 + v3187)
    t8 = (v3238 + v3230)
    t9 = (v3268 - v3250)
   t10 = (v3278 + v3270)
   t11 = (v3297 - v3207)
   t12 = (v3307 - v3290)
   t13 = (v3328 + v3309)
   t14 = (v3658 - v3555)
   t15 = (v3674 + v3666)
   t16 = (v3656 + v3698)
   t17 = (v3700 + v3555)
   t18 = (v2896 - v3745)
   t19 = (v3760 + v3752)
   t20 = (v3299 - v3187)
   t21 = (v3778 + v3770)
   t22 = (v3792 - v3788)
   t23 = (v3808 + v3800)
   t24 = (v3745 + v3698)
   t25 = (v3841 + v3788)
   t26 = (v5552 ^ v5548)
   t27 = (v5554 * v5548)
   t28 = (v5565 >> 0x3c)
   t29 = (v5574 >> 0x20)
   t30 = (v5576 >> (zext<64>(extract<7:0>(v5567)) & 0x3f))
   t31 = (v5583 ^ v5561)
   t32 = (v5598 * v5548)
   t33 = (v5611 ^ v5609)
   t34 = (v5615 * v5609)
   t35 = (v5626 >> 0x3c)
   t36 = (v5635 >> 0x20)
   t37 = (v5637 >> (zext<64>(extract<7:0>(v5628)) & 0x3f))
   t38 = (v5644 ^ v5622)
   t39 = (v5651 * v5609)
   t40 = (v5658 ^ v5605)
   t41 = (v5669 ^ v5662)
   t42 = (v5680 ^ v5678)
   t43 = (v5682 * v5678)
   t44 = (v5693 >> 0x3c)
   t45 = (v5702 >> 0x20)
   t46 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
   t47 = (v5711 ^ v5689)
   t48 = (v5718 * v5678)
   t49 = (v5725 ^ v5605)
   t50 = (v5738 ^ v5736)
   t51 = (v5740 * v5736)
   t52 = (v5751 >> 0x3c)
   t53 = (v5760 >> 0x20)
   t54 = (v5762 >> (zext<64>(extract<7:0>(v5753)) & 0x3f))
   t55 = (v5776 ^ v5729)
   t56 = (v5778 | v5671)
   t57 = (v5769 ^ v5747)
   t58 = (v5792 * v5736)
   t59 = (v5799 ^ v5605)
   t60 = (v5810 ^ v5803)
   t61 = (v5812 | v5785)
   t62 = concat(0x0, ((v5871 == 1) ? 0x1 : 0x0))
   t63 = (v5879 ^ v5877)
   t64 = (v5881 * v5877)
   t65 = (v5892 >> 0x3c)
   t66 = (v5901 >> 0x20)
   t67 = (v5903 >> (zext<64>(extract<7:0>(v5894)) & 0x3f))
   t68 = (v5910 ^ v5888)
   t69 = (v5926 * v5877)
   t70 = (v5933 ^ v5605)
   t71 = (v5955 - v5590)
   t72 = (v6015 + v5965)
   t73 = (v6506 - v6322)
   t74 = (v6508 - v6555)
   t75 = (v7140 + v6966)
   t76 = (v7158 + v7150)
   t77 = (v7372 * v7374)
   t78 = (v7386 * v7380)
   t79 = (v7388 + v7376)
   t80 = (v7380 * v7370)
   t81 = (v7384 * v7374)
   t82 = (v7400 + v7404)
   t83 = (v7374 & 0xffffffffffffff00)
   t84 = (v7558 + v7551)
   t85 = (v7583 | v7551)
   t86 = (v7592 * v7585)
   t87 = (v7560 + v7450)
   t88 = (v7612 + v7594)
   t89 = (v7861 * v7863)
   t90 = (v7989 - v7527)
   t91 = (v7999 + v7991)
   t92 = (v8031 + v8025)
   t93 = (v8078 * v8080)
   t94 = (v8092 * v8090)
   t95 = (v8094 + v8082)
   t96 = (v8086 * v8076)
   t97 = (v8110 * v8080)
   t98 = (v8080 * v8090)
   t99 = (v8112 + v8106)
  t100 = (v8116 + v8106)
  t101 = (v8194 * v8196)
  t102 = (v8196 - v8202)
  t103 = (v8198 - v8202)
  t104 = (v8216 - v8212)
  t105 = (v8202 + v8236)
  t106 = (v8204 - v8236)
  t107 = -(v8274)
  t108 = extract<63:56>(v2048)
  t109 = extract<55:48>(v2048)
  t110 = extract<47:40>(v2048)
  t111 = extract<39:32>(v2048)
  t112 = extract<31:24>(v2048)
  t113 = extract<23:16>(v2048)
  t114 = extract<15:8>(v2048)
  t115 = extract<63:56>(v2050)
  t116 = extract<55:48>(v2050)
  t117 = extract<47:40>(v2050)
  t118 = extract<39:32>(v2050)
  t119 = extract<31:24>(v2050)
  t120 = extract<23:16>(v2050)
  t121 = extract<15:8>(v2050)
  t122 = extract<63:56>(v2054)
  t123 = extract<55:48>(v2054)
  t124 = extract<47:40>(v2054)
  t125 = extract<39:32>(v2054)
  t126 = extract<31:24>(v2054)
  t127 = extract<23:16>(v2054)
  t128 = extract<15:8>(v2054)
  t129 = extract<63:56>(v2058)
  t130 = extract<55:48>(v2058)
  t131 = extract<47:40>(v2058)
  t132 = extract<39:32>(v2058)
  t133 = extract<31:24>(v2058)
  t134 = extract<23:16>(v2058)
  t135 = extract<15:8>(v2058)
  t136 = extract<63:56>(v2056)
  t137 = extract<55:48>(v2056)
  t138 = extract<47:40>(v2056)
  t139 = extract<39:32>(v2056)
  t140 = extract<31:24>(v2056)
  t141 = extract<23:16>(v2056)
  t142 = extract<15:8>(v2056)
  t143 = extract<63:56>(v2051)
  t144 = extract<55:48>(v2051)
  t145 = extract<47:40>(v2051)
  t146 = extract<39:32>(v2051)
  t147 = extract<31:24>(v2051)
  t148 = extract<23:16>(v2051)
  t149 = extract<15:8>(v2051)
  t150 = extract<63:56>(v2053)
  t151 = extract<55:48>(v2053)
  t152 = extract<47:40>(v2053)
  t153 = extract<39:32>(v2053)
  t154 = extract<31:24>(v2053)
  t155 = extract<23:16>(v2053)
  t156 = extract<15:8>(v2053)
  t157 = extract<63:56>(v2055)
  t158 = extract<55:48>(v2055)
  t159 = extract<47:40>(v2055)
  t160 = extract<39:32>(v2055)
  t161 = extract<31:24>(v2055)
  t162 = extract<23:16>(v2055)
  t163 = extract<15:8>(v2055)
  t164 = extract<63:56>(v2057)
  t165 = extract<55:48>(v2057)
  t166 = extract<47:40>(v2057)
  t167 = extract<39:32>(v2057)
  t168 = extract<31:24>(v2057)
  t169 = extract<23:16>(v2057)
  t170 = extract<15:8>(v2057)
  t171 = extract<63:56>(v2403)
  t172 = extract<55:48>(v2403)
  t173 = extract<47:40>(v2403)
  t174 = extract<39:32>(v2403)
  t175 = extract<31:24>(v2403)
  t176 = extract<23:16>(v2403)
  t177 = extract<15:8>(v2403)
  t178 = extract<63:56>(v2059)
  t179 = extract<55:48>(v2059)
  t180 = extract<47:40>(v2059)
  t181 = extract<39:32>(v2059)
  t182 = extract<31:24>(v2059)
  t183 = extract<23:16>(v2059)
  t184 = extract<15:8>(v2059)
  t185 = extract<63:56>(v2049)
  t186 = extract<55:48>(v2049)
  t187 = extract<47:40>(v2049)
  t188 = extract<39:32>(v2049)
  t189 = extract<31:24>(v2049)
  t190 = extract<23:16>(v2049)
  t191 = extract<15:8>(v2049)
  t192 = extract<63:56>(v2805)
  t193 = extract<55:48>(v2805)
  t194 = extract<47:40>(v2805)
  t195 = extract<39:32>(v2805)
  t196 = extract<31:24>(v2805)
  t197 = extract<23:16>(v2805)
  t198 = extract<15:8>(v2805)
  t199 = extract<63:56>(v2818)
  t200 = extract<55:48>(v2818)
  t201 = extract<47:40>(v2818)
  t202 = extract<39:32>(v2818)
  t203 = extract<31:24>(v2818)
  t204 = extract<23:16>(v2818)
  t205 = extract<15:8>(v2818)
  t206 = extract<63:56>(v2978)
  t207 = extract<55:48>(v2978)
  t208 = extract<47:40>(v2978)
  t209 = extract<39:32>(v2978)
  t210 = extract<31:24>(v2978)
  t211 = extract<23:16>(v2978)
  t212 = extract<15:8>(v2978)
  t213 = extract<63:56>(v3030)
  t214 = extract<55:48>(v3030)
  t215 = extract<47:40>(v3030)
  t216 = extract<39:32>(v3030)
  t217 = extract<31:24>(v3030)
  t218 = extract<23:16>(v3030)
  t219 = extract<15:8>(v3030)
  t220 = extract<63:56>(v3043)
  t221 = extract<55:48>(v3043)
  t222 = extract<47:40>(v3043)
  t223 = extract<39:32>(v3043)
  t224 = extract<31:24>(v3043)
  t225 = extract<23:16>(v3043)
  t226 = extract<15:8>(v3043)
  t227 = extract<63:56>(v3069)
  t228 = extract<55:48>(v3069)
  t229 = extract<47:40>(v3069)
  t230 = extract<39:32>(v3069)
  t231 = extract<31:24>(v3069)
  t232 = extract<23:16>(v3069)
  t233 = extract<15:8>(v3069)
  t234 = extract<63:56>(v3082)
  t235 = extract<55:48>(v3082)
  t236 = extract<47:40>(v3082)
  t237 = extract<39:32>(v3082)
  t238 = extract<31:24>(v3082)
  t239 = extract<23:16>(v3082)
  t240 = extract<15:8>(v3082)
  t241 = extract<63:56>(v3095)
  t242 = extract<55:48>(v3095)
  t243 = extract<47:40>(v3095)
  t244 = extract<39:32>(v3095)
  t245 = extract<31:24>(v3095)
  t246 = extract<23:16>(v3095)
  t247 = extract<15:8>(v3095)
  t248 = extract<63:56>(v2936)
  t249 = extract<55:48>(v2936)
  t250 = extract<47:40>(v2936)
  t251 = extract<39:32>(v2936)
  t252 = extract<31:24>(v2936)
  t253 = extract<23:16>(v2936)
  t254 = extract<15:8>(v2936)
  t255 = extract<63:56>(v3722)
  t256 = extract<55:48>(v3722)
  t257 = extract<47:40>(v3722)
  t258 = extract<39:32>(v3722)
  t259 = extract<31:24>(v3722)
  t260 = extract<23:16>(v3722)
  t261 = extract<15:8>(v3722)
  t262 = extract<63:56>(v3861)
  t263 = extract<55:48>(v3861)
  t264 = extract<47:40>(v3861)
  t265 = extract<39:32>(v3861)
  t266 = extract<31:24>(v3861)
  t267 = extract<23:16>(v3861)
  t268 = extract<15:8>(v3861)
  t269 = extract<63:56>(v5937)
  t270 = extract<55:48>(v5937)
  t271 = extract<47:40>(v5937)
  t272 = extract<39:32>(v5937)
  t273 = extract<31:24>(v5937)
  t274 = extract<23:16>(v5937)
  t275 = extract<15:8>(v5937)
  t276 = extract<63:56>(v7275)
  t277 = extract<55:48>(v7275)
  t278 = extract<47:40>(v7275)
  t279 = extract<39:32>(v7275)
  t280 = extract<31:24>(v7275)
  t281 = extract<23:16>(v7275)
  t282 = extract<15:8>(v7275)
  t283 = extract<63:56>(v7642)
  t284 = extract<55:48>(v7642)
  t285 = extract<47:40>(v7642)
  t286 = extract<39:32>(v7642)
  t287 = extract<31:24>(v7642)
  t288 = extract<23:16>(v7642)
  t289 = extract<15:8>(v7642)
  t290 = extract<63:56>(v7875)
  t291 = extract<55:48>(v7875)
  t292 = extract<47:40>(v7875)
  t293 = extract<39:32>(v7875)
  t294 = extract<31:24>(v7875)
  t295 = extract<23:16>(v7875)
  t296 = extract<15:8>(v7875)
  t297 = extract<63:56>(v7910)
  t298 = extract<55:48>(v7910)
  t299 = extract<47:40>(v7910)
  t300 = extract<39:32>(v7910)
  t301 = extract<31:24>(v7910)
  t302 = extract<23:16>(v7910)
  t303 = extract<15:8>(v7910)
  t304 = extract<63:56>(v7941)
  t305 = extract<55:48>(v7941)
  t306 = extract<47:40>(v7941)
  t307 = extract<39:32>(v7941)
  t308 = extract<31:24>(v7941)
  t309 = extract<23:16>(v7941)
  t310 = extract<15:8>(v7941)
  t311 = extract<63:56>(v8039)
  t312 = extract<55:48>(v8039)
  t313 = extract<47:40>(v8039)
  t314 = extract<39:32>(v8039)
  t315 = extract<31:24>(v8039)
  t316 = extract<23:16>(v8039)
  t317 = extract<15:8>(v8039)
  t318 = extract<63:56>(v8160)
  t319 = extract<55:48>(v8160)
  t320 = extract<47:40>(v8160)
  t321 = extract<39:32>(v8160)
  t322 = extract<31:24>(v8160)
  t323 = extract<23:16>(v8160)
  t324 = extract<15:8>(v8160)
  t325 = extract<63:56>(v8324)
  t326 = extract<55:48>(v8324)
  t327 = extract<47:40>(v8324)
  t328 = extract<39:32>(v8324)
  t329 = extract<31:24>(v8324)
  t330 = extract<23:16>(v8324)
  t331 = extract<15:8>(v8324)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b01f4f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b9cd4b: mov rbp, rsp
    rbp = v2770;

    // 0x140b9cd55: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140b9cd5d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140b9cd66: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140b9cd72: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140b9cd7a: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140b9cdbe: mov r10, rax
    r10 = v2888;

    // 0x140b9cdc1: mov r8, rax
    r8 = v2888;

    // 0x140b9cdc4: mov rax, rdx
    rax = v2831;

    // 0x140b9cdc7: sub r10, rdx
    r10 = t1;

    // 0x140b9cdca: mov rdx, r10
    rdx = v2896;

    // 0x140b9cdcd: sub rdx, rcx
    rdx = t2;

    // 0x140b9cdda: add rsi, rdx
    rsi = t3;

    // 0x140b9cddd: imul rsi, rdi
    rsi = v2916;

    // 0x140b9cde1: add rcx, rax
    rcx = t4;

    // 0x140b9cde4: mov rdi, rax
    rdi = v2894;

    // 0x140b9cde7: add rcx, rsi
    rcx = t5;

    // 0x140b9ce10: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140b9ce1f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140b9ce2e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140b9ce3d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140b9ce4c: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140b9ce5b: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140b9ce79: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140b9ce88: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140b9ce97: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140b9cec0: mov rdx, r9
    rdx = v2833;

    // 0x140b9cee2: mov r15, rax
    r15 = v3170;

    // 0x140b9cef6: mov rsi, rdx
    rsi = v3130;

    // 0x140b9cf00: mov rax, rdi
    rax = v2936;

    // 0x140b9cf0a: mov rcx, rdi
    rcx = v2936;

    // 0x140b9cf0d: sub rcx, r8
    rcx = t6;

    // 0x140b9cf10: add rcx, r9
    rcx = t7;

    // 0x140b9cf1d: add rdx, rcx
    rdx = t8;

    // 0x140b9cf31: mov rcx, r10
    rcx = v2896;

    // 0x140b9cf34: sub rcx, rdi
    rcx = t9;

    // 0x140b9cf41: add rbx, rcx
    rbx = t10;

    // 0x140b9cf58: sub r11, rax
    r11 = t11;

    // 0x140b9cf5b: mov rcx, r11
    rcx = v3299;

    // 0x140b9cf5e: sub rcx, r14
    rcx = t12;

    // 0x140b9cf72: add r12, rcx
    r12 = t13;

    // 0x140b9cf79: mov rsi, qword ptr [rdx + r8]
    rsi = v2957;

    // 0x140b9cf87: mov r13, rsi
    r13 = v3342;

    // 0x140b9cf91: mov rcx, r13
    rcx = v3355;

    // 0x140b9cf98: mov rdx, r13
    rdx = v3355;

    // 0x140b9cfac: mov r15, rsi
    r15 = v3342;

    // 0x140b9cfb6: mov rcx, r15
    rcx = v3395;

    // 0x140b9cfbd: mov rax, r15
    rax = v3395;

    // 0x140b9cfd8: mov rdi, rax
    rdi = v3442;

    // 0x140b9cff2: mov r8, rsi
    r8 = v3342;

    // 0x140b9d003: mov rcx, rsi
    rcx = v3486;

    // 0x140b9d00a: mov r15, rsi
    r15 = v3486;

    // 0x140b9d02f: mov r13, qword ptr [rbp - 8]
    r13 = v2875;

    // 0x140b9d033: imul rbx, r13
    rbx = v3280;

    // 0x140b9d049: mov rsi, r8
    rsi = v3466;

    // 0x140b9d053: mov rcx, rsi
    rcx = v3586;

    // 0x140b9d05a: mov r15, rsi
    r15 = v3586;

    // 0x140b9d085: mov rcx, rax
    rcx = v3647;

    // 0x140b9d088: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3250;

    // 0x140b9d08f: sub r14, rbx
    r14 = t14;

    // 0x140b9d09c: add rax, r14
    rax = t15;

    // 0x140b9d0a3: mov r14, rcx
    r14 = v3654;

    // 0x140b9d0a6: add rax, r12
    rax = v3676;

    // 0x140b9d0a9: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2936;

    // 0x140b9d0b0: add rdx, rsi
    rdx = t16;

    // 0x140b9d0b3: add rdx, rbx
    rdx = t17;

    // 0x140b9d0b6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3170;

    // 0x140b9d0be: add rdx, rax
    rdx = v3708;

    // 0x140b9d0cf: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3130;

    // 0x140b9d0d9: sub r10, rdi
    r10 = t18;

    // 0x140b9d0e6: add rax, r10
    rax = t19;

    // 0x140b9d0e9: sub r11, r9
    r11 = t20;

    // 0x140b9d0f6: add rcx, r11
    rcx = t21;

    // 0x140b9d0f9: imul rax, r13
    rax = v3762;

    // 0x140b9d100: sub r9, rax
    r9 = t22;

    // 0x140b9d10d: add rdx, r9
    rdx = t23;

    // 0x140b9d118: add rdx, rcx
    rdx = v3810;

    // 0x140b9d11b: add rdi, rsi
    rdi = t24;

    // 0x140b9d11e: add rdi, rax
    rdi = t25;

    // 0x140b9d125: add rdi, rdx
    rdi = v3849;

    // 0x140b9d136: mov r9, r8
    r9 = v3743;

    // 0x140b9d159: imul rdi, r13
    rdi = v3910;

    // 0x140b9d188: mov rsi, rdx
    rsi = v3969;

    // 0x140b9d19c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2991;

    // 0x140b9d1e1: sub rax, rcx
    rax = v4063;

    // 0x140b9d1f5: add rsi, rdx
    rsi = v4081;

    // 0x140b9d1fb: add rdi, rcx
    rdi = v4101;

    // 0x140b9d202: add rdi, rsi
    rdi = v4109;

    // 0x140b9d20e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3017;

    // 0x140b9d215: mov rsi, rcx
    rsi = v4142;

    // 0x140b9d21b: mov rdx, rcx
    rdx = v4142;

    // 0x140b9d21e: mov r15, rcx
    r15 = v4142;

    // 0x140b9d22f: mov rcx, r10
    rcx = v4171;

    // 0x140b9d23d: mov rax, r14
    rax = v4184;

    // 0x140b9d24b: add rax, r12
    rax = v4197;

    // 0x140b9d24e: mov r13, rax
    r13 = v4201;

    // 0x140b9d251: add rax, rcx
    rax = v4177;

    // 0x140b9d271: add r8, r8
    r8 = v4237;

    // 0x140b9d27e: add rax, rbx
    rax = v4252;

    // 0x140b9d281: mov r11, rax
    r11 = v4254;

    // 0x140b9d284: sub rax, r8
    rax = v4254;

    // 0x140b9d290: mov rsi, r15
    rsi = v4155;

    // 0x140b9d2c8: mov rdx, rcx
    rdx = v4228;

    // 0x140b9d316: mov rax, qword ptr [rbp - 0xe8]
    rax = v3004;

    // 0x140b9d320: mov rcx, rdx
    rcx = v4480;

    // 0x140b9d340: mov r13, r9
    r13 = v3882;

    // 0x140b9d346: mov r9, qword ptr [rbp - 8]
    r9 = v2875;

    // 0x140b9d34a: imul rdx, r9
    rdx = v4520;

    // 0x140b9d36e: mov rdi, rax
    rdi = v4581;

    // 0x140b9d37b: mov rdx, r15
    rdx = v4155;

    // 0x140b9d37e: xor rdx, rax
    rdx = v4591;

    // 0x140b9d385: mov rcx, rdx
    rcx = v4602;

    // 0x140b9d38c: mov r10, rdx
    r10 = v4602;

    // 0x140b9d39b: add rdi, rsi
    rdi = v4589;

    // 0x140b9d3b3: mov rdx, r15
    rdx = v4155;

    // 0x140b9d3b6: xor rdx, rax
    rdx = v4665;

    // 0x140b9d3bd: mov rcx, rdx
    rcx = v4676;

    // 0x140b9d3c4: mov rbx, rdx
    rbx = v4676;

    // 0x140b9d3d8: mov r8, r15
    r8 = v4155;

    // 0x140b9d3db: xor r8, rsi
    r8 = v4705;

    // 0x140b9d3e2: mov rcx, r8
    rcx = v4716;

    // 0x140b9d3e9: mov r11, r8
    r11 = v4716;

    // 0x140b9d43e: mov r8, r15
    r8 = v4155;

    // 0x140b9d441: xor r8, rsi
    r8 = v4831;

    // 0x140b9d448: mov rcx, r8
    rcx = v4842;

    // 0x140b9d44f: mov r11, r8
    r11 = v4842;

    // 0x140b9d48f: mov rsi, r15
    rsi = v4155;

    // 0x140b9d492: xor rsi, rdx
    rsi = v4934;

    // 0x140b9d499: mov rcx, rsi
    rcx = v4945;

    // 0x140b9d4a0: mov r8, rsi
    r8 = v4945;

    // 0x140b9d4d3: mov rdi, rdx
    rdi = v5029;

    // 0x140b9d4e0: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2965;

    // 0x140b9d4e7: mov r8, r10
    r8 = v5035;

    // 0x140b9d4f1: mov rcx, r8
    rcx = v5046;

    // 0x140b9d4f8: mov rdx, r8
    rdx = v5046;

    // 0x140b9d51c: mov r8, r10
    r8 = v5035;

    // 0x140b9d51f: mov r14, r10
    r14 = v5035;

    // 0x140b9d529: mov rcx, r8
    rcx = v5117;

    // 0x140b9d530: mov r11, r8
    r11 = v5117;

    // 0x140b9d548: mov rdi, r9
    rdi = v4547;

    // 0x140b9d55b: sub r10, rax
    r10 = v5183;

    // 0x140b9d55e: imul r10, rcx
    r10 = v5185;

    // 0x140b9d585: mov rsi, r14
    rsi = v5108;

    // 0x140b9d58f: mov rcx, rsi
    rcx = v5244;

    // 0x140b9d596: mov r8, rsi
    r8 = v5244;

    // 0x140b9d5cd: mov r8, r14
    r8 = v5108;

    // 0x140b9d5d0: mov r15, r14
    r15 = v5108;

    // 0x140b9d5da: mov rcx, r8
    rcx = v5333;

    // 0x140b9d5e1: mov r14, r8
    r14 = v5333;

    // 0x140b9d61f: mov rdi, rcx
    rdi = v5427;

    // 0x140b9d633: mov rsi, r15
    rsi = v5324;

    // 0x140b9d63d: mov rcx, rsi
    rcx = v5458;

    // 0x140b9d644: mov r8, rsi
    r8 = v5458;

    // 0x140b9d65c: add r10, rax
    r10 = v5193;

    // 0x140b9d65f: mov rax, r8
    rax = v5498;

    // 0x140b9d680: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2978;

    // 0x140b9d687: mov rdx, rsi
    rdx = v5550;

    // 0x140b9d68a: xor rdx, rax
    rdx = t26;

    // 0x140b9d68d: imul rdx, rax
    rdx = t27;

    // 0x140b9d691: mov rcx, rdx
    rcx = v5561;

    // 0x140b9d694: shr rcx, 0x3c
    rcx = t28;

    // 0x140b9d698: mov r8, rdx
    r8 = v5561;

    // 0x140b9d69b: shr r8, 0x20
    r8 = t29;

    // 0x140b9d69f: shr r8, cl
    r8 = t30;

    // 0x140b9d6a2: add r12, r10
    r12 = v5516;

    // 0x140b9d6a5: xor r8, rdx
    r8 = t31;

    // 0x140b9d6a8: imul r8, rax
    r8 = t32;

    // 0x140b9d6b6: mov rdx, rsi
    rdx = v5550;

    // 0x140b9d6b9: mov rdi, rsi
    rdi = v5550;

    // 0x140b9d6bc: xor rdx, rax
    rdx = t33;

    // 0x140b9d6bf: imul rdx, rax
    rdx = t34;

    // 0x140b9d6c3: mov rcx, rdx
    rcx = v5622;

    // 0x140b9d6c6: shr rcx, 0x3c
    rcx = t35;

    // 0x140b9d6ca: mov rsi, rdx
    rsi = v5622;

    // 0x140b9d6cd: shr rsi, 0x20
    rsi = t36;

    // 0x140b9d6d1: shr rsi, cl
    rsi = t37;

    // 0x140b9d6d4: xor rsi, rdx
    rsi = t38;

    // 0x140b9d6d7: imul rsi, rax
    rsi = t39;

    // 0x140b9d6db: xor rsi, r8
    rsi = t40;

    // 0x140b9d6e8: xor rax, rsi
    rax = t41;

    // 0x140b9d6f5: mov r10, rdi
    r10 = v5613;

    // 0x140b9d6f8: xor r10, rsi
    r10 = t42;

    // 0x140b9d6fb: imul r10, rsi
    r10 = t43;

    // 0x140b9d6ff: mov rcx, r10
    rcx = v5689;

    // 0x140b9d702: shr rcx, 0x3c
    rcx = t44;

    // 0x140b9d706: mov rdx, r10
    rdx = v5689;

    // 0x140b9d709: shr rdx, 0x20
    rdx = t45;

    // 0x140b9d70d: shr rdx, cl
    rdx = t46;

    // 0x140b9d710: xor rdx, r10
    rdx = t47;

    // 0x140b9d713: imul rdx, rsi
    rdx = t48;

    // 0x140b9d717: xor rdx, r8
    rdx = t49;

    // 0x140b9d724: mov r10, rdi
    r10 = v5613;

    // 0x140b9d727: xor r10, rsi
    r10 = t50;

    // 0x140b9d72a: imul r10, rsi
    r10 = t51;

    // 0x140b9d72e: mov rcx, r10
    rcx = v5747;

    // 0x140b9d731: shr rcx, 0x3c
    rcx = t52;

    // 0x140b9d735: mov r14, r10
    r14 = v5747;

    // 0x140b9d738: shr r14, 0x20
    r14 = t53;

    // 0x140b9d73c: shr r14, cl
    r14 = t54;

    // 0x140b9d749: xor rcx, rdx
    rcx = t55;

    // 0x140b9d74c: or rcx, rax
    rcx = t56;

    // 0x140b9d74f: xor r14, r10
    r14 = t57;

    // 0x140b9d752: imul r14, rsi
    r14 = t58;

    // 0x140b9d756: xor r14, r8
    r14 = t59;

    // 0x140b9d763: xor rdx, r14
    rdx = t60;

    // 0x140b9d766: mov r9, qword ptr [rbp - 0x50]
    r9 = v3969;

    // 0x140b9d76d: mov r11, r13
    r11 = v4537;

    // 0x140b9d78e: or rdx, rcx
    rdx = t61;

    // 0x140b9d791: sete sil
    rsi = t62;

    // 0x140b9d795: mov r10, rsi
    r10 = v5873;

    // 0x140b9d7a2: mov rsi, rdi
    rsi = v5613;

    // 0x140b9d7a5: xor rsi, rdx
    rsi = t63;

    // 0x140b9d7a8: imul rsi, rdx
    rsi = t64;

    // 0x140b9d7ac: mov rcx, rsi
    rcx = v5888;

    // 0x140b9d7af: shr rcx, 0x3c
    rcx = t65;

    // 0x140b9d7b3: mov rdi, rsi
    rdi = v5888;

    // 0x140b9d7b6: shr rdi, 0x20
    rdi = t66;

    // 0x140b9d7ba: shr rdi, cl
    rdi = t67;

    // 0x140b9d7c0: mov r14, r10
    r14 = v5917;

    // 0x140b9d7c3: xor rdi, rsi
    rdi = t68;

    // 0x140b9d7c6: imul rdi, rdx
    rdi = t69;

    // 0x140b9d7ca: xor rdi, r8
    rdi = t70;

    // 0x140b9d7d1: mov rdx, rdi
    rdx = v5937;

    // 0x140b9d7d4: sub rdx, r12
    rdx = t71;

    // 0x140b9d7d7: sub rdx, rax
    rdx = v5957;

    // 0x140b9d7e4: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3342;

    // 0x140b9d7eb: mov r10, rbx
    r10 = v5975;

    // 0x140b9d7f5: mov rcx, r10
    rcx = v5986;

    // 0x140b9d7fc: mov r9, r10
    r9 = v5986;

    // 0x140b9d810: add r8, rdx
    r8 = t72;

    // 0x140b9d824: mov rsi, rbx
    rsi = v5975;

    // 0x140b9d82e: mov rcx, rsi
    rcx = v6047;

    // 0x140b9d835: mov r10, rsi
    r10 = v6047;

    // 0x140b9d860: mov r15, rbx
    r15 = v5975;

    // 0x140b9d86a: mov rcx, r15
    rcx = v6114;

    // 0x140b9d871: mov rsi, r15
    rsi = v6114;

    // 0x140b9d88f: mov r15, rbx
    r15 = v5975;

    // 0x140b9d899: mov rcx, r15
    rcx = v6172;

    // 0x140b9d8a0: mov r13, r15
    r13 = v6172;

    // 0x140b9d8d1: mov r13, r14
    r13 = v5924;

    // 0x140b9d8df: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3170;

    // 0x140b9d8e5: mov r14, r11
    r14 = v5823;

    // 0x140b9d8ef: add r9, r12
    r9 = v5590;

    // 0x140b9d918: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3722;

    // 0x140b9d91c: mov rsi, qword ptr [rcx + rdx]
    rsi = v2957;

    // 0x140b9d93b: mov r15, rbx
    r15 = v5975;

    // 0x140b9d945: mov rcx, r15
    rcx = v6353;

    // 0x140b9d94c: mov rdi, r15
    rdi = v6353;

    // 0x140b9d965: mov rcx, rdi
    rcx = v6393;

    // 0x140b9d96b: sub rcx, rax
    rcx = v6413;

    // 0x140b9d96e: sub rcx, r8
    rcx = v6421;

    // 0x140b9d971: sub rcx, r10
    rcx = v6429;

    // 0x140b9d985: add r9, r10
    r9 = v6455;

    // 0x140b9d999: mov r12, r11
    r12 = v6335;

    // 0x140b9d99c: add rbx, rax
    rbx = v6473;

    // 0x140b9d9a3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2805;

    // 0x140b9d9a7: sub rdi, rsi
    rdi = t73;

    // 0x140b9d9aa: mov rdx, rdi
    rdx = v6508;

    // 0x140b9d9c2: lea rax, [rdx + rsi]
    rax = v6322;

    // 0x140b9d9d6: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6543;

    // 0x140b9d9db: add rdx, rcx
    rdx = v6551;

    // 0x140b9d9de: sub rdi, rdx
    rdi = t74;

    // 0x140b9d9eb: mov r8, rsi
    r8 = v6322;

    // 0x140b9d9f8: mov r11, rdx
    r11 = v6590;

    // 0x140b9da0e: mov r9, r13
    r9 = v6244;

    // 0x140b9da11: or r9, qword ptr [rbp - 0x20]
    r9 = v5842;

    // 0x140b9da19: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5427;

    // 0x140b9da20: or r9, r14
    r9 = v6638;

    // 0x140b9da2b: add r8, r9
    r8 = v6651;

    // 0x140b9da2e: mov r15, rsi
    r15 = v6322;

    // 0x140b9da59: mov r10, qword ptr [rbp - 0x70]
    r10 = v3861;

    // 0x140b9da5d: mov rsi, qword ptr [rsi + r10]
    rsi = v2957;

    // 0x140b9da73: mov r10, qword ptr [rbp - 0x60]
    r10 = v4121;

    // 0x140b9da77: mov r11, qword ptr [rbp - 0x40]
    r11 = v4635;

    // 0x140b9da93: sub rdx, r9
    rdx = v6774;

    // 0x140b9da99: mov rax, rdi
    rax = v6563;

    // 0x140b9da9c: sub rax, r9
    rax = v6813;

    // 0x140b9da9f: mov rsi, qword ptr [rbp - 8]
    rsi = v6294;

    // 0x140b9daa7: add r8, rdx
    r8 = v6653;

    // 0x140b9daaa: sub rax, rdx
    rax = v6815;

    // 0x140b9dab1: mov rdi, r12
    rdi = v6485;

    // 0x140b9dab4: add rax, r8
    rax = v6829;

    // 0x140b9dab7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2673;

    // 0x140b9dac5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5220;

    // 0x140b9dada: mov r15, qword ptr [rbp - 0x28]
    r15 = v2792;

    // 0x140b9dafe: sub r15, rdx
    r15 = v6894;

    // 0x140b9db0e: mov r11, r15
    r11 = v6948;

    // 0x140b9db15: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5842;

    // 0x140b9db1d: mov r10, r9
    r10 = v6981;

    // 0x140b9db40: add r9, r15
    r9 = v7004;

    // 0x140b9db43: imul r9, qword ptr [rbp - 0x30]
    r9 = v7006;

    // 0x140b9db64: sub r15, r9
    r15 = v7029;

    // 0x140b9db78: mov r9, rax
    r9 = v7080;

    // 0x140b9db84: mov r14, rcx
    r14 = v6885;

    // 0x140b9db87: mov r12, qword ptr [rbp - 0x108]
    r12 = v5307;

    // 0x140b9db8e: or r14, r12
    r14 = v7106;

    // 0x140b9db94: or r14, rax
    r14 = v7110;

    // 0x140b9db97: or r12, rax
    r12 = v7108;

    // 0x140b9db9d: mov rax, qword ptr [rbp - 0x50]
    rax = v5937;

    // 0x140b9dba1: add rax, r11
    rax = t75;

    // 0x140b9dba4: sub rax, r10
    rax = v7142;

    // 0x140b9dbb1: add rcx, rax
    rcx = t76;

    // 0x140b9dbb4: mov rax, qword ptr [rbp - 0x100]
    rax = v5924;

    // 0x140b9dbbb: or r12, rax
    r12 = v7133;

    // 0x140b9dbbe: mov r11, r12
    r11 = v7170;

    // 0x140b9dbc9: sub r15, r9
    r15 = v7062;

    // 0x140b9dbe1: or rax, rsi
    rax = v6823;

    // 0x140b9dbe4: or r14, rax
    r14 = v7119;

    // 0x140b9dbee: or r14, rdi
    r14 = v7234;

    // 0x140b9dbfb: imul rcx, r14
    rcx = v7259;

    // 0x140b9dc0c: imul r9, qword ptr [rbp - 0x88]
    r9 = v2818;

    // 0x140b9dc18: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3130;

    // 0x140b9dc31: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3939;

    // 0x140b9dc38: or rcx, rsi
    rcx = v7316;

    // 0x140b9dc3b: or rcx, rax
    rcx = v7318;

    // 0x140b9dc3e: or rcx, rdi
    rcx = v7325;

    // 0x140b9dc4b: imul rax, rcx
    rax = v7339;

    // 0x140b9dc5c: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v2965;

    // 0x140b9dc76: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2978;

    // 0x140b9dc7d: imul rax, r10
    rax = t77;

    // 0x140b9dc81: imul r11, r10
    r11 = v7374;

    // 0x140b9dc93: imul rbx, r11
    rbx = t78;

    // 0x140b9dc97: add rbx, rax
    rbx = t79;

    // 0x140b9dc9a: imul r11, rcx
    r11 = t80;

    // 0x140b9dc9e: imul rdi, r10
    rdi = t81;

    // 0x140b9dcac: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3342;

    // 0x140b9dcb3: mov rax, r8
    rax = v7410;

    // 0x140b9dcbd: mov rcx, rax
    rcx = v7421;

    // 0x140b9dcc4: mov rsi, rax
    rsi = v7421;

    // 0x140b9dccb: shr rsi, cl
    rsi = v7436;

    // 0x140b9dcce: add r11, rdi
    r11 = t82;

    // 0x140b9dce2: mov rcx, r8
    rcx = v7467;

    // 0x140b9dce9: mov rdx, r8
    rdx = v7467;

    // 0x140b9dd17: and r10, 0xffffffffffffff00
    r10 = t83;

    // 0x140b9dd21: add rax, r10
    rax = t84;

    // 0x140b9dd30: or rdx, r10
    rdx = t85;

    // 0x140b9dd3d: imul rsi, rdx
    rsi = t86;

    // 0x140b9dd41: add rax, r11
    rax = t87;

    // 0x140b9dd44: mov r8, qword ptr [rbp - 8]
    r8 = v6294;

    // 0x140b9dd4c: sub r11, rax
    r11 = v7450;

    // 0x140b9dd4f: add r11, rsi
    r11 = t88;

    // 0x140b9dd52: add rax, rbx
    rax = v7392;

    // 0x140b9dd55: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6849;

    // 0x140b9dd60: add rax, r11
    rax = v7628;

    // 0x140b9dd63: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x140b9dd71: mov rax, qword ptr [rbp - 0x98]
    rax = v4818;

    // 0x140b9dd86: mov rbx, qword ptr [rbp - 0x110]
    rbx = v5016;

    // 0x140b9dd90: mov r10, qword ptr [rbp - 0x30]
    r10 = v5165;

    // 0x140b9dd97: or rax, r8
    rax = v7694;

    // 0x140b9dd9a: mov r12, qword ptr [rbp - 0x10]
    r12 = v6620;

    // 0x140b9dd9e: or rax, r12
    rax = v7701;

    // 0x140b9dda1: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5427;

    // 0x140b9dda8: or rax, r11
    rax = v7710;

    // 0x140b9ddab: or rax, r9
    rax = v7719;

    // 0x140b9ddb8: imul rdx, rax
    rdx = v7733;

    // 0x140b9ddc9: imul rsi, qword ptr [rbp - 0xd8]
    rsi = v2991;

    // 0x140b9ddd8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3017;

    // 0x140b9dddf: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4480;

    // 0x140b9dde6: sub rdi, rsi
    rdi = v7766;

    // 0x140b9dde9: imul rdi, r10
    rdi = v7768;

    // 0x140b9de02: add rdx, rdi
    rdx = v7776;

    // 0x140b9de05: add rsi, rdx
    rsi = v7798;

    // 0x140b9de08: mov r10, r12
    r10 = v7708;

    // 0x140b9de0b: or r10, r8
    r10 = v7606;

    // 0x140b9de0e: or r10, r9
    r10 = v7636;

    // 0x140b9de18: add rdx, rsi
    rdx = v7806;

    // 0x140b9de2c: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3030;

    // 0x140b9de33: imul rdx, rsi
    rdx = t89;

    // 0x140b9de3b: mov r8, r9
    r8 = v7636;

    // 0x140b9de3e: add rdx, rsi
    rdx = v7863;

    // 0x140b9de52: imul rdx, r14
    rdx = v7894;

    // 0x140b9de63: imul rsi, qword ptr [rbp - 0x140]
    rsi = v3043;

    // 0x140b9de7c: imul rdx, rax
    rdx = v7925;

    // 0x140b9de8d: imul rax, qword ptr [rbp - 0xe0]
    rax = v2936;

    // 0x140b9dea6: imul rax, r14
    rax = v7956;

    // 0x140b9dec6: mov r12, rcx
    r12 = v7650;

    // 0x140b9dec9: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3069;

    // 0x140b9ded0: sub rdx, r13
    rdx = t90;

    // 0x140b9dedd: add rax, rdx
    rax = t91;

    // 0x140b9dee0: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3140;

    // 0x140b9dee7: or rdx, qword ptr [rbp - 0x88]
    rdx = v8009;

    // 0x140b9deee: or rdx, r9
    rdx = v8011;

    // 0x140b9def1: imul rdx, rax
    rdx = v8001;

    // 0x140b9df02: add rax, rdx
    rax = t92;

    // 0x140b9df0c: mov r9, rbx
    r9 = v7683;

    // 0x140b9df0f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5165;

    // 0x140b9df16: or r9, qword ptr [rbp - 0x98]
    r9 = v8062;

    // 0x140b9df2b: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3082;

    // 0x140b9df32: imul rcx, rdi
    rcx = t93;

    // 0x140b9df36: imul r9, rdi
    r9 = v8080;

    // 0x140b9df44: mov rsi, r9
    rsi = v8086;

    // 0x140b9df47: imul rsi, rdx
    rsi = t94;

    // 0x140b9df4b: add rsi, rcx
    rsi = t95;

    // 0x140b9df4e: imul r9, rax
    r9 = t96;

    // 0x140b9df5c: imul rax, rdi
    rax = t97;

    // 0x140b9df60: imul rdi, rdx
    rdi = t98;

    // 0x140b9df64: add rax, r9
    rax = t99;

    // 0x140b9df67: add rdi, r9
    rdi = t100;

    // 0x140b9df6e: add rsi, rax
    rsi = v8098;

    // 0x140b9df71: sub rdi, rax
    rdi = v8128;

    // 0x140b9df78: add rdi, rsi
    rdi = v8140;

    // 0x140b9df8d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5075;

    // 0x140b9df98: or rcx, rbx
    rcx = v8060;

    // 0x140b9dfa5: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3095;

    // 0x140b9dfac: imul rdx, rsi
    rdx = t101;

    // 0x140b9dfb0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6720;

    // 0x140b9dfb4: sub rsi, rdi
    rsi = t102;

    // 0x140b9dfb7: imul rcx, rsi
    rcx = v8204;

    // 0x140b9dfbb: sub rdx, rdi
    rdx = t103;

    // 0x140b9dfbe: sub rdx, rcx
    rdx = t104;

    // 0x140b9dfc5: add rdx, rcx
    rdx = v8212;

    // 0x140b9dfc8: add rdi, rdx
    rdi = t105;

    // 0x140b9dfcb: sub rsi, rdx
    rsi = t106;

    // 0x140b9dfce: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6620;

    // 0x140b9dfd6: add rdi, rcx
    rdi = v8244;

    // 0x140b9dfd9: add rdx, rcx
    rdx = v8236;

    // 0x140b9dfdc: sub rsi, rcx
    rsi = v8252;

    // 0x140b9dfdf: neg rdx
    rdx = t107;

    // 0x140b9dfe2: mov r9, qword ptr [rbp - 8]
    r9 = v6294;

    // 0x140b9dfea: add rdi, rdx
    rdi = v8266;

    // 0x140b9dfed: sub rsi, rdx
    rsi = v8282;

    // 0x140b9dff4: add rsi, rdi
    rsi = v8304;

    // 0x140b9dfff: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6948;

    // 0x140b9e007: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6981;

    // 0x140b9e00b: sub rcx, rdx
    rcx = v8345;

    // 0x140b9e00e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7179;

    // 0x140b9e012: sub rcx, rsi
    rcx = v8355;

    // 0x140b9e015: mov rdi, rcx
    rdi = v8365;

    // 0x140b9e025: add rdx, qword ptr [rbp - 0x58]
    rdx = v6912;

    // 0x140b9e029: add rdx, rsi
    rdx = v8363;

    // 0x140b9e02c: mov rsi, rdx
    rsi = v8393;

    // 0x140b9e039: add rdx, rsi
    rdx = v8403;

    // 0x140b9e040: add rdx, rcx
    rdx = v8405;

    // 0x140b9e05d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6929;

    // 0x140b9e070: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7212;

    // 0x140b9e074: sub r15, rsi
    r15 = v7194;

    // 0x140b9e088: sub r15, rcx
    r15 = v8472;

    // 0x140b9e09c: add rax, qword ptr [rbp - 0xe8]
    rax = v3004;

    // 0x140b9e0a7: add rax, qword ptr [rbp - 0x60]
    rax = v8524;

    // 0x140b9e0ab: add rax, qword ptr [rbp - 0x48]
    rax = v8532;

    // 0x140b9e0af: add rax, rsi
    rax = v8540;

    // 0x140b9e0b2: add rax, rcx
    rax = v8548;

    // 0x140b9e0b5: add rax, rdx
    rax = v8556;

    // 0x140b9e0d0: pop rbp
    rbp = v2057;

    // 0x1403ad869: mov rsp, r12
    rsp = v7987;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6851;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7275;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7355;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7642;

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
    rax = v7842;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7875;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7910;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7941;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7972;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8039;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8160;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8324;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ad879: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t108;
    *(uint8_t*)0x7fff001fee4e = t109;
    *(uint8_t*)0x7fff001fee4d = t110;
    *(uint8_t*)0x7fff001fee4c = t111;
    *(uint8_t*)0x7fff001fee4b = t112;
    *(uint8_t*)0x7fff001fee4a = t113;
    *(uint8_t*)0x7fff001fee49 = t114;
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
    *(uint8_t*)0x7fff001fee77 = t115;
    *(uint8_t*)0x7fff001fee76 = t116;
    *(uint8_t*)0x7fff001fee75 = t117;
    *(uint8_t*)0x7fff001fee74 = t118;
    *(uint8_t*)0x7fff001fee73 = t119;
    *(uint8_t*)0x7fff001fee72 = t120;
    *(uint8_t*)0x7fff001fee71 = t121;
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
    *(uint8_t*)0x7fff001fee97 = t122;
    *(uint8_t*)0x7fff001fee96 = t123;
    *(uint8_t*)0x7fff001fee95 = t124;
    *(uint8_t*)0x7fff001fee94 = t125;
    *(uint8_t*)0x7fff001fee93 = t126;
    *(uint8_t*)0x7fff001fee92 = t127;
    *(uint8_t*)0x7fff001fee91 = t128;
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
    *(uint8_t*)0x7fff001feecf = t129;
    *(uint8_t*)0x7fff001feece = t130;
    *(uint8_t*)0x7fff001feecd = t131;
    *(uint8_t*)0x7fff001feecc = t132;
    *(uint8_t*)0x7fff001feecb = t133;
    *(uint8_t*)0x7fff001feeca = t134;
    *(uint8_t*)0x7fff001feec9 = t135;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t136;
    *(uint8_t*)0x7fff001fee26 = t137;
    *(uint8_t*)0x7fff001fee25 = t138;
    *(uint8_t*)0x7fff001fee24 = t139;
    *(uint8_t*)0x7fff001fee23 = t140;
    *(uint8_t*)0x7fff001fee22 = t141;
    *(uint8_t*)0x7fff001fee21 = t142;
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
    *(uint8_t*)0x7fff001fef2f = t143;
    *(uint8_t*)0x7fff001fef2e = t144;
    *(uint8_t*)0x7fff001fef2d = t145;
    *(uint8_t*)0x7fff001fef2c = t146;
    *(uint8_t*)0x7fff001fef2b = t147;
    *(uint8_t*)0x7fff001fef2a = t148;
    *(uint8_t*)0x7fff001fef29 = t149;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t150;
    *(uint8_t*)0x7fff001fef3e = t151;
    *(uint8_t*)0x7fff001fef3d = t152;
    *(uint8_t*)0x7fff001fef3c = t153;
    *(uint8_t*)0x7fff001fef3b = t154;
    *(uint8_t*)0x7fff001fef3a = t155;
    *(uint8_t*)0x7fff001fef39 = t156;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t157;
    *(uint8_t*)0x7fff001fef46 = t158;
    *(uint8_t*)0x7fff001fef45 = t159;
    *(uint8_t*)0x7fff001fef44 = t160;
    *(uint8_t*)0x7fff001fef43 = t161;
    *(uint8_t*)0x7fff001fef42 = t162;
    *(uint8_t*)0x7fff001fef41 = t163;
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
    *(uint8_t*)0x7fff001fef67 = t164;
    *(uint8_t*)0x7fff001fef66 = t165;
    *(uint8_t*)0x7fff001fef65 = t166;
    *(uint8_t*)0x7fff001fef64 = t167;
    *(uint8_t*)0x7fff001fef63 = t168;
    *(uint8_t*)0x7fff001fef62 = t169;
    *(uint8_t*)0x7fff001fef61 = t170;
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
    *(uint8_t*)0x7fff001fef97 = t171;
    *(uint8_t*)0x7fff001fef96 = t172;
    *(uint8_t*)0x7fff001fef95 = t173;
    *(uint8_t*)0x7fff001fef94 = t174;
    *(uint8_t*)0x7fff001fef93 = t175;
    *(uint8_t*)0x7fff001fef92 = t176;
    *(uint8_t*)0x7fff001fef91 = t177;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t178;
    *(uint8_t*)0x7fff001fef9e = t179;
    *(uint8_t*)0x7fff001fef9d = t180;
    *(uint8_t*)0x7fff001fef9c = t181;
    *(uint8_t*)0x7fff001fef9b = t182;
    *(uint8_t*)0x7fff001fef9a = t183;
    *(uint8_t*)0x7fff001fef99 = t184;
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
    *(uint8_t*)0x7fff001fefb7 = t185;
    *(uint8_t*)0x7fff001fefb6 = t186;
    *(uint8_t*)0x7fff001fefb5 = t187;
    *(uint8_t*)0x7fff001fefb4 = t188;
    *(uint8_t*)0x7fff001fefb3 = t189;
    *(uint8_t*)0x7fff001fefb2 = t190;
    *(uint8_t*)0x7fff001fefb1 = t191;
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

    // 0x140455dda: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b01f60: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b01f71: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b9cd4a: push rbp
    *(uint8_t*)0x7fff001fee37 = t164;
    *(uint8_t*)0x7fff001fee36 = t165;
    *(uint8_t*)0x7fff001fee35 = t166;
    *(uint8_t*)0x7fff001fee34 = t167;
    *(uint8_t*)0x7fff001fee33 = t168;
    *(uint8_t*)0x7fff001fee32 = t169;
    *(uint8_t*)0x7fff001fee31 = t170;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b9cd59: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x140b9cd62: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t192;
    *(uint8_t*)0x7fff001fedbe = t193;
    *(uint8_t*)0x7fff001fedbd = t194;
    *(uint8_t*)0x7fff001fedbc = t195;
    *(uint8_t*)0x7fff001fedbb = t196;
    *(uint8_t*)0x7fff001fedba = t197;
    *(uint8_t*)0x7fff001fedb9 = t198;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x140b9cd6b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t199;
    *(uint8_t*)0x7fff001fedae = t200;
    *(uint8_t*)0x7fff001fedad = t201;
    *(uint8_t*)0x7fff001fedac = t202;
    *(uint8_t*)0x7fff001fedab = t203;
    *(uint8_t*)0x7fff001fedaa = t204;
    *(uint8_t*)0x7fff001feda9 = t205;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x140b9cd99: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3f850c20b032541f;

    // 0x140b9cdac: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3f850c20b0325420;

    // 0x140b9cdb3: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2875;

    // 0x140b9ce09: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v2965;

    // 0x140b9ce18: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t206;
    *(uint8_t*)0x7fff001fed7e = t207;
    *(uint8_t*)0x7fff001fed7d = t208;
    *(uint8_t*)0x7fff001fed7c = t209;
    *(uint8_t*)0x7fff001fed7b = t210;
    *(uint8_t*)0x7fff001fed7a = t211;
    *(uint8_t*)0x7fff001fed79 = t212;
    *(uint64_t*)0x7fff001fed78 = v2978;

    // 0x140b9ce27: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2991;

    // 0x140b9ce36: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3004;

    // 0x140b9ce45: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3017;

    // 0x140b9ce54: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t213;
    *(uint8_t*)0x7fff001fecfe = t214;
    *(uint8_t*)0x7fff001fecfd = t215;
    *(uint8_t*)0x7fff001fecfc = t216;
    *(uint8_t*)0x7fff001fecfb = t217;
    *(uint8_t*)0x7fff001fecfa = t218;
    *(uint8_t*)0x7fff001fecf9 = t219;
    *(uint64_t*)0x7fff001fecf8 = v3030;

    // 0x140b9ce63: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t220;
    *(uint8_t*)0x7fff001fecf6 = t221;
    *(uint8_t*)0x7fff001fecf5 = t222;
    *(uint8_t*)0x7fff001fecf4 = t223;
    *(uint8_t*)0x7fff001fecf3 = t224;
    *(uint8_t*)0x7fff001fecf2 = t225;
    *(uint8_t*)0x7fff001fecf1 = t226;
    *(uint64_t*)0x7fff001fecf0 = v3043;

    // 0x140b9ce72: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3056;

    // 0x140b9ce81: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t227;
    *(uint8_t*)0x7fff001fecde = t228;
    *(uint8_t*)0x7fff001fecdd = t229;
    *(uint8_t*)0x7fff001fecdc = t230;
    *(uint8_t*)0x7fff001fecdb = t231;
    *(uint8_t*)0x7fff001fecda = t232;
    *(uint8_t*)0x7fff001fecd9 = t233;
    *(uint64_t*)0x7fff001fecd8 = v3069;

    // 0x140b9ce90: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t234;
    *(uint8_t*)0x7fff001fecd6 = t235;
    *(uint8_t*)0x7fff001fecd5 = t236;
    *(uint8_t*)0x7fff001fecd4 = t237;
    *(uint8_t*)0x7fff001fecd3 = t238;
    *(uint8_t*)0x7fff001fecd2 = t239;
    *(uint8_t*)0x7fff001fecd1 = t240;
    *(uint64_t*)0x7fff001fecd0 = v3082;

    // 0x140b9ce9f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t241;
    *(uint8_t*)0x7fff001fecce = t242;
    *(uint8_t*)0x7fff001feccd = t243;
    *(uint8_t*)0x7fff001feccc = t244;
    *(uint8_t*)0x7fff001feccb = t245;
    *(uint8_t*)0x7fff001fecca = t246;
    *(uint8_t*)0x7fff001fecc9 = t247;
    *(uint64_t*)0x7fff001fecc8 = v3095;

    // 0x140b9ceb0: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fecbf = 0xbb;
    *(uint8_t*)0x7fff001fecbe = 0x35;
    *(uint8_t*)0x7fff001fecbd = 0x68;
    *(uint8_t*)0x7fff001fecbc = 0x62;
    *(uint8_t*)0x7fff001fecbb = 0xfa;
    *(uint8_t*)0x7fff001fecba = 0xd5;
    *(uint8_t*)0x7fff001fecb9 = 0x7f;
    *(uint64_t*)0x7fff001fecb8 = v2957;

    // 0x140b9cec3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc1bf88a44360e6fb;

    // 0x140b9cec9: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3140;

    // 0x140b9cedc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc1bf88a44360e6fc;

    // 0x140b9cee5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3170;

    // 0x140b9cef9: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x64;
    *(uint8_t*)0x7fff001fed8e = 0x52;
    *(uint8_t*)0x7fff001fed8d = 0x19;
    *(uint8_t*)0x7fff001fed8c = 0xb8;
    *(uint8_t*)0x7fff001fed8b = 0x5c;
    *(uint8_t*)0x7fff001fed8a = 0x8e;
    *(uint8_t*)0x7fff001fed89 = 0x6e;
    *(uint64_t*)0x7fff001fed88 = v3130;

    // 0x140b9cf03: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t248;
    *(uint8_t*)0x7fff001fed56 = t249;
    *(uint8_t*)0x7fff001fed55 = t250;
    *(uint8_t*)0x7fff001fed54 = t251;
    *(uint8_t*)0x7fff001fed53 = t252;
    *(uint8_t*)0x7fff001fed52 = t253;
    *(uint8_t*)0x7fff001fed51 = t254;
    *(uint64_t*)0x7fff001fed50 = v2936;

    // 0x140b9cf2d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3250;

    // 0x140b9cf61: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x140b9cff5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xbb;
    *(uint8_t*)0x7fff001fed86 = 0x35;
    *(uint8_t*)0x7fff001fed85 = 0x68;
    *(uint8_t*)0x7fff001fed84 = 0x62;
    *(uint8_t*)0x7fff001fed83 = 0xfa;
    *(uint8_t*)0x7fff001fed82 = 0xd5;
    *(uint8_t*)0x7fff001fed81 = 0x7f;
    *(uint64_t*)0x7fff001fed80 = v3342;

    // 0x140b9d01e: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3453;

    // 0x140b9d078: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1e6a8eb737235806;

    // 0x140b9d0c1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
    *(uint64_t*)0x7fff001fee20 = v3722;

    // 0x140b9d114: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3688;

    // 0x140b9d128: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t262;
    *(uint8_t*)0x7fff001fedc6 = t263;
    *(uint8_t*)0x7fff001fedc5 = t264;
    *(uint8_t*)0x7fff001fedc4 = t265;
    *(uint8_t*)0x7fff001fedc3 = t266;
    *(uint8_t*)0x7fff001fedc2 = t267;
    *(uint8_t*)0x7fff001fedc1 = t268;
    *(uint64_t*)0x7fff001fedc0 = v3861;

    // 0x140b9d169: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe58edeb4fa64bf4f;

    // 0x140b9d16f: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3939;

    // 0x140b9d182: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe58edeb4fa64bf50;

    // 0x140b9d18b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3969;

    // 0x140b9d205: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4121;

    // 0x140b9d2d1: cmp r12, r13
    *(bytes<0>*)<sym> = v4197;

    // 0x140b9d2d8: cmp rcx, r13
    *(bytes<0>*)<sym> = v4228;

    // 0x140b9d2f4: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9d2fd: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9d30f: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xad;
    *(uint8_t*)0x7fff001fed16 = 0x13;
    *(uint8_t*)0x7fff001fed15 = 0x7;
    *(uint8_t*)0x7fff001fed14 = 0x36;
    *(uint8_t*)0x7fff001fed13 = 0x68;
    *(uint8_t*)0x7fff001fed12 = 0x5f;
    *(uint8_t*)0x7fff001fed11 = 0xeb;
    *(uint64_t*)0x7fff001fed10 = v4480;

    // 0x140b9d39e: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4635;

    // 0x140b9d404: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0xd6;
    *(uint8_t*)0x7fff001fed0e = 0x2f;
    *(uint8_t*)0x7fff001fed0d = 0xf5;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x1e;
    *(uint8_t*)0x7fff001fed0a = 0xc;
    *(uint8_t*)0x7fff001fed09 = 0xc2;
    *(uint64_t*)0x7fff001fed08 = v4767;

    // 0x140b9d42d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4818;

    // 0x140b9d476: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4905;

    // 0x140b9d4c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x642c775bf8116f36;

    // 0x140b9d4c9: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5016;

    // 0x140b9d504: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5075;

    // 0x140b9d54d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5165;

    // 0x140b9d577: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5220;

    // 0x140b9d5bc: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5307;

    // 0x140b9d608: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5396;

    // 0x140b9d622: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5427;

    // 0x140b9d658: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5498;

    // 0x140b9d784: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5842;

    // 0x140b9d7cd: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t269;
    *(uint8_t*)0x7fff001fede6 = t270;
    *(uint8_t*)0x7fff001fede5 = t271;
    *(uint8_t*)0x7fff001fede4 = t272;
    *(uint8_t*)0x7fff001fede3 = t273;
    *(uint8_t*)0x7fff001fede2 = t274;
    *(uint8_t*)0x7fff001fede1 = t275;
    *(uint64_t*)0x7fff001fede0 = v5937;

    // 0x140b9d8d4: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5924;

    // 0x140b9d903: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6294;

    // 0x140b9d961: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x24;
    *(uint8_t*)0x7fff001fee1e = 0xd8;
    *(uint8_t*)0x7fff001fee1d = 0xb0;
    *(uint8_t*)0x7fff001fee1c = 0x22;
    *(uint8_t*)0x7fff001fee1b = 0x3c;
    *(uint8_t*)0x7fff001fee1a = 0xf7;
    *(uint8_t*)0x7fff001fee19 = 0xfb;
    *(uint64_t*)0x7fff001fee18 = v6393;

    // 0x140b9d99f: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x93;
    *(uint8_t*)0x7fff001fedce = 0x76;
    *(uint8_t*)0x7fff001fedcd = 0x38;
    *(uint8_t*)0x7fff001fedcc = 0xce;
    *(uint8_t*)0x7fff001fedcb = 0x85;
    *(uint8_t*)0x7fff001fedca = 0xe7;
    *(uint8_t*)0x7fff001fedc9 = 0xce;
    *(uint64_t*)0x7fff001fedc8 = v6487;

    // 0x140b9da15: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6620;

    // 0x140b9da42: cmp rdx, r11
    *(bytes<0>*)<sym> = 0xffffffffabfd71f4;

    // 0x140b9da4c: cmp r11, r10
    *(bytes<0>*)<sym> = 0x62fad57f96;

    // 0x140b9da61: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xbb;
    *(uint8_t*)0x7fff001fedbe = 0x35;
    *(uint8_t*)0x7fff001fedbd = 0x68;
    *(uint8_t*)0x7fff001fedbc = 0x62;
    *(uint8_t*)0x7fff001fedbb = 0xfa;
    *(uint8_t*)0x7fff001fedba = 0xd5;
    *(uint8_t*)0x7fff001fedb9 = 0x7f;
    *(uint64_t*)0x7fff001fedb8 = v6720;

    // 0x140b9da7b: mov qword ptr [rsi + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0xad;
    *(uint8_t*)0x7fff001ff00e = 0x13;
    *(uint8_t*)0x7fff001ff00d = 0x7;
    *(uint8_t*)0x7fff001ff00c = 0x36;
    *(uint8_t*)0x7fff001ff00b = 0x68;
    *(uint8_t*)0x7fff001ff00a = 0x5f;
    *(uint8_t*)0x7fff001ff009 = 0xeb;
    *(uint64_t*)0x7fff001ff008 = v6745;

    // 0x140b9dabe: mov qword ptr [r8], rbx
    *(uint8_t*)0x7fff001fee47 = 0x93;
    *(uint8_t*)0x7fff001fee46 = 0x76;
    *(uint8_t*)0x7fff001fee45 = 0x38;
    *(uint8_t*)0x7fff001fee44 = 0xce;
    *(uint8_t*)0x7fff001fee43 = 0x85;
    *(uint8_t*)0x7fff001fee42 = 0xe7;
    *(uint8_t*)0x7fff001fee41 = 0xce;
    *(uint64_t*)0x7fff001fee40 = v6487;

    // 0x140b9dac1: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0xad;
    *(uint8_t*)0x7fff001fee4e = 0x13;
    *(uint8_t*)0x7fff001fee4d = 0x7;
    *(uint8_t*)0x7fff001fee4c = 0x36;
    *(uint8_t*)0x7fff001fee4b = 0x68;
    *(uint8_t*)0x7fff001fee4a = 0x5f;
    *(uint8_t*)0x7fff001fee49 = 0xeb;
    *(uint64_t*)0x7fff001fee48 = v6851;

    // 0x140b9dae9: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6912;

    // 0x140b9dafa: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xca;
    *(uint8_t*)0x7fff001fedc6 = 0xfa;
    *(uint8_t*)0x7fff001fedc5 = 0x2a;
    *(uint8_t*)0x7fff001fedc4 = 0xd4;
    *(uint8_t*)0x7fff001fedc3 = 0x53;
    *(uint8_t*)0x7fff001fedc2 = 0xa2;
    *(uint8_t*)0x7fff001fedc1 = 0xd5;
    *(uint64_t*)0x7fff001fedc0 = v6929;

    // 0x140b9db11: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xeb;
    *(uint8_t*)0x7fff001fedfe = 0xb4;
    *(uint8_t*)0x7fff001fedfd = 0xcf;
    *(uint8_t*)0x7fff001fedfc = 0x3d;
    *(uint8_t*)0x7fff001fedfb = 0xc3;
    *(uint8_t*)0x7fff001fedfa = 0x3;
    *(uint8_t*)0x7fff001fedf9 = 0x8b;
    *(uint64_t*)0x7fff001fedf8 = v6948;

    // 0x140b9db20: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6981;

    // 0x140b9db48: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x69;
    *(uint8_t*)0x7fff001fee0e = 0x66;
    *(uint8_t*)0x7fff001fee0d = 0x4f;
    *(uint8_t*)0x7fff001fee0c = 0x48;
    *(uint8_t*)0x7fff001fee0b = 0xf7;
    *(uint8_t*)0x7fff001fee0a = 0xe4;
    *(uint8_t*)0x7fff001fee09 = 0xbf;
    *(uint64_t*)0x7fff001fee08 = v7014;

    // 0x140b9db60: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7047;

    // 0x140b9db7b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7080;

    // 0x140b9dbc5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7179;

    // 0x140b9dbdd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7212;

    // 0x140b9dbe7: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6849;

    // 0x140b9dc14: mov qword ptr [r8 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
    *(uint64_t*)0x7fff001fee70 = v7275;

    // 0x140b9dc2a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7298;

    // 0x140b9dc64: mov qword ptr [r8 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7355;

    // 0x140b9dd6a: mov qword ptr [rcx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t283;
    *(uint8_t*)0x7fff001feece = t284;
    *(uint8_t*)0x7fff001feecd = t285;
    *(uint8_t*)0x7fff001feecc = t286;
    *(uint8_t*)0x7fff001feecb = t287;
    *(uint8_t*)0x7fff001feeca = t288;
    *(uint8_t*)0x7fff001feec9 = t289;
    *(uint64_t*)0x7fff001feec8 = v7642;

    // 0x140b9dd7f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7665;

    // 0x140b9ddd1: mov qword ptr [rcx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7749;

    // 0x140b9de1b: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xad;
    *(uint8_t*)0x7fff001fef36 = 0x13;
    *(uint8_t*)0x7fff001fef35 = 0x7;
    *(uint8_t*)0x7fff001fef34 = 0x36;
    *(uint8_t*)0x7fff001fef33 = 0x68;
    *(uint8_t*)0x7fff001fef32 = 0x5f;
    *(uint8_t*)0x7fff001fef31 = 0xeb;
    *(uint64_t*)0x7fff001fef30 = v7842;

    // 0x140b9de41: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t290;
    *(uint8_t*)0x7fff001fef3e = t291;
    *(uint8_t*)0x7fff001fef3d = t292;
    *(uint8_t*)0x7fff001fef3c = t293;
    *(uint8_t*)0x7fff001fef3b = t294;
    *(uint8_t*)0x7fff001fef3a = t295;
    *(uint8_t*)0x7fff001fef39 = t296;
    *(uint64_t*)0x7fff001fef38 = v7875;

    // 0x140b9de6b: mov qword ptr [rcx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t297;
    *(uint8_t*)0x7fff001fef46 = t298;
    *(uint8_t*)0x7fff001fef45 = t299;
    *(uint8_t*)0x7fff001fef44 = t300;
    *(uint8_t*)0x7fff001fef43 = t301;
    *(uint8_t*)0x7fff001fef42 = t302;
    *(uint8_t*)0x7fff001fef41 = t303;
    *(uint64_t*)0x7fff001fef40 = v7910;

    // 0x140b9de95: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
    *(uint64_t*)0x7fff001fef60 = v7941;

    // 0x140b9debf: mov qword ptr [rcx + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7972;

    // 0x140b9df05: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t311;
    *(uint8_t*)0x7fff001fef96 = t312;
    *(uint8_t*)0x7fff001fef95 = t313;
    *(uint8_t*)0x7fff001fef94 = t314;
    *(uint8_t*)0x7fff001fef93 = t315;
    *(uint8_t*)0x7fff001fef92 = t316;
    *(uint8_t*)0x7fff001fef91 = t317;
    *(uint64_t*)0x7fff001fef90 = v8039;

    // 0x140b9df7b: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t318;
    *(uint8_t*)0x7fff001fef9e = t319;
    *(uint8_t*)0x7fff001fef9d = t320;
    *(uint8_t*)0x7fff001fef9c = t321;
    *(uint8_t*)0x7fff001fef9b = t322;
    *(uint8_t*)0x7fff001fef9a = t323;
    *(uint8_t*)0x7fff001fef99 = t324;
    *(uint64_t*)0x7fff001fef98 = v8160;

    // 0x140b9dff7: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t325;
    *(uint8_t*)0x7fff001fefb6 = t326;
    *(uint8_t*)0x7fff001fefb5 = t327;
    *(uint8_t*)0x7fff001fefb4 = t328;
    *(uint8_t*)0x7fff001fefb3 = t329;
    *(uint8_t*)0x7fff001fefb2 = t330;
    *(uint8_t*)0x7fff001fefb1 = t331;
    *(uint64_t*)0x7fff001fefb0 = v8324;

    // 0x140b9e043: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xdc;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0x88;
    *(uint8_t*)0x7fff001fefdc = 0xbf;
    *(uint8_t*)0x7fff001fefdb = 0x4e;
    *(uint8_t*)0x7fff001fefda = 0x8c;
    *(uint8_t*)0x7fff001fefd9 = 0x21;
    *(uint64_t*)0x7fff001fefd8 = v8417;

    // 0x140b9e055: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x8b;
    *(uint8_t*)0x7fff001fefe6 = 0x1d;
    *(uint8_t*)0x7fff001fefe5 = 0x88;
    *(uint8_t*)0x7fff001fefe4 = 0xe3;
    *(uint8_t*)0x7fff001fefe3 = 0x16;
    *(uint8_t*)0x7fff001fefe2 = 0xbb;
    *(uint8_t*)0x7fff001fefe1 = 0xbb;
    *(uint64_t*)0x7fff001fefe0 = v8436;

    // 0x140b9e068: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xa1;
    *(uint8_t*)0x7fff001fefee = 0x2a;
    *(uint8_t*)0x7fff001fefed = 0x1f;
    *(uint8_t*)0x7fff001fefec = 0xd5;
    *(uint8_t*)0x7fff001fefeb = 0x71;
    *(uint8_t*)0x7fff001fefea = 0xaf;
    *(uint8_t*)0x7fff001fefe9 = 0x98;
    *(uint64_t*)0x7fff001fefe8 = v8451;

    // 0x1403ad86c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x1403ad871;

    // 0x1403ad879: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x1403ad87d;

    // 0xad1307366860011f: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = 0x5e;
```
