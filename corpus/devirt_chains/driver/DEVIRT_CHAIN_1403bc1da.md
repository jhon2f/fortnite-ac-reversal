# Devirtualized pseudocode — chain driver_1403bc1da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bc1da` |
| seed | `0x6a1ce75a41e6b285` |
| insns_emulated | `4000` |
| expected_insns | `981` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627ba86` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 918 |
| raw mem_writes | 7057 |
| stmts after lifting | 7975 |
| constant-only writes before fold | 7312 |
| constant-only writes after fold  | 7312 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 6649 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627ba88
```

## CSE common sub-expressions

```
    t1 = (v2972 ^ v2970)
    t2 = (v2974 * v2970)
    t3 = (v2985 >> 0x3c)
    t4 = (v2994 >> 0x20)
    t5 = (v2996 >> (zext<64>(extract<7:0>(v2987)) & 0x3f))
    t6 = (v3012 ^ v3010)
    t7 = (v3014 * v3010)
    t8 = (v3025 >> 0x3c)
    t9 = (v3034 >> 0x20)
   t10 = (v3036 >> (zext<64>(extract<7:0>(v3027)) & 0x3f))
   t11 = (v3003 ^ v2981)
   t12 = (v3050 * v2970)
   t13 = (v3043 ^ v3021)
   t14 = (v3061 * v3010)
   t15 = (v3068 ^ v3057)
   t16 = (v3079 + v3072)
   t17 = (v3091 ^ v3089)
   t18 = (v3093 * v3089)
   t19 = (v3104 >> 0x3c)
   t20 = (v3113 >> 0x20)
   t21 = (v3115 >> (zext<64>(extract<7:0>(v3106)) & 0x3f))
   t22 = (v3122 ^ v3100)
   t23 = (v3129 * v3089)
   t24 = (v3136 ^ v3057)
   t25 = (v3147 ^ v3140)
   t26 = (v3158 ^ v3156)
   t27 = (v3171 * v3156)
   t28 = (v3182 >> 0x3c)
   t29 = (v3191 >> 0x20)
   t30 = (v3193 >> (zext<64>(extract<7:0>(v3184)) & 0x3f))
   t31 = (v3200 ^ v3178)
   t32 = (v3207 * v3156)
   t33 = (v3214 ^ v3057)
   t34 = (v3225 ^ v3218)
   t35 = (v3227 | v3149)
   t36 = concat(0x0, ((v3246 == 1) ? 0x1 : 0x0))
   t37 = (v3252 ^ v3250)
   t38 = (v3254 * v3250)
   t39 = (v3265 >> 0x3c)
   t40 = (v3274 >> 0x20)
   t41 = (v3276 >> (zext<64>(extract<7:0>(v3267)) & 0x3f))
   t42 = (v3283 ^ v3261)
   t43 = (v3290 * v3250)
   t44 = (v3297 ^ v3057)
   t45 = concat(0x0, ((v3316 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3322)
   t47 = (v3323 * v3081)
   t48 = (v3479 + v3334)
   t49 = (v5463 - v5465)
   t50 = (v5467 + 0x112308)
   t51 = (v5662 + v5483)
   t52 = (v5655 - v5664)
   t53 = (v5680 + v5672)
   t54 = (v5843 - v5835)
   t55 = (v6130 - v5853)
   t56 = (v6177 + v6169)
   t57 = (v6212 - v6204)
   t58 = (v6641 - v5853)
   t59 = (v6680 + v6672)
   t60 = (v5483 + v3595)
   t61 = (v6722 + v6714)
   t62 = (v6788 - v6786)
   t63 = (v6811 - v6786)
   t64 = (v6813 - v6798)
   t65 = (v6786 + v6833)
   t66 = -(v6833)
   t67 = concat(extract<63:8>(v6868), 0x1)
   t68 = concat(extract<63:8>(v6798), 0x1)
   t69 = concat(extract<63:8>(v6848), 0x1)
   t70 = (v6971 >> 0xc)
   t71 = (v6980 - v6973)
   t72 = (v7001 + v6973)
   t73 = (v7035 & v6969)
   t74 = (v7050 - v7043)
   t75 = (v7060 + v7043)
   t76 = (v7271 - v7269)
   t77 = (v7304 - v6973)
   t78 = (v7314 + v6973)
   t79 = (v7494 ^ v7269)
   t80 = (v7509 - v7502)
   t81 = (v7519 + v7502)
   t82 = (v7576 + v3595)
   t83 = (v7711 + v6745)
   t84 = extract<63:56>(v2048)
   t85 = extract<55:48>(v2048)
   t86 = extract<47:40>(v2048)
   t87 = extract<39:32>(v2048)
   t88 = extract<31:24>(v2048)
   t89 = extract<23:16>(v2048)
   t90 = extract<15:8>(v2048)
   t91 = extract<63:56>(v2050)
   t92 = extract<55:48>(v2050)
   t93 = extract<47:40>(v2050)
   t94 = extract<39:32>(v2050)
   t95 = extract<31:24>(v2050)
   t96 = extract<23:16>(v2050)
   t97 = extract<15:8>(v2050)
   t98 = extract<63:56>(v2054)
   t99 = extract<55:48>(v2054)
  t100 = extract<47:40>(v2054)
  t101 = extract<39:32>(v2054)
  t102 = extract<31:24>(v2054)
  t103 = extract<23:16>(v2054)
  t104 = extract<15:8>(v2054)
  t105 = extract<63:56>(v2058)
  t106 = extract<55:48>(v2058)
  t107 = extract<47:40>(v2058)
  t108 = extract<39:32>(v2058)
  t109 = extract<31:24>(v2058)
  t110 = extract<23:16>(v2058)
  t111 = extract<15:8>(v2058)
  t112 = extract<63:56>(v2056)
  t113 = extract<55:48>(v2056)
  t114 = extract<47:40>(v2056)
  t115 = extract<39:32>(v2056)
  t116 = extract<31:24>(v2056)
  t117 = extract<23:16>(v2056)
  t118 = extract<15:8>(v2056)
  t119 = extract<63:56>(v2051)
  t120 = extract<55:48>(v2051)
  t121 = extract<47:40>(v2051)
  t122 = extract<39:32>(v2051)
  t123 = extract<31:24>(v2051)
  t124 = extract<23:16>(v2051)
  t125 = extract<15:8>(v2051)
  t126 = extract<63:56>(v2053)
  t127 = extract<55:48>(v2053)
  t128 = extract<47:40>(v2053)
  t129 = extract<39:32>(v2053)
  t130 = extract<31:24>(v2053)
  t131 = extract<23:16>(v2053)
  t132 = extract<15:8>(v2053)
  t133 = extract<63:56>(v2055)
  t134 = extract<55:48>(v2055)
  t135 = extract<47:40>(v2055)
  t136 = extract<39:32>(v2055)
  t137 = extract<31:24>(v2055)
  t138 = extract<23:16>(v2055)
  t139 = extract<15:8>(v2055)
  t140 = extract<63:56>(v2057)
  t141 = extract<55:48>(v2057)
  t142 = extract<47:40>(v2057)
  t143 = extract<39:32>(v2057)
  t144 = extract<31:24>(v2057)
  t145 = extract<23:16>(v2057)
  t146 = extract<15:8>(v2057)
  t147 = extract<63:56>(v2403)
  t148 = extract<55:48>(v2403)
  t149 = extract<47:40>(v2403)
  t150 = extract<39:32>(v2403)
  t151 = extract<31:24>(v2403)
  t152 = extract<23:16>(v2403)
  t153 = extract<15:8>(v2403)
  t154 = extract<63:56>(v2059)
  t155 = extract<55:48>(v2059)
  t156 = extract<47:40>(v2059)
  t157 = extract<39:32>(v2059)
  t158 = extract<31:24>(v2059)
  t159 = extract<23:16>(v2059)
  t160 = extract<15:8>(v2059)
  t161 = extract<63:56>(v2049)
  t162 = extract<55:48>(v2049)
  t163 = extract<47:40>(v2049)
  t164 = extract<39:32>(v2049)
  t165 = extract<31:24>(v2049)
  t166 = extract<23:16>(v2049)
  t167 = extract<15:8>(v2049)
  t168 = extract<63:56>(v2807)
  t169 = extract<55:48>(v2807)
  t170 = extract<47:40>(v2807)
  t171 = extract<39:32>(v2807)
  t172 = extract<31:24>(v2807)
  t173 = extract<23:16>(v2807)
  t174 = extract<15:8>(v2807)
  t175 = (v3301 - v3308)
  t176 = (extract<31:0>(v3320) & extract<31:0>(v3248))
  t177 = extract<63:56>(v3330)
  t178 = extract<55:48>(v3330)
  t179 = extract<47:40>(v3330)
  t180 = extract<39:32>(v3330)
  t181 = extract<31:24>(v3330)
  t182 = extract<23:16>(v3330)
  t183 = extract<15:8>(v3330)
  t184 = extract<63:56>(v3347)
  t185 = extract<55:48>(v3347)
  t186 = extract<47:40>(v3347)
  t187 = extract<39:32>(v3347)
  t188 = extract<31:24>(v3347)
  t189 = extract<23:16>(v3347)
  t190 = extract<15:8>(v3347)
  t191 = extract<63:56>(v3360)
  t192 = extract<55:48>(v3360)
  t193 = extract<47:40>(v3360)
  t194 = extract<39:32>(v3360)
  t195 = extract<31:24>(v3360)
  t196 = extract<23:16>(v3360)
  t197 = extract<15:8>(v3360)
  t198 = extract<63:56>(v3373)
  t199 = extract<55:48>(v3373)
  t200 = extract<47:40>(v3373)
  t201 = extract<39:32>(v3373)
  t202 = extract<31:24>(v3373)
  t203 = extract<23:16>(v3373)
  t204 = extract<15:8>(v3373)
  t205 = extract<63:56>(v3401)
  t206 = extract<55:48>(v3401)
  t207 = extract<47:40>(v3401)
  t208 = extract<39:32>(v3401)
  t209 = extract<31:24>(v3401)
  t210 = extract<23:16>(v3401)
  t211 = extract<15:8>(v3401)
  t212 = extract<63:56>(v3414)
  t213 = extract<55:48>(v3414)
  t214 = extract<47:40>(v3414)
  t215 = extract<39:32>(v3414)
  t216 = extract<31:24>(v3414)
  t217 = extract<23:16>(v3414)
  t218 = extract<15:8>(v3414)
  t219 = extract<63:56>(v3453)
  t220 = extract<55:48>(v3453)
  t221 = extract<47:40>(v3453)
  t222 = extract<39:32>(v3453)
  t223 = extract<31:24>(v3453)
  t224 = extract<23:16>(v3453)
  t225 = extract<15:8>(v3453)
  t226 = extract<63:56>(v3595)
  t227 = extract<55:48>(v3595)
  t228 = extract<47:40>(v3595)
  t229 = extract<39:32>(v3595)
  t230 = extract<31:24>(v3595)
  t231 = extract<23:16>(v3595)
  t232 = extract<15:8>(v3595)
  t233 = extract<63:56>(v5853)
  t234 = extract<55:48>(v5853)
  t235 = extract<47:40>(v5853)
  t236 = extract<39:32>(v5853)
  t237 = extract<31:24>(v5853)
  t238 = extract<23:16>(v5853)
  t239 = extract<15:8>(v5853)
  t240 = extract<63:56>(v6745)
  t241 = extract<55:48>(v6745)
  t242 = extract<47:40>(v6745)
  t243 = extract<39:32>(v6745)
  t244 = extract<31:24>(v6745)
  t245 = extract<23:16>(v6745)
  t246 = extract<15:8>(v6745)
  t247 = extract<63:56>(v6753)
  t248 = extract<55:48>(v6753)
  t249 = extract<47:40>(v6753)
  t250 = extract<39:32>(v6753)
  t251 = extract<31:24>(v6753)
  t252 = extract<23:16>(v6753)
  t253 = extract<15:8>(v6753)
  t254 = extract<63:56>(v6868)
  t255 = extract<55:48>(v6868)
  t256 = extract<47:40>(v6868)
  t257 = extract<39:32>(v6868)
  t258 = extract<31:24>(v6868)
  t259 = extract<23:16>(v6868)
  t260 = extract<15:8>(v6868)
  t261 = extract<63:56>(v7005)
  t262 = extract<55:48>(v7005)
  t263 = extract<47:40>(v7005)
  t264 = extract<39:32>(v7005)
  t265 = extract<31:24>(v7005)
  t266 = extract<23:16>(v7005)
  t267 = extract<15:8>(v7005)
  t268 = extract<63:56>(v7064)
  t269 = extract<55:48>(v7064)
  t270 = extract<47:40>(v7064)
  t271 = extract<39:32>(v7064)
  t272 = extract<31:24>(v7064)
  t273 = extract<23:16>(v7064)
  t274 = extract<15:8>(v7064)
  t275 = extract<63:56>(v7285)
  t276 = extract<55:48>(v7285)
  t277 = extract<47:40>(v7285)
  t278 = extract<39:32>(v7285)
  t279 = extract<31:24>(v7285)
  t280 = extract<23:16>(v7285)
  t281 = extract<15:8>(v7285)
  t282 = extract<63:56>(v7318)
  t283 = extract<55:48>(v7318)
  t284 = extract<47:40>(v7318)
  t285 = extract<39:32>(v7318)
  t286 = extract<31:24>(v7318)
  t287 = extract<23:16>(v7318)
  t288 = extract<15:8>(v7318)
  t289 = extract<63:56>(v7523)
  t290 = extract<55:48>(v7523)
  t291 = extract<47:40>(v7523)
  t292 = extract<39:32>(v7523)
  t293 = extract<31:24>(v7523)
  t294 = extract<23:16>(v7523)
  t295 = extract<15:8>(v7523)
  t296 = extract<63:56>(v7584)
  t297 = extract<55:48>(v7584)
  t298 = extract<47:40>(v7584)
  t299 = extract<39:32>(v7584)
  t300 = extract<31:24>(v7584)
  t301 = extract<23:16>(v7584)
  t302 = extract<15:8>(v7584)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14293b6a6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ad6f3c: mov rbp, rsp
    rbp = v2783;

    // 0x141ad6f46: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141ad6f4e: mov r13, qword ptr [r12 + 0xe8]
    r13 = v2051;

    // 0x141ad6f56: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x141ad6f72: mov rcx, rsi
    rcx = v2822;

    // 0x141ad6fbe: mov rax, r10
    rax = v2809;

    // 0x141ad6fcc: imul r8, rdx
    r8 = v2842;

    // 0x141ad6fd3: mov r15, r9
    r15 = v2805;

    // 0x141ad6fe7: mov r10, r13
    r10 = v2807;

    // 0x141ad6fea: xor r10, r9
    r10 = t1;

    // 0x141ad6fed: imul r10, r9
    r10 = t2;

    // 0x141ad6ff1: mov rcx, r10
    rcx = v2981;

    // 0x141ad6ff4: shr rcx, 0x3c
    rcx = t3;

    // 0x141ad6ff8: mov r8, r10
    r8 = v2981;

    // 0x141ad6ffb: shr r8, 0x20
    r8 = t4;

    // 0x141ad6fff: shr r8, cl
    r8 = t5;

    // 0x141ad700c: mov rbx, r13
    rbx = v2807;

    // 0x141ad700f: xor rbx, r11
    rbx = t6;

    // 0x141ad7012: imul rbx, r11
    rbx = t7;

    // 0x141ad7016: mov rcx, rbx
    rcx = v3021;

    // 0x141ad7019: shr rcx, 0x3c
    rcx = t8;

    // 0x141ad701d: mov r14, rbx
    r14 = v3021;

    // 0x141ad7020: shr r14, 0x20
    r14 = t9;

    // 0x141ad7024: shr r14, cl
    r14 = t10;

    // 0x141ad7027: xor r8, r10
    r8 = t11;

    // 0x141ad702a: imul r8, r9
    r8 = t12;

    // 0x141ad702e: xor r14, rbx
    r14 = t13;

    // 0x141ad7031: imul r14, r11
    r14 = t14;

    // 0x141ad7035: xor r14, r8
    r14 = t15;

    // 0x141ad7042: add r9, r14
    r9 = t16;

    // 0x141ad704f: mov r11, r13
    r11 = v2807;

    // 0x141ad7052: xor r11, r10
    r11 = t17;

    // 0x141ad7055: imul r11, r10
    r11 = t18;

    // 0x141ad7059: mov rcx, r11
    rcx = v3100;

    // 0x141ad705c: shr rcx, 0x3c
    rcx = t19;

    // 0x141ad7060: mov rbx, r11
    rbx = v3100;

    // 0x141ad7063: shr rbx, 0x20
    rbx = t20;

    // 0x141ad7067: shr rbx, cl
    rbx = t21;

    // 0x141ad706a: xor rbx, r11
    rbx = t22;

    // 0x141ad706d: imul rbx, r10
    rbx = t23;

    // 0x141ad7071: xor rbx, r8
    rbx = t24;

    // 0x141ad707e: xor r10, rbx
    r10 = t25;

    // 0x141ad708b: mov rbx, r13
    rbx = v2807;

    // 0x141ad7095: xor rbx, r11
    rbx = t26;

    // 0x141ad7098: imul rbx, r11
    rbx = t27;

    // 0x141ad709c: mov rcx, rbx
    rcx = v3178;

    // 0x141ad709f: shr rcx, 0x3c
    rcx = t28;

    // 0x141ad70a3: mov r14, rbx
    r14 = v3178;

    // 0x141ad70a6: shr r14, 0x20
    r14 = t29;

    // 0x141ad70aa: shr r14, cl
    r14 = t30;

    // 0x141ad70ad: xor r14, rbx
    r14 = t31;

    // 0x141ad70b0: imul r14, r11
    r14 = t32;

    // 0x141ad70b4: xor r14, r8
    r14 = t33;

    // 0x141ad70c1: xor rcx, r14
    rcx = t34;

    // 0x141ad70c6: or rcx, r10
    rcx = t35;

    // 0x141ad70c9: sete bl
    rbx = t36;

    // 0x141ad70d6: mov r11, r13
    r11 = v2807;

    // 0x141ad70d9: xor r11, r10
    r11 = t37;

    // 0x141ad70dc: imul r11, r10
    r11 = t38;

    // 0x141ad70e0: mov rcx, r11
    rcx = v3261;

    // 0x141ad70e3: shr rcx, 0x3c
    rcx = t39;

    // 0x141ad70e7: mov r14, r11
    r14 = v3261;

    // 0x141ad70ea: shr r14, 0x20
    r14 = t40;

    // 0x141ad70ee: shr r14, cl
    r14 = t41;

    // 0x141ad70f1: xor r14, r11
    r14 = t42;

    // 0x141ad70f4: imul r14, r10
    r14 = t43;

    // 0x141ad70f8: xor r14, r8
    r14 = t44;

    // 0x141ad710d: sete cl
    rcx = t45;

    // 0x141ad7110: and ecx, ebx
    rcx = t46;

    // 0x141ad7112: imul rcx, r9
    rcx = t47;

    // 0x141ad7116: mov rbx, rcx
    rbx = v3330;

    // 0x141ad711d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141ad7129: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141ad7135: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141ad7141: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141ad7149: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141ad7155: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141ad7164: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141ad718e: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141ad719d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x141ad71ac: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x141ad71db: imul r8, rdx
    r8 = v3504;

    // 0x141ad7207: mov r8, rsi
    r8 = v3547;

    // 0x141ad721a: imul r10, rdx
    r10 = v3567;

    // 0x141ad7224: add r11, rbx
    r11 = t48;

    // 0x141ad728c: mov r8, rsi
    r8 = v3547;

    // 0x141ad729f: imul r10, rdx
    r10 = v3729;

    // 0x141ad72d2: mov r8, rsi
    r8 = v3547;

    // 0x141ad7303: imul r10, rdx
    r10 = v3804;

    // 0x141ad7326: mov r8, rsi
    r8 = v3547;

    // 0x141ad7339: imul r10, rdx
    r10 = v3901;

    // 0x141ad736c: mov r12, rax
    r12 = v2920;

    // 0x141ad736f: mov r8, rsi
    r8 = v3547;

    // 0x141ad7382: imul r10, rdx
    r10 = v3978;

    // 0x141ad738c: mov r11, r14
    r11 = v3483;

    // 0x141ad73bd: add r8, r10
    r8 = v4030;

    // 0x141ad7474: mov r8, rsi
    r8 = v3547;

    // 0x141ad7487: imul r10, rdx
    r10 = v4284;

    // 0x141ad749b: lea r10, [r9 + rbx]
    r10 = v4312;

    // 0x141ad74b9: add r8, r9
    r8 = v4333;

    // 0x141ad74bc: mov r11, r8
    r11 = v4335;

    // 0x141ad74c2: mov r14, r10
    r14 = v4314;

    // 0x141ad7578: imul rdi, rdx
    rdi = v4549;

    // 0x141ad75dc: imul rdx, r14
    rdx = v4654;

    // 0x141ad75f0: mov r15, qword ptr [rbp - 0x18]
    r15 = v2897;

    // 0x141ad75f8: add r8, rdx
    r8 = v4679;

    // 0x141ad75fb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3388;

    // 0x141ad75ff: mov rsi, rdi
    rsi = v4715;

    // 0x141ad7610: mov rax, rsi
    rax = v4719;

    // 0x141ad7616: mov rcx, rax
    rcx = v4730;

    // 0x141ad765d: add rax, rcx
    rax = v4735;

    // 0x141ad7689: mov r10, rax
    r10 = v4817;

    // 0x141ad7690: mov r8, rax
    r8 = v4817;

    // 0x141ad76d5: mov r13, rax
    r13 = v4817;

    // 0x141ad773b: mov r10, r12
    r10 = v3964;

    // 0x141ad7748: mov r11, rdi
    r11 = v5170;

    // 0x141ad7769: mov r9, qword ptr [rbp - 0x28]
    r9 = v3388;

    // 0x141ad776d: mov rsi, r9
    rsi = v5229;

    // 0x141ad7770: xor rsi, rax
    rsi = v5227;

    // 0x141ad7777: mov rcx, rsi
    rcx = v5240;

    // 0x141ad777e: mov rdx, rsi
    rdx = v5240;

    // 0x141ad7792: mov r8, r9
    r8 = v5229;

    // 0x141ad7795: mov r12, r9
    r12 = v5229;

    // 0x141ad7798: xor r8, rdi
    r8 = v5269;

    // 0x141ad779f: mov rcx, r8
    rcx = v5282;

    // 0x141ad77a6: mov r9, r8
    r9 = v5282;

    // 0x141ad77d8: mov rdi, r12
    rdi = v5273;

    // 0x141ad77db: xor rdi, rsi
    rdi = v5349;

    // 0x141ad77e2: mov rcx, rdi
    rcx = v5360;

    // 0x141ad77e9: mov r8, rdi
    r8 = v5360;

    // 0x141ad780a: mov rsi, r15
    rsi = v4701;

    // 0x141ad7811: add rbx, r11
    rbx = v5204;

    // 0x141ad781e: mov r13, r10
    r13 = v5179;

    // 0x141ad7835: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3330;

    // 0x141ad7839: sub r10, rbx
    r10 = t49;

    // 0x141ad783c: add r10, 0x112308
    r10 = t50;

    // 0x141ad7843: imul r10, rdi
    r10 = v5475;

    // 0x141ad7857: mov r8, r12
    r8 = v5273;

    // 0x141ad785a: xor r8, rdi
    r8 = v5496;

    // 0x141ad7861: mov rcx, r8
    rcx = v5507;

    // 0x141ad7868: mov r9, r8
    r9 = v5507;

    // 0x141ad7891: mov r8, rcx
    r8 = v5578;

    // 0x141ad78a2: mov r9, r12
    r9 = v5273;

    // 0x141ad78a5: xor r9, rdi
    r9 = v5584;

    // 0x141ad78ac: mov rcx, r9
    rcx = v5595;

    // 0x141ad78b3: mov r11, r9
    r11 = v5595;

    // 0x141ad78c0: mov r15, r8
    r15 = v5624;

    // 0x141ad78d1: mov r8, rbx
    r8 = v5465;

    // 0x141ad78d4: add r8, r10
    r8 = t51;

    // 0x141ad78d7: sub r11, r8
    r11 = t52;

    // 0x141ad78e4: add r12, r11
    r12 = t53;

    // 0x141ad78f1: mov r14, qword ptr [rbp - 0x30]
    r14 = v3483;

    // 0x141ad78f5: mov rdi, r14
    rdi = v5692;

    // 0x141ad78f8: xor rdi, rax
    rdi = v5690;

    // 0x141ad78ff: mov rcx, rdi
    rcx = v5703;

    // 0x141ad7906: mov rdx, rdi
    rdx = v5703;

    // 0x141ad791a: mov r11, r14
    r11 = v5692;

    // 0x141ad791d: xor r11, r9
    r11 = v5732;

    // 0x141ad7924: mov rcx, r11
    rcx = v5743;

    // 0x141ad792b: mov rbx, r11
    rbx = v5743;

    // 0x141ad7943: mov rdi, r12
    rdi = v5682;

    // 0x141ad7954: mov r15, r13
    r15 = v5443;

    // 0x141ad7961: mov rcx, r8
    rcx = v5664;

    // 0x141ad7964: add rcx, rdi
    rcx = v5833;

    // 0x141ad7971: sub rdi, rcx
    rdi = t54;

    // 0x141ad7974: mov r13, rcx
    r13 = v5835;

    // 0x141ad7982: mov r9, rdi
    r9 = v5868;

    // 0x141ad79a3: mov r11, r14
    r11 = v5692;

    // 0x141ad79a6: xor r11, rdi
    r11 = v5894;

    // 0x141ad79ad: mov rcx, r11
    rcx = v5905;

    // 0x141ad79b4: mov rbx, r11
    rbx = v5905;

    // 0x141ad79ec: mov r11, r14
    r11 = v5692;

    // 0x141ad79ef: xor r11, rdi
    r11 = v5981;

    // 0x141ad79f6: mov rcx, r11
    rcx = v5992;

    // 0x141ad79fd: mov rbx, r11
    rbx = v5992;

    // 0x141ad7a2f: mov r8, rcx
    r8 = v6059;

    // 0x141ad7a40: mov rsi, r14
    rsi = v5692;

    // 0x141ad7a43: xor rsi, rax
    rsi = v6079;

    // 0x141ad7a4a: mov rcx, rsi
    rcx = v6090;

    // 0x141ad7a51: mov rdi, rsi
    rdi = v6090;

    // 0x141ad7a65: mov rcx, r13
    rcx = v5853;

    // 0x141ad7a6c: sub rdi, r13
    rdi = t55;

    // 0x141ad7a73: sub rdi, r9
    rdi = v6150;

    // 0x141ad7a80: add r13, rdi
    r13 = t56;

    // 0x141ad7a92: add rax, rcx
    rax = v6137;

    // 0x141ad7a9f: sub r9, rax
    r9 = t57;

    // 0x141ad7aac: mov r12, qword ptr [rbp - 0x28]
    r12 = v3388;

    // 0x141ad7ab0: mov rbx, r12
    rbx = v6224;

    // 0x141ad7ab3: xor rbx, r11
    rbx = v6222;

    // 0x141ad7aba: mov rcx, rbx
    rcx = v6235;

    // 0x141ad7ac1: mov rdx, rbx
    rdx = v6235;

    // 0x141ad7ad5: mov rax, r12
    rax = v6224;

    // 0x141ad7ad8: xor rax, r14
    rax = v6264;

    // 0x141ad7adf: mov rcx, rax
    rcx = v6275;

    // 0x141ad7ae6: mov rsi, rax
    rsi = v6275;

    // 0x141ad7b01: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2867;

    // 0x141ad7b35: mov rdx, r12
    rdx = v6224;

    // 0x141ad7b38: xor rdx, rax
    rdx = v6377;

    // 0x141ad7b3f: mov rcx, rdx
    rcx = v6388;

    // 0x141ad7b46: mov rbx, rdx
    rbx = v6388;

    // 0x141ad7b6c: mov rax, rcx
    rax = v6452;

    // 0x141ad7b7d: mov rdx, r12
    rdx = v6224;

    // 0x141ad7b80: xor rdx, r8
    rdx = v6467;

    // 0x141ad7b87: mov rcx, rdx
    rcx = v6478;

    // 0x141ad7b8e: mov r14, rdx
    r14 = v6478;

    // 0x141ad7ba2: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4569;

    // 0x141ad7ba9: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4588;

    // 0x141ad7be4: mov rax, r12
    rax = v6224;

    // 0x141ad7be7: xor rax, rdi
    rax = v6573;

    // 0x141ad7bee: mov rcx, rax
    rcx = v6584;

    // 0x141ad7bf5: mov r14, rax
    r14 = v6584;

    // 0x141ad7bff: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4775;

    // 0x141ad7c06: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4802;

    // 0x141ad7c0d: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5422;

    // 0x141ad7c22: sub r14, qword ptr [rbp - 0x10]
    r14 = t58;

    // 0x141ad7c26: sub r14, qword ptr [rbp - 0x78]
    r14 = v6648;

    // 0x141ad7c2a: sub r14, r13
    r14 = v6656;

    // 0x141ad7c2d: sub r14, r9
    r14 = v6664;

    // 0x141ad7c3a: add rax, r14
    rax = t59;

    // 0x141ad7c3d: add r10, qword ptr [rbp - 0x58]
    r10 = t60;

    // 0x141ad7c41: add r10, qword ptr [rbp - 0x98]
    r10 = v6690;

    // 0x141ad7c48: add r10, qword ptr [rbp - 0x88]
    r10 = v6698;

    // 0x141ad7c4f: add r10, r9
    r10 = v6706;

    // 0x141ad7c5c: add rcx, r10
    rcx = t61;

    // 0x141ad7c69: add rcx, rax
    rcx = v6724;

    // 0x141ad7c6c: mov rdi, rcx
    rdi = v6745;

    // 0x141ad7c73: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5624;

    // 0x141ad7c77: or rdx, qword ptr [rbp - 0xb0]
    rdx = v5445;

    // 0x141ad7c82: mov rax, qword ptr [rbp - 0xf8]
    rax = v3347;

    // 0x141ad7c89: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3373;

    // 0x141ad7c90: sub rcx, rax
    rcx = t62;

    // 0x141ad7c93: imul rcx, rdx
    rcx = v6790;

    // 0x141ad7c97: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6059;

    // 0x141ad7c9b: or rdx, qword ptr [rbp - 0x48]
    rdx = v5855;

    // 0x141ad7c9f: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3833;

    // 0x141ad7ca6: sub rsi, rax
    rsi = t63;

    // 0x141ad7ca9: sub rsi, rcx
    rsi = t64;

    // 0x141ad7cb0: add rsi, rcx
    rsi = v6798;

    // 0x141ad7cb3: or rbx, qword ptr [rbp - 0x80]
    rbx = v6337;

    // 0x141ad7cb7: add rax, rsi
    rax = t65;

    // 0x141ad7cba: neg rsi
    rsi = t66;

    // 0x141ad7cc1: add rsi, rax
    rsi = v6848;

    // 0x141ad7cc4: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2673;

    // 0x141ad7cd2: mov sil, byte ptr [rbp - 2]
    rsi = t67;

    // 0x141ad7cd6: or sil, byte ptr [rbp - 4]
    rsi = t67;

    // 0x141ad7cda: mov cl, byte ptr [rbp - 5]
    rcx = t68;

    // 0x141ad7cdd: mov al, byte ptr [rbp - 3]
    rax = t69;

    // 0x141ad7ce0: or al, cl
    rax = t69;

    // 0x141ad7ce2: or sil, al
    rsi = t67;

    // 0x141ad7ce5: mov r13, qword ptr [rbp - 0x90]
    r13 = v5443;

    // 0x141ad7cff: mov r14, qword ptr [rbp - 0x50]
    r14 = v3414;

    // 0x141ad7d03: mov rsi, r14
    rsi = v6969;

    // 0x141ad7d06: shr rsi, cl
    rsi = t70;

    // 0x141ad7d09: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3360;

    // 0x141ad7d10: sub rdi, rsi
    rdi = t71;

    // 0x141ad7d17: mov r10, r11
    r10 = v6990;

    // 0x141ad7d1a: or r10, rbx
    r10 = v6992;

    // 0x141ad7d1d: imul rdi, r10
    rdi = v6982;

    // 0x141ad7d21: add rdi, rsi
    rdi = t72;

    // 0x141ad7d42: and r9, r14
    r9 = t73;

    // 0x141ad7d45: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2807;

    // 0x141ad7d4c: sub rdi, r9
    rdi = t74;

    // 0x141ad7d4f: imul rdi, r10
    rdi = v7052;

    // 0x141ad7d53: add rdi, r9
    rdi = t75;

    // 0x141ad7d5d: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4208;

    // 0x141ad7d80: mov rdi, r14
    rdi = v7102;

    // 0x141ad7d86: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5170;

    // 0x141ad7d8d: mov rax, qword ptr [rbp - 0x28]
    rax = v3388;

    // 0x141ad7d91: sub rcx, rax
    rcx = v7129;

    // 0x141ad7d94: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7133;

    // 0x141ad7dbb: sub rdi, rax
    rdi = v7180;

    // 0x141ad7dc1: add rdi, r12
    rdi = v7202;

    // 0x141ad7dc8: add rdi, rcx
    rdi = v7141;

    // 0x141ad7dcb: add rax, rdi
    rax = v7222;

    // 0x141ad7dd5: add rdi, rax
    rdi = v7230;

    // 0x141ad7ddf: mov r9, qword ptr [rbp - 0x128]
    r9 = v3401;

    // 0x141ad7de6: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3466;

    // 0x141ad7ded: sub rdx, r9
    rdx = t76;

    // 0x141ad7df4: add rdx, r9
    rdx = v7269;

    // 0x141ad7dfe: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3414;

    // 0x141ad7e02: sub rdx, rsi
    rdx = t77;

    // 0x141ad7e05: imul rdx, r10
    rdx = v7306;

    // 0x141ad7e09: add rdx, rsi
    rdx = t78;

    // 0x141ad7e13: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3440;

    // 0x141ad7e2b: mov r14, qword ptr [rbp - 0x140]
    r14 = v3427;

    // 0x141ad7e49: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2867;

    // 0x141ad7e54: mov rax, qword ptr [rbp - 0x30]
    rax = v6452;

    // 0x141ad7e61: or r11, rax
    r11 = v6990;

    // 0x141ad7e68: mov rax, r11
    rax = v7420;

    // 0x141ad7e6b: mul rsi
    rax = v7361;

    // 0x141ad7e6e: or rdx, r14
    rdx = v7427;

    // 0x141ad7ea7: xor rdx, r9
    rdx = t79;

    // 0x141ad7eaa: mov rax, qword ptr [rbp - 0x148]
    rax = v3453;

    // 0x141ad7eb1: sub rax, rdx
    rax = t80;

    // 0x141ad7eb4: imul rax, r10
    rax = v7511;

    // 0x141ad7eb8: add rax, rdx
    rax = t81;

    // 0x141ad7eed: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2805;

    // 0x141ad7ef4: add rax, qword ptr [rbp - 0x58]
    rax = t82;

    // 0x141ad7f09: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6768;

    // 0x141ad7f0d: imul rax, rsi
    rax = v7603;

    // 0x141ad7f1b: imul rsi, rcx
    rsi = v7611;

    // 0x141ad7f31: sub rsi, rcx
    rsi = v7613;

    // 0x141ad7f46: sub rsi, rdx
    rsi = v7631;

    // 0x141ad7f49: mov r9, rsi
    r9 = v7653;

    // 0x141ad7f60: add rax, rcx
    rax = v7677;

    // 0x141ad7f63: add rax, rdx
    rax = v7685;

    // 0x141ad7f66: add rax, rsi
    rax = v7693;

    // 0x141ad7f76: add rcx, qword ptr [rbp - 0x10]
    rcx = t83;

    // 0x141ad7f7a: mov r12, r8
    r12 = v6876;

    // 0x141ad7f84: pop rbp
    rbp = v2057;

    // 0x14049f825: mov rsp, r12
    rsp = v7727;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6868;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7005;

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
    r9 = v7064;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7250;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7285;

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
    rbx = v7318;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7523;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049f835: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t84;
    *(uint8_t*)0x7fff001fee4e = t85;
    *(uint8_t*)0x7fff001fee4d = t86;
    *(uint8_t*)0x7fff001fee4c = t87;
    *(uint8_t*)0x7fff001fee4b = t88;
    *(uint8_t*)0x7fff001fee4a = t89;
    *(uint8_t*)0x7fff001fee49 = t90;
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
    *(uint8_t*)0x7fff001fee77 = t91;
    *(uint8_t*)0x7fff001fee76 = t92;
    *(uint8_t*)0x7fff001fee75 = t93;
    *(uint8_t*)0x7fff001fee74 = t94;
    *(uint8_t*)0x7fff001fee73 = t95;
    *(uint8_t*)0x7fff001fee72 = t96;
    *(uint8_t*)0x7fff001fee71 = t97;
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
    *(uint8_t*)0x7fff001fee97 = t98;
    *(uint8_t*)0x7fff001fee96 = t99;
    *(uint8_t*)0x7fff001fee95 = t100;
    *(uint8_t*)0x7fff001fee94 = t101;
    *(uint8_t*)0x7fff001fee93 = t102;
    *(uint8_t*)0x7fff001fee92 = t103;
    *(uint8_t*)0x7fff001fee91 = t104;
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
    *(uint8_t*)0x7fff001feecf = t105;
    *(uint8_t*)0x7fff001feece = t106;
    *(uint8_t*)0x7fff001feecd = t107;
    *(uint8_t*)0x7fff001feecc = t108;
    *(uint8_t*)0x7fff001feecb = t109;
    *(uint8_t*)0x7fff001feeca = t110;
    *(uint8_t*)0x7fff001feec9 = t111;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t112;
    *(uint8_t*)0x7fff001fee26 = t113;
    *(uint8_t*)0x7fff001fee25 = t114;
    *(uint8_t*)0x7fff001fee24 = t115;
    *(uint8_t*)0x7fff001fee23 = t116;
    *(uint8_t*)0x7fff001fee22 = t117;
    *(uint8_t*)0x7fff001fee21 = t118;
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
    *(uint8_t*)0x7fff001fef2f = t119;
    *(uint8_t*)0x7fff001fef2e = t120;
    *(uint8_t*)0x7fff001fef2d = t121;
    *(uint8_t*)0x7fff001fef2c = t122;
    *(uint8_t*)0x7fff001fef2b = t123;
    *(uint8_t*)0x7fff001fef2a = t124;
    *(uint8_t*)0x7fff001fef29 = t125;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t126;
    *(uint8_t*)0x7fff001fef3e = t127;
    *(uint8_t*)0x7fff001fef3d = t128;
    *(uint8_t*)0x7fff001fef3c = t129;
    *(uint8_t*)0x7fff001fef3b = t130;
    *(uint8_t*)0x7fff001fef3a = t131;
    *(uint8_t*)0x7fff001fef39 = t132;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t133;
    *(uint8_t*)0x7fff001fef46 = t134;
    *(uint8_t*)0x7fff001fef45 = t135;
    *(uint8_t*)0x7fff001fef44 = t136;
    *(uint8_t*)0x7fff001fef43 = t137;
    *(uint8_t*)0x7fff001fef42 = t138;
    *(uint8_t*)0x7fff001fef41 = t139;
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
    *(uint8_t*)0x7fff001fef67 = t140;
    *(uint8_t*)0x7fff001fef66 = t141;
    *(uint8_t*)0x7fff001fef65 = t142;
    *(uint8_t*)0x7fff001fef64 = t143;
    *(uint8_t*)0x7fff001fef63 = t144;
    *(uint8_t*)0x7fff001fef62 = t145;
    *(uint8_t*)0x7fff001fef61 = t146;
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
    *(uint8_t*)0x7fff001fef97 = t147;
    *(uint8_t*)0x7fff001fef96 = t148;
    *(uint8_t*)0x7fff001fef95 = t149;
    *(uint8_t*)0x7fff001fef94 = t150;
    *(uint8_t*)0x7fff001fef93 = t151;
    *(uint8_t*)0x7fff001fef92 = t152;
    *(uint8_t*)0x7fff001fef91 = t153;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t154;
    *(uint8_t*)0x7fff001fef9e = t155;
    *(uint8_t*)0x7fff001fef9d = t156;
    *(uint8_t*)0x7fff001fef9c = t157;
    *(uint8_t*)0x7fff001fef9b = t158;
    *(uint8_t*)0x7fff001fef9a = t159;
    *(uint8_t*)0x7fff001fef99 = t160;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t161;
    *(uint8_t*)0x7fff001fefb6 = t162;
    *(uint8_t*)0x7fff001fefb5 = t163;
    *(uint8_t*)0x7fff001fefb4 = t164;
    *(uint8_t*)0x7fff001fefb3 = t165;
    *(uint8_t*)0x7fff001fefb2 = t166;
    *(uint8_t*)0x7fff001fefb1 = t167;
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

    // 0x1403bc1f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14293b6b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14293b6c5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14293b6da: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141ad6f3b: push rbp
    *(uint8_t*)0x7fff001fee37 = t140;
    *(uint8_t*)0x7fff001fee36 = t141;
    *(uint8_t*)0x7fff001fee35 = t142;
    *(uint8_t*)0x7fff001fee34 = t143;
    *(uint8_t*)0x7fff001fee33 = t144;
    *(uint8_t*)0x7fff001fee32 = t145;
    *(uint8_t*)0x7fff001fee31 = t146;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ad6f91: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5c898d07f1ce9bea;

    // 0x141ad6f97: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2867;

    // 0x141ad6fa7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xce25fbc89085314a;

    // 0x141ad6fad: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2897;

    // 0x141ad6fbb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xce25fbc890853149;

    // 0x141ad6fc4: mov byte ptr [rbp - 5], cl
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x141ad6fd6: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141ad708e: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t168;
    *(uint8_t*)0x7fff001fed26 = t169;
    *(uint8_t*)0x7fff001fed25 = t170;
    *(uint8_t*)0x7fff001fed24 = t171;
    *(uint8_t*)0x7fff001fed23 = t172;
    *(uint8_t*)0x7fff001fed22 = t173;
    *(uint8_t*)0x7fff001fed21 = t174;
    *(uint64_t*)0x7fff001fed20 = v2807;

    // 0x141ad7105: cmp r14, rcx
    *(bytes<0>*)<sym> = t175;

    // 0x141ad7110: and ecx, ebx
    *(bytes<0>*)<sym> = t176;

    // 0x141ad7119: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
    *(uint64_t*)0x7fff001fee20 = v3330;

    // 0x141ad7122: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t184;
    *(uint8_t*)0x7fff001fed3e = t185;
    *(uint8_t*)0x7fff001fed3d = t186;
    *(uint8_t*)0x7fff001fed3c = t187;
    *(uint8_t*)0x7fff001fed3b = t188;
    *(uint8_t*)0x7fff001fed3a = t189;
    *(uint8_t*)0x7fff001fed39 = t190;
    *(uint64_t*)0x7fff001fed38 = v3347;

    // 0x141ad712e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t191;
    *(uint8_t*)0x7fff001fed36 = t192;
    *(uint8_t*)0x7fff001fed35 = t193;
    *(uint8_t*)0x7fff001fed34 = t194;
    *(uint8_t*)0x7fff001fed33 = t195;
    *(uint8_t*)0x7fff001fed32 = t196;
    *(uint8_t*)0x7fff001fed31 = t197;
    *(uint64_t*)0x7fff001fed30 = v3360;

    // 0x141ad713a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t198;
    *(uint8_t*)0x7fff001fed46 = t199;
    *(uint8_t*)0x7fff001fed45 = t200;
    *(uint8_t*)0x7fff001fed44 = t201;
    *(uint8_t*)0x7fff001fed43 = t202;
    *(uint8_t*)0x7fff001fed42 = t203;
    *(uint8_t*)0x7fff001fed41 = t204;
    *(uint64_t*)0x7fff001fed40 = v3373;

    // 0x141ad7151: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3388;

    // 0x141ad715d: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t205;
    *(uint8_t*)0x7fff001fed0e = t206;
    *(uint8_t*)0x7fff001fed0d = t207;
    *(uint8_t*)0x7fff001fed0c = t208;
    *(uint8_t*)0x7fff001fed0b = t209;
    *(uint8_t*)0x7fff001fed0a = t210;
    *(uint8_t*)0x7fff001fed09 = t211;
    *(uint64_t*)0x7fff001fed08 = v3401;

    // 0x141ad716c: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t212;
    *(uint8_t*)0x7fff001fede6 = t213;
    *(uint8_t*)0x7fff001fede5 = t214;
    *(uint8_t*)0x7fff001fede4 = t215;
    *(uint8_t*)0x7fff001fede3 = t216;
    *(uint8_t*)0x7fff001fede2 = t217;
    *(uint8_t*)0x7fff001fede1 = t218;
    *(uint64_t*)0x7fff001fede0 = v3414;

    // 0x141ad7178: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3427;

    // 0x141ad7187: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3440;

    // 0x141ad7196: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t219;
    *(uint8_t*)0x7fff001fecee = t220;
    *(uint8_t*)0x7fff001feced = t221;
    *(uint8_t*)0x7fff001fecec = t222;
    *(uint8_t*)0x7fff001feceb = t223;
    *(uint8_t*)0x7fff001fecea = t224;
    *(uint8_t*)0x7fff001fece9 = t225;
    *(uint64_t*)0x7fff001fece8 = v3453;

    // 0x141ad71a5: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0xcb;
    *(uint8_t*)0x7fff001fed1e = 0x39;
    *(uint8_t*)0x7fff001fed1d = 0x9d;
    *(uint8_t*)0x7fff001fed1c = 0x4c;
    *(uint8_t*)0x7fff001fed1b = 0xa0;
    *(uint8_t*)0x7fff001fed1a = 0x74;
    *(uint8_t*)0x7fff001fed19 = 0xc5;
    *(uint64_t*)0x7fff001fed18 = v3466;

    // 0x141ad7227: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t226;
    *(uint8_t*)0x7fff001fedde = t227;
    *(uint8_t*)0x7fff001feddd = t228;
    *(uint8_t*)0x7fff001feddc = t229;
    *(uint8_t*)0x7fff001feddb = t230;
    *(uint8_t*)0x7fff001fedda = t231;
    *(uint8_t*)0x7fff001fedd9 = t232;
    *(uint64_t*)0x7fff001fedd8 = v3595;

    // 0x141ad7238: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x74;
    *(uint8_t*)0x7fff001fed2e = 0xde;
    *(uint8_t*)0x7fff001fed2d = 0x8c;
    *(uint8_t*)0x7fff001fed2c = 0xa9;
    *(uint8_t*)0x7fff001fed2b = 0xc0;
    *(uint8_t*)0x7fff001fed2a = 0xa7;
    *(uint8_t*)0x7fff001fed29 = 0x9b;
    *(uint64_t*)0x7fff001fed28 = v3616;

    // 0x141ad724f: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x92;
    *(uint8_t*)0x7fff001fed16 = 0xc4;
    *(uint8_t*)0x7fff001fed15 = 0xf;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x86;
    *(uint8_t*)0x7fff001fed12 = 0x97;
    *(uint8_t*)0x7fff001fed11 = 0x65;
    *(uint64_t*)0x7fff001fed10 = v3643;

    // 0x141ad725a: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v3662;

    // 0x141ad7279: movdqu xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0xff;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0xff;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0xff;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xff;
    *(uint8_t*)0x7fff001fedc8 = 0xff;
    *(uint8_t*)0x7fff001fedc7 = 0x92;
    *(uint8_t*)0x7fff001fedc6 = 0xc4;
    *(uint8_t*)0x7fff001fedc5 = 0xf;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0xffffffffffffffff92c40f0086976520;

    // 0x141ad72e5: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141ad72fc: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x8d;
    *(uint8_t*)0x7fff001fed96 = 0xbc;
    *(uint8_t*)0x7fff001fed95 = 0x8e;
    *(uint8_t*)0x7fff001fed94 = 0xfe;
    *(uint8_t*)0x7fff001fed93 = 0x65;
    *(uint8_t*)0x7fff001fed92 = 0xd5;
    *(uint8_t*)0x7fff001fed91 = 0x45;
    *(uint64_t*)0x7fff001fed90 = v3833;

    // 0x141ad738f: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3483;

    // 0x141ad73d4: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x18;
    *(uint8_t*)0x7fff001fedf5 = 0x42;
    *(uint8_t*)0x7fff001fedf4 = 0xbf;
    *(uint32_t*)0x7fff001fedf4 = 0x1842bf;

    // 0x141ad73ff: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad7426: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x846a;

    // 0x141ad742e: cmp r15d, 0x17ce75
    *(bytes<0>*)<sym> = 0xfff842bf;

    // 0x141ad743d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x6;
    *(uint64_t*)0x7fff001fed50 = v4208;

    // 0x141ad74dc: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad74fa: cmp r8, r11
    *(bytes<0>*)<sym> = 0xffffffe7ddfe6d62;

    // 0x141ad7504: cmp r11, r14
    *(bytes<0>*)<sym> = 0xd1184e9cf;

    // 0x141ad7582: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x83;
    *(uint8_t*)0x7fff001fed5e = 0x4;
    *(uint8_t*)0x7fff001fed5d = 0xdc;
    *(uint8_t*)0x7fff001fed5c = 0x53;
    *(uint8_t*)0x7fff001fed5b = 0xeb;
    *(uint8_t*)0x7fff001fed5a = 0x26;
    *(uint8_t*)0x7fff001fed59 = 0xfb;
    *(uint64_t*)0x7fff001fed58 = v4569;

    // 0x141ad758d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x4a;
    *(uint8_t*)0x7fff001fed62 = 0xb9;
    *(uint8_t*)0x7fff001fed61 = 0x92;
    *(uint64_t*)0x7fff001fed60 = v4588;

    // 0x141ad75a1: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x11eae7e2e903792e;

    // 0x141ad7647: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v4775;

    // 0x141ad7656: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4802;

    // 0x141ad76a0: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad76aa: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad76e5: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad76eb: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad7704: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad774b: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x51;
    *(uint8_t*)0x7fff001fed7e = 0x5a;
    *(uint8_t*)0x7fff001fed7d = 0x8;
    *(uint8_t*)0x7fff001fed7c = 0xd0;
    *(uint8_t*)0x7fff001fed7b = 0x96;
    *(uint8_t*)0x7fff001fed7a = 0x27;
    *(uint8_t*)0x7fff001fed79 = 0xa3;
    *(uint64_t*)0x7fff001fed78 = v5170;

    // 0x141ad7814: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x51;
    *(uint8_t*)0x7fff001fed8e = 0x5a;
    *(uint8_t*)0x7fff001fed8d = 0x8;
    *(uint8_t*)0x7fff001fed8c = 0xd0;
    *(uint8_t*)0x7fff001fed8b = 0x96;
    *(uint8_t*)0x7fff001fed8a = 0x27;
    *(uint8_t*)0x7fff001fed89 = 0xa3;
    *(uint64_t*)0x7fff001fed88 = v5422;

    // 0x141ad7824: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5445;

    // 0x141ad788b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc75ef4138492526;

    // 0x141ad78c3: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5624;

    // 0x141ad794a: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5796;

    // 0x141ad7957: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x48;
    *(uint8_t*)0x7fff001feda6 = 0x1d;
    *(uint8_t*)0x7fff001feda5 = 0x79;
    *(uint8_t*)0x7fff001feda4 = 0xe8;
    *(uint8_t*)0x7fff001feda3 = 0xd8;
    *(uint8_t*)0x7fff001feda2 = 0xea;
    *(uint8_t*)0x7fff001feda1 = 0xd0;
    *(uint64_t*)0x7fff001feda0 = v5443;

    // 0x141ad797a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5855;

    // 0x141ad7995: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141ad79d5: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141ad7a1b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x709d4578208f1b8f;

    // 0x141ad7a26: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141ad7a32: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6059;

    // 0x141ad7a68: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
    *(uint64_t*)0x7fff001fee20 = v5853;

    // 0x141ad7a6f: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5872;

    // 0x141ad7a8b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6191;

    // 0x141ad7b0b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6337;

    // 0x141ad7b20: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcb6ec59c33edfa54;

    // 0x141ad7b27: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141ad7b66: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf65ddb41ad41021e;

    // 0x141ad7b6f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6452;

    // 0x141ad7bb0: mov dword ptr [rcx + r11], ebx
    *(uint8_t*)0x7fff001fedc3 = 0x4a;
    *(uint8_t*)0x7fff001fedc2 = 0xb9;
    *(uint8_t*)0x7fff001fedc1 = 0x92;
    *(uint32_t*)0x7fff001fedc0 = 0x4ab992a4;

    // 0x141ad7bd3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x100035e6a44a2279;

    // 0x141ad7c14: mov qword ptr [r11 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v6617;

    // 0x141ad7c6f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
    *(uint64_t*)0x7fff001fee20 = v6745;

    // 0x141ad7c7e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6768;

    // 0x141ad7ccb: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = t247;
    *(uint8_t*)0x7fff001fee46 = t248;
    *(uint8_t*)0x7fff001fee45 = t249;
    *(uint8_t*)0x7fff001fee44 = t250;
    *(uint8_t*)0x7fff001fee43 = t251;
    *(uint8_t*)0x7fff001fee42 = t252;
    *(uint8_t*)0x7fff001fee41 = t253;
    *(uint64_t*)0x7fff001fee40 = v6753;

    // 0x141ad7cce: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
    *(uint64_t*)0x7fff001fee48 = v6868;

    // 0x141ad7d24: mov qword ptr [r8 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
    *(uint64_t*)0x7fff001fee70 = v7005;

    // 0x141ad7d56: mov qword ptr [r8 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t268;
    *(uint8_t*)0x7fff001fef2e = t269;
    *(uint8_t*)0x7fff001fef2d = t270;
    *(uint8_t*)0x7fff001fef2c = t271;
    *(uint8_t*)0x7fff001fef2b = t272;
    *(uint8_t*)0x7fff001fef2a = t273;
    *(uint8_t*)0x7fff001fef29 = t274;
    *(uint64_t*)0x7fff001fef28 = v7064;

    // 0x141ad7d9c: cmp r14, r9
    *(bytes<0>*)<sym> = 0xd07842bf;

    // 0x141ad7da3: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x2020846a;

    // 0x141ad7dd8: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x51;
    *(uint8_t*)0x7fff001fef36 = 0x5a;
    *(uint8_t*)0x7fff001fef35 = 0x8;
    *(uint8_t*)0x7fff001fef34 = 0xd0;
    *(uint8_t*)0x7fff001fef33 = 0x96;
    *(uint8_t*)0x7fff001fef32 = 0x27;
    *(uint8_t*)0x7fff001fef31 = 0xa3;
    *(uint64_t*)0x7fff001fef30 = v7250;

    // 0x141ad7df7: mov qword ptr [r8 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t275;
    *(uint8_t*)0x7fff001fef46 = t276;
    *(uint8_t*)0x7fff001fef45 = t277;
    *(uint8_t*)0x7fff001fef44 = t278;
    *(uint8_t*)0x7fff001fef43 = t279;
    *(uint8_t*)0x7fff001fef42 = t280;
    *(uint8_t*)0x7fff001fef41 = t281;
    *(uint64_t*)0x7fff001fef40 = v7285;

    // 0x141ad7e0c: mov qword ptr [r8 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t282;
    *(uint8_t*)0x7fff001fef96 = t283;
    *(uint8_t*)0x7fff001fef95 = t284;
    *(uint8_t*)0x7fff001fef94 = t285;
    *(uint8_t*)0x7fff001fef93 = t286;
    *(uint8_t*)0x7fff001fef92 = t287;
    *(uint8_t*)0x7fff001fef91 = t288;
    *(uint64_t*)0x7fff001fef90 = v7318;

    // 0x141ad7e7f: mov qword ptr [r8 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7453;

    // 0x141ad7e86: mov qword ptr [r8 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7445;

    // 0x141ad7ebb: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t289;
    *(uint8_t*)0x7fff001fefb6 = t290;
    *(uint8_t*)0x7fff001fefb5 = t291;
    *(uint8_t*)0x7fff001fefb4 = t292;
    *(uint8_t*)0x7fff001fefb3 = t293;
    *(uint8_t*)0x7fff001fefb2 = t294;
    *(uint8_t*)0x7fff001fefb1 = t295;
    *(uint64_t*)0x7fff001fefb0 = v7523;

    // 0x141ad7edc: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x64;
    *(uint8_t*)0x7fff001fefde = 0xea;
    *(uint8_t*)0x7fff001fefdd = 0x40;
    *(uint8_t*)0x7fff001fefdc = 0x68;
    *(uint8_t*)0x7fff001fefdb = 0xba;
    *(uint8_t*)0x7fff001fefda = 0x15;
    *(uint8_t*)0x7fff001fefd9 = 0xe3;
    *(uint64_t*)0x7fff001fefd8 = v7553;

    // 0x141ad7ef8: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t296;
    *(uint8_t*)0x7fff001fefe6 = t297;
    *(uint8_t*)0x7fff001fefe5 = t298;
    *(uint8_t*)0x7fff001fefe4 = t299;
    *(uint8_t*)0x7fff001fefe3 = t300;
    *(uint8_t*)0x7fff001fefe2 = t301;
    *(uint8_t*)0x7fff001fefe1 = t302;
    *(uint64_t*)0x7fff001fefe0 = v7584;

    // 0x14049f828: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14049f82d;

    // 0x14049f835: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x14049f839;

    // 0x515a08d09627ba86: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = 0xe8;
```
