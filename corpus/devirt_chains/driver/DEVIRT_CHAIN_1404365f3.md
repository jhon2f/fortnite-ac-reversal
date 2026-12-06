# Devirtualized pseudocode — chain driver_1404365f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404365f3` |
| seed | `0x3697be5a9c69bde5` |
| insns_emulated | `4000` |
| expected_insns | `5250` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1417fcff0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3718 |
| raw mem_writes | 2135 |
| stmts after lifting | 5853 |
| constant-only writes before fold | 4287 |
| constant-only writes after fold  | 4287 |
| byte-stores coalesced | 207 |
| stmts killed by DCE | 2914 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xb8feb67c8a0450d9
   rcx = 0xb
   rdx = 0x275995dbb3b27359
   r12 = 0xffffffffffffffff
   r13 = 0x0
   rsp = 0x7fff001fea20
   rip = 0x1417fcff4
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2964)
    t2 = (v2966 + v2957)
    t3 = (v3031 + v2974)
    t4 = (v3606 - v3623)
    t5 = (v3648 + v3640)
    t6 = (v3623 + v3596)
    t7 = (v4378 * v4376)
    t8 = (v4731 * v4729)
    t9 = (v11975 ^ v11971)
   t10 = (v11977 * v11971)
   t11 = (v11988 >> 0x3c)
   t12 = (v11997 >> 0x20)
   t13 = (v11999 >> (zext<64>(extract<7:0>(v11990)) & 0x3f))
   t14 = (v12006 ^ v11984)
   t15 = (v12042 * v11971)
   t16 = (v12055 ^ v12053)
   t17 = (v12059 * v12053)
   t18 = (v12070 >> 0x3c)
   t19 = (v12079 >> 0x20)
   t20 = (v12081 >> (zext<64>(extract<7:0>(v12072)) & 0x3f))
   t21 = (v12088 ^ v12066)
   t22 = (v12095 * v12053)
   t23 = (v12049 ^ v12102)
   t24 = concat(0x0, ((v12134 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v12138)
   t26 = (v12150 ^ v12148)
   t27 = (v12152 * v12148)
   t28 = (v12163 >> 0x3c)
   t29 = (v12172 >> 0x20)
   t30 = (v12174 >> (zext<64>(extract<7:0>(v12165)) & 0x3f))
   t31 = (v12181 ^ v12159)
   t32 = (v12188 * v12148)
   t33 = (v12195 ^ v12102)
   t34 = concat(0x0, ((v12230 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v12234)
   t36 = (v12246 ^ v12244)
   t37 = (v12248 * v12244)
   t38 = (v12259 >> 0x3c)
   t39 = (v12268 >> 0x20)
   t40 = (v12270 >> (zext<64>(extract<7:0>(v12261)) & 0x3f))
   t41 = (v12277 ^ v12255)
   t42 = (v12284 * v12244)
   t43 = (v12291 ^ v12102)
   t44 = concat(0x0, ((v12310 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v12325)
   t46 = (v12355 ^ v12353)
   t47 = (v12357 * v12353)
   t48 = (v12368 >> 0x3c)
   t49 = (v12377 >> 0x20)
   t50 = (v12379 >> (zext<64>(extract<7:0>(v12370)) & 0x3f))
   t51 = (v12386 ^ v12364)
   t52 = (v12393 * v12353)
   t53 = (v12400 ^ v12102)
   t54 = (v12404 - v5724)
   t55 = (v12447 + v12439)
   t56 = (v12530 * v12532)
   t57 = (v12540 * v12532)
   t58 = (v12547 - v12553)
   t59 = (v12534 + v12553)
   t60 = (v12613 - v12553)
   t61 = concat(extract<63:8>(v12235), 0x1)
   t62 = concat(extract<63:8>(v12235), 0x4)
   t63 = concat(extract<63:8>(v12235), 0x7)
   t64 = concat(extract<63:8>(v12235), 0x10)
   t65 = concat(extract<63:8>(v12235), 0x1f)
   t66 = concat(extract<63:8>(v12235), 0x40)
   t67 = (v15361 + v15365)
   t68 = (v15352 + v15365)
   t69 = zext<?>(v21173)
   t70 = concat(extract<63:8>(v21174), 0x0)
   t71 = zext<?>(v21183)
   t72 = concat(extract<63:8>(v21184), 0x0)
   t73 = (v21321 * v21295)
   t74 = (v21355 * v21295)
   t75 = extract<63:56>(v2048)
   t76 = extract<55:48>(v2048)
   t77 = extract<47:40>(v2048)
   t78 = extract<39:32>(v2048)
   t79 = extract<31:24>(v2048)
   t80 = extract<23:16>(v2048)
   t81 = extract<15:8>(v2048)
   t82 = extract<63:56>(v2050)
   t83 = extract<55:48>(v2050)
   t84 = extract<47:40>(v2050)
   t85 = extract<39:32>(v2050)
   t86 = extract<31:24>(v2050)
   t87 = extract<23:16>(v2050)
   t88 = extract<15:8>(v2050)
   t89 = extract<63:56>(v2054)
   t90 = extract<55:48>(v2054)
   t91 = extract<47:40>(v2054)
   t92 = extract<39:32>(v2054)
   t93 = extract<31:24>(v2054)
   t94 = extract<23:16>(v2054)
   t95 = extract<15:8>(v2054)
   t96 = extract<63:56>(v2058)
   t97 = extract<55:48>(v2058)
   t98 = extract<47:40>(v2058)
   t99 = extract<39:32>(v2058)
  t100 = extract<31:24>(v2058)
  t101 = extract<23:16>(v2058)
  t102 = extract<15:8>(v2058)
  t103 = extract<63:56>(v2056)
  t104 = extract<55:48>(v2056)
  t105 = extract<47:40>(v2056)
  t106 = extract<39:32>(v2056)
  t107 = extract<31:24>(v2056)
  t108 = extract<23:16>(v2056)
  t109 = extract<15:8>(v2056)
  t110 = extract<63:56>(v2051)
  t111 = extract<55:48>(v2051)
  t112 = extract<47:40>(v2051)
  t113 = extract<39:32>(v2051)
  t114 = extract<31:24>(v2051)
  t115 = extract<23:16>(v2051)
  t116 = extract<15:8>(v2051)
  t117 = extract<63:56>(v2053)
  t118 = extract<55:48>(v2053)
  t119 = extract<47:40>(v2053)
  t120 = extract<39:32>(v2053)
  t121 = extract<31:24>(v2053)
  t122 = extract<23:16>(v2053)
  t123 = extract<15:8>(v2053)
  t124 = extract<63:56>(v2055)
  t125 = extract<55:48>(v2055)
  t126 = extract<47:40>(v2055)
  t127 = extract<39:32>(v2055)
  t128 = extract<31:24>(v2055)
  t129 = extract<23:16>(v2055)
  t130 = extract<15:8>(v2055)
  t131 = extract<63:56>(v2057)
  t132 = extract<55:48>(v2057)
  t133 = extract<47:40>(v2057)
  t134 = extract<39:32>(v2057)
  t135 = extract<31:24>(v2057)
  t136 = extract<23:16>(v2057)
  t137 = extract<15:8>(v2057)
  t138 = extract<63:56>(v2403)
  t139 = extract<55:48>(v2403)
  t140 = extract<47:40>(v2403)
  t141 = extract<39:32>(v2403)
  t142 = extract<31:24>(v2403)
  t143 = extract<23:16>(v2403)
  t144 = extract<15:8>(v2403)
  t145 = extract<63:56>(v2059)
  t146 = extract<55:48>(v2059)
  t147 = extract<47:40>(v2059)
  t148 = extract<39:32>(v2059)
  t149 = extract<31:24>(v2059)
  t150 = extract<23:16>(v2059)
  t151 = extract<15:8>(v2059)
  t152 = extract<63:56>(v2049)
  t153 = extract<55:48>(v2049)
  t154 = extract<47:40>(v2049)
  t155 = extract<39:32>(v2049)
  t156 = extract<31:24>(v2049)
  t157 = extract<23:16>(v2049)
  t158 = extract<15:8>(v2049)
  t159 = extract<63:56>(v2807)
  t160 = extract<55:48>(v2807)
  t161 = extract<47:40>(v2807)
  t162 = extract<39:32>(v2807)
  t163 = extract<31:24>(v2807)
  t164 = extract<23:16>(v2807)
  t165 = extract<15:8>(v2807)
  t166 = extract<63:56>(v3317)
  t167 = extract<55:48>(v3317)
  t168 = extract<47:40>(v3317)
  t169 = extract<39:32>(v3317)
  t170 = extract<31:24>(v3317)
  t171 = extract<23:16>(v3317)
  t172 = extract<15:8>(v3317)
  t173 = extract<63:56>(v3356)
  t174 = extract<55:48>(v3356)
  t175 = extract<47:40>(v3356)
  t176 = extract<39:32>(v3356)
  t177 = extract<31:24>(v3356)
  t178 = extract<23:16>(v3356)
  t179 = extract<15:8>(v3356)
  t180 = extract<63:56>(v3369)
  t181 = extract<55:48>(v3369)
  t182 = extract<47:40>(v3369)
  t183 = extract<39:32>(v3369)
  t184 = extract<31:24>(v3369)
  t185 = extract<23:16>(v3369)
  t186 = extract<15:8>(v3369)
  t187 = extract<63:56>(v3408)
  t188 = extract<55:48>(v3408)
  t189 = extract<47:40>(v3408)
  t190 = extract<39:32>(v3408)
  t191 = extract<31:24>(v3408)
  t192 = extract<23:16>(v3408)
  t193 = extract<15:8>(v3408)
  t194 = extract<63:56>(v3423)
  t195 = extract<55:48>(v3423)
  t196 = extract<47:40>(v3423)
  t197 = extract<39:32>(v3423)
  t198 = extract<31:24>(v3423)
  t199 = extract<23:16>(v3423)
  t200 = extract<15:8>(v3423)
  t201 = extract<63:56>(v3449)
  t202 = extract<55:48>(v3449)
  t203 = extract<47:40>(v3449)
  t204 = extract<39:32>(v3449)
  t205 = extract<31:24>(v3449)
  t206 = extract<23:16>(v3449)
  t207 = extract<15:8>(v3449)
  t208 = extract<63:56>(v3488)
  t209 = extract<55:48>(v3488)
  t210 = extract<47:40>(v3488)
  t211 = extract<39:32>(v3488)
  t212 = extract<31:24>(v3488)
  t213 = extract<23:16>(v3488)
  t214 = extract<15:8>(v3488)
  t215 = extract<63:56>(v4386)
  t216 = extract<55:48>(v4386)
  t217 = extract<47:40>(v4386)
  t218 = extract<39:32>(v4386)
  t219 = extract<31:24>(v4386)
  t220 = extract<23:16>(v4386)
  t221 = extract<15:8>(v4386)
  t222 = extract<63:56>(v4733)
  t223 = extract<55:48>(v4733)
  t224 = extract<47:40>(v4733)
  t225 = extract<39:32>(v4733)
  t226 = extract<31:24>(v4733)
  t227 = extract<23:16>(v4733)
  t228 = extract<15:8>(v4733)
  t229 = extract<63:56>(v4748)
  t230 = extract<55:48>(v4748)
  t231 = extract<47:40>(v4748)
  t232 = extract<39:32>(v4748)
  t233 = extract<31:24>(v4748)
  t234 = extract<23:16>(v4748)
  t235 = extract<15:8>(v4748)
  t236 = (v12112 - v12119)
  t237 = extract<31:0>(v12136)
  t238 = ((v12134 == 1) ? 0x1 : 0x0)
  t239 = (v12208 - v12215)
  t240 = extract<31:0>(v12232)
  t241 = ((v12230 == 1) ? 0x1 : 0x0)
  t242 = (v12295 - v12302)
  t243 = ((v12310 == 1) ? 0x1 : 0x0)
  t244 = extract<31:0>(v12314)
  t245 = (v12234 & extract<31:0>(v12314))
  t246 = extract<63:56>(v12732)
  t247 = extract<55:48>(v12732)
  t248 = extract<47:40>(v12732)
  t249 = extract<39:32>(v12732)
  t250 = extract<31:24>(v12732)
  t251 = extract<23:16>(v12732)
  t252 = extract<15:8>(v12732)
  t253 = extract<63:56>(v15407)
  t254 = extract<55:48>(v15407)
  t255 = extract<47:40>(v15407)
  t256 = extract<39:32>(v15407)
  t257 = extract<31:24>(v15407)
  t258 = extract<23:16>(v15407)
  t259 = extract<15:8>(v15407)
  t260 = extract<63:56>(v21432)
  t261 = extract<55:48>(v21432)
  t262 = extract<47:40>(v21432)
  t263 = extract<39:32>(v21432)
  t264 = extract<31:24>(v21432)
  t265 = extract<23:16>(v21432)
  t266 = extract<15:8>(v21432)
  t267 = extract<63:56>(v21578)
  t268 = extract<55:48>(v21578)
  t269 = extract<47:40>(v21578)
  t270 = extract<39:32>(v21578)
  t271 = extract<31:24>(v21578)
  t272 = extract<23:16>(v21578)
  t273 = extract<15:8>(v21578)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14135d94e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417f9080: mov rbp, rsp
    rbp = v2770;

    // 0x1417f9083: sub rsp, 0x410
    rsp = 0x7fff001fea20;

    // 0x1417f908a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1417f9099: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1417f90a1: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1417f90b0: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1417f90e5: mov r13, rdi
    r13 = v2869;

    // 0x1417f9116: lea r10, [r9 + rcx]
    r10 = v2792;

    // 0x1417f912e: mov rax, r10
    rax = v2923;

    // 0x1417f914b: sub rdx, rcx
    rdx = t1;

    // 0x1417f914e: add rdx, rax
    rdx = t2;

    // 0x1417f9163: mov r11, r15
    r11 = v2984;

    // 0x1417f9166: xor r11, r9
    r11 = v2991;

    // 0x1417f916d: mov rcx, r11
    rcx = v3002;

    // 0x1417f9174: mov rax, r11
    rax = v3002;

    // 0x1417f9188: add r14, rdx
    r14 = t3;

    // 0x1417f919c: mov r11, r15
    r11 = v2984;

    // 0x1417f919f: xor r11, rdx
    r11 = v3052;

    // 0x1417f91a6: mov rcx, r11
    rcx = v3063;

    // 0x1417f91ad: mov rsi, r11
    rsi = v3063;

    // 0x1417f91c5: mov r9, rsi
    r9 = v3099;

    // 0x1417f91c8: mov rsi, r12
    rsi = v2673;

    // 0x1417f91dd: mov rdi, rcx
    rdi = v3134;

    // 0x1417f91f1: mov rdx, r15
    rdx = v2984;

    // 0x1417f91f8: xor rdx, rax
    rdx = v3149;

    // 0x1417f91ff: mov rcx, rdx
    rcx = v3171;

    // 0x1417f9206: mov r11, rdx
    r11 = v3171;

    // 0x1417f9244: xor r15, rdx
    r15 = v3255;

    // 0x1417f924b: mov rcx, r15
    rcx = v3264;

    // 0x1417f9252: mov rax, r15
    rax = v3264;

    // 0x1417f9263: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x1417f926d: mov rcx, qword ptr [rsi + 8]
    rcx = v2048;

    // 0x1417f928b: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2050;

    // 0x1417f9296: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2054;

    // 0x1417f92b7: mov rcx, qword ptr [rsi + 0x88]
    rcx = v2058;

    // 0x1417f92c5: mov r13, qword ptr [rsi + 0xa8]
    r13 = v2315;

    // 0x1417f92cc: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x1417f92e8: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x1417f9312: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x1417f9343: movdqu xmm0, xmmword ptr [rbx + rsi]
    zmm0 = 0x0;

    // 0x1417f9367: mov r9, rdi
    r9 = v3567;

    // 0x1417f937d: mov rdi, r8
    rdi = v2820;

    // 0x1417f9395: imul r14, rax
    r14 = v3033;

    // 0x1417f9399: mov rbx, rax
    rbx = v3616;

    // 0x1417f93a3: sub r10, r14
    r10 = t4;

    // 0x1417f93b0: add rax, r10
    rax = t5;

    // 0x1417f93b3: add r14, r11
    r14 = t6;

    // 0x1417f93b6: mov r8, qword ptr [rbp - 0x40]
    r8 = v2869;

    // 0x1417f93f5: add r15, rcx
    r15 = v3746;

    // 0x1417f9405: mov rcx, r13
    rcx = v3421;

    // 0x1417f941b: or r9, r12
    r9 = v3127;

    // 0x1417f942c: mov r14, r10
    r14 = v3672;

    // 0x1417f942f: xor r14, rdi
    r14 = v3817;

    // 0x1417f9436: mov rcx, r14
    rcx = v3828;

    // 0x1417f943d: mov r8, r14
    r8 = v3828;

    // 0x1417f9454: mov rax, r10
    rax = v3672;

    // 0x1417f9457: xor rax, r12
    rax = v3864;

    // 0x1417f945e: mov rcx, rax
    rcx = v3875;

    // 0x1417f9465: mov r14, rax
    r14 = v3875;

    // 0x1417f9487: mov rdi, r10
    rdi = v3672;

    // 0x1417f948a: mov rax, r10
    rax = v3672;

    // 0x1417f9491: xor rdi, rdx
    rdi = v3926;

    // 0x1417f9498: mov rcx, rdi
    rcx = v3950;

    // 0x1417f949f: mov r12, rdi
    r12 = v3950;

    // 0x1417f94cd: imul r13, rbx
    r13 = v3791;

    // 0x1417f94d1: mov r10, r11
    r10 = v3596;

    // 0x1417f94e4: mov r9, qword ptr [rbp - 0x40]
    r9 = v2869;

    // 0x1417f94fa: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3587;

    // 0x1417f9501: mov r11, qword ptr [rbp - 0x58]
    r11 = v3421;

    // 0x1417f9529: mov rdx, rax
    rdx = v3930;

    // 0x1417f952c: xor rdx, rdi
    rdx = v4111;

    // 0x1417f9533: mov rcx, rdx
    rcx = v4122;

    // 0x1417f953a: mov rax, rdx
    rax = v4122;

    // 0x1417f9563: mov rax, qword ptr [rbp - 0x80]
    rax = v3799;

    // 0x1417f9567: or rax, qword ptr [rbp - 0x60]
    rax = v3231;

    // 0x1417f957c: mov rax, qword ptr [rbp - 0x30]
    rax = v4049;

    // 0x1417f959a: or rcx, rax
    rcx = v4229;

    // 0x1417f95a5: mov r8, qword ptr [rbp - 0x20]
    r8 = v3705;

    // 0x1417f95ac: sub rsi, rax
    rsi = v4257;

    // 0x1417f95b2: add r12, rax
    r12 = v4273;

    // 0x1417f95b9: add r12, rsi
    r12 = v4281;

    // 0x1417f95e1: sub rdx, rsi
    rdx = v4326;

    // 0x1417f95e7: add rax, rsi
    rax = v4342;

    // 0x1417f95ee: mov r15, r9
    r15 = v4047;

    // 0x1417f95f1: add rax, rdx
    rax = v4350;

    // 0x1417f960c: mov rsi, qword ptr [rbp - 0x238]
    rsi = v3488;

    // 0x1417f9613: imul rsi, rdx
    rsi = t7;

    // 0x1417f9621: add rsi, qword ptr [rdx + rax]
    rsi = v4380;

    // 0x1417f9653: sub rax, r10
    rax = v4436;

    // 0x1417f9656: add rdx, r10
    rdx = v4444;

    // 0x1417f965d: add rdx, rax
    rdx = v4460;

    // 0x1417f9674: mov r14, rbx
    r14 = v4066;

    // 0x1417f969c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2984;

    // 0x1417f96a0: xor rsi, rdx
    rsi = v4531;

    // 0x1417f96a7: mov rcx, rsi
    rcx = v4542;

    // 0x1417f96ae: mov rax, rsi
    rax = v4542;

    // 0x1417f96c3: mov rdx, qword ptr [rbp - 0x230]
    rdx = v2805;

    // 0x1417f96ce: add rdx, qword ptr [rbp - 0x28]
    rdx = v3672;

    // 0x1417f96e9: mov r8, rdx
    r8 = v4608;

    // 0x1417f96ec: xor r8, rdi
    r8 = v4615;

    // 0x1417f96f3: mov rcx, r8
    rcx = v4626;

    // 0x1417f96fa: mov rsi, r8
    rsi = v4626;

    // 0x1417f9701: shr rsi, cl
    rsi = v4641;

    // 0x1417f9711: mov r9, rcx
    r9 = v4657;

    // 0x1417f9725: mov rdi, rdx
    rdi = v4608;

    // 0x1417f9728: xor rdi, rax
    rdi = v4678;

    // 0x1417f972f: mov rcx, rdi
    rcx = v4689;

    // 0x1417f9736: mov r8, rdi
    r8 = v4689;

    // 0x1417f9751: mov rax, qword ptr [rbp - 0x78]
    rax = v3317;

    // 0x1417f9755: imul rax, rcx
    rax = t8;

    // 0x1417f975d: add r12, rax
    r12 = v4733;

    // 0x1417f9767: imul r9, qword ptr [rbp - 0x88]
    r9 = v4665;

    // 0x1417f976f: mov r11, r9
    r11 = v4767;

    // 0x1417f9790: mov r8, rdx
    r8 = v4608;

    // 0x1417f9793: xor r8, rax
    r8 = v4793;

    // 0x1417f979a: mov rcx, r8
    rcx = v4804;

    // 0x1417f97a1: mov r9, r8
    r9 = v4804;

    // 0x1417f97d8: mov r8, rdx
    r8 = v4608;

    // 0x1417f97db: xor r8, rdi
    r8 = v4880;

    // 0x1417f97e2: mov rcx, r8
    rcx = v4891;

    // 0x1417f97e9: mov r9, r8
    r9 = v4891;

    // 0x1417f9810: mov r8, rdi
    r8 = v4955;

    // 0x1417f9821: xor rdx, rdi
    rdx = v4963;

    // 0x1417f9828: mov rcx, rdx
    rcx = v4972;

    // 0x1417f982f: mov r9, rdx
    r9 = v4972;

    // 0x1417f983c: mov r10, r8
    r10 = v5001;

    // 0x1417f9854: mov rax, r9
    rax = v5032;

    // 0x1417f985a: mov r12, r11
    r12 = v4771;

    // 0x1417f986e: mov r13, rcx
    r13 = v5075;

    // 0x1417f987b: mov r9, qword ptr [rbp - 0x218]
    r9 = v4214;

    // 0x1417f9882: mov rsi, r9
    rsi = v5087;

    // 0x1417f9885: xor rsi, rax
    rsi = v5085;

    // 0x1417f988c: mov rcx, rsi
    rcx = v5098;

    // 0x1417f9893: mov rdx, rsi
    rdx = v5098;

    // 0x1417f98a7: mov rdi, r9
    rdi = v5087;

    // 0x1417f98aa: mov r11, r9
    r11 = v5087;

    // 0x1417f98ad: xor rdi, r8
    rdi = v5127;

    // 0x1417f98b4: mov rcx, rdi
    rcx = v5140;

    // 0x1417f98bb: mov r9, rdi
    r9 = v5140;

    // 0x1417f990c: mov rsi, r11
    rsi = v5131;

    // 0x1417f990f: xor rsi, rax
    rsi = v5249;

    // 0x1417f9916: mov rcx, rsi
    rcx = v5260;

    // 0x1417f991d: mov rdi, rsi
    rdi = v5260;

    // 0x1417f9950: mov r10, rsi
    r10 = v5344;

    // 0x1417f9961: mov rsi, r11
    rsi = v5131;

    // 0x1417f9964: xor rsi, rax
    rsi = v5359;

    // 0x1417f996b: mov rcx, rsi
    rcx = v5370;

    // 0x1417f9972: mov rdi, rsi
    rdi = v5370;

    // 0x1417f99be: mov rsi, r11
    rsi = v5131;

    // 0x1417f99c1: xor rsi, rax
    rsi = v5474;

    // 0x1417f99c8: mov rcx, rsi
    rcx = v5485;

    // 0x1417f99cf: mov rdi, rsi
    rdi = v5485;

    // 0x1417f99ea: lea r10, [r12 + r13]
    r10 = v5060;

    // 0x1417f99ee: mov rax, rdi
    rax = v5525;

    // 0x1417f99fe: mov r12, qword ptr [rbp - 0x48]
    r12 = v2897;

    // 0x1417f9a02: mov rsi, r12
    rsi = v5557;

    // 0x1417f9a05: xor rsi, rdx
    rsi = v5555;

    // 0x1417f9a0c: mov rcx, rsi
    rcx = v5568;

    // 0x1417f9a13: mov rdi, rsi
    rdi = v5568;

    // 0x1417f9a3b: mov rsi, r12
    rsi = v5557;

    // 0x1417f9a3e: xor rsi, rax
    rsi = v5618;

    // 0x1417f9a45: mov rcx, rsi
    rcx = v5629;

    // 0x1417f9a4c: mov rdx, rsi
    rdx = v5629;

    // 0x1417f9a7c: add r10, r11
    r10 = v5543;

    // 0x1417f9a8c: mov r11, r10
    r11 = v5724;

    // 0x1417f9a9a: mov r8, rcx
    r8 = v5755;

    // 0x1417f9ac3: mov rdi, r12
    rdi = v5557;

    // 0x1417f9ac6: xor rdi, rsi
    rdi = v5798;

    // 0x1417f9acd: mov rcx, rdi
    rcx = v5809;

    // 0x1417f9ad4: mov r9, rdi
    r9 = v5809;

    // 0x1417f9adb: shr r9, cl
    r9 = v5824;

    // 0x1417f9b08: mov r9, r12
    r9 = v5557;

    // 0x1417f9b0b: xor r9, rdi
    r9 = v5882;

    // 0x1417f9b12: mov rcx, r9
    rcx = v5893;

    // 0x1417f9b19: mov r10, r9
    r10 = v5893;

    // 0x1417f9b44: mov r9, rcx
    r9 = v5954;

    // 0x1417f9b51: mov r10, r12
    r10 = v5557;

    // 0x1417f9b54: xor r10, rsi
    r10 = v5963;

    // 0x1417f9b5b: mov rcx, r10
    rcx = v5974;

    // 0x1417f9b62: mov rdi, r10
    rdi = v5974;

    // 0x1417f9b65: mov rbx, r10
    rbx = v5974;

    // 0x1417f9b72: mov r10, r9
    r10 = v6005;

    // 0x1417f9b8a: lea rcx, [r11 + r8]
    rcx = v5742;

    // 0x1417f9b92: mov rax, rdi
    rax = v6036;

    // 0x1417f9baf: mov rax, qword ptr [rbp - 0x220]
    rax = v3514;

    // 0x1417f9bc7: mov r13, rax
    r13 = v6097;

    // 0x1417f9bca: add rdx, rcx
    rdx = v6091;

    // 0x1417f9bd5: add rsi, rdx
    rsi = v6104;

    // 0x1417f9bd8: mov rdx, rax
    rdx = v6097;

    // 0x1417f9be6: mov rax, rsi
    rax = v6116;

    // 0x1417f9be9: mov r9, rsi
    r9 = v6116;

    // 0x1417f9c07: mov rcx, r9
    rcx = v6146;

    // 0x1417f9c21: mov rcx, r9
    rcx = v6146;

    // 0x1417f9c40: mov rcx, r9
    rcx = v6146;

    // 0x1417f9c52: or rax, rcx
    rax = v6301;

    // 0x1417f9c55: mov rcx, r9
    rcx = v6146;

    // 0x1417f9c74: or rax, rcx
    rax = v6335;

    // 0x1417f9c77: mov rcx, r13
    rcx = v6102;

    // 0x1417f9c96: or rax, rcx
    rax = v6378;

    // 0x1417f9c99: mov rcx, r13
    rcx = v6102;

    // 0x1417f9ca0: mov r11, rcx
    r11 = v6403;

    // 0x1417f9ca7: or rcx, rax
    rcx = v6394;

    // 0x1417f9cb4: mov rdx, rcx
    rdx = v6419;

    // 0x1417f9cb7: mov r15, rcx
    r15 = v6419;

    // 0x1417f9cc1: xor rdx, rax
    rdx = v6426;

    // 0x1417f9cc8: mov rcx, rdx
    rcx = v6450;

    // 0x1417f9ccf: mov rsi, rdx
    rsi = v6450;

    // 0x1417f9cdc: mov rdi, rsi
    rdi = v6479;

    // 0x1417f9ce9: mov rsi, r15
    rsi = v6430;

    // 0x1417f9cec: xor rsi, rdx
    rsi = v6488;

    // 0x1417f9cf3: mov rcx, rsi
    rcx = v6499;

    // 0x1417f9cfa: mov r15, rsi
    r15 = v6499;

    // 0x1417f9d16: mov r12, r13
    r12 = v6102;

    // 0x1417f9d2b: mov rax, r9
    rax = v6146;

    // 0x1417f9d58: mov rax, r9
    rax = v6146;

    // 0x1417f9d6f: mov r9, qword ptr [rbp - 0x28]
    r9 = v3672;

    // 0x1417f9d84: mov rcx, rdx
    rcx = v6722;

    // 0x1417f9d87: mov rsi, rdx
    rsi = v6722;

    // 0x1417f9d8e: or r12, rcx
    r12 = v6728;

    // 0x1417f9db5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3587;

    // 0x1417f9dd7: mov r11, r9
    r11 = v6694;

    // 0x1417f9e18: or r12, rax
    r12 = v6943;

    // 0x1417f9e1b: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x1417f9e2b: mov r8, qword ptr [rbp - 0x160]
    r8 = v3475;

    // 0x1417f9e3d: mov rcx, rdx
    rcx = v6998;

    // 0x1417f9e40: mov rsi, rdx
    rsi = v6998;

    // 0x1417f9e51: or r12, rcx
    r12 = v7015;

    // 0x1417f9e91: or r12, rax
    r12 = v7125;

    // 0x1417f9ea7: mov rcx, rsi
    rcx = v7176;

    // 0x1417f9eaa: mov rdi, rsi
    rdi = v7176;

    // 0x1417f9ec5: or r12, rcx
    r12 = v7193;

    // 0x1417f9ecf: mov rcx, r9
    rcx = v6968;

    // 0x1417f9ed6: mov rsi, r8
    rsi = v6979;

    // 0x1417f9f0e: or r12, rax
    r12 = v7312;

    // 0x1417f9f14: mov rdx, r8
    rdx = v6979;

    // 0x1417f9f1c: mov rax, rcx
    rax = v7347;

    // 0x1417f9f1f: mov rdi, rcx
    rdi = v7347;

    // 0x1417f9f3a: or r12, rax
    r12 = v7364;

    // 0x1417f9f7b: or r12, rax
    r12 = v7478;

    // 0x1417f9f7e: mov rax, r12
    rax = v7494;

    // 0x1417f9f8b: xor rax, r8
    rax = v7503;

    // 0x1417f9f92: mov rcx, rax
    rcx = v7512;

    // 0x1417f9f99: mov rdx, rax
    rdx = v7512;

    // 0x1417f9fa6: mov rsi, rdx
    rsi = v7541;

    // 0x1417f9fb3: mov rdx, r12
    rdx = v7494;

    // 0x1417f9fb6: xor rdx, rax
    rdx = v7550;

    // 0x1417f9fbd: mov rcx, rdx
    rcx = v7561;

    // 0x1417f9fc4: mov rdi, rdx
    rdi = v7561;

    // 0x1417f9fea: mov r10, r9
    r10 = v6968;

    // 0x1417f9ff6: mov rax, r14
    rax = v7643;

    // 0x1417f9ffd: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3462;

    // 0x1417fa004: mov rdx, rcx
    rdx = v7654;

    // 0x1417fa012: mov rsi, r9
    rsi = v6968;

    // 0x1417fa01d: mov r8, r14
    r8 = v7643;

    // 0x1417fa024: mov rsi, rcx
    rsi = v7654;

    // 0x1417fa027: mov rdi, rcx
    rdi = v7654;

    // 0x1417fa042: mov rsi, r11
    rsi = v6847;

    // 0x1417fa0a3: mov rdx, r14
    rdx = v7643;

    // 0x1417fa0aa: mov rax, rdi
    rax = v7719;

    // 0x1417fa0cb: mov r13, r9
    r13 = v6968;

    // 0x1417fa0da: mov r8, r9
    r8 = v6968;

    // 0x1417fa0e1: mov rdx, r14
    rdx = v7643;

    // 0x1417fa0e8: mov rcx, rdi
    rcx = v7719;

    // 0x1417fa11a: mov r11, qword ptr [rbp - 0x160]
    r11 = v3475;

    // 0x1417fa121: mov rax, r11
    rax = v8141;

    // 0x1417fa149: mov rcx, r11
    rcx = v8141;

    // 0x1417fa18f: mov rcx, rdx
    rcx = v8321;

    // 0x1417fa192: mov rsi, rdx
    rsi = v8321;

    // 0x1417fa1a0: or r15, rcx
    r15 = v8338;

    // 0x1417fa1e0: or r15, rax
    r15 = v8441;

    // 0x1417fa1e3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6102;

    // 0x1417fa1ec: mov r13, qword ptr [rbp - 0x28]
    r13 = v3672;

    // 0x1417fa1fd: mov rcx, rsi
    rcx = v8496;

    // 0x1417fa211: or r15, rcx
    r15 = v8500;

    // 0x1417fa21b: mov rcx, rdi
    rcx = v8464;

    // 0x1417fa25a: or r15, rax
    r15 = v8626;

    // 0x1417fa25d: mov rcx, r11
    rcx = v8141;

    // 0x1417fa264: mov rax, r9
    rax = v6968;

    // 0x1417fa270: mov rcx, rdx
    rcx = v8675;

    // 0x1417fa273: mov rsi, rdx
    rsi = v8675;

    // 0x1417fa28e: or r15, rcx
    r15 = v8692;

    // 0x1417fa295: mov rcx, r11
    rcx = v8141;

    // 0x1417fa29c: mov rdx, r9
    rdx = v6968;

    // 0x1417fa2d0: or r15, rax
    r15 = v8804;

    // 0x1417fa2d3: mov rax, r11
    rax = v8141;

    // 0x1417fa2e2: mov rax, rdx
    rax = v8846;

    // 0x1417fa2e5: mov rsi, rdx
    rsi = v8846;

    // 0x1417fa300: or r15, rax
    r15 = v8863;

    // 0x1417fa30d: mov rax, r11
    rax = v8141;

    // 0x1417fa33e: or r15, rax
    r15 = v8975;

    // 0x1417fa34b: mov rdx, r15
    rdx = v8991;

    // 0x1417fa34e: xor rdx, rax
    rdx = v8998;

    // 0x1417fa355: mov rcx, rdx
    rcx = v9009;

    // 0x1417fa35c: mov rdi, rdx
    rdi = v9009;

    // 0x1417fa370: mov rsi, r15
    rsi = v8991;

    // 0x1417fa373: xor rsi, r10
    rsi = v9038;

    // 0x1417fa37a: mov rcx, rsi
    rcx = v9049;

    // 0x1417fa381: mov r8, rsi
    r8 = v9049;

    // 0x1417fa3a3: mov rax, r14
    rax = v7643;

    // 0x1417fa3aa: mov r10, qword ptr [rbp - 0x158]
    r10 = v3462;

    // 0x1417fa3b1: mov rdx, r10
    rdx = v9127;

    // 0x1417fa3bf: mov rcx, r14
    rcx = v7643;

    // 0x1417fa3c6: mov rsi, r10
    rsi = v9127;

    // 0x1417fa3de: mov rax, r11
    rax = v8141;

    // 0x1417fa3ea: mov rsi, r9
    rsi = v6968;

    // 0x1417fa4b2: mov r11, qword ptr [rbp - 0x28]
    r11 = v3672;

    // 0x1417fa4bc: mov r9, qword ptr [rbp - 0x38]
    r9 = v6102;

    // 0x1417fa4de: mov rdx, r11
    rdx = v9582;

    // 0x1417fa4e4: mov rdi, r9
    rdi = v9593;

    // 0x1417fa51e: mov rcx, r9
    rcx = v9760;

    // 0x1417fa525: or rax, rcx
    rax = v9764;

    // 0x1417fa56d: or rax, rcx
    rax = v9885;

    // 0x1417fa582: mov rdx, r9
    rdx = v9925;

    // 0x1417fa596: or rax, rdx
    rax = v9929;

    // 0x1417fa5db: or rax, rcx
    rax = v10057;

    // 0x1417fa5f2: mov rdx, r11
    rdx = v10099;

    // 0x1417fa606: or rax, rdx
    rax = v10103;

    // 0x1417fa612: mov rdx, r14
    rdx = v7643;

    // 0x1417fa619: mov r9, r10
    r9 = v9127;

    // 0x1417fa651: or rax, rcx
    rax = v10238;

    // 0x1417fa654: mov rdx, r10
    rdx = v9127;

    // 0x1417fa65b: mov rcx, r14
    rcx = v7643;

    // 0x1417fa66a: mov rdx, r11
    rdx = v10280;

    // 0x1417fa67e: or rax, rdx
    rax = v10284;

    // 0x1417fa68a: mov rdx, r10
    rdx = v9127;

    // 0x1417fa6c6: or rax, rcx
    rax = v10417;

    // 0x1417fa6d3: mov r9, rax
    r9 = v10424;

    // 0x1417fa6d6: xor r9, rdx
    r9 = v10431;

    // 0x1417fa6dd: mov rcx, r9
    rcx = v10442;

    // 0x1417fa6e4: mov r13, r9
    r13 = v10442;

    // 0x1417fa6ff: mov r9, rax
    r9 = v10424;

    // 0x1417fa702: xor r9, rdx
    r9 = v10482;

    // 0x1417fa709: mov rcx, r9
    rcx = v10493;

    // 0x1417fa710: mov r10, r9
    r10 = v10493;

    // 0x1417fa73c: mov rdx, qword ptr [rbp - 0x228]
    rdx = v6777;

    // 0x1417fa74a: mov r11, r10
    r11 = v10578;

    // 0x1417fa754: sub rdx, qword ptr [rbp - 0x90]
    rdx = v10570;

    // 0x1417fa765: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6419;

    // 0x1417fa76c: mov r10, r9
    r10 = v10605;

    // 0x1417fa76f: xor r10, r8
    r10 = v10603;

    // 0x1417fa776: mov rcx, r10
    rcx = v10616;

    // 0x1417fa77d: mov rbx, r10
    rbx = v10616;

    // 0x1417fa7a2: mov r14, qword ptr [rbp - 0xe8]
    r14 = v6539;

    // 0x1417fa7e0: mov rdx, r9
    rdx = v10605;

    // 0x1417fa7e3: xor rdx, r10
    rdx = v10742;

    // 0x1417fa7ea: mov rcx, rdx
    rcx = v10753;

    // 0x1417fa7f1: mov r8, rdx
    r8 = v10753;

    // 0x1417fa800: mov r11, qword ptr [rbp - 0x40]
    r11 = v2869;

    // 0x1417fa840: xor r9, r8
    r9 = v10859;

    // 0x1417fa847: mov rcx, r9
    rcx = v10868;

    // 0x1417fa84e: mov r10, r9
    r10 = v10868;

    // 0x1417fa892: mov rbx, r12
    rbx = v7494;

    // 0x1417fa895: xor rbx, r8
    rbx = v10961;

    // 0x1417fa89c: mov rcx, rbx
    rcx = v10972;

    // 0x1417fa8a3: mov r14, rbx
    r14 = v10972;

    // 0x1417fa8bd: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v7590;

    // 0x1417fa8f6: mov r8, r12
    r8 = v7494;

    // 0x1417fa8f9: xor r8, rdx
    r8 = v11083;

    // 0x1417fa900: mov rcx, r8
    rcx = v11094;

    // 0x1417fa907: mov rbx, r8
    rbx = v11094;

    // 0x1417fa94d: xor r12, r8
    r12 = v11194;

    // 0x1417fa954: mov rcx, r12
    rcx = v11203;

    // 0x1417fa95b: mov rdx, r12
    rdx = v11203;

    // 0x1417fa9a2: mov r8, r15
    r8 = v8991;

    // 0x1417fa9a5: xor r8, rdx
    r8 = v11298;

    // 0x1417fa9ac: mov rcx, r8
    rcx = v11309;

    // 0x1417fa9b3: mov r14, r8
    r14 = v11309;

    // 0x1417fa9cc: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v9085;

    // 0x1417faa05: mov r8, rax
    r8 = v10424;

    // 0x1417faa08: xor r8, rdx
    r8 = v11420;

    // 0x1417faa0f: mov rcx, r8
    rcx = v11431;

    // 0x1417faa16: mov r10, r8
    r10 = v11431;

    // 0x1417faa5e: mov r8, r15
    r8 = v8991;

    // 0x1417faa61: xor r8, rdx
    r8 = v11526;

    // 0x1417faa68: mov rcx, r8
    rcx = v11537;

    // 0x1417faa6f: mov r10, r8
    r10 = v11537;

    // 0x1417faab7: mov r8, rax
    r8 = v10424;

    // 0x1417faaba: xor r8, rdx
    r8 = v11644;

    // 0x1417faac1: mov rcx, r8
    rcx = v11655;

    // 0x1417faac8: mov r10, r8
    r10 = v11655;

    // 0x1417fab16: xor rax, rdx
    rax = v11759;

    // 0x1417fab1d: mov rcx, rax
    rcx = v11768;

    // 0x1417fab24: mov r8, rax
    r8 = v11768;

    // 0x1417fab56: mov r8, rdx
    r8 = v11852;

    // 0x1417fab67: xor r15, rax
    r15 = v11867;

    // 0x1417fab6e: mov rcx, r15
    rcx = v11876;

    // 0x1417fab75: mov rdx, r15
    rdx = v11876;

    // 0x1417fabba: mov rbx, qword ptr [rbp - 0x2f8]
    rbx = v3449;

    // 0x1417fabc1: mov rsi, rbx
    rsi = v11973;

    // 0x1417fabc4: xor rsi, rax
    rsi = t9;

    // 0x1417fabc7: imul rsi, rax
    rsi = t10;

    // 0x1417fabcb: mov rcx, rsi
    rcx = v11984;

    // 0x1417fabce: shr rcx, 0x3c
    rcx = t11;

    // 0x1417fabd2: mov rdx, rsi
    rdx = v11984;

    // 0x1417fabd5: shr rdx, 0x20
    rdx = t12;

    // 0x1417fabd9: shr rdx, cl
    rdx = t13;

    // 0x1417fabe4: mov r8, rcx
    r8 = v12022;

    // 0x1417fabeb: xor rdx, rsi
    rdx = t14;

    // 0x1417fabee: imul rdx, rax
    rdx = t15;

    // 0x1417fabfc: mov rdi, rbx
    rdi = v11973;

    // 0x1417fabff: mov r10, rbx
    r10 = v11973;

    // 0x1417fac02: xor rdi, rsi
    rdi = t16;

    // 0x1417fac05: imul rdi, rsi
    rdi = t17;

    // 0x1417fac09: mov rcx, rdi
    rcx = v12066;

    // 0x1417fac0c: shr rcx, 0x3c
    rcx = t18;

    // 0x1417fac10: mov rax, rdi
    rax = v12066;

    // 0x1417fac13: shr rax, 0x20
    rax = t19;

    // 0x1417fac17: shr rax, cl
    rax = t20;

    // 0x1417fac1a: xor rax, rdi
    rax = t21;

    // 0x1417fac1d: imul rax, rsi
    rax = t22;

    // 0x1417fac21: mov r9, qword ptr [rbp - 0x20]
    r9 = v10666;

    // 0x1417fac29: xor rdx, rax
    rdx = t23;

    // 0x1417fac3b: sete sil
    rsi = t24;

    // 0x1417fac3f: mov ebx, esi
    rbx = t25;

    // 0x1417fac51: mov rsi, r10
    rsi = v12057;

    // 0x1417fac54: xor rsi, rdx
    rsi = t26;

    // 0x1417fac57: imul rsi, rdx
    rsi = t27;

    // 0x1417fac5b: mov rcx, rsi
    rcx = v12159;

    // 0x1417fac5e: shr rcx, 0x3c
    rcx = t28;

    // 0x1417fac62: mov rdi, rsi
    rdi = v12159;

    // 0x1417fac65: shr rdi, 0x20
    rdi = t29;

    // 0x1417fac69: shr rdi, cl
    rdi = t30;

    // 0x1417fac6c: xor rdi, rsi
    rdi = t31;

    // 0x1417fac6f: imul rdi, rdx
    rdi = t32;

    // 0x1417fac73: mov edx, ebx
    rdx = t25;

    // 0x1417fac78: xor rdi, rax
    rdi = t33;

    // 0x1417fac8a: sete sil
    rsi = t34;

    // 0x1417fac8e: mov ebx, esi
    rbx = t35;

    // 0x1417faca0: mov rdi, r10
    rdi = v12057;

    // 0x1417faca3: xor rdi, rsi
    rdi = t36;

    // 0x1417faca6: imul rdi, rsi
    rdi = t37;

    // 0x1417facaa: mov rcx, rdi
    rcx = v12255;

    // 0x1417facad: shr rcx, 0x3c
    rcx = t38;

    // 0x1417facb1: mov r8, rdi
    r8 = v12255;

    // 0x1417facb4: shr r8, 0x20
    r8 = t39;

    // 0x1417facb8: shr r8, cl
    r8 = t40;

    // 0x1417facbb: xor r8, rdi
    r8 = t41;

    // 0x1417facbe: imul r8, rsi
    r8 = t42;

    // 0x1417facc2: xor r8, rax
    r8 = t43;

    // 0x1417facd7: sete sil
    rsi = t44;

    // 0x1417face1: mov ecx, ebx
    rcx = t35;

    // 0x1417face3: and ecx, esi
    rcx = t45;

    // 0x1417face7: mov rsi, rcx
    rsi = v12333;

    // 0x1417facf8: mov rdi, r10
    rdi = v12057;

    // 0x1417facfb: xor rdi, r8
    rdi = t46;

    // 0x1417facfe: imul rdi, r8
    rdi = t47;

    // 0x1417fad02: mov rcx, rdi
    rcx = v12364;

    // 0x1417fad05: shr rcx, 0x3c
    rcx = t48;

    // 0x1417fad09: mov rdx, rdi
    rdx = v12364;

    // 0x1417fad0c: shr rdx, 0x20
    rdx = t49;

    // 0x1417fad10: shr rdx, cl
    rdx = t50;

    // 0x1417fad13: xor rdx, rdi
    rdx = t51;

    // 0x1417fad16: imul rdx, r8
    rdx = t52;

    // 0x1417fad1a: xor rdx, rax
    rdx = t53;

    // 0x1417fad1d: sub rdx, qword ptr [rbp - 0x278]
    rdx = t54;

    // 0x1417fad24: mov rdi, qword ptr [rbp - 0x280]
    rdi = v5755;

    // 0x1417fad2b: sub rdx, rdi
    rdx = v12411;

    // 0x1417fad2e: mov r8, qword ptr [rbp - 0x90]
    r8 = v6742;

    // 0x1417fad35: sub rdx, r8
    rdx = v12421;

    // 0x1417fad38: sub rdx, r9
    rdx = v12431;

    // 0x1417fad45: add rax, rdx
    rax = t55;

    // 0x1417fad48: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4771;

    // 0x1417fad53: add rcx, qword ptr [rbp - 0x2c0]
    rcx = v12459;

    // 0x1417fad5a: add rcx, qword ptr [rbp - 0x2a0]
    rcx = v12467;

    // 0x1417fad61: add rcx, rdi
    rcx = v12475;

    // 0x1417fad64: add rcx, r8
    rcx = v12483;

    // 0x1417fad67: add rcx, r9
    rcx = v12491;

    // 0x1417fad6e: add rcx, rax
    rcx = v12499;

    // 0x1417fad7f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3317;

    // 0x1417fad83: imul rax, rcx
    rax = t56;

    // 0x1417fad94: imul r10, rcx
    r10 = t57;

    // 0x1417fad98: mov rdx, qword ptr [rbp - 0x2f0]
    rdx = v4748;

    // 0x1417fad9f: imul rdx, qword ptr [rbp - 0x88]
    rdx = v12551;

    // 0x1417fada7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5671;

    // 0x1417fadab: or rcx, qword ptr [rbp - 0x60]
    rcx = v5706;

    // 0x1417fadb3: or rcx, qword ptr [rbp - 0x48]
    rcx = v6005;

    // 0x1417fadb7: mov r13, qword ptr [rbp - 0x68]
    r13 = v5001;

    // 0x1417fadbb: or rcx, r13
    rcx = v12584;

    // 0x1417fadbe: sub r10, rdx
    r10 = t58;

    // 0x1417fadc5: add rax, rdx
    rax = t59;

    // 0x1417fadc8: mov r9, qword ptr [rbp - 0x50]
    r9 = v4733;

    // 0x1417fadcc: sub r9, rdx
    r9 = t60;

    // 0x1417fadcf: mov rsi, qword ptr [rbp - 0x268]
    rsi = v7347;

    // 0x1417fadd9: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6146;

    // 0x1417fade9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7465;

    // 0x1417fae11: mov r8, rdx
    r8 = v12677;

    // 0x1417fae14: xor r8, rsi
    r8 = v12684;

    // 0x1417fae1b: mov rcx, r8
    rcx = v12695;

    // 0x1417fae22: mov rdi, r8
    rdi = v12695;

    // 0x1417fae2c: add rax, r10
    rax = v12605;

    // 0x1417fae2f: sub r9, r10
    r9 = v12615;

    // 0x1417fae47: mov r9, rdx
    r9 = v12677;

    // 0x1417fae4a: xor r9, r8
    r9 = v12762;

    // 0x1417fae51: mov rcx, r9
    rcx = v12773;

    // 0x1417fae58: mov rsi, r9
    rsi = v12773;

    // 0x1417fae76: mov r10, rdx
    r10 = v12677;

    // 0x1417fae79: xor r10, r9
    r10 = v12820;

    // 0x1417fae80: mov rcx, r10
    rcx = v12831;

    // 0x1417fae87: mov r8, r10
    r8 = v12831;

    // 0x1417faeb2: xor rdx, rsi
    rdx = v12887;

    // 0x1417faeb9: mov rcx, rdx
    rcx = v12896;

    // 0x1417faec0: mov r9, rdx
    r9 = v12896;

    // 0x1417faed7: or rcx, r11
    rcx = v12862;

    // 0x1417faef1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3587;

    // 0x1417faf01: or rdx, rcx
    rdx = v12934;

    // 0x1417faf04: sete bl
    rbx = t61;

    // 0x1417faf07: mov rcx, qword ptr [rbp - 0x258]
    rcx = v8321;

    // 0x1417faf11: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v6317;

    // 0x1417faf23: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8428;

    // 0x1417faf4b: mov r8, rdx
    r8 = v13057;

    // 0x1417faf4e: xor r8, rsi
    r8 = v13066;

    // 0x1417faf55: mov rcx, r8
    rcx = v13077;

    // 0x1417faf5c: mov rdi, r8
    rdi = v13077;

    // 0x1417faf77: mov r8, rdx
    r8 = v13057;

    // 0x1417faf7a: xor r8, rsi
    r8 = v13117;

    // 0x1417faf81: mov rcx, r8
    rcx = v13128;

    // 0x1417faf88: mov r9, r8
    r9 = v13128;

    // 0x1417fafb3: mov r9, rdx
    r9 = v13057;

    // 0x1417fafb6: xor r9, rsi
    r9 = v13184;

    // 0x1417fafbd: mov rcx, r9
    rcx = v13195;

    // 0x1417fafc4: mov r10, r9
    r10 = v13195;

    // 0x1417fafef: xor rdx, r9
    rdx = v13251;

    // 0x1417faff6: mov rcx, rdx
    rcx = v13260;

    // 0x1417faffd: mov r10, rdx
    r10 = v13260;

    // 0x1417fb007: or rsi, r8
    rsi = v13177;

    // 0x1417fb021: or rcx, rsi
    rcx = v13289;

    // 0x1417fb027: mov rcx, qword ptr [rbp - 0x288]
    rcx = v6998;

    // 0x1417fb031: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v6587;

    // 0x1417fb043: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7112;

    // 0x1417fb055: mov rsi, rdi
    rsi = v13382;

    // 0x1417fb062: xor rsi, r9
    rsi = v13391;

    // 0x1417fb069: mov rcx, rsi
    rcx = v13400;

    // 0x1417fb070: mov r8, rsi
    r8 = v13400;

    // 0x1417fb08b: mov r10, rdi
    r10 = v13382;

    // 0x1417fb08e: xor r10, rsi
    r10 = v13440;

    // 0x1417fb095: mov rcx, r10
    rcx = v13451;

    // 0x1417fb09c: mov r9, r10
    r9 = v13451;

    // 0x1417fb0ba: mov r11, rdi
    r11 = v13382;

    // 0x1417fb0bd: xor r11, r10
    r11 = v13498;

    // 0x1417fb0c4: mov rcx, r11
    rcx = v13509;

    // 0x1417fb0cb: mov rsi, r11
    rsi = v13509;

    // 0x1417fb0f6: xor rdi, r9
    rdi = v13565;

    // 0x1417fb0fd: mov rcx, rdi
    rcx = v13574;

    // 0x1417fb104: mov r10, rdi
    r10 = v13574;

    // 0x1417fb11b: or rcx, r14
    rcx = v13540;

    // 0x1417fb139: or rsi, rcx
    rsi = v13612;

    // 0x1417fb13c: sete bl
    rbx = t61;

    // 0x1417fb13f: mov rcx, qword ptr [rbp - 0x290]
    rcx = v7176;

    // 0x1417fb149: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v6283;

    // 0x1417fb155: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7299;

    // 0x1417fb177: mov r8, rsi
    r8 = v13720;

    // 0x1417fb17a: xor r8, rdi
    r8 = v13727;

    // 0x1417fb181: mov rcx, r8
    rcx = v13738;

    // 0x1417fb188: mov r9, r8
    r9 = v13738;

    // 0x1417fb1a3: mov r10, rsi
    r10 = v13720;

    // 0x1417fb1a6: xor r10, r8
    r10 = v13778;

    // 0x1417fb1ad: mov rcx, r10
    rcx = v13789;

    // 0x1417fb1b4: mov rdi, r10
    rdi = v13789;

    // 0x1417fb1df: mov r10, rsi
    r10 = v13720;

    // 0x1417fb1e2: xor r10, r9
    r10 = v13845;

    // 0x1417fb1e9: mov rcx, r10
    rcx = v13856;

    // 0x1417fb1f0: mov r11, r10
    r11 = v13856;

    // 0x1417fb21b: xor rsi, r10
    rsi = v13912;

    // 0x1417fb222: mov rcx, rsi
    rcx = v13921;

    // 0x1417fb229: mov r11, rsi
    r11 = v13921;

    // 0x1417fb233: or r9, r8
    r9 = v13838;

    // 0x1417fb24d: shl bl, 2
    rbx = t62;

    // 0x1417fb250: or bl, dl
    rbx = t63;

    // 0x1417fb252: or rcx, r9
    rcx = v13950;

    // 0x1417fb258: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v6238;

    // 0x1417fb27e: mov r9, rsi
    r9 = v14039;

    // 0x1417fb281: xor r9, r8
    r9 = v14046;

    // 0x1417fb288: mov rcx, r9
    rcx = v14057;

    // 0x1417fb28f: mov rdi, r9
    rdi = v14057;

    // 0x1417fb2aa: mov r10, rsi
    r10 = v14039;

    // 0x1417fb2ad: xor r10, r8
    r10 = v14097;

    // 0x1417fb2b4: mov rcx, r10
    rcx = v14108;

    // 0x1417fb2bb: mov r9, r10
    r9 = v14108;

    // 0x1417fb2d9: mov r11, rsi
    r11 = v14039;

    // 0x1417fb2dc: xor r11, r10
    r11 = v14155;

    // 0x1417fb2e3: mov rcx, r11
    rcx = v14166;

    // 0x1417fb2ea: mov r8, r11
    r8 = v14166;

    // 0x1417fb315: xor rsi, r9
    rsi = v14222;

    // 0x1417fb31c: mov rcx, rsi
    rcx = v14231;

    // 0x1417fb323: mov r10, rsi
    r10 = v14231;

    // 0x1417fb33a: or rcx, r14
    rcx = v14197;

    // 0x1417fb359: or rsi, rcx
    rsi = v14269;

    // 0x1417fb35c: sete bl
    rbx = t61;

    // 0x1417fb35f: mov rcx, qword ptr [rbp - 0x270]
    rcx = v8846;

    // 0x1417fb369: mov rsi, qword ptr [rbp - 0x200]
    rsi = v6195;

    // 0x1417fb375: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8962;

    // 0x1417fb394: mov r9, rsi
    r9 = v14376;

    // 0x1417fb397: xor r9, r8
    r9 = v14383;

    // 0x1417fb39e: mov rcx, r9
    rcx = v14394;

    // 0x1417fb3a5: mov rdi, r9
    rdi = v14394;

    // 0x1417fb3c0: mov r9, rsi
    r9 = v14376;

    // 0x1417fb3c3: xor r9, r8
    r9 = v14434;

    // 0x1417fb3ca: mov rcx, r9
    rcx = v14445;

    // 0x1417fb3d1: mov r10, r9
    r10 = v14445;

    // 0x1417fb3fc: mov r10, rsi
    r10 = v14376;

    // 0x1417fb3ff: xor r10, r9
    r10 = v14501;

    // 0x1417fb406: mov rcx, r10
    rcx = v14512;

    // 0x1417fb40d: mov r11, r10
    r11 = v14512;

    // 0x1417fb438: xor rsi, r10
    rsi = v14568;

    // 0x1417fb43f: mov rcx, rsi
    rcx = v14577;

    // 0x1417fb446: mov r11, rsi
    r11 = v14577;

    // 0x1417fb450: or r9, r8
    r9 = v14494;

    // 0x1417fb46a: shl bl, 4
    rbx = t64;

    // 0x1417fb46d: or bl, dl
    rbx = t65;

    // 0x1417fb46f: or rcx, r9
    rcx = v14606;

    // 0x1417fb47e: mov rsi, qword ptr [rbp - 0x210]
    rsi = v6148;

    // 0x1417fb4a5: mov rdi, rsi
    rdi = v14711;

    // 0x1417fb4a8: xor rdi, r9
    rdi = v14718;

    // 0x1417fb4af: mov rcx, rdi
    rcx = v14729;

    // 0x1417fb4b6: mov r8, rdi
    r8 = v14729;

    // 0x1417fb4cd: mov r11, rsi
    r11 = v14711;

    // 0x1417fb4d0: xor r11, r10
    r11 = v14765;

    // 0x1417fb4d7: mov rcx, r11
    rcx = v14776;

    // 0x1417fb4de: mov rdi, r11
    rdi = v14776;

    // 0x1417fb500: mov r10, rsi
    r10 = v14711;

    // 0x1417fb503: xor r10, r9
    r10 = v14827;

    // 0x1417fb50a: mov rcx, r10
    rcx = v14838;

    // 0x1417fb511: mov r11, r10
    r11 = v14838;

    // 0x1417fb53f: or r8, rcx
    r8 = v14869;

    // 0x1417fb54c: xor rsi, r9
    rsi = v14910;

    // 0x1417fb553: mov rcx, rsi
    rcx = v14919;

    // 0x1417fb55a: mov r10, rsi
    r10 = v14919;

    // 0x1417fb580: or rcx, r8
    rcx = v14903;

    // 0x1417fb583: sete bl
    rbx = t61;

    // 0x1417fb586: mov r11, qword ptr [rbp - 0x2b0]
    r11 = v8675;

    // 0x1417fb59b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8791;

    // 0x1417fb5bb: mov r8, r11
    r8 = v15038;

    // 0x1417fb5be: xor r8, rdi
    r8 = v15047;

    // 0x1417fb5c5: mov rcx, r8
    rcx = v15058;

    // 0x1417fb5cc: mov rsi, r8
    rsi = v15058;

    // 0x1417fb5e3: mov r10, r11
    r10 = v15038;

    // 0x1417fb5e6: xor r10, r9
    r10 = v15094;

    // 0x1417fb5ed: mov rcx, r10
    rcx = v15105;

    // 0x1417fb5f4: mov r8, r10
    r8 = v15105;

    // 0x1417fb616: mov r9, r11
    r9 = v15038;

    // 0x1417fb619: xor r9, rdi
    r9 = v15156;

    // 0x1417fb620: mov rcx, r9
    rcx = v15167;

    // 0x1417fb627: mov r10, r9
    r10 = v15167;

    // 0x1417fb655: or rdi, rcx
    rdi = v15198;

    // 0x1417fb662: xor r11, r8
    r11 = v15239;

    // 0x1417fb669: mov rcx, r11
    rcx = v15248;

    // 0x1417fb670: mov r9, r11
    r9 = v15248;

    // 0x1417fb691: shl bl, 6
    rbx = t66;

    // 0x1417fb694: or rcx, rdi
    rcx = v15232;

    // 0x1417fb6bc: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12732;

    // 0x1417fb6c0: add rcx, rsi
    rcx = t67;

    // 0x1417fb6c3: add rdx, rsi
    rdx = t68;

    // 0x1417fb6cb: add rax, rcx
    rax = v12724;

    // 0x1417fb6ce: sub rdx, rcx
    rdx = v15375;

    // 0x1417fb6d6: add rdx, rax
    rdx = v15387;

    // 0x1417fb6ea: mov r15, qword ptr [rbp - 0x340]
    r15 = v3343;

    // 0x1417fb6f1: mov rsi, r15
    rsi = v15428;

    // 0x1417fb702: mov rax, r15
    rax = v15428;

    // 0x1417fb708: mov rcx, rax
    rcx = v15440;

    // 0x1417fb70b: add rdx, rsi
    rdx = v15432;

    // 0x1417fb70e: mov r8, qword ptr [rbp - 0x100]
    r8 = v3330;

    // 0x1417fb719: add r10, rdx
    r10 = v15447;

    // 0x1417fb728: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5344;

    // 0x1417fb73d: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3134;

    // 0x1417fb746: mov rax, rdx
    rax = v15482;

    // 0x1417fb75c: mov rax, rdi
    rax = v15536;

    // 0x1417fb762: mov rbx, rax
    rbx = v15556;

    // 0x1417fb765: mov rsi, rdx
    rsi = v15557;

    // 0x1417fb768: mov rax, rdi
    rax = v15536;

    // 0x1417fb76f: mov rdi, r8
    rdi = v15455;

    // 0x1417fb772: add rsi, rax
    rsi = v15567;

    // 0x1417fb77f: mov r11, rsi
    r11 = v15573;

    // 0x1417fb786: mov rax, rbx
    rax = v15561;

    // 0x1417fb796: mov r8, rbx
    r8 = v15561;

    // 0x1417fb79d: add rdx, r8
    rdx = v15600;

    // 0x1417fb7a0: add rdx, r11
    rdx = v15585;

    // 0x1417fb7a3: add rax, rcx
    rax = v15445;

    // 0x1417fb7c2: mov rax, r15
    rax = v15428;

    // 0x1417fb7c8: mov rcx, rax
    rcx = v15666;

    // 0x1417fb7cb: add rdx, r14
    rdx = v15658;

    // 0x1417fb7ce: mov rax, rdi
    rax = v15571;

    // 0x1417fb7d5: add rax, rdx
    rax = v15673;

    // 0x1417fb7d8: mov rdi, rax
    rdi = v15687;

    // 0x1417fb7e9: mov rax, rbx
    rax = v15561;

    // 0x1417fb7ef: mov r15, rax
    r15 = v15705;

    // 0x1417fb7f6: add rdx, r9
    rdx = v15712;

    // 0x1417fb7f9: add rdx, rsi
    rdx = v15699;

    // 0x1417fb7fc: add r15, rcx
    r15 = v15671;

    // 0x1417fb806: mov rax, qword ptr [rbp - 0x298]
    rax = v9872;

    // 0x1417fb823: mov rsi, rax
    rsi = v15776;

    // 0x1417fb826: xor rsi, rdx
    rsi = v15778;

    // 0x1417fb82d: mov rcx, rsi
    rcx = v15789;

    // 0x1417fb834: mov r9, rsi
    r9 = v15789;

    // 0x1417fb84f: mov r10, rax
    r10 = v15776;

    // 0x1417fb852: xor r10, rsi
    r10 = v15829;

    // 0x1417fb859: mov rcx, r10
    rcx = v15840;

    // 0x1417fb860: mov rdx, r10
    rdx = v15840;

    // 0x1417fb88b: mov r10, rax
    r10 = v15776;

    // 0x1417fb88e: xor r10, r9
    r10 = v15896;

    // 0x1417fb895: mov rcx, r10
    rcx = v15907;

    // 0x1417fb89c: mov r11, r10
    r11 = v15907;

    // 0x1417fb8c7: xor rax, r10
    rax = v15963;

    // 0x1417fb8ce: mov rcx, rax
    rcx = v15972;

    // 0x1417fb8d5: mov r11, rax
    r11 = v15972;

    // 0x1417fb8df: or r9, rsi
    r9 = v15889;

    // 0x1417fb8f9: or rax, r9
    rax = v16001;

    // 0x1417fb8ff: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v10044;

    // 0x1417fb91c: mov rsi, rdx
    rsi = v16061;

    // 0x1417fb91f: xor rsi, r10
    rsi = v16063;

    // 0x1417fb926: mov rcx, rsi
    rcx = v16074;

    // 0x1417fb92d: mov r9, rsi
    r9 = v16074;

    // 0x1417fb944: mov rbx, rdx
    rbx = v16061;

    // 0x1417fb947: xor rbx, r11
    rbx = v16110;

    // 0x1417fb94e: mov rcx, rbx
    rcx = v16121;

    // 0x1417fb955: mov rsi, rbx
    rsi = v16121;

    // 0x1417fb977: mov r11, rdx
    r11 = v16061;

    // 0x1417fb97a: xor r11, r10
    r11 = v16172;

    // 0x1417fb981: mov rcx, r11
    rcx = v16183;

    // 0x1417fb988: mov rbx, r11
    rbx = v16183;

    // 0x1417fb9b6: or r10, rcx
    r10 = v16214;

    // 0x1417fb9c3: xor rdx, r9
    rdx = v16255;

    // 0x1417fb9ca: mov rcx, rdx
    rcx = v16264;

    // 0x1417fb9d1: mov r11, rdx
    r11 = v16264;

    // 0x1417fb9f7: or rcx, r10
    rcx = v16248;

    // 0x1417fba1e: mov r11, rdx
    r11 = v16368;

    // 0x1417fba21: xor r11, r10
    r11 = v16370;

    // 0x1417fba28: mov rcx, r11
    rcx = v16381;

    // 0x1417fba2f: mov rsi, r11
    rsi = v16381;

    // 0x1417fba51: mov r10, rdx
    r10 = v16368;

    // 0x1417fba54: xor r10, rax
    r10 = v16431;

    // 0x1417fba5b: mov rcx, r10
    rcx = v16442;

    // 0x1417fba62: mov r9, r10
    r9 = v16442;

    // 0x1417fba80: mov r11, rdx
    r11 = v16368;

    // 0x1417fba83: xor r11, r10
    r11 = v16489;

    // 0x1417fba8a: mov rcx, r11
    rcx = v16500;

    // 0x1417fba91: mov rax, r11
    rax = v16500;

    // 0x1417fbabc: xor rdx, r9
    rdx = v16556;

    // 0x1417fbac3: mov rcx, rdx
    rcx = v16565;

    // 0x1417fbaca: mov r10, rdx
    r10 = v16565;

    // 0x1417fbae1: or rcx, r14
    rcx = v16531;

    // 0x1417fbafd: or rax, rcx
    rax = v16603;

    // 0x1417fbb0c: mov rax, qword ptr [rbp - 0x2d0]
    rax = v10225;

    // 0x1417fbb29: mov r9, rax
    r9 = v16692;

    // 0x1417fbb2c: xor r9, rsi
    r9 = v16694;

    // 0x1417fbb33: mov rcx, r9
    rcx = v16705;

    // 0x1417fbb3a: mov rdx, r9
    rdx = v16705;

    // 0x1417fbb4e: mov r11, rax
    r11 = v16692;

    // 0x1417fbb51: xor r11, r10
    r11 = v16734;

    // 0x1417fbb58: mov rcx, r11
    rcx = v16745;

    // 0x1417fbb5f: mov r14, r11
    r14 = v16745;

    // 0x1417fbb91: mov r10, rax
    r10 = v16692;

    // 0x1417fbb94: xor r10, rsi
    r10 = v16812;

    // 0x1417fbb9b: mov rcx, r10
    rcx = v16823;

    // 0x1417fbba2: mov r11, r10
    r11 = v16823;

    // 0x1417fbbc3: or rsi, r9
    rsi = v16805;

    // 0x1417fbbd0: xor rax, r9
    rax = v16886;

    // 0x1417fbbd7: mov rcx, rax
    rcx = v16895;

    // 0x1417fbbde: mov r10, rax
    r10 = v16895;

    // 0x1417fbc01: or rax, rsi
    rax = v16879;

    // 0x1417fbc07: mov rax, qword ptr [rbp - 0x2e0]
    rax = v10404;

    // 0x1417fbc26: mov rsi, rax
    rsi = v17000;

    // 0x1417fbc33: xor rsi, rdi
    rsi = v17004;

    // 0x1417fbc3a: mov rcx, rsi
    rcx = v17013;

    // 0x1417fbc41: mov r9, rsi
    r9 = v17013;

    // 0x1417fbc5f: mov r10, rax
    r10 = v17000;

    // 0x1417fbc62: xor r10, rsi
    r10 = v17061;

    // 0x1417fbc69: mov rcx, r10
    rcx = v17072;

    // 0x1417fbc70: mov rdx, r10
    rdx = v17072;

    // 0x1417fbc9b: mov r10, rax
    r10 = v17000;

    // 0x1417fbc9e: xor r10, r9
    r10 = v17128;

    // 0x1417fbca5: mov rcx, r10
    rcx = v17139;

    // 0x1417fbcac: mov r11, r10
    r11 = v17139;

    // 0x1417fbcd7: xor rax, r10
    rax = v17195;

    // 0x1417fbcde: mov rcx, rax
    rcx = v17204;

    // 0x1417fbce5: mov r11, rax
    r11 = v17204;

    // 0x1417fbcef: or r9, rsi
    r9 = v17121;

    // 0x1417fbd0b: or rax, r9
    rax = v17233;

    // 0x1417fbd24: mov rdi, qword ptr [rbp - 0x308]
    rdi = v7832;

    // 0x1417fbd2b: mov r9, rdi
    r9 = v17307;

    // 0x1417fbd2e: xor r9, rsi
    r9 = v17305;

    // 0x1417fbd35: mov rcx, r9
    rcx = v17318;

    // 0x1417fbd3c: mov rdx, r9
    rdx = v17318;

    // 0x1417fbd50: mov r11, rdi
    r11 = v17307;

    // 0x1417fbd53: xor r11, r10
    r11 = v17347;

    // 0x1417fbd5a: mov rcx, r11
    rcx = v17358;

    // 0x1417fbd61: mov rax, r11
    rax = v17358;

    // 0x1417fbd68: shr rax, cl
    rax = v17373;

    // 0x1417fbd93: mov r9, rdi
    r9 = v17307;

    // 0x1417fbd96: xor r9, rdx
    r9 = v17425;

    // 0x1417fbd9d: mov rcx, r9
    rcx = v17436;

    // 0x1417fbda4: mov r10, r9
    r10 = v17436;

    // 0x1417fbdc5: or rdx, rsi
    rdx = v17418;

    // 0x1417fbdd2: xor rdi, rsi
    rdi = v17499;

    // 0x1417fbdd9: mov rcx, rdi
    rcx = v17508;

    // 0x1417fbde0: mov r9, rdi
    r9 = v17508;

    // 0x1417fbe03: or rax, rdx
    rax = v17492;

    // 0x1417fbe19: and r13, rax
    r13 = v17595;

    // 0x1417fbe3b: mov rdx, rax
    rdx = v17628;

    // 0x1417fbe3e: xor rdx, r9
    rdx = v17630;

    // 0x1417fbe45: mov rcx, rdx
    rcx = v17641;

    // 0x1417fbe4c: mov rsi, rdx
    rsi = v17641;

    // 0x1417fbe63: mov r11, rax
    r11 = v17628;

    // 0x1417fbe66: xor r11, r10
    r11 = v17677;

    // 0x1417fbe6d: mov rcx, r11
    rcx = v17688;

    // 0x1417fbe74: mov rdx, r11
    rdx = v17688;

    // 0x1417fbe96: mov r10, rax
    r10 = v17628;

    // 0x1417fbe99: xor r10, r9
    r10 = v17739;

    // 0x1417fbea0: mov rcx, r10
    rcx = v17750;

    // 0x1417fbea7: mov r11, r10
    r11 = v17750;

    // 0x1417fbed5: or rsi, rcx
    rsi = v17781;

    // 0x1417fbee2: xor rax, r9
    rax = v17822;

    // 0x1417fbee9: mov rcx, rax
    rcx = v17831;

    // 0x1417fbef0: mov r10, rax
    r10 = v17831;

    // 0x1417fbf13: or rax, rsi
    rax = v17815;

    // 0x1417fbf29: and r13, rax
    r13 = v17918;

    // 0x1417fbf39: mov rdi, qword ptr [rbp - 0x300]
    rdi = v9364;

    // 0x1417fbf40: mov rax, rdi
    rax = v17936;

    // 0x1417fbf43: xor rax, rsi
    rax = v17934;

    // 0x1417fbf4a: mov rcx, rax
    rcx = v17947;

    // 0x1417fbf51: mov rdx, rax
    rdx = v17947;

    // 0x1417fbf68: mov r10, rdi
    r10 = v17936;

    // 0x1417fbf6b: xor r10, r9
    r10 = v17983;

    // 0x1417fbf72: mov rcx, r10
    rcx = v17994;

    // 0x1417fbf79: mov rax, r10
    rax = v17994;

    // 0x1417fbf9b: mov r9, rdi
    r9 = v17936;

    // 0x1417fbf9e: xor r9, rsi
    r9 = v18045;

    // 0x1417fbfa5: mov rcx, r9
    rcx = v18056;

    // 0x1417fbfac: mov r10, r9
    r10 = v18056;

    // 0x1417fbfda: or rsi, rcx
    rsi = v18087;

    // 0x1417fbfe7: xor rdi, rdx
    rdi = v18128;

    // 0x1417fbfee: mov rcx, rdi
    rcx = v18137;

    // 0x1417fbff5: mov r9, rdi
    r9 = v18137;

    // 0x1417fc018: or rax, rsi
    rax = v18121;

    // 0x1417fc01e: mov rax, qword ptr [rbp - 0xa0]
    rax = v7465;

    // 0x1417fc03b: and r13, rbx
    r13 = v18241;

    // 0x1417fc041: mov rsi, rax
    rsi = v18250;

    // 0x1417fc04e: xor rsi, rdi
    rsi = v18254;

    // 0x1417fc055: mov rcx, rsi
    rcx = v18263;

    // 0x1417fc05c: mov r9, rsi
    r9 = v18263;

    // 0x1417fc07a: mov r10, rax
    r10 = v18250;

    // 0x1417fc07d: xor r10, rsi
    r10 = v18310;

    // 0x1417fc084: mov rcx, r10
    rcx = v18321;

    // 0x1417fc08b: mov rdx, r10
    rdx = v18321;

    // 0x1417fc0b6: mov r10, rax
    r10 = v18250;

    // 0x1417fc0b9: xor r10, r9
    r10 = v18377;

    // 0x1417fc0c0: mov rcx, r10
    rcx = v18388;

    // 0x1417fc0c7: mov r11, r10
    r11 = v18388;

    // 0x1417fc0ce: shr r11, cl
    r11 = v18403;

    // 0x1417fc0f2: xor rax, r10
    rax = v18444;

    // 0x1417fc0f9: mov rcx, rax
    rcx = v18453;

    // 0x1417fc100: mov r11, rax
    r11 = v18453;

    // 0x1417fc10a: or r9, rsi
    r9 = v18370;

    // 0x1417fc126: or rax, r9
    rax = v18482;

    // 0x1417fc12c: mov rdi, rcx
    rdi = v18530;

    // 0x1417fc136: mov rax, qword ptr [rbp - 0x98]
    rax = v8428;

    // 0x1417fc150: mov r10, rax
    r10 = v18562;

    // 0x1417fc153: xor r10, r9
    r10 = v18564;

    // 0x1417fc15a: mov rcx, r10
    rcx = v18575;

    // 0x1417fc161: mov rsi, r10
    rsi = v18575;

    // 0x1417fc175: mov r14, rax
    r14 = v18562;

    // 0x1417fc178: xor r14, r11
    r14 = v18604;

    // 0x1417fc17f: mov rcx, r14
    rcx = v18615;

    // 0x1417fc186: mov rdx, r14
    rdx = v18615;

    // 0x1417fc1b8: mov r10, rax
    r10 = v18562;

    // 0x1417fc1bb: xor r10, rsi
    r10 = v18682;

    // 0x1417fc1c2: mov rcx, r10
    rcx = v18693;

    // 0x1417fc1c9: mov r11, r10
    r11 = v18693;

    // 0x1417fc1ea: or rsi, r9
    rsi = v18675;

    // 0x1417fc1f7: xor rax, r9
    rax = v18756;

    // 0x1417fc1fe: mov rcx, rax
    rcx = v18765;

    // 0x1417fc205: mov r10, rax
    r10 = v18765;

    // 0x1417fc229: mov r11, rdi
    r11 = v18821;

    // 0x1417fc235: or rax, rsi
    rax = v18749;

    // 0x1417fc243: mov rax, qword ptr [rbp - 0xa8]
    rax = v7112;

    // 0x1417fc262: mov r10, rax
    r10 = v18899;

    // 0x1417fc265: xor r10, r9
    r10 = v18901;

    // 0x1417fc26c: mov rcx, r10
    rcx = v18912;

    // 0x1417fc273: mov rdx, r10
    rdx = v18912;

    // 0x1417fc298: mov r10, rax
    r10 = v18899;

    // 0x1417fc29b: xor r10, rsi
    r10 = v18968;

    // 0x1417fc2a2: mov rcx, r10
    rcx = v18979;

    // 0x1417fc2a9: mov r9, r10
    r9 = v18979;

    // 0x1417fc2c7: mov r11, rax
    r11 = v18899;

    // 0x1417fc2ca: xor r11, r10
    r11 = v19026;

    // 0x1417fc2d1: mov rcx, r11
    rcx = v19037;

    // 0x1417fc2d8: mov rsi, r11
    rsi = v19037;

    // 0x1417fc303: xor rax, r9
    rax = v19093;

    // 0x1417fc30a: mov rcx, rax
    rcx = v19102;

    // 0x1417fc311: mov r10, rax
    r10 = v19102;

    // 0x1417fc328: or rcx, r14
    rcx = v19068;

    // 0x1417fc344: or rax, rcx
    rax = v19140;

    // 0x1417fc352: mov rax, qword ptr [rbp - 0xb0]
    rax = v7299;

    // 0x1417fc374: mov r10, rax
    r10 = v19231;

    // 0x1417fc377: xor r10, r9
    r10 = v19233;

    // 0x1417fc37e: mov rcx, r10
    rcx = v19244;

    // 0x1417fc385: mov rdx, r10
    rdx = v19244;

    // 0x1417fc38c: shr rdx, cl
    rdx = v19259;

    // 0x1417fc3a9: mov r10, rax
    r10 = v19231;

    // 0x1417fc3ac: xor r10, rsi
    r10 = v19300;

    // 0x1417fc3b3: mov rcx, r10
    rcx = v19311;

    // 0x1417fc3ba: mov r9, r10
    r9 = v19311;

    // 0x1417fc3d8: mov r11, rax
    r11 = v19231;

    // 0x1417fc3db: xor r11, r10
    r11 = v19358;

    // 0x1417fc3e2: mov rcx, r11
    rcx = v19369;

    // 0x1417fc3e9: mov rsi, r11
    rsi = v19369;

    // 0x1417fc414: xor rax, r9
    rax = v19425;

    // 0x1417fc41b: mov rcx, rax
    rcx = v19434;

    // 0x1417fc422: mov r10, rax
    r10 = v19434;

    // 0x1417fc439: or rcx, r14
    rcx = v19400;

    // 0x1417fc455: or rax, rcx
    rax = v19472;

    // 0x1417fc482: mov r10, rax
    r10 = v19561;

    // 0x1417fc485: xor r10, r9
    r10 = v19563;

    // 0x1417fc48c: mov rcx, r10
    rcx = v19574;

    // 0x1417fc493: mov rsi, r10
    rsi = v19574;

    // 0x1417fc4a2: mov r12, rdi
    r12 = v19610;

    // 0x1417fc4b6: mov r10, rax
    r10 = v19561;

    // 0x1417fc4b9: xor r10, r9
    r10 = v19630;

    // 0x1417fc4c0: mov rcx, r10
    rcx = v19641;

    // 0x1417fc4c7: mov rdx, r10
    rdx = v19641;

    // 0x1417fc4e5: mov r11, rax
    r11 = v19561;

    // 0x1417fc4e8: xor r11, r10
    r11 = v19688;

    // 0x1417fc4ef: mov rcx, r11
    rcx = v19699;

    // 0x1417fc4f6: mov r9, r11
    r9 = v19699;

    // 0x1417fc521: xor rax, rsi
    rax = v19755;

    // 0x1417fc528: mov rcx, rax
    rcx = v19764;

    // 0x1417fc52f: mov r10, rax
    r10 = v19764;

    // 0x1417fc546: or rcx, r14
    rcx = v19730;

    // 0x1417fc562: or rax, rcx
    rax = v19802;

    // 0x1417fc568: mov rsi, rdx
    rsi = v19850;

    // 0x1417fc572: mov rax, qword ptr [rbp - 0x70]
    rax = v8962;

    // 0x1417fc58f: mov r10, rax
    r10 = v19897;

    // 0x1417fc592: xor r10, r9
    r10 = v19899;

    // 0x1417fc599: mov rcx, r10
    rcx = v19910;

    // 0x1417fc5a0: mov rdx, r10
    rdx = v19910;

    // 0x1417fc5be: mov r9, rax
    r9 = v19897;

    // 0x1417fc5c1: xor r9, rsi
    r9 = v19957;

    // 0x1417fc5c8: mov rcx, r9
    rcx = v19968;

    // 0x1417fc5cf: mov r10, r9
    r10 = v19968;

    // 0x1417fc5fa: mov r10, rax
    r10 = v19897;

    // 0x1417fc5fd: xor r10, r9
    r10 = v20024;

    // 0x1417fc604: mov rcx, r10
    rcx = v20035;

    // 0x1417fc60b: mov r11, r10
    r11 = v20035;

    // 0x1417fc636: xor rax, r10
    rax = v20091;

    // 0x1417fc63d: mov rcx, rax
    rcx = v20100;

    // 0x1417fc644: mov r11, rax
    r11 = v20100;

    // 0x1417fc64e: or r9, rsi
    r9 = v20017;

    // 0x1417fc66a: or rax, r9
    rax = v20129;

    // 0x1417fc670: mov rsi, rcx
    rsi = v20177;

    // 0x1417fc696: and r12, rcx
    r12 = v20224;

    // 0x1417fc6a6: mov r10, rax
    r10 = v20233;

    // 0x1417fc6a9: xor r10, r9
    r10 = v20235;

    // 0x1417fc6b0: mov rcx, r10
    rcx = v20246;

    // 0x1417fc6b7: mov rdx, r10
    rdx = v20246;

    // 0x1417fc6d5: mov r9, rax
    r9 = v20233;

    // 0x1417fc6d8: xor r9, rsi
    r9 = v20293;

    // 0x1417fc6df: mov rcx, r9
    rcx = v20304;

    // 0x1417fc6e6: mov r10, r9
    r10 = v20304;

    // 0x1417fc711: mov r10, rax
    r10 = v20233;

    // 0x1417fc714: xor r10, r9
    r10 = v20360;

    // 0x1417fc71b: mov rcx, r10
    rcx = v20371;

    // 0x1417fc722: mov r11, r10
    r11 = v20371;

    // 0x1417fc74d: xor rax, r10
    rax = v20427;

    // 0x1417fc754: mov rcx, rax
    rcx = v20436;

    // 0x1417fc75b: mov r11, rax
    r11 = v20436;

    // 0x1417fc765: or r9, rsi
    r9 = v20353;

    // 0x1417fc781: or rax, r9
    rax = v20465;

    // 0x1417fc787: mov rsi, rcx
    rsi = v20513;

    // 0x1417fc791: mov rax, qword ptr [rbp - 0xb8]
    rax = v8791;

    // 0x1417fc7ae: and r12, rcx
    r12 = v20560;

    // 0x1417fc7be: mov r10, rax
    r10 = v20569;

    // 0x1417fc7c1: xor r10, r9
    r10 = v20571;

    // 0x1417fc7c8: mov rcx, r10
    rcx = v20582;

    // 0x1417fc7cf: mov rdx, r10
    rdx = v20582;

    // 0x1417fc7ed: mov r9, rax
    r9 = v20569;

    // 0x1417fc7f0: xor r9, rsi
    r9 = v20629;

    // 0x1417fc7f7: mov rcx, r9
    rcx = v20640;

    // 0x1417fc7fe: mov r10, r9
    r10 = v20640;

    // 0x1417fc829: mov r10, rax
    r10 = v20569;

    // 0x1417fc82c: xor r10, r9
    r10 = v20696;

    // 0x1417fc833: mov rcx, r10
    rcx = v20707;

    // 0x1417fc83a: mov r11, r10
    r11 = v20707;

    // 0x1417fc865: xor rax, r10
    rax = v20763;

    // 0x1417fc86c: mov rcx, rax
    rcx = v20772;

    // 0x1417fc873: mov r11, rax
    r11 = v20772;

    // 0x1417fc87d: or r9, rsi
    r9 = v20689;

    // 0x1417fc897: or rax, r9
    rax = v20801;

    // 0x1417fc8af: and r12, rbx
    r12 = v18241;

    // 0x1417fc8b2: or r12, rax
    r12 = 0xffffffffffffffff;

    // 0x1417fc8cd: mov rax, r13
    rax = v18292;

    // 0x1417fc8d3: mov rcx, rax
    rcx = v20896;

    // 0x1417fc8e0: add rcx, r15
    rcx = v20901;

    // 0x1417fc8e3: mov r11, qword ptr [rbp - 0x50]
    r11 = v15740;

    // 0x1417fc8e7: adc rsi, r11
    rsi = v20915;

    // 0x1417fc8ea: mov rax, qword ptr [rbp - 0x48]
    rax = v6005;

    // 0x1417fc8f6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v15620;

    // 0x1417fc8fa: add rdi, rcx
    rdi = v20947;

    // 0x1417fc8fd: mov r8, qword ptr [rbp - 0xf8]
    r8 = v15639;

    // 0x1417fc913: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2869;

    // 0x1417fc951: mov rax, qword ptr [rbp - 0x28]
    rax = v11852;

    // 0x1417fc95d: mov r14, rax
    r14 = v21062;

    // 0x1417fc978: mov rax, r13
    rax = v18292;

    // 0x1417fc988: sub r15, rcx
    r15 = v15732;

    // 0x1417fc98b: sbb r11, rsi
    r11 = v20931;

    // 0x1417fc98e: add rax, r15
    rax = v21081;

    // 0x1417fc991: adc r9, r11
    r9 = v21098;

    // 0x1417fc9a0: add rdi, rax
    rdi = v21153;

    // 0x1417fc9a6: mov edx, dword ptr [rbp - 0x188]
    rdx = t69;

    // 0x1417fc9ac: and dl, bl
    rdx = t70;

    // 0x1417fc9ae: mov ecx, dword ptr [rbp - 0x190]
    rcx = t71;

    // 0x1417fc9b4: and cl, dl
    rcx = t72;

    // 0x1417fc9bf: add r15, r13
    r15 = v18292;

    // 0x1417fc9c2: mov rbx, r13
    rbx = v18292;

    // 0x1417fc9c5: adc r11, r12
    r11 = v20879;

    // 0x1417fc9c8: sub r15, rax
    r15 = v21202;

    // 0x1417fc9cb: sbb r11, r9
    r11 = v21212;

    // 0x1417fc9da: add r15, rdi
    r15 = v21157;

    // 0x1417fc9eb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5001;

    // 0x1417fc9ef: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3356;

    // 0x1417fca16: add rax, rdx
    rax = v21295;

    // 0x1417fca23: imul rcx, rdx
    rcx = t73;

    // 0x1417fca27: add rcx, rsi
    rcx = v21323;

    // 0x1417fca2f: add rax, rcx
    rax = v21313;

    // 0x1417fca32: sub rsi, rcx
    rsi = v21309;

    // 0x1417fca3f: imul rcx, rdx
    rcx = t74;

    // 0x1417fca43: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6005;

    // 0x1417fca47: or rdx, qword ptr [rbp - 0x60]
    rdx = v5706;

    // 0x1417fca4f: add rax, rdx
    rax = v21339;

    // 0x1417fca52: add rcx, rsi
    rcx = v21357;

    // 0x1417fca55: sub rcx, rdx
    rcx = v21382;

    // 0x1417fca58: sub rsi, rdx
    rsi = v21347;

    // 0x1417fca60: add rax, rcx
    rax = v21374;

    // 0x1417fca63: sub rsi, rcx
    rsi = v21398;

    // 0x1417fca66: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12333;

    // 0x1417fca6e: add rsi, rax
    rsi = v21410;

    // 0x1417fca75: mov rax, qword ptr [rbp - 0x148]
    rax = v2839;

    // 0x1417fca7c: or rax, rcx
    rax = v21451;

    // 0x1417fca7f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10718;

    // 0x1417fca86: or rcx, rax
    rcx = v21453;

    // 0x1417fca89: mov rax, qword ptr [rbp - 0x348]
    rax = v10835;

    // 0x1417fca90: or rax, qword ptr [rbp - 0xf0]
    rax = v10939;

    // 0x1417fca97: or rax, rcx
    rax = v21462;

    // 0x1417fca9a: mov rcx, qword ptr [rbp - 0x338]
    rcx = v11172;

    // 0x1417fcaa1: or rcx, rax
    rcx = v21478;

    // 0x1417fcaa4: mov rax, qword ptr [rbp - 0xe0]
    rax = v11274;

    // 0x1417fcaab: or rax, qword ptr [rbp - 0xe8]
    rax = v11061;

    // 0x1417fcab2: or rax, rcx
    rax = v21487;

    // 0x1417fcab5: mov rcx, qword ptr [rbp - 0x328]
    rcx = v11502;

    // 0x1417fcabc: or rcx, rax
    rcx = v21503;

    // 0x1417fcabf: mov rax, qword ptr [rbp - 0x310]
    rax = v11839;

    // 0x1417fcac6: or rax, qword ptr [rbp - 0x318]
    rax = v11719;

    // 0x1417fcacd: or rax, rcx
    rax = v21512;

    // 0x1417fcad0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11947;

    // 0x1417fcad7: or rcx, rax
    rcx = v21528;

    // 0x1417fcada: mov rax, qword ptr [rbp - 0x320]
    rax = v11622;

    // 0x1417fcae1: or rax, qword ptr [rbp - 0x330]
    rax = v11398;

    // 0x1417fcae8: or rax, rcx
    rax = v21537;

    // 0x1417fcaeb: mov rcx, rax
    rcx = v21553;

    // 0x1417fcaf8: imul rax, rcx
    rax = v21562;

    // 0x1417fcb09: imul rcx, qword ptr [rbp - 0x130]
    rcx = v3369;

    // 0x1417fcb22: mov r14, qword ptr [rbp - 0x138]
    r14 = v3395;

    // 0x1417fcb29: mov rcx, r14
    rcx = v21595;

    // 0x1417fcb3a: mov rax, r14
    rax = v21595;

    // 0x1417fcb40: mov r13, rax
    r13 = v21607;

    // 0x1417fcb43: add rdx, rcx
    rdx = v21599;

    // 0x1417fcb46: mov r11, qword ptr [rbp - 0x140]
    r11 = v3382;

    // 0x1417fcb51: add rdi, rdx
    rdi = v21614;

    // 0x1417fcb60: or rax, qword ptr [rbp - 0x30]
    rax = v21652;

    // 0x1417fcb64: mov r8, rax
    r8 = v21654;

    // 0x1417fcb6a: mov rsi, rax
    rsi = v21663;

    // 0x1417fcb6d: mov rcx, rdx
    rcx = v21664;

    // 0x1417fcb74: or rcx, r8
    rcx = v21672;

    // 0x1417fcb81: mov r8, rcx
    r8 = v21676;

    // 0x1417fcb95: mov r15, rsi
    r15 = v21668;

    // 0x1417fcb9c: add rdx, r15
    rdx = v21700;

    // 0x1417fcb9f: add rdx, r8
    rdx = v21687;

    // 0x1417fcba2: add rax, r13
    rax = v21612;

    // 0x1417fcbb3: imul r9, r14
    r9 = 0x0;

    // 0x1417fcbc1: mov rax, r14
    rax = v21595;

    // 0x1417fcbc7: mov rdi, rax
    rdi = v21766;

    // 0x1417fcbca: add rdx, r9
    rdx = v21758;

    // 0x1417fcbcd: mov rax, r11
    rax = v21622;

    // 0x1417fcbd4: add rax, rdx
    rax = v21773;

    // 0x1417fcbd7: mov r8, rax
    r8 = v21787;

    // 0x1417fcbe8: mov rax, rsi
    rax = v21668;

    // 0x1417fcbee: mov r13, rdx
    r13 = v21806;

    // 0x1417fcbf5: add r13, r10
    r13 = v21812;

    // 0x1417fcbf8: add r13, rcx
    r13 = v21799;

    // 0x1417fcbfb: add rax, rdi
    rax = v21771;

    // 0x1417fcc05: adc r13, r8
    r13 = 0x0;

    // 0x1417fcc24: mov rdi, rax
    rdi = v21876;

    // 0x1417fcc27: xor rdi, rsi
    rdi = v21878;

    // 0x1417fcc2e: mov rcx, rdi
    rcx = v21889;

    // 0x1417fcc35: mov rdx, rdi
    rdx = v21889;

    // 0x1417fcc3c: shr rdx, cl
    rdx = v21904;

    // 0x1417fcc50: mov r8, rax
    r8 = v21876;

    // 0x1417fcc53: xor r8, rsi
    r8 = v21929;

    // 0x1417fcc5a: mov rcx, r8
    rcx = v21940;

    // 0x1417fcc61: mov rdi, r8
    rdi = v21940;

    // 0x1417fcc7f: mov r10, rax
    r10 = v21876;

    // 0x1417fcc82: xor r10, r8
    r10 = v21987;

    // 0x1417fcc89: mov rcx, r10
    rcx = v21998;

    // 0x1417fcc90: mov rsi, r10
    rsi = v21998;

    // 0x1417fccbb: xor rax, rdi
    rax = v22054;

    // 0x1417fccc2: mov rcx, rax
    rcx = v22063;

    // 0x1417fccc9: mov r8, rax
    r8 = v22063;

    // 0x1417fcce0: or rcx, r11
    rcx = v22029;

    // 0x1417fccfa: or rax, rcx
    rax = v22101;

    // 0x1417fcd00: mov rcx, qword ptr [rbp - 0x360]
    rcx = v6930;

    // 0x1417fcd1d: mov r11, rsi
    r11 = v22161;

    // 0x1417fcd20: xor r11, r8
    r11 = v22163;

    // 0x1417fcd27: mov rcx, r11
    rcx = v22174;

    // 0x1417fcd2e: mov r10, r11
    r10 = v22174;

    // 0x1417fcd38: movabs rdx, 0x275995dbb3b27359
    rdx = 0x275995dbb3b27359;

    // 0x1417fcd42: mov r15, rsi
    r15 = v22161;

    // 0x1417fcd45: xor r15, rdx
    r15 = v22203;

    // 0x1417fcd4c: mov rcx, r15
    rcx = v22214;

    // 0x1417fcd53: mov rdi, r15
    rdi = v22214;

    // 0x1417fcd85: mov r10, rsi
    r10 = v22161;

    // 0x1417fcd88: xor r10, r8
    r10 = v22281;

    // 0x1417fcd8f: mov rcx, r10
    rcx = v22292;

    // 0x1417fcd96: mov r15, r10
    r15 = v22292;

    // 0x1417fcdb7: or r8, r11
    r8 = v22274;

    // 0x1417fcdc4: xor rsi, r10
    rsi = v22355;

    // 0x1417fcdcb: mov rcx, rsi
    rcx = v22364;

    // 0x1417fcdd2: mov r11, rsi
    r11 = v22364;

    // 0x1417fcdf7: or rcx, r8
    rcx = v22348;

    // 0x1417fce24: mov r8, rsi
    r8 = v22478;

    // 0x1417fce27: xor r8, rdi
    r8 = v22480;

    // 0x1417fce2e: mov rcx, r8
    rcx = v22491;

    // 0x1417fce35: mov rax, r8
    rax = v22491;

    // 0x1417fce4c: mov r15, rsi
    r15 = v22478;

    // 0x1417fce4f: xor r15, r10
    r15 = v22527;

    // 0x1417fce56: mov rcx, r15
    rcx = v22538;

    // 0x1417fce5d: mov r8, r15
    r8 = v22538;

    // 0x1417fce7f: mov r10, rsi
    r10 = v22478;

    // 0x1417fce82: xor r10, rdi
    r10 = v22589;

    // 0x1417fce89: mov rcx, r10
    rcx = v22600;

    // 0x1417fce90: mov r15, r10
    r15 = v22600;

    // 0x1417fcebe: or rdi, rcx
    rdi = v22631;

    // 0x1417fcecb: xor rsi, r8
    rsi = v22672;

    // 0x1417fced2: mov rcx, rsi
    rcx = v22681;

    // 0x1417fced9: mov r10, rsi
    r10 = v22681;

    // 0x1417fcefc: or rax, rdi
    rax = v22665;

    // 0x1417fcf0b: mov rax, qword ptr [rbp - 0x350]
    rax = v8613;

    // 0x1417fcf2b: mov r10, rax
    r10 = v22786;

    // 0x1417fcf2e: xor r10, rdi
    r10 = v22788;

    // 0x1417fcf35: mov rcx, r10
    rcx = v22799;

    // 0x1417fcf3c: mov r8, r10
    r8 = v22799;

    // 0x1417fcf46: sub r11d, esi
    r11 = 0xffffffff;

    // 0x1417fcf5a: mov r10, rax
    r10 = v22786;

    // 0x1417fcf5d: xor r10, rdi
    r10 = v22847;

    // 0x1417fcf64: mov rcx, r10
    rcx = v22858;

    // 0x1417fcf6b: mov rsi, r10
    rsi = v22858;

    // 0x1417fcf78: imul rsi, rdi
    rsi = 0x8f6799c401ca3e07;

    // 0x1417fcf89: xor rdi, r8
    rdi = 0x0;

    // 0x1417fcf96: mov r10, rax
    r10 = v22786;

    // 0x1417fcf99: xor r10, r8
    r10 = v22914;

    // 0x1417fcfa0: mov rcx, r10
    rcx = v22925;

    // 0x1417fcfa7: mov r15, r10
    r15 = v22925;

    // 0x1417fcfc8: movabs r10, 0x2db6644e2d2e9ae5
    r10 = 0x2db6644e2d2e9ae5;

    // 0x1417fcfd2: xor rax, r10
    rax = v22981;

    // 0x1417fcfd5: imul rax, r10
    rax = 0xb8feb67c8a0450d9;

    // 0x1417fcfd9: mov rcx, rax
    rcx = v22990;

    // 0x1417fcfdc: shr rcx, 0x3c
    rcx = 0xb;

    // 0x1417fcfe0: mov r15, rax
    r15 = v22990;

    // 0x1417fcfea: or r8, rdi
    r8 = v22907;

    // 0x1417fcff0: imul r15, r10
    r15 = 0xd8b44f66f886be6b;

    // 0x1404365fb: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x140436600;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t75;
    *(uint8_t*)0x7fff001fee4e = t76;
    *(uint8_t*)0x7fff001fee4d = t77;
    *(uint8_t*)0x7fff001fee4c = t78;
    *(uint8_t*)0x7fff001fee4b = t79;
    *(uint8_t*)0x7fff001fee4a = t80;
    *(uint8_t*)0x7fff001fee49 = t81;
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
    *(uint8_t*)0x7fff001fee77 = t82;
    *(uint8_t*)0x7fff001fee76 = t83;
    *(uint8_t*)0x7fff001fee75 = t84;
    *(uint8_t*)0x7fff001fee74 = t85;
    *(uint8_t*)0x7fff001fee73 = t86;
    *(uint8_t*)0x7fff001fee72 = t87;
    *(uint8_t*)0x7fff001fee71 = t88;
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
    *(uint8_t*)0x7fff001fee97 = t89;
    *(uint8_t*)0x7fff001fee96 = t90;
    *(uint8_t*)0x7fff001fee95 = t91;
    *(uint8_t*)0x7fff001fee94 = t92;
    *(uint8_t*)0x7fff001fee93 = t93;
    *(uint8_t*)0x7fff001fee92 = t94;
    *(uint8_t*)0x7fff001fee91 = t95;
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
    *(uint8_t*)0x7fff001feecf = t96;
    *(uint8_t*)0x7fff001feece = t97;
    *(uint8_t*)0x7fff001feecd = t98;
    *(uint8_t*)0x7fff001feecc = t99;
    *(uint8_t*)0x7fff001feecb = t100;
    *(uint8_t*)0x7fff001feeca = t101;
    *(uint8_t*)0x7fff001feec9 = t102;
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
    *(uint8_t*)0x7fff001fee27 = t103;
    *(uint8_t*)0x7fff001fee26 = t104;
    *(uint8_t*)0x7fff001fee25 = t105;
    *(uint8_t*)0x7fff001fee24 = t106;
    *(uint8_t*)0x7fff001fee23 = t107;
    *(uint8_t*)0x7fff001fee22 = t108;
    *(uint8_t*)0x7fff001fee21 = t109;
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
    *(uint8_t*)0x7fff001fef2f = t110;
    *(uint8_t*)0x7fff001fef2e = t111;
    *(uint8_t*)0x7fff001fef2d = t112;
    *(uint8_t*)0x7fff001fef2c = t113;
    *(uint8_t*)0x7fff001fef2b = t114;
    *(uint8_t*)0x7fff001fef2a = t115;
    *(uint8_t*)0x7fff001fef29 = t116;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t117;
    *(uint8_t*)0x7fff001fef3e = t118;
    *(uint8_t*)0x7fff001fef3d = t119;
    *(uint8_t*)0x7fff001fef3c = t120;
    *(uint8_t*)0x7fff001fef3b = t121;
    *(uint8_t*)0x7fff001fef3a = t122;
    *(uint8_t*)0x7fff001fef39 = t123;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t124;
    *(uint8_t*)0x7fff001fef46 = t125;
    *(uint8_t*)0x7fff001fef45 = t126;
    *(uint8_t*)0x7fff001fef44 = t127;
    *(uint8_t*)0x7fff001fef43 = t128;
    *(uint8_t*)0x7fff001fef42 = t129;
    *(uint8_t*)0x7fff001fef41 = t130;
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
    *(uint8_t*)0x7fff001fef67 = t131;
    *(uint8_t*)0x7fff001fef66 = t132;
    *(uint8_t*)0x7fff001fef65 = t133;
    *(uint8_t*)0x7fff001fef64 = t134;
    *(uint8_t*)0x7fff001fef63 = t135;
    *(uint8_t*)0x7fff001fef62 = t136;
    *(uint8_t*)0x7fff001fef61 = t137;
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
    *(uint8_t*)0x7fff001fef97 = t138;
    *(uint8_t*)0x7fff001fef96 = t139;
    *(uint8_t*)0x7fff001fef95 = t140;
    *(uint8_t*)0x7fff001fef94 = t141;
    *(uint8_t*)0x7fff001fef93 = t142;
    *(uint8_t*)0x7fff001fef92 = t143;
    *(uint8_t*)0x7fff001fef91 = t144;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t145;
    *(uint8_t*)0x7fff001fef9e = t146;
    *(uint8_t*)0x7fff001fef9d = t147;
    *(uint8_t*)0x7fff001fef9c = t148;
    *(uint8_t*)0x7fff001fef9b = t149;
    *(uint8_t*)0x7fff001fef9a = t150;
    *(uint8_t*)0x7fff001fef99 = t151;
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
    *(uint8_t*)0x7fff001fefb7 = t152;
    *(uint8_t*)0x7fff001fefb6 = t153;
    *(uint8_t*)0x7fff001fefb5 = t154;
    *(uint8_t*)0x7fff001fefb4 = t155;
    *(uint8_t*)0x7fff001fefb3 = t156;
    *(uint8_t*)0x7fff001fefb2 = t157;
    *(uint8_t*)0x7fff001fefb1 = t158;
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

    // 0x14043660a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14135d95f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x3c;
    *(uint8_t*)0x7fff001fee46 = 0x84;
    *(uint8_t*)0x7fff001fee45 = 0xea;
    *(uint8_t*)0x7fff001fee44 = 0x58;
    *(uint8_t*)0x7fff001fee43 = 0xf3;
    *(uint8_t*)0x7fff001fee42 = 0x36;
    *(uint8_t*)0x7fff001fee41 = 0x79;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14135d970: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x3e;
    *(uint8_t*)0x7fff001fefde = 0x4d;
    *(uint8_t*)0x7fff001fefdd = 0xb0;
    *(uint8_t*)0x7fff001fefdc = 0x49;
    *(uint8_t*)0x7fff001fefdb = 0xbe;
    *(uint8_t*)0x7fff001fefda = 0x57;
    *(uint8_t*)0x7fff001fefd9 = 0x9b;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417f907f: push rbp
    *(uint8_t*)0x7fff001fee37 = t131;
    *(uint8_t*)0x7fff001fee36 = t132;
    *(uint8_t*)0x7fff001fee35 = t133;
    *(uint8_t*)0x7fff001fee34 = t134;
    *(uint8_t*)0x7fff001fee33 = t135;
    *(uint8_t*)0x7fff001fee32 = t136;
    *(uint8_t*)0x7fff001fee31 = t137;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417f9092: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x1;
    *(uint8_t*)0x7fff001febe3 = 0x40;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x3d;
    *(uint64_t*)0x7fff001febe0 = v2792;

    // 0x1417f90a9: mov qword ptr [rbp - 0x3f0], rdx
    *(uint8_t*)0x7fff001fea47 = t159;
    *(uint8_t*)0x7fff001fea46 = t160;
    *(uint8_t*)0x7fff001fea45 = t161;
    *(uint8_t*)0x7fff001fea44 = t162;
    *(uint8_t*)0x7fff001fea43 = t163;
    *(uint8_t*)0x7fff001fea42 = t164;
    *(uint8_t*)0x7fff001fea41 = t165;
    *(uint64_t*)0x7fff001fea40 = v2807;

    // 0x1417f90c4: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7c6fd831a641bced;

    // 0x1417f90cb: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v2839;

    // 0x1417f90de: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7c6fd831a641bcee;

    // 0x1417f90e8: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2869;

    // 0x1417f910b: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2897;

    // 0x1417f910f: mov qword ptr [rbp - 0x230], r15
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v2805;

    // 0x1417f91e0: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3134;

    // 0x1417f91f4: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v2984;

    // 0x1417f921a: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3114;

    // 0x1417f922b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3231;

    // 0x1417f925c: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v3116;

    // 0x1417f9266: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x3c;
    *(uint8_t*)0x7fff001febee = 0x84;
    *(uint8_t*)0x7fff001febed = 0xea;
    *(uint8_t*)0x7fff001febec = 0x58;
    *(uint8_t*)0x7fff001febeb = 0xf3;
    *(uint8_t*)0x7fff001febea = 0x36;
    *(uint8_t*)0x7fff001febe9 = 0x79;
    *(uint64_t*)0x7fff001febe8 = v3304;

    // 0x1417f9271: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t166;
    *(uint8_t*)0x7fff001fedbe = t167;
    *(uint8_t*)0x7fff001fedbd = t168;
    *(uint8_t*)0x7fff001fedbc = t169;
    *(uint8_t*)0x7fff001fedbb = t170;
    *(uint8_t*)0x7fff001fedba = t171;
    *(uint8_t*)0x7fff001fedb9 = t172;
    *(uint64_t*)0x7fff001fedb8 = v3317;

    // 0x1417f9279: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3330;

    // 0x1417f9284: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v3343;

    // 0x1417f928f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t173;
    *(uint8_t*)0x7fff001fed16 = t174;
    *(uint8_t*)0x7fff001fed15 = t175;
    *(uint8_t*)0x7fff001fed14 = t176;
    *(uint8_t*)0x7fff001fed13 = t177;
    *(uint8_t*)0x7fff001fed12 = t178;
    *(uint8_t*)0x7fff001fed11 = t179;
    *(uint64_t*)0x7fff001fed10 = v3356;

    // 0x1417f929a: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t180;
    *(uint8_t*)0x7fff001fed06 = t181;
    *(uint8_t*)0x7fff001fed05 = t182;
    *(uint8_t*)0x7fff001fed04 = t183;
    *(uint8_t*)0x7fff001fed03 = t184;
    *(uint8_t*)0x7fff001fed02 = t185;
    *(uint8_t*)0x7fff001fed01 = t186;
    *(uint64_t*)0x7fff001fed00 = v3369;

    // 0x1417f92a5: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3382;

    // 0x1417f92b0: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3395;

    // 0x1417f92be: mov qword ptr [rbp - 0x3c8], rcx
    *(uint8_t*)0x7fff001fea6f = t187;
    *(uint8_t*)0x7fff001fea6e = t188;
    *(uint8_t*)0x7fff001fea6d = t189;
    *(uint8_t*)0x7fff001fea6c = t190;
    *(uint8_t*)0x7fff001fea6b = t191;
    *(uint8_t*)0x7fff001fea6a = t192;
    *(uint8_t*)0x7fff001fea69 = t193;
    *(uint64_t*)0x7fff001fea68 = v3408;

    // 0x1417f92d3: mov qword ptr [rbp - 0x3e0], rcx
    *(uint8_t*)0x7fff001fea57 = t194;
    *(uint8_t*)0x7fff001fea56 = t195;
    *(uint8_t*)0x7fff001fea55 = t196;
    *(uint8_t*)0x7fff001fea54 = t197;
    *(uint8_t*)0x7fff001fea53 = t198;
    *(uint8_t*)0x7fff001fea52 = t199;
    *(uint8_t*)0x7fff001fea51 = t200;
    *(uint64_t*)0x7fff001fea50 = v3423;

    // 0x1417f92e1: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v3436;

    // 0x1417f92ef: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = t201;
    *(uint8_t*)0x7fff001feb3e = t202;
    *(uint8_t*)0x7fff001feb3d = t203;
    *(uint8_t*)0x7fff001feb3c = t204;
    *(uint8_t*)0x7fff001feb3b = t205;
    *(uint8_t*)0x7fff001feb3a = t206;
    *(uint8_t*)0x7fff001feb39 = t207;
    *(uint64_t*)0x7fff001feb38 = v3449;

    // 0x1417f92fd: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3462;

    // 0x1417f930b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3475;

    // 0x1417f9319: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t208;
    *(uint8_t*)0x7fff001febfe = t209;
    *(uint8_t*)0x7fff001febfd = t210;
    *(uint8_t*)0x7fff001febfc = t211;
    *(uint8_t*)0x7fff001febfb = t212;
    *(uint8_t*)0x7fff001febfa = t213;
    *(uint8_t*)0x7fff001febf9 = t214;
    *(uint64_t*)0x7fff001febf8 = v3488;

    // 0x1417f9327: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3501;

    // 0x1417f9335: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3514;

    // 0x1417f936d: mov dword ptr [rbp - 0x1c8], edx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x1;
    *(uint32_t*)0x7fff001fec68 = 0x1;

    // 0x1417f939c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3616;

    // 0x1417f93cf: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3587;

    // 0x1417f93d3: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3421;

    // 0x1417f93da: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3705;

    // 0x1417f941e: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3799;

    // 0x1417f948d: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3672;

    // 0x1417f94ec: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4049;

    // 0x1417f955a: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x9142f02cdf245bc6;

    // 0x1417f9579: mov byte ptr [rbp - 0xa], al
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x1417f9584: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4214;

    // 0x1417f9593: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v4229;

    // 0x1417f9625: mov qword ptr [rbp - 0x3d8], rsi
    *(uint8_t*)0x7fff001fea5f = t215;
    *(uint8_t*)0x7fff001fea5e = t216;
    *(uint8_t*)0x7fff001fea5d = t217;
    *(uint8_t*)0x7fff001fea5c = t218;
    *(uint8_t*)0x7fff001fea5b = t219;
    *(uint8_t*)0x7fff001fea5a = t220;
    *(uint8_t*)0x7fff001fea59 = t221;
    *(uint64_t*)0x7fff001fea58 = v4386;

    // 0x1417f9660: mov qword ptr [rbp - 0x3a8], rdx
    *(uint8_t*)0x7fff001fea8f = 0xbc;
    *(uint8_t*)0x7fff001fea8e = 0x68;
    *(uint8_t*)0x7fff001fea8d = 0x1a;
    *(uint8_t*)0x7fff001fea8c = 0xd4;
    *(uint8_t*)0x7fff001fea8b = 0xed;
    *(uint8_t*)0x7fff001fea8a = 0xeb;
    *(uint8_t*)0x7fff001fea89 = 0xed;
    *(uint64_t*)0x7fff001fea88 = v4472;

    // 0x1417f968b: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x1;
    *(uint8_t*)0x7fff001fea93 = 0x40;
    *(uint8_t*)0x7fff001fea92 = 0xd;
    *(uint8_t*)0x7fff001fea91 = 0x4b;
    *(uint64_t*)0x7fff001fea90 = v4512;

    // 0x1417f9759: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t222;
    *(uint8_t*)0x7fff001fede6 = t223;
    *(uint8_t*)0x7fff001fede5 = t224;
    *(uint8_t*)0x7fff001fede4 = t225;
    *(uint8_t*)0x7fff001fede3 = t226;
    *(uint8_t*)0x7fff001fede2 = t227;
    *(uint8_t*)0x7fff001fede1 = t228;
    *(uint64_t*)0x7fff001fede0 = v4733;

    // 0x1417f9760: mov qword ptr [rbp - 0x2f0], r12
    *(uint8_t*)0x7fff001feb47 = t229;
    *(uint8_t*)0x7fff001feb46 = t230;
    *(uint8_t*)0x7fff001feb45 = t231;
    *(uint8_t*)0x7fff001feb44 = t232;
    *(uint8_t*)0x7fff001feb43 = t233;
    *(uint8_t*)0x7fff001feb42 = t234;
    *(uint8_t*)0x7fff001feb41 = t235;
    *(uint64_t*)0x7fff001feb40 = v4748;

    // 0x1417f9782: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1417f97c2: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1417f9809: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd4936c523a1ec9d3;

    // 0x1417f9813: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1417f983f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5001;

    // 0x1417f984d: mov qword ptr [rbp - 0x3d0], r9
    *(uint8_t*)0x7fff001fea67 = 0xe4;
    *(uint8_t*)0x7fff001fea66 = 0x27;
    *(uint8_t*)0x7fff001fea65 = 0x5;
    *(uint8_t*)0x7fff001fea64 = 0x57;
    *(uint8_t*)0x7fff001fea63 = 0xda;
    *(uint8_t*)0x7fff001fea62 = 0xe3;
    *(uint8_t*)0x7fff001fea61 = 0x63;
    *(uint64_t*)0x7fff001fea60 = v5032;

    // 0x1417f985d: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4771;

    // 0x1417f98d3: mov qword ptr [rbp - 0x2c0], r13
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v5187;

    // 0x1417f98ed: cmp r9, rax
    *(bytes<0>*)<sym> = 0x137d98bc68e7f6e1;

    // 0x1417f98f3: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v5230;

    // 0x1417f98fe: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1417f993f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x91ee0aac8012cd3e;

    // 0x1417f9945: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v5331;

    // 0x1417f9953: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5344;

    // 0x1417f999a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa3784e74d3c0a8f1;

    // 0x1417f99a0: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v5450;

    // 0x1417f99ae: mov dword ptr [rbp - 0x17c], esi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x1417f99e3: mov qword ptr [rbp - 0x3b8], rdi
    *(uint8_t*)0x7fff001fea7f = 0xc2;
    *(uint8_t*)0x7fff001fea7e = 0xd8;
    *(uint8_t*)0x7fff001fea7d = 0x66;
    *(uint8_t*)0x7fff001fea7c = 0x3f;
    *(uint8_t*)0x7fff001fea7b = 0xaf;
    *(uint8_t*)0x7fff001fea7a = 0xda;
    *(uint8_t*)0x7fff001fea79 = 0x1a;
    *(uint64_t*)0x7fff001fea78 = v5525;

    // 0x1417f9a63: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5671;

    // 0x1417f9a6b: mov qword ptr [rbp - 0x2a0], r11
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v5689;

    // 0x1417f9a78: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5706;

    // 0x1417f9a8f: mov qword ptr [rbp - 0x278], r10
    *(uint8_t*)0x7fff001febbf = 0xc6;
    *(uint8_t*)0x7fff001febbe = 0xac;
    *(uint8_t*)0x7fff001febbd = 0xaa;
    *(uint8_t*)0x7fff001febbc = 0xf5;
    *(uint8_t*)0x7fff001febbb = 0xb8;
    *(uint8_t*)0x7fff001febba = 0x80;
    *(uint8_t*)0x7fff001febb9 = 0xdf;
    *(uint64_t*)0x7fff001febb8 = v5724;

    // 0x1417f9a9d: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v5755;

    // 0x1417f9ab3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2f8bb224b0674450;

    // 0x1417f9af7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcad6d83935af88a0;

    // 0x1417f9b37: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf3eae074704d00ca;

    // 0x1417f9b75: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6005;

    // 0x1417f9b83: mov qword ptr [rbp - 0x3b0], rdi
    *(uint8_t*)0x7fff001fea87 = 0x83;
    *(uint8_t*)0x7fff001fea86 = 0x67;
    *(uint8_t*)0x7fff001fea85 = 0x52;
    *(uint8_t*)0x7fff001fea84 = 0x8;
    *(uint8_t*)0x7fff001fea83 = 0x2d;
    *(uint8_t*)0x7fff001fea82 = 0xf3;
    *(uint8_t*)0x7fff001fea81 = 0xa8;
    *(uint64_t*)0x7fff001fea80 = v6036;

    // 0x1417f9b8e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6054;

    // 0x1417f9bdf: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v6126;

    // 0x1417f9bf0: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v6148;

    // 0x1417f9c0e: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v6195;

    // 0x1417f9c28: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6238;

    // 0x1417f9c47: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v6283;

    // 0x1417f9c5c: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v6317;

    // 0x1417f9c7e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6360;

    // 0x1417f9cba: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v6419;

    // 0x1417f9d0f: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v6539;

    // 0x1417f9d1d: mov qword ptr [rbp - 0x370], r12
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v6556;

    // 0x1417f9d24: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6146;

    // 0x1417f9d32: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v6587;

    // 0x1417f9d5f: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v6655;

    // 0x1417f9d95: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v6742;

    // 0x1417f9da4: mov qword ptr [rbp - 0x380], r11
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v6759;

    // 0x1417f9dae: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = 0x41;
    *(uint8_t*)0x7fff001fec0e = 0x99;
    *(uint8_t*)0x7fff001fec0d = 0xd2;
    *(uint8_t*)0x7fff001fec0c = 0xad;
    *(uint8_t*)0x7fff001fec0b = 0x4f;
    *(uint8_t*)0x7fff001fec0a = 0xb;
    *(uint8_t*)0x7fff001fec09 = 0x38;
    *(uint64_t*)0x7fff001fec08 = v6777;

    // 0x1417f9dc4: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0xd3b619b1;

    // 0x1417f9dec: mov qword ptr [rbp - 0x368], rsi
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v6880;

    // 0x1417f9df3: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417f9df9: cmp bl, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417f9e00: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v6930;

    // 0x1417f9e43: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v6998;

    // 0x1417f9e6c: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417f9e72: cmp bl, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417f9e79: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7112;

    // 0x1417f9ead: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v7176;

    // 0x1417f9ee8: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417f9eee: cmp bl, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417f9ef6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7299;

    // 0x1417f9f22: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v7347;

    // 0x1417f9f52: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1417f9f56: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417f9f5c: cmp bl, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417f9f63: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7465;

    // 0x1417f9fd2: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v7590;

    // 0x1417f9fe3: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v7616;

    // 0x1417fa019: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v7690;

    // 0x1417fa030: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa036: cmp bl, dl
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa04d: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v6102;

    // 0x1417fa064: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v7832;

    // 0x1417fa07d: mov dword ptr [rbp - 0x1d8], ecx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1417fa083: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa087: cmp bl, dl
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa08f: mov dword ptr [rbp - 0x1d4], eax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1417fa0f3: mov dword ptr [rbp - 0x184], esi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x1417fa0f9: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa0ff: cmp bl, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa106: mov dword ptr [rbp - 0x180], eax
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1417fa131: mov dword ptr [rbp - 0x170], esi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1417fa15b: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa161: cmp bl, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa16a: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1417fa195: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v8321;

    // 0x1417fa1b7: mov byte ptr [rbp - 5], sil
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1417fa1bb: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa1c1: cmp bl, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa1c8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8428;

    // 0x1417fa22d: mov qword ptr [rbp - 0x358], rsi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v8563;

    // 0x1417fa234: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa23a: cmp bl, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa242: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v8613;

    // 0x1417fa276: mov qword ptr [rbp - 0x2b0], rdx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v8675;

    // 0x1417fa2a7: mov byte ptr [rbp - 9], sil
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x1417fa2ab: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa2b1: cmp bl, al
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa2b8: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v8791;

    // 0x1417fa2e8: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v8846;

    // 0x1417fa319: mov byte ptr [rbp - 7], dl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1417fa31c: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa320: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa329: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8962;

    // 0x1417fa392: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v9085;

    // 0x1417fa3cf: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa3d4: cmp bl, dl
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa405: mov qword ptr [rbp - 0x260], rdi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v9286;

    // 0x1417fa418: mov dword ptr [rbp - 0x1b8], r13d
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1417fa41f: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa426: cmp bl, sil
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa42f: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v9364;

    // 0x1417fa43a: mov dword ptr [rbp - 0x1b4], edx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x1417fa443: mov dword ptr [rbp - 0x16c], edx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x1417fa48b: mov dword ptr [rbp - 0x178], r9d
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1417fa492: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa498: cmp bl, cl
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa4a7: mov dword ptr [rbp - 0x174], ecx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x1417fa4ee: mov dword ptr [rbp - 0x1d0], esi
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1417fa4f4: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa4fa: cmp bl, cl
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa509: mov dword ptr [rbp - 0x1cc], ecx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x1417fa540: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v9813;

    // 0x1417fa547: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa54d: cmp bl, cl
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa562: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v9872;

    // 0x1417fa5ae: mov qword ptr [rbp - 0x2c8], r9
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v9985;

    // 0x1417fa5b5: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa5bb: cmp bl, cl
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa5d0: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v10044;

    // 0x1417fa624: mov qword ptr [rbp - 0x2d8], r11
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v10166;

    // 0x1417fa62b: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa631: cmp bl, cl
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa646: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v10225;

    // 0x1417fa699: mov qword ptr [rbp - 0x2e8], r11
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v10345;

    // 0x1417fa6a0: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa6a6: cmp bl, cl
    *(bytes<0>*)<sym> = 0x10;

    // 0x1417fa6bb: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v10404;

    // 0x1417fa74d: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x6f;
    *(uint8_t*)0x7fff001fece6 = 0x9f;
    *(uint8_t*)0x7fff001fece5 = 0x5f;
    *(uint8_t*)0x7fff001fece4 = 0x19;
    *(uint8_t*)0x7fff001fece3 = 0x78;
    *(uint8_t*)0x7fff001fece2 = 0xfa;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v10578;

    // 0x1417fa79e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10666;

    // 0x1417fa7bb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa7c1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10718;

    // 0x1417fa7cf: mov dword ptr [rbp - 0x1c4], r8d
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint32_t*)0x7fff001fec6c = 0x1;

    // 0x1417fa81d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa824: mov qword ptr [rbp - 0x348], r10
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v10835;

    // 0x1417fa830: mov dword ptr [rbp - 0x1c0], ebx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x1;
    *(uint32_t*)0x7fff001fec70 = 0x1;

    // 0x1417fa871: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa878: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10939;

    // 0x1417fa882: mov dword ptr [rbp - 0x1bc], edx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint32_t*)0x7fff001fec74 = 0x1;

    // 0x1417fa8d5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa8db: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11061;

    // 0x1417fa8e6: mov dword ptr [rbp - 0x1b0], esi
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x1;
    *(uint32_t*)0x7fff001fec80 = 0x1;

    // 0x1417fa92c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa932: mov qword ptr [rbp - 0x338], rdx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v11172;

    // 0x1417fa93d: mov dword ptr [rbp - 0x1ac], esi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint32_t*)0x7fff001fec84 = 0x1;

    // 0x1417fa97e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa985: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11274;

    // 0x1417fa992: mov dword ptr [rbp - 0x1a8], ebx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x1;
    *(uint32_t*)0x7fff001fec88 = 0x1;

    // 0x1417fa9e4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fa9ea: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v11398;

    // 0x1417fa9f5: mov dword ptr [rbp - 0x1a4], esi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint32_t*)0x7fff001fec8c = 0x1;

    // 0x1417faa39: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417faa3f: mov qword ptr [rbp - 0x328], rdx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v11502;

    // 0x1417faa4d: mov dword ptr [rbp - 0x1a0], r8d
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x1;
    *(uint32_t*)0x7fff001fec90 = 0x1;

    // 0x1417faa96: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417faa9c: mov qword ptr [rbp - 0x320], rdx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v11622;

    // 0x1417faaa7: mov dword ptr [rbp - 0x19c], esi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint32_t*)0x7fff001fec94 = 0x1;

    // 0x1417faae8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417faaee: mov qword ptr [rbp - 0x318], rdx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v11719;

    // 0x1417faafd: mov dword ptr [rbp - 0x198], ecx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x1;
    *(uint32_t*)0x7fff001fec98 = 0x1;

    // 0x1417fab46: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fab4c: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v11839;

    // 0x1417fab59: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v11852;

    // 0x1417fab97: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417fab9d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11947;

    // 0x1417fabaa: mov dword ptr [rbp - 0x194], esi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint32_t*)0x7fff001fec9c = 0x1;

    // 0x1417fabe7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12022;

    // 0x1417fac38: cmp rdx, rcx
    *(bytes<0>*)<sym> = t236;

    // 0x1417fac3f: mov ebx, esi
    *(bytes<0>*)<sym> = t237;

    // 0x1417fac41: mov dword ptr [rbp - 0x190], esi
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = t238;
    *(uint32_t*)0x7fff001feca0 = t237;

    // 0x1417fac87: cmp rdi, rcx
    *(bytes<0>*)<sym> = t239;

    // 0x1417fac8e: mov ebx, esi
    *(bytes<0>*)<sym> = t240;

    // 0x1417fac90: mov dword ptr [rbp - 0x18c], esi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = t241;
    *(uint32_t*)0x7fff001feca4 = t240;

    // 0x1417faccf: cmp r8, rcx
    *(bytes<0>*)<sym> = t242;

    // 0x1417facdb: mov dword ptr [rbp - 0x188], esi
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = t243;
    *(uint32_t*)0x7fff001feca8 = t244;

    // 0x1417face3: and ecx, esi
    *(bytes<0>*)<sym> = t245;

    // 0x1417facea: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12333;

    // 0x1417fad71: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x3;
    *(uint8_t*)0x7fff001fedde = 0x31;
    *(uint8_t*)0x7fff001feddd = 0x95;
    *(uint8_t*)0x7fff001feddc = 0x4e;
    *(uint8_t*)0x7fff001feddb = 0xab;
    *(uint8_t*)0x7fff001fedda = 0xb7;
    *(uint8_t*)0x7fff001fedd9 = 0x59;
    *(uint64_t*)0x7fff001fedd8 = v12511;

    // 0x1417fadaf: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12559;

    // 0x1417fae32: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t246;
    *(uint8_t*)0x7fff001fede6 = t247;
    *(uint8_t*)0x7fff001fede5 = t248;
    *(uint8_t*)0x7fff001fede4 = t249;
    *(uint8_t*)0x7fff001fede3 = t250;
    *(uint8_t*)0x7fff001fede2 = t251;
    *(uint8_t*)0x7fff001fede1 = t252;
    *(uint64_t*)0x7fff001fede0 = v12732;

    // 0x1417faefd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v12977;

    // 0x1417fb6d9: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t253;
    *(uint8_t*)0x7fff001feda6 = t254;
    *(uint8_t*)0x7fff001feda5 = t255;
    *(uint8_t*)0x7fff001feda4 = t256;
    *(uint8_t*)0x7fff001feda3 = t257;
    *(uint8_t*)0x7fff001feda2 = t258;
    *(uint8_t*)0x7fff001feda1 = t259;
    *(uint64_t*)0x7fff001feda0 = v15407;

    // 0x1417fb74c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15511;

    // 0x1417fb755: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v15536;

    // 0x1417fb7a6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v15620;

    // 0x1417fb7ad: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v15639;

    // 0x1417fb802: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v15740;

    // 0x1417fc12f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v18530;

    // 0x1417fc22c: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v18821;

    // 0x1417fc23d: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x1417fc34c: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1417fc45b: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x1417fc56b: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v19850;

    // 0x1417fc673: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20177;

    // 0x1417fc78a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20513;

    // 0x1417fc8a2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20844;

    // 0x1417fc994: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21069;

    // 0x1417fc9a6: mov edx, dword ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = t244;

    // 0x1417fc9ae: mov ecx, dword ptr [rbp - 0x190]
    *(bytes<0>*)<sym> = t237;

    // 0x1417fc9ce: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21195;

    // 0x1417fc9dd: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v21255;

    // 0x1417fc9e7: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21274;

    // 0x1417fca71: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t260;
    *(uint8_t*)0x7fff001fedf6 = t261;
    *(uint8_t*)0x7fff001fedf5 = t262;
    *(uint8_t*)0x7fff001fedf4 = t263;
    *(uint8_t*)0x7fff001fedf3 = t264;
    *(uint8_t*)0x7fff001fedf2 = t265;
    *(uint8_t*)0x7fff001fedf1 = t266;
    *(uint64_t*)0x7fff001fedf0 = v21432;

    // 0x1417fcb11: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t267;
    *(uint8_t*)0x7fff001fecee = t268;
    *(uint8_t*)0x7fff001feced = t269;
    *(uint8_t*)0x7fff001fecec = t270;
    *(uint8_t*)0x7fff001feceb = t271;
    *(uint8_t*)0x7fff001fecea = t272;
    *(uint8_t*)0x7fff001fece9 = t273;
    *(uint64_t*)0x7fff001fece8 = v21578;

    // 0x1417fcba5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v21720;

    // 0x1417fcbaf: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21739;

    // 0x1417fcbfe: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21832;
```
