# Devirtualized pseudocode — chain bdll_1803e1593

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e1593` |
| seed | `0xa46abdf4478da314` |
| insns_emulated | `4000` |
| expected_insns | `880` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 823 |
| raw mem_writes | 7297 |
| stmts after lifting | 8120 |
| constant-only writes before fold | 7388 |
| constant-only writes after fold  | 7388 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 6680 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x94d83ee23f80a486
   rcx = 0x0
   rdx = 0x3040
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x17e6
```

## CSE common sub-expressions

```
    t1 = (v3374 - v3119)
    t2 = (v3386 - v3367)
    t3 = (v3396 + v3388)
    t4 = (v3367 + v3376)
    t5 = (v3378 - v3443)
    t6 = (v3458 + v3450)
    t7 = (v3443 + v3376)
    t8 = (v3173 + v3533)
    t9 = (v3175 + v3533)
   t10 = (v4344 ^ v4340)
   t11 = (v4346 * v4340)
   t12 = (v4357 >> 0x3c)
   t13 = (v4366 >> 0x20)
   t14 = (v4368 >> (zext<64>(extract<7:0>(v4359)) & 0x3f))
   t15 = (v4375 ^ v4353)
   t16 = (v4391 ^ v4389)
   t17 = (v4393 * v4389)
   t18 = (v4404 >> 0x3c)
   t19 = (v4413 >> 0x20)
   t20 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t21 = (v4382 * v4340)
   t22 = (v4422 ^ v4400)
   t23 = (v4433 * v4389)
   t24 = (v4429 ^ v4440)
   t25 = (v4453 ^ v4451)
   t26 = (v4455 * v4451)
   t27 = (v4466 >> 0x3c)
   t28 = (v4475 >> 0x20)
   t29 = (v4477 >> (zext<64>(extract<7:0>(v4468)) & 0x3f))
   t30 = (v4491 ^ v4444)
   t31 = (v4484 ^ v4462)
   t32 = (v4500 * v4451)
   t33 = (v4507 ^ v4440)
   t34 = (v4518 ^ v4511)
   t35 = (v4520 | v4493)
   t36 = (v4536 ^ v4534)
   t37 = (v4538 * v4534)
   t38 = (v4549 >> 0x3c)
   t39 = (v4558 >> 0x20)
   t40 = (v4560 >> (zext<64>(extract<7:0>(v4551)) & 0x3f))
   t41 = (v4567 ^ v4545)
   t42 = (v4574 * v4534)
   t43 = (v4581 ^ v4440)
   t44 = (v4592 ^ v4585)
   t45 = (v4594 | v4527)
   t46 = concat(0x0, ((v4653 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4659)
   t48 = (v4682 ^ v4680)
   t49 = (v4684 * v4680)
   t50 = (v4695 >> 0x3c)
   t51 = (v4704 >> 0x20)
   t52 = (v4706 >> (zext<64>(extract<7:0>(v4697)) & 0x3f))
   t53 = (v4713 ^ v4691)
   t54 = (v4720 * v4680)
   t55 = (v4727 ^ v4440)
   t56 = (v4757 - v4749)
   t57 = (v4767 + v4759)
   t58 = (v4769 * v4667)
   t59 = (v4781 + v4749)
   t60 = concat(extract<63:8>(v4731), 0x1)
   t61 = (v4921 - v4833)
   t62 = (v5222 - v4931)
   t63 = (v5242 - v4950)
   t64 = (v5271 + v5263)
   t65 = (v5285 ^ v5281)
   t66 = (v5287 * v5281)
   t67 = (v5298 >> 0x3c)
   t68 = (v5307 >> 0x20)
   t69 = (v5309 >> (zext<64>(extract<7:0>(v5300)) & 0x3f))
   t70 = (v5316 ^ v5294)
   t71 = (v5332 ^ v5330)
   t72 = (v5334 * v5330)
   t73 = (v5345 >> 0x3c)
   t74 = (v5354 >> 0x20)
   t75 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
   t76 = (v5323 * v5281)
   t77 = (v5363 ^ v5341)
   t78 = (v5374 * v5330)
   t79 = (v5420 + v5229)
   t80 = (v5430 - v5422)
   t81 = (v5370 ^ v5381)
   t82 = concat(0x0, ((v5472 == 1) ? 0x1 : 0x0))
   t83 = (v5499 ^ v5497)
   t84 = (v5501 * v5497)
   t85 = (v5512 >> 0x3c)
   t86 = (v5521 >> 0x20)
   t87 = (v5523 >> (zext<64>(extract<7:0>(v5514)) & 0x3f))
   t88 = (v5530 ^ v5508)
   t89 = (v5554 * v5497)
   t90 = (v5561 ^ v5381)
   t91 = concat(0x0, ((v5587 == 1) ? 0x1 : 0x0))
   t92 = (v5604 ^ v5602)
   t93 = (v5606 * v5602)
   t94 = (v5617 >> 0x3c)
   t95 = (v5626 >> 0x20)
   t96 = (v5628 >> (zext<64>(extract<7:0>(v5619)) & 0x3f))
   t97 = (v5635 ^ v5613)
   t98 = (v5659 * v5602)
   t99 = concat(0x0, (((v5472 == 1) ? 0x1 : 0x0) & ((v5587 == 1) ? 0x1 : 0x0)))
  t100 = (v5666 ^ v5381)
  t101 = concat(0x0, ((v5706 == 1) ? 0x1 : 0x0))
  t102 = (v5283 ^ v5710)
  t103 = (v5712 * v5710)
  t104 = (v5723 >> 0x3c)
  t105 = (v5732 >> 0x20)
  t106 = (v5734 >> (zext<64>(extract<7:0>(v5725)) & 0x3f))
  t107 = (v5741 ^ v5719)
  t108 = (v5748 * v5710)
  t109 = (v5755 ^ v5381)
  t110 = (v5759 - v4931)
  t111 = (v5766 - v4950)
  t112 = (v5798 + v5790)
  t113 = (v5422 + v3041)
  t114 = (v5824 + v5816)
  t115 = (v5903 - v5889)
  t116 = (v6251 | v4660)
  t117 = (v6278 * v6280)
  t118 = (v6335 - v6282)
  t119 = (v6377 - v6282)
  t120 = (v6379 - v6373)
  t121 = (v6282 + v6363)
  t122 = (v6395 + v6373)
  t123 = (v6473 - v6475)
  t124 = (v6485 * v6477)
  t125 = (v6466 - v6475)
  t126 = (v6475 + v6487)
  t127 = (v6491 - v6487)
  t128 = (v6477 - v6487)
  t129 = (v6499 + v6523)
  t130 = (v6515 - v6523)
  t131 = (v6271 | v6371)
  t132 = (v6573 * v3571)
  t133 = (v6586 - v6582)
  t134 = (v6582 + v6363)
  t135 = concat(0x0, (((v5706 == 1) ? 0x1 : 0x0) & ((v5472 == 1) ? 0x1 : 0x0)))
  t136 = (v6969 + v4731)
  t137 = (v6971 * v4660)
  t138 = (v6997 + v6979)
  t139 = (v7034 * v6253)
  t140 = -(v7042)
  t141 = (v7054 + v7046)
  t142 = (v7046 - v7064)
  t143 = (v7068 + v7074)
  t144 = (v7102 + v7094)
  t145 = (v7116 + v7042)
  t146 = (v7124 + v7064)
  t147 = (v7156 + v7148)
  t148 = (v7158 + v5847)
  t149 = extract<63:56>(v2059)
  t150 = extract<55:48>(v2059)
  t151 = extract<47:40>(v2059)
  t152 = extract<39:32>(v2059)
  t153 = extract<31:24>(v2059)
  t154 = extract<23:16>(v2059)
  t155 = extract<15:8>(v2059)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2056)
  t164 = extract<55:48>(v2056)
  t165 = extract<47:40>(v2056)
  t166 = extract<39:32>(v2056)
  t167 = extract<31:24>(v2056)
  t168 = extract<23:16>(v2056)
  t169 = extract<15:8>(v2056)
  t170 = extract<63:56>(v2048)
  t171 = extract<55:48>(v2048)
  t172 = extract<47:40>(v2048)
  t173 = extract<39:32>(v2048)
  t174 = extract<31:24>(v2048)
  t175 = extract<23:16>(v2048)
  t176 = extract<15:8>(v2048)
  t177 = extract<63:56>(v2049)
  t178 = extract<55:48>(v2049)
  t179 = extract<47:40>(v2049)
  t180 = extract<39:32>(v2049)
  t181 = extract<31:24>(v2049)
  t182 = extract<23:16>(v2049)
  t183 = extract<15:8>(v2049)
  t184 = extract<63:56>(v2055)
  t185 = extract<55:48>(v2055)
  t186 = extract<47:40>(v2055)
  t187 = extract<39:32>(v2055)
  t188 = extract<31:24>(v2055)
  t189 = extract<23:16>(v2055)
  t190 = extract<15:8>(v2055)
  t191 = extract<63:56>(v2054)
  t192 = extract<55:48>(v2054)
  t193 = extract<47:40>(v2054)
  t194 = extract<39:32>(v2054)
  t195 = extract<31:24>(v2054)
  t196 = extract<23:16>(v2054)
  t197 = extract<15:8>(v2054)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2247)
  t206 = extract<55:48>(v2247)
  t207 = extract<47:40>(v2247)
  t208 = extract<39:32>(v2247)
  t209 = extract<31:24>(v2247)
  t210 = extract<23:16>(v2247)
  t211 = extract<15:8>(v2247)
  t212 = extract<63:56>(v2058)
  t213 = extract<55:48>(v2058)
  t214 = extract<47:40>(v2058)
  t215 = extract<39:32>(v2058)
  t216 = extract<31:24>(v2058)
  t217 = extract<23:16>(v2058)
  t218 = extract<15:8>(v2058)
  t219 = extract<63:56>(v2053)
  t220 = extract<55:48>(v2053)
  t221 = extract<47:40>(v2053)
  t222 = extract<39:32>(v2053)
  t223 = extract<31:24>(v2053)
  t224 = extract<23:16>(v2053)
  t225 = extract<15:8>(v2053)
  t226 = extract<63:56>(v2057)
  t227 = extract<55:48>(v2057)
  t228 = extract<47:40>(v2057)
  t229 = extract<39:32>(v2057)
  t230 = extract<31:24>(v2057)
  t231 = extract<23:16>(v2057)
  t232 = extract<15:8>(v2057)
  t233 = extract<63:56>(v3054)
  t234 = extract<55:48>(v3054)
  t235 = extract<47:40>(v3054)
  t236 = extract<39:32>(v3054)
  t237 = extract<31:24>(v3054)
  t238 = extract<23:16>(v3054)
  t239 = extract<15:8>(v3054)
  t240 = extract<63:56>(v3080)
  t241 = extract<55:48>(v3080)
  t242 = extract<47:40>(v3080)
  t243 = extract<39:32>(v3080)
  t244 = extract<31:24>(v3080)
  t245 = extract<23:16>(v3080)
  t246 = extract<15:8>(v3080)
  t247 = extract<63:56>(v3093)
  t248 = extract<55:48>(v3093)
  t249 = extract<47:40>(v3093)
  t250 = extract<39:32>(v3093)
  t251 = extract<31:24>(v3093)
  t252 = extract<23:16>(v3093)
  t253 = extract<15:8>(v3093)
  t254 = extract<63:56>(v3106)
  t255 = extract<55:48>(v3106)
  t256 = extract<47:40>(v3106)
  t257 = extract<39:32>(v3106)
  t258 = extract<31:24>(v3106)
  t259 = extract<23:16>(v3106)
  t260 = extract<15:8>(v3106)
  t261 = extract<63:56>(v3376)
  t262 = extract<55:48>(v3376)
  t263 = extract<47:40>(v3376)
  t264 = extract<39:32>(v3376)
  t265 = extract<31:24>(v3376)
  t266 = extract<23:16>(v3376)
  t267 = extract<15:8>(v3376)
  t268 = extract<63:56>(v3552)
  t269 = extract<55:48>(v3552)
  t270 = extract<47:40>(v3552)
  t271 = extract<39:32>(v3552)
  t272 = extract<31:24>(v3552)
  t273 = extract<23:16>(v3552)
  t274 = extract<15:8>(v3552)
  t275 = extract<63:56>(v3571)
  t276 = extract<55:48>(v3571)
  t277 = extract<47:40>(v3571)
  t278 = extract<39:32>(v3571)
  t279 = extract<31:24>(v3571)
  t280 = extract<23:16>(v3571)
  t281 = extract<15:8>(v3571)
  t282 = (extract<31:0>(v4657) & 0x1)
  t283 = extract<63:56>(v4660)
  t284 = extract<55:48>(v4660)
  t285 = extract<47:40>(v4660)
  t286 = extract<39:32>(v4660)
  t287 = extract<31:24>(v4659)
  t288 = extract<23:16>(v4659)
  t289 = extract<15:8>(v4659)
  t290 = extract<63:56>(v4731)
  t291 = extract<55:48>(v4731)
  t292 = extract<47:40>(v4731)
  t293 = extract<39:32>(v4731)
  t294 = extract<31:24>(v4731)
  t295 = extract<23:16>(v4731)
  t296 = extract<15:8>(v4731)
  t297 = extract<63:56>(v4931)
  t298 = extract<55:48>(v4931)
  t299 = extract<47:40>(v4931)
  t300 = extract<39:32>(v4931)
  t301 = extract<31:24>(v4931)
  t302 = extract<23:16>(v4931)
  t303 = extract<15:8>(v4931)
  t304 = extract<63:56>(v4950)
  t305 = extract<55:48>(v4950)
  t306 = extract<47:40>(v4950)
  t307 = extract<39:32>(v4950)
  t308 = extract<31:24>(v4950)
  t309 = extract<23:16>(v4950)
  t310 = extract<15:8>(v4950)
  t311 = (v5457 - v5464)
  t312 = (v5565 - v5572)
  t313 = (v5684 - v5691)
  t314 = extract<63:56>(v5847)
  t315 = extract<55:48>(v5847)
  t316 = extract<47:40>(v5847)
  t317 = extract<39:32>(v5847)
  t318 = extract<31:24>(v5847)
  t319 = extract<23:16>(v5847)
  t320 = extract<15:8>(v5847)
  t321 = extract<63:56>(v6253)
  t322 = extract<55:48>(v6253)
  t323 = extract<47:40>(v6253)
  t324 = extract<39:32>(v6253)
  t325 = extract<31:24>(v6253)
  t326 = extract<23:16>(v6253)
  t327 = extract<15:8>(v6253)
  t328 = extract<63:56>(v5855)
  t329 = extract<55:48>(v5855)
  t330 = extract<47:40>(v5855)
  t331 = extract<39:32>(v5855)
  t332 = extract<31:24>(v5855)
  t333 = extract<23:16>(v5855)
  t334 = extract<15:8>(v5855)
  t335 = extract<63:56>(v6426)
  t336 = extract<55:48>(v6426)
  t337 = extract<47:40>(v6426)
  t338 = extract<39:32>(v6426)
  t339 = extract<31:24>(v6426)
  t340 = extract<23:16>(v6426)
  t341 = extract<15:8>(v6426)
  t342 = extract<63:56>(v6547)
  t343 = extract<55:48>(v6547)
  t344 = extract<47:40>(v6547)
  t345 = extract<39:32>(v6547)
  t346 = extract<31:24>(v6547)
  t347 = extract<23:16>(v6547)
  t348 = extract<15:8>(v6547)
  t349 = extract<63:56>(v6608)
  t350 = extract<55:48>(v6608)
  t351 = extract<47:40>(v6608)
  t352 = extract<39:32>(v6608)
  t353 = extract<31:24>(v6608)
  t354 = extract<23:16>(v6608)
  t355 = extract<15:8>(v6608)
  t356 = extract<63:56>(v7005)
  t357 = extract<55:48>(v7005)
  t358 = extract<47:40>(v7005)
  t359 = extract<39:32>(v7005)
  t360 = extract<31:24>(v7005)
  t361 = extract<23:16>(v7005)
  t362 = extract<15:8>(v7005)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b18b67: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180969bd3: mov rbp, rsp
    rbp = v2783;

    // 0x180969bdd: mov r13, r12
    r13 = v2673;

    // 0x180969be0: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x180969c1b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180969c4b: mov r8, r12
    r8 = v2901;

    // 0x180969c51: mov rdi, r8
    rdi = v2905;

    // 0x180969c78: mov r10, rdi
    r10 = v2947;

    // 0x180969cc2: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x180969ccd: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x180969cd5: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2234;

    // 0x180969ce0: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x180969cee: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x180969cfc: mov rdx, qword ptr [r13 + 0xc8]
    rdx = v2051;

    // 0x180969d0a: mov r9, qword ptr [r13 + 0xf0]
    r9 = v2247;

    // 0x180969d11: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2411;

    // 0x180969d46: mov r11, qword ptr [r13 + 0x78]
    r11 = v2048;

    // 0x180969d4a: mov rbx, qword ptr [r13 + 0xa0]
    rbx = v2055;

    // 0x180969d51: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x180969d6b: mov rdx, r8
    rdx = v2905;

    // 0x180969d85: add rax, rdi
    rax = v3231;

    // 0x180969dbd: mov rdx, r8
    rdx = v2905;

    // 0x180969e05: mov rdx, r12
    rdx = v2901;

    // 0x180969e08: mov r10, r9
    r10 = v3119;

    // 0x180969e0b: sub rdx, r9
    rdx = t1;

    // 0x180969e0e: mov rdi, rdx
    rdi = v3378;

    // 0x180969e11: sub rdi, rax
    rdi = t2;

    // 0x180969e1e: add r9, rdi
    r9 = t3;

    // 0x180969e25: add rax, r10
    rax = t4;

    // 0x180969e2c: add rax, r9
    rax = v3410;

    // 0x180969e4a: sub rdx, rax
    rdx = t5;

    // 0x180969e57: add rdi, rdx
    rdi = t6;

    // 0x180969e5e: add rax, r10
    rax = t7;

    // 0x180969e61: add rax, rdi
    rax = v3472;

    // 0x180969ea3: add r11, rdx
    r11 = t8;

    // 0x180969ead: add rbx, rdx
    rbx = t9;

    // 0x180969ec1: mov rax, r12
    rax = v2901;

    // 0x180969ec8: sub rax, r9
    rax = v3609;

    // 0x180969ee1: mov r9, rax
    r9 = v3634;

    // 0x180969efb: or rdx, r9
    rdx = v3649;

    // 0x180969f1d: or rcx, rax
    rcx = v3736;

    // 0x180969f20: mov rdi, rcx
    rdi = v3752;

    // 0x180969f34: mov rax, r8
    rax = v2905;

    // 0x180969f4e: add rcx, rdx
    rcx = v3805;

    // 0x180969f87: add rcx, rax
    rcx = v3886;

    // 0x180969f98: mov r9, qword ptr [rbp - 0x68]
    r9 = v3121;

    // 0x180969f9c: mov rsi, r9
    rsi = v3915;

    // 0x180969f9f: xor rsi, rdx
    rsi = v3913;

    // 0x180969fa6: mov rcx, rsi
    rcx = v3926;

    // 0x180969fad: mov rax, rsi
    rax = v3926;

    // 0x180969fc1: mov r8, r9
    r8 = v3915;

    // 0x180969fc4: mov r10, r9
    r10 = v3915;

    // 0x180969fc7: xor r8, rdi
    r8 = v3955;

    // 0x180969fce: mov rcx, r8
    rcx = v3968;

    // 0x180969fd5: mov r9, r8
    r9 = v3968;

    // 0x18096a007: mov rdi, r10
    rdi = v3959;

    // 0x18096a00a: xor rdi, rdx
    rdi = v4036;

    // 0x18096a011: mov rcx, rdi
    rcx = v4047;

    // 0x18096a018: mov r8, rdi
    r8 = v4047;

    // 0x18096a01f: shr r8, cl
    r8 = v4062;

    // 0x18096a043: mov r8, r10
    r8 = v3959;

    // 0x18096a046: xor r8, rdx
    r8 = v4103;

    // 0x18096a04d: mov rcx, r8
    rcx = v4114;

    // 0x18096a054: mov r9, r8
    r9 = v4114;

    // 0x18096a05b: shr r9, cl
    r9 = v4129;

    // 0x18096a0ac: mov r8, r10
    r8 = v3959;

    // 0x18096a0af: xor r8, rdi
    r8 = v4227;

    // 0x18096a0b6: mov rcx, r8
    rcx = v4238;

    // 0x18096a0bd: mov r9, r8
    r9 = v4238;

    // 0x18096a10c: mov r11, qword ptr [rbp - 0x10]
    r11 = v3054;

    // 0x18096a110: mov rdx, r11
    rdx = v4342;

    // 0x18096a113: xor rdx, r8
    rdx = t10;

    // 0x18096a116: imul rdx, r8
    rdx = t11;

    // 0x18096a11a: mov rcx, rdx
    rcx = v4353;

    // 0x18096a11d: shr rcx, 0x3c
    rcx = t12;

    // 0x18096a121: mov rdi, rdx
    rdi = v4353;

    // 0x18096a124: shr rdi, 0x20
    rdi = t13;

    // 0x18096a128: shr rdi, cl
    rdi = t14;

    // 0x18096a12b: xor rdi, rdx
    rdi = t15;

    // 0x18096a138: mov r10, r11
    r10 = v4342;

    // 0x18096a13b: xor r10, r9
    r10 = t16;

    // 0x18096a13e: imul r10, r9
    r10 = t17;

    // 0x18096a142: mov rcx, r10
    rcx = v4400;

    // 0x18096a145: shr rcx, 0x3c
    rcx = t18;

    // 0x18096a149: mov rdx, r10
    rdx = v4400;

    // 0x18096a14c: shr rdx, 0x20
    rdx = t19;

    // 0x18096a150: shr rdx, cl
    rdx = t20;

    // 0x18096a153: imul rdi, r8
    rdi = t21;

    // 0x18096a157: xor rdx, r10
    rdx = t22;

    // 0x18096a15a: imul rdx, r9
    rdx = t23;

    // 0x18096a15e: xor rdi, rdx
    rdi = t24;

    // 0x18096a16b: mov r9, r11
    r9 = v4342;

    // 0x18096a16e: xor r9, r8
    r9 = t25;

    // 0x18096a171: imul r9, r8
    r9 = t26;

    // 0x18096a175: mov rcx, r9
    rcx = v4462;

    // 0x18096a178: shr rcx, 0x3c
    rcx = t27;

    // 0x18096a17c: mov r10, r9
    r10 = v4462;

    // 0x18096a17f: shr r10, 0x20
    r10 = t28;

    // 0x18096a183: shr r10, cl
    r10 = t29;

    // 0x18096a190: xor rcx, rdi
    rcx = t30;

    // 0x18096a193: xor r10, r9
    r10 = t31;

    // 0x18096a196: imul r10, r8
    r10 = t32;

    // 0x18096a19a: xor r10, rdx
    r10 = t33;

    // 0x18096a1a7: xor rdi, r10
    rdi = t34;

    // 0x18096a1aa: or rdi, rcx
    rdi = t35;

    // 0x18096a1b7: mov r9, r11
    r9 = v4342;

    // 0x18096a1ba: xor r9, r8
    r9 = t36;

    // 0x18096a1bd: imul r9, r8
    r9 = t37;

    // 0x18096a1c1: mov rcx, r9
    rcx = v4545;

    // 0x18096a1c4: shr rcx, 0x3c
    rcx = t38;

    // 0x18096a1c8: mov r10, r9
    r10 = v4545;

    // 0x18096a1cb: shr r10, 0x20
    r10 = t39;

    // 0x18096a1cf: shr r10, cl
    r10 = t40;

    // 0x18096a1d2: xor r10, r9
    r10 = t41;

    // 0x18096a1d5: imul r10, r8
    r10 = t42;

    // 0x18096a1d9: xor r10, rdx
    r10 = t43;

    // 0x18096a1e6: xor rcx, r10
    rcx = t44;

    // 0x18096a205: sub r9, rsi
    r9 = v4634;

    // 0x18096a208: imul r9, r8
    r9 = v4636;

    // 0x18096a20c: or rcx, rdi
    rcx = t45;

    // 0x18096a214: sete cl
    rcx = t46;

    // 0x18096a217: and ecx, eax
    rcx = t47;

    // 0x18096a219: mov r8, rcx
    r8 = v4660;

    // 0x18096a22a: mov rdi, r11
    rdi = v4342;

    // 0x18096a22d: xor rdi, rax
    rdi = t48;

    // 0x18096a230: imul rdi, rax
    rdi = t49;

    // 0x18096a234: mov rcx, rdi
    rcx = v4691;

    // 0x18096a237: shr rcx, 0x3c
    rcx = t50;

    // 0x18096a23b: mov r10, rdi
    r10 = v4691;

    // 0x18096a23e: shr r10, 0x20
    r10 = t51;

    // 0x18096a242: shr r10, cl
    r10 = t52;

    // 0x18096a245: xor r10, rdi
    r10 = t53;

    // 0x18096a248: imul r10, rax
    r10 = t54;

    // 0x18096a24c: xor r10, rdx
    r10 = t55;

    // 0x18096a256: add r9, rsi
    r9 = v4644;

    // 0x18096a259: mov rax, r10
    rax = v4731;

    // 0x18096a25c: sub rax, r9
    rax = t56;

    // 0x18096a269: add rcx, rax
    rcx = t57;

    // 0x18096a26c: imul rcx, r8
    rcx = t58;

    // 0x18096a270: mov rdi, rcx
    rdi = v4777;

    // 0x18096a27d: mov r8, qword ptr [rbp - 0x58]
    r8 = v3439;

    // 0x18096a281: mov rsi, r8
    rsi = v4785;

    // 0x18096a284: xor rsi, rax
    rsi = v4783;

    // 0x18096a28b: mov rcx, rsi
    rcx = v4796;

    // 0x18096a292: mov rdx, rsi
    rdx = v4796;

    // 0x18096a29c: add rdi, r9
    rdi = t59;

    // 0x18096a29f: mov r11, rdi
    r11 = v4825;

    // 0x18096a2b3: mov rdi, r8
    rdi = v4785;

    // 0x18096a2b6: mov r9, r8
    r9 = v4785;

    // 0x18096a2b9: xor rdi, rsi
    rdi = v4846;

    // 0x18096a2c0: mov rcx, rdi
    rcx = v4859;

    // 0x18096a2c7: mov rax, rdi
    rax = v4859;

    // 0x18096a2db: mov r10b, byte ptr [rbp - 1]
    r10 = t60;

    // 0x18096a2f3: sub rsi, r11
    rsi = t61;

    // 0x18096a2f6: mov r12, r11
    r12 = v4833;

    // 0x18096a303: imul rsi, rcx
    rsi = v4923;

    // 0x18096a307: mov r11, rsi
    r11 = v4946;

    // 0x18096a320: mov r8, rsi
    r8 = v4976;

    // 0x18096a334: mov rsi, r9
    rsi = v4850;

    // 0x18096a337: mov rbx, r9
    rbx = v4850;

    // 0x18096a33a: xor rsi, rdx
    rsi = v4991;

    // 0x18096a341: mov rcx, rsi
    rcx = v5004;

    // 0x18096a348: mov rdi, rsi
    rdi = v5004;

    // 0x18096a37b: mov rsi, rbx
    rsi = v4995;

    // 0x18096a37e: mov r15, rbx
    r15 = v4995;

    // 0x18096a381: xor rsi, rdx
    rsi = v5067;

    // 0x18096a388: mov rcx, rsi
    rcx = v5080;

    // 0x18096a38f: mov rdi, rsi
    rdi = v5080;

    // 0x18096a3ce: mov rdi, r15
    rdi = v5071;

    // 0x18096a3d1: xor rdi, rsi
    rdi = v5171;

    // 0x18096a3d8: mov rcx, rdi
    rcx = v5182;

    // 0x18096a3df: mov r10, rdi
    r10 = v5182;

    // 0x18096a3f3: mov r15, r12
    r15 = v4931;

    // 0x18096a3fd: sub r10, r12
    r10 = t62;

    // 0x18096a400: mov rdi, r11
    rdi = v4950;

    // 0x18096a40a: sub r10, r11
    r10 = t63;

    // 0x18096a417: add r11, r10
    r11 = t64;

    // 0x18096a424: mov r12, qword ptr [rbp - 0x30]
    r12 = v3376;

    // 0x18096a428: mov r10, r12
    r10 = v5283;

    // 0x18096a42b: xor r10, r8
    r10 = t65;

    // 0x18096a42e: imul r10, r8
    r10 = t66;

    // 0x18096a432: mov rcx, r10
    rcx = v5294;

    // 0x18096a435: shr rcx, 0x3c
    rcx = t67;

    // 0x18096a439: mov rax, r10
    rax = v5294;

    // 0x18096a43c: shr rax, 0x20
    rax = t68;

    // 0x18096a440: shr rax, cl
    rax = t69;

    // 0x18096a443: xor rax, r10
    rax = t70;

    // 0x18096a450: mov r10, r12
    r10 = v5283;

    // 0x18096a453: xor r10, rsi
    r10 = t71;

    // 0x18096a456: imul r10, rsi
    r10 = t72;

    // 0x18096a45a: mov rcx, r10
    rcx = v5341;

    // 0x18096a45d: shr rcx, 0x3c
    rcx = t73;

    // 0x18096a461: mov rdx, r10
    rdx = v5341;

    // 0x18096a464: shr rdx, 0x20
    rdx = t74;

    // 0x18096a468: shr rdx, cl
    rdx = t75;

    // 0x18096a46b: imul rax, r8
    rax = t76;

    // 0x18096a46f: xor rdx, r10
    rdx = t77;

    // 0x18096a472: imul rdx, rsi
    rdx = t78;

    // 0x18096a491: lea r8, [rdi + r11]
    r8 = v5250;

    // 0x18096a495: add r8, r15
    r8 = t79;

    // 0x18096a4a2: sub rdi, r8
    rdi = t80;

    // 0x18096a4b3: xor rax, rdx
    rax = t81;

    // 0x18096a4c3: mov rax, qword ptr [rbp - 0x20]
    rax = v3752;

    // 0x18096a4c7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3867;

    // 0x18096a4d3: sete r9b
    r9 = t82;

    // 0x18096a4e5: mov r10, r12
    r10 = v5283;

    // 0x18096a4e8: xor r10, rax
    r10 = t83;

    // 0x18096a4eb: imul r10, rax
    r10 = t84;

    // 0x18096a4ef: mov rcx, r10
    rcx = v5508;

    // 0x18096a4f2: shr rcx, 0x3c
    rcx = t85;

    // 0x18096a4f6: mov rbx, r10
    rbx = v5508;

    // 0x18096a4f9: shr rbx, 0x20
    rbx = t86;

    // 0x18096a4fd: shr rbx, cl
    rbx = t87;

    // 0x18096a50a: mov r13, qword ptr [rbp - 0x38]
    r13 = v3318;

    // 0x18096a50e: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3813;

    // 0x18096a519: xor rbx, r10
    rbx = t88;

    // 0x18096a51c: imul rbx, rax
    rbx = t89;

    // 0x18096a520: xor rbx, rdx
    rbx = t90;

    // 0x18096a532: sete sil
    rsi = t91;

    // 0x18096a544: mov rbx, r12
    rbx = v5283;

    // 0x18096a547: xor rbx, rax
    rbx = t92;

    // 0x18096a54a: imul rbx, rax
    rbx = t93;

    // 0x18096a54e: mov rcx, rbx
    rcx = v5613;

    // 0x18096a551: shr rcx, 0x3c
    rcx = t94;

    // 0x18096a555: mov r10, rbx
    r10 = v5613;

    // 0x18096a558: shr r10, 0x20
    r10 = t95;

    // 0x18096a55c: shr r10, cl
    r10 = t96;

    // 0x18096a569: mov r13, qword ptr [rbp - 0x70]
    r13 = v4192;

    // 0x18096a56d: mov r15, qword ptr [rbp - 0x28]
    r15 = v3894;

    // 0x18096a575: xor r10, rbx
    r10 = t97;

    // 0x18096a578: imul r10, rax
    r10 = t98;

    // 0x18096a57c: and r9b, sil
    r9 = t99;

    // 0x18096a582: xor r10, rdx
    r10 = t100;

    // 0x18096a594: sete bl
    rbx = t101;

    // 0x18096a5a1: xor r12, r10
    r12 = t102;

    // 0x18096a5a4: imul r12, r10
    r12 = t103;

    // 0x18096a5a8: mov rcx, r12
    rcx = v5719;

    // 0x18096a5ab: shr rcx, 0x3c
    rcx = t104;

    // 0x18096a5af: mov r14, r12
    r14 = v5719;

    // 0x18096a5b2: shr r14, 0x20
    r14 = t105;

    // 0x18096a5b6: shr r14, cl
    r14 = t106;

    // 0x18096a5b9: xor r14, r12
    r14 = t107;

    // 0x18096a5bc: imul r14, r10
    r14 = t108;

    // 0x18096a5c0: xor r14, rdx
    r14 = t109;

    // 0x18096a5c3: sub r14, qword ptr [rbp - 0x98]
    r14 = t110;

    // 0x18096a5ca: sub r14, qword ptr [rbp - 0xa0]
    r14 = t111;

    // 0x18096a5d1: sub r14, r11
    r14 = v5774;

    // 0x18096a5d4: sub r14, rdi
    r14 = v5782;

    // 0x18096a5e1: add rcx, r14
    rcx = t112;

    // 0x18096a5e4: add r8, qword ptr [rbp - 0x90]
    r8 = t113;

    // 0x18096a5eb: add r8, rdi
    r8 = v5808;

    // 0x18096a5f8: add rdx, r8
    rdx = t114;

    // 0x18096a606: add rdx, rcx
    rdx = v5826;

    // 0x18096a609: mov rsi, rdx
    rsi = v5847;

    // 0x18096a610: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2807;

    // 0x18096a61c: mov rax, qword ptr [rbp - 0x80]
    rax = v2947;

    // 0x18096a623: or r10, qword ptr [rbp - 0xa8]
    r10 = v5440;

    // 0x18096a62a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3054;

    // 0x18096a62e: sub rdx, rax
    rdx = t115;

    // 0x18096a642: or r9, qword ptr [rbp - 0x88]
    r9 = v2877;

    // 0x18096a649: or r9, r10
    r9 = v5896;

    // 0x18096a64c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5387;

    // 0x18096a653: or r9, r15
    r9 = v5956;

    // 0x18096a656: mov rcx, rdx
    rcx = v5905;

    // 0x18096a65d: add rcx, rax
    rcx = v5889;

    // 0x18096a66e: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3490;

    // 0x18096a675: mov r14, rdi
    r14 = v5992;

    // 0x18096a678: xor r14, rdx
    r14 = v5990;

    // 0x18096a67f: mov rcx, r14
    rcx = v6003;

    // 0x18096a686: mov r8, r14
    r8 = v6003;

    // 0x18096a68d: shr r8, cl
    r8 = v6018;

    // 0x18096a69a: mov r13, rdi
    r13 = v5992;

    // 0x18096a69d: xor r13, r11
    r13 = v6032;

    // 0x18096a6a4: mov rcx, r13
    rcx = v6043;

    // 0x18096a6ab: mov rax, r13
    rax = v6043;

    // 0x18096a6dd: mov r11, rdi
    r11 = v5992;

    // 0x18096a6e0: xor r11, r8
    r11 = v6110;

    // 0x18096a6e7: mov rcx, r11
    rcx = v6121;

    // 0x18096a6ee: mov r14, r11
    r14 = v6121;

    // 0x18096a719: mov r14, rdi
    r14 = v5992;

    // 0x18096a71c: xor r14, r11
    r14 = v6177;

    // 0x18096a723: mov rcx, r14
    rcx = v6188;

    // 0x18096a72a: mov r13, r14
    r13 = v6188;

    // 0x18096a74e: mov rax, qword ptr [rbp - 0x48]
    rax = v4621;

    // 0x18096a752: or rax, qword ptr [rbp - 0x60]
    rax = t116;

    // 0x18096a75a: or rax, qword ptr [rbp - 0x78]
    rax = v6253;

    // 0x18096a75e: mov rdx, rax
    rdx = v6271;

    // 0x18096a761: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3552;

    // 0x18096a768: imul rdx, r14
    rdx = t117;

    // 0x18096a772: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2805;

    // 0x18096a77d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5971;

    // 0x18096a790: add rdi, qword ptr [rbp - 0xf8]
    rdi = v3533;

    // 0x18096a797: sub rdi, rdx
    rdi = t118;

    // 0x18096a79a: add rdi, r11
    rdi = v6343;

    // 0x18096a79d: mov r8, rdi
    r8 = v6351;

    // 0x18096a7b1: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4933;

    // 0x18096a7b8: imul r8, rdi
    r8 = v6359;

    // 0x18096a7bc: mov r11, r14
    r11 = v6280;

    // 0x18096a7bf: sub r11, rdx
    r11 = t119;

    // 0x18096a7c2: sub r11, r8
    r11 = t120;

    // 0x18096a7c5: add rdx, rsi
    rdx = t121;

    // 0x18096a7c8: add rdx, r8
    rdx = t122;

    // 0x18096a7cb: mov r8, r10
    r8 = v5896;

    // 0x18096a7ce: mov rcx, r15
    rcx = v5956;

    // 0x18096a7d1: or r8, r15
    r8 = v5956;

    // 0x18096a7d8: add rdx, r11
    rdx = v6403;

    // 0x18096a7e0: mov r15, qword ptr [rbp - 0x40]
    r15 = v2807;

    // 0x18096a7f3: mov r14, qword ptr [rbp - 0x80]
    r14 = v2947;

    // 0x18096a7fa: mov r13, qword ptr [rbp - 0x120]
    r13 = v3080;

    // 0x18096a801: mov r11, qword ptr [rbp - 0x118]
    r11 = v3093;

    // 0x18096a808: sub r13, r11
    r13 = t123;

    // 0x18096a80b: mov rdx, rax
    rdx = v6271;

    // 0x18096a80e: imul rdx, r13
    rdx = t124;

    // 0x18096a812: sub r14, r11
    r14 = t125;

    // 0x18096a815: add r11, rdx
    r11 = t126;

    // 0x18096a818: sub r14, rdx
    r14 = t127;

    // 0x18096a81b: sub r13, rdx
    r13 = t128;

    // 0x18096a81e: imul r14, rdi
    r14 = v6507;

    // 0x18096a822: add r11, r14
    r11 = t129;

    // 0x18096a825: sub r13, r14
    r13 = t130;

    // 0x18096a82c: add r13, r11
    r13 = v6527;

    // 0x18096a837: or rax, rdi
    rax = t131;

    // 0x18096a83a: or rax, rcx
    rax = v6566;

    // 0x18096a83d: mov r14, rcx
    r14 = v6413;

    // 0x18096a840: imul rax, qword ptr [rbp - 0x108]
    rax = t132;

    // 0x18096a848: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3590;

    // 0x18096a84f: sub rdx, rax
    rdx = t133;

    // 0x18096a852: add rax, rsi
    rax = t134;

    // 0x18096a859: add rax, rdx
    rax = v6596;

    // 0x18096a864: mov rax, qword ptr [rbp - 0x128]
    rax = v3106;

    // 0x18096a86b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3439;

    // 0x18096a86f: sub rax, rcx
    rax = v6627;

    // 0x18096a876: add rax, rcx
    rax = v6629;

    // 0x18096a881: mov rax, qword ptr [rbp - 0x68]
    rax = v3121;

    // 0x18096a89d: add rcx, qword ptr [rbp - 0x70]
    rcx = v4192;

    // 0x18096a8a1: mov r8, qword ptr [rbp - 0x130]
    r8 = v3147;

    // 0x18096a8b9: mov r11, qword ptr [rbp - 0x138]
    r11 = v3134;

    // 0x18096a8d3: and bl, byte ptr [rbp - 0x18]
    rbx = t135;

    // 0x18096a8d6: mov r13, r15
    r13 = v6445;

    // 0x18096a8e7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5589;

    // 0x18096a8f9: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4976;

    // 0x18096a902: mov rax, qword ptr [rbp - 0x30]
    rax = v5922;

    // 0x18096a912: or rax, r8
    rax = v6747;

    // 0x18096a915: or rax, rsi
    rax = v6765;

    // 0x18096a918: or rax, rbx
    rax = v6792;

    // 0x18096a922: add rdx, r11
    rdx = v6838;

    // 0x18096a925: add rax, qword ptr [rbp - 0x150]
    rax = v2997;

    // 0x18096a94b: mov rax, qword ptr [rbp - 0x148]
    rax = v3160;

    // 0x18096a952: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5478;

    // 0x18096a956: sub rax, rcx
    rax = v6904;

    // 0x18096a95d: add rax, rcx
    rax = v6906;

    // 0x18096a994: add rax, qword ptr [rbp - 0xd8]
    rax = t136;

    // 0x18096a99b: imul rax, qword ptr [rbp - 0x60]
    rax = t137;

    // 0x18096a9a0: mov r11, qword ptr [rbp - 0x160]
    r11 = v3067;

    // 0x18096a9a7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3041;

    // 0x18096a9be: add rcx, rax
    rcx = t138;

    // 0x18096a9d3: mov r8, qword ptr [rbp - 0x78]
    r8 = v4299;

    // 0x18096a9e5: add rax, rcx
    rax = v7032;

    // 0x18096a9e8: imul rax, qword ptr [rbp - 0x48]
    rax = t139;

    // 0x18096a9ed: sub rcx, rax
    rcx = t140;

    // 0x18096a9fa: add rdx, rcx
    rdx = t141;

    // 0x18096a9fd: imul rdx, rdi
    rdx = v7056;

    // 0x18096aa0f: sub rcx, rdx
    rcx = t142;

    // 0x18096aa12: add rsi, rcx
    rsi = t143;

    // 0x18096aa19: sub rcx, rsi
    rcx = v7074;

    // 0x18096aa26: add r9, rcx
    r9 = t144;

    // 0x18096aa2d: add r8, r11
    r8 = v6983;

    // 0x18096aa30: add r8, rax
    r8 = t145;

    // 0x18096aa33: add r8, rdx
    r8 = t146;

    // 0x18096aa36: add r8, rsi
    r8 = v7132;

    // 0x18096aa39: add r8, r9
    r8 = v7140;

    // 0x18096aa46: add rax, r8
    rax = t147;

    // 0x18096aa49: add rax, qword ptr [rbp - 0x28]
    rax = t148;

    // 0x18096aa54: pop rbp
    rbp = v2057;

    // 0x1803bce7d: mov rsp, r12
    rsp = v6300;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6313;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6426;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6547;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6608;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6643;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v6686;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6920;

    // 0x1803bce8d: call r10
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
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
    *(uint8_t*)0x7fff001fee7f = t156;
    *(uint8_t*)0x7fff001fee7e = t157;
    *(uint8_t*)0x7fff001fee7d = t158;
    *(uint8_t*)0x7fff001fee7c = t159;
    *(uint8_t*)0x7fff001fee7b = t160;
    *(uint8_t*)0x7fff001fee7a = t161;
    *(uint8_t*)0x7fff001fee79 = t162;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t163;
    *(uint8_t*)0x7fff001fee26 = t164;
    *(uint8_t*)0x7fff001fee25 = t165;
    *(uint8_t*)0x7fff001fee24 = t166;
    *(uint8_t*)0x7fff001fee23 = t167;
    *(uint8_t*)0x7fff001fee22 = t168;
    *(uint8_t*)0x7fff001fee21 = t169;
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
    *(uint8_t*)0x7fff001feebf = t170;
    *(uint8_t*)0x7fff001feebe = t171;
    *(uint8_t*)0x7fff001feebd = t172;
    *(uint8_t*)0x7fff001feebc = t173;
    *(uint8_t*)0x7fff001feebb = t174;
    *(uint8_t*)0x7fff001feeba = t175;
    *(uint8_t*)0x7fff001feeb9 = t176;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t177;
    *(uint8_t*)0x7fff001feec6 = t178;
    *(uint8_t*)0x7fff001feec5 = t179;
    *(uint8_t*)0x7fff001feec4 = t180;
    *(uint8_t*)0x7fff001feec3 = t181;
    *(uint8_t*)0x7fff001feec2 = t182;
    *(uint8_t*)0x7fff001feec1 = t183;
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
    *(uint8_t*)0x7fff001feee7 = t184;
    *(uint8_t*)0x7fff001feee6 = t185;
    *(uint8_t*)0x7fff001feee5 = t186;
    *(uint8_t*)0x7fff001feee4 = t187;
    *(uint8_t*)0x7fff001feee3 = t188;
    *(uint8_t*)0x7fff001feee2 = t189;
    *(uint8_t*)0x7fff001feee1 = t190;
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
    *(uint8_t*)0x7fff001feeff = t191;
    *(uint8_t*)0x7fff001feefe = t192;
    *(uint8_t*)0x7fff001feefd = t193;
    *(uint8_t*)0x7fff001feefc = t194;
    *(uint8_t*)0x7fff001feefb = t195;
    *(uint8_t*)0x7fff001feefa = t196;
    *(uint8_t*)0x7fff001feef9 = t197;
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
    *(uint8_t*)0x7fff001fef0f = t198;
    *(uint8_t*)0x7fff001fef0e = t199;
    *(uint8_t*)0x7fff001fef0d = t200;
    *(uint8_t*)0x7fff001fef0c = t201;
    *(uint8_t*)0x7fff001fef0b = t202;
    *(uint8_t*)0x7fff001fef0a = t203;
    *(uint8_t*)0x7fff001fef09 = t204;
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
    *(uint8_t*)0x7fff001fef37 = t205;
    *(uint8_t*)0x7fff001fef36 = t206;
    *(uint8_t*)0x7fff001fef35 = t207;
    *(uint8_t*)0x7fff001fef34 = t208;
    *(uint8_t*)0x7fff001fef33 = t209;
    *(uint8_t*)0x7fff001fef32 = t210;
    *(uint8_t*)0x7fff001fef31 = t211;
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
    *(uint8_t*)0x7fff001fef67 = t212;
    *(uint8_t*)0x7fff001fef66 = t213;
    *(uint8_t*)0x7fff001fef65 = t214;
    *(uint8_t*)0x7fff001fef64 = t215;
    *(uint8_t*)0x7fff001fef63 = t216;
    *(uint8_t*)0x7fff001fef62 = t217;
    *(uint8_t*)0x7fff001fef61 = t218;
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
    *(uint8_t*)0x7fff001fef7f = t219;
    *(uint8_t*)0x7fff001fef7e = t220;
    *(uint8_t*)0x7fff001fef7d = t221;
    *(uint8_t*)0x7fff001fef7c = t222;
    *(uint8_t*)0x7fff001fef7b = t223;
    *(uint8_t*)0x7fff001fef7a = t224;
    *(uint8_t*)0x7fff001fef79 = t225;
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
    *(uint8_t*)0x7fff001fefbf = t226;
    *(uint8_t*)0x7fff001fefbe = t227;
    *(uint8_t*)0x7fff001fefbd = t228;
    *(uint8_t*)0x7fff001fefbc = t229;
    *(uint8_t*)0x7fff001fefbb = t230;
    *(uint8_t*)0x7fff001fefba = t231;
    *(uint8_t*)0x7fff001fefb9 = t232;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e15aa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b18b78: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b18b86: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180b18b9b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180969bd2: push rbp
    *(uint8_t*)0x7fff001fee37 = t226;
    *(uint8_t*)0x7fff001fee36 = t227;
    *(uint8_t*)0x7fff001fee35 = t228;
    *(uint8_t*)0x7fff001fee34 = t229;
    *(uint8_t*)0x7fff001fee33 = t230;
    *(uint8_t*)0x7fff001fee32 = t231;
    *(uint8_t*)0x7fff001fee31 = t232;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180969c01: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdcc17b9f8fefec7a;

    // 0x180969c07: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180969c14: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5a81a63b96f40aec;

    // 0x180969c17: seta byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180969c2f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5a81a63b96f40aeb;

    // 0x180969c36: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2877;

    // 0x180969c7b: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2947;

    // 0x180969c8c: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x64;
    *(uint8_t*)0x7fff001fecf6 = 0x1a;
    *(uint8_t*)0x7fff001fecf5 = 0xbc;
    *(uint8_t*)0x7fff001fecf4 = 0x15;
    *(uint8_t*)0x7fff001fecf3 = 0x43;
    *(uint8_t*)0x7fff001fecf2 = 0x9f;
    *(uint8_t*)0x7fff001fecf1 = 0xd6;
    *(uint64_t*)0x7fff001fecf0 = v2970;

    // 0x180969ca2: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2997;

    // 0x180969cad: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3016;

    // 0x180969cc6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xb1;
    *(uint8_t*)0x7fff001feda6 = 0xf1;
    *(uint8_t*)0x7fff001feda5 = 0x3e;
    *(uint8_t*)0x7fff001feda4 = 0x36;
    *(uint8_t*)0x7fff001feda3 = 0x69;
    *(uint8_t*)0x7fff001feda2 = 0xf1;
    *(uint8_t*)0x7fff001feda1 = 0x66;
    *(uint64_t*)0x7fff001feda0 = v3041;

    // 0x180969cd1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
    *(uint64_t*)0x7fff001fee20 = v3054;

    // 0x180969cd9: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v3067;

    // 0x180969ce7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t240;
    *(uint8_t*)0x7fff001fed16 = t241;
    *(uint8_t*)0x7fff001fed15 = t242;
    *(uint8_t*)0x7fff001fed14 = t243;
    *(uint8_t*)0x7fff001fed13 = t244;
    *(uint8_t*)0x7fff001fed12 = t245;
    *(uint8_t*)0x7fff001fed11 = t246;
    *(uint64_t*)0x7fff001fed10 = v3080;

    // 0x180969cf5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t247;
    *(uint8_t*)0x7fff001fed1e = t248;
    *(uint8_t*)0x7fff001fed1d = t249;
    *(uint8_t*)0x7fff001fed1c = t250;
    *(uint8_t*)0x7fff001fed1b = t251;
    *(uint8_t*)0x7fff001fed1a = t252;
    *(uint8_t*)0x7fff001fed19 = t253;
    *(uint64_t*)0x7fff001fed18 = v3093;

    // 0x180969d03: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t254;
    *(uint8_t*)0x7fff001fed0e = t255;
    *(uint8_t*)0x7fff001fed0d = t256;
    *(uint8_t*)0x7fff001fed0c = t257;
    *(uint8_t*)0x7fff001fed0b = t258;
    *(uint8_t*)0x7fff001fed0a = t259;
    *(uint8_t*)0x7fff001fed09 = t260;
    *(uint64_t*)0x7fff001fed08 = v3106;

    // 0x180969d18: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3121;

    // 0x180969d23: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3134;

    // 0x180969d31: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3147;

    // 0x180969d3f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3160;

    // 0x180969d58: movdqu xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint128_t*)0x7fff001ff040 = 0x0;

    // 0x180969dac: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v3258;

    // 0x180969de0: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3318;

    // 0x180969df5: mov dword ptr [rdi + rdx], eax
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint32_t*)0x7fff001ff03c = 0x0;

    // 0x180969e28: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t261;
    *(uint8_t*)0x7fff001fee06 = t262;
    *(uint8_t*)0x7fff001fee05 = t263;
    *(uint8_t*)0x7fff001fee04 = t264;
    *(uint8_t*)0x7fff001fee03 = t265;
    *(uint8_t*)0x7fff001fee02 = t266;
    *(uint8_t*)0x7fff001fee01 = t267;
    *(uint64_t*)0x7fff001fee00 = v3376;

    // 0x180969e71: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3490;

    // 0x180969e88: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xd1;
    *(uint8_t*)0x7fff001fed36 = 0xd4;
    *(uint8_t*)0x7fff001fed35 = 0x4f;
    *(uint8_t*)0x7fff001fed34 = 0x1f;
    *(uint8_t*)0x7fff001fed33 = 0x70;
    *(uint8_t*)0x7fff001fed32 = 0x12;
    *(uint8_t*)0x7fff001fed31 = 0x99;
    *(uint64_t*)0x7fff001fed30 = v3512;

    // 0x180969e9c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x5d;
    *(uint8_t*)0x7fff001fed3e = 0xec;
    *(uint8_t*)0x7fff001fed3d = 0x2b;
    *(uint8_t*)0x7fff001fed3c = 0x92;
    *(uint8_t*)0x7fff001fed3b = 0x97;
    *(uint8_t*)0x7fff001fed3a = 0x3e;
    *(uint8_t*)0x7fff001fed39 = 0xe0;
    *(uint64_t*)0x7fff001fed38 = v3533;

    // 0x180969ea6: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t268;
    *(uint8_t*)0x7fff001fed46 = t269;
    *(uint8_t*)0x7fff001fed45 = t270;
    *(uint8_t*)0x7fff001fed44 = t271;
    *(uint8_t*)0x7fff001fed43 = t272;
    *(uint8_t*)0x7fff001fed42 = t273;
    *(uint8_t*)0x7fff001fed41 = t274;
    *(uint64_t*)0x7fff001fed40 = v3552;

    // 0x180969eb0: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t275;
    *(uint8_t*)0x7fff001fed2e = t276;
    *(uint8_t*)0x7fff001fed2d = t277;
    *(uint8_t*)0x7fff001fed2c = t278;
    *(uint8_t*)0x7fff001fed2b = t279;
    *(uint8_t*)0x7fff001fed2a = t280;
    *(uint8_t*)0x7fff001fed29 = t281;
    *(uint64_t*)0x7fff001fed28 = v3571;

    // 0x180969eba: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xa3;
    *(uint8_t*)0x7fff001fed26 = 0x40;
    *(uint8_t*)0x7fff001fed25 = 0x7c;
    *(uint8_t*)0x7fff001fed24 = 0x5b;
    *(uint8_t*)0x7fff001fed23 = 0x56;
    *(uint8_t*)0x7fff001fed22 = 0xbb;
    *(uint8_t*)0x7fff001fed21 = 0xc4;
    *(uint64_t*)0x7fff001fed20 = v3590;

    // 0x180969ec4: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3439;

    // 0x180969eee: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x30;

    // 0x180969f02: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180969f23: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3752;

    // 0x180969f51: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x28;
    *(uint8_t*)0x7fff001fed66 = 0x6c;
    *(uint8_t*)0x7fff001fed65 = 0x6c;
    *(uint8_t*)0x7fff001fed64 = 0x96;
    *(uint8_t*)0x7fff001fed63 = 0x70;
    *(uint8_t*)0x7fff001fed62 = 0x78;
    *(uint8_t*)0x7fff001fed61 = 0x93;
    *(uint64_t*)0x7fff001fed60 = v3813;

    // 0x180969f7c: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3867;

    // 0x180969f8a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3894;

    // 0x18096a082: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x3b;
    *(uint8_t*)0x7fff001fed4e = 0xf9;
    *(uint8_t*)0x7fff001fed4d = 0x9f;
    *(uint8_t*)0x7fff001fed4c = 0xeb;
    *(uint8_t*)0x7fff001fed4b = 0xa9;
    *(uint8_t*)0x7fff001fed4a = 0xbe;
    *(uint8_t*)0x7fff001fed49 = 0xf5;
    *(uint64_t*)0x7fff001fed48 = v4172;

    // 0x18096a096: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x94;
    *(uint8_t*)0x7fff001fedc6 = 0xd8;
    *(uint8_t*)0x7fff001fedc5 = 0x3e;
    *(uint8_t*)0x7fff001fedc4 = 0xe2;
    *(uint8_t*)0x7fff001fedc3 = 0x3f;
    *(uint8_t*)0x7fff001fedc2 = 0x80;
    *(uint8_t*)0x7fff001fedc1 = 0xa4;
    *(uint64_t*)0x7fff001fedc0 = v4192;

    // 0x18096a0db: cmp r9, rax
    *(bytes<0>*)<sym> = 0x75b48a9fed554a31;

    // 0x18096a0e8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4299;

    // 0x18096a0fc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9a9ff2eec0bfbd54;

    // 0x18096a1ec: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0xd9;
    *(uint8_t*)0x7fff001fedf6 = 0x40;
    *(uint8_t*)0x7fff001fedf5 = 0x25;
    *(uint8_t*)0x7fff001fedf4 = 0xb2;
    *(uint8_t*)0x7fff001fedf3 = 0x38;
    *(uint8_t*)0x7fff001fedf2 = 0x15;
    *(uint8_t*)0x7fff001fedf1 = 0x13;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x18096a1f7: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4621;

    // 0x18096a217: and ecx, eax
    *(bytes<0>*)<sym> = t282;

    // 0x18096a21c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t283;
    *(uint8_t*)0x7fff001fedd6 = t284;
    *(uint8_t*)0x7fff001fedd5 = t285;
    *(uint8_t*)0x7fff001fedd4 = t286;
    *(uint8_t*)0x7fff001fedd3 = t287;
    *(uint8_t*)0x7fff001fedd2 = t288;
    *(uint8_t*)0x7fff001fedd1 = t289;
    *(uint64_t*)0x7fff001fedd0 = v4660;

    // 0x18096a24f: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t290;
    *(uint8_t*)0x7fff001fed5e = t291;
    *(uint8_t*)0x7fff001fed5d = t292;
    *(uint8_t*)0x7fff001fed5c = t293;
    *(uint8_t*)0x7fff001fed5b = t294;
    *(uint8_t*)0x7fff001fed5a = t295;
    *(uint8_t*)0x7fff001fed59 = t296;
    *(uint64_t*)0x7fff001fed58 = v4731;

    // 0x18096a2e2: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x18096a2fc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4933;

    // 0x18096a319: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7a0bb015f000f952;

    // 0x18096a323: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4976;

    // 0x18096a366: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x86eab3bc4046fba9;

    // 0x18096a36d: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18096a3b8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3e0be2db691f5460;

    // 0x18096a3c1: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x18096a3f6: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t297;
    *(uint8_t*)0x7fff001fed9e = t298;
    *(uint8_t*)0x7fff001fed9d = t299;
    *(uint8_t*)0x7fff001fed9c = t300;
    *(uint8_t*)0x7fff001fed9b = t301;
    *(uint8_t*)0x7fff001fed9a = t302;
    *(uint8_t*)0x7fff001fed99 = t303;
    *(uint64_t*)0x7fff001fed98 = v4931;

    // 0x18096a403: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t304;
    *(uint8_t*)0x7fff001fed96 = t305;
    *(uint8_t*)0x7fff001fed95 = t306;
    *(uint8_t*)0x7fff001fed94 = t307;
    *(uint8_t*)0x7fff001fed93 = t308;
    *(uint8_t*)0x7fff001fed92 = t309;
    *(uint8_t*)0x7fff001fed91 = t310;
    *(uint64_t*)0x7fff001fed90 = v4950;

    // 0x18096a47c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5387;

    // 0x18096a4a8: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5440;

    // 0x18096a4c0: cmp rax, rcx
    *(bytes<0>*)<sym> = t311;

    // 0x18096a4cf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5478;

    // 0x18096a515: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf0;
    *(uint64_t*)0x7fff001ff028 = v5539;

    // 0x18096a52f: cmp rbx, rax
    *(bytes<0>*)<sym> = t312;

    // 0x18096a536: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5589;

    // 0x18096a571: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001ff027 = 0x94;
    *(uint8_t*)0x7fff001ff026 = 0xd8;
    *(uint8_t*)0x7fff001ff025 = 0x3e;
    *(uint8_t*)0x7fff001ff024 = 0xe2;
    *(uint8_t*)0x7fff001ff023 = 0x3f;
    *(uint8_t*)0x7fff001ff022 = 0x80;
    *(uint8_t*)0x7fff001ff021 = 0xa4;
    *(uint64_t*)0x7fff001ff020 = v5644;

    // 0x18096a591: cmp r10, rcx
    *(bytes<0>*)<sym> = t313;

    // 0x18096a60c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t314;
    *(uint8_t*)0x7fff001fee0e = t315;
    *(uint8_t*)0x7fff001fee0d = t316;
    *(uint8_t*)0x7fff001fee0c = t317;
    *(uint8_t*)0x7fff001fee0b = t318;
    *(uint8_t*)0x7fff001fee0a = t319;
    *(uint8_t*)0x7fff001fee09 = t320;
    *(uint64_t*)0x7fff001fee08 = v5847;

    // 0x18096a63a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5922;

    // 0x18096a660: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xfc;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5971;

    // 0x18096a756: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t321;
    *(uint8_t*)0x7fff001fedee = t322;
    *(uint8_t*)0x7fff001feded = t323;
    *(uint8_t*)0x7fff001fedec = t324;
    *(uint8_t*)0x7fff001fedeb = t325;
    *(uint8_t*)0x7fff001fedea = t326;
    *(uint8_t*)0x7fff001fede9 = t327;
    *(uint64_t*)0x7fff001fede8 = v6253;

    // 0x18096a779: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t328;
    *(uint8_t*)0x7fff001fee46 = t329;
    *(uint8_t*)0x7fff001fee45 = t330;
    *(uint8_t*)0x7fff001fee44 = t331;
    *(uint8_t*)0x7fff001fee43 = t332;
    *(uint8_t*)0x7fff001fee42 = t333;
    *(uint8_t*)0x7fff001fee41 = t334;
    *(uint64_t*)0x7fff001fee40 = v5855;

    // 0x18096a781: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0xff;
    *(uint8_t*)0x7fff001fee7a = 0xfc;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6313;

    // 0x18096a7db: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t335;
    *(uint8_t*)0x7fff001feebe = t336;
    *(uint8_t*)0x7fff001feebd = t337;
    *(uint8_t*)0x7fff001feebc = t338;
    *(uint8_t*)0x7fff001feebb = t339;
    *(uint8_t*)0x7fff001feeba = t340;
    *(uint8_t*)0x7fff001feeb9 = t341;
    *(uint64_t*)0x7fff001feeb8 = v6426;

    // 0x18096a82f: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t342;
    *(uint8_t*)0x7fff001feec6 = t343;
    *(uint8_t*)0x7fff001feec5 = t344;
    *(uint8_t*)0x7fff001feec4 = t345;
    *(uint8_t*)0x7fff001feec3 = t346;
    *(uint8_t*)0x7fff001feec2 = t347;
    *(uint8_t*)0x7fff001feec1 = t348;
    *(uint64_t*)0x7fff001feec0 = v6547;

    // 0x18096a85c: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t349;
    *(uint8_t*)0x7fff001feee6 = t350;
    *(uint8_t*)0x7fff001feee5 = t351;
    *(uint8_t*)0x7fff001feee4 = t352;
    *(uint8_t*)0x7fff001feee3 = t353;
    *(uint8_t*)0x7fff001feee2 = t354;
    *(uint8_t*)0x7fff001feee1 = t355;
    *(uint64_t*)0x7fff001feee0 = v6608;

    // 0x18096a879: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v6643;

    // 0x18096a933: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x94;
    *(uint8_t*)0x7fff001fefb6 = 0xd8;
    *(uint8_t*)0x7fff001fefb5 = 0x3e;
    *(uint8_t*)0x7fff001fefb4 = 0xe2;
    *(uint8_t*)0x7fff001fefb3 = 0x3f;
    *(uint8_t*)0x7fff001fefb2 = 0x80;
    *(uint8_t*)0x7fff001fefb1 = 0xa4;
    *(uint64_t*)0x7fff001fefb0 = v6686;

    // 0x18096a93b: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6863;

    // 0x18096a943: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6855;

    // 0x18096a960: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6920;

    // 0x18096a982: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xad;
    *(uint8_t*)0x7fff001fefde = 0x1e;
    *(uint8_t*)0x7fff001fefdd = 0x19;
    *(uint8_t*)0x7fff001fefdc = 0xdc;
    *(uint8_t*)0x7fff001fefdb = 0x7;
    *(uint8_t*)0x7fff001fefda = 0x5;
    *(uint8_t*)0x7fff001fefd9 = 0xa4;
    *(uint64_t*)0x7fff001fefd8 = v6950;

    // 0x18096a9c1: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t356;
    *(uint8_t*)0x7fff001fefe6 = t357;
    *(uint8_t*)0x7fff001fefe5 = t358;
    *(uint8_t*)0x7fff001fefe4 = t359;
    *(uint8_t*)0x7fff001fefe3 = t360;
    *(uint8_t*)0x7fff001fefe2 = t361;
    *(uint8_t*)0x7fff001fefe1 = t362;
    *(uint64_t*)0x7fff001fefe0 = v7005;

    // 0x1803bce80: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xce;
    *(uint64_t*)0x7fff001fee38 = 0x1803bce85;

    // 0x1803bce8d: call r10
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xce;
    *(uint64_t*)0x7fff001feff8 = 0x1803bce90;

    // 0x17e4: add byte ptr [rax], al
    *(uint8_t*)0x94d83ee23f80a486 = 0x32;
```
