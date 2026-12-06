# Devirtualized pseudocode — chain bdll_1803de5aa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803de5aa` |
| seed | `0x25176d6c6a34927d` |
| insns_emulated | `4000` |
| expected_insns | `934` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1778` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 871 |
| raw mem_writes | 7231 |
| stmts after lifting | 8102 |
| constant-only writes before fold | 7390 |
| constant-only writes after fold  | 7390 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6656 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xf8293597296e4153
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x177a
```

## CSE common sub-expressions

```
    t1 = (v3025 ^ v3023)
    t2 = (v3027 * v3023)
    t3 = (v3038 >> 0x3c)
    t4 = (v3047 >> 0x20)
    t5 = (v3049 >> (zext<64>(extract<7:0>(v3040)) & 0x3f))
    t6 = (v3056 ^ v3034)
    t7 = (v3075 * v3023)
    t8 = (v3088 ^ v3086)
    t9 = (v3090 * v3086)
   t10 = (v3101 >> 0x3c)
   t11 = (v3110 >> 0x20)
   t12 = (v3112 >> (zext<64>(extract<7:0>(v3103)) & 0x3f))
   t13 = (v3119 ^ v3097)
   t14 = (v3126 * v3086)
   t15 = (v3082 ^ v3133)
   t16 = (v3146 ^ v3144)
   t17 = (v3159 * v3144)
   t18 = (v3170 >> 0x3c)
   t19 = (v3179 >> 0x20)
   t20 = (v3181 >> (zext<64>(extract<7:0>(v3172)) & 0x3f))
   t21 = (v3195 ^ v3137)
   t22 = (v3188 ^ v3166)
   t23 = (v3215 * v3144)
   t24 = (v3222 ^ v3133)
   t25 = (v3248 ^ v3246)
   t26 = (v3250 * v3246)
   t27 = (v3261 >> 0x3c)
   t28 = (v3270 >> 0x20)
   t29 = (v3272 >> (zext<64>(extract<7:0>(v3263)) & 0x3f))
   t30 = (v3286 ^ v3226)
   t31 = (v3279 ^ v3257)
   t32 = (v3306 * v3246)
   t33 = (v3313 ^ v3233)
   t34 = (v3344 ^ v3337)
   t35 = concat(0x0, ((v3358 == 1) ? 0x1 : 0x0))
   t36 = (v3353 | v3197)
   t37 = (v3769 | v3288)
   t38 = concat(0x0, ((v3781 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, (0x1 | ((v3781 == 0) ? 0x1 : 0x0)))
   t40 = zext<?>(v3795)
   t41 = zext<?>(v3798)
   t42 = (v3824 * v3806)
   t43 = (v3830 + v3826)
   t44 = (v3832 * v2055)
   t45 = (v4167 * v3937)
   t46 = (v4169 - v4017)
   t47 = (v4184 - v4163)
   t48 = (v5668 | v3197)
   t49 = concat(extract<63:8>(v5670), ((v5675 == 1) ? 0x1 : 0x0))
   t50 = concat(extract<63:8>(v5670), 0x0)
   t51 = (v5710 ^ v5708)
   t52 = (v5712 * v5708)
   t53 = (v5723 >> 0x3c)
   t54 = (v5732 >> 0x20)
   t55 = (v5734 >> (zext<64>(extract<7:0>(v5725)) & 0x3f))
   t56 = (v5741 ^ v5719)
   t57 = (v5748 * v5708)
   t58 = (v5755 ^ v3133)
   t59 = (v5766 - v5622)
   t60 = (v5784 + v5776)
   t61 = (0x18 + v6293)
   t62 = (v6297 & v6295)
   t63 = (v6366 >> 0x23)
   t64 = zext<?>(v6383)
   t65 = (v6384 << 0x23)
   t66 = (v6392 | v6299)
   t67 = (v6536 - v6529)
   t68 = (v6546 + v6538)
   t69 = (v6653 * v3806)
   t70 = (v6754 * v6756)
   t71 = (v6786 * v6784)
   t72 = (v6788 + v6758)
   t73 = (v6780 * v6752)
   t74 = (v6804 * v6756)
   t75 = (v6806 + v6800)
   t76 = (v6838 * v6756)
   t77 = (v6840 * v6784)
   t78 = (v6842 + v6830)
   t79 = (v6846 + v6830)
   t80 = (v6948 * v6950)
   t81 = (v6950 - v6399)
   t82 = (v6952 - v6399)
   t83 = (v6972 + v6985)
   t84 = (v6964 - v6985)
   t85 = (v6956 - v6985)
   t86 = (v7168 + v7160)
   t87 = extract<63:56>(v2059)
   t88 = extract<55:48>(v2059)
   t89 = extract<47:40>(v2059)
   t90 = extract<39:32>(v2059)
   t91 = extract<31:24>(v2059)
   t92 = extract<23:16>(v2059)
   t93 = extract<15:8>(v2059)
   t94 = extract<63:56>(v2050)
   t95 = extract<55:48>(v2050)
   t96 = extract<47:40>(v2050)
   t97 = extract<39:32>(v2050)
   t98 = extract<31:24>(v2050)
   t99 = extract<23:16>(v2050)
  t100 = extract<15:8>(v2050)
  t101 = extract<63:56>(v2056)
  t102 = extract<55:48>(v2056)
  t103 = extract<47:40>(v2056)
  t104 = extract<39:32>(v2056)
  t105 = extract<31:24>(v2056)
  t106 = extract<23:16>(v2056)
  t107 = extract<15:8>(v2056)
  t108 = extract<63:56>(v2048)
  t109 = extract<55:48>(v2048)
  t110 = extract<47:40>(v2048)
  t111 = extract<39:32>(v2048)
  t112 = extract<31:24>(v2048)
  t113 = extract<23:16>(v2048)
  t114 = extract<15:8>(v2048)
  t115 = extract<63:56>(v2049)
  t116 = extract<55:48>(v2049)
  t117 = extract<47:40>(v2049)
  t118 = extract<39:32>(v2049)
  t119 = extract<31:24>(v2049)
  t120 = extract<23:16>(v2049)
  t121 = extract<15:8>(v2049)
  t122 = extract<63:56>(v2055)
  t123 = extract<55:48>(v2055)
  t124 = extract<47:40>(v2055)
  t125 = extract<39:32>(v2055)
  t126 = extract<31:24>(v2055)
  t127 = extract<23:16>(v2055)
  t128 = extract<15:8>(v2055)
  t129 = extract<63:56>(v2054)
  t130 = extract<55:48>(v2054)
  t131 = extract<47:40>(v2054)
  t132 = extract<39:32>(v2054)
  t133 = extract<31:24>(v2054)
  t134 = extract<23:16>(v2054)
  t135 = extract<15:8>(v2054)
  t136 = extract<63:56>(v2051)
  t137 = extract<55:48>(v2051)
  t138 = extract<47:40>(v2051)
  t139 = extract<39:32>(v2051)
  t140 = extract<31:24>(v2051)
  t141 = extract<23:16>(v2051)
  t142 = extract<15:8>(v2051)
  t143 = extract<63:56>(v2247)
  t144 = extract<55:48>(v2247)
  t145 = extract<47:40>(v2247)
  t146 = extract<39:32>(v2247)
  t147 = extract<31:24>(v2247)
  t148 = extract<23:16>(v2247)
  t149 = extract<15:8>(v2247)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2053)
  t158 = extract<55:48>(v2053)
  t159 = extract<47:40>(v2053)
  t160 = extract<39:32>(v2053)
  t161 = extract<31:24>(v2053)
  t162 = extract<23:16>(v2053)
  t163 = extract<15:8>(v2053)
  t164 = extract<63:56>(v2057)
  t165 = extract<55:48>(v2057)
  t166 = extract<47:40>(v2057)
  t167 = extract<39:32>(v2057)
  t168 = extract<31:24>(v2057)
  t169 = extract<23:16>(v2057)
  t170 = extract<15:8>(v2057)
  t171 = extract<63:56>(v3021)
  t172 = extract<55:48>(v3021)
  t173 = extract<47:40>(v3021)
  t174 = extract<39:32>(v3021)
  t175 = extract<31:24>(v3021)
  t176 = extract<23:16>(v3021)
  t177 = extract<15:8>(v3021)
  t178 = extract<63:56>(v3197)
  t179 = extract<55:48>(v3197)
  t180 = extract<47:40>(v3197)
  t181 = extract<39:32>(v3197)
  t182 = extract<31:24>(v3197)
  t183 = extract<23:16>(v3197)
  t184 = extract<15:8>(v3197)
  t185 = extract<63:56>(v3133)
  t186 = extract<55:48>(v3133)
  t187 = extract<47:40>(v3133)
  t188 = extract<39:32>(v3133)
  t189 = extract<31:24>(v3133)
  t190 = extract<23:16>(v3133)
  t191 = extract<15:8>(v3133)
  t192 = extract<63:56>(v3288)
  t193 = extract<55:48>(v3288)
  t194 = extract<47:40>(v3288)
  t195 = extract<39:32>(v3288)
  t196 = extract<31:24>(v3288)
  t197 = extract<23:16>(v3288)
  t198 = extract<15:8>(v3288)
  t199 = (0x1 | ((v3781 == 0) ? 0x1 : 0x0))
  t200 = zext<?>(v3794)
  t201 = (0x1 & v3795)
  t202 = extract<63:56>(v3806)
  t203 = extract<55:48>(v3806)
  t204 = extract<47:40>(v3806)
  t205 = extract<39:32>(v3806)
  t206 = extract<31:24>(v3798)
  t207 = extract<23:16>(v3798)
  t208 = extract<15:8>(v3798)
  t209 = extract<63:56>(v3842)
  t210 = extract<55:48>(v3842)
  t211 = extract<47:40>(v3842)
  t212 = extract<39:32>(v3842)
  t213 = extract<31:24>(v3842)
  t214 = extract<23:16>(v3842)
  t215 = extract<15:8>(v3842)
  t216 = extract<63:56>(v3870)
  t217 = extract<55:48>(v3870)
  t218 = extract<47:40>(v3870)
  t219 = extract<39:32>(v3870)
  t220 = extract<31:24>(v3870)
  t221 = extract<23:16>(v3870)
  t222 = extract<15:8>(v3870)
  t223 = extract<63:56>(v3883)
  t224 = extract<55:48>(v3883)
  t225 = extract<47:40>(v3883)
  t226 = extract<39:32>(v3883)
  t227 = extract<31:24>(v3883)
  t228 = extract<23:16>(v3883)
  t229 = extract<15:8>(v3883)
  t230 = extract<63:56>(v3896)
  t231 = extract<55:48>(v3896)
  t232 = extract<47:40>(v3896)
  t233 = extract<39:32>(v3896)
  t234 = extract<31:24>(v3896)
  t235 = extract<23:16>(v3896)
  t236 = extract<15:8>(v3896)
  t237 = extract<63:56>(v3909)
  t238 = extract<55:48>(v3909)
  t239 = extract<47:40>(v3909)
  t240 = extract<39:32>(v3909)
  t241 = extract<31:24>(v3909)
  t242 = extract<23:16>(v3909)
  t243 = extract<15:8>(v3909)
  t244 = extract<63:56>(v3937)
  t245 = extract<55:48>(v3937)
  t246 = extract<47:40>(v3937)
  t247 = extract<39:32>(v3937)
  t248 = extract<31:24>(v3937)
  t249 = extract<23:16>(v3937)
  t250 = extract<15:8>(v3937)
  t251 = extract<63:56>(v4169)
  t252 = extract<55:48>(v4169)
  t253 = extract<47:40>(v4169)
  t254 = extract<39:32>(v4169)
  t255 = extract<31:24>(v4169)
  t256 = extract<23:16>(v4169)
  t257 = extract<15:8>(v4169)
  t258 = extract<31:24>(v4465)
  t259 = extract<23:16>(v4465)
  t260 = extract<15:8>(v4465)
  t261 = extract<31:0>(v4465)
  t262 = (v6299 - 0x18)
  t263 = (extract<31:0>(v6368) + zext<?>(v6377))
  t264 = extract<63:56>(v6636)
  t265 = extract<55:48>(v6636)
  t266 = extract<47:40>(v6636)
  t267 = extract<39:32>(v6636)
  t268 = extract<31:24>(v6636)
  t269 = extract<23:16>(v6636)
  t270 = extract<15:8>(v6636)
  t271 = extract<63:56>(v6665)
  t272 = extract<55:48>(v6665)
  t273 = extract<47:40>(v6665)
  t274 = extract<39:32>(v6665)
  t275 = extract<31:24>(v6665)
  t276 = extract<23:16>(v6665)
  t277 = extract<15:8>(v6665)
  t278 = extract<63:56>(v6894)
  t279 = extract<55:48>(v6894)
  t280 = extract<47:40>(v6894)
  t281 = extract<39:32>(v6894)
  t282 = extract<31:24>(v6894)
  t283 = extract<23:16>(v6894)
  t284 = extract<15:8>(v6894)
  t285 = extract<63:56>(v7037)
  t286 = extract<55:48>(v7037)
  t287 = extract<47:40>(v7037)
  t288 = extract<39:32>(v7037)
  t289 = extract<31:24>(v7037)
  t290 = extract<23:16>(v7037)
  t291 = extract<15:8>(v7037)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180141ff0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810d8006: mov rbp, rsp
    rbp = v2770;

    // 0x1810d8010: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1810d807c: mov r8, rax
    r8 = v2904;

    // 0x1810d8098: mov r9, rax
    r9 = v2936;

    // 0x1810d809f: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1810d80d2: or r8, r9
    r8 = v2938;

    // 0x1810d80d5: mov rdx, r8
    rdx = v3001;

    // 0x1810d80dc: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1810d80ee: mov r10, rax
    r10 = v3021;

    // 0x1810d80f1: xor r10, r9
    r10 = t1;

    // 0x1810d80f4: imul r10, r9
    r10 = t2;

    // 0x1810d80f8: mov rcx, r10
    rcx = v3034;

    // 0x1810d80fb: shr rcx, 0x3c
    rcx = t3;

    // 0x1810d80ff: mov r8, r10
    r8 = v3034;

    // 0x1810d8102: shr r8, 0x20
    r8 = t4;

    // 0x1810d8106: shr r8, cl
    r8 = t5;

    // 0x1810d810d: add rsi, rdi
    rsi = v2973;

    // 0x1810d8110: xor r8, r10
    r8 = t6;

    // 0x1810d8113: imul r8, r9
    r8 = t7;

    // 0x1810d8121: mov r9, rax
    r9 = v3021;

    // 0x1810d8124: xor r9, rdi
    r9 = t8;

    // 0x1810d8127: imul r9, rdi
    r9 = t9;

    // 0x1810d812b: mov rcx, r9
    rcx = v3097;

    // 0x1810d812e: shr rcx, 0x3c
    rcx = t10;

    // 0x1810d8132: mov rdx, r9
    rdx = v3097;

    // 0x1810d8135: shr rdx, 0x20
    rdx = t11;

    // 0x1810d8139: shr rdx, cl
    rdx = t12;

    // 0x1810d813c: xor rdx, r9
    rdx = t13;

    // 0x1810d813f: imul rdx, rdi
    rdx = t14;

    // 0x1810d8143: xor r8, rdx
    r8 = t15;

    // 0x1810d8150: mov r10, rax
    r10 = v3021;

    // 0x1810d8157: xor r10, r9
    r10 = t16;

    // 0x1810d815a: imul r10, r9
    r10 = t17;

    // 0x1810d815e: mov rcx, r10
    rcx = v3166;

    // 0x1810d8161: shr rcx, 0x3c
    rcx = t18;

    // 0x1810d8165: mov rdi, r10
    rdi = v3166;

    // 0x1810d8168: shr rdi, 0x20
    rdi = t19;

    // 0x1810d816c: shr rdi, cl
    rdi = t20;

    // 0x1810d8179: xor rcx, r8
    rcx = t21;

    // 0x1810d8180: xor rdi, r10
    rdi = t22;

    // 0x1810d8183: imul rdi, r9
    rdi = t23;

    // 0x1810d8187: xor rdi, rdx
    rdi = t24;

    // 0x1810d818a: mov r11, rdx
    r11 = v3133;

    // 0x1810d819e: mov r9, rax
    r9 = v3021;

    // 0x1810d81a1: xor r9, r8
    r9 = t25;

    // 0x1810d81a4: imul r9, r8
    r9 = t26;

    // 0x1810d81a8: mov rcx, r9
    rcx = v3257;

    // 0x1810d81ab: shr rcx, 0x3c
    rcx = t27;

    // 0x1810d81af: mov r10, r9
    r10 = v3257;

    // 0x1810d81b2: shr r10, 0x20
    r10 = t28;

    // 0x1810d81b6: shr r10, cl
    r10 = t29;

    // 0x1810d81c3: xor rax, rdi
    rax = t30;

    // 0x1810d81cd: xor r10, r9
    r10 = t31;

    // 0x1810d81d0: imul r10, r8
    r10 = t32;

    // 0x1810d81de: xor r10, r11
    r10 = t33;

    // 0x1810d81ed: xor rdi, r10
    rdi = t34;

    // 0x1810d81f0: sete al
    rax = t35;

    // 0x1810d81f7: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1810d8209: mov r10, r13
    r10 = v3373;

    // 0x1810d820c: xor r10, r9
    r10 = v3375;

    // 0x1810d8213: mov rcx, r10
    rcx = v3386;

    // 0x1810d821a: mov r8, r10
    r8 = v3386;

    // 0x1810d822e: mov rax, r13
    rax = v3373;

    // 0x1810d8231: xor rax, r11
    rax = v3415;

    // 0x1810d8238: mov rcx, rax
    rcx = v3426;

    // 0x1810d823f: mov r14, rax
    r14 = v3426;

    // 0x1810d8246: shr r14, cl
    r14 = v3441;

    // 0x1810d8271: mov r10, r13
    r10 = v3373;

    // 0x1810d8274: xor r10, rax
    r10 = v3493;

    // 0x1810d827b: mov rcx, r10
    rcx = v3504;

    // 0x1810d8282: mov r11, r10
    r11 = v3504;

    // 0x1810d82ad: mov r11, r13
    r11 = v3373;

    // 0x1810d82b0: xor r11, rax
    r11 = v3560;

    // 0x1810d82b7: mov rcx, r11
    rcx = v3571;

    // 0x1810d82be: mov r14, r11
    r14 = v3571;

    // 0x1810d82e5: mov r15, qword ptr [rbp - 0x88]
    r15 = v2855;

    // 0x1810d832b: mov rax, r8
    rax = v3674;

    // 0x1810d832e: or rax, rcx
    rax = v3725;

    // 0x1810d8331: mov rcx, rbx
    rcx = v2885;

    // 0x1810d8334: or rcx, rdx
    rcx = v3747;

    // 0x1810d8337: mov r8, rcx
    r8 = v3749;

    // 0x1810d8341: or rdi, qword ptr [rbp - 0x30]
    rdi = t36;

    // 0x1810d8345: or rdi, qword ptr [rbp - 0x90]
    rdi = t37;

    // 0x1810d834c: setne cl
    rcx = t38;

    // 0x1810d8351: or dl, cl
    rdx = t39;

    // 0x1810d8353: movzx ecx, dl
    rcx = t40;

    // 0x1810d8356: and r8d, ecx
    r8 = t41;

    // 0x1810d8359: or r8, rax
    r8 = v3799;

    // 0x1810d836d: imul rax, r8
    rax = t42;

    // 0x1810d837b: add rcx, rax
    rcx = t43;

    // 0x1810d8387: imul rcx, qword ptr [r12 + 0xa0]
    rcx = t44;

    // 0x1810d8397: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810d83a2: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1810d83ae: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1810d83ba: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1810d83c9: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x1810d83d8: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1810d83ef: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x1810d844d: mov rax, rcx
    rax = v4017;

    // 0x1810d8450: sub rax, rdx
    rax = v4019;

    // 0x1810d846d: mov r9, rsi
    r9 = v4033;

    // 0x1810d8481: mov rdx, r9
    rdx = v4074;

    // 0x1810d8488: or rdx, r8
    rdx = v4041;

    // 0x1810d84b7: add rdx, rax
    rdx = v4147;

    // 0x1810d84ba: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4155;

    // 0x1810d84c9: imul rax, r11
    rax = t45;

    // 0x1810d84d4: sub rax, rcx
    rax = t46;

    // 0x1810d84d7: sub rax, rdx
    rax = t47;

    // 0x1810d84da: mov r10, qword ptr [rbp - 0x78]
    r10 = v2936;

    // 0x1810d84e2: add rax, rdx
    rax = v4163;

    // 0x1810d850c: mov r11, qword ptr [rbp - 0x68]
    r11 = v2792;

    // 0x1810d8516: mov rdx, rcx
    rdx = v4017;

    // 0x1810d8529: or rbx, r15
    rbx = v2885;

    // 0x1810d852c: imul rbx, rsi
    rbx = v4280;

    // 0x1810d8548: mov rax, rdi
    rax = v3922;

    // 0x1810d857f: add r8, rdx
    r8 = v4387;

    // 0x1810d85ab: add r8, rdx
    r8 = v4387;

    // 0x1810d85b2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3021;

    // 0x1810d85c7: mov r8, rax
    r8 = v4330;

    // 0x1810d85e7: mov r8, r11
    r8 = v4251;

    // 0x1810d860d: add r9, rdx
    r9 = v4387;

    // 0x1810d8610: sub r9, rsi
    r9 = v4553;

    // 0x1810d8613: add rsi, rcx
    rsi = v4017;

    // 0x1810d8627: mov rax, r8
    rax = v4513;

    // 0x1810d864c: mov r10, r8
    r10 = v4601;

    // 0x1810d864f: mov r8, qword ptr [rbp - 0x18]
    r8 = v3950;

    // 0x1810d8653: sub r10, r8
    r10 = v4639;

    // 0x1810d8656: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3963;

    // 0x1810d865a: sbb r14, rcx
    r14 = v4620;

    // 0x1810d8665: add r10, r8
    r10 = v4641;

    // 0x1810d868c: mov r14, rax
    r14 = v4590;

    // 0x1810d86a3: add rax, rdx
    rax = v4387;

    // 0x1810d86a6: mov r8, rax
    r8 = v4743;

    // 0x1810d86b3: mov rax, r13
    rax = v3373;

    // 0x1810d86b6: xor rax, rsi
    rax = v4753;

    // 0x1810d86bd: mov rcx, rax
    rcx = v4764;

    // 0x1810d86c4: mov rdx, rax
    rdx = v4764;

    // 0x1810d86db: mov r9, r13
    r9 = v3373;

    // 0x1810d86de: xor r9, rdi
    r9 = v4800;

    // 0x1810d86e5: mov rcx, r9
    rcx = v4811;

    // 0x1810d86ec: mov rax, r9
    rax = v4811;

    // 0x1810d870e: mov r9, r13
    r9 = v3373;

    // 0x1810d8711: xor r9, rdi
    r9 = v4862;

    // 0x1810d8718: mov rcx, r9
    rcx = v4873;

    // 0x1810d871f: mov r10, r9
    r10 = v4873;

    // 0x1810d8757: mov r9, r13
    r9 = v3373;

    // 0x1810d8761: xor r9, rdi
    r9 = v4939;

    // 0x1810d8768: mov rcx, r9
    rcx = v4961;

    // 0x1810d876f: mov r10, r9
    r10 = v4961;

    // 0x1810d87d3: xor r13, rdx
    r13 = v5089;

    // 0x1810d87da: mov rcx, r13
    rcx = v5098;

    // 0x1810d87e1: mov r10, r13
    r10 = v5098;

    // 0x1810d880c: mov r8, rax
    r8 = v5159;

    // 0x1810d881d: mov r11, qword ptr [rbp - 0x80]
    r11 = v4004;

    // 0x1810d8821: mov rdi, r11
    rdi = v5181;

    // 0x1810d8824: xor rdi, rdx
    rdi = v5179;

    // 0x1810d882b: mov rcx, rdi
    rcx = v5192;

    // 0x1810d8832: mov rax, rdi
    rax = v5192;

    // 0x1810d8846: mov r10, r11
    r10 = v5181;

    // 0x1810d8849: xor r10, r9
    r10 = v5221;

    // 0x1810d8850: mov rcx, r10
    rcx = v5232;

    // 0x1810d8857: mov rbx, r10
    rbx = v5232;

    // 0x1810d8889: mov r9, r11
    r9 = v5181;

    // 0x1810d888c: xor r9, rdx
    r9 = v5299;

    // 0x1810d8893: mov rcx, r9
    rcx = v5310;

    // 0x1810d889a: mov r10, r9
    r10 = v5310;

    // 0x1810d88a1: shr r10, cl
    r10 = v5325;

    // 0x1810d88c2: mov r8, qword ptr [rbp - 0x10]
    r8 = v2825;

    // 0x1810d88d7: sub rdx, rsi
    rdx = v5392;

    // 0x1810d88da: imul rdx, r9
    rdx = v5394;

    // 0x1810d88ee: mov r9, r11
    r9 = v5181;

    // 0x1810d88f1: xor r9, rdi
    r9 = v5415;

    // 0x1810d88f8: mov rcx, r9
    rcx = v5426;

    // 0x1810d88ff: mov r10, r9
    r10 = v5426;

    // 0x1810d8929: mov r10, rdi
    r10 = v5497;

    // 0x1810d8936: mov r9, r11
    r9 = v5181;

    // 0x1810d8939: xor r9, rdi
    r9 = v5501;

    // 0x1810d8940: mov rcx, r9
    rcx = v5512;

    // 0x1810d8947: mov rbx, r9
    rbx = v5512;

    // 0x1810d896d: add rdx, rsi
    rdx = v5402;

    // 0x1810d8970: mov rcx, rbx
    rcx = v5572;

    // 0x1810d8987: add rax, rdx
    rax = v5590;

    // 0x1810d898d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2936;

    // 0x1810d89ab: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3288;

    // 0x1810d89b2: or rcx, qword ptr [rbp - 0x30]
    rcx = t48;

    // 0x1810d89b6: sete cl
    rcx = t49;

    // 0x1810d89b9: and cl, dl
    rcx = t50;

    // 0x1810d89be: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3360;

    // 0x1810d89d2: mov r9, qword ptr [rbp - 0x50]
    r9 = v3021;

    // 0x1810d89d6: xor r9, rdi
    r9 = t51;

    // 0x1810d89d9: imul r9, rdi
    r9 = t52;

    // 0x1810d89dd: mov rcx, r9
    rcx = v5719;

    // 0x1810d89e0: shr rcx, 0x3c
    rcx = t53;

    // 0x1810d89e4: mov r15, r9
    r15 = v5719;

    // 0x1810d89e7: shr r15, 0x20
    r15 = t54;

    // 0x1810d89eb: shr r15, cl
    r15 = t55;

    // 0x1810d89ee: xor r15, r9
    r15 = t56;

    // 0x1810d89f1: imul r15, rdi
    r15 = t57;

    // 0x1810d89f5: xor r15, qword ptr [rbp - 0x108]
    r15 = t58;

    // 0x1810d89fc: mov rcx, r15
    rcx = v5759;

    // 0x1810d89ff: sub rcx, rax
    rcx = t59;

    // 0x1810d8a02: sub rcx, rsi
    rcx = v5768;

    // 0x1810d8a0f: add rdi, rcx
    rdi = t60;

    // 0x1810d8a16: lea rcx, [rax + rsi]
    rcx = v5622;

    // 0x1810d8a1a: add rcx, rdi
    rcx = v5798;

    // 0x1810d8a2f: add rcx, r9
    rcx = v5800;

    // 0x1810d8a46: add rax, rsi
    rax = v5840;

    // 0x1810d8a49: add rax, rdi
    rax = v5848;

    // 0x1810d8a4c: add rax, r9
    rax = v5856;

    // 0x1810d8a61: add rcx, r13
    rcx = v5874;

    // 0x1810d8a72: mov r9, r11
    r9 = v5181;

    // 0x1810d8abf: or rcx, rax
    rcx = v6023;

    // 0x1810d8add: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5054;

    // 0x1810d8ae8: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5017;

    // 0x1810d8b1f: or rcx, rax
    rcx = v6164;

    // 0x1810d8b22: mov rax, qword ptr [rbp - 0x100]
    rax = v3707;

    // 0x1810d8b29: or rax, qword ptr [rbp - 0x178]
    rax = v2904;

    // 0x1810d8b30: mov r13, rax
    r13 = v6180;

    // 0x1810d8b33: mov r14, r12
    r14 = v2673;

    // 0x1810d8b36: mov r12, qword ptr [rbp - 0x70]
    r12 = v5651;

    // 0x1810d8b3a: or r13, r12
    r13 = v6191;

    // 0x1810d8b3d: mov r10, qword ptr [rbp - 0x40]
    r10 = v3725;

    // 0x1810d8b41: or r13, r10
    r13 = v6200;

    // 0x1810d8b44: mov r8, qword ptr [rbp - 0x38]
    r8 = v5690;

    // 0x1810d8b48: or r13, r8
    r13 = v6209;

    // 0x1810d8b4b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5543;

    // 0x1810d8b4f: or r13, rbx
    r13 = v6218;

    // 0x1810d8b52: mov rsi, r13
    rsi = v6220;

    // 0x1810d8b55: or rsi, qword ptr [rbp - 0x48]
    rsi = v3674;

    // 0x1810d8b5d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3870;

    // 0x1810d8b64: sub rdx, rcx
    rdx = v6247;

    // 0x1810d8b6b: add rdx, rcx
    rdx = v6171;

    // 0x1810d8b6e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5886;

    // 0x1810d8b79: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4169;

    // 0x1810d8b80: lea rcx, [rdi + 0x18]
    rcx = t61;

    // 0x1810d8b8e: and rdx, rcx
    rdx = t62;

    // 0x1810d8b91: mov r11, qword ptr [rbp - 0x68]
    r11 = v2792;

    // 0x1810d8b9e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4004;

    // 0x1810d8ba5: mov r9, qword ptr [rbp - 0x118]
    r9 = v3883;

    // 0x1810d8bac: sub r9, rsi
    r9 = v6334;

    // 0x1810d8baf: mov rcx, rsi
    rcx = v6327;

    // 0x1810d8bb2: or rax, rbx
    rax = v6218;

    // 0x1810d8bb9: mov rbx, r8
    rbx = v6209;

    // 0x1810d8bbc: or rbx, r12
    rbx = v6191;

    // 0x1810d8bbf: mov r8, rdi
    r8 = v6293;

    // 0x1810d8bc2: shr r8, 0x23
    r8 = t63;

    // 0x1810d8bca: adc r8d, 0
    r8 = t64;

    // 0x1810d8bce: shl r8, 0x23
    r8 = t65;

    // 0x1810d8bd2: or r8, rdx
    r8 = t66;

    // 0x1810d8bd9: mov rsi, r8
    rsi = v6399;

    // 0x1810d8bdc: sub rsi, rdx
    rsi = v6408;

    // 0x1810d8be3: sub r9, rax
    r9 = v6336;

    // 0x1810d8be6: sub r9, rsi
    r9 = v6422;

    // 0x1810d8be9: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4524;

    // 0x1810d8bf7: sub rdi, rcx
    rdi = v6440;

    // 0x1810d8bfa: sub rdi, rsi
    rdi = v6448;

    // 0x1810d8bfd: sub rdi, rax
    rdi = v6456;

    // 0x1810d8c00: add rsi, rdx
    rsi = v6406;

    // 0x1810d8c03: mov rax, r9
    rax = v6430;

    // 0x1810d8c0a: sub rdi, rax
    rdi = v6464;

    // 0x1810d8c0d: add rsi, rax
    rsi = v6482;

    // 0x1810d8c10: mov r12, qword ptr [rbp - 0x48]
    r12 = v3674;

    // 0x1810d8c18: add rsi, rdi
    rsi = v6504;

    // 0x1810d8c2c: mov rax, qword ptr [rbp - 0x138]
    rax = v3896;

    // 0x1810d8c33: sub rax, rdx
    rax = t67;

    // 0x1810d8c40: add rsi, rax
    rsi = t68;

    // 0x1810d8c57: sub rdi, rsi
    rdi = v6569;

    // 0x1810d8c67: add rsi, rdx
    rsi = v6529;

    // 0x1810d8c7b: add rdx, r9
    rdx = v6605;

    // 0x1810d8c85: mov rax, qword ptr [rbp - 0x140]
    rax = v3842;

    // 0x1810d8c93: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3909;

    // 0x1810d8c9a: mov rax, qword ptr [rbp - 0x110]
    rax = v4236;

    // 0x1810d8ca1: sub rdx, rax
    rdx = v6649;

    // 0x1810d8ca4: imul rdx, qword ptr [rbp - 0x150]
    rdx = t69;

    // 0x1810d8cac: add rdx, rax
    rdx = v6661;

    // 0x1810d8cb6: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3924;

    // 0x1810d8cd1: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3692;

    // 0x1810d8ce3: or rsi, r12
    rsi = v6715;

    // 0x1810d8ce6: imul rsi, rdx
    rsi = v6696;

    // 0x1810d8d03: mov r13, qword ptr [rbp - 0x130]
    r13 = v3937;

    // 0x1810d8d0a: imul r10, r13
    r10 = t70;

    // 0x1810d8d0e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5159;

    // 0x1810d8d12: or rdi, qword ptr [rbp - 0x28]
    rdi = v5374;

    // 0x1810d8d16: mov r11, qword ptr [rbp - 0x60]
    r11 = v5543;

    // 0x1810d8d1a: or rdi, r11
    rdi = v6764;

    // 0x1810d8d1d: imul rdi, r13
    rdi = v6756;

    // 0x1810d8d2b: mov rsi, rdi
    rsi = v6780;

    // 0x1810d8d2e: imul rsi, rdx
    rsi = t71;

    // 0x1810d8d32: add rsi, r10
    rsi = t72;

    // 0x1810d8d35: imul rdi, r9
    rdi = t73;

    // 0x1810d8d43: imul r9, r13
    r9 = t74;

    // 0x1810d8d47: add r9, rdi
    r9 = t75;

    // 0x1810d8d4e: add rsi, r9
    rsi = v6792;

    // 0x1810d8d51: sub rdi, r9
    rdi = v6800;

    // 0x1810d8d5e: mov r9, r13
    r9 = v6756;

    // 0x1810d8d61: imul rcx, r13
    rcx = t76;

    // 0x1810d8d65: imul r9, rdx
    r9 = t77;

    // 0x1810d8d69: add rcx, rdi
    rcx = t78;

    // 0x1810d8d6c: add r9, rdi
    r9 = t79;

    // 0x1810d8d6f: mov rdx, r9
    rdx = v6858;

    // 0x1810d8d72: mov r9, qword ptr [rbp - 0x40]
    r9 = v3725;

    // 0x1810d8d7a: add rsi, rcx
    rsi = v6822;

    // 0x1810d8d7d: sub rdx, rcx
    rdx = v6866;

    // 0x1810d8d84: add rdx, rsi
    rdx = v6874;

    // 0x1810d8d8e: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3373;

    // 0x1810d8d95: mov rcx, rbx
    rcx = v6913;

    // 0x1810d8d98: sub rcx, rax
    rcx = v6915;

    // 0x1810d8da0: add rcx, rax
    rcx = v6651;

    // 0x1810d8db4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3021;

    // 0x1810d8db8: imul rax, rcx
    rax = t80;

    // 0x1810d8dbc: sub rcx, r8
    rcx = t81;

    // 0x1810d8dbf: sub rax, r8
    rax = t82;

    // 0x1810d8dc2: mov rdx, r8
    rdx = v6399;

    // 0x1810d8dc5: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3749;

    // 0x1810d8dcc: mov r8, qword ptr [rbp - 0x38]
    r8 = v5690;

    // 0x1810d8dd0: or rsi, r8
    rsi = v6974;

    // 0x1810d8dd3: imul rsi, rcx
    rsi = v6956;

    // 0x1810d8dd7: add rdx, rsi
    rdx = t83;

    // 0x1810d8dda: sub rax, rsi
    rax = t84;

    // 0x1810d8ddd: sub rcx, rsi
    rcx = t85;

    // 0x1810d8de4: add rdx, rax
    rdx = v6989;

    // 0x1810d8de7: sub rcx, rax
    rcx = v7005;

    // 0x1810d8dee: add rcx, rdx
    rcx = v7017;

    // 0x1810d8df1: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3989;

    // 0x1810d8df8: mov r10, qword ptr [rbp - 0x128]
    r10 = v4601;

    // 0x1810d8dff: sub r10, rsi
    r10 = v7047;

    // 0x1810d8e02: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3976;

    // 0x1810d8e09: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4620;

    // 0x1810d8e10: sbb rdi, rdx
    rdi = v7059;

    // 0x1810d8e1a: mov rax, qword ptr [rbp - 0x88]
    rax = v2855;

    // 0x1810d8e2a: mov rcx, r10
    rcx = v7049;

    // 0x1810d8e31: add rcx, rsi
    rcx = v7045;

    // 0x1810d8e4f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3857;

    // 0x1810d8e5d: sub r15, rax
    r15 = v5759;

    // 0x1810d8e6a: add rcx, r15
    rcx = t86;

    // 0x1810d8e71: mov r10, r8
    r10 = v6976;

    // 0x1810d8e74: add rcx, rax
    rcx = v7156;

    // 0x1810d8e81: sub rax, rcx
    rax = v7192;

    // 0x1810d8e84: add rcx, rsi
    rcx = v7146;

    // 0x1810d8e98: add rdx, rax
    rdx = v7212;

    // 0x1810d8ee9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5159;

    // 0x1810d8f09: add rcx, rdx
    rcx = v7312;

    // 0x1810d8f0c: imul rcx, qword ptr [rbp - 0x28]
    rcx = v7314;

    // 0x1810d8f25: sub rdx, rsi
    rdx = v7326;

    // 0x1810d8f3a: or r10, r9
    r10 = v6868;

    // 0x1810d8f3d: sub rdx, rdi
    rdx = v7348;

    // 0x1810d8f51: sub rdx, r8
    rdx = v7377;

    // 0x1810d8f65: add rax, qword ptr [rbp - 0x180]
    rax = v2951;

    // 0x1810d8f6f: add rax, rsi
    rax = v7429;

    // 0x1810d8f72: add rax, rdi
    rax = v7437;

    // 0x1810d8f75: add rax, r8
    rax = v7445;

    // 0x1810d8f78: add rax, r9
    rax = v7453;

    // 0x1810d8f8c: mov r12, r14
    r12 = v6189;

    // 0x1810d8f96: pop rbp
    rbp = v2057;

    // 0x1803c5360: mov rsp, r12
    rsp = v7487;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6261;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6508;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6617;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6636;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6665;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6733;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6894;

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
    rax = v6929;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7037;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c5370: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t87;
    *(uint8_t*)0x7fff001fee4e = t88;
    *(uint8_t*)0x7fff001fee4d = t89;
    *(uint8_t*)0x7fff001fee4c = t90;
    *(uint8_t*)0x7fff001fee4b = t91;
    *(uint8_t*)0x7fff001fee4a = t92;
    *(uint8_t*)0x7fff001fee49 = t93;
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
    *(uint8_t*)0x7fff001fee7f = t94;
    *(uint8_t*)0x7fff001fee7e = t95;
    *(uint8_t*)0x7fff001fee7d = t96;
    *(uint8_t*)0x7fff001fee7c = t97;
    *(uint8_t*)0x7fff001fee7b = t98;
    *(uint8_t*)0x7fff001fee7a = t99;
    *(uint8_t*)0x7fff001fee79 = t100;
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
    *(uint8_t*)0x7fff001fee27 = t101;
    *(uint8_t*)0x7fff001fee26 = t102;
    *(uint8_t*)0x7fff001fee25 = t103;
    *(uint8_t*)0x7fff001fee24 = t104;
    *(uint8_t*)0x7fff001fee23 = t105;
    *(uint8_t*)0x7fff001fee22 = t106;
    *(uint8_t*)0x7fff001fee21 = t107;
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
    *(uint8_t*)0x7fff001feebf = t108;
    *(uint8_t*)0x7fff001feebe = t109;
    *(uint8_t*)0x7fff001feebd = t110;
    *(uint8_t*)0x7fff001feebc = t111;
    *(uint8_t*)0x7fff001feebb = t112;
    *(uint8_t*)0x7fff001feeba = t113;
    *(uint8_t*)0x7fff001feeb9 = t114;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t115;
    *(uint8_t*)0x7fff001feec6 = t116;
    *(uint8_t*)0x7fff001feec5 = t117;
    *(uint8_t*)0x7fff001feec4 = t118;
    *(uint8_t*)0x7fff001feec3 = t119;
    *(uint8_t*)0x7fff001feec2 = t120;
    *(uint8_t*)0x7fff001feec1 = t121;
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
    *(uint8_t*)0x7fff001feee7 = t122;
    *(uint8_t*)0x7fff001feee6 = t123;
    *(uint8_t*)0x7fff001feee5 = t124;
    *(uint8_t*)0x7fff001feee4 = t125;
    *(uint8_t*)0x7fff001feee3 = t126;
    *(uint8_t*)0x7fff001feee2 = t127;
    *(uint8_t*)0x7fff001feee1 = t128;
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
    *(uint8_t*)0x7fff001feeff = t129;
    *(uint8_t*)0x7fff001feefe = t130;
    *(uint8_t*)0x7fff001feefd = t131;
    *(uint8_t*)0x7fff001feefc = t132;
    *(uint8_t*)0x7fff001feefb = t133;
    *(uint8_t*)0x7fff001feefa = t134;
    *(uint8_t*)0x7fff001feef9 = t135;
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
    *(uint8_t*)0x7fff001fef0f = t136;
    *(uint8_t*)0x7fff001fef0e = t137;
    *(uint8_t*)0x7fff001fef0d = t138;
    *(uint8_t*)0x7fff001fef0c = t139;
    *(uint8_t*)0x7fff001fef0b = t140;
    *(uint8_t*)0x7fff001fef0a = t141;
    *(uint8_t*)0x7fff001fef09 = t142;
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
    *(uint8_t*)0x7fff001fef37 = t143;
    *(uint8_t*)0x7fff001fef36 = t144;
    *(uint8_t*)0x7fff001fef35 = t145;
    *(uint8_t*)0x7fff001fef34 = t146;
    *(uint8_t*)0x7fff001fef33 = t147;
    *(uint8_t*)0x7fff001fef32 = t148;
    *(uint8_t*)0x7fff001fef31 = t149;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t150;
    *(uint8_t*)0x7fff001fef66 = t151;
    *(uint8_t*)0x7fff001fef65 = t152;
    *(uint8_t*)0x7fff001fef64 = t153;
    *(uint8_t*)0x7fff001fef63 = t154;
    *(uint8_t*)0x7fff001fef62 = t155;
    *(uint8_t*)0x7fff001fef61 = t156;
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
    *(uint8_t*)0x7fff001fef7f = t157;
    *(uint8_t*)0x7fff001fef7e = t158;
    *(uint8_t*)0x7fff001fef7d = t159;
    *(uint8_t*)0x7fff001fef7c = t160;
    *(uint8_t*)0x7fff001fef7b = t161;
    *(uint8_t*)0x7fff001fef7a = t162;
    *(uint8_t*)0x7fff001fef79 = t163;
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
    *(uint8_t*)0x7fff001fefbf = t164;
    *(uint8_t*)0x7fff001fefbe = t165;
    *(uint8_t*)0x7fff001fefbd = t166;
    *(uint8_t*)0x7fff001fefbc = t167;
    *(uint8_t*)0x7fff001fefbb = t168;
    *(uint8_t*)0x7fff001fefba = t169;
    *(uint8_t*)0x7fff001fefb9 = t170;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803de5c1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180142001: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180142012: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810d8005: push rbp
    *(uint8_t*)0x7fff001fee37 = t164;
    *(uint8_t*)0x7fff001fee36 = t165;
    *(uint8_t*)0x7fff001fee35 = t166;
    *(uint8_t*)0x7fff001fee34 = t167;
    *(uint8_t*)0x7fff001fee33 = t168;
    *(uint8_t*)0x7fff001fee32 = t169;
    *(uint8_t*)0x7fff001fee31 = t170;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810d8022: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8424a4247b1b2931;

    // 0x1810d8025: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1810d8035: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe2cb7bea3096b34;

    // 0x1810d803b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2825;

    // 0x1810d804b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8424a4247b1b2932;

    // 0x1810d8051: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2855;

    // 0x1810d8064: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc1cca7d700a2d9f1;

    // 0x1810d8076: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe2cb7bea3096b33;

    // 0x1810d807f: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2904;

    // 0x1810d8092: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc1cca7d700a2d9f2;

    // 0x1810d809b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2936;

    // 0x1810d80a4: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v2951;

    // 0x1810d80d8: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3001;

    // 0x1810d8153: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t171;
    *(uint8_t*)0x7fff001fede6 = t172;
    *(uint8_t*)0x7fff001fede5 = t173;
    *(uint8_t*)0x7fff001fede4 = t174;
    *(uint8_t*)0x7fff001fede3 = t175;
    *(uint8_t*)0x7fff001fede2 = t176;
    *(uint8_t*)0x7fff001fede1 = t177;
    *(uint64_t*)0x7fff001fede0 = v3021;

    // 0x1810d817c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t178;
    *(uint8_t*)0x7fff001fee06 = t179;
    *(uint8_t*)0x7fff001fee05 = t180;
    *(uint8_t*)0x7fff001fee04 = t181;
    *(uint8_t*)0x7fff001fee03 = t182;
    *(uint8_t*)0x7fff001fee02 = t183;
    *(uint8_t*)0x7fff001fee01 = t184;
    *(uint64_t*)0x7fff001fee00 = v3197;

    // 0x1810d818d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t185;
    *(uint8_t*)0x7fff001fed2e = t186;
    *(uint8_t*)0x7fff001fed2d = t187;
    *(uint8_t*)0x7fff001fed2c = t188;
    *(uint8_t*)0x7fff001fed2b = t189;
    *(uint8_t*)0x7fff001fed2a = t190;
    *(uint8_t*)0x7fff001fed29 = t191;
    *(uint64_t*)0x7fff001fed28 = v3133;

    // 0x1810d81c6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t192;
    *(uint8_t*)0x7fff001feda6 = t193;
    *(uint8_t*)0x7fff001feda5 = t194;
    *(uint8_t*)0x7fff001feda4 = t195;
    *(uint8_t*)0x7fff001feda3 = t196;
    *(uint8_t*)0x7fff001feda2 = t197;
    *(uint8_t*)0x7fff001feda1 = t198;
    *(uint64_t*)0x7fff001feda0 = v3288;

    // 0x1810d81d7: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x70;
    *(uint8_t*)0x7fff001fedce = 0x62;
    *(uint8_t*)0x7fff001fedcd = 0xc2;
    *(uint8_t*)0x7fff001fedcc = 0xf;
    *(uint8_t*)0x7fff001fedcb = 0xba;
    *(uint8_t*)0x7fff001fedca = 0x80;
    *(uint8_t*)0x7fff001fedc9 = 0x7;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1810d81f3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3360;

    // 0x1810d8300: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x1810d830a: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3674;

    // 0x1810d8311: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3692;

    // 0x1810d831d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3707;

    // 0x1810d8327: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3725;

    // 0x1810d833a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3749;

    // 0x1810d8353: movzx ecx, dl
    *(bytes<0>*)<sym> = t199;
    *(bytes<0>*)<sym> = t200;

    // 0x1810d8356: and r8d, ecx
    *(bytes<0>*)<sym> = t201;

    // 0x1810d835c: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t202;
    *(uint8_t*)0x7fff001fece6 = t203;
    *(uint8_t*)0x7fff001fece5 = t204;
    *(uint8_t*)0x7fff001fece4 = t205;
    *(uint8_t*)0x7fff001fece3 = t206;
    *(uint8_t*)0x7fff001fece2 = t207;
    *(uint8_t*)0x7fff001fece1 = t208;
    *(uint64_t*)0x7fff001fece0 = v3806;

    // 0x1810d8390: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t209;
    *(uint8_t*)0x7fff001fecf6 = t210;
    *(uint8_t*)0x7fff001fecf5 = t211;
    *(uint8_t*)0x7fff001fecf4 = t212;
    *(uint8_t*)0x7fff001fecf3 = t213;
    *(uint8_t*)0x7fff001fecf2 = t214;
    *(uint8_t*)0x7fff001fecf1 = t215;
    *(uint64_t*)0x7fff001fecf0 = v3842;

    // 0x1810d839b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xa;
    *(uint8_t*)0x7fff001fed9e = 0x21;
    *(uint8_t*)0x7fff001fed9d = 0x34;
    *(uint8_t*)0x7fff001fed9c = 0xaf;
    *(uint8_t*)0x7fff001fed9b = 0xf6;
    *(uint8_t*)0x7fff001fed9a = 0xb5;
    *(uint8_t*)0x7fff001fed99 = 0xcf;
    *(uint64_t*)0x7fff001fed98 = v3857;

    // 0x1810d83a7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t216;
    *(uint8_t*)0x7fff001fed3e = t217;
    *(uint8_t*)0x7fff001fed3d = t218;
    *(uint8_t*)0x7fff001fed3c = t219;
    *(uint8_t*)0x7fff001fed3b = t220;
    *(uint8_t*)0x7fff001fed3a = t221;
    *(uint8_t*)0x7fff001fed39 = t222;
    *(uint64_t*)0x7fff001fed38 = v3870;

    // 0x1810d83b3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t223;
    *(uint8_t*)0x7fff001fed1e = t224;
    *(uint8_t*)0x7fff001fed1d = t225;
    *(uint8_t*)0x7fff001fed1c = t226;
    *(uint8_t*)0x7fff001fed1b = t227;
    *(uint8_t*)0x7fff001fed1a = t228;
    *(uint8_t*)0x7fff001fed19 = t229;
    *(uint64_t*)0x7fff001fed18 = v3883;

    // 0x1810d83c2: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t230;
    *(uint8_t*)0x7fff001fecfe = t231;
    *(uint8_t*)0x7fff001fecfd = t232;
    *(uint8_t*)0x7fff001fecfc = t233;
    *(uint8_t*)0x7fff001fecfb = t234;
    *(uint8_t*)0x7fff001fecfa = t235;
    *(uint8_t*)0x7fff001fecf9 = t236;
    *(uint64_t*)0x7fff001fecf8 = v3896;

    // 0x1810d83d1: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t237;
    *(uint8_t*)0x7fff001fed46 = t238;
    *(uint8_t*)0x7fff001fed45 = t239;
    *(uint8_t*)0x7fff001fed44 = t240;
    *(uint8_t*)0x7fff001fed43 = t241;
    *(uint8_t*)0x7fff001fed42 = t242;
    *(uint8_t*)0x7fff001fed41 = t243;
    *(uint64_t*)0x7fff001fed40 = v3909;

    // 0x1810d83e8: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3924;

    // 0x1810d83f7: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t244;
    *(uint8_t*)0x7fff001fed06 = t245;
    *(uint8_t*)0x7fff001fed05 = t246;
    *(uint8_t*)0x7fff001fed04 = t247;
    *(uint8_t*)0x7fff001fed03 = t248;
    *(uint8_t*)0x7fff001fed02 = t249;
    *(uint8_t*)0x7fff001fed01 = t250;
    *(uint64_t*)0x7fff001fed00 = v3937;

    // 0x1810d8406: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3950;

    // 0x1810d8412: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3963;

    // 0x1810d841e: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3976;

    // 0x1810d842d: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3989;

    // 0x1810d8442: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4004;

    // 0x1810d8477: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d848f: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d84cd: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t251;
    *(uint8_t*)0x7fff001fed4e = t252;
    *(uint8_t*)0x7fff001fed4d = t253;
    *(uint8_t*)0x7fff001fed4c = t254;
    *(uint8_t*)0x7fff001fed4b = t255;
    *(uint8_t*)0x7fff001fed4a = t256;
    *(uint8_t*)0x7fff001fed49 = t257;
    *(uint64_t*)0x7fff001fed48 = v4169;

    // 0x1810d84fb: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4236;

    // 0x1810d854b: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3922;

    // 0x1810d8586: mov qword ptr [r8 + rcx], r14
    *(uint8_t*)0x7fff001fed87 = t237;
    *(uint8_t*)0x7fff001fed86 = t238;
    *(uint8_t*)0x7fff001fed85 = t239;
    *(uint8_t*)0x7fff001fed84 = t240;
    *(uint8_t*)0x7fff001fed83 = t241;
    *(uint8_t*)0x7fff001fed82 = t242;
    *(uint8_t*)0x7fff001fed81 = t243;
    *(uint64_t*)0x7fff001fed80 = v3909;

    // 0x1810d85b6: mov dword ptr [r8 + rcx], esi
    *(uint8_t*)0x7fff001fed83 = t258;
    *(uint8_t*)0x7fff001fed82 = t259;
    *(uint8_t*)0x7fff001fed81 = t260;
    *(uint32_t*)0x7fff001fed80 = t261;

    // 0x1810d85fa: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x7f;
    *(uint8_t*)0x7fff001fed76 = 0x11;
    *(uint8_t*)0x7fff001fed75 = 0x79;
    *(uint8_t*)0x7fff001fed74 = 0x58;
    *(uint8_t*)0x7fff001fed73 = 0xcb;
    *(uint8_t*)0x7fff001fed72 = 0xa2;
    *(uint8_t*)0x7fff001fed71 = 0xad;
    *(uint64_t*)0x7fff001fed70 = v4524;

    // 0x1810d863a: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x80;
    *(uint8_t*)0x7fff001fed0e = 0x73;
    *(uint8_t*)0x7fff001fed0d = 0x89;
    *(uint8_t*)0x7fff001fed0c = 0x61;
    *(uint8_t*)0x7fff001fed0b = 0x2a;
    *(uint8_t*)0x7fff001fed0a = 0x5d;
    *(uint8_t*)0x7fff001fed09 = 0x4d;
    *(uint64_t*)0x7fff001fed08 = v4601;

    // 0x1810d8645: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v4620;

    // 0x1810d8679: movdqu xmmword ptr [r9 + rsi], xmm1
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x1810d875a: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3373;

    // 0x1810d8794: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5017;

    // 0x1810d87a8: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x4d;
    *(uint8_t*)0x7fff001fed66 = 0xaa;
    *(uint8_t*)0x7fff001fed65 = 0xf1;
    *(uint8_t*)0x7fff001fed64 = 0xae;
    *(uint8_t*)0x7fff001fed63 = 0x11;
    *(uint8_t*)0x7fff001fed62 = 0xe4;
    *(uint8_t*)0x7fff001fed61 = 0xe5;
    *(uint64_t*)0x7fff001fed60 = v5034;

    // 0x1810d87bc: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x80;
    *(uint8_t*)0x7fff001fee16 = 0x51;
    *(uint8_t*)0x7fff001fee15 = 0x77;
    *(uint8_t*)0x7fff001fee14 = 0xa4;
    *(uint8_t*)0x7fff001fee13 = 0x2b;
    *(uint8_t*)0x7fff001fee12 = 0xa3;
    *(uint8_t*)0x7fff001fee11 = 0xcf;
    *(uint64_t*)0x7fff001fee10 = v5054;

    // 0x1810d87ff: cmp r10, rax
    *(bytes<0>*)<sym> = 0xed236646a61fbd8b;

    // 0x1810d880f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5159;

    // 0x1810d88c9: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5374;

    // 0x1810d8922: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd8de9e56ec2069d9;

    // 0x1810d8958: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5543;

    // 0x1810d8966: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xcb;
    *(uint8_t*)0x7fff001fed6e = 0xc3;
    *(uint8_t*)0x7fff001fed6d = 0xd5;
    *(uint8_t*)0x7fff001fed6c = 0xca;
    *(uint8_t*)0x7fff001fed6b = 0xa9;
    *(uint8_t*)0x7fff001fed6a = 0x8f;
    *(uint8_t*)0x7fff001fed69 = 0x43;
    *(uint64_t*)0x7fff001fed68 = v5572;

    // 0x1810d89a3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5651;

    // 0x1810d89c4: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5690;

    // 0x1810d8a64: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x98;
    *(uint8_t*)0x7fff001fee26 = 0x6f;
    *(uint8_t*)0x7fff001fee25 = 0xa2;
    *(uint8_t*)0x7fff001fee24 = 0xe2;
    *(uint8_t*)0x7fff001fee23 = 0x59;
    *(uint8_t*)0x7fff001fee22 = 0x4;
    *(uint8_t*)0x7fff001fee21 = 0x35;
    *(uint64_t*)0x7fff001fee20 = v5886;

    // 0x1810d8a8d: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d8a9a: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x1810d8ac2: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d8ac8: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810d8ad8: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xffffff01;

    // 0x1810d8aef: mov qword ptr [r9 + r8], rdi
    *(uint8_t*)0x7fff001fed87 = 0x80;
    *(uint8_t*)0x7fff001fed86 = 0x51;
    *(uint8_t*)0x7fff001fed85 = 0x77;
    *(uint8_t*)0x7fff001fed84 = 0xa4;
    *(uint8_t*)0x7fff001fed83 = 0x2b;
    *(uint8_t*)0x7fff001fed82 = 0xa3;
    *(uint8_t*)0x7fff001fed81 = 0xcf;
    *(uint64_t*)0x7fff001fed80 = v6089;

    // 0x1810d8af8: test esi, 0x7fffff01
    *(bytes<0>*)<sym> = 0x7fffff01;

    // 0x1810d8b59: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6229;

    // 0x1810d8b72: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = 0x98;
    *(uint8_t*)0x7fff001fee46 = 0x6f;
    *(uint8_t*)0x7fff001fee45 = 0xa2;
    *(uint8_t*)0x7fff001fee44 = 0xe2;
    *(uint8_t*)0x7fff001fee43 = 0x59;
    *(uint8_t*)0x7fff001fee42 = 0x4;
    *(uint8_t*)0x7fff001fee41 = 0x35;
    *(uint64_t*)0x7fff001fee40 = v6269;

    // 0x1810d8b75: mov qword ptr [r14 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6261;

    // 0x1810d8bc6: cmp rdx, 0x18
    *(bytes<0>*)<sym> = t262;

    // 0x1810d8bca: adc r8d, 0
    *(bytes<0>*)<sym> = t263;

    // 0x1810d8c1b: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6508;

    // 0x1810d8c7e: mov qword ptr [r14 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0xf8;
    *(uint8_t*)0x7fff001feec6 = 0x29;
    *(uint8_t*)0x7fff001feec5 = 0x35;
    *(uint8_t*)0x7fff001feec4 = 0x97;
    *(uint8_t*)0x7fff001feec3 = 0x29;
    *(uint8_t*)0x7fff001feec2 = 0x6e;
    *(uint8_t*)0x7fff001feec1 = 0x41;
    *(uint64_t*)0x7fff001feec0 = v6617;

    // 0x1810d8c8c: mov qword ptr [r14 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t264;
    *(uint8_t*)0x7fff001feee6 = t265;
    *(uint8_t*)0x7fff001feee5 = t266;
    *(uint8_t*)0x7fff001feee4 = t267;
    *(uint8_t*)0x7fff001feee3 = t268;
    *(uint8_t*)0x7fff001feee2 = t269;
    *(uint8_t*)0x7fff001feee1 = t270;
    *(uint64_t*)0x7fff001feee0 = v6636;

    // 0x1810d8caf: mov qword ptr [r14 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t271;
    *(uint8_t*)0x7fff001feefe = t272;
    *(uint8_t*)0x7fff001feefd = t273;
    *(uint8_t*)0x7fff001feefc = t274;
    *(uint8_t*)0x7fff001feefb = t275;
    *(uint8_t*)0x7fff001feefa = t276;
    *(uint8_t*)0x7fff001feef9 = t277;
    *(uint64_t*)0x7fff001feef8 = v6665;

    // 0x1810d8cee: mov qword ptr [r14 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6733;

    // 0x1810d8d87: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
    *(uint64_t*)0x7fff001fef60 = v6894;

    // 0x1810d8da3: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6929;

    // 0x1810d8e13: mov qword ptr [r14 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t285;
    *(uint8_t*)0x7fff001fefbe = t286;
    *(uint8_t*)0x7fff001fefbd = t287;
    *(uint8_t*)0x7fff001fefbc = t288;
    *(uint8_t*)0x7fff001fefbb = t289;
    *(uint8_t*)0x7fff001fefba = t290;
    *(uint8_t*)0x7fff001fefb9 = t291;
    *(uint64_t*)0x7fff001fefb8 = v7037;

    // 0x1810d8e37: mov qword ptr [r14 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7114;

    // 0x1810d8e3e: mov qword ptr [r14 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7106;

    // 0x1810d8e9b: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xbd;
    *(uint8_t*)0x7fff001fefde = 0xe5;
    *(uint8_t*)0x7fff001fefdd = 0x7c;
    *(uint8_t*)0x7fff001fefdc = 0xd7;
    *(uint8_t*)0x7fff001fefdb = 0x2b;
    *(uint8_t*)0x7fff001fefda = 0x90;
    *(uint8_t*)0x7fff001fefd9 = 0x8e;
    *(uint64_t*)0x7fff001fefd8 = v7224;

    // 0x1810d8eac: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x5f;
    *(uint8_t*)0x7fff001fefe6 = 0x74;
    *(uint8_t*)0x7fff001fefe5 = 0x92;
    *(uint8_t*)0x7fff001fefe4 = 0x86;
    *(uint8_t*)0x7fff001fefe3 = 0x7;
    *(uint8_t*)0x7fff001fefe2 = 0x59;
    *(uint8_t*)0x7fff001fefe1 = 0xc8;
    *(uint64_t*)0x7fff001fefe0 = v7243;

    // 0x1810d8ebd: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xc3;
    *(uint8_t*)0x7fff001fefee = 0x37;
    *(uint8_t*)0x7fff001fefed = 0x1e;
    *(uint8_t*)0x7fff001fefec = 0x66;
    *(uint8_t*)0x7fff001fefeb = 0xe;
    *(uint8_t*)0x7fff001fefea = 0xe3;
    *(uint8_t*)0x7fff001fefe9 = 0x19;
    *(uint64_t*)0x7fff001fefe8 = v7256;

    // 0x1810d8ed8: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xb;
    *(uint8_t*)0x7fff001feff6 = 0x51;
    *(uint8_t*)0x7fff001feff5 = 0xe;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0xe1;
    *(uint8_t*)0x7fff001feff2 = 0xce;
    *(uint8_t*)0x7fff001feff1 = 0x42;
    *(uint64_t*)0x7fff001feff0 = v7279;

    // 0x1803c5363: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x1803c5368;

    // 0x1803c5370: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x53;
    *(uint64_t*)0x7fff001feff8 = 0x1803c5372;

    // 0x1778: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
