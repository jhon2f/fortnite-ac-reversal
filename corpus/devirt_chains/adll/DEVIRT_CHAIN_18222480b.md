# Devirtualized pseudocode — chain adll_18222480b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18222480b` |
| seed | `0xb203aa6cb4310184` |
| insns_emulated | `872` |
| expected_insns | `781` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 779 |
| raw mem_writes | 1006 |
| stmts after lifting | 1785 |
| constant-only writes before fold | 1118 |
| constant-only writes after fold  | 1118 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 510 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x9a825d0bd72969ae
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2798 - v2792)
    t2 = (v3104 + v2946)
    t3 = (v3508 - v2983)
    t4 = (v4026 - v4028)
    t5 = (v4030 - v3981)
    t6 = (v4075 + v4067)
    t7 = (v3981 + v4028)
    t8 = (v4212 ^ v4208)
    t9 = (v4214 * v4208)
   t10 = (v4225 >> 0x3c)
   t11 = (v4234 >> 0x20)
   t12 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t13 = (v4243 ^ v4221)
   t14 = (v4259 ^ v4257)
   t15 = (v4261 * v4257)
   t16 = (v4272 >> 0x3c)
   t17 = (v4281 >> 0x20)
   t18 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t19 = (v4250 * v4208)
   t20 = (v4290 ^ v4268)
   t21 = (v4301 * v4257)
   t22 = (v4308 ^ v4297)
   t23 = (v4321 ^ v4319)
   t24 = (v4323 * v4319)
   t25 = (v4334 >> 0x3c)
   t26 = (v4343 >> 0x20)
   t27 = (v4345 >> (zext<64>(extract<7:0>(v4336)) & 0x3f))
   t28 = (v4359 + v4312)
   t29 = (v4352 ^ v4330)
   t30 = (v4369 * v4319)
   t31 = (v4376 ^ v4297)
   t32 = (v4387 ^ v4380)
   t33 = (v4398 ^ v4396)
   t34 = (v4400 * v4396)
   t35 = (v4411 >> 0x3c)
   t36 = (v4420 >> 0x20)
   t37 = (v4422 >> (zext<64>(extract<7:0>(v4413)) & 0x3f))
   t38 = (v4429 ^ v4407)
   t39 = (v4436 * v4396)
   t40 = (v4443 ^ v4297)
   t41 = (v4454 ^ v4447)
   t42 = (v4456 | v4389)
   t43 = concat(0x0, ((v4479 == 1) ? 0x1 : 0x0))
   t44 = (v4485 ^ v4483)
   t45 = (v4487 * v4483)
   t46 = (v4498 >> 0x3c)
   t47 = (v4507 >> 0x20)
   t48 = (v4509 >> (zext<64>(extract<7:0>(v4500)) & 0x3f))
   t49 = (v4516 ^ v4494)
   t50 = (v4523 * v4483)
   t51 = (v4530 ^ v4297)
   t52 = concat(0x0, ((v4556 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4615)
   t54 = (v4361 * v4616)
   t55 = (v4700 - v4696)
   t56 = (v5052 - v5059)
   t57 = (v5075 + v5067)
   t58 = (v5297 - v5089)
   t59 = (v5488 - v5089)
   t60 = (v5513 ^ v5511)
   t61 = (v5515 * v5511)
   t62 = (v5526 >> 0x3c)
   t63 = (v5535 >> 0x20)
   t64 = (v5537 >> (zext<64>(extract<7:0>(v5528)) & 0x3f))
   t65 = (v5551 + v5503)
   t66 = (v5544 ^ v5522)
   t67 = (v5561 * v5511)
   t68 = (v5574 ^ v5572)
   t69 = (v5576 * v5572)
   t70 = (v5587 >> 0x3c)
   t71 = (v5596 >> 0x20)
   t72 = (v5598 >> (zext<64>(extract<7:0>(v5589)) & 0x3f))
   t73 = (v5605 ^ v5583)
   t74 = (v5612 * v5572)
   t75 = (v5568 ^ v5619)
   t76 = (v5630 ^ v5623)
   t77 = (v5641 ^ v5639)
   t78 = (v5643 * v5639)
   t79 = (v5654 >> 0x3c)
   t80 = (v5663 >> 0x20)
   t81 = (v5665 >> (zext<64>(extract<7:0>(v5656)) & 0x3f))
   t82 = (v5672 ^ v5650)
   t83 = (v5679 * v5639)
   t84 = (v5686 ^ v5619)
   t85 = (v5697 ^ v5690)
   t86 = (v5731 - v5723)
   t87 = (v5699 | v5632)
   t88 = concat(extract<63:8>(v5632), ((v5763 == 1) ? 0x1 : 0x0))
   t89 = (v5769 ^ v5767)
   t90 = (v5771 * v5767)
   t91 = (v5782 >> 0x3c)
   t92 = (v5791 >> 0x20)
   t93 = (v5793 >> (zext<64>(extract<7:0>(v5784)) & 0x3f))
   t94 = concat(extract<63:8>(v5632), 0x0)
   t95 = (v5800 ^ v5778)
   t96 = (v5814 * v5767)
   t97 = (v5821 ^ v5619)
   t98 = concat(0x0, ((v5847 == 1) ? 0x1 : 0x0))
   t99 = (v4210 ^ v5853)
  t100 = (v5855 * v5853)
  t101 = (v5866 >> 0x3c)
  t102 = (v5875 >> 0x20)
  t103 = (v5877 >> (zext<64>(extract<7:0>(v5868)) & 0x3f))
  t104 = (v5884 ^ v5862)
  t105 = (v5913 * v5853)
  t106 = (v5920 ^ v5619)
  t107 = (v5935 + v5924)
  t108 = (v5924 - v5089)
  t109 = (v5983 + v5975)
  t110 = (v5723 + v5933)
  t111 = (v6009 + v6001)
  t112 = (v6072 - v6074)
  t113 = (v6084 * v4616)
  t114 = (v6090 + v6086)
  t115 = (v6112 + v6104)
  t116 = (v6136 + v6128)
  t117 = (v6158 + v6150)
  t118 = (v6186 + v6074)
  t119 = (v6366 - v6368)
  t120 = (v6382 - v6368)
  t121 = (v6551 * v4616)
  t122 = (v6565 + v6557)
  t123 = (v6587 + v6579)
  t124 = (v6553 + v3102)
  t125 = (v6657 + v6649)
  t126 = (v6659 + v6023)
  t127 = (v6819 * v6817)
  t128 = (v6825 >> 0x20)
  t129 = (v6834 >> 0x3c)
  t130 = (v6827 >> (zext<64>(extract<7:0>(v6836)) & 0x3f))
  t131 = (v6843 ^ v6821)
  t132 = (v6850 * v6817)
  t133 = (v6857 ^ v6709)
  t134 = (v6868 * v6861)
  t135 = (v6874 ^ v6870)
  t136 = (v6861 * v6891)
  t137 = (v6897 ^ v6893)
  t138 = (v6916 * v6815)
  t139 = extract<127:64>((zext<?>(v6916) * 0xb9a380b6))
  t140 = extract<63:0>(bvudiv(concat(v6919, v6918), 0x0))
  t141 = extract<63:0>(bvurem(concat(v6919, v6918), 0x0))
  t142 = extract<63:56>(v2056)
  t143 = extract<55:48>(v2056)
  t144 = extract<47:40>(v2056)
  t145 = extract<39:32>(v2056)
  t146 = extract<31:24>(v2056)
  t147 = extract<23:16>(v2056)
  t148 = extract<15:8>(v2056)
  t149 = extract<63:56>(v2055)
  t150 = extract<55:48>(v2055)
  t151 = extract<47:40>(v2055)
  t152 = extract<39:32>(v2055)
  t153 = extract<31:24>(v2055)
  t154 = extract<23:16>(v2055)
  t155 = extract<15:8>(v2055)
  t156 = extract<63:56>(v2049)
  t157 = extract<55:48>(v2049)
  t158 = extract<47:40>(v2049)
  t159 = extract<39:32>(v2049)
  t160 = extract<31:24>(v2049)
  t161 = extract<23:16>(v2049)
  t162 = extract<15:8>(v2049)
  t163 = extract<63:56>(v2053)
  t164 = extract<55:48>(v2053)
  t165 = extract<47:40>(v2053)
  t166 = extract<39:32>(v2053)
  t167 = extract<31:24>(v2053)
  t168 = extract<23:16>(v2053)
  t169 = extract<15:8>(v2053)
  t170 = extract<63:56>(v2054)
  t171 = extract<55:48>(v2054)
  t172 = extract<47:40>(v2054)
  t173 = extract<39:32>(v2054)
  t174 = extract<31:24>(v2054)
  t175 = extract<23:16>(v2054)
  t176 = extract<15:8>(v2054)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2059)
  t185 = extract<55:48>(v2059)
  t186 = extract<47:40>(v2059)
  t187 = extract<39:32>(v2059)
  t188 = extract<31:24>(v2059)
  t189 = extract<23:16>(v2059)
  t190 = extract<15:8>(v2059)
  t191 = extract<63:56>(v2058)
  t192 = extract<55:48>(v2058)
  t193 = extract<47:40>(v2058)
  t194 = extract<39:32>(v2058)
  t195 = extract<31:24>(v2058)
  t196 = extract<23:16>(v2058)
  t197 = extract<15:8>(v2058)
  t198 = extract<63:56>(v2057)
  t199 = extract<55:48>(v2057)
  t200 = extract<47:40>(v2057)
  t201 = extract<39:32>(v2057)
  t202 = extract<31:24>(v2057)
  t203 = extract<23:16>(v2057)
  t204 = extract<15:8>(v2057)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2998)
  t220 = extract<55:48>(v2998)
  t221 = extract<47:40>(v2998)
  t222 = extract<39:32>(v2998)
  t223 = extract<31:24>(v2998)
  t224 = extract<23:16>(v2998)
  t225 = extract<15:8>(v2998)
  t226 = extract<63:56>(v3011)
  t227 = extract<55:48>(v3011)
  t228 = extract<47:40>(v3011)
  t229 = extract<39:32>(v3011)
  t230 = extract<31:24>(v3011)
  t231 = extract<23:16>(v3011)
  t232 = extract<15:8>(v3011)
  t233 = extract<63:56>(v3024)
  t234 = extract<55:48>(v3024)
  t235 = extract<47:40>(v3024)
  t236 = extract<39:32>(v3024)
  t237 = extract<31:24>(v3024)
  t238 = extract<23:16>(v3024)
  t239 = extract<15:8>(v3024)
  t240 = extract<63:56>(v3037)
  t241 = extract<55:48>(v3037)
  t242 = extract<47:40>(v3037)
  t243 = extract<39:32>(v3037)
  t244 = extract<31:24>(v3037)
  t245 = extract<23:16>(v3037)
  t246 = extract<15:8>(v3037)
  t247 = extract<63:56>(v3050)
  t248 = extract<55:48>(v3050)
  t249 = extract<47:40>(v3050)
  t250 = extract<39:32>(v3050)
  t251 = extract<31:24>(v3050)
  t252 = extract<23:16>(v3050)
  t253 = extract<15:8>(v3050)
  t254 = extract<63:56>(v3063)
  t255 = extract<55:48>(v3063)
  t256 = extract<47:40>(v3063)
  t257 = extract<39:32>(v3063)
  t258 = extract<31:24>(v3063)
  t259 = extract<23:16>(v3063)
  t260 = extract<15:8>(v3063)
  t261 = extract<63:56>(v3076)
  t262 = extract<55:48>(v3076)
  t263 = extract<47:40>(v3076)
  t264 = extract<39:32>(v3076)
  t265 = extract<31:24>(v3076)
  t266 = extract<23:16>(v3076)
  t267 = extract<15:8>(v3076)
  t268 = extract<63:56>(v3119)
  t269 = extract<55:48>(v3119)
  t270 = extract<47:40>(v3119)
  t271 = extract<39:32>(v3119)
  t272 = extract<31:24>(v3119)
  t273 = extract<23:16>(v3119)
  t274 = extract<15:8>(v3119)
  t275 = (v4534 - v4541)
  t276 = (extract<31:0>(v4560) & extract<31:0>(v4481))
  t277 = extract<63:56>(v4616)
  t278 = extract<55:48>(v4616)
  t279 = extract<47:40>(v4616)
  t280 = extract<39:32>(v4616)
  t281 = extract<31:24>(v4615)
  t282 = extract<23:16>(v4615)
  t283 = extract<15:8>(v4615)
  t284 = (v5825 - v5832)
  t285 = extract<63:56>(v6023)
  t286 = extract<55:48>(v6023)
  t287 = extract<47:40>(v6023)
  t288 = extract<39:32>(v6023)
  t289 = extract<31:24>(v6023)
  t290 = extract<23:16>(v6023)
  t291 = extract<15:8>(v6023)
  t292 = extract<63:56>(v6190)
  t293 = extract<55:48>(v6190)
  t294 = extract<47:40>(v6190)
  t295 = extract<39:32>(v6190)
  t296 = extract<31:24>(v6190)
  t297 = extract<23:16>(v6190)
  t298 = extract<15:8>(v6190)
  t299 = extract<63:56>(v5943)
  t300 = extract<55:48>(v5943)
  t301 = extract<47:40>(v5943)
  t302 = extract<39:32>(v5943)
  t303 = extract<31:24>(v5943)
  t304 = extract<23:16>(v5943)
  t305 = extract<15:8>(v5943)
  t306 = extract<63:56>(v6745)
  t307 = extract<55:48>(v6745)
  t308 = extract<47:40>(v6745)
  t309 = extract<39:32>(v6745)
  t310 = extract<31:24>(v6745)
  t311 = extract<23:16>(v6745)
  t312 = extract<15:8>(v6745)
  t313 = extract<63:56>(v6735)
  t314 = extract<55:48>(v6735)
  t315 = extract<47:40>(v6735)
  t316 = extract<39:32>(v6735)
  t317 = extract<31:24>(v6735)
  t318 = extract<23:16>(v6735)
  t319 = extract<15:8>(v6735)
  t320 = extract<63:56>(v6701)
  t321 = extract<55:48>(v6701)
  t322 = extract<47:40>(v6701)
  t323 = extract<39:32>(v6701)
  t324 = extract<31:24>(v6701)
  t325 = extract<23:16>(v6701)
  t326 = extract<15:8>(v6701)
  t327 = (v6757 & v6876)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822f1e03: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18226cb7e: mov rbp, rsp
    rbp = v2770;

    // 0x18226cb88: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x18226cb8d: mov rdi, r12
    rdi = v2673;

    // 0x18226cb90: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x18226cb9f: sub rsi, rax
    rsi = t1;

    // 0x18226cc04: mov r10, r8
    r10 = v2899;

    // 0x18226cc12: lea r8, [rcx + r10]
    r8 = v2863;

    // 0x18226cc23: mov r11, r10
    r11 = v2938;

    // 0x18226cc34: mov r8, qword ptr [rdi]
    r8 = v2710;

    // 0x18226cc3e: mov r8, qword ptr [rdi + 8]
    r8 = v2056;

    // 0x18226cc4d: mov r10, qword ptr [rdi + 0x28]
    r10 = v2055;

    // 0x18226cc58: mov r10, qword ptr [rdi + 0x30]
    r10 = v2049;

    // 0x18226cc63: mov r10, qword ptr [rdi + 0x38]
    r10 = v2053;

    // 0x18226cc6b: mov r10, qword ptr [rdi + 0x68]
    r10 = v2050;

    // 0x18226cc76: mov r10, qword ptr [rdi + 0x118]
    r10 = v2058;

    // 0x18226cc84: mov r10, qword ptr [rdi + 0x130]
    r10 = v2057;

    // 0x18226cc8f: mov r10, qword ptr [rdi + 0x168]
    r10 = v2051;

    // 0x18226cc9d: mov r10, qword ptr [rdi + 0x188]
    r10 = v2598;

    // 0x18226cca8: mov r15, qword ptr [rdi + 0x190]
    r15 = v2652;

    // 0x18226ccaf: mov rbx, qword ptr [rdi + 0x160]
    rbx = v2048;

    // 0x18226cccb: add rbx, r11
    rbx = t2;

    // 0x18226ccd5: mov r11, rsi
    r11 = v3106;

    // 0x18226cce8: or r11, r10
    r11 = v3112;

    // 0x18226cd15: mov r14, rsi
    r14 = v3106;

    // 0x18226cd30: or rax, r14
    rax = v3220;

    // 0x18226cd33: mov r10, rsi
    r10 = v3106;

    // 0x18226cd59: add rbx, rax
    rbx = v3318;

    // 0x18226cd67: mov rax, rdi
    rax = v3345;

    // 0x18226cd6d: lea r10, [rbx + r11]
    r10 = v3170;

    // 0x18226cd71: sub rax, rbx
    rax = v3349;

    // 0x18226cdb2: add rbx, r14
    rbx = v3413;

    // 0x18226cdb5: mov r13, qword ptr [rbp - 8]
    r13 = v2825;

    // 0x18226cdfc: add r10, r11
    r10 = v3488;

    // 0x18226cdff: mov rax, rdi
    rax = v3345;

    // 0x18226ce02: sub rax, r8
    rax = t3;

    // 0x18226ce3b: mov r8, rdi
    r8 = v3345;

    // 0x18226ce3e: mov r14, rdi
    r14 = v3345;

    // 0x18226ce44: sub r8, r10
    r8 = v3577;

    // 0x18226ce5a: add rax, r10
    rax = v3611;

    // 0x18226ce61: add rax, r11
    rax = v3619;

    // 0x18226ce7c: add rdx, rdi
    rdx = v3641;

    // 0x18226cebb: add r8, rax
    r8 = v3687;

    // 0x18226cef1: mov rdi, rdx
    rdi = v3781;

    // 0x18226cf08: sub rax, rcx
    rax = v3805;

    // 0x18226cf1f: add r8, rcx
    r8 = v3842;

    // 0x18226cf26: add r8, rdx
    r8 = v3850;

    // 0x18226cf5e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3089;

    // 0x18226cf65: sub rcx, rdx
    rcx = v3923;

    // 0x18226cf75: add rdx, rax
    rdx = v3872;

    // 0x18226cf89: add r11, r10
    r11 = v3959;

    // 0x18226cfba: mov rax, r14
    rax = v3575;

    // 0x18226cfbd: mov r10, qword ptr [rbp - 0x18]
    r10 = v3024;

    // 0x18226cfc1: sub rax, r10
    rax = t4;

    // 0x18226cfc4: mov rdx, r13
    rdx = v3433;

    // 0x18226cfd3: sub rax, rbx
    rax = t5;

    // 0x18226cfd6: sub rax, rcx
    rax = v4059;

    // 0x18226cfe3: add rdx, rax
    rdx = t6;

    // 0x18226cfe6: add rbx, r10
    rbx = t7;

    // 0x18226cfe9: add rbx, rcx
    rbx = v4085;

    // 0x18226cff0: add rbx, rdx
    rbx = v4093;

    // 0x18226cff3: mov rax, r15
    rax = v3102;

    // 0x18226d02a: add r14, rdx
    r14 = v3575;

    // 0x18226d031: sub rcx, rdx
    rcx = v4159;

    // 0x18226d04b: mov r12, qword ptr [rbp - 0x50]
    r12 = v3063;

    // 0x18226d04f: mov rdx, r12
    rdx = v4210;

    // 0x18226d052: xor rdx, rax
    rdx = t8;

    // 0x18226d055: imul rdx, rax
    rdx = t9;

    // 0x18226d059: mov rcx, rdx
    rcx = v4221;

    // 0x18226d05c: shr rcx, 0x3c
    rcx = t10;

    // 0x18226d060: mov r14, rdx
    r14 = v4221;

    // 0x18226d063: shr r14, 0x20
    r14 = t11;

    // 0x18226d067: shr r14, cl
    r14 = t12;

    // 0x18226d06a: xor r14, rdx
    r14 = t13;

    // 0x18226d077: mov r15, r12
    r15 = v4210;

    // 0x18226d07a: xor r15, rdx
    r15 = t14;

    // 0x18226d07d: imul r15, rdx
    r15 = t15;

    // 0x18226d081: mov rcx, r15
    rcx = v4268;

    // 0x18226d084: shr rcx, 0x3c
    rcx = t16;

    // 0x18226d088: mov r10, r15
    r10 = v4268;

    // 0x18226d08b: shr r10, 0x20
    r10 = t17;

    // 0x18226d08f: shr r10, cl
    r10 = t18;

    // 0x18226d092: imul r14, rax
    r14 = t19;

    // 0x18226d096: xor r10, r15
    r10 = t20;

    // 0x18226d099: imul r10, rdx
    r10 = t21;

    // 0x18226d09d: xor r10, r14
    r10 = t22;

    // 0x18226d0aa: mov rax, r12
    rax = v4210;

    // 0x18226d0ad: xor rax, rdx
    rax = t23;

    // 0x18226d0b0: imul rax, rdx
    rax = t24;

    // 0x18226d0b4: mov rcx, rax
    rcx = v4330;

    // 0x18226d0b7: shr rcx, 0x3c
    rcx = t25;

    // 0x18226d0bb: mov r15, rax
    r15 = v4330;

    // 0x18226d0be: shr r15, 0x20
    r15 = t26;

    // 0x18226d0c2: shr r15, cl
    r15 = t27;

    // 0x18226d0cf: add rdi, r10
    rdi = t28;

    // 0x18226d0d2: xor r15, rax
    r15 = t29;

    // 0x18226d0d5: imul r15, rdx
    r15 = t30;

    // 0x18226d0d9: xor r15, r14
    r15 = t31;

    // 0x18226d0e6: xor rdx, r15
    rdx = t32;

    // 0x18226d0f3: mov r10, r12
    r10 = v4210;

    // 0x18226d0f6: xor r10, rax
    r10 = t33;

    // 0x18226d0f9: imul r10, rax
    r10 = t34;

    // 0x18226d0fd: mov rcx, r10
    rcx = v4407;

    // 0x18226d100: shr rcx, 0x3c
    rcx = t35;

    // 0x18226d104: mov r15, r10
    r15 = v4407;

    // 0x18226d107: shr r15, 0x20
    r15 = t36;

    // 0x18226d10b: shr r15, cl
    r15 = t37;

    // 0x18226d10e: xor r15, r10
    r15 = t38;

    // 0x18226d111: imul r15, rax
    r15 = t39;

    // 0x18226d115: xor r15, r14
    r15 = t40;

    // 0x18226d122: xor rcx, r15
    rcx = t41;

    // 0x18226d12c: or rcx, rdx
    rcx = t42;

    // 0x18226d12f: sete al
    rax = t43;

    // 0x18226d13c: mov r10, r12
    r10 = v4210;

    // 0x18226d13f: xor r10, rdx
    r10 = t44;

    // 0x18226d142: imul r10, rdx
    r10 = t45;

    // 0x18226d146: mov rcx, r10
    rcx = v4494;

    // 0x18226d149: shr rcx, 0x3c
    rcx = t46;

    // 0x18226d14d: mov r15, r10
    r15 = v4494;

    // 0x18226d150: shr r15, 0x20
    r15 = t47;

    // 0x18226d154: shr r15, cl
    r15 = t48;

    // 0x18226d157: xor r15, r10
    r15 = t49;

    // 0x18226d15a: imul r15, rdx
    r15 = t50;

    // 0x18226d15e: xor r15, r14
    r15 = t51;

    // 0x18226d170: sete dl
    rdx = t52;

    // 0x18226d173: mov r15, rdx
    r15 = v4558;

    // 0x18226d180: mov r14, rsi
    r14 = v3106;

    // 0x18226d183: xor r14, rdx
    r14 = v4562;

    // 0x18226d18a: mov rcx, r14
    rcx = v4573;

    // 0x18226d191: mov r10, r14
    r10 = v4573;

    // 0x18226d1a9: and r15d, eax
    r15 = t53;

    // 0x18226d1c1: mov rdx, rsi
    rdx = v3106;

    // 0x18226d1c4: xor rdx, rax
    rdx = v4645;

    // 0x18226d1cb: mov rcx, rdx
    rcx = v4656;

    // 0x18226d1d2: mov r8, rdx
    r8 = v4656;

    // 0x18226d1e3: imul rdi, r15
    rdi = t54;

    // 0x18226d1f1: sub r11, rdi
    r11 = t55;

    // 0x18226d21c: mov r10, rsi
    r10 = v3106;

    // 0x18226d21f: xor r10, rdx
    r10 = v4750;

    // 0x18226d226: mov rcx, r10
    rcx = v4761;

    // 0x18226d22d: mov r14, r10
    r14 = v4761;

    // 0x18226d267: mov r10, rsi
    r10 = v3106;

    // 0x18226d26a: xor r10, rdx
    r10 = v4846;

    // 0x18226d271: mov rcx, r10
    rcx = v4857;

    // 0x18226d278: mov r14, r10
    r14 = v4857;

    // 0x18226d29e: mov rax, qword ptr [rbp - 0x28]
    rax = v4040;

    // 0x18226d2a2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3024;

    // 0x18226d2a6: mov rax, qword ptr [rax + rdx]
    rax = v3500;

    // 0x18226d2c0: mov rax, qword ptr [rbp - 0x20]
    rax = v4171;

    // 0x18226d2de: mov rbx, rcx
    rbx = v4983;

    // 0x18226d2ef: xor rsi, rax
    rsi = v5003;

    // 0x18226d2f6: mov rcx, rsi
    rcx = v5012;

    // 0x18226d2fd: mov rdx, rsi
    rdx = v5012;

    // 0x18226d311: add r11, rdi
    r11 = v4696;

    // 0x18226d314: sub rdx, r11
    rdx = t56;

    // 0x18226d321: add r9, rdx
    r9 = t57;

    // 0x18226d328: add r9, r11
    r9 = v5059;

    // 0x18226d335: mov rdi, r10
    rdi = v4962;

    // 0x18226d338: xor rdi, rsi
    rdi = v5097;

    // 0x18226d33f: mov rcx, rdi
    rcx = v5108;

    // 0x18226d346: mov rdx, rdi
    rdx = v5108;

    // 0x18226d34d: shr rdx, cl
    rdx = v5123;

    // 0x18226d35a: mov r11, r10
    r11 = v4962;

    // 0x18226d35d: xor r10, r8
    r10 = v5137;

    // 0x18226d364: mov rcx, r10
    rcx = v5148;

    // 0x18226d36b: mov rax, r10
    rax = v5148;

    // 0x18226d39d: mov r10, r11
    r10 = v5139;

    // 0x18226d3a0: mov rdi, r11
    rdi = v5139;

    // 0x18226d3a3: xor rdi, rdx
    rdi = v5215;

    // 0x18226d3aa: mov rcx, rdi
    rcx = v5228;

    // 0x18226d3b1: mov r8, rdi
    r8 = v5228;

    // 0x18226d3d2: mov r14, qword ptr [rbp - 0x38]
    r14 = v2796;

    // 0x18226d3d9: mov rbx, qword ptr [rbp - 8]
    rbx = v2825;

    // 0x18226d3e9: sub r11, r9
    r11 = t58;

    // 0x18226d408: mov rdi, r10
    rdi = v5217;

    // 0x18226d40f: xor rdi, rdx
    rdi = v5333;

    // 0x18226d416: mov rcx, rdi
    rcx = v5355;

    // 0x18226d41d: mov r8, rdi
    r8 = v5355;

    // 0x18226d450: mov r8, r10
    r8 = v5217;

    // 0x18226d453: xor r8, rdi
    r8 = v5428;

    // 0x18226d45a: mov rcx, r8
    rcx = v5439;

    // 0x18226d461: mov rdx, r8
    rdx = v5439;

    // 0x18226d47b: sub rdx, r9
    rdx = t59;

    // 0x18226d47e: sub rdx, r11
    rdx = v5495;

    // 0x18226d48b: mov rdi, r12
    rdi = v4210;

    // 0x18226d48e: xor rdi, rax
    rdi = t60;

    // 0x18226d491: imul rdi, rax
    rdi = t61;

    // 0x18226d495: mov rcx, rdi
    rcx = v5522;

    // 0x18226d498: shr rcx, 0x3c
    rcx = t62;

    // 0x18226d49c: mov rsi, rdi
    rsi = v5522;

    // 0x18226d49f: shr rsi, 0x20
    rsi = t63;

    // 0x18226d4a3: shr rsi, cl
    rsi = t64;

    // 0x18226d4b0: add r8, rdx
    r8 = t65;

    // 0x18226d4b3: xor rsi, rdi
    rsi = t66;

    // 0x18226d4b6: imul rsi, rax
    rsi = t67;

    // 0x18226d4c4: mov rdi, r12
    rdi = v4210;

    // 0x18226d4c7: xor rdi, rdx
    rdi = t68;

    // 0x18226d4ca: imul rdi, rdx
    rdi = t69;

    // 0x18226d4ce: mov rcx, rdi
    rcx = v5583;

    // 0x18226d4d1: shr rcx, 0x3c
    rcx = t70;

    // 0x18226d4d5: mov rax, rdi
    rax = v5583;

    // 0x18226d4d8: shr rax, 0x20
    rax = t71;

    // 0x18226d4dc: shr rax, cl
    rax = t72;

    // 0x18226d4df: xor rax, rdi
    rax = t73;

    // 0x18226d4e2: imul rax, rdx
    rax = t74;

    // 0x18226d4e6: xor rsi, rax
    rsi = t75;

    // 0x18226d4f3: xor rdx, rsi
    rdx = t76;

    // 0x18226d500: mov rdi, r12
    rdi = v4210;

    // 0x18226d503: xor rdi, rsi
    rdi = t77;

    // 0x18226d506: imul rdi, rsi
    rdi = t78;

    // 0x18226d50a: mov rcx, rdi
    rcx = v5650;

    // 0x18226d50d: shr rcx, 0x3c
    rcx = t79;

    // 0x18226d511: mov r10, rdi
    r10 = v5650;

    // 0x18226d514: shr r10, 0x20
    r10 = t80;

    // 0x18226d518: shr r10, cl
    r10 = t81;

    // 0x18226d51b: xor r10, rdi
    r10 = t82;

    // 0x18226d51e: imul r10, rsi
    r10 = t83;

    // 0x18226d522: xor r10, rax
    r10 = t84;

    // 0x18226d52f: xor rcx, r10
    rcx = t85;

    // 0x18226d536: mov r13, qword ptr [rbp - 0x10]
    r13 = v3781;

    // 0x18226d544: add rsi, r9
    rsi = v5089;

    // 0x18226d551: sub rdi, rsi
    rdi = t86;

    // 0x18226d560: or rcx, rdx
    rcx = t87;

    // 0x18226d563: sete dl
    rdx = t88;

    // 0x18226d570: mov r14, r12
    r14 = v4210;

    // 0x18226d573: xor r14, r10
    r14 = t89;

    // 0x18226d576: imul r14, r10
    r14 = t90;

    // 0x18226d57a: mov rcx, r14
    rcx = v5778;

    // 0x18226d57d: shr rcx, 0x3c
    rcx = t91;

    // 0x18226d581: mov r15, r14
    r15 = v5778;

    // 0x18226d584: shr r15, 0x20
    r15 = t92;

    // 0x18226d588: shr r15, cl
    r15 = t93;

    // 0x18226d58b: and dl, r13b
    rdx = t94;

    // 0x18226d58e: xor r15, r14
    r15 = t95;

    // 0x18226d591: imul r15, r10
    r15 = t96;

    // 0x18226d595: xor r15, rax
    r15 = t97;

    // 0x18226d5a8: sete r10b
    r10 = t98;

    // 0x18226d5ac: mov r13, r10
    r13 = v5849;

    // 0x18226d5b9: xor r12, r15
    r12 = t99;

    // 0x18226d5bc: imul r12, r15
    r12 = t100;

    // 0x18226d5c0: mov rcx, r12
    rcx = v5862;

    // 0x18226d5c3: shr rcx, 0x3c
    rcx = t101;

    // 0x18226d5c7: mov r14, r12
    r14 = v5862;

    // 0x18226d5ca: shr r14, 0x20
    r14 = t102;

    // 0x18226d5ce: shr r14, cl
    r14 = t103;

    // 0x18226d5d7: mov rdx, r13
    rdx = v5893;

    // 0x18226d5de: xor r14, r12
    r14 = t104;

    // 0x18226d5e1: imul r14, r15
    r14 = t105;

    // 0x18226d5e5: xor r14, rax
    r14 = t106;

    // 0x18226d5f2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2970;

    // 0x18226d5fc: add r13, r14
    r13 = t107;

    // 0x18226d5ff: sub r14, r9
    r14 = t108;

    // 0x18226d602: sub r14, r11
    r14 = v5951;

    // 0x18226d605: sub r14, r8
    r14 = v5959;

    // 0x18226d608: sub r14, rdi
    r14 = v5967;

    // 0x18226d615: add rax, r14
    rax = t109;

    // 0x18226d618: add rsi, rcx
    rsi = t110;

    // 0x18226d61b: add rsi, rdi
    rsi = v5993;

    // 0x18226d628: add r15, rsi
    r15 = t111;

    // 0x18226d62f: add r15, rax
    r15 = v6011;

    // 0x18226d632: mov r11, qword ptr [rbp - 0x98]
    r11 = v3194;

    // 0x18226d639: mov r14, qword ptr [rbp - 8]
    r14 = v5741;

    // 0x18226d63d: or r11, r14
    r11 = v6031;

    // 0x18226d640: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5307;

    // 0x18226d644: or r11, rdi
    r11 = v6035;

    // 0x18226d64b: or r11, qword ptr [rbp - 0x20]
    r11 = v6051;

    // 0x18226d653: mov rax, qword ptr [rbp - 0xb0]
    rax = v2985;

    // 0x18226d65a: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3011;

    // 0x18226d661: sub rax, r12
    rax = t112;

    // 0x18226d66e: imul rdx, qword ptr [rbp - 0x40]
    rdx = t113;

    // 0x18226d67d: add r10, rdx
    r10 = t114;

    // 0x18226d685: sub rdx, r10
    rdx = v6086;

    // 0x18226d692: add rsi, rdx
    rsi = t115;

    // 0x18226d695: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4983;

    // 0x18226d69d: sub rdx, rsi
    rdx = v6104;

    // 0x18226d6aa: add r8, rdx
    r8 = t116;

    // 0x18226d6b1: sub rdx, r8
    rdx = v6128;

    // 0x18226d6be: add r9, rdx
    r9 = t117;

    // 0x18226d6c5: or rbx, qword ptr [rbp - 0x10]
    rbx = v5893;

    // 0x18226d6c9: or r11, rbx
    r11 = v6065;

    // 0x18226d6cc: imul r11, rax
    r11 = v6076;

    // 0x18226d6d0: add r11, r12
    r11 = t118;

    // 0x18226d6d3: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2794;

    // 0x18226d6e3: or rdi, r14
    rdi = v6033;

    // 0x18226d6e6: or rdi, rbx
    rdi = v6172;

    // 0x18226d6e9: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3037;

    // 0x18226d6f0: mov r11, qword ptr [rbp - 0x28]
    r11 = v4947;

    // 0x18226d6f4: sub rbx, r11
    rbx = v6236;

    // 0x18226d6fb: mov rax, qword ptr [rbp - 0xd8]
    rax = v3050;

    // 0x18226d702: sub rax, r11
    rax = v6252;

    // 0x18226d705: add r11, rbx
    r11 = v6248;

    // 0x18226d708: sub rax, rbx
    rax = v6254;

    // 0x18226d70f: add rax, r11
    rax = v6262;

    // 0x18226d717: mov rax, qword ptr [rbp - 0xc0]
    rax = v2938;

    // 0x18226d71e: add rax, qword ptr [rbp - 0x60]
    rax = v6301;

    // 0x18226d722: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3641;

    // 0x18226d729: add rbx, qword ptr [rbp - 0xe8]
    rbx = v6311;

    // 0x18226d730: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3119;

    // 0x18226d73b: sub rax, r11
    rax = v6303;

    // 0x18226d73e: add rbx, r11
    rbx = v6313;

    // 0x18226d745: add rbx, rax
    rbx = v6335;

    // 0x18226d750: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3076;

    // 0x18226d757: mov r11, qword ptr [rbp - 0x18]
    r11 = v4932;

    // 0x18226d75b: sub rbx, r11
    rbx = t119;

    // 0x18226d762: mov rax, qword ptr [rbp - 0xf0]
    rax = v2998;

    // 0x18226d769: sub rax, r11
    rax = t120;

    // 0x18226d76c: add r11, rbx
    r11 = v6368;

    // 0x18226d76f: sub rax, rbx
    rax = v6384;

    // 0x18226d776: add rax, r11
    rax = v6392;

    // 0x18226d78f: mov rax, qword ptr [rbp - 0x88]
    rax = v3881;

    // 0x18226d7ab: mov rax, qword ptr [rbp - 0x48]
    rax = v3089;

    // 0x18226d7b2: sub rax, rbx
    rax = v6466;

    // 0x18226d7c2: or rdi, rcx
    rdi = v6122;

    // 0x18226d7c9: add rbx, r11
    rbx = v6433;

    // 0x18226d7d9: add r11, rdi
    r11 = v6513;

    // 0x18226d7f6: imul rdi, qword ptr [rbp - 0x40]
    rdi = t121;

    // 0x18226d7fb: sub rdx, r9
    rdx = v6150;

    // 0x18226d808: add r11, rdx
    r11 = t122;

    // 0x18226d810: sub rdx, r11
    rdx = v6557;

    // 0x18226d81d: add rbx, rdx
    rbx = t123;

    // 0x18226d825: add rdi, qword ptr [rbp - 0x80]
    rdi = t124;

    // 0x18226d829: add rdi, r10
    rdi = v6601;

    // 0x18226d82c: add rdi, rsi
    rdi = v6609;

    // 0x18226d82f: add rdi, r8
    rdi = v6617;

    // 0x18226d832: add rdi, r9
    rdi = v6625;

    // 0x18226d835: add rdi, r11
    rdi = v6633;

    // 0x18226d838: add rdi, rbx
    rdi = v6641;

    // 0x18226d845: add rax, rdi
    rax = t125;

    // 0x18226d848: add rax, r15
    rax = t126;

    // 0x18226d852: pop rbp
    rbp = v2057;

    // 0x18221a4ea: mov rsp, r12
    rsp = v6198;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6190;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6282;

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
    rcx = v6347;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6412;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6521;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v6755;

    // 0x18005c632: mov rsi, rdx
    rsi = v6709;

    // 0x18005c635: imul rsi, r11
    rsi = t127;

    // 0x18005c639: mov rax, rsi
    rax = v6821;

    // 0x18005c63c: shr rax, 0x20
    rax = t128;

    // 0x18005c640: mov rcx, rsi
    rcx = v6821;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t129;

    // 0x18005c647: shr rax, cl
    rax = t130;

    // 0x18005c64a: xor rax, rsi
    rax = t131;

    // 0x18005c64d: imul rax, r11
    rax = t132;

    // 0x18005c651: xor rax, rdx
    rax = t133;

    // 0x18005c65e: imul rdx, rax
    rdx = t134;

    // 0x18005c66c: xor rcx, rdx
    rcx = t135;

    // 0x18005c67e: imul rax, rdx
    rax = t136;

    // 0x18005c68c: xor rsi, rax
    rsi = t137;

    // 0x18005c68f: mov r11, rcx
    r11 = v6876;

    // 0x18005c697: mov rax, r11
    rax = v6906;

    // 0x18005c69a: mul r10
    rax = t138;
    rdx = t139;

    // 0x18005c69d: div r8
    rax = t140;
    rdx = t141;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t142;
    *(uint8_t*)0x7fff001fee4e = t143;
    *(uint8_t*)0x7fff001fee4d = t144;
    *(uint8_t*)0x7fff001fee4c = t145;
    *(uint8_t*)0x7fff001fee4b = t146;
    *(uint8_t*)0x7fff001fee4a = t147;
    *(uint8_t*)0x7fff001fee49 = t148;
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
    *(uint8_t*)0x7fff001fee6f = t149;
    *(uint8_t*)0x7fff001fee6e = t150;
    *(uint8_t*)0x7fff001fee6d = t151;
    *(uint8_t*)0x7fff001fee6c = t152;
    *(uint8_t*)0x7fff001fee6b = t153;
    *(uint8_t*)0x7fff001fee6a = t154;
    *(uint8_t*)0x7fff001fee69 = t155;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t156;
    *(uint8_t*)0x7fff001fee76 = t157;
    *(uint8_t*)0x7fff001fee75 = t158;
    *(uint8_t*)0x7fff001fee74 = t159;
    *(uint8_t*)0x7fff001fee73 = t160;
    *(uint8_t*)0x7fff001fee72 = t161;
    *(uint8_t*)0x7fff001fee71 = t162;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t163;
    *(uint8_t*)0x7fff001fee7e = t164;
    *(uint8_t*)0x7fff001fee7d = t165;
    *(uint8_t*)0x7fff001fee7c = t166;
    *(uint8_t*)0x7fff001fee7b = t167;
    *(uint8_t*)0x7fff001fee7a = t168;
    *(uint8_t*)0x7fff001fee79 = t169;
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
    *(uint8_t*)0x7fff001fee97 = t170;
    *(uint8_t*)0x7fff001fee96 = t171;
    *(uint8_t*)0x7fff001fee95 = t172;
    *(uint8_t*)0x7fff001fee94 = t173;
    *(uint8_t*)0x7fff001fee93 = t174;
    *(uint8_t*)0x7fff001fee92 = t175;
    *(uint8_t*)0x7fff001fee91 = t176;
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
    *(uint8_t*)0x7fff001feeaf = t177;
    *(uint8_t*)0x7fff001feeae = t178;
    *(uint8_t*)0x7fff001feead = t179;
    *(uint8_t*)0x7fff001feeac = t180;
    *(uint8_t*)0x7fff001feeab = t181;
    *(uint8_t*)0x7fff001feeaa = t182;
    *(uint8_t*)0x7fff001feea9 = t183;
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
    *(uint8_t*)0x7fff001fef1f = t184;
    *(uint8_t*)0x7fff001fef1e = t185;
    *(uint8_t*)0x7fff001fef1d = t186;
    *(uint8_t*)0x7fff001fef1c = t187;
    *(uint8_t*)0x7fff001fef1b = t188;
    *(uint8_t*)0x7fff001fef1a = t189;
    *(uint8_t*)0x7fff001fef19 = t190;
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
    *(uint8_t*)0x7fff001fef5f = t191;
    *(uint8_t*)0x7fff001fef5e = t192;
    *(uint8_t*)0x7fff001fef5d = t193;
    *(uint8_t*)0x7fff001fef5c = t194;
    *(uint8_t*)0x7fff001fef5b = t195;
    *(uint8_t*)0x7fff001fef5a = t196;
    *(uint8_t*)0x7fff001fef59 = t197;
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
    *(uint8_t*)0x7fff001fef77 = t198;
    *(uint8_t*)0x7fff001fef76 = t199;
    *(uint8_t*)0x7fff001fef75 = t200;
    *(uint8_t*)0x7fff001fef74 = t201;
    *(uint8_t*)0x7fff001fef73 = t202;
    *(uint8_t*)0x7fff001fef72 = t203;
    *(uint8_t*)0x7fff001fef71 = t204;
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
    *(uint8_t*)0x7fff001fefa7 = t205;
    *(uint8_t*)0x7fff001fefa6 = t206;
    *(uint8_t*)0x7fff001fefa5 = t207;
    *(uint8_t*)0x7fff001fefa4 = t208;
    *(uint8_t*)0x7fff001fefa3 = t209;
    *(uint8_t*)0x7fff001fefa2 = t210;
    *(uint8_t*)0x7fff001fefa1 = t211;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t212;
    *(uint8_t*)0x7fff001fefae = t213;
    *(uint8_t*)0x7fff001fefad = t214;
    *(uint8_t*)0x7fff001fefac = t215;
    *(uint8_t*)0x7fff001fefab = t216;
    *(uint8_t*)0x7fff001fefaa = t217;
    *(uint8_t*)0x7fff001fefa9 = t218;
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
    *(uint8_t*)0x7fff001fee27 = t142;
    *(uint8_t*)0x7fff001fee26 = t143;
    *(uint8_t*)0x7fff001fee25 = t144;
    *(uint8_t*)0x7fff001fee24 = t145;
    *(uint8_t*)0x7fff001fee23 = t146;
    *(uint8_t*)0x7fff001fee22 = t147;
    *(uint8_t*)0x7fff001fee21 = t148;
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

    // 0x182224822: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822f1e14: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822f1e25: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18226cb7d: push rbp
    *(uint8_t*)0x7fff001fee37 = t198;
    *(uint8_t*)0x7fff001fee36 = t199;
    *(uint8_t*)0x7fff001fee35 = t200;
    *(uint8_t*)0x7fff001fee34 = t201;
    *(uint8_t*)0x7fff001fee33 = t202;
    *(uint8_t*)0x7fff001fee32 = t203;
    *(uint8_t*)0x7fff001fee31 = t204;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18226cbae: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa7808b0f2d4aab7c;

    // 0x18226cbb4: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2825;

    // 0x18226cbc9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xea74da1422b9b5b8;

    // 0x18226cc00: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2899;

    // 0x18226cc0b: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2919;

    // 0x18226cc26: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x46;
    *(uint8_t*)0x7fff001fed72 = 0x5c;
    *(uint8_t*)0x7fff001fed71 = 0x7f;
    *(uint64_t*)0x7fff001fed70 = v2938;

    // 0x18226cc2d: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x18226cc37: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x3e;
    *(uint8_t*)0x7fff001fed96 = 0x94;
    *(uint8_t*)0x7fff001fed95 = 0xb3;
    *(uint8_t*)0x7fff001fed94 = 0xc5;
    *(uint8_t*)0x7fff001fed93 = 0x26;
    *(uint8_t*)0x7fff001fed92 = 0x51;
    *(uint8_t*)0x7fff001fed91 = 0x16;
    *(uint64_t*)0x7fff001fed90 = v2970;

    // 0x18226cc46: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v2985;

    // 0x18226cc51: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t219;
    *(uint8_t*)0x7fff001fed46 = t220;
    *(uint8_t*)0x7fff001fed45 = t221;
    *(uint8_t*)0x7fff001fed44 = t222;
    *(uint8_t*)0x7fff001fed43 = t223;
    *(uint8_t*)0x7fff001fed42 = t224;
    *(uint8_t*)0x7fff001fed41 = t225;
    *(uint64_t*)0x7fff001fed40 = v2998;

    // 0x18226cc5c: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t226;
    *(uint8_t*)0x7fff001fed8e = t227;
    *(uint8_t*)0x7fff001fed8d = t228;
    *(uint8_t*)0x7fff001fed8c = t229;
    *(uint8_t*)0x7fff001fed8b = t230;
    *(uint8_t*)0x7fff001fed8a = t231;
    *(uint8_t*)0x7fff001fed89 = t232;
    *(uint64_t*)0x7fff001fed88 = v3011;

    // 0x18226cc67: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t233;
    *(uint8_t*)0x7fff001fee1e = t234;
    *(uint8_t*)0x7fff001fee1d = t235;
    *(uint8_t*)0x7fff001fee1c = t236;
    *(uint8_t*)0x7fff001fee1b = t237;
    *(uint8_t*)0x7fff001fee1a = t238;
    *(uint8_t*)0x7fff001fee19 = t239;
    *(uint64_t*)0x7fff001fee18 = v3024;

    // 0x18226cc6f: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t240;
    *(uint8_t*)0x7fff001fed66 = t241;
    *(uint8_t*)0x7fff001fed65 = t242;
    *(uint8_t*)0x7fff001fed64 = t243;
    *(uint8_t*)0x7fff001fed63 = t244;
    *(uint8_t*)0x7fff001fed62 = t245;
    *(uint8_t*)0x7fff001fed61 = t246;
    *(uint64_t*)0x7fff001fed60 = v3037;

    // 0x18226cc7d: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t247;
    *(uint8_t*)0x7fff001fed5e = t248;
    *(uint8_t*)0x7fff001fed5d = t249;
    *(uint8_t*)0x7fff001fed5c = t250;
    *(uint8_t*)0x7fff001fed5b = t251;
    *(uint8_t*)0x7fff001fed5a = t252;
    *(uint8_t*)0x7fff001fed59 = t253;
    *(uint64_t*)0x7fff001fed58 = v3050;

    // 0x18226cc8b: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t254;
    *(uint8_t*)0x7fff001fede6 = t255;
    *(uint8_t*)0x7fff001fede5 = t256;
    *(uint8_t*)0x7fff001fede4 = t257;
    *(uint8_t*)0x7fff001fede3 = t258;
    *(uint8_t*)0x7fff001fede2 = t259;
    *(uint8_t*)0x7fff001fede1 = t260;
    *(uint64_t*)0x7fff001fede0 = v3063;

    // 0x18226cc96: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t261;
    *(uint8_t*)0x7fff001fed56 = t262;
    *(uint8_t*)0x7fff001fed55 = t263;
    *(uint8_t*)0x7fff001fed54 = t264;
    *(uint8_t*)0x7fff001fed53 = t265;
    *(uint8_t*)0x7fff001fed52 = t266;
    *(uint8_t*)0x7fff001fed51 = t267;
    *(uint64_t*)0x7fff001fed50 = v3076;

    // 0x18226cca4: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3089;

    // 0x18226ccce: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t268;
    *(uint8_t*)0x7fff001fed6e = t269;
    *(uint8_t*)0x7fff001fed6d = t270;
    *(uint8_t*)0x7fff001fed6c = t271;
    *(uint8_t*)0x7fff001fed6b = t272;
    *(uint8_t*)0x7fff001fed6a = t273;
    *(uint8_t*)0x7fff001fed69 = t274;
    *(uint64_t*)0x7fff001fed68 = v3119;

    // 0x18226ccdc: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226ccf7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xea74da1422b9b5b7;

    // 0x18226ccfe: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3194;

    // 0x18226cd22: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x18;

    // 0x18226cd3a: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226cdbd: mov qword ptr [rax + r10], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x36;
    *(uint64_t*)0x18 = v3425;

    // 0x18226ce09: mov qword ptr [rax + r8], r10
    *(uint8_t*)0x7 = 0x3c;
    *(uint8_t*)0x6 = 0x8f;
    *(uint8_t*)0x5 = 0x66;
    *(uint8_t*)0x4 = 0xd1;
    *(uint8_t*)0x3 = 0x5f;
    *(uint8_t*)0x2 = 0x5;
    *(uint8_t*)0x1 = 0xe7;
    *(uint64_t*)0x0 = v3500;

    // 0x18226ce71: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0xb9;
    *(uint8_t*)0x7fff001feda2 = 0xa3;
    *(uint8_t*)0x7fff001feda1 = 0x80;
    *(uint64_t*)0x7fff001feda0 = v3641;

    // 0x18226ce89: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x1821d3627 = 0x0;
    *(uint8_t*)0x1821d3626 = 0x0;
    *(uint8_t*)0x1821d3625 = 0x0;
    *(uint8_t*)0x1821d3624 = 0x0;
    *(uint8_t*)0x1821d3623 = 0xb9;
    *(uint8_t*)0x1821d3622 = 0xa3;
    *(uint8_t*)0x1821d3621 = 0x80;
    *(uint64_t*)0x1821d3620 = v3664;

    // 0x18226ceeb: cmp r12, rax
    *(bytes<0>*)<sym> = 0x7190b0e8967ea348;

    // 0x18226cef4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3781;

    // 0x18226cf18: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xbd;
    *(uint64_t*)0x7fff001fedb0 = v3102;

    // 0x18226cf43: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xc4;
    *(uint8_t*)0x7fff001fedae = 0xf9;
    *(uint8_t*)0x7fff001fedad = 0xe3;
    *(uint8_t*)0x7fff001fedac = 0xf2;
    *(uint8_t*)0x7fff001fedab = 0x57;
    *(uint8_t*)0x7fff001fedaa = 0x78;
    *(uint8_t*)0x7fff001feda9 = 0x1;
    *(uint64_t*)0x7fff001feda8 = v3881;

    // 0x18226cfa6: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x4;
    *(uint8_t*)0x7fff001fedfe = 0xf2;
    *(uint8_t*)0x7fff001fedfd = 0xc9;
    *(uint8_t*)0x7fff001fedfc = 0xbb;
    *(uint8_t*)0x7fff001fedfb = 0x30;
    *(uint8_t*)0x7fff001fedfa = 0x4a;
    *(uint8_t*)0x7fff001fedf9 = 0x48;
    *(uint64_t*)0x7fff001fedf8 = v2796;

    // 0x18226cfcb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4040;

    // 0x18226d02d: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4171;

    // 0x18226d16d: cmp r15, rcx
    *(bytes<0>*)<sym> = t275;

    // 0x18226d1a5: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x1821d362f = 0x0;
    *(uint8_t*)0x1821d362e = 0x0;
    *(uint8_t*)0x1821d362d = 0x0;
    *(uint8_t*)0x1821d362c = 0x0;
    *(uint8_t*)0x1821d362b = 0x43;
    *(uint8_t*)0x1821d362a = 0x4d;
    *(uint8_t*)0x1821d3629 = 0x12;
    *(uint64_t*)0x1821d3628 = v3971;

    // 0x18226d1a9: and r15d, eax
    *(bytes<0>*)<sym> = t276;

    // 0x18226d1ac: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t277;
    *(uint8_t*)0x7fff001fedf6 = t278;
    *(uint8_t*)0x7fff001fedf5 = t279;
    *(uint8_t*)0x7fff001fedf4 = t280;
    *(uint8_t*)0x7fff001fedf3 = t281;
    *(uint8_t*)0x7fff001fedf2 = t282;
    *(uint8_t*)0x7fff001fedf1 = t283;
    *(uint64_t*)0x7fff001fedf0 = v4616;

    // 0x18226d20e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4737;

    // 0x18226d253: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4824;

    // 0x18226d29b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x745677fd3586be17;

    // 0x18226d2aa: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x3c;
    *(uint8_t*)0x7fff001fee1e = 0x8f;
    *(uint8_t*)0x7fff001fee1d = 0x66;
    *(uint8_t*)0x7fff001fee1c = 0xd1;
    *(uint8_t*)0x7fff001fee1b = 0x5f;
    *(uint8_t*)0x7fff001fee1a = 0x5;
    *(uint8_t*)0x7fff001fee19 = 0xe7;
    *(uint64_t*)0x7fff001fee18 = v4932;

    // 0x18226d2bc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4947;

    // 0x18226d2cc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4964;

    // 0x18226d2e1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4983;

    // 0x18226d3ef: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5307;

    // 0x18226d40b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5217;

    // 0x18226d440: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6565be04b2bc1067;

    // 0x18226d558: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5741;

    // 0x18226d5a5: cmp r15, rcx
    *(bytes<0>*)<sym> = t284;

    // 0x18226d5da: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5893;

    // 0x18226d6da: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t285;
    *(uint8_t*)0x7fff001fee46 = t286;
    *(uint8_t*)0x7fff001fee45 = t287;
    *(uint8_t*)0x7fff001fee44 = t288;
    *(uint8_t*)0x7fff001fee43 = t289;
    *(uint8_t*)0x7fff001fee42 = t290;
    *(uint8_t*)0x7fff001fee41 = t291;
    *(uint64_t*)0x7fff001fee40 = v6023;

    // 0x18226d6de: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t292;
    *(uint8_t*)0x7fff001fee76 = t293;
    *(uint8_t*)0x7fff001fee75 = t294;
    *(uint8_t*)0x7fff001fee74 = t295;
    *(uint8_t*)0x7fff001fee73 = t296;
    *(uint8_t*)0x7fff001fee72 = t297;
    *(uint8_t*)0x7fff001fee71 = t298;
    *(uint64_t*)0x7fff001fee70 = v6190;

    // 0x18226d712: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6282;

    // 0x18226d748: mov qword ptr [r12 + 0x160], rbx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0xb9;
    *(uint8_t*)0x7fff001fefa2 = 0xa3;
    *(uint8_t*)0x7fff001fefa1 = 0x80;
    *(uint64_t*)0x7fff001fefa0 = v6347;

    // 0x18226d779: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = 0x3c;
    *(uint8_t*)0x7fff001fefae = 0x8f;
    *(uint8_t*)0x7fff001fefad = 0x66;
    *(uint8_t*)0x7fff001fefac = 0xd1;
    *(uint8_t*)0x7fff001fefab = 0x5f;
    *(uint8_t*)0x7fff001fefaa = 0x5;
    *(uint8_t*)0x7fff001fefa9 = 0xe7;
    *(uint64_t*)0x7fff001fefa8 = v6412;

    // 0x18226d7dc: mov qword ptr [r12 + 0x188], r11
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x80;
    *(uint8_t*)0x7fff001fefca = 0xb6;
    *(uint8_t*)0x7fff001fefc9 = 0x46;
    *(uint64_t*)0x7fff001fefc8 = v6521;

    // 0x18226d7e4: mov qword ptr [r12 + 0x198], r13
    *(uint8_t*)0x7fff001fefdf = t299;
    *(uint8_t*)0x7fff001fefde = t300;
    *(uint8_t*)0x7fff001fefdd = t301;
    *(uint8_t*)0x7fff001fefdc = t302;
    *(uint8_t*)0x7fff001fefdb = t303;
    *(uint8_t*)0x7fff001fefda = t304;
    *(uint8_t*)0x7fff001fefd9 = t305;
    *(uint64_t*)0x7fff001fefd8 = v5943;

    // 0x18221a4ed: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xa4;
    *(uint64_t*)0x7fff001fee38 = 0x18221a4f2;

    // 0x18221a4fa: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xa4;
    *(uint64_t*)0x7fff001feff8 = 0x18221a4ff;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t306;
    *(uint8_t*)0x7fff001feff6 = t307;
    *(uint8_t*)0x7fff001feff5 = t308;
    *(uint8_t*)0x7fff001feff4 = t309;
    *(uint8_t*)0x7fff001feff3 = t310;
    *(uint8_t*)0x7fff001feff2 = t311;
    *(uint8_t*)0x7fff001feff1 = t312;
    *(uint64_t*)0x7fff001feff0 = v6745;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t313;
    *(uint8_t*)0x7fff001fefee = t314;
    *(uint8_t*)0x7fff001fefed = t315;
    *(uint8_t*)0x7fff001fefec = t316;
    *(uint8_t*)0x7fff001fefeb = t317;
    *(uint8_t*)0x7fff001fefea = t318;
    *(uint8_t*)0x7fff001fefe9 = t319;
    *(uint64_t*)0x7fff001fefe8 = v6735;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t320;
    *(uint8_t*)0x7fff001fefe6 = t321;
    *(uint8_t*)0x7fff001fefe5 = t322;
    *(uint8_t*)0x7fff001fefe4 = t323;
    *(uint8_t*)0x7fff001fefe3 = t324;
    *(uint8_t*)0x7fff001fefe2 = t325;
    *(uint8_t*)0x7fff001fefe1 = t326;
    *(uint64_t*)0x7fff001fefe0 = v6701;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v6757;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t327;
```
