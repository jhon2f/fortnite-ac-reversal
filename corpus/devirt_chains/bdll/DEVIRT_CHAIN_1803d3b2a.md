# Devirtualized pseudocode — chain bdll_1803d3b2a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d3b2a` |
| seed | `0x2aa759b8d2b19b2a` |
| insns_emulated | `3588` |
| expected_insns | `956` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6ff9d55721b15333` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 944 |
| raw mem_writes | 6223 |
| stmts after lifting | 2199 |
| constant-only writes before fold | 1343 |
| constant-only writes after fold  | 1343 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 688 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.77 |

## Final register state (meta.final_regs)

```
   rax = 0x1298e4d2ba9e9fa0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x6ff9d55721b15335
```

## CSE common sub-expressions

```
    t1 = (v3874 ^ v3813)
    t2 = (v4462 ^ v4460)
    t3 = (v4464 * v4460)
    t4 = (v4475 >> 0x3c)
    t5 = (v4484 >> 0x20)
    t6 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
    t7 = (v4502 ^ v4500)
    t8 = (v4504 * v4500)
    t9 = (v4515 >> 0x3c)
   t10 = (v4524 >> 0x20)
   t11 = (v4526 >> (zext<64>(extract<7:0>(v4517)) & 0x3f))
   t12 = (v4493 ^ v4471)
   t13 = (v4540 * v4460)
   t14 = (v4533 ^ v4511)
   t15 = (v4551 * v4500)
   t16 = (v4558 ^ v4547)
   t17 = (v4569 + v4562)
   t18 = (v4581 ^ v4579)
   t19 = (v4583 * v4579)
   t20 = (v4594 >> 0x3c)
   t21 = (v4603 >> 0x20)
   t22 = (v4605 >> (zext<64>(extract<7:0>(v4596)) & 0x3f))
   t23 = (v4612 ^ v4590)
   t24 = (v4619 * v4579)
   t25 = (v4626 ^ v4547)
   t26 = (v4637 ^ v4630)
   t27 = (v4648 ^ v4646)
   t28 = (v4650 * v4646)
   t29 = (v4661 >> 0x3c)
   t30 = (v4670 >> 0x20)
   t31 = (v4672 >> (zext<64>(extract<7:0>(v4663)) & 0x3f))
   t32 = (v4679 ^ v4657)
   t33 = (v4686 * v4646)
   t34 = (v4693 ^ v4547)
   t35 = (v4704 ^ v4697)
   t36 = (v4706 | v4639)
   t37 = concat(0x0, ((v4747 == 1) ? 0x1 : 0x0))
   t38 = (v4458 ^ v4757)
   t39 = (v4759 * v4757)
   t40 = (v4770 >> 0x3c)
   t41 = (v4779 >> 0x20)
   t42 = (v4781 >> (zext<64>(extract<7:0>(v4772)) & 0x3f))
   t43 = (v4788 ^ v4766)
   t44 = (v4929 * v4757)
   t45 = (v4936 ^ v4547)
   t46 = concat(0x0, ((v4962 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4996)
   t48 = (v4997 * v4571)
   t49 = (v5431 - v5046)
   t50 = (v5441 + v5046)
   t51 = (v5424 - v5445)
   t52 = (v5461 + v5453)
   t53 = (v5681 - v5475)
   t54 = (v5924 - v5475)
   t55 = (v5926 - v5704)
   t56 = (v5946 ^ v5942)
   t57 = (v5948 * v5942)
   t58 = (v5959 >> 0x3c)
   t59 = (v5968 >> 0x20)
   t60 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
   t61 = (v5984 + v5934)
   t62 = (v5977 ^ v5955)
   t63 = (v5994 * v5942)
   t64 = (v6007 ^ v6005)
   t65 = (v6009 * v6005)
   t66 = (v6020 >> 0x3c)
   t67 = (v6029 >> 0x20)
   t68 = (v6031 >> (zext<64>(extract<7:0>(v6022)) & 0x3f))
   t69 = (v6038 ^ v6016)
   t70 = (v6045 * v6005)
   t71 = (v6001 ^ v6052)
   t72 = (v6063 ^ v6056)
   t73 = (v6074 ^ v6072)
   t74 = (v6076 * v6072)
   t75 = (v6087 >> 0x3c)
   t76 = (v6096 >> 0x20)
   t77 = (v6098 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
   t78 = (v6105 ^ v6083)
   t79 = (v6112 * v6072)
   t80 = (v6119 ^ v6052)
   t81 = (v6130 ^ v6123)
   t82 = (v6152 + v5475)
   t83 = (v6162 - v6154)
   t84 = (v6132 | v6065)
   t85 = concat(0xa159931ce2fe4a, ((v6183 == 1) ? 0x1 : 0x0))
   t86 = (v6189 ^ v6187)
   t87 = (v6191 * v6187)
   t88 = (v6202 >> 0x3c)
   t89 = (v6211 >> 0x20)
   t90 = (v6213 >> (zext<64>(extract<7:0>(v6204)) & 0x3f))
   t91 = (v6220 ^ v6198)
   t92 = (v6234 * v6187)
   t93 = (v6241 ^ v6052)
   t94 = concat(0x0, ((v6267 == 1) ? 0x1 : 0x0))
   t95 = (v5944 ^ v6273)
   t96 = (v6275 * v6273)
   t97 = (v6286 >> 0x3c)
   t98 = (v6295 >> 0x20)
   t99 = (v6297 >> (zext<64>(extract<7:0>(v6288)) & 0x3f))
  t100 = (v6304 ^ v6282)
  t101 = (v6320 * v6273)
  t102 = (v6327 ^ v6052)
  t103 = (v6338 - v5475)
  t104 = (v6340 - v5704)
  t105 = (v6372 + v6364)
  t106 = (v6154 + v4797)
  t107 = (v6398 + v6390)
  t108 = (v6457 - v6459)
  t109 = (v6523 + v6459)
  t110 = (v6537 - v6535)
  t111 = (v6569 - v6535)
  t112 = (v6535 + v6591)
  t113 = -(v6591)
  t114 = (v6832 - v6842)
  t115 = (v7142 - v7144)
  t116 = -(v7144)
  t117 = (v7144 + v7178)
  t118 = -(v7178)
  t119 = (v7309 + v6331)
  t120 = (v7508 + v7022)
  t121 = (v7702 * v7700)
  t122 = (v7708 >> 0x20)
  t123 = (v7717 >> 0x3c)
  t124 = (v7710 >> (zext<64>(extract<7:0>(v7719)) & 0x3f))
  t125 = (v7726 ^ v7704)
  t126 = (v7735 * v7700)
  t127 = (v7742 ^ v7698)
  t128 = (v7753 * v7746)
  t129 = -(v7755)
  t130 = (v7771 * v7746)
  t131 = -(v7773)
  t132 = (v7789 * v7746)
  t133 = -(v7791)
  t134 = (v7807 * v7746)
  t135 = (v7813 ^ v7698)
  t136 = (v7815 ^ v7809)
  t137 = (v7829 * v7746)
  t138 = (v7835 - v7831)
  t139 = extract<63:56>(v2059)
  t140 = extract<55:48>(v2059)
  t141 = extract<47:40>(v2059)
  t142 = extract<39:32>(v2059)
  t143 = extract<31:24>(v2059)
  t144 = extract<23:16>(v2059)
  t145 = extract<15:8>(v2059)
  t146 = extract<63:56>(v2050)
  t147 = extract<55:48>(v2050)
  t148 = extract<47:40>(v2050)
  t149 = extract<39:32>(v2050)
  t150 = extract<31:24>(v2050)
  t151 = extract<23:16>(v2050)
  t152 = extract<15:8>(v2050)
  t153 = extract<63:56>(v2056)
  t154 = extract<55:48>(v2056)
  t155 = extract<47:40>(v2056)
  t156 = extract<39:32>(v2056)
  t157 = extract<31:24>(v2056)
  t158 = extract<23:16>(v2056)
  t159 = extract<15:8>(v2056)
  t160 = extract<63:56>(v2048)
  t161 = extract<55:48>(v2048)
  t162 = extract<47:40>(v2048)
  t163 = extract<39:32>(v2048)
  t164 = extract<31:24>(v2048)
  t165 = extract<23:16>(v2048)
  t166 = extract<15:8>(v2048)
  t167 = extract<63:56>(v2049)
  t168 = extract<55:48>(v2049)
  t169 = extract<47:40>(v2049)
  t170 = extract<39:32>(v2049)
  t171 = extract<31:24>(v2049)
  t172 = extract<23:16>(v2049)
  t173 = extract<15:8>(v2049)
  t174 = extract<63:56>(v2055)
  t175 = extract<55:48>(v2055)
  t176 = extract<47:40>(v2055)
  t177 = extract<39:32>(v2055)
  t178 = extract<31:24>(v2055)
  t179 = extract<23:16>(v2055)
  t180 = extract<15:8>(v2055)
  t181 = extract<63:56>(v2054)
  t182 = extract<55:48>(v2054)
  t183 = extract<47:40>(v2054)
  t184 = extract<39:32>(v2054)
  t185 = extract<31:24>(v2054)
  t186 = extract<23:16>(v2054)
  t187 = extract<15:8>(v2054)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2247)
  t196 = extract<55:48>(v2247)
  t197 = extract<47:40>(v2247)
  t198 = extract<39:32>(v2247)
  t199 = extract<31:24>(v2247)
  t200 = extract<23:16>(v2247)
  t201 = extract<15:8>(v2247)
  t202 = extract<63:56>(v2058)
  t203 = extract<55:48>(v2058)
  t204 = extract<47:40>(v2058)
  t205 = extract<39:32>(v2058)
  t206 = extract<31:24>(v2058)
  t207 = extract<23:16>(v2058)
  t208 = extract<15:8>(v2058)
  t209 = extract<63:56>(v2053)
  t210 = extract<55:48>(v2053)
  t211 = extract<47:40>(v2053)
  t212 = extract<39:32>(v2053)
  t213 = extract<31:24>(v2053)
  t214 = extract<23:16>(v2053)
  t215 = extract<15:8>(v2053)
  t216 = extract<63:56>(v2057)
  t217 = extract<55:48>(v2057)
  t218 = extract<47:40>(v2057)
  t219 = extract<39:32>(v2057)
  t220 = extract<31:24>(v2057)
  t221 = extract<23:16>(v2057)
  t222 = extract<15:8>(v2057)
  t223 = extract<63:56>(v3876)
  t224 = extract<55:48>(v3876)
  t225 = extract<47:40>(v3876)
  t226 = extract<39:32>(v3876)
  t227 = extract<31:24>(v3876)
  t228 = extract<23:16>(v3876)
  t229 = extract<15:8>(v3876)
  t230 = extract<63:56>(v4810)
  t231 = extract<55:48>(v4810)
  t232 = extract<47:40>(v4810)
  t233 = extract<39:32>(v4810)
  t234 = extract<31:24>(v4810)
  t235 = extract<23:16>(v4810)
  t236 = extract<15:8>(v4810)
  t237 = extract<63:56>(v4823)
  t238 = extract<55:48>(v4823)
  t239 = extract<47:40>(v4823)
  t240 = extract<39:32>(v4823)
  t241 = extract<31:24>(v4823)
  t242 = extract<23:16>(v4823)
  t243 = extract<15:8>(v4823)
  t244 = extract<63:56>(v4836)
  t245 = extract<55:48>(v4836)
  t246 = extract<47:40>(v4836)
  t247 = extract<39:32>(v4836)
  t248 = extract<31:24>(v4836)
  t249 = extract<23:16>(v4836)
  t250 = extract<15:8>(v4836)
  t251 = extract<63:56>(v4849)
  t252 = extract<55:48>(v4849)
  t253 = extract<47:40>(v4849)
  t254 = extract<39:32>(v4849)
  t255 = extract<31:24>(v4849)
  t256 = extract<23:16>(v4849)
  t257 = extract<15:8>(v4849)
  t258 = extract<63:56>(v4862)
  t259 = extract<55:48>(v4862)
  t260 = extract<47:40>(v4862)
  t261 = extract<39:32>(v4862)
  t262 = extract<31:24>(v4862)
  t263 = extract<23:16>(v4862)
  t264 = extract<15:8>(v4862)
  t265 = extract<63:56>(v4875)
  t266 = extract<55:48>(v4875)
  t267 = extract<47:40>(v4875)
  t268 = extract<39:32>(v4875)
  t269 = extract<31:24>(v4875)
  t270 = extract<23:16>(v4875)
  t271 = extract<15:8>(v4875)
  t272 = extract<63:56>(v4888)
  t273 = extract<55:48>(v4888)
  t274 = extract<47:40>(v4888)
  t275 = extract<39:32>(v4888)
  t276 = extract<31:24>(v4888)
  t277 = extract<23:16>(v4888)
  t278 = extract<15:8>(v4888)
  t279 = (v4940 - v4947)
  t280 = (extract<31:0>(v4994) & extract<31:0>(v4755))
  t281 = (v6245 - v6252)
  t282 = extract<63:56>(v6414)
  t283 = extract<55:48>(v6414)
  t284 = extract<47:40>(v6414)
  t285 = extract<39:32>(v6414)
  t286 = extract<31:24>(v6414)
  t287 = extract<23:16>(v6414)
  t288 = extract<15:8>(v6414)
  t289 = extract<63:56>(v6628)
  t290 = extract<55:48>(v6628)
  t291 = extract<47:40>(v6628)
  t292 = extract<39:32>(v6628)
  t293 = extract<31:24>(v6628)
  t294 = extract<23:16>(v6628)
  t295 = extract<15:8>(v6628)
  t296 = extract<63:56>(v7022)
  t297 = extract<55:48>(v7022)
  t298 = extract<47:40>(v7022)
  t299 = extract<39:32>(v7022)
  t300 = extract<31:24>(v7022)
  t301 = extract<23:16>(v7022)
  t302 = extract<15:8>(v7022)
  t303 = extract<63:56>(v6527)
  t304 = extract<55:48>(v6527)
  t305 = extract<47:40>(v6527)
  t306 = extract<39:32>(v6527)
  t307 = extract<31:24>(v6527)
  t308 = extract<23:16>(v6527)
  t309 = extract<15:8>(v6527)
  t310 = extract<63:56>(v7046)
  t311 = extract<55:48>(v7046)
  t312 = extract<47:40>(v7046)
  t313 = extract<39:32>(v7046)
  t314 = extract<31:24>(v7046)
  t315 = extract<23:16>(v7046)
  t316 = extract<15:8>(v7046)
  t317 = extract<63:56>(v7206)
  t318 = extract<55:48>(v7206)
  t319 = extract<47:40>(v7206)
  t320 = extract<39:32>(v7206)
  t321 = extract<31:24>(v7206)
  t322 = extract<23:16>(v7206)
  t323 = extract<15:8>(v7206)
  t324 = extract<63:56>(v7578)
  t325 = extract<55:48>(v7578)
  t326 = extract<47:40>(v7578)
  t327 = extract<39:32>(v7578)
  t328 = extract<31:24>(v7578)
  t329 = extract<23:16>(v7578)
  t330 = extract<15:8>(v7578)
  t331 = extract<63:56>(v7594)
  t332 = extract<55:48>(v7594)
  t333 = extract<47:40>(v7594)
  t334 = extract<39:32>(v7594)
  t335 = extract<31:24>(v7594)
  t336 = extract<23:16>(v7594)
  t337 = extract<15:8>(v7594)
  t338 = extract<63:56>(v7552)
  t339 = extract<55:48>(v7552)
  t340 = extract<47:40>(v7552)
  t341 = extract<39:32>(v7552)
  t342 = extract<31:24>(v7552)
  t343 = extract<23:16>(v7552)
  t344 = extract<15:8>(v7552)
  t345 = extract<63:56>(v7608)
  t346 = extract<55:48>(v7608)
  t347 = extract<47:40>(v7608)
  t348 = extract<39:32>(v7608)
  t349 = extract<31:24>(v7608)
  t350 = extract<23:16>(v7608)
  t351 = extract<15:8>(v7608)
  t352 = extract<63:56>(v7586)
  t353 = extract<55:48>(v7586)
  t354 = extract<47:40>(v7586)
  t355 = extract<39:32>(v7586)
  t356 = extract<31:24>(v7586)
  t357 = extract<23:16>(v7586)
  t358 = extract<15:8>(v7586)
  t359 = extract<7:0>(v7831)
  t360 = (0x2 * extract<7:0>(v7831))
  t361 = (0x3 * extract<7:0>(v7831))
  t362 = (0x4 * extract<7:0>(v7831))
  t363 = (0x5 * extract<7:0>(v7831))
  t364 = (0x6 * extract<7:0>(v7831))
  t365 = (0x7 * extract<7:0>(v7831))
  t366 = (0x8 * extract<7:0>(v7831))
  t367 = (0x9 * extract<7:0>(v7831))
  t368 = (0xa * extract<7:0>(v7831))
  t369 = (0xb * extract<7:0>(v7831))
  t370 = (0xc * extract<7:0>(v7831))
  t371 = (0xd * extract<7:0>(v7831))
  t372 = (0xe * extract<7:0>(v7831))
  t373 = (0xf * extract<7:0>(v7831))
  t374 = (0x10 * extract<7:0>(v7831))
  t375 = (0x11 * extract<7:0>(v7831))
  t376 = (0x12 * extract<7:0>(v7831))
  t377 = (0x13 * extract<7:0>(v7831))
  t378 = (0x14 * extract<7:0>(v7831))
  t379 = (0x15 * extract<7:0>(v7831))
  t380 = (0x16 * extract<7:0>(v7831))
  t381 = (0x17 * extract<7:0>(v7831))
  t382 = (0x18 * extract<7:0>(v7831))
  t383 = (0x19 * extract<7:0>(v7831))
  t384 = (0x1a * extract<7:0>(v7831))
  t385 = (0x1b * extract<7:0>(v7831))
  t386 = (0x1c * extract<7:0>(v7831))
  t387 = (0x1d * extract<7:0>(v7831))
  t388 = (0x1e * extract<7:0>(v7831))
  t389 = (0x1f * extract<7:0>(v7831))
  t390 = (0x20 * extract<7:0>(v7831))
  t391 = (0x21 * extract<7:0>(v7831))
  t392 = (0x22 * extract<7:0>(v7831))
  t393 = (0x23 * extract<7:0>(v7831))
  t394 = (0x24 * extract<7:0>(v7831))
  t395 = (0x25 * extract<7:0>(v7831))
  t396 = (0x26 * extract<7:0>(v7831))
  t397 = (0x27 * extract<7:0>(v7831))
  t398 = (0x28 * extract<7:0>(v7831))
  t399 = (0x29 * extract<7:0>(v7831))
  t400 = (0x2a * extract<7:0>(v7831))
  t401 = (0x2b * extract<7:0>(v7831))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18089b67c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c8887a: mov rbp, rsp
    rbp = v2783;

    // 0x180c88896: mov rdx, rcx
    rdx = v2805;

    // 0x180c88899: mov rdi, rcx
    rdi = v2805;

    // 0x180c8889c: xor rdx, rax
    rdx = v2807;

    // 0x180c888a3: mov rcx, rdx
    rcx = v2820;

    // 0x180c888aa: mov rsi, rdx
    rsi = v2820;

    // 0x180c888b1: shr rsi, cl
    rsi = v2835;

    // 0x180c888b7: mov r9, rsi
    r9 = v2849;

    // 0x180c888c4: mov rsi, rdi
    rsi = v2811;

    // 0x180c888c7: mov r8, rdi
    r8 = v2811;

    // 0x180c888ca: xor rsi, rdx
    rsi = v2858;

    // 0x180c888d1: mov rcx, rsi
    rcx = v2871;

    // 0x180c888d8: mov rdi, rsi
    rdi = v2871;

    // 0x180c88913: mov rsi, r8
    rsi = v2862;

    // 0x180c88916: xor rsi, rax
    rsi = v2951;

    // 0x180c8891d: mov rcx, rsi
    rcx = v2962;

    // 0x180c88924: mov rdi, rsi
    rdi = v2962;

    // 0x180c88967: mov rsi, r8
    rsi = v2862;

    // 0x180c88971: xor rsi, rdx
    rsi = v3065;

    // 0x180c88978: mov rcx, rsi
    rcx = v3087;

    // 0x180c8897f: mov rdi, rsi
    rdi = v3087;

    // 0x180c889b2: mov r10, rdx
    r10 = v3171;

    // 0x180c889bf: mov rdi, r8
    rdi = v2862;

    // 0x180c889c2: xor rdi, rsi
    rdi = v3175;

    // 0x180c889c9: mov rcx, rdi
    rcx = v3186;

    // 0x180c889d0: mov rdx, rdi
    rdx = v3186;

    // 0x180c889da: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180c889e5: mov r15, r10
    r15 = v3217;

    // 0x180c889fd: mov rsi, r8
    rsi = v2862;

    // 0x180c88a00: xor rsi, rax
    rsi = v3248;

    // 0x180c88a07: mov rcx, rsi
    rcx = v3259;

    // 0x180c88a0e: mov r8, rsi
    r8 = v3259;

    // 0x180c88a5c: mov rdx, r9
    rdx = v3215;

    // 0x180c88a6c: mov r11, rdx
    r11 = v3377;

    // 0x180c88a7e: mov rdx, rax
    rdx = v3328;

    // 0x180c88aab: mov r8, r9
    r8 = v3215;

    // 0x180c88b08: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2744;

    // 0x180c88b33: mov rdi, rdx
    rdi = v3682;

    // 0x180c88b62: mov r8, rdx
    r8 = v3744;

    // 0x180c88b76: mov rdx, rcx
    rdx = v3649;

    // 0x180c88bb2: or r8, rdi
    r8 = v3684;

    // 0x180c88bbc: mov rax, r11
    rax = v3841;

    // 0x180c88bbf: sub rax, r10
    rax = v3849;

    // 0x180c88bc2: imul rax, r8
    rax = v3851;

    // 0x180c88bca: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180c88bd2: xor rax, rcx
    rax = t1;

    // 0x180c88bd9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180c88bf3: mov r14, rcx
    r14 = v3894;

    // 0x180c88c0c: mov rax, r9
    rax = v3953;

    // 0x180c88c16: mov rax, rcx
    rax = v3894;

    // 0x180c88c41: add r10, rbx
    r10 = v4027;

    // 0x180c88c44: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3217;

    // 0x180c88c4c: mov rdx, r11
    rdx = v3841;

    // 0x180c88c4f: sub rdx, r10
    rdx = v4049;

    // 0x180c88c52: add r10, r13
    r10 = v3624;

    // 0x180c88c55: imul rdx, r8
    rdx = v4051;

    // 0x180c88c88: mov r12, rdx
    r12 = v4123;

    // 0x180c88cb6: add r13, r12
    r13 = v4199;

    // 0x180c88cbd: sub r11, r13
    r11 = v3841;

    // 0x180c88cc0: imul r11, r8
    r11 = v4219;

    // 0x180c88cc4: add r13, rdx
    r13 = v4197;

    // 0x180c88cc7: mov r12, rdx
    r12 = v4197;

    // 0x180c88d05: add r8, rax
    r8 = v4331;

    // 0x180c88d0c: add r8, rdx
    r8 = v4243;

    // 0x180c88d0f: mov rax, qword ptr [rbp - 0x90]
    rax = v3215;

    // 0x180c88d27: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3649;

    // 0x180c88d31: imul r8, qword ptr [rbp - 0x10]
    r8 = v4351;

    // 0x180c88d46: imul r14, qword ptr [rbp - 0x18]
    r14 = v4404;

    // 0x180c88d60: mov rdx, rcx
    rdx = v4441;

    // 0x180c88d67: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2673;

    // 0x180c88d6e: mov rsi, qword ptr [rbx + 0x178]
    rsi = v2057;

    // 0x180c88d7f: mov r9, rsi
    r9 = v4458;

    // 0x180c88d82: xor r9, rdi
    r9 = t2;

    // 0x180c88d85: imul r9, rdi
    r9 = t3;

    // 0x180c88d89: mov rcx, r9
    rcx = v4471;

    // 0x180c88d8c: shr rcx, 0x3c
    rcx = t4;

    // 0x180c88d90: mov rax, r9
    rax = v4471;

    // 0x180c88d93: shr rax, 0x20
    rax = t5;

    // 0x180c88d97: shr rax, cl
    rax = t6;

    // 0x180c88da4: mov r8, rsi
    r8 = v4458;

    // 0x180c88da7: xor r8, r15
    r8 = t7;

    // 0x180c88daa: imul r8, r15
    r8 = t8;

    // 0x180c88dae: mov rcx, r8
    rcx = v4511;

    // 0x180c88db1: shr rcx, 0x3c
    rcx = t9;

    // 0x180c88db5: mov r12, r8
    r12 = v4511;

    // 0x180c88db8: shr r12, 0x20
    r12 = t10;

    // 0x180c88dbc: shr r12, cl
    r12 = t11;

    // 0x180c88dbf: xor rax, r9
    rax = t12;

    // 0x180c88dc2: imul rax, rdi
    rax = t13;

    // 0x180c88dc6: xor r12, r8
    r12 = t14;

    // 0x180c88dc9: imul r12, r15
    r12 = t15;

    // 0x180c88dcd: xor r12, rax
    r12 = t16;

    // 0x180c88dda: add r15, r12
    r15 = t17;

    // 0x180c88de7: mov r8, rsi
    r8 = v4458;

    // 0x180c88dea: xor r8, rdi
    r8 = t18;

    // 0x180c88ded: imul r8, rdi
    r8 = t19;

    // 0x180c88df1: mov rcx, r8
    rcx = v4590;

    // 0x180c88df4: shr rcx, 0x3c
    rcx = t20;

    // 0x180c88df8: mov r9, r8
    r9 = v4590;

    // 0x180c88dfb: shr r9, 0x20
    r9 = t21;

    // 0x180c88dff: shr r9, cl
    r9 = t22;

    // 0x180c88e02: xor r9, r8
    r9 = t23;

    // 0x180c88e05: imul r9, rdi
    r9 = t24;

    // 0x180c88e09: xor r9, rax
    r9 = t25;

    // 0x180c88e16: xor rdi, r9
    rdi = t26;

    // 0x180c88e23: mov r9, rsi
    r9 = v4458;

    // 0x180c88e26: xor r9, r8
    r9 = t27;

    // 0x180c88e29: imul r9, r8
    r9 = t28;

    // 0x180c88e2d: mov rcx, r9
    rcx = v4657;

    // 0x180c88e30: shr rcx, 0x3c
    rcx = t29;

    // 0x180c88e34: mov r12, r9
    r12 = v4657;

    // 0x180c88e37: shr r12, 0x20
    r12 = t30;

    // 0x180c88e3b: shr r12, cl
    r12 = t31;

    // 0x180c88e3e: xor r12, r9
    r12 = t32;

    // 0x180c88e41: imul r12, r8
    r12 = t33;

    // 0x180c88e45: xor r12, rax
    r12 = t34;

    // 0x180c88e52: xor rcx, r12
    rcx = t35;

    // 0x180c88e67: or rcx, rdi
    rcx = t36;

    // 0x180c88e6a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3634;

    // 0x180c88e75: lea rdi, [rcx + rdx]
    rdi = v4751;

    // 0x180c88e79: sete r12b
    r12 = t37;

    // 0x180c88e87: xor rsi, r8
    rsi = t38;

    // 0x180c88e8a: imul rsi, r8
    rsi = t39;

    // 0x180c88e8e: mov rcx, rsi
    rcx = v4766;

    // 0x180c88e91: shr rcx, 0x3c
    rcx = t40;

    // 0x180c88e95: mov rdx, rsi
    rdx = v4766;

    // 0x180c88e98: shr rdx, 0x20
    rdx = t41;

    // 0x180c88e9c: shr rdx, cl
    rdx = t42;

    // 0x180c88e9f: mov rcx, rbx
    rcx = v4456;

    // 0x180c88ea2: mov rbx, qword ptr [rbx]
    rbx = v2710;

    // 0x180c88ea9: mov rbx, qword ptr [rcx + 0x38]
    rbx = v2050;

    // 0x180c88eb1: mov rbx, qword ptr [rcx + 0x78]
    rbx = v2048;

    // 0x180c88ebc: mov rbx, qword ptr [rcx + 0x80]
    rbx = v2049;

    // 0x180c88eca: mov rbx, qword ptr [rcx + 0xa0]
    rbx = v2055;

    // 0x180c88ed8: mov rbx, qword ptr [rcx + 0xc8]
    rbx = v2051;

    // 0x180c88ee3: mov rbx, qword ptr [rcx + 0xf0]
    rbx = v2247;

    // 0x180c88ef1: mov rbx, qword ptr [rcx + 0x138]
    rbx = v2053;

    // 0x180c88eff: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x180c88f0d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3783;

    // 0x180c88f11: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3859;

    // 0x180c88f19: xor rdx, rsi
    rdx = t43;

    // 0x180c88f1c: imul rdx, r8
    rdx = t44;

    // 0x180c88f20: xor rdx, rax
    rdx = t45;

    // 0x180c88f32: mov rax, qword ptr [rbp - 0x58]
    rax = v4067;

    // 0x180c88f36: mov rax, qword ptr [rax + r10]
    rax = v4914;

    // 0x180c88f41: mov rax, qword ptr [r11 + r13]
    rax = v4914;

    // 0x180c88f4d: sete dil
    rdi = t46;

    // 0x180c88f51: and edi, r12d
    rdi = t47;

    // 0x180c88f5e: mov r8, qword ptr [rbp - 0x80]
    r8 = v3894;

    // 0x180c88f62: mov rsi, r8
    rsi = v5006;

    // 0x180c88f6c: mov rcx, rsi
    rcx = v5017;

    // 0x180c88f73: mov rax, rsi
    rax = v5017;

    // 0x180c88f7d: imul rdi, r15
    rdi = t48;

    // 0x180c88f92: mov rsi, r8
    rsi = v5006;

    // 0x180c88f95: mov r9, r8
    r9 = v5006;

    // 0x180c88f9f: mov rcx, rsi
    rcx = v5074;

    // 0x180c88fa6: mov r8, rsi
    r8 = v5074;

    // 0x180c88fc7: mov r10, rcx
    r10 = v5123;

    // 0x180c88fdb: mov rsi, r9
    rsi = v5065;

    // 0x180c88fe5: mov rcx, rsi
    rcx = v5154;

    // 0x180c88fec: mov r8, rsi
    r8 = v5154;

    // 0x180c89020: mov r8, r9
    r8 = v5065;

    // 0x180c8902a: mov rcx, r8
    rcx = v5241;

    // 0x180c89031: mov r9, r8
    r9 = v5241;

    // 0x180c89038: shr r9, cl
    r9 = v5256;

    // 0x180c89064: mov r8, rax
    r8 = v5329;

    // 0x180c89071: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2862;

    // 0x180c89078: xor rdx, rax
    rdx = v5333;

    // 0x180c8907f: mov rcx, rdx
    rcx = v5344;

    // 0x180c89086: mov rsi, rdx
    rsi = v5344;

    // 0x180c89090: mov r9, qword ptr [rbp - 0x10]
    r9 = v3714;

    // 0x180c8909b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3217;

    // 0x180c890bb: sub rax, rdi
    rax = t49;

    // 0x180c890be: imul rax, r8
    rax = v5433;

    // 0x180c890c2: add rax, rdi
    rax = t50;

    // 0x180c890c5: sub rsi, rax
    rsi = t51;

    // 0x180c890d2: add r15, rsi
    r15 = t52;

    // 0x180c890d9: add r15, rax
    r15 = v5445;

    // 0x180c890e6: mov rax, r11
    rax = v4992;

    // 0x180c890e9: xor rax, rsi
    rax = v5483;

    // 0x180c890f0: mov rcx, rax
    rcx = v5494;

    // 0x180c890f7: mov rdx, rax
    rdx = v5494;

    // 0x180c8910e: mov r9, r11
    r9 = v4992;

    // 0x180c89111: xor r9, rdi
    r9 = v5530;

    // 0x180c89118: mov rcx, r9
    rcx = v5541;

    // 0x180c8911f: mov rax, r9
    rax = v5541;

    // 0x180c89141: mov rdi, r11
    rdi = v4992;

    // 0x180c89144: xor rdi, rsi
    rdi = v5592;

    // 0x180c8914b: mov rcx, rdi
    rcx = v5603;

    // 0x180c89152: mov r9, rdi
    r9 = v5603;

    // 0x180c89180: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3682;

    // 0x180c89186: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3649;

    // 0x180c89196: sub r9, r15
    r9 = t53;

    // 0x180c891a0: imul r9, rdx
    r9 = v5683;

    // 0x180c891be: mov rdi, r11
    rdi = v4992;

    // 0x180c891c8: xor rdi, rsi
    rdi = v5735;

    // 0x180c891cf: mov rcx, rdi
    rcx = v5757;

    // 0x180c891d6: mov r10, rdi
    r10 = v5757;

    // 0x180c89203: mov r13, rcx
    r13 = v5831;

    // 0x180c89210: mov rdi, r11
    rdi = v4992;

    // 0x180c89213: xor rdi, rsi
    rdi = v5835;

    // 0x180c8921a: mov rcx, rdi
    rcx = v5846;

    // 0x180c89221: mov r8, rdi
    r8 = v5846;

    // 0x180c89243: mov rax, r8
    rax = v5906;

    // 0x180c89246: sub rax, r15
    rax = t54;

    // 0x180c89249: sub rax, r9
    rax = t55;

    // 0x180c89256: mov r8, qword ptr [rbp - 0x40]
    r8 = v4862;

    // 0x180c8925a: mov r10, r8
    r10 = v5944;

    // 0x180c8925d: xor r10, rsi
    r10 = t56;

    // 0x180c89260: imul r10, rsi
    r10 = t57;

    // 0x180c89264: mov rcx, r10
    rcx = v5955;

    // 0x180c89267: shr rcx, 0x3c
    rcx = t58;

    // 0x180c8926b: mov rdx, r10
    rdx = v5955;

    // 0x180c8926e: shr rdx, 0x20
    rdx = t59;

    // 0x180c89272: shr rdx, cl
    rdx = t60;

    // 0x180c8927f: add rdi, rax
    rdi = t61;

    // 0x180c89282: xor rdx, r10
    rdx = t62;

    // 0x180c89285: imul rdx, rsi
    rdx = t63;

    // 0x180c89293: mov r10, r8
    r10 = v5944;

    // 0x180c89296: xor r10, rsi
    r10 = t64;

    // 0x180c89299: imul r10, rsi
    r10 = t65;

    // 0x180c8929d: mov rcx, r10
    rcx = v6016;

    // 0x180c892a0: shr rcx, 0x3c
    rcx = t66;

    // 0x180c892a4: mov rax, r10
    rax = v6016;

    // 0x180c892a7: shr rax, 0x20
    rax = t67;

    // 0x180c892ab: shr rax, cl
    rax = t68;

    // 0x180c892ae: xor rax, r10
    rax = t69;

    // 0x180c892b1: imul rax, rsi
    rax = t70;

    // 0x180c892b5: xor rdx, rax
    rdx = t71;

    // 0x180c892c2: xor r10, rdx
    r10 = t72;

    // 0x180c892cf: mov rsi, r8
    rsi = v5944;

    // 0x180c892d2: xor rsi, rdx
    rsi = t73;

    // 0x180c892d5: imul rsi, rdx
    rsi = t74;

    // 0x180c892d9: mov rcx, rsi
    rcx = v6083;

    // 0x180c892dc: shr rcx, 0x3c
    rcx = t75;

    // 0x180c892e0: mov r11, rsi
    r11 = v6083;

    // 0x180c892e3: shr r11, 0x20
    r11 = t76;

    // 0x180c892e7: shr r11, cl
    r11 = t77;

    // 0x180c892ea: xor r11, rsi
    r11 = t78;

    // 0x180c892ed: imul r11, rdx
    r11 = t79;

    // 0x180c892f1: xor r11, rax
    r11 = t80;

    // 0x180c892fe: xor rcx, r11
    rcx = t81;

    // 0x180c89305: mov r14, qword ptr [rbp - 0x48]
    r14 = v4441;

    // 0x180c8930c: lea rdx, [r9 + rdi]
    rdx = v5704;

    // 0x180c89310: add rdx, r15
    rdx = t82;

    // 0x180c8931d: sub rsi, rdx
    rsi = t83;

    // 0x180c89328: or rcx, r10
    rcx = t84;

    // 0x180c8932b: sete bl
    rbx = t85;

    // 0x180c89338: mov r12, r8
    r12 = v5944;

    // 0x180c8933b: xor r12, r10
    r12 = t86;

    // 0x180c8933e: imul r12, r10
    r12 = t87;

    // 0x180c89342: mov rcx, r12
    rcx = v6198;

    // 0x180c89345: shr rcx, 0x3c
    rcx = t88;

    // 0x180c89349: mov r11, r12
    r11 = v6198;

    // 0x180c8934c: shr r11, 0x20
    r11 = t89;

    // 0x180c89350: shr r11, cl
    r11 = t90;

    // 0x180c89356: xor r11, r12
    r11 = t91;

    // 0x180c89359: imul r11, r10
    r11 = t92;

    // 0x180c8935d: xor r11, rax
    r11 = t93;

    // 0x180c89370: sete r10b
    r10 = t94;

    // 0x180c89374: mov r12, r10
    r12 = v6269;

    // 0x180c89381: xor r8, r11
    r8 = t95;

    // 0x180c89384: imul r8, r11
    r8 = t96;

    // 0x180c89388: mov rcx, r8
    rcx = v6282;

    // 0x180c8938b: shr rcx, 0x3c
    rcx = t97;

    // 0x180c8938f: mov r14, r8
    r14 = v6282;

    // 0x180c89392: shr r14, 0x20
    r14 = t98;

    // 0x180c89396: shr r14, cl
    r14 = t99;

    // 0x180c8939f: xor r14, r8
    r14 = t100;

    // 0x180c893a2: imul r14, r11
    r14 = t101;

    // 0x180c893a6: xor r14, rax
    r14 = t102;

    // 0x180c893a9: mov rax, r14
    rax = v6331;

    // 0x180c893ac: sub rax, r15
    rax = t103;

    // 0x180c893af: sub rax, r9
    rax = t104;

    // 0x180c893b2: sub rax, rdi
    rax = v6348;

    // 0x180c893b5: sub rax, rsi
    rax = v6356;

    // 0x180c893c2: add rdi, rax
    rdi = t105;

    // 0x180c893c5: add rdx, qword ptr [rbp - 0x30]
    rdx = t106;

    // 0x180c893c9: add rdx, rsi
    rdx = v6382;

    // 0x180c893d6: add rax, rdx
    rax = t107;

    // 0x180c893dd: mov r8, r12
    r8 = v6313;

    // 0x180c893e0: add rax, rdi
    rax = v6400;

    // 0x180c893e7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2938;

    // 0x180c893ee: mov rax, rcx
    rax = v6433;

    // 0x180c893f1: mov r12, qword ptr [rbp - 0x120]
    r12 = v3036;

    // 0x180c893fb: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3158;

    // 0x180c89402: mov r11, rsi
    r11 = v6446;

    // 0x180c89408: mov rax, qword ptr [rbp - 0x50]
    rax = v4810;

    // 0x180c8940c: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4888;

    // 0x180c89413: sub rax, rdx
    rax = t108;

    // 0x180c89416: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5691;

    // 0x180c8941a: mov r10, rbx
    r10 = v6469;

    // 0x180c8941d: mov r9, qword ptr [rbp - 0x108]
    r9 = v3744;

    // 0x180c89424: or r10, r9
    r10 = v6471;

    // 0x180c89427: or r10, r13
    r10 = v6475;

    // 0x180c8942a: or r10, r8
    r10 = v6482;

    // 0x180c89434: mov r15, qword ptr [rbp - 0x18]
    r15 = v5877;

    // 0x180c89438: or r11, r15
    r11 = v6507;

    // 0x180c8943b: imul r11, rax
    r11 = v6461;

    // 0x180c8943f: add r11, rdx
    r11 = t109;

    // 0x180c89442: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4823;

    // 0x180c89449: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4966;

    // 0x180c89450: sub rdi, rdx
    rdi = t110;

    // 0x180c89458: or r15, rbx
    r15 = v6469;

    // 0x180c8945f: mov rax, qword ptr [rbp - 0x70]
    rax = v3876;

    // 0x180c89463: sub rax, rdx
    rax = t111;

    // 0x180c89466: sub rax, rdi
    rax = v6571;

    // 0x180c89469: imul rax, r15
    rax = v6579;

    // 0x180c8946d: add rax, rdi
    rax = v6587;

    // 0x180c89470: add rdx, rax
    rdx = t112;

    // 0x180c89473: or r13, r8
    r13 = v6412;

    // 0x180c89476: neg rax
    rax = t113;

    // 0x180c8947d: mov r15, r13
    r15 = v6607;

    // 0x180c89480: add rax, rdx
    rax = v6599;

    // 0x180c89487: mov rax, qword ptr [rbp - 0x38]
    rax = v3649;

    // 0x180c8948f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4836;

    // 0x180c89496: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4992;

    // 0x180c8949d: sub rdx, r8
    rdx = v6653;

    // 0x180c894a5: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5813;

    // 0x180c894d0: or rsi, r13
    rsi = v6607;

    // 0x180c894d7: add rsi, r8
    rsi = v6655;

    // 0x180c894e4: mov r13, qword ptr [rbp - 0x98]
    r13 = v2862;

    // 0x180c894ef: mov rax, qword ptr [rbp - 0xf0]
    rax = v4901;

    // 0x180c894f9: imul rdi, qword ptr [rbp - 0x28]
    rdi = v6760;

    // 0x180c89501: mov r8, qword ptr [rbp - 0x58]
    r8 = v4979;

    // 0x180c89505: sub r8, rdi
    r8 = v6780;

    // 0x180c89508: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5395;

    // 0x180c89510: mov rax, qword ptr [rbp - 0x110]
    rax = v3813;

    // 0x180c89517: sub rax, rdi
    rax = v6796;

    // 0x180c8951a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4849;

    // 0x180c89521: sub rcx, rdi
    rcx = v6806;

    // 0x180c89524: add rdi, r8
    rdi = v6792;

    // 0x180c89527: sub rax, r8
    rax = v6798;

    // 0x180c8952a: sub rcx, r8
    rcx = v6808;

    // 0x180c8952d: mov r12, qword ptr [rbp - 0x50]
    r12 = v6551;

    // 0x180c89531: imul rax, r12
    rax = v6824;

    // 0x180c89535: add rdi, rax
    rdi = v6842;

    // 0x180c89538: sub rcx, rax
    rcx = t114;

    // 0x180c8953f: add rcx, rdi
    rcx = v6846;

    // 0x180c89542: mov rax, qword ptr [rbp - 0x90]
    rax = v3215;

    // 0x180c8955b: mov r9, qword ptr [rbp - 0x130]
    r9 = v3377;

    // 0x180c89565: mov r8, r9
    r8 = v6906;

    // 0x180c895bc: mov rax, qword ptr [rbp - 0xd8]
    rax = v5290;

    // 0x180c895ca: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x180c895d1: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6414;

    // 0x180c895dc: mov r11, qword ptr [rbp - 0x70]
    r11 = v6628;

    // 0x180c895f2: mov r11, rax
    r11 = v7020;

    // 0x180c895f9: mov rax, qword ptr [rbp - 0x60]
    rax = v5217;

    // 0x180c895ff: mov rdi, rdx
    rdi = v6790;

    // 0x180c89602: or rax, rdx
    rax = v6790;

    // 0x180c89605: or rax, r10
    rax = v6489;

    // 0x180c89608: mov r10, qword ptr [rbp - 0x18]
    r10 = v5877;

    // 0x180c8960c: or rax, r10
    rax = v7103;

    // 0x180c8960f: imul rax, r9
    rax = v6996;

    // 0x180c8961d: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3606;

    // 0x180c89624: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4875;

    // 0x180c8962b: sub rsi, rdx
    rsi = t115;

    // 0x180c89632: sub r13, rdx
    r13 = t116;

    // 0x180c89635: sub r13, rsi
    r13 = v7158;

    // 0x180c89638: imul r13, r12
    r13 = v7166;

    // 0x180c8963c: add r13, rsi
    r13 = v7174;

    // 0x180c8963f: add rdx, r13
    rdx = t117;

    // 0x180c89642: neg r13
    r13 = t118;

    // 0x180c89649: add r13, rdx
    r13 = v7186;

    // 0x180c89673: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4797;

    // 0x180c89677: add rax, rcx
    rax = v7248;

    // 0x180c8969b: add rdx, rsi
    rdx = v7278;

    // 0x180c896af: add rax, r14
    rax = t119;

    // 0x180c896b7: mov r9, qword ptr [rbp - 0x80]
    r9 = v3894;

    // 0x180c896cb: add rdx, rax
    rdx = v7335;

    // 0x180c896e6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5375;

    // 0x180c896ea: imul r8, rcx
    r8 = v7364;

    // 0x180c896ff: sub r8, rax
    r8 = v7374;

    // 0x180c8970f: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7402;

    // 0x180c8971e: mov rdi, rcx
    rdi = v7372;

    // 0x180c89721: imul rdi, rsi
    rdi = v7414;

    // 0x180c8972f: sub r8, rsi
    r8 = v7422;

    // 0x180c89732: mov rcx, r8
    rcx = v7442;

    // 0x180c89749: add rdi, rax
    rdi = v7466;

    // 0x180c8974f: add rdi, rsi
    rdi = v7482;

    // 0x180c89752: add rdi, r8
    rdi = v7490;

    // 0x180c89762: add rax, rbx
    rax = t120;

    // 0x180c89765: mov r12, r11
    r12 = v7081;

    // 0x180c8976f: pop rbp
    rbp = v2057;

    // 0x1803aacc8: mov rsp, r12
    rsp = v7524;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6527;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7046;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6742;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6866;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7206;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v7566;

    // 0x18019f210: mov r8, rcx
    r8 = v7566;

    // 0x18019f213: imul r8, rax
    r8 = t121;

    // 0x18019f217: mov r14, r8
    r14 = v7704;

    // 0x18019f21a: shr r14, 0x20
    r14 = t122;

    // 0x18019f21e: mov rcx, r8
    rcx = v7704;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t123;

    // 0x18019f225: shr r14, cl
    r14 = t124;

    // 0x18019f228: mov rsi, rdx
    rsi = v7568;

    // 0x18019f22b: xor r14, r8
    r14 = t125;

    // 0x18019f22e: imul r14, rax
    r14 = t126;

    // 0x18019f232: xor r14, rdi
    r14 = t127;

    // 0x18019f23f: imul rax, r14
    rax = t128;

    // 0x18019f24a: neg rax
    rax = t129;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t130;

    // 0x18019f266: neg rax
    rax = t131;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t132;

    // 0x18019f282: neg rax
    rax = t133;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t134;

    // 0x18019f2a1: xor r8, rdi
    r8 = t135;

    // 0x18019f2a4: xor r8, rax
    r8 = t136;

    // 0x18019f2b1: imul rax, r14
    rax = t137;

    // 0x18019f2bc: sub r9, rax
    r9 = t138;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t139;
    *(uint8_t*)0x7fff001fee4e = t140;
    *(uint8_t*)0x7fff001fee4d = t141;
    *(uint8_t*)0x7fff001fee4c = t142;
    *(uint8_t*)0x7fff001fee4b = t143;
    *(uint8_t*)0x7fff001fee4a = t144;
    *(uint8_t*)0x7fff001fee49 = t145;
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
    *(uint8_t*)0x7fff001fee7f = t146;
    *(uint8_t*)0x7fff001fee7e = t147;
    *(uint8_t*)0x7fff001fee7d = t148;
    *(uint8_t*)0x7fff001fee7c = t149;
    *(uint8_t*)0x7fff001fee7b = t150;
    *(uint8_t*)0x7fff001fee7a = t151;
    *(uint8_t*)0x7fff001fee79 = t152;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t153;
    *(uint8_t*)0x7fff001fee26 = t154;
    *(uint8_t*)0x7fff001fee25 = t155;
    *(uint8_t*)0x7fff001fee24 = t156;
    *(uint8_t*)0x7fff001fee23 = t157;
    *(uint8_t*)0x7fff001fee22 = t158;
    *(uint8_t*)0x7fff001fee21 = t159;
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
    *(uint8_t*)0x7fff001feebf = t160;
    *(uint8_t*)0x7fff001feebe = t161;
    *(uint8_t*)0x7fff001feebd = t162;
    *(uint8_t*)0x7fff001feebc = t163;
    *(uint8_t*)0x7fff001feebb = t164;
    *(uint8_t*)0x7fff001feeba = t165;
    *(uint8_t*)0x7fff001feeb9 = t166;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t167;
    *(uint8_t*)0x7fff001feec6 = t168;
    *(uint8_t*)0x7fff001feec5 = t169;
    *(uint8_t*)0x7fff001feec4 = t170;
    *(uint8_t*)0x7fff001feec3 = t171;
    *(uint8_t*)0x7fff001feec2 = t172;
    *(uint8_t*)0x7fff001feec1 = t173;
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
    *(uint8_t*)0x7fff001feee7 = t174;
    *(uint8_t*)0x7fff001feee6 = t175;
    *(uint8_t*)0x7fff001feee5 = t176;
    *(uint8_t*)0x7fff001feee4 = t177;
    *(uint8_t*)0x7fff001feee3 = t178;
    *(uint8_t*)0x7fff001feee2 = t179;
    *(uint8_t*)0x7fff001feee1 = t180;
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
    *(uint8_t*)0x7fff001feeff = t181;
    *(uint8_t*)0x7fff001feefe = t182;
    *(uint8_t*)0x7fff001feefd = t183;
    *(uint8_t*)0x7fff001feefc = t184;
    *(uint8_t*)0x7fff001feefb = t185;
    *(uint8_t*)0x7fff001feefa = t186;
    *(uint8_t*)0x7fff001feef9 = t187;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t188;
    *(uint8_t*)0x7fff001fef0e = t189;
    *(uint8_t*)0x7fff001fef0d = t190;
    *(uint8_t*)0x7fff001fef0c = t191;
    *(uint8_t*)0x7fff001fef0b = t192;
    *(uint8_t*)0x7fff001fef0a = t193;
    *(uint8_t*)0x7fff001fef09 = t194;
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
    *(uint8_t*)0x7fff001fef37 = t195;
    *(uint8_t*)0x7fff001fef36 = t196;
    *(uint8_t*)0x7fff001fef35 = t197;
    *(uint8_t*)0x7fff001fef34 = t198;
    *(uint8_t*)0x7fff001fef33 = t199;
    *(uint8_t*)0x7fff001fef32 = t200;
    *(uint8_t*)0x7fff001fef31 = t201;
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
    *(uint8_t*)0x7fff001fef67 = t202;
    *(uint8_t*)0x7fff001fef66 = t203;
    *(uint8_t*)0x7fff001fef65 = t204;
    *(uint8_t*)0x7fff001fef64 = t205;
    *(uint8_t*)0x7fff001fef63 = t206;
    *(uint8_t*)0x7fff001fef62 = t207;
    *(uint8_t*)0x7fff001fef61 = t208;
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
    *(uint8_t*)0x7fff001fef7f = t209;
    *(uint8_t*)0x7fff001fef7e = t210;
    *(uint8_t*)0x7fff001fef7d = t211;
    *(uint8_t*)0x7fff001fef7c = t212;
    *(uint8_t*)0x7fff001fef7b = t213;
    *(uint8_t*)0x7fff001fef7a = t214;
    *(uint8_t*)0x7fff001fef79 = t215;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t216;
    *(uint8_t*)0x7fff001fefbe = t217;
    *(uint8_t*)0x7fff001fefbd = t218;
    *(uint8_t*)0x7fff001fefbc = t219;
    *(uint8_t*)0x7fff001fefbb = t220;
    *(uint8_t*)0x7fff001fefba = t221;
    *(uint8_t*)0x7fff001fefb9 = t222;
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

    // 0x1803d3b41: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18089b68d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18089b69b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18089b6b0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180c88879: push rbp
    *(uint8_t*)0x7fff001fee37 = t216;
    *(uint8_t*)0x7fff001fee36 = t217;
    *(uint8_t*)0x7fff001fee35 = t218;
    *(uint8_t*)0x7fff001fee34 = t219;
    *(uint8_t*)0x7fff001fee33 = t220;
    *(uint8_t*)0x7fff001fee32 = t221;
    *(uint8_t*)0x7fff001fee31 = t222;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c88902: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2938;

    // 0x180c88938: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2900;

    // 0x180c8894e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3036;

    // 0x180c8896a: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2862;

    // 0x180c889a1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5367c24a04898989;

    // 0x180c889a8: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3158;

    // 0x180c889e8: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3217;

    // 0x180c88a5f: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3215;

    // 0x180c88a6f: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x1;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xfc;
    *(uint64_t*)0x7fff001fed00 = v3377;

    // 0x180c88a87: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xffe43389;

    // 0x180c88a95: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x50;

    // 0x180c88ab2: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3494;

    // 0x180c88abd: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c88ac4: cmp esi, edi
    *(bytes<0>*)<sym> = 0x35cdb;

    // 0x180c88acb: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ca325;

    // 0x180c88aef: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0xe7;
    *(uint8_t*)0x7fff001fecf6 = 0xa2;
    *(uint8_t*)0x7fff001fecf5 = 0x6f;
    *(uint8_t*)0x7fff001fecf4 = 0x27;
    *(uint8_t*)0x7fff001fecf3 = 0xc9;
    *(uint8_t*)0x7fff001fecf2 = 0x7b;
    *(uint8_t*)0x7fff001fecf1 = 0xbc;
    *(uint64_t*)0x7fff001fecf0 = v3606;

    // 0x180c88b04: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3634;

    // 0x180c88b1a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x26608e733c2d4f43;

    // 0x180c88b1d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180c88b2d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x26608e733c2d4f44;

    // 0x180c88b36: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3682;

    // 0x180c88b46: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x65654a6dc1e901a8;

    // 0x180c88b4c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3714;

    // 0x180c88b5c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x65654a6dc1e901a7;

    // 0x180c88b65: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3744;

    // 0x180c88b79: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xa1;
    *(uint8_t*)0x7fff001fedfe = 0x59;
    *(uint8_t*)0x7fff001fedfd = 0x93;
    *(uint8_t*)0x7fff001fedfc = 0x1c;
    *(uint8_t*)0x7fff001fedfb = 0xe2;
    *(uint8_t*)0x7fff001fedfa = 0xfe;
    *(uint8_t*)0x7fff001fedf9 = 0x4a;
    *(uint64_t*)0x7fff001fedf8 = v3649;

    // 0x180c88b8d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3783;

    // 0x180c88bab: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x20;
    *(uint8_t*)0x7fff001fed26 = 0x53;
    *(uint8_t*)0x7fff001fed25 = 0x37;
    *(uint8_t*)0x7fff001fed24 = 0x5e;
    *(uint8_t*)0x7fff001fed23 = 0x64;
    *(uint8_t*)0x7fff001fed22 = 0x74;
    *(uint8_t*)0x7fff001fed21 = 0xc8;
    *(uint64_t*)0x7fff001fed20 = v3813;

    // 0x180c88bc6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3859;

    // 0x180c88bd5: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t223;
    *(uint8_t*)0x7fff001fedc6 = t224;
    *(uint8_t*)0x7fff001fedc5 = t225;
    *(uint8_t*)0x7fff001fedc4 = t226;
    *(uint8_t*)0x7fff001fedc3 = t227;
    *(uint8_t*)0x7fff001fedc2 = t228;
    *(uint8_t*)0x7fff001fedc1 = t229;
    *(uint64_t*)0x7fff001fedc0 = v3876;

    // 0x180c88c02: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x180c88c1f: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x600;

    // 0x180c88c59: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4067;

    // 0x180c88c66: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v3894;

    // 0x180c88c76: cmp r13d, edx
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x180c88c81: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180c88c95: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x600;

    // 0x180c88ce1: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xfff458ef;

    // 0x180c88cf5: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x1;

    // 0x180c88d5a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xbce98fd66bd5da40;

    // 0x180c88d63: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4441;

    // 0x180c88ea5: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x71;
    *(uint8_t*)0x7fff001fee06 = 0x48;
    *(uint8_t*)0x7fff001fee05 = 0xf7;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x86;
    *(uint8_t*)0x7fff001fee02 = 0x53;
    *(uint8_t*)0x7fff001fee01 = 0x89;
    *(uint64_t*)0x7fff001fee00 = v4797;

    // 0x180c88ead: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t230;
    *(uint8_t*)0x7fff001fede6 = t231;
    *(uint8_t*)0x7fff001fede5 = t232;
    *(uint8_t*)0x7fff001fede4 = t233;
    *(uint8_t*)0x7fff001fede3 = t234;
    *(uint8_t*)0x7fff001fede2 = t235;
    *(uint8_t*)0x7fff001fede1 = t236;
    *(uint64_t*)0x7fff001fede0 = v4810;

    // 0x180c88eb5: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t237;
    *(uint8_t*)0x7fff001fed66 = t238;
    *(uint8_t*)0x7fff001fed65 = t239;
    *(uint8_t*)0x7fff001fed64 = t240;
    *(uint8_t*)0x7fff001fed63 = t241;
    *(uint8_t*)0x7fff001fed62 = t242;
    *(uint8_t*)0x7fff001fed61 = t243;
    *(uint64_t*)0x7fff001fed60 = v4823;

    // 0x180c88ec3: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t244;
    *(uint8_t*)0x7fff001fed4e = t245;
    *(uint8_t*)0x7fff001fed4d = t246;
    *(uint8_t*)0x7fff001fed4c = t247;
    *(uint8_t*)0x7fff001fed4b = t248;
    *(uint8_t*)0x7fff001fed4a = t249;
    *(uint8_t*)0x7fff001fed49 = t250;
    *(uint64_t*)0x7fff001fed48 = v4836;

    // 0x180c88ed1: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t251;
    *(uint8_t*)0x7fff001fed3e = t252;
    *(uint8_t*)0x7fff001fed3d = t253;
    *(uint8_t*)0x7fff001fed3c = t254;
    *(uint8_t*)0x7fff001fed3b = t255;
    *(uint8_t*)0x7fff001fed3a = t256;
    *(uint8_t*)0x7fff001fed39 = t257;
    *(uint64_t*)0x7fff001fed38 = v4849;

    // 0x180c88edf: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t258;
    *(uint8_t*)0x7fff001fedf6 = t259;
    *(uint8_t*)0x7fff001fedf5 = t260;
    *(uint8_t*)0x7fff001fedf4 = t261;
    *(uint8_t*)0x7fff001fedf3 = t262;
    *(uint8_t*)0x7fff001fedf2 = t263;
    *(uint8_t*)0x7fff001fedf1 = t264;
    *(uint64_t*)0x7fff001fedf0 = v4862;

    // 0x180c88eea: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t265;
    *(uint8_t*)0x7fff001fed36 = t266;
    *(uint8_t*)0x7fff001fed35 = t267;
    *(uint8_t*)0x7fff001fed34 = t268;
    *(uint8_t*)0x7fff001fed33 = t269;
    *(uint8_t*)0x7fff001fed32 = t270;
    *(uint8_t*)0x7fff001fed31 = t271;
    *(uint64_t*)0x7fff001fed30 = v4875;

    // 0x180c88ef8: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t272;
    *(uint8_t*)0x7fff001fed76 = t273;
    *(uint8_t*)0x7fff001fed75 = t274;
    *(uint8_t*)0x7fff001fed74 = t275;
    *(uint8_t*)0x7fff001fed73 = t276;
    *(uint8_t*)0x7fff001fed72 = t277;
    *(uint8_t*)0x7fff001fed71 = t278;
    *(uint64_t*)0x7fff001fed70 = v4888;

    // 0x180c88f06: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xa8;
    *(uint8_t*)0x7fff001fed46 = 0x4b;
    *(uint8_t*)0x7fff001fed45 = 0xc4;
    *(uint8_t*)0x7fff001fed44 = 0xe0;
    *(uint8_t*)0x7fff001fed43 = 0x64;
    *(uint8_t*)0x7fff001fed42 = 0x53;
    *(uint8_t*)0x7fff001fed41 = 0x32;
    *(uint64_t*)0x7fff001fed40 = v4901;

    // 0x180c88f15: mov qword ptr [rbx + rdi], rcx
    *(uint8_t*)0x7fff001fedbf = 0x44;
    *(uint8_t*)0x7fff001fedbe = 0xaf;
    *(uint8_t*)0x7fff001fedbd = 0x18;
    *(uint8_t*)0x7fff001fedbc = 0x98;
    *(uint8_t*)0x7fff001fedbb = 0x1d;
    *(uint8_t*)0x7fff001fedba = 0x96;
    *(uint8_t*)0x7fff001fedb9 = 0x9d;
    *(uint64_t*)0x7fff001fedb8 = v4914;

    // 0x180c88f2f: cmp rdx, rax
    *(bytes<0>*)<sym> = t279;

    // 0x180c88f3a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x44;
    *(uint8_t*)0x7fff001fed6e = 0xaf;
    *(uint8_t*)0x7fff001fed6d = 0x18;
    *(uint8_t*)0x7fff001fed6c = 0x98;
    *(uint8_t*)0x7fff001fed6b = 0x1d;
    *(uint8_t*)0x7fff001fed6a = 0x96;
    *(uint8_t*)0x7fff001fed69 = 0x9d;
    *(uint64_t*)0x7fff001fed68 = v4966;

    // 0x180c88f45: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x44;
    *(uint8_t*)0x7fff001fedde = 0xaf;
    *(uint8_t*)0x7fff001feddd = 0x18;
    *(uint8_t*)0x7fff001feddc = 0x98;
    *(uint8_t*)0x7fff001feddb = 0x1d;
    *(uint8_t*)0x7fff001fedda = 0x96;
    *(uint8_t*)0x7fff001fedd9 = 0x9d;
    *(uint64_t*)0x7fff001fedd8 = v4979;

    // 0x180c88f51: and edi, r12d
    *(bytes<0>*)<sym> = t280;

    // 0x180c88fca: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xfa;
    *(uint8_t*)0x7fff001fed56 = 0x91;
    *(uint8_t*)0x7fff001fed55 = 0x5;
    *(uint8_t*)0x7fff001fed54 = 0x59;
    *(uint8_t*)0x7fff001fed53 = 0x65;
    *(uint8_t*)0x7fff001fed52 = 0x3a;
    *(uint8_t*)0x7fff001fed51 = 0xea;
    *(uint64_t*)0x7fff001fed50 = v5123;

    // 0x180c89012: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5217;

    // 0x180c89052: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xfe;
    *(uint8_t*)0x7fff001fed5e = 0xde;
    *(uint8_t*)0x7fff001fed5d = 0x2;
    *(uint8_t*)0x7fff001fed5c = 0xd;
    *(uint8_t*)0x7fff001fed5b = 0x21;
    *(uint8_t*)0x7fff001fed5a = 0xf4;
    *(uint8_t*)0x7fff001fed59 = 0x41;
    *(uint64_t*)0x7fff001fed58 = v5290;

    // 0x180c89097: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5375;

    // 0x180c890a2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5395;

    // 0x180c8919c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5691;

    // 0x180c891a7: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xfb;
    *(uint8_t*)0x7fff001fed7e = 0x7b;
    *(uint8_t*)0x7fff001fed7d = 0xbf;
    *(uint8_t*)0x7fff001fed7c = 0x7f;
    *(uint8_t*)0x7fff001fed7b = 0xbe;
    *(uint8_t*)0x7fff001fed7a = 0xf7;
    *(uint8_t*)0x7fff001fed79 = 0xce;
    *(uint64_t*)0x7fff001fed78 = v5708;

    // 0x180c891c1: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4992;

    // 0x180c891f9: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x38;
    *(uint8_t*)0x7fff001fed86 = 0xf3;
    *(uint8_t*)0x7fff001fed85 = 0x86;
    *(uint8_t*)0x7fff001fed84 = 0x73;
    *(uint8_t*)0x7fff001fed83 = 0xe0;
    *(uint8_t*)0x7fff001fed82 = 0xd4;
    *(uint8_t*)0x7fff001fed81 = 0xb5;
    *(uint64_t*)0x7fff001fed80 = v5813;

    // 0x180c89231: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5877;

    // 0x180c8923f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xd8;
    *(uint8_t*)0x7fff001fedce = 0x32;
    *(uint8_t*)0x7fff001fedcd = 0x75;
    *(uint8_t*)0x7fff001fedcc = 0x5c;
    *(uint8_t*)0x7fff001fedcb = 0x85;
    *(uint8_t*)0x7fff001fedca = 0xe2;
    *(uint8_t*)0x7fff001fedc9 = 0x39;
    *(uint64_t*)0x7fff001fedc8 = v5906;

    // 0x180c8936d: cmp r11, rcx
    *(bytes<0>*)<sym> = t281;

    // 0x180c893e3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t282;
    *(uint8_t*)0x7fff001fedf6 = t283;
    *(uint8_t*)0x7fff001fedf5 = t284;
    *(uint8_t*)0x7fff001fedf4 = t285;
    *(uint8_t*)0x7fff001fedf3 = t286;
    *(uint8_t*)0x7fff001fedf2 = t287;
    *(uint8_t*)0x7fff001fedf1 = t288;
    *(uint64_t*)0x7fff001fedf0 = v6414;

    // 0x180c8942d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6412;

    // 0x180c8945b: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6551;

    // 0x180c89483: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t289;
    *(uint8_t*)0x7fff001fedc6 = t290;
    *(uint8_t*)0x7fff001fedc5 = t291;
    *(uint8_t*)0x7fff001fedc4 = t292;
    *(uint8_t*)0x7fff001fedc3 = t293;
    *(uint8_t*)0x7fff001fedc2 = t294;
    *(uint8_t*)0x7fff001fedc1 = t295;
    *(uint64_t*)0x7fff001fedc0 = v6628;

    // 0x180c89555: cmp edi, 0x58
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180c89572: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffc00;

    // 0x180c895d5: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t296;
    *(uint8_t*)0x7fff001fee46 = t297;
    *(uint8_t*)0x7fff001fee45 = t298;
    *(uint8_t*)0x7fff001fee44 = t299;
    *(uint8_t*)0x7fff001fee43 = t300;
    *(uint8_t*)0x7fff001fee42 = t301;
    *(uint8_t*)0x7fff001fee41 = t302;
    *(uint64_t*)0x7fff001fee40 = v7022;

    // 0x180c895d8: mov qword ptr [rax + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t303;
    *(uint8_t*)0x7fff001fee7e = t304;
    *(uint8_t*)0x7fff001fee7d = t305;
    *(uint8_t*)0x7fff001fee7c = t306;
    *(uint8_t*)0x7fff001fee7b = t307;
    *(uint8_t*)0x7fff001fee7a = t308;
    *(uint8_t*)0x7fff001fee79 = t309;
    *(uint64_t*)0x7fff001fee78 = v6527;

    // 0x180c895e0: mov qword ptr [rax + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t310;
    *(uint8_t*)0x7fff001feebe = t311;
    *(uint8_t*)0x7fff001feebd = t312;
    *(uint8_t*)0x7fff001feebc = t313;
    *(uint8_t*)0x7fff001feebb = t314;
    *(uint8_t*)0x7fff001feeba = t315;
    *(uint8_t*)0x7fff001feeb9 = t316;
    *(uint64_t*)0x7fff001feeb8 = v7046;

    // 0x180c895e4: mov qword ptr [rax + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6742;

    // 0x180c895eb: mov qword ptr [rax + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = 0x20;
    *(uint8_t*)0x7fff001feee6 = 0x53;
    *(uint8_t*)0x7fff001feee5 = 0x37;
    *(uint8_t*)0x7fff001feee4 = 0x5e;
    *(uint8_t*)0x7fff001feee3 = 0x64;
    *(uint8_t*)0x7fff001feee2 = 0x74;
    *(uint8_t*)0x7fff001feee1 = 0xc8;
    *(uint64_t*)0x7fff001feee0 = v6866;

    // 0x180c89616: mov qword ptr [r11 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7123;

    // 0x180c8964c: mov qword ptr [r11 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t317;
    *(uint8_t*)0x7fff001fef36 = t318;
    *(uint8_t*)0x7fff001fef35 = t319;
    *(uint8_t*)0x7fff001fef34 = t320;
    *(uint8_t*)0x7fff001fef33 = t321;
    *(uint8_t*)0x7fff001fef32 = t322;
    *(uint8_t*)0x7fff001fef31 = t323;
    *(uint64_t*)0x7fff001fef30 = v7206;

    // 0x180c8969e: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7290;

    // 0x180c896ce: mov qword ptr [r11 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7343;

    // 0x1803aaccb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x1803aacd0;

    // 0x1803aacd8: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x1803aacdd;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t324;
    *(uint8_t*)0x7fff001feff6 = t325;
    *(uint8_t*)0x7fff001feff5 = t326;
    *(uint8_t*)0x7fff001feff4 = t327;
    *(uint8_t*)0x7fff001feff3 = t328;
    *(uint8_t*)0x7fff001feff2 = t329;
    *(uint8_t*)0x7fff001feff1 = t330;
    *(uint64_t*)0x7fff001feff0 = v7578;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t331;
    *(uint8_t*)0x7fff001fefee = t332;
    *(uint8_t*)0x7fff001fefed = t333;
    *(uint8_t*)0x7fff001fefec = t334;
    *(uint8_t*)0x7fff001fefeb = t335;
    *(uint8_t*)0x7fff001fefea = t336;
    *(uint8_t*)0x7fff001fefe9 = t337;
    *(uint64_t*)0x7fff001fefe8 = v7594;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t338;
    *(uint8_t*)0x7fff001fefe6 = t339;
    *(uint8_t*)0x7fff001fefe5 = t340;
    *(uint8_t*)0x7fff001fefe4 = t341;
    *(uint8_t*)0x7fff001fefe3 = t342;
    *(uint8_t*)0x7fff001fefe2 = t343;
    *(uint8_t*)0x7fff001fefe1 = t344;
    *(uint64_t*)0x7fff001fefe0 = v7552;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t345;
    *(uint8_t*)0x7fff001fefde = t346;
    *(uint8_t*)0x7fff001fefdd = t347;
    *(uint8_t*)0x7fff001fefdc = t348;
    *(uint8_t*)0x7fff001fefdb = t349;
    *(uint8_t*)0x7fff001fefda = t350;
    *(uint8_t*)0x7fff001fefd9 = t351;
    *(uint64_t*)0x7fff001fefd8 = v7608;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t352;
    *(uint8_t*)0x7fff001fefd6 = t353;
    *(uint8_t*)0x7fff001fefd5 = t354;
    *(uint8_t*)0x7fff001fefd4 = t355;
    *(uint8_t*)0x7fff001fefd3 = t356;
    *(uint8_t*)0x7fff001fefd2 = t357;
    *(uint8_t*)0x7fff001fefd1 = t358;
    *(uint64_t*)0x7fff001fefd0 = v7586;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x6ff9d55721b13f77: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t359;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t359;

    // 0x6ff9d55721b13f79: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t360;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t360;

    // 0x6ff9d55721b13f7b: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t361;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t361;

    // 0x6ff9d55721b13f7d: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t362;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t362;

    // 0x6ff9d55721b13f7f: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t363;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t363;

    // 0x6ff9d55721b13f81: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t364;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t364;

    // 0x6ff9d55721b13f83: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t365;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t365;

    // 0x6ff9d55721b13f85: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t366;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t366;

    // 0x6ff9d55721b13f87: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t367;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t367;

    // 0x6ff9d55721b13f89: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t368;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t368;

    // 0x6ff9d55721b13f8b: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t369;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t369;

    // 0x6ff9d55721b13f8d: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t370;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t370;

    // 0x6ff9d55721b13f8f: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t371;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t371;

    // 0x6ff9d55721b13f91: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t372;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t372;

    // 0x6ff9d55721b13f93: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t373;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t373;

    // 0x6ff9d55721b13f95: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t374;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t374;

    // 0x6ff9d55721b13f97: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t375;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t375;

    // 0x6ff9d55721b13f99: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t376;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t376;

    // 0x6ff9d55721b13f9b: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t377;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t377;

    // 0x6ff9d55721b13f9d: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t378;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t378;

    // 0x6ff9d55721b13f9f: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t379;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t379;

    // 0x6ff9d55721b13fa1: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t380;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t380;

    // 0x6ff9d55721b13fa3: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t381;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t381;

    // 0x6ff9d55721b13fa5: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t382;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t382;

    // 0x6ff9d55721b13fa7: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t383;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t383;

    // 0x6ff9d55721b13fa9: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t384;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t384;

    // 0x6ff9d55721b13fab: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t385;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t385;

    // 0x6ff9d55721b13fad: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t386;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t386;

    // 0x6ff9d55721b13faf: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t387;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t387;

    // 0x6ff9d55721b13fb1: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t388;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t388;

    // 0x6ff9d55721b13fb3: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t389;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t389;

    // 0x6ff9d55721b13fb5: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t390;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t390;

    // 0x6ff9d55721b13fb7: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t391;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t391;

    // 0x6ff9d55721b13fb9: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t392;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t392;

    // 0x6ff9d55721b13fbb: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t393;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t393;

    // 0x6ff9d55721b13fbd: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t394;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t394;

    // 0x6ff9d55721b13fbf: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t395;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t395;

    // 0x6ff9d55721b13fc1: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t396;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t396;

    // 0x6ff9d55721b13fc3: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t397;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t397;

    // 0x6ff9d55721b13fc5: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t398;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t398;

    // 0x6ff9d55721b13fc7: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t399;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t399;

    // 0x6ff9d55721b13fc9: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t400;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t400;

    // 0x6ff9d55721b13fcb: add byte ptr [rax], al
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t401;
    *(uint8_t*)0x1298e4d2ba9e9fa0 = t401;
```
