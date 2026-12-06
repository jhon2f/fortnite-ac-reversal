# Devirtualized pseudocode — chain driver_1403b3267

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b3267` |
| seed | `0xa00709c46de81f73` |
| insns_emulated | `4000` |
| expected_insns | `1014` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x126ba3999284a90e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 947 |
| raw mem_writes | 7097 |
| stmts after lifting | 8044 |
| constant-only writes before fold | 7206 |
| constant-only writes after fold  | 7206 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 6514 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x126ba39992849236
   rcx = 0x14032bad0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x126ba3999284a910
```

## CSE common sub-expressions

```
    t1 = (v3945 ^ v3943)
    t2 = (v3947 * v3943)
    t3 = (v3958 >> 0x3c)
    t4 = (v3967 >> 0x20)
    t5 = (v3969 >> (zext<64>(extract<7:0>(v3960)) & 0x3f))
    t6 = (v3976 ^ v3954)
    t7 = (v3983 * v3943)
    t8 = (v3996 ^ v3994)
    t9 = (v3998 * v3994)
   t10 = (v4009 >> 0x3c)
   t11 = (v4018 >> 0x20)
   t12 = (v4020 >> (zext<64>(extract<7:0>(v4011)) & 0x3f))
   t13 = (v4027 ^ v4005)
   t14 = (v4034 * v3994)
   t15 = (v3990 ^ v4041)
   t16 = concat(0x0, ((v4069 == 1) ? 0x1 : 0x0))
   t17 = (v4079 ^ v4077)
   t18 = (v4092 * v4077)
   t19 = (v4103 >> 0x3c)
   t20 = (v4112 >> 0x20)
   t21 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t22 = (v4121 ^ v4099)
   t23 = (v4128 * v4077)
   t24 = (v4135 ^ v4041)
   t25 = concat(0x0, ((v4172 == 1) ? 0x1 : 0x0))
   t26 = (v3941 ^ v4187)
   t27 = (v4189 * v4187)
   t28 = (v4200 >> 0x3c)
   t29 = (v4209 >> 0x20)
   t30 = (v4211 >> (zext<64>(extract<7:0>(v4202)) & 0x3f))
   t31 = (v4218 ^ v4196)
   t32 = (v4225 * v4187)
   t33 = zext<?>(v4236)
   t34 = concat(extract<63:8>(v4237), (((v4069 == 1) ? 0x1 : 0x0) & ((v4172 == 1) ? 0x1 : 0x0)))
   t35 = concat(extract<63:8>(v4237), 0x0)
   t36 = (v4232 ^ v4041)
   t37 = concat(0x0, ((v4275 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4279)
   t39 = (v5126 ^ v5122)
   t40 = (v5128 * v5122)
   t41 = (v5139 >> 0x3c)
   t42 = (v5148 >> 0x20)
   t43 = (v5150 >> (zext<64>(extract<7:0>(v5141)) & 0x3f))
   t44 = (v5157 ^ v5135)
   t45 = (v5173 ^ v5171)
   t46 = (v5175 * v5171)
   t47 = (v5186 >> 0x3c)
   t48 = (v5195 >> 0x20)
   t49 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
   t50 = (v5164 * v5122)
   t51 = (v5204 ^ v5182)
   t52 = (v5215 * v5171)
   t53 = (v5211 ^ v5222)
   t54 = (v5235 ^ v5233)
   t55 = (v5237 * v5233)
   t56 = (v5248 >> 0x3c)
   t57 = (v5257 >> 0x20)
   t58 = (v5259 >> (zext<64>(extract<7:0>(v5250)) & 0x3f))
   t59 = (v5273 + v5226)
   t60 = (v5266 ^ v5244)
   t61 = (v5283 * v5233)
   t62 = (v5290 ^ v5222)
   t63 = (v5301 ^ v5294)
   t64 = (v5312 ^ v5310)
   t65 = (v5314 * v5310)
   t66 = (v5325 >> 0x3c)
   t67 = (v5334 >> 0x20)
   t68 = (v5336 >> (zext<64>(extract<7:0>(v5327)) & 0x3f))
   t69 = (v5343 ^ v5321)
   t70 = (v5350 * v5310)
   t71 = (v5357 ^ v5222)
   t72 = (v5368 ^ v5361)
   t73 = (v5370 | v5303)
   t74 = concat(0x0, ((v5389 == 1) ? 0x1 : 0x0))
   t75 = (v5124 ^ v5393)
   t76 = (v5395 * v5393)
   t77 = (v5406 >> 0x3c)
   t78 = (v5415 >> 0x20)
   t79 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
   t80 = (v5424 ^ v5402)
   t81 = (v5431 * v5393)
   t82 = (v5438 ^ v5222)
   t83 = concat(0x0, ((v5464 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v5581)
   t85 = (v5582 * v5275)
   t86 = (v5721 - v5589)
   t87 = (v5723 + 0xbb064)
   t88 = (v5589 + v6030)
   t89 = (v5589 + v5739)
   t90 = (v6053 - v6045)
   t91 = (v6063 + v6055)
   t92 = (v6118 - v6110)
   t93 = (v6243 - v6110)
   t94 = (v6245 - v6141)
   t95 = (v6261 + v6253)
   t96 = (v6273 ^ v6271)
   t97 = (v6275 * v6271)
   t98 = (v6286 >> 0x3c)
   t99 = (v6295 >> 0x20)
  t100 = (v6297 >> (zext<64>(extract<7:0>(v6288)) & 0x3f))
  t101 = (v6317 - v6110)
  t102 = (v6319 - v6315)
  t103 = (v6304 ^ v6282)
  t104 = (v6335 * v6271)
  t105 = (v6342 ^ v4041)
  t106 = (v6346 - v6110)
  t107 = (v6353 - v6141)
  t108 = (v6391 + v6383)
  t109 = (v5739 + v6032)
  t110 = (v6409 + v6315)
  t111 = (v6425 + v6439)
  t112 = (v6479 - v6481)
  t113 = (v6483 + v6470)
  t114 = (v6499 + v6491)
  t115 = (v6517 - v6481)
  t116 = (v6521 - v6511)
  t117 = (v6537 + v6529)
  t118 = (v6481 + v6553)
  t119 = -(v6553)
  t120 = (v6866 - v6862)
  t121 = (v6854 - v6862)
  t122 = zext<?>(v7005)
  t123 = concat(extract<63:8>(v7006), (((v4275 == 1) ? 0x1 : 0x0) & ((v4069 == 1) ? 0x1 : 0x0)))
  t124 = concat(extract<63:8>(v7006), 0x0)
  t125 = (v7330 * v7332)
  t126 = (v7352 - v7348)
  t127 = (v7340 - v7348)
  t128 = (v7471 - v7464)
  t129 = (v7481 + v7473)
  t130 = (v7746 + v6032)
  t131 = (v7945 + v6449)
  t132 = extract<63:56>(v2048)
  t133 = extract<55:48>(v2048)
  t134 = extract<47:40>(v2048)
  t135 = extract<39:32>(v2048)
  t136 = extract<31:24>(v2048)
  t137 = extract<23:16>(v2048)
  t138 = extract<15:8>(v2048)
  t139 = extract<63:56>(v2050)
  t140 = extract<55:48>(v2050)
  t141 = extract<47:40>(v2050)
  t142 = extract<39:32>(v2050)
  t143 = extract<31:24>(v2050)
  t144 = extract<23:16>(v2050)
  t145 = extract<15:8>(v2050)
  t146 = extract<63:56>(v2054)
  t147 = extract<55:48>(v2054)
  t148 = extract<47:40>(v2054)
  t149 = extract<39:32>(v2054)
  t150 = extract<31:24>(v2054)
  t151 = extract<23:16>(v2054)
  t152 = extract<15:8>(v2054)
  t153 = extract<63:56>(v2058)
  t154 = extract<55:48>(v2058)
  t155 = extract<47:40>(v2058)
  t156 = extract<39:32>(v2058)
  t157 = extract<31:24>(v2058)
  t158 = extract<23:16>(v2058)
  t159 = extract<15:8>(v2058)
  t160 = extract<63:56>(v2056)
  t161 = extract<55:48>(v2056)
  t162 = extract<47:40>(v2056)
  t163 = extract<39:32>(v2056)
  t164 = extract<31:24>(v2056)
  t165 = extract<23:16>(v2056)
  t166 = extract<15:8>(v2056)
  t167 = extract<63:56>(v2051)
  t168 = extract<55:48>(v2051)
  t169 = extract<47:40>(v2051)
  t170 = extract<39:32>(v2051)
  t171 = extract<31:24>(v2051)
  t172 = extract<23:16>(v2051)
  t173 = extract<15:8>(v2051)
  t174 = extract<63:56>(v2053)
  t175 = extract<55:48>(v2053)
  t176 = extract<47:40>(v2053)
  t177 = extract<39:32>(v2053)
  t178 = extract<31:24>(v2053)
  t179 = extract<23:16>(v2053)
  t180 = extract<15:8>(v2053)
  t181 = extract<63:56>(v2055)
  t182 = extract<55:48>(v2055)
  t183 = extract<47:40>(v2055)
  t184 = extract<39:32>(v2055)
  t185 = extract<31:24>(v2055)
  t186 = extract<23:16>(v2055)
  t187 = extract<15:8>(v2055)
  t188 = extract<63:56>(v2057)
  t189 = extract<55:48>(v2057)
  t190 = extract<47:40>(v2057)
  t191 = extract<39:32>(v2057)
  t192 = extract<31:24>(v2057)
  t193 = extract<23:16>(v2057)
  t194 = extract<15:8>(v2057)
  t195 = extract<63:56>(v2403)
  t196 = extract<55:48>(v2403)
  t197 = extract<47:40>(v2403)
  t198 = extract<39:32>(v2403)
  t199 = extract<31:24>(v2403)
  t200 = extract<23:16>(v2403)
  t201 = extract<15:8>(v2403)
  t202 = extract<63:56>(v2059)
  t203 = extract<55:48>(v2059)
  t204 = extract<47:40>(v2059)
  t205 = extract<39:32>(v2059)
  t206 = extract<31:24>(v2059)
  t207 = extract<23:16>(v2059)
  t208 = extract<15:8>(v2059)
  t209 = extract<63:56>(v2049)
  t210 = extract<55:48>(v2049)
  t211 = extract<47:40>(v2049)
  t212 = extract<39:32>(v2049)
  t213 = extract<31:24>(v2049)
  t214 = extract<23:16>(v2049)
  t215 = extract<15:8>(v2049)
  t216 = (v4054 - v4061)
  t217 = ((v4069 == 1) ? 0x1 : 0x0)
  t218 = extract<63:56>(v3941)
  t219 = extract<55:48>(v3941)
  t220 = extract<47:40>(v3941)
  t221 = extract<39:32>(v3941)
  t222 = extract<31:24>(v3941)
  t223 = extract<23:16>(v3941)
  t224 = extract<15:8>(v3941)
  t225 = extract<63:56>(v4041)
  t226 = extract<55:48>(v4041)
  t227 = extract<47:40>(v4041)
  t228 = extract<39:32>(v4041)
  t229 = extract<31:24>(v4041)
  t230 = extract<23:16>(v4041)
  t231 = extract<15:8>(v4041)
  t232 = (v4139 - v4157)
  t233 = extract<31:0>(v4071)
  t234 = (v4253 - v4260)
  t235 = extract<31:0>(v4277)
  t236 = ((v4275 == 1) ? 0x1 : 0x0)
  t237 = extract<63:56>(v4399)
  t238 = extract<55:48>(v4399)
  t239 = extract<47:40>(v4399)
  t240 = extract<39:32>(v4399)
  t241 = extract<31:24>(v4399)
  t242 = extract<23:16>(v4399)
  t243 = extract<15:8>(v4399)
  t244 = extract<63:56>(v4427)
  t245 = extract<55:48>(v4427)
  t246 = extract<47:40>(v4427)
  t247 = extract<39:32>(v4427)
  t248 = extract<31:24>(v4427)
  t249 = extract<23:16>(v4427)
  t250 = extract<15:8>(v4427)
  t251 = extract<63:56>(v4453)
  t252 = extract<55:48>(v4453)
  t253 = extract<47:40>(v4453)
  t254 = extract<39:32>(v4453)
  t255 = extract<31:24>(v4453)
  t256 = extract<23:16>(v4453)
  t257 = extract<15:8>(v4453)
  t258 = extract<63:56>(v4466)
  t259 = extract<55:48>(v4466)
  t260 = extract<47:40>(v4466)
  t261 = extract<39:32>(v4466)
  t262 = extract<31:24>(v4466)
  t263 = extract<23:16>(v4466)
  t264 = extract<15:8>(v4466)
  t265 = extract<63:56>(v4518)
  t266 = extract<55:48>(v4518)
  t267 = extract<47:40>(v4518)
  t268 = extract<39:32>(v4518)
  t269 = extract<31:24>(v4518)
  t270 = extract<23:16>(v4518)
  t271 = extract<15:8>(v4518)
  t272 = extract<63:56>(v4531)
  t273 = extract<55:48>(v4531)
  t274 = extract<47:40>(v4531)
  t275 = extract<39:32>(v4531)
  t276 = extract<31:24>(v4531)
  t277 = extract<23:16>(v4531)
  t278 = extract<15:8>(v4531)
  t279 = extract<63:56>(v4544)
  t280 = extract<55:48>(v4544)
  t281 = extract<47:40>(v4544)
  t282 = extract<39:32>(v4544)
  t283 = extract<31:24>(v4544)
  t284 = extract<23:16>(v4544)
  t285 = extract<15:8>(v4544)
  t286 = extract<63:56>(v4557)
  t287 = extract<55:48>(v4557)
  t288 = extract<47:40>(v4557)
  t289 = extract<39:32>(v4557)
  t290 = extract<31:24>(v4557)
  t291 = extract<23:16>(v4557)
  t292 = extract<15:8>(v4557)
  t293 = (v5442 - v5449)
  t294 = (extract<31:0>(v5579) & extract<31:0>(v5391))
  t295 = extract<63:56>(v6032)
  t296 = extract<55:48>(v6032)
  t297 = extract<47:40>(v6032)
  t298 = extract<39:32>(v6032)
  t299 = extract<31:24>(v6032)
  t300 = extract<23:16>(v6032)
  t301 = extract<15:8>(v6032)
  t302 = extract<63:56>(v6449)
  t303 = extract<55:48>(v6449)
  t304 = extract<47:40>(v6449)
  t305 = extract<39:32>(v6449)
  t306 = extract<31:24>(v6449)
  t307 = extract<23:16>(v6449)
  t308 = extract<15:8>(v6449)
  t309 = extract<63:56>(v6583)
  t310 = extract<55:48>(v6583)
  t311 = extract<47:40>(v6583)
  t312 = extract<39:32>(v6583)
  t313 = extract<31:24>(v6583)
  t314 = extract<23:16>(v6583)
  t315 = extract<15:8>(v6583)
  t316 = extract<63:56>(v6615)
  t317 = extract<55:48>(v6615)
  t318 = extract<47:40>(v6615)
  t319 = extract<39:32>(v6615)
  t320 = extract<31:24>(v6615)
  t321 = extract<23:16>(v6615)
  t322 = extract<15:8>(v6615)
  t323 = extract<63:56>(v6829)
  t324 = extract<55:48>(v6829)
  t325 = extract<47:40>(v6829)
  t326 = extract<39:32>(v6829)
  t327 = extract<31:24>(v6829)
  t328 = extract<23:16>(v6829)
  t329 = extract<15:8>(v6829)
  t330 = extract<63:56>(v6922)
  t331 = extract<55:48>(v6922)
  t332 = extract<47:40>(v6922)
  t333 = extract<39:32>(v6922)
  t334 = extract<31:24>(v6922)
  t335 = extract<23:16>(v6922)
  t336 = extract<15:8>(v6922)
  t337 = extract<63:56>(v7276)
  t338 = extract<55:48>(v7276)
  t339 = extract<47:40>(v7276)
  t340 = extract<39:32>(v7276)
  t341 = extract<31:24>(v7276)
  t342 = extract<23:16>(v7276)
  t343 = extract<15:8>(v7276)
  t344 = extract<63:56>(v7311)
  t345 = extract<55:48>(v7311)
  t346 = extract<47:40>(v7311)
  t347 = extract<39:32>(v7311)
  t348 = extract<31:24>(v7311)
  t349 = extract<23:16>(v7311)
  t350 = extract<15:8>(v7311)
  t351 = extract<63:56>(v7408)
  t352 = extract<55:48>(v7408)
  t353 = extract<47:40>(v7408)
  t354 = extract<39:32>(v7408)
  t355 = extract<31:24>(v7408)
  t356 = extract<23:16>(v7408)
  t357 = extract<15:8>(v7408)
  t358 = extract<63:56>(v7443)
  t359 = extract<55:48>(v7443)
  t360 = extract<47:40>(v7443)
  t361 = extract<39:32>(v7443)
  t362 = extract<31:24>(v7443)
  t363 = extract<23:16>(v7443)
  t364 = extract<15:8>(v7443)
  t365 = extract<63:56>(v7754)
  t366 = extract<55:48>(v7754)
  t367 = extract<47:40>(v7754)
  t368 = extract<39:32>(v7754)
  t369 = extract<31:24>(v7754)
  t370 = extract<23:16>(v7754)
  t371 = extract<15:8>(v7754)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140197bf0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141196e8b: mov rbp, rsp
    rbp = v2770;

    // 0x141196e95: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141196e9d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141196ea5: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141196ef2: imul r11, rdx
    r11 = v2879;

    // 0x141196f42: imul rax, rdx
    rax = v2978;

    // 0x141196f58: mov rdi, rdx
    rdi = v3007;

    // 0x141196f8c: add r11, rdx
    r11 = v3069;

    // 0x141196f94: mov rbx, rsi
    rbx = v2794;

    // 0x141196f9a: mov r14, rsi
    r14 = v2794;

    // 0x141196f9d: mov rdx, rsi
    rdx = v2794;

    // 0x141196fb2: mov rax, rcx
    rax = v3125;

    // 0x141196fc0: mov r9, r10
    r9 = v3138;

    // 0x141196fce: add r9, rsi
    r9 = v3151;

    // 0x141196fd1: mov rdi, r9
    rdi = v3155;

    // 0x141196fd4: add r9, rax
    r9 = v3131;

    // 0x141196fe4: add r15, r15
    r15 = v3175;

    // 0x141196ff1: add rax, r9
    rax = v3190;

    // 0x141196ff4: mov r8, rax
    r8 = v3192;

    // 0x141196ff7: sub rax, r15
    rax = v3192;

    // 0x141197015: mov rbx, rdx
    rbx = v3098;

    // 0x141197044: mov r14, r9
    r14 = v3165;

    // 0x141197057: mov rcx, r10
    rcx = v3295;

    // 0x1411970b8: imul rsi, qword ptr [rbp - 0x30]
    rsi = v3481;

    // 0x1411970c7: mov r14, r13
    r14 = v2796;

    // 0x1411970f8: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3007;

    // 0x141197103: add rax, rdi
    rax = v3562;

    // 0x141197114: mov r13, qword ptr [rbp - 0x70]
    r13 = v2794;

    // 0x141197118: mov rsi, r13
    rsi = v3597;

    // 0x14119711b: xor rsi, rax
    rsi = v3595;

    // 0x141197122: mov rcx, rsi
    rcx = v3608;

    // 0x141197129: mov rdx, rsi
    rdx = v3608;

    // 0x141197140: mov rdi, r13
    rdi = v3597;

    // 0x141197143: xor rdi, rsi
    rdi = v3644;

    // 0x14119714a: mov rcx, rdi
    rcx = v3655;

    // 0x141197151: mov r9, rdi
    r9 = v3655;

    // 0x14119718b: mov rdi, r13
    rdi = v3597;

    // 0x14119718e: xor rdi, rax
    rdi = v3735;

    // 0x141197195: mov rcx, rdi
    rcx = v3746;

    // 0x14119719c: mov r9, rdi
    r9 = v3746;

    // 0x1411971d8: mov r9, r13
    r9 = v3597;

    // 0x1411971db: xor r9, rax
    r9 = v3833;

    // 0x1411971e2: mov rcx, r9
    rcx = v3844;

    // 0x1411971e9: mov r10, r9
    r10 = v3844;

    // 0x14119721f: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141197231: mov rbx, rdx
    rbx = v3941;

    // 0x141197234: xor rbx, r9
    rbx = t1;

    // 0x141197237: imul rbx, r9
    rbx = t2;

    // 0x14119723b: mov rcx, rbx
    rcx = v3954;

    // 0x14119723e: shr rcx, 0x3c
    rcx = t3;

    // 0x141197242: mov r10, rbx
    r10 = v3954;

    // 0x141197245: shr r10, 0x20
    r10 = t4;

    // 0x141197249: shr r10, cl
    r10 = t5;

    // 0x14119724c: xor r10, rbx
    r10 = t6;

    // 0x14119724f: imul r10, r9
    r10 = t7;

    // 0x14119725d: mov rbx, rdx
    rbx = v3941;

    // 0x141197260: xor rbx, r9
    rbx = t8;

    // 0x141197263: imul rbx, r9
    rbx = t9;

    // 0x141197267: mov rcx, rbx
    rcx = v4005;

    // 0x14119726a: shr rcx, 0x3c
    rcx = t10;

    // 0x14119726e: mov rax, rbx
    rax = v4005;

    // 0x141197271: shr rax, 0x20
    rax = t11;

    // 0x141197275: shr rax, cl
    rax = t12;

    // 0x141197278: xor rax, rbx
    rax = t13;

    // 0x14119727b: imul rax, r9
    rax = t14;

    // 0x141197285: xor r10, rax
    r10 = t15;

    // 0x141197295: sete r13b
    r13 = t16;

    // 0x1411972a7: mov rbx, rdx
    rbx = v3941;

    // 0x1411972ae: xor rbx, r10
    rbx = t17;

    // 0x1411972b1: imul rbx, r10
    rbx = t18;

    // 0x1411972b5: mov rcx, rbx
    rcx = v4099;

    // 0x1411972b8: shr rcx, 0x3c
    rcx = t19;

    // 0x1411972bc: mov r14, rbx
    r14 = v4099;

    // 0x1411972bf: shr r14, 0x20
    r14 = t20;

    // 0x1411972c3: shr r14, cl
    r14 = t21;

    // 0x1411972c6: xor r14, rbx
    r14 = t22;

    // 0x1411972c9: imul r14, r10
    r14 = t23;

    // 0x1411972cd: xor r14, rax
    r14 = t24;

    // 0x1411972e7: sete r10b
    r10 = t25;

    // 0x1411972fc: xor rdx, rsi
    rdx = t26;

    // 0x1411972ff: imul rdx, rsi
    rdx = t27;

    // 0x141197303: mov rcx, rdx
    rcx = v4196;

    // 0x141197306: shr rcx, 0x3c
    rcx = t28;

    // 0x14119730a: mov r14, rdx
    r14 = v4196;

    // 0x14119730d: shr r14, 0x20
    r14 = t29;

    // 0x141197311: shr r14, cl
    r14 = t30;

    // 0x141197314: xor r14, rdx
    r14 = t31;

    // 0x141197317: imul r14, rsi
    r14 = t32;

    // 0x14119731b: mov ecx, r13d
    rcx = t33;

    // 0x14119731e: and cl, r10b
    rcx = t34;

    // 0x141197321: and cl, r15b
    rcx = t35;

    // 0x141197324: xor r14, rax
    r14 = t36;

    // 0x141197336: sete al
    rax = t37;

    // 0x141197339: mov ebx, eax
    rbx = t38;

    // 0x141197341: or r8, qword ptr [rbp - 0x28]
    r8 = v3733;

    // 0x14119735f: mov rdx, rax
    rdx = v4305;

    // 0x141197362: or rdx, rcx
    rdx = v4323;

    // 0x14119736c: mov rax, qword ptr [rbp - 0x78]
    rax = v2908;

    // 0x141197370: or rax, rdx
    rax = v4338;

    // 0x141197377: or rdi, rax
    rdi = v4296;

    // 0x141197384: imul rax, rdi
    rax = v4383;

    // 0x141197395: imul rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1411973a2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411973aa: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1411973c2: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1411973ce: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1411973dd: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14119740a: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141197419: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141197428: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141197437: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141197450: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3576;

    // 0x141197462: mov r11, qword ptr [rbp - 0x58]
    r11 = v2796;

    // 0x141197469: mov r8, qword ptr [rbp - 0x20]
    r8 = v2839;

    // 0x14119746d: mov rcx, r8
    rcx = v4596;

    // 0x141197480: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2824;

    // 0x141197484: imul rdx, rdi
    rdx = v4610;

    // 0x141197488: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2792;

    // 0x1411974ae: mov rax, r8
    rax = v4596;

    // 0x1411974c1: mov rdx, rdi
    rdx = v4618;

    // 0x1411974c4: imul rcx, rdi
    rcx = v4667;

    // 0x1411974e6: mov rax, r8
    rax = v4596;

    // 0x1411974f9: imul rcx, rdx
    rcx = v4740;

    // 0x141197514: mov rax, r8
    rax = v4596;

    // 0x141197527: imul rcx, rdx
    rcx = v4800;

    // 0x14119753e: mov rax, r8
    rax = v4596;

    // 0x141197551: imul rcx, rdx
    rcx = v4849;

    // 0x141197568: mov rax, r8
    rax = v4596;

    // 0x14119757b: imul rcx, rdx
    rcx = v4898;

    // 0x141197592: mov rax, r8
    rax = v4596;

    // 0x1411975a5: imul rcx, rdx
    rcx = v4947;

    // 0x1411975bc: mov rax, r8
    rax = v4596;

    // 0x1411975cf: mov rax, rdx
    rax = v4675;

    // 0x1411975d2: imul rcx, rdx
    rcx = v4996;

    // 0x141197606: imul rdx, rax
    rdx = v5054;

    // 0x14119760a: mov rax, r8
    rax = v4596;

    // 0x141197626: imul rcx, qword ptr [rbp - 0x30]
    rcx = v5086;

    // 0x141197638: mov r14, qword ptr [rbp - 0x68]
    r14 = v3941;

    // 0x14119763c: mov r11, r14
    r11 = v5124;

    // 0x14119763f: xor r11, r8
    r11 = t39;

    // 0x141197642: imul r11, r8
    r11 = t40;

    // 0x141197646: mov rcx, r11
    rcx = v5135;

    // 0x141197649: shr rcx, 0x3c
    rcx = t41;

    // 0x14119764d: mov rdx, r11
    rdx = v5135;

    // 0x141197650: shr rdx, 0x20
    rdx = t42;

    // 0x141197654: shr rdx, cl
    rdx = t43;

    // 0x141197657: xor rdx, r11
    rdx = t44;

    // 0x141197664: mov r11, r14
    r11 = v5124;

    // 0x141197667: xor r11, rax
    r11 = t45;

    // 0x14119766a: imul r11, rax
    r11 = t46;

    // 0x14119766e: mov rcx, r11
    rcx = v5182;

    // 0x141197671: shr rcx, 0x3c
    rcx = t47;

    // 0x141197675: mov rsi, r11
    rsi = v5182;

    // 0x141197678: shr rsi, 0x20
    rsi = t48;

    // 0x14119767c: shr rsi, cl
    rsi = t49;

    // 0x14119767f: imul rdx, r8
    rdx = t50;

    // 0x141197683: xor rsi, r11
    rsi = t51;

    // 0x141197686: imul rsi, rax
    rsi = t52;

    // 0x14119768a: xor rdx, rsi
    rdx = t53;

    // 0x141197697: mov rax, r14
    rax = v5124;

    // 0x14119769a: xor rax, r8
    rax = t54;

    // 0x14119769d: imul rax, r8
    rax = t55;

    // 0x1411976a1: mov rcx, rax
    rcx = v5244;

    // 0x1411976a4: shr rcx, 0x3c
    rcx = t56;

    // 0x1411976a8: mov r11, rax
    r11 = v5244;

    // 0x1411976ab: shr r11, 0x20
    r11 = t57;

    // 0x1411976af: shr r11, cl
    r11 = t58;

    // 0x1411976bc: add r15, rdx
    r15 = t59;

    // 0x1411976bf: xor r11, rax
    r11 = t60;

    // 0x1411976c2: imul r11, r8
    r11 = t61;

    // 0x1411976c6: xor r11, rsi
    r11 = t62;

    // 0x1411976d3: xor rax, r11
    rax = t63;

    // 0x1411976e0: mov r8, r14
    r8 = v5124;

    // 0x1411976e3: xor r8, rdx
    r8 = t64;

    // 0x1411976e6: imul r8, rdx
    r8 = t65;

    // 0x1411976ea: mov rcx, r8
    rcx = v5321;

    // 0x1411976ed: shr rcx, 0x3c
    rcx = t66;

    // 0x1411976f1: mov r11, r8
    r11 = v5321;

    // 0x1411976f4: shr r11, 0x20
    r11 = t67;

    // 0x1411976f8: shr r11, cl
    r11 = t68;

    // 0x1411976fb: xor r11, r8
    r11 = t69;

    // 0x1411976fe: imul r11, rdx
    r11 = t70;

    // 0x141197702: xor r11, rsi
    r11 = t71;

    // 0x14119770f: xor rcx, r11
    rcx = t72;

    // 0x141197714: or rcx, rax
    rcx = t73;

    // 0x141197717: sete dl
    rdx = t74;

    // 0x141197724: xor r14, rax
    r14 = t75;

    // 0x141197727: imul r14, rax
    r14 = t76;

    // 0x14119772b: mov rcx, r14
    rcx = v5402;

    // 0x14119772e: shr rcx, 0x3c
    rcx = t77;

    // 0x141197732: mov r8, r14
    r8 = v5402;

    // 0x141197735: shr r8, 0x20
    r8 = t78;

    // 0x141197739: shr r8, cl
    r8 = t79;

    // 0x14119773c: xor r8, r14
    r8 = t80;

    // 0x14119773f: imul r8, rax
    r8 = t81;

    // 0x141197743: xor r8, rsi
    r8 = t82;

    // 0x141197760: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4689;

    // 0x141197779: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4760;

    // 0x1411977f9: sete r11b
    r11 = t83;

    // 0x1411977fd: and r11d, edx
    r11 = t84;

    // 0x141197800: imul r11, r15
    r11 = t85;

    // 0x14119780e: mov rdi, rax
    rdi = v5577;

    // 0x141197811: xor rdi, rsi
    rdi = v5593;

    // 0x141197818: mov rcx, rdi
    rcx = v5604;

    // 0x14119781f: mov rdx, rdi
    rdx = v5604;

    // 0x141197833: mov r9, rax
    r9 = v5577;

    // 0x141197836: mov r10, rax
    r10 = v5577;

    // 0x141197839: xor r9, r8
    r9 = v5633;

    // 0x141197840: mov rcx, r9
    rcx = v5646;

    // 0x141197847: mov rax, r9
    rax = v5646;

    // 0x14119785f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2796;

    // 0x141197865: mov r14, qword ptr [rbp - 0x60]
    r14 = v2824;

    // 0x14119787a: sub r13, r11
    r13 = t86;

    // 0x14119787d: add r13, 0xbb064
    r13 = t87;

    // 0x141197884: imul r13, rcx
    r13 = v5731;

    // 0x1411978ad: mov r8, r10
    r8 = v5637;

    // 0x1411978b0: xor r8, rdx
    r8 = v5778;

    // 0x1411978b7: mov rcx, r8
    rcx = v5789;

    // 0x1411978be: mov r9, r8
    r9 = v5789;

    // 0x1411978f1: mov r8, r10
    r8 = v5637;

    // 0x1411978fb: xor r8, rdx
    r8 = v5852;

    // 0x141197902: mov rcx, r8
    rcx = v5874;

    // 0x141197909: mov r9, r8
    r9 = v5874;

    // 0x141197945: xor r10, r8
    r10 = v5963;

    // 0x14119794c: mov rcx, r10
    rcx = v5972;

    // 0x141197953: mov rdx, r10
    rdx = v5972;

    // 0x14119796e: mov rax, qword ptr [rbp - 0x28]
    rax = v4414;

    // 0x141197972: lea r8, [r11 + rax]
    r8 = t88;

    // 0x14119797d: add r11, r13
    r11 = t89;

    // 0x141197980: mov rcx, rdx
    rcx = v6012;

    // 0x141197983: sub rcx, r11
    rcx = t90;

    // 0x141197990: add rsi, rcx
    rsi = t91;

    // 0x1411979a3: mov r9, rdi
    r9 = v5697;

    // 0x1411979a6: mov rax, qword ptr [rbp - 0x30]
    rax = v2938;

    // 0x1411979ac: add r11, rsi
    r11 = v6045;

    // 0x1411979b9: sub r10, r11
    r10 = t92;

    // 0x1411979c6: imul r10, rcx
    r10 = v6120;

    // 0x1411979ca: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3813;

    // 0x1411979dd: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3915;

    // 0x1411979f0: mov r14, qword ptr [rbp - 0x70]
    r14 = v2794;

    // 0x1411979f4: xor r14, rbx
    r14 = v6174;

    // 0x1411979fb: mov rcx, r14
    rcx = v6185;

    // 0x141197a02: mov rax, r14
    rax = v6185;

    // 0x141197a1b: mov rcx, rax
    rcx = v6225;

    // 0x141197a1e: sub rcx, r11
    rcx = t93;

    // 0x141197a21: sub rcx, r10
    rcx = t94;

    // 0x141197a2e: add rbx, rcx
    rbx = t95;

    // 0x141197a3b: mov rax, qword ptr [rbp - 0x68]
    rax = v3941;

    // 0x141197a3f: xor rax, r15
    rax = t96;

    // 0x141197a42: imul rax, r15
    rax = t97;

    // 0x141197a46: mov rcx, rax
    rcx = v6282;

    // 0x141197a49: shr rcx, 0x3c
    rcx = t98;

    // 0x141197a4d: mov r12, rax
    r12 = v6282;

    // 0x141197a50: shr r12, 0x20
    r12 = t99;

    // 0x141197a54: shr r12, cl
    r12 = t100;

    // 0x141197a5b: lea rdx, [r10 + rbx]
    rdx = v6141;

    // 0x141197a69: sub r14, r11
    r14 = t101;

    // 0x141197a6c: sub r14, rdx
    r14 = t102;

    // 0x141197a6f: xor r12, rax
    r12 = t103;

    // 0x141197a72: imul r12, r15
    r12 = t104;

    // 0x141197a76: xor r12, qword ptr [rbp - 0x110]
    r12 = t105;

    // 0x141197a7d: sub r12, r11
    r12 = t106;

    // 0x141197a80: sub r12, r10
    r12 = t107;

    // 0x141197a83: sub r12, rbx
    r12 = v6361;

    // 0x141197a86: mov r15, qword ptr [rbp - 0x98]
    r15 = v4323;

    // 0x141197a91: sub r12, r14
    r12 = v6369;

    // 0x141197a9e: add rax, r12
    rax = t108;

    // 0x141197aa1: add r13, r8
    r13 = t109;

    // 0x141197aa4: add r13, rsi
    r13 = v6401;

    // 0x141197aa7: add r13, rdx
    r13 = t110;

    // 0x141197aaa: add r13, r14
    r13 = v6417;

    // 0x141197aad: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4305;

    // 0x141197ac2: add r13, rcx
    r13 = t111;

    // 0x141197ac5: add r13, rax
    r13 = v6441;

    // 0x141197ad9: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4479;

    // 0x141197ae0: mov rcx, rdx
    rcx = v6477;

    // 0x141197ae3: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4427;

    // 0x141197aea: sub rcx, rsi
    rcx = t112;

    // 0x141197aed: add rcx, rax
    rcx = t113;

    // 0x141197afa: add rax, rcx
    rax = t114;

    // 0x141197afd: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6128;

    // 0x141197b04: imul rax, r9
    rax = v6501;

    // 0x141197b16: sub rcx, rsi
    rcx = t115;

    // 0x141197b19: sub rcx, rax
    rcx = t116;

    // 0x141197b26: add rdx, rcx
    rdx = t117;

    // 0x141197b29: mov r14, rdi
    r14 = v6167;

    // 0x141197b30: add rdx, rax
    rdx = v6511;

    // 0x141197b33: add rsi, rdx
    rsi = t118;

    // 0x141197b36: neg rdx
    rdx = t119;

    // 0x141197b39: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4338;

    // 0x141197b44: add rdx, rsi
    rdx = v6561;

    // 0x141197b47: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x141197b55: mov rax, qword ptr [rbp - 0x118]
    rax = v4399;

    // 0x141197b6e: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4440;

    // 0x141197b75: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5532;

    // 0x141197b7c: sub rsi, r11
    rsi = v6638;

    // 0x141197b7f: mov r10, qword ptr [rbp - 0x20]
    r10 = v6075;

    // 0x141197b83: mov rbx, r10
    rbx = v6650;

    // 0x141197b86: mov r13, qword ptr [rbp - 0x18]
    r13 = v5703;

    // 0x141197b8a: or rbx, r13
    rbx = v6654;

    // 0x141197b94: mov rdi, r9
    rdi = v6509;

    // 0x141197b97: mov rcx, r14
    rcx = v6547;

    // 0x141197b9a: or rcx, rbx
    rcx = v6674;

    // 0x141197b9d: mov rdx, rsi
    rdx = v6642;

    // 0x141197ba0: mov r9, rsi
    r9 = v6642;

    // 0x141197ba3: imul rdx, rcx
    rdx = v6692;

    // 0x141197ba7: mov rsi, rax
    rsi = v6630;

    // 0x141197baa: sub rsi, r11
    rsi = v6700;

    // 0x141197bad: add r11, rdx
    r11 = v6696;

    // 0x141197bba: add r11, rsi
    r11 = v6710;

    // 0x141197bbd: mov rdx, r9
    rdx = v6726;

    // 0x141197bc0: sub rdx, rsi
    rdx = v6746;

    // 0x141197bc7: add rdx, r11
    rdx = v6738;

    // 0x141197bca: mov r9, qword ptr [rbp - 0x90]
    r9 = v2673;

    // 0x141197bd5: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4453;

    // 0x141197bdc: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5562;

    // 0x141197be3: sub rdx, rsi
    rdx = v6781;

    // 0x141197be6: mov r11, r13
    r11 = v6654;

    // 0x141197be9: or r11, rdi
    r11 = v6793;

    // 0x141197bec: or r11, r14
    r11 = v6795;

    // 0x141197bef: mov r13, r14
    r13 = v6547;

    // 0x141197bf2: or r11, r8
    r11 = v6802;

    // 0x141197bf5: or r11, r10
    r11 = v6811;

    // 0x141197bf8: imul rdx, r11
    rdx = v6785;

    // 0x141197bfc: add rdx, rsi
    rdx = v6825;

    // 0x141197c03: mov r14, r9
    r14 = v6768;

    // 0x141197c06: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4466;

    // 0x141197c0d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5517;

    // 0x141197c14: sub rsi, rdx
    rsi = v6850;

    // 0x141197c17: imul rcx, rsi
    rcx = v6854;

    // 0x141197c1b: sub rax, rdx
    rax = v6630;

    // 0x141197c1e: add rdx, rcx
    rdx = v6862;

    // 0x141197c21: sub rax, rcx
    rax = t120;

    // 0x141197c24: sub rsi, rcx
    rsi = t121;

    // 0x141197c2b: add rdx, rax
    rdx = v6874;

    // 0x141197c2e: sub rsi, rax
    rsi = v6890;

    // 0x141197c35: add rsi, rdx
    rsi = v6902;

    // 0x141197c49: mov r8, qword ptr [rbp - 0x148]
    r8 = v4505;

    // 0x141197c50: sub r8, r15
    r8 = v6945;

    // 0x141197c58: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4492;

    // 0x141197c5f: sbb rcx, r9
    rcx = v6957;

    // 0x141197c69: mov rax, qword ptr [rbp - 0x60]
    rax = v2824;

    // 0x141197c6d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2938;

    // 0x141197c81: mov esi, dword ptr [rbp - 0x84]
    rsi = t122;

    // 0x141197c87: and sil, byte ptr [rbp - 2]
    rsi = t123;

    // 0x141197c8b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3007;

    // 0x141197c94: and sil, al
    rsi = t124;

    // 0x141197c9b: mov rax, qword ptr [rbp - 0x158]
    rax = v4174;

    // 0x141197ca7: mov r12, qword ptr [rbp - 0x58]
    r12 = v2796;

    // 0x141197cbd: add rdx, rcx
    rdx = v7074;

    // 0x141197cc0: add rax, r15
    rax = v6943;

    // 0x141197cd4: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5637;

    // 0x141197cdb: mov rax, r8
    rax = v7129;

    // 0x141197cde: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2794;

    // 0x141197ce2: sub rax, rsi
    rax = v7131;

    // 0x141197cea: add rsi, rax
    rsi = v7143;

    // 0x141197cf7: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3453;

    // 0x141197d02: sub rdx, rsi
    rdx = v7157;

    // 0x141197d05: imul rdx, rdi
    rdx = v7163;

    // 0x141197d09: sub rcx, rsi
    rcx = v7159;

    // 0x141197d0c: add rsi, rdx
    rsi = v7171;

    // 0x141197d12: add rdx, rax
    rdx = v7171;

    // 0x141197d19: add rsi, rcx
    rsi = v7183;

    // 0x141197d1c: add rdx, rcx
    rdx = v7199;

    // 0x141197d22: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4338;

    // 0x141197d2d: add rdx, rsi
    rdx = v7211;

    // 0x141197d37: mov rax, qword ptr [rbp - 0x160]
    rax = v4518;

    // 0x141197d3e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5547;

    // 0x141197d45: sub rax, rcx
    rax = v7260;

    // 0x141197d48: imul rax, r11
    rax = v7264;

    // 0x141197d4c: add rax, rcx
    rax = v7272;

    // 0x141197d56: mov rax, qword ptr [rbp - 0x168]
    rax = v4531;

    // 0x141197d5d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5487;

    // 0x141197d61: sub rax, rcx
    rax = v7295;

    // 0x141197d64: imul rax, r11
    rax = v7299;

    // 0x141197d68: add rax, rcx
    rax = v7307;

    // 0x141197d7c: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4544;

    // 0x141197d83: imul rax, rcx
    rax = t125;

    // 0x141197d87: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5470;

    // 0x141197d8e: sub rcx, rdx
    rcx = v7332;

    // 0x141197d91: imul rbx, rcx
    rbx = v7340;

    // 0x141197d95: sub rax, rdx
    rax = v7334;

    // 0x141197d98: add rdx, rbx
    rdx = v7348;

    // 0x141197d9b: sub rax, rbx
    rax = t126;

    // 0x141197d9e: sub rcx, rbx
    rcx = t127;

    // 0x141197da5: add rdx, rax
    rdx = v7360;

    // 0x141197da8: sub rcx, rax
    rcx = v7376;

    // 0x141197daf: add rcx, rdx
    rcx = v7388;

    // 0x141197db9: mov rax, qword ptr [rbp - 0x68]
    rax = v3941;

    // 0x141197dbd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5502;

    // 0x141197dc1: sub rax, rcx
    rax = v7427;

    // 0x141197dc4: imul rax, r11
    rax = v7431;

    // 0x141197dc8: add rax, rcx
    rax = v7439;

    // 0x141197ddf: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4557;

    // 0x141197de6: sub rcx, rax
    rcx = t128;

    // 0x141197df3: add rdx, rcx
    rdx = t129;

    // 0x141197e0e: or rsi, r13
    rsi = v6809;

    // 0x141197e11: or rsi, qword ptr [rbp - 0x78]
    rsi = v4358;

    // 0x141197e26: add rdx, rsi
    rdx = v7527;

    // 0x141197e30: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4414;

    // 0x141197e34: mov rdx, r8
    rdx = v7129;

    // 0x141197e37: sub rsi, r8
    rsi = v7560;

    // 0x141197e47: mov r10, qword ptr [rbp - 0x18]
    r10 = v5703;

    // 0x141197e4b: imul rax, r10
    rax = v7574;

    // 0x141197e4f: add rdx, rax
    rdx = v7584;

    // 0x141197e52: mov r11, rdx
    r11 = v7588;

    // 0x141197e7a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6075;

    // 0x141197e82: sub rsi, rax
    rsi = v7598;

    // 0x141197e8c: sub rsi, rdx
    rsi = v7640;

    // 0x141197e8f: mov r9, rsi
    r9 = v7660;

    // 0x141197e9f: add rax, r11
    rax = v7596;

    // 0x141197ea2: add rax, rdx
    rax = v7680;

    // 0x141197ea5: mov r9, qword ptr [rbp - 0x98]
    r9 = v4323;

    // 0x141197eb0: add rax, rsi
    rax = v7688;

    // 0x141197ed8: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4479;

    // 0x141197ee2: add rax, qword ptr [rbp - 0xe8]
    rax = t130;

    // 0x141197efa: imul rax, r10
    rax = v7773;

    // 0x141197f08: imul r10, rcx
    r10 = v7779;

    // 0x141197f24: sub r10, rcx
    r10 = v7781;

    // 0x141197f34: imul rdx, rdi
    rdx = v7817;

    // 0x141197f4c: sub r10, rsi
    r10 = v7829;

    // 0x141197f60: sub r10, r8
    r10 = v7851;

    // 0x141197f7b: add rax, rcx
    rax = v7895;

    // 0x141197f81: add rax, rsi
    rax = v7911;

    // 0x141197f84: add rax, r8
    rax = v7919;

    // 0x141197f87: add rax, r9
    rax = v7927;

    // 0x141197f97: add rcx, qword ptr [rbp - 0x40]
    rcx = t131;

    // 0x141197f9b: mov r12, r14
    r12 = v6848;

    // 0x141197fa5: pop rbp
    rbp = v2057;

    // 0x1403c2861: mov rsp, r12
    rsp = v7961;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6583;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6615;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6760;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6829;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6922;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7241;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7276;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7311;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7408;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7443;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7541;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c2871: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t132;
    *(uint8_t*)0x7fff001fee4e = t133;
    *(uint8_t*)0x7fff001fee4d = t134;
    *(uint8_t*)0x7fff001fee4c = t135;
    *(uint8_t*)0x7fff001fee4b = t136;
    *(uint8_t*)0x7fff001fee4a = t137;
    *(uint8_t*)0x7fff001fee49 = t138;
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
    *(uint8_t*)0x7fff001fee77 = t139;
    *(uint8_t*)0x7fff001fee76 = t140;
    *(uint8_t*)0x7fff001fee75 = t141;
    *(uint8_t*)0x7fff001fee74 = t142;
    *(uint8_t*)0x7fff001fee73 = t143;
    *(uint8_t*)0x7fff001fee72 = t144;
    *(uint8_t*)0x7fff001fee71 = t145;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t146;
    *(uint8_t*)0x7fff001fee96 = t147;
    *(uint8_t*)0x7fff001fee95 = t148;
    *(uint8_t*)0x7fff001fee94 = t149;
    *(uint8_t*)0x7fff001fee93 = t150;
    *(uint8_t*)0x7fff001fee92 = t151;
    *(uint8_t*)0x7fff001fee91 = t152;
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
    *(uint8_t*)0x7fff001feecf = t153;
    *(uint8_t*)0x7fff001feece = t154;
    *(uint8_t*)0x7fff001feecd = t155;
    *(uint8_t*)0x7fff001feecc = t156;
    *(uint8_t*)0x7fff001feecb = t157;
    *(uint8_t*)0x7fff001feeca = t158;
    *(uint8_t*)0x7fff001feec9 = t159;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t160;
    *(uint8_t*)0x7fff001fee26 = t161;
    *(uint8_t*)0x7fff001fee25 = t162;
    *(uint8_t*)0x7fff001fee24 = t163;
    *(uint8_t*)0x7fff001fee23 = t164;
    *(uint8_t*)0x7fff001fee22 = t165;
    *(uint8_t*)0x7fff001fee21 = t166;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t167;
    *(uint8_t*)0x7fff001fef2e = t168;
    *(uint8_t*)0x7fff001fef2d = t169;
    *(uint8_t*)0x7fff001fef2c = t170;
    *(uint8_t*)0x7fff001fef2b = t171;
    *(uint8_t*)0x7fff001fef2a = t172;
    *(uint8_t*)0x7fff001fef29 = t173;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t174;
    *(uint8_t*)0x7fff001fef3e = t175;
    *(uint8_t*)0x7fff001fef3d = t176;
    *(uint8_t*)0x7fff001fef3c = t177;
    *(uint8_t*)0x7fff001fef3b = t178;
    *(uint8_t*)0x7fff001fef3a = t179;
    *(uint8_t*)0x7fff001fef39 = t180;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t181;
    *(uint8_t*)0x7fff001fef46 = t182;
    *(uint8_t*)0x7fff001fef45 = t183;
    *(uint8_t*)0x7fff001fef44 = t184;
    *(uint8_t*)0x7fff001fef43 = t185;
    *(uint8_t*)0x7fff001fef42 = t186;
    *(uint8_t*)0x7fff001fef41 = t187;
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
    *(uint8_t*)0x7fff001fef67 = t188;
    *(uint8_t*)0x7fff001fef66 = t189;
    *(uint8_t*)0x7fff001fef65 = t190;
    *(uint8_t*)0x7fff001fef64 = t191;
    *(uint8_t*)0x7fff001fef63 = t192;
    *(uint8_t*)0x7fff001fef62 = t193;
    *(uint8_t*)0x7fff001fef61 = t194;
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
    *(uint8_t*)0x7fff001fef97 = t195;
    *(uint8_t*)0x7fff001fef96 = t196;
    *(uint8_t*)0x7fff001fef95 = t197;
    *(uint8_t*)0x7fff001fef94 = t198;
    *(uint8_t*)0x7fff001fef93 = t199;
    *(uint8_t*)0x7fff001fef92 = t200;
    *(uint8_t*)0x7fff001fef91 = t201;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t202;
    *(uint8_t*)0x7fff001fef9e = t203;
    *(uint8_t*)0x7fff001fef9d = t204;
    *(uint8_t*)0x7fff001fef9c = t205;
    *(uint8_t*)0x7fff001fef9b = t206;
    *(uint8_t*)0x7fff001fef9a = t207;
    *(uint8_t*)0x7fff001fef99 = t208;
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
    *(uint8_t*)0x7fff001fefb7 = t209;
    *(uint8_t*)0x7fff001fefb6 = t210;
    *(uint8_t*)0x7fff001fefb5 = t211;
    *(uint8_t*)0x7fff001fefb4 = t212;
    *(uint8_t*)0x7fff001fefb3 = t213;
    *(uint8_t*)0x7fff001fefb2 = t214;
    *(uint8_t*)0x7fff001fefb1 = t215;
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

    // 0x1403b327e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140197c01: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140197c12: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141196e8a: push rbp
    *(uint8_t*)0x7fff001fee37 = t188;
    *(uint8_t*)0x7fff001fee36 = t189;
    *(uint8_t*)0x7fff001fee35 = t190;
    *(uint8_t*)0x7fff001fee34 = t191;
    *(uint8_t*)0x7fff001fee33 = t192;
    *(uint8_t*)0x7fff001fee32 = t193;
    *(uint8_t*)0x7fff001fee31 = t194;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141196ec6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x62a9f250cf8b5d60;

    // 0x141196ecc: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2824;

    // 0x141196eda: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2839;

    // 0x141196ede: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x141196f02: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x444732e233fc9915;

    // 0x141196f08: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2908;

    // 0x141196f18: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x444732e233fc9916;

    // 0x141196f1e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2938;

    // 0x141196f52: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd82642ec197a297c;

    // 0x141196f5b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3007;

    // 0x141196fa0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x141197061: cmp rsi, rdi
    *(bytes<0>*)<sym> = v3151;

    // 0x141197068: cmp r10, rdi
    *(bytes<0>*)<sym> = v3295;

    // 0x141197086: cmp r8, r14
    *(bytes<0>*)<sym> = v3313;

    // 0x14119708e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411970a1: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x12;
    *(uint8_t*)0x7fff001fecb6 = 0x6b;
    *(uint8_t*)0x7fff001fecb5 = 0xa3;
    *(uint8_t*)0x7fff001fecb4 = 0x99;
    *(uint8_t*)0x7fff001fecb3 = 0x92;
    *(uint8_t*)0x7fff001fecb2 = 0x84;
    *(uint8_t*)0x7fff001fecb1 = 0x92;
    *(uint64_t*)0x7fff001fecb0 = v3453;

    // 0x1411970ca: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x99;
    *(uint8_t*)0x7fff001fedde = 0x14;
    *(uint8_t*)0x7fff001feddd = 0x87;
    *(uint8_t*)0x7fff001feddc = 0x8a;
    *(uint8_t*)0x7fff001feddb = 0xe3;
    *(uint8_t*)0x7fff001fedda = 0x4b;
    *(uint8_t*)0x7fff001fedd9 = 0xc3;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x1411970d1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3508;

    // 0x141197106: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3576;

    // 0x141197179: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3715;

    // 0x1411971b0: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3684;

    // 0x1411971c3: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x41;
    *(uint8_t*)0x7fff001fed06 = 0x94;
    *(uint8_t*)0x7fff001fed05 = 0x5d;
    *(uint8_t*)0x7fff001fed04 = 0xa4;
    *(uint8_t*)0x7fff001fed03 = 0x27;
    *(uint8_t*)0x7fff001fed02 = 0xb0;
    *(uint8_t*)0x7fff001fed01 = 0x8a;
    *(uint64_t*)0x7fff001fed00 = v3813;

    // 0x14119720b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb2edb5963cf7f578;

    // 0x141197211: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3915;

    // 0x14119721b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3928;

    // 0x141197292: cmp r10, rcx
    *(bytes<0>*)<sym> = t216;

    // 0x141197299: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t217;
    *(uint8_t*)0x7fff001fee2e = t217;

    // 0x1411972aa: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t218;
    *(uint8_t*)0x7fff001fedce = t219;
    *(uint8_t*)0x7fff001fedcd = t220;
    *(uint8_t*)0x7fff001fedcc = t221;
    *(uint8_t*)0x7fff001fedcb = t222;
    *(uint8_t*)0x7fff001fedca = t223;
    *(uint8_t*)0x7fff001fedc9 = t224;
    *(uint64_t*)0x7fff001fedc8 = v3941;

    // 0x1411972d0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t225;
    *(uint8_t*)0x7fff001fed26 = t226;
    *(uint8_t*)0x7fff001fed25 = t227;
    *(uint8_t*)0x7fff001fed24 = t228;
    *(uint8_t*)0x7fff001fed23 = t229;
    *(uint8_t*)0x7fff001fed22 = t230;
    *(uint8_t*)0x7fff001fed21 = t231;
    *(uint64_t*)0x7fff001fed20 = v4041;

    // 0x1411972e4: cmp r14, rcx
    *(bytes<0>*)<sym> = t232;

    // 0x1411972eb: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4174;

    // 0x14119731b: mov ecx, r13d
    *(bytes<0>*)<sym> = t233;

    // 0x141197333: cmp r14, r10
    *(bytes<0>*)<sym> = t234;

    // 0x141197339: mov ebx, eax
    *(bytes<0>*)<sym> = t235;

    // 0x14119733b: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t236;
    *(uint32_t*)0x7fff001fedac = t235;

    // 0x14119734d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4305;

    // 0x141197358: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4323;

    // 0x141197365: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4338;

    // 0x141197373: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4358;

    // 0x14119739b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t237;
    *(uint8_t*)0x7fff001fed1e = t238;
    *(uint8_t*)0x7fff001fed1d = t239;
    *(uint8_t*)0x7fff001fed1c = t240;
    *(uint8_t*)0x7fff001fed1b = t241;
    *(uint8_t*)0x7fff001fed1a = t242;
    *(uint8_t*)0x7fff001fed19 = t243;
    *(uint64_t*)0x7fff001fed18 = v4399;

    // 0x1411973a6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xee;
    *(uint8_t*)0x7fff001fee0e = 0x9e;
    *(uint8_t*)0x7fff001fee0d = 0xa8;
    *(uint8_t*)0x7fff001fee0c = 0xa;
    *(uint8_t*)0x7fff001fee0b = 0x8e;
    *(uint8_t*)0x7fff001fee0a = 0xf0;
    *(uint8_t*)0x7fff001fee09 = 0x75;
    *(uint64_t*)0x7fff001fee08 = v4414;

    // 0x1411973af: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t244;
    *(uint8_t*)0x7fff001fed2e = t245;
    *(uint8_t*)0x7fff001fed2d = t246;
    *(uint8_t*)0x7fff001fed2c = t247;
    *(uint8_t*)0x7fff001fed2b = t248;
    *(uint8_t*)0x7fff001fed2a = t249;
    *(uint8_t*)0x7fff001fed29 = t250;
    *(uint64_t*)0x7fff001fed28 = v4427;

    // 0x1411973bb: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v4440;

    // 0x1411973c7: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t251;
    *(uint8_t*)0x7fff001fecfe = t252;
    *(uint8_t*)0x7fff001fecfd = t253;
    *(uint8_t*)0x7fff001fecfc = t254;
    *(uint8_t*)0x7fff001fecfb = t255;
    *(uint8_t*)0x7fff001fecfa = t256;
    *(uint8_t*)0x7fff001fecf9 = t257;
    *(uint64_t*)0x7fff001fecf8 = v4453;

    // 0x1411973d6: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t258;
    *(uint8_t*)0x7fff001fecf6 = t259;
    *(uint8_t*)0x7fff001fecf5 = t260;
    *(uint8_t*)0x7fff001fecf4 = t261;
    *(uint8_t*)0x7fff001fecf3 = t262;
    *(uint8_t*)0x7fff001fecf2 = t263;
    *(uint8_t*)0x7fff001fecf1 = t264;
    *(uint64_t*)0x7fff001fecf0 = v4466;

    // 0x1411973e5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v4479;

    // 0x1411973f4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4492;

    // 0x141197403: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4505;

    // 0x141197412: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t265;
    *(uint8_t*)0x7fff001fecd6 = t266;
    *(uint8_t*)0x7fff001fecd5 = t267;
    *(uint8_t*)0x7fff001fecd4 = t268;
    *(uint8_t*)0x7fff001fecd3 = t269;
    *(uint8_t*)0x7fff001fecd2 = t270;
    *(uint8_t*)0x7fff001fecd1 = t271;
    *(uint64_t*)0x7fff001fecd0 = v4518;

    // 0x141197421: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t272;
    *(uint8_t*)0x7fff001fecce = t273;
    *(uint8_t*)0x7fff001feccd = t274;
    *(uint8_t*)0x7fff001feccc = t275;
    *(uint8_t*)0x7fff001feccb = t276;
    *(uint8_t*)0x7fff001fecca = t277;
    *(uint8_t*)0x7fff001fecc9 = t278;
    *(uint64_t*)0x7fff001fecc8 = v4531;

    // 0x141197430: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t279;
    *(uint8_t*)0x7fff001fecc6 = t280;
    *(uint8_t*)0x7fff001fecc5 = t281;
    *(uint8_t*)0x7fff001fecc4 = t282;
    *(uint8_t*)0x7fff001fecc3 = t283;
    *(uint8_t*)0x7fff001fecc2 = t284;
    *(uint8_t*)0x7fff001fecc1 = t285;
    *(uint64_t*)0x7fff001fecc0 = v4544;

    // 0x14119743f: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t286;
    *(uint8_t*)0x7fff001fecbe = t287;
    *(uint8_t*)0x7fff001fecbd = t288;
    *(uint8_t*)0x7fff001fecbc = t289;
    *(uint8_t*)0x7fff001fecbb = t290;
    *(uint8_t*)0x7fff001fecba = t291;
    *(uint8_t*)0x7fff001fecb9 = t292;
    *(uint64_t*)0x7fff001fecb8 = v4557;

    // 0x141197454: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001ff00f = 0x12;
    *(uint8_t*)0x7fff001ff00e = 0x6b;
    *(uint8_t*)0x7fff001ff00d = 0xa3;
    *(uint8_t*)0x7fff001ff00c = 0x99;
    *(uint8_t*)0x7fff001ff00b = 0x92;
    *(uint8_t*)0x7fff001ff00a = 0x84;
    *(uint8_t*)0x7fff001ff009 = 0x92;
    *(uint64_t*)0x7fff001ff008 = v4572;

    // 0x1411974ce: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4689;

    // 0x1411974d2: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x141197503: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4760;

    // 0x141197753: cmp r8, rax
    *(bytes<0>*)<sym> = t293;

    // 0x141197768: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5470;

    // 0x141197781: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5487;

    // 0x141197793: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5502;

    // 0x1411977a5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5517;

    // 0x1411977ba: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5532;

    // 0x1411977cf: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5547;

    // 0x1411977e4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5562;

    // 0x1411977fd: and r11d, edx
    *(bytes<0>*)<sym> = t294;

    // 0x14119786c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5703;

    // 0x141197897: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x318ccb548fc8fa45;

    // 0x1411978a0: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1411978dc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb977906059ab7907;

    // 0x1411978e3: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1411978f4: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5637;

    // 0x14119792f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x59f188639118f33;

    // 0x141197938: mov dword ptr [rbp - 0x7c], edx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x141197967: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x7a;
    *(uint8_t*)0x7fff001fed46 = 0x32;
    *(uint8_t*)0x7fff001fed45 = 0x8e;
    *(uint8_t*)0x7fff001fed44 = 0x6a;
    *(uint8_t*)0x7fff001fed43 = 0xec;
    *(uint8_t*)0x7fff001fed42 = 0xd5;
    *(uint8_t*)0x7fff001fed41 = 0xec;
    *(uint64_t*)0x7fff001fed40 = v6012;

    // 0x141197976: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t295;
    *(uint8_t*)0x7fff001fed4e = t296;
    *(uint8_t*)0x7fff001fed4d = t297;
    *(uint8_t*)0x7fff001fed4c = t298;
    *(uint8_t*)0x7fff001fed4b = t299;
    *(uint8_t*)0x7fff001fed4a = t300;
    *(uint8_t*)0x7fff001fed49 = t301;
    *(uint64_t*)0x7fff001fed48 = v6032;

    // 0x141197999: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6075;

    // 0x1411979bf: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6128;

    // 0x141197a17: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x30;
    *(uint8_t*)0x7fff001fedee = 0xdb;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xf5;
    *(uint8_t*)0x7fff001fedeb = 0x38;
    *(uint8_t*)0x7fff001fedea = 0x5e;
    *(uint8_t*)0x7fff001fede9 = 0x73;
    *(uint64_t*)0x7fff001fede8 = v6225;

    // 0x141197ac8: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t302;
    *(uint8_t*)0x7fff001fedf6 = t303;
    *(uint8_t*)0x7fff001fedf5 = t304;
    *(uint8_t*)0x7fff001fedf4 = t305;
    *(uint8_t*)0x7fff001fedf3 = t306;
    *(uint8_t*)0x7fff001fedf2 = t307;
    *(uint8_t*)0x7fff001fedf1 = t308;
    *(uint64_t*)0x7fff001fedf0 = v6449;

    // 0x141197b4e: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t302;
    *(uint8_t*)0x7fff001fee46 = t303;
    *(uint8_t*)0x7fff001fee45 = t304;
    *(uint8_t*)0x7fff001fee44 = t305;
    *(uint8_t*)0x7fff001fee43 = t306;
    *(uint8_t*)0x7fff001fee42 = t307;
    *(uint8_t*)0x7fff001fee41 = t308;
    *(uint64_t*)0x7fff001fee40 = v6449;

    // 0x141197b51: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
    *(uint64_t*)0x7fff001fee48 = v6583;

    // 0x141197b5c: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t316;
    *(uint8_t*)0x7fff001fee76 = t317;
    *(uint8_t*)0x7fff001fee75 = t318;
    *(uint8_t*)0x7fff001fee74 = t319;
    *(uint8_t*)0x7fff001fee73 = t320;
    *(uint8_t*)0x7fff001fee72 = t321;
    *(uint8_t*)0x7fff001fee71 = t322;
    *(uint64_t*)0x7fff001fee70 = v6615;

    // 0x141197b8d: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6656;

    // 0x141197bd1: mov qword ptr [r9 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6760;

    // 0x141197bff: mov qword ptr [r9 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t323;
    *(uint8_t*)0x7fff001fee96 = t324;
    *(uint8_t*)0x7fff001fee95 = t325;
    *(uint8_t*)0x7fff001fee94 = t326;
    *(uint8_t*)0x7fff001fee93 = t327;
    *(uint8_t*)0x7fff001fee92 = t328;
    *(uint8_t*)0x7fff001fee91 = t329;
    *(uint64_t*)0x7fff001fee90 = v6829;

    // 0x141197c38: mov qword ptr [r9 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t330;
    *(uint8_t*)0x7fff001feece = t331;
    *(uint8_t*)0x7fff001feecd = t332;
    *(uint8_t*)0x7fff001feecc = t333;
    *(uint8_t*)0x7fff001feecb = t334;
    *(uint8_t*)0x7fff001feeca = t335;
    *(uint8_t*)0x7fff001feec9 = t336;
    *(uint64_t*)0x7fff001feec8 = v6922;

    // 0x141197c81: mov esi, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t235;

    // 0x141197cc6: mov qword ptr [r14 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7091;

    // 0x141197ccd: mov qword ptr [r14 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7099;

    // 0x141197d30: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x12;
    *(uint8_t*)0x7fff001fef36 = 0x6b;
    *(uint8_t*)0x7fff001fef35 = 0xa3;
    *(uint8_t*)0x7fff001fef34 = 0x99;
    *(uint8_t*)0x7fff001fef33 = 0x92;
    *(uint8_t*)0x7fff001fef32 = 0x84;
    *(uint8_t*)0x7fff001fef31 = 0x92;
    *(uint64_t*)0x7fff001fef30 = v7241;

    // 0x141197d4f: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v7276;

    // 0x141197d6b: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t344;
    *(uint8_t*)0x7fff001fef66 = t345;
    *(uint8_t*)0x7fff001fef65 = t346;
    *(uint8_t*)0x7fff001fef64 = t347;
    *(uint8_t*)0x7fff001fef63 = t348;
    *(uint8_t*)0x7fff001fef62 = t349;
    *(uint8_t*)0x7fff001fef61 = t350;
    *(uint64_t*)0x7fff001fef60 = v7311;

    // 0x141197db2: mov qword ptr [r14 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t351;
    *(uint8_t*)0x7fff001fef96 = t352;
    *(uint8_t*)0x7fff001fef95 = t353;
    *(uint8_t*)0x7fff001fef94 = t354;
    *(uint8_t*)0x7fff001fef93 = t355;
    *(uint8_t*)0x7fff001fef92 = t356;
    *(uint8_t*)0x7fff001fef91 = t357;
    *(uint64_t*)0x7fff001fef90 = v7408;

    // 0x141197dcb: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t358;
    *(uint8_t*)0x7fff001fef9e = t359;
    *(uint8_t*)0x7fff001fef9d = t360;
    *(uint8_t*)0x7fff001fef9c = t361;
    *(uint8_t*)0x7fff001fef9b = t362;
    *(uint8_t*)0x7fff001fef9a = t363;
    *(uint8_t*)0x7fff001fef99 = t364;
    *(uint64_t*)0x7fff001fef98 = v7443;

    // 0x141197e29: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7541;

    // 0x141197eb3: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf7;
    *(uint8_t*)0x7fff001fefde = 0x17;
    *(uint8_t*)0x7fff001fefdd = 0x94;
    *(uint8_t*)0x7fff001fefdc = 0x90;
    *(uint8_t*)0x7fff001fefdb = 0x2e;
    *(uint8_t*)0x7fff001fefda = 0xab;
    *(uint8_t*)0x7fff001fefd9 = 0x94;
    *(uint64_t*)0x7fff001fefd8 = v7702;

    // 0x141197ec7: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x6c;
    *(uint8_t*)0x7fff001fefe6 = 0xfb;
    *(uint8_t*)0x7fff001fefe5 = 0x7a;
    *(uint8_t*)0x7fff001fefe4 = 0x8e;
    *(uint8_t*)0x7fff001fefe3 = 0xe5;
    *(uint8_t*)0x7fff001fefe2 = 0xbd;
    *(uint8_t*)0x7fff001fefe1 = 0xbc;
    *(uint64_t*)0x7fff001fefe0 = v7723;

    // 0x141197ee9: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t365;
    *(uint8_t*)0x7fff001fefee = t366;
    *(uint8_t*)0x7fff001fefed = t367;
    *(uint8_t*)0x7fff001fefec = t368;
    *(uint8_t*)0x7fff001fefeb = t369;
    *(uint8_t*)0x7fff001fefea = t370;
    *(uint8_t*)0x7fff001fefe9 = t371;
    *(uint64_t*)0x7fff001fefe8 = v7754;

    // 0x1403c2864: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x1403c2869;

    // 0x1403c2871: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x1403c2875;

    // 0x126ba3999284a90e: add byte ptr [rax], al
    *(uint8_t*)0x126ba39992849236 = 0xfe;
```
