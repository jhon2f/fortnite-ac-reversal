# Devirtualized pseudocode — chain driver_1403f550c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f550c` |
| seed | `0x15f8346f5a1812fd` |
| insns_emulated | `4000` |
| expected_insns | `961` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d1d5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 908 |
| raw mem_writes | 7020 |
| stmts after lifting | 7928 |
| constant-only writes before fold | 7167 |
| constant-only writes after fold  | 7167 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 6587 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d1d7
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v2984 - v2894)
    t3 = (v3000 + v2992)
    t4 = (v2852 + v2894)
    t5 = (v4052 ^ v4048)
    t6 = (v4054 * v4048)
    t7 = (v4065 >> 0x3c)
    t8 = (v4074 >> 0x20)
    t9 = (v4076 >> (zext<64>(extract<7:0>(v4067)) & 0x3f))
   t10 = (v4083 ^ v4061)
   t11 = (v4100 * v4048)
   t12 = (v4113 ^ v4111)
   t13 = (v4115 * v4111)
   t14 = (v4126 >> 0x3c)
   t15 = (v4135 >> 0x20)
   t16 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t17 = (v4153 ^ v4151)
   t18 = (v4155 * v4151)
   t19 = (v4166 >> 0x3c)
   t20 = (v4175 >> 0x20)
   t21 = (v4177 >> (zext<64>(extract<7:0>(v4168)) & 0x3f))
   t22 = (v4144 ^ v4122)
   t23 = (v4191 * v4111)
   t24 = (v4184 ^ v4162)
   t25 = (v4202 * v4151)
   t26 = (v4209 ^ v4107)
   t27 = (v4220 ^ v4213)
   t28 = (v4231 ^ v4229)
   t29 = (v4233 * v4229)
   t30 = (v4244 >> 0x3c)
   t31 = (v4253 >> 0x20)
   t32 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
   t33 = (v4262 ^ v4240)
   t34 = (v4269 * v4229)
   t35 = (v4276 ^ v4107)
   t36 = (v4287 ^ v4280)
   t37 = (v4198 ^ v4107)
   t38 = (v4339 + v4321)
   t39 = (v4289 | v4222)
   t40 = concat(0x0, ((v4361 == 1) ? 0x1 : 0x0))
   t41 = (v4367 ^ v4365)
   t42 = (v4369 * v4365)
   t43 = (v4380 >> 0x3c)
   t44 = (v4389 >> 0x20)
   t45 = (v4391 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
   t46 = (v4398 ^ v4376)
   t47 = (v4405 * v4365)
   t48 = (v4412 ^ v4107)
   t49 = concat(0x0, ((v4431 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4437)
   t51 = (v4462 ^ v4458)
   t52 = (v4464 * v4458)
   t53 = (v4475 >> 0x3c)
   t54 = (v4484 >> 0x20)
   t55 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t56 = (v4493 ^ v4471)
   t57 = (v4509 ^ v4507)
   t58 = (v4511 * v4507)
   t59 = (v4522 >> 0x3c)
   t60 = (v4531 >> 0x20)
   t61 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t62 = (v4500 * v4458)
   t63 = (v4540 ^ v4518)
   t64 = (v4551 * v4507)
   t65 = (v4558 ^ v4547)
   t66 = (v4571 ^ v4569)
   t67 = (v4573 * v4569)
   t68 = (v4584 >> 0x3c)
   t69 = (v4593 >> 0x20)
   t70 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t71 = (v4609 ^ v4562)
   t72 = (v4602 ^ v4580)
   t73 = (v4618 * v4569)
   t74 = (v4625 ^ v4547)
   t75 = (v4636 ^ v4629)
   t76 = (v4638 | v4611)
   t77 = (v4654 ^ v4652)
   t78 = (v4658 * v4652)
   t79 = (v4669 >> 0x3c)
   t80 = (v4678 >> 0x20)
   t81 = (v4680 >> (zext<64>(extract<7:0>(v4671)) & 0x3f))
   t82 = (v4687 ^ v4665)
   t83 = (v4694 * v4652)
   t84 = (v4701 ^ v4547)
   t85 = (v4712 ^ v4705)
   t86 = (v4341 * v4445)
   t87 = (v4738 - v4721)
   t88 = (v4714 | v4645)
   t89 = concat(0x0, ((v4777 == 1) ? 0x1 : 0x0))
   t90 = (v4789 ^ v4787)
   t91 = (v4791 * v4787)
   t92 = (v4802 >> 0x3c)
   t93 = (v4811 >> 0x20)
   t94 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t95 = (v4820 ^ v4798)
   t96 = (v4845 * v4787)
   t97 = (v4852 ^ v4547)
   t98 = (v4882 - v4874)
   t99 = (v4892 + v4884)
  t100 = (v5190 - v4914)
  t101 = (v5594 - v4914)
  t102 = (v5638 + v5630)
  t103 = (v5811 - v5803)
  t104 = (v6036 ^ v6032)
  t105 = (v6038 * v6032)
  t106 = (v6049 >> 0x3c)
  t107 = (v6058 >> 0x20)
  t108 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
  t109 = (v6067 ^ v6045)
  t110 = (v6083 ^ v6081)
  t111 = (v6085 * v6081)
  t112 = (v6096 >> 0x3c)
  t113 = (v6105 >> 0x20)
  t114 = (v6107 >> (zext<64>(extract<7:0>(v6098)) & 0x3f))
  t115 = (v6074 * v6032)
  t116 = (v6114 ^ v6092)
  t117 = (v6125 * v6081)
  t118 = (v6132 ^ v6121)
  t119 = (v6145 ^ v6143)
  t120 = (v6147 * v6143)
  t121 = (v6158 >> 0x3c)
  t122 = (v6167 >> 0x20)
  t123 = (v6169 >> (zext<64>(extract<7:0>(v6160)) & 0x3f))
  t124 = (v6183 ^ v6136)
  t125 = (v6176 ^ v6154)
  t126 = (v6192 * v6143)
  t127 = (v6199 ^ v6121)
  t128 = (v6210 ^ v6203)
  t129 = (v6212 | v6185)
  t130 = (v6034 ^ v6226)
  t131 = (v6228 * v6226)
  t132 = (v6239 >> 0x3c)
  t133 = (v6248 >> 0x20)
  t134 = (v6250 >> (zext<64>(extract<7:0>(v6241)) & 0x3f))
  t135 = (v6257 ^ v6235)
  t136 = (v6264 * v6226)
  t137 = (v6271 ^ v6121)
  t138 = (v6282 ^ v6275)
  t139 = (v6284 | v6219)
  t140 = concat(extract<63:8>(v6219), ((v6296 == 0) ? 0x1 : 0x0))
  t141 = (v6388 - v4914)
  t142 = (v6422 + v6414)
  t143 = (v5803 + v2822)
  t144 = (v6448 + v6440)
  t145 = (v6512 - v4321)
  t146 = (v6522 + v6514)
  t147 = (v6534 * v4438)
  t148 = (v6540 + v6536)
  t149 = (v6575 + v6567)
  t150 = (v6599 + v6591)
  t151 = concat(0x0, ((v4777 == 0) ? 0x1 : 0x0))
  t152 = concat(0x0, (((v4777 == 0) ? 0x1 : 0x0) | 0x1))
  t153 = concat(0x0, ((((v4777 == 0) ? 0x1 : 0x0) | 0x1) & 0xab))
  t154 = zext<?>(v6789)
  t155 = (v6801 * v6792)
  t156 = (v6836 * v6792)
  t157 = (v6876 - v6869)
  t158 = (v6886 + v6878)
  t159 = (v6888 * v6792)
  t160 = (v6898 + v6906)
  t161 = (v6987 - v6980)
  t162 = (v6997 + v6989)
  t163 = (v6999 * v6792)
  t164 = (v7013 + v7007)
  t165 = (v7044 + v7046)
  t166 = (v7050 - v7048)
  t167 = (v7060 - v7048)
  t168 = (v7062 + v7072)
  t169 = (v7099 + v7091)
  t170 = (v6381 - v7044)
  t171 = (v7139 + v7131)
  t172 = (v7040 + v7046)
  t173 = (v7181 + v7173)
  t174 = (v7422 * v4438)
  t175 = (v7436 + v7428)
  t176 = (v7458 + v7450)
  t177 = (v7480 + v7472)
  t178 = (v7424 + v7248)
  t179 = (v7550 + v7542)
  t180 = (v7552 + v6464)
  t181 = extract<63:56>(v2048)
  t182 = extract<55:48>(v2048)
  t183 = extract<47:40>(v2048)
  t184 = extract<39:32>(v2048)
  t185 = extract<31:24>(v2048)
  t186 = extract<23:16>(v2048)
  t187 = extract<15:8>(v2048)
  t188 = extract<63:56>(v2050)
  t189 = extract<55:48>(v2050)
  t190 = extract<47:40>(v2050)
  t191 = extract<39:32>(v2050)
  t192 = extract<31:24>(v2050)
  t193 = extract<23:16>(v2050)
  t194 = extract<15:8>(v2050)
  t195 = extract<63:56>(v2054)
  t196 = extract<55:48>(v2054)
  t197 = extract<47:40>(v2054)
  t198 = extract<39:32>(v2054)
  t199 = extract<31:24>(v2054)
  t200 = extract<23:16>(v2054)
  t201 = extract<15:8>(v2054)
  t202 = extract<63:56>(v2058)
  t203 = extract<55:48>(v2058)
  t204 = extract<47:40>(v2058)
  t205 = extract<39:32>(v2058)
  t206 = extract<31:24>(v2058)
  t207 = extract<23:16>(v2058)
  t208 = extract<15:8>(v2058)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2051)
  t217 = extract<55:48>(v2051)
  t218 = extract<47:40>(v2051)
  t219 = extract<39:32>(v2051)
  t220 = extract<31:24>(v2051)
  t221 = extract<23:16>(v2051)
  t222 = extract<15:8>(v2051)
  t223 = extract<63:56>(v2053)
  t224 = extract<55:48>(v2053)
  t225 = extract<47:40>(v2053)
  t226 = extract<39:32>(v2053)
  t227 = extract<31:24>(v2053)
  t228 = extract<23:16>(v2053)
  t229 = extract<15:8>(v2053)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2057)
  t238 = extract<55:48>(v2057)
  t239 = extract<47:40>(v2057)
  t240 = extract<39:32>(v2057)
  t241 = extract<31:24>(v2057)
  t242 = extract<23:16>(v2057)
  t243 = extract<15:8>(v2057)
  t244 = extract<63:56>(v2403)
  t245 = extract<55:48>(v2403)
  t246 = extract<47:40>(v2403)
  t247 = extract<39:32>(v2403)
  t248 = extract<31:24>(v2403)
  t249 = extract<23:16>(v2403)
  t250 = extract<15:8>(v2403)
  t251 = extract<63:56>(v2059)
  t252 = extract<55:48>(v2059)
  t253 = extract<47:40>(v2059)
  t254 = extract<39:32>(v2059)
  t255 = extract<31:24>(v2059)
  t256 = extract<23:16>(v2059)
  t257 = extract<15:8>(v2059)
  t258 = extract<63:56>(v2049)
  t259 = extract<55:48>(v2049)
  t260 = extract<47:40>(v2049)
  t261 = extract<39:32>(v2049)
  t262 = extract<31:24>(v2049)
  t263 = extract<23:16>(v2049)
  t264 = extract<15:8>(v2049)
  t265 = extract<63:56>(v2835)
  t266 = extract<55:48>(v2835)
  t267 = extract<47:40>(v2835)
  t268 = extract<39:32>(v2835)
  t269 = extract<31:24>(v2835)
  t270 = extract<23:16>(v2835)
  t271 = extract<15:8>(v2835)
  t272 = extract<63:56>(v2894)
  t273 = extract<55:48>(v2894)
  t274 = extract<47:40>(v2894)
  t275 = extract<39:32>(v2894)
  t276 = extract<31:24>(v2894)
  t277 = extract<23:16>(v2894)
  t278 = extract<15:8>(v2894)
  t279 = extract<63:56>(v3010)
  t280 = extract<55:48>(v3010)
  t281 = extract<47:40>(v3010)
  t282 = extract<39:32>(v3010)
  t283 = extract<31:24>(v3010)
  t284 = extract<23:16>(v3010)
  t285 = extract<15:8>(v3010)
  t286 = extract<63:56>(v3039)
  t287 = extract<55:48>(v3039)
  t288 = extract<47:40>(v3039)
  t289 = extract<39:32>(v3039)
  t290 = extract<31:24>(v3039)
  t291 = extract<23:16>(v3039)
  t292 = extract<15:8>(v3039)
  t293 = extract<63:56>(v3064)
  t294 = extract<55:48>(v3064)
  t295 = extract<47:40>(v3064)
  t296 = extract<39:32>(v3064)
  t297 = extract<31:24>(v3064)
  t298 = extract<23:16>(v3064)
  t299 = extract<15:8>(v3064)
  t300 = extract<63:56>(v3105)
  t301 = extract<55:48>(v3105)
  t302 = extract<47:40>(v3105)
  t303 = extract<39:32>(v3105)
  t304 = extract<31:24>(v3105)
  t305 = extract<23:16>(v3105)
  t306 = extract<15:8>(v3105)
  t307 = extract<63:56>(v3120)
  t308 = extract<55:48>(v3120)
  t309 = extract<47:40>(v3120)
  t310 = extract<39:32>(v3120)
  t311 = extract<31:24>(v3120)
  t312 = extract<23:16>(v3120)
  t313 = extract<15:8>(v3120)
  t314 = extract<63:56>(v3133)
  t315 = extract<55:48>(v3133)
  t316 = extract<47:40>(v3133)
  t317 = extract<39:32>(v3133)
  t318 = extract<31:24>(v3133)
  t319 = extract<23:16>(v3133)
  t320 = extract<15:8>(v3133)
  t321 = extract<63:56>(v4321)
  t322 = extract<55:48>(v4321)
  t323 = extract<47:40>(v4321)
  t324 = extract<39:32>(v4321)
  t325 = extract<31:24>(v4321)
  t326 = extract<23:16>(v4321)
  t327 = extract<15:8>(v4321)
  t328 = (v4416 - v4423)
  t329 = (extract<31:0>(v4435) & extract<31:0>(v4363))
  t330 = extract<63:56>(v4438)
  t331 = extract<55:48>(v4438)
  t332 = extract<47:40>(v4438)
  t333 = extract<39:32>(v4438)
  t334 = extract<31:24>(v4437)
  t335 = extract<23:16>(v4437)
  t336 = extract<15:8>(v4437)
  t337 = ((v4777 == 0) ? 0x1 : 0x0)
  t338 = extract<63:56>(v4856)
  t339 = extract<55:48>(v4856)
  t340 = extract<47:40>(v4856)
  t341 = extract<39:32>(v4856)
  t342 = extract<31:24>(v4856)
  t343 = extract<23:16>(v4856)
  t344 = extract<15:8>(v4856)
  t345 = extract<63:56>(v4914)
  t346 = extract<55:48>(v4914)
  t347 = extract<47:40>(v4914)
  t348 = extract<39:32>(v4914)
  t349 = extract<31:24>(v4914)
  t350 = extract<23:16>(v4914)
  t351 = extract<15:8>(v4914)
  t352 = extract<63:56>(v6464)
  t353 = extract<55:48>(v6464)
  t354 = extract<47:40>(v6464)
  t355 = extract<39:32>(v6464)
  t356 = extract<31:24>(v6464)
  t357 = extract<23:16>(v6464)
  t358 = extract<15:8>(v6464)
  t359 = extract<63:56>(v6733)
  t360 = extract<55:48>(v6733)
  t361 = extract<47:40>(v6733)
  t362 = extract<39:32>(v6733)
  t363 = extract<31:24>(v6733)
  t364 = extract<23:16>(v6733)
  t365 = extract<15:8>(v6733)
  t366 = ((((v4777 == 0) ? 0x1 : 0x0) | 0x1) & 0xab)
  t367 = zext<?>(v6788)
  t368 = extract<63:56>(v6813)
  t369 = extract<55:48>(v6813)
  t370 = extract<47:40>(v6813)
  t371 = extract<39:32>(v6813)
  t372 = extract<31:24>(v6813)
  t373 = extract<23:16>(v6813)
  t374 = extract<15:8>(v6813)
  t375 = extract<63:56>(v6848)
  t376 = extract<55:48>(v6848)
  t377 = extract<47:40>(v6848)
  t378 = extract<39:32>(v6848)
  t379 = extract<31:24>(v6848)
  t380 = extract<23:16>(v6848)
  t381 = extract<15:8>(v6848)
  t382 = extract<63:56>(v6910)
  t383 = extract<55:48>(v6910)
  t384 = extract<47:40>(v6910)
  t385 = extract<39:32>(v6910)
  t386 = extract<31:24>(v6910)
  t387 = extract<23:16>(v6910)
  t388 = extract<15:8>(v6910)
  t389 = extract<63:56>(v7021)
  t390 = extract<55:48>(v7021)
  t391 = extract<47:40>(v7021)
  t392 = extract<39:32>(v7021)
  t393 = extract<31:24>(v7021)
  t394 = extract<23:16>(v7021)
  t395 = extract<15:8>(v7021)
  t396 = extract<63:56>(v7197)
  t397 = extract<55:48>(v7197)
  t398 = extract<47:40>(v7197)
  t399 = extract<39:32>(v7197)
  t400 = extract<31:24>(v7197)
  t401 = extract<23:16>(v7197)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14188aec9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14099679c: mov rbp, rsp
    rbp = v2800;

    // 0x1409967a6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409967ae: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409967ba: mov r8, qword ptr [r12 + 0x1a9]
    r8 = v2761;

    // 0x1409967dc: setb bl
    rbx = t1;

    // 0x1409967f5: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x140996825: mov r11, rsi
    r11 = v2892;

    // 0x14099683f: mov r10, rsi
    r10 = v2968;

    // 0x140996849: mov rdi, rax
    rdi = v2972;

    // 0x14099684f: sub rdi, rdx
    rdi = v2976;

    // 0x140996852: sub rdi, r9
    rdi = t2;

    // 0x14099685f: add rsi, rdi
    rsi = t3;

    // 0x140996862: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14099686e: add rcx, r9
    rcx = t4;

    // 0x140996871: add rcx, rdx
    rcx = v3023;

    // 0x140996874: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140996881: add rcx, rsi
    rcx = v3031;

    // 0x140996884: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140996893: mov rdx, qword ptr [r12 + 0x90]
    rdx = v2267;

    // 0x14099689f: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1409968a7: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1409968b3: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1409968c2: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1409968ca: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1409968d6: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1409968f1: mov rsi, qword ptr [r12 + 0x1a1]
    rsi = v2746;

    // 0x140996922: mov rsi, rax
    rsi = v3196;

    // 0x140996935: or bl, r10b
    rbx = t1;

    // 0x14099693f: imul rsi, rdi
    rsi = v3216;

    // 0x14099698c: sub rax, rsi
    rax = v3328;

    // 0x14099699f: add rdi, rsi
    rdi = v3354;

    // 0x1409969a6: add rdi, rcx
    rdi = v3362;

    // 0x1409969b2: mov rdx, r9
    rdx = v3118;

    // 0x1409969ca: mov r13, r14
    r13 = v3429;

    // 0x1409969dc: add r13, rax
    r13 = v3442;

    // 0x1409969e6: mov r8, rdi
    r8 = v3465;

    // 0x1409969ed: add r8, r13
    r8 = v3457;

    // 0x140996a34: mov rsi, rcx
    rsi = v3495;

    // 0x140996a8d: mov rax, qword ptr [rbp - 0x68]
    rax = v3118;

    // 0x140996aa0: mov rdx, rcx
    rdx = v3495;

    // 0x140996b3a: mov r14, qword ptr [rbp - 0x60]
    r14 = v2848;

    // 0x140996b48: mov r10, rcx
    r10 = v4001;

    // 0x140996b5c: mov r12, qword ptr [rbp - 0x38]
    r12 = v3120;

    // 0x140996b60: mov rsi, r12
    rsi = v4050;

    // 0x140996b63: xor rsi, rdx
    rsi = t5;

    // 0x140996b66: imul rsi, rdx
    rsi = t6;

    // 0x140996b6a: mov rcx, rsi
    rcx = v4061;

    // 0x140996b6d: shr rcx, 0x3c
    rcx = t7;

    // 0x140996b71: mov r8, rsi
    r8 = v4061;

    // 0x140996b74: shr r8, 0x20
    r8 = t8;

    // 0x140996b78: shr r8, cl
    r8 = t9;

    // 0x140996b88: xor r8, rsi
    r8 = t10;

    // 0x140996b8b: imul r8, rdx
    r8 = t11;

    // 0x140996b99: mov rdx, r12
    rdx = v4050;

    // 0x140996b9c: xor rdx, rax
    rdx = t12;

    // 0x140996b9f: imul rdx, rax
    rdx = t13;

    // 0x140996ba3: mov rcx, rdx
    rcx = v4122;

    // 0x140996ba6: shr rcx, 0x3c
    rcx = t14;

    // 0x140996baa: mov r11, rdx
    r11 = v4122;

    // 0x140996bad: shr r11, 0x20
    r11 = t15;

    // 0x140996bb1: shr r11, cl
    r11 = t16;

    // 0x140996bbe: mov rdi, r12
    rdi = v4050;

    // 0x140996bc1: xor rdi, rsi
    rdi = t17;

    // 0x140996bc4: imul rdi, rsi
    rdi = t18;

    // 0x140996bc8: mov rcx, rdi
    rcx = v4162;

    // 0x140996bcb: shr rcx, 0x3c
    rcx = t19;

    // 0x140996bcf: mov r9, rdi
    r9 = v4162;

    // 0x140996bd2: shr r9, 0x20
    r9 = t20;

    // 0x140996bd6: shr r9, cl
    r9 = t21;

    // 0x140996bd9: xor r11, rdx
    r11 = t22;

    // 0x140996bdc: imul r11, rax
    r11 = t23;

    // 0x140996be0: xor r9, rdi
    r9 = t24;

    // 0x140996be3: imul r9, rsi
    r9 = t25;

    // 0x140996be7: xor r9, r8
    r9 = t26;

    // 0x140996bf4: xor rax, r9
    rax = t27;

    // 0x140996c01: mov rsi, r12
    rsi = v4050;

    // 0x140996c04: xor rsi, rdx
    rsi = t28;

    // 0x140996c07: imul rsi, rdx
    rsi = t29;

    // 0x140996c0b: mov rcx, rsi
    rcx = v4240;

    // 0x140996c0e: shr rcx, 0x3c
    rcx = t30;

    // 0x140996c12: mov rdi, rsi
    rdi = v4240;

    // 0x140996c15: shr rdi, 0x20
    rdi = t31;

    // 0x140996c19: shr rdi, cl
    rdi = t32;

    // 0x140996c1c: xor rdi, rsi
    rdi = t33;

    // 0x140996c1f: imul rdi, rdx
    rdi = t34;

    // 0x140996c23: xor rdi, r8
    rdi = t35;

    // 0x140996c30: xor rcx, rdi
    rcx = t36;

    // 0x140996c33: mov r15, qword ptr [rbp - 0x50]
    r15 = v2892;

    // 0x140996c3b: add rbx, r10
    rbx = v4035;

    // 0x140996c45: xor r11, r8
    r11 = t37;

    // 0x140996c56: add rdi, r11
    rdi = t38;

    // 0x140996c5b: or rcx, rax
    rcx = t39;

    // 0x140996c5e: sete dl
    rdx = t40;

    // 0x140996c6b: mov r9, r12
    r9 = v4050;

    // 0x140996c6e: xor r9, rax
    r9 = t41;

    // 0x140996c71: imul r9, rax
    r9 = t42;

    // 0x140996c75: mov rcx, r9
    rcx = v4376;

    // 0x140996c78: shr rcx, 0x3c
    rcx = t43;

    // 0x140996c7c: mov rsi, r9
    rsi = v4376;

    // 0x140996c7f: shr rsi, 0x20
    rsi = t44;

    // 0x140996c83: shr rsi, cl
    rsi = t45;

    // 0x140996c86: xor rsi, r9
    rsi = t46;

    // 0x140996c89: imul rsi, rax
    rsi = t47;

    // 0x140996c8d: xor rsi, r8
    rsi = t48;

    // 0x140996ca2: sete al
    rax = t49;

    // 0x140996ca5: and eax, edx
    rax = t50;

    // 0x140996ca7: mov r10, rax
    r10 = v4438;

    // 0x140996cb8: mov r11, qword ptr [rbp - 0x10]
    r11 = v3039;

    // 0x140996cbc: mov rsi, r11
    rsi = v4460;

    // 0x140996cbf: xor rsi, rdx
    rsi = t51;

    // 0x140996cc2: imul rsi, rdx
    rsi = t52;

    // 0x140996cc6: mov rcx, rsi
    rcx = v4471;

    // 0x140996cc9: shr rcx, 0x3c
    rcx = t53;

    // 0x140996ccd: mov rax, rsi
    rax = v4471;

    // 0x140996cd0: shr rax, 0x20
    rax = t54;

    // 0x140996cd4: shr rax, cl
    rax = t55;

    // 0x140996cd7: xor rax, rsi
    rax = t56;

    // 0x140996ce4: mov r9, r11
    r9 = v4460;

    // 0x140996ce7: xor r9, r8
    r9 = t57;

    // 0x140996cea: imul r9, r8
    r9 = t58;

    // 0x140996cee: mov rcx, r9
    rcx = v4518;

    // 0x140996cf1: shr rcx, 0x3c
    rcx = t59;

    // 0x140996cf5: mov rsi, r9
    rsi = v4518;

    // 0x140996cf8: shr rsi, 0x20
    rsi = t60;

    // 0x140996cfc: shr rsi, cl
    rsi = t61;

    // 0x140996cff: imul rax, rdx
    rax = t62;

    // 0x140996d03: xor rsi, r9
    rsi = t63;

    // 0x140996d06: imul rsi, r8
    rsi = t64;

    // 0x140996d0a: xor rsi, rax
    rsi = t65;

    // 0x140996d17: mov r8, r11
    r8 = v4460;

    // 0x140996d1a: xor r8, rdx
    r8 = t66;

    // 0x140996d1d: imul r8, rdx
    r8 = t67;

    // 0x140996d21: mov rcx, r8
    rcx = v4580;

    // 0x140996d24: shr rcx, 0x3c
    rcx = t68;

    // 0x140996d28: mov r9, r8
    r9 = v4580;

    // 0x140996d2b: shr r9, 0x20
    r9 = t69;

    // 0x140996d2f: shr r9, cl
    r9 = t70;

    // 0x140996d3c: xor rcx, rsi
    rcx = t71;

    // 0x140996d3f: xor r9, r8
    r9 = t72;

    // 0x140996d42: imul r9, rdx
    r9 = t73;

    // 0x140996d46: xor r9, rax
    r9 = t74;

    // 0x140996d53: xor rsi, r9
    rsi = t75;

    // 0x140996d56: or rsi, rcx
    rsi = t76;

    // 0x140996d63: mov r8, r11
    r8 = v4460;

    // 0x140996d66: mov r12, r11
    r12 = v4460;

    // 0x140996d69: xor r8, rdx
    r8 = t77;

    // 0x140996d6c: imul r8, rdx
    r8 = t78;

    // 0x140996d70: mov rcx, r8
    rcx = v4665;

    // 0x140996d73: shr rcx, 0x3c
    rcx = t79;

    // 0x140996d77: mov r9, r8
    r9 = v4665;

    // 0x140996d7a: shr r9, 0x20
    r9 = t80;

    // 0x140996d7e: shr r9, cl
    r9 = t81;

    // 0x140996d81: xor r9, r8
    r9 = t82;

    // 0x140996d84: imul r9, rdx
    r9 = t83;

    // 0x140996d88: xor r9, rax
    r9 = t84;

    // 0x140996d95: xor rcx, r9
    rcx = t85;

    // 0x140996d98: imul rdi, r10
    rdi = t86;

    // 0x140996d9c: mov r11, r15
    r11 = v4296;

    // 0x140996da2: mov r10, r14
    r10 = v4010;

    // 0x140996db2: sub rdx, rdi
    rdx = t87;

    // 0x140996dc7: or rcx, rsi
    rcx = t88;

    // 0x140996dca: sete r8b
    r8 = t89;

    // 0x140996dce: mov r9, r8
    r9 = v4779;

    // 0x140996ddf: mov r8, r12
    r8 = v4656;

    // 0x140996de2: xor r8, rsi
    r8 = t90;

    // 0x140996de5: imul r8, rsi
    r8 = t91;

    // 0x140996de9: mov rcx, r8
    rcx = v4798;

    // 0x140996dec: shr rcx, 0x3c
    rcx = t92;

    // 0x140996df0: mov rbx, r8
    rbx = v4798;

    // 0x140996df3: shr rbx, 0x20
    rbx = t93;

    // 0x140996df7: shr rbx, cl
    rbx = t94;

    // 0x140996e01: xor rbx, r8
    rbx = t95;

    // 0x140996e04: imul rbx, rsi
    rbx = t96;

    // 0x140996e08: xor rbx, rax
    rbx = t97;

    // 0x140996e12: add rdx, rdi
    rdx = v4721;

    // 0x140996e15: mov rax, rbx
    rax = v4856;

    // 0x140996e18: sub rax, rdx
    rax = t98;

    // 0x140996e25: add rcx, rax
    rcx = t99;

    // 0x140996e2c: add rcx, rdx
    rcx = v4874;

    // 0x140996e2f: mov r14, rcx
    r14 = v4906;

    // 0x140996e3c: mov r9, qword ptr [rbp - 0x20]
    r9 = v3077;

    // 0x140996e40: mov rsi, r9
    rsi = v4918;

    // 0x140996e4a: mov rcx, rsi
    rcx = v4929;

    // 0x140996e51: mov rax, rsi
    rax = v4929;

    // 0x140996e68: mov r8, r9
    r8 = v4918;

    // 0x140996e72: mov rcx, r8
    rcx = v4976;

    // 0x140996e79: mov rsi, r8
    rsi = v4976;

    // 0x140996e9b: mov rdi, r9
    rdi = v4918;

    // 0x140996ea5: mov rcx, rdi
    rcx = v5038;

    // 0x140996eac: mov r8, rdi
    r8 = v5038;

    // 0x140996ee7: mov r8, r9
    r8 = v4918;

    // 0x140996ef1: mov rcx, r8
    rcx = v5121;

    // 0x140996ef8: mov rdi, r8
    rdi = v5121;

    // 0x140996f1c: mov rbx, r10
    rbx = v4729;

    // 0x140996f1f: mov r12, qword ptr [rbp - 0x28]
    r12 = v2970;

    // 0x140996f30: sub rsi, r14
    rsi = t100;

    // 0x140996f3e: mov r13, rsi
    r13 = v5213;

    // 0x140996f51: mov r11, qword ptr [rbp - 0x30]
    r11 = v3146;

    // 0x140996f55: mov r9, r11
    r9 = v5230;

    // 0x140996f5f: mov rcx, r9
    rcx = v5241;

    // 0x140996f66: mov rdi, r9
    rdi = v5241;

    // 0x140996f7a: mov r10, r11
    r10 = v5230;

    // 0x140996f84: mov rcx, r10
    rcx = v5281;

    // 0x140996f8b: mov rdx, r10
    rdx = v5281;

    // 0x140996fbd: mov r8, r11
    r8 = v5230;

    // 0x140996fc7: mov rcx, r8
    rcx = v5359;

    // 0x140996fce: mov r9, r8
    r9 = v5359;

    // 0x140996ff9: mov r9, r11
    r9 = v5230;

    // 0x140997003: mov rcx, r9
    rcx = v5426;

    // 0x14099700a: mov r10, r9
    r10 = v5426;

    // 0x140997042: mov rdi, r11
    rdi = v5230;

    // 0x14099704c: mov rcx, rdi
    rcx = v5516;

    // 0x140997053: mov r8, rdi
    r8 = v5516;

    // 0x140997079: mov rax, r8
    rax = v5576;

    // 0x14099707c: mov r11, r14
    r11 = v4914;

    // 0x140997083: sub rax, r14
    rax = t101;

    // 0x140997086: mov r14, r13
    r14 = v5217;

    // 0x140997090: sub rax, r13
    rax = v5609;

    // 0x14099709d: add r15, rax
    r15 = t102;

    // 0x1409970b0: mov r10, rbx
    r10 = v5179;

    // 0x1409970c8: mov r13, qword ptr [rbp - 0x58]
    r13 = v3159;

    // 0x1409970cc: mov rdi, r13
    rdi = v5684;

    // 0x1409970d6: mov rcx, rdi
    rcx = v5695;

    // 0x1409970dd: mov rdx, rdi
    rdx = v5695;

    // 0x1409970f1: mov r9, r13
    r9 = v5684;

    // 0x1409970fb: mov rcx, r9
    rcx = v5735;

    // 0x140997102: mov rsi, r9
    rsi = v5735;

    // 0x14099711f: add r14, r15
    r14 = v5648;

    // 0x140997122: add r14, r11
    r14 = v5596;

    // 0x14099712f: sub r11, r14
    r11 = t103;

    // 0x14099715a: mov r9, r13
    r9 = v5684;

    // 0x140997164: mov rcx, r9
    rcx = v5868;

    // 0x14099716b: mov r12, r9
    r12 = v5868;

    // 0x14099717f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3374;

    // 0x140997183: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4302;

    // 0x1409971b3: mov r9, r13
    r9 = v5684;

    // 0x1409971bd: mov rcx, r9
    rcx = v5955;

    // 0x1409971c4: mov r12, r9
    r12 = v5955;

    // 0x1409971f8: mov r8, qword ptr [rbp - 0x10]
    r8 = v3039;

    // 0x1409971fc: mov rax, r8
    rax = v6034;

    // 0x1409971ff: xor rax, r12
    rax = t104;

    // 0x140997202: imul rax, r12
    rax = t105;

    // 0x140997206: mov rcx, rax
    rcx = v6045;

    // 0x140997209: shr rcx, 0x3c
    rcx = t106;

    // 0x14099720d: mov r9, rax
    r9 = v6045;

    // 0x140997210: shr r9, 0x20
    r9 = t107;

    // 0x140997214: shr r9, cl
    r9 = t108;

    // 0x140997217: xor r9, rax
    r9 = t109;

    // 0x140997224: mov rdx, r8
    rdx = v6034;

    // 0x140997227: xor rdx, rdi
    rdx = t110;

    // 0x14099722a: imul rdx, rdi
    rdx = t111;

    // 0x14099722e: mov rcx, rdx
    rcx = v6092;

    // 0x140997231: shr rcx, 0x3c
    rcx = t112;

    // 0x140997235: mov rax, rdx
    rax = v6092;

    // 0x140997238: shr rax, 0x20
    rax = t113;

    // 0x14099723c: shr rax, cl
    rax = t114;

    // 0x14099723f: imul r9, r12
    r9 = t115;

    // 0x140997243: xor rax, rdx
    rax = t116;

    // 0x140997246: imul rax, rdi
    rax = t117;

    // 0x14099724a: xor rax, r9
    rax = t118;

    // 0x140997257: mov rdi, r8
    rdi = v6034;

    // 0x14099725a: xor rdi, rdx
    rdi = t119;

    // 0x14099725d: imul rdi, rdx
    rdi = t120;

    // 0x140997261: mov rcx, rdi
    rcx = v6154;

    // 0x140997264: shr rcx, 0x3c
    rcx = t121;

    // 0x140997268: mov r12, rdi
    r12 = v6154;

    // 0x14099726b: shr r12, 0x20
    r12 = t122;

    // 0x14099726f: shr r12, cl
    r12 = t123;

    // 0x14099727c: xor rcx, rax
    rcx = t124;

    // 0x14099727f: xor r12, rdi
    r12 = t125;

    // 0x140997282: imul r12, rdx
    r12 = t126;

    // 0x140997286: xor r12, r9
    r12 = t127;

    // 0x140997293: xor rax, r12
    rax = t128;

    // 0x140997296: or rax, rcx
    rax = t129;

    // 0x1409972a3: xor r8, rdx
    r8 = t130;

    // 0x1409972a6: imul r8, rdx
    r8 = t131;

    // 0x1409972aa: mov rcx, r8
    rcx = v6235;

    // 0x1409972ad: shr rcx, 0x3c
    rcx = t132;

    // 0x1409972b1: mov rdi, r8
    rdi = v6235;

    // 0x1409972b4: shr rdi, 0x20
    rdi = t133;

    // 0x1409972b8: shr rdi, cl
    rdi = t134;

    // 0x1409972bb: xor rdi, r8
    rdi = t135;

    // 0x1409972be: imul rdi, rdx
    rdi = t136;

    // 0x1409972c2: xor rdi, r9
    rdi = t137;

    // 0x1409972cf: xor rcx, rdi
    rcx = t138;

    // 0x1409972d2: or rcx, rax
    rcx = t139;

    // 0x1409972d5: setne al
    rax = t140;

    // 0x1409972f1: mov rcx, r13
    rcx = v6330;

    // 0x1409972f8: mov r10, r13
    r10 = v6330;

    // 0x140997305: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6019;

    // 0x140997315: mov rax, r10
    rax = v6381;

    // 0x140997318: sub rax, qword ptr [rbp - 0x80]
    rax = t141;

    // 0x14099731c: sub rax, qword ptr [rbp - 0x88]
    rax = v6390;

    // 0x140997323: sub rax, r15
    rax = v6398;

    // 0x140997326: sub rax, r11
    rax = v6406;

    // 0x140997333: add rcx, rax
    rcx = t142;

    // 0x140997336: add r14, qword ptr [rbp - 0x70]
    r14 = t143;

    // 0x14099733a: add r14, r11
    r14 = v6432;

    // 0x140997347: add rax, r14
    rax = t144;

    // 0x14099734e: mov r8, rdi
    r8 = v6363;

    // 0x140997351: add rax, rcx
    rax = v6450;

    // 0x140997366: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3174;

    // 0x14099736d: sub rax, r15
    rax = v6485;

    // 0x14099737d: mov rax, qword ptr [rbp - 0x90]
    rax = v4856;

    // 0x140997384: sub rax, qword ptr [rbp - 0x40]
    rax = t145;

    // 0x140997392: add rsi, rax
    rsi = t146;

    // 0x140997395: mov r9, rsi
    r9 = v6524;

    // 0x1409973a2: imul rsi, qword ptr [rbp - 0x38]
    rsi = t147;

    // 0x1409973b1: add rax, rsi
    rax = t148;

    // 0x1409973b4: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4748;

    // 0x1409973c3: sub rsi, rax
    rsi = v6536;

    // 0x1409973d0: add r13, rsi
    r13 = t149;

    // 0x1409973d3: mov r14, qword ptr [rbp - 0x50]
    r14 = v4827;

    // 0x1409973db: sub rsi, r13
    rsi = v6567;

    // 0x1409973e8: add rbx, rsi
    rbx = t150;

    // 0x1409973eb: mov rax, qword ptr [rbp - 0x48]
    rax = v5200;

    // 0x1409973f3: or rax, qword ptr [rbp - 0x20]
    rax = v5821;

    // 0x1409973f7: mov r11, rax
    r11 = v6615;

    // 0x1409973fa: or rax, rdi
    rax = v6550;

    // 0x1409973fd: or rax, r14
    rax = v6585;

    // 0x140997408: or r14, rdi
    r14 = v6550;

    // 0x14099740f: mov r9, r8
    r9 = v6462;

    // 0x140997416: or r11, r8
    r11 = v6462;

    // 0x140997419: mov r8, qword ptr [rbp - 0x28]
    r8 = v5547;

    // 0x14099741d: or r11, r8
    r11 = v6684;

    // 0x140997420: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2835;

    // 0x140997427: sub rcx, r15
    rcx = v6693;

    // 0x14099742a: sub rcx, r14
    rcx = v6695;

    // 0x14099742d: add r14, r15
    r14 = v6492;

    // 0x140997434: add rcx, r14
    rcx = v6711;

    // 0x140997437: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x14099743e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6464;

    // 0x14099744b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2848;

    // 0x14099745a: mov dil, byte ptr [rbp - 1]
    rdi = t151;

    // 0x14099745e: or dil, r14b
    rdi = t152;

    // 0x140997461: and dil, cl
    rdi = t153;

    // 0x140997464: movzx ecx, dil
    rcx = t154;

    // 0x140997468: or rcx, r11
    rcx = v6790;

    // 0x14099746b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3010;

    // 0x140997472: sub rdi, r15
    rdi = v6799;

    // 0x140997475: imul rdi, rcx
    rdi = t155;

    // 0x140997479: add rdi, r15
    rdi = v6809;

    // 0x140997481: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3118;

    // 0x140997485: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3064;

    // 0x14099748c: sub r11, rdi
    r11 = v6834;

    // 0x14099748f: imul r11, rcx
    r11 = t156;

    // 0x140997493: add r11, rdi
    r11 = v6844;

    // 0x1409974ab: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3105;

    // 0x1409974b2: sub r15, r11
    r15 = t157;

    // 0x1409974bf: add r14, r15
    r14 = t158;

    // 0x1409974cf: imul r14, rcx
    r14 = t159;

    // 0x1409974d3: add r15, r14
    r15 = t160;

    // 0x1409974de: or rax, r9
    rax = v6664;

    // 0x1409974e1: or rax, r8
    rax = v6684;

    // 0x1409974e4: mov r11, rdi
    r11 = v6832;

    // 0x1409974e7: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4001;

    // 0x1409974f5: add r11, rdi
    r11 = v6945;

    // 0x14099750d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3133;

    // 0x140997514: sub r14, rax
    r14 = t161;

    // 0x140997521: add r11, r14
    r11 = t162;

    // 0x140997524: imul r11, rcx
    r11 = t163;

    // 0x140997535: add rcx, r11
    rcx = t164;

    // 0x140997540: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4321;

    // 0x140997544: mov r9, qword ptr [rbp - 0x48]
    r9 = v6638;

    // 0x140997548: lea rax, [rdi + r9]
    rax = v7040;

    // 0x14099754c: mov r14, qword ptr [rbp - 0x70]
    r14 = v2822;

    // 0x140997550: lea rcx, [rax + r14]
    rcx = t165;

    // 0x14099755e: sub r11, rcx
    r11 = t166;

    // 0x140997561: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2894;

    // 0x140997568: sub r15, rcx
    r15 = t167;

    // 0x140997578: add r15, rcx
    r15 = t168;

    // 0x14099757f: sub r15, r11
    r15 = v7079;

    // 0x14099758c: add rcx, r15
    rcx = t169;

    // 0x14099758f: sub r10, rax
    r10 = t170;

    // 0x140997592: mov r8, qword ptr [rbp - 0x20]
    r8 = v5821;

    // 0x14099759a: sub r10, r11
    r10 = v7109;

    // 0x14099759d: sub r10, rcx
    r10 = v7123;

    // 0x1409975aa: add rax, r10
    rax = t171;

    // 0x1409975ad: add rdi, r14
    rdi = t172;

    // 0x1409975b0: add rdi, r9
    rdi = v7149;

    // 0x1409975b3: add rdi, r11
    rdi = v7157;

    // 0x1409975b6: add rdi, rcx
    rdi = v7165;

    // 0x1409975c3: add rcx, rdi
    rcx = t173;

    // 0x1409975c6: mov r15, qword ptr [rbp - 0x18]
    r15 = v6462;

    // 0x1409975ce: add rcx, rax
    rcx = v7183;

    // 0x1409975ea: mov r11, qword ptr [rbp - 0x78]
    r11 = v3092;

    // 0x14099761a: add rdi, r9
    rdi = v7276;

    // 0x140997627: mov rax, rdi
    rax = v7278;

    // 0x140997675: mov rax, rdi
    rax = v7340;

    // 0x140997684: mov rax, rdi
    rax = v7340;

    // 0x1409976aa: imul rax, qword ptr [rbp - 0x38]
    rax = t174;

    // 0x1409976af: sub rsi, rbx
    rsi = v6591;

    // 0x1409976bc: add rcx, rsi
    rcx = t175;

    // 0x1409976c4: sub rsi, rcx
    rsi = v7428;

    // 0x1409976d1: add rdi, rsi
    rdi = t176;

    // 0x1409976d8: sub rsi, rdi
    rsi = v7450;

    // 0x1409976e5: add r9, rsi
    r9 = t177;

    // 0x1409976ec: add rax, r11
    rax = t178;

    // 0x1409976ef: add rax, qword ptr [rbp - 0x58]
    rax = v7494;

    // 0x1409976f3: add rax, r13
    rax = v7502;

    // 0x1409976f6: add rax, rbx
    rax = v7510;

    // 0x1409976f9: add rax, rcx
    rax = v7518;

    // 0x1409976fc: add rax, rdi
    rax = v7526;

    // 0x1409976ff: add rax, r9
    rax = v7534;

    // 0x14099770c: add rcx, rax
    rcx = t179;

    // 0x14099770f: add rcx, qword ptr [rbp - 0x10]
    rcx = t180;

    // 0x14099771a: pop rbp
    rbp = v2057;

    // 0x1403db6e3: mov rsp, r12
    rsp = v6731;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6723;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6813;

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
    rsi = v6848;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6910;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6959;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7021;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403db6f3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t181;
    *(uint8_t*)0x7fff001fee4e = t182;
    *(uint8_t*)0x7fff001fee4d = t183;
    *(uint8_t*)0x7fff001fee4c = t184;
    *(uint8_t*)0x7fff001fee4b = t185;
    *(uint8_t*)0x7fff001fee4a = t186;
    *(uint8_t*)0x7fff001fee49 = t187;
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
    *(uint8_t*)0x7fff001fee77 = t188;
    *(uint8_t*)0x7fff001fee76 = t189;
    *(uint8_t*)0x7fff001fee75 = t190;
    *(uint8_t*)0x7fff001fee74 = t191;
    *(uint8_t*)0x7fff001fee73 = t192;
    *(uint8_t*)0x7fff001fee72 = t193;
    *(uint8_t*)0x7fff001fee71 = t194;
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
    *(uint8_t*)0x7fff001fee97 = t195;
    *(uint8_t*)0x7fff001fee96 = t196;
    *(uint8_t*)0x7fff001fee95 = t197;
    *(uint8_t*)0x7fff001fee94 = t198;
    *(uint8_t*)0x7fff001fee93 = t199;
    *(uint8_t*)0x7fff001fee92 = t200;
    *(uint8_t*)0x7fff001fee91 = t201;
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
    *(uint8_t*)0x7fff001feecf = t202;
    *(uint8_t*)0x7fff001feece = t203;
    *(uint8_t*)0x7fff001feecd = t204;
    *(uint8_t*)0x7fff001feecc = t205;
    *(uint8_t*)0x7fff001feecb = t206;
    *(uint8_t*)0x7fff001feeca = t207;
    *(uint8_t*)0x7fff001feec9 = t208;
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
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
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
    *(uint8_t*)0x7fff001fef2f = t216;
    *(uint8_t*)0x7fff001fef2e = t217;
    *(uint8_t*)0x7fff001fef2d = t218;
    *(uint8_t*)0x7fff001fef2c = t219;
    *(uint8_t*)0x7fff001fef2b = t220;
    *(uint8_t*)0x7fff001fef2a = t221;
    *(uint8_t*)0x7fff001fef29 = t222;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t223;
    *(uint8_t*)0x7fff001fef3e = t224;
    *(uint8_t*)0x7fff001fef3d = t225;
    *(uint8_t*)0x7fff001fef3c = t226;
    *(uint8_t*)0x7fff001fef3b = t227;
    *(uint8_t*)0x7fff001fef3a = t228;
    *(uint8_t*)0x7fff001fef39 = t229;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t230;
    *(uint8_t*)0x7fff001fef46 = t231;
    *(uint8_t*)0x7fff001fef45 = t232;
    *(uint8_t*)0x7fff001fef44 = t233;
    *(uint8_t*)0x7fff001fef43 = t234;
    *(uint8_t*)0x7fff001fef42 = t235;
    *(uint8_t*)0x7fff001fef41 = t236;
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
    *(uint8_t*)0x7fff001fef67 = t237;
    *(uint8_t*)0x7fff001fef66 = t238;
    *(uint8_t*)0x7fff001fef65 = t239;
    *(uint8_t*)0x7fff001fef64 = t240;
    *(uint8_t*)0x7fff001fef63 = t241;
    *(uint8_t*)0x7fff001fef62 = t242;
    *(uint8_t*)0x7fff001fef61 = t243;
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
    *(uint8_t*)0x7fff001fef97 = t244;
    *(uint8_t*)0x7fff001fef96 = t245;
    *(uint8_t*)0x7fff001fef95 = t246;
    *(uint8_t*)0x7fff001fef94 = t247;
    *(uint8_t*)0x7fff001fef93 = t248;
    *(uint8_t*)0x7fff001fef92 = t249;
    *(uint8_t*)0x7fff001fef91 = t250;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t251;
    *(uint8_t*)0x7fff001fef9e = t252;
    *(uint8_t*)0x7fff001fef9d = t253;
    *(uint8_t*)0x7fff001fef9c = t254;
    *(uint8_t*)0x7fff001fef9b = t255;
    *(uint8_t*)0x7fff001fef9a = t256;
    *(uint8_t*)0x7fff001fef99 = t257;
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
    *(uint8_t*)0x7fff001fefb7 = t258;
    *(uint8_t*)0x7fff001fefb6 = t259;
    *(uint8_t*)0x7fff001fefb5 = t260;
    *(uint8_t*)0x7fff001fefb4 = t261;
    *(uint8_t*)0x7fff001fefb3 = t262;
    *(uint8_t*)0x7fff001fefb2 = t263;
    *(uint8_t*)0x7fff001fefb1 = t264;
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

    // 0x1403f5523: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14188aeda: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14188aef1: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v2733;

    // 0x14188af03: mov qword ptr [r12 + 0x1a1], rdx
    *(uint64_t*)0x7fff001fefe1 = v2746;

    // 0x14188af18: mov qword ptr [r12 + 0x1a9], rdx
    *(uint8_t*)0x7fff001feff0 = 0x26;
    *(uint64_t*)0x7fff001fefe9 = v2761;

    // 0x14099679b: push rbp
    *(uint8_t*)0x7fff001fee37 = t237;
    *(uint8_t*)0x7fff001fee36 = t238;
    *(uint8_t*)0x7fff001fee35 = t239;
    *(uint8_t*)0x7fff001fee34 = t240;
    *(uint8_t*)0x7fff001fee33 = t241;
    *(uint8_t*)0x7fff001fee32 = t242;
    *(uint8_t*)0x7fff001fee31 = t243;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409967aa: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x25;
    *(uint8_t*)0x7fff001fedc6 = 0xf4;
    *(uint8_t*)0x7fff001fedc5 = 0xb4;
    *(uint8_t*)0x7fff001fedc4 = 0xab;
    *(uint8_t*)0x7fff001fedc3 = 0xc1;
    *(uint8_t*)0x7fff001fedc2 = 0x4f;
    *(uint8_t*)0x7fff001fedc1 = 0x6b;
    *(uint64_t*)0x7fff001fedc0 = v2822;

    // 0x1409967b3: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t265;
    *(uint8_t*)0x7fff001fed46 = t266;
    *(uint8_t*)0x7fff001fed45 = t267;
    *(uint8_t*)0x7fff001fed44 = t268;
    *(uint8_t*)0x7fff001fed43 = t269;
    *(uint8_t*)0x7fff001fed42 = t270;
    *(uint8_t*)0x7fff001fed41 = t271;
    *(uint64_t*)0x7fff001fed40 = v2835;

    // 0x1409967d9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd9bd423a75be5341;

    // 0x1409967df: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1409967ee: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd9bd423a75be5342;

    // 0x1409967fd: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t272;
    *(uint8_t*)0x7fff001fed4e = t273;
    *(uint8_t*)0x7fff001fed4d = t274;
    *(uint8_t*)0x7fff001fed4c = t275;
    *(uint8_t*)0x7fff001fed4b = t276;
    *(uint8_t*)0x7fff001fed4a = t277;
    *(uint8_t*)0x7fff001fed49 = t278;
    *(uint64_t*)0x7fff001fed48 = v2894;

    // 0x140996828: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2892;

    // 0x140996838: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb0db7977416d6dec;

    // 0x140996867: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t279;
    *(uint8_t*)0x7fff001fed5e = t280;
    *(uint8_t*)0x7fff001fed5d = t281;
    *(uint8_t*)0x7fff001fed5c = t282;
    *(uint8_t*)0x7fff001fed5b = t283;
    *(uint8_t*)0x7fff001fed5a = t284;
    *(uint8_t*)0x7fff001fed59 = t285;
    *(uint64_t*)0x7fff001fed58 = v3010;

    // 0x140996879: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t286;
    *(uint8_t*)0x7fff001fee26 = t287;
    *(uint8_t*)0x7fff001fee25 = t288;
    *(uint8_t*)0x7fff001fee24 = t289;
    *(uint8_t*)0x7fff001fee23 = t290;
    *(uint8_t*)0x7fff001fee22 = t291;
    *(uint8_t*)0x7fff001fee21 = t292;
    *(uint64_t*)0x7fff001fee20 = v3039;

    // 0x14099688c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t293;
    *(uint8_t*)0x7fff001fed6e = t294;
    *(uint8_t*)0x7fff001fed6d = t295;
    *(uint8_t*)0x7fff001fed6c = t296;
    *(uint8_t*)0x7fff001fed6b = t297;
    *(uint8_t*)0x7fff001fed6a = t298;
    *(uint8_t*)0x7fff001fed69 = t299;
    *(uint64_t*)0x7fff001fed68 = v3064;

    // 0x14099689b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3077;

    // 0x1409968af: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3092;

    // 0x1409968bb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t300;
    *(uint8_t*)0x7fff001fed66 = t301;
    *(uint8_t*)0x7fff001fed65 = t302;
    *(uint8_t*)0x7fff001fed64 = t303;
    *(uint8_t*)0x7fff001fed63 = t304;
    *(uint8_t*)0x7fff001fed62 = t305;
    *(uint8_t*)0x7fff001fed61 = t306;
    *(uint64_t*)0x7fff001fed60 = v3105;

    // 0x1409968d2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t307;
    *(uint8_t*)0x7fff001fedfe = t308;
    *(uint8_t*)0x7fff001fedfd = t309;
    *(uint8_t*)0x7fff001fedfc = t310;
    *(uint8_t*)0x7fff001fedfb = t311;
    *(uint8_t*)0x7fff001fedfa = t312;
    *(uint8_t*)0x7fff001fedf9 = t313;
    *(uint64_t*)0x7fff001fedf8 = v3120;

    // 0x1409968de: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t314;
    *(uint8_t*)0x7fff001fed56 = t315;
    *(uint8_t*)0x7fff001fed55 = t316;
    *(uint8_t*)0x7fff001fed54 = t317;
    *(uint8_t*)0x7fff001fed53 = t318;
    *(uint8_t*)0x7fff001fed52 = t319;
    *(uint8_t*)0x7fff001fed51 = t320;
    *(uint64_t*)0x7fff001fed50 = v3133;

    // 0x1409968ed: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x59;
    *(uint8_t*)0x7fff001fee06 = 0x2e;
    *(uint8_t*)0x7fff001fee05 = 0x58;
    *(uint8_t*)0x7fff001fee04 = 0x5b;
    *(uint64_t*)0x7fff001fee00 = v3146;

    // 0x1409968f9: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3159;

    // 0x14099690b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3174;

    // 0x140996938: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2970;

    // 0x140996953: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3118;

    // 0x140996961: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x26;
    *(uint8_t*)0x7fff001fedd6 = 0xa8;
    *(uint8_t*)0x7fff001fedd5 = 0x2c;
    *(uint8_t*)0x7fff001fedd4 = 0xd3;
    *(uint8_t*)0x7fff001fedd3 = 0x4d;
    *(uint8_t*)0x7fff001fedd2 = 0xfd;
    *(uint8_t*)0x7fff001fedd1 = 0x81;
    *(uint64_t*)0x7fff001fedd0 = v2848;

    // 0x1409969a9: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3374;

    // 0x1409969b5: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3118;

    // 0x1409969d8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3442;

    // 0x140996a1f: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x140996a48: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140996a51: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140996aa9: cmp qword ptr [rbp - 0x40], r13
    *(bytes<0>*)<sym> = v3442;

    // 0x140996ab1: cmp rcx, r13
    *(bytes<0>*)<sym> = v3495;

    // 0x140996ac0: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140996ad4: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140996af4: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140996b04: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140996b4b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xb4;
    *(uint8_t*)0x7fff001fed86 = 0x73;
    *(uint8_t*)0x7fff001fed85 = 0xee;
    *(uint8_t*)0x7fff001fed84 = 0x7a;
    *(uint8_t*)0x7fff001fed83 = 0xc7;
    *(uint8_t*)0x7fff001fed82 = 0xc8;
    *(uint8_t*)0x7fff001fed81 = 0xba;
    *(uint64_t*)0x7fff001fed80 = v4001;

    // 0x140996c3e: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0xb4;
    *(uint8_t*)0x7fff001fed9e = 0x73;
    *(uint8_t*)0x7fff001fed9d = 0xee;
    *(uint8_t*)0x7fff001fed9c = 0x7a;
    *(uint8_t*)0x7fff001fed9b = 0xc7;
    *(uint8_t*)0x7fff001fed9a = 0xc8;
    *(uint8_t*)0x7fff001fed99 = 0xba;
    *(uint64_t*)0x7fff001fed98 = v4302;

    // 0x140996c48: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t321;
    *(uint8_t*)0x7fff001fedf6 = t322;
    *(uint8_t*)0x7fff001fedf5 = t323;
    *(uint8_t*)0x7fff001fedf4 = t324;
    *(uint8_t*)0x7fff001fedf3 = t325;
    *(uint8_t*)0x7fff001fedf2 = t326;
    *(uint8_t*)0x7fff001fedf1 = t327;
    *(uint64_t*)0x7fff001fedf0 = v4321;

    // 0x140996c9a: cmp rsi, rax
    *(bytes<0>*)<sym> = t328;

    // 0x140996ca5: and eax, edx
    *(bytes<0>*)<sym> = t329;

    // 0x140996caa: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t330;
    *(uint8_t*)0x7fff001fedfe = t331;
    *(uint8_t*)0x7fff001fedfd = t332;
    *(uint8_t*)0x7fff001fedfc = t333;
    *(uint8_t*)0x7fff001fedfb = t334;
    *(uint8_t*)0x7fff001fedfa = t335;
    *(uint8_t*)0x7fff001fedf9 = t336;
    *(uint64_t*)0x7fff001fedf8 = v4438;

    // 0x140996db9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4748;

    // 0x140996dd1: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t337;
    *(uint8_t*)0x7fff001fee2f = t337;

    // 0x140996dfd: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4827;

    // 0x140996e0b: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t338;
    *(uint8_t*)0x7fff001feda6 = t339;
    *(uint8_t*)0x7fff001feda5 = t340;
    *(uint8_t*)0x7fff001feda4 = t341;
    *(uint8_t*)0x7fff001feda3 = t342;
    *(uint8_t*)0x7fff001feda2 = t343;
    *(uint8_t*)0x7fff001feda1 = t344;
    *(uint64_t*)0x7fff001feda0 = v4856;

    // 0x140996f36: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5200;

    // 0x140997064: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5547;

    // 0x140997072: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xbf;
    *(uint8_t*)0x7fff001fed96 = 0xdf;
    *(uint8_t*)0x7fff001fed95 = 0x16;
    *(uint8_t*)0x7fff001fed94 = 0xf8;
    *(uint8_t*)0x7fff001fed93 = 0x11;
    *(uint8_t*)0x7fff001fed92 = 0xd2;
    *(uint8_t*)0x7fff001fed91 = 0x47;
    *(uint64_t*)0x7fff001fed90 = v5576;

    // 0x14099707f: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t345;
    *(uint8_t*)0x7fff001fedb6 = t346;
    *(uint8_t*)0x7fff001fedb5 = t347;
    *(uint8_t*)0x7fff001fedb4 = t348;
    *(uint8_t*)0x7fff001fedb3 = t349;
    *(uint8_t*)0x7fff001fedb2 = t350;
    *(uint8_t*)0x7fff001fedb1 = t351;
    *(uint64_t*)0x7fff001fedb0 = v4914;

    // 0x140997089: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5217;

    // 0x1409970b3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2f026bd0f5420466;

    // 0x1409970bb: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140997135: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5821;

    // 0x14099714a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5e77e44512c1b431;

    // 0x14099718a: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5901;

    // 0x1409971a2: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4efc94c7237eccc3;

    // 0x1409971e4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x31937213f5ffe8f9;

    // 0x1409971ea: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6019;

    // 0x140997354: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t352;
    *(uint8_t*)0x7fff001fee26 = t353;
    *(uint8_t*)0x7fff001fee25 = t354;
    *(uint8_t*)0x7fff001fee24 = t355;
    *(uint8_t*)0x7fff001fee23 = t356;
    *(uint8_t*)0x7fff001fee22 = t357;
    *(uint8_t*)0x7fff001fee21 = t358;
    *(uint64_t*)0x7fff001fee20 = v6464;

    // 0x1409973bf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6552;

    // 0x140997404: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6638;

    // 0x140997412: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6462;

    // 0x140997442: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t359;
    *(uint8_t*)0x7fff001fee46 = t360;
    *(uint8_t*)0x7fff001fee45 = t361;
    *(uint8_t*)0x7fff001fee44 = t362;
    *(uint8_t*)0x7fff001fee43 = t363;
    *(uint8_t*)0x7fff001fee42 = t364;
    *(uint8_t*)0x7fff001fee41 = t365;
    *(uint64_t*)0x7fff001fee40 = v6733;

    // 0x140997446: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6723;

    // 0x140997464: movzx ecx, dil
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x14099747c: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t368;
    *(uint8_t*)0x7fff001fee76 = t369;
    *(uint8_t*)0x7fff001fee75 = t370;
    *(uint8_t*)0x7fff001fee74 = t371;
    *(uint8_t*)0x7fff001fee73 = t372;
    *(uint8_t*)0x7fff001fee72 = t373;
    *(uint8_t*)0x7fff001fee71 = t374;
    *(uint64_t*)0x7fff001fee70 = v6813;

    // 0x140997496: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t375;
    *(uint8_t*)0x7fff001feece = t376;
    *(uint8_t*)0x7fff001feecd = t377;
    *(uint8_t*)0x7fff001feecc = t378;
    *(uint8_t*)0x7fff001feecb = t379;
    *(uint8_t*)0x7fff001feeca = t380;
    *(uint8_t*)0x7fff001feec9 = t381;
    *(uint64_t*)0x7fff001feec8 = v6848;

    // 0x1409974d6: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t382;
    *(uint8_t*)0x7fff001fef2e = t383;
    *(uint8_t*)0x7fff001fef2d = t384;
    *(uint8_t*)0x7fff001fef2c = t385;
    *(uint8_t*)0x7fff001fef2b = t386;
    *(uint8_t*)0x7fff001fef2a = t387;
    *(uint8_t*)0x7fff001fef29 = t388;
    *(uint64_t*)0x7fff001fef28 = v6910;

    // 0x1409974f8: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v6959;

    // 0x140997538: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
    *(uint64_t*)0x7fff001fefb0 = v7021;

    // 0x1409975d1: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t396;
    *(uint8_t*)0x7fff001fefde = t397;
    *(uint8_t*)0x7fff001fefdd = t398;
    *(uint8_t*)0x7fff001fefdc = t399;
    *(uint8_t*)0x7fff001fefdb = t400;
    *(uint8_t*)0x7fff001fefda = t401;
    *(uint64_t*)0x7fff001fefd8 = v7197;

    // 0x14099761f: mov byte ptr [r12 + 0x1a0], al
    *(uint8_t*)0x7fff001fefe0 = 0x9;

    // 0x14099762e: mov byte ptr [r12 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = 0x9;

    // 0x140997636: mov dword ptr [r12 + 0x1a1], edi
    *(uint8_t*)0x7fff001fefe4 = 0x4c;
    *(uint8_t*)0x7fff001fefe3 = 0x9d;
    *(uint8_t*)0x7fff001fefe2 = 0xb1;
    *(uint32_t*)0x7fff001fefe1 = 0x4c9db16e;

    // 0x140997642: mov word ptr [r12 + 0x1a5], di
    *(uint8_t*)0x7fff001fefe6 = 0x3c;
    *(uint8_t*)0x7fff001fefe5 = 0xb;
    *(uint16_t*)0x7fff001fefe5 = 0x3c0b;

    // 0x14099766d: mov byte ptr [r12 + 0x1a8], al
    *(uint8_t*)0x7fff001fefe8 = 0xf2;

    // 0x14099767c: mov byte ptr [r12 + 0x1af], al
    *(uint8_t*)0x7fff001fefef = 0xaf;

    // 0x14099768b: mov word ptr [r12 + 0x1ad], di
    *(uint8_t*)0x7fff001fefee = 0xff;
    *(uint8_t*)0x7fff001fefed = 0xc1;
    *(uint16_t*)0x7fff001fefed = 0xffc1;

    // 0x140997698: mov dword ptr [r12 + 0x1a9], eax
    *(uint8_t*)0x7fff001fefec = 0xa7;
    *(uint8_t*)0x7fff001fefeb = 0xee;
    *(uint8_t*)0x7fff001fefea = 0xf2;
    *(uint32_t*)0x7fff001fefe9 = 0xa7eef27f;

    // 0x1403db6e6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x1403db6eb;

    // 0x1403db6f3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x1403db6f7;

    // 0xb473ee7ac7c8d1d5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0x6;
```
