# Devirtualized pseudocode — chain driver_140480fd8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140480fd8` |
| seed | `0xec4b4f814fc79b94` |
| insns_emulated | `3348` |
| expected_insns | `671` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6d3abc953b816f4c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 646 |
| raw mem_writes | 6132 |
| stmts after lifting | 1632 |
| constant-only writes before fold | 929 |
| constant-only writes after fold  | 929 |
| byte-stores coalesced | 84 |
| stmts killed by DCE | 390 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x6d3abc953b815ade
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6d3abc953b816f4e
```

## CSE common sub-expressions

```
    t1 = (v3517 ^ v3513)
    t2 = (v3519 * v3513)
    t3 = (v3530 >> 0x3c)
    t4 = (v3539 >> 0x20)
    t5 = (v3541 >> (zext<64>(extract<7:0>(v3532)) & 0x3f))
    t6 = (v3557 ^ v3555)
    t7 = (v3559 * v3555)
    t8 = (v3570 >> 0x3c)
    t9 = (v3579 >> 0x20)
   t10 = (v3581 >> (zext<64>(extract<7:0>(v3572)) & 0x3f))
   t11 = (v3548 ^ v3526)
   t12 = (v3595 * v3513)
   t13 = (v3588 ^ v3566)
   t14 = (v3606 * v3555)
   t15 = (v3619 ^ v3617)
   t16 = (v3621 * v3617)
   t17 = (v3632 >> 0x3c)
   t18 = (v3641 >> 0x20)
   t19 = (v3643 >> (zext<64>(extract<7:0>(v3634)) & 0x3f))
   t20 = (v3650 ^ v3628)
   t21 = (v3657 * v3617)
   t22 = (v3664 ^ v3602)
   t23 = (v3677 ^ v3675)
   t24 = (v3690 * v3675)
   t25 = (v3701 >> 0x3c)
   t26 = (v3710 >> 0x20)
   t27 = (v3712 >> (zext<64>(extract<7:0>(v3703)) & 0x3f))
   t28 = (v3726 ^ v3668)
   t29 = (v3719 ^ v3697)
   t30 = (v3613 ^ v3602)
   t31 = (v3735 * v3675)
   t32 = (v3760 ^ v3602)
   t33 = (v3771 ^ v3764)
   t34 = (v3780 + v3742)
   t35 = (v3773 | v3728)
   t36 = concat(0x0, ((v3802 == 1) ? 0x1 : 0x0))
   t37 = (v3808 ^ v3806)
   t38 = (v3810 * v3806)
   t39 = (v3821 >> 0x3c)
   t40 = (v3830 >> 0x20)
   t41 = (v3832 >> (zext<64>(extract<7:0>(v3823)) & 0x3f))
   t42 = (v3839 ^ v3817)
   t43 = (v3846 * v3806)
   t44 = (v3853 ^ v3602)
   t45 = concat(0x0, ((v3879 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3927)
   t47 = (v3782 * v3935)
   t48 = (v4227 - v4199)
   t49 = (v4335 - v4342)
   t50 = (v4358 + v4350)
   t51 = (v4420 ^ v4418)
   t52 = (v4422 * v4418)
   t53 = (v4433 >> 0x3c)
   t54 = (v4442 >> 0x20)
   t55 = (v4444 >> (zext<64>(extract<7:0>(v4435)) & 0x3f))
   t56 = (v4451 ^ v4429)
   t57 = (v4466 * v4418)
   t58 = (v4479 ^ v4477)
   t59 = (v4481 * v4477)
   t60 = (v4492 >> 0x3c)
   t61 = (v4501 >> 0x20)
   t62 = (v4503 >> (zext<64>(extract<7:0>(v4494)) & 0x3f))
   t63 = (v4510 ^ v4488)
   t64 = (v4517 * v4477)
   t65 = (v4524 ^ v4473)
   t66 = (v4537 ^ v4535)
   t67 = (v4539 * v4535)
   t68 = (v4550 >> 0x3c)
   t69 = (v4559 >> 0x20)
   t70 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
   t71 = (v4575 ^ v4528)
   t72 = (v4568 ^ v4546)
   t73 = (v4584 * v4535)
   t74 = (v4591 ^ v4473)
   t75 = (v4602 ^ v4595)
   t76 = (v4604 | v4577)
   t77 = (v4620 ^ v4618)
   t78 = (v4622 * v4618)
   t79 = (v4633 >> 0x3c)
   t80 = (v4642 >> 0x20)
   t81 = (v4644 >> (zext<64>(extract<7:0>(v4635)) & 0x3f))
   t82 = (v4651 ^ v4629)
   t83 = (v4658 * v4618)
   t84 = (v4665 ^ v4473)
   t85 = (v4676 ^ v4669)
   t86 = (v4694 - v4458)
   t87 = (v4678 | v4611)
   t88 = concat(0x0, ((v4733 == 1) ? 0x1 : 0x0))
   t89 = (v4416 ^ v4737)
   t90 = (v4739 * v4737)
   t91 = (v4750 >> 0x3c)
   t92 = (v4759 >> 0x20)
   t93 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
   t94 = (v4768 ^ v4746)
   t95 = (v4793 * v4737)
   t96 = (v4800 ^ v4473)
   t97 = (v4804 - v4458)
   t98 = (v4851 + v4830)
   t99 = (v4903 ^ v4901)
  t100 = (v4905 * v4901)
  t101 = (v4916 >> 0x3c)
  t102 = (v4925 >> 0x20)
  t103 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
  t104 = (v4934 ^ v4912)
  t105 = (v4950 ^ v4948)
  t106 = (v4952 * v4948)
  t107 = (v4963 >> 0x3c)
  t108 = (v4972 >> 0x20)
  t109 = (v4974 >> (zext<64>(extract<7:0>(v4965)) & 0x3f))
  t110 = (v4941 * v4901)
  t111 = (v4981 ^ v4959)
  t112 = (v4992 * v4948)
  t113 = (v4999 ^ v4988)
  t114 = (v5012 ^ v5010)
  t115 = (v5014 * v5010)
  t116 = (v5025 >> 0x3c)
  t117 = (v5034 >> 0x20)
  t118 = (v5036 >> (zext<64>(extract<7:0>(v5027)) & 0x3f))
  t119 = (v5050 ^ v5003)
  t120 = (v5043 ^ v5021)
  t121 = (v5059 * v5010)
  t122 = (v5066 ^ v4988)
  t123 = (v5077 ^ v5070)
  t124 = (v5079 | v5052)
  t125 = (v5095 ^ v5093)
  t126 = (v5097 * v5093)
  t127 = (v5108 >> 0x3c)
  t128 = (v5117 >> 0x20)
  t129 = (v5119 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
  t130 = (v5126 ^ v5104)
  t131 = (v5133 * v5093)
  t132 = (v5140 ^ v4988)
  t133 = (v5151 ^ v5144)
  t134 = (v5192 - v5184)
  t135 = (v5153 | v5086)
  t136 = concat(0x0, ((v5231 == 1) ? 0x1 : 0x0))
  t137 = (v4899 ^ v5394)
  t138 = (v5396 * v5394)
  t139 = (v5407 >> 0x3c)
  t140 = (v5416 >> 0x20)
  t141 = (v5418 >> (zext<64>(extract<7:0>(v5409)) & 0x3f))
  t142 = (v5425 ^ v5403)
  t143 = (v5432 * v5394)
  t144 = (v5439 ^ v4988)
  t145 = (v5450 - v4458)
  t146 = (v5484 + v5476)
  t147 = (v5184 + v5321)
  t148 = (v5510 + v5502)
  t149 = (v5334 - v5349)
  t150 = (v5595 * v5586)
  t151 = (v5603 + v5381)
  t152 = (v5645 - v5643)
  t153 = concat(extract<63:8>(v5586), 0x1)
  t154 = concat(extract<63:8>(v5578), 0x1)
  t155 = (v5749 + v5643)
  t156 = (v5772 - v5774)
  t157 = (v5798 - v5790)
  t158 = (v5443 - v5790)
  t159 = (v5830 + v5822)
  t160 = (v5853 * v5855)
  t161 = (v5790 + v5321)
  t162 = (v5900 + v5892)
  t163 = (v5929 * v5931)
  t164 = (v5946 * v5931)
  t165 = (v5952 + v5948)
  t166 = (v5974 + v5966)
  t167 = (v5996 + v5988)
  t168 = (v6018 + v6010)
  t169 = (v6064 + v6056)
  t170 = (v6066 + (v5364 + v5524))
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
  t255 = extract<63:56>(v3515)
  t256 = extract<55:48>(v3515)
  t257 = extract<47:40>(v3515)
  t258 = extract<39:32>(v3515)
  t259 = extract<31:24>(v3515)
  t260 = extract<23:16>(v3515)
  t261 = extract<15:8>(v3515)
  t262 = extract<63:56>(v3742)
  t263 = extract<55:48>(v3742)
  t264 = extract<47:40>(v3742)
  t265 = extract<39:32>(v3742)
  t266 = extract<31:24>(v3742)
  t267 = extract<23:16>(v3742)
  t268 = extract<15:8>(v3742)
  t269 = (v3857 - v3864)
  t270 = (extract<31:0>(v3885) & extract<31:0>(v3804))
  t271 = extract<63:56>(v3928)
  t272 = extract<55:48>(v3928)
  t273 = extract<47:40>(v3928)
  t274 = extract<39:32>(v3928)
  t275 = extract<31:24>(v3927)
  t276 = extract<23:16>(v3927)
  t277 = extract<15:8>(v3927)
  t278 = extract<63:56>(v4458)
  t279 = extract<55:48>(v4458)
  t280 = extract<47:40>(v4458)
  t281 = extract<39:32>(v4458)
  t282 = extract<31:24>(v4458)
  t283 = extract<23:16>(v4458)
  t284 = extract<15:8>(v4458)
  t285 = extract<63:56>(v5336)
  t286 = extract<55:48>(v5336)
  t287 = extract<47:40>(v5336)
  t288 = extract<39:32>(v5336)
  t289 = extract<31:24>(v5336)
  t290 = extract<23:16>(v5336)
  t291 = extract<15:8>(v5336)
  t292 = extract<63:56>((v5364 + v5524))
  t293 = extract<55:48>((v5364 + v5524))
  t294 = extract<47:40>((v5364 + v5524))
  t295 = extract<39:32>((v5364 + v5524))
  t296 = extract<31:24>((v5364 + v5524))
  t297 = extract<23:16>((v5364 + v5524))
  t298 = extract<15:8>((v5364 + v5524))
  t299 = (v5364 + v5524)
  t300 = extract<63:56>(v5524)
  t301 = extract<55:48>(v5524)
  t302 = extract<47:40>(v5524)
  t303 = extract<39:32>(v5524)
  t304 = extract<31:24>(v5524)
  t305 = extract<23:16>(v5524)
  t306 = extract<15:8>(v5524)
  t307 = extract<63:56>(v5578)
  t308 = extract<55:48>(v5578)
  t309 = extract<47:40>(v5578)
  t310 = extract<39:32>(v5578)
  t311 = extract<31:24>(v5578)
  t312 = extract<23:16>(v5578)
  t313 = extract<15:8>(v5578)
  t314 = extract<63:56>(v5615)
  t315 = extract<55:48>(v5615)
  t316 = extract<47:40>(v5615)
  t317 = extract<39:32>(v5615)
  t318 = extract<31:24>(v5615)
  t319 = extract<23:16>(v5615)
  t320 = extract<15:8>(v5615)
  t321 = extract<63:56>(v5317)
  t322 = extract<55:48>(v5317)
  t323 = extract<47:40>(v5317)
  t324 = extract<39:32>(v5317)
  t325 = extract<31:24>(v5317)
  t326 = extract<23:16>(v5317)
  t327 = extract<15:8>(v5317)
  t328 = extract<63:56>(v5753)
  t329 = extract<55:48>(v5753)
  t330 = extract<47:40>(v5753)
  t331 = extract<39:32>(v5753)
  t332 = extract<31:24>(v5753)
  t333 = extract<23:16>(v5753)
  t334 = extract<15:8>(v5753)
  t335 = extract<63:56>(v5865)
  t336 = extract<55:48>(v5865)
  t337 = extract<47:40>(v5865)
  t338 = extract<39:32>(v5865)
  t339 = extract<31:24>(v5865)
  t340 = extract<23:16>(v5865)
  t341 = extract<15:8>(v5865)
  t342 = extract<63:56>(v5910)
  t343 = extract<55:48>(v5910)
  t344 = extract<47:40>(v5910)
  t345 = extract<39:32>(v5910)
  t346 = extract<31:24>(v5910)
  t347 = extract<23:16>(v5910)
  t348 = extract<15:8>(v5910)
  t349 = extract<7:0>(v6140)
  t350 = (0x2 * extract<7:0>(v6140))
  t351 = (0x3 * extract<7:0>(v6140))
  t352 = (0x4 * extract<7:0>(v6140))
  t353 = (0x5 * extract<7:0>(v6140))
  t354 = (0x6 * extract<7:0>(v6140))
  t355 = (0x7 * extract<7:0>(v6140))
  t356 = (0x8 * extract<7:0>(v6140))
  t357 = (0x9 * extract<7:0>(v6140))
  t358 = (0xa * extract<7:0>(v6140))
  t359 = (0xb * extract<7:0>(v6140))
  t360 = (0xc * extract<7:0>(v6140))
  t361 = (0xd * extract<7:0>(v6140))
  t362 = (0xe * extract<7:0>(v6140))
  t363 = (0xf * extract<7:0>(v6140))
  t364 = (0x10 * extract<7:0>(v6140))
  t365 = (0x11 * extract<7:0>(v6140))
  t366 = (0x12 * extract<7:0>(v6140))
  t367 = (0x13 * extract<7:0>(v6140))
  t368 = (0x14 * extract<7:0>(v6140))
  t369 = (0x15 * extract<7:0>(v6140))
  t370 = (0x16 * extract<7:0>(v6140))
  t371 = (0x17 * extract<7:0>(v6140))
  t372 = (0x18 * extract<7:0>(v6140))
  t373 = (0x19 * extract<7:0>(v6140))
  t374 = (0x1a * extract<7:0>(v6140))
  t375 = (0x1b * extract<7:0>(v6140))
  t376 = (0x1c * extract<7:0>(v6140))
  t377 = (0x1d * extract<7:0>(v6140))
  t378 = (0x1e * extract<7:0>(v6140))
  t379 = (0x1f * extract<7:0>(v6140))
  t380 = (0x20 * extract<7:0>(v6140))
  t381 = (0x21 * extract<7:0>(v6140))
  t382 = (0x22 * extract<7:0>(v6140))
  t383 = (0x23 * extract<7:0>(v6140))
  t384 = (0x24 * extract<7:0>(v6140))
  t385 = (0x25 * extract<7:0>(v6140))
  t386 = (0x26 * extract<7:0>(v6140))
  t387 = (0x27 * extract<7:0>(v6140))
  t388 = (0x28 * extract<7:0>(v6140))
  t389 = (0x29 * extract<7:0>(v6140))
  t390 = (0x2a * extract<7:0>(v6140))
  t391 = (0x2b * extract<7:0>(v6140))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427adcd4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142be4087: mov rbp, rsp
    rbp = v2783;

    // 0x142be4091: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x142be4099: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x142be40fd: add rsi, rax
    rsi = v2873;

    // 0x142be410c: mov rcx, r10
    rcx = v2805;

    // 0x142be411d: mov r8, r10
    r8 = v2805;

    // 0x142be4139: mov rdx, r12
    rdx = v2988;

    // 0x142be4147: mov rax, r11
    rax = v3001;

    // 0x142be414e: add rax, rsi
    rax = v2935;

    // 0x142be4151: mov r15, rax
    r15 = v3014;

    // 0x142be4154: add rax, rdx
    rax = v2994;

    // 0x142be4193: mov rdi, rax
    rdi = v3024;

    // 0x142be41f1: mov r8, rsi
    r8 = v3041;

    // 0x142be424f: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x142be4253: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142be428b: mov r9, rcx
    r9 = v3459;

    // 0x142be428e: mov rdi, rcx
    rdi = v3459;

    // 0x142be4291: xor rdi, rax
    rdi = t1;

    // 0x142be4294: imul rdi, rax
    rdi = t2;

    // 0x142be4298: mov rcx, rdi
    rcx = v3526;

    // 0x142be429b: shr rcx, 0x3c
    rcx = t3;

    // 0x142be429f: mov rdx, rdi
    rdx = v3526;

    // 0x142be42a2: shr rdx, 0x20
    rdx = t4;

    // 0x142be42a6: shr rdx, cl
    rdx = t5;

    // 0x142be42b3: mov r8, r9
    r8 = v3515;

    // 0x142be42b6: xor r8, rsi
    r8 = t6;

    // 0x142be42b9: imul r8, rsi
    r8 = t7;

    // 0x142be42bd: mov rcx, r8
    rcx = v3566;

    // 0x142be42c0: shr rcx, 0x3c
    rcx = t8;

    // 0x142be42c4: mov r10, r8
    r10 = v3566;

    // 0x142be42c7: shr r10, 0x20
    r10 = t9;

    // 0x142be42cb: shr r10, cl
    r10 = t10;

    // 0x142be42ce: xor rdx, rdi
    rdx = t11;

    // 0x142be42d1: imul rdx, rax
    rdx = t12;

    // 0x142be42d5: xor r10, r8
    r10 = t13;

    // 0x142be42d8: imul r10, rsi
    r10 = t14;

    // 0x142be42e6: mov rdi, r9
    rdi = v3515;

    // 0x142be42e9: xor rdi, rsi
    rdi = t15;

    // 0x142be42ec: imul rdi, rsi
    rdi = t16;

    // 0x142be42f0: mov rcx, rdi
    rcx = v3628;

    // 0x142be42f3: shr rcx, 0x3c
    rcx = t17;

    // 0x142be42f7: mov rax, rdi
    rax = v3628;

    // 0x142be42fa: shr rax, 0x20
    rax = t18;

    // 0x142be42fe: shr rax, cl
    rax = t19;

    // 0x142be4301: xor rax, rdi
    rax = t20;

    // 0x142be4304: imul rax, rsi
    rax = t21;

    // 0x142be4308: xor rax, rdx
    rax = t22;

    // 0x142be4315: mov rdi, r9
    rdi = v3515;

    // 0x142be431f: xor rdi, rsi
    rdi = t23;

    // 0x142be4322: imul rdi, rsi
    rdi = t24;

    // 0x142be4326: mov rcx, rdi
    rcx = v3697;

    // 0x142be4329: shr rcx, 0x3c
    rcx = t25;

    // 0x142be432d: mov r8, rdi
    r8 = v3697;

    // 0x142be4330: shr r8, 0x20
    r8 = t26;

    // 0x142be4334: shr r8, cl
    r8 = t27;

    // 0x142be4341: xor rcx, rax
    rcx = t28;

    // 0x142be4344: xor r8, rdi
    r8 = t29;

    // 0x142be4347: xor r10, rdx
    r10 = t30;

    // 0x142be4351: imul r8, rsi
    r8 = t31;

    // 0x142be4355: xor r8, rdx
    r8 = t32;

    // 0x142be4362: xor rsi, r8
    rsi = t33;

    // 0x142be436f: add rax, r10
    rax = t34;

    // 0x142be4374: or rsi, rcx
    rsi = t35;

    // 0x142be4377: sete bl
    rbx = t36;

    // 0x142be4384: mov rdi, r9
    rdi = v3515;

    // 0x142be4387: xor rdi, rsi
    rdi = t37;

    // 0x142be438a: imul rdi, rsi
    rdi = t38;

    // 0x142be438e: mov rcx, rdi
    rcx = v3817;

    // 0x142be4391: shr rcx, 0x3c
    rcx = t39;

    // 0x142be4395: mov r8, rdi
    r8 = v3817;

    // 0x142be4398: shr r8, 0x20
    r8 = t40;

    // 0x142be439c: shr r8, cl
    r8 = t41;

    // 0x142be439f: xor r8, rdi
    r8 = t42;

    // 0x142be43a2: imul r8, rsi
    r8 = t43;

    // 0x142be43a6: xor r8, rdx
    r8 = t44;

    // 0x142be43bd: sete sil
    rsi = t45;

    // 0x142be43c1: mov r9, rsi
    r9 = v3883;

    // 0x142be43ce: mov r8, rdx
    r8 = v3881;

    // 0x142be43d8: mov rcx, r8
    rcx = v3898;

    // 0x142be43df: mov rdi, r8
    rdi = v3898;

    // 0x142be43e9: and r9d, ebx
    r9 = t46;

    // 0x142be43ec: mov r11, r9
    r11 = v3928;

    // 0x142be4404: mov r8, rdx
    r8 = v3881;

    // 0x142be440e: mov rcx, r8
    rcx = v3970;

    // 0x142be4415: mov r9, r8
    r9 = v3970;

    // 0x142be4436: mov rbx, rcx
    rbx = v4019;

    // 0x142be444a: mov r9, rdx
    r9 = v3881;

    // 0x142be4454: mov rcx, r9
    rcx = v4050;

    // 0x142be445b: mov r8, r9
    r8 = v4050;

    // 0x142be4479: mov r9, rdx
    r9 = v3881;

    // 0x142be4483: mov rcx, r9
    rcx = v4108;

    // 0x142be448a: mov r10, r9
    r10 = v4108;

    // 0x142be44a1: mov r14, rcx
    r14 = v4139;

    // 0x142be44c2: mov r9, rcx
    r9 = v4179;

    // 0x142be44cc: imul rax, r11
    rax = t47;

    // 0x142be44d0: mov r11, qword ptr [rbp - 0x10]
    r11 = v2807;

    // 0x142be44d7: mov r15, qword ptr [rbp - 0x18]
    r15 = v2860;

    // 0x142be44ec: sub r8, rax
    r8 = t48;

    // 0x142be44f3: mov rcx, r14
    rcx = v4146;

    // 0x142be4502: mov r10, rsi
    r10 = v4264;

    // 0x142be4516: mov rcx, rdx
    rcx = v4277;

    // 0x142be451d: mov r9, rdx
    r9 = v4277;

    // 0x142be4538: add r8, rax
    r8 = v4199;

    // 0x142be453b: sub r9, r8
    r9 = t49;

    // 0x142be4548: add rax, r9
    rax = t50;

    // 0x142be454f: mov r15, rax
    r15 = v4368;

    // 0x142be455e: mov r14, r11
    r14 = v4203;

    // 0x142be457a: mov r11, rcx
    r11 = v4412;

    // 0x142be457d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142be458f: mov r9, rax
    r9 = v4416;

    // 0x142be4592: xor r9, rdi
    r9 = t51;

    // 0x142be4595: imul r9, rdi
    r9 = t52;

    // 0x142be4599: mov rcx, r9
    rcx = v4429;

    // 0x142be459c: shr rcx, 0x3c
    rcx = t53;

    // 0x142be45a0: mov rdx, r9
    rdx = v4429;

    // 0x142be45a3: shr rdx, 0x20
    rdx = t54;

    // 0x142be45a7: shr rdx, cl
    rdx = t55;

    // 0x142be45aa: add r15, r8
    r15 = v4342;

    // 0x142be45ad: xor rdx, r9
    rdx = t56;

    // 0x142be45b0: imul rdx, rdi
    rdx = t57;

    // 0x142be45be: mov r9, rax
    r9 = v4416;

    // 0x142be45c1: xor r9, r8
    r9 = t58;

    // 0x142be45c4: imul r9, r8
    r9 = t59;

    // 0x142be45c8: mov rcx, r9
    rcx = v4488;

    // 0x142be45cb: shr rcx, 0x3c
    rcx = t60;

    // 0x142be45cf: mov rdi, r9
    rdi = v4488;

    // 0x142be45d2: shr rdi, 0x20
    rdi = t61;

    // 0x142be45d6: shr rdi, cl
    rdi = t62;

    // 0x142be45d9: xor rdi, r9
    rdi = t63;

    // 0x142be45dc: imul rdi, r8
    rdi = t64;

    // 0x142be45e0: xor rdi, rdx
    rdi = t65;

    // 0x142be45ed: mov r9, rax
    r9 = v4416;

    // 0x142be45f0: xor r9, r8
    r9 = t66;

    // 0x142be45f3: imul r9, r8
    r9 = t67;

    // 0x142be45f7: mov rcx, r9
    rcx = v4546;

    // 0x142be45fa: shr rcx, 0x3c
    rcx = t68;

    // 0x142be45fe: mov r10, r9
    r10 = v4546;

    // 0x142be4601: shr r10, 0x20
    r10 = t69;

    // 0x142be4605: shr r10, cl
    r10 = t70;

    // 0x142be4612: xor rcx, rdi
    rcx = t71;

    // 0x142be4615: xor r10, r9
    r10 = t72;

    // 0x142be4618: imul r10, r8
    r10 = t73;

    // 0x142be461c: xor r10, rdx
    r10 = t74;

    // 0x142be4629: xor rdi, r10
    rdi = t75;

    // 0x142be462c: or rdi, rcx
    rdi = t76;

    // 0x142be4639: mov r9, rax
    r9 = v4416;

    // 0x142be463c: xor r9, r8
    r9 = t77;

    // 0x142be463f: imul r9, r8
    r9 = t78;

    // 0x142be4643: mov rcx, r9
    rcx = v4629;

    // 0x142be4646: shr rcx, 0x3c
    rcx = t79;

    // 0x142be464a: mov r10, r9
    r10 = v4629;

    // 0x142be464d: shr r10, 0x20
    r10 = t80;

    // 0x142be4651: shr r10, cl
    r10 = t81;

    // 0x142be4654: xor r10, r9
    r10 = t82;

    // 0x142be4657: imul r10, r8
    r10 = t83;

    // 0x142be465b: xor r10, rdx
    r10 = t84;

    // 0x142be4668: xor rcx, r10
    rcx = t85;

    // 0x142be467b: sub r9, r15
    r9 = t86;

    // 0x142be468f: or rcx, rdi
    rcx = t87;

    // 0x142be4692: sete bl
    rbx = t88;

    // 0x142be469f: xor rax, rdi
    rax = t89;

    // 0x142be46a2: imul rax, rdi
    rax = t90;

    // 0x142be46a6: mov rcx, rax
    rcx = v4746;

    // 0x142be46a9: shr rcx, 0x3c
    rcx = t91;

    // 0x142be46ad: mov r8, rax
    r8 = v4746;

    // 0x142be46b0: shr r8, 0x20
    r8 = t92;

    // 0x142be46b4: shr r8, cl
    r8 = t93;

    // 0x142be46be: xor r8, rax
    r8 = t94;

    // 0x142be46c1: imul r8, rdi
    r8 = t95;

    // 0x142be46c5: xor r8, rdx
    r8 = t96;

    // 0x142be46c8: sub r8, r15
    r8 = t97;

    // 0x142be46cf: sub r8, r9
    r8 = v4811;

    // 0x142be46d2: mov r13, r9
    r13 = v4717;

    // 0x142be46e3: add rax, r8
    rax = t98;

    // 0x142be46ea: mov r11, rax
    r11 = v4861;

    // 0x142be4703: mov rbx, rcx
    rbx = v4895;

    // 0x142be4706: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x142be4715: mov rdx, r9
    rdx = v4899;

    // 0x142be4718: xor rdx, rax
    rdx = t99;

    // 0x142be471b: imul rdx, rax
    rdx = t100;

    // 0x142be471f: mov rcx, rdx
    rcx = v4912;

    // 0x142be4722: shr rcx, 0x3c
    rcx = t101;

    // 0x142be4726: mov rdi, rdx
    rdi = v4912;

    // 0x142be4729: shr rdi, 0x20
    rdi = t102;

    // 0x142be472d: shr rdi, cl
    rdi = t103;

    // 0x142be4730: xor rdi, rdx
    rdi = t104;

    // 0x142be473d: mov r10, r9
    r10 = v4899;

    // 0x142be4740: xor r10, r8
    r10 = t105;

    // 0x142be4743: imul r10, r8
    r10 = t106;

    // 0x142be4747: mov rcx, r10
    rcx = v4959;

    // 0x142be474a: shr rcx, 0x3c
    rcx = t107;

    // 0x142be474e: mov rdx, r10
    rdx = v4959;

    // 0x142be4751: shr rdx, 0x20
    rdx = t108;

    // 0x142be4755: shr rdx, cl
    rdx = t109;

    // 0x142be4758: imul rdi, rax
    rdi = t110;

    // 0x142be475c: xor rdx, r10
    rdx = t111;

    // 0x142be475f: imul rdx, r8
    rdx = t112;

    // 0x142be4763: xor rdx, rdi
    rdx = t113;

    // 0x142be4770: mov r8, r9
    r8 = v4899;

    // 0x142be4773: xor r8, rax
    r8 = t114;

    // 0x142be4776: imul r8, rax
    r8 = t115;

    // 0x142be477a: mov rcx, r8
    rcx = v5021;

    // 0x142be477d: shr rcx, 0x3c
    rcx = t116;

    // 0x142be4781: mov r10, r8
    r10 = v5021;

    // 0x142be4784: shr r10, 0x20
    r10 = t117;

    // 0x142be4788: shr r10, cl
    r10 = t118;

    // 0x142be4795: xor rcx, rdx
    rcx = t119;

    // 0x142be4798: xor r10, r8
    r10 = t120;

    // 0x142be479b: imul r10, rax
    r10 = t121;

    // 0x142be479f: xor r10, rdi
    r10 = t122;

    // 0x142be47ac: xor r8, r10
    r8 = t123;

    // 0x142be47af: or r8, rcx
    r8 = t124;

    // 0x142be47bc: mov rdx, r9
    rdx = v4899;

    // 0x142be47bf: xor rdx, rax
    rdx = t125;

    // 0x142be47c2: imul rdx, rax
    rdx = t126;

    // 0x142be47c6: mov rcx, rdx
    rcx = v5104;

    // 0x142be47c9: shr rcx, 0x3c
    rcx = t127;

    // 0x142be47cd: mov r10, rdx
    r10 = v5104;

    // 0x142be47d0: shr r10, 0x20
    r10 = t128;

    // 0x142be47d4: shr r10, cl
    r10 = t129;

    // 0x142be47d7: xor r10, rdx
    r10 = t130;

    // 0x142be47da: imul r10, rax
    r10 = t131;

    // 0x142be47de: xor r10, rdi
    r10 = t132;

    // 0x142be47eb: xor rcx, r10
    rcx = t133;

    // 0x142be47ee: mov rdx, r14
    rdx = v4383;

    // 0x142be47f5: mov r14, rbx
    r14 = v4897;

    // 0x142be4802: add rdx, r15
    rdx = v4458;

    // 0x142be480f: sub r15, rdx
    r15 = t134;

    // 0x142be4816: mov r10, rbx
    r10 = v5180;

    // 0x142be481f: or rcx, r8
    rcx = t135;

    // 0x142be4822: sete bl
    rbx = t136;

    // 0x142be4836: or rsi, rax
    rsi = v4393;

    // 0x142be4839: or r14, qword ptr [rbp - 0x38]
    r14 = v4775;

    // 0x142be483d: or rsi, r10
    rsi = v5273;

    // 0x142be4840: or rsi, r14
    rsi = v5287;

    // 0x142be484d: imul rax, rsi
    rax = v5301;

    // 0x142be485e: imul r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x142be4867: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x142be486f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142be4874: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142be4880: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x142be4888: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x142be4894: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142be48aa: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2905;

    // 0x142be48b1: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3495;

    // 0x142be48c6: xor r9, r8
    r9 = t137;

    // 0x142be48c9: imul r9, r8
    r9 = t138;

    // 0x142be48cd: mov rcx, r9
    rcx = v5403;

    // 0x142be48d0: shr rcx, 0x3c
    rcx = t139;

    // 0x142be48d4: mov rsi, r9
    rsi = v5403;

    // 0x142be48d7: shr rsi, 0x20
    rsi = t140;

    // 0x142be48db: shr rsi, cl
    rsi = t141;

    // 0x142be48de: xor rsi, r9
    rsi = t142;

    // 0x142be48e1: imul rsi, r8
    rsi = t143;

    // 0x142be48e5: xor rsi, rdi
    rsi = t144;

    // 0x142be48e8: mov rcx, rsi
    rcx = v5443;

    // 0x142be48eb: sub rcx, qword ptr [rbp - 0x68]
    rcx = t145;

    // 0x142be48ef: sub rcx, qword ptr [rbp - 0x70]
    rcx = v5452;

    // 0x142be48f3: sub rcx, qword ptr [rbp - 0x78]
    rcx = v5460;

    // 0x142be48f7: sub rcx, r15
    rcx = v5468;

    // 0x142be4904: add r8, rcx
    r8 = t146;

    // 0x142be4907: add rdx, r10
    rdx = t147;

    // 0x142be490a: add rdx, r15
    rdx = v5494;

    // 0x142be4917: add rdi, rdx
    rdi = t148;

    // 0x142be491f: add rdi, r8
    rdi = v5512;

    // 0x142be4922: sub rax, r13
    rax = t149;

    // 0x142be4925: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5180;

    // 0x142be4929: mov r15, qword ptr [rbp - 0x88]
    r15 = v4704;

    // 0x142be4930: or rcx, r15
    rcx = v5542;

    // 0x142be4933: mov rdx, rcx
    rdx = v5544;

    // 0x142be4936: or rdx, qword ptr [rbp - 0x20]
    rdx = v4209;

    // 0x142be493a: or rdx, qword ptr [rbp - 0x18]
    rdx = v4306;

    // 0x142be493e: or rdx, r14
    rdx = v5280;

    // 0x142be4945: add rax, r13
    rax = v5349;

    // 0x142be4948: or rdx, qword ptr [rbp - 0x40]
    rdx = v3928;

    // 0x142be494c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2805;

    // 0x142be4956: imul r8, rdx
    r8 = t150;

    // 0x142be495a: add r8, rbx
    r8 = t151;

    // 0x142be495d: mov rbx, r8
    rbx = v5607;

    // 0x142be4960: mov r10, qword ptr [rbp - 0x90]
    r10 = v4179;

    // 0x142be4972: mov r9, qword ptr [rbp - 0x48]
    r9 = v5351;

    // 0x142be4976: mov r8, qword ptr [rbp - 0x50]
    r8 = v5336;

    // 0x142be497a: sub r8, r9
    r8 = t152;

    // 0x142be497d: mov dl, byte ptr [rbp - 1]
    rdx = t153;

    // 0x142be4980: mov r13, qword ptr [rbp - 0x58]
    r13 = v5253;

    // 0x142be49a7: setne al
    rax = t154;

    // 0x142be49aa: or al, dl
    rax = t154;

    // 0x142be49ac: and al, r13b
    rax = t154;

    // 0x142be49af: or rcx, r14
    rcx = v5280;

    // 0x142be49b5: or rcx, rax
    rcx = v5740;

    // 0x142be49b8: imul rcx, r8
    rcx = v5647;

    // 0x142be49bc: add rcx, r9
    rcx = t155;

    // 0x142be49d1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3742;

    // 0x142be49d8: sub rax, rcx
    rax = t156;

    // 0x142be49db: mov r8, r15
    r8 = v5542;

    // 0x142be49e2: add rax, rcx
    rax = v5774;

    // 0x142be49ef: sub rcx, rax
    rcx = t157;

    // 0x142be49f2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5180;

    // 0x142be49fa: sub rsi, rax
    rsi = t158;

    // 0x142be49fd: sub rsi, rcx
    rsi = v5814;

    // 0x142be4a0a: add rdx, rsi
    rdx = t159;

    // 0x142be4a0d: mov r15, qword ptr [rbp - 0x10]
    r15 = v5235;

    // 0x142be4a15: or r15, rdi
    r15 = v5808;

    // 0x142be4a22: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3515;

    // 0x142be4a29: imul rsi, rdi
    rsi = t160;

    // 0x142be4a31: add rsi, rdi
    rsi = v5855;

    // 0x142be4a3c: add rax, qword ptr [rbp - 0x60]
    rax = t161;

    // 0x142be4a40: add rax, rcx
    rax = v5884;

    // 0x142be4a4d: add rcx, rax
    rcx = t162;

    // 0x142be4a50: add rcx, rdx
    rcx = v5902;

    // 0x142be4a65: mov rax, qword ptr [rbp - 0x40]
    rax = v3928;

    // 0x142be4a69: imul rcx, rax
    rcx = t163;

    // 0x142be4a6d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4306;

    // 0x142be4a71: or rsi, qword ptr [rbp - 0x20]
    rsi = v4209;

    // 0x142be4a7f: imul rdx, rax
    rdx = t164;

    // 0x142be4a8d: add rax, rdx
    rax = t165;

    // 0x142be4a94: sub rdx, rax
    rdx = v5948;

    // 0x142be4aa1: add rsi, rdx
    rsi = t166;

    // 0x142be4aa8: sub rdx, rsi
    rdx = v5966;

    // 0x142be4ab5: add rdi, rdx
    rdi = t167;

    // 0x142be4abd: sub rdx, rdi
    rdx = v5988;

    // 0x142be4aca: add r8, rdx
    r8 = t168;

    // 0x142be4ad1: add rax, rcx
    rax = v5933;

    // 0x142be4ad4: add rax, rsi
    rax = v6032;

    // 0x142be4ad7: add rax, rdi
    rax = v6040;

    // 0x142be4ada: add rax, r8
    rax = v6048;

    // 0x142be4ae7: add rcx, rax
    rcx = t169;

    // 0x142be4aea: add rcx, qword ptr [rbp - 0x28]
    rcx = t170;

    // 0x142be4af5: pop rbp
    rbp = v2057;

    // 0x14039403c: mov rsp, r12
    rsp = v3457;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5578;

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
    rax = v5615;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5317;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5753;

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
    rdi = v5865;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039404c: call qword ptr [rsp + 8]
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

    // 0x140480fef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427adce5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427adcf3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1427add08: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x31;
    *(uint8_t*)0x7fff001fefe6 = 0xbf;
    *(uint8_t*)0x7fff001fefe5 = 0xee;
    *(uint8_t*)0x7fff001fefe4 = 0x8b;
    *(uint8_t*)0x7fff001fefe3 = 0xf;
    *(uint8_t*)0x7fff001fefe2 = 0xfa;
    *(uint8_t*)0x7fff001fefe1 = 0x7c;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142be4086: push rbp
    *(uint8_t*)0x7fff001fee37 = t227;
    *(uint8_t*)0x7fff001fee36 = t228;
    *(uint8_t*)0x7fff001fee35 = t229;
    *(uint8_t*)0x7fff001fee34 = t230;
    *(uint8_t*)0x7fff001fee33 = t231;
    *(uint8_t*)0x7fff001fee32 = t232;
    *(uint8_t*)0x7fff001fee31 = t233;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142be40a1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x142be40bc: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xcc39256eebe68579;

    // 0x142be40bf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142be40cf: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xcc39256eebe6857a;

    // 0x142be40d6: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2860;

    // 0x142be4100: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x77;
    *(uint8_t*)0x7fff001fed6e = 0x92;
    *(uint8_t*)0x7fff001fed6d = 0x57;
    *(uint8_t*)0x7fff001fed6c = 0xa4;
    *(uint8_t*)0x7fff001fed6b = 0xf4;
    *(uint8_t*)0x7fff001fed6a = 0x87;
    *(uint8_t*)0x7fff001fed69 = 0x9c;
    *(uint64_t*)0x7fff001fed68 = v2905;

    // 0x142be4119: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2935;

    // 0x142be4120: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x142be412e: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x142be41ab: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142be41b1: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0xb815ade;

    // 0x142be41fa: cmp qword ptr [rbp - 0x20], r15
    *(bytes<0>*)<sym> = v2935;

    // 0x142be4207: cmp r15, rsi
    *(bytes<0>*)<sym> = v3034;

    // 0x142be4229: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142be4235: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142be4249: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x3abc953;

    // 0x142be427a: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x6d;
    *(uint8_t*)0x7fff001fed8e = 0x3a;
    *(uint8_t*)0x7fff001fed8d = 0xbc;
    *(uint8_t*)0x7fff001fed8c = 0x95;
    *(uint8_t*)0x7fff001fed8b = 0x3b;
    *(uint8_t*)0x7fff001fed8a = 0x81;
    *(uint8_t*)0x7fff001fed89 = 0x5a;
    *(uint64_t*)0x7fff001fed88 = v3495;

    // 0x142be4318: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t255;
    *(uint8_t*)0x7fff001fed7e = t256;
    *(uint8_t*)0x7fff001fed7d = t257;
    *(uint8_t*)0x7fff001fed7c = t258;
    *(uint8_t*)0x7fff001fed7b = t259;
    *(uint8_t*)0x7fff001fed7a = t260;
    *(uint8_t*)0x7fff001fed79 = t261;
    *(uint64_t*)0x7fff001fed78 = v3515;

    // 0x142be434a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t262;
    *(uint8_t*)0x7fff001fed86 = t263;
    *(uint8_t*)0x7fff001fed85 = t264;
    *(uint8_t*)0x7fff001fed84 = t265;
    *(uint8_t*)0x7fff001fed83 = t266;
    *(uint8_t*)0x7fff001fed82 = t267;
    *(uint8_t*)0x7fff001fed81 = t268;
    *(uint64_t*)0x7fff001fed80 = v3742;

    // 0x142be43b5: cmp r8, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x142be43e9: and r9d, ebx
    *(bytes<0>*)<sym> = t270;

    // 0x142be43ef: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t271;
    *(uint8_t*)0x7fff001fedf6 = t272;
    *(uint8_t*)0x7fff001fedf5 = t273;
    *(uint8_t*)0x7fff001fedf4 = t274;
    *(uint8_t*)0x7fff001fedf3 = t275;
    *(uint8_t*)0x7fff001fedf2 = t276;
    *(uint8_t*)0x7fff001fedf1 = t277;
    *(uint64_t*)0x7fff001fedf0 = v3928;

    // 0x142be4439: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x6b;
    *(uint8_t*)0x7fff001fed9e = 0xb9;
    *(uint8_t*)0x7fff001fed9d = 0x64;
    *(uint8_t*)0x7fff001fed9c = 0xd6;
    *(uint8_t*)0x7fff001fed9b = 0x32;
    *(uint8_t*)0x7fff001fed9a = 0x58;
    *(uint8_t*)0x7fff001fed99 = 0xcd;
    *(uint64_t*)0x7fff001fed98 = v4019;

    // 0x142be44a4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x25;
    *(uint8_t*)0x7fff001fed96 = 0xa5;
    *(uint8_t*)0x7fff001fed95 = 0xed;
    *(uint8_t*)0x7fff001fed94 = 0xda;
    *(uint8_t*)0x7fff001fed93 = 0xd9;
    *(uint8_t*)0x7fff001fed92 = 0x65;
    *(uint8_t*)0x7fff001fed91 = 0x8;
    *(uint64_t*)0x7fff001fed90 = v4139;

    // 0x142be44c5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x30;
    *(uint8_t*)0x7fff001feda6 = 0x4f;
    *(uint8_t*)0x7fff001feda5 = 0x2;
    *(uint8_t*)0x7fff001feda4 = 0xd2;
    *(uint8_t*)0x7fff001feda3 = 0x86;
    *(uint8_t*)0x7fff001feda2 = 0x5a;
    *(uint8_t*)0x7fff001feda1 = 0x60;
    *(uint64_t*)0x7fff001feda0 = v4179;

    // 0x142be44de: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4209;

    // 0x142be452a: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4306;

    // 0x142be4561: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9fc5fc3c5015367d;

    // 0x142be4574: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9fc5fc3c5015367e;

    // 0x142be4682: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4704;

    // 0x142be46ba: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4775;

    // 0x142be46cb: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t278;
    *(uint8_t*)0x7fff001fedce = t279;
    *(uint8_t*)0x7fff001fedcd = t280;
    *(uint8_t*)0x7fff001fedcc = t281;
    *(uint8_t*)0x7fff001fedcb = t282;
    *(uint8_t*)0x7fff001fedca = t283;
    *(uint8_t*)0x7fff001fedc9 = t284;
    *(uint64_t*)0x7fff001fedc8 = v4458;

    // 0x142be46d5: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4717;

    // 0x142be46ed: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4861;

    // 0x142be46fd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x53875349c857e9e0;

    // 0x142be4819: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5180;

    // 0x142be4828: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5235;

    // 0x142be482f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5253;

    // 0x142be486b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x5d;
    *(uint8_t*)0x7fff001fedd6 = 0x29;
    *(uint8_t*)0x7fff001fedd5 = 0x5e;
    *(uint8_t*)0x7fff001fedd4 = 0xf1;
    *(uint8_t*)0x7fff001fedd3 = 0x4f;
    *(uint8_t*)0x7fff001fedd2 = 0x67;
    *(uint8_t*)0x7fff001fedd1 = 0x90;
    *(uint64_t*)0x7fff001fedd0 = v5321;

    // 0x142be487c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t285;
    *(uint8_t*)0x7fff001fede6 = t286;
    *(uint8_t*)0x7fff001fede5 = t287;
    *(uint8_t*)0x7fff001fede4 = t288;
    *(uint8_t*)0x7fff001fede3 = t289;
    *(uint8_t*)0x7fff001fede2 = t290;
    *(uint8_t*)0x7fff001fede1 = t291;
    *(uint64_t*)0x7fff001fede0 = v5336;

    // 0x142be4890: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x76;
    *(uint8_t*)0x7fff001fedee = 0x67;
    *(uint8_t*)0x7fff001feded = 0x1;
    *(uint8_t*)0x7fff001fedec = 0xca;
    *(uint8_t*)0x7fff001fedeb = 0x6f;
    *(uint8_t*)0x7fff001fedea = 0x3c;
    *(uint8_t*)0x7fff001fede9 = 0xb1;
    *(uint64_t*)0x7fff001fede8 = v5351;

    // 0x142be489c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5364;

    // 0x142be48b8: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x6d;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xbc;
    *(uint8_t*)0x7fff001ff00c = 0x95;
    *(uint8_t*)0x7fff001ff00b = 0x3b;
    *(uint8_t*)0x7fff001ff00a = 0x81;
    *(uint8_t*)0x7fff001ff009 = 0x5a;
    *(uint64_t*)0x7fff001ff008 = v5381;

    // 0x142be496e: add qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t292;
    *(uint8_t*)0x7fff001fee0e = t293;
    *(uint8_t*)0x7fff001fee0d = t294;
    *(uint8_t*)0x7fff001fee0c = t295;
    *(uint8_t*)0x7fff001fee0b = t296;
    *(uint8_t*)0x7fff001fee0a = t297;
    *(uint8_t*)0x7fff001fee09 = t298;
    *(uint64_t*)0x7fff001fee08 = t299;

    // 0x142be498e: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t300;
    *(uint8_t*)0x7fff001fee46 = t301;
    *(uint8_t*)0x7fff001fee45 = t302;
    *(uint8_t*)0x7fff001fee44 = t303;
    *(uint8_t*)0x7fff001fee43 = t304;
    *(uint8_t*)0x7fff001fee42 = t305;
    *(uint8_t*)0x7fff001fee41 = t306;
    *(uint64_t*)0x7fff001fee40 = v5524;

    // 0x142be4992: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t307;
    *(uint8_t*)0x7fff001fee4e = t308;
    *(uint8_t*)0x7fff001fee4d = t309;
    *(uint8_t*)0x7fff001fee4c = t310;
    *(uint8_t*)0x7fff001fee4b = t311;
    *(uint8_t*)0x7fff001fee4a = t312;
    *(uint8_t*)0x7fff001fee49 = t313;
    *(uint64_t*)0x7fff001fee48 = v5578;

    // 0x142be4997: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t314;
    *(uint8_t*)0x7fff001fef36 = t315;
    *(uint8_t*)0x7fff001fef35 = t316;
    *(uint8_t*)0x7fff001fef34 = t317;
    *(uint8_t*)0x7fff001fef33 = t318;
    *(uint8_t*)0x7fff001fef32 = t319;
    *(uint8_t*)0x7fff001fef31 = t320;
    *(uint64_t*)0x7fff001fef30 = v5615;

    // 0x142be499f: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t321;
    *(uint8_t*)0x7fff001fef3e = t322;
    *(uint8_t*)0x7fff001fef3d = t323;
    *(uint8_t*)0x7fff001fef3c = t324;
    *(uint8_t*)0x7fff001fef3b = t325;
    *(uint8_t*)0x7fff001fef3a = t326;
    *(uint8_t*)0x7fff001fef39 = t327;
    *(uint64_t*)0x7fff001fef38 = v5317;

    // 0x142be49bf: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
    *(uint64_t*)0x7fff001fef40 = v5753;

    // 0x142be4a34: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t335;
    *(uint8_t*)0x7fff001fef9e = t336;
    *(uint8_t*)0x7fff001fef9d = t337;
    *(uint8_t*)0x7fff001fef9c = t338;
    *(uint8_t*)0x7fff001fef9b = t339;
    *(uint8_t*)0x7fff001fef9a = t340;
    *(uint8_t*)0x7fff001fef99 = t341;
    *(uint64_t*)0x7fff001fef98 = v5865;

    // 0x142be4a53: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t342;
    *(uint8_t*)0x7fff001fefde = t343;
    *(uint8_t*)0x7fff001fefdd = t344;
    *(uint8_t*)0x7fff001fefdc = t345;
    *(uint8_t*)0x7fff001fefdb = t346;
    *(uint8_t*)0x7fff001fefda = t347;
    *(uint8_t*)0x7fff001fefd9 = t348;
    *(uint64_t*)0x7fff001fefd8 = v5910;

    // 0x14039403f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x140394044;

    // 0x14039404c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x140394050;

    // 0x6d3abc953b815ade: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t349;
    *(uint8_t*)0x6d3abc953b815ade = t349;

    // 0x6d3abc953b815ae0: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t350;
    *(uint8_t*)0x6d3abc953b815ade = t350;

    // 0x6d3abc953b815ae2: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t351;
    *(uint8_t*)0x6d3abc953b815ade = t351;

    // 0x6d3abc953b815ae4: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t352;
    *(uint8_t*)0x6d3abc953b815ade = t352;

    // 0x6d3abc953b815ae6: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t353;
    *(uint8_t*)0x6d3abc953b815ade = t353;

    // 0x6d3abc953b815ae8: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t354;
    *(uint8_t*)0x6d3abc953b815ade = t354;

    // 0x6d3abc953b815aea: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t355;
    *(uint8_t*)0x6d3abc953b815ade = t355;

    // 0x6d3abc953b815aec: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t356;
    *(uint8_t*)0x6d3abc953b815ade = t356;

    // 0x6d3abc953b815aee: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t357;
    *(uint8_t*)0x6d3abc953b815ade = t357;

    // 0x6d3abc953b815af0: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t358;
    *(uint8_t*)0x6d3abc953b815ade = t358;

    // 0x6d3abc953b815af2: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t359;
    *(uint8_t*)0x6d3abc953b815ade = t359;

    // 0x6d3abc953b815af4: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t360;
    *(uint8_t*)0x6d3abc953b815ade = t360;

    // 0x6d3abc953b815af6: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t361;
    *(uint8_t*)0x6d3abc953b815ade = t361;

    // 0x6d3abc953b815af8: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t362;
    *(uint8_t*)0x6d3abc953b815ade = t362;

    // 0x6d3abc953b815afa: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t363;
    *(uint8_t*)0x6d3abc953b815ade = t363;

    // 0x6d3abc953b815afc: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t364;
    *(uint8_t*)0x6d3abc953b815ade = t364;

    // 0x6d3abc953b815afe: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t365;
    *(uint8_t*)0x6d3abc953b815ade = t365;

    // 0x6d3abc953b815b00: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t366;
    *(uint8_t*)0x6d3abc953b815ade = t366;

    // 0x6d3abc953b815b02: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t367;
    *(uint8_t*)0x6d3abc953b815ade = t367;

    // 0x6d3abc953b815b04: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t368;
    *(uint8_t*)0x6d3abc953b815ade = t368;

    // 0x6d3abc953b815b06: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t369;
    *(uint8_t*)0x6d3abc953b815ade = t369;

    // 0x6d3abc953b815b08: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t370;
    *(uint8_t*)0x6d3abc953b815ade = t370;

    // 0x6d3abc953b815b0a: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t371;
    *(uint8_t*)0x6d3abc953b815ade = t371;

    // 0x6d3abc953b815b0c: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t372;
    *(uint8_t*)0x6d3abc953b815ade = t372;

    // 0x6d3abc953b815b0e: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t373;
    *(uint8_t*)0x6d3abc953b815ade = t373;

    // 0x6d3abc953b815b10: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t374;
    *(uint8_t*)0x6d3abc953b815ade = t374;

    // 0x6d3abc953b815b12: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t375;
    *(uint8_t*)0x6d3abc953b815ade = t375;

    // 0x6d3abc953b815b14: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t376;
    *(uint8_t*)0x6d3abc953b815ade = t376;

    // 0x6d3abc953b815b16: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t377;
    *(uint8_t*)0x6d3abc953b815ade = t377;

    // 0x6d3abc953b815b18: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t378;
    *(uint8_t*)0x6d3abc953b815ade = t378;

    // 0x6d3abc953b815b1a: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t379;
    *(uint8_t*)0x6d3abc953b815ade = t379;

    // 0x6d3abc953b815b1c: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t380;
    *(uint8_t*)0x6d3abc953b815ade = t380;

    // 0x6d3abc953b815b1e: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t381;
    *(uint8_t*)0x6d3abc953b815ade = t381;

    // 0x6d3abc953b815b20: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t382;
    *(uint8_t*)0x6d3abc953b815ade = t382;

    // 0x6d3abc953b815b22: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t383;
    *(uint8_t*)0x6d3abc953b815ade = t383;

    // 0x6d3abc953b815b24: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t384;
    *(uint8_t*)0x6d3abc953b815ade = t384;

    // 0x6d3abc953b815b26: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t385;
    *(uint8_t*)0x6d3abc953b815ade = t385;

    // 0x6d3abc953b815b28: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t386;
    *(uint8_t*)0x6d3abc953b815ade = t386;

    // 0x6d3abc953b815b2a: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t387;
    *(uint8_t*)0x6d3abc953b815ade = t387;

    // 0x6d3abc953b815b2c: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t388;
    *(uint8_t*)0x6d3abc953b815ade = t388;

    // 0x6d3abc953b815b2e: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t389;
    *(uint8_t*)0x6d3abc953b815ade = t389;

    // 0x6d3abc953b815b30: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t390;
    *(uint8_t*)0x6d3abc953b815ade = t390;

    // 0x6d3abc953b815b32: add byte ptr [rax], al
    *(uint8_t*)0x6d3abc953b815ade = t391;
    *(uint8_t*)0x6d3abc953b815ade = t391;
```
