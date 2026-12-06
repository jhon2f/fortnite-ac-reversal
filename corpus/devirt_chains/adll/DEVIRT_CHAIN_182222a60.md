# Devirtualized pseudocode — chain adll_182222a60

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182222a60` |
| seed | `0x1846b0f9dff16dc5` |
| insns_emulated | `1029` |
| expected_insns | `938` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 914 |
| raw mem_writes | 1203 |
| stmts after lifting | 2117 |
| constant-only writes before fold | 1314 |
| constant-only writes after fold  | 1314 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 680 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x24258d7eb3c98159
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2852 - v2846)
    t2 = (v3422 - v2805)
    t3 = (v3601 + v2956)
    t4 = (v3618 - v3608)
    t5 = (v3646 + v3625)
    t6 = (v3748 + v3633)
    t7 = (v4069 - v4071)
    t8 = (v4073 - v4035)
    t9 = (v4129 + v4121)
   t10 = (v4035 + v4071)
   t11 = (v6135 - v6133)
   t12 = (v6137 - v6126)
   t13 = (v6166 + v6145)
   t14 = (v6220 + v6266)
   t15 = (v6432 - v6430)
   t16 = -(v6449)
   t17 = (v6463 - v3021)
   t18 = (v6492 - v6430)
   t19 = (v6494 - v6488)
   t20 = (v6430 + v6516)
   t21 = (v6434 - v6516)
   t22 = -(v6516)
   t23 = (v6636 - v6638)
   t24 = (v6640 - v6648)
   t25 = (v6658 + v6650)
   t26 = (v6668 + v6682)
   t27 = (v6682 - v6449)
   t28 = (v6459 + v6449)
   t29 = (v6709 - v6459)
   t30 = (v6731 - v6717)
   t31 = -(v6749)
   t32 = (v6848 - v6850)
   t33 = (v6852 + v6126)
   t34 = (v6870 - v6850)
   t35 = (v6872 + v6880)
   t36 = (v6918 + v6910)
   t37 = -(v6930)
   t38 = (v6970 + v6880)
   t39 = (v7000 + v6880)
   t40 = (v7097 + v7099)
   t41 = (v7109 - v7101)
   t42 = (v7133 - v7101)
   t43 = -(v7125)
   t44 = (v7700 * v7698)
   t45 = (v7706 >> 0x20)
   t46 = (v7715 >> 0x3c)
   t47 = (v7708 >> (zext<64>(extract<7:0>(v7717)) & 0x3f))
   t48 = (v7724 ^ v7702)
   t49 = (v7731 * v7698)
   t50 = (v7738 ^ v7590)
   t51 = (v7749 * v7742)
   t52 = (v7755 ^ v7751)
   t53 = (v7742 * v7772)
   t54 = (v7778 ^ v7774)
   t55 = (v7797 * v7696)
   t56 = extract<127:64>((zext<?>(v7797) * zext<?>(v7696)))
   t57 = extract<63:0>(bvudiv(concat(v7800, v7799), zext<?>(v7600)))
   t58 = extract<63:0>(bvurem(concat(v7800, v7799), zext<?>(v7600)))
   t59 = extract<63:56>(v2056)
   t60 = extract<55:48>(v2056)
   t61 = extract<47:40>(v2056)
   t62 = extract<39:32>(v2056)
   t63 = extract<31:24>(v2056)
   t64 = extract<23:16>(v2056)
   t65 = extract<15:8>(v2056)
   t66 = extract<63:56>(v2055)
   t67 = extract<55:48>(v2055)
   t68 = extract<47:40>(v2055)
   t69 = extract<39:32>(v2055)
   t70 = extract<31:24>(v2055)
   t71 = extract<23:16>(v2055)
   t72 = extract<15:8>(v2055)
   t73 = extract<63:56>(v2049)
   t74 = extract<55:48>(v2049)
   t75 = extract<47:40>(v2049)
   t76 = extract<39:32>(v2049)
   t77 = extract<31:24>(v2049)
   t78 = extract<23:16>(v2049)
   t79 = extract<15:8>(v2049)
   t80 = extract<63:56>(v2053)
   t81 = extract<55:48>(v2053)
   t82 = extract<47:40>(v2053)
   t83 = extract<39:32>(v2053)
   t84 = extract<31:24>(v2053)
   t85 = extract<23:16>(v2053)
   t86 = extract<15:8>(v2053)
   t87 = extract<63:56>(v2054)
   t88 = extract<55:48>(v2054)
   t89 = extract<47:40>(v2054)
   t90 = extract<39:32>(v2054)
   t91 = extract<31:24>(v2054)
   t92 = extract<23:16>(v2054)
   t93 = extract<15:8>(v2054)
   t94 = extract<63:56>(v2050)
   t95 = extract<55:48>(v2050)
   t96 = extract<47:40>(v2050)
   t97 = extract<39:32>(v2050)
   t98 = extract<31:24>(v2050)
   t99 = extract<23:16>(v2050)
  t100 = extract<15:8>(v2050)
  t101 = extract<63:56>(v2059)
  t102 = extract<55:48>(v2059)
  t103 = extract<47:40>(v2059)
  t104 = extract<39:32>(v2059)
  t105 = extract<31:24>(v2059)
  t106 = extract<23:16>(v2059)
  t107 = extract<15:8>(v2059)
  t108 = extract<63:56>(v2058)
  t109 = extract<55:48>(v2058)
  t110 = extract<47:40>(v2058)
  t111 = extract<39:32>(v2058)
  t112 = extract<31:24>(v2058)
  t113 = extract<23:16>(v2058)
  t114 = extract<15:8>(v2058)
  t115 = extract<63:56>(v2057)
  t116 = extract<55:48>(v2057)
  t117 = extract<47:40>(v2057)
  t118 = extract<39:32>(v2057)
  t119 = extract<31:24>(v2057)
  t120 = extract<23:16>(v2057)
  t121 = extract<15:8>(v2057)
  t122 = extract<63:56>(v2048)
  t123 = extract<55:48>(v2048)
  t124 = extract<47:40>(v2048)
  t125 = extract<39:32>(v2048)
  t126 = extract<31:24>(v2048)
  t127 = extract<23:16>(v2048)
  t128 = extract<15:8>(v2048)
  t129 = extract<63:56>(v2051)
  t130 = extract<55:48>(v2051)
  t131 = extract<47:40>(v2051)
  t132 = extract<39:32>(v2051)
  t133 = extract<31:24>(v2051)
  t134 = extract<23:16>(v2051)
  t135 = extract<15:8>(v2051)
  t136 = extract<63:56>(v2820)
  t137 = extract<55:48>(v2820)
  t138 = extract<47:40>(v2820)
  t139 = extract<39:32>(v2820)
  t140 = extract<31:24>(v2820)
  t141 = extract<23:16>(v2820)
  t142 = extract<15:8>(v2820)
  t143 = extract<63:56>(v2833)
  t144 = extract<55:48>(v2833)
  t145 = extract<47:40>(v2833)
  t146 = extract<39:32>(v2833)
  t147 = extract<31:24>(v2833)
  t148 = extract<23:16>(v2833)
  t149 = extract<15:8>(v2833)
  t150 = extract<63:56>(v2846)
  t151 = extract<55:48>(v2846)
  t152 = extract<47:40>(v2846)
  t153 = extract<39:32>(v2846)
  t154 = extract<31:24>(v2846)
  t155 = extract<23:16>(v2846)
  t156 = extract<15:8>(v2846)
  t157 = extract<63:56>(v2922)
  t158 = extract<55:48>(v2922)
  t159 = extract<47:40>(v2922)
  t160 = extract<39:32>(v2922)
  t161 = extract<31:24>(v2922)
  t162 = extract<23:16>(v2922)
  t163 = extract<15:8>(v2922)
  t164 = extract<63:56>(v2943)
  t165 = extract<55:48>(v2943)
  t166 = extract<47:40>(v2943)
  t167 = extract<39:32>(v2943)
  t168 = extract<31:24>(v2943)
  t169 = extract<23:16>(v2943)
  t170 = extract<15:8>(v2943)
  t171 = extract<63:56>(v2956)
  t172 = extract<55:48>(v2956)
  t173 = extract<47:40>(v2956)
  t174 = extract<39:32>(v2956)
  t175 = extract<31:24>(v2956)
  t176 = extract<23:16>(v2956)
  t177 = extract<15:8>(v2956)
  t178 = extract<63:56>(v2969)
  t179 = extract<55:48>(v2969)
  t180 = extract<47:40>(v2969)
  t181 = extract<39:32>(v2969)
  t182 = extract<31:24>(v2969)
  t183 = extract<23:16>(v2969)
  t184 = extract<15:8>(v2969)
  t185 = extract<63:56>(v2982)
  t186 = extract<55:48>(v2982)
  t187 = extract<47:40>(v2982)
  t188 = extract<39:32>(v2982)
  t189 = extract<31:24>(v2982)
  t190 = extract<23:16>(v2982)
  t191 = extract<15:8>(v2982)
  t192 = extract<63:56>(v3008)
  t193 = extract<55:48>(v3008)
  t194 = extract<47:40>(v3008)
  t195 = extract<39:32>(v3008)
  t196 = extract<31:24>(v3008)
  t197 = extract<23:16>(v3008)
  t198 = extract<15:8>(v3008)
  t199 = extract<63:56>(v3021)
  t200 = extract<55:48>(v3021)
  t201 = extract<47:40>(v3021)
  t202 = extract<39:32>(v3021)
  t203 = extract<31:24>(v3021)
  t204 = extract<23:16>(v3021)
  t205 = extract<15:8>(v3021)
  t206 = extract<63:56>(v2805)
  t207 = extract<55:48>(v2805)
  t208 = extract<47:40>(v2805)
  t209 = extract<39:32>(v2805)
  t210 = extract<31:24>(v2805)
  t211 = extract<23:16>(v2805)
  t212 = extract<15:8>(v2805)
  t213 = extract<63:56>(v3608)
  t214 = extract<55:48>(v3608)
  t215 = extract<47:40>(v3608)
  t216 = extract<39:32>(v3608)
  t217 = extract<31:24>(v3608)
  t218 = extract<23:16>(v3608)
  t219 = extract<15:8>(v3608)
  t220 = extract<63:56>(v3648)
  t221 = extract<55:48>(v3648)
  t222 = extract<47:40>(v3648)
  t223 = extract<39:32>(v3648)
  t224 = extract<31:24>(v3648)
  t225 = extract<23:16>(v3648)
  t226 = extract<15:8>(v3648)
  t227 = extract<63:56>(v3750)
  t228 = extract<55:48>(v3750)
  t229 = extract<47:40>(v3750)
  t230 = extract<39:32>(v3750)
  t231 = extract<31:24>(v3750)
  t232 = extract<23:16>(v3750)
  t233 = extract<15:8>(v3750)
  t234 = extract<63:56>(v3769)
  t235 = extract<55:48>(v3769)
  t236 = extract<47:40>(v3769)
  t237 = extract<39:32>(v3769)
  t238 = extract<31:24>(v3769)
  t239 = extract<23:16>(v3769)
  t240 = extract<15:8>(v3769)
  t241 = extract<63:56>(v4159)
  t242 = extract<55:48>(v4159)
  t243 = extract<47:40>(v4159)
  t244 = extract<39:32>(v4159)
  t245 = extract<31:24>(v4159)
  t246 = extract<23:16>(v4159)
  t247 = extract<15:8>(v4159)
  t248 = extract<63:56>(v4493)
  t249 = extract<55:48>(v4493)
  t250 = extract<47:40>(v4493)
  t251 = extract<39:32>(v4493)
  t252 = extract<31:24>(v4493)
  t253 = extract<23:16>(v4493)
  t254 = extract<15:8>(v4493)
  t255 = extract<63:56>(v6270)
  t256 = extract<55:48>(v6270)
  t257 = extract<47:40>(v6270)
  t258 = extract<39:32>(v6270)
  t259 = extract<31:24>(v6270)
  t260 = extract<23:16>(v6270)
  t261 = extract<15:8>(v6270)
  t262 = extract<63:56>(v6473)
  t263 = extract<55:48>(v6473)
  t264 = extract<47:40>(v6473)
  t265 = extract<39:32>(v6473)
  t266 = extract<31:24>(v6473)
  t267 = extract<23:16>(v6473)
  t268 = extract<15:8>(v6473)
  t269 = extract<63:56>(v6615)
  t270 = extract<55:48>(v6615)
  t271 = extract<47:40>(v6615)
  t272 = extract<39:32>(v6615)
  t273 = extract<31:24>(v6615)
  t274 = extract<23:16>(v6615)
  t275 = extract<15:8>(v6615)
  t276 = extract<63:56>(v6690)
  t277 = extract<55:48>(v6690)
  t278 = extract<47:40>(v6690)
  t279 = extract<39:32>(v6690)
  t280 = extract<31:24>(v6690)
  t281 = extract<23:16>(v6690)
  t282 = extract<15:8>(v6690)
  t283 = extract<63:56>(v6827)
  t284 = extract<55:48>(v6827)
  t285 = extract<47:40>(v6827)
  t286 = extract<39:32>(v6827)
  t287 = extract<31:24>(v6827)
  t288 = extract<23:16>(v6827)
  t289 = extract<15:8>(v6827)
  t290 = extract<63:56>(v7078)
  t291 = extract<55:48>(v7078)
  t292 = extract<47:40>(v7078)
  t293 = extract<39:32>(v7078)
  t294 = extract<31:24>(v7078)
  t295 = extract<23:16>(v7078)
  t296 = extract<15:8>(v7078)
  t297 = extract<63:56>(v7223)
  t298 = extract<55:48>(v7223)
  t299 = extract<47:40>(v7223)
  t300 = extract<39:32>(v7223)
  t301 = extract<31:24>(v7223)
  t302 = extract<23:16>(v7223)
  t303 = extract<15:8>(v7223)
  t304 = extract<63:56>(v7626)
  t305 = extract<55:48>(v7626)
  t306 = extract<47:40>(v7626)
  t307 = extract<39:32>(v7626)
  t308 = extract<31:24>(v7626)
  t309 = extract<23:16>(v7626)
  t310 = extract<15:8>(v7626)
  t311 = extract<63:56>(v7616)
  t312 = extract<55:48>(v7616)
  t313 = extract<47:40>(v7616)
  t314 = extract<39:32>(v7616)
  t315 = extract<31:24>(v7616)
  t316 = extract<23:16>(v7616)
  t317 = extract<15:8>(v7616)
  t318 = extract<63:56>(v7582)
  t319 = extract<55:48>(v7582)
  t320 = extract<47:40>(v7582)
  t321 = extract<39:32>(v7582)
  t322 = extract<31:24>(v7582)
  t323 = extract<23:16>(v7582)
  t324 = extract<15:8>(v7582)
  t325 = (v7638 & v7757)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822692b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18226b26f: mov rbp, rsp
    rbp = v2770;

    // 0x18226b279: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18226b284: mov r15, qword ptr [r12 + 8]
    r15 = v2056;

    // 0x18226b292: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x18226b29e: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18226b2aa: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x18226b2af: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18226b2be: mov rax, rdx
    rax = v2850;

    // 0x18226b2c1: mov r13, rdx
    r13 = v2850;

    // 0x18226b2c4: sub rax, rsi
    rax = t1;

    // 0x18226b2f3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x18226b303: mov r14, rdx
    r14 = v2935;

    // 0x18226b306: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x18226b312: mov r11, qword ptr [r12 + 0xd8]
    r11 = v2059;

    // 0x18226b321: mov rcx, qword ptr [r12 + 0x118]
    rcx = v2058;

    // 0x18226b330: mov rcx, qword ptr [r12 + 0x130]
    rcx = v2057;

    // 0x18226b33f: mov rcx, qword ptr [r12 + 0x148]
    rcx = v2484;

    // 0x18226b34e: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x18226b35d: mov rcx, qword ptr [r12 + 0x168]
    rcx = v2051;

    // 0x18226b36c: mov rcx, qword ptr [r12 + 0x188]
    rcx = v2598;

    // 0x18226b378: mov rdx, qword ptr [r12 + 0x190]
    rdx = v2652;

    // 0x18226b394: mov rdi, r9
    rdi = v3049;

    // 0x18226b3aa: or rcx, rdi
    rcx = v3064;

    // 0x18226b3ad: mov rsi, r9
    rsi = v3049;

    // 0x18226b3ca: or rax, rsi
    rax = v3153;

    // 0x18226b3e0: mov rbx, rsi
    rbx = v3191;

    // 0x18226b408: or r9, rsi
    r9 = v3210;

    // 0x18226b412: mov rcx, r13
    rcx = v2854;

    // 0x18226b418: add rax, r9
    rax = v3167;

    // 0x18226b41b: sub rcx, r9
    rcx = v3268;

    // 0x18226b45c: add r9, r10
    r9 = v3338;

    // 0x18226b484: mov rsi, rcx
    rsi = v3375;

    // 0x18226b49b: mov rax, r13
    rax = v2854;

    // 0x18226b4a2: sub rax, r15
    rax = t2;

    // 0x18226b4a9: mov r9, r14
    r9 = v2941;

    // 0x18226b4c4: add rcx, rdi
    rcx = v3455;

    // 0x18226b4f9: mov rax, r13
    rax = v2854;

    // 0x18226b4fc: mov rdi, r13
    rdi = v2854;

    // 0x18226b502: sub rax, rcx
    rax = v3537;

    // 0x18226b518: add r14, rcx
    r14 = v3571;

    // 0x18226b51f: add r14, rsi
    r14 = v3579;

    // 0x18226b52f: add rcx, r11
    rcx = t3;

    // 0x18226b53f: sub rax, rcx
    rax = t4;

    // 0x18226b542: mov rsi, rcx
    rsi = v3608;

    // 0x18226b556: add rcx, rax
    rcx = t5;

    // 0x18226b559: mov r15, rcx
    r15 = v3648;

    // 0x18226b591: add r11, rax
    r11 = v3671;

    // 0x18226b5bf: add rcx, rsi
    rcx = t6;

    // 0x18226b5c9: add r15, rcx
    r15 = v3750;

    // 0x18226b5e7: mov r10, rsi
    r10 = v3809;

    // 0x18226b5fe: sub rcx, rax
    rcx = v3833;

    // 0x18226b611: mov r15, rdx
    r15 = v3047;

    // 0x18226b61b: add r11, rax
    r11 = v3859;

    // 0x18226b622: add r11, rsi
    r11 = v3880;

    // 0x18226b65a: mov rdx, rbx
    rdx = v3193;

    // 0x18226b661: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3034;

    // 0x18226b668: sub rcx, rsi
    rcx = v3966;

    // 0x18226b678: add rsi, rax
    rsi = v3902;

    // 0x18226b68c: add r13, r10
    r13 = v4002;

    // 0x18226b6bd: mov rax, rdi
    rax = v3535;

    // 0x18226b6c0: mov r12, qword ptr [rbp - 0x28]
    r12 = v2922;

    // 0x18226b6c4: sub rax, r12
    rax = t7;

    // 0x18226b6cb: mov rsi, r9
    rsi = v3447;

    // 0x18226b6da: sub rax, rbx
    rax = t8;

    // 0x18226b6dd: sub rax, rcx
    rax = v4113;

    // 0x18226b6ea: add rsi, rax
    rsi = t9;

    // 0x18226b6ed: add rbx, r12
    rbx = t10;

    // 0x18226b6f0: add rbx, rcx
    rbx = v4139;

    // 0x18226b6f7: add rbx, rsi
    rbx = v4147;

    // 0x18226b70b: mov r12, r8
    r12 = v2848;

    // 0x18226b72b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2807;

    // 0x18226b72f: mov r10, rdi
    r10 = v4217;

    // 0x18226b739: mov rcx, r10
    rcx = v4228;

    // 0x18226b740: mov rsi, r10
    rsi = v4228;

    // 0x18226b754: mov rax, rdi
    rax = v4217;

    // 0x18226b757: mov r8, rdi
    r8 = v4217;

    // 0x18226b761: mov rcx, rax
    rcx = v4270;

    // 0x18226b768: mov rdi, rax
    rdi = v4270;

    // 0x18226b78a: mov r10, r8
    r10 = v4261;

    // 0x18226b794: mov rcx, r10
    rcx = v4332;

    // 0x18226b79b: mov rdx, r10
    rdx = v4332;

    // 0x18226b7a2: shr rdx, cl
    rdx = v4347;

    // 0x18226b7ef: mov rax, r8
    rax = v4261;

    // 0x18226b7f9: mov rcx, rax
    rcx = v4462;

    // 0x18226b800: mov rdx, rax
    rdx = v4462;

    // 0x18226b814: mov r9, qword ptr [rbp - 0x20]
    r9 = v3769;

    // 0x18226b84e: mov rdi, r8
    rdi = v4261;

    // 0x18226b858: mov rcx, rdi
    rcx = v4580;

    // 0x18226b85f: mov r9, rdi
    r9 = v4580;

    // 0x18226b8a4: mov r8, rcx
    r8 = v4674;

    // 0x18226b8b5: mov r11, qword ptr [rbp - 0x18]
    r11 = v3049;

    // 0x18226b8b9: mov rdx, r11
    rdx = v4696;

    // 0x18226b8bc: xor rdx, rax
    rdx = v4694;

    // 0x18226b8c3: mov rcx, rdx
    rcx = v4707;

    // 0x18226b8ca: mov r9, rdx
    r9 = v4707;

    // 0x18226b8e1: mov rdi, r11
    rdi = v4696;

    // 0x18226b8e4: xor rdi, rdx
    rdi = v4743;

    // 0x18226b8eb: mov rcx, rdi
    rcx = v4754;

    // 0x18226b8f2: mov rsi, rdi
    rsi = v4754;

    // 0x18226b914: mov rdx, r11
    rdx = v4696;

    // 0x18226b917: xor rdx, rax
    rdx = v4805;

    // 0x18226b91e: mov rcx, rdx
    rcx = v4816;

    // 0x18226b925: mov rdi, rdx
    rdi = v4816;

    // 0x18226b957: mov r8, qword ptr [rbp - 0x10]
    r8 = v3193;

    // 0x18226b96b: sub rax, rbx
    rax = v4896;

    // 0x18226b98e: mov rdi, r11
    rdi = v4696;

    // 0x18226b991: xor rdi, rdx
    rdi = v4932;

    // 0x18226b998: mov rcx, rdi
    rcx = v4943;

    // 0x18226b99f: mov r10, rdi
    r10 = v4943;

    // 0x18226b9c8: mov rdi, rdx
    rdi = v5014;

    // 0x18226b9d5: mov r10, r11
    r10 = v4696;

    // 0x18226b9d8: xor r10, rdx
    r10 = v5018;

    // 0x18226b9df: mov rcx, r10
    rcx = v5029;

    // 0x18226b9e6: mov r8, r10
    r8 = v5029;

    // 0x18226ba0b: add rax, rbx
    rax = v4881;

    // 0x18226ba0e: mov rcx, r8
    rcx = v5089;

    // 0x18226ba11: sub rcx, rax
    rcx = v5115;

    // 0x18226ba25: add r10, rax
    r10 = v5107;

    // 0x18226ba32: mov r9, qword ptr [rbp - 0x70]
    r9 = v3034;

    // 0x18226ba36: mov rsi, r9
    rsi = v5149;

    // 0x18226ba39: xor rsi, rax
    rsi = v5147;

    // 0x18226ba40: mov rcx, rsi
    rcx = v5160;

    // 0x18226ba47: mov rdx, rsi
    rdx = v5160;

    // 0x18226ba5e: mov r8, r9
    r8 = v5149;

    // 0x18226ba61: xor r8, rdi
    r8 = v5196;

    // 0x18226ba68: mov rcx, r8
    rcx = v5207;

    // 0x18226ba6f: mov rsi, r8
    rsi = v5207;

    // 0x18226ba91: mov rdi, r9
    rdi = v5149;

    // 0x18226ba94: xor rdi, rax
    rdi = v5258;

    // 0x18226ba9b: mov rcx, rdi
    rcx = v5269;

    // 0x18226baa2: mov r8, rdi
    r8 = v5269;

    // 0x18226bad0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3447;

    // 0x18226bad9: mov rbx, r12
    rbx = v4187;

    // 0x18226baed: sub r12, r10
    r12 = v5358;

    // 0x18226bb12: mov rdi, r9
    rdi = v5149;

    // 0x18226bb15: xor rdi, rsi
    rdi = v5401;

    // 0x18226bb1c: mov rcx, rdi
    rcx = v5412;

    // 0x18226bb23: mov r8, rdi
    r8 = v5412;

    // 0x18226bb4a: mov r11, rsi
    r11 = v5476;

    // 0x18226bb57: mov rdi, r9
    rdi = v5149;

    // 0x18226bb5a: xor rdi, rsi
    rdi = v5480;

    // 0x18226bb61: mov rcx, rdi
    rcx = v5491;

    // 0x18226bb68: mov r8, rdi
    r8 = v5491;

    // 0x18226bb86: sub r8, r10
    r8 = v5551;

    // 0x18226bb89: sub r8, r12
    r8 = v5558;

    // 0x18226bba3: mov rdx, r9
    rdx = v5149;

    // 0x18226bba6: xor rdx, rax
    rdx = v5584;

    // 0x18226bbad: mov rcx, rdx
    rcx = v5595;

    // 0x18226bbb4: mov r15, rdx
    r15 = v5595;

    // 0x18226bbc8: mov rdi, r9
    rdi = v5149;

    // 0x18226bbcb: xor rdi, rsi
    rdi = v5624;

    // 0x18226bbd2: mov rcx, rdi
    rcx = v5635;

    // 0x18226bbd9: mov r8, rdi
    r8 = v5635;

    // 0x18226bc0b: mov r8, r9
    r8 = v5149;

    // 0x18226bc0e: mov rsi, r9
    rsi = v5149;

    // 0x18226bc11: xor rsi, rax
    rsi = v5702;

    // 0x18226bc18: mov rcx, rsi
    rcx = v5715;

    // 0x18226bc1f: mov rdi, rsi
    rdi = v5715;

    // 0x18226bc46: mov rax, qword ptr [rbp - 8]
    rax = v3809;

    // 0x18226bc51: add rsi, r10
    rsi = v5139;

    // 0x18226bc5e: sub r9, rsi
    r9 = v5796;

    // 0x18226bc7f: mov rdi, r8
    rdi = v5704;

    // 0x18226bc82: mov r13, r8
    r13 = v5704;

    // 0x18226bc85: xor rdi, rax
    rdi = v5839;

    // 0x18226bc8c: mov rcx, rdi
    rcx = v5852;

    // 0x18226bc93: mov r8, rdi
    r8 = v5852;

    // 0x18226bcb6: mov rax, qword ptr [rbp - 0x48]
    rax = v4094;

    // 0x18226bcba: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2922;

    // 0x18226bcbe: mov rax, qword ptr [rax + rcx]
    rax = v3474;

    // 0x18226bcd0: mov rax, qword ptr [rbp - 0x40]
    rax = v4159;

    // 0x18226bcdf: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4372;

    // 0x18226bced: mov rdi, rdx
    rdi = v5956;

    // 0x18226bcfa: mov rdx, r13
    rdx = v5843;

    // 0x18226bcfd: xor rdx, r8
    rdx = v5960;

    // 0x18226bd04: mov rcx, rdx
    rcx = v5971;

    // 0x18226bd0b: mov rax, rdx
    rax = v5971;

    // 0x18226bd24: sub rax, r10
    rax = v6020;

    // 0x18226bd27: sub rax, r12
    rax = v6027;

    // 0x18226bd2a: sub rax, r14
    rax = v6035;

    // 0x18226bd2d: sub rax, r9
    rax = v6043;

    // 0x18226bd3d: add rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x18226bd44: add rsi, r9
    rsi = v6069;

    // 0x18226bd58: mov r9, rdi
    r9 = v6002;

    // 0x18226bd5b: add rax, rcx
    rax = v6087;

    // 0x18226bd5e: mov rdi, rax
    rdi = v6101;

    // 0x18226bd6f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4187;

    // 0x18226bd79: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2995;

    // 0x18226bd80: mov rax, qword ptr [rbp - 0x60]
    rax = v2805;

    // 0x18226bd84: sub rax, rdx
    rax = t11;

    // 0x18226bd87: sub rax, rcx
    rax = t12;

    // 0x18226bd8a: mov r8, rcx
    r8 = v6126;

    // 0x18226bd9b: add rcx, rax
    rcx = t13;

    // 0x18226bda8: mov rax, rsi
    rax = v6124;

    // 0x18226bdba: or rbx, qword ptr [rbp - 0x68]
    rbx = v2892;

    // 0x18226bdcf: mov rax, r9
    rax = v6099;

    // 0x18226bdd2: mov r8, r9
    r8 = v6099;

    // 0x18226bdd5: or rax, qword ptr [rbp - 0x18]
    rax = v5806;

    // 0x18226bddd: mov r14, qword ptr [rbp - 0x30]
    r14 = v5522;

    // 0x18226bde1: or rbx, r14
    rbx = v6209;

    // 0x18226bde4: or rbx, rax
    rbx = v6252;

    // 0x18226bde7: imul rcx, rbx
    rcx = v6168;

    // 0x18226bdeb: add rdx, rcx
    rdx = t14;

    // 0x18226bdee: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x18226bdf9: mov rax, qword ptr [rbp - 0x50]
    rax = v4540;

    // 0x18226be01: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4657;

    // 0x18226be0b: mov rax, qword ptr [rbp - 0x10]
    rax = v5089;

    // 0x18226be23: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5060;

    // 0x18226be4b: add rcx, r10
    rcx = v6363;

    // 0x18226be4e: mov rax, qword ptr [rbp - 0xc8]
    rax = v4906;

    // 0x18226be5d: sub r10, rcx
    r10 = v6359;

    // 0x18226be6a: add rcx, r10
    rcx = v6398;

    // 0x18226be75: or r12, rax
    r12 = v6373;

    // 0x18226be78: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2833;

    // 0x18226be7f: mov rax, qword ptr [rbp - 0x80]
    rax = v2807;

    // 0x18226be83: sub rax, rcx
    rax = t15;

    // 0x18226be86: or rsi, r12
    rsi = v6313;

    // 0x18226be89: mov r9, qword ptr [rbp - 0x110]
    r9 = v2943;

    // 0x18226be90: sub r11, r9
    r11 = t16;

    // 0x18226be93: imul r11, rsi
    r11 = v6451;

    // 0x18226be97: mov rdx, qword ptr [rbp - 8]
    rdx = v5920;

    // 0x18226be9b: sub rdx, qword ptr [rbp - 0x98]
    rdx = t17;

    // 0x18226bea2: imul rdx, rsi
    rdx = v6465;

    // 0x18226beaa: imul rsi, rax
    rsi = v6434;

    // 0x18226beae: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2956;

    // 0x18226beb5: sub rdx, rcx
    rdx = t18;

    // 0x18226beb8: sub rdx, rsi
    rdx = t19;

    // 0x18226bebb: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5368;

    // 0x18226bec6: add rdx, rsi
    rdx = v6488;

    // 0x18226bec9: add rcx, rdx
    rcx = t20;

    // 0x18226becc: sub rax, rdx
    rax = t21;

    // 0x18226becf: neg rdx
    rdx = t22;

    // 0x18226bed2: mov rsi, rdx
    rsi = v6540;

    // 0x18226bed9: add rcx, rsi
    rcx = v6524;

    // 0x18226bedc: sub rax, rsi
    rax = v6532;

    // 0x18226bedf: sub rdx, rsi
    rdx = v6540;

    // 0x18226bee2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5806;

    // 0x18226beea: add rcx, rax
    rcx = v6554;

    // 0x18226beed: sub rdx, rax
    rdx = v6570;

    // 0x18226bef8: add rdx, rcx
    rdx = v6584;

    // 0x18226befb: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x18226bf03: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2846;

    // 0x18226bf0a: mov rax, qword ptr [rbp - 0x88]
    rax = v2995;

    // 0x18226bf11: sub rsi, rax
    rsi = t23;

    // 0x18226bf14: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6180;

    // 0x18226bf18: sub rsi, rcx
    rsi = t24;

    // 0x18226bf25: add rdx, rsi
    rdx = t25;

    // 0x18226bf28: imul rdx, rbx
    rdx = v6660;

    // 0x18226bf3c: add rdx, rsi
    rdx = t26;

    // 0x18226bf43: sub rsi, r9
    rsi = t27;

    // 0x18226bf46: lea rdx, [r11 + r9]
    rdx = t28;

    // 0x18226bf4a: sub rsi, r11
    rsi = t29;

    // 0x18226bf51: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2969;

    // 0x18226bf58: sub rcx, rdx
    rcx = t30;

    // 0x18226bf5b: add rdx, rsi
    rdx = v6717;

    // 0x18226bf5e: add r11, rsi
    r11 = v6459;

    // 0x18226bf61: sub rcx, rsi
    rcx = v6733;

    // 0x18226bf64: neg r11
    r11 = t31;

    // 0x18226bf67: mov rsi, r11
    rsi = v6765;

    // 0x18226bf6e: add rdx, rsi
    rdx = v6741;

    // 0x18226bf71: sub rcx, rsi
    rcx = v6757;

    // 0x18226bf74: sub r11, rsi
    r11 = v6765;

    // 0x18226bf7b: add rdx, rcx
    rdx = v6779;

    // 0x18226bf7e: sub r11, rcx
    r11 = v6795;

    // 0x18226bf85: add r11, rdx
    r11 = v6807;

    // 0x18226bf8c: mov r11, r13
    r11 = v6623;

    // 0x18226bf8f: mov rdx, rax
    rdx = v6638;

    // 0x18226bf92: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3608;

    // 0x18226bf99: sub rdx, rcx
    rdx = t32;

    // 0x18226bf9c: add rdx, qword ptr [rbp - 0x40]
    rdx = t33;

    // 0x18226bfa0: mov r9, rdx
    r9 = v6860;

    // 0x18226bfa3: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3008;

    // 0x18226bfaa: sub rbx, rcx
    rbx = t34;

    // 0x18226bfb7: lea rsi, [rbx + rdx]
    rsi = t35;

    // 0x18226bfc0: mov rax, qword ptr [rbp - 0xe8]
    rax = v3648;

    // 0x18226bfc7: sub rax, rsi
    rax = v6888;

    // 0x18226bfce: sub r9, rsi
    r9 = v6868;

    // 0x18226bfd1: sub r9, rax
    r9 = v6902;

    // 0x18226bfde: add rdi, r9
    rdi = t36;

    // 0x18226bfe5: add rsi, rcx
    rsi = v6850;

    // 0x18226bfe8: mov r8, qword ptr [rbp - 0x28]
    r8 = v5943;

    // 0x18226bfec: sub r8, rsi
    r8 = t37;

    // 0x18226bfef: sub r8, rax
    r8 = v6940;

    // 0x18226bff2: mov rcx, r15
    rcx = v6510;

    // 0x18226bff9: sub rbx, r9
    rbx = v6872;

    // 0x18226bffc: sub rbx, rdi
    rbx = v6962;

    // 0x18226bfff: add rbx, rdx
    rbx = t38;

    // 0x18226c002: mov rsi, rbx
    rsi = v6978;

    // 0x18226c009: sub r8, rdi
    r8 = v6948;

    // 0x18226c00c: sub r8, rsi
    r8 = v6992;

    // 0x18226c00f: add r8, rdx
    r8 = t39;

    // 0x18226c012: mov rax, qword ptr [rbp - 0xf8]
    rax = v3750;

    // 0x18226c019: add rax, r9
    rax = v7016;

    // 0x18226c01c: add rax, rdi
    rax = v7018;

    // 0x18226c01f: sub rbx, rsi
    rbx = v6978;

    // 0x18226c022: add rax, rsi
    rax = v7026;

    // 0x18226c025: mov r13, qword ptr [rbp - 0x18]
    r13 = v5806;

    // 0x18226c02d: sub rbx, r8
    rbx = v7034;

    // 0x18226c030: add rax, r8
    rax = v7042;

    // 0x18226c033: mov r15, qword ptr [rbp - 0x38]
    r15 = v6230;

    // 0x18226c03b: add rax, rbx
    rax = v7064;

    // 0x18226c045: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3021;

    // 0x18226c04c: mov rax, qword ptr [rbp - 8]
    rax = v6473;

    // 0x18226c050: add rdx, rax
    rdx = t40;

    // 0x18226c053: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2982;

    // 0x18226c05a: sub rdi, rdx
    rdi = t41;

    // 0x18226c061: mov r9, rcx
    r9 = v6956;

    // 0x18226c064: add rax, rdi
    rax = v7099;

    // 0x18226c067: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2820;

    // 0x18226c06e: sub rsi, rdx
    rsi = t42;

    // 0x18226c071: sub rsi, rdi
    rsi = v7135;

    // 0x18226c074: add rdi, rdx
    rdi = v7101;

    // 0x18226c077: neg rax
    rax = t43;

    // 0x18226c07a: mov rdx, rax
    rdx = v7159;

    // 0x18226c07d: mov rbx, r14
    rbx = v6250;

    // 0x18226c084: sub rsi, rdx
    rsi = v7143;

    // 0x18226c087: sub rax, rdx
    rax = v7159;

    // 0x18226c08a: add rdi, rdx
    rdi = v7151;

    // 0x18226c091: sub rax, rsi
    rax = v7183;

    // 0x18226c094: add rdi, rsi
    rdi = v7191;

    // 0x18226c09b: add rdi, rax
    rdi = v7211;

    // 0x18226c0a5: mov rax, qword ptr [rbp - 0x100]
    rax = v3375;

    // 0x18226c0ac: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3911;

    // 0x18226c0c7: mov r14, qword ptr [rbp - 0x50]
    r14 = v6408;

    // 0x18226c0cb: sub r10, r14
    r10 = v6390;

    // 0x18226c0d8: add rcx, r10
    rcx = v7278;

    // 0x18226c0db: mov rsi, r9
    rsi = v7123;

    // 0x18226c0e2: or rsi, rbx
    rsi = v7169;

    // 0x18226c0e5: or rsi, qword ptr [rbp - 0x68]
    rsi = v6232;

    // 0x18226c0e9: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3034;

    // 0x18226c0f0: sub rdi, rdx
    rdi = v7310;

    // 0x18226c0f3: mov r9, rdi
    r9 = v7318;

    // 0x18226c107: add rdx, qword ptr [rbp - 0x108]
    rdx = v3455;

    // 0x18226c10e: add rdx, rdi
    rdx = v7342;

    // 0x18226c118: mov rax, qword ptr [rbp - 0x90]
    rax = v4387;

    // 0x18226c133: add rdx, qword ptr [rbp - 0x10]
    rdx = v7381;

    // 0x18226c14d: sub r10, rcx
    r10 = v7270;

    // 0x18226c15a: add rsi, r10
    rsi = v7422;

    // 0x18226c161: sub r10, rsi
    r10 = v7414;

    // 0x18226c16e: add rdi, r10
    rdi = v7444;

    // 0x18226c175: sub r10, rdi
    r10 = v7436;

    // 0x18226c182: add r8, r10
    r8 = v7466;

    // 0x18226c189: add rdx, qword ptr [rbp - 0xe0]
    rdx = v3047;

    // 0x18226c190: add rdx, qword ptr [rbp - 0x58]
    rdx = v7480;

    // 0x18226c194: add rdx, r14
    rdx = v7488;

    // 0x18226c197: add rdx, rcx
    rdx = v7496;

    // 0x18226c19a: add rdx, rsi
    rdx = v7504;

    // 0x18226c19d: add rdx, rdi
    rdx = v7512;

    // 0x18226c1a0: add rdx, r8
    rdx = v7520;

    // 0x18226c1b4: mov r12, r11
    r12 = v6846;

    // 0x18226c1be: pop rbp
    rbp = v2057;

    // 0x18221c275: mov rsp, r12
    rsp = v7554;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6270;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6615;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6690;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6827;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7078;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7223;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7350;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7636;

    // 0x18005c632: mov rsi, rdx
    rsi = v7590;

    // 0x18005c635: imul rsi, r11
    rsi = t44;

    // 0x18005c639: mov rax, rsi
    rax = v7702;

    // 0x18005c63c: shr rax, 0x20
    rax = t45;

    // 0x18005c640: mov rcx, rsi
    rcx = v7702;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t46;

    // 0x18005c647: shr rax, cl
    rax = t47;

    // 0x18005c64a: xor rax, rsi
    rax = t48;

    // 0x18005c64d: imul rax, r11
    rax = t49;

    // 0x18005c651: xor rax, rdx
    rax = t50;

    // 0x18005c65e: imul rdx, rax
    rdx = t51;

    // 0x18005c66c: xor rcx, rdx
    rcx = t52;

    // 0x18005c67e: imul rax, rdx
    rax = t53;

    // 0x18005c68c: xor rsi, rax
    rsi = t54;

    // 0x18005c68f: mov r11, rcx
    r11 = v7757;

    // 0x18005c697: mov rax, r11
    rax = v7787;

    // 0x18005c69a: mul r10
    rax = t55;
    rdx = t56;

    // 0x18005c69d: div r8
    rax = t57;
    rdx = t58;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t59;
    *(uint8_t*)0x7fff001fee4e = t60;
    *(uint8_t*)0x7fff001fee4d = t61;
    *(uint8_t*)0x7fff001fee4c = t62;
    *(uint8_t*)0x7fff001fee4b = t63;
    *(uint8_t*)0x7fff001fee4a = t64;
    *(uint8_t*)0x7fff001fee49 = t65;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t66;
    *(uint8_t*)0x7fff001fee6e = t67;
    *(uint8_t*)0x7fff001fee6d = t68;
    *(uint8_t*)0x7fff001fee6c = t69;
    *(uint8_t*)0x7fff001fee6b = t70;
    *(uint8_t*)0x7fff001fee6a = t71;
    *(uint8_t*)0x7fff001fee69 = t72;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t73;
    *(uint8_t*)0x7fff001fee76 = t74;
    *(uint8_t*)0x7fff001fee75 = t75;
    *(uint8_t*)0x7fff001fee74 = t76;
    *(uint8_t*)0x7fff001fee73 = t77;
    *(uint8_t*)0x7fff001fee72 = t78;
    *(uint8_t*)0x7fff001fee71 = t79;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t80;
    *(uint8_t*)0x7fff001fee7e = t81;
    *(uint8_t*)0x7fff001fee7d = t82;
    *(uint8_t*)0x7fff001fee7c = t83;
    *(uint8_t*)0x7fff001fee7b = t84;
    *(uint8_t*)0x7fff001fee7a = t85;
    *(uint8_t*)0x7fff001fee79 = t86;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t87;
    *(uint8_t*)0x7fff001fee96 = t88;
    *(uint8_t*)0x7fff001fee95 = t89;
    *(uint8_t*)0x7fff001fee94 = t90;
    *(uint8_t*)0x7fff001fee93 = t91;
    *(uint8_t*)0x7fff001fee92 = t92;
    *(uint8_t*)0x7fff001fee91 = t93;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t94;
    *(uint8_t*)0x7fff001feeae = t95;
    *(uint8_t*)0x7fff001feead = t96;
    *(uint8_t*)0x7fff001feeac = t97;
    *(uint8_t*)0x7fff001feeab = t98;
    *(uint8_t*)0x7fff001feeaa = t99;
    *(uint8_t*)0x7fff001feea9 = t100;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t101;
    *(uint8_t*)0x7fff001fef1e = t102;
    *(uint8_t*)0x7fff001fef1d = t103;
    *(uint8_t*)0x7fff001fef1c = t104;
    *(uint8_t*)0x7fff001fef1b = t105;
    *(uint8_t*)0x7fff001fef1a = t106;
    *(uint8_t*)0x7fff001fef19 = t107;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t108;
    *(uint8_t*)0x7fff001fef5e = t109;
    *(uint8_t*)0x7fff001fef5d = t110;
    *(uint8_t*)0x7fff001fef5c = t111;
    *(uint8_t*)0x7fff001fef5b = t112;
    *(uint8_t*)0x7fff001fef5a = t113;
    *(uint8_t*)0x7fff001fef59 = t114;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t115;
    *(uint8_t*)0x7fff001fef76 = t116;
    *(uint8_t*)0x7fff001fef75 = t117;
    *(uint8_t*)0x7fff001fef74 = t118;
    *(uint8_t*)0x7fff001fef73 = t119;
    *(uint8_t*)0x7fff001fef72 = t120;
    *(uint8_t*)0x7fff001fef71 = t121;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t122;
    *(uint8_t*)0x7fff001fefa6 = t123;
    *(uint8_t*)0x7fff001fefa5 = t124;
    *(uint8_t*)0x7fff001fefa4 = t125;
    *(uint8_t*)0x7fff001fefa3 = t126;
    *(uint8_t*)0x7fff001fefa2 = t127;
    *(uint8_t*)0x7fff001fefa1 = t128;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t129;
    *(uint8_t*)0x7fff001fefae = t130;
    *(uint8_t*)0x7fff001fefad = t131;
    *(uint8_t*)0x7fff001fefac = t132;
    *(uint8_t*)0x7fff001fefab = t133;
    *(uint8_t*)0x7fff001fefaa = t134;
    *(uint8_t*)0x7fff001fefa9 = t135;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t59;
    *(uint8_t*)0x7fff001fee26 = t60;
    *(uint8_t*)0x7fff001fee25 = t61;
    *(uint8_t*)0x7fff001fee24 = t62;
    *(uint8_t*)0x7fff001fee23 = t63;
    *(uint8_t*)0x7fff001fee22 = t64;
    *(uint8_t*)0x7fff001fee21 = t65;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182222a77: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822692c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822692d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18226b26e: push rbp
    *(uint8_t*)0x7fff001fee37 = t115;
    *(uint8_t*)0x7fff001fee36 = t116;
    *(uint8_t*)0x7fff001fee35 = t117;
    *(uint8_t*)0x7fff001fee34 = t118;
    *(uint8_t*)0x7fff001fee33 = t119;
    *(uint8_t*)0x7fff001fee32 = t120;
    *(uint8_t*)0x7fff001fee31 = t121;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18226b27d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x9d;
    *(uint8_t*)0x7fff001fed96 = 0x87;
    *(uint8_t*)0x7fff001fed95 = 0x36;
    *(uint8_t*)0x7fff001fed94 = 0xdb;
    *(uint8_t*)0x7fff001fed93 = 0x98;
    *(uint8_t*)0x7fff001fed92 = 0x65;
    *(uint8_t*)0x7fff001fed91 = 0x79;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x18226b28e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x18226b297: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t136;
    *(uint8_t*)0x7fff001fecf6 = t137;
    *(uint8_t*)0x7fff001fecf5 = t138;
    *(uint8_t*)0x7fff001fecf4 = t139;
    *(uint8_t*)0x7fff001fecf3 = t140;
    *(uint8_t*)0x7fff001fecf2 = t141;
    *(uint8_t*)0x7fff001fecf1 = t142;
    *(uint64_t*)0x7fff001fecf0 = v2820;

    // 0x18226b2a3: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t143;
    *(uint8_t*)0x7fff001fed16 = t144;
    *(uint8_t*)0x7fff001fed15 = t145;
    *(uint8_t*)0x7fff001fed14 = t146;
    *(uint8_t*)0x7fff001fed13 = t147;
    *(uint8_t*)0x7fff001fed12 = t148;
    *(uint8_t*)0x7fff001fed11 = t149;
    *(uint64_t*)0x7fff001fed10 = v2833;

    // 0x18226b2c7: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t150;
    *(uint8_t*)0x7fff001fed1e = t151;
    *(uint8_t*)0x7fff001fed1d = t152;
    *(uint8_t*)0x7fff001fed1c = t153;
    *(uint8_t*)0x7fff001fed1b = t154;
    *(uint8_t*)0x7fff001fed1a = t155;
    *(uint8_t*)0x7fff001fed19 = t156;
    *(uint64_t*)0x7fff001fed18 = v2846;

    // 0x18226b2da: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcab15d6c375e20d9;

    // 0x18226b2e0: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2892;

    // 0x18226b2f0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcab15d6c375e20da;

    // 0x18226b2f8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t157;
    *(uint8_t*)0x7fff001fee0e = t158;
    *(uint8_t*)0x7fff001fee0d = t159;
    *(uint8_t*)0x7fff001fee0c = t160;
    *(uint8_t*)0x7fff001fee0b = t161;
    *(uint8_t*)0x7fff001fee0a = t162;
    *(uint8_t*)0x7fff001fee09 = t163;
    *(uint64_t*)0x7fff001fee08 = v2922;

    // 0x18226b30b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t164;
    *(uint8_t*)0x7fff001fed26 = t165;
    *(uint8_t*)0x7fff001fed25 = t166;
    *(uint8_t*)0x7fff001fed24 = t167;
    *(uint8_t*)0x7fff001fed23 = t168;
    *(uint8_t*)0x7fff001fed22 = t169;
    *(uint8_t*)0x7fff001fed21 = t170;
    *(uint64_t*)0x7fff001fed20 = v2943;

    // 0x18226b31a: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t171;
    *(uint8_t*)0x7fff001fed66 = t172;
    *(uint8_t*)0x7fff001fed65 = t173;
    *(uint8_t*)0x7fff001fed64 = t174;
    *(uint8_t*)0x7fff001fed63 = t175;
    *(uint8_t*)0x7fff001fed62 = t176;
    *(uint8_t*)0x7fff001fed61 = t177;
    *(uint64_t*)0x7fff001fed60 = v2956;

    // 0x18226b329: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t178;
    *(uint8_t*)0x7fff001fed0e = t179;
    *(uint8_t*)0x7fff001fed0d = t180;
    *(uint8_t*)0x7fff001fed0c = t181;
    *(uint8_t*)0x7fff001fed0b = t182;
    *(uint8_t*)0x7fff001fed0a = t183;
    *(uint8_t*)0x7fff001fed09 = t184;
    *(uint64_t*)0x7fff001fed08 = v2969;

    // 0x18226b338: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t185;
    *(uint8_t*)0x7fff001fecfe = t186;
    *(uint8_t*)0x7fff001fecfd = t187;
    *(uint8_t*)0x7fff001fecfc = t188;
    *(uint8_t*)0x7fff001fecfb = t189;
    *(uint8_t*)0x7fff001fecfa = t190;
    *(uint8_t*)0x7fff001fecf9 = t191;
    *(uint64_t*)0x7fff001fecf8 = v2982;

    // 0x18226b347: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2995;

    // 0x18226b356: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t192;
    *(uint8_t*)0x7fff001fed06 = t193;
    *(uint8_t*)0x7fff001fed05 = t194;
    *(uint8_t*)0x7fff001fed04 = t195;
    *(uint8_t*)0x7fff001fed03 = t196;
    *(uint8_t*)0x7fff001fed02 = t197;
    *(uint8_t*)0x7fff001fed01 = t198;
    *(uint64_t*)0x7fff001fed00 = v3008;

    // 0x18226b365: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t199;
    *(uint8_t*)0x7fff001fed9e = t200;
    *(uint8_t*)0x7fff001fed9d = t201;
    *(uint8_t*)0x7fff001fed9c = t202;
    *(uint8_t*)0x7fff001fed9b = t203;
    *(uint8_t*)0x7fff001fed9a = t204;
    *(uint8_t*)0x7fff001fed99 = t205;
    *(uint64_t*)0x7fff001fed98 = v3021;

    // 0x18226b374: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3034;

    // 0x18226b39f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x18;

    // 0x18226b3b4: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226b3d9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf65c5b6e21e60d64;

    // 0x18226b3e3: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3049;

    // 0x18226b3fc: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226b463: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3b;
    *(uint64_t*)0x18 = v3350;

    // 0x18226b487: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x7;
    *(uint8_t*)0x7fff001fed36 = 0x7a;
    *(uint8_t*)0x7fff001fed35 = 0xe2;
    *(uint8_t*)0x7fff001fed34 = 0x54;
    *(uint8_t*)0x7fff001fed33 = 0xe;
    *(uint8_t*)0x7fff001fed32 = 0x88;
    *(uint8_t*)0x7fff001fed31 = 0xce;
    *(uint64_t*)0x7fff001fed30 = v3375;

    // 0x18226b49e: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t206;
    *(uint8_t*)0x7fff001fedd6 = t207;
    *(uint8_t*)0x7fff001fedd5 = t208;
    *(uint8_t*)0x7fff001fedd4 = t209;
    *(uint8_t*)0x7fff001fedd3 = t210;
    *(uint8_t*)0x7fff001fedd2 = t211;
    *(uint8_t*)0x7fff001fedd1 = t212;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x18226b4bd: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x69;
    *(uint8_t*)0x7fff001fed2e = 0x46;
    *(uint8_t*)0x7fff001fed2d = 0xa4;
    *(uint8_t*)0x7fff001fed2c = 0x40;
    *(uint8_t*)0x7fff001fed2b = 0x53;
    *(uint8_t*)0x7fff001fed2a = 0xdc;
    *(uint8_t*)0x7fff001fed29 = 0x89;
    *(uint64_t*)0x7fff001fed28 = v3455;

    // 0x18226b4c7: mov qword ptr [rax + r15], rcx
    *(uint8_t*)0x7 = 0x69;
    *(uint8_t*)0x6 = 0x46;
    *(uint8_t*)0x5 = 0xa4;
    *(uint8_t*)0x4 = 0x40;
    *(uint8_t*)0x3 = 0x53;
    *(uint8_t*)0x2 = 0xdc;
    *(uint8_t*)0x1 = 0x89;
    *(uint64_t*)0x0 = v3474;

    // 0x18226b545: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t213;
    *(uint8_t*)0x7fff001fed5e = t214;
    *(uint8_t*)0x7fff001fed5d = t215;
    *(uint8_t*)0x7fff001fed5c = t216;
    *(uint8_t*)0x7fff001fed5b = t217;
    *(uint8_t*)0x7fff001fed5a = t218;
    *(uint8_t*)0x7fff001fed59 = t219;
    *(uint64_t*)0x7fff001fed58 = v3608;

    // 0x18226b55c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t220;
    *(uint8_t*)0x7fff001fed4e = t221;
    *(uint8_t*)0x7fff001fed4d = t222;
    *(uint8_t*)0x7fff001fed4c = t223;
    *(uint8_t*)0x7fff001fed4b = t224;
    *(uint8_t*)0x7fff001fed4a = t225;
    *(uint8_t*)0x7fff001fed49 = t226;
    *(uint64_t*)0x7fff001fed48 = v3648;

    // 0x18226b5c2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t227;
    *(uint8_t*)0x7fff001fed3e = t228;
    *(uint8_t*)0x7fff001fed3d = t229;
    *(uint8_t*)0x7fff001fed3c = t230;
    *(uint8_t*)0x7fff001fed3b = t231;
    *(uint8_t*)0x7fff001fed3a = t232;
    *(uint8_t*)0x7fff001fed39 = t233;
    *(uint64_t*)0x7fff001fed38 = v3750;

    // 0x18226b5cc: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t234;
    *(uint8_t*)0x7fff001fee16 = t235;
    *(uint8_t*)0x7fff001fee15 = t236;
    *(uint8_t*)0x7fff001fee14 = t237;
    *(uint8_t*)0x7fff001fee13 = t238;
    *(uint8_t*)0x7fff001fee12 = t239;
    *(uint8_t*)0x7fff001fee11 = t240;
    *(uint64_t*)0x7fff001fee10 = v3769;

    // 0x18226b5e0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x77341d4059db070c;

    // 0x18226b5ea: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3809;

    // 0x18226b614: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xbd;
    *(uint64_t*)0x7fff001fed50 = v3047;

    // 0x18226b63f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xa7;
    *(uint8_t*)0x7fff001fed46 = 0x15;
    *(uint8_t*)0x7fff001fed45 = 0x1d;
    *(uint8_t*)0x7fff001fed44 = 0x2c;
    *(uint8_t*)0x7fff001fed43 = 0x25;
    *(uint8_t*)0x7fff001fed42 = 0xd2;
    *(uint8_t*)0x7fff001fed41 = 0x9a;
    *(uint64_t*)0x7fff001fed40 = v3911;

    // 0x18226b65d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3193;

    // 0x18226b68f: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x18226b6c7: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3447;

    // 0x18226b6d2: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4094;

    // 0x18226b6fa: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t241;
    *(uint8_t*)0x7fff001fedf6 = t242;
    *(uint8_t*)0x7fff001fedf5 = t243;
    *(uint8_t*)0x7fff001fedf4 = t244;
    *(uint8_t*)0x7fff001fedf3 = t245;
    *(uint8_t*)0x7fff001fedf2 = t246;
    *(uint8_t*)0x7fff001fedf1 = t247;
    *(uint64_t*)0x7fff001fedf0 = v4159;

    // 0x18226b7b1: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4372;

    // 0x18226b7b8: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xaf;
    *(uint8_t*)0x7fff001feda6 = 0xb0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x5a;
    *(uint8_t*)0x7fff001feda3 = 0x51;
    *(uint8_t*)0x7fff001feda2 = 0x1;
    *(uint8_t*)0x7fff001feda1 = 0xda;
    *(uint64_t*)0x7fff001feda0 = v4387;

    // 0x18226b7e1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4438;

    // 0x18226b818: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x1821d3bf7 = t248;
    *(uint8_t*)0x1821d3bf6 = t249;
    *(uint8_t*)0x1821d3bf5 = t250;
    *(uint8_t*)0x1821d3bf4 = t251;
    *(uint8_t*)0x1821d3bf3 = t252;
    *(uint8_t*)0x1821d3bf2 = t253;
    *(uint8_t*)0x1821d3bf1 = t254;
    *(uint64_t*)0x1821d3bf0 = v4493;

    // 0x18226b838: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4540;

    // 0x18226b873: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x1821d3bff = 0x0;
    *(uint8_t*)0x1821d3bfe = 0x0;
    *(uint8_t*)0x1821d3bfd = 0x0;
    *(uint8_t*)0x1821d3bfc = 0x0;
    *(uint8_t*)0x1821d3bfb = 0x30;
    *(uint8_t*)0x1821d3bfa = 0xd9;
    *(uint8_t*)0x1821d3bf9 = 0x81;
    *(uint64_t*)0x1821d3bf8 = v4014;

    // 0x18226b88d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbff133cc501eb4b7;

    // 0x18226b893: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4657;

    // 0x18226b8a7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4674;

    // 0x18226b972: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4906;

    // 0x18226b9c2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7dbf5574879f2667;

    // 0x18226b9f6: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5060;

    // 0x18226ba07: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5089;

    // 0x18226badc: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x29;
    *(uint8_t*)0x7fff001fed8e = 0x17;
    *(uint8_t*)0x7fff001fed8d = 0x24;
    *(uint8_t*)0x7fff001fed8c = 0x2b;
    *(uint8_t*)0x7fff001fed8b = 0x30;
    *(uint8_t*)0x7fff001fed8a = 0xef;
    *(uint8_t*)0x7fff001fed89 = 0x7d;
    *(uint64_t*)0x7fff001fed88 = v4187;

    // 0x18226baf4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5368;

    // 0x18226bb43: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7ee26163e5e1875d;

    // 0x18226bb78: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5522;

    // 0x18226bc65: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5806;

    // 0x18226bcb3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x66c3beaf19f2d2ee;

    // 0x18226bcc2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5920;

    // 0x18226bce6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5943;

    // 0x18226bd61: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x30;
    *(uint8_t*)0x7fff001fedee = 0x4e;
    *(uint8_t*)0x7fff001feded = 0xee;
    *(uint8_t*)0x7fff001fedec = 0x90;
    *(uint8_t*)0x7fff001fedeb = 0x2a;
    *(uint8_t*)0x7fff001fedea = 0xa1;
    *(uint8_t*)0x7fff001fede9 = 0x63;
    *(uint64_t*)0x7fff001fede8 = v6101;

    // 0x18226bd8d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x63;
    *(uint8_t*)0x7fff001fedf6 = 0x33;
    *(uint8_t*)0x7fff001fedf5 = 0xea;
    *(uint8_t*)0x7fff001fedf4 = 0x73;
    *(uint8_t*)0x7fff001fedf3 = 0x9f;
    *(uint8_t*)0x7fff001fedf2 = 0x4b;
    *(uint8_t*)0x7fff001fedf1 = 0x97;
    *(uint64_t*)0x7fff001fedf0 = v6126;

    // 0x18226bdae: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0xf8;
    *(uint8_t*)0x7fff001fedd6 = 0x64;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0x90;
    *(uint8_t*)0x7fff001fedd3 = 0xa;
    *(uint8_t*)0x7fff001fedd2 = 0x16;
    *(uint8_t*)0x7fff001fedd1 = 0xa9;
    *(uint64_t*)0x7fff001fedd0 = v6180;

    // 0x18226bdd9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6232;

    // 0x18226bdf2: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = 0x30;
    *(uint8_t*)0x7fff001fee46 = 0x4e;
    *(uint8_t*)0x7fff001fee45 = 0xee;
    *(uint8_t*)0x7fff001fee44 = 0x90;
    *(uint8_t*)0x7fff001fee43 = 0x2a;
    *(uint8_t*)0x7fff001fee42 = 0xa1;
    *(uint8_t*)0x7fff001fee41 = 0x63;
    *(uint64_t*)0x7fff001fee40 = v6109;

    // 0x18226bdf5: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t255;
    *(uint8_t*)0x7fff001fee4e = t256;
    *(uint8_t*)0x7fff001fee4d = t257;
    *(uint8_t*)0x7fff001fee4c = t258;
    *(uint8_t*)0x7fff001fee4b = t259;
    *(uint8_t*)0x7fff001fee4a = t260;
    *(uint8_t*)0x7fff001fee49 = t261;
    *(uint64_t*)0x7fff001fee48 = v6270;

    // 0x18226be2e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6342;

    // 0x18226be59: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6375;

    // 0x18226be71: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6408;

    // 0x18226bea6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t262;
    *(uint8_t*)0x7fff001fee2e = t263;
    *(uint8_t*)0x7fff001fee2d = t264;
    *(uint8_t*)0x7fff001fee2c = t265;
    *(uint8_t*)0x7fff001fee2b = t266;
    *(uint8_t*)0x7fff001fee2a = t267;
    *(uint8_t*)0x7fff001fee29 = t268;
    *(uint64_t*)0x7fff001fee28 = v6473;

    // 0x18226bef0: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6230;

    // 0x18226beff: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t269;
    *(uint8_t*)0x7fff001fee76 = t270;
    *(uint8_t*)0x7fff001fee75 = t271;
    *(uint8_t*)0x7fff001fee74 = t272;
    *(uint8_t*)0x7fff001fee73 = t273;
    *(uint8_t*)0x7fff001fee72 = t274;
    *(uint8_t*)0x7fff001fee71 = t275;
    *(uint64_t*)0x7fff001fee70 = v6615;

    // 0x18226bf3f: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t276;
    *(uint8_t*)0x7fff001fee96 = t277;
    *(uint8_t*)0x7fff001fee95 = t278;
    *(uint8_t*)0x7fff001fee94 = t279;
    *(uint8_t*)0x7fff001fee93 = t280;
    *(uint8_t*)0x7fff001fee92 = t281;
    *(uint8_t*)0x7fff001fee91 = t282;
    *(uint64_t*)0x7fff001fee90 = v6690;

    // 0x18226bf88: mov qword ptr [r13 + 0x68], r11
    *(uint8_t*)0x7fff001feeaf = t283;
    *(uint8_t*)0x7fff001feeae = t284;
    *(uint8_t*)0x7fff001feead = t285;
    *(uint8_t*)0x7fff001feeac = t286;
    *(uint8_t*)0x7fff001feeab = t287;
    *(uint8_t*)0x7fff001feeaa = t288;
    *(uint8_t*)0x7fff001feea9 = t289;
    *(uint64_t*)0x7fff001feea8 = v6827;

    // 0x18226c03e: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t290;
    *(uint8_t*)0x7fff001fefa6 = t291;
    *(uint8_t*)0x7fff001fefa5 = t292;
    *(uint8_t*)0x7fff001fefa4 = t293;
    *(uint8_t*)0x7fff001fefa3 = t294;
    *(uint8_t*)0x7fff001fefa2 = t295;
    *(uint8_t*)0x7fff001fefa1 = t296;
    *(uint64_t*)0x7fff001fefa0 = v7078;

    // 0x18226c09e: mov qword ptr [r11 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = t297;
    *(uint8_t*)0x7fff001fefae = t298;
    *(uint8_t*)0x7fff001fefad = t299;
    *(uint8_t*)0x7fff001fefac = t300;
    *(uint8_t*)0x7fff001fefab = t301;
    *(uint8_t*)0x7fff001fefaa = t302;
    *(uint8_t*)0x7fff001fefa9 = t303;
    *(uint64_t*)0x7fff001fefa8 = v7223;

    // 0x18226c111: mov qword ptr [r11 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x69;
    *(uint8_t*)0x7fff001fefce = 0x46;
    *(uint8_t*)0x7fff001fefcd = 0xa4;
    *(uint8_t*)0x7fff001fefcc = 0x40;
    *(uint8_t*)0x7fff001fefcb = 0x53;
    *(uint8_t*)0x7fff001fefca = 0xdc;
    *(uint8_t*)0x7fff001fefc9 = 0x89;
    *(uint64_t*)0x7fff001fefc8 = v7350;

    // 0x18226c137: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x1e;
    *(uint8_t*)0x7fff001fefde = 0x79;
    *(uint8_t*)0x7fff001fefdd = 0x93;
    *(uint8_t*)0x7fff001fefdc = 0x35;
    *(uint8_t*)0x7fff001fefdb = 0x2f;
    *(uint8_t*)0x7fff001fefda = 0x3c;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint64_t*)0x7fff001fefd8 = v7389;

    // 0x18221c278: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x18221c27d;

    // 0x18221c285: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x18221c28a;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t304;
    *(uint8_t*)0x7fff001feff6 = t305;
    *(uint8_t*)0x7fff001feff5 = t306;
    *(uint8_t*)0x7fff001feff4 = t307;
    *(uint8_t*)0x7fff001feff3 = t308;
    *(uint8_t*)0x7fff001feff2 = t309;
    *(uint8_t*)0x7fff001feff1 = t310;
    *(uint64_t*)0x7fff001feff0 = v7626;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t311;
    *(uint8_t*)0x7fff001fefee = t312;
    *(uint8_t*)0x7fff001fefed = t313;
    *(uint8_t*)0x7fff001fefec = t314;
    *(uint8_t*)0x7fff001fefeb = t315;
    *(uint8_t*)0x7fff001fefea = t316;
    *(uint8_t*)0x7fff001fefe9 = t317;
    *(uint64_t*)0x7fff001fefe8 = v7616;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t318;
    *(uint8_t*)0x7fff001fefe6 = t319;
    *(uint8_t*)0x7fff001fefe5 = t320;
    *(uint8_t*)0x7fff001fefe4 = t321;
    *(uint8_t*)0x7fff001fefe3 = t322;
    *(uint8_t*)0x7fff001fefe2 = t323;
    *(uint8_t*)0x7fff001fefe1 = t324;
    *(uint64_t*)0x7fff001fefe0 = v7582;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7638;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t325;
```
