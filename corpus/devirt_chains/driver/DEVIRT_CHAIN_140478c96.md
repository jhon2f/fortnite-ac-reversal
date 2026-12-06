# Devirtualized pseudocode — chain driver_140478c96

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140478c96` |
| seed | `0x5084cef6b0efaab2` |
| insns_emulated | `3405` |
| expected_insns | `731` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x88fe3a782caccb8c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 704 |
| raw mem_writes | 6135 |
| stmts after lifting | 1699 |
| constant-only writes before fold | 948 |
| constant-only writes after fold  | 948 |
| byte-stores coalesced | 85 |
| stmts killed by DCE | 456 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x88fe3a782cacb724
   rcx = 0x0
   rdx = 0x7fff001ff028
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x88fe3a782caccb8e
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2794)
    t2 = (v2928 ^ v2403)
    t3 = (v2975 + v2956)
    t4 = (v3986 ^ v3984)
    t5 = (v3988 * v3984)
    t6 = (v3999 >> 0x3c)
    t7 = (v4008 >> 0x20)
    t8 = (v4010 >> (zext<64>(extract<7:0>(v4001)) & 0x3f))
    t9 = (v4026 ^ v4024)
   t10 = (v4028 * v4024)
   t11 = (v4039 >> 0x3c)
   t12 = (v4048 >> 0x20)
   t13 = (v4050 >> (zext<64>(extract<7:0>(v4041)) & 0x3f))
   t14 = (v4017 ^ v3995)
   t15 = (v4064 * v3984)
   t16 = (v4057 ^ v4035)
   t17 = (v4075 * v4024)
   t18 = (v4088 ^ v4086)
   t19 = (v4090 * v4086)
   t20 = (v4101 >> 0x3c)
   t21 = (v4110 >> 0x20)
   t22 = (v4112 >> (zext<64>(extract<7:0>(v4103)) & 0x3f))
   t23 = (v4119 ^ v4097)
   t24 = (v4126 * v4086)
   t25 = (v4133 ^ v4082)
   t26 = (v4146 ^ v4144)
   t27 = (v4148 * v4144)
   t28 = (v4159 >> 0x3c)
   t29 = (v4168 >> 0x20)
   t30 = (v4170 >> (zext<64>(extract<7:0>(v4161)) & 0x3f))
   t31 = (v4184 ^ v4137)
   t32 = (v4177 ^ v4155)
   t33 = (v4193 * v4144)
   t34 = (v4200 ^ v4082)
   t35 = (v4211 ^ v4204)
   t36 = (v4071 ^ v4082)
   t37 = (v4238 + v4220)
   t38 = (v4213 | v4186)
   t39 = concat(0x0, ((v4260 == 1) ? 0x1 : 0x0))
   t40 = (v4266 ^ v4264)
   t41 = (v4268 * v4264)
   t42 = (v4279 >> 0x3c)
   t43 = (v4288 >> 0x20)
   t44 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t45 = (v4297 ^ v4275)
   t46 = (v4304 * v4264)
   t47 = (v4311 ^ v4082)
   t48 = concat(0x0, ((v4330 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4336)
   t50 = (v4359 ^ v4357)
   t51 = (v4361 * v4357)
   t52 = (v4372 >> 0x3c)
   t53 = (v4381 >> 0x20)
   t54 = (v4383 >> (zext<64>(extract<7:0>(v4374)) & 0x3f))
   t55 = (v4399 ^ v4397)
   t56 = (v4401 * v4397)
   t57 = (v4412 >> 0x3c)
   t58 = (v4421 >> 0x20)
   t59 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t60 = (v4390 ^ v4368)
   t61 = (v4437 * v4357)
   t62 = (v4430 ^ v4408)
   t63 = (v4448 * v4397)
   t64 = (v4444 ^ v4455)
   t65 = (v4466 ^ v4459)
   t66 = (v4477 ^ v4475)
   t67 = (v4479 * v4475)
   t68 = (v4490 >> 0x3c)
   t69 = (v4499 >> 0x20)
   t70 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t71 = (v4508 ^ v4486)
   t72 = (v4515 * v4475)
   t73 = (v4522 ^ v4455)
   t74 = (v4533 ^ v4526)
   t75 = (v4240 * v4344)
   t76 = (v4568 - v4542)
   t77 = (v4535 | v4468)
   t78 = concat(extract<63:8>(v4408), ((v4587 == 1) ? 0x1 : 0x0))
   t79 = (v4593 ^ v4591)
   t80 = (v4595 * v4591)
   t81 = (v4606 >> 0x3c)
   t82 = (v4615 >> 0x20)
   t83 = (v4617 >> (zext<64>(extract<7:0>(v4608)) & 0x3f))
   t84 = (v4624 ^ v4602)
   t85 = (v4631 * v4591)
   t86 = (v4638 ^ v4455)
   t87 = concat(0x0, ((v4671 == 1) ? 0x1 : 0x0))
   t88 = (v3815 ^ v4677)
   t89 = (v4679 * v4677)
   t90 = (v4690 >> 0x3c)
   t91 = (v4699 >> 0x20)
   t92 = (v4701 >> (zext<64>(extract<7:0>(v4692)) & 0x3f))
   t93 = (v4708 ^ v4686)
   t94 = (v4735 * v4677)
   t95 = (v4742 ^ v4455)
   t96 = (v4746 - v4753)
   t97 = (v4769 + v4761)
   t98 = (v4989 - v4783)
   t99 = (v5193 - v4783)
  t100 = (v5211 + v5203)
  t101 = (v5223 ^ v5221)
  t102 = (v5225 * v5221)
  t103 = (v5236 >> 0x3c)
  t104 = (v5245 >> 0x20)
  t105 = (v5247 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
  t106 = (v5254 ^ v5232)
  t107 = (v5270 ^ v5268)
  t108 = (v5272 * v5268)
  t109 = (v5283 >> 0x3c)
  t110 = (v5292 >> 0x20)
  t111 = (v5294 >> (zext<64>(extract<7:0>(v5285)) & 0x3f))
  t112 = (v5261 * v5221)
  t113 = (v5301 ^ v5279)
  t114 = (v5312 * v5268)
  t115 = (v5319 ^ v5308)
  t116 = (v5332 ^ v5330)
  t117 = (v5334 * v5330)
  t118 = (v5345 >> 0x3c)
  t119 = (v5354 >> 0x20)
  t120 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
  t121 = (v5370 ^ v5323)
  t122 = (v5363 ^ v5341)
  t123 = (v5379 * v5330)
  t124 = (v5386 ^ v5308)
  t125 = (v5397 ^ v5390)
  t126 = (v5399 | v5372)
  t127 = (v5415 ^ v5413)
  t128 = (v5417 * v5413)
  t129 = (v5428 >> 0x3c)
  t130 = (v5437 >> 0x20)
  t131 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
  t132 = (v5446 ^ v5424)
  t133 = (v5453 * v5413)
  t134 = (v5460 ^ v5308)
  t135 = (v5471 ^ v5464)
  t136 = (v5505 - v5497)
  t137 = (v5473 | v5406)
  t138 = concat(0x0, ((v5544 == 1) ? 0x1 : 0x0))
  t139 = (v5548 - v3800)
  t140 = (v5550 * v5567)
  t141 = (v5585 + v3800)
  t142 = (v5625 ^ v5627)
  t143 = (v5629 * v5627)
  t144 = (v5640 >> 0x3c)
  t145 = (v5649 >> 0x20)
  t146 = (v5651 >> (zext<64>(extract<7:0>(v5642)) & 0x3f))
  t147 = (v5658 ^ v5636)
  t148 = (v5672 * v5627)
  t149 = (v5679 ^ v5308)
  t150 = (v5683 - v4783)
  t151 = (v5722 + v5714)
  t152 = (v5497 + v3774)
  t153 = (v5748 + v5740)
  t154 = (v5793 * v4337)
  t155 = (v5810 + v5795)
  t156 = (v5868 + v5860)
  t157 = (v5890 + v5882)
  t158 = (v5810 + v5904)
  t159 = (v5937 - v5944)
  t160 = (v5954 + v5946)
  t161 = (v5972 + v5964)
  t162 = (v5996 + v5988)
  t163 = (v6023 - v5944)
  t164 = (v6087 * v6089)
  t165 = (v6120 * v6109)
  t166 = (v6128 + v6118)
  t167 = (v6160 - v6153)
  t168 = (v6162 * v5567)
  t169 = (v2956 + v3800)
  t170 = (v6174 - v6153)
  t171 = (v6176 - v6170)
  t172 = (v6198 - v6170)
  t173 = (v6228 + v6170)
  t174 = (v6252 + v6244)
  t175 = (v6283 + v6281)
  t176 = (v6293 - v6285)
  t177 = (v6307 + v6285)
  t178 = (v6091 + v3802)
  t179 = (v6421 + v6413)
  t180 = (v6423 + v5762)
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
  t265 = extract<63:56>(v2794)
  t266 = extract<55:48>(v2794)
  t267 = extract<47:40>(v2794)
  t268 = extract<39:32>(v2794)
  t269 = extract<31:24>(v2794)
  t270 = extract<23:16>(v2794)
  t271 = extract<15:8>(v2794)
  t272 = extract<63:56>(v2902)
  t273 = extract<55:48>(v2902)
  t274 = extract<47:40>(v2902)
  t275 = extract<39:32>(v2902)
  t276 = extract<31:24>(v2902)
  t277 = extract<23:16>(v2902)
  t278 = extract<15:8>(v2902)
  t279 = extract<63:56>(v2936)
  t280 = extract<55:48>(v2936)
  t281 = extract<47:40>(v2936)
  t282 = extract<39:32>(v2936)
  t283 = extract<31:24>(v2936)
  t284 = extract<23:16>(v2936)
  t285 = extract<15:8>(v2936)
  t286 = extract<63:56>(v2977)
  t287 = extract<55:48>(v2977)
  t288 = extract<47:40>(v2977)
  t289 = extract<39:32>(v2977)
  t290 = extract<31:24>(v2977)
  t291 = extract<23:16>(v2977)
  t292 = extract<15:8>(v2977)
  t293 = extract<63:56>(v3787)
  t294 = extract<55:48>(v3787)
  t295 = extract<47:40>(v3787)
  t296 = extract<39:32>(v3787)
  t297 = extract<31:24>(v3787)
  t298 = extract<23:16>(v3787)
  t299 = extract<15:8>(v3787)
  t300 = extract<63:56>(v4220)
  t301 = extract<55:48>(v4220)
  t302 = extract<47:40>(v4220)
  t303 = extract<39:32>(v4220)
  t304 = extract<31:24>(v4220)
  t305 = extract<23:16>(v4220)
  t306 = extract<15:8>(v4220)
  t307 = (v4315 - v4322)
  t308 = (extract<31:0>(v4334) & extract<31:0>(v4262))
  t309 = extract<63:56>(v4337)
  t310 = extract<55:48>(v4337)
  t311 = extract<47:40>(v4337)
  t312 = extract<39:32>(v4337)
  t313 = extract<31:24>(v4336)
  t314 = extract<23:16>(v4336)
  t315 = extract<15:8>(v4336)
  t316 = (v4649 - v4656)
  t317 = extract<63:56>(v5567)
  t318 = extract<55:48>(v5567)
  t319 = extract<47:40>(v5567)
  t320 = extract<39:32>(v5567)
  t321 = extract<63:56>(v5589)
  t322 = extract<55:48>(v5589)
  t323 = extract<47:40>(v5589)
  t324 = extract<39:32>(v5589)
  t325 = extract<31:24>(v5589)
  t326 = extract<23:16>(v5589)
  t327 = extract<15:8>(v5589)
  t328 = extract<63:56>((v2956 + v3800))
  t329 = extract<55:48>((v2956 + v3800))
  t330 = extract<47:40>((v2956 + v3800))
  t331 = extract<39:32>((v2956 + v3800))
  t332 = extract<31:24>((v2956 + v3800))
  t333 = extract<23:16>((v2956 + v3800))
  t334 = extract<15:8>((v2956 + v3800))
  t335 = extract<63:56>(v5762)
  t336 = extract<55:48>(v5762)
  t337 = extract<47:40>(v5762)
  t338 = extract<39:32>(v5762)
  t339 = extract<31:24>(v5762)
  t340 = extract<23:16>(v5762)
  t341 = extract<15:8>(v5762)
  t342 = extract<63:56>(v6063)
  t343 = extract<55:48>(v6063)
  t344 = extract<47:40>(v6063)
  t345 = extract<39:32>(v6063)
  t346 = extract<31:24>(v6063)
  t347 = extract<23:16>(v6063)
  t348 = extract<15:8>(v6063)
  t349 = extract<63:56>(v6053)
  t350 = extract<55:48>(v6053)
  t351 = extract<47:40>(v6053)
  t352 = extract<39:32>(v6053)
  t353 = extract<31:24>(v6053)
  t354 = extract<23:16>(v6053)
  t355 = extract<15:8>(v6053)
  t356 = extract<63:56>(v6132)
  t357 = extract<55:48>(v6132)
  t358 = extract<47:40>(v6132)
  t359 = extract<39:32>(v6132)
  t360 = extract<31:24>(v6132)
  t361 = extract<23:16>(v6132)
  t362 = extract<15:8>(v6132)
  t363 = extract<63:56>(v6262)
  t364 = extract<55:48>(v6262)
  t365 = extract<47:40>(v6262)
  t366 = extract<39:32>(v6262)
  t367 = extract<31:24>(v6262)
  t368 = extract<23:16>(v6262)
  t369 = extract<15:8>(v6262)
  t370 = extract<63:56>(v6317)
  t371 = extract<55:48>(v6317)
  t372 = extract<47:40>(v6317)
  t373 = extract<39:32>(v6317)
  t374 = extract<31:24>(v6317)
  t375 = extract<23:16>(v6317)
  t376 = extract<15:8>(v6317)
  t377 = extract<7:0>(v6499)
  t378 = (0x2 * extract<7:0>(v6499))
  t379 = (0x3 * extract<7:0>(v6499))
  t380 = (0x4 * extract<7:0>(v6499))
  t381 = (0x5 * extract<7:0>(v6499))
  t382 = (0x6 * extract<7:0>(v6499))
  t383 = (0x7 * extract<7:0>(v6499))
  t384 = (0x8 * extract<7:0>(v6499))
  t385 = (0x9 * extract<7:0>(v6499))
  t386 = (0xa * extract<7:0>(v6499))
  t387 = (0xb * extract<7:0>(v6499))
  t388 = (0xc * extract<7:0>(v6499))
  t389 = (0xd * extract<7:0>(v6499))
  t390 = (0xe * extract<7:0>(v6499))
  t391 = (0xf * extract<7:0>(v6499))
  t392 = (0x10 * extract<7:0>(v6499))
  t393 = (0x11 * extract<7:0>(v6499))
  t394 = (0x12 * extract<7:0>(v6499))
  t395 = (0x13 * extract<7:0>(v6499))
  t396 = (0x14 * extract<7:0>(v6499))
  t397 = (0x15 * extract<7:0>(v6499))
  t398 = (0x16 * extract<7:0>(v6499))
  t399 = (0x17 * extract<7:0>(v6499))
  t400 = (0x18 * extract<7:0>(v6499))
  t401 = (0x19 * extract<7:0>(v6499))
  t402 = (0x1a * extract<7:0>(v6499))
  t403 = (0x1b * extract<7:0>(v6499))
  t404 = (0x1c * extract<7:0>(v6499))
  t405 = (0x1d * extract<7:0>(v6499))
  t406 = (0x1e * extract<7:0>(v6499))
  t407 = (0x1f * extract<7:0>(v6499))
  t408 = (0x20 * extract<7:0>(v6499))
  t409 = (0x21 * extract<7:0>(v6499))
  t410 = (0x22 * extract<7:0>(v6499))
  t411 = (0x23 * extract<7:0>(v6499))
  t412 = (0x24 * extract<7:0>(v6499))
  t413 = (0x25 * extract<7:0>(v6499))
  t414 = (0x26 * extract<7:0>(v6499))
  t415 = (0x27 * extract<7:0>(v6499))
  t416 = (0x28 * extract<7:0>(v6499))
  t417 = (0x29 * extract<7:0>(v6499))
  t418 = (0x2a * extract<7:0>(v6499))
  t419 = (0x2b * extract<7:0>(v6499))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14236a39f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14160caad: mov rbp, rsp
    rbp = v2770;

    // 0x14160cab7: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14160cabf: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14160cacb: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14160cada: mov rcx, rax
    rcx = v2809;

    // 0x14160cadd: sub rcx, rdx
    rcx = t1;

    // 0x14160cb26: imul rdx, rcx
    rdx = v2813;

    // 0x14160cb48: xor rdx, qword ptr [r12 + 0x150]
    rdx = t2;

    // 0x14160cb68: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14160cb70: add rdx, rcx
    rdx = t3;

    // 0x14160cbae: mov rdx, r10
    rdx = v3054;

    // 0x14160cbd3: add r10, rcx
    r10 = v3019;

    // 0x14160cc07: sub rax, rcx
    rax = v3158;

    // 0x14160cc1a: add r10, rcx
    r10 = v3184;

    // 0x14160cc21: add r10, rdx
    r10 = v3192;

    // 0x14160cc28: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14160cc35: mov r15, r13
    r15 = v3223;

    // 0x14160cc4d: mov r14, r9
    r14 = v3261;

    // 0x14160cc5f: add r14, rax
    r14 = v3274;

    // 0x14160cc69: mov rsi, r8
    rsi = v3297;

    // 0x14160cc70: add rsi, r14
    rsi = v3289;

    // 0x14160cc77: mov r12, r14
    r12 = v3289;

    // 0x14160ccb6: mov rcx, rsi
    rcx = v3310;

    // 0x14160cd27: mov rax, qword ptr [rbp - 0x40]
    rax = v3223;

    // 0x14160cd3f: mov rdx, rdi
    rdx = v3340;

    // 0x14160cd84: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;

    // 0x14160cd88: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x14160cd8f: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x14160cd97: mov r13, qword ptr [rsi + 0x50]
    r13 = v2054;

    // 0x14160cd9b: mov r10, qword ptr [rsi + 0xc0]
    r10 = v2390;

    // 0x14160cda9: mov rax, qword ptr [rsi + 0x158]
    rax = v2059;

    // 0x14160cdb0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2794;

    // 0x14160cdb4: mov r11, qword ptr [rbp - 8]
    r11 = v2902;

    // 0x14160cde8: mov rdi, rcx
    rdi = v3887;

    // 0x14160cdfe: mov r12, qword ptr [rbp - 0x48]
    r12 = v2807;

    // 0x14160ce0b: sub rcx, rsi
    rcx = v3938;

    // 0x14160ce1b: add rsi, rdi
    rsi = v3902;

    // 0x14160ce23: add rdx, rsi
    rdx = v3964;

    // 0x14160ce30: mov r8, rax
    r8 = v3815;

    // 0x14160ce33: xor r8, rdi
    r8 = t4;

    // 0x14160ce36: imul r8, rdi
    r8 = t5;

    // 0x14160ce3a: mov rcx, r8
    rcx = v3995;

    // 0x14160ce3d: shr rcx, 0x3c
    rcx = t6;

    // 0x14160ce41: mov r11, r8
    r11 = v3995;

    // 0x14160ce44: shr r11, 0x20
    r11 = t7;

    // 0x14160ce48: shr r11, cl
    r11 = t8;

    // 0x14160ce55: mov r10, rax
    r10 = v3815;

    // 0x14160ce58: xor r10, r9
    r10 = t9;

    // 0x14160ce5b: imul r10, r9
    r10 = t10;

    // 0x14160ce5f: mov rcx, r10
    rcx = v4035;

    // 0x14160ce62: shr rcx, 0x3c
    rcx = t11;

    // 0x14160ce66: mov rsi, r10
    rsi = v4035;

    // 0x14160ce69: shr rsi, 0x20
    rsi = t12;

    // 0x14160ce6d: shr rsi, cl
    rsi = t13;

    // 0x14160ce70: xor r11, r8
    r11 = t14;

    // 0x14160ce73: imul r11, rdi
    r11 = t15;

    // 0x14160ce77: xor rsi, r10
    rsi = t16;

    // 0x14160ce7a: imul rsi, r9
    rsi = t17;

    // 0x14160ce88: mov r9, rax
    r9 = v3815;

    // 0x14160ce8b: xor r9, r8
    r9 = t18;

    // 0x14160ce8e: imul r9, r8
    r9 = t19;

    // 0x14160ce92: mov rcx, r9
    rcx = v4097;

    // 0x14160ce95: shr rcx, 0x3c
    rcx = t20;

    // 0x14160ce99: mov rdi, r9
    rdi = v4097;

    // 0x14160ce9c: shr rdi, 0x20
    rdi = t21;

    // 0x14160cea0: shr rdi, cl
    rdi = t22;

    // 0x14160cea3: xor rdi, r9
    rdi = t23;

    // 0x14160cea6: imul rdi, r8
    rdi = t24;

    // 0x14160ceaa: xor rdi, rsi
    rdi = t25;

    // 0x14160ceb7: mov r9, rax
    r9 = v3815;

    // 0x14160ceba: xor r9, r8
    r9 = t26;

    // 0x14160cebd: imul r9, r8
    r9 = t27;

    // 0x14160cec1: mov rcx, r9
    rcx = v4155;

    // 0x14160cec4: shr rcx, 0x3c
    rcx = t28;

    // 0x14160cec8: mov r10, r9
    r10 = v4155;

    // 0x14160cecb: shr r10, 0x20
    r10 = t29;

    // 0x14160cecf: shr r10, cl
    r10 = t30;

    // 0x14160cedc: xor rcx, rdi
    rcx = t31;

    // 0x14160cedf: xor r10, r9
    r10 = t32;

    // 0x14160cee2: imul r10, r8
    r10 = t33;

    // 0x14160cee6: xor r10, rsi
    r10 = t34;

    // 0x14160cef3: xor r8, r10
    r8 = t35;

    // 0x14160cef6: xor r11, rsi
    r11 = t36;

    // 0x14160cf07: add rdi, r11
    rdi = t37;

    // 0x14160cf0c: or r8, rcx
    r8 = t38;

    // 0x14160cf0f: sete bl
    rbx = t39;

    // 0x14160cf1c: mov r9, rax
    r9 = v3815;

    // 0x14160cf1f: xor r9, r8
    r9 = t40;

    // 0x14160cf22: imul r9, r8
    r9 = t41;

    // 0x14160cf26: mov rcx, r9
    rcx = v4275;

    // 0x14160cf29: shr rcx, 0x3c
    rcx = t42;

    // 0x14160cf2d: mov r10, r9
    r10 = v4275;

    // 0x14160cf30: shr r10, 0x20
    r10 = t43;

    // 0x14160cf34: shr r10, cl
    r10 = t44;

    // 0x14160cf37: xor r10, r9
    r10 = t45;

    // 0x14160cf3a: imul r10, r8
    r10 = t46;

    // 0x14160cf3e: xor r10, rsi
    r10 = t47;

    // 0x14160cf53: sete cl
    rcx = t48;

    // 0x14160cf56: and ecx, ebx
    rcx = t49;

    // 0x14160cf58: mov r15, rcx
    r15 = v4337;

    // 0x14160cf69: mov r10, rax
    r10 = v3815;

    // 0x14160cf6c: xor r10, r9
    r10 = t50;

    // 0x14160cf6f: imul r10, r9
    r10 = t51;

    // 0x14160cf73: mov rcx, r10
    rcx = v4368;

    // 0x14160cf76: shr rcx, 0x3c
    rcx = t52;

    // 0x14160cf7a: mov rsi, r10
    rsi = v4368;

    // 0x14160cf7d: shr rsi, 0x20
    rsi = t53;

    // 0x14160cf81: shr rsi, cl
    rsi = t54;

    // 0x14160cf8e: mov rbx, rax
    rbx = v3815;

    // 0x14160cf91: xor rbx, r11
    rbx = t55;

    // 0x14160cf94: imul rbx, r11
    rbx = t56;

    // 0x14160cf98: mov rcx, rbx
    rcx = v4408;

    // 0x14160cf9b: shr rcx, 0x3c
    rcx = t57;

    // 0x14160cf9f: mov r8, rbx
    r8 = v4408;

    // 0x14160cfa2: shr r8, 0x20
    r8 = t58;

    // 0x14160cfa6: shr r8, cl
    r8 = t59;

    // 0x14160cfa9: xor rsi, r10
    rsi = t60;

    // 0x14160cfac: imul rsi, r9
    rsi = t61;

    // 0x14160cfb0: xor r8, rbx
    r8 = t62;

    // 0x14160cfb3: imul r8, r11
    r8 = t63;

    // 0x14160cfb7: xor rsi, r8
    rsi = t64;

    // 0x14160cfc4: xor r9, rsi
    r9 = t65;

    // 0x14160cfd1: mov r10, rax
    r10 = v3815;

    // 0x14160cfd4: xor r10, rsi
    r10 = t66;

    // 0x14160cfd7: imul r10, rsi
    r10 = t67;

    // 0x14160cfdb: mov rcx, r10
    rcx = v4486;

    // 0x14160cfde: shr rcx, 0x3c
    rcx = t68;

    // 0x14160cfe2: mov r11, r10
    r11 = v4486;

    // 0x14160cfe5: shr r11, 0x20
    r11 = t69;

    // 0x14160cfe9: shr r11, cl
    r11 = t70;

    // 0x14160cfec: xor r11, r10
    r11 = t71;

    // 0x14160cfef: imul r11, rsi
    r11 = t72;

    // 0x14160cff3: xor r11, r8
    r11 = t73;

    // 0x14160d000: xor rcx, r11
    rcx = t74;

    // 0x14160d003: imul rdi, r15
    rdi = t75;

    // 0x14160d00a: mov r15, qword ptr [rbp - 0x18]
    r15 = v3054;

    // 0x14160d01f: sub rsi, rdi
    rsi = t76;

    // 0x14160d026: or rcx, r9
    rcx = t77;

    // 0x14160d029: sete bl
    rbx = t78;

    // 0x14160d036: mov r10, rax
    r10 = v3815;

    // 0x14160d039: xor r10, r9
    r10 = t79;

    // 0x14160d03c: imul r10, r9
    r10 = t80;

    // 0x14160d040: mov rcx, r10
    rcx = v4602;

    // 0x14160d043: shr rcx, 0x3c
    rcx = t81;

    // 0x14160d047: mov r11, r10
    r11 = v4602;

    // 0x14160d04a: shr r11, 0x20
    r11 = t82;

    // 0x14160d04e: shr r11, cl
    r11 = t83;

    // 0x14160d051: xor r11, r10
    r11 = t84;

    // 0x14160d054: imul r11, r9
    r11 = t85;

    // 0x14160d05b: xor r11, r8
    r11 = t86;

    // 0x14160d06e: sete r9b
    r9 = t87;

    // 0x14160d072: mov rbx, r9
    rbx = v4673;

    // 0x14160d07f: xor rax, r9
    rax = t88;

    // 0x14160d082: imul rax, r9
    rax = t89;

    // 0x14160d086: mov rcx, rax
    rcx = v4686;

    // 0x14160d089: shr rcx, 0x3c
    rcx = t90;

    // 0x14160d08d: mov r11, rax
    r11 = v4686;

    // 0x14160d090: shr r11, 0x20
    r11 = t91;

    // 0x14160d094: shr r11, cl
    r11 = t92;

    // 0x14160d0a1: xor r11, rax
    r11 = t93;

    // 0x14160d0a4: imul r11, r9
    r11 = t94;

    // 0x14160d0a8: xor r11, r8
    r11 = t95;

    // 0x14160d0ab: add rsi, rdi
    rsi = v4542;

    // 0x14160d0ae: sub r11, rsi
    r11 = t96;

    // 0x14160d0bb: add r10, r11
    r10 = t97;

    // 0x14160d0c2: add r10, rsi
    r10 = v4753;

    // 0x14160d0cf: mov r11, qword ptr [rbp - 0x40]
    r11 = v3223;

    // 0x14160d0d3: mov rax, r11
    rax = v4793;

    // 0x14160d0d6: xor rax, rdi
    rax = v4791;

    // 0x14160d0dd: mov rcx, rax
    rcx = v4804;

    // 0x14160d0e4: mov rsi, rax
    rsi = v4804;

    // 0x14160d0eb: shr rsi, cl
    rsi = v4819;

    // 0x14160d0fb: mov r9, r11
    r9 = v4793;

    // 0x14160d0fe: xor r9, r8
    r9 = v4840;

    // 0x14160d105: mov rcx, r9
    rcx = v4851;

    // 0x14160d10c: mov rax, r9
    rax = v4851;

    // 0x14160d12e: mov r8, r11
    r8 = v4793;

    // 0x14160d131: xor r8, rdi
    r8 = v4902;

    // 0x14160d138: mov rcx, r8
    rcx = v4913;

    // 0x14160d13f: mov r9, r8
    r9 = v4913;

    // 0x14160d170: mov r9, qword ptr [rbp - 0x30]
    r9 = v2857;

    // 0x14160d181: sub rbx, r10
    rbx = t98;

    // 0x14160d1a1: mov r8, r11
    r8 = v4793;

    // 0x14160d1a4: mov r15, r11
    r15 = v4793;

    // 0x14160d1a7: xor r8, rdi
    r8 = v5025;

    // 0x14160d1ae: mov rcx, r8
    rcx = v5038;

    // 0x14160d1b5: mov r11, r8
    r11 = v5038;

    // 0x14160d1c9: mov r14, qword ptr [rbp - 0x38]
    r14 = v3204;

    // 0x14160d203: mov rsi, r15
    rsi = v5029;

    // 0x14160d206: xor rsi, rdx
    rsi = v5135;

    // 0x14160d20d: mov rcx, rsi
    rcx = v5146;

    // 0x14160d214: mov rdi, rsi
    rdi = v5146;

    // 0x14160d228: mov rax, rdi
    rax = v5186;

    // 0x14160d22b: sub rax, r10
    rax = t99;

    // 0x14160d22e: sub rax, rbx
    rax = v5195;

    // 0x14160d23b: add r11, rax
    r11 = t100;

    // 0x14160d248: mov rsi, r13
    rsi = v3800;

    // 0x14160d24b: xor rsi, rdx
    rsi = t101;

    // 0x14160d24e: imul rsi, rdx
    rsi = t102;

    // 0x14160d252: mov rcx, rsi
    rcx = v5232;

    // 0x14160d255: shr rcx, 0x3c
    rcx = t103;

    // 0x14160d259: mov rax, rsi
    rax = v5232;

    // 0x14160d25c: shr rax, 0x20
    rax = t104;

    // 0x14160d260: shr rax, cl
    rax = t105;

    // 0x14160d263: xor rax, rsi
    rax = t106;

    // 0x14160d270: mov r14, r13
    r14 = v3800;

    // 0x14160d273: xor r14, r8
    r14 = t107;

    // 0x14160d276: imul r14, r8
    r14 = t108;

    // 0x14160d27a: mov rcx, r14
    rcx = v5279;

    // 0x14160d27d: shr rcx, 0x3c
    rcx = t109;

    // 0x14160d281: mov rsi, r14
    rsi = v5279;

    // 0x14160d284: shr rsi, 0x20
    rsi = t110;

    // 0x14160d288: shr rsi, cl
    rsi = t111;

    // 0x14160d28b: imul rax, rdx
    rax = t112;

    // 0x14160d28f: xor rsi, r14
    rsi = t113;

    // 0x14160d292: imul rsi, r8
    rsi = t114;

    // 0x14160d296: xor rsi, rax
    rsi = t115;

    // 0x14160d2a3: mov r8, r13
    r8 = v3800;

    // 0x14160d2a6: xor r8, rdx
    r8 = t116;

    // 0x14160d2a9: imul r8, rdx
    r8 = t117;

    // 0x14160d2ad: mov rcx, r8
    rcx = v5341;

    // 0x14160d2b0: shr rcx, 0x3c
    rcx = t118;

    // 0x14160d2b4: mov r15, r8
    r15 = v5341;

    // 0x14160d2b7: shr r15, 0x20
    r15 = t119;

    // 0x14160d2bb: shr r15, cl
    r15 = t120;

    // 0x14160d2c8: xor rcx, rsi
    rcx = t121;

    // 0x14160d2cb: xor r15, r8
    r15 = t122;

    // 0x14160d2ce: imul r15, rdx
    r15 = t123;

    // 0x14160d2d2: xor r15, rax
    r15 = t124;

    // 0x14160d2df: xor r14, r15
    r14 = t125;

    // 0x14160d2e2: or r14, rcx
    r14 = t126;

    // 0x14160d2ef: mov rsi, r13
    rsi = v3800;

    // 0x14160d2f2: xor rsi, rdx
    rsi = t127;

    // 0x14160d2f5: imul rsi, rdx
    rsi = t128;

    // 0x14160d2f9: mov rcx, rsi
    rcx = v5424;

    // 0x14160d2fc: shr rcx, 0x3c
    rcx = t129;

    // 0x14160d300: mov r8, rsi
    r8 = v5424;

    // 0x14160d303: shr r8, 0x20
    r8 = t130;

    // 0x14160d307: shr r8, cl
    r8 = t131;

    // 0x14160d30a: xor r8, rsi
    r8 = t132;

    // 0x14160d30d: imul r8, rdx
    r8 = t133;

    // 0x14160d311: xor r8, rax
    r8 = t134;

    // 0x14160d31e: xor rcx, r8
    rcx = t135;

    // 0x14160d328: mov r15, qword ptr [rbp - 0x10]
    r15 = v2838;

    // 0x14160d333: add rdx, r10
    rdx = v4783;

    // 0x14160d340: sub rsi, rdx
    rsi = t136;

    // 0x14160d352: or rcx, r14
    rcx = t137;

    // 0x14160d355: sete r8b
    r8 = t138;

    // 0x14160d359: mov r14, qword ptr [rbp - 0x28]
    r14 = v3787;

    // 0x14160d35d: sub r14, r13
    r14 = t139;

    // 0x14160d360: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4337;

    // 0x14160d364: or rcx, qword ptr [rbp - 8]
    rcx = v5558;

    // 0x14160d368: or rcx, qword ptr [rbp - 0x18]
    rcx = v5560;

    // 0x14160d370: imul r14, rcx
    r14 = t140;

    // 0x14160d374: add r14, r13
    r14 = t141;

    // 0x14160d37f: mov r14, r13
    r14 = v3800;

    // 0x14160d38c: xor r14, r12
    r14 = t142;

    // 0x14160d38f: imul r14, r12
    r14 = t143;

    // 0x14160d393: mov rcx, r14
    rcx = v5636;

    // 0x14160d396: shr rcx, 0x3c
    rcx = t144;

    // 0x14160d39a: mov r13, r14
    r13 = v5636;

    // 0x14160d39d: shr r13, 0x20
    r13 = t145;

    // 0x14160d3a1: shr r13, cl
    r13 = t146;

    // 0x14160d3a7: xor r13, r14
    r13 = t147;

    // 0x14160d3aa: imul r13, r12
    r13 = t148;

    // 0x14160d3ae: xor r13, rax
    r13 = t149;

    // 0x14160d3b1: sub r13, r10
    r13 = t150;

    // 0x14160d3b4: sub r13, rbx
    r13 = v5690;

    // 0x14160d3b7: sub r13, r11
    r13 = v5698;

    // 0x14160d3ba: sub r13, rsi
    r13 = v5706;

    // 0x14160d3c7: add rax, r13
    rax = t151;

    // 0x14160d3ca: add rdx, qword ptr [rbp - 0x58]
    rdx = t152;

    // 0x14160d3ce: add rdx, rsi
    rdx = v5732;

    // 0x14160d3db: add rcx, rdx
    rcx = t153;

    // 0x14160d3e2: add rcx, rax
    rcx = v5750;

    // 0x14160d3f6: mov rcx, rax
    rcx = v5783;

    // 0x14160d403: imul r13, qword ptr [rbp - 0x20]
    r13 = t154;

    // 0x14160d408: mov r14, r9
    r14 = v5128;

    // 0x14160d40b: mov r12, qword ptr [rbp - 8]
    r12 = v4550;

    // 0x14160d40f: or r14, r12
    r14 = v5801;

    // 0x14160d41c: lea rdx, [rdi + r13]
    rdx = t155;

    // 0x14160d428: mov rax, qword ptr [rbp - 0x70]
    rax = v4999;

    // 0x14160d42c: or r12, rax
    r12 = v5829;

    // 0x14160d42f: or r12, r9
    r12 = v5128;

    // 0x14160d43a: sub r13, rdx
    r13 = v5795;

    // 0x14160d447: add r10, r13
    r10 = t156;

    // 0x14160d44f: sub r13, r10
    r13 = v5860;

    // 0x14160d45c: add r11, r13
    r11 = t157;

    // 0x14160d463: sub r13, r11
    r13 = v5882;

    // 0x14160d466: add rdi, r13
    rdi = t158;

    // 0x14160d46d: mov rcx, r9
    rcx = v5128;

    // 0x14160d470: or rcx, rax
    rcx = v5829;

    // 0x14160d47d: mov r15, qword ptr [rbp - 0x48]
    r15 = v2807;

    // 0x14160d484: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5589;

    // 0x14160d488: sub r9, rsi
    r9 = t159;

    // 0x14160d495: add rax, r9
    rax = t160;

    // 0x14160d498: sub r13, rdi
    r13 = v5904;

    // 0x14160d4a5: add r9, r13
    r9 = t161;

    // 0x14160d4a8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5515;

    // 0x14160d4b0: sub r13, r9
    r13 = v5964;

    // 0x14160d4bd: add rbx, r13
    rbx = t162;

    // 0x14160d4c4: mov r13, r8
    r13 = v5665;

    // 0x14160d4c7: or r13, rdx
    r13 = v5982;

    // 0x14160d4ce: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2936;

    // 0x14160d4d5: sub rdx, rsi
    rdx = t163;

    // 0x14160d4d8: sub rdx, rax
    rdx = v6025;

    // 0x14160d4db: add rax, rsi
    rax = v5944;

    // 0x14160d4e2: add rax, rdx
    rax = v6041;

    // 0x14160d4e5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;

    // 0x14160d4e9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5762;

    // 0x14160d4fe: mov rax, qword ptr [rbp - 0x20]
    rax = v4337;

    // 0x14160d502: imul r8, rax
    r8 = t164;

    // 0x14160d506: or rax, qword ptr [rbp - 0x18]
    rax = v6089;

    // 0x14160d50a: or r12, r13
    r12 = v6012;

    // 0x14160d50d: or rax, r12
    rax = v6095;

    // 0x14160d510: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3223;

    // 0x14160d514: mov r12, qword ptr [rbp - 0x80]
    r12 = v3887;

    // 0x14160d51b: imul rdx, rax
    rdx = t165;

    // 0x14160d51f: add rdx, r12
    rdx = t166;

    // 0x14160d536: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2977;

    // 0x14160d53d: sub rdx, rax
    rdx = t167;

    // 0x14160d540: imul rdx, qword ptr [rbp - 0x38]
    rdx = t168;

    // 0x14160d545: mov r12, qword ptr [rbp - 0x60]
    r12 = t169;

    // 0x14160d549: sub r12, rax
    r12 = t170;

    // 0x14160d54c: sub r12, rdx
    r12 = t171;

    // 0x14160d553: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2998;

    // 0x14160d55d: sub rcx, rdx
    rcx = t172;

    // 0x14160d560: sub rcx, r12
    rcx = v6206;

    // 0x14160d567: mov r13, rcx
    r13 = v6222;

    // 0x14160d571: add rax, rdx
    rax = t173;

    // 0x14160d574: add rax, r12
    rax = v6236;

    // 0x14160d581: add rcx, rax
    rcx = t174;

    // 0x14160d584: add rcx, r13
    rcx = v6254;

    // 0x14160d58e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3774;

    // 0x14160d592: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4220;

    // 0x14160d596: add rdx, rcx
    rdx = t175;

    // 0x14160d5a3: sub rax, rdx
    rax = t176;

    // 0x14160d5b4: add rax, rdx
    rax = t177;

    // 0x14160d5b7: add rax, r14
    rax = v6309;

    // 0x14160d5ce: add rax, qword ptr [rbp - 8]
    rax = v6338;

    // 0x14160d5d9: add r8, qword ptr [rbp - 0x88]
    r8 = t178;

    // 0x14160d5e0: add r8, qword ptr [rbp - 0x68]
    r8 = v6365;

    // 0x14160d5e4: add r8, r10
    r8 = v6373;

    // 0x14160d5e7: add r8, r11
    r8 = v6381;

    // 0x14160d5ea: add r8, rdi
    r8 = v6389;

    // 0x14160d5ed: add r8, r9
    r8 = v6397;

    // 0x14160d5f0: add r8, rbx
    r8 = v6405;

    // 0x14160d5fd: add rax, r8
    rax = t179;

    // 0x14160d600: add rax, qword ptr [rbp - 0x10]
    rax = t180;

    // 0x14160d604: mov r12, rsi
    r12 = v6061;

    // 0x14160d60e: pop rbp
    rbp = v2057;

    // 0x1403c8d60: mov rsp, r12
    rsp = v6439;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6053;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rax = v6132;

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
    rdx = v6262;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c8d70: call qword ptr [rsp + 8]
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

    // 0x140478cad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14236a3b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14236a3c1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14160caac: push rbp
    *(uint8_t*)0x7fff001fee37 = t237;
    *(uint8_t*)0x7fff001fee36 = t238;
    *(uint8_t*)0x7fff001fee35 = t239;
    *(uint8_t*)0x7fff001fee34 = t240;
    *(uint8_t*)0x7fff001fee33 = t241;
    *(uint8_t*)0x7fff001fee32 = t242;
    *(uint8_t*)0x7fff001fee31 = t243;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14160cac7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t265;
    *(uint8_t*)0x7fff001fee16 = t266;
    *(uint8_t*)0x7fff001fee15 = t267;
    *(uint8_t*)0x7fff001fee14 = t268;
    *(uint8_t*)0x7fff001fee13 = t269;
    *(uint8_t*)0x7fff001fee12 = t270;
    *(uint8_t*)0x7fff001fee11 = t271;
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x14160caed: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x4e7019a445a745f4;

    // 0x14160cb01: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x91b855a1dafb590a;

    // 0x14160cb08: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2857;

    // 0x14160cb16: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x91b855a1dafb5909;

    // 0x14160cb1f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x14160cb2a: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t272;
    *(uint8_t*)0x7fff001fee2e = t273;
    *(uint8_t*)0x7fff001fee2d = t274;
    *(uint8_t*)0x7fff001fee2c = t275;
    *(uint8_t*)0x7fff001fee2b = t276;
    *(uint8_t*)0x7fff001fee2a = t277;
    *(uint8_t*)0x7fff001fee29 = t278;
    *(uint64_t*)0x7fff001fee28 = v2902;

    // 0x14160cb50: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t279;
    *(uint8_t*)0x7fff001fed9e = t280;
    *(uint8_t*)0x7fff001fed9d = t281;
    *(uint8_t*)0x7fff001fed9c = t282;
    *(uint8_t*)0x7fff001fed9b = t283;
    *(uint8_t*)0x7fff001fed9a = t284;
    *(uint8_t*)0x7fff001fed99 = t285;
    *(uint64_t*)0x7fff001fed98 = v2936;

    // 0x14160cb64: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2956;

    // 0x14160cb73: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t286;
    *(uint8_t*)0x7fff001fed96 = t287;
    *(uint8_t*)0x7fff001fed95 = t288;
    *(uint8_t*)0x7fff001fed94 = t289;
    *(uint8_t*)0x7fff001fed93 = t290;
    *(uint8_t*)0x7fff001fed92 = t291;
    *(uint8_t*)0x7fff001fed91 = t292;
    *(uint64_t*)0x7fff001fed90 = v2977;

    // 0x14160cb82: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xbb;
    *(uint8_t*)0x7fff001fed8e = 0x8c;
    *(uint8_t*)0x7fff001fed8d = 0x5d;
    *(uint8_t*)0x7fff001fed8c = 0xe3;
    *(uint8_t*)0x7fff001fed8b = 0x79;
    *(uint8_t*)0x7fff001fed8a = 0x92;
    *(uint8_t*)0x7fff001fed89 = 0xe2;
    *(uint64_t*)0x7fff001fed88 = v2998;

    // 0x14160cba3: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xc95bac89e4df5db4;

    // 0x14160cba6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x49;
    *(uint8_t*)0x7fff001fedee = 0xa2;
    *(uint8_t*)0x7fff001feded = 0x14;
    *(uint8_t*)0x7fff001fedec = 0xbb;
    *(uint8_t*)0x7fff001fedeb = 0xfc;
    *(uint8_t*)0x7fff001fedea = 0xfa;
    *(uint8_t*)0x7fff001fede9 = 0x43;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x14160cbb1: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3054;

    // 0x14160cbb8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x14160cc24: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3204;

    // 0x14160cc38: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3223;

    // 0x14160cc5b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3274;

    // 0x14160cc73: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14160ccc9: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160ccd1: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160ccf6: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160cd08: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160cd48: cmp qword ptr [rbp - 0x28], r12
    *(bytes<0>*)<sym> = v3274;

    // 0x14160cd4f: cmp rdi, r12
    *(bytes<0>*)<sym> = v3340;

    // 0x14160cd72: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160cd81: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160cd8b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x7f;
    *(uint8_t*)0x7fff001fedde = 0xaa;
    *(uint8_t*)0x7fff001feddd = 0xe5;
    *(uint8_t*)0x7fff001feddc = 0x1f;
    *(uint8_t*)0x7fff001feddb = 0x87;
    *(uint8_t*)0x7fff001fedda = 0x56;
    *(uint8_t*)0x7fff001fedd9 = 0x40;
    *(uint64_t*)0x7fff001fedd8 = v3774;

    // 0x14160cd93: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t293;
    *(uint8_t*)0x7fff001fee0e = t294;
    *(uint8_t*)0x7fff001fee0d = t295;
    *(uint8_t*)0x7fff001fee0c = t296;
    *(uint8_t*)0x7fff001fee0b = t297;
    *(uint8_t*)0x7fff001fee0a = t298;
    *(uint8_t*)0x7fff001fee09 = t299;
    *(uint64_t*)0x7fff001fee08 = v3787;

    // 0x14160cda2: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3802;

    // 0x14160cdeb: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x88;
    *(uint8_t*)0x7fff001fedb6 = 0xfe;
    *(uint8_t*)0x7fff001fedb5 = 0x3a;
    *(uint8_t*)0x7fff001fedb4 = 0x78;
    *(uint8_t*)0x7fff001fedb3 = 0x2c;
    *(uint8_t*)0x7fff001fedb2 = 0xac;
    *(uint8_t*)0x7fff001fedb1 = 0xb7;
    *(uint64_t*)0x7fff001fedb0 = v3887;

    // 0x14160cef9: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t300;
    *(uint8_t*)0x7fff001fedbe = t301;
    *(uint8_t*)0x7fff001fedbd = t302;
    *(uint8_t*)0x7fff001fedbc = t303;
    *(uint8_t*)0x7fff001fedbb = t304;
    *(uint8_t*)0x7fff001fedba = t305;
    *(uint8_t*)0x7fff001fedb9 = t306;
    *(uint64_t*)0x7fff001fedb8 = v4220;

    // 0x14160cf4b: cmp r10, rcx
    *(bytes<0>*)<sym> = t307;

    // 0x14160cf56: and ecx, ebx
    *(bytes<0>*)<sym> = t308;

    // 0x14160cf5b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t309;
    *(uint8_t*)0x7fff001fee16 = t310;
    *(uint8_t*)0x7fff001fee15 = t311;
    *(uint8_t*)0x7fff001fee14 = t312;
    *(uint8_t*)0x7fff001fee13 = t313;
    *(uint8_t*)0x7fff001fee12 = t314;
    *(uint8_t*)0x7fff001fee11 = t315;
    *(uint64_t*)0x7fff001fee10 = v4337;

    // 0x14160d011: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v4550;

    // 0x14160d06b: cmp r11, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x14160d09d: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4717;

    // 0x14160d188: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4999;

    // 0x14160d1cd: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001ff00f = 0x88;
    *(uint8_t*)0x7fff001ff00e = 0xfe;
    *(uint8_t*)0x7fff001ff00d = 0x3a;
    *(uint8_t*)0x7fff001ff00c = 0x78;
    *(uint8_t*)0x7fff001ff00b = 0x2c;
    *(uint8_t*)0x7fff001ff00a = 0xac;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v3976;

    // 0x14160d1eb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xace4b4ba710021cb;

    // 0x14160d347: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5515;

    // 0x14160d36c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t317;
    *(uint8_t*)0x7fff001fedfe = t318;
    *(uint8_t*)0x7fff001fedfd = t319;
    *(uint8_t*)0x7fff001fedfc = t320;
    *(uint8_t*)0x7fff001fedfb = t313;
    *(uint8_t*)0x7fff001fedfa = t314;
    *(uint8_t*)0x7fff001fedf9 = t315;
    *(uint64_t*)0x7fff001fedf8 = v5567;

    // 0x14160d377: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t321;
    *(uint8_t*)0x7fff001fee0e = t322;
    *(uint8_t*)0x7fff001fee0d = t323;
    *(uint8_t*)0x7fff001fee0c = t324;
    *(uint8_t*)0x7fff001fee0b = t325;
    *(uint8_t*)0x7fff001fee0a = t326;
    *(uint8_t*)0x7fff001fee09 = t327;
    *(uint64_t*)0x7fff001fee08 = v5589;

    // 0x14160d37b: add qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t328;
    *(uint8_t*)0x7fff001fedd6 = t329;
    *(uint8_t*)0x7fff001fedd5 = t330;
    *(uint8_t*)0x7fff001fedd4 = t331;
    *(uint8_t*)0x7fff001fedd3 = t332;
    *(uint8_t*)0x7fff001fedd2 = t333;
    *(uint8_t*)0x7fff001fedd1 = t334;
    *(uint64_t*)0x7fff001fedd0 = t169;

    // 0x14160d3e5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
    *(uint64_t*)0x7fff001fee20 = v5762;

    // 0x14160d424: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5814;

    // 0x14160d436: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5845;

    // 0x14160d4ed: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t342;
    *(uint8_t*)0x7fff001fee46 = t343;
    *(uint8_t*)0x7fff001fee45 = t344;
    *(uint8_t*)0x7fff001fee44 = t345;
    *(uint8_t*)0x7fff001fee43 = t346;
    *(uint8_t*)0x7fff001fee42 = t347;
    *(uint8_t*)0x7fff001fee41 = t348;
    *(uint64_t*)0x7fff001fee40 = v6063;

    // 0x14160d4f0: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t349;
    *(uint8_t*)0x7fff001fee4e = t350;
    *(uint8_t*)0x7fff001fee4d = t351;
    *(uint8_t*)0x7fff001fee4c = t352;
    *(uint8_t*)0x7fff001fee4b = t353;
    *(uint8_t*)0x7fff001fee4a = t354;
    *(uint8_t*)0x7fff001fee49 = t355;
    *(uint64_t*)0x7fff001fee48 = v6053;

    // 0x14160d522: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t356;
    *(uint8_t*)0x7fff001fef36 = t357;
    *(uint8_t*)0x7fff001fef35 = t358;
    *(uint8_t*)0x7fff001fef34 = t359;
    *(uint8_t*)0x7fff001fef33 = t360;
    *(uint8_t*)0x7fff001fef32 = t361;
    *(uint8_t*)0x7fff001fef31 = t362;
    *(uint64_t*)0x7fff001fef30 = v6132;

    // 0x14160d587: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
    *(uint64_t*)0x7fff001fefb0 = v6262;

    // 0x14160d5ba: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t370;
    *(uint8_t*)0x7fff001fefde = t371;
    *(uint8_t*)0x7fff001fefdd = t372;
    *(uint8_t*)0x7fff001fefdc = t373;
    *(uint8_t*)0x7fff001fefdb = t374;
    *(uint8_t*)0x7fff001fefda = t375;
    *(uint8_t*)0x7fff001fefd9 = t376;
    *(uint64_t*)0x7fff001fefd8 = v6317;

    // 0x14160d5d2: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa0;
    *(uint8_t*)0x7fff001fefe6 = 0xdb;
    *(uint8_t*)0x7fff001fefe5 = 0x5e;
    *(uint8_t*)0x7fff001fefe4 = 0x5f;
    *(uint8_t*)0x7fff001fefe3 = 0x3a;
    *(uint8_t*)0x7fff001fefe2 = 0x43;
    *(uint8_t*)0x7fff001fefe1 = 0xa1;
    *(uint64_t*)0x7fff001fefe0 = v6346;

    // 0x1403c8d63: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x8d;
    *(uint64_t*)0x7fff001fee38 = 0x1403c8d68;

    // 0x1403c8d70: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x8d;
    *(uint64_t*)0x7fff001feff8 = 0x1403c8d74;

    // 0x88fe3a782cacb724: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t377;
    *(uint8_t*)0x88fe3a782cacb724 = t377;

    // 0x88fe3a782cacb726: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t378;
    *(uint8_t*)0x88fe3a782cacb724 = t378;

    // 0x88fe3a782cacb728: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t379;
    *(uint8_t*)0x88fe3a782cacb724 = t379;

    // 0x88fe3a782cacb72a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t380;
    *(uint8_t*)0x88fe3a782cacb724 = t380;

    // 0x88fe3a782cacb72c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t381;
    *(uint8_t*)0x88fe3a782cacb724 = t381;

    // 0x88fe3a782cacb72e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t382;
    *(uint8_t*)0x88fe3a782cacb724 = t382;

    // 0x88fe3a782cacb730: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t383;
    *(uint8_t*)0x88fe3a782cacb724 = t383;

    // 0x88fe3a782cacb732: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t384;
    *(uint8_t*)0x88fe3a782cacb724 = t384;

    // 0x88fe3a782cacb734: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t385;
    *(uint8_t*)0x88fe3a782cacb724 = t385;

    // 0x88fe3a782cacb736: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t386;
    *(uint8_t*)0x88fe3a782cacb724 = t386;

    // 0x88fe3a782cacb738: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t387;
    *(uint8_t*)0x88fe3a782cacb724 = t387;

    // 0x88fe3a782cacb73a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t388;
    *(uint8_t*)0x88fe3a782cacb724 = t388;

    // 0x88fe3a782cacb73c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t389;
    *(uint8_t*)0x88fe3a782cacb724 = t389;

    // 0x88fe3a782cacb73e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t390;
    *(uint8_t*)0x88fe3a782cacb724 = t390;

    // 0x88fe3a782cacb740: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t391;
    *(uint8_t*)0x88fe3a782cacb724 = t391;

    // 0x88fe3a782cacb742: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t392;
    *(uint8_t*)0x88fe3a782cacb724 = t392;

    // 0x88fe3a782cacb744: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t393;
    *(uint8_t*)0x88fe3a782cacb724 = t393;

    // 0x88fe3a782cacb746: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t394;
    *(uint8_t*)0x88fe3a782cacb724 = t394;

    // 0x88fe3a782cacb748: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t395;
    *(uint8_t*)0x88fe3a782cacb724 = t395;

    // 0x88fe3a782cacb74a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t396;
    *(uint8_t*)0x88fe3a782cacb724 = t396;

    // 0x88fe3a782cacb74c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t397;
    *(uint8_t*)0x88fe3a782cacb724 = t397;

    // 0x88fe3a782cacb74e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t398;
    *(uint8_t*)0x88fe3a782cacb724 = t398;

    // 0x88fe3a782cacb750: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t399;
    *(uint8_t*)0x88fe3a782cacb724 = t399;

    // 0x88fe3a782cacb752: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t400;
    *(uint8_t*)0x88fe3a782cacb724 = t400;

    // 0x88fe3a782cacb754: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t401;
    *(uint8_t*)0x88fe3a782cacb724 = t401;

    // 0x88fe3a782cacb756: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t402;
    *(uint8_t*)0x88fe3a782cacb724 = t402;

    // 0x88fe3a782cacb758: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t403;
    *(uint8_t*)0x88fe3a782cacb724 = t403;

    // 0x88fe3a782cacb75a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t404;
    *(uint8_t*)0x88fe3a782cacb724 = t404;

    // 0x88fe3a782cacb75c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t405;
    *(uint8_t*)0x88fe3a782cacb724 = t405;

    // 0x88fe3a782cacb75e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t406;
    *(uint8_t*)0x88fe3a782cacb724 = t406;

    // 0x88fe3a782cacb760: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t407;
    *(uint8_t*)0x88fe3a782cacb724 = t407;

    // 0x88fe3a782cacb762: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t408;
    *(uint8_t*)0x88fe3a782cacb724 = t408;

    // 0x88fe3a782cacb764: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t409;
    *(uint8_t*)0x88fe3a782cacb724 = t409;

    // 0x88fe3a782cacb766: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t410;
    *(uint8_t*)0x88fe3a782cacb724 = t410;

    // 0x88fe3a782cacb768: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t411;
    *(uint8_t*)0x88fe3a782cacb724 = t411;

    // 0x88fe3a782cacb76a: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t412;
    *(uint8_t*)0x88fe3a782cacb724 = t412;

    // 0x88fe3a782cacb76c: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t413;
    *(uint8_t*)0x88fe3a782cacb724 = t413;

    // 0x88fe3a782cacb76e: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t414;
    *(uint8_t*)0x88fe3a782cacb724 = t414;

    // 0x88fe3a782cacb770: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t415;
    *(uint8_t*)0x88fe3a782cacb724 = t415;

    // 0x88fe3a782cacb772: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t416;
    *(uint8_t*)0x88fe3a782cacb724 = t416;

    // 0x88fe3a782cacb774: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t417;
    *(uint8_t*)0x88fe3a782cacb724 = t417;

    // 0x88fe3a782cacb776: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t418;
    *(uint8_t*)0x88fe3a782cacb724 = t418;

    // 0x88fe3a782cacb778: add byte ptr [rax], al
    *(uint8_t*)0x88fe3a782cacb724 = t419;
    *(uint8_t*)0x88fe3a782cacb724 = t419;
```
