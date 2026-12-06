# Devirtualized pseudocode — chain bdll_1803cffa4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cffa4` |
| seed | `0xb4421b6b058af57e` |
| insns_emulated | `1059` |
| expected_insns | `965` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 944 |
| raw mem_writes | 1139 |
| stmts after lifting | 2083 |
| constant-only writes before fold | 1165 |
| constant-only writes after fold  | 1165 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 546 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x635294e55e67e273
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x0)
    t2 = (v3820 ^ v3816)
    t3 = (v3822 * v3816)
    t4 = (v3833 >> 0x3c)
    t5 = (v3842 >> 0x20)
    t6 = (v3844 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
    t7 = (v3851 ^ v3829)
    t8 = (v3867 ^ v3865)
    t9 = (v3871 * v3865)
   t10 = (v3882 >> 0x3c)
   t11 = (v3891 >> 0x20)
   t12 = (v3893 >> (zext<64>(extract<7:0>(v3884)) & 0x3f))
   t13 = (v3858 * v3816)
   t14 = (v3900 ^ v3878)
   t15 = (v3911 * v3865)
   t16 = (v3926 ^ v3924)
   t17 = (v3928 * v3924)
   t18 = (v3939 >> 0x3c)
   t19 = (v3948 >> 0x20)
   t20 = (v3950 >> (zext<64>(extract<7:0>(v3941)) & 0x3f))
   t21 = (v3957 ^ v3935)
   t22 = (v3964 * v3924)
   t23 = (v3971 ^ v3907)
   t24 = (v3982 ^ v3975)
   t25 = (v3993 ^ v3991)
   t26 = (v3995 * v3991)
   t27 = (v4006 >> 0x3c)
   t28 = (v4015 >> 0x20)
   t29 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t30 = (v4024 ^ v4002)
   t31 = (v4031 * v3991)
   t32 = (v4038 ^ v3907)
   t33 = (v4049 ^ v4042)
   t34 = (v3922 ^ v3907)
   t35 = (v4136 + v4118)
   t36 = (v4051 | v3984)
   t37 = concat(0x0, ((v4158 == 1) ? 0x1 : 0x0))
   t38 = (v4164 ^ v4162)
   t39 = (v4166 * v4162)
   t40 = (v4177 >> 0x3c)
   t41 = (v4186 >> 0x20)
   t42 = (v4188 >> (zext<64>(extract<7:0>(v4179)) & 0x3f))
   t43 = (v4195 ^ v4173)
   t44 = (v4202 * v4162)
   t45 = (v4209 ^ v3907)
   t46 = concat(0x0, ((v4235 == 1) ? 0x1 : 0x0))
   t47 = (v4243 ^ v4241)
   t48 = (v4245 * v4241)
   t49 = (v4256 >> 0x3c)
   t50 = (v4265 >> 0x20)
   t51 = (v4267 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
   t52 = zext<?>(v4281)
   t53 = (v4274 ^ v4252)
   t54 = (v4300 * v4241)
   t55 = (v4313 ^ v4311)
   t56 = (v4315 * v4311)
   t57 = (v4326 >> 0x3c)
   t58 = (v4335 >> 0x20)
   t59 = (v4337 >> (zext<64>(extract<7:0>(v4328)) & 0x3f))
   t60 = (v4344 ^ v4322)
   t61 = (v4351 * v4311)
   t62 = (v4138 * v4282)
   t63 = (v4403 - v4362)
   t64 = (v4405 + 0x42b0e)
   t65 = (v4307 ^ v4358)
   t66 = (v4432 ^ v4425)
   t67 = (v4447 ^ v4445)
   t68 = (v4449 * v4445)
   t69 = (v4460 >> 0x3c)
   t70 = (v4469 >> 0x20)
   t71 = (v4471 >> (zext<64>(extract<7:0>(v4462)) & 0x3f))
   t72 = (v4478 ^ v4456)
   t73 = (v4485 * v4445)
   t74 = (v4492 ^ v4358)
   t75 = (v4503 ^ v4496)
   t76 = (v4505 | v4434)
   t77 = (v3416 ^ v4523)
   t78 = (v4525 * v4523)
   t79 = (v4536 >> 0x3c)
   t80 = (v4545 >> 0x20)
   t81 = (v4547 >> (zext<64>(extract<7:0>(v4538)) & 0x3f))
   t82 = (v4554 ^ v4532)
   t83 = (v4561 * v4523)
   t84 = (v4568 ^ v4358)
   t85 = (v4579 ^ v4572)
   t86 = (v4581 | v4516)
   t87 = concat(0x0, ((v4604 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4648)
   t89 = zext<?>(v4656)
   t90 = (v4421 + v4362)
   t91 = (v4686 - v4693)
   t92 = (v4709 + v4701)
   t93 = (v4711 * v4657)
   t94 = (v4719 + v4693)
   t95 = (v4735 ^ v4731)
   t96 = (v4737 * v4731)
   t97 = (v4748 >> 0x3c)
   t98 = (v4757 >> 0x20)
   t99 = (v4759 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
  t100 = (v4766 ^ v4744)
  t101 = (v4782 ^ v4780)
  t102 = (v4784 * v4780)
  t103 = (v4795 >> 0x3c)
  t104 = (v4804 >> 0x20)
  t105 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
  t106 = (v4773 * v4731)
  t107 = (v4813 ^ v4791)
  t108 = (v4824 * v4780)
  t109 = (v4831 ^ v4820)
  t110 = (v4844 ^ v4842)
  t111 = (v4846 * v4842)
  t112 = (v4857 >> 0x3c)
  t113 = (v4866 >> 0x20)
  t114 = (v4868 >> (zext<64>(extract<7:0>(v4859)) & 0x3f))
  t115 = (v4882 ^ v4835)
  t116 = (v4875 ^ v4853)
  t117 = (v4904 * v4842)
  t118 = (v4911 ^ v4820)
  t119 = (v4922 ^ v4915)
  t120 = concat(extract<63:8>(v4358), 0x0)
  t121 = zext<?>(v4944)
  t122 = concat(extract<63:8>(v4945), 0x0)
  t123 = (v4965 - v4723)
  t124 = (v4992 | v4924)
  t125 = concat(extract<63:8>(v4924), ((v4999 == 1) ? 0x1 : 0x0))
  t126 = (v5005 ^ v5003)
  t127 = (v5009 * v5003)
  t128 = (v5020 >> 0x3c)
  t129 = (v5029 >> 0x20)
  t130 = (v5031 >> (zext<64>(extract<7:0>(v5022)) & 0x3f))
  t131 = (v5038 ^ v5016)
  t132 = (v5045 * v5003)
  t133 = concat(extract<63:8>(v4924), 0x0)
  t134 = (v5052 ^ v4820)
  t135 = (v5070 ^ v5063)
  t136 = concat(0x0, ((v5077 == 1) ? 0x1 : 0x0))
  t137 = (v5118 ^ v5116)
  t138 = (v5120 * v5116)
  t139 = (v5131 >> 0x3c)
  t140 = (v5140 >> 0x20)
  t141 = (v5142 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
  t142 = (v5149 ^ v5127)
  t143 = (v5156 * v5116)
  t144 = (v5163 ^ v4820)
  t145 = (v5185 - v4723)
  t146 = (v5203 + v5195)
  t147 = (v5344 - v5336)
  t148 = concat(extract<63:8>(v4496), 0x0)
  t149 = zext<?>(v5524)
  t150 = concat(extract<63:8>(v5525), 0x0)
  t151 = (v5636 - v4723)
  t152 = (v5670 + v5662)
  t153 = (v5336 + v3325)
  t154 = (v5696 + v5688)
  t155 = concat(0x0, ((v4510 == 0) ? 0x1 : 0x0))
  t156 = concat(0x0, ((v4586 == 0) ? 0x1 : 0x0))
  t157 = concat(0x0, (((v4510 == 0) ? 0x1 : 0x0) | ((v4586 == 0) ? 0x1 : 0x0)))
  t158 = concat(0xc5ac7aa985327b, ((v4439 == 0) ? 0x1 : 0x0))
  t159 = concat(0x0, ((((v4510 == 0) ? 0x1 : 0x0) | ((v4586 == 0) ? 0x1 : 0x0)) | ((v4439 == 0) ? 0x1 : 0x0)))
  t160 = concat(extract<63:8>(v5732), 0x0)
  t161 = concat(extract<63:8>(v4723), 0x0)
  t162 = zext<?>(v5792)
  t163 = (v5931 | v4884)
  t164 = (v5933 | v4924)
  t165 = concat(0x0, ((v5985 == 0) ? 0x1 : 0x0))
  t166 = concat(0x0, (((v5985 == 0) ? 0x1 : 0x0) | 0x1))
  t167 = zext<?>(v6040)
  t168 = zext<?>(v6043)
  t169 = concat(0x0, (((v4586 == 0) ? 0x1 : 0x0) | ((v4439 == 0) ? 0x1 : 0x0)))
  t170 = concat(0x0, ((((v4586 == 0) ? 0x1 : 0x0) | ((v4439 == 0) ? 0x1 : 0x0)) | ((v4510 == 0) ? 0x1 : 0x0)))
  t171 = zext<?>(v6080)
  t172 = (v6223 ^ v6231)
  t173 = (v6240 - v6233)
  t174 = (v6358 * v6354)
  t175 = (v6360 + v6364)
  t176 = (v6378 - v6374)
  t177 = (v6380 * v4657)
  t178 = (v6401 + v6374)
  t179 = (v6394 - v6403)
  t180 = (v6411 - v6388)
  t181 = (v6427 + v6419)
  t182 = (v6448 ^ v6231)
  t183 = (v6364 + v6456)
  t184 = (v6456 * v6354)
  t185 = (v6469 + v6364)
  t186 = (v6465 + v6364)
  t187 = (v6471 - v6374)
  t188 = (v6463 - v6374)
  t189 = (v6479 - v6374)
  t190 = (v6511 - v6388)
  t191 = (v6495 - v6388)
  t192 = (v6503 - v6388)
  t193 = (v6403 + v6388)
  t194 = (v6631 + v6623)
  t195 = zext<?>(v6757)
  t196 = (v6758 ^ v6732)
  t197 = -(v6769)
  t198 = (v6826 | v6828)
  t199 = (v6830 * v6816)
  t200 = (v6860 - v6769)
  t201 = (v6874 - v6837)
  t202 = (v6837 + v6769)
  t203 = (v6816 - v6837)
  t204 = (v7000 | v6824)
  t205 = (v7007 * v6974)
  t206 = (v7022 + v7016)
  t207 = (v7094 - v7096)
  t208 = (v7110 | v6828)
  t209 = (v7106 + v7096)
  t210 = (v7232 * v7230)
  t211 = (v7234 + v7058)
  t212 = (v7238 - v7222)
  t213 = (v7256 + v7248)
  t214 = (v7248 + v5167)
  t215 = (v7286 + v7278)
  t216 = (v7300 - v7222)
  t217 = (v7328 + v7326)
  t218 = (v7222 + v3325)
  t219 = (v7362 + v7354)
  t220 = (v7395 * v7397)
  t221 = (v7403 + v7399)
  t222 = (v7405 * v7014)
  t223 = (v7399 - v7413)
  t224 = (v7432 + v7424)
  t225 = (v7454 + v7446)
  t226 = (v7468 + v7230)
  t227 = (v7240 + v7413)
  t228 = (v7520 + v7512)
  t229 = (v7522 + v5732)
  t230 = (v7684 * v7682)
  t231 = (v7690 >> 0x20)
  t232 = (v7699 >> 0x3c)
  t233 = (v7692 >> (zext<64>(extract<7:0>(v7701)) & 0x3f))
  t234 = (v7708 ^ v7686)
  t235 = (v7715 * v7682)
  t236 = (v7722 ^ v7570)
  t237 = (v7733 * v7726)
  t238 = (v7739 ^ v7735)
  t239 = (v7748 * v7726)
  t240 = (v7754 ^ v7750)
  t241 = (v7763 * v7726)
  t242 = (v7769 ^ v7765)
  t243 = extract<63:0>(bvudiv(0x0, zext<?>(v7678)))
  t244 = extract<63:0>(bvurem(0x0, zext<?>(v7678)))
  t245 = extract<63:56>(v2059)
  t246 = extract<55:48>(v2059)
  t247 = extract<47:40>(v2059)
  t248 = extract<39:32>(v2059)
  t249 = extract<31:24>(v2059)
  t250 = extract<23:16>(v2059)
  t251 = extract<15:8>(v2059)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2056)
  t260 = extract<55:48>(v2056)
  t261 = extract<47:40>(v2056)
  t262 = extract<39:32>(v2056)
  t263 = extract<31:24>(v2056)
  t264 = extract<23:16>(v2056)
  t265 = extract<15:8>(v2056)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2055)
  t281 = extract<55:48>(v2055)
  t282 = extract<47:40>(v2055)
  t283 = extract<39:32>(v2055)
  t284 = extract<31:24>(v2055)
  t285 = extract<23:16>(v2055)
  t286 = extract<15:8>(v2055)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2051)
  t295 = extract<55:48>(v2051)
  t296 = extract<47:40>(v2051)
  t297 = extract<39:32>(v2051)
  t298 = extract<31:24>(v2051)
  t299 = extract<23:16>(v2051)
  t300 = extract<15:8>(v2051)
  t301 = extract<63:56>(v2247)
  t302 = extract<55:48>(v2247)
  t303 = extract<47:40>(v2247)
  t304 = extract<39:32>(v2247)
  t305 = extract<31:24>(v2247)
  t306 = extract<23:16>(v2247)
  t307 = extract<15:8>(v2247)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v3338)
  t330 = extract<55:48>(v3338)
  t331 = extract<47:40>(v3338)
  t332 = extract<39:32>(v3338)
  t333 = extract<31:24>(v3338)
  t334 = extract<23:16>(v3338)
  t335 = extract<15:8>(v3338)
  t336 = extract<63:56>(v3377)
  t337 = extract<55:48>(v3377)
  t338 = extract<47:40>(v3377)
  t339 = extract<39:32>(v3377)
  t340 = extract<31:24>(v3377)
  t341 = extract<23:16>(v3377)
  t342 = extract<15:8>(v3377)
  t343 = extract<63:56>(v3390)
  t344 = extract<55:48>(v3390)
  t345 = extract<47:40>(v3390)
  t346 = extract<39:32>(v3390)
  t347 = extract<31:24>(v3390)
  t348 = extract<23:16>(v3390)
  t349 = extract<15:8>(v3390)
  t350 = extract<63:56>(v3403)
  t351 = extract<55:48>(v3403)
  t352 = extract<47:40>(v3403)
  t353 = extract<39:32>(v3403)
  t354 = extract<31:24>(v3403)
  t355 = extract<23:16>(v3403)
  t356 = extract<15:8>(v3403)
  t357 = extract<63:56>(v3418)
  t358 = extract<55:48>(v3418)
  t359 = extract<47:40>(v3418)
  t360 = extract<39:32>(v3418)
  t361 = extract<31:24>(v3418)
  t362 = extract<23:16>(v3418)
  t363 = extract<15:8>(v3418)
  t364 = extract<63:56>(v3431)
  t365 = extract<55:48>(v3431)
  t366 = extract<47:40>(v3431)
  t367 = extract<39:32>(v3431)
  t368 = extract<31:24>(v3431)
  t369 = extract<23:16>(v3431)
  t370 = extract<15:8>(v3431)
  t371 = extract<63:56>(v4118)
  t372 = extract<55:48>(v4118)
  t373 = extract<47:40>(v4118)
  t374 = extract<39:32>(v4118)
  t375 = extract<31:24>(v4118)
  t376 = extract<23:16>(v4118)
  t377 = extract<15:8>(v4118)
  t378 = (v4213 - v4220)
  t379 = (extract<31:0>(v4239) & extract<31:0>(v4160))
  t380 = extract<63:56>(v4282)
  t381 = extract<55:48>(v4282)
  t382 = extract<47:40>(v4282)
  t383 = extract<39:32>(v4282)
  t384 = extract<31:24>(v4281)
  t385 = extract<23:16>(v4281)
  t386 = extract<15:8>(v4281)
  t387 = ((v4439 == 0) ? 0x1 : 0x0)
  t388 = ((v4510 == 0) ? 0x1 : 0x0)
  t389 = ((v4586 == 0) ? 0x1 : 0x0)
  t390 = (extract<31:0>(v4606) | 0x1)
  t391 = (v4648 & 0x1)
  t392 = extract<63:56>(v4657)
  t393 = extract<55:48>(v4657)
  t394 = extract<47:40>(v4657)
  t395 = extract<39:32>(v4657)
  t396 = extract<31:24>(v4656)
  t397 = extract<23:16>(v4656)
  t398 = extract<15:8>(v4656)
  t399 = extract<63:56>(v4884)
  t400 = extract<55:48>(v4884)
  t401 = extract<47:40>(v4884)
  t402 = extract<39:32>(v4884)
  t403 = extract<31:24>(v4884)
  t404 = extract<23:16>(v4884)
  t405 = extract<15:8>(v4884)
  t406 = extract<63:56>(v4924)
  t407 = extract<55:48>(v4924)
  t408 = extract<47:40>(v4924)
  t409 = extract<39:32>(v4924)
  t410 = extract<31:24>(v4924)
  t411 = extract<23:16>(v4924)
  t412 = extract<15:8>(v4924)
  t413 = extract<31:0>(v4942)
  t414 = extract<63:56>(v5072)
  t415 = extract<55:48>(v5072)
  t416 = extract<47:40>(v5072)
  t417 = extract<39:32>(v5072)
  t418 = extract<31:24>(v5072)
  t419 = extract<23:16>(v5072)
  t420 = extract<15:8>(v5072)
  t421 = extract<63:56>(v5167)
  t422 = extract<55:48>(v5167)
  t423 = extract<47:40>(v5167)
  t424 = extract<39:32>(v5167)
  t425 = extract<31:24>(v5167)
  t426 = extract<23:16>(v5167)
  t427 = extract<15:8>(v5167)
  t428 = extract<31:0>(v5388)
  t429 = extract<63:56>(v5732)
  t430 = extract<55:48>(v5732)
  t431 = extract<47:40>(v5732)
  t432 = extract<39:32>(v5732)
  t433 = extract<31:24>(v5732)
  t434 = extract<23:16>(v5732)
  t435 = extract<15:8>(v5732)
  t436 = ((((v4510 == 0) ? 0x1 : 0x0) | ((v4586 == 0) ? 0x1 : 0x0)) | ((v4439 == 0) ? 0x1 : 0x0))
  t437 = zext<?>(v5791)
  t438 = extract<63:56>(v6006)
  t439 = extract<55:48>(v6006)
  t440 = extract<47:40>(v6006)
  t441 = extract<39:32>(v6006)
  t442 = extract<31:24>(v6006)
  t443 = extract<23:16>(v6006)
  t444 = extract<15:8>(v6006)
  t445 = (((v5985 == 0) ? 0x1 : 0x0) | 0x1)
  t446 = zext<?>(v6039)
  t447 = (v6040 & 0x1)
  t448 = ((((v4586 == 0) ? 0x1 : 0x0) | ((v4439 == 0) ? 0x1 : 0x0)) | ((v4510 == 0) ? 0x1 : 0x0))
  t449 = zext<?>(v6079)
  t450 = extract<63:56>(v6254)
  t451 = extract<55:48>(v6254)
  t452 = extract<47:40>(v6254)
  t453 = extract<39:32>(v6254)
  t454 = extract<31:24>(v6254)
  t455 = extract<23:16>(v6254)
  t456 = extract<15:8>(v6254)
  t457 = extract<63:56>(v6647)
  t458 = extract<55:48>(v6647)
  t459 = extract<47:40>(v6647)
  t460 = extract<39:32>(v6647)
  t461 = extract<31:24>(v6647)
  t462 = extract<23:16>(v6647)
  t463 = extract<15:8>(v6647)
  t464 = extract<63:56>(v6700)
  t465 = extract<55:48>(v6700)
  t466 = extract<47:40>(v6700)
  t467 = extract<39:32>(v6700)
  t468 = extract<31:24>(v6700)
  t469 = extract<23:16>(v6700)
  t470 = extract<15:8>(v6700)
  t471 = (extract<31:0>(v6670) * 0xc4067bc5)
  t472 = extract<63:56>(v6934)
  t473 = extract<55:48>(v6934)
  t474 = extract<47:40>(v6934)
  t475 = extract<39:32>(v6934)
  t476 = extract<31:24>(v6934)
  t477 = extract<23:16>(v6934)
  t478 = extract<15:8>(v6934)
  t479 = extract<63:56>(v7030)
  t480 = extract<55:48>(v7030)
  t481 = extract<47:40>(v7030)
  t482 = extract<39:32>(v7030)
  t483 = extract<31:24>(v7030)
  t484 = extract<23:16>(v7030)
  t485 = extract<15:8>(v7030)
  t486 = extract<63:56>(v7376)
  t487 = extract<55:48>(v7376)
  t488 = extract<47:40>(v7376)
  t489 = extract<39:32>(v7376)
  t490 = extract<31:24>(v7376)
  t491 = extract<23:16>(v7376)
  t492 = extract<15:8>(v7376)
  t493 = extract<63:56>(v7606)
  t494 = extract<55:48>(v7606)
  t495 = extract<47:40>(v7606)
  t496 = extract<39:32>(v7606)
  t497 = extract<31:24>(v7606)
  t498 = extract<23:16>(v7606)
  t499 = extract<15:8>(v7606)
  t500 = extract<63:56>(v7598)
  t501 = extract<55:48>(v7598)
  t502 = extract<47:40>(v7598)
  t503 = extract<39:32>(v7598)
  t504 = extract<31:24>(v7598)
  t505 = extract<23:16>(v7598)
  t506 = extract<15:8>(v7598)
  t507 = (v7756 & v7741)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801725fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805ac808: mov rbp, rsp
    rbp = v2783;

    // 0x1805ac812: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1805ac81e: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1805ac834: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x1805ac859: mov rsi, r12
    rsi = v2673;

    // 0x1805ac86a: mov r10, rcx
    r10 = v2872;

    // 0x1805ac86d: mov rdx, rcx
    rdx = v2872;

    // 0x1805ac870: xor r10, rdi
    r10 = v2874;

    // 0x1805ac877: mov rcx, r10
    rcx = v2887;

    // 0x1805ac87e: mov r12, r10
    r12 = v2887;

    // 0x1805ac895: mov r11, rdx
    r11 = v2878;

    // 0x1805ac898: xor r11, r10
    r11 = v2923;

    // 0x1805ac89f: mov rcx, r11
    rcx = v2934;

    // 0x1805ac8a6: mov rbx, r11
    rbx = v2934;

    // 0x1805ac8d9: mov r11, rdx
    r11 = v2878;

    // 0x1805ac8e0: xor r11, r10
    r11 = v2998;

    // 0x1805ac8e7: mov rcx, r11
    rcx = v3020;

    // 0x1805ac8ee: mov rbx, r11
    rbx = v3020;

    // 0x1805ac915: or rcx, rdi
    rcx = v2987;

    // 0x1805ac925: mov r10, rdx
    r10 = v2878;

    // 0x1805ac928: xor r10, rdi
    r10 = v3096;

    // 0x1805ac92f: mov rcx, r10
    rcx = v3107;

    // 0x1805ac936: mov r11, r10
    r11 = v3107;

    // 0x1805ac966: imul rax, rdi
    rax = v2862;

    // 0x1805ac974: mov rdx, r14
    rdx = v2841;

    // 0x1805ac98d: seta r15b
    r15 = t1;

    // 0x1805ac9c1: mov r11, r10
    r11 = v3260;

    // 0x1805ac9d5: mov r10, rcx
    r10 = v3277;

    // 0x1805ac9ed: mov rax, rsi
    rax = v2870;

    // 0x1805ac9f7: mov rsi, qword ptr [rsi]
    rsi = v2710;

    // 0x1805ac9fe: mov rsi, qword ptr [rax + 8]
    rsi = v2059;

    // 0x1805aca1c: mov rsi, qword ptr [rax + 0x38]
    rsi = v2050;

    // 0x1805aca27: mov rsi, qword ptr [rax + 0x78]
    rsi = v2048;

    // 0x1805aca32: mov rsi, qword ptr [rax + 0x80]
    rsi = v2049;

    // 0x1805aca3d: mov rsi, qword ptr [rax + 0xb8]
    rsi = v2054;

    // 0x1805aca44: mov r15, qword ptr [rax + 0xf0]
    r15 = v2247;

    // 0x1805aca52: mov r15, qword ptr [rax + 0x120]
    r15 = v2058;

    // 0x1805aca6e: mov r13, qword ptr [rax + 0x198]
    r13 = v2729;

    // 0x1805acabe: imul r10, rdi
    r10 = v3491;

    // 0x1805acac2: mov r8, rcx
    r8 = v3277;

    // 0x1805acacb: imul r15, rdi
    r15 = v3518;

    // 0x1805acadd: mov rax, r13
    rax = v3457;

    // 0x1805acaed: mov r14, r13
    r14 = v3457;

    // 0x1805acb09: mov r13, r14
    r13 = v3637;

    // 0x1805acb13: mov r13, rax
    r13 = v3587;

    // 0x1805acb65: mov rdi, rdx
    rdi = v3185;

    // 0x1805acb8b: imul r8, rax
    r8 = v3789;

    // 0x1805acba4: mov r11, qword ptr [rbp - 0x48]
    r11 = v3338;

    // 0x1805acba8: mov rax, r11
    rax = v3818;

    // 0x1805acbab: xor rax, rdx
    rax = t2;

    // 0x1805acbae: imul rax, rdx
    rax = t3;

    // 0x1805acbb2: mov rcx, rax
    rcx = v3829;

    // 0x1805acbb5: shr rcx, 0x3c
    rcx = t4;

    // 0x1805acbb9: mov r8, rax
    r8 = v3829;

    // 0x1805acbbc: shr r8, 0x20
    r8 = t5;

    // 0x1805acbc0: shr r8, cl
    r8 = t6;

    // 0x1805acbc3: xor r8, rax
    r8 = t7;

    // 0x1805acbd0: mov r10, r11
    r10 = v3818;

    // 0x1805acbd3: mov r15, r11
    r15 = v3818;

    // 0x1805acbd6: xor r10, rax
    r10 = t8;

    // 0x1805acbd9: imul r10, rax
    r10 = t9;

    // 0x1805acbdd: mov rcx, r10
    rcx = v3878;

    // 0x1805acbe0: shr rcx, 0x3c
    rcx = t10;

    // 0x1805acbe4: mov r11, r10
    r11 = v3878;

    // 0x1805acbe7: shr r11, 0x20
    r11 = t11;

    // 0x1805acbeb: shr r11, cl
    r11 = t12;

    // 0x1805acbee: imul r8, rdx
    r8 = t13;

    // 0x1805acbf2: xor r11, r10
    r11 = t14;

    // 0x1805acbf5: imul r11, rax
    r11 = t15;

    // 0x1805acbf9: mov r14, r11
    r14 = v3918;

    // 0x1805acc06: mov rdx, r15
    rdx = v3869;

    // 0x1805acc09: xor rdx, rax
    rdx = t16;

    // 0x1805acc0c: imul rdx, rax
    rdx = t17;

    // 0x1805acc10: mov rcx, rdx
    rcx = v3935;

    // 0x1805acc13: shr rcx, 0x3c
    rcx = t18;

    // 0x1805acc17: mov r10, rdx
    r10 = v3935;

    // 0x1805acc1a: shr r10, 0x20
    r10 = t19;

    // 0x1805acc1e: shr r10, cl
    r10 = t20;

    // 0x1805acc21: xor r10, rdx
    r10 = t21;

    // 0x1805acc24: imul r10, rax
    r10 = t22;

    // 0x1805acc28: xor r10, r8
    r10 = t23;

    // 0x1805acc35: xor r11, r10
    r11 = t24;

    // 0x1805acc42: mov rdx, r15
    rdx = v3869;

    // 0x1805acc45: xor rdx, rax
    rdx = t25;

    // 0x1805acc48: imul rdx, rax
    rdx = t26;

    // 0x1805acc4c: mov rcx, rdx
    rcx = v4002;

    // 0x1805acc4f: shr rcx, 0x3c
    rcx = t27;

    // 0x1805acc53: mov r10, rdx
    r10 = v4002;

    // 0x1805acc56: shr r10, 0x20
    r10 = t28;

    // 0x1805acc5a: shr r10, cl
    r10 = t29;

    // 0x1805acc5d: xor r10, rdx
    r10 = t30;

    // 0x1805acc60: imul r10, rax
    r10 = t31;

    // 0x1805acc64: xor r10, r8
    r10 = t32;

    // 0x1805acc71: xor rax, r10
    rax = t33;

    // 0x1805acc9c: add rbx, rdx
    rbx = v4080;

    // 0x1805acca6: xor r14, r8
    r14 = t34;

    // 0x1805accba: add rdx, r14
    rdx = t35;

    // 0x1805accc0: or rax, r11
    rax = t36;

    // 0x1805accc3: sete r10b
    r10 = t37;

    // 0x1805accd1: mov r11, r15
    r11 = v3869;

    // 0x1805accd4: xor r11, rax
    r11 = t38;

    // 0x1805accd7: imul r11, rax
    r11 = t39;

    // 0x1805accdb: mov rcx, r11
    rcx = v4173;

    // 0x1805accde: shr rcx, 0x3c
    rcx = t40;

    // 0x1805acce2: mov r14, r11
    r14 = v4173;

    // 0x1805acce5: shr r14, 0x20
    r14 = t41;

    // 0x1805acce9: shr r14, cl
    r14 = t42;

    // 0x1805accec: xor r14, r11
    r14 = t43;

    // 0x1805accef: imul r14, rax
    r14 = t44;

    // 0x1805accf3: xor r14, r8
    r14 = t45;

    // 0x1805acd05: sete cl
    rcx = t46;

    // 0x1805acd08: mov r14, rcx
    r14 = v4237;

    // 0x1805acd15: mov r8, rsi
    r8 = v3416;

    // 0x1805acd18: xor r8, rax
    r8 = t47;

    // 0x1805acd1b: imul r8, rax
    r8 = t48;

    // 0x1805acd1f: mov rcx, r8
    rcx = v4252;

    // 0x1805acd22: shr rcx, 0x3c
    rcx = t49;

    // 0x1805acd26: mov r11, r8
    r11 = v4252;

    // 0x1805acd29: shr r11, 0x20
    r11 = t50;

    // 0x1805acd2d: shr r11, cl
    r11 = t51;

    // 0x1805acd30: and r14d, r10d
    r14 = t52;

    // 0x1805acd3a: xor r11, r8
    r11 = t53;

    // 0x1805acd3d: imul r11, rax
    r11 = t54;

    // 0x1805acd4b: mov r8, rsi
    r8 = v3416;

    // 0x1805acd4e: xor r8, rax
    r8 = t55;

    // 0x1805acd51: imul r8, rax
    r8 = t56;

    // 0x1805acd55: mov rcx, r8
    rcx = v4322;

    // 0x1805acd58: shr rcx, 0x3c
    rcx = t57;

    // 0x1805acd5c: mov r10, r8
    r10 = v4322;

    // 0x1805acd5f: shr r10, 0x20
    r10 = t58;

    // 0x1805acd63: shr r10, cl
    r10 = t59;

    // 0x1805acd66: xor r10, r8
    r10 = t60;

    // 0x1805acd69: imul r10, rax
    r10 = t61;

    // 0x1805acd6d: imul rdx, r14
    rdx = t62;

    // 0x1805acd7a: mov r15, rdi
    r15 = v3759;

    // 0x1805acd90: sub r8, rdx
    r8 = t63;

    // 0x1805acd93: add r8, 0x42b0e
    r8 = t64;

    // 0x1805acd9a: imul r8, rax
    r8 = v4413;

    // 0x1805acd9e: xor r11, r10
    r11 = t65;

    // 0x1805acdab: xor rax, r11
    rax = t66;

    // 0x1805acdbc: mov r14, rsi
    r14 = v3416;

    // 0x1805acdbf: xor r14, r11
    r14 = t67;

    // 0x1805acdc2: imul r14, r11
    r14 = t68;

    // 0x1805acdc6: mov rcx, r14
    rcx = v4456;

    // 0x1805acdc9: shr rcx, 0x3c
    rcx = t69;

    // 0x1805acdcd: mov r13, r14
    r13 = v4456;

    // 0x1805acdd0: shr r13, 0x20
    r13 = t70;

    // 0x1805acdd4: shr r13, cl
    r13 = t71;

    // 0x1805acdd7: xor r13, r14
    r13 = t72;

    // 0x1805acdda: imul r13, r11
    r13 = t73;

    // 0x1805acdde: xor r13, r10
    r13 = t74;

    // 0x1805acdeb: xor r11, r13
    r11 = t75;

    // 0x1805acdf2: or r11, rax
    r11 = t76;

    // 0x1805acdff: xor rsi, rax
    rsi = t77;

    // 0x1805ace02: imul rsi, rax
    rsi = t78;

    // 0x1805ace06: mov rcx, rsi
    rcx = v4532;

    // 0x1805ace09: shr rcx, 0x3c
    rcx = t79;

    // 0x1805ace0d: mov r14, rsi
    r14 = v4532;

    // 0x1805ace10: shr r14, 0x20
    r14 = t80;

    // 0x1805ace14: shr r14, cl
    r14 = t81;

    // 0x1805ace17: xor r14, rsi
    r14 = t82;

    // 0x1805ace1a: imul r14, rax
    r14 = t83;

    // 0x1805ace1e: xor r14, r10
    r14 = t84;

    // 0x1805ace2b: xor rax, r14
    rax = t85;

    // 0x1805ace34: or rax, r11
    rax = t86;

    // 0x1805ace37: sete dil
    rdi = t87;

    // 0x1805ace45: mov r9, qword ptr [rbp - 0x20]
    r9 = v2878;

    // 0x1805ace49: xor r9, rax
    r9 = v4608;

    // 0x1805ace50: mov rcx, r9
    rcx = v4619;

    // 0x1805ace57: mov rsi, r9
    rsi = v4619;

    // 0x1805ace61: or edi, dword ptr [rbp - 0x38]
    rdi = t88;

    // 0x1805ace64: and edi, ebx
    rdi = t89;

    // 0x1805ace74: add r8, rdx
    r8 = t90;

    // 0x1805ace77: sub rsi, r8
    rsi = t91;

    // 0x1805ace84: add rbx, rsi
    rbx = t92;

    // 0x1805ace87: imul rbx, rdi
    rbx = t93;

    // 0x1805ace8b: add rbx, r8
    rbx = t94;

    // 0x1805ace98: mov r9, qword ptr [rbp - 0x60]
    r9 = v3403;

    // 0x1805ace9c: mov rsi, r9
    rsi = v4733;

    // 0x1805ace9f: xor rsi, rdx
    rsi = t95;

    // 0x1805acea2: imul rsi, rdx
    rsi = t96;

    // 0x1805acea6: mov rcx, rsi
    rcx = v4744;

    // 0x1805acea9: shr rcx, 0x3c
    rcx = t97;

    // 0x1805acead: mov rax, rsi
    rax = v4744;

    // 0x1805aceb0: shr rax, 0x20
    rax = t98;

    // 0x1805aceb4: shr rax, cl
    rax = t99;

    // 0x1805aceb7: xor rax, rsi
    rax = t100;

    // 0x1805acec4: mov r8, r9
    r8 = v4733;

    // 0x1805acec7: xor r8, rdi
    r8 = t101;

    // 0x1805aceca: imul r8, rdi
    r8 = t102;

    // 0x1805acece: mov rcx, r8
    rcx = v4791;

    // 0x1805aced1: shr rcx, 0x3c
    rcx = t103;

    // 0x1805aced5: mov rsi, r8
    rsi = v4791;

    // 0x1805aced8: shr rsi, 0x20
    rsi = t104;

    // 0x1805acedc: shr rsi, cl
    rsi = t105;

    // 0x1805acedf: imul rax, rdx
    rax = t106;

    // 0x1805acee3: xor rsi, r8
    rsi = t107;

    // 0x1805acee6: imul rsi, rdi
    rsi = t108;

    // 0x1805aceea: xor rsi, rax
    rsi = t109;

    // 0x1805acef7: mov rdi, r9
    rdi = v4733;

    // 0x1805acefa: xor rdi, rdx
    rdi = t110;

    // 0x1805acefd: imul rdi, rdx
    rdi = t111;

    // 0x1805acf01: mov rcx, rdi
    rcx = v4853;

    // 0x1805acf04: shr rcx, 0x3c
    rcx = t112;

    // 0x1805acf08: mov r8, rdi
    r8 = v4853;

    // 0x1805acf0b: shr r8, 0x20
    r8 = t113;

    // 0x1805acf0f: shr r8, cl
    r8 = t114;

    // 0x1805acf1c: xor rcx, rsi
    rcx = t115;

    // 0x1805acf1f: mov r11, rcx
    r11 = v4884;

    // 0x1805acf29: xor r8, rdi
    r8 = t116;

    // 0x1805acf2c: imul r8, rdx
    r8 = t117;

    // 0x1805acf30: xor r8, rax
    r8 = t118;

    // 0x1805acf3d: xor rdx, r8
    rdx = t119;

    // 0x1805acf47: mov r10b, byte ptr [rbp - 0x18]
    r10 = t120;

    // 0x1805acf4b: mov ecx, r10d
    rcx = t121;

    // 0x1805acf55: and cl, r15b
    rcx = t122;

    // 0x1805acf62: sub rsi, rbx
    rsi = t123;

    // 0x1805acf70: mov rcx, r11
    rcx = v4891;

    // 0x1805acf73: or rcx, rdx
    rcx = t124;

    // 0x1805acf76: sete dl
    rdx = t125;

    // 0x1805acf83: mov r8, r9
    r8 = v4733;

    // 0x1805acf86: mov r11, r9
    r11 = v4733;

    // 0x1805acf89: xor r8, rdi
    r8 = t126;

    // 0x1805acf8c: imul r8, rdi
    r8 = t127;

    // 0x1805acf90: mov rcx, r8
    rcx = v5016;

    // 0x1805acf93: shr rcx, 0x3c
    rcx = t128;

    // 0x1805acf97: mov r9, r8
    r9 = v5016;

    // 0x1805acf9a: shr r9, 0x20
    r9 = t129;

    // 0x1805acf9e: shr r9, cl
    r9 = t130;

    // 0x1805acfa1: xor r9, r8
    r9 = t131;

    // 0x1805acfa4: imul r9, rdi
    r9 = t132;

    // 0x1805acfa8: and dl, r10b
    rdx = t133;

    // 0x1805acfab: xor r9, rax
    r9 = t134;

    // 0x1805acfb8: xor rcx, r9
    rcx = t135;

    // 0x1805acfc7: sete dil
    rdi = t136;

    // 0x1805acfd0: mov r14, rdi
    r14 = v5096;

    // 0x1805acfe1: mov rdi, r11
    rdi = v5007;

    // 0x1805acfe4: xor rdi, rdx
    rdi = t137;

    // 0x1805acfe7: imul rdi, rdx
    rdi = t138;

    // 0x1805acfeb: mov rcx, rdi
    rcx = v5127;

    // 0x1805acfee: shr rcx, 0x3c
    rcx = t139;

    // 0x1805acff2: mov r8, rdi
    r8 = v5127;

    // 0x1805acff5: shr r8, 0x20
    r8 = t140;

    // 0x1805acff9: shr r8, cl
    r8 = t141;

    // 0x1805acffc: xor r8, rdi
    r8 = t142;

    // 0x1805acfff: imul r8, rdx
    r8 = t143;

    // 0x1805ad003: xor r8, rax
    r8 = t144;

    // 0x1805ad00d: mov rax, r8
    rax = v5167;

    // 0x1805ad010: sub rax, rbx
    rax = t145;

    // 0x1805ad013: sub rax, rsi
    rax = v5187;

    // 0x1805ad020: add rdx, rax
    rdx = t146;

    // 0x1805ad02d: mov r10, qword ptr [rbp - 0x68]
    r10 = v2818;

    // 0x1805ad031: mov r8, r10
    r8 = v5215;

    // 0x1805ad034: xor r8, rdi
    r8 = v5213;

    // 0x1805ad03b: mov rcx, r8
    rcx = v5226;

    // 0x1805ad042: mov rax, r8
    rax = v5226;

    // 0x1805ad059: mov r9, r10
    r9 = v5215;

    // 0x1805ad05c: mov r11, r10
    r11 = v5215;

    // 0x1805ad05f: xor r9, r8
    r9 = v5262;

    // 0x1805ad066: mov rcx, r9
    rcx = v5275;

    // 0x1805ad06d: mov r10, r9
    r10 = v5275;

    // 0x1805ad094: add rdi, rbx
    rdi = v4723;

    // 0x1805ad0a1: sub r8, rdi
    r8 = t147;

    // 0x1805ad0bf: sete r13b
    r13 = t148;

    // 0x1805ad0d1: mov r9, r11
    r9 = v5266;

    // 0x1805ad0d4: mov r15, r11
    r15 = v5266;

    // 0x1805ad0d7: xor r9, rax
    r9 = v5394;

    // 0x1805ad0de: mov rcx, r9
    rcx = v5407;

    // 0x1805ad0e5: mov r11, r9
    r11 = v5407;

    // 0x1805ad0ec: shr r11, cl
    r11 = v5422;

    // 0x1805ad117: mov r11, r15
    r11 = v5398;

    // 0x1805ad11a: xor r11, rax
    r11 = v5473;

    // 0x1805ad121: mov rcx, r11
    rcx = v5484;

    // 0x1805ad128: mov r12, r11
    r12 = v5484;

    // 0x1805ad139: mov eax, r13d
    rax = t149;

    // 0x1805ad13c: and al, r9b
    rax = t150;

    // 0x1805ad13f: and al, r14b
    rax = t150;

    // 0x1805ad163: mov r11, r15
    r11 = v5398;

    // 0x1805ad166: xor r11, r12
    r11 = v5567;

    // 0x1805ad16d: mov rcx, r11
    rcx = v5578;

    // 0x1805ad174: mov r14, r11
    r14 = v5578;

    // 0x1805ad18f: mov rcx, r14
    rcx = v5618;

    // 0x1805ad192: sub rcx, rbx
    rcx = t151;

    // 0x1805ad195: sub rcx, rsi
    rcx = v5638;

    // 0x1805ad198: sub rcx, rdx
    rcx = v5646;

    // 0x1805ad19b: sub rcx, r8
    rcx = v5654;

    // 0x1805ad1a8: add rdx, rcx
    rdx = t152;

    // 0x1805ad1ab: add rdi, qword ptr [rbp - 0x70]
    rdi = t153;

    // 0x1805ad1af: add rdi, r8
    rdi = v5680;

    // 0x1805ad1bc: add rcx, rdi
    rcx = t154;

    // 0x1805ad1c9: mov rsi, rax
    rsi = v5708;

    // 0x1805ad1d0: add rcx, rdx
    rcx = v5698;

    // 0x1805ad1d7: mov al, byte ptr [rbp - 1]
    rax = t155;

    // 0x1805ad1da: mov r15b, byte ptr [rbp - 4]
    r15 = t156;

    // 0x1805ad1de: or al, r15b
    rax = t157;

    // 0x1805ad1e1: mov r10b, byte ptr [rbp - 5]
    r10 = t158;

    // 0x1805ad1e5: or al, r10b
    rax = t159;

    // 0x1805ad1e8: mov cl, byte ptr [rbp - 2]
    rcx = t160;

    // 0x1805ad1ef: or cl, r14b
    rcx = t160;

    // 0x1805ad1f2: mov bl, byte ptr [rbp - 0xa]
    rbx = t161;

    // 0x1805ad1f5: or cl, bl
    rcx = t160;

    // 0x1805ad1f7: movzx eax, al
    rax = t162;

    // 0x1805ad1ff: mov r12, rcx
    r12 = v5797;

    // 0x1805ad206: mov rax, qword ptr [rbp - 0x48]
    rax = v3338;

    // 0x1805ad20a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3767;

    // 0x1805ad211: sub rax, rdx
    rax = v5817;

    // 0x1805ad214: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4975;

    // 0x1805ad218: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3260;

    // 0x1805ad222: or rsi, qword ptr [rbp - 0x18]
    rsi = v5354;

    // 0x1805ad22a: mov r8, rsi
    r8 = v5840;

    // 0x1805ad22d: or r8, qword ptr [rbp - 0x50]
    r8 = v5096;

    // 0x1805ad23b: mov rdi, rsi
    rdi = v5878;

    // 0x1805ad23e: or rdi, r12
    rdi = v5804;

    // 0x1805ad241: or rdi, r8
    rdi = v5860;

    // 0x1805ad248: add rax, rdx
    rax = v5819;

    // 0x1805ad25a: mov r13, qword ptr [rbp - 0x90]
    r13 = v5072;

    // 0x1805ad261: or r13, qword ptr [rbp - 0x98]
    r13 = t163;

    // 0x1805ad289: or r13, qword ptr [rbp - 0xa0]
    r13 = t164;

    // 0x1805ad290: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3717;

    // 0x1805ad297: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3799;

    // 0x1805ad2a7: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2870;

    // 0x1805ad2ae: mov r13, qword ptr [rbp - 0x30]
    r13 = v5732;

    // 0x1805ad2bb: setne al
    rax = t165;

    // 0x1805ad2be: or al, dl
    rax = t166;

    // 0x1805ad2c0: movzx eax, al
    rax = t167;

    // 0x1805ad2c3: and eax, ecx
    rax = t168;

    // 0x1805ad2c5: or r15b, r10b
    r15 = t169;

    // 0x1805ad2c8: or r15b, byte ptr [rbp - 1]
    r15 = t170;

    // 0x1805ad2d3: movzx ecx, r15b
    rcx = t171;

    // 0x1805ad2e6: mov r15, qword ptr [rbp - 0x100]
    r15 = v3351;

    // 0x1805ad2ed: mov rax, r15
    rax = v6113;

    // 0x1805ad2f3: mov rcx, rdx
    rcx = v6118;

    // 0x1805ad2f6: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3364;

    // 0x1805ad2fd: mov rdx, rbx
    rdx = v6124;

    // 0x1805ad304: or rcx, rdx
    rcx = v6128;

    // 0x1805ad326: add rdx, r9
    rdx = v6147;

    // 0x1805ad329: add rdx, rcx
    rdx = v6141;

    // 0x1805ad32c: add rax, r15
    rax = v6113;

    // 0x1805ad346: mov r13, qword ptr [rbp - 0x88]
    r13 = v4381;

    // 0x1805ad35d: mov r9, qword ptr [rbp - 0x110]
    r9 = v3431;

    // 0x1805ad364: xor rcx, r9
    rcx = t172;

    // 0x1805ad367: mov rax, qword ptr [rbp - 0x118]
    rax = v3377;

    // 0x1805ad36e: sub rax, rcx
    rax = t173;

    // 0x1805ad375: add rax, rcx
    rax = v6233;

    // 0x1805ad37d: mov r15, qword ptr [rbp - 0x50]
    r15 = v5096;

    // 0x1805ad381: or rsi, r15
    rsi = v6273;

    // 0x1805ad384: or rsi, qword ptr [rbp - 0x78]
    rsi = v5797;

    // 0x1805ad388: mov rax, qword ptr [rbp - 0x128]
    rax = v3390;

    // 0x1805ad38f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3459;

    // 0x1805ad396: sub rax, rdx
    rax = v6289;

    // 0x1805ad39d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3338;

    // 0x1805ad3a1: sub rcx, rdx
    rcx = v6305;

    // 0x1805ad3a4: sub rcx, rsi
    rcx = v6307;

    // 0x1805ad3ac: add rcx, rsi
    rcx = v6301;

    // 0x1805ad3af: add rcx, rdx
    rcx = v6291;

    // 0x1805ad3c1: mov r14, qword ptr [rbp - 0x60]
    r14 = v3403;

    // 0x1805ad3c5: mov rcx, r14
    rcx = v6356;

    // 0x1805ad3c8: imul rcx, rsi
    rcx = t174;

    // 0x1805ad3cc: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4080;

    // 0x1805ad3d3: add rcx, rbx
    rcx = t175;

    // 0x1805ad3d6: imul rcx, qword ptr [rbp - 0x40]
    rcx = v6366;

    // 0x1805ad3db: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4099;

    // 0x1805ad3e2: sub r10, rcx
    r10 = t176;

    // 0x1805ad3e5: imul r10, qword ptr [rbp - 0x38]
    r10 = t177;

    // 0x1805ad3f7: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4060;

    // 0x1805ad3fe: add r11, rcx
    r11 = t178;

    // 0x1805ad401: sub rdx, r11
    rdx = t179;

    // 0x1805ad404: sub rdx, r10
    rdx = t180;

    // 0x1805ad411: add rax, rdx
    rax = t181;

    // 0x1805ad42e: xor rdx, r9
    rdx = t182;

    // 0x1805ad431: lea rdi, [rbx + rdx]
    rdi = t183;

    // 0x1805ad435: imul rdx, rsi
    rdx = t184;

    // 0x1805ad439: mov rsi, r14
    rsi = v6356;

    // 0x1805ad43c: add rsi, rbx
    rsi = t185;

    // 0x1805ad43f: add rdx, rbx
    rdx = t186;

    // 0x1805ad442: sub rsi, rcx
    rsi = t187;

    // 0x1805ad445: sub rdi, rcx
    rdi = t188;

    // 0x1805ad448: sub rdx, rcx
    rdx = t189;

    // 0x1805ad44b: mov rcx, rsi
    rcx = v6487;

    // 0x1805ad44e: sub rcx, r10
    rcx = t190;

    // 0x1805ad451: sub rdi, r10
    rdi = t191;

    // 0x1805ad454: sub rdx, r10
    rdx = t192;

    // 0x1805ad457: add r11, r10
    r11 = t193;

    // 0x1805ad45a: mov r10, qword ptr [rbp - 0x20]
    r10 = v4975;

    // 0x1805ad462: sub rcx, rax
    rcx = v6513;

    // 0x1805ad465: sub rdi, rax
    rdi = v6521;

    // 0x1805ad468: sub rdx, rax
    rdx = v6529;

    // 0x1805ad46b: add r11, rax
    r11 = v6537;

    // 0x1805ad472: sub rdi, rcx
    rdi = v6559;

    // 0x1805ad475: sub rdx, rcx
    rdx = v6567;

    // 0x1805ad478: add r11, rcx
    r11 = v6575;

    // 0x1805ad480: sub rdx, rdi
    rdx = v6595;

    // 0x1805ad483: add r11, rdi
    r11 = v6603;

    // 0x1805ad490: add rax, r11
    rax = t194;

    // 0x1805ad493: mov r14, qword ptr [rbp - 0x80]
    r14 = v5708;

    // 0x1805ad49b: add rax, rdx
    rax = v6633;

    // 0x1805ad4a6: mov r11, qword ptr [rbp - 0x68]
    r11 = v2818;

    // 0x1805ad4ad: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3418;

    // 0x1805ad4b4: mov rcx, rdx
    rcx = v6670;

    // 0x1805ad4b7: sub rcx, rax
    rcx = v6672;

    // 0x1805ad4be: or r8, r14
    r8 = v6682;

    // 0x1805ad4c1: imul r8, rcx
    r8 = v6674;

    // 0x1805ad4c5: add r8, rax
    r8 = v6696;

    // 0x1805ad4da: mov r9, r13
    r9 = v6212;

    // 0x1805ad4fa: imul edx, eax
    rdx = t195;

    // 0x1805ad4fd: xor rdx, rcx
    rdx = t196;

    // 0x1805ad500: mov rsi, rdx
    rsi = v6762;

    // 0x1805ad503: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5991;

    // 0x1805ad516: mov rcx, rax
    rcx = v6791;

    // 0x1805ad51d: or rdx, rcx
    rdx = v6800;

    // 0x1805ad520: mov rbx, rdx
    rbx = v6807;

    // 0x1805ad523: sub r11, rsi
    r11 = t197;

    // 0x1805ad526: mov r8, qword ptr [rbp - 0x38]
    r8 = v4657;

    // 0x1805ad52a: mov rcx, r8
    rcx = v6824;

    // 0x1805ad52d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4385;

    // 0x1805ad531: or rcx, rdi
    rcx = t198;

    // 0x1805ad534: imul rcx, r11
    rcx = t199;

    // 0x1805ad551: sub rax, rsi
    rax = t200;

    // 0x1805ad554: sub rax, rcx
    rax = t201;

    // 0x1805ad557: add rax, rdx
    rax = v6882;

    // 0x1805ad55a: lea rdx, [rcx + rsi]
    rdx = t202;

    // 0x1805ad55e: sub r11, rcx
    r11 = t203;

    // 0x1805ad565: add rdx, rax
    rdx = v6898;

    // 0x1805ad568: mov rcx, r11
    rcx = v6900;

    // 0x1805ad56b: sub rcx, rax
    rcx = v6920;

    // 0x1805ad576: add rcx, rdx
    rcx = v6912;

    // 0x1805ad58e: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3444;

    // 0x1805ad5a5: mov rdx, r10
    rdx = v6545;

    // 0x1805ad5a8: mov rbx, r10
    rbx = v6545;

    // 0x1805ad5ab: or rdx, rdi
    rdx = v6828;

    // 0x1805ad5ae: or rdx, r15
    rdx = v6986;

    // 0x1805ad5b1: or rdx, qword ptr [rbp - 0x58]
    rdx = v6993;

    // 0x1805ad5b5: or rdx, r8
    rdx = t204;

    // 0x1805ad5b8: mov r13, r8
    r13 = v6824;

    // 0x1805ad5bb: imul rdx, rcx
    rdx = t205;

    // 0x1805ad5cc: add rcx, rdx
    rcx = t206;

    // 0x1805ad5e4: mov r9, qword ptr [rbp - 0x158]
    r9 = v2805;

    // 0x1805ad616: imul rdx, rdi
    rdx = v7088;

    // 0x1805ad624: mov r11, qword ptr [rbp - 0x138]
    r11 = v4118;

    // 0x1805ad62b: sub rax, r11
    rax = t207;

    // 0x1805ad62e: imul rax, rdi
    rax = v7098;

    // 0x1805ad632: mov r10, qword ptr [rbp - 0x130]
    r10 = v4282;

    // 0x1805ad639: or r10, rdi
    r10 = t208;

    // 0x1805ad646: imul rdi, r8
    rdi = v7119;

    // 0x1805ad651: sub rdx, rcx
    rdx = v7090;

    // 0x1805ad65b: sub rdx, rsi
    rdx = v7137;

    // 0x1805ad661: add rcx, rdi
    rcx = v7121;

    // 0x1805ad664: add rcx, rsi
    rcx = v7173;

    // 0x1805ad678: add rsi, rdx
    rsi = v7191;

    // 0x1805ad683: add rax, r11
    rax = t209;

    // 0x1805ad690: mov rcx, r10
    rcx = v7112;

    // 0x1805ad693: imul rcx, rdx
    rcx = t210;

    // 0x1805ad697: mov rsi, r9
    rsi = v7058;

    // 0x1805ad69a: add rcx, r9
    rcx = t211;

    // 0x1805ad69d: sub rsi, rax
    rsi = t212;

    // 0x1805ad6aa: add rdi, rsi
    rdi = t213;

    // 0x1805ad6ad: add rsi, qword ptr [rbp - 0xe8]
    rsi = t214;

    // 0x1805ad6b8: sub rsi, rdi
    rsi = v7266;

    // 0x1805ad6c5: add r8, rsi
    r8 = t215;

    // 0x1805ad6cc: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5618;

    // 0x1805ad6d3: sub rsi, rax
    rsi = t216;

    // 0x1805ad6d6: sub rsi, rdi
    rsi = v7302;

    // 0x1805ad6d9: sub rsi, r8
    rsi = v7310;

    // 0x1805ad6dc: mov r11, rsi
    r11 = v7318;

    // 0x1805ad6e9: add rsi, r11
    rsi = t217;

    // 0x1805ad6ec: add rax, qword ptr [rbp - 0x70]
    rax = t218;

    // 0x1805ad6f0: add rax, rdi
    rax = v7338;

    // 0x1805ad6f3: add rax, r8
    rax = v7346;

    // 0x1805ad700: add rdi, rax
    rdi = t219;

    // 0x1805ad707: add rdi, rsi
    rdi = v7364;

    // 0x1805ad712: mov r8, r10
    r8 = v7112;

    // 0x1805ad71f: imul r8, rax
    r8 = t220;

    // 0x1805ad72d: add rax, r8
    rax = t221;

    // 0x1805ad730: imul rax, r13
    rax = t222;

    // 0x1805ad734: or r15, rbx
    r15 = v6984;

    // 0x1805ad737: sub r8, rax
    r8 = t223;

    // 0x1805ad744: add rsi, r8
    rsi = t224;

    // 0x1805ad74b: sub r8, rsi
    r8 = v7424;

    // 0x1805ad758: add rdi, r8
    rdi = t225;

    // 0x1805ad760: sub r8, rdi
    r8 = v7446;

    // 0x1805ad763: add r8, rdx
    r8 = t226;

    // 0x1805ad76a: add rcx, rax
    rcx = t227;

    // 0x1805ad76d: add rcx, rsi
    rcx = v7488;

    // 0x1805ad770: add rcx, rdi
    rcx = v7496;

    // 0x1805ad773: add rcx, r8
    rcx = v7504;

    // 0x1805ad780: add rax, rcx
    rax = t228;

    // 0x1805ad783: add rax, qword ptr [rbp - 0x30]
    rax = t229;

    // 0x1805ad78e: pop rbp
    rbp = v2057;

    // 0x1803e1845: mov rsp, r12
    rsp = v6004;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5900;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6254;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6335;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6647;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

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
    rbx = v6700;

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
    rax = v6934;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7030;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v7580;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7578;

    // 0x18000fb89: mov rdx, r8
    rdx = v7570;

    // 0x18000fb8c: imul rdx, rax
    rdx = t230;

    // 0x18000fb90: mov r10, rdx
    r10 = v7686;

    // 0x18000fb93: shr r10, 0x20
    r10 = t231;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7686;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t232;

    // 0x18000fb9e: shr r10, cl
    r10 = t233;

    // 0x18000fba1: xor r10, rdx
    r10 = t234;

    // 0x18000fba4: imul r10, rax
    r10 = t235;

    // 0x18000fba8: xor r10, r8
    r10 = t236;

    // 0x18000fbb5: imul rax, r10
    rax = t237;

    // 0x18000fbc3: xor rcx, rax
    rcx = t238;

    // 0x18000fbd0: imul rax, r10
    rax = t239;

    // 0x18000fbde: xor r8, rax
    r8 = t240;

    // 0x18000fbeb: imul rax, r10
    rax = t241;

    // 0x18000fbf9: xor rsi, rax
    rsi = t242;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7741;

    // 0x18000fc04: mov rax, r10
    rax = v7778;

    // 0x18000fc0a: div r11
    rax = t243;
    rdx = t244;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee7f = t252;
    *(uint8_t*)0x7fff001fee7e = t253;
    *(uint8_t*)0x7fff001fee7d = t254;
    *(uint8_t*)0x7fff001fee7c = t255;
    *(uint8_t*)0x7fff001fee7b = t256;
    *(uint8_t*)0x7fff001fee7a = t257;
    *(uint8_t*)0x7fff001fee79 = t258;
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
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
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
    *(uint8_t*)0x7fff001feebf = t266;
    *(uint8_t*)0x7fff001feebe = t267;
    *(uint8_t*)0x7fff001feebd = t268;
    *(uint8_t*)0x7fff001feebc = t269;
    *(uint8_t*)0x7fff001feebb = t270;
    *(uint8_t*)0x7fff001feeba = t271;
    *(uint8_t*)0x7fff001feeb9 = t272;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t273;
    *(uint8_t*)0x7fff001feec6 = t274;
    *(uint8_t*)0x7fff001feec5 = t275;
    *(uint8_t*)0x7fff001feec4 = t276;
    *(uint8_t*)0x7fff001feec3 = t277;
    *(uint8_t*)0x7fff001feec2 = t278;
    *(uint8_t*)0x7fff001feec1 = t279;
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
    *(uint8_t*)0x7fff001feee7 = t280;
    *(uint8_t*)0x7fff001feee6 = t281;
    *(uint8_t*)0x7fff001feee5 = t282;
    *(uint8_t*)0x7fff001feee4 = t283;
    *(uint8_t*)0x7fff001feee3 = t284;
    *(uint8_t*)0x7fff001feee2 = t285;
    *(uint8_t*)0x7fff001feee1 = t286;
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
    *(uint8_t*)0x7fff001feeff = t287;
    *(uint8_t*)0x7fff001feefe = t288;
    *(uint8_t*)0x7fff001feefd = t289;
    *(uint8_t*)0x7fff001feefc = t290;
    *(uint8_t*)0x7fff001feefb = t291;
    *(uint8_t*)0x7fff001feefa = t292;
    *(uint8_t*)0x7fff001feef9 = t293;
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
    *(uint8_t*)0x7fff001fef0f = t294;
    *(uint8_t*)0x7fff001fef0e = t295;
    *(uint8_t*)0x7fff001fef0d = t296;
    *(uint8_t*)0x7fff001fef0c = t297;
    *(uint8_t*)0x7fff001fef0b = t298;
    *(uint8_t*)0x7fff001fef0a = t299;
    *(uint8_t*)0x7fff001fef09 = t300;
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
    *(uint8_t*)0x7fff001fef37 = t301;
    *(uint8_t*)0x7fff001fef36 = t302;
    *(uint8_t*)0x7fff001fef35 = t303;
    *(uint8_t*)0x7fff001fef34 = t304;
    *(uint8_t*)0x7fff001fef33 = t305;
    *(uint8_t*)0x7fff001fef32 = t306;
    *(uint8_t*)0x7fff001fef31 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef7f = t315;
    *(uint8_t*)0x7fff001fef7e = t316;
    *(uint8_t*)0x7fff001fef7d = t317;
    *(uint8_t*)0x7fff001fef7c = t318;
    *(uint8_t*)0x7fff001fef7b = t319;
    *(uint8_t*)0x7fff001fef7a = t320;
    *(uint8_t*)0x7fff001fef79 = t321;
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
    *(uint8_t*)0x7fff001fefbf = t322;
    *(uint8_t*)0x7fff001fefbe = t323;
    *(uint8_t*)0x7fff001fefbd = t324;
    *(uint8_t*)0x7fff001fefbc = t325;
    *(uint8_t*)0x7fff001fefbb = t326;
    *(uint8_t*)0x7fff001fefba = t327;
    *(uint8_t*)0x7fff001fefb9 = t328;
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

    // 0x1803cffbb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18017260c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18017261a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18017262f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1805ac807: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805ac817: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v2805;

    // 0x1805ac826: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1805ac8cb: setne byte ptr [rbp - 0xa]
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x1805ac8dc: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2878;

    // 0x1805ac90f: setne byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x1805ac954: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ac957: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1805ac977: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd0753f870a81819f;

    // 0x1805ac97d: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x1805ac98a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd0753f870a8181a0;

    // 0x1805ac9a2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x149787e2fc6065ba;

    // 0x1805ac9a9: mov dword ptr [rbp - 0x30], r10d
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1805ac9ba: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x149787e2fc6065b9;

    // 0x1805ac9c4: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3260;

    // 0x1805ac9f0: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2870;

    // 0x1805ac9fa: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x35;
    *(uint8_t*)0x7fff001fedc6 = 0xdc;
    *(uint8_t*)0x7fff001fedc5 = 0xbe;
    *(uint8_t*)0x7fff001fedc4 = 0x99;
    *(uint8_t*)0x7fff001fedc3 = 0xd0;
    *(uint8_t*)0x7fff001fedc2 = 0x4a;
    *(uint8_t*)0x7fff001fedc1 = 0x2d;
    *(uint64_t*)0x7fff001fedc0 = v3325;

    // 0x1805aca02: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t329;
    *(uint8_t*)0x7fff001fedee = t330;
    *(uint8_t*)0x7fff001feded = t331;
    *(uint8_t*)0x7fff001fedec = t332;
    *(uint8_t*)0x7fff001fedeb = t333;
    *(uint8_t*)0x7fff001fedea = t334;
    *(uint8_t*)0x7fff001fede9 = t335;
    *(uint64_t*)0x7fff001fede8 = v3338;

    // 0x1805aca0a: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3351;

    // 0x1805aca15: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3364;

    // 0x1805aca20: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t336;
    *(uint8_t*)0x7fff001fed1e = t337;
    *(uint8_t*)0x7fff001fed1d = t338;
    *(uint8_t*)0x7fff001fed1c = t339;
    *(uint8_t*)0x7fff001fed1b = t340;
    *(uint8_t*)0x7fff001fed1a = t341;
    *(uint8_t*)0x7fff001fed19 = t342;
    *(uint64_t*)0x7fff001fed18 = v3377;

    // 0x1805aca2b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t343;
    *(uint8_t*)0x7fff001fed0e = t344;
    *(uint8_t*)0x7fff001fed0d = t345;
    *(uint8_t*)0x7fff001fed0c = t346;
    *(uint8_t*)0x7fff001fed0b = t347;
    *(uint8_t*)0x7fff001fed0a = t348;
    *(uint8_t*)0x7fff001fed09 = t349;
    *(uint64_t*)0x7fff001fed08 = v3390;

    // 0x1805aca39: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t350;
    *(uint8_t*)0x7fff001fedd6 = t351;
    *(uint8_t*)0x7fff001fedd5 = t352;
    *(uint8_t*)0x7fff001fedd4 = t353;
    *(uint8_t*)0x7fff001fedd3 = t354;
    *(uint8_t*)0x7fff001fedd2 = t355;
    *(uint8_t*)0x7fff001fedd1 = t356;
    *(uint64_t*)0x7fff001fedd0 = v3403;

    // 0x1805aca4b: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t357;
    *(uint8_t*)0x7fff001fecf6 = t358;
    *(uint8_t*)0x7fff001fecf5 = t359;
    *(uint8_t*)0x7fff001fecf4 = t360;
    *(uint8_t*)0x7fff001fecf3 = t361;
    *(uint8_t*)0x7fff001fecf2 = t362;
    *(uint8_t*)0x7fff001fecf1 = t363;
    *(uint64_t*)0x7fff001fecf0 = v3418;

    // 0x1805aca59: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t364;
    *(uint8_t*)0x7fff001fed26 = t365;
    *(uint8_t*)0x7fff001fed25 = t366;
    *(uint8_t*)0x7fff001fed24 = t367;
    *(uint8_t*)0x7fff001fed23 = t368;
    *(uint8_t*)0x7fff001fed22 = t369;
    *(uint8_t*)0x7fff001fed21 = t370;
    *(uint64_t*)0x7fff001fed20 = v3431;

    // 0x1805aca67: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3444;

    // 0x1805aca79: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3459;

    // 0x1805acaba: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3172;

    // 0x1805acaf0: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x86;
    *(uint8_t*)0x7fff001fecee = 0x58;
    *(uint8_t*)0x7fff001feced = 0x33;
    *(uint8_t*)0x7fff001fecec = 0x8c;
    *(uint8_t*)0x7fff001feceb = 0xac;
    *(uint8_t*)0x7fff001fecea = 0xab;
    *(uint8_t*)0x7fff001fece9 = 0x69;
    *(uint64_t*)0x7fff001fece8 = v3457;

    // 0x1805acafe: cmp r11d, 0x48
    *(bytes<0>*)<sym> = 0x4ab69d2;

    // 0x1805acb1c: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x3067195;

    // 0x1805acb40: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x86;
    *(uint8_t*)0x7fff001fed6e = 0x58;
    *(uint8_t*)0x7fff001fed6d = 0x33;
    *(uint8_t*)0x7fff001fed6c = 0x8c;
    *(uint8_t*)0x7fff001fed6b = 0xac;
    *(uint8_t*)0x7fff001fed6a = 0xab;
    *(uint8_t*)0x7fff001fed69 = 0x6a;
    *(uint64_t*)0x7fff001fed68 = v3717;

    // 0x1805acb51: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcf698a482837a3a1;

    // 0x1805acb62: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcf698a482837a3a2;

    // 0x1805acb74: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3767;

    // 0x1805acb8f: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x79;
    *(uint8_t*)0x7fff001fed76 = 0xa8;
    *(uint8_t*)0x7fff001fed75 = 0x4c;
    *(uint8_t*)0x7fff001fed74 = 0x72;
    *(uint8_t*)0x7fff001fed73 = 0x53;
    *(uint8_t*)0x7fff001fed72 = 0x74;
    *(uint8_t*)0x7fff001fed71 = 0x82;
    *(uint64_t*)0x7fff001fed70 = v3799;

    // 0x1805acc81: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x1;
    *(uint8_t*)0x7fff001fed56 = 0x94;
    *(uint8_t*)0x7fff001fed55 = 0x6c;
    *(uint8_t*)0x7fff001fed54 = 0x86;
    *(uint8_t*)0x7fff001fed53 = 0x20;
    *(uint8_t*)0x7fff001fed52 = 0x6e;
    *(uint8_t*)0x7fff001fed51 = 0x70;
    *(uint64_t*)0x7fff001fed50 = v4060;

    // 0x1805acc95: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x7f;
    *(uint8_t*)0x7fff001fed66 = 0x60;
    *(uint8_t*)0x7fff001fed65 = 0x7e;
    *(uint8_t*)0x7fff001fed64 = 0xda;
    *(uint8_t*)0x7fff001fed63 = 0x68;
    *(uint8_t*)0x7fff001fed62 = 0x52;
    *(uint8_t*)0x7fff001fed61 = 0x3a;
    *(uint64_t*)0x7fff001fed60 = v4080;

    // 0x1805acc9f: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x7f;
    *(uint8_t*)0x7fff001fed5e = 0x60;
    *(uint8_t*)0x7fff001fed5d = 0x7e;
    *(uint8_t*)0x7fff001fed5c = 0xda;
    *(uint8_t*)0x7fff001fed5b = 0x68;
    *(uint8_t*)0x7fff001fed5a = 0x52;
    *(uint8_t*)0x7fff001fed59 = 0x3a;
    *(uint64_t*)0x7fff001fed58 = v4099;

    // 0x1805acca9: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t371;
    *(uint8_t*)0x7fff001fecfe = t372;
    *(uint8_t*)0x7fff001fecfd = t373;
    *(uint8_t*)0x7fff001fecfc = t374;
    *(uint8_t*)0x7fff001fecfb = t375;
    *(uint8_t*)0x7fff001fecfa = t376;
    *(uint8_t*)0x7fff001fecf9 = t377;
    *(uint64_t*)0x7fff001fecf8 = v4118;

    // 0x1805acd02: cmp r14, rax
    *(bytes<0>*)<sym> = t378;

    // 0x1805acd30: and r14d, r10d
    *(bytes<0>*)<sym> = t379;

    // 0x1805acd33: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t380;
    *(uint8_t*)0x7fff001fed06 = t381;
    *(uint8_t*)0x7fff001fed05 = t382;
    *(uint8_t*)0x7fff001fed04 = t383;
    *(uint8_t*)0x7fff001fed03 = t384;
    *(uint8_t*)0x7fff001fed02 = t385;
    *(uint8_t*)0x7fff001fed01 = t386;
    *(uint64_t*)0x7fff001fed00 = v4282;

    // 0x1805acd75: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x9a;

    // 0x1805acd82: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4385;

    // 0x1805acdae: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t387;
    *(uint8_t*)0x7fff001fee2b = t387;

    // 0x1805acdee: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t388;
    *(uint8_t*)0x7fff001fee2f = t388;

    // 0x1805ace2e: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t389;
    *(uint8_t*)0x7fff001fee2c = t389;

    // 0x1805ace61: or edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t390;

    // 0x1805ace64: and edi, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x1805ace66: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t392;
    *(uint8_t*)0x7fff001fedfe = t393;
    *(uint8_t*)0x7fff001fedfd = t394;
    *(uint8_t*)0x7fff001fedfc = t395;
    *(uint8_t*)0x7fff001fedfb = t396;
    *(uint8_t*)0x7fff001fedfa = t397;
    *(uint8_t*)0x7fff001fedf9 = t398;
    *(uint64_t*)0x7fff001fedf8 = v4657;

    // 0x1805acf22: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t399;
    *(uint8_t*)0x7fff001fed9e = t400;
    *(uint8_t*)0x7fff001fed9d = t401;
    *(uint8_t*)0x7fff001fed9c = t402;
    *(uint8_t*)0x7fff001fed9b = t403;
    *(uint8_t*)0x7fff001fed9a = t404;
    *(uint8_t*)0x7fff001fed99 = t405;
    *(uint64_t*)0x7fff001fed98 = v4884;

    // 0x1805acf40: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t406;
    *(uint8_t*)0x7fff001fed96 = t407;
    *(uint8_t*)0x7fff001fed95 = t408;
    *(uint8_t*)0x7fff001fed94 = t409;
    *(uint8_t*)0x7fff001fed93 = t410;
    *(uint8_t*)0x7fff001fed92 = t411;
    *(uint8_t*)0x7fff001fed91 = t412;
    *(uint64_t*)0x7fff001fed90 = v4924;

    // 0x1805acf4b: mov ecx, r10d
    *(bytes<0>*)<sym> = t413;

    // 0x1805acf4e: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x96;
    *(uint8_t*)0x7fff001fedae = 0xae;
    *(uint8_t*)0x7fff001fedad = 0xbf;
    *(uint8_t*)0x7fff001fedac = 0x81;
    *(uint8_t*)0x7fff001fedab = 0xac;
    *(uint8_t*)0x7fff001fedaa = 0xe;
    *(uint8_t*)0x7fff001feda9 = 0x24;
    *(uint64_t*)0x7fff001feda8 = v4381;

    // 0x1805acf68: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4975;

    // 0x1805acfbb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t414;
    *(uint8_t*)0x7fff001feda6 = t415;
    *(uint8_t*)0x7fff001feda5 = t416;
    *(uint8_t*)0x7fff001feda4 = t417;
    *(uint8_t*)0x7fff001feda3 = t418;
    *(uint8_t*)0x7fff001feda2 = t419;
    *(uint8_t*)0x7fff001feda1 = t420;
    *(uint64_t*)0x7fff001feda0 = v5072;

    // 0x1805acfd3: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5096;

    // 0x1805ad006: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t421;
    *(uint8_t*)0x7fff001fed4e = t422;
    *(uint8_t*)0x7fff001fed4d = t423;
    *(uint8_t*)0x7fff001fed4c = t424;
    *(uint8_t*)0x7fff001fed4b = t425;
    *(uint8_t*)0x7fff001fed4a = t426;
    *(uint8_t*)0x7fff001fed49 = t427;
    *(uint64_t*)0x7fff001fed48 = v5167;

    // 0x1805ad0a7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5354;

    // 0x1805ad0bc: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc97d36c6aba8dab4;

    // 0x1805ad0c3: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1805ad106: cmp r11, rax
    *(bytes<0>*)<sym> = 0x34df19ea621dba75;

    // 0x1805ad139: mov eax, r13d
    *(bytes<0>*)<sym> = t428;

    // 0x1805ad152: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5c93728b8a4acc7e;

    // 0x1805ad188: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x1f;
    *(uint8_t*)0x7fff001fed86 = 0x27;
    *(uint8_t*)0x7fff001fed85 = 0xfd;
    *(uint8_t*)0x7fff001fed84 = 0xa6;
    *(uint8_t*)0x7fff001fed83 = 0x1e;
    *(uint8_t*)0x7fff001fed82 = 0x42;
    *(uint8_t*)0x7fff001fed81 = 0xf3;
    *(uint64_t*)0x7fff001fed80 = v5618;

    // 0x1805ad1cc: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5708;

    // 0x1805ad1d3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t429;
    *(uint8_t*)0x7fff001fee06 = t430;
    *(uint8_t*)0x7fff001fee05 = t431;
    *(uint8_t*)0x7fff001fee04 = t432;
    *(uint8_t*)0x7fff001fee03 = t433;
    *(uint8_t*)0x7fff001fee02 = t434;
    *(uint8_t*)0x7fff001fee01 = t435;
    *(uint64_t*)0x7fff001fee00 = v5732;

    // 0x1805ad1f7: movzx eax, al
    *(bytes<0>*)<sym> = t436;
    *(bytes<0>*)<sym> = t437;

    // 0x1805ad202: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5797;

    // 0x1805ad226: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5840;

    // 0x1805ad231: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5860;

    // 0x1805ad2a3: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5991;

    // 0x1805ad2b2: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t438;
    *(uint8_t*)0x7fff001fee46 = t439;
    *(uint8_t*)0x7fff001fee45 = t440;
    *(uint8_t*)0x7fff001fee44 = t441;
    *(uint8_t*)0x7fff001fee43 = t442;
    *(uint8_t*)0x7fff001fee42 = t443;
    *(uint8_t*)0x7fff001fee41 = t444;
    *(uint64_t*)0x7fff001fee40 = v6006;

    // 0x1805ad2b6: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5900;

    // 0x1805ad2c0: movzx eax, al
    *(bytes<0>*)<sym> = t445;
    *(bytes<0>*)<sym> = t446;

    // 0x1805ad2c3: and eax, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x1805ad2d3: movzx ecx, r15b
    *(bytes<0>*)<sym> = t448;
    *(bytes<0>*)<sym> = t449;

    // 0x1805ad332: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6172;

    // 0x1805ad337: mov qword ptr [r12 + 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v6180;

    // 0x1805ad378: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t450;
    *(uint8_t*)0x7fff001fee7e = t451;
    *(uint8_t*)0x7fff001fee7d = t452;
    *(uint8_t*)0x7fff001fee7c = t453;
    *(uint8_t*)0x7fff001fee7b = t454;
    *(uint8_t*)0x7fff001fee7a = t455;
    *(uint8_t*)0x7fff001fee79 = t456;
    *(uint64_t*)0x7fff001fee78 = v6254;

    // 0x1805ad3b2: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6335;

    // 0x1805ad49e: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t457;
    *(uint8_t*)0x7fff001feec6 = t458;
    *(uint8_t*)0x7fff001feec5 = t459;
    *(uint8_t*)0x7fff001feec4 = t460;
    *(uint8_t*)0x7fff001feec3 = t461;
    *(uint8_t*)0x7fff001feec2 = t462;
    *(uint8_t*)0x7fff001feec1 = t463;
    *(uint64_t*)0x7fff001feec0 = v6647;

    // 0x1805ad4c8: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t464;
    *(uint8_t*)0x7fff001fef36 = t465;
    *(uint8_t*)0x7fff001fef35 = t466;
    *(uint8_t*)0x7fff001fef34 = t467;
    *(uint8_t*)0x7fff001fef33 = t468;
    *(uint8_t*)0x7fff001fef32 = t469;
    *(uint8_t*)0x7fff001fef31 = t470;
    *(uint64_t*)0x7fff001fef30 = v6700;

    // 0x1805ad4fa: imul edx, eax
    *(bytes<0>*)<sym> = t471;

    // 0x1805ad53a: cmp eax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ad579: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t472;
    *(uint8_t*)0x7fff001fefb6 = t473;
    *(uint8_t*)0x7fff001fefb5 = t474;
    *(uint8_t*)0x7fff001fefb4 = t475;
    *(uint8_t*)0x7fff001fefb3 = t476;
    *(uint8_t*)0x7fff001fefb2 = t477;
    *(uint8_t*)0x7fff001fefb1 = t478;
    *(uint64_t*)0x7fff001fefb0 = v6934;

    // 0x1805ad5cf: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t479;
    *(uint8_t*)0x7fff001fefd6 = t480;
    *(uint8_t*)0x7fff001fefd5 = t481;
    *(uint8_t*)0x7fff001fefd4 = t482;
    *(uint8_t*)0x7fff001fefd3 = t483;
    *(uint8_t*)0x7fff001fefd2 = t484;
    *(uint8_t*)0x7fff001fefd1 = t485;
    *(uint64_t*)0x7fff001fefd0 = v7030;

    // 0x1805ad67b: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xb2;
    *(uint8_t*)0x7fff001fefde = 0x56;
    *(uint8_t*)0x7fff001fefdd = 0xf6;
    *(uint8_t*)0x7fff001fefdc = 0x1d;
    *(uint8_t*)0x7fff001fefdb = 0x50;
    *(uint8_t*)0x7fff001fefda = 0x88;
    *(uint8_t*)0x7fff001fefd9 = 0x3e;
    *(uint64_t*)0x7fff001fefd8 = v7203;

    // 0x1805ad70a: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t486;
    *(uint8_t*)0x7fff001fefe6 = t487;
    *(uint8_t*)0x7fff001fefe5 = t488;
    *(uint8_t*)0x7fff001fefe4 = t489;
    *(uint8_t*)0x7fff001fefe3 = t490;
    *(uint8_t*)0x7fff001fefe2 = t491;
    *(uint8_t*)0x7fff001fefe1 = t492;
    *(uint64_t*)0x7fff001fefe0 = v7376;

    // 0x1803e1848: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1803e184d;

    // 0x1803e1855: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1803e185a;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t493;
    *(uint8_t*)0x7fff001feff6 = t494;
    *(uint8_t*)0x7fff001feff5 = t495;
    *(uint8_t*)0x7fff001feff4 = t496;
    *(uint8_t*)0x7fff001feff3 = t497;
    *(uint8_t*)0x7fff001feff2 = t498;
    *(uint8_t*)0x7fff001feff1 = t499;
    *(uint64_t*)0x7fff001feff0 = v7606;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v7564;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t500;
    *(uint8_t*)0x7fff001fefe6 = t501;
    *(uint8_t*)0x7fff001fefe5 = t502;
    *(uint8_t*)0x7fff001fefe4 = t503;
    *(uint8_t*)0x7fff001fefe3 = t504;
    *(uint8_t*)0x7fff001fefe2 = t505;
    *(uint8_t*)0x7fff001fefe1 = t506;
    *(uint64_t*)0x7fff001fefe0 = v7598;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t507;
```
