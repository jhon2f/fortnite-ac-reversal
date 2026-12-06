# Devirtualized pseudocode — chain adll_18221d6c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221d6c2` |
| seed | `0xe612d7e2aa2c55a1` |
| insns_emulated | `1019` |
| expected_insns | `928` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 898 |
| raw mem_writes | 1236 |
| stmts after lifting | 2134 |
| constant-only writes before fold | 1385 |
| constant-only writes after fold  | 1385 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 664 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x534c342c509e204a
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2844 - v2859)
    t2 = (v2805 - v3415)
    t3 = (v3981 - v3983)
    t4 = (v3985 - v3972)
    t5 = (v3972 + v3983)
    t6 = (v3983 - v3979)
    t7 = (v4038 + v3993)
    t8 = (v4010 - v4048)
    t9 = (v4060 + v4052)
   t10 = (v4018 + v4048)
   t11 = (v4070 + v4078)
   t12 = (v5922 * v5924)
   t13 = (v5924 - v5562)
   t14 = (v5970 - v5930)
   t15 = (v5926 - v6007)
   t16 = (v6020 - v5930)
   t17 = (v6003 + v6036)
   t18 = (v6566 * v6568)
   t19 = (v6584 * v6586)
   t20 = (v6586 - v6592)
   t21 = (v6594 + v6613)
   t22 = (v6754 - v6756)
   t23 = (v6772 * v6756)
   t24 = (v6774 - v6768)
   t25 = (v6756 + v6792)
   t26 = (v6758 - v6792)
   t27 = (v6800 + v6818)
   t28 = (v6792 + v6818)
   t29 = (v6808 - v6818)
   t30 = -(v6830)
   t31 = (v6874 + v6858)
   t32 = (v6570 - v6930)
   t33 = (v6954 - v6708)
   t34 = (v6988 + v7006)
   t35 = (v6996 + v7006)
   t36 = (v6576 - v7010)
   t37 = -(v7010)
   t38 = (v7056 + v7066)
   t39 = (v6588 + v7093)
   t40 = (v7101 - v3548)
   t41 = (v7093 + v6594)
   t42 = (v7294 - v6053)
   t43 = (v7322 + v7304)
   t44 = (v7330 + v7304)
   t45 = (v7354 - v7338)
   t46 = -(v7338)
   t47 = (v7384 + v7392)
   t48 = (v7734 * v7732)
   t49 = (v7740 >> 0x20)
   t50 = (v7749 >> 0x3c)
   t51 = (v7742 >> (zext<64>(extract<7:0>(v7751)) & 0x3f))
   t52 = (v7758 ^ v7736)
   t53 = (v7765 * v7732)
   t54 = (v7772 ^ v7624)
   t55 = (v7783 * v7776)
   t56 = (v7789 ^ v7785)
   t57 = (v7776 * v7806)
   t58 = (v7812 ^ v7808)
   t59 = (v7831 * v7730)
   t60 = extract<127:64>((zext<?>(v7831) * 0x226c4062))
   t61 = extract<63:0>(bvudiv(concat(v7834, v7833), zext<?>(v7634)))
   t62 = extract<63:0>(bvurem(concat(v7834, v7833), zext<?>(v7634)))
   t63 = extract<63:56>(v2056)
   t64 = extract<55:48>(v2056)
   t65 = extract<47:40>(v2056)
   t66 = extract<39:32>(v2056)
   t67 = extract<31:24>(v2056)
   t68 = extract<23:16>(v2056)
   t69 = extract<15:8>(v2056)
   t70 = extract<63:56>(v2055)
   t71 = extract<55:48>(v2055)
   t72 = extract<47:40>(v2055)
   t73 = extract<39:32>(v2055)
   t74 = extract<31:24>(v2055)
   t75 = extract<23:16>(v2055)
   t76 = extract<15:8>(v2055)
   t77 = extract<63:56>(v2049)
   t78 = extract<55:48>(v2049)
   t79 = extract<47:40>(v2049)
   t80 = extract<39:32>(v2049)
   t81 = extract<31:24>(v2049)
   t82 = extract<23:16>(v2049)
   t83 = extract<15:8>(v2049)
   t84 = extract<63:56>(v2053)
   t85 = extract<55:48>(v2053)
   t86 = extract<47:40>(v2053)
   t87 = extract<39:32>(v2053)
   t88 = extract<31:24>(v2053)
   t89 = extract<23:16>(v2053)
   t90 = extract<15:8>(v2053)
   t91 = extract<63:56>(v2054)
   t92 = extract<55:48>(v2054)
   t93 = extract<47:40>(v2054)
   t94 = extract<39:32>(v2054)
   t95 = extract<31:24>(v2054)
   t96 = extract<23:16>(v2054)
   t97 = extract<15:8>(v2054)
   t98 = extract<63:56>(v2050)
   t99 = extract<55:48>(v2050)
  t100 = extract<47:40>(v2050)
  t101 = extract<39:32>(v2050)
  t102 = extract<31:24>(v2050)
  t103 = extract<23:16>(v2050)
  t104 = extract<15:8>(v2050)
  t105 = extract<63:56>(v2059)
  t106 = extract<55:48>(v2059)
  t107 = extract<47:40>(v2059)
  t108 = extract<39:32>(v2059)
  t109 = extract<31:24>(v2059)
  t110 = extract<23:16>(v2059)
  t111 = extract<15:8>(v2059)
  t112 = extract<63:56>(v2058)
  t113 = extract<55:48>(v2058)
  t114 = extract<47:40>(v2058)
  t115 = extract<39:32>(v2058)
  t116 = extract<31:24>(v2058)
  t117 = extract<23:16>(v2058)
  t118 = extract<15:8>(v2058)
  t119 = extract<63:56>(v2057)
  t120 = extract<55:48>(v2057)
  t121 = extract<47:40>(v2057)
  t122 = extract<39:32>(v2057)
  t123 = extract<31:24>(v2057)
  t124 = extract<23:16>(v2057)
  t125 = extract<15:8>(v2057)
  t126 = extract<63:56>(v2048)
  t127 = extract<55:48>(v2048)
  t128 = extract<47:40>(v2048)
  t129 = extract<39:32>(v2048)
  t130 = extract<31:24>(v2048)
  t131 = extract<23:16>(v2048)
  t132 = extract<15:8>(v2048)
  t133 = extract<63:56>(v2051)
  t134 = extract<55:48>(v2051)
  t135 = extract<47:40>(v2051)
  t136 = extract<39:32>(v2051)
  t137 = extract<31:24>(v2051)
  t138 = extract<23:16>(v2051)
  t139 = extract<15:8>(v2051)
  t140 = extract<63:56>(v2805)
  t141 = extract<55:48>(v2805)
  t142 = extract<47:40>(v2805)
  t143 = extract<39:32>(v2805)
  t144 = extract<31:24>(v2805)
  t145 = extract<23:16>(v2805)
  t146 = extract<15:8>(v2805)
  t147 = extract<63:56>(v2831)
  t148 = extract<55:48>(v2831)
  t149 = extract<47:40>(v2831)
  t150 = extract<39:32>(v2831)
  t151 = extract<31:24>(v2831)
  t152 = extract<23:16>(v2831)
  t153 = extract<15:8>(v2831)
  t154 = extract<63:56>(v2844)
  t155 = extract<55:48>(v2844)
  t156 = extract<47:40>(v2844)
  t157 = extract<39:32>(v2844)
  t158 = extract<31:24>(v2844)
  t159 = extract<23:16>(v2844)
  t160 = extract<15:8>(v2844)
  t161 = extract<63:56>(v2948)
  t162 = extract<55:48>(v2948)
  t163 = extract<47:40>(v2948)
  t164 = extract<39:32>(v2948)
  t165 = extract<31:24>(v2948)
  t166 = extract<23:16>(v2948)
  t167 = extract<15:8>(v2948)
  t168 = extract<63:56>(v2961)
  t169 = extract<55:48>(v2961)
  t170 = extract<47:40>(v2961)
  t171 = extract<39:32>(v2961)
  t172 = extract<31:24>(v2961)
  t173 = extract<23:16>(v2961)
  t174 = extract<15:8>(v2961)
  t175 = extract<63:56>(v2974)
  t176 = extract<55:48>(v2974)
  t177 = extract<47:40>(v2974)
  t178 = extract<39:32>(v2974)
  t179 = extract<31:24>(v2974)
  t180 = extract<23:16>(v2974)
  t181 = extract<15:8>(v2974)
  t182 = extract<63:56>(v2987)
  t183 = extract<55:48>(v2987)
  t184 = extract<47:40>(v2987)
  t185 = extract<39:32>(v2987)
  t186 = extract<31:24>(v2987)
  t187 = extract<23:16>(v2987)
  t188 = extract<15:8>(v2987)
  t189 = extract<63:56>(v3000)
  t190 = extract<55:48>(v3000)
  t191 = extract<47:40>(v3000)
  t192 = extract<39:32>(v3000)
  t193 = extract<31:24>(v3000)
  t194 = extract<23:16>(v3000)
  t195 = extract<15:8>(v3000)
  t196 = extract<63:56>(v3013)
  t197 = extract<55:48>(v3013)
  t198 = extract<47:40>(v3013)
  t199 = extract<39:32>(v3013)
  t200 = extract<31:24>(v3013)
  t201 = extract<23:16>(v3013)
  t202 = extract<15:8>(v3013)
  t203 = extract<63:56>(v5932)
  t204 = extract<55:48>(v5932)
  t205 = extract<47:40>(v5932)
  t206 = extract<39:32>(v5932)
  t207 = extract<31:24>(v5932)
  t208 = extract<23:16>(v5932)
  t209 = extract<15:8>(v5932)
  t210 = extract<63:56>(v5980)
  t211 = extract<55:48>(v5980)
  t212 = extract<47:40>(v5980)
  t213 = extract<39:32>(v5980)
  t214 = extract<31:24>(v5980)
  t215 = extract<23:16>(v5980)
  t216 = extract<15:8>(v5980)
  t217 = extract<63:56>(v6007)
  t218 = extract<55:48>(v6007)
  t219 = extract<47:40>(v6007)
  t220 = extract<39:32>(v6007)
  t221 = extract<31:24>(v6007)
  t222 = extract<23:16>(v6007)
  t223 = extract<15:8>(v6007)
  t224 = extract<63:56>(v6053)
  t225 = extract<55:48>(v6053)
  t226 = extract<47:40>(v6053)
  t227 = extract<39:32>(v6053)
  t228 = extract<31:24>(v6053)
  t229 = extract<23:16>(v6053)
  t230 = extract<15:8>(v6053)
  t231 = extract<63:56>(v6066)
  t232 = extract<55:48>(v6066)
  t233 = extract<47:40>(v6066)
  t234 = extract<39:32>(v6066)
  t235 = extract<31:24>(v6066)
  t236 = extract<23:16>(v6066)
  t237 = extract<15:8>(v6066)
  t238 = extract<63:56>(v6538)
  t239 = extract<55:48>(v6538)
  t240 = extract<47:40>(v6538)
  t241 = extract<39:32>(v6538)
  t242 = extract<31:24>(v6538)
  t243 = extract<23:16>(v6538)
  t244 = extract<15:8>(v6538)
  t245 = extract<63:56>(v6594)
  t246 = extract<55:48>(v6594)
  t247 = extract<47:40>(v6594)
  t248 = extract<39:32>(v6594)
  t249 = extract<31:24>(v6594)
  t250 = extract<23:16>(v6594)
  t251 = extract<15:8>(v6594)
  t252 = extract<63:56>(v6658)
  t253 = extract<55:48>(v6658)
  t254 = extract<47:40>(v6658)
  t255 = extract<39:32>(v6658)
  t256 = extract<31:24>(v6658)
  t257 = extract<23:16>(v6658)
  t258 = extract<15:8>(v6658)
  t259 = extract<63:56>(v6878)
  t260 = extract<55:48>(v6878)
  t261 = extract<47:40>(v6878)
  t262 = extract<39:32>(v6878)
  t263 = extract<31:24>(v6878)
  t264 = extract<23:16>(v6878)
  t265 = extract<15:8>(v6878)
  t266 = extract<63:56>(v6915)
  t267 = extract<55:48>(v6915)
  t268 = extract<47:40>(v6915)
  t269 = extract<39:32>(v6915)
  t270 = extract<31:24>(v6915)
  t271 = extract<23:16>(v6915)
  t272 = extract<15:8>(v6915)
  t273 = extract<63:56>(v7070)
  t274 = extract<55:48>(v7070)
  t275 = extract<47:40>(v7070)
  t276 = extract<39:32>(v7070)
  t277 = extract<31:24>(v7070)
  t278 = extract<23:16>(v7070)
  t279 = extract<15:8>(v7070)
  t280 = extract<63:56>(v7396)
  t281 = extract<55:48>(v7396)
  t282 = extract<47:40>(v7396)
  t283 = extract<39:32>(v7396)
  t284 = extract<31:24>(v7396)
  t285 = extract<23:16>(v7396)
  t286 = extract<15:8>(v7396)
  t287 = extract<63:56>(v7660)
  t288 = extract<55:48>(v7660)
  t289 = extract<47:40>(v7660)
  t290 = extract<39:32>(v7660)
  t291 = extract<31:24>(v7660)
  t292 = extract<23:16>(v7660)
  t293 = extract<15:8>(v7660)
  t294 = extract<63:56>(v7650)
  t295 = extract<55:48>(v7650)
  t296 = extract<47:40>(v7650)
  t297 = extract<39:32>(v7650)
  t298 = extract<31:24>(v7650)
  t299 = extract<23:16>(v7650)
  t300 = extract<15:8>(v7650)
  t301 = extract<63:56>(v7616)
  t302 = extract<55:48>(v7616)
  t303 = extract<47:40>(v7616)
  t304 = extract<39:32>(v7616)
  t305 = extract<31:24>(v7616)
  t306 = extract<23:16>(v7616)
  t307 = extract<15:8>(v7616)
  t308 = (v7672 & v7791)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18229ed0b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822839b8: mov rbp, rsp
    rbp = v2770;

    // 0x1822839c2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822839cd: mov r10, qword ptr [r12 + 8]
    r10 = v2056;

    // 0x1822839e5: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x1822839ee: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1822839fa: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x182283a09: sub rdi, r8
    rdi = t1;

    // 0x182283a4a: or r9, rcx
    r9 = v2886;

    // 0x182283a4d: imul rdi, r9
    rdi = v2861;

    // 0x182283a51: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182283a5d: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x182283a66: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x182283a6f: mov rax, qword ptr [r12 + 0x118]
    rax = v2058;

    // 0x182283a7b: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x182283a87: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x182283a93: mov rsi, qword ptr [r12 + 0x188]
    rsi = v2598;

    // 0x182283a9b: mov rax, qword ptr [r12 + 0x190]
    rax = v2652;

    // 0x182283aa3: mov r15, r8
    r15 = v2859;

    // 0x182283ab4: mov rbx, r8
    rbx = v3032;

    // 0x182283ac1: mov rdi, r8
    rdi = v3032;

    // 0x182283ad2: or rdi, r14
    rdi = v3047;

    // 0x182283ad5: mov rbx, r15
    rbx = v3030;

    // 0x182283adb: imul rbx, r11
    rbx = v3095;

    // 0x182283aea: mov r15, r8
    r15 = v3032;

    // 0x182283b03: mov r13, r15
    r13 = v3153;

    // 0x182283b0a: or r14, r13
    r14 = v3109;

    // 0x182283b39: add r8, r13
    r8 = v3224;

    // 0x182283b7c: imul r15, rcx
    r15 = v3291;

    // 0x182283b83: imul r8, rcx
    r8 = v3255;

    // 0x182283b87: mov r12, rcx
    r12 = v2886;

    // 0x182283bcc: imul rbx, rcx
    rbx = v3385;

    // 0x182283bda: sub r10, rcx
    r10 = t2;

    // 0x182283bdd: imul r10, r9
    r10 = v3417;

    // 0x182283bf2: mov r8, rcx
    r8 = v3415;

    // 0x182283bf5: mov r10, rcx
    r10 = v3415;

    // 0x182283c0b: imul rbx, r11
    rbx = v3471;

    // 0x182283c35: imul r14, r12
    r14 = v3510;

    // 0x182283c74: mov r8, rbx
    r8 = v3585;

    // 0x182283c77: imul r8, r12
    r8 = v3604;

    // 0x182283cca: imul r8, r11
    r8 = v3680;

    // 0x182283d01: imul r14, rdi
    r14 = v3738;

    // 0x182283d32: imul r15, r12
    r15 = v3777;

    // 0x182283d46: mov rbx, rsi
    rbx = v3026;

    // 0x182283d67: mov rbx, r14
    rbx = v3856;

    // 0x182283d6a: imul rbx, r11
    rbx = v3875;

    // 0x182283d8e: imul r15, r12
    r15 = v3908;

    // 0x182283da9: add rbx, r15
    rbx = v3916;

    // 0x182283dc7: mov rcx, r10
    rcx = v3451;

    // 0x182283dca: mov rbx, r10
    rbx = v3451;

    // 0x182283dcd: mov r10, qword ptr [rbp - 0x10]
    r10 = v2961;

    // 0x182283dd1: sub rbx, r10
    rbx = t3;

    // 0x182283dd4: sub rbx, r8
    rbx = t4;

    // 0x182283de7: add r8, r10
    r8 = t5;

    // 0x182283dea: sub r10, rcx
    r10 = t6;

    // 0x182283ded: imul r10, r9
    r10 = v4026;

    // 0x182283dfb: add r9, rbx
    r9 = t7;

    // 0x182283dfe: imul r9, r11
    r9 = v4040;

    // 0x182283e02: sub r14, r9
    r14 = t8;

    // 0x182283e0f: add rbx, r14
    rbx = t9;

    // 0x182283e12: add r8, r9
    r8 = t10;

    // 0x182283e15: imul rbx, r12
    rbx = v4062;

    // 0x182283e19: mov r13, r12
    r13 = v3333;

    // 0x182283e20: add r8, rbx
    r8 = t11;

    // 0x182283e23: mov rbx, rcx
    rbx = v3979;

    // 0x182283e26: mov rcx, qword ptr [r10 + rcx]
    rcx = v3407;

    // 0x182283e3c: mov r8, rax
    r8 = v3028;

    // 0x182283e73: imul r9, r11
    r9 = v4162;

    // 0x182283e87: imul r8, rdi
    r8 = v4201;

    // 0x182283e98: mov rax, r10
    rax = v4120;

    // 0x182283e9b: mov r14, r10
    r14 = v4120;

    // 0x182283e9e: xor r14, r9
    r14 = v4221;

    // 0x182283ea5: mov rcx, r14
    rcx = v4234;

    // 0x182283eac: mov r10, r14
    r10 = v4234;

    // 0x182283ec0: mov r12, rax
    r12 = v4223;

    // 0x182283ec3: xor r12, r15
    r12 = v4263;

    // 0x182283eca: mov rcx, r12
    rcx = v4274;

    // 0x182283ed1: mov rbx, r12
    rbx = v4274;

    // 0x182283f03: mov r14, rax
    r14 = v4223;

    // 0x182283f06: xor r14, r10
    r14 = v4342;

    // 0x182283f0d: mov rcx, r14
    rcx = v4353;

    // 0x182283f14: mov r12, r14
    r12 = v4353;

    // 0x182283f33: imul r8, r13
    r8 = v4403;

    // 0x182283f55: mov r12, rax
    r12 = v4223;

    // 0x182283f5f: xor r12, r14
    r12 = v4435;

    // 0x182283f66: mov rcx, r12
    rcx = v4457;

    // 0x182283f6d: mov r13, r12
    r13 = v4457;

    // 0x182283fa6: mov r12, rax
    r12 = v4223;

    // 0x182283fa9: xor r12, r15
    r12 = v4533;

    // 0x182283fb0: mov rcx, r12
    rcx = v4544;

    // 0x182283fb7: mov r13, r12
    r13 = v4544;

    // 0x182283ff8: mov r12, rsi
    r12 = v3026;

    // 0x182283ffb: xor r12, rbx
    r12 = v4627;

    // 0x182284002: mov rcx, r12
    rcx = v4638;

    // 0x182284009: mov r15, r12
    r15 = v4638;

    // 0x18228401d: mov r14, rsi
    r14 = v3026;

    // 0x182284020: xor r14, r13
    r14 = v4667;

    // 0x182284027: mov rcx, r14
    rcx = v4678;

    // 0x18228402e: mov rax, r14
    rax = v4678;

    // 0x18228404d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2857;

    // 0x18228405d: sub rbx, r9
    rbx = v4744;

    // 0x18228406a: imul rbx, rcx
    rbx = v4746;

    // 0x182284094: mov r15, rsi
    r15 = v3026;

    // 0x182284097: xor r15, r14
    r15 = v4807;

    // 0x18228409e: mov rcx, r15
    rcx = v4818;

    // 0x1822840a5: mov r13, r15
    r13 = v4818;

    // 0x1822840e8: mov r14, rsi
    r14 = v3026;

    // 0x1822840eb: xor r14, r11
    r14 = v4910;

    // 0x1822840f2: mov rcx, r14
    rcx = v4921;

    // 0x1822840f9: mov r12, r14
    r12 = v4921;

    // 0x18228413d: xor rsi, r8
    rsi = v5009;

    // 0x182284144: mov rcx, rsi
    rcx = v5018;

    // 0x18228414b: mov r10, rsi
    r10 = v5018;

    // 0x18228416d: add rbx, r9
    rbx = v4767;

    // 0x182284170: mov rax, r10
    rax = v5067;

    // 0x182284187: mov r15, r11
    r15 = v5049;

    // 0x18228418a: add r8, rbx
    r8 = v5085;

    // 0x182284197: mov r9, r12
    r9 = v4992;

    // 0x18228419a: xor r9, rsi
    r9 = v5127;

    // 0x1822841a1: mov rcx, r9
    rcx = v5138;

    // 0x1822841a8: mov rax, r9
    rax = v5138;

    // 0x1822841bc: mov r11, r12
    r11 = v4992;

    // 0x1822841bf: xor r11, r10
    r11 = v5167;

    // 0x1822841c6: mov rcx, r11
    rcx = v5178;

    // 0x1822841cd: mov rbx, r11
    rbx = v5178;

    // 0x1822841ff: mov r10, r12
    r10 = v4992;

    // 0x182284202: xor r10, r9
    r10 = v5245;

    // 0x182284209: mov rcx, r10
    rcx = v5256;

    // 0x182284210: mov r11, r10
    r11 = v5256;

    // 0x182284233: mov r11, rdx
    r11 = v4735;

    // 0x18228424d: imul r9, rdx
    r9 = v5325;

    // 0x182284251: mov r14, r9
    r14 = v5346;

    // 0x182284268: mov r9, r12
    r9 = v4992;

    // 0x18228426b: xor r9, rsi
    r9 = v5361;

    // 0x182284272: mov rcx, r9
    rcx = v5383;

    // 0x182284279: mov r10, r9
    r10 = v5383;

    // 0x1822842ab: mov rdx, rsi
    rdx = v5453;

    // 0x1822842bc: mov r9, r12
    r9 = v4992;

    // 0x1822842bf: xor r9, rdi
    r9 = v5473;

    // 0x1822842c6: mov rcx, r9
    rcx = v5484;

    // 0x1822842cd: mov rsi, r9
    rsi = v5484;

    // 0x1822842e7: mov rbx, r14
    rbx = v5350;

    // 0x1822842f8: mov r14, qword ptr [rbp - 0x40]
    r14 = v4105;

    // 0x1822842fc: mov r9, r14
    r9 = v5562;

    // 0x182284306: mov rcx, r9
    rcx = v5573;

    // 0x18228430d: mov rdi, r9
    rdi = v5573;

    // 0x182284335: mov r9, r14
    r9 = v5562;

    // 0x18228433f: mov rcx, r9
    rcx = v5634;

    // 0x182284346: mov rax, r9
    rax = v5634;

    // 0x182284364: mov r9, r14
    r9 = v5562;

    // 0x18228436e: mov rcx, r9
    rcx = v5692;

    // 0x182284375: mov r10, r9
    r10 = v5692;

    // 0x1822843ab: mov rdx, r11
    rdx = v5314;

    // 0x1822843ae: mov r11, qword ptr [rbp - 0x38]
    r11 = v3333;

    // 0x1822843bd: lea rdx, [rbx + r12]
    rdx = v5547;

    // 0x1822843d1: imul rsi, r9
    rsi = v5808;

    // 0x1822843e5: mov r9, r14
    r9 = v5562;

    // 0x1822843ef: mov rcx, r9
    rcx = v5840;

    // 0x1822843f6: mov r10, r9
    r10 = v5840;

    // 0x182284431: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3013;

    // 0x182284435: imul r10, rcx
    r10 = t12;

    // 0x182284439: mov r9, r14
    r9 = v5562;

    // 0x18228443c: sub rcx, r14
    rcx = t13;

    // 0x182284443: mov r12, qword ptr [rbp - 0x100]
    r12 = v4609;

    // 0x18228444a: mov r14, r12
    r14 = v5951;

    // 0x182284458: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2831;

    // 0x18228445c: sub rdi, r9
    rdi = t14;

    // 0x18228445f: sub rdi, r14
    rdi = v5972;

    // 0x182284466: mov rcx, rdi
    rcx = v5980;

    // 0x182284469: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4754;

    // 0x182284470: imul rcx, r13
    rcx = v5999;

    // 0x182284474: lea rdi, [r14 + rcx]
    rdi = v6003;

    // 0x18228447f: sub r10, rdi
    r10 = t15;

    // 0x182284482: sub r10, r9
    r10 = t16;

    // 0x182284485: mov rdi, r9
    rdi = v5930;

    // 0x182284493: lea r9, [rcx + r10]
    r9 = v6003;

    // 0x18228449e: add rcx, rdi
    rcx = t17;

    // 0x1822844b9: mov rcx, rdi
    rcx = v6094;

    // 0x1822844c0: mov r10, rdi
    r10 = v6094;

    // 0x1822844db: sub r10, qword ptr [rbp - 0x28]
    r10 = v6149;

    // 0x18228450a: add rcx, rax
    rcx = v6201;

    // 0x18228450d: mov rdi, rcx
    rdi = v6213;

    // 0x18228452f: add rcx, rax
    rcx = v6240;

    // 0x182284532: imul rcx, r13
    rcx = v6242;

    // 0x182284552: mov r14, r15
    r14 = v5117;

    // 0x18228455c: sub rax, rcx
    rax = v6265;

    // 0x18228456c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5333;

    // 0x182284570: imul rcx, rbx
    rcx = v6321;

    // 0x182284588: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5453;

    // 0x182284597: sub rax, rcx
    rax = v6346;

    // 0x1822845a7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5783;

    // 0x1822845ab: imul r8, rcx
    r8 = v6391;

    // 0x1822845d1: or r11, rcx
    r11 = v6399;

    // 0x1822845d8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2924;

    // 0x1822845dc: or rcx, rbx
    rcx = v6329;

    // 0x1822845e6: or rcx, qword ptr [rbp - 0x108]
    rcx = v6476;

    // 0x1822845f7: or rcx, rsi
    rcx = v6497;

    // 0x182284608: imul rax, rcx
    rax = v6522;

    // 0x182284619: imul rcx, qword ptr [rbp - 0x140]
    rcx = v2805;

    // 0x182284621: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x182284636: mov r15, qword ptr [rbp - 0x48]
    r15 = v2974;

    // 0x18228463a: imul r10, r15
    r10 = t18;

    // 0x18228463e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4223;

    // 0x182284645: sub r15, rcx
    r15 = v6568;

    // 0x182284652: mov rax, qword ptr [rbp - 0x50]
    rax = v3000;

    // 0x182284656: imul r9, rax
    r9 = t19;

    // 0x18228465a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3548;

    // 0x182284661: sub rax, rdx
    rax = t20;

    // 0x182284672: lea rdi, [rax + r8]
    rdi = t21;

    // 0x18228467a: mov r11, rbx
    r11 = v6329;

    // 0x182284680: or r11, r14
    r11 = v6623;

    // 0x182284683: or r11, r12
    r11 = v6630;

    // 0x18228469c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2987;

    // 0x1822846a0: sub rcx, rax
    rcx = v6656;

    // 0x1822846a7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4992;

    // 0x1822846ae: sub rsi, rdi
    rsi = v6679;

    // 0x1822846b5: mov rdx, rcx
    rdx = v6658;

    // 0x1822846b8: imul rdx, r13
    rdx = v6706;

    // 0x1822846c0: imul rcx, r13
    rcx = v6712;

    // 0x1822846d6: mov rsi, qword ptr [rbp - 0x170]
    rsi = v2818;

    // 0x1822846dd: mov rcx, qword ptr [rbp - 0x168]
    rcx = v2948;

    // 0x1822846e4: sub rsi, rcx
    rsi = t22;

    // 0x1822846ea: imul rbx, rsi
    rbx = v6758;

    // 0x1822846f8: imul rax, rcx
    rax = t23;

    // 0x1822846fc: sub rax, rbx
    rax = t24;

    // 0x1822846ff: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5117;

    // 0x18228470a: add rax, rbx
    rax = v6768;

    // 0x18228470d: add rcx, rax
    rcx = t25;

    // 0x182284710: sub rsi, rax
    rsi = t26;

    // 0x182284713: mov rbx, rsi
    rbx = v6808;

    // 0x182284716: imul rbx, qword ptr [rbp - 0x10]
    rbx = v6816;

    // 0x18228471b: add rcx, rbx
    rcx = t27;

    // 0x18228471e: add rax, rbx
    rax = t28;

    // 0x182284721: sub rsi, rbx
    rsi = t29;

    // 0x182284724: neg rax
    rax = t30;

    // 0x18228472c: add rcx, rax
    rcx = v6822;

    // 0x18228472f: sub rsi, rax
    rsi = v6838;

    // 0x182284732: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6866;

    // 0x182284737: add rsi, rcx
    rsi = t31;

    // 0x18228473a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x18228474c: imul rax, qword ptr [rbp - 0x78]
    rax = v6899;

    // 0x18228475e: imul rbx, qword ptr [rbp - 0x178]
    rbx = v2844;

    // 0x18228476a: lea rax, [r12 + rdx]
    rax = v6708;

    // 0x18228476e: sub r10, rax
    r10 = t32;

    // 0x182284771: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4223;

    // 0x182284778: sub r10, rsi
    r10 = v6932;

    // 0x18228477f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6658;

    // 0x182284783: sub rcx, rdx
    rcx = t33;

    // 0x182284786: sub rcx, r10
    rcx = v6956;

    // 0x182284789: add rdx, rsi
    rdx = v6708;

    // 0x18228478c: add rdx, r12
    rdx = v6972;

    // 0x18228478f: add rax, r10
    rax = v6930;

    // 0x182284792: add rdx, r10
    rdx = v6980;

    // 0x182284795: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5333;

    // 0x182284799: imul rcx, rsi
    rcx = v6964;

    // 0x18228479d: add rax, rcx
    rax = t34;

    // 0x1822847a0: add rdx, rcx
    rdx = t35;

    // 0x1822847a3: sub r15, rax
    r15 = t36;

    // 0x1822847a6: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5453;

    // 0x1822847ae: neg rax
    rax = t37;

    // 0x1822847b1: sub rax, r15
    rax = v7040;

    // 0x1822847b4: add rdx, r15
    rdx = v7018;

    // 0x1822847b7: mov r10, qword ptr [rbp - 0x18]
    r10 = v6449;

    // 0x1822847bb: imul rax, r10
    rax = v7048;

    // 0x1822847bf: add rdx, rax
    rdx = t38;

    // 0x1822847c2: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x1822847cb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6714;

    // 0x1822847d2: add r9, r8
    r9 = t39;

    // 0x1822847d5: sub r9, qword ptr [rbp - 0x90]
    r9 = t40;

    // 0x1822847dc: sub r9, rdi
    r9 = v7109;

    // 0x1822847e3: mov r15, qword ptr [rbp - 0x58]
    r15 = v6687;

    // 0x1822847ea: add r8, qword ptr [rbp - 0x50]
    r8 = t41;

    // 0x1822847ee: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3585;

    // 0x1822847f5: sub rcx, rdi
    rcx = v7147;

    // 0x1822847fb: sub r8, rdi
    r8 = v7139;

    // 0x1822847fe: add rdi, qword ptr [rbp - 0x150]
    rdi = v3612;

    // 0x182284808: mov rax, r15
    rax = v7131;

    // 0x18228480b: sub rax, r9
    rax = v7189;

    // 0x18228480e: sub r8, r9
    r8 = v7165;

    // 0x182284811: sub rcx, r9
    rcx = v7157;

    // 0x182284814: add rdi, r9
    rdi = v7125;

    // 0x18228481b: sub r8, rax
    r8 = v7199;

    // 0x18228481e: sub rcx, rax
    rcx = v7207;

    // 0x182284821: add rdi, rax
    rdi = v7223;

    // 0x182284828: sub rcx, r8
    rcx = v7235;

    // 0x18228482b: add rdi, r8
    rdi = v7251;

    // 0x18228482e: imul rcx, r10
    rcx = v7255;

    // 0x182284832: add rdi, rcx
    rdi = v7271;

    // 0x18228483d: mov rax, qword ptr [rbp - 0x68]
    rax = v5980;

    // 0x182284841: sub rax, qword ptr [rbp - 0xd8]
    rax = t42;

    // 0x182284848: imul rax, rsi
    rax = v7296;

    // 0x18228484c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6066;

    // 0x182284853: add rcx, qword ptr [rbp - 0xf0]
    rcx = v7308;

    // 0x18228485a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6007;

    // 0x182284861: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6038;

    // 0x182284868: add rdx, rdi
    rdx = v7318;

    // 0x18228486b: add rcx, rdi
    rcx = v7310;

    // 0x18228486e: add rdx, rax
    rdx = t43;

    // 0x182284871: add rcx, rax
    rcx = t44;

    // 0x182284874: mov rax, qword ptr [rbp - 0x38]
    rax = v5932;

    // 0x182284878: sub rax, rdx
    rax = t45;

    // 0x18228487f: neg rdx
    rdx = t46;

    // 0x182284882: sub rdx, rax
    rdx = v7368;

    // 0x182284885: add rcx, rax
    rcx = v7346;

    // 0x182284888: imul rdx, r10
    rdx = v7376;

    // 0x18228488c: add rcx, rdx
    rcx = t47;

    // 0x182284897: or r11, rbx
    r11 = v6637;

    // 0x18228489a: imul r11, qword ptr [rbp - 0x148]
    r11 = v3856;

    // 0x1822848a2: mov rax, qword ptr [rbp - 0x160]
    rax = v3357;

    // 0x1822848b3: mov rcx, rax
    rcx = v7436;

    // 0x1822848c3: imul rax, r10
    rax = v7448;

    // 0x1822848ce: add r11, rax
    r11 = v7456;

    // 0x1822848f9: add r14, qword ptr [rbp - 0x128]
    r14 = v3028;

    // 0x182284904: add r14, qword ptr [rbp - 0x28]
    r14 = v7524;

    // 0x18228490c: add r14, qword ptr [rbp - 0xc8]
    r14 = v7540;

    // 0x18228491a: add r14, qword ptr [rbp - 0xb8]
    r14 = v7556;

    // 0x18228493c: pop rbp
    rbp = v2057;

    // 0x18222513e: mov rsp, r12
    rsp = v7078;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6538;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6878;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6915;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7070;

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
    rcx = v7275;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7396;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7468;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7670;

    // 0x18005c632: mov rsi, rdx
    rsi = v7624;

    // 0x18005c635: imul rsi, r11
    rsi = t48;

    // 0x18005c639: mov rax, rsi
    rax = v7736;

    // 0x18005c63c: shr rax, 0x20
    rax = t49;

    // 0x18005c640: mov rcx, rsi
    rcx = v7736;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t50;

    // 0x18005c647: shr rax, cl
    rax = t51;

    // 0x18005c64a: xor rax, rsi
    rax = t52;

    // 0x18005c64d: imul rax, r11
    rax = t53;

    // 0x18005c651: xor rax, rdx
    rax = t54;

    // 0x18005c65e: imul rdx, rax
    rdx = t55;

    // 0x18005c66c: xor rcx, rdx
    rcx = t56;

    // 0x18005c67e: imul rax, rdx
    rax = t57;

    // 0x18005c68c: xor rsi, rax
    rsi = t58;

    // 0x18005c68f: mov r11, rcx
    r11 = v7791;

    // 0x18005c697: mov rax, r11
    rax = v7821;

    // 0x18005c69a: mul r10
    rax = t59;
    rdx = t60;

    // 0x18005c69d: div r8
    rax = t61;
    rdx = t62;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t63;
    *(uint8_t*)0x7fff001fee4e = t64;
    *(uint8_t*)0x7fff001fee4d = t65;
    *(uint8_t*)0x7fff001fee4c = t66;
    *(uint8_t*)0x7fff001fee4b = t67;
    *(uint8_t*)0x7fff001fee4a = t68;
    *(uint8_t*)0x7fff001fee49 = t69;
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
    *(uint8_t*)0x7fff001fee6f = t70;
    *(uint8_t*)0x7fff001fee6e = t71;
    *(uint8_t*)0x7fff001fee6d = t72;
    *(uint8_t*)0x7fff001fee6c = t73;
    *(uint8_t*)0x7fff001fee6b = t74;
    *(uint8_t*)0x7fff001fee6a = t75;
    *(uint8_t*)0x7fff001fee69 = t76;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t77;
    *(uint8_t*)0x7fff001fee76 = t78;
    *(uint8_t*)0x7fff001fee75 = t79;
    *(uint8_t*)0x7fff001fee74 = t80;
    *(uint8_t*)0x7fff001fee73 = t81;
    *(uint8_t*)0x7fff001fee72 = t82;
    *(uint8_t*)0x7fff001fee71 = t83;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t84;
    *(uint8_t*)0x7fff001fee7e = t85;
    *(uint8_t*)0x7fff001fee7d = t86;
    *(uint8_t*)0x7fff001fee7c = t87;
    *(uint8_t*)0x7fff001fee7b = t88;
    *(uint8_t*)0x7fff001fee7a = t89;
    *(uint8_t*)0x7fff001fee79 = t90;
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
    *(uint8_t*)0x7fff001fee97 = t91;
    *(uint8_t*)0x7fff001fee96 = t92;
    *(uint8_t*)0x7fff001fee95 = t93;
    *(uint8_t*)0x7fff001fee94 = t94;
    *(uint8_t*)0x7fff001fee93 = t95;
    *(uint8_t*)0x7fff001fee92 = t96;
    *(uint8_t*)0x7fff001fee91 = t97;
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
    *(uint8_t*)0x7fff001feeaf = t98;
    *(uint8_t*)0x7fff001feeae = t99;
    *(uint8_t*)0x7fff001feead = t100;
    *(uint8_t*)0x7fff001feeac = t101;
    *(uint8_t*)0x7fff001feeab = t102;
    *(uint8_t*)0x7fff001feeaa = t103;
    *(uint8_t*)0x7fff001feea9 = t104;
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
    *(uint8_t*)0x7fff001fef1f = t105;
    *(uint8_t*)0x7fff001fef1e = t106;
    *(uint8_t*)0x7fff001fef1d = t107;
    *(uint8_t*)0x7fff001fef1c = t108;
    *(uint8_t*)0x7fff001fef1b = t109;
    *(uint8_t*)0x7fff001fef1a = t110;
    *(uint8_t*)0x7fff001fef19 = t111;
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
    *(uint8_t*)0x7fff001fef5f = t112;
    *(uint8_t*)0x7fff001fef5e = t113;
    *(uint8_t*)0x7fff001fef5d = t114;
    *(uint8_t*)0x7fff001fef5c = t115;
    *(uint8_t*)0x7fff001fef5b = t116;
    *(uint8_t*)0x7fff001fef5a = t117;
    *(uint8_t*)0x7fff001fef59 = t118;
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
    *(uint8_t*)0x7fff001fef77 = t119;
    *(uint8_t*)0x7fff001fef76 = t120;
    *(uint8_t*)0x7fff001fef75 = t121;
    *(uint8_t*)0x7fff001fef74 = t122;
    *(uint8_t*)0x7fff001fef73 = t123;
    *(uint8_t*)0x7fff001fef72 = t124;
    *(uint8_t*)0x7fff001fef71 = t125;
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
    *(uint8_t*)0x7fff001fefa7 = t126;
    *(uint8_t*)0x7fff001fefa6 = t127;
    *(uint8_t*)0x7fff001fefa5 = t128;
    *(uint8_t*)0x7fff001fefa4 = t129;
    *(uint8_t*)0x7fff001fefa3 = t130;
    *(uint8_t*)0x7fff001fefa2 = t131;
    *(uint8_t*)0x7fff001fefa1 = t132;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t133;
    *(uint8_t*)0x7fff001fefae = t134;
    *(uint8_t*)0x7fff001fefad = t135;
    *(uint8_t*)0x7fff001fefac = t136;
    *(uint8_t*)0x7fff001fefab = t137;
    *(uint8_t*)0x7fff001fefaa = t138;
    *(uint8_t*)0x7fff001fefa9 = t139;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t63;
    *(uint8_t*)0x7fff001fee26 = t64;
    *(uint8_t*)0x7fff001fee25 = t65;
    *(uint8_t*)0x7fff001fee24 = t66;
    *(uint8_t*)0x7fff001fee23 = t67;
    *(uint8_t*)0x7fff001fee22 = t68;
    *(uint8_t*)0x7fff001fee21 = t69;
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

    // 0x18221d6d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18229ed1c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18229ed2d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822839b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t119;
    *(uint8_t*)0x7fff001fee36 = t120;
    *(uint8_t*)0x7fff001fee35 = t121;
    *(uint8_t*)0x7fff001fee34 = t122;
    *(uint8_t*)0x7fff001fee33 = t123;
    *(uint8_t*)0x7fff001fee32 = t124;
    *(uint8_t*)0x7fff001fee31 = t125;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822839c6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x2e;
    *(uint8_t*)0x7fff001fed9e = 0x6e;
    *(uint8_t*)0x7fff001fed9d = 0xa;
    *(uint8_t*)0x7fff001fed9c = 0x12;
    *(uint8_t*)0x7fff001fed9b = 0xd0;
    *(uint8_t*)0x7fff001fed9a = 0xab;
    *(uint8_t*)0x7fff001fed99 = 0x26;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1822839d2: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t140;
    *(uint8_t*)0x7fff001fecf6 = t141;
    *(uint8_t*)0x7fff001fecf5 = t142;
    *(uint8_t*)0x7fff001fecf4 = t143;
    *(uint8_t*)0x7fff001fecf3 = t144;
    *(uint8_t*)0x7fff001fecf2 = t145;
    *(uint8_t*)0x7fff001fecf1 = t146;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x1822839de: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v2818;

    // 0x1822839ea: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t147;
    *(uint8_t*)0x7fff001fedce = t148;
    *(uint8_t*)0x7fff001fedcd = t149;
    *(uint8_t*)0x7fff001fedcc = t150;
    *(uint8_t*)0x7fff001fedcb = t151;
    *(uint8_t*)0x7fff001fedca = t152;
    *(uint8_t*)0x7fff001fedc9 = t153;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x1822839f3: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t154;
    *(uint8_t*)0x7fff001fecbe = t155;
    *(uint8_t*)0x7fff001fecbd = t156;
    *(uint8_t*)0x7fff001fecbc = t157;
    *(uint8_t*)0x7fff001fecbb = t158;
    *(uint8_t*)0x7fff001fecba = t159;
    *(uint8_t*)0x7fff001fecb9 = t160;
    *(uint64_t*)0x7fff001fecb8 = v2844;

    // 0x182283a18: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x285cb15532b9d12;

    // 0x182283a2b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5dcb121afcceb3b4;

    // 0x182283a3f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5dcb121afcceb3b3;

    // 0x182283a46: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v2924;

    // 0x182283a56: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t161;
    *(uint8_t*)0x7fff001fecce = t162;
    *(uint8_t*)0x7fff001feccd = t163;
    *(uint8_t*)0x7fff001feccc = t164;
    *(uint8_t*)0x7fff001feccb = t165;
    *(uint8_t*)0x7fff001fecca = t166;
    *(uint8_t*)0x7fff001fecc9 = t167;
    *(uint64_t*)0x7fff001fecc8 = v2948;

    // 0x182283a62: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t168;
    *(uint8_t*)0x7fff001fee26 = t169;
    *(uint8_t*)0x7fff001fee25 = t170;
    *(uint8_t*)0x7fff001fee24 = t171;
    *(uint8_t*)0x7fff001fee23 = t172;
    *(uint8_t*)0x7fff001fee22 = t173;
    *(uint8_t*)0x7fff001fee21 = t174;
    *(uint64_t*)0x7fff001fee20 = v2961;

    // 0x182283a6b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t175;
    *(uint8_t*)0x7fff001fedee = t176;
    *(uint8_t*)0x7fff001feded = t177;
    *(uint8_t*)0x7fff001fedec = t178;
    *(uint8_t*)0x7fff001fedeb = t179;
    *(uint8_t*)0x7fff001fedea = t180;
    *(uint8_t*)0x7fff001fede9 = t181;
    *(uint64_t*)0x7fff001fede8 = v2974;

    // 0x182283a77: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t182;
    *(uint8_t*)0x7fff001fedb6 = t183;
    *(uint8_t*)0x7fff001fedb5 = t184;
    *(uint8_t*)0x7fff001fedb4 = t185;
    *(uint8_t*)0x7fff001fedb3 = t186;
    *(uint8_t*)0x7fff001fedb2 = t187;
    *(uint8_t*)0x7fff001fedb1 = t188;
    *(uint64_t*)0x7fff001fedb0 = v2987;

    // 0x182283a83: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t189;
    *(uint8_t*)0x7fff001fede6 = t190;
    *(uint8_t*)0x7fff001fede5 = t191;
    *(uint8_t*)0x7fff001fede4 = t192;
    *(uint8_t*)0x7fff001fede3 = t193;
    *(uint8_t*)0x7fff001fede2 = t194;
    *(uint8_t*)0x7fff001fede1 = t195;
    *(uint64_t*)0x7fff001fede0 = v3000;

    // 0x182283a8f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t196;
    *(uint8_t*)0x7fff001fee1e = t197;
    *(uint8_t*)0x7fff001fee1d = t198;
    *(uint8_t*)0x7fff001fee1c = t199;
    *(uint8_t*)0x7fff001fee1b = t200;
    *(uint8_t*)0x7fff001fee1a = t201;
    *(uint8_t*)0x7fff001fee19 = t202;
    *(uint64_t*)0x7fff001fee18 = v3013;

    // 0x182283ac8: cmp r14, rbx
    *(bytes<0>*)<sym> = v3047;

    // 0x182283af1: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x182283af8: cmp r14d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x182283b14: test r15d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x182283b8a: mov qword ptr [r8 + rdi], r14
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x36;
    *(uint64_t*)0x18 = v3321;

    // 0x182283ba8: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x79;
    *(uint8_t*)0x7fff001fecd6 = 0x96;
    *(uint8_t*)0x7fff001fecd5 = 0x5;
    *(uint8_t*)0x7fff001fecd4 = 0x35;
    *(uint8_t*)0x7fff001fecd3 = 0xb7;
    *(uint8_t*)0x7fff001fecd2 = 0x4f;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v3357;

    // 0x182283be1: mov qword ptr [r10 + rcx], r8
    *(uint8_t*)0x7 = 0xe3;
    *(uint8_t*)0x6 = 0xeb;
    *(uint8_t*)0x5 = 0xd8;
    *(uint8_t*)0x4 = 0x9;
    *(uint8_t*)0x3 = 0xba;
    *(uint8_t*)0x2 = 0x45;
    *(uint8_t*)0x1 = 0xce;
    *(uint64_t*)0x0 = v3407;

    // 0x182283c49: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x12;
    *(uint8_t*)0x7fff001feda6 = 0x1d;
    *(uint8_t*)0x7fff001feda5 = 0x89;
    *(uint8_t*)0x7fff001feda4 = 0xe3;
    *(uint8_t*)0x7fff001feda3 = 0x8d;
    *(uint8_t*)0x7fff001feda2 = 0x8;
    *(uint8_t*)0x7fff001feda1 = 0x92;
    *(uint64_t*)0x7fff001feda0 = v3548;

    // 0x182283c6d: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x99;
    *(uint8_t*)0x7fff001fecde = 0xae;
    *(uint8_t*)0x7fff001fecdd = 0xe8;
    *(uint8_t*)0x7fff001fecdc = 0x55;
    *(uint8_t*)0x7fff001fecdb = 0x4;
    *(uint8_t*)0x7fff001fecda = 0x9a;
    *(uint8_t*)0x7fff001fecd9 = 0x21;
    *(uint64_t*)0x7fff001fecd8 = v3585;

    // 0x182283c88: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x66;
    *(uint8_t*)0x7fff001fece6 = 0x51;
    *(uint8_t*)0x7fff001fece5 = 0x17;
    *(uint8_t*)0x7fff001fece4 = 0xab;
    *(uint8_t*)0x7fff001fece3 = 0x1d;
    *(uint8_t*)0x7fff001fece2 = 0xd2;
    *(uint8_t*)0x7fff001fece1 = 0x1f;
    *(uint64_t*)0x7fff001fece0 = v3612;

    // 0x182283c9c: mov qword ptr [rbx + rdi], r8
    *(uint8_t*)0x1821d36f7 = 0x0;
    *(uint8_t*)0x1821d36f6 = 0x0;
    *(uint8_t*)0x1821d36f5 = 0x0;
    *(uint8_t*)0x1821d36f4 = 0x0;
    *(uint8_t*)0x1821d36f3 = 0x22;
    *(uint8_t*)0x1821d36f2 = 0x6c;
    *(uint8_t*)0x1821d36f1 = 0x40;
    *(uint64_t*)0x1821d36f0 = v3631;

    // 0x182283cda: cmp rdx, r14
    *(bytes<0>*)<sym> = 0x183cdf833da76526;

    // 0x182283d28: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xbd;
    *(uint64_t*)0x7fff001fed08 = v3028;

    // 0x182283d4c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x94;
    *(uint8_t*)0x7fff001fed06 = 0xb2;
    *(uint8_t*)0x7fff001fed05 = 0xbc;
    *(uint8_t*)0x7fff001fed04 = 0xe0;
    *(uint8_t*)0x7fff001fed03 = 0xe9;
    *(uint8_t*)0x7fff001fed02 = 0x28;
    *(uint8_t*)0x7fff001fed01 = 0xc9;
    *(uint64_t*)0x7fff001fed00 = v3826;

    // 0x182283d60: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x98;
    *(uint8_t*)0x7fff001fecee = 0xb0;
    *(uint8_t*)0x7fff001feced = 0x8a;
    *(uint8_t*)0x7fff001fecec = 0x58;
    *(uint8_t*)0x7fff001feceb = 0x91;
    *(uint8_t*)0x7fff001fecea = 0xfd;
    *(uint8_t*)0x7fff001fece9 = 0x7d;
    *(uint64_t*)0x7fff001fece8 = v3856;

    // 0x182283d9f: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x67;
    *(uint8_t*)0x7fff001fecfe = 0x4f;
    *(uint8_t*)0x7fff001fecfd = 0x75;
    *(uint8_t*)0x7fff001fecfc = 0xa7;
    *(uint8_t*)0x7fff001fecfb = 0x6e;
    *(uint8_t*)0x7fff001fecfa = 0x2;
    *(uint8_t*)0x7fff001fecf9 = 0x82;
    *(uint64_t*)0x7fff001fecf8 = v3922;

    // 0x182283db6: mov qword ptr [r14 + r8], rbx
    *(uint8_t*)0x1821d36ff = 0x0;
    *(uint8_t*)0x1821d36fe = 0x0;
    *(uint8_t*)0x1821d36fd = 0x0;
    *(uint8_t*)0x1821d36fc = 0x0;
    *(uint8_t*)0x1821d36fb = 0x37;
    *(uint8_t*)0x1821d36fa = 0xa6;
    *(uint8_t*)0x1821d36f9 = 0x61;
    *(uint64_t*)0x1821d36f8 = v3949;

    // 0x182283e1c: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3333;

    // 0x182283e2a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4105;

    // 0x182283e4c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2857;

    // 0x182283f47: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x182283f58: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4223;

    // 0x182283f8e: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x182283fd5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x18c24d9471d698e;

    // 0x182283fe0: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x182283fe7: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4609;

    // 0x182284063: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4754;

    // 0x182284083: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4794;

    // 0x1822840cd: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4881;

    // 0x18228411d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x24dceecbb0704066;

    // 0x182284128: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4994;

    // 0x182284166: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x20;
    *(uint8_t*)0x7fff001fed16 = 0x7d;
    *(uint8_t*)0x7fff001fed15 = 0xab;
    *(uint8_t*)0x7fff001fed14 = 0xda;
    *(uint8_t*)0x7fff001fed13 = 0xe9;
    *(uint8_t*)0x7fff001fed12 = 0x33;
    *(uint8_t*)0x7fff001fed11 = 0x5e;
    *(uint64_t*)0x7fff001fed10 = v5067;

    // 0x182284249: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5333;

    // 0x182284264: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v4992;

    // 0x18228429a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x60977e903b6d5c6d;

    // 0x1822842ae: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5453;

    // 0x1822842ea: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v5350;

    // 0x1822843a7: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v5757;

    // 0x1822843b9: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5783;

    // 0x18228441a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf7f584ce1ea736f2;

    // 0x18228443f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t203;
    *(uint8_t*)0x7fff001fedfe = t204;
    *(uint8_t*)0x7fff001fedfd = t205;
    *(uint8_t*)0x7fff001fedfc = t206;
    *(uint8_t*)0x7fff001fedfb = t207;
    *(uint8_t*)0x7fff001fedfa = t208;
    *(uint8_t*)0x7fff001fedf9 = t209;
    *(uint64_t*)0x7fff001fedf8 = v5932;

    // 0x182284451: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5955;

    // 0x182284462: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t210;
    *(uint8_t*)0x7fff001fedce = t211;
    *(uint8_t*)0x7fff001fedcd = t212;
    *(uint8_t*)0x7fff001fedcc = t213;
    *(uint8_t*)0x7fff001fedcb = t214;
    *(uint8_t*)0x7fff001fedca = t215;
    *(uint8_t*)0x7fff001fedc9 = t216;
    *(uint64_t*)0x7fff001fedc8 = v5980;

    // 0x182284478: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t217;
    *(uint8_t*)0x7fff001fed4e = t218;
    *(uint8_t*)0x7fff001fed4d = t219;
    *(uint8_t*)0x7fff001fed4c = t220;
    *(uint8_t*)0x7fff001fed4b = t221;
    *(uint8_t*)0x7fff001fed4a = t222;
    *(uint8_t*)0x7fff001fed49 = t223;
    *(uint64_t*)0x7fff001fed48 = v6007;

    // 0x18228448c: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6038;

    // 0x182284497: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t224;
    *(uint8_t*)0x7fff001fed5e = t225;
    *(uint8_t*)0x7fff001fed5d = t226;
    *(uint8_t*)0x7fff001fed5c = t227;
    *(uint8_t*)0x7fff001fed5b = t228;
    *(uint8_t*)0x7fff001fed5a = t229;
    *(uint8_t*)0x7fff001fed59 = t230;
    *(uint64_t*)0x7fff001fed58 = v6053;

    // 0x1822844a1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t231;
    *(uint8_t*)0x7fff001fed66 = t232;
    *(uint8_t*)0x7fff001fed65 = t233;
    *(uint8_t*)0x7fff001fed64 = t234;
    *(uint8_t*)0x7fff001fed63 = t235;
    *(uint8_t*)0x7fff001fed62 = t236;
    *(uint8_t*)0x7fff001fed61 = t237;
    *(uint64_t*)0x7fff001fed60 = v6066;

    // 0x182284510: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x59;
    *(uint8_t*)0x7fff001fed86 = 0x44;
    *(uint8_t*)0x7fff001fed85 = 0x91;
    *(uint8_t*)0x7fff001fed84 = 0x9d;
    *(uint8_t*)0x7fff001fed83 = 0x2;
    *(uint8_t*)0x7fff001fed82 = 0xf1;
    *(uint8_t*)0x7fff001fed81 = 0x4e;
    *(uint64_t*)0x7fff001fed80 = v6213;

    // 0x182284536: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x98;
    *(uint8_t*)0x7fff001fedf6 = 0x1a;
    *(uint8_t*)0x7fff001fedf5 = 0x41;
    *(uint8_t*)0x7fff001fedf4 = 0x85;
    *(uint8_t*)0x7fff001fedf3 = 0x8d;
    *(uint8_t*)0x7fff001fedf2 = 0x63;
    *(uint8_t*)0x7fff001fedf1 = 0xad;
    *(uint64_t*)0x7fff001fedf0 = v6250;

    // 0x18228454e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6283;

    // 0x182284555: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5117;

    // 0x182284574: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x9c;
    *(uint8_t*)0x7fff001fee16 = 0x2c;
    *(uint8_t*)0x7fff001fee15 = 0x7;
    *(uint8_t*)0x7fff001fee14 = 0x4f;
    *(uint8_t*)0x7fff001fee13 = 0xd5;
    *(uint8_t*)0x7fff001fee12 = 0xd5;
    *(uint8_t*)0x7fff001fee11 = 0x20;
    *(uint64_t*)0x7fff001fee10 = v6331;

    // 0x182284590: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6366;

    // 0x1822845af: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x78;
    *(uint8_t*)0x7fff001fed76 = 0x16;
    *(uint8_t*)0x7fff001fed75 = 0x94;
    *(uint8_t*)0x7fff001fed74 = 0x2c;
    *(uint8_t*)0x7fff001fed73 = 0x99;
    *(uint8_t*)0x7fff001fed72 = 0x43;
    *(uint8_t*)0x7fff001fed71 = 0xc;
    *(uint64_t*)0x7fff001fed70 = v6401;

    // 0x1822845ca: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6434;

    // 0x1822845d4: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6449;

    // 0x1822845fa: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6504;

    // 0x182284625: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = 0x59;
    *(uint8_t*)0x7fff001fee46 = 0x44;
    *(uint8_t*)0x7fff001fee45 = 0x91;
    *(uint8_t*)0x7fff001fee44 = 0x9d;
    *(uint8_t*)0x7fff001fee43 = 0x2;
    *(uint8_t*)0x7fff001fee42 = 0xf1;
    *(uint8_t*)0x7fff001fee41 = 0x4e;
    *(uint64_t*)0x7fff001fee40 = v6221;

    // 0x182284628: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
    *(uint64_t*)0x7fff001fee48 = v6538;

    // 0x182284664: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t245;
    *(uint8_t*)0x7fff001fede6 = t246;
    *(uint8_t*)0x7fff001fede5 = t247;
    *(uint8_t*)0x7fff001fede4 = t248;
    *(uint8_t*)0x7fff001fede3 = t249;
    *(uint8_t*)0x7fff001fede2 = t250;
    *(uint8_t*)0x7fff001fede1 = t251;
    *(uint64_t*)0x7fff001fede0 = v6594;

    // 0x1822846a3: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t252;
    *(uint8_t*)0x7fff001fedb6 = t253;
    *(uint8_t*)0x7fff001fedb5 = t254;
    *(uint8_t*)0x7fff001fedb4 = t255;
    *(uint8_t*)0x7fff001fedb3 = t256;
    *(uint8_t*)0x7fff001fedb2 = t257;
    *(uint8_t*)0x7fff001fedb1 = t258;
    *(uint64_t*)0x7fff001fedb0 = v6658;

    // 0x1822846b1: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xed;
    *(uint8_t*)0x7fff001fedde = 0xe2;
    *(uint8_t*)0x7fff001feddd = 0x76;
    *(uint8_t*)0x7fff001feddc = 0x1c;
    *(uint8_t*)0x7fff001feddb = 0x72;
    *(uint8_t*)0x7fff001fedda = 0xf7;
    *(uint8_t*)0x7fff001fedd9 = 0x6d;
    *(uint64_t*)0x7fff001fedd8 = v6687;

    // 0x1822846c4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x99;
    *(uint8_t*)0x7fff001fedee = 0xae;
    *(uint8_t*)0x7fff001feded = 0xe8;
    *(uint8_t*)0x7fff001fedec = 0x54;
    *(uint8_t*)0x7fff001fedeb = 0xe2;
    *(uint8_t*)0x7fff001fedea = 0x2d;
    *(uint8_t*)0x7fff001fede9 = 0xe0;
    *(uint64_t*)0x7fff001fede8 = v6714;

    // 0x18228473e: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t259;
    *(uint8_t*)0x7fff001fee76 = t260;
    *(uint8_t*)0x7fff001fee75 = t261;
    *(uint8_t*)0x7fff001fee74 = t262;
    *(uint8_t*)0x7fff001fee73 = t263;
    *(uint8_t*)0x7fff001fee72 = t264;
    *(uint8_t*)0x7fff001fee71 = t265;
    *(uint64_t*)0x7fff001fee70 = v6878;

    // 0x182284766: mov qword ptr [rcx + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t266;
    *(uint8_t*)0x7fff001fee96 = t267;
    *(uint8_t*)0x7fff001fee95 = t268;
    *(uint8_t*)0x7fff001fee94 = t269;
    *(uint8_t*)0x7fff001fee93 = t270;
    *(uint8_t*)0x7fff001fee92 = t271;
    *(uint8_t*)0x7fff001fee91 = t272;
    *(uint64_t*)0x7fff001fee90 = v6915;

    // 0x1822847c6: mov qword ptr [r12 + 0x68], rdx
    *(uint8_t*)0x7fff001feeaf = t273;
    *(uint8_t*)0x7fff001feeae = t274;
    *(uint8_t*)0x7fff001feead = t275;
    *(uint8_t*)0x7fff001feeac = t276;
    *(uint8_t*)0x7fff001feeab = t277;
    *(uint8_t*)0x7fff001feeaa = t278;
    *(uint8_t*)0x7fff001feea9 = t279;
    *(uint64_t*)0x7fff001feea8 = v7070;

    // 0x182284835: mov qword ptr [r12 + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x22;
    *(uint8_t*)0x7fff001fefa2 = 0x6c;
    *(uint8_t*)0x7fff001fefa1 = 0x40;
    *(uint64_t*)0x7fff001fefa0 = v7275;

    // 0x18228488f: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t280;
    *(uint8_t*)0x7fff001fefae = t281;
    *(uint8_t*)0x7fff001fefad = t282;
    *(uint8_t*)0x7fff001fefac = t283;
    *(uint8_t*)0x7fff001fefab = t284;
    *(uint8_t*)0x7fff001fefaa = t285;
    *(uint8_t*)0x7fff001fefa9 = t286;
    *(uint64_t*)0x7fff001fefa8 = v7396;

    // 0x1822848d1: mov qword ptr [r12 + 0x188], r11
    *(uint8_t*)0x7fff001fefcf = 0xe3;
    *(uint8_t*)0x7fff001fefce = 0xeb;
    *(uint8_t*)0x7fff001fefcd = 0xd8;
    *(uint8_t*)0x7fff001fefcc = 0x9;
    *(uint8_t*)0x7fff001fefcb = 0xba;
    *(uint8_t*)0x7fff001fefca = 0x45;
    *(uint8_t*)0x7fff001fefc9 = 0xce;
    *(uint64_t*)0x7fff001fefc8 = v7468;

    // 0x1822848f1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x21;
    *(uint8_t*)0x7fff001fefde = 0xdc;
    *(uint8_t*)0x7fff001fefdd = 0xea;
    *(uint8_t*)0x7fff001fefdc = 0x5c;
    *(uint8_t*)0x7fff001fefdb = 0x7c;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0xbe;
    *(uint64_t*)0x7fff001fefd8 = v7497;

    // 0x182225141: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x51;
    *(uint64_t*)0x7fff001fee38 = 0x182225146;

    // 0x18222514e: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x51;
    *(uint64_t*)0x7fff001feff8 = 0x182225153;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t287;
    *(uint8_t*)0x7fff001feff6 = t288;
    *(uint8_t*)0x7fff001feff5 = t289;
    *(uint8_t*)0x7fff001feff4 = t290;
    *(uint8_t*)0x7fff001feff3 = t291;
    *(uint8_t*)0x7fff001feff2 = t292;
    *(uint8_t*)0x7fff001feff1 = t293;
    *(uint64_t*)0x7fff001feff0 = v7660;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t294;
    *(uint8_t*)0x7fff001fefee = t295;
    *(uint8_t*)0x7fff001fefed = t296;
    *(uint8_t*)0x7fff001fefec = t297;
    *(uint8_t*)0x7fff001fefeb = t298;
    *(uint8_t*)0x7fff001fefea = t299;
    *(uint8_t*)0x7fff001fefe9 = t300;
    *(uint64_t*)0x7fff001fefe8 = v7650;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t301;
    *(uint8_t*)0x7fff001fefe6 = t302;
    *(uint8_t*)0x7fff001fefe5 = t303;
    *(uint8_t*)0x7fff001fefe4 = t304;
    *(uint8_t*)0x7fff001fefe3 = t305;
    *(uint8_t*)0x7fff001fefe2 = t306;
    *(uint8_t*)0x7fff001fefe1 = t307;
    *(uint64_t*)0x7fff001fefe0 = v7616;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7672;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t308;
```
