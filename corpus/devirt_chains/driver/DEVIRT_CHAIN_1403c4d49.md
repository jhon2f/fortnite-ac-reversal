# Devirtualized pseudocode — chain driver_1403c4d49

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c4d49` |
| seed | `0x75cd26adc9ee0a4a` |
| insns_emulated | `4000` |
| expected_insns | `956` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2ed822d5d1cf4a58` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 913 |
| raw mem_writes | 6967 |
| stmts after lifting | 7880 |
| constant-only writes before fold | 7145 |
| constant-only writes after fold  | 7145 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 6532 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x2ed822d5d1cf330c
   rcx = 0x600000000400
   rdx = 0x7fff001ff040
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2ed822d5d1cf4a5a
```

## CSE common sub-expressions

```
    t1 = (v4319 ^ v4315)
    t2 = (v4321 * v4315)
    t3 = (v4332 >> 0x3c)
    t4 = (v4341 >> 0x20)
    t5 = (v4343 >> (zext<64>(extract<7:0>(v4334)) & 0x3f))
    t6 = (v4350 ^ v4328)
    t7 = (v4375 * v4315)
    t8 = (v4388 ^ v4386)
    t9 = (v4390 * v4386)
   t10 = (v4401 >> 0x3c)
   t11 = (v4410 >> 0x20)
   t12 = (v4412 >> (zext<64>(extract<7:0>(v4403)) & 0x3f))
   t13 = (v4419 ^ v4397)
   t14 = (v4426 * v4386)
   t15 = (v4433 ^ v4382)
   t16 = (v4446 ^ v4444)
   t17 = (v4448 * v4444)
   t18 = (v4459 >> 0x3c)
   t19 = (v4468 >> 0x20)
   t20 = (v4470 >> (zext<64>(extract<7:0>(v4461)) & 0x3f))
   t21 = (v4484 ^ v4437)
   t22 = (v4477 ^ v4455)
   t23 = (v4504 * v4444)
   t24 = (v4511 ^ v4382)
   t25 = (v4522 ^ v4515)
   t26 = (v4582 | v4524)
   t27 = concat(extract<63:8>(v4584), ((v4589 == 1) ? 0x1 : 0x0))
   t28 = (v4595 ^ v4593)
   t29 = (v4597 * v4593)
   t30 = (v4608 >> 0x3c)
   t31 = (v4617 >> 0x20)
   t32 = (v4619 >> (zext<64>(extract<7:0>(v4610)) & 0x3f))
   t33 = (v4626 ^ v4604)
   t34 = (v4633 * v4593)
   t35 = (v4640 ^ v4382)
   t36 = (v4660 ^ v4653)
   t37 = concat(0x0, ((v4674 == 1) ? 0x1 : 0x0))
   t38 = (v4695 ^ v4693)
   t39 = (v4697 * v4693)
   t40 = (v4708 >> 0x3c)
   t41 = (v4717 >> 0x20)
   t42 = (v4719 >> (zext<64>(extract<7:0>(v4710)) & 0x3f))
   t43 = (v4726 ^ v4704)
   t44 = (v4751 * v4693)
   t45 = (v4758 ^ v4382)
   t46 = (v4798 + v4790)
   t47 = (v4824 ^ v4820)
   t48 = (v4826 * v4820)
   t49 = (v4837 >> 0x3c)
   t50 = (v4846 >> 0x20)
   t51 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
   t52 = (v4855 ^ v4833)
   t53 = (v4871 ^ v4869)
   t54 = (v4873 * v4869)
   t55 = (v4884 >> 0x3c)
   t56 = (v4893 >> 0x20)
   t57 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
   t58 = (v4862 * v4820)
   t59 = (v4902 ^ v4880)
   t60 = (v4913 * v4869)
   t61 = (v4920 ^ v4909)
   t62 = (v4933 ^ v4931)
   t63 = (v4935 * v4931)
   t64 = (v4946 >> 0x3c)
   t65 = (v4955 >> 0x20)
   t66 = (v4957 >> (zext<64>(extract<7:0>(v4948)) & 0x3f))
   t67 = (v4971 ^ v4924)
   t68 = (v4964 ^ v4942)
   t69 = (v4980 * v4931)
   t70 = (v4987 ^ v4909)
   t71 = (v4998 ^ v4991)
   t72 = (v5000 | v4973)
   t73 = concat(extract<63:8>(v5047), ((v5052 == 1) ? 0x1 : 0x0))
   t74 = concat(extract<63:8>(v5047), 0x0)
   t75 = (v5067 ^ v5063)
   t76 = (v5069 * v5063)
   t77 = (v5080 >> 0x3c)
   t78 = (v5089 >> 0x20)
   t79 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t80 = (v5098 ^ v5076)
   t81 = (v5105 * v5063)
   t82 = (v5112 ^ v4909)
   t83 = concat(0x0, ((v5138 == 1) ? 0x1 : 0x0))
   t84 = (v5146 ^ v5144)
   t85 = (v5148 * v5144)
   t86 = (v5159 >> 0x3c)
   t87 = (v5168 >> 0x20)
   t88 = (v5170 >> (zext<64>(extract<7:0>(v5161)) & 0x3f))
   t89 = (v5177 ^ v5155)
   t90 = (v5206 * v5144)
   t91 = (v5213 ^ v4909)
   t92 = (v5255 ^ v5253)
   t93 = (v5257 * v5253)
   t94 = (v5268 >> 0x3c)
   t95 = (v5277 >> 0x20)
   t96 = (v5279 >> (zext<64>(extract<7:0>(v5270)) & 0x3f))
   t97 = (v5293 + v5245)
   t98 = (v5286 ^ v5264)
   t99 = (v5303 * v5253)
  t100 = (v5316 ^ v5314)
  t101 = (v5318 * v5314)
  t102 = (v5329 >> 0x3c)
  t103 = (v5338 >> 0x20)
  t104 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
  t105 = (v5347 ^ v5325)
  t106 = (v5354 * v5314)
  t107 = (v5310 ^ v5361)
  t108 = (v5372 ^ v5365)
  t109 = (v5383 ^ v5381)
  t110 = (v5385 * v5381)
  t111 = (v5396 >> 0x3c)
  t112 = (v5405 >> 0x20)
  t113 = (v5407 >> (zext<64>(extract<7:0>(v5398)) & 0x3f))
  t114 = (v5414 ^ v5392)
  t115 = (v5421 * v5381)
  t116 = (v5428 ^ v5361)
  t117 = (v5439 ^ v5432)
  t118 = (v5441 | v5374)
  t119 = concat(0x2bca9b, ((v5503 == 1) ? 0x1 : 0x0))
  t120 = (v5509 ^ v5507)
  t121 = (v5511 * v5507)
  t122 = (v5522 >> 0x3c)
  t123 = (v5531 >> 0x20)
  t124 = (v5533 >> (zext<64>(extract<7:0>(v5524)) & 0x3f))
  t125 = (v5540 ^ v5518)
  t126 = (v5554 * v5507)
  t127 = (v5561 ^ v5361)
  t128 = concat(0x0, ((v5587 == 1) ? 0x1 : 0x0))
  t129 = (v4317 ^ v5591)
  t130 = (v5593 * v5591)
  t131 = (v5604 >> 0x3c)
  t132 = (v5613 >> 0x20)
  t133 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
  t134 = (v5622 ^ v5600)
  t135 = (v5638 * v5591)
  t136 = (v5645 ^ v5361)
  t137 = (v5701 + v5693)
  t138 = (v6160 - v6121)
  t139 = (v6292 - v6285)
  t140 = (v6302 + v6294)
  t141 = (v6312 | v4486)
  t142 = (v6314 | v4524)
  t143 = concat(0x9a438, ((v6339 == 0) ? 0x1 : 0x0))
  t144 = concat(0x9a438, (((v6339 == 0) ? 0x1 : 0x0) | 0x1))
  t145 = concat(0x9a438, ((((v6339 == 0) ? 0x1 : 0x0) | 0x1) & 0x1b))
  t146 = zext<?>(v6384)
  t147 = (v6304 * v6389)
  t148 = (v6409 - v6396)
  t149 = (v6425 + v6417)
  t150 = (v6396 + v6285)
  t151 = (v6443 + v6435)
  t152 = (v6542 - v6535)
  t153 = (v6544 * v6389)
  t154 = (v6558 - v6552)
  t155 = (v6576 + v6566)
  t156 = (v6606 - v6098)
  t157 = (v6608 * v6599)
  t158 = (v6616 + v6098)
  t159 = (v6639 + v6535)
  t160 = (v6780 - v6516)
  t161 = (v6790 + v6782)
  t162 = (v6792 * v6599)
  t163 = (v6800 + v6525)
  t164 = (v6909 + v3060)
  t165 = (v6917 - v6814)
  t166 = (v7223 - v7221)
  t167 = (v7233 + v7225)
  t168 = (v7288 - v7258)
  t169 = (v7314 + v7312)
  t170 = (v7383 + v5217)
  t171 = extract<63:56>(v2048)
  t172 = extract<55:48>(v2048)
  t173 = extract<47:40>(v2048)
  t174 = extract<39:32>(v2048)
  t175 = extract<31:24>(v2048)
  t176 = extract<23:16>(v2048)
  t177 = extract<15:8>(v2048)
  t178 = extract<63:56>(v2050)
  t179 = extract<55:48>(v2050)
  t180 = extract<47:40>(v2050)
  t181 = extract<39:32>(v2050)
  t182 = extract<31:24>(v2050)
  t183 = extract<23:16>(v2050)
  t184 = extract<15:8>(v2050)
  t185 = extract<63:56>(v2054)
  t186 = extract<55:48>(v2054)
  t187 = extract<47:40>(v2054)
  t188 = extract<39:32>(v2054)
  t189 = extract<31:24>(v2054)
  t190 = extract<23:16>(v2054)
  t191 = extract<15:8>(v2054)
  t192 = extract<63:56>(v2058)
  t193 = extract<55:48>(v2058)
  t194 = extract<47:40>(v2058)
  t195 = extract<39:32>(v2058)
  t196 = extract<31:24>(v2058)
  t197 = extract<23:16>(v2058)
  t198 = extract<15:8>(v2058)
  t199 = extract<63:56>(v2056)
  t200 = extract<55:48>(v2056)
  t201 = extract<47:40>(v2056)
  t202 = extract<39:32>(v2056)
  t203 = extract<31:24>(v2056)
  t204 = extract<23:16>(v2056)
  t205 = extract<15:8>(v2056)
  t206 = extract<63:56>(v2051)
  t207 = extract<55:48>(v2051)
  t208 = extract<47:40>(v2051)
  t209 = extract<39:32>(v2051)
  t210 = extract<31:24>(v2051)
  t211 = extract<23:16>(v2051)
  t212 = extract<15:8>(v2051)
  t213 = extract<63:56>(v2053)
  t214 = extract<55:48>(v2053)
  t215 = extract<47:40>(v2053)
  t216 = extract<39:32>(v2053)
  t217 = extract<31:24>(v2053)
  t218 = extract<23:16>(v2053)
  t219 = extract<15:8>(v2053)
  t220 = extract<63:56>(v2055)
  t221 = extract<55:48>(v2055)
  t222 = extract<47:40>(v2055)
  t223 = extract<39:32>(v2055)
  t224 = extract<31:24>(v2055)
  t225 = extract<23:16>(v2055)
  t226 = extract<15:8>(v2055)
  t227 = extract<63:56>(v2057)
  t228 = extract<55:48>(v2057)
  t229 = extract<47:40>(v2057)
  t230 = extract<39:32>(v2057)
  t231 = extract<31:24>(v2057)
  t232 = extract<23:16>(v2057)
  t233 = extract<15:8>(v2057)
  t234 = extract<63:56>(v2403)
  t235 = extract<55:48>(v2403)
  t236 = extract<47:40>(v2403)
  t237 = extract<39:32>(v2403)
  t238 = extract<31:24>(v2403)
  t239 = extract<23:16>(v2403)
  t240 = extract<15:8>(v2403)
  t241 = extract<63:56>(v2059)
  t242 = extract<55:48>(v2059)
  t243 = extract<47:40>(v2059)
  t244 = extract<39:32>(v2059)
  t245 = extract<31:24>(v2059)
  t246 = extract<23:16>(v2059)
  t247 = extract<15:8>(v2059)
  t248 = extract<63:56>(v2049)
  t249 = extract<55:48>(v2049)
  t250 = extract<47:40>(v2049)
  t251 = extract<39:32>(v2049)
  t252 = extract<31:24>(v2049)
  t253 = extract<23:16>(v2049)
  t254 = extract<15:8>(v2049)
  t255 = extract<63:56>(v2954)
  t256 = extract<55:48>(v2954)
  t257 = extract<47:40>(v2954)
  t258 = extract<39:32>(v2954)
  t259 = extract<31:24>(v2954)
  t260 = extract<23:16>(v2954)
  t261 = extract<15:8>(v2954)
  t262 = extract<63:56>(v2980)
  t263 = extract<55:48>(v2980)
  t264 = extract<47:40>(v2980)
  t265 = extract<39:32>(v2980)
  t266 = extract<31:24>(v2980)
  t267 = extract<23:16>(v2980)
  t268 = extract<15:8>(v2980)
  t269 = extract<63:56>(v3006)
  t270 = extract<55:48>(v3006)
  t271 = extract<47:40>(v3006)
  t272 = extract<39:32>(v3006)
  t273 = extract<31:24>(v3006)
  t274 = extract<23:16>(v3006)
  t275 = extract<15:8>(v3006)
  t276 = extract<63:56>(v3032)
  t277 = extract<55:48>(v3032)
  t278 = extract<47:40>(v3032)
  t279 = extract<39:32>(v3032)
  t280 = extract<31:24>(v3032)
  t281 = extract<23:16>(v3032)
  t282 = extract<15:8>(v3032)
  t283 = extract<63:56>(v3047)
  t284 = extract<55:48>(v3047)
  t285 = extract<47:40>(v3047)
  t286 = extract<39:32>(v3047)
  t287 = extract<31:24>(v3047)
  t288 = extract<23:16>(v3047)
  t289 = extract<15:8>(v3047)
  t290 = extract<63:56>(v3060)
  t291 = extract<55:48>(v3060)
  t292 = extract<47:40>(v3060)
  t293 = extract<39:32>(v3060)
  t294 = extract<31:24>(v3060)
  t295 = extract<23:16>(v3060)
  t296 = extract<15:8>(v3060)
  t297 = extract<63:56>(v4486)
  t298 = extract<55:48>(v4486)
  t299 = extract<47:40>(v4486)
  t300 = extract<39:32>(v4486)
  t301 = extract<31:24>(v4486)
  t302 = extract<23:16>(v4486)
  t303 = extract<15:8>(v4486)
  t304 = extract<63:56>(v4524)
  t305 = extract<55:48>(v4524)
  t306 = extract<47:40>(v4524)
  t307 = extract<39:32>(v4524)
  t308 = extract<31:24>(v4524)
  t309 = extract<23:16>(v4524)
  t310 = extract<15:8>(v4524)
  t311 = extract<63:56>(v4669)
  t312 = extract<55:48>(v4669)
  t313 = extract<47:40>(v4669)
  t314 = extract<39:32>(v4669)
  t315 = extract<31:24>(v4669)
  t316 = extract<23:16>(v4669)
  t317 = extract<15:8>(v4669)
  t318 = extract<63:56>(v4762)
  t319 = extract<55:48>(v4762)
  t320 = extract<47:40>(v4762)
  t321 = extract<39:32>(v4762)
  t322 = extract<31:24>(v4762)
  t323 = extract<23:16>(v4762)
  t324 = extract<15:8>(v4762)
  t325 = (v5116 - v5123)
  t326 = extract<63:56>(v5217)
  t327 = extract<55:48>(v5217)
  t328 = extract<47:40>(v5217)
  t329 = extract<39:32>(v5217)
  t330 = extract<31:24>(v5217)
  t331 = extract<23:16>(v5217)
  t332 = extract<15:8>(v5217)
  t333 = (v5565 - v5572)
  t334 = extract<63:56>(v5649)
  t335 = extract<55:48>(v5649)
  t336 = extract<47:40>(v5649)
  t337 = extract<39:32>(v5649)
  t338 = extract<31:24>(v5649)
  t339 = extract<23:16>(v5649)
  t340 = extract<15:8>(v5649)
  t341 = ((((v6339 == 0) ? 0x1 : 0x0) | 0x1) & 0x1b)
  t342 = zext<?>(v6383)
  t343 = extract<63:56>(v6466)
  t344 = extract<55:48>(v6466)
  t345 = extract<47:40>(v6466)
  t346 = extract<39:32>(v6466)
  t347 = extract<31:24>(v6466)
  t348 = extract<23:16>(v6466)
  t349 = extract<15:8>(v6466)
  t350 = extract<63:56>(v6620)
  t351 = extract<55:48>(v6620)
  t352 = extract<47:40>(v6620)
  t353 = extract<39:32>(v6620)
  t354 = extract<31:24>(v6620)
  t355 = extract<23:16>(v6620)
  t356 = extract<15:8>(v6620)
  t357 = extract<63:56>(v6647)
  t358 = extract<55:48>(v6647)
  t359 = extract<47:40>(v6647)
  t360 = extract<39:32>(v6647)
  t361 = extract<31:24>(v6647)
  t362 = extract<23:16>(v6647)
  t363 = extract<15:8>(v6647)
  t364 = extract<63:56>(v6804)
  t365 = extract<55:48>(v6804)
  t366 = extract<47:40>(v6804)
  t367 = extract<39:32>(v6804)
  t368 = extract<31:24>(v6804)
  t369 = extract<23:16>(v6804)
  t370 = extract<15:8>(v6804)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14235331d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408b8a1b: mov rbp, rsp
    rbp = v2770;

    // 0x1408b8a25: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1408b8a2d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1408b8a47: mov rsi, rcx
    rsi = v2824;

    // 0x1408b8a4a: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1408b8a84: mov r11, rsi
    r11 = v2826;

    // 0x1408b8ac3: mov r10, r8
    r10 = v2805;

    // 0x1408b8acd: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1408b8ae0: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1408b8af5: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1408b8afe: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1408b8b0a: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1408b8b19: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1408b8b21: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1408b8b30: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1408b8b7c: add rsi, rax
    rsi = v2903;

    // 0x1408b8bb1: sub rcx, rax
    rcx = v3219;

    // 0x1408b8bc4: add rsi, rax
    rsi = v3245;

    // 0x1408b8bcb: mov r12, r11
    r12 = v2882;

    // 0x1408b8bce: add rsi, rdx
    rsi = v3253;

    // 0x1408b8bdd: mov r11, r8
    r11 = v3045;

    // 0x1408b8be0: mov rcx, r8
    rcx = v3045;

    // 0x1408b8be6: mov rax, r8
    rax = v3045;

    // 0x1408b8bfe: mov rdx, r8
    rdx = v3326;

    // 0x1408b8c0c: mov rsi, rbx
    rsi = v3339;

    // 0x1408b8c1a: add rsi, r14
    rsi = v3352;

    // 0x1408b8c1d: mov r10, rsi
    r10 = v3356;

    // 0x1408b8c20: add rsi, rdx
    rsi = v3332;

    // 0x1408b8c94: mov rcx, rdx
    rcx = v3383;

    // 0x1408b8d2b: mov rdx, rax
    rdx = v3819;

    // 0x1408b8d38: mov r15, qword ptr [rbp - 0x20]
    r15 = v2941;

    // 0x1408b8d4c: mov rax, qword ptr [rbp - 0x70]
    rax = v3019;

    // 0x1408b8d53: mov rsi, rdx
    rsi = v3826;

    // 0x1408b8d70: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2967;

    // 0x1408b8d78: sub rdx, rcx
    rdx = v3889;

    // 0x1408b8d8c: mov r13, r12
    r13 = v3265;

    // 0x1408b8d8f: add rdi, rsi
    rdi = v3859;

    // 0x1408b8d92: add rdi, rcx
    rdi = v3927;

    // 0x1408b8da6: mov r14, qword ptr [rbp - 0x58]
    r14 = v2993;

    // 0x1408b8daa: mov rdx, r14
    rdx = v3956;

    // 0x1408b8db4: mov rcx, rdx
    rcx = v3967;

    // 0x1408b8dbb: mov r9, rdx
    r9 = v3967;

    // 0x1408b8dcf: mov r8, r14
    r8 = v3956;

    // 0x1408b8dd9: mov rcx, r8
    rcx = v4007;

    // 0x1408b8de0: mov rsi, r8
    rsi = v4007;

    // 0x1408b8e02: mov rdi, r14
    rdi = v3956;

    // 0x1408b8e0c: mov rcx, rdi
    rcx = v4069;

    // 0x1408b8e13: mov rax, rdi
    rax = v4069;

    // 0x1408b8e31: mov rdi, r14
    rdi = v3956;

    // 0x1408b8e3b: mov rcx, rdi
    rcx = v4127;

    // 0x1408b8e42: mov r8, rdi
    r8 = v4127;

    // 0x1408b8e9a: mov r8, r14
    r8 = v3956;

    // 0x1408b8ea4: mov rcx, r8
    rcx = v4247;

    // 0x1408b8eab: mov r9, r8
    r9 = v4247;

    // 0x1408b8ed1: mov r10, rcx
    r10 = v4311;

    // 0x1408b8ede: mov r14, qword ptr [rbp - 0x50]
    r14 = v3006;

    // 0x1408b8ee2: mov r8, r14
    r8 = v4317;

    // 0x1408b8ee5: xor r8, rax
    r8 = t1;

    // 0x1408b8ee8: imul r8, rax
    r8 = t2;

    // 0x1408b8eec: mov rcx, r8
    rcx = v4328;

    // 0x1408b8eef: shr rcx, 0x3c
    rcx = t3;

    // 0x1408b8ef3: mov rsi, r8
    rsi = v4328;

    // 0x1408b8ef6: shr rsi, 0x20
    rsi = t4;

    // 0x1408b8efa: shr rsi, cl
    rsi = t5;

    // 0x1408b8f04: xor rsi, r8
    rsi = t6;

    // 0x1408b8f07: imul rsi, rax
    rsi = t7;

    // 0x1408b8f15: mov r8, r14
    r8 = v4317;

    // 0x1408b8f18: xor r8, rdi
    r8 = t8;

    // 0x1408b8f1b: imul r8, rdi
    r8 = t9;

    // 0x1408b8f1f: mov rcx, r8
    rcx = v4397;

    // 0x1408b8f22: shr rcx, 0x3c
    rcx = t10;

    // 0x1408b8f26: mov rax, r8
    rax = v4397;

    // 0x1408b8f29: shr rax, 0x20
    rax = t11;

    // 0x1408b8f2d: shr rax, cl
    rax = t12;

    // 0x1408b8f30: xor rax, r8
    rax = t13;

    // 0x1408b8f33: imul rax, rdi
    rax = t14;

    // 0x1408b8f37: xor rax, rsi
    rax = t15;

    // 0x1408b8f44: mov r8, r14
    r8 = v4317;

    // 0x1408b8f47: xor r8, rdi
    r8 = t16;

    // 0x1408b8f4a: imul r8, rdi
    r8 = t17;

    // 0x1408b8f4e: mov rcx, r8
    rcx = v4455;

    // 0x1408b8f51: shr rcx, 0x3c
    rcx = t18;

    // 0x1408b8f55: mov r9, r8
    r9 = v4455;

    // 0x1408b8f58: shr r9, 0x20
    r9 = t19;

    // 0x1408b8f5c: shr r9, cl
    r9 = t20;

    // 0x1408b8f69: xor rcx, rax
    rcx = t21;

    // 0x1408b8f73: xor r9, r8
    r9 = t22;

    // 0x1408b8f76: imul r9, rdi
    r9 = t23;

    // 0x1408b8f7a: xor r9, rsi
    r9 = t24;

    // 0x1408b8f87: xor r8, r9
    r8 = t25;

    // 0x1408b8f98: mov r11, rbx
    r11 = v3897;

    // 0x1408b8fac: sub rdi, rdx
    rdi = v4568;

    // 0x1408b8fb3: mov rax, rcx
    rax = v4486;

    // 0x1408b8fb6: or rax, r8
    rax = t26;

    // 0x1408b8fb9: sete al
    rax = t27;

    // 0x1408b8fc6: mov r9, r14
    r9 = v4317;

    // 0x1408b8fc9: xor r9, r8
    r9 = t28;

    // 0x1408b8fcc: imul r9, r8
    r9 = t29;

    // 0x1408b8fd0: mov rcx, r9
    rcx = v4604;

    // 0x1408b8fd3: shr rcx, 0x3c
    rcx = t30;

    // 0x1408b8fd7: mov r10, r9
    r10 = v4604;

    // 0x1408b8fda: shr r10, 0x20
    r10 = t31;

    // 0x1408b8fde: shr r10, cl
    r10 = t32;

    // 0x1408b8fe1: xor r10, r9
    r10 = t33;

    // 0x1408b8fe4: imul r10, r8
    r10 = t34;

    // 0x1408b8fe8: mov rcx, rbx
    rcx = v3897;

    // 0x1408b8fed: xor r10, rsi
    r10 = t35;

    // 0x1408b8ffc: xor r8, r10
    r8 = t36;

    // 0x1408b9006: sete al
    rax = t37;

    // 0x1408b9009: mov r10, rax
    r10 = v4687;

    // 0x1408b9019: mov r9, r14
    r9 = v4317;

    // 0x1408b901c: xor r9, r8
    r9 = t38;

    // 0x1408b901f: imul r9, r8
    r9 = t39;

    // 0x1408b9023: mov rcx, r9
    rcx = v4704;

    // 0x1408b9026: shr rcx, 0x3c
    rcx = t40;

    // 0x1408b902a: mov r11, r9
    r11 = v4704;

    // 0x1408b902d: shr r11, 0x20
    r11 = t41;

    // 0x1408b9031: shr r11, cl
    r11 = t42;

    // 0x1408b903b: xor r11, r9
    r11 = t43;

    // 0x1408b903e: imul r11, r8
    r11 = t44;

    // 0x1408b9042: xor r11, rsi
    r11 = t45;

    // 0x1408b904c: add rdi, rdx
    rdi = v4542;

    // 0x1408b904f: mov rax, r11
    rax = v4762;

    // 0x1408b9052: sub rax, rdi
    rax = v4788;

    // 0x1408b905f: add r11, rax
    r11 = t46;

    // 0x1408b9066: add r11, rdi
    r11 = v4780;

    // 0x1408b9073: mov r8, qword ptr [rbp - 0x60]
    r8 = v3060;

    // 0x1408b9077: mov rsi, r8
    rsi = v4822;

    // 0x1408b907a: xor rsi, rdx
    rsi = t47;

    // 0x1408b907d: imul rsi, rdx
    rsi = t48;

    // 0x1408b9081: mov rcx, rsi
    rcx = v4833;

    // 0x1408b9084: shr rcx, 0x3c
    rcx = t49;

    // 0x1408b9088: mov rax, rsi
    rax = v4833;

    // 0x1408b908b: shr rax, 0x20
    rax = t50;

    // 0x1408b908f: shr rax, cl
    rax = t51;

    // 0x1408b9092: xor rax, rsi
    rax = t52;

    // 0x1408b909f: mov r9, r8
    r9 = v4822;

    // 0x1408b90a2: xor r9, rdi
    r9 = t53;

    // 0x1408b90a5: imul r9, rdi
    r9 = t54;

    // 0x1408b90a9: mov rcx, r9
    rcx = v4880;

    // 0x1408b90ac: shr rcx, 0x3c
    rcx = t55;

    // 0x1408b90b0: mov rsi, r9
    rsi = v4880;

    // 0x1408b90b3: shr rsi, 0x20
    rsi = t56;

    // 0x1408b90b7: shr rsi, cl
    rsi = t57;

    // 0x1408b90ba: imul rax, rdx
    rax = t58;

    // 0x1408b90be: xor rsi, r9
    rsi = t59;

    // 0x1408b90c1: imul rsi, rdi
    rsi = t60;

    // 0x1408b90c5: xor rsi, rax
    rsi = t61;

    // 0x1408b90d2: mov rdi, r8
    rdi = v4822;

    // 0x1408b90d5: xor rdi, rdx
    rdi = t62;

    // 0x1408b90d8: imul rdi, rdx
    rdi = t63;

    // 0x1408b90dc: mov rcx, rdi
    rcx = v4942;

    // 0x1408b90df: shr rcx, 0x3c
    rcx = t64;

    // 0x1408b90e3: mov r9, rdi
    r9 = v4942;

    // 0x1408b90e6: shr r9, 0x20
    r9 = t65;

    // 0x1408b90ea: shr r9, cl
    r9 = t66;

    // 0x1408b90f7: xor rcx, rsi
    rcx = t67;

    // 0x1408b90fa: xor r9, rdi
    r9 = t68;

    // 0x1408b90fd: imul r9, rdx
    r9 = t69;

    // 0x1408b9101: xor r9, rax
    r9 = t70;

    // 0x1408b910e: xor rdx, r9
    rdx = t71;

    // 0x1408b9114: mov r12, r15
    r12 = v3830;

    // 0x1408b9117: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3137;

    // 0x1408b9128: sub r9, r11
    r9 = v5020;

    // 0x1408b9136: or rdx, rcx
    rdx = t72;

    // 0x1408b9139: sete dl
    rdx = t73;

    // 0x1408b913c: and dl, sil
    rdx = t74;

    // 0x1408b9149: mov rbx, r8
    rbx = v4822;

    // 0x1408b914c: mov rdi, r8
    rdi = v4822;

    // 0x1408b914f: xor rdi, rsi
    rdi = t75;

    // 0x1408b9152: imul rdi, rsi
    rdi = t76;

    // 0x1408b9156: mov rcx, rdi
    rcx = v5076;

    // 0x1408b9159: shr rcx, 0x3c
    rcx = t77;

    // 0x1408b915d: mov r10, rdi
    r10 = v5076;

    // 0x1408b9160: shr r10, 0x20
    r10 = t78;

    // 0x1408b9164: shr r10, cl
    r10 = t79;

    // 0x1408b9167: xor r10, rdi
    r10 = t80;

    // 0x1408b916a: imul r10, rsi
    r10 = t81;

    // 0x1408b916e: xor r10, rax
    r10 = t82;

    // 0x1408b9180: sete sil
    rsi = t83;

    // 0x1408b9184: mov r8, rsi
    r8 = v5140;

    // 0x1408b9191: mov rdi, rbx
    rdi = v5065;

    // 0x1408b9194: xor rdi, rsi
    rdi = t84;

    // 0x1408b9197: imul rdi, rsi
    rdi = t85;

    // 0x1408b919b: mov rcx, rdi
    rcx = v5155;

    // 0x1408b919e: shr rcx, 0x3c
    rcx = t86;

    // 0x1408b91a2: mov r10, rdi
    r10 = v5155;

    // 0x1408b91a5: shr r10, 0x20
    r10 = t87;

    // 0x1408b91a9: shr r10, cl
    r10 = t88;

    // 0x1408b91b2: mov r15, r8
    r15 = v5186;

    // 0x1408b91b9: xor r10, rdi
    r10 = t89;

    // 0x1408b91bc: imul r10, rsi
    r10 = t90;

    // 0x1408b91c0: xor r10, rax
    r10 = t91;

    // 0x1408b91ca: mov rax, r10
    rax = v5217;

    // 0x1408b91cd: sub rax, r11
    rax = v5235;

    // 0x1408b91d0: sub rax, r9
    rax = v5237;

    // 0x1408b91dd: mov r10, r14
    r10 = v4317;

    // 0x1408b91e0: xor r10, rsi
    r10 = t92;

    // 0x1408b91e3: imul r10, rsi
    r10 = t93;

    // 0x1408b91e7: mov rcx, r10
    rcx = v5264;

    // 0x1408b91ea: shr rcx, 0x3c
    rcx = t94;

    // 0x1408b91ee: mov rdx, r10
    rdx = v5264;

    // 0x1408b91f1: shr rdx, 0x20
    rdx = t95;

    // 0x1408b91f5: shr rdx, cl
    rdx = t96;

    // 0x1408b9202: add r8, rax
    r8 = t97;

    // 0x1408b9205: xor rdx, r10
    rdx = t98;

    // 0x1408b9208: imul rdx, rsi
    rdx = t99;

    // 0x1408b9216: mov r10, r14
    r10 = v4317;

    // 0x1408b9219: xor r10, rsi
    r10 = t100;

    // 0x1408b921c: imul r10, rsi
    r10 = t101;

    // 0x1408b9220: mov rcx, r10
    rcx = v5325;

    // 0x1408b9223: shr rcx, 0x3c
    rcx = t102;

    // 0x1408b9227: mov rdi, r10
    rdi = v5325;

    // 0x1408b922a: shr rdi, 0x20
    rdi = t103;

    // 0x1408b922e: shr rdi, cl
    rdi = t104;

    // 0x1408b9231: xor rdi, r10
    rdi = t105;

    // 0x1408b9234: imul rdi, rsi
    rdi = t106;

    // 0x1408b9238: xor rdx, rdi
    rdx = t107;

    // 0x1408b9245: xor r10, rdx
    r10 = t108;

    // 0x1408b9252: mov rsi, r14
    rsi = v4317;

    // 0x1408b9255: xor rsi, rdx
    rsi = t109;

    // 0x1408b9258: imul rsi, rdx
    rsi = t110;

    // 0x1408b925c: mov rcx, rsi
    rcx = v5392;

    // 0x1408b925f: shr rcx, 0x3c
    rcx = t111;

    // 0x1408b9263: mov rbx, rsi
    rbx = v5392;

    // 0x1408b9266: shr rbx, 0x20
    rbx = t112;

    // 0x1408b926a: shr rbx, cl
    rbx = t113;

    // 0x1408b926d: xor rbx, rsi
    rbx = t114;

    // 0x1408b9270: imul rbx, rdx
    rbx = t115;

    // 0x1408b9274: xor rbx, rdi
    rbx = t116;

    // 0x1408b9281: xor rcx, rbx
    rcx = t117;

    // 0x1408b9292: add rdx, r11
    rdx = v4812;

    // 0x1408b929f: sub rsi, rdx
    rsi = v5471;

    // 0x1408b92ad: or rcx, r10
    rcx = t118;

    // 0x1408b92b0: sete bl
    rbx = t119;

    // 0x1408b92bd: mov rax, r14
    rax = v4317;

    // 0x1408b92c0: xor rax, r10
    rax = t120;

    // 0x1408b92c3: imul rax, r10
    rax = t121;

    // 0x1408b92c7: mov rcx, rax
    rcx = v5518;

    // 0x1408b92ca: shr rcx, 0x3c
    rcx = t122;

    // 0x1408b92ce: mov r15, rax
    r15 = v5518;

    // 0x1408b92d1: shr r15, 0x20
    r15 = t123;

    // 0x1408b92d5: shr r15, cl
    r15 = t124;

    // 0x1408b92db: xor r15, rax
    r15 = t125;

    // 0x1408b92de: imul r15, r10
    r15 = t126;

    // 0x1408b92e2: xor r15, rdi
    r15 = t127;

    // 0x1408b92f5: sete r12b
    r12 = t128;

    // 0x1408b9303: xor r14, rax
    r14 = t129;

    // 0x1408b9306: imul r14, rax
    r14 = t130;

    // 0x1408b930a: mov rcx, r14
    rcx = v5600;

    // 0x1408b930d: shr rcx, 0x3c
    rcx = t131;

    // 0x1408b9311: mov r13, r14
    r13 = v5600;

    // 0x1408b9314: shr r13, 0x20
    r13 = t132;

    // 0x1408b9318: shr r13, cl
    r13 = t133;

    // 0x1408b9321: xor r13, r14
    r13 = t134;

    // 0x1408b9324: imul r13, rax
    r13 = t135;

    // 0x1408b9328: xor r13, rdi
    r13 = t136;

    // 0x1408b9332: mov rax, r13
    rax = v5649;

    // 0x1408b9335: sub rax, r11
    rax = v5667;

    // 0x1408b9338: sub rax, r9
    rax = v5669;

    // 0x1408b933b: sub rax, r8
    rax = v5677;

    // 0x1408b933e: sub rax, rsi
    rax = v5685;

    // 0x1408b934b: add rcx, rax
    rcx = t137;

    // 0x1408b934e: add rdx, qword ptr [rbp - 0x78]
    rdx = v2792;

    // 0x1408b9352: add rdx, rsi
    rdx = v5711;

    // 0x1408b9366: add rax, rcx
    rax = v5729;

    // 0x1408b9372: mov r13, qword ptr [rbp - 0x58]
    r13 = v2993;

    // 0x1408b9394: mov r8, r13
    r8 = v5762;

    // 0x1408b939b: mov rsi, r13
    rsi = v5762;

    // 0x1408b93d9: mov r9, r13
    r9 = v5762;

    // 0x1408b93e0: mov r15, r13
    r15 = v5762;

    // 0x1408b941b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3267;

    // 0x1408b9422: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3935;

    // 0x1408b9452: mov rax, r15
    rax = v6098;

    // 0x1408b9458: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4550;

    // 0x1408b9460: add rax, r13
    rax = v5762;

    // 0x1408b9463: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5030;

    // 0x1408b9467: or rsi, qword ptr [rbp - 0x48]
    rsi = v5186;

    // 0x1408b946b: mov rdx, rsi
    rdx = v6131;

    // 0x1408b946e: mov r11, rsi
    r11 = v6131;

    // 0x1408b9475: or rdx, qword ptr [rbp - 0x30]
    rdx = v4733;

    // 0x1408b9479: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2954;

    // 0x1408b9480: sub rsi, rax
    rsi = t138;

    // 0x1408b9487: mov rdi, rsi
    rdi = v6170;

    // 0x1408b948a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2849;

    // 0x1408b94a6: add rax, rdi
    rax = v6121;

    // 0x1408b94a9: sub rsi, rdi
    rsi = v6178;

    // 0x1408b94ac: sub rdx, rdi
    rdx = v6192;

    // 0x1408b94af: mov r10, qword ptr [rbp - 0x40]
    r10 = v5481;

    // 0x1408b94b7: add rax, rsi
    rax = v6200;

    // 0x1408b94ba: sub rdx, rsi
    rdx = v6216;

    // 0x1408b94ca: mov rcx, r12
    rcx = v5631;

    // 0x1408b94d5: add rdi, rax
    rdi = v6230;

    // 0x1408b94e2: mov r14, qword ptr [rbp - 0x20]
    r14 = v2941;

    // 0x1408b94e9: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2980;

    // 0x1408b94f0: sub rdx, rax
    rdx = t139;

    // 0x1408b94fd: add rsi, rdx
    rsi = t140;

    // 0x1408b9500: mov r9, qword ptr [rbp - 0x88]
    r9 = v4669;

    // 0x1408b9507: or r9, qword ptr [rbp - 0x98]
    r9 = t141;

    // 0x1408b951a: or r9, qword ptr [rbp - 0xa0]
    r9 = t142;

    // 0x1408b9521: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x1408b9528: mov r9, qword ptr [rbp - 0x18]
    r9 = v5741;

    // 0x1408b9535: setne bl
    rbx = t143;

    // 0x1408b9538: or bl, r8b
    rbx = t144;

    // 0x1408b953b: and bl, dl
    rbx = t145;

    // 0x1408b953d: movzx edx, bl
    rdx = t146;

    // 0x1408b9540: mov r8, r11
    r8 = v6140;

    // 0x1408b9543: or r8, rdx
    r8 = v6385;

    // 0x1408b9546: imul rsi, r8
    rsi = t147;

    // 0x1408b955a: sub rdi, rsi
    rdi = t148;

    // 0x1408b9567: add r11, rdi
    r11 = t149;

    // 0x1408b956a: add rsi, rax
    rsi = t150;

    // 0x1408b9577: add rax, rsi
    rax = t151;

    // 0x1408b957a: mov r9, rcx
    r9 = v6256;

    // 0x1408b957d: or r9, r10
    r9 = v6224;

    // 0x1408b9584: add rax, r11
    rax = v6445;

    // 0x1408b9596: mov r10, r14
    r10 = v6283;

    // 0x1408b95c7: mov r11, rax
    r11 = v6506;

    // 0x1408b95cd: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3032;

    // 0x1408b95d4: sub rbx, r11
    rbx = t152;

    // 0x1408b95d7: imul rbx, r8
    rbx = t153;

    // 0x1408b95db: mov r8, qword ptr [rbp - 0x100]
    r8 = v3201;

    // 0x1408b95e5: sub r8, rbx
    r8 = t154;

    // 0x1408b95e8: mov r14, rbx
    r14 = v6552;

    // 0x1408b95f5: add rbx, r8
    rbx = t155;

    // 0x1408b95fc: mov r8, r9
    r8 = v6455;

    // 0x1408b95ff: or r8, qword ptr [rbp - 0x10]
    r8 = v6131;

    // 0x1408b9603: or rdx, r8
    rdx = v6385;

    // 0x1408b9606: mov r9, qword ptr [rbp - 0x50]
    r9 = v3006;

    // 0x1408b960a: sub r9, r15
    r9 = t156;

    // 0x1408b960d: imul r9, rdx
    r9 = t157;

    // 0x1408b9611: add r9, r15
    r9 = t158;

    // 0x1408b9619: add rbx, r14
    rbx = v6574;

    // 0x1408b961c: add rbx, r11
    rbx = t159;

    // 0x1408b9627: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3826;

    // 0x1408b962e: mov r9, rbx
    r9 = v6666;

    // 0x1408b9631: mov r14, qword ptr [rbp - 0x68]
    r14 = v4357;

    // 0x1408b9655: add rcx, rbx
    rcx = v6666;

    // 0x1408b9665: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3045;

    // 0x1408b9670: add rbx, r11
    rbx = v6696;

    // 0x1408b9673: add r11, r9
    r11 = v6696;

    // 0x1408b9676: mov r9, qword ptr [rbp - 0x30]
    r9 = v4733;

    // 0x1408b967a: or r9, qword ptr [rbp - 0x28]
    r9 = v4550;

    // 0x1408b9682: add rcx, rbx
    rcx = v6688;

    // 0x1408b9685: sub r11, rbx
    r11 = v6720;

    // 0x1408b968c: add r11, rcx
    r11 = v6741;

    // 0x1408b9697: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3047;

    // 0x1408b969e: sub rcx, rsi
    rcx = t160;

    // 0x1408b96ab: add rsi, rcx
    rsi = t161;

    // 0x1408b96ae: imul rsi, rdx
    rsi = t162;

    // 0x1408b96b2: add rsi, rdi
    rsi = t163;

    // 0x1408b96cc: mov r11, qword ptr [rbp - 0x38]
    r11 = v2828;

    // 0x1408b96fe: sub rcx, rdx
    rcx = v6875;

    // 0x1408b9705: mov r8, rcx
    r8 = v6877;

    // 0x1408b9715: add rcx, qword ptr [rbp - 0x60]
    rcx = t164;

    // 0x1408b9719: sub rcx, rbx
    rcx = t165;

    // 0x1408b9739: mov r15, r9
    r15 = v6952;

    // 0x1408b973f: sub rcx, rax
    rcx = v6925;

    // 0x1408b9742: mov r10, qword ptr [rbp - 0x10]
    r10 = v6131;

    // 0x1408b9757: mov rbx, r13
    rbx = v5762;

    // 0x1408b9769: mov r14, r12
    r14 = v6341;

    // 0x1408b97ae: add rdx, rdi
    rdx = v6885;

    // 0x1408b97b1: sub r9, rax
    r9 = v7098;

    // 0x1408b97b4: sub rsi, rax
    rsi = v7100;

    // 0x1408b97b7: add rdx, rax
    rdx = v7108;

    // 0x1408b97ba: sub r9, rcx
    r9 = v7116;

    // 0x1408b97bd: sub rsi, rcx
    rsi = v7124;

    // 0x1408b97c0: add rdx, rcx
    rdx = v7132;

    // 0x1408b97c3: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5481;

    // 0x1408b97cb: sub rsi, r9
    rsi = v7148;

    // 0x1408b97ce: add rdx, r9
    rdx = v7156;

    // 0x1408b97de: mov r15, qword ptr [rbp - 0x80]
    r15 = v5631;

    // 0x1408b97e6: add rax, rsi
    rax = v7188;

    // 0x1408b97f0: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4192;

    // 0x1408b97f7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4762;

    // 0x1408b97fe: sub rcx, r8
    rcx = t166;

    // 0x1408b980b: add rax, rcx
    rax = t167;

    // 0x1408b981c: mov r11, qword ptr [rbp - 0x30]
    r11 = v4733;

    // 0x1408b9824: lea rdx, [r8 + rax]
    rdx = v7221;

    // 0x1408b9828: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x1408b983f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5649;

    // 0x1408b9846: sub rcx, rdx
    rcx = t168;

    // 0x1408b9849: mov r12, r10
    r12 = v6978;

    // 0x1408b9850: sub rcx, rsi
    rcx = v7290;

    // 0x1408b9853: mov rdx, rcx
    rdx = v7304;

    // 0x1408b9860: add rcx, rdx
    rcx = t169;

    // 0x1408b9866: mov rdx, rdi
    rdx = v7260;

    // 0x1408b9869: add r8, rax
    r8 = v7324;

    // 0x1408b986c: add r8, rsi
    r8 = v7334;

    // 0x1408b9880: add rax, rcx
    rax = v7352;

    // 0x1408b9894: add rax, qword ptr [rbp - 0xa8]
    rax = t170;

    // 0x1408b98a0: mov r10, qword ptr [rbp - 0x70]
    r10 = v3019;

    // 0x1408b98b4: add rcx, rax
    rcx = v7409;

    // 0x1408b98c8: mov r9, qword ptr [rbp - 0x68]
    r9 = v4357;

    // 0x1408b98da: add rcx, rax
    rcx = v7444;

    // 0x1408b98e2: sub rax, rcx
    rax = v7440;

    // 0x1408b98ef: add rdx, rax
    rdx = v7466;

    // 0x1408b98f6: sub rax, rdx
    rax = v7458;

    // 0x1408b9903: add rsi, rax
    rsi = v7488;

    // 0x1408b990a: sub rax, rsi
    rax = v7480;

    // 0x1408b9917: add rdi, rax
    rdi = v7510;

    // 0x1408b992c: sub rax, rdi
    rax = v7502;

    // 0x1408b992f: add rax, r8
    rax = v7524;

    // 0x1408b9936: add r9, r10
    r9 = v7397;

    // 0x1408b9939: add r9, rcx
    r9 = v7550;

    // 0x1408b993c: add r9, rdx
    r9 = v7558;

    // 0x1408b993f: add r9, rsi
    r9 = v7566;

    // 0x1408b9942: add r9, rdi
    r9 = v7574;

    // 0x1408b9945: add r9, rax
    r9 = v7582;

    // 0x1408b9959: mov r12, r14
    r12 = v7016;

    // 0x1408b9963: pop rbp
    rbp = v2057;

    // 0x1403a03c1: mov rsp, r12
    rsp = v7616;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6273;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6466;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6620;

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
    r9 = v6647;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6761;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6804;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7202;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a03d1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t171;
    *(uint8_t*)0x7fff001fee4e = t172;
    *(uint8_t*)0x7fff001fee4d = t173;
    *(uint8_t*)0x7fff001fee4c = t174;
    *(uint8_t*)0x7fff001fee4b = t175;
    *(uint8_t*)0x7fff001fee4a = t176;
    *(uint8_t*)0x7fff001fee49 = t177;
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
    *(uint8_t*)0x7fff001fee77 = t178;
    *(uint8_t*)0x7fff001fee76 = t179;
    *(uint8_t*)0x7fff001fee75 = t180;
    *(uint8_t*)0x7fff001fee74 = t181;
    *(uint8_t*)0x7fff001fee73 = t182;
    *(uint8_t*)0x7fff001fee72 = t183;
    *(uint8_t*)0x7fff001fee71 = t184;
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
    *(uint8_t*)0x7fff001fee97 = t185;
    *(uint8_t*)0x7fff001fee96 = t186;
    *(uint8_t*)0x7fff001fee95 = t187;
    *(uint8_t*)0x7fff001fee94 = t188;
    *(uint8_t*)0x7fff001fee93 = t189;
    *(uint8_t*)0x7fff001fee92 = t190;
    *(uint8_t*)0x7fff001fee91 = t191;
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
    *(uint8_t*)0x7fff001feecf = t192;
    *(uint8_t*)0x7fff001feece = t193;
    *(uint8_t*)0x7fff001feecd = t194;
    *(uint8_t*)0x7fff001feecc = t195;
    *(uint8_t*)0x7fff001feecb = t196;
    *(uint8_t*)0x7fff001feeca = t197;
    *(uint8_t*)0x7fff001feec9 = t198;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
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
    *(uint8_t*)0x7fff001fef2f = t206;
    *(uint8_t*)0x7fff001fef2e = t207;
    *(uint8_t*)0x7fff001fef2d = t208;
    *(uint8_t*)0x7fff001fef2c = t209;
    *(uint8_t*)0x7fff001fef2b = t210;
    *(uint8_t*)0x7fff001fef2a = t211;
    *(uint8_t*)0x7fff001fef29 = t212;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t213;
    *(uint8_t*)0x7fff001fef3e = t214;
    *(uint8_t*)0x7fff001fef3d = t215;
    *(uint8_t*)0x7fff001fef3c = t216;
    *(uint8_t*)0x7fff001fef3b = t217;
    *(uint8_t*)0x7fff001fef3a = t218;
    *(uint8_t*)0x7fff001fef39 = t219;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t220;
    *(uint8_t*)0x7fff001fef46 = t221;
    *(uint8_t*)0x7fff001fef45 = t222;
    *(uint8_t*)0x7fff001fef44 = t223;
    *(uint8_t*)0x7fff001fef43 = t224;
    *(uint8_t*)0x7fff001fef42 = t225;
    *(uint8_t*)0x7fff001fef41 = t226;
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
    *(uint8_t*)0x7fff001fef67 = t227;
    *(uint8_t*)0x7fff001fef66 = t228;
    *(uint8_t*)0x7fff001fef65 = t229;
    *(uint8_t*)0x7fff001fef64 = t230;
    *(uint8_t*)0x7fff001fef63 = t231;
    *(uint8_t*)0x7fff001fef62 = t232;
    *(uint8_t*)0x7fff001fef61 = t233;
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
    *(uint8_t*)0x7fff001fef97 = t234;
    *(uint8_t*)0x7fff001fef96 = t235;
    *(uint8_t*)0x7fff001fef95 = t236;
    *(uint8_t*)0x7fff001fef94 = t237;
    *(uint8_t*)0x7fff001fef93 = t238;
    *(uint8_t*)0x7fff001fef92 = t239;
    *(uint8_t*)0x7fff001fef91 = t240;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t241;
    *(uint8_t*)0x7fff001fef9e = t242;
    *(uint8_t*)0x7fff001fef9d = t243;
    *(uint8_t*)0x7fff001fef9c = t244;
    *(uint8_t*)0x7fff001fef9b = t245;
    *(uint8_t*)0x7fff001fef9a = t246;
    *(uint8_t*)0x7fff001fef99 = t247;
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
    *(uint8_t*)0x7fff001fefb7 = t248;
    *(uint8_t*)0x7fff001fefb6 = t249;
    *(uint8_t*)0x7fff001fefb5 = t250;
    *(uint8_t*)0x7fff001fefb4 = t251;
    *(uint8_t*)0x7fff001fefb3 = t252;
    *(uint8_t*)0x7fff001fefb2 = t253;
    *(uint8_t*)0x7fff001fefb1 = t254;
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

    // 0x1403c4d60: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14235332e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14235333f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408b8a1a: push rbp
    *(uint8_t*)0x7fff001fee37 = t227;
    *(uint8_t*)0x7fff001fee36 = t228;
    *(uint8_t*)0x7fff001fee35 = t229;
    *(uint8_t*)0x7fff001fee34 = t230;
    *(uint8_t*)0x7fff001fee33 = t231;
    *(uint8_t*)0x7fff001fee32 = t232;
    *(uint8_t*)0x7fff001fee31 = t233;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408b8a29: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xbb;
    *(uint8_t*)0x7fff001fedbe = 0xfa;
    *(uint8_t*)0x7fff001fedbd = 0xdc;
    *(uint8_t*)0x7fff001fedbc = 0xae;
    *(uint8_t*)0x7fff001fedbb = 0x33;
    *(uint8_t*)0x7fff001fedba = 0x4a;
    *(uint8_t*)0x7fff001fedb9 = 0x37;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1408b8a41: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3f997f3495681900;

    // 0x1408b8a6f: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x41;
    *(uint8_t*)0x7fff001fed4e = 0x8d;
    *(uint8_t*)0x7fff001fed4d = 0x13;
    *(uint8_t*)0x7fff001fed4c = 0xc6;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0x70;
    *(uint8_t*)0x7fff001fed49 = 0xf5;
    *(uint64_t*)0x7fff001fed48 = v2849;

    // 0x1408b8aad: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xf04738af06f1186f;

    // 0x1408b8ab0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1408b8ac0: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xf04738af06f11870;

    // 0x1408b8ac6: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1408b8ad2: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t255;
    *(uint8_t*)0x7fff001fed56 = t256;
    *(uint8_t*)0x7fff001fed55 = t257;
    *(uint8_t*)0x7fff001fed54 = t258;
    *(uint8_t*)0x7fff001fed53 = t259;
    *(uint8_t*)0x7fff001fed52 = t260;
    *(uint8_t*)0x7fff001fed51 = t261;
    *(uint64_t*)0x7fff001fed50 = v2954;

    // 0x1408b8adc: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x1408b8ae5: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t262;
    *(uint8_t*)0x7fff001fed3e = t263;
    *(uint8_t*)0x7fff001fed3d = t264;
    *(uint8_t*)0x7fff001fed3c = t265;
    *(uint8_t*)0x7fff001fed3b = t266;
    *(uint8_t*)0x7fff001fed3a = t267;
    *(uint8_t*)0x7fff001fed39 = t268;
    *(uint64_t*)0x7fff001fed38 = v2980;

    // 0x1408b8af1: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v2993;

    // 0x1408b8afa: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t269;
    *(uint8_t*)0x7fff001fede6 = t270;
    *(uint8_t*)0x7fff001fede5 = t271;
    *(uint8_t*)0x7fff001fede4 = t272;
    *(uint8_t*)0x7fff001fede3 = t273;
    *(uint8_t*)0x7fff001fede2 = t274;
    *(uint8_t*)0x7fff001fede1 = t275;
    *(uint64_t*)0x7fff001fede0 = v3006;

    // 0x1408b8b06: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3019;

    // 0x1408b8b12: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t276;
    *(uint8_t*)0x7fff001fed2e = t277;
    *(uint8_t*)0x7fff001fed2d = t278;
    *(uint8_t*)0x7fff001fed2c = t279;
    *(uint8_t*)0x7fff001fed2b = t280;
    *(uint8_t*)0x7fff001fed2a = t281;
    *(uint8_t*)0x7fff001fed29 = t282;
    *(uint64_t*)0x7fff001fed28 = v3032;

    // 0x1408b8b29: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t283;
    *(uint8_t*)0x7fff001fed26 = t284;
    *(uint8_t*)0x7fff001fed25 = t285;
    *(uint8_t*)0x7fff001fed24 = t286;
    *(uint8_t*)0x7fff001fed23 = t287;
    *(uint8_t*)0x7fff001fed22 = t288;
    *(uint8_t*)0x7fff001fed21 = t289;
    *(uint64_t*)0x7fff001fed20 = v3047;

    // 0x1408b8b38: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t290;
    *(uint8_t*)0x7fff001fedd6 = t291;
    *(uint8_t*)0x7fff001fedd5 = t292;
    *(uint8_t*)0x7fff001fedd4 = t293;
    *(uint8_t*)0x7fff001fedd3 = t294;
    *(uint8_t*)0x7fff001fedd2 = t295;
    *(uint8_t*)0x7fff001fedd1 = t296;
    *(uint64_t*)0x7fff001fedd0 = v3060;

    // 0x1408b8b3c: mov word ptr [rdx + rcx], si
    *(uint8_t*)0x7fff001fed19 = 0x2;
    *(uint8_t*)0x7fff001fed18 = 0x93;
    *(uint16_t*)0x7fff001fed18 = 0x293;

    // 0x1408b8b6d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x565fabd4a25d9338;

    // 0x1408b8b70: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x14;
    *(uint8_t*)0x7fff001fee16 = 0x13;
    *(uint8_t*)0x7fff001fee15 = 0xa5;
    *(uint8_t*)0x7fff001fee14 = 0xbc;
    *(uint8_t*)0x7fff001fee13 = 0x2b;
    *(uint8_t*)0x7fff001fee12 = 0xca;
    *(uint8_t*)0x7fff001fee11 = 0x9b;
    *(uint64_t*)0x7fff001fee10 = v2941;

    // 0x1408b8b78: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3137;

    // 0x1408b8b82: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2828;

    // 0x1408b8ba7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x26;
    *(uint8_t*)0x7fff001fed36 = 0xec;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0xb8;
    *(uint8_t*)0x7fff001fed33 = 0x25;
    *(uint8_t*)0x7fff001fed32 = 0xee;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3201;

    // 0x1408b8bd1: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xc0;
    *(uint8_t*)0x7fff001fed66 = 0xa8;
    *(uint8_t*)0x7fff001fed65 = 0xd7;
    *(uint8_t*)0x7fff001fed64 = 0x95;
    *(uint8_t*)0x7fff001fed63 = 0x6d;
    *(uint8_t*)0x7fff001fed62 = 0x9a;
    *(uint8_t*)0x7fff001fed61 = 0x7a;
    *(uint64_t*)0x7fff001fed60 = v3267;

    // 0x1408b8be9: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3045;

    // 0x1408b8c64: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408b8c9d: cmp r14, r10
    *(bytes<0>*)<sym> = v3352;

    // 0x1408b8ca3: cmp rdx, r10
    *(bytes<0>*)<sym> = v3383;

    // 0x1408b8cc5: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x1cf330c;

    // 0x1408b8cfd: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408b8d08: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x116ae8;

    // 0x1408b8d56: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x2e;
    *(uint8_t*)0x7fff001fed6e = 0xd8;
    *(uint8_t*)0x7fff001fed6d = 0x22;
    *(uint8_t*)0x7fff001fed6c = 0xd5;
    *(uint8_t*)0x7fff001fed6b = 0xd1;
    *(uint8_t*)0x7fff001fed6a = 0xcf;
    *(uint8_t*)0x7fff001fed69 = 0x33;
    *(uint64_t*)0x7fff001fed68 = v3826;

    // 0x1408b8d95: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x2e;
    *(uint8_t*)0x7fff001fed86 = 0xd8;
    *(uint8_t*)0x7fff001fed85 = 0x22;
    *(uint8_t*)0x7fff001fed84 = 0xd5;
    *(uint8_t*)0x7fff001fed83 = 0xd1;
    *(uint8_t*)0x7fff001fed82 = 0xcf;
    *(uint8_t*)0x7fff001fed81 = 0x33;
    *(uint64_t*)0x7fff001fed80 = v3935;

    // 0x1408b8e73: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x3e;
    *(uint8_t*)0x7fff001fed5e = 0x31;
    *(uint8_t*)0x7fff001fed5d = 0x38;
    *(uint8_t*)0x7fff001fed5c = 0xad;
    *(uint8_t*)0x7fff001fed5b = 0x2d;
    *(uint8_t*)0x7fff001fed5a = 0x7b;
    *(uint8_t*)0x7fff001fed59 = 0x7d;
    *(uint64_t*)0x7fff001fed58 = v4192;

    // 0x1408b8ecb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x55454e7b12cce40e;

    // 0x1408b8f00: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4357;

    // 0x1408b8f6c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t297;
    *(uint8_t*)0x7fff001fed9e = t298;
    *(uint8_t*)0x7fff001fed9d = t299;
    *(uint8_t*)0x7fff001fed9c = t300;
    *(uint8_t*)0x7fff001fed9b = t301;
    *(uint8_t*)0x7fff001fed9a = t302;
    *(uint8_t*)0x7fff001fed99 = t303;
    *(uint64_t*)0x7fff001fed98 = v4486;

    // 0x1408b8f8a: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t304;
    *(uint8_t*)0x7fff001fed96 = t305;
    *(uint8_t*)0x7fff001fed95 = t306;
    *(uint8_t*)0x7fff001fed94 = t307;
    *(uint8_t*)0x7fff001fed93 = t308;
    *(uint8_t*)0x7fff001fed92 = t309;
    *(uint8_t*)0x7fff001fed91 = t310;
    *(uint64_t*)0x7fff001fed90 = v4524;

    // 0x1408b8f9e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4550;

    // 0x1408b8fff: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t311;
    *(uint8_t*)0x7fff001fedae = t312;
    *(uint8_t*)0x7fff001fedad = t313;
    *(uint8_t*)0x7fff001fedac = t314;
    *(uint8_t*)0x7fff001fedab = t315;
    *(uint8_t*)0x7fff001fedaa = t316;
    *(uint8_t*)0x7fff001feda9 = t317;
    *(uint64_t*)0x7fff001feda8 = v4669;

    // 0x1408b9037: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4733;

    // 0x1408b9045: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t318;
    *(uint8_t*)0x7fff001fed7e = t319;
    *(uint8_t*)0x7fff001fed7d = t320;
    *(uint8_t*)0x7fff001fed7c = t321;
    *(uint8_t*)0x7fff001fed7b = t322;
    *(uint8_t*)0x7fff001fed7a = t323;
    *(uint8_t*)0x7fff001fed79 = t324;
    *(uint64_t*)0x7fff001fed78 = v4762;

    // 0x1408b912e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5030;

    // 0x1408b917d: cmp r10, rcx
    *(bytes<0>*)<sym> = t325;

    // 0x1408b91b5: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5186;

    // 0x1408b91c3: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t326;
    *(uint8_t*)0x7fff001fed8e = t327;
    *(uint8_t*)0x7fff001fed8d = t328;
    *(uint8_t*)0x7fff001fed8c = t329;
    *(uint8_t*)0x7fff001fed8b = t330;
    *(uint8_t*)0x7fff001fed8a = t331;
    *(uint8_t*)0x7fff001fed89 = t332;
    *(uint64_t*)0x7fff001fed88 = v5217;

    // 0x1408b92a5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5481;

    // 0x1408b92f2: cmp r15, rax
    *(bytes<0>*)<sym> = t333;

    // 0x1408b932b: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t334;
    *(uint8_t*)0x7fff001feda6 = t335;
    *(uint8_t*)0x7fff001feda5 = t336;
    *(uint8_t*)0x7fff001feda4 = t337;
    *(uint8_t*)0x7fff001feda3 = t338;
    *(uint8_t*)0x7fff001feda2 = t339;
    *(uint8_t*)0x7fff001feda1 = t340;
    *(uint64_t*)0x7fff001feda0 = v5649;

    // 0x1408b9369: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x18;
    *(uint8_t*)0x7fff001fee1e = 0x36;
    *(uint8_t*)0x7fff001fee1d = 0xa0;
    *(uint8_t*)0x7fff001fee1c = 0xb0;
    *(uint8_t*)0x7fff001fee1b = 0x42;
    *(uint8_t*)0x7fff001fee1a = 0xd2;
    *(uint8_t*)0x7fff001fee19 = 0x26;
    *(uint64_t*)0x7fff001fee18 = v5741;

    // 0x1408b93aa: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x400;

    // 0x1408b93b1: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408b93eb: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1408b93f2: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1408b940c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xfff40000;

    // 0x1408b9429: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x2e;
    *(uint8_t*)0x7fff001ff00e = 0xd8;
    *(uint8_t*)0x7fff001ff00d = 0x22;
    *(uint8_t*)0x7fff001ff00c = 0xd5;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x33;
    *(uint64_t*)0x7fff001ff008 = v6028;

    // 0x1408b9471: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6131;

    // 0x1408b94cd: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5631;

    // 0x1408b952c: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x18;
    *(uint8_t*)0x7fff001fee46 = 0x36;
    *(uint8_t*)0x7fff001fee45 = 0xa0;
    *(uint8_t*)0x7fff001fee44 = 0xb0;
    *(uint8_t*)0x7fff001fee43 = 0x42;
    *(uint8_t*)0x7fff001fee42 = 0xd2;
    *(uint8_t*)0x7fff001fee41 = 0x26;
    *(uint64_t*)0x7fff001fee40 = v6343;

    // 0x1408b9530: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v6273;

    // 0x1408b953d: movzx edx, bl
    *(bytes<0>*)<sym> = t341;
    *(bytes<0>*)<sym> = t342;

    // 0x1408b9587: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t343;
    *(uint8_t*)0x7fff001fee76 = t344;
    *(uint8_t*)0x7fff001fee75 = t345;
    *(uint8_t*)0x7fff001fee74 = t346;
    *(uint8_t*)0x7fff001fee73 = t347;
    *(uint8_t*)0x7fff001fee72 = t348;
    *(uint8_t*)0x7fff001fee71 = t349;
    *(uint64_t*)0x7fff001fee70 = v6466;

    // 0x1408b9614: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t350;
    *(uint8_t*)0x7fff001fee96 = t351;
    *(uint8_t*)0x7fff001fee95 = t352;
    *(uint8_t*)0x7fff001fee94 = t353;
    *(uint8_t*)0x7fff001fee93 = t354;
    *(uint8_t*)0x7fff001fee92 = t355;
    *(uint8_t*)0x7fff001fee91 = t356;
    *(uint64_t*)0x7fff001fee90 = v6620;

    // 0x1408b961f: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t357;
    *(uint8_t*)0x7fff001fef2e = t358;
    *(uint8_t*)0x7fff001fef2d = t359;
    *(uint8_t*)0x7fff001fef2c = t360;
    *(uint8_t*)0x7fff001fef2b = t361;
    *(uint8_t*)0x7fff001fef2a = t362;
    *(uint8_t*)0x7fff001fef29 = t363;
    *(uint64_t*)0x7fff001fef28 = v6647;

    // 0x1408b968f: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x2e;
    *(uint8_t*)0x7fff001fef36 = 0xd8;
    *(uint8_t*)0x7fff001fef35 = 0x22;
    *(uint8_t*)0x7fff001fef34 = 0xd5;
    *(uint8_t*)0x7fff001fef33 = 0xd1;
    *(uint8_t*)0x7fff001fef32 = 0xcf;
    *(uint8_t*)0x7fff001fef31 = 0x33;
    *(uint64_t*)0x7fff001fef30 = v6761;

    // 0x1408b9776: cmp r15, r12
    *(bytes<0>*)<sym> = 0x400;

    // 0x1408b977f: cmp r15, r9
    *(bytes<0>*)<sym> = 0x800;

    // 0x1408b9785: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t364;
    *(uint8_t*)0x7fff001fef96 = t365;
    *(uint8_t*)0x7fff001fef95 = t366;
    *(uint8_t*)0x7fff001fef94 = t367;
    *(uint8_t*)0x7fff001fef93 = t368;
    *(uint8_t*)0x7fff001fef92 = t369;
    *(uint8_t*)0x7fff001fef91 = t370;
    *(uint64_t*)0x7fff001fef90 = v6804;

    // 0x1408b97e9: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v7202;

    // 0x1408b9883: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf9;
    *(uint8_t*)0x7fff001fefde = 0xc0;
    *(uint8_t*)0x7fff001fefdd = 0xa9;
    *(uint8_t*)0x7fff001fefdc = 0x95;
    *(uint8_t*)0x7fff001fefdb = 0xed;
    *(uint8_t*)0x7fff001fefda = 0x9f;
    *(uint8_t*)0x7fff001fefd9 = 0xc2;
    *(uint64_t*)0x7fff001fefd8 = v7364;

    // 0x1408b98b7: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x39;
    *(uint8_t*)0x7fff001fefe1 = 0xa2;
    *(uint64_t*)0x7fff001fefe0 = v7417;

    // 0x1403a03c4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x3;
    *(uint64_t*)0x7fff001fee38 = 0x1403a03c9;

    // 0x1403a03d1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x3;
    *(uint64_t*)0x7fff001feff8 = 0x1403a03d5;

    // 0x2ed822d5d1cf4a58: add byte ptr [rax], al
    *(uint8_t*)0x2ed822d5d1cf330c = 0xd4;
```
