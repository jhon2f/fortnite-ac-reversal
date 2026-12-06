# Devirtualized pseudocode — chain driver_140446330

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140446330` |
| seed | `0x6d05423c5173755e` |
| insns_emulated | `4000` |
| expected_insns | `707` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d3d1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 680 |
| raw mem_writes | 7402 |
| stmts after lifting | 8082 |
| constant-only writes before fold | 7375 |
| constant-only writes after fold  | 7375 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 6860 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d3d3
```

## CSE common sub-expressions

```
    t1 = (v3568 ^ v3566)
    t2 = (v3572 * v3566)
    t3 = (v3583 >> 0x3c)
    t4 = (v3592 >> 0x20)
    t5 = (v3594 >> (zext<64>(extract<7:0>(v3585)) & 0x3f))
    t6 = (v3601 ^ v3579)
    t7 = (v3617 ^ v3615)
    t8 = (v3619 * v3615)
    t9 = (v3630 >> 0x3c)
   t10 = (v3639 >> 0x20)
   t11 = (v3641 >> (zext<64>(extract<7:0>(v3632)) & 0x3f))
   t12 = (v3608 * v3566)
   t13 = (v3648 ^ v3626)
   t14 = (v3659 * v3615)
   t15 = (v3666 ^ v3655)
   t16 = (v3679 ^ v3677)
   t17 = (v3692 * v3677)
   t18 = (v3703 >> 0x3c)
   t19 = (v3712 >> 0x20)
   t20 = (v3714 >> (zext<64>(extract<7:0>(v3705)) & 0x3f))
   t21 = (v3728 ^ v3670)
   t22 = (v3721 ^ v3699)
   t23 = (v3737 * v3677)
   t24 = (v3744 ^ v3655)
   t25 = (v3755 ^ v3748)
   t26 = (v3757 | v3730)
   t27 = (v3773 ^ v3771)
   t28 = (v3775 * v3771)
   t29 = (v3786 >> 0x3c)
   t30 = (v3795 >> 0x20)
   t31 = (v3797 >> (zext<64>(extract<7:0>(v3788)) & 0x3f))
   t32 = (v3804 ^ v3782)
   t33 = (v3811 * v3771)
   t34 = (v3818 ^ v3655)
   t35 = (v3829 ^ v3822)
   t36 = (v3831 | v3764)
   t37 = concat(0x0, ((v3850 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4052)
   t39 = (v4218 ^ v4216)
   t40 = (v4222 * v4216)
   t41 = (v4233 >> 0x3c)
   t42 = (v4242 >> 0x20)
   t43 = (v4244 >> (zext<64>(extract<7:0>(v4235)) & 0x3f))
   t44 = (v4251 ^ v4229)
   t45 = (v4269 ^ v4267)
   t46 = (v4271 * v4267)
   t47 = (v4282 >> 0x3c)
   t48 = (v4291 >> 0x20)
   t49 = (v4293 >> (zext<64>(extract<7:0>(v4284)) & 0x3f))
   t50 = (v4265 * v4216)
   t51 = (v4300 ^ v4278)
   t52 = (v4311 * v4267)
   t53 = (v4318 ^ v4307)
   t54 = (v4342 ^ v4329)
   t55 = (v4344 * v4329)
   t56 = (v4355 >> 0x3c)
   t57 = (v4364 >> 0x20)
   t58 = (v4366 >> (zext<64>(extract<7:0>(v4357)) & 0x3f))
   t59 = (v4380 ^ v4322)
   t60 = (v4373 ^ v4351)
   t61 = (v4389 * v4329)
   t62 = (v4396 ^ v4307)
   t63 = (v4418 ^ v4400)
   t64 = (v4420 | v4382)
   t65 = concat(extract<63:8>(v4436), ((v4441 == 1) ? 0x1 : 0x0))
   t66 = concat(extract<63:8>(v4436), 0x0)
   t67 = (v4454 ^ v4452)
   t68 = (v4456 * v4452)
   t69 = (v4467 >> 0x3c)
   t70 = (v4476 >> 0x20)
   t71 = (v4478 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t72 = (v4485 ^ v4463)
   t73 = (v4492 * v4452)
   t74 = (v4499 ^ v4307)
   t75 = concat(0x0, ((v4518 == 1) ? 0x1 : 0x0))
   t76 = (v4623 | v4630)
   t77 = (v4664 * v4646)
   t78 = (v4674 ^ v4672)
   t79 = (v4676 * v4672)
   t80 = (v4687 >> 0x3c)
   t81 = (v4696 >> 0x20)
   t82 = (v4698 >> (zext<64>(extract<7:0>(v4689)) & 0x3f))
   t83 = (v4712 + v4666)
   t84 = (v4705 ^ v4683)
   t85 = (v4724 * v4672)
   t86 = (v4737 ^ v4735)
   t87 = (v4739 * v4735)
   t88 = (v4750 >> 0x3c)
   t89 = (v4759 >> 0x20)
   t90 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
   t91 = (v4768 ^ v4746)
   t92 = (v4775 * v4735)
   t93 = (v4782 ^ v4731)
   t94 = (v4795 ^ v4793)
   t95 = (v4797 * v4793)
   t96 = (v4808 >> 0x3c)
   t97 = (v4817 >> 0x20)
   t98 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
   t99 = (v4833 + v4786)
  t100 = (v4826 ^ v4804)
  t101 = (v4843 * v4793)
  t102 = (v4850 ^ v4731)
  t103 = (v4863 ^ v4861)
  t104 = (v4876 * v4861)
  t105 = (v4887 >> 0x3c)
  t106 = (v4896 >> 0x20)
  t107 = (v4898 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
  t108 = (v4912 ^ v4854)
  t109 = (v4905 ^ v4883)
  t110 = (v4921 * v4861)
  t111 = (v4722 * v2403)
  t112 = (v4928 ^ v4731)
  t113 = (v4954 ^ v4947)
  t114 = (v4956 | v4914)
  t115 = concat(0x0, ((v4975 == 1) ? 0x1 : 0x0))
  t116 = (v4981 ^ v4979)
  t117 = (v4983 * v4979)
  t118 = (v4994 >> 0x3c)
  t119 = (v5003 >> 0x20)
  t120 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
  t121 = (v5012 ^ v4990)
  t122 = (v5098 * v4979)
  t123 = (v5105 ^ v4731)
  t124 = concat(0x0, ((v5131 == 1) ? 0x1 : 0x0))
  t125 = (v5137 ^ v5135)
  t126 = (v5139 * v5135)
  t127 = (v5150 >> 0x3c)
  t128 = (v5159 >> 0x20)
  t129 = (v5161 >> (zext<64>(extract<7:0>(v5152)) & 0x3f))
  t130 = zext<?>(v5175)
  t131 = (v5168 ^ v5146)
  t132 = (v5192 * v5135)
  t133 = (v5199 ^ v3655)
  t134 = (v4835 * v5176)
  t135 = (v5229 - v5223)
  t136 = (v5239 + v5223)
  t137 = (v5210 - v5245)
  t138 = (v5253 + v5261)
  t139 = (v5263 * v4630)
  t140 = (v5271 + v5245)
  t141 = (v5341 - v5315)
  t142 = (v5334 - v5315)
  t143 = (v5390 - v5351)
  t144 = (v5406 + v5398)
  t145 = (v5422 + v5315)
  t146 = (v5176 * v5432)
  t147 = (v5432 - v5424)
  t148 = (v5440 + 0x8230a)
  t149 = (v5458 ^ v5456)
  t150 = (v5460 * v5456)
  t151 = (v5471 >> 0x3c)
  t152 = (v5480 >> 0x20)
  t153 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
  t154 = (v5489 ^ v5467)
  t155 = (v5500 * v5456)
  t156 = (v5507 ^ v4307)
  t157 = (v5511 - v5315)
  t158 = (v5518 - v5351)
  t159 = (v5550 + v5542)
  t160 = (v5424 + v5031)
  t161 = (v5572 + v5580)
  t162 = (v5616 - v5614)
  t163 = (v5678 * v5680)
  t164 = (v5709 * v4646)
  t165 = (v5715 + v5711)
  t166 = (v5717 * v2792)
  t167 = (v5740 * v5742)
  t168 = (v5363 + v5203)
  t169 = (v5872 * v5781)
  t170 = (v5888 + v5436)
  t171 = (v5436 - v5898)
  t172 = (v5880 * v5902)
  t173 = (v5902 - v5910)
  t174 = (v5933 + v5925)
  t175 = (v5925 - v5943)
  t176 = (v5947 + v5955)
  t177 = (v5957 + 0x1febe)
  t178 = (v5973 + v5981)
  t179 = (v6048 - v5886)
  t180 = (v6058 + v6050)
  t181 = (v6072 + v5886)
  t182 = (v6088 + v6080)
  t183 = (v5434 * v6117)
  t184 = (v6119 + v2794)
  t185 = (v6123 + v5898)
  t186 = (v6131 + v5910)
  t187 = (v6139 + v5943)
  t188 = (v6171 + v6163)
  t189 = (v6173 + v5590)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v3570)
  t275 = extract<55:48>(v3570)
  t276 = extract<47:40>(v3570)
  t277 = extract<39:32>(v3570)
  t278 = extract<31:24>(v3570)
  t279 = extract<23:16>(v3570)
  t280 = extract<15:8>(v3570)
  t281 = (extract<31:0>(v3854) & 0x1)
  t282 = extract<63:56>(v4053)
  t283 = extract<55:48>(v4053)
  t284 = extract<47:40>(v4053)
  t285 = extract<39:32>(v4053)
  t286 = extract<31:24>(v4052)
  t287 = extract<23:16>(v4052)
  t288 = extract<15:8>(v4052)
  t289 = extract<63:56>(v4220)
  t290 = extract<55:48>(v4220)
  t291 = extract<47:40>(v4220)
  t292 = extract<39:32>(v4220)
  t293 = extract<31:24>(v4220)
  t294 = extract<23:16>(v4220)
  t295 = extract<15:8>(v4220)
  t296 = extract<63:56>(v4307)
  t297 = extract<55:48>(v4307)
  t298 = extract<47:40>(v4307)
  t299 = extract<39:32>(v4307)
  t300 = extract<31:24>(v4307)
  t301 = extract<23:16>(v4307)
  t302 = extract<15:8>(v4307)
  t303 = (v4503 - v4510)
  t304 = extract<63:56>(v4646)
  t305 = extract<55:48>(v4646)
  t306 = extract<47:40>(v4646)
  t307 = extract<39:32>(v4646)
  t308 = extract<31:24>(v4646)
  t309 = extract<23:16>(v4646)
  t310 = extract<15:8>(v4646)
  t311 = extract<63:56>(v4670)
  t312 = extract<55:48>(v4670)
  t313 = extract<47:40>(v4670)
  t314 = extract<39:32>(v4670)
  t315 = extract<31:24>(v4670)
  t316 = extract<23:16>(v4670)
  t317 = extract<15:8>(v4670)
  t318 = extract<63:56>(v4932)
  t319 = extract<55:48>(v4932)
  t320 = extract<47:40>(v4932)
  t321 = extract<39:32>(v4932)
  t322 = extract<31:24>(v4932)
  t323 = extract<23:16>(v4932)
  t324 = extract<15:8>(v4932)
  t325 = extract<63:56>(v5044)
  t326 = extract<55:48>(v5044)
  t327 = extract<47:40>(v5044)
  t328 = extract<39:32>(v5044)
  t329 = extract<31:24>(v5044)
  t330 = extract<23:16>(v5044)
  t331 = extract<15:8>(v5044)
  t332 = extract<63:56>(v5057)
  t333 = extract<55:48>(v5057)
  t334 = extract<47:40>(v5057)
  t335 = extract<39:32>(v5057)
  t336 = extract<31:24>(v5057)
  t337 = extract<23:16>(v5057)
  t338 = extract<15:8>(v5057)
  t339 = extract<63:56>(v5070)
  t340 = extract<55:48>(v5070)
  t341 = extract<47:40>(v5070)
  t342 = extract<39:32>(v5070)
  t343 = extract<31:24>(v5070)
  t344 = extract<23:16>(v5070)
  t345 = extract<15:8>(v5070)
  t346 = (v5109 - v5116)
  t347 = (extract<31:0>(v5133) & extract<31:0>(v4977))
  t348 = extract<63:56>(v5203)
  t349 = extract<55:48>(v5203)
  t350 = extract<47:40>(v5203)
  t351 = extract<39:32>(v5203)
  t352 = extract<31:24>(v5203)
  t353 = extract<23:16>(v5203)
  t354 = extract<15:8>(v5203)
  t355 = extract<63:56>(v5590)
  t356 = extract<55:48>(v5590)
  t357 = extract<47:40>(v5590)
  t358 = extract<39:32>(v5590)
  t359 = extract<31:24>(v5590)
  t360 = extract<23:16>(v5590)
  t361 = extract<15:8>(v5590)
  t362 = extract<63:56>(v5646)
  t363 = extract<55:48>(v5646)
  t364 = extract<47:40>(v5646)
  t365 = extract<39:32>(v5646)
  t366 = extract<31:24>(v5646)
  t367 = extract<23:16>(v5646)
  t368 = extract<15:8>(v5646)
  t369 = extract<63:56>(v5690)
  t370 = extract<55:48>(v5690)
  t371 = extract<47:40>(v5690)
  t372 = extract<39:32>(v5690)
  t373 = extract<31:24>(v5690)
  t374 = extract<23:16>(v5690)
  t375 = extract<15:8>(v5690)
  t376 = extract<63:56>(v5725)
  t377 = extract<55:48>(v5725)
  t378 = extract<47:40>(v5725)
  t379 = extract<39:32>(v5725)
  t380 = extract<31:24>(v5725)
  t381 = extract<23:16>(v5725)
  t382 = extract<15:8>(v5725)
  t383 = extract<63:56>(v5752)
  t384 = extract<55:48>(v5752)
  t385 = extract<47:40>(v5752)
  t386 = extract<39:32>(v5752)
  t387 = extract<31:24>(v5752)
  t388 = extract<23:16>(v5752)
  t389 = extract<15:8>(v5752)
  t390 = extract<63:56>(v5910)
  t391 = extract<55:48>(v5910)
  t392 = extract<47:40>(v5910)
  t393 = extract<39:32>(v5910)
  t394 = extract<31:24>(v5910)
  t395 = extract<23:16>(v5910)
  t396 = extract<15:8>(v5910)
  t397 = extract<63:56>(v6029)
  t398 = extract<55:48>(v6029)
  t399 = extract<47:40>(v6029)
  t400 = extract<39:32>(v6029)
  t401 = extract<31:24>(v6029)
  t402 = extract<23:16>(v6029)
  t403 = extract<15:8>(v6029)
  t404 = extract<63:56>(v6098)
  t405 = extract<55:48>(v6098)
  t406 = extract<47:40>(v6098)
  t407 = extract<39:32>(v6098)
  t408 = extract<31:24>(v6098)
  t409 = extract<23:16>(v6098)
  t410 = extract<15:8>(v6098)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f76f47: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bc2ad5: mov rbp, rsp
    rbp = v2770;

    // 0x141bc2adf: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141bc2ae7: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141bc2aef: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141bc2b1a: mov r8, rcx
    r8 = v2829;

    // 0x141bc2b35: mov rdx, rsi
    rdx = v2794;

    // 0x141bc2b38: mov r13, rsi
    r13 = v2794;

    // 0x141bc2b55: imul rax, r8
    rax = v2888;

    // 0x141bc2b5c: mov rdx, rax
    rdx = v2900;

    // 0x141bc2b99: mov rcx, rdi
    rcx = v2792;

    // 0x141bc2b9f: mov r8, rdx
    r8 = v2908;

    // 0x141bc2bb6: imul rdx, r15
    rdx = v3001;

    // 0x141bc2bba: mov rbx, rdx
    rbx = v3009;

    // 0x141bc2bdd: mov rdx, rdi
    rdx = v2792;

    // 0x141bc2bf5: mov rsi, rdx
    rsi = v3091;

    // 0x141bc2bff: mov rsi, rdi
    rsi = v2792;

    // 0x141bc2c2b: add rdx, rax
    rdx = v3166;

    // 0x141bc2c2e: mov r8, rdx
    r8 = v3174;

    // 0x141bc2c31: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x141bc2c3d: mov rcx, r11
    rcx = v3184;

    // 0x141bc2c4e: mov rax, rcx
    rax = v3199;

    // 0x141bc2c54: mov rsi, rax
    rsi = v3210;

    // 0x141bc2c92: add rax, rsi
    rax = v3215;

    // 0x141bc2ca1: lea rbx, [rax + rsi]
    rbx = v3298;

    // 0x141bc2cb2: add rsi, rsi
    rsi = v3304;

    // 0x141bc2cb5: mov rdi, rbx
    rdi = v3300;

    // 0x141bc2cb8: sub rbx, rsi
    rbx = v3300;

    // 0x141bc2cbb: mov rsi, rax
    rsi = v3282;

    // 0x141bc2cd1: mov r8, rax
    r8 = v3282;

    // 0x141bc2d05: mov rax, rdx
    rax = v3438;

    // 0x141bc2d18: imul rdx, r15
    rdx = v3468;

    // 0x141bc2d53: add rax, rsi
    rax = v3533;

    // 0x141bc2d5a: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141bc2d6c: mov rdx, rcx
    rdx = v3564;

    // 0x141bc2d6f: mov r8, rcx
    r8 = v3564;

    // 0x141bc2d72: xor rdx, rax
    rdx = t1;

    // 0x141bc2d75: imul rdx, rax
    rdx = t2;

    // 0x141bc2d79: mov rcx, rdx
    rcx = v3579;

    // 0x141bc2d7c: shr rcx, 0x3c
    rcx = t3;

    // 0x141bc2d80: mov r13, rdx
    r13 = v3579;

    // 0x141bc2d83: shr r13, 0x20
    r13 = t4;

    // 0x141bc2d87: shr r13, cl
    r13 = t5;

    // 0x141bc2d8a: xor r13, rdx
    r13 = t6;

    // 0x141bc2d97: mov rdi, r8
    rdi = v3570;

    // 0x141bc2d9a: xor rdi, rsi
    rdi = t7;

    // 0x141bc2d9d: imul rdi, rsi
    rdi = t8;

    // 0x141bc2da1: mov rcx, rdi
    rcx = v3626;

    // 0x141bc2da4: shr rcx, 0x3c
    rcx = t9;

    // 0x141bc2da8: mov rdx, rdi
    rdx = v3626;

    // 0x141bc2dab: shr rdx, 0x20
    rdx = t10;

    // 0x141bc2daf: shr rdx, cl
    rdx = t11;

    // 0x141bc2db2: imul r13, rax
    r13 = t12;

    // 0x141bc2db6: xor rdx, rdi
    rdx = t13;

    // 0x141bc2db9: imul rdx, rsi
    rdx = t14;

    // 0x141bc2dbd: xor rdx, r13
    rdx = t15;

    // 0x141bc2dca: mov rsi, r8
    rsi = v3570;

    // 0x141bc2dd1: xor rsi, rax
    rsi = t16;

    // 0x141bc2dd4: imul rsi, rax
    rsi = t17;

    // 0x141bc2dd8: mov rcx, rsi
    rcx = v3699;

    // 0x141bc2ddb: shr rcx, 0x3c
    rcx = t18;

    // 0x141bc2ddf: mov rdi, rsi
    rdi = v3699;

    // 0x141bc2de2: shr rdi, 0x20
    rdi = t19;

    // 0x141bc2de6: shr rdi, cl
    rdi = t20;

    // 0x141bc2df3: xor rcx, rdx
    rcx = t21;

    // 0x141bc2df6: xor rdi, rsi
    rdi = t22;

    // 0x141bc2df9: imul rdi, rax
    rdi = t23;

    // 0x141bc2dfd: xor rdi, r13
    rdi = t24;

    // 0x141bc2e0a: xor rax, rdi
    rax = t25;

    // 0x141bc2e0d: or rax, rcx
    rax = t26;

    // 0x141bc2e1a: mov rsi, r8
    rsi = v3570;

    // 0x141bc2e1d: xor rsi, rdx
    rsi = t27;

    // 0x141bc2e20: imul rsi, rdx
    rsi = t28;

    // 0x141bc2e24: mov rcx, rsi
    rcx = v3782;

    // 0x141bc2e27: shr rcx, 0x3c
    rcx = t29;

    // 0x141bc2e2b: mov rdi, rsi
    rdi = v3782;

    // 0x141bc2e2e: shr rdi, 0x20
    rdi = t30;

    // 0x141bc2e32: shr rdi, cl
    rdi = t31;

    // 0x141bc2e35: xor rdi, rsi
    rdi = t32;

    // 0x141bc2e38: imul rdi, rdx
    rdi = t33;

    // 0x141bc2e3c: xor rdi, r13
    rdi = t34;

    // 0x141bc2e49: xor rcx, rdi
    rcx = t35;

    // 0x141bc2e4e: or rcx, rax
    rcx = t36;

    // 0x141bc2e51: sete dl
    rdx = t37;

    // 0x141bc2e54: mov r8, rdx
    r8 = v3852;

    // 0x141bc2e61: mov rdx, r11
    rdx = v3184;

    // 0x141bc2e64: xor rdx, rax
    rdx = v3856;

    // 0x141bc2e6b: mov rcx, rdx
    rcx = v3867;

    // 0x141bc2e72: mov rbx, rdx
    rbx = v3867;

    // 0x141bc2e8d: mov rdx, r11
    rdx = v3184;

    // 0x141bc2e90: xor rdx, rax
    rdx = v3907;

    // 0x141bc2e97: mov rcx, rdx
    rcx = v3918;

    // 0x141bc2e9e: mov rsi, rdx
    rsi = v3918;

    // 0x141bc2ec9: mov rsi, r11
    rsi = v3184;

    // 0x141bc2ed0: xor rsi, rax
    rsi = v3974;

    // 0x141bc2ed7: mov rcx, rsi
    rcx = v3996;

    // 0x141bc2ede: mov rdi, rsi
    rdi = v3996;

    // 0x141bc2eff: and r8d, dword ptr [rbp - 0x20]
    r8 = t38;

    // 0x141bc2f29: mov rdi, r11
    rdi = v3184;

    // 0x141bc2f2c: xor rdi, rsi
    rdi = v4113;

    // 0x141bc2f33: mov rcx, rdi
    rcx = v4124;

    // 0x141bc2f3a: mov r8, rdi
    r8 = v4124;

    // 0x141bc2f72: mov r11, qword ptr [rbp - 0x40]
    r11 = v2673;

    // 0x141bc2f76: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x141bc2f87: mov rsi, rcx
    rsi = v4214;

    // 0x141bc2f8a: mov r8, rcx
    r8 = v4214;

    // 0x141bc2f8d: xor rsi, rdx
    rsi = t39;

    // 0x141bc2f90: imul rsi, rdx
    rsi = t40;

    // 0x141bc2f94: mov rcx, rsi
    rcx = v4229;

    // 0x141bc2f97: shr rcx, 0x3c
    rcx = t41;

    // 0x141bc2f9b: mov rdi, rsi
    rdi = v4229;

    // 0x141bc2f9e: shr rdi, 0x20
    rdi = t42;

    // 0x141bc2fa2: shr rdi, cl
    rdi = t43;

    // 0x141bc2fa5: xor rdi, rsi
    rdi = t44;

    // 0x141bc2fa8: mov r9, rdi
    r9 = v4258;

    // 0x141bc2fb5: mov r15, r8
    r15 = v4220;

    // 0x141bc2fb8: xor r15, rdi
    r15 = t45;

    // 0x141bc2fbb: imul r15, rdi
    r15 = t46;

    // 0x141bc2fbf: mov rcx, r15
    rcx = v4278;

    // 0x141bc2fc2: shr rcx, 0x3c
    rcx = t47;

    // 0x141bc2fc6: mov rsi, r15
    rsi = v4278;

    // 0x141bc2fc9: shr rsi, 0x20
    rsi = t48;

    // 0x141bc2fcd: shr rsi, cl
    rsi = t49;

    // 0x141bc2fd0: imul r9, rdx
    r9 = t50;

    // 0x141bc2fd4: xor rsi, r15
    rsi = t51;

    // 0x141bc2fd7: imul rsi, rdi
    rsi = t52;

    // 0x141bc2fdb: xor rsi, r9
    rsi = t53;

    // 0x141bc2fef: mov rdi, r8
    rdi = v4220;

    // 0x141bc2ff2: xor rdi, rdx
    rdi = t54;

    // 0x141bc2ff5: imul rdi, rdx
    rdi = t55;

    // 0x141bc2ff9: mov rcx, rdi
    rcx = v4351;

    // 0x141bc2ffc: shr rcx, 0x3c
    rcx = t56;

    // 0x141bc3000: mov r15, rdi
    r15 = v4351;

    // 0x141bc3003: shr r15, 0x20
    r15 = t57;

    // 0x141bc3007: shr r15, cl
    r15 = t58;

    // 0x141bc3014: xor rcx, rsi
    rcx = t59;

    // 0x141bc3017: xor r15, rdi
    r15 = t60;

    // 0x141bc301a: imul r15, rdx
    r15 = t61;

    // 0x141bc301e: xor r15, r9
    r15 = t62;

    // 0x141bc3032: xor rsi, r15
    rsi = t63;

    // 0x141bc303b: or rsi, rcx
    rsi = t64;

    // 0x141bc303e: sete sil
    rsi = t65;

    // 0x141bc3042: and sil, r14b
    rsi = t66;

    // 0x141bc304f: mov r14, r8
    r14 = v4220;

    // 0x141bc3052: xor r14, rdi
    r14 = t67;

    // 0x141bc3055: imul r14, rdi
    r14 = t68;

    // 0x141bc3059: mov rcx, r14
    rcx = v4463;

    // 0x141bc305c: shr rcx, 0x3c
    rcx = t69;

    // 0x141bc3060: mov r15, r14
    r15 = v4463;

    // 0x141bc3063: shr r15, 0x20
    r15 = t70;

    // 0x141bc3067: shr r15, cl
    r15 = t71;

    // 0x141bc306a: xor r15, r14
    r15 = t72;

    // 0x141bc306d: imul r15, rdi
    r15 = t73;

    // 0x141bc3071: xor r15, r9
    r15 = t74;

    // 0x141bc3086: sete dil
    rdi = t75;

    // 0x141bc30a1: mov rcx, rdi
    rcx = v4526;

    // 0x141bc30a4: or rcx, rdx
    rcx = v4544;

    // 0x141bc30a7: mov rdx, rcx
    rdx = v4559;

    // 0x141bc30b7: mov r14, r11
    r14 = v4212;

    // 0x141bc30ce: or rcx, rax
    rcx = v4610;

    // 0x141bc30d1: mov r15, qword ptr [rbp - 0x28]
    r15 = v4053;

    // 0x141bc30d5: or rcx, r15
    rcx = t76;

    // 0x141bc30d8: or rcx, rdx
    rcx = v4632;

    // 0x141bc30db: or rcx, r12
    rcx = v4639;

    // 0x141bc30ef: imul rax, rcx
    rax = t77;

    // 0x141bc30f3: mov r8, qword ptr [r11 + 0x158]
    r8 = v2059;

    // 0x141bc3104: mov rdi, r8
    rdi = v4670;

    // 0x141bc3107: xor rdi, rsi
    rdi = t78;

    // 0x141bc310a: imul rdi, rsi
    rdi = t79;

    // 0x141bc310e: mov rcx, rdi
    rcx = v4683;

    // 0x141bc3111: shr rcx, 0x3c
    rcx = t80;

    // 0x141bc3115: mov rdx, rdi
    rdx = v4683;

    // 0x141bc3118: shr rdx, 0x20
    rdx = t81;

    // 0x141bc311c: shr rdx, cl
    rdx = t82;

    // 0x141bc3129: add rcx, rax
    rcx = t83;

    // 0x141bc312c: mov r11, rcx
    r11 = v4714;

    // 0x141bc312f: xor rdx, rdi
    rdx = t84;

    // 0x141bc3132: imul rdx, rsi
    rdx = t85;

    // 0x141bc3140: mov rsi, r8
    rsi = v4670;

    // 0x141bc3143: xor rsi, rax
    rsi = t86;

    // 0x141bc3146: imul rsi, rax
    rsi = t87;

    // 0x141bc314a: mov rcx, rsi
    rcx = v4746;

    // 0x141bc314d: shr rcx, 0x3c
    rcx = t88;

    // 0x141bc3151: mov rdi, rsi
    rdi = v4746;

    // 0x141bc3154: shr rdi, 0x20
    rdi = t89;

    // 0x141bc3158: shr rdi, cl
    rdi = t90;

    // 0x141bc315b: xor rdi, rsi
    rdi = t91;

    // 0x141bc315e: imul rdi, rax
    rdi = t92;

    // 0x141bc3162: xor rdi, rdx
    rdi = t93;

    // 0x141bc316f: mov rax, r8
    rax = v4670;

    // 0x141bc3172: xor rax, r9
    rax = t94;

    // 0x141bc3175: imul rax, r9
    rax = t95;

    // 0x141bc3179: mov rcx, rax
    rcx = v4804;

    // 0x141bc317c: shr rcx, 0x3c
    rcx = t96;

    // 0x141bc3180: mov rsi, rax
    rsi = v4804;

    // 0x141bc3183: shr rsi, 0x20
    rsi = t97;

    // 0x141bc3187: shr rsi, cl
    rsi = t98;

    // 0x141bc3194: add r10, rdi
    r10 = t99;

    // 0x141bc3197: xor rsi, rax
    rsi = t100;

    // 0x141bc319a: imul rsi, r9
    rsi = t101;

    // 0x141bc319e: xor rsi, rdx
    rsi = t102;

    // 0x141bc31ab: mov rdi, r8
    rdi = v4670;

    // 0x141bc31b2: xor rdi, rax
    rdi = t103;

    // 0x141bc31b5: imul rdi, rax
    rdi = t104;

    // 0x141bc31b9: mov rcx, rdi
    rcx = v4883;

    // 0x141bc31bc: shr rcx, 0x3c
    rcx = t105;

    // 0x141bc31c0: mov r9, rdi
    r9 = v4883;

    // 0x141bc31c3: shr r9, 0x20
    r9 = t106;

    // 0x141bc31c7: shr r9, cl
    r9 = t107;

    // 0x141bc31d4: xor rcx, rsi
    rcx = t108;

    // 0x141bc31d7: xor r9, rdi
    r9 = t109;

    // 0x141bc31da: imul r9, rax
    r9 = t110;

    // 0x141bc31de: imul r11, qword ptr [r14 + 0x150]
    r11 = t111;

    // 0x141bc31ed: xor r9, rdx
    r9 = t112;

    // 0x141bc31fa: xor rax, r9
    rax = t113;

    // 0x141bc31ff: or rax, rcx
    rax = t114;

    // 0x141bc3202: sete dil
    rdi = t115;

    // 0x141bc3210: mov rsi, r8
    rsi = v4670;

    // 0x141bc3213: xor rsi, rax
    rsi = t116;

    // 0x141bc3216: imul rsi, rax
    rsi = t117;

    // 0x141bc321a: mov rcx, rsi
    rcx = v4990;

    // 0x141bc321d: shr rcx, 0x3c
    rcx = t118;

    // 0x141bc3221: mov r9, rsi
    r9 = v4990;

    // 0x141bc3224: shr r9, 0x20
    r9 = t119;

    // 0x141bc3228: shr r9, cl
    r9 = t120;

    // 0x141bc322b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2908;

    // 0x141bc322f: mov r11, qword ptr [rbp - 0x38]
    r11 = v3009;

    // 0x141bc3236: mov r11, qword ptr [r14]
    r11 = v2710;

    // 0x141bc323d: mov r8, qword ptr [r14 + 8]
    r8 = v2048;

    // 0x141bc3245: mov r8, qword ptr [r14 + 0x30]
    r8 = v2050;

    // 0x141bc324d: mov r8, qword ptr [r14 + 0xe8]
    r8 = v2051;

    // 0x141bc3258: mov r11, qword ptr [rbp - 0x30]
    r11 = v3545;

    // 0x141bc325c: mov r8, qword ptr [rbp - 0x78]
    r8 = v3242;

    // 0x141bc3264: xor r9, rsi
    r9 = t121;

    // 0x141bc3267: imul r9, rax
    r9 = t122;

    // 0x141bc326b: xor r9, rdx
    r9 = t123;

    // 0x141bc327e: sete r11b
    r11 = t124;

    // 0x141bc328c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3570;

    // 0x141bc3290: xor rdx, rax
    rdx = t125;

    // 0x141bc3293: imul rdx, rax
    rdx = t126;

    // 0x141bc3297: mov rcx, rdx
    rcx = v5146;

    // 0x141bc329a: shr rcx, 0x3c
    rcx = t127;

    // 0x141bc329e: mov rsi, rdx
    rsi = v5146;

    // 0x141bc32a1: shr rsi, 0x20
    rsi = t128;

    // 0x141bc32a5: shr rsi, cl
    rsi = t129;

    // 0x141bc32a8: and r11d, edi
    r11 = t130;

    // 0x141bc32ab: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2829;

    // 0x141bc32b2: xor rsi, rdx
    rsi = t131;

    // 0x141bc32b5: imul rsi, rax
    rsi = t132;

    // 0x141bc32b9: xor rsi, r13
    rsi = t133;

    // 0x141bc32bc: mov r13, rsi
    r13 = v5203;

    // 0x141bc32c3: imul r10, r11
    r10 = t134;

    // 0x141bc32d4: sub rdx, r10
    rdx = t135;

    // 0x141bc32d7: imul rdx, rax
    rdx = v5231;

    // 0x141bc32db: mov rsi, rax
    rsi = v5227;

    // 0x141bc32de: add rdx, r10
    rdx = t136;

    // 0x141bc32e1: sub r13, rdx
    r13 = t137;

    // 0x141bc32ee: add r13, r10
    r13 = t138;

    // 0x141bc32f1: imul r13, r15
    r13 = t139;

    // 0x141bc32ff: mov r8, qword ptr [rbp - 0x50]
    r8 = v3184;

    // 0x141bc3303: xor r8, rdi
    r8 = v5275;

    // 0x141bc330a: mov rcx, r8
    rcx = v5286;

    // 0x141bc3311: mov rax, r8
    rax = v5286;

    // 0x141bc331b: add r13, rdx
    r13 = t140;

    // 0x141bc3332: sub r14, r13
    r14 = t141;

    // 0x141bc3335: imul r14, qword ptr [rbp - 0x10]
    r14 = v5343;

    // 0x141bc3344: imul rcx, rsi
    rcx = v5355;

    // 0x141bc3348: mov r15, rsi
    r15 = v5243;

    // 0x141bc3355: sub rax, r13
    rax = t142;

    // 0x141bc3358: sub rax, r14
    rax = t143;

    // 0x141bc3365: add rdx, rax
    rdx = t144;

    // 0x141bc3368: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4194;

    // 0x141bc3370: lea rsi, [r14 + rdx]
    rsi = v5351;

    // 0x141bc3374: add rsi, r13
    rsi = t145;

    // 0x141bc3381: mov rdi, r11
    rdi = v5176;

    // 0x141bc3384: imul r11, r8
    r11 = t146;

    // 0x141bc3388: sub r8, rsi
    r8 = t147;

    // 0x141bc338b: add r8, 0x8230a
    r8 = t148;

    // 0x141bc339c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4220;

    // 0x141bc33a3: xor r12, r9
    r12 = t149;

    // 0x141bc33a6: imul r12, r9
    r12 = t150;

    // 0x141bc33aa: mov rcx, r12
    rcx = v5467;

    // 0x141bc33ad: shr rcx, 0x3c
    rcx = t151;

    // 0x141bc33b1: mov rax, r12
    rax = v5467;

    // 0x141bc33b4: shr rax, 0x20
    rax = t152;

    // 0x141bc33b8: shr rax, cl
    rax = t153;

    // 0x141bc33c3: xor rax, r12
    rax = t154;

    // 0x141bc33c6: imul rax, r9
    rax = t155;

    // 0x141bc33ca: xor rax, qword ptr [rbp - 0xb0]
    rax = t156;

    // 0x141bc33d1: sub rax, r13
    rax = t157;

    // 0x141bc33d4: sub rax, r14
    rax = t158;

    // 0x141bc33d7: sub rax, rdx
    rax = v5526;

    // 0x141bc33da: sub rax, r8
    rax = v5534;

    // 0x141bc33e7: add rdx, rax
    rdx = t159;

    // 0x141bc33f2: add rsi, qword ptr [rbp - 0x18]
    rsi = t160;

    // 0x141bc33f6: add rsi, r8
    rsi = v5564;

    // 0x141bc3403: add rsi, rax
    rsi = t161;

    // 0x141bc3406: add rsi, rdx
    rsi = v5582;

    // 0x141bc3410: or rax, qword ptr [rbp - 0xe0]
    rax = v2927;

    // 0x141bc3417: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4670;

    // 0x141bc341b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5044;

    // 0x141bc341f: sub rdx, rcx
    rdx = t162;

    // 0x141bc3422: or rax, rbx
    rax = v5416;

    // 0x141bc3425: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4559;

    // 0x141bc342c: or rax, rbx
    rax = v5633;

    // 0x141bc3433: add rax, rcx
    rax = v5614;

    // 0x141bc3436: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x141bc344d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5057;

    // 0x141bc3451: imul rax, rcx
    rax = t163;

    // 0x141bc3459: add rax, rcx
    rax = v5680;

    // 0x141bc346b: imul rax, qword ptr [rbp - 0xa8]
    rax = t164;

    // 0x141bc347d: add rdx, rax
    rdx = t165;

    // 0x141bc3480: imul rdx, qword ptr [rbp - 0xd8]
    rdx = t166;

    // 0x141bc349a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5070;

    // 0x141bc349e: imul rax, rcx
    rax = t167;

    // 0x141bc34a6: add rax, rcx
    rax = v5742;

    // 0x141bc34bf: mov r14, qword ptr [rbp - 0x50]
    r14 = v3184;

    // 0x141bc34c7: mov r13, qword ptr [rbp - 0x28]
    r13 = v4053;

    // 0x141bc34cb: mov rax, qword ptr [rbp - 0xc0]
    rax = v4592;

    // 0x141bc34d2: or rax, r13
    rax = v5781;

    // 0x141bc34e3: mov rcx, rax
    rcx = v5792;

    // 0x141bc34ea: add rcx, r8
    rcx = v5777;

    // 0x141bc34f9: add rdx, qword ptr [rbp - 0xc8]
    rdx = v3438;

    // 0x141bc3504: add rdx, rax
    rdx = v5822;

    // 0x141bc3507: add r14, rax
    r14 = v5812;

    // 0x141bc350a: mov rax, qword ptr [rbp - 0x10]
    rax = v4610;

    // 0x141bc350e: imul rdx, rax
    rdx = v5834;

    // 0x141bc3512: add rcx, rdx
    rcx = v5852;

    // 0x141bc3518: add r10, qword ptr [rbp - 0x20]
    r10 = t168;

    // 0x141bc351c: mov rdx, r13
    rdx = v5781;

    // 0x141bc351f: imul r10, r13
    r10 = t169;

    // 0x141bc3523: mov r13, r10
    r13 = v5882;

    // 0x141bc3530: add r8, r11
    r8 = t170;

    // 0x141bc3533: imul r8, r15
    r8 = v5890;

    // 0x141bc3537: sub r11, r8
    r11 = t171;

    // 0x141bc353a: imul rdx, r11
    rdx = t172;

    // 0x141bc3542: sub r11, rdx
    r11 = t173;

    // 0x141bc354f: add r10, r11
    r10 = t174;

    // 0x141bc3552: imul r10, rax
    r10 = v5935;

    // 0x141bc3556: sub r11, r10
    r11 = t175;

    // 0x141bc3563: lea rdx, [r11 + rax]
    rdx = t176;

    // 0x141bc3567: add rdx, 0x1febe
    rdx = t177;

    // 0x141bc356e: mov rax, qword ptr [rbp - 0x48]
    rax = v4194;

    // 0x141bc3576: sub r11, rdx
    r11 = v5947;

    // 0x141bc3583: add r11, r9
    r11 = t178;

    // 0x141bc358a: mov r9, rbx
    r9 = v5633;

    // 0x141bc358d: or r9, rax
    r9 = v5967;

    // 0x141bc3590: mov rbx, rax
    rbx = v5967;

    // 0x141bc3597: add r14, rcx
    r14 = v5856;

    // 0x141bc35a2: mov rax, qword ptr [rbp - 0x88]
    rax = v4932;

    // 0x141bc35bb: imul rax, r15
    rax = v6042;

    // 0x141bc35bf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5371;

    // 0x141bc35c3: sub rcx, r13
    rcx = t179;

    // 0x141bc35d0: add r9, rcx
    r9 = t180;

    // 0x141bc35db: add rax, r13
    rax = t181;

    // 0x141bc35e8: add rbx, rax
    rbx = t182;

    // 0x141bc35eb: add rbx, r9
    rbx = v6090;

    // 0x141bc3600: imul rdi, rax
    rdi = t183;

    // 0x141bc3604: add rdi, qword ptr [rbp - 0xd0]
    rdi = t184;

    // 0x141bc360b: add rdi, r8
    rdi = t185;

    // 0x141bc360e: add rdi, qword ptr [rbp - 0x28]
    rdi = t186;

    // 0x141bc3612: add rdi, r10
    rdi = t187;

    // 0x141bc3615: add rdi, rdx
    rdi = v6147;

    // 0x141bc3618: add rdi, r11
    rdi = v6155;

    // 0x141bc3625: add rax, rdi
    rax = t188;

    // 0x141bc3628: add rax, rsi
    rax = t189;

    // 0x141bc3632: pop rbp
    rbp = v2057;

    // 0x140440def: mov rsp, r12
    rsp = v5654;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5646;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5690;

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
    r9 = v5752;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6010;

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
    rbx = v6029;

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

    // 0x140440dff: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x140446347: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f76f58: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f76f69: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bc2ad4: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bc2b01: cmp r10, rax
    *(bytes<0>*)<sym> = 0x36c4686e615450bd;

    // 0x141bc2b14: cmp r10, rax
    *(bytes<0>*)<sym> = 0x36c4686e615450be;

    // 0x141bc2b1d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2829;

    // 0x141bc2b3b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x141bc2b6b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x155c0ae5296d693;

    // 0x141bc2b71: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2927;

    // 0x141bc2b85: cmp r10, rax
    *(bytes<0>*)<sym> = 0x155c0ae5296d694;

    // 0x141bc2ba2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2908;

    // 0x141bc2bbd: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3009;

    // 0x141bc2bce: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc76721362f690bee;

    // 0x141bc2be0: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x141bc2bed: cmp eax, 8
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141bc2c06: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x141bc2c39: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x141bc2c67: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3242;

    // 0x141bc2ce3: cmp rdi, r8
    *(bytes<0>*)<sym> = v3363;

    // 0x141bc2cec: cmp rdi, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc2cfe: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xb4;
    *(uint8_t*)0x7fff001fed6e = 0x73;
    *(uint8_t*)0x7fff001fed6d = 0xee;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0xc7;
    *(uint8_t*)0x7fff001fed6a = 0xc8;
    *(uint8_t*)0x7fff001fed69 = 0xba;
    *(uint64_t*)0x7fff001fed68 = v3438;

    // 0x141bc2d56: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3545;

    // 0x141bc2dcd: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t274;
    *(uint8_t*)0x7fff001fedb6 = t275;
    *(uint8_t*)0x7fff001fedb5 = t276;
    *(uint8_t*)0x7fff001fedb4 = t277;
    *(uint8_t*)0x7fff001fedb3 = t278;
    *(uint8_t*)0x7fff001fedb2 = t279;
    *(uint8_t*)0x7fff001fedb1 = t280;
    *(uint64_t*)0x7fff001fedb0 = v3570;

    // 0x141bc2ecc: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3184;

    // 0x141bc2eff: and r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t281;

    // 0x141bc2f03: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t282;
    *(uint8_t*)0x7fff001fee0e = t283;
    *(uint8_t*)0x7fff001fee0d = t284;
    *(uint8_t*)0x7fff001fee0c = t285;
    *(uint8_t*)0x7fff001fee0b = t286;
    *(uint8_t*)0x7fff001fee0a = t287;
    *(uint8_t*)0x7fff001fee09 = t288;
    *(uint64_t*)0x7fff001fee08 = v4053;

    // 0x141bc2f0c: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x3a;

    // 0x141bc2f12: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x9e;
    *(uint8_t*)0x7fff001fedde = 0x5c;
    *(uint8_t*)0x7fff001feddd = 0x3c;
    *(uint8_t*)0x7fff001feddc = 0x42;
    *(uint8_t*)0x7fff001feddb = 0xc5;
    *(uint8_t*)0x7fff001fedda = 0x2d;
    *(uint8_t*)0x7fff001fedd9 = 0xf6;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x141bc2f5b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe1650b8c7f8a68de;

    // 0x141bc2f6e: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4194;

    // 0x141bc2fe8: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t289;
    *(uint8_t*)0x7fff001fed7e = t290;
    *(uint8_t*)0x7fff001fed7d = t291;
    *(uint8_t*)0x7fff001fed7c = t292;
    *(uint8_t*)0x7fff001fed7b = t293;
    *(uint8_t*)0x7fff001fed7a = t294;
    *(uint8_t*)0x7fff001fed79 = t295;
    *(uint64_t*)0x7fff001fed78 = v4220;

    // 0x141bc3021: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t296;
    *(uint8_t*)0x7fff001fed86 = t297;
    *(uint8_t*)0x7fff001fed85 = t298;
    *(uint8_t*)0x7fff001fed84 = t299;
    *(uint8_t*)0x7fff001fed83 = t300;
    *(uint8_t*)0x7fff001fed82 = t301;
    *(uint8_t*)0x7fff001fed81 = t302;
    *(uint64_t*)0x7fff001fed80 = v4307;

    // 0x141bc307e: cmp r15, rcx
    *(bytes<0>*)<sym> = t303;

    // 0x141bc3090: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4526;

    // 0x141bc309a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4544;

    // 0x141bc30aa: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4559;

    // 0x141bc30c0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4592;

    // 0x141bc30ca: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4610;

    // 0x141bc30de: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t304;
    *(uint8_t*)0x7fff001fed8e = t305;
    *(uint8_t*)0x7fff001fed8d = t306;
    *(uint8_t*)0x7fff001fed8c = t307;
    *(uint8_t*)0x7fff001fed8b = t308;
    *(uint8_t*)0x7fff001fed8a = t309;
    *(uint8_t*)0x7fff001fed89 = t310;
    *(uint64_t*)0x7fff001fed88 = v4646;

    // 0x141bc31ae: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t311;
    *(uint8_t*)0x7fff001fedc6 = t312;
    *(uint8_t*)0x7fff001fedc5 = t313;
    *(uint8_t*)0x7fff001fedc4 = t314;
    *(uint8_t*)0x7fff001fedc3 = t315;
    *(uint8_t*)0x7fff001fedc2 = t316;
    *(uint8_t*)0x7fff001fedc1 = t317;
    *(uint64_t*)0x7fff001fedc0 = v4670;

    // 0x141bc31e6: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t318;
    *(uint8_t*)0x7fff001fedae = t319;
    *(uint8_t*)0x7fff001fedad = t320;
    *(uint8_t*)0x7fff001fedac = t321;
    *(uint8_t*)0x7fff001fedab = t322;
    *(uint8_t*)0x7fff001fedaa = t323;
    *(uint8_t*)0x7fff001feda9 = t324;
    *(uint64_t*)0x7fff001feda8 = v4932;

    // 0x141bc3239: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x68;
    *(uint8_t*)0x7fff001fee1e = 0x84;
    *(uint8_t*)0x7fff001fee1d = 0xd7;
    *(uint8_t*)0x7fff001fee1c = 0xb0;
    *(uint8_t*)0x7fff001fee1b = 0x95;
    *(uint8_t*)0x7fff001fee1a = 0x8d;
    *(uint8_t*)0x7fff001fee19 = 0x83;
    *(uint64_t*)0x7fff001fee18 = v5031;

    // 0x141bc3241: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t325;
    *(uint8_t*)0x7fff001fedd6 = t326;
    *(uint8_t*)0x7fff001fedd5 = t327;
    *(uint8_t*)0x7fff001fedd4 = t328;
    *(uint8_t*)0x7fff001fedd3 = t329;
    *(uint8_t*)0x7fff001fedd2 = t330;
    *(uint8_t*)0x7fff001fedd1 = t331;
    *(uint64_t*)0x7fff001fedd0 = v5044;

    // 0x141bc3249: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t332;
    *(uint8_t*)0x7fff001fedce = t333;
    *(uint8_t*)0x7fff001fedcd = t334;
    *(uint8_t*)0x7fff001fedcc = t335;
    *(uint8_t*)0x7fff001fedcb = t336;
    *(uint8_t*)0x7fff001fedca = t337;
    *(uint8_t*)0x7fff001fedc9 = t338;
    *(uint64_t*)0x7fff001fedc8 = v5057;

    // 0x141bc3254: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t339;
    *(uint8_t*)0x7fff001fedfe = t340;
    *(uint8_t*)0x7fff001fedfd = t341;
    *(uint8_t*)0x7fff001fedfc = t342;
    *(uint8_t*)0x7fff001fedfb = t343;
    *(uint8_t*)0x7fff001fedfa = t344;
    *(uint8_t*)0x7fff001fedf9 = t345;
    *(uint64_t*)0x7fff001fedf8 = v5070;

    // 0x141bc3260: mov qword ptr [r8 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5083;

    // 0x141bc327b: cmp r9, rax
    *(bytes<0>*)<sym> = t346;

    // 0x141bc32a8: and r11d, edi
    *(bytes<0>*)<sym> = t347;

    // 0x141bc32bf: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t348;
    *(uint8_t*)0x7fff001fee16 = t349;
    *(uint8_t*)0x7fff001fee15 = t350;
    *(uint8_t*)0x7fff001fee14 = t351;
    *(uint8_t*)0x7fff001fee13 = t352;
    *(uint8_t*)0x7fff001fee12 = t353;
    *(uint8_t*)0x7fff001fee11 = t354;
    *(uint64_t*)0x7fff001fee10 = v5203;

    // 0x141bc3351: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xf1;
    *(uint8_t*)0x7fff001fee06 = 0xbd;
    *(uint8_t*)0x7fff001fee05 = 0xf6;
    *(uint8_t*)0x7fff001fee04 = 0x3c;
    *(uint8_t*)0x7fff001fee03 = 0x3d;
    *(uint8_t*)0x7fff001fee02 = 0xd4;
    *(uint8_t*)0x7fff001fee01 = 0x10;
    *(uint64_t*)0x7fff001fee00 = v5371;

    // 0x141bc343a: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t355;
    *(uint8_t*)0x7fff001fee46 = t356;
    *(uint8_t*)0x7fff001fee45 = t357;
    *(uint8_t*)0x7fff001fee44 = t358;
    *(uint8_t*)0x7fff001fee43 = t359;
    *(uint8_t*)0x7fff001fee42 = t360;
    *(uint8_t*)0x7fff001fee41 = t361;
    *(uint64_t*)0x7fff001fee40 = v5590;

    // 0x141bc343e: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
    *(uint64_t*)0x7fff001fee48 = v5646;

    // 0x141bc345c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t369;
    *(uint8_t*)0x7fff001fee76 = t370;
    *(uint8_t*)0x7fff001fee75 = t371;
    *(uint8_t*)0x7fff001fee74 = t372;
    *(uint8_t*)0x7fff001fee73 = t373;
    *(uint8_t*)0x7fff001fee72 = t374;
    *(uint8_t*)0x7fff001fee71 = t375;
    *(uint64_t*)0x7fff001fee70 = v5690;

    // 0x141bc3488: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t376;
    *(uint8_t*)0x7fff001feeee = t377;
    *(uint8_t*)0x7fff001feeed = t378;
    *(uint8_t*)0x7fff001feeec = t379;
    *(uint8_t*)0x7fff001feeeb = t380;
    *(uint8_t*)0x7fff001feeea = t381;
    *(uint8_t*)0x7fff001feee9 = t382;
    *(uint64_t*)0x7fff001feee8 = v5725;

    // 0x141bc34a9: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t383;
    *(uint8_t*)0x7fff001fef2e = t384;
    *(uint8_t*)0x7fff001fef2d = t385;
    *(uint8_t*)0x7fff001fef2c = t386;
    *(uint8_t*)0x7fff001fef2b = t387;
    *(uint8_t*)0x7fff001fef2a = t388;
    *(uint8_t*)0x7fff001fef29 = t389;
    *(uint64_t*)0x7fff001fef28 = v5752;

    // 0x141bc353e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t390;
    *(uint8_t*)0x7fff001fee0e = t391;
    *(uint8_t*)0x7fff001fee0d = t392;
    *(uint8_t*)0x7fff001fee0c = t393;
    *(uint8_t*)0x7fff001fee0b = t394;
    *(uint8_t*)0x7fff001fee0a = t395;
    *(uint8_t*)0x7fff001fee09 = t396;
    *(uint64_t*)0x7fff001fee08 = v5910;

    // 0x141bc359a: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v6010;

    // 0x141bc35a9: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t397;
    *(uint8_t*)0x7fff001fef96 = t398;
    *(uint8_t*)0x7fff001fef95 = t399;
    *(uint8_t*)0x7fff001fef94 = t400;
    *(uint8_t*)0x7fff001fef93 = t401;
    *(uint8_t*)0x7fff001fef92 = t402;
    *(uint8_t*)0x7fff001fef91 = t403;
    *(uint64_t*)0x7fff001fef90 = v6029;

    // 0x141bc35ee: mov qword ptr [r12 + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = t404;
    *(uint8_t*)0x7fff001fefde = t405;
    *(uint8_t*)0x7fff001fefdd = t406;
    *(uint8_t*)0x7fff001fefdc = t407;
    *(uint8_t*)0x7fff001fefdb = t408;
    *(uint8_t*)0x7fff001fefda = t409;
    *(uint8_t*)0x7fff001fefd9 = t410;
    *(uint64_t*)0x7fff001fefd8 = v6098;

    // 0x140440df2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x140440df7;

    // 0x140440dff: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x140440e03;

    // 0xb473ee7ac7c8d3d1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xe0;
```
