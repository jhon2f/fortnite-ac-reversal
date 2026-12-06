# Devirtualized pseudocode — chain bdll_1803eb1cf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eb1cf` |
| seed | `0x80abe06fb4b70eb8` |
| insns_emulated | `1002` |
| expected_insns | `910` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 888 |
| raw mem_writes | 1187 |
| stmts after lifting | 2075 |
| constant-only writes before fold | 1339 |
| constant-only writes after fold  | 1339 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 633 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x952b328e43cecc9e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2820)
    t2 = (v2916 + v2897)
    t3 = (v2937 + v2897)
    t4 = (v2997 + v2978)
    t5 = (v3059 - v2820)
    t6 = (v3137 - v3338)
    t7 = (v3765 + v3738)
    t8 = (v3833 + v3783)
    t9 = (v5896 - v5898)
   t10 = (v5922 - v5914)
   t11 = (v5900 - v5947)
   t12 = (v5963 - v5914)
   t13 = -(v5914)
   t14 = (v5914 + v5932)
   t15 = (v5965 - v5932)
   t16 = (v5973 - v5932)
   t17 = (v5981 + v6001)
   t18 = (v5955 - v6001)
   t19 = (v5991 - v6001)
   t20 = (v6037 + v6063)
   t21 = (v6053 - v6063)
   t22 = (v6163 + v6165)
   t23 = (v6195 - v6189)
   t24 = (v6203 + v6250)
   t25 = (v6165 - v6211)
   t26 = (v6266 - v6262)
   t27 = (v6252 - v6262)
   t28 = (v6290 + v6262)
   t29 = (v6274 + v6306)
   t30 = (v6332 - v6348)
   t31 = (v6340 + v6348)
   t32 = (v6424 + v6422)
   t33 = (v6424 - v6484)
   t34 = (v6486 - v6482)
   t35 = (v6494 + v6422)
   t36 = (v6602 - v6620)
   t37 = (v6450 + v3059)
   t38 = (v6689 - v6707)
   t39 = (v6719 + v6754)
   t40 = (v6797 - v6799)
   t41 = (v6799 + v6816)
   t42 = (v6828 - v6820)
   t43 = (v6816 + v6838)
   t44 = (v6838 + v6820)
   t45 = -(v6844)
   t46 = (v6944 - v6852)
   t47 = (v6962 - v6978)
   t48 = (v6970 + v6978)
   t49 = (v7023 + v7025)
   t50 = (v7027 + v2897)
   t51 = (v7067 - v7063)
   t52 = (v7095 + v7083)
   t53 = (v7541 * v7539)
   t54 = (v7547 >> 0x20)
   t55 = (v7556 >> 0x3c)
   t56 = (v7549 >> (zext<64>(extract<7:0>(v7558)) & 0x3f))
   t57 = (v7565 ^ v7543)
   t58 = (v7572 * v7539)
   t59 = (v7579 ^ v7537)
   t60 = (v7590 * v7583)
   t61 = (v7596 ^ v7592)
   t62 = (v7583 * v7613)
   t63 = (v7619 ^ v7615)
   t64 = (v7638 * v7535)
   t65 = extract<127:64>((zext<?>(v7638) * 0x7c001c1e))
   t66 = extract<63:0>(bvudiv(concat(v7641, v7640), zext<?>(v7427)))
   t67 = extract<63:0>(bvurem(concat(v7641, v7640), zext<?>(v7427)))
   t68 = extract<63:56>(v2059)
   t69 = extract<55:48>(v2059)
   t70 = extract<47:40>(v2059)
   t71 = extract<39:32>(v2059)
   t72 = extract<31:24>(v2059)
   t73 = extract<23:16>(v2059)
   t74 = extract<15:8>(v2059)
   t75 = extract<63:56>(v2050)
   t76 = extract<55:48>(v2050)
   t77 = extract<47:40>(v2050)
   t78 = extract<39:32>(v2050)
   t79 = extract<31:24>(v2050)
   t80 = extract<23:16>(v2050)
   t81 = extract<15:8>(v2050)
   t82 = extract<63:56>(v2056)
   t83 = extract<55:48>(v2056)
   t84 = extract<47:40>(v2056)
   t85 = extract<39:32>(v2056)
   t86 = extract<31:24>(v2056)
   t87 = extract<23:16>(v2056)
   t88 = extract<15:8>(v2056)
   t89 = extract<63:56>(v2048)
   t90 = extract<55:48>(v2048)
   t91 = extract<47:40>(v2048)
   t92 = extract<39:32>(v2048)
   t93 = extract<31:24>(v2048)
   t94 = extract<23:16>(v2048)
   t95 = extract<15:8>(v2048)
   t96 = extract<63:56>(v2049)
   t97 = extract<55:48>(v2049)
   t98 = extract<47:40>(v2049)
   t99 = extract<39:32>(v2049)
  t100 = extract<31:24>(v2049)
  t101 = extract<23:16>(v2049)
  t102 = extract<15:8>(v2049)
  t103 = extract<63:56>(v2055)
  t104 = extract<55:48>(v2055)
  t105 = extract<47:40>(v2055)
  t106 = extract<39:32>(v2055)
  t107 = extract<31:24>(v2055)
  t108 = extract<23:16>(v2055)
  t109 = extract<15:8>(v2055)
  t110 = extract<63:56>(v2054)
  t111 = extract<55:48>(v2054)
  t112 = extract<47:40>(v2054)
  t113 = extract<39:32>(v2054)
  t114 = extract<31:24>(v2054)
  t115 = extract<23:16>(v2054)
  t116 = extract<15:8>(v2054)
  t117 = extract<63:56>(v2051)
  t118 = extract<55:48>(v2051)
  t119 = extract<47:40>(v2051)
  t120 = extract<39:32>(v2051)
  t121 = extract<31:24>(v2051)
  t122 = extract<23:16>(v2051)
  t123 = extract<15:8>(v2051)
  t124 = extract<63:56>(v2247)
  t125 = extract<55:48>(v2247)
  t126 = extract<47:40>(v2247)
  t127 = extract<39:32>(v2247)
  t128 = extract<31:24>(v2247)
  t129 = extract<23:16>(v2247)
  t130 = extract<15:8>(v2247)
  t131 = extract<63:56>(v2058)
  t132 = extract<55:48>(v2058)
  t133 = extract<47:40>(v2058)
  t134 = extract<39:32>(v2058)
  t135 = extract<31:24>(v2058)
  t136 = extract<23:16>(v2058)
  t137 = extract<15:8>(v2058)
  t138 = extract<63:56>(v2053)
  t139 = extract<55:48>(v2053)
  t140 = extract<47:40>(v2053)
  t141 = extract<39:32>(v2053)
  t142 = extract<31:24>(v2053)
  t143 = extract<23:16>(v2053)
  t144 = extract<15:8>(v2053)
  t145 = extract<63:56>(v2057)
  t146 = extract<55:48>(v2057)
  t147 = extract<47:40>(v2057)
  t148 = extract<39:32>(v2057)
  t149 = extract<31:24>(v2057)
  t150 = extract<23:16>(v2057)
  t151 = extract<15:8>(v2057)
  t152 = extract<63:56>(v2805)
  t153 = extract<55:48>(v2805)
  t154 = extract<47:40>(v2805)
  t155 = extract<39:32>(v2805)
  t156 = extract<31:24>(v2805)
  t157 = extract<23:16>(v2805)
  t158 = extract<15:8>(v2805)
  t159 = extract<63:56>(v2918)
  t160 = extract<55:48>(v2918)
  t161 = extract<47:40>(v2918)
  t162 = extract<39:32>(v2918)
  t163 = extract<31:24>(v2918)
  t164 = extract<23:16>(v2918)
  t165 = extract<15:8>(v2918)
  t166 = extract<63:56>(v2939)
  t167 = extract<55:48>(v2939)
  t168 = extract<47:40>(v2939)
  t169 = extract<39:32>(v2939)
  t170 = extract<31:24>(v2939)
  t171 = extract<23:16>(v2939)
  t172 = extract<15:8>(v2939)
  t173 = extract<63:56>(v2999)
  t174 = extract<55:48>(v2999)
  t175 = extract<47:40>(v2999)
  t176 = extract<39:32>(v2999)
  t177 = extract<31:24>(v2999)
  t178 = extract<23:16>(v2999)
  t179 = extract<15:8>(v2999)
  t180 = extract<63:56>(v3031)
  t181 = extract<55:48>(v3031)
  t182 = extract<47:40>(v3031)
  t183 = extract<39:32>(v3031)
  t184 = extract<31:24>(v3031)
  t185 = extract<23:16>(v3031)
  t186 = extract<15:8>(v3031)
  t187 = extract<63:56>(v3044)
  t188 = extract<55:48>(v3044)
  t189 = extract<47:40>(v3044)
  t190 = extract<39:32>(v3044)
  t191 = extract<31:24>(v3044)
  t192 = extract<23:16>(v3044)
  t193 = extract<15:8>(v3044)
  t194 = extract<63:56>(v3059)
  t195 = extract<55:48>(v3059)
  t196 = extract<47:40>(v3059)
  t197 = extract<39:32>(v3059)
  t198 = extract<31:24>(v3059)
  t199 = extract<23:16>(v3059)
  t200 = extract<15:8>(v3059)
  t201 = extract<63:56>(v3072)
  t202 = extract<55:48>(v3072)
  t203 = extract<47:40>(v3072)
  t204 = extract<39:32>(v3072)
  t205 = extract<31:24>(v3072)
  t206 = extract<23:16>(v3072)
  t207 = extract<15:8>(v3072)
  t208 = extract<63:56>(v3085)
  t209 = extract<55:48>(v3085)
  t210 = extract<47:40>(v3085)
  t211 = extract<39:32>(v3085)
  t212 = extract<31:24>(v3085)
  t213 = extract<23:16>(v3085)
  t214 = extract<15:8>(v3085)
  t215 = extract<63:56>(v3111)
  t216 = extract<55:48>(v3111)
  t217 = extract<47:40>(v3111)
  t218 = extract<39:32>(v3111)
  t219 = extract<31:24>(v3111)
  t220 = extract<23:16>(v3111)
  t221 = extract<15:8>(v3111)
  t222 = extract<63:56>(v3748)
  t223 = extract<55:48>(v3748)
  t224 = extract<47:40>(v3748)
  t225 = extract<39:32>(v3748)
  t226 = extract<31:24>(v3748)
  t227 = extract<23:16>(v3748)
  t228 = extract<15:8>(v3748)
  t229 = extract<63:56>(v4071)
  t230 = extract<55:48>(v4071)
  t231 = extract<47:40>(v4071)
  t232 = extract<39:32>(v4071)
  t233 = extract<31:24>(v4071)
  t234 = extract<23:16>(v4071)
  t235 = extract<15:8>(v4071)
  t236 = extract<63:56>(v6098)
  t237 = extract<55:48>(v6098)
  t238 = extract<47:40>(v6098)
  t239 = extract<39:32>(v6098)
  t240 = extract<31:24>(v6098)
  t241 = extract<23:16>(v6098)
  t242 = extract<15:8>(v6098)
  t243 = extract<63:56>(v6372)
  t244 = extract<55:48>(v6372)
  t245 = extract<47:40>(v6372)
  t246 = extract<39:32>(v6372)
  t247 = extract<31:24>(v6372)
  t248 = extract<23:16>(v6372)
  t249 = extract<15:8>(v6372)
  t250 = extract<63:56>(v6758)
  t251 = extract<55:48>(v6758)
  t252 = extract<47:40>(v6758)
  t253 = extract<39:32>(v6758)
  t254 = extract<31:24>(v6758)
  t255 = extract<23:16>(v6758)
  t256 = extract<15:8>(v6758)
  t257 = extract<63:56>(v7004)
  t258 = extract<55:48>(v7004)
  t259 = extract<47:40>(v7004)
  t260 = extract<39:32>(v7004)
  t261 = extract<31:24>(v7004)
  t262 = extract<23:16>(v7004)
  t263 = extract<15:8>(v7004)
  t264 = extract<63:56>(v7103)
  t265 = extract<55:48>(v7103)
  t266 = extract<47:40>(v7103)
  t267 = extract<39:32>(v7103)
  t268 = extract<31:24>(v7103)
  t269 = extract<23:16>(v7103)
  t270 = extract<15:8>(v7103)
  t271 = extract<63:56>(v7463)
  t272 = extract<55:48>(v7463)
  t273 = extract<47:40>(v7463)
  t274 = extract<39:32>(v7463)
  t275 = extract<31:24>(v7463)
  t276 = extract<23:16>(v7463)
  t277 = extract<15:8>(v7463)
  t278 = extract<63:56>(v7421)
  t279 = extract<55:48>(v7421)
  t280 = extract<47:40>(v7421)
  t281 = extract<39:32>(v7421)
  t282 = extract<31:24>(v7421)
  t283 = extract<23:16>(v7421)
  t284 = extract<15:8>(v7421)
  t285 = extract<63:56>(v7455)
  t286 = extract<55:48>(v7455)
  t287 = extract<47:40>(v7455)
  t288 = extract<39:32>(v7455)
  t289 = extract<31:24>(v7455)
  t290 = extract<23:16>(v7455)
  t291 = extract<15:8>(v7455)
  t292 = (v7449 & v7598)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e7dc77: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18133299e: mov rbp, rsp
    rbp = v2770;

    // 0x1813329a8: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1813329b4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1813329c3: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1813329d2: sub rax, r14
    rax = t1;

    // 0x1813329fa: imul rax, r9
    rax = v2822;

    // 0x181332a15: mov rcx, rsi
    rcx = v2887;

    // 0x181332a22: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x181332a27: add rdx, rcx
    rdx = t2;

    // 0x181332a31: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x181332a39: add rdx, rcx
    rdx = t3;

    // 0x181332a5e: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181332a66: add rcx, rsi
    rcx = t4;

    // 0x181332a70: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181332a7b: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x181332a87: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181332a93: mov r13, qword ptr [r12 + 0x50]
    r13 = v2234;

    // 0x181332a98: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x181332aa7: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x181332ab6: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181332ad1: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181332ae0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181332aec: mov r15, qword ptr [r12 + 0x178]
    r15 = v2057;

    // 0x181332b01: mov rsi, rax
    rsi = v3139;

    // 0x181332b13: mov r8, rsi
    r8 = v3176;

    // 0x181332b1a: or rdx, r8
    rdx = v3143;

    // 0x181332b48: add rcx, r8
    rcx = v3254;

    // 0x181332b93: mov rdi, r13
    rdi = v3057;

    // 0x181332b96: mov r8, r14
    r8 = v2820;

    // 0x181332bac: imul rcx, r9
    rcx = v3262;

    // 0x181332bb0: sub r11, r14
    r11 = t5;

    // 0x181332bb3: imul r11, r9
    r11 = v3370;

    // 0x181332bb7: imul rax, r9
    rax = v3358;

    // 0x181332bc9: mov rdi, r10
    rdi = v2818;

    // 0x181332c27: imul r10, rax
    r10 = v3498;

    // 0x181332c4d: mov r14, rax
    r14 = v3539;

    // 0x181332c78: imul rdx, r14
    rdx = v3592;

    // 0x181332ca9: imul rsi, r9
    rsi = v3631;

    // 0x181332cba: mov rdx, rdi
    rdx = v3399;

    // 0x181332cc3: mov rsi, r8
    rsi = v3338;

    // 0x181332cdc: imul rdi, rsi
    rdi = v3709;

    // 0x181332ce3: sub r15, r8
    r15 = t6;

    // 0x181332ce6: mov rax, r9
    rax = v2861;

    // 0x181332ce9: imul rax, r15
    rax = v3738;

    // 0x181332d02: add rax, r15
    rax = t7;

    // 0x181332d0f: mov r13, qword ptr [rbp - 0x70]
    r13 = v3124;

    // 0x181332d13: mov r14, r13
    r14 = v3793;

    // 0x181332d16: xor r14, rsi
    r14 = v3791;

    // 0x181332d1d: mov rcx, r14
    rcx = v3804;

    // 0x181332d24: mov rbx, r14
    rbx = v3804;

    // 0x181332d38: add rcx, rax
    rcx = t8;

    // 0x181332d3b: mov r15, rcx
    r15 = v3835;

    // 0x181332d4f: mov rsi, r13
    rsi = v3793;

    // 0x181332d52: xor rsi, rax
    rsi = v3856;

    // 0x181332d59: mov rcx, rsi
    rcx = v3867;

    // 0x181332d60: mov r14, rsi
    r14 = v3867;

    // 0x181332d8f: mov r14, r13
    r14 = v3793;

    // 0x181332d92: xor r14, rax
    r14 = v3935;

    // 0x181332d99: mov rcx, r14
    rcx = v3946;

    // 0x181332da4: mov r12, r14
    r12 = v3946;

    // 0x181332ddd: sub rsi, r13
    rsi = v4019;

    // 0x181332de4: imul rsi, r9
    rsi = v4038;

    // 0x181332de8: add rsi, r13
    rsi = v4057;

    // 0x181332deb: mov r8, r13
    r8 = v3793;

    // 0x181332dee: imul r15, r9
    r15 = v3843;

    // 0x181332e1c: mov rax, r13
    rax = v3793;

    // 0x181332e1f: xor rax, r12
    rax = v4122;

    // 0x181332e26: mov rcx, rax
    rcx = v4133;

    // 0x181332e2d: mov r13, rax
    r13 = v4133;

    // 0x181332e3e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3308;

    // 0x181332e7a: mov r11, r8
    r11 = v4069;

    // 0x181332e7d: xor r11, rax
    r11 = v4240;

    // 0x181332e84: mov rcx, r11
    rcx = v4251;

    // 0x181332e8b: mov r14, r11
    r14 = v4251;

    // 0x181332ebf: mov r12, rcx
    r12 = v4335;

    // 0x181332ecc: mov r14, r8
    r14 = v4069;

    // 0x181332ecf: mov rbx, r8
    rbx = v4069;

    // 0x181332ed2: xor rbx, rax
    rbx = v4339;

    // 0x181332ed9: mov rcx, rbx
    rcx = v4352;

    // 0x181332ee0: mov r11, rbx
    r11 = v4352;

    // 0x181332ee7: shr r11, cl
    r11 = v4367;

    // 0x181332eea: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3382;

    // 0x181332eee: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3421;

    // 0x181332ef6: mov rdx, r12
    rdx = v4337;

    // 0x181332f11: xor r8, rax
    r8 = v4427;

    // 0x181332f18: mov rcx, r8
    rcx = v4436;

    // 0x181332f1f: mov r9, r8
    r9 = v4436;

    // 0x181332f3d: mov r8, r14
    r8 = v4341;

    // 0x181332f40: xor r8, rax
    r8 = v4483;

    // 0x181332f47: mov rcx, r8
    rcx = v4494;

    // 0x181332f4e: mov rbx, r8
    rbx = v4494;

    // 0x181332f7c: mov r12, qword ptr [rbp - 0x48]
    r12 = v3916;

    // 0x181332f84: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3466;

    // 0x181332f8a: mov r15, qword ptr [rbp - 0x60]
    r15 = v3680;

    // 0x181332f9b: sub r11, r12
    r11 = v4578;

    // 0x181332fa6: imul r11, r8
    r11 = v4580;

    // 0x181332fba: mov r8, r14
    r8 = v4341;

    // 0x181332fbd: mov r13, r14
    r13 = v4341;

    // 0x181332fc0: xor r8, rax
    r8 = v4614;

    // 0x181332fc7: mov rcx, r8
    rcx = v4627;

    // 0x181332fce: mov r14, r8
    r14 = v4627;

    // 0x181333012: mov r8, rcx
    r8 = v4715;

    // 0x18133301f: mov rdx, r13
    rdx = v4618;

    // 0x181333022: xor rdx, rax
    rdx = v4719;

    // 0x181333029: mov rcx, rdx
    rcx = v4730;

    // 0x181333030: mov rdi, rdx
    rdi = v4730;

    // 0x181333055: add r11, r12
    r11 = v4601;

    // 0x181333058: mov rax, rdi
    rax = v4790;

    // 0x18133306f: add rsi, r11
    rsi = v4808;

    // 0x18133307c: mov rdi, r10
    rdi = v4713;

    // 0x18133307f: xor rdi, rdx
    rdi = v4848;

    // 0x181333086: mov rcx, rdi
    rcx = v4859;

    // 0x18133308d: mov rax, rdi
    rax = v4859;

    // 0x1813330a4: mov r9, r10
    r9 = v4713;

    // 0x1813330a7: xor r9, r8
    r9 = v4895;

    // 0x1813330ae: mov rcx, r9
    rcx = v4906;

    // 0x1813330b5: mov rdi, r9
    rdi = v4906;

    // 0x1813330d7: mov r8, r10
    r8 = v4713;

    // 0x1813330da: xor r8, rdx
    r8 = v4957;

    // 0x1813330e1: mov rcx, r8
    rcx = v4968;

    // 0x1813330e8: mov r9, r8
    r9 = v4968;

    // 0x181333116: mov r9, qword ptr [rbp - 0x38]
    r9 = v3539;

    // 0x181333120: mov r13, r15
    r13 = v4569;

    // 0x181333138: imul rdi, r8
    rdi = v5048;

    // 0x18133314f: mov r11, r10
    r11 = v4713;

    // 0x181333159: mov r9, r10
    r9 = v4713;

    // 0x18133315c: xor r9, r8
    r9 = v5089;

    // 0x181333163: mov rcx, r9
    rcx = v5113;

    // 0x18133316a: mov r10, r9
    r10 = v5113;

    // 0x181333195: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3748;

    // 0x181333199: mov rcx, qword ptr [rcx + r9]
    rcx = v4164;

    // 0x1813331a4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4071;

    // 0x1813331b6: mov r15, r8
    r15 = v5202;

    // 0x1813331ca: mov r9, r11
    r9 = v5091;

    // 0x1813331cd: xor r9, rdx
    r9 = v5222;

    // 0x1813331d4: mov rcx, r9
    rcx = v5233;

    // 0x1813331db: mov r8, r9
    r8 = v5233;

    // 0x1813331f6: mov rax, r8
    rax = v5273;

    // 0x181333216: mov r9, r10
    r9 = v5196;

    // 0x181333219: xor r9, r11
    r9 = v5319;

    // 0x181333220: mov rcx, r9
    rcx = v5330;

    // 0x181333227: mov rax, r9
    rax = v5330;

    // 0x18133323e: mov r14, r10
    r14 = v5196;

    // 0x181333241: xor r14, rbx
    r14 = v5366;

    // 0x181333248: mov rcx, r14
    rcx = v5377;

    // 0x18133324f: mov r9, r14
    r9 = v5377;

    // 0x181333271: mov rbx, r10
    rbx = v5196;

    // 0x181333274: xor rbx, r11
    rbx = v5428;

    // 0x18133327b: mov rcx, rbx
    rcx = v5439;

    // 0x181333282: mov r14, rbx
    r14 = v5439;

    // 0x1813332b7: mov r14, qword ptr [rbp - 0x30]
    r14 = v2861;

    // 0x1813332be: lea rax, [rdi + rdx]
    rax = v5069;

    // 0x1813332da: imul r13, r8
    r13 = v5531;

    // 0x1813332f1: mov r8, r10
    r8 = v5196;

    // 0x1813332f4: xor r8, r11
    r8 = v5572;

    // 0x1813332fb: mov rcx, r8
    rcx = v5583;

    // 0x181333302: mov r14, r8
    r14 = v5583;

    // 0x181333333: mov r14, r8
    r14 = v5646;

    // 0x181333340: mov rbx, r10
    rbx = v5196;

    // 0x181333343: xor rbx, r8
    rbx = v5655;

    // 0x18133334a: mov rcx, rbx
    rcx = v5666;

    // 0x181333351: mov r11, rbx
    r11 = v5666;

    // 0x18133336c: mov rcx, r11
    rcx = v5706;

    // 0x181333375: sub rcx, rdx
    rcx = v5734;

    // 0x1813333a3: mov r13, r14
    r13 = v5653;

    // 0x1813333a6: add rcx, rdx
    rcx = v5786;

    // 0x1813333b7: mov r15, qword ptr [rbp - 0x18]
    r15 = v4398;

    // 0x1813333c9: add rcx, r9
    rcx = v5827;

    // 0x1813333cc: mov rax, qword ptr [rbp - 0x10]
    rax = v4588;

    // 0x1813333d0: imul rcx, rax
    rcx = v5829;

    // 0x1813333eb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4761;

    // 0x1813333fa: or r11, rax
    r11 = v5837;

    // 0x1813333fd: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3044;

    // 0x181333404: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3111;

    // 0x18133340b: sub rcx, r8
    rcx = t9;

    // 0x18133340e: mov rax, r15
    rax = v5821;

    // 0x181333415: add r8, rax
    r8 = v5898;

    // 0x181333418: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3098;

    // 0x18133341c: sub rsi, r8
    rsi = t10;

    // 0x18133341f: imul rsi, r11
    rsi = v5924;

    // 0x181333427: add rax, rsi
    rax = v5932;

    // 0x18133342a: sub rcx, rax
    rcx = t11;

    // 0x18133342d: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3072;

    // 0x181333434: sub rdx, r8
    rdx = t12;

    // 0x181333437: sub r10, r8
    r10 = t13;

    // 0x18133343a: lea rax, [r8 + rsi]
    rax = t14;

    // 0x18133343e: sub rdx, rsi
    rdx = t15;

    // 0x181333441: sub r10, rsi
    r10 = t16;

    // 0x181333444: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5056;

    // 0x181333448: imul rdx, rdi
    rdx = v5983;

    // 0x18133344c: add rax, rdx
    rax = t17;

    // 0x18133344f: sub rcx, rdx
    rcx = t18;

    // 0x181333452: sub r10, rdx
    r10 = t19;

    // 0x181333455: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5202;

    // 0x18133345c: mov rsi, rbx
    rsi = v6029;

    // 0x181333463: add rax, rsi
    rax = v6005;

    // 0x181333466: sub r10, rsi
    r10 = v6021;

    // 0x181333469: sub rcx, rsi
    rcx = v6013;

    // 0x18133346c: mov r14, qword ptr [rbp - 0x38]
    r14 = v5539;

    // 0x181333470: imul r10, r14
    r10 = v6045;

    // 0x181333474: add rax, r10
    rax = t20;

    // 0x181333477: sub rcx, r10
    rcx = t21;

    // 0x181333482: add rcx, rax
    rcx = v6067;

    // 0x181333485: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2673;

    // 0x181333489: mov rax, qword ptr [rbp - 0x28]
    rax = v5800;

    // 0x18133349e: mov r10, qword ptr [rbp - 0x60]
    r10 = v3680;

    // 0x1813334a5: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2869;

    // 0x1813334c6: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2918;

    // 0x1813334cd: add rax, rcx
    rax = t22;

    // 0x1813334d4: mov r8, r12
    r8 = v6155;

    // 0x1813334d7: sub r8, rax
    r8 = v6179;

    // 0x1813334da: imul r8, r11
    r8 = v6181;

    // 0x1813334de: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2939;

    // 0x1813334e2: sub rdx, rax
    rdx = v6193;

    // 0x1813334e5: sub rdx, r8
    rdx = t23;

    // 0x1813334e8: add r8, rax
    r8 = v6189;

    // 0x1813334fc: mov rsi, rax
    rsi = v6229;

    // 0x18133350d: add rdx, rax
    rdx = t24;

    // 0x181333510: mov rax, rdx
    rax = v6252;

    // 0x181333513: imul rax, rdi
    rax = v6260;

    // 0x181333517: sub rcx, r8
    rcx = t25;

    // 0x18133351a: sub rcx, rax
    rcx = t26;

    // 0x18133351d: sub rdx, rax
    rdx = t27;

    // 0x181333523: add r8, rax
    r8 = t28;

    // 0x181333530: add rcx, rax
    rcx = t29;

    // 0x181333533: mov rax, rcx
    rax = v6308;

    // 0x18133353a: mov r15, rbx
    r15 = v6029;

    // 0x18133353d: sub rdx, rax
    rdx = v6282;

    // 0x181333540: sub rcx, rax
    rcx = v6308;

    // 0x181333543: add r8, rax
    r8 = v6298;

    // 0x181333546: imul rdx, r14
    rdx = v6324;

    // 0x18133354a: sub rcx, rdx
    rcx = t30;

    // 0x18133354d: add r8, rdx
    r8 = t31;

    // 0x181333554: add r8, rcx
    r8 = v6360;

    // 0x181333557: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x18133356c: mov rbx, qword ptr [rbp - 0x130]
    rbx = v2960;

    // 0x18133358d: mov r10, qword ptr [rbp - 0x138]
    r10 = v2999;

    // 0x181333594: lea r14, [r10 + rsi]
    r14 = t32;

    // 0x181333598: mov r11, qword ptr [rbp - 0x18]
    r11 = v4398;

    // 0x1813335a0: mov r13, rcx
    r13 = v6414;

    // 0x1813335a3: sub r13, r14
    r13 = v6434;

    // 0x1813335a6: imul r13, qword ptr [rbp - 0x10]
    r13 = v6436;

    // 0x1813335ab: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2978;

    // 0x1813335b6: mov rax, qword ptr [rbp - 0xb0]
    rax = v4713;

    // 0x1813335bd: add rax, r8
    rax = v6450;

    // 0x1813335c0: sub rax, r14
    rax = v6454;

    // 0x1813335c6: imul rax, rdi
    rax = v6470;

    // 0x1813335ca: mov rdi, rax
    rdi = v6478;

    // 0x1813335cd: lea rax, [r14 + r13]
    rax = v6444;

    // 0x1813335d1: sub r10, rax
    r10 = t33;

    // 0x1813335d4: sub r10, rdi
    r10 = t34;

    // 0x1813335d7: add r10, rsi
    r10 = t35;

    // 0x1813335da: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3401;

    // 0x1813335e4: sub rsi, r14
    rsi = v6512;

    // 0x1813335ea: mov rdx, r10
    rdx = v6502;

    // 0x1813335f4: sub rsi, rdx
    rsi = v6542;

    // 0x18133361b: sub r10, rdx
    r10 = v6502;

    // 0x18133361e: add rax, rdx
    rax = v6538;

    // 0x181333621: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5539;

    // 0x181333625: imul r14, rdx
    r14 = v6560;

    // 0x181333629: sub r10, r14
    r10 = t36;

    // 0x18133362c: add rax, r14
    rax = v6620;

    // 0x18133362f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5798;

    // 0x181333637: add rax, r10
    rax = v6632;

    // 0x18133363a: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x181333645: add r8, qword ptr [rbp - 0x110]
    r8 = t37;

    // 0x18133364c: mov r10, r11
    r10 = v6428;

    // 0x181333653: sub rcx, r10
    rcx = v6414;

    // 0x181333656: sub r8, r10
    r8 = v6667;

    // 0x181333659: add r10, r13
    r10 = v6578;

    // 0x18133365c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5889;

    // 0x181333660: imul rcx, rdi
    rcx = v6681;

    // 0x181333664: sub r8, rcx
    r8 = t38;

    // 0x18133366a: mov rax, rdx
    rax = v6618;

    // 0x18133366d: mov r11, rdx
    r11 = v6618;

    // 0x181333670: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5056;

    // 0x181333677: or rax, rbx
    rax = v6733;

    // 0x18133367a: or rax, r15
    rax = v6740;

    // 0x18133367d: imul r8, rax
    r8 = v6711;

    // 0x181333681: add r10, r8
    r10 = t39;

    // 0x18133368b: mov rbx, r14
    rbx = v6654;

    // 0x18133368e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4109;

    // 0x181333699: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4322;

    // 0x1813336a3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3031;

    // 0x1813336aa: mov r10, qword ptr [rbp - 0x148]
    r10 = v3085;

    // 0x1813336b1: sub rcx, r10
    rcx = t40;

    // 0x1813336b7: imul rdx, rcx
    rdx = v6801;

    // 0x1813336bb: add r10, rdx
    r10 = t41;

    // 0x1813336be: mov r8, qword ptr [rbp - 0x80]
    r8 = v3098;

    // 0x1813336c2: sub r8, r10
    r8 = t42;

    // 0x1813336c5: imul r8, rsi
    r8 = v6830;

    // 0x1813336c9: mov rcx, rsi
    rcx = v6731;

    // 0x1813336cc: add rdx, r8
    rdx = t43;

    // 0x1813336cf: add r8, r10
    r8 = t44;

    // 0x1813336d2: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4790;

    // 0x1813336d6: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5273;

    // 0x1813336ed: sub r9, qword ptr [rbp - 0x30]
    r9 = v5854;

    // 0x1813336fe: imul r10, rcx
    r10 = v6892;

    // 0x181333702: mov rcx, r15
    rcx = v6322;

    // 0x18133371d: neg rdx
    rdx = t45;

    // 0x181333724: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5181;

    // 0x18133372b: sub rdi, r8
    rdi = t46;

    // 0x18133372e: sub rdi, rcx
    rdi = v6946;

    // 0x181333731: sub rdx, rcx
    rdx = v6932;

    // 0x181333734: add r8, rcx
    r8 = v6852;

    // 0x181333737: imul rdi, r11
    rdi = v6954;

    // 0x18133373b: sub rdx, rdi
    rdx = t47;

    // 0x18133373e: add r8, rdi
    r8 = t48;

    // 0x181333741: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5798;

    // 0x181333749: add r8, rdx
    r8 = v6990;

    // 0x181333753: mov r14, qword ptr [rbp - 0x160]
    r14 = v2805;

    // 0x181333764: add r14, rcx
    r14 = t49;

    // 0x181333767: add r14, qword ptr [rbp - 0x158]
    r14 = t50;

    // 0x181333778: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4398;

    // 0x181333784: sub r12, rcx
    r12 = v6155;

    // 0x181333787: imul r12, qword ptr [rbp - 0x10]
    r12 = v7055;

    // 0x18133378c: sub r14, rcx
    r14 = v7035;

    // 0x18133378f: sub r14, r12
    r14 = t51;

    // 0x181333792: imul r14, rax
    r14 = v7075;

    // 0x181333796: add rcx, qword ptr [rbp - 0x58]
    rcx = v6229;

    // 0x18133379d: add rcx, r14
    rcx = t52;

    // 0x1813337a7: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3124;

    // 0x1813337bf: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3680;

    // 0x1813337ce: or rcx, rdi
    rcx = v6998;

    // 0x1813337d5: add rcx, qword ptr [rbp - 0xe8]
    rcx = v4019;

    // 0x1813337e3: mov rcx, rsi
    rcx = v6860;

    // 0x1813337e6: mov rax, qword ptr [rbp - 0xa8]
    rax = v5706;

    // 0x1813337f0: sub rax, r13
    rax = v7196;

    // 0x1813337f3: mov rdx, rax
    rdx = v7204;

    // 0x18133380a: add rcx, r13
    rcx = v7224;

    // 0x18133380d: mov rdx, rcx
    rdx = v7232;

    // 0x181333821: add rcx, rax
    rcx = v7244;

    // 0x18133382b: sub r9, r15
    r9 = v6910;

    // 0x18133383b: imul rax, r11
    rax = v7285;

    // 0x181333853: add r8, qword ptr [rbp - 0x118]
    r8 = v3057;

    // 0x181333861: add r8, qword ptr [rbp - 0x30]
    r8 = v7327;

    // 0x181333868: add r8, r15
    r8 = v7343;

    // 0x18133386e: add r8, rcx
    r8 = v7359;

    // 0x181333882: mov r12, rbx
    r12 = v6777;

    // 0x18133388c: pop rbp
    rbp = v2057;

    // 0x1803e294a: mov rsp, r12
    rsp = v7393;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6098;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6372;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6646;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6758;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7004;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7103;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7173;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7437;

    // 0x18014a178: mov rax, rcx
    rax = v7435;

    // 0x18014a185: mov rsi, rcx
    rsi = v7435;

    // 0x18014a188: imul rsi, r11
    rsi = t53;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7543;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t54;

    // 0x18014a193: mov rcx, rsi
    rcx = v7543;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t55;

    // 0x18014a19a: shr rdx, cl
    rdx = t56;

    // 0x18014a19d: xor rdx, rsi
    rdx = t57;

    // 0x18014a1a0: imul rdx, r11
    rdx = t58;

    // 0x18014a1a4: xor rdx, rax
    rdx = t59;

    // 0x18014a1b1: imul rax, rdx
    rax = t60;

    // 0x18014a1bf: xor rcx, rax
    rcx = t61;

    // 0x18014a1d1: imul rdx, rax
    rdx = t62;

    // 0x18014a1df: xor rsi, rdx
    rsi = t63;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7598;

    // 0x18014a1ea: mov rax, r11
    rax = v7628;

    // 0x18014a1ed: mul r10
    rax = t64;
    rdx = t65;

    // 0x18014a1f0: div r8
    rax = t66;
    rdx = t67;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t68;
    *(uint8_t*)0x7fff001fee4e = t69;
    *(uint8_t*)0x7fff001fee4d = t70;
    *(uint8_t*)0x7fff001fee4c = t71;
    *(uint8_t*)0x7fff001fee4b = t72;
    *(uint8_t*)0x7fff001fee4a = t73;
    *(uint8_t*)0x7fff001fee49 = t74;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t75;
    *(uint8_t*)0x7fff001fee7e = t76;
    *(uint8_t*)0x7fff001fee7d = t77;
    *(uint8_t*)0x7fff001fee7c = t78;
    *(uint8_t*)0x7fff001fee7b = t79;
    *(uint8_t*)0x7fff001fee7a = t80;
    *(uint8_t*)0x7fff001fee79 = t81;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t82;
    *(uint8_t*)0x7fff001fee26 = t83;
    *(uint8_t*)0x7fff001fee25 = t84;
    *(uint8_t*)0x7fff001fee24 = t85;
    *(uint8_t*)0x7fff001fee23 = t86;
    *(uint8_t*)0x7fff001fee22 = t87;
    *(uint8_t*)0x7fff001fee21 = t88;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t89;
    *(uint8_t*)0x7fff001feebe = t90;
    *(uint8_t*)0x7fff001feebd = t91;
    *(uint8_t*)0x7fff001feebc = t92;
    *(uint8_t*)0x7fff001feebb = t93;
    *(uint8_t*)0x7fff001feeba = t94;
    *(uint8_t*)0x7fff001feeb9 = t95;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t96;
    *(uint8_t*)0x7fff001feec6 = t97;
    *(uint8_t*)0x7fff001feec5 = t98;
    *(uint8_t*)0x7fff001feec4 = t99;
    *(uint8_t*)0x7fff001feec3 = t100;
    *(uint8_t*)0x7fff001feec2 = t101;
    *(uint8_t*)0x7fff001feec1 = t102;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t103;
    *(uint8_t*)0x7fff001feee6 = t104;
    *(uint8_t*)0x7fff001feee5 = t105;
    *(uint8_t*)0x7fff001feee4 = t106;
    *(uint8_t*)0x7fff001feee3 = t107;
    *(uint8_t*)0x7fff001feee2 = t108;
    *(uint8_t*)0x7fff001feee1 = t109;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t110;
    *(uint8_t*)0x7fff001feefe = t111;
    *(uint8_t*)0x7fff001feefd = t112;
    *(uint8_t*)0x7fff001feefc = t113;
    *(uint8_t*)0x7fff001feefb = t114;
    *(uint8_t*)0x7fff001feefa = t115;
    *(uint8_t*)0x7fff001feef9 = t116;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t117;
    *(uint8_t*)0x7fff001fef0e = t118;
    *(uint8_t*)0x7fff001fef0d = t119;
    *(uint8_t*)0x7fff001fef0c = t120;
    *(uint8_t*)0x7fff001fef0b = t121;
    *(uint8_t*)0x7fff001fef0a = t122;
    *(uint8_t*)0x7fff001fef09 = t123;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t124;
    *(uint8_t*)0x7fff001fef36 = t125;
    *(uint8_t*)0x7fff001fef35 = t126;
    *(uint8_t*)0x7fff001fef34 = t127;
    *(uint8_t*)0x7fff001fef33 = t128;
    *(uint8_t*)0x7fff001fef32 = t129;
    *(uint8_t*)0x7fff001fef31 = t130;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t131;
    *(uint8_t*)0x7fff001fef66 = t132;
    *(uint8_t*)0x7fff001fef65 = t133;
    *(uint8_t*)0x7fff001fef64 = t134;
    *(uint8_t*)0x7fff001fef63 = t135;
    *(uint8_t*)0x7fff001fef62 = t136;
    *(uint8_t*)0x7fff001fef61 = t137;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t138;
    *(uint8_t*)0x7fff001fef7e = t139;
    *(uint8_t*)0x7fff001fef7d = t140;
    *(uint8_t*)0x7fff001fef7c = t141;
    *(uint8_t*)0x7fff001fef7b = t142;
    *(uint8_t*)0x7fff001fef7a = t143;
    *(uint8_t*)0x7fff001fef79 = t144;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t145;
    *(uint8_t*)0x7fff001fefbe = t146;
    *(uint8_t*)0x7fff001fefbd = t147;
    *(uint8_t*)0x7fff001fefbc = t148;
    *(uint8_t*)0x7fff001fefbb = t149;
    *(uint8_t*)0x7fff001fefba = t150;
    *(uint8_t*)0x7fff001fefb9 = t151;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803eb1e6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e7dc88: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e7dc99: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18133299d: push rbp
    *(uint8_t*)0x7fff001fee37 = t145;
    *(uint8_t*)0x7fff001fee36 = t146;
    *(uint8_t*)0x7fff001fee35 = t147;
    *(uint8_t*)0x7fff001fee34 = t148;
    *(uint8_t*)0x7fff001fee33 = t149;
    *(uint8_t*)0x7fff001fee32 = t150;
    *(uint8_t*)0x7fff001fee31 = t151;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813329b0: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1813329bc: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t152;
    *(uint8_t*)0x7fff001fecd6 = t153;
    *(uint8_t*)0x7fff001fecd5 = t154;
    *(uint8_t*)0x7fff001fecd4 = t155;
    *(uint8_t*)0x7fff001fecd3 = t156;
    *(uint8_t*)0x7fff001fecd2 = t157;
    *(uint8_t*)0x7fff001fecd1 = t158;
    *(uint64_t*)0x7fff001fecd0 = v2805;

    // 0x1813329df: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x30e1d9900bc1fee3;

    // 0x1813329e2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1813329f3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x30e1d9900bc1fee4;

    // 0x181332a0b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x1c;
    *(uint8_t*)0x7fff001fed16 = 0xee;
    *(uint8_t*)0x7fff001fed15 = 0x65;
    *(uint8_t*)0x7fff001fed14 = 0xbe;
    *(uint8_t*)0x7fff001fed13 = 0x55;
    *(uint8_t*)0x7fff001fed12 = 0x3d;
    *(uint8_t*)0x7fff001fed11 = 0x4d;
    *(uint64_t*)0x7fff001fed10 = v2869;

    // 0x181332a1b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xe3;
    *(uint8_t*)0x7fff001fecde = 0x11;
    *(uint8_t*)0x7fff001fecdd = 0x1a;
    *(uint8_t*)0x7fff001fecdc = 0x42;
    *(uint8_t*)0x7fff001fecdb = 0xaa;
    *(uint8_t*)0x7fff001fecda = 0xa2;
    *(uint8_t*)0x7fff001fecd9 = 0xc2;
    *(uint64_t*)0x7fff001fecd8 = v2897;

    // 0x181332a2a: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t159;
    *(uint8_t*)0x7fff001fed0e = t160;
    *(uint8_t*)0x7fff001fed0d = t161;
    *(uint8_t*)0x7fff001fed0c = t162;
    *(uint8_t*)0x7fff001fed0b = t163;
    *(uint8_t*)0x7fff001fed0a = t164;
    *(uint8_t*)0x7fff001fed09 = t165;
    *(uint64_t*)0x7fff001fed08 = v2918;

    // 0x181332a3c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t166;
    *(uint8_t*)0x7fff001fedde = t167;
    *(uint8_t*)0x7fff001feddd = t168;
    *(uint8_t*)0x7fff001feddc = t169;
    *(uint8_t*)0x7fff001feddb = t170;
    *(uint8_t*)0x7fff001fedda = t171;
    *(uint8_t*)0x7fff001fedd9 = t172;
    *(uint64_t*)0x7fff001fedd8 = v2939;

    // 0x181332a4d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x7f;
    *(uint8_t*)0x7fff001fed06 = 0xe2;
    *(uint8_t*)0x7fff001fed05 = 0xf8;
    *(uint8_t*)0x7fff001fed04 = 0xc6;
    *(uint8_t*)0x7fff001fed03 = 0x68;
    *(uint8_t*)0x7fff001fed02 = 0x38;
    *(uint8_t*)0x7fff001fed01 = 0xb9;
    *(uint64_t*)0x7fff001fed00 = v2960;

    // 0x181332a57: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x80;
    *(uint8_t*)0x7fff001fecf6 = 0x1c;
    *(uint8_t*)0x7fff001fecf5 = 0x87;
    *(uint8_t*)0x7fff001fecf4 = 0x3a;
    *(uint8_t*)0x7fff001fecf3 = 0x97;
    *(uint8_t*)0x7fff001fecf2 = 0xa7;
    *(uint8_t*)0x7fff001fecf1 = 0x56;
    *(uint64_t*)0x7fff001fecf0 = v2978;

    // 0x181332a69: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t173;
    *(uint8_t*)0x7fff001fecfe = t174;
    *(uint8_t*)0x7fff001fecfd = t175;
    *(uint8_t*)0x7fff001fecfc = t176;
    *(uint8_t*)0x7fff001fecfb = t177;
    *(uint8_t*)0x7fff001fecfa = t178;
    *(uint8_t*)0x7fff001fecf9 = t179;
    *(uint64_t*)0x7fff001fecf8 = v2999;

    // 0x181332a74: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x64;
    *(uint8_t*)0x7fff001fedae = 0x62;
    *(uint8_t*)0x7fff001fedad = 0xc8;
    *(uint8_t*)0x7fff001fedac = 0x78;
    *(uint8_t*)0x7fff001fedab = 0xb6;
    *(uint8_t*)0x7fff001fedaa = 0xc7;
    *(uint8_t*)0x7fff001feda9 = 0xf3;
    *(uint64_t*)0x7fff001feda8 = v3018;

    // 0x181332a80: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t180;
    *(uint8_t*)0x7fff001fece6 = t181;
    *(uint8_t*)0x7fff001fece5 = t182;
    *(uint8_t*)0x7fff001fece4 = t183;
    *(uint8_t*)0x7fff001fece3 = t184;
    *(uint8_t*)0x7fff001fece2 = t185;
    *(uint8_t*)0x7fff001fece1 = t186;
    *(uint64_t*)0x7fff001fece0 = v3031;

    // 0x181332a8c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t187;
    *(uint8_t*)0x7fff001fed36 = t188;
    *(uint8_t*)0x7fff001fed35 = t189;
    *(uint8_t*)0x7fff001fed34 = t190;
    *(uint8_t*)0x7fff001fed33 = t191;
    *(uint8_t*)0x7fff001fed32 = t192;
    *(uint8_t*)0x7fff001fed31 = t193;
    *(uint64_t*)0x7fff001fed30 = v3044;

    // 0x181332aa0: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t194;
    *(uint8_t*)0x7fff001fed26 = t195;
    *(uint8_t*)0x7fff001fed25 = t196;
    *(uint8_t*)0x7fff001fed24 = t197;
    *(uint8_t*)0x7fff001fed23 = t198;
    *(uint8_t*)0x7fff001fed22 = t199;
    *(uint8_t*)0x7fff001fed21 = t200;
    *(uint64_t*)0x7fff001fed20 = v3059;

    // 0x181332aaf: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t201;
    *(uint8_t*)0x7fff001fed2e = t202;
    *(uint8_t*)0x7fff001fed2d = t203;
    *(uint8_t*)0x7fff001fed2c = t204;
    *(uint8_t*)0x7fff001fed2b = t205;
    *(uint8_t*)0x7fff001fed2a = t206;
    *(uint8_t*)0x7fff001fed29 = t207;
    *(uint64_t*)0x7fff001fed28 = v3072;

    // 0x181332abe: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t208;
    *(uint8_t*)0x7fff001fecee = t209;
    *(uint8_t*)0x7fff001feced = t210;
    *(uint8_t*)0x7fff001fecec = t211;
    *(uint8_t*)0x7fff001feceb = t212;
    *(uint8_t*)0x7fff001fecea = t213;
    *(uint8_t*)0x7fff001fece9 = t214;
    *(uint64_t*)0x7fff001fece8 = v3085;

    // 0x181332acd: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v3098;

    // 0x181332ad9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t215;
    *(uint8_t*)0x7fff001fed3e = t216;
    *(uint8_t*)0x7fff001fed3d = t217;
    *(uint8_t*)0x7fff001fed3c = t218;
    *(uint8_t*)0x7fff001fed3b = t219;
    *(uint8_t*)0x7fff001fed3a = t220;
    *(uint8_t*)0x7fff001fed39 = t221;
    *(uint64_t*)0x7fff001fed38 = v3111;

    // 0x181332ae8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3124;

    // 0x181332b0a: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181332b24: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181332b82: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3308;

    // 0x181332bbb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3382;

    // 0x181332bcf: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xb7;
    *(uint8_t*)0x7fff001fed46 = 0xb2;
    *(uint8_t*)0x7fff001fed45 = 0xba;
    *(uint8_t*)0x7fff001fed44 = 0x70;
    *(uint8_t*)0x7fff001fed43 = 0xcf;
    *(uint8_t*)0x7fff001fed42 = 0xde;
    *(uint8_t*)0x7fff001fed41 = 0x38;
    *(uint64_t*)0x7fff001fed40 = v3401;

    // 0x181332be3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3421;

    // 0x181332c00: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x97c672726a52468c;

    // 0x181332c06: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3466;

    // 0x181332c35: cmp rdi, rbx
    *(bytes<0>*)<sym> = 0x6c678bbdd6546c77;

    // 0x181332c47: cmp rdi, r14
    *(bytes<0>*)<sym> = 0x6c678bbdd6546c78;

    // 0x181332c50: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3539;

    // 0x181332c54: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x9;
    *(uint64_t*)0x18 = v3289;

    // 0x181332c9c: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v3057;

    // 0x181332ced: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t222;
    *(uint8_t*)0x7fff001fee0e = t223;
    *(uint8_t*)0x7fff001fee0d = t224;
    *(uint8_t*)0x7fff001fee0c = t225;
    *(uint8_t*)0x7fff001fee0b = t226;
    *(uint8_t*)0x7fff001fee0a = t227;
    *(uint8_t*)0x7fff001fee09 = t228;
    *(uint64_t*)0x7fff001fee08 = v3748;

    // 0x181332cfe: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xe8;
    *(uint8_t*)0x7fff001fedd6 = 0x17;
    *(uint8_t*)0x7fff001fedd5 = 0x7d;
    *(uint8_t*)0x7fff001fedd4 = 0xec;
    *(uint8_t*)0x7fff001fedd3 = 0x41;
    *(uint8_t*)0x7fff001fedd2 = 0x36;
    *(uint8_t*)0x7fff001fedd1 = 0xdf;
    *(uint64_t*)0x7fff001fedd0 = v3680;

    // 0x181332d81: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3916;

    // 0x181332da0: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x181332dc2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xa2;
    *(uint8_t*)0x7fff001fed56 = 0xa3;
    *(uint8_t*)0x7fff001fed55 = 0x7;
    *(uint8_t*)0x7fff001fed54 = 0x1e;
    *(uint8_t*)0x7fff001fed53 = 0x27;
    *(uint8_t*)0x7fff001fed52 = 0x89;
    *(uint8_t*)0x7fff001fed51 = 0xe6;
    *(uint64_t*)0x7fff001fed50 = v3999;

    // 0x181332dd6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xe0;
    *(uint8_t*)0x7fff001fed4a = 0x1a;
    *(uint8_t*)0x7fff001fed49 = 0x4e;
    *(uint64_t*)0x7fff001fed48 = v4019;

    // 0x181332de0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2861;

    // 0x181332df2: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t229;
    *(uint8_t*)0x7fff001fee16 = t230;
    *(uint8_t*)0x7fff001fee15 = t231;
    *(uint8_t*)0x7fff001fee14 = t232;
    *(uint8_t*)0x7fff001fee13 = t233;
    *(uint8_t*)0x7fff001fee12 = t234;
    *(uint8_t*)0x7fff001fee11 = t235;
    *(uint64_t*)0x7fff001fee10 = v4071;

    // 0x181332e0b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4109;

    // 0x181332e42: mov qword ptr [r11 + r15], rcx
    *(uint8_t*)0x7 = 0xd9;
    *(uint8_t*)0x6 = 0xa7;
    *(uint8_t*)0x5 = 0xbb;
    *(uint8_t*)0x4 = 0xf;
    *(uint8_t*)0x3 = 0xf1;
    *(uint8_t*)0x2 = 0x3c;
    *(uint8_t*)0x1 = 0x58;
    *(uint64_t*)0x0 = v4164;

    // 0x181332e62: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4211;

    // 0x181332eae: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1cf8dfd85b7d7c6a;

    // 0x181332eb5: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4322;

    // 0x181332ef2: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x180320b7f = 0x0;
    *(uint8_t*)0x180320b7e = 0x0;
    *(uint8_t*)0x180320b7d = 0x0;
    *(uint8_t*)0x180320b7c = 0x0;
    *(uint8_t*)0x180320b7b = 0x7c;
    *(uint8_t*)0x180320b7a = 0x0;
    *(uint8_t*)0x180320b79 = 0x1c;
    *(uint64_t*)0x180320b78 = v4383;

    // 0x181332efc: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4398;

    // 0x181332fa2: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4588;

    // 0x181332fe2: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x180320b87 = 0x0;
    *(uint8_t*)0x180320b86 = 0x0;
    *(uint8_t*)0x180320b85 = 0x0;
    *(uint8_t*)0x180320b84 = 0x0;
    *(uint8_t*)0x180320b83 = 0xe0;
    *(uint8_t*)0x180320b82 = 0x1a;
    *(uint8_t*)0x180320b81 = 0x4e;
    *(uint64_t*)0x180320b80 = v4061;

    // 0x181332ffe: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc0068e9b18e8a6ee;

    // 0x181333040: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4761;

    // 0x181333051: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xa0;
    *(uint8_t*)0x7fff001fedee = 0x5b;
    *(uint8_t*)0x7fff001feded = 0x2;
    *(uint8_t*)0x7fff001fedec = 0x88;
    *(uint8_t*)0x7fff001fedeb = 0xd8;
    *(uint8_t*)0x7fff001fedea = 0xcb;
    *(uint8_t*)0x7fff001fede9 = 0xf7;
    *(uint64_t*)0x7fff001fede8 = v4790;

    // 0x181333134: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5056;

    // 0x181333152: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4713;

    // 0x18133318b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcb6782d3e029e4f5;

    // 0x18133319d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xd9;
    *(uint8_t*)0x7fff001fed6e = 0xa7;
    *(uint8_t*)0x7fff001fed6d = 0xbb;
    *(uint8_t*)0x7fff001fed6c = 0xf;
    *(uint8_t*)0x7fff001fed6b = 0xf1;
    *(uint8_t*)0x7fff001fed6a = 0x3c;
    *(uint8_t*)0x7fff001fed69 = 0x58;
    *(uint64_t*)0x7fff001fed68 = v5181;

    // 0x1813331b9: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5202;

    // 0x1813331ef: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x6f;
    *(uint8_t*)0x7fff001fed76 = 0xde;
    *(uint8_t*)0x7fff001fed75 = 0x55;
    *(uint8_t*)0x7fff001fed74 = 0xc5;
    *(uint8_t*)0x7fff001fed73 = 0xdb;
    *(uint8_t*)0x7fff001fed72 = 0xe5;
    *(uint8_t*)0x7fff001fed71 = 0x5d;
    *(uint64_t*)0x7fff001fed70 = v5273;

    // 0x1813332d6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5539;

    // 0x181333320: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1bbd7325002d9bf1;

    // 0x181333365: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x76;
    *(uint8_t*)0x7fff001fed8e = 0x69;
    *(uint8_t*)0x7fff001fed8d = 0xef;
    *(uint8_t*)0x7fff001fed8c = 0x74;
    *(uint8_t*)0x7fff001fed8b = 0x84;
    *(uint8_t*)0x7fff001fed8a = 0x13;
    *(uint8_t*)0x7fff001fed89 = 0x7a;
    *(uint64_t*)0x7fff001fed88 = v5706;

    // 0x1813333a9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x20;
    *(uint8_t*)0x7fff001fee0e = 0x2c;
    *(uint8_t*)0x7fff001fee0d = 0x9e;
    *(uint8_t*)0x7fff001fee0c = 0x80;
    *(uint8_t*)0x7fff001fee0b = 0x95;
    *(uint8_t*)0x7fff001fee0a = 0xdb;
    *(uint8_t*)0x7fff001fee09 = 0x9c;
    *(uint64_t*)0x7fff001fee08 = v5800;

    // 0x1813333d4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xb5;
    *(uint8_t*)0x7fff001fed96 = 0xde;
    *(uint8_t*)0x7fff001fed95 = 0x8e;
    *(uint8_t*)0x7fff001fed94 = 0x91;
    *(uint8_t*)0x7fff001fed93 = 0x21;
    *(uint8_t*)0x7fff001fed92 = 0xe7;
    *(uint8_t*)0x7fff001fed91 = 0x76;
    *(uint64_t*)0x7fff001fed90 = v5839;

    // 0x1813333f6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5874;

    // 0x181333423: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5889;

    // 0x18133347a: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5798;

    // 0x18133348d: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = 0x20;
    *(uint8_t*)0x7fff001fee46 = 0x2c;
    *(uint8_t*)0x7fff001fee45 = 0x9e;
    *(uint8_t*)0x7fff001fee44 = 0x80;
    *(uint8_t*)0x7fff001fee43 = 0x95;
    *(uint8_t*)0x7fff001fee42 = 0xdb;
    *(uint8_t*)0x7fff001fee41 = 0x9c;
    *(uint64_t*)0x7fff001fee40 = v6108;

    // 0x181333490: mov qword ptr [rdx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t236;
    *(uint8_t*)0x7fff001fee7e = t237;
    *(uint8_t*)0x7fff001fee7d = t238;
    *(uint8_t*)0x7fff001fee7c = t239;
    *(uint8_t*)0x7fff001fee7b = t240;
    *(uint8_t*)0x7fff001fee7a = t241;
    *(uint8_t*)0x7fff001fee79 = t242;
    *(uint64_t*)0x7fff001fee78 = v6098;

    // 0x1813334ff: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x4e;
    *(uint8_t*)0x7fff001fedde = 0x39;
    *(uint8_t*)0x7fff001feddd = 0x4a;
    *(uint8_t*)0x7fff001feddc = 0x3a;
    *(uint8_t*)0x7fff001feddb = 0xd7;
    *(uint8_t*)0x7fff001fedda = 0xe1;
    *(uint8_t*)0x7fff001fedd9 = 0x23;
    *(uint64_t*)0x7fff001fedd8 = v6229;

    // 0x18133355b: mov qword ptr [rax + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t243;
    *(uint8_t*)0x7fff001feebe = t244;
    *(uint8_t*)0x7fff001feebd = t245;
    *(uint8_t*)0x7fff001feebc = t246;
    *(uint8_t*)0x7fff001feebb = t247;
    *(uint8_t*)0x7fff001feeba = t248;
    *(uint8_t*)0x7fff001feeb9 = t249;
    *(uint64_t*)0x7fff001feeb8 = v6372;

    // 0x18133363e: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x7c;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x1c;
    *(uint64_t*)0x7fff001feec0 = v6646;

    // 0x181333684: mov qword ptr [r14 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t250;
    *(uint8_t*)0x7fff001feee6 = t251;
    *(uint8_t*)0x7fff001feee5 = t252;
    *(uint8_t*)0x7fff001feee4 = t253;
    *(uint8_t*)0x7fff001feee3 = t254;
    *(uint8_t*)0x7fff001feee2 = t255;
    *(uint8_t*)0x7fff001feee1 = t256;
    *(uint64_t*)0x7fff001feee0 = v6758;

    // 0x18133374c: mov qword ptr [r14 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t257;
    *(uint8_t*)0x7fff001fef0e = t258;
    *(uint8_t*)0x7fff001fef0d = t259;
    *(uint8_t*)0x7fff001fef0c = t260;
    *(uint8_t*)0x7fff001fef0b = t261;
    *(uint8_t*)0x7fff001fef0a = t262;
    *(uint8_t*)0x7fff001fef09 = t263;
    *(uint64_t*)0x7fff001fef08 = v7004;

    // 0x1813337a0: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t264;
    *(uint8_t*)0x7fff001fef36 = t265;
    *(uint8_t*)0x7fff001fef35 = t266;
    *(uint8_t*)0x7fff001fef34 = t267;
    *(uint8_t*)0x7fff001fef33 = t268;
    *(uint8_t*)0x7fff001fef32 = t269;
    *(uint8_t*)0x7fff001fef31 = t270;
    *(uint64_t*)0x7fff001fef30 = v7103;

    // 0x1813337dc: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe0;
    *(uint8_t*)0x7fff001fefb2 = 0x1a;
    *(uint8_t*)0x7fff001fefb1 = 0x4e;
    *(uint64_t*)0x7fff001fefb0 = v7173;

    // 0x181333824: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x69;
    *(uint8_t*)0x7fff001fefde = 0x45;
    *(uint8_t*)0x7fff001fefdd = 0xbc;
    *(uint8_t*)0x7fff001fefdc = 0xe6;
    *(uint8_t*)0x7fff001fefdb = 0x49;
    *(uint8_t*)0x7fff001fefda = 0x7;
    *(uint8_t*)0x7fff001fefd9 = 0xc8;
    *(uint64_t*)0x7fff001fefd8 = v7256;

    // 0x1803e294d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1803e2952;

    // 0x1803e295a: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1803e295f;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t271;
    *(uint8_t*)0x7fff001feff6 = t272;
    *(uint8_t*)0x7fff001feff5 = t273;
    *(uint8_t*)0x7fff001feff4 = t274;
    *(uint8_t*)0x7fff001feff3 = t275;
    *(uint8_t*)0x7fff001feff2 = t276;
    *(uint8_t*)0x7fff001feff1 = t277;
    *(uint64_t*)0x7fff001feff0 = v7463;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t278;
    *(uint8_t*)0x7fff001fefee = t279;
    *(uint8_t*)0x7fff001fefed = t280;
    *(uint8_t*)0x7fff001fefec = t281;
    *(uint8_t*)0x7fff001fefeb = t282;
    *(uint8_t*)0x7fff001fefea = t283;
    *(uint8_t*)0x7fff001fefe9 = t284;
    *(uint64_t*)0x7fff001fefe8 = v7421;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t285;
    *(uint8_t*)0x7fff001fefe6 = t286;
    *(uint8_t*)0x7fff001fefe5 = t287;
    *(uint8_t*)0x7fff001fefe4 = t288;
    *(uint8_t*)0x7fff001fefe3 = t289;
    *(uint8_t*)0x7fff001fefe2 = t290;
    *(uint8_t*)0x7fff001fefe1 = t291;
    *(uint64_t*)0x7fff001fefe0 = v7455;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7449;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t292;
```
