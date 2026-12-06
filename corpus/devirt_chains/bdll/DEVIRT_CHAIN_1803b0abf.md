# Devirtualized pseudocode — chain bdll_1803b0abf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b0abf` |
| seed | `0xb13ae77c224b1987` |
| insns_emulated | `1013` |
| expected_insns | `921` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 902 |
| raw mem_writes | 1176 |
| stmts after lifting | 2078 |
| constant-only writes before fold | 1186 |
| constant-only writes after fold  | 1186 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 595 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x8b00c6a9fc543383
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2833)
    t2 = (v3429 - v3027)
    t3 = (v2837 - v3708)
    t4 = (v3710 - v3737)
    t5 = (v3752 + v3744)
    t6 = (v3737 + v3708)
    t7 = (v3797 ^ v3793)
    t8 = (v3799 * v3793)
    t9 = (v3810 >> 0x3c)
   t10 = (v3819 >> 0x20)
   t11 = (v3821 >> (zext<64>(extract<7:0>(v3812)) & 0x3f))
   t12 = (v3837 ^ v3835)
   t13 = (v3839 * v3835)
   t14 = (v3850 >> 0x3c)
   t15 = (v3859 >> 0x20)
   t16 = (v3861 >> (zext<64>(extract<7:0>(v3852)) & 0x3f))
   t17 = (v3828 ^ v3806)
   t18 = (v3875 * v3793)
   t19 = (v3868 ^ v3846)
   t20 = (v3886 * v3835)
   t21 = (v3882 ^ v3893)
   t22 = (v3904 + v3897)
   t23 = (v3916 ^ v3914)
   t24 = (v3918 * v3914)
   t25 = (v3929 >> 0x3c)
   t26 = (v3938 >> 0x20)
   t27 = (v3940 >> (zext<64>(extract<7:0>(v3931)) & 0x3f))
   t28 = (v3947 ^ v3925)
   t29 = (v3954 * v3914)
   t30 = (v3961 ^ v3893)
   t31 = (v3972 ^ v3965)
   t32 = (v3983 ^ v3981)
   t33 = (v3985 * v3981)
   t34 = (v3996 >> 0x3c)
   t35 = (v4005 >> 0x20)
   t36 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
   t37 = (v4014 ^ v3992)
   t38 = (v4021 * v3981)
   t39 = (v4028 ^ v3893)
   t40 = (v4039 ^ v4032)
   t41 = (v4041 | v3974)
   t42 = concat(0x0, ((v4060 == 1) ? 0x1 : 0x0))
   t43 = (v4066 ^ v4064)
   t44 = (v4068 * v4064)
   t45 = (v4079 >> 0x3c)
   t46 = (v4088 >> 0x20)
   t47 = (v4090 >> (zext<64>(extract<7:0>(v4081)) & 0x3f))
   t48 = (v4097 ^ v4075)
   t49 = (v4104 * v4064)
   t50 = (v4111 ^ v3893)
   t51 = concat(0x0, ((v4130 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4136)
   t53 = (v3906 * v4144)
   t54 = (v4368 - v4342)
   t55 = (v4378 + v4342)
   t56 = (v4599 - v4591)
   t57 = (v4609 + v4601)
   t58 = (v4840 - v4663)
   t59 = (v5048 - v4663)
   t60 = (v5077 + v5058)
   t61 = (v5297 - v5289)
   t62 = (v5547 - v4663)
   t63 = (v5581 + v5573)
   t64 = (v5289 + v2794)
   t65 = (v5607 + v5599)
   t66 = (v5653 - v5655)
   t67 = (v5667 * v5657)
   t68 = (v5655 + v5669)
   t69 = -(v5673)
   t70 = (v5669 + v5691)
   t71 = (v5657 - v5695)
   t72 = (v5711 - v5689)
   t73 = (v5689 + v5691)
   t74 = (v5713 - v5691)
   t75 = (v6005 - v6003)
   t76 = (v6007 - v5885)
   t77 = (v6023 + v6015)
   t78 = (v6049 - v6051)
   t79 = (v6003 - v6083)
   t80 = (v6085 + v5894)
   t81 = (v6101 - v6120)
   t82 = (v6025 - v6120)
   t83 = (v6120 + v6075)
   t84 = (v6075 - v6051)
   t85 = (v6247 + v6239)
   t86 = (v6332 * v5665)
   t87 = (v6346 - v6338)
   t88 = (v6334 + v6358)
   t89 = (v6324 - v6362)
   t90 = (v6380 - v6378)
   t91 = (v6382 - v6390)
   t92 = (v6400 + v6392)
   t93 = (v6378 - v6356)
   t94 = (v6412 + v6420)
   t95 = (v6430 - v6444)
   t96 = (v6402 - v6444)
   t97 = (v6444 + v6410)
   t98 = (v6410 - v6356)
   t99 = (v6356 + v6358)
  t100 = (v6472 - v6358)
  t101 = (v6496 + v6504)
  t102 = (v6422 - v6358)
  t103 = (v6574 + v6566)
  t104 = (v6647 + v6448)
  t105 = (v6669 + v6677)
  t106 = (v6712 * v6714)
  t107 = (v6720 * v6714)
  t108 = (v6726 - v6728)
  t109 = (v6714 * v6730)
  t110 = (v6728 + v6738)
  t111 = (v6750 - v6742)
  t112 = (v6738 + v6762)
  t113 = (v6730 - v6766)
  t114 = (v6782 - v6742)
  t115 = (v6742 + v6762)
  t116 = (v6784 - v6762)
  t117 = (v6802 + v6722)
  t118 = (v6722 - v6812)
  t119 = (v6871 + v6863)
  t120 = (v7022 + v6124)
  t121 = (v7131 + v7123)
  t122 = (v7157 + v7149)
  t123 = (v7311 + v7303)
  t124 = (v7333 + v7325)
  t125 = (v6716 + v2999)
  t126 = (v7347 + v6812)
  t127 = (v7403 + v7395)
  t128 = (v7405 + v5632)
  t129 = (v7567 * v7565)
  t130 = (v7573 >> 0x20)
  t131 = (v7582 >> 0x3c)
  t132 = (v7575 >> (zext<64>(extract<7:0>(v7584)) & 0x3f))
  t133 = (v7591 ^ v7569)
  t134 = (v7598 * v7565)
  t135 = (v7605 ^ v7563)
  t136 = (v7616 * v7609)
  t137 = (v7622 ^ v7618)
  t138 = (v7609 * v7639)
  t139 = (v7645 ^ v7641)
  t140 = (v7664 * v7561)
  t141 = extract<127:64>((zext<?>(v7664) * zext<?>(v7561)))
  t142 = extract<63:0>(bvudiv(concat(v7667, v7666), zext<?>(v7453)))
  t143 = extract<63:0>(bvurem(concat(v7667, v7666), zext<?>(v7453)))
  t144 = extract<63:56>(v2059)
  t145 = extract<55:48>(v2059)
  t146 = extract<47:40>(v2059)
  t147 = extract<39:32>(v2059)
  t148 = extract<31:24>(v2059)
  t149 = extract<23:16>(v2059)
  t150 = extract<15:8>(v2059)
  t151 = extract<63:56>(v2050)
  t152 = extract<55:48>(v2050)
  t153 = extract<47:40>(v2050)
  t154 = extract<39:32>(v2050)
  t155 = extract<31:24>(v2050)
  t156 = extract<23:16>(v2050)
  t157 = extract<15:8>(v2050)
  t158 = extract<63:56>(v2056)
  t159 = extract<55:48>(v2056)
  t160 = extract<47:40>(v2056)
  t161 = extract<39:32>(v2056)
  t162 = extract<31:24>(v2056)
  t163 = extract<23:16>(v2056)
  t164 = extract<15:8>(v2056)
  t165 = extract<63:56>(v2048)
  t166 = extract<55:48>(v2048)
  t167 = extract<47:40>(v2048)
  t168 = extract<39:32>(v2048)
  t169 = extract<31:24>(v2048)
  t170 = extract<23:16>(v2048)
  t171 = extract<15:8>(v2048)
  t172 = extract<63:56>(v2049)
  t173 = extract<55:48>(v2049)
  t174 = extract<47:40>(v2049)
  t175 = extract<39:32>(v2049)
  t176 = extract<31:24>(v2049)
  t177 = extract<23:16>(v2049)
  t178 = extract<15:8>(v2049)
  t179 = extract<63:56>(v2055)
  t180 = extract<55:48>(v2055)
  t181 = extract<47:40>(v2055)
  t182 = extract<39:32>(v2055)
  t183 = extract<31:24>(v2055)
  t184 = extract<23:16>(v2055)
  t185 = extract<15:8>(v2055)
  t186 = extract<63:56>(v2054)
  t187 = extract<55:48>(v2054)
  t188 = extract<47:40>(v2054)
  t189 = extract<39:32>(v2054)
  t190 = extract<31:24>(v2054)
  t191 = extract<23:16>(v2054)
  t192 = extract<15:8>(v2054)
  t193 = extract<63:56>(v2051)
  t194 = extract<55:48>(v2051)
  t195 = extract<47:40>(v2051)
  t196 = extract<39:32>(v2051)
  t197 = extract<31:24>(v2051)
  t198 = extract<23:16>(v2051)
  t199 = extract<15:8>(v2051)
  t200 = extract<63:56>(v2247)
  t201 = extract<55:48>(v2247)
  t202 = extract<47:40>(v2247)
  t203 = extract<39:32>(v2247)
  t204 = extract<31:24>(v2247)
  t205 = extract<23:16>(v2247)
  t206 = extract<15:8>(v2247)
  t207 = extract<63:56>(v2058)
  t208 = extract<55:48>(v2058)
  t209 = extract<47:40>(v2058)
  t210 = extract<39:32>(v2058)
  t211 = extract<31:24>(v2058)
  t212 = extract<23:16>(v2058)
  t213 = extract<15:8>(v2058)
  t214 = extract<63:56>(v2053)
  t215 = extract<55:48>(v2053)
  t216 = extract<47:40>(v2053)
  t217 = extract<39:32>(v2053)
  t218 = extract<31:24>(v2053)
  t219 = extract<23:16>(v2053)
  t220 = extract<15:8>(v2053)
  t221 = extract<63:56>(v2057)
  t222 = extract<55:48>(v2057)
  t223 = extract<47:40>(v2057)
  t224 = extract<39:32>(v2057)
  t225 = extract<31:24>(v2057)
  t226 = extract<23:16>(v2057)
  t227 = extract<15:8>(v2057)
  t228 = extract<63:56>(v2807)
  t229 = extract<55:48>(v2807)
  t230 = extract<47:40>(v2807)
  t231 = extract<39:32>(v2807)
  t232 = extract<31:24>(v2807)
  t233 = extract<23:16>(v2807)
  t234 = extract<15:8>(v2807)
  t235 = extract<63:56>(v2820)
  t236 = extract<55:48>(v2820)
  t237 = extract<47:40>(v2820)
  t238 = extract<39:32>(v2820)
  t239 = extract<31:24>(v2820)
  t240 = extract<23:16>(v2820)
  t241 = extract<15:8>(v2820)
  t242 = extract<63:56>(v2833)
  t243 = extract<55:48>(v2833)
  t244 = extract<47:40>(v2833)
  t245 = extract<39:32>(v2833)
  t246 = extract<31:24>(v2833)
  t247 = extract<23:16>(v2833)
  t248 = extract<15:8>(v2833)
  t249 = extract<63:56>(v3001)
  t250 = extract<55:48>(v3001)
  t251 = extract<47:40>(v3001)
  t252 = extract<39:32>(v3001)
  t253 = extract<31:24>(v3001)
  t254 = extract<23:16>(v3001)
  t255 = extract<15:8>(v3001)
  t256 = extract<63:56>(v3014)
  t257 = extract<55:48>(v3014)
  t258 = extract<47:40>(v3014)
  t259 = extract<39:32>(v3014)
  t260 = extract<31:24>(v3014)
  t261 = extract<23:16>(v3014)
  t262 = extract<15:8>(v3014)
  t263 = extract<63:56>(v3029)
  t264 = extract<55:48>(v3029)
  t265 = extract<47:40>(v3029)
  t266 = extract<39:32>(v3029)
  t267 = extract<31:24>(v3029)
  t268 = extract<23:16>(v3029)
  t269 = extract<15:8>(v3029)
  t270 = extract<63:56>(v3055)
  t271 = extract<55:48>(v3055)
  t272 = extract<47:40>(v3055)
  t273 = extract<39:32>(v3055)
  t274 = extract<31:24>(v3055)
  t275 = extract<23:16>(v3055)
  t276 = extract<15:8>(v3055)
  t277 = extract<63:56>(v3068)
  t278 = extract<55:48>(v3068)
  t279 = extract<47:40>(v3068)
  t280 = extract<39:32>(v3068)
  t281 = extract<31:24>(v3068)
  t282 = extract<23:16>(v3068)
  t283 = extract<15:8>(v3068)
  t284 = extract<63:56>(v3081)
  t285 = extract<55:48>(v3081)
  t286 = extract<47:40>(v3081)
  t287 = extract<39:32>(v3081)
  t288 = extract<31:24>(v3081)
  t289 = extract<23:16>(v3081)
  t290 = extract<15:8>(v3081)
  t291 = extract<63:56>(v3107)
  t292 = extract<55:48>(v3107)
  t293 = extract<47:40>(v3107)
  t294 = extract<39:32>(v3107)
  t295 = extract<31:24>(v3107)
  t296 = extract<23:16>(v3107)
  t297 = extract<15:8>(v3107)
  t298 = extract<63:56>(v3027)
  t299 = extract<55:48>(v3027)
  t300 = extract<47:40>(v3027)
  t301 = extract<39:32>(v3027)
  t302 = extract<31:24>(v3027)
  t303 = extract<23:16>(v3027)
  t304 = extract<15:8>(v3027)
  t305 = extract<63:56>(v3774)
  t306 = extract<55:48>(v3774)
  t307 = extract<47:40>(v3774)
  t308 = extract<39:32>(v3774)
  t309 = extract<31:24>(v3774)
  t310 = extract<23:16>(v3774)
  t311 = extract<15:8>(v3774)
  t312 = (v4115 - v4122)
  t313 = (extract<31:0>(v4134) & extract<31:0>(v4062))
  t314 = extract<63:56>(v4137)
  t315 = extract<55:48>(v4137)
  t316 = extract<47:40>(v4137)
  t317 = extract<39:32>(v4137)
  t318 = extract<31:24>(v4136)
  t319 = extract<23:16>(v4136)
  t320 = extract<15:8>(v4136)
  t321 = extract<63:56>(v5632)
  t322 = extract<55:48>(v5632)
  t323 = extract<47:40>(v5632)
  t324 = extract<39:32>(v5632)
  t325 = extract<31:24>(v5632)
  t326 = extract<23:16>(v5632)
  t327 = extract<15:8>(v5632)
  t328 = extract<63:56>(v5640)
  t329 = extract<55:48>(v5640)
  t330 = extract<47:40>(v5640)
  t331 = extract<39:32>(v5640)
  t332 = extract<31:24>(v5640)
  t333 = extract<23:16>(v5640)
  t334 = extract<15:8>(v5640)
  t335 = extract<63:56>(v5849)
  t336 = extract<55:48>(v5849)
  t337 = extract<47:40>(v5849)
  t338 = extract<39:32>(v5849)
  t339 = extract<31:24>(v5849)
  t340 = extract<23:16>(v5849)
  t341 = extract<15:8>(v5849)
  t342 = extract<63:56>(v6124)
  t343 = extract<55:48>(v6124)
  t344 = extract<47:40>(v6124)
  t345 = extract<39:32>(v6124)
  t346 = extract<31:24>(v6124)
  t347 = extract<23:16>(v6124)
  t348 = extract<15:8>(v6124)
  t349 = extract<63:56>(v6143)
  t350 = extract<55:48>(v6143)
  t351 = extract<47:40>(v6143)
  t352 = extract<39:32>(v6143)
  t353 = extract<31:24>(v6143)
  t354 = extract<23:16>(v6143)
  t355 = extract<15:8>(v6143)
  t356 = extract<63:56>(v6162)
  t357 = extract<55:48>(v6162)
  t358 = extract<47:40>(v6162)
  t359 = extract<39:32>(v6162)
  t360 = extract<31:24>(v6162)
  t361 = extract<23:16>(v6162)
  t362 = extract<15:8>(v6162)
  t363 = extract<63:56>(v6299)
  t364 = extract<55:48>(v6299)
  t365 = extract<47:40>(v6299)
  t366 = extract<39:32>(v6299)
  t367 = extract<31:24>(v6299)
  t368 = extract<23:16>(v6299)
  t369 = extract<15:8>(v6299)
  t370 = extract<63:56>(v6626)
  t371 = extract<55:48>(v6626)
  t372 = extract<47:40>(v6626)
  t373 = extract<39:32>(v6626)
  t374 = extract<31:24>(v6626)
  t375 = extract<23:16>(v6626)
  t376 = extract<15:8>(v6626)
  t377 = extract<63:56>(v6693)
  t378 = extract<55:48>(v6693)
  t379 = extract<47:40>(v6693)
  t380 = extract<39:32>(v6693)
  t381 = extract<31:24>(v6693)
  t382 = extract<23:16>(v6693)
  t383 = extract<15:8>(v6693)
  t384 = extract<63:56>(v6812)
  t385 = extract<55:48>(v6812)
  t386 = extract<47:40>(v6812)
  t387 = extract<39:32>(v6812)
  t388 = extract<31:24>(v6812)
  t389 = extract<23:16>(v6812)
  t390 = extract<15:8>(v6812)
  t391 = extract<63:56>(v7001)
  t392 = extract<55:48>(v7001)
  t393 = extract<47:40>(v7001)
  t394 = extract<39:32>(v7001)
  t395 = extract<31:24>(v7001)
  t396 = extract<23:16>(v7001)
  t397 = extract<15:8>(v7001)
  t398 = extract<63:56>(v7060)
  t399 = extract<55:48>(v7060)
  t400 = extract<47:40>(v7060)
  t401 = extract<39:32>(v7060)
  t402 = extract<31:24>(v7060)
  t403 = extract<23:16>(v7060)
  t404 = extract<15:8>(v7060)
  t405 = extract<63:56>(v7489)
  t406 = extract<55:48>(v7489)
  t407 = extract<47:40>(v7489)
  t408 = extract<39:32>(v7489)
  t409 = extract<31:24>(v7489)
  t410 = extract<23:16>(v7489)
  t411 = extract<15:8>(v7489)
  t412 = extract<63:56>(v7447)
  t413 = extract<55:48>(v7447)
  t414 = extract<47:40>(v7447)
  t415 = extract<39:32>(v7447)
  t416 = extract<31:24>(v7447)
  t417 = extract<23:16>(v7447)
  t418 = extract<15:8>(v7447)
  t419 = extract<63:56>(v7481)
  t420 = extract<55:48>(v7481)
  t421 = extract<47:40>(v7481)
  t422 = extract<39:32>(v7481)
  t423 = extract<31:24>(v7481)
  t424 = extract<23:16>(v7481)
  t425 = extract<15:8>(v7481)
  t426 = (v7475 & v7624)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18001f6fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c59abd: mov rbp, rsp
    rbp = v2770;

    // 0x180c59ac7: mov r13, r12
    r13 = v2673;

    // 0x180c59aca: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c59ad5: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c59ae1: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c59aea: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180c59af2: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180c59b01: mov rsi, r15
    rsi = v2837;

    // 0x180c59b04: sub rsi, r8
    rsi = t1;

    // 0x180c59b37: mov r9, rax
    r9 = v2907;

    // 0x180c59b5f: mov rax, rdx
    rax = v2835;

    // 0x180c59b6a: mov rcx, rdi
    rcx = v2960;

    // 0x180c59b6d: or rcx, r9
    rcx = v2909;

    // 0x180c59b70: mov r12, r9
    r12 = v2909;

    // 0x180c59b7b: mov r14, qword ptr [r13 + 0x50]
    r14 = v2234;

    // 0x180c59b7f: mov rdx, qword ptr [r13 + 0x78]
    rdx = v2048;

    // 0x180c59b87: mov rdx, qword ptr [r13 + 0x80]
    rdx = v2049;

    // 0x180c59b95: mov rbx, qword ptr [r13 + 0xa0]
    rbx = v2055;

    // 0x180c59b9c: mov rdx, qword ptr [r13 + 0xb8]
    rdx = v2054;

    // 0x180c59ba7: mov rdx, qword ptr [r13 + 0xc0]
    rdx = v2398;

    // 0x180c59bb5: mov rdi, qword ptr [r13 + 0xc8]
    rdi = v2051;

    // 0x180c59bc3: mov rdi, qword ptr [r13 + 0x120]
    rdi = v2058;

    // 0x180c59bd1: mov rdx, qword ptr [r13 + 0x138]
    rdx = v2053;

    // 0x180c59bdf: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2411;

    // 0x180c59bed: mov rdx, qword ptr [r13 + 0x178]
    rdx = v2057;

    // 0x180c59c06: mov r8, rsi
    r8 = v3120;

    // 0x180c59c21: or rsi, r9
    rsi = v3135;

    // 0x180c59c41: mov rdi, r15
    rdi = v2837;

    // 0x180c59c76: mov r8, r15
    r8 = v2837;

    // 0x180c59c7c: mov rdi, r8
    rdi = v3261;

    // 0x180c59c96: add rdx, r10
    rdx = v3293;

    // 0x180c59ce8: mov r9, qword ptr [rbp - 8]
    r9 = v2928;

    // 0x180c59cec: imul rdx, r9
    rdx = v3378;

    // 0x180c59d03: mov r11, rdx
    r11 = v3392;

    // 0x180c59d13: mov r10, r15
    r10 = v2837;

    // 0x180c59d1d: sub r10, rbx
    r10 = t2;

    // 0x180c59d54: sub rsi, rdi
    rsi = v3508;

    // 0x180c59d6e: add r11, rdi
    r11 = v3545;

    // 0x180c59d75: add r11, r10
    r11 = v3553;

    // 0x180c59d89: mov r12, rax
    r12 = v2958;

    // 0x180c59d8c: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3094;

    // 0x180c59d93: mov rdi, r11
    rdi = v3595;

    // 0x180c59db7: add rdx, r10
    rdx = v3619;

    // 0x180c59ddb: imul rsi, r9
    rsi = v3669;

    // 0x180c59de9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3107;

    // 0x180c59ded: sub r15, rdx
    r15 = t3;

    // 0x180c59df0: mov rsi, rcx
    rsi = v2975;

    // 0x180c59e08: sub r15, rdi
    r15 = t4;

    // 0x180c59e15: add rsi, r15
    rsi = t5;

    // 0x180c59e1c: add rdi, rdx
    rdi = t6;

    // 0x180c59e1f: add rdi, rsi
    rdi = v3766;

    // 0x180c59e33: mov r15, qword ptr [rbp - 0x30]
    r15 = v3029;

    // 0x180c59e37: mov r8, r15
    r8 = v3795;

    // 0x180c59e3a: xor r8, rax
    r8 = t7;

    // 0x180c59e3d: imul r8, rax
    r8 = t8;

    // 0x180c59e41: mov rcx, r8
    rcx = v3806;

    // 0x180c59e44: shr rcx, 0x3c
    rcx = t9;

    // 0x180c59e48: mov rdi, r8
    rdi = v3806;

    // 0x180c59e4b: shr rdi, 0x20
    rdi = t10;

    // 0x180c59e4f: shr rdi, cl
    rdi = t11;

    // 0x180c59e5c: mov rbx, r15
    rbx = v3795;

    // 0x180c59e5f: xor rbx, r10
    rbx = t12;

    // 0x180c59e62: imul rbx, r10
    rbx = t13;

    // 0x180c59e66: mov rcx, rbx
    rcx = v3846;

    // 0x180c59e69: shr rcx, 0x3c
    rcx = t14;

    // 0x180c59e6d: mov rsi, rbx
    rsi = v3846;

    // 0x180c59e70: shr rsi, 0x20
    rsi = t15;

    // 0x180c59e74: shr rsi, cl
    rsi = t16;

    // 0x180c59e77: xor rdi, r8
    rdi = t17;

    // 0x180c59e7a: imul rdi, rax
    rdi = t18;

    // 0x180c59e7e: xor rsi, rbx
    rsi = t19;

    // 0x180c59e81: imul rsi, r10
    rsi = t20;

    // 0x180c59e85: xor rdi, rsi
    rdi = t21;

    // 0x180c59e92: add rax, rdi
    rax = t22;

    // 0x180c59e9f: mov r8, r15
    r8 = v3795;

    // 0x180c59ea2: xor r8, rdi
    r8 = t23;

    // 0x180c59ea5: imul r8, rdi
    r8 = t24;

    // 0x180c59ea9: mov rcx, r8
    rcx = v3925;

    // 0x180c59eac: shr rcx, 0x3c
    rcx = t25;

    // 0x180c59eb0: mov r10, r8
    r10 = v3925;

    // 0x180c59eb3: shr r10, 0x20
    r10 = t26;

    // 0x180c59eb7: shr r10, cl
    r10 = t27;

    // 0x180c59eba: xor r10, r8
    r10 = t28;

    // 0x180c59ebd: imul r10, rdi
    r10 = t29;

    // 0x180c59ec1: xor r10, rsi
    r10 = t30;

    // 0x180c59ece: xor r8, r10
    r8 = t31;

    // 0x180c59edb: mov r10, r15
    r10 = v3795;

    // 0x180c59ede: xor r10, rdi
    r10 = t32;

    // 0x180c59ee1: imul r10, rdi
    r10 = t33;

    // 0x180c59ee5: mov rcx, r10
    rcx = v3992;

    // 0x180c59ee8: shr rcx, 0x3c
    rcx = t34;

    // 0x180c59eec: mov rbx, r10
    rbx = v3992;

    // 0x180c59eef: shr rbx, 0x20
    rbx = t35;

    // 0x180c59ef3: shr rbx, cl
    rbx = t36;

    // 0x180c59ef6: xor rbx, r10
    rbx = t37;

    // 0x180c59ef9: imul rbx, rdi
    rbx = t38;

    // 0x180c59efd: xor rbx, rsi
    rbx = t39;

    // 0x180c59f0a: xor rcx, rbx
    rcx = t40;

    // 0x180c59f0f: or rcx, r8
    rcx = t41;

    // 0x180c59f12: sete dil
    rdi = t42;

    // 0x180c59f20: mov r10, r15
    r10 = v3795;

    // 0x180c59f23: xor r10, r8
    r10 = t43;

    // 0x180c59f26: imul r10, r8
    r10 = t44;

    // 0x180c59f2a: mov rcx, r10
    rcx = v4075;

    // 0x180c59f2d: shr rcx, 0x3c
    rcx = t45;

    // 0x180c59f31: mov rbx, r10
    rbx = v4075;

    // 0x180c59f34: shr rbx, 0x20
    rbx = t46;

    // 0x180c59f38: shr rbx, cl
    rbx = t47;

    // 0x180c59f3b: xor rbx, r10
    rbx = t48;

    // 0x180c59f3e: imul rbx, r8
    rbx = t49;

    // 0x180c59f42: xor rbx, rsi
    rbx = t50;

    // 0x180c59f57: sete cl
    rcx = t51;

    // 0x180c59f5a: and ecx, edi
    rcx = t52;

    // 0x180c59f5c: mov rdx, rcx
    rdx = v4137;

    // 0x180c59f70: mov rdi, r11
    rdi = v3595;

    // 0x180c59f73: xor rdi, rsi
    rdi = v4157;

    // 0x180c59f7a: mov rcx, rdi
    rcx = v4168;

    // 0x180c59f81: mov r10, rdi
    r10 = v4168;

    // 0x180c59f88: shr r10, cl
    r10 = v4183;

    // 0x180c59f95: mov rbx, r11
    rbx = v3595;

    // 0x180c59f98: xor rbx, r8
    rbx = v4197;

    // 0x180c59f9f: mov rcx, rbx
    rcx = v4208;

    // 0x180c59fa6: mov r14, rbx
    r14 = v4208;

    // 0x180c59fd8: mov r8, r11
    r8 = v3595;

    // 0x180c59fdb: xor r8, rdi
    r8 = v4275;

    // 0x180c59fe2: mov rcx, r8
    rcx = v4286;

    // 0x180c59fe9: mov rbx, r8
    rbx = v4286;

    // 0x180c5a00a: imul rax, rdx
    rax = t53;

    // 0x180c5a011: mov r15, qword ptr [rbp - 8]
    r15 = v2928;

    // 0x180c5a026: sub r14, rax
    r14 = t54;

    // 0x180c5a029: imul r14, rdx
    r14 = v4370;

    // 0x180c5a03d: mov rdi, r11
    rdi = v3595;

    // 0x180c5a040: xor rdi, rsi
    rdi = v4391;

    // 0x180c5a047: mov rcx, rdi
    rcx = v4402;

    // 0x180c5a04e: mov r8, rdi
    r8 = v4402;

    // 0x180c5a062: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3331;

    // 0x180c5a069: mov r9, qword ptr [rbp - 0x28]
    r9 = v3301;

    // 0x180c5a078: mov rsi, r15
    rsi = v4348;

    // 0x180c5a09c: mov r8, rdx
    r8 = v4491;

    // 0x180c5a0b0: mov rsi, r11
    rsi = v3595;

    // 0x180c5a0b3: xor rsi, rdx
    rsi = v4511;

    // 0x180c5a0ba: mov rcx, rsi
    rcx = v4522;

    // 0x180c5a0c5: mov rdi, rsi
    rdi = v4522;

    // 0x180c5a0e0: add r14, rax
    r14 = t55;

    // 0x180c5a0e3: mov rax, rdi
    rax = v4573;

    // 0x180c5a0e6: sub rax, r14
    rax = t56;

    // 0x180c5a0f3: add r15, rax
    r15 = t57;

    // 0x180c5a100: mov rsi, r11
    rsi = v3595;

    // 0x180c5a103: xor rsi, rax
    rsi = v4619;

    // 0x180c5a10a: mov rcx, rsi
    rcx = v4630;

    // 0x180c5a111: mov rdx, rsi
    rdx = v4630;

    // 0x180c5a11f: add r15, r14
    r15 = v4591;

    // 0x180c5a133: mov r8, r11
    r8 = v3595;

    // 0x180c5a136: mov r14, r11
    r14 = v3595;

    // 0x180c5a139: xor r8, rsi
    r8 = v4682;

    // 0x180c5a140: mov rcx, r8
    rcx = v4695;

    // 0x180c5a147: mov rax, r8
    rax = v4695;

    // 0x180c5a165: mov r8, r11
    r8 = v3595;

    // 0x180c5a168: xor r8, rsi
    r8 = v4742;

    // 0x180c5a16f: mov rcx, r8
    rcx = v4753;

    // 0x180c5a176: mov r9, r8
    r9 = v4753;

    // 0x180c5a1a4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2909;

    // 0x180c5a1be: sub r8, r15
    r8 = t58;

    // 0x180c5a1cc: mov r9, r8
    r9 = v4863;

    // 0x180c5a1e2: mov r8, r11
    r8 = v3595;

    // 0x180c5a1e5: xor r8, rsi
    r8 = v4885;

    // 0x180c5a1ec: mov rcx, r8
    rcx = v4896;

    // 0x180c5a1f3: mov r10, r8
    r10 = v4896;

    // 0x180c5a222: mov rdi, rsi
    rdi = v4959;

    // 0x180c5a233: mov rsi, r11
    rsi = v3595;

    // 0x180c5a236: xor rsi, rdx
    rsi = v4979;

    // 0x180c5a23d: mov rcx, rsi
    rcx = v4990;

    // 0x180c5a244: mov r8, rsi
    r8 = v4990;

    // 0x180c5a25f: mov rax, r8
    rax = v5030;

    // 0x180c5a262: sub rax, r15
    rax = t59;

    // 0x180c5a265: sub rax, r9
    rax = v5050;

    // 0x180c5a279: add r10, rax
    r10 = t60;

    // 0x180c5a286: mov r8, r11
    r8 = v3595;

    // 0x180c5a289: xor r8, rsi
    r8 = v5087;

    // 0x180c5a290: mov rcx, r8
    rcx = v5098;

    // 0x180c5a297: mov rdx, r8
    rdx = v5098;

    // 0x180c5a2ab: mov rax, r11
    rax = v3595;

    // 0x180c5a2ae: xor rax, rbx
    rax = v5127;

    // 0x180c5a2b5: mov rcx, rax
    rcx = v5138;

    // 0x180c5a2bc: mov r13, rax
    r13 = v5138;

    // 0x180c5a2ee: mov rdx, r11
    rdx = v3595;

    // 0x180c5a2f1: xor rdx, rax
    rdx = v5205;

    // 0x180c5a2f8: mov rcx, rdx
    rcx = v5216;

    // 0x180c5a2ff: mov rsi, rdx
    rsi = v5216;

    // 0x180c5a324: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3475;

    // 0x180c5a331: add rdx, r15
    rdx = v4663;

    // 0x180c5a33e: sub rsi, rdx
    rsi = t61;

    // 0x180c5a35c: mov rax, r11
    rax = v3595;

    // 0x180c5a35f: xor rax, r12
    rax = v5333;

    // 0x180c5a366: mov rcx, rax
    rcx = v5344;

    // 0x180c5a36d: mov r8, rax
    r8 = v5344;

    // 0x180c5a381: mov r11, qword ptr [rbp - 0x68]
    r11 = v3631;

    // 0x180c5a385: mov r9, qword ptr [rbp - 0x60]
    r9 = v3565;

    // 0x180c5a3b1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3689;

    // 0x180c5a3bc: mov rax, qword ptr [rbp - 0x48]
    rax = v3720;

    // 0x180c5a3c0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3107;

    // 0x180c5a3c4: mov rax, qword ptr [rax + rcx]
    rax = v3242;

    // 0x180c5a3d6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3774;

    // 0x180c5a3ee: mov r9, rcx
    r9 = v5471;

    // 0x180c5a3fb: xor r14, rax
    r14 = v5480;

    // 0x180c5a402: mov rcx, r14
    rcx = v5489;

    // 0x180c5a409: mov rdi, r14
    rdi = v5489;

    // 0x180c5a421: mov rax, rdi
    rax = v5529;

    // 0x180c5a424: sub rax, r15
    rax = t62;

    // 0x180c5a427: sub rax, qword ptr [rbp - 0xc8]
    rax = v5549;

    // 0x180c5a42e: sub rax, r10
    rax = v5557;

    // 0x180c5a431: sub rax, rsi
    rax = v5565;

    // 0x180c5a43e: add rcx, rax
    rcx = t63;

    // 0x180c5a441: add rdx, qword ptr [rbp - 0xc0]
    rdx = t64;

    // 0x180c5a448: add rdx, rsi
    rdx = v5591;

    // 0x180c5a455: add rax, rdx
    rax = t65;

    // 0x180c5a460: add rax, rcx
    rax = v5609;

    // 0x180c5a463: mov rdi, rax
    rdi = v5632;

    // 0x180c5a46a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2820;

    // 0x180c5a46e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3029;

    // 0x180c5a472: sub rsi, rcx
    rsi = t66;

    // 0x180c5a475: mov r10, qword ptr [rbp - 0x98]
    r10 = v4137;

    // 0x180c5a47c: mov rax, r10
    rax = v5665;

    // 0x180c5a47f: imul rax, rsi
    rax = t67;

    // 0x180c5a483: add rcx, rax
    rcx = t68;

    // 0x180c5a486: sub r11, rcx
    r11 = t69;

    // 0x180c5a489: mov rdx, rcx
    rdx = v5673;

    // 0x180c5a48c: imul r11, qword ptr [rbp - 0x18]
    r11 = v5681;

    // 0x180c5a491: add rax, r11
    rax = t70;

    // 0x180c5a494: sub rsi, rax
    rsi = t71;

    // 0x180c5a497: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3068;

    // 0x180c5a49e: sub rcx, rdx
    rcx = t72;

    // 0x180c5a4a1: lea rax, [rdx + r11]
    rax = t73;

    // 0x180c5a4a5: sub rcx, r11
    rcx = t74;

    // 0x180c5a4a8: mov r14, qword ptr [rbp - 0x90]
    r14 = v4491;

    // 0x180c5a4af: mov rdx, r14
    rdx = v5731;

    // 0x180c5a4b6: add rax, rdx
    rax = v5721;

    // 0x180c5a4b9: sub rcx, rdx
    rcx = v5723;

    // 0x180c5a4bc: sub rsi, rdx
    rsi = v5703;

    // 0x180c5a4bf: mov rdx, rcx
    rdx = v5747;

    // 0x180c5a4c7: add rax, rdx
    rax = v5739;

    // 0x180c5a4ca: sub rsi, rdx
    rsi = v5755;

    // 0x180c5a4cd: sub rcx, rdx
    rcx = v5747;

    // 0x180c5a4d0: mov rdx, rsi
    rdx = v5777;

    // 0x180c5a4d8: add rax, rdx
    rax = v5769;

    // 0x180c5a4db: sub rcx, rdx
    rcx = v5785;

    // 0x180c5a4de: sub rsi, rdx
    rsi = v5777;

    // 0x180c5a4e6: add rax, rcx
    rax = v5799;

    // 0x180c5a4e9: mov rdx, rsi
    rdx = v5815;

    // 0x180c5a4ec: sub rdx, rcx
    rdx = v5835;

    // 0x180c5a4f3: add rdx, rax
    rdx = v5827;

    // 0x180c5a4f6: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x180c5a50b: mov rax, qword ptr [rbp - 0xd0]
    rax = v3593;

    // 0x180c5a55f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2960;

    // 0x180c5a563: or rdi, rdx
    rdi = v5967;

    // 0x180c5a56a: mov rax, qword ptr [rbp - 0x88]
    rax = v2877;

    // 0x180c5a571: or rax, rdx
    rax = v5994;

    // 0x180c5a574: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3042;

    // 0x180c5a57b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2833;

    // 0x180c5a57f: sub rdx, r13
    rdx = t75;

    // 0x180c5a582: sub rdx, r9
    rdx = t76;

    // 0x180c5a58f: add rsi, rdx
    rsi = t77;

    // 0x180c5a595: mov r15, r14
    r15 = v5731;

    // 0x180c5a59b: mov r12, qword ptr [rbp - 0x80]
    r12 = v3001;

    // 0x180c5a59f: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3081;

    // 0x180c5a5a6: sub r12, r14
    r12 = t78;

    // 0x180c5a5bd: lea r11, [rdi + r14]
    r11 = v6051;

    // 0x180c5a5c1: sub r13, r11
    r13 = t79;

    // 0x180c5a5c4: add r13, rbx
    r13 = t80;

    // 0x180c5a5ca: mov rcx, qword ptr [rbp - 8]
    rcx = v4959;

    // 0x180c5a5ce: or rax, rcx
    rax = v5996;

    // 0x180c5a5d1: mov rdx, rax
    rdx = v6111;

    // 0x180c5a5d4: imul rax, rsi
    rax = v6025;

    // 0x180c5a5d8: sub rbx, rax
    rbx = t81;

    // 0x180c5a5df: sub rsi, rax
    rsi = t82;

    // 0x180c5a5e6: add rax, r8
    rax = t83;

    // 0x180c5a5f0: sub r8, r14
    r8 = t84;

    // 0x180c5a5f3: sub r8, rdi
    r8 = v6181;

    // 0x180c5a5f6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4850;

    // 0x180c5a5fe: add rdi, r8
    rdi = v6199;

    // 0x180c5a601: mov rax, r12
    rax = v6053;

    // 0x180c5a604: sub rax, rdi
    rax = v6211;

    // 0x180c5a607: lea rsi, [r11 + r8]
    rsi = v6083;

    // 0x180c5a60b: sub r13, r8
    r13 = v6093;

    // 0x180c5a60e: mov rdi, rax
    rdi = v6213;

    // 0x180c5a615: mov r12, rcx
    r12 = v6109;

    // 0x180c5a618: sub r13, rdi
    r13 = v6223;

    // 0x180c5a625: add r8, r13
    r8 = t85;

    // 0x180c5a628: add rsi, rdi
    rsi = v6221;

    // 0x180c5a62b: sub rax, rdi
    rax = v6213;

    // 0x180c5a633: add rsi, r8
    rsi = v6257;

    // 0x180c5a636: sub rax, r8
    rax = v6265;

    // 0x180c5a639: mov r14, qword ptr [rbp - 0x50]
    r14 = v5478;

    // 0x180c5a641: add rax, rsi
    rax = v6277;

    // 0x180c5a644: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2792;

    // 0x180c5a64c: mov r9, qword ptr [rbp - 0x100]
    r9 = v3014;

    // 0x180c5a653: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5429;

    // 0x180c5a657: sub r9, rcx
    r9 = v6320;

    // 0x180c5a65a: mov rsi, r9
    rsi = v6324;

    // 0x180c5a65d: imul rsi, r10
    rsi = t86;

    // 0x180c5a661: add rcx, rsi
    rcx = v6334;

    // 0x180c5a664: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3331;

    // 0x180c5a66b: sub r13, rcx
    r13 = t87;

    // 0x180c5a66e: mov r11, rcx
    r11 = v6338;

    // 0x180c5a671: imul r13, qword ptr [rbp - 0x18]
    r13 = v6348;

    // 0x180c5a676: add rsi, r13
    rsi = t88;

    // 0x180c5a679: sub r9, rsi
    r9 = t89;

    // 0x180c5a67c: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3042;

    // 0x180c5a683: mov rax, qword ptr [rbp - 0xf0]
    rax = v3027;

    // 0x180c5a68a: sub rax, r8
    rax = t90;

    // 0x180c5a68d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5903;

    // 0x180c5a691: sub rax, rcx
    rax = t91;

    // 0x180c5a69e: add rsi, rax
    rsi = t92;

    // 0x180c5a6a5: sub r8, r11
    r8 = t93;

    // 0x180c5a6a8: mov r10, qword ptr [rbp - 0x70]
    r10 = v5923;

    // 0x180c5a6ac: add r8, r10
    r8 = t94;

    // 0x180c5a6b2: mov rcx, r9
    rcx = v6370;

    // 0x180c5a6b9: imul rdx, rsi
    rdx = v6402;

    // 0x180c5a6bd: sub r10, rdx
    r10 = t95;

    // 0x180c5a6c0: sub rsi, rdx
    rsi = t96;

    // 0x180c5a6c3: add rdx, rdi
    rdx = t97;

    // 0x180c5a6c6: sub rdi, r11
    rdi = t98;

    // 0x180c5a6c9: add r11, r13
    r11 = t99;

    // 0x180c5a6cc: sub rdi, r13
    rdi = t100;

    // 0x180c5a6cf: sub rdi, rcx
    rdi = v6488;

    // 0x180c5a6dc: add rdi, rax
    rdi = t101;

    // 0x180c5a6e7: add r11, rax
    r11 = v6480;

    // 0x180c5a6ea: sub r9, rax
    r9 = v6370;

    // 0x180c5a6ed: sub r8, r13
    r8 = t102;

    // 0x180c5a6f0: sub r8, rcx
    r8 = v6536;

    // 0x180c5a6f3: sub r8, rdi
    r8 = v6544;

    // 0x180c5a6f6: mov rax, r9
    rax = v6528;

    // 0x180c5a6fd: sub r8, rax
    r8 = v6552;

    // 0x180c5a70a: add rcx, r8
    rcx = t103;

    // 0x180c5a70d: add r11, rax
    r11 = v6520;

    // 0x180c5a710: sub r9, rax
    r9 = v6528;

    // 0x180c5a713: mov r13, qword ptr [rbp - 0x10]
    r13 = v5307;

    // 0x180c5a71b: add r11, rcx
    r11 = v6584;

    // 0x180c5a71e: sub r9, rcx
    r9 = v6592;

    // 0x180c5a725: add r9, r11
    r9 = v6606;

    // 0x180c5a728: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2792;

    // 0x180c5a73d: add rax, r10
    rax = t104;

    // 0x180c5a744: sub rsi, rax
    rsi = v6456;

    // 0x180c5a747: add rdx, rax
    rdx = v6464;

    // 0x180c5a754: add rdx, rax
    rdx = t105;

    // 0x180c5a75b: mov r15, r14
    r15 = v6293;

    // 0x180c5a75e: add rdx, rsi
    rdx = v6679;

    // 0x180c5a772: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4137;

    // 0x180c5a779: imul rax, rdx
    rax = t106;

    // 0x180c5a787: imul rcx, rdx
    rcx = t107;

    // 0x180c5a78b: mov r11, qword ptr [rbp - 0x110]
    r11 = v3055;

    // 0x180c5a792: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3068;

    // 0x180c5a799: sub r11, rsi
    r11 = t108;

    // 0x180c5a79c: imul rdx, r11
    rdx = t109;

    // 0x180c5a7a0: add rsi, rdx
    rsi = t110;

    // 0x180c5a7a3: mov r14, qword ptr [rbp - 0x60]
    r14 = v5446;

    // 0x180c5a7a7: sub r14, rsi
    r14 = t111;

    // 0x180c5a7aa: mov r8, qword ptr [rbp - 0x18]
    r8 = v4350;

    // 0x180c5a7ae: imul r14, r8
    r14 = v6752;

    // 0x180c5a7b2: add rdx, r14
    rdx = t112;

    // 0x180c5a7b5: sub r11, rdx
    r11 = t113;

    // 0x180c5a7b8: mov r9, qword ptr [rbp - 0x118]
    r9 = v2807;

    // 0x180c5a7bf: sub r9, rsi
    r9 = t114;

    // 0x180c5a7c2: lea rdi, [rsi + r14]
    rdi = t115;

    // 0x180c5a7c6: sub r9, r14
    r9 = t116;

    // 0x180c5a7d3: add rdx, rcx
    rdx = t117;

    // 0x180c5a7d6: imul rdx, r8
    rdx = v6804;

    // 0x180c5a7de: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5976;

    // 0x180c5a7e2: or rsi, r13
    rsi = v6600;

    // 0x180c5a7e5: or rsi, rbx
    rsi = v6197;

    // 0x180c5a7e8: mov r8, qword ptr [rbp - 0x90]
    r8 = v4491;

    // 0x180c5a7ef: or rsi, r8
    rsi = v6843;

    // 0x180c5a7f6: sub rcx, rdx
    rcx = t118;

    // 0x180c5a803: add rsi, rcx
    rsi = t119;

    // 0x180c5a80e: add rdi, r8
    rdi = v6792;

    // 0x180c5a811: sub r9, r8
    r9 = v6794;

    // 0x180c5a814: sub r11, r8
    r11 = v6774;

    // 0x180c5a817: mov r8, r9
    r8 = v6897;

    // 0x180c5a81e: mov r10, rbx
    r10 = v6197;

    // 0x180c5a821: add rdi, r8
    rdi = v6889;

    // 0x180c5a824: sub r11, r8
    r11 = v6905;

    // 0x180c5a827: sub r9, r8
    r9 = v6897;

    // 0x180c5a82a: mov r8, r11
    r8 = v6929;

    // 0x180c5a82d: mov r14, qword ptr [rbp - 8]
    r14 = v4959;

    // 0x180c5a835: add rdi, r8
    rdi = v6921;

    // 0x180c5a838: sub r9, r8
    r9 = v6937;

    // 0x180c5a83b: sub r11, r8
    r11 = v6929;

    // 0x180c5a842: add rdi, r9
    rdi = v6953;

    // 0x180c5a845: sub r11, r9
    r11 = v6969;

    // 0x180c5a84c: add r11, rdi
    r11 = v6981;

    // 0x180c5a84f: mov r12, qword ptr [rbp - 0x40]
    r12 = v2792;

    // 0x180c5a865: add rdi, qword ptr [rbp - 0x78]
    rdi = t120;

    // 0x180c5a86d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6143;

    // 0x180c5a871: sub rdx, rdi
    rdx = v7036;

    // 0x180c5a874: mov r8, qword ptr [rbp - 0x88]
    r8 = v6162;

    // 0x180c5a87b: add r8, rdi
    r8 = v7046;

    // 0x180c5a882: add r8, rdx
    r8 = v7048;

    // 0x180c5a88d: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3094;

    // 0x180c5a894: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5943;

    // 0x180c5a8a8: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4573;

    // 0x180c5a8af: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5030;

    // 0x180c5a8c6: sub rcx, rsi
    rcx = v6863;

    // 0x180c5a8d3: add rdi, rcx
    rdi = t121;

    // 0x180c5a8de: sub rcx, rdi
    rcx = v7123;

    // 0x180c5a8eb: add r9, rcx
    r9 = t122;

    // 0x180c5a8f2: mov r10, r14
    r10 = v6947;

    // 0x180c5a8f5: or r10, r15
    r10 = v6691;

    // 0x180c5a8f8: or r10, qword ptr [rbp - 0x20]
    r10 = v6845;

    // 0x180c5a90d: add r8, r10
    r8 = v7193;

    // 0x180c5a918: mov r10, rbx
    r10 = v7101;

    // 0x180c5a91b: mov r8, qword ptr [rbp - 0x38]
    r8 = v5529;

    // 0x180c5a922: sub r8, r11
    r8 = v7224;

    // 0x180c5a925: mov rbx, r8
    rbx = v7232;

    // 0x180c5a93c: add r10, r11
    r10 = v7252;

    // 0x180c5a93f: mov r11, r10
    r11 = v7260;

    // 0x180c5a953: add r10, r8
    r10 = v7272;

    // 0x180c5a95e: sub rcx, r9
    rcx = v7149;

    // 0x180c5a96b: add r8, rcx
    r8 = t123;

    // 0x180c5a972: sub rcx, r8
    rcx = v7303;

    // 0x180c5a97f: add r10, rcx
    r10 = t124;

    // 0x180c5a986: add rax, qword ptr [rbp - 0x108]
    rax = t125;

    // 0x180c5a98d: add rax, qword ptr [rbp - 0x18]
    rax = t126;

    // 0x180c5a991: add rax, rsi
    rax = v7355;

    // 0x180c5a994: add rax, rdi
    rax = v7363;

    // 0x180c5a997: add rax, r9
    rax = v7371;

    // 0x180c5a99a: add rax, r8
    rax = v7379;

    // 0x180c5a99d: add rax, r10
    rax = v7387;

    // 0x180c5a9aa: add rcx, rax
    rcx = t127;

    // 0x180c5a9ad: add rcx, qword ptr [rbp - 0x68]
    rcx = t128;

    // 0x180c5a9b8: pop rbp
    rbp = v2057;

    // 0x1803f3551: mov rsp, r12
    rsp = v7009;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5849;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6299;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6626;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6693;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7001;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7060;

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
    rax = v7201;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7463;

    // 0x18014a178: mov rax, rcx
    rax = v7461;

    // 0x18014a185: mov rsi, rcx
    rsi = v7461;

    // 0x18014a188: imul rsi, r11
    rsi = t129;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7569;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t130;

    // 0x18014a193: mov rcx, rsi
    rcx = v7569;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t131;

    // 0x18014a19a: shr rdx, cl
    rdx = t132;

    // 0x18014a19d: xor rdx, rsi
    rdx = t133;

    // 0x18014a1a0: imul rdx, r11
    rdx = t134;

    // 0x18014a1a4: xor rdx, rax
    rdx = t135;

    // 0x18014a1b1: imul rax, rdx
    rax = t136;

    // 0x18014a1bf: xor rcx, rax
    rcx = t137;

    // 0x18014a1d1: imul rdx, rax
    rdx = t138;

    // 0x18014a1df: xor rsi, rdx
    rsi = t139;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7624;

    // 0x18014a1ea: mov rax, r11
    rax = v7654;

    // 0x18014a1ed: mul r10
    rax = t140;
    rdx = t141;

    // 0x18014a1f0: div r8
    rax = t142;
    rdx = t143;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t144;
    *(uint8_t*)0x7fff001fee4e = t145;
    *(uint8_t*)0x7fff001fee4d = t146;
    *(uint8_t*)0x7fff001fee4c = t147;
    *(uint8_t*)0x7fff001fee4b = t148;
    *(uint8_t*)0x7fff001fee4a = t149;
    *(uint8_t*)0x7fff001fee49 = t150;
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
    *(uint8_t*)0x7fff001fee7f = t151;
    *(uint8_t*)0x7fff001fee7e = t152;
    *(uint8_t*)0x7fff001fee7d = t153;
    *(uint8_t*)0x7fff001fee7c = t154;
    *(uint8_t*)0x7fff001fee7b = t155;
    *(uint8_t*)0x7fff001fee7a = t156;
    *(uint8_t*)0x7fff001fee79 = t157;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t158;
    *(uint8_t*)0x7fff001fee26 = t159;
    *(uint8_t*)0x7fff001fee25 = t160;
    *(uint8_t*)0x7fff001fee24 = t161;
    *(uint8_t*)0x7fff001fee23 = t162;
    *(uint8_t*)0x7fff001fee22 = t163;
    *(uint8_t*)0x7fff001fee21 = t164;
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
    *(uint8_t*)0x7fff001feebf = t165;
    *(uint8_t*)0x7fff001feebe = t166;
    *(uint8_t*)0x7fff001feebd = t167;
    *(uint8_t*)0x7fff001feebc = t168;
    *(uint8_t*)0x7fff001feebb = t169;
    *(uint8_t*)0x7fff001feeba = t170;
    *(uint8_t*)0x7fff001feeb9 = t171;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t172;
    *(uint8_t*)0x7fff001feec6 = t173;
    *(uint8_t*)0x7fff001feec5 = t174;
    *(uint8_t*)0x7fff001feec4 = t175;
    *(uint8_t*)0x7fff001feec3 = t176;
    *(uint8_t*)0x7fff001feec2 = t177;
    *(uint8_t*)0x7fff001feec1 = t178;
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
    *(uint8_t*)0x7fff001feee7 = t179;
    *(uint8_t*)0x7fff001feee6 = t180;
    *(uint8_t*)0x7fff001feee5 = t181;
    *(uint8_t*)0x7fff001feee4 = t182;
    *(uint8_t*)0x7fff001feee3 = t183;
    *(uint8_t*)0x7fff001feee2 = t184;
    *(uint8_t*)0x7fff001feee1 = t185;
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
    *(uint8_t*)0x7fff001feeff = t186;
    *(uint8_t*)0x7fff001feefe = t187;
    *(uint8_t*)0x7fff001feefd = t188;
    *(uint8_t*)0x7fff001feefc = t189;
    *(uint8_t*)0x7fff001feefb = t190;
    *(uint8_t*)0x7fff001feefa = t191;
    *(uint8_t*)0x7fff001feef9 = t192;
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
    *(uint8_t*)0x7fff001fef0f = t193;
    *(uint8_t*)0x7fff001fef0e = t194;
    *(uint8_t*)0x7fff001fef0d = t195;
    *(uint8_t*)0x7fff001fef0c = t196;
    *(uint8_t*)0x7fff001fef0b = t197;
    *(uint8_t*)0x7fff001fef0a = t198;
    *(uint8_t*)0x7fff001fef09 = t199;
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
    *(uint8_t*)0x7fff001fef37 = t200;
    *(uint8_t*)0x7fff001fef36 = t201;
    *(uint8_t*)0x7fff001fef35 = t202;
    *(uint8_t*)0x7fff001fef34 = t203;
    *(uint8_t*)0x7fff001fef33 = t204;
    *(uint8_t*)0x7fff001fef32 = t205;
    *(uint8_t*)0x7fff001fef31 = t206;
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
    *(uint8_t*)0x7fff001fef67 = t207;
    *(uint8_t*)0x7fff001fef66 = t208;
    *(uint8_t*)0x7fff001fef65 = t209;
    *(uint8_t*)0x7fff001fef64 = t210;
    *(uint8_t*)0x7fff001fef63 = t211;
    *(uint8_t*)0x7fff001fef62 = t212;
    *(uint8_t*)0x7fff001fef61 = t213;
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
    *(uint8_t*)0x7fff001fef7f = t214;
    *(uint8_t*)0x7fff001fef7e = t215;
    *(uint8_t*)0x7fff001fef7d = t216;
    *(uint8_t*)0x7fff001fef7c = t217;
    *(uint8_t*)0x7fff001fef7b = t218;
    *(uint8_t*)0x7fff001fef7a = t219;
    *(uint8_t*)0x7fff001fef79 = t220;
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
    *(uint8_t*)0x7fff001fefbf = t221;
    *(uint8_t*)0x7fff001fefbe = t222;
    *(uint8_t*)0x7fff001fefbd = t223;
    *(uint8_t*)0x7fff001fefbc = t224;
    *(uint8_t*)0x7fff001fefbb = t225;
    *(uint8_t*)0x7fff001fefba = t226;
    *(uint8_t*)0x7fff001fefb9 = t227;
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

    // 0x1803b0ad6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18001f70c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18001f71d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c59abc: push rbp
    *(uint8_t*)0x7fff001fee37 = t221;
    *(uint8_t*)0x7fff001fee36 = t222;
    *(uint8_t*)0x7fff001fee35 = t223;
    *(uint8_t*)0x7fff001fee34 = t224;
    *(uint8_t*)0x7fff001fee33 = t225;
    *(uint8_t*)0x7fff001fee32 = t226;
    *(uint8_t*)0x7fff001fee31 = t227;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c59ace: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x98;
    *(uint8_t*)0x7fff001fed76 = 0xf4;
    *(uint8_t*)0x7fff001fed75 = 0x29;
    *(uint8_t*)0x7fff001fed74 = 0xee;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xa5;
    *(uint8_t*)0x7fff001fed71 = 0x7a;
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x180c59ada: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t228;
    *(uint8_t*)0x7fff001fed1e = t229;
    *(uint8_t*)0x7fff001fed1d = t230;
    *(uint8_t*)0x7fff001fed1c = t231;
    *(uint8_t*)0x7fff001fed1b = t232;
    *(uint8_t*)0x7fff001fed1a = t233;
    *(uint8_t*)0x7fff001fed19 = t234;
    *(uint64_t*)0x7fff001fed18 = v2807;

    // 0x180c59ae6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t235;
    *(uint8_t*)0x7fff001fedc6 = t236;
    *(uint8_t*)0x7fff001fedc5 = t237;
    *(uint8_t*)0x7fff001fedc4 = t238;
    *(uint8_t*)0x7fff001fedc3 = t239;
    *(uint8_t*)0x7fff001fedc2 = t240;
    *(uint8_t*)0x7fff001fedc1 = t241;
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x180c59b07: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t242;
    *(uint8_t*)0x7fff001fedbe = t243;
    *(uint8_t*)0x7fff001fedbd = t244;
    *(uint8_t*)0x7fff001fedbc = t245;
    *(uint8_t*)0x7fff001fedbb = t246;
    *(uint8_t*)0x7fff001fedba = t247;
    *(uint8_t*)0x7fff001fedb9 = t248;
    *(uint64_t*)0x7fff001fedb8 = v2833;

    // 0x180c59b17: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfd2dfbf27651c1df;

    // 0x180c59b1e: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2877;

    // 0x180c59b31: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfd2dfbf27651c1e0;

    // 0x180c59b46: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2cf5c9f1cf8f26f6;

    // 0x180c59b4c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2928;

    // 0x180c59b5c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2cf5c9f1cf8f26f5;

    // 0x180c59b66: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2960;

    // 0x180c59b73: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2909;

    // 0x180c59b83: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t249;
    *(uint8_t*)0x7fff001fedb6 = t250;
    *(uint8_t*)0x7fff001fedb5 = t251;
    *(uint8_t*)0x7fff001fedb4 = t252;
    *(uint8_t*)0x7fff001fedb3 = t253;
    *(uint8_t*)0x7fff001fedb2 = t254;
    *(uint8_t*)0x7fff001fedb1 = t255;
    *(uint64_t*)0x7fff001fedb0 = v3001;

    // 0x180c59b8e: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t256;
    *(uint8_t*)0x7fff001fed36 = t257;
    *(uint8_t*)0x7fff001fed35 = t258;
    *(uint8_t*)0x7fff001fed34 = t259;
    *(uint8_t*)0x7fff001fed33 = t260;
    *(uint8_t*)0x7fff001fed32 = t261;
    *(uint8_t*)0x7fff001fed31 = t262;
    *(uint64_t*)0x7fff001fed30 = v3014;

    // 0x180c59ba3: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t263;
    *(uint8_t*)0x7fff001fee06 = t264;
    *(uint8_t*)0x7fff001fee05 = t265;
    *(uint8_t*)0x7fff001fee04 = t266;
    *(uint8_t*)0x7fff001fee03 = t267;
    *(uint8_t*)0x7fff001fee02 = t268;
    *(uint8_t*)0x7fff001fee01 = t269;
    *(uint64_t*)0x7fff001fee00 = v3029;

    // 0x180c59bae: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v3042;

    // 0x180c59bbc: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t270;
    *(uint8_t*)0x7fff001fed26 = t271;
    *(uint8_t*)0x7fff001fed25 = t272;
    *(uint8_t*)0x7fff001fed24 = t273;
    *(uint8_t*)0x7fff001fed23 = t274;
    *(uint8_t*)0x7fff001fed22 = t275;
    *(uint8_t*)0x7fff001fed21 = t276;
    *(uint64_t*)0x7fff001fed20 = v3055;

    // 0x180c59bca: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t277;
    *(uint8_t*)0x7fff001fed7e = t278;
    *(uint8_t*)0x7fff001fed7d = t279;
    *(uint8_t*)0x7fff001fed7c = t280;
    *(uint8_t*)0x7fff001fed7b = t281;
    *(uint8_t*)0x7fff001fed7a = t282;
    *(uint8_t*)0x7fff001fed79 = t283;
    *(uint64_t*)0x7fff001fed78 = v3068;

    // 0x180c59bd8: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t284;
    *(uint8_t*)0x7fff001fed3e = t285;
    *(uint8_t*)0x7fff001fed3d = t286;
    *(uint8_t*)0x7fff001fed3c = t287;
    *(uint8_t*)0x7fff001fed3b = t288;
    *(uint8_t*)0x7fff001fed3a = t289;
    *(uint8_t*)0x7fff001fed39 = t290;
    *(uint64_t*)0x7fff001fed38 = v3081;

    // 0x180c59be6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3094;

    // 0x180c59bf4: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t291;
    *(uint8_t*)0x7fff001fedfe = t292;
    *(uint8_t*)0x7fff001fedfd = t293;
    *(uint8_t*)0x7fff001fedfc = t294;
    *(uint8_t*)0x7fff001fedfb = t295;
    *(uint8_t*)0x7fff001fedfa = t296;
    *(uint8_t*)0x7fff001fedf9 = t297;
    *(uint64_t*)0x7fff001fedf8 = v3107;

    // 0x180c59c17: cmp r9, r8
    *(bytes<0>*)<sym> = v3135;

    // 0x180c59c4b: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xc;
    *(uint64_t*)0x18 = v3198;

    // 0x180c59c99: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3301;

    // 0x180c59cb7: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x8c;
    *(uint8_t*)0x7fff001fed8a = 0x97;
    *(uint8_t*)0x7fff001fed89 = 0x18;
    *(uint64_t*)0x7fff001fed88 = v3331;

    // 0x180c59d16: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t298;
    *(uint8_t*)0x7fff001fed46 = t299;
    *(uint8_t*)0x7fff001fed45 = t300;
    *(uint8_t*)0x7fff001fed44 = t301;
    *(uint8_t*)0x7fff001fed43 = t302;
    *(uint8_t*)0x7fff001fed42 = t303;
    *(uint8_t*)0x7fff001fed41 = t304;
    *(uint64_t*)0x7fff001fed40 = v3027;

    // 0x180c59d35: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xde91eb8d0da72f02;

    // 0x180c59d3c: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v3475;

    // 0x180c59d40: mov qword ptr [r10 + rbx], rsi
    *(uint8_t*)0x7 = 0x68;
    *(uint8_t*)0x6 = 0x71;
    *(uint8_t*)0x5 = 0x41;
    *(uint8_t*)0x4 = 0x28;
    *(uint8_t*)0x3 = 0x1e;
    *(uint8_t*)0x2 = 0xc;
    *(uint8_t*)0x1 = 0x57;
    *(uint64_t*)0x0 = v3242;

    // 0x180c59d64: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v2999;

    // 0x180c59d78: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3565;

    // 0x180c59dba: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3631;

    // 0x180c59de5: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3689;

    // 0x180c59df7: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3720;

    // 0x180c59e22: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t305;
    *(uint8_t*)0x7fff001fed5e = t306;
    *(uint8_t*)0x7fff001fed5d = t307;
    *(uint8_t*)0x7fff001fed5c = t308;
    *(uint8_t*)0x7fff001fed5b = t309;
    *(uint8_t*)0x7fff001fed5a = t310;
    *(uint8_t*)0x7fff001fed59 = t311;
    *(uint64_t*)0x7fff001fed58 = v3774;

    // 0x180c59f4f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x180c59f5a: and ecx, edi
    *(bytes<0>*)<sym> = t313;

    // 0x180c59f5f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t314;
    *(uint8_t*)0x7fff001fed9e = t315;
    *(uint8_t*)0x7fff001fed9d = t316;
    *(uint8_t*)0x7fff001fed9c = t317;
    *(uint8_t*)0x7fff001fed9b = t318;
    *(uint8_t*)0x7fff001fed9a = t319;
    *(uint8_t*)0x7fff001fed99 = t320;
    *(uint64_t*)0x7fff001fed98 = v4137;

    // 0x180c5a018: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4350;

    // 0x180c5a06d: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x18031fcaf = 0x0;
    *(uint8_t*)0x18031fcae = 0x0;
    *(uint8_t*)0x18031fcad = 0x0;
    *(uint8_t*)0x18031fcac = 0x0;
    *(uint8_t*)0x18031fcab = 0x8c;
    *(uint8_t*)0x18031fcaa = 0x97;
    *(uint8_t*)0x18031fca9 = 0x18;
    *(uint64_t*)0x18031fca8 = v4433;

    // 0x180c5a08b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x430069e0f5fdb5ab;

    // 0x180c5a09f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4491;

    // 0x180c5a0c1: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x180c5a0d9: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xb6;
    *(uint8_t*)0x7fff001fed4e = 0x36;
    *(uint8_t*)0x7fff001fed4d = 0x20;
    *(uint8_t*)0x7fff001fed4c = 0x1b;
    *(uint8_t*)0x7fff001fed4b = 0x37;
    *(uint8_t*)0x7fff001fed4a = 0x4;
    *(uint8_t*)0x7fff001fed49 = 0x8e;
    *(uint64_t*)0x7fff001fed48 = v4573;

    // 0x180c5a1aa: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0xc8;
    *(uint8_t*)0x7fff001fed66 = 0xa2;
    *(uint8_t*)0x7fff001fed65 = 0x4d;
    *(uint8_t*)0x7fff001fed64 = 0x32;
    *(uint8_t*)0x7fff001fed63 = 0x5b;
    *(uint8_t*)0x7fff001fed62 = 0xef;
    *(uint8_t*)0x7fff001fed61 = 0xa9;
    *(uint64_t*)0x7fff001fed60 = v3593;

    // 0x180c5a1c4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4850;

    // 0x180c5a211: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x98e5f730fa1341c;

    // 0x180c5a225: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4959;

    // 0x180c5a258: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xcf;
    *(uint8_t*)0x7fff001fed56 = 0x5a;
    *(uint8_t*)0x7fff001fed55 = 0x58;
    *(uint8_t*)0x7fff001fed54 = 0xa3;
    *(uint8_t*)0x7fff001fed53 = 0x8b;
    *(uint8_t*)0x7fff001fed52 = 0x7a;
    *(uint8_t*)0x7fff001fed51 = 0x90;
    *(uint64_t*)0x7fff001fed50 = v5030;

    // 0x180c5a268: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4867;

    // 0x180c5a344: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5307;

    // 0x180c5a389: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x18031fcb7 = 0x0;
    *(uint8_t*)0x18031fcb6 = 0x0;
    *(uint8_t*)0x18031fcb5 = 0x0;
    *(uint8_t*)0x18031fcb4 = 0x0;
    *(uint8_t*)0x18031fcb3 = 0x42;
    *(uint8_t*)0x18031fcb2 = 0xf1;
    *(uint8_t*)0x18031fcb1 = 0x6;
    *(uint64_t*)0x18031fcb0 = v5375;

    // 0x180c5a3a4: cmp r8, rax
    *(bytes<0>*)<sym> = 0x96a3a19bfccd1054;

    // 0x180c5a3b8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5429;

    // 0x180c5a3c8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x68;
    *(uint8_t*)0x7fff001fedd6 = 0x71;
    *(uint8_t*)0x7fff001fedd5 = 0x41;
    *(uint8_t*)0x7fff001fedd4 = 0x28;
    *(uint8_t*)0x7fff001fedd3 = 0x1e;
    *(uint8_t*)0x7fff001fedd2 = 0xc;
    *(uint8_t*)0x7fff001fedd1 = 0x57;
    *(uint64_t*)0x7fff001fedd0 = v5446;

    // 0x180c5a41d: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0xad;
    *(uint8_t*)0x7fff001fedfe = 0x11;
    *(uint8_t*)0x7fff001fedfd = 0x54;
    *(uint8_t*)0x7fff001fedfc = 0x74;
    *(uint8_t*)0x7fff001fedfb = 0x32;
    *(uint8_t*)0x7fff001fedfa = 0xa9;
    *(uint8_t*)0x7fff001fedf9 = 0x12;
    *(uint64_t*)0x7fff001fedf8 = v5529;

    // 0x180c5a45c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5478;

    // 0x180c5a466: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t321;
    *(uint8_t*)0x7fff001fedce = t322;
    *(uint8_t*)0x7fff001fedcd = t323;
    *(uint8_t*)0x7fff001fedcc = t324;
    *(uint8_t*)0x7fff001fedcb = t325;
    *(uint8_t*)0x7fff001fedca = t326;
    *(uint8_t*)0x7fff001fedc9 = t327;
    *(uint64_t*)0x7fff001fedc8 = v5632;

    // 0x180c5a4fa: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t328;
    *(uint8_t*)0x7fff001fee46 = t329;
    *(uint8_t*)0x7fff001fee45 = t330;
    *(uint8_t*)0x7fff001fee44 = t331;
    *(uint8_t*)0x7fff001fee43 = t332;
    *(uint8_t*)0x7fff001fee42 = t333;
    *(uint8_t*)0x7fff001fee41 = t334;
    *(uint64_t*)0x7fff001fee40 = v5640;

    // 0x180c5a4fd: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t335;
    *(uint8_t*)0x7fff001fee7e = t336;
    *(uint8_t*)0x7fff001fee7d = t337;
    *(uint8_t*)0x7fff001fee7c = t338;
    *(uint8_t*)0x7fff001fee7b = t339;
    *(uint8_t*)0x7fff001fee7a = t340;
    *(uint8_t*)0x7fff001fee79 = t341;
    *(uint64_t*)0x7fff001fee78 = v5849;

    // 0x180c5a52f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x86;
    *(uint8_t*)0x7fff001fee06 = 0x91;
    *(uint8_t*)0x7fff001fee05 = 0xa0;
    *(uint8_t*)0x7fff001fee04 = 0xe2;
    *(uint8_t*)0x7fff001fee03 = 0xac;
    *(uint8_t*)0x7fff001fee02 = 0xf0;
    *(uint8_t*)0x7fff001fee01 = 0xf;
    *(uint64_t*)0x7fff001fee00 = v5903;

    // 0x180c5a540: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x3c;
    *(uint8_t*)0x7fff001fedc6 = 0xf1;
    *(uint8_t*)0x7fff001fedc5 = 0x36;
    *(uint8_t*)0x7fff001fedc4 = 0x8c;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x24;
    *(uint8_t*)0x7fff001fedc1 = 0xc;
    *(uint64_t*)0x7fff001fedc0 = v5923;

    // 0x180c5a551: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x4f;
    *(uint8_t*)0x7fff001fedee = 0xd2;
    *(uint8_t*)0x7fff001feded = 0x3c;
    *(uint8_t*)0x7fff001fedec = 0x7a;
    *(uint8_t*)0x7fff001fedeb = 0x28;
    *(uint8_t*)0x7fff001fedea = 0xe3;
    *(uint8_t*)0x7fff001fede9 = 0xaa;
    *(uint64_t*)0x7fff001fede8 = v5943;

    // 0x180c5a566: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5976;

    // 0x180c5a5db: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t342;
    *(uint8_t*)0x7fff001fedbe = t343;
    *(uint8_t*)0x7fff001fedbd = t344;
    *(uint8_t*)0x7fff001fedbc = t345;
    *(uint8_t*)0x7fff001fedbb = t346;
    *(uint8_t*)0x7fff001fedba = t347;
    *(uint8_t*)0x7fff001fedb9 = t348;
    *(uint64_t*)0x7fff001fedb8 = v6124;

    // 0x180c5a5e2: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t349;
    *(uint8_t*)0x7fff001fedb6 = t350;
    *(uint8_t*)0x7fff001fedb5 = t351;
    *(uint8_t*)0x7fff001fedb4 = t352;
    *(uint8_t*)0x7fff001fedb3 = t353;
    *(uint8_t*)0x7fff001fedb2 = t354;
    *(uint8_t*)0x7fff001fedb1 = t355;
    *(uint64_t*)0x7fff001fedb0 = v6143;

    // 0x180c5a5e9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t356;
    *(uint8_t*)0x7fff001fedae = t357;
    *(uint8_t*)0x7fff001fedad = t358;
    *(uint8_t*)0x7fff001fedac = t359;
    *(uint8_t*)0x7fff001fedab = t360;
    *(uint8_t*)0x7fff001fedaa = t361;
    *(uint8_t*)0x7fff001feda9 = t362;
    *(uint64_t*)0x7fff001feda8 = v6162;

    // 0x180c5a648: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t363;
    *(uint8_t*)0x7fff001feebe = t364;
    *(uint8_t*)0x7fff001feebd = t365;
    *(uint8_t*)0x7fff001feebc = t366;
    *(uint8_t*)0x7fff001feebb = t367;
    *(uint8_t*)0x7fff001feeba = t368;
    *(uint8_t*)0x7fff001feeb9 = t369;
    *(uint64_t*)0x7fff001feeb8 = v6299;

    // 0x180c5a72c: mov qword ptr [rcx + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t370;
    *(uint8_t*)0x7fff001feec6 = t371;
    *(uint8_t*)0x7fff001feec5 = t372;
    *(uint8_t*)0x7fff001feec4 = t373;
    *(uint8_t*)0x7fff001feec3 = t374;
    *(uint8_t*)0x7fff001feec2 = t375;
    *(uint8_t*)0x7fff001feec1 = t376;
    *(uint64_t*)0x7fff001feec0 = v6626;

    // 0x180c5a761: mov qword ptr [rcx + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t377;
    *(uint8_t*)0x7fff001feee6 = t378;
    *(uint8_t*)0x7fff001feee5 = t379;
    *(uint8_t*)0x7fff001feee4 = t380;
    *(uint8_t*)0x7fff001feee3 = t381;
    *(uint8_t*)0x7fff001feee2 = t382;
    *(uint8_t*)0x7fff001feee1 = t383;
    *(uint64_t*)0x7fff001feee0 = v6693;

    // 0x180c5a7da: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t384;
    *(uint8_t*)0x7fff001fee1e = t385;
    *(uint8_t*)0x7fff001fee1d = t386;
    *(uint8_t*)0x7fff001fee1c = t387;
    *(uint8_t*)0x7fff001fee1b = t388;
    *(uint8_t*)0x7fff001fee1a = t389;
    *(uint8_t*)0x7fff001fee19 = t390;
    *(uint64_t*)0x7fff001fee18 = v6812;

    // 0x180c5a7f2: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6845;

    // 0x180c5a853: mov qword ptr [r12 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t391;
    *(uint8_t*)0x7fff001fef0e = t392;
    *(uint8_t*)0x7fff001fef0d = t393;
    *(uint8_t*)0x7fff001fef0c = t394;
    *(uint8_t*)0x7fff001fef0b = t395;
    *(uint8_t*)0x7fff001fef0a = t396;
    *(uint8_t*)0x7fff001fef09 = t397;
    *(uint64_t*)0x7fff001fef08 = v7001;

    // 0x180c5a885: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t398;
    *(uint8_t*)0x7fff001fef36 = t399;
    *(uint8_t*)0x7fff001fef35 = t400;
    *(uint8_t*)0x7fff001fef34 = t401;
    *(uint8_t*)0x7fff001fef33 = t402;
    *(uint8_t*)0x7fff001fef32 = t403;
    *(uint8_t*)0x7fff001fef31 = t404;
    *(uint64_t*)0x7fff001fef30 = v7060;

    // 0x180c5a910: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v7201;

    // 0x180c5a956: mov qword ptr [r12 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = 0xe9;
    *(uint8_t*)0x7fff001fefde = 0x69;
    *(uint8_t*)0x7fff001fefdd = 0x78;
    *(uint8_t*)0x7fff001fefdc = 0x8a;
    *(uint8_t*)0x7fff001fefdb = 0x86;
    *(uint8_t*)0x7fff001fefda = 0xb3;
    *(uint8_t*)0x7fff001fefd9 = 0xfc;
    *(uint64_t*)0x7fff001fefd8 = v7284;

    // 0x1803f3554: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1803f3559;

    // 0x1803f3561: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1803f3566;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t405;
    *(uint8_t*)0x7fff001feff6 = t406;
    *(uint8_t*)0x7fff001feff5 = t407;
    *(uint8_t*)0x7fff001feff4 = t408;
    *(uint8_t*)0x7fff001feff3 = t409;
    *(uint8_t*)0x7fff001feff2 = t410;
    *(uint8_t*)0x7fff001feff1 = t411;
    *(uint64_t*)0x7fff001feff0 = v7489;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t412;
    *(uint8_t*)0x7fff001fefee = t413;
    *(uint8_t*)0x7fff001fefed = t414;
    *(uint8_t*)0x7fff001fefec = t415;
    *(uint8_t*)0x7fff001fefeb = t416;
    *(uint8_t*)0x7fff001fefea = t417;
    *(uint8_t*)0x7fff001fefe9 = t418;
    *(uint64_t*)0x7fff001fefe8 = v7447;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t419;
    *(uint8_t*)0x7fff001fefe6 = t420;
    *(uint8_t*)0x7fff001fefe5 = t421;
    *(uint8_t*)0x7fff001fefe4 = t422;
    *(uint8_t*)0x7fff001fefe3 = t423;
    *(uint8_t*)0x7fff001fefe2 = t424;
    *(uint8_t*)0x7fff001fefe1 = t425;
    *(uint64_t*)0x7fff001fefe0 = v7481;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7475;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t426;
```
