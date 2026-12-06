# Devirtualized pseudocode — chain adll_18221a392

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221a392` |
| seed | `0xbc678a3a473667c9` |
| insns_emulated | `1063` |
| expected_insns | `972` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 947 |
| raw mem_writes | 1212 |
| stmts after lifting | 2159 |
| constant-only writes before fold | 1347 |
| constant-only writes after fold  | 1347 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 690 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x2a0a966ca704c47f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2863 - v2857)
    t2 = (v3753 - v2805)
    t3 = (v4127 - v4129)
    t4 = (v4131 - v4080)
    t5 = (v4187 + v4179)
    t6 = (v4080 + v4129)
    t7 = (v5640 ^ v5636)
    t8 = (v5642 * v5636)
    t9 = (v5653 >> 0x3c)
   t10 = (v5662 >> 0x20)
   t11 = (v5664 >> (zext<64>(extract<7:0>(v5655)) & 0x3f))
   t12 = (v5671 ^ v5649)
   t13 = (v5687 ^ v5685)
   t14 = (v5689 * v5685)
   t15 = (v5700 >> 0x3c)
   t16 = (v5709 >> 0x20)
   t17 = (v5711 >> (zext<64>(extract<7:0>(v5702)) & 0x3f))
   t18 = (v5678 * v5636)
   t19 = (v5718 ^ v5696)
   t20 = (v5729 * v5685)
   t21 = (v5725 ^ v5736)
   t22 = (v5749 ^ v5747)
   t23 = (v5753 * v5747)
   t24 = (v5764 >> 0x3c)
   t25 = (v5773 >> 0x20)
   t26 = (v5775 >> (zext<64>(extract<7:0>(v5766)) & 0x3f))
   t27 = (v5789 ^ v5740)
   t28 = (v5782 ^ v5760)
   t29 = (v5798 * v5747)
   t30 = (v5805 ^ v5736)
   t31 = (v5816 ^ v5809)
   t32 = (v5818 | v5791)
   t33 = concat(0x7f439e, ((v5882 == 1) ? 0x1 : 0x0))
   t34 = (v5895 ^ v5893)
   t35 = (v5897 * v5893)
   t36 = (v5908 >> 0x3c)
   t37 = (v5917 >> 0x20)
   t38 = (v5919 >> (zext<64>(extract<7:0>(v5910)) & 0x3f))
   t39 = (v5926 ^ v5904)
   t40 = (v5933 * v5893)
   t41 = (v5940 ^ v5736)
   t42 = concat(0x0, ((v5959 == 1) ? 0x1 : 0x0))
   t43 = (v6016 ^ v6014)
   t44 = (v6018 * v6014)
   t45 = (v6029 >> 0x3c)
   t46 = (v6038 >> 0x20)
   t47 = (v6040 >> (zext<64>(extract<7:0>(v6031)) & 0x3f))
   t48 = (v6047 ^ v6025)
   t49 = (v6054 * v6014)
   t50 = (v6061 ^ v5736)
   t51 = (v6117 + v6109)
   t52 = (v6243 * v6245)
   t53 = (v6245 + v6235)
   t54 = (v6247 + v6235)
   t55 = (v6251 - v6193)
   t56 = (v6259 - v6193)
   t57 = (v6275 - v6338)
   t58 = (v6338 + v6283)
   t59 = (v6358 + v6350)
   t60 = (v6510 - v6516)
   t61 = -(v6533)
   t62 = (v6547 - v3034)
   t63 = (v6516 + v6572)
   t64 = (v6578 - v6576)
   t65 = (v6512 - v6594)
   t66 = (v6602 - v6516)
   t67 = (v6518 - v6594)
   t68 = -(v6594)
   t69 = (v6725 + v6733)
   t70 = (v6735 - v6202)
   t71 = (v6749 * v6733)
   t72 = (v6751 + v6725)
   t73 = (v6755 - v6202)
   t74 = (v6773 - v6745)
   t75 = (v6745 + v6781)
   t76 = (v6533 + v6543)
   t77 = (v6781 - v6828)
   t78 = (v6856 * v6858)
   t79 = (v6858 - v6828)
   t80 = (v6860 - v6828)
   t81 = -(v6848)
   t82 = (v6985 - v6987)
   t83 = (v6989 + v6997)
   t84 = (v6989 + v7053)
   t85 = (v7226 + v7228)
   t86 = (v7238 - v7230)
   t87 = (v7262 * v7264)
   t88 = (v7264 - v7230)
   t89 = (v7266 - v7230)
   t90 = -(v7254)
   t91 = (v7514 - v7512)
   t92 = (v7524 + v7516)
   t93 = (v7867 * v7865)
   t94 = (v7873 >> 0x20)
   t95 = (v7882 >> 0x3c)
   t96 = (v7875 >> (zext<64>(extract<7:0>(v7884)) & 0x3f))
   t97 = (v7891 ^ v7869)
   t98 = (v7898 * v7865)
   t99 = (v7905 ^ v7757)
  t100 = (v7916 * v7909)
  t101 = (v7922 ^ v7918)
  t102 = (v7909 * v7939)
  t103 = (v7945 ^ v7941)
  t104 = (v7964 * v7863)
  t105 = extract<127:64>((zext<?>(v7964) * 0x3bc3e663))
  t106 = extract<63:0>(bvudiv(concat(v7967, v7966), zext<?>(v7767)))
  t107 = extract<63:0>(bvurem(concat(v7967, v7966), zext<?>(v7767)))
  t108 = extract<63:56>(v2056)
  t109 = extract<55:48>(v2056)
  t110 = extract<47:40>(v2056)
  t111 = extract<39:32>(v2056)
  t112 = extract<31:24>(v2056)
  t113 = extract<23:16>(v2056)
  t114 = extract<15:8>(v2056)
  t115 = extract<63:56>(v2055)
  t116 = extract<55:48>(v2055)
  t117 = extract<47:40>(v2055)
  t118 = extract<39:32>(v2055)
  t119 = extract<31:24>(v2055)
  t120 = extract<23:16>(v2055)
  t121 = extract<15:8>(v2055)
  t122 = extract<63:56>(v2049)
  t123 = extract<55:48>(v2049)
  t124 = extract<47:40>(v2049)
  t125 = extract<39:32>(v2049)
  t126 = extract<31:24>(v2049)
  t127 = extract<23:16>(v2049)
  t128 = extract<15:8>(v2049)
  t129 = extract<63:56>(v2053)
  t130 = extract<55:48>(v2053)
  t131 = extract<47:40>(v2053)
  t132 = extract<39:32>(v2053)
  t133 = extract<31:24>(v2053)
  t134 = extract<23:16>(v2053)
  t135 = extract<15:8>(v2053)
  t136 = extract<63:56>(v2054)
  t137 = extract<55:48>(v2054)
  t138 = extract<47:40>(v2054)
  t139 = extract<39:32>(v2054)
  t140 = extract<31:24>(v2054)
  t141 = extract<23:16>(v2054)
  t142 = extract<15:8>(v2054)
  t143 = extract<63:56>(v2050)
  t144 = extract<55:48>(v2050)
  t145 = extract<47:40>(v2050)
  t146 = extract<39:32>(v2050)
  t147 = extract<31:24>(v2050)
  t148 = extract<23:16>(v2050)
  t149 = extract<15:8>(v2050)
  t150 = extract<63:56>(v2059)
  t151 = extract<55:48>(v2059)
  t152 = extract<47:40>(v2059)
  t153 = extract<39:32>(v2059)
  t154 = extract<31:24>(v2059)
  t155 = extract<23:16>(v2059)
  t156 = extract<15:8>(v2059)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2057)
  t165 = extract<55:48>(v2057)
  t166 = extract<47:40>(v2057)
  t167 = extract<39:32>(v2057)
  t168 = extract<31:24>(v2057)
  t169 = extract<23:16>(v2057)
  t170 = extract<15:8>(v2057)
  t171 = extract<63:56>(v2048)
  t172 = extract<55:48>(v2048)
  t173 = extract<47:40>(v2048)
  t174 = extract<39:32>(v2048)
  t175 = extract<31:24>(v2048)
  t176 = extract<23:16>(v2048)
  t177 = extract<15:8>(v2048)
  t178 = extract<63:56>(v2051)
  t179 = extract<55:48>(v2051)
  t180 = extract<47:40>(v2051)
  t181 = extract<39:32>(v2051)
  t182 = extract<31:24>(v2051)
  t183 = extract<23:16>(v2051)
  t184 = extract<15:8>(v2051)
  t185 = extract<63:56>(v2805)
  t186 = extract<55:48>(v2805)
  t187 = extract<47:40>(v2805)
  t188 = extract<39:32>(v2805)
  t189 = extract<31:24>(v2805)
  t190 = extract<23:16>(v2805)
  t191 = extract<15:8>(v2805)
  t192 = extract<63:56>(v2831)
  t193 = extract<55:48>(v2831)
  t194 = extract<47:40>(v2831)
  t195 = extract<39:32>(v2831)
  t196 = extract<31:24>(v2831)
  t197 = extract<23:16>(v2831)
  t198 = extract<15:8>(v2831)
  t199 = extract<63:56>(v2844)
  t200 = extract<55:48>(v2844)
  t201 = extract<47:40>(v2844)
  t202 = extract<39:32>(v2844)
  t203 = extract<31:24>(v2844)
  t204 = extract<23:16>(v2844)
  t205 = extract<15:8>(v2844)
  t206 = extract<63:56>(v2857)
  t207 = extract<55:48>(v2857)
  t208 = extract<47:40>(v2857)
  t209 = extract<39:32>(v2857)
  t210 = extract<31:24>(v2857)
  t211 = extract<23:16>(v2857)
  t212 = extract<15:8>(v2857)
  t213 = extract<63:56>(v2937)
  t214 = extract<55:48>(v2937)
  t215 = extract<47:40>(v2937)
  t216 = extract<39:32>(v2937)
  t217 = extract<31:24>(v2937)
  t218 = extract<23:16>(v2937)
  t219 = extract<15:8>(v2937)
  t220 = extract<63:56>(v2956)
  t221 = extract<55:48>(v2956)
  t222 = extract<47:40>(v2956)
  t223 = extract<39:32>(v2956)
  t224 = extract<31:24>(v2956)
  t225 = extract<23:16>(v2956)
  t226 = extract<15:8>(v2956)
  t227 = extract<63:56>(v2969)
  t228 = extract<55:48>(v2969)
  t229 = extract<47:40>(v2969)
  t230 = extract<39:32>(v2969)
  t231 = extract<31:24>(v2969)
  t232 = extract<23:16>(v2969)
  t233 = extract<15:8>(v2969)
  t234 = extract<63:56>(v2982)
  t235 = extract<55:48>(v2982)
  t236 = extract<47:40>(v2982)
  t237 = extract<39:32>(v2982)
  t238 = extract<31:24>(v2982)
  t239 = extract<23:16>(v2982)
  t240 = extract<15:8>(v2982)
  t241 = extract<63:56>(v2995)
  t242 = extract<55:48>(v2995)
  t243 = extract<47:40>(v2995)
  t244 = extract<39:32>(v2995)
  t245 = extract<31:24>(v2995)
  t246 = extract<23:16>(v2995)
  t247 = extract<15:8>(v2995)
  t248 = extract<63:56>(v3021)
  t249 = extract<55:48>(v3021)
  t250 = extract<47:40>(v3021)
  t251 = extract<39:32>(v3021)
  t252 = extract<31:24>(v3021)
  t253 = extract<23:16>(v3021)
  t254 = extract<15:8>(v3021)
  t255 = extract<63:56>(v3034)
  t256 = extract<55:48>(v3034)
  t257 = extract<47:40>(v3034)
  t258 = extract<39:32>(v3034)
  t259 = extract<31:24>(v3034)
  t260 = extract<23:16>(v3034)
  t261 = extract<15:8>(v3034)
  t262 = extract<63:56>(v4217)
  t263 = extract<55:48>(v4217)
  t264 = extract<47:40>(v4217)
  t265 = extract<39:32>(v4217)
  t266 = extract<31:24>(v4217)
  t267 = extract<23:16>(v4217)
  t268 = extract<15:8>(v4217)
  t269 = (v5944 - v5951)
  t270 = extract<63:56>(v6065)
  t271 = extract<55:48>(v6065)
  t272 = extract<47:40>(v6065)
  t273 = extract<39:32>(v6065)
  t274 = extract<31:24>(v6065)
  t275 = extract<23:16>(v6065)
  t276 = extract<15:8>(v6065)
  t277 = extract<63:56>(v6372)
  t278 = extract<55:48>(v6372)
  t279 = extract<47:40>(v6372)
  t280 = extract<39:32>(v6372)
  t281 = extract<31:24>(v6372)
  t282 = extract<23:16>(v6372)
  t283 = extract<15:8>(v6372)
  t284 = extract<63:56>(v6557)
  t285 = extract<55:48>(v6557)
  t286 = extract<47:40>(v6557)
  t287 = extract<39:32>(v6557)
  t288 = extract<31:24>(v6557)
  t289 = extract<23:16>(v6557)
  t290 = extract<15:8>(v6557)
  t291 = extract<63:56>(v6700)
  t292 = extract<55:48>(v6700)
  t293 = extract<47:40>(v6700)
  t294 = extract<39:32>(v6700)
  t295 = extract<31:24>(v6700)
  t296 = extract<23:16>(v6700)
  t297 = extract<15:8>(v6700)
  t298 = extract<63:56>(v6809)
  t299 = extract<55:48>(v6809)
  t300 = extract<47:40>(v6809)
  t301 = extract<39:32>(v6809)
  t302 = extract<31:24>(v6809)
  t303 = extract<23:16>(v6809)
  t304 = extract<15:8>(v6809)
  t305 = extract<63:56>(v6966)
  t306 = extract<55:48>(v6966)
  t307 = extract<47:40>(v6966)
  t308 = extract<39:32>(v6966)
  t309 = extract<31:24>(v6966)
  t310 = extract<23:16>(v6966)
  t311 = extract<15:8>(v6966)
  t312 = extract<63:56>(v7372)
  t313 = extract<55:48>(v7372)
  t314 = extract<47:40>(v7372)
  t315 = extract<39:32>(v7372)
  t316 = extract<31:24>(v7372)
  t317 = extract<23:16>(v7372)
  t318 = extract<15:8>(v7372)
  t319 = extract<63:56>(v7793)
  t320 = extract<55:48>(v7793)
  t321 = extract<47:40>(v7793)
  t322 = extract<39:32>(v7793)
  t323 = extract<31:24>(v7793)
  t324 = extract<23:16>(v7793)
  t325 = extract<15:8>(v7793)
  t326 = extract<63:56>(v7783)
  t327 = extract<55:48>(v7783)
  t328 = extract<47:40>(v7783)
  t329 = extract<39:32>(v7783)
  t330 = extract<31:24>(v7783)
  t331 = extract<23:16>(v7783)
  t332 = extract<15:8>(v7783)
  t333 = extract<63:56>(v7749)
  t334 = extract<55:48>(v7749)
  t335 = extract<47:40>(v7749)
  t336 = extract<39:32>(v7749)
  t337 = extract<31:24>(v7749)
  t338 = extract<23:16>(v7749)
  t339 = extract<15:8>(v7749)
  t340 = (v7805 & v7924)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822ef899: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18223f148: mov rbp, rsp
    rbp = v2770;

    // 0x18223f152: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18223f15d: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x18223f16f: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x18223f17b: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18223f187: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x18223f18c: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18223f19b: mov rax, rdx
    rax = v2861;

    // 0x18223f19e: mov r14, rdx
    r14 = v2861;

    // 0x18223f1a1: sub rax, rcx
    rax = t1;

    // 0x18223f1a4: mov rdx, rcx
    rdx = v2857;

    // 0x18223f1d8: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x18223f1e5: mov r15, rsi
    r15 = v2935;

    // 0x18223f1e8: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x18223f1f4: mov rcx, qword ptr [r12 + 0xd8]
    rcx = v2059;

    // 0x18223f203: mov rcx, qword ptr [r12 + 0x118]
    rcx = v2058;

    // 0x18223f212: mov rcx, qword ptr [r12 + 0x130]
    rcx = v2057;

    // 0x18223f221: mov rcx, qword ptr [r12 + 0x148]
    rcx = v2484;

    // 0x18223f230: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x18223f23f: mov rcx, qword ptr [r12 + 0x168]
    rcx = v2051;

    // 0x18223f24e: mov rcx, qword ptr [r12 + 0x188]
    rcx = v2598;

    // 0x18223f25a: mov r11, qword ptr [r12 + 0x190]
    r11 = v2652;

    // 0x18223f271: mov rdx, rax
    rdx = v3062;

    // 0x18223f283: mov r8, rdx
    r8 = v3101;

    // 0x18223f28a: or rsi, r8
    rsi = v3068;

    // 0x18223f28d: mov r8, rax
    r8 = v3062;

    // 0x18223f2b8: or rdx, r9
    rdx = v3167;

    // 0x18223f2da: mov r8, rax
    r8 = v3062;

    // 0x18223f2f3: or rcx, r8
    rcx = v3218;

    // 0x18223f312: or rsi, rax
    rsi = v3305;

    // 0x18223f31c: mov rax, r14
    rax = v2865;

    // 0x18223f322: lea rcx, [rsi + rdx]
    rcx = v3181;

    // 0x18223f326: sub rax, rsi
    rax = v3342;

    // 0x18223f367: add rsi, rdi
    rsi = v3406;

    // 0x18223f36a: mov rdi, r15
    rdi = v2954;

    // 0x18223f3b0: add rcx, rdx
    rcx = v3481;

    // 0x18223f3e5: mov rax, r14
    rax = v2865;

    // 0x18223f3eb: sub rax, rcx
    rax = v3554;

    // 0x18223f401: mov r8, r11
    r8 = v3060;

    // 0x18223f404: add r15, rcx
    r15 = v3588;

    // 0x18223f40b: add r15, rdx
    r15 = v3598;

    // 0x18223f42b: mov rdx, rcx
    rdx = v3620;

    // 0x18223f477: add r11, rax
    r11 = v3680;

    // 0x18223f497: mov rcx, r14
    rcx = v2865;

    // 0x18223f49a: sub rcx, qword ptr [rbp - 0x20]
    rcx = t2;

    // 0x18223f4be: add r13, rcx
    r13 = v3784;

    // 0x18223f4eb: sub rcx, rax
    rcx = v3854;

    // 0x18223f4fb: mov r14, r8
    r14 = v3596;

    // 0x18223f508: add r11, rax
    r11 = v3893;

    // 0x18223f50f: add r11, rsi
    r11 = v3901;

    // 0x18223f53c: mov rbx, rsi
    rbx = v3949;

    // 0x18223f546: mov rcx, qword ptr [rbp - 8]
    rcx = v3047;

    // 0x18223f57d: mov rax, r8
    rax = v3982;

    // 0x18223f580: sub rax, rbx
    rax = v4037;

    // 0x18223f587: add rbx, rcx
    rbx = v4003;

    // 0x18223f58a: add rbx, rax
    rbx = v4051;

    // 0x18223f5c9: mov rax, rbx
    rax = v4125;

    // 0x18223f5cc: mov r8, qword ptr [rbp - 0x28]
    r8 = v2937;

    // 0x18223f5d0: sub rax, r8
    rax = t3;

    // 0x18223f5d3: mov rsi, rdi
    rsi = v3426;

    // 0x18223f5e6: sub rax, rdx
    rax = t4;

    // 0x18223f5e9: sub rax, rcx
    rax = v4171;

    // 0x18223f5f6: add rsi, rax
    rsi = t5;

    // 0x18223f5f9: add rdx, r8
    rdx = t6;

    // 0x18223f5fc: add rdx, rcx
    rdx = v4197;

    // 0x18223f603: add rdx, rsi
    rdx = v4205;

    // 0x18223f627: mov r8, qword ptr [rbp - 0x78]
    r8 = v2818;

    // 0x18223f62b: mov rax, r8
    rax = v4263;

    // 0x18223f635: mov rcx, rax
    rcx = v4274;

    // 0x18223f643: mov r12, rax
    r12 = v4274;

    // 0x18223f65a: mov rdi, rcx
    rdi = v4316;

    // 0x18223f66e: mov rsi, r8
    rsi = v4263;

    // 0x18223f671: mov r9, r8
    r9 = v4263;

    // 0x18223f67b: mov rcx, rsi
    rcx = v4350;

    // 0x18223f682: mov r8, rsi
    r8 = v4350;

    // 0x18223f6ad: mov rax, r9
    rax = v4341;

    // 0x18223f6b7: mov rcx, rax
    rcx = v4418;

    // 0x18223f6be: mov r12, rax
    r12 = v4418;

    // 0x18223f6fb: mov rax, r9
    rax = v4341;

    // 0x18223f705: mov rcx, rax
    rcx = v4520;

    // 0x18223f70c: mov r12, rax
    r12 = v4520;

    // 0x18223f716: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x18223f71a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3493;

    // 0x18223f71e: mov r10, qword ptr [rbp - 0x18]
    r10 = v3763;

    // 0x18223f759: mov rdx, r9
    rdx = v4341;

    // 0x18223f763: mov rcx, rdx
    rcx = v4640;

    // 0x18223f76a: mov rsi, rdx
    rsi = v4640;

    // 0x18223f7af: mov r10, rax
    r10 = v4734;

    // 0x18223f7c0: mov r13, qword ptr [rbp - 8]
    r13 = v3047;

    // 0x18223f7c4: mov rdx, r13
    rdx = v4756;

    // 0x18223f7c7: xor rdx, rdi
    rdx = v4754;

    // 0x18223f7ce: mov rcx, rdx
    rcx = v4767;

    // 0x18223f7d5: mov rax, rdx
    rax = v4767;

    // 0x18223f7ec: mov r8, r13
    r8 = v4756;

    // 0x18223f7ef: xor r8, rsi
    r8 = v4803;

    // 0x18223f7f6: mov rcx, r8
    rcx = v4814;

    // 0x18223f7fd: mov rdx, r8
    rdx = v4814;

    // 0x18223f81f: mov rdi, r13
    rdi = v4756;

    // 0x18223f822: xor rdi, rsi
    rdi = v4865;

    // 0x18223f829: mov rcx, rdi
    rcx = v4876;

    // 0x18223f830: mov r8, rdi
    r8 = v4876;

    // 0x18223f862: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2859;

    // 0x18223f86c: mov r15, qword ptr [rbp - 0x68]
    r15 = v3205;

    // 0x18223f881: sub rax, rbx
    rax = v4969;

    // 0x18223f899: mov r8, r13
    r8 = v4756;

    // 0x18223f89c: xor r8, rdi
    r8 = v4992;

    // 0x18223f8a3: mov rcx, r8
    rcx = v5003;

    // 0x18223f8aa: mov r10, r8
    r10 = v5003;

    // 0x18223f8be: mov r9, qword ptr [rbp - 0x30]
    r9 = v4059;

    // 0x18223f8e6: mov r8, rsi
    r8 = v5089;

    // 0x18223f8f3: mov r9, r13
    r9 = v4756;

    // 0x18223f8f6: xor r9, rsi
    r9 = v5093;

    // 0x18223f8fd: mov rcx, r9
    rcx = v5104;

    // 0x18223f904: mov rdi, r9
    rdi = v5104;

    // 0x18223f923: add rax, rbx
    rax = v4941;

    // 0x18223f926: sub rdi, rax
    rdi = v5164;

    // 0x18223f93a: add r14, rax
    r14 = v5171;

    // 0x18223f947: mov r10, qword ptr [rbp - 0x78]
    r10 = v2818;

    // 0x18223f94b: mov rdx, r10
    rdx = v5211;

    // 0x18223f955: mov rcx, rdx
    rcx = v5222;

    // 0x18223f95c: mov rax, rdx
    rax = v5222;

    // 0x18223f973: mov r8, r10
    r8 = v5211;

    // 0x18223f97d: mov rcx, r8
    rcx = v5269;

    // 0x18223f984: mov rdx, r8
    rdx = v5269;

    // 0x18223f9a6: mov rdi, r10
    rdi = v5211;

    // 0x18223f9b0: mov rcx, rdi
    rcx = v5331;

    // 0x18223f9b7: mov r8, rdi
    r8 = v5331;

    // 0x18223f9f2: mov rdi, r10
    rdi = v5211;

    // 0x18223f9fc: mov rcx, rdi
    rcx = v5414;

    // 0x18223fa03: mov r8, rdi
    r8 = v5414;

    // 0x18223fa24: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3426;

    // 0x18223fa37: sub r9, r14
    r9 = v5481;

    // 0x18223fa53: mov rdi, rax
    rdi = v5519;

    // 0x18223fa67: mov rsi, r10
    rsi = v5211;

    // 0x18223fa71: mov rcx, rsi
    rcx = v5550;

    // 0x18223fa78: mov r8, rsi
    r8 = v5550;

    // 0x18223fa90: mov rax, r8
    rax = v5590;

    // 0x18223fa93: sub rax, r14
    rax = v5608;

    // 0x18223fa96: sub rax, r9
    rax = v5610;

    // 0x18223fab0: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2995;

    // 0x18223fab7: mov rdx, rbx
    rdx = v5638;

    // 0x18223faba: xor rdx, rsi
    rdx = t7;

    // 0x18223fabd: imul rdx, rsi
    rdx = t8;

    // 0x18223fac1: mov rcx, rdx
    rcx = v5649;

    // 0x18223fac4: shr rcx, 0x3c
    rcx = t9;

    // 0x18223fac8: mov rax, rdx
    rax = v5649;

    // 0x18223facb: shr rax, 0x20
    rax = t10;

    // 0x18223facf: shr rax, cl
    rax = t11;

    // 0x18223fad2: xor rax, rdx
    rax = t12;

    // 0x18223fadf: mov r11, rbx
    r11 = v5638;

    // 0x18223fae2: xor r11, r8
    r11 = t13;

    // 0x18223fae5: imul r11, r8
    r11 = t14;

    // 0x18223fae9: mov rcx, r11
    rcx = v5696;

    // 0x18223faec: shr rcx, 0x3c
    rcx = t15;

    // 0x18223faf0: mov rdx, r11
    rdx = v5696;

    // 0x18223faf3: shr rdx, 0x20
    rdx = t16;

    // 0x18223faf7: shr rdx, cl
    rdx = t17;

    // 0x18223fafa: imul rax, rsi
    rax = t18;

    // 0x18223fafe: xor rdx, r11
    rdx = t19;

    // 0x18223fb01: imul rdx, r8
    rdx = t20;

    // 0x18223fb05: xor rax, rdx
    rax = t21;

    // 0x18223fb12: mov r8, rbx
    r8 = v5638;

    // 0x18223fb15: mov r13, rbx
    r13 = v5638;

    // 0x18223fb18: xor r8, rsi
    r8 = t22;

    // 0x18223fb1b: imul r8, rsi
    r8 = t23;

    // 0x18223fb1f: mov rcx, r8
    rcx = v5760;

    // 0x18223fb22: shr rcx, 0x3c
    rcx = t24;

    // 0x18223fb26: mov r11, r8
    r11 = v5760;

    // 0x18223fb29: shr r11, 0x20
    r11 = t25;

    // 0x18223fb2d: shr r11, cl
    r11 = t26;

    // 0x18223fb3a: xor rcx, rax
    rcx = t27;

    // 0x18223fb3d: xor r11, r8
    r11 = t28;

    // 0x18223fb40: imul r11, rsi
    r11 = t29;

    // 0x18223fb44: xor r11, rdx
    r11 = t30;

    // 0x18223fb51: xor r8, r11
    r8 = t31;

    // 0x18223fb5b: mov r15, qword ptr [rbp - 0x10]
    r15 = v3832;

    // 0x18223fb66: add rax, r14
    rax = v5201;

    // 0x18223fb73: sub rsi, rax
    rsi = v5850;

    // 0x18223fb81: or r8, rcx
    r8 = t32;

    // 0x18223fb84: sete bl
    rbx = t33;

    // 0x18223fb94: mov r11, r13
    r11 = v5751;

    // 0x18223fb97: xor r11, r8
    r11 = t34;

    // 0x18223fb9a: imul r11, r8
    r11 = t35;

    // 0x18223fb9e: mov rcx, r11
    rcx = v5904;

    // 0x18223fba1: shr rcx, 0x3c
    rcx = t36;

    // 0x18223fba5: mov r15, r11
    r15 = v5904;

    // 0x18223fba8: shr r15, 0x20
    r15 = t37;

    // 0x18223fbac: shr r15, cl
    r15 = t38;

    // 0x18223fbaf: xor r15, r11
    r15 = t39;

    // 0x18223fbb2: imul r15, r8
    r15 = t40;

    // 0x18223fbb6: xor r15, rdx
    r15 = t41;

    // 0x18223fbc6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4152;

    // 0x18223fbca: mov r8, qword ptr [rbp - 0x28]
    r8 = v2937;

    // 0x18223fbce: mov rcx, qword ptr [rcx + r8]
    rcx = v4551;

    // 0x18223fbe0: mov r8, qword ptr [rbp - 0x48]
    r8 = v4217;

    // 0x18223fbef: mov r8, qword ptr [rbp - 0x40]
    r8 = v4458;

    // 0x18223fc00: sete dil
    rdi = t42;

    // 0x18223fc13: mov rbx, r13
    rbx = v5751;

    // 0x18223fc16: xor rbx, r15
    rbx = t43;

    // 0x18223fc19: imul rbx, r15
    rbx = t44;

    // 0x18223fc1d: mov rcx, rbx
    rcx = v6025;

    // 0x18223fc20: shr rcx, 0x3c
    rcx = t45;

    // 0x18223fc24: mov r8, rbx
    r8 = v6025;

    // 0x18223fc27: shr r8, 0x20
    r8 = t46;

    // 0x18223fc2b: shr r8, cl
    r8 = t47;

    // 0x18223fc2e: xor r8, rbx
    r8 = t48;

    // 0x18223fc31: imul r8, r15
    r8 = t49;

    // 0x18223fc35: xor r8, rdx
    r8 = t50;

    // 0x18223fc3c: mov rcx, r8
    rcx = v6065;

    // 0x18223fc3f: sub rcx, r14
    rcx = v6083;

    // 0x18223fc42: sub rcx, r9
    rcx = v6085;

    // 0x18223fc45: sub rcx, r10
    rcx = v6093;

    // 0x18223fc48: sub rcx, rsi
    rcx = v6101;

    // 0x18223fc55: add rdx, rcx
    rdx = t51;

    // 0x18223fc58: add rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x18223fc5f: add rax, rsi
    rax = v6127;

    // 0x18223fc73: mov rbx, rdi
    rbx = v6007;

    // 0x18223fc7d: add rcx, rdx
    rcx = v6145;

    // 0x18223fc80: mov r9, rcx
    r9 = v6170;

    // 0x18223fcac: mov r8, qword ptr [rbp - 0x80]
    r8 = v2905;

    // 0x18223fcb0: or r8, rcx
    r8 = v6222;

    // 0x18223fcbd: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3008;

    // 0x18223fcd1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2805;

    // 0x18223fcd5: imul rdx, rdi
    rdx = t52;

    // 0x18223fcd9: add rdi, rcx
    rdi = t53;

    // 0x18223fcdc: add rdx, rcx
    rdx = t54;

    // 0x18223fcdf: sub rdi, rax
    rdi = t55;

    // 0x18223fce2: sub rdx, rax
    rdx = t56;

    // 0x18223fced: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5519;

    // 0x18223fcf4: mov rcx, r13
    rcx = v6296;

    // 0x18223fcf7: or rcx, qword ptr [rbp - 8]
    rcx = v5860;

    // 0x18223fcff: mov rax, r8
    rax = v6224;

    // 0x18223fd02: or rax, rcx
    rax = v6318;

    // 0x18223fd09: imul rdi, rax
    rdi = v6267;

    // 0x18223fd0d: sub rdx, rdi
    rdx = t57;

    // 0x18223fd10: add rdi, r14
    rdi = t58;

    // 0x18223fd1d: add rax, rdi
    rax = t59;

    // 0x18223fd24: add rax, rdx
    rax = v6360;

    // 0x18223fd27: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x18223fd35: mov rax, qword ptr [rbp - 0x58]
    rax = v4600;

    // 0x18223fd3d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4717;

    // 0x18223fd60: add rcx, rdx
    rcx = v6428;

    // 0x18223fd63: mov rax, qword ptr [rbp - 0x18]
    rax = v4951;

    // 0x18223fd6f: sub rdx, rcx
    rdx = v6424;

    // 0x18223fd7c: add rcx, rdx
    rcx = v6463;

    // 0x18223fd7f: mov r15, qword ptr [rbp - 0x68]
    r15 = v5135;

    // 0x18223fd8b: or r15, rax
    r15 = v6438;

    // 0x18223fd9c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2818;

    // 0x18223fda4: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2844;

    // 0x18223fdab: sub rbx, rsi
    rbx = t60;

    // 0x18223fdae: or r14, r15
    r14 = v6415;

    // 0x18223fdb1: mov r9, qword ptr [rbp - 0x110]
    r9 = v2956;

    // 0x18223fdb8: sub r11, r9
    r11 = t61;

    // 0x18223fdbb: imul r11, r14
    r11 = v6535;

    // 0x18223fdbf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5965;

    // 0x18223fdc3: sub rcx, qword ptr [rbp - 0xa0]
    rcx = t62;

    // 0x18223fdca: imul rcx, r14
    rcx = v6549;

    // 0x18223fdd2: imul r14, rbx
    r14 = v6518;

    // 0x18223fdd6: lea rcx, [rsi + r14]
    rcx = t63;

    // 0x18223fdda: mov rax, qword ptr [rbp - 0x118]
    rax = v2969;

    // 0x18223fde1: sub rax, rcx
    rax = t64;

    // 0x18223fde4: mov r8, qword ptr [rbp - 0x30]
    r8 = v5491;

    // 0x18223fdec: add r14, rax
    r14 = v6572;

    // 0x18223fdef: sub rdi, r14
    rdi = t65;

    // 0x18223fdf2: sub rdi, rsi
    rdi = t66;

    // 0x18223fdf5: add rax, rcx
    rax = v6576;

    // 0x18223fdf8: sub rbx, r14
    rbx = t67;

    // 0x18223fdfb: neg r14
    r14 = t68;

    // 0x18223fdfe: mov rcx, r13
    rcx = v6296;

    // 0x18223fe05: sub rbx, r14
    rbx = v6626;

    // 0x18223fe08: sub rdi, r14
    rdi = v6610;

    // 0x18223fe0b: add rax, r14
    rax = v6618;

    // 0x18223fe0e: mov r13, qword ptr [rbp - 8]
    r13 = v5860;

    // 0x18223fe16: sub rdi, rbx
    rdi = v6656;

    // 0x18223fe19: add rax, rbx
    rax = v6664;

    // 0x18223fe1c: mov r15, qword ptr [rbp - 0xc8]
    r15 = v6007;

    // 0x18223fe27: add rax, rdi
    rax = v6686;

    // 0x18223fe2a: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x18223fe40: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3008;

    // 0x18223fe4a: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2857;

    // 0x18223fe51: lea rbx, [rax + rdi]
    rbx = t69;

    // 0x18223fe55: sub rbx, r10
    rbx = t70;

    // 0x18223fe58: imul rbx, qword ptr [rbp - 0x80]
    rbx = v6737;

    // 0x18223fe67: imul r14, rdi
    r14 = t71;

    // 0x18223fe6b: add r14, rax
    r14 = t72;

    // 0x18223fe7b: sub r14, r10
    r14 = t73;

    // 0x18223fe81: sub r14, rbx
    r14 = t74;

    // 0x18223fe88: add rbx, rdi
    rbx = t75;

    // 0x18223fe8b: add rbx, r14
    rbx = v6801;

    // 0x18223fe93: add r9, r11
    r9 = t76;

    // 0x18223fe96: sub rdi, r9
    rdi = t77;

    // 0x18223fe9d: add r11, rdi
    r11 = v6543;

    // 0x18223feaa: mov r10, qword ptr [rbp - 0x130]
    r10 = v2982;

    // 0x18223feb1: imul rax, r10
    rax = t78;

    // 0x18223feb5: sub r10, r9
    r10 = t79;

    // 0x18223feb8: sub r10, rdi
    r10 = v6864;

    // 0x18223febb: sub rax, r9
    rax = t80;

    // 0x18223febe: sub rax, rdi
    rax = v6880;

    // 0x18223fec1: add rdi, r9
    rdi = v6828;

    // 0x18223fec4: neg r11
    r11 = t81;

    // 0x18223fecb: mov r8, rcx
    r8 = v6642;

    // 0x18223fece: sub r10, r11
    r10 = v6872;

    // 0x18223fed1: sub rax, r11
    rax = v6888;

    // 0x18223fed4: add rdi, r11
    rdi = v6896;

    // 0x18223fedb: sub rax, r10
    rax = v6926;

    // 0x18223fede: add rdi, r10
    rdi = v6934;

    // 0x18223fee5: add rdi, rax
    rdi = v6954;

    // 0x18223feed: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3021;

    // 0x18223fef4: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3620;

    // 0x18223fefb: sub rbx, rsi
    rbx = t82;

    // 0x18223ff08: lea rdi, [rbx + rax]
    rdi = t83;

    // 0x18223ff0c: mov r14, qword ptr [rbp - 0x38]
    r14 = v4734;

    // 0x18223ff14: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3659;

    // 0x18223ff1b: sub rcx, rdi
    rcx = v7007;

    // 0x18223ff1e: mov r13, qword ptr [rbp - 0x18]
    r13 = v6490;

    // 0x18223ff2a: mov r9, qword ptr [rbp - 0x40]
    r9 = v6283;

    // 0x18223ff2e: sub r9, r10
    r9 = v7025;

    // 0x18223ff41: sub rax, r10
    rax = v6997;

    // 0x18223ff44: add rbx, rax
    rbx = t84;

    // 0x18223ff54: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5988;

    // 0x18223ff5c: lea r10, [rax + rsi]
    r10 = v7069;

    // 0x18223ff60: add r9, rax
    r9 = v7069;

    // 0x18223ff63: add rdi, qword ptr [rbp - 0x108]
    rdi = v3784;

    // 0x18223ff6a: add rdi, rcx
    rdi = v7095;

    // 0x18223ff6d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5491;

    // 0x18223ff75: mov rax, rbx
    rax = v7061;

    // 0x18223ff78: sub rax, r11
    rax = v7117;

    // 0x18223ff7b: sub r10, r11
    r10 = v7085;

    // 0x18223ff7e: sub r9, r11
    r9 = v7087;

    // 0x18223ff81: add rdi, r11
    rdi = v7103;

    // 0x18223ff84: mov rcx, r8
    rcx = v6916;

    // 0x18223ff8b: sub r10, rax
    r10 = v7127;

    // 0x18223ff8e: sub r9, rax
    r9 = v7135;

    // 0x18223ff91: add rdi, rax
    rdi = v7143;

    // 0x18223ff94: mov rbx, qword ptr [rbp - 8]
    rbx = v5860;

    // 0x18223ff9c: sub r9, r10
    r9 = v7165;

    // 0x18223ff9f: add rdi, r10
    rdi = v7173;

    // 0x18223ffa6: add rdi, r9
    rdi = v7195;

    // 0x18223ffb1: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3034;

    // 0x18223ffb8: mov r8, qword ptr [rbp - 0x10]
    r8 = v6557;

    // 0x18223ffbc: add r10, r8
    r10 = t85;

    // 0x18223ffbf: mov r9, qword ptr [rbp - 0x90]
    r9 = v2995;

    // 0x18223ffc6: sub r9, r10
    r9 = t86;

    // 0x18223ffcd: mov r11, rsi
    r11 = v7111;

    // 0x18223ffd0: add r8, r9
    r8 = v7228;

    // 0x18223ffdd: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2831;

    // 0x18223ffe4: imul rax, rdi
    rax = t87;

    // 0x18223ffe8: sub rdi, r10
    rdi = t88;

    // 0x18223ffeb: sub rdi, r9
    rdi = v7270;

    // 0x18223ffee: sub rax, r10
    rax = t89;

    // 0x18223fff1: sub rax, r9
    rax = v7286;

    // 0x18223fff4: add r9, r10
    r9 = v7230;

    // 0x18223fff7: neg r8
    r8 = t90;

    // 0x18223fffe: mov r10, rcx
    r10 = v7151;

    // 0x182240001: sub rdi, r8
    rdi = v7278;

    // 0x182240004: sub rax, r8
    rax = v7294;

    // 0x182240007: add r9, r8
    r9 = v7302;

    // 0x18224000e: sub rax, rdi
    rax = v7332;

    // 0x182240011: add r9, rdi
    r9 = v7340;

    // 0x182240018: add r9, rax
    r9 = v7360;

    // 0x182240023: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3982;

    // 0x18224002a: mov rax, r8
    rax = v7391;

    // 0x18224002d: mov r9, r14
    r9 = v7001;

    // 0x182240034: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3949;

    // 0x18224003b: sub rcx, rax
    rcx = v7401;

    // 0x182240042: mov rsi, rcx
    rsi = v7411;

    // 0x182240045: mov r14, qword ptr [rbp - 0x58]
    r14 = v6475;

    // 0x182240049: sub rdx, r14
    rdx = v6455;

    // 0x182240056: add rcx, rdx
    rcx = v7427;

    // 0x182240059: mov rdi, r11
    rdi = v7252;

    // 0x182240060: or rdi, r15
    rdi = v6694;

    // 0x182240063: or rdi, qword ptr [rbp - 0x20]
    rdi = v6300;

    // 0x182240067: sub r8, rax
    r8 = v7391;

    // 0x18224006a: sub r8, rsi
    r8 = v7457;

    // 0x182240071: add rax, qword ptr [rbp - 0x100]
    rax = v4003;

    // 0x182240078: add rax, rsi
    rax = v7477;

    // 0x18224007b: add rax, r8
    rax = v7485;

    // 0x182240086: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5590;

    // 0x18224008a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6065;

    // 0x18224008e: sub rdi, rsi
    rdi = t91;

    // 0x18224009b: add rax, rdi
    rax = t92;

    // 0x1822400a5: mov rdi, rsi
    rdi = v7534;

    // 0x1822400b9: add rsi, rax
    rsi = v7546;

    // 0x1822400d2: sub rdx, rcx
    rdx = v7419;

    // 0x1822400df: add rax, rdx
    rax = v7591;

    // 0x1822400e6: sub rdx, rax
    rdx = v7583;

    // 0x1822400f3: add rdi, rdx
    rdi = v7613;

    // 0x1822400fa: sub rdx, rdi
    rdx = v7605;

    // 0x182240107: add r9, rdx
    r9 = v7635;

    // 0x18224010e: add rsi, qword ptr [rbp - 0xe8]
    rsi = v3596;

    // 0x182240115: add rsi, qword ptr [rbp - 0x60]
    rsi = v7649;

    // 0x182240119: add rsi, r14
    rsi = v7657;

    // 0x18224011c: add rsi, rcx
    rsi = v7665;

    // 0x18224011f: add rsi, rax
    rsi = v7673;

    // 0x182240122: add rsi, rdi
    rsi = v7681;

    // 0x182240125: add rsi, r9
    rsi = v7689;

    // 0x182240140: pop rbp
    rbp = v2057;

    // 0x18221b20b: mov rsp, r12
    rsp = v6708;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6372;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6700;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6809;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6966;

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
    rcx = v7207;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7372;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7493;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7803;

    // 0x18005c632: mov rsi, rdx
    rsi = v7757;

    // 0x18005c635: imul rsi, r11
    rsi = t93;

    // 0x18005c639: mov rax, rsi
    rax = v7869;

    // 0x18005c63c: shr rax, 0x20
    rax = t94;

    // 0x18005c640: mov rcx, rsi
    rcx = v7869;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t95;

    // 0x18005c647: shr rax, cl
    rax = t96;

    // 0x18005c64a: xor rax, rsi
    rax = t97;

    // 0x18005c64d: imul rax, r11
    rax = t98;

    // 0x18005c651: xor rax, rdx
    rax = t99;

    // 0x18005c65e: imul rdx, rax
    rdx = t100;

    // 0x18005c66c: xor rcx, rdx
    rcx = t101;

    // 0x18005c67e: imul rax, rdx
    rax = t102;

    // 0x18005c68c: xor rsi, rax
    rsi = t103;

    // 0x18005c68f: mov r11, rcx
    r11 = v7924;

    // 0x18005c697: mov rax, r11
    rax = v7954;

    // 0x18005c69a: mul r10
    rax = t104;
    rdx = t105;

    // 0x18005c69d: div r8
    rax = t106;
    rdx = t107;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t108;
    *(uint8_t*)0x7fff001fee4e = t109;
    *(uint8_t*)0x7fff001fee4d = t110;
    *(uint8_t*)0x7fff001fee4c = t111;
    *(uint8_t*)0x7fff001fee4b = t112;
    *(uint8_t*)0x7fff001fee4a = t113;
    *(uint8_t*)0x7fff001fee49 = t114;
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
    *(uint8_t*)0x7fff001fee6f = t115;
    *(uint8_t*)0x7fff001fee6e = t116;
    *(uint8_t*)0x7fff001fee6d = t117;
    *(uint8_t*)0x7fff001fee6c = t118;
    *(uint8_t*)0x7fff001fee6b = t119;
    *(uint8_t*)0x7fff001fee6a = t120;
    *(uint8_t*)0x7fff001fee69 = t121;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t122;
    *(uint8_t*)0x7fff001fee76 = t123;
    *(uint8_t*)0x7fff001fee75 = t124;
    *(uint8_t*)0x7fff001fee74 = t125;
    *(uint8_t*)0x7fff001fee73 = t126;
    *(uint8_t*)0x7fff001fee72 = t127;
    *(uint8_t*)0x7fff001fee71 = t128;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t129;
    *(uint8_t*)0x7fff001fee7e = t130;
    *(uint8_t*)0x7fff001fee7d = t131;
    *(uint8_t*)0x7fff001fee7c = t132;
    *(uint8_t*)0x7fff001fee7b = t133;
    *(uint8_t*)0x7fff001fee7a = t134;
    *(uint8_t*)0x7fff001fee79 = t135;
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
    *(uint8_t*)0x7fff001fee97 = t136;
    *(uint8_t*)0x7fff001fee96 = t137;
    *(uint8_t*)0x7fff001fee95 = t138;
    *(uint8_t*)0x7fff001fee94 = t139;
    *(uint8_t*)0x7fff001fee93 = t140;
    *(uint8_t*)0x7fff001fee92 = t141;
    *(uint8_t*)0x7fff001fee91 = t142;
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
    *(uint8_t*)0x7fff001feeaf = t143;
    *(uint8_t*)0x7fff001feeae = t144;
    *(uint8_t*)0x7fff001feead = t145;
    *(uint8_t*)0x7fff001feeac = t146;
    *(uint8_t*)0x7fff001feeab = t147;
    *(uint8_t*)0x7fff001feeaa = t148;
    *(uint8_t*)0x7fff001feea9 = t149;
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
    *(uint8_t*)0x7fff001fef1f = t150;
    *(uint8_t*)0x7fff001fef1e = t151;
    *(uint8_t*)0x7fff001fef1d = t152;
    *(uint8_t*)0x7fff001fef1c = t153;
    *(uint8_t*)0x7fff001fef1b = t154;
    *(uint8_t*)0x7fff001fef1a = t155;
    *(uint8_t*)0x7fff001fef19 = t156;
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
    *(uint8_t*)0x7fff001fef5f = t157;
    *(uint8_t*)0x7fff001fef5e = t158;
    *(uint8_t*)0x7fff001fef5d = t159;
    *(uint8_t*)0x7fff001fef5c = t160;
    *(uint8_t*)0x7fff001fef5b = t161;
    *(uint8_t*)0x7fff001fef5a = t162;
    *(uint8_t*)0x7fff001fef59 = t163;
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
    *(uint8_t*)0x7fff001fef77 = t164;
    *(uint8_t*)0x7fff001fef76 = t165;
    *(uint8_t*)0x7fff001fef75 = t166;
    *(uint8_t*)0x7fff001fef74 = t167;
    *(uint8_t*)0x7fff001fef73 = t168;
    *(uint8_t*)0x7fff001fef72 = t169;
    *(uint8_t*)0x7fff001fef71 = t170;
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
    *(uint8_t*)0x7fff001fefa7 = t171;
    *(uint8_t*)0x7fff001fefa6 = t172;
    *(uint8_t*)0x7fff001fefa5 = t173;
    *(uint8_t*)0x7fff001fefa4 = t174;
    *(uint8_t*)0x7fff001fefa3 = t175;
    *(uint8_t*)0x7fff001fefa2 = t176;
    *(uint8_t*)0x7fff001fefa1 = t177;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t178;
    *(uint8_t*)0x7fff001fefae = t179;
    *(uint8_t*)0x7fff001fefad = t180;
    *(uint8_t*)0x7fff001fefac = t181;
    *(uint8_t*)0x7fff001fefab = t182;
    *(uint8_t*)0x7fff001fefaa = t183;
    *(uint8_t*)0x7fff001fefa9 = t184;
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
    *(uint8_t*)0x7fff001fee27 = t108;
    *(uint8_t*)0x7fff001fee26 = t109;
    *(uint8_t*)0x7fff001fee25 = t110;
    *(uint8_t*)0x7fff001fee24 = t111;
    *(uint8_t*)0x7fff001fee23 = t112;
    *(uint8_t*)0x7fff001fee22 = t113;
    *(uint8_t*)0x7fff001fee21 = t114;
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

    // 0x18221a3a9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822ef8aa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822ef8bb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18223f147: push rbp
    *(uint8_t*)0x7fff001fee37 = t164;
    *(uint8_t*)0x7fff001fee36 = t165;
    *(uint8_t*)0x7fff001fee35 = t166;
    *(uint8_t*)0x7fff001fee34 = t167;
    *(uint8_t*)0x7fff001fee33 = t168;
    *(uint8_t*)0x7fff001fee32 = t169;
    *(uint8_t*)0x7fff001fee31 = t170;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18223f156: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x7d;
    *(uint8_t*)0x7fff001fed8e = 0xee;
    *(uint8_t*)0x7fff001fed8d = 0xd5;
    *(uint8_t*)0x7fff001fed8c = 0xb4;
    *(uint8_t*)0x7fff001fed8b = 0x6a;
    *(uint8_t*)0x7fff001fed8a = 0x38;
    *(uint8_t*)0x7fff001fed89 = 0x5a;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x18223f162: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t185;
    *(uint8_t*)0x7fff001fee16 = t186;
    *(uint8_t*)0x7fff001fee15 = t187;
    *(uint8_t*)0x7fff001fee14 = t188;
    *(uint8_t*)0x7fff001fee13 = t189;
    *(uint8_t*)0x7fff001fee12 = t190;
    *(uint8_t*)0x7fff001fee11 = t191;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x18223f16b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x18223f174: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t192;
    *(uint8_t*)0x7fff001fecf6 = t193;
    *(uint8_t*)0x7fff001fecf5 = t194;
    *(uint8_t*)0x7fff001fecf4 = t195;
    *(uint8_t*)0x7fff001fecf3 = t196;
    *(uint8_t*)0x7fff001fecf2 = t197;
    *(uint8_t*)0x7fff001fecf1 = t198;
    *(uint64_t*)0x7fff001fecf0 = v2831;

    // 0x18223f180: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t199;
    *(uint8_t*)0x7fff001fed0e = t200;
    *(uint8_t*)0x7fff001fed0d = t201;
    *(uint8_t*)0x7fff001fed0c = t202;
    *(uint8_t*)0x7fff001fed0b = t203;
    *(uint8_t*)0x7fff001fed0a = t204;
    *(uint8_t*)0x7fff001fed09 = t205;
    *(uint64_t*)0x7fff001fed08 = v2844;

    // 0x18223f1a7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t206;
    *(uint8_t*)0x7fff001fed16 = t207;
    *(uint8_t*)0x7fff001fed15 = t208;
    *(uint8_t*)0x7fff001fed14 = t209;
    *(uint8_t*)0x7fff001fed13 = t210;
    *(uint8_t*)0x7fff001fed12 = t211;
    *(uint8_t*)0x7fff001fed11 = t212;
    *(uint64_t*)0x7fff001fed10 = v2857;

    // 0x18223f1ba: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc93a91e58d47bc99;

    // 0x18223f1c1: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2905;

    // 0x18223f1d1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc93a91e58d47bc9a;

    // 0x18223f1dd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t213;
    *(uint8_t*)0x7fff001fee0e = t214;
    *(uint8_t*)0x7fff001fee0d = t215;
    *(uint8_t*)0x7fff001fee0c = t216;
    *(uint8_t*)0x7fff001fee0b = t217;
    *(uint8_t*)0x7fff001fee0a = t218;
    *(uint8_t*)0x7fff001fee09 = t219;
    *(uint64_t*)0x7fff001fee08 = v2937;

    // 0x18223f1ed: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t220;
    *(uint8_t*)0x7fff001fed26 = t221;
    *(uint8_t*)0x7fff001fed25 = t222;
    *(uint8_t*)0x7fff001fed24 = t223;
    *(uint8_t*)0x7fff001fed23 = t224;
    *(uint8_t*)0x7fff001fed22 = t225;
    *(uint8_t*)0x7fff001fed21 = t226;
    *(uint64_t*)0x7fff001fed20 = v2956;

    // 0x18223f1fc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t227;
    *(uint8_t*)0x7fff001fed1e = t228;
    *(uint8_t*)0x7fff001fed1d = t229;
    *(uint8_t*)0x7fff001fed1c = t230;
    *(uint8_t*)0x7fff001fed1b = t231;
    *(uint8_t*)0x7fff001fed1a = t232;
    *(uint8_t*)0x7fff001fed19 = t233;
    *(uint64_t*)0x7fff001fed18 = v2969;

    // 0x18223f20b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t234;
    *(uint8_t*)0x7fff001fed06 = t235;
    *(uint8_t*)0x7fff001fed05 = t236;
    *(uint8_t*)0x7fff001fed04 = t237;
    *(uint8_t*)0x7fff001fed03 = t238;
    *(uint8_t*)0x7fff001fed02 = t239;
    *(uint8_t*)0x7fff001fed01 = t240;
    *(uint64_t*)0x7fff001fed00 = v2982;

    // 0x18223f21a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t241;
    *(uint8_t*)0x7fff001feda6 = t242;
    *(uint8_t*)0x7fff001feda5 = t243;
    *(uint8_t*)0x7fff001feda4 = t244;
    *(uint8_t*)0x7fff001feda3 = t245;
    *(uint8_t*)0x7fff001feda2 = t246;
    *(uint8_t*)0x7fff001feda1 = t247;
    *(uint64_t*)0x7fff001feda0 = v2995;

    // 0x18223f229: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3008;

    // 0x18223f238: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t248;
    *(uint8_t*)0x7fff001fecfe = t249;
    *(uint8_t*)0x7fff001fecfd = t250;
    *(uint8_t*)0x7fff001fecfc = t251;
    *(uint8_t*)0x7fff001fecfb = t252;
    *(uint8_t*)0x7fff001fecfa = t253;
    *(uint8_t*)0x7fff001fecf9 = t254;
    *(uint64_t*)0x7fff001fecf8 = v3021;

    // 0x18223f247: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t255;
    *(uint8_t*)0x7fff001fed96 = t256;
    *(uint8_t*)0x7fff001fed95 = t257;
    *(uint8_t*)0x7fff001fed94 = t258;
    *(uint8_t*)0x7fff001fed93 = t259;
    *(uint8_t*)0x7fff001fed92 = t260;
    *(uint8_t*)0x7fff001fed91 = t261;
    *(uint64_t*)0x7fff001fed90 = v3034;

    // 0x18223f256: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3047;

    // 0x18223f27a: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223f297: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223f2c8: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xfba97d2f66cebfe0;

    // 0x18223f2e6: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x18;

    // 0x18223f2fa: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223f371: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3a;
    *(uint64_t*)0x18 = v3418;

    // 0x18223f3b3: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3493;

    // 0x18223f42e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xce;
    *(uint8_t*)0x7fff001fed5e = 0xbb;
    *(uint8_t*)0x7fff001fed5d = 0x44;
    *(uint8_t*)0x7fff001fed5c = 0xf1;
    *(uint8_t*)0x7fff001fed5b = 0x9e;
    *(uint8_t*)0x7fff001fed5a = 0x1;
    *(uint8_t*)0x7fff001fed59 = 0x1f;
    *(uint64_t*)0x7fff001fed58 = v3620;

    // 0x18223f442: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x26;
    *(uint8_t*)0x7fff001fed3e = 0x7f;
    *(uint8_t*)0x7fff001fed3d = 0x5c;
    *(uint8_t*)0x7fff001fed3c = 0x5d;
    *(uint8_t*)0x7fff001fed3b = 0xd1;
    *(uint8_t*)0x7fff001fed3a = 0x57;
    *(uint8_t*)0x7fff001fed39 = 0x54;
    *(uint64_t*)0x7fff001fed38 = v3659;

    // 0x18223f4a2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3763;

    // 0x18223f4b7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x3b;
    *(uint8_t*)0x7fff001fed2a = 0xc3;
    *(uint8_t*)0x7fff001fed29 = 0xe6;
    *(uint64_t*)0x7fff001fed28 = v3784;

    // 0x18223f4d1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb5b2716759e963c8;

    // 0x18223f4d7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3832;

    // 0x18223f4fe: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xbd;
    *(uint64_t*)0x7fff001fed48 = v3596;

    // 0x18223f53f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xa8;
    *(uint8_t*)0x7fff001fed46 = 0x7f;
    *(uint8_t*)0x7fff001fed45 = 0x5c;
    *(uint8_t*)0x7fff001fed44 = 0xb4;
    *(uint8_t*)0x7fff001fed43 = 0x6d;
    *(uint8_t*)0x7fff001fed42 = 0xf5;
    *(uint8_t*)0x7fff001fed41 = 0x94;
    *(uint64_t*)0x7fff001fed40 = v3949;

    // 0x18223f55a: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x8;
    *(uint8_t*)0x7fff001fed52 = 0x20;
    *(uint8_t*)0x7fff001fed51 = 0xab;
    *(uint64_t*)0x7fff001fed50 = v3982;

    // 0x18223f56e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0xf7;
    *(uint8_t*)0x7fff001fed32 = 0xdf;
    *(uint8_t*)0x7fff001fed31 = 0x54;
    *(uint64_t*)0x7fff001fed30 = v4003;

    // 0x18223f575: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3205;

    // 0x18223f58d: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v4059;

    // 0x18223f5ab: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xae;
    *(uint8_t*)0x7fff001fed76 = 0xee;
    *(uint8_t*)0x7fff001fed75 = 0x3f;
    *(uint8_t*)0x7fff001fed74 = 0x80;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0x43;
    *(uint8_t*)0x7fff001fed71 = 0x9e;
    *(uint64_t*)0x7fff001fed70 = v2859;

    // 0x18223f5d6: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3426;

    // 0x18223f5de: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4152;

    // 0x18223f606: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t262;
    *(uint8_t*)0x7fff001fedee = t263;
    *(uint8_t*)0x7fff001feded = t264;
    *(uint8_t*)0x7fff001fedec = t265;
    *(uint8_t*)0x7fff001fedeb = t266;
    *(uint8_t*)0x7fff001fedea = t267;
    *(uint8_t*)0x7fff001fede9 = t268;
    *(uint64_t*)0x7fff001fede8 = v4217;

    // 0x18223f63c: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x18223f6d4: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4458;

    // 0x18223f6ed: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4496;

    // 0x18223f722: mov qword ptr [r10 + rcx], rdi
    *(uint8_t*)0x7 = 0xd0;
    *(uint8_t*)0x6 = 0xaa;
    *(uint8_t*)0x5 = 0xcb;
    *(uint8_t*)0x4 = 0x28;
    *(uint8_t*)0x3 = 0x1d;
    *(uint8_t*)0x2 = 0x17;
    *(uint8_t*)0x1 = 0x2e;
    *(uint64_t*)0x0 = v4551;

    // 0x18223f742: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4600;

    // 0x18223f77e: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x1821d3a37 = 0x0;
    *(uint8_t*)0x1821d3a36 = 0x0;
    *(uint8_t*)0x1821d3a35 = 0x0;
    *(uint8_t*)0x1821d3a34 = 0x0;
    *(uint8_t*)0x1821d3a33 = 0x3b;
    *(uint8_t*)0x1821d3a32 = 0xc3;
    *(uint8_t*)0x1821d3a31 = 0xe6;
    *(uint64_t*)0x1821d3a30 = v3803;

    // 0x18223f798: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa1df91b0837dcc79;

    // 0x18223f79e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4717;

    // 0x18223f7b2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4734;

    // 0x18223f873: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4951;

    // 0x18223f8c2: mov qword ptr [rcx + r11], r9
    *(uint8_t*)0x1821d3a3f = 0x0;
    *(uint8_t*)0x1821d3a3e = 0x0;
    *(uint8_t*)0x1821d3a3d = 0x0;
    *(uint8_t*)0x1821d3a3c = 0x0;
    *(uint8_t*)0x1821d3a3b = 0xf7;
    *(uint8_t*)0x1821d3a3a = 0xdf;
    *(uint8_t*)0x1821d3a39 = 0x54;
    *(uint64_t*)0x1821d3a38 = v5034;

    // 0x18223f8df: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1dabd845c1f5518;

    // 0x18223f915: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5135;

    // 0x18223fa3e: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5491;

    // 0x18223fa56: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5519;

    // 0x18223fa8c: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x72;
    *(uint8_t*)0x7fff001fedc6 = 0x56;
    *(uint8_t*)0x7fff001fedc5 = 0xa0;
    *(uint8_t*)0x7fff001fedc4 = 0x20;
    *(uint8_t*)0x7fff001fedc3 = 0x83;
    *(uint8_t*)0x7fff001fedc2 = 0x1c;
    *(uint8_t*)0x7fff001fedc1 = 0x8;
    *(uint64_t*)0x7fff001fedc0 = v5590;

    // 0x18223fb79: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5860;

    // 0x18223fbc3: cmp r15, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x18223fbd2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5965;

    // 0x18223fbf7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5988;

    // 0x18223fc38: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t270;
    *(uint8_t*)0x7fff001fee0e = t271;
    *(uint8_t*)0x7fff001fee0d = t272;
    *(uint8_t*)0x7fff001fee0c = t273;
    *(uint8_t*)0x7fff001fee0b = t274;
    *(uint8_t*)0x7fff001fee0a = t275;
    *(uint8_t*)0x7fff001fee09 = t276;
    *(uint64_t*)0x7fff001fee08 = v6065;

    // 0x18223fc76: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6007;

    // 0x18223fc83: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x25;
    *(uint8_t*)0x7fff001fedee = 0x2e;
    *(uint8_t*)0x7fff001feded = 0xf3;
    *(uint8_t*)0x7fff001fedec = 0x97;
    *(uint8_t*)0x7fff001fedeb = 0x53;
    *(uint8_t*)0x7fff001fedea = 0x4f;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v6170;

    // 0x18223fce9: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x75;
    *(uint8_t*)0x7fff001fedf6 = 0x46;
    *(uint8_t*)0x7fff001fedf5 = 0xbb;
    *(uint8_t*)0x7fff001fedf4 = 0x73;
    *(uint8_t*)0x7fff001fedf3 = 0x68;
    *(uint8_t*)0x7fff001fedf2 = 0x93;
    *(uint8_t*)0x7fff001fedf1 = 0xea;
    *(uint64_t*)0x7fff001fedf0 = v6283;

    // 0x18223fcfb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6300;

    // 0x18223fd05: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6320;

    // 0x18223fd2e: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = 0x25;
    *(uint8_t*)0x7fff001fee46 = 0x2e;
    *(uint8_t*)0x7fff001fee45 = 0xf3;
    *(uint8_t*)0x7fff001fee44 = 0x97;
    *(uint8_t*)0x7fff001fee43 = 0x53;
    *(uint8_t*)0x7fff001fee42 = 0x4f;
    *(uint8_t*)0x7fff001fee41 = 0x3d;
    *(uint64_t*)0x7fff001fee40 = v6178;

    // 0x18223fd31: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
    *(uint64_t*)0x7fff001fee48 = v6372;

    // 0x18223fd6b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6440;

    // 0x18223fd87: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6475;

    // 0x18223fd8e: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6490;

    // 0x18223fdce: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
    *(uint64_t*)0x7fff001fee20 = v6557;

    // 0x18223fe31: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t291;
    *(uint8_t*)0x7fff001fee76 = t292;
    *(uint8_t*)0x7fff001fee75 = t293;
    *(uint8_t*)0x7fff001fee74 = t294;
    *(uint8_t*)0x7fff001fee73 = t295;
    *(uint8_t*)0x7fff001fee72 = t296;
    *(uint8_t*)0x7fff001fee71 = t297;
    *(uint64_t*)0x7fff001fee70 = v6700;

    // 0x18223fe8e: mov qword ptr [r12 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t298;
    *(uint8_t*)0x7fff001fee96 = t299;
    *(uint8_t*)0x7fff001fee95 = t300;
    *(uint8_t*)0x7fff001fee94 = t301;
    *(uint8_t*)0x7fff001fee93 = t302;
    *(uint8_t*)0x7fff001fee92 = t303;
    *(uint8_t*)0x7fff001fee91 = t304;
    *(uint64_t*)0x7fff001fee90 = v6809;

    // 0x18223fee8: mov qword ptr [r12 + 0x68], rdi
    *(uint8_t*)0x7fff001feeaf = t305;
    *(uint8_t*)0x7fff001feeae = t306;
    *(uint8_t*)0x7fff001feead = t307;
    *(uint8_t*)0x7fff001feeac = t308;
    *(uint8_t*)0x7fff001feeab = t309;
    *(uint8_t*)0x7fff001feeaa = t310;
    *(uint8_t*)0x7fff001feea9 = t311;
    *(uint64_t*)0x7fff001feea8 = v6966;

    // 0x18223ffa9: mov qword ptr [r12 + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x3b;
    *(uint8_t*)0x7fff001fefa2 = 0xc3;
    *(uint8_t*)0x7fff001fefa1 = 0xe6;
    *(uint64_t*)0x7fff001fefa0 = v7207;

    // 0x18224001b: mov qword ptr [r12 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t312;
    *(uint8_t*)0x7fff001fefae = t313;
    *(uint8_t*)0x7fff001fefad = t314;
    *(uint8_t*)0x7fff001fefac = t315;
    *(uint8_t*)0x7fff001fefab = t316;
    *(uint8_t*)0x7fff001fefaa = t317;
    *(uint8_t*)0x7fff001fefa9 = t318;
    *(uint64_t*)0x7fff001fefa8 = v7372;

    // 0x18224007e: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xf7;
    *(uint8_t*)0x7fff001fefca = 0xdf;
    *(uint8_t*)0x7fff001fefc9 = 0x54;
    *(uint64_t*)0x7fff001fefc8 = v7493;

    // 0x1822400bc: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x38;
    *(uint8_t*)0x7fff001fefde = 0x99;
    *(uint8_t*)0x7fff001fefdd = 0x17;
    *(uint8_t*)0x7fff001fefdc = 0xa1;
    *(uint8_t*)0x7fff001fefdb = 0x5f;
    *(uint8_t*)0x7fff001fefda = 0x97;
    *(uint8_t*)0x7fff001fefd9 = 0xf6;
    *(uint64_t*)0x7fff001fefd8 = v7558;

    // 0x18221b20e: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x18221b213;

    // 0x18221b21b: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x18221b220;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t319;
    *(uint8_t*)0x7fff001feff6 = t320;
    *(uint8_t*)0x7fff001feff5 = t321;
    *(uint8_t*)0x7fff001feff4 = t322;
    *(uint8_t*)0x7fff001feff3 = t323;
    *(uint8_t*)0x7fff001feff2 = t324;
    *(uint8_t*)0x7fff001feff1 = t325;
    *(uint64_t*)0x7fff001feff0 = v7793;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t326;
    *(uint8_t*)0x7fff001fefee = t327;
    *(uint8_t*)0x7fff001fefed = t328;
    *(uint8_t*)0x7fff001fefec = t329;
    *(uint8_t*)0x7fff001fefeb = t330;
    *(uint8_t*)0x7fff001fefea = t331;
    *(uint8_t*)0x7fff001fefe9 = t332;
    *(uint64_t*)0x7fff001fefe8 = v7783;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t333;
    *(uint8_t*)0x7fff001fefe6 = t334;
    *(uint8_t*)0x7fff001fefe5 = t335;
    *(uint8_t*)0x7fff001fefe4 = t336;
    *(uint8_t*)0x7fff001fefe3 = t337;
    *(uint8_t*)0x7fff001fefe2 = t338;
    *(uint8_t*)0x7fff001fefe1 = t339;
    *(uint64_t*)0x7fff001fefe0 = v7749;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7805;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t340;
```
