# Devirtualized pseudocode — chain bdll_1803b032f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b032f` |
| seed | `0x53212dcb6451414d` |
| insns_emulated | `10000` |
| expected_insns | `1346` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd2181efb15734026` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1236 |
| raw mem_writes | 18734 |
| stmts after lifting | 19970 |
| constant-only writes before fold | 18996 |
| constant-only writes after fold  | 18996 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 18116 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.47 |

## Final register state (meta.final_regs)

```
   rax = 0xd2181efb1572fd06
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd2181efb15734028
```

## CSE common sub-expressions

```
    t1 = (v3169 + v2050)
    t2 = (v4056 - v3647)
    t3 = (v4098 - v4081)
    t4 = (v4100 + v4091)
    t5 = (v4118 - v4081)
    t6 = (v4140 + v4132)
    t7 = (v4461 * v3688)
    t8 = (v4476 + v3714)
    t9 = (v4490 ^ v4488)
   t10 = (v4492 * v4488)
   t11 = (v4503 >> 0x3c)
   t12 = (v4529 >> 0x20)
   t13 = zext<?>(v4540)
   t14 = (v4533 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t15 = (v4543 ^ v4499)
   t16 = (v4566 * v4488)
   t17 = (v4579 ^ v4577)
   t18 = (v4581 * v4577)
   t19 = (v4592 >> 0x3c)
   t20 = (v4612 >> 0x20)
   t21 = zext<?>(v4623)
   t22 = (v4616 >> (zext<64>(extract<7:0>(v4594)) & 0x3f))
   t23 = (v4626 ^ v4588)
   t24 = (v4633 * v4577)
   t25 = (v4670 - v4644)
   t26 = (v4640 ^ v4573)
   t27 = concat(0x0, ((v4704 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v4708)
   t29 = (v4720 ^ v4718)
   t30 = (v4722 * v4718)
   t31 = (v4733 >> 0x3c)
   t32 = (v4742 >> 0x20)
   t33 = zext<?>(v4757)
   t34 = (v4750 >> (zext<64>(extract<7:0>(v4735)) & 0x3f))
   t35 = (v4760 ^ v4729)
   t36 = (v4767 * v4718)
   t37 = (v4774 ^ v4573)
   t38 = concat(0x0, ((v4811 == 1) ? 0x1 : 0x0))
   t39 = (v4824 ^ v4822)
   t40 = (v4826 * v4822)
   t41 = (v4837 >> 0x3c)
   t42 = (v4846 >> 0x20)
   t43 = zext<?>(v4857)
   t44 = (v4850 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
   t45 = (v4860 ^ v4833)
   t46 = (v4867 * v4822)
   t47 = zext<?>(v4878)
   t48 = (v4874 ^ v4687)
   t49 = concat(0x0, ((v4908 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4923)
   t51 = (v4931 * v4672)
   t52 = (v4933 + v4648)
   t53 = (v5095 + v4672)
   t54 = (v5110 + v5102)
   t55 = (v5112 * v4924)
   t56 = (v5150 - v5124)
   t57 = (v4480 ^ v6015)
   t58 = (v6017 * v6015)
   t59 = (v6028 >> 0x3c)
   t60 = (v6037 >> 0x20)
   t61 = zext<?>(v6048)
   t62 = (v6041 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
   t63 = (v6051 ^ v6024)
   t64 = (v6058 * v6015)
   t65 = (v6065 ^ v4573)
   t66 = (v6105 + v6097)
   t67 = (v6133 ^ v6129)
   t68 = (v6135 * v6129)
   t69 = (v6146 >> 0x3c)
   t70 = (v6174 >> 0x26)
   t71 = zext<?>(v6185)
   t72 = (v6178 >> (zext<64>(extract<7:0>(v6148)) & 0x3f))
   t73 = (v6188 ^ v6142)
   t74 = (v6195 * v6129)
   t75 = (v6208 ^ v6206)
   t76 = (v6210 * v6206)
   t77 = (v6221 >> 0x3c)
   t78 = (v6230 >> 0x26)
   t79 = zext<?>(v6241)
   t80 = (v6234 >> (zext<64>(extract<7:0>(v6223)) & 0x3f))
   t81 = (v6244 ^ v6217)
   t82 = (v6251 * v6206)
   t83 = (v6202 ^ v6258)
   t84 = (v6269 ^ v6262)
   t85 = (v6280 ^ v6278)
   t86 = (v6284 * v6278)
   t87 = (v6295 >> 0x3c)
   t88 = (v6304 >> 0x26)
   t89 = zext<?>(v6315)
   t90 = (v6308 >> (zext<64>(extract<7:0>(v6297)) & 0x3f))
   t91 = (v6318 ^ v6291)
   t92 = (v6325 * v6278)
   t93 = (v6332 ^ v6258)
   t94 = (v6343 ^ v6336)
   t95 = (v6345 | v6271)
   t96 = concat(extract<63:8>(v6336), ((v6395 == 1) ? 0x1 : 0x0))
   t97 = (v6403 ^ v6399)
   t98 = (v6405 * v6399)
   t99 = (v6416 >> 0x3c)
  t100 = (v6425 >> 0x26)
  t101 = zext<?>(v6436)
  t102 = (v6429 >> (zext<64>(extract<7:0>(v6418)) & 0x3f))
  t103 = (v6439 ^ v6412)
  t104 = (v6446 * v6399)
  t105 = concat(extract<63:8>(v6336), 0x0)
  t106 = (v6453 ^ v6258)
  t107 = concat(0x0, ((v6486 == 1) ? 0x1 : 0x0))
  t108 = (v6498 ^ v6496)
  t109 = (v6500 * v6496)
  t110 = (v6511 >> 0x3c)
  t111 = (v6520 >> 0x26)
  t112 = zext<?>(v6531)
  t113 = (v6524 >> (zext<64>(extract<7:0>(v6513)) & 0x3f))
  t114 = (v6534 ^ v6507)
  t115 = (v6561 * v6496)
  t116 = (v6568 ^ v6258)
  t117 = (v6634 + v6613)
  t118 = -(v7230)
  t119 = (v7283 - v2792)
  t120 = (v7397 + v7399)
  t121 = (v7401 + v4268)
  t122 = (v7399 + v7451)
  t123 = (v7451 + v7409)
  t124 = (v7739 - v7732)
  t125 = (v7749 + v7741)
  t126 = (v7808 - v7475)
  t127 = -(v7867)
  t128 = -(v7902)
  t129 = zext<?>(v7996)
  t130 = concat(extract<63:8>(v7997), 0x0)
  t131 = zext<?>(v8006)
  t132 = concat(extract<63:8>(v8007), 0x0)
  t133 = (v8531 + v8529)
  t134 = concat(0x2f2deb, (0x75 & extract<7:0>(v8993)))
  t135 = zext<?>(v9002)
  t136 = zext<?>(v9013)
  t137 = zext<?>(v9016)
  t138 = (v9017 - v8935)
  t139 = -(v9073)
  t140 = (v9110 - v9108)
  t141 = (v9120 + v9112)
  t142 = (v9270 + v6572)
  t143 = extract<63:56>(v2059)
  t144 = extract<55:48>(v2059)
  t145 = extract<47:40>(v2059)
  t146 = extract<39:32>(v2059)
  t147 = extract<31:24>(v2059)
  t148 = extract<23:16>(v2059)
  t149 = extract<15:8>(v2059)
  t150 = extract<63:56>(v2050)
  t151 = extract<55:48>(v2050)
  t152 = extract<47:40>(v2050)
  t153 = extract<39:32>(v2050)
  t154 = extract<31:24>(v2050)
  t155 = extract<23:16>(v2050)
  t156 = extract<15:8>(v2050)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2049)
  t172 = extract<55:48>(v2049)
  t173 = extract<47:40>(v2049)
  t174 = extract<39:32>(v2049)
  t175 = extract<31:24>(v2049)
  t176 = extract<23:16>(v2049)
  t177 = extract<15:8>(v2049)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2054)
  t186 = extract<55:48>(v2054)
  t187 = extract<47:40>(v2054)
  t188 = extract<39:32>(v2054)
  t189 = extract<31:24>(v2054)
  t190 = extract<23:16>(v2054)
  t191 = extract<15:8>(v2054)
  t192 = extract<63:56>(v2051)
  t193 = extract<55:48>(v2051)
  t194 = extract<47:40>(v2051)
  t195 = extract<39:32>(v2051)
  t196 = extract<31:24>(v2051)
  t197 = extract<23:16>(v2051)
  t198 = extract<15:8>(v2051)
  t199 = extract<63:56>(v2247)
  t200 = extract<55:48>(v2247)
  t201 = extract<47:40>(v2247)
  t202 = extract<39:32>(v2247)
  t203 = extract<31:24>(v2247)
  t204 = extract<23:16>(v2247)
  t205 = extract<15:8>(v2247)
  t206 = extract<63:56>(v2058)
  t207 = extract<55:48>(v2058)
  t208 = extract<47:40>(v2058)
  t209 = extract<39:32>(v2058)
  t210 = extract<31:24>(v2058)
  t211 = extract<23:16>(v2058)
  t212 = extract<15:8>(v2058)
  t213 = extract<63:56>(v2053)
  t214 = extract<55:48>(v2053)
  t215 = extract<47:40>(v2053)
  t216 = extract<39:32>(v2053)
  t217 = extract<31:24>(v2053)
  t218 = extract<23:16>(v2053)
  t219 = extract<15:8>(v2053)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v3375)
  t228 = extract<55:48>(v3375)
  t229 = extract<47:40>(v3375)
  t230 = extract<39:32>(v3375)
  t231 = extract<31:24>(v3375)
  t232 = extract<23:16>(v3375)
  t233 = extract<15:8>(v3375)
  t234 = extract<63:56>(v3437)
  t235 = extract<55:48>(v3437)
  t236 = extract<47:40>(v3437)
  t237 = extract<39:32>(v3437)
  t238 = extract<31:24>(v3437)
  t239 = extract<23:16>(v3437)
  t240 = extract<15:8>(v3437)
  t241 = extract<63:56>(v3662)
  t242 = extract<55:48>(v3662)
  t243 = extract<47:40>(v3662)
  t244 = extract<39:32>(v3662)
  t245 = extract<31:24>(v3662)
  t246 = extract<23:16>(v3662)
  t247 = extract<15:8>(v3662)
  t248 = extract<63:56>(v3675)
  t249 = extract<55:48>(v3675)
  t250 = extract<47:40>(v3675)
  t251 = extract<39:32>(v3675)
  t252 = extract<31:24>(v3675)
  t253 = extract<23:16>(v3675)
  t254 = extract<15:8>(v3675)
  t255 = extract<63:56>(v3688)
  t256 = extract<55:48>(v3688)
  t257 = extract<47:40>(v3688)
  t258 = extract<39:32>(v3688)
  t259 = extract<31:24>(v3688)
  t260 = extract<23:16>(v3688)
  t261 = extract<15:8>(v3688)
  t262 = extract<63:56>(v3701)
  t263 = extract<55:48>(v3701)
  t264 = extract<47:40>(v3701)
  t265 = extract<39:32>(v3701)
  t266 = extract<31:24>(v3701)
  t267 = extract<23:16>(v3701)
  t268 = extract<15:8>(v3701)
  t269 = extract<63:56>(v3714)
  t270 = extract<55:48>(v3714)
  t271 = extract<47:40>(v3714)
  t272 = extract<39:32>(v3714)
  t273 = extract<31:24>(v3714)
  t274 = extract<23:16>(v3714)
  t275 = extract<15:8>(v3714)
  t276 = extract<63:56>(v3740)
  t277 = extract<55:48>(v3740)
  t278 = extract<47:40>(v3740)
  t279 = extract<39:32>(v3740)
  t280 = extract<31:24>(v3740)
  t281 = extract<23:16>(v3740)
  t282 = extract<15:8>(v3740)
  t283 = extract<63:56>(v3753)
  t284 = extract<55:48>(v3753)
  t285 = extract<47:40>(v3753)
  t286 = extract<39:32>(v3753)
  t287 = extract<31:24>(v3753)
  t288 = extract<23:16>(v3753)
  t289 = extract<15:8>(v3753)
  t290 = extract<63:56>(v3766)
  t291 = extract<55:48>(v3766)
  t292 = extract<47:40>(v3766)
  t293 = extract<39:32>(v3766)
  t294 = extract<31:24>(v3766)
  t295 = extract<23:16>(v3766)
  t296 = extract<15:8>(v3766)
  t297 = extract<63:56>(v3647)
  t298 = extract<55:48>(v3647)
  t299 = extract<47:40>(v3647)
  t300 = extract<39:32>(v3647)
  t301 = extract<31:24>(v3647)
  t302 = extract<23:16>(v3647)
  t303 = extract<15:8>(v3647)
  t304 = extract<31:0>(v4505)
  t305 = extract<31:0>(v4594)
  t306 = (v4680 - v4689)
  t307 = extract<31:0>(v4706)
  t308 = ((v4704 == 1) ? 0x1 : 0x0)
  t309 = extract<31:0>(v4735)
  t310 = extract<63:56>(v4573)
  t311 = extract<55:48>(v4573)
  t312 = extract<47:40>(v4573)
  t313 = extract<39:32>(v4573)
  t314 = extract<31:24>(v4573)
  t315 = extract<23:16>(v4573)
  t316 = extract<15:8>(v4573)
  t317 = (v4778 - v4796)
  t318 = ((v4811 == 1) ? 0x1 : 0x0)
  t319 = extract<31:0>(v4813)
  t320 = extract<31:0>(v4839)
  t321 = (extract<31:0>(v4813) & v4708)
  t322 = extract<31:24>(v4878)
  t323 = extract<23:16>(v4878)
  t324 = extract<15:8>(v4878)
  t325 = (v4893 - v4900)
  t326 = ((v4908 == 1) ? 0x1 : 0x0)
  t327 = extract<31:0>(v4912)
  t328 = (v4878 & extract<31:0>(v4912))
  t329 = extract<63:56>(v5120)
  t330 = extract<55:48>(v5120)
  t331 = extract<47:40>(v5120)
  t332 = extract<39:32>(v5120)
  t333 = extract<31:24>(v5120)
  t334 = extract<23:16>(v5120)
  t335 = extract<15:8>(v5120)
  t336 = extract<63:56>(v5166)
  t337 = extract<55:48>(v5166)
  t338 = extract<47:40>(v5166)
  t339 = extract<39:32>(v5166)
  t340 = extract<31:24>(v5166)
  t341 = extract<23:16>(v5166)
  t342 = extract<15:8>(v5166)
  t343 = extract<31:0>(v6030)
  t344 = extract<63:56>(v6069)
  t345 = extract<55:48>(v6069)
  t346 = extract<47:40>(v6069)
  t347 = extract<39:32>(v6069)
  t348 = extract<31:24>(v6069)
  t349 = extract<23:16>(v6069)
  t350 = extract<15:8>(v6069)
  t351 = extract<31:0>(v6148)
  t352 = extract<31:0>(v6223)
  t353 = extract<31:0>(v6297)
  t354 = extract<31:0>(v6418)
  t355 = (v6464 - v6471)
  t356 = extract<31:0>(v6513)
  t357 = extract<63:56>(v6572)
  t358 = extract<55:48>(v6572)
  t359 = extract<47:40>(v6572)
  t360 = extract<39:32>(v6572)
  t361 = extract<31:24>(v6572)
  t362 = extract<23:16>(v6572)
  t363 = extract<15:8>(v6572)
  t364 = extract<63:56>(v7264)
  t365 = extract<55:48>(v7264)
  t366 = extract<47:40>(v7264)
  t367 = extract<39:32>(v7264)
  t368 = extract<31:24>(v7264)
  t369 = extract<23:16>(v7264)
  t370 = extract<15:8>(v7264)
  t371 = extract<63:56>(v7881)
  t372 = extract<55:48>(v7881)
  t373 = extract<47:40>(v7881)
  t374 = extract<39:32>(v7881)
  t375 = extract<31:24>(v7881)
  t376 = extract<23:16>(v7881)
  t377 = extract<15:8>(v7881)
  t378 = extract<63:56>(v7916)
  t379 = extract<55:48>(v7916)
  t380 = extract<47:40>(v7916)
  t381 = extract<39:32>(v7916)
  t382 = extract<31:24>(v7916)
  t383 = extract<23:16>(v7916)
  t384 = extract<15:8>(v7916)
  t385 = extract<63:56>(v8752)
  t386 = extract<55:48>(v8752)
  t387 = extract<47:40>(v8752)
  t388 = extract<39:32>(v8752)
  t389 = extract<31:24>(v8752)
  t390 = extract<23:16>(v8752)
  t391 = extract<15:8>(v8752)
  t392 = extract<63:56>(v7822)
  t393 = extract<55:48>(v7822)
  t394 = extract<47:40>(v7822)
  t395 = extract<39:32>(v7822)
  t396 = extract<31:24>(v7822)
  t397 = extract<23:16>(v7822)
  t398 = extract<15:8>(v7822)
  t399 = extract<63:56>(v8863)
  t400 = extract<55:48>(v8863)
  t401 = extract<47:40>(v8863)
  t402 = extract<39:32>(v8863)
  t403 = extract<31:24>(v8863)
  t404 = extract<23:16>(v8863)
  t405 = extract<15:8>(v8863)
  t406 = extract<63:56>(v8876)
  t407 = extract<55:48>(v8876)
  t408 = extract<47:40>(v8876)
  t409 = extract<39:32>(v8876)
  t410 = extract<31:24>(v8876)
  t411 = extract<23:16>(v8876)
  t412 = extract<15:8>(v8876)
  t413 = (extract<31:0>(v8993) & 0xffffff00)
  t414 = (0x75 & extract<7:0>(v8993))
  t415 = zext<?>(v9012)
  t416 = (v9013 | v9002)
  t417 = extract<63:56>(v9089)
  t418 = extract<55:48>(v9089)
  t419 = extract<47:40>(v9089)
  t420 = extract<39:32>(v9089)
  t421 = extract<31:24>(v9089)
  t422 = extract<23:16>(v9089)
  t423 = extract<15:8>(v9089)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180aebe2b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a47b61: mov rbp, rsp
    rbp = v2770;

    // 0x180a47b6b: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180a47b77: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180a47b7f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180a47ba5: mov r10, r13
    r10 = v2805;

    // 0x180a47ba8: xor r10, rdi
    r10 = v2820;

    // 0x180a47baf: mov rdx, r10
    rdx = v2831;

    // 0x180a47bc7: mov r9, r10
    r9 = v2831;

    // 0x180a47be9: mov r11, r13
    r11 = v2805;

    // 0x180a47bec: xor r11, r10
    r11 = v2900;

    // 0x180a47bf3: mov rdx, r11
    rdx = v2911;

    // 0x180a47bfa: mov rax, r11
    rax = v2911;

    // 0x180a47c12: mov rdi, rax
    rdi = v2951;

    // 0x180a47c2c: mov r11, r13
    r11 = v2805;

    // 0x180a47c36: xor r11, r9
    r11 = v2973;

    // 0x180a47c3d: mov rdx, r11
    rdx = v2995;

    // 0x180a47c44: mov rbx, r11
    rbx = v2995;

    // 0x180a47c90: xor r13, r9
    r13 = v3099;

    // 0x180a47c97: mov rdx, r13
    rdx = v3108;

    // 0x180a47c9e: mov r11, r13
    r11 = v3108;

    // 0x180a47cc3: mov rdi, rax
    rdi = v3044;

    // 0x180a47cd8: mov rbx, rax
    rbx = v3177;

    // 0x180a47d00: mov r14, r15
    r14 = v2807;

    // 0x180a47d10: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x180a47d2f: sub rdx, rcx
    rdx = v3282;

    // 0x180a47d36: mov r15, rax
    r15 = v3239;

    // 0x180a47d3d: add rcx, r9
    rcx = v3253;

    // 0x180a47d5c: mov r11, r10
    r11 = v3335;

    // 0x180a47d71: add rdi, qword ptr [r12 + 0x38]
    rdi = t1;

    // 0x180a47da5: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180a47dad: add rdi, r10
    rdi = v3435;

    // 0x180a47de7: add r13, r10
    r13 = v3458;

    // 0x180a47e2b: sub r10, rsi
    r10 = v3567;

    // 0x180a47e2e: mov r13, qword ptr [rbp - 0x18]
    r13 = v2792;

    // 0x180a47e35: add r9, rsi
    r9 = v3600;

    // 0x180a47e3c: add r9, r10
    r9 = v3608;

    // 0x180a47e4d: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x180a47e58: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x180a47e5d: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180a47e69: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180a47e72: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180a47e81: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180a47e90: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180a47e9f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180a47ebd: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180a47ecc: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180a47edb: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180a47f11: mov rax, r14
    rax = v3237;

    // 0x180a47f1b: mov rsi, r13
    rsi = v3598;

    // 0x180a4800b: sub r11, r15
    r11 = t2;

    // 0x180a48012: add r11, r15
    r11 = v3647;

    // 0x180a48022: mov r14, r13
    r14 = v3598;

    // 0x180a48025: sub r14, r11
    r14 = t3;

    // 0x180a48028: add r14, rbx
    r14 = t4;

    // 0x180a48032: mov rbx, r13
    rbx = v4116;

    // 0x180a48035: sub rbx, r11
    rbx = t5;

    // 0x180a4803d: sub r14, rbx
    r14 = v4108;

    // 0x180a4804a: add r15, r14
    r15 = t6;

    // 0x180a4804d: add rbx, r11
    rbx = v4081;

    // 0x180a480da: add r14, rcx
    r14 = v4288;

    // 0x180a480f4: mov rdx, rsi
    rdx = v4264;

    // 0x180a480f7: mov r9, rsi
    r9 = v4264;

    // 0x180a48115: or r8, rdx
    r8 = v4339;

    // 0x180a48146: imul r10, qword ptr [rbp - 0xd0]
    r10 = t7;

    // 0x180a4814e: add r10, qword ptr [rbp - 0x108]
    r10 = t8;

    // 0x180a4815f: mov r14, r10
    r14 = v4480;

    // 0x180a48162: xor r14, rbx
    r14 = t9;

    // 0x180a48165: imul r14, rbx
    r14 = t10;

    // 0x180a48169: mov rsi, r14
    rsi = v4499;

    // 0x180a4816c: shr rsi, 0x3c
    rsi = t11;

    // 0x180a4817b: mov rdx, r14
    rdx = v4499;

    // 0x180a48181: shr rdx, cl
    rdx = t12;

    // 0x180a48184: mov ecx, esi
    rcx = t13;

    // 0x180a48186: shr rdx, cl
    rdx = t14;

    // 0x180a48196: or r8, r9
    r8 = v4552;

    // 0x180a48199: xor rdx, r14
    rdx = t15;

    // 0x180a4819c: imul rdx, rbx
    rdx = t16;

    // 0x180a481aa: mov rbx, r10
    rbx = v4480;

    // 0x180a481ad: xor rbx, r9
    rbx = t17;

    // 0x180a481b0: imul rbx, r9
    rbx = t18;

    // 0x180a481b4: mov rsi, rbx
    rsi = v4588;

    // 0x180a481b7: shr rsi, 0x3c
    rsi = t19;

    // 0x180a481c2: mov r12, rbx
    r12 = v4588;

    // 0x180a481c8: shr r12, cl
    r12 = t20;

    // 0x180a481cb: mov ecx, esi
    rcx = t21;

    // 0x180a481cd: shr r12, cl
    r12 = t22;

    // 0x180a481d0: xor r12, rbx
    r12 = t23;

    // 0x180a481d3: imul r12, r9
    r12 = t24;

    // 0x180a481de: mov r14, rax
    r14 = v4644;

    // 0x180a481e4: mov r15, r14
    r15 = v4648;

    // 0x180a481ec: add r8, r15
    r8 = v4559;

    // 0x180a481ef: mov r9, qword ptr [rbp - 0x110]
    r9 = v3753;

    // 0x180a481f6: sub r9, rax
    r9 = t25;

    // 0x180a481f9: xor r12, rdx
    r12 = t26;

    // 0x180a481fc: mov rax, rdx
    rax = v4573;

    // 0x180a4820e: sete sil
    rsi = t27;

    // 0x180a48212: mov edi, esi
    rdi = t28;

    // 0x180a48224: mov r12, r10
    r12 = v4480;

    // 0x180a48227: xor r12, rbx
    r12 = t29;

    // 0x180a4822a: imul r12, rbx
    r12 = t30;

    // 0x180a4822e: mov rsi, r12
    rsi = v4729;

    // 0x180a48231: shr rsi, 0x3c
    rsi = t31;

    // 0x180a48235: mov r13, r12
    r13 = v4729;

    // 0x180a4823f: shr r13, cl
    r13 = t32;

    // 0x180a48242: mov ecx, esi
    rcx = t33;

    // 0x180a48244: shr r13, cl
    r13 = t34;

    // 0x180a48247: xor r13, r12
    r13 = t35;

    // 0x180a4824a: imul r13, rbx
    r13 = t36;

    // 0x180a4824e: xor r13, rdx
    r13 = t37;

    // 0x180a48264: sete bl
    rbx = t38;

    // 0x180a48277: mov r12, r10
    r12 = v4480;

    // 0x180a4827a: xor r12, rdx
    r12 = t39;

    // 0x180a4827d: imul r12, rdx
    r12 = t40;

    // 0x180a48281: mov rsi, r12
    rsi = v4833;

    // 0x180a48284: shr rsi, 0x3c
    rsi = t41;

    // 0x180a48288: mov r13, r12
    r13 = v4833;

    // 0x180a4828e: shr r13, cl
    r13 = t42;

    // 0x180a48291: mov ecx, esi
    rcx = t43;

    // 0x180a48293: shr r13, cl
    r13 = t44;

    // 0x180a48296: xor r13, r12
    r13 = t45;

    // 0x180a48299: imul r13, rdx
    r13 = t46;

    // 0x180a4829d: and ebx, edi
    rbx = t47;

    // 0x180a482a2: xor r13, rax
    r13 = t48;

    // 0x180a482b7: sete al
    rax = t49;

    // 0x180a482bd: mov ecx, ebx
    rcx = t47;

    // 0x180a482bf: and ecx, eax
    rcx = t50;

    // 0x180a482c1: mov rsi, rcx
    rsi = v4924;

    // 0x180a482c4: imul rsi, r9
    rsi = t51;

    // 0x180a482c8: add rsi, r14
    rsi = t52;

    // 0x180a482cb: sub rsi, r15
    rsi = v4937;

    // 0x180a482df: mov rax, qword ptr [rbp - 0x20]
    rax = v3837;

    // 0x180a482ea: mov r11, rdi
    r11 = v4976;

    // 0x180a482fa: mov r15, qword ptr [rbp - 0x18]
    r15 = v2792;

    // 0x180a4830b: mov r14, rdx
    r14 = v5007;

    // 0x180a48311: lea rdi, [r8 + rsi]
    rdi = v4662;

    // 0x180a48315: sub r14, rsi
    r14 = v5011;

    // 0x180a48318: sub r15, rsi
    r15 = v4999;

    // 0x180a4831b: mov r8, r11
    r8 = v4978;

    // 0x180a48329: add rdi, r14
    rdi = v5019;

    // 0x180a48330: sub r15, r14
    r15 = v5029;

    // 0x180a48340: mov r11, rsi
    r11 = v5083;

    // 0x180a48350: add rsi, r9
    rsi = t53;

    // 0x180a4835d: add rax, rsi
    rax = t54;

    // 0x180a48360: imul rax, rcx
    rax = t55;

    // 0x180a48364: mov rsi, rax
    rsi = v5120;

    // 0x180a4836e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3207;

    // 0x180a48372: or rcx, r8
    rcx = v5137;

    // 0x180a48375: mov rax, rdx
    rax = v5007;

    // 0x180a48382: sub rax, rsi
    rax = t56;

    // 0x180a48385: imul rax, rcx
    rax = v5158;

    // 0x180a4839a: mov r8, qword ptr [rbp - 0x88]
    r8 = v2805;

    // 0x180a483a1: mov r14, r8
    r14 = v5183;

    // 0x180a483a4: xor r14, r9
    r14 = v5181;

    // 0x180a483ab: mov rsi, r14
    rsi = v5194;

    // 0x180a483b2: mov rax, r14
    rax = v5194;

    // 0x180a483d3: mov r15, r8
    r15 = v5183;

    // 0x180a483d6: xor r15, r14
    r15 = v5240;

    // 0x180a483dd: mov rsi, r15
    rsi = v5251;

    // 0x180a483e4: mov r9, r15
    r9 = v5251;

    // 0x180a48408: mov r13, r8
    r13 = v5183;

    // 0x180a4840b: xor r13, r12
    r13 = v5304;

    // 0x180a48412: mov rsi, r13
    rsi = v5315;

    // 0x180a48419: mov rdi, r13
    rdi = v5315;

    // 0x180a48441: mov r15, r8
    r15 = v5183;

    // 0x180a48444: xor r15, r14
    r15 = v5377;

    // 0x180a4844b: mov rsi, r15
    rsi = v5388;

    // 0x180a48452: mov r12, r15
    r12 = v5388;

    // 0x180a484b0: mov r12, r8
    r12 = v5183;

    // 0x180a484b3: xor r12, r15
    r12 = v5498;

    // 0x180a484ba: mov rsi, r12
    rsi = v5509;

    // 0x180a484c1: mov r13, r12
    r13 = v5509;

    // 0x180a484ea: mov r12, rcx
    r12 = v5577;

    // 0x180a484f7: mov rdi, r8
    rdi = v5183;

    // 0x180a484fa: mov r15, r8
    r15 = v5183;

    // 0x180a484fd: xor r15, r9
    r15 = v5581;

    // 0x180a48504: mov rax, r15
    rax = v5594;

    // 0x180a4850b: mov rsi, r15
    rsi = v5594;

    // 0x180a4851a: shr rsi, cl
    rsi = v5613;

    // 0x180a48520: mov rdx, r12
    rdx = v5629;

    // 0x180a48534: mov r12, r8
    r12 = v5183;

    // 0x180a48537: xor r12, r14
    r12 = v5649;

    // 0x180a4853e: mov rax, r12
    rax = v5660;

    // 0x180a48545: mov r13, r12
    r13 = v5660;

    // 0x180a48561: mov rax, qword ptr [rbp - 0x70]
    rax = v3188;

    // 0x180a48565: or rax, rdx
    rax = v5636;

    // 0x180a48577: mov rax, qword ptr [rbp - 0x20]
    rax = v3837;

    // 0x180a4857b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3239;

    // 0x180a48592: sub r9, rbx
    r9 = v5772;

    // 0x180a485bb: mov r15, rdi
    r15 = v5583;

    // 0x180a485be: xor r15, r14
    r15 = v5809;

    // 0x180a485c5: mov rax, r15
    rax = v5820;

    // 0x180a485cc: mov r12, r15
    r12 = v5820;

    // 0x180a48603: xor rdi, r14
    rdi = v5887;

    // 0x180a4860a: mov rax, rdi
    rax = v5896;

    // 0x180a48611: mov r12, rdi
    r12 = v5896;

    // 0x180a4864f: mov rdx, rax
    rdx = v5995;

    // 0x180a48660: xor r10, rsi
    r10 = t57;

    // 0x180a48663: imul r10, rsi
    r10 = t58;

    // 0x180a48667: mov rax, r10
    rax = v6024;

    // 0x180a4866a: shr rax, 0x3c
    rax = t59;

    // 0x180a4866e: mov rbx, r10
    rbx = v6024;

    // 0x180a48674: shr rbx, cl
    rbx = t60;

    // 0x180a48677: mov ecx, eax
    rcx = t61;

    // 0x180a48679: shr rbx, cl
    rbx = t62;

    // 0x180a4867c: xor rbx, r10
    rbx = t63;

    // 0x180a4867f: imul rbx, rsi
    rbx = t64;

    // 0x180a48683: xor rbx, qword ptr [rbp - 0x48]
    rbx = t65;

    // 0x180a4868b: add r9, qword ptr [rbp - 0x10]
    r9 = v5735;

    // 0x180a4868f: mov rax, rbx
    rax = v6069;

    // 0x180a48692: sub rax, r9
    rax = v6095;

    // 0x180a4869f: add rcx, rax
    rcx = t66;

    // 0x180a486a6: add rcx, r9
    rcx = v6087;

    // 0x180a486a9: mov r12, rcx
    r12 = v6119;

    // 0x180a486b6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3662;

    // 0x180a486ba: mov r10, rbx
    r10 = v6131;

    // 0x180a486bd: xor r10, rdi
    r10 = t67;

    // 0x180a486c0: imul r10, rdi
    r10 = t68;

    // 0x180a486c4: mov rdx, r10
    rdx = v6142;

    // 0x180a486c7: shr rdx, 0x3c
    rdx = t69;

    // 0x180a486cb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3837;

    // 0x180a486d5: mov r9, r10
    r9 = v6142;

    // 0x180a486da: shr r9, cl
    r9 = t70;

    // 0x180a486dd: mov ecx, edx
    rcx = t71;

    // 0x180a486df: shr r9, cl
    r9 = t72;

    // 0x180a486e2: xor r9, r10
    r9 = t73;

    // 0x180a486e5: imul r9, rdi
    r9 = t74;

    // 0x180a486f3: mov r11, rbx
    r11 = v6131;

    // 0x180a486f6: xor r11, r10
    r11 = t75;

    // 0x180a486f9: imul r11, r10
    r11 = t76;

    // 0x180a486fd: mov rdx, r11
    rdx = v6217;

    // 0x180a48700: shr rdx, 0x3c
    rdx = t77;

    // 0x180a48704: mov rdi, r11
    rdi = v6217;

    // 0x180a48709: shr rdi, cl
    rdi = t78;

    // 0x180a4870c: mov ecx, edx
    rcx = t79;

    // 0x180a4870e: shr rdi, cl
    rdi = t80;

    // 0x180a48711: xor rdi, r11
    rdi = t81;

    // 0x180a48714: imul rdi, r10
    rdi = t82;

    // 0x180a48718: xor r9, rdi
    r9 = t83;

    // 0x180a48725: xor r11, r9
    r11 = t84;

    // 0x180a48732: mov r10, rbx
    r10 = v6131;

    // 0x180a48735: mov r8, rbx
    r8 = v6131;

    // 0x180a48738: xor r10, r9
    r10 = t85;

    // 0x180a4873b: imul r10, r9
    r10 = t86;

    // 0x180a4873f: mov rdx, r10
    rdx = v6291;

    // 0x180a48742: shr rdx, 0x3c
    rdx = t87;

    // 0x180a48746: mov rbx, r10
    rbx = v6291;

    // 0x180a4874b: shr rbx, cl
    rbx = t88;

    // 0x180a4874e: mov ecx, edx
    rcx = t89;

    // 0x180a48750: shr rbx, cl
    rbx = t90;

    // 0x180a48753: xor rbx, r10
    rbx = t91;

    // 0x180a48756: imul rbx, r9
    rbx = t92;

    // 0x180a4875a: xor rbx, rdi
    rbx = t93;

    // 0x180a48767: xor rcx, rbx
    rcx = t94;

    // 0x180a4876c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4978;

    // 0x180a48780: sub r15, r12
    r15 = v6363;

    // 0x180a4878e: or rcx, r11
    rcx = t95;

    // 0x180a48791: sete bl
    rbx = t96;

    // 0x180a4879e: mov r10, r8
    r10 = v6282;

    // 0x180a487a1: mov r11, r8
    r11 = v6282;

    // 0x180a487a4: xor r11, r9
    r11 = t97;

    // 0x180a487a7: imul r11, r9
    r11 = t98;

    // 0x180a487ab: mov rdx, r11
    rdx = v6412;

    // 0x180a487ae: shr rdx, 0x3c
    rdx = t99;

    // 0x180a487b2: mov r14, r11
    r14 = v6412;

    // 0x180a487b7: shr r14, cl
    r14 = t100;

    // 0x180a487ba: mov ecx, edx
    rcx = t101;

    // 0x180a487bc: shr r14, cl
    r14 = t102;

    // 0x180a487bf: xor r14, r11
    r14 = t103;

    // 0x180a487c2: imul r14, r9
    r14 = t104;

    // 0x180a487c6: and bl, sil
    rbx = t105;

    // 0x180a487c9: xor r14, rdi
    r14 = t106;

    // 0x180a487dc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5054;

    // 0x180a487e0: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5457;

    // 0x180a487e8: sete r13b
    r13 = t107;

    // 0x180a487f6: mov r9, r10
    r9 = v6401;

    // 0x180a487f9: xor r9, r8
    r9 = t108;

    // 0x180a487fc: imul r9, r8
    r9 = t109;

    // 0x180a48800: mov rdx, r9
    rdx = v6507;

    // 0x180a48803: shr rdx, 0x3c
    rdx = t110;

    // 0x180a48807: mov r11, r9
    r11 = v6507;

    // 0x180a4880c: shr r11, cl
    r11 = t111;

    // 0x180a4880f: mov ecx, edx
    rcx = t112;

    // 0x180a48811: shr r11, cl
    r11 = t113;

    // 0x180a4881e: xor r11, r9
    r11 = t114;

    // 0x180a48821: imul r11, r8
    r11 = t115;

    // 0x180a48825: xor r11, rdi
    r11 = t116;

    // 0x180a4882f: mov rax, r11
    rax = v6572;

    // 0x180a48832: mov r8, r12
    r8 = v6127;

    // 0x180a48839: sub rax, r12
    rax = v6590;

    // 0x180a4883c: sub rax, r15
    rax = v6605;

    // 0x180a4883f: mov rdi, r15
    rdi = v6386;

    // 0x180a48850: add r15, rax
    r15 = t117;

    // 0x180a4885d: mov r9, rsi
    r9 = v6492;

    // 0x180a48860: xor r9, r12
    r9 = v6644;

    // 0x180a48867: mov rdx, r9
    rdx = v6655;

    // 0x180a4886e: mov r10, qword ptr [rbp - 0x20]
    r10 = v3837;

    // 0x180a48879: mov rbx, r9
    rbx = v6655;

    // 0x180a48886: xor rbx, r9
    rbx = v6655;

    // 0x180a48893: mov r14, rsi
    r14 = v6492;

    // 0x180a48896: xor r14, r11
    r14 = v6714;

    // 0x180a4889d: mov rdx, r14
    rdx = v6725;

    // 0x180a488a4: mov r9, r14
    r9 = v6725;

    // 0x180a488b5: xor r9, r14
    r9 = v6725;

    // 0x180a488c7: mov r12, qword ptr [rbp - 0x90]
    r12 = v3847;

    // 0x180a488d5: add r14, r8
    r14 = v6592;

    // 0x180a488e2: sub r11, r14
    r11 = v6809;

    // 0x180a48915: mov rbx, rsi
    rbx = v6492;

    // 0x180a48918: xor rbx, rdi
    rbx = v6862;

    // 0x180a4891f: mov rdx, rbx
    rdx = v6873;

    // 0x180a48926: mov r13, rbx
    r13 = v6873;

    // 0x180a48933: xor r13, rbx
    r13 = v6873;

    // 0x180a4895c: mov r13, rsi
    r13 = v6492;

    // 0x180a48963: xor r13, r8
    r13 = v6940;

    // 0x180a4896a: mov rdx, r13
    rdx = v6962;

    // 0x180a48971: mov rbx, r13
    rbx = v6962;

    // 0x180a4897e: xor rbx, r13
    rbx = v6962;

    // 0x180a489b6: xor rsi, r8
    rsi = v7057;

    // 0x180a489bd: mov rdx, rsi
    rdx = v7066;

    // 0x180a489c4: mov rdi, rsi
    rdi = v7066;

    // 0x180a489d1: xor rdi, rsi
    rdi = v7066;

    // 0x180a489e2: sub rdi, qword ptr [rbp - 0x78]
    rdi = v7110;

    // 0x180a489e6: sub rdi, qword ptr [rbp - 0x28]
    rdi = v7128;

    // 0x180a489ea: sub rdi, qword ptr [rbp - 0x30]
    rdi = v7136;

    // 0x180a489ee: sub rdi, r11
    rdi = v7144;

    // 0x180a489fe: add r14, qword ptr [rbp - 0x118]
    r14 = v3634;

    // 0x180a48a05: add r14, r11
    r14 = v7170;

    // 0x180a48a20: add rax, rcx
    rax = v7188;

    // 0x180a48a27: mov rax, qword ptr [rbp - 0x98]
    rax = v4196;

    // 0x180a48a2e: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3647;

    // 0x180a48a35: sub rax, rcx
    rax = t118;

    // 0x180a48a38: mov rdx, r13
    rdx = v7198;

    // 0x180a48a3b: or rdx, r15
    rdx = v6819;

    // 0x180a48a46: add rax, rcx
    rax = v7230;

    // 0x180a48a50: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3375;

    // 0x180a48a57: sub rcx, qword ptr [rbp - 0x18]
    rcx = t119;

    // 0x180a48a5b: mov r11, qword ptr [rbp - 0x48]
    r11 = v6373;

    // 0x180a48a5f: mov rdi, r11
    rdi = v7293;

    // 0x180a48a62: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5754;

    // 0x180a48a69: or rdi, r14
    rdi = v7297;

    // 0x180a48a6c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5995;

    // 0x180a48a70: or rdx, qword ptr [rbp - 0x10]
    rdx = v6543;

    // 0x180a48a74: or r15, rdx
    r15 = v7308;

    // 0x180a48a77: or rdi, qword ptr [rbp - 0x100]
    rdi = v5629;

    // 0x180a48a7e: or rdi, qword ptr [rbp - 0x70]
    rdi = v3188;

    // 0x180a48a86: mov rax, r15
    rax = v7315;

    // 0x180a48a89: or rax, rdi
    rax = v7329;

    // 0x180a48a8c: or rax, r13
    rax = v7198;

    // 0x180a48a97: add rcx, qword ptr [rbp - 0x1a0]
    rcx = v3253;

    // 0x180a48aaf: mov r12, qword ptr [rbp - 0x108]
    r12 = v3714;

    // 0x180a48ab6: add rsi, r12
    rsi = t120;

    // 0x180a48ab9: add rsi, qword ptr [rbp - 0x160]
    rsi = t121;

    // 0x180a48ac0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3837;

    // 0x180a48acc: or rdi, qword ptr [rbp - 0x58]
    rdi = v3207;

    // 0x180a48ad0: or rdi, r11
    rdi = v7430;

    // 0x180a48ad3: or rdi, rdx
    rdi = v7437;

    // 0x180a48ad6: imul rdi, qword ptr [rbp - 0x170]
    rdi = v4288;

    // 0x180a48ade: mov r10, qword ptr [rbp - 0x88]
    r10 = v2805;

    // 0x180a48ae5: mov r9, qword ptr [rbp - 0x68]
    r9 = v3662;

    // 0x180a48ae9: sub r9, r10
    r9 = v7457;

    // 0x180a48aec: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v5717;

    // 0x180a48af3: mov rcx, rbx
    rcx = v7467;

    // 0x180a48afa: add r12, rdi
    r12 = t122;

    // 0x180a48afd: add rdi, rsi
    rdi = t123;

    // 0x180a48b00: sub rsi, r10
    rsi = v7409;

    // 0x180a48b03: sub rsi, rcx
    rsi = v7491;

    // 0x180a48b06: sub r9, rcx
    r9 = v7459;

    // 0x180a48b09: add rcx, r10
    rcx = v7455;

    // 0x180a48b10: add rcx, rsi
    rcx = v7523;

    // 0x180a48b13: sub r9, rsi
    r9 = v7507;

    // 0x180a48b16: or r15, r11
    r15 = v7293;

    // 0x180a48b19: or r15, r13
    r15 = v7198;

    // 0x180a48b20: add r9, rcx
    r9 = v7527;

    // 0x180a48b27: mov r11, rbx
    r11 = v7467;

    // 0x180a48b2a: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v3437;

    // 0x180a48b35: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v3416;

    // 0x180a48b3c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3675;

    // 0x180a48b43: lea rcx, [r8 + rbx]
    rcx = v7590;

    // 0x180a48b47: sub rcx, r11
    rcx = v7592;

    // 0x180a48b4e: sub rsi, r11
    rsi = v7582;

    // 0x180a48b51: sub rsi, rcx
    rsi = v7606;

    // 0x180a48b58: mov r9, rsi
    r9 = v7622;

    // 0x180a48b6c: add r11, rsi
    r11 = v7630;

    // 0x180a48b6f: add r11, rcx
    r11 = v7602;

    // 0x180a48b72: add r11, r9
    r11 = v7626;

    // 0x180a48b75: mov r9, qword ptr [rbp - 0x18]
    r9 = v7329;

    // 0x180a48b79: or r9, rdx
    r9 = v7308;

    // 0x180a48b80: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3688;

    // 0x180a48b87: lea r14, [r8 + rcx]
    r14 = v7682;

    // 0x180a48b8b: add r8, qword ptr [rbp - 0x178]
    r8 = v4264;

    // 0x180a48b96: sub r8, r14
    r8 = v7686;

    // 0x180a48b99: add r14, rsi
    r14 = v7630;

    // 0x180a48b9c: mov r9, qword ptr [rbp - 0x28]
    r9 = v7242;

    // 0x180a48ba4: add r14, r8
    r14 = v7716;

    // 0x180a48bb1: mov r8, qword ptr [rbp - 0x20]
    r8 = v3837;

    // 0x180a48bb8: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3701;

    // 0x180a48bbf: sub rsi, rcx
    rsi = t124;

    // 0x180a48bcc: add rdx, rsi
    rdx = t125;

    // 0x180a48bcf: mov rsi, rbx
    rsi = v7590;

    // 0x180a48bd2: sub rsi, r10
    rsi = v7759;

    // 0x180a48bd9: mov rbx, rsi
    rbx = v7769;

    // 0x180a48bed: add rax, rdx
    rax = v7781;

    // 0x180a48bf4: mov rax, qword ptr [rbp - 0x188]
    rax = v4307;

    // 0x180a48bfb: sub rax, r12
    rax = t126;

    // 0x180a48c02: add rdi, rax
    rdi = v7483;

    // 0x180a48c05: mov rax, qword ptr [rbp - 0xa0]
    rax = v4230;

    // 0x180a48c0c: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3727;

    // 0x180a48c1a: add rax, rcx
    rax = v7832;

    // 0x180a48c24: mov rax, qword ptr [rbp - 0xa8]
    rax = v4213;

    // 0x180a48c2b: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3740;

    // 0x180a48c32: sub rax, rcx
    rax = t127;

    // 0x180a48c39: add rax, rcx
    rax = v7867;

    // 0x180a48c43: mov rax, qword ptr [rbp - 0xb8]
    rax = v4247;

    // 0x180a48c4a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3753;

    // 0x180a48c51: sub rax, rcx
    rax = t128;

    // 0x180a48c58: add rax, rcx
    rax = v7902;

    // 0x180a48c62: mov rax, qword ptr [rbp - 0x60]
    rax = v3239;

    // 0x180a48c66: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4978;

    // 0x180a48c75: mov r9, r8
    r9 = v7730;

    // 0x180a48c8e: mov edx, dword ptr [rbp - 0x34]
    rdx = t129;

    // 0x180a48c91: and dl, al
    rdx = t130;

    // 0x180a48c93: mov eax, dword ptr [rbp - 0xd8]
    rax = t131;

    // 0x180a48c99: and al, dl
    rax = t132;

    // 0x180a48ca9: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3521;

    // 0x180a48cbb: mov r8, rdx
    r8 = v8046;

    // 0x180a48cbe: add r8, rcx
    r8 = v8041;

    // 0x180a48cca: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3847;

    // 0x180a48cd6: mov rsi, qword ptr [rbp - 0x148]
    rsi = v6849;

    // 0x180a48ce6: add rbx, r10
    rbx = v7455;

    // 0x180a48cf5: add rcx, qword ptr [rbp - 0x1f8]
    rcx = v3458;

    // 0x180a48d0d: sub rcx, rax
    rcx = v8126;

    // 0x180a48d10: sbb rdx, r8
    rdx = v8138;

    // 0x180a48d1b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3335;

    // 0x180a48d22: add rsi, rax
    rsi = v8045;

    // 0x180a48d2c: add rsi, rcx
    rsi = v8166;

    // 0x180a48d39: mov r10, qword ptr [rbp - 0x40]
    r10 = v6492;

    // 0x180a48d6a: mov r12, r10
    r12 = v8215;

    // 0x180a48d71: mov r9, r10
    r9 = v8215;

    // 0x180a48d74: mov r15, r10
    r15 = v8215;

    // 0x180a48db3: mov rcx, r15
    rcx = v8285;

    // 0x180a48e09: mov r9, qword ptr [rbp - 0x180]
    r9 = v5120;

    // 0x180a48e10: lea r10, [r9 + rsi]
    r10 = t133;

    // 0x180a48e7c: mov rdx, r9
    rdx = v8624;

    // 0x180a48e8f: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5166;

    // 0x180a48e96: mov r15, qword ptr [rbp - 0x40]
    r15 = v6492;

    // 0x180a48ead: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v2673;

    // 0x180a48eb4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7209;

    // 0x180a48ebc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7264;

    // 0x180a48ec8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7378;

    // 0x180a48ed4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7561;

    // 0x180a48ee5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8105;

    // 0x180a48efc: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7789;

    // 0x180a48f10: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7846;

    // 0x180a48f1f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7881;

    // 0x180a48f2e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7916;

    // 0x180a48f3d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8188;

    // 0x180a48f65: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x180a48f7e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3837;

    // 0x180a48f9a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3688;

    // 0x180a48fa1: and bl, sil
    rbx = t134;

    // 0x180a48fa4: and esi, 0xffffff00
    rsi = t135;

    // 0x180a48faa: mov r8, rsi
    r8 = v9003;

    // 0x180a48fad: movzx esi, bl
    rsi = t136;

    // 0x180a48fb0: or esi, r8d
    rsi = t137;

    // 0x180a48fb3: sub rsi, rax
    rsi = t138;

    // 0x180a48fb6: add rax, rdi
    rax = v8935;

    // 0x180a48fb9: sub rsi, rdi
    rsi = v9024;

    // 0x180a48fbc: mov r14, qword ptr [rbp - 0x28]
    r14 = v7242;

    // 0x180a48fc4: add rsi, rax
    rsi = v9032;

    // 0x180a48fcf: mov rax, qword ptr [rbp - 0x210]
    rax = v3766;

    // 0x180a48fd6: mov rsi, qword ptr [rbp - 0x208]
    rsi = v4179;

    // 0x180a48fdd: sub rsi, rax
    rsi = t139;

    // 0x180a48fe4: add rsi, rax
    rsi = v9073;

    // 0x180a48fef: mov r8, qword ptr [rbp - 0x198]
    r8 = v5286;

    // 0x180a48ff6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6069;

    // 0x180a48ffa: sub rsi, r8
    rsi = t140;

    // 0x180a49007: add rax, rsi
    rax = t141;

    // 0x180a4900a: mov r10, qword ptr [rbp - 0x50]
    r10 = v5995;

    // 0x180a49012: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3634;

    // 0x180a4901f: sub rcx, rax
    rcx = v9146;

    // 0x180a4902f: mov r11, qword ptr [rbp - 0x48]
    r11 = v6373;

    // 0x180a49033: mov r9, qword ptr [rbp - 0x10]
    r9 = v6543;

    // 0x180a49037: or r11, r9
    r11 = v9174;

    // 0x180a49041: sub r15, rax
    r15 = v9187;

    // 0x180a49044: sub r15, rsi
    r15 = v9195;

    // 0x180a49054: add r8, rax
    r8 = v9138;

    // 0x180a49057: add r8, rsi
    r8 = v9221;

    // 0x180a4906b: add rax, rcx
    rax = v9239;

    // 0x180a49080: add rax, qword ptr [rbp - 0x158]
    rax = t142;

    // 0x180a4908e: mov r9, qword ptr [rbp - 0x218]
    r9 = v3649;

    // 0x180a49095: sub rdx, rax
    rdx = v9284;

    // 0x180a490b0: add rax, rdx
    rax = v9320;

    // 0x180a490b3: add rax, rcx
    rax = v9326;

    // 0x180a490ea: add rdx, rax
    rdx = v9385;

    // 0x180a490ff: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5717;

    // 0x180a49122: add rcx, rdx
    rcx = v9426;

    // 0x180a4912d: sub rdx, rcx
    rdx = v9422;

    // 0x180a4913a: add rsi, rdx
    rsi = v9448;

    // 0x180a49141: sub rdx, rsi
    rdx = v9440;

    // 0x180a4914e: add rdi, rdx
    rdi = v9470;

    // 0x180a49155: sub rdx, rdi
    rdx = v9462;

    // 0x180a49162: add r8, rdx
    r8 = v9492;

    // 0x180a49169: add rax, r9
    rax = v9292;

    // 0x180a4916c: add rax, rcx
    rax = v9506;

    // 0x180a4916f: add rax, rsi
    rax = v9514;

    // 0x180a49172: add rax, rdi
    rax = v9522;

    // 0x180a49175: add rax, r8
    rax = v9530;

    // 0x180a49190: pop rbp
    rbp = v2057;

    // 0x1803c7cb0: mov rsp, r12
    rsp = v8737;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8752;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8765;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8778;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7654;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8802;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7720;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8826;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7822;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8850;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8863;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8876;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9054;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9089;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c7cc0: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t143;
    *(uint8_t*)0x7fff001fee4e = t144;
    *(uint8_t*)0x7fff001fee4d = t145;
    *(uint8_t*)0x7fff001fee4c = t146;
    *(uint8_t*)0x7fff001fee4b = t147;
    *(uint8_t*)0x7fff001fee4a = t148;
    *(uint8_t*)0x7fff001fee49 = t149;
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
    *(uint8_t*)0x7fff001fee7f = t150;
    *(uint8_t*)0x7fff001fee7e = t151;
    *(uint8_t*)0x7fff001fee7d = t152;
    *(uint8_t*)0x7fff001fee7c = t153;
    *(uint8_t*)0x7fff001fee7b = t154;
    *(uint8_t*)0x7fff001fee7a = t155;
    *(uint8_t*)0x7fff001fee79 = t156;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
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
    *(uint8_t*)0x7fff001feebf = t164;
    *(uint8_t*)0x7fff001feebe = t165;
    *(uint8_t*)0x7fff001feebd = t166;
    *(uint8_t*)0x7fff001feebc = t167;
    *(uint8_t*)0x7fff001feebb = t168;
    *(uint8_t*)0x7fff001feeba = t169;
    *(uint8_t*)0x7fff001feeb9 = t170;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t171;
    *(uint8_t*)0x7fff001feec6 = t172;
    *(uint8_t*)0x7fff001feec5 = t173;
    *(uint8_t*)0x7fff001feec4 = t174;
    *(uint8_t*)0x7fff001feec3 = t175;
    *(uint8_t*)0x7fff001feec2 = t176;
    *(uint8_t*)0x7fff001feec1 = t177;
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
    *(uint8_t*)0x7fff001feee7 = t178;
    *(uint8_t*)0x7fff001feee6 = t179;
    *(uint8_t*)0x7fff001feee5 = t180;
    *(uint8_t*)0x7fff001feee4 = t181;
    *(uint8_t*)0x7fff001feee3 = t182;
    *(uint8_t*)0x7fff001feee2 = t183;
    *(uint8_t*)0x7fff001feee1 = t184;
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
    *(uint8_t*)0x7fff001feeff = t185;
    *(uint8_t*)0x7fff001feefe = t186;
    *(uint8_t*)0x7fff001feefd = t187;
    *(uint8_t*)0x7fff001feefc = t188;
    *(uint8_t*)0x7fff001feefb = t189;
    *(uint8_t*)0x7fff001feefa = t190;
    *(uint8_t*)0x7fff001feef9 = t191;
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
    *(uint8_t*)0x7fff001fef0f = t192;
    *(uint8_t*)0x7fff001fef0e = t193;
    *(uint8_t*)0x7fff001fef0d = t194;
    *(uint8_t*)0x7fff001fef0c = t195;
    *(uint8_t*)0x7fff001fef0b = t196;
    *(uint8_t*)0x7fff001fef0a = t197;
    *(uint8_t*)0x7fff001fef09 = t198;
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
    *(uint8_t*)0x7fff001fef37 = t199;
    *(uint8_t*)0x7fff001fef36 = t200;
    *(uint8_t*)0x7fff001fef35 = t201;
    *(uint8_t*)0x7fff001fef34 = t202;
    *(uint8_t*)0x7fff001fef33 = t203;
    *(uint8_t*)0x7fff001fef32 = t204;
    *(uint8_t*)0x7fff001fef31 = t205;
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
    *(uint8_t*)0x7fff001fef67 = t206;
    *(uint8_t*)0x7fff001fef66 = t207;
    *(uint8_t*)0x7fff001fef65 = t208;
    *(uint8_t*)0x7fff001fef64 = t209;
    *(uint8_t*)0x7fff001fef63 = t210;
    *(uint8_t*)0x7fff001fef62 = t211;
    *(uint8_t*)0x7fff001fef61 = t212;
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
    *(uint8_t*)0x7fff001fef7f = t213;
    *(uint8_t*)0x7fff001fef7e = t214;
    *(uint8_t*)0x7fff001fef7d = t215;
    *(uint8_t*)0x7fff001fef7c = t216;
    *(uint8_t*)0x7fff001fef7b = t217;
    *(uint8_t*)0x7fff001fef7a = t218;
    *(uint8_t*)0x7fff001fef79 = t219;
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
    *(uint8_t*)0x7fff001fefbf = t220;
    *(uint8_t*)0x7fff001fefbe = t221;
    *(uint8_t*)0x7fff001fefbd = t222;
    *(uint8_t*)0x7fff001fefbc = t223;
    *(uint8_t*)0x7fff001fefbb = t224;
    *(uint8_t*)0x7fff001fefba = t225;
    *(uint8_t*)0x7fff001fefb9 = t226;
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

    // 0x1803b0346: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180aebe3c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180aebe4d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a47b60: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a47b73: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x180a47c2f: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x180a47c47: mov dword ptr [rbp - 0x10], r14d
    *(uint32_t*)0x7fff001fee20 = 0x20;

    // 0x180a47c6d: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2962;

    // 0x180a47cc0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8dbb769b728da047;

    // 0x180a47ce7: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf31ec1ccb47cb961;

    // 0x180a47ced: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3207;

    // 0x180a47cfd: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf31ec1ccb47cb962;

    // 0x180a47d1a: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xf1;
    *(uint64_t*)0x7fff001fec90 = v3253;

    // 0x180a47d39: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3239;

    // 0x180a47d5f: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3335;

    // 0x180a47d6a: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3356;

    // 0x180a47d76: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t227;
    *(uint8_t*)0x7fff001fed86 = t228;
    *(uint8_t*)0x7fff001fed85 = t229;
    *(uint8_t*)0x7fff001fed84 = t230;
    *(uint8_t*)0x7fff001fed83 = t231;
    *(uint8_t*)0x7fff001fed82 = t232;
    *(uint8_t*)0x7fff001fed81 = t233;
    *(uint64_t*)0x7fff001fed80 = v3375;

    // 0x180a47d8a: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x17;
    *(uint8_t*)0x7fff001fec5e = 0x8d;
    *(uint8_t*)0x7fff001fec5d = 0x9a;
    *(uint8_t*)0x7fff001fec5c = 0x65;
    *(uint8_t*)0x7fff001fec5b = 0xc0;
    *(uint8_t*)0x7fff001fec5a = 0xc0;
    *(uint8_t*)0x7fff001fec59 = 0x44;
    *(uint64_t*)0x7fff001fec58 = v3396;

    // 0x180a47d9e: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3416;

    // 0x180a47db0: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = t234;
    *(uint8_t*)0x7fff001fec76 = t235;
    *(uint8_t*)0x7fff001fec75 = t236;
    *(uint8_t*)0x7fff001fec74 = t237;
    *(uint8_t*)0x7fff001fec73 = t238;
    *(uint8_t*)0x7fff001fec72 = t239;
    *(uint8_t*)0x7fff001fec71 = t240;
    *(uint64_t*)0x7fff001fec70 = v3437;

    // 0x180a47dc4: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3458;

    // 0x180a47dd8: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3479;

    // 0x180a47dea: mov qword ptr [rbp - 0x1e8], r13
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3500;

    // 0x180a47dfc: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3521;

    // 0x180a47e27: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3188;

    // 0x180a47e51: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xa6;
    *(uint8_t*)0x7fff001fed1e = 0x21;
    *(uint8_t*)0x7fff001fed1d = 0x3c;
    *(uint8_t*)0x7fff001fed1c = 0xbb;
    *(uint8_t*)0x7fff001fed1b = 0xe8;
    *(uint8_t*)0x7fff001fed1a = 0x3c;
    *(uint8_t*)0x7fff001fed19 = 0x1f;
    *(uint64_t*)0x7fff001fed18 = v3634;

    // 0x180a47e62: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x1;
    *(uint8_t*)0x7fff001fec1b = 0x7f;
    *(uint8_t*)0x7fff001fec1a = 0xff;
    *(uint8_t*)0x7fff001fec19 = 0xb6;
    *(uint64_t*)0x7fff001fec18 = v3649;

    // 0x180a47e6e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t241;
    *(uint8_t*)0x7fff001fedce = t242;
    *(uint8_t*)0x7fff001fedcd = t243;
    *(uint8_t*)0x7fff001fedcc = t244;
    *(uint8_t*)0x7fff001fedcb = t245;
    *(uint8_t*)0x7fff001fedca = t246;
    *(uint8_t*)0x7fff001fedc9 = t247;
    *(uint64_t*)0x7fff001fedc8 = v3662;

    // 0x180a47e7a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t248;
    *(uint8_t*)0x7fff001fed76 = t249;
    *(uint8_t*)0x7fff001fed75 = t250;
    *(uint8_t*)0x7fff001fed74 = t251;
    *(uint8_t*)0x7fff001fed73 = t252;
    *(uint8_t*)0x7fff001fed72 = t253;
    *(uint8_t*)0x7fff001fed71 = t254;
    *(uint64_t*)0x7fff001fed70 = v3675;

    // 0x180a47e89: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t255;
    *(uint8_t*)0x7fff001fed66 = t256;
    *(uint8_t*)0x7fff001fed65 = t257;
    *(uint8_t*)0x7fff001fed64 = t258;
    *(uint8_t*)0x7fff001fed63 = t259;
    *(uint8_t*)0x7fff001fed62 = t260;
    *(uint8_t*)0x7fff001fed61 = t261;
    *(uint64_t*)0x7fff001fed60 = v3688;

    // 0x180a47e98: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t262;
    *(uint8_t*)0x7fff001fec8e = t263;
    *(uint8_t*)0x7fff001fec8d = t264;
    *(uint8_t*)0x7fff001fec8c = t265;
    *(uint8_t*)0x7fff001fec8b = t266;
    *(uint8_t*)0x7fff001fec8a = t267;
    *(uint8_t*)0x7fff001fec89 = t268;
    *(uint64_t*)0x7fff001fec88 = v3701;

    // 0x180a47ea7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t269;
    *(uint8_t*)0x7fff001fed2e = t270;
    *(uint8_t*)0x7fff001fed2d = t271;
    *(uint8_t*)0x7fff001fed2c = t272;
    *(uint8_t*)0x7fff001fed2b = t273;
    *(uint8_t*)0x7fff001fed2a = t274;
    *(uint8_t*)0x7fff001fed29 = t275;
    *(uint64_t*)0x7fff001fed28 = v3714;

    // 0x180a47eb6: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x60;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x4;
    *(uint64_t*)0x7fff001fec80 = v3727;

    // 0x180a47ec5: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t276;
    *(uint8_t*)0x7fff001fec7e = t277;
    *(uint8_t*)0x7fff001fec7d = t278;
    *(uint8_t*)0x7fff001fec7c = t279;
    *(uint8_t*)0x7fff001fec7b = t280;
    *(uint8_t*)0x7fff001fec7a = t281;
    *(uint8_t*)0x7fff001fec79 = t282;
    *(uint64_t*)0x7fff001fec78 = v3740;

    // 0x180a47ed4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t283;
    *(uint8_t*)0x7fff001fed26 = t284;
    *(uint8_t*)0x7fff001fed25 = t285;
    *(uint8_t*)0x7fff001fed24 = t286;
    *(uint8_t*)0x7fff001fed23 = t287;
    *(uint8_t*)0x7fff001fed22 = t288;
    *(uint8_t*)0x7fff001fed21 = t289;
    *(uint64_t*)0x7fff001fed20 = v3753;

    // 0x180a47ee3: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = t290;
    *(uint8_t*)0x7fff001fec26 = t291;
    *(uint8_t*)0x7fff001fec25 = t292;
    *(uint8_t*)0x7fff001fec24 = t293;
    *(uint8_t*)0x7fff001fec23 = t294;
    *(uint8_t*)0x7fff001fec22 = t295;
    *(uint8_t*)0x7fff001fec21 = t296;
    *(uint64_t*)0x7fff001fec20 = v3766;

    // 0x180a47eea: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint8_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint128_t*)0x7fff001ff130 = 0x0;

    // 0x180a47ef9: movdqu xmmword ptr [rsi + r9], xmm0
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint8_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint128_t*)0x7fff001ff140 = 0x0;

    // 0x180a47f02: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint32_t*)0x7fff001ff130 = 0x20;

    // 0x180a47f14: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5fd098f8a644fec2;

    // 0x180a48004: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t297;
    *(uint8_t*)0x7fff001fecce = t298;
    *(uint8_t*)0x7fff001feccd = t299;
    *(uint8_t*)0x7fff001feccc = t300;
    *(uint8_t*)0x7fff001feccb = t301;
    *(uint8_t*)0x7fff001fecca = t302;
    *(uint8_t*)0x7fff001fecc9 = t303;
    *(uint64_t*)0x7fff001fecc8 = v3647;

    // 0x180a48050: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3847;

    // 0x180a48067: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v4179;

    // 0x180a48076: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4196;

    // 0x180a48085: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4213;

    // 0x180a48094: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4230;

    // 0x180a480a3: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4247;

    // 0x180a480bf: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x10;
    *(uint8_t*)0x7fff001fecd6 = 0xfa;
    *(uint8_t*)0x7fff001fecd5 = 0x68;
    *(uint8_t*)0x7fff001fecd4 = 0xc7;
    *(uint8_t*)0x7fff001fecd3 = 0x56;
    *(uint8_t*)0x7fff001fecd2 = 0x25;
    *(uint8_t*)0x7fff001fecd1 = 0xbe;
    *(uint64_t*)0x7fff001fecd0 = v4268;

    // 0x180a480d3: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x4d;
    *(uint8_t*)0x7fff001fecc6 = 0x83;
    *(uint8_t*)0x7fff001fecc5 = 0x78;
    *(uint8_t*)0x7fff001fecc4 = 0x42;
    *(uint8_t*)0x7fff001fecc3 = 0x3e;
    *(uint8_t*)0x7fff001fecc2 = 0x6f;
    *(uint8_t*)0x7fff001fecc1 = 0xd9;
    *(uint64_t*)0x7fff001fecc0 = v4288;

    // 0x180a480dd: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x4d;
    *(uint8_t*)0x7fff001fecae = 0x83;
    *(uint8_t*)0x7fff001fecad = 0x78;
    *(uint8_t*)0x7fff001fecac = 0x42;
    *(uint8_t*)0x7fff001fecab = 0x3e;
    *(uint8_t*)0x7fff001fecaa = 0x6f;
    *(uint8_t*)0x7fff001feca9 = 0xd9;
    *(uint64_t*)0x7fff001feca8 = v4307;

    // 0x180a480fa: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4264;

    // 0x180a48109: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180a4811e: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a4812e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x32;
    *(uint8_t*)0x7fff001fee16 = 0x98;
    *(uint8_t*)0x7fff001fee15 = 0x31;
    *(uint8_t*)0x7fff001fee14 = 0xb3;
    *(uint8_t*)0x7fff001fee13 = 0x2f;
    *(uint8_t*)0x7fff001fee12 = 0x2d;
    *(uint8_t*)0x7fff001fee11 = 0xeb;
    *(uint64_t*)0x7fff001fee10 = v3837;

    // 0x180a48184: mov ecx, esi
    *(bytes<0>*)<sym> = t304;

    // 0x180a481bb: mov qword ptr [rbp - 0x1d0], r12
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xee;
    *(uint64_t*)0x7fff001fec60 = v2673;

    // 0x180a481cb: mov ecx, esi
    *(bytes<0>*)<sym> = t305;

    // 0x180a4820b: cmp r12, rcx
    *(bytes<0>*)<sym> = t306;

    // 0x180a48212: mov edi, esi
    *(bytes<0>*)<sym> = t307;

    // 0x180a48214: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = t308;
    *(uint32_t*)0x7fff001fed58 = t307;

    // 0x180a48242: mov ecx, esi
    *(bytes<0>*)<sym> = t309;

    // 0x180a48251: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t310;
    *(uint8_t*)0x7fff001fedee = t311;
    *(uint8_t*)0x7fff001feded = t312;
    *(uint8_t*)0x7fff001fedec = t313;
    *(uint8_t*)0x7fff001fedeb = t314;
    *(uint8_t*)0x7fff001fedea = t315;
    *(uint8_t*)0x7fff001fede9 = t316;
    *(uint64_t*)0x7fff001fede8 = v4573;

    // 0x180a48261: cmp r13, rcx
    *(bytes<0>*)<sym> = t317;

    // 0x180a48267: mov dword ptr [rbp - 0xdc], ebx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t318;
    *(uint32_t*)0x7fff001fed54 = t319;

    // 0x180a48291: mov ecx, esi
    *(bytes<0>*)<sym> = t320;

    // 0x180a4829d: and ebx, edi
    *(bytes<0>*)<sym> = t321;

    // 0x180a4829f: mov dword ptr [rbp - 0x28], ebx
    *(uint8_t*)0x7fff001fee0b = t322;
    *(uint8_t*)0x7fff001fee0a = t323;
    *(uint8_t*)0x7fff001fee09 = t324;
    *(uint32_t*)0x7fff001fee08 = v4878;

    // 0x180a482af: cmp r13, rcx
    *(bytes<0>*)<sym> = t325;

    // 0x180a482ba: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = t326;
    *(uint32_t*)0x7fff001fedfc = t327;

    // 0x180a482bf: and ecx, eax
    *(bytes<0>*)<sym> = t328;

    // 0x180a482e3: cmp rax, r14
    *(bytes<0>*)<sym> = 0x94b42236cfb6a9fa;

    // 0x180a4831e: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4978;

    // 0x180a4832c: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5054;

    // 0x180a48367: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t329;
    *(uint8_t*)0x7fff001fecb6 = t330;
    *(uint8_t*)0x7fff001fecb5 = t331;
    *(uint8_t*)0x7fff001fecb4 = t332;
    *(uint8_t*)0x7fff001fecb3 = t333;
    *(uint8_t*)0x7fff001fecb2 = t334;
    *(uint8_t*)0x7fff001fecb1 = t335;
    *(uint64_t*)0x7fff001fecb0 = v5120;

    // 0x180a48389: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t336;
    *(uint8_t*)0x7fff001feca6 = t337;
    *(uint8_t*)0x7fff001feca5 = t338;
    *(uint8_t*)0x7fff001feca4 = t339;
    *(uint8_t*)0x7fff001feca3 = t340;
    *(uint8_t*)0x7fff001feca2 = t341;
    *(uint8_t*)0x7fff001feca1 = t342;
    *(uint64_t*)0x7fff001feca0 = v5166;

    // 0x180a483f7: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x9a;
    *(uint8_t*)0x7fff001fec9e = 0x45;
    *(uint8_t*)0x7fff001fec9d = 0x95;
    *(uint8_t*)0x7fff001fec9c = 0xac;
    *(uint8_t*)0x7fff001fec9b = 0xa9;
    *(uint8_t*)0x7fff001fec9a = 0x10;
    *(uint8_t*)0x7fff001fec99 = 0x24;
    *(uint64_t*)0x7fff001fec98 = v5286;

    // 0x180a4848b: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v5457;

    // 0x180a484e4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x905c66d1c66ca8ed;

    // 0x180a48523: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5629;

    // 0x180a48568: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5717;

    // 0x180a48573: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5735;

    // 0x180a48581: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5754;

    // 0x180a485a6: cmp r13, rax
    *(bytes<0>*)<sym> = 0xed494cadeaf4a728;

    // 0x180a485ad: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180a485ee: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5600ab54ceedf660;

    // 0x180a485f5: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180a48639: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xafc2f742de75547c;

    // 0x180a4863f: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180a48652: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5995;

    // 0x180a48677: mov ecx, eax
    *(bytes<0>*)<sym> = t343;

    // 0x180a48687: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t344;
    *(uint8_t*)0x7fff001fedb6 = t345;
    *(uint8_t*)0x7fff001fedb5 = t346;
    *(uint8_t*)0x7fff001fedb4 = t347;
    *(uint8_t*)0x7fff001fedb3 = t348;
    *(uint8_t*)0x7fff001fedb2 = t349;
    *(uint8_t*)0x7fff001fedb1 = t350;
    *(uint64_t*)0x7fff001fedb0 = v6069;

    // 0x180a486dd: mov ecx, edx
    *(bytes<0>*)<sym> = t351;

    // 0x180a4870c: mov ecx, edx
    *(bytes<0>*)<sym> = t352;

    // 0x180a4874e: mov ecx, edx
    *(bytes<0>*)<sym> = t353;

    // 0x180a48786: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6373;

    // 0x180a487ba: mov ecx, edx
    *(bytes<0>*)<sym> = t354;

    // 0x180a487d9: cmp r14, rcx
    *(bytes<0>*)<sym> = t355;

    // 0x180a4880f: mov ecx, edx
    *(bytes<0>*)<sym> = t356;

    // 0x180a4881a: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6543;

    // 0x180a48828: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t357;
    *(uint8_t*)0x7fff001fecde = t358;
    *(uint8_t*)0x7fff001fecdd = t359;
    *(uint8_t*)0x7fff001fecdc = t360;
    *(uint8_t*)0x7fff001fecdb = t361;
    *(uint8_t*)0x7fff001fecda = t362;
    *(uint8_t*)0x7fff001fecd9 = t363;
    *(uint64_t*)0x7fff001fecd8 = v6572;

    // 0x180a48835: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v6127;

    // 0x180a48842: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6386;

    // 0x180a488c0: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v6773;

    // 0x180a488fd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xab6ad55944ff385a;

    // 0x180a48904: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6849;

    // 0x180a48947: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xea64d4813b75fe59;

    // 0x180a4894e: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180a4895f: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6492;

    // 0x180a4899d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x72eb02de4e1dba79;

    // 0x180a489a6: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x180a489db: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xdd;
    *(uint8_t*)0x7fff001fece6 = 0xd8;
    *(uint8_t*)0x7fff001fece5 = 0x3f;
    *(uint8_t*)0x7fff001fece4 = 0x85;
    *(uint8_t*)0x7fff001fece3 = 0x26;
    *(uint8_t*)0x7fff001fece2 = 0xe8;
    *(uint8_t*)0x7fff001fece1 = 0x64;
    *(uint64_t*)0x7fff001fece0 = v7110;

    // 0x180a48a23: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xa9;
    *(uint8_t*)0x7fff001fee06 = 0x1a;
    *(uint8_t*)0x7fff001fee05 = 0x7a;
    *(uint8_t*)0x7fff001fee04 = 0x24;
    *(uint8_t*)0x7fff001fee03 = 0x6b;
    *(uint8_t*)0x7fff001fee02 = 0x19;
    *(uint8_t*)0x7fff001fee01 = 0xf8;
    *(uint64_t*)0x7fff001fee00 = v7209;

    // 0x180a48a3e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7242;

    // 0x180a48a49: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t364;
    *(uint8_t*)0x7fff001fed9e = t365;
    *(uint8_t*)0x7fff001fed9d = t366;
    *(uint8_t*)0x7fff001fed9c = t367;
    *(uint8_t*)0x7fff001fed9b = t368;
    *(uint8_t*)0x7fff001fed9a = t369;
    *(uint8_t*)0x7fff001fed99 = t370;
    *(uint64_t*)0x7fff001fed98 = v7264;

    // 0x180a48a82: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7329;

    // 0x180a48a8f: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7198;

    // 0x180a48a9e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf1;
    *(uint64_t*)0x7fff001fed80 = v7378;

    // 0x180a48b23: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7561;

    // 0x180a48b7c: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7664;

    // 0x180a48bf0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x15;
    *(uint8_t*)0x7fff001fedde = 0x17;
    *(uint8_t*)0x7fff001feddd = 0x9;
    *(uint8_t*)0x7fff001feddc = 0x6e;
    *(uint8_t*)0x7fff001feddb = 0x31;
    *(uint8_t*)0x7fff001fedda = 0xbd;
    *(uint8_t*)0x7fff001fedd9 = 0x6f;
    *(uint64_t*)0x7fff001fedd8 = v7789;

    // 0x180a48c1d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v7846;

    // 0x180a48c3c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t371;
    *(uint8_t*)0x7fff001fed8e = t372;
    *(uint8_t*)0x7fff001fed8d = t373;
    *(uint8_t*)0x7fff001fed8c = t374;
    *(uint8_t*)0x7fff001fed8b = t375;
    *(uint8_t*)0x7fff001fed8a = t376;
    *(uint8_t*)0x7fff001fed89 = t377;
    *(uint64_t*)0x7fff001fed88 = v7881;

    // 0x180a48c5b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t378;
    *(uint8_t*)0x7fff001fed7e = t379;
    *(uint8_t*)0x7fff001fed7d = t380;
    *(uint8_t*)0x7fff001fed7c = t381;
    *(uint8_t*)0x7fff001fed7b = t382;
    *(uint8_t*)0x7fff001fed7a = t383;
    *(uint8_t*)0x7fff001fed79 = t384;
    *(uint64_t*)0x7fff001fed78 = v7916;

    // 0x180a48c8e: mov edx, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t327;

    // 0x180a48c93: mov eax, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t307;

    // 0x180a48ce9: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8105;

    // 0x180a48d2f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8188;

    // 0x180a48d85: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a48d8d: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a48dc6: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a48ddc: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a48dee: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a48dfc: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a48e87: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x3d6ff7;

    // 0x180a48e9a: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8688;

    // 0x180a48eab: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x12dc63;

    // 0x180a48eb8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xa9;
    *(uint8_t*)0x7fff001fee46 = 0x1a;
    *(uint8_t*)0x7fff001fee45 = 0x7a;
    *(uint8_t*)0x7fff001fee44 = 0x24;
    *(uint8_t*)0x7fff001fee43 = 0x6b;
    *(uint8_t*)0x7fff001fee42 = 0x19;
    *(uint8_t*)0x7fff001fee41 = 0xf8;
    *(uint64_t*)0x7fff001fee40 = v8739;

    // 0x180a48ec3: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
    *(uint64_t*)0x7fff001fee48 = v8752;

    // 0x180a48ecf: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xf1;
    *(uint64_t*)0x7fff001fee78 = v8765;

    // 0x180a48ed8: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8778;

    // 0x180a48edd: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7654;

    // 0x180a48eec: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v8802;

    // 0x180a48ef4: mov qword ptr [r12 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7720;

    // 0x180a48f00: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x15;
    *(uint8_t*)0x7fff001fef0e = 0x17;
    *(uint8_t*)0x7fff001fef0d = 0x9;
    *(uint8_t*)0x7fff001fef0c = 0x6e;
    *(uint8_t*)0x7fff001fef0b = 0x31;
    *(uint8_t*)0x7fff001fef0a = 0xbd;
    *(uint8_t*)0x7fff001fef09 = 0x6f;
    *(uint64_t*)0x7fff001fef08 = v8826;

    // 0x180a48f08: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t392;
    *(uint8_t*)0x7fff001fef36 = t393;
    *(uint8_t*)0x7fff001fef35 = t394;
    *(uint8_t*)0x7fff001fef34 = t395;
    *(uint8_t*)0x7fff001fef33 = t396;
    *(uint8_t*)0x7fff001fef32 = t397;
    *(uint8_t*)0x7fff001fef31 = t398;
    *(uint64_t*)0x7fff001fef30 = v7822;

    // 0x180a48f17: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8850;

    // 0x180a48f26: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
    *(uint64_t*)0x7fff001fef60 = v8863;

    // 0x180a48f35: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t406;
    *(uint8_t*)0x7fff001fef7e = t407;
    *(uint8_t*)0x7fff001fef7d = t408;
    *(uint8_t*)0x7fff001fef7c = t409;
    *(uint8_t*)0x7fff001fef7b = t410;
    *(uint8_t*)0x7fff001fef7a = t411;
    *(uint8_t*)0x7fff001fef79 = t412;
    *(uint64_t*)0x7fff001fef78 = v8876;

    // 0x180a48f44: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8889;

    // 0x180a48f4c: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8207;

    // 0x180a48fa4: and esi, 0xffffff00
    *(bytes<0>*)<sym> = t413;

    // 0x180a48fad: movzx esi, bl
    *(bytes<0>*)<sym> = t414;
    *(bytes<0>*)<sym> = t415;

    // 0x180a48fb0: or esi, r8d
    *(bytes<0>*)<sym> = t416;

    // 0x180a48fc7: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0xd2;
    *(uint8_t*)0x7fff001fefb6 = 0x18;
    *(uint8_t*)0x7fff001fefb5 = 0x1e;
    *(uint8_t*)0x7fff001fefb4 = 0xfb;
    *(uint8_t*)0x7fff001fefb3 = 0x15;
    *(uint8_t*)0x7fff001fefb2 = 0x72;
    *(uint8_t*)0x7fff001fefb1 = 0xfd;
    *(uint64_t*)0x7fff001fefb0 = v9054;

    // 0x180a48fe7: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t417;
    *(uint8_t*)0x7fff001fefbe = t418;
    *(uint8_t*)0x7fff001fefbd = t419;
    *(uint8_t*)0x7fff001fefbc = t420;
    *(uint8_t*)0x7fff001fefbb = t421;
    *(uint8_t*)0x7fff001fefba = t422;
    *(uint8_t*)0x7fff001fefb9 = t423;
    *(uint64_t*)0x7fff001fefb8 = v9089;

    // 0x180a4906e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa7;
    *(uint8_t*)0x7fff001fefde = 0x83;
    *(uint8_t*)0x7fff001fefdd = 0xd7;
    *(uint8_t*)0x7fff001fefdc = 0xe;
    *(uint8_t*)0x7fff001fefdb = 0x92;
    *(uint8_t*)0x7fff001fefda = 0x7a;
    *(uint8_t*)0x7fff001fefd9 = 0x64;
    *(uint64_t*)0x7fff001fefd8 = v9251;

    // 0x180a490c9: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x40;
    *(uint8_t*)0x7fff001fefe1 = 0xc5;
    *(uint64_t*)0x7fff001fefe0 = v9352;

    // 0x180a490ed: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0x78;
    *(uint64_t*)0x7fff001fefe8 = v9393;

    // 0x1803c7cb3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x1803c7cb8;

    // 0x1803c7cc0: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x7c;
    *(uint64_t*)0x7fff001feff8 = 0x1803c7cc2;

    // 0xd2181efb15734026: add byte ptr [rax], al
    *(uint8_t*)0xd2181efb1572fd06 = 0x66;
```
