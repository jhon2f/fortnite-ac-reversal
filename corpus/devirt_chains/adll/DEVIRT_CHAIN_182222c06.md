# Devirtualized pseudocode — chain adll_182222c06

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182222c06` |
| seed | `0x42703da4f84d7717` |
| insns_emulated | `1028` |
| expected_insns | `937` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 920 |
| raw mem_writes | 1103 |
| stmts after lifting | 2023 |
| constant-only writes before fold | 1286 |
| constant-only writes after fold  | 1286 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 674 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x14dfc57cd38e163f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2917 + v2059)
    t2 = (v2924 - v4041)
    t3 = (v4058 + v4048)
    t4 = (v4642 + v2831)
    t5 = (v4736 ^ v4732)
    t6 = (v4738 * v4732)
    t7 = (v4749 >> 0x3c)
    t8 = (v4758 >> 0x20)
    t9 = (v4760 >> (zext<64>(extract<7:0>(v4751)) & 0x3f))
   t10 = (v4767 ^ v4745)
   t11 = (v4786 * v4732)
   t12 = (v4799 ^ v4797)
   t13 = (v4801 * v4797)
   t14 = (v4812 >> 0x3c)
   t15 = (v4821 >> 0x20)
   t16 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t17 = (v4830 ^ v4808)
   t18 = (v4837 * v4797)
   t19 = (v4844 ^ v4793)
   t20 = (v4857 ^ v4855)
   t21 = (v4859 * v4855)
   t22 = (v4870 >> 0x3c)
   t23 = (v4879 >> 0x20)
   t24 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
   t25 = (v4895 + v4848)
   t26 = (v4888 ^ v4866)
   t27 = (v4905 * v4855)
   t28 = (v4912 ^ v4793)
   t29 = (v4923 ^ v4916)
   t30 = concat(0x0, ((v4937 == 0) ? 0x1 : 0x0))
   t31 = (v4950 ^ v4948)
   t32 = (v4952 * v4948)
   t33 = (v4963 >> 0x3c)
   t34 = (v4972 >> 0x20)
   t35 = (v4974 >> (zext<64>(extract<7:0>(v4965)) & 0x3f))
   t36 = (v4981 ^ v4959)
   t37 = (v5001 * v4948)
   t38 = (v5008 ^ v4793)
   t39 = (v5019 ^ v5012)
   t40 = concat(0x0, ((v5033 == 0) ? 0x1 : 0x0))
   t41 = (v5028 | v4932)
   t42 = concat(0x0, ((v5056 == 1) ? 0x1 : 0x0))
   t43 = (v4734 ^ v5060)
   t44 = (v5062 * v5060)
   t45 = (v5073 >> 0x3c)
   t46 = (v5082 >> 0x20)
   t47 = (v5084 >> (zext<64>(extract<7:0>(v5075)) & 0x3f))
   t48 = (v5091 ^ v5069)
   t49 = (v5111 * v5060)
   t50 = (v5118 ^ v4793)
   t51 = concat(0x0, ((v5144 == 0) ? 0x1 : 0x0))
   t52 = concat(0x0, ((v5144 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5159)
   t54 = (v4897 * v5167)
   t55 = (v5417 - v5389)
   t56 = (v5635 - v5627)
   t57 = (v5645 + v5637)
   t58 = (v5943 - v5659)
   t59 = (v6044 - v5659)
   t60 = (v6067 + v6059)
   t61 = (v6291 - v6283)
   t62 = (v6495 - v5659)
   t63 = (v6529 + v6521)
   t64 = (v6283 + v2790)
   t65 = (v6555 + v6547)
   t66 = (v6599 - v2818)
   t67 = zext<?>(v6644)
   t68 = zext<?>(v6647)
   t69 = zext<?>(v6657)
   t70 = zext<?>(v6667)
   t71 = zext<?>(v6684)
   t72 = (v6703 * v6705)
   t73 = (v6711 + v6707)
   t74 = (v6744 + v6736)
   t75 = (v6779 + v6771)
   t76 = (v6814 + v6806)
   t77 = (v6848 - v4056)
   t78 = (v6858 + v6850)
   t79 = (v6868 * v6860)
   t80 = (v6876 - v6872)
   t81 = (v6929 * v6870)
   t82 = (v6931 * v6921)
   t83 = (v6902 + v6937)
   t84 = (v6949 - v6941)
   t85 = (v6959 + v6951)
   t86 = (v6921 - v6973)
   t87 = (v6860 - v6892)
   t88 = (v7005 - v6941)
   t89 = (v7031 + v7023)
   t90 = (v7041 - v6892)
   t91 = (v7101 * v7094)
   t92 = (v7103 + v2818)
   t93 = -(v7141)
   t94 = (v7145 * v7094)
   t95 = (v7153 + v7141)
   t96 = (v7204 + v7196)
   t97 = (v7226 + v7218)
   t98 = (v7251 - v6892)
   t99 = (v6892 + v4210)
  t100 = (v7330 - v7328)
  t101 = (v7332 * v7094)
  t102 = (v7340 + v7328)
  t103 = (v7363 - v6941)
  t104 = (v7399 + v7397)
  t105 = (v7437 + v7429)
  t106 = (v6933 + v2911)
  t107 = (v7561 + v7553)
  t108 = (v7563 + v6571)
  t109 = (v7725 * v7723)
  t110 = (v7731 >> 0x20)
  t111 = (v7740 >> 0x3c)
  t112 = (v7733 >> (zext<64>(extract<7:0>(v7742)) & 0x3f))
  t113 = (v7749 ^ v7727)
  t114 = (v7756 * v7723)
  t115 = (v7763 ^ v7615)
  t116 = (v7774 * v7767)
  t117 = (v7780 ^ v7776)
  t118 = (v7767 * v7797)
  t119 = (v7803 ^ v7799)
  t120 = (v7822 * v7721)
  t121 = extract<127:64>((zext<?>(v7822) * zext<?>(v7721)))
  t122 = extract<63:0>(bvudiv(concat(v7825, v7824), zext<?>(v7625)))
  t123 = extract<63:0>(bvurem(concat(v7825, v7824), zext<?>(v7625)))
  t124 = extract<63:56>(v2056)
  t125 = extract<55:48>(v2056)
  t126 = extract<47:40>(v2056)
  t127 = extract<39:32>(v2056)
  t128 = extract<31:24>(v2056)
  t129 = extract<23:16>(v2056)
  t130 = extract<15:8>(v2056)
  t131 = extract<63:56>(v2055)
  t132 = extract<55:48>(v2055)
  t133 = extract<47:40>(v2055)
  t134 = extract<39:32>(v2055)
  t135 = extract<31:24>(v2055)
  t136 = extract<23:16>(v2055)
  t137 = extract<15:8>(v2055)
  t138 = extract<63:56>(v2049)
  t139 = extract<55:48>(v2049)
  t140 = extract<47:40>(v2049)
  t141 = extract<39:32>(v2049)
  t142 = extract<31:24>(v2049)
  t143 = extract<23:16>(v2049)
  t144 = extract<15:8>(v2049)
  t145 = extract<63:56>(v2053)
  t146 = extract<55:48>(v2053)
  t147 = extract<47:40>(v2053)
  t148 = extract<39:32>(v2053)
  t149 = extract<31:24>(v2053)
  t150 = extract<23:16>(v2053)
  t151 = extract<15:8>(v2053)
  t152 = extract<63:56>(v2054)
  t153 = extract<55:48>(v2054)
  t154 = extract<47:40>(v2054)
  t155 = extract<39:32>(v2054)
  t156 = extract<31:24>(v2054)
  t157 = extract<23:16>(v2054)
  t158 = extract<15:8>(v2054)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2059)
  t167 = extract<55:48>(v2059)
  t168 = extract<47:40>(v2059)
  t169 = extract<39:32>(v2059)
  t170 = extract<31:24>(v2059)
  t171 = extract<23:16>(v2059)
  t172 = extract<15:8>(v2059)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2057)
  t181 = extract<55:48>(v2057)
  t182 = extract<47:40>(v2057)
  t183 = extract<39:32>(v2057)
  t184 = extract<31:24>(v2057)
  t185 = extract<23:16>(v2057)
  t186 = extract<15:8>(v2057)
  t187 = extract<63:56>(v2048)
  t188 = extract<55:48>(v2048)
  t189 = extract<47:40>(v2048)
  t190 = extract<39:32>(v2048)
  t191 = extract<31:24>(v2048)
  t192 = extract<23:16>(v2048)
  t193 = extract<15:8>(v2048)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2818)
  t202 = extract<55:48>(v2818)
  t203 = extract<47:40>(v2818)
  t204 = extract<39:32>(v2818)
  t205 = extract<31:24>(v2818)
  t206 = extract<23:16>(v2818)
  t207 = extract<15:8>(v2818)
  t208 = extract<63:56>(v2831)
  t209 = extract<55:48>(v2831)
  t210 = extract<47:40>(v2831)
  t211 = extract<39:32>(v2831)
  t212 = extract<31:24>(v2831)
  t213 = extract<23:16>(v2831)
  t214 = extract<15:8>(v2831)
  t215 = extract<63:56>(v2846)
  t216 = extract<55:48>(v2846)
  t217 = extract<47:40>(v2846)
  t218 = extract<39:32>(v2846)
  t219 = extract<31:24>(v2846)
  t220 = extract<23:16>(v2846)
  t221 = extract<15:8>(v2846)
  t222 = extract<63:56>(v2859)
  t223 = extract<55:48>(v2859)
  t224 = extract<47:40>(v2859)
  t225 = extract<39:32>(v2859)
  t226 = extract<31:24>(v2859)
  t227 = extract<23:16>(v2859)
  t228 = extract<15:8>(v2859)
  t229 = extract<63:56>(v2872)
  t230 = extract<55:48>(v2872)
  t231 = extract<47:40>(v2872)
  t232 = extract<39:32>(v2872)
  t233 = extract<31:24>(v2872)
  t234 = extract<23:16>(v2872)
  t235 = extract<15:8>(v2872)
  t236 = extract<63:56>(v2885)
  t237 = extract<55:48>(v2885)
  t238 = extract<47:40>(v2885)
  t239 = extract<39:32>(v2885)
  t240 = extract<31:24>(v2885)
  t241 = extract<23:16>(v2885)
  t242 = extract<15:8>(v2885)
  t243 = extract<63:56>(v4060)
  t244 = extract<55:48>(v4060)
  t245 = extract<47:40>(v4060)
  t246 = extract<39:32>(v4060)
  t247 = extract<31:24>(v4060)
  t248 = extract<23:16>(v4060)
  t249 = extract<15:8>(v4060)
  t250 = extract<31:0>(v4939)
  t251 = extract<31:0>(v5035)
  t252 = (v5122 - v5129)
  t253 = extract<31:0>(v5146)
  t254 = (extract<31:0>(v5157) & extract<31:0>(v5058))
  t255 = extract<63:56>(v5160)
  t256 = extract<55:48>(v5160)
  t257 = extract<47:40>(v5160)
  t258 = extract<39:32>(v5160)
  t259 = extract<31:24>(v5159)
  t260 = extract<23:16>(v5159)
  t261 = extract<15:8>(v5159)
  t262 = extract<63:56>(v6571)
  t263 = extract<55:48>(v6571)
  t264 = extract<47:40>(v6571)
  t265 = extract<39:32>(v6571)
  t266 = extract<31:24>(v6571)
  t267 = extract<23:16>(v6571)
  t268 = extract<15:8>(v6571)
  t269 = extract<63:56>(v6601)
  t270 = extract<55:48>(v6601)
  t271 = extract<47:40>(v6601)
  t272 = extract<39:32>(v6601)
  t273 = extract<31:24>(v6601)
  t274 = extract<23:16>(v6601)
  t275 = extract<15:8>(v6601)
  t276 = (v6644 | extract<31:0>(v5035))
  t277 = (v6647 | v6657)
  t278 = (0x1 & v6667)
  t279 = extract<63:56>(v6685)
  t280 = extract<55:48>(v6685)
  t281 = extract<47:40>(v6685)
  t282 = extract<39:32>(v6685)
  t283 = extract<31:24>(v6684)
  t284 = extract<23:16>(v6684)
  t285 = extract<15:8>(v6684)
  t286 = extract<63:56>(v7117)
  t287 = extract<55:48>(v7117)
  t288 = extract<47:40>(v7117)
  t289 = extract<39:32>(v7117)
  t290 = extract<31:24>(v7117)
  t291 = extract<23:16>(v7117)
  t292 = extract<15:8>(v7117)
  t293 = extract<63:56>(v7107)
  t294 = extract<55:48>(v7107)
  t295 = extract<47:40>(v7107)
  t296 = extract<39:32>(v7107)
  t297 = extract<31:24>(v7107)
  t298 = extract<23:16>(v7107)
  t299 = extract<15:8>(v7107)
  t300 = extract<63:56>(v7157)
  t301 = extract<55:48>(v7157)
  t302 = extract<47:40>(v7157)
  t303 = extract<39:32>(v7157)
  t304 = extract<31:24>(v7157)
  t305 = extract<23:16>(v7157)
  t306 = extract<15:8>(v7157)
  t307 = extract<63:56>(v7307)
  t308 = extract<55:48>(v7307)
  t309 = extract<47:40>(v7307)
  t310 = extract<39:32>(v7307)
  t311 = extract<31:24>(v7307)
  t312 = extract<23:16>(v7307)
  t313 = extract<15:8>(v7307)
  t314 = extract<63:56>(v7344)
  t315 = extract<55:48>(v7344)
  t316 = extract<47:40>(v7344)
  t317 = extract<39:32>(v7344)
  t318 = extract<31:24>(v7344)
  t319 = extract<23:16>(v7344)
  t320 = extract<15:8>(v7344)
  t321 = extract<63:56>(v7447)
  t322 = extract<55:48>(v7447)
  t323 = extract<47:40>(v7447)
  t324 = extract<39:32>(v7447)
  t325 = extract<31:24>(v7447)
  t326 = extract<23:16>(v7447)
  t327 = extract<15:8>(v7447)
  t328 = extract<63:56>(v7651)
  t329 = extract<55:48>(v7651)
  t330 = extract<47:40>(v7651)
  t331 = extract<39:32>(v7651)
  t332 = extract<31:24>(v7651)
  t333 = extract<23:16>(v7651)
  t334 = extract<15:8>(v7651)
  t335 = extract<63:56>(v7641)
  t336 = extract<55:48>(v7641)
  t337 = extract<47:40>(v7641)
  t338 = extract<39:32>(v7641)
  t339 = extract<31:24>(v7641)
  t340 = extract<23:16>(v7641)
  t341 = extract<15:8>(v7641)
  t342 = extract<63:56>(v7607)
  t343 = extract<55:48>(v7607)
  t344 = extract<47:40>(v7607)
  t345 = extract<39:32>(v7607)
  t346 = extract<31:24>(v7607)
  t347 = extract<23:16>(v7607)
  t348 = extract<15:8>(v7607)
  t349 = (v7663 & v7782)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182253f7c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18223dac7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18223dad0: mov r8, qword ptr [r12 + 8]
    r8 = v2056;

    // 0x18223dadf: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18223dae9: mov r13, qword ptr [r12 + 0x38]
    r13 = v2053;

    // 0x18223daf3: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x18223daf8: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x18223db05: mov rcx, qword ptr [r12 + 0x130]
    rcx = v2057;

    // 0x18223db12: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x18223db22: mov rcx, qword ptr [r12 + 0x168]
    rcx = v2051;

    // 0x18223db32: mov rcx, qword ptr [r12 + 0x188]
    rcx = v2598;

    // 0x18223db42: mov r14, qword ptr [r12 + 0x190]
    r14 = v2652;

    // 0x18223db4a: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x18223db5f: add rcx, qword ptr [r12 + 0xd8]
    rcx = t1;

    // 0x18223db7e: mov r10, r11
    r10 = v2932;

    // 0x18223db98: or r9, r10
    r9 = v2949;

    // 0x18223db9b: mov rsi, r11
    rsi = v2932;

    // 0x18223dbbd: or rdx, rsi
    rdx = v3038;

    // 0x18223dbf7: mov rsi, r11
    rsi = v2932;

    // 0x18223dc09: or rsi, r10
    rsi = v3098;

    // 0x18223dc13: add rsi, rdx
    rsi = v3054;

    // 0x18223dc2a: mov rbp, r10
    rbp = v3181;

    // 0x18223dc37: mov r10, r11
    r10 = v2932;

    // 0x18223dc4a: mov rdx, r10
    rdx = v3220;

    // 0x18223dc51: or r15, rdx
    r15 = v3187;

    // 0x18223dc54: mov rdx, r11
    rdx = v2932;

    // 0x18223dc88: or rdx, r12
    rdx = v3297;

    // 0x18223dc8b: mov r15, r11
    r15 = v2932;

    // 0x18223dcab: btr rdx, 0x3f
    rdx = v3318;

    // 0x18223dcb3: add rdx, r10
    rdx = v3359;

    // 0x18223dcd3: mov r10, r11
    r10 = v2932;

    // 0x18223dce5: mov r15, r10
    r15 = v3441;

    // 0x18223dcec: or rax, r15
    rax = v3408;

    // 0x18223dcef: mov r15, r11
    r15 = v2932;

    // 0x18223dd1e: add r10, rax
    r10 = v3509;

    // 0x18223dd21: lea rax, [rsi + rdx]
    rax = v3156;

    // 0x18223dd25: sub r10, rdx
    r10 = v3524;

    // 0x18223dd56: add rdx, rsi
    rdx = v3544;

    // 0x18223dd8a: sub rsi, rbx
    rsi = v3630;

    // 0x18223dd9d: add rdx, rbx
    rdx = v3656;

    // 0x18223ddb1: add rsi, r15
    rsi = v3674;

    // 0x18223ddf2: add rax, rdx
    rax = v3711;

    // 0x18223de2e: sub rdx, rsi
    rdx = v3819;

    // 0x18223de3e: add rsi, rax
    rsi = v3760;

    // 0x18223de52: add rax, r10
    rax = v3855;

    // 0x18223de86: add r8, rax
    r8 = v3888;

    // 0x18223deba: sub rax, rdx
    rax = v3974;

    // 0x18223ded5: add r8, rdx
    r8 = v4000;

    // 0x18223dedc: add r8, rsi
    r8 = v4019;

    // 0x18223deec: sub rcx, rax
    rcx = t2;

    // 0x18223deef: mov r10, rax
    r10 = v4041;

    // 0x18223defc: add rax, rcx
    rax = t3;

    // 0x18223deff: mov rsi, rax
    rsi = v4060;

    // 0x18223df27: mov rdx, rcx
    rdx = v4100;

    // 0x18223df3f: mov rbx, r10
    rbx = v4056;

    // 0x18223df5f: mov r10, rsi
    r10 = v4068;

    // 0x18223df66: mov rax, rdx
    rax = v4108;

    // 0x18223df69: sub rax, r10
    rax = v4178;

    // 0x18223df70: sub rcx, r10
    rcx = v4153;

    // 0x18223df73: sub rcx, rax
    rcx = v4192;

    // 0x18223df8b: add r10, rdx
    r10 = v4210;

    // 0x18223df8e: add r10, rax
    r10 = v4229;

    // 0x18223df95: add r10, rcx
    r10 = v4237;

    // 0x18223dfc6: add rbx, rax
    rbx = v4259;

    // 0x18223dffa: sub rax, rcx
    rax = v4345;

    // 0x18223e00d: add rbx, rcx
    rbx = v4371;

    // 0x18223e014: add rbx, rdx
    rbx = v4379;

    // 0x18223e045: mov rsi, r9
    rsi = v3092;

    // 0x18223e04d: add rax, rcx
    rax = v4401;

    // 0x18223e08e: sub rcx, rdx
    rcx = v4522;

    // 0x18223e09e: add rdx, rax
    rdx = v4452;

    // 0x18223e0b2: mov r14, r12
    r14 = v3406;

    // 0x18223e0b9: add r9, r15
    r9 = v4558;

    // 0x18223e0f2: add r15, rax
    r15 = v4593;

    // 0x18223e126: sub rax, rcx
    rax = v4690;

    // 0x18223e136: add r15, r13
    r15 = t4;

    // 0x18223e139: add r15, rcx
    r15 = v4716;

    // 0x18223e146: mov rsi, qword ptr [rsp + 8]
    rsi = v2859;

    // 0x18223e14b: mov rbp, rsi
    rbp = v4734;

    // 0x18223e14e: xor rbp, r12
    rbp = t5;

    // 0x18223e151: imul rbp, r12
    rbp = t6;

    // 0x18223e155: mov rcx, rbp
    rcx = v4745;

    // 0x18223e158: shr rcx, 0x3c
    rcx = t7;

    // 0x18223e15c: mov rax, rbp
    rax = v4745;

    // 0x18223e15f: shr rax, 0x20
    rax = t8;

    // 0x18223e163: shr rax, cl
    rax = t9;

    // 0x18223e16a: add r15, rdx
    r15 = v4724;

    // 0x18223e16d: xor rax, rbp
    rax = t10;

    // 0x18223e170: imul rax, r12
    rax = t11;

    // 0x18223e17e: mov r12, rsi
    r12 = v4734;

    // 0x18223e181: xor r12, rdx
    r12 = t12;

    // 0x18223e184: imul r12, rdx
    r12 = t13;

    // 0x18223e188: mov rcx, r12
    rcx = v4808;

    // 0x18223e18b: shr rcx, 0x3c
    rcx = t14;

    // 0x18223e18f: mov rbp, r12
    rbp = v4808;

    // 0x18223e192: shr rbp, 0x20
    rbp = t15;

    // 0x18223e196: shr rbp, cl
    rbp = t16;

    // 0x18223e199: xor rbp, r12
    rbp = t17;

    // 0x18223e19c: imul rbp, rdx
    rbp = t18;

    // 0x18223e1a0: xor rbp, rax
    rbp = t19;

    // 0x18223e1ad: mov r13, rsi
    r13 = v4734;

    // 0x18223e1b0: xor r13, r12
    r13 = t20;

    // 0x18223e1b3: imul r13, r12
    r13 = t21;

    // 0x18223e1b7: mov rcx, r13
    rcx = v4866;

    // 0x18223e1ba: shr rcx, 0x3c
    rcx = t22;

    // 0x18223e1be: mov r14, r13
    r14 = v4866;

    // 0x18223e1c1: shr r14, 0x20
    r14 = t23;

    // 0x18223e1c5: shr r14, cl
    r14 = t24;

    // 0x18223e1d2: add rdx, rbp
    rdx = t25;

    // 0x18223e1d5: xor r14, r13
    r14 = t26;

    // 0x18223e1d8: imul r14, r12
    r14 = t27;

    // 0x18223e1dc: xor r14, rax
    r14 = t28;

    // 0x18223e1eb: xor r12, r14
    r12 = t29;

    // 0x18223e1ee: setne cl
    rcx = t30;

    // 0x18223e1ff: mov r13, rsi
    r13 = v4734;

    // 0x18223e202: xor r13, r14
    r13 = t31;

    // 0x18223e205: imul r13, r14
    r13 = t32;

    // 0x18223e209: mov rcx, r13
    rcx = v4959;

    // 0x18223e20c: shr rcx, 0x3c
    rcx = t33;

    // 0x18223e210: mov rbp, r13
    rbp = v4959;

    // 0x18223e213: shr rbp, 0x20
    rbp = t34;

    // 0x18223e217: shr rbp, cl
    rbp = t35;

    // 0x18223e228: xor rbp, r13
    rbp = t36;

    // 0x18223e22b: imul rbp, r14
    rbp = t37;

    // 0x18223e22f: xor rbp, rax
    rbp = t38;

    // 0x18223e23e: xor rcx, rbp
    rcx = t39;

    // 0x18223e241: setne dil
    rdi = t40;

    // 0x18223e24c: or rcx, r12
    rcx = t41;

    // 0x18223e24f: sete r8b
    r8 = t42;

    // 0x18223e25d: xor rsi, r10
    rsi = t43;

    // 0x18223e260: imul rsi, r10
    rsi = t44;

    // 0x18223e264: mov rcx, rsi
    rcx = v5069;

    // 0x18223e267: shr rcx, 0x3c
    rcx = t45;

    // 0x18223e26b: mov r14, rsi
    r14 = v5069;

    // 0x18223e26e: shr r14, 0x20
    r14 = t46;

    // 0x18223e272: shr r14, cl
    r14 = t47;

    // 0x18223e283: xor r14, rsi
    r14 = t48;

    // 0x18223e286: imul r14, r10
    r14 = t49;

    // 0x18223e28a: xor r14, rax
    r14 = t50;

    // 0x18223e29c: setne cl
    rcx = t51;

    // 0x18223e2a8: sete al
    rax = t52;

    // 0x18223e2ab: and eax, r8d
    rax = t53;

    // 0x18223e2ae: mov rdi, rax
    rdi = v5160;

    // 0x18223e2c3: mov r8, r11
    r8 = v2932;

    // 0x18223e2c6: xor r8, rax
    r8 = v5180;

    // 0x18223e2cd: mov rcx, r8
    rcx = v5191;

    // 0x18223e2d4: mov rsi, r8
    rsi = v5191;

    // 0x18223e2eb: mov r10, r11
    r10 = v2932;

    // 0x18223e2ee: xor r10, r8
    r10 = v5227;

    // 0x18223e2f5: mov rcx, r10
    rcx = v5238;

    // 0x18223e2fc: mov rbx, r10
    rbx = v5238;

    // 0x18223e31e: mov r8, r11
    r8 = v2932;

    // 0x18223e321: xor r8, rax
    r8 = v5289;

    // 0x18223e328: mov rcx, r8
    rcx = v5300;

    // 0x18223e32f: mov r10, r8
    r10 = v5300;

    // 0x18223e346: mov r9, rcx
    r9 = v5331;

    // 0x18223e36a: imul rdx, rdi
    rdx = t54;

    // 0x18223e36e: mov r12, qword ptr [rsp + 0x80]
    r12 = v2913;

    // 0x18223e379: mov rdi, qword ptr [rsp + 0x40]
    rdi = v3092;

    // 0x18223e392: sub rax, rdx
    rax = t55;

    // 0x18223e399: mov rcx, r9
    rcx = v5338;

    // 0x18223e3ac: mov r10, r11
    r10 = v2932;

    // 0x18223e3af: xor r10, r8
    r10 = v5442;

    // 0x18223e3b6: mov rcx, r10
    rcx = v5453;

    // 0x18223e3bd: mov r14, r10
    r14 = v5453;

    // 0x18223e3ce: mov rcx, rdi
    rcx = v5397;

    // 0x18223e3f1: mov rbx, rdi
    rbx = v5536;

    // 0x18223e402: xor r11, r9
    r11 = v5542;

    // 0x18223e409: mov rcx, r11
    rcx = v5551;

    // 0x18223e410: mov rdi, r11
    rdi = v5551;

    // 0x18223e431: add rax, rdx
    rax = v5389;

    // 0x18223e434: mov rcx, rdi
    rcx = v5609;

    // 0x18223e437: sub rcx, rax
    rcx = t56;

    // 0x18223e444: add r10, rcx
    r10 = t57;

    // 0x18223e44b: add r10, rax
    r10 = v5627;

    // 0x18223e458: mov r8, qword ptr [rsp + 0x10]
    r8 = v2805;

    // 0x18223e45d: mov rsi, r8
    rsi = v5669;

    // 0x18223e467: mov rcx, rsi
    rcx = v5680;

    // 0x18223e46e: mov rax, rsi
    rax = v5680;

    // 0x18223e475: shr rax, cl
    rax = v5695;

    // 0x18223e485: mov rdi, r8
    rdi = v5669;

    // 0x18223e488: mov r9, r8
    r9 = v5669;

    // 0x18223e492: mov rcx, rdi
    rcx = v5729;

    // 0x18223e499: mov r8, rdi
    r8 = v5729;

    // 0x18223e4bb: mov rsi, r9
    rsi = v5720;

    // 0x18223e4c5: mov rcx, rsi
    rcx = v5791;

    // 0x18223e4cc: mov rdi, rsi
    rdi = v5791;

    // 0x18223e507: mov rdi, r9
    rdi = v5720;

    // 0x18223e511: mov rcx, rdi
    rcx = v5874;

    // 0x18223e518: mov r8, rdi
    r8 = v5874;

    // 0x18223e539: mov rdi, qword ptr [rsp + 0x28]
    rdi = v3183;

    // 0x18223e540: mov r11, r12
    r11 = v5393;

    // 0x18223e550: sub r8, r10
    r8 = t58;

    // 0x18223e577: mov rsi, r9
    rsi = v5720;

    // 0x18223e581: mov rcx, rsi
    rcx = v6004;

    // 0x18223e588: mov rdi, rsi
    rdi = v6004;

    // 0x18223e59c: sub rdi, r10
    rdi = t59;

    // 0x18223e59f: sub rdi, r8
    rdi = v6051;

    // 0x18223e5ac: add r14, rdi
    r14 = t60;

    // 0x18223e5af: mov rax, qword ptr [rsp + 0x30]
    rax = v2831;

    // 0x18223e5b4: mov r13, qword ptr [rax]
    r13 = v3867;

    // 0x18223e5c1: mov rsi, r13
    rsi = v6079;

    // 0x18223e5cb: mov rcx, rsi
    rcx = v6092;

    // 0x18223e5d2: mov rax, rsi
    rax = v6092;

    // 0x18223e5e9: mov rdi, r13
    rdi = v6079;

    // 0x18223e5f3: mov rcx, rdi
    rcx = v6139;

    // 0x18223e5fa: mov r9, rdi
    r9 = v6139;

    // 0x18223e61c: mov rsi, r13
    rsi = v6079;

    // 0x18223e626: mov rcx, rsi
    rcx = v6201;

    // 0x18223e62d: mov rdi, rsi
    rdi = v6201;

    // 0x18223e662: mov r12, qword ptr [rsp]
    r12 = v3406;

    // 0x18223e66d: add rdi, r10
    rdi = v5659;

    // 0x18223e67a: sub rdx, rdi
    rdx = t61;

    // 0x18223e69e: mov r12, r13
    r12 = v6079;

    // 0x18223e6ad: mov rcx, r13
    rcx = v6356;

    // 0x18223e6b4: mov rbp, r13
    rbp = v6356;

    // 0x18223e6f0: mov r13, r12
    r13 = v6336;

    // 0x18223e6fa: mov rcx, r13
    rcx = v6437;

    // 0x18223e701: mov r12, r13
    r12 = v6437;

    // 0x18223e71d: mov rax, r12
    rax = v6477;

    // 0x18223e720: sub rax, r10
    rax = t62;

    // 0x18223e723: sub rax, r8
    rax = v6497;

    // 0x18223e726: sub rax, r14
    rax = v6505;

    // 0x18223e729: sub rax, rdx
    rax = v6513;

    // 0x18223e736: add rcx, rax
    rcx = t63;

    // 0x18223e739: add rdi, qword ptr [rsp + 0x78]
    rdi = t64;

    // 0x18223e73e: add rdi, rdx
    rdi = v6539;

    // 0x18223e74b: add rax, rdi
    rax = t65;

    // 0x18223e752: mov r13, r9
    r13 = v6419;

    // 0x18223e755: add rax, rcx
    rax = v6557;

    // 0x18223e75c: mov rax, qword ptr [rsp + 0x90]
    rax = v5518;

    // 0x18223e769: mov rcx, qword ptr [rsp + 0x10]
    rcx = v2805;

    // 0x18223e76e: sub rcx, qword ptr [rsp + 0x70]
    rcx = t66;

    // 0x18223e793: mov ecx, dword ptr [rsp + 0x50]
    rcx = t67;

    // 0x18223e797: or ecx, dword ptr [rsp + 0x48]
    rcx = t68;

    // 0x18223e79b: mov rdi, qword ptr [rsp + 0x98]
    rdi = v5399;

    // 0x18223e7a3: mov edx, dword ptr [rsp + 0x38]
    rdx = t69;

    // 0x18223e7a7: or edx, edi
    rdx = t69;

    // 0x18223e7a9: or ecx, edx
    rcx = t70;

    // 0x18223e7b2: and eax, ecx
    rax = t71;

    // 0x18223e7c3: mov rdx, qword ptr [rsp + 0xa8]
    rdx = v5160;

    // 0x18223e7cb: imul rax, rdx
    rax = t72;

    // 0x18223e7d9: add rcx, rax
    rcx = t73;

    // 0x18223e7e5: sub rax, rcx
    rax = v6707;

    // 0x18223e7f2: add rcx, rax
    rcx = t74;

    // 0x18223e7f5: mov r12, qword ptr [rsp + 0x40]
    r12 = v5580;

    // 0x18223e803: sub rax, rcx
    rax = v6736;

    // 0x18223e810: add rcx, rax
    rcx = t75;

    // 0x18223e813: mov rsi, qword ptr [rsp + 0xa0]
    rsi = v5953;

    // 0x18223e824: sub rax, rcx
    rax = v6771;

    // 0x18223e831: add rbp, rax
    rbp = t76;

    // 0x18223e83d: mov rcx, rbx
    rcx = v5986;

    // 0x18223e840: or rcx, rsi
    rcx = v6789;

    // 0x18223e843: mov rsi, qword ptr [rsp + 0xf0]
    rsi = v2872;

    // 0x18223e84b: sub rsi, qword ptr [rsp + 0xb8]
    rsi = t77;

    // 0x18223e85d: add r9, rsi
    r9 = t78;

    // 0x18223e860: mov rsi, rdx
    rsi = v6705;

    // 0x18223e863: mov r8, rdx
    r8 = v6705;

    // 0x18223e866: imul rsi, r9
    rsi = t79;

    // 0x18223e86a: mov rdx, qword ptr [rsp + 0xc0]
    rdx = v4060;

    // 0x18223e872: sub rdx, rsi
    rdx = t80;

    // 0x18223e879: mov r14, rdi
    r14 = v6655;

    // 0x18223e87c: add rdx, rsi
    rdx = v6872;

    // 0x18223e88c: mov rdi, qword ptr [rsp + 0xf8]
    rdi = v2898;

    // 0x18223e8ae: mov rdi, r8
    rdi = v6870;

    // 0x18223e8b1: imul r10, r8
    r10 = t81;

    // 0x18223e8b5: imul rdi, r11
    rdi = t82;

    // 0x18223e8b9: add r15, rdi
    r15 = t83;

    // 0x18223e8bc: mov rbx, qword ptr [rsp + 0xe0]
    rbx = v3720;

    // 0x18223e8c4: sub rbx, r15
    rbx = t84;

    // 0x18223e8d1: add r8, rbx
    r8 = t85;

    // 0x18223e8d8: add rdi, r8
    rdi = v6937;

    // 0x18223e8db: sub r11, rdi
    r11 = t86;

    // 0x18223e8de: sub r9, rdx
    r9 = t87;

    // 0x18223e8e9: mov rsi, qword ptr [rsp + 0xb0]
    rsi = v4462;

    // 0x18223e8f1: sub rsi, r15
    rsi = t88;

    // 0x18223e8f4: sub rsi, r8
    rsi = v7007;

    // 0x18223e8f7: sub rsi, r11
    rsi = v7015;

    // 0x18223e904: add r12, rsi
    r12 = t89;

    // 0x18223e907: mov rsi, qword ptr [rsp + 0x60]
    rsi = v4100;

    // 0x18223e90c: sub rsi, rdx
    rsi = t90;

    // 0x18223e90f: sub rsi, r9
    rsi = v7043;

    // 0x18223e91f: mov rsi, qword ptr [rsp + 0x28]
    rsi = v6301;

    // 0x18223e924: or rcx, rsi
    rcx = v7078;

    // 0x18223e927: or rcx, r13
    rcx = v6569;

    // 0x18223e92a: or rcx, qword ptr [rsp + 0x58]
    rcx = v6685;

    // 0x18223e92f: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6601;

    // 0x18223e934: imul rbx, rcx
    rbx = t91;

    // 0x18223e938: add rbx, qword ptr [rsp + 0x70]
    rbx = t92;

    // 0x18223e93d: mov r14, qword ptr [rsp + 0x68]
    r14 = v2673;

    // 0x18223e942: mov rdi, qword ptr [rsp]
    rdi = v6571;

    // 0x18223e94d: mov rbx, qword ptr [rsp + 0x100]
    rbx = v2846;

    // 0x18223e955: mov rdi, qword ptr [rsp + 0x20]
    rdi = v6629;

    // 0x18223e95a: sub rdi, rbx
    rdi = t93;

    // 0x18223e95d: imul rdi, rcx
    rdi = t94;

    // 0x18223e961: add rdi, rbx
    rdi = t95;

    // 0x18223e968: mov rdi, qword ptr [rsp + 0x88]
    rdi = v6477;

    // 0x18223e982: sub rax, rbp
    rax = v6806;

    // 0x18223e98f: add rdi, rax
    rdi = t96;

    // 0x18223e996: sub rax, rdi
    rax = v7196;

    // 0x18223e9a3: add r14, rax
    r14 = t97;

    // 0x18223e9ae: or r13, rsi
    r13 = v7078;

    // 0x18223e9b1: mov rax, qword ptr [rsp + 0xd8]
    rax = v4153;

    // 0x18223e9b9: sub rax, rdx
    rax = t98;

    // 0x18223e9bc: add rdx, qword ptr [rsp + 0xd0]
    rdx = t99;

    // 0x18223e9c4: sub rax, r9
    rax = v7253;

    // 0x18223e9c7: add rdx, r9
    rdx = v7261;

    // 0x18223e9ca: mov r9, qword ptr [rsp + 0x60]
    r9 = v7059;

    // 0x18223e9cf: sub rax, r9
    rax = v7269;

    // 0x18223e9d2: add rdx, r9
    rdx = v7277;

    // 0x18223e9d9: add rdx, rax
    rdx = v7295;

    // 0x18223e9dc: mov r9, qword ptr [rsp + 0x68]
    r9 = v2673;

    // 0x18223e9e8: mov rdx, qword ptr [rsp + 0x108]
    rdx = v2885;

    // 0x18223e9f0: mov rax, qword ptr [rsp + 0x30]
    rax = v6079;

    // 0x18223e9f5: sub rax, rdx
    rax = t100;

    // 0x18223e9f8: imul rax, rcx
    rax = t101;

    // 0x18223e9fc: add rax, rdx
    rax = t102;

    // 0x18223ea06: mov rcx, qword ptr [rsp + 0xe8]
    rcx = v3801;

    // 0x18223ea0e: sub rcx, r15
    rcx = t103;

    // 0x18223ea11: sub rcx, r8
    rcx = v7365;

    // 0x18223ea14: sub rcx, r11
    rcx = v7373;

    // 0x18223ea17: sub rcx, r12
    rcx = v7381;

    // 0x18223ea1a: mov rdx, rcx
    rdx = v7389;

    // 0x18223ea27: add rcx, rdx
    rcx = t104;

    // 0x18223ea2e: add r8, r15
    r8 = v6941;

    // 0x18223ea31: add r8, r11
    r8 = v7413;

    // 0x18223ea34: add r8, r12
    r8 = v7421;

    // 0x18223ea41: add rax, r8
    rax = t105;

    // 0x18223ea44: add rax, rcx
    rax = v7439;

    // 0x18223ea4e: mov rdx, qword ptr [rsp + 8]
    rdx = v5609;

    // 0x18223ea65: add rax, rbx
    rax = v7478;

    // 0x18223ea6f: add r10, qword ptr [rsp + 0xc8]
    r10 = t106;

    // 0x18223ea77: add r10, qword ptr [rsp + 0x50]
    r10 = v7505;

    // 0x18223ea7c: add r10, qword ptr [rsp + 0x48]
    r10 = v7513;

    // 0x18223ea81: add r10, qword ptr [rsp + 0x38]
    r10 = v7521;

    // 0x18223ea86: add r10, qword ptr [rsp + 0x18]
    r10 = v7529;

    // 0x18223ea8b: add r10, rdi
    r10 = v7537;

    // 0x18223ea8e: add r10, r14
    r10 = v7545;

    // 0x18223ea9b: add rax, r10
    rax = t107;

    // 0x18223ea9e: add rax, qword ptr [rsp]
    rax = t108;

    // 0x18223eaa2: mov r12, r9
    r12 = v7315;

    // 0x18223eaac: pop rbp
    rbp = v2057;

    // 0x18221f7d0: mov rsp, r12
    rsp = v7579;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7107;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7157;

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
    rcx = v7307;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7344;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7447;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7661;

    // 0x18005c632: mov rsi, rdx
    rsi = v7615;

    // 0x18005c635: imul rsi, r11
    rsi = t109;

    // 0x18005c639: mov rax, rsi
    rax = v7727;

    // 0x18005c63c: shr rax, 0x20
    rax = t110;

    // 0x18005c640: mov rcx, rsi
    rcx = v7727;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t111;

    // 0x18005c647: shr rax, cl
    rax = t112;

    // 0x18005c64a: xor rax, rsi
    rax = t113;

    // 0x18005c64d: imul rax, r11
    rax = t114;

    // 0x18005c651: xor rax, rdx
    rax = t115;

    // 0x18005c65e: imul rdx, rax
    rdx = t116;

    // 0x18005c66c: xor rcx, rdx
    rcx = t117;

    // 0x18005c67e: imul rax, rdx
    rax = t118;

    // 0x18005c68c: xor rsi, rax
    rsi = t119;

    // 0x18005c68f: mov r11, rcx
    r11 = v7782;

    // 0x18005c697: mov rax, r11
    rax = v7812;

    // 0x18005c69a: mul r10
    rax = t120;
    rdx = t121;

    // 0x18005c69d: div r8
    rax = t122;
    rdx = t123;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t124;
    *(uint8_t*)0x7fff001fee4e = t125;
    *(uint8_t*)0x7fff001fee4d = t126;
    *(uint8_t*)0x7fff001fee4c = t127;
    *(uint8_t*)0x7fff001fee4b = t128;
    *(uint8_t*)0x7fff001fee4a = t129;
    *(uint8_t*)0x7fff001fee49 = t130;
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
    *(uint8_t*)0x7fff001fee6f = t131;
    *(uint8_t*)0x7fff001fee6e = t132;
    *(uint8_t*)0x7fff001fee6d = t133;
    *(uint8_t*)0x7fff001fee6c = t134;
    *(uint8_t*)0x7fff001fee6b = t135;
    *(uint8_t*)0x7fff001fee6a = t136;
    *(uint8_t*)0x7fff001fee69 = t137;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t138;
    *(uint8_t*)0x7fff001fee76 = t139;
    *(uint8_t*)0x7fff001fee75 = t140;
    *(uint8_t*)0x7fff001fee74 = t141;
    *(uint8_t*)0x7fff001fee73 = t142;
    *(uint8_t*)0x7fff001fee72 = t143;
    *(uint8_t*)0x7fff001fee71 = t144;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t145;
    *(uint8_t*)0x7fff001fee7e = t146;
    *(uint8_t*)0x7fff001fee7d = t147;
    *(uint8_t*)0x7fff001fee7c = t148;
    *(uint8_t*)0x7fff001fee7b = t149;
    *(uint8_t*)0x7fff001fee7a = t150;
    *(uint8_t*)0x7fff001fee79 = t151;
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
    *(uint8_t*)0x7fff001fee97 = t152;
    *(uint8_t*)0x7fff001fee96 = t153;
    *(uint8_t*)0x7fff001fee95 = t154;
    *(uint8_t*)0x7fff001fee94 = t155;
    *(uint8_t*)0x7fff001fee93 = t156;
    *(uint8_t*)0x7fff001fee92 = t157;
    *(uint8_t*)0x7fff001fee91 = t158;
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
    *(uint8_t*)0x7fff001feeaf = t159;
    *(uint8_t*)0x7fff001feeae = t160;
    *(uint8_t*)0x7fff001feead = t161;
    *(uint8_t*)0x7fff001feeac = t162;
    *(uint8_t*)0x7fff001feeab = t163;
    *(uint8_t*)0x7fff001feeaa = t164;
    *(uint8_t*)0x7fff001feea9 = t165;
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
    *(uint8_t*)0x7fff001fef1f = t166;
    *(uint8_t*)0x7fff001fef1e = t167;
    *(uint8_t*)0x7fff001fef1d = t168;
    *(uint8_t*)0x7fff001fef1c = t169;
    *(uint8_t*)0x7fff001fef1b = t170;
    *(uint8_t*)0x7fff001fef1a = t171;
    *(uint8_t*)0x7fff001fef19 = t172;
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
    *(uint8_t*)0x7fff001fef5f = t173;
    *(uint8_t*)0x7fff001fef5e = t174;
    *(uint8_t*)0x7fff001fef5d = t175;
    *(uint8_t*)0x7fff001fef5c = t176;
    *(uint8_t*)0x7fff001fef5b = t177;
    *(uint8_t*)0x7fff001fef5a = t178;
    *(uint8_t*)0x7fff001fef59 = t179;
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
    *(uint8_t*)0x7fff001fef77 = t180;
    *(uint8_t*)0x7fff001fef76 = t181;
    *(uint8_t*)0x7fff001fef75 = t182;
    *(uint8_t*)0x7fff001fef74 = t183;
    *(uint8_t*)0x7fff001fef73 = t184;
    *(uint8_t*)0x7fff001fef72 = t185;
    *(uint8_t*)0x7fff001fef71 = t186;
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
    *(uint8_t*)0x7fff001fefa7 = t187;
    *(uint8_t*)0x7fff001fefa6 = t188;
    *(uint8_t*)0x7fff001fefa5 = t189;
    *(uint8_t*)0x7fff001fefa4 = t190;
    *(uint8_t*)0x7fff001fefa3 = t191;
    *(uint8_t*)0x7fff001fefa2 = t192;
    *(uint8_t*)0x7fff001fefa1 = t193;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t194;
    *(uint8_t*)0x7fff001fefae = t195;
    *(uint8_t*)0x7fff001fefad = t196;
    *(uint8_t*)0x7fff001fefac = t197;
    *(uint8_t*)0x7fff001fefab = t198;
    *(uint8_t*)0x7fff001fefaa = t199;
    *(uint8_t*)0x7fff001fefa9 = t200;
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
    *(uint8_t*)0x7fff001fee27 = t124;
    *(uint8_t*)0x7fff001fee26 = t125;
    *(uint8_t*)0x7fff001fee25 = t126;
    *(uint8_t*)0x7fff001fee24 = t127;
    *(uint8_t*)0x7fff001fee23 = t128;
    *(uint8_t*)0x7fff001fee22 = t129;
    *(uint8_t*)0x7fff001fee21 = t130;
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

    // 0x182222c1d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182253f8d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182253f9e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18223dabf: push rbp
    *(uint8_t*)0x7fff001fee37 = t180;
    *(uint8_t*)0x7fff001fee36 = t181;
    *(uint8_t*)0x7fff001fee35 = t182;
    *(uint8_t*)0x7fff001fee34 = t183;
    *(uint8_t*)0x7fff001fee33 = t184;
    *(uint8_t*)0x7fff001fee32 = t185;
    *(uint8_t*)0x7fff001fee31 = t186;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18223dacb: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fed9f = 0x11;
    *(uint8_t*)0x7fff001fed9e = 0xb3;
    *(uint8_t*)0x7fff001fed9d = 0xd6;
    *(uint8_t*)0x7fff001fed9c = 0x59;
    *(uint8_t*)0x7fff001fed9b = 0x3f;
    *(uint8_t*)0x7fff001fed9a = 0x42;
    *(uint8_t*)0x7fff001fed99 = 0xd0;
    *(uint64_t*)0x7fff001fed98 = v2790;

    // 0x18223dada: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x18223dae4: mov qword ptr [rsp + 0x70], rax
    *(uint8_t*)0x7fff001fed97 = t201;
    *(uint8_t*)0x7fff001fed96 = t202;
    *(uint8_t*)0x7fff001fed95 = t203;
    *(uint8_t*)0x7fff001fed94 = t204;
    *(uint8_t*)0x7fff001fed93 = t205;
    *(uint8_t*)0x7fff001fed92 = t206;
    *(uint8_t*)0x7fff001fed91 = t207;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x18223daee: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fed57 = t208;
    *(uint8_t*)0x7fff001fed56 = t209;
    *(uint8_t*)0x7fff001fed55 = t210;
    *(uint8_t*)0x7fff001fed54 = t211;
    *(uint8_t*)0x7fff001fed53 = t212;
    *(uint8_t*)0x7fff001fed52 = t213;
    *(uint8_t*)0x7fff001fed51 = t214;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x18223dafd: mov qword ptr [rsp + 0x100], rcx
    *(uint8_t*)0x7fff001fee27 = t215;
    *(uint8_t*)0x7fff001fee26 = t216;
    *(uint8_t*)0x7fff001fee25 = t217;
    *(uint8_t*)0x7fff001fee24 = t218;
    *(uint8_t*)0x7fff001fee23 = t219;
    *(uint8_t*)0x7fff001fee22 = t220;
    *(uint8_t*)0x7fff001fee21 = t221;
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x18223db0d: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed2f = t222;
    *(uint8_t*)0x7fff001fed2e = t223;
    *(uint8_t*)0x7fff001fed2d = t224;
    *(uint8_t*)0x7fff001fed2c = t225;
    *(uint8_t*)0x7fff001fed2b = t226;
    *(uint8_t*)0x7fff001fed2a = t227;
    *(uint8_t*)0x7fff001fed29 = t228;
    *(uint64_t*)0x7fff001fed28 = v2859;

    // 0x18223db1a: mov qword ptr [rsp + 0xf0], rcx
    *(uint8_t*)0x7fff001fee17 = t229;
    *(uint8_t*)0x7fff001fee16 = t230;
    *(uint8_t*)0x7fff001fee15 = t231;
    *(uint8_t*)0x7fff001fee14 = t232;
    *(uint8_t*)0x7fff001fee13 = t233;
    *(uint8_t*)0x7fff001fee12 = t234;
    *(uint8_t*)0x7fff001fee11 = t235;
    *(uint64_t*)0x7fff001fee10 = v2872;

    // 0x18223db2a: mov qword ptr [rsp + 0x108], rcx
    *(uint8_t*)0x7fff001fee2f = t236;
    *(uint8_t*)0x7fff001fee2e = t237;
    *(uint8_t*)0x7fff001fee2d = t238;
    *(uint8_t*)0x7fff001fee2c = t239;
    *(uint8_t*)0x7fff001fee2b = t240;
    *(uint8_t*)0x7fff001fee2a = t241;
    *(uint8_t*)0x7fff001fee29 = t242;
    *(uint64_t*)0x7fff001fee28 = v2885;

    // 0x18223db3a: mov qword ptr [rsp + 0xf8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x18223db8a: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x18;

    // 0x18223dba2: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223dbca: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xe0d7640a1652da2d;

    // 0x18223dbdf: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xe0d7640a1652da2e;

    // 0x18223dbfe: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223dc23: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xafc3fdddedf74346;

    // 0x18223dc40: cmp r15d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223dc5b: mov qword ptr [rsp + 0x68], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x18223dc63: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223dc92: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223dcc7: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x95f0b01f5ce29b62;

    // 0x18223dcdc: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223dcf6: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223ddb8: mov qword ptr [r10 + rax], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x39;
    *(uint64_t*)0x18 = v3686;

    // 0x18223ddd6: mov qword ptr [rsp + 0xe0], rsi
    *(uint8_t*)0x7fff001fee07 = 0x7;
    *(uint8_t*)0x7fff001fee06 = 0x4c;
    *(uint8_t*)0x7fff001fee05 = 0x2e;
    *(uint8_t*)0x7fff001fee04 = 0xb6;
    *(uint8_t*)0x7fff001fee03 = 0xe;
    *(uint8_t*)0x7fff001fee02 = 0x58;
    *(uint8_t*)0x7fff001fee01 = 0x76;
    *(uint64_t*)0x7fff001fee00 = v3720;

    // 0x18223de23: mov qword ptr [rsp + 0xe8], rdx
    *(uint8_t*)0x7fff001fee0f = 0x30;
    *(uint8_t*)0x7fff001fee0e = 0xaf;
    *(uint8_t*)0x7fff001fee0d = 0x13;
    *(uint8_t*)0x7fff001fee0c = 0xed;
    *(uint8_t*)0x7fff001fee0b = 0x96;
    *(uint8_t*)0x7fff001fee0a = 0x52;
    *(uint8_t*)0x7fff001fee09 = 0x51;
    *(uint64_t*)0x7fff001fee08 = v3801;

    // 0x18223de55: mov qword ptr [r8], rax
    *(uint8_t*)0x7 = 0xf2;
    *(uint8_t*)0x6 = 0x95;
    *(uint8_t*)0x5 = 0xb3;
    *(uint8_t*)0x4 = 0xc5;
    *(uint8_t*)0x3 = 0x32;
    *(uint8_t*)0x2 = 0x3;
    *(uint8_t*)0x1 = 0x96;
    *(uint64_t*)0x0 = v3867;

    // 0x18223decd: mov qword ptr [rsp + 0xc8], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xbd;
    *(uint64_t*)0x7fff001fede8 = v2911;

    // 0x18223df02: mov qword ptr [rsp + 0xc0], rax
    *(uint8_t*)0x7fff001fede7 = t243;
    *(uint8_t*)0x7fff001fede6 = t244;
    *(uint8_t*)0x7fff001fede5 = t245;
    *(uint8_t*)0x7fff001fede4 = t246;
    *(uint8_t*)0x7fff001fede3 = t247;
    *(uint8_t*)0x7fff001fede2 = t248;
    *(uint8_t*)0x7fff001fede1 = t249;
    *(uint64_t*)0x7fff001fede0 = v4060;

    // 0x18223df2a: mov qword ptr [rsp + 0x60], rcx
    *(uint64_t*)0x7fff001fed80 = v4100;

    // 0x18223df42: mov qword ptr [rsp + 0xb8], r10
    *(uint8_t*)0x7fff001feddf = 0x18;
    *(uint8_t*)0x7fff001fedde = 0x87;
    *(uint8_t*)0x7fff001feddd = 0xfc;
    *(uint8_t*)0x7fff001feddc = 0x13;
    *(uint8_t*)0x7fff001feddb = 0xea;
    *(uint8_t*)0x7fff001fedda = 0x50;
    *(uint8_t*)0x7fff001fedd9 = 0x2f;
    *(uint64_t*)0x7fff001fedd8 = v4056;

    // 0x18223df57: mov qword ptr [rsp + 0xd8], rcx
    *(uint8_t*)0x7fff001fedff = 0x50;
    *(uint8_t*)0x7fff001fedfe = 0x4;
    *(uint8_t*)0x7fff001fedfd = 0xaf;
    *(uint8_t*)0x7fff001fedfc = 0xd6;
    *(uint8_t*)0x7fff001fedfb = 0xe8;
    *(uint8_t*)0x7fff001fedfa = 0xd6;
    *(uint8_t*)0x7fff001fedf9 = 0x12;
    *(uint64_t*)0x7fff001fedf8 = v4153;

    // 0x18223df83: mov qword ptr [rsp + 0xd0], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x8f;
    *(uint8_t*)0x7fff001fedf2 = 0xb3;
    *(uint8_t*)0x7fff001fedf1 = 0x29;
    *(uint64_t*)0x7fff001fedf0 = v4210;

    // 0x18223e048: mov qword ptr [rsp + 0x40], r9
    *(uint64_t*)0x7fff001fed60 = v3092;

    // 0x18223e05d: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xa2;
    *(uint8_t*)0x7fff001fedd6 = 0xfb;
    *(uint8_t*)0x7fff001fedd5 = 0x51;
    *(uint8_t*)0x7fff001fedd4 = 0x91;
    *(uint8_t*)0x7fff001fedd3 = 0x43;
    *(uint8_t*)0x7fff001fedd2 = 0x8d;
    *(uint8_t*)0x7fff001fedd1 = 0xb8;
    *(uint64_t*)0x7fff001fedd0 = v4462;

    // 0x18223e079: mov qword ptr [rsp + 0x28], rbp
    *(uint64_t*)0x7fff001fed48 = v3183;

    // 0x18223e0b5: mov qword ptr [rsp], r12
    *(uint64_t*)0x7fff001fed20 = v3406;

    // 0x18223e0d6: mov qword ptr [rsp + 0x80], rdi
    *(uint8_t*)0x7fff001feda7 = 0x6d;
    *(uint8_t*)0x7fff001feda6 = 0xd8;
    *(uint8_t*)0x7fff001feda5 = 0xa;
    *(uint8_t*)0x7fff001feda4 = 0xaa;
    *(uint8_t*)0x7fff001feda3 = 0xe5;
    *(uint8_t*)0x7fff001feda2 = 0xb;
    *(uint8_t*)0x7fff001feda1 = 0x45;
    *(uint64_t*)0x7fff001feda0 = v2913;

    // 0x18223e1f1: mov dword ptr [rsp + 0x50], ecx
    *(uint32_t*)0x7fff001fed70 = t250;

    // 0x18223e224: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x1821d3937 = 0x0;
    *(uint8_t*)0x1821d3936 = 0x0;
    *(uint8_t*)0x1821d3935 = 0x0;
    *(uint8_t*)0x1821d3934 = 0x0;
    *(uint8_t*)0x1821d3933 = 0x8f;
    *(uint8_t*)0x1821d3932 = 0xb3;
    *(uint8_t*)0x1821d3931 = 0x29;
    *(uint64_t*)0x1821d3930 = v4249;

    // 0x18223e245: mov dword ptr [rsp + 0x48], edi
    *(uint32_t*)0x7fff001fed68 = t251;

    // 0x18223e27f: mov qword ptr [rcx + rbx], r9
    *(uint8_t*)0x1821d393f = 0x0;
    *(uint8_t*)0x1821d393e = 0x0;
    *(uint8_t*)0x1821d393d = 0x0;
    *(uint8_t*)0x1821d393c = 0x0;
    *(uint8_t*)0x1821d393b = 0x3a;
    *(uint8_t*)0x1821d393a = 0x34;
    *(uint8_t*)0x1821d3939 = 0xe2;
    *(uint64_t*)0x1821d3938 = v4583;

    // 0x18223e299: cmp r14, rax
    *(bytes<0>*)<sym> = t252;

    // 0x18223e29f: mov dword ptr [rsp + 0x38], ecx
    *(uint32_t*)0x7fff001fed58 = t253;

    // 0x18223e2ab: and eax, r8d
    *(bytes<0>*)<sym> = t254;

    // 0x18223e2b1: mov qword ptr [rsp + 0xa8], rax
    *(uint8_t*)0x7fff001fedcf = t255;
    *(uint8_t*)0x7fff001fedce = t256;
    *(uint8_t*)0x7fff001fedcd = t257;
    *(uint8_t*)0x7fff001fedcc = t258;
    *(uint8_t*)0x7fff001fedcb = t259;
    *(uint8_t*)0x7fff001fedca = t260;
    *(uint8_t*)0x7fff001fedc9 = t261;
    *(uint64_t*)0x7fff001fedc8 = v5160;

    // 0x18223e349: mov qword ptr [rsp + 0x20], rcx
    *(uint64_t*)0x7fff001fed40 = v5331;

    // 0x18223e365: mov qword ptr [rsp + 0x18], r8
    *(uint64_t*)0x7fff001fed38 = v5371;

    // 0x18223e380: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5399;

    // 0x18223e3e5: mov qword ptr [rsp + 0x90], r8
    *(uint8_t*)0x7fff001fedb7 = 0x5;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0x2e;
    *(uint8_t*)0x7fff001fedb4 = 0xae;
    *(uint8_t*)0x7fff001fedb3 = 0x9e;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x93;
    *(uint64_t*)0x7fff001fedb0 = v5518;

    // 0x18223e41d: mov qword ptr [rsp + 0x40], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5580;

    // 0x18223e42c: mov qword ptr [rsp + 8], rdi
    *(uint8_t*)0x7fff001fed2f = 0xc1;
    *(uint8_t*)0x7fff001fed2e = 0x26;
    *(uint8_t*)0x7fff001fed2d = 0x54;
    *(uint8_t*)0x7fff001fed2c = 0x44;
    *(uint8_t*)0x7fff001fed2b = 0x5;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xc2;
    *(uint64_t*)0x7fff001fed28 = v5609;

    // 0x18223e557: mov qword ptr [rsp + 0xa0], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5953;

    // 0x18223e681: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6301;

    // 0x18223e6a1: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fed57 = 0xf2;
    *(uint8_t*)0x7fff001fed56 = 0x95;
    *(uint8_t*)0x7fff001fed55 = 0xb3;
    *(uint8_t*)0x7fff001fed54 = 0xc5;
    *(uint8_t*)0x7fff001fed53 = 0x32;
    *(uint8_t*)0x7fff001fed52 = 0x3;
    *(uint8_t*)0x7fff001fed51 = 0x96;
    *(uint64_t*)0x7fff001fed50 = v6079;

    // 0x18223e6d2: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x139d864b7292e13c;

    // 0x18223e715: mov qword ptr [rsp + 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x13;
    *(uint8_t*)0x7fff001fedae = 0xda;
    *(uint8_t*)0x7fff001fedad = 0xbb;
    *(uint8_t*)0x7fff001fedac = 0x86;
    *(uint8_t*)0x7fff001fedab = 0xe5;
    *(uint8_t*)0x7fff001fedaa = 0xd9;
    *(uint8_t*)0x7fff001feda9 = 0x5e;
    *(uint64_t*)0x7fff001feda8 = v6477;

    // 0x18223e758: mov qword ptr [rsp], rax
    *(uint8_t*)0x7fff001fed27 = t262;
    *(uint8_t*)0x7fff001fed26 = t263;
    *(uint8_t*)0x7fff001fed25 = t264;
    *(uint8_t*)0x7fff001fed24 = t265;
    *(uint8_t*)0x7fff001fed23 = t266;
    *(uint8_t*)0x7fff001fed22 = t267;
    *(uint8_t*)0x7fff001fed21 = t268;
    *(uint64_t*)0x7fff001fed20 = v6571;

    // 0x18223e773: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fed37 = t269;
    *(uint8_t*)0x7fff001fed36 = t270;
    *(uint8_t*)0x7fff001fed35 = t271;
    *(uint8_t*)0x7fff001fed34 = t272;
    *(uint8_t*)0x7fff001fed33 = t273;
    *(uint8_t*)0x7fff001fed32 = t274;
    *(uint8_t*)0x7fff001fed31 = t275;
    *(uint64_t*)0x7fff001fed30 = v6601;

    // 0x18223e78b: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6629;

    // 0x18223e793: mov ecx, dword ptr [rsp + 0x50]
    *(bytes<0>*)<sym> = t250;

    // 0x18223e797: or ecx, dword ptr [rsp + 0x48]
    *(bytes<0>*)<sym> = t276;

    // 0x18223e7a3: mov edx, dword ptr [rsp + 0x38]
    *(bytes<0>*)<sym> = t253;

    // 0x18223e7a9: or ecx, edx
    *(bytes<0>*)<sym> = t277;

    // 0x18223e7b2: and eax, ecx
    *(bytes<0>*)<sym> = t278;

    // 0x18223e7b4: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001fed7f = t279;
    *(uint8_t*)0x7fff001fed7e = t280;
    *(uint8_t*)0x7fff001fed7d = t281;
    *(uint8_t*)0x7fff001fed7c = t282;
    *(uint8_t*)0x7fff001fed7b = t283;
    *(uint8_t*)0x7fff001fed7a = t284;
    *(uint8_t*)0x7fff001fed79 = t285;
    *(uint64_t*)0x7fff001fed78 = v6685;

    // 0x18223e7e0: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6721;

    // 0x18223e7fe: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6756;

    // 0x18223e81f: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6791;

    // 0x18223e838: mov qword ptr [rsp + 0x18], rbp
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6824;

    // 0x18223e916: mov qword ptr [rsp + 0x60], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7059;

    // 0x18223e946: mov qword ptr [r14], rdi
    *(uint8_t*)0x7fff001fee47 = t286;
    *(uint8_t*)0x7fff001fee46 = t287;
    *(uint8_t*)0x7fff001fee45 = t288;
    *(uint8_t*)0x7fff001fee44 = t289;
    *(uint8_t*)0x7fff001fee43 = t290;
    *(uint8_t*)0x7fff001fee42 = t291;
    *(uint8_t*)0x7fff001fee41 = t292;
    *(uint64_t*)0x7fff001fee40 = v7117;

    // 0x18223e949: mov qword ptr [r14 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
    *(uint64_t*)0x7fff001fee70 = v7107;

    // 0x18223e964: mov qword ptr [r14 + 0x68], rdi
    *(uint8_t*)0x7fff001feeaf = t300;
    *(uint8_t*)0x7fff001feeae = t301;
    *(uint8_t*)0x7fff001feead = t302;
    *(uint8_t*)0x7fff001feeac = t303;
    *(uint8_t*)0x7fff001feeab = t304;
    *(uint8_t*)0x7fff001feeaa = t305;
    *(uint8_t*)0x7fff001feea9 = t306;
    *(uint64_t*)0x7fff001feea8 = v7157;

    // 0x18223e9e1: mov qword ptr [r9 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = t307;
    *(uint8_t*)0x7fff001fefa6 = t308;
    *(uint8_t*)0x7fff001fefa5 = t309;
    *(uint8_t*)0x7fff001fefa4 = t310;
    *(uint8_t*)0x7fff001fefa3 = t311;
    *(uint8_t*)0x7fff001fefa2 = t312;
    *(uint8_t*)0x7fff001fefa1 = t313;
    *(uint64_t*)0x7fff001fefa0 = v7307;

    // 0x18223e9ff: mov qword ptr [r9 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = t314;
    *(uint8_t*)0x7fff001fefae = t315;
    *(uint8_t*)0x7fff001fefad = t316;
    *(uint8_t*)0x7fff001fefac = t317;
    *(uint8_t*)0x7fff001fefab = t318;
    *(uint8_t*)0x7fff001fefaa = t319;
    *(uint8_t*)0x7fff001fefa9 = t320;
    *(uint64_t*)0x7fff001fefa8 = v7344;

    // 0x18223ea47: mov qword ptr [r9 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t321;
    *(uint8_t*)0x7fff001fefce = t322;
    *(uint8_t*)0x7fff001fefcd = t323;
    *(uint8_t*)0x7fff001fefcc = t324;
    *(uint8_t*)0x7fff001fefcb = t325;
    *(uint8_t*)0x7fff001fefca = t326;
    *(uint8_t*)0x7fff001fefc9 = t327;
    *(uint64_t*)0x7fff001fefc8 = v7447;

    // 0x18223ea68: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x37;
    *(uint8_t*)0x7fff001fefde = 0x83;
    *(uint8_t*)0x7fff001fefdd = 0xf2;
    *(uint8_t*)0x7fff001fefdc = 0xc3;
    *(uint8_t*)0x7fff001fefdb = 0x8f;
    *(uint8_t*)0x7fff001fefda = 0xd7;
    *(uint8_t*)0x7fff001fefd9 = 0x41;
    *(uint64_t*)0x7fff001fefd8 = v7486;

    // 0x18221f7d3: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x18221f7d8;

    // 0x18221f7e0: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x18221f7e5;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t328;
    *(uint8_t*)0x7fff001feff6 = t329;
    *(uint8_t*)0x7fff001feff5 = t330;
    *(uint8_t*)0x7fff001feff4 = t331;
    *(uint8_t*)0x7fff001feff3 = t332;
    *(uint8_t*)0x7fff001feff2 = t333;
    *(uint8_t*)0x7fff001feff1 = t334;
    *(uint64_t*)0x7fff001feff0 = v7651;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t335;
    *(uint8_t*)0x7fff001fefee = t336;
    *(uint8_t*)0x7fff001fefed = t337;
    *(uint8_t*)0x7fff001fefec = t338;
    *(uint8_t*)0x7fff001fefeb = t339;
    *(uint8_t*)0x7fff001fefea = t340;
    *(uint8_t*)0x7fff001fefe9 = t341;
    *(uint64_t*)0x7fff001fefe8 = v7641;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t342;
    *(uint8_t*)0x7fff001fefe6 = t343;
    *(uint8_t*)0x7fff001fefe5 = t344;
    *(uint8_t*)0x7fff001fefe4 = t345;
    *(uint8_t*)0x7fff001fefe3 = t346;
    *(uint8_t*)0x7fff001fefe2 = t347;
    *(uint8_t*)0x7fff001fefe1 = t348;
    *(uint64_t*)0x7fff001fefe0 = v7607;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7663;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t349;
```
