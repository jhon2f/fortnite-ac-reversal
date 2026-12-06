# Devirtualized pseudocode — chain driver_14042d87e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042d87e` |
| seed | `0x3925fa790e235d57` |
| insns_emulated | `3457` |
| expected_insns | `758` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c53` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 794 |
| raw mem_writes | 6194 |
| stmts after lifting | 1910 |
| constant-only writes before fold | 916 |
| constant-only writes after fold  | 916 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 461 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c55
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3062)
    t2 = zext<?>(v3723)
    t3 = zext<?>(v3732)
    t4 = zext<?>(v3745)
    t5 = zext<?>(v3754)
    t6 = zext<?>(v3763)
    t7 = (v4022 ^ v4020)
    t8 = (v4024 * v4020)
    t9 = (v4035 >> 0x3c)
   t10 = (v4044 >> 0x20)
   t11 = (v4046 >> (zext<64>(extract<7:0>(v4037)) & 0x3f))
   t12 = (v4053 ^ v4031)
   t13 = (v4073 * v4020)
   t14 = (v4086 ^ v4084)
   t15 = (v4088 * v4084)
   t16 = (v4099 >> 0x3c)
   t17 = (v4108 >> 0x20)
   t18 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
   t19 = (v4117 ^ v4095)
   t20 = (v4124 * v4084)
   t21 = (v4080 ^ v4131)
   t22 = (v4144 ^ v4142)
   t23 = (v4146 * v4142)
   t24 = (v4157 >> 0x3c)
   t25 = (v4166 >> 0x20)
   t26 = (v4168 >> (zext<64>(extract<7:0>(v4159)) & 0x3f))
   t27 = (v4182 + v4135)
   t28 = (v4175 ^ v4153)
   t29 = (v4192 * v4142)
   t30 = (v4199 ^ v4131)
   t31 = (v4212 ^ v4210)
   t32 = (v4214 * v4210)
   t33 = (v4225 >> 0x3c)
   t34 = (v4234 >> 0x20)
   t35 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t36 = (v4250 ^ v4203)
   t37 = (v4243 ^ v4221)
   t38 = (v4272 * v4210)
   t39 = (v4279 ^ v4131)
   t40 = (v4290 ^ v4283)
   t41 = (v4292 | v4259)
   t42 = concat(0x0, ((v4322 == 1) ? 0x1 : 0x0))
   t43 = (v4328 ^ v4326)
   t44 = (v4330 * v4326)
   t45 = (v4341 >> 0x3c)
   t46 = (v4350 >> 0x20)
   t47 = (v4352 >> (zext<64>(extract<7:0>(v4343)) & 0x3f))
   t48 = (v4359 ^ v4337)
   t49 = (v4366 * v4326)
   t50 = (v4373 ^ v4131)
   t51 = (v4384 ^ v4377)
   t52 = concat(0x0, ((v4391 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4408)
   t54 = (v4431 ^ v4429)
   t55 = (v4433 * v4429)
   t56 = (v4444 >> 0x3c)
   t57 = (v4453 >> 0x20)
   t58 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t59 = (v4462 ^ v4440)
   t60 = (v4478 ^ v4476)
   t61 = (v4480 * v4476)
   t62 = (v4491 >> 0x3c)
   t63 = (v4500 >> 0x20)
   t64 = (v4502 >> (zext<64>(extract<7:0>(v4493)) & 0x3f))
   t65 = (v4469 * v4429)
   t66 = (v4509 ^ v4487)
   t67 = (v4520 * v4476)
   t68 = (v4516 ^ v4527)
   t69 = (v4540 ^ v4538)
   t70 = (v4542 * v4538)
   t71 = (v4553 >> 0x3c)
   t72 = (v4562 >> 0x20)
   t73 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t74 = (v4578 ^ v4531)
   t75 = (v4571 ^ v4549)
   t76 = (v4600 * v4538)
   t77 = (v4607 ^ v4527)
   t78 = (v4618 ^ v4611)
   t79 = (v4642 ^ v4640)
   t80 = (v4644 * v4640)
   t81 = (v4655 >> 0x3c)
   t82 = (v4664 >> 0x20)
   t83 = (v4666 >> (zext<64>(extract<7:0>(v4657)) & 0x3f))
   t84 = (v4673 ^ v4651)
   t85 = (v4680 * v4640)
   t86 = (v4687 ^ v4527)
   t87 = (v4698 ^ v4691)
   t88 = (v4184 * v4416)
   t89 = (v4731 - v4707)
   t90 = (v4745 | v4587)
   t91 = (v4747 | v4700)
   t92 = concat(0x0, ((v4759 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4765)
   t94 = (v4788 ^ v4786)
   t95 = (v4790 * v4786)
   t96 = (v4801 >> 0x3c)
   t97 = (v4810 >> 0x20)
   t98 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
   t99 = (v4819 ^ v4797)
  t100 = (v4826 * v4786)
  t101 = (v4833 ^ v4527)
  t102 = (v4741 + v4707)
  t103 = (v4852 - v4844)
  t104 = (v4862 + v4854)
  t105 = (v4864 * v4773)
  t106 = (v4876 - v4844)
  t107 = (v4878 - v4872)
  t108 = (v4896 ^ v4894)
  t109 = (v4898 * v4894)
  t110 = (v4909 >> 0x3c)
  t111 = (v4918 >> 0x20)
  t112 = (v4920 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
  t113 = (v4936 ^ v4934)
  t114 = (v4938 * v4934)
  t115 = (v4949 >> 0x3c)
  t116 = (v4958 >> 0x20)
  t117 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
  t118 = (v4927 ^ v4905)
  t119 = (v4974 * v4894)
  t120 = (v4967 ^ v4945)
  t121 = (v4985 * v4934)
  t122 = (v4992 ^ v4981)
  t123 = (v5003 ^ v4996)
  t124 = (v5014 ^ v5012)
  t125 = (v5016 * v5012)
  t126 = (v5027 >> 0x3c)
  t127 = (v5036 >> 0x20)
  t128 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
  t129 = (v5045 ^ v5023)
  t130 = (v5052 * v5012)
  t131 = (v5059 ^ v4981)
  t132 = (v5070 ^ v5063)
  t133 = (v5081 ^ v5079)
  t134 = (v5083 * v5079)
  t135 = (v5094 >> 0x3c)
  t136 = (v5103 >> 0x20)
  t137 = (v5105 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
  t138 = (v5072 | v5005)
  t139 = (v5112 ^ v5090)
  t140 = (v5126 * v5079)
  t141 = (v5133 ^ v4981)
  t142 = (v5144 ^ v5137)
  t143 = (v5146 | v5119)
  t144 = concat(0x0, ((v5195 == 1) ? 0x1 : 0x0))
  t145 = (v2829 ^ v5201)
  t146 = (v5203 * v5201)
  t147 = (v5214 >> 0x3c)
  t148 = (v5223 >> 0x20)
  t149 = (v5225 >> (zext<64>(extract<7:0>(v5216)) & 0x3f))
  t150 = (v5232 ^ v5210)
  t151 = (v5246 * v5201)
  t152 = (v5253 ^ v4981)
  t153 = (v5264 - v4844)
  t154 = (v5266 - v4872)
  t155 = (v5290 + v5282)
  t156 = (v4844 + v2790)
  t157 = (v5300 + v4872)
  t158 = (v5324 + v5316)
  t159 = (v4700 | v4620)
  t160 = -(v5377)
  t161 = (v5370 | v4580)
  t162 = concat(0x0, ((v5416 == 0) ? 0x1 : 0x0))
  t163 = (v5420 | v4252)
  t164 = (v5422 | v4292)
  t165 = concat(0x0, ((v5452 == 0) ? 0x1 : 0x0))
  t166 = zext<?>(v5458)
  t167 = zext<?>(v5467)
  t168 = zext<?>(v5470)
  t169 = (v5478 * v5381)
  t170 = (v5485 + v5377)
  t171 = (v5530 - v5528)
  t172 = (v5532 - v5521)
  t173 = (v5548 + v5540)
  t174 = (v5558 * v5560)
  t175 = (v5521 + v5562)
  t176 = (v5568 - v5575)
  t177 = (v5585 + v5577)
  t178 = (v5562 + v5595)
  t179 = (v5550 - v5599)
  t180 = (v5607 * v5615)
  t181 = (v5623 - v5575)
  t182 = (v5630 - v5595)
  t183 = (v5638 - v5617)
  t184 = (v5654 + v5646)
  t185 = (v5666 - v5575)
  t186 = (v5670 - v5595)
  t187 = (v5678 - v5617)
  t188 = (v5706 + v5698)
  t189 = (v5716 + v5599)
  t190 = (v5724 + v5617)
  t191 = (v5748 + v5740)
  t192 = (v5790 - v5783)
  t193 = (v5800 + v5792)
  t194 = (v5810 * v5560)
  t195 = (v5783 + v5814)
  t196 = (v5820 - v5827)
  t197 = (v5843 + v5835)
  t198 = (v5802 - v5814)
  t199 = (v5853 - v5863)
  t200 = (v5867 * v5615)
  t201 = (v5881 - v5827)
  t202 = (v5888 - v5863)
  t203 = (v5896 - v5875)
  t204 = (v5912 + v5904)
  t205 = (v5863 + v5827)
  t206 = (v5922 + v5875)
  t207 = (v5938 + v5930)
  t208 = (v5995 * v5812)
  t209 = (v6003 - v5997)
  t210 = (v6019 - v5997)
  t211 = (v5997 + v6013)
  t212 = (v6021 - v6013)
  t213 = (v5987 - v6029)
  t214 = (v6053 * v5615)
  t215 = (v6037 - v6055)
  t216 = (v6045 - v6055)
  t217 = (v6029 + v6077)
  t218 = (v6079 + v6055)
  t219 = (v6149 - v6142)
  t220 = (v6159 + v6151)
  t221 = (v6198 * v6161)
  t222 = (v6211 + v6205)
  t223 = (v6238 * v6240)
  t224 = (v6269 - v5975)
  t225 = (v6271 + v6279)
  t226 = (v6289 * v6291)
  t227 = (v6297 - v6293)
  t228 = (v6281 - v6293)
  t229 = (v6313 - v6309)
  t230 = (v6321 * v6187)
  t231 = (v6333 - v6293)
  t232 = (v6335 - v6309)
  t233 = (v6343 - v6329)
  t234 = (v6293 + v6077)
  t235 = (v6363 + v6309)
  t236 = (v6371 + v6329)
  t237 = (v5257 - v4837)
  t238 = (v6414 + v6406)
  t239 = (v4837 + v2790)
  t240 = (v6432 + v6424)
  t241 = (v6465 * v6291)
  t242 = (v6471 * v6291)
  t243 = (v6477 + v6473)
  t244 = (v6473 - v6487)
  t245 = (v6499 + v6491)
  t246 = (v6501 * v6187)
  t247 = (v6491 - v6509)
  t248 = (v6521 + v6513)
  t249 = (v6543 + v6535)
  t250 = (v6467 + v2893)
  t251 = (v6557 + v6487)
  t252 = (v6565 + v6509)
  t253 = (v6597 + v6589)
  t254 = (v6599 + v5349)
  t255 = (v6850 * v6848)
  t256 = (v6856 >> 0x20)
  t257 = (v6865 >> 0x3c)
  t258 = (v6858 >> (zext<64>(extract<7:0>(v6867)) & 0x3f))
  t259 = (v6874 ^ v6852)
  t260 = (v6881 * v6848)
  t261 = (v6888 ^ v6842)
  t262 = (v6899 * v6892)
  t263 = (v6905 ^ v6901)
  t264 = (v6907 * v6840)
  t265 = (v6918 * v6892)
  t266 = -(v6920)
  t267 = (v6936 * v6892)
  t268 = -(v6938)
  t269 = (v6954 * v6892)
  t270 = (v6960 ^ v6842)
  t271 = (v6962 ^ v6956)
  t272 = (v6844 * v6892)
  t273 = (v6996 - v6992)
  t274 = extract<63:56>(v2048)
  t275 = extract<55:48>(v2048)
  t276 = extract<47:40>(v2048)
  t277 = extract<39:32>(v2048)
  t278 = extract<31:24>(v2048)
  t279 = extract<23:16>(v2048)
  t280 = extract<15:8>(v2048)
  t281 = extract<63:56>(v2050)
  t282 = extract<55:48>(v2050)
  t283 = extract<47:40>(v2050)
  t284 = extract<39:32>(v2050)
  t285 = extract<31:24>(v2050)
  t286 = extract<23:16>(v2050)
  t287 = extract<15:8>(v2050)
  t288 = extract<63:56>(v2054)
  t289 = extract<55:48>(v2054)
  t290 = extract<47:40>(v2054)
  t291 = extract<39:32>(v2054)
  t292 = extract<31:24>(v2054)
  t293 = extract<23:16>(v2054)
  t294 = extract<15:8>(v2054)
  t295 = extract<63:56>(v2058)
  t296 = extract<55:48>(v2058)
  t297 = extract<47:40>(v2058)
  t298 = extract<39:32>(v2058)
  t299 = extract<31:24>(v2058)
  t300 = extract<23:16>(v2058)
  t301 = extract<15:8>(v2058)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2051)
  t310 = extract<55:48>(v2051)
  t311 = extract<47:40>(v2051)
  t312 = extract<39:32>(v2051)
  t313 = extract<31:24>(v2051)
  t314 = extract<23:16>(v2051)
  t315 = extract<15:8>(v2051)
  t316 = extract<63:56>(v2053)
  t317 = extract<55:48>(v2053)
  t318 = extract<47:40>(v2053)
  t319 = extract<39:32>(v2053)
  t320 = extract<31:24>(v2053)
  t321 = extract<23:16>(v2053)
  t322 = extract<15:8>(v2053)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2057)
  t331 = extract<55:48>(v2057)
  t332 = extract<47:40>(v2057)
  t333 = extract<39:32>(v2057)
  t334 = extract<31:24>(v2057)
  t335 = extract<23:16>(v2057)
  t336 = extract<15:8>(v2057)
  t337 = extract<63:56>(v2403)
  t338 = extract<55:48>(v2403)
  t339 = extract<47:40>(v2403)
  t340 = extract<39:32>(v2403)
  t341 = extract<31:24>(v2403)
  t342 = extract<23:16>(v2403)
  t343 = extract<15:8>(v2403)
  t344 = extract<63:56>(v2059)
  t345 = extract<55:48>(v2059)
  t346 = extract<47:40>(v2059)
  t347 = extract<39:32>(v2059)
  t348 = extract<31:24>(v2059)
  t349 = extract<23:16>(v2059)
  t350 = extract<15:8>(v2059)
  t351 = extract<63:56>(v2049)
  t352 = extract<55:48>(v2049)
  t353 = extract<47:40>(v2049)
  t354 = extract<39:32>(v2049)
  t355 = extract<31:24>(v2049)
  t356 = extract<23:16>(v2049)
  t357 = extract<15:8>(v2049)
  t358 = extract<63:56>(v2803)
  t359 = extract<55:48>(v2803)
  t360 = extract<47:40>(v2803)
  t361 = extract<39:32>(v2803)
  t362 = extract<31:24>(v2803)
  t363 = extract<23:16>(v2803)
  t364 = extract<15:8>(v2803)
  t365 = extract<63:56>(v2816)
  t366 = extract<55:48>(v2816)
  t367 = extract<47:40>(v2816)
  t368 = extract<39:32>(v2816)
  t369 = extract<31:24>(v2816)
  t370 = extract<23:16>(v2816)
  t371 = extract<15:8>(v2816)
  t372 = extract<63:56>(v2982)
  t373 = extract<55:48>(v2982)
  t374 = extract<47:40>(v2982)
  t375 = extract<39:32>(v2982)
  t376 = extract<31:24>(v2982)
  t377 = extract<23:16>(v2982)
  t378 = extract<15:8>(v2982)
  t379 = extract<63:56>(v3049)
  t380 = extract<55:48>(v3049)
  t381 = extract<47:40>(v3049)
  t382 = extract<39:32>(v3049)
  t383 = extract<31:24>(v3049)
  t384 = extract<23:16>(v3049)
  t385 = extract<15:8>(v3049)
  t386 = extract<31:0>(v2403)
  t387 = extract<63:56>(v3067)
  t388 = extract<55:48>(v3067)
  t389 = extract<47:40>(v3067)
  t390 = extract<39:32>(v3067)
  t391 = extract<31:24>(v3067)
  t392 = extract<23:16>(v3067)
  t393 = extract<15:8>(v3067)
  t394 = extract<63:56>(v3047)
  t395 = extract<55:48>(v3047)
  t396 = extract<47:40>(v3047)
  t397 = extract<39:32>(v3047)
  t398 = extract<31:24>(v3047)
  t399 = extract<23:16>(v3047)
  t400 = extract<15:8>(v3047)
  t401 = extract<63:56>(v3065)
  t402 = extract<55:48>(v3065)
  t403 = extract<47:40>(v3065)
  t404 = extract<39:32>(v3065)
  t405 = extract<31:24>(v3065)
  t406 = extract<23:16>(v3065)
  t407 = extract<15:8>(v3065)
  t408 = (0x630aae1d - extract<31:0>(v3065))
  t409 = (v3723 + 0x9cf9e5c3)
  t410 = (v3062 - extract<31:0>(v3065))
  t411 = (v3745 - v3732)
  t412 = (v3732 + extract<31:0>(v3065))
  t413 = extract<31:24>(v3763)
  t414 = extract<23:16>(v3763)
  t415 = extract<15:8>(v3763)
  t416 = extract<7:0>(v3763)
  t417 = extract<63:56>(v4252)
  t418 = extract<55:48>(v4252)
  t419 = extract<47:40>(v4252)
  t420 = extract<39:32>(v4252)
  t421 = extract<31:24>(v4252)
  t422 = extract<23:16>(v4252)
  t423 = extract<15:8>(v4252)
  t424 = extract<63:56>(v4292)
  t425 = extract<55:48>(v4292)
  t426 = extract<47:40>(v4292)
  t427 = extract<39:32>(v4292)
  t428 = extract<31:24>(v4292)
  t429 = extract<23:16>(v4292)
  t430 = extract<15:8>(v4292)
  t431 = extract<63:56>(v4386)
  t432 = extract<55:48>(v4386)
  t433 = extract<47:40>(v4386)
  t434 = extract<39:32>(v4386)
  t435 = extract<31:24>(v4386)
  t436 = extract<23:16>(v4386)
  t437 = extract<15:8>(v4386)
  t438 = (extract<31:0>(v4406) & extract<31:0>(v4324))
  t439 = extract<63:56>(v4409)
  t440 = extract<55:48>(v4409)
  t441 = extract<47:40>(v4409)
  t442 = extract<39:32>(v4409)
  t443 = extract<31:24>(v4408)
  t444 = extract<23:16>(v4408)
  t445 = extract<15:8>(v4408)
  t446 = extract<63:56>(v4580)
  t447 = extract<55:48>(v4580)
  t448 = extract<47:40>(v4580)
  t449 = extract<39:32>(v4580)
  t450 = extract<31:24>(v4580)
  t451 = extract<23:16>(v4580)
  t452 = extract<15:8>(v4580)
  t453 = extract<63:56>(v4620)
  t454 = extract<55:48>(v4620)
  t455 = extract<47:40>(v4620)
  t456 = extract<39:32>(v4620)
  t457 = extract<31:24>(v4620)
  t458 = extract<23:16>(v4620)
  t459 = extract<15:8>(v4620)
  t460 = (extract<31:0>(v4763) & 0x1)
  t461 = extract<63:56>(v4766)
  t462 = extract<55:48>(v4766)
  t463 = extract<47:40>(v4766)
  t464 = extract<39:32>(v4766)
  t465 = extract<31:24>(v4765)
  t466 = extract<23:16>(v4765)
  t467 = extract<15:8>(v4765)
  t468 = extract<63:56>(v5349)
  t469 = extract<55:48>(v5349)
  t470 = extract<47:40>(v5349)
  t471 = extract<39:32>(v5349)
  t472 = extract<31:24>(v5349)
  t473 = extract<23:16>(v5349)
  t474 = extract<15:8>(v5349)
  t475 = (extract<31:0>(v5454) | 0x1)
  t476 = ((v5416 == 0) ? 0x1 : 0x0)
  t477 = zext<?>(v5466)
  t478 = (v5467 & v5458)
  t479 = extract<63:56>(v5357)
  t480 = extract<55:48>(v5357)
  t481 = extract<47:40>(v5357)
  t482 = extract<39:32>(v5357)
  t483 = extract<31:24>(v5357)
  t484 = extract<23:16>(v5357)
  t485 = extract<15:8>(v5357)
  t486 = extract<63:56>(v5489)
  t487 = extract<55:48>(v5489)
  t488 = extract<47:40>(v5489)
  t489 = extract<39:32>(v5489)
  t490 = extract<31:24>(v5489)
  t491 = extract<23:16>(v5489)
  t492 = extract<15:8>(v5489)
  t493 = extract<63:56>(v5762)
  t494 = extract<55:48>(v5762)
  t495 = extract<47:40>(v5762)
  t496 = extract<39:32>(v5762)
  t497 = extract<31:24>(v5762)
  t498 = extract<23:16>(v5762)
  t499 = extract<15:8>(v5762)
  t500 = extract<63:56>(v5954)
  t501 = extract<55:48>(v5954)
  t502 = extract<47:40>(v5954)
  t503 = extract<39:32>(v5954)
  t504 = extract<31:24>(v5954)
  t505 = extract<23:16>(v5954)
  t506 = extract<15:8>(v5954)
  t507 = extract<63:56>(v6121)
  t508 = extract<55:48>(v6121)
  t509 = extract<47:40>(v6121)
  t510 = extract<39:32>(v6121)
  t511 = extract<31:24>(v6121)
  t512 = extract<23:16>(v6121)
  t513 = extract<15:8>(v6121)
  t514 = extract<63:56>(v6219)
  t515 = extract<55:48>(v6219)
  t516 = extract<47:40>(v6219)
  t517 = extract<39:32>(v6219)
  t518 = extract<31:24>(v6219)
  t519 = extract<23:16>(v6219)
  t520 = extract<15:8>(v6219)
  t521 = extract<63:56>(v6250)
  t522 = extract<55:48>(v6250)
  t523 = extract<47:40>(v6250)
  t524 = extract<39:32>(v6250)
  t525 = extract<31:24>(v6250)
  t526 = extract<23:16>(v6250)
  t527 = extract<15:8>(v6250)
  t528 = extract<63:56>(v6387)
  t529 = extract<55:48>(v6387)
  t530 = extract<47:40>(v6387)
  t531 = extract<39:32>(v6387)
  t532 = extract<31:24>(v6387)
  t533 = extract<23:16>(v6387)
  t534 = extract<15:8>(v6387)
  t535 = extract<63:56>(v6446)
  t536 = extract<55:48>(v6446)
  t537 = extract<47:40>(v6446)
  t538 = extract<39:32>(v6446)
  t539 = extract<31:24>(v6446)
  t540 = extract<23:16>(v6446)
  t541 = extract<15:8>(v6446)
  t542 = extract<63:56>(v6677)
  t543 = extract<55:48>(v6677)
  t544 = extract<47:40>(v6677)
  t545 = extract<39:32>(v6677)
  t546 = extract<31:24>(v6677)
  t547 = extract<23:16>(v6677)
  t548 = extract<15:8>(v6677)
  t549 = extract<63:56>(v6653)
  t550 = extract<55:48>(v6653)
  t551 = extract<47:40>(v6653)
  t552 = extract<39:32>(v6653)
  t553 = extract<31:24>(v6653)
  t554 = extract<23:16>(v6653)
  t555 = extract<15:8>(v6653)
  t556 = extract<63:56>(v6675)
  t557 = extract<55:48>(v6675)
  t558 = extract<47:40>(v6675)
  t559 = extract<39:32>(v6675)
  t560 = extract<31:24>(v6675)
  t561 = extract<23:16>(v6675)
  t562 = extract<15:8>(v6675)
  t563 = extract<63:56>(v6661)
  t564 = extract<55:48>(v6661)
  t565 = extract<47:40>(v6661)
  t566 = extract<39:32>(v6661)
  t567 = extract<31:24>(v6661)
  t568 = extract<23:16>(v6661)
  t569 = extract<15:8>(v6661)
  t570 = extract<63:56>(v6693)
  t571 = extract<55:48>(v6693)
  t572 = extract<47:40>(v6693)
  t573 = extract<39:32>(v6693)
  t574 = extract<31:24>(v6693)
  t575 = extract<23:16>(v6693)
  t576 = extract<15:8>(v6693)
  t577 = extract<63:56>(v6683)
  t578 = extract<55:48>(v6683)
  t579 = extract<47:40>(v6683)
  t580 = extract<39:32>(v6683)
  t581 = extract<31:24>(v6683)
  t582 = extract<23:16>(v6683)
  t583 = extract<15:8>(v6683)
  t584 = extract<63:56>(v6691)
  t585 = extract<55:48>(v6691)
  t586 = extract<47:40>(v6691)
  t587 = extract<39:32>(v6691)
  t588 = extract<31:24>(v6691)
  t589 = extract<23:16>(v6691)
  t590 = extract<15:8>(v6691)
  t591 = extract<63:56>(v6697)
  t592 = extract<55:48>(v6697)
  t593 = extract<47:40>(v6697)
  t594 = extract<39:32>(v6697)
  t595 = extract<31:24>(v6697)
  t596 = extract<23:16>(v6697)
  t597 = extract<15:8>(v6697)
  t598 = extract<7:0>(v6998)
  t599 = (0x2 * extract<7:0>(v6998))
  t600 = (0x3 * extract<7:0>(v6998))
  t601 = (0x4 * extract<7:0>(v6998))
  t602 = (0x5 * extract<7:0>(v6998))
  t603 = (0x6 * extract<7:0>(v6998))
  t604 = (0x7 * extract<7:0>(v6998))
  t605 = (0x8 * extract<7:0>(v6998))
  t606 = (0x9 * extract<7:0>(v6998))
  t607 = (0xa * extract<7:0>(v6998))
  t608 = (0xb * extract<7:0>(v6998))
  t609 = (0xc * extract<7:0>(v6998))
  t610 = (0xd * extract<7:0>(v6998))
  t611 = (0xe * extract<7:0>(v6998))
  t612 = (0xf * extract<7:0>(v6998))
  t613 = (0x10 * extract<7:0>(v6998))
  t614 = (0x11 * extract<7:0>(v6998))
  t615 = (0x12 * extract<7:0>(v6998))
  t616 = (0x13 * extract<7:0>(v6998))
  t617 = (0x14 * extract<7:0>(v6998))
  t618 = (0x15 * extract<7:0>(v6998))
  t619 = (0x16 * extract<7:0>(v6998))
  t620 = (0x17 * extract<7:0>(v6998))
  t621 = (0x18 * extract<7:0>(v6998))
  t622 = (0x19 * extract<7:0>(v6998))
  t623 = (0x1a * extract<7:0>(v6998))
  t624 = (0x1b * extract<7:0>(v6998))
  t625 = (0x1c * extract<7:0>(v6998))
  t626 = (0x1d * extract<7:0>(v6998))
  t627 = (0x1e * extract<7:0>(v6998))
  t628 = (0x1f * extract<7:0>(v6998))
  t629 = (0x20 * extract<7:0>(v6998))
  t630 = (0x21 * extract<7:0>(v6998))
  t631 = (0x22 * extract<7:0>(v6998))
  t632 = (0x23 * extract<7:0>(v6998))
  t633 = (0x24 * extract<7:0>(v6998))
  t634 = (0x25 * extract<7:0>(v6998))
  t635 = (0x26 * extract<7:0>(v6998))
  t636 = (0x27 * extract<7:0>(v6998))
  t637 = (0x28 * extract<7:0>(v6998))
  t638 = (0x29 * extract<7:0>(v6998))
  t639 = (0x2a * extract<7:0>(v6998))
  t640 = (0x2b * extract<7:0>(v6998))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417974e6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14202842e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142028437: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142028444: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142028451: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142028459: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142028461: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1420284a1: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1420284c6: imul rdi, rsi
    rdi = v2914;

    // 0x1420284de: mov rbp, r9
    rbp = v2943;

    // 0x142028501: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14202851c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142028530: add rdx, r9
    rdx = v3014;

    // 0x142028533: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14202853b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14202854b: mov ecx, dword ptr [r12 + 0x150]
    rcx = t1;

    // 0x142028553: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14202855b: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1420285a8: imul r10, rsi
    r10 = v3123;

    // 0x1420285d6: add rdx, r11
    rdx = v3178;

    // 0x142028611: imul r9, rsi
    r9 = v3239;

    // 0x14202863f: add rdx, r10
    rdx = v3294;

    // 0x14202865f: mov r10, r8
    r10 = v3316;

    // 0x142028677: mov r9, r8
    r9 = v3355;

    // 0x1420286a7: mov rdi, r9
    rdi = v3363;

    // 0x1420286aa: imul rdi, rsi
    rdi = v3414;

    // 0x1420286ae: mov r9, r8
    r9 = v3395;

    // 0x1420286d0: add rdi, r9
    rdi = v3430;

    // 0x14202870b: imul r10, rsi
    r10 = v3512;

    // 0x142028739: add rdx, r11
    rdx = v3567;

    // 0x142028774: imul r9, rsi
    r9 = v3628;

    // 0x1420287a2: add rdx, r10
    rdx = v3683;

    // 0x1420287b3: sub edi, ebx
    rdi = t2;

    // 0x1420287b5: add edi, 0x9cf9e5c3
    rdi = t3;

    // 0x1420287bb: imul edi, esi
    rdi = t3;

    // 0x1420287be: sub ecx, ebx
    rcx = t4;

    // 0x1420287c0: sub ecx, edi
    rcx = t5;

    // 0x1420287c2: add edi, ebx
    rdi = t6;

    // 0x1420287c7: add ecx, edi
    rcx = t6;

    // 0x142028800: imul rdi, rsi
    rdi = v3821;

    // 0x142028832: add rdx, r9
    rdx = v3876;

    // 0x14202885f: imul rdi, rsi
    rdi = v3935;

    // 0x14202889a: add r10, r9
    r10 = v4000;

    // 0x1420288a7: mov r9, r13
    r9 = v2829;

    // 0x1420288aa: xor r9, rax
    r9 = t7;

    // 0x1420288ad: imul r9, rax
    r9 = t8;

    // 0x1420288b1: mov rcx, r9
    rcx = v4031;

    // 0x1420288b4: shr rcx, 0x3c
    rcx = t9;

    // 0x1420288b8: mov rdi, r9
    rdi = v4031;

    // 0x1420288bb: shr rdi, 0x20
    rdi = t10;

    // 0x1420288bf: shr rdi, cl
    rdi = t11;

    // 0x1420288d0: xor rdi, r9
    rdi = t12;

    // 0x1420288d3: imul rdi, rax
    rdi = t13;

    // 0x1420288e1: mov r9, r13
    r9 = v2829;

    // 0x1420288e4: xor r9, rdx
    r9 = t14;

    // 0x1420288e7: imul r9, rdx
    r9 = t15;

    // 0x1420288eb: mov rcx, r9
    rcx = v4095;

    // 0x1420288ee: shr rcx, 0x3c
    rcx = t16;

    // 0x1420288f2: mov rax, r9
    rax = v4095;

    // 0x1420288f5: shr rax, 0x20
    rax = t17;

    // 0x1420288f9: shr rax, cl
    rax = t18;

    // 0x1420288fc: xor rax, r9
    rax = t19;

    // 0x1420288ff: imul rax, rdx
    rax = t20;

    // 0x142028903: xor rdi, rax
    rdi = t21;

    // 0x142028910: mov r11, r13
    r11 = v2829;

    // 0x142028913: xor r11, r10
    r11 = t22;

    // 0x142028916: imul r11, r10
    r11 = t23;

    // 0x14202891a: mov rcx, r11
    rcx = v4153;

    // 0x14202891d: shr rcx, 0x3c
    rcx = t24;

    // 0x142028921: mov rdx, r11
    rdx = v4153;

    // 0x142028924: shr rdx, 0x20
    rdx = t25;

    // 0x142028928: shr rdx, cl
    rdx = t26;

    // 0x142028935: add r9, rdi
    r9 = t27;

    // 0x142028938: xor rdx, r11
    rdx = t28;

    // 0x14202893b: imul rdx, r10
    rdx = t29;

    // 0x14202893f: xor rdx, rax
    rdx = t30;

    // 0x14202894c: mov r10, r13
    r10 = v2829;

    // 0x14202894f: xor r10, rdi
    r10 = t31;

    // 0x142028952: imul r10, rdi
    r10 = t32;

    // 0x142028956: mov rcx, r10
    rcx = v4221;

    // 0x142028959: shr rcx, 0x3c
    rcx = t33;

    // 0x14202895d: mov r11, r10
    r11 = v4221;

    // 0x142028960: shr r11, 0x20
    r11 = t34;

    // 0x142028964: shr r11, cl
    r11 = t35;

    // 0x142028971: xor rcx, rdx
    rcx = t36;

    // 0x142028974: mov r8, rcx
    r8 = v4252;

    // 0x14202897c: xor r11, r10
    r11 = t37;

    // 0x14202897f: imul r11, rdi
    r11 = t38;

    // 0x142028983: xor r11, rax
    r11 = t39;

    // 0x142028990: xor rcx, r11
    rcx = t40;

    // 0x14202899a: or rcx, r8
    rcx = t41;

    // 0x14202899d: sete dl
    rdx = t42;

    // 0x1420289aa: mov r10, r13
    r10 = v2829;

    // 0x1420289ad: xor r10, rdi
    r10 = t43;

    // 0x1420289b0: imul r10, rdi
    r10 = t44;

    // 0x1420289b4: mov rcx, r10
    rcx = v4337;

    // 0x1420289b7: shr rcx, 0x3c
    rcx = t45;

    // 0x1420289bb: mov r11, r10
    r11 = v4337;

    // 0x1420289be: shr r11, 0x20
    r11 = t46;

    // 0x1420289c2: shr r11, cl
    r11 = t47;

    // 0x1420289c5: xor r11, r10
    r11 = t48;

    // 0x1420289c8: imul r11, rdi
    r11 = t49;

    // 0x1420289cc: xor r11, rax
    r11 = t50;

    // 0x1420289d9: xor rax, r11
    rax = t51;

    // 0x1420289e6: sete al
    rax = t52;

    // 0x1420289e9: and eax, edx
    rax = t53;

    // 0x1420289eb: mov r8, rax
    r8 = v4409;

    // 0x1420289fd: mov rax, r13
    rax = v2829;

    // 0x142028a00: xor rax, rdi
    rax = t54;

    // 0x142028a03: imul rax, rdi
    rax = t55;

    // 0x142028a07: mov rcx, rax
    rcx = v4440;

    // 0x142028a0a: shr rcx, 0x3c
    rcx = t56;

    // 0x142028a0e: mov rdx, rax
    rdx = v4440;

    // 0x142028a11: shr rdx, 0x20
    rdx = t57;

    // 0x142028a15: shr rdx, cl
    rdx = t58;

    // 0x142028a18: xor rdx, rax
    rdx = t59;

    // 0x142028a25: mov r11, r13
    r11 = v2829;

    // 0x142028a28: xor r11, r10
    r11 = t60;

    // 0x142028a2b: imul r11, r10
    r11 = t61;

    // 0x142028a2f: mov rcx, r11
    rcx = v4487;

    // 0x142028a32: shr rcx, 0x3c
    rcx = t62;

    // 0x142028a36: mov rax, r11
    rax = v4487;

    // 0x142028a39: shr rax, 0x20
    rax = t63;

    // 0x142028a3d: shr rax, cl
    rax = t64;

    // 0x142028a40: imul rdx, rdi
    rdx = t65;

    // 0x142028a44: xor rax, r11
    rax = t66;

    // 0x142028a47: imul rax, r10
    rax = t67;

    // 0x142028a4b: xor rdx, rax
    rdx = t68;

    // 0x142028a58: mov r10, r13
    r10 = v2829;

    // 0x142028a5b: xor r10, rdi
    r10 = t69;

    // 0x142028a5e: imul r10, rdi
    r10 = t70;

    // 0x142028a62: mov rcx, r10
    rcx = v4549;

    // 0x142028a65: shr rcx, 0x3c
    rcx = t71;

    // 0x142028a69: mov r11, r10
    r11 = v4549;

    // 0x142028a6c: shr r11, 0x20
    r11 = t72;

    // 0x142028a70: shr r11, cl
    r11 = t73;

    // 0x142028a7d: xor rcx, rdx
    rcx = t74;

    // 0x142028a80: mov rbx, rcx
    rbx = v4580;

    // 0x142028a88: xor r11, r10
    r11 = t75;

    // 0x142028a8b: imul r11, rdi
    r11 = t76;

    // 0x142028a8f: xor r11, rax
    r11 = t77;

    // 0x142028a9c: xor rcx, r11
    rcx = t78;

    // 0x142028a9f: mov r14, rcx
    r14 = v4620;

    // 0x142028ab1: mov rdi, r13
    rdi = v2829;

    // 0x142028ab4: xor rdi, rdx
    rdi = t79;

    // 0x142028ab7: imul rdi, rdx
    rdi = t80;

    // 0x142028abb: mov rcx, rdi
    rcx = v4651;

    // 0x142028abe: shr rcx, 0x3c
    rcx = t81;

    // 0x142028ac2: mov r11, rdi
    r11 = v4651;

    // 0x142028ac5: shr r11, 0x20
    r11 = t82;

    // 0x142028ac9: shr r11, cl
    r11 = t83;

    // 0x142028acc: xor r11, rdi
    r11 = t84;

    // 0x142028acf: imul r11, rdx
    r11 = t85;

    // 0x142028ad3: xor r11, rax
    r11 = t86;

    // 0x142028ae0: xor r10, r11
    r10 = t87;

    // 0x142028ae3: imul r9, r8
    r9 = t88;

    // 0x142028afb: sub rdx, r9
    rdx = t89;

    // 0x142028afe: imul rdx, rcx
    rdx = v4733;

    // 0x142028b02: mov rcx, r14
    rcx = v4627;

    // 0x142028b05: or rcx, rbx
    rcx = t90;

    // 0x142028b08: or rcx, r10
    rcx = t91;

    // 0x142028b10: sete cl
    rcx = t92;

    // 0x142028b13: and ecx, esi
    rcx = t93;

    // 0x142028b15: mov r8, rcx
    r8 = v4766;

    // 0x142028b27: mov rdi, r13
    rdi = v2829;

    // 0x142028b2a: xor rdi, rsi
    rdi = t94;

    // 0x142028b2d: imul rdi, rsi
    rdi = t95;

    // 0x142028b31: mov rcx, rdi
    rcx = v4797;

    // 0x142028b34: shr rcx, 0x3c
    rcx = t96;

    // 0x142028b38: mov r11, rdi
    r11 = v4797;

    // 0x142028b3b: shr r11, 0x20
    r11 = t97;

    // 0x142028b3f: shr r11, cl
    r11 = t98;

    // 0x142028b42: xor r11, rdi
    r11 = t99;

    // 0x142028b45: imul r11, rsi
    r11 = t100;

    // 0x142028b49: xor r11, rax
    r11 = t101;

    // 0x142028b4c: add rdx, r9
    rdx = t102;

    // 0x142028b4f: mov rax, r11
    rax = v4837;

    // 0x142028b52: sub rax, rdx
    rax = t103;

    // 0x142028b5f: add rdi, rax
    rdi = t104;

    // 0x142028b62: imul rdi, r8
    rdi = t105;

    // 0x142028b70: sub r8, rdx
    r8 = t106;

    // 0x142028b73: sub r8, rdi
    r8 = t107;

    // 0x142028b80: mov r14, r13
    r14 = v2829;

    // 0x142028b83: xor r14, r9
    r14 = t108;

    // 0x142028b86: imul r14, r9
    r14 = t109;

    // 0x142028b8a: mov rcx, r14
    rcx = v4905;

    // 0x142028b8d: shr rcx, 0x3c
    rcx = t110;

    // 0x142028b91: mov rax, r14
    rax = v4905;

    // 0x142028b94: shr rax, 0x20
    rax = t111;

    // 0x142028b98: shr rax, cl
    rax = t112;

    // 0x142028ba5: mov rbp, r13
    rbp = v2829;

    // 0x142028ba8: xor rbp, rsi
    rbp = t113;

    // 0x142028bab: imul rbp, rsi
    rbp = t114;

    // 0x142028baf: mov rcx, rbp
    rcx = v4945;

    // 0x142028bb2: shr rcx, 0x3c
    rcx = t115;

    // 0x142028bb6: mov rbx, rbp
    rbx = v4945;

    // 0x142028bb9: shr rbx, 0x20
    rbx = t116;

    // 0x142028bbd: shr rbx, cl
    rbx = t117;

    // 0x142028bc0: xor rax, r14
    rax = t118;

    // 0x142028bc3: imul rax, r9
    rax = t119;

    // 0x142028bc7: xor rbx, rbp
    rbx = t120;

    // 0x142028bca: imul rbx, rsi
    rbx = t121;

    // 0x142028bce: xor rbx, rax
    rbx = t122;

    // 0x142028bdb: xor r14, rbx
    r14 = t123;

    // 0x142028be8: mov r9, r13
    r9 = v2829;

    // 0x142028beb: xor r9, rsi
    r9 = t124;

    // 0x142028bee: imul r9, rsi
    r9 = t125;

    // 0x142028bf2: mov rcx, r9
    rcx = v5023;

    // 0x142028bf5: shr rcx, 0x3c
    rcx = t126;

    // 0x142028bf9: mov rbx, r9
    rbx = v5023;

    // 0x142028bfc: shr rbx, 0x20
    rbx = t127;

    // 0x142028c00: shr rbx, cl
    rbx = t128;

    // 0x142028c03: xor rbx, r9
    rbx = t129;

    // 0x142028c06: imul rbx, rsi
    rbx = t130;

    // 0x142028c0a: xor rbx, rax
    rbx = t131;

    // 0x142028c17: xor r9, rbx
    r9 = t132;

    // 0x142028c24: mov rbx, r13
    rbx = v2829;

    // 0x142028c27: xor rbx, rsi
    rbx = t133;

    // 0x142028c2a: imul rbx, rsi
    rbx = t134;

    // 0x142028c2e: mov rcx, rbx
    rcx = v5090;

    // 0x142028c31: shr rcx, 0x3c
    rcx = t135;

    // 0x142028c35: mov rbp, rbx
    rbp = v5090;

    // 0x142028c38: shr rbp, 0x20
    rbp = t136;

    // 0x142028c3c: shr rbp, cl
    rbp = t137;

    // 0x142028c3f: or r9, r14
    r9 = t138;

    // 0x142028c42: xor rbp, rbx
    rbp = t139;

    // 0x142028c45: imul rbp, rsi
    rbp = t140;

    // 0x142028c49: xor rbp, rax
    rbp = t141;

    // 0x142028c56: xor rcx, rbp
    rcx = t142;

    // 0x142028c59: mov rbp, qword ptr [rsp]
    rbp = v2945;

    // 0x142028c69: mov rbx, rsi
    rbx = v5164;

    // 0x142028c73: or rcx, r9
    rcx = t143;

    // 0x142028c76: sete sil
    rsi = t144;

    // 0x142028c7a: mov r14, rsi
    r14 = v5197;

    // 0x142028c87: xor r13, rsi
    r13 = t145;

    // 0x142028c8a: imul r13, rsi
    r13 = t146;

    // 0x142028c8e: mov rcx, r13
    rcx = v5210;

    // 0x142028c91: shr rcx, 0x3c
    rcx = t147;

    // 0x142028c95: mov r9, r13
    r9 = v5210;

    // 0x142028c98: shr r9, 0x20
    r9 = t148;

    // 0x142028c9c: shr r9, cl
    r9 = t149;

    // 0x142028ca2: xor r9, r13
    r9 = t150;

    // 0x142028ca5: imul r9, rsi
    r9 = t151;

    // 0x142028ca9: xor r9, rax
    r9 = t152;

    // 0x142028cac: mov rax, r9
    rax = v5257;

    // 0x142028caf: sub rax, rdx
    rax = t153;

    // 0x142028cb2: sub rax, rdi
    rax = t154;

    // 0x142028cb5: sub rax, r8
    rax = v5274;

    // 0x142028cc2: add rsi, rax
    rsi = t155;

    // 0x142028cc5: add rdx, qword ptr [rsp + 0x38]
    rdx = t156;

    // 0x142028cca: add rdx, rdi
    rdx = t157;

    // 0x142028ccd: add rdx, r8
    rdx = v5308;

    // 0x142028cda: add rax, rdx
    rax = t158;

    // 0x142028ce5: add rax, rsi
    rax = v5326;

    // 0x142028ce8: mov rdi, rax
    rdi = v5349;

    // 0x142028cf0: or r10, qword ptr [rsp + 0x40]
    r10 = t159;

    // 0x142028cf5: mov rax, qword ptr [rsp + 0x88]
    rax = v2803;

    // 0x142028cfd: mov rcx, qword ptr [rsp + 8]
    rcx = v3082;

    // 0x142028d02: sub rcx, rax
    rcx = t160;

    // 0x142028d05: mov rdx, r14
    rdx = v5239;

    // 0x142028d08: or rdx, rbx
    rdx = v5170;

    // 0x142028d0b: mov r14, rdx
    r14 = v5391;

    // 0x142028d13: or r10, qword ptr [rsp + 0x48]
    r10 = t161;

    // 0x142028d18: setne dl
    rdx = t162;

    // 0x142028d1b: mov r8, qword ptr [rsp + 0x60]
    r8 = v4386;

    // 0x142028d20: or r8, qword ptr [rsp + 0x68]
    r8 = t163;

    // 0x142028d25: mov rsi, qword ptr [rsp + 0x30]
    rsi = v2861;

    // 0x142028d2c: or bl, dl
    rbx = t162;

    // 0x142028d30: or r8, qword ptr [rsp + 0x70]
    r8 = t164;

    // 0x142028d35: setne dl
    rdx = t165;

    // 0x142028d38: mov r13, qword ptr [rsp + 0x18]
    r13 = v4713;

    // 0x142028d3d: or edx, r13d
    rdx = t166;

    // 0x142028d40: movzx esi, bl
    rsi = t167;

    // 0x142028d43: and esi, edx
    rsi = t168;

    // 0x142028d45: or rsi, r14
    rsi = v5471;

    // 0x142028d48: imul rsi, rcx
    rsi = t169;

    // 0x142028d4c: add rsi, rax
    rsi = t170;

    // 0x142028d65: mov rbp, qword ptr [rsp + 0x28]
    rbp = v2893;

    // 0x142028d6a: mov rax, qword ptr [rsp + 0xa8]
    rax = v2816;

    // 0x142028d72: sub rax, rbp
    rax = t171;

    // 0x142028d75: sub rax, rdx
    rax = t172;

    // 0x142028d82: add rsi, rax
    rsi = t173;

    // 0x142028d85: mov rdi, rsi
    rdi = v5550;

    // 0x142028d88: mov rcx, qword ptr [rsp + 0x20]
    rcx = v4409;

    // 0x142028d8d: imul rdi, rcx
    rdi = t174;

    // 0x142028d9e: lea r10, [rdx + rdi]
    r10 = t175;

    // 0x142028da2: sub r8, r10
    r8 = t176;

    // 0x142028daf: add rbx, r8
    rbx = t177;

    // 0x142028db2: imul rbx, r13
    rbx = v5587;

    // 0x142028db6: add rdi, rbx
    rdi = t178;

    // 0x142028db9: sub rsi, rdi
    rsi = t179;

    // 0x142028dbc: mov r14, qword ptr [rsp + 0x50]
    r14 = v4766;

    // 0x142028dc1: imul rsi, r14
    rsi = t180;

    // 0x142028dd2: sub r8, r10
    r8 = t181;

    // 0x142028dd5: sub r8, rbx
    r8 = t182;

    // 0x142028dd8: sub r8, rsi
    r8 = t183;

    // 0x142028de5: add r13, r8
    r13 = t184;

    // 0x142028df6: sub r8, r10
    r8 = t185;

    // 0x142028df9: sub r8, rbx
    r8 = t186;

    // 0x142028e02: sub r8, rsi
    r8 = t187;

    // 0x142028e05: sub r8, r13
    r8 = v5690;

    // 0x142028e12: add r10, r8
    r10 = t188;

    // 0x142028e18: add rdx, rdi
    rdx = t189;

    // 0x142028e1b: add rdx, rsi
    rdx = t190;

    // 0x142028e1e: add rdx, r13
    rdx = v5732;

    // 0x142028e2b: add rsi, rdx
    rsi = t191;

    // 0x142028e33: add rsi, r10
    rsi = v5750;

    // 0x142028e48: mov rax, qword ptr [rsp + 0xb0]
    rax = v2982;

    // 0x142028e50: sub rax, rdx
    rax = t192;

    // 0x142028e5d: add rsi, rax
    rsi = t193;

    // 0x142028e60: mov r8, rsi
    r8 = v5802;

    // 0x142028e63: mov rbx, rcx
    rbx = v5560;

    // 0x142028e66: imul r8, rcx
    r8 = t194;

    // 0x142028e77: add rdx, r8
    rdx = t195;

    // 0x142028e7a: sub r10, rdx
    r10 = t196;

    // 0x142028e87: add rdi, r10
    rdi = t197;

    // 0x142028e8a: sub rsi, r8
    rsi = t198;

    // 0x142028e8d: mov r13, qword ptr [rsp + 0x18]
    r13 = v4713;

    // 0x142028e92: imul rdi, r13
    rdi = v5845;

    // 0x142028e96: sub rsi, rdi
    rsi = t199;

    // 0x142028e99: imul rsi, r14
    rsi = t200;

    // 0x142028eaa: sub r8, rdx
    r8 = t201;

    // 0x142028ead: sub r8, rdi
    r8 = t202;

    // 0x142028eb0: sub r8, rsi
    r8 = t203;

    // 0x142028ebd: add r10, r8
    r10 = t204;

    // 0x142028ec0: add rdi, rdx
    rdi = t205;

    // 0x142028ec3: add rdi, rsi
    rdi = t206;

    // 0x142028ed0: add rdx, rdi
    rdx = t207;

    // 0x142028ed3: mov rcx, qword ptr [rsp + 8]
    rcx = v5391;

    // 0x142028edc: add rdx, r10
    rdx = v5940;

    // 0x142028ee7: mov r10, qword ptr [rsp + 0xb8]
    r10 = v3022;

    // 0x142028eef: mov rdx, qword ptr [rsp + 0x80]
    rdx = v3316;

    // 0x142028f07: mov rsi, r10
    rsi = v5987;

    // 0x142028f0a: imul rsi, rbx
    rsi = t208;

    // 0x142028f0e: mov rbx, qword ptr [rsp + 0x90]
    rbx = v3355;

    // 0x142028f16: mov rdi, rbx
    rdi = v6001;

    // 0x142028f19: sub rdi, rsi
    rdi = t209;

    // 0x142028f1c: imul rdi, r13
    rdi = v6005;

    // 0x142028f20: mov rbp, qword ptr [rsp + 0x98]
    rbp = v3395;

    // 0x142028f28: mov r8, rbp
    r8 = v6017;

    // 0x142028f2b: sub r8, rsi
    r8 = t210;

    // 0x142028f2e: add rsi, rdi
    rsi = t211;

    // 0x142028f31: sub r8, rdi
    r8 = t212;

    // 0x142028f34: sub r10, rsi
    r10 = t213;

    // 0x142028f37: mov rdi, r10
    rdi = v6045;

    // 0x142028f3a: imul rdi, r14
    rdi = t214;

    // 0x142028f3e: mov rax, r14
    rax = v5615;

    // 0x142028f41: sub r8, rdi
    r8 = t215;

    // 0x142028f44: sub r10, rdi
    r10 = t216;

    // 0x142028f47: mov r13, qword ptr [rsp + 0xa0]
    r13 = v3436;

    // 0x142028f4f: add rsi, r13
    rsi = t217;

    // 0x142028f52: add rsi, rdi
    rsi = t218;

    // 0x142028f5b: sub r10, r8
    r10 = v6069;

    // 0x142028f5e: add rsi, r8
    rsi = v6087;

    // 0x142028f61: mov r14, qword ptr [rsp]
    r14 = v5239;

    // 0x142028f69: add rsi, r10
    rsi = v6107;

    // 0x142028f81: mov r8, qword ptr [rsp + 0xc0]
    r8 = v3049;

    // 0x142028f89: sub r8, rsi
    r8 = t219;

    // 0x142028f96: add rdi, r8
    rdi = t220;

    // 0x142028fa4: or r8, qword ptr [rsp + 0x30]
    r8 = v2861;

    // 0x142028fa9: mov r10, rax
    r10 = v6059;

    // 0x142028fac: or r8, rax
    r8 = v6059;

    // 0x142028faf: mov rax, rcx
    rax = v5948;

    // 0x142028fb2: or r8, rcx
    r8 = v6189;

    // 0x142028fb5: imul r8, rdi
    r8 = t221;

    // 0x142028fc6: add rdi, r8
    rdi = t222;

    // 0x142028fdb: mov rdi, qword ptr [rsp + 0x78]
    rdi = v3065;

    // 0x142028fe0: imul rsi, rdi
    rsi = t223;

    // 0x142028fe8: add rsi, rdi
    rsi = v6240;

    // 0x142028ff3: mov rsi, qword ptr [rsp + 0xc8]
    rsi = v3067;

    // 0x142028ffb: sub rsi, rdx
    rsi = t224;

    // 0x142029008: add rsi, rcx
    rsi = t225;

    // 0x14202900b: mov rdx, rsi
    rdx = v6281;

    // 0x14202900e: mov rcx, qword ptr [rsp + 0x20]
    rcx = v4409;

    // 0x142029013: imul rdx, rcx
    rdx = t226;

    // 0x142029017: mov rdi, rbx
    rdi = v6001;

    // 0x14202901a: sub rdi, rdx
    rdi = t227;

    // 0x14202901d: mov rbx, qword ptr [rsp + 0x18]
    rbx = v4713;

    // 0x142029022: imul rdi, rbx
    rdi = v6299;

    // 0x142029026: sub rsi, rdx
    rsi = t228;

    // 0x142029029: sub rsi, rdi
    rsi = t229;

    // 0x14202902c: imul rsi, r10
    rsi = t230;

    // 0x142029030: mov r8, rbp
    r8 = v6017;

    // 0x142029033: sub r8, rdx
    r8 = t231;

    // 0x142029036: sub r8, rdi
    r8 = t232;

    // 0x142029039: sub r8, rsi
    r8 = t233;

    // 0x142029040: add rdx, r13
    rdx = t234;

    // 0x142029043: add rdx, rdi
    rdx = t235;

    // 0x142029046: add rdx, rsi
    rdx = t236;

    // 0x142029049: add rdx, r8
    rdx = v6379;

    // 0x142029054: sub r9, r11
    r9 = t237;

    // 0x142029061: add rax, r9
    rax = t238;

    // 0x142029064: add r11, qword ptr [rsp + 0x38]
    r11 = t239;

    // 0x142029073: add rdx, r11
    rdx = t240;

    // 0x14202907a: add rdx, rax
    rdx = v6434;

    // 0x14202908f: imul rax, rcx
    rax = t241;

    // 0x14202909d: imul rdx, rcx
    rdx = t242;

    // 0x1420290ab: add rsi, rdx
    rsi = t243;

    // 0x1420290ae: imul rsi, rbx
    rsi = v6479;

    // 0x1420290b2: sub rdx, rsi
    rdx = t244;

    // 0x1420290bf: add rdi, rdx
    rdi = t245;

    // 0x1420290c2: imul rdi, r10
    rdi = t246;

    // 0x1420290c6: sub rdx, rdi
    rdx = t247;

    // 0x1420290d3: add r8, rdx
    r8 = t248;

    // 0x1420290dc: sub rdx, r8
    rdx = v6513;

    // 0x1420290e9: add r9, rdx
    r9 = t249;

    // 0x1420290f0: add rax, qword ptr [rsp + 0x28]
    rax = t250;

    // 0x1420290f5: add rax, rsi
    rax = t251;

    // 0x1420290f8: add rax, rdi
    rax = t252;

    // 0x1420290fb: add rax, r8
    rax = v6573;

    // 0x1420290fe: add rax, r9
    rax = v6581;

    // 0x14202910b: add rdx, rax
    rdx = t253;

    // 0x14202910e: add rdx, qword ptr [rsp + 0x58]
    rdx = t254;

    // 0x14202911a: pop rbp
    rbp = v2057;

    // 0x140423616: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5489;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5762;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v5954;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6121;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6219;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6250;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6387;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v6671;

    // 0x1401c07ec: mov rsi, r8
    rsi = v6647;

    // 0x1401c07f4: mov r15, rcx
    r15 = v6641;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t6;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3047;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v6842;

    // 0x1401c0827: imul r8, rdx
    r8 = t255;

    // 0x1401c082b: mov r13, r8
    r13 = v6852;

    // 0x1401c082e: shr r13, 0x20
    r13 = t256;

    // 0x1401c0832: mov rcx, r8
    rcx = v6852;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t257;

    // 0x1401c0839: shr r13, cl
    r13 = t258;

    // 0x1401c083c: xor r13, r8
    r13 = t259;

    // 0x1401c083f: imul r13, rdx
    r13 = t260;

    // 0x1401c0843: xor r13, rbx
    r13 = t261;

    // 0x1401c0850: imul rcx, r13
    rcx = t262;

    // 0x1401c085e: xor r14, rcx
    r14 = t263;

    // 0x1401c0861: imul r14, rax
    r14 = t264;

    // 0x1401c086f: imul rax, r13
    rax = t265;

    // 0x1401c087a: neg rax
    rax = t266;

    // 0x1401c088b: imul rax, r13
    rax = t267;

    // 0x1401c0896: neg rax
    rax = t268;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t269;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t270;

    // 0x1401c08b8: xor rbp, rax
    rbp = t271;

    // 0x1401c08bb: mov r9, rcx
    r9 = v6934;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t272;

    // 0x1401c08d0: sub rax, r12
    rax = t273;

    // 0x1401c08d3: mov r8, rbp
    r8 = v6969;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t274;
    *(uint8_t*)0x7fff001fee4e = t275;
    *(uint8_t*)0x7fff001fee4d = t276;
    *(uint8_t*)0x7fff001fee4c = t277;
    *(uint8_t*)0x7fff001fee4b = t278;
    *(uint8_t*)0x7fff001fee4a = t279;
    *(uint8_t*)0x7fff001fee49 = t280;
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
    *(uint8_t*)0x7fff001fee77 = t281;
    *(uint8_t*)0x7fff001fee76 = t282;
    *(uint8_t*)0x7fff001fee75 = t283;
    *(uint8_t*)0x7fff001fee74 = t284;
    *(uint8_t*)0x7fff001fee73 = t285;
    *(uint8_t*)0x7fff001fee72 = t286;
    *(uint8_t*)0x7fff001fee71 = t287;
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
    *(uint8_t*)0x7fff001fee97 = t288;
    *(uint8_t*)0x7fff001fee96 = t289;
    *(uint8_t*)0x7fff001fee95 = t290;
    *(uint8_t*)0x7fff001fee94 = t291;
    *(uint8_t*)0x7fff001fee93 = t292;
    *(uint8_t*)0x7fff001fee92 = t293;
    *(uint8_t*)0x7fff001fee91 = t294;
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
    *(uint8_t*)0x7fff001feecf = t295;
    *(uint8_t*)0x7fff001feece = t296;
    *(uint8_t*)0x7fff001feecd = t297;
    *(uint8_t*)0x7fff001feecc = t298;
    *(uint8_t*)0x7fff001feecb = t299;
    *(uint8_t*)0x7fff001feeca = t300;
    *(uint8_t*)0x7fff001feec9 = t301;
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
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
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
    *(uint8_t*)0x7fff001fef2f = t309;
    *(uint8_t*)0x7fff001fef2e = t310;
    *(uint8_t*)0x7fff001fef2d = t311;
    *(uint8_t*)0x7fff001fef2c = t312;
    *(uint8_t*)0x7fff001fef2b = t313;
    *(uint8_t*)0x7fff001fef2a = t314;
    *(uint8_t*)0x7fff001fef29 = t315;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t316;
    *(uint8_t*)0x7fff001fef3e = t317;
    *(uint8_t*)0x7fff001fef3d = t318;
    *(uint8_t*)0x7fff001fef3c = t319;
    *(uint8_t*)0x7fff001fef3b = t320;
    *(uint8_t*)0x7fff001fef3a = t321;
    *(uint8_t*)0x7fff001fef39 = t322;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t323;
    *(uint8_t*)0x7fff001fef46 = t324;
    *(uint8_t*)0x7fff001fef45 = t325;
    *(uint8_t*)0x7fff001fef44 = t326;
    *(uint8_t*)0x7fff001fef43 = t327;
    *(uint8_t*)0x7fff001fef42 = t328;
    *(uint8_t*)0x7fff001fef41 = t329;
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
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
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
    *(uint8_t*)0x7fff001fef97 = t337;
    *(uint8_t*)0x7fff001fef96 = t338;
    *(uint8_t*)0x7fff001fef95 = t339;
    *(uint8_t*)0x7fff001fef94 = t340;
    *(uint8_t*)0x7fff001fef93 = t341;
    *(uint8_t*)0x7fff001fef92 = t342;
    *(uint8_t*)0x7fff001fef91 = t343;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t344;
    *(uint8_t*)0x7fff001fef9e = t345;
    *(uint8_t*)0x7fff001fef9d = t346;
    *(uint8_t*)0x7fff001fef9c = t347;
    *(uint8_t*)0x7fff001fef9b = t348;
    *(uint8_t*)0x7fff001fef9a = t349;
    *(uint8_t*)0x7fff001fef99 = t350;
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
    *(uint8_t*)0x7fff001fefb7 = t351;
    *(uint8_t*)0x7fff001fefb6 = t352;
    *(uint8_t*)0x7fff001fefb5 = t353;
    *(uint8_t*)0x7fff001fefb4 = t354;
    *(uint8_t*)0x7fff001fefb3 = t355;
    *(uint8_t*)0x7fff001fefb2 = t356;
    *(uint8_t*)0x7fff001fefb1 = t357;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042d895: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417974f7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141797508: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142028426: push rbp
    *(uint8_t*)0x7fff001fee37 = t330;
    *(uint8_t*)0x7fff001fee36 = t331;
    *(uint8_t*)0x7fff001fee35 = t332;
    *(uint8_t*)0x7fff001fee34 = t333;
    *(uint8_t*)0x7fff001fee33 = t334;
    *(uint8_t*)0x7fff001fee32 = t335;
    *(uint8_t*)0x7fff001fee31 = t336;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142028432: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fed9f = 0xf9;
    *(uint8_t*)0x7fff001fed9e = 0x6c;
    *(uint8_t*)0x7fff001fed9d = 0x7;
    *(uint8_t*)0x7fff001fed9c = 0xd5;
    *(uint8_t*)0x7fff001fed9b = 0xb4;
    *(uint8_t*)0x7fff001fed9a = 0x13;
    *(uint8_t*)0x7fff001fed99 = 0x94;
    *(uint64_t*)0x7fff001fed98 = v2790;

    // 0x14202843c: mov qword ptr [rsp + 0x88], rax
    *(uint8_t*)0x7fff001fedef = t358;
    *(uint8_t*)0x7fff001fedee = t359;
    *(uint8_t*)0x7fff001feded = t360;
    *(uint8_t*)0x7fff001fedec = t361;
    *(uint8_t*)0x7fff001fedeb = t362;
    *(uint8_t*)0x7fff001fedea = t363;
    *(uint8_t*)0x7fff001fede9 = t364;
    *(uint64_t*)0x7fff001fede8 = v2803;

    // 0x142028449: mov qword ptr [rsp + 0xa8], rax
    *(uint8_t*)0x7fff001fee0f = t365;
    *(uint8_t*)0x7fff001fee0e = t366;
    *(uint8_t*)0x7fff001fee0d = t367;
    *(uint8_t*)0x7fff001fee0c = t368;
    *(uint8_t*)0x7fff001fee0b = t369;
    *(uint8_t*)0x7fff001fee0a = t370;
    *(uint8_t*)0x7fff001fee09 = t371;
    *(uint64_t*)0x7fff001fee08 = v2816;

    // 0x142028482: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8907d1cf86ae135;

    // 0x142028489: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2861;

    // 0x14202849a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8907d1cf86ae136;

    // 0x1420284d7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdd2e2b1a95b46d22;

    // 0x142028509: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fee17 = t372;
    *(uint8_t*)0x7fff001fee16 = t373;
    *(uint8_t*)0x7fff001fee15 = t374;
    *(uint8_t*)0x7fff001fee14 = t375;
    *(uint8_t*)0x7fff001fee13 = t376;
    *(uint8_t*)0x7fff001fee12 = t377;
    *(uint8_t*)0x7fff001fee11 = t378;
    *(uint64_t*)0x7fff001fee10 = v2982;

    // 0x142028514: mov qword ptr [rsp + 0x28], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2893;

    // 0x142028524: mov qword ptr [rsp + 0xb8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3022;

    // 0x142028543: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
    *(uint64_t*)0x7fff001fee20 = v3049;

    // 0x14202854b: mov ecx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t386;

    // 0x142028563: mov qword ptr [rsp + 0xc8], r8
    *(uint8_t*)0x7fff001fee2f = t387;
    *(uint8_t*)0x7fff001fee2e = t388;
    *(uint8_t*)0x7fff001fee2d = t389;
    *(uint8_t*)0x7fff001fee2c = t390;
    *(uint8_t*)0x7fff001fee2b = t391;
    *(uint8_t*)0x7fff001fee2a = t392;
    *(uint8_t*)0x7fff001fee29 = t393;
    *(uint64_t*)0x7fff001fee28 = v3067;

    // 0x142028579: mov qword ptr [rsp + 8], rdx
    *(uint64_t*)0x7fff001fed68 = v3082;

    // 0x1420285e3: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001ff03f = t394;
    *(uint8_t*)0x7fff001ff03e = t395;
    *(uint8_t*)0x7fff001ff03d = t396;
    *(uint8_t*)0x7fff001ff03c = t397;
    *(uint8_t*)0x7fff001ff03b = t398;
    *(uint8_t*)0x7fff001ff03a = t399;
    *(uint8_t*)0x7fff001ff039 = t400;
    *(uint64_t*)0x7fff001ff038 = v3047;

    // 0x142028662: mov qword ptr [rsp + 0x80], r8
    *(uint8_t*)0x7fff001fede7 = 0x7e;
    *(uint8_t*)0x7fff001fede6 = 0x68;
    *(uint8_t*)0x7fff001fede5 = 0x62;
    *(uint8_t*)0x7fff001fede4 = 0x7d;
    *(uint8_t*)0x7fff001fede3 = 0xa7;
    *(uint8_t*)0x7fff001fede2 = 0x18;
    *(uint8_t*)0x7fff001fede1 = 0x16;
    *(uint64_t*)0x7fff001fede0 = v3316;

    // 0x14202867a: mov qword ptr [rsp + 0x90], r8
    *(uint8_t*)0x7fff001fedf7 = 0xd2;
    *(uint8_t*)0x7fff001fedf6 = 0xb2;
    *(uint8_t*)0x7fff001fedf5 = 0x24;
    *(uint8_t*)0x7fff001fedf4 = 0x3a;
    *(uint8_t*)0x7fff001fedf3 = 0x12;
    *(uint8_t*)0x7fff001fedf2 = 0x13;
    *(uint8_t*)0x7fff001fedf1 = 0x7d;
    *(uint64_t*)0x7fff001fedf0 = v3355;

    // 0x14202869f: mov qword ptr [rsp + 0x98], r8
    *(uint8_t*)0x7fff001fedff = 0x9b;
    *(uint8_t*)0x7fff001fedfe = 0x16;
    *(uint8_t*)0x7fff001fedfd = 0x12;
    *(uint8_t*)0x7fff001fedfc = 0x3c;
    *(uint8_t*)0x7fff001fedfb = 0xd;
    *(uint8_t*)0x7fff001fedfa = 0x33;
    *(uint8_t*)0x7fff001fedf9 = 0x31;
    *(uint64_t*)0x7fff001fedf8 = v3395;

    // 0x1420286c5: mov qword ptr [rsp + 0xa0], r8
    *(uint8_t*)0x7fff001fee07 = 0x2d;
    *(uint8_t*)0x7fff001fee06 = 0x4d;
    *(uint8_t*)0x7fff001fee05 = 0xdb;
    *(uint8_t*)0x7fff001fee04 = 0xc5;
    *(uint8_t*)0x7fff001fee03 = 0xed;
    *(uint8_t*)0x7fff001fee02 = 0xec;
    *(uint8_t*)0x7fff001fee01 = 0x82;
    *(uint64_t*)0x7fff001fee00 = v3436;

    // 0x1420286dd: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3463;

    // 0x142028746: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3463;

    // 0x1420287ae: mov qword ptr [rsp + 0x78], rbx
    *(uint8_t*)0x7fff001feddf = t401;
    *(uint8_t*)0x7fff001fedde = t402;
    *(uint8_t*)0x7fff001feddd = t403;
    *(uint8_t*)0x7fff001feddc = t404;
    *(uint8_t*)0x7fff001feddb = t405;
    *(uint8_t*)0x7fff001fedda = t406;
    *(uint8_t*)0x7fff001fedd9 = t407;
    *(uint64_t*)0x7fff001fedd8 = v3065;

    // 0x1420287b3: sub edi, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x1420287b5: add edi, 0x9cf9e5c3
    *(bytes<0>*)<sym> = t409;

    // 0x1420287be: sub ecx, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x1420287c0: sub ecx, edi
    *(bytes<0>*)<sym> = t411;

    // 0x1420287c2: add edi, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x1420287d3: mov dword ptr [rdi + rdx], ecx
    *(uint8_t*)0x7fff001ff023 = t413;
    *(uint8_t*)0x7fff001ff022 = t414;
    *(uint8_t*)0x7fff001ff021 = t415;
    *(uint8_t*)0x7fff001ff020 = t416;
    *(uint32_t*)0x7fff001ff020 = v3763;

    // 0x14202882e: mov qword ptr [rsp], rbp
    *(uint64_t*)0x7fff001fed60 = v2945;

    // 0x1420288cc: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v4012;

    // 0x142028977: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t417;
    *(uint8_t*)0x7fff001fedce = t418;
    *(uint8_t*)0x7fff001fedcd = t419;
    *(uint8_t*)0x7fff001fedcc = t420;
    *(uint8_t*)0x7fff001fedcb = t421;
    *(uint8_t*)0x7fff001fedca = t422;
    *(uint8_t*)0x7fff001fedc9 = t423;
    *(uint64_t*)0x7fff001fedc8 = v4252;

    // 0x142028993: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001fedd7 = t424;
    *(uint8_t*)0x7fff001fedd6 = t425;
    *(uint8_t*)0x7fff001fedd5 = t426;
    *(uint8_t*)0x7fff001fedd4 = t427;
    *(uint8_t*)0x7fff001fedd3 = t428;
    *(uint8_t*)0x7fff001fedd2 = t429;
    *(uint8_t*)0x7fff001fedd1 = t430;
    *(uint64_t*)0x7fff001fedd0 = v4292;

    // 0x1420289dc: mov qword ptr [rsp + 0x60], rax
    *(uint8_t*)0x7fff001fedc7 = t431;
    *(uint8_t*)0x7fff001fedc6 = t432;
    *(uint8_t*)0x7fff001fedc5 = t433;
    *(uint8_t*)0x7fff001fedc4 = t434;
    *(uint8_t*)0x7fff001fedc3 = t435;
    *(uint8_t*)0x7fff001fedc2 = t436;
    *(uint8_t*)0x7fff001fedc1 = t437;
    *(uint64_t*)0x7fff001fedc0 = v4386;

    // 0x1420289e9: and eax, edx
    *(bytes<0>*)<sym> = t438;

    // 0x1420289ee: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed87 = t439;
    *(uint8_t*)0x7fff001fed86 = t440;
    *(uint8_t*)0x7fff001fed85 = t441;
    *(uint8_t*)0x7fff001fed84 = t442;
    *(uint8_t*)0x7fff001fed83 = t443;
    *(uint8_t*)0x7fff001fed82 = t444;
    *(uint8_t*)0x7fff001fed81 = t445;
    *(uint64_t*)0x7fff001fed80 = v4409;

    // 0x142028a83: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fedaf = t446;
    *(uint8_t*)0x7fff001fedae = t447;
    *(uint8_t*)0x7fff001fedad = t448;
    *(uint8_t*)0x7fff001fedac = t449;
    *(uint8_t*)0x7fff001fedab = t450;
    *(uint8_t*)0x7fff001fedaa = t451;
    *(uint8_t*)0x7fff001feda9 = t452;
    *(uint64_t*)0x7fff001feda8 = v4580;

    // 0x142028aa2: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001feda7 = t453;
    *(uint8_t*)0x7fff001feda6 = t454;
    *(uint8_t*)0x7fff001feda5 = t455;
    *(uint8_t*)0x7fff001feda4 = t456;
    *(uint8_t*)0x7fff001feda3 = t457;
    *(uint8_t*)0x7fff001feda2 = t458;
    *(uint8_t*)0x7fff001feda1 = t459;
    *(uint64_t*)0x7fff001feda0 = v4620;

    // 0x142028aec: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4713;

    // 0x142028b13: and ecx, esi
    *(bytes<0>*)<sym> = t460;

    // 0x142028b18: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fedb7 = t461;
    *(uint8_t*)0x7fff001fedb6 = t462;
    *(uint8_t*)0x7fff001fedb5 = t463;
    *(uint8_t*)0x7fff001fedb4 = t464;
    *(uint8_t*)0x7fff001fedb3 = t465;
    *(uint8_t*)0x7fff001fedb2 = t466;
    *(uint8_t*)0x7fff001fedb1 = t467;
    *(uint64_t*)0x7fff001fedb0 = v4766;

    // 0x142028c6c: mov qword ptr [rsp + 0x10], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5164;

    // 0x142028cdd: mov qword ptr [rsp], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5239;

    // 0x142028ceb: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001fedbf = t468;
    *(uint8_t*)0x7fff001fedbe = t469;
    *(uint8_t*)0x7fff001fedbd = t470;
    *(uint8_t*)0x7fff001fedbc = t471;
    *(uint8_t*)0x7fff001fedbb = t472;
    *(uint8_t*)0x7fff001fedba = t473;
    *(uint8_t*)0x7fff001fedb9 = t474;
    *(uint64_t*)0x7fff001fedb8 = v5349;

    // 0x142028d0e: mov qword ptr [rsp + 8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5391;

    // 0x142028d3d: or edx, r13d
    *(bytes<0>*)<sym> = t475;

    // 0x142028d40: movzx esi, bl
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x142028d43: and esi, edx
    *(bytes<0>*)<sym> = t478;

    // 0x142028d4f: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t479;
    *(uint8_t*)0x7fff001fee46 = t480;
    *(uint8_t*)0x7fff001fee45 = t481;
    *(uint8_t*)0x7fff001fee44 = t482;
    *(uint8_t*)0x7fff001fee43 = t483;
    *(uint8_t*)0x7fff001fee42 = t484;
    *(uint8_t*)0x7fff001fee41 = t485;
    *(uint64_t*)0x7fff001fee40 = v5357;

    // 0x142028d53: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t486;
    *(uint8_t*)0x7fff001fee4e = t487;
    *(uint8_t*)0x7fff001fee4d = t488;
    *(uint8_t*)0x7fff001fee4c = t489;
    *(uint8_t*)0x7fff001fee4b = t490;
    *(uint8_t*)0x7fff001fee4a = t491;
    *(uint8_t*)0x7fff001fee49 = t492;
    *(uint64_t*)0x7fff001fee48 = v5489;

    // 0x142028e36: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t493;
    *(uint8_t*)0x7fff001fee76 = t494;
    *(uint8_t*)0x7fff001fee75 = t495;
    *(uint8_t*)0x7fff001fee74 = t496;
    *(uint8_t*)0x7fff001fee73 = t497;
    *(uint8_t*)0x7fff001fee72 = t498;
    *(uint8_t*)0x7fff001fee71 = t499;
    *(uint64_t*)0x7fff001fee70 = v5762;

    // 0x142028edf: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t500;
    *(uint8_t*)0x7fff001fef2e = t501;
    *(uint8_t*)0x7fff001fef2d = t502;
    *(uint8_t*)0x7fff001fef2c = t503;
    *(uint8_t*)0x7fff001fef2b = t504;
    *(uint8_t*)0x7fff001fef2a = t505;
    *(uint8_t*)0x7fff001fef29 = t506;
    *(uint64_t*)0x7fff001fef28 = v5954;

    // 0x142028f6c: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t507;
    *(uint8_t*)0x7fff001fef36 = t508;
    *(uint8_t*)0x7fff001fef35 = t509;
    *(uint8_t*)0x7fff001fef34 = t510;
    *(uint8_t*)0x7fff001fef33 = t511;
    *(uint8_t*)0x7fff001fef32 = t512;
    *(uint8_t*)0x7fff001fef31 = t513;
    *(uint64_t*)0x7fff001fef30 = v6121;

    // 0x142028fc9: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t514;
    *(uint8_t*)0x7fff001fef66 = t515;
    *(uint8_t*)0x7fff001fef65 = t516;
    *(uint8_t*)0x7fff001fef64 = t517;
    *(uint8_t*)0x7fff001fef63 = t518;
    *(uint8_t*)0x7fff001fef62 = t519;
    *(uint8_t*)0x7fff001fef61 = t520;
    *(uint64_t*)0x7fff001fef60 = v6219;

    // 0x142028feb: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t521;
    *(uint8_t*)0x7fff001fef9e = t522;
    *(uint8_t*)0x7fff001fef9d = t523;
    *(uint8_t*)0x7fff001fef9c = t524;
    *(uint8_t*)0x7fff001fef9b = t525;
    *(uint8_t*)0x7fff001fef9a = t526;
    *(uint8_t*)0x7fff001fef99 = t527;
    *(uint64_t*)0x7fff001fef98 = v6250;

    // 0x14202904c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t528;
    *(uint8_t*)0x7fff001fefb6 = t529;
    *(uint8_t*)0x7fff001fefb5 = t530;
    *(uint8_t*)0x7fff001fefb4 = t531;
    *(uint8_t*)0x7fff001fefb3 = t532;
    *(uint8_t*)0x7fff001fefb2 = t533;
    *(uint8_t*)0x7fff001fefb1 = t534;
    *(uint64_t*)0x7fff001fefb0 = v6387;

    // 0x14202907d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t535;
    *(uint8_t*)0x7fff001fefde = t536;
    *(uint8_t*)0x7fff001fefdd = t537;
    *(uint8_t*)0x7fff001fefdc = t538;
    *(uint8_t*)0x7fff001fefdb = t539;
    *(uint8_t*)0x7fff001fefda = t540;
    *(uint8_t*)0x7fff001fefd9 = t541;
    *(uint64_t*)0x7fff001fefd8 = v6446;

    // 0x140423619: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x14042361e;

    // 0x140423626: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x14042362a;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t542;
    *(uint8_t*)0x7fff001feff6 = t543;
    *(uint8_t*)0x7fff001feff5 = t544;
    *(uint8_t*)0x7fff001feff4 = t545;
    *(uint8_t*)0x7fff001feff3 = t546;
    *(uint8_t*)0x7fff001feff2 = t547;
    *(uint8_t*)0x7fff001feff1 = t548;
    *(uint64_t*)0x7fff001feff0 = v6677;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t549;
    *(uint8_t*)0x7fff001fefee = t550;
    *(uint8_t*)0x7fff001fefed = t551;
    *(uint8_t*)0x7fff001fefec = t552;
    *(uint8_t*)0x7fff001fefeb = t553;
    *(uint8_t*)0x7fff001fefea = t554;
    *(uint8_t*)0x7fff001fefe9 = t555;
    *(uint64_t*)0x7fff001fefe8 = v6653;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t556;
    *(uint8_t*)0x7fff001fefe6 = t557;
    *(uint8_t*)0x7fff001fefe5 = t558;
    *(uint8_t*)0x7fff001fefe4 = t559;
    *(uint8_t*)0x7fff001fefe3 = t560;
    *(uint8_t*)0x7fff001fefe2 = t561;
    *(uint8_t*)0x7fff001fefe1 = t562;
    *(uint64_t*)0x7fff001fefe0 = v6675;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6651;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t563;
    *(uint8_t*)0x7fff001fefd6 = t564;
    *(uint8_t*)0x7fff001fefd5 = t565;
    *(uint8_t*)0x7fff001fefd4 = t566;
    *(uint8_t*)0x7fff001fefd3 = t567;
    *(uint8_t*)0x7fff001fefd2 = t568;
    *(uint8_t*)0x7fff001fefd1 = t569;
    *(uint64_t*)0x7fff001fefd0 = v6661;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t570;
    *(uint8_t*)0x7fff001fefce = t571;
    *(uint8_t*)0x7fff001fefcd = t572;
    *(uint8_t*)0x7fff001fefcc = t573;
    *(uint8_t*)0x7fff001fefcb = t574;
    *(uint8_t*)0x7fff001fefca = t575;
    *(uint8_t*)0x7fff001fefc9 = t576;
    *(uint64_t*)0x7fff001fefc8 = v6693;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t577;
    *(uint8_t*)0x7fff001fefc6 = t578;
    *(uint8_t*)0x7fff001fefc5 = t579;
    *(uint8_t*)0x7fff001fefc4 = t580;
    *(uint8_t*)0x7fff001fefc3 = t581;
    *(uint8_t*)0x7fff001fefc2 = t582;
    *(uint8_t*)0x7fff001fefc1 = t583;
    *(uint64_t*)0x7fff001fefc0 = v6683;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t584;
    *(uint8_t*)0x7fff001fefbe = t585;
    *(uint8_t*)0x7fff001fefbd = t586;
    *(uint8_t*)0x7fff001fefbc = t587;
    *(uint8_t*)0x7fff001fefbb = t588;
    *(uint8_t*)0x7fff001fefba = t589;
    *(uint8_t*)0x7fff001fefb9 = t590;
    *(uint64_t*)0x7fff001fefb8 = v6691;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t591;
    *(uint8_t*)0x7fff001fef16 = t592;
    *(uint8_t*)0x7fff001fef15 = t593;
    *(uint8_t*)0x7fff001fef14 = t594;
    *(uint8_t*)0x7fff001fef13 = t595;
    *(uint8_t*)0x7fff001fef12 = t596;
    *(uint8_t*)0x7fff001fef11 = t597;
    *(uint64_t*)0x7fff001fef10 = v6697;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t598;
    *(uint8_t*)0xc7ac146427047829 = t598;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t599;
    *(uint8_t*)0xc7ac146427047829 = t599;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t600;
    *(uint8_t*)0xc7ac146427047829 = t600;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t601;
    *(uint8_t*)0xc7ac146427047829 = t601;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t602;
    *(uint8_t*)0xc7ac146427047829 = t602;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t603;
    *(uint8_t*)0xc7ac146427047829 = t603;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t604;
    *(uint8_t*)0xc7ac146427047829 = t604;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t605;
    *(uint8_t*)0xc7ac146427047829 = t605;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t606;
    *(uint8_t*)0xc7ac146427047829 = t606;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t607;
    *(uint8_t*)0xc7ac146427047829 = t607;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t608;
    *(uint8_t*)0xc7ac146427047829 = t608;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t609;
    *(uint8_t*)0xc7ac146427047829 = t609;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t610;
    *(uint8_t*)0xc7ac146427047829 = t610;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t611;
    *(uint8_t*)0xc7ac146427047829 = t611;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t612;
    *(uint8_t*)0xc7ac146427047829 = t612;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t613;
    *(uint8_t*)0xc7ac146427047829 = t613;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t614;
    *(uint8_t*)0xc7ac146427047829 = t614;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t615;
    *(uint8_t*)0xc7ac146427047829 = t615;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t616;
    *(uint8_t*)0xc7ac146427047829 = t616;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t617;
    *(uint8_t*)0xc7ac146427047829 = t617;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t618;
    *(uint8_t*)0xc7ac146427047829 = t618;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t619;
    *(uint8_t*)0xc7ac146427047829 = t619;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t620;
    *(uint8_t*)0xc7ac146427047829 = t620;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t621;
    *(uint8_t*)0xc7ac146427047829 = t621;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t622;
    *(uint8_t*)0xc7ac146427047829 = t622;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t623;
    *(uint8_t*)0xc7ac146427047829 = t623;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t624;
    *(uint8_t*)0xc7ac146427047829 = t624;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t625;
    *(uint8_t*)0xc7ac146427047829 = t625;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t626;
    *(uint8_t*)0xc7ac146427047829 = t626;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t627;
    *(uint8_t*)0xc7ac146427047829 = t627;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t628;
    *(uint8_t*)0xc7ac146427047829 = t628;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t629;
    *(uint8_t*)0xc7ac146427047829 = t629;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t630;
    *(uint8_t*)0xc7ac146427047829 = t630;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t631;
    *(uint8_t*)0xc7ac146427047829 = t631;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t632;
    *(uint8_t*)0xc7ac146427047829 = t632;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t633;
    *(uint8_t*)0xc7ac146427047829 = t633;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t634;
    *(uint8_t*)0xc7ac146427047829 = t634;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t635;
    *(uint8_t*)0xc7ac146427047829 = t635;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t636;
    *(uint8_t*)0xc7ac146427047829 = t636;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t637;
    *(uint8_t*)0xc7ac146427047829 = t637;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t638;
    *(uint8_t*)0xc7ac146427047829 = t638;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t639;
    *(uint8_t*)0xc7ac146427047829 = t639;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t640;
    *(uint8_t*)0xc7ac146427047829 = t640;
```
