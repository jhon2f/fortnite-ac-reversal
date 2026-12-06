# Devirtualized pseudocode — chain bdll_180393145

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180393145` |
| seed | `0x5c78f6d55b0a0d0` |
| insns_emulated | `3631` |
| expected_insns | `584` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681d9f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 613 |
| raw mem_writes | 6891 |
| stmts after lifting | 1760 |
| constant-only writes before fold | 1064 |
| constant-only writes after fold  | 1064 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 553 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.78 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681da1
```

## CSE common sub-expressions

```
    t1 = (v2863 & v2861)
    t2 = (0x1c + v2805)
    t3 = (v2872 & v2861)
    t4 = (v2805 >> 0x24)
    t5 = zext<?>(v2896)
    t6 = zext<?>(v2899)
    t7 = (v2900 << 0x24)
    t8 = (v2910 | v2874)
    t9 = (v2924 - v2908)
   t10 = (v2926 - v2822)
   t11 = (v2964 + v2956)
   t12 = (v2988 + v2908)
   t13 = (v3133 + v3200)
   t14 = (v2917 - v3251)
   t15 = (v3396 + 0x20)
   t16 = (v3398 & v3406)
   t17 = zext<?>(v3423)
   t18 = (v3424 << 0x24)
   t19 = (v3432 | v3408)
   t20 = (v3446 - v3448)
   t21 = (v3450 - v3389)
   t22 = (v3466 + v3458)
   t23 = (v3389 + v3448)
   t24 = zext<?>(v3569)
   t25 = zext<?>(v3590)
   t26 = zext<?>(v3595)
   t27 = zext<?>(v3603)
   t28 = zext<?>(v3611)
   t29 = (v3439 - v3378)
   t30 = zext<?>(v3684)
   t31 = zext<?>(v3687)
   t32 = concat(0x0, extract<15:0>(v3687))
   t33 = zext<?>(v3743)
   t34 = zext<?>(v3752)
   t35 = zext<?>(v3760)
   t36 = (v4776 - v4778)
   t37 = (v4840 & v4842)
   t38 = (v4844 + v4844)
   t39 = (v4859 + v4842)
   t40 = (v4861 - v4851)
   t41 = (v4893 & v4895)
   t42 = (v4869 & v4895)
   t43 = (v4911 >> 0x24)
   t44 = (v4842 >> 0x23)
   t45 = zext<?>(v4927)
   t46 = zext<?>(v4943)
   t47 = (v4871 & v4895)
   t48 = zext<?>(v4967)
   t49 = zext<?>(v4976)
   t50 = (v4977 << 0x24)
   t51 = (v5003 + v4985)
   t52 = (v5174 - v5176)
   t53 = (v5190 - v5176)
   t54 = (v5919 * v5917)
   t55 = (v5925 >> 0x20)
   t56 = (v5934 >> 0x3c)
   t57 = (v5927 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
   t58 = (v5921 ^ v5943)
   t59 = (v5981 * v5917)
   t60 = (v5988 ^ v5755)
   t61 = (v6043 * v5992)
   t62 = (v6049 ^ v6045)
   t63 = zext<?>(v6071)
   t64 = (v6081 * v5992)
   t65 = (v6087 ^ v6083)
   t66 = (((~(v6136) & ~(v6140)) == 1) ? v6089 : v6132)
   t67 = (v6144 * v5992)
   t68 = (v6150 ^ v5755)
   t69 = (v6163 ^ v6146)
   t70 = (v6177 * v5992)
   t71 = (v6183 - v6179)
   t72 = extract<63:56>(v2059)
   t73 = extract<55:48>(v2059)
   t74 = extract<47:40>(v2059)
   t75 = extract<39:32>(v2059)
   t76 = extract<31:24>(v2059)
   t77 = extract<23:16>(v2059)
   t78 = extract<15:8>(v2059)
   t79 = extract<63:56>(v2050)
   t80 = extract<55:48>(v2050)
   t81 = extract<47:40>(v2050)
   t82 = extract<39:32>(v2050)
   t83 = extract<31:24>(v2050)
   t84 = extract<23:16>(v2050)
   t85 = extract<15:8>(v2050)
   t86 = extract<63:56>(v2056)
   t87 = extract<55:48>(v2056)
   t88 = extract<47:40>(v2056)
   t89 = extract<39:32>(v2056)
   t90 = extract<31:24>(v2056)
   t91 = extract<23:16>(v2056)
   t92 = extract<15:8>(v2056)
   t93 = extract<63:56>(v2048)
   t94 = extract<55:48>(v2048)
   t95 = extract<47:40>(v2048)
   t96 = extract<39:32>(v2048)
   t97 = extract<31:24>(v2048)
   t98 = extract<23:16>(v2048)
   t99 = extract<15:8>(v2048)
  t100 = extract<63:56>(v2049)
  t101 = extract<55:48>(v2049)
  t102 = extract<47:40>(v2049)
  t103 = extract<39:32>(v2049)
  t104 = extract<31:24>(v2049)
  t105 = extract<23:16>(v2049)
  t106 = extract<15:8>(v2049)
  t107 = extract<63:56>(v2055)
  t108 = extract<55:48>(v2055)
  t109 = extract<47:40>(v2055)
  t110 = extract<39:32>(v2055)
  t111 = extract<31:24>(v2055)
  t112 = extract<23:16>(v2055)
  t113 = extract<15:8>(v2055)
  t114 = extract<63:56>(v2054)
  t115 = extract<55:48>(v2054)
  t116 = extract<47:40>(v2054)
  t117 = extract<39:32>(v2054)
  t118 = extract<31:24>(v2054)
  t119 = extract<23:16>(v2054)
  t120 = extract<15:8>(v2054)
  t121 = extract<63:56>(v2051)
  t122 = extract<55:48>(v2051)
  t123 = extract<47:40>(v2051)
  t124 = extract<39:32>(v2051)
  t125 = extract<31:24>(v2051)
  t126 = extract<23:16>(v2051)
  t127 = extract<15:8>(v2051)
  t128 = extract<63:56>(v2247)
  t129 = extract<55:48>(v2247)
  t130 = extract<47:40>(v2247)
  t131 = extract<39:32>(v2247)
  t132 = extract<31:24>(v2247)
  t133 = extract<23:16>(v2247)
  t134 = extract<15:8>(v2247)
  t135 = extract<63:56>(v2058)
  t136 = extract<55:48>(v2058)
  t137 = extract<47:40>(v2058)
  t138 = extract<39:32>(v2058)
  t139 = extract<31:24>(v2058)
  t140 = extract<23:16>(v2058)
  t141 = extract<15:8>(v2058)
  t142 = extract<63:56>(v2053)
  t143 = extract<55:48>(v2053)
  t144 = extract<47:40>(v2053)
  t145 = extract<39:32>(v2053)
  t146 = extract<31:24>(v2053)
  t147 = extract<23:16>(v2053)
  t148 = extract<15:8>(v2053)
  t149 = extract<63:56>(v2057)
  t150 = extract<55:48>(v2057)
  t151 = extract<47:40>(v2057)
  t152 = extract<39:32>(v2057)
  t153 = extract<31:24>(v2057)
  t154 = extract<23:16>(v2057)
  t155 = extract<15:8>(v2057)
  t156 = extract<63:56>(v2805)
  t157 = extract<55:48>(v2805)
  t158 = extract<47:40>(v2805)
  t159 = extract<39:32>(v2805)
  t160 = extract<31:24>(v2805)
  t161 = extract<23:16>(v2805)
  t162 = extract<15:8>(v2805)
  t163 = extract<63:56>(v2848)
  t164 = extract<55:48>(v2848)
  t165 = extract<47:40>(v2848)
  t166 = extract<39:32>(v2848)
  t167 = extract<31:24>(v2848)
  t168 = extract<23:16>(v2848)
  t169 = extract<15:8>(v2848)
  t170 = (v2874 - v2865)
  t171 = extract<31:0>(v2881)
  t172 = (v2896 + zext<?>(v2890))
  t173 = extract<63:56>(v2908)
  t174 = extract<55:48>(v2908)
  t175 = extract<47:40>(v2908)
  t176 = extract<39:32>(v2908)
  t177 = extract<31:24>(v2908)
  t178 = extract<23:16>(v2908)
  t179 = extract<15:8>(v2908)
  t180 = extract<63:56>(v3014)
  t181 = extract<55:48>(v3014)
  t182 = extract<47:40>(v3014)
  t183 = extract<39:32>(v3014)
  t184 = extract<31:24>(v3014)
  t185 = extract<23:16>(v3014)
  t186 = extract<15:8>(v3014)
  t187 = extract<63:56>(v3040)
  t188 = extract<55:48>(v3040)
  t189 = extract<47:40>(v3040)
  t190 = extract<39:32>(v3040)
  t191 = extract<31:24>(v3040)
  t192 = extract<23:16>(v3040)
  t193 = extract<15:8>(v3040)
  t194 = extract<63:56>(v3066)
  t195 = extract<55:48>(v3066)
  t196 = extract<47:40>(v3066)
  t197 = extract<39:32>(v3066)
  t198 = extract<31:24>(v3066)
  t199 = extract<23:16>(v3066)
  t200 = extract<15:8>(v3066)
  t201 = extract<63:56>(v3079)
  t202 = extract<55:48>(v3079)
  t203 = extract<47:40>(v3079)
  t204 = extract<39:32>(v3079)
  t205 = extract<31:24>(v3079)
  t206 = extract<23:16>(v3079)
  t207 = extract<15:8>(v3079)
  t208 = extract<63:56>(v3092)
  t209 = extract<55:48>(v3092)
  t210 = extract<47:40>(v3092)
  t211 = extract<39:32>(v3092)
  t212 = extract<31:24>(v3092)
  t213 = extract<23:16>(v3092)
  t214 = extract<15:8>(v3092)
  t215 = extract<63:56>(v3232)
  t216 = extract<55:48>(v3232)
  t217 = extract<47:40>(v3232)
  t218 = extract<39:32>(v3232)
  t219 = extract<31:24>(v3232)
  t220 = extract<23:16>(v3232)
  t221 = extract<15:8>(v3232)
  t222 = (v3408 - 0x20)
  t223 = (extract<31:0>(v2881) + zext<?>(v3417))
  t224 = extract<31:0>(v3560)
  t225 = (v3590 & 0xfffff)
  t226 = (v3569 & 0xfffff)
  t227 = (v3684 >> 0x14)
  t228 = extract<31:0>(v3735)
  t229 = (v3743 << 0x14)
  t230 = (v3752 | v3611)
  t231 = extract<31:24>(v3760)
  t232 = extract<23:16>(v3760)
  t233 = extract<15:8>(v3760)
  t234 = extract<7:0>(v3760)
  t235 = extract<63:56>(v4808)
  t236 = extract<55:48>(v4808)
  t237 = extract<47:40>(v4808)
  t238 = extract<39:32>(v4808)
  t239 = extract<31:24>(v4808)
  t240 = extract<23:16>(v4808)
  t241 = extract<15:8>(v4808)
  t242 = (extract<31:0>(v4920) & 0x6e42e11)
  t243 = (v4904 - v4897)
  t244 = (extract<31:0>(v4913) + zext<?>(v4937))
  t245 = (v4904 - v4952)
  t246 = (v4943 - (v4927 + zext<?>(v4961)))
  t247 = (v4967 + 0xb721708)
  t248 = extract<63:56>(v5220)
  t249 = extract<55:48>(v5220)
  t250 = extract<47:40>(v5220)
  t251 = extract<39:32>(v5220)
  t252 = extract<31:24>(v5220)
  t253 = extract<23:16>(v5220)
  t254 = extract<15:8>(v5220)
  t255 = extract<63:56>(v5749)
  t256 = extract<55:48>(v5749)
  t257 = extract<47:40>(v5749)
  t258 = extract<39:32>(v5749)
  t259 = extract<31:24>(v5749)
  t260 = extract<23:16>(v5749)
  t261 = extract<15:8>(v5749)
  t262 = extract<63:56>(v5753)
  t263 = extract<55:48>(v5753)
  t264 = extract<47:40>(v5753)
  t265 = extract<39:32>(v5753)
  t266 = extract<31:24>(v5753)
  t267 = extract<23:16>(v5753)
  t268 = extract<15:8>(v5753)
  t269 = extract<63:56>(v5773)
  t270 = extract<55:48>(v5773)
  t271 = extract<47:40>(v5773)
  t272 = extract<39:32>(v5773)
  t273 = extract<31:24>(v5773)
  t274 = extract<23:16>(v5773)
  t275 = extract<15:8>(v5773)
  t276 = extract<63:56>(v5769)
  t277 = extract<55:48>(v5769)
  t278 = extract<47:40>(v5769)
  t279 = extract<39:32>(v5769)
  t280 = extract<31:24>(v5769)
  t281 = extract<23:16>(v5769)
  t282 = extract<15:8>(v5769)
  t283 = extract<63:56>(v5727)
  t284 = extract<55:48>(v5727)
  t285 = extract<47:40>(v5727)
  t286 = extract<39:32>(v5727)
  t287 = extract<31:24>(v5727)
  t288 = extract<23:16>(v5727)
  t289 = extract<15:8>(v5727)
  t290 = extract<63:56>(v5783)
  t291 = extract<55:48>(v5783)
  t292 = extract<47:40>(v5783)
  t293 = extract<39:32>(v5783)
  t294 = extract<31:24>(v5783)
  t295 = extract<23:16>(v5783)
  t296 = extract<15:8>(v5783)
  t297 = extract<63:56>(v5761)
  t298 = extract<55:48>(v5761)
  t299 = extract<47:40>(v5761)
  t300 = extract<39:32>(v5761)
  t301 = extract<31:24>(v5761)
  t302 = extract<23:16>(v5761)
  t303 = extract<15:8>(v5761)
  t304 = extract<63:56>(v5909)
  t305 = extract<55:48>(v5909)
  t306 = extract<47:40>(v5909)
  t307 = extract<39:32>(v5909)
  t308 = extract<31:24>(v5909)
  t309 = extract<23:16>(v5909)
  t310 = extract<15:8>(v5909)
  t311 = extract<31:0>(v6051)
  t312 = -(v6098)
  t313 = extract<63:56>(v5755)
  t314 = extract<55:48>(v5755)
  t315 = extract<47:40>(v5755)
  t316 = extract<39:32>(v5755)
  t317 = extract<31:24>(v5755)
  t318 = extract<23:16>(v5755)
  t319 = extract<15:8>(v5755)
  t320 = extract<7:0>(v6179)
  t321 = (0x2 * extract<7:0>(v6179))
  t322 = (0x3 * extract<7:0>(v6179))
  t323 = (0x4 * extract<7:0>(v6179))
  t324 = (0x5 * extract<7:0>(v6179))
  t325 = (0x6 * extract<7:0>(v6179))
  t326 = (0x7 * extract<7:0>(v6179))
  t327 = (0x8 * extract<7:0>(v6179))
  t328 = (0x9 * extract<7:0>(v6179))
  t329 = (0xa * extract<7:0>(v6179))
  t330 = (0xb * extract<7:0>(v6179))
  t331 = (0xc * extract<7:0>(v6179))
  t332 = (0xd * extract<7:0>(v6179))
  t333 = (0xe * extract<7:0>(v6179))
  t334 = (0xf * extract<7:0>(v6179))
  t335 = (0x10 * extract<7:0>(v6179))
  t336 = (0x11 * extract<7:0>(v6179))
  t337 = (0x12 * extract<7:0>(v6179))
  t338 = (0x13 * extract<7:0>(v6179))
  t339 = (0x14 * extract<7:0>(v6179))
  t340 = (0x15 * extract<7:0>(v6179))
  t341 = (0x16 * extract<7:0>(v6179))
  t342 = (0x17 * extract<7:0>(v6179))
  t343 = (0x18 * extract<7:0>(v6179))
  t344 = (0x19 * extract<7:0>(v6179))
  t345 = (0x1a * extract<7:0>(v6179))
  t346 = (0x1b * extract<7:0>(v6179))
  t347 = (0x1c * extract<7:0>(v6179))
  t348 = (0x1d * extract<7:0>(v6179))
  t349 = (0x1e * extract<7:0>(v6179))
  t350 = (0x1f * extract<7:0>(v6179))
  t351 = (0x20 * extract<7:0>(v6179))
  t352 = (0x21 * extract<7:0>(v6179))
  t353 = (0x22 * extract<7:0>(v6179))
  t354 = (0x23 * extract<7:0>(v6179))
  t355 = (0x24 * extract<7:0>(v6179))
  t356 = (0x25 * extract<7:0>(v6179))
  t357 = (0x26 * extract<7:0>(v6179))
  t358 = (0x27 * extract<7:0>(v6179))
  t359 = (0x28 * extract<7:0>(v6179))
  t360 = (0x29 * extract<7:0>(v6179))
  t361 = (0x2a * extract<7:0>(v6179))
  t362 = (0x2b * extract<7:0>(v6179))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813b9417: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18002f8e9: mov rbp, rsp
    rbp = v2770;

    // 0x18002f8f3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18002f8fe: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x18002f907: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18002f930: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18002f946: mov rax, r15
    rax = v2805;

    // 0x18002f949: and rax, rdx
    rax = t1;

    // 0x18002f94c: lea rcx, [r15 + 0x1c]
    rcx = t2;

    // 0x18002f950: and rcx, rdx
    rcx = t3;

    // 0x18002f953: shr r15, 0x24
    r15 = t4;

    // 0x18002f95a: mov ebx, r15d
    rbx = t5;

    // 0x18002f95d: adc ebx, 0
    rbx = t6;

    // 0x18002f960: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x18002f968: shl rbx, 0x24
    rbx = t7;

    // 0x18002f96c: or rbx, rcx
    rbx = t8;

    // 0x18002f96f: mov rcx, rbx
    rcx = v2917;

    // 0x18002f972: sub rcx, rdi
    rcx = t9;

    // 0x18002f97d: sub rcx, rsi
    rcx = t10;

    // 0x18002f98a: add rax, rcx
    rax = t11;

    // 0x18002f99e: mov rsi, rcx
    rsi = v2980;

    // 0x18002f9a5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18002f9ae: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18002f9c9: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18002f9d5: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x18002f9e1: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18002f9ed: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18002f9fc: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18002fa0b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18002fa29: lea rcx, [rsi + rdi]
    rcx = t12;

    // 0x18002fa2d: mov r11, qword ptr [r12 + 0x80]
    r11 = v2049;

    // 0x18002fa74: mov r12, rsi
    r12 = v3190;

    // 0x18002fa7b: add r11, r10
    r11 = t13;

    // 0x18002fa89: sub rbx, rsi
    rbx = t14;

    // 0x18002fadb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2805;

    // 0x18002fadf: add rcx, 0x20
    rcx = t15;

    // 0x18002faed: and rcx, rdx
    rcx = t16;

    // 0x18002faf4: adc r15d, 0
    r15 = t17;

    // 0x18002faf8: shl r15, 0x24
    r15 = t18;

    // 0x18002fafc: or r15, rcx
    r15 = t19;

    // 0x18002faff: mov rcx, r15
    rcx = v3439;

    // 0x18002fb02: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2908;

    // 0x18002fb06: sub rcx, rsi
    rcx = t20;

    // 0x18002fb09: sub rcx, rax
    rcx = t21;

    // 0x18002fb16: add rdx, rcx
    rdx = t22;

    // 0x18002fb19: add rax, rsi
    rax = t23;

    // 0x18002fb20: add rax, rdx
    rax = v3476;

    // 0x18002fb44: mov rcx, rax
    rcx = v3514;

    // 0x18002fb5b: mov r14, qword ptr [rbp - 0x30]
    r14 = v3066;

    // 0x18002fb62: lea eax, [rdi + r14]
    rax = t24;

    // 0x18002fb66: mov edx, eax
    rdx = t24;

    // 0x18002fb68: sub eax, ecx
    rax = t24;

    // 0x18002fb6a: sub eax, ecx
    rax = t24;

    // 0x18002fb6c: mov esi, r14d
    rsi = t25;

    // 0x18002fb75: and esi, r8d
    rsi = t26;

    // 0x18002fb78: and edx, r8d
    rdx = t27;

    // 0x18002fb7b: and eax, r8d
    rax = t28;

    // 0x18002fb7e: mov r8, rdi
    r8 = v3498;

    // 0x18002fb9c: sub r15, r11
    r15 = t29;

    // 0x18002fba3: mov edi, r14d
    rdi = t30;

    // 0x18002fba6: shr edi, 0x14
    rdi = t31;

    // 0x18002fbba: adc bx, di
    rbx = t32;

    // 0x18002fbbd: sub ebx, ecx
    rbx = t33;

    // 0x18002fbbf: shl ebx, 0x14
    rbx = t34;

    // 0x18002fbc2: or ebx, eax
    rbx = t35;

    // 0x18002fbd2: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2818;

    // 0x18002fbd9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3001;

    // 0x18002fbdd: mov rdi, qword ptr [rbp - 8]
    rdi = v3053;

    // 0x18002fc0b: add rax, rdx
    rax = v3837;

    // 0x18002fc3a: mov r8, qword ptr [rbp - 0x10]
    r8 = v2980;

    // 0x18002fc4e: mov rdx, rsi
    rdx = v3777;

    // 0x18002fc51: mov rsi, r14
    rsi = v3855;

    // 0x18002fc75: add rsi, rdi
    rsi = v3927;

    // 0x18002fc7c: mov r12, r13
    r12 = v2846;

    // 0x18002fc8d: mov rdi, r14
    rdi = v3855;

    // 0x18002fc90: xor rdi, rax
    rdi = v3964;

    // 0x18002fc97: mov rcx, rdi
    rcx = v3975;

    // 0x18002fc9e: mov rsi, rdi
    rsi = v3975;

    // 0x18002fcb2: mov r9, r14
    r9 = v3855;

    // 0x18002fcb5: xor r9, r8
    r9 = v4004;

    // 0x18002fcbc: mov rcx, r9
    rcx = v4015;

    // 0x18002fcc3: mov r10, r9
    r10 = v4015;

    // 0x18002fcf5: mov r8, r14
    r8 = v3855;

    // 0x18002fcf8: xor r8, rdi
    r8 = v4083;

    // 0x18002fcff: mov rcx, r8
    rcx = v4094;

    // 0x18002fd06: mov r9, r8
    r9 = v4094;

    // 0x18002fd31: mov r9, r14
    r9 = v3855;

    // 0x18002fd34: xor r9, rdi
    r9 = v4150;

    // 0x18002fd3b: mov rcx, r9
    rcx = v4161;

    // 0x18002fd42: mov r10, r9
    r10 = v4161;

    // 0x18002fd76: mov r9, r14
    r9 = v3855;

    // 0x18002fd79: xor r9, r8
    r9 = v4233;

    // 0x18002fd80: mov rcx, r9
    rcx = v4244;

    // 0x18002fd87: mov r10, r9
    r10 = v4244;

    // 0x18002fdb2: mov rsi, rcx
    rsi = v4305;

    // 0x18002fdbf: mov r10, r14
    r10 = v3855;

    // 0x18002fdc2: xor r10, r8
    r10 = v4314;

    // 0x18002fdc9: mov rcx, r10
    rcx = v4325;

    // 0x18002fdd0: mov rdi, r10
    rdi = v4325;

    // 0x18002fde4: mov rbx, r14
    rbx = v3855;

    // 0x18002fde7: xor rbx, r9
    rbx = v4354;

    // 0x18002fdee: mov rcx, rbx
    rcx = v4365;

    // 0x18002fdf5: mov r11, rbx
    r11 = v4365;

    // 0x18002fe27: mov r9, r14
    r9 = v3855;

    // 0x18002fe2a: xor r9, rdi
    r9 = v4432;

    // 0x18002fe31: mov rcx, r9
    rcx = v4443;

    // 0x18002fe38: mov r10, r9
    r10 = v4443;

    // 0x18002fe3f: shr r10, cl
    r10 = v4458;

    // 0x18002fe5f: mov r13, rdx
    r13 = v3903;

    // 0x18002fe6f: sub rbx, rax
    rbx = v4514;

    // 0x18002fe76: mov r10, rdi
    r10 = v4507;

    // 0x18002fe8e: mov r9, r14
    r9 = v3855;

    // 0x18002fe91: xor r9, r8
    r9 = v4550;

    // 0x18002fe98: mov rcx, r9
    rcx = v4561;

    // 0x18002fe9f: mov r15, r9
    r15 = v4561;

    // 0x18002fed4: mov r9, r14
    r9 = v3855;

    // 0x18002fed7: xor r9, rdi
    r9 = v4634;

    // 0x18002fede: mov rcx, r9
    rcx = v4645;

    // 0x18002fee5: mov r15, r9
    r15 = v4645;

    // 0x18002ff00: sub r15, rax
    r15 = v4694;

    // 0x18002ff03: sub r15, rbx
    r15 = v4701;

    // 0x18002ff13: add rax, qword ptr [rbp - 0xa8]
    rax = v2792;

    // 0x18002ff1a: add rax, rbx
    rax = v4727;

    // 0x18002ff32: add rdi, rcx
    rdi = v4745;

    // 0x18002ff35: mov rax, qword ptr [rbp - 0xa0]
    rax = v2848;

    // 0x18002ff3c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3040;

    // 0x18002ff40: sub rax, rdx
    rax = t36;

    // 0x18002ff43: or r8, r10
    r8 = v4528;

    // 0x18002ff46: mov rcx, r8
    rcx = v4788;

    // 0x18002ff49: or rcx, rsi
    rcx = v4312;

    // 0x18002ff50: add rcx, rdx
    rcx = v4778;

    // 0x18002ff53: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x18002ff6a: mov r15, qword ptr [rbp - 0x88]
    r15 = v3092;

    // 0x18002ff71: and r9, r15
    r9 = t37;

    // 0x18002ff74: add r9, r9
    r9 = t38;

    // 0x18002ff81: add rcx, r15
    rcx = t39;

    // 0x18002ff84: mov r11, rcx
    r11 = v4861;

    // 0x18002ff87: sub rcx, r9
    rcx = t40;

    // 0x18002ff8a: mov r10, qword ptr [rbp - 0x98]
    r10 = v3014;

    // 0x18002ff91: sub r10, r14
    r10 = v4879;

    // 0x18002ff98: mov r9, r15
    r9 = v4842;

    // 0x18002ffa5: and r9, rax
    r9 = t41;

    // 0x18002ffa8: and r11, rax
    r11 = t42;

    // 0x18002ffab: mov rbx, r15
    rbx = v4842;

    // 0x18002ffae: shr rbx, 0x24
    rbx = t43;

    // 0x18002ffb2: shr r15, 0x23
    r15 = t44;

    // 0x18002ffb6: and r15d, 0x6e42e11
    r15 = t45;

    // 0x18002ffc0: adc ebx, 0
    rbx = t46;

    // 0x18002ffc3: and rcx, rax
    rcx = t47;

    // 0x18002ffc9: sbb ebx, r15d
    rbx = t48;

    // 0x18002ffcc: add ebx, 0xb721708
    rbx = t49;

    // 0x18002ffd2: shl rbx, 0x24
    rbx = t50;

    // 0x18002ffda: sub rcx, r14
    rcx = v4952;

    // 0x18002ffdd: add rcx, rbx
    rcx = t51;

    // 0x18002ffe0: sub rcx, r10
    rcx = v5011;

    // 0x18002ffe7: add rcx, r10
    rcx = v4889;

    // 0x18002ffea: add rcx, r14
    rcx = v3855;

    // 0x18002fffc: mov r10, r13
    r10 = v4505;

    // 0x180030006: mov rax, qword ptr [rbp - 0x90]
    rax = v3232;

    // 0x180030015: sub rcx, rax
    rcx = v5069;

    // 0x180030025: add rax, qword ptr [rbp - 0x60]
    rax = v3514;

    // 0x18003002d: add rax, r9
    rax = v5112;

    // 0x180030042: mov rax, qword ptr [rbp - 0xb0]
    rax = v3027;

    // 0x180030051: add rcx, rax
    rcx = v5145;

    // 0x18003005c: mov rax, qword ptr [rbp - 0x30]
    rax = v3066;

    // 0x180030060: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3079;

    // 0x180030067: sub rax, rcx
    rax = t52;

    // 0x18003006e: mov r13, qword ptr [rbp - 0x38]
    r13 = v2805;

    // 0x180030072: sub r13, rcx
    r13 = t53;

    // 0x180030075: add rcx, rax
    rcx = v5176;

    // 0x180030078: sub r13, rax
    r13 = v5192;

    // 0x18003007f: add r13, rcx
    r13 = v5200;

    // 0x18003008a: mov rax, qword ptr [rbp - 0x78]
    rax = v3135;

    // 0x180030095: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3498;

    // 0x180030134: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3105;

    // 0x18003013b: sub r9, r11
    r9 = v5515;

    // 0x18003013e: mov rsi, qword ptr [rbp - 8]
    rsi = v4312;

    // 0x180030146: mov rax, qword ptr [rbp - 0x50]
    rax = v3855;

    // 0x18003014a: sub rax, r11
    rax = v5531;

    // 0x18003014d: sub rax, r9
    rax = v5533;

    // 0x180030154: add rax, r9
    rax = v5527;

    // 0x180030157: add rax, r11
    rax = v5497;

    // 0x18003016c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3118;

    // 0x18003017b: add rcx, rdx
    rcx = v5582;

    // 0x1800301ac: add rdx, rcx
    rdx = v5623;

    // 0x1800301b4: sub rcx, rdx
    rcx = v5619;

    // 0x1800301c1: add rsi, rcx
    rsi = v5645;

    // 0x1800301c9: add rax, qword ptr [rbp - 0x40]
    rax = v3001;

    // 0x1800301cd: add rax, rdx
    rax = v5659;

    // 0x1800301d0: add rax, rsi
    rax = v5667;

    // 0x1800301ea: pop rbp
    rbp = v2057;

    // 0x1803c4dc0: mov rsp, r12
    rsp = v4816;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4808;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5039;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5124;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v5155;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5220;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v5561;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5592;

    // 0x180019c50: mov r15, r8
    r15 = v5733;

    // 0x180019c53: mov rbp, rdx
    rbp = v5743;

    // 0x180019c56: mov rsi, rcx
    rsi = v5741;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v3939;

    // 0x180019c6b: mov rdi, r9
    rdi = v5755;

    // 0x180019c6e: imul rdi, rdx
    rdi = t54;

    // 0x180019c72: mov r8, rdi
    r8 = v5921;

    // 0x180019c75: shr r8, 0x20
    r8 = t55;

    // 0x180019c79: mov rcx, rdi
    rcx = v5921;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t56;

    // 0x180019c80: shr r8, cl
    r8 = t57;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v5960;

    // 0x180019c97: sub rcx, r12
    rcx = v5962;

    // 0x180019ca3: xor rdi, r8
    rdi = t58;

    // 0x180019ca6: imul rdi, rdx
    rdi = t59;

    // 0x180019caa: xor rdi, r9
    rdi = t60;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v5958;

    // 0x180019cb8: sub rcx, r13
    rcx = v6012;

    // 0x180019cc4: sub rax, r13
    rax = v5960;

    // 0x180019cd1: imul rcx, rdi
    rcx = t61;

    // 0x180019cdf: xor r15, rcx
    r15 = t62;

    // 0x180019ce7: mov rbp, rax
    rbp = v6035;

    // 0x180019cea: mov ecx, r15d
    rcx = t63;

    // 0x180019cfa: imul rcx, rdi
    rcx = t64;

    // 0x180019d08: xor rdx, rcx
    rdx = t65;

    // 0x180019d0b: mov rcx, rdx
    rcx = v6089;

    // 0x180019d0e: xor rcx, rbp
    rcx = v6096;

    // 0x180019d11: add rbp, rax
    rbp = v6035;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v6033;

    // 0x180019d23: cmova rbp, rdx
    rbp = t66;

    // 0x180019d31: imul rax, rdi
    rax = t67;

    // 0x180019d44: xor rcx, r9
    rcx = t68;

    // 0x180019d47: xor rcx, rax
    rcx = t69;

    // 0x180019d54: imul rax, rdi
    rax = t70;

    // 0x180019d5f: sub r8, rax
    r8 = t71;

    // 0x180019d62: mov rdx, rbp
    rdx = v6142;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t72;
    *(uint8_t*)0x7fff001fee4e = t73;
    *(uint8_t*)0x7fff001fee4d = t74;
    *(uint8_t*)0x7fff001fee4c = t75;
    *(uint8_t*)0x7fff001fee4b = t76;
    *(uint8_t*)0x7fff001fee4a = t77;
    *(uint8_t*)0x7fff001fee49 = t78;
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
    *(uint8_t*)0x7fff001fee7f = t79;
    *(uint8_t*)0x7fff001fee7e = t80;
    *(uint8_t*)0x7fff001fee7d = t81;
    *(uint8_t*)0x7fff001fee7c = t82;
    *(uint8_t*)0x7fff001fee7b = t83;
    *(uint8_t*)0x7fff001fee7a = t84;
    *(uint8_t*)0x7fff001fee79 = t85;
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
    *(uint8_t*)0x7fff001fee27 = t86;
    *(uint8_t*)0x7fff001fee26 = t87;
    *(uint8_t*)0x7fff001fee25 = t88;
    *(uint8_t*)0x7fff001fee24 = t89;
    *(uint8_t*)0x7fff001fee23 = t90;
    *(uint8_t*)0x7fff001fee22 = t91;
    *(uint8_t*)0x7fff001fee21 = t92;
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
    *(uint8_t*)0x7fff001feebf = t93;
    *(uint8_t*)0x7fff001feebe = t94;
    *(uint8_t*)0x7fff001feebd = t95;
    *(uint8_t*)0x7fff001feebc = t96;
    *(uint8_t*)0x7fff001feebb = t97;
    *(uint8_t*)0x7fff001feeba = t98;
    *(uint8_t*)0x7fff001feeb9 = t99;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t100;
    *(uint8_t*)0x7fff001feec6 = t101;
    *(uint8_t*)0x7fff001feec5 = t102;
    *(uint8_t*)0x7fff001feec4 = t103;
    *(uint8_t*)0x7fff001feec3 = t104;
    *(uint8_t*)0x7fff001feec2 = t105;
    *(uint8_t*)0x7fff001feec1 = t106;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t107;
    *(uint8_t*)0x7fff001feee6 = t108;
    *(uint8_t*)0x7fff001feee5 = t109;
    *(uint8_t*)0x7fff001feee4 = t110;
    *(uint8_t*)0x7fff001feee3 = t111;
    *(uint8_t*)0x7fff001feee2 = t112;
    *(uint8_t*)0x7fff001feee1 = t113;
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
    *(uint8_t*)0x7fff001feeff = t114;
    *(uint8_t*)0x7fff001feefe = t115;
    *(uint8_t*)0x7fff001feefd = t116;
    *(uint8_t*)0x7fff001feefc = t117;
    *(uint8_t*)0x7fff001feefb = t118;
    *(uint8_t*)0x7fff001feefa = t119;
    *(uint8_t*)0x7fff001feef9 = t120;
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
    *(uint8_t*)0x7fff001fef0f = t121;
    *(uint8_t*)0x7fff001fef0e = t122;
    *(uint8_t*)0x7fff001fef0d = t123;
    *(uint8_t*)0x7fff001fef0c = t124;
    *(uint8_t*)0x7fff001fef0b = t125;
    *(uint8_t*)0x7fff001fef0a = t126;
    *(uint8_t*)0x7fff001fef09 = t127;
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
    *(uint8_t*)0x7fff001fef37 = t128;
    *(uint8_t*)0x7fff001fef36 = t129;
    *(uint8_t*)0x7fff001fef35 = t130;
    *(uint8_t*)0x7fff001fef34 = t131;
    *(uint8_t*)0x7fff001fef33 = t132;
    *(uint8_t*)0x7fff001fef32 = t133;
    *(uint8_t*)0x7fff001fef31 = t134;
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
    *(uint8_t*)0x7fff001fef67 = t135;
    *(uint8_t*)0x7fff001fef66 = t136;
    *(uint8_t*)0x7fff001fef65 = t137;
    *(uint8_t*)0x7fff001fef64 = t138;
    *(uint8_t*)0x7fff001fef63 = t139;
    *(uint8_t*)0x7fff001fef62 = t140;
    *(uint8_t*)0x7fff001fef61 = t141;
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
    *(uint8_t*)0x7fff001fef7f = t142;
    *(uint8_t*)0x7fff001fef7e = t143;
    *(uint8_t*)0x7fff001fef7d = t144;
    *(uint8_t*)0x7fff001fef7c = t145;
    *(uint8_t*)0x7fff001fef7b = t146;
    *(uint8_t*)0x7fff001fef7a = t147;
    *(uint8_t*)0x7fff001fef79 = t148;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t149;
    *(uint8_t*)0x7fff001fefbe = t150;
    *(uint8_t*)0x7fff001fefbd = t151;
    *(uint8_t*)0x7fff001fefbc = t152;
    *(uint8_t*)0x7fff001fefbb = t153;
    *(uint8_t*)0x7fff001fefba = t154;
    *(uint8_t*)0x7fff001fefb9 = t155;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039315c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813b9428: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813b9439: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18002f8e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t149;
    *(uint8_t*)0x7fff001fee36 = t150;
    *(uint8_t*)0x7fff001fee35 = t151;
    *(uint8_t*)0x7fff001fee34 = t152;
    *(uint8_t*)0x7fff001fee33 = t153;
    *(uint8_t*)0x7fff001fee32 = t154;
    *(uint8_t*)0x7fff001fee31 = t155;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18002f8f7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x6e;
    *(uint8_t*)0x7fff001fed8e = 0xcb;
    *(uint8_t*)0x7fff001fed8d = 0xfe;
    *(uint8_t*)0x7fff001fed8c = 0x9e;
    *(uint8_t*)0x7fff001fed8b = 0x35;
    *(uint8_t*)0x7fff001fed8a = 0x3;
    *(uint8_t*)0x7fff001fed89 = 0x63;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x18002f903: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t156;
    *(uint8_t*)0x7fff001fedfe = t157;
    *(uint8_t*)0x7fff001fedfd = t158;
    *(uint8_t*)0x7fff001fedfc = t159;
    *(uint8_t*)0x7fff001fedfb = t160;
    *(uint8_t*)0x7fff001fedfa = t161;
    *(uint8_t*)0x7fff001fedf9 = t162;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x18002f929: cmp r14, rax
    *(bytes<0>*)<sym> = 0xea4c69e16166666c;

    // 0x18002f935: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t163;
    *(uint8_t*)0x7fff001fed96 = t164;
    *(uint8_t*)0x7fff001fed95 = t165;
    *(uint8_t*)0x7fff001fed94 = t166;
    *(uint8_t*)0x7fff001fed93 = t167;
    *(uint8_t*)0x7fff001fed92 = t168;
    *(uint8_t*)0x7fff001fed91 = t169;
    *(uint64_t*)0x7fff001fed90 = v2848;

    // 0x18002f957: cmp rcx, rax
    *(bytes<0>*)<sym> = t170;

    // 0x18002f95a: mov ebx, r15d
    *(bytes<0>*)<sym> = t171;

    // 0x18002f95d: adc ebx, 0
    *(bytes<0>*)<sym> = t172;

    // 0x18002f975: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t173;
    *(uint8_t*)0x7fff001fee16 = t174;
    *(uint8_t*)0x7fff001fee15 = t175;
    *(uint8_t*)0x7fff001fee14 = t176;
    *(uint8_t*)0x7fff001fee13 = t177;
    *(uint8_t*)0x7fff001fee12 = t178;
    *(uint8_t*)0x7fff001fee11 = t179;
    *(uint64_t*)0x7fff001fee10 = v2908;

    // 0x18002f979: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x18002f9a1: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2980;

    // 0x18002f9aa: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v3001;

    // 0x18002f9b3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t180;
    *(uint8_t*)0x7fff001fed9e = t181;
    *(uint8_t*)0x7fff001fed9d = t182;
    *(uint8_t*)0x7fff001fed9c = t183;
    *(uint8_t*)0x7fff001fed9b = t184;
    *(uint8_t*)0x7fff001fed9a = t185;
    *(uint8_t*)0x7fff001fed99 = t186;
    *(uint64_t*)0x7fff001fed98 = v3014;

    // 0x18002f9c2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3027;

    // 0x18002f9d1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t187;
    *(uint8_t*)0x7fff001fedb6 = t188;
    *(uint8_t*)0x7fff001fedb5 = t189;
    *(uint8_t*)0x7fff001fedb4 = t190;
    *(uint8_t*)0x7fff001fedb3 = t191;
    *(uint8_t*)0x7fff001fedb2 = t192;
    *(uint8_t*)0x7fff001fedb1 = t193;
    *(uint64_t*)0x7fff001fedb0 = v3040;

    // 0x18002f9dd: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3053;

    // 0x18002f9e9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t194;
    *(uint8_t*)0x7fff001fee06 = t195;
    *(uint8_t*)0x7fff001fee05 = t196;
    *(uint8_t*)0x7fff001fee04 = t197;
    *(uint8_t*)0x7fff001fee03 = t198;
    *(uint8_t*)0x7fff001fee02 = t199;
    *(uint8_t*)0x7fff001fee01 = t200;
    *(uint64_t*)0x7fff001fee00 = v3066;

    // 0x18002f9f5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t201;
    *(uint8_t*)0x7fff001fed7e = t202;
    *(uint8_t*)0x7fff001fed7d = t203;
    *(uint8_t*)0x7fff001fed7c = t204;
    *(uint8_t*)0x7fff001fed7b = t205;
    *(uint8_t*)0x7fff001fed7a = t206;
    *(uint8_t*)0x7fff001fed79 = t207;
    *(uint64_t*)0x7fff001fed78 = v3079;

    // 0x18002fa04: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t208;
    *(uint8_t*)0x7fff001fedae = t209;
    *(uint8_t*)0x7fff001fedad = t210;
    *(uint8_t*)0x7fff001fedac = t211;
    *(uint8_t*)0x7fff001fedab = t212;
    *(uint8_t*)0x7fff001fedaa = t213;
    *(uint8_t*)0x7fff001feda9 = t214;
    *(uint64_t*)0x7fff001feda8 = v3092;

    // 0x18002fa13: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3105;

    // 0x18002fa22: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3118;

    // 0x18002fa59: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x2e;
    *(uint8_t*)0x7fff001fedee = 0x14;
    *(uint8_t*)0x7fff001feded = 0x85;
    *(uint8_t*)0x7fff001fedec = 0x69;
    *(uint8_t*)0x7fff001fedeb = 0x78;
    *(uint8_t*)0x7fff001fedea = 0xe;
    *(uint8_t*)0x7fff001fede9 = 0x62;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x18002fa70: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x18002fa77: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xe8;
    *(uint8_t*)0x7fff001fedce = 0x5f;
    *(uint8_t*)0x7fff001fedcd = 0x84;
    *(uint8_t*)0x7fff001fedcc = 0xdc;
    *(uint8_t*)0x7fff001fedcb = 0xdd;
    *(uint8_t*)0x7fff001fedca = 0x8e;
    *(uint8_t*)0x7fff001fedc9 = 0xf5;
    *(uint64_t*)0x7fff001fedc8 = v3190;

    // 0x18002fa7e: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t215;
    *(uint8_t*)0x7fff001feda6 = t216;
    *(uint8_t*)0x7fff001feda5 = t217;
    *(uint8_t*)0x7fff001feda4 = t218;
    *(uint8_t*)0x7fff001feda3 = t219;
    *(uint8_t*)0x7fff001feda2 = t220;
    *(uint8_t*)0x7fff001feda1 = t221;
    *(uint64_t*)0x7fff001feda0 = v3232;

    // 0x18002faa2: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3135;

    // 0x18002fab2: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18002fab9: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18002faf0: cmp rcx, 0x20
    *(bytes<0>*)<sym> = t222;

    // 0x18002faf4: adc r15d, 0
    *(bytes<0>*)<sym> = t223;

    // 0x18002fb47: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3514;

    // 0x18002fb55: mov byte ptr [r10 + rcx], al
    *(uint8_t*)0x7fff001ff080 = 0x0;

    // 0x18002fb62: lea eax, [rdi + r14]
    *(bytes<0>*)<sym> = t224;

    // 0x18002fb6c: mov esi, r14d
    *(bytes<0>*)<sym> = t224;

    // 0x18002fb75: and esi, r8d
    *(bytes<0>*)<sym> = t225;

    // 0x18002fb78: and edx, r8d
    *(bytes<0>*)<sym> = t226;

    // 0x18002fb7b: and eax, r8d
    *(bytes<0>*)<sym> = t226;

    // 0x18002fb81: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3498;

    // 0x18002fb93: mov dword ptr [rbp - 0x24], r9d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x18002fb99: mov dword ptr [rbp - 0x20], ebx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18002fba3: mov edi, r14d
    *(bytes<0>*)<sym> = t224;

    // 0x18002fba6: shr edi, 0x14
    *(bytes<0>*)<sym> = t227;

    // 0x18002fbb2: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18002fbb8: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18002fbbd: sub ebx, ecx
    *(bytes<0>*)<sym> = t228;

    // 0x18002fbbf: shl ebx, 0x14
    *(bytes<0>*)<sym> = t229;

    // 0x18002fbc2: or ebx, eax
    *(bytes<0>*)<sym> = t230;

    // 0x18002fbc4: mov dword ptr [r15 + r11], ebx
    *(uint8_t*)0x7fff001fee0b = t231;
    *(uint8_t*)0x7fff001fee0a = t232;
    *(uint8_t*)0x7fff001fee09 = t233;
    *(uint8_t*)0x7fff001fee08 = t234;
    *(uint32_t*)0x7fff001fee08 = v3760;

    // 0x18002fc7f: mov qword ptr [rcx + r8], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3939;

    // 0x18002fda5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdc549629a10a6317;

    // 0x18002fe79: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4507;

    // 0x18002fec3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4ec68e0738d8d752;

    // 0x18002ff2a: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4676;

    // 0x18002ff57: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x56;
    *(uint8_t*)0x7fff001fee46 = 0x25;
    *(uint8_t*)0x7fff001fee45 = 0x40;
    *(uint8_t*)0x7fff001fee44 = 0x7c;
    *(uint8_t*)0x7fff001fee43 = 0x43;
    *(uint8_t*)0x7fff001fee42 = 0xa6;
    *(uint8_t*)0x7fff001fee41 = 0x2;
    *(uint64_t*)0x7fff001fee40 = v4768;

    // 0x18002ff5b: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t235;
    *(uint8_t*)0x7fff001fee7e = t236;
    *(uint8_t*)0x7fff001fee7d = t237;
    *(uint8_t*)0x7fff001fee7c = t238;
    *(uint8_t*)0x7fff001fee7b = t239;
    *(uint8_t*)0x7fff001fee7a = t240;
    *(uint8_t*)0x7fff001fee79 = t241;
    *(uint64_t*)0x7fff001fee78 = v4808;

    // 0x18002ffb6: and r15d, 0x6e42e11
    *(bytes<0>*)<sym> = t242;

    // 0x18002ffbd: cmp r11, r9
    *(bytes<0>*)<sym> = t243;

    // 0x18002ffc0: adc ebx, 0
    *(bytes<0>*)<sym> = t244;

    // 0x18002ffc6: cmp r11, rcx
    *(bytes<0>*)<sym> = t245;

    // 0x18002ffc9: sbb ebx, r15d
    *(bytes<0>*)<sym> = t246;

    // 0x18002ffcc: add ebx, 0xb721708
    *(bytes<0>*)<sym> = t247;

    // 0x18002ffd6: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3855;

    // 0x18002ffed: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5039;

    // 0x18003000d: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4312;

    // 0x180030030: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v5124;

    // 0x180030054: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5155;

    // 0x1800300a6: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800300b1: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800300e5: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800300ed: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800300fe: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18003012c: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t248;
    *(uint8_t*)0x7fff001fef0e = t249;
    *(uint8_t*)0x7fff001fef0d = t250;
    *(uint8_t*)0x7fff001fef0c = t251;
    *(uint8_t*)0x7fff001fef0b = t252;
    *(uint8_t*)0x7fff001fef0a = t253;
    *(uint8_t*)0x7fff001fef09 = t254;
    *(uint64_t*)0x7fff001fef08 = v5220;

    // 0x18003015a: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v5561;

    // 0x18003017e: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v5592;

    // 0x1803c4dc3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x1803c4dc8;

    // 0x1803c4dd0: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x1803c4dd5;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t255;
    *(uint8_t*)0x7fff001feff6 = t256;
    *(uint8_t*)0x7fff001feff5 = t257;
    *(uint8_t*)0x7fff001feff4 = t258;
    *(uint8_t*)0x7fff001feff3 = t259;
    *(uint8_t*)0x7fff001feff2 = t260;
    *(uint8_t*)0x7fff001feff1 = t261;
    *(uint64_t*)0x7fff001feff0 = v5749;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t262;
    *(uint8_t*)0x7fff001fefee = t263;
    *(uint8_t*)0x7fff001fefed = t264;
    *(uint8_t*)0x7fff001fefec = t265;
    *(uint8_t*)0x7fff001fefeb = t266;
    *(uint8_t*)0x7fff001fefea = t267;
    *(uint8_t*)0x7fff001fefe9 = t268;
    *(uint64_t*)0x7fff001fefe8 = v5753;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t269;
    *(uint8_t*)0x7fff001fefe6 = t270;
    *(uint8_t*)0x7fff001fefe5 = t271;
    *(uint8_t*)0x7fff001fefe4 = t272;
    *(uint8_t*)0x7fff001fefe3 = t273;
    *(uint8_t*)0x7fff001fefe2 = t274;
    *(uint8_t*)0x7fff001fefe1 = t275;
    *(uint64_t*)0x7fff001fefe0 = v5773;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5763;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t276;
    *(uint8_t*)0x7fff001fefd6 = t277;
    *(uint8_t*)0x7fff001fefd5 = t278;
    *(uint8_t*)0x7fff001fefd4 = t279;
    *(uint8_t*)0x7fff001fefd3 = t280;
    *(uint8_t*)0x7fff001fefd2 = t281;
    *(uint8_t*)0x7fff001fefd1 = t282;
    *(uint64_t*)0x7fff001fefd0 = v5769;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t283;
    *(uint8_t*)0x7fff001fefce = t284;
    *(uint8_t*)0x7fff001fefcd = t285;
    *(uint8_t*)0x7fff001fefcc = t286;
    *(uint8_t*)0x7fff001fefcb = t287;
    *(uint8_t*)0x7fff001fefca = t288;
    *(uint8_t*)0x7fff001fefc9 = t289;
    *(uint64_t*)0x7fff001fefc8 = v5727;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t290;
    *(uint8_t*)0x7fff001fefc6 = t291;
    *(uint8_t*)0x7fff001fefc5 = t292;
    *(uint8_t*)0x7fff001fefc4 = t293;
    *(uint8_t*)0x7fff001fefc3 = t294;
    *(uint8_t*)0x7fff001fefc2 = t295;
    *(uint8_t*)0x7fff001fefc1 = t296;
    *(uint64_t*)0x7fff001fefc0 = v5783;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t297;
    *(uint8_t*)0x7fff001fefbe = t298;
    *(uint8_t*)0x7fff001fefbd = t299;
    *(uint8_t*)0x7fff001fefbc = t300;
    *(uint8_t*)0x7fff001fefbb = t301;
    *(uint8_t*)0x7fff001fefba = t302;
    *(uint8_t*)0x7fff001fefb9 = t303;
    *(uint64_t*)0x7fff001fefb8 = v5761;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v5915;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v5915;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t304;
    *(uint8_t*)0x7fff001fefb6 = t305;
    *(uint8_t*)0x7fff001fefb5 = t306;
    *(uint8_t*)0x7fff001fefb4 = t307;
    *(uint8_t*)0x7fff001fefb3 = t308;
    *(uint8_t*)0x7fff001fefb2 = t309;
    *(uint8_t*)0x7fff001fefb1 = t310;
    *(uint64_t*)0x7fff001fefb0 = v5909;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v6014;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v5911;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t311;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6033;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t313;
    *(uint8_t*)0x7fff001fefa6 = t314;
    *(uint8_t*)0x7fff001fefa5 = t315;
    *(uint8_t*)0x7fff001fefa4 = t316;
    *(uint8_t*)0x7fff001fefa3 = t317;
    *(uint8_t*)0x7fff001fefa2 = t318;
    *(uint8_t*)0x7fff001fefa1 = t319;
    *(uint64_t*)0x7fff001fefa0 = v5755;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;
```
