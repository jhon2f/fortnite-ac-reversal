# Devirtualized pseudocode — chain bdll_1803b0a78

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b0a78` |
| seed | `0x2e2163e381caf719` |
| insns_emulated | `1017` |
| expected_insns | `925` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 910 |
| raw mem_writes | 1139 |
| stmts after lifting | 2049 |
| constant-only writes before fold | 1263 |
| constant-only writes after fold  | 1263 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 583 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x46e406f6d5ae7018
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2846)
    t2 = (v3370 - v2846)
    t3 = (v3525 + v3532)
    t4 = (v3534 - v3505)
    t5 = (v3550 + v3542)
    t6 = (v3860 + v3532)
    t7 = (v3867 - v3816)
    t8 = (v3902 + v3894)
    t9 = (v3959 - v2846)
   t10 = (v2846 - v3957)
   t11 = (v3997 - v3990)
   t12 = (v4015 + v4007)
   t13 = (v3990 + v4005)
   t14 = (v4975 ^ v4971)
   t15 = (v4977 * v4971)
   t16 = (v4988 >> 0x3c)
   t17 = (v4997 >> 0x20)
   t18 = (v4999 >> (zext<64>(extract<7:0>(v4990)) & 0x3f))
   t19 = (v5006 ^ v4984)
   t20 = (v5021 * v4971)
   t21 = (v5034 ^ v5032)
   t22 = (v5036 * v5032)
   t23 = (v5047 >> 0x3c)
   t24 = (v5056 >> 0x20)
   t25 = (v5058 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
   t26 = (v5065 ^ v5043)
   t27 = (v5072 * v5032)
   t28 = (v5028 ^ v5079)
   t29 = (v5090 ^ v5083)
   t30 = (v5101 ^ v5099)
   t31 = (v5103 * v5099)
   t32 = (v5114 >> 0x3c)
   t33 = (v5123 >> 0x20)
   t34 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t35 = (v5132 ^ v5110)
   t36 = (v5139 * v5099)
   t37 = (v5146 ^ v5079)
   t38 = (v5159 ^ v5157)
   t39 = (v5161 * v5157)
   t40 = (v5172 >> 0x3c)
   t41 = (v5181 >> 0x20)
   t42 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t43 = (v5197 ^ v5150)
   t44 = (v5199 | v5092)
   t45 = (v5190 ^ v5168)
   t46 = (v5213 * v5157)
   t47 = (v5220 ^ v5079)
   t48 = (v5231 ^ v5224)
   t49 = (v5233 | v5206)
   t50 = concat(0x0, ((v5301 == 1) ? 0x1 : 0x0))
   t51 = (v5307 ^ v5305)
   t52 = (v5309 * v5305)
   t53 = (v5320 >> 0x3c)
   t54 = (v5329 >> 0x20)
   t55 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
   t56 = (v5338 ^ v5316)
   t57 = (v5365 * v5305)
   t58 = (v5372 ^ v5079)
   t59 = (v5441 + v5391)
   t60 = (v6409 - v6391)
   t61 = (v6411 - v6333)
   t62 = (v6427 + v6419)
   t63 = (v6437 - v6439)
   t64 = (v6493 + v6401)
   t65 = (v6401 - v6439)
   t66 = (v6634 - v6636)
   t67 = (v6638 + v6646)
   t68 = (v6883 - v3011)
   t69 = (v6885 - v6342)
   t70 = (v6903 + v6901)
   t71 = (v6666 + v6913)
   t72 = (v6973 - v6975)
   t73 = (v6991 - v6989)
   t74 = (v7191 - v7167)
   t75 = (v7211 + v7209)
   t76 = (v7621 * v7619)
   t77 = (v7627 >> 0x20)
   t78 = (v7636 >> 0x3c)
   t79 = (v7629 >> (zext<64>(extract<7:0>(v7638)) & 0x3f))
   t80 = (v7645 ^ v7623)
   t81 = (v7652 * v7619)
   t82 = (v7659 ^ v7617)
   t83 = (v7670 * v7663)
   t84 = (v7676 ^ v7672)
   t85 = (v7663 * v7693)
   t86 = (v7699 ^ v7695)
   t87 = (v7718 * v7615)
   t88 = extract<127:64>((zext<?>(v7718) * 0x916a9618))
   t89 = extract<63:0>(bvudiv(concat(v7721, v7720), 0x0))
   t90 = extract<63:0>(bvurem(concat(v7721, v7720), 0x0))
   t91 = extract<63:56>(v2059)
   t92 = extract<55:48>(v2059)
   t93 = extract<47:40>(v2059)
   t94 = extract<39:32>(v2059)
   t95 = extract<31:24>(v2059)
   t96 = extract<23:16>(v2059)
   t97 = extract<15:8>(v2059)
   t98 = extract<63:56>(v2050)
   t99 = extract<55:48>(v2050)
  t100 = extract<47:40>(v2050)
  t101 = extract<39:32>(v2050)
  t102 = extract<31:24>(v2050)
  t103 = extract<23:16>(v2050)
  t104 = extract<15:8>(v2050)
  t105 = extract<63:56>(v2056)
  t106 = extract<55:48>(v2056)
  t107 = extract<47:40>(v2056)
  t108 = extract<39:32>(v2056)
  t109 = extract<31:24>(v2056)
  t110 = extract<23:16>(v2056)
  t111 = extract<15:8>(v2056)
  t112 = extract<63:56>(v2048)
  t113 = extract<55:48>(v2048)
  t114 = extract<47:40>(v2048)
  t115 = extract<39:32>(v2048)
  t116 = extract<31:24>(v2048)
  t117 = extract<23:16>(v2048)
  t118 = extract<15:8>(v2048)
  t119 = extract<63:56>(v2049)
  t120 = extract<55:48>(v2049)
  t121 = extract<47:40>(v2049)
  t122 = extract<39:32>(v2049)
  t123 = extract<31:24>(v2049)
  t124 = extract<23:16>(v2049)
  t125 = extract<15:8>(v2049)
  t126 = extract<63:56>(v2055)
  t127 = extract<55:48>(v2055)
  t128 = extract<47:40>(v2055)
  t129 = extract<39:32>(v2055)
  t130 = extract<31:24>(v2055)
  t131 = extract<23:16>(v2055)
  t132 = extract<15:8>(v2055)
  t133 = extract<63:56>(v2054)
  t134 = extract<55:48>(v2054)
  t135 = extract<47:40>(v2054)
  t136 = extract<39:32>(v2054)
  t137 = extract<31:24>(v2054)
  t138 = extract<23:16>(v2054)
  t139 = extract<15:8>(v2054)
  t140 = extract<63:56>(v2051)
  t141 = extract<55:48>(v2051)
  t142 = extract<47:40>(v2051)
  t143 = extract<39:32>(v2051)
  t144 = extract<31:24>(v2051)
  t145 = extract<23:16>(v2051)
  t146 = extract<15:8>(v2051)
  t147 = extract<63:56>(v2247)
  t148 = extract<55:48>(v2247)
  t149 = extract<47:40>(v2247)
  t150 = extract<39:32>(v2247)
  t151 = extract<31:24>(v2247)
  t152 = extract<23:16>(v2247)
  t153 = extract<15:8>(v2247)
  t154 = extract<63:56>(v2058)
  t155 = extract<55:48>(v2058)
  t156 = extract<47:40>(v2058)
  t157 = extract<39:32>(v2058)
  t158 = extract<31:24>(v2058)
  t159 = extract<23:16>(v2058)
  t160 = extract<15:8>(v2058)
  t161 = extract<63:56>(v2053)
  t162 = extract<55:48>(v2053)
  t163 = extract<47:40>(v2053)
  t164 = extract<39:32>(v2053)
  t165 = extract<31:24>(v2053)
  t166 = extract<23:16>(v2053)
  t167 = extract<15:8>(v2053)
  t168 = extract<63:56>(v2057)
  t169 = extract<55:48>(v2057)
  t170 = extract<47:40>(v2057)
  t171 = extract<39:32>(v2057)
  t172 = extract<31:24>(v2057)
  t173 = extract<23:16>(v2057)
  t174 = extract<15:8>(v2057)
  t175 = extract<63:56>(v2805)
  t176 = extract<55:48>(v2805)
  t177 = extract<47:40>(v2805)
  t178 = extract<39:32>(v2805)
  t179 = extract<31:24>(v2805)
  t180 = extract<23:16>(v2805)
  t181 = extract<15:8>(v2805)
  t182 = extract<63:56>(v2818)
  t183 = extract<55:48>(v2818)
  t184 = extract<47:40>(v2818)
  t185 = extract<39:32>(v2818)
  t186 = extract<31:24>(v2818)
  t187 = extract<23:16>(v2818)
  t188 = extract<15:8>(v2818)
  t189 = extract<63:56>(v2831)
  t190 = extract<55:48>(v2831)
  t191 = extract<47:40>(v2831)
  t192 = extract<39:32>(v2831)
  t193 = extract<31:24>(v2831)
  t194 = extract<23:16>(v2831)
  t195 = extract<15:8>(v2831)
  t196 = extract<63:56>(v2959)
  t197 = extract<55:48>(v2959)
  t198 = extract<47:40>(v2959)
  t199 = extract<39:32>(v2959)
  t200 = extract<31:24>(v2959)
  t201 = extract<23:16>(v2959)
  t202 = extract<15:8>(v2959)
  t203 = extract<63:56>(v2972)
  t204 = extract<55:48>(v2972)
  t205 = extract<47:40>(v2972)
  t206 = extract<39:32>(v2972)
  t207 = extract<31:24>(v2972)
  t208 = extract<23:16>(v2972)
  t209 = extract<15:8>(v2972)
  t210 = extract<63:56>(v2985)
  t211 = extract<55:48>(v2985)
  t212 = extract<47:40>(v2985)
  t213 = extract<39:32>(v2985)
  t214 = extract<31:24>(v2985)
  t215 = extract<23:16>(v2985)
  t216 = extract<15:8>(v2985)
  t217 = extract<63:56>(v2998)
  t218 = extract<55:48>(v2998)
  t219 = extract<47:40>(v2998)
  t220 = extract<39:32>(v2998)
  t221 = extract<31:24>(v2998)
  t222 = extract<23:16>(v2998)
  t223 = extract<15:8>(v2998)
  t224 = extract<63:56>(v3024)
  t225 = extract<55:48>(v3024)
  t226 = extract<47:40>(v3024)
  t227 = extract<39:32>(v3024)
  t228 = extract<31:24>(v3024)
  t229 = extract<23:16>(v3024)
  t230 = extract<15:8>(v3024)
  t231 = extract<63:56>(v3050)
  t232 = extract<55:48>(v3050)
  t233 = extract<47:40>(v3050)
  t234 = extract<39:32>(v3050)
  t235 = extract<31:24>(v3050)
  t236 = extract<23:16>(v3050)
  t237 = extract<15:8>(v3050)
  t238 = extract<63:56>(v3063)
  t239 = extract<55:48>(v3063)
  t240 = extract<47:40>(v3063)
  t241 = extract<39:32>(v3063)
  t242 = extract<31:24>(v3063)
  t243 = extract<23:16>(v3063)
  t244 = extract<15:8>(v3063)
  t245 = extract<63:56>(v3089)
  t246 = extract<55:48>(v3089)
  t247 = extract<47:40>(v3089)
  t248 = extract<39:32>(v3089)
  t249 = extract<31:24>(v3089)
  t250 = extract<23:16>(v3089)
  t251 = extract<15:8>(v3089)
  t252 = extract<63:56>(v3552)
  t253 = extract<55:48>(v3552)
  t254 = extract<47:40>(v3552)
  t255 = extract<39:32>(v3552)
  t256 = extract<31:24>(v3552)
  t257 = extract<23:16>(v3552)
  t258 = extract<15:8>(v3552)
  t259 = extract<63:56>(v3867)
  t260 = extract<55:48>(v3867)
  t261 = extract<47:40>(v3867)
  t262 = extract<39:32>(v3867)
  t263 = extract<31:24>(v3867)
  t264 = extract<23:16>(v3867)
  t265 = extract<15:8>(v3867)
  t266 = extract<63:56>(v4097)
  t267 = extract<55:48>(v4097)
  t268 = extract<47:40>(v4097)
  t269 = extract<39:32>(v4097)
  t270 = extract<31:24>(v4097)
  t271 = extract<23:16>(v4097)
  t272 = extract<15:8>(v4097)
  t273 = extract<63:56>(v6613)
  t274 = extract<55:48>(v6613)
  t275 = extract<47:40>(v6613)
  t276 = extract<39:32>(v6613)
  t277 = extract<31:24>(v6613)
  t278 = extract<23:16>(v6613)
  t279 = extract<15:8>(v6613)
  t280 = extract<63:56>(v6917)
  t281 = extract<55:48>(v6917)
  t282 = extract<47:40>(v6917)
  t283 = extract<39:32>(v6917)
  t284 = extract<31:24>(v6917)
  t285 = extract<23:16>(v6917)
  t286 = extract<15:8>(v6917)
  t287 = extract<63:56>(v6497)
  t288 = extract<55:48>(v6497)
  t289 = extract<47:40>(v6497)
  t290 = extract<39:32>(v6497)
  t291 = extract<31:24>(v6497)
  t292 = extract<23:16>(v6497)
  t293 = extract<15:8>(v6497)
  t294 = extract<63:56>(v7543)
  t295 = extract<55:48>(v7543)
  t296 = extract<47:40>(v7543)
  t297 = extract<39:32>(v7543)
  t298 = extract<31:24>(v7543)
  t299 = extract<23:16>(v7543)
  t300 = extract<15:8>(v7543)
  t301 = extract<63:56>(v7501)
  t302 = extract<55:48>(v7501)
  t303 = extract<47:40>(v7501)
  t304 = extract<39:32>(v7501)
  t305 = extract<31:24>(v7501)
  t306 = extract<23:16>(v7501)
  t307 = extract<15:8>(v7501)
  t308 = extract<63:56>(v7535)
  t309 = extract<55:48>(v7535)
  t310 = extract<47:40>(v7535)
  t311 = extract<39:32>(v7535)
  t312 = extract<31:24>(v7535)
  t313 = extract<23:16>(v7535)
  t314 = extract<15:8>(v7535)
  t315 = (v7529 & v7678)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810cb21b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18126b7e1: mov rbp, rsp
    rbp = v2770;

    // 0x18126b7eb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18126b7f3: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18126b7ff: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18126b80b: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x18126b81a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18126b829: sub rdi, rsi
    rdi = t1;

    // 0x18126b852: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18126b874: or rdx, rax
    rdx = v2924;

    // 0x18126b877: imul rdi, rdx
    rdi = v2848;

    // 0x18126b87f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18126b88b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18126b89a: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x18126b8a9: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18126b8b5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18126b8c1: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18126b8df: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18126b8eb: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18126b8fa: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18126b906: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x18126b920: mov r11, r8
    r11 = v3102;

    // 0x18126b92d: mov rdi, r8
    rdi = v3102;

    // 0x18126b943: or r14, r10
    r14 = v3117;

    // 0x18126b946: mov r15, rsi
    r15 = v2846;

    // 0x18126b94c: mov rcx, r9
    rcx = v2892;

    // 0x18126b95d: or rdi, r10
    rdi = v3117;

    // 0x18126b963: lea r10, [r15 + r14]
    r10 = v3158;

    // 0x18126b967: sub rdi, r15
    rdi = v3211;

    // 0x18126b994: mov r9, qword ptr [rbp - 0x60]
    r9 = v2894;

    // 0x18126b9ac: add r14, r15
    r14 = v3277;

    // 0x18126b9f2: add r10, r11
    r10 = v3350;

    // 0x18126b9f5: mov rdi, r13
    rdi = v2985;

    // 0x18126b9f8: sub rdi, rsi
    rdi = t2;

    // 0x18126b9fb: imul rdi, rdx
    rdi = v3372;

    // 0x18126ba10: mov rdi, rsi
    rdi = v2846;

    // 0x18126ba16: mov r11, rdi
    r11 = v3406;

    // 0x18126ba3d: sub r11, r14
    r11 = v3447;

    // 0x18126ba50: add r10, r14
    r10 = v3473;

    // 0x18126ba53: mov rdx, rax
    rdx = v2873;

    // 0x18126ba5a: add r10, r15
    r10 = v3481;

    // 0x18126ba7e: mov r13, qword ptr [rbp - 0x30]
    r13 = v3050;

    // 0x18126ba82: add r11, r13
    r11 = t3;

    // 0x18126ba85: sub r11, rax
    r11 = t4;

    // 0x18126ba92: add r15, r11
    r15 = t5;

    // 0x18126ba9c: mov r11, r15
    r11 = v3552;

    // 0x18126bab7: add r11, r15
    r11 = v3579;

    // 0x18126bb1d: add r10, r14
    r10 = v3621;

    // 0x18126bb51: sub r14, r15
    r14 = v3749;

    // 0x18126bb68: add r10, r15
    r10 = v3786;

    // 0x18126bb6f: add r10, r12
    r10 = v3794;

    // 0x18126bb7f: mov r15, qword ptr [rbp - 0x50]
    r15 = v3076;

    // 0x18126bba8: add rax, r13
    rax = t6;

    // 0x18126bbb2: sub rax, r14
    rax = t7;

    // 0x18126bbb5: sub rax, r12
    rax = v3886;

    // 0x18126bbc2: add r13, rax
    r13 = t8;

    // 0x18126bbc5: add r12, r14
    r12 = v3816;

    // 0x18126bbd5: mov r12, rdx
    r12 = v3489;

    // 0x18126bbdc: add r14, r13
    r14 = v3922;

    // 0x18126bbed: mov r14, qword ptr [rbp - 0x10]
    r14 = v3089;

    // 0x18126bbf1: mov r10, r14
    r10 = v3957;

    // 0x18126bbf4: sub r10, rsi
    r10 = t9;

    // 0x18126bbf7: imul r10, qword ptr [rbp - 0x28]
    r10 = v3961;

    // 0x18126bbfc: mov rax, qword ptr [r10 + rsi]
    rax = v3362;

    // 0x18126bc11: mov r13, rbx
    r13 = v2844;

    // 0x18126bc17: sub rsi, r14
    rsi = t10;

    // 0x18126bc1a: mov r15, r14
    r15 = v3957;

    // 0x18126bc1d: sub rsi, rdx
    rsi = t11;

    // 0x18126bc2a: add r10, rsi
    r10 = t12;

    // 0x18126bc41: sub rax, r10
    rax = v4038;

    // 0x18126bc51: add rdx, r15
    rdx = t13;

    // 0x18126bc54: add rdx, r10
    rdx = v4064;

    // 0x18126bc57: mov rcx, r12
    rcx = v3930;

    // 0x18126bc62: add rdx, r14
    rdx = v4072;

    // 0x18126bc8d: imul r10, rax
    r10 = v4135;

    // 0x18126bc9e: mov r11, r8
    r11 = v3102;

    // 0x18126bca1: xor r11, rax
    r11 = v4164;

    // 0x18126bca8: mov rcx, r11
    rcx = v4175;

    // 0x18126bcaf: mov rdi, r11
    rdi = v4175;

    // 0x18126bccd: mov r10, r8
    r10 = v3102;

    // 0x18126bcd0: xor r10, rax
    r10 = v4223;

    // 0x18126bcd7: mov rcx, r10
    rcx = v4234;

    // 0x18126bcde: mov r11, r10
    r11 = v4234;

    // 0x18126bd09: mov r15, r8
    r15 = v3102;

    // 0x18126bd0c: xor r15, r11
    r15 = v4291;

    // 0x18126bd13: mov rcx, r15
    rcx = v4302;

    // 0x18126bd1a: mov r10, r15
    r10 = v4302;

    // 0x18126bd38: mov r15, r8
    r15 = v3102;

    // 0x18126bd3b: xor r15, r11
    r15 = v4349;

    // 0x18126bd42: mov rcx, r15
    rcx = v4360;

    // 0x18126bd49: mov r12, r15
    r12 = v4360;

    // 0x18126bd8b: xor r8, r11
    r8 = v4441;

    // 0x18126bd92: mov rcx, r8
    rcx = v4450;

    // 0x18126bd99: mov r15, r8
    r15 = v4450;

    // 0x18126bdc5: mov rsi, rcx
    rsi = v4511;

    // 0x18126bdd6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3076;

    // 0x18126bdda: mov r10, rdx
    r10 = v4533;

    // 0x18126bddd: xor r10, r8
    r10 = v4531;

    // 0x18126bde4: mov rcx, r10
    rcx = v4544;

    // 0x18126bdeb: mov rdi, r10
    rdi = v4544;

    // 0x18126bdff: mov r15, rdx
    r15 = v4533;

    // 0x18126be02: mov r9, rdx
    r9 = v4533;

    // 0x18126be05: xor r15, r11
    r15 = v4573;

    // 0x18126be0c: mov rcx, r15
    rcx = v4586;

    // 0x18126be13: mov r12, r15
    r12 = v4586;

    // 0x18126be45: mov r11, rdx
    r11 = v4533;

    // 0x18126be48: xor r11, r8
    r11 = v4653;

    // 0x18126be4f: mov rcx, r11
    rcx = v4664;

    // 0x18126be56: mov r15, r11
    r15 = v4664;

    // 0x18126be7e: mov rsi, qword ptr [rbp - 8]
    rsi = v3175;

    // 0x18126be92: sub r8, rax
    r8 = v4746;

    // 0x18126beaa: mov r15, r9
    r15 = v4577;

    // 0x18126bead: xor r15, r11
    r15 = v4769;

    // 0x18126beb4: mov rcx, r15
    rcx = v4780;

    // 0x18126bebb: mov r12, r15
    r12 = v4780;

    // 0x18126beed: mov r11, rdx
    r11 = v4850;

    // 0x18126befe: mov r10, r9
    r10 = v4577;

    // 0x18126bf01: xor r10, rsi
    r10 = v4870;

    // 0x18126bf08: mov rcx, r10
    rcx = v4881;

    // 0x18126bf0f: mov rdx, r10
    rdx = v4881;

    // 0x18126bf2a: add r8, rax
    r8 = v4720;

    // 0x18126bf2d: mov rcx, rdx
    rcx = v4921;

    // 0x18126bf30: sub rcx, r8
    rcx = v4947;

    // 0x18126bf4e: mov rax, qword ptr [rbp - 0x58]
    rax = v2998;

    // 0x18126bf52: mov rdi, rax
    rdi = v4973;

    // 0x18126bf55: xor rdi, rsi
    rdi = t14;

    // 0x18126bf58: imul rdi, rsi
    rdi = t15;

    // 0x18126bf5c: mov rcx, rdi
    rcx = v4984;

    // 0x18126bf5f: shr rcx, 0x3c
    rcx = t16;

    // 0x18126bf63: mov r10, rdi
    r10 = v4984;

    // 0x18126bf66: shr r10, 0x20
    r10 = t17;

    // 0x18126bf6a: shr r10, cl
    r10 = t18;

    // 0x18126bf6d: add rbx, r8
    rbx = v4939;

    // 0x18126bf70: xor r10, rdi
    r10 = t19;

    // 0x18126bf73: imul r10, rsi
    r10 = t20;

    // 0x18126bf81: mov r8, rax
    r8 = v4973;

    // 0x18126bf84: xor r8, rsi
    r8 = t21;

    // 0x18126bf87: imul r8, rsi
    r8 = t22;

    // 0x18126bf8b: mov rcx, r8
    rcx = v5043;

    // 0x18126bf8e: shr rcx, 0x3c
    rcx = t23;

    // 0x18126bf92: mov rdi, r8
    rdi = v5043;

    // 0x18126bf95: shr rdi, 0x20
    rdi = t24;

    // 0x18126bf99: shr rdi, cl
    rdi = t25;

    // 0x18126bf9c: xor rdi, r8
    rdi = t26;

    // 0x18126bf9f: imul rdi, rsi
    rdi = t27;

    // 0x18126bfa3: xor r10, rdi
    r10 = t28;

    // 0x18126bfb0: xor rsi, r10
    rsi = t29;

    // 0x18126bfbd: mov r11, rax
    r11 = v4973;

    // 0x18126bfc0: xor r11, r10
    r11 = t30;

    // 0x18126bfc3: imul r11, r10
    r11 = t31;

    // 0x18126bfc7: mov rcx, r11
    rcx = v5110;

    // 0x18126bfca: shr rcx, 0x3c
    rcx = t32;

    // 0x18126bfce: mov r8, r11
    r8 = v5110;

    // 0x18126bfd1: shr r8, 0x20
    r8 = t33;

    // 0x18126bfd5: shr r8, cl
    r8 = t34;

    // 0x18126bfd8: xor r8, r11
    r8 = t35;

    // 0x18126bfdb: imul r8, r10
    r8 = t36;

    // 0x18126bfdf: xor r8, rdi
    r8 = t37;

    // 0x18126bfec: mov r11, rax
    r11 = v4973;

    // 0x18126bfef: xor r11, r10
    r11 = t38;

    // 0x18126bff2: imul r11, r10
    r11 = t39;

    // 0x18126bff6: mov rcx, r11
    rcx = v5168;

    // 0x18126bff9: shr rcx, 0x3c
    rcx = t40;

    // 0x18126bffd: mov r15, r11
    r15 = v5168;

    // 0x18126c000: shr r15, 0x20
    r15 = t41;

    // 0x18126c004: shr r15, cl
    r15 = t42;

    // 0x18126c011: xor rcx, r8
    rcx = t43;

    // 0x18126c014: or rcx, rsi
    rcx = t44;

    // 0x18126c017: xor r15, r11
    r15 = t45;

    // 0x18126c01a: imul r15, r10
    r15 = t46;

    // 0x18126c01e: xor r15, rdi
    r15 = t47;

    // 0x18126c02b: xor r8, r15
    r8 = t48;

    // 0x18126c02e: mov r15, qword ptr [rbp - 0x20]
    r15 = v3688;

    // 0x18126c049: sub rsi, rbx
    rsi = v5262;

    // 0x18126c05a: or r8, rcx
    r8 = t49;

    // 0x18126c05d: sete dl
    rdx = t50;

    // 0x18126c06a: mov r11, rax
    r11 = v4973;

    // 0x18126c06d: xor r11, r10
    r11 = t51;

    // 0x18126c070: imul r11, r10
    r11 = t52;

    // 0x18126c074: mov rcx, r11
    rcx = v5316;

    // 0x18126c077: shr rcx, 0x3c
    rcx = t53;

    // 0x18126c07b: mov r8, r11
    r8 = v5316;

    // 0x18126c07e: shr r8, 0x20
    r8 = t54;

    // 0x18126c082: shr r8, cl
    r8 = t55;

    // 0x18126c088: mov rax, rdx
    rax = v5345;

    // 0x18126c08f: xor r8, r11
    r8 = t56;

    // 0x18126c092: imul r8, r10
    r8 = t57;

    // 0x18126c096: xor r8, rdi
    r8 = t58;

    // 0x18126c099: sub r8, rbx
    r8 = v5376;

    // 0x18126c09c: sub r8, rsi
    r8 = v5383;

    // 0x18126c0a9: mov rdx, r9
    rdx = v4577;

    // 0x18126c0ac: mov r15, r9
    r15 = v4577;

    // 0x18126c0af: xor r15, r11
    r15 = v5399;

    // 0x18126c0b6: mov rcx, r15
    rcx = v5412;

    // 0x18126c0bd: mov r10, r15
    r10 = v5412;

    // 0x18126c0d1: add rdi, r8
    rdi = t59;

    // 0x18126c0e5: mov r15, r9
    r15 = v4577;

    // 0x18126c0e8: xor r15, r11
    r15 = v5462;

    // 0x18126c0ef: mov rcx, r15
    rcx = v5473;

    // 0x18126c0f6: mov r8, r15
    r8 = v5473;

    // 0x18126c0fd: shr r8, cl
    r8 = v5488;

    // 0x18126c121: mov r15, r9
    r15 = v4577;

    // 0x18126c124: xor r15, r10
    r15 = v5529;

    // 0x18126c12b: mov rcx, r15
    rcx = v5540;

    // 0x18126c132: mov r12, r15
    r12 = v5540;

    // 0x18126c157: mov r9, qword ptr [rbp - 0x48]
    r9 = v3930;

    // 0x18126c165: add r15, rbx
    r15 = v5013;

    // 0x18126c172: sub r10, r15
    r10 = v5621;

    // 0x18126c192: mov rax, rdx
    rax = v5401;

    // 0x18126c195: xor rax, r11
    rax = v5657;

    // 0x18126c19c: mov rcx, rax
    rcx = v5668;

    // 0x18126c1a3: mov r12, rax
    r12 = v5668;

    // 0x18126c1d3: mov r9, qword ptr [rbp - 0x18]
    r9 = v4097;

    // 0x18126c1fa: mov r11, rcx
    r11 = v5771;

    // 0x18126c207: mov r9, rdx
    r9 = v5401;

    // 0x18126c20a: xor r9, rax
    r9 = v5775;

    // 0x18126c211: mov rcx, r9
    rcx = v5786;

    // 0x18126c218: mov rdx, r9
    rdx = v5786;

    // 0x18126c237: mov rax, rdx
    rax = v5835;

    // 0x18126c23a: sub rax, rbx
    rax = v5853;

    // 0x18126c23d: sub rax, rsi
    rax = v5855;

    // 0x18126c240: sub rax, rdi
    rax = v5863;

    // 0x18126c243: sub rax, r10
    rax = v5871;

    // 0x18126c253: add r15, qword ptr [rbp - 0x70]
    r15 = v2792;

    // 0x18126c257: add r15, r10
    r15 = v5897;

    // 0x18126c26b: mov r13, r11
    r13 = v5817;

    // 0x18126c26e: add rax, rcx
    rax = v5915;

    // 0x18126c271: mov rbx, rax
    rbx = v5929;

    // 0x18126c27b: mov rax, qword ptr [rbp - 0x40]
    rax = v5272;

    // 0x18126c27f: mov rcx, rax
    rcx = v5950;

    // 0x18126c282: mov r8, qword ptr [rbp - 0x20]
    r8 = v5631;

    // 0x18126c286: or rcx, r8
    rcx = v5954;

    // 0x18126c289: mov r12, qword ptr [rbp - 0x80]
    r12 = v5345;

    // 0x18126c28d: or rcx, r12
    rcx = v5963;

    // 0x18126c29e: mov r15, qword ptr [rbp - 0x28]
    r15 = v4511;

    // 0x18126c2b0: add rdx, r10
    rdx = v5991;

    // 0x18126c2b3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4728;

    // 0x18126c2c2: sub r10, rdx
    r10 = v5987;

    // 0x18126c2cf: add rdx, r10
    rdx = v6026;

    // 0x18126c2d2: mov r11, qword ptr [rbp - 8]
    r11 = v4850;

    // 0x18126c2e1: sub r10, rdx
    r10 = v6018;

    // 0x18126c2ee: add rdx, r10
    rdx = v6061;

    // 0x18126c2fc: sub r10, rdx
    r10 = v6053;

    // 0x18126c309: add rdx, r10
    rdx = v6094;

    // 0x18126c317: or r12, rax
    r12 = v5950;

    // 0x18126c31e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2818;

    // 0x18126c325: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5743;

    // 0x18126c32c: sub rdx, r14
    rdx = v6137;

    // 0x18126c32f: mov rax, r15
    rax = v5985;

    // 0x18126c33a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3050;

    // 0x18126c33e: sub rdi, rcx
    rdi = v6157;

    // 0x18126c345: add rax, rdi
    rax = v6167;

    // 0x18126c348: mov r9, qword ptr [rbp - 0x58]
    r9 = v2998;

    // 0x18126c34c: sub r9, rax
    r9 = v6179;

    // 0x18126c34f: sub r9, r14
    r9 = v6181;

    // 0x18126c352: sub rdx, rax
    rdx = v6141;

    // 0x18126c355: mov rsi, rdx
    rsi = v6197;

    // 0x18126c35c: sub r9, rsi
    r9 = v6189;

    // 0x18126c363: add r9, rsi
    r9 = v6207;

    // 0x18126c366: add rdi, rcx
    rdi = v6155;

    // 0x18126c369: add rax, r9
    rax = v6223;

    // 0x18126c36c: sub rdx, r9
    rdx = v6197;

    // 0x18126c36f: add rdi, r9
    rdi = v6223;

    // 0x18126c379: sub rdx, rax
    rdx = v6247;

    // 0x18126c37c: add rdi, rax
    rdi = v6271;

    // 0x18126c37f: mov r8, r13
    r8 = v5927;

    // 0x18126c386: add rdi, rdx
    rdi = v6293;

    // 0x18126c389: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x18126c39e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3988;

    // 0x18126c3d2: or r13, qword ptr [rbp - 0x108]
    r13 = v2924;

    // 0x18126c3e3: mov r11, qword ptr [rbp - 0x68]
    r11 = v3011;

    // 0x18126c3ed: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2831;

    // 0x18126c3f4: sub rdx, r11
    rdx = t60;

    // 0x18126c3f7: sub rdx, rcx
    rdx = t61;

    // 0x18126c404: add rbx, rdx
    rbx = t62;

    // 0x18126c407: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2959;

    // 0x18126c40e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3063;

    // 0x18126c415: sub rdx, rsi
    rdx = t63;

    // 0x18126c418: mov rcx, r15
    rcx = v5985;

    // 0x18126c41f: mov rdi, r8
    rdi = v6291;

    // 0x18126c426: or r13, r8
    r13 = v6382;

    // 0x18126c429: mov r8, qword ptr [rbp - 0x78]
    r8 = v5965;

    // 0x18126c42d: or r13, r8
    r13 = v6468;

    // 0x18126c430: mov r14, qword ptr [rbp - 8]
    r14 = v4850;

    // 0x18126c434: or r13, r14
    r13 = v6477;

    // 0x18126c437: imul rbx, r13
    rbx = v6429;

    // 0x18126c43b: add rbx, rax
    rbx = t64;

    // 0x18126c43e: sub rax, rsi
    rax = t65;

    // 0x18126c441: sub rax, rcx
    rax = v6505;

    // 0x18126c444: mov r9, qword ptr [rbp - 0x10]
    r9 = v4728;

    // 0x18126c44c: add rax, rcx
    rax = v6451;

    // 0x18126c44f: add rsi, rax
    rsi = v6439;

    // 0x18126c452: sub rdx, rax
    rdx = v6441;

    // 0x18126c455: mov rcx, rdx
    rcx = v6543;

    // 0x18126c45c: add rax, rcx
    rax = v6553;

    // 0x18126c466: add rsi, rcx
    rsi = v6535;

    // 0x18126c469: sub rdx, rcx
    rdx = v6543;

    // 0x18126c46c: add rsi, rax
    rsi = v6577;

    // 0x18126c46f: sub rdx, rax
    rdx = v6585;

    // 0x18126c476: add rdx, rsi
    rdx = v6593;

    // 0x18126c479: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x18126c481: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2972;

    // 0x18126c488: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3505;

    // 0x18126c48f: sub rdi, rdx
    rdi = t66;

    // 0x18126c49c: add rdi, rax
    rdi = t67;

    // 0x18126c49f: mov rax, r15
    rax = v5985;

    // 0x18126c4ba: sub rcx, rax
    rcx = v6674;

    // 0x18126c4d2: add rdx, rsi
    rdx = v6636;

    // 0x18126c4d5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5758;

    // 0x18126c4df: sub rdi, rsi
    rdi = v6648;

    // 0x18126c4e2: mov rcx, rdi
    rcx = v6724;

    // 0x18126c4e9: sub r8, rcx
    r8 = v6716;

    // 0x18126c4f9: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3552;

    // 0x18126c500: sub r9, rsi
    r9 = v6756;

    // 0x18126c503: add rax, qword ptr [rbp - 0xe8]
    rax = v3579;

    // 0x18126c50a: add rax, r11
    rax = v6766;

    // 0x18126c50d: sub r9, rcx
    r9 = v6758;

    // 0x18126c510: sub rdi, rcx
    rdi = v6724;

    // 0x18126c513: add rax, rcx
    rax = v6774;

    // 0x18126c516: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6119;

    // 0x18126c51e: sub r9, r8
    r9 = v6782;

    // 0x18126c521: sub rdi, r8
    rdi = v6790;

    // 0x18126c524: add rax, r8
    rax = v6798;

    // 0x18126c527: mov r14, qword ptr [rbp - 0x20]
    r14 = v5631;

    // 0x18126c52f: sub rdi, r9
    rdi = v6820;

    // 0x18126c532: add rax, r9
    rax = v6828;

    // 0x18126c53a: add rax, rdi
    rax = v6850;

    // 0x18126c53d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x18126c548: mov rax, qword ptr [rbp - 0xf8]
    rax = v2985;

    // 0x18126c54f: sub rax, qword ptr [rbp - 0x68]
    rax = t68;

    // 0x18126c553: sub rax, r12
    rax = t69;

    // 0x18126c556: mov rcx, rax
    rcx = v6893;

    // 0x18126c563: add rax, rcx
    rax = t70;

    // 0x18126c566: imul rax, r13
    rax = v6905;

    // 0x18126c56a: add r15, rax
    r15 = t71;

    // 0x18126c574: mov r8, qword ptr [rbp - 0x10]
    r8 = v4728;

    // 0x18126c578: mov rax, r8
    rax = v6936;

    // 0x18126c57b: mov r13, qword ptr [rbp - 8]
    r13 = v4850;

    // 0x18126c57f: or rax, r13
    rax = v6940;

    // 0x18126c582: or rax, rsi
    rax = v6806;

    // 0x18126c585: mov r12, rsi
    r12 = v6806;

    // 0x18126c588: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4511;

    // 0x18126c58c: or rax, rcx
    rax = v6958;

    // 0x18126c59d: mov r15, qword ptr [rbp - 0x130]
    r15 = v3024;

    // 0x18126c5a4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3973;

    // 0x18126c5ab: sub r15, rdi
    r15 = t72;

    // 0x18126c5b2: lea rdx, [rdi + rcx]
    rdx = v6975;

    // 0x18126c5b6: mov r9, qword ptr [rbp - 0x140]
    r9 = v2805;

    // 0x18126c5bd: sub r9, rdx
    r9 = t73;

    // 0x18126c5c4: add rcx, r9
    rcx = v7001;

    // 0x18126c5c7: sub r15, rcx
    r15 = v6977;

    // 0x18126c5ca: mov rsi, r15
    rsi = v7013;

    // 0x18126c5d1: mov r13, qword ptr [rbp - 0x138]
    r13 = v3037;

    // 0x18126c5d8: sub r13, rcx
    r13 = v7027;

    // 0x18126c5de: sub r13, rsi
    r13 = v7037;

    // 0x18126c5e5: add r13, rsi
    r13 = v7023;

    // 0x18126c5e8: add r9, rdx
    r9 = v6989;

    // 0x18126c5eb: add rcx, r13
    rcx = v7057;

    // 0x18126c5ee: sub r15, r13
    r15 = v7013;

    // 0x18126c5f1: add r9, r13
    r9 = v7065;

    // 0x18126c5f7: mov r8, r14
    r8 = v6836;

    // 0x18126c5fe: sub r15, rcx
    r15 = v7081;

    // 0x18126c601: add r9, rcx
    r9 = v7089;

    // 0x18126c604: mov r14, qword ptr [rbp - 0x18]
    r14 = v6291;

    // 0x18126c60c: add r9, r15
    r9 = v7119;

    // 0x18126c60f: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x18126c623: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3076;

    // 0x18126c627: mov r9, qword ptr [rbp - 0x30]
    r9 = v6351;

    // 0x18126c63f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3867;

    // 0x18126c646: sub rdx, r9
    rdx = t74;

    // 0x18126c649: sub rdx, rax
    rdx = v7193;

    // 0x18126c64c: mov rdi, rdx
    rdi = v7201;

    // 0x18126c659: add rdx, rdi
    rdx = t75;

    // 0x18126c65c: sub rcx, rax
    rcx = v7179;

    // 0x18126c65f: add rax, r9
    rax = v7167;

    // 0x18126c666: sub rcx, rdx
    rcx = v7221;

    // 0x18126c669: add rax, rdx
    rax = v7229;

    // 0x18126c67d: add rdx, rcx
    rdx = v7259;

    // 0x18126c688: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4921;

    // 0x18126c68f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5835;

    // 0x18126c6a7: mov rdx, rcx
    rdx = v7312;

    // 0x18126c6bb: add rcx, rax
    rcx = v7324;

    // 0x18126c6c6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6104;

    // 0x18126c6cd: sub r10, rdx
    r10 = v6086;

    // 0x18126c6da: add rax, r10
    rax = v7365;

    // 0x18126c6e1: sub r10, rax
    r10 = v7357;

    // 0x18126c6ee: add rcx, r10
    rcx = v7387;

    // 0x18126c6f5: add r11, qword ptr [rbp - 0x60]
    r11 = v2894;

    // 0x18126c6f9: add r11, qword ptr [rbp - 0xa8]
    r11 = v7401;

    // 0x18126c700: add r11, qword ptr [rbp - 0xa0]
    r11 = v7409;

    // 0x18126c707: add r11, qword ptr [rbp - 0x98]
    r11 = v7417;

    // 0x18126c70e: add r11, rdx
    r11 = v7425;

    // 0x18126c711: add r11, rax
    r11 = v7433;

    // 0x18126c714: add r11, rcx
    r11 = v7441;

    // 0x18126c732: pop rbp
    rbp = v2057;

    // 0x1803a96a9: mov rsp, r12
    rsp = v7141;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6297;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6613;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6862;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6917;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7133;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6497;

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
    rax = v7271;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7517;

    // 0x18014a178: mov rax, rcx
    rax = v7515;

    // 0x18014a185: mov rsi, rcx
    rsi = v7515;

    // 0x18014a188: imul rsi, r11
    rsi = t76;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7623;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t77;

    // 0x18014a193: mov rcx, rsi
    rcx = v7623;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t78;

    // 0x18014a19a: shr rdx, cl
    rdx = t79;

    // 0x18014a19d: xor rdx, rsi
    rdx = t80;

    // 0x18014a1a0: imul rdx, r11
    rdx = t81;

    // 0x18014a1a4: xor rdx, rax
    rdx = t82;

    // 0x18014a1b1: imul rax, rdx
    rax = t83;

    // 0x18014a1bf: xor rcx, rax
    rcx = t84;

    // 0x18014a1d1: imul rdx, rax
    rdx = t85;

    // 0x18014a1df: xor rsi, rdx
    rsi = t86;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7678;

    // 0x18014a1ea: mov rax, r11
    rax = v7708;

    // 0x18014a1ed: mul r10
    rax = t87;
    rdx = t88;

    // 0x18014a1f0: div r8
    rax = t89;
    rdx = t90;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t91;
    *(uint8_t*)0x7fff001fee4e = t92;
    *(uint8_t*)0x7fff001fee4d = t93;
    *(uint8_t*)0x7fff001fee4c = t94;
    *(uint8_t*)0x7fff001fee4b = t95;
    *(uint8_t*)0x7fff001fee4a = t96;
    *(uint8_t*)0x7fff001fee49 = t97;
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
    *(uint8_t*)0x7fff001fee7f = t98;
    *(uint8_t*)0x7fff001fee7e = t99;
    *(uint8_t*)0x7fff001fee7d = t100;
    *(uint8_t*)0x7fff001fee7c = t101;
    *(uint8_t*)0x7fff001fee7b = t102;
    *(uint8_t*)0x7fff001fee7a = t103;
    *(uint8_t*)0x7fff001fee79 = t104;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t105;
    *(uint8_t*)0x7fff001fee26 = t106;
    *(uint8_t*)0x7fff001fee25 = t107;
    *(uint8_t*)0x7fff001fee24 = t108;
    *(uint8_t*)0x7fff001fee23 = t109;
    *(uint8_t*)0x7fff001fee22 = t110;
    *(uint8_t*)0x7fff001fee21 = t111;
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
    *(uint8_t*)0x7fff001feebf = t112;
    *(uint8_t*)0x7fff001feebe = t113;
    *(uint8_t*)0x7fff001feebd = t114;
    *(uint8_t*)0x7fff001feebc = t115;
    *(uint8_t*)0x7fff001feebb = t116;
    *(uint8_t*)0x7fff001feeba = t117;
    *(uint8_t*)0x7fff001feeb9 = t118;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t119;
    *(uint8_t*)0x7fff001feec6 = t120;
    *(uint8_t*)0x7fff001feec5 = t121;
    *(uint8_t*)0x7fff001feec4 = t122;
    *(uint8_t*)0x7fff001feec3 = t123;
    *(uint8_t*)0x7fff001feec2 = t124;
    *(uint8_t*)0x7fff001feec1 = t125;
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
    *(uint8_t*)0x7fff001feee7 = t126;
    *(uint8_t*)0x7fff001feee6 = t127;
    *(uint8_t*)0x7fff001feee5 = t128;
    *(uint8_t*)0x7fff001feee4 = t129;
    *(uint8_t*)0x7fff001feee3 = t130;
    *(uint8_t*)0x7fff001feee2 = t131;
    *(uint8_t*)0x7fff001feee1 = t132;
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
    *(uint8_t*)0x7fff001feeff = t133;
    *(uint8_t*)0x7fff001feefe = t134;
    *(uint8_t*)0x7fff001feefd = t135;
    *(uint8_t*)0x7fff001feefc = t136;
    *(uint8_t*)0x7fff001feefb = t137;
    *(uint8_t*)0x7fff001feefa = t138;
    *(uint8_t*)0x7fff001feef9 = t139;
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
    *(uint8_t*)0x7fff001fef0f = t140;
    *(uint8_t*)0x7fff001fef0e = t141;
    *(uint8_t*)0x7fff001fef0d = t142;
    *(uint8_t*)0x7fff001fef0c = t143;
    *(uint8_t*)0x7fff001fef0b = t144;
    *(uint8_t*)0x7fff001fef0a = t145;
    *(uint8_t*)0x7fff001fef09 = t146;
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
    *(uint8_t*)0x7fff001fef37 = t147;
    *(uint8_t*)0x7fff001fef36 = t148;
    *(uint8_t*)0x7fff001fef35 = t149;
    *(uint8_t*)0x7fff001fef34 = t150;
    *(uint8_t*)0x7fff001fef33 = t151;
    *(uint8_t*)0x7fff001fef32 = t152;
    *(uint8_t*)0x7fff001fef31 = t153;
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
    *(uint8_t*)0x7fff001fef67 = t154;
    *(uint8_t*)0x7fff001fef66 = t155;
    *(uint8_t*)0x7fff001fef65 = t156;
    *(uint8_t*)0x7fff001fef64 = t157;
    *(uint8_t*)0x7fff001fef63 = t158;
    *(uint8_t*)0x7fff001fef62 = t159;
    *(uint8_t*)0x7fff001fef61 = t160;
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
    *(uint8_t*)0x7fff001fef7f = t161;
    *(uint8_t*)0x7fff001fef7e = t162;
    *(uint8_t*)0x7fff001fef7d = t163;
    *(uint8_t*)0x7fff001fef7c = t164;
    *(uint8_t*)0x7fff001fef7b = t165;
    *(uint8_t*)0x7fff001fef7a = t166;
    *(uint8_t*)0x7fff001fef79 = t167;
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
    *(uint8_t*)0x7fff001fefbf = t168;
    *(uint8_t*)0x7fff001fefbe = t169;
    *(uint8_t*)0x7fff001fefbd = t170;
    *(uint8_t*)0x7fff001fefbc = t171;
    *(uint8_t*)0x7fff001fefbb = t172;
    *(uint8_t*)0x7fff001fefba = t173;
    *(uint8_t*)0x7fff001fefb9 = t174;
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

    // 0x1803b0a8f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810cb22c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810cb23d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18126b7e0: push rbp
    *(uint8_t*)0x7fff001fee37 = t168;
    *(uint8_t*)0x7fff001fee36 = t169;
    *(uint8_t*)0x7fff001fee35 = t170;
    *(uint8_t*)0x7fff001fee34 = t171;
    *(uint8_t*)0x7fff001fee33 = t172;
    *(uint8_t*)0x7fff001fee32 = t173;
    *(uint8_t*)0x7fff001fee31 = t174;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18126b7ef: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe6;
    *(uint8_t*)0x7fff001fedc6 = 0x35;
    *(uint8_t*)0x7fff001fedc5 = 0x12;
    *(uint8_t*)0x7fff001fedc4 = 0x13;
    *(uint8_t*)0x7fff001fedc3 = 0x5d;
    *(uint8_t*)0x7fff001fedc2 = 0x92;
    *(uint8_t*)0x7fff001fedc1 = 0xe0;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x18126b7f8: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t175;
    *(uint8_t*)0x7fff001fecf6 = t176;
    *(uint8_t*)0x7fff001fecf5 = t177;
    *(uint8_t*)0x7fff001fecf4 = t178;
    *(uint8_t*)0x7fff001fecf3 = t179;
    *(uint8_t*)0x7fff001fecf2 = t180;
    *(uint8_t*)0x7fff001fecf1 = t181;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x18126b804: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t182;
    *(uint8_t*)0x7fff001fed26 = t183;
    *(uint8_t*)0x7fff001fed25 = t184;
    *(uint8_t*)0x7fff001fed24 = t185;
    *(uint8_t*)0x7fff001fed23 = t186;
    *(uint8_t*)0x7fff001fed22 = t187;
    *(uint8_t*)0x7fff001fed21 = t188;
    *(uint64_t*)0x7fff001fed20 = v2818;

    // 0x18126b813: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t189;
    *(uint8_t*)0x7fff001fed16 = t190;
    *(uint8_t*)0x7fff001fed15 = t191;
    *(uint8_t*)0x7fff001fed14 = t192;
    *(uint8_t*)0x7fff001fed13 = t193;
    *(uint8_t*)0x7fff001fed12 = t194;
    *(uint8_t*)0x7fff001fed11 = t195;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x18126b838: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x32302d77b8c99bc2;

    // 0x18126b84b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf425c72b6e2f4dde;

    // 0x18126b857: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xb6;
    *(uint64_t*)0x7fff001fedd0 = v2894;

    // 0x18126b867: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf425c72b6e2f4ddd;

    // 0x18126b86d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2924;

    // 0x18126b87b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2937;

    // 0x18126b884: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t196;
    *(uint8_t*)0x7fff001fed1e = t197;
    *(uint8_t*)0x7fff001fed1d = t198;
    *(uint8_t*)0x7fff001fed1c = t199;
    *(uint8_t*)0x7fff001fed1b = t200;
    *(uint8_t*)0x7fff001fed1a = t201;
    *(uint8_t*)0x7fff001fed19 = t202;
    *(uint64_t*)0x7fff001fed18 = v2959;

    // 0x18126b893: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t203;
    *(uint8_t*)0x7fff001fed0e = t204;
    *(uint8_t*)0x7fff001fed0d = t205;
    *(uint8_t*)0x7fff001fed0c = t206;
    *(uint8_t*)0x7fff001fed0b = t207;
    *(uint8_t*)0x7fff001fed0a = t208;
    *(uint8_t*)0x7fff001fed09 = t209;
    *(uint64_t*)0x7fff001fed08 = v2972;

    // 0x18126b8a2: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t210;
    *(uint8_t*)0x7fff001fed3e = t211;
    *(uint8_t*)0x7fff001fed3d = t212;
    *(uint8_t*)0x7fff001fed3c = t213;
    *(uint8_t*)0x7fff001fed3b = t214;
    *(uint8_t*)0x7fff001fed3a = t215;
    *(uint8_t*)0x7fff001fed39 = t216;
    *(uint64_t*)0x7fff001fed38 = v2985;

    // 0x18126b8b1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t217;
    *(uint8_t*)0x7fff001fedde = t218;
    *(uint8_t*)0x7fff001feddd = t219;
    *(uint8_t*)0x7fff001feddc = t220;
    *(uint8_t*)0x7fff001feddb = t221;
    *(uint8_t*)0x7fff001fedda = t222;
    *(uint8_t*)0x7fff001fedd9 = t223;
    *(uint64_t*)0x7fff001fedd8 = v2998;

    // 0x18126b8bd: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v3011;

    // 0x18126b8c9: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t224;
    *(uint8_t*)0x7fff001fed06 = t225;
    *(uint8_t*)0x7fff001fed05 = t226;
    *(uint8_t*)0x7fff001fed04 = t227;
    *(uint8_t*)0x7fff001fed03 = t228;
    *(uint8_t*)0x7fff001fed02 = t229;
    *(uint8_t*)0x7fff001fed01 = t230;
    *(uint64_t*)0x7fff001fed00 = v3024;

    // 0x18126b8d8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3037;

    // 0x18126b8e7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t231;
    *(uint8_t*)0x7fff001fee06 = t232;
    *(uint8_t*)0x7fff001fee05 = t233;
    *(uint8_t*)0x7fff001fee04 = t234;
    *(uint8_t*)0x7fff001fee03 = t235;
    *(uint8_t*)0x7fff001fee02 = t236;
    *(uint8_t*)0x7fff001fee01 = t237;
    *(uint64_t*)0x7fff001fee00 = v3050;

    // 0x18126b8f3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t238;
    *(uint8_t*)0x7fff001fed36 = t239;
    *(uint8_t*)0x7fff001fed35 = t240;
    *(uint8_t*)0x7fff001fed34 = t241;
    *(uint8_t*)0x7fff001fed33 = t242;
    *(uint8_t*)0x7fff001fed32 = t243;
    *(uint8_t*)0x7fff001fed31 = t244;
    *(uint64_t*)0x7fff001fed30 = v3063;

    // 0x18126b902: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3076;

    // 0x18126b90e: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
    *(uint64_t*)0x7fff001fee20 = v3089;

    // 0x18126b934: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126b953: cmp r10, r11
    *(bytes<0>*)<sym> = v3117;

    // 0x18126b9b3: mov qword ptr [rdi + r10], r14
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x9;
    *(uint64_t*)0x18 = v3289;

    // 0x18126b9ff: mov qword ptr [rdi + rsi], r10
    *(uint8_t*)0x7 = 0x12;
    *(uint8_t*)0x6 = 0x72;
    *(uint8_t*)0x5 = 0xe;
    *(uint8_t*)0x4 = 0x65;
    *(uint8_t*)0x3 = 0x40;
    *(uint8_t*)0x2 = 0x5;
    *(uint8_t*)0x1 = 0x68;
    *(uint64_t*)0x0 = v3362;

    // 0x18126ba6a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x72;
    *(uint8_t*)0x7fff001fed5e = 0x9b;
    *(uint8_t*)0x7fff001fed5d = 0x62;
    *(uint8_t*)0x7fff001fed5c = 0xee;
    *(uint8_t*)0x7fff001fed5b = 0xe6;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0x35;
    *(uint64_t*)0x7fff001fed58 = v3505;

    // 0x18126ba95: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t252;
    *(uint8_t*)0x7fff001fed46 = t253;
    *(uint8_t*)0x7fff001fed45 = t254;
    *(uint8_t*)0x7fff001fed44 = t255;
    *(uint8_t*)0x7fff001fed43 = t256;
    *(uint8_t*)0x7fff001fed42 = t257;
    *(uint8_t*)0x7fff001fed41 = t258;
    *(uint64_t*)0x7fff001fed40 = v3552;

    // 0x18126bab0: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x91;
    *(uint8_t*)0x7fff001fed4a = 0x6a;
    *(uint8_t*)0x7fff001fed49 = 0x96;
    *(uint64_t*)0x7fff001fed48 = v3579;

    // 0x18126bac4: mov qword ptr [r14 + r10], r11
    *(uint8_t*)0x180320cbf = 0x0;
    *(uint8_t*)0x180320cbe = 0x0;
    *(uint8_t*)0x180320cbd = 0x0;
    *(uint8_t*)0x180320cbc = 0x0;
    *(uint8_t*)0x180320cbb = 0x91;
    *(uint8_t*)0x180320cba = 0x6a;
    *(uint8_t*)0x180320cb9 = 0x96;
    *(uint64_t*)0x180320cb8 = v3598;

    // 0x18126bb00: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xb0b19693d63d8c75;

    // 0x18126bb13: cmp rbx, r15
    *(bytes<0>*)<sym> = 0xb0b19693d63d8c76;

    // 0x18126bb19: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3688;

    // 0x18126bb54: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x18126bb93: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3175;

    // 0x18126bbab: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t259;
    *(uint8_t*)0x7fff001fed56 = t260;
    *(uint8_t*)0x7fff001fed55 = t261;
    *(uint8_t*)0x7fff001fed54 = t262;
    *(uint8_t*)0x7fff001fed53 = t263;
    *(uint8_t*)0x7fff001fed52 = t264;
    *(uint8_t*)0x7fff001fed51 = t265;
    *(uint64_t*)0x7fff001fed50 = v3867;

    // 0x18126bbe9: mov qword ptr [r15 + r10], r14
    *(uint8_t*)0x180320cc7 = 0x0;
    *(uint8_t*)0x180320cc6 = 0x0;
    *(uint8_t*)0x180320cc5 = 0x0;
    *(uint8_t*)0x180320cc4 = 0x0;
    *(uint8_t*)0x180320cc3 = 0x56;
    *(uint8_t*)0x180320cc2 = 0x92;
    *(uint8_t*)0x180320cc1 = 0x44;
    *(uint64_t*)0x180320cc0 = v3936;

    // 0x18126bc00: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x12;
    *(uint8_t*)0x7fff001fed66 = 0x72;
    *(uint8_t*)0x7fff001fed65 = 0xe;
    *(uint8_t*)0x7fff001fed64 = 0x65;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x5;
    *(uint8_t*)0x7fff001fed61 = 0x68;
    *(uint64_t*)0x7fff001fed60 = v3973;

    // 0x18126bc5a: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v3930;

    // 0x18126bc65: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t266;
    *(uint8_t*)0x7fff001fee1e = t267;
    *(uint8_t*)0x7fff001fee1d = t268;
    *(uint8_t*)0x7fff001fee1c = t269;
    *(uint8_t*)0x7fff001fee1b = t270;
    *(uint8_t*)0x7fff001fee1a = t271;
    *(uint8_t*)0x7fff001fee19 = t272;
    *(uint64_t*)0x7fff001fee18 = v4097;

    // 0x18126bdb7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3754c1b91ecc4f66;

    // 0x18126bdc8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4511;

    // 0x18126be84: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4728;

    // 0x18126bedc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x44c7f1d9fab81d09;

    // 0x18126bef0: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4850;

    // 0x18126bf23: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xc;
    *(uint8_t*)0x7fff001fed6e = 0xea;
    *(uint8_t*)0x7fff001fed6d = 0xb5;
    *(uint8_t*)0x7fff001fed6c = 0x8a;
    *(uint8_t*)0x7fff001fed6b = 0xeb;
    *(uint8_t*)0x7fff001fed6a = 0xb9;
    *(uint8_t*)0x7fff001fed69 = 0xd;
    *(uint64_t*)0x7fff001fed68 = v4921;

    // 0x18126c035: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x1c;
    *(uint8_t*)0x7fff001fed7e = 0x2b;
    *(uint8_t*)0x7fff001fed7d = 0xd7;
    *(uint8_t*)0x7fff001fed7c = 0x29;
    *(uint8_t*)0x7fff001fed7b = 0xa3;
    *(uint8_t*)0x7fff001fed7a = 0x5a;
    *(uint8_t*)0x7fff001fed79 = 0x23;
    *(uint64_t*)0x7fff001fed78 = v3988;

    // 0x18126c050: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5272;

    // 0x18126c08b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5345;

    // 0x18126c179: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5631;

    // 0x18126c1c6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3ec3fef9bd202f54;

    // 0x18126c1db: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5743;

    // 0x18126c1f0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5758;

    // 0x18126c233: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x24;
    *(uint8_t*)0x7fff001fedee = 0x1b;
    *(uint8_t*)0x7fff001feded = 0x32;
    *(uint8_t*)0x7fff001fedec = 0x4e;
    *(uint8_t*)0x7fff001fedeb = 0x13;
    *(uint8_t*)0x7fff001fedea = 0x3b;
    *(uint8_t*)0x7fff001fede9 = 0x81;
    *(uint64_t*)0x7fff001fede8 = v5835;

    // 0x18126c274: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xb;
    *(uint8_t*)0x7fff001feda6 = 0x7a;
    *(uint8_t*)0x7fff001feda5 = 0x5a;
    *(uint8_t*)0x7fff001feda4 = 0xd9;
    *(uint8_t*)0x7fff001feda3 = 0x44;
    *(uint8_t*)0x7fff001feda2 = 0xce;
    *(uint8_t*)0x7fff001feda1 = 0xca;
    *(uint64_t*)0x7fff001feda0 = v5929;

    // 0x18126c290: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5965;

    // 0x18126c2bb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6003;

    // 0x18126c2da: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6038;

    // 0x18126c2f5: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6071;

    // 0x18126c310: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6104;

    // 0x18126c31a: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6119;

    // 0x18126c38d: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = 0xb;
    *(uint8_t*)0x7fff001fee46 = 0x7a;
    *(uint8_t*)0x7fff001fee45 = 0x5a;
    *(uint8_t*)0x7fff001fee44 = 0xd9;
    *(uint8_t*)0x7fff001fee43 = 0x44;
    *(uint8_t*)0x7fff001fee42 = 0xce;
    *(uint8_t*)0x7fff001fee41 = 0xca;
    *(uint64_t*)0x7fff001fee40 = v5937;

    // 0x18126c390: mov qword ptr [rax + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6297;

    // 0x18126c3c2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x21;
    *(uint8_t*)0x7fff001fee06 = 0x2d;
    *(uint8_t*)0x7fff001fee05 = 0xf5;
    *(uint8_t*)0x7fff001fee04 = 0xb0;
    *(uint8_t*)0x7fff001fee03 = 0xa8;
    *(uint8_t*)0x7fff001fee02 = 0x3c;
    *(uint8_t*)0x7fff001fee01 = 0x8a;
    *(uint64_t*)0x7fff001fee00 = v6351;

    // 0x18126c422: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6291;

    // 0x18126c47d: mov qword ptr [rax + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t273;
    *(uint8_t*)0x7fff001feebe = t274;
    *(uint8_t*)0x7fff001feebd = t275;
    *(uint8_t*)0x7fff001feebc = t276;
    *(uint8_t*)0x7fff001feebb = t277;
    *(uint8_t*)0x7fff001feeba = t278;
    *(uint8_t*)0x7fff001feeb9 = t279;
    *(uint64_t*)0x7fff001feeb8 = v6613;

    // 0x18126c541: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x91;
    *(uint8_t*)0x7fff001feec2 = 0x6a;
    *(uint8_t*)0x7fff001feec1 = 0x96;
    *(uint64_t*)0x7fff001feec0 = v6862;

    // 0x18126c56d: mov qword ptr [rdx + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t280;
    *(uint8_t*)0x7fff001feee6 = t281;
    *(uint8_t*)0x7fff001feee5 = t282;
    *(uint8_t*)0x7fff001feee4 = t283;
    *(uint8_t*)0x7fff001feee3 = t284;
    *(uint8_t*)0x7fff001feee2 = t285;
    *(uint8_t*)0x7fff001feee1 = t286;
    *(uint64_t*)0x7fff001feee0 = v6917;

    // 0x18126c613: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = 0x12;
    *(uint8_t*)0x7fff001fef0e = 0x72;
    *(uint8_t*)0x7fff001fef0d = 0xe;
    *(uint8_t*)0x7fff001fef0c = 0x65;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x5;
    *(uint8_t*)0x7fff001fef09 = 0x68;
    *(uint64_t*)0x7fff001fef08 = v7133;

    // 0x18126c61b: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t287;
    *(uint8_t*)0x7fff001fef36 = t288;
    *(uint8_t*)0x7fff001fef35 = t289;
    *(uint8_t*)0x7fff001fef34 = t290;
    *(uint8_t*)0x7fff001fef33 = t291;
    *(uint8_t*)0x7fff001fef32 = t292;
    *(uint8_t*)0x7fff001fef31 = t293;
    *(uint64_t*)0x7fff001fef30 = v6497;

    // 0x18126c680: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v7271;

    // 0x18126c6be: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xaa;
    *(uint8_t*)0x7fff001fefde = 0x18;
    *(uint8_t*)0x7fff001fefdd = 0x2;
    *(uint8_t*)0x7fff001fefdc = 0x69;
    *(uint8_t*)0x7fff001fefdb = 0x7f;
    *(uint8_t*)0x7fff001fefda = 0xaf;
    *(uint8_t*)0x7fff001fefd9 = 0x1c;
    *(uint64_t*)0x7fff001fefd8 = v7336;

    // 0x1803a96ac: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x1803a96b1;

    // 0x1803a96b9: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x1803a96be;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t294;
    *(uint8_t*)0x7fff001feff6 = t295;
    *(uint8_t*)0x7fff001feff5 = t296;
    *(uint8_t*)0x7fff001feff4 = t297;
    *(uint8_t*)0x7fff001feff3 = t298;
    *(uint8_t*)0x7fff001feff2 = t299;
    *(uint8_t*)0x7fff001feff1 = t300;
    *(uint64_t*)0x7fff001feff0 = v7543;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t301;
    *(uint8_t*)0x7fff001fefee = t302;
    *(uint8_t*)0x7fff001fefed = t303;
    *(uint8_t*)0x7fff001fefec = t304;
    *(uint8_t*)0x7fff001fefeb = t305;
    *(uint8_t*)0x7fff001fefea = t306;
    *(uint8_t*)0x7fff001fefe9 = t307;
    *(uint64_t*)0x7fff001fefe8 = v7501;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t308;
    *(uint8_t*)0x7fff001fefe6 = t309;
    *(uint8_t*)0x7fff001fefe5 = t310;
    *(uint8_t*)0x7fff001fefe4 = t311;
    *(uint8_t*)0x7fff001fefe3 = t312;
    *(uint8_t*)0x7fff001fefe2 = t313;
    *(uint8_t*)0x7fff001fefe1 = t314;
    *(uint64_t*)0x7fff001fefe0 = v7535;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7529;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t315;
```
