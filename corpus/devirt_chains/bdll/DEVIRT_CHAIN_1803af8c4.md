# Devirtualized pseudocode — chain bdll_1803af8c4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803af8c4` |
| seed | `0xeb2460e1871cd826` |
| insns_emulated | `1187` |
| expected_insns | `10538` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803dfa0d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803dfa0d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1035 |
| raw mem_writes | 1264 |
| stmts after lifting | 2299 |
| constant-only writes before fold | 1457 |
| constant-only writes after fold  | 1457 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 676 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x17fffb669
   rsp = 0x7fff001fee38
   rip = 0x1803dfa0d
```

## CSE common sub-expressions

```
    t1 = (v2830 & v2828)
    t2 = (0x60 + v2826)
    t3 = (v2841 >> 0x27)
    t4 = (v2839 & v2828)
    t5 = zext<?>(v2865)
    t6 = zext<?>(v2868)
    t7 = (v2869 << 0x27)
    t8 = (v2850 - v2884)
    t9 = (v2886 + v2877)
   t10 = (v2826 + v2906)
   t11 = (v2908 & v2828)
   t12 = zext<?>(v2936)
   t13 = zext<?>(v2939)
   t14 = (v2940 << 0x27)
   t15 = (v2948 | v2921)
   t16 = (v3017 - v2955)
   t17 = (0x70 + v2826)
   t18 = (v3031 & v2828)
   t19 = zext<?>(v3193)
   t20 = zext<?>(v3209)
   t21 = (v3210 << 0x27)
   t22 = (v3218 | v3033)
   t23 = (v3336 - v3265)
   t24 = (v3265 - v2955)
   t25 = (v3635 + v3365)
   t26 = (v3655 + v3653)
   t27 = (v3657 & v3659)
   t28 = zext<?>(v3676)
   t29 = zext<?>(v3679)
   t30 = (v3680 << 0x27)
   t31 = (v3701 | v3661)
   t32 = (v3717 - v3708)
   t33 = (v3746 - v3748)
   t34 = (v3930 + v3748)
   t35 = (v3937 - v3919)
   t36 = (v3953 + v3945)
   t37 = (v3655 + v4034)
   t38 = (v4036 & v3846)
   t39 = zext<?>(v4055)
   t40 = (v4056 << 0x27)
   t41 = (v4064 | v4038)
   t42 = (v3996 - v4071)
   t43 = (v4178 - v4086)
   t44 = (v4874 + v4210)
   t45 = (v5490 ^ v5486)
   t46 = (v5492 * v5486)
   t47 = (v5503 >> 0x3c)
   t48 = (v5512 >> 0x20)
   t49 = (v5514 >> (zext<64>(extract<7:0>(v5505)) & 0x3f))
   t50 = (v5521 ^ v5499)
   t51 = (v5537 ^ v5535)
   t52 = (v5539 * v5535)
   t53 = (v5550 >> 0x3c)
   t54 = (v5559 >> 0x20)
   t55 = (v5561 >> (zext<64>(extract<7:0>(v5552)) & 0x3f))
   t56 = (v5528 * v5486)
   t57 = (v5568 ^ v5546)
   t58 = (v5579 * v5535)
   t59 = (v5586 ^ v5575)
   t60 = concat(0x0, ((v5664 == 1) ? 0x1 : 0x0))
   t61 = (v5683 ^ v5681)
   t62 = (v5685 * v5681)
   t63 = (v5696 >> 0x3c)
   t64 = (v5705 >> 0x20)
   t65 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
   t66 = (v5714 ^ v5692)
   t67 = (v5721 * v5681)
   t68 = (v5728 ^ v5575)
   t69 = concat(0x0, ((v5747 == 1) ? 0x1 : 0x0))
   t70 = (v5757 ^ v5755)
   t71 = (v5759 * v5755)
   t72 = (v5770 >> 0x3c)
   t73 = (v5779 >> 0x20)
   t74 = (v5781 >> (zext<64>(extract<7:0>(v5772)) & 0x3f))
   t75 = (v5788 ^ v5766)
   t76 = (v5795 * v5755)
   t77 = zext<?>(v5806)
   t78 = concat(extract<63:8>(v5807), (((v5664 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)))
   t79 = concat(extract<63:8>(v5807), 0x0)
   t80 = (v5802 ^ v5575)
   t81 = concat(0x0, ((v5845 == 1) ? 0x1 : 0x0))
   t82 = (v5488 ^ v5856)
   t83 = (v5858 * v5856)
   t84 = (v5869 >> 0x3c)
   t85 = (v5878 >> 0x20)
   t86 = (v5880 >> (zext<64>(extract<7:0>(v5871)) & 0x3f))
   t87 = (v5887 ^ v5865)
   t88 = (v5894 * v5856)
   t89 = (v5901 ^ v5575)
   t90 = (v5928 + v5920)
   t91 = (v5987 * v3061)
   t92 = (v6000 ^ v5998)
   t93 = (v6002 * v5998)
   t94 = (v6013 >> 0x3c)
   t95 = (v6022 >> 0x20)
   t96 = (v6024 >> (zext<64>(extract<7:0>(v6015)) & 0x3f))
   t97 = (v6031 ^ v6009)
   t98 = (v6048 * v5998)
   t99 = (v6061 ^ v6059)
  t100 = (v6063 * v6059)
  t101 = (v6074 >> 0x3c)
  t102 = (v6083 >> 0x20)
  t103 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
  t104 = (v6092 ^ v6070)
  t105 = (v6099 * v6059)
  t106 = (v6106 ^ v6055)
  t107 = concat(0x0, ((v6191 == 0) ? 0x1 : 0x0))
  t108 = (v6204 ^ v6202)
  t109 = (v6206 * v6202)
  t110 = (v6217 >> 0x3c)
  t111 = (v6226 >> 0x20)
  t112 = (v6228 >> (zext<64>(extract<7:0>(v6219)) & 0x3f))
  t113 = (v6235 ^ v6213)
  t114 = (v6242 * v6202)
  t115 = (v6249 ^ v6055)
  t116 = concat(0x0, ((v6275 == 0) ? 0x1 : 0x0))
  t117 = (v5994 ^ v6286)
  t118 = (v6288 * v6286)
  t119 = (v6299 >> 0x3c)
  t120 = (v6308 >> 0x20)
  t121 = (v6310 >> (zext<64>(extract<7:0>(v6301)) & 0x3f))
  t122 = (v6317 ^ v6295)
  t123 = (v6324 * v6286)
  t124 = (v6331 ^ v6055)
  t125 = zext<?>(v6342)
  t126 = zext<?>(v6345)
  t127 = concat(0x0, ((v6368 == 0) ? 0x1 : 0x0))
  t128 = zext<?>(v6372)
  t129 = zext<?>(v6537)
  t130 = -(v6685)
  t131 = (v6685 * v6815)
  t132 = (v6981 + v6991)
  t133 = (v7362 - v7353)
  t134 = (v7353 + v7372)
  t135 = (v7386 - v7376)
  t136 = (v7401 + v7393)
  t137 = (v7364 - v7415)
  t138 = (v7441 - v7376)
  t139 = -(v7376)
  t140 = (v7534 * v7360)
  t141 = (v7536 - v7376)
  t142 = (v7704 * v7706)
  t143 = (v7736 * v7732)
  t144 = (v7738 + v7708)
  t145 = (v7750 * v7706)
  t146 = (v7732 * v7702)
  t147 = (v7756 + v7752)
  t148 = -(v7830)
  t149 = -(v7844)
  t150 = zext<?>(v8090)
  t151 = concat(extract<63:8>(v8091), (((v5845 == 1) ? 0x1 : 0x0) & ((v5747 == 1) ? 0x1 : 0x0)))
  t152 = concat(extract<63:8>(v8091), 0x0)
  t153 = zext<?>(v8125)
  t154 = zext<?>(v8130)
  t155 = concat(extract<63:8>(v8128), (((v6368 == 0) ? 0x1 : 0x0) | ((v6275 == 0) ? 0x1 : 0x0)))
  t156 = zext<?>(v8140)
  t157 = concat(extract<63:8>(v8143), (((v6191 == 0) ? 0x1 : 0x0) | (((v6368 == 0) ? 0x1 : 0x0) | ((v6275 == 0) ? 0x1 : 0x0))))
  t158 = zext<?>(v8153)
  t159 = zext<?>(v8338)
  t160 = zext<?>(v8346)
  t161 = extract<63:56>(v2059)
  t162 = extract<55:48>(v2059)
  t163 = extract<47:40>(v2059)
  t164 = extract<39:32>(v2059)
  t165 = extract<31:24>(v2059)
  t166 = extract<23:16>(v2059)
  t167 = extract<15:8>(v2059)
  t168 = extract<63:56>(v2050)
  t169 = extract<55:48>(v2050)
  t170 = extract<47:40>(v2050)
  t171 = extract<39:32>(v2050)
  t172 = extract<31:24>(v2050)
  t173 = extract<23:16>(v2050)
  t174 = extract<15:8>(v2050)
  t175 = extract<63:56>(v2056)
  t176 = extract<55:48>(v2056)
  t177 = extract<47:40>(v2056)
  t178 = extract<39:32>(v2056)
  t179 = extract<31:24>(v2056)
  t180 = extract<23:16>(v2056)
  t181 = extract<15:8>(v2056)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2049)
  t190 = extract<55:48>(v2049)
  t191 = extract<47:40>(v2049)
  t192 = extract<39:32>(v2049)
  t193 = extract<31:24>(v2049)
  t194 = extract<23:16>(v2049)
  t195 = extract<15:8>(v2049)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2054)
  t204 = extract<55:48>(v2054)
  t205 = extract<47:40>(v2054)
  t206 = extract<39:32>(v2054)
  t207 = extract<31:24>(v2054)
  t208 = extract<23:16>(v2054)
  t209 = extract<15:8>(v2054)
  t210 = extract<63:56>(v2051)
  t211 = extract<55:48>(v2051)
  t212 = extract<47:40>(v2051)
  t213 = extract<39:32>(v2051)
  t214 = extract<31:24>(v2051)
  t215 = extract<23:16>(v2051)
  t216 = extract<15:8>(v2051)
  t217 = extract<63:56>(v2247)
  t218 = extract<55:48>(v2247)
  t219 = extract<47:40>(v2247)
  t220 = extract<39:32>(v2247)
  t221 = extract<31:24>(v2247)
  t222 = extract<23:16>(v2247)
  t223 = extract<15:8>(v2247)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2053)
  t232 = extract<55:48>(v2053)
  t233 = extract<47:40>(v2053)
  t234 = extract<39:32>(v2053)
  t235 = extract<31:24>(v2053)
  t236 = extract<23:16>(v2053)
  t237 = extract<15:8>(v2053)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = (v2850 - 0x60)
  t246 = extract<31:0>(v2843)
  t247 = (v2865 + zext<?>(v2859))
  t248 = extract<63:56>(v2826)
  t249 = extract<55:48>(v2826)
  t250 = extract<47:40>(v2826)
  t251 = extract<39:32>(v2826)
  t252 = extract<31:24>(v2826)
  t253 = extract<23:16>(v2826)
  t254 = extract<15:8>(v2826)
  t255 = (v2921 - v2906)
  t256 = (v2936 + zext<?>(v2930))
  t257 = (v3033 - v2832)
  t258 = extract<63:56>(v3061)
  t259 = extract<55:48>(v3061)
  t260 = extract<47:40>(v3061)
  t261 = extract<39:32>(v3061)
  t262 = extract<31:24>(v3061)
  t263 = extract<23:16>(v3061)
  t264 = extract<15:8>(v3061)
  t265 = extract<63:56>(v3087)
  t266 = extract<55:48>(v3087)
  t267 = extract<47:40>(v3087)
  t268 = extract<39:32>(v3087)
  t269 = extract<31:24>(v3087)
  t270 = extract<23:16>(v3087)
  t271 = extract<15:8>(v3087)
  t272 = extract<63:56>(v3100)
  t273 = extract<55:48>(v3100)
  t274 = extract<47:40>(v3100)
  t275 = extract<39:32>(v3100)
  t276 = extract<31:24>(v3100)
  t277 = extract<23:16>(v3100)
  t278 = extract<15:8>(v3100)
  t279 = extract<63:56>(v3113)
  t280 = extract<55:48>(v3113)
  t281 = extract<47:40>(v3113)
  t282 = extract<39:32>(v3113)
  t283 = extract<31:24>(v3113)
  t284 = extract<23:16>(v3113)
  t285 = extract<15:8>(v3113)
  t286 = extract<63:56>(v3126)
  t287 = extract<55:48>(v3126)
  t288 = extract<47:40>(v3126)
  t289 = extract<39:32>(v3126)
  t290 = extract<31:24>(v3126)
  t291 = extract<23:16>(v3126)
  t292 = extract<15:8>(v3126)
  t293 = extract<63:56>(v3139)
  t294 = extract<55:48>(v3139)
  t295 = extract<47:40>(v3139)
  t296 = extract<39:32>(v3139)
  t297 = extract<31:24>(v3139)
  t298 = extract<23:16>(v3139)
  t299 = extract<15:8>(v3139)
  t300 = extract<63:56>(v2843)
  t301 = extract<55:48>(v2843)
  t302 = extract<47:40>(v2843)
  t303 = extract<39:32>(v2843)
  t304 = extract<31:24>(v2843)
  t305 = extract<23:16>(v2843)
  t306 = extract<15:8>(v2843)
  t307 = (v3193 + zext<?>(v3042))
  t308 = (v3661 - v3653)
  t309 = extract<31:0>(v3196)
  t310 = (v3676 + zext<?>(v3670))
  t311 = (v4038 - v4034)
  t312 = (extract<31:0>(v4053) + zext<?>(v4047))
  t313 = extract<63:56>(v4071)
  t314 = extract<55:48>(v4071)
  t315 = extract<47:40>(v4071)
  t316 = extract<39:32>(v4071)
  t317 = extract<31:24>(v4071)
  t318 = extract<23:16>(v4071)
  t319 = extract<15:8>(v4071)
  t320 = (v5642 - v5649)
  t321 = (v5732 - v5739)
  t322 = ((v5747 == 1) ? 0x1 : 0x0)
  t323 = extract<31:0>(v5668)
  t324 = (v5823 - v5830)
  t325 = ((v5845 == 1) ? 0x1 : 0x0)
  t326 = extract<31:0>(v5847)
  t327 = (v6169 - v6176)
  t328 = ((v6191 == 0) ? 0x1 : 0x0)
  t329 = extract<31:0>(v6193)
  t330 = (v6253 - v6260)
  t331 = ((v6275 == 0) ? 0x1 : 0x0)
  t332 = extract<31:0>(v6277)
  t333 = (v6342 | extract<31:0>(v6193))
  t334 = (v6335 - v6353)
  t335 = extract<31:0>(v6370)
  t336 = ((v6368 == 0) ? 0x1 : 0x0)
  t337 = (v6345 | v6372)
  t338 = extract<63:56>(v6920)
  t339 = extract<55:48>(v6920)
  t340 = extract<47:40>(v6920)
  t341 = extract<39:32>(v6920)
  t342 = extract<31:24>(v6920)
  t343 = extract<23:16>(v6920)
  t344 = extract<15:8>(v6920)
  t345 = extract<63:56>(v7656)
  t346 = extract<55:48>(v7656)
  t347 = extract<47:40>(v7656)
  t348 = extract<39:32>(v7656)
  t349 = extract<31:24>(v7656)
  t350 = extract<23:16>(v7656)
  t351 = extract<15:8>(v7656)
  t352 = extract<63:56>(v7781)
  t353 = extract<55:48>(v7781)
  t354 = extract<47:40>(v7781)
  t355 = extract<39:32>(v7781)
  t356 = extract<31:24>(v7781)
  t357 = extract<23:16>(v7781)
  t358 = extract<15:8>(v7781)
  t359 = extract<63:56>(v7905)
  t360 = extract<55:48>(v7905)
  t361 = extract<47:40>(v7905)
  t362 = extract<39:32>(v7905)
  t363 = extract<31:24>(v7905)
  t364 = extract<23:16>(v7905)
  t365 = extract<15:8>(v7905)
  t366 = (((v6191 == 0) ? 0x1 : 0x0) | (((v6368 == 0) ? 0x1 : 0x0) | ((v6275 == 0) ? 0x1 : 0x0)))
  t367 = zext<?>(v8152)
  t368 = (v8125 | v8140)
  t369 = (v8338 | v8130)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816e157b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d39b79: mov rbp, rsp
    rbp = v2770;

    // 0x180d39b83: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180d39b9d: mov r8, rdx
    r8 = v2811;

    // 0x180d39ba4: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180d39bb6: mov rsi, rax
    rsi = v2826;

    // 0x180d39bb9: and rsi, r11
    rsi = t1;

    // 0x180d39bbc: lea rcx, [rax + 0x60]
    rcx = t2;

    // 0x180d39bc0: mov rdx, rax
    rdx = v2826;

    // 0x180d39bc3: shr rdx, 0x27
    rdx = t3;

    // 0x180d39bc7: and rcx, r11
    rcx = t4;

    // 0x180d39bce: mov edi, edx
    rdi = t5;

    // 0x180d39bd0: adc edi, 0
    rdi = t6;

    // 0x180d39bd3: shl rdi, 0x27
    rdi = t7;

    // 0x180d39bde: sub rcx, rbx
    rcx = t8;

    // 0x180d39be1: add rcx, rdi
    rcx = t9;

    // 0x180d39bed: lea r8, [rax + rdi]
    r8 = t10;

    // 0x180d39bf8: and r8, r11
    r8 = t11;

    // 0x180d39bfe: mov edi, edx
    rdi = t12;

    // 0x180d39c00: adc edi, 0
    rdi = t13;

    // 0x180d39c03: shl rdi, 0x27
    rdi = t14;

    // 0x180d39c07: or rdi, r8
    rdi = t15;

    // 0x180d39c37: mov r9, rbx
    r9 = v2884;

    // 0x180d39c3a: sub r9, rdi
    r9 = t16;

    // 0x180d39c41: lea r10, [rax + 0x70]
    r10 = t17;

    // 0x180d39c45: and r10, r11
    r10 = t18;

    // 0x180d39c4b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d39c56: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d39c62: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180d39c6e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d39c7a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180d39c89: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180d39c98: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180d39ca7: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180d39cb3: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180d39ce1: mov r11d, edx
    r11 = t19;

    // 0x180d39ce4: mov r8, rdx
    r8 = v2843;

    // 0x180d39ceb: adc r11d, 0
    r11 = t20;

    // 0x180d39cef: shl r11, 0x27
    r11 = t21;

    // 0x180d39cfd: mov r14, rax
    r14 = v3191;

    // 0x180d39d00: xor r14, rsi
    r14 = v3225;

    // 0x180d39d07: mov rcx, r14
    rcx = v3236;

    // 0x180d39d0e: mov rbx, r14
    rbx = v3236;

    // 0x180d39d18: or r11, r10
    r11 = t22;

    // 0x180d39d2c: mov r10, rax
    r10 = v3191;

    // 0x180d39d2f: mov r15, rax
    r15 = v3191;

    // 0x180d39d32: xor r10, rsi
    r10 = v3283;

    // 0x180d39d39: mov rcx, r10
    rcx = v3296;

    // 0x180d39d40: mov rax, r10
    rax = v3296;

    // 0x180d39d5c: sub r10, r11
    r10 = t23;

    // 0x180d39d5f: sub r11, rdi
    r11 = t24;

    // 0x180d39d62: sub r11, r9
    r11 = v3357;

    // 0x180d39d8b: mov r14, r15
    r14 = v3287;

    // 0x180d39d8e: mov r13, r15
    r13 = v3287;

    // 0x180d39d95: xor r14, rbx
    r14 = v3410;

    // 0x180d39d9c: mov rcx, r14
    rcx = v3434;

    // 0x180d39da3: mov r15, r14
    r15 = v3434;

    // 0x180d39db7: mov rsi, rax
    rsi = v3332;

    // 0x180d39ddd: mov r14, r13
    r14 = v3414;

    // 0x180d39de0: xor r14, rax
    r14 = v3520;

    // 0x180d39de7: mov rcx, r14
    rcx = v3531;

    // 0x180d39dee: mov r15, r14
    r15 = v3531;

    // 0x180d39e14: lea rcx, [r9 + rdi]
    rcx = v2955;

    // 0x180d39e2b: imul r10, rax
    r10 = v3349;

    // 0x180d39e2f: add r10, r11
    r10 = t25;

    // 0x180d39e32: mov r15, qword ptr [rbp - 0x38]
    r15 = v2811;

    // 0x180d39e40: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2826;

    // 0x180d39e47: lea r11, [r14 + r9]
    r11 = t26;

    // 0x180d39e55: and r11, rdx
    r11 = t27;

    // 0x180d39e5b: mov r9d, r8d
    r9 = t28;

    // 0x180d39e5e: adc r9d, 0
    r9 = t29;

    // 0x180d39e6d: shl r9, 0x27
    r9 = t30;

    // 0x180d39e71: or r9, r11
    r9 = t31;

    // 0x180d39e7b: mov rcx, rdx
    rcx = v3715;

    // 0x180d39e7e: sub rcx, r9
    rcx = t32;

    // 0x180d39e81: mov r13, qword ptr [rbp - 0x60]
    r13 = v3004;

    // 0x180d39e89: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3152;

    // 0x180d39e91: mov rcx, rdx
    rcx = v3715;

    // 0x180d39e94: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3139;

    // 0x180d39e98: sub rcx, rdi
    rcx = t33;

    // 0x180d39ea5: imul r9, rcx
    r9 = v3750;

    // 0x180d39eb3: mov r8, qword ptr [rbp - 0x30]
    r8 = v2792;

    // 0x180d39ed0: mov rdx, rcx
    rdx = v3804;

    // 0x180d39ee5: mov r10, rsi
    r10 = v3733;

    // 0x180d39f08: movq xmm1, rax
    zmm1 = 0xffffffffffffffff;

    // 0x180d39f0d: punpcklqdq xmm0, xmm1
    zmm0 = 0xfffffffffffffffffbad15ca01727456;

    // 0x180d39f1e: or rsi, r11
    rsi = v3857;

    // 0x180d39f2b: mov rax, r8
    rax = v3775;

    // 0x180d39f31: add r9, rdi
    r9 = t34;

    // 0x180d39f34: sub r9, rsi
    r9 = t35;

    // 0x180d39f41: add r11, r9
    r11 = t36;

    // 0x180d39f51: mov rax, qword ptr [rbp - 0xa0]
    rax = v3688;

    // 0x180d39f58: sub r8, rax
    r8 = v3965;

    // 0x180d39f73: mov rbx, rdx
    rbx = v3996;

    // 0x180d39f79: sub rbx, r11
    rbx = v4000;

    // 0x180d39f84: add r10, rax
    r10 = v3972;

    // 0x180d39f87: mov r15, rax
    r15 = v3972;

    // 0x180d39f90: lea r9, [r14 + r8]
    r9 = t37;

    // 0x180d39f94: and r9, rcx
    r9 = t38;

    // 0x180d39f9a: mov rax, qword ptr [rbp - 0x10]
    rax = v2843;

    // 0x180d39f9e: adc eax, 0
    rax = t39;

    // 0x180d39fa1: shl rax, 0x27
    rax = t40;

    // 0x180d39fa5: or rax, r9
    rax = t41;

    // 0x180d39fa8: sub rdx, rax
    rdx = t42;

    // 0x180d39fab: mov rdi, rax
    rdi = v4071;

    // 0x180d39fba: mov rax, qword ptr [rbp - 0x58]
    rax = v3287;

    // 0x180d39fbe: mov r8, rax
    r8 = v4114;

    // 0x180d39fce: add r9, rax
    r9 = v4125;

    // 0x180d39fd4: mov r14, rax
    r14 = v4114;

    // 0x180d39fd7: mov r13, rax
    r13 = v4114;

    // 0x180d39ff3: sub r8, rdi
    r8 = t43;

    // 0x180d39ff6: sub r8, rdx
    r8 = v4202;

    // 0x180d39ff9: mov rdx, r15
    rdx = v4032;

    // 0x180d39ffc: mov r9, r15
    r9 = v4032;

    // 0x180d3a006: mov rax, rcx
    rax = v3846;

    // 0x180d3a00c: mov rcx, r13
    rcx = v4144;

    // 0x180d3a00f: sub r13, rdx
    r13 = v4144;

    // 0x180d3a019: mov r12, r13
    r12 = v4248;

    // 0x180d3a01f: mov rdi, rax
    rdi = v4237;

    // 0x180d3a03b: add r13, r15
    r13 = v4320;

    // 0x180d3a044: lea rdi, [r11 + rsi]
    rdi = v3919;

    // 0x180d3a057: mov r13, rcx
    r13 = v4246;

    // 0x180d3a06a: sub rdx, rcx
    rdx = v4218;

    // 0x180d3a09f: or rax, r12
    rax = v4269;

    // 0x180d3a0bb: mov r13, rax
    r13 = v4496;

    // 0x180d3a0be: xor r13, r14
    r13 = v4528;

    // 0x180d3a0c5: mov rcx, r13
    rcx = v4539;

    // 0x180d3a0cc: mov r12, r13
    r12 = v4539;

    // 0x180d3a0ea: mov r13, rax
    r13 = v4496;

    // 0x180d3a0ed: xor r13, r15
    r13 = v4586;

    // 0x180d3a0f4: mov rcx, r13
    rcx = v4597;

    // 0x180d3a0fb: mov r14, r13
    r14 = v4597;

    // 0x180d3a126: mov r9, rax
    r9 = v4496;

    // 0x180d3a129: xor r9, r12
    r9 = v4653;

    // 0x180d3a130: mov rcx, r9
    rcx = v4664;

    // 0x180d3a137: mov r13, r9
    r13 = v4664;

    // 0x180d3a13e: shr r13, cl
    r13 = v4679;

    // 0x180d3a162: xor rax, r9
    rax = v4720;

    // 0x180d3a169: mov rcx, rax
    rcx = v4729;

    // 0x180d3a170: mov r13, rax
    r13 = v4729;

    // 0x180d3a197: mov rax, qword ptr [rbp - 0x10]
    rax = v4071;

    // 0x180d3a19b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4099;

    // 0x180d3a19f: lea rax, [rcx + rax]
    rax = v4799;

    // 0x180d3a1ac: mov r13, qword ptr [rbp - 0x30]
    r13 = v2792;

    // 0x180d3a1c6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3617;

    // 0x180d3a1d2: add rdx, r8
    rdx = t44;

    // 0x180d3a1e5: mov rcx, rax
    rcx = v4890;

    // 0x180d3a207: mov r11, rcx
    r11 = v4956;

    // 0x180d3a21b: mov r8, qword ptr [rbp - 0x68]
    r8 = v3152;

    // 0x180d3a21f: mov rsi, r8
    rsi = v4979;

    // 0x180d3a222: xor rsi, rax
    rsi = v4977;

    // 0x180d3a229: mov rcx, rsi
    rcx = v4990;

    // 0x180d3a230: mov rdx, rsi
    rdx = v4990;

    // 0x180d3a247: mov rdi, r8
    rdi = v4979;

    // 0x180d3a24a: mov r9, r8
    r9 = v4979;

    // 0x180d3a24d: xor rdi, rsi
    rdi = v5026;

    // 0x180d3a254: mov rcx, rdi
    rcx = v5039;

    // 0x180d3a25b: mov r8, rdi
    r8 = v5039;

    // 0x180d3a27a: mov rsi, r9
    rsi = v5030;

    // 0x180d3a27d: mov r10, r9
    r10 = v5030;

    // 0x180d3a280: xor rsi, rax
    rsi = v5083;

    // 0x180d3a287: mov rcx, rsi
    rcx = v5096;

    // 0x180d3a28e: mov rdi, rsi
    rdi = v5096;

    // 0x180d3a2f4: add r12, r9
    r12 = v5208;

    // 0x180d3a323: mov rax, r10
    rax = v5087;

    // 0x180d3a326: mov r8, r10
    r8 = v5087;

    // 0x180d3a329: xor r8, rdi
    r8 = v5270;

    // 0x180d3a330: mov rcx, r8
    rcx = v5283;

    // 0x180d3a337: mov r10, r8
    r10 = v5283;

    // 0x180d3a376: mov r10, rax
    r10 = v5272;

    // 0x180d3a379: xor r10, r8
    r10 = v5369;

    // 0x180d3a380: mov rcx, r10
    rcx = v5380;

    // 0x180d3a387: mov r14, r10
    r14 = v5380;

    // 0x180d3a3d1: mov r14, qword ptr [rbp - 0x90]
    r14 = v3113;

    // 0x180d3a3d8: mov rdi, r14
    rdi = v5488;

    // 0x180d3a3db: xor rdi, rsi
    rdi = t45;

    // 0x180d3a3de: imul rdi, rsi
    rdi = t46;

    // 0x180d3a3e2: mov rcx, rdi
    rcx = v5499;

    // 0x180d3a3e5: shr rcx, 0x3c
    rcx = t47;

    // 0x180d3a3e9: mov rdx, rdi
    rdx = v5499;

    // 0x180d3a3ec: shr rdx, 0x20
    rdx = t48;

    // 0x180d3a3f0: shr rdx, cl
    rdx = t49;

    // 0x180d3a3f3: xor rdx, rdi
    rdx = t50;

    // 0x180d3a400: mov r8, r14
    r8 = v5488;

    // 0x180d3a403: xor r8, rdi
    r8 = t51;

    // 0x180d3a406: imul r8, rdi
    r8 = t52;

    // 0x180d3a40a: mov rcx, r8
    rcx = v5546;

    // 0x180d3a40d: shr rcx, 0x3c
    rcx = t53;

    // 0x180d3a411: mov r10, r8
    r10 = v5546;

    // 0x180d3a414: shr r10, 0x20
    r10 = t54;

    // 0x180d3a418: shr r10, cl
    r10 = t55;

    // 0x180d3a41b: imul rdx, rsi
    rdx = t56;

    // 0x180d3a41f: xor r10, r8
    r10 = t57;

    // 0x180d3a422: imul r10, rdi
    r10 = t58;

    // 0x180d3a42a: mov rax, qword ptr [rbp - 0x60]
    rax = v3004;

    // 0x180d3a433: mov rbx, r13
    rbx = v4816;

    // 0x180d3a436: sub r9, r12
    r9 = v5202;

    // 0x180d3a443: add r13, r9
    r13 = v5615;

    // 0x180d3a451: xor r10, rdx
    r10 = t59;

    // 0x180d3a463: sete sil
    rsi = t60;

    // 0x180d3a467: mov r10, rsi
    r10 = v5666;

    // 0x180d3a47b: mov rdi, r14
    rdi = v5488;

    // 0x180d3a47e: xor rdi, rsi
    rdi = t61;

    // 0x180d3a481: imul rdi, rsi
    rdi = t62;

    // 0x180d3a485: mov rcx, rdi
    rcx = v5692;

    // 0x180d3a488: shr rcx, 0x3c
    rcx = t63;

    // 0x180d3a48c: mov r8, rdi
    r8 = v5692;

    // 0x180d3a48f: shr r8, 0x20
    r8 = t64;

    // 0x180d3a493: shr r8, cl
    r8 = t65;

    // 0x180d3a496: xor r8, rdi
    r8 = t66;

    // 0x180d3a499: imul r8, rsi
    r8 = t67;

    // 0x180d3a49d: xor r8, rdx
    r8 = t68;

    // 0x180d3a4ad: sete r11b
    r11 = t69;

    // 0x180d3a4bf: mov rdi, r14
    rdi = v5488;

    // 0x180d3a4c2: xor rdi, rsi
    rdi = t70;

    // 0x180d3a4c5: imul rdi, rsi
    rdi = t71;

    // 0x180d3a4c9: mov rcx, rdi
    rcx = v5766;

    // 0x180d3a4cc: shr rcx, 0x3c
    rcx = t72;

    // 0x180d3a4d0: mov r8, rdi
    r8 = v5766;

    // 0x180d3a4d3: shr r8, 0x20
    r8 = t73;

    // 0x180d3a4d7: shr r8, cl
    r8 = t74;

    // 0x180d3a4da: xor r8, rdi
    r8 = t75;

    // 0x180d3a4dd: imul r8, rsi
    r8 = t76;

    // 0x180d3a4e1: mov edi, r10d
    rdi = t77;

    // 0x180d3a4e4: and dil, r11b
    rdi = t78;

    // 0x180d3a4e7: and dil, al
    rdi = t79;

    // 0x180d3a4ea: xor r8, rdx
    r8 = t80;

    // 0x180d3a4fc: sete sil
    rsi = t81;

    // 0x180d3a50d: xor r14, rax
    r14 = t82;

    // 0x180d3a510: imul r14, rax
    r14 = t83;

    // 0x180d3a514: mov rcx, r14
    rcx = v5865;

    // 0x180d3a517: shr rcx, 0x3c
    rcx = t84;

    // 0x180d3a51b: mov r10, r14
    r10 = v5865;

    // 0x180d3a51e: shr r10, 0x20
    r10 = t85;

    // 0x180d3a522: shr r10, cl
    r10 = t86;

    // 0x180d3a525: xor r10, r14
    r10 = t87;

    // 0x180d3a528: imul r10, rax
    r10 = t88;

    // 0x180d3a52c: xor r10, rdx
    r10 = t89;

    // 0x180d3a52f: add r10, r9
    r10 = v5905;

    // 0x180d3a532: sub r10, r13
    r10 = v5912;

    // 0x180d3a53f: add r11, r10
    r11 = t90;

    // 0x180d3a558: mov r8, r9
    r8 = v5607;

    // 0x180d3a55b: sub r8, rax
    r8 = v5975;

    // 0x180d3a56b: imul rax, qword ptr [rbp - 0xc0]
    rax = t91;

    // 0x180d3a57d: mov r10, rax
    r10 = v5994;

    // 0x180d3a580: xor r10, r14
    r10 = t92;

    // 0x180d3a583: imul r10, r14
    r10 = t93;

    // 0x180d3a587: mov rcx, r10
    rcx = v6009;

    // 0x180d3a58a: shr rcx, 0x3c
    rcx = t94;

    // 0x180d3a58e: mov rdx, r10
    rdx = v6009;

    // 0x180d3a591: shr rdx, 0x20
    rdx = t95;

    // 0x180d3a595: shr rdx, cl
    rdx = t96;

    // 0x180d3a5a2: add rsi, r8
    rsi = v6038;

    // 0x180d3a5a5: xor rdx, r10
    rdx = t97;

    // 0x180d3a5a8: imul rdx, r14
    rdx = t98;

    // 0x180d3a5b6: mov r10, rax
    r10 = v5994;

    // 0x180d3a5b9: xor r10, r8
    r10 = t99;

    // 0x180d3a5bc: imul r10, r8
    r10 = t100;

    // 0x180d3a5c0: mov rcx, r10
    rcx = v6070;

    // 0x180d3a5c3: shr rcx, 0x3c
    rcx = t101;

    // 0x180d3a5c7: mov r14, r10
    r14 = v6070;

    // 0x180d3a5ca: shr r14, 0x20
    r14 = t102;

    // 0x180d3a5ce: shr r14, cl
    r14 = t103;

    // 0x180d3a5d1: xor r14, r10
    r14 = t104;

    // 0x180d3a5d4: imul r14, r8
    r14 = t105;

    // 0x180d3a5da: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2811;

    // 0x180d3a5e1: mov r8, qword ptr [rbp - 0x18]
    r8 = v4852;

    // 0x180d3a5fa: or rcx, r8
    rcx = v6132;

    // 0x180d3a605: xor r14, rdx
    r14 = t106;

    // 0x180d3a617: setne bl
    rbx = t107;

    // 0x180d3a627: mov rdi, rax
    rdi = v5994;

    // 0x180d3a62a: xor rdi, r10
    rdi = t108;

    // 0x180d3a62d: imul rdi, r10
    rdi = t109;

    // 0x180d3a631: mov rcx, rdi
    rcx = v6213;

    // 0x180d3a634: shr rcx, 0x3c
    rcx = t110;

    // 0x180d3a638: mov r14, rdi
    r14 = v6213;

    // 0x180d3a63b: shr r14, 0x20
    r14 = t111;

    // 0x180d3a63f: shr r14, cl
    r14 = t112;

    // 0x180d3a642: xor r14, rdi
    r14 = t113;

    // 0x180d3a645: imul r14, r10
    r14 = t114;

    // 0x180d3a649: xor r14, rdx
    r14 = t115;

    // 0x180d3a65b: setne dil
    rdi = t116;

    // 0x180d3a66c: xor rax, r10
    rax = t117;

    // 0x180d3a66f: imul rax, r10
    rax = t118;

    // 0x180d3a673: mov rcx, rax
    rcx = v6295;

    // 0x180d3a676: shr rcx, 0x3c
    rcx = t119;

    // 0x180d3a67a: mov r14, rax
    r14 = v6295;

    // 0x180d3a67d: shr r14, 0x20
    r14 = t120;

    // 0x180d3a681: shr r14, cl
    r14 = t121;

    // 0x180d3a684: xor r14, rax
    r14 = t122;

    // 0x180d3a687: imul r14, r10
    r14 = t123;

    // 0x180d3a68b: xor r14, rdx
    r14 = t124;

    // 0x180d3a68e: mov r10d, edi
    r10 = t125;

    // 0x180d3a691: or r10d, ebx
    r10 = t126;

    // 0x180d3a6a3: setne cl
    rcx = t127;

    // 0x180d3a6a6: mov ebx, ecx
    rbx = t128;

    // 0x180d3a6b5: mov r14, qword ptr [rbp - 0x58]
    r14 = v3287;

    // 0x180d3a6b9: mov rdx, r14
    rdx = v6384;

    // 0x180d3a6bc: xor rdx, rax
    rdx = v6382;

    // 0x180d3a6c3: mov rcx, rdx
    rcx = v6395;

    // 0x180d3a6ca: mov rdi, rdx
    rdi = v6395;

    // 0x180d3a6e6: add r9, rdi
    r9 = v6435;

    // 0x180d3a6e9: sub r9, r13
    r9 = v6453;

    // 0x180d3a6ec: sub r9, r11
    r9 = v6461;

    // 0x180d3a6ef: sub r9, rsi
    r9 = v6469;

    // 0x180d3a6ff: add r15, qword ptr [rbp - 0xc8]
    r15 = v3048;

    // 0x180d3a706: add r15, r12
    r15 = v6495;

    // 0x180d3a709: add r15, qword ptr [rbp - 0x48]
    r15 = v6503;

    // 0x180d3a70d: add r15, rsi
    r15 = v6511;

    // 0x180d3a71d: or r10d, ebx
    r10 = t129;

    // 0x180d3a730: mov rdi, r10
    rdi = v6559;

    // 0x180d3a733: add rcx, rax
    rcx = v6529;

    // 0x180d3a745: mov rax, rdx
    rax = v6591;

    // 0x180d3a748: or rax, rcx
    rax = v6593;

    // 0x180d3a74e: add rax, rdx
    rax = v6604;

    // 0x180d3a757: add rdx, rcx
    rdx = v6593;

    // 0x180d3a77a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3061;

    // 0x180d3a781: sub rax, r10
    rax = t130;

    // 0x180d3a784: add rax, rsi
    rax = v6687;

    // 0x180d3a78e: mov rsi, rdx
    rsi = v6707;

    // 0x180d3a791: or rsi, rcx
    rsi = v6593;

    // 0x180d3a794: add rcx, rdx
    rcx = v6593;

    // 0x180d3a7a4: add rsi, rdx
    rsi = v6726;

    // 0x180d3a7bc: sub rsi, r10
    rsi = t130;

    // 0x180d3a7bf: add rsi, r9
    rsi = v6797;

    // 0x180d3a7c2: lea rdx, [rax + r10]
    rdx = v6685;

    // 0x180d3a7d0: imul r10, r9
    r10 = t131;

    // 0x180d3a7d4: sub rsi, rax
    rsi = v6805;

    // 0x180d3a7d7: sub r10, rax
    r10 = v6817;

    // 0x180d3a7e2: add rdx, rsi
    rdx = v6813;

    // 0x180d3a7e5: sub r10, rsi
    r10 = v6829;

    // 0x180d3a7f0: mov r9, qword ptr [rbp - 0x30]
    r9 = v2792;

    // 0x180d3a7fd: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4956;

    // 0x180d3a804: mov r14, r15
    r14 = v6891;

    // 0x180d3a80b: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4930;

    // 0x180d3a812: or r14, rbx
    r14 = v6902;

    // 0x180d3a815: mov rsi, r14
    rsi = v6904;

    // 0x180d3a81b: add r10, rdx
    r10 = v6841;

    // 0x180d3a81e: mov rax, qword ptr [rbp - 0xa0]
    rax = v3688;

    // 0x180d3a825: sub rax, rsi
    rax = v6928;

    // 0x180d3a828: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5154;

    // 0x180d3a835: or rcx, qword ptr [rbp - 0x98]
    rcx = v6947;

    // 0x180d3a840: add rax, rsi
    rax = v6913;

    // 0x180d3a843: mov r11, rax
    r11 = v6960;

    // 0x180d3a860: mov rax, qword ptr [rbp - 0xa8]
    rax = v2826;

    // 0x180d3a867: sub rax, r11
    rax = v6989;

    // 0x180d3a86a: add rsi, rax
    rsi = t132;

    // 0x180d3a872: mov rax, qword ptr [rbp - 0x138]
    rax = v3087;

    // 0x180d3a879: sub rax, r11
    rax = v7011;

    // 0x180d3a889: sub rdx, r11
    rdx = v7023;

    // 0x180d3a890: sub rax, rsi
    rax = v7013;

    // 0x180d3a893: sub rdx, rsi
    rdx = v7030;

    // 0x180d3a896: mov rsi, rax
    rsi = v7040;

    // 0x180d3a89e: sub rdx, rsi
    rdx = v7048;

    // 0x180d3a8ae: add r9, rsi
    r9 = v7058;

    // 0x180d3a8b1: sub rax, rsi
    rax = v7040;

    // 0x180d3a8b9: add r9, r11
    r9 = v7096;

    // 0x180d3a8bc: sub rax, r11
    rax = v7088;

    // 0x180d3a8c3: add rax, r9
    rax = v7100;

    // 0x180d3a8c6: mov rdi, rax
    rdi = v7120;

    // 0x180d3a8c9: mov rdx, rbx
    rdx = v6902;

    // 0x180d3a8cf: mov rax, r15
    rax = v6891;

    // 0x180d3a8d6: or rax, rdx
    rax = v7132;

    // 0x180d3a8e0: mov rdx, r9
    rdx = v7155;

    // 0x180d3a8f1: mov rbx, rax
    rbx = v7148;

    // 0x180d3a8f4: lea rsi, [r11 + rax]
    rsi = v7176;

    // 0x180d3a8fb: mov r12, rsi
    r12 = v7185;

    // 0x180d3a8fe: sub rsi, rax
    rsi = v7185;

    // 0x180d3a917: mov r15, qword ptr [rbp - 0x118]
    r15 = v2673;

    // 0x180d3a91e: mov r9, qword ptr [rbp - 0x50]
    r9 = v6572;

    // 0x180d3a92d: mov rdi, r15
    rdi = v7251;

    // 0x180d3a94b: or rdx, rsi
    rdx = v7323;

    // 0x180d3a94e: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3100;

    // 0x180d3a955: mov rsi, rbx
    rsi = v7360;

    // 0x180d3a958: sub rsi, rdx
    rsi = t133;

    // 0x180d3a95b: imul rcx, rsi
    rcx = v7364;

    // 0x180d3a95f: add rdx, rcx
    rdx = t134;

    // 0x180d3a970: sub r11, rdx
    r11 = t135;

    // 0x180d3a97d: add r9, r11
    r9 = t136;

    // 0x180d3a985: add rcx, r9
    rcx = v7372;

    // 0x180d3a988: sub rsi, rcx
    rsi = t137;

    // 0x180d3a98b: mov rax, qword ptr [rbp - 0x120]
    rax = v4390;

    // 0x180d3a999: mov r15, qword ptr [rbp - 0x10]
    r15 = v5940;

    // 0x180d3a9a1: lea rcx, [rdx + r9]
    rcx = v7376;

    // 0x180d3a9a5: add rcx, rsi
    rcx = v7454;

    // 0x180d3a9a8: mov r10, qword ptr [rbp - 0x128]
    r10 = v4409;

    // 0x180d3a9b2: mov r12, qword ptr [rbp - 0x110]
    r12 = v4470;

    // 0x180d3a9c4: sub rax, rdx
    rax = t138;

    // 0x180d3a9c7: add rax, r11
    rax = v7493;

    // 0x180d3a9ca: mov r11, r12
    r11 = v7474;

    // 0x180d3a9d1: sub r10, rdx
    r10 = t139;

    // 0x180d3a9d4: add r10, r11
    r10 = v7518;

    // 0x180d3a9e1: imul r11, rbx
    r11 = t140;

    // 0x180d3a9e5: sub r11, rdx
    r11 = t141;

    // 0x180d3a9e8: mov rdx, rax
    rdx = v7501;

    // 0x180d3a9eb: sub rdx, r9
    rdx = v7548;

    // 0x180d3a9ee: mov rax, r10
    rax = v7526;

    // 0x180d3a9f1: sub rax, r9
    rax = v7558;

    // 0x180d3a9f4: sub r11, r9
    r11 = v7540;

    // 0x180d3a9f7: sub rdx, rsi
    rdx = v7550;

    // 0x180d3a9fa: sub rax, rsi
    rax = v7560;

    // 0x180d3a9fd: sub r11, rsi
    r11 = v7568;

    // 0x180d3aa04: add rcx, rdx
    rcx = v7456;

    // 0x180d3aa07: sub rax, rdx
    rax = v7584;

    // 0x180d3aa0a: sub r11, rdx
    r11 = v7592;

    // 0x180d3aa0d: mov r10, qword ptr [rbp - 0x88]
    r10 = v6134;

    // 0x180d3aa18: add rcx, rax
    rcx = v7604;

    // 0x180d3aa1b: sub r11, rax
    r11 = v7620;

    // 0x180d3aa1e: mov r13, qword ptr [rbp - 0x48]
    r13 = v6570;

    // 0x180d3aa26: add r11, rcx
    r11 = v7634;

    // 0x180d3aa30: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5255;

    // 0x180d3aa3e: mov rax, qword ptr [rbp - 0x100]
    rax = v5354;

    // 0x180d3aa48: mov r12, r15
    r12 = v7448;

    // 0x180d3aa4b: or r12, qword ptr [rbp - 0x20]
    r12 = v5625;

    // 0x180d3aa5d: mov r9, qword ptr [rbp - 0x90]
    r9 = v3113;

    // 0x180d3aa64: imul rdx, r9
    rdx = t142;

    // 0x180d3aa68: or rax, r12
    rax = v7686;

    // 0x180d3aa6b: mov rbx, r12
    rbx = v7695;

    // 0x180d3aa72: imul rax, r9
    rax = v7706;

    // 0x180d3aa80: imul rsi, rax
    rsi = t143;

    // 0x180d3aa84: add rsi, rdx
    rsi = t144;

    // 0x180d3aa91: imul rdx, r9
    rdx = t145;

    // 0x180d3aa95: imul rax, rcx
    rax = t146;

    // 0x180d3aa99: add rax, rdx
    rax = t147;

    // 0x180d3aa9c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6147;

    // 0x180d3aaa0: or rcx, r13
    rcx = v7650;

    // 0x180d3aaa7: add rcx, rsi
    rcx = v7742;

    // 0x180d3aaaa: mov r12, rdi
    r12 = v7288;

    // 0x180d3aab4: mov r9, qword ptr [rbp - 0x30]
    r9 = v2792;

    // 0x180d3aac1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4890;

    // 0x180d3aacb: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3126;

    // 0x180d3aad2: sub rsi, rdx
    rsi = t148;

    // 0x180d3aad9: add rsi, rdx
    rsi = v7830;

    // 0x180d3aadc: mov rax, qword ptr [rbp - 0x58]
    rax = v3287;

    // 0x180d3aae0: mov rdx, rax
    rdx = v7852;

    // 0x180d3aae6: sub rdx, rsi
    rdx = t149;

    // 0x180d3aaed: mov rcx, rax
    rcx = v7852;

    // 0x180d3aaf0: sub rcx, rsi
    rcx = t149;

    // 0x180d3aaf3: add rsi, rdx
    rsi = v7844;

    // 0x180d3aaf6: sub rcx, rdx
    rcx = v7877;

    // 0x180d3aafd: add rcx, rsi
    rcx = v7885;

    // 0x180d3ab07: mov rcx, r14
    rcx = v6904;

    // 0x180d3ab0a: mov r11, qword ptr [rbp - 0x98]
    r11 = v5468;

    // 0x180d3ab23: add rdx, r14
    rdx = v6904;

    // 0x180d3ab26: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3152;

    // 0x180d3ab3b: add rax, rsi
    rax = v7948;

    // 0x180d3ab3e: or r8, rbx
    r8 = v7719;

    // 0x180d3ab41: or r8, r13
    r8 = v7650;

    // 0x180d3ab44: or r8, r10
    r8 = v7628;

    // 0x180d3ab4b: add r8, rdx
    r8 = v7938;

    // 0x180d3ab55: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3178;

    // 0x180d3ab6d: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3165;

    // 0x180d3ab93: mov rdx, r9
    rdx = v7802;

    // 0x180d3ab96: mov r14, qword ptr [rbp - 0x38]
    r14 = v2811;

    // 0x180d3ab9d: or rdx, rax
    rdx = v8065;

    // 0x180d3aba0: mov eax, dword ptr [rbp - 0x7c]
    rax = t150;

    // 0x180d3aba3: and al, byte ptr [rbp - 2]
    rax = t151;

    // 0x180d3aba6: and al, byte ptr [rbp - 0x60]
    rax = t152;

    // 0x180d3abac: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5666;

    // 0x180d3abb6: or r8, rdx
    r8 = v8083;

    // 0x180d3abb9: mov edi, dword ptr [rbp - 0x6c]
    rdi = t153;

    // 0x180d3abbc: mov eax, edi
    rax = t153;

    // 0x180d3abbe: mov r15d, dword ptr [rbp - 0x70]
    r15 = t154;

    // 0x180d3abc2: or al, r15b
    rax = t155;

    // 0x180d3abc5: mov r9d, dword ptr [rbp - 0x74]
    r9 = t156;

    // 0x180d3abc9: mov edx, r9d
    rdx = t156;

    // 0x180d3abcc: or dl, al
    rdx = t157;

    // 0x180d3abce: movzx eax, dl
    rax = t158;

    // 0x180d3abd7: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3397;

    // 0x180d3abde: mov ebx, dword ptr [rbp - 0x3c]
    rbx = 0x1;

    // 0x180d3abe5: or rdx, r8
    rdx = v8118;

    // 0x180d3abe8: mov rax, qword ptr [rbp - 0x18]
    rax = v4852;

    // 0x180d3abef: or rax, rdx
    rax = v8188;

    // 0x180d3abf6: mul rcx
    rax = v8038;

    // 0x180d3abf9: add rdx, rsi
    rdx = v8211;

    // 0x180d3ac1a: mov r13, qword ptr [rbp - 0x180]
    r13 = v3074;

    // 0x180d3ac21: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3048;

    // 0x180d3ac48: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5154;

    // 0x180d3ac62: or edi, r9d
    rdi = t159;

    // 0x180d3ac65: or edi, r15d
    rdi = t160;

    // 0x180d3ac92: mov rsi, r10
    rsi = v8302;

    // 0x180d3ad52: add rax, rsi
    rax = v8622;

    // 0x180d3ad59: sub rsi, rax
    rsi = v8618;

    // 0x180d3ad66: add rcx, rsi
    rcx = v8644;

    // 0x180d3ad69: imul rcx, qword ptr [rbp - 0x10]
    rcx = 0x0;

    // 0x180d3ad6e: sub rsi, rcx
    rsi = v8636;

    // 0x180d3ad7b: add rdx, rsi
    rdx = v8666;

    // 0x180d3ad7e: imul rdx, qword ptr [rbp - 0x28]
    rdx = 0x0;

    // 0x180d3ad83: sub rsi, rdx
    rsi = v8658;

    // 0x180d3ad86: mov r9, rsi
    r9 = v8680;

    // 0x180d3ad93: add rsi, r9
    rsi = v8690;

    // 0x180d3ad96: imul rsi, qword ptr [rbp - 0x48]
    rsi = 0x0;

    // 0x180d3ad9b: add rdi, r13
    rdi = v8266;

    // 0x180d3ad9e: add rdi, rax
    rdi = v8704;

    // 0x180d3ada1: add rdi, rcx
    rdi = v8712;

    // 0x180d3ada4: add rdi, rdx
    rdi = v8720;

    // 0x180d3ada7: add rdi, rsi
    rdi = v8728;

    // 0x180d3adc2: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803df9fd: mov rbp, qword ptr [r12 + 0x198]
    rbp = 0x1803dd8d6;

    // 0x1803dfa05: mov rax, qword ptr [r12 + 0x170]
    rax = v7995;

    // 0x1803af8cc: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x1803af8d1;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t161;
    *(uint8_t*)0x7fff001fee4e = t162;
    *(uint8_t*)0x7fff001fee4d = t163;
    *(uint8_t*)0x7fff001fee4c = t164;
    *(uint8_t*)0x7fff001fee4b = t165;
    *(uint8_t*)0x7fff001fee4a = t166;
    *(uint8_t*)0x7fff001fee49 = t167;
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
    *(uint8_t*)0x7fff001fee7f = t168;
    *(uint8_t*)0x7fff001fee7e = t169;
    *(uint8_t*)0x7fff001fee7d = t170;
    *(uint8_t*)0x7fff001fee7c = t171;
    *(uint8_t*)0x7fff001fee7b = t172;
    *(uint8_t*)0x7fff001fee7a = t173;
    *(uint8_t*)0x7fff001fee79 = t174;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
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
    *(uint8_t*)0x7fff001feebf = t182;
    *(uint8_t*)0x7fff001feebe = t183;
    *(uint8_t*)0x7fff001feebd = t184;
    *(uint8_t*)0x7fff001feebc = t185;
    *(uint8_t*)0x7fff001feebb = t186;
    *(uint8_t*)0x7fff001feeba = t187;
    *(uint8_t*)0x7fff001feeb9 = t188;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t189;
    *(uint8_t*)0x7fff001feec6 = t190;
    *(uint8_t*)0x7fff001feec5 = t191;
    *(uint8_t*)0x7fff001feec4 = t192;
    *(uint8_t*)0x7fff001feec3 = t193;
    *(uint8_t*)0x7fff001feec2 = t194;
    *(uint8_t*)0x7fff001feec1 = t195;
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
    *(uint8_t*)0x7fff001feee7 = t196;
    *(uint8_t*)0x7fff001feee6 = t197;
    *(uint8_t*)0x7fff001feee5 = t198;
    *(uint8_t*)0x7fff001feee4 = t199;
    *(uint8_t*)0x7fff001feee3 = t200;
    *(uint8_t*)0x7fff001feee2 = t201;
    *(uint8_t*)0x7fff001feee1 = t202;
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
    *(uint8_t*)0x7fff001feeff = t203;
    *(uint8_t*)0x7fff001feefe = t204;
    *(uint8_t*)0x7fff001feefd = t205;
    *(uint8_t*)0x7fff001feefc = t206;
    *(uint8_t*)0x7fff001feefb = t207;
    *(uint8_t*)0x7fff001feefa = t208;
    *(uint8_t*)0x7fff001feef9 = t209;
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
    *(uint8_t*)0x7fff001fef0f = t210;
    *(uint8_t*)0x7fff001fef0e = t211;
    *(uint8_t*)0x7fff001fef0d = t212;
    *(uint8_t*)0x7fff001fef0c = t213;
    *(uint8_t*)0x7fff001fef0b = t214;
    *(uint8_t*)0x7fff001fef0a = t215;
    *(uint8_t*)0x7fff001fef09 = t216;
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
    *(uint8_t*)0x7fff001fef37 = t217;
    *(uint8_t*)0x7fff001fef36 = t218;
    *(uint8_t*)0x7fff001fef35 = t219;
    *(uint8_t*)0x7fff001fef34 = t220;
    *(uint8_t*)0x7fff001fef33 = t221;
    *(uint8_t*)0x7fff001fef32 = t222;
    *(uint8_t*)0x7fff001fef31 = t223;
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
    *(uint8_t*)0x7fff001fef67 = t224;
    *(uint8_t*)0x7fff001fef66 = t225;
    *(uint8_t*)0x7fff001fef65 = t226;
    *(uint8_t*)0x7fff001fef64 = t227;
    *(uint8_t*)0x7fff001fef63 = t228;
    *(uint8_t*)0x7fff001fef62 = t229;
    *(uint8_t*)0x7fff001fef61 = t230;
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
    *(uint8_t*)0x7fff001fef7f = t231;
    *(uint8_t*)0x7fff001fef7e = t232;
    *(uint8_t*)0x7fff001fef7d = t233;
    *(uint8_t*)0x7fff001fef7c = t234;
    *(uint8_t*)0x7fff001fef7b = t235;
    *(uint8_t*)0x7fff001fef7a = t236;
    *(uint8_t*)0x7fff001fef79 = t237;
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
    *(uint8_t*)0x7fff001fefbf = t238;
    *(uint8_t*)0x7fff001fefbe = t239;
    *(uint8_t*)0x7fff001fefbd = t240;
    *(uint8_t*)0x7fff001fefbc = t241;
    *(uint8_t*)0x7fff001fefbb = t242;
    *(uint8_t*)0x7fff001fefba = t243;
    *(uint8_t*)0x7fff001fefb9 = t244;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803af8db: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816e158c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816e159d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d39b78: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d39b97: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa2f1386062567f38;

    // 0x180d39ba0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2811;

    // 0x180d39bca: cmp rcx, 0x60
    *(bytes<0>*)<sym> = t245;

    // 0x180d39bce: mov edi, edx
    *(bytes<0>*)<sym> = t246;

    // 0x180d39bd0: adc edi, 0
    *(bytes<0>*)<sym> = t247;

    // 0x180d39bf1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t248;
    *(uint8_t*)0x7fff001fed8e = t249;
    *(uint8_t*)0x7fff001fed8d = t250;
    *(uint8_t*)0x7fff001fed8c = t251;
    *(uint8_t*)0x7fff001fed8b = t252;
    *(uint8_t*)0x7fff001fed8a = t253;
    *(uint8_t*)0x7fff001fed89 = t254;
    *(uint64_t*)0x7fff001fed88 = v2826;

    // 0x180d39bfb: cmp r8, rdi
    *(bytes<0>*)<sym> = t255;

    // 0x180d39bfe: mov edi, edx
    *(bytes<0>*)<sym> = t246;

    // 0x180d39c00: adc edi, 0
    *(bytes<0>*)<sym> = t256;

    // 0x180d39c14: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x84;
    *(uint8_t*)0x7fff001fee06 = 0x5;
    *(uint8_t*)0x7fff001fee05 = 0x66;
    *(uint8_t*)0x7fff001fee04 = 0x88;
    *(uint8_t*)0x7fff001fee03 = 0x6c;
    *(uint8_t*)0x7fff001fee02 = 0xb8;
    *(uint8_t*)0x7fff001fee01 = 0xdd;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x180d39c18: cmp r9, r8
    *(bytes<0>*)<sym> = 0xfdf8941a4e919479;

    // 0x180d39c1b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180d39c2c: cmp r9, r8
    *(bytes<0>*)<sym> = 0xfdf8941a4e91947a;

    // 0x180d39c33: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3004;

    // 0x180d39c48: cmp r10, rsi
    *(bytes<0>*)<sym> = t257;

    // 0x180d39c4f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x58;
    *(uint8_t*)0x7fff001fed6e = 0x52;
    *(uint8_t*)0x7fff001fed6d = 0x21;
    *(uint8_t*)0x7fff001fed6c = 0xc4;
    *(uint8_t*)0x7fff001fed6b = 0x24;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0x4b;
    *(uint64_t*)0x7fff001fed68 = v3048;

    // 0x180d39c5b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t258;
    *(uint8_t*)0x7fff001fed76 = t259;
    *(uint8_t*)0x7fff001fed75 = t260;
    *(uint8_t*)0x7fff001fed74 = t261;
    *(uint8_t*)0x7fff001fed73 = t262;
    *(uint8_t*)0x7fff001fed72 = t263;
    *(uint8_t*)0x7fff001fed71 = t264;
    *(uint64_t*)0x7fff001fed70 = v3061;

    // 0x180d39c67: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v3074;

    // 0x180d39c73: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t265;
    *(uint8_t*)0x7fff001fecfe = t266;
    *(uint8_t*)0x7fff001fecfd = t267;
    *(uint8_t*)0x7fff001fecfc = t268;
    *(uint8_t*)0x7fff001fecfb = t269;
    *(uint8_t*)0x7fff001fecfa = t270;
    *(uint8_t*)0x7fff001fecf9 = t271;
    *(uint64_t*)0x7fff001fecf8 = v3087;

    // 0x180d39c82: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t272;
    *(uint8_t*)0x7fff001fecf6 = t273;
    *(uint8_t*)0x7fff001fecf5 = t274;
    *(uint8_t*)0x7fff001fecf4 = t275;
    *(uint8_t*)0x7fff001fecf3 = t276;
    *(uint8_t*)0x7fff001fecf2 = t277;
    *(uint8_t*)0x7fff001fecf1 = t278;
    *(uint64_t*)0x7fff001fecf0 = v3100;

    // 0x180d39c91: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t279;
    *(uint8_t*)0x7fff001feda6 = t280;
    *(uint8_t*)0x7fff001feda5 = t281;
    *(uint8_t*)0x7fff001feda4 = t282;
    *(uint8_t*)0x7fff001feda3 = t283;
    *(uint8_t*)0x7fff001feda2 = t284;
    *(uint8_t*)0x7fff001feda1 = t285;
    *(uint64_t*)0x7fff001feda0 = v3113;

    // 0x180d39ca0: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t286;
    *(uint8_t*)0x7fff001fecce = t287;
    *(uint8_t*)0x7fff001feccd = t288;
    *(uint8_t*)0x7fff001feccc = t289;
    *(uint8_t*)0x7fff001feccb = t290;
    *(uint8_t*)0x7fff001fecca = t291;
    *(uint8_t*)0x7fff001fecc9 = t292;
    *(uint64_t*)0x7fff001fecc8 = v3126;

    // 0x180d39caf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t293;
    *(uint8_t*)0x7fff001fee1e = t294;
    *(uint8_t*)0x7fff001fee1d = t295;
    *(uint8_t*)0x7fff001fee1c = t296;
    *(uint8_t*)0x7fff001fee1b = t297;
    *(uint8_t*)0x7fff001fee1a = t298;
    *(uint8_t*)0x7fff001fee19 = t299;
    *(uint64_t*)0x7fff001fee18 = v3139;

    // 0x180d39cbb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3152;

    // 0x180d39cc7: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3165;

    // 0x180d39cd6: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3178;

    // 0x180d39ce1: mov r11d, edx
    *(bytes<0>*)<sym> = t246;

    // 0x180d39ce7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
    *(uint64_t*)0x7fff001fee20 = v2843;

    // 0x180d39ceb: adc r11d, 0
    *(bytes<0>*)<sym> = t307;

    // 0x180d39d58: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3336;

    // 0x180d39d74: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d39d7a: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3397;

    // 0x180d39d91: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3287;

    // 0x180d39dba: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3332;

    // 0x180d39dca: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d39dd0: mov dword ptr [rbp - 0x80], ebx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x1;
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x180d39e01: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x1;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x180d39e11: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d39e20: mov dword ptr [rbp - 0x3c], edx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x180d39e27: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3617;

    // 0x180d39e58: cmp r11, r9
    *(bytes<0>*)<sym> = t308;

    // 0x180d39e5b: mov r9d, r8d
    *(bytes<0>*)<sym> = t309;

    // 0x180d39e5e: adc r9d, 0
    *(bytes<0>*)<sym> = t310;

    // 0x180d39e66: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3688;

    // 0x180d39e8d: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x13f = 0x0;
    *(uint8_t*)0x13e = 0x0;
    *(uint8_t*)0x13d = 0x0;
    *(uint8_t*)0x13c = 0x0;
    *(uint8_t*)0x13b = 0x0;
    *(uint8_t*)0x13a = 0x0;
    *(uint8_t*)0x139 = 0x0;
    *(uint64_t*)0x138 = v3733;

    // 0x180d39eba: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x44;
    *(uint8_t*)0x7fff001fecee = 0xce;
    *(uint8_t*)0x7fff001feced = 0xf0;
    *(uint8_t*)0x7fff001fecec = 0xd2;
    *(uint8_t*)0x7fff001feceb = 0xd6;
    *(uint8_t*)0x7fff001fecea = 0x66;
    *(uint8_t*)0x7fff001fece9 = 0xaa;
    *(uint64_t*)0x7fff001fece8 = v3777;

    // 0x180d39ed3: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xfb;
    *(uint8_t*)0x7fff001fece6 = 0xad;
    *(uint8_t*)0x7fff001fece5 = 0x15;
    *(uint8_t*)0x7fff001fece4 = 0xca;
    *(uint8_t*)0x7fff001fece3 = 0x1;
    *(uint8_t*)0x7fff001fece2 = 0x72;
    *(uint8_t*)0x7fff001fece1 = 0x74;
    *(uint64_t*)0x7fff001fece0 = v3804;

    // 0x180d39ede: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v3825;

    // 0x180d39f00: cmp r11, r10
    *(bytes<0>*)<sym> = v3857;

    // 0x180d39f14: movdqu xmmword ptr [r9 + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint8_t*)0x7fff001feca8 = 0xff;
    *(uint8_t*)0x7fff001feca7 = 0xfb;
    *(uint8_t*)0x7fff001feca6 = 0xad;
    *(uint8_t*)0x7fff001feca5 = 0x15;
    *(uint8_t*)0x7fff001feca4 = 0xca;
    *(uint8_t*)0x7fff001feca3 = 0x1;
    *(uint8_t*)0x7fff001feca2 = 0x72;
    *(uint8_t*)0x7fff001feca1 = 0x74;
    *(uint128_t*)0x7fff001feca0 = 0xfffffffffffffffffbad15ca01727456;

    // 0x180d39f97: cmp r9, r8
    *(bytes<0>*)<sym> = t311;

    // 0x180d39f9e: adc eax, 0
    *(bytes<0>*)<sym> = t312;

    // 0x180d39fae: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
    *(uint64_t*)0x7fff001fee20 = v4071;

    // 0x180d39fb6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4099;

    // 0x180d39fde: cmp r9, r8
    *(bytes<0>*)<sym> = v4135;

    // 0x180d3a012: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x180d3a022: cmp r12, r15
    *(bytes<0>*)<sym> = v4269;

    // 0x180d3a02b: cmp r15, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d3a041: cmp r13, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3a06d: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4390;

    // 0x180d3a077: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4409;

    // 0x180d3a07e: cmp rdx, r13
    *(bytes<0>*)<sym> = v4409;

    // 0x180d3a085: mov qword ptr [rbx + rdi], r10
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v4024;

    // 0x180d3a089: cmp r13, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d3a094: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4470;

    // 0x180d3a1b6: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0xe0;

    // 0x180d3a1c2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4852;

    // 0x180d3a1de: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4890;

    // 0x180d3a1ef: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4912;

    // 0x180d3a1f9: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4930;

    // 0x180d3a200: cmp rax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3a20a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4956;

    // 0x180d3a2a7: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180d3a2b1: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5154;

    // 0x180d3a2d2: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xfd;
    *(uint8_t*)0x7fff001fed06 = 0x61;
    *(uint8_t*)0x7fff001fed05 = 0x6b;
    *(uint8_t*)0x7fff001fed04 = 0xf;
    *(uint8_t*)0x7fff001fed03 = 0xa6;
    *(uint8_t*)0x7fff001fed02 = 0xaf;
    *(uint8_t*)0x7fff001fed01 = 0xc9;
    *(uint64_t*)0x7fff001fed00 = v5182;

    // 0x180d3a308: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb54890cae9542add;

    // 0x180d3a30e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5255;

    // 0x180d3a35a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x20b041ab366fd94;

    // 0x180d3a361: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5354;

    // 0x180d3a3a9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4f95f61abed0417;

    // 0x180d3a3af: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5451;

    // 0x180d3a3c0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5468;

    // 0x180d3a449: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5625;

    // 0x180d3a460: cmp r10, rcx
    *(bytes<0>*)<sym> = t320;

    // 0x180d3a46a: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5666;

    // 0x180d3a4aa: cmp r8, rcx
    *(bytes<0>*)<sym> = t321;

    // 0x180d3a4b1: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t322;
    *(uint8_t*)0x7fff001fee2e = t322;

    // 0x180d3a4e1: mov edi, r10d
    *(bytes<0>*)<sym> = t323;

    // 0x180d3a4f9: cmp r8, rcx
    *(bytes<0>*)<sym> = t324;

    // 0x180d3a500: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t325;
    *(uint32_t*)0x7fff001fedb4 = t326;

    // 0x180d3a548: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5940;

    // 0x180d3a554: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5962;

    // 0x180d3a5f3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6134;

    // 0x180d3a5fd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6147;

    // 0x180d3a614: cmp r14, rcx
    *(bytes<0>*)<sym> = t327;

    // 0x180d3a61a: mov dword ptr [rbp - 0x74], ebx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t328;
    *(uint32_t*)0x7fff001fedbc = t329;

    // 0x180d3a658: cmp r14, rcx
    *(bytes<0>*)<sym> = t330;

    // 0x180d3a65f: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = t331;
    *(uint32_t*)0x7fff001fedc0 = t332;

    // 0x180d3a68e: mov r10d, edi
    *(bytes<0>*)<sym> = t332;

    // 0x180d3a691: or r10d, ebx
    *(bytes<0>*)<sym> = t333;

    // 0x180d3a6a0: cmp r14, rax
    *(bytes<0>*)<sym> = t334;

    // 0x180d3a6a6: mov ebx, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x180d3a6a8: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t336;
    *(uint32_t*)0x7fff001fedc4 = t335;

    // 0x180d3a6df: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x48;
    *(uint8_t*)0x7fff001fed56 = 0x3a;
    *(uint8_t*)0x7fff001fed55 = 0xa6;
    *(uint8_t*)0x7fff001fed54 = 0x3f;
    *(uint8_t*)0x7fff001fed53 = 0x97;
    *(uint8_t*)0x7fff001fed52 = 0x8e;
    *(uint8_t*)0x7fff001fed51 = 0xf9;
    *(uint64_t*)0x7fff001fed50 = v6435;

    // 0x180d3a71d: or r10d, ebx
    *(bytes<0>*)<sym> = t337;

    // 0x180d3a736: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xe;
    *(uint8_t*)0x7fff001fede6 = 0x9e;
    *(uint8_t*)0x7fff001fede5 = 0x54;
    *(uint8_t*)0x7fff001fede4 = 0xb4;
    *(uint8_t*)0x7fff001fede3 = 0x4a;
    *(uint8_t*)0x7fff001fede2 = 0x41;
    *(uint8_t*)0x7fff001fede1 = 0xe1;
    *(uint64_t*)0x7fff001fede0 = v6572;

    // 0x180d3a75c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3a763: cmp rdx, rax
    *(bytes<0>*)<sym> = v6628;

    // 0x180d3a79d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180d3a7ae: cmp rcx, rsi
    *(bytes<0>*)<sym> = v6718;

    // 0x180d3a7e8: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6570;

    // 0x180d3a914: cmp r9, r11
    *(bytes<0>*)<sym> = 0x1;

    // 0x180d3a922: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = 0xe;
    *(uint8_t*)0x7fff001fee46 = 0x9e;
    *(uint8_t*)0x7fff001fee45 = 0x54;
    *(uint8_t*)0x7fff001fee44 = 0xb4;
    *(uint8_t*)0x7fff001fee43 = 0x4a;
    *(uint8_t*)0x7fff001fee42 = 0x41;
    *(uint8_t*)0x7fff001fee41 = 0xe1;
    *(uint64_t*)0x7fff001fee40 = v7253;

    // 0x180d3a925: mov qword ptr [r15 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t338;
    *(uint8_t*)0x7fff001fee7e = t339;
    *(uint8_t*)0x7fff001fee7d = t340;
    *(uint8_t*)0x7fff001fee7c = t341;
    *(uint8_t*)0x7fff001fee7b = t342;
    *(uint8_t*)0x7fff001fee7a = t343;
    *(uint8_t*)0x7fff001fee79 = t344;
    *(uint64_t*)0x7fff001fee78 = v6920;

    // 0x180d3a929: mov qword ptr [r15 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7128;

    // 0x180d3a939: cmp r12, rbx
    *(bytes<0>*)<sym> = v7211;

    // 0x180d3a941: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3a9af: cmp rax, r10
    *(bytes<0>*)<sym> = v7441;

    // 0x180d3aa29: mov qword ptr [rdi + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t345;
    *(uint8_t*)0x7fff001feec6 = t346;
    *(uint8_t*)0x7fff001feec5 = t347;
    *(uint8_t*)0x7fff001feec4 = t348;
    *(uint8_t*)0x7fff001feec3 = t349;
    *(uint8_t*)0x7fff001feec2 = t350;
    *(uint8_t*)0x7fff001feec1 = t351;
    *(uint64_t*)0x7fff001feec0 = v7656;

    // 0x180d3aa6e: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7695;

    // 0x180d3aaad: mov qword ptr [rdi + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t352;
    *(uint8_t*)0x7fff001feefe = t353;
    *(uint8_t*)0x7fff001feefd = t354;
    *(uint8_t*)0x7fff001feefc = t355;
    *(uint8_t*)0x7fff001feefb = t356;
    *(uint8_t*)0x7fff001feefa = t357;
    *(uint8_t*)0x7fff001feef9 = t358;
    *(uint64_t*)0x7fff001feef8 = v7781;

    // 0x180d3ab00: mov qword ptr [rdi + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t359;
    *(uint8_t*)0x7fff001fef0e = t360;
    *(uint8_t*)0x7fff001fef0d = t361;
    *(uint8_t*)0x7fff001fef0c = t362;
    *(uint8_t*)0x7fff001fef0b = t363;
    *(uint8_t*)0x7fff001fef0a = t364;
    *(uint8_t*)0x7fff001fef09 = t365;
    *(uint64_t*)0x7fff001fef08 = v7905;

    // 0x180d3ab4e: mov qword ptr [rdi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7995;

    // 0x180d3aba0: mov eax, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t326;

    // 0x180d3abb9: mov edi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t335;

    // 0x180d3abbe: mov r15d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t332;

    // 0x180d3abc5: mov r9d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t329;

    // 0x180d3abce: movzx eax, dl
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x180d3ac0a: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8236;

    // 0x180d3ac12: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8228;

    // 0x180d3ac62: or edi, r9d
    *(bytes<0>*)<sym> = t368;

    // 0x180d3ac65: or edi, r15d
    *(bytes<0>*)<sym> = t369;

    // 0x180d3ac7c: mov dword ptr [r12 + 0x198], edx
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x3d;
    *(uint8_t*)0x7fff001fefd9 = 0xd8;
    *(uint32_t*)0x7fff001fefd8 = 0x803dd8d6;

    // 0x180d3acb0: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint32_t*)0x7fff001fefdc = 0x1;

    // 0x180d3acdb: mov dword ptr [r12 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = 0x7a;
    *(uint8_t*)0x7fff001fefe2 = 0xb4;
    *(uint8_t*)0x7fff001fefe1 = 0xb6;
    *(uint8_t*)0x7fff001fefe0 = 0x93;
    *(uint32_t*)0x7fff001fefe0 = 0x7ab4b693;

    // 0x180d3acf4: mov dword ptr [r12 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0x88;
    *(uint8_t*)0x7fff001fefe6 = 0x30;
    *(uint8_t*)0x7fff001fefe5 = 0x76;
    *(uint8_t*)0x7fff001fefe4 = 0x28;
    *(uint32_t*)0x7fff001fefe4 = 0x88307628;

    // 0x180d3ad10: mov dword ptr [r12 + 0x1a8], 0x357d291f
    *(uint8_t*)0x7fff001fefeb = 0x35;
    *(uint8_t*)0x7fff001fefea = 0x7d;
    *(uint8_t*)0x7fff001fefe9 = 0x29;
    *(uint8_t*)0x7fff001fefe8 = 0x1f;
    *(uint32_t*)0x7fff001fefe8 = 0x357d291f;

    // 0x180d3ad1c: mov qword ptr [r12 + 0x1ac], rax
    *(uint8_t*)0x7fff001feff3 = 0x91;
    *(uint8_t*)0x7fff001feff2 = 0x77;
    *(uint8_t*)0x7fff001feff1 = 0x2b;
    *(uint8_t*)0x7fff001feff0 = 0x7f;
    *(uint8_t*)0x7fff001fefef = 0x2d;
    *(uint8_t*)0x7fff001fefee = 0x2b;
    *(uint8_t*)0x7fff001fefed = 0x9a;
    *(uint64_t*)0x7fff001fefec = v8574;
```
