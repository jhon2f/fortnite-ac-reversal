# Devirtualized pseudocode — chain driver_140434223

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140434223` |
| seed | `0xd7f236dc7b95ab88` |
| insns_emulated | `3365` |
| expected_insns | `796` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1396` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 766 |
| raw mem_writes | 5896 |
| stmts after lifting | 1732 |
| constant-only writes before fold | 920 |
| constant-only writes after fold  | 920 |
| byte-stores coalesced | 80 |
| stmts killed by DCE | 458 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff0b0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1398
```

## CSE common sub-expressions

```
    t1 = (v3645 & v3621)
    t2 = (v3567 >> 0x19)
    t3 = (v3668 & v3621)
    t4 = zext<?>(v3765)
    t5 = zext<?>(v3813)
    t6 = zext<?>(v3821)
    t7 = (v3829 >> 0x1f)
    t8 = concat(0x0, (((~(v3847) & ~(v3851)) == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3862)
   t10 = (v3909 >> 0x32)
   t11 = (v4051 >> 0x1e)
   t12 = (v4085 << 0x1f)
   t13 = (v3878 | v4095)
   t14 = (v4109 >> 0x3d)
   t15 = zext<?>(v4145)
   t16 = (v4049 >> 0x3e)
   t17 = concat(0x7fffff, ((v4174 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v4186)
   t19 = zext<?>(v4194)
   t20 = concat(extract<63:8>(v4195), ((((~(v3847) & ~(v3851)) == 1) ? 0x1 : 0x0) & ((v4174 == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, (((~(v4206) & ~(v4210)) == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, ((((~(v4206) & ~(v4210)) == 1) ? 0x1 : 0x0) | ((((~(v3847) & ~(v3851)) == 1) ? 0x1 : 0x0) & ((v4174 == 1) ? 0x1 : 0x0))))
   t23 = concat(0x0, extract<7:0>(v4155))
   t24 = concat(0x0, (extract<7:0>(v4155) + ((((~(v4206) & ~(v4210)) == 1) ? 0x1 : 0x0) | ((((~(v3847) & ~(v3851)) == 1) ? 0x1 : 0x0) & ((v4174 == 1) ? 0x1 : 0x0)))))
   t25 = (v4286 & v4102)
   t26 = zext<?>(v4296)
   t27 = (v4297 << 0x3e)
   t28 = (v4288 | v4299)
   t29 = (v4315 ^ v4313)
   t30 = (v4317 * v4313)
   t31 = (v4328 >> 0x3c)
   t32 = (v4337 >> 0x20)
   t33 = (v4339 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
   t34 = (v4355 ^ v4353)
   t35 = (v4357 * v4353)
   t36 = (v4368 >> 0x3c)
   t37 = (v4377 >> 0x20)
   t38 = (v4379 >> (zext<64>(extract<7:0>(v4370)) & 0x3f))
   t39 = (v4346 ^ v4324)
   t40 = (v4393 * v4313)
   t41 = (v4386 ^ v4364)
   t42 = (v4404 * v4353)
   t43 = (v4411 ^ v4400)
   t44 = (v4422 ^ v4415)
   t45 = (v4433 ^ v4431)
   t46 = (v4435 * v4431)
   t47 = (v4446 >> 0x3c)
   t48 = (v4455 >> 0x20)
   t49 = (v4457 >> (zext<64>(extract<7:0>(v4448)) & 0x3f))
   t50 = (v4464 ^ v4442)
   t51 = (v4471 * v4431)
   t52 = (v4478 ^ v4400)
   t53 = (v4489 ^ v4482)
   t54 = (v4500 - v4498)
   t55 = (v4523 + v4498)
   t56 = (v4491 | v4424)
   t57 = concat(0x0, ((v4547 == 1) ? 0x1 : 0x0))
   t58 = (v4553 ^ v4551)
   t59 = (v4557 * v4551)
   t60 = (v4568 >> 0x3c)
   t61 = (v4577 >> 0x20)
   t62 = (v4579 >> (zext<64>(extract<7:0>(v4570)) & 0x3f))
   t63 = (v4586 ^ v4564)
   t64 = (v4593 * v4551)
   t65 = (v4600 ^ v4400)
   t66 = concat(0x0, ((v4626 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v4630)
   t68 = (v4640 * v4638)
   t69 = (v4642 + v2390)
   t70 = (v4721 - v3761)
   t71 = (v4733 ^ v4731)
   t72 = (v4735 * v4731)
   t73 = (v4746 >> 0x3c)
   t74 = (v4755 >> 0x20)
   t75 = (v4757 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
   t76 = (v4764 ^ v4742)
   t77 = (v4795 * v4731)
   t78 = (v4802 ^ v4400)
   t79 = (v4813 + v4806)
   t80 = (v4825 ^ v4823)
   t81 = (v4827 * v4823)
   t82 = (v4838 >> 0x3c)
   t83 = (v4847 >> 0x20)
   t84 = (v4849 >> (zext<64>(extract<7:0>(v4840)) & 0x3f))
   t85 = (v4856 ^ v4834)
   t86 = (v4872 ^ v4870)
   t87 = (v4874 * v4870)
   t88 = (v4885 >> 0x3c)
   t89 = (v4894 >> 0x20)
   t90 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t91 = (v4863 * v4823)
   t92 = (v4903 ^ v4881)
   t93 = (v4914 * v4870)
   t94 = (v4910 ^ v4921)
   t95 = (v4934 ^ v4932)
   t96 = (v4936 * v4932)
   t97 = (v4947 >> 0x3c)
   t98 = (v4956 >> 0x20)
   t99 = (v4958 >> (zext<64>(extract<7:0>(v4949)) & 0x3f))
  t100 = (v4972 ^ v4925)
  t101 = (v4965 ^ v4943)
  t102 = (v4981 * v4932)
  t103 = (v4988 ^ v4921)
  t104 = (v4999 ^ v4992)
  t105 = (v4815 * v4631)
  t106 = (v5036 - v5008)
  t107 = (v5001 | v4974)
  t108 = concat(extract<63:8>(v4306), ((v5055 == 1) ? 0x1 : 0x0))
  t109 = (v5061 ^ v5059)
  t110 = (v5063 * v5059)
  t111 = (v5074 >> 0x3c)
  t112 = (v5083 >> 0x20)
  t113 = (v5085 >> (zext<64>(extract<7:0>(v5076)) & 0x3f))
  t114 = (v5092 ^ v5070)
  t115 = (v5099 * v5059)
  t116 = concat(0x0, (0x1 & ((v5055 == 1) ? 0x1 : 0x0)))
  t117 = (v5106 ^ v4921)
  t118 = concat(0x0, ((v5139 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v5146)
  t120 = (v4555 ^ v5149)
  t121 = (v5151 * v5149)
  t122 = (v5162 >> 0x3c)
  t123 = (v5171 >> 0x20)
  t124 = (v5173 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
  t125 = zext<?>(v5187)
  t126 = (v5180 ^ v5158)
  t127 = (v5206 * v5149)
  t128 = (v5213 ^ v4921)
  t129 = (v5046 + v5008)
  t130 = (v5243 - v5235)
  t131 = (v5295 + v5245)
  t132 = (v5297 * v5188)
  t133 = (v5235 + v5452)
  t134 = -(v5467)
  t135 = (v5469 + v5477)
  t136 = (v5479 + 0xaf5c)
  t137 = (v5665 - v5235)
  t138 = (v5672 - v5452)
  t139 = (v5680 - v5508)
  t140 = (v5696 + v5688)
  t141 = (v5235 + v4667)
  t142 = (v5706 + v5452)
  t143 = (v5714 + v5508)
  t144 = (v5722 + v5734)
  t145 = (v5765 - v5763)
  t146 = (v5767 - v5756)
  t147 = (v5785 + v5783)
  t148 = (v5795 | v5797)
  t149 = (v5799 | v5806)
  t150 = (v5808 * v5787)
  t151 = (v5830 - v5815)
  t152 = (v5846 + v5838)
  t153 = (v5787 - v5815)
  t154 = (v5856 + v5815)
  t155 = (v5864 - v5882)
  t156 = (v5872 + v5882)
  t157 = (v5902 + v5894)
  t158 = (v5963 * v5965)
  t159 = (v5965 - v5956)
  t160 = (v5971 + v5979)
  t161 = (v5989 * v5981)
  t162 = (v5967 - v5991)
  t163 = (v5995 - v5956)
  t164 = (v6003 + v5979)
  t165 = (v5981 - v5991)
  t166 = (v5991 + v5956)
  t167 = (v6019 - v6035)
  t168 = (v6027 + v6035)
  t169 = (v6055 + v6047)
  t170 = (v6067 | v5806)
  t171 = (v6039 * v6085)
  t172 = (v6057 + v6092)
  t173 = (v6158 * v4631)
  t174 = (v6250 - v6160)
  t175 = (v6268 + v6160)
  t176 = (v6148 + v6272)
  t177 = (v6150 - v6272)
  t178 = (v6298 - v6272)
  t179 = (v6308 * v6310)
  t180 = (v6300 - v6312)
  t181 = (v6288 + v6312)
  t182 = (v6290 - v6312)
  t183 = (v6328 + v6324)
  t184 = (v6352 - v6324)
  t185 = (v6438 | v6445)
  t186 = (v6447 * v6401)
  t187 = (v6479 * v6481)
  t188 = (v6481 - v6413)
  t189 = (v6487 + v6495)
  t190 = (v6505 * v6497)
  t191 = (v6483 - v6507)
  t192 = (v6511 - v6413)
  t193 = (v6519 + v6495)
  t194 = (v6497 - v6507)
  t195 = (v6539 - v6535)
  t196 = (v6547 * v6085)
  t197 = (v6507 + v6413)
  t198 = (v6559 + v6535)
  t199 = (v6575 + v6567)
  t200 = (v6577 + v6555)
  t201 = (v6604 + v5217)
  t202 = (v6606 * v6310)
  t203 = (v6616 + v6624)
  t204 = (v4631 * v6647)
  t205 = (v6653 + v6649)
  t206 = (v6649 - v6663)
  t207 = (v6675 + v6667)
  t208 = (v6677 + 0x845e2)
  t209 = (v6685 * v6310)
  t210 = (v6667 - v6693)
  t211 = (v6697 + v6705)
  t212 = (v6663 + v4648)
  t213 = (v6719 + v6693)
  t214 = (v6727 + v6715)
  t215 = (v6743 + v6735)
  t216 = (v6745 + v5744)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v3567)
  t302 = extract<55:48>(v3567)
  t303 = extract<47:40>(v3567)
  t304 = extract<39:32>(v3567)
  t305 = extract<31:24>(v3567)
  t306 = extract<23:16>(v3567)
  t307 = extract<15:8>(v3567)
  t308 = extract<31:0>(v3761)
  t309 = extract<63:56>(v3761)
  t310 = extract<55:48>(v3761)
  t311 = extract<47:40>(v3761)
  t312 = extract<39:32>(v3761)
  t313 = extract<31:24>(v3761)
  t314 = extract<23:16>(v3761)
  t315 = extract<15:8>(v3761)
  t316 = (v3765 & 0x7fffffff)
  t317 = -(v3813)
  t318 = extract<31:0>(v3853)
  t319 = (extract<31:0>(v3831) + extract<31:0>(v3853))
  t320 = (v3862 & 0x7fffffff)
  t321 = -(v4186)
  t322 = (extract<7:0>(v4155) + ((((~(v4206) & ~(v4210)) == 1) ? 0x1 : 0x0) | ((((~(v3847) & ~(v3851)) == 1) ? 0x1 : 0x0) & ((v4174 == 1) ? 0x1 : 0x0))))
  t323 = zext<?>(v4295)
  t324 = extract<63:56>(v4502)
  t325 = extract<55:48>(v4502)
  t326 = extract<47:40>(v4502)
  t327 = extract<39:32>(v4502)
  t328 = extract<31:24>(v4502)
  t329 = extract<23:16>(v4502)
  t330 = extract<15:8>(v4502)
  t331 = (v4604 - v4611)
  t332 = (extract<31:0>(v4628) & extract<31:0>(v4549))
  t333 = extract<63:56>(v4648)
  t334 = extract<55:48>(v4648)
  t335 = extract<47:40>(v4648)
  t336 = extract<39:32>(v4648)
  t337 = extract<31:24>(v4648)
  t338 = extract<23:16>(v4648)
  t339 = extract<15:8>(v4648)
  t340 = extract<63:56>(v4680)
  t341 = extract<55:48>(v4680)
  t342 = extract<47:40>(v4680)
  t343 = extract<39:32>(v4680)
  t344 = extract<31:24>(v4680)
  t345 = extract<23:16>(v4680)
  t346 = extract<15:8>(v4680)
  t347 = extract<63:56>(v4693)
  t348 = extract<55:48>(v4693)
  t349 = extract<47:40>(v4693)
  t350 = extract<39:32>(v4693)
  t351 = extract<31:24>(v4693)
  t352 = extract<23:16>(v4693)
  t353 = extract<15:8>(v4693)
  t354 = extract<63:56>(v4527)
  t355 = extract<55:48>(v4527)
  t356 = extract<47:40>(v4527)
  t357 = extract<39:32>(v4527)
  t358 = extract<31:24>(v4527)
  t359 = extract<23:16>(v4527)
  t360 = extract<15:8>(v4527)
  t361 = extract<63:56>(v4780)
  t362 = extract<55:48>(v4780)
  t363 = extract<47:40>(v4780)
  t364 = extract<39:32>(v4780)
  t365 = extract<31:24>(v4780)
  t366 = extract<23:16>(v4780)
  t367 = extract<15:8>(v4780)
  t368 = (v5117 - v5124)
  t369 = (0x1 & ((v5055 == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v5145)
  t371 = (extract<31:0>(v5143) & v5146)
  t372 = extract<63:56>(v5188)
  t373 = extract<55:48>(v5188)
  t374 = extract<47:40>(v5188)
  t375 = extract<39:32>(v5188)
  t376 = extract<31:24>(v5187)
  t377 = extract<23:16>(v5187)
  t378 = extract<15:8>(v5187)
  t379 = extract<63:56>(v5217)
  t380 = extract<55:48>(v5217)
  t381 = extract<47:40>(v5217)
  t382 = extract<39:32>(v5217)
  t383 = extract<31:24>(v5217)
  t384 = extract<23:16>(v5217)
  t385 = extract<15:8>(v5217)
  t386 = extract<63:56>(v5744)
  t387 = extract<55:48>(v5744)
  t388 = extract<47:40>(v5744)
  t389 = extract<39:32>(v5744)
  t390 = extract<31:24>(v5744)
  t391 = extract<23:16>(v5744)
  t392 = extract<15:8>(v5744)
  t393 = extract<63:56>(v5916)
  t394 = extract<55:48>(v5916)
  t395 = extract<47:40>(v5916)
  t396 = extract<39:32>(v5916)
  t397 = extract<31:24>(v5916)
  t398 = extract<23:16>(v5916)
  t399 = extract<15:8>(v5916)
  t400 = extract<63:56>(v6096)
  t401 = extract<55:48>(v6096)
  t402 = extract<47:40>(v6096)
  t403 = extract<39:32>(v6096)
  t404 = extract<31:24>(v6096)
  t405 = extract<23:16>(v6096)
  t406 = extract<15:8>(v6096)
  t407 = extract<63:56>(v6366)
  t408 = extract<55:48>(v6366)
  t409 = extract<47:40>(v6366)
  t410 = extract<39:32>(v6366)
  t411 = extract<31:24>(v6366)
  t412 = extract<23:16>(v6366)
  t413 = extract<15:8>(v6366)
  t414 = extract<63:56>(v6458)
  t415 = extract<55:48>(v6458)
  t416 = extract<47:40>(v6458)
  t417 = extract<39:32>(v6458)
  t418 = extract<31:24>(v6458)
  t419 = extract<23:16>(v6458)
  t420 = extract<15:8>(v6458)
  t421 = extract<63:56>(v6585)
  t422 = extract<55:48>(v6585)
  t423 = extract<47:40>(v6585)
  t424 = extract<39:32>(v6585)
  t425 = extract<31:24>(v6585)
  t426 = extract<23:16>(v6585)
  t427 = extract<15:8>(v6585)
  t428 = extract<63:56>(v6628)
  t429 = extract<55:48>(v6628)
  t430 = extract<47:40>(v6628)
  t431 = extract<39:32>(v6628)
  t432 = extract<31:24>(v6628)
  t433 = extract<23:16>(v6628)
  t434 = extract<15:8>(v6628)
  t435 = extract<7:0>(v6821)
  t436 = (0x2 * extract<7:0>(v6821))
  t437 = (0x3 * extract<7:0>(v6821))
  t438 = (0x4 * extract<7:0>(v6821))
  t439 = (0x5 * extract<7:0>(v6821))
  t440 = (0x6 * extract<7:0>(v6821))
  t441 = (0x7 * extract<7:0>(v6821))
  t442 = (0x8 * extract<7:0>(v6821))
  t443 = (0x9 * extract<7:0>(v6821))
  t444 = (0xa * extract<7:0>(v6821))
  t445 = (0xb * extract<7:0>(v6821))
  t446 = (0xc * extract<7:0>(v6821))
  t447 = (0xd * extract<7:0>(v6821))
  t448 = (0xe * extract<7:0>(v6821))
  t449 = (0xf * extract<7:0>(v6821))
  t450 = (0x10 * extract<7:0>(v6821))
  t451 = (0x11 * extract<7:0>(v6821))
  t452 = (0x12 * extract<7:0>(v6821))
  t453 = (0x13 * extract<7:0>(v6821))
  t454 = (0x14 * extract<7:0>(v6821))
  t455 = (0x15 * extract<7:0>(v6821))
  t456 = (0x16 * extract<7:0>(v6821))
  t457 = (0x17 * extract<7:0>(v6821))
  t458 = (0x18 * extract<7:0>(v6821))
  t459 = (0x19 * extract<7:0>(v6821))
  t460 = (0x1a * extract<7:0>(v6821))
  t461 = (0x1b * extract<7:0>(v6821))
  t462 = (0x1c * extract<7:0>(v6821))
  t463 = (0x1d * extract<7:0>(v6821))
  t464 = (0x1e * extract<7:0>(v6821))
  t465 = (0x1f * extract<7:0>(v6821))
  t466 = (0x20 * extract<7:0>(v6821))
  t467 = (0x21 * extract<7:0>(v6821))
  t468 = (0x22 * extract<7:0>(v6821))
  t469 = (0x23 * extract<7:0>(v6821))
  t470 = (0x24 * extract<7:0>(v6821))
  t471 = (0x25 * extract<7:0>(v6821))
  t472 = (0x26 * extract<7:0>(v6821))
  t473 = (0x27 * extract<7:0>(v6821))
  t474 = (0x28 * extract<7:0>(v6821))
  t475 = (0x29 * extract<7:0>(v6821))
  t476 = (0x2a * extract<7:0>(v6821))
  t477 = (0x2b * extract<7:0>(v6821))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140196ccb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bfb76a: mov rbp, rsp
    rbp = v2770;

    // 0x141bfb774: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141bfb77c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141bfb784: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141bfb7bf: mov rdx, rcx
    rdx = v2796;

    // 0x141bfb7ef: imul rcx, r8
    rcx = v2911;

    // 0x141bfb82b: imul rdx, r8
    rdx = v2980;

    // 0x141bfb841: mov rcx, rsi
    rcx = v2794;

    // 0x141bfb848: mov r8, rsi
    r8 = v2794;

    // 0x141bfb85c: mov rdx, r15
    rdx = v3065;

    // 0x141bfb86a: mov r14, r10
    r14 = v3078;

    // 0x141bfb87c: add r14, rax
    r14 = v3091;

    // 0x141bfb883: mov r12, r14
    r12 = v3106;

    // 0x141bfb886: add r14, rdx
    r14 = v3071;

    // 0x141bfb8c0: mov rdx, r13
    rdx = v3144;

    // 0x141bfb918: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x141bfb930: mov rcx, r13
    rcx = v3144;

    // 0x141bfb992: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2673;

    // 0x141bfb996: mov r13, qword ptr [rdx + 0x50]
    r13 = v2054;

    // 0x141bfb9c0: mov r10, qword ptr [rbp - 0x10]
    r10 = v2794;

    // 0x141bfb9c4: mov r12, r10
    r12 = v3623;

    // 0x141bfb9ce: mov r15, r13
    r15 = v3567;

    // 0x141bfb9d1: and r15, rax
    r15 = t1;

    // 0x141bfb9db: shr r13, 0x19
    r13 = t2;

    // 0x141bfb9df: and r13, rax
    r13 = t3;

    // 0x141bfb9e2: mov rax, r12
    rax = v3627;

    // 0x141bfb9ed: mov r8, r10
    r8 = v3661;

    // 0x141bfb9f4: mov rbx, r8
    rbx = v3701;

    // 0x141bfb9fb: add rbx, rax
    rbx = v3684;

    // 0x141bfb9fe: mov r9, r12
    r9 = v3627;

    // 0x141bfba05: mov rdi, r9
    rdi = v3724;

    // 0x141bfba0c: add rdi, rbx
    rdi = v3714;

    // 0x141bfba1f: mov r14, qword ptr [rdx + 0x100]
    r14 = v2055;

    // 0x141bfba28: lea esi, [rdi + r14]
    rsi = t4;

    // 0x141bfba35: mov eax, esi
    rax = t4;

    // 0x141bfba37: sub esi, edi
    rsi = t4;

    // 0x141bfba40: and eax, edi
    rax = t5;

    // 0x141bfba42: and esi, edi
    rsi = t6;

    // 0x141bfba44: mov r11, r14
    r11 = v3761;

    // 0x141bfba47: shr r11, 0x1f
    r11 = t7;

    // 0x141bfba4f: seta dil
    rdi = t8;

    // 0x141bfba56: add r11d, edi
    r11 = t9;

    // 0x141bfba5b: mov r14, rsi
    r14 = v3822;

    // 0x141bfba69: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x141bfba75: mov r13, qword ptr [rbp - 0x30]
    r13 = v3567;

    // 0x141bfba79: mov rdx, r13
    rdx = v3907;

    // 0x141bfba7c: shr rdx, 0x32
    rdx = t10;

    // 0x141bfba84: mov r12, rcx
    r12 = v3754;

    // 0x141bfbac4: mov r9, qword ptr [rbp - 8]
    r9 = v3761;

    // 0x141bfbac8: mov rax, r9
    rax = v4049;

    // 0x141bfbacb: shr rax, 0x1e
    rax = t11;

    // 0x141bfbad3: mov eax, r11d
    rax = t9;

    // 0x141bfbad6: sub eax, ecx
    rax = t9;

    // 0x141bfbad8: add eax, r12d
    rax = t9;

    // 0x141bfbadb: mov esi, eax
    rsi = t9;

    // 0x141bfbadd: shl rax, 0x1f
    rax = t12;

    // 0x141bfbae1: or r14, rax
    r14 = t13;

    // 0x141bfbae4: mov r8, r9
    r8 = v4049;

    // 0x141bfbae7: shr r8, 0x3d
    r8 = t14;

    // 0x141bfbaff: and esi, ebx
    rsi = t15;

    // 0x141bfbb07: shr r9, 0x3e
    r9 = t16;

    // 0x141bfbb15: sete bl
    rbx = t17;

    // 0x141bfbb18: add r12d, r11d
    r12 = t9;

    // 0x141bfbb1b: and r12d, r15d
    r12 = t18;

    // 0x141bfbb1e: mov r10d, dword ptr [rbp - 0x38]
    r10 = t19;

    // 0x141bfbb22: and r10b, bl
    r10 = t20;

    // 0x141bfbb28: seta dl
    rdx = t21;

    // 0x141bfbb2b: or dl, r10b
    rdx = t22;

    // 0x141bfbb46: add al, r9b
    rax = t23;

    // 0x141bfbb49: add al, dl
    rax = t24;

    // 0x141bfbb4b: sub al, dil
    rax = t24;

    // 0x141bfbb58: and rbx, r14
    rbx = t25;

    // 0x141bfbb5b: movzx eax, al
    rax = t26;

    // 0x141bfbb5e: shl rax, 0x3e
    rax = t27;

    // 0x141bfbb62: or rbx, rax
    rbx = t28;

    // 0x141bfbb6f: mov rsi, r13
    rsi = v3907;

    // 0x141bfbb72: xor rsi, rdx
    rsi = t29;

    // 0x141bfbb75: imul rsi, rdx
    rsi = t30;

    // 0x141bfbb79: mov rcx, rsi
    rcx = v4324;

    // 0x141bfbb7c: shr rcx, 0x3c
    rcx = t31;

    // 0x141bfbb80: mov rax, rsi
    rax = v4324;

    // 0x141bfbb83: shr rax, 0x20
    rax = t32;

    // 0x141bfbb87: shr rax, cl
    rax = t33;

    // 0x141bfbb94: mov r9, r13
    r9 = v3907;

    // 0x141bfbb97: xor r9, r8
    r9 = t34;

    // 0x141bfbb9a: imul r9, r8
    r9 = t35;

    // 0x141bfbb9e: mov rcx, r9
    rcx = v4364;

    // 0x141bfbba1: shr rcx, 0x3c
    rcx = t36;

    // 0x141bfbba5: mov r10, r9
    r10 = v4364;

    // 0x141bfbba8: shr r10, 0x20
    r10 = t37;

    // 0x141bfbbac: shr r10, cl
    r10 = t38;

    // 0x141bfbbaf: xor rax, rsi
    rax = t39;

    // 0x141bfbbb2: imul rax, rdx
    rax = t40;

    // 0x141bfbbb6: xor r10, r9
    r10 = t41;

    // 0x141bfbbb9: imul r10, r8
    r10 = t42;

    // 0x141bfbbbd: xor r10, rax
    r10 = t43;

    // 0x141bfbbca: xor r8, r10
    r8 = t44;

    // 0x141bfbbd7: mov rsi, r13
    rsi = v3907;

    // 0x141bfbbda: xor rsi, rdx
    rsi = t45;

    // 0x141bfbbdd: imul rsi, rdx
    rsi = t46;

    // 0x141bfbbe1: mov rcx, rsi
    rcx = v4442;

    // 0x141bfbbe4: shr rcx, 0x3c
    rcx = t47;

    // 0x141bfbbe8: mov r9, rsi
    r9 = v4442;

    // 0x141bfbbeb: shr r9, 0x20
    r9 = t48;

    // 0x141bfbbef: shr r9, cl
    r9 = t49;

    // 0x141bfbbf2: xor r9, rsi
    r9 = t50;

    // 0x141bfbbf5: imul r9, rdx
    r9 = t51;

    // 0x141bfbbf9: xor r9, rax
    r9 = t52;

    // 0x141bfbc06: xor rcx, r9
    rcx = t53;

    // 0x141bfbc09: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3603;

    // 0x141bfbc0d: mov rdx, rbx
    rdx = v4306;

    // 0x141bfbc10: sub rdx, rsi
    rdx = t54;

    // 0x141bfbc1a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2940;

    // 0x141bfbc1e: imul rdx, rdi
    rdx = v4502;

    // 0x141bfbc22: add rdx, rsi
    rdx = t55;

    // 0x141bfbc27: or rcx, r8
    rcx = t56;

    // 0x141bfbc2a: sete sil
    rsi = t57;

    // 0x141bfbc38: mov r9, r13
    r9 = v3907;

    // 0x141bfbc3b: mov r11, r13
    r11 = v3907;

    // 0x141bfbc3e: xor r9, r8
    r9 = t58;

    // 0x141bfbc41: imul r9, r8
    r9 = t59;

    // 0x141bfbc45: mov rcx, r9
    rcx = v4564;

    // 0x141bfbc48: shr rcx, 0x3c
    rcx = t60;

    // 0x141bfbc4c: mov r10, r9
    r10 = v4564;

    // 0x141bfbc4f: shr r10, 0x20
    r10 = t61;

    // 0x141bfbc53: shr r10, cl
    r10 = t62;

    // 0x141bfbc56: xor r10, r9
    r10 = t63;

    // 0x141bfbc59: imul r10, r8
    r10 = t64;

    // 0x141bfbc5d: xor r10, rax
    r10 = t65;

    // 0x141bfbc70: sete r12b
    r12 = t66;

    // 0x141bfbc74: and r12d, esi
    r12 = t67;

    // 0x141bfbc81: mov rsi, r12
    rsi = v4631;

    // 0x141bfbc84: imul rsi, rcx
    rsi = t68;

    // 0x141bfbc88: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2673;

    // 0x141bfbc8c: add rsi, qword ptr [rcx + 0xc0]
    rsi = t69;

    // 0x141bfbc9a: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x141bfbca1: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x141bfbca9: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x141bfbcbe: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3008;

    // 0x141bfbccd: sub r9, qword ptr [rbp - 8]
    r9 = t70;

    // 0x141bfbcdb: mov rsi, r13
    rsi = v3907;

    // 0x141bfbcde: xor rsi, rdx
    rsi = t71;

    // 0x141bfbce1: imul rsi, rdx
    rsi = t72;

    // 0x141bfbce5: mov rcx, rsi
    rcx = v4742;

    // 0x141bfbce8: shr rcx, 0x3c
    rcx = t73;

    // 0x141bfbcec: mov r8, rsi
    r8 = v4742;

    // 0x141bfbcef: shr r8, 0x20
    r8 = t74;

    // 0x141bfbcf3: shr r8, cl
    r8 = t75;

    // 0x141bfbcf6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2824;

    // 0x141bfbcfa: or rcx, rdi
    rcx = v4521;

    // 0x141bfbcfd: imul rcx, r9
    rcx = v4723;

    // 0x141bfbd05: xor r8, rsi
    r8 = t76;

    // 0x141bfbd08: imul r8, rdx
    r8 = t77;

    // 0x141bfbd0c: xor r8, rax
    r8 = t78;

    // 0x141bfbd19: add rax, r8
    rax = t79;

    // 0x141bfbd26: mov rdx, r13
    rdx = v3907;

    // 0x141bfbd29: xor rdx, r8
    rdx = t80;

    // 0x141bfbd2c: imul rdx, r8
    rdx = t81;

    // 0x141bfbd30: mov rcx, rdx
    rcx = v4834;

    // 0x141bfbd33: shr rcx, 0x3c
    rcx = t82;

    // 0x141bfbd37: mov rsi, rdx
    rsi = v4834;

    // 0x141bfbd3a: shr rsi, 0x20
    rsi = t83;

    // 0x141bfbd3e: shr rsi, cl
    rsi = t84;

    // 0x141bfbd41: xor rsi, rdx
    rsi = t85;

    // 0x141bfbd4e: mov r10, r13
    r10 = v3907;

    // 0x141bfbd51: xor r10, r9
    r10 = t86;

    // 0x141bfbd54: imul r10, r9
    r10 = t87;

    // 0x141bfbd58: mov rcx, r10
    rcx = v4881;

    // 0x141bfbd5b: shr rcx, 0x3c
    rcx = t88;

    // 0x141bfbd5f: mov rdx, r10
    rdx = v4881;

    // 0x141bfbd62: shr rdx, 0x20
    rdx = t89;

    // 0x141bfbd66: shr rdx, cl
    rdx = t90;

    // 0x141bfbd69: imul rsi, r8
    rsi = t91;

    // 0x141bfbd6d: xor rdx, r10
    rdx = t92;

    // 0x141bfbd70: imul rdx, r9
    rdx = t93;

    // 0x141bfbd74: xor rsi, rdx
    rsi = t94;

    // 0x141bfbd81: mov r9, r13
    r9 = v3907;

    // 0x141bfbd84: xor r9, r8
    r9 = t95;

    // 0x141bfbd87: imul r9, r8
    r9 = t96;

    // 0x141bfbd8b: mov rcx, r9
    rcx = v4943;

    // 0x141bfbd8e: shr rcx, 0x3c
    rcx = t97;

    // 0x141bfbd92: mov r10, r9
    r10 = v4943;

    // 0x141bfbd95: shr r10, 0x20
    r10 = t98;

    // 0x141bfbd99: shr r10, cl
    r10 = t99;

    // 0x141bfbda6: xor rcx, rsi
    rcx = t100;

    // 0x141bfbda9: xor r10, r9
    r10 = t101;

    // 0x141bfbdac: imul r10, r8
    r10 = t102;

    // 0x141bfbdb0: xor r10, rdx
    r10 = t103;

    // 0x141bfbdbd: xor r8, r10
    r8 = t104;

    // 0x141bfbdc0: imul rax, r12
    rax = t105;

    // 0x141bfbdc4: mov r13, qword ptr [rbp - 0x50]
    r13 = v2796;

    // 0x141bfbdcb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2867;

    // 0x141bfbde0: sub r14, rax
    r14 = t106;

    // 0x141bfbde3: imul r14, r9
    r14 = v5038;

    // 0x141bfbde7: or r8, rcx
    r8 = t107;

    // 0x141bfbdea: sete bl
    rbx = t108;

    // 0x141bfbdf7: mov r9, r11
    r9 = v4555;

    // 0x141bfbdfa: xor r9, r8
    r9 = t109;

    // 0x141bfbdfd: imul r9, r8
    r9 = t110;

    // 0x141bfbe01: mov rcx, r9
    rcx = v5070;

    // 0x141bfbe04: shr rcx, 0x3c
    rcx = t111;

    // 0x141bfbe08: mov r10, r9
    r10 = v5070;

    // 0x141bfbe0b: shr r10, 0x20
    r10 = t112;

    // 0x141bfbe0f: shr r10, cl
    r10 = t113;

    // 0x141bfbe12: xor r10, r9
    r10 = t114;

    // 0x141bfbe15: imul r10, r8
    r10 = t115;

    // 0x141bfbe19: and sil, bl
    rsi = t116;

    // 0x141bfbe1c: xor r10, rdx
    r10 = t117;

    // 0x141bfbe2f: sete r8b
    r8 = t118;

    // 0x141bfbe33: mov r9, r8
    r9 = v5141;

    // 0x141bfbe36: movzx r8d, sil
    r8 = t119;

    // 0x141bfbe44: xor r11, r10
    r11 = t120;

    // 0x141bfbe47: imul r11, r10
    r11 = t121;

    // 0x141bfbe4b: mov rcx, r11
    rcx = v5158;

    // 0x141bfbe4e: shr rcx, 0x3c
    rcx = t122;

    // 0x141bfbe52: mov rsi, r11
    rsi = v5158;

    // 0x141bfbe55: shr rsi, 0x20
    rsi = t123;

    // 0x141bfbe59: shr rsi, cl
    rsi = t124;

    // 0x141bfbe5c: and r9d, r8d
    r9 = t125;

    // 0x141bfbe63: xor rsi, r11
    rsi = t126;

    // 0x141bfbe66: imul rsi, r10
    rsi = t127;

    // 0x141bfbe6a: xor rsi, rdx
    rsi = t128;

    // 0x141bfbe71: add r14, rax
    r14 = t129;

    // 0x141bfbe74: mov r8, rsi
    r8 = v5217;

    // 0x141bfbe77: sub r8, r14
    r8 = t130;

    // 0x141bfbe84: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x141bfbe88: mov r11, rax
    r11 = v5255;

    // 0x141bfbe8b: xor r11, r10
    r11 = v5253;

    // 0x141bfbe92: mov rcx, r11
    rcx = v5266;

    // 0x141bfbe99: mov rdx, r11
    rdx = v5266;

    // 0x141bfbead: add rsi, r8
    rsi = t131;

    // 0x141bfbec1: mov r10, rax
    r10 = v5255;

    // 0x141bfbec4: mov rbx, rax
    rbx = v5255;

    // 0x141bfbec7: xor r10, r8
    r10 = v5316;

    // 0x141bfbece: mov rcx, r10
    rcx = v5329;

    // 0x141bfbed5: mov r15, r10
    r15 = v5329;

    // 0x141bfbf00: mov r10, rax
    r10 = v5255;

    // 0x141bfbf03: xor r10, r8
    r10 = v5385;

    // 0x141bfbf0a: mov rcx, r10
    rcx = v5396;

    // 0x141bfbf11: mov r15, r10
    r15 = v5396;

    // 0x141bfbf32: imul rsi, r9
    rsi = t132;

    // 0x141bfbf36: mov r9, r13
    r9 = v5012;

    // 0x141bfbf3f: lea r8, [r14 + rsi]
    r8 = t133;

    // 0x141bfbf43: neg r8
    r8 = t134;

    // 0x141bfbf50: add r8, rax
    r8 = t135;

    // 0x141bfbf53: add r8, 0xaf5c
    r8 = t136;

    // 0x141bfbf62: imul r8, rax
    r8 = v5487;

    // 0x141bfbf77: mov rax, rbx
    rax = v5320;

    // 0x141bfbf7a: xor rax, r11
    rax = v5521;

    // 0x141bfbf81: mov rcx, rax
    rcx = v5532;

    // 0x141bfbf88: mov r13, rax
    r13 = v5532;

    // 0x141bfbfbd: mov rax, rbx
    rax = v5320;

    // 0x141bfbfc0: xor rax, rdi
    rax = v5605;

    // 0x141bfbfc7: mov rcx, rax
    rcx = v5616;

    // 0x141bfbfce: mov r13, rax
    r13 = v5616;

    // 0x141bfbfe9: sub r13, r14
    r13 = t137;

    // 0x141bfbfec: sub r13, rsi
    r13 = t138;

    // 0x141bfbfef: sub r13, r8
    r13 = t139;

    // 0x141bfbffc: add rax, r13
    rax = t140;

    // 0x141bfbfff: add r14, qword ptr [rbp - 0x38]
    r14 = t141;

    // 0x141bfc003: add r14, rsi
    r14 = t142;

    // 0x141bfc006: add r14, r8
    r14 = t143;

    // 0x141bfc017: add r14, rcx
    r14 = t144;

    // 0x141bfc01a: add r14, rax
    r14 = v5736;

    // 0x141bfc027: mov rcx, r9
    rcx = v5456;

    // 0x141bfc02d: mov r9, qword ptr [rbp - 0x98]
    r9 = v2792;

    // 0x141bfc034: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4680;

    // 0x141bfc038: sub rdx, r9
    rdx = t145;

    // 0x141bfc03b: sub rdx, rax
    rdx = t146;

    // 0x141bfc03e: mov rsi, rdx
    rsi = v5775;

    // 0x141bfc04b: add rdx, rsi
    rdx = t147;

    // 0x141bfc04e: mov rsi, r12
    rsi = v4631;

    // 0x141bfc051: mov r13, qword ptr [rbp - 0x28]
    r13 = v5018;

    // 0x141bfc055: or rsi, r13
    rsi = t148;

    // 0x141bfc058: mov r10, qword ptr [rbp - 0x18]
    r10 = v5188;

    // 0x141bfc05c: or rsi, r10
    rsi = t149;

    // 0x141bfc05f: imul rsi, rdx
    rsi = t150;

    // 0x141bfc070: mov r15, rcx
    r15 = v5754;

    // 0x141bfc076: sub rdi, rsi
    rdi = t151;

    // 0x141bfc083: add r8, rdi
    r8 = t152;

    // 0x141bfc089: sub rdx, rsi
    rdx = t153;

    // 0x141bfc08c: add rax, rsi
    rax = t154;

    // 0x141bfc08f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5495;

    // 0x141bfc093: imul r8, rsi
    r8 = v5848;

    // 0x141bfc097: sub rdx, r8
    rdx = t155;

    // 0x141bfc09a: add rax, r8
    rax = t156;

    // 0x141bfc0a7: add rdi, rax
    rdi = t157;

    // 0x141bfc0ae: add rdi, rdx
    rdi = v5904;

    // 0x141bfc0b1: mov rax, qword ptr [rbp - 8]
    rax = v3761;

    // 0x141bfc0b5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4780;

    // 0x141bfc0bd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2673;

    // 0x141bfc0df: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3567;

    // 0x141bfc0e3: imul r8, rdx
    r8 = t158;

    // 0x141bfc0e7: sub rdx, rax
    rdx = t159;

    // 0x141bfc0f4: add rdx, rdi
    rdx = t160;

    // 0x141bfc0f7: mov r15, r12
    r15 = v4631;

    // 0x141bfc0fa: imul r15, rdx
    r15 = t161;

    // 0x141bfc0fe: sub r8, r15
    r8 = t162;

    // 0x141bfc101: sub r8, rax
    r8 = t163;

    // 0x141bfc104: add r8, rdi
    r8 = t164;

    // 0x141bfc107: sub rdx, r15
    rdx = t165;

    // 0x141bfc10a: add r15, rax
    r15 = t166;

    // 0x141bfc10d: imul r8, r13
    r8 = v6011;

    // 0x141bfc111: sub rdx, r8
    rdx = t167;

    // 0x141bfc114: add r15, r8
    r15 = t168;

    // 0x141bfc121: add rdi, r15
    rdi = t169;

    // 0x141bfc124: mov r15, r11
    r15 = v5647;

    // 0x141bfc127: or r15, rsi
    r15 = v5880;

    // 0x141bfc12e: or r15, r10
    r15 = t170;

    // 0x141bfc131: imul rdx, r15
    rdx = t171;

    // 0x141bfc135: add rdi, rdx
    rdi = t172;

    // 0x141bfc13c: mov r10, rcx
    r10 = v5930;

    // 0x141bfc149: mov rdx, rbx
    rdx = v5928;

    // 0x141bfc14c: or rdx, r8
    rdx = v6117;

    // 0x141bfc14f: add r8, rbx
    r8 = v6117;

    // 0x141bfc152: mov rax, r8
    rax = v6128;

    // 0x141bfc158: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2794;

    // 0x141bfc15c: mov r9, qword ptr [rbp - 0x48]
    r9 = v3603;

    // 0x141bfc163: mov rdx, rcx
    rdx = v6150;

    // 0x141bfc166: imul rdx, r12
    rdx = t173;

    // 0x141bfc177: mov rsi, rbx
    rsi = v5928;

    // 0x141bfc17e: mov rdi, rax
    rdi = v6166;

    // 0x141bfc198: or rsi, r8
    rsi = v6207;

    // 0x141bfc1ac: sub rax, rdx
    rax = t174;

    // 0x141bfc1af: mov r13, qword ptr [rbp - 0x28]
    r13 = v5018;

    // 0x141bfc1b3: imul rax, r13
    rax = v6258;

    // 0x141bfc1b7: add rax, rdx
    rax = t175;

    // 0x141bfc1ba: add r9, rax
    r9 = t176;

    // 0x141bfc1bd: mov rsi, r9
    rsi = v6280;

    // 0x141bfc1c0: sub rcx, rax
    rcx = t177;

    // 0x141bfc1c3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4502;

    // 0x141bfc1ca: sub rdx, rax
    rdx = t178;

    // 0x141bfc1cd: mov rax, rcx
    rax = v6290;

    // 0x141bfc1d0: mov r9, qword ptr [rbp - 0x18]
    r9 = v5188;

    // 0x141bfc1d4: imul rax, r9
    rax = t179;

    // 0x141bfc1d8: sub rdx, rax
    rdx = t180;

    // 0x141bfc1db: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6316;

    // 0x141bfc1e0: add rsi, rax
    rsi = t181;

    // 0x141bfc1e3: sub rcx, rax
    rcx = t182;

    // 0x141bfc1e6: add rsi, rdx
    rsi = t183;

    // 0x141bfc1e9: mov rax, rcx
    rax = v6336;

    // 0x141bfc1ec: sub rax, rdx
    rax = t184;

    // 0x141bfc1f3: add rax, rsi
    rax = v6344;

    // 0x141bfc1f6: mov rcx, r10
    rcx = v6115;

    // 0x141bfc21e: add r8, qword ptr [rbp - 0x80]
    r8 = v4693;

    // 0x141bfc22c: mov rax, qword ptr [rbp - 0x50]
    rax = v2796;

    // 0x141bfc23b: or rax, qword ptr [rbp - 0x58]
    rax = v2824;

    // 0x141bfc23f: or rax, r9
    rax = v6310;

    // 0x141bfc242: mov r10, qword ptr [rbp - 0x30]
    r10 = v6067;

    // 0x141bfc246: or rax, r10
    rax = t185;

    // 0x141bfc249: imul rax, r8
    rax = t186;

    // 0x141bfc24d: add rax, rdi
    rax = v6454;

    // 0x141bfc257: mov r8, rcx
    r8 = v6374;

    // 0x141bfc264: mov rcx, qword ptr [rbp - 8]
    rcx = v3761;

    // 0x141bfc268: imul rax, rcx
    rax = t187;

    // 0x141bfc26c: sub rcx, rdx
    rcx = t188;

    // 0x141bfc279: add rcx, rsi
    rcx = t189;

    // 0x141bfc27c: mov rdi, r12
    rdi = v4631;

    // 0x141bfc27f: imul rdi, rcx
    rdi = t190;

    // 0x141bfc283: sub rax, rdi
    rax = t191;

    // 0x141bfc286: sub rax, rdx
    rax = t192;

    // 0x141bfc289: add rax, rsi
    rax = t193;

    // 0x141bfc28c: imul rax, r13
    rax = v6527;

    // 0x141bfc290: sub rcx, rdi
    rcx = t194;

    // 0x141bfc293: sub rcx, rax
    rcx = t195;

    // 0x141bfc296: imul rcx, r15
    rcx = t196;

    // 0x141bfc29a: add rdi, rdx
    rdi = t197;

    // 0x141bfc29d: add rdi, rax
    rdi = t198;

    // 0x141bfc2aa: add rax, rdi
    rax = t199;

    // 0x141bfc2ad: add rax, rcx
    rax = t200;

    // 0x141bfc2c1: add rax, qword ptr [rbp - 0x60]
    rax = t201;

    // 0x141bfc2d3: imul rax, r9
    rax = t202;

    // 0x141bfc2d7: add rcx, rax
    rcx = t203;

    // 0x141bfc2eb: imul r12, rax
    r12 = t204;

    // 0x141bfc2f9: add rax, r12
    rax = t205;

    // 0x141bfc2fc: imul rax, r13
    rax = v6655;

    // 0x141bfc300: sub r12, rax
    r12 = t206;

    // 0x141bfc30d: add rcx, r12
    rcx = t207;

    // 0x141bfc310: add rcx, 0x845e2
    rcx = t208;

    // 0x141bfc317: imul rcx, r9
    rcx = t209;

    // 0x141bfc31b: sub r12, rcx
    r12 = t210;

    // 0x141bfc328: add r12, rdx
    r12 = t211;

    // 0x141bfc32b: imul r12, r10
    r12 = v6707;

    // 0x141bfc32f: add rax, qword ptr [rbp - 0x90]
    rax = t212;

    // 0x141bfc336: add rax, rcx
    rax = t213;

    // 0x141bfc339: add rax, r12
    rax = t214;

    // 0x141bfc346: add rcx, rax
    rcx = t215;

    // 0x141bfc349: add rcx, r14
    rcx = t216;

    // 0x141bfc34c: mov r12, r8
    r12 = v6477;

    // 0x141bfc356: pop rbp
    rbp = v2057;

    // 0x1403bd072: mov rsp, r12
    rsp = v6761;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5916;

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
    r14 = v6096;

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
    rax = v6366;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6458;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6585;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bd082: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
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
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x14043423a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140196cdc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140196ced: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bfb769: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bfb7a5: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x78a7cfc74d088d5b;

    // 0x141bfb7ab: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2824;

    // 0x141bfb7bc: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x78a7cfc74d088d5c;

    // 0x141bfb7c2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xd7;
    *(uint8_t*)0x7fff001fede6 = 0x65;
    *(uint8_t*)0x7fff001fede5 = 0xab;
    *(uint8_t*)0x7fff001fede4 = 0x37;
    *(uint8_t*)0x7fff001fede3 = 0xca;
    *(uint8_t*)0x7fff001fede2 = 0x5b;
    *(uint8_t*)0x7fff001fede1 = 0x3c;
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x141bfb7ca: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2867;

    // 0x141bfb7d8: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141bfb800: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x14b973373c3a72d8;

    // 0x141bfb807: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2940;

    // 0x141bfb838: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3008;

    // 0x141bfb844: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x141bfb878: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3091;

    // 0x141bfb87f: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x141bfb8d5: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfb8df: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfb939: cmp qword ptr [rbp - 8], r12
    *(bytes<0>*)<sym> = v3091;

    // 0x141bfb946: cmp r12, r13
    *(bytes<0>*)<sym> = v3137;

    // 0x141bfb955: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfb95a: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfb979: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfb9b7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xc0;
    *(uint8_t*)0x7fff001fedee = 0x33;
    *(uint8_t*)0x7fff001feded = 0xcd;
    *(uint8_t*)0x7fff001fedec = 0x7a;
    *(uint8_t*)0x7fff001fedeb = 0x22;
    *(uint8_t*)0x7fff001fedea = 0x9;
    *(uint8_t*)0x7fff001fede9 = 0x57;
    *(uint64_t*)0x7fff001fede8 = v3603;

    // 0x141bfb9ca: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t301;
    *(uint8_t*)0x7fff001fee06 = t302;
    *(uint8_t*)0x7fff001fee05 = t303;
    *(uint8_t*)0x7fff001fee04 = t304;
    *(uint8_t*)0x7fff001fee03 = t305;
    *(uint8_t*)0x7fff001fee02 = t306;
    *(uint8_t*)0x7fff001fee01 = t307;
    *(uint64_t*)0x7fff001fee00 = v3567;

    // 0x141bfb9e9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3684;

    // 0x141bfba28: lea esi, [rdi + r14]
    *(bytes<0>*)<sym> = t308;

    // 0x141bfba2f: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t309;
    *(uint8_t*)0x7fff001fee2e = t310;
    *(uint8_t*)0x7fff001fee2d = t311;
    *(uint8_t*)0x7fff001fee2c = t312;
    *(uint8_t*)0x7fff001fee2b = t313;
    *(uint8_t*)0x7fff001fee2a = t314;
    *(uint8_t*)0x7fff001fee29 = t315;
    *(uint64_t*)0x7fff001fee28 = v3761;

    // 0x141bfba40: and eax, edi
    *(bytes<0>*)<sym> = t316;

    // 0x141bfba42: and esi, edi
    *(bytes<0>*)<sym> = t316;

    // 0x141bfba4d: cmp edx, eax
    *(bytes<0>*)<sym> = t317;

    // 0x141bfba53: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = t318;

    // 0x141bfba56: add r11d, edi
    *(bytes<0>*)<sym> = t319;

    // 0x141bfba5e: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfba96: cmp qword ptr [rbp - 0x18], rbx
    *(bytes<0>*)<sym> = v3684;

    // 0x141bfbaa9: cmp rcx, rbx
    *(bytes<0>*)<sym> = v3754;

    // 0x141bfbaff: and esi, ebx
    *(bytes<0>*)<sym> = t320;

    // 0x141bfbb0e: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t320;

    // 0x141bfbb1b: and r12d, r15d
    *(bytes<0>*)<sym> = t320;

    // 0x141bfbb1e: mov r10d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t318;

    // 0x141bfbb25: cmp edx, r12d
    *(bytes<0>*)<sym> = t321;

    // 0x141bfbb2e: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfbb34: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfbb5b: movzx eax, al
    *(bytes<0>*)<sym> = t322;
    *(bytes<0>*)<sym> = t323;

    // 0x141bfbc13: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t324;
    *(uint8_t*)0x7fff001fedae = t325;
    *(uint8_t*)0x7fff001fedad = t326;
    *(uint8_t*)0x7fff001fedac = t327;
    *(uint8_t*)0x7fff001fedab = t328;
    *(uint8_t*)0x7fff001fedaa = t329;
    *(uint8_t*)0x7fff001feda9 = t330;
    *(uint64_t*)0x7fff001feda8 = v4502;

    // 0x141bfbc6d: cmp r10, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x141bfbc74: and r12d, esi
    *(bytes<0>*)<sym> = t332;

    // 0x141bfbc93: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t333;
    *(uint8_t*)0x7fff001feda6 = t334;
    *(uint8_t*)0x7fff001feda5 = t335;
    *(uint8_t*)0x7fff001feda4 = t336;
    *(uint8_t*)0x7fff001feda3 = t337;
    *(uint8_t*)0x7fff001feda2 = t338;
    *(uint8_t*)0x7fff001feda1 = t339;
    *(uint64_t*)0x7fff001feda0 = v4648;

    // 0x141bfbc9d: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x4;
    *(uint8_t*)0x7fff001fedfe = 0xfe;
    *(uint8_t*)0x7fff001fedfd = 0x21;
    *(uint8_t*)0x7fff001fedfc = 0xc4;
    *(uint8_t*)0x7fff001fedfb = 0x62;
    *(uint8_t*)0x7fff001fedfa = 0xcc;
    *(uint8_t*)0x7fff001fedf9 = 0x71;
    *(uint64_t*)0x7fff001fedf8 = v4667;

    // 0x141bfbca5: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t340;
    *(uint8_t*)0x7fff001fedce = t341;
    *(uint8_t*)0x7fff001fedcd = t342;
    *(uint8_t*)0x7fff001fedcc = t343;
    *(uint8_t*)0x7fff001fedcb = t344;
    *(uint8_t*)0x7fff001fedca = t345;
    *(uint8_t*)0x7fff001fedc9 = t346;
    *(uint64_t*)0x7fff001fedc8 = v4680;

    // 0x141bfbcb0: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t347;
    *(uint8_t*)0x7fff001fedb6 = t348;
    *(uint8_t*)0x7fff001fedb5 = t349;
    *(uint8_t*)0x7fff001fedb4 = t350;
    *(uint8_t*)0x7fff001fedb3 = t351;
    *(uint8_t*)0x7fff001fedb2 = t352;
    *(uint8_t*)0x7fff001fedb1 = t353;
    *(uint64_t*)0x7fff001fedb0 = v4693;

    // 0x141bfbcc2: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = t354;
    *(uint8_t*)0x7fff001ff00e = t355;
    *(uint8_t*)0x7fff001ff00d = t356;
    *(uint8_t*)0x7fff001ff00c = t357;
    *(uint8_t*)0x7fff001ff00b = t358;
    *(uint8_t*)0x7fff001ff00a = t359;
    *(uint8_t*)0x7fff001ff009 = t360;
    *(uint64_t*)0x7fff001ff008 = v4527;

    // 0x141bfbd01: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t361;
    *(uint8_t*)0x7fff001fedc6 = t362;
    *(uint8_t*)0x7fff001fedc5 = t363;
    *(uint8_t*)0x7fff001fedc4 = t364;
    *(uint8_t*)0x7fff001fedc3 = t365;
    *(uint8_t*)0x7fff001fedc2 = t366;
    *(uint8_t*)0x7fff001fedc1 = t367;
    *(uint64_t*)0x7fff001fedc0 = v4780;

    // 0x141bfbdd2: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5018;

    // 0x141bfbe2c: cmp r10, rcx
    *(bytes<0>*)<sym> = t368;

    // 0x141bfbe36: movzx r8d, sil
    *(bytes<0>*)<sym> = t369;
    *(bytes<0>*)<sym> = t370;

    // 0x141bfbe5c: and r9d, r8d
    *(bytes<0>*)<sym> = t371;

    // 0x141bfbe5f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t372;
    *(uint8_t*)0x7fff001fee1e = t373;
    *(uint8_t*)0x7fff001fee1d = t374;
    *(uint8_t*)0x7fff001fee1c = t375;
    *(uint8_t*)0x7fff001fee1b = t376;
    *(uint8_t*)0x7fff001fee1a = t377;
    *(uint8_t*)0x7fff001fee19 = t378;
    *(uint64_t*)0x7fff001fee18 = v5188;

    // 0x141bfbe6d: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t379;
    *(uint8_t*)0x7fff001fedd6 = t380;
    *(uint8_t*)0x7fff001fedd5 = t381;
    *(uint8_t*)0x7fff001fedd4 = t382;
    *(uint8_t*)0x7fff001fedd3 = t383;
    *(uint8_t*)0x7fff001fedd2 = t384;
    *(uint8_t*)0x7fff001fedd1 = t385;
    *(uint64_t*)0x7fff001fedd0 = v5217;

    // 0x141bfbf5e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5495;

    // 0x141bfbfac: cmp r13, rax
    *(bytes<0>*)<sym> = 0xac2ce44057e65065;

    // 0x141bfc0c1: mov qword ptr [rcx], r14
    *(uint8_t*)0x7fff001fee47 = t386;
    *(uint8_t*)0x7fff001fee46 = t387;
    *(uint8_t*)0x7fff001fee45 = t388;
    *(uint8_t*)0x7fff001fee44 = t389;
    *(uint8_t*)0x7fff001fee43 = t390;
    *(uint8_t*)0x7fff001fee42 = t391;
    *(uint8_t*)0x7fff001fee41 = t392;
    *(uint64_t*)0x7fff001fee40 = v5744;

    // 0x141bfc0c4: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
    *(uint64_t*)0x7fff001fee48 = v5916;

    // 0x141bfc12a: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6067;

    // 0x141bfc138: mov qword ptr [rcx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t400;
    *(uint8_t*)0x7fff001fee96 = t401;
    *(uint8_t*)0x7fff001fee95 = t402;
    *(uint8_t*)0x7fff001fee94 = t403;
    *(uint8_t*)0x7fff001fee93 = t404;
    *(uint8_t*)0x7fff001fee92 = t405;
    *(uint8_t*)0x7fff001fee91 = t406;
    *(uint64_t*)0x7fff001fee90 = v6096;

    // 0x141bfc185: cmp edi, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfc18e: cmp rax, r8
    *(bytes<0>*)<sym> = v6166;

    // 0x141bfc1f9: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t407;
    *(uint8_t*)0x7fff001fef36 = t408;
    *(uint8_t*)0x7fff001fef35 = t409;
    *(uint8_t*)0x7fff001fef34 = t410;
    *(uint8_t*)0x7fff001fef33 = t411;
    *(uint8_t*)0x7fff001fef32 = t412;
    *(uint8_t*)0x7fff001fef31 = t413;
    *(uint64_t*)0x7fff001fef30 = v6366;

    // 0x141bfc250: mov qword ptr [rcx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t414;
    *(uint8_t*)0x7fff001fef3e = t415;
    *(uint8_t*)0x7fff001fef3d = t416;
    *(uint8_t*)0x7fff001fef3c = t417;
    *(uint8_t*)0x7fff001fef3b = t418;
    *(uint8_t*)0x7fff001fef3a = t419;
    *(uint8_t*)0x7fff001fef39 = t420;
    *(uint64_t*)0x7fff001fef38 = v6458;

    // 0x141bfc2b0: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t421;
    *(uint8_t*)0x7fff001fef46 = t422;
    *(uint8_t*)0x7fff001fef45 = t423;
    *(uint8_t*)0x7fff001fef44 = t424;
    *(uint8_t*)0x7fff001fef43 = t425;
    *(uint8_t*)0x7fff001fef42 = t426;
    *(uint8_t*)0x7fff001fef41 = t427;
    *(uint64_t*)0x7fff001fef40 = v6585;

    // 0x141bfc2da: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t428;
    *(uint8_t*)0x7fff001fefde = t429;
    *(uint8_t*)0x7fff001fefdd = t430;
    *(uint8_t*)0x7fff001fefdc = t431;
    *(uint8_t*)0x7fff001fefdb = t432;
    *(uint8_t*)0x7fff001fefda = t433;
    *(uint8_t*)0x7fff001fefd9 = t434;
    *(uint64_t*)0x7fff001fefd8 = v6628;

    // 0x1403bd075: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x1403bd07a;

    // 0x1403bd082: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xd0;
    *(uint64_t*)0x7fff001feff8 = 0x1403bd086;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;
```
