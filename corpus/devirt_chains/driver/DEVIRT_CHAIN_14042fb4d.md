# Devirtualized pseudocode — chain driver_14042fb4d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042fb4d` |
| seed | `0x77f7fb13d45048eb` |
| insns_emulated | `4000` |
| expected_insns | `870` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 803 |
| raw mem_writes | 7276 |
| stmts after lifting | 8079 |
| constant-only writes before fold | 7342 |
| constant-only writes after fold  | 7342 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 6724 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffffffffffffff
   rdx = 0x10
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x17fa
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2796)
    t2 = (v3941 ^ v3939)
    t3 = (v3943 * v3939)
    t4 = (v3954 >> 0x3c)
    t5 = (v3963 >> 0x20)
    t6 = (v3965 >> (zext<64>(extract<7:0>(v3956)) & 0x3f))
    t7 = (v3972 ^ v3950)
    t8 = (v3987 * v3939)
    t9 = (v4000 ^ v3998)
   t10 = (v4002 * v3998)
   t11 = (v4013 >> 0x3c)
   t12 = (v4022 >> 0x20)
   t13 = (v4024 >> (zext<64>(extract<7:0>(v4015)) & 0x3f))
   t14 = (v4031 ^ v4009)
   t15 = (v4049 ^ v4047)
   t16 = (v4051 * v4047)
   t17 = (v4062 >> 0x3c)
   t18 = (v4071 >> 0x20)
   t19 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t20 = (v4045 * v3998)
   t21 = (v4080 ^ v4058)
   t22 = (v4091 * v4047)
   t23 = (v4087 ^ v3994)
   t24 = (v4175 + v4157)
   t25 = (v4098 ^ v3994)
   t26 = concat(extract<63:8>(v4157), ((v4200 == 1) ? 0x1 : 0x0))
   t27 = (v4348 ^ v4346)
   t28 = (v4350 * v4346)
   t29 = (v4361 >> 0x3c)
   t30 = (v4370 >> 0x20)
   t31 = (v4372 >> (zext<64>(extract<7:0>(v4363)) & 0x3f))
   t32 = (v4379 ^ v4357)
   t33 = (v4399 * v4346)
   t34 = (v4406 ^ v3994)
   t35 = concat(0x0, ((v4432 == 1) ? 0x1 : 0x0))
   t36 = (v3937 ^ v4449)
   t37 = (v4451 * v4449)
   t38 = (v4462 >> 0x3c)
   t39 = (v4471 >> 0x20)
   t40 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
   t41 = (v4480 ^ v4458)
   t42 = (v4487 * v4449)
   t43 = (v4494 ^ v3994)
   t44 = concat(0x0, ((v4513 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4526)
   t46 = concat(extract<63:8>(v4527), (((v4432 == 1) ? 0x1 : 0x0) & ((v4200 == 1) ? 0x1 : 0x0)))
   t47 = zext<?>(v4537)
   t48 = zext<?>(v4549)
   t49 = (v4550 * v4177)
   t50 = (v4746 - v4597)
   t51 = (v4756 + v4597)
   t52 = (v4917 - v4924)
   t53 = (v4940 + v4932)
   t54 = (v5059 - v5007)
   t55 = (v5086 - v5007)
   t56 = (v5104 + v5096)
   t57 = (v5170 - v5007)
   t58 = (v5266 - v5234)
   t59 = (v5234 + v4208)
   t60 = (v5306 + v5298)
   t61 = (v5350 - v5343)
   t62 = (v5360 + v5352)
   t63 = (v5456 - v5454)
   t64 = (v5458 - v5447)
   t65 = (v5476 + v5474)
   t66 = (v5447 + v5454)
   t67 = (v5494 + v5486)
   t68 = (v5454 - v5527)
   t69 = (v5696 - v5706)
   t70 = (v5702 - v5706)
   t71 = (v5765 - v5758)
   t72 = (v5775 + v5767)
   t73 = (v6064 - v6074)
   t74 = (v6070 - v6074)
   t75 = (v6139 - v6146)
   t76 = (v6156 + v6148)
   t77 = (v6198 - v6200)
   t78 = (v6202 - v6191)
   t79 = (v6220 + v6218)
   t80 = (v6191 + v6200)
   t81 = (v6242 + v6234)
   t82 = concat(extract<63:8>(v6271), (v4536 & v4523))
   t83 = zext<?>(v6281)
   t84 = zext<?>(v6314)
   t85 = zext<?>(v6328)
   t86 = zext<?>(v6331)
   t87 = concat(extract<63:16>(v6332), 0x0)
   t88 = zext<?>(v6338)
   t89 = zext<?>(v6368)
   t90 = concat(extract<63:8>(v6369), extract<7:0>((v6351 + v6329)))
   t91 = concat(extract<63:16>(v6369), 0x0)
   t92 = zext<?>(v6383)
   t93 = zext<?>(v6405)
   t94 = concat(extract<63:8>(v6406), extract<7:0>((v6329 + v6397)))
   t95 = concat(extract<63:16>(v6406), 0x0)
   t96 = concat(extract<63:8>(v6315), extract<7:0>(v6314))
   t97 = zext<?>(v6436)
   t98 = concat(extract<63:8>(v6437), extract<7:0>(v6436))
   t99 = concat(extract<63:8>(v6315), (extract<7:0>(v6314) + 0x2f))
  t100 = zext<?>(v6507)
  t101 = concat(extract<63:16>(v6508), 0x0)
  t102 = concat(extract<63:8>(v6437), (extract<7:0>(v6436) + 0xbe))
  t103 = concat(extract<63:8>(v6510), ((v4200 == 1) ? 0x1 : 0x0))
  t104 = concat(extract<63:8>(v6510), (((v4200 == 1) ? 0x1 : 0x0) & v4523))
  t105 = zext<?>(v6544)
  t106 = zext<?>(v6549)
  t107 = (v6559 + v4157)
  t108 = (v6585 - v6577)
  t109 = (v6587 * v6550)
  t110 = (v6595 + v6577)
  t111 = (v6619 - v6626)
  t112 = (v6681 - v6673)
  t113 = -(v6707)
  t114 = (v6700 + v6717)
  t115 = (v6765 + v6757)
  t116 = (v6803 >> 0x30)
  t117 = (v6795 >> 0x20)
  t118 = (v6567 >> 0x38)
  t119 = concat(extract<63:8>(v6860), (extract<7:0>(v6860) - 0xf6))
  t120 = concat(extract<63:16>(v6860), (zext<16>((extract<7:0>(v6860) - 0xf6)) * zext<?>(v6325)))
  t121 = zext<?>(v6889)
  t122 = concat(0x901fc4, (0x31 - extract<7:0>((zext<16>((extract<7:0>(v6860) - 0xf6)) * zext<?>(v6325)))))
  t123 = zext<?>(v6906)
  t124 = concat(extract<63:16>(v6907), 0x0)
  t125 = concat(extract<63:8>(v6909), extract<7:0>(v6889))
  t126 = (v7105 + v5322)
  t127 = extract<63:56>(v2048)
  t128 = extract<55:48>(v2048)
  t129 = extract<47:40>(v2048)
  t130 = extract<39:32>(v2048)
  t131 = extract<31:24>(v2048)
  t132 = extract<23:16>(v2048)
  t133 = extract<15:8>(v2048)
  t134 = extract<63:56>(v2050)
  t135 = extract<55:48>(v2050)
  t136 = extract<47:40>(v2050)
  t137 = extract<39:32>(v2050)
  t138 = extract<31:24>(v2050)
  t139 = extract<23:16>(v2050)
  t140 = extract<15:8>(v2050)
  t141 = extract<63:56>(v2054)
  t142 = extract<55:48>(v2054)
  t143 = extract<47:40>(v2054)
  t144 = extract<39:32>(v2054)
  t145 = extract<31:24>(v2054)
  t146 = extract<23:16>(v2054)
  t147 = extract<15:8>(v2054)
  t148 = extract<63:56>(v2058)
  t149 = extract<55:48>(v2058)
  t150 = extract<47:40>(v2058)
  t151 = extract<39:32>(v2058)
  t152 = extract<31:24>(v2058)
  t153 = extract<23:16>(v2058)
  t154 = extract<15:8>(v2058)
  t155 = extract<63:56>(v2056)
  t156 = extract<55:48>(v2056)
  t157 = extract<47:40>(v2056)
  t158 = extract<39:32>(v2056)
  t159 = extract<31:24>(v2056)
  t160 = extract<23:16>(v2056)
  t161 = extract<15:8>(v2056)
  t162 = extract<63:56>(v2051)
  t163 = extract<55:48>(v2051)
  t164 = extract<47:40>(v2051)
  t165 = extract<39:32>(v2051)
  t166 = extract<31:24>(v2051)
  t167 = extract<23:16>(v2051)
  t168 = extract<15:8>(v2051)
  t169 = extract<63:56>(v2053)
  t170 = extract<55:48>(v2053)
  t171 = extract<47:40>(v2053)
  t172 = extract<39:32>(v2053)
  t173 = extract<31:24>(v2053)
  t174 = extract<23:16>(v2053)
  t175 = extract<15:8>(v2053)
  t176 = extract<63:56>(v2055)
  t177 = extract<55:48>(v2055)
  t178 = extract<47:40>(v2055)
  t179 = extract<39:32>(v2055)
  t180 = extract<31:24>(v2055)
  t181 = extract<23:16>(v2055)
  t182 = extract<15:8>(v2055)
  t183 = extract<63:56>(v2057)
  t184 = extract<55:48>(v2057)
  t185 = extract<47:40>(v2057)
  t186 = extract<39:32>(v2057)
  t187 = extract<31:24>(v2057)
  t188 = extract<23:16>(v2057)
  t189 = extract<15:8>(v2057)
  t190 = extract<63:56>(v2403)
  t191 = extract<55:48>(v2403)
  t192 = extract<47:40>(v2403)
  t193 = extract<39:32>(v2403)
  t194 = extract<31:24>(v2403)
  t195 = extract<23:16>(v2403)
  t196 = extract<15:8>(v2403)
  t197 = extract<63:56>(v2059)
  t198 = extract<55:48>(v2059)
  t199 = extract<47:40>(v2059)
  t200 = extract<39:32>(v2059)
  t201 = extract<31:24>(v2059)
  t202 = extract<23:16>(v2059)
  t203 = extract<15:8>(v2059)
  t204 = extract<63:56>(v2049)
  t205 = extract<55:48>(v2049)
  t206 = extract<47:40>(v2049)
  t207 = extract<39:32>(v2049)
  t208 = extract<31:24>(v2049)
  t209 = extract<23:16>(v2049)
  t210 = extract<15:8>(v2049)
  t211 = extract<63:56>(v2796)
  t212 = extract<55:48>(v2796)
  t213 = extract<47:40>(v2796)
  t214 = extract<39:32>(v2796)
  t215 = extract<31:24>(v2796)
  t216 = extract<23:16>(v2796)
  t217 = extract<15:8>(v2796)
  t218 = extract<63:56>(v4104)
  t219 = extract<55:48>(v4104)
  t220 = extract<47:40>(v4104)
  t221 = extract<39:32>(v4104)
  t222 = extract<31:24>(v4104)
  t223 = extract<23:16>(v4104)
  t224 = extract<15:8>(v4104)
  t225 = extract<63:56>(v4157)
  t226 = extract<55:48>(v4157)
  t227 = extract<47:40>(v4157)
  t228 = extract<39:32>(v4157)
  t229 = extract<31:24>(v4157)
  t230 = extract<23:16>(v4157)
  t231 = extract<15:8>(v4157)
  t232 = (v4185 - v4192)
  t233 = extract<63:56>(v4221)
  t234 = extract<55:48>(v4221)
  t235 = extract<47:40>(v4221)
  t236 = extract<39:32>(v4221)
  t237 = extract<31:24>(v4221)
  t238 = extract<23:16>(v4221)
  t239 = extract<15:8>(v4221)
  t240 = extract<63:56>(v4234)
  t241 = extract<55:48>(v4234)
  t242 = extract<47:40>(v4234)
  t243 = extract<39:32>(v4234)
  t244 = extract<31:24>(v4234)
  t245 = extract<23:16>(v4234)
  t246 = extract<15:8>(v4234)
  t247 = extract<63:56>(v4260)
  t248 = extract<55:48>(v4260)
  t249 = extract<47:40>(v4260)
  t250 = extract<39:32>(v4260)
  t251 = extract<31:24>(v4260)
  t252 = extract<23:16>(v4260)
  t253 = extract<15:8>(v4260)
  t254 = extract<63:56>(v4273)
  t255 = extract<55:48>(v4273)
  t256 = extract<47:40>(v4273)
  t257 = extract<39:32>(v4273)
  t258 = extract<31:24>(v4273)
  t259 = extract<23:16>(v4273)
  t260 = extract<15:8>(v4273)
  t261 = extract<63:56>(v4286)
  t262 = extract<55:48>(v4286)
  t263 = extract<47:40>(v4286)
  t264 = extract<39:32>(v4286)
  t265 = extract<31:24>(v4286)
  t266 = extract<23:16>(v4286)
  t267 = extract<15:8>(v4286)
  t268 = extract<63:56>(v4299)
  t269 = extract<55:48>(v4299)
  t270 = extract<47:40>(v4299)
  t271 = extract<39:32>(v4299)
  t272 = extract<31:24>(v4299)
  t273 = extract<23:16>(v4299)
  t274 = extract<15:8>(v4299)
  t275 = extract<63:56>(v4312)
  t276 = extract<55:48>(v4312)
  t277 = extract<47:40>(v4312)
  t278 = extract<39:32>(v4312)
  t279 = extract<31:24>(v4312)
  t280 = extract<23:16>(v4312)
  t281 = extract<15:8>(v4312)
  t282 = ((v4200 == 1) ? 0x1 : 0x0)
  t283 = (v4410 - v4417)
  t284 = (v4498 - v4505)
  t285 = extract<31:0>(v4517)
  t286 = extract<31:0>(v4436)
  t287 = (((v4432 == 1) ? 0x1 : 0x0) & ((v4200 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v4536)
  t289 = extract<31:24>(v4537)
  t290 = extract<23:16>(v4537)
  t291 = extract<15:8>(v4537)
  t292 = (v4537 & extract<31:0>(v4517))
  t293 = extract<63:56>(v5322)
  t294 = extract<55:48>(v5322)
  t295 = extract<47:40>(v5322)
  t296 = extract<39:32>(v5322)
  t297 = extract<31:24>(v5322)
  t298 = extract<23:16>(v5322)
  t299 = extract<15:8>(v5322)
  t300 = extract<63:56>(v5932)
  t301 = extract<55:48>(v5932)
  t302 = extract<47:40>(v5932)
  t303 = extract<39:32>(v5932)
  t304 = extract<31:24>(v5932)
  t305 = extract<23:16>(v5932)
  t306 = extract<15:8>(v5932)
  t307 = extract<63:56>(v5519)
  t308 = extract<55:48>(v5519)
  t309 = extract<47:40>(v5519)
  t310 = extract<39:32>(v5519)
  t311 = extract<31:24>(v5519)
  t312 = extract<23:16>(v5519)
  t313 = extract<15:8>(v5519)
  t314 = extract<63:56>(v5748)
  t315 = extract<55:48>(v5748)
  t316 = extract<47:40>(v5748)
  t317 = extract<39:32>(v5748)
  t318 = extract<31:24>(v5748)
  t319 = extract<23:16>(v5748)
  t320 = extract<15:8>(v5748)
  t321 = extract<63:56>(v5989)
  t322 = extract<55:48>(v5989)
  t323 = extract<47:40>(v5989)
  t324 = extract<39:32>(v5989)
  t325 = extract<31:24>(v5989)
  t326 = extract<23:16>(v5989)
  t327 = extract<15:8>(v5989)
  t328 = extract<63:56>(v6116)
  t329 = extract<55:48>(v6116)
  t330 = extract<47:40>(v6116)
  t331 = extract<39:32>(v6116)
  t332 = extract<31:24>(v6116)
  t333 = extract<23:16>(v6116)
  t334 = extract<15:8>(v6116)
  t335 = extract<63:56>(v6170)
  t336 = extract<55:48>(v6170)
  t337 = extract<47:40>(v6170)
  t338 = extract<39:32>(v6170)
  t339 = extract<31:24>(v6170)
  t340 = extract<23:16>(v6170)
  t341 = extract<15:8>(v6170)
  t342 = extract<63:56>(v6252)
  t343 = extract<55:48>(v6252)
  t344 = extract<47:40>(v6252)
  t345 = extract<39:32>(v6252)
  t346 = extract<31:24>(v6252)
  t347 = extract<23:16>(v6252)
  t348 = extract<15:8>(v6252)
  t349 = (v4536 & v4523)
  t350 = zext<?>(v6280)
  t351 = (v6281 * 0xffffffb6)
  t352 = extract<31:24>(v6281)
  t353 = extract<23:16>(v6281)
  t354 = extract<15:8>(v6281)
  t355 = extract<31:0>((0x42 + v6315))
  t356 = extract<31:0>((v6329 + v6306))
  t357 = extract<31:0>(v6334)
  t358 = extract<31:0>((v6351 + v6329))
  t359 = extract<31:0>(v6379)
  t360 = extract<31:0>((v6329 + v6397))
  t361 = (v6281 * 0x4a)
  t362 = extract<31:0>(v6499)
  t363 = (extract<7:0>(v6436) + 0xbe)
  t364 = (((v4200 == 1) ? 0x1 : 0x0) & v4523)
  t365 = zext<?>(v6543)
  t366 = (extract<31:0>(v6547) & v6544)
  t367 = extract<7:0>(v6805)
  t368 = extract<31:24>(v6795)
  t369 = extract<23:16>(v6795)
  t370 = extract<15:8>(v6795)
  t371 = extract<31:0>(v6795)
  t372 = extract<15:8>(v6823)
  t373 = extract<7:0>(v6823)
  t374 = extract<15:0>(v6823)
  t375 = (0xf6 + extract<31:0>(v6875))
  t376 = extract<31:0>(v6898)
  t377 = extract<7:0>(v6889)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14205a463: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14292697e: mov rbp, rsp
    rbp = v2774;

    // 0x142926988: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x142926994: mov r9, qword ptr [r12 + 0x199]
    r9 = v2735;

    // 0x1429269a3: sub rcx, rax
    rcx = t1;

    // 0x1429269a6: mov rsi, rcx
    rsi = v2813;

    // 0x142926a3b: mov r8, rcx
    r8 = v3005;

    // 0x142926a4b: sub rax, rsi
    rax = v3011;

    // 0x142926a4e: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x142926a60: mov rsi, rbx
    rsi = v3026;

    // 0x142926a63: xor rsi, rdx
    rsi = v3028;

    // 0x142926a6a: mov rcx, rsi
    rcx = v3039;

    // 0x142926a71: mov r14, rsi
    r14 = v3039;

    // 0x142926a88: mov r13, rcx
    r13 = v3070;

    // 0x142926a9c: mov rdx, rbx
    rdx = v3026;

    // 0x142926a9f: xor rdx, rax
    rdx = v3091;

    // 0x142926aa6: mov rcx, rdx
    rcx = v3102;

    // 0x142926aad: mov r11, rdx
    r11 = v3102;

    // 0x142926ac4: mov rsi, rbx
    rsi = v3026;

    // 0x142926ac7: xor rsi, rdx
    rsi = v3138;

    // 0x142926ace: mov rcx, rsi
    rcx = v3149;

    // 0x142926ad5: mov rdi, rsi
    rdi = v3149;

    // 0x142926af4: mov rdx, rbx
    rdx = v3026;

    // 0x142926af7: xor rdx, rax
    rdx = v3193;

    // 0x142926afe: mov rcx, rdx
    rcx = v3204;

    // 0x142926b05: mov r15, rdx
    r15 = v3204;

    // 0x142926b16: mov rdx, r8
    rdx = v3007;

    // 0x142926ba5: mov rdi, rbx
    rdi = v3026;

    // 0x142926ba8: mov r15, rbx
    r15 = v3026;

    // 0x142926bab: xor r15, r14
    r15 = v3428;

    // 0x142926bb2: mov rcx, r15
    rcx = v3441;

    // 0x142926bb9: mov rax, r15
    rax = v3441;

    // 0x142926bd4: mov r14, rbx
    r14 = v3026;

    // 0x142926bd7: xor r14, r15
    r14 = v3481;

    // 0x142926bde: mov rcx, r14
    rcx = v3492;

    // 0x142926be5: mov rbx, r14
    rbx = v3492;

    // 0x142926bfc: mov r10, rdx
    r10 = v3244;

    // 0x142926c09: mov r9, rbx
    r9 = v3528;

    // 0x142926c26: mov rax, rdi
    rax = v3430;

    // 0x142926c30: xor rax, rdx
    rax = v3575;

    // 0x142926c37: mov rcx, rax
    rcx = v3597;

    // 0x142926c3e: mov r14, rax
    r14 = v3597;

    // 0x142926c7a: xor rdi, rax
    rdi = v3685;

    // 0x142926c81: mov rcx, rdi
    rcx = v3694;

    // 0x142926c88: mov r14, rdi
    r14 = v3694;

    // 0x142926cd5: mov rdx, rax
    rdx = v3801;

    // 0x142926cd8: or rdx, rcx
    rdx = v3819;

    // 0x142926cf7: or rax, rdx
    rax = v3886;

    // 0x142926d04: imul rcx, rax
    rcx = v3895;

    // 0x142926d15: mov rbx, rax
    rbx = v3903;

    // 0x142926d34: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x142926d46: mov rsi, r9
    rsi = v3937;

    // 0x142926d49: xor rsi, rdx
    rsi = t2;

    // 0x142926d4c: imul rsi, rdx
    rsi = t3;

    // 0x142926d50: mov rcx, rsi
    rcx = v3950;

    // 0x142926d53: shr rcx, 0x3c
    rcx = t4;

    // 0x142926d57: mov rdi, rsi
    rdi = v3950;

    // 0x142926d5a: shr rdi, 0x20
    rdi = t5;

    // 0x142926d5e: shr rdi, cl
    rdi = t6;

    // 0x142926d61: add rax, r13
    rax = v3270;

    // 0x142926d64: xor rdi, rsi
    rdi = t7;

    // 0x142926d67: imul rdi, rdx
    rdi = t8;

    // 0x142926d75: mov rsi, r9
    rsi = v3937;

    // 0x142926d78: xor rsi, rdx
    rsi = t9;

    // 0x142926d7b: imul rsi, rdx
    rsi = t10;

    // 0x142926d7f: mov rcx, rsi
    rcx = v4009;

    // 0x142926d82: shr rcx, 0x3c
    rcx = t11;

    // 0x142926d86: mov r8, rsi
    r8 = v4009;

    // 0x142926d89: shr r8, 0x20
    r8 = t12;

    // 0x142926d8d: shr r8, cl
    r8 = t13;

    // 0x142926d90: xor r8, rsi
    r8 = t14;

    // 0x142926d93: mov r11, r8
    r11 = v4038;

    // 0x142926da0: mov r8, r9
    r8 = v3937;

    // 0x142926da3: xor r8, rsi
    r8 = t15;

    // 0x142926da6: imul r8, rsi
    r8 = t16;

    // 0x142926daa: mov rcx, r8
    rcx = v4058;

    // 0x142926dad: shr rcx, 0x3c
    rcx = t17;

    // 0x142926db1: mov r14, r8
    r14 = v4058;

    // 0x142926db4: shr r14, 0x20
    r14 = t18;

    // 0x142926db8: shr r14, cl
    r14 = t19;

    // 0x142926dbb: imul r11, rdx
    r11 = t20;

    // 0x142926dbf: xor r14, r8
    r14 = t21;

    // 0x142926dc2: imul r14, rsi
    r14 = t22;

    // 0x142926dca: imul rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x142926de4: imul rcx, rdx
    rcx = v4119;

    // 0x142926de8: mov r10, rdx
    r10 = v4102;

    // 0x142926dfb: xor r11, rdi
    r11 = t23;

    // 0x142926e0c: add rsi, r11
    rsi = t24;

    // 0x142926e0f: xor r14, rdi
    r14 = t25;

    // 0x142926e1f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2796;

    // 0x142926e23: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2943;

    // 0x142926e27: lea rcx, [rdx + rcx]
    rcx = v4202;

    // 0x142926e2b: mov r15, qword ptr [r12]
    r15 = v2710;

    // 0x142926e36: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142926e42: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x142926e5a: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142926e66: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142926e75: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x142926e84: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142926e93: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142926ea9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3246;

    // 0x142926eb1: sete r11b
    r11 = t26;

    // 0x142926ec3: mov rbx, r9
    rbx = v3937;

    // 0x142926ec6: xor rbx, r8
    rbx = t27;

    // 0x142926ec9: imul rbx, r8
    rbx = t28;

    // 0x142926ecd: mov rcx, rbx
    rcx = v4357;

    // 0x142926ed0: shr rcx, 0x3c
    rcx = t29;

    // 0x142926ed4: mov r14, rbx
    r14 = v4357;

    // 0x142926ed7: shr r14, 0x20
    r14 = t30;

    // 0x142926edb: shr r14, cl
    r14 = t31;

    // 0x142926eec: xor r14, rbx
    r14 = t32;

    // 0x142926eef: imul r14, r8
    r14 = t33;

    // 0x142926ef3: xor r14, rdi
    r14 = t34;

    // 0x142926f05: sete cl
    rcx = t35;

    // 0x142926f08: mov rbx, rcx
    rbx = v4434;

    // 0x142926f19: xor r9, rax
    r9 = t36;

    // 0x142926f1c: imul r9, rax
    r9 = t37;

    // 0x142926f20: mov rcx, r9
    rcx = v4458;

    // 0x142926f23: shr rcx, 0x3c
    rcx = t38;

    // 0x142926f27: mov r8, r9
    r8 = v4458;

    // 0x142926f2a: shr r8, 0x20
    r8 = t39;

    // 0x142926f2e: shr r8, cl
    r8 = t40;

    // 0x142926f31: xor r8, r9
    r8 = t41;

    // 0x142926f34: imul r8, rax
    r8 = t42;

    // 0x142926f38: xor r8, rdi
    r8 = t43;

    // 0x142926f4d: sete cl
    rcx = t44;

    // 0x142926f53: mov eax, ebx
    rax = t45;

    // 0x142926f55: and al, r11b
    rax = t46;

    // 0x142926f58: movzx eax, al
    rax = t47;

    // 0x142926f5e: mov edi, eax
    rdi = t47;

    // 0x142926f60: and edi, ecx
    rdi = t48;

    // 0x142926f6c: mov r9, r12
    r9 = v4338;

    // 0x142926f6f: xor r9, r8
    r9 = v4557;

    // 0x142926f76: mov rcx, r9
    rcx = v4568;

    // 0x142926f7d: mov rax, r9
    rax = v4568;

    // 0x142926f87: imul rdi, rsi
    rdi = t49;

    // 0x142926f9c: mov r9, r12
    r9 = v4338;

    // 0x142926f9f: xor r9, rsi
    r9 = v4612;

    // 0x142926fa6: mov rcx, r9
    rcx = v4623;

    // 0x142926fad: mov r8, r9
    r8 = v4623;

    // 0x142926fd8: mov r9, r12
    r9 = v4338;

    // 0x142926fdb: xor r9, rax
    r9 = v4679;

    // 0x142926fe2: mov rcx, r9
    rcx = v4690;

    // 0x142926fe9: mov rbx, r9
    rbx = v4690;

    // 0x142927014: sub rax, rdi
    rax = t50;

    // 0x142927017: imul rax, r10
    rax = v4748;

    // 0x14292702b: mov r9, r12
    r9 = v4338;

    // 0x14292702e: xor r9, rsi
    r9 = v4769;

    // 0x142927035: mov rcx, r9
    rcx = v4780;

    // 0x14292703c: mov r14, r9
    r14 = v4780;

    // 0x142927068: mov r10, rsi
    r10 = v4853;

    // 0x142927078: mov rbx, r12
    rbx = v4338;

    // 0x14292707b: xor rbx, r9
    rbx = v4859;

    // 0x142927082: mov rcx, rbx
    rcx = v4870;

    // 0x142927089: mov r14, rbx
    r14 = v4870;

    // 0x1429270a0: add rax, rdi
    rax = t51;

    // 0x1429270a3: sub r14, rax
    r14 = t52;

    // 0x1429270b0: add rdi, r14
    rdi = t53;

    // 0x1429270bd: mov r9, qword ptr [rbp - 0x90]
    r9 = v3430;

    // 0x1429270c4: mov r8, r9
    r8 = v4952;

    // 0x1429270c7: xor r8, rsi
    r8 = v4950;

    // 0x1429270ce: mov rcx, r8
    rcx = v4963;

    // 0x1429270d5: mov rdx, r8
    rdx = v4963;

    // 0x1429270dc: shr rdx, cl
    rdx = v4978;

    // 0x1429270ea: add rdi, rax
    rdi = v4924;

    // 0x1429270f8: mov rsi, rdx
    rsi = v5026;

    // 0x142927102: mov r13, qword ptr [rbp - 0x38]
    r13 = v2809;

    // 0x14292711a: sub rax, rdi
    rax = t54;

    // 0x142927128: mov rcx, rsi
    rcx = v5033;

    // 0x14292712b: sub rcx, rdi
    rcx = t55;

    // 0x14292712e: sub rcx, rax
    rcx = v5088;

    // 0x14292713b: add rsi, rcx
    rsi = t56;

    // 0x142927148: xor r9, r8
    r9 = v5114;

    // 0x14292714f: mov rcx, r9
    rcx = v5123;

    // 0x142927156: mov r14, r9
    r14 = v5123;

    // 0x14292716b: mov r8, r14
    r8 = v5163;

    // 0x142927172: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3402;

    // 0x14292718c: mov r11, rcx
    r11 = v5208;

    // 0x14292719a: add rcx, rdi
    rcx = v5007;

    // 0x14292719d: sub r8, rdi
    r8 = t57;

    // 0x1429271a0: sub r8, rax
    r8 = v5242;

    // 0x1429271a3: sub r8, rsi
    r8 = v5250;

    // 0x1429271b0: sub rax, rcx
    rax = t58;

    // 0x1429271b3: add rcx, r15
    rcx = t59;

    // 0x1429271b6: mov r15, qword ptr [rbp - 0x70]
    r15 = v3819;

    // 0x1429271be: add rcx, rax
    rcx = v5276;

    // 0x1429271c1: sub r8, rax
    r8 = v5258;

    // 0x1429271ce: add rax, r8
    rax = t60;

    // 0x1429271d1: mov r14, qword ptr [rbp - 0x18]
    r14 = v3801;

    // 0x1429271d9: add rax, rcx
    rax = v5290;

    // 0x1429271ed: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4221;

    // 0x1429271f4: sub rsi, rcx
    rsi = t61;

    // 0x142927201: add rax, rsi
    rax = t62;

    // 0x142927218: or rsi, r14
    rsi = v5316;

    // 0x14292721b: mov r14, qword ptr [rbp - 0x78]
    r14 = v2908;

    // 0x14292721f: or r14, r15
    r14 = v5284;

    // 0x142927222: or r14, rdx
    r14 = v5069;

    // 0x142927225: or r14, r11
    r14 = v5219;

    // 0x142927228: or r14, rsi
    r14 = v5389;

    // 0x14292722b: or r14, r10
    r14 = v4899;

    // 0x142927232: add rbx, rax
    rbx = v5372;

    // 0x142927242: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2796;

    // 0x142927246: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4234;

    // 0x14292724d: sub rcx, rdi
    rcx = t63;

    // 0x142927250: sub rcx, rax
    rcx = t64;

    // 0x142927253: mov rdx, rcx
    rdx = v5466;

    // 0x142927260: add rcx, rdx
    rcx = t65;

    // 0x142927263: add rax, rdi
    rax = t66;

    // 0x142927270: add r9, rax
    r9 = t67;

    // 0x14292727b: add r9, rcx
    r9 = v5496;

    // 0x14292727e: mov rax, qword ptr [rbp - 0xc8]
    rax = v4247;

    // 0x142927285: sub rdi, rax
    rdi = t68;

    // 0x142927290: add rdi, rax
    rdi = v5527;

    // 0x1429272a0: add rcx, rcx
    rcx = v5551;

    // 0x1429272ad: add rax, r12
    rax = v5566;

    // 0x1429272b0: mov r13, rax
    r13 = v5568;

    // 0x1429272b3: sub rax, rcx
    rax = v5568;

    // 0x1429272c0: mov r11, r12
    r11 = v4338;

    // 0x1429272c9: mov r10, r12
    r10 = v4338;

    // 0x1429272d0: mov rdx, r12
    rdx = v4338;

    // 0x14292731c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4260;

    // 0x142927323: sub rcx, r11
    rcx = t69;

    // 0x14292732a: sub rax, r11
    rax = t70;

    // 0x14292732d: add r11, rcx
    r11 = v5706;

    // 0x142927330: sub rax, rcx
    rax = v5720;

    // 0x142927338: add rax, r11
    rax = v5728;

    // 0x142927349: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4273;

    // 0x142927350: sub rcx, r11
    rcx = t71;

    // 0x14292735d: add r13, rcx
    r13 = t72;

    // 0x142927371: add rcx, r13
    rcx = v5787;

    // 0x14292737e: add r11, qword ptr [rbp - 0x90]
    r11 = v5807;

    // 0x142927385: mov r15, qword ptr [rbp - 0x120]
    r15 = v2975;

    // 0x14292738c: or r15, rsi
    r15 = v5817;

    // 0x14292738f: imul r15, r11
    r15 = v5809;

    // 0x1429273aa: mov r13, r12
    r13 = v4338;

    // 0x1429273b0: add r13, r13
    r13 = v5844;

    // 0x1429273b3: add r12, r11
    r12 = v5840;

    // 0x1429273b6: mov r15, r12
    r15 = v5859;

    // 0x1429273b9: sub r12, r13
    r12 = v5859;

    // 0x1429273d8: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2673;

    // 0x1429273df: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5322;

    // 0x1429273f6: mov rax, qword ptr [rbp - 0xf8]
    rax = v4104;

    // 0x142927443: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4286;

    // 0x14292744a: sub rax, rdx
    rax = t73;

    // 0x142927452: sub rcx, rdx
    rcx = t74;

    // 0x142927455: add rdx, rax
    rdx = v6074;

    // 0x142927458: sub rcx, rax
    rcx = v6088;

    // 0x142927460: add rcx, rdx
    rcx = v6096;

    // 0x142927474: mov r14, qword ptr [rbp - 0x38]
    r14 = v2809;

    // 0x14292747b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4299;

    // 0x142927482: sub rax, rdx
    rax = t75;

    // 0x14292748f: add rcx, rax
    rcx = t76;

    // 0x14292749a: add rcx, rdx
    rcx = v6146;

    // 0x1429274b1: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4312;

    // 0x1429274b8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2796;

    // 0x1429274bc: sub rcx, rsi
    rcx = t77;

    // 0x1429274bf: sub rcx, rax
    rcx = t78;

    // 0x1429274c2: mov rdx, rcx
    rdx = v6210;

    // 0x1429274cf: add rcx, rdx
    rcx = t79;

    // 0x1429274d7: add rax, rsi
    rax = t80;

    // 0x1429274e4: add rdx, rax
    rdx = t81;

    // 0x1429274e7: add rdx, rcx
    rdx = v6244;

    // 0x1429274f1: mov eax, dword ptr [rbp - 0x80]
    rax = t47;

    // 0x1429274f4: and al, byte ptr [rbp - 0x30]
    rax = t82;

    // 0x1429274f7: movzx eax, al
    rax = t83;

    // 0x142927511: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4208;

    // 0x14292751b: imul edx, eax, -0x4a
    rdx = t84;

    // 0x14292751e: mov r10d, eax
    r10 = t83;

    // 0x142927524: lea r9d, [rdx + 0x42]
    r9 = t85;

    // 0x142927528: lea eax, [r9 + rsi]
    rax = t86;

    // 0x14292752c: mul cl
    rax = t87;

    // 0x14292752e: mov edi, eax
    rdi = t88;

    // 0x14292754a: lea eax, [rcx + r9]
    rax = t89;

    // 0x14292754e: sub al, dil
    rax = t90;

    // 0x142927551: mul bl
    rax = t91;

    // 0x142927553: mov ebx, eax
    rbx = t92;

    // 0x142927555: mov r12, qword ptr [rbp - 0x118]
    r12 = v3244;

    // 0x14292756c: lea eax, [r9 + r13]
    rax = t93;

    // 0x142927570: sub al, dil
    rax = t94;

    // 0x142927573: sub al, bl
    rax = t94;

    // 0x142927575: mul r8b
    rax = t95;

    // 0x142927578: sub dl, dil
    rdx = t96;

    // 0x14292757b: imul r8d, r10d, 0x4a
    r8 = t97;

    // 0x14292757f: add r8b, dil
    r8 = t98;

    // 0x142927582: sub dl, bl
    rdx = t96;

    // 0x142927584: add r8b, bl
    r8 = t98;

    // 0x142927587: sub dl, al
    rdx = t96;

    // 0x142927589: add r8b, al
    r8 = t98;

    // 0x14292759c: add dl, 0x2f
    rdx = t99;

    // 0x14292759f: mov eax, edx
    rax = t100;

    // 0x1429275a1: mul dil
    rax = t101;

    // 0x1429275a4: add r8b, al
    r8 = t98;

    // 0x1429275a7: add r8b, 0xbe
    r8 = t102;

    // 0x1429275b2: mov al, byte ptr [rbp - 3]
    rax = t103;

    // 0x1429275b5: and al, byte ptr [rbp - 0x30]
    rax = t104;

    // 0x1429275b8: movzx eax, al
    rax = t105;

    // 0x1429275bb: mov r8, qword ptr [rbp - 0x50]
    r8 = v4434;

    // 0x1429275bf: and r8d, eax
    r8 = t106;

    // 0x1429275cf: add rax, qword ptr [rbp - 0x58]
    rax = t107;

    // 0x1429275e0: mov rdi, rax
    rdi = v6567;

    // 0x1429275e3: sub rdi, rdx
    rdi = t108;

    // 0x1429275e6: imul rdi, r8
    rdi = t109;

    // 0x1429275ea: mov r8, r12
    r8 = v6386;

    // 0x1429275ed: mov r9, qword ptr [rbp - 0x38]
    r9 = v2809;

    // 0x1429275fe: add rdi, rdx
    rdi = t110;

    // 0x142927601: sub rsi, rdi
    rsi = t111;

    // 0x142927616: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3402;

    // 0x142927620: add rsi, rdi
    rsi = v6626;

    // 0x142927627: sub rcx, rsi
    rcx = t112;

    // 0x142927632: mov rdi, rsi
    rdi = v6673;

    // 0x142927635: neg rdi
    rdi = t113;

    // 0x142927638: sub rdi, rcx
    rdi = v6709;

    // 0x14292763b: add r13, rdi
    r13 = t114;

    // 0x14292764b: mov r9, qword ptr [rbp - 0x128]
    r9 = v3672;

    // 0x142927655: sub rdi, r13
    rdi = v6717;

    // 0x142927662: add r8, rdi
    r8 = t115;

    // 0x142927669: add rcx, rsi
    rcx = v6673;

    // 0x14292766c: add rcx, r13
    rcx = v6779;

    // 0x14292766f: add rcx, r8
    rcx = v6787;

    // 0x142927672: mov rsi, rcx
    rsi = v6795;

    // 0x142927675: shr rsi, 0x30
    rsi = t116;

    // 0x142927687: shr rcx, 0x20
    rcx = t117;

    // 0x1429276a8: shr rax, 0x38
    rax = t118;

    // 0x1429276ac: sub al, dl
    rax = t119;

    // 0x1429276ae: mul byte ptr [rbp - 0x20]
    rax = t120;

    // 0x1429276b5: add edx, eax
    rdx = t121;

    // 0x1429276b7: sub cl, al
    rcx = t122;

    // 0x1429276b9: mov eax, ecx
    rax = t123;

    // 0x1429276bb: mul byte ptr [rbp - 0xc]
    rax = t124;

    // 0x1429276be: add al, dl
    rax = t125;

    // 0x1429276c7: mov rax, rsi
    rax = v6845;

    // 0x1429276d5: mov rax, rsi
    rax = v6845;

    // 0x142927700: imul rsi, qword ptr [rbp - 0x60]
    rsi = v6968;

    // 0x14292771a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5208;

    // 0x142927721: or rdx, qword ptr [rbp - 0x40]
    rdx = v5069;

    // 0x142927725: sub rsi, rax
    rsi = v6976;

    // 0x142927739: sub rsi, rcx
    rsi = v7003;

    // 0x14292774e: sub rsi, rdx
    rsi = v7025;

    // 0x142927751: mov rdi, rsi
    rdi = v7047;

    // 0x142927766: add rax, qword ptr [rbp - 0x68]
    rax = v4138;

    // 0x14292776a: add rax, rcx
    rax = v7071;

    // 0x14292776d: add rax, rdx
    rax = v7079;

    // 0x142927770: add rax, rsi
    rax = v7087;

    // 0x142927780: add rcx, qword ptr [rbp - 0x28]
    rcx = t126;

    // 0x142927784: mov r12, r11
    r12 = v5930;

    // 0x14292778e: pop rbp
    rbp = v2057;

    // 0x1404390d8: mov rsp, r12
    rsp = v7121;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5437;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5519;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5541;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5748;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5989;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5799;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5832;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6116;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6170;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6252;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404390e8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t127;
    *(uint8_t*)0x7fff001fee4e = t128;
    *(uint8_t*)0x7fff001fee4d = t129;
    *(uint8_t*)0x7fff001fee4c = t130;
    *(uint8_t*)0x7fff001fee4b = t131;
    *(uint8_t*)0x7fff001fee4a = t132;
    *(uint8_t*)0x7fff001fee49 = t133;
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
    *(uint8_t*)0x7fff001fee77 = t134;
    *(uint8_t*)0x7fff001fee76 = t135;
    *(uint8_t*)0x7fff001fee75 = t136;
    *(uint8_t*)0x7fff001fee74 = t137;
    *(uint8_t*)0x7fff001fee73 = t138;
    *(uint8_t*)0x7fff001fee72 = t139;
    *(uint8_t*)0x7fff001fee71 = t140;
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
    *(uint8_t*)0x7fff001fee97 = t141;
    *(uint8_t*)0x7fff001fee96 = t142;
    *(uint8_t*)0x7fff001fee95 = t143;
    *(uint8_t*)0x7fff001fee94 = t144;
    *(uint8_t*)0x7fff001fee93 = t145;
    *(uint8_t*)0x7fff001fee92 = t146;
    *(uint8_t*)0x7fff001fee91 = t147;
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
    *(uint8_t*)0x7fff001feecf = t148;
    *(uint8_t*)0x7fff001feece = t149;
    *(uint8_t*)0x7fff001feecd = t150;
    *(uint8_t*)0x7fff001feecc = t151;
    *(uint8_t*)0x7fff001feecb = t152;
    *(uint8_t*)0x7fff001feeca = t153;
    *(uint8_t*)0x7fff001feec9 = t154;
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
    *(uint8_t*)0x7fff001fee27 = t155;
    *(uint8_t*)0x7fff001fee26 = t156;
    *(uint8_t*)0x7fff001fee25 = t157;
    *(uint8_t*)0x7fff001fee24 = t158;
    *(uint8_t*)0x7fff001fee23 = t159;
    *(uint8_t*)0x7fff001fee22 = t160;
    *(uint8_t*)0x7fff001fee21 = t161;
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
    *(uint8_t*)0x7fff001fef2f = t162;
    *(uint8_t*)0x7fff001fef2e = t163;
    *(uint8_t*)0x7fff001fef2d = t164;
    *(uint8_t*)0x7fff001fef2c = t165;
    *(uint8_t*)0x7fff001fef2b = t166;
    *(uint8_t*)0x7fff001fef2a = t167;
    *(uint8_t*)0x7fff001fef29 = t168;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t169;
    *(uint8_t*)0x7fff001fef3e = t170;
    *(uint8_t*)0x7fff001fef3d = t171;
    *(uint8_t*)0x7fff001fef3c = t172;
    *(uint8_t*)0x7fff001fef3b = t173;
    *(uint8_t*)0x7fff001fef3a = t174;
    *(uint8_t*)0x7fff001fef39 = t175;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t176;
    *(uint8_t*)0x7fff001fef46 = t177;
    *(uint8_t*)0x7fff001fef45 = t178;
    *(uint8_t*)0x7fff001fef44 = t179;
    *(uint8_t*)0x7fff001fef43 = t180;
    *(uint8_t*)0x7fff001fef42 = t181;
    *(uint8_t*)0x7fff001fef41 = t182;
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
    *(uint8_t*)0x7fff001fef67 = t183;
    *(uint8_t*)0x7fff001fef66 = t184;
    *(uint8_t*)0x7fff001fef65 = t185;
    *(uint8_t*)0x7fff001fef64 = t186;
    *(uint8_t*)0x7fff001fef63 = t187;
    *(uint8_t*)0x7fff001fef62 = t188;
    *(uint8_t*)0x7fff001fef61 = t189;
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
    *(uint8_t*)0x7fff001fef97 = t190;
    *(uint8_t*)0x7fff001fef96 = t191;
    *(uint8_t*)0x7fff001fef95 = t192;
    *(uint8_t*)0x7fff001fef94 = t193;
    *(uint8_t*)0x7fff001fef93 = t194;
    *(uint8_t*)0x7fff001fef92 = t195;
    *(uint8_t*)0x7fff001fef91 = t196;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t197;
    *(uint8_t*)0x7fff001fef9e = t198;
    *(uint8_t*)0x7fff001fef9d = t199;
    *(uint8_t*)0x7fff001fef9c = t200;
    *(uint8_t*)0x7fff001fef9b = t201;
    *(uint8_t*)0x7fff001fef9a = t202;
    *(uint8_t*)0x7fff001fef99 = t203;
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
    *(uint8_t*)0x7fff001fefb7 = t204;
    *(uint8_t*)0x7fff001fefb6 = t205;
    *(uint8_t*)0x7fff001fefb5 = t206;
    *(uint8_t*)0x7fff001fefb4 = t207;
    *(uint8_t*)0x7fff001fefb3 = t208;
    *(uint8_t*)0x7fff001fefb2 = t209;
    *(uint8_t*)0x7fff001fefb1 = t210;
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

    // 0x14042fb64: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14205a474: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14205a48e: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v2735;

    // 0x14292697d: push rbp
    *(uint8_t*)0x7fff001fee37 = t183;
    *(uint8_t*)0x7fff001fee36 = t184;
    *(uint8_t*)0x7fff001fee35 = t185;
    *(uint8_t*)0x7fff001fee34 = t186;
    *(uint8_t*)0x7fff001fee33 = t187;
    *(uint8_t*)0x7fff001fee32 = t188;
    *(uint8_t*)0x7fff001fee31 = t189;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142926990: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t211;
    *(uint8_t*)0x7fff001fee16 = t212;
    *(uint8_t*)0x7fff001fee15 = t213;
    *(uint8_t*)0x7fff001fee14 = t214;
    *(uint8_t*)0x7fff001fee13 = t215;
    *(uint8_t*)0x7fff001fee12 = t216;
    *(uint8_t*)0x7fff001fee11 = t217;
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x1429269b3: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf27d72584269c663;

    // 0x1429269c6: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf27d72584269c664;

    // 0x1429269cc: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1429269db: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5f7ad295a281d20;

    // 0x1429269e4: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x1429269f3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5f7ad295a281d1f;

    // 0x1429269f9: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2908;

    // 0x142926a04: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2930;

    // 0x142926a0c: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2943;

    // 0x142926a1c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb0c9fd2512a64015;

    // 0x142926a22: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2975;

    // 0x142926a35: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb0c9fd2512a64016;

    // 0x142926b1d: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3246;

    // 0x142926b3c: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x142926b42: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xa0;
    *(uint8_t*)0x7fff001fedfe = 0x58;
    *(uint8_t*)0x7fff001fedfd = 0x52;
    *(uint8_t*)0x7fff001fedfc = 0x2d;
    *(uint8_t*)0x7fff001fedfb = 0xde;
    *(uint8_t*)0x7fff001fedfa = 0xa5;
    *(uint8_t*)0x7fff001fedf9 = 0xf7;
    *(uint64_t*)0x7fff001fedf8 = v2809;

    // 0x142926b48: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x4a;

    // 0x142926b4b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3178;

    // 0x142926b67: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3359;

    // 0x142926b6e: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x142926b83: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3402;

    // 0x142926b97: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142926bff: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3244;

    // 0x142926c16: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe16ea3cd0433b07b;

    // 0x142926c29: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3430;

    // 0x142926c52: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3561;

    // 0x142926c62: cmp r14, rax
    *(bytes<0>*)<sym> = 0x489fab69d29b6bac;

    // 0x142926c69: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3672;

    // 0x142926c9c: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142926cb1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8f0a6adfcd033399;

    // 0x142926cb7: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x142926cc9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3801;

    // 0x142926cd1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3819;

    // 0x142926cdb: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3834;

    // 0x142926dd3: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t218;
    *(uint8_t*)0x7fff001fed3e = t219;
    *(uint8_t*)0x7fff001fed3d = t220;
    *(uint8_t*)0x7fff001fed3c = t221;
    *(uint8_t*)0x7fff001fed3b = t222;
    *(uint8_t*)0x7fff001fed3a = t223;
    *(uint8_t*)0x7fff001fed39 = t224;
    *(uint64_t*)0x7fff001fed38 = v4104;

    // 0x142926deb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4102;

    // 0x142926df7: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xf0;
    *(uint8_t*)0x7fff001fedce = 0x41;
    *(uint8_t*)0x7fff001fedcd = 0xe6;
    *(uint8_t*)0x7fff001fedcc = 0xe4;
    *(uint8_t*)0x7fff001fedcb = 0x5c;
    *(uint8_t*)0x7fff001fedca = 0xe5;
    *(uint8_t*)0x7fff001fedc9 = 0x51;
    *(uint64_t*)0x7fff001fedc8 = v4138;

    // 0x142926dfe: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t225;
    *(uint8_t*)0x7fff001fedde = t226;
    *(uint8_t*)0x7fff001feddd = t227;
    *(uint8_t*)0x7fff001feddc = t228;
    *(uint8_t*)0x7fff001feddb = t229;
    *(uint8_t*)0x7fff001fedda = t230;
    *(uint8_t*)0x7fff001fedd9 = t231;
    *(uint64_t*)0x7fff001fedd8 = v4157;

    // 0x142926e1c: cmp r14, rcx
    *(bytes<0>*)<sym> = t232;

    // 0x142926e2f: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x7e;
    *(uint8_t*)0x7fff001fed86 = 0x56;
    *(uint8_t*)0x7fff001fed85 = 0x27;
    *(uint8_t*)0x7fff001fed84 = 0x15;
    *(uint8_t*)0x7fff001fed83 = 0xeb;
    *(uint8_t*)0x7fff001fed82 = 0x2a;
    *(uint8_t*)0x7fff001fed81 = 0x33;
    *(uint64_t*)0x7fff001fed80 = v4208;

    // 0x142926e3b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t233;
    *(uint8_t*)0x7fff001fed7e = t234;
    *(uint8_t*)0x7fff001fed7d = t235;
    *(uint8_t*)0x7fff001fed7c = t236;
    *(uint8_t*)0x7fff001fed7b = t237;
    *(uint8_t*)0x7fff001fed7a = t238;
    *(uint8_t*)0x7fff001fed79 = t239;
    *(uint64_t*)0x7fff001fed78 = v4221;

    // 0x142926e47: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t240;
    *(uint8_t*)0x7fff001fed76 = t241;
    *(uint8_t*)0x7fff001fed75 = t242;
    *(uint8_t*)0x7fff001fed74 = t243;
    *(uint8_t*)0x7fff001fed73 = t244;
    *(uint8_t*)0x7fff001fed72 = t245;
    *(uint8_t*)0x7fff001fed71 = t246;
    *(uint64_t*)0x7fff001fed70 = v4234;

    // 0x142926e53: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v4247;

    // 0x142926e5f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t247;
    *(uint8_t*)0x7fff001fed66 = t248;
    *(uint8_t*)0x7fff001fed65 = t249;
    *(uint8_t*)0x7fff001fed64 = t250;
    *(uint8_t*)0x7fff001fed63 = t251;
    *(uint8_t*)0x7fff001fed62 = t252;
    *(uint8_t*)0x7fff001fed61 = t253;
    *(uint64_t*)0x7fff001fed60 = v4260;

    // 0x142926e6e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t254;
    *(uint8_t*)0x7fff001fed5e = t255;
    *(uint8_t*)0x7fff001fed5d = t256;
    *(uint8_t*)0x7fff001fed5c = t257;
    *(uint8_t*)0x7fff001fed5b = t258;
    *(uint8_t*)0x7fff001fed5a = t259;
    *(uint8_t*)0x7fff001fed59 = t260;
    *(uint64_t*)0x7fff001fed58 = v4273;

    // 0x142926e7d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t261;
    *(uint8_t*)0x7fff001fed36 = t262;
    *(uint8_t*)0x7fff001fed35 = t263;
    *(uint8_t*)0x7fff001fed34 = t264;
    *(uint8_t*)0x7fff001fed33 = t265;
    *(uint8_t*)0x7fff001fed32 = t266;
    *(uint8_t*)0x7fff001fed31 = t267;
    *(uint64_t*)0x7fff001fed30 = v4286;

    // 0x142926e8c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t268;
    *(uint8_t*)0x7fff001fed2e = t269;
    *(uint8_t*)0x7fff001fed2d = t270;
    *(uint8_t*)0x7fff001fed2c = t271;
    *(uint8_t*)0x7fff001fed2b = t272;
    *(uint8_t*)0x7fff001fed2a = t273;
    *(uint8_t*)0x7fff001fed29 = t274;
    *(uint64_t*)0x7fff001fed28 = v4299;

    // 0x142926e9b: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t275;
    *(uint8_t*)0x7fff001fed26 = t276;
    *(uint8_t*)0x7fff001fed25 = t277;
    *(uint8_t*)0x7fff001fed24 = t278;
    *(uint8_t*)0x7fff001fed23 = t279;
    *(uint8_t*)0x7fff001fed22 = t280;
    *(uint8_t*)0x7fff001fed21 = t281;
    *(uint64_t*)0x7fff001fed20 = v4312;

    // 0x142926ea2: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x142926eb5: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t282;
    *(uint8_t*)0x7fff001fee2d = t282;

    // 0x142926ee8: mov qword ptr [rcx + rax], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4338;

    // 0x142926f02: cmp r14, rax
    *(bytes<0>*)<sym> = t283;

    // 0x142926f0b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4434;

    // 0x142926f45: cmp r8, rax
    *(bytes<0>*)<sym> = t284;

    // 0x142926f50: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t285;

    // 0x142926f53: mov eax, ebx
    *(bytes<0>*)<sym> = t286;

    // 0x142926f58: movzx eax, al
    *(bytes<0>*)<sym> = t287;
    *(bytes<0>*)<sym> = t288;

    // 0x142926f5b: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t289;
    *(uint8_t*)0x7fff001fedb2 = t290;
    *(uint8_t*)0x7fff001fedb1 = t291;
    *(uint8_t*)0x7fff001fedb0 = v4536;
    *(uint32_t*)0x7fff001fedb0 = v4537;

    // 0x142926f60: and edi, ecx
    *(bytes<0>*)<sym> = t292;

    // 0x142927061: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xec82dbb197b7e147;

    // 0x1429270e3: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4899;

    // 0x1429270fb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x30;
    *(uint8_t*)0x7fff001fed8e = 0x8f;
    *(uint8_t*)0x7fff001fed8d = 0x2d;
    *(uint8_t*)0x7fff001fed8c = 0x14;
    *(uint8_t*)0x7fff001fed8b = 0xbd;
    *(uint8_t*)0x7fff001fed8a = 0x95;
    *(uint8_t*)0x7fff001fed89 = 0xfa;
    *(uint64_t*)0x7fff001fed88 = v5026;

    // 0x142927124: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5069;

    // 0x14292716e: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x52;
    *(uint8_t*)0x7fff001fedee = 0x10;
    *(uint8_t*)0x7fff001feded = 0x7a;
    *(uint8_t*)0x7fff001fedec = 0x49;
    *(uint8_t*)0x7fff001fedeb = 0xad;
    *(uint8_t*)0x7fff001fedea = 0x69;
    *(uint8_t*)0x7fff001fede9 = 0xba;
    *(uint64_t*)0x7fff001fede8 = v5163;

    // 0x142927182: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x14292718f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5208;

    // 0x1429271dc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t293;
    *(uint8_t*)0x7fff001fee0e = t294;
    *(uint8_t*)0x7fff001fee0d = t295;
    *(uint8_t*)0x7fff001fee0c = t296;
    *(uint8_t*)0x7fff001fee0b = t297;
    *(uint8_t*)0x7fff001fee0a = t298;
    *(uint8_t*)0x7fff001fee09 = t299;
    *(uint64_t*)0x7fff001fee08 = v5322;

    // 0x142927277: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5426;

    // 0x1429272df: cmp r13, r11
    *(bytes<0>*)<sym> = v5597;

    // 0x1429272ec: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429273cb: cmp r12, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429273d5: cmp r15, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429273e3: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = t300;
    *(uint8_t*)0x7fff001fee46 = t301;
    *(uint8_t*)0x7fff001fee45 = t302;
    *(uint8_t*)0x7fff001fee44 = t303;
    *(uint8_t*)0x7fff001fee43 = t304;
    *(uint8_t*)0x7fff001fee42 = t305;
    *(uint8_t*)0x7fff001fee41 = t306;
    *(uint64_t*)0x7fff001fee40 = v5932;

    // 0x1429273e6: mov qword ptr [r11 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0xff;
    *(uint8_t*)0x7fff001fee4e = 0xff;
    *(uint8_t*)0x7fff001fee4d = 0xff;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0xff;
    *(uint8_t*)0x7fff001fee4a = 0xff;
    *(uint8_t*)0x7fff001fee49 = 0xff;
    *(uint64_t*)0x7fff001fee48 = v5437;

    // 0x1429273ea: mov qword ptr [r11 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t307;
    *(uint8_t*)0x7fff001fee76 = t308;
    *(uint8_t*)0x7fff001fee75 = t309;
    *(uint8_t*)0x7fff001fee74 = t310;
    *(uint8_t*)0x7fff001fee73 = t311;
    *(uint8_t*)0x7fff001fee72 = t312;
    *(uint8_t*)0x7fff001fee71 = t313;
    *(uint64_t*)0x7fff001fee70 = v5519;

    // 0x1429273ee: mov qword ptr [r11 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5541;

    // 0x1429273f2: mov qword ptr [r11 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t314;
    *(uint8_t*)0x7fff001fee96 = t315;
    *(uint8_t*)0x7fff001fee95 = t316;
    *(uint8_t*)0x7fff001fee94 = t317;
    *(uint8_t*)0x7fff001fee93 = t318;
    *(uint8_t*)0x7fff001fee92 = t319;
    *(uint8_t*)0x7fff001fee91 = t320;
    *(uint64_t*)0x7fff001fee90 = v5748;

    // 0x1429273fd: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t321;
    *(uint8_t*)0x7fff001feece = t322;
    *(uint8_t*)0x7fff001feecd = t323;
    *(uint8_t*)0x7fff001feecc = t324;
    *(uint8_t*)0x7fff001feecb = t325;
    *(uint8_t*)0x7fff001feeca = t326;
    *(uint8_t*)0x7fff001feec9 = t327;
    *(uint64_t*)0x7fff001feec8 = v5989;

    // 0x142927404: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v5799;

    // 0x14292740b: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5832;

    // 0x142927463: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
    *(uint64_t*)0x7fff001fef40 = v6116;

    // 0x14292749d: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t335;
    *(uint8_t*)0x7fff001fef96 = t336;
    *(uint8_t*)0x7fff001fef95 = t337;
    *(uint8_t*)0x7fff001fef94 = t338;
    *(uint8_t*)0x7fff001fef93 = t339;
    *(uint8_t*)0x7fff001fef92 = t340;
    *(uint8_t*)0x7fff001fef91 = t341;
    *(uint64_t*)0x7fff001fef90 = v6170;

    // 0x1429274ea: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t342;
    *(uint8_t*)0x7fff001fefb6 = t343;
    *(uint8_t*)0x7fff001fefb5 = t344;
    *(uint8_t*)0x7fff001fefb4 = t345;
    *(uint8_t*)0x7fff001fefb3 = t346;
    *(uint8_t*)0x7fff001fefb2 = t347;
    *(uint8_t*)0x7fff001fefb1 = t348;
    *(uint64_t*)0x7fff001fefb0 = v6252;

    // 0x1429274f7: movzx eax, al
    *(bytes<0>*)<sym> = t349;
    *(bytes<0>*)<sym> = t350;

    // 0x14292751b: imul edx, eax, -0x4a
    *(bytes<0>*)<sym> = t351;

    // 0x142927521: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t352;
    *(uint8_t*)0x7fff001fee12 = t353;
    *(uint8_t*)0x7fff001fee11 = t354;
    *(uint32_t*)0x7fff001fee10 = v6281;

    // 0x142927524: lea r9d, [rdx + 0x42]
    *(bytes<0>*)<sym> = t355;

    // 0x142927528: lea eax, [r9 + rsi]
    *(bytes<0>*)<sym> = t356;

    // 0x14292752e: mov edi, eax
    *(bytes<0>*)<sym> = t357;

    // 0x14292754a: lea eax, [rcx + r9]
    *(bytes<0>*)<sym> = t358;

    // 0x142927553: mov ebx, eax
    *(bytes<0>*)<sym> = t359;

    // 0x14292756c: lea eax, [r9 + r13]
    *(bytes<0>*)<sym> = t360;

    // 0x14292757b: imul r8d, r10d, 0x4a
    *(bytes<0>*)<sym> = t361;

    // 0x142927599: mov dword ptr [rbp - 0xc], edi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x14292759f: mov eax, edx
    *(bytes<0>*)<sym> = t362;

    // 0x1429275ab: mov byte ptr [r11 + 0x198], r8b
    *(uint8_t*)0x7fff001fefd8 = t363;
    *(uint8_t*)0x7fff001fefd8 = t363;

    // 0x1429275b8: movzx eax, al
    *(bytes<0>*)<sym> = t364;
    *(bytes<0>*)<sym> = t365;

    // 0x1429275bf: and r8d, eax
    *(bytes<0>*)<sym> = t366;

    // 0x142927679: mov byte ptr [r11 + 0x19f], sil
    *(uint8_t*)0x7fff001fefdf = t367;
    *(uint8_t*)0x7fff001fefdf = t367;

    // 0x142927680: mov dword ptr [r11 + 0x199], ecx
    *(uint8_t*)0x7fff001fefdc = t368;
    *(uint8_t*)0x7fff001fefdb = t369;
    *(uint8_t*)0x7fff001fefda = t370;
    *(uint32_t*)0x7fff001fefd9 = t371;

    // 0x14292768b: mov word ptr [r11 + 0x19d], cx
    *(uint8_t*)0x7fff001fefde = t372;
    *(uint8_t*)0x7fff001fefdd = t373;
    *(uint16_t*)0x7fff001fefdd = t374;

    // 0x1429276b5: add edx, eax
    *(bytes<0>*)<sym> = t375;

    // 0x1429276b9: mov eax, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x1429276c0: mov byte ptr [r11 + 0x1a0], al
    *(uint8_t*)0x7fff001fefe0 = t377;
    *(uint8_t*)0x7fff001fefe0 = t377;

    // 0x1429276ce: mov byte ptr [r11 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = 0xf7;

    // 0x1429276dc: mov word ptr [r11 + 0x1a5], si
    *(uint8_t*)0x7fff001fefe6 = 0x7;
    *(uint8_t*)0x7fff001fefe5 = 0x36;
    *(uint16_t*)0x7fff001fefe5 = 0x736;

    // 0x1429276e8: mov dword ptr [r11 + 0x1a1], eax
    *(uint8_t*)0x7fff001fefe4 = 0x7e;
    *(uint8_t*)0x7fff001fefe3 = 0x90;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xc4;
    *(uint32_t*)0x7fff001fefe1 = 0x7e901fc4;

    // 0x1404390db: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x1404390e0;

    // 0x1404390e8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x1404390ec;

    // 0x17f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
