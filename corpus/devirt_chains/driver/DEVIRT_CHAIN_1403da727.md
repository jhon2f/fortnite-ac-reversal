# Devirtualized pseudocode — chain driver_1403da727

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403da727` |
| seed | `0x9ea818839e339be0` |
| insns_emulated | `946` |
| expected_insns | `761` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 849 |
| raw mem_writes | 1110 |
| stmts after lifting | 1959 |
| constant-only writes before fold | 1210 |
| constant-only writes after fold  | 1210 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 677 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xdbecd962095c2940
   r13 = 0x293dee01e472eac0
   rsp = 0x7fff001fef00
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2996 + v2807)
    t2 = (v3014 - v2853)
    t3 = (v3057 + v3049)
    t4 = (v3644 - v3646)
    t5 = (v3637 + v3648)
    t6 = (v3664 + v3656)
    t7 = (v4049 + v3648)
    t8 = (v4064 + v4056)
    t9 = (v4085 + v3883)
   t10 = (v4097 + v3883)
   t11 = (v4113 ^ v4109)
   t12 = (v4115 * v4109)
   t13 = (v4126 >> 0x3c)
   t14 = (v4135 >> 0x20)
   t15 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t16 = (v4144 ^ v4122)
   t17 = (v4162 ^ v4160)
   t18 = (v4166 * v4160)
   t19 = (v4177 >> 0x3c)
   t20 = (v4186 >> 0x20)
   t21 = (v4188 >> (zext<64>(extract<7:0>(v4179)) & 0x3f))
   t22 = (v4158 * v4109)
   t23 = (v4195 ^ v4173)
   t24 = (v4206 * v4160)
   t25 = (v4219 ^ v4217)
   t26 = (v4221 * v4217)
   t27 = (v4232 >> 0x3c)
   t28 = (v4241 >> 0x20)
   t29 = (v4243 >> (zext<64>(extract<7:0>(v4234)) & 0x3f))
   t30 = (v4250 ^ v4228)
   t31 = (v4257 * v4217)
   t32 = (v4264 ^ v4213)
   t33 = (v4275 ^ v4268)
   t34 = (v4286 ^ v4284)
   t35 = (v4301 * v4284)
   t36 = (v4312 >> 0x3c)
   t37 = (v4321 >> 0x20)
   t38 = (v4323 >> (zext<64>(extract<7:0>(v4314)) & 0x3f))
   t39 = (v4330 ^ v4308)
   t40 = (v4337 * v4284)
   t41 = (v4344 ^ v4213)
   t42 = (v4355 ^ v4348)
   t43 = (v4202 ^ v4213)
   t44 = (v4430 + v4412)
   t45 = (v4357 | v4277)
   t46 = concat(0x0, ((v4452 == 1) ? 0x1 : 0x0))
   t47 = (v4288 ^ v4456)
   t48 = (v4458 * v4456)
   t49 = (v4469 >> 0x3c)
   t50 = (v4478 >> 0x20)
   t51 = (v4480 >> (zext<64>(extract<7:0>(v4471)) & 0x3f))
   t52 = (v4487 ^ v4465)
   t53 = (v4494 * v4456)
   t54 = (v4501 ^ v4213)
   t55 = concat(0x0, ((v4520 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4526)
   t57 = (v4432 * v4527)
   t58 = (v4549 - v4545)
   t59 = (v4586 ^ v4582)
   t60 = (v4588 * v4582)
   t61 = (v4599 >> 0x3c)
   t62 = (v4608 >> 0x20)
   t63 = (v4610 >> (zext<64>(extract<7:0>(v4601)) & 0x3f))
   t64 = (v4626 ^ v4624)
   t65 = (v4628 * v4624)
   t66 = (v4639 >> 0x3c)
   t67 = (v4648 >> 0x20)
   t68 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t69 = (v4617 ^ v4595)
   t70 = (v4664 * v4582)
   t71 = (v4657 ^ v4635)
   t72 = (v4675 * v4624)
   t73 = (v4682 ^ v4671)
   t74 = (v4693 ^ v4686)
   t75 = (v4704 ^ v4702)
   t76 = (v4706 * v4702)
   t77 = (v4717 >> 0x3c)
   t78 = (v4726 >> 0x20)
   t79 = (v4728 >> (zext<64>(extract<7:0>(v4719)) & 0x3f))
   t80 = (v4735 ^ v4713)
   t81 = (v4742 * v4702)
   t82 = (v4749 ^ v4671)
   t83 = (v4760 ^ v4753)
   t84 = (v4793 - v4795)
   t85 = (v4762 | v4695)
   t86 = concat(0x0, ((v4814 == 1) ? 0x1 : 0x0))
   t87 = (v4826 ^ v4824)
   t88 = (v4828 * v4824)
   t89 = (v4839 >> 0x3c)
   t90 = (v4848 >> 0x20)
   t91 = (v4850 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
   t92 = (v4857 ^ v4835)
   t93 = (v4871 * v4824)
   t94 = (v4878 ^ v4671)
   t95 = concat(0x0, ((v4906 == 1) ? 0x1 : 0x0))
   t96 = (v4584 ^ v4934)
   t97 = (v4936 * v4934)
   t98 = (v4947 >> 0x3c)
   t99 = (v4956 >> 0x20)
  t100 = (v4958 >> (zext<64>(extract<7:0>(v4949)) & 0x3f))
  t101 = (v4965 ^ v4943)
  t102 = (v4972 * v4934)
  t103 = (v4979 ^ v4671)
  t104 = (v4983 - v4795)
  t105 = (v5046 + v4998)
  t106 = (v5123 - v5115)
  t107 = (v5161 - v5113)
  t108 = (v5199 ^ v5195)
  t109 = (v5201 * v5195)
  t110 = (v5212 >> 0x3c)
  t111 = (v5221 >> 0x20)
  t112 = (v5223 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
  t113 = (v5237 + v5187)
  t114 = (v5230 ^ v5208)
  t115 = (v5247 * v5195)
  t116 = (v5260 ^ v5258)
  t117 = (v5262 * v5258)
  t118 = (v5273 >> 0x3c)
  t119 = (v5282 >> 0x20)
  t120 = (v5284 >> (zext<64>(extract<7:0>(v5275)) & 0x3f))
  t121 = (v5291 ^ v5269)
  t122 = (v5298 * v5258)
  t123 = (v5305 ^ v5254)
  t124 = concat(0x0, ((v5355 == 1) ? 0x1 : 0x0))
  t125 = (v5361 ^ v5359)
  t126 = (v5363 * v5359)
  t127 = (v5374 >> 0x3c)
  t128 = (v5383 >> 0x20)
  t129 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
  t130 = (v5392 ^ v5370)
  t131 = (v5406 * v5359)
  t132 = (v5413 ^ v5254)
  t133 = concat(0x0, ((v5439 == 1) ? 0x1 : 0x0))
  t134 = (v5445 ^ v5443)
  t135 = (v5447 * v5443)
  t136 = (v5458 >> 0x3c)
  t137 = (v5467 >> 0x20)
  t138 = (v5469 >> (zext<64>(extract<7:0>(v5460)) & 0x3f))
  t139 = (v5476 ^ v5454)
  t140 = (v5483 * v5443)
  t141 = (v5490 ^ v5254)
  t142 = concat(0x0, ((v5509 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v5515)
  t144 = (v5532 ^ v5530)
  t145 = (v5534 * v5530)
  t146 = (v5545 >> 0x3c)
  t147 = (v5554 >> 0x20)
  t148 = (v5556 >> (zext<64>(extract<7:0>(v5547)) & 0x3f))
  t149 = (v5563 ^ v5541)
  t150 = (v5570 * v5530)
  t151 = (v5577 ^ v5254)
  t152 = (v5621 + v5581)
  t153 = (v5581 - v4563)
  t154 = (v5700 + v5692)
  t155 = (v5115 + v5590)
  t156 = (v5734 + v5726)
  t157 = (v5787 - v5780)
  t158 = (v5797 + v5789)
  t159 = (v5821 * v4527)
  t160 = (v5827 + v5823)
  t161 = (v5862 + v5854)
  t162 = (v5897 + v5889)
  t163 = (v5932 + v5924)
  t164 = (v5967 + v5959)
  t165 = (v6257 + v6249)
  t166 = (v6280 * v4527)
  t167 = (v6282 + v6286)
  t168 = (v6383 + v6375)
  t169 = (v6209 + v4412)
  t170 = (v6476 + v6468)
  t171 = (v6538 + v6530)
  t172 = (v6540 + v5759)
  t173 = extract<63:56>(v2048)
  t174 = extract<55:48>(v2048)
  t175 = extract<47:40>(v2048)
  t176 = extract<39:32>(v2048)
  t177 = extract<31:24>(v2048)
  t178 = extract<23:16>(v2048)
  t179 = extract<15:8>(v2048)
  t180 = extract<63:56>(v2050)
  t181 = extract<55:48>(v2050)
  t182 = extract<47:40>(v2050)
  t183 = extract<39:32>(v2050)
  t184 = extract<31:24>(v2050)
  t185 = extract<23:16>(v2050)
  t186 = extract<15:8>(v2050)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2058)
  t195 = extract<55:48>(v2058)
  t196 = extract<47:40>(v2058)
  t197 = extract<39:32>(v2058)
  t198 = extract<31:24>(v2058)
  t199 = extract<23:16>(v2058)
  t200 = extract<15:8>(v2058)
  t201 = extract<63:56>(v2056)
  t202 = extract<55:48>(v2056)
  t203 = extract<47:40>(v2056)
  t204 = extract<39:32>(v2056)
  t205 = extract<31:24>(v2056)
  t206 = extract<23:16>(v2056)
  t207 = extract<15:8>(v2056)
  t208 = extract<63:56>(v2051)
  t209 = extract<55:48>(v2051)
  t210 = extract<47:40>(v2051)
  t211 = extract<39:32>(v2051)
  t212 = extract<31:24>(v2051)
  t213 = extract<23:16>(v2051)
  t214 = extract<15:8>(v2051)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2055)
  t223 = extract<55:48>(v2055)
  t224 = extract<47:40>(v2055)
  t225 = extract<39:32>(v2055)
  t226 = extract<31:24>(v2055)
  t227 = extract<23:16>(v2055)
  t228 = extract<15:8>(v2055)
  t229 = extract<63:56>(v2057)
  t230 = extract<55:48>(v2057)
  t231 = extract<47:40>(v2057)
  t232 = extract<39:32>(v2057)
  t233 = extract<31:24>(v2057)
  t234 = extract<23:16>(v2057)
  t235 = extract<15:8>(v2057)
  t236 = extract<63:56>(v2403)
  t237 = extract<55:48>(v2403)
  t238 = extract<47:40>(v2403)
  t239 = extract<39:32>(v2403)
  t240 = extract<31:24>(v2403)
  t241 = extract<23:16>(v2403)
  t242 = extract<15:8>(v2403)
  t243 = extract<63:56>(v2059)
  t244 = extract<55:48>(v2059)
  t245 = extract<47:40>(v2059)
  t246 = extract<39:32>(v2059)
  t247 = extract<31:24>(v2059)
  t248 = extract<23:16>(v2059)
  t249 = extract<15:8>(v2059)
  t250 = extract<63:56>(v2049)
  t251 = extract<55:48>(v2049)
  t252 = extract<47:40>(v2049)
  t253 = extract<39:32>(v2049)
  t254 = extract<31:24>(v2049)
  t255 = extract<23:16>(v2049)
  t256 = extract<15:8>(v2049)
  t257 = extract<63:56>(v2807)
  t258 = extract<55:48>(v2807)
  t259 = extract<47:40>(v2807)
  t260 = extract<39:32>(v2807)
  t261 = extract<31:24>(v2807)
  t262 = extract<23:16>(v2807)
  t263 = extract<15:8>(v2807)
  t264 = extract<63:56>(v3014)
  t265 = extract<55:48>(v3014)
  t266 = extract<47:40>(v3014)
  t267 = extract<39:32>(v3014)
  t268 = extract<31:24>(v3014)
  t269 = extract<23:16>(v3014)
  t270 = extract<15:8>(v3014)
  t271 = extract<63:56>(v3962)
  t272 = extract<55:48>(v3962)
  t273 = extract<47:40>(v3962)
  t274 = extract<39:32>(v3962)
  t275 = extract<31:24>(v3962)
  t276 = extract<23:16>(v3962)
  t277 = extract<15:8>(v3962)
  t278 = extract<63:56>(v3977)
  t279 = extract<55:48>(v3977)
  t280 = extract<47:40>(v3977)
  t281 = extract<39:32>(v3977)
  t282 = extract<31:24>(v3977)
  t283 = extract<23:16>(v3977)
  t284 = extract<15:8>(v3977)
  t285 = extract<63:56>(v4164)
  t286 = extract<55:48>(v4164)
  t287 = extract<47:40>(v4164)
  t288 = extract<39:32>(v4164)
  t289 = extract<31:24>(v4164)
  t290 = extract<23:16>(v4164)
  t291 = extract<15:8>(v4164)
  t292 = extract<63:56>(v4412)
  t293 = extract<55:48>(v4412)
  t294 = extract<47:40>(v4412)
  t295 = extract<39:32>(v4412)
  t296 = extract<31:24>(v4412)
  t297 = extract<23:16>(v4412)
  t298 = extract<15:8>(v4412)
  t299 = (v4505 - v4512)
  t300 = (extract<31:0>(v4524) & extract<31:0>(v4454))
  t301 = extract<63:56>(v4527)
  t302 = extract<55:48>(v4527)
  t303 = extract<47:40>(v4527)
  t304 = extract<39:32>(v4527)
  t305 = extract<31:24>(v4526)
  t306 = extract<23:16>(v4526)
  t307 = extract<15:8>(v4526)
  t308 = extract<63:56>(v4563)
  t309 = extract<55:48>(v4563)
  t310 = extract<47:40>(v4563)
  t311 = extract<39:32>(v4563)
  t312 = extract<31:24>(v4563)
  t313 = extract<23:16>(v4563)
  t314 = extract<15:8>(v4563)
  t315 = (v4891 - v4898)
  t316 = (v5333 - v5340)
  t317 = (v5417 - v5424)
  t318 = (v5494 - v5501)
  t319 = (extract<31:0>(v5513) & extract<31:0>(v5441))
  t320 = extract<63:56>(v5639)
  t321 = extract<55:48>(v5639)
  t322 = extract<47:40>(v5639)
  t323 = extract<39:32>(v5639)
  t324 = extract<31:24>(v5639)
  t325 = extract<23:16>(v5639)
  t326 = extract<15:8>(v5639)
  t327 = extract<63:56>(v5759)
  t328 = extract<55:48>(v5759)
  t329 = extract<47:40>(v5759)
  t330 = extract<39:32>(v5759)
  t331 = extract<31:24>(v5759)
  t332 = extract<23:16>(v5759)
  t333 = extract<15:8>(v5759)
  t334 = extract<63:56>(v6046)
  t335 = extract<55:48>(v6046)
  t336 = extract<47:40>(v6046)
  t337 = extract<39:32>(v6046)
  t338 = extract<31:24>(v6046)
  t339 = extract<23:16>(v6046)
  t340 = extract<15:8>(v6046)
  t341 = extract<63:56>(v6188)
  t342 = extract<55:48>(v6188)
  t343 = extract<47:40>(v6188)
  t344 = extract<39:32>(v6188)
  t345 = extract<31:24>(v6188)
  t346 = extract<23:16>(v6188)
  t347 = extract<15:8>(v6188)
  t348 = extract<63:56>(v6449)
  t349 = extract<55:48>(v6449)
  t350 = extract<47:40>(v6449)
  t351 = extract<39:32>(v6449)
  t352 = extract<31:24>(v6449)
  t353 = extract<23:16>(v6449)
  t354 = extract<15:8>(v6449)
  t355 = extract<63:56>(v6618)
  t356 = extract<55:48>(v6618)
  t357 = extract<47:40>(v6618)
  t358 = extract<39:32>(v6618)
  t359 = extract<31:24>(v6618)
  t360 = extract<23:16>(v6618)
  t361 = extract<15:8>(v6618)
  t362 = extract<63:56>(v6594)
  t363 = extract<55:48>(v6594)
  t364 = extract<47:40>(v6594)
  t365 = extract<39:32>(v6594)
  t366 = extract<31:24>(v6594)
  t367 = extract<23:16>(v6594)
  t368 = extract<15:8>(v6594)
  t369 = extract<63:56>(v6616)
  t370 = extract<55:48>(v6616)
  t371 = extract<47:40>(v6616)
  t372 = extract<39:32>(v6616)
  t373 = extract<31:24>(v6616)
  t374 = extract<23:16>(v6616)
  t375 = extract<15:8>(v6616)
  t376 = extract<63:56>(v6602)
  t377 = extract<55:48>(v6602)
  t378 = extract<47:40>(v6602)
  t379 = extract<39:32>(v6602)
  t380 = extract<31:24>(v6602)
  t381 = extract<23:16>(v6602)
  t382 = extract<15:8>(v6602)
  t383 = extract<63:56>(v6634)
  t384 = extract<55:48>(v6634)
  t385 = extract<47:40>(v6634)
  t386 = extract<39:32>(v6634)
  t387 = extract<31:24>(v6634)
  t388 = extract<23:16>(v6634)
  t389 = extract<15:8>(v6634)
  t390 = extract<63:56>(v6624)
  t391 = extract<55:48>(v6624)
  t392 = extract<47:40>(v6624)
  t393 = extract<39:32>(v6624)
  t394 = extract<31:24>(v6624)
  t395 = extract<23:16>(v6624)
  t396 = extract<15:8>(v6624)
  t397 = extract<63:56>(v6632)
  t398 = extract<55:48>(v6632)
  t399 = extract<47:40>(v6632)
  t400 = extract<39:32>(v6632)
  t401 = extract<31:24>(v6632)
  t402 = extract<23:16>(v6632)
  t403 = extract<15:8>(v6632)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400777fa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dcc6f3: mov rbp, rsp
    rbp = v2770;

    // 0x141dcc6fd: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141dcc709: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141dcc711: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x141dcc71d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141dcc737: mov rsi, rcx
    rsi = v2833;

    // 0x141dcc78e: sub rdx, r10
    rdx = v2932;

    // 0x141dcc7b5: mov r9, rsi
    r9 = v2979;

    // 0x141dcc7cd: add rdx, r11
    rdx = t1;

    // 0x141dcc7d7: sub rdx, rax
    rdx = t2;

    // 0x141dcc7da: sub rdx, r10
    rdx = v3033;

    // 0x141dcc7dd: sub rdx, rcx
    rdx = v3041;

    // 0x141dcc7ea: add rsi, rdx
    rsi = t3;

    // 0x141dcc7ed: add r10, rax
    r10 = v2853;

    // 0x141dcc7f4: add r10, rcx
    r10 = v3067;

    // 0x141dcc7f7: add r10, rsi
    r10 = v3079;

    // 0x141dcc80d: mov r9, rdi
    r9 = v2805;

    // 0x141dcc840: mov rcx, r9
    rcx = v3106;

    // 0x141dcc8a5: mov rax, r9
    rax = v3106;

    // 0x141dcc941: add rdx, r9
    rdx = v3559;

    // 0x141dcc944: sub rdx, rcx
    rdx = v3587;

    // 0x141dcc947: add rcx, r13
    rcx = v3549;

    // 0x141dcc95c: add r11, rdx
    r11 = v3613;

    // 0x141dcc969: mov r12, qword ptr [rbp - 0x50]
    r12 = v2820;

    // 0x141dcc970: mov r13, qword ptr [rbp - 0x10]
    r13 = v2807;

    // 0x141dcc97b: sub r13, r15
    r13 = t4;

    // 0x141dcc97e: add rax, r13
    rax = t5;

    // 0x141dcc98b: add r8, rax
    r8 = t6;

    // 0x141dcc998: mov rsi, r9
    rsi = v3106;

    // 0x141dcc99b: mov rbx, r9
    rbx = v3106;

    // 0x141dcc99e: xor rsi, rax
    rsi = v3674;

    // 0x141dcc9a5: mov rcx, rsi
    rcx = v3687;

    // 0x141dcc9ac: mov rdx, rsi
    rdx = v3687;

    // 0x141dcc9c3: xor r9, rdi
    r9 = v3723;

    // 0x141dcc9ca: mov rcx, r9
    rcx = v3732;

    // 0x141dcc9d1: mov rsi, r9
    rsi = v3732;

    // 0x141dcc9f3: mov rdi, rbx
    rdi = v3678;

    // 0x141dcc9fd: xor rdi, rax
    rdi = v3783;

    // 0x141dcca04: mov rcx, rdi
    rcx = v3805;

    // 0x141dcca0b: mov r9, rdi
    r9 = v3805;

    // 0x141dcca46: or rax, rcx
    rax = v3836;

    // 0x141dcca57: mov r9, rbx
    r9 = v3678;

    // 0x141dcca5a: xor r9, rdi
    r9 = v3907;

    // 0x141dcca61: mov rcx, r9
    rcx = v3918;

    // 0x141dcca68: mov rbx, r9
    rbx = v3918;

    // 0x141dcca72: mov rax, qword ptr [rbp - 0x80]
    rax = v2673;

    // 0x141dcca76: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141dcca7d: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141dcca85: mov r14, qword ptr [rax + 0x88]
    r14 = v2058;

    // 0x141dcca8c: mov rax, qword ptr [rax + 0x150]
    rax = v2403;

    // 0x141dccad0: add rcx, r13
    rcx = t7;

    // 0x141dccadd: add rsi, rcx
    rsi = t8;

    // 0x141dccae4: imul r8, rax
    r8 = v3666;

    // 0x141dccae8: add r8, r15
    r8 = t9;

    // 0x141dccaeb: imul rsi, rax
    rsi = v4066;

    // 0x141dccaef: add rsi, r15
    rsi = t10;

    // 0x141dccafc: mov r11, r14
    r11 = v3975;

    // 0x141dccaff: mov r9, r14
    r9 = v3975;

    // 0x141dccb02: xor r9, rdi
    r9 = t11;

    // 0x141dccb05: imul r9, rdi
    r9 = t12;

    // 0x141dccb09: mov rcx, r9
    rcx = v4122;

    // 0x141dccb0c: shr rcx, 0x3c
    rcx = t13;

    // 0x141dccb10: mov rax, r9
    rax = v4122;

    // 0x141dccb13: shr rax, 0x20
    rax = t14;

    // 0x141dccb17: shr rax, cl
    rax = t15;

    // 0x141dccb1a: xor rax, r9
    rax = t16;

    // 0x141dccb1d: mov r14, rax
    r14 = v4151;

    // 0x141dccb2a: mov r10, r11
    r10 = v4111;

    // 0x141dccb2d: mov rax, r11
    rax = v4111;

    // 0x141dccb30: xor r10, r9
    r10 = t17;

    // 0x141dccb33: imul r10, r9
    r10 = t18;

    // 0x141dccb37: mov rcx, r10
    rcx = v4173;

    // 0x141dccb3a: shr rcx, 0x3c
    rcx = t19;

    // 0x141dccb3e: mov r11, r10
    r11 = v4173;

    // 0x141dccb41: shr r11, 0x20
    r11 = t20;

    // 0x141dccb45: shr r11, cl
    r11 = t21;

    // 0x141dccb48: imul r14, rdi
    r14 = t22;

    // 0x141dccb4c: xor r11, r10
    r11 = t23;

    // 0x141dccb4f: imul r11, r9
    r11 = t24;

    // 0x141dccb5d: mov r9, rax
    r9 = v4164;

    // 0x141dccb60: xor r9, rdi
    r9 = t25;

    // 0x141dccb63: imul r9, rdi
    r9 = t26;

    // 0x141dccb67: mov rcx, r9
    rcx = v4228;

    // 0x141dccb6a: shr rcx, 0x3c
    rcx = t27;

    // 0x141dccb6e: mov r10, r9
    r10 = v4228;

    // 0x141dccb71: shr r10, 0x20
    r10 = t28;

    // 0x141dccb75: shr r10, cl
    r10 = t29;

    // 0x141dccb78: xor r10, r9
    r10 = t30;

    // 0x141dccb7b: imul r10, rdi
    r10 = t31;

    // 0x141dccb7f: xor r10, r11
    r10 = t32;

    // 0x141dccb8c: xor rbx, r10
    rbx = t33;

    // 0x141dccb99: mov r9, rax
    r9 = v4164;

    // 0x141dccb9c: mov r15, rax
    r15 = v4164;

    // 0x141dccba3: xor r9, rdi
    r9 = t34;

    // 0x141dccba6: imul r9, rdi
    r9 = t35;

    // 0x141dccbaa: mov rcx, r9
    rcx = v4308;

    // 0x141dccbad: shr rcx, 0x3c
    rcx = t36;

    // 0x141dccbb1: mov r10, r9
    r10 = v4308;

    // 0x141dccbb4: shr r10, 0x20
    r10 = t37;

    // 0x141dccbb8: shr r10, cl
    r10 = t38;

    // 0x141dccbbb: xor r10, r9
    r10 = t39;

    // 0x141dccbbe: imul r10, rdi
    r10 = t40;

    // 0x141dccbc2: xor r10, r11
    r10 = t41;

    // 0x141dccbcf: xor rcx, r10
    rcx = t42;

    // 0x141dccbd2: mov rdi, qword ptr [rbp - 8]
    rdi = v2979;

    // 0x141dccbda: mov rax, r12
    rax = v3635;

    // 0x141dccbee: mov rdx, r12
    rdx = v3635;

    // 0x141dccbfd: xor r14, r11
    r14 = t43;

    // 0x141dccc11: add r9, r14
    r9 = t44;

    // 0x141dccc17: or rcx, rbx
    rcx = t45;

    // 0x141dccc1a: sete r14b
    r14 = t46;

    // 0x141dccc28: xor r15, rbx
    r15 = t47;

    // 0x141dccc2b: imul r15, rbx
    r15 = t48;

    // 0x141dccc2f: mov rcx, r15
    rcx = v4465;

    // 0x141dccc32: shr rcx, 0x3c
    rcx = t49;

    // 0x141dccc36: mov r12, r15
    r12 = v4465;

    // 0x141dccc39: shr r12, 0x20
    r12 = t50;

    // 0x141dccc3d: shr r12, cl
    r12 = t51;

    // 0x141dccc40: xor r12, r15
    r12 = t52;

    // 0x141dccc43: imul r12, rbx
    r12 = t53;

    // 0x141dccc47: xor r12, r11
    r12 = t54;

    // 0x141dccc5c: sete al
    rax = t55;

    // 0x141dccc5f: and eax, r14d
    rax = t56;

    // 0x141dccc66: imul r9, rax
    r9 = t57;

    // 0x141dccc74: sub rax, r9
    rax = t58;

    // 0x141dccc7f: add rax, r9
    rax = v4545;

    // 0x141dccc90: mov rax, qword ptr [rbp - 0x68]
    rax = v3977;

    // 0x141dccc94: mov rbx, rax
    rbx = v4584;

    // 0x141dccc97: xor rbx, r9
    rbx = t59;

    // 0x141dccc9a: imul rbx, r9
    rbx = t60;

    // 0x141dccc9e: mov rcx, rbx
    rcx = v4595;

    // 0x141dccca1: shr rcx, 0x3c
    rcx = t61;

    // 0x141dccca5: mov r11, rbx
    r11 = v4595;

    // 0x141dccca8: shr r11, 0x20
    r11 = t62;

    // 0x141dcccac: shr r11, cl
    r11 = t63;

    // 0x141dcccb9: mov r12, rax
    r12 = v4584;

    // 0x141dcccbc: xor r12, r15
    r12 = t64;

    // 0x141dcccbf: imul r12, r15
    r12 = t65;

    // 0x141dcccc3: mov rcx, r12
    rcx = v4635;

    // 0x141dcccc6: shr rcx, 0x3c
    rcx = t66;

    // 0x141dcccca: mov r13, r12
    r13 = v4635;

    // 0x141dccccd: shr r13, 0x20
    r13 = t67;

    // 0x141dcccd1: shr r13, cl
    r13 = t68;

    // 0x141dcccd4: xor r11, rbx
    r11 = t69;

    // 0x141dcccd7: imul r11, r9
    r11 = t70;

    // 0x141dcccdb: xor r13, r12
    r13 = t71;

    // 0x141dcccde: imul r13, r15
    r13 = t72;

    // 0x141dccce2: xor r13, r11
    r13 = t73;

    // 0x141dcccef: xor r9, r13
    r9 = t74;

    // 0x141dcccfc: mov r15, rax
    r15 = v4584;

    // 0x141dcccff: xor r15, rbx
    r15 = t75;

    // 0x141dccd02: imul r15, rbx
    r15 = t76;

    // 0x141dccd06: mov rcx, r15
    rcx = v4713;

    // 0x141dccd09: shr rcx, 0x3c
    rcx = t77;

    // 0x141dccd0d: mov r12, r15
    r12 = v4713;

    // 0x141dccd10: shr r12, 0x20
    r12 = t78;

    // 0x141dccd14: shr r12, cl
    r12 = t79;

    // 0x141dccd17: xor r12, r15
    r12 = t80;

    // 0x141dccd1a: imul r12, rbx
    r12 = t81;

    // 0x141dccd1e: xor r12, r11
    r12 = t82;

    // 0x141dccd2b: xor rcx, r12
    rcx = t83;

    // 0x141dccd2e: mov r15, rdx
    r15 = v4395;

    // 0x141dccd34: mov r14, qword ptr [rbp - 0x20]
    r14 = v2902;

    // 0x141dccd4c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4563;

    // 0x141dccd50: sub r12, rdx
    r12 = t84;

    // 0x141dccd57: or rcx, r9
    rcx = t85;

    // 0x141dccd62: sete bl
    rbx = t86;

    // 0x141dccd6f: mov r9, rax
    r9 = v4584;

    // 0x141dccd72: xor r9, r8
    r9 = t87;

    // 0x141dccd75: imul r9, r8
    r9 = t88;

    // 0x141dccd79: mov rcx, r9
    rcx = v4835;

    // 0x141dccd7c: shr rcx, 0x3c
    rcx = t89;

    // 0x141dccd80: mov r10, r9
    r10 = v4835;

    // 0x141dccd83: shr r10, 0x20
    r10 = t90;

    // 0x141dccd87: shr r10, cl
    r10 = t91;

    // 0x141dccd8e: xor r10, r9
    r10 = t92;

    // 0x141dccd91: imul r10, r8
    r10 = t93;

    // 0x141dccd95: mov rsi, r14
    rsi = v4773;

    // 0x141dccd9b: xor r10, r11
    r10 = t94;

    // 0x141dccdb0: sete dil
    rdi = t95;

    // 0x141dccdba: mov r9, rdi
    r9 = v4914;

    // 0x141dccdcb: xor rax, rdi
    rax = t96;

    // 0x141dccdce: imul rax, rdi
    rax = t97;

    // 0x141dccdd2: mov rcx, rax
    rcx = v4943;

    // 0x141dccdd5: shr rcx, 0x3c
    rcx = t98;

    // 0x141dccdd9: mov rsi, rax
    rsi = v4943;

    // 0x141dccddc: shr rsi, 0x20
    rsi = t99;

    // 0x141dccde0: shr rsi, cl
    rsi = t100;

    // 0x141dccde3: xor rsi, rax
    rsi = t101;

    // 0x141dccde6: imul rsi, rdi
    rsi = t102;

    // 0x141dccdea: xor rsi, r11
    rsi = t103;

    // 0x141dccded: sub rsi, rdx
    rsi = t104;

    // 0x141dccdf0: sub rsi, r12
    rsi = v4990;

    // 0x141dccdfd: mov r8, qword ptr [rbp - 0x88]
    r8 = v3678;

    // 0x141dcce04: xor r8, rdi
    r8 = v5006;

    // 0x141dcce0b: mov rcx, r8
    rcx = v5017;

    // 0x141dcce12: mov r11, r8
    r11 = v5017;

    // 0x141dcce26: add rbx, rsi
    rbx = t105;

    // 0x141dcce38: mov r8, qword ptr [rbp - 8]
    r8 = v2979;

    // 0x141dcce4e: mov rax, rdx
    rax = v4795;

    // 0x141dcce51: add r14, rdx
    r14 = v4795;

    // 0x141dcce5e: sub rsi, r14
    rsi = t106;

    // 0x141dcce73: mov rdx, r11
    rdx = v5067;

    // 0x141dcce76: sub rdx, rax
    rdx = t107;

    // 0x141dcce79: sub rdx, r12
    rdx = v5163;

    // 0x141dcce7c: sub rdx, rbx
    rdx = v5171;

    // 0x141dcce7f: sub rdx, rsi
    rdx = v5179;

    // 0x141dcce8c: mov r9, qword ptr [rbp - 0x30]
    r9 = v4164;

    // 0x141dcce90: mov r15, r9
    r15 = v5197;

    // 0x141dcce93: xor r15, rdi
    r15 = t108;

    // 0x141dcce96: imul r15, rdi
    r15 = t109;

    // 0x141dcce9a: mov rcx, r15
    rcx = v5208;

    // 0x141dcce9d: shr rcx, 0x3c
    rcx = t110;

    // 0x141dccea1: mov rsi, r15
    rsi = v5208;

    // 0x141dccea4: shr rsi, 0x20
    rsi = t111;

    // 0x141dccea8: shr rsi, cl
    rsi = t112;

    // 0x141dcceb5: add r12, rdx
    r12 = t113;

    // 0x141dcceb8: xor rsi, r15
    rsi = t114;

    // 0x141dccebb: imul rsi, rdi
    rsi = t115;

    // 0x141dccec9: mov rdi, r9
    rdi = v5197;

    // 0x141dccecc: xor rdi, rdx
    rdi = t116;

    // 0x141dccecf: imul rdi, rdx
    rdi = t117;

    // 0x141dcced3: mov rcx, rdi
    rcx = v5269;

    // 0x141dcced6: shr rcx, 0x3c
    rcx = t118;

    // 0x141dcceda: mov r15, rdi
    r15 = v5269;

    // 0x141dccedd: shr r15, 0x20
    r15 = t119;

    // 0x141dccee1: shr r15, cl
    r15 = t120;

    // 0x141dccee4: xor r15, rdi
    r15 = t121;

    // 0x141dccee7: imul r15, rdx
    r15 = t122;

    // 0x141dcceeb: mov rax, qword ptr [rbp - 0x10]
    rax = v4040;

    // 0x141dccefa: xor r15, rsi
    r15 = t123;

    // 0x141dccf0c: sete dl
    rdx = t124;

    // 0x141dccf19: mov r15, r9
    r15 = v5197;

    // 0x141dccf1c: xor r15, rdi
    r15 = t125;

    // 0x141dccf1f: imul r15, rdi
    r15 = t126;

    // 0x141dccf23: mov rcx, r15
    rcx = v5370;

    // 0x141dccf26: shr rcx, 0x3c
    rcx = t127;

    // 0x141dccf2a: mov r13, r15
    r13 = v5370;

    // 0x141dccf2d: shr r13, 0x20
    r13 = t128;

    // 0x141dccf31: shr r13, cl
    r13 = t129;

    // 0x141dccf37: xor r13, r15
    r13 = t130;

    // 0x141dccf3a: imul r13, rdi
    r13 = t131;

    // 0x141dccf3e: xor r13, rsi
    r13 = t132;

    // 0x141dccf50: sete dil
    rdi = t133;

    // 0x141dccf5e: mov rax, r9
    rax = v5197;

    // 0x141dccf61: xor rax, r15
    rax = t134;

    // 0x141dccf64: imul rax, r15
    rax = t135;

    // 0x141dccf68: mov rcx, rax
    rcx = v5454;

    // 0x141dccf6b: shr rcx, 0x3c
    rcx = t136;

    // 0x141dccf6f: mov r13, rax
    r13 = v5454;

    // 0x141dccf72: shr r13, 0x20
    r13 = t137;

    // 0x141dccf76: shr r13, cl
    r13 = t138;

    // 0x141dccf79: xor r13, rax
    r13 = t139;

    // 0x141dccf7c: imul r13, r15
    r13 = t140;

    // 0x141dccf80: xor r13, rsi
    r13 = t141;

    // 0x141dccf96: sete r13b
    r13 = t142;

    // 0x141dccf9a: and r13d, edi
    r13 = t143;

    // 0x141dccfaa: mov rdi, r9
    rdi = v5197;

    // 0x141dccfad: xor rdi, rax
    rdi = t144;

    // 0x141dccfb0: imul rdi, rax
    rdi = t145;

    // 0x141dccfb4: mov rcx, rdi
    rcx = v5541;

    // 0x141dccfb7: shr rcx, 0x3c
    rcx = t146;

    // 0x141dccfbb: mov rdx, rdi
    rdx = v5541;

    // 0x141dccfbe: shr rdx, 0x20
    rdx = t147;

    // 0x141dccfc2: shr rdx, cl
    rdx = t148;

    // 0x141dccfc5: xor rdx, rdi
    rdx = t149;

    // 0x141dccfc8: imul rdx, rax
    rdx = t150;

    // 0x141dccfcc: xor rdx, rsi
    rdx = t151;

    // 0x141dccfcf: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x141dccfd3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3949;

    // 0x141dccfe8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5133;

    // 0x141dccff4: sub rdi, rax
    rdi = v5592;

    // 0x141dcd004: add rdi, rdx
    rdi = t152;

    // 0x141dcd00e: sub rdx, qword ptr [rbp - 0x18]
    rdx = t153;

    // 0x141dcd012: sub rdx, qword ptr [rbp - 0x40]
    rdx = v5658;

    // 0x141dcd016: sub rdx, qword ptr [rbp - 0x28]
    rdx = v5666;

    // 0x141dcd01a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5146;

    // 0x141dcd021: sub rdx, rsi
    rdx = v5674;

    // 0x141dcd024: sub rdx, r12
    rdx = v5684;

    // 0x141dcd031: add rax, rdx
    rax = t154;

    // 0x141dcd034: add r14, rcx
    r14 = t155;

    // 0x141dcd037: add r14, rsi
    r14 = v5710;

    // 0x141dcd03a: add r14, r12
    r14 = v5718;

    // 0x141dcd047: add rcx, r14
    rcx = t156;

    // 0x141dcd055: add rcx, rax
    rcx = v5736;

    // 0x141dcd06a: mov rax, qword ptr [rbp - 0x48]
    rax = v3962;

    // 0x141dcd06e: sub rax, r14
    rax = t157;

    // 0x141dcd07b: add rdi, rax
    rdi = t158;

    // 0x141dcd081: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5311;

    // 0x141dcd093: imul r8, qword ptr [rbp - 0x70]
    r8 = t159;

    // 0x141dcd0a2: add rax, r8
    rax = t160;

    // 0x141dcd0a5: mov r11, qword ptr [rbp - 0x90]
    r11 = v2833;

    // 0x141dcd0b4: sub r8, rax
    r8 = v5823;

    // 0x141dcd0c1: add rax, r8
    rax = t161;

    // 0x141dcd0c4: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4775;

    // 0x141dcd0d3: sub r8, rax
    r8 = v5854;

    // 0x141dcd0e0: add rax, r8
    rax = t162;

    // 0x141dcd0e3: mov r12, qword ptr [rbp - 0x20]
    r12 = v4914;

    // 0x141dcd0ef: sub r8, rax
    r8 = v5889;

    // 0x141dcd0fc: add rsi, r8
    rsi = t163;

    // 0x141dcd0ff: mov rcx, rbx
    rcx = v5604;

    // 0x141dcd10a: sub r8, rsi
    r8 = v5924;

    // 0x141dcd117: add rbx, r8
    rbx = t164;

    // 0x141dcd11a: mov rsi, rdx
    rsi = v5815;

    // 0x141dcd121: or rsi, r13
    rsi = v5523;

    // 0x141dcd124: mov r13, r11
    r13 = v5837;

    // 0x141dcd127: or r13, rcx
    r13 = v5942;

    // 0x141dcd12a: or r13, r15
    r13 = v5872;

    // 0x141dcd12d: mov rdx, r15
    rdx = v5872;

    // 0x141dcd130: or r13, r12
    r13 = v5907;

    // 0x141dcd133: or r13, rsi
    r13 = v5983;

    // 0x141dcd147: add rdi, r13
    rdi = v6028;

    // 0x141dcd14a: mov r15, qword ptr [rbp - 0x80]
    r15 = v2673;

    // 0x141dcd14e: mov rax, qword ptr [rbp - 8]
    rax = v5759;

    // 0x141dcd163: mov r9, qword ptr [rbp - 0x78]
    r9 = v3949;

    // 0x141dcd179: or r14, rcx
    r14 = v6095;

    // 0x141dcd17c: mov r11, rcx
    r11 = v5942;

    // 0x141dcd17f: or r14, rdx
    r14 = v6097;

    // 0x141dcd182: or r14, r12
    r14 = v6106;

    // 0x141dcd185: or r14, rsi
    r14 = v6113;

    // 0x141dcd192: imul r13, r14
    r13 = v6127;

    // 0x141dcd1a3: mov rax, qword ptr [rbp - 0x88]
    rax = v3678;

    // 0x141dcd1b5: mov rcx, r15
    rcx = v6044;

    // 0x141dcd1d7: add r15, qword ptr [rbp - 0x68]
    r15 = v3977;

    // 0x141dcd1db: imul r15, r14
    r15 = v6176;

    // 0x141dcd1df: add r15, r13
    r15 = v6184;

    // 0x141dcd1f6: sub r9, rdi
    r9 = v6072;

    // 0x141dcd20a: add r12, rdi
    r12 = v6082;

    // 0x141dcd20d: mov rax, qword ptr [rbp - 0xc0]
    rax = v3014;

    // 0x141dcd214: sub rax, r12
    rax = v6247;

    // 0x141dcd221: add r15, rax
    r15 = t165;

    // 0x141dcd240: imul rdi, qword ptr [rbp - 0x70]
    rdi = t166;

    // 0x141dcd245: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x141dcd249: add rdi, rax
    rdi = t167;

    // 0x141dcd24c: sub rax, r12
    rax = v6286;

    // 0x141dcd252: sub rax, r15
    rax = v6304;

    // 0x141dcd266: add r15, r12
    r15 = v6239;

    // 0x141dcd273: add rax, r15
    rax = v6342;

    // 0x141dcd276: add rax, r13
    rax = v6344;

    // 0x141dcd279: mov r12, rcx
    r12 = v6160;

    // 0x141dcd283: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5639;

    // 0x141dcd28a: sub rcx, r10
    rcx = v6373;

    // 0x141dcd297: add rax, rcx
    rax = t168;

    // 0x141dcd29a: add r10, qword ptr [rbp - 0x30]
    r10 = v5606;

    // 0x141dcd2a8: add rcx, r10
    rcx = v6401;

    // 0x141dcd2ab: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5523;

    // 0x141dcd2b6: add rcx, rax
    rcx = v6403;

    // 0x141dcd2d3: add r14, qword ptr [rbp - 0xb8]
    r14 = t169;

    // 0x141dcd2e2: sub r8, rbx
    r8 = v5959;

    // 0x141dcd2ef: add rax, r8
    rax = t170;

    // 0x141dcd2f6: add rdi, qword ptr [rbp - 0x18]
    rdi = v6288;

    // 0x141dcd2fa: add rdi, qword ptr [rbp - 0x48]
    rdi = v6490;

    // 0x141dcd2fe: add rdi, qword ptr [rbp - 0x40]
    rdi = v6498;

    // 0x141dcd302: add rdi, qword ptr [rbp - 0x28]
    rdi = v6506;

    // 0x141dcd306: add rdi, rbx
    rdi = v6514;

    // 0x141dcd309: add rdi, rax
    rdi = v6522;

    // 0x141dcd316: add rax, rdi
    rax = t171;

    // 0x141dcd319: add rax, qword ptr [rbp - 8]
    rax = t172;

    // 0x141dcd324: pop rbp
    rbp = v2057;

    // 0x1403ae874: mov rsp, r12
    rsp = v6360;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6036;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6145;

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
    rbx = v6188;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000aaa4: mov rsi, rcx
    rsi = v6582;

    // 0x14000aabb: mov rdx, rcx
    rdx = v6582;

    // 0x14000aac2: mov r14, rdx
    r14 = v6772;

    // 0x14000aac9: mov rcx, rdx
    rcx = v6772;

    // 0x14000aada: xor r14, rsi
    r14 = 0x1fb8367ed36dc040;

    // 0x14000aadd: imul r12, r14
    r12 = 0xdbecd962095c2940;

    // 0x14000aae8: mov r15, r12
    r15 = v6819;

    // 0x14000aaeb: neg r15
    r15 = 0x2413269df6a3d6c0;

    // 0x14000ab56: neg r13
    r13 = 0x293dee01e472eac0;

    // 0x14000ab7b: mov r9, rcx
    r9 = v6868;

    // 0x14000ab85: imul rbp, r14
    rbp = 0x9d425dc2b982aa40;

    // 0x14000ab93: mov r8, rsi
    r8 = v6901;

    // 0x14014ff78: mov rsi, r8
    rsi = v6938;

    // 0x14014ff7b: mov rax, rcx
    rax = v6917;

    // 0x14014ff88: mov r10, rsi
    r10 = v7008;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7016;

    // 0x14014ff96: mov rcx, r10
    rcx = v7016;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6884;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v6910;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v7072;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef00;

    // 0x140097d91: mov r9, rdx
    r9 = v7135;

    // 0x140097d94: mov rax, rcx
    rax = v7112;

    // 0x140097da1: mov r10, rcx
    r10 = v7112;

    // 0x140097da8: mov rsi, r10
    rsi = v7193;

    // 0x140097daf: mov rcx, r10
    rcx = v7193;

    // 0x140097db6: shr rsi, cl
    rsi = v7199;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v7248;

    // 0x140097e1c: mov rax, r10
    rax = v7285;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t173;
    *(uint8_t*)0x7fff001fee4e = t174;
    *(uint8_t*)0x7fff001fee4d = t175;
    *(uint8_t*)0x7fff001fee4c = t176;
    *(uint8_t*)0x7fff001fee4b = t177;
    *(uint8_t*)0x7fff001fee4a = t178;
    *(uint8_t*)0x7fff001fee49 = t179;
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
    *(uint8_t*)0x7fff001fee77 = t180;
    *(uint8_t*)0x7fff001fee76 = t181;
    *(uint8_t*)0x7fff001fee75 = t182;
    *(uint8_t*)0x7fff001fee74 = t183;
    *(uint8_t*)0x7fff001fee73 = t184;
    *(uint8_t*)0x7fff001fee72 = t185;
    *(uint8_t*)0x7fff001fee71 = t186;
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
    *(uint8_t*)0x7fff001fee97 = t187;
    *(uint8_t*)0x7fff001fee96 = t188;
    *(uint8_t*)0x7fff001fee95 = t189;
    *(uint8_t*)0x7fff001fee94 = t190;
    *(uint8_t*)0x7fff001fee93 = t191;
    *(uint8_t*)0x7fff001fee92 = t192;
    *(uint8_t*)0x7fff001fee91 = t193;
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
    *(uint8_t*)0x7fff001feecf = t194;
    *(uint8_t*)0x7fff001feece = t195;
    *(uint8_t*)0x7fff001feecd = t196;
    *(uint8_t*)0x7fff001feecc = t197;
    *(uint8_t*)0x7fff001feecb = t198;
    *(uint8_t*)0x7fff001feeca = t199;
    *(uint8_t*)0x7fff001feec9 = t200;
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
    *(uint8_t*)0x7fff001fee27 = t201;
    *(uint8_t*)0x7fff001fee26 = t202;
    *(uint8_t*)0x7fff001fee25 = t203;
    *(uint8_t*)0x7fff001fee24 = t204;
    *(uint8_t*)0x7fff001fee23 = t205;
    *(uint8_t*)0x7fff001fee22 = t206;
    *(uint8_t*)0x7fff001fee21 = t207;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t208;
    *(uint8_t*)0x7fff001fef2e = t209;
    *(uint8_t*)0x7fff001fef2d = t210;
    *(uint8_t*)0x7fff001fef2c = t211;
    *(uint8_t*)0x7fff001fef2b = t212;
    *(uint8_t*)0x7fff001fef2a = t213;
    *(uint8_t*)0x7fff001fef29 = t214;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t215;
    *(uint8_t*)0x7fff001fef3e = t216;
    *(uint8_t*)0x7fff001fef3d = t217;
    *(uint8_t*)0x7fff001fef3c = t218;
    *(uint8_t*)0x7fff001fef3b = t219;
    *(uint8_t*)0x7fff001fef3a = t220;
    *(uint8_t*)0x7fff001fef39 = t221;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t222;
    *(uint8_t*)0x7fff001fef46 = t223;
    *(uint8_t*)0x7fff001fef45 = t224;
    *(uint8_t*)0x7fff001fef44 = t225;
    *(uint8_t*)0x7fff001fef43 = t226;
    *(uint8_t*)0x7fff001fef42 = t227;
    *(uint8_t*)0x7fff001fef41 = t228;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t236;
    *(uint8_t*)0x7fff001fef96 = t237;
    *(uint8_t*)0x7fff001fef95 = t238;
    *(uint8_t*)0x7fff001fef94 = t239;
    *(uint8_t*)0x7fff001fef93 = t240;
    *(uint8_t*)0x7fff001fef92 = t241;
    *(uint8_t*)0x7fff001fef91 = t242;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t243;
    *(uint8_t*)0x7fff001fef9e = t244;
    *(uint8_t*)0x7fff001fef9d = t245;
    *(uint8_t*)0x7fff001fef9c = t246;
    *(uint8_t*)0x7fff001fef9b = t247;
    *(uint8_t*)0x7fff001fef9a = t248;
    *(uint8_t*)0x7fff001fef99 = t249;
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
    *(uint8_t*)0x7fff001fefb7 = t250;
    *(uint8_t*)0x7fff001fefb6 = t251;
    *(uint8_t*)0x7fff001fefb5 = t252;
    *(uint8_t*)0x7fff001fefb4 = t253;
    *(uint8_t*)0x7fff001fefb3 = t254;
    *(uint8_t*)0x7fff001fefb2 = t255;
    *(uint8_t*)0x7fff001fefb1 = t256;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403da73e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14007780b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14007781c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dcc6f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t229;
    *(uint8_t*)0x7fff001fee36 = t230;
    *(uint8_t*)0x7fff001fee35 = t231;
    *(uint8_t*)0x7fff001fee34 = t232;
    *(uint8_t*)0x7fff001fee33 = t233;
    *(uint8_t*)0x7fff001fee32 = t234;
    *(uint8_t*)0x7fff001fee31 = t235;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dcc705: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141dcc719: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t257;
    *(uint8_t*)0x7fff001fee26 = t258;
    *(uint8_t*)0x7fff001fee25 = t259;
    *(uint8_t*)0x7fff001fee24 = t260;
    *(uint8_t*)0x7fff001fee23 = t261;
    *(uint8_t*)0x7fff001fee22 = t262;
    *(uint8_t*)0x7fff001fee21 = t263;
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x141dcc73a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2833;

    // 0x141dcc770: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe24f51bc4685219e;

    // 0x141dcc777: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2902;

    // 0x141dcc7ae: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x868eaf8c36a7a97e;

    // 0x141dcc7b8: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2979;

    // 0x141dcc7c9: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x7f;
    *(uint8_t*)0x7fff001fede6 = 0xa8;
    *(uint8_t*)0x7fff001fede5 = 0xcb;
    *(uint8_t*)0x7fff001fede4 = 0x3e;
    *(uint8_t*)0x7fff001fede3 = 0x96;
    *(uint8_t*)0x7fff001fede2 = 0x17;
    *(uint8_t*)0x7fff001fede1 = 0x4d;
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x141dcc7d0: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t264;
    *(uint8_t*)0x7fff001fed76 = t265;
    *(uint8_t*)0x7fff001fed75 = t266;
    *(uint8_t*)0x7fff001fed74 = t267;
    *(uint8_t*)0x7fff001fed73 = t268;
    *(uint8_t*)0x7fff001fed72 = t269;
    *(uint8_t*)0x7fff001fed71 = t270;
    *(uint64_t*)0x7fff001fed70 = v3014;

    // 0x141dcc826: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x141dcc84a: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dcc857: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x459741e;

    // 0x141dcc880: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xf75f7ffc;

    // 0x141dcc8ac: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dcc8bd: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dcc8c7: cmp esi, 0x22edebab
    *(bytes<0>*)<sym> = 0xdd121455;

    // 0x141dcc8d3: cmp r12d, 0x2e5c50e0
    *(bytes<0>*)<sym> = 0xdd121455;

    // 0x141dcc8f2: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x27dfdf80;

    // 0x141dcc900: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x27dfdf80;

    // 0x141dcc9f6: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3678;

    // 0x141dcca2c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3761;

    // 0x141dcca79: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x52;
    *(uint8_t*)0x7fff001fedbe = 0x51;
    *(uint8_t*)0x7fff001fedbd = 0xc;
    *(uint8_t*)0x7fff001fedbc = 0x4b;
    *(uint8_t*)0x7fff001fedbb = 0x48;
    *(uint8_t*)0x7fff001fedba = 0xb7;
    *(uint8_t*)0x7fff001fedb9 = 0x8c;
    *(uint64_t*)0x7fff001fedb8 = v3949;

    // 0x141dcca81: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t271;
    *(uint8_t*)0x7fff001fedee = t272;
    *(uint8_t*)0x7fff001feded = t273;
    *(uint8_t*)0x7fff001fedec = t274;
    *(uint8_t*)0x7fff001fedeb = t275;
    *(uint8_t*)0x7fff001fedea = t276;
    *(uint8_t*)0x7fff001fede9 = t277;
    *(uint64_t*)0x7fff001fede8 = v3962;

    // 0x141dcca93: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t278;
    *(uint8_t*)0x7fff001fedce = t279;
    *(uint8_t*)0x7fff001fedcd = t280;
    *(uint8_t*)0x7fff001fedcc = t281;
    *(uint8_t*)0x7fff001fedcb = t282;
    *(uint8_t*)0x7fff001fedca = t283;
    *(uint8_t*)0x7fff001fedc9 = t284;
    *(uint64_t*)0x7fff001fedc8 = v3977;

    // 0x141dccaa1: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xaa;
    *(uint64_t*)0x7fff001ff008 = v3625;

    // 0x141dccabb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dccae0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4040;

    // 0x141dccb9f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t285;
    *(uint8_t*)0x7fff001fee06 = t286;
    *(uint8_t*)0x7fff001fee05 = t287;
    *(uint8_t*)0x7fff001fee04 = t288;
    *(uint8_t*)0x7fff001fee03 = t289;
    *(uint8_t*)0x7fff001fee02 = t290;
    *(uint8_t*)0x7fff001fee01 = t291;
    *(uint64_t*)0x7fff001fee00 = v4164;

    // 0x141dccc00: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t292;
    *(uint8_t*)0x7fff001fed7e = t293;
    *(uint8_t*)0x7fff001fed7d = t294;
    *(uint8_t*)0x7fff001fed7c = t295;
    *(uint8_t*)0x7fff001fed7b = t296;
    *(uint8_t*)0x7fff001fed7a = t297;
    *(uint8_t*)0x7fff001fed79 = t298;
    *(uint64_t*)0x7fff001fed78 = v4412;

    // 0x141dccc54: cmp r12, rcx
    *(bytes<0>*)<sym> = t299;

    // 0x141dccc5f: and eax, r14d
    *(bytes<0>*)<sym> = t300;

    // 0x141dccc62: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t301;
    *(uint8_t*)0x7fff001fedc6 = t302;
    *(uint8_t*)0x7fff001fedc5 = t303;
    *(uint8_t*)0x7fff001fedc4 = t304;
    *(uint8_t*)0x7fff001fedc3 = t305;
    *(uint8_t*)0x7fff001fedc2 = t306;
    *(uint8_t*)0x7fff001fedc1 = t307;
    *(uint64_t*)0x7fff001fedc0 = v4527;

    // 0x141dccc82: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t308;
    *(uint8_t*)0x7fff001fee1e = t309;
    *(uint8_t*)0x7fff001fee1d = t310;
    *(uint8_t*)0x7fff001fee1c = t311;
    *(uint8_t*)0x7fff001fee1b = t312;
    *(uint8_t*)0x7fff001fee1a = t313;
    *(uint8_t*)0x7fff001fee19 = t314;
    *(uint64_t*)0x7fff001fee18 = v4563;

    // 0x141dccd3b: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4775;

    // 0x141dccd8a: mov dword ptr [rsi + r13], edi
    *(uint8_t*)0x7fff001fedd7 = 0x81;
    *(uint8_t*)0x7fff001fedd6 = 0x1e;
    *(uint8_t*)0x7fff001fedd5 = 0xf5;
    *(uint8_t*)0x7fff001fedd4 = 0xd3;
    *(uint32_t*)0x7fff001fedd4 = 0x811ef5d3;

    // 0x141dccda8: cmp r10, rcx
    *(bytes<0>*)<sym> = t315;

    // 0x141dccdbd: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4914;

    // 0x141dcce42: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4805;

    // 0x141dcce4a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v5074;

    // 0x141dcce64: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5133;

    // 0x141dcce6c: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5146;

    // 0x141dccef2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5311;

    // 0x141dccf09: cmp r15, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x141dccf4d: cmp r13, rcx
    *(bytes<0>*)<sym> = t317;

    // 0x141dccf8d: cmp r13, rax
    *(bytes<0>*)<sym> = t318;

    // 0x141dccf9a: and r13d, edi
    *(bytes<0>*)<sym> = t319;

    // 0x141dccff0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5606;

    // 0x141dcd007: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t320;
    *(uint8_t*)0x7fff001fed8e = t321;
    *(uint8_t*)0x7fff001fed8d = t322;
    *(uint8_t*)0x7fff001fed8c = t323;
    *(uint8_t*)0x7fff001fed8b = t324;
    *(uint8_t*)0x7fff001fed8a = t325;
    *(uint8_t*)0x7fff001fed89 = t326;
    *(uint64_t*)0x7fff001fed88 = v5639;

    // 0x141dcd04e: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5523;

    // 0x141dcd058: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t327;
    *(uint8_t*)0x7fff001fee2e = t328;
    *(uint8_t*)0x7fff001fee2d = t329;
    *(uint8_t*)0x7fff001fee2c = t330;
    *(uint8_t*)0x7fff001fee2b = t331;
    *(uint8_t*)0x7fff001fee2a = t332;
    *(uint8_t*)0x7fff001fee29 = t333;
    *(uint64_t*)0x7fff001fee28 = v5759;

    // 0x141dcd0b0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5839;

    // 0x141dcd0cf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5874;

    // 0x141dcd0eb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5909;

    // 0x141dcd106: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5944;

    // 0x141dcd152: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t334;
    *(uint8_t*)0x7fff001fee46 = t335;
    *(uint8_t*)0x7fff001fee45 = t336;
    *(uint8_t*)0x7fff001fee44 = t337;
    *(uint8_t*)0x7fff001fee43 = t338;
    *(uint8_t*)0x7fff001fee42 = t339;
    *(uint8_t*)0x7fff001fee41 = t340;
    *(uint64_t*)0x7fff001fee40 = v6046;

    // 0x141dcd155: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x19;
    *(uint8_t*)0x7fff001fee4e = 0xb0;
    *(uint8_t*)0x7fff001fee4d = 0xfa;
    *(uint8_t*)0x7fff001fee4c = 0x67;
    *(uint8_t*)0x7fff001fee4b = 0xcd;
    *(uint8_t*)0x7fff001fee4a = 0x48;
    *(uint8_t*)0x7fff001fee49 = 0xe6;
    *(uint64_t*)0x7fff001fee48 = v6036;

    // 0x141dcd1ae: mov qword ptr [r15 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6145;

    // 0x141dcd1e2: mov qword ptr [rcx + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t341;
    *(uint8_t*)0x7fff001fef96 = t342;
    *(uint8_t*)0x7fff001fef95 = t343;
    *(uint8_t*)0x7fff001fef94 = t344;
    *(uint8_t*)0x7fff001fef93 = t345;
    *(uint8_t*)0x7fff001fef92 = t346;
    *(uint8_t*)0x7fff001fef91 = t347;
    *(uint64_t*)0x7fff001fef90 = v6188;

    // 0x141dcd27c: mov qword ptr [rcx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6352;

    // 0x141dcd2b9: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6417;

    // 0x141dcd2cb: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6436;

    // 0x141dcd2da: mov qword ptr [r12 + 0x1b0], r14
    *(uint8_t*)0x7fff001feff7 = t348;
    *(uint8_t*)0x7fff001feff6 = t349;
    *(uint8_t*)0x7fff001feff5 = t350;
    *(uint8_t*)0x7fff001feff4 = t351;
    *(uint8_t*)0x7fff001feff3 = t352;
    *(uint8_t*)0x7fff001feff2 = t353;
    *(uint8_t*)0x7fff001feff1 = t354;
    *(uint64_t*)0x7fff001feff0 = v6449;

    // 0x1403ae877: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe8;
    *(uint64_t*)0x7fff001fee38 = 0x1403ae87c;

    // 0x1403ae884: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe8;
    *(uint64_t*)0x7fff001feff8 = 0x1403ae888;

    // 0x14000aa94: push r15
    *(uint8_t*)0x7fff001feff7 = t355;
    *(uint8_t*)0x7fff001feff6 = t356;
    *(uint8_t*)0x7fff001feff5 = t357;
    *(uint8_t*)0x7fff001feff4 = t358;
    *(uint8_t*)0x7fff001feff3 = t359;
    *(uint8_t*)0x7fff001feff2 = t360;
    *(uint8_t*)0x7fff001feff1 = t361;
    *(uint64_t*)0x7fff001feff0 = v6618;

    // 0x14000aa96: push r14
    *(uint8_t*)0x7fff001fefef = t362;
    *(uint8_t*)0x7fff001fefee = t363;
    *(uint8_t*)0x7fff001fefed = t364;
    *(uint8_t*)0x7fff001fefec = t365;
    *(uint8_t*)0x7fff001fefeb = t366;
    *(uint8_t*)0x7fff001fefea = t367;
    *(uint8_t*)0x7fff001fefe9 = t368;
    *(uint64_t*)0x7fff001fefe8 = v6594;

    // 0x14000aa98: push r13
    *(uint8_t*)0x7fff001fefe7 = t369;
    *(uint8_t*)0x7fff001fefe6 = t370;
    *(uint8_t*)0x7fff001fefe5 = t371;
    *(uint8_t*)0x7fff001fefe4 = t372;
    *(uint8_t*)0x7fff001fefe3 = t373;
    *(uint8_t*)0x7fff001fefe2 = t374;
    *(uint8_t*)0x7fff001fefe1 = t375;
    *(uint64_t*)0x7fff001fefe0 = v6616;

    // 0x14000aa9a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6592;

    // 0x14000aa9c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t376;
    *(uint8_t*)0x7fff001fefd6 = t377;
    *(uint8_t*)0x7fff001fefd5 = t378;
    *(uint8_t*)0x7fff001fefd4 = t379;
    *(uint8_t*)0x7fff001fefd3 = t380;
    *(uint8_t*)0x7fff001fefd2 = t381;
    *(uint8_t*)0x7fff001fefd1 = t382;
    *(uint64_t*)0x7fff001fefd0 = v6602;

    // 0x14000aa9d: push rdi
    *(uint8_t*)0x7fff001fefcf = t383;
    *(uint8_t*)0x7fff001fefce = t384;
    *(uint8_t*)0x7fff001fefcd = t385;
    *(uint8_t*)0x7fff001fefcc = t386;
    *(uint8_t*)0x7fff001fefcb = t387;
    *(uint8_t*)0x7fff001fefca = t388;
    *(uint8_t*)0x7fff001fefc9 = t389;
    *(uint64_t*)0x7fff001fefc8 = v6634;

    // 0x14000aa9e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t390;
    *(uint8_t*)0x7fff001fefc6 = t391;
    *(uint8_t*)0x7fff001fefc5 = t392;
    *(uint8_t*)0x7fff001fefc4 = t393;
    *(uint8_t*)0x7fff001fefc3 = t394;
    *(uint8_t*)0x7fff001fefc2 = t395;
    *(uint8_t*)0x7fff001fefc1 = t396;
    *(uint64_t*)0x7fff001fefc0 = v6624;

    // 0x14000aa9f: push rbx
    *(uint8_t*)0x7fff001fefbf = t397;
    *(uint8_t*)0x7fff001fefbe = t398;
    *(uint8_t*)0x7fff001fefbd = t399;
    *(uint8_t*)0x7fff001fefbc = t400;
    *(uint8_t*)0x7fff001fefbb = t401;
    *(uint8_t*)0x7fff001fefba = t402;
    *(uint8_t*)0x7fff001fefb9 = t403;
    *(uint64_t*)0x7fff001fefb8 = v6632;

    // 0x14000aaee: cmp qword ptr [rax + r15], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14000ab96: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0xab;
    *(uint64_t*)0x7fff001fef68 = 0x14000ab98;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef67 = 0x1f;
    *(uint8_t*)0x7fff001fef66 = 0xb8;
    *(uint8_t*)0x7fff001fef65 = 0x36;
    *(uint8_t*)0x7fff001fef64 = 0x7e;
    *(uint8_t*)0x7fff001fef63 = 0xd3;
    *(uint8_t*)0x7fff001fef62 = 0x6d;
    *(uint8_t*)0x7fff001fef61 = 0xc0;
    *(uint64_t*)0x7fff001fef60 = v6812;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef5f = 0x6e;
    *(uint8_t*)0x7fff001fef5e = 0xe;
    *(uint8_t*)0x7fff001fef5d = 0xf6;
    *(uint8_t*)0x7fff001fef5c = 0x51;
    *(uint8_t*)0x7fff001fef5b = 0x5c;
    *(uint8_t*)0x7fff001fef5a = 0x70;
    *(uint8_t*)0x7fff001fef59 = 0x10;
    *(uint64_t*)0x7fff001fef58 = v6901;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef57 = 0x53;
    *(uint8_t*)0x7fff001fef56 = 0x1a;
    *(uint8_t*)0x7fff001fef55 = 0x4b;
    *(uint8_t*)0x7fff001fef54 = 0x12;
    *(uint8_t*)0x7fff001fef53 = 0x43;
    *(uint8_t*)0x7fff001fef52 = 0xf;
    *(uint8_t*)0x7fff001fef51 = 0xae;
    *(uint64_t*)0x7fff001fef50 = v6860;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef4f = 0x1e;
    *(uint8_t*)0x7fff001fef4e = 0x91;
    *(uint8_t*)0x7fff001fef4d = 0x2f;
    *(uint8_t*)0x7fff001fef4c = 0xe5;
    *(uint8_t*)0x7fff001fef4b = 0xfa;
    *(uint8_t*)0x7fff001fef4a = 0xe0;
    *(uint8_t*)0x7fff001fef49 = 0x23;
    *(uint64_t*)0x7fff001fef48 = v6850;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x15;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fef17 = 0x6e;
    *(uint8_t*)0x7fff001fef16 = 0xe;
    *(uint8_t*)0x7fff001fef15 = 0xf6;
    *(uint8_t*)0x7fff001fef14 = 0x51;
    *(uint8_t*)0x7fff001fef13 = 0x5c;
    *(uint8_t*)0x7fff001fef12 = 0x70;
    *(uint8_t*)0x7fff001fef11 = 0x10;
    *(uint64_t*)0x7fff001fef10 = v7008;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v7045;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef07 = 0x16;
    *(uint8_t*)0x7fff001fef06 = 0xe1;
    *(uint8_t*)0x7fff001fef05 = 0x72;
    *(uint8_t*)0x7fff001fef04 = 0x3a;
    *(uint8_t*)0x7fff001fef03 = 0xc;
    *(uint8_t*)0x7fff001fef02 = 0x47;
    *(uint8_t*)0x7fff001fef01 = 0x6b;
    *(uint64_t*)0x7fff001fef00 = v7058;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
