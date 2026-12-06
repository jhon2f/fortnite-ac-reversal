# Devirtualized pseudocode — chain driver_140481cf3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140481cf3` |
| seed | `0x46832abed79bbeda` |
| insns_emulated | `4000` |
| expected_insns | `1453` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25932` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1421 |
| raw mem_writes | 6196 |
| stmts after lifting | 7617 |
| constant-only writes before fold | 6732 |
| constant-only writes after fold  | 6732 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 6015 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25934
```

## CSE common sub-expressions

```
    t1 = (v6606 ^ v6602)
    t2 = (v6608 * v6602)
    t3 = (v6619 >> 0x3c)
    t4 = (v6645 >> 0x20)
    t5 = zext<?>(v6656)
    t6 = (v6649 >> (zext<64>(extract<7:0>(v6621)) & 0x3f))
    t7 = (v6675 ^ v6673)
    t8 = (v6679 * v6673)
    t9 = (v6690 >> 0x3c)
   t10 = (v6699 >> 0x20)
   t11 = zext<?>(v6710)
   t12 = (v6703 >> (zext<64>(extract<7:0>(v6692)) & 0x3f))
   t13 = (v6659 ^ v6615)
   t14 = (v6720 * v6602)
   t15 = (v6713 ^ v6686)
   t16 = (v6731 * v6673)
   t17 = (v6727 ^ v6738)
   t18 = (v6751 ^ v6749)
   t19 = (v6753 * v6749)
   t20 = (v6764 >> 0x3c)
   t21 = (v6773 >> 0x20)
   t22 = zext<?>(v6784)
   t23 = (v6777 >> (zext<64>(extract<7:0>(v6766)) & 0x3f))
   t24 = (v6794 ^ v6742)
   t25 = (v6787 ^ v6760)
   t26 = (v6803 * v6749)
   t27 = (v6810 ^ v6738)
   t28 = (v6821 ^ v6814)
   t29 = (v6823 | v6796)
   t30 = concat(0x0, ((v6915 == 1) ? 0x1 : 0x0))
   t31 = (v6921 ^ v6275)
   t32 = (v6923 * v6275)
   t33 = (v6934 >> 0x3c)
   t34 = (v6943 >> 0x20)
   t35 = zext<?>(v6954)
   t36 = (v6947 >> (zext<64>(extract<7:0>(v6936)) & 0x3f))
   t37 = (v6957 ^ v6930)
   t38 = (v6964 * v6275)
   t39 = (v6971 ^ v6738)
   t40 = concat(0x0, ((v6999 == 1) ? 0x1 : 0x0))
   t41 = (v7029 ^ v7027)
   t42 = (v7031 * v7027)
   t43 = (v7042 >> 0x3c)
   t44 = (v7051 >> 0x20)
   t45 = zext<?>(v7062)
   t46 = (v7055 >> (zext<64>(extract<7:0>(v7044)) & 0x3f))
   t47 = (v7065 ^ v7038)
   t48 = (v7072 * v7027)
   t49 = (v7079 ^ v6738)
   t50 = (v7090 + v7083)
   t51 = (v7104 ^ v7100)
   t52 = (v7106 * v7100)
   t53 = (v7117 >> 0x3c)
   t54 = (v7143 >> 0x24)
   t55 = zext<?>(v7154)
   t56 = (v7147 >> (zext<64>(extract<7:0>(v7119)) & 0x3f))
   t57 = (v7157 ^ v7113)
   t58 = (v7164 * v7100)
   t59 = (v7177 ^ v7175)
   t60 = (v7181 * v7175)
   t61 = (v7192 >> 0x3c)
   t62 = (v7201 >> 0x24)
   t63 = zext<?>(v7212)
   t64 = (v7205 >> (zext<64>(extract<7:0>(v7194)) & 0x3f))
   t65 = (v7215 ^ v7188)
   t66 = (v7222 * v7175)
   t67 = (v7229 ^ v7171)
   t68 = (v7240 ^ v7233)
   t69 = (v7251 ^ v7249)
   t70 = (v7255 * v7249)
   t71 = (v7266 >> 0x3c)
   t72 = (v7275 >> 0x24)
   t73 = zext<?>(v7286)
   t74 = (v7279 >> (zext<64>(extract<7:0>(v7268)) & 0x3f))
   t75 = (v7289 ^ v7262)
   t76 = (v7296 * v7249)
   t77 = (v7303 ^ v7171)
   t78 = (v7314 ^ v7307)
   t79 = (v7316 | v7242)
   t80 = concat(0x1401a3, ((v7394 == 1) ? 0x1 : 0x0))
   t81 = (v7400 ^ v7398)
   t82 = (v7404 * v7398)
   t83 = (v7415 >> 0x3c)
   t84 = (v7424 >> 0x24)
   t85 = zext<?>(v7435)
   t86 = (v7428 >> (zext<64>(extract<7:0>(v7417)) & 0x3f))
   t87 = (v7438 ^ v7411)
   t88 = (v7452 * v7398)
   t89 = (v7459 ^ v7171)
   t90 = concat(0x0, ((v7485 == 1) ? 0x1 : 0x0))
   t91 = (v7493 ^ v7491)
   t92 = (v7495 * v7491)
   t93 = (v7506 >> 0x3c)
   t94 = (v7515 >> 0x24)
   t95 = zext<?>(v7526)
   t96 = (v7519 >> (zext<64>(extract<7:0>(v7508)) & 0x3f))
   t97 = (v7529 ^ v7502)
   t98 = (v7556 * v7491)
   t99 = (v7563 ^ v7171)
  t100 = (v7595 + v7587)
  t101 = concat(extract<63:8>(v7402), 0x26)
  t102 = zext<?>(v7635)
  t103 = zext<?>(v7691)
  t104 = zext<?>(v7763)
  t105 = zext<?>(v7844)
  t106 = zext<?>(v7962)
  t107 = (v8343 * v8345)
  t108 = (v8345 - v8351)
  t109 = (v8347 - v8367)
  t110 = -(v8403)
  t111 = (v8532 - v8525)
  t112 = (v8542 + v8534)
  t113 = (v9348 * v9350)
  t114 = (v9502 * v9504)
  t115 = (v9709 + v7567)
  t116 = (v10190 * v10188)
  t117 = (v10196 >> 0x20)
  t118 = (v10205 >> 0x3c)
  t119 = (v10198 >> (zext<64>(extract<7:0>(v10207)) & 0x3f))
  t120 = (v10214 ^ v10192)
  t121 = (v10223 * v10188)
  t122 = (v10230 ^ v10184)
  t123 = (v10255 * v10234)
  t124 = -(v10257)
  t125 = (v10273 * v10234)
  t126 = (v10279 ^ v10184)
  t127 = (v10281 ^ v10275)
  t128 = (v10295 * v10234)
  t129 = (v10301 - v10297)
  t130 = extract<63:56>(v2048)
  t131 = extract<55:48>(v2048)
  t132 = extract<47:40>(v2048)
  t133 = extract<39:32>(v2048)
  t134 = extract<31:24>(v2048)
  t135 = extract<23:16>(v2048)
  t136 = extract<15:8>(v2048)
  t137 = extract<63:56>(v2050)
  t138 = extract<55:48>(v2050)
  t139 = extract<47:40>(v2050)
  t140 = extract<39:32>(v2050)
  t141 = extract<31:24>(v2050)
  t142 = extract<23:16>(v2050)
  t143 = extract<15:8>(v2050)
  t144 = extract<63:56>(v2054)
  t145 = extract<55:48>(v2054)
  t146 = extract<47:40>(v2054)
  t147 = extract<39:32>(v2054)
  t148 = extract<31:24>(v2054)
  t149 = extract<23:16>(v2054)
  t150 = extract<15:8>(v2054)
  t151 = extract<63:56>(v2058)
  t152 = extract<55:48>(v2058)
  t153 = extract<47:40>(v2058)
  t154 = extract<39:32>(v2058)
  t155 = extract<31:24>(v2058)
  t156 = extract<23:16>(v2058)
  t157 = extract<15:8>(v2058)
  t158 = extract<63:56>(v2056)
  t159 = extract<55:48>(v2056)
  t160 = extract<47:40>(v2056)
  t161 = extract<39:32>(v2056)
  t162 = extract<31:24>(v2056)
  t163 = extract<23:16>(v2056)
  t164 = extract<15:8>(v2056)
  t165 = extract<63:56>(v2051)
  t166 = extract<55:48>(v2051)
  t167 = extract<47:40>(v2051)
  t168 = extract<39:32>(v2051)
  t169 = extract<31:24>(v2051)
  t170 = extract<23:16>(v2051)
  t171 = extract<15:8>(v2051)
  t172 = extract<63:56>(v2053)
  t173 = extract<55:48>(v2053)
  t174 = extract<47:40>(v2053)
  t175 = extract<39:32>(v2053)
  t176 = extract<31:24>(v2053)
  t177 = extract<23:16>(v2053)
  t178 = extract<15:8>(v2053)
  t179 = extract<63:56>(v2055)
  t180 = extract<55:48>(v2055)
  t181 = extract<47:40>(v2055)
  t182 = extract<39:32>(v2055)
  t183 = extract<31:24>(v2055)
  t184 = extract<23:16>(v2055)
  t185 = extract<15:8>(v2055)
  t186 = extract<63:56>(v2057)
  t187 = extract<55:48>(v2057)
  t188 = extract<47:40>(v2057)
  t189 = extract<39:32>(v2057)
  t190 = extract<31:24>(v2057)
  t191 = extract<23:16>(v2057)
  t192 = extract<15:8>(v2057)
  t193 = extract<63:56>(v2403)
  t194 = extract<55:48>(v2403)
  t195 = extract<47:40>(v2403)
  t196 = extract<39:32>(v2403)
  t197 = extract<31:24>(v2403)
  t198 = extract<23:16>(v2403)
  t199 = extract<15:8>(v2403)
  t200 = extract<63:56>(v2059)
  t201 = extract<55:48>(v2059)
  t202 = extract<47:40>(v2059)
  t203 = extract<39:32>(v2059)
  t204 = extract<31:24>(v2059)
  t205 = extract<23:16>(v2059)
  t206 = extract<15:8>(v2059)
  t207 = extract<63:56>(v2049)
  t208 = extract<55:48>(v2049)
  t209 = extract<47:40>(v2049)
  t210 = extract<39:32>(v2049)
  t211 = extract<31:24>(v2049)
  t212 = extract<23:16>(v2049)
  t213 = extract<15:8>(v2049)
  t214 = extract<63:56>(v3500)
  t215 = extract<55:48>(v3500)
  t216 = extract<47:40>(v3500)
  t217 = extract<39:32>(v3500)
  t218 = extract<31:24>(v3500)
  t219 = extract<23:16>(v3500)
  t220 = extract<15:8>(v3500)
  t221 = extract<63:56>(v3513)
  t222 = extract<55:48>(v3513)
  t223 = extract<47:40>(v3513)
  t224 = extract<39:32>(v3513)
  t225 = extract<31:24>(v3513)
  t226 = extract<23:16>(v3513)
  t227 = extract<15:8>(v3513)
  t228 = extract<63:56>(v3539)
  t229 = extract<55:48>(v3539)
  t230 = extract<47:40>(v3539)
  t231 = extract<39:32>(v3539)
  t232 = extract<31:24>(v3539)
  t233 = extract<23:16>(v3539)
  t234 = extract<15:8>(v3539)
  t235 = extract<63:56>(v3565)
  t236 = extract<55:48>(v3565)
  t237 = extract<47:40>(v3565)
  t238 = extract<39:32>(v3565)
  t239 = extract<31:24>(v3565)
  t240 = extract<23:16>(v3565)
  t241 = extract<15:8>(v3565)
  t242 = extract<63:56>(v3591)
  t243 = extract<55:48>(v3591)
  t244 = extract<47:40>(v3591)
  t245 = extract<39:32>(v3591)
  t246 = extract<31:24>(v3591)
  t247 = extract<23:16>(v3591)
  t248 = extract<15:8>(v3591)
  t249 = extract<63:56>(v3617)
  t250 = extract<55:48>(v3617)
  t251 = extract<47:40>(v3617)
  t252 = extract<39:32>(v3617)
  t253 = extract<31:24>(v3617)
  t254 = extract<23:16>(v3617)
  t255 = extract<15:8>(v3617)
  t256 = extract<63:56>(v3630)
  t257 = extract<55:48>(v3630)
  t258 = extract<47:40>(v3630)
  t259 = extract<39:32>(v3630)
  t260 = extract<31:24>(v3630)
  t261 = extract<23:16>(v3630)
  t262 = extract<15:8>(v3630)
  t263 = extract<63:56>(v3643)
  t264 = extract<55:48>(v3643)
  t265 = extract<47:40>(v3643)
  t266 = extract<39:32>(v3643)
  t267 = extract<31:24>(v3643)
  t268 = extract<23:16>(v3643)
  t269 = extract<15:8>(v3643)
  t270 = extract<31:0>(v6621)
  t271 = extract<31:0>(v6692)
  t272 = extract<31:0>(v6766)
  t273 = extract<31:0>(v6936)
  t274 = (v6984 - v6991)
  t275 = extract<31:0>(v7044)
  t276 = extract<31:0>(v7119)
  t277 = extract<31:0>(v7194)
  t278 = extract<31:0>(v7268)
  t279 = extract<31:0>(v7417)
  t280 = (v7463 - v7470)
  t281 = extract<31:0>(v7508)
  t282 = extract<63:56>(v7567)
  t283 = extract<55:48>(v7567)
  t284 = extract<47:40>(v7567)
  t285 = extract<39:32>(v7567)
  t286 = extract<31:24>(v7567)
  t287 = extract<23:16>(v7567)
  t288 = extract<15:8>(v7567)
  t289 = extract<31:0>(v7633)
  t290 = extract<63:56>(v8515)
  t291 = extract<55:48>(v8515)
  t292 = extract<47:40>(v8515)
  t293 = extract<39:32>(v8515)
  t294 = extract<31:24>(v8515)
  t295 = extract<23:16>(v8515)
  t296 = extract<15:8>(v8515)
  t297 = extract<63:56>(v10070)
  t298 = extract<55:48>(v10070)
  t299 = extract<47:40>(v10070)
  t300 = extract<39:32>(v10070)
  t301 = extract<31:24>(v10070)
  t302 = extract<23:16>(v10070)
  t303 = extract<15:8>(v10070)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b3ad67: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142aa078f: mov rbp, rsp
    rbp = v2770;

    // 0x142aa0799: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142aa07a1: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142aa07a9: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142aa07c4: mov rdx, rax
    rdx = v2794;

    // 0x142aa07f4: mov r10, rsi
    r10 = v2853;

    // 0x142aa0838: sub r8, rax
    r8 = v2966;

    // 0x142aa0860: mov rsi, r9
    rsi = v2796;

    // 0x142aa086a: mov rcx, r10
    rcx = v2884;

    // 0x142aa088a: mov rdi, rcx
    rdi = v3058;

    // 0x142aa088d: mov r15, rcx
    r15 = v3058;

    // 0x142aa0890: xor rdi, rdx
    rdi = v3060;

    // 0x142aa0897: mov rdx, rdi
    rdx = v3073;

    // 0x142aa08a6: mov r10, rdi
    r10 = v3073;

    // 0x142aa08c0: mov r14, r15
    r14 = v3064;

    // 0x142aa08c3: xor r14, rsi
    r14 = v3130;

    // 0x142aa08ca: mov rdx, r14
    rdx = v3141;

    // 0x142aa08d1: mov rdi, r14
    rdi = v3141;

    // 0x142aa08f6: mov r13, r10
    r13 = v3176;

    // 0x142aa0903: mov r10, r15
    r10 = v3064;

    // 0x142aa090d: xor r10, rsi
    r10 = v3200;

    // 0x142aa0914: mov rdx, r10
    rdx = v3222;

    // 0x142aa091b: mov r14, r10
    r14 = v3222;

    // 0x142aa0969: mov r10, r15
    r10 = v3064;

    // 0x142aa096c: xor r10, rdi
    r10 = v3322;

    // 0x142aa0973: mov rdx, r10
    rdx = v3333;

    // 0x142aa097a: mov r14, r10
    r14 = v3333;

    // 0x142aa09a8: mov r10, rcx
    r10 = v3398;

    // 0x142aa09ab: add rax, qword ptr [rbp - 0x50]
    rax = v2800;

    // 0x142aa09b2: sub r11, r8
    r11 = v3415;

    // 0x142aa09c6: add rcx, r9
    rcx = v3433;

    // 0x142aa09c9: mov r15, qword ptr [rbp - 0x68]
    r15 = v2792;

    // 0x142aa09d0: add rax, r8
    rax = v3455;

    // 0x142aa09d3: mov r14, qword ptr [rbp - 8]
    r14 = v3003;

    // 0x142aa09db: add rax, rcx
    rax = v3463;

    // 0x142aa09e7: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142aa09f2: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142aa09fb: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142aa0a0d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142aa0a19: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142aa0a28: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142aa0a46: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142aa0a64: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142aa0a73: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142aa0a82: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142aa0ab0: mov r11, qword ptr [rbp - 0x58]
    r11 = v2796;

    // 0x142aa0ab7: mov r9, qword ptr [rbp - 0x10]
    r9 = v2853;

    // 0x142aa0abb: mov rax, r9
    rax = v3682;

    // 0x142aa0aec: mov rbx, r9
    rbx = v3682;

    // 0x142aa0af8: sub rdi, rax
    rdi = v3731;

    // 0x142aa0afb: add rax, rsi
    rax = v3706;

    // 0x142aa0b06: sub rcx, rdi
    rcx = v3759;

    // 0x142aa0b1a: add rsi, rdx
    rsi = v3777;

    // 0x142aa0b1d: mov r9, r15
    r9 = v3453;

    // 0x142aa0b23: add rax, rdi
    rax = v3799;

    // 0x142aa0b2a: add rax, rsi
    rax = v3807;

    // 0x142aa0b4f: mov rax, rbx
    rax = v3725;

    // 0x142aa0b6f: mov rdi, r9
    rdi = v3873;

    // 0x142aa0b83: add rax, rdx
    rax = v3893;

    // 0x142aa0b93: mov rdx, rbx
    rdx = v3725;

    // 0x142aa0bba: add rdx, rsi
    rdx = v3952;

    // 0x142aa0bcd: mov r8, r15
    r8 = v3871;

    // 0x142aa0bdd: mov rcx, rbx
    rcx = v3725;

    // 0x142aa0c04: add rdx, rsi
    rdx = v4030;

    // 0x142aa0c14: mov rcx, rbx
    rcx = v3725;

    // 0x142aa0c2a: mov rcx, rdi
    rcx = v3889;

    // 0x142aa0c46: add r15, rsi
    r15 = v4102;

    // 0x142aa0c56: mov rax, rbx
    rax = v3725;

    // 0x142aa0c7d: add r13, rdi
    r13 = v4172;

    // 0x142aa0c9b: mov rax, r9
    rax = v3976;

    // 0x142aa0cae: mov rcx, rax
    rcx = v4217;

    // 0x142aa0d27: mov rax, qword ptr [rbp - 0x40]
    rax = v4217;

    // 0x142aa0d35: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3829;

    // 0x142aa0d7e: mov r13, qword ptr [rbp - 0x58]
    r13 = v2796;

    // 0x142aa0d85: mov r9, qword ptr [rbp - 0x10]
    r9 = v2853;

    // 0x142aa0d89: mov rcx, r9
    rcx = v4594;

    // 0x142aa0db2: add rcx, rdx
    rcx = v4626;

    // 0x142aa0dd7: mov r8, rbx
    r8 = v4650;

    // 0x142aa0dda: xor r8, rdi
    r8 = v4669;

    // 0x142aa0de1: mov rdx, r8
    rdx = v4680;

    // 0x142aa0de8: mov rsi, r8
    rsi = v4680;

    // 0x142aa0e11: mov r11, rbx
    r11 = v4650;

    // 0x142aa0e14: xor r11, r10
    r11 = v4725;

    // 0x142aa0e1b: mov rdx, r11
    rdx = v4736;

    // 0x142aa0e22: mov r9, r11
    r9 = v4736;

    // 0x142aa0e4b: mov r8, rbx
    r8 = v4650;

    // 0x142aa0e4e: mov r15, rbx
    r15 = v4650;

    // 0x142aa0e58: xor r8, rdi
    r8 = v4798;

    // 0x142aa0e5f: mov rdx, r8
    rdx = v4822;

    // 0x142aa0e66: mov r10, r8
    r10 = v4822;

    // 0x142aa0ea8: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3552;

    // 0x142aa0ee2: sub rdi, r8
    rdi = v4957;

    // 0x142aa0eea: mov r14, qword ptr [rbp - 0x68]
    r14 = v2792;

    // 0x142aa0f07: xor r15, r14
    r15 = v5014;

    // 0x142aa0f0e: mov rdx, r15
    rdx = v5023;

    // 0x142aa0f15: mov r13, r15
    r13 = v5023;

    // 0x142aa0f41: mov r13, qword ptr [rbp - 0x38]
    r13 = v4979;

    // 0x142aa0f4b: sub rax, r8
    rax = v5110;

    // 0x142aa0f4e: sub rax, rdi
    rax = v5118;

    // 0x142aa0f5e: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3405;

    // 0x142aa0f68: add rdx, r12
    rdx = v5136;

    // 0x142aa0f6b: mov r9, qword ptr [rbp - 0x90]
    r9 = v3552;

    // 0x142aa0f75: add rsi, r8
    rsi = v5167;

    // 0x142aa0f78: add rsi, rdi
    rsi = v5175;

    // 0x142aa0f7b: mov rdi, qword ptr [rbp - 8]
    rdi = v3003;

    // 0x142aa0f83: add rsi, rdx
    rsi = v5183;

    // 0x142aa0fa5: mov r11, qword ptr [rbp - 0x58]
    r11 = v2796;

    // 0x142aa0fac: mov r14, qword ptr [rbp - 0x10]
    r14 = v2853;

    // 0x142aa0fb0: mov rdx, r14
    rdx = v5231;

    // 0x142aa0fc3: mov r15, qword ptr [rbp - 0x48]
    r15 = v3889;

    // 0x142aa0fdb: add rdx, rsi
    rdx = v5265;

    // 0x142aa0ffa: mov r8, r11
    r8 = v5222;

    // 0x142aa0ffd: mov rdx, r14
    rdx = v5231;

    // 0x142aa1024: add rcx, rsi
    rcx = v5347;

    // 0x142aa102b: mov r11, rdi
    r11 = v5191;

    // 0x142aa102e: mov rax, qword ptr [rbp - 0xa8]
    rax = v4650;

    // 0x142aa1043: mov rsi, r8
    rsi = v5311;

    // 0x142aa1056: mov r8, qword ptr [rbp - 0x88]
    r8 = v4906;

    // 0x142aa1070: mov r10, rsi
    r10 = v5380;

    // 0x142aa1073: mov rsi, r14
    rsi = v5231;

    // 0x142aa1089: mov r12, qword ptr [rbp - 0x20]
    r12 = v2833;

    // 0x142aa108d: mov rsi, r8
    rsi = v5401;

    // 0x142aa1094: sub rcx, rsi
    rcx = v5409;

    // 0x142aa1097: mov r15, qword ptr [rbp - 0x18]
    r15 = v2932;

    // 0x142aa10a2: sub rdx, rsi
    rdx = v5478;

    // 0x142aa10a5: mov r8, rsi
    r8 = v5460;

    // 0x142aa10a8: sub rdx, rcx
    rdx = v5486;

    // 0x142aa10bc: mov r13, rbx
    r13 = v5144;

    // 0x142aa10bf: add rsi, rdi
    rsi = v5506;

    // 0x142aa10c5: add rax, r8
    rax = v5528;

    // 0x142aa10c8: add rax, rcx
    rax = v5536;

    // 0x142aa10cf: add rax, rsi
    rax = v5544;

    // 0x142aa111a: mov r11, r10
    r11 = v5426;

    // 0x142aa1121: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2947;

    // 0x142aa1125: mov rax, rbx
    rax = v5639;

    // 0x142aa113e: mov rdi, rsi
    rdi = v5637;

    // 0x142aa1148: imul rdx, rax
    rdx = v5653;

    // 0x142aa114c: mov r10, qword ptr [rbp - 0x68]
    r10 = v2792;

    // 0x142aa1171: mov rdx, rbx
    rdx = v5639;

    // 0x142aa1184: imul rsi, rax
    rsi = v5749;

    // 0x142aa11a9: mov rdx, rbx
    rdx = v5639;

    // 0x142aa11bc: imul rsi, rax
    rsi = v5819;

    // 0x142aa11e1: mov rdx, rbx
    rdx = v5639;

    // 0x142aa11f4: imul rsi, rax
    rsi = v5889;

    // 0x142aa1226: mov rax, r14
    rax = v5231;

    // 0x142aa123d: add rax, rcx
    rax = v5943;

    // 0x142aa1264: sub rbx, rcx
    rbx = v6013;

    // 0x142aa128e: sub rdx, rcx
    rdx = v6068;

    // 0x142aa1291: sub rdx, rbx
    rdx = v6076;

    // 0x142aa12a5: add r8, rsi
    r8 = v6094;

    // 0x142aa12ab: add rax, rcx
    rax = v6114;

    // 0x142aa12ae: add rax, rbx
    rax = v6122;

    // 0x142aa12b1: mov rdi, qword ptr [rbp - 8]
    rdi = v3003;

    // 0x142aa12b9: add rax, r8
    rax = v6130;

    // 0x142aa12fa: mov rbx, r11
    rbx = v5635;

    // 0x142aa1300: sub rdx, rsi
    rdx = v6211;

    // 0x142aa1313: add rcx, rsi
    rcx = v6237;

    // 0x142aa1327: add r11, r8
    r11 = v6255;

    // 0x142aa1334: mov r13, qword ptr [rbp - 0x28]
    r13 = v3526;

    // 0x142aa1338: mov r10, r13
    r10 = v6277;

    // 0x142aa1342: mov rsi, r10
    rsi = v6288;

    // 0x142aa134b: mov rdi, rbx
    rdi = v6209;

    // 0x142aa1354: mov r8, r10
    r8 = v6288;

    // 0x142aa1379: mov rbx, r13
    rbx = v6277;

    // 0x142aa1383: mov rsi, rbx
    rsi = v6364;

    // 0x142aa138a: mov rax, rbx
    rax = v6364;

    // 0x142aa13b2: mov r14, r13
    r14 = v6277;

    // 0x142aa13bc: mov rsi, r14
    rsi = v6437;

    // 0x142aa13c3: mov r10, r14
    r10 = v6437;

    // 0x142aa13f1: mov rcx, r13
    rcx = v6277;

    // 0x142aa13fb: mov rsi, rcx
    rsi = v6508;

    // 0x142aa1402: mov rbx, rcx
    rbx = v6508;

    // 0x142aa1405: mov r14, rcx
    r14 = v6508;

    // 0x142aa144d: mov r8, qword ptr [rbp - 0x80]
    r8 = v3513;

    // 0x142aa1451: mov r11, r8
    r11 = v6604;

    // 0x142aa1454: xor r11, r10
    r11 = t1;

    // 0x142aa1457: imul r11, r10
    r11 = t2;

    // 0x142aa145b: mov rsi, r11
    rsi = v6615;

    // 0x142aa145e: shr rsi, 0x3c
    rsi = t3;

    // 0x142aa146a: mov rax, r11
    rax = v6615;

    // 0x142aa146f: shr rax, cl
    rax = t4;

    // 0x142aa1472: mov ecx, esi
    rcx = t5;

    // 0x142aa1474: shr rax, cl
    rax = t6;

    // 0x142aa1484: mov r14, r8
    r14 = v6604;

    // 0x142aa1487: mov r12, r8
    r12 = v6604;

    // 0x142aa148a: xor r14, rbx
    r14 = t7;

    // 0x142aa148d: imul r14, rbx
    r14 = t8;

    // 0x142aa1491: mov rsi, r14
    rsi = v6686;

    // 0x142aa1494: shr rsi, 0x3c
    rsi = t9;

    // 0x142aa1498: mov r8, r14
    r8 = v6686;

    // 0x142aa149d: shr r8, cl
    r8 = t10;

    // 0x142aa14a0: mov ecx, esi
    rcx = t11;

    // 0x142aa14a2: shr r8, cl
    r8 = t12;

    // 0x142aa14a5: xor rax, r11
    rax = t13;

    // 0x142aa14a8: imul rax, r10
    rax = t14;

    // 0x142aa14ac: xor r8, r14
    r8 = t15;

    // 0x142aa14af: imul r8, rbx
    r8 = t16;

    // 0x142aa14b3: xor rax, r8
    rax = t17;

    // 0x142aa14c0: mov r11, r12
    r11 = v6677;

    // 0x142aa14c3: xor r11, r10
    r11 = t18;

    // 0x142aa14c6: imul r11, r10
    r11 = t19;

    // 0x142aa14ca: mov rsi, r11
    rsi = v6760;

    // 0x142aa14cd: shr rsi, 0x3c
    rsi = t20;

    // 0x142aa14d1: mov rbx, r11
    rbx = v6760;

    // 0x142aa14d6: shr rbx, cl
    rbx = t21;

    // 0x142aa14d9: mov ecx, esi
    rcx = t22;

    // 0x142aa14db: shr rbx, cl
    rbx = t23;

    // 0x142aa14e8: xor rcx, rax
    rcx = t24;

    // 0x142aa14eb: xor rbx, r11
    rbx = t25;

    // 0x142aa14ee: imul rbx, r10
    rbx = t26;

    // 0x142aa14f2: xor rbx, r8
    rbx = t27;

    // 0x142aa14ff: xor rsi, rbx
    rsi = t28;

    // 0x142aa1510: mov r11, r13
    r11 = v6666;

    // 0x142aa1541: add rbx, rax
    rbx = v6885;

    // 0x142aa154c: or rsi, rcx
    rsi = t29;

    // 0x142aa154f: sete bl
    rbx = t30;

    // 0x142aa1552: mov r13, r12
    r13 = v6677;

    // 0x142aa1555: mov r10, r12
    r10 = v6677;

    // 0x142aa1558: xor r10, r9
    r10 = t31;

    // 0x142aa155b: imul r10, r9
    r10 = t32;

    // 0x142aa155f: mov rsi, r10
    rsi = v6930;

    // 0x142aa1562: shr rsi, 0x3c
    rsi = t33;

    // 0x142aa1566: mov r14, r10
    r14 = v6930;

    // 0x142aa156b: shr r14, cl
    r14 = t34;

    // 0x142aa156e: mov ecx, esi
    rcx = t35;

    // 0x142aa1570: shr r14, cl
    r14 = t36;

    // 0x142aa1573: xor r14, r10
    r14 = t37;

    // 0x142aa1576: imul r14, r9
    r14 = t38;

    // 0x142aa157a: mov rsi, r15
    rsi = v5472;

    // 0x142aa1580: xor r14, r8
    r14 = t39;

    // 0x142aa1596: sete r9b
    r9 = t40;

    // 0x142aa15a1: mov r12, r9
    r12 = v7007;

    // 0x142aa15b2: mov r10, r13
    r10 = v6919;

    // 0x142aa15b5: xor r10, r9
    r10 = t41;

    // 0x142aa15b8: imul r10, r9
    r10 = t42;

    // 0x142aa15bc: mov rsi, r10
    rsi = v7038;

    // 0x142aa15bf: shr rsi, 0x3c
    rsi = t43;

    // 0x142aa15c3: mov rbx, r10
    rbx = v7038;

    // 0x142aa15c8: shr rbx, cl
    rbx = t44;

    // 0x142aa15cb: mov ecx, esi
    rcx = t45;

    // 0x142aa15cd: shr rbx, cl
    rbx = t46;

    // 0x142aa15d0: xor rbx, r10
    rbx = t47;

    // 0x142aa15d3: imul rbx, r9
    rbx = t48;

    // 0x142aa15d7: xor rbx, r8
    rbx = t49;

    // 0x142aa15e4: add r8, rbx
    r8 = t50;

    // 0x142aa15f1: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3630;

    // 0x142aa15f8: mov r10, rbx
    r10 = v7102;

    // 0x142aa15fb: xor r10, r9
    r10 = t51;

    // 0x142aa15fe: imul r10, r9
    r10 = t52;

    // 0x142aa1602: mov rsi, r10
    rsi = v7113;

    // 0x142aa1605: shr rsi, 0x3c
    rsi = t53;

    // 0x142aa1611: mov r14, r10
    r14 = v7113;

    // 0x142aa1616: shr r14, cl
    r14 = t54;

    // 0x142aa1619: mov ecx, esi
    rcx = t55;

    // 0x142aa161b: shr r14, cl
    r14 = t56;

    // 0x142aa161e: xor r14, r10
    r14 = t57;

    // 0x142aa1621: imul r14, r9
    r14 = t58;

    // 0x142aa162f: mov r10, rbx
    r10 = v7102;

    // 0x142aa1632: mov r15, rbx
    r15 = v7102;

    // 0x142aa1635: xor r10, r9
    r10 = t59;

    // 0x142aa1638: imul r10, r9
    r10 = t60;

    // 0x142aa163c: mov rsi, r10
    rsi = v7188;

    // 0x142aa163f: shr rsi, 0x3c
    rsi = t61;

    // 0x142aa1643: mov rbx, r10
    rbx = v7188;

    // 0x142aa1648: shr rbx, cl
    rbx = t62;

    // 0x142aa164b: mov ecx, esi
    rcx = t63;

    // 0x142aa164d: shr rbx, cl
    rbx = t64;

    // 0x142aa1650: xor rbx, r10
    rbx = t65;

    // 0x142aa1653: imul rbx, r9
    rbx = t66;

    // 0x142aa1657: xor rbx, r14
    rbx = t67;

    // 0x142aa1664: xor r10, rbx
    r10 = t68;

    // 0x142aa1671: mov rbx, r15
    rbx = v7179;

    // 0x142aa1674: mov r13, r15
    r13 = v7179;

    // 0x142aa1677: xor rbx, r9
    rbx = t69;

    // 0x142aa167a: imul rbx, r9
    rbx = t70;

    // 0x142aa167e: mov rsi, rbx
    rsi = v7262;

    // 0x142aa1681: shr rsi, 0x3c
    rsi = t71;

    // 0x142aa1685: mov r15, rbx
    r15 = v7262;

    // 0x142aa168a: shr r15, cl
    r15 = t72;

    // 0x142aa168d: mov ecx, esi
    rcx = t73;

    // 0x142aa168f: shr r15, cl
    r15 = t74;

    // 0x142aa1692: xor r15, rbx
    r15 = t75;

    // 0x142aa1695: imul r15, r9
    r15 = t76;

    // 0x142aa1699: xor r15, r14
    r15 = t77;

    // 0x142aa16a6: xor rcx, r15
    rcx = t78;

    // 0x142aa16a9: sub rax, qword ptr [rbp - 0x28]
    rax = v6881;

    // 0x142aa16ad: add r8, rax
    r8 = v7092;

    // 0x142aa16b6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5637;

    // 0x142aa16bd: sub rax, r8
    rax = v7323;

    // 0x142aa16ca: add r9, rax
    r9 = v7362;

    // 0x142aa16d8: or rcx, r10
    rcx = t79;

    // 0x142aa16db: sete bl
    rbx = t80;

    // 0x142aa16e8: mov r15, r13
    r15 = v7253;

    // 0x142aa16eb: mov r12, r13
    r12 = v7253;

    // 0x142aa16ee: xor r15, r10
    r15 = t81;

    // 0x142aa16f1: imul r15, r10
    r15 = t82;

    // 0x142aa16f5: mov rsi, r15
    rsi = v7411;

    // 0x142aa16f8: shr rsi, 0x3c
    rsi = t83;

    // 0x142aa16fc: mov r13, r15
    r13 = v7411;

    // 0x142aa1701: shr r13, cl
    r13 = t84;

    // 0x142aa1704: mov ecx, esi
    rcx = t85;

    // 0x142aa1706: shr r13, cl
    r13 = t86;

    // 0x142aa170c: xor r13, r15
    r13 = t87;

    // 0x142aa170f: imul r13, r10
    r13 = t88;

    // 0x142aa1713: xor r13, r14
    r13 = t89;

    // 0x142aa1725: sete sil
    rsi = t90;

    // 0x142aa1729: mov r13, rsi
    r13 = v7487;

    // 0x142aa1736: mov r10, r12
    r10 = v7402;

    // 0x142aa1739: xor r10, rdi
    r10 = t91;

    // 0x142aa173c: imul r10, rdi
    r10 = t92;

    // 0x142aa1740: mov rsi, r10
    rsi = v7502;

    // 0x142aa1743: shr rsi, 0x3c
    rsi = t93;

    // 0x142aa1747: mov r15, r10
    r15 = v7502;

    // 0x142aa174c: shr r15, cl
    r15 = t94;

    // 0x142aa174f: mov ecx, esi
    rcx = t95;

    // 0x142aa1751: shr r15, cl
    r15 = t96;

    // 0x142aa175e: xor r15, r10
    r15 = t97;

    // 0x142aa1761: imul r15, rdi
    r15 = t98;

    // 0x142aa1765: xor r15, r14
    r15 = t99;

    // 0x142aa176c: lea rcx, [rax + r15]
    rcx = v7567;

    // 0x142aa1770: sub rcx, r9
    rcx = v7585;

    // 0x142aa177d: add rsi, rcx
    rsi = t100;

    // 0x142aa178a: mov r13, qword ptr [rbp - 0x40]
    r13 = v4217;

    // 0x142aa178e: mov rbx, r13
    rbx = v7607;

    // 0x142aa1791: xor rbx, r10
    rbx = v7605;

    // 0x142aa1798: mov rdx, rbx
    rdx = v7618;

    // 0x142aa179f: mov rdi, rbx
    rdi = v7618;

    // 0x142aa17a2: mov r12b, byte ptr [rbp - 0x78]
    r12 = t101;

    // 0x142aa17a6: mov ecx, r12d
    rcx = t102;

    // 0x142aa17c2: mov r14, r13
    r14 = v7607;

    // 0x142aa17c5: xor r14, rbx
    r14 = v7665;

    // 0x142aa17cc: mov rdx, r14
    rdx = v7676;

    // 0x142aa17d3: mov r10, r14
    r10 = v7676;

    // 0x142aa17d6: mov ecx, r12d
    rcx = t103;

    // 0x142aa1802: mov r14, r13
    r14 = v7607;

    // 0x142aa1805: xor r14, rdi
    r14 = v7737;

    // 0x142aa180c: mov rdx, r14
    rdx = v7748;

    // 0x142aa1813: mov r15, r14
    r15 = v7748;

    // 0x142aa1816: mov ecx, r12d
    rcx = t104;

    // 0x142aa1845: mov rcx, r13
    rcx = v7607;

    // 0x142aa1848: xor rcx, rbx
    rcx = v7816;

    // 0x142aa184f: mov rdx, rcx
    rdx = v7827;

    // 0x142aa1856: mov r14, rcx
    r14 = v7827;

    // 0x142aa1859: mov r15, rcx
    r15 = v7827;

    // 0x142aa185c: mov ecx, r12d
    rcx = t105;

    // 0x142aa1864: shr r14, cl
    r14 = v7847;

    // 0x142aa188b: mov r15, rdx
    r15 = v7908;

    // 0x142aa1892: mov rcx, rax
    rcx = v7354;

    // 0x142aa1895: sub rcx, rdi
    rcx = v7914;

    // 0x142aa18a2: add rbx, rcx
    rbx = v7924;

    // 0x142aa18af: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3064;

    // 0x142aa18b6: xor rcx, r10
    rcx = v7934;

    // 0x142aa18bd: mov rdx, rcx
    rdx = v7945;

    // 0x142aa18c4: mov r13, rcx
    r13 = v7945;

    // 0x142aa18c7: mov r14, rcx
    r14 = v7945;

    // 0x142aa18ca: mov ecx, r12d
    rcx = t106;

    // 0x142aa18d5: mov rdx, qword ptr [rbp - 8]
    rdx = v3003;

    // 0x142aa18dc: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3405;

    // 0x142aa18f4: add rax, r13
    rax = v8010;

    // 0x142aa18f7: sub rax, r9
    rax = v8028;

    // 0x142aa18fa: sub rax, rsi
    rax = v8036;

    // 0x142aa1901: mov r14, r15
    r14 = v7983;

    // 0x142aa1904: sub rax, rbx
    rax = v8044;

    // 0x142aa1914: add r11, qword ptr [rbp - 0xb8]
    r11 = v3487;

    // 0x142aa191b: add r11, qword ptr [rbp - 0x28]
    r11 = v8076;

    // 0x142aa191f: add r11, r8
    r11 = v8084;

    // 0x142aa1922: add r11, rdi
    r11 = v8092;

    // 0x142aa1925: add r11, rbx
    r11 = v8100;

    // 0x142aa1935: mov rdi, rax
    rdi = v8118;

    // 0x142aa193c: mov r10, rcx
    r10 = v7992;

    // 0x142aa193f: mov r8, qword ptr [rbp - 0x58]
    r8 = v2796;

    // 0x142aa194c: mov rax, qword ptr [rbp - 0x98]
    rax = v5207;

    // 0x142aa1956: add rdi, rdx
    rdi = v8126;

    // 0x142aa195d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3500;

    // 0x142aa1961: sub rdi, rax
    rdi = v8181;

    // 0x142aa1964: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7007;

    // 0x142aa1968: or rcx, qword ptr [rbp - 0x18]
    rcx = v7372;

    // 0x142aa196c: mov r12, rcx
    r12 = v8193;

    // 0x142aa196f: mov r13, rcx
    r13 = v8193;

    // 0x142aa1972: mov r9, qword ptr [rbp - 0x10]
    r9 = v6851;

    // 0x142aa1976: or r12, r9
    r12 = v8204;

    // 0x142aa1979: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7538;

    // 0x142aa197d: mov r15, rbx
    r15 = v8213;

    // 0x142aa1980: or r15, r12
    r15 = v8206;

    // 0x142aa1983: mov r11, qword ptr [rbp - 0x70]
    r11 = v6666;

    // 0x142aa1987: or r15, r11
    r15 = v8224;

    // 0x142aa198a: mov rcx, r15
    rcx = v8226;

    // 0x142aa19a2: sub rdx, rax
    rdx = v8248;

    // 0x142aa19a5: sub rdx, rcx
    rdx = v8256;

    // 0x142aa19b5: add rax, rcx
    rax = v8235;

    // 0x142aa19b8: mov rdx, rdi
    rdx = v8183;

    // 0x142aa19bb: sub rdx, rcx
    rdx = v8290;

    // 0x142aa19c2: add rax, rsi
    rax = v8300;

    // 0x142aa19c5: sub rdx, rsi
    rdx = v8292;

    // 0x142aa19cc: add rdx, rax
    rdx = v8304;

    // 0x142aa19dd: mov rax, qword ptr [rbp - 0x80]
    rax = v3513;

    // 0x142aa19e1: imul rsi, rax
    rsi = t107;

    // 0x142aa19e5: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3591;

    // 0x142aa19ec: sub rax, rdx
    rax = t108;

    // 0x142aa19ef: mov rcx, r11
    rcx = v8224;

    // 0x142aa19f6: add rdx, rcx
    rdx = v8351;

    // 0x142aa19f9: sub rsi, rdx
    rsi = t109;

    // 0x142aa1a00: add rcx, rsi
    rcx = v8383;

    // 0x142aa1a03: sub rax, rcx
    rax = v8353;

    // 0x142aa1a06: add rsi, rdx
    rsi = v8367;

    // 0x142aa1a09: or r13, rbx
    r13 = v8213;

    // 0x142aa1a10: mov rcx, rax
    rcx = v8395;

    // 0x142aa1a17: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5566;

    // 0x142aa1a1b: sub rdx, rsi
    rdx = t110;

    // 0x142aa1a1e: sub rdx, rcx
    rdx = v8437;

    // 0x142aa1a21: sub rax, rcx
    rax = v8395;

    // 0x142aa1a24: add rsi, rcx
    rsi = v8403;

    // 0x142aa1a2f: sub rax, rdx
    rax = v8453;

    // 0x142aa1a32: add rsi, rdx
    rsi = v8461;

    // 0x142aa1a3d: add rsi, rax
    rsi = v8492;

    // 0x142aa1a4d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3539;

    // 0x142aa1a54: sub rdx, rax
    rdx = t111;

    // 0x142aa1a61: add r9, rdx
    r9 = t112;

    // 0x142aa1a71: or r14, r10
    r14 = v8132;

    // 0x142aa1a78: or r15, r14
    r15 = v8562;

    // 0x142aa1a7f: add r9, r11
    r9 = v8554;

    // 0x142aa1a88: mov r10, qword ptr [rbp - 0x98]
    r10 = v5207;

    // 0x142aa1a95: mov rdx, r10
    rdx = v8601;

    // 0x142aa1adc: or r10, rax
    r10 = v8717;

    // 0x142aa1af5: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2673;

    // 0x142aa1afc: mov rax, qword ptr [rbp - 8]
    rax = v8162;

    // 0x142aa1b03: mov rax, qword ptr [rbp - 0x50]
    rax = v8324;

    // 0x142aa1b3d: or rax, rcx
    rax = v8889;

    // 0x142aa1b40: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3565;

    // 0x142aa1b47: sub rcx, rax
    rcx = v8903;

    // 0x142aa1b4e: add rcx, rax
    rcx = v8896;

    // 0x142aa1b58: mov r10, qword ptr [rbp - 0x70]
    r10 = v6666;

    // 0x142aa1b5c: mov rax, r10
    rax = v8936;

    // 0x142aa1b5f: mov r8, qword ptr [rbp - 0x110]
    r8 = v2794;

    // 0x142aa1b86: add rsi, r8
    rsi = v8940;

    // 0x142aa1b97: add rax, r9
    rax = v8954;

    // 0x142aa1b9f: add rsi, rax
    rsi = v8980;

    // 0x142aa1ba2: sub r9, rax
    r9 = v8954;

    // 0x142aa1ba5: mov rax, r9
    rax = v8992;

    // 0x142aa1ba8: sub rax, r8
    rax = v9000;

    // 0x142aa1bab: add rax, qword ptr [rbp - 0xa8]
    rax = v4650;

    // 0x142aa1bdc: add rdx, r9
    rdx = v8992;

    // 0x142aa1bdf: add rcx, r9
    rcx = v8992;

    // 0x142aa1be2: add rdi, r9
    rdi = v8992;

    // 0x142aa1bea: add rsi, r9
    rsi = v9060;

    // 0x142aa1bed: sub rdx, r9
    rdx = v9036;

    // 0x142aa1bf0: sub rcx, r9
    rcx = v9044;

    // 0x142aa1bf3: sub rax, r9
    rax = v9010;

    // 0x142aa1bf6: sub rdi, r9
    rdi = v9052;

    // 0x142aa1bfe: add rsi, rdx
    rsi = v9104;

    // 0x142aa1c01: sub rcx, rdx
    rcx = v9080;

    // 0x142aa1c04: sub rax, rdx
    rax = v9088;

    // 0x142aa1c07: sub rdi, rdx
    rdi = v9096;

    // 0x142aa1c0a: mov r13, qword ptr [rbp - 0x30]
    r13 = v7538;

    // 0x142aa1c12: add rsi, rcx
    rsi = v9142;

    // 0x142aa1c15: sub rax, rcx
    rax = v9124;

    // 0x142aa1c18: sub rdi, rcx
    rdi = v9132;

    // 0x142aa1c20: add rsi, rax
    rsi = v9170;

    // 0x142aa1c23: sub rdi, rax
    rdi = v9162;

    // 0x142aa1c26: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8132;

    // 0x142aa1c2e: add rdi, rsi
    rdi = v9174;

    // 0x142aa1c42: mov rax, qword ptr [rbp - 0x58]
    rax = v2796;

    // 0x142aa1c51: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5605;

    // 0x142aa1c58: or rcx, rax
    rcx = v9237;

    // 0x142aa1c5b: or rcx, r13
    rcx = v9239;

    // 0x142aa1c5e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8562;

    // 0x142aa1c62: or rcx, rdi
    rcx = v9246;

    // 0x142aa1c6f: imul rax, rcx
    rax = v9262;

    // 0x142aa1c73: mov rdx, rcx
    rdx = v9255;

    // 0x142aa1c9c: imul rax, rdx
    rax = v9295;

    // 0x142aa1cbc: mov rax, qword ptr [rbp - 0xb0]
    rax = v3829;

    // 0x142aa1cc3: sub r11, rax
    r11 = v8554;

    // 0x142aa1cca: add r11, rax
    r11 = v9326;

    // 0x142aa1cd7: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3617;

    // 0x142aa1cde: imul rax, rcx
    rax = t113;

    // 0x142aa1ce2: sub rcx, r11
    rcx = v9350;

    // 0x142aa1ce9: sub rax, r11
    rax = v9352;

    // 0x142aa1cec: sub rax, r12
    rax = v9368;

    // 0x142aa1cf3: sub rcx, r12
    rcx = v9356;

    // 0x142aa1cf6: sub rcx, rax
    rcx = v9388;

    // 0x142aa1cfd: add r12, r11
    r12 = v9340;

    // 0x142aa1d00: add r12, rax
    r12 = v9384;

    // 0x142aa1d03: add r12, rcx
    r12 = v9404;

    // 0x142aa1d0d: mov rax, qword ptr [rbp - 0xa0]
    rax = v3630;

    // 0x142aa1d14: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3658;

    // 0x142aa1d1b: sub rax, rcx
    rax = v9443;

    // 0x142aa1d22: add rax, rcx
    rax = v9445;

    // 0x142aa1d3e: mov rax, r10
    rax = v8936;

    // 0x142aa1d5d: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3643;

    // 0x142aa1d64: imul rcx, rdx
    rcx = t114;

    // 0x142aa1d68: mov r8, qword ptr [rbp - 0x48]
    r8 = v5566;

    // 0x142aa1d6c: sub rdx, r8
    rdx = v9504;

    // 0x142aa1d73: add r8, rax
    r8 = v9520;

    // 0x142aa1d76: sub rcx, r8
    rcx = v9506;

    // 0x142aa1d79: mov r11, qword ptr [rbp - 0x10]
    r11 = v6851;

    // 0x142aa1d81: add rax, rcx
    rax = v9542;

    // 0x142aa1d84: sub rdx, rax
    rdx = v9512;

    // 0x142aa1d87: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2792;

    // 0x142aa1d8b: sub rdi, r8
    rdi = v9562;

    // 0x142aa1d95: sub rdi, rcx
    rdi = v9572;

    // 0x142aa1d98: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8411;

    // 0x142aa1da0: sub rdi, rsi
    rdi = v9582;

    // 0x142aa1db0: add rax, rsi
    rax = v9592;

    // 0x142aa1db3: sub rdx, rsi
    rdx = v9554;

    // 0x142aa1db6: mov r15, qword ptr [rbp - 0x40]
    r15 = v8056;

    // 0x142aa1dbe: add rax, rcx
    rax = v9632;

    // 0x142aa1dc1: sub rdx, rcx
    rdx = v9622;

    // 0x142aa1dc8: add rdx, rax
    rdx = v9636;

    // 0x142aa1ddc: mov rdi, r11
    rdi = v9540;

    // 0x142aa1ded: add rcx, rax
    rcx = v9683;

    // 0x142aa1df0: mov r11, qword ptr [rbp - 0x18]
    r11 = v7372;

    // 0x142aa1df8: sub rax, rcx
    rax = v9679;

    // 0x142aa1e05: add rdx, rax
    rdx = v9707;

    // 0x142aa1e08: add rdx, qword ptr [rbp - 0x38]
    rdx = t115;

    // 0x142aa1e0c: add rax, qword ptr [rbp - 0x78]
    rax = v8010;

    // 0x142aa1e14: sub rax, rdx
    rax = v9725;

    // 0x142aa1e32: add rax, qword ptr [rbp - 0xb8]
    rax = v3487;

    // 0x142aa1e39: add rax, rcx
    rax = v9761;

    // 0x142aa1e3c: add rax, rdx
    rax = v9769;

    // 0x142aa1e50: add rcx, rsi
    rcx = v9787;

    // 0x142aa1e64: mov r8, r9
    r8 = v9498;

    // 0x142aa1e67: add rax, r9
    rax = v9818;

    // 0x142aa1e6e: sub r8, rax
    r8 = v9820;

    // 0x142aa1e7b: add rcx, r8
    rcx = v9842;

    // 0x142aa1e83: sub r8, rcx
    r8 = v9834;

    // 0x142aa1e90: add rdx, r8
    rdx = v9864;

    // 0x142aa1e97: sub r8, rdx
    r8 = v9856;

    // 0x142aa1ea4: add rsi, r8
    rsi = v9886;

    // 0x142aa1eab: sub r8, rsi
    r8 = v9878;

    // 0x142aa1eb8: add rdi, r8
    rdi = v9908;

    // 0x142aa1ebf: sub r8, rdi
    r8 = v9900;

    // 0x142aa1ec2: mov r9, r8
    r9 = v9922;

    // 0x142aa1ecf: add r8, r9
    r8 = v9932;

    // 0x142aa1ed6: mov r9, r10
    r9 = v9494;

    // 0x142aa1ed9: add r9, qword ptr [rbp - 0x90]
    r9 = v3552;

    // 0x142aa1ee0: add r9, rax
    r9 = v9948;

    // 0x142aa1ee3: add r9, rcx
    r9 = v9956;

    // 0x142aa1ee6: add r9, rdx
    r9 = v9964;

    // 0x142aa1ee9: add r9, rsi
    r9 = v9972;

    // 0x142aa1eec: add r9, rdi
    r9 = v9980;

    // 0x142aa1eef: add r9, r8
    r9 = v9988;

    // 0x142aa1f03: mov r12, r14
    r12 = v8779;

    // 0x142aa1f0d: pop rbp
    rbp = v2057;

    // 0x14040d264: mov rsp, r12
    rsp = v10022;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8794;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8515;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8591;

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
    r9 = v8917;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9196;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9280;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9311;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9424;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9459;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9656;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10056;

    // 0x14014ff7b: mov rax, rcx
    rax = v10050;

    // 0x14014ff88: mov r10, rsi
    r10 = v10184;

    // 0x14014ff8b: imul r10, r8
    r10 = t116;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10192;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t117;

    // 0x14014ff96: mov rcx, r10
    rcx = v10192;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t118;

    // 0x14014ff9d: shr rbx, cl
    rbx = t119;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10106;

    // 0x14014ffa3: xor rbx, r10
    rbx = t120;

    // 0x14014ffa6: imul rbx, r8
    rbx = t121;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t122;

    // 0x14014ffb1: or rax, r9
    rax = v10080;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t123;

    // 0x14014ffc9: neg rcx
    rcx = t124;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t125;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t126;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t127;

    // 0x14014fff8: imul rdx, rbx
    rdx = t128;

    // 0x140150003: sub r9, rdx
    r9 = t129;

    // 0x140150006: mov rdx, rax
    rdx = v10248;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t130;
    *(uint8_t*)0x7fff001fee4e = t131;
    *(uint8_t*)0x7fff001fee4d = t132;
    *(uint8_t*)0x7fff001fee4c = t133;
    *(uint8_t*)0x7fff001fee4b = t134;
    *(uint8_t*)0x7fff001fee4a = t135;
    *(uint8_t*)0x7fff001fee49 = t136;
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
    *(uint8_t*)0x7fff001fee77 = t137;
    *(uint8_t*)0x7fff001fee76 = t138;
    *(uint8_t*)0x7fff001fee75 = t139;
    *(uint8_t*)0x7fff001fee74 = t140;
    *(uint8_t*)0x7fff001fee73 = t141;
    *(uint8_t*)0x7fff001fee72 = t142;
    *(uint8_t*)0x7fff001fee71 = t143;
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
    *(uint8_t*)0x7fff001fee97 = t144;
    *(uint8_t*)0x7fff001fee96 = t145;
    *(uint8_t*)0x7fff001fee95 = t146;
    *(uint8_t*)0x7fff001fee94 = t147;
    *(uint8_t*)0x7fff001fee93 = t148;
    *(uint8_t*)0x7fff001fee92 = t149;
    *(uint8_t*)0x7fff001fee91 = t150;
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
    *(uint8_t*)0x7fff001feecf = t151;
    *(uint8_t*)0x7fff001feece = t152;
    *(uint8_t*)0x7fff001feecd = t153;
    *(uint8_t*)0x7fff001feecc = t154;
    *(uint8_t*)0x7fff001feecb = t155;
    *(uint8_t*)0x7fff001feeca = t156;
    *(uint8_t*)0x7fff001feec9 = t157;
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
    *(uint8_t*)0x7fff001fee27 = t158;
    *(uint8_t*)0x7fff001fee26 = t159;
    *(uint8_t*)0x7fff001fee25 = t160;
    *(uint8_t*)0x7fff001fee24 = t161;
    *(uint8_t*)0x7fff001fee23 = t162;
    *(uint8_t*)0x7fff001fee22 = t163;
    *(uint8_t*)0x7fff001fee21 = t164;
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
    *(uint8_t*)0x7fff001fef2f = t165;
    *(uint8_t*)0x7fff001fef2e = t166;
    *(uint8_t*)0x7fff001fef2d = t167;
    *(uint8_t*)0x7fff001fef2c = t168;
    *(uint8_t*)0x7fff001fef2b = t169;
    *(uint8_t*)0x7fff001fef2a = t170;
    *(uint8_t*)0x7fff001fef29 = t171;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t172;
    *(uint8_t*)0x7fff001fef3e = t173;
    *(uint8_t*)0x7fff001fef3d = t174;
    *(uint8_t*)0x7fff001fef3c = t175;
    *(uint8_t*)0x7fff001fef3b = t176;
    *(uint8_t*)0x7fff001fef3a = t177;
    *(uint8_t*)0x7fff001fef39 = t178;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t179;
    *(uint8_t*)0x7fff001fef46 = t180;
    *(uint8_t*)0x7fff001fef45 = t181;
    *(uint8_t*)0x7fff001fef44 = t182;
    *(uint8_t*)0x7fff001fef43 = t183;
    *(uint8_t*)0x7fff001fef42 = t184;
    *(uint8_t*)0x7fff001fef41 = t185;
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
    *(uint8_t*)0x7fff001fef67 = t186;
    *(uint8_t*)0x7fff001fef66 = t187;
    *(uint8_t*)0x7fff001fef65 = t188;
    *(uint8_t*)0x7fff001fef64 = t189;
    *(uint8_t*)0x7fff001fef63 = t190;
    *(uint8_t*)0x7fff001fef62 = t191;
    *(uint8_t*)0x7fff001fef61 = t192;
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
    *(uint8_t*)0x7fff001fef97 = t193;
    *(uint8_t*)0x7fff001fef96 = t194;
    *(uint8_t*)0x7fff001fef95 = t195;
    *(uint8_t*)0x7fff001fef94 = t196;
    *(uint8_t*)0x7fff001fef93 = t197;
    *(uint8_t*)0x7fff001fef92 = t198;
    *(uint8_t*)0x7fff001fef91 = t199;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t200;
    *(uint8_t*)0x7fff001fef9e = t201;
    *(uint8_t*)0x7fff001fef9d = t202;
    *(uint8_t*)0x7fff001fef9c = t203;
    *(uint8_t*)0x7fff001fef9b = t204;
    *(uint8_t*)0x7fff001fef9a = t205;
    *(uint8_t*)0x7fff001fef99 = t206;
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
    *(uint8_t*)0x7fff001fefb7 = t207;
    *(uint8_t*)0x7fff001fefb6 = t208;
    *(uint8_t*)0x7fff001fefb5 = t209;
    *(uint8_t*)0x7fff001fefb4 = t210;
    *(uint8_t*)0x7fff001fefb3 = t211;
    *(uint8_t*)0x7fff001fefb2 = t212;
    *(uint8_t*)0x7fff001fefb1 = t213;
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

    // 0x140481d0a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b3ad78: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b3ad89: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142aa078e: push rbp
    *(uint8_t*)0x7fff001fee37 = t186;
    *(uint8_t*)0x7fff001fee36 = t187;
    *(uint8_t*)0x7fff001fee35 = t188;
    *(uint8_t*)0x7fff001fee34 = t189;
    *(uint8_t*)0x7fff001fee33 = t190;
    *(uint8_t*)0x7fff001fee32 = t191;
    *(uint8_t*)0x7fff001fee31 = t192;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142aa07be: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2800;

    // 0x142aa07c7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2794;

    // 0x142aa07d1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x142aa07df: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x142aa07f7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2853;

    // 0x142aa0809: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf404337ec4a0ff5b;

    // 0x142aa081c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf404337ec4a0ff5c;

    // 0x142aa0823: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2932;

    // 0x142aa0831: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2947;

    // 0x142aa084b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x67bc66e83048fda4;

    // 0x142aa0852: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3003;

    // 0x142aa0863: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x55;
    *(uint8_t*)0x7fff001fedde = 0x50;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x14;
    *(uint8_t*)0x7fff001fedda = 0x1;
    *(uint8_t*)0x7fff001fedd9 = 0xa3;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x142aa0906: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3064;

    // 0x142aa0942: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x98;
    *(uint8_t*)0x7fff001fed4e = 0xe9;
    *(uint8_t*)0x7fff001fed4d = 0x29;
    *(uint8_t*)0x7fff001fed4c = 0x8b;
    *(uint8_t*)0x7fff001fed4b = 0x5f;
    *(uint8_t*)0x7fff001fed4a = 0x33;
    *(uint8_t*)0x7fff001fed49 = 0x5a;
    *(uint64_t*)0x7fff001fed48 = v3198;

    // 0x142aa099b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd30e329fca69dfef;

    // 0x142aa09eb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xcf;
    *(uint8_t*)0x7fff001fed7e = 0xcd;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0xb1;
    *(uint8_t*)0x7fff001fed7b = 0x99;
    *(uint8_t*)0x7fff001fed7a = 0x2a;
    *(uint8_t*)0x7fff001fed79 = 0x96;
    *(uint64_t*)0x7fff001fed78 = v3487;

    // 0x142aa09f7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t214;
    *(uint8_t*)0x7fff001fede6 = t215;
    *(uint8_t*)0x7fff001fede5 = t216;
    *(uint8_t*)0x7fff001fede4 = t217;
    *(uint8_t*)0x7fff001fede3 = t218;
    *(uint8_t*)0x7fff001fede2 = t219;
    *(uint8_t*)0x7fff001fede1 = t220;
    *(uint64_t*)0x7fff001fede0 = v3500;

    // 0x142aa0a00: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t221;
    *(uint8_t*)0x7fff001fedb6 = t222;
    *(uint8_t*)0x7fff001fedb5 = t223;
    *(uint8_t*)0x7fff001fedb4 = t224;
    *(uint8_t*)0x7fff001fedb3 = t225;
    *(uint8_t*)0x7fff001fedb2 = t226;
    *(uint8_t*)0x7fff001fedb1 = t227;
    *(uint64_t*)0x7fff001fedb0 = v3513;

    // 0x142aa0a09: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3526;

    // 0x142aa0a12: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t228;
    *(uint8_t*)0x7fff001fed3e = t229;
    *(uint8_t*)0x7fff001fed3d = t230;
    *(uint8_t*)0x7fff001fed3c = t231;
    *(uint8_t*)0x7fff001fed3b = t232;
    *(uint8_t*)0x7fff001fed3a = t233;
    *(uint8_t*)0x7fff001fed39 = t234;
    *(uint64_t*)0x7fff001fed38 = v3539;

    // 0x142aa0a21: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3552;

    // 0x142aa0a30: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t235;
    *(uint8_t*)0x7fff001fed36 = t236;
    *(uint8_t*)0x7fff001fed35 = t237;
    *(uint8_t*)0x7fff001fed34 = t238;
    *(uint8_t*)0x7fff001fed33 = t239;
    *(uint8_t*)0x7fff001fed32 = t240;
    *(uint8_t*)0x7fff001fed31 = t241;
    *(uint64_t*)0x7fff001fed30 = v3565;

    // 0x142aa0a3f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3578;

    // 0x142aa0a4e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t242;
    *(uint8_t*)0x7fff001fed46 = t243;
    *(uint8_t*)0x7fff001fed45 = t244;
    *(uint8_t*)0x7fff001fed44 = t245;
    *(uint8_t*)0x7fff001fed43 = t246;
    *(uint8_t*)0x7fff001fed42 = t247;
    *(uint8_t*)0x7fff001fed41 = t248;
    *(uint64_t*)0x7fff001fed40 = v3591;

    // 0x142aa0a5d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3604;

    // 0x142aa0a6c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t249;
    *(uint8_t*)0x7fff001fed0e = t250;
    *(uint8_t*)0x7fff001fed0d = t251;
    *(uint8_t*)0x7fff001fed0c = t252;
    *(uint8_t*)0x7fff001fed0b = t253;
    *(uint8_t*)0x7fff001fed0a = t254;
    *(uint8_t*)0x7fff001fed09 = t255;
    *(uint64_t*)0x7fff001fed08 = v3617;

    // 0x142aa0a7b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t256;
    *(uint8_t*)0x7fff001fed96 = t257;
    *(uint8_t*)0x7fff001fed95 = t258;
    *(uint8_t*)0x7fff001fed94 = t259;
    *(uint8_t*)0x7fff001fed93 = t260;
    *(uint8_t*)0x7fff001fed92 = t261;
    *(uint8_t*)0x7fff001fed91 = t262;
    *(uint64_t*)0x7fff001fed90 = v3630;

    // 0x142aa0a8a: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t263;
    *(uint8_t*)0x7fff001fed06 = t264;
    *(uint8_t*)0x7fff001fed05 = t265;
    *(uint8_t*)0x7fff001fed04 = t266;
    *(uint8_t*)0x7fff001fed03 = t267;
    *(uint8_t*)0x7fff001fed02 = t268;
    *(uint8_t*)0x7fff001fed01 = t269;
    *(uint64_t*)0x7fff001fed00 = v3643;

    // 0x142aa0a9f: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3658;

    // 0x142aa0b3b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3829;

    // 0x142aa0c2d: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3889;

    // 0x142aa0c3e: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3405;

    // 0x142aa0ca4: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x142aa0cb1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4217;

    // 0x142aa0cc5: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa0cf0: cmp bx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa0cfa: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa0d31: cmp r14w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa0d43: mov qword ptr [r15 + rsi], rcx
    *(uint64_t*)0x7fff001fed60 = v4491;

    // 0x142aa0d50: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa0e51: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4650;

    // 0x142aa0eb9: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v4906;

    // 0x142aa0ef1: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4979;

    // 0x142aa0f39: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe590f056cb4f19e7;

    // 0x142aa0f94: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5207;

    // 0x142aa0fe9: mov qword ptr [rdx + r12], r8
    *(uint64_t*)0x7fff001fed60 = v5207;

    // 0x142aa1035: mov dword ptr [rcx + r12], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x142aa10e0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5566;

    // 0x142aa10fd: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc080d2abcec7c935;

    // 0x142aa1104: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5605;

    // 0x142aa1117: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc080d2abcec7c936;

    // 0x142aa1141: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5637;

    // 0x142aa11d0: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x142aa1215: mov word ptr [rdx + rcx], ax
    *(uint8_t*)0x7fff001fed61 = 0xb;
    *(uint16_t*)0x7fff001fed60 = 0xbc0;

    // 0x142aa136b: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6267;

    // 0x142aa1472: mov ecx, esi
    *(bytes<0>*)<sym> = t270;

    // 0x142aa14a0: mov ecx, esi
    *(bytes<0>*)<sym> = t271;

    // 0x142aa14d9: mov ecx, esi
    *(bytes<0>*)<sym> = t272;

    // 0x142aa150c: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6666;

    // 0x142aa151d: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6851;

    // 0x142aa1548: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v6895;

    // 0x142aa156e: mov ecx, esi
    *(bytes<0>*)<sym> = t273;

    // 0x142aa158d: cmp r14, rcx
    *(bytes<0>*)<sym> = t274;

    // 0x142aa15a4: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7007;

    // 0x142aa15cb: mov ecx, esi
    *(bytes<0>*)<sym> = t275;

    // 0x142aa1619: mov ecx, esi
    *(bytes<0>*)<sym> = t276;

    // 0x142aa164b: mov ecx, esi
    *(bytes<0>*)<sym> = t277;

    // 0x142aa168d: mov ecx, esi
    *(bytes<0>*)<sym> = t278;

    // 0x142aa16d0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7372;

    // 0x142aa1704: mov ecx, esi
    *(bytes<0>*)<sym> = t279;

    // 0x142aa1722: cmp r13, rcx
    *(bytes<0>*)<sym> = t280;

    // 0x142aa174f: mov ecx, esi
    *(bytes<0>*)<sym> = t281;

    // 0x142aa175a: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7538;

    // 0x142aa1768: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t282;
    *(uint8_t*)0x7fff001fedfe = t283;
    *(uint8_t*)0x7fff001fedfd = t284;
    *(uint8_t*)0x7fff001fedfc = t285;
    *(uint8_t*)0x7fff001fedfb = t286;
    *(uint8_t*)0x7fff001fedfa = t287;
    *(uint8_t*)0x7fff001fedf9 = t288;
    *(uint64_t*)0x7fff001fedf8 = v7567;

    // 0x142aa17a6: mov ecx, r12d
    *(bytes<0>*)<sym> = t289;

    // 0x142aa17d6: mov ecx, r12d
    *(bytes<0>*)<sym> = t289;

    // 0x142aa1816: mov ecx, r12d
    *(bytes<0>*)<sym> = t289;

    // 0x142aa185c: mov ecx, r12d
    *(bytes<0>*)<sym> = t289;

    // 0x142aa18ca: mov ecx, r12d
    *(bytes<0>*)<sym> = t289;

    // 0x142aa18f0: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x6e;
    *(uint8_t*)0x7fff001fedbe = 0x31;
    *(uint8_t*)0x7fff001fedbd = 0xf8;
    *(uint8_t*)0x7fff001fedbc = 0xce;
    *(uint8_t*)0x7fff001fedbb = 0xeb;
    *(uint8_t*)0x7fff001fedba = 0x52;
    *(uint8_t*)0x7fff001fedb9 = 0xbc;
    *(uint64_t*)0x7fff001fedb8 = v8010;

    // 0x142aa1959: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0xa5;
    *(uint8_t*)0x7fff001fee2e = 0x51;
    *(uint8_t*)0x7fff001fee2d = 0xba;
    *(uint8_t*)0x7fff001fee2c = 0xe9;
    *(uint8_t*)0x7fff001fee2b = 0x5a;
    *(uint8_t*)0x7fff001fee2a = 0xf1;
    *(uint8_t*)0x7fff001fee29 = 0x2a;
    *(uint64_t*)0x7fff001fee28 = v8162;

    // 0x142aa19cf: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8324;

    // 0x142aa1a0c: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8411;

    // 0x142aa1a2b: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8056;

    // 0x142aa1a35: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8132;

    // 0x142aa1a74: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8562;

    // 0x142aa1ab0: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa1ab8: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x142aa1adf: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa1ae5: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aa1af2: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x142aa1b00: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = 0xa5;
    *(uint8_t*)0x7fff001fee46 = 0x51;
    *(uint8_t*)0x7fff001fee45 = 0xba;
    *(uint8_t*)0x7fff001fee44 = 0xe9;
    *(uint8_t*)0x7fff001fee43 = 0x5a;
    *(uint8_t*)0x7fff001fee42 = 0xf1;
    *(uint8_t*)0x7fff001fee41 = 0x2a;
    *(uint64_t*)0x7fff001fee40 = v8781;

    // 0x142aa1b07: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8794;

    // 0x142aa1b0b: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t290;
    *(uint8_t*)0x7fff001fee76 = t291;
    *(uint8_t*)0x7fff001fee75 = t292;
    *(uint8_t*)0x7fff001fee74 = t293;
    *(uint8_t*)0x7fff001fee73 = t294;
    *(uint8_t*)0x7fff001fee72 = t295;
    *(uint8_t*)0x7fff001fee71 = t296;
    *(uint64_t*)0x7fff001fee70 = v8515;

    // 0x142aa1b0f: mov qword ptr [r14 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0xff;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0xff;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xff;
    *(uint64_t*)0x7fff001fee90 = v8591;

    // 0x142aa1b1a: test edi, 0x1ff80001
    *(bytes<0>*)<sym> = 0x1ff80001;

    // 0x142aa1b51: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8917;

    // 0x142aa1c31: mov qword ptr [r14 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9196;

    // 0x142aa1c8b: mov qword ptr [r14 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9280;

    // 0x142aa1cb5: mov qword ptr [r14 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9311;

    // 0x142aa1d06: mov qword ptr [r14 + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v9424;

    // 0x142aa1d25: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9459;

    // 0x142aa1dcb: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9656;

    // 0x142aa1e53: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9799;

    // 0x14040d267: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x14040d26c;

    // 0x14040d274: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xd2;
    *(uint64_t*)0x7fff001feff8 = 0x14040d278;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0xff;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0xff;
    *(uint8_t*)0x7fff001feff2 = 0xff;
    *(uint8_t*)0x7fff001feff1 = 0xff;
    *(uint64_t*)0x7fff001feff0 = v10062;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t297;
    *(uint8_t*)0x7fff001fefee = t298;
    *(uint8_t*)0x7fff001fefed = t299;
    *(uint8_t*)0x7fff001fefec = t300;
    *(uint8_t*)0x7fff001fefeb = t301;
    *(uint8_t*)0x7fff001fefea = t302;
    *(uint8_t*)0x7fff001fefe9 = t303;
    *(uint64_t*)0x7fff001fefe8 = v10070;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v10102;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v10100;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25932: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
