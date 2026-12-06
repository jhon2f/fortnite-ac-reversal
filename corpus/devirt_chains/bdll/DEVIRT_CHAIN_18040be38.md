# Devirtualized pseudocode — chain bdll_18040be38

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040be38` |
| seed | `0xbbcab37a2d950b70` |
| insns_emulated | `917` |
| expected_insns | `825` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 819 |
| raw mem_writes | 1061 |
| stmts after lifting | 1880 |
| constant-only writes before fold | 1098 |
| constant-only writes after fold  | 1098 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 511 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2831)
    t2 = (v3217 - v3003)
    t3 = (v2837 - v3725)
    t4 = (v3727 - v3743)
    t5 = (v3760 + v3752)
    t6 = (v3743 + v3725)
    t7 = (v3774 + v3770)
    t8 = (v3792 ^ v3790)
    t9 = (v3794 * v3790)
   t10 = (v3805 >> 0x3c)
   t11 = (v3814 >> 0x20)
   t12 = (v3816 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
   t13 = (v3832 ^ v3830)
   t14 = (v3834 * v3830)
   t15 = (v3845 >> 0x3c)
   t16 = (v3854 >> 0x20)
   t17 = (v3856 >> (zext<64>(extract<7:0>(v3847)) & 0x3f))
   t18 = (v3823 ^ v3801)
   t19 = (v3870 * v3790)
   t20 = (v3863 ^ v3841)
   t21 = (v3881 * v3830)
   t22 = (v3888 ^ v3877)
   t23 = (v3899 + v3892)
   t24 = (v3911 ^ v3909)
   t25 = (v3913 * v3909)
   t26 = (v3924 >> 0x3c)
   t27 = (v3933 >> 0x20)
   t28 = (v3935 >> (zext<64>(extract<7:0>(v3926)) & 0x3f))
   t29 = (v3942 ^ v3920)
   t30 = (v3949 * v3909)
   t31 = (v3956 ^ v3877)
   t32 = (v3967 ^ v3960)
   t33 = (v3978 ^ v3976)
   t34 = (v3991 * v3976)
   t35 = (v4002 >> 0x3c)
   t36 = (v4011 >> 0x20)
   t37 = (v4013 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t38 = (v4020 ^ v3998)
   t39 = (v4027 * v3976)
   t40 = (v4034 ^ v3877)
   t41 = (v4045 ^ v4038)
   t42 = (v4047 | v3969)
   t43 = concat(0x0, ((v4066 == 1) ? 0x1 : 0x0))
   t44 = (v4072 ^ v4070)
   t45 = (v4074 * v4070)
   t46 = (v4085 >> 0x3c)
   t47 = (v4094 >> 0x20)
   t48 = (v4096 >> (zext<64>(extract<7:0>(v4087)) & 0x3f))
   t49 = (v4103 ^ v4081)
   t50 = (v4110 * v4070)
   t51 = (v4117 ^ v3877)
   t52 = concat(0x0, ((v4143 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4221)
   t54 = (v3901 * v4229)
   t55 = (v4402 - v4387)
   t56 = (v4590 - v4597)
   t57 = (v4613 + v4605)
   t58 = (v4859 - v4669)
   t59 = (v5059 - v4669)
   t60 = (v5084 * v3003)
   t61 = (v5092 ^ v5090)
   t62 = (v5094 * v5090)
   t63 = (v5105 >> 0x3c)
   t64 = (v5114 >> 0x20)
   t65 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
   t66 = (v5130 + v5074)
   t67 = (v5123 ^ v5101)
   t68 = (v5140 * v5090)
   t69 = (v5153 ^ v5151)
   t70 = (v5155 * v5151)
   t71 = (v5166 >> 0x3c)
   t72 = (v5175 >> 0x20)
   t73 = (v5177 >> (zext<64>(extract<7:0>(v5168)) & 0x3f))
   t74 = (v5184 ^ v5162)
   t75 = (v5191 * v5151)
   t76 = (v5198 ^ v5147)
   t77 = (v5211 ^ v5209)
   t78 = (v5213 * v5209)
   t79 = (v5224 >> 0x3c)
   t80 = (v5233 >> 0x20)
   t81 = (v5235 >> (zext<64>(extract<7:0>(v5226)) & 0x3f))
   t82 = (v5249 ^ v5202)
   t83 = (v5242 ^ v5220)
   t84 = (v5258 * v5209)
   t85 = (v5265 ^ v5147)
   t86 = (v5276 ^ v5269)
   t87 = (v5278 | v5251)
   t88 = (v5294 ^ v5292)
   t89 = (v5296 * v5292)
   t90 = (v5307 >> 0x3c)
   t91 = (v5316 >> 0x20)
   t92 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
   t93 = (v5325 ^ v5303)
   t94 = (v5332 * v5292)
   t95 = (v5339 ^ v5147)
   t96 = (v5350 ^ v5343)
   t97 = (v5410 - v5402)
   t98 = (v5352 | v5285)
   t99 = concat(0x0, ((v5444 == 1) ? 0x1 : 0x0))
  t100 = (v5461 ^ v5459)
  t101 = (v5463 * v5459)
  t102 = (v5474 >> 0x3c)
  t103 = (v5483 >> 0x20)
  t104 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
  t105 = (v5492 ^ v5470)
  t106 = (v5499 * v5459)
  t107 = (v5506 ^ v5147)
  t108 = (v5528 - v4669)
  t109 = (v5562 + v5554)
  t110 = (v5402 + v2792)
  t111 = (v5588 + v5580)
  t112 = (v4175 - v5634)
  t113 = (v5658 - v5650)
  t114 = (v5676 - v5650)
  t115 = (v5690 - v5650)
  t116 = (v5752 + v5744)
  t117 = (v5781 - v5783)
  t118 = (v5822 - v5783)
  t119 = (v5874 - v5849)
  t120 = (v5876 + v5867)
  t121 = (v5912 + v5904)
  t122 = (v5985 - v6077)
  t123 = (v6079 + v6035)
  t124 = (v6077 * v6103)
  t125 = (v6195 - v6164)
  t126 = (v6209 - v6164)
  t127 = (v6287 - v5812)
  t128 = (v6297 + v6289)
  t129 = concat(extract<63:8>(v6289), 0x1)
  t130 = (v6440 + v5822)
  t131 = (v6621 + v5510)
  t132 = (v6648 * v6650)
  t133 = (v6656 * v6650)
  t134 = (v6662 + v6658)
  t135 = (v6684 + v6676)
  t136 = (v6706 + v6698)
  t137 = (v6728 + v6720)
  t138 = (v6750 + v6742)
  t139 = (v6772 + v6764)
  t140 = (v6652 + v3155)
  t141 = (v6842 + v6834)
  t142 = (v6844 + v5615)
  t143 = (v7008 * v7006)
  t144 = (v7014 >> 0x20)
  t145 = (v7023 >> 0x3c)
  t146 = (v7016 >> (zext<64>(extract<7:0>(v7025)) & 0x3f))
  t147 = (v7032 ^ v7010)
  t148 = (v7039 * v7006)
  t149 = (v7046 ^ v7004)
  t150 = (v7057 * v7050)
  t151 = (v7063 ^ v7059)
  t152 = (v7050 * v7080)
  t153 = (v7086 ^ v7082)
  t154 = extract<63:0>(bvudiv(0x0, zext<?>(v6894)))
  t155 = extract<63:0>(bvurem(0x0, zext<?>(v6894)))
  t156 = extract<63:56>(v2059)
  t157 = extract<55:48>(v2059)
  t158 = extract<47:40>(v2059)
  t159 = extract<39:32>(v2059)
  t160 = extract<31:24>(v2059)
  t161 = extract<23:16>(v2059)
  t162 = extract<15:8>(v2059)
  t163 = extract<63:56>(v2050)
  t164 = extract<55:48>(v2050)
  t165 = extract<47:40>(v2050)
  t166 = extract<39:32>(v2050)
  t167 = extract<31:24>(v2050)
  t168 = extract<23:16>(v2050)
  t169 = extract<15:8>(v2050)
  t170 = extract<63:56>(v2056)
  t171 = extract<55:48>(v2056)
  t172 = extract<47:40>(v2056)
  t173 = extract<39:32>(v2056)
  t174 = extract<31:24>(v2056)
  t175 = extract<23:16>(v2056)
  t176 = extract<15:8>(v2056)
  t177 = extract<63:56>(v2048)
  t178 = extract<55:48>(v2048)
  t179 = extract<47:40>(v2048)
  t180 = extract<39:32>(v2048)
  t181 = extract<31:24>(v2048)
  t182 = extract<23:16>(v2048)
  t183 = extract<15:8>(v2048)
  t184 = extract<63:56>(v2049)
  t185 = extract<55:48>(v2049)
  t186 = extract<47:40>(v2049)
  t187 = extract<39:32>(v2049)
  t188 = extract<31:24>(v2049)
  t189 = extract<23:16>(v2049)
  t190 = extract<15:8>(v2049)
  t191 = extract<63:56>(v2055)
  t192 = extract<55:48>(v2055)
  t193 = extract<47:40>(v2055)
  t194 = extract<39:32>(v2055)
  t195 = extract<31:24>(v2055)
  t196 = extract<23:16>(v2055)
  t197 = extract<15:8>(v2055)
  t198 = extract<63:56>(v2054)
  t199 = extract<55:48>(v2054)
  t200 = extract<47:40>(v2054)
  t201 = extract<39:32>(v2054)
  t202 = extract<31:24>(v2054)
  t203 = extract<23:16>(v2054)
  t204 = extract<15:8>(v2054)
  t205 = extract<63:56>(v2051)
  t206 = extract<55:48>(v2051)
  t207 = extract<47:40>(v2051)
  t208 = extract<39:32>(v2051)
  t209 = extract<31:24>(v2051)
  t210 = extract<23:16>(v2051)
  t211 = extract<15:8>(v2051)
  t212 = extract<63:56>(v2247)
  t213 = extract<55:48>(v2247)
  t214 = extract<47:40>(v2247)
  t215 = extract<39:32>(v2247)
  t216 = extract<31:24>(v2247)
  t217 = extract<23:16>(v2247)
  t218 = extract<15:8>(v2247)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2053)
  t227 = extract<55:48>(v2053)
  t228 = extract<47:40>(v2053)
  t229 = extract<39:32>(v2053)
  t230 = extract<31:24>(v2053)
  t231 = extract<23:16>(v2053)
  t232 = extract<15:8>(v2053)
  t233 = extract<63:56>(v2057)
  t234 = extract<55:48>(v2057)
  t235 = extract<47:40>(v2057)
  t236 = extract<39:32>(v2057)
  t237 = extract<31:24>(v2057)
  t238 = extract<23:16>(v2057)
  t239 = extract<15:8>(v2057)
  t240 = extract<63:56>(v2805)
  t241 = extract<55:48>(v2805)
  t242 = extract<47:40>(v2805)
  t243 = extract<39:32>(v2805)
  t244 = extract<31:24>(v2805)
  t245 = extract<23:16>(v2805)
  t246 = extract<15:8>(v2805)
  t247 = extract<63:56>(v2818)
  t248 = extract<55:48>(v2818)
  t249 = extract<47:40>(v2818)
  t250 = extract<39:32>(v2818)
  t251 = extract<31:24>(v2818)
  t252 = extract<23:16>(v2818)
  t253 = extract<15:8>(v2818)
  t254 = extract<63:56>(v2831)
  t255 = extract<55:48>(v2831)
  t256 = extract<47:40>(v2831)
  t257 = extract<39:32>(v2831)
  t258 = extract<31:24>(v2831)
  t259 = extract<23:16>(v2831)
  t260 = extract<15:8>(v2831)
  t261 = extract<63:56>(v2977)
  t262 = extract<55:48>(v2977)
  t263 = extract<47:40>(v2977)
  t264 = extract<39:32>(v2977)
  t265 = extract<31:24>(v2977)
  t266 = extract<23:16>(v2977)
  t267 = extract<15:8>(v2977)
  t268 = extract<63:56>(v2990)
  t269 = extract<55:48>(v2990)
  t270 = extract<47:40>(v2990)
  t271 = extract<39:32>(v2990)
  t272 = extract<31:24>(v2990)
  t273 = extract<23:16>(v2990)
  t274 = extract<15:8>(v2990)
  t275 = extract<63:56>(v3020)
  t276 = extract<55:48>(v3020)
  t277 = extract<47:40>(v3020)
  t278 = extract<39:32>(v3020)
  t279 = extract<31:24>(v3020)
  t280 = extract<23:16>(v3020)
  t281 = extract<15:8>(v3020)
  t282 = extract<63:56>(v3046)
  t283 = extract<55:48>(v3046)
  t284 = extract<47:40>(v3046)
  t285 = extract<39:32>(v3046)
  t286 = extract<31:24>(v3046)
  t287 = extract<23:16>(v3046)
  t288 = extract<15:8>(v3046)
  t289 = extract<63:56>(v3072)
  t290 = extract<55:48>(v3072)
  t291 = extract<47:40>(v3072)
  t292 = extract<39:32>(v3072)
  t293 = extract<31:24>(v3072)
  t294 = extract<23:16>(v3072)
  t295 = extract<15:8>(v3072)
  t296 = extract<63:56>(v3003)
  t297 = extract<55:48>(v3003)
  t298 = extract<47:40>(v3003)
  t299 = extract<39:32>(v3003)
  t300 = extract<31:24>(v3003)
  t301 = extract<23:16>(v3003)
  t302 = extract<15:8>(v3003)
  t303 = extract<63:56>(v3005)
  t304 = extract<55:48>(v3005)
  t305 = extract<47:40>(v3005)
  t306 = extract<39:32>(v3005)
  t307 = extract<31:24>(v3005)
  t308 = extract<23:16>(v3005)
  t309 = extract<15:8>(v3005)
  t310 = (v4121 - v4128)
  t311 = (extract<31:0>(v4179) & extract<31:0>(v4068))
  t312 = extract<63:56>(v4222)
  t313 = extract<55:48>(v4222)
  t314 = extract<47:40>(v4222)
  t315 = extract<39:32>(v4222)
  t316 = extract<31:24>(v4221)
  t317 = extract<23:16>(v4221)
  t318 = extract<15:8>(v4221)
  t319 = extract<63:56>(v5510)
  t320 = extract<55:48>(v5510)
  t321 = extract<47:40>(v5510)
  t322 = extract<39:32>(v5510)
  t323 = extract<31:24>(v5510)
  t324 = extract<23:16>(v5510)
  t325 = extract<15:8>(v5510)
  t326 = extract<63:56>(v5615)
  t327 = extract<55:48>(v5615)
  t328 = extract<47:40>(v5615)
  t329 = extract<39:32>(v5615)
  t330 = extract<31:24>(v5615)
  t331 = extract<23:16>(v5615)
  t332 = extract<15:8>(v5615)
  t333 = extract<63:56>(v6121)
  t334 = extract<55:48>(v6121)
  t335 = extract<47:40>(v6121)
  t336 = extract<39:32>(v6121)
  t337 = extract<31:24>(v6121)
  t338 = extract<23:16>(v6121)
  t339 = extract<15:8>(v6121)
  t340 = extract<63:56>(v6345)
  t341 = extract<55:48>(v6345)
  t342 = extract<47:40>(v6345)
  t343 = extract<39:32>(v6345)
  t344 = extract<31:24>(v6345)
  t345 = extract<23:16>(v6345)
  t346 = extract<15:8>(v6345)
  t347 = extract<63:56>(v5773)
  t348 = extract<55:48>(v5773)
  t349 = extract<47:40>(v5773)
  t350 = extract<39:32>(v5773)
  t351 = extract<31:24>(v5773)
  t352 = extract<23:16>(v5773)
  t353 = extract<15:8>(v5773)
  t354 = extract<63:56>(v5926)
  t355 = extract<55:48>(v5926)
  t356 = extract<47:40>(v5926)
  t357 = extract<39:32>(v5926)
  t358 = extract<31:24>(v5926)
  t359 = extract<23:16>(v5926)
  t360 = extract<15:8>(v5926)
  t361 = extract<63:56>(v6391)
  t362 = extract<55:48>(v6391)
  t363 = extract<47:40>(v6391)
  t364 = extract<39:32>(v6391)
  t365 = extract<31:24>(v6391)
  t366 = extract<23:16>(v6391)
  t367 = extract<15:8>(v6391)
  t368 = extract<63:56>(v6444)
  t369 = extract<55:48>(v6444)
  t370 = extract<47:40>(v6444)
  t371 = extract<39:32>(v6444)
  t372 = extract<31:24>(v6444)
  t373 = extract<23:16>(v6444)
  t374 = extract<15:8>(v6444)
  t375 = extract<63:56>(v6629)
  t376 = extract<55:48>(v6629)
  t377 = extract<47:40>(v6629)
  t378 = extract<39:32>(v6629)
  t379 = extract<31:24>(v6629)
  t380 = extract<23:16>(v6629)
  t381 = extract<15:8>(v6629)
  t382 = extract<63:56>(v6930)
  t383 = extract<55:48>(v6930)
  t384 = extract<47:40>(v6930)
  t385 = extract<39:32>(v6930)
  t386 = extract<31:24>(v6930)
  t387 = extract<23:16>(v6930)
  t388 = extract<15:8>(v6930)
  t389 = extract<63:56>(v6888)
  t390 = extract<55:48>(v6888)
  t391 = extract<47:40>(v6888)
  t392 = extract<39:32>(v6888)
  t393 = extract<31:24>(v6888)
  t394 = extract<23:16>(v6888)
  t395 = extract<15:8>(v6888)
  t396 = extract<63:56>(v6922)
  t397 = extract<55:48>(v6922)
  t398 = extract<47:40>(v6922)
  t399 = extract<39:32>(v6922)
  t400 = extract<31:24>(v6922)
  t401 = extract<23:16>(v6922)
  t402 = extract<15:8>(v6922)
  t403 = (v6916 & v7065)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a7bab4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1801bed6f: mov rbp, rsp
    rbp = v2770;

    // 0x1801bed79: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1801bed81: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1801bed8d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1801bed96: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x1801bed9e: mov r9, r12
    r9 = v2673;

    // 0x1801beda1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1801bedb0: mov r8, rcx
    r8 = v2837;

    // 0x1801bedb3: sub r8, r10
    r8 = t1;

    // 0x1801bee10: or rdi, r14
    rdi = v2929;

    // 0x1801bee17: imul r8, rdi
    r8 = v2841;

    // 0x1801bee22: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1801bee27: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1801bee33: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1801bee42: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v2055;

    // 0x1801bee4a: mov r12, qword ptr [r12 + 0xb8]
    r12 = v2054;

    // 0x1801bee52: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v2398;

    // 0x1801bee5d: mov rsi, qword ptr [r9 + 0xc8]
    rsi = v2051;

    // 0x1801bee76: mov rsi, qword ptr [r9 + 0x138]
    rsi = v2053;

    // 0x1801bee84: mov rsi, qword ptr [r9 + 0x170]
    rsi = v2411;

    // 0x1801bee8f: mov rdx, qword ptr [r9 + 0x178]
    rdx = v2057;

    // 0x1801beea8: mov r10, r8
    r10 = v3085;

    // 0x1801beec4: or r8, r11
    r8 = v3100;

    // 0x1801beede: mov rdx, rax
    rdx = v2975;

    // 0x1801beee7: mov r9, rcx
    r9 = v2837;

    // 0x1801beeed: imul r9, rdi
    r9 = v3175;

    // 0x1801bef0f: mov r8, rcx
    r8 = v2837;

    // 0x1801bef16: sub r8, rbx
    r8 = t2;

    // 0x1801bef19: imul r8, rdi
    r8 = v3230;

    // 0x1801bef2e: mov r9, rcx
    r9 = v2837;

    // 0x1801bef34: mov r10, r9
    r10 = v3264;

    // 0x1801bef47: imul r11, rdi
    r11 = v3284;

    // 0x1801befae: add r8, r10
    r8 = v3357;

    // 0x1801beffb: mov r14, qword ptr [rbp - 0x38]
    r14 = v3007;

    // 0x1801befff: mov rbx, r14
    rbx = v3481;

    // 0x1801bf008: sub rbx, r10
    rbx = v3493;

    // 0x1801bf018: add r8, r10
    r8 = v3462;

    // 0x1801bf023: add r8, r11
    r8 = v3519;

    // 0x1801bf043: imul rbx, rdi
    rbx = v3569;

    // 0x1801bf085: add r10, r14
    r10 = v3653;

    // 0x1801bf0ba: add r8, r10
    r8 = v3709;

    // 0x1801bf0bd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3072;

    // 0x1801bf0c1: sub rcx, rsi
    rcx = t3;

    // 0x1801bf0c4: mov r11, rdi
    r11 = v2942;

    // 0x1801bf0c7: imul r11, rcx
    r11 = v3727;

    // 0x1801bf0d8: mov rdx, r13
    rdx = v2835;

    // 0x1801bf0db: sub rcx, rbx
    rcx = t4;

    // 0x1801bf0e8: add r9, rcx
    r9 = t5;

    // 0x1801bf0eb: imul r9, rdi
    r9 = v3762;

    // 0x1801bf0ef: add rbx, rsi
    rbx = t6;

    // 0x1801bf0f2: add rbx, r9
    rbx = t7;

    // 0x1801bf0ff: mov r10, r12
    r10 = v3005;

    // 0x1801bf102: xor r10, r9
    r10 = t8;

    // 0x1801bf105: imul r10, r9
    r10 = t9;

    // 0x1801bf109: mov rcx, r10
    rcx = v3801;

    // 0x1801bf10c: shr rcx, 0x3c
    rcx = t10;

    // 0x1801bf110: mov rdi, r10
    rdi = v3801;

    // 0x1801bf113: shr rdi, 0x20
    rdi = t11;

    // 0x1801bf117: shr rdi, cl
    rdi = t12;

    // 0x1801bf124: mov rax, r12
    rax = v3005;

    // 0x1801bf127: xor rax, r14
    rax = t13;

    // 0x1801bf12a: imul rax, r14
    rax = t14;

    // 0x1801bf12e: mov rcx, rax
    rcx = v3841;

    // 0x1801bf131: shr rcx, 0x3c
    rcx = t15;

    // 0x1801bf135: mov r13, rax
    r13 = v3841;

    // 0x1801bf138: shr r13, 0x20
    r13 = t16;

    // 0x1801bf13c: shr r13, cl
    r13 = t17;

    // 0x1801bf13f: xor rdi, r10
    rdi = t18;

    // 0x1801bf142: imul rdi, r9
    rdi = t19;

    // 0x1801bf146: xor r13, rax
    r13 = t20;

    // 0x1801bf149: imul r13, r14
    r13 = t21;

    // 0x1801bf14d: xor r13, rdi
    r13 = t22;

    // 0x1801bf15a: add r9, r13
    r9 = t23;

    // 0x1801bf167: mov r10, r12
    r10 = v3005;

    // 0x1801bf16a: xor r10, rax
    r10 = t24;

    // 0x1801bf16d: imul r10, rax
    r10 = t25;

    // 0x1801bf171: mov rcx, r10
    rcx = v3920;

    // 0x1801bf174: shr rcx, 0x3c
    rcx = t26;

    // 0x1801bf178: mov r14, r10
    r14 = v3920;

    // 0x1801bf17b: shr r14, 0x20
    r14 = t27;

    // 0x1801bf17f: shr r14, cl
    r14 = t28;

    // 0x1801bf182: xor r14, r10
    r14 = t29;

    // 0x1801bf185: imul r14, rax
    r14 = t30;

    // 0x1801bf189: xor r14, rdi
    r14 = t31;

    // 0x1801bf196: xor rax, r14
    rax = t32;

    // 0x1801bf1a3: mov r14, r12
    r14 = v3005;

    // 0x1801bf1ad: xor r14, r10
    r14 = t33;

    // 0x1801bf1b0: imul r14, r10
    r14 = t34;

    // 0x1801bf1b4: mov rcx, r14
    rcx = v3998;

    // 0x1801bf1b7: shr rcx, 0x3c
    rcx = t35;

    // 0x1801bf1bb: mov r13, r14
    r13 = v3998;

    // 0x1801bf1be: shr r13, 0x20
    r13 = t36;

    // 0x1801bf1c2: shr r13, cl
    r13 = t37;

    // 0x1801bf1c5: xor r13, r14
    r13 = t38;

    // 0x1801bf1c8: imul r13, r10
    r13 = t39;

    // 0x1801bf1cc: xor r13, rdi
    r13 = t40;

    // 0x1801bf1d9: xor rcx, r13
    rcx = t41;

    // 0x1801bf1df: or rcx, rax
    rcx = t42;

    // 0x1801bf1e2: sete r14b
    r14 = t43;

    // 0x1801bf1f0: mov r10, r12
    r10 = v3005;

    // 0x1801bf1f3: xor r10, rax
    r10 = t44;

    // 0x1801bf1f6: imul r10, rax
    r10 = t45;

    // 0x1801bf1fa: mov rcx, r10
    rcx = v4081;

    // 0x1801bf1fd: shr rcx, 0x3c
    rcx = t46;

    // 0x1801bf201: mov r13, r10
    r13 = v4081;

    // 0x1801bf204: shr r13, 0x20
    r13 = t47;

    // 0x1801bf208: shr r13, cl
    r13 = t48;

    // 0x1801bf20b: xor r13, r10
    r13 = t49;

    // 0x1801bf20e: imul r13, rax
    r13 = t50;

    // 0x1801bf212: xor r13, rdi
    r13 = t51;

    // 0x1801bf239: mov rax, qword ptr [r11 + rsi]
    rax = v3323;

    // 0x1801bf24e: mov r12, qword ptr [rax + rbx]
    r12 = v3323;

    // 0x1801bf252: sete cl
    rcx = t52;

    // 0x1801bf255: mov r8, rcx
    r8 = v4177;

    // 0x1801bf262: mov rsi, r12
    rsi = v4175;

    // 0x1801bf26c: mov rcx, rsi
    rcx = v4192;

    // 0x1801bf273: mov rdi, rsi
    rdi = v4192;

    // 0x1801bf27d: and r8d, r14d
    r8 = t53;

    // 0x1801bf280: mov r10, r8
    r10 = v4222;

    // 0x1801bf29b: mov r8, r12
    r8 = v4175;

    // 0x1801bf2a5: mov rcx, r8
    rcx = v4264;

    // 0x1801bf2ac: mov rsi, r8
    rsi = v4264;

    // 0x1801bf2d7: mov rdi, r12
    rdi = v4175;

    // 0x1801bf2e1: mov rcx, rdi
    rcx = v4331;

    // 0x1801bf2e8: mov r11, rdi
    r11 = v4331;

    // 0x1801bf309: imul r9, r10
    r9 = t54;

    // 0x1801bf310: mov r13, rdx
    r13 = v3750;

    // 0x1801bf320: sub rdi, r9
    rdi = t55;

    // 0x1801bf341: mov r8, r12
    r8 = v4175;

    // 0x1801bf34b: mov rcx, r8
    rcx = v4456;

    // 0x1801bf352: mov r11, r8
    r11 = v4456;

    // 0x1801bf380: mov r8, rcx
    r8 = v4519;

    // 0x1801bf391: mov rdx, r12
    rdx = v4175;

    // 0x1801bf39b: mov rcx, rdx
    rcx = v4550;

    // 0x1801bf3a2: mov r11, rdx
    r11 = v4550;

    // 0x1801bf3b6: add rdi, r9
    rdi = v4387;

    // 0x1801bf3b9: sub r11, rdi
    r11 = t56;

    // 0x1801bf3c6: add r10, r11
    r10 = t57;

    // 0x1801bf3d7: mov r15, qword ptr [rbp - 0x48]
    r15 = v3059;

    // 0x1801bf3db: mov rsi, r15
    rsi = v4629;

    // 0x1801bf3de: xor rsi, rdx
    rsi = v4627;

    // 0x1801bf3e5: mov rcx, rsi
    rcx = v4640;

    // 0x1801bf3ec: mov rax, rsi
    rax = v4640;

    // 0x1801bf3f6: add r10, rdi
    r10 = v4597;

    // 0x1801bf40a: mov rsi, r15
    rsi = v4629;

    // 0x1801bf40d: xor rsi, rdx
    rsi = v4688;

    // 0x1801bf414: mov rcx, rsi
    rcx = v4699;

    // 0x1801bf41b: mov rdi, rsi
    rdi = v4699;

    // 0x1801bf43c: mov r9, rcx
    r9 = v4748;

    // 0x1801bf450: mov rdx, r15
    rdx = v4629;

    // 0x1801bf453: mov r8, r15
    r8 = v4629;

    // 0x1801bf456: xor rdx, rax
    rdx = v4768;

    // 0x1801bf45d: mov rcx, rdx
    rcx = v4781;

    // 0x1801bf464: mov rsi, rdx
    rsi = v4781;

    // 0x1801bf48c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2891;

    // 0x1801bf49f: sub r15, r10
    r15 = t58;

    // 0x1801bf4ad: mov rax, r9
    rax = v4755;

    // 0x1801bf4c2: mov rsi, r8
    rsi = v4772;

    // 0x1801bf4c5: xor rsi, rdx
    rsi = v4904;

    // 0x1801bf4cc: mov rcx, rsi
    rcx = v4915;

    // 0x1801bf4d3: mov r9, rsi
    r9 = v4915;

    // 0x1801bf508: mov rsi, rcx
    rsi = v4988;

    // 0x1801bf519: mov rdx, r8
    rdx = v4772;

    // 0x1801bf51c: xor rdx, rax
    rdx = v5008;

    // 0x1801bf523: mov rcx, rdx
    rcx = v5019;

    // 0x1801bf52a: mov rbx, rdx
    rbx = v5019;

    // 0x1801bf53e: sub rbx, r10
    rbx = t59;

    // 0x1801bf541: sub rbx, r15
    rbx = v5066;

    // 0x1801bf552: imul r14, qword ptr [rbp - 0x28]
    r14 = t60;

    // 0x1801bf561: mov rdx, r14
    rdx = v5086;

    // 0x1801bf564: xor rdx, rax
    rdx = t61;

    // 0x1801bf567: imul rdx, rax
    rdx = t62;

    // 0x1801bf56b: mov rcx, rdx
    rcx = v5101;

    // 0x1801bf56e: shr rcx, 0x3c
    rcx = t63;

    // 0x1801bf572: mov r11, rdx
    r11 = v5101;

    // 0x1801bf575: shr r11, 0x20
    r11 = t64;

    // 0x1801bf579: shr r11, cl
    r11 = t65;

    // 0x1801bf586: add r9, rbx
    r9 = t66;

    // 0x1801bf589: xor r11, rdx
    r11 = t67;

    // 0x1801bf58c: imul r11, rax
    r11 = t68;

    // 0x1801bf59a: mov rdi, r14
    rdi = v5086;

    // 0x1801bf59d: xor rdi, rdx
    rdi = t69;

    // 0x1801bf5a0: imul rdi, rdx
    rdi = t70;

    // 0x1801bf5a4: mov rcx, rdi
    rcx = v5162;

    // 0x1801bf5a7: shr rcx, 0x3c
    rcx = t71;

    // 0x1801bf5ab: mov rax, rdi
    rax = v5162;

    // 0x1801bf5ae: shr rax, 0x20
    rax = t72;

    // 0x1801bf5b2: shr rax, cl
    rax = t73;

    // 0x1801bf5b5: xor rax, rdi
    rax = t74;

    // 0x1801bf5b8: imul rax, rdx
    rax = t75;

    // 0x1801bf5bc: xor rax, r11
    rax = t76;

    // 0x1801bf5c9: mov rdi, r14
    rdi = v5086;

    // 0x1801bf5cc: xor rdi, rdx
    rdi = t77;

    // 0x1801bf5cf: imul rdi, rdx
    rdi = t78;

    // 0x1801bf5d3: mov rcx, rdi
    rcx = v5220;

    // 0x1801bf5d6: shr rcx, 0x3c
    rcx = t79;

    // 0x1801bf5da: mov rbx, rdi
    rbx = v5220;

    // 0x1801bf5dd: shr rbx, 0x20
    rbx = t80;

    // 0x1801bf5e1: shr rbx, cl
    rbx = t81;

    // 0x1801bf5ee: xor rcx, rax
    rcx = t82;

    // 0x1801bf5f1: xor rbx, rdi
    rbx = t83;

    // 0x1801bf5f4: imul rbx, rdx
    rbx = t84;

    // 0x1801bf5f8: xor rbx, r11
    rbx = t85;

    // 0x1801bf605: xor rdi, rbx
    rdi = t86;

    // 0x1801bf608: or rdi, rcx
    rdi = t87;

    // 0x1801bf615: mov rdx, r14
    rdx = v5086;

    // 0x1801bf618: xor rdx, rax
    rdx = t88;

    // 0x1801bf61b: imul rdx, rax
    rdx = t89;

    // 0x1801bf61f: mov rcx, rdx
    rcx = v5303;

    // 0x1801bf622: shr rcx, 0x3c
    rcx = t90;

    // 0x1801bf626: mov rbx, rdx
    rbx = v5303;

    // 0x1801bf629: shr rbx, 0x20
    rbx = t91;

    // 0x1801bf62d: shr rbx, cl
    rbx = t92;

    // 0x1801bf630: xor rbx, rdx
    rbx = t93;

    // 0x1801bf633: imul rbx, rax
    rbx = t94;

    // 0x1801bf637: xor rbx, r11
    rbx = t95;

    // 0x1801bf644: xor rcx, rbx
    rcx = t96;

    // 0x1801bf64b: mov rdx, r13
    rdx = v4393;

    // 0x1801bf659: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3451;

    // 0x1801bf665: add rax, r10
    rax = v4669;

    // 0x1801bf672: sub rdx, rax
    rdx = t97;

    // 0x1801bf67c: mov r13, rbx
    r13 = v5420;

    // 0x1801bf683: or rcx, rdi
    rcx = t98;

    // 0x1801bf68b: sete cl
    rcx = t99;

    // 0x1801bf690: mov rsi, rcx
    rsi = v5450;

    // 0x1801bf69d: mov rdi, r14
    rdi = v5086;

    // 0x1801bf6a0: xor rdi, rbx
    rdi = t100;

    // 0x1801bf6a3: imul rdi, rbx
    rdi = t101;

    // 0x1801bf6a7: mov rcx, rdi
    rcx = v5470;

    // 0x1801bf6aa: shr rcx, 0x3c
    rcx = t102;

    // 0x1801bf6ae: mov r8, rdi
    r8 = v5470;

    // 0x1801bf6b1: shr r8, 0x20
    r8 = t103;

    // 0x1801bf6b5: shr r8, cl
    r8 = t104;

    // 0x1801bf6b8: xor r8, rdi
    r8 = t105;

    // 0x1801bf6bb: imul r8, rbx
    r8 = t106;

    // 0x1801bf6bf: xor r8, r11
    r8 = t107;

    // 0x1801bf6c6: mov rcx, r8
    rcx = v5510;

    // 0x1801bf6c9: sub rcx, r10
    rcx = t108;

    // 0x1801bf6cc: sub rcx, r15
    rcx = v5530;

    // 0x1801bf6cf: sub rcx, r9
    rcx = v5538;

    // 0x1801bf6d2: sub rcx, rdx
    rcx = v5546;

    // 0x1801bf6df: add rdi, rcx
    rdi = t109;

    // 0x1801bf6e2: add rax, qword ptr [rbp - 0x60]
    rax = t110;

    // 0x1801bf6e6: add rax, rdx
    rax = v5572;

    // 0x1801bf6f3: add rcx, rax
    rcx = t111;

    // 0x1801bf6fa: mov rbx, rsi
    rbx = v5457;

    // 0x1801bf701: add rcx, rdi
    rcx = v5590;

    // 0x1801bf708: mov rax, qword ptr [rbp - 0xa0]
    rax = v3005;

    // 0x1801bf70f: sub r12, rax
    r12 = t112;

    // 0x1801bf712: mov r15, qword ptr [rbp - 0x10]
    r15 = v4412;

    // 0x1801bf71a: add r12, rax
    r12 = v5634;

    // 0x1801bf71d: mov rax, qword ptr [rbp - 0x30]
    rax = v2818;

    // 0x1801bf721: sub rax, r12
    rax = t113;

    // 0x1801bf724: mov r10, qword ptr [rbp - 0x40]
    r10 = v4519;

    // 0x1801bf72c: mov rsi, rax
    rsi = v5670;

    // 0x1801bf72f: mov rax, qword ptr [rbp - 0x58]
    rax = v3033;

    // 0x1801bf733: sub rax, r12
    rax = t114;

    // 0x1801bf740: mov r9, qword ptr [rbp - 0x68]
    r9 = v4393;

    // 0x1801bf747: sub rcx, r12
    rcx = t115;

    // 0x1801bf74a: lea rdx, [r12 + rsi]
    rdx = v5650;

    // 0x1801bf74e: sub rax, rsi
    rax = v5678;

    // 0x1801bf751: sub rcx, rsi
    rcx = v5697;

    // 0x1801bf754: mov r11, qword ptr [rbp - 0x20]
    r11 = v4988;

    // 0x1801bf758: or r11, qword ptr [rbp - 0x50]
    r11 = v4869;

    // 0x1801bf760: add rdx, rax
    rdx = v5705;

    // 0x1801bf763: sub rcx, rax
    rcx = v5715;

    // 0x1801bf770: add r12, rcx
    r12 = t116;

    // 0x1801bf773: or rbx, r13
    rbx = v5426;

    // 0x1801bf77a: add r12, rdx
    r12 = v5736;

    // 0x1801bf77d: mov rax, qword ptr [rbp - 0xd0]
    rax = v2977;

    // 0x1801bf784: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3046;

    // 0x1801bf78b: sub rax, rdi
    rax = t117;

    // 0x1801bf792: mov r13, r10
    r13 = v5668;

    // 0x1801bf795: mov rdx, rax
    rdx = v5793;

    // 0x1801bf7a5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3007;

    // 0x1801bf7bd: sub rax, rdi
    rax = t118;

    // 0x1801bf7c0: add rdi, rdx
    rdi = v5783;

    // 0x1801bf7c3: sub rax, rdx
    rax = v5841;

    // 0x1801bf7d3: mov r10, rsi
    r10 = v5810;

    // 0x1801bf7d6: sub r10, rdi
    r10 = t119;

    // 0x1801bf7d9: add r10, rdx
    r10 = t120;

    // 0x1801bf7e0: add rdi, rax
    rdi = v5849;

    // 0x1801bf7e3: sub r10, rax
    r10 = v5884;

    // 0x1801bf7f0: add r8, r10
    r8 = t121;

    // 0x1801bf7f7: add r8, rdi
    r8 = v5896;

    // 0x1801bf7fa: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3323;

    // 0x1801bf801: mov rax, qword ptr [rbp - 0xa8]
    rax = v4147;

    // 0x1801bf808: sub rdx, rax
    rdx = v5934;

    // 0x1801bf80f: add rdx, rax
    rdx = v5936;

    // 0x1801bf812: mov rax, qword ptr [rbp - 0xd8]
    rax = v2990;

    // 0x1801bf819: sub rax, rdx
    rax = v5958;

    // 0x1801bf81c: mov rdi, rdx
    rdi = v5950;

    // 0x1801bf823: mov rdx, rax
    rdx = v5970;

    // 0x1801bf836: mov rax, r10
    rax = v5985;

    // 0x1801bf839: sub rax, rdi
    rax = v5993;

    // 0x1801bf83c: sub r14, rdi
    r14 = v5086;

    // 0x1801bf83f: add rdi, rdx
    rdi = v5974;

    // 0x1801bf842: sub rax, rdx
    rax = v5995;

    // 0x1801bf845: sub r14, rdx
    r14 = v6003;

    // 0x1801bf859: add rdi, rax
    rdi = v6045;

    // 0x1801bf85c: sub r14, rax
    r14 = v6027;

    // 0x1801bf863: add r14, rdi
    r14 = v6049;

    // 0x1801bf866: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3003;

    // 0x1801bf86a: sub r10, rdx
    r10 = t122;

    // 0x1801bf86d: add r10, r15
    r10 = t123;

    // 0x1801bf874: mov r15, r11
    r15 = v5725;

    // 0x1801bf877: lea rax, [r10 + rdx]
    rax = v6077;

    // 0x1801bf885: imul rdx, rdi
    rdx = t124;

    // 0x1801bf889: sub rdx, r10
    rdx = v6105;

    // 0x1801bf890: add rdx, rax
    rdx = v6101;

    // 0x1801bf897: mov r11, qword ptr [rbp - 0x58]
    r11 = v3033;

    // 0x1801bf89b: mov rax, qword ptr [rbp - 0xb0]
    rax = v4160;

    // 0x1801bf8aa: add rax, r11
    rax = v6140;

    // 0x1801bf8ad: mov rdi, rax
    rdi = v6156;

    // 0x1801bf8bd: mov rsi, r9
    rsi = v5688;

    // 0x1801bf8c0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3007;

    // 0x1801bf8ca: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3020;

    // 0x1801bf8d1: sub r10, rdi
    r10 = t125;

    // 0x1801bf8d8: mov rax, qword ptr [rbp - 0x108]
    rax = v2805;

    // 0x1801bf8df: sub rax, rdi
    rax = t126;

    // 0x1801bf8e2: add rdi, r10
    rdi = v6164;

    // 0x1801bf8e5: sub rax, r10
    rax = v6211;

    // 0x1801bf8e8: sub rdx, r10
    rdx = v6187;

    // 0x1801bf8ef: mov r9, r15
    r9 = v6099;

    // 0x1801bf8f2: add rdi, rax
    rdi = v6219;

    // 0x1801bf8f5: sub rdx, rax
    rdx = v6235;

    // 0x1801bf909: add rax, rdi
    rax = v6249;

    // 0x1801bf90c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2831;

    // 0x1801bf913: sub rdx, rcx
    rdx = t127;

    // 0x1801bf920: add r10, rdx
    r10 = t128;

    // 0x1801bf923: mov r15, qword ptr [rbp - 0x88]
    r15 = v4964;

    // 0x1801bf93a: mov dl, byte ptr [rbp - 2]
    rdx = t129;

    // 0x1801bf947: mov r15, qword ptr [rbp - 0x100]
    r15 = v2673;

    // 0x1801bf94e: mov r13, qword ptr [rbp - 0x18]
    r13 = v5615;

    // 0x1801bf964: mov r8, qword ptr [rbp - 0x28]
    r8 = v6121;

    // 0x1801bf981: or rax, rbx
    rax = v6431;

    // 0x1801bf984: imul rax, r10
    rax = v6299;

    // 0x1801bf988: add rax, qword ptr [rbp - 0x30]
    rax = t130;

    // 0x1801bf9a5: add rax, r11
    rax = v6140;

    // 0x1801bf9bc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3059;

    // 0x1801bf9d0: or rcx, qword ptr [rbp - 0x110]
    rcx = v2929;

    // 0x1801bf9d7: or rcx, r9
    rcx = v6521;

    // 0x1801bf9da: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4519;

    // 0x1801bf9de: or rcx, rdi
    rcx = v6528;

    // 0x1801bf9e1: imul rcx, rdx
    rcx = v6513;

    // 0x1801bf9e5: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3590;

    // 0x1801bf9f2: mov rsi, rdx
    rsi = v6558;

    // 0x1801bfa16: add rax, rdx
    rax = v6578;

    // 0x1801bfa2e: add rax, qword ptr [rbp - 0x70]
    rax = t131;

    // 0x1801bfa43: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4222;

    // 0x1801bfa4a: imul rax, rcx
    rax = t132;

    // 0x1801bfa58: imul rdx, rcx
    rdx = t133;

    // 0x1801bfa66: add rcx, rdx
    rcx = t134;

    // 0x1801bfa6e: sub rdx, rcx
    rdx = v6658;

    // 0x1801bfa7b: add rsi, rdx
    rsi = t135;

    // 0x1801bfa82: sub rdx, rsi
    rdx = v6676;

    // 0x1801bfa8f: add rdi, rdx
    rdi = t136;

    // 0x1801bfa97: sub rdx, rdi
    rdx = v6698;

    // 0x1801bfaa4: add r8, rdx
    r8 = t137;

    // 0x1801bfaac: sub rdx, r8
    rdx = v6720;

    // 0x1801bfab9: add r9, rdx
    r9 = t138;

    // 0x1801bfac1: sub rdx, r9
    rdx = v6742;

    // 0x1801bface: add r10, rdx
    r10 = t139;

    // 0x1801bfad6: add rax, qword ptr [rbp - 0xe8]
    rax = t140;

    // 0x1801bfadd: add rax, rcx
    rax = v6786;

    // 0x1801bfae0: add rax, rsi
    rax = v6794;

    // 0x1801bfae3: add rax, rdi
    rax = v6802;

    // 0x1801bfae6: add rax, r8
    rax = v6810;

    // 0x1801bfae9: add rax, r9
    rax = v6818;

    // 0x1801bfaec: add rax, r10
    rax = v6826;

    // 0x1801bfaf9: add rcx, rax
    rcx = t141;

    // 0x1801bfafc: add rcx, qword ptr [rbp - 0x18]
    rcx = t142;

    // 0x1801bfb00: mov r12, r15
    r12 = v6343;

    // 0x1801bfb0a: pop rbp
    rbp = v2057;

    // 0x180395527: mov rsp, r12
    rsp = v6860;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5773;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5926;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6069;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6391;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6279;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6444;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6473;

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
    rax = v6600;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6904;

    // 0x18014a178: mov rax, rcx
    rax = v6902;

    // 0x18014a185: mov rsi, rcx
    rsi = v6902;

    // 0x18014a188: imul rsi, r11
    rsi = t143;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7010;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t144;

    // 0x18014a193: mov rcx, rsi
    rcx = v7010;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t145;

    // 0x18014a19a: shr rdx, cl
    rdx = t146;

    // 0x18014a19d: xor rdx, rsi
    rdx = t147;

    // 0x18014a1a0: imul rdx, r11
    rdx = t148;

    // 0x18014a1a4: xor rdx, rax
    rdx = t149;

    // 0x18014a1b1: imul rax, rdx
    rax = t150;

    // 0x18014a1bf: xor rcx, rax
    rcx = t151;

    // 0x18014a1d1: imul rdx, rax
    rdx = t152;

    // 0x18014a1df: xor rsi, rdx
    rsi = t153;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7065;

    // 0x18014a1ea: mov rax, r11
    rax = v7095;

    // 0x18014a1f0: div r8
    rax = t154;
    rdx = t155;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t156;
    *(uint8_t*)0x7fff001fee4e = t157;
    *(uint8_t*)0x7fff001fee4d = t158;
    *(uint8_t*)0x7fff001fee4c = t159;
    *(uint8_t*)0x7fff001fee4b = t160;
    *(uint8_t*)0x7fff001fee4a = t161;
    *(uint8_t*)0x7fff001fee49 = t162;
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
    *(uint8_t*)0x7fff001fee7f = t163;
    *(uint8_t*)0x7fff001fee7e = t164;
    *(uint8_t*)0x7fff001fee7d = t165;
    *(uint8_t*)0x7fff001fee7c = t166;
    *(uint8_t*)0x7fff001fee7b = t167;
    *(uint8_t*)0x7fff001fee7a = t168;
    *(uint8_t*)0x7fff001fee79 = t169;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t170;
    *(uint8_t*)0x7fff001fee26 = t171;
    *(uint8_t*)0x7fff001fee25 = t172;
    *(uint8_t*)0x7fff001fee24 = t173;
    *(uint8_t*)0x7fff001fee23 = t174;
    *(uint8_t*)0x7fff001fee22 = t175;
    *(uint8_t*)0x7fff001fee21 = t176;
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
    *(uint8_t*)0x7fff001feebf = t177;
    *(uint8_t*)0x7fff001feebe = t178;
    *(uint8_t*)0x7fff001feebd = t179;
    *(uint8_t*)0x7fff001feebc = t180;
    *(uint8_t*)0x7fff001feebb = t181;
    *(uint8_t*)0x7fff001feeba = t182;
    *(uint8_t*)0x7fff001feeb9 = t183;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t184;
    *(uint8_t*)0x7fff001feec6 = t185;
    *(uint8_t*)0x7fff001feec5 = t186;
    *(uint8_t*)0x7fff001feec4 = t187;
    *(uint8_t*)0x7fff001feec3 = t188;
    *(uint8_t*)0x7fff001feec2 = t189;
    *(uint8_t*)0x7fff001feec1 = t190;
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
    *(uint8_t*)0x7fff001feee7 = t191;
    *(uint8_t*)0x7fff001feee6 = t192;
    *(uint8_t*)0x7fff001feee5 = t193;
    *(uint8_t*)0x7fff001feee4 = t194;
    *(uint8_t*)0x7fff001feee3 = t195;
    *(uint8_t*)0x7fff001feee2 = t196;
    *(uint8_t*)0x7fff001feee1 = t197;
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
    *(uint8_t*)0x7fff001feeff = t198;
    *(uint8_t*)0x7fff001feefe = t199;
    *(uint8_t*)0x7fff001feefd = t200;
    *(uint8_t*)0x7fff001feefc = t201;
    *(uint8_t*)0x7fff001feefb = t202;
    *(uint8_t*)0x7fff001feefa = t203;
    *(uint8_t*)0x7fff001feef9 = t204;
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
    *(uint8_t*)0x7fff001fef0f = t205;
    *(uint8_t*)0x7fff001fef0e = t206;
    *(uint8_t*)0x7fff001fef0d = t207;
    *(uint8_t*)0x7fff001fef0c = t208;
    *(uint8_t*)0x7fff001fef0b = t209;
    *(uint8_t*)0x7fff001fef0a = t210;
    *(uint8_t*)0x7fff001fef09 = t211;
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
    *(uint8_t*)0x7fff001fef37 = t212;
    *(uint8_t*)0x7fff001fef36 = t213;
    *(uint8_t*)0x7fff001fef35 = t214;
    *(uint8_t*)0x7fff001fef34 = t215;
    *(uint8_t*)0x7fff001fef33 = t216;
    *(uint8_t*)0x7fff001fef32 = t217;
    *(uint8_t*)0x7fff001fef31 = t218;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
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
    *(uint8_t*)0x7fff001fef7f = t226;
    *(uint8_t*)0x7fff001fef7e = t227;
    *(uint8_t*)0x7fff001fef7d = t228;
    *(uint8_t*)0x7fff001fef7c = t229;
    *(uint8_t*)0x7fff001fef7b = t230;
    *(uint8_t*)0x7fff001fef7a = t231;
    *(uint8_t*)0x7fff001fef79 = t232;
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
    *(uint8_t*)0x7fff001fefbf = t233;
    *(uint8_t*)0x7fff001fefbe = t234;
    *(uint8_t*)0x7fff001fefbd = t235;
    *(uint8_t*)0x7fff001fefbc = t236;
    *(uint8_t*)0x7fff001fefbb = t237;
    *(uint8_t*)0x7fff001fefba = t238;
    *(uint8_t*)0x7fff001fefb9 = t239;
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

    // 0x18040be4f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a7bac5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a7bad6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1801bed6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1801bed7d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x2c;
    *(uint8_t*)0x7fff001fedd6 = 0x20;
    *(uint8_t*)0x7fff001fedd5 = 0xc0;
    *(uint8_t*)0x7fff001fedd4 = 0x68;
    *(uint8_t*)0x7fff001fedd3 = 0xf5;
    *(uint8_t*)0x7fff001fedd2 = 0x83;
    *(uint8_t*)0x7fff001fedd1 = 0xd4;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1801bed86: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t240;
    *(uint8_t*)0x7fff001fed2e = t241;
    *(uint8_t*)0x7fff001fed2d = t242;
    *(uint8_t*)0x7fff001fed2c = t243;
    *(uint8_t*)0x7fff001fed2b = t244;
    *(uint8_t*)0x7fff001fed2a = t245;
    *(uint8_t*)0x7fff001fed29 = t246;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x1801bed92: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t247;
    *(uint8_t*)0x7fff001fee06 = t248;
    *(uint8_t*)0x7fff001fee05 = t249;
    *(uint8_t*)0x7fff001fee04 = t250;
    *(uint8_t*)0x7fff001fee03 = t251;
    *(uint8_t*)0x7fff001fee02 = t252;
    *(uint8_t*)0x7fff001fee01 = t253;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1801bedb6: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t254;
    *(uint8_t*)0x7fff001fed3e = t255;
    *(uint8_t*)0x7fff001fed3d = t256;
    *(uint8_t*)0x7fff001fed3c = t257;
    *(uint8_t*)0x7fff001fed3b = t258;
    *(uint8_t*)0x7fff001fed3a = t259;
    *(uint8_t*)0x7fff001fed39 = t260;
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x1801bedc7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7e67e81e22766673;

    // 0x1801bedca: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1801beddb: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7e67e81e22766674;

    // 0x1801bedef: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xe4c1d26d5872741c;

    // 0x1801bee02: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xe4c1d26d5872741b;

    // 0x1801bee09: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2929;

    // 0x1801bee13: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2891;

    // 0x1801bee1b: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1801bee2c: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t261;
    *(uint8_t*)0x7fff001fed66 = t262;
    *(uint8_t*)0x7fff001fed65 = t263;
    *(uint8_t*)0x7fff001fed64 = t264;
    *(uint8_t*)0x7fff001fed63 = t265;
    *(uint8_t*)0x7fff001fed62 = t266;
    *(uint8_t*)0x7fff001fed61 = t267;
    *(uint64_t*)0x7fff001fed60 = v2977;

    // 0x1801bee3b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t268;
    *(uint8_t*)0x7fff001fed5e = t269;
    *(uint8_t*)0x7fff001fed5d = t270;
    *(uint8_t*)0x7fff001fed5c = t271;
    *(uint8_t*)0x7fff001fed5b = t272;
    *(uint8_t*)0x7fff001fed5a = t273;
    *(uint8_t*)0x7fff001fed59 = t274;
    *(uint64_t*)0x7fff001fed58 = v2990;

    // 0x1801bee59: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v3007;

    // 0x1801bee64: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t275;
    *(uint8_t*)0x7fff001fed46 = t276;
    *(uint8_t*)0x7fff001fed45 = t277;
    *(uint8_t*)0x7fff001fed44 = t278;
    *(uint8_t*)0x7fff001fed43 = t279;
    *(uint8_t*)0x7fff001fed42 = t280;
    *(uint8_t*)0x7fff001fed41 = t281;
    *(uint64_t*)0x7fff001fed40 = v3020;

    // 0x1801bee72: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3033;

    // 0x1801bee7d: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t282;
    *(uint8_t*)0x7fff001fed6e = t283;
    *(uint8_t*)0x7fff001fed6d = t284;
    *(uint8_t*)0x7fff001fed6c = t285;
    *(uint8_t*)0x7fff001fed6b = t286;
    *(uint8_t*)0x7fff001fed6a = t287;
    *(uint8_t*)0x7fff001fed69 = t288;
    *(uint64_t*)0x7fff001fed68 = v3046;

    // 0x1801bee8b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3059;

    // 0x1801bee96: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
    *(uint64_t*)0x7fff001fee20 = v3072;

    // 0x1801beeb9: cmp r11, r10
    *(bytes<0>*)<sym> = v3100;

    // 0x1801beef1: mov qword ptr [r9 + r8], r10
    *(uint64_t*)0x7fff001fed18 = v3165;

    // 0x1801bef12: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t296;
    *(uint8_t*)0x7fff001fee0e = t297;
    *(uint8_t*)0x7fff001fee0d = t298;
    *(uint8_t*)0x7fff001fee0c = t299;
    *(uint8_t*)0x7fff001fee0b = t300;
    *(uint8_t*)0x7fff001fee0a = t301;
    *(uint8_t*)0x7fff001fee09 = t302;
    *(uint64_t*)0x7fff001fee08 = v3003;

    // 0x1801bef1d: mov qword ptr [r8 + rbx], r9
    *(uint64_t*)0x7fff001fed18 = v3209;

    // 0x1801bef6b: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x97;
    *(uint8_t*)0x7fff001fed76 = 0x21;
    *(uint8_t*)0x7fff001fed75 = 0x17;
    *(uint8_t*)0x7fff001fed74 = 0x97;
    *(uint8_t*)0x7fff001fed73 = 0xf4;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0xe1;
    *(uint64_t*)0x7fff001fed70 = v3323;

    // 0x1801bef7c: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x7fff001fed1f = 0x97;
    *(uint8_t*)0x7fff001fed1e = 0x21;
    *(uint8_t*)0x7fff001fed1d = 0x17;
    *(uint8_t*)0x7fff001fed1c = 0x97;
    *(uint8_t*)0x7fff001fed1b = 0xf4;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0xe1;
    *(uint64_t*)0x7fff001fed18 = v3323;

    // 0x1801befde: cmp r13, r11
    *(bytes<0>*)<sym> = 0x5c96e8122a9a49f2;

    // 0x1801beff4: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v3155;

    // 0x1801bf01b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3451;

    // 0x1801bf057: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x5b;
    *(uint8_t*)0x7fff001fed56 = 0x99;
    *(uint8_t*)0x7fff001fed55 = 0xfd;
    *(uint8_t*)0x7fff001fed54 = 0xb0;
    *(uint8_t*)0x7fff001fed53 = 0x80;
    *(uint8_t*)0x7fff001fed52 = 0xc9;
    *(uint8_t*)0x7fff001fed51 = 0x85;
    *(uint64_t*)0x7fff001fed50 = v3590;

    // 0x1801bf092: mov qword ptr [r11 + r8], r10
    *(uint8_t*)0x18031fc7f = 0x0;
    *(uint8_t*)0x18031fc7e = 0x0;
    *(uint8_t*)0x18031fc7d = 0x0;
    *(uint8_t*)0x18031fc7c = 0x0;
    *(uint8_t*)0x18031fc7b = 0x0;
    *(uint8_t*)0x18031fc7a = 0x0;
    *(uint8_t*)0x18031fc79 = 0x0;
    *(uint64_t*)0x18031fc78 = v3657;

    // 0x1801bf1a6: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t303;
    *(uint8_t*)0x7fff001fed96 = t304;
    *(uint8_t*)0x7fff001fed95 = t305;
    *(uint8_t*)0x7fff001fed94 = t306;
    *(uint8_t*)0x7fff001fed93 = t307;
    *(uint8_t*)0x7fff001fed92 = t308;
    *(uint8_t*)0x7fff001fed91 = t309;
    *(uint64_t*)0x7fff001fed90 = v3005;

    // 0x1801bf221: cmp r13, rax
    *(bytes<0>*)<sym> = t310;

    // 0x1801bf232: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4147;

    // 0x1801bf23d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x97;
    *(uint8_t*)0x7fff001fed86 = 0x21;
    *(uint8_t*)0x7fff001fed85 = 0x17;
    *(uint8_t*)0x7fff001fed84 = 0x97;
    *(uint8_t*)0x7fff001fed83 = 0xf4;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0xe1;
    *(uint64_t*)0x7fff001fed80 = v4160;

    // 0x1801bf27d: and r8d, r14d
    *(bytes<0>*)<sym> = t311;

    // 0x1801bf283: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t312;
    *(uint8_t*)0x7fff001fed7e = t313;
    *(uint8_t*)0x7fff001fed7d = t314;
    *(uint8_t*)0x7fff001fed7c = t315;
    *(uint8_t*)0x7fff001fed7b = t316;
    *(uint8_t*)0x7fff001fed7a = t317;
    *(uint8_t*)0x7fff001fed79 = t318;
    *(uint64_t*)0x7fff001fed78 = v4222;

    // 0x1801bf326: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4412;

    // 0x1801bf370: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe7d41145cd47fa2c;

    // 0x1801bf383: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4519;

    // 0x1801bf43f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x47;
    *(uint8_t*)0x7fff001fed9e = 0x54;
    *(uint8_t*)0x7fff001fed9d = 0xe2;
    *(uint8_t*)0x7fff001fed9c = 0x8a;
    *(uint8_t*)0x7fff001fed9b = 0x8f;
    *(uint8_t*)0x7fff001fed9a = 0xb8;
    *(uint8_t*)0x7fff001fed99 = 0x81;
    *(uint64_t*)0x7fff001fed98 = v4748;

    // 0x1801bf485: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x92;
    *(uint8_t*)0x7fff001feda6 = 0xcd;
    *(uint8_t*)0x7fff001feda5 = 0x8e;
    *(uint8_t*)0x7fff001feda4 = 0xd;
    *(uint8_t*)0x7fff001feda3 = 0x68;
    *(uint8_t*)0x7fff001feda2 = 0x25;
    *(uint8_t*)0x7fff001feda1 = 0x59;
    *(uint64_t*)0x7fff001feda0 = v4830;

    // 0x1801bf4a5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4869;

    // 0x1801bf4f4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x5a;
    *(uint8_t*)0x7fff001fedae = 0x3;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0x9a;
    *(uint8_t*)0x7fff001fedab = 0x2b;
    *(uint8_t*)0x7fff001fedaa = 0xbf;
    *(uint8_t*)0x7fff001feda9 = 0x41;
    *(uint64_t*)0x7fff001feda8 = v4964;

    // 0x1801bf50b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4988;

    // 0x1801bf64e: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x1d;
    *(uint8_t*)0x7fff001fedce = 0xd4;
    *(uint8_t*)0x7fff001fedcd = 0xf5;
    *(uint8_t*)0x7fff001fedcc = 0x3b;
    *(uint8_t*)0x7fff001fedcb = 0x32;
    *(uint8_t*)0x7fff001fedca = 0x4c;
    *(uint8_t*)0x7fff001fedc9 = 0x3a;
    *(uint64_t*)0x7fff001fedc8 = v4393;

    // 0x1801bf656: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xd2;

    // 0x1801bf67f: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5420;

    // 0x1801bf6c2: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t319;
    *(uint8_t*)0x7fff001fedc6 = t320;
    *(uint8_t*)0x7fff001fedc5 = t321;
    *(uint8_t*)0x7fff001fedc4 = t322;
    *(uint8_t*)0x7fff001fedc3 = t323;
    *(uint8_t*)0x7fff001fedc2 = t324;
    *(uint8_t*)0x7fff001fedc1 = t325;
    *(uint64_t*)0x7fff001fedc0 = v5510;

    // 0x1801bf6fd: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5457;

    // 0x1801bf704: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t326;
    *(uint8_t*)0x7fff001fee1e = t327;
    *(uint8_t*)0x7fff001fee1d = t328;
    *(uint8_t*)0x7fff001fee1c = t329;
    *(uint8_t*)0x7fff001fee1b = t330;
    *(uint8_t*)0x7fff001fee1a = t331;
    *(uint8_t*)0x7fff001fee19 = t332;
    *(uint64_t*)0x7fff001fee18 = v5615;

    // 0x1801bf7b9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x8c;
    *(uint8_t*)0x7fff001fee06 = 0xe0;
    *(uint8_t*)0x7fff001fee05 = 0x85;
    *(uint8_t*)0x7fff001fee04 = 0x44;
    *(uint8_t*)0x7fff001fee03 = 0xc9;
    *(uint8_t*)0x7fff001fee02 = 0x99;
    *(uint8_t*)0x7fff001fee01 = 0x99;
    *(uint64_t*)0x7fff001fee00 = v5822;

    // 0x1801bf893: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t333;
    *(uint8_t*)0x7fff001fee0e = t334;
    *(uint8_t*)0x7fff001fee0d = t335;
    *(uint8_t*)0x7fff001fee0c = t336;
    *(uint8_t*)0x7fff001fee0b = t337;
    *(uint8_t*)0x7fff001fee0a = t338;
    *(uint8_t*)0x7fff001fee09 = t339;
    *(uint64_t*)0x7fff001fee08 = v6121;

    // 0x1801bf952: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = t340;
    *(uint8_t*)0x7fff001fee46 = t341;
    *(uint8_t*)0x7fff001fee45 = t342;
    *(uint8_t*)0x7fff001fee44 = t343;
    *(uint8_t*)0x7fff001fee43 = t344;
    *(uint8_t*)0x7fff001fee42 = t345;
    *(uint8_t*)0x7fff001fee41 = t346;
    *(uint64_t*)0x7fff001fee40 = v6345;

    // 0x1801bf955: mov qword ptr [r15 + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t347;
    *(uint8_t*)0x7fff001fee7e = t348;
    *(uint8_t*)0x7fff001fee7d = t349;
    *(uint8_t*)0x7fff001fee7c = t350;
    *(uint8_t*)0x7fff001fee7b = t351;
    *(uint8_t*)0x7fff001fee7a = t352;
    *(uint8_t*)0x7fff001fee79 = t353;
    *(uint64_t*)0x7fff001fee78 = v5773;

    // 0x1801bf959: mov qword ptr [r15 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t354;
    *(uint8_t*)0x7fff001feebe = t355;
    *(uint8_t*)0x7fff001feebd = t356;
    *(uint8_t*)0x7fff001feebc = t357;
    *(uint8_t*)0x7fff001feebb = t358;
    *(uint8_t*)0x7fff001feeba = t359;
    *(uint8_t*)0x7fff001feeb9 = t360;
    *(uint64_t*)0x7fff001feeb8 = v5926;

    // 0x1801bf95d: mov qword ptr [r15 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6069;

    // 0x1801bf968: mov qword ptr [r15 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t361;
    *(uint8_t*)0x7fff001feee6 = t362;
    *(uint8_t*)0x7fff001feee5 = t363;
    *(uint8_t*)0x7fff001feee4 = t364;
    *(uint8_t*)0x7fff001feee3 = t365;
    *(uint8_t*)0x7fff001feee2 = t366;
    *(uint8_t*)0x7fff001feee1 = t367;
    *(uint64_t*)0x7fff001feee0 = v6391;

    // 0x1801bf96f: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v6279;

    // 0x1801bf98c: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t368;
    *(uint8_t*)0x7fff001fef36 = t369;
    *(uint8_t*)0x7fff001fef35 = t370;
    *(uint8_t*)0x7fff001fef34 = t371;
    *(uint8_t*)0x7fff001fef33 = t372;
    *(uint8_t*)0x7fff001fef32 = t373;
    *(uint8_t*)0x7fff001fef31 = t374;
    *(uint64_t*)0x7fff001fef30 = v6444;

    // 0x1801bf9a8: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6473;

    // 0x1801bfa19: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6600;

    // 0x1801bfa32: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t375;
    *(uint8_t*)0x7fff001fefde = t376;
    *(uint8_t*)0x7fff001fefdd = t377;
    *(uint8_t*)0x7fff001fefdc = t378;
    *(uint8_t*)0x7fff001fefdb = t379;
    *(uint8_t*)0x7fff001fefda = t380;
    *(uint8_t*)0x7fff001fefd9 = t381;
    *(uint64_t*)0x7fff001fefd8 = v6629;

    // 0x18039552a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x18039552f;

    // 0x180395537: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x18039553c;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t382;
    *(uint8_t*)0x7fff001feff6 = t383;
    *(uint8_t*)0x7fff001feff5 = t384;
    *(uint8_t*)0x7fff001feff4 = t385;
    *(uint8_t*)0x7fff001feff3 = t386;
    *(uint8_t*)0x7fff001feff2 = t387;
    *(uint8_t*)0x7fff001feff1 = t388;
    *(uint64_t*)0x7fff001feff0 = v6930;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t389;
    *(uint8_t*)0x7fff001fefee = t390;
    *(uint8_t*)0x7fff001fefed = t391;
    *(uint8_t*)0x7fff001fefec = t392;
    *(uint8_t*)0x7fff001fefeb = t393;
    *(uint8_t*)0x7fff001fefea = t394;
    *(uint8_t*)0x7fff001fefe9 = t395;
    *(uint64_t*)0x7fff001fefe8 = v6888;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t396;
    *(uint8_t*)0x7fff001fefe6 = t397;
    *(uint8_t*)0x7fff001fefe5 = t398;
    *(uint8_t*)0x7fff001fefe4 = t399;
    *(uint8_t*)0x7fff001fefe3 = t400;
    *(uint8_t*)0x7fff001fefe2 = t401;
    *(uint8_t*)0x7fff001fefe1 = t402;
    *(uint64_t*)0x7fff001fefe0 = v6922;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6916;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t403;
```
