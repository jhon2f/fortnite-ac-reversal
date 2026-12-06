# Devirtualized pseudocode — chain driver_1403fa45c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fa45c` |
| seed | `0xd742564bb70335e4` |
| insns_emulated | `3442` |
| expected_insns | `2845` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x72845ceaf1468c3a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 782 |
| raw mem_writes | 6241 |
| stmts after lifting | 1991 |
| constant-only writes before fold | 1024 |
| constant-only writes after fold  | 1024 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 511 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x1cebe76db4c662f4
   rcx = 0xf5403f80b283b95f
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x72845ceaf1468c3c
```

## CSE common sub-expressions

```
    t1 = (v2895 - v3018)
    t2 = (v3580 - v3018)
    t3 = (v3018 + v3714)
    t4 = (v3737 - v3714)
    t5 = (v4054 ^ v4050)
    t6 = (v4056 * v4050)
    t7 = (v4067 >> 0x3c)
    t8 = (v4076 >> 0x20)
    t9 = (v4078 >> (zext<64>(extract<7:0>(v4069)) & 0x3f))
   t10 = (v4085 ^ v4063)
   t11 = (v4115 * v4050)
   t12 = (v4128 ^ v4126)
   t13 = (v4130 * v4126)
   t14 = (v4141 >> 0x3c)
   t15 = (v4150 >> 0x20)
   t16 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t17 = (v4159 ^ v4137)
   t18 = (v4166 * v4126)
   t19 = (v4122 ^ v4173)
   t20 = (v4186 ^ v4184)
   t21 = (v4188 * v4184)
   t22 = (v4199 >> 0x3c)
   t23 = (v4208 >> 0x20)
   t24 = (v4210 >> (zext<64>(extract<7:0>(v4201)) & 0x3f))
   t25 = (v4224 + v4177)
   t26 = (v4217 ^ v4195)
   t27 = (v4234 * v4184)
   t28 = (v4241 ^ v4173)
   t29 = (v4254 ^ v4252)
   t30 = (v4256 * v4252)
   t31 = (v4267 >> 0x3c)
   t32 = (v4276 >> 0x20)
   t33 = (v4278 >> (zext<64>(extract<7:0>(v4269)) & 0x3f))
   t34 = (v4292 ^ v4245)
   t35 = (v4285 ^ v4263)
   t36 = (v4301 * v4252)
   t37 = (v4308 ^ v4173)
   t38 = (v4319 ^ v4312)
   t39 = (v4321 | v4294)
   t40 = concat(0x0, ((v4349 == 1) ? 0x1 : 0x0))
   t41 = (v4355 ^ v4353)
   t42 = (v4357 * v4353)
   t43 = (v4368 >> 0x3c)
   t44 = (v4377 >> 0x20)
   t45 = (v4379 >> (zext<64>(extract<7:0>(v4370)) & 0x3f))
   t46 = (v4386 ^ v4364)
   t47 = (v4404 * v4353)
   t48 = (v4411 ^ v4173)
   t49 = concat(0x0, ((v4437 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4481)
   t51 = (v4226 * v4482)
   t52 = (v4546 - v4518)
   t53 = (v4556 + v4518)
   t54 = (v4511 - v4560)
   t55 = (v4578 ^ v4576)
   t56 = (v4580 * v4576)
   t57 = (v4591 >> 0x3c)
   t58 = (v4600 >> 0x20)
   t59 = (v4602 >> (zext<64>(extract<7:0>(v4593)) & 0x3f))
   t60 = (v4616 + v4568)
   t61 = (v4609 ^ v4587)
   t62 = (v4626 * v4576)
   t63 = (v4639 ^ v4637)
   t64 = (v4641 * v4637)
   t65 = (v4652 >> 0x3c)
   t66 = (v4661 >> 0x20)
   t67 = (v4663 >> (zext<64>(extract<7:0>(v4654)) & 0x3f))
   t68 = (v4670 ^ v4648)
   t69 = (v4677 * v4637)
   t70 = (v4633 ^ v4684)
   t71 = (v4697 ^ v4695)
   t72 = (v4699 * v4695)
   t73 = (v4710 >> 0x3c)
   t74 = (v4719 >> 0x20)
   t75 = (v4721 >> (zext<64>(extract<7:0>(v4712)) & 0x3f))
   t76 = (v4735 ^ v4688)
   t77 = (v4728 ^ v4706)
   t78 = (v4744 * v4695)
   t79 = (v4751 ^ v4684)
   t80 = (v4762 ^ v4755)
   t81 = (v4764 | v4737)
   t82 = (v4780 ^ v4778)
   t83 = (v4782 * v4778)
   t84 = (v4793 >> 0x3c)
   t85 = (v4802 >> 0x20)
   t86 = (v4804 >> (zext<64>(extract<7:0>(v4795)) & 0x3f))
   t87 = (v4811 ^ v4789)
   t88 = (v4818 * v4778)
   t89 = (v4825 ^ v4684)
   t90 = (v4836 ^ v4829)
   t91 = (v4838 | v4771)
   t92 = concat(0x0, ((v4881 == 1) ? 0x1 : 0x0))
   t93 = (v4887 ^ v4885)
   t94 = (v4889 * v4885)
   t95 = (v4900 >> 0x3c)
   t96 = (v4909 >> 0x20)
   t97 = (v4911 >> (zext<64>(extract<7:0>(v4902)) & 0x3f))
   t98 = zext<?>(v4925)
   t99 = (v4918 ^ v4896)
  t100 = (v4946 * v4885)
  t101 = (v4953 ^ v4684)
  t102 = (v4865 + v4560)
  t103 = (v4983 - v4975)
  t104 = (v4997 ^ v4993)
  t105 = (v4999 * v4993)
  t106 = (v5010 >> 0x3c)
  t107 = (v5019 >> 0x20)
  t108 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
  t109 = (v5035 + v4985)
  t110 = (v5028 ^ v5006)
  t111 = (v5045 * v4993)
  t112 = (v5058 ^ v5056)
  t113 = (v5062 * v5056)
  t114 = (v5073 >> 0x3c)
  t115 = (v5082 >> 0x20)
  t116 = (v5084 >> (zext<64>(extract<7:0>(v5075)) & 0x3f))
  t117 = (v5091 ^ v5069)
  t118 = (v5098 * v5056)
  t119 = (v5052 ^ v5105)
  t120 = (v5116 ^ v5109)
  t121 = (v4995 ^ v5125)
  t122 = (v5127 * v5125)
  t123 = (v5138 >> 0x3c)
  t124 = (v5147 >> 0x20)
  t125 = (v5149 >> (zext<64>(extract<7:0>(v5140)) & 0x3f))
  t126 = (v5156 ^ v5134)
  t127 = (v5163 * v5125)
  t128 = (v5170 ^ v5105)
  t129 = (v5183 ^ v5181)
  t130 = (v5187 * v5181)
  t131 = (v5198 >> 0x3c)
  t132 = (v5207 >> 0x20)
  t133 = (v5209 >> (zext<64>(extract<7:0>(v5200)) & 0x3f))
  t134 = (v5223 ^ v5174)
  t135 = (v5225 | v5118)
  t136 = (v5216 ^ v5194)
  t137 = (v5239 * v5181)
  t138 = (v5246 ^ v5105)
  t139 = (v5257 ^ v5250)
  t140 = (v5037 * v4933)
  t141 = (v4975 + v5266)
  t142 = (v5285 - v5283)
  t143 = (v5259 | v5232)
  t144 = concat(0x0, ((v5324 == 1) ? 0x1 : 0x0))
  t145 = (v5347 ^ v5345)
  t146 = (v5349 * v5345)
  t147 = (v5360 >> 0x3c)
  t148 = (v5369 >> 0x20)
  t149 = (v5371 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
  t150 = (v5378 ^ v5356)
  t151 = (v5407 * v5345)
  t152 = (v5414 ^ v5105)
  t153 = (v5425 - v4975)
  t154 = (v5427 - v5266)
  t155 = (v5451 + v5443)
  t156 = (v5283 + v2792)
  t157 = (v5477 + v5469)
  t158 = (v5522 * v5518)
  t159 = (v5528 * v5518)
  t160 = (v5524 + v5516)
  t161 = (v5542 - v5516)
  t162 = (v5552 & v5554)
  t163 = (v5556 + v5556)
  t164 = (v5554 + v5571)
  t165 = (v5573 - v5563)
  t166 = (v5575 & v5585)
  t167 = (v5594 >> 0x26)
  t168 = (v5554 >> 0x25)
  t169 = zext<?>(v5610)
  t170 = zext<?>(v5626)
  t171 = (v5577 & v5585)
  t172 = zext<?>(v5650)
  t173 = zext<?>(v5659)
  t174 = (v5660 << 0x26)
  t175 = (v5668 | v5635)
  t176 = (v5771 + v5418)
  t177 = (v5848 * v5850)
  t178 = (v5856 + v5852)
  t179 = (v5544 + v5675)
  t180 = (v5852 - v5866)
  t181 = (v5897 + v5889)
  t182 = (v5907 | v4926)
  t183 = (v5881 * v5924)
  t184 = (v5534 + v5931)
  t185 = (v5530 - v5931)
  t186 = (v5989 - v5987)
  t187 = (v5991 - v5686)
  t188 = (v6007 + v5999)
  t189 = (v5792 | v5924)
  t190 = (v6065 * v5850)
  t191 = (v6073 - v6088)
  t192 = (v6092 * v6081)
  t193 = (v6106 | v5850)
  t194 = (v6009 * v6108)
  t195 = (v6027 + v6115)
  t196 = (v6145 * v6138)
  t197 = (v6151 + v6147)
  t198 = (v6153 * v5987)
  t199 = (v6176 - v5987)
  t200 = (v6178 - v6186)
  t201 = (v6196 + v6188)
  t202 = (v6198 * v6108)
  t203 = (v6220 + v6206)
  t204 = (v6100 + v3263)
  t205 = (v6247 + v6102)
  t206 = (v6276 - v6274)
  t207 = (v6286 + v6278)
  t208 = (v6274 + v6298)
  t209 = (v5675 - v6302)
  t210 = (v6310 * v5924)
  t211 = (v6302 + v6318)
  t212 = (v6318 + v6298)
  t213 = -(v6330)
  t214 = (v6375 * v6377)
  t215 = (v6389 * v6387)
  t216 = (v6391 + v6379)
  t217 = (v6383 * v6373)
  t218 = (v6407 * v6377)
  t219 = (v6409 + v6403)
  t220 = (v6421 * v5924)
  t221 = (v6377 * v6387)
  t222 = (v6433 + v6403)
  t223 = (v6395 + v6429)
  t224 = (v6437 - v6429)
  t225 = (v6484 + v4957)
  t226 = (v6486 * v6494)
  t227 = (v6496 + v6500)
  t228 = (v6510 - v6502)
  t229 = (v6520 + v6512)
  t230 = (v6530 + v6502)
  t231 = (v6602 * v4482)
  t232 = (v5889 - v6608)
  t233 = (v6618 + v6610)
  t234 = (v6620 * v6494)
  t235 = (v6610 - v6628)
  t236 = (v6640 + v6632)
  t237 = (v6604 + v6563)
  t238 = (v6654 + v5866)
  t239 = (v6662 + v6608)
  t240 = (v6670 + v6628)
  t241 = (v6694 + v6686)
  t242 = (v6696 + v5491)
  t243 = (v6868 * v6866)
  t244 = (v6874 >> 0x20)
  t245 = (v6883 >> 0x3c)
  t246 = (v6876 >> (zext<64>(extract<7:0>(v6885)) & 0x3f))
  t247 = (v6892 ^ v6870)
  t248 = (v6899 * v6866)
  t249 = (v6906 ^ v6864)
  t250 = (v6917 * v6910)
  t251 = (v6923 ^ v6864)
  t252 = (v6925 ^ v6919)
  t253 = (v6939 * v6910)
  t254 = (v6945 ^ v6941)
  t255 = (v6954 * v6910)
  t256 = (v6960 - v6956)
  t257 = extract<63:56>(v2048)
  t258 = extract<55:48>(v2048)
  t259 = extract<47:40>(v2048)
  t260 = extract<39:32>(v2048)
  t261 = extract<31:24>(v2048)
  t262 = extract<23:16>(v2048)
  t263 = extract<15:8>(v2048)
  t264 = extract<63:56>(v2050)
  t265 = extract<55:48>(v2050)
  t266 = extract<47:40>(v2050)
  t267 = extract<39:32>(v2050)
  t268 = extract<31:24>(v2050)
  t269 = extract<23:16>(v2050)
  t270 = extract<15:8>(v2050)
  t271 = extract<63:56>(v2054)
  t272 = extract<55:48>(v2054)
  t273 = extract<47:40>(v2054)
  t274 = extract<39:32>(v2054)
  t275 = extract<31:24>(v2054)
  t276 = extract<23:16>(v2054)
  t277 = extract<15:8>(v2054)
  t278 = extract<63:56>(v2058)
  t279 = extract<55:48>(v2058)
  t280 = extract<47:40>(v2058)
  t281 = extract<39:32>(v2058)
  t282 = extract<31:24>(v2058)
  t283 = extract<23:16>(v2058)
  t284 = extract<15:8>(v2058)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2051)
  t293 = extract<55:48>(v2051)
  t294 = extract<47:40>(v2051)
  t295 = extract<39:32>(v2051)
  t296 = extract<31:24>(v2051)
  t297 = extract<23:16>(v2051)
  t298 = extract<15:8>(v2051)
  t299 = extract<63:56>(v2053)
  t300 = extract<55:48>(v2053)
  t301 = extract<47:40>(v2053)
  t302 = extract<39:32>(v2053)
  t303 = extract<31:24>(v2053)
  t304 = extract<23:16>(v2053)
  t305 = extract<15:8>(v2053)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2057)
  t314 = extract<55:48>(v2057)
  t315 = extract<47:40>(v2057)
  t316 = extract<39:32>(v2057)
  t317 = extract<31:24>(v2057)
  t318 = extract<23:16>(v2057)
  t319 = extract<15:8>(v2057)
  t320 = extract<63:56>(v2403)
  t321 = extract<55:48>(v2403)
  t322 = extract<47:40>(v2403)
  t323 = extract<39:32>(v2403)
  t324 = extract<31:24>(v2403)
  t325 = extract<23:16>(v2403)
  t326 = extract<15:8>(v2403)
  t327 = extract<63:56>(v2059)
  t328 = extract<55:48>(v2059)
  t329 = extract<47:40>(v2059)
  t330 = extract<39:32>(v2059)
  t331 = extract<31:24>(v2059)
  t332 = extract<23:16>(v2059)
  t333 = extract<15:8>(v2059)
  t334 = extract<63:56>(v2049)
  t335 = extract<55:48>(v2049)
  t336 = extract<47:40>(v2049)
  t337 = extract<39:32>(v2049)
  t338 = extract<31:24>(v2049)
  t339 = extract<23:16>(v2049)
  t340 = extract<15:8>(v2049)
  t341 = extract<63:56>(v2805)
  t342 = extract<55:48>(v2805)
  t343 = extract<47:40>(v2805)
  t344 = extract<39:32>(v2805)
  t345 = extract<31:24>(v2805)
  t346 = extract<23:16>(v2805)
  t347 = extract<15:8>(v2805)
  t348 = extract<63:56>(v2818)
  t349 = extract<55:48>(v2818)
  t350 = extract<47:40>(v2818)
  t351 = extract<39:32>(v2818)
  t352 = extract<31:24>(v2818)
  t353 = extract<23:16>(v2818)
  t354 = extract<15:8>(v2818)
  t355 = extract<63:56>(v2979)
  t356 = extract<55:48>(v2979)
  t357 = extract<47:40>(v2979)
  t358 = extract<39:32>(v2979)
  t359 = extract<31:24>(v2979)
  t360 = extract<23:16>(v2979)
  t361 = extract<15:8>(v2979)
  t362 = extract<63:56>(v3005)
  t363 = extract<55:48>(v3005)
  t364 = extract<47:40>(v3005)
  t365 = extract<39:32>(v3005)
  t366 = extract<31:24>(v3005)
  t367 = extract<23:16>(v3005)
  t368 = extract<15:8>(v3005)
  t369 = extract<63:56>(v3020)
  t370 = extract<55:48>(v3020)
  t371 = extract<47:40>(v3020)
  t372 = extract<39:32>(v3020)
  t373 = extract<31:24>(v3020)
  t374 = extract<23:16>(v3020)
  t375 = extract<15:8>(v3020)
  t376 = extract<63:56>(v3033)
  t377 = extract<55:48>(v3033)
  t378 = extract<47:40>(v3033)
  t379 = extract<39:32>(v3033)
  t380 = extract<31:24>(v3033)
  t381 = extract<23:16>(v3033)
  t382 = extract<15:8>(v3033)
  t383 = extract<63:56>(v3046)
  t384 = extract<55:48>(v3046)
  t385 = extract<47:40>(v3046)
  t386 = extract<39:32>(v3046)
  t387 = extract<31:24>(v3046)
  t388 = extract<23:16>(v3046)
  t389 = extract<15:8>(v3046)
  t390 = extract<63:56>(v3284)
  t391 = extract<55:48>(v3284)
  t392 = extract<47:40>(v3284)
  t393 = extract<39:32>(v3284)
  t394 = extract<31:24>(v3284)
  t395 = extract<23:16>(v3284)
  t396 = extract<15:8>(v3284)
  t397 = extract<63:56>(v3718)
  t398 = extract<55:48>(v3718)
  t399 = extract<47:40>(v3718)
  t400 = extract<39:32>(v3718)
  t401 = extract<31:24>(v3718)
  t402 = extract<23:16>(v3718)
  t403 = extract<15:8>(v3718)
  t404 = (v4415 - v4422)
  t405 = (extract<31:0>(v4439) & extract<31:0>(v4351))
  t406 = extract<63:56>(v4482)
  t407 = extract<55:48>(v4482)
  t408 = extract<47:40>(v4482)
  t409 = extract<39:32>(v4482)
  t410 = extract<31:24>(v4481)
  t411 = extract<23:16>(v4481)
  t412 = extract<15:8>(v4481)
  t413 = (extract<31:0>(v4883) & 0x1)
  t414 = extract<63:56>(v4926)
  t415 = extract<55:48>(v4926)
  t416 = extract<47:40>(v4926)
  t417 = extract<39:32>(v4926)
  t418 = extract<31:24>(v4925)
  t419 = extract<23:16>(v4925)
  t420 = extract<15:8>(v4925)
  t421 = extract<63:56>(v4957)
  t422 = extract<55:48>(v4957)
  t423 = extract<47:40>(v4957)
  t424 = extract<39:32>(v4957)
  t425 = extract<31:24>(v4957)
  t426 = extract<23:16>(v4957)
  t427 = extract<15:8>(v4957)
  t428 = extract<63:56>(v5491)
  t429 = extract<55:48>(v5491)
  t430 = extract<47:40>(v5491)
  t431 = extract<39:32>(v5491)
  t432 = extract<31:24>(v5491)
  t433 = extract<23:16>(v5491)
  t434 = extract<15:8>(v5491)
  t435 = (extract<31:0>(v5603) & 0x22ec291)
  t436 = (v5587 - v5571)
  t437 = (extract<31:0>(v5596) + zext<?>(v5620))
  t438 = (v5587 - v5635)
  t439 = (v5626 - (v5610 + zext<?>(v5644)))
  t440 = (v5650 + 0x3176148)
  t441 = extract<63:56>(v5866)
  t442 = extract<55:48>(v5866)
  t443 = extract<47:40>(v5866)
  t444 = extract<39:32>(v5866)
  t445 = extract<31:24>(v5866)
  t446 = extract<23:16>(v5866)
  t447 = extract<15:8>(v5866)
  t448 = extract<63:56>(v5909)
  t449 = extract<55:48>(v5909)
  t450 = extract<47:40>(v5909)
  t451 = extract<39:32>(v5909)
  t452 = extract<31:24>(v5909)
  t453 = extract<23:16>(v5909)
  t454 = extract<15:8>(v5909)
  t455 = extract<63:56>(v5499)
  t456 = extract<55:48>(v5499)
  t457 = extract<47:40>(v5499)
  t458 = extract<39:32>(v5499)
  t459 = extract<31:24>(v5499)
  t460 = extract<23:16>(v5499)
  t461 = extract<15:8>(v5499)
  t462 = extract<63:56>(v5955)
  t463 = extract<55:48>(v5955)
  t464 = extract<47:40>(v5955)
  t465 = extract<39:32>(v5955)
  t466 = extract<31:24>(v5955)
  t467 = extract<23:16>(v5955)
  t468 = extract<15:8>(v5955)
  t469 = extract<63:56>(v6119)
  t470 = extract<55:48>(v6119)
  t471 = extract<47:40>(v6119)
  t472 = extract<39:32>(v6119)
  t473 = extract<31:24>(v6119)
  t474 = extract<23:16>(v6119)
  t475 = extract<15:8>(v6119)
  t476 = extract<63:56>(v6161)
  t477 = extract<55:48>(v6161)
  t478 = extract<47:40>(v6161)
  t479 = extract<39:32>(v6161)
  t480 = extract<31:24>(v6161)
  t481 = extract<23:16>(v6161)
  t482 = extract<15:8>(v6161)
  t483 = extract<63:56>(v6228)
  t484 = extract<55:48>(v6228)
  t485 = extract<47:40>(v6228)
  t486 = extract<39:32>(v6228)
  t487 = extract<31:24>(v6228)
  t488 = extract<23:16>(v6228)
  t489 = extract<15:8>(v6228)
  t490 = extract<63:56>(v6255)
  t491 = extract<55:48>(v6255)
  t492 = extract<47:40>(v6255)
  t493 = extract<39:32>(v6255)
  t494 = extract<31:24>(v6255)
  t495 = extract<23:16>(v6255)
  t496 = extract<15:8>(v6255)
  t497 = extract<63:56>(v6352)
  t498 = extract<55:48>(v6352)
  t499 = extract<47:40>(v6352)
  t500 = extract<39:32>(v6352)
  t501 = extract<31:24>(v6352)
  t502 = extract<23:16>(v6352)
  t503 = extract<15:8>(v6352)
  t504 = extract<63:56>(v6465)
  t505 = extract<55:48>(v6465)
  t506 = extract<47:40>(v6465)
  t507 = extract<39:32>(v6465)
  t508 = extract<31:24>(v6465)
  t509 = extract<23:16>(v6465)
  t510 = extract<15:8>(v6465)
  t511 = extract<63:56>(v6544)
  t512 = extract<55:48>(v6544)
  t513 = extract<47:40>(v6544)
  t514 = extract<39:32>(v6544)
  t515 = extract<31:24>(v6544)
  t516 = extract<23:16>(v6544)
  t517 = extract<15:8>(v6544)
  t518 = extract<63:56>(v6760)
  t519 = extract<55:48>(v6760)
  t520 = extract<47:40>(v6760)
  t521 = extract<39:32>(v6760)
  t522 = extract<31:24>(v6760)
  t523 = extract<23:16>(v6760)
  t524 = extract<15:8>(v6760)
  t525 = extract<63:56>(v6792)
  t526 = extract<55:48>(v6792)
  t527 = extract<47:40>(v6792)
  t528 = extract<39:32>(v6792)
  t529 = extract<31:24>(v6792)
  t530 = extract<23:16>(v6792)
  t531 = extract<15:8>(v6792)
  t532 = extract<63:56>(v6790)
  t533 = extract<55:48>(v6790)
  t534 = extract<47:40>(v6790)
  t535 = extract<39:32>(v6790)
  t536 = extract<31:24>(v6790)
  t537 = extract<23:16>(v6790)
  t538 = extract<15:8>(v6790)
  t539 = extract<7:0>(v6956)
  t540 = (0x2 * extract<7:0>(v6956))
  t541 = (0x3 * extract<7:0>(v6956))
  t542 = (0x4 * extract<7:0>(v6956))
  t543 = (0x5 * extract<7:0>(v6956))
  t544 = (0x6 * extract<7:0>(v6956))
  t545 = (0x7 * extract<7:0>(v6956))
  t546 = (0x8 * extract<7:0>(v6956))
  t547 = (0x9 * extract<7:0>(v6956))
  t548 = (0xa * extract<7:0>(v6956))
  t549 = (0xb * extract<7:0>(v6956))
  t550 = (0xc * extract<7:0>(v6956))
  t551 = (0xd * extract<7:0>(v6956))
  t552 = (0xe * extract<7:0>(v6956))
  t553 = (0xf * extract<7:0>(v6956))
  t554 = (0x10 * extract<7:0>(v6956))
  t555 = (0x11 * extract<7:0>(v6956))
  t556 = (0x12 * extract<7:0>(v6956))
  t557 = (0x13 * extract<7:0>(v6956))
  t558 = (0x14 * extract<7:0>(v6956))
  t559 = (0x15 * extract<7:0>(v6956))
  t560 = (0x16 * extract<7:0>(v6956))
  t561 = (0x17 * extract<7:0>(v6956))
  t562 = (0x18 * extract<7:0>(v6956))
  t563 = (0x19 * extract<7:0>(v6956))
  t564 = (0x1a * extract<7:0>(v6956))
  t565 = (0x1b * extract<7:0>(v6956))
  t566 = (0x1c * extract<7:0>(v6956))
  t567 = (0x1d * extract<7:0>(v6956))
  t568 = (0x1e * extract<7:0>(v6956))
  t569 = (0x1f * extract<7:0>(v6956))
  t570 = (0x20 * extract<7:0>(v6956))
  t571 = (0x21 * extract<7:0>(v6956))
  t572 = (0x22 * extract<7:0>(v6956))
  t573 = (0x23 * extract<7:0>(v6956))
  t574 = (0x24 * extract<7:0>(v6956))
  t575 = (0x25 * extract<7:0>(v6956))
  t576 = (0x26 * extract<7:0>(v6956))
  t577 = (0x27 * extract<7:0>(v6956))
  t578 = (0x28 * extract<7:0>(v6956))
  t579 = (0x29 * extract<7:0>(v6956))
  t580 = (0x2a * extract<7:0>(v6956))
  t581 = (0x2b * extract<7:0>(v6956))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142aa630b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141df1aa3: mov rbp, rsp
    rbp = v2770;

    // 0x141df1aad: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141df1ab8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141df1ac1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141df1aca: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141df1ad2: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141df1b11: mov rdi, rsi
    rdi = v2891;

    // 0x141df1b1b: mov rdx, r8
    rdx = v2895;

    // 0x141df1b21: mov rcx, rdx
    rcx = v2899;

    // 0x141df1b24: mov rbx, rdx
    rbx = v2899;

    // 0x141df1b37: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141df1b3f: imul rdx, rdi
    rdx = v2921;

    // 0x141df1b62: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141df1b6e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141df1b7d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141df1b8c: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x141df1b94: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141df1ba3: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141df1baf: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141df1bdd: mov rax, rbx
    rax = v2909;

    // 0x141df1bf4: imul rcx, rdi
    rcx = v3104;

    // 0x141df1c0b: mov rax, rbx
    rax = v2909;

    // 0x141df1c1e: imul rcx, rdi
    rcx = v3164;

    // 0x141df1c71: mov rdi, rax
    rdi = v3263;

    // 0x141df1c7b: sub r8, r9
    r8 = t1;

    // 0x141df1c94: mov r10, rcx
    r10 = v3320;

    // 0x141df1ca7: mov rdx, rcx
    rdx = v3335;

    // 0x141df1caa: mov rsi, rcx
    rsi = v3335;

    // 0x141df1cad: xor rdx, rax
    rdx = v3337;

    // 0x141df1cb4: mov rcx, rdx
    rcx = v3350;

    // 0x141df1cbb: mov r14, rdx
    r14 = v3350;

    // 0x141df1ce4: mov rdi, rsi
    rdi = v3341;

    // 0x141df1ce7: mov rdx, rsi
    rdx = v3341;

    // 0x141df1cea: xor rdx, rax
    rdx = v3403;

    // 0x141df1cf1: mov rcx, rdx
    rcx = v3416;

    // 0x141df1cf8: mov rsi, rdx
    rsi = v3416;

    // 0x141df1d23: mov rsi, rdi
    rsi = v3405;

    // 0x141df1d26: mov rbx, rdi
    rbx = v3405;

    // 0x141df1d2d: xor rsi, rax
    rsi = v3472;

    // 0x141df1d34: mov rcx, rsi
    rcx = v3496;

    // 0x141df1d3b: mov rdi, rsi
    rdi = v3496;

    // 0x141df1d42: shr rdi, cl
    rdi = v3511;

    // 0x141df1d5c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2861;

    // 0x141df1d60: or rdi, r10
    rdi = v3322;

    // 0x141df1d6a: mov r12, rdi
    r12 = v3554;

    // 0x141df1d78: mov rax, r11
    rax = v3578;

    // 0x141df1d7b: sub rax, r9
    rax = t2;

    // 0x141df1d80: or rcx, rdx
    rcx = v3465;

    // 0x141df1d91: mov r8, rbx
    r8 = v3476;

    // 0x141df1d94: xor r8, rdx
    r8 = v3606;

    // 0x141df1d9b: mov rcx, r8
    rcx = v3617;

    // 0x141df1da2: mov r10, r8
    r10 = v3617;

    // 0x141df1db6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3214;

    // 0x141df1dd8: mov r10, qword ptr [rbp - 0x80]
    r10 = v2929;

    // 0x141df1de7: imul rax, r13
    rax = v3582;

    // 0x141df1deb: add r9, rax
    r9 = t3;

    // 0x141df1df2: mov rsi, qword ptr [rbp - 8]
    rsi = v3284;

    // 0x141df1df6: sub rsi, rax
    rsi = t4;

    // 0x141df1e06: mov r8, qword ptr [rbp - 0x88]
    r8 = v2831;

    // 0x141df1e0d: mov rcx, r8
    rcx = v3756;

    // 0x141df1e2b: imul rdx, r13
    rdx = v3778;

    // 0x141df1e75: imul rcx, r13
    rcx = v3857;

    // 0x141df1e89: mov rdx, r8
    rdx = v3756;

    // 0x141df1e96: mov r8, qword ptr [rbp - 0x20]
    r8 = v2893;

    // 0x141df1e9a: imul r11, r8
    r11 = v3925;

    // 0x141df1eac: add rsi, rax
    rsi = v3963;

    // 0x141df1ef1: mov r9, rcx
    r9 = v4040;

    // 0x141df1efe: mov r15, qword ptr [rbp - 0x10]
    r15 = v2979;

    // 0x141df1f02: mov rdi, r15
    rdi = v4052;

    // 0x141df1f05: xor rdi, rax
    rdi = t5;

    // 0x141df1f08: imul rdi, rax
    rdi = t6;

    // 0x141df1f0c: mov rcx, rdi
    rcx = v4063;

    // 0x141df1f0f: shr rcx, 0x3c
    rcx = t7;

    // 0x141df1f13: mov r12, rdi
    r12 = v4063;

    // 0x141df1f16: shr r12, 0x20
    r12 = t8;

    // 0x141df1f1a: shr r12, cl
    r12 = t9;

    // 0x141df1f1d: imul rdx, r8
    rdx = v4022;

    // 0x141df1f28: xor r12, rdi
    r12 = t10;

    // 0x141df1f2b: imul r12, rax
    r12 = t11;

    // 0x141df1f39: mov rdx, r15
    rdx = v4052;

    // 0x141df1f3c: xor rdx, rax
    rdx = t12;

    // 0x141df1f3f: imul rdx, rax
    rdx = t13;

    // 0x141df1f43: mov rcx, rdx
    rcx = v4137;

    // 0x141df1f46: shr rcx, 0x3c
    rcx = t14;

    // 0x141df1f4a: mov r11, rdx
    r11 = v4137;

    // 0x141df1f4d: shr r11, 0x20
    r11 = t15;

    // 0x141df1f51: shr r11, cl
    r11 = t16;

    // 0x141df1f54: xor r11, rdx
    r11 = t17;

    // 0x141df1f57: imul r11, rax
    r11 = t18;

    // 0x141df1f5b: xor r12, r11
    r12 = t19;

    // 0x141df1f68: mov rdi, r15
    rdi = v4052;

    // 0x141df1f6b: xor rdi, rdx
    rdi = t20;

    // 0x141df1f6e: imul rdi, rdx
    rdi = t21;

    // 0x141df1f72: mov rcx, rdi
    rcx = v4195;

    // 0x141df1f75: shr rcx, 0x3c
    rcx = t22;

    // 0x141df1f79: mov rax, rdi
    rax = v4195;

    // 0x141df1f7c: shr rax, 0x20
    rax = t23;

    // 0x141df1f80: shr rax, cl
    rax = t24;

    // 0x141df1f8d: add r9, r12
    r9 = t25;

    // 0x141df1f90: xor rax, rdi
    rax = t26;

    // 0x141df1f93: imul rax, rdx
    rax = t27;

    // 0x141df1f97: xor rax, r11
    rax = t28;

    // 0x141df1fa4: mov rdi, r15
    rdi = v4052;

    // 0x141df1fa7: xor rdi, rdx
    rdi = t29;

    // 0x141df1faa: imul rdi, rdx
    rdi = t30;

    // 0x141df1fae: mov rcx, rdi
    rcx = v4263;

    // 0x141df1fb1: shr rcx, 0x3c
    rcx = t31;

    // 0x141df1fb5: mov r8, rdi
    r8 = v4263;

    // 0x141df1fb8: shr r8, 0x20
    r8 = t32;

    // 0x141df1fbc: shr r8, cl
    r8 = t33;

    // 0x141df1fc9: xor rcx, rax
    rcx = t34;

    // 0x141df1fcc: xor r8, rdi
    r8 = t35;

    // 0x141df1fcf: imul r8, rdx
    r8 = t36;

    // 0x141df1fd3: xor r8, r11
    r8 = t37;

    // 0x141df1fe0: xor rax, r8
    rax = t38;

    // 0x141df1fef: or rax, rcx
    rax = t39;

    // 0x141df1ff2: sete r12b
    r12 = t40;

    // 0x141df2000: mov rdi, r15
    rdi = v4052;

    // 0x141df2003: xor rdi, rax
    rdi = t41;

    // 0x141df2006: imul rdi, rax
    rdi = t42;

    // 0x141df200a: mov rcx, rdi
    rcx = v4364;

    // 0x141df200d: shr rcx, 0x3c
    rcx = t43;

    // 0x141df2011: mov r8, rdi
    r8 = v4364;

    // 0x141df2014: shr r8, 0x20
    r8 = t44;

    // 0x141df2018: shr r8, cl
    r8 = t45;

    // 0x141df201b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3718;

    // 0x141df201f: mov r10, qword ptr [rbp - 8]
    r10 = v3786;

    // 0x141df2027: xor r8, rdi
    r8 = t46;

    // 0x141df202a: imul r8, rax
    r8 = t47;

    // 0x141df202e: xor r8, r11
    r8 = t48;

    // 0x141df2040: sete dil
    rdi = t49;

    // 0x141df204e: mov r8, qword ptr [rbp - 0x60]
    r8 = v3405;

    // 0x141df2052: xor r8, rdx
    r8 = v4441;

    // 0x141df2059: mov rcx, r8
    rcx = v4452;

    // 0x141df2060: mov rax, r8
    rax = v4452;

    // 0x141df206a: and edi, r12d
    rdi = t50;

    // 0x141df207b: imul r9, rdi
    r9 = t51;

    // 0x141df207f: mov r12, qword ptr [rbp - 0x40]
    r12 = v2833;

    // 0x141df2086: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2893;

    // 0x141df209a: sub r8, r9
    r8 = t52;

    // 0x141df209d: imul r8, rcx
    r8 = v4548;

    // 0x141df20a1: add r8, r9
    r8 = t53;

    // 0x141df20a4: sub rax, r8
    rax = t54;

    // 0x141df20b1: mov rdi, r15
    rdi = v4052;

    // 0x141df20b4: xor rdi, rdx
    rdi = t55;

    // 0x141df20b7: imul rdi, rdx
    rdi = t56;

    // 0x141df20bb: mov rcx, rdi
    rcx = v4587;

    // 0x141df20be: shr rcx, 0x3c
    rcx = t57;

    // 0x141df20c2: mov r11, rdi
    r11 = v4587;

    // 0x141df20c5: shr r11, 0x20
    r11 = t58;

    // 0x141df20c9: shr r11, cl
    r11 = t59;

    // 0x141df20d6: add r9, rax
    r9 = t60;

    // 0x141df20d9: xor r11, rdi
    r11 = t61;

    // 0x141df20dc: imul r11, rdx
    r11 = t62;

    // 0x141df20ea: mov rdx, r15
    rdx = v4052;

    // 0x141df20ed: xor rdx, rax
    rdx = t63;

    // 0x141df20f0: imul rdx, rax
    rdx = t64;

    // 0x141df20f4: mov rcx, rdx
    rcx = v4648;

    // 0x141df20f7: shr rcx, 0x3c
    rcx = t65;

    // 0x141df20fb: mov r10, rdx
    r10 = v4648;

    // 0x141df20fe: shr r10, 0x20
    r10 = t66;

    // 0x141df2102: shr r10, cl
    r10 = t67;

    // 0x141df2105: xor r10, rdx
    r10 = t68;

    // 0x141df2108: imul r10, rax
    r10 = t69;

    // 0x141df210c: xor r11, r10
    r11 = t70;

    // 0x141df2119: mov rdx, r15
    rdx = v4052;

    // 0x141df211c: xor rdx, rax
    rdx = t71;

    // 0x141df211f: imul rdx, rax
    rdx = t72;

    // 0x141df2123: mov rcx, rdx
    rcx = v4706;

    // 0x141df2126: shr rcx, 0x3c
    rcx = t73;

    // 0x141df212a: mov rdi, rdx
    rdi = v4706;

    // 0x141df212d: shr rdi, 0x20
    rdi = t74;

    // 0x141df2131: shr rdi, cl
    rdi = t75;

    // 0x141df213e: xor rcx, r11
    rcx = t76;

    // 0x141df2141: xor rdi, rdx
    rdi = t77;

    // 0x141df2144: imul rdi, rax
    rdi = t78;

    // 0x141df2148: xor rdi, r10
    rdi = t79;

    // 0x141df2155: xor rax, rdi
    rax = t80;

    // 0x141df2158: or rax, rcx
    rax = t81;

    // 0x141df2165: mov rdi, r15
    rdi = v4052;

    // 0x141df2168: xor rdi, rdx
    rdi = t82;

    // 0x141df216b: imul rdi, rdx
    rdi = t83;

    // 0x141df216f: mov rcx, rdi
    rcx = v4789;

    // 0x141df2172: shr rcx, 0x3c
    rcx = t84;

    // 0x141df2176: mov r11, rdi
    r11 = v4789;

    // 0x141df2179: shr r11, 0x20
    r11 = t85;

    // 0x141df217d: shr r11, cl
    r11 = t86;

    // 0x141df2180: xor r11, rdi
    r11 = t87;

    // 0x141df2183: imul r11, rdx
    r11 = t88;

    // 0x141df2187: xor r11, r10
    r11 = t89;

    // 0x141df2194: xor rcx, r11
    rcx = t90;

    // 0x141df2197: mov r11, rbx
    r11 = v4526;

    // 0x141df21a1: imul r9, r13
    r9 = v4618;

    // 0x141df21a7: or rcx, rax
    rcx = t91;

    // 0x141df21aa: sete dl
    rdx = t92;

    // 0x141df21b7: mov rbx, r15
    rbx = v4052;

    // 0x141df21ba: xor rbx, rax
    rbx = t93;

    // 0x141df21bd: imul rbx, rax
    rbx = t94;

    // 0x141df21c1: mov rcx, rbx
    rcx = v4896;

    // 0x141df21c4: shr rcx, 0x3c
    rcx = t95;

    // 0x141df21c8: mov rdi, rbx
    rdi = v4896;

    // 0x141df21cb: shr rdi, 0x20
    rdi = t96;

    // 0x141df21cf: shr rdi, cl
    rdi = t97;

    // 0x141df21d2: and edx, r11d
    rdx = t98;

    // 0x141df21d5: mov r14, rdx
    r14 = v4926;

    // 0x141df21dc: xor rdi, rbx
    rdi = t99;

    // 0x141df21df: imul rdi, rax
    rdi = t100;

    // 0x141df21e3: xor rdi, r10
    rdi = t101;

    // 0x141df21ea: add r9, r8
    r9 = t102;

    // 0x141df21ed: mov rax, rdi
    rax = v4957;

    // 0x141df21f0: sub rax, r9
    rax = t103;

    // 0x141df21fd: mov r11, qword ptr [rbp - 0x78]
    r11 = v2818;

    // 0x141df2201: mov r10, r11
    r10 = v4995;

    // 0x141df2204: xor r10, rdi
    r10 = t104;

    // 0x141df2207: imul r10, rdi
    r10 = t105;

    // 0x141df220b: mov rcx, r10
    rcx = v5006;

    // 0x141df220e: shr rcx, 0x3c
    rcx = t106;

    // 0x141df2212: mov rdx, r10
    rdx = v5006;

    // 0x141df2215: shr rdx, 0x20
    rdx = t107;

    // 0x141df2219: shr rdx, cl
    rdx = t108;

    // 0x141df2226: add r8, rax
    r8 = t109;

    // 0x141df2229: xor rdx, r10
    rdx = t110;

    // 0x141df222c: imul rdx, rdi
    rdx = t111;

    // 0x141df223a: mov rdi, r11
    rdi = v4995;

    // 0x141df223d: mov rbx, r11
    rbx = v4995;

    // 0x141df2240: xor rdi, rax
    rdi = t112;

    // 0x141df2243: imul rdi, rax
    rdi = t113;

    // 0x141df2247: mov rcx, rdi
    rcx = v5069;

    // 0x141df224a: shr rcx, 0x3c
    rcx = t114;

    // 0x141df224e: mov r10, rdi
    r10 = v5069;

    // 0x141df2251: shr r10, 0x20
    r10 = t115;

    // 0x141df2255: shr r10, cl
    r10 = t116;

    // 0x141df2258: xor r10, rdi
    r10 = t117;

    // 0x141df225b: imul r10, rax
    r10 = t118;

    // 0x141df225f: xor rdx, r10
    rdx = t119;

    // 0x141df226c: xor rax, rdx
    rax = t120;

    // 0x141df2279: xor r11, rdi
    r11 = t121;

    // 0x141df227c: imul r11, rdi
    r11 = t122;

    // 0x141df2280: mov rcx, r11
    rcx = v5134;

    // 0x141df2283: shr rcx, 0x3c
    rcx = t123;

    // 0x141df2287: mov rdx, r11
    rdx = v5134;

    // 0x141df228a: shr rdx, 0x20
    rdx = t124;

    // 0x141df228e: shr rdx, cl
    rdx = t125;

    // 0x141df2291: xor rdx, r11
    rdx = t126;

    // 0x141df2294: imul rdx, rdi
    rdx = t127;

    // 0x141df2298: xor rdx, r10
    rdx = t128;

    // 0x141df22a5: mov r11, rbx
    r11 = v5060;

    // 0x141df22a8: mov r13, rbx
    r13 = v5060;

    // 0x141df22ab: xor r11, rdi
    r11 = t129;

    // 0x141df22ae: imul r11, rdi
    r11 = t130;

    // 0x141df22b2: mov rcx, r11
    rcx = v5194;

    // 0x141df22b5: shr rcx, 0x3c
    rcx = t131;

    // 0x141df22b9: mov rbx, r11
    rbx = v5194;

    // 0x141df22bc: shr rbx, 0x20
    rbx = t132;

    // 0x141df22c0: shr rbx, cl
    rbx = t133;

    // 0x141df22cd: xor rcx, rdx
    rcx = t134;

    // 0x141df22d0: or rcx, rax
    rcx = t135;

    // 0x141df22d3: xor rbx, r11
    rbx = t136;

    // 0x141df22d6: imul rbx, rdi
    rbx = t137;

    // 0x141df22da: xor rbx, r10
    rbx = t138;

    // 0x141df22e7: xor rdx, rbx
    rdx = t139;

    // 0x141df22ea: imul r8, r14
    r8 = t140;

    // 0x141df22ee: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3320;

    // 0x141df22f4: mov r15, r12
    r15 = v4522;

    // 0x141df22fa: lea rax, [r9 + r8]
    rax = t141;

    // 0x141df2308: sub r11, rax
    r11 = t142;

    // 0x141df2319: or rdx, rcx
    rdx = t143;

    // 0x141df231c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3823;

    // 0x141df2320: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3865;

    // 0x141df232c: sete r12b
    r12 = t144;

    // 0x141df233a: mov r14, r13
    r14 = v5185;

    // 0x141df233d: xor r14, rbx
    r14 = t145;

    // 0x141df2340: imul r14, rbx
    r14 = t146;

    // 0x141df2344: mov rcx, r14
    rcx = v5356;

    // 0x141df2347: shr rcx, 0x3c
    rcx = t147;

    // 0x141df234b: mov rdx, r14
    rdx = v5356;

    // 0x141df234e: shr rdx, 0x20
    rdx = t148;

    // 0x141df2352: shr rdx, cl
    rdx = t149;

    // 0x141df235f: mov r13, qword ptr [rbp - 0x48]
    r13 = v4096;

    // 0x141df236a: xor rdx, r14
    rdx = t150;

    // 0x141df236d: imul rdx, rbx
    rdx = t151;

    // 0x141df2371: xor rdx, r10
    rdx = t152;

    // 0x141df2374: mov rcx, rdx
    rcx = v5418;

    // 0x141df2377: sub rcx, r9
    rcx = t153;

    // 0x141df237a: sub rcx, r8
    rcx = t154;

    // 0x141df237d: sub rcx, r11
    rcx = v5435;

    // 0x141df238a: add rsi, rcx
    rsi = t155;

    // 0x141df238d: add rax, qword ptr [rbp - 0x98]
    rax = t156;

    // 0x141df2394: add rax, r11
    rax = v5461;

    // 0x141df23a1: add rcx, rax
    rcx = t157;

    // 0x141df23a8: add rcx, rsi
    rcx = v5479;

    // 0x141df23ab: mov r14, rcx
    r14 = v5491;

    // 0x141df23b2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4528;

    // 0x141df23b6: mov rax, rdi
    rax = v5512;

    // 0x141df23b9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2805;

    // 0x141df23bd: imul rax, rcx
    rax = v5516;

    // 0x141df23cb: imul r11, rax
    r11 = t158;

    // 0x141df23d9: imul r13, rax
    r13 = t159;

    // 0x141df23dd: add r11, rcx
    r11 = t160;

    // 0x141df23e0: mov rbx, r13
    rbx = v5530;

    // 0x141df23e3: sub rbx, rcx
    rbx = t161;

    // 0x141df23f0: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3033;

    // 0x141df23f4: and rcx, rsi
    rcx = t162;

    // 0x141df23f7: add rcx, rcx
    rcx = t163;

    // 0x141df2404: lea rax, [rsi + r8]
    rax = t164;

    // 0x141df2408: mov r9, rax
    r9 = v5573;

    // 0x141df240b: sub rax, rcx
    rax = t165;

    // 0x141df2418: and r9, rcx
    r9 = t166;

    // 0x141df241b: mov r10, rsi
    r10 = v5554;

    // 0x141df241e: shr r10, 0x26
    r10 = t167;

    // 0x141df2422: shr rsi, 0x25
    rsi = t168;

    // 0x141df2426: and esi, 0x22ec291
    rsi = t169;

    // 0x141df242f: adc r10d, 0
    r10 = t170;

    // 0x141df2433: and rax, rcx
    rax = t171;

    // 0x141df2439: sbb r10d, esi
    r10 = t172;

    // 0x141df243c: add r10d, 0x3176148
    r10 = t173;

    // 0x141df2443: shl r10, 0x26
    r10 = t174;

    // 0x141df2447: or r10, rax
    r10 = t175;

    // 0x141df2454: mov rax, r15
    rax = v5274;

    // 0x141df2497: or r9, qword ptr [rbp - 0x38]
    r9 = v2861;

    // 0x141df24a5: add r8, rdx
    r8 = t176;

    // 0x141df24a8: mov rax, rdi
    rax = v5512;

    // 0x141df24ab: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5295;

    // 0x141df24af: or rdi, rcx
    rdi = v5512;

    // 0x141df24b2: or rdi, r12
    rdi = v5785;

    // 0x141df24b5: or r9, rcx
    r9 = v5783;

    // 0x141df24b8: or r9, r12
    r9 = v5400;

    // 0x141df24c3: or r12, rcx
    r12 = v5783;

    // 0x141df24c6: mov r8, r12
    r8 = v5828;

    // 0x141df24d7: mov rdx, qword ptr [rbp - 8]
    rdx = v4482;

    // 0x141df24db: imul r12, rdx
    r12 = t177;

    // 0x141df24e9: add rcx, r12
    rcx = t178;

    // 0x141df24ec: imul rcx, rax
    rcx = v5858;

    // 0x141df24f4: add rbx, r10
    rbx = t179;

    // 0x141df24f7: sub r12, rcx
    r12 = t180;

    // 0x141df2504: add rax, r12
    rax = t181;

    // 0x141df2507: mov r15, qword ptr [rbp - 0x60]
    r15 = v4847;

    // 0x141df250b: imul rax, r15
    rax = v5899;

    // 0x141df2513: or r15, qword ptr [rbp - 0x20]
    r15 = t182;

    // 0x141df2517: imul rbx, r15
    rbx = t183;

    // 0x141df251b: add r11, rbx
    r11 = t184;

    // 0x141df251e: sub r13, rbx
    r13 = t185;

    // 0x141df2525: add r13, r11
    r13 = v5935;

    // 0x141df2528: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2673;

    // 0x141df2536: mov r14, qword ptr [rbp - 0x88]
    r14 = v2831;

    // 0x141df253d: mov rax, qword ptr [rbp - 0x78]
    rax = v2818;

    // 0x141df2541: sub rax, r14
    rax = t186;

    // 0x141df2544: sub rax, rsi
    rax = t187;

    // 0x141df2551: add r13, rax
    r13 = t188;

    // 0x141df2571: mov rax, qword ptr [rbp - 0xb8]
    rax = v2953;

    // 0x141df2578: add rax, rbx
    rax = v6037;

    // 0x141df257b: add rbx, qword ptr [rbp - 0x80]
    rbx = v6037;

    // 0x141df257f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3235;

    // 0x141df258c: or rdi, r15
    rdi = t189;

    // 0x141df258f: imul rax, rdx
    rax = t190;

    // 0x141df2593: sub rbx, rax
    rbx = t191;

    // 0x141df2596: mov rsi, rax
    rsi = v6088;

    // 0x141df2599: imul rbx, rdi
    rbx = t192;

    // 0x141df259d: mov r8, rdi
    r8 = v6081;

    // 0x141df25a0: or r8, rdx
    r8 = t193;

    // 0x141df25a3: imul r13, r8
    r13 = t194;

    // 0x141df25a7: add rcx, r13
    rcx = t195;

    // 0x141df25ae: or r9, r15
    r9 = v5924;

    // 0x141df25bb: imul rax, r9
    rax = t196;

    // 0x141df25c9: add rdx, rax
    rdx = t197;

    // 0x141df25cc: imul rdx, r14
    rdx = t198;

    // 0x141df25d7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3005;

    // 0x141df25de: sub rcx, r14
    rcx = t199;

    // 0x141df25e1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5695;

    // 0x141df25e5: sub rcx, rdi
    rcx = t200;

    // 0x141df25f2: add rax, rcx
    rax = t201;

    // 0x141df25f5: imul rax, r8
    rax = t202;

    // 0x141df2609: add rcx, rax
    rcx = t203;

    // 0x141df2613: add rsi, qword ptr [rbp - 0xa8]
    rsi = t204;

    // 0x141df261a: add rsi, rbx
    rsi = t205;

    // 0x141df2624: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3020;

    // 0x141df262b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5715;

    // 0x141df262f: sub rdx, rcx
    rdx = t206;

    // 0x141df263c: add rax, rdx
    rax = t207;

    // 0x141df263f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4528;

    // 0x141df2643: imul rax, rdx
    rax = v6288;

    // 0x141df2647: add rcx, rax
    rcx = t208;

    // 0x141df264a: sub r10, rcx
    r10 = t209;

    // 0x141df264d: imul r10, r15
    r10 = t210;

    // 0x141df2651: add rcx, r10
    rcx = t211;

    // 0x141df2654: add r10, rax
    r10 = t212;

    // 0x141df2657: neg r10
    r10 = t213;

    // 0x141df265a: mov r9, qword ptr [rbp - 0x40]
    r9 = v5828;

    // 0x141df2662: add r10, rcx
    r10 = v6322;

    // 0x141df266c: mov rax, rdx
    rax = v6296;

    // 0x141df267d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3046;

    // 0x141df2684: imul rdx, r14
    rdx = t214;

    // 0x141df2688: imul rax, r14
    rax = v6377;

    // 0x141df2696: mov rbx, rax
    rbx = v6383;

    // 0x141df2699: imul rbx, rsi
    rbx = t215;

    // 0x141df269d: add rbx, rdx
    rbx = t216;

    // 0x141df26a0: imul rax, rcx
    rax = t217;

    // 0x141df26a8: imul rcx, r14
    rcx = t218;

    // 0x141df26ac: add rcx, rax
    rcx = t219;

    // 0x141df26af: add rcx, qword ptr [rbp - 0x58]
    rcx = v6413;

    // 0x141df26b3: imul rcx, r15
    rcx = t220;

    // 0x141df26b7: imul r14, rsi
    r14 = t221;

    // 0x141df26bb: add r14, rax
    r14 = t222;

    // 0x141df26be: add rbx, rcx
    rbx = t223;

    // 0x141df26c1: sub r14, rcx
    r14 = t224;

    // 0x141df26c8: add r14, rbx
    r14 = v6445;

    // 0x141df26dc: add rax, qword ptr [rbp - 0x18]
    rax = t225;

    // 0x141df26e0: mov r8, qword ptr [rbp - 0x20]
    r8 = v4926;

    // 0x141df26e4: imul rax, r8
    rax = t226;

    // 0x141df26e8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2792;

    // 0x141df26ef: add rax, rsi
    rax = t227;

    // 0x141df26f2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5735;

    // 0x141df26f6: sub rdx, rax
    rdx = t228;

    // 0x141df2703: add rcx, rdx
    rcx = t229;

    // 0x141df2710: add rdx, rax
    rdx = t230;

    // 0x141df2717: add rdx, rcx
    rdx = v6532;

    // 0x141df2721: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2992;

    // 0x141df2738: add rax, qword ptr [rbp - 0x38]
    rax = v6575;

    // 0x141df274d: imul rax, qword ptr [rbp - 8]
    rax = t231;

    // 0x141df2752: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5909;

    // 0x141df2756: sub r12, rsi
    r12 = t232;

    // 0x141df2763: add rcx, r12
    rcx = t233;

    // 0x141df2766: imul rcx, r8
    rcx = t234;

    // 0x141df276a: sub r12, rcx
    r12 = t235;

    // 0x141df2777: add rdx, r12
    rdx = t236;

    // 0x141df277e: add rax, rdi
    rax = t237;

    // 0x141df2781: add rax, qword ptr [rbp - 0x50]
    rax = t238;

    // 0x141df2785: add rax, rsi
    rax = t239;

    // 0x141df2788: add rax, rcx
    rax = t240;

    // 0x141df278b: add rax, rdx
    rax = v6678;

    // 0x141df2798: add rcx, rax
    rcx = t241;

    // 0x141df279b: add rcx, qword ptr [rbp - 0x48]
    rcx = t242;

    // 0x141df279f: mov r12, r11
    r12 = v5963;

    // 0x141df27a9: pop rbp
    rbp = v2057;

    // 0x1403f1f8c: mov rsp, r12
    rsp = v6712;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5955;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6119;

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
    r9 = v6228;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6255;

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
    rbx = v6352;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6465;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v6796;

    // 0x1401b0888: mov rdi, rcx
    rdi = v6740;

    // 0x1401b0895: mov rdx, rcx
    rdx = v6740;

    // 0x1401b0898: imul rdx, rax
    rdx = t243;

    // 0x1401b089c: mov rbx, rdx
    rbx = v6870;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t244;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v6870;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t245;

    // 0x1401b08aa: shr rbx, cl
    rbx = t246;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t247;

    // 0x1401b08b0: imul rbx, rax
    rbx = t248;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t249;

    // 0x1401b08c1: imul rax, rbx
    rax = t250;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t251;

    // 0x1401b08d2: xor rcx, rax
    rcx = t252;

    // 0x1401b08df: imul rax, rbx
    rax = t253;

    // 0x1401b08ed: xor r8, rax
    r8 = t254;

    // 0x1401b08fa: imul rax, rbx
    rax = t255;

    // 0x1401b0905: sub r9, rax
    r9 = t256;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t257;
    *(uint8_t*)0x7fff001fee4e = t258;
    *(uint8_t*)0x7fff001fee4d = t259;
    *(uint8_t*)0x7fff001fee4c = t260;
    *(uint8_t*)0x7fff001fee4b = t261;
    *(uint8_t*)0x7fff001fee4a = t262;
    *(uint8_t*)0x7fff001fee49 = t263;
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
    *(uint8_t*)0x7fff001fee77 = t264;
    *(uint8_t*)0x7fff001fee76 = t265;
    *(uint8_t*)0x7fff001fee75 = t266;
    *(uint8_t*)0x7fff001fee74 = t267;
    *(uint8_t*)0x7fff001fee73 = t268;
    *(uint8_t*)0x7fff001fee72 = t269;
    *(uint8_t*)0x7fff001fee71 = t270;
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
    *(uint8_t*)0x7fff001fee97 = t271;
    *(uint8_t*)0x7fff001fee96 = t272;
    *(uint8_t*)0x7fff001fee95 = t273;
    *(uint8_t*)0x7fff001fee94 = t274;
    *(uint8_t*)0x7fff001fee93 = t275;
    *(uint8_t*)0x7fff001fee92 = t276;
    *(uint8_t*)0x7fff001fee91 = t277;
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
    *(uint8_t*)0x7fff001feecf = t278;
    *(uint8_t*)0x7fff001feece = t279;
    *(uint8_t*)0x7fff001feecd = t280;
    *(uint8_t*)0x7fff001feecc = t281;
    *(uint8_t*)0x7fff001feecb = t282;
    *(uint8_t*)0x7fff001feeca = t283;
    *(uint8_t*)0x7fff001feec9 = t284;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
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
    *(uint8_t*)0x7fff001fef2f = t292;
    *(uint8_t*)0x7fff001fef2e = t293;
    *(uint8_t*)0x7fff001fef2d = t294;
    *(uint8_t*)0x7fff001fef2c = t295;
    *(uint8_t*)0x7fff001fef2b = t296;
    *(uint8_t*)0x7fff001fef2a = t297;
    *(uint8_t*)0x7fff001fef29 = t298;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t299;
    *(uint8_t*)0x7fff001fef3e = t300;
    *(uint8_t*)0x7fff001fef3d = t301;
    *(uint8_t*)0x7fff001fef3c = t302;
    *(uint8_t*)0x7fff001fef3b = t303;
    *(uint8_t*)0x7fff001fef3a = t304;
    *(uint8_t*)0x7fff001fef39 = t305;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t306;
    *(uint8_t*)0x7fff001fef46 = t307;
    *(uint8_t*)0x7fff001fef45 = t308;
    *(uint8_t*)0x7fff001fef44 = t309;
    *(uint8_t*)0x7fff001fef43 = t310;
    *(uint8_t*)0x7fff001fef42 = t311;
    *(uint8_t*)0x7fff001fef41 = t312;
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
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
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
    *(uint8_t*)0x7fff001fef97 = t320;
    *(uint8_t*)0x7fff001fef96 = t321;
    *(uint8_t*)0x7fff001fef95 = t322;
    *(uint8_t*)0x7fff001fef94 = t323;
    *(uint8_t*)0x7fff001fef93 = t324;
    *(uint8_t*)0x7fff001fef92 = t325;
    *(uint8_t*)0x7fff001fef91 = t326;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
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
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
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

    // 0x1403fa473: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142aa631c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142aa632d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141df1aa2: push rbp
    *(uint8_t*)0x7fff001fee37 = t313;
    *(uint8_t*)0x7fff001fee36 = t314;
    *(uint8_t*)0x7fff001fee35 = t315;
    *(uint8_t*)0x7fff001fee34 = t316;
    *(uint8_t*)0x7fff001fee33 = t317;
    *(uint8_t*)0x7fff001fee32 = t318;
    *(uint8_t*)0x7fff001fee31 = t319;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141df1ab1: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x26;
    *(uint8_t*)0x7fff001fed9e = 0xd1;
    *(uint8_t*)0x7fff001fed9d = 0xa1;
    *(uint8_t*)0x7fff001fed9c = 0x30;
    *(uint8_t*)0x7fff001fed9b = 0x7c;
    *(uint8_t*)0x7fff001fed9a = 0x39;
    *(uint8_t*)0x7fff001fed99 = 0x1c;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141df1abd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t341;
    *(uint8_t*)0x7fff001fedc6 = t342;
    *(uint8_t*)0x7fff001fedc5 = t343;
    *(uint8_t*)0x7fff001fedc4 = t344;
    *(uint8_t*)0x7fff001fedc3 = t345;
    *(uint8_t*)0x7fff001fedc2 = t346;
    *(uint8_t*)0x7fff001fedc1 = t347;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x141df1ac6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t348;
    *(uint8_t*)0x7fff001fedbe = t349;
    *(uint8_t*)0x7fff001fedbd = t350;
    *(uint8_t*)0x7fff001fedbc = t351;
    *(uint8_t*)0x7fff001fedbb = t352;
    *(uint8_t*)0x7fff001fedba = t353;
    *(uint8_t*)0x7fff001fedb9 = t354;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x141df1af3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8020f330a40c9c5;

    // 0x141df1afa: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2861;

    // 0x141df1b0a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8020f330a40c9c6;

    // 0x141df1b57: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2953;

    // 0x141df1b5e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2929;

    // 0x141df1b6a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
    *(uint64_t*)0x7fff001fee20 = v2979;

    // 0x141df1b76: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2992;

    // 0x141df1b85: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t362;
    *(uint8_t*)0x7fff001fed76 = t363;
    *(uint8_t*)0x7fff001fed75 = t364;
    *(uint8_t*)0x7fff001fed74 = t365;
    *(uint8_t*)0x7fff001fed73 = t366;
    *(uint8_t*)0x7fff001fed72 = t367;
    *(uint8_t*)0x7fff001fed71 = t368;
    *(uint64_t*)0x7fff001fed70 = v3005;

    // 0x141df1b9c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t369;
    *(uint8_t*)0x7fff001fed6e = t370;
    *(uint8_t*)0x7fff001fed6d = t371;
    *(uint8_t*)0x7fff001fed6c = t372;
    *(uint8_t*)0x7fff001fed6b = t373;
    *(uint8_t*)0x7fff001fed6a = t374;
    *(uint8_t*)0x7fff001fed69 = t375;
    *(uint64_t*)0x7fff001fed68 = v3020;

    // 0x141df1bab: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t376;
    *(uint8_t*)0x7fff001fedce = t377;
    *(uint8_t*)0x7fff001fedcd = t378;
    *(uint8_t*)0x7fff001fedcc = t379;
    *(uint8_t*)0x7fff001fedcb = t380;
    *(uint8_t*)0x7fff001fedca = t381;
    *(uint8_t*)0x7fff001fedc9 = t382;
    *(uint64_t*)0x7fff001fedc8 = v3033;

    // 0x141df1bb7: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t383;
    *(uint8_t*)0x7fff001fed66 = t384;
    *(uint8_t*)0x7fff001fed65 = t385;
    *(uint8_t*)0x7fff001fed64 = t386;
    *(uint8_t*)0x7fff001fed63 = t387;
    *(uint8_t*)0x7fff001fed62 = t388;
    *(uint8_t*)0x7fff001fed61 = t389;
    *(uint64_t*)0x7fff001fed60 = v3046;

    // 0x141df1bc8: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed58 = v2953;

    // 0x141df1bd9: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2909;

    // 0x141df1bf0: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2893;

    // 0x141df1c22: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x141df1c49: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3214;

    // 0x141df1c5a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x8a;
    *(uint8_t*)0x7fff001fed86 = 0x1;
    *(uint8_t*)0x7fff001fed85 = 0x7b;
    *(uint8_t*)0x7fff001fed84 = 0xb2;
    *(uint8_t*)0x7fff001fed83 = 0x31;
    *(uint8_t*)0x7fff001fed82 = 0xcc;
    *(uint8_t*)0x7fff001fed81 = 0x97;
    *(uint64_t*)0x7fff001fed80 = v3235;

    // 0x141df1c74: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x16;
    *(uint8_t*)0x7fff001fed8e = 0xea;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0x3b;
    *(uint8_t*)0x7fff001fed8b = 0xf4;
    *(uint8_t*)0x7fff001fed8a = 0xcb;
    *(uint8_t*)0x7fff001fed89 = 0x30;
    *(uint64_t*)0x7fff001fed88 = v3263;

    // 0x141df1c7e: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t390;
    *(uint8_t*)0x7fff001fee2e = t391;
    *(uint8_t*)0x7fff001fee2d = t392;
    *(uint8_t*)0x7fff001fee2c = t393;
    *(uint8_t*)0x7fff001fee2b = t394;
    *(uint8_t*)0x7fff001fee2a = t395;
    *(uint8_t*)0x7fff001fee29 = t396;
    *(uint64_t*)0x7fff001fee28 = v3284;

    // 0x141df1c8e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdfed723baaf17c64;

    // 0x141df1c97: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3320;

    // 0x141df1ccf: mov qword ptr [rcx + r11], rdi
    *(uint64_t*)0x7fff001fed58 = v3271;

    // 0x141df1d29: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3405;

    // 0x141df1d63: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x141df1dba: mov qword ptr [rcx + r13], rbx
    *(uint8_t*)0x7fff001fed5f = 0xb7;
    *(uint8_t*)0x7fff001fed5e = 0xa;
    *(uint8_t*)0x7fff001fed5d = 0x5;
    *(uint8_t*)0x7fff001fed5c = 0x46;
    *(uint8_t*)0x7fff001fed5b = 0xf4;
    *(uint8_t*)0x7fff001fed5a = 0xa2;
    *(uint8_t*)0x7fff001fed59 = 0x3f;
    *(uint64_t*)0x7fff001fed58 = v3648;

    // 0x141df1dd5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141df1ddc: mov dword ptr [r12 + r9], r10d
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x141df1dee: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t397;
    *(uint8_t*)0x7fff001fee1e = t398;
    *(uint8_t*)0x7fff001fee1d = t399;
    *(uint8_t*)0x7fff001fee1c = t400;
    *(uint8_t*)0x7fff001fee1b = t401;
    *(uint8_t*)0x7fff001fee1a = t402;
    *(uint8_t*)0x7fff001fee19 = t403;
    *(uint64_t*)0x7fff001fee18 = v3718;

    // 0x141df1e27: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3786;

    // 0x141df1e40: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3823;

    // 0x141df1e64: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3865;

    // 0x141df1eb9: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x141df1f24: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4096;

    // 0x141df2023: mov dword ptr [r10 + rcx], edx
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x40000000;

    // 0x141df203d: cmp r8, rax
    *(bytes<0>*)<sym> = t404;

    // 0x141df206a: and edi, r12d
    *(bytes<0>*)<sym> = t405;

    // 0x141df206d: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t406;
    *(uint8_t*)0x7fff001fee2e = t407;
    *(uint8_t*)0x7fff001fee2d = t408;
    *(uint8_t*)0x7fff001fee2c = t409;
    *(uint8_t*)0x7fff001fee2b = t410;
    *(uint8_t*)0x7fff001fee2a = t411;
    *(uint8_t*)0x7fff001fee29 = t412;
    *(uint64_t*)0x7fff001fee28 = v4482;

    // 0x141df208c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4528;

    // 0x141df219d: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4847;

    // 0x141df21d2: and edx, r11d
    *(bytes<0>*)<sym> = t413;

    // 0x141df21d8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t414;
    *(uint8_t*)0x7fff001fee16 = t415;
    *(uint8_t*)0x7fff001fee15 = t416;
    *(uint8_t*)0x7fff001fee14 = t417;
    *(uint8_t*)0x7fff001fee13 = t418;
    *(uint8_t*)0x7fff001fee12 = t419;
    *(uint8_t*)0x7fff001fee11 = t420;
    *(uint64_t*)0x7fff001fee10 = v4926;

    // 0x141df21e6: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t421;
    *(uint8_t*)0x7fff001fee1e = t422;
    *(uint8_t*)0x7fff001fee1d = t423;
    *(uint8_t*)0x7fff001fee1c = t424;
    *(uint8_t*)0x7fff001fee1b = t425;
    *(uint8_t*)0x7fff001fee1a = t426;
    *(uint8_t*)0x7fff001fee19 = t427;
    *(uint64_t*)0x7fff001fee18 = v4957;

    // 0x141df230e: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5295;

    // 0x141df2328: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5330;

    // 0x141df2363: mov qword ptr [rcx + rsi], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5387;

    // 0x141df23ae: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t428;
    *(uint8_t*)0x7fff001fedee = t429;
    *(uint8_t*)0x7fff001feded = t430;
    *(uint8_t*)0x7fff001fedec = t431;
    *(uint8_t*)0x7fff001fedeb = t432;
    *(uint8_t*)0x7fff001fedea = t433;
    *(uint8_t*)0x7fff001fede9 = t434;
    *(uint64_t*)0x7fff001fede8 = v5491;

    // 0x141df2426: and esi, 0x22ec291
    *(bytes<0>*)<sym> = t435;

    // 0x141df242c: cmp r9, r8
    *(bytes<0>*)<sym> = t436;

    // 0x141df242f: adc r10d, 0
    *(bytes<0>*)<sym> = t437;

    // 0x141df2436: cmp r9, rax
    *(bytes<0>*)<sym> = t438;

    // 0x141df2439: sbb r10d, esi
    *(bytes<0>*)<sym> = t439;

    // 0x141df243c: add r10d, 0x3176148
    *(bytes<0>*)<sym> = t440;

    // 0x141df2467: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xc4;
    *(uint8_t*)0x7fff001fee06 = 0xfe;
    *(uint8_t*)0x7fff001fee05 = 0x2f;
    *(uint8_t*)0x7fff001fee04 = 0xd9;
    *(uint8_t*)0x7fff001fee03 = 0x52;
    *(uint8_t*)0x7fff001fee02 = 0x7d;
    *(uint8_t*)0x7fff001fee01 = 0x73;
    *(uint64_t*)0x7fff001fee00 = v5695;

    // 0x141df2478: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xb1;
    *(uint8_t*)0x7fff001fedc6 = 0xef;
    *(uint8_t*)0x7fff001fedc5 = 0x5b;
    *(uint8_t*)0x7fff001fedc4 = 0xdb;
    *(uint8_t*)0x7fff001fedc3 = 0x5d;
    *(uint8_t*)0x7fff001fedc2 = 0x91;
    *(uint8_t*)0x7fff001fedc1 = 0xc3;
    *(uint64_t*)0x7fff001fedc0 = v5715;

    // 0x141df2489: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xe4;
    *(uint8_t*)0x7fff001fedce = 0x7b;
    *(uint8_t*)0x7fff001fedcd = 0xd0;
    *(uint8_t*)0x7fff001fedcc = 0x9d;
    *(uint8_t*)0x7fff001fedcb = 0x7b;
    *(uint8_t*)0x7fff001fedca = 0xeb;
    *(uint8_t*)0x7fff001fedc9 = 0xc6;
    *(uint64_t*)0x7fff001fedc8 = v5735;

    // 0x141df24bf: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5813;

    // 0x141df24c9: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5828;

    // 0x141df24f0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t441;
    *(uint8_t*)0x7fff001fede6 = t442;
    *(uint8_t*)0x7fff001fede5 = t443;
    *(uint8_t*)0x7fff001fede4 = t444;
    *(uint8_t*)0x7fff001fede3 = t445;
    *(uint8_t*)0x7fff001fede2 = t446;
    *(uint8_t*)0x7fff001fede1 = t447;
    *(uint64_t*)0x7fff001fede0 = v5866;

    // 0x141df250f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t448;
    *(uint8_t*)0x7fff001fee26 = t449;
    *(uint8_t*)0x7fff001fee25 = t450;
    *(uint8_t*)0x7fff001fee24 = t451;
    *(uint8_t*)0x7fff001fee23 = t452;
    *(uint8_t*)0x7fff001fee22 = t453;
    *(uint8_t*)0x7fff001fee21 = t454;
    *(uint64_t*)0x7fff001fee20 = v5909;

    // 0x141df252f: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t455;
    *(uint8_t*)0x7fff001fee46 = t456;
    *(uint8_t*)0x7fff001fee45 = t457;
    *(uint8_t*)0x7fff001fee44 = t458;
    *(uint8_t*)0x7fff001fee43 = t459;
    *(uint8_t*)0x7fff001fee42 = t460;
    *(uint8_t*)0x7fff001fee41 = t461;
    *(uint64_t*)0x7fff001fee40 = v5499;

    // 0x141df2532: mov qword ptr [r11 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t462;
    *(uint8_t*)0x7fff001fee4e = t463;
    *(uint8_t*)0x7fff001fee4d = t464;
    *(uint8_t*)0x7fff001fee4c = t465;
    *(uint8_t*)0x7fff001fee4b = t466;
    *(uint8_t*)0x7fff001fee4a = t467;
    *(uint8_t*)0x7fff001fee49 = t468;
    *(uint64_t*)0x7fff001fee48 = v5955;

    // 0x141df25aa: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t469;
    *(uint8_t*)0x7fff001fee76 = t470;
    *(uint8_t*)0x7fff001fee75 = t471;
    *(uint8_t*)0x7fff001fee74 = t472;
    *(uint8_t*)0x7fff001fee73 = t473;
    *(uint8_t*)0x7fff001fee72 = t474;
    *(uint8_t*)0x7fff001fee71 = t475;
    *(uint64_t*)0x7fff001fee70 = v6119;

    // 0x141df25d0: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t476;
    *(uint8_t*)0x7fff001feeee = t477;
    *(uint8_t*)0x7fff001feeed = t478;
    *(uint8_t*)0x7fff001feeec = t479;
    *(uint8_t*)0x7fff001feeeb = t480;
    *(uint8_t*)0x7fff001feeea = t481;
    *(uint8_t*)0x7fff001feee9 = t482;
    *(uint64_t*)0x7fff001feee8 = v6161;

    // 0x141df260c: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t483;
    *(uint8_t*)0x7fff001fef2e = t484;
    *(uint8_t*)0x7fff001fef2d = t485;
    *(uint8_t*)0x7fff001fef2c = t486;
    *(uint8_t*)0x7fff001fef2b = t487;
    *(uint8_t*)0x7fff001fef2a = t488;
    *(uint8_t*)0x7fff001fef29 = t489;
    *(uint64_t*)0x7fff001fef28 = v6228;

    // 0x141df261d: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t490;
    *(uint8_t*)0x7fff001fef36 = t491;
    *(uint8_t*)0x7fff001fef35 = t492;
    *(uint8_t*)0x7fff001fef34 = t493;
    *(uint8_t*)0x7fff001fef33 = t494;
    *(uint8_t*)0x7fff001fef32 = t495;
    *(uint8_t*)0x7fff001fef31 = t496;
    *(uint64_t*)0x7fff001fef30 = v6255;

    // 0x141df2665: mov qword ptr [r11 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t497;
    *(uint8_t*)0x7fff001fef96 = t498;
    *(uint8_t*)0x7fff001fef95 = t499;
    *(uint8_t*)0x7fff001fef94 = t500;
    *(uint8_t*)0x7fff001fef93 = t501;
    *(uint8_t*)0x7fff001fef92 = t502;
    *(uint8_t*)0x7fff001fef91 = t503;
    *(uint64_t*)0x7fff001fef90 = v6352;

    // 0x141df26cb: mov qword ptr [r11 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t504;
    *(uint8_t*)0x7fff001fefb6 = t505;
    *(uint8_t*)0x7fff001fefb5 = t506;
    *(uint8_t*)0x7fff001fefb4 = t507;
    *(uint8_t*)0x7fff001fefb3 = t508;
    *(uint8_t*)0x7fff001fefb2 = t509;
    *(uint8_t*)0x7fff001fefb1 = t510;
    *(uint64_t*)0x7fff001fefb0 = v6465;

    // 0x141df271a: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t511;
    *(uint8_t*)0x7fff001fefde = t512;
    *(uint8_t*)0x7fff001fefdd = t513;
    *(uint8_t*)0x7fff001fefdc = t514;
    *(uint8_t*)0x7fff001fefdb = t515;
    *(uint8_t*)0x7fff001fefda = t516;
    *(uint8_t*)0x7fff001fefd9 = t517;
    *(uint64_t*)0x7fff001fefd8 = v6544;

    // 0x141df273c: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6583;

    // 0x1403f1f8f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x1f;
    *(uint64_t*)0x7fff001fee38 = 0x1403f1f94;

    // 0x1403f1f9c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x1f;
    *(uint64_t*)0x7fff001feff8 = 0x1403f1fa0;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t518;
    *(uint8_t*)0x7fff001feff6 = t519;
    *(uint8_t*)0x7fff001feff5 = t520;
    *(uint8_t*)0x7fff001feff4 = t521;
    *(uint8_t*)0x7fff001feff3 = t522;
    *(uint8_t*)0x7fff001feff2 = t523;
    *(uint8_t*)0x7fff001feff1 = t524;
    *(uint64_t*)0x7fff001feff0 = v6760;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t525;
    *(uint8_t*)0x7fff001fefee = t526;
    *(uint8_t*)0x7fff001fefed = t527;
    *(uint8_t*)0x7fff001fefec = t528;
    *(uint8_t*)0x7fff001fefeb = t529;
    *(uint8_t*)0x7fff001fefea = t530;
    *(uint8_t*)0x7fff001fefe9 = t531;
    *(uint64_t*)0x7fff001fefe8 = v6792;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t532;
    *(uint8_t*)0x7fff001fefe6 = t533;
    *(uint8_t*)0x7fff001fefe5 = t534;
    *(uint8_t*)0x7fff001fefe4 = t535;
    *(uint8_t*)0x7fff001fefe3 = t536;
    *(uint8_t*)0x7fff001fefe2 = t537;
    *(uint8_t*)0x7fff001fefe1 = t538;
    *(uint64_t*)0x7fff001fefe0 = v6790;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x72845ceaf146783e: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t539;
    *(uint8_t*)0x1cebe76db4c662f4 = t539;

    // 0x72845ceaf1467840: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t540;
    *(uint8_t*)0x1cebe76db4c662f4 = t540;

    // 0x72845ceaf1467842: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t541;
    *(uint8_t*)0x1cebe76db4c662f4 = t541;

    // 0x72845ceaf1467844: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t542;
    *(uint8_t*)0x1cebe76db4c662f4 = t542;

    // 0x72845ceaf1467846: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t543;
    *(uint8_t*)0x1cebe76db4c662f4 = t543;

    // 0x72845ceaf1467848: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t544;
    *(uint8_t*)0x1cebe76db4c662f4 = t544;

    // 0x72845ceaf146784a: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t545;
    *(uint8_t*)0x1cebe76db4c662f4 = t545;

    // 0x72845ceaf146784c: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t546;
    *(uint8_t*)0x1cebe76db4c662f4 = t546;

    // 0x72845ceaf146784e: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t547;
    *(uint8_t*)0x1cebe76db4c662f4 = t547;

    // 0x72845ceaf1467850: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t548;
    *(uint8_t*)0x1cebe76db4c662f4 = t548;

    // 0x72845ceaf1467852: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t549;
    *(uint8_t*)0x1cebe76db4c662f4 = t549;

    // 0x72845ceaf1467854: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t550;
    *(uint8_t*)0x1cebe76db4c662f4 = t550;

    // 0x72845ceaf1467856: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t551;
    *(uint8_t*)0x1cebe76db4c662f4 = t551;

    // 0x72845ceaf1467858: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t552;
    *(uint8_t*)0x1cebe76db4c662f4 = t552;

    // 0x72845ceaf146785a: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t553;
    *(uint8_t*)0x1cebe76db4c662f4 = t553;

    // 0x72845ceaf146785c: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t554;
    *(uint8_t*)0x1cebe76db4c662f4 = t554;

    // 0x72845ceaf146785e: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t555;
    *(uint8_t*)0x1cebe76db4c662f4 = t555;

    // 0x72845ceaf1467860: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t556;
    *(uint8_t*)0x1cebe76db4c662f4 = t556;

    // 0x72845ceaf1467862: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t557;
    *(uint8_t*)0x1cebe76db4c662f4 = t557;

    // 0x72845ceaf1467864: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t558;
    *(uint8_t*)0x1cebe76db4c662f4 = t558;

    // 0x72845ceaf1467866: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t559;
    *(uint8_t*)0x1cebe76db4c662f4 = t559;

    // 0x72845ceaf1467868: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t560;
    *(uint8_t*)0x1cebe76db4c662f4 = t560;

    // 0x72845ceaf146786a: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t561;
    *(uint8_t*)0x1cebe76db4c662f4 = t561;

    // 0x72845ceaf146786c: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t562;
    *(uint8_t*)0x1cebe76db4c662f4 = t562;

    // 0x72845ceaf146786e: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t563;
    *(uint8_t*)0x1cebe76db4c662f4 = t563;

    // 0x72845ceaf1467870: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t564;
    *(uint8_t*)0x1cebe76db4c662f4 = t564;

    // 0x72845ceaf1467872: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t565;
    *(uint8_t*)0x1cebe76db4c662f4 = t565;

    // 0x72845ceaf1467874: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t566;
    *(uint8_t*)0x1cebe76db4c662f4 = t566;

    // 0x72845ceaf1467876: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t567;
    *(uint8_t*)0x1cebe76db4c662f4 = t567;

    // 0x72845ceaf1467878: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t568;
    *(uint8_t*)0x1cebe76db4c662f4 = t568;

    // 0x72845ceaf146787a: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t569;
    *(uint8_t*)0x1cebe76db4c662f4 = t569;

    // 0x72845ceaf146787c: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t570;
    *(uint8_t*)0x1cebe76db4c662f4 = t570;

    // 0x72845ceaf146787e: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t571;
    *(uint8_t*)0x1cebe76db4c662f4 = t571;

    // 0x72845ceaf1467880: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t572;
    *(uint8_t*)0x1cebe76db4c662f4 = t572;

    // 0x72845ceaf1467882: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t573;
    *(uint8_t*)0x1cebe76db4c662f4 = t573;

    // 0x72845ceaf1467884: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t574;
    *(uint8_t*)0x1cebe76db4c662f4 = t574;

    // 0x72845ceaf1467886: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t575;
    *(uint8_t*)0x1cebe76db4c662f4 = t575;

    // 0x72845ceaf1467888: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t576;
    *(uint8_t*)0x1cebe76db4c662f4 = t576;

    // 0x72845ceaf146788a: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t577;
    *(uint8_t*)0x1cebe76db4c662f4 = t577;

    // 0x72845ceaf146788c: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t578;
    *(uint8_t*)0x1cebe76db4c662f4 = t578;

    // 0x72845ceaf146788e: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t579;
    *(uint8_t*)0x1cebe76db4c662f4 = t579;

    // 0x72845ceaf1467890: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t580;
    *(uint8_t*)0x1cebe76db4c662f4 = t580;

    // 0x72845ceaf1467892: add byte ptr [rax], al
    *(uint8_t*)0x1cebe76db4c662f4 = t581;
    *(uint8_t*)0x1cebe76db4c662f4 = t581;
```
