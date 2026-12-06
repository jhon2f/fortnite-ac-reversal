# Devirtualized pseudocode — chain adll_1822217e3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1822217e3` |
| seed | `0xc6d55cae66657424` |
| insns_emulated | `974` |
| expected_insns | `883` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 847 |
| raw mem_writes | 1328 |
| stmts after lifting | 2175 |
| constant-only writes before fold | 1424 |
| constant-only writes after fold  | 1424 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 669 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x170d156eed53cc5f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2841 - v2835)
    t2 = (v3098 - v2805)
    t3 = (v2839 - v2833)
    t4 = (v3516 - v3543)
    t5 = (v3558 + v3550)
    t6 = (v3543 + v2833)
    t7 = (v4855 ^ v4851)
    t8 = (v4857 * v4851)
    t9 = (v4868 >> 0x3c)
   t10 = (v4877 >> 0x20)
   t11 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
   t12 = (v4895 ^ v4893)
   t13 = (v4897 * v4893)
   t14 = (v4908 >> 0x3c)
   t15 = (v4917 >> 0x20)
   t16 = (v4919 >> (zext<64>(extract<7:0>(v4910)) & 0x3f))
   t17 = (v4886 ^ v4864)
   t18 = (v4933 * v4851)
   t19 = (v4926 ^ v4904)
   t20 = (v4944 * v4893)
   t21 = (v4940 ^ v4951)
   t22 = (v4962 ^ v4955)
   t23 = (v4973 ^ v4971)
   t24 = (v4975 * v4971)
   t25 = (v4986 >> 0x3c)
   t26 = (v4995 >> 0x20)
   t27 = (v4997 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
   t28 = (v5004 ^ v4982)
   t29 = (v5011 * v4971)
   t30 = (v5018 ^ v4951)
   t31 = (v5029 ^ v5022)
   t32 = (v5031 | v4964)
   t33 = concat(extract<63:8>(v4964), ((v5095 == 1) ? 0x1 : 0x0))
   t34 = concat(extract<63:8>(v4964), 0x0)
   t35 = (v5108 ^ v5106)
   t36 = (v5110 * v5106)
   t37 = (v5121 >> 0x3c)
   t38 = (v5130 >> 0x20)
   t39 = (v5132 >> (zext<64>(extract<7:0>(v5123)) & 0x3f))
   t40 = (v5139 ^ v5117)
   t41 = (v5146 * v5106)
   t42 = (v5153 ^ v4951)
   t43 = concat(0x0, ((v5172 == 1) ? 0x1 : 0x0))
   t44 = (v4853 ^ v5234)
   t45 = (v5236 * v5234)
   t46 = (v5247 >> 0x3c)
   t47 = (v5256 >> 0x20)
   t48 = (v5258 >> (zext<64>(extract<7:0>(v5249)) & 0x3f))
   t49 = (v5265 ^ v5243)
   t50 = (v5272 * v5234)
   t51 = (v5279 ^ v4951)
   t52 = (v5322 + v5314)
   t53 = (v5401 - v2925)
   t54 = (v5403 - v5383)
   t55 = (v5419 + v5411)
   t56 = (v5758 + v5741)
   t57 = (v5792 - v5773)
   t58 = (v5802 + v5794)
   t59 = (v5823 - v5825)
   t60 = (v6007 - v5854)
   t61 = (v6011 - v5656)
   t62 = (v6027 + v6019)
   t63 = (v5656 + v6037)
   t64 = (v6054 - v6041)
   t65 = (v6064 + v6056)
   t66 = (v6037 + v6095)
   t67 = (v6250 - v6252)
   t68 = (v6262 + v6254)
   t69 = (v6475 - v5178)
   t70 = (v6659 - v5773)
   t71 = (v6694 + v6686)
   t72 = (v5741 + v6278)
   t73 = (v6714 + v6706)
   t74 = (v6869 - v6041)
   t75 = (v6897 + v6889)
   t76 = (v7112 - v7114)
   t77 = extract<63:56>(v2056)
   t78 = extract<55:48>(v2056)
   t79 = extract<47:40>(v2056)
   t80 = extract<39:32>(v2056)
   t81 = extract<31:24>(v2056)
   t82 = extract<23:16>(v2056)
   t83 = extract<15:8>(v2056)
   t84 = extract<63:56>(v2055)
   t85 = extract<55:48>(v2055)
   t86 = extract<47:40>(v2055)
   t87 = extract<39:32>(v2055)
   t88 = extract<31:24>(v2055)
   t89 = extract<23:16>(v2055)
   t90 = extract<15:8>(v2055)
   t91 = extract<63:56>(v2049)
   t92 = extract<55:48>(v2049)
   t93 = extract<47:40>(v2049)
   t94 = extract<39:32>(v2049)
   t95 = extract<31:24>(v2049)
   t96 = extract<23:16>(v2049)
   t97 = extract<15:8>(v2049)
   t98 = extract<63:56>(v2053)
   t99 = extract<55:48>(v2053)
  t100 = extract<47:40>(v2053)
  t101 = extract<39:32>(v2053)
  t102 = extract<31:24>(v2053)
  t103 = extract<23:16>(v2053)
  t104 = extract<15:8>(v2053)
  t105 = extract<63:56>(v2054)
  t106 = extract<55:48>(v2054)
  t107 = extract<47:40>(v2054)
  t108 = extract<39:32>(v2054)
  t109 = extract<31:24>(v2054)
  t110 = extract<23:16>(v2054)
  t111 = extract<15:8>(v2054)
  t112 = extract<63:56>(v2050)
  t113 = extract<55:48>(v2050)
  t114 = extract<47:40>(v2050)
  t115 = extract<39:32>(v2050)
  t116 = extract<31:24>(v2050)
  t117 = extract<23:16>(v2050)
  t118 = extract<15:8>(v2050)
  t119 = extract<63:56>(v2059)
  t120 = extract<55:48>(v2059)
  t121 = extract<47:40>(v2059)
  t122 = extract<39:32>(v2059)
  t123 = extract<31:24>(v2059)
  t124 = extract<23:16>(v2059)
  t125 = extract<15:8>(v2059)
  t126 = extract<63:56>(v2058)
  t127 = extract<55:48>(v2058)
  t128 = extract<47:40>(v2058)
  t129 = extract<39:32>(v2058)
  t130 = extract<31:24>(v2058)
  t131 = extract<23:16>(v2058)
  t132 = extract<15:8>(v2058)
  t133 = extract<63:56>(v2057)
  t134 = extract<55:48>(v2057)
  t135 = extract<47:40>(v2057)
  t136 = extract<39:32>(v2057)
  t137 = extract<31:24>(v2057)
  t138 = extract<23:16>(v2057)
  t139 = extract<15:8>(v2057)
  t140 = extract<63:56>(v2048)
  t141 = extract<55:48>(v2048)
  t142 = extract<47:40>(v2048)
  t143 = extract<39:32>(v2048)
  t144 = extract<31:24>(v2048)
  t145 = extract<23:16>(v2048)
  t146 = extract<15:8>(v2048)
  t147 = extract<63:56>(v2051)
  t148 = extract<55:48>(v2051)
  t149 = extract<47:40>(v2051)
  t150 = extract<39:32>(v2051)
  t151 = extract<31:24>(v2051)
  t152 = extract<23:16>(v2051)
  t153 = extract<15:8>(v2051)
  t154 = extract<63:56>(v2820)
  t155 = extract<55:48>(v2820)
  t156 = extract<47:40>(v2820)
  t157 = extract<39:32>(v2820)
  t158 = extract<31:24>(v2820)
  t159 = extract<23:16>(v2820)
  t160 = extract<15:8>(v2820)
  t161 = extract<63:56>(v2835)
  t162 = extract<55:48>(v2835)
  t163 = extract<47:40>(v2835)
  t164 = extract<39:32>(v2835)
  t165 = extract<31:24>(v2835)
  t166 = extract<23:16>(v2835)
  t167 = extract<15:8>(v2835)
  t168 = extract<63:56>(v2893)
  t169 = extract<55:48>(v2893)
  t170 = extract<47:40>(v2893)
  t171 = extract<39:32>(v2893)
  t172 = extract<31:24>(v2893)
  t173 = extract<23:16>(v2893)
  t174 = extract<15:8>(v2893)
  t175 = extract<63:56>(v2912)
  t176 = extract<55:48>(v2912)
  t177 = extract<47:40>(v2912)
  t178 = extract<39:32>(v2912)
  t179 = extract<31:24>(v2912)
  t180 = extract<23:16>(v2912)
  t181 = extract<15:8>(v2912)
  t182 = extract<63:56>(v2938)
  t183 = extract<55:48>(v2938)
  t184 = extract<47:40>(v2938)
  t185 = extract<39:32>(v2938)
  t186 = extract<31:24>(v2938)
  t187 = extract<23:16>(v2938)
  t188 = extract<15:8>(v2938)
  t189 = extract<63:56>(v2951)
  t190 = extract<55:48>(v2951)
  t191 = extract<47:40>(v2951)
  t192 = extract<39:32>(v2951)
  t193 = extract<31:24>(v2951)
  t194 = extract<23:16>(v2951)
  t195 = extract<15:8>(v2951)
  t196 = extract<63:56>(v2805)
  t197 = extract<55:48>(v2805)
  t198 = extract<47:40>(v2805)
  t199 = extract<39:32>(v2805)
  t200 = extract<31:24>(v2805)
  t201 = extract<23:16>(v2805)
  t202 = extract<15:8>(v2805)
  t203 = extract<63:56>(v2833)
  t204 = extract<55:48>(v2833)
  t205 = extract<47:40>(v2833)
  t206 = extract<39:32>(v2833)
  t207 = extract<31:24>(v2833)
  t208 = extract<23:16>(v2833)
  t209 = extract<15:8>(v2833)
  t210 = extract<63:56>(v3580)
  t211 = extract<55:48>(v3580)
  t212 = extract<47:40>(v3580)
  t213 = extract<39:32>(v3580)
  t214 = extract<31:24>(v3580)
  t215 = extract<23:16>(v3580)
  t216 = extract<15:8>(v3580)
  t217 = (v5157 - v5164)
  t218 = extract<63:56>(v5741)
  t219 = extract<55:48>(v5741)
  t220 = extract<47:40>(v5741)
  t221 = extract<39:32>(v5741)
  t222 = extract<31:24>(v5741)
  t223 = extract<23:16>(v5741)
  t224 = extract<15:8>(v5741)
  t225 = extract<63:56>(v5773)
  t226 = extract<55:48>(v5773)
  t227 = extract<47:40>(v5773)
  t228 = extract<39:32>(v5773)
  t229 = extract<31:24>(v5773)
  t230 = extract<23:16>(v5773)
  t231 = extract<15:8>(v5773)
  t232 = extract<63:56>(v5804)
  t233 = extract<55:48>(v5804)
  t234 = extract<47:40>(v5804)
  t235 = extract<39:32>(v5804)
  t236 = extract<31:24>(v5804)
  t237 = extract<23:16>(v5804)
  t238 = extract<15:8>(v5804)
  t239 = extract<63:56>(v6041)
  t240 = extract<55:48>(v6041)
  t241 = extract<47:40>(v6041)
  t242 = extract<39:32>(v6041)
  t243 = extract<31:24>(v6041)
  t244 = extract<23:16>(v6041)
  t245 = extract<15:8>(v6041)
  t246 = extract<63:56>(v6066)
  t247 = extract<55:48>(v6066)
  t248 = extract<47:40>(v6066)
  t249 = extract<39:32>(v6066)
  t250 = extract<31:24>(v6066)
  t251 = extract<23:16>(v6066)
  t252 = extract<15:8>(v6066)
  t253 = extract<63:56>((v5741 + v6278))
  t254 = extract<55:48>((v5741 + v6278))
  t255 = extract<47:40>((v5741 + v6278))
  t256 = extract<39:32>((v5741 + v6278))
  t257 = extract<31:24>((v5741 + v6278))
  t258 = extract<23:16>((v5741 + v6278))
  t259 = extract<15:8>((v5741 + v6278))
  t260 = extract<63:56>(v6477)
  t261 = extract<55:48>(v6477)
  t262 = extract<47:40>(v6477)
  t263 = extract<39:32>(v6477)
  t264 = extract<31:24>(v6477)
  t265 = extract<23:16>(v6477)
  t266 = extract<15:8>(v6477)
  t267 = extract<63:56>(v6728)
  t268 = extract<55:48>(v6728)
  t269 = extract<47:40>(v6728)
  t270 = extract<39:32>(v6728)
  t271 = extract<31:24>(v6728)
  t272 = extract<23:16>(v6728)
  t273 = extract<15:8>(v6728)
  t274 = extract<63:56>(v6919)
  t275 = extract<55:48>(v6919)
  t276 = extract<47:40>(v6919)
  t277 = extract<39:32>(v6919)
  t278 = extract<31:24>(v6919)
  t279 = extract<23:16>(v6919)
  t280 = extract<15:8>(v6919)
  t281 = extract<63:56>(v7451)
  t282 = extract<55:48>(v7451)
  t283 = extract<47:40>(v7451)
  t284 = extract<39:32>(v7451)
  t285 = extract<31:24>(v7451)
  t286 = extract<23:16>(v7451)
  t287 = extract<15:8>(v7451)
  t288 = extract<63:56>(v7441)
  t289 = extract<55:48>(v7441)
  t290 = extract<47:40>(v7441)
  t291 = extract<39:32>(v7441)
  t292 = extract<31:24>(v7441)
  t293 = extract<23:16>(v7441)
  t294 = extract<15:8>(v7441)
  t295 = extract<63:56>(v7407)
  t296 = extract<55:48>(v7407)
  t297 = extract<47:40>(v7407)
  t298 = extract<39:32>(v7407)
  t299 = extract<31:24>(v7407)
  t300 = extract<23:16>(v7407)
  t301 = extract<15:8>(v7407)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18005139e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18223c523: mov rbp, rsp
    rbp = v2770;

    // 0x18223c52d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18223c538: mov r9, qword ptr [r12 + 8]
    r9 = v2056;

    // 0x18223c549: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18223c555: mov r13, qword ptr [r12 + 0x38]
    r13 = v2053;

    // 0x18223c55a: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x18223c55f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18223c56e: mov rax, rcx
    rax = v2839;

    // 0x18223c571: sub rax, rsi
    rax = t1;

    // 0x18223c598: mov rdx, qword ptr [r12 + 0x68]
    rdx = v2050;

    // 0x18223c5ab: mov rdx, qword ptr [r12 + 0x130]
    rdx = v2057;

    // 0x18223c5ba: mov rdx, qword ptr [r12 + 0x148]
    rdx = v2484;

    // 0x18223c5c6: mov rdx, qword ptr [r12 + 0x160]
    rdx = v2048;

    // 0x18223c5d2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v2051;

    // 0x18223c5e1: mov r14, qword ptr [r12 + 0x188]
    r14 = v2598;

    // 0x18223c5e9: mov r8, qword ptr [r12 + 0x190]
    r8 = v2652;

    // 0x18223c5ff: mov rsi, rax
    rsi = v2968;

    // 0x18223c61a: or rax, rdi
    rax = v2983;

    // 0x18223c63a: mov rdx, rcx
    rdx = v2839;

    // 0x18223c662: mov rax, rcx
    rax = v2839;

    // 0x18223c669: sub rax, r9
    rax = t2;

    // 0x18223c684: mov r9, r8
    r9 = v2966;

    // 0x18223c68e: mov rdx, rcx
    rdx = v2839;

    // 0x18223c6a5: add rsi, rax
    rsi = v3143;

    // 0x18223c723: add r11, rax
    r11 = v3252;

    // 0x18223c753: mov rsi, r10
    rsi = v2837;

    // 0x18223c770: sub rdi, rdx
    rdi = v3400;

    // 0x18223c783: add r11, rdx
    r11 = v3426;

    // 0x18223c78a: add r11, r8
    r11 = v3434;

    // 0x18223c79a: mov rdi, r14
    rdi = v2964;

    // 0x18223c7be: add r15, r8
    r15 = v3485;

    // 0x18223c7c5: sub rcx, r13
    rcx = t3;

    // 0x18223c7c8: mov rax, rbx
    rax = v2906;

    // 0x18223c7e0: sub rcx, rax
    rcx = t4;

    // 0x18223c7ed: add rdi, rcx
    rdi = t5;

    // 0x18223c7f4: add rax, r13
    rax = t6;

    // 0x18223c7f7: add rax, rdi
    rax = v3572;

    // 0x18223c808: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2807;

    // 0x18223c80f: mov r9, rdx
    r9 = v3601;

    // 0x18223c819: mov rcx, r9
    rcx = v3612;

    // 0x18223c820: mov rdi, r9
    rdi = v3612;

    // 0x18223c827: shr rdi, cl
    rdi = v3627;

    // 0x18223c83e: mov r12, rdx
    r12 = v3601;

    // 0x18223c848: mov rcx, r12
    rcx = v3670;

    // 0x18223c84f: mov r9, r12
    r9 = v3670;

    // 0x18223c871: mov r12, rdx
    r12 = v3601;

    // 0x18223c87b: mov rcx, r12
    rcx = v3732;

    // 0x18223c882: mov r13, r12
    r13 = v3732;

    // 0x18223c8ba: mov r12, rdx
    r12 = v3601;

    // 0x18223c8c4: mov rcx, r12
    rcx = v3809;

    // 0x18223c8cb: mov r13, r12
    r13 = v3809;

    // 0x18223c900: mov r12, rdx
    r12 = v3601;

    // 0x18223c90a: mov rcx, r12
    rcx = v3892;

    // 0x18223c911: mov r13, r12
    r13 = v3892;

    // 0x18223c94b: mov r10, r14
    r10 = v2964;

    // 0x18223c94e: xor r10, r9
    r10 = v3971;

    // 0x18223c955: mov rcx, r10
    rcx = v3982;

    // 0x18223c95c: mov rdi, r10
    rdi = v3982;

    // 0x18223c973: mov r13, r14
    r13 = v2964;

    // 0x18223c976: xor r13, r12
    r13 = v4018;

    // 0x18223c97d: mov rcx, r13
    rcx = v4029;

    // 0x18223c984: mov r10, r13
    r10 = v4029;

    // 0x18223c9a6: mov r12, r14
    r12 = v2964;

    // 0x18223c9a9: xor r12, r9
    r12 = v4080;

    // 0x18223c9b0: mov rcx, r12
    rcx = v4091;

    // 0x18223c9b7: mov r13, r12
    r13 = v4091;

    // 0x18223c9fe: sub r9, r8
    r9 = v4180;

    // 0x18223ca16: mov rax, r14
    rax = v2964;

    // 0x18223ca20: xor rax, r12
    rax = v4203;

    // 0x18223ca27: mov rcx, rax
    rcx = v4225;

    // 0x18223ca2e: mov r13, rax
    r13 = v4225;

    // 0x18223ca6d: mov rbx, rcx
    rbx = v4308;

    // 0x18223ca7e: xor r14, rax
    r14 = v4328;

    // 0x18223ca85: mov rcx, r14
    rcx = v4337;

    // 0x18223ca8c: mov r11, r14
    r11 = v4337;

    // 0x18223caa0: add r9, r8
    r9 = v4156;

    // 0x18223caa3: sub r11, r9
    r11 = v4377;

    // 0x18223cab7: add r13, r9
    r13 = v4384;

    // 0x18223cac4: mov r10, rdx
    r10 = v3601;

    // 0x18223cace: mov rcx, r10
    rcx = v4433;

    // 0x18223cad5: mov r9, r10
    r9 = v4433;

    // 0x18223cae9: mov r11, rdx
    r11 = v3601;

    // 0x18223caf3: mov rcx, r11
    rcx = v4473;

    // 0x18223cafa: mov rdi, r11
    rdi = v4473;

    // 0x18223cb2c: mov r9, rdx
    r9 = v3601;

    // 0x18223cb36: mov rcx, r9
    rcx = v4551;

    // 0x18223cb3d: mov r10, r9
    r10 = v4551;

    // 0x18223cb68: mov r10, rdx
    r10 = v3601;

    // 0x18223cb6b: mov r15, rdx
    r15 = v3601;

    // 0x18223cb75: mov rcx, r10
    rcx = v4620;

    // 0x18223cb7c: mov r11, r10
    r11 = v4620;

    // 0x18223cba0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3307;

    // 0x18223cba6: mov r14, rsi
    r14 = v3368;

    // 0x18223cbb6: sub rbx, r13
    rbx = v4696;

    // 0x18223cbd1: mov rdx, rax
    rdx = v4734;

    // 0x18223cbe2: mov rsi, r15
    rsi = v4611;

    // 0x18223cbec: mov rcx, rsi
    rcx = v4765;

    // 0x18223cbf3: mov r9, rsi
    r9 = v4765;

    // 0x18223cc0e: mov rax, r9
    rax = v4805;

    // 0x18223cc11: sub rax, r13
    rax = v4823;

    // 0x18223cc14: sub rax, rbx
    rax = v4825;

    // 0x18223cc2e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2912;

    // 0x18223cc35: mov r11, rsi
    r11 = v4853;

    // 0x18223cc38: xor r11, r10
    r11 = t7;

    // 0x18223cc3b: imul r11, r10
    r11 = t8;

    // 0x18223cc3f: mov rcx, r11
    rcx = v4864;

    // 0x18223cc42: shr rcx, 0x3c
    rcx = t9;

    // 0x18223cc46: mov r9, r11
    r9 = v4864;

    // 0x18223cc49: shr r9, 0x20
    r9 = t10;

    // 0x18223cc4d: shr r9, cl
    r9 = t11;

    // 0x18223cc5a: mov r15, rsi
    r15 = v4853;

    // 0x18223cc5d: xor r15, rax
    r15 = t12;

    // 0x18223cc60: imul r15, rax
    r15 = t13;

    // 0x18223cc64: mov rcx, r15
    rcx = v4904;

    // 0x18223cc67: shr rcx, 0x3c
    rcx = t14;

    // 0x18223cc6b: mov rdi, r15
    rdi = v4904;

    // 0x18223cc6e: shr rdi, 0x20
    rdi = t15;

    // 0x18223cc72: shr rdi, cl
    rdi = t16;

    // 0x18223cc75: xor r9, r11
    r9 = t17;

    // 0x18223cc78: imul r9, r10
    r9 = t18;

    // 0x18223cc7c: xor rdi, r15
    rdi = t19;

    // 0x18223cc7f: imul rdi, rax
    rdi = t20;

    // 0x18223cc83: xor r9, rdi
    r9 = t21;

    // 0x18223cc90: xor r11, r9
    r11 = t22;

    // 0x18223cc9d: mov r9, rsi
    r9 = v4853;

    // 0x18223cca0: xor r9, rax
    r9 = t23;

    // 0x18223cca3: imul r9, rax
    r9 = t24;

    // 0x18223cca7: mov rcx, r9
    rcx = v4982;

    // 0x18223ccaa: shr rcx, 0x3c
    rcx = t25;

    // 0x18223ccae: mov r10, r9
    r10 = v4982;

    // 0x18223ccb1: shr r10, 0x20
    r10 = t26;

    // 0x18223ccb5: shr r10, cl
    r10 = t27;

    // 0x18223ccb8: xor r10, r9
    r10 = t28;

    // 0x18223ccbb: imul r10, rax
    r10 = t29;

    // 0x18223ccbf: xor r10, rdi
    r10 = t30;

    // 0x18223cccc: xor rax, r10
    rax = t31;

    // 0x18223ccd6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3378;

    // 0x18223cce0: add r9, r13
    r9 = v4414;

    // 0x18223cced: sub r10, r9
    r10 = v5063;

    // 0x18223ccfe: or rax, r11
    rax = t32;

    // 0x18223cd01: sete r11b
    r11 = t33;

    // 0x18223cd05: and r11b, dl
    r11 = t34;

    // 0x18223cd12: mov r15, rsi
    r15 = v4853;

    // 0x18223cd15: xor r15, rax
    r15 = t35;

    // 0x18223cd18: imul r15, rax
    r15 = t36;

    // 0x18223cd1c: mov rcx, r15
    rcx = v5117;

    // 0x18223cd1f: shr rcx, 0x3c
    rcx = t37;

    // 0x18223cd23: mov r12, r15
    r12 = v5117;

    // 0x18223cd26: shr r12, 0x20
    r12 = t38;

    // 0x18223cd2a: shr r12, cl
    r12 = t39;

    // 0x18223cd2d: xor r12, r15
    r12 = t40;

    // 0x18223cd30: imul r12, rax
    r12 = t41;

    // 0x18223cd34: xor r12, rdi
    r12 = t42;

    // 0x18223cd44: mov rax, qword ptr [rbp - 0x30]
    rax = v3526;

    // 0x18223cd48: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2833;

    // 0x18223cd4c: mov rax, qword ptr [rax + rcx]
    rax = v3090;

    // 0x18223cd5e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3580;

    // 0x18223cd6f: sete cl
    rcx = t43;

    // 0x18223cd78: mov r15, rcx
    r15 = v5214;

    // 0x18223cd8c: xor rsi, rax
    rsi = t44;

    // 0x18223cd8f: imul rsi, rax
    rsi = t45;

    // 0x18223cd93: mov rcx, rsi
    rcx = v5243;

    // 0x18223cd96: shr rcx, 0x3c
    rcx = t46;

    // 0x18223cd9a: mov r11, rsi
    r11 = v5243;

    // 0x18223cd9d: shr r11, 0x20
    r11 = t47;

    // 0x18223cda1: shr r11, cl
    r11 = t48;

    // 0x18223cda4: xor r11, rsi
    r11 = t49;

    // 0x18223cda7: imul r11, rax
    r11 = t50;

    // 0x18223cdab: xor r11, rdi
    r11 = t51;

    // 0x18223cdae: sub r11, r13
    r11 = v5283;

    // 0x18223cdb1: sub r11, rbx
    r11 = v5290;

    // 0x18223cdb4: sub r11, r8
    r11 = v5298;

    // 0x18223cdb7: sub r11, r10
    r11 = v5306;

    // 0x18223cdc4: add rax, r11
    rax = t52;

    // 0x18223cdc7: add r9, qword ptr [rbp - 0xc0]
    r9 = v2792;

    // 0x18223cdce: add r9, r10
    r9 = v5332;

    // 0x18223cde2: add rcx, rax
    rcx = v5350;

    // 0x18223cdfa: mov rax, qword ptr [rbp - 0x10]
    rax = v2805;

    // 0x18223cdfe: sub rax, qword ptr [rbp - 0x38]
    rax = t53;

    // 0x18223ce02: sub rax, rcx
    rax = t54;

    // 0x18223ce0f: add r12, rax
    r12 = t55;

    // 0x18223ce1c: mov r11, qword ptr [rbp - 0x60]
    r11 = v3953;

    // 0x18223ce2e: add rcx, rax
    rcx = v5437;

    // 0x18223ce40: sub rax, rcx
    rax = v5433;

    // 0x18223ce4d: add rcx, rax
    rcx = v5470;

    // 0x18223ce50: mov r9, qword ptr [rbp - 0x68]
    r9 = v4308;

    // 0x18223ce5f: sub rax, rcx
    rax = v5462;

    // 0x18223ce6c: add rdx, rax
    rdx = v5505;

    // 0x18223ce6f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4706;

    // 0x18223ce7e: sub rax, rdx
    rax = v5497;

    // 0x18223ce8b: add rdx, rax
    rdx = v5540;

    // 0x18223ce8e: mov r15, qword ptr [rbp - 0x80]
    r15 = v4734;

    // 0x18223ce9a: or r15, rcx
    r15 = v5515;

    // 0x18223ceab: mov rsi, r14
    rsi = v4687;

    // 0x18223cf41: or r10, r9
    r10 = v5723;

    // 0x18223cf44: mov r14, r9
    r14 = v5480;

    // 0x18223cf47: mov r9, r12
    r9 = v5421;

    // 0x18223cf4a: imul r9, r10
    r9 = v5739;

    // 0x18223cf52: mov r12, qword ptr [rbp - 0x38]
    r12 = v2925;

    // 0x18223cf56: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5383;

    // 0x18223cf62: add rsi, r9
    rsi = t56;

    // 0x18223cf69: mov r9, r13
    r9 = v5589;

    // 0x18223cf6c: sub r9, rsi
    r9 = t57;

    // 0x18223cf79: add rsi, r9
    rsi = t58;

    // 0x18223cf83: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2820;

    // 0x18223cf8a: mov r9, qword ptr [rbp - 0x90]
    r9 = v2807;

    // 0x18223cf91: sub rsi, r9
    rsi = t59;

    // 0x18223cf94: mov rbx, r11
    rbx = v5431;

    // 0x18223cfa2: mov r11, r12
    r11 = v5756;

    // 0x18223cfa5: mov r15, r12
    r15 = v5756;

    // 0x18223cfb5: sub r8, rbx
    r8 = v5864;

    // 0x18223cfc5: mov r12, qword ptr [rbp - 0x98]
    r12 = v4162;

    // 0x18223cfe2: sub rsi, r8
    rsi = v5827;

    // 0x18223cff3: sub rdx, rbx
    rdx = v5954;

    // 0x18223cff6: sub rdx, r9
    rdx = v5962;

    // 0x18223cff9: sub rdx, rsi
    rdx = v5970;

    // 0x18223d00d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2835;

    // 0x18223d011: mov r14, r15
    r14 = v5854;

    // 0x18223d014: sub rdx, r15
    rdx = t60;

    // 0x18223d017: sub rdx, rdi
    rdx = t61;

    // 0x18223d024: add rbx, rdx
    rbx = t62;

    // 0x18223d027: imul rbx, r10
    rbx = v6029;

    // 0x18223d02b: lea rsi, [rdi + rbx]
    rsi = t63;

    // 0x18223d036: mov rdx, rcx
    rdx = v5665;

    // 0x18223d039: sub rdx, rsi
    rdx = t64;

    // 0x18223d046: add rsi, rdx
    rsi = t65;

    // 0x18223d05d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2893;

    // 0x18223d064: mov r10, qword ptr [rbp - 0x30]
    r10 = v5195;

    // 0x18223d068: sub rdx, r10
    rdx = v6103;

    // 0x18223d06b: mov rdi, rdx
    rdi = v6107;

    // 0x18223d06e: mov r9, qword ptr [rbp - 0x60]
    r9 = v3953;

    // 0x18223d076: add rbx, r8
    rbx = t66;

    // 0x18223d079: add r10, rdi
    r10 = v6119;

    // 0x18223d080: sub r8, r10
    r8 = v6095;

    // 0x18223d087: add rdi, r8
    rdi = v6158;

    // 0x18223d08a: sub rdx, rdi
    rdx = v6107;

    // 0x18223d08d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4308;

    // 0x18223d09c: mov r11, r15
    r11 = v5854;

    // 0x18223d09f: sub r11, r10
    r11 = v6195;

    // 0x18223d0a5: sub rcx, r8
    rcx = v6205;

    // 0x18223d0a8: sub rcx, rdx
    rcx = v6213;

    // 0x18223d0bc: mov rcx, qword ptr [rbp - 8]
    rcx = v2938;

    // 0x18223d0c0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3198;

    // 0x18223d0c7: sub rcx, rdx
    rcx = t67;

    // 0x18223d0d4: add r15, rcx
    r15 = t68;

    // 0x18223d0d7: mov r10, r15
    r10 = v6264;

    // 0x18223d0de: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5760;

    // 0x18223d0e6: add rdx, r10
    rdx = v6252;

    // 0x18223d108: add r10, rdi
    r10 = v6342;

    // 0x18223d10b: sub r15, r10
    r15 = v6264;

    // 0x18223d115: sub r13, rdi
    r13 = v6377;

    // 0x18223d118: sub r13, r15
    r13 = v6385;

    // 0x18223d12c: sub rax, qword ptr [rbp - 0x48]
    rax = v5532;

    // 0x18223d13a: add rdx, rax
    rdx = v6430;

    // 0x18223d13d: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5073;

    // 0x18223d14f: sub rax, rdx
    rax = v6422;

    // 0x18223d15c: add r14, rax
    r14 = v6465;

    // 0x18223d15f: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2951;

    // 0x18223d166: sub r13, qword ptr [rbp - 0x58]
    r13 = t69;

    // 0x18223d183: mov rax, qword ptr [rbp - 0x78]
    rax = v5567;

    // 0x18223d187: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5804;

    // 0x18223d192: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5988;

    // 0x18223d19e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6066;

    // 0x18223d1aa: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6231;

    // 0x18223d1b6: mov rdi, qword ptr [rbp - 8]
    rdi = v6403;

    // 0x18223d1c2: or rax, rcx
    rax = v6440;

    // 0x18223d1c5: or r9, r12
    r9 = v5901;

    // 0x18223d1c8: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5214;

    // 0x18223d1cf: or r9, rdi
    r9 = v6596;

    // 0x18223d1d2: or r9, qword ptr [rbp - 0x68]
    r9 = v4308;

    // 0x18223d1d6: or r9, rax
    r9 = v6582;

    // 0x18223d1d9: or rax, rdi
    rax = v6596;

    // 0x18223d1e8: or rdi, rcx
    rdi = v6440;

    // 0x18223d1eb: mov rax, qword ptr [rbp - 0x100]
    rax = v5598;

    // 0x18223d1f6: sub rax, qword ptr [rbp - 0x28]
    rax = t70;

    // 0x18223d1fa: sub rax, rsi
    rax = v6678;

    // 0x18223d207: add rcx, rax
    rcx = t71;

    // 0x18223d20a: mov r12, qword ptr [rbp - 0x40]
    r12 = t72;

    // 0x18223d20e: add r12, rsi
    r12 = v6704;

    // 0x18223d21b: add rax, r12
    rax = t73;

    // 0x18223d222: add rax, rcx
    rax = v6716;

    // 0x18223d225: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x18223d22c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5362;

    // 0x18223d239: mov rax, qword ptr [rbp - 0x90]
    rax = v2807;

    // 0x18223d240: add rax, qword ptr [rbp - 0xe8]
    rax = v6762;

    // 0x18223d247: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5636;

    // 0x18223d255: sub rsi, qword ptr [rbp - 0xe0]
    rsi = v6774;

    // 0x18223d25c: sub rsi, qword ptr [rbp - 0xd8]
    rsi = v6782;

    // 0x18223d263: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5939;

    // 0x18223d26a: add rax, rcx
    rax = v6764;

    // 0x18223d26d: sub rsi, rcx
    rsi = v6790;

    // 0x18223d270: mov r14, qword ptr [rbp - 0x20]
    r14 = v6516;

    // 0x18223d274: add rax, r14
    rax = v6800;

    // 0x18223d277: mov rcx, rax
    rcx = v6818;

    // 0x18223d27a: sub rsi, r14
    rsi = v6808;

    // 0x18223d28e: add rax, rcx
    rax = v6826;

    // 0x18223d296: mov rax, qword ptr [rbp - 0x108]
    rax = v5674;

    // 0x18223d2a0: sub rax, qword ptr [rbp - 0xf0]
    rax = t74;

    // 0x18223d2a7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6533;

    // 0x18223d2ab: sub rax, rsi
    rax = v6879;

    // 0x18223d2b8: add rcx, rax
    rcx = t75;

    // 0x18223d2bb: add rbx, rsi
    rbx = v6123;

    // 0x18223d2c2: add rbx, rcx
    rbx = v6907;

    // 0x18223d2ca: mov rax, qword ptr [rbp - 0x30]
    rax = v6131;

    // 0x18223d2ce: add rax, r8
    rax = v6158;

    // 0x18223d2d1: sub r11, r8
    r11 = v6871;

    // 0x18223d2d4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6180;

    // 0x18223d2db: add rax, rcx
    rax = v6956;

    // 0x18223d2de: sub r11, rcx
    r11 = v6948;

    // 0x18223d2e1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6550;

    // 0x18223d2e5: add rax, rcx
    rax = v6974;

    // 0x18223d2e8: sub r11, rcx
    r11 = v6966;

    // 0x18223d2fc: add rcx, rax
    rcx = v6976;

    // 0x18223d308: sub rax, qword ptr [rbp - 0x70]
    rax = v7025;

    // 0x18223d30c: sub rax, r15
    rax = v7027;

    // 0x18223d30f: mov rsi, qword ptr [rbp - 8]
    rsi = v6567;

    // 0x18223d313: sub rax, rsi
    rax = v7035;

    // 0x18223d316: mov rcx, rax
    rcx = v7045;

    // 0x18223d32a: add r10, qword ptr [rbp - 0x158]
    r10 = v3218;

    // 0x18223d331: add r10, r15
    r10 = v7069;

    // 0x18223d334: add r10, rsi
    r10 = v7077;

    // 0x18223d337: add r10, rax
    r10 = v7085;

    // 0x18223d342: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2912;

    // 0x18223d349: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5178;

    // 0x18223d34d: sub rsi, rcx
    rsi = t76;

    // 0x18223d350: sub rsi, r13
    rsi = v7116;

    // 0x18223d353: mov rax, rsi
    rax = v7124;

    // 0x18223d35e: add rcx, r13
    rcx = v7114;

    // 0x18223d361: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6477;

    // 0x18223d368: sub rdi, r13
    rdi = v7146;

    // 0x18223d36b: sub rdi, rax
    rdi = v7148;

    // 0x18223d373: add rcx, rax
    rcx = v7138;

    // 0x18223d376: sub rsi, rax
    rsi = v7124;

    // 0x18223d379: add rcx, rdi
    rcx = v7168;

    // 0x18223d37c: sub rsi, rdi
    rsi = v7176;

    // 0x18223d384: add rsi, rcx
    rsi = v7184;

    // 0x18223d38f: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2964;

    // 0x18223d396: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5694;

    // 0x18223d3bb: add rax, r9
    rax = v7251;

    // 0x18223d3e6: add rdx, qword ptr [rbp - 0x150]
    rdx = v2966;

    // 0x18223d3ed: add rdx, qword ptr [rbp - 0x120]
    rdx = v7307;

    // 0x18223d3f4: add rdx, qword ptr [rbp - 0x118]
    rdx = v7315;

    // 0x18223d3fb: add rdx, qword ptr [rbp - 0x110]
    rdx = v7323;

    // 0x18223d402: add rdx, qword ptr [rbp - 0x48]
    rdx = v7331;

    // 0x18223d406: add rdx, qword ptr [rbp - 0x88]
    rdx = v7339;

    // 0x18223d40d: add rdx, qword ptr [rbp - 0x60]
    rdx = v7347;

    // 0x18223d429: pop rbp
    rbp = v2057;

    // 0x18221d7a6: mov rsp, r12
    rsp = v6736;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6728;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6850;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6919;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7006;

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
    rcx = v7093;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7204;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7259;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7461;

    // 0x18005c632: mov rsi, rdx
    rsi = v7415;

    // 0x18005c639: mov rax, rsi
    rax = v7527;

    // 0x18005c640: mov rcx, rsi
    rcx = v7527;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7582;

    // 0x18005c697: mov rax, r11
    rax = v7612;

    // 0x18005c69d: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x170d156eed53cc5f;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t77;
    *(uint8_t*)0x7fff001fee4e = t78;
    *(uint8_t*)0x7fff001fee4d = t79;
    *(uint8_t*)0x7fff001fee4c = t80;
    *(uint8_t*)0x7fff001fee4b = t81;
    *(uint8_t*)0x7fff001fee4a = t82;
    *(uint8_t*)0x7fff001fee49 = t83;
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
    *(uint8_t*)0x7fff001fee6f = t84;
    *(uint8_t*)0x7fff001fee6e = t85;
    *(uint8_t*)0x7fff001fee6d = t86;
    *(uint8_t*)0x7fff001fee6c = t87;
    *(uint8_t*)0x7fff001fee6b = t88;
    *(uint8_t*)0x7fff001fee6a = t89;
    *(uint8_t*)0x7fff001fee69 = t90;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t91;
    *(uint8_t*)0x7fff001fee76 = t92;
    *(uint8_t*)0x7fff001fee75 = t93;
    *(uint8_t*)0x7fff001fee74 = t94;
    *(uint8_t*)0x7fff001fee73 = t95;
    *(uint8_t*)0x7fff001fee72 = t96;
    *(uint8_t*)0x7fff001fee71 = t97;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t98;
    *(uint8_t*)0x7fff001fee7e = t99;
    *(uint8_t*)0x7fff001fee7d = t100;
    *(uint8_t*)0x7fff001fee7c = t101;
    *(uint8_t*)0x7fff001fee7b = t102;
    *(uint8_t*)0x7fff001fee7a = t103;
    *(uint8_t*)0x7fff001fee79 = t104;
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
    *(uint8_t*)0x7fff001fee97 = t105;
    *(uint8_t*)0x7fff001fee96 = t106;
    *(uint8_t*)0x7fff001fee95 = t107;
    *(uint8_t*)0x7fff001fee94 = t108;
    *(uint8_t*)0x7fff001fee93 = t109;
    *(uint8_t*)0x7fff001fee92 = t110;
    *(uint8_t*)0x7fff001fee91 = t111;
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
    *(uint8_t*)0x7fff001feeaf = t112;
    *(uint8_t*)0x7fff001feeae = t113;
    *(uint8_t*)0x7fff001feead = t114;
    *(uint8_t*)0x7fff001feeac = t115;
    *(uint8_t*)0x7fff001feeab = t116;
    *(uint8_t*)0x7fff001feeaa = t117;
    *(uint8_t*)0x7fff001feea9 = t118;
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
    *(uint8_t*)0x7fff001fef1f = t119;
    *(uint8_t*)0x7fff001fef1e = t120;
    *(uint8_t*)0x7fff001fef1d = t121;
    *(uint8_t*)0x7fff001fef1c = t122;
    *(uint8_t*)0x7fff001fef1b = t123;
    *(uint8_t*)0x7fff001fef1a = t124;
    *(uint8_t*)0x7fff001fef19 = t125;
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
    *(uint8_t*)0x7fff001fef5f = t126;
    *(uint8_t*)0x7fff001fef5e = t127;
    *(uint8_t*)0x7fff001fef5d = t128;
    *(uint8_t*)0x7fff001fef5c = t129;
    *(uint8_t*)0x7fff001fef5b = t130;
    *(uint8_t*)0x7fff001fef5a = t131;
    *(uint8_t*)0x7fff001fef59 = t132;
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
    *(uint8_t*)0x7fff001fef77 = t133;
    *(uint8_t*)0x7fff001fef76 = t134;
    *(uint8_t*)0x7fff001fef75 = t135;
    *(uint8_t*)0x7fff001fef74 = t136;
    *(uint8_t*)0x7fff001fef73 = t137;
    *(uint8_t*)0x7fff001fef72 = t138;
    *(uint8_t*)0x7fff001fef71 = t139;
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
    *(uint8_t*)0x7fff001fefa7 = t140;
    *(uint8_t*)0x7fff001fefa6 = t141;
    *(uint8_t*)0x7fff001fefa5 = t142;
    *(uint8_t*)0x7fff001fefa4 = t143;
    *(uint8_t*)0x7fff001fefa3 = t144;
    *(uint8_t*)0x7fff001fefa2 = t145;
    *(uint8_t*)0x7fff001fefa1 = t146;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t147;
    *(uint8_t*)0x7fff001fefae = t148;
    *(uint8_t*)0x7fff001fefad = t149;
    *(uint8_t*)0x7fff001fefac = t150;
    *(uint8_t*)0x7fff001fefab = t151;
    *(uint8_t*)0x7fff001fefaa = t152;
    *(uint8_t*)0x7fff001fefa9 = t153;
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
    *(uint8_t*)0x7fff001fee27 = t77;
    *(uint8_t*)0x7fff001fee26 = t78;
    *(uint8_t*)0x7fff001fee25 = t79;
    *(uint8_t*)0x7fff001fee24 = t80;
    *(uint8_t*)0x7fff001fee23 = t81;
    *(uint8_t*)0x7fff001fee22 = t82;
    *(uint8_t*)0x7fff001fee21 = t83;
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

    // 0x1822217fa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800513af: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800513c0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18223c522: push rbp
    *(uint8_t*)0x7fff001fee37 = t133;
    *(uint8_t*)0x7fff001fee36 = t134;
    *(uint8_t*)0x7fff001fee35 = t135;
    *(uint8_t*)0x7fff001fee34 = t136;
    *(uint8_t*)0x7fff001fee33 = t137;
    *(uint8_t*)0x7fff001fee32 = t138;
    *(uint8_t*)0x7fff001fee31 = t139;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18223c531: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x5c;
    *(uint8_t*)0x7fff001fed76 = 0xcf;
    *(uint8_t*)0x7fff001fed75 = 0x6e;
    *(uint8_t*)0x7fff001fed74 = 0x7c;
    *(uint8_t*)0x7fff001fed73 = 0xa0;
    *(uint8_t*)0x7fff001fed72 = 0x31;
    *(uint8_t*)0x7fff001fed71 = 0x2a;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x18223c542: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x18223c54e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t154;
    *(uint8_t*)0x7fff001fed96 = t155;
    *(uint8_t*)0x7fff001fed95 = t156;
    *(uint8_t*)0x7fff001fed94 = t157;
    *(uint8_t*)0x7fff001fed93 = t158;
    *(uint8_t*)0x7fff001fed92 = t159;
    *(uint8_t*)0x7fff001fed91 = t160;
    *(uint64_t*)0x7fff001fed90 = v2820;

    // 0x18223c574: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t161;
    *(uint8_t*)0x7fff001fee1e = t162;
    *(uint8_t*)0x7fff001fee1d = t163;
    *(uint8_t*)0x7fff001fee1c = t164;
    *(uint8_t*)0x7fff001fee1b = t165;
    *(uint8_t*)0x7fff001fee1a = t166;
    *(uint8_t*)0x7fff001fee19 = t167;
    *(uint64_t*)0x7fff001fee18 = v2835;

    // 0x18223c582: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x65fde5a13629f7d1;

    // 0x18223c595: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x65fde5a13629f7d2;

    // 0x18223c59d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t168;
    *(uint8_t*)0x7fff001fed8e = t169;
    *(uint8_t*)0x7fff001fed8d = t170;
    *(uint8_t*)0x7fff001fed8c = t171;
    *(uint8_t*)0x7fff001fed8b = t172;
    *(uint8_t*)0x7fff001fed8a = t173;
    *(uint8_t*)0x7fff001fed89 = t174;
    *(uint64_t*)0x7fff001fed88 = v2893;

    // 0x18223c5b3: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t175;
    *(uint8_t*)0x7fff001fed7e = t176;
    *(uint8_t*)0x7fff001fed7d = t177;
    *(uint8_t*)0x7fff001fed7c = t178;
    *(uint8_t*)0x7fff001fed7b = t179;
    *(uint8_t*)0x7fff001fed7a = t180;
    *(uint8_t*)0x7fff001fed79 = t181;
    *(uint64_t*)0x7fff001fed78 = v2912;

    // 0x18223c5c2: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2925;

    // 0x18223c5ce: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t182;
    *(uint8_t*)0x7fff001fee2e = t183;
    *(uint8_t*)0x7fff001fee2d = t184;
    *(uint8_t*)0x7fff001fee2c = t185;
    *(uint8_t*)0x7fff001fee2b = t186;
    *(uint8_t*)0x7fff001fee2a = t187;
    *(uint8_t*)0x7fff001fee29 = t188;
    *(uint64_t*)0x7fff001fee28 = v2938;

    // 0x18223c5da: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t189;
    *(uint8_t*)0x7fff001fed86 = t190;
    *(uint8_t*)0x7fff001fed85 = t191;
    *(uint8_t*)0x7fff001fed84 = t192;
    *(uint8_t*)0x7fff001fed83 = t193;
    *(uint8_t*)0x7fff001fed82 = t194;
    *(uint8_t*)0x7fff001fed81 = t195;
    *(uint64_t*)0x7fff001fed80 = v2951;

    // 0x18223c610: cmp rdi, rsi
    *(bytes<0>*)<sym> = v2983;

    // 0x18223c644: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x38;
    *(uint64_t*)0x18 = v3046;

    // 0x18223c665: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t196;
    *(uint8_t*)0x7fff001fee26 = t197;
    *(uint8_t*)0x7fff001fee25 = t198;
    *(uint8_t*)0x7fff001fee24 = t199;
    *(uint8_t*)0x7fff001fee23 = t200;
    *(uint8_t*)0x7fff001fee22 = t201;
    *(uint8_t*)0x7fff001fee21 = t202;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x18223c670: mov qword ptr [rax + r9], rdx
    *(uint8_t*)0x7 = 0xd6;
    *(uint8_t*)0x6 = 0x97;
    *(uint8_t*)0x5 = 0xfe;
    *(uint8_t*)0x4 = 0x2a;
    *(uint8_t*)0x3 = 0xcf;
    *(uint8_t*)0x2 = 0x82;
    *(uint8_t*)0x1 = 0x26;
    *(uint64_t*)0x0 = v3090;

    // 0x18223c687: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xbd;
    *(uint64_t*)0x7fff001fece0 = v2966;

    // 0x18223c6b5: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3198;

    // 0x18223c6c9: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xad;
    *(uint8_t*)0x7fff001fecda = 0xc;
    *(uint8_t*)0x7fff001fecd9 = 0x4a;
    *(uint64_t*)0x7fff001fecd8 = v3218;

    // 0x18223c6da: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x1821d3e27 = 0x0;
    *(uint8_t*)0x1821d3e26 = 0x0;
    *(uint8_t*)0x1821d3e25 = 0x0;
    *(uint8_t*)0x1821d3e24 = 0x0;
    *(uint8_t*)0x1821d3e23 = 0xad;
    *(uint8_t*)0x1821d3e22 = 0xc;
    *(uint8_t*)0x1821d3e21 = 0x4a;
    *(uint64_t*)0x1821d3e20 = v3218;

    // 0x18223c718: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x3446a05f2dc6546c;

    // 0x18223c71f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3307;

    // 0x18223c756: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x2950bf44a9aace14;

    // 0x18223c75c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3378;

    // 0x18223c7c1: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t203;
    *(uint8_t*)0x7fff001fedde = t204;
    *(uint8_t*)0x7fff001feddd = t205;
    *(uint8_t*)0x7fff001feddc = t206;
    *(uint8_t*)0x7fff001feddb = t207;
    *(uint8_t*)0x7fff001fedda = t208;
    *(uint8_t*)0x7fff001fedd9 = t209;
    *(uint64_t*)0x7fff001fedd8 = v2833;

    // 0x18223c7cf: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3526;

    // 0x18223c7fa: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t210;
    *(uint8_t*)0x7fff001fede6 = t211;
    *(uint8_t*)0x7fff001fede5 = t212;
    *(uint8_t*)0x7fff001fede4 = t213;
    *(uint8_t*)0x7fff001fede3 = t214;
    *(uint8_t*)0x7fff001fede2 = t215;
    *(uint8_t*)0x7fff001fede1 = t216;
    *(uint64_t*)0x7fff001fede0 = v3580;

    // 0x18223c837: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x18223c92f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x77d6498b09b7ee38;

    // 0x18223c93d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3953;

    // 0x18223c9ed: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4162;

    // 0x18223ca19: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2964;

    // 0x18223ca42: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x1821d3e2f = 0x0;
    *(uint8_t*)0x1821d3e2e = 0x0;
    *(uint8_t*)0x1821d3e2d = 0x0;
    *(uint8_t*)0x1821d3e2c = 0x0;
    *(uint8_t*)0x1821d3e2b = 0x16;
    *(uint8_t*)0x1821d3e2a = 0xb1;
    *(uint8_t*)0x1821d3e29 = 0xe4;
    *(uint64_t*)0x1821d3e28 = v3497;

    // 0x18223ca5d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xca7ae4574127633e;

    // 0x18223ca70: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4308;

    // 0x18223cbbc: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4706;

    // 0x18223cbd4: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4734;

    // 0x18223cc07: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0xad;
    *(uint8_t*)0x7fff001fecfe = 0x3e;
    *(uint8_t*)0x7fff001fecfd = 0xc5;
    *(uint8_t*)0x7fff001fecfc = 0x6e;
    *(uint8_t*)0x7fff001fecfb = 0x3a;
    *(uint8_t*)0x7fff001fecfa = 0x26;
    *(uint8_t*)0x7fff001fecf9 = 0x1a;
    *(uint64_t*)0x7fff001fecf8 = v4805;

    // 0x18223ccf3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5073;

    // 0x18223cd41: cmp r12, rax
    *(bytes<0>*)<sym> = t217;

    // 0x18223cd50: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xd6;
    *(uint8_t*)0x7fff001fedde = 0x97;
    *(uint8_t*)0x7fff001feddd = 0xfe;
    *(uint8_t*)0x7fff001feddc = 0x2a;
    *(uint8_t*)0x7fff001feddb = 0xcf;
    *(uint8_t*)0x7fff001fedda = 0x82;
    *(uint8_t*)0x7fff001fedd9 = 0x26;
    *(uint64_t*)0x7fff001fedd8 = v5178;

    // 0x18223cd66: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5195;

    // 0x18223cd7b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5214;

    // 0x18223cde5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xb3;
    *(uint8_t*)0x7fff001fede6 = 0x83;
    *(uint8_t*)0x7fff001fede5 = 0xfd;
    *(uint8_t*)0x7fff001fede4 = 0xfc;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0xc4;
    *(uint8_t*)0x7fff001fede1 = 0x23;
    *(uint64_t*)0x7fff001fede0 = v5362;

    // 0x18223cdf6: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5383;

    // 0x18223ce39: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5447;

    // 0x18223ce58: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5482;

    // 0x18223ce77: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5517;

    // 0x18223ce96: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5552;

    // 0x18223ce9d: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v5567;

    // 0x18223cebe: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x22;
    *(uint8_t*)0x7fff001fed36 = 0x1b;
    *(uint8_t*)0x7fff001fed35 = 0x84;
    *(uint8_t*)0x7fff001fed34 = 0x45;
    *(uint8_t*)0x7fff001fed33 = 0x69;
    *(uint8_t*)0x7fff001fed32 = 0x3c;
    *(uint8_t*)0x7fff001fed31 = 0x21;
    *(uint64_t*)0x7fff001fed30 = v5598;

    // 0x18223ceec: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xb5;
    *(uint8_t*)0x7fff001fed3e = 0x42;
    *(uint8_t*)0x7fff001fed3d = 0xad;
    *(uint8_t*)0x7fff001fed3c = 0x66;
    *(uint8_t*)0x7fff001fed3b = 0x5;
    *(uint8_t*)0x7fff001fed3a = 0x18;
    *(uint8_t*)0x7fff001fed39 = 0x96;
    *(uint64_t*)0x7fff001fed38 = v5636;

    // 0x18223cf1a: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x9f;
    *(uint8_t*)0x7fff001fed2e = 0xba;
    *(uint8_t*)0x7fff001fed2d = 0x12;
    *(uint8_t*)0x7fff001fed2c = 0x3;
    *(uint8_t*)0x7fff001fed2b = 0x4b;
    *(uint8_t*)0x7fff001fed2a = 0xa4;
    *(uint8_t*)0x7fff001fed29 = 0x82;
    *(uint64_t*)0x7fff001fed28 = v5674;

    // 0x18223cf2e: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xad;
    *(uint8_t*)0x7fff001fedb6 = 0x45;
    *(uint8_t*)0x7fff001fedb5 = 0x1e;
    *(uint8_t*)0x7fff001fedb4 = 0xb5;
    *(uint8_t*)0x7fff001fedb3 = 0x15;
    *(uint8_t*)0x7fff001fedb2 = 0x92;
    *(uint8_t*)0x7fff001fedb1 = 0x5b;
    *(uint64_t*)0x7fff001fedb0 = v5694;

    // 0x18223cf4e: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t218;
    *(uint8_t*)0x7fff001fedf6 = t219;
    *(uint8_t*)0x7fff001fedf5 = t220;
    *(uint8_t*)0x7fff001fedf4 = t221;
    *(uint8_t*)0x7fff001fedf3 = t222;
    *(uint8_t*)0x7fff001fedf2 = t223;
    *(uint8_t*)0x7fff001fedf1 = t224;
    *(uint64_t*)0x7fff001fedf0 = v5741;

    // 0x18223cf5e: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v5760;

    // 0x18223cf65: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t225;
    *(uint8_t*)0x7fff001fee0e = t226;
    *(uint8_t*)0x7fff001fee0d = t227;
    *(uint8_t*)0x7fff001fee0c = t228;
    *(uint8_t*)0x7fff001fee0b = t229;
    *(uint8_t*)0x7fff001fee0a = t230;
    *(uint8_t*)0x7fff001fee09 = t231;
    *(uint64_t*)0x7fff001fee08 = v5773;

    // 0x18223cf7c: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t232;
    *(uint8_t*)0x7fff001fed6e = t233;
    *(uint8_t*)0x7fff001fed6d = t234;
    *(uint8_t*)0x7fff001fed6c = t235;
    *(uint8_t*)0x7fff001fed6b = t236;
    *(uint8_t*)0x7fff001fed6a = t237;
    *(uint8_t*)0x7fff001fed69 = t238;
    *(uint64_t*)0x7fff001fed68 = v5804;

    // 0x18223cf9b: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5837;

    // 0x18223cfae: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x1f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xec;
    *(uint64_t*)0x7fff001fed60 = v5856;

    // 0x18223cfd0: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5903;

    // 0x18223cfdb: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5918;

    // 0x18223cfe9: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5939;

    // 0x18223d009: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5988;

    // 0x18223d02f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t239;
    *(uint8_t*)0x7fff001fed46 = t240;
    *(uint8_t*)0x7fff001fed45 = t241;
    *(uint8_t*)0x7fff001fed44 = t242;
    *(uint8_t*)0x7fff001fed43 = t243;
    *(uint8_t*)0x7fff001fed42 = t244;
    *(uint8_t*)0x7fff001fed41 = t245;
    *(uint64_t*)0x7fff001fed40 = v6041;

    // 0x18223d049: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t246;
    *(uint8_t*)0x7fff001fee1e = t247;
    *(uint8_t*)0x7fff001fee1d = t248;
    *(uint8_t*)0x7fff001fee1c = t249;
    *(uint8_t*)0x7fff001fee1b = t250;
    *(uint8_t*)0x7fff001fee1a = t251;
    *(uint8_t*)0x7fff001fee19 = t252;
    *(uint64_t*)0x7fff001fee18 = v6066;

    // 0x18223d07c: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6131;

    // 0x18223d095: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6180;

    // 0x18223d0b8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6231;

    // 0x18223d0e2: add qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t253;
    *(uint8_t*)0x7fff001fedf6 = t254;
    *(uint8_t*)0x7fff001fedf5 = t255;
    *(uint8_t*)0x7fff001fedf4 = t256;
    *(uint8_t*)0x7fff001fedf3 = t257;
    *(uint8_t*)0x7fff001fedf2 = t258;
    *(uint8_t*)0x7fff001fedf1 = t259;
    *(uint64_t*)0x7fff001fedf0 = t72;

    // 0x18223d0fc: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v6323;

    // 0x18223d104: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6342;

    // 0x18223d128: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6403;

    // 0x18223d148: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6442;

    // 0x18223d16a: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t260;
    *(uint8_t*)0x7fff001fed86 = t261;
    *(uint8_t*)0x7fff001fed85 = t262;
    *(uint8_t*)0x7fff001fed84 = t263;
    *(uint8_t*)0x7fff001fed83 = t264;
    *(uint8_t*)0x7fff001fed82 = t265;
    *(uint8_t*)0x7fff001fed81 = t266;
    *(uint64_t*)0x7fff001fed80 = v6477;

    // 0x18223d19a: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6516;

    // 0x18223d1a6: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6533;

    // 0x18223d1b2: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6550;

    // 0x18223d1be: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6567;

    // 0x18223d1dc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6619;

    // 0x18223d1e4: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6637;

    // 0x18223d1f2: add qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x92;
    *(uint8_t*)0x7fff001fedfe = 0x60;
    *(uint8_t*)0x7fff001fedfd = 0x83;
    *(uint8_t*)0x7fff001fedfc = 0xb5;
    *(uint8_t*)0x7fff001fedfb = 0x60;
    *(uint8_t*)0x7fff001fedfa = 0x66;
    *(uint8_t*)0x7fff001fedf9 = 0xfe;
    *(uint64_t*)0x7fff001fedf8 = 0x926083b56066fe1f;

    // 0x18223d230: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xb3;
    *(uint8_t*)0x7fff001fee46 = 0x83;
    *(uint8_t*)0x7fff001fee45 = 0xfd;
    *(uint8_t*)0x7fff001fee44 = 0xfc;
    *(uint8_t*)0x7fff001fee43 = 0x40;
    *(uint8_t*)0x7fff001fee42 = 0xc4;
    *(uint8_t*)0x7fff001fee41 = 0x23;
    *(uint64_t*)0x7fff001fee40 = v6738;

    // 0x18223d234: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
    *(uint64_t*)0x7fff001fee48 = v6728;

    // 0x18223d291: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6850;

    // 0x18223d2c5: mov qword ptr [r12 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t274;
    *(uint8_t*)0x7fff001fee96 = t275;
    *(uint8_t*)0x7fff001fee95 = t276;
    *(uint8_t*)0x7fff001fee94 = t277;
    *(uint8_t*)0x7fff001fee93 = t278;
    *(uint8_t*)0x7fff001fee92 = t279;
    *(uint8_t*)0x7fff001fee91 = t280;
    *(uint64_t*)0x7fff001fee90 = v6919;

    // 0x18223d2ff: mov qword ptr [r12 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7006;

    // 0x18223d33a: mov qword ptr [r12 + 0x160], r10
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0xad;
    *(uint8_t*)0x7fff001fefa2 = 0xc;
    *(uint8_t*)0x7fff001fefa1 = 0x4a;
    *(uint64_t*)0x7fff001fefa0 = v7093;

    // 0x18223d387: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0xd6;
    *(uint8_t*)0x7fff001fefae = 0x97;
    *(uint8_t*)0x7fff001fefad = 0xfe;
    *(uint8_t*)0x7fff001fefac = 0x2a;
    *(uint8_t*)0x7fff001fefab = 0xcf;
    *(uint8_t*)0x7fff001fefaa = 0x82;
    *(uint8_t*)0x7fff001fefa9 = 0x26;
    *(uint64_t*)0x7fff001fefa8 = v7204;

    // 0x18223d3be: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x80;
    *(uint8_t*)0x7fff001fefca = 0xb6;
    *(uint8_t*)0x7fff001fefc9 = 0x46;
    *(uint64_t*)0x7fff001fefc8 = v7259;

    // 0x18223d3de: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x25;
    *(uint8_t*)0x7fff001fefde = 0x5c;
    *(uint8_t*)0x7fff001fefdd = 0x85;
    *(uint8_t*)0x7fff001fefdc = 0x93;
    *(uint8_t*)0x7fff001fefdb = 0xb7;
    *(uint8_t*)0x7fff001fefda = 0x32;
    *(uint8_t*)0x7fff001fefd9 = 0xa8;
    *(uint64_t*)0x7fff001fefd8 = v7288;

    // 0x18221d7a9: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x18221d7ae;

    // 0x18221d7b6: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x18221d7bb;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t281;
    *(uint8_t*)0x7fff001feff6 = t282;
    *(uint8_t*)0x7fff001feff5 = t283;
    *(uint8_t*)0x7fff001feff4 = t284;
    *(uint8_t*)0x7fff001feff3 = t285;
    *(uint8_t*)0x7fff001feff2 = t286;
    *(uint8_t*)0x7fff001feff1 = t287;
    *(uint64_t*)0x7fff001feff0 = v7451;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t288;
    *(uint8_t*)0x7fff001fefee = t289;
    *(uint8_t*)0x7fff001fefed = t290;
    *(uint8_t*)0x7fff001fefec = t291;
    *(uint8_t*)0x7fff001fefeb = t292;
    *(uint8_t*)0x7fff001fefea = t293;
    *(uint8_t*)0x7fff001fefe9 = t294;
    *(uint64_t*)0x7fff001fefe8 = v7441;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t295;
    *(uint8_t*)0x7fff001fefe6 = t296;
    *(uint8_t*)0x7fff001fefe5 = t297;
    *(uint8_t*)0x7fff001fefe4 = t298;
    *(uint8_t*)0x7fff001fefe3 = t299;
    *(uint8_t*)0x7fff001fefe2 = t300;
    *(uint8_t*)0x7fff001fefe1 = t301;
    *(uint64_t*)0x7fff001fefe0 = v7407;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7463;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = 0x8201c408c1800630;
```
