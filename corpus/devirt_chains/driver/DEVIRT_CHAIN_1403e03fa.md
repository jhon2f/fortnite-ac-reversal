# Devirtualized pseudocode — chain driver_1403e03fa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e03fa` |
| seed | `0xd85b25eea9a69312` |
| insns_emulated | `4000` |
| expected_insns | `1460` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25924` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1391 |
| raw mem_writes | 6351 |
| stmts after lifting | 2940 |
| constant-only writes before fold | 1956 |
| constant-only writes after fold  | 1956 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 1174 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25926
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2841)
    t2 = zext<?>(v2844)
    t3 = zext<?>(v2852)
    t4 = zext<?>(v2855)
    t5 = (v2863 >> 0x18)
    t6 = zext<?>(v2885)
    t7 = zext<?>(v2888)
    t8 = zext<?>(v2904)
    t9 = zext<?>(v2907)
   t10 = zext<?>(v2918)
   t11 = (v2908 << 0x18)
   t12 = (v2856 | v2926)
   t13 = (v2940 >> 0x30)
   t14 = zext<?>(v2957)
   t15 = concat(extract<63:16>(v2958), (extract<15:0>(v2942) + zext<?>(v2951)))
   t16 = zext<?>(v2969)
   t17 = (v2970 << 0x30)
   t18 = (v2933 & v2979)
   t19 = (v2981 - v2988)
   t20 = (v2990 + v2972)
   t21 = zext<?>(v3569)
   t22 = zext<?>(v3580)
   t23 = zext<?>(v3596)
   t24 = (v3597 << 0x18)
   t25 = (v3581 | v3607)
   t26 = zext<?>(v3621)
   t27 = concat(extract<63:16>(v2942), (extract<15:0>(v2942) + zext<?>(v3631)))
   t28 = zext<?>(v3646)
   t29 = (v3647 << 0x30)
   t30 = (v3614 & v3656)
   t31 = (v3658 - v3164)
   t32 = (v3665 + v3649)
   t33 = (v5388 + v5386)
   t34 = (v5388 >> 0x2a)
   t35 = (v5390 & v5399)
   t36 = zext<?>(v5416)
   t37 = (v5417 << 0x2a)
   t38 = (v5425 | v5401)
   t39 = (v5450 - v5432)
   t40 = (v5561 - v5432)
   t41 = (v5519 + v5571)
   t42 = (v8020 - v8018)
   t43 = -(v8082)
   t44 = (v8100 - v8096)
   t45 = (v8084 - v8096)
   t46 = (v8147 - v8096)
   t47 = (v8096 + v8018)
   t48 = (v8301 - v8313)
   t49 = (v8293 - v8313)
   t50 = -(v3088)
   t51 = -(v9196)
   t52 = (v9196 + v8832)
   t53 = (v9206 - v8832)
   t54 = (v9763 * v9765)
   t55 = (v9786 * v9780)
   t56 = (v9788 + v9767)
   t57 = (v9765 * v9784)
   t58 = (v9846 * v9761)
   t59 = (v9848 + v9800)
   t60 = (v9932 - v9925)
   t61 = (v9934 + v9942)
   t62 = (v9934 + v9968)
   t63 = (v10596 * v10594)
   t64 = (v10602 >> 0x20)
   t65 = (v10611 >> 0x3c)
   t66 = (v10604 >> (zext<64>(extract<7:0>(v10613)) & 0x3f))
   t67 = (v10620 ^ v10598)
   t68 = (v10629 * v10594)
   t69 = (v10636 ^ v10590)
   t70 = (v10592 << 0x30)
   t71 = (v10647 | v10486)
   t72 = (v10661 * v10640)
   t73 = -(v10663)
   t74 = (v10679 * v10640)
   t75 = (v10685 ^ v10590)
   t76 = (v10687 ^ v10681)
   t77 = (v10701 * v10640)
   t78 = (v10707 - v10703)
   t79 = extract<63:56>(v2048)
   t80 = extract<55:48>(v2048)
   t81 = extract<47:40>(v2048)
   t82 = extract<39:32>(v2048)
   t83 = extract<31:24>(v2048)
   t84 = extract<23:16>(v2048)
   t85 = extract<15:8>(v2048)
   t86 = extract<63:56>(v2050)
   t87 = extract<55:48>(v2050)
   t88 = extract<47:40>(v2050)
   t89 = extract<39:32>(v2050)
   t90 = extract<31:24>(v2050)
   t91 = extract<23:16>(v2050)
   t92 = extract<15:8>(v2050)
   t93 = extract<63:56>(v2054)
   t94 = extract<55:48>(v2054)
   t95 = extract<47:40>(v2054)
   t96 = extract<39:32>(v2054)
   t97 = extract<31:24>(v2054)
   t98 = extract<23:16>(v2054)
   t99 = extract<15:8>(v2054)
  t100 = extract<63:56>(v2058)
  t101 = extract<55:48>(v2058)
  t102 = extract<47:40>(v2058)
  t103 = extract<39:32>(v2058)
  t104 = extract<31:24>(v2058)
  t105 = extract<23:16>(v2058)
  t106 = extract<15:8>(v2058)
  t107 = extract<63:56>(v2056)
  t108 = extract<55:48>(v2056)
  t109 = extract<47:40>(v2056)
  t110 = extract<39:32>(v2056)
  t111 = extract<31:24>(v2056)
  t112 = extract<23:16>(v2056)
  t113 = extract<15:8>(v2056)
  t114 = extract<63:56>(v2051)
  t115 = extract<55:48>(v2051)
  t116 = extract<47:40>(v2051)
  t117 = extract<39:32>(v2051)
  t118 = extract<31:24>(v2051)
  t119 = extract<23:16>(v2051)
  t120 = extract<15:8>(v2051)
  t121 = extract<63:56>(v2053)
  t122 = extract<55:48>(v2053)
  t123 = extract<47:40>(v2053)
  t124 = extract<39:32>(v2053)
  t125 = extract<31:24>(v2053)
  t126 = extract<23:16>(v2053)
  t127 = extract<15:8>(v2053)
  t128 = extract<63:56>(v2055)
  t129 = extract<55:48>(v2055)
  t130 = extract<47:40>(v2055)
  t131 = extract<39:32>(v2055)
  t132 = extract<31:24>(v2055)
  t133 = extract<23:16>(v2055)
  t134 = extract<15:8>(v2055)
  t135 = extract<63:56>(v2057)
  t136 = extract<55:48>(v2057)
  t137 = extract<47:40>(v2057)
  t138 = extract<39:32>(v2057)
  t139 = extract<31:24>(v2057)
  t140 = extract<23:16>(v2057)
  t141 = extract<15:8>(v2057)
  t142 = extract<63:56>(v2403)
  t143 = extract<55:48>(v2403)
  t144 = extract<47:40>(v2403)
  t145 = extract<39:32>(v2403)
  t146 = extract<31:24>(v2403)
  t147 = extract<23:16>(v2403)
  t148 = extract<15:8>(v2403)
  t149 = extract<63:56>(v2059)
  t150 = extract<55:48>(v2059)
  t151 = extract<47:40>(v2059)
  t152 = extract<39:32>(v2059)
  t153 = extract<31:24>(v2059)
  t154 = extract<23:16>(v2059)
  t155 = extract<15:8>(v2059)
  t156 = extract<63:56>(v2049)
  t157 = extract<55:48>(v2049)
  t158 = extract<47:40>(v2049)
  t159 = extract<39:32>(v2049)
  t160 = extract<31:24>(v2049)
  t161 = extract<23:16>(v2049)
  t162 = extract<15:8>(v2049)
  t163 = extract<31:0>(v2837)
  t164 = (v2841 & 0xffffff)
  t165 = extract<31:0>((0x101 + v2837))
  t166 = (v2852 & 0xffffff)
  t167 = extract<63:56>(v2837)
  t168 = extract<55:48>(v2837)
  t169 = extract<47:40>(v2837)
  t170 = extract<39:32>(v2837)
  t171 = extract<31:24>(v2837)
  t172 = extract<23:16>(v2837)
  t173 = extract<15:8>(v2837)
  t174 = extract<31:0>(v2878)
  t175 = (v2885 & 0xffffff)
  t176 = (v2855 - v2844)
  t177 = (v2904 + zext<?>(v2898))
  t178 = (v2907 & 0xffffff)
  t179 = (v2918 - v2888)
  t180 = extract<31:0>(v2942)
  t181 = (extract<15:0>(v2942) + zext<?>(v2951))
  t182 = zext<?>(v2968)
  t183 = extract<63:56>(v3023)
  t184 = extract<55:48>(v3023)
  t185 = extract<47:40>(v3023)
  t186 = extract<39:32>(v3023)
  t187 = extract<31:24>(v3023)
  t188 = extract<23:16>(v3023)
  t189 = extract<15:8>(v3023)
  t190 = extract<63:56>(v3036)
  t191 = extract<55:48>(v3036)
  t192 = extract<47:40>(v3036)
  t193 = extract<39:32>(v3036)
  t194 = extract<31:24>(v3036)
  t195 = extract<23:16>(v3036)
  t196 = extract<15:8>(v3036)
  t197 = extract<63:56>(v3088)
  t198 = extract<55:48>(v3088)
  t199 = extract<47:40>(v3088)
  t200 = extract<39:32>(v3088)
  t201 = extract<31:24>(v3088)
  t202 = extract<23:16>(v3088)
  t203 = extract<15:8>(v3088)
  t204 = extract<63:56>(v3114)
  t205 = extract<55:48>(v3114)
  t206 = extract<47:40>(v3114)
  t207 = extract<39:32>(v3114)
  t208 = extract<31:24>(v3114)
  t209 = extract<23:16>(v3114)
  t210 = extract<15:8>(v3114)
  t211 = extract<63:56>(v3127)
  t212 = extract<55:48>(v3127)
  t213 = extract<47:40>(v3127)
  t214 = extract<39:32>(v3127)
  t215 = extract<31:24>(v3127)
  t216 = extract<23:16>(v3127)
  t217 = extract<15:8>(v3127)
  t218 = extract<63:56>(v3140)
  t219 = extract<55:48>(v3140)
  t220 = extract<47:40>(v3140)
  t221 = extract<39:32>(v3140)
  t222 = extract<31:24>(v3140)
  t223 = extract<23:16>(v3140)
  t224 = extract<15:8>(v3140)
  t225 = (extract<31:0>(v3567) + 0xf0)
  t226 = (v3569 & 0xffffff)
  t227 = (v3580 - v2844)
  t228 = (extract<31:0>(v2878) + zext<?>(v3590))
  t229 = (v3596 & 0xffffff)
  t230 = (v3621 - v2888)
  t231 = (extract<15:0>(v2942) + zext<?>(v3631))
  t232 = zext<?>(v3645)
  t233 = (v5401 - v5386)
  t234 = (extract<31:0>(v5392) + zext<?>(v5410))
  t235 = extract<63:56>(v5432)
  t236 = extract<55:48>(v5432)
  t237 = extract<47:40>(v5432)
  t238 = extract<39:32>(v5432)
  t239 = extract<31:24>(v5432)
  t240 = extract<23:16>(v5432)
  t241 = extract<15:8>(v5432)
  t242 = extract<63:56>(v5745)
  t243 = extract<55:48>(v5745)
  t244 = extract<47:40>(v5745)
  t245 = extract<39:32>(v5745)
  t246 = extract<31:24>(v5745)
  t247 = extract<23:16>(v5745)
  t248 = extract<15:8>(v5745)
  t249 = extract<63:56>(v8250)
  t250 = extract<55:48>(v8250)
  t251 = extract<47:40>(v8250)
  t252 = extract<39:32>(v8250)
  t253 = extract<31:24>(v8250)
  t254 = extract<23:16>(v8250)
  t255 = extract<15:8>(v8250)
  t256 = extract<63:56>(v8378)
  t257 = extract<55:48>(v8378)
  t258 = extract<47:40>(v8378)
  t259 = extract<39:32>(v8378)
  t260 = extract<31:24>(v8378)
  t261 = extract<23:16>(v8378)
  t262 = extract<15:8>(v8378)
  t263 = extract<63:56>(v9586)
  t264 = extract<55:48>(v9586)
  t265 = extract<47:40>(v9586)
  t266 = extract<39:32>(v9586)
  t267 = extract<31:24>(v9586)
  t268 = extract<23:16>(v9586)
  t269 = extract<15:8>(v9586)
  t270 = extract<63:56>(v9599)
  t271 = extract<55:48>(v9599)
  t272 = extract<47:40>(v9599)
  t273 = extract<39:32>(v9599)
  t274 = extract<31:24>(v9599)
  t275 = extract<23:16>(v9599)
  t276 = extract<15:8>(v9599)
  t277 = extract<63:56>(v9234)
  t278 = extract<55:48>(v9234)
  t279 = extract<47:40>(v9234)
  t280 = extract<39:32>(v9234)
  t281 = extract<31:24>(v9234)
  t282 = extract<23:16>(v9234)
  t283 = extract<15:8>(v9234)
  t284 = extract<63:56>(v9904)
  t285 = extract<55:48>(v9904)
  t286 = extract<47:40>(v9904)
  t287 = extract<39:32>(v9904)
  t288 = extract<31:24>(v9904)
  t289 = extract<23:16>(v9904)
  t290 = extract<15:8>(v9904)
  t291 = extract<63:56>(v10468)
  t292 = extract<55:48>(v10468)
  t293 = extract<47:40>(v10468)
  t294 = extract<39:32>(v10468)
  t295 = extract<31:24>(v10468)
  t296 = extract<23:16>(v10468)
  t297 = extract<15:8>(v10468)
  t298 = extract<63:56>(v10476)
  t299 = extract<55:48>(v10476)
  t300 = extract<47:40>(v10476)
  t301 = extract<39:32>(v10476)
  t302 = extract<31:24>(v10476)
  t303 = extract<23:16>(v10476)
  t304 = extract<15:8>(v10476)
  t305 = extract<63:56>(v10508)
  t306 = extract<55:48>(v10508)
  t307 = extract<47:40>(v10508)
  t308 = extract<39:32>(v10508)
  t309 = extract<31:24>(v10508)
  t310 = extract<23:16>(v10508)
  t311 = extract<15:8>(v10508)
  t312 = extract<63:56>(v10506)
  t313 = extract<55:48>(v10506)
  t314 = extract<47:40>(v10506)
  t315 = extract<39:32>(v10506)
  t316 = extract<31:24>(v10506)
  t317 = extract<23:16>(v10506)
  t318 = extract<15:8>(v10506)
  t319 = extract<7:0>(v10654)
  t320 = (0x2 * extract<7:0>(v10654))
  t321 = (0x3 * extract<7:0>(v10654))
  t322 = (0x4 * extract<7:0>(v10654))
  t323 = (0x5 * extract<7:0>(v10654))
  t324 = (0x6 * extract<7:0>(v10654))
  t325 = (0x7 * extract<7:0>(v10654))
  t326 = (0x8 * extract<7:0>(v10654))
  t327 = (0x9 * extract<7:0>(v10654))
  t328 = (0xa * extract<7:0>(v10654))
  t329 = (0xb * extract<7:0>(v10654))
  t330 = (0xc * extract<7:0>(v10654))
  t331 = (0xd * extract<7:0>(v10654))
  t332 = (0xe * extract<7:0>(v10654))
  t333 = (0xf * extract<7:0>(v10654))
  t334 = (0x10 * extract<7:0>(v10654))
  t335 = (0x11 * extract<7:0>(v10654))
  t336 = (0x12 * extract<7:0>(v10654))
  t337 = (0x13 * extract<7:0>(v10654))
  t338 = (0x14 * extract<7:0>(v10654))
  t339 = (0x15 * extract<7:0>(v10654))
  t340 = (0x16 * extract<7:0>(v10654))
  t341 = (0x17 * extract<7:0>(v10654))
  t342 = (0x18 * extract<7:0>(v10654))
  t343 = (0x19 * extract<7:0>(v10654))
  t344 = (0x1a * extract<7:0>(v10654))
  t345 = (0x1b * extract<7:0>(v10654))
  t346 = (0x1c * extract<7:0>(v10654))
  t347 = (0x1d * extract<7:0>(v10654))
  t348 = (0x1e * extract<7:0>(v10654))
  t349 = (0x1f * extract<7:0>(v10654))
  t350 = (0x20 * extract<7:0>(v10654))
  t351 = (0x21 * extract<7:0>(v10654))
  t352 = (0x22 * extract<7:0>(v10654))
  t353 = (0x23 * extract<7:0>(v10654))
  t354 = (0x24 * extract<7:0>(v10654))
  t355 = (0x25 * extract<7:0>(v10654))
  t356 = (0x26 * extract<7:0>(v10654))
  t357 = (0x27 * extract<7:0>(v10654))
  t358 = (0x28 * extract<7:0>(v10654))
  t359 = (0x29 * extract<7:0>(v10654))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140110db4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425cc889: mov rbp, rsp
    rbp = v2770;

    // 0x1425cc893: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1425cc8b1: mov r11, rdx
    r11 = v2822;

    // 0x1425cc8b8: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1425cc8c6: mov r8d, ecx
    r8 = t1;

    // 0x1425cc8c9: and r8d, r9d
    r8 = t2;

    // 0x1425cc8cc: lea eax, [rcx + 0x101]
    rax = t3;

    // 0x1425cc8d2: and eax, r9d
    rax = t4;

    // 0x1425cc8d5: mov rdi, rcx
    rdi = v2837;

    // 0x1425cc8d8: mov rsi, rcx
    rsi = v2837;

    // 0x1425cc8df: shr rdi, 0x18
    rdi = t5;

    // 0x1425cc8e3: mov ebx, edi
    rbx = t6;

    // 0x1425cc8e5: and ebx, r9d
    rbx = t7;

    // 0x1425cc8eb: mov ecx, edi
    rcx = t8;

    // 0x1425cc8ed: adc ecx, 0
    rcx = t9;

    // 0x1425cc8f0: mov edx, ecx
    rdx = t9;

    // 0x1425cc8f2: and edx, r9d
    rdx = t10;

    // 0x1425cc8f5: shl rcx, 0x18
    rcx = t11;

    // 0x1425cc8f9: or rax, rcx
    rax = t12;

    // 0x1425cc8fc: mov r9, rsi
    r9 = v2865;

    // 0x1425cc8ff: shr r9, 0x30
    r9 = t13;

    // 0x1425cc905: mov ecx, r9d
    rcx = t14;

    // 0x1425cc908: adc cx, 0
    rcx = t15;

    // 0x1425cc90c: movzx ecx, cx
    rcx = t16;

    // 0x1425cc90f: shl rcx, 0x30
    rcx = t17;

    // 0x1425cc91d: and rax, rdx
    rax = t18;

    // 0x1425cc924: sub rax, rdx
    rax = t19;

    // 0x1425cc927: add rax, rcx
    rax = t20;

    // 0x1425cc92a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1425cc935: imul rax, r11
    rax = v2998;

    // 0x1425cc939: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1425cc945: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1425cc95a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1425cc966: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1425cc972: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1425cc981: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1425cc990: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1425cc99f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1425cc9ae: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1425cc9e2: mov rsi, rcx
    rsi = v3153;

    // 0x1425cc9e5: mov r11, rcx
    r11 = v3153;

    // 0x1425cc9e8: xor rsi, rdx
    rsi = v3174;

    // 0x1425cc9ef: mov rcx, rsi
    rcx = v3187;

    // 0x1425cc9f6: mov r14, rsi
    r14 = v3187;

    // 0x1425cca1e: mov rsi, r11
    rsi = v3178;

    // 0x1425cca21: xor rsi, rax
    rsi = v3237;

    // 0x1425cca28: mov rcx, rsi
    rcx = v3248;

    // 0x1425cca2f: mov rdx, rsi
    rdx = v3248;

    // 0x1425cca43: mov rax, r14
    rax = v3233;

    // 0x1425cca50: mov r15, r11
    r15 = v3178;

    // 0x1425cca5a: xor r11, rsi
    r11 = v3297;

    // 0x1425cca61: mov rcx, r11
    rcx = v3319;

    // 0x1425cca68: mov r14, r11
    r14 = v3319;

    // 0x1425cca7f: mov rdx, rcx
    rdx = v3350;

    // 0x1425ccaa8: mov r11, r13
    r11 = v3164;

    // 0x1425ccac6: xor r15, rsi
    r15 = v3447;

    // 0x1425ccacd: mov rcx, r15
    rcx = v3456;

    // 0x1425ccadb: mov r12, r15
    r12 = v3456;

    // 0x1425ccafc: mov r12, rax
    r12 = v3516;

    // 0x1425ccb0e: mov rdx, rcx
    rdx = v3529;

    // 0x1425ccb15: add r10, r11
    r10 = v3423;

    // 0x1425ccb18: mov r14, qword ptr [rbp - 0x28]
    r14 = v2822;

    // 0x1425ccb1c: imul r10, r14
    r10 = v3553;

    // 0x1425ccb20: mov rcx, qword ptr [rbp - 8]
    rcx = v2837;

    // 0x1425ccb24: add ecx, 0xf0
    rcx = t21;

    // 0x1425ccb2f: and ecx, esi
    rcx = t22;

    // 0x1425ccb34: adc edi, 0
    rdi = t23;

    // 0x1425ccb37: mov r8d, edi
    r8 = t23;

    // 0x1425ccb3a: shl rdi, 0x18
    rdi = t24;

    // 0x1425ccb3e: or rcx, rdi
    rcx = t25;

    // 0x1425ccb41: and r8d, esi
    r8 = t26;

    // 0x1425ccb47: adc r9w, 0
    r9 = t27;

    // 0x1425ccb4c: movzx edi, r9w
    rdi = t28;

    // 0x1425ccb50: shl rdi, 0x30
    rdi = t29;

    // 0x1425ccb5e: and rcx, r9
    rcx = t30;

    // 0x1425ccb61: sub rcx, r13
    rcx = t31;

    // 0x1425ccb64: add rcx, rdi
    rcx = t32;

    // 0x1425ccb6b: add rcx, r11
    rcx = v3423;

    // 0x1425ccb7d: imul rcx, r14
    rcx = v3685;

    // 0x1425ccb8d: mov rax, rdx
    rax = v3712;

    // 0x1425ccba3: mov r11, rdi
    r11 = v3716;

    // 0x1425ccbbd: mov rdi, rdx
    rdi = v3712;

    // 0x1425ccbc4: mov r10, rdi
    r10 = v3797;

    // 0x1425ccc0a: mov r10, rdx
    r10 = v3712;

    // 0x1425ccc0d: xor r10, r8
    r10 = v3890;

    // 0x1425ccc14: mov rcx, r10
    rcx = v3901;

    // 0x1425ccc1b: mov r9, r10
    r9 = v3901;

    // 0x1425ccc39: mov r8, rdx
    r8 = v3712;

    // 0x1425ccc3c: xor r8, rdi
    r8 = v3948;

    // 0x1425ccc43: mov rcx, r8
    rcx = v3959;

    // 0x1425ccc4a: mov rsi, r8
    rsi = v3959;

    // 0x1425ccc5b: mov r8, r11
    r8 = v3930;

    // 0x1425ccc5e: mov r15, r11
    r15 = v3930;

    // 0x1425ccc90: mov r10, rdx
    r10 = v3712;

    // 0x1425ccc9a: xor r10, r9
    r10 = v4056;

    // 0x1425ccca1: mov rcx, r10
    rcx = v4078;

    // 0x1425ccca8: mov r11, r10
    r11 = v4078;

    // 0x1425ccce6: xor rdx, r10
    rdx = v4165;

    // 0x1425ccced: mov rcx, rdx
    rcx = v4174;

    // 0x1425cccf4: mov rbx, rdx
    rbx = v4174;

    // 0x1425cccfb: shr rbx, cl
    rbx = v4189;

    // 0x1425ccd42: or rax, rdx
    rax = v4291;

    // 0x1425ccd4c: mov rsi, rcx
    rsi = v4311;

    // 0x1425ccd52: imul rsi, rax
    rsi = v4315;

    // 0x1425ccd63: mov r8, qword ptr [rbp - 0x68]
    r8 = v2792;

    // 0x1425ccd6e: mov rdx, rcx
    rdx = v4311;

    // 0x1425ccd90: imul rsi, r14
    rsi = v4327;

    // 0x1425ccdb3: mov r14, qword ptr [rbp - 0x108]
    r14 = v3695;

    // 0x1425ccdba: mov rdi, r14
    rdi = v4447;

    // 0x1425ccdc1: mov r8, rsi
    r8 = v4443;

    // 0x1425ccdc8: mov rax, r14
    rax = v4447;

    // 0x1425ccdd2: mov r12, rax
    r12 = v4469;

    // 0x1425ccddd: mov r9, rsi
    r9 = v4443;

    // 0x1425ccdf1: mov rax, r14
    rax = v4447;

    // 0x1425cce57: mov r15, r10
    r15 = v4669;

    // 0x1425cceaf: or r11, qword ptr [rbp - 0x20]
    r11 = v4822;

    // 0x1425cceb3: mov r12, qword ptr [rbp - 0x70]
    r12 = v3075;

    // 0x1425cceb7: mov rcx, r12
    rcx = v4836;

    // 0x1425cceba: mov rax, qword ptr [rbp - 0x38]
    rax = v3062;

    // 0x1425cced5: mov rcx, r11
    rcx = v4829;

    // 0x1425cced8: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4388;

    // 0x1425ccee0: imul rsi, qword ptr [rbp - 0x28]
    rsi = v4882;

    // 0x1425ccf03: mov r14, qword ptr [rbp - 0x68]
    r14 = v2792;

    // 0x1425ccf0a: mov r15, qword ptr [rbp - 0x18]
    r15 = v4359;

    // 0x1425ccf0e: mov rcx, r15
    rcx = v4925;

    // 0x1425ccf2b: mov rdi, rax
    rdi = v4912;

    // 0x1425ccf2e: mov r13, rax
    r13 = v4912;

    // 0x1425ccf31: xor rdi, rsi
    rdi = v4947;

    // 0x1425ccf38: mov rcx, rdi
    rcx = v4960;

    // 0x1425ccf3f: mov rax, rdi
    rax = v4960;

    // 0x1425ccf53: mov r10, r13
    r10 = v4951;

    // 0x1425ccf56: xor r10, r9
    r10 = v4989;

    // 0x1425ccf5d: mov rcx, r10
    rcx = v5000;

    // 0x1425ccf64: mov rbx, r10
    rbx = v5000;

    // 0x1425ccf96: mov rbx, r13
    rbx = v4951;

    // 0x1425ccf99: mov r9, r13
    r9 = v4951;

    // 0x1425ccf9c: xor r9, rsi
    r9 = v5067;

    // 0x1425ccfa3: mov rcx, r9
    rcx = v5080;

    // 0x1425ccfaa: mov r10, r9
    r10 = v5080;

    // 0x1425ccfe5: mov r9, r13
    r9 = v4951;

    // 0x1425ccfe8: xor r9, rdi
    r9 = v5163;

    // 0x1425ccfef: mov rcx, r9
    rcx = v5174;

    // 0x1425ccff6: mov r10, r9
    r10 = v5174;

    // 0x1425cd021: mov rsi, rax
    rsi = v5235;

    // 0x1425cd034: mov rdi, rax
    rdi = v5246;

    // 0x1425cd052: mov rax, r11
    rax = v4829;

    // 0x1425cd055: imul rax, rcx
    rax = v5276;

    // 0x1425cd06e: mov rax, rdi
    rax = v5261;

    // 0x1425cd074: sub rax, r8
    rax = v5328;

    // 0x1425cd07d: add rdx, r8
    rdx = v5352;

    // 0x1425cd080: mov r8, qword ptr [rbp - 0x28]
    r8 = v2822;

    // 0x1425cd084: imul rcx, r8
    rcx = v5344;

    // 0x1425cd09e: mov rdi, qword ptr [rbp - 8]
    rdi = v2837;

    // 0x1425cd0a2: lea rcx, [rdi + rax]
    rcx = t33;

    // 0x1425cd0a6: shr rdi, 0x2a
    rdi = t34;

    // 0x1425cd0b4: and rcx, r15
    rcx = t35;

    // 0x1425cd0ba: adc edi, 0
    rdi = t36;

    // 0x1425cd0bd: shl rdi, 0x2a
    rdi = t37;

    // 0x1425cd0c1: or rdi, rcx
    rdi = t38;

    // 0x1425cd0d8: mov r9, rax
    r9 = v5448;

    // 0x1425cd0db: mov r12, qword ptr [rbp - 0x38]
    r12 = v3062;

    // 0x1425cd104: imul r11, rcx
    r11 = v5494;

    // 0x1425cd119: sub r9, rdi
    r9 = t39;

    // 0x1425cd12b: sub rax, rdi
    rax = t40;

    // 0x1425cd12e: sub rax, r9
    rax = v5563;

    // 0x1425cd131: add rcx, rax
    rcx = t41;

    // 0x1425cd134: mov r9, rcx
    r9 = v5579;

    // 0x1425cd144: add r10, r10
    r10 = v5591;

    // 0x1425cd147: mov r13, rdx
    r13 = v5384;

    // 0x1425cd14a: mov rcx, rdx
    rcx = v5384;

    // 0x1425cd14d: sub r13, r10
    r13 = v5606;

    // 0x1425cd150: add r13, rbx
    r13 = v5069;

    // 0x1425cd15d: add rdi, r13
    rdi = v5626;

    // 0x1425cd17a: add r11, r13
    r11 = v5653;

    // 0x1425cd17d: mov rdx, r11
    rdx = v5655;

    // 0x1425cd183: mov rax, rbx
    rax = v5069;

    // 0x1425cd195: mov rsi, rcx
    rsi = v5608;

    // 0x1425cd19e: mov rax, rcx
    rax = v5608;

    // 0x1425cd1ac: imul r9, r8
    r9 = v5587;

    // 0x1425cd1be: mov r14, rcx
    r14 = v5608;

    // 0x1425cd1c1: mov r12, r15
    r12 = v5399;

    // 0x1425cd1db: mov r9, r11
    r9 = v5665;

    // 0x1425cd1eb: mov r15, r11
    r15 = v5665;

    // 0x1425cd206: mov rax, r9
    rax = v5827;

    // 0x1425cd21e: add rcx, rax
    rcx = v5892;

    // 0x1425cd221: mov rdx, rcx
    rdx = v5894;

    // 0x1425cd239: add r13, r14
    r13 = v5928;

    // 0x1425cd249: sub rcx, r10
    rcx = v5894;

    // 0x1425cd25b: mov rbx, qword ptr [rbp - 0x130]
    rbx = v5807;

    // 0x1425cd2c1: mov r15, r12
    r15 = v5773;

    // 0x1425cd300: mov r13, qword ptr [rbp - 0x68]
    r13 = v2792;

    // 0x1425cd311: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3075;

    // 0x1425cd31b: mov rdi, r10
    rdi = v6258;

    // 0x1425cd321: mov r14, qword ptr [rbp - 0x28]
    r14 = v2822;

    // 0x1425cd325: imul rdi, r14
    rdi = v6268;

    // 0x1425cd334: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3529;

    // 0x1425cd338: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4259;

    // 0x1425cd343: mov r12, rcx
    r12 = v6303;

    // 0x1425cd348: mov rcx, rdx
    rcx = v6248;

    // 0x1425cd352: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4339;

    // 0x1425cd366: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4388;

    // 0x1425cd36e: add rsi, rdx
    rsi = v6354;

    // 0x1425cd371: mov r8, rsi
    r8 = v6368;

    // 0x1425cd388: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5276;

    // 0x1425cd393: add rdx, rcx
    rdx = v6388;

    // 0x1425cd3a3: mov r9, qword ptr [rbp - 0x90]
    r9 = v5454;

    // 0x1425cd3ba: mov r9, qword ptr [rbp - 0x98]
    r9 = v5494;

    // 0x1425cd3cf: add rax, r9
    rax = v6445;

    // 0x1425cd3d2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5242;

    // 0x1425cd3da: mov r9, qword ptr [rbp - 0x80]
    r9 = v5441;

    // 0x1425cd3e1: sub r9, rcx
    r9 = v6463;

    // 0x1425cd3eb: add rsi, rcx
    rsi = v6487;

    // 0x1425cd3ee: imul rax, r14
    rax = v6479;

    // 0x1425cd406: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5069;

    // 0x1425cd40d: add rax, r11
    rax = v6526;

    // 0x1425cd413: imul r8, r14
    r8 = v6376;

    // 0x1425cd41b: imul rdx, r14
    rdx = v6402;

    // 0x1425cd427: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5686;

    // 0x1425cd438: mov r15, rcx
    r15 = v6600;

    // 0x1425cd445: mov rsi, r11
    rsi = v6528;

    // 0x1425cd448: xor rsi, rdx
    rsi = v6609;

    // 0x1425cd44f: mov rcx, rsi
    rcx = v6620;

    // 0x1425cd456: mov rax, rsi
    rax = v6620;

    // 0x1425cd46d: mov r8, r11
    r8 = v6528;

    // 0x1425cd470: xor r8, rsi
    r8 = v6656;

    // 0x1425cd477: mov rcx, r8
    rcx = v6667;

    // 0x1425cd47e: mov r9, r8
    r9 = v6667;

    // 0x1425cd493: mov r8, r9
    r8 = v6707;

    // 0x1425cd4a0: mov rsi, r11
    rsi = v6528;

    // 0x1425cd4a3: xor rsi, rdx
    rsi = v6713;

    // 0x1425cd4aa: mov rcx, rsi
    rcx = v6724;

    // 0x1425cd4b1: mov r9, rsi
    r9 = v6724;

    // 0x1425cd4c9: imul r10, r14
    r10 = v6775;

    // 0x1425cd511: mov r9, r11
    r9 = v6528;

    // 0x1425cd514: xor r9, rsi
    r9 = v6870;

    // 0x1425cd51b: mov rcx, r9
    rcx = v6881;

    // 0x1425cd522: mov r10, r9
    r10 = v6881;

    // 0x1425cd563: mov r9, r11
    r9 = v6528;

    // 0x1425cd566: xor r9, r8
    r9 = v6973;

    // 0x1425cd56d: mov rcx, r9
    rcx = v6984;

    // 0x1425cd574: mov r10, r9
    r10 = v6984;

    // 0x1425cd5ab: mov r8, rax
    r8 = v7065;

    // 0x1425cd5bc: mov rsi, r11
    rsi = v6528;

    // 0x1425cd5bf: xor rsi, rax
    rsi = v7085;

    // 0x1425cd5c6: mov rcx, rsi
    rcx = v7096;

    // 0x1425cd5cd: mov r9, rsi
    r9 = v7096;

    // 0x1425cd5f0: mov rcx, r9
    rcx = v7136;

    // 0x1425cd5f3: sub rcx, rdx
    rcx = v7158;

    // 0x1425cd611: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3049;

    // 0x1425cd618: mov r9, r15
    r9 = v7184;

    // 0x1425cd622: mov rcx, r9
    rcx = v7195;

    // 0x1425cd629: mov r8, r9
    r8 = v7195;

    // 0x1425cd633: add rax, rdx
    rax = v7154;

    // 0x1425cd647: mov r9, r15
    r9 = v7184;

    // 0x1425cd651: mov rcx, r9
    rcx = v7254;

    // 0x1425cd658: mov rsi, r9
    rsi = v7254;

    // 0x1425cd683: mov r10, r15
    r10 = v7184;

    // 0x1425cd68d: mov rcx, r10
    rcx = v7321;

    // 0x1425cd694: mov r8, r10
    r8 = v7321;

    // 0x1425cd69b: shr r8, cl
    r8 = v7336;

    // 0x1425cd6b2: mov r10, r15
    r10 = v7184;

    // 0x1425cd6bc: mov rcx, r10
    rcx = v7379;

    // 0x1425cd6c3: mov rbx, r10
    rbx = v7379;

    // 0x1425cd708: sub rdx, rax
    rdx = v7471;

    // 0x1425cd70b: imul rdx, r9
    rdx = v7473;

    // 0x1425cd715: mov rcx, qword ptr [rbp - 8]
    rcx = v5432;

    // 0x1425cd719: mov r8, qword ptr [rbp - 0x88]
    r8 = v5546;

    // 0x1425cd720: lea r8, [r8 + rcx]
    r8 = v7499;

    // 0x1425cd728: mov r11, r9
    r11 = v7505;

    // 0x1425cd735: mov r10, r15
    r10 = v7184;

    // 0x1425cd73f: mov rcx, r10
    rcx = v7520;

    // 0x1425cd746: mov rbx, r10
    rbx = v7520;

    // 0x1425cd750: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5745;

    // 0x1425cd76c: mov rcx, rbx
    rcx = v7573;

    // 0x1425cd76f: sub rcx, rax
    rcx = v7591;

    // 0x1425cd796: mov r8, qword ptr [rbp - 0x118]
    r8 = v3178;

    // 0x1425cd79d: xor r8, rbx
    r8 = v7644;

    // 0x1425cd7a4: mov rcx, r8
    rcx = v7655;

    // 0x1425cd7ab: mov rdi, r8
    rdi = v7655;

    // 0x1425cd7c2: mov r10, qword ptr [rbp - 0x100]
    r10 = v3712;

    // 0x1425cd7c9: xor r10, r9
    r10 = v7691;

    // 0x1425cd7d0: mov rcx, r10
    rcx = v7702;

    // 0x1425cd7d7: mov r8, r10
    r8 = v7702;

    // 0x1425cd7de: shr r8, cl
    r8 = v7717;

    // 0x1425cd7fe: sub rdi, rax
    rdi = v7735;

    // 0x1425cd804: sub rdi, rsi
    rdi = v7772;

    // 0x1425cd81c: mov r10, r13
    r10 = v6237;

    // 0x1425cd831: sub rdi, r9
    rdi = v7780;

    // 0x1425cd841: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4152;

    // 0x1425cd853: mov rbx, rdi
    rbx = v7880;

    // 0x1425cd856: mov r13, qword ptr [rbp - 0x50]
    r13 = v6290;

    // 0x1425cd865: sub r8, r9
    r8 = v7836;

    // 0x1425cd868: sub r8, rcx
    r8 = v7913;

    // 0x1425cd878: add rax, qword ptr [rbp - 0x120]
    rax = v3006;

    // 0x1425cd882: add rax, rsi
    rax = v7947;

    // 0x1425cd885: add rax, r9
    rax = v7955;

    // 0x1425cd888: add rax, rcx
    rax = v7963;

    // 0x1425cd89c: add rcx, rdi
    rcx = v7981;

    // 0x1425cd8aa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6545;

    // 0x1425cd8b2: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3127;

    // 0x1425cd8b9: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3023;

    // 0x1425cd8c0: sub r8, r11
    r8 = t42;

    // 0x1425cd8c3: mov r15, qword ptr [rbp - 0x20]
    r15 = v5242;

    // 0x1425cd8c7: or r15, qword ptr [rbp - 0x38]
    r15 = v7065;

    // 0x1425cd8cb: mov rdi, r15
    rdi = v8032;

    // 0x1425cd8df: mov rdx, r14
    rdx = v8016;

    // 0x1425cd8e5: lea r9, [r11 + rdi]
    r9 = v8018;

    // 0x1425cd8e9: sub rdx, r9
    rdx = t43;

    // 0x1425cd8ec: mov rax, rdx
    rax = v8084;

    // 0x1425cd8ef: mov r12, qword ptr [rbp - 0x48]
    r12 = v7453;

    // 0x1425cd8f3: imul rax, r12
    rax = v8092;

    // 0x1425cd8f7: sub r8, rdi
    r8 = v8022;

    // 0x1425cd8fa: sub r8, rax
    r8 = t44;

    // 0x1425cd902: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5069;

    // 0x1425cd909: mov rsi, r10
    rsi = v8120;

    // 0x1425cd90f: sub rdx, rax
    rdx = t45;

    // 0x1425cd912: sub rdx, r8
    rdx = v8131;

    // 0x1425cd915: sub rsi, r9
    rsi = t43;

    // 0x1425cd918: sub rsi, rax
    rsi = t46;

    // 0x1425cd91b: add rax, r11
    rax = t47;

    // 0x1425cd91e: add rax, rdi
    rax = v8163;

    // 0x1425cd921: mov r9, qword ptr [rbp - 0x58]
    r9 = v7637;

    // 0x1425cd929: sub rsi, rdx
    rsi = v8155;

    // 0x1425cd92c: sub rsi, r8
    rsi = v8185;

    // 0x1425cd92f: add rax, r8
    rax = v8171;

    // 0x1425cd932: add rax, rdx
    rax = v8201;

    // 0x1425cd93c: or r13, rbx
    r13 = v7887;

    // 0x1425cd947: add rax, rsi
    rax = v8209;

    // 0x1425cd951: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3036;

    // 0x1425cd955: sub rsi, r10
    rsi = v8269;

    // 0x1425cd95c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3114;

    // 0x1425cd963: sub rdx, r10
    rdx = v8283;

    // 0x1425cd966: sub rdx, r15
    rdx = v8285;

    // 0x1425cd969: sub rsi, r15
    rsi = v8271;

    // 0x1425cd970: mov rcx, rdx
    rcx = v8293;

    // 0x1425cd973: imul rcx, r12
    rcx = v8311;

    // 0x1425cd977: add rax, rcx
    rax = v8313;

    // 0x1425cd97a: sub rsi, rcx
    rsi = t48;

    // 0x1425cd97d: sub rdx, rcx
    rdx = t49;

    // 0x1425cd980: mov r11, qword ptr [rbp - 8]
    r11 = v7619;

    // 0x1425cd988: add rax, rsi
    rax = v8317;

    // 0x1425cd98b: sub rdx, rsi
    rdx = v8333;

    // 0x1425cd98e: mov rcx, rbx
    rcx = v7887;

    // 0x1425cd991: mov rsi, r9
    rsi = v8179;

    // 0x1425cd994: or rcx, r9
    rcx = v8179;

    // 0x1425cd99b: add rdx, rax
    rdx = v8347;

    // 0x1425cd9a8: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3049;

    // 0x1425cd9bc: or r11, r12
    r11 = v8094;

    // 0x1425cd9c3: or rsi, r11
    rsi = v8420;

    // 0x1425cd9e1: mov r10, r13
    r10 = v8399;

    // 0x1425cd9f2: mov rdi, r14
    rdi = v8016;

    // 0x1425cda24: or r8, rax
    r8 = v8597;

    // 0x1425cda93: sub r8, qword ptr [rbp - 0x110]
    r8 = t50;

    // 0x1425cda9a: add r8, r14
    r8 = v8816;

    // 0x1425cda9d: imul r8, qword ptr [rbp - 0xc0]
    r8 = v8824;

    // 0x1425cdaa5: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5069;

    // 0x1425cdaaf: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3049;

    // 0x1425cdacc: mov rcx, r15
    rcx = v8836;

    // 0x1425cdafe: or r11, r9
    r11 = v8957;

    // 0x1425cdb3d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6560;

    // 0x1425cdb56: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6507;

    // 0x1425cdb5d: mov r14, qword ptr [rbp - 0x78]
    r14 = v6787;

    // 0x1425cdb8b: mov rcx, r15
    rcx = v9178;

    // 0x1425cdb9b: mov rax, qword ptr [rbp - 0x110]
    rax = v3088;

    // 0x1425cdba2: sub r11, rax
    r11 = t51;

    // 0x1425cdba5: add r11, rcx
    r11 = v9198;

    // 0x1425cdba8: add rax, r8
    rax = t52;

    // 0x1425cdbab: sub r11, r8
    r11 = t53;

    // 0x1425cdbb3: add r11, rax
    r11 = v9214;

    // 0x1425cdbb6: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3101;

    // 0x1425cdbbd: mov rax, rcx
    rax = v9242;

    // 0x1425cdbc0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6607;

    // 0x1425cdbcc: add rax, rdx
    rax = v9246;

    // 0x1425cdbd9: add rcx, qword ptr [rbp - 0x118]
    rcx = v9275;

    // 0x1425cdbe0: imul rcx, qword ptr [rbp - 0x60]
    rcx = v9283;

    // 0x1425cdbe5: mov r10, rcx
    r10 = v9291;

    // 0x1425cdbf2: mov r9, qword ptr [rbp - 0x100]
    r9 = v3712;

    // 0x1425cdbf9: mov r8, r9
    r8 = v9299;

    // 0x1425cdbfc: xor r8, rsi
    r8 = v9297;

    // 0x1425cdc03: mov rcx, r8
    rcx = v9310;

    // 0x1425cdc0a: mov rdx, r8
    rdx = v9310;

    // 0x1425cdc28: mov rsi, r9
    rsi = v9299;

    // 0x1425cdc2b: xor rsi, rax
    rsi = v9358;

    // 0x1425cdc32: mov rcx, rsi
    rcx = v9369;

    // 0x1425cdc39: mov r8, rsi
    r8 = v9369;

    // 0x1425cdc67: mov r14, qword ptr [rbp - 0x160]
    r14 = v3930;

    // 0x1425cdc6e: sub r14, r10
    r14 = v9435;

    // 0x1425cdc82: mov r8, rcx
    r8 = v9427;

    // 0x1425cdc96: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3725;

    // 0x1425cdcbc: mov r12, qword ptr [rbp - 0x190]
    r12 = v2673;

    // 0x1425cdcc3: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v7993;

    // 0x1425cdcce: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8250;

    // 0x1425cdcda: mov r9, qword ptr [rbp - 0xf0]
    r9 = v8378;

    // 0x1425cdd0c: mov r11, r15
    r11 = v9187;

    // 0x1425cdd12: sub rax, r10
    rax = v9672;

    // 0x1425cdd15: sub rax, r14
    rax = v9679;

    // 0x1425cdd1b: add r14, r10
    r14 = v9339;

    // 0x1425cdd1e: mov r15, qword ptr [rbp - 0xe0]
    r15 = v7887;

    // 0x1425cdd29: add r14, rax
    r14 = v9713;

    // 0x1425cdd34: mov rax, qword ptr [rbp - 0xa0]
    rax = v6944;

    // 0x1425cdd42: mov r9, qword ptr [rbp - 0x98]
    r9 = v7048;

    // 0x1425cdd4d: or r9, rax
    r9 = v9747;

    // 0x1425cdd5e: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3127;

    // 0x1425cdd65: imul rdx, r8
    rdx = t54;

    // 0x1425cdd69: mov r10, qword ptr [rbp - 0x20]
    r10 = v5242;

    // 0x1425cdd6d: or r9, r10
    r9 = v9754;

    // 0x1425cdd70: imul r9, r8
    r9 = v9765;

    // 0x1425cdd82: imul rax, r9
    rax = t55;

    // 0x1425cdd86: add rax, rdx
    rax = t56;

    // 0x1425cdd89: imul r8, rsi
    r8 = t57;

    // 0x1425cdd8d: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4608;

    // 0x1425cdd98: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4531;

    // 0x1425cdd9f: or rdx, rsi
    rdx = v9806;

    // 0x1425cdda5: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4733;

    // 0x1425cddb0: add rdx, rsi
    rdx = v9831;

    // 0x1425cddb3: mov rsi, r9
    rsi = v9780;

    // 0x1425cddb6: imul rsi, rcx
    rsi = t58;

    // 0x1425cddba: add rsi, r8
    rsi = t59;

    // 0x1425cddbd: add rdx, rsi
    rdx = v9852;

    // 0x1425cddc0: add rsi, qword ptr [rbp - 0x108]
    rsi = v9852;

    // 0x1425cddc7: mov r14, qword ptr [rbp - 0x58]
    r14 = v7637;

    // 0x1425cddcf: add rax, rdx
    rax = v9792;

    // 0x1425cddd2: sub rsi, rdx
    rsi = v9868;

    // 0x1425cddd9: mov r11, r15
    r11 = v9711;

    // 0x1425cdddc: add rsi, rax
    rsi = v9882;

    // 0x1425cddf5: mov r9, qword ptr [rbp - 0x198]
    r9 = v3140;

    // 0x1425cddfc: sub r9, rsi
    r9 = t60;

    // 0x1425cde09: lea r8, [r9 + rax]
    r8 = t61;

    // 0x1425cde12: lea rdx, [rsi + r8]
    rdx = v9925;

    // 0x1425cde1d: mov r15, qword ptr [rbp - 0x48]
    r15 = v7453;

    // 0x1425cde21: imul rcx, r15
    rcx = v9960;

    // 0x1425cde28: add r9, rax
    r9 = t62;

    // 0x1425cde31: add rax, qword ptr [rbp - 0x150]
    rax = v5608;

    // 0x1425cde38: mov rsi, r9
    rsi = v9976;

    // 0x1425cde3b: sub rsi, r8
    rsi = v10008;

    // 0x1425cde3e: sub rax, r8
    rax = v10000;

    // 0x1425cde41: mov r8, qword ptr [rbp - 8]
    r8 = v7619;

    // 0x1425cde49: sub rdi, rsi
    rdi = v9984;

    // 0x1425cde50: sub rax, rsi
    rax = v10018;

    // 0x1425cde53: sub rax, rdi
    rax = v10044;

    // 0x1425cde5e: add rcx, rsi
    rcx = v10064;

    // 0x1425cde61: add rcx, rdi
    rcx = v10072;

    // 0x1425cde71: add rdx, rax
    rdx = v10060;

    // 0x1425cde7c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6806;

    // 0x1425cde83: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7136;

    // 0x1425cde9a: mov rdx, r10
    rdx = v9771;

    // 0x1425cdea1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7573;

    // 0x1425cdeab: sub rcx, rax
    rcx = v10147;

    // 0x1425cdeae: mov rdi, rcx
    rdi = v10155;

    // 0x1425cdec9: mov r10, r8
    r10 = v10026;

    // 0x1425cdecc: add rsi, rax
    rsi = v10175;

    // 0x1425cdedc: add rax, rcx
    rax = v10199;

    // 0x1425cdef1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7065;

    // 0x1425cdf11: add rcx, rsi
    rcx = v10240;

    // 0x1425cdf18: sub rsi, rcx
    rsi = v10236;

    // 0x1425cdf25: lea rdi, [rsi + rdx]
    rdi = v10262;

    // 0x1425cdf29: imul rdi, r15
    rdi = v10264;

    // 0x1425cdf41: sub rsi, r8
    rsi = v10270;

    // 0x1425cdf4b: sub rsi, rdx
    rsi = v10292;

    // 0x1425cdf60: sub rsi, r9
    rsi = v10312;

    // 0x1425cdf74: add rax, qword ptr [rbp - 0x70]
    rax = v3075;

    // 0x1425cdf78: add rax, rcx
    rax = v10356;

    // 0x1425cdf7e: add rax, r8
    rax = v10372;

    // 0x1425cdf81: add rax, rdx
    rax = v10380;

    // 0x1425cdf84: add rax, r9
    rax = v10388;

    // 0x1425cdf87: add rax, r10
    rax = v10396;

    // 0x1425cdfa1: pop rbp
    rbp = v2057;

    // 0x14049dc1b: mov rsp, r12
    rsp = v9571;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9586;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9599;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v9234;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9717;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9904;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10098;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10462;

    // 0x14014ff7b: mov rax, rcx
    rax = v10456;

    // 0x14014ff88: mov r10, rsi
    r10 = v10590;

    // 0x14014ff8b: imul r10, r8
    r10 = t63;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10598;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t64;

    // 0x14014ff96: mov rcx, r10
    rcx = v10598;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t65;

    // 0x14014ff9d: shr rbx, cl
    rbx = t66;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10512;

    // 0x14014ffa3: xor rbx, r10
    rbx = t67;

    // 0x14014ffa6: imul rbx, r8
    rbx = t68;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t69;

    // 0x14014ffad: shl rax, 0x30
    rax = t70;

    // 0x14014ffb1: or rax, r9
    rax = t71;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t72;

    // 0x14014ffc9: neg rcx
    rcx = t73;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t74;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t75;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t76;

    // 0x14014fff8: imul rdx, rbx
    rdx = t77;

    // 0x140150003: sub r9, rdx
    r9 = t78;

    // 0x140150006: mov rdx, rax
    rdx = v10654;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t79;
    *(uint8_t*)0x7fff001fee4e = t80;
    *(uint8_t*)0x7fff001fee4d = t81;
    *(uint8_t*)0x7fff001fee4c = t82;
    *(uint8_t*)0x7fff001fee4b = t83;
    *(uint8_t*)0x7fff001fee4a = t84;
    *(uint8_t*)0x7fff001fee49 = t85;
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
    *(uint8_t*)0x7fff001fee77 = t86;
    *(uint8_t*)0x7fff001fee76 = t87;
    *(uint8_t*)0x7fff001fee75 = t88;
    *(uint8_t*)0x7fff001fee74 = t89;
    *(uint8_t*)0x7fff001fee73 = t90;
    *(uint8_t*)0x7fff001fee72 = t91;
    *(uint8_t*)0x7fff001fee71 = t92;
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
    *(uint8_t*)0x7fff001fee97 = t93;
    *(uint8_t*)0x7fff001fee96 = t94;
    *(uint8_t*)0x7fff001fee95 = t95;
    *(uint8_t*)0x7fff001fee94 = t96;
    *(uint8_t*)0x7fff001fee93 = t97;
    *(uint8_t*)0x7fff001fee92 = t98;
    *(uint8_t*)0x7fff001fee91 = t99;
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
    *(uint8_t*)0x7fff001feecf = t100;
    *(uint8_t*)0x7fff001feece = t101;
    *(uint8_t*)0x7fff001feecd = t102;
    *(uint8_t*)0x7fff001feecc = t103;
    *(uint8_t*)0x7fff001feecb = t104;
    *(uint8_t*)0x7fff001feeca = t105;
    *(uint8_t*)0x7fff001feec9 = t106;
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
    *(uint8_t*)0x7fff001fee27 = t107;
    *(uint8_t*)0x7fff001fee26 = t108;
    *(uint8_t*)0x7fff001fee25 = t109;
    *(uint8_t*)0x7fff001fee24 = t110;
    *(uint8_t*)0x7fff001fee23 = t111;
    *(uint8_t*)0x7fff001fee22 = t112;
    *(uint8_t*)0x7fff001fee21 = t113;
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
    *(uint8_t*)0x7fff001fef2f = t114;
    *(uint8_t*)0x7fff001fef2e = t115;
    *(uint8_t*)0x7fff001fef2d = t116;
    *(uint8_t*)0x7fff001fef2c = t117;
    *(uint8_t*)0x7fff001fef2b = t118;
    *(uint8_t*)0x7fff001fef2a = t119;
    *(uint8_t*)0x7fff001fef29 = t120;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t121;
    *(uint8_t*)0x7fff001fef3e = t122;
    *(uint8_t*)0x7fff001fef3d = t123;
    *(uint8_t*)0x7fff001fef3c = t124;
    *(uint8_t*)0x7fff001fef3b = t125;
    *(uint8_t*)0x7fff001fef3a = t126;
    *(uint8_t*)0x7fff001fef39 = t127;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t128;
    *(uint8_t*)0x7fff001fef46 = t129;
    *(uint8_t*)0x7fff001fef45 = t130;
    *(uint8_t*)0x7fff001fef44 = t131;
    *(uint8_t*)0x7fff001fef43 = t132;
    *(uint8_t*)0x7fff001fef42 = t133;
    *(uint8_t*)0x7fff001fef41 = t134;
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
    *(uint8_t*)0x7fff001fef67 = t135;
    *(uint8_t*)0x7fff001fef66 = t136;
    *(uint8_t*)0x7fff001fef65 = t137;
    *(uint8_t*)0x7fff001fef64 = t138;
    *(uint8_t*)0x7fff001fef63 = t139;
    *(uint8_t*)0x7fff001fef62 = t140;
    *(uint8_t*)0x7fff001fef61 = t141;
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
    *(uint8_t*)0x7fff001fef97 = t142;
    *(uint8_t*)0x7fff001fef96 = t143;
    *(uint8_t*)0x7fff001fef95 = t144;
    *(uint8_t*)0x7fff001fef94 = t145;
    *(uint8_t*)0x7fff001fef93 = t146;
    *(uint8_t*)0x7fff001fef92 = t147;
    *(uint8_t*)0x7fff001fef91 = t148;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t149;
    *(uint8_t*)0x7fff001fef9e = t150;
    *(uint8_t*)0x7fff001fef9d = t151;
    *(uint8_t*)0x7fff001fef9c = t152;
    *(uint8_t*)0x7fff001fef9b = t153;
    *(uint8_t*)0x7fff001fef9a = t154;
    *(uint8_t*)0x7fff001fef99 = t155;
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
    *(uint8_t*)0x7fff001fefb7 = t156;
    *(uint8_t*)0x7fff001fefb6 = t157;
    *(uint8_t*)0x7fff001fefb5 = t158;
    *(uint8_t*)0x7fff001fefb4 = t159;
    *(uint8_t*)0x7fff001fefb3 = t160;
    *(uint8_t*)0x7fff001fefb2 = t161;
    *(uint8_t*)0x7fff001fefb1 = t162;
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

    // 0x1403e0411: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140110dc5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140110dd6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425cc888: push rbp
    *(uint8_t*)0x7fff001fee37 = t135;
    *(uint8_t*)0x7fff001fee36 = t136;
    *(uint8_t*)0x7fff001fee35 = t137;
    *(uint8_t*)0x7fff001fee34 = t138;
    *(uint8_t*)0x7fff001fee33 = t139;
    *(uint8_t*)0x7fff001fee32 = t140;
    *(uint8_t*)0x7fff001fee31 = t141;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425cc8a7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x306ad56411a1cf20;

    // 0x1425cc8aa: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xc5;
    *(uint8_t*)0x7fff001fedce = 0xd7;
    *(uint8_t*)0x7fff001fedcd = 0xe7;
    *(uint8_t*)0x7fff001fedcc = 0xe4;
    *(uint8_t*)0x7fff001fedcb = 0x27;
    *(uint8_t*)0x7fff001fedca = 0x7b;
    *(uint8_t*)0x7fff001fedc9 = 0xd8;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1425cc8b4: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2822;

    // 0x1425cc8c6: mov r8d, ecx
    *(bytes<0>*)<sym> = t163;

    // 0x1425cc8c9: and r8d, r9d
    *(bytes<0>*)<sym> = t164;

    // 0x1425cc8cc: lea eax, [rcx + 0x101]
    *(bytes<0>*)<sym> = t165;

    // 0x1425cc8d2: and eax, r9d
    *(bytes<0>*)<sym> = t166;

    // 0x1425cc8db: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t167;
    *(uint8_t*)0x7fff001fee2e = t168;
    *(uint8_t*)0x7fff001fee2d = t169;
    *(uint8_t*)0x7fff001fee2c = t170;
    *(uint8_t*)0x7fff001fee2b = t171;
    *(uint8_t*)0x7fff001fee2a = t172;
    *(uint8_t*)0x7fff001fee29 = t173;
    *(uint64_t*)0x7fff001fee28 = v2837;

    // 0x1425cc8e3: mov ebx, edi
    *(bytes<0>*)<sym> = t174;

    // 0x1425cc8e5: and ebx, r9d
    *(bytes<0>*)<sym> = t175;

    // 0x1425cc8e8: cmp eax, r8d
    *(bytes<0>*)<sym> = t176;

    // 0x1425cc8eb: mov ecx, edi
    *(bytes<0>*)<sym> = t174;

    // 0x1425cc8ed: adc ecx, 0
    *(bytes<0>*)<sym> = t177;

    // 0x1425cc8f2: and edx, r9d
    *(bytes<0>*)<sym> = t178;

    // 0x1425cc903: cmp edx, ebx
    *(bytes<0>*)<sym> = t179;

    // 0x1425cc905: mov ecx, r9d
    *(bytes<0>*)<sym> = t180;

    // 0x1425cc90c: movzx ecx, cx
    *(bytes<0>*)<sym> = t181;
    *(bytes<0>*)<sym> = t182;

    // 0x1425cc92e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xc3;
    *(uint8_t*)0x7fff001fed16 = 0x3a;
    *(uint8_t*)0x7fff001fed15 = 0xa2;
    *(uint8_t*)0x7fff001fed14 = 0xcf;
    *(uint8_t*)0x7fff001fed13 = 0x9;
    *(uint8_t*)0x7fff001fed12 = 0xa3;
    *(uint8_t*)0x7fff001fed11 = 0xeb;
    *(uint64_t*)0x7fff001fed10 = v3006;

    // 0x1425cc93e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t183;
    *(uint8_t*)0x7fff001fed66 = t184;
    *(uint8_t*)0x7fff001fed65 = t185;
    *(uint8_t*)0x7fff001fed64 = t186;
    *(uint8_t*)0x7fff001fed63 = t187;
    *(uint8_t*)0x7fff001fed62 = t188;
    *(uint8_t*)0x7fff001fed61 = t189;
    *(uint64_t*)0x7fff001fed60 = v3023;

    // 0x1425cc94a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t190;
    *(uint8_t*)0x7fff001fedd6 = t191;
    *(uint8_t*)0x7fff001fedd5 = t192;
    *(uint8_t*)0x7fff001fedd4 = t193;
    *(uint8_t*)0x7fff001fedd3 = t194;
    *(uint8_t*)0x7fff001fedd2 = t195;
    *(uint8_t*)0x7fff001fedd1 = t196;
    *(uint64_t*)0x7fff001fedd0 = v3036;

    // 0x1425cc953: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v3049;

    // 0x1425cc962: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3062;

    // 0x1425cc96e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3075;

    // 0x1425cc97a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t197;
    *(uint8_t*)0x7fff001fed26 = t198;
    *(uint8_t*)0x7fff001fed25 = t199;
    *(uint8_t*)0x7fff001fed24 = t200;
    *(uint8_t*)0x7fff001fed23 = t201;
    *(uint8_t*)0x7fff001fed22 = t202;
    *(uint8_t*)0x7fff001fed21 = t203;
    *(uint64_t*)0x7fff001fed20 = v3088;

    // 0x1425cc989: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3101;

    // 0x1425cc998: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t204;
    *(uint8_t*)0x7fff001fed46 = t205;
    *(uint8_t*)0x7fff001fed45 = t206;
    *(uint8_t*)0x7fff001fed44 = t207;
    *(uint8_t*)0x7fff001fed43 = t208;
    *(uint8_t*)0x7fff001fed42 = t209;
    *(uint8_t*)0x7fff001fed41 = t210;
    *(uint64_t*)0x7fff001fed40 = v3114;

    // 0x1425cc9a7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t211;
    *(uint8_t*)0x7fff001fed3e = t212;
    *(uint8_t*)0x7fff001fed3d = t213;
    *(uint8_t*)0x7fff001fed3c = t214;
    *(uint8_t*)0x7fff001fed3b = t215;
    *(uint8_t*)0x7fff001fed3a = t216;
    *(uint8_t*)0x7fff001fed39 = t217;
    *(uint64_t*)0x7fff001fed38 = v3127;

    // 0x1425cc9b6: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t218;
    *(uint8_t*)0x7fff001fec9e = t219;
    *(uint8_t*)0x7fff001fec9d = t220;
    *(uint8_t*)0x7fff001fec9c = t221;
    *(uint8_t*)0x7fff001fec9b = t222;
    *(uint8_t*)0x7fff001fec9a = t223;
    *(uint8_t*)0x7fff001fec99 = t224;
    *(uint64_t*)0x7fff001fec98 = v3140;

    // 0x1425cca53: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3178;

    // 0x1425cca82: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3350;

    // 0x1425cca90: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3295;

    // 0x1425ccaa4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3401;

    // 0x1425ccad4: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x1425ccb11: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3529;

    // 0x1425ccb24: add ecx, 0xf0
    *(bytes<0>*)<sym> = t225;

    // 0x1425ccb2f: and ecx, esi
    *(bytes<0>*)<sym> = t226;

    // 0x1425ccb31: cmp ecx, r8d
    *(bytes<0>*)<sym> = t227;

    // 0x1425ccb34: adc edi, 0
    *(bytes<0>*)<sym> = t228;

    // 0x1425ccb41: and r8d, esi
    *(bytes<0>*)<sym> = t229;

    // 0x1425ccb44: cmp r8d, ebx
    *(bytes<0>*)<sym> = t230;

    // 0x1425ccb4c: movzx edi, r9w
    *(bytes<0>*)<sym> = t231;
    *(bytes<0>*)<sym> = t232;

    // 0x1425ccb76: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3695;

    // 0x1425ccb94: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3725;

    // 0x1425ccb9d: cmp edi, 0xb7b851
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425ccbc7: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3797;

    // 0x1425ccbd4: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425ccbe3: cmp ebx, 0xdc137a
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425ccc61: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x8a;
    *(uint8_t*)0x7fff001fecd6 = 0xf6;
    *(uint8_t*)0x7fff001fecd5 = 0xdc;
    *(uint8_t*)0x7fff001fecd4 = 0x13;
    *(uint8_t*)0x7fff001fecd3 = 0x7a;
    *(uint8_t*)0x7fff001fecd2 = 0xb7;
    *(uint8_t*)0x7fff001fecd1 = 0xb8;
    *(uint64_t*)0x7fff001fecd0 = v3930;

    // 0x1425ccc93: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3712;

    // 0x1425cccbc: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v3995;

    // 0x1425cccd5: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4152;

    // 0x1425ccd2e: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4259;

    // 0x1425ccd3e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4291;

    // 0x1425ccd6a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4339;

    // 0x1425ccd75: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4359;

    // 0x1425ccd89: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4388;

    // 0x1425cce00: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4531;

    // 0x1425cce0a: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cce13: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cce2c: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4608;

    // 0x1425cce39: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cce40: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cce60: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cce7e: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4733;

    // 0x1425ccea1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4798;

    // 0x1425ccfbb: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5036;

    // 0x1425cd014: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6d959a01a4c06c79;

    // 0x1425cd037: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5246;

    // 0x1425cd04b: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5276;

    // 0x1425cd06a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5242;

    // 0x1425cd0b7: cmp rcx, rax
    *(bytes<0>*)<sym> = t233;

    // 0x1425cd0ba: adc edi, 0
    *(bytes<0>*)<sym> = t234;

    // 0x1425cd0e2: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5454;

    // 0x1425cd0ec: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5441;

    // 0x1425cd0fd: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5494;

    // 0x1425cd115: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t235;
    *(uint8_t*)0x7fff001fee2e = t236;
    *(uint8_t*)0x7fff001fee2d = t237;
    *(uint8_t*)0x7fff001fee2c = t238;
    *(uint8_t*)0x7fff001fee2b = t239;
    *(uint8_t*)0x7fff001fee2a = t240;
    *(uint8_t*)0x7fff001fee29 = t241;
    *(uint64_t*)0x7fff001fee28 = v5432;

    // 0x1425cd120: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v5546;

    // 0x1425cd186: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5069;

    // 0x1425cd191: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5686;

    // 0x1425cd1b0: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t242;
    *(uint8_t*)0x7fff001fecee = t243;
    *(uint8_t*)0x7fff001feced = t244;
    *(uint8_t*)0x7fff001fecec = t245;
    *(uint8_t*)0x7fff001feceb = t246;
    *(uint8_t*)0x7fff001fecea = t247;
    *(uint8_t*)0x7fff001fece9 = t248;
    *(uint64_t*)0x7fff001fece8 = v5745;

    // 0x1425cd1b7: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5608;

    // 0x1425cd1ca: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v5782;

    // 0x1425cd1d4: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x3;
    *(uint8_t*)0x7fff001fed04 = 0xc1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0x3c;
    *(uint8_t*)0x7fff001fed01 = 0xa9;
    *(uint64_t*)0x7fff001fed00 = v5807;

    // 0x1425cd1ff: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5854;

    // 0x1425cd20d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x2;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v5874;

    // 0x1425cd229: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xfffffc381cf24943;

    // 0x1425cd242: cmp rbx, r13
    *(bytes<0>*)<sym> = 0xfffffc381cf24943;

    // 0x1425cd252: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cd262: cmp r9, rbx
    *(bytes<0>*)<sym> = 0xfffffe7bff7f9d40;

    // 0x1425cd268: cmp rdi, r13
    *(bytes<0>*)<sym> = 0xffffff0e2562bea3;

    // 0x1425cd283: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xeb76cc33e0;

    // 0x1425cd2c6: cmp qword ptr [rbp - 0x140], rcx
    *(bytes<0>*)<sym> = 0xffffff2a2e59c282;

    // 0x1425cd2e2: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3b9fe9b213;

    // 0x1425cd330: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6290;

    // 0x1425cd3f5: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x6;
    *(uint8_t*)0x7fff001feda6 = 0xe2;
    *(uint8_t*)0x7fff001feda5 = 0xf3;
    *(uint8_t*)0x7fff001feda4 = 0xcf;
    *(uint8_t*)0x7fff001feda3 = 0x1c;
    *(uint8_t*)0x7fff001feda2 = 0x18;
    *(uint8_t*)0x7fff001feda1 = 0x9a;
    *(uint64_t*)0x7fff001feda0 = v6507;

    // 0x1425cd417: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6545;

    // 0x1425cd41f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0x80;
    *(uint8_t*)0x7fff001fedb4 = 0x2;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x13;
    *(uint8_t*)0x7fff001fedb1 = 0x8d;
    *(uint64_t*)0x7fff001fedb0 = v6560;

    // 0x1425cd423: cmp rax, qword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = v6538;

    // 0x1425cd4c2: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x23;
    *(uint8_t*)0x7fff001fee1d = 0xe5;
    *(uint8_t*)0x7fff001fee1c = 0xf8;
    *(uint8_t*)0x7fff001fee1b = 0xe1;
    *(uint8_t*)0x7fff001fee1a = 0x9;
    *(uint8_t*)0x7fff001fee19 = 0x4a;
    *(uint64_t*)0x7fff001fee18 = v6607;

    // 0x1425cd4d0: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x14;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v6787;

    // 0x1425cd4d7: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xdc;
    *(uint8_t*)0x7fff001fed7e = 0x7;
    *(uint8_t*)0x7fff001fed7d = 0x2c;
    *(uint8_t*)0x7fff001fed7c = 0xed;
    *(uint8_t*)0x7fff001fed7b = 0xa6;
    *(uint8_t*)0x7fff001fed7a = 0x3d;
    *(uint8_t*)0x7fff001fed79 = 0xc1;
    *(uint64_t*)0x7fff001fed78 = v6806;

    // 0x1425cd500: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6857;

    // 0x1425cd549: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6944;

    // 0x1425cd594: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfb135336bb2b517e;

    // 0x1425cd59a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7048;

    // 0x1425cd5ae: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7065;

    // 0x1425cd5e5: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xc8;
    *(uint8_t*)0x7fff001fed86 = 0x8d;
    *(uint8_t*)0x7fff001fed85 = 0x48;
    *(uint8_t*)0x7fff001fed84 = 0x23;
    *(uint8_t*)0x7fff001fed83 = 0x8b;
    *(uint8_t*)0x7fff001fed82 = 0xb;
    *(uint8_t*)0x7fff001fed81 = 0x15;
    *(uint64_t*)0x7fff001fed80 = v7136;

    // 0x1425cd6fa: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7453;

    // 0x1425cd757: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v6282;

    // 0x1425cd765: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x29;
    *(uint8_t*)0x7fff001fedae = 0xd3;
    *(uint8_t*)0x7fff001fedad = 0xf6;
    *(uint8_t*)0x7fff001fedac = 0xdd;
    *(uint8_t*)0x7fff001fedab = 0xb2;
    *(uint8_t*)0x7fff001fedaa = 0x3e;
    *(uint8_t*)0x7fff001feda9 = 0x2e;
    *(uint64_t*)0x7fff001feda8 = v7573;

    // 0x1425cd785: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7619;

    // 0x1425cd814: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7637;

    // 0x1425cd861: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7891;

    // 0x1425cd89f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xc1;
    *(uint8_t*)0x7fff001fed6e = 0x67;
    *(uint8_t*)0x7fff001fed6d = 0x3a;
    *(uint8_t*)0x7fff001fed6c = 0x4a;
    *(uint8_t*)0x7fff001fed6b = 0x79;
    *(uint8_t*)0x7fff001fed6a = 0xf8;
    *(uint8_t*)0x7fff001fed69 = 0x9f;
    *(uint64_t*)0x7fff001fed68 = v7993;

    // 0x1425cd8ce: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8032;

    // 0x1425cd935: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7887;

    // 0x1425cd93f: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8228;

    // 0x1425cd94a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t249;
    *(uint8_t*)0x7fff001fed66 = t250;
    *(uint8_t*)0x7fff001fed65 = t251;
    *(uint8_t*)0x7fff001fed64 = t252;
    *(uint8_t*)0x7fff001fed63 = t253;
    *(uint8_t*)0x7fff001fed62 = t254;
    *(uint8_t*)0x7fff001fed61 = t255;
    *(uint64_t*)0x7fff001fed60 = v8250;

    // 0x1425cd99e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t256;
    *(uint8_t*)0x7fff001fed46 = t257;
    *(uint8_t*)0x7fff001fed45 = t258;
    *(uint8_t*)0x7fff001fed44 = t259;
    *(uint8_t*)0x7fff001fed43 = t260;
    *(uint8_t*)0x7fff001fed42 = t261;
    *(uint8_t*)0x7fff001fed41 = t262;
    *(uint64_t*)0x7fff001fed40 = v8378;

    // 0x1425cd9bf: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8420;

    // 0x1425cd9c6: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8438;

    // 0x1425cd9d9: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint8_t*)0x7fff001fee00 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x400;

    // 0x1425cd9ee: mov dword ptr [rbp - 0x2c], r12d
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x60;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x600000;

    // 0x1425cda00: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cda09: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1425cda41: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cda4b: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cda5a: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0xffa00000;

    // 0x1425cda67: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0xa00000;

    // 0x1425cdadc: cmp dword ptr [rbp - 0x30], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cdae5: cmp r11d, edx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1425cdb1d: cmp dword ptr [rbp - 0x2c], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cdb29: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cdb3b: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffa00000;

    // 0x1425cdb61: mov qword ptr [rsi + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9087;

    // 0x1425cdb6d: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0xa00000;

    // 0x1425cdc91: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cdcb9: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cdcca: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0xc1;
    *(uint8_t*)0x7fff001fee46 = 0x67;
    *(uint8_t*)0x7fff001fee45 = 0x3a;
    *(uint8_t*)0x7fff001fee44 = 0x4a;
    *(uint8_t*)0x7fff001fee43 = 0x79;
    *(uint8_t*)0x7fff001fee42 = 0xf8;
    *(uint8_t*)0x7fff001fee41 = 0x9f;
    *(uint64_t*)0x7fff001fee40 = v9573;

    // 0x1425cdcd5: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
    *(uint64_t*)0x7fff001fee48 = v9586;

    // 0x1425cdce1: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t270;
    *(uint8_t*)0x7fff001fee76 = t271;
    *(uint8_t*)0x7fff001fee75 = t272;
    *(uint8_t*)0x7fff001fee74 = t273;
    *(uint8_t*)0x7fff001fee73 = t274;
    *(uint8_t*)0x7fff001fee72 = t275;
    *(uint8_t*)0x7fff001fee71 = t276;
    *(uint64_t*)0x7fff001fee70 = v9599;

    // 0x1425cdce6: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t277;
    *(uint8_t*)0x7fff001fef2e = t278;
    *(uint8_t*)0x7fff001fef2d = t279;
    *(uint8_t*)0x7fff001fef2c = t280;
    *(uint8_t*)0x7fff001fef2b = t281;
    *(uint8_t*)0x7fff001fef2a = t282;
    *(uint8_t*)0x7fff001fef29 = t283;
    *(uint64_t*)0x7fff001fef28 = v9234;

    // 0x1425cdcf5: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425cdd2c: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9717;

    // 0x1425cdddf: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t284;
    *(uint8_t*)0x7fff001fef9e = t285;
    *(uint8_t*)0x7fff001fef9d = t286;
    *(uint8_t*)0x7fff001fef9c = t287;
    *(uint8_t*)0x7fff001fef9b = t288;
    *(uint8_t*)0x7fff001fef9a = t289;
    *(uint8_t*)0x7fff001fef99 = t290;
    *(uint64_t*)0x7fff001fef98 = v9904;

    // 0x1425cde74: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10098;

    // 0x1425cdedf: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10207;

    // 0x14049dc1e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x14049dc23;

    // 0x14049dc2b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = 0x14049dc2f;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t291;
    *(uint8_t*)0x7fff001feff6 = t292;
    *(uint8_t*)0x7fff001feff5 = t293;
    *(uint8_t*)0x7fff001feff4 = t294;
    *(uint8_t*)0x7fff001feff3 = t295;
    *(uint8_t*)0x7fff001feff2 = t296;
    *(uint8_t*)0x7fff001feff1 = t297;
    *(uint64_t*)0x7fff001feff0 = v10468;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t298;
    *(uint8_t*)0x7fff001fefee = t299;
    *(uint8_t*)0x7fff001fefed = t300;
    *(uint8_t*)0x7fff001fefec = t301;
    *(uint8_t*)0x7fff001fefeb = t302;
    *(uint8_t*)0x7fff001fefea = t303;
    *(uint8_t*)0x7fff001fefe9 = t304;
    *(uint64_t*)0x7fff001fefe8 = v10476;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t305;
    *(uint8_t*)0x7fff001fefe6 = t306;
    *(uint8_t*)0x7fff001fefe5 = t307;
    *(uint8_t*)0x7fff001fefe4 = t308;
    *(uint8_t*)0x7fff001fefe3 = t309;
    *(uint8_t*)0x7fff001fefe2 = t310;
    *(uint8_t*)0x7fff001fefe1 = t311;
    *(uint64_t*)0x7fff001fefe0 = v10508;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t312;
    *(uint8_t*)0x7fff001fefde = t313;
    *(uint8_t*)0x7fff001fefdd = t314;
    *(uint8_t*)0x7fff001fefdc = t315;
    *(uint8_t*)0x7fff001fefdb = t316;
    *(uint8_t*)0x7fff001fefda = t317;
    *(uint8_t*)0x7fff001fefd9 = t318;
    *(uint64_t*)0x7fff001fefd8 = v10506;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;
```
