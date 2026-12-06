# Devirtualized pseudocode — chain driver_14046a5fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046a5fe` |
| seed | `0x2c82d9c7ff51ca1` |
| insns_emulated | `3551` |
| expected_insns | `848` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb7c7aa88048896e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 831 |
| raw mem_writes | 6321 |
| stmts after lifting | 2008 |
| constant-only writes before fold | 1205 |
| constant-only writes after fold  | 1205 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 616 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x86f0c741f7d68961
   rdx = 0xb7c7aa8804888278
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xb7c7aa88048896e6
```

## CSE common sub-expressions

```
    t1 = (v3252 ^ v2055)
    t2 = concat(extract<63:8>(v3260), v2479)
    t3 = (v3375 + v3852)
    t4 = (v4731 ^ v4729)
    t5 = (v4733 * v4729)
    t6 = (v4744 >> 0x3c)
    t7 = (v4753 >> 0x20)
    t8 = (v4755 >> (zext<64>(extract<7:0>(v4746)) & 0x3f))
    t9 = (v4771 ^ v4769)
   t10 = (v4773 * v4769)
   t11 = (v4784 >> 0x3c)
   t12 = (v4793 >> 0x20)
   t13 = (v4795 >> (zext<64>(extract<7:0>(v4786)) & 0x3f))
   t14 = (v4762 ^ v4740)
   t15 = (v4809 * v4729)
   t16 = (v4802 ^ v4780)
   t17 = (v4820 * v4769)
   t18 = (v4816 ^ v4827)
   t19 = (v4838 ^ v4831)
   t20 = (v4849 ^ v4847)
   t21 = (v4851 * v4847)
   t22 = (v4862 >> 0x3c)
   t23 = (v4871 >> 0x20)
   t24 = (v4873 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
   t25 = (v4880 ^ v4858)
   t26 = (v4887 * v4847)
   t27 = (v4894 ^ v4827)
   t28 = (v4905 ^ v4898)
   t29 = (v4916 ^ v4914)
   t30 = (v4918 * v4914)
   t31 = (v4929 >> 0x3c)
   t32 = (v4938 >> 0x20)
   t33 = (v4940 >> (zext<64>(extract<7:0>(v4931)) & 0x3f))
   t34 = (v4907 | v4840)
   t35 = (v4947 ^ v4925)
   t36 = (v4961 * v4914)
   t37 = (v4968 ^ v4827)
   t38 = (v4979 ^ v4972)
   t39 = (v4981 | v4954)
   t40 = concat(0x0, ((v5033 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5039)
   t42 = (v3306 ^ v5060)
   t43 = (v5062 * v5060)
   t44 = (v5073 >> 0x3c)
   t45 = (v5082 >> 0x20)
   t46 = (v5084 >> (zext<64>(extract<7:0>(v5075)) & 0x3f))
   t47 = (v5091 ^ v5069)
   t48 = (v5098 * v5060)
   t49 = (v5105 ^ v4827)
   t50 = (v5109 - v4999)
   t51 = (v5116 - v5024)
   t52 = (v5132 + v5124)
   t53 = (v5134 * v5047)
   t54 = (v5024 + v5142)
   t55 = (v4999 + v5146)
   t56 = (v5156 - v5148)
   t57 = (v5584 - v5142)
   t58 = (v5608 + v5600)
   t59 = (v5618 + v5146)
   t60 = (v5642 + v5634)
   t61 = (v5688 - v5690)
   t62 = (v5750 - v5742)
   t63 = (v5736 - v5764)
   t64 = (v5780 - v5742)
   t65 = (v5742 + v5760)
   t66 = (v5782 - v5760)
   t67 = (v5800 * v5040)
   t68 = (v5790 + v5802)
   t69 = (v5792 - v5802)
   t70 = (v6290 | v5040)
   t71 = (v6313 - v6259)
   t72 = (v6315 * v6306)
   t73 = (v6259 + v6323)
   t74 = (v6329 - v6323)
   t75 = (v6396 + v6386)
   t76 = (v6493 | v6500)
   t77 = (v6516 * v6388)
   t78 = (v6554 - v6552)
   t79 = (v6650 * v6624)
   t80 = (v6680 | v6500)
   t81 = (v6696 * (v3360 + v6396))
   t82 = (v6703 + v6711)
   t83 = (v6750 - v6437)
   t84 = (v6758 * v6500)
   t85 = (v6770 - v6437)
   t86 = (v6778 - v6766)
   t87 = (v6798 + v6794)
   t88 = (v6812 + v6437)
   t89 = (v6820 + v6796)
   t90 = (v6948 * v6500)
   t91 = (v6938 - v6956)
   t92 = (v6968 + v6960)
   t93 = (v6990 + v6982)
   t94 = (v7020 + v6956)
   t95 = (v7052 + v7044)
   t96 = (v7054 + v5667)
   t97 = (v7212 * v7210)
   t98 = (v7218 >> 0x20)
   t99 = (v7227 >> 0x3c)
  t100 = (v7220 >> (zext<64>(extract<7:0>(v7229)) & 0x3f))
  t101 = (v7236 ^ v7214)
  t102 = (v7243 * v7210)
  t103 = (v7250 ^ v7208)
  t104 = concat(extract<63:8>(v7148), 0x0)
  t105 = (v7265 * v7254)
  t106 = (v7271 ^ v7208)
  t107 = (v7273 ^ v7267)
  t108 = (v7287 * v7254)
  t109 = (v7293 - v7289)
  t110 = extract<63:56>(v2048)
  t111 = extract<55:48>(v2048)
  t112 = extract<47:40>(v2048)
  t113 = extract<39:32>(v2048)
  t114 = extract<31:24>(v2048)
  t115 = extract<23:16>(v2048)
  t116 = extract<15:8>(v2048)
  t117 = extract<63:56>(v2050)
  t118 = extract<55:48>(v2050)
  t119 = extract<47:40>(v2050)
  t120 = extract<39:32>(v2050)
  t121 = extract<31:24>(v2050)
  t122 = extract<23:16>(v2050)
  t123 = extract<15:8>(v2050)
  t124 = extract<63:56>(v2054)
  t125 = extract<55:48>(v2054)
  t126 = extract<47:40>(v2054)
  t127 = extract<39:32>(v2054)
  t128 = extract<31:24>(v2054)
  t129 = extract<23:16>(v2054)
  t130 = extract<15:8>(v2054)
  t131 = extract<63:56>(v2058)
  t132 = extract<55:48>(v2058)
  t133 = extract<47:40>(v2058)
  t134 = extract<39:32>(v2058)
  t135 = extract<31:24>(v2058)
  t136 = extract<23:16>(v2058)
  t137 = extract<15:8>(v2058)
  t138 = extract<63:56>(v2056)
  t139 = extract<55:48>(v2056)
  t140 = extract<47:40>(v2056)
  t141 = extract<39:32>(v2056)
  t142 = extract<31:24>(v2056)
  t143 = extract<23:16>(v2056)
  t144 = extract<15:8>(v2056)
  t145 = extract<63:56>(v2051)
  t146 = extract<55:48>(v2051)
  t147 = extract<47:40>(v2051)
  t148 = extract<39:32>(v2051)
  t149 = extract<31:24>(v2051)
  t150 = extract<23:16>(v2051)
  t151 = extract<15:8>(v2051)
  t152 = extract<63:56>(v2053)
  t153 = extract<55:48>(v2053)
  t154 = extract<47:40>(v2053)
  t155 = extract<39:32>(v2053)
  t156 = extract<31:24>(v2053)
  t157 = extract<23:16>(v2053)
  t158 = extract<15:8>(v2053)
  t159 = extract<63:56>(v2055)
  t160 = extract<55:48>(v2055)
  t161 = extract<47:40>(v2055)
  t162 = extract<39:32>(v2055)
  t163 = extract<31:24>(v2055)
  t164 = extract<23:16>(v2055)
  t165 = extract<15:8>(v2055)
  t166 = extract<63:56>(v2057)
  t167 = extract<55:48>(v2057)
  t168 = extract<47:40>(v2057)
  t169 = extract<39:32>(v2057)
  t170 = extract<31:24>(v2057)
  t171 = extract<23:16>(v2057)
  t172 = extract<15:8>(v2057)
  t173 = extract<63:56>(v2403)
  t174 = extract<55:48>(v2403)
  t175 = extract<47:40>(v2403)
  t176 = extract<39:32>(v2403)
  t177 = extract<31:24>(v2403)
  t178 = extract<23:16>(v2403)
  t179 = extract<15:8>(v2403)
  t180 = extract<63:56>(v2059)
  t181 = extract<55:48>(v2059)
  t182 = extract<47:40>(v2059)
  t183 = extract<39:32>(v2059)
  t184 = extract<31:24>(v2059)
  t185 = extract<23:16>(v2059)
  t186 = extract<15:8>(v2059)
  t187 = extract<63:56>(v2049)
  t188 = extract<55:48>(v2049)
  t189 = extract<47:40>(v2049)
  t190 = extract<39:32>(v2049)
  t191 = extract<31:24>(v2049)
  t192 = extract<23:16>(v2049)
  t193 = extract<15:8>(v2049)
  t194 = extract<63:56>(v3260)
  t195 = extract<55:48>(v3260)
  t196 = extract<47:40>(v3260)
  t197 = extract<39:32>(v3260)
  t198 = extract<31:24>(v3260)
  t199 = extract<23:16>(v3260)
  t200 = extract<15:8>(v3260)
  t201 = extract<63:56>(v3273)
  t202 = extract<55:48>(v3273)
  t203 = extract<47:40>(v3273)
  t204 = extract<39:32>(v3273)
  t205 = extract<31:24>(v3273)
  t206 = extract<23:16>(v3273)
  t207 = extract<15:8>(v3273)
  t208 = extract<63:56>(v3293)
  t209 = extract<55:48>(v3293)
  t210 = extract<47:40>(v3293)
  t211 = extract<39:32>(v3293)
  t212 = extract<31:24>(v3293)
  t213 = extract<23:16>(v3293)
  t214 = extract<15:8>(v3293)
  t215 = extract<63:56>(v3308)
  t216 = extract<55:48>(v3308)
  t217 = extract<47:40>(v3308)
  t218 = extract<39:32>(v3308)
  t219 = extract<31:24>(v3308)
  t220 = extract<23:16>(v3308)
  t221 = extract<15:8>(v3308)
  t222 = extract<63:56>(v3334)
  t223 = extract<55:48>(v3334)
  t224 = extract<47:40>(v3334)
  t225 = extract<39:32>(v3334)
  t226 = extract<31:24>(v3334)
  t227 = extract<23:16>(v3334)
  t228 = extract<15:8>(v3334)
  t229 = extract<63:56>(v3347)
  t230 = extract<55:48>(v3347)
  t231 = extract<47:40>(v3347)
  t232 = extract<39:32>(v3347)
  t233 = extract<31:24>(v3347)
  t234 = extract<23:16>(v3347)
  t235 = extract<15:8>(v3347)
  t236 = extract<63:56>(v3360)
  t237 = extract<55:48>(v3360)
  t238 = extract<47:40>(v3360)
  t239 = extract<39:32>(v3360)
  t240 = extract<31:24>(v3360)
  t241 = extract<23:16>(v3360)
  t242 = extract<15:8>(v3360)
  t243 = extract<63:56>(v3306)
  t244 = extract<55:48>(v3306)
  t245 = extract<47:40>(v3306)
  t246 = extract<39:32>(v3306)
  t247 = extract<31:24>(v3306)
  t248 = extract<23:16>(v3306)
  t249 = extract<15:8>(v3306)
  t250 = extract<63:56>(v3871)
  t251 = extract<55:48>(v3871)
  t252 = extract<47:40>(v3871)
  t253 = extract<39:32>(v3871)
  t254 = extract<31:24>(v3871)
  t255 = extract<23:16>(v3871)
  t256 = extract<15:8>(v3871)
  t257 = (extract<31:0>(v5037) & 0x1)
  t258 = extract<63:56>(v5040)
  t259 = extract<55:48>(v5040)
  t260 = extract<47:40>(v5040)
  t261 = extract<39:32>(v5040)
  t262 = extract<31:24>(v5039)
  t263 = extract<23:16>(v5039)
  t264 = extract<15:8>(v5039)
  t265 = extract<63:56>(v5667)
  t266 = extract<55:48>(v5667)
  t267 = extract<47:40>(v5667)
  t268 = extract<39:32>(v5667)
  t269 = extract<31:24>(v5667)
  t270 = extract<23:16>(v5667)
  t271 = extract<15:8>(v5667)
  t272 = extract<63:56>(v6204)
  t273 = extract<55:48>(v6204)
  t274 = extract<47:40>(v6204)
  t275 = extract<39:32>(v6204)
  t276 = extract<31:24>(v6204)
  t277 = extract<23:16>(v6204)
  t278 = extract<15:8>(v6204)
  t279 = extract<63:56>(v5844)
  t280 = extract<55:48>(v5844)
  t281 = extract<47:40>(v5844)
  t282 = extract<39:32>(v5844)
  t283 = extract<31:24>(v5844)
  t284 = extract<23:16>(v5844)
  t285 = extract<15:8>(v5844)
  t286 = extract<63:56>(v6359)
  t287 = extract<55:48>(v6359)
  t288 = extract<47:40>(v6359)
  t289 = extract<39:32>(v6359)
  t290 = extract<31:24>(v6359)
  t291 = extract<23:16>(v6359)
  t292 = extract<15:8>(v6359)
  t293 = extract<63:56>((v3360 + v6396))
  t294 = extract<55:48>((v3360 + v6396))
  t295 = extract<47:40>((v3360 + v6396))
  t296 = extract<39:32>((v3360 + v6396))
  t297 = extract<31:24>((v3360 + v6396))
  t298 = extract<23:16>((v3360 + v6396))
  t299 = extract<15:8>((v3360 + v6396))
  t300 = (v3360 + v6396)
  t301 = extract<63:56>(v6533)
  t302 = extract<55:48>(v6533)
  t303 = extract<47:40>(v6533)
  t304 = extract<39:32>(v6533)
  t305 = extract<31:24>(v6533)
  t306 = extract<23:16>(v6533)
  t307 = extract<15:8>(v6533)
  t308 = extract<63:56>(v6568)
  t309 = extract<55:48>(v6568)
  t310 = extract<47:40>(v6568)
  t311 = extract<39:32>(v6568)
  t312 = extract<31:24>(v6568)
  t313 = extract<23:16>(v6568)
  t314 = extract<15:8>(v6568)
  t315 = extract<63:56>(v6661)
  t316 = extract<55:48>(v6661)
  t317 = extract<47:40>(v6661)
  t318 = extract<39:32>(v6661)
  t319 = extract<31:24>(v6661)
  t320 = extract<23:16>(v6661)
  t321 = extract<15:8>(v6661)
  t322 = extract<63:56>(v6719)
  t323 = extract<55:48>(v6719)
  t324 = extract<47:40>(v6719)
  t325 = extract<39:32>(v6719)
  t326 = extract<31:24>(v6719)
  t327 = extract<23:16>(v6719)
  t328 = extract<15:8>(v6719)
  t329 = extract<63:56>(v6836)
  t330 = extract<55:48>(v6836)
  t331 = extract<47:40>(v6836)
  t332 = extract<39:32>(v6836)
  t333 = extract<31:24>(v6836)
  t334 = extract<23:16>(v6836)
  t335 = extract<15:8>(v6836)
  t336 = extract<63:56>(v7118)
  t337 = extract<55:48>(v7118)
  t338 = extract<47:40>(v7118)
  t339 = extract<39:32>(v7118)
  t340 = extract<31:24>(v7118)
  t341 = extract<23:16>(v7118)
  t342 = extract<15:8>(v7118)
  t343 = extract<63:56>(v7148)
  t344 = extract<55:48>(v7148)
  t345 = extract<47:40>(v7148)
  t346 = extract<39:32>(v7148)
  t347 = extract<31:24>(v7148)
  t348 = extract<23:16>(v7148)
  t349 = extract<15:8>(v7148)
  t350 = extract<7:0>(v7289)
  t351 = (0x2 * extract<7:0>(v7289))
  t352 = (0x3 * extract<7:0>(v7289))
  t353 = (0x4 * extract<7:0>(v7289))
  t354 = (0x5 * extract<7:0>(v7289))
  t355 = (0x6 * extract<7:0>(v7289))
  t356 = (0x7 * extract<7:0>(v7289))
  t357 = (0x8 * extract<7:0>(v7289))
  t358 = (0x9 * extract<7:0>(v7289))
  t359 = (0xa * extract<7:0>(v7289))
  t360 = (0xb * extract<7:0>(v7289))
  t361 = (0xc * extract<7:0>(v7289))
  t362 = (0xd * extract<7:0>(v7289))
  t363 = (0xe * extract<7:0>(v7289))
  t364 = (0xf * extract<7:0>(v7289))
  t365 = (0x10 * extract<7:0>(v7289))
  t366 = (0x11 * extract<7:0>(v7289))
  t367 = (0x12 * extract<7:0>(v7289))
  t368 = (0x13 * extract<7:0>(v7289))
  t369 = (0x14 * extract<7:0>(v7289))
  t370 = (0x15 * extract<7:0>(v7289))
  t371 = (0x16 * extract<7:0>(v7289))
  t372 = (0x17 * extract<7:0>(v7289))
  t373 = (0x18 * extract<7:0>(v7289))
  t374 = (0x19 * extract<7:0>(v7289))
  t375 = (0x1a * extract<7:0>(v7289))
  t376 = (0x1b * extract<7:0>(v7289))
  t377 = (0x1c * extract<7:0>(v7289))
  t378 = (0x1d * extract<7:0>(v7289))
  t379 = (0x1e * extract<7:0>(v7289))
  t380 = (0x1f * extract<7:0>(v7289))
  t381 = (0x20 * extract<7:0>(v7289))
  t382 = (0x21 * extract<7:0>(v7289))
  t383 = (0x22 * extract<7:0>(v7289))
  t384 = (0x23 * extract<7:0>(v7289))
  t385 = (0x24 * extract<7:0>(v7289))
  t386 = (0x25 * extract<7:0>(v7289))
  t387 = (0x26 * extract<7:0>(v7289))
  t388 = (0x27 * extract<7:0>(v7289))
  t389 = (0x28 * extract<7:0>(v7289))
  t390 = (0x29 * extract<7:0>(v7289))
  t391 = (0x2a * extract<7:0>(v7289))
  t392 = (0x2b * extract<7:0>(v7289))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412ecb84: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ad242a: mov rbp, rsp
    rbp = v2770;

    // 0x140ad2434: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140ad2440: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140ad2448: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140ad2462: mov r11, rdx
    r11 = v2826;

    // 0x140ad246c: mov rdx, rsi
    rdx = v2792;

    // 0x140ad2499: mov r9, rax
    r9 = v2805;

    // 0x140ad249c: xor r9, rdi
    r9 = v2869;

    // 0x140ad24a3: mov rcx, r9
    rcx = v2880;

    // 0x140ad24aa: mov rsi, r9
    rsi = v2880;

    // 0x140ad24c1: mov rbx, rax
    rbx = v2805;

    // 0x140ad24c4: xor rbx, r10
    rbx = v2916;

    // 0x140ad24cb: mov rcx, rbx
    rcx = v2927;

    // 0x140ad24d2: mov r9, rbx
    r9 = v2927;

    // 0x140ad24f4: mov rbx, rax
    rbx = v2805;

    // 0x140ad24f7: xor rbx, r10
    rbx = v2978;

    // 0x140ad24fe: mov rcx, rbx
    rcx = v2989;

    // 0x140ad2505: mov r14, rbx
    r14 = v2989;

    // 0x140ad2541: mov rbx, rax
    rbx = v2805;

    // 0x140ad2548: xor rbx, r10
    rbx = v3066;

    // 0x140ad254f: mov rcx, rbx
    rcx = v3088;

    // 0x140ad2556: mov r14, rbx
    r14 = v3088;

    // 0x140ad258d: mov r10, rax
    r10 = v2805;

    // 0x140ad2590: xor r10, r9
    r10 = v3164;

    // 0x140ad2597: mov rcx, r10
    rcx = v3175;

    // 0x140ad259e: mov r14, r10
    r14 = v3175;

    // 0x140ad25a5: shr r14, cl
    r14 = v3190;

    // 0x140ad25de: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140ad25e7: xor rsi, qword ptr [r12 + 0x100]
    rsi = t1;

    // 0x140ad25f3: mov cl, byte ptr [r12 + 0xf8]
    rcx = t2;

    // 0x140ad25fb: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140ad2607: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x140ad260c: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140ad261b: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140ad2627: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140ad2636: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140ad2642: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140ad264e: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x140ad2652: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x140ad26b7: mov rdi, qword ptr [rbp - 8]
    rdi = v2792;

    // 0x140ad27b7: mov r8, rax
    r8 = v3757;

    // 0x140ad27ce: mov rsi, rcx
    rsi = v3783;

    // 0x140ad27f5: add r10, r8
    r10 = v3373;

    // 0x140ad2810: add r9, rax
    r9 = t3;

    // 0x140ad281b: mov r10, r11
    r10 = v2828;

    // 0x140ad286a: imul rsi, r11
    rsi = v3964;

    // 0x140ad28d1: imul r9, rax
    r9 = v4062;

    // 0x140ad28f3: mov r15, rdx
    r15 = v4139;

    // 0x140ad2920: imul r8, rax
    r8 = v4177;

    // 0x140ad2948: mov rax, r10
    rax = v3894;

    // 0x140ad2953: add rcx, rsi
    rcx = v4225;

    // 0x140ad2967: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2805;

    // 0x140ad296b: mov rdx, rbx
    rdx = v4271;

    // 0x140ad296e: xor rdx, r8
    rdx = v4269;

    // 0x140ad2975: mov rcx, rdx
    rcx = v4282;

    // 0x140ad297c: mov rsi, rdx
    rsi = v4282;

    // 0x140ad2993: mov r10, rbx
    r10 = v4271;

    // 0x140ad2996: xor r10, r9
    r10 = v4318;

    // 0x140ad299d: mov rcx, r10
    rcx = v4329;

    // 0x140ad29a4: mov rdx, r10
    rdx = v4329;

    // 0x140ad29c6: mov r9, rbx
    r9 = v4271;

    // 0x140ad29c9: xor r9, r8
    r9 = v4380;

    // 0x140ad29d0: mov rcx, r9
    rcx = v4391;

    // 0x140ad29d7: mov r10, r9
    r10 = v4391;

    // 0x140ad2a24: mov r15, qword ptr [rbp - 0x18]
    r15 = v3757;

    // 0x140ad2a28: sub r8, r15
    r8 = v4491;

    // 0x140ad2a2b: imul r8, r9
    r8 = v4495;

    // 0x140ad2a3f: mov r9, rbx
    r9 = v4271;

    // 0x140ad2a42: xor r9, rsi
    r9 = v4516;

    // 0x140ad2a49: mov rcx, r9
    rcx = v4527;

    // 0x140ad2a50: mov r10, r9
    r10 = v4527;

    // 0x140ad2a84: mov r9, rbx
    r9 = v4271;

    // 0x140ad2a87: xor r9, rsi
    r9 = v4600;

    // 0x140ad2a8e: mov rcx, r9
    rcx = v4611;

    // 0x140ad2a95: mov r10, r9
    r10 = v4611;

    // 0x140ad2ab3: sub r10, r15
    r10 = v4671;

    // 0x140ad2abd: mov rax, r10
    rax = v4678;

    // 0x140ad2ad4: add rsi, r8
    rsi = v4503;

    // 0x140ad2ae1: mov r9, r14
    r9 = v3306;

    // 0x140ad2ae4: xor r9, rax
    r9 = t4;

    // 0x140ad2ae7: imul r9, rax
    r9 = t5;

    // 0x140ad2aeb: mov rcx, r9
    rcx = v4740;

    // 0x140ad2aee: shr rcx, 0x3c
    rcx = t6;

    // 0x140ad2af2: mov r8, r9
    r8 = v4740;

    // 0x140ad2af5: shr r8, 0x20
    r8 = t7;

    // 0x140ad2af9: shr r8, cl
    r8 = t8;

    // 0x140ad2b06: mov rbx, r14
    rbx = v3306;

    // 0x140ad2b09: xor rbx, r10
    rbx = t9;

    // 0x140ad2b0c: imul rbx, r10
    rbx = t10;

    // 0x140ad2b10: mov rcx, rbx
    rcx = v4780;

    // 0x140ad2b13: shr rcx, 0x3c
    rcx = t11;

    // 0x140ad2b17: mov rdx, rbx
    rdx = v4780;

    // 0x140ad2b1a: shr rdx, 0x20
    rdx = t12;

    // 0x140ad2b1e: shr rdx, cl
    rdx = t13;

    // 0x140ad2b21: xor r8, r9
    r8 = t14;

    // 0x140ad2b24: imul r8, rax
    r8 = t15;

    // 0x140ad2b28: xor rdx, rbx
    rdx = t16;

    // 0x140ad2b2b: imul rdx, r10
    rdx = t17;

    // 0x140ad2b2f: xor r8, rdx
    r8 = t18;

    // 0x140ad2b3c: xor rax, r8
    rax = t19;

    // 0x140ad2b49: mov r9, r14
    r9 = v3306;

    // 0x140ad2b4c: xor r9, r8
    r9 = t20;

    // 0x140ad2b4f: imul r9, r8
    r9 = t21;

    // 0x140ad2b53: mov rcx, r9
    rcx = v4858;

    // 0x140ad2b56: shr rcx, 0x3c
    rcx = t22;

    // 0x140ad2b5a: mov r10, r9
    r10 = v4858;

    // 0x140ad2b5d: shr r10, 0x20
    r10 = t23;

    // 0x140ad2b61: shr r10, cl
    r10 = t24;

    // 0x140ad2b64: xor r10, r9
    r10 = t25;

    // 0x140ad2b67: imul r10, r8
    r10 = t26;

    // 0x140ad2b6b: xor r10, rdx
    r10 = t27;

    // 0x140ad2b78: xor r9, r10
    r9 = t28;

    // 0x140ad2b85: mov r10, r14
    r10 = v3306;

    // 0x140ad2b88: xor r10, r8
    r10 = t29;

    // 0x140ad2b8b: imul r10, r8
    r10 = t30;

    // 0x140ad2b8f: mov rcx, r10
    rcx = v4925;

    // 0x140ad2b92: shr rcx, 0x3c
    rcx = t31;

    // 0x140ad2b96: mov rbx, r10
    rbx = v4925;

    // 0x140ad2b99: shr rbx, 0x20
    rbx = t32;

    // 0x140ad2b9d: shr rbx, cl
    rbx = t33;

    // 0x140ad2ba0: or r9, rax
    r9 = t34;

    // 0x140ad2ba3: xor rbx, r10
    rbx = t35;

    // 0x140ad2ba6: imul rbx, r8
    rbx = t36;

    // 0x140ad2baa: xor rbx, rdx
    rbx = t37;

    // 0x140ad2bb7: xor rcx, rbx
    rcx = t38;

    // 0x140ad2bba: mov rdi, qword ptr [rbp - 8]
    rdi = v4033;

    // 0x140ad2bc3: lea rax, [r15 + rsi]
    rax = v4721;

    // 0x140ad2bdc: imul r8, r10
    r8 = v5003;

    // 0x140ad2be0: or rcx, r9
    rcx = t39;

    // 0x140ad2be8: sete cl
    rcx = t40;

    // 0x140ad2beb: and ecx, edi
    rcx = t41;

    // 0x140ad2bed: mov r10, rcx
    r10 = v5040;

    // 0x140ad2bfe: xor r14, rdi
    r14 = t42;

    // 0x140ad2c01: imul r14, rdi
    r14 = t43;

    // 0x140ad2c05: mov rcx, r14
    rcx = v5069;

    // 0x140ad2c08: shr rcx, 0x3c
    rcx = t44;

    // 0x140ad2c0c: mov r9, r14
    r9 = v5069;

    // 0x140ad2c0f: shr r9, 0x20
    r9 = t45;

    // 0x140ad2c13: shr r9, cl
    r9 = t46;

    // 0x140ad2c16: xor r9, r14
    r9 = t47;

    // 0x140ad2c19: imul r9, rdi
    r9 = t48;

    // 0x140ad2c1d: xor r9, rdx
    r9 = t49;

    // 0x140ad2c20: sub r9, rax
    r9 = t50;

    // 0x140ad2c23: sub r9, r8
    r9 = t51;

    // 0x140ad2c30: add rdx, r9
    rdx = t52;

    // 0x140ad2c33: imul rdx, r10
    rdx = t53;

    // 0x140ad2c37: lea r14, [r8 + rdx]
    r14 = t54;

    // 0x140ad2c3b: add rax, r14
    rax = t55;

    // 0x140ad2c48: sub rdi, rax
    rdi = t56;

    // 0x140ad2c55: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x140ad2c59: mov rbx, rax
    rbx = v5168;

    // 0x140ad2c5c: xor rbx, r10
    rbx = v5166;

    // 0x140ad2c63: mov rcx, rbx
    rcx = v5179;

    // 0x140ad2c6a: mov r9, rbx
    r9 = v5179;

    // 0x140ad2c85: mov r12, rax
    r12 = v5168;

    // 0x140ad2c88: mov r11, rax
    r11 = v5168;

    // 0x140ad2c8b: xor r12, r15
    r12 = v5208;

    // 0x140ad2c92: mov rcx, r12
    rcx = v5232;

    // 0x140ad2c99: mov rax, r12
    rax = v5232;

    // 0x140ad2ccb: mov rbx, r11
    rbx = v5223;

    // 0x140ad2cce: mov r12, r11
    r12 = v5223;

    // 0x140ad2cd1: xor rbx, r9
    rbx = v5299;

    // 0x140ad2cd8: mov rcx, rbx
    rcx = v5312;

    // 0x140ad2cdf: mov r15, rbx
    r15 = v5312;

    // 0x140ad2d03: mov r11, qword ptr [rbp - 0x30]
    r11 = v3894;

    // 0x140ad2d12: mov r13, r9
    r13 = v5379;

    // 0x140ad2d30: mov r11, r12
    r11 = v5303;

    // 0x140ad2d33: xor r11, r10
    r11 = v5414;

    // 0x140ad2d3a: mov rcx, r11
    rcx = v5425;

    // 0x140ad2d41: mov r15, r11
    r15 = v5425;

    // 0x140ad2d73: mov r11, r10
    r11 = v5488;

    // 0x140ad2d80: mov r10, r12
    r10 = v5303;

    // 0x140ad2d83: xor r10, r9
    r10 = v5497;

    // 0x140ad2d8a: mov rcx, r10
    rcx = v5508;

    // 0x140ad2d91: mov r15, r10
    r15 = v5508;

    // 0x140ad2da5: sub r15, qword ptr [rbp - 0x18]
    r15 = v5548;

    // 0x140ad2dad: mov rax, r15
    rax = v5555;

    // 0x140ad2db6: sub rax, rdx
    rax = t57;

    // 0x140ad2db9: sub rax, rdi
    rax = v5592;

    // 0x140ad2dc6: add rcx, rax
    rcx = t58;

    // 0x140ad2dcd: add rsi, r14
    rsi = t59;

    // 0x140ad2dd0: add rsi, rdi
    rsi = v5626;

    // 0x140ad2ddd: add rax, rsi
    rax = t60;

    // 0x140ad2deb: add rax, rcx
    rax = v5644;

    // 0x140ad2df4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3260;

    // 0x140ad2df8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3273;

    // 0x140ad2dfc: sub rcx, rdi
    rcx = t61;

    // 0x140ad2e0b: or r14, qword ptr [rbp - 0x10]
    r14 = v3913;

    // 0x140ad2e0f: or r14, qword ptr [rbp - 0x50]
    r14 = v4642;

    // 0x140ad2e13: mov rax, rcx
    rax = v5692;

    // 0x140ad2e16: mov rsi, rcx
    rsi = v5692;

    // 0x140ad2e1d: add rdi, rax
    rdi = v5690;

    // 0x140ad2e20: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3360;

    // 0x140ad2e24: sub rcx, rdi
    rcx = t62;

    // 0x140ad2e27: imul rcx, qword ptr [rbp - 0x48]
    rcx = v5752;

    // 0x140ad2e2c: add rax, rcx
    rax = v5760;

    // 0x140ad2e2f: sub rsi, rax
    rsi = t63;

    // 0x140ad2e32: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3347;

    // 0x140ad2e36: sub rdx, rdi
    rdx = t64;

    // 0x140ad2e39: lea rax, [rdi + rcx]
    rax = t65;

    // 0x140ad2e3d: sub rdx, rcx
    rdx = t66;

    // 0x140ad2e40: mov rcx, rsi
    rcx = v5772;

    // 0x140ad2e43: imul rcx, qword ptr [rbp - 8]
    rcx = t67;

    // 0x140ad2e48: add rax, rcx
    rax = t68;

    // 0x140ad2e4b: sub rdx, rcx
    rdx = t69;

    // 0x140ad2e4e: or r11, r13
    r11 = v5385;

    // 0x140ad2e59: add rdx, rax
    rdx = v5806;

    // 0x140ad2e61: mov r8, r12
    r8 = v5303;

    // 0x140ad2e67: mov rax, r12
    rax = v5303;

    // 0x140ad2e6a: mov r13, r12
    r13 = v5303;

    // 0x140ad2e7b: mov rdi, r10
    rdi = v5881;

    // 0x140ad2e89: mov rsi, rcx
    rsi = v5894;

    // 0x140ad2e97: add rsi, r12
    rsi = v5907;

    // 0x140ad2e9a: mov rbx, rsi
    rbx = v5911;

    // 0x140ad2e9d: add rsi, rdi
    rsi = v5887;

    // 0x140ad2eba: mov r11, rsi
    r11 = v5921;

    // 0x140ad2ec0: mov r15, rsi
    r15 = v5921;

    // 0x140ad2ec3: add rsi, r9
    rsi = v5945;

    // 0x140ad2ec6: add r11, r11
    r11 = v5949;

    // 0x140ad2ec9: mov r9, rsi
    r9 = v5958;

    // 0x140ad2ecc: sub rsi, r11
    rsi = v5958;

    // 0x140ad2f06: mov rax, r13
    rax = v5865;

    // 0x140ad2f1a: mov rax, rdi
    rax = v5938;

    // 0x140ad2f29: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4110;

    // 0x140ad2f30: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4250;

    // 0x140ad2f37: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4456;

    // 0x140ad2f63: mov r15, qword ptr [rbp - 0x88]
    r15 = v2673;

    // 0x140ad2f6a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5667;

    // 0x140ad2f85: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3913;

    // 0x140ad2f89: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5011;

    // 0x140ad2f8d: or rdx, rdi
    rdx = v6268;

    // 0x140ad2f94: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5702;

    // 0x140ad2f98: or rcx, rdx
    rcx = v6270;

    // 0x140ad2f9b: or rcx, qword ptr [rbp - 8]
    rcx = t70;

    // 0x140ad2f9f: mov r10, qword ptr [rbp - 0x50]
    r10 = v4642;

    // 0x140ad2fa3: or rcx, r10
    rcx = v6297;

    // 0x140ad2fa6: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3293;

    // 0x140ad2fad: sub rdx, rax
    rdx = t71;

    // 0x140ad2fb0: imul rdx, rcx
    rdx = t72;

    // 0x140ad2fb4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3558;

    // 0x140ad2fbb: add rax, rdx
    rax = t73;

    // 0x140ad2fbe: sub rcx, rdx
    rcx = t74;

    // 0x140ad2fc1: mov r13, qword ptr [rbp - 0x38]
    r13 = v5822;

    // 0x140ad2fc9: add rcx, rax
    rcx = v6337;

    // 0x140ad2fe1: mov rax, qword ptr [rbp - 0xd8]
    rax = v3308;

    // 0x140ad2fe8: add rsi, rax
    rsi = v6386;

    // 0x140ad2feb: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3852;

    // 0x140ad2ff6: add rbx, rax
    rbx = t75;

    // 0x140ad2ffe: sub rbx, r14
    rbx = v6415;

    // 0x140ad3001: mov rax, rdi
    rax = v6268;

    // 0x140ad3004: imul rbx, rdi
    rbx = v6427;

    // 0x140ad3019: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4473;

    // 0x140ad301d: imul r12, rcx
    r12 = v6443;

    // 0x140ad3032: sub r12, r11
    r12 = v6453;

    // 0x140ad3042: imul r8, rdi
    r8 = v6481;

    // 0x140ad3049: mov rdi, qword ptr [rbp - 8]
    rdi = v5040;

    // 0x140ad304d: or rax, rdi
    rax = t76;

    // 0x140ad3050: or rax, r13
    rax = v6502;

    // 0x140ad3053: or rax, r10
    rax = v6509;

    // 0x140ad3056: imul rax, rsi
    rax = t77;

    // 0x140ad3068: add rax, rcx
    rax = v6523;

    // 0x140ad3072: mov rax, qword ptr [rbp - 0xf8]
    rax = v3334;

    // 0x140ad3079: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3558;

    // 0x140ad307d: sub rcx, rax
    rcx = t78;

    // 0x140ad3084: add rcx, rax
    rcx = v6552;

    // 0x140ad308e: mov rax, qword ptr [rbp - 0xe8]
    rax = v3471;

    // 0x140ad3095: mov r9, qword ptr [rbp - 0x28]
    r9 = v2805;

    // 0x140ad3099: sub rax, r9
    rax = v6587;

    // 0x140ad30a0: add rax, r9
    rax = v6589;

    // 0x140ad30aa: mov rax, qword ptr [rbp - 0x80]
    rax = v3347;

    // 0x140ad30ae: sub rax, rdx
    rax = v6622;

    // 0x140ad30b1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5702;

    // 0x140ad30b5: or rsi, r13
    rsi = v6353;

    // 0x140ad30b8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4003;

    // 0x140ad30bf: or rcx, rdi
    rcx = v6500;

    // 0x140ad30c2: or rcx, rsi
    rcx = v6643;

    // 0x140ad30c5: imul rcx, rax
    rcx = t79;

    // 0x140ad30c9: add rcx, rdx
    rcx = v6657;

    // 0x140ad30d3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6270;

    // 0x140ad30d7: or rdx, rdi
    rdx = t80;

    // 0x140ad30da: or rdx, r10
    rdx = v6682;

    // 0x140ad30dd: or rdx, rsi
    rdx = v6689;

    // 0x140ad30e0: imul rdx, qword ptr [rbp - 0x40]
    rdx = t81;

    // 0x140ad30ef: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3783;

    // 0x140ad30f9: add rdx, rax
    rdx = t82;

    // 0x140ad3103: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3538;

    // 0x140ad310d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3871;

    // 0x140ad3111: sub rcx, r14
    rcx = v6748;

    // 0x140ad3114: sub rcx, rbx
    rcx = t83;

    // 0x140ad3117: imul rcx, rdi
    rcx = t84;

    // 0x140ad311b: sub rdx, r14
    rdx = v6740;

    // 0x140ad311e: sub rdx, rbx
    rdx = t85;

    // 0x140ad3121: sub rdx, rcx
    rdx = t86;

    // 0x140ad3124: mov rsi, rdx
    rsi = v6786;

    // 0x140ad3127: mov rdx, rcx
    rdx = v6766;

    // 0x140ad3134: add rcx, rsi
    rcx = t87;

    // 0x140ad313b: add r14, rax
    r14 = v6711;

    // 0x140ad313e: add r14, rbx
    r14 = t88;

    // 0x140ad3141: add r14, rdx
    r14 = t89;

    // 0x140ad3144: add r14, rcx
    r14 = v6828;

    // 0x140ad3163: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5555;

    // 0x140ad3167: sub rdx, rax
    rdx = v6869;

    // 0x140ad3177: add rax, qword ptr [rbp - 0x78]
    rax = v3831;

    // 0x140ad3188: mov r10, qword ptr [rbp - 0x90]
    r10 = v5495;

    // 0x140ad3193: add rdx, rcx
    rdx = v6899;

    // 0x140ad31a7: imul rax, qword ptr [rbp - 0x58]
    rax = v6932;

    // 0x140ad31bc: imul rcx, rdi
    rcx = t90;

    // 0x140ad31c0: sub r12, rcx
    r12 = t91;

    // 0x140ad31cd: add rdx, r12
    rdx = t92;

    // 0x140ad31d8: sub r12, rdx
    r12 = v6960;

    // 0x140ad31e5: add rsi, r12
    rsi = t93;

    // 0x140ad31f0: add rax, r11
    rax = v7004;

    // 0x140ad31f6: add rax, rcx
    rax = t94;

    // 0x140ad31f9: add rax, rdx
    rax = v7028;

    // 0x140ad31fc: add rax, rsi
    rax = v7036;

    // 0x140ad3209: add rcx, rax
    rcx = t95;

    // 0x140ad320c: add rcx, qword ptr [rbp - 0x18]
    rcx = t96;

    // 0x140ad3210: mov r12, r15
    r12 = v6202;

    // 0x140ad321a: pop rbp
    rbp = v2057;

    // 0x1403a3d6f: mov rsp, r12
    rsp = v7070;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5844;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6359;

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
    rsi = v6533;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6568;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6603;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6661;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6719;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6836;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140026e88: mov rax, rcx
    rax = v7098;

    // 0x140026e8b: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140026e95: mov r9, rcx
    r9 = v7098;

    // 0x140026e98: imul r9, r8
    r9 = t97;

    // 0x140026e9c: mov r10, r9
    r10 = v7214;

    // 0x140026e9f: shr r10, 0x20
    r10 = t98;

    // 0x140026ea3: mov rcx, r9
    rcx = v7214;

    // 0x140026ea6: shr rcx, 0x3c
    rcx = t99;

    // 0x140026eaa: shr r10, cl
    r10 = t100;

    // 0x140026ead: xor r10, r9
    r10 = t101;

    // 0x140026eb0: imul r10, r8
    r10 = t102;

    // 0x140026eb4: xor r10, rax
    r10 = t103;

    // 0x140026eb7: mov bl, byte ptr [rdx + 8]
    rbx = t104;

    // 0x140026eba: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140026ecd: imul rdx, r10
    rdx = t105;

    // 0x140026edb: xor rcx, rax
    rcx = t106;

    // 0x140026ede: xor rcx, rdx
    rcx = t107;

    // 0x140026eeb: imul rax, r10
    rax = t108;

    // 0x140026ef6: sub rdx, rax
    rdx = t109;

    // 0x140026ef9: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t110;
    *(uint8_t*)0x7fff001fee4e = t111;
    *(uint8_t*)0x7fff001fee4d = t112;
    *(uint8_t*)0x7fff001fee4c = t113;
    *(uint8_t*)0x7fff001fee4b = t114;
    *(uint8_t*)0x7fff001fee4a = t115;
    *(uint8_t*)0x7fff001fee49 = t116;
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
    *(uint8_t*)0x7fff001fee77 = t117;
    *(uint8_t*)0x7fff001fee76 = t118;
    *(uint8_t*)0x7fff001fee75 = t119;
    *(uint8_t*)0x7fff001fee74 = t120;
    *(uint8_t*)0x7fff001fee73 = t121;
    *(uint8_t*)0x7fff001fee72 = t122;
    *(uint8_t*)0x7fff001fee71 = t123;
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
    *(uint8_t*)0x7fff001fee97 = t124;
    *(uint8_t*)0x7fff001fee96 = t125;
    *(uint8_t*)0x7fff001fee95 = t126;
    *(uint8_t*)0x7fff001fee94 = t127;
    *(uint8_t*)0x7fff001fee93 = t128;
    *(uint8_t*)0x7fff001fee92 = t129;
    *(uint8_t*)0x7fff001fee91 = t130;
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
    *(uint8_t*)0x7fff001feecf = t131;
    *(uint8_t*)0x7fff001feece = t132;
    *(uint8_t*)0x7fff001feecd = t133;
    *(uint8_t*)0x7fff001feecc = t134;
    *(uint8_t*)0x7fff001feecb = t135;
    *(uint8_t*)0x7fff001feeca = t136;
    *(uint8_t*)0x7fff001feec9 = t137;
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
    *(uint8_t*)0x7fff001fee27 = t138;
    *(uint8_t*)0x7fff001fee26 = t139;
    *(uint8_t*)0x7fff001fee25 = t140;
    *(uint8_t*)0x7fff001fee24 = t141;
    *(uint8_t*)0x7fff001fee23 = t142;
    *(uint8_t*)0x7fff001fee22 = t143;
    *(uint8_t*)0x7fff001fee21 = t144;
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
    *(uint8_t*)0x7fff001fef2f = t145;
    *(uint8_t*)0x7fff001fef2e = t146;
    *(uint8_t*)0x7fff001fef2d = t147;
    *(uint8_t*)0x7fff001fef2c = t148;
    *(uint8_t*)0x7fff001fef2b = t149;
    *(uint8_t*)0x7fff001fef2a = t150;
    *(uint8_t*)0x7fff001fef29 = t151;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t152;
    *(uint8_t*)0x7fff001fef3e = t153;
    *(uint8_t*)0x7fff001fef3d = t154;
    *(uint8_t*)0x7fff001fef3c = t155;
    *(uint8_t*)0x7fff001fef3b = t156;
    *(uint8_t*)0x7fff001fef3a = t157;
    *(uint8_t*)0x7fff001fef39 = t158;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t159;
    *(uint8_t*)0x7fff001fef46 = t160;
    *(uint8_t*)0x7fff001fef45 = t161;
    *(uint8_t*)0x7fff001fef44 = t162;
    *(uint8_t*)0x7fff001fef43 = t163;
    *(uint8_t*)0x7fff001fef42 = t164;
    *(uint8_t*)0x7fff001fef41 = t165;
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
    *(uint8_t*)0x7fff001fef67 = t166;
    *(uint8_t*)0x7fff001fef66 = t167;
    *(uint8_t*)0x7fff001fef65 = t168;
    *(uint8_t*)0x7fff001fef64 = t169;
    *(uint8_t*)0x7fff001fef63 = t170;
    *(uint8_t*)0x7fff001fef62 = t171;
    *(uint8_t*)0x7fff001fef61 = t172;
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
    *(uint8_t*)0x7fff001fef97 = t173;
    *(uint8_t*)0x7fff001fef96 = t174;
    *(uint8_t*)0x7fff001fef95 = t175;
    *(uint8_t*)0x7fff001fef94 = t176;
    *(uint8_t*)0x7fff001fef93 = t177;
    *(uint8_t*)0x7fff001fef92 = t178;
    *(uint8_t*)0x7fff001fef91 = t179;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t180;
    *(uint8_t*)0x7fff001fef9e = t181;
    *(uint8_t*)0x7fff001fef9d = t182;
    *(uint8_t*)0x7fff001fef9c = t183;
    *(uint8_t*)0x7fff001fef9b = t184;
    *(uint8_t*)0x7fff001fef9a = t185;
    *(uint8_t*)0x7fff001fef99 = t186;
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
    *(uint8_t*)0x7fff001fefb7 = t187;
    *(uint8_t*)0x7fff001fefb6 = t188;
    *(uint8_t*)0x7fff001fefb5 = t189;
    *(uint8_t*)0x7fff001fefb4 = t190;
    *(uint8_t*)0x7fff001fefb3 = t191;
    *(uint8_t*)0x7fff001fefb2 = t192;
    *(uint8_t*)0x7fff001fefb1 = t193;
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

    // 0x14046a615: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412ecb95: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412ecba6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ad2429: push rbp
    *(uint8_t*)0x7fff001fee37 = t166;
    *(uint8_t*)0x7fff001fee36 = t167;
    *(uint8_t*)0x7fff001fee35 = t168;
    *(uint8_t*)0x7fff001fee34 = t169;
    *(uint8_t*)0x7fff001fee33 = t170;
    *(uint8_t*)0x7fff001fee32 = t171;
    *(uint8_t*)0x7fff001fee31 = t172;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ad243c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x140ad245c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfca1957c2ec8ff22;

    // 0x140ad251c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3020;

    // 0x140ad2544: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x140ad25be: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x18dac3967a0f5cab;

    // 0x140ad25e3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t194;
    *(uint8_t*)0x7fff001fee16 = t195;
    *(uint8_t*)0x7fff001fee15 = t196;
    *(uint8_t*)0x7fff001fee14 = t197;
    *(uint8_t*)0x7fff001fee13 = t198;
    *(uint8_t*)0x7fff001fee12 = t199;
    *(uint8_t*)0x7fff001fee11 = t200;
    *(uint64_t*)0x7fff001fee10 = v3260;

    // 0x140ad25ef: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t201;
    *(uint8_t*)0x7fff001fedfe = t202;
    *(uint8_t*)0x7fff001fedfd = t203;
    *(uint8_t*)0x7fff001fedfc = t204;
    *(uint8_t*)0x7fff001fedfb = t205;
    *(uint8_t*)0x7fff001fedfa = t206;
    *(uint8_t*)0x7fff001fedf9 = t207;
    *(uint64_t*)0x7fff001fedf8 = v3273;

    // 0x140ad2600: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t208;
    *(uint8_t*)0x7fff001fed6e = t209;
    *(uint8_t*)0x7fff001fed6d = t210;
    *(uint8_t*)0x7fff001fed6c = t211;
    *(uint8_t*)0x7fff001fed6b = t212;
    *(uint8_t*)0x7fff001fed6a = t213;
    *(uint8_t*)0x7fff001fed69 = t214;
    *(uint64_t*)0x7fff001fed68 = v3293;

    // 0x140ad2614: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t215;
    *(uint8_t*)0x7fff001fed5e = t216;
    *(uint8_t*)0x7fff001fed5d = t217;
    *(uint8_t*)0x7fff001fed5c = t218;
    *(uint8_t*)0x7fff001fed5b = t219;
    *(uint8_t*)0x7fff001fed5a = t220;
    *(uint8_t*)0x7fff001fed59 = t221;
    *(uint64_t*)0x7fff001fed58 = v3308;

    // 0x140ad2623: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3321;

    // 0x140ad262f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t222;
    *(uint8_t*)0x7fff001fed3e = t223;
    *(uint8_t*)0x7fff001fed3d = t224;
    *(uint8_t*)0x7fff001fed3c = t225;
    *(uint8_t*)0x7fff001fed3b = t226;
    *(uint8_t*)0x7fff001fed3a = t227;
    *(uint8_t*)0x7fff001fed39 = t228;
    *(uint64_t*)0x7fff001fed38 = v3334;

    // 0x140ad263e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t229;
    *(uint8_t*)0x7fff001fedb6 = t230;
    *(uint8_t*)0x7fff001fedb5 = t231;
    *(uint8_t*)0x7fff001fedb4 = t232;
    *(uint8_t*)0x7fff001fedb3 = t233;
    *(uint8_t*)0x7fff001fedb2 = t234;
    *(uint8_t*)0x7fff001fedb1 = t235;
    *(uint64_t*)0x7fff001fedb0 = v3347;

    // 0x140ad264a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t236;
    *(uint8_t*)0x7fff001fedf6 = t237;
    *(uint8_t*)0x7fff001fedf5 = t238;
    *(uint8_t*)0x7fff001fedf4 = t239;
    *(uint8_t*)0x7fff001fedf3 = t240;
    *(uint8_t*)0x7fff001fedf2 = t241;
    *(uint8_t*)0x7fff001fedf1 = t242;
    *(uint64_t*)0x7fff001fedf0 = v3360;

    // 0x140ad267f: mov qword ptr [rsi + r15], r14
    *(uint8_t*)0x7fff001fed37 = t243;
    *(uint8_t*)0x7fff001fed36 = t244;
    *(uint8_t*)0x7fff001fed35 = t245;
    *(uint8_t*)0x7fff001fed34 = t246;
    *(uint8_t*)0x7fff001fed33 = t247;
    *(uint8_t*)0x7fff001fed32 = t248;
    *(uint8_t*)0x7fff001fed31 = t249;
    *(uint64_t*)0x7fff001fed30 = v3306;

    // 0x140ad26c1: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x9;
    *(uint8_t*)0x7fff001fed4e = 0x88;
    *(uint8_t*)0x7fff001fed4d = 0x68;
    *(uint8_t*)0x7fff001fed4c = 0xb8;
    *(uint8_t*)0x7fff001fed4b = 0x60;
    *(uint8_t*)0x7fff001fed4a = 0xed;
    *(uint8_t*)0x7fff001fed49 = 0x41;
    *(uint64_t*)0x7fff001fed48 = v3471;

    // 0x140ad26cc: mov qword ptr [rsi + r15], r8
    *(uint64_t*)0x7fff001fed30 = v3471;

    // 0x140ad26fe: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x9c;
    *(uint8_t*)0x7fff001fed46 = 0xde;
    *(uint8_t*)0x7fff001fed45 = 0xd3;
    *(uint8_t*)0x7fff001fed44 = 0x7b;
    *(uint8_t*)0x7fff001fed43 = 0xe0;
    *(uint8_t*)0x7fff001fed42 = 0x12;
    *(uint8_t*)0x7fff001fed41 = 0x4b;
    *(uint64_t*)0x7fff001fed40 = v3538;

    // 0x140ad2712: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x6;
    *(uint8_t*)0x7fff001fedd6 = 0x88;
    *(uint8_t*)0x7fff001fedd5 = 0x7;
    *(uint8_t*)0x7fff001fedd4 = 0xbf;
    *(uint8_t*)0x7fff001fedd3 = 0x5c;
    *(uint8_t*)0x7fff001fedd2 = 0xf1;
    *(uint8_t*)0x7fff001fedd1 = 0xb0;
    *(uint64_t*)0x7fff001fedd0 = v3558;

    // 0x140ad2716: mov qword ptr [rsi + r15], r8
    *(uint8_t*)0x7fff001fed37 = 0x6;
    *(uint8_t*)0x7fff001fed36 = 0x88;
    *(uint8_t*)0x7fff001fed35 = 0x7;
    *(uint8_t*)0x7fff001fed34 = 0xbf;
    *(uint64_t*)0x7fff001fed30 = v3558;

    // 0x140ad27ac: mov dword ptr [rsi + r15], ecx
    *(uint8_t*)0x7fff001fed33 = 0x22;
    *(uint8_t*)0x7fff001fed32 = 0xd1;
    *(uint8_t*)0x7fff001fed31 = 0x3f;
    *(uint32_t*)0x7fff001fed30 = 0x22d13fd4;

    // 0x140ad27ba: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3757;

    // 0x140ad27d1: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x93;
    *(uint8_t*)0x7fff001fed56 = 0xb0;
    *(uint8_t*)0x7fff001fed55 = 0xfb;
    *(uint8_t*)0x7fff001fed54 = 0xc4;
    *(uint8_t*)0x7fff001fed53 = 0xa1;
    *(uint8_t*)0x7fff001fed52 = 0x2a;
    *(uint8_t*)0x7fff001fed51 = 0x3a;
    *(uint64_t*)0x7fff001fed50 = v3783;

    // 0x140ad27f8: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0xec;
    *(uint8_t*)0x7fff001fedbe = 0x29;
    *(uint8_t*)0x7fff001fedbd = 0x85;
    *(uint8_t*)0x7fff001fedbc = 0xab;
    *(uint8_t*)0x7fff001fedbb = 0x82;
    *(uint8_t*)0x7fff001fedba = 0xb;
    *(uint8_t*)0x7fff001fedb9 = 0xfc;
    *(uint64_t*)0x7fff001fedb8 = v3831;

    // 0x140ad2809: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x6e;
    *(uint8_t*)0x7fff001fed76 = 0x8;
    *(uint8_t*)0x7fff001fed75 = 0x24;
    *(uint8_t*)0x7fff001fed74 = 0xf1;
    *(uint8_t*)0x7fff001fed73 = 0xb;
    *(uint8_t*)0x7fff001fed72 = 0xaa;
    *(uint8_t*)0x7fff001fed71 = 0xd1;
    *(uint64_t*)0x7fff001fed70 = v3852;

    // 0x140ad2813: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t250;
    *(uint8_t*)0x7fff001fedce = t251;
    *(uint8_t*)0x7fff001fedcd = t252;
    *(uint8_t*)0x7fff001fedcc = t253;
    *(uint8_t*)0x7fff001fedcb = t254;
    *(uint8_t*)0x7fff001fedca = t255;
    *(uint8_t*)0x7fff001fedc9 = t256;
    *(uint64_t*)0x7fff001fedc8 = v3871;

    // 0x140ad282a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9931307cfcb5c807;

    // 0x140ad2831: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3913;

    // 0x140ad2842: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x9931307cfcb5c808;

    // 0x140ad287e: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x8b48206c81567aa9;

    // 0x140ad2885: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4003;

    // 0x140ad2898: cmp r13, r8
    *(bytes<0>*)<sym> = 0x8b48206c81567aaa;

    // 0x140ad28d5: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4033;

    // 0x140ad28dc: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v4110;

    // 0x140ad294b: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3894;

    // 0x140ad2956: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x2;
    *(uint8_t*)0x7fff001fed89 = 0x6e;
    *(uint64_t*)0x7fff001fed88 = v4250;

    // 0x140ad2a09: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4456;

    // 0x140ad2a16: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4473;

    // 0x140ad2a73: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xad22e4783b6f03af;

    // 0x140ad2aa5: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4642;

    // 0x140ad2ab6: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xc8;
    *(uint8_t*)0x7fff001fed7e = 0x43;
    *(uint8_t*)0x7fff001fed7d = 0x75;
    *(uint8_t*)0x7fff001fed7c = 0xb;
    *(uint8_t*)0x7fff001fed7b = 0x76;
    *(uint8_t*)0x7fff001fed7a = 0xb9;
    *(uint8_t*)0x7fff001fed79 = 0x1f;
    *(uint64_t*)0x7fff001fed78 = v4678;

    // 0x140ad2bd8: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5011;

    // 0x140ad2beb: and ecx, edi
    *(bytes<0>*)<sym> = t257;

    // 0x140ad2bf0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t258;
    *(uint8_t*)0x7fff001fee2e = t259;
    *(uint8_t*)0x7fff001fee2d = t260;
    *(uint8_t*)0x7fff001fee2c = t261;
    *(uint8_t*)0x7fff001fee2b = t262;
    *(uint8_t*)0x7fff001fee2a = t263;
    *(uint8_t*)0x7fff001fee29 = t264;
    *(uint64_t*)0x7fff001fee28 = v5040;

    // 0x140ad2c7e: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x140ad2d15: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5379;

    // 0x140ad2d5f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x39c7789a45ca4388;

    // 0x140ad2da9: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0xa7;
    *(uint8_t*)0x7fff001fee06 = 0x8f;
    *(uint8_t*)0x7fff001fee05 = 0x20;
    *(uint8_t*)0x7fff001fee04 = 0xa9;
    *(uint8_t*)0x7fff001fee03 = 0xed;
    *(uint8_t*)0x7fff001fee02 = 0xd6;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v5555;

    // 0x140ad2de0: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5495;

    // 0x140ad2dee: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t265;
    *(uint8_t*)0x7fff001fee1e = t266;
    *(uint8_t*)0x7fff001fee1d = t267;
    *(uint8_t*)0x7fff001fee1c = t268;
    *(uint8_t*)0x7fff001fee1b = t269;
    *(uint8_t*)0x7fff001fee1a = t270;
    *(uint8_t*)0x7fff001fee19 = t271;
    *(uint64_t*)0x7fff001fee18 = v5667;

    // 0x140ad2e07: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5702;

    // 0x140ad2e51: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5822;

    // 0x140ad2ee5: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad2f23: cmp r12, rbx
    *(bytes<0>*)<sym> = v5907;

    // 0x140ad2f3e: mov qword ptr [r13 + r10], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x6e;
    *(uint64_t*)0x7fff001ff008 = v6119;

    // 0x140ad2f43: cmp rdi, rbx
    *(bytes<0>*)<sym> = v5938;

    // 0x140ad2f60: cmp r9, r15
    *(bytes<0>*)<sym> = v5993;

    // 0x140ad2f6e: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t272;
    *(uint8_t*)0x7fff001fee46 = t273;
    *(uint8_t*)0x7fff001fee45 = t274;
    *(uint8_t*)0x7fff001fee44 = t275;
    *(uint8_t*)0x7fff001fee43 = t276;
    *(uint8_t*)0x7fff001fee42 = t277;
    *(uint8_t*)0x7fff001fee41 = t278;
    *(uint64_t*)0x7fff001fee40 = v6204;

    // 0x140ad2f71: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
    *(uint64_t*)0x7fff001fee48 = v5844;

    // 0x140ad2f90: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6270;

    // 0x140ad2fcc: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
    *(uint64_t*)0x7fff001fee70 = v6359;

    // 0x140ad2ff2: add qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t293;
    *(uint8_t*)0x7fff001fedf6 = t294;
    *(uint8_t*)0x7fff001fedf5 = t295;
    *(uint8_t*)0x7fff001fedf4 = t296;
    *(uint8_t*)0x7fff001fedf3 = t297;
    *(uint8_t*)0x7fff001fedf2 = t298;
    *(uint8_t*)0x7fff001fedf1 = t299;
    *(uint64_t*)0x7fff001fedf0 = t300;

    // 0x140ad306b: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t301;
    *(uint8_t*)0x7fff001feece = t302;
    *(uint8_t*)0x7fff001feecd = t303;
    *(uint8_t*)0x7fff001feecc = t304;
    *(uint8_t*)0x7fff001feecb = t305;
    *(uint8_t*)0x7fff001feeca = t306;
    *(uint8_t*)0x7fff001feec9 = t307;
    *(uint64_t*)0x7fff001feec8 = v6533;

    // 0x140ad3087: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v6568;

    // 0x140ad30a3: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6603;

    // 0x140ad30cc: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
    *(uint64_t*)0x7fff001fef60 = v6661;

    // 0x140ad30fc: mov qword ptr [r15 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t322;
    *(uint8_t*)0x7fff001fef96 = t323;
    *(uint8_t*)0x7fff001fef95 = t324;
    *(uint8_t*)0x7fff001fef94 = t325;
    *(uint8_t*)0x7fff001fef93 = t326;
    *(uint8_t*)0x7fff001fef92 = t327;
    *(uint8_t*)0x7fff001fef91 = t328;
    *(uint64_t*)0x7fff001fef90 = v6719;

    // 0x140ad3147: mov qword ptr [r15 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
    *(uint64_t*)0x7fff001fefb0 = v6836;

    // 0x140ad3196: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9e;
    *(uint8_t*)0x7fff001fefde = 0x67;
    *(uint8_t*)0x7fff001fefdd = 0x13;
    *(uint8_t*)0x7fff001fefdc = 0x2f;
    *(uint8_t*)0x7fff001fefdb = 0x32;
    *(uint8_t*)0x7fff001fefda = 0x3;
    *(uint8_t*)0x7fff001fefd9 = 0x22;
    *(uint64_t*)0x7fff001fefd8 = v6913;

    // 0x1403a3d72: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x3d;
    *(uint64_t*)0x7fff001fee38 = 0x1403a3d77;

    // 0x1403a3d7f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint64_t*)0x7fff001feff8 = 0x1403a3d83;

    // 0x140026e82: push rsi
    *(uint8_t*)0x7fff001feff7 = t336;
    *(uint8_t*)0x7fff001feff6 = t337;
    *(uint8_t*)0x7fff001feff5 = t338;
    *(uint8_t*)0x7fff001feff4 = t339;
    *(uint8_t*)0x7fff001feff3 = t340;
    *(uint8_t*)0x7fff001feff2 = t341;
    *(uint8_t*)0x7fff001feff1 = t342;
    *(uint64_t*)0x7fff001feff0 = v7118;

    // 0x140026e83: push rbx
    *(uint8_t*)0x7fff001fefef = t343;
    *(uint8_t*)0x7fff001fefee = t344;
    *(uint8_t*)0x7fff001fefed = t345;
    *(uint8_t*)0x7fff001fefec = t346;
    *(uint8_t*)0x7fff001fefeb = t347;
    *(uint8_t*)0x7fff001fefea = t348;
    *(uint8_t*)0x7fff001fefe9 = t349;
    *(uint64_t*)0x7fff001fefe8 = v7148;

    // 0x140026ef9: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x6e;
    *(uint64_t*)0x7fff001fefb8 = 0x140026efb;

    // 0xb7c7aa8804888278: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0xb7c7aa880488827a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0xb7c7aa880488827c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0xb7c7aa880488827e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0xb7c7aa8804888280: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0xb7c7aa8804888282: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0xb7c7aa8804888284: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0xb7c7aa8804888286: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0xb7c7aa8804888288: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0xb7c7aa880488828a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0xb7c7aa880488828c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0xb7c7aa880488828e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0xb7c7aa8804888290: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0xb7c7aa8804888292: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0xb7c7aa8804888294: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0xb7c7aa8804888296: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0xb7c7aa8804888298: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0xb7c7aa880488829a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0xb7c7aa880488829c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0xb7c7aa880488829e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0xb7c7aa88048882a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0xb7c7aa88048882a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0xb7c7aa88048882a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0xb7c7aa88048882a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0xb7c7aa88048882a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0xb7c7aa88048882aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0xb7c7aa88048882ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0xb7c7aa88048882ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0xb7c7aa88048882b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0xb7c7aa88048882b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0xb7c7aa88048882b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0xb7c7aa88048882b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0xb7c7aa88048882b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0xb7c7aa88048882ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xb7c7aa88048882bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xb7c7aa88048882be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0xb7c7aa88048882c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0xb7c7aa88048882c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xb7c7aa88048882c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xb7c7aa88048882c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xb7c7aa88048882c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xb7c7aa88048882ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xb7c7aa88048882cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;
```
