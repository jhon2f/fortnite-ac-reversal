# Devirtualized pseudocode — chain driver_1403ab448

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ab448` |
| seed | `0x280684f1a98e26ef` |
| insns_emulated | `882` |
| expected_insns | `695` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 798 |
| raw mem_writes | 1104 |
| stmts after lifting | 1902 |
| constant-only writes before fold | 1164 |
| constant-only writes after fold  | 1164 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 654 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3849 ^ v3847)
    t2 = (v3851 * v3847)
    t3 = (v3862 >> 0x3c)
    t4 = (v3871 >> 0x20)
    t5 = (v3873 >> (zext<64>(extract<7:0>(v3864)) & 0x3f))
    t6 = (v3889 ^ v3887)
    t7 = (v3891 * v3887)
    t8 = (v3902 >> 0x3c)
    t9 = (v3911 >> 0x20)
   t10 = (v3913 >> (zext<64>(extract<7:0>(v3904)) & 0x3f))
   t11 = (v3880 ^ v3858)
   t12 = (v3927 * v3847)
   t13 = (v3920 ^ v3898)
   t14 = (v3938 * v3887)
   t15 = (v3945 ^ v3934)
   t16 = (v3956 ^ v3949)
   t17 = (v3967 ^ v3965)
   t18 = (v3969 * v3965)
   t19 = (v3980 >> 0x3c)
   t20 = (v3989 >> 0x20)
   t21 = (v3991 >> (zext<64>(extract<7:0>(v3982)) & 0x3f))
   t22 = (v3998 ^ v3976)
   t23 = (v4005 * v3965)
   t24 = (v4012 ^ v3934)
   t25 = (v4023 ^ v4016)
   t26 = (v4034 ^ v4032)
   t27 = (v4047 * v4032)
   t28 = (v4058 >> 0x3c)
   t29 = (v4067 >> 0x20)
   t30 = (v4069 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t31 = (v4025 | v3958)
   t32 = (v4076 ^ v4054)
   t33 = (v4090 * v4032)
   t34 = (v4097 ^ v3934)
   t35 = (v4108 ^ v4101)
   t36 = (v4110 | v4083)
   t37 = concat(0x0, ((v4169 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4175)
   t39 = (v4198 ^ v4196)
   t40 = (v4200 * v4196)
   t41 = (v4211 >> 0x3c)
   t42 = (v4220 >> 0x20)
   t43 = (v4222 >> (zext<64>(extract<7:0>(v4213)) & 0x3f))
   t44 = (v4229 ^ v4207)
   t45 = (v4236 * v4196)
   t46 = (v4243 ^ v3934)
   t47 = (v4273 - v4265)
   t48 = (v4283 + v4275)
   t49 = (v4285 * v4183)
   t50 = (v4293 + v4265)
   t51 = (v4550 - v4326)
   t52 = (v4750 - v4326)
   t53 = (v4752 - v4560)
   t54 = (v4819 + v4760)
   t55 = (v4987 + v4326)
   t56 = (v4999 - v4989)
   t57 = (v4989 + v5240)
   t58 = (v5233 - v4997)
   t59 = (v5309 - v4560)
   t60 = (v5325 - v5011)
   t61 = (v5341 + v5333)
   t62 = (v5351 + v5011)
   t63 = (v5353 + v5367)
   t64 = (v5396 - v5398)
   t65 = (v5408 + v5398)
   t66 = (v5465 + v4247)
   t67 = (v5483 - v5493)
   t68 = (v5505 + v5497)
   t69 = (v5507 * v5515)
   t70 = (v5515 | v5491)
   t71 = (v5537 * v5521)
   t72 = (v5539 + v5265)
   t73 = (v5543 - v5553)
   t74 = (v5555 + v5530)
   t75 = (v5571 + v5563)
   t76 = (v5583 + v5553)
   t77 = (v5608 - v5617)
   t78 = (v5627 + v5619)
   t79 = (v5637 + v5617)
   t80 = (v5696 | v5521)
   t81 = (v5712 * v5677)
   t82 = (v5742 - v5744)
   t83 = (v5754 + v5744)
   t84 = (v5798 * v5521)
   t85 = (v5810 - v5806)
   t86 = (v5828 + v5820)
   t87 = (v5820 + v4732)
   t88 = (v5818 + v5846)
   t89 = (v5838 - v5846)
   t90 = (v5866 + v5858)
   t91 = (v5888 - v5880)
   t92 = (v5923 - v5517)
   t93 = (v5941 + v5939)
   t94 = (v5951 + v5517)
   t95 = (v5967 + v5959)
   t96 = (v6030 * v5521)
   t97 = (v6042 + v6038)
   t98 = (v6044 + 0x7681b)
   t99 = (v6038 - v6060)
  t100 = (v6072 + v6064)
  t101 = (v6064 - v6082)
  t102 = (v6096 + v6094)
  t103 = (v5545 + v6060)
  t104 = (v6110 + v6082)
  t105 = (v6134 + v6126)
  t106 = (v6136 + v5377)
  t107 = extract<63:56>(v2048)
  t108 = extract<55:48>(v2048)
  t109 = extract<47:40>(v2048)
  t110 = extract<39:32>(v2048)
  t111 = extract<31:24>(v2048)
  t112 = extract<23:16>(v2048)
  t113 = extract<15:8>(v2048)
  t114 = extract<63:56>(v2050)
  t115 = extract<55:48>(v2050)
  t116 = extract<47:40>(v2050)
  t117 = extract<39:32>(v2050)
  t118 = extract<31:24>(v2050)
  t119 = extract<23:16>(v2050)
  t120 = extract<15:8>(v2050)
  t121 = extract<63:56>(v2054)
  t122 = extract<55:48>(v2054)
  t123 = extract<47:40>(v2054)
  t124 = extract<39:32>(v2054)
  t125 = extract<31:24>(v2054)
  t126 = extract<23:16>(v2054)
  t127 = extract<15:8>(v2054)
  t128 = extract<63:56>(v2058)
  t129 = extract<55:48>(v2058)
  t130 = extract<47:40>(v2058)
  t131 = extract<39:32>(v2058)
  t132 = extract<31:24>(v2058)
  t133 = extract<23:16>(v2058)
  t134 = extract<15:8>(v2058)
  t135 = extract<63:56>(v2056)
  t136 = extract<55:48>(v2056)
  t137 = extract<47:40>(v2056)
  t138 = extract<39:32>(v2056)
  t139 = extract<31:24>(v2056)
  t140 = extract<23:16>(v2056)
  t141 = extract<15:8>(v2056)
  t142 = extract<63:56>(v2051)
  t143 = extract<55:48>(v2051)
  t144 = extract<47:40>(v2051)
  t145 = extract<39:32>(v2051)
  t146 = extract<31:24>(v2051)
  t147 = extract<23:16>(v2051)
  t148 = extract<15:8>(v2051)
  t149 = extract<63:56>(v2053)
  t150 = extract<55:48>(v2053)
  t151 = extract<47:40>(v2053)
  t152 = extract<39:32>(v2053)
  t153 = extract<31:24>(v2053)
  t154 = extract<23:16>(v2053)
  t155 = extract<15:8>(v2053)
  t156 = extract<63:56>(v2055)
  t157 = extract<55:48>(v2055)
  t158 = extract<47:40>(v2055)
  t159 = extract<39:32>(v2055)
  t160 = extract<31:24>(v2055)
  t161 = extract<23:16>(v2055)
  t162 = extract<15:8>(v2055)
  t163 = extract<63:56>(v2057)
  t164 = extract<55:48>(v2057)
  t165 = extract<47:40>(v2057)
  t166 = extract<39:32>(v2057)
  t167 = extract<31:24>(v2057)
  t168 = extract<23:16>(v2057)
  t169 = extract<15:8>(v2057)
  t170 = extract<63:56>(v2403)
  t171 = extract<55:48>(v2403)
  t172 = extract<47:40>(v2403)
  t173 = extract<39:32>(v2403)
  t174 = extract<31:24>(v2403)
  t175 = extract<23:16>(v2403)
  t176 = extract<15:8>(v2403)
  t177 = extract<63:56>(v2059)
  t178 = extract<55:48>(v2059)
  t179 = extract<47:40>(v2059)
  t180 = extract<39:32>(v2059)
  t181 = extract<31:24>(v2059)
  t182 = extract<23:16>(v2059)
  t183 = extract<15:8>(v2059)
  t184 = extract<63:56>(v2049)
  t185 = extract<55:48>(v2049)
  t186 = extract<47:40>(v2049)
  t187 = extract<39:32>(v2049)
  t188 = extract<31:24>(v2049)
  t189 = extract<23:16>(v2049)
  t190 = extract<15:8>(v2049)
  t191 = extract<63:56>(v2805)
  t192 = extract<55:48>(v2805)
  t193 = extract<47:40>(v2805)
  t194 = extract<39:32>(v2805)
  t195 = extract<31:24>(v2805)
  t196 = extract<23:16>(v2805)
  t197 = extract<15:8>(v2805)
  t198 = extract<63:56>(v2820)
  t199 = extract<55:48>(v2820)
  t200 = extract<47:40>(v2820)
  t201 = extract<39:32>(v2820)
  t202 = extract<31:24>(v2820)
  t203 = extract<23:16>(v2820)
  t204 = extract<15:8>(v2820)
  t205 = extract<63:56>(v2944)
  t206 = extract<55:48>(v2944)
  t207 = extract<47:40>(v2944)
  t208 = extract<39:32>(v2944)
  t209 = extract<31:24>(v2944)
  t210 = extract<23:16>(v2944)
  t211 = extract<15:8>(v2944)
  t212 = extract<63:56>(v2959)
  t213 = extract<55:48>(v2959)
  t214 = extract<47:40>(v2959)
  t215 = extract<39:32>(v2959)
  t216 = extract<31:24>(v2959)
  t217 = extract<23:16>(v2959)
  t218 = extract<15:8>(v2959)
  t219 = extract<63:56>(v2972)
  t220 = extract<55:48>(v2972)
  t221 = extract<47:40>(v2972)
  t222 = extract<39:32>(v2972)
  t223 = extract<31:24>(v2972)
  t224 = extract<23:16>(v2972)
  t225 = extract<15:8>(v2972)
  t226 = extract<63:56>(v2818)
  t227 = extract<55:48>(v2818)
  t228 = extract<47:40>(v2818)
  t229 = extract<39:32>(v2818)
  t230 = extract<31:24>(v2818)
  t231 = extract<23:16>(v2818)
  t232 = extract<15:8>(v2818)
  t233 = (extract<31:0>(v4173) & 0x1)
  t234 = extract<63:56>(v4176)
  t235 = extract<55:48>(v4176)
  t236 = extract<47:40>(v4176)
  t237 = extract<39:32>(v4176)
  t238 = extract<31:24>(v4175)
  t239 = extract<23:16>(v4175)
  t240 = extract<15:8>(v4175)
  t241 = extract<63:56>(v4247)
  t242 = extract<55:48>(v4247)
  t243 = extract<47:40>(v4247)
  t244 = extract<39:32>(v4247)
  t245 = extract<31:24>(v4247)
  t246 = extract<23:16>(v4247)
  t247 = extract<15:8>(v4247)
  t248 = extract<63:56>(v4560)
  t249 = extract<55:48>(v4560)
  t250 = extract<47:40>(v4560)
  t251 = extract<39:32>(v4560)
  t252 = extract<31:24>(v4560)
  t253 = extract<23:16>(v4560)
  t254 = extract<15:8>(v4560)
  t255 = extract<63:56>(v5377)
  t256 = extract<55:48>(v5377)
  t257 = extract<47:40>(v5377)
  t258 = extract<39:32>(v5377)
  t259 = extract<31:24>(v5377)
  t260 = extract<23:16>(v5377)
  t261 = extract<15:8>(v5377)
  t262 = extract<63:56>(v5412)
  t263 = extract<55:48>(v5412)
  t264 = extract<47:40>(v5412)
  t265 = extract<39:32>(v5412)
  t266 = extract<31:24>(v5412)
  t267 = extract<23:16>(v5412)
  t268 = extract<15:8>(v5412)
  t269 = extract<63:56>(v5587)
  t270 = extract<55:48>(v5587)
  t271 = extract<47:40>(v5587)
  t272 = extract<39:32>(v5587)
  t273 = extract<31:24>(v5587)
  t274 = extract<23:16>(v5587)
  t275 = extract<15:8>(v5587)
  t276 = extract<63:56>(v5641)
  t277 = extract<55:48>(v5641)
  t278 = extract<47:40>(v5641)
  t279 = extract<39:32>(v5641)
  t280 = extract<31:24>(v5641)
  t281 = extract<23:16>(v5641)
  t282 = extract<15:8>(v5641)
  t283 = extract<63:56>(v5723)
  t284 = extract<55:48>(v5723)
  t285 = extract<47:40>(v5723)
  t286 = extract<39:32>(v5723)
  t287 = extract<31:24>(v5723)
  t288 = extract<23:16>(v5723)
  t289 = extract<15:8>(v5723)
  t290 = extract<63:56>(v5758)
  t291 = extract<55:48>(v5758)
  t292 = extract<47:40>(v5758)
  t293 = extract<39:32>(v5758)
  t294 = extract<31:24>(v5758)
  t295 = extract<23:16>(v5758)
  t296 = extract<15:8>(v5758)
  t297 = extract<63:56>(v5902)
  t298 = extract<55:48>(v5902)
  t299 = extract<47:40>(v5902)
  t300 = extract<39:32>(v5902)
  t301 = extract<31:24>(v5902)
  t302 = extract<23:16>(v5902)
  t303 = extract<15:8>(v5902)
  t304 = extract<63:56>(v5981)
  t305 = extract<55:48>(v5981)
  t306 = extract<47:40>(v5981)
  t307 = extract<39:32>(v5981)
  t308 = extract<31:24>(v5981)
  t309 = extract<23:16>(v5981)
  t310 = extract<15:8>(v5981)
  t311 = extract<63:56>(v6214)
  t312 = extract<55:48>(v6214)
  t313 = extract<47:40>(v6214)
  t314 = extract<39:32>(v6214)
  t315 = extract<31:24>(v6214)
  t316 = extract<23:16>(v6214)
  t317 = extract<15:8>(v6214)
  t318 = extract<63:56>(v6190)
  t319 = extract<55:48>(v6190)
  t320 = extract<47:40>(v6190)
  t321 = extract<39:32>(v6190)
  t322 = extract<31:24>(v6190)
  t323 = extract<23:16>(v6190)
  t324 = extract<15:8>(v6190)
  t325 = extract<63:56>(v6212)
  t326 = extract<55:48>(v6212)
  t327 = extract<47:40>(v6212)
  t328 = extract<39:32>(v6212)
  t329 = extract<31:24>(v6212)
  t330 = extract<23:16>(v6212)
  t331 = extract<15:8>(v6212)
  t332 = extract<63:56>(v6198)
  t333 = extract<55:48>(v6198)
  t334 = extract<47:40>(v6198)
  t335 = extract<39:32>(v6198)
  t336 = extract<31:24>(v6198)
  t337 = extract<23:16>(v6198)
  t338 = extract<15:8>(v6198)
  t339 = extract<63:56>(v6230)
  t340 = extract<55:48>(v6230)
  t341 = extract<47:40>(v6230)
  t342 = extract<39:32>(v6230)
  t343 = extract<31:24>(v6230)
  t344 = extract<23:16>(v6230)
  t345 = extract<15:8>(v6230)
  t346 = extract<63:56>(v6220)
  t347 = extract<55:48>(v6220)
  t348 = extract<47:40>(v6220)
  t349 = extract<39:32>(v6220)
  t350 = extract<31:24>(v6220)
  t351 = extract<23:16>(v6220)
  t352 = extract<15:8>(v6220)
  t353 = extract<63:56>(v6228)
  t354 = extract<55:48>(v6228)
  t355 = extract<47:40>(v6228)
  t356 = extract<39:32>(v6228)
  t357 = extract<31:24>(v6228)
  t358 = extract<23:16>(v6228)
  t359 = extract<15:8>(v6228)
  t360 = extract<63:56>(v6234)
  t361 = extract<55:48>(v6234)
  t362 = extract<47:40>(v6234)
  t363 = extract<39:32>(v6234)
  t364 = extract<31:24>(v6234)
  t365 = extract<23:16>(v6234)
  t366 = extract<15:8>(v6234)
  t367 = extract<63:56>(v6362)
  t368 = extract<55:48>(v6362)
  t369 = extract<47:40>(v6362)
  t370 = extract<39:32>(v6362)
  t371 = extract<31:24>(v6362)
  t372 = extract<23:16>(v6362)
  t373 = extract<15:8>(v6362)
  t374 = extract<63:56>(v6360)
  t375 = extract<55:48>(v6360)
  t376 = extract<47:40>(v6360)
  t377 = extract<39:32>(v6360)
  t378 = extract<31:24>(v6360)
  t379 = extract<23:16>(v6360)
  t380 = extract<15:8>(v6360)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425fefbf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141477f07: mov rbp, rsp
    rbp = v2770;

    // 0x141477f11: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141477f19: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141477f22: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x141477f27: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141477f36: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141477f3e: mov r9, r12
    r9 = v2673;

    // 0x141477f41: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141477f71: mov rax, rcx
    rax = v2833;

    // 0x141477fa8: mov rbx, qword ptr [r9 + 0xc0]
    rbx = v2390;

    // 0x141477fb6: imul rdi, r12
    rdi = v2889;

    // 0x141477fba: mov rsi, qword ptr [r9 + 0xe8]
    rsi = v2051;

    // 0x141477fc8: mov r15, qword ptr [r9 + 0xf0]
    r15 = v2406;

    // 0x141477fcf: mov rsi, qword ptr [r9 + 0x158]
    rsi = v2059;

    // 0x141477fda: mov rsi, qword ptr [r9 + 0x170]
    rsi = v2049;

    // 0x141478023: imul rdi, r12
    rdi = v3015;

    // 0x14147804c: imul rdi, r12
    rdi = v3087;

    // 0x141478071: imul rax, r12
    rax = v3129;

    // 0x1414780a9: mov rdi, rdx
    rdi = v3193;

    // 0x1414780bc: imul r8, rax
    r8 = v3213;

    // 0x1414780e6: imul r9, r12
    r9 = v3252;

    // 0x141478127: imul r9, r12
    r9 = v3324;

    // 0x141478149: mov rdi, rdx
    rdi = v3193;

    // 0x14147815c: imul r8, rax
    r8 = v3388;

    // 0x141478181: mov rbx, r10
    rbx = v2837;

    // 0x141478197: imul rsi, rax
    rsi = v3441;

    // 0x1414781ac: mov r10, rdi
    r10 = v3418;

    // 0x1414781af: xor rdi, rsi
    rdi = v3480;

    // 0x1414781b6: mov rcx, rdi
    rcx = v3491;

    // 0x1414781bd: mov rdx, rdi
    rdx = v3491;

    // 0x1414781d4: mov r9, r10
    r9 = v3482;

    // 0x1414781d7: xor r9, r8
    r9 = v3527;

    // 0x1414781de: mov rcx, r9
    rcx = v3538;

    // 0x1414781e5: mov rdi, r9
    rdi = v3538;

    // 0x141478207: mov r9, r10
    r9 = v3482;

    // 0x14147820a: mov r14, r10
    r14 = v3482;

    // 0x14147820d: xor r9, r8
    r9 = v3589;

    // 0x141478214: mov rcx, r9
    rcx = v3602;

    // 0x14147821b: mov r10, r9
    r10 = v3602;

    // 0x141478253: mov r9, r14
    r9 = v3593;

    // 0x14147825d: xor r9, rdi
    r9 = v3668;

    // 0x141478264: mov rcx, r9
    rcx = v3690;

    // 0x14147826b: mov r10, r9
    r10 = v3690;

    // 0x14147829f: mov r9, r14
    r9 = v3593;

    // 0x1414782a2: xor r9, r8
    r9 = v3762;

    // 0x1414782a9: mov rcx, r9
    rcx = v3773;

    // 0x1414782b0: mov r10, r9
    r10 = v3773;

    // 0x1414782df: mov r14, rcx
    r14 = v3841;

    // 0x1414782ec: mov rdi, r11
    rdi = v2818;

    // 0x1414782ef: xor rdi, rsi
    rdi = t1;

    // 0x1414782f2: imul rdi, rsi
    rdi = t2;

    // 0x1414782f6: mov rcx, rdi
    rcx = v3858;

    // 0x1414782f9: shr rcx, 0x3c
    rcx = t3;

    // 0x1414782fd: mov rdx, rdi
    rdx = v3858;

    // 0x141478300: shr rdx, 0x20
    rdx = t4;

    // 0x141478304: shr rdx, cl
    rdx = t5;

    // 0x141478311: mov r9, r11
    r9 = v2818;

    // 0x141478314: xor r9, r8
    r9 = t6;

    // 0x141478317: imul r9, r8
    r9 = t7;

    // 0x14147831b: mov rcx, r9
    rcx = v3898;

    // 0x14147831e: shr rcx, 0x3c
    rcx = t8;

    // 0x141478322: mov r10, r9
    r10 = v3898;

    // 0x141478325: shr r10, 0x20
    r10 = t9;

    // 0x141478329: shr r10, cl
    r10 = t10;

    // 0x14147832c: xor rdx, rdi
    rdx = t11;

    // 0x14147832f: imul rdx, rsi
    rdx = t12;

    // 0x141478333: xor r10, r9
    r10 = t13;

    // 0x141478336: imul r10, r8
    r10 = t14;

    // 0x14147833a: xor r10, rdx
    r10 = t15;

    // 0x141478347: xor rsi, r10
    rsi = t16;

    // 0x141478354: mov r8, r11
    r8 = v2818;

    // 0x141478357: xor r8, rdi
    r8 = t17;

    // 0x14147835a: imul r8, rdi
    r8 = t18;

    // 0x14147835e: mov rcx, r8
    rcx = v3976;

    // 0x141478361: shr rcx, 0x3c
    rcx = t19;

    // 0x141478365: mov r9, r8
    r9 = v3976;

    // 0x141478368: shr r9, 0x20
    r9 = t20;

    // 0x14147836c: shr r9, cl
    r9 = t21;

    // 0x14147836f: xor r9, r8
    r9 = t22;

    // 0x141478372: imul r9, rdi
    r9 = t23;

    // 0x141478376: xor r9, rdx
    r9 = t24;

    // 0x141478383: xor rdi, r9
    rdi = t25;

    // 0x141478390: mov r9, r11
    r9 = v2818;

    // 0x141478397: xor r9, r8
    r9 = t26;

    // 0x14147839a: imul r9, r8
    r9 = t27;

    // 0x14147839e: mov rcx, r9
    rcx = v4054;

    // 0x1414783a1: shr rcx, 0x3c
    rcx = t28;

    // 0x1414783a5: mov r10, r9
    r10 = v4054;

    // 0x1414783a8: shr r10, 0x20
    r10 = t29;

    // 0x1414783ac: shr r10, cl
    r10 = t30;

    // 0x1414783af: or rdi, rsi
    rdi = t31;

    // 0x1414783b2: xor r10, r9
    r10 = t32;

    // 0x1414783b5: imul r10, r8
    r10 = t33;

    // 0x1414783b9: xor r10, rdx
    r10 = t34;

    // 0x1414783c6: xor rcx, r10
    rcx = t35;

    // 0x1414783c9: mov r8, rbx
    r8 = v3429;

    // 0x1414783e7: sub rsi, r14
    rsi = v4139;

    // 0x1414783ea: imul rsi, r9
    rsi = v4152;

    // 0x1414783ee: or rcx, rdi
    rcx = t36;

    // 0x1414783f6: sete cl
    rcx = t37;

    // 0x1414783f9: and ecx, eax
    rcx = t38;

    // 0x1414783fb: mov r9, rcx
    r9 = v4176;

    // 0x14147840c: mov rdi, r11
    rdi = v2818;

    // 0x14147840f: xor rdi, rax
    rdi = t39;

    // 0x141478412: imul rdi, rax
    rdi = t40;

    // 0x141478416: mov rcx, rdi
    rcx = v4207;

    // 0x141478419: shr rcx, 0x3c
    rcx = t41;

    // 0x14147841d: mov r10, rdi
    r10 = v4207;

    // 0x141478420: shr r10, 0x20
    r10 = t42;

    // 0x141478424: shr r10, cl
    r10 = t43;

    // 0x141478427: xor r10, rdi
    r10 = t44;

    // 0x14147842a: imul r10, rax
    r10 = t45;

    // 0x14147842e: xor r10, rdx
    r10 = t46;

    // 0x141478435: add rsi, r14
    rsi = v4160;

    // 0x141478438: mov rax, r10
    rax = v4247;

    // 0x14147843b: sub rax, rsi
    rax = t47;

    // 0x141478448: add rcx, rax
    rcx = t48;

    // 0x14147844b: imul rcx, r9
    rcx = t49;

    // 0x14147845e: mov r11, rbx
    r11 = v3429;

    // 0x141478464: add rcx, rsi
    rcx = t50;

    // 0x141478467: mov r14, rcx
    r14 = v4318;

    // 0x141478474: mov rbx, r15
    rbx = v2957;

    // 0x141478477: mov rdi, r15
    rdi = v2957;

    // 0x14147847a: xor rdi, rsi
    rdi = v4328;

    // 0x141478481: mov rcx, rdi
    rcx = v4341;

    // 0x141478488: mov rax, rdi
    rax = v4341;

    // 0x14147849f: mov r9, r15
    r9 = v2957;

    // 0x1414784a2: xor r9, r8
    r9 = v4377;

    // 0x1414784a9: mov rcx, r9
    rcx = v4388;

    // 0x1414784b0: mov rdi, r9
    rdi = v4388;

    // 0x1414784d2: mov r8, r15
    r8 = v2957;

    // 0x1414784d5: xor r8, rsi
    r8 = v4439;

    // 0x1414784dc: mov rcx, r8
    rcx = v4450;

    // 0x1414784e3: mov r9, r8
    r9 = v4450;

    // 0x141478514: mov r15, r11
    r15 = v4314;

    // 0x14147852f: sub r10, r14
    r10 = t51;

    // 0x141478532: imul r10, rdi
    r10 = v4552;

    // 0x141478547: mov r8, rbx
    r8 = v4330;

    // 0x14147854a: xor r8, rdi
    r8 = v4573;

    // 0x141478551: mov rcx, r8
    rcx = v4584;

    // 0x141478558: mov r9, r8
    r9 = v4584;

    // 0x141478582: mov r8, rsi
    r8 = v4655;

    // 0x141478592: mov rdi, rbx
    rdi = v4330;

    // 0x141478595: xor rdi, rsi
    rdi = v4661;

    // 0x14147859c: mov rcx, rdi
    rcx = v4672;

    // 0x1414785a3: mov r9, rdi
    r9 = v4672;

    // 0x1414785b0: mov r11, r8
    r11 = v4701;

    // 0x1414785c5: mov rax, r9
    rax = v4732;

    // 0x1414785c8: sub rax, r14
    rax = t52;

    // 0x1414785cb: sub rax, r10
    rax = t53;

    // 0x1414785dc: mov rdi, rbx
    rdi = v4330;

    // 0x1414785df: xor rdi, rdx
    rdi = v4779;

    // 0x1414785e6: mov rcx, rdi
    rcx = v4790;

    // 0x1414785ed: mov rsi, rdi
    rsi = v4790;

    // 0x141478601: add r13, rax
    r13 = t54;

    // 0x141478615: mov rdi, rbx
    rdi = v4330;

    // 0x141478618: xor rdi, rax
    rdi = v4840;

    // 0x14147861f: mov rcx, rdi
    rcx = v4851;

    // 0x141478626: mov r9, rdi
    r9 = v4851;

    // 0x141478651: mov rdi, rbx
    rdi = v4330;

    // 0x141478654: xor rdi, rsi
    rdi = v4907;

    // 0x14147865b: mov rcx, rdi
    rcx = v4918;

    // 0x141478662: mov r8, rdi
    r8 = v4918;

    // 0x14147868d: lea r11, [r10 + r13]
    r11 = v4560;

    // 0x141478691: add r11, r14
    r11 = t55;

    // 0x141478694: mov r10, r14
    r10 = v4326;

    // 0x1414786a1: sub r14, r11
    r14 = t56;

    // 0x1414786a8: imul r14, rdx
    r14 = v5001;

    // 0x1414786ac: mov rsi, rdx
    rsi = v5009;

    // 0x1414786c3: mov rax, rbx
    rax = v4330;

    // 0x1414786c6: xor rax, rdi
    rax = v5037;

    // 0x1414786cd: mov rcx, rax
    rcx = v5048;

    // 0x1414786d4: mov r8, rax
    r8 = v5048;

    // 0x141478708: mov r15, r12
    r15 = v5118;

    // 0x14147870b: or r15, rsi
    r15 = v5015;

    // 0x14147870e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3034;

    // 0x141478712: sub rcx, rbx
    rcx = v5134;

    // 0x141478719: add rcx, rbx
    rcx = v4330;

    // 0x14147872a: xor rbx, rdi
    rbx = v5167;

    // 0x141478731: mov rcx, rbx
    rcx = v5176;

    // 0x141478738: mov rax, rbx
    rax = v5176;

    // 0x14147874c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3461;

    // 0x141478762: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2792;

    // 0x141478766: add r11, rsi
    r11 = t57;

    // 0x141478773: mov r8, qword ptr [rbp - 0x48]
    r8 = v4314;

    // 0x14147877a: mov r9, rcx
    r9 = v5254;

    // 0x14147877d: mov rdi, rsi
    rdi = v5240;

    // 0x141478780: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2927;

    // 0x14147878e: mov rbx, r9
    rbx = v5261;

    // 0x14147879c: sub rax, r10
    rax = t58;

    // 0x14147879f: sub rax, qword ptr [rbp - 8]
    rax = t59;

    // 0x1414787a3: sub rax, r13
    rax = v5317;

    // 0x1414787a6: sub rax, r14
    rax = t60;

    // 0x1414787b3: add r9, rax
    r9 = t61;

    // 0x1414787b6: mov rsi, r11
    rsi = v5242;

    // 0x1414787b9: add rsi, r14
    rsi = t62;

    // 0x1414787bc: mov r11, r12
    r11 = v5118;

    // 0x1414787cd: add rsi, rax
    rsi = t63;

    // 0x1414787d0: add rsi, r9
    rsi = v5369;

    // 0x1414787d7: mov r9, qword ptr [rbp - 0x38]
    r9 = v2959;

    // 0x1414787db: mov rax, qword ptr [rbp - 0x18]
    rax = v2805;

    // 0x1414787df: sub r9, rax
    r9 = t64;

    // 0x1414787e2: imul r9, r15
    r9 = v5400;

    // 0x1414787e6: add r9, rax
    r9 = t65;

    // 0x1414787e9: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2835;

    // 0x14147881a: add rcx, qword ptr [rbp - 0x58]
    rcx = t66;

    // 0x14147881e: mov rax, qword ptr [rbp - 0x78]
    rax = v4121;

    // 0x141478822: imul r13, rax
    r13 = v5475;

    // 0x141478826: sub rcx, r13
    rcx = t67;

    // 0x141478833: add r10, rcx
    r10 = t68;

    // 0x141478836: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4176;

    // 0x14147883a: imul r10, rbx
    r10 = t69;

    // 0x14147883e: or rbx, rax
    rbx = t70;

    // 0x141478858: imul r9, rbx
    r9 = t71;

    // 0x14147885c: mov rax, rdx
    rax = v5265;

    // 0x14147885f: add r9, rdx
    r9 = t72;

    // 0x141478862: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2818;

    // 0x141478866: sub rax, rdx
    rax = t73;

    // 0x141478869: add rax, rcx
    rax = t74;

    // 0x141478876: add rcx, rax
    rcx = t75;

    // 0x141478879: mov r14, r15
    r14 = v5127;

    // 0x14147887c: imul rcx, r15
    rcx = v5573;

    // 0x141478880: add rcx, rdx
    rcx = t76;

    // 0x141478895: mov r15, r8
    r15 = v5252;

    // 0x141478898: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2944;

    // 0x14147889f: sub rax, rdx
    rax = t77;

    // 0x1414788ac: add rcx, rax
    rcx = t78;

    // 0x1414788af: imul rcx, r14
    rcx = v5629;

    // 0x1414788b3: add rcx, rdx
    rcx = t79;

    // 0x1414788be: mov rax, qword ptr [rbp - 0x20]
    rax = v5148;

    // 0x1414788ca: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2959;

    // 0x1414788ce: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3593;

    // 0x1414788d5: sub rcx, rdx
    rcx = v5673;

    // 0x1414788d8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4537;

    // 0x1414788dc: mov rax, rsi
    rax = v5685;

    // 0x1414788e3: or rax, r11
    rax = v5689;

    // 0x1414788e6: or rax, rbx
    rax = t80;

    // 0x1414788e9: mov r8, qword ptr [rbp - 0x50]
    r8 = v4701;

    // 0x1414788ed: or rax, r8
    rax = v5703;

    // 0x1414788f0: imul rax, rcx
    rax = t81;

    // 0x1414788f4: add rax, rdx
    rax = v5719;

    // 0x1414788ff: mov rax, qword ptr [rbp - 0xb8]
    rax = v2820;

    // 0x141478906: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2972;

    // 0x14147890d: sub rax, rcx
    rax = t82;

    // 0x141478910: imul rax, r14
    rax = v5746;

    // 0x141478914: add rax, rcx
    rax = t83;

    // 0x14147892c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5209;

    // 0x141478930: sub rax, rdx
    rax = v5779;

    // 0x141478940: imul rcx, rbx
    rcx = t84;

    // 0x141478944: sub rdi, rdx
    rdi = v5263;

    // 0x141478947: lea rax, [rcx + rdx]
    rax = v5806;

    // 0x14147894b: sub rdi, rcx
    rdi = t85;

    // 0x141478958: add rcx, rdi
    rcx = t86;

    // 0x14147895b: add rdi, qword ptr [rbp - 0x60]
    rdi = t87;

    // 0x14147895f: imul rcx, rsi
    rcx = v5830;

    // 0x141478963: add rax, rcx
    rax = t88;

    // 0x141478966: sub rdi, rcx
    rdi = t89;

    // 0x141478973: add rcx, rdi
    rcx = t90;

    // 0x14147897a: add rcx, rax
    rcx = v5850;

    // 0x141478987: sub rax, rcx
    rax = t91;

    // 0x14147898e: add rax, rcx
    rax = v5880;

    // 0x141478999: mov rax, qword ptr [rbp - 0x28]
    rax = v5290;

    // 0x1414789a0: sub rax, r10
    rax = t92;

    // 0x1414789a3: mov rcx, rax
    rcx = v5931;

    // 0x1414789b0: add rax, rcx
    rax = t93;

    // 0x1414789b7: add r13, r10
    r13 = t94;

    // 0x1414789c4: add rcx, r13
    rcx = t95;

    // 0x1414789cb: add rcx, rax
    rcx = v5969;

    // 0x1414789d6: mov rax, qword ptr [rbp - 0x18]
    rax = v5446;

    // 0x1414789da: add rax, qword ptr [rbp - 0x88]
    rax = v6000;

    // 0x1414789e9: or r8, rsi
    r8 = v5685;

    // 0x1414789fd: imul rdx, rbx
    rdx = t96;

    // 0x141478a0b: add rax, rdx
    rax = t97;

    // 0x141478a0e: add rax, 0x7681b
    rax = t98;

    // 0x141478a14: imul rax, r8
    rax = v6052;

    // 0x141478a18: sub rdx, rax
    rdx = t99;

    // 0x141478a25: add rcx, rdx
    rcx = t100;

    // 0x141478a28: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6074;

    // 0x141478a2d: sub rdx, rcx
    rdx = t101;

    // 0x141478a30: mov rsi, rdx
    rsi = v6086;

    // 0x141478a3d: add rdx, rsi
    rdx = t102;

    // 0x141478a44: add r9, rax
    r9 = t103;

    // 0x141478a47: add r9, rcx
    r9 = t104;

    // 0x141478a4a: add r9, rdx
    r9 = v6118;

    // 0x141478a57: add rax, r9
    rax = t105;

    // 0x141478a5a: add rax, qword ptr [rbp - 8]
    rax = t106;

    // 0x141478a65: pop rbp
    rbp = v2057;

    // 0x140428986: mov rsp, r12
    rsp = v5420;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5412;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5587;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v5641;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5660;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v5723;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5758;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v6208;

    // 0x1401c07ec: mov rsi, r8
    rsi = v6184;

    // 0x1401c07f4: mov r15, rcx
    r15 = v6178;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2908;

    // 0x1401c0824: mov r8, rbx
    r8 = v6379;

    // 0x1401c082b: mov r13, r8
    r13 = v6389;

    // 0x1401c0832: mov rcx, r8
    rcx = v6389;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = 0xb2d05e00;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v6471;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v6506;

    // 0x14014ff78: mov rsi, r8
    rsi = v6543;

    // 0x14014ff7b: mov rax, rcx
    rax = v6522;

    // 0x14014ff88: mov r10, rsi
    r10 = v6613;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6621;

    // 0x14014ff96: mov rcx, r10
    rcx = v6621;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6489;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v6515;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v6677;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v6740;

    // 0x140097d94: mov rax, rcx
    rax = v6717;

    // 0x140097da1: mov r10, rcx
    r10 = v6717;

    // 0x140097da8: mov rsi, r10
    rsi = v6798;

    // 0x140097daf: mov rcx, r10
    rcx = v6798;

    // 0x140097db6: shr rsi, cl
    rsi = v6804;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v6853;

    // 0x140097e1c: mov rax, r10
    rax = v6890;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t107;
    *(uint8_t*)0x7fff001fee4e = t108;
    *(uint8_t*)0x7fff001fee4d = t109;
    *(uint8_t*)0x7fff001fee4c = t110;
    *(uint8_t*)0x7fff001fee4b = t111;
    *(uint8_t*)0x7fff001fee4a = t112;
    *(uint8_t*)0x7fff001fee49 = t113;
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
    *(uint8_t*)0x7fff001fee77 = t114;
    *(uint8_t*)0x7fff001fee76 = t115;
    *(uint8_t*)0x7fff001fee75 = t116;
    *(uint8_t*)0x7fff001fee74 = t117;
    *(uint8_t*)0x7fff001fee73 = t118;
    *(uint8_t*)0x7fff001fee72 = t119;
    *(uint8_t*)0x7fff001fee71 = t120;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t121;
    *(uint8_t*)0x7fff001fee96 = t122;
    *(uint8_t*)0x7fff001fee95 = t123;
    *(uint8_t*)0x7fff001fee94 = t124;
    *(uint8_t*)0x7fff001fee93 = t125;
    *(uint8_t*)0x7fff001fee92 = t126;
    *(uint8_t*)0x7fff001fee91 = t127;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t128;
    *(uint8_t*)0x7fff001feece = t129;
    *(uint8_t*)0x7fff001feecd = t130;
    *(uint8_t*)0x7fff001feecc = t131;
    *(uint8_t*)0x7fff001feecb = t132;
    *(uint8_t*)0x7fff001feeca = t133;
    *(uint8_t*)0x7fff001feec9 = t134;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t135;
    *(uint8_t*)0x7fff001fee26 = t136;
    *(uint8_t*)0x7fff001fee25 = t137;
    *(uint8_t*)0x7fff001fee24 = t138;
    *(uint8_t*)0x7fff001fee23 = t139;
    *(uint8_t*)0x7fff001fee22 = t140;
    *(uint8_t*)0x7fff001fee21 = t141;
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
    *(uint8_t*)0x7fff001fef2f = t142;
    *(uint8_t*)0x7fff001fef2e = t143;
    *(uint8_t*)0x7fff001fef2d = t144;
    *(uint8_t*)0x7fff001fef2c = t145;
    *(uint8_t*)0x7fff001fef2b = t146;
    *(uint8_t*)0x7fff001fef2a = t147;
    *(uint8_t*)0x7fff001fef29 = t148;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t149;
    *(uint8_t*)0x7fff001fef3e = t150;
    *(uint8_t*)0x7fff001fef3d = t151;
    *(uint8_t*)0x7fff001fef3c = t152;
    *(uint8_t*)0x7fff001fef3b = t153;
    *(uint8_t*)0x7fff001fef3a = t154;
    *(uint8_t*)0x7fff001fef39 = t155;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t156;
    *(uint8_t*)0x7fff001fef46 = t157;
    *(uint8_t*)0x7fff001fef45 = t158;
    *(uint8_t*)0x7fff001fef44 = t159;
    *(uint8_t*)0x7fff001fef43 = t160;
    *(uint8_t*)0x7fff001fef42 = t161;
    *(uint8_t*)0x7fff001fef41 = t162;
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
    *(uint8_t*)0x7fff001fef67 = t163;
    *(uint8_t*)0x7fff001fef66 = t164;
    *(uint8_t*)0x7fff001fef65 = t165;
    *(uint8_t*)0x7fff001fef64 = t166;
    *(uint8_t*)0x7fff001fef63 = t167;
    *(uint8_t*)0x7fff001fef62 = t168;
    *(uint8_t*)0x7fff001fef61 = t169;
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
    *(uint8_t*)0x7fff001fef97 = t170;
    *(uint8_t*)0x7fff001fef96 = t171;
    *(uint8_t*)0x7fff001fef95 = t172;
    *(uint8_t*)0x7fff001fef94 = t173;
    *(uint8_t*)0x7fff001fef93 = t174;
    *(uint8_t*)0x7fff001fef92 = t175;
    *(uint8_t*)0x7fff001fef91 = t176;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t177;
    *(uint8_t*)0x7fff001fef9e = t178;
    *(uint8_t*)0x7fff001fef9d = t179;
    *(uint8_t*)0x7fff001fef9c = t180;
    *(uint8_t*)0x7fff001fef9b = t181;
    *(uint8_t*)0x7fff001fef9a = t182;
    *(uint8_t*)0x7fff001fef99 = t183;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t184;
    *(uint8_t*)0x7fff001fefb6 = t185;
    *(uint8_t*)0x7fff001fefb5 = t186;
    *(uint8_t*)0x7fff001fefb4 = t187;
    *(uint8_t*)0x7fff001fefb3 = t188;
    *(uint8_t*)0x7fff001fefb2 = t189;
    *(uint8_t*)0x7fff001fefb1 = t190;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ab45f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425fefd0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425fefe1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141477f06: push rbp
    *(uint8_t*)0x7fff001fee37 = t163;
    *(uint8_t*)0x7fff001fee36 = t164;
    *(uint8_t*)0x7fff001fee35 = t165;
    *(uint8_t*)0x7fff001fee34 = t166;
    *(uint8_t*)0x7fff001fee33 = t167;
    *(uint8_t*)0x7fff001fee32 = t168;
    *(uint8_t*)0x7fff001fee31 = t169;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141477f15: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x141477f1e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t191;
    *(uint8_t*)0x7fff001fee1e = t192;
    *(uint8_t*)0x7fff001fee1d = t193;
    *(uint8_t*)0x7fff001fee1c = t194;
    *(uint8_t*)0x7fff001fee1b = t195;
    *(uint8_t*)0x7fff001fee1a = t196;
    *(uint8_t*)0x7fff001fee19 = t197;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x141477f2f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t198;
    *(uint8_t*)0x7fff001fed7e = t199;
    *(uint8_t*)0x7fff001fed7d = t200;
    *(uint8_t*)0x7fff001fed7c = t201;
    *(uint8_t*)0x7fff001fed7b = t202;
    *(uint8_t*)0x7fff001fed7a = t203;
    *(uint8_t*)0x7fff001fed79 = t204;
    *(uint64_t*)0x7fff001fed78 = v2820;

    // 0x141477f56: cmp r10, rax
    *(bytes<0>*)<sym> = 0x105e4bce85bf00da;

    // 0x141477fa1: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2835;

    // 0x141477faf: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2927;

    // 0x141477fc1: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t205;
    *(uint8_t*)0x7fff001fed8e = t206;
    *(uint8_t*)0x7fff001fed8d = t207;
    *(uint8_t*)0x7fff001fed8c = t208;
    *(uint8_t*)0x7fff001fed8b = t209;
    *(uint8_t*)0x7fff001fed8a = t210;
    *(uint8_t*)0x7fff001fed89 = t211;
    *(uint64_t*)0x7fff001fed88 = v2944;

    // 0x141477fd6: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t212;
    *(uint8_t*)0x7fff001fedfe = t213;
    *(uint8_t*)0x7fff001fedfd = t214;
    *(uint8_t*)0x7fff001fedfc = t215;
    *(uint8_t*)0x7fff001fedfb = t216;
    *(uint8_t*)0x7fff001fedfa = t217;
    *(uint8_t*)0x7fff001fedf9 = t218;
    *(uint64_t*)0x7fff001fedf8 = v2959;

    // 0x141477fe1: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t219;
    *(uint8_t*)0x7fff001fed86 = t220;
    *(uint8_t*)0x7fff001fed85 = t221;
    *(uint8_t*)0x7fff001fed84 = t222;
    *(uint8_t*)0x7fff001fed83 = t223;
    *(uint8_t*)0x7fff001fed82 = t224;
    *(uint8_t*)0x7fff001fed81 = t225;
    *(uint64_t*)0x7fff001fed80 = v2972;

    // 0x141477fe8: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v2908;

    // 0x141478027: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3034;

    // 0x14147802b: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3034;

    // 0x141478050: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3034;

    // 0x141478084: mov dword ptr [rax + rdx], esi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x4;
    *(uint8_t*)0x7fff001ff021 = 0x93;
    *(uint8_t*)0x7fff001ff020 = 0xe0;
    *(uint32_t*)0x7fff001ff020 = 0x493e0;

    // 0x1414780a0: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x61aee045eb591abc;

    // 0x141478138: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v3346;

    // 0x14147819e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3461;

    // 0x141478256: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3593;

    // 0x1414782ce: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3d85c268abd8e8a7;

    // 0x141478393: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t226;
    *(uint8_t*)0x7fff001fedb6 = t227;
    *(uint8_t*)0x7fff001fedb5 = t228;
    *(uint8_t*)0x7fff001fedb4 = t229;
    *(uint8_t*)0x7fff001fedb3 = t230;
    *(uint8_t*)0x7fff001fedb2 = t231;
    *(uint8_t*)0x7fff001fedb1 = t232;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x1414783d2: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4121;

    // 0x1414783e0: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3845;

    // 0x1414783f9: and ecx, eax
    *(bytes<0>*)<sym> = t233;

    // 0x1414783fe: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t234;
    *(uint8_t*)0x7fff001fedc6 = t235;
    *(uint8_t*)0x7fff001fedc5 = t236;
    *(uint8_t*)0x7fff001fedc4 = t237;
    *(uint8_t*)0x7fff001fedc3 = t238;
    *(uint8_t*)0x7fff001fedc2 = t239;
    *(uint8_t*)0x7fff001fedc1 = t240;
    *(uint64_t*)0x7fff001fedc0 = v4176;

    // 0x141478431: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t241;
    *(uint8_t*)0x7fff001fedde = t242;
    *(uint8_t*)0x7fff001feddd = t243;
    *(uint8_t*)0x7fff001feddc = t244;
    *(uint8_t*)0x7fff001feddb = t245;
    *(uint8_t*)0x7fff001fedda = t246;
    *(uint8_t*)0x7fff001fedd9 = t247;
    *(uint64_t*)0x7fff001fedd8 = v4247;

    // 0x14147845b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3251adfead663870;

    // 0x141478517: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xef;
    *(uint8_t*)0x7fff001fedee = 0x6d;
    *(uint8_t*)0x7fff001feded = 0x3;
    *(uint8_t*)0x7fff001fedec = 0x45;
    *(uint8_t*)0x7fff001fedeb = 0x97;
    *(uint8_t*)0x7fff001fedea = 0xed;
    *(uint8_t*)0x7fff001fede9 = 0x79;
    *(uint64_t*)0x7fff001fede8 = v4314;

    // 0x141478521: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4537;

    // 0x14147857b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe5efd0e87b6d9da0;

    // 0x1414785b3: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4701;

    // 0x1414785c1: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x61;
    *(uint8_t*)0x7fff001fedd6 = 0x26;
    *(uint8_t*)0x7fff001fedd5 = 0xa0;
    *(uint8_t*)0x7fff001fedd4 = 0x5b;
    *(uint8_t*)0x7fff001fedd3 = 0xcd;
    *(uint8_t*)0x7fff001fedd2 = 0xa7;
    *(uint8_t*)0x7fff001fedd1 = 0x64;
    *(uint64_t*)0x7fff001fedd0 = v4732;

    // 0x1414785ce: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t248;
    *(uint8_t*)0x7fff001fee2e = t249;
    *(uint8_t*)0x7fff001fee2d = t250;
    *(uint8_t*)0x7fff001fee2c = t251;
    *(uint8_t*)0x7fff001fee2b = t252;
    *(uint8_t*)0x7fff001fee2a = t253;
    *(uint8_t*)0x7fff001fee29 = t254;
    *(uint64_t*)0x7fff001fee28 = v4560;

    // 0x1414786af: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5009;

    // 0x1414786f5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7e9fe8d3438eace0;

    // 0x14147871c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5148;

    // 0x141478754: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5209;

    // 0x141478791: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x38;
    *(uint8_t*)0x7fff001fedf6 = 0x73;
    *(uint8_t*)0x7fff001fedf5 = 0xe2;
    *(uint8_t*)0x7fff001fedf4 = 0x23;
    *(uint8_t*)0x7fff001fedf3 = 0xea;
    *(uint8_t*)0x7fff001fedf2 = 0xa8;
    *(uint8_t*)0x7fff001fedf1 = 0x29;
    *(uint64_t*)0x7fff001fedf0 = v5261;

    // 0x141478798: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0xf4;
    *(uint8_t*)0x7fff001fee0e = 0xaa;
    *(uint8_t*)0x7fff001fee0d = 0xf3;
    *(uint8_t*)0x7fff001fee0c = 0xfa;
    *(uint8_t*)0x7fff001fee0b = 0xa2;
    *(uint8_t*)0x7fff001fee0a = 0xbd;
    *(uint8_t*)0x7fff001fee09 = 0xc0;
    *(uint64_t*)0x7fff001fee08 = v5290;

    // 0x1414787d3: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t255;
    *(uint8_t*)0x7fff001fee2e = t256;
    *(uint8_t*)0x7fff001fee2d = t257;
    *(uint8_t*)0x7fff001fee2c = t258;
    *(uint8_t*)0x7fff001fee2b = t259;
    *(uint8_t*)0x7fff001fee2a = t260;
    *(uint8_t*)0x7fff001fee29 = t261;
    *(uint64_t*)0x7fff001fee28 = v5377;

    // 0x1414787f0: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t255;
    *(uint8_t*)0x7fff001fee46 = t256;
    *(uint8_t*)0x7fff001fee45 = t257;
    *(uint8_t*)0x7fff001fee44 = t258;
    *(uint8_t*)0x7fff001fee43 = t259;
    *(uint8_t*)0x7fff001fee42 = t260;
    *(uint8_t*)0x7fff001fee41 = t261;
    *(uint64_t*)0x7fff001fee40 = v5377;

    // 0x1414787f4: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t262;
    *(uint8_t*)0x7fff001fee4e = t263;
    *(uint8_t*)0x7fff001fee4d = t264;
    *(uint8_t*)0x7fff001fee4c = t265;
    *(uint8_t*)0x7fff001fee4b = t266;
    *(uint8_t*)0x7fff001fee4a = t267;
    *(uint8_t*)0x7fff001fee49 = t268;
    *(uint64_t*)0x7fff001fee48 = v5412;

    // 0x141478806: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x47;
    *(uint8_t*)0x7fff001fee19 = 0x6;
    *(uint64_t*)0x7fff001fee18 = v5446;

    // 0x141478883: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t269;
    *(uint8_t*)0x7fff001fee76 = t270;
    *(uint8_t*)0x7fff001fee75 = t271;
    *(uint8_t*)0x7fff001fee74 = t272;
    *(uint8_t*)0x7fff001fee73 = t273;
    *(uint8_t*)0x7fff001fee72 = t274;
    *(uint8_t*)0x7fff001fee71 = t275;
    *(uint64_t*)0x7fff001fee70 = v5587;

    // 0x1414788b6: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t276;
    *(uint8_t*)0x7fff001fef2e = t277;
    *(uint8_t*)0x7fff001fef2d = t278;
    *(uint8_t*)0x7fff001fef2c = t279;
    *(uint8_t*)0x7fff001fef2b = t280;
    *(uint8_t*)0x7fff001fef2a = t281;
    *(uint8_t*)0x7fff001fef29 = t282;
    *(uint64_t*)0x7fff001fef28 = v5641;

    // 0x1414788c2: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5660;

    // 0x1414788f7: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
    *(uint64_t*)0x7fff001fef98 = v5723;

    // 0x141478917: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
    *(uint64_t*)0x7fff001fefb0 = v5758;

    // 0x141478991: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t297;
    *(uint8_t*)0x7fff001fefde = t298;
    *(uint8_t*)0x7fff001fefdd = t299;
    *(uint8_t*)0x7fff001fefdc = t300;
    *(uint8_t*)0x7fff001fefdb = t301;
    *(uint8_t*)0x7fff001fefda = t302;
    *(uint8_t*)0x7fff001fefd9 = t303;
    *(uint64_t*)0x7fff001fefd8 = v5902;

    // 0x1414789ce: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t304;
    *(uint8_t*)0x7fff001fefe6 = t305;
    *(uint8_t*)0x7fff001fefe5 = t306;
    *(uint8_t*)0x7fff001fefe4 = t307;
    *(uint8_t*)0x7fff001fefe3 = t308;
    *(uint8_t*)0x7fff001fefe2 = t309;
    *(uint8_t*)0x7fff001fefe1 = t310;
    *(uint64_t*)0x7fff001fefe0 = v5981;

    // 0x1414789e1: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6002;

    // 0x140428989: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x14042898e;

    // 0x140428996: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x14042899a;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t311;
    *(uint8_t*)0x7fff001feff6 = t312;
    *(uint8_t*)0x7fff001feff5 = t313;
    *(uint8_t*)0x7fff001feff4 = t314;
    *(uint8_t*)0x7fff001feff3 = t315;
    *(uint8_t*)0x7fff001feff2 = t316;
    *(uint8_t*)0x7fff001feff1 = t317;
    *(uint64_t*)0x7fff001feff0 = v6214;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t318;
    *(uint8_t*)0x7fff001fefee = t319;
    *(uint8_t*)0x7fff001fefed = t320;
    *(uint8_t*)0x7fff001fefec = t321;
    *(uint8_t*)0x7fff001fefeb = t322;
    *(uint8_t*)0x7fff001fefea = t323;
    *(uint8_t*)0x7fff001fefe9 = t324;
    *(uint64_t*)0x7fff001fefe8 = v6190;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t325;
    *(uint8_t*)0x7fff001fefe6 = t326;
    *(uint8_t*)0x7fff001fefe5 = t327;
    *(uint8_t*)0x7fff001fefe4 = t328;
    *(uint8_t*)0x7fff001fefe3 = t329;
    *(uint8_t*)0x7fff001fefe2 = t330;
    *(uint8_t*)0x7fff001fefe1 = t331;
    *(uint64_t*)0x7fff001fefe0 = v6212;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6188;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t332;
    *(uint8_t*)0x7fff001fefd6 = t333;
    *(uint8_t*)0x7fff001fefd5 = t334;
    *(uint8_t*)0x7fff001fefd4 = t335;
    *(uint8_t*)0x7fff001fefd3 = t336;
    *(uint8_t*)0x7fff001fefd2 = t337;
    *(uint8_t*)0x7fff001fefd1 = t338;
    *(uint64_t*)0x7fff001fefd0 = v6198;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t339;
    *(uint8_t*)0x7fff001fefce = t340;
    *(uint8_t*)0x7fff001fefcd = t341;
    *(uint8_t*)0x7fff001fefcc = t342;
    *(uint8_t*)0x7fff001fefcb = t343;
    *(uint8_t*)0x7fff001fefca = t344;
    *(uint8_t*)0x7fff001fefc9 = t345;
    *(uint64_t*)0x7fff001fefc8 = v6230;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t346;
    *(uint8_t*)0x7fff001fefc6 = t347;
    *(uint8_t*)0x7fff001fefc5 = t348;
    *(uint8_t*)0x7fff001fefc4 = t349;
    *(uint8_t*)0x7fff001fefc3 = t350;
    *(uint8_t*)0x7fff001fefc2 = t351;
    *(uint8_t*)0x7fff001fefc1 = t352;
    *(uint64_t*)0x7fff001fefc0 = v6220;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t353;
    *(uint8_t*)0x7fff001fefbe = t354;
    *(uint8_t*)0x7fff001fefbd = t355;
    *(uint8_t*)0x7fff001fefbc = t356;
    *(uint8_t*)0x7fff001fefbb = t357;
    *(uint8_t*)0x7fff001fefba = t358;
    *(uint8_t*)0x7fff001fefb9 = t359;
    *(uint64_t*)0x7fff001fefb8 = v6228;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t360;
    *(uint8_t*)0x7fff001fef16 = t361;
    *(uint8_t*)0x7fff001fef15 = t362;
    *(uint8_t*)0x7fff001fef14 = t363;
    *(uint8_t*)0x7fff001fef13 = t364;
    *(uint8_t*)0x7fff001fef12 = t365;
    *(uint8_t*)0x7fff001fef11 = t366;
    *(uint64_t*)0x7fff001fef10 = v6234;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0xb2;
    *(uint8_t*)0x7fff001feed2 = 0xd0;
    *(uint8_t*)0x7fff001feed1 = 0x5e;
    *(uint64_t*)0x7fff001feed0 = v6451;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t367;
    *(uint8_t*)0x7fff001feece = t368;
    *(uint8_t*)0x7fff001feecd = t369;
    *(uint8_t*)0x7fff001feecc = t370;
    *(uint8_t*)0x7fff001feecb = t371;
    *(uint8_t*)0x7fff001feeca = t372;
    *(uint8_t*)0x7fff001feec9 = t373;
    *(uint64_t*)0x7fff001feec8 = v6362;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t374;
    *(uint8_t*)0x7fff001feec6 = t375;
    *(uint8_t*)0x7fff001feec5 = t376;
    *(uint8_t*)0x7fff001feec4 = t377;
    *(uint8_t*)0x7fff001feec3 = t378;
    *(uint8_t*)0x7fff001feec2 = t379;
    *(uint8_t*)0x7fff001feec1 = t380;
    *(uint64_t*)0x7fff001feec0 = v6360;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v6379;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v6613;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6650;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v6663;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
