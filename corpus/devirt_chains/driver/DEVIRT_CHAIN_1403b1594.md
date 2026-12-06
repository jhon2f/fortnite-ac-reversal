# Devirtualized pseudocode — chain driver_1403b1594

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b1594` |
| seed | `0x44dd9ca207badef` |
| insns_emulated | `4000` |
| expected_insns | `874` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd36bd25bbf053df8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 864 |
| raw mem_writes | 7131 |
| stmts after lifting | 7995 |
| constant-only writes before fold | 7085 |
| constant-only writes after fold  | 7085 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 6539 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.23 |

## Final register state (meta.final_regs)

```
   rax = 0xe076a2a09d959d27
   rcx = 0xe78726cf4b92eb44
   rdx = 0xd36bd25bbf05263e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd36bd25bbf053dfa
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = (v3808 ^ v3806)
    t3 = (v3810 * v3806)
    t4 = (v3821 >> 0x3c)
    t5 = (v3830 >> 0x20)
    t6 = (v3832 >> (zext<64>(extract<7:0>(v3823)) & 0x3f))
    t7 = (v3848 ^ v3846)
    t8 = (v3850 * v3846)
    t9 = (v3861 >> 0x3c)
   t10 = (v3870 >> 0x20)
   t11 = (v3872 >> (zext<64>(extract<7:0>(v3863)) & 0x3f))
   t12 = (v3839 ^ v3817)
   t13 = (v3886 * v3806)
   t14 = (v3879 ^ v3857)
   t15 = (v3897 * v3846)
   t16 = (v3904 ^ v3893)
   t17 = (v3915 ^ v3908)
   t18 = (v3926 ^ v3924)
   t19 = (v3928 * v3924)
   t20 = (v3939 >> 0x3c)
   t21 = (v3948 >> 0x20)
   t22 = (v3950 >> (zext<64>(extract<7:0>(v3941)) & 0x3f))
   t23 = (v3957 ^ v3935)
   t24 = (v3964 * v3924)
   t25 = (v3971 ^ v3893)
   t26 = (v3982 ^ v3975)
   t27 = (v3993 ^ v3991)
   t28 = (v3995 * v3991)
   t29 = (v4006 >> 0x3c)
   t30 = (v4015 >> 0x20)
   t31 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t32 = (v3984 | v3917)
   t33 = (v4024 ^ v4002)
   t34 = (v4038 * v3991)
   t35 = (v4045 ^ v3893)
   t36 = (v4056 ^ v4049)
   t37 = (v4058 | v4031)
   t38 = concat(0x0, ((v4115 == 1) ? 0x1 : 0x0))
   t39 = (v4121 ^ v4119)
   t40 = (v4123 * v4119)
   t41 = (v4134 >> 0x3c)
   t42 = (v4143 >> 0x20)
   t43 = (v4145 >> (zext<64>(extract<7:0>(v4136)) & 0x3f))
   t44 = (v4152 ^ v4130)
   t45 = (v4190 * v4119)
   t46 = (v4197 ^ v3893)
   t47 = (v4224 + v4216)
   t48 = (v4248 ^ v4246)
   t49 = (v4250 * v4246)
   t50 = (v4261 >> 0x3c)
   t51 = (v4270 >> 0x20)
   t52 = (v4272 >> (zext<64>(extract<7:0>(v4263)) & 0x3f))
   t53 = (v4279 ^ v4257)
   t54 = (v4295 ^ v4293)
   t55 = (v4297 * v4293)
   t56 = (v4308 >> 0x3c)
   t57 = (v4317 >> 0x20)
   t58 = (v4319 >> (zext<64>(extract<7:0>(v4310)) & 0x3f))
   t59 = (v4286 * v4246)
   t60 = (v4326 ^ v4304)
   t61 = (v4337 * v4293)
   t62 = (v4333 ^ v4344)
   t63 = (v4357 ^ v4355)
   t64 = (v4359 * v4355)
   t65 = (v4370 >> 0x3c)
   t66 = (v4379 >> 0x20)
   t67 = (v4381 >> (zext<64>(extract<7:0>(v4372)) & 0x3f))
   t68 = (v4395 ^ v4348)
   t69 = (v4388 ^ v4366)
   t70 = (v4404 * v4355)
   t71 = (v4411 ^ v4344)
   t72 = (v4422 ^ v4415)
   t73 = (v4424 | v4397)
   t74 = (v4440 ^ v4438)
   t75 = (v4442 * v4438)
   t76 = (v4453 >> 0x3c)
   t77 = (v4462 >> 0x20)
   t78 = (v4464 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
   t79 = (v4471 ^ v4449)
   t80 = (v4478 * v4438)
   t81 = (v4485 ^ v4344)
   t82 = (v4496 ^ v4489)
   t83 = (v4498 | v4431)
   t84 = concat(0x0, ((v4561 == 1) ? 0x1 : 0x0))
   t85 = (v4589 ^ v4587)
   t86 = (v4591 * v4587)
   t87 = (v4602 >> 0x3c)
   t88 = (v4611 >> 0x20)
   t89 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
   t90 = (v4620 ^ v4598)
   t91 = (v4627 * v4587)
   t92 = (v4634 ^ v4344)
   t93 = (v4674 + v4666)
   t94 = (v4688 ^ v4684)
   t95 = (v4690 * v4684)
   t96 = (v4701 >> 0x3c)
   t97 = (v4710 >> 0x20)
   t98 = (v4712 >> (zext<64>(extract<7:0>(v4703)) & 0x3f))
   t99 = (v4719 ^ v4697)
  t100 = (v4735 ^ v4733)
  t101 = (v4737 * v4733)
  t102 = (v4748 >> 0x3c)
  t103 = (v4757 >> 0x20)
  t104 = (v4759 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
  t105 = (v4726 * v4684)
  t106 = (v4766 ^ v4744)
  t107 = (v4777 * v4733)
  t108 = (v4784 ^ v4773)
  t109 = (v4797 ^ v4795)
  t110 = (v4799 * v4795)
  t111 = (v4810 >> 0x3c)
  t112 = (v4819 >> 0x20)
  t113 = (v4821 >> (zext<64>(extract<7:0>(v4812)) & 0x3f))
  t114 = (v4835 ^ v4788)
  t115 = (v4828 ^ v4806)
  t116 = (v4844 * v4795)
  t117 = (v4851 ^ v4773)
  t118 = (v4862 ^ v4855)
  t119 = (v4864 | v4837)
  t120 = (v4880 ^ v4878)
  t121 = (v4882 * v4878)
  t122 = (v4893 >> 0x3c)
  t123 = (v4902 >> 0x20)
  t124 = (v4904 >> (zext<64>(extract<7:0>(v4895)) & 0x3f))
  t125 = (v4911 ^ v4889)
  t126 = (v4918 * v4878)
  t127 = (v4925 ^ v4773)
  t128 = (v4936 ^ v4929)
  t129 = (v4938 | v4871)
  t130 = concat(0x0, ((v5009 == 1) ? 0x1 : 0x0))
  t131 = (v4686 ^ v5013)
  t132 = (v5015 * v5013)
  t133 = (v5026 >> 0x3c)
  t134 = (v5035 >> 0x20)
  t135 = (v5037 >> (zext<64>(extract<7:0>(v5028)) & 0x3f))
  t136 = (v5044 ^ v5022)
  t137 = (v5058 * v5013)
  t138 = (v5065 ^ v4773)
  t139 = (v5108 + v5100)
  t140 = (v5182 - v5189)
  t141 = (v5199 + v5191)
  t142 = (v5215 - v5213)
  t143 = (v5233 - v5213)
  t144 = (v5284 - v5189)
  t145 = (v5286 + v5277)
  t146 = (v5302 + v5294)
  t147 = (v5430 - v5423)
  t148 = (v5432 + v5440)
  t149 = zext<?>(v5528)
  t150 = zext<?>(v5531)
  t151 = zext<?>(v5541)
  t152 = zext<?>(v5544)
  t153 = zext<?>(v5552)
  t154 = zext<?>(v5561)
  t155 = zext<?>(v5570)
  t156 = zext<?>(v5578)
  t157 = zext<?>(v5587)
  t158 = zext<?>(v5590)
  t159 = zext<?>(v5599)
  t160 = (v5607 >> 0x18)
  t161 = zext<?>(v5616)
  t162 = zext<?>(v5619)
  t163 = (v5627 >> 0x17)
  t164 = zext<?>(v5636)
  t165 = concat(0x0, (((~(v5653) & ~(v5657)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v5669)
  t167 = zext<?>(v5680)
  t168 = zext<?>(v5689)
  t169 = (v5690 << 0x18)
  t170 = (v5600 | v5700)
  t171 = zext<?>(v5714)
  t172 = (v5722 >> 0x30)
  t173 = (v3177 >> 0x2f)
  t174 = zext<?>(v5738)
  t175 = zext<?>(v5746)
  t176 = zext<?>(v5761)
  t177 = concat(0x0, ((v5767 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v5771)
  t179 = concat(0x0, (((~(v5788) & ~(v5792)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v5796)
  t181 = zext<?>(v5804)
  t182 = concat(extract<63:16>(v5724), (extract<15:0>(v5724) + zext<?>(v5814)))
  t183 = zext<?>(v5828)
  t184 = zext<?>(v5837)
  t185 = (v5838 << 0x30)
  t186 = (v5707 & v5853)
  t187 = (v5855 | v5846)
  t188 = (v5423 + v5522)
  t189 = (v5888 - v5880)
  t190 = (v5890 + v5898)
  t191 = (v5442 - v5522)
  t192 = (v5938 + v5930)
  t193 = (v5982 - v5975)
  t194 = (v5992 + v5984)
  t195 = (v6031 + v6025)
  t196 = (v6058 & v6071)
  t197 = (v6071 >> 0x21)
  t198 = zext<?>(v6150)
  t199 = (v6163 >> 0x17)
  t200 = zext<?>(v6197)
  t201 = zext<?>(v6205)
  t202 = (v6213 >> 0x18)
  t203 = zext<?>(v6240)
  t204 = concat(0x0, (((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6283)
  t206 = zext<?>(v6294)
  t207 = zext<?>(v6318)
  t208 = (v6310 << 0x18)
  t209 = (v6206 | v6326)
  t210 = (v6340 >> 0x30)
  t211 = concat(0x0, (((~(v6381) & ~(v6385)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v6389)
  t213 = concat(0x0, ((v6410 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6414)
  t215 = zext<?>(v6422)
  t216 = zext<?>(v6555)
  t217 = zext<?>(v6564)
  t218 = (v6333 & v6581)
  t219 = (v6573 << 0x30)
  t220 = (v6583 | v6590)
  t221 = -(v6597)
  t222 = (v6634 + v6597)
  t223 = -(v6717)
  t224 = (v6784 - v6786)
  t225 = (v6796 + v6786)
  t226 = (v6717 - v6830)
  t227 = (v6874 - v6866)
  t228 = (v6597 - v6978)
  t229 = (v7061 + v4638)
  t230 = concat(extract<63:8>(v7334), 0x0)
  t231 = extract<63:56>(v2048)
  t232 = extract<55:48>(v2048)
  t233 = extract<47:40>(v2048)
  t234 = extract<39:32>(v2048)
  t235 = extract<31:24>(v2048)
  t236 = extract<23:16>(v2048)
  t237 = extract<15:8>(v2048)
  t238 = extract<63:56>(v2050)
  t239 = extract<55:48>(v2050)
  t240 = extract<47:40>(v2050)
  t241 = extract<39:32>(v2050)
  t242 = extract<31:24>(v2050)
  t243 = extract<23:16>(v2050)
  t244 = extract<15:8>(v2050)
  t245 = extract<63:56>(v2054)
  t246 = extract<55:48>(v2054)
  t247 = extract<47:40>(v2054)
  t248 = extract<39:32>(v2054)
  t249 = extract<31:24>(v2054)
  t250 = extract<23:16>(v2054)
  t251 = extract<15:8>(v2054)
  t252 = extract<63:56>(v2058)
  t253 = extract<55:48>(v2058)
  t254 = extract<47:40>(v2058)
  t255 = extract<39:32>(v2058)
  t256 = extract<31:24>(v2058)
  t257 = extract<23:16>(v2058)
  t258 = extract<15:8>(v2058)
  t259 = extract<63:56>(v2056)
  t260 = extract<55:48>(v2056)
  t261 = extract<47:40>(v2056)
  t262 = extract<39:32>(v2056)
  t263 = extract<31:24>(v2056)
  t264 = extract<23:16>(v2056)
  t265 = extract<15:8>(v2056)
  t266 = extract<63:56>(v2051)
  t267 = extract<55:48>(v2051)
  t268 = extract<47:40>(v2051)
  t269 = extract<39:32>(v2051)
  t270 = extract<31:24>(v2051)
  t271 = extract<23:16>(v2051)
  t272 = extract<15:8>(v2051)
  t273 = extract<63:56>(v2053)
  t274 = extract<55:48>(v2053)
  t275 = extract<47:40>(v2053)
  t276 = extract<39:32>(v2053)
  t277 = extract<31:24>(v2053)
  t278 = extract<23:16>(v2053)
  t279 = extract<15:8>(v2053)
  t280 = extract<63:56>(v2055)
  t281 = extract<55:48>(v2055)
  t282 = extract<47:40>(v2055)
  t283 = extract<39:32>(v2055)
  t284 = extract<31:24>(v2055)
  t285 = extract<23:16>(v2055)
  t286 = extract<15:8>(v2055)
  t287 = extract<63:56>(v2057)
  t288 = extract<55:48>(v2057)
  t289 = extract<47:40>(v2057)
  t290 = extract<39:32>(v2057)
  t291 = extract<31:24>(v2057)
  t292 = extract<23:16>(v2057)
  t293 = extract<15:8>(v2057)
  t294 = extract<63:56>(v2403)
  t295 = extract<55:48>(v2403)
  t296 = extract<47:40>(v2403)
  t297 = extract<39:32>(v2403)
  t298 = extract<31:24>(v2403)
  t299 = extract<23:16>(v2403)
  t300 = extract<15:8>(v2403)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2049)
  t309 = extract<55:48>(v2049)
  t310 = extract<47:40>(v2049)
  t311 = extract<39:32>(v2049)
  t312 = extract<31:24>(v2049)
  t313 = extract<23:16>(v2049)
  t314 = extract<15:8>(v2049)
  t315 = extract<63:56>(v2792)
  t316 = extract<55:48>(v2792)
  t317 = extract<47:40>(v2792)
  t318 = extract<39:32>(v2792)
  t319 = extract<31:24>(v2792)
  t320 = extract<23:16>(v2792)
  t321 = extract<15:8>(v2792)
  t322 = extract<63:56>(v3136)
  t323 = extract<55:48>(v3136)
  t324 = extract<47:40>(v3136)
  t325 = extract<39:32>(v3136)
  t326 = extract<31:24>(v3136)
  t327 = extract<23:16>(v3136)
  t328 = extract<15:8>(v3136)
  t329 = extract<63:56>(v3149)
  t330 = extract<55:48>(v3149)
  t331 = extract<47:40>(v3149)
  t332 = extract<39:32>(v3149)
  t333 = extract<31:24>(v3149)
  t334 = extract<23:16>(v3149)
  t335 = extract<15:8>(v3149)
  t336 = extract<63:56>(v3164)
  t337 = extract<55:48>(v3164)
  t338 = extract<47:40>(v3164)
  t339 = extract<39:32>(v3164)
  t340 = extract<31:24>(v3164)
  t341 = extract<23:16>(v3164)
  t342 = extract<15:8>(v3164)
  t343 = extract<63:56>(v3181)
  t344 = extract<55:48>(v3181)
  t345 = extract<47:40>(v3181)
  t346 = extract<39:32>(v3181)
  t347 = extract<31:24>(v3181)
  t348 = extract<23:16>(v3181)
  t349 = extract<15:8>(v3181)
  t350 = extract<63:56>(v3207)
  t351 = extract<55:48>(v3207)
  t352 = extract<47:40>(v3207)
  t353 = extract<39:32>(v3207)
  t354 = extract<31:24>(v3207)
  t355 = extract<23:16>(v3207)
  t356 = extract<15:8>(v3207)
  t357 = extract<63:56>(v3220)
  t358 = extract<55:48>(v3220)
  t359 = extract<47:40>(v3220)
  t360 = extract<39:32>(v3220)
  t361 = extract<31:24>(v3220)
  t362 = extract<23:16>(v3220)
  t363 = extract<15:8>(v3220)
  t364 = extract<63:56>(v3233)
  t365 = extract<55:48>(v3233)
  t366 = extract<47:40>(v3233)
  t367 = extract<39:32>(v3233)
  t368 = extract<31:24>(v3233)
  t369 = extract<23:16>(v3233)
  t370 = extract<15:8>(v3233)
  t371 = extract<63:56>(v3246)
  t372 = extract<55:48>(v3246)
  t373 = extract<47:40>(v3246)
  t374 = extract<39:32>(v3246)
  t375 = extract<31:24>(v3246)
  t376 = extract<23:16>(v3246)
  t377 = extract<15:8>(v3246)
  t378 = extract<63:56>(v4638)
  t379 = extract<55:48>(v4638)
  t380 = extract<47:40>(v4638)
  t381 = extract<39:32>(v4638)
  t382 = extract<31:24>(v4638)
  t383 = extract<23:16>(v4638)
  t384 = extract<15:8>(v4638)
  t385 = extract<63:56>(v5396)
  t386 = extract<55:48>(v5396)
  t387 = extract<47:40>(v5396)
  t388 = extract<39:32>(v5396)
  t389 = extract<31:24>(v5396)
  t390 = extract<23:16>(v5396)
  t391 = extract<15:8>(v5396)
  t392 = extract<31:0>(v3177)
  t393 = (v5528 & 0xffffff)
  t394 = (v5541 & 0x4f705)
  t395 = (v5544 + v5544)
  t396 = (0x4f705 + extract<31:0>(v3177))
  t397 = (v5561 & 0xffffff)
  t398 = -(v5552)
  t399 = extract<31:0>((v5579 + v3177))
  t400 = (v5587 + 0x4f705)
  t401 = (v5590 & 0xffffff)
  t402 = extract<31:0>(v5609)
  t403 = (v5616 & 0xffffff)
  t404 = (extract<31:0>(v5629) & 0x32c042)
  t405 = (v5599 - v5570)
  t406 = (v5570 - v5531)
  t407 = ((extract<31:0>(v5609) + 0x196021) + zext<?>(v5663))
  t408 = (v5669 - v5636)
  t409 = (v5680 - extract<31:0>(v5659))
  t410 = (v5689 & 0xffffff)
  t411 = (extract<31:0>(v5731) & 0x32e6)
  t412 = (v5669 & 0xffffff)
  t413 = (v5636 | extract<31:0>(v5659))
  t414 = (extract<31:0>(v5769) & extract<31:0>(v5659))
  t415 = (v5714 - v5746)
  t416 = (extract<31:0>(v5794) | v5771)
  t417 = (v5796 | v5738)
  t418 = (v5746 - v5619)
  t419 = (extract<31:0>(v5820) - v5804)
  t420 = (v5828 + 0x1973)
  t421 = extract<63:56>(v5862)
  t422 = extract<55:48>(v5862)
  t423 = extract<47:40>(v5862)
  t424 = extract<39:32>(v5862)
  t425 = extract<31:24>(v5862)
  t426 = extract<23:16>(v5862)
  t427 = extract<15:8>(v5862)
  t428 = extract<63:56>(v5954)
  t429 = extract<55:48>(v5954)
  t430 = extract<47:40>(v5954)
  t431 = extract<39:32>(v5954)
  t432 = extract<31:24>(v5954)
  t433 = extract<23:16>(v5954)
  t434 = extract<15:8>(v5954)
  t435 = extract<63:56>(v6039)
  t436 = extract<55:48>(v6039)
  t437 = extract<47:40>(v6039)
  t438 = extract<39:32>(v6039)
  t439 = extract<31:24>(v6039)
  t440 = extract<23:16>(v6039)
  t441 = extract<15:8>(v6039)
  t442 = extract<31:0>(v6133)
  t443 = (v6150 & 0xffffff)
  t444 = extract<31:0>(v6215)
  t445 = -(v6197)
  t446 = (v6240 + extract<31:0>(v6264))
  t447 = (v6283 & 0xffffff)
  t448 = (0xffffff & v6283)
  t449 = -(v6294)
  t450 = (extract<31:0>(v6215) + extract<31:0>(v6264))
  t451 = (v6389 & 0xffffff)
  t452 = (extract<31:0>(v6412) & extract<31:0>(v6264))
  t453 = (v6414 | extract<31:0>(v6387))
  t454 = extract<63:56>(v6460)
  t455 = extract<55:48>(v6460)
  t456 = extract<47:40>(v6460)
  t457 = extract<39:32>(v6460)
  t458 = extract<31:24>(v6460)
  t459 = extract<23:16>(v6460)
  t460 = extract<15:8>(v6460)
  t461 = extract<63:56>(v6473)
  t462 = extract<55:48>(v6473)
  t463 = extract<47:40>(v6473)
  t464 = extract<39:32>(v6473)
  t465 = extract<31:24>(v6473)
  t466 = extract<23:16>(v6473)
  t467 = extract<15:8>(v6473)
  t468 = extract<63:56>(v6486)
  t469 = extract<55:48>(v6486)
  t470 = extract<47:40>(v6486)
  t471 = extract<39:32>(v6486)
  t472 = extract<31:24>(v6486)
  t473 = extract<23:16>(v6486)
  t474 = extract<15:8>(v6486)
  t475 = extract<31:0>(v6342)
  t476 = (v6555 + v6422)
  t477 = extract<63:56>(v6638)
  t478 = extract<55:48>(v6638)
  t479 = extract<47:40>(v6638)
  t480 = extract<39:32>(v6638)
  t481 = extract<31:24>(v6638)
  t482 = extract<23:16>(v6638)
  t483 = extract<15:8>(v6638)
  t484 = extract<63:56>(v6765)
  t485 = extract<55:48>(v6765)
  t486 = extract<47:40>(v6765)
  t487 = extract<39:32>(v6765)
  t488 = extract<31:24>(v6765)
  t489 = extract<23:16>(v6765)
  t490 = extract<15:8>(v6765)
  t491 = extract<63:56>(v6800)
  t492 = extract<55:48>(v6800)
  t493 = extract<47:40>(v6800)
  t494 = extract<39:32>(v6800)
  t495 = extract<31:24>(v6800)
  t496 = extract<23:16>(v6800)
  t497 = extract<15:8>(v6800)
  t498 = extract<63:56>(v7069)
  t499 = extract<55:48>(v7069)
  t500 = extract<47:40>(v7069)
  t501 = extract<39:32>(v7069)
  t502 = extract<31:24>(v7069)
  t503 = extract<23:16>(v7069)
  t504 = extract<15:8>(v7069)
  t505 = extract<63:56>(v7304)
  t506 = extract<55:48>(v7304)
  t507 = extract<47:40>(v7304)
  t508 = extract<39:32>(v7304)
  t509 = extract<31:24>(v7304)
  t510 = extract<23:16>(v7304)
  t511 = extract<15:8>(v7304)
  t512 = extract<63:56>(v7334)
  t513 = extract<55:48>(v7334)
  t514 = extract<47:40>(v7334)
  t515 = extract<39:32>(v7334)
  t516 = extract<31:24>(v7334)
  t517 = extract<23:16>(v7334)
  t518 = extract<15:8>(v7334)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fd8b29: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140595e87: mov rbp, rsp
    rbp = v2770;

    // 0x140595e91: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140595e99: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140595ea8: sub rdx, rax
    rdx = t1;

    // 0x140595ec2: mov r8, rdi
    r8 = v2834;

    // 0x140595ef1: or rcx, r8
    rcx = v2869;

    // 0x140595ef4: imul rcx, rdx
    rcx = v2798;

    // 0x140595f33: add r10, rdx
    r10 = v2895;

    // 0x140595f4a: mov r15, r8
    r15 = v2836;

    // 0x140595f80: mov rbx, r8
    rbx = v3032;

    // 0x140595f93: sub rsi, rdx
    rsi = v3045;

    // 0x140595fa3: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140595fb2: add r10, rdx
    r10 = v3084;

    // 0x140595fb5: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140595fc5: add r10, r8
    r10 = v3092;

    // 0x140595fc8: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140595fd1: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140595fdf: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140595fe8: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x140595ff0: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140595ff8: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x140596007: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140596013: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x14059601f: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14059602e: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14059603d: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x14059607b: add rcx, r9
    rcx = v3263;

    // 0x1405960ac: mov rsi, r11
    rsi = v2794;

    // 0x1405960b2: sub r8, r9
    r8 = v3361;

    // 0x1405960c5: add rcx, r9
    rcx = v3387;

    // 0x1405960d9: add r8, r11
    r8 = v3405;

    // 0x1405960e6: mov rdx, r14
    rdx = v3162;

    // 0x1405960f0: mov rcx, r14
    rcx = v3436;

    // 0x1405960f7: mov r11, r14
    r11 = v3436;

    // 0x1405960fe: shr r11, cl
    r11 = v3451;

    // 0x140596112: mov r12, rdx
    r12 = v3427;

    // 0x14059611c: mov rcx, r12
    rcx = v3487;

    // 0x140596123: mov r9, r12
    r9 = v3487;

    // 0x140596155: mov rbx, rdx
    rbx = v3427;

    // 0x14059615f: mov rcx, rbx
    rcx = v3566;

    // 0x140596166: mov r15, rbx
    r15 = v3566;

    // 0x140596191: mov r15, rdx
    r15 = v3427;

    // 0x1405961a2: mov rcx, r15
    rcx = v3644;

    // 0x1405961a9: mov r12, r15
    r12 = v3644;

    // 0x1405961dc: mov r15, rdx
    r15 = v3427;

    // 0x1405961e6: mov rcx, r15
    rcx = v3727;

    // 0x1405961ed: mov r12, r15
    r12 = v3727;

    // 0x1405961f4: shr r12, cl
    r12 = v3742;

    // 0x140596229: mov rbx, r13
    rbx = v3177;

    // 0x14059622c: xor rbx, r11
    rbx = t2;

    // 0x14059622f: imul rbx, r11
    rbx = t3;

    // 0x140596233: mov rcx, rbx
    rcx = v3817;

    // 0x140596236: shr rcx, 0x3c
    rcx = t4;

    // 0x14059623a: mov r9, rbx
    r9 = v3817;

    // 0x14059623d: shr r9, 0x20
    r9 = t5;

    // 0x140596241: shr r9, cl
    r9 = t6;

    // 0x14059624e: mov rdx, r13
    rdx = v3177;

    // 0x140596251: xor rdx, r15
    rdx = t7;

    // 0x140596254: imul rdx, r15
    rdx = t8;

    // 0x140596258: mov rcx, rdx
    rcx = v3857;

    // 0x14059625b: shr rcx, 0x3c
    rcx = t9;

    // 0x14059625f: mov r12, rdx
    r12 = v3857;

    // 0x140596262: shr r12, 0x20
    r12 = t10;

    // 0x140596266: shr r12, cl
    r12 = t11;

    // 0x140596269: xor r9, rbx
    r9 = t12;

    // 0x14059626c: imul r9, r11
    r9 = t13;

    // 0x140596270: xor r12, rdx
    r12 = t14;

    // 0x140596273: imul r12, r15
    r12 = t15;

    // 0x140596277: xor r12, r9
    r12 = t16;

    // 0x140596284: xor r11, r12
    r11 = t17;

    // 0x140596291: mov rbx, r13
    rbx = v3177;

    // 0x140596294: xor rbx, rdx
    rbx = t18;

    // 0x140596297: imul rbx, rdx
    rbx = t19;

    // 0x14059629b: mov rcx, rbx
    rcx = v3935;

    // 0x14059629e: shr rcx, 0x3c
    rcx = t20;

    // 0x1405962a2: mov r15, rbx
    r15 = v3935;

    // 0x1405962a5: shr r15, 0x20
    r15 = t21;

    // 0x1405962a9: shr r15, cl
    r15 = t22;

    // 0x1405962ac: xor r15, rbx
    r15 = t23;

    // 0x1405962af: imul r15, rdx
    r15 = t24;

    // 0x1405962b3: xor r15, r9
    r15 = t25;

    // 0x1405962c0: xor rbx, r15
    rbx = t26;

    // 0x1405962cd: mov r15, r13
    r15 = v3177;

    // 0x1405962d0: xor r15, rdx
    r15 = t27;

    // 0x1405962d3: imul r15, rdx
    r15 = t28;

    // 0x1405962d7: mov rcx, r15
    rcx = v4002;

    // 0x1405962da: shr rcx, 0x3c
    rcx = t29;

    // 0x1405962de: mov r12, r15
    r12 = v4002;

    // 0x1405962e1: shr r12, 0x20
    r12 = t30;

    // 0x1405962e5: shr r12, cl
    r12 = t31;

    // 0x1405962e8: or rbx, r11
    rbx = t32;

    // 0x1405962eb: xor r12, r15
    r12 = t33;

    // 0x1405962ee: imul r12, rdx
    r12 = t34;

    // 0x1405962f2: xor r12, r9
    r12 = t35;

    // 0x1405962ff: xor rcx, r12
    rcx = t36;

    // 0x140596318: sub r11, r14
    r11 = v4089;

    // 0x140596321: or rcx, rbx
    rcx = t37;

    // 0x140596324: sete al
    rax = t38;

    // 0x140596331: mov rbx, r13
    rbx = v3177;

    // 0x140596334: xor rbx, rdx
    rbx = t39;

    // 0x140596337: imul rbx, rdx
    rbx = t40;

    // 0x14059633b: mov rcx, rbx
    rcx = v4130;

    // 0x14059633e: shr rcx, 0x3c
    rcx = t41;

    // 0x140596342: mov r15, rbx
    r15 = v4130;

    // 0x140596345: shr r15, 0x20
    r15 = t42;

    // 0x140596349: shr r15, cl
    r15 = t43;

    // 0x140596360: xor r15, rbx
    r15 = t44;

    // 0x140596363: imul r15, rdx
    r15 = t45;

    // 0x140596367: xor r15, r9
    r15 = t46;

    // 0x14059636a: add r11, r14
    r11 = v4065;

    // 0x14059636d: sub r15, r11
    r15 = v4201;

    // 0x14059637a: add r12, r15
    r12 = t47;

    // 0x140596381: add r12, r11
    r12 = v4208;

    // 0x14059638e: mov rdx, r13
    rdx = v3177;

    // 0x140596391: xor rdx, r9
    rdx = t48;

    // 0x140596394: imul rdx, r9
    rdx = t49;

    // 0x140596398: mov rcx, rdx
    rcx = v4257;

    // 0x14059639b: shr rcx, 0x3c
    rcx = t50;

    // 0x14059639f: mov r8, rdx
    r8 = v4257;

    // 0x1405963a2: shr r8, 0x20
    r8 = t51;

    // 0x1405963a6: shr r8, cl
    r8 = t52;

    // 0x1405963a9: xor r8, rdx
    r8 = t53;

    // 0x1405963b6: mov r11, r13
    r11 = v3177;

    // 0x1405963b9: xor r11, rdx
    r11 = t54;

    // 0x1405963bc: imul r11, rdx
    r11 = t55;

    // 0x1405963c0: mov rcx, r11
    rcx = v4304;

    // 0x1405963c3: shr rcx, 0x3c
    rcx = t56;

    // 0x1405963c7: mov rdi, r11
    rdi = v4304;

    // 0x1405963ca: shr rdi, 0x20
    rdi = t57;

    // 0x1405963ce: shr rdi, cl
    rdi = t58;

    // 0x1405963d1: imul r8, r9
    r8 = t59;

    // 0x1405963d5: xor rdi, r11
    rdi = t60;

    // 0x1405963d8: imul rdi, rdx
    rdi = t61;

    // 0x1405963dc: xor r8, rdi
    r8 = t62;

    // 0x1405963e9: mov r9, r13
    r9 = v3177;

    // 0x1405963ec: xor r9, rdx
    r9 = t63;

    // 0x1405963ef: imul r9, rdx
    r9 = t64;

    // 0x1405963f3: mov rcx, r9
    rcx = v4366;

    // 0x1405963f6: shr rcx, 0x3c
    rcx = t65;

    // 0x1405963fa: mov r11, r9
    r11 = v4366;

    // 0x1405963fd: shr r11, 0x20
    r11 = t66;

    // 0x140596401: shr r11, cl
    r11 = t67;

    // 0x14059640e: xor rcx, r8
    rcx = t68;

    // 0x140596411: xor r11, r9
    r11 = t69;

    // 0x140596414: imul r11, rdx
    r11 = t70;

    // 0x140596418: xor r11, rdi
    r11 = t71;

    // 0x140596425: xor r8, r11
    r8 = t72;

    // 0x140596428: or r8, rcx
    r8 = t73;

    // 0x140596435: mov r9, r13
    r9 = v3177;

    // 0x140596438: xor r9, rdx
    r9 = t74;

    // 0x14059643b: imul r9, rdx
    r9 = t75;

    // 0x14059643f: mov rcx, r9
    rcx = v4449;

    // 0x140596442: shr rcx, 0x3c
    rcx = t76;

    // 0x140596446: mov r11, r9
    r11 = v4449;

    // 0x140596449: shr r11, 0x20
    r11 = t77;

    // 0x14059644d: shr r11, cl
    r11 = t78;

    // 0x140596450: xor r11, r9
    r11 = t79;

    // 0x140596453: imul r11, rdx
    r11 = t80;

    // 0x140596457: xor r11, rdi
    r11 = t81;

    // 0x140596464: xor rcx, r11
    rcx = t82;

    // 0x140596467: mov r9, qword ptr [rbp - 8]
    r9 = v2836;

    // 0x140596471: mov r15, rsi
    r15 = v3359;

    // 0x140596482: sub r14, r12
    r14 = v4529;

    // 0x140596490: or rcx, r8
    rcx = t83;

    // 0x140596498: sete al
    rax = t84;

    // 0x14059649e: mov rsi, rax
    rsi = v4567;

    // 0x1405964af: mov rdx, r13
    rdx = v3177;

    // 0x1405964b2: xor rdx, rax
    rdx = t85;

    // 0x1405964b5: imul rdx, rax
    rdx = t86;

    // 0x1405964b9: mov rcx, rdx
    rcx = v4598;

    // 0x1405964bc: shr rcx, 0x3c
    rcx = t87;

    // 0x1405964c0: mov r8, rdx
    r8 = v4598;

    // 0x1405964c3: shr r8, 0x20
    r8 = t88;

    // 0x1405964c7: shr r8, cl
    r8 = t89;

    // 0x1405964ca: xor r8, rdx
    r8 = t90;

    // 0x1405964cd: imul r8, rax
    r8 = t91;

    // 0x1405964d1: xor r8, rdi
    r8 = t92;

    // 0x1405964db: mov rcx, r8
    rcx = v4638;

    // 0x1405964de: sub rcx, r12
    rcx = v4656;

    // 0x1405964e1: sub rcx, r14
    rcx = v4658;

    // 0x1405964ee: add r10, rcx
    r10 = t93;

    // 0x1405964fb: mov rax, qword ptr [rbp - 0x20]
    rax = v3164;

    // 0x1405964ff: mov rdx, rax
    rdx = v4686;

    // 0x140596502: xor rdx, r8
    rdx = t94;

    // 0x140596505: imul rdx, r8
    rdx = t95;

    // 0x140596509: mov rcx, rdx
    rcx = v4697;

    // 0x14059650c: shr rcx, 0x3c
    rcx = t96;

    // 0x140596510: mov rdi, rdx
    rdi = v4697;

    // 0x140596513: shr rdi, 0x20
    rdi = t97;

    // 0x140596517: shr rdi, cl
    rdi = t98;

    // 0x14059651a: xor rdi, rdx
    rdi = t99;

    // 0x140596527: mov r11, rax
    r11 = v4686;

    // 0x14059652a: xor r11, rdx
    r11 = t100;

    // 0x14059652d: imul r11, rdx
    r11 = t101;

    // 0x140596531: mov rcx, r11
    rcx = v4744;

    // 0x140596534: shr rcx, 0x3c
    rcx = t102;

    // 0x140596538: mov r9, r11
    r9 = v4744;

    // 0x14059653b: shr r9, 0x20
    r9 = t103;

    // 0x14059653f: shr r9, cl
    r9 = t104;

    // 0x140596542: imul rdi, r8
    rdi = t105;

    // 0x140596546: xor r9, r11
    r9 = t106;

    // 0x140596549: imul r9, rdx
    r9 = t107;

    // 0x14059654d: xor r9, rdi
    r9 = t108;

    // 0x14059655a: mov r8, rax
    r8 = v4686;

    // 0x14059655d: xor r8, rdx
    r8 = t109;

    // 0x140596560: imul r8, rdx
    r8 = t110;

    // 0x140596564: mov rcx, r8
    rcx = v4806;

    // 0x140596567: shr rcx, 0x3c
    rcx = t111;

    // 0x14059656b: mov rbx, r8
    rbx = v4806;

    // 0x14059656e: shr rbx, 0x20
    rbx = t112;

    // 0x140596572: shr rbx, cl
    rbx = t113;

    // 0x14059657f: xor rcx, r9
    rcx = t114;

    // 0x140596582: xor rbx, r8
    rbx = t115;

    // 0x140596585: imul rbx, rdx
    rbx = t116;

    // 0x140596589: xor rbx, rdi
    rbx = t117;

    // 0x140596596: xor r11, rbx
    r11 = t118;

    // 0x140596599: or r11, rcx
    r11 = t119;

    // 0x1405965a6: mov r8, rax
    r8 = v4686;

    // 0x1405965a9: xor r8, rdx
    r8 = t120;

    // 0x1405965ac: imul r8, rdx
    r8 = t121;

    // 0x1405965b0: mov rcx, r8
    rcx = v4889;

    // 0x1405965b3: shr rcx, 0x3c
    rcx = t122;

    // 0x1405965b7: mov r9, r8
    r9 = v4889;

    // 0x1405965ba: shr r9, 0x20
    r9 = t123;

    // 0x1405965be: shr r9, cl
    r9 = t124;

    // 0x1405965c1: xor r9, r8
    r9 = t125;

    // 0x1405965c4: imul r9, rdx
    r9 = t126;

    // 0x1405965c8: xor r9, rdi
    r9 = t127;

    // 0x1405965d5: xor rcx, r9
    rcx = t128;

    // 0x1405965dc: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3034;

    // 0x1405965e9: add r8, r12
    r8 = v4238;

    // 0x1405965f6: sub r9, r8
    r9 = v4970;

    // 0x140596607: or rcx, r11
    rcx = t129;

    // 0x14059660a: sete r15b
    r15 = t130;

    // 0x140596618: xor rax, rsi
    rax = t131;

    // 0x14059661b: imul rax, rsi
    rax = t132;

    // 0x14059661f: mov rcx, rax
    rcx = v5022;

    // 0x140596622: shr rcx, 0x3c
    rcx = t133;

    // 0x140596626: mov r11, rax
    r11 = v5022;

    // 0x140596629: shr r11, 0x20
    r11 = t134;

    // 0x14059662d: shr r11, cl
    r11 = t135;

    // 0x140596633: xor r11, rax
    r11 = t136;

    // 0x140596636: imul r11, rsi
    r11 = t137;

    // 0x14059663a: xor r11, rdi
    r11 = t138;

    // 0x14059663d: sub r11, r12
    r11 = v5069;

    // 0x140596640: sub r11, r14
    r11 = v5076;

    // 0x140596643: sub r11, r10
    r11 = v5084;

    // 0x140596646: sub r11, r9
    r11 = v5092;

    // 0x140596653: add rax, r11
    rax = t139;

    // 0x140596656: add r8, qword ptr [rbp - 0x80]
    r8 = v3100;

    // 0x14059665a: add r8, r9
    r8 = v5118;

    // 0x140596672: add rcx, rax
    rcx = v5136;

    // 0x140596683: mov r14, qword ptr [rbp - 0x48]
    r14 = v3359;

    // 0x14059668a: mov r11, qword ptr [rbp - 0x60]
    r11 = v3207;

    // 0x14059668e: sub rax, r11
    rax = t140;

    // 0x14059669b: add rcx, rax
    rcx = t141;

    // 0x1405966a3: lea rax, [rcx + r11]
    rax = v5189;

    // 0x1405966a7: mov r9, qword ptr [rbp - 0x40]
    r9 = v3136;

    // 0x1405966ab: sub r9, rax
    r9 = t142;

    // 0x1405966ae: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4172;

    // 0x1405966b2: mov rsi, rbx
    rsi = v5225;

    // 0x1405966b9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x1405966bd: sub rdi, rax
    rdi = t143;

    // 0x1405966c0: sub rdi, rsi
    rdi = v5235;

    // 0x1405966c3: mov r8, qword ptr [rbp - 0x50]
    r8 = v4539;

    // 0x1405966cf: add rax, rdx
    rax = v5213;

    // 0x1405966d2: sub r9, rdx
    r9 = v5217;

    // 0x1405966e2: mov r10, qword ptr [rbp - 0x28]
    r10 = v3071;

    // 0x1405966e6: sub r10, r11
    r10 = t144;

    // 0x1405966e9: add r10, rdx
    r10 = t145;

    // 0x1405966f6: add r12, r10
    r12 = t146;

    // 0x1405966f9: mov rdx, r12
    rdx = v5304;

    // 0x1405966fc: sub rdx, rcx
    rdx = v5312;

    // 0x1405966ff: sub rdx, rsi
    rdx = v5314;

    // 0x140596702: sub rdx, rdi
    rdx = v5322;

    // 0x140596705: mov rcx, r9
    rcx = v5267;

    // 0x140596708: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4567;

    // 0x140596710: add rax, rcx
    rax = v5259;

    // 0x140596713: sub rdx, rcx
    rdx = v5330;

    // 0x140596716: sub r9, rcx
    r9 = v5267;

    // 0x14059671e: add rax, rdx
    rax = v5346;

    // 0x140596721: mov rcx, r9
    rcx = v5362;

    // 0x140596724: sub rcx, rdx
    rcx = v5382;

    // 0x14059672b: add rcx, rax
    rcx = v5374;

    // 0x140596732: mov rcx, r14
    rcx = v5180;

    // 0x140596746: mov r14, qword ptr [rbp - 0x30]
    r14 = v3149;

    // 0x14059674a: sub r14, r15
    r14 = t147;

    // 0x140596757: add r14, rcx
    r14 = t148;

    // 0x140596764: or rdi, r8
    rdi = v5251;

    // 0x14059676b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2869;

    // 0x14059676f: or rsi, rax
    rsi = v5488;

    // 0x140596772: or rsi, rdi
    rsi = v5490;

    // 0x140596779: or rsi, rbx
    rsi = v5497;

    // 0x14059677c: imul rsi, r14
    rsi = v5442;

    // 0x140596786: mov edi, r13d
    rdi = t149;

    // 0x140596789: and edi, r10d
    rdi = t150;

    // 0x140596792: mov ecx, r13d
    rcx = t151;

    // 0x140596795: and ecx, r11d
    rcx = t152;

    // 0x140596798: add ecx, ecx
    rcx = t153;

    // 0x14059679a: add r11d, r13d
    r11 = t154;

    // 0x14059679d: and r11d, r10d
    r11 = t155;

    // 0x1405967a0: neg ecx
    rcx = t156;

    // 0x1405967a2: lea eax, [rcx + r13]
    rax = t157;

    // 0x1405967a6: add eax, 0x4f705
    rax = t158;

    // 0x1405967ab: and eax, r10d
    rax = t159;

    // 0x1405967ae: mov rcx, r13
    rcx = v3177;

    // 0x1405967b1: shr rcx, 0x18
    rcx = t160;

    // 0x1405967b5: mov r9d, ecx
    r9 = t161;

    // 0x1405967b8: and r9d, r10d
    r9 = t162;

    // 0x1405967bb: mov r8, r13
    r8 = v3177;

    // 0x1405967be: shr r8, 0x17
    r8 = t163;

    // 0x1405967c2: and r8d, 0x32c042
    r8 = t164;

    // 0x1405967ce: seta bl
    rbx = t165;

    // 0x1405967d4: adc ecx, 0x196021
    rcx = t166;

    // 0x1405967da: mov edx, ecx
    rdx = t166;

    // 0x1405967dc: sub edx, r8d
    rdx = t167;

    // 0x1405967df: sub edx, ebx
    rdx = t168;

    // 0x1405967e1: mov r11d, edx
    r11 = t168;

    // 0x1405967e4: shl rdx, 0x18
    rdx = t169;

    // 0x1405967e8: or rax, rdx
    rax = t170;

    // 0x1405967eb: and r11d, r10d
    r11 = t171;

    // 0x1405967ee: mov rdi, r13
    rdi = v3177;

    // 0x1405967f1: shr rdi, 0x30
    rdi = t172;

    // 0x1405967f5: shr r13, 0x2f
    r13 = t173;

    // 0x1405967f9: and r13d, 0x32e6
    r13 = t174;

    // 0x140596800: and ecx, r10d
    rcx = t175;

    // 0x140596805: or r8d, ebx
    r8 = t176;

    // 0x140596808: sete dl
    rdx = t177;

    // 0x14059680b: and edx, ebx
    rdx = t178;

    // 0x140596812: seta bl
    rbx = t179;

    // 0x140596815: or ebx, edx
    rbx = t180;

    // 0x140596817: or ebx, r13d
    rbx = t181;

    // 0x14059681d: adc di, 0
    rdi = t182;

    // 0x140596821: sub edi, ebx
    rdi = t183;

    // 0x140596823: add edi, 0x1973
    rdi = t184;

    // 0x140596829: shl rdi, 0x30
    rdi = t185;

    // 0x140596837: and rax, rdx
    rax = t186;

    // 0x14059683a: or rax, rdi
    rax = t187;

    // 0x140596844: add r15, rsi
    r15 = t188;

    // 0x140596847: mov rcx, rax
    rcx = v5862;

    // 0x14059684a: sub rcx, r15
    rcx = t189;

    // 0x140596857: add rcx, rax
    rcx = t190;

    // 0x14059685a: sub r14, rsi
    r14 = t191;

    // 0x14059685d: mov rdi, qword ptr [rbp - 8]
    rdi = v4980;

    // 0x140596865: sub r14, rcx
    r14 = v5908;

    // 0x140596868: add rcx, r15
    rcx = v5880;

    // 0x140596875: add rax, rcx
    rax = t192;

    // 0x140596878: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5051;

    // 0x140596880: add rax, r14
    rax = v5940;

    // 0x140596898: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3181;

    // 0x14059689f: sub rdx, rax
    rdx = t193;

    // 0x1405968ac: add rcx, rdx
    rcx = t194;

    // 0x1405968af: mov rdx, rdi
    rdx = v5916;

    // 0x1405968b2: or rdx, rsi
    rdx = v5948;

    // 0x1405968b5: or rdx, qword ptr [rbp - 0x38]
    rdx = v4172;

    // 0x1405968b9: or rdx, qword ptr [rbp - 0x18]
    rdx = v5497;

    // 0x1405968bd: imul rdx, rcx
    rdx = v5994;

    // 0x1405968ce: add rcx, rdx
    rcx = t195;

    // 0x1405968df: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3194;

    // 0x1405968e3: mov rcx, rdx
    rcx = v6060;

    // 0x1405968e9: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3233;

    // 0x1405968f0: and rax, rdi
    rax = t196;

    // 0x1405968f7: mov rcx, rdx
    rcx = v6060;

    // 0x140596901: shr rdi, 0x21
    rdi = t197;

    // 0x14059690e: add rdi, rax
    rdi = v6080;

    // 0x140596913: mov r11, qword ptr [rbp - 0x78]
    r11 = v2792;

    // 0x14059691c: lea r14d, [rdi + r11]
    r14 = t198;

    // 0x140596920: mov r15d, r14d
    r15 = t198;

    // 0x140596923: sub r14d, eax
    r14 = t198;

    // 0x140596926: mov rcx, r11
    rcx = v6133;

    // 0x140596929: shr rcx, 0x17
    rcx = t199;

    // 0x14059692d: mov rax, rdi
    rax = v6123;

    // 0x14059693b: and r15d, r10d
    r15 = t200;

    // 0x14059693e: and r14d, r10d
    r14 = t201;

    // 0x140596941: mov r13, r11
    r13 = v6133;

    // 0x140596944: shr r13, 0x18
    r13 = t202;

    // 0x140596948: mov r8, rdi
    r8 = v6123;

    // 0x140596955: add r8d, r13d
    r8 = t203;

    // 0x14059695d: seta dl
    rdx = t204;

    // 0x14059696a: add r8d, edx
    r8 = t205;

    // 0x14059696d: mov esi, r8d
    rsi = t205;

    // 0x140596970: and esi, r10d
    rsi = t206;

    // 0x140596973: sub r8d, eax
    r8 = t205;

    // 0x140596976: sub r8d, r9d
    r8 = t205;

    // 0x140596979: and r10d, r8d
    r10 = t207;

    // 0x14059697c: shl r8, 0x18
    r8 = t208;

    // 0x140596980: or r14, r8
    r14 = t209;

    // 0x140596983: mov r8, r11
    r8 = v6133;

    // 0x140596986: shr r8, 0x30
    r8 = t210;

    // 0x14059698a: mov r15, rdi
    r15 = v6123;

    // 0x14059699c: seta cl
    rcx = t211;

    // 0x14059699f: add r13d, edx
    r13 = t212;

    // 0x1405969ab: sete bl
    rbx = t213;

    // 0x1405969ae: and ebx, edx
    rbx = t214;

    // 0x1405969b0: or ebx, ecx
    rbx = t215;

    // 0x1405969b7: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2673;

    // 0x1405969be: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5159;

    // 0x1405969c6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5396;

    // 0x1405969ce: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5954;

    // 0x1405969d9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6039;

    // 0x1405969fd: add r15d, r8d
    r15 = t216;

    // 0x140596a00: add r15d, ebx
    r15 = t217;

    // 0x140596a03: sub r15d, edx
    r15 = t217;

    // 0x140596a10: and r14, rax
    r14 = t218;

    // 0x140596a13: shl r15, 0x30
    r15 = t219;

    // 0x140596a17: or r14, r15
    r14 = t220;

    // 0x140596a1a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3002;

    // 0x140596a21: or rdx, qword ptr [rbp - 0x28]
    rdx = v6604;

    // 0x140596a25: mov r10, qword ptr [rbp - 0x10]
    r10 = v5051;

    // 0x140596a29: or rdx, r10
    rdx = v6606;

    // 0x140596a2c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3194;

    // 0x140596a30: mov rax, rcx
    rax = v6622;

    // 0x140596a33: sub rax, r14
    rax = t221;

    // 0x140596a36: imul rax, rdx
    rax = v6626;

    // 0x140596a3a: add rax, r14
    rax = t222;

    // 0x140596a46: sub r11, rax
    r11 = v6133;

    // 0x140596a49: mov rdi, qword ptr [rbp - 8]
    rdi = v4980;

    // 0x140596a4d: mov rcx, rdi
    rcx = v6667;

    // 0x140596a50: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4071;

    // 0x140596a54: or rcx, rsi
    rcx = v6671;

    // 0x140596a57: or rcx, r10
    rcx = v6613;

    // 0x140596a5a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5470;

    // 0x140596a5e: or rcx, rbx
    rcx = v6687;

    // 0x140596a61: mov r8, qword ptr [rbp - 0x38]
    r8 = v4172;

    // 0x140596a65: or rcx, r8
    rcx = v6696;

    // 0x140596a6c: add rcx, rax
    rcx = v6657;

    // 0x140596a6f: mov r9, qword ptr [rbp - 0x60]
    r9 = v3207;

    // 0x140596a73: sub rax, r9
    rax = t223;

    // 0x140596a7a: sub r12, rax
    r12 = v5304;

    // 0x140596a81: add r12, rax
    r12 = v6727;

    // 0x140596a84: lea rax, [r12 + r9]
    rax = v6717;

    // 0x140596a8f: add r12, rax
    r12 = v6751;

    // 0x140596a99: mov rax, qword ptr [rbp - 0xd0]
    rax = v3220;

    // 0x140596aa0: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5862;

    // 0x140596aa7: sub rax, rdi
    rax = t224;

    // 0x140596aaa: imul rax, rdx
    rax = v6788;

    // 0x140596aae: add rax, rdi
    rax = t225;

    // 0x140596abf: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3427;

    // 0x140596ac6: sub r9, rdx
    r9 = t226;

    // 0x140596ad7: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3788;

    // 0x140596aec: add rax, rcx
    rax = v6852;

    // 0x140596af3: add rdx, r9
    rdx = v6830;

    // 0x140596af6: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3246;

    // 0x140596afd: sub r10, rdx
    r10 = t227;

    // 0x140596b00: mov r11, rdx
    r11 = v6866;

    // 0x140596b03: sub rcx, rax
    rcx = v6848;

    // 0x140596b10: add rsi, rcx
    rsi = v6894;

    // 0x140596b13: mov rdx, r8
    rdx = v6696;

    // 0x140596b1e: add r9, rdx
    r9 = v6910;

    // 0x140596b24: mov r15, qword ptr [rbp - 0x50]
    r15 = v4539;

    // 0x140596b30: sub r10, r8
    r10 = v6876;

    // 0x140596b33: add r8, r11
    r8 = v6884;

    // 0x140596b36: add rdx, r11
    rdx = v6884;

    // 0x140596b39: add rdx, r9
    rdx = v6954;

    // 0x140596b3c: mov r9, r10
    r9 = v6938;

    // 0x140596b3f: mov r11, qword ptr [rbp - 0x58]
    r11 = v4567;

    // 0x140596b47: add rdx, r9
    rdx = v6962;

    // 0x140596b4a: sub r14, rdx
    r14 = t228;

    // 0x140596b4d: add r8, r9
    r8 = v6946;

    // 0x140596b50: mov rdx, r10
    rdx = v6938;

    // 0x140596b53: sub rdx, r9
    rdx = v7002;

    // 0x140596b56: mov r10, qword ptr [rbp - 8]
    r10 = v4980;

    // 0x140596b5e: add r8, r14
    r8 = v6994;

    // 0x140596b61: sub rdx, r14
    rdx = v7004;

    // 0x140596b64: mov r14, qword ptr [rbp - 0x10]
    r14 = v5051;

    // 0x140596b6c: add rdx, r8
    rdx = v7018;

    // 0x140596b84: add rdx, qword ptr [rbp - 0x98]
    rdx = t229;

    // 0x140596ba0: sub rcx, rsi
    rcx = v6886;

    // 0x140596bad: add rdi, rcx
    rdi = v7102;

    // 0x140596bb4: sub rcx, rdi
    rcx = v7094;

    // 0x140596bc1: add r8, rcx
    r8 = v7124;

    // 0x140596bc8: sub rcx, r8
    rcx = v7116;

    // 0x140596bd5: add r9, rcx
    r9 = v7146;

    // 0x140596bdc: sub rcx, r9
    rcx = v7138;

    // 0x140596be9: add r10, rcx
    r10 = v7168;

    // 0x140596bf0: add rdx, qword ptr [rbp - 0xe0]
    rdx = v3179;

    // 0x140596bf7: add rdx, rax
    rdx = v7182;

    // 0x140596bfa: add rdx, rsi
    rdx = v7190;

    // 0x140596bfd: add rdx, rdi
    rdx = v7198;

    // 0x140596c00: add rdx, r8
    rdx = v7206;

    // 0x140596c03: add rdx, r9
    rdx = v7214;

    // 0x140596c06: add rdx, r10
    rdx = v7222;

    // 0x140596c1a: mov r12, r13
    r12 = v6445;

    // 0x140596c24: pop rbp
    rbp = v2057;

    // 0x14047a5e8: mov rsp, r12
    rsp = v7256;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6460;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6473;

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
    r9 = v6486;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6638;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6765;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6800;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6709;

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
    rdx = v7040;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v7284;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v7340;

    // 0x14000fc5a: imul r9, r8
    r9 = 0x5b8c3fb556333400;

    // 0x14000fc5e: mov r10, r9
    r10 = v7400;

    // 0x14000fc65: mov rcx, r9
    rcx = v7400;

    // 0x14000fc76: xor r10, rdx
    r10 = 0x31d37f35acaf3399;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t230;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fca0: xor rcx, rax
    rcx = 0xe78726cf4b92eb44;

    // 0x14000fcad: imul rax, r10
    rax = 0xe076a2a09d959d27;

    // 0x14000fcb8: sub rdx, rax
    rdx = 0xd36bd25bbf05263e;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t231;
    *(uint8_t*)0x7fff001fee4e = t232;
    *(uint8_t*)0x7fff001fee4d = t233;
    *(uint8_t*)0x7fff001fee4c = t234;
    *(uint8_t*)0x7fff001fee4b = t235;
    *(uint8_t*)0x7fff001fee4a = t236;
    *(uint8_t*)0x7fff001fee49 = t237;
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
    *(uint8_t*)0x7fff001fee77 = t238;
    *(uint8_t*)0x7fff001fee76 = t239;
    *(uint8_t*)0x7fff001fee75 = t240;
    *(uint8_t*)0x7fff001fee74 = t241;
    *(uint8_t*)0x7fff001fee73 = t242;
    *(uint8_t*)0x7fff001fee72 = t243;
    *(uint8_t*)0x7fff001fee71 = t244;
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
    *(uint8_t*)0x7fff001fee97 = t245;
    *(uint8_t*)0x7fff001fee96 = t246;
    *(uint8_t*)0x7fff001fee95 = t247;
    *(uint8_t*)0x7fff001fee94 = t248;
    *(uint8_t*)0x7fff001fee93 = t249;
    *(uint8_t*)0x7fff001fee92 = t250;
    *(uint8_t*)0x7fff001fee91 = t251;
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
    *(uint8_t*)0x7fff001feecf = t252;
    *(uint8_t*)0x7fff001feece = t253;
    *(uint8_t*)0x7fff001feecd = t254;
    *(uint8_t*)0x7fff001feecc = t255;
    *(uint8_t*)0x7fff001feecb = t256;
    *(uint8_t*)0x7fff001feeca = t257;
    *(uint8_t*)0x7fff001feec9 = t258;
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
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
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
    *(uint8_t*)0x7fff001fef2f = t266;
    *(uint8_t*)0x7fff001fef2e = t267;
    *(uint8_t*)0x7fff001fef2d = t268;
    *(uint8_t*)0x7fff001fef2c = t269;
    *(uint8_t*)0x7fff001fef2b = t270;
    *(uint8_t*)0x7fff001fef2a = t271;
    *(uint8_t*)0x7fff001fef29 = t272;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t273;
    *(uint8_t*)0x7fff001fef3e = t274;
    *(uint8_t*)0x7fff001fef3d = t275;
    *(uint8_t*)0x7fff001fef3c = t276;
    *(uint8_t*)0x7fff001fef3b = t277;
    *(uint8_t*)0x7fff001fef3a = t278;
    *(uint8_t*)0x7fff001fef39 = t279;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t280;
    *(uint8_t*)0x7fff001fef46 = t281;
    *(uint8_t*)0x7fff001fef45 = t282;
    *(uint8_t*)0x7fff001fef44 = t283;
    *(uint8_t*)0x7fff001fef43 = t284;
    *(uint8_t*)0x7fff001fef42 = t285;
    *(uint8_t*)0x7fff001fef41 = t286;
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
    *(uint8_t*)0x7fff001fef67 = t287;
    *(uint8_t*)0x7fff001fef66 = t288;
    *(uint8_t*)0x7fff001fef65 = t289;
    *(uint8_t*)0x7fff001fef64 = t290;
    *(uint8_t*)0x7fff001fef63 = t291;
    *(uint8_t*)0x7fff001fef62 = t292;
    *(uint8_t*)0x7fff001fef61 = t293;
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
    *(uint8_t*)0x7fff001fef97 = t294;
    *(uint8_t*)0x7fff001fef96 = t295;
    *(uint8_t*)0x7fff001fef95 = t296;
    *(uint8_t*)0x7fff001fef94 = t297;
    *(uint8_t*)0x7fff001fef93 = t298;
    *(uint8_t*)0x7fff001fef92 = t299;
    *(uint8_t*)0x7fff001fef91 = t300;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t301;
    *(uint8_t*)0x7fff001fef9e = t302;
    *(uint8_t*)0x7fff001fef9d = t303;
    *(uint8_t*)0x7fff001fef9c = t304;
    *(uint8_t*)0x7fff001fef9b = t305;
    *(uint8_t*)0x7fff001fef9a = t306;
    *(uint8_t*)0x7fff001fef99 = t307;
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
    *(uint8_t*)0x7fff001fefb7 = t308;
    *(uint8_t*)0x7fff001fefb6 = t309;
    *(uint8_t*)0x7fff001fefb5 = t310;
    *(uint8_t*)0x7fff001fefb4 = t311;
    *(uint8_t*)0x7fff001fefb3 = t312;
    *(uint8_t*)0x7fff001fefb2 = t313;
    *(uint8_t*)0x7fff001fefb1 = t314;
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

    // 0x1403b15ab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fd8b3a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fd8b4b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140595e86: push rbp
    *(uint8_t*)0x7fff001fee37 = t287;
    *(uint8_t*)0x7fff001fee36 = t288;
    *(uint8_t*)0x7fff001fee35 = t289;
    *(uint8_t*)0x7fff001fee34 = t290;
    *(uint8_t*)0x7fff001fee33 = t291;
    *(uint8_t*)0x7fff001fee32 = t292;
    *(uint8_t*)0x7fff001fee31 = t293;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140595eab: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t315;
    *(uint8_t*)0x7fff001fedbe = t316;
    *(uint8_t*)0x7fff001fedbd = t317;
    *(uint8_t*)0x7fff001fedbc = t318;
    *(uint8_t*)0x7fff001fedbb = t319;
    *(uint8_t*)0x7fff001fedba = t320;
    *(uint8_t*)0x7fff001fedb9 = t321;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x140595ebb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb2dad4657ca571b0;

    // 0x140595ed1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd5a578a41c5c1a80;

    // 0x140595ee2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd5a578a41c5c1a7f;

    // 0x140595eed: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2869;

    // 0x140595f4d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2836;

    // 0x140595f5e: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x5ac69003b178f3bf;

    // 0x140595f65: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3002;

    // 0x140595f79: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x5ac69003b178f3c0;

    // 0x140595fab: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3071;

    // 0x140595fb9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x8d;
    *(uint8_t*)0x7fff001fedb6 = 0x7;
    *(uint8_t*)0x7fff001fedb5 = 0x88;
    *(uint8_t*)0x7fff001fedb4 = 0xe6;
    *(uint8_t*)0x7fff001fedb3 = 0x9b;
    *(uint8_t*)0x7fff001fedb2 = 0xfc;
    *(uint8_t*)0x7fff001fedb1 = 0x67;
    *(uint64_t*)0x7fff001fedb0 = v3100;

    // 0x140595fc1: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3034;

    // 0x140595fcd: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t322;
    *(uint8_t*)0x7fff001fedf6 = t323;
    *(uint8_t*)0x7fff001fedf5 = t324;
    *(uint8_t*)0x7fff001fedf4 = t325;
    *(uint8_t*)0x7fff001fedf3 = t326;
    *(uint8_t*)0x7fff001fedf2 = t327;
    *(uint8_t*)0x7fff001fedf1 = t328;
    *(uint64_t*)0x7fff001fedf0 = v3136;

    // 0x140595fd6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t329;
    *(uint8_t*)0x7fff001fee06 = t330;
    *(uint8_t*)0x7fff001fee05 = t331;
    *(uint8_t*)0x7fff001fee04 = t332;
    *(uint8_t*)0x7fff001fee03 = t333;
    *(uint8_t*)0x7fff001fee02 = t334;
    *(uint8_t*)0x7fff001fee01 = t335;
    *(uint64_t*)0x7fff001fee00 = v3149;

    // 0x140595fe4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t336;
    *(uint8_t*)0x7fff001fee16 = t337;
    *(uint8_t*)0x7fff001fee15 = t338;
    *(uint8_t*)0x7fff001fee14 = t339;
    *(uint8_t*)0x7fff001fee13 = t340;
    *(uint8_t*)0x7fff001fee12 = t341;
    *(uint8_t*)0x7fff001fee11 = t342;
    *(uint64_t*)0x7fff001fee10 = v3164;

    // 0x140596000: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t343;
    *(uint8_t*)0x7fff001fed96 = t344;
    *(uint8_t*)0x7fff001fed95 = t345;
    *(uint8_t*)0x7fff001fed94 = t346;
    *(uint8_t*)0x7fff001fed93 = t347;
    *(uint8_t*)0x7fff001fed92 = t348;
    *(uint8_t*)0x7fff001fed91 = t349;
    *(uint64_t*)0x7fff001fed90 = v3181;

    // 0x14059600f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3194;

    // 0x14059601b: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t350;
    *(uint8_t*)0x7fff001fedd6 = t351;
    *(uint8_t*)0x7fff001fedd5 = t352;
    *(uint8_t*)0x7fff001fedd4 = t353;
    *(uint8_t*)0x7fff001fedd3 = t354;
    *(uint8_t*)0x7fff001fedd2 = t355;
    *(uint8_t*)0x7fff001fedd1 = t356;
    *(uint64_t*)0x7fff001fedd0 = v3207;

    // 0x140596027: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t357;
    *(uint8_t*)0x7fff001fed66 = t358;
    *(uint8_t*)0x7fff001fed65 = t359;
    *(uint8_t*)0x7fff001fed64 = t360;
    *(uint8_t*)0x7fff001fed63 = t361;
    *(uint8_t*)0x7fff001fed62 = t362;
    *(uint8_t*)0x7fff001fed61 = t363;
    *(uint64_t*)0x7fff001fed60 = v3220;

    // 0x140596036: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t364;
    *(uint8_t*)0x7fff001fed8e = t365;
    *(uint8_t*)0x7fff001fed8d = t366;
    *(uint8_t*)0x7fff001fed8c = t367;
    *(uint8_t*)0x7fff001fed8b = t368;
    *(uint8_t*)0x7fff001fed8a = t369;
    *(uint8_t*)0x7fff001fed89 = t370;
    *(uint64_t*)0x7fff001fed88 = v3233;

    // 0x140596045: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t371;
    *(uint8_t*)0x7fff001fed5e = t372;
    *(uint8_t*)0x7fff001fed5d = t373;
    *(uint8_t*)0x7fff001fed5c = t374;
    *(uint8_t*)0x7fff001fed5b = t375;
    *(uint8_t*)0x7fff001fed5a = t376;
    *(uint8_t*)0x7fff001fed59 = t377;
    *(uint64_t*)0x7fff001fed58 = v3246;

    // 0x140596060: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3179;

    // 0x14059610b: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x140596194: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v3427;

    // 0x14059620b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfab7d104457d3a23;

    // 0x140596218: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3788;

    // 0x14059630a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4071;

    // 0x140596356: mov qword ptr [rcx + r10], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v3417;

    // 0x14059635c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4172;

    // 0x140596474: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x38;
    *(uint8_t*)0x7fff001fedee = 0x93;
    *(uint8_t*)0x7fff001feded = 0xea;
    *(uint8_t*)0x7fff001fedec = 0xe2;
    *(uint8_t*)0x7fff001fedeb = 0xd5;
    *(uint8_t*)0x7fff001fedea = 0x51;
    *(uint8_t*)0x7fff001fede9 = 0x45;
    *(uint64_t*)0x7fff001fede8 = v3359;

    // 0x140596488: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4539;

    // 0x1405964a1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4567;

    // 0x1405964d4: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t378;
    *(uint8_t*)0x7fff001fed9e = t379;
    *(uint8_t*)0x7fff001fed9d = t380;
    *(uint8_t*)0x7fff001fed9c = t381;
    *(uint8_t*)0x7fff001fed9b = t382;
    *(uint8_t*)0x7fff001fed9a = t383;
    *(uint8_t*)0x7fff001fed99 = t384;
    *(uint64_t*)0x7fff001fed98 = v4638;

    // 0x1405965fc: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4980;

    // 0x14059666e: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5051;

    // 0x140596675: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x4d;
    *(uint8_t*)0x7fff001fee16 = 0x1b;
    *(uint8_t*)0x7fff001fee15 = 0x6c;
    *(uint8_t*)0x7fff001fee14 = 0x2d;
    *(uint8_t*)0x7fff001fee13 = 0x86;
    *(uint8_t*)0x7fff001fee12 = 0xc4;
    *(uint8_t*)0x7fff001fee11 = 0x8;
    *(uint64_t*)0x7fff001fee10 = v5159;

    // 0x14059672e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t385;
    *(uint8_t*)0x7fff001fedf6 = t386;
    *(uint8_t*)0x7fff001fedf5 = t387;
    *(uint8_t*)0x7fff001fedf4 = t388;
    *(uint8_t*)0x7fff001fedf3 = t389;
    *(uint8_t*)0x7fff001fedf2 = t390;
    *(uint8_t*)0x7fff001fedf1 = t391;
    *(uint64_t*)0x7fff001fedf0 = v5396;

    // 0x140596760: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5452;

    // 0x140596767: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5470;

    // 0x140596775: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5497;

    // 0x140596786: mov edi, r13d
    *(bytes<0>*)<sym> = t392;

    // 0x140596789: and edi, r10d
    *(bytes<0>*)<sym> = t393;

    // 0x140596792: mov ecx, r13d
    *(bytes<0>*)<sym> = t392;

    // 0x140596795: and ecx, r11d
    *(bytes<0>*)<sym> = t394;

    // 0x140596798: add ecx, ecx
    *(bytes<0>*)<sym> = t395;

    // 0x14059679a: add r11d, r13d
    *(bytes<0>*)<sym> = t396;

    // 0x14059679d: and r11d, r10d
    *(bytes<0>*)<sym> = t397;

    // 0x1405967a0: neg ecx
    *(bytes<0>*)<sym> = t398;

    // 0x1405967a2: lea eax, [rcx + r13]
    *(bytes<0>*)<sym> = t399;

    // 0x1405967a6: add eax, 0x4f705
    *(bytes<0>*)<sym> = t400;

    // 0x1405967ab: and eax, r10d
    *(bytes<0>*)<sym> = t401;

    // 0x1405967b5: mov r9d, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x1405967b8: and r9d, r10d
    *(bytes<0>*)<sym> = t403;

    // 0x1405967c2: and r8d, 0x32c042
    *(bytes<0>*)<sym> = t404;

    // 0x1405967cb: cmp eax, r11d
    *(bytes<0>*)<sym> = t405;

    // 0x1405967d1: cmp r11d, edi
    *(bytes<0>*)<sym> = t406;

    // 0x1405967d4: adc ecx, 0x196021
    *(bytes<0>*)<sym> = t407;

    // 0x1405967dc: sub edx, r8d
    *(bytes<0>*)<sym> = t408;

    // 0x1405967df: sub edx, ebx
    *(bytes<0>*)<sym> = t409;

    // 0x1405967eb: and r11d, r10d
    *(bytes<0>*)<sym> = t410;

    // 0x1405967f9: and r13d, 0x32e6
    *(bytes<0>*)<sym> = t411;

    // 0x140596800: and ecx, r10d
    *(bytes<0>*)<sym> = t412;

    // 0x140596805: or r8d, ebx
    *(bytes<0>*)<sym> = t413;

    // 0x14059680b: and edx, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x14059680f: cmp r11d, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x140596815: or ebx, edx
    *(bytes<0>*)<sym> = t416;

    // 0x140596817: or ebx, r13d
    *(bytes<0>*)<sym> = t417;

    // 0x14059681a: cmp ecx, r9d
    *(bytes<0>*)<sym> = t418;

    // 0x140596821: sub edi, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x140596823: add edi, 0x1973
    *(bytes<0>*)<sym> = t420;

    // 0x14059683d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t421;
    *(uint8_t*)0x7fff001feda6 = t422;
    *(uint8_t*)0x7fff001feda5 = t423;
    *(uint8_t*)0x7fff001feda4 = t424;
    *(uint8_t*)0x7fff001feda3 = t425;
    *(uint8_t*)0x7fff001feda2 = t426;
    *(uint8_t*)0x7fff001feda1 = t427;
    *(uint64_t*)0x7fff001feda0 = v5862;

    // 0x140596883: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t428;
    *(uint8_t*)0x7fff001fedae = t429;
    *(uint8_t*)0x7fff001fedad = t430;
    *(uint8_t*)0x7fff001fedac = t431;
    *(uint8_t*)0x7fff001fedab = t432;
    *(uint8_t*)0x7fff001fedaa = t433;
    *(uint8_t*)0x7fff001feda9 = t434;
    *(uint64_t*)0x7fff001feda8 = v5954;

    // 0x1405968d1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t435;
    *(uint8_t*)0x7fff001fee1e = t436;
    *(uint8_t*)0x7fff001fee1d = t437;
    *(uint8_t*)0x7fff001fee1c = t438;
    *(uint8_t*)0x7fff001fee1b = t439;
    *(uint8_t*)0x7fff001fee1a = t440;
    *(uint8_t*)0x7fff001fee19 = t441;
    *(uint64_t*)0x7fff001fee18 = v6039;

    // 0x14059691c: lea r14d, [rdi + r11]
    *(bytes<0>*)<sym> = t442;

    // 0x14059693b: and r15d, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x14059693e: and r14d, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x140596955: add r8d, r13d
    *(bytes<0>*)<sym> = t444;

    // 0x14059695a: cmp esi, r15d
    *(bytes<0>*)<sym> = t445;

    // 0x140596963: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059696a: add r8d, edx
    *(bytes<0>*)<sym> = t446;

    // 0x140596970: and esi, r10d
    *(bytes<0>*)<sym> = t447;

    // 0x140596979: and r10d, r8d
    *(bytes<0>*)<sym> = t448;

    // 0x14059699a: cmp ebx, esi
    *(bytes<0>*)<sym> = t449;

    // 0x14059699f: add r13d, edx
    *(bytes<0>*)<sym> = t450;

    // 0x1405969a4: test r13d, 0xffffff
    *(bytes<0>*)<sym> = t451;

    // 0x1405969ae: and ebx, edx
    *(bytes<0>*)<sym> = t452;

    // 0x1405969b0: or ebx, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x1405969b4: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405969c2: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = 0x4d;
    *(uint8_t*)0x7fff001fee46 = 0x1b;
    *(uint8_t*)0x7fff001fee45 = 0x6c;
    *(uint8_t*)0x7fff001fee44 = 0x2d;
    *(uint8_t*)0x7fff001fee43 = 0x86;
    *(uint8_t*)0x7fff001fee42 = 0xc4;
    *(uint8_t*)0x7fff001fee41 = 0x8;
    *(uint64_t*)0x7fff001fee40 = v6447;

    // 0x1405969ca: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t454;
    *(uint8_t*)0x7fff001fee4e = t455;
    *(uint8_t*)0x7fff001fee4d = t456;
    *(uint8_t*)0x7fff001fee4c = t457;
    *(uint8_t*)0x7fff001fee4b = t458;
    *(uint8_t*)0x7fff001fee4a = t459;
    *(uint8_t*)0x7fff001fee49 = t460;
    *(uint64_t*)0x7fff001fee48 = v6460;

    // 0x1405969d5: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t461;
    *(uint8_t*)0x7fff001fee76 = t462;
    *(uint8_t*)0x7fff001fee75 = t463;
    *(uint8_t*)0x7fff001fee74 = t464;
    *(uint8_t*)0x7fff001fee73 = t465;
    *(uint8_t*)0x7fff001fee72 = t466;
    *(uint8_t*)0x7fff001fee71 = t467;
    *(uint64_t*)0x7fff001fee70 = v6473;

    // 0x1405969dd: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t468;
    *(uint8_t*)0x7fff001fef2e = t469;
    *(uint8_t*)0x7fff001fef2d = t470;
    *(uint8_t*)0x7fff001fef2c = t471;
    *(uint8_t*)0x7fff001fef2b = t472;
    *(uint8_t*)0x7fff001fef2a = t473;
    *(uint8_t*)0x7fff001fef29 = t474;
    *(uint64_t*)0x7fff001fef28 = v6486;

    // 0x1405969ee: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405969fd: add r15d, r8d
    *(bytes<0>*)<sym> = t475;

    // 0x140596a00: add r15d, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x140596a3d: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t477;
    *(uint8_t*)0x7fff001fef36 = t478;
    *(uint8_t*)0x7fff001fef35 = t479;
    *(uint8_t*)0x7fff001fef34 = t480;
    *(uint8_t*)0x7fff001fef33 = t481;
    *(uint8_t*)0x7fff001fef32 = t482;
    *(uint8_t*)0x7fff001fef31 = t483;
    *(uint64_t*)0x7fff001fef30 = v6638;

    // 0x140596a92: mov qword ptr [r13 + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t484;
    *(uint8_t*)0x7fff001fef3e = t485;
    *(uint8_t*)0x7fff001fef3d = t486;
    *(uint8_t*)0x7fff001fef3c = t487;
    *(uint8_t*)0x7fff001fef3b = t488;
    *(uint8_t*)0x7fff001fef3a = t489;
    *(uint8_t*)0x7fff001fef39 = t490;
    *(uint64_t*)0x7fff001fef38 = v6765;

    // 0x140596ab1: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t491;
    *(uint8_t*)0x7fff001fef46 = t492;
    *(uint8_t*)0x7fff001fef45 = t493;
    *(uint8_t*)0x7fff001fef44 = t494;
    *(uint8_t*)0x7fff001fef43 = t495;
    *(uint8_t*)0x7fff001fef42 = t496;
    *(uint8_t*)0x7fff001fef41 = t497;
    *(uint64_t*)0x7fff001fef40 = v6800;

    // 0x140596ab8: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v6709;

    // 0x140596b6f: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v7040;

    // 0x140596b8b: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t498;
    *(uint8_t*)0x7fff001fefde = t499;
    *(uint8_t*)0x7fff001fefdd = t500;
    *(uint8_t*)0x7fff001fefdc = t501;
    *(uint8_t*)0x7fff001fefdb = t502;
    *(uint8_t*)0x7fff001fefda = t503;
    *(uint8_t*)0x7fff001fefd9 = t504;
    *(uint64_t*)0x7fff001fefd8 = v7069;

    // 0x14047a5eb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x14047a5f0;

    // 0x14047a5f8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xa5;
    *(uint64_t*)0x7fff001feff8 = 0x14047a5fc;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t505;
    *(uint8_t*)0x7fff001feff6 = t506;
    *(uint8_t*)0x7fff001feff5 = t507;
    *(uint8_t*)0x7fff001feff4 = t508;
    *(uint8_t*)0x7fff001feff3 = t509;
    *(uint8_t*)0x7fff001feff2 = t510;
    *(uint8_t*)0x7fff001feff1 = t511;
    *(uint64_t*)0x7fff001feff0 = v7304;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t512;
    *(uint8_t*)0x7fff001fefee = t513;
    *(uint8_t*)0x7fff001fefed = t514;
    *(uint8_t*)0x7fff001fefec = t515;
    *(uint8_t*)0x7fff001fefeb = t516;
    *(uint8_t*)0x7fff001fefea = t517;
    *(uint8_t*)0x7fff001fefe9 = t518;
    *(uint64_t*)0x7fff001fefe8 = v7334;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0xd36bd25bbf053df8: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = 0xd2;
```
