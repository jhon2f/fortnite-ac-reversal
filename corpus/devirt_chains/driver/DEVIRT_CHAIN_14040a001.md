# Devirtualized pseudocode — chain driver_14040a001

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040a001` |
| seed | `0xfa6088af520f0167` |
| insns_emulated | `4000` |
| expected_insns | `1340` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xacb141101a6bcda2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1306 |
| raw mem_writes | 6677 |
| stmts after lifting | 2992 |
| constant-only writes before fold | 1669 |
| constant-only writes after fold  | 1669 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 997 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff0d0
   rdx = 0xb8bf5c6d055c350d
   r12 = 0x0
   r13 = 0x7fff001ff0d0
   rsp = 0x7fff001fef88
   rip = 0xacb141101a6bcda4
```

## CSE common sub-expressions

```
    t1 = (v2822 - v2818)
    t2 = (v2939 - v2932)
    t3 = (v2949 + v2941)
    t4 = (v2932 + v2818)
    t5 = (v2972 + v2968)
    t6 = zext<?>(v3046)
    t7 = (v3248 - v3241)
    t8 = (v3258 + v3250)
    t9 = (v3241 + v2818)
   t10 = (v3272 + v3268)
   t11 = (v3301 - v3294)
   t12 = (v3311 + v3303)
   t13 = (v3294 + v2818)
   t14 = (v3325 + v3321)
   t15 = (v2826 - v3651)
   t16 = (v3666 + v3658)
   t17 = (v3651 + v2818)
   t18 = (v3680 + v3676)
   t19 = (v3877 ^ v3873)
   t20 = (v3879 * v3873)
   t21 = (v3890 >> 0x3c)
   t22 = (v3899 >> 0x20)
   t23 = (v3901 >> (zext<64>(extract<7:0>(v3892)) & 0x3f))
   t24 = (v3908 ^ v3886)
   t25 = (v3929 * v3873)
   t26 = (v3942 ^ v3940)
   t27 = (v3944 * v3940)
   t28 = (v3955 >> 0x3c)
   t29 = (v3964 >> 0x20)
   t30 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
   t31 = (v3973 ^ v3951)
   t32 = (v3980 * v3940)
   t33 = (v3987 ^ v3936)
   t34 = (v4000 ^ v3998)
   t35 = (v4013 * v3998)
   t36 = (v4024 >> 0x3c)
   t37 = (v4033 >> 0x20)
   t38 = (v4035 >> (zext<64>(extract<7:0>(v4026)) & 0x3f))
   t39 = (v4049 ^ v3991)
   t40 = (v4042 ^ v4020)
   t41 = (v4058 * v3998)
   t42 = (v4065 ^ v3936)
   t43 = (v4087 ^ v4069)
   t44 = (v4089 | v4051)
   t45 = (v4105 ^ v4103)
   t46 = (v4107 * v4103)
   t47 = (v4118 >> 0x3c)
   t48 = (v4127 >> 0x20)
   t49 = (v4129 >> (zext<64>(extract<7:0>(v4120)) & 0x3f))
   t50 = (v4136 ^ v4114)
   t51 = (v4143 * v4103)
   t52 = (v4150 ^ v3936)
   t53 = (v4161 ^ v4154)
   t54 = (v4174 ^ v4170)
   t55 = (v4176 * v4170)
   t56 = (v4187 >> 0x3c)
   t57 = (v4196 >> 0x20)
   t58 = (v4198 >> (zext<64>(extract<7:0>(v4189)) & 0x3f))
   t59 = (v4214 ^ v4212)
   t60 = (v4216 * v4212)
   t61 = (v4227 >> 0x3c)
   t62 = (v4236 >> 0x20)
   t63 = (v4238 >> (zext<64>(extract<7:0>(v4229)) & 0x3f))
   t64 = (v4205 ^ v4183)
   t65 = (v4252 * v4170)
   t66 = (v4245 ^ v4223)
   t67 = (v4263 * v4212)
   t68 = (v4270 ^ v4259)
   t69 = (v4281 ^ v4274)
   t70 = (v4283 | v4163)
   t71 = (v4299 ^ v4297)
   t72 = (v4301 * v4297)
   t73 = (v4312 >> 0x3c)
   t74 = (v4321 >> 0x20)
   t75 = (v4323 >> (zext<64>(extract<7:0>(v4314)) & 0x3f))
   t76 = (v4290 | v4096)
   t77 = (v4330 ^ v4308)
   t78 = (v4344 * v4297)
   t79 = (v4351 ^ v4259)
   t80 = (v4375 ^ v4355)
   t81 = (v4377 | v4337)
   t82 = concat(0x0, ((v4497 == 1) ? 0x1 : 0x0))
   t83 = (v4509 ^ v4507)
   t84 = (v4511 * v4507)
   t85 = (v4522 >> 0x3c)
   t86 = (v4531 >> 0x20)
   t87 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t88 = (v4540 ^ v4518)
   t89 = (v4570 * v4507)
   t90 = (v4577 ^ v4362)
   t91 = concat(0x0, ((v4596 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4621)
   t93 = (v4477 * v4622)
   t94 = (v4439 + v4640)
   t95 = (v4680 - v4676)
   t96 = (v4682 + v4475)
   t97 = (v4700 - v4676)
   t98 = (v4707 - v4717)
   t99 = (v4729 + v4721)
  t100 = (v4741 + v4640)
  t101 = (v4690 - v4717)
  t102 = (v4749 + v4717)
  t103 = (v4757 - v4773)
  t104 = (v4765 + v4773)
  t105 = (v4785 + v4795)
  t106 = (v4818 & v4820)
  t107 = (v4822 + v4822)
  t108 = (v4837 + v4820)
  t109 = (v4839 - v4829)
  t110 = (v4847 & v4857)
  t111 = (v4866 >> 0x28)
  t112 = (v4820 >> 0x27)
  t113 = zext<?>(v4882)
  t114 = zext<?>(v4900)
  t115 = (v4849 & v4857)
  t116 = zext<?>(v4924)
  t117 = zext<?>(v4933)
  t118 = (v4934 << 0x28)
  t119 = (v4942 | v4909)
  t120 = (v4976 - v4949)
  t121 = (v4992 + v4984)
  t122 = (v5075 * v5085)
  t123 = (v5077 - v5087)
  t124 = (v5087 + v5054)
  t125 = (v5115 - v5099)
  t126 = (v5122 - v5109)
  t127 = (v5138 + v5130)
  t128 = (v5099 + v4739)
  t129 = (v5148 + v5109)
  t130 = (v5156 + v5164)
  t131 = (v5197 * v5085)
  t132 = (v5178 + v5205)
  t133 = (v5211 - v5220)
  t134 = (v5230 + v5222)
  t135 = (v5246 - v5220)
  t136 = (v5253 - v5240)
  t137 = (v5269 + v5261)
  t138 = (v5281 - v5220)
  t139 = (v5288 - v5240)
  t140 = (v5302 - v5298)
  t141 = (v5318 + v5310)
  t142 = (v5328 + v5205)
  t143 = (v5336 + v5240)
  t144 = (v5344 + v5298)
  t145 = (v5352 + v5360)
  t146 = (v5410 + v4949)
  t147 = (v6232 ^ v6230)
  t148 = (v6234 * v6230)
  t149 = (v6245 >> 0x3c)
  t150 = (v6254 >> 0x20)
  t151 = (v6256 >> (zext<64>(extract<7:0>(v6247)) & 0x3f))
  t152 = (v6263 ^ v6241)
  t153 = (v6285 * v6230)
  t154 = (v6298 ^ v6296)
  t155 = (v6300 * v6296)
  t156 = (v6311 >> 0x3c)
  t157 = (v6320 >> 0x20)
  t158 = (v6322 >> (zext<64>(extract<7:0>(v6313)) & 0x3f))
  t159 = (v6292 ^ v4259)
  t160 = (v6329 ^ v6307)
  t161 = (v6343 * v6296)
  t162 = (v6350 ^ v3936)
  t163 = (v6380 + v6336)
  t164 = (v6668 + v6392)
  t165 = (v6670 * v4622)
  t166 = (v6693 - v6678)
  t167 = (v6716 + v6678)
  t168 = (v6802 - v6809)
  t169 = (v6825 + v6817)
  t170 = -(v7166)
  t171 = (v7176 - v6839)
  t172 = (v7313 - v7199)
  t173 = (v7325 + v7315)
  t174 = (v7168 - v7345)
  t175 = (v7403 + v7353)
  t176 = (v7315 + v7754)
  t177 = (v7780 - v7573)
  t178 = (v7796 + v7788)
  t179 = (v6839 + v2792)
  t180 = (v7806 + v7345)
  t181 = (v7814 + v7573)
  t182 = (v7830 + v7822)
  t183 = (v7877 * v7881)
  t184 = (v7898 - v7896)
  t185 = (v7883 + v7908)
  t186 = (v7879 - v7923)
  t187 = -(v7896)
  t188 = (v7896 + v7908)
  t189 = (v7941 - v7908)
  t190 = (v7949 + v7985)
  t191 = (v7957 - v7985)
  t192 = (v8025 + v7989)
  t193 = concat(extract<63:8>(v7989), 0x24)
  t194 = concat(extract<63:8>(v8029), 0x1)
  t195 = concat(extract<63:8>(v8029), 0x0)
  t196 = (v8235 - v8237)
  t197 = (v8239 - v8228)
  t198 = (v8255 + v8247)
  t199 = (v8274 | v8267)
  t200 = (v8257 * v8276)
  t201 = (v8228 + v8296)
  t202 = (v8302 - v8329)
  t203 = (v8339 + v8331)
  t204 = (v8351 - v8329)
  t205 = (v8355 - v8365)
  t206 = (v8377 + v8369)
  t207 = (v8387 + v8296)
  t208 = (v8395 + v8365)
  t209 = (v8411 + v8403)
  t210 = -(v8610)
  t211 = (v8624 + v8610)
  t212 = (v8647 | v8649)
  t213 = (v8658 - v8651)
  t214 = (v8670 | v8672)
  t215 = (v8674 * v8660)
  t216 = (v8651 + v8681)
  t217 = (v8687 - v8691)
  t218 = (v8701 + v8693)
  t219 = (v8711 * v8651)
  t220 = (v8719 - v8651)
  t221 = (v8729 * v8715)
  t222 = (v8721 + v8731)
  t223 = (v8755 - v8651)
  t224 = (v8757 - v8751)
  t225 = (v8765 - v8681)
  t226 = -(v8651)
  t227 = (v8681 + v8751)
  t228 = (v8731 - v8747)
  t229 = (v8813 + v8789)
  t230 = (v8789 - v8805)
  t231 = (v8751 + v8691)
  t232 = (v8845 + v8853)
  t233 = -(v8880)
  t234 = (v8890 * v8882)
  t235 = (v8880 + v8892)
  t236 = (v8906 - v8898)
  t237 = (v8922 - v8898)
  t238 = (v8898 + v8916)
  t239 = (v8945 - v8937)
  t240 = (v8929 - v8916)
  t241 = (v8959 - v8955)
  t242 = (v8975 + v8967)
  t243 = (v8916 + v8892)
  t244 = (v8993 - v8985)
  t245 = (v8937 + v8955)
  t246 = (v8995 - v8955)
  t247 = (v9041 + v9023)
  t248 = (v9064 * v8715)
  t249 = (v9066 + v8651)
  t250 = (v9070 + v8747)
  t251 = (v9086 + v9078)
  t252 = (v9272 - v9270)
  t253 = (v9274 * v8276)
  t254 = (v9286 - v9270)
  t255 = (v9270 + v9282)
  t256 = (v9288 - v9282)
  t257 = (v9312 + v9296)
  t258 = (v9419 - v9421)
  t259 = (v9431 + v9421)
  t260 = (v9443 - v9435)
  t261 = (v9453 + v9445)
  t262 = (v9475 - v9467)
  t263 = (v9485 + v9477)
  t264 = (v9467 + v2792)
  t265 = (v9503 + v9495)
  t266 = (v9538 * v9540)
  t267 = (v9546 * v9540)
  t268 = (v9552 + v9548)
  t269 = (v9548 - v9562)
  t270 = (v9574 + v9566)
  t271 = (v9596 + v9588)
  t272 = (v9588 - v9606)
  t273 = (v9618 + v9610)
  t274 = (v9640 + v9632)
  t275 = (v9632 - v9650)
  t276 = (v9662 + v9654)
  t277 = (v9542 + v3101)
  t278 = (v9676 + v9562)
  t279 = (v9692 + v9606)
  t280 = (v9708 + v9650)
  t281 = (v9732 + v9724)
  t282 = (v9734 + v7844)
  t283 = (v9806 << 0x2)
  t284 = (v9962 | v9776)
  t285 = (v9978 * v9976)
  t286 = (v9984 >> 0x20)
  t287 = (v9993 >> 0x3c)
  t288 = (v9986 >> (zext<64>(extract<7:0>(v9995)) & 0x3f))
  t289 = (v10002 ^ v9980)
  t290 = (v10009 * v9976)
  t291 = (v10016 ^ v9969)
  t292 = zext<?>(v10029)
  t293 = zext<?>(v10044)
  t294 = zext<?>(v10056)
  t295 = zext<?>(v10071)
  t296 = zext<?>(v10115)
  t297 = (v10131 * v10020)
  t298 = (v9969 ^ v10137)
  t299 = (v10139 ^ v10133)
  t300 = (v10153 * v10020)
  t301 = (v10159 - v10155)
  t302 = extract<63:56>(v2048)
  t303 = extract<55:48>(v2048)
  t304 = extract<47:40>(v2048)
  t305 = extract<39:32>(v2048)
  t306 = extract<31:24>(v2048)
  t307 = extract<23:16>(v2048)
  t308 = extract<15:8>(v2048)
  t309 = extract<63:56>(v2050)
  t310 = extract<55:48>(v2050)
  t311 = extract<47:40>(v2050)
  t312 = extract<39:32>(v2050)
  t313 = extract<31:24>(v2050)
  t314 = extract<23:16>(v2050)
  t315 = extract<15:8>(v2050)
  t316 = extract<63:56>(v2054)
  t317 = extract<55:48>(v2054)
  t318 = extract<47:40>(v2054)
  t319 = extract<39:32>(v2054)
  t320 = extract<31:24>(v2054)
  t321 = extract<23:16>(v2054)
  t322 = extract<15:8>(v2054)
  t323 = extract<63:56>(v2058)
  t324 = extract<55:48>(v2058)
  t325 = extract<47:40>(v2058)
  t326 = extract<39:32>(v2058)
  t327 = extract<31:24>(v2058)
  t328 = extract<23:16>(v2058)
  t329 = extract<15:8>(v2058)
  t330 = extract<63:56>(v2056)
  t331 = extract<55:48>(v2056)
  t332 = extract<47:40>(v2056)
  t333 = extract<39:32>(v2056)
  t334 = extract<31:24>(v2056)
  t335 = extract<23:16>(v2056)
  t336 = extract<15:8>(v2056)
  t337 = extract<63:56>(v2051)
  t338 = extract<55:48>(v2051)
  t339 = extract<47:40>(v2051)
  t340 = extract<39:32>(v2051)
  t341 = extract<31:24>(v2051)
  t342 = extract<23:16>(v2051)
  t343 = extract<15:8>(v2051)
  t344 = extract<63:56>(v2053)
  t345 = extract<55:48>(v2053)
  t346 = extract<47:40>(v2053)
  t347 = extract<39:32>(v2053)
  t348 = extract<31:24>(v2053)
  t349 = extract<23:16>(v2053)
  t350 = extract<15:8>(v2053)
  t351 = extract<63:56>(v2055)
  t352 = extract<55:48>(v2055)
  t353 = extract<47:40>(v2055)
  t354 = extract<39:32>(v2055)
  t355 = extract<31:24>(v2055)
  t356 = extract<23:16>(v2055)
  t357 = extract<15:8>(v2055)
  t358 = extract<63:56>(v2057)
  t359 = extract<55:48>(v2057)
  t360 = extract<47:40>(v2057)
  t361 = extract<39:32>(v2057)
  t362 = extract<31:24>(v2057)
  t363 = extract<23:16>(v2057)
  t364 = extract<15:8>(v2057)
  t365 = extract<63:56>(v2403)
  t366 = extract<55:48>(v2403)
  t367 = extract<47:40>(v2403)
  t368 = extract<39:32>(v2403)
  t369 = extract<31:24>(v2403)
  t370 = extract<23:16>(v2403)
  t371 = extract<15:8>(v2403)
  t372 = extract<63:56>(v2059)
  t373 = extract<55:48>(v2059)
  t374 = extract<47:40>(v2059)
  t375 = extract<39:32>(v2059)
  t376 = extract<31:24>(v2059)
  t377 = extract<23:16>(v2059)
  t378 = extract<15:8>(v2059)
  t379 = extract<63:56>(v2049)
  t380 = extract<55:48>(v2049)
  t381 = extract<47:40>(v2049)
  t382 = extract<39:32>(v2049)
  t383 = extract<31:24>(v2049)
  t384 = extract<23:16>(v2049)
  t385 = extract<15:8>(v2049)
  t386 = extract<63:56>(v2805)
  t387 = extract<55:48>(v2805)
  t388 = extract<47:40>(v2805)
  t389 = extract<39:32>(v2805)
  t390 = extract<31:24>(v2805)
  t391 = extract<23:16>(v2805)
  t392 = extract<15:8>(v2805)
  t393 = extract<63:56>(v3020)
  t394 = extract<55:48>(v3020)
  t395 = extract<47:40>(v3020)
  t396 = extract<39:32>(v3020)
  t397 = extract<31:24>(v3020)
  t398 = extract<23:16>(v3020)
  t399 = extract<15:8>(v3020)
  t400 = extract<31:0>(v2054)
  t401 = extract<63:56>(v3047)
  t402 = extract<55:48>(v3047)
  t403 = extract<47:40>(v3047)
  t404 = extract<39:32>(v3047)
  t405 = extract<63:56>(v3086)
  t406 = extract<55:48>(v3086)
  t407 = extract<47:40>(v3086)
  t408 = extract<39:32>(v3086)
  t409 = extract<31:24>(v3086)
  t410 = extract<23:16>(v3086)
  t411 = extract<15:8>(v3086)
  t412 = extract<63:56>(v3114)
  t413 = extract<55:48>(v3114)
  t414 = extract<47:40>(v3114)
  t415 = extract<39:32>(v3114)
  t416 = extract<31:24>(v3114)
  t417 = extract<23:16>(v3114)
  t418 = extract<15:8>(v3114)
  t419 = extract<63:56>(v3142)
  t420 = extract<55:48>(v3142)
  t421 = extract<47:40>(v3142)
  t422 = extract<39:32>(v3142)
  t423 = extract<31:24>(v3142)
  t424 = extract<23:16>(v3142)
  t425 = extract<15:8>(v3142)
  t426 = extract<63:56>(v3155)
  t427 = extract<55:48>(v3155)
  t428 = extract<47:40>(v3155)
  t429 = extract<39:32>(v3155)
  t430 = extract<31:24>(v3155)
  t431 = extract<23:16>(v3155)
  t432 = extract<15:8>(v3155)
  t433 = extract<63:56>(v3194)
  t434 = extract<55:48>(v3194)
  t435 = extract<47:40>(v3194)
  t436 = extract<39:32>(v3194)
  t437 = extract<31:24>(v3194)
  t438 = extract<23:16>(v3194)
  t439 = extract<15:8>(v3194)
  t440 = extract<63:56>(v2818)
  t441 = extract<55:48>(v2818)
  t442 = extract<47:40>(v2818)
  t443 = extract<39:32>(v2818)
  t444 = extract<31:24>(v2818)
  t445 = extract<23:16>(v2818)
  t446 = extract<15:8>(v2818)
  t447 = extract<15:0>(v3155)
  t448 = extract<15:0>(v3086)
  t449 = extract<63:56>(v3875)
  t450 = extract<55:48>(v3875)
  t451 = extract<47:40>(v3875)
  t452 = extract<39:32>(v3875)
  t453 = extract<31:24>(v3875)
  t454 = extract<23:16>(v3875)
  t455 = extract<15:8>(v3875)
  t456 = extract<63:56>(v3936)
  t457 = extract<55:48>(v3936)
  t458 = extract<47:40>(v3936)
  t459 = extract<39:32>(v3936)
  t460 = extract<31:24>(v3936)
  t461 = extract<23:16>(v3936)
  t462 = extract<15:8>(v3936)
  t463 = extract<63:56>(v4259)
  t464 = extract<55:48>(v4259)
  t465 = extract<47:40>(v4259)
  t466 = extract<39:32>(v4259)
  t467 = extract<31:24>(v4259)
  t468 = extract<23:16>(v4259)
  t469 = extract<15:8>(v4259)
  t470 = (v4581 - v4588)
  t471 = (extract<31:0>(v4619) & extract<31:0>(v4505))
  t472 = extract<63:56>(v4622)
  t473 = extract<55:48>(v4622)
  t474 = extract<47:40>(v4622)
  t475 = extract<39:32>(v4622)
  t476 = extract<31:24>(v4621)
  t477 = extract<23:16>(v4621)
  t478 = extract<15:8>(v4621)
  t479 = extract<63:56>(v4799)
  t480 = extract<55:48>(v4799)
  t481 = extract<47:40>(v4799)
  t482 = extract<39:32>(v4799)
  t483 = extract<31:24>(v4799)
  t484 = extract<23:16>(v4799)
  t485 = extract<15:8>(v4799)
  t486 = (extract<31:0>(v4875) & 0xa524fd)
  t487 = (v4859 - v4890)
  t488 = (extract<31:0>(v4868) + zext<?>(v4894))
  t489 = (v4859 - v4909)
  t490 = (v4900 - (v4882 + zext<?>(v4918)))
  t491 = (v4924 + 0xffd2927e)
  t492 = extract<63:56>(v4949)
  t493 = extract<55:48>(v4949)
  t494 = extract<47:40>(v4949)
  t495 = extract<39:32>(v4949)
  t496 = extract<31:24>(v4949)
  t497 = extract<23:16>(v4949)
  t498 = extract<15:8>(v4949)
  t499 = extract<63:56>(v5364)
  t500 = extract<55:48>(v5364)
  t501 = extract<47:40>(v5364)
  t502 = extract<39:32>(v5364)
  t503 = extract<31:24>(v5364)
  t504 = extract<23:16>(v5364)
  t505 = extract<15:8>(v5364)
  t506 = extract<63:56>(v5414)
  t507 = extract<55:48>(v5414)
  t508 = extract<47:40>(v5414)
  t509 = extract<39:32>(v5414)
  t510 = extract<31:24>(v5414)
  t511 = extract<23:16>(v5414)
  t512 = extract<15:8>(v5414)
  t513 = extract<63:56>(v5842)
  t514 = extract<55:48>(v5842)
  t515 = extract<47:40>(v5842)
  t516 = extract<39:32>(v5842)
  t517 = extract<31:24>(v5842)
  t518 = extract<23:16>(v5842)
  t519 = extract<15:8>(v5842)
  t520 = extract<63:56>(v6384)
  t521 = extract<55:48>(v6384)
  t522 = extract<47:40>(v6384)
  t523 = extract<39:32>(v6384)
  t524 = extract<31:24>(v6384)
  t525 = extract<23:16>(v6384)
  t526 = extract<15:8>(v6384)
  t527 = extract<63:56>(v7844)
  t528 = extract<55:48>(v7844)
  t529 = extract<47:40>(v7844)
  t530 = extract<39:32>(v7844)
  t531 = extract<31:24>(v7844)
  t532 = extract<23:16>(v7844)
  t533 = extract<15:8>(v7844)
  t534 = extract<63:56>(v7852)
  t535 = extract<55:48>(v7852)
  t536 = extract<47:40>(v7852)
  t537 = extract<39:32>(v7852)
  t538 = extract<31:24>(v7852)
  t539 = extract<23:16>(v7852)
  t540 = extract<15:8>(v7852)
  t541 = extract<63:56>(v8029)
  t542 = extract<55:48>(v8029)
  t543 = extract<47:40>(v8029)
  t544 = extract<39:32>(v8029)
  t545 = extract<31:24>(v8029)
  t546 = extract<23:16>(v8029)
  t547 = extract<15:8>(v8029)
  t548 = extract<63:56>(v8276)
  t549 = extract<55:48>(v8276)
  t550 = extract<47:40>(v8276)
  t551 = extract<39:32>(v8276)
  t552 = extract<31:24>(v8276)
  t553 = extract<23:16>(v8276)
  t554 = extract<15:8>(v8276)
  t555 = extract<63:56>(v8436)
  t556 = extract<55:48>(v8436)
  t557 = extract<47:40>(v8436)
  t558 = extract<39:32>(v8436)
  t559 = extract<31:24>(v8436)
  t560 = extract<23:16>(v8436)
  t561 = extract<15:8>(v8436)
  t562 = extract<63:56>(v8628)
  t563 = extract<55:48>(v8628)
  t564 = extract<47:40>(v8628)
  t565 = extract<39:32>(v8628)
  t566 = extract<31:24>(v8628)
  t567 = extract<23:16>(v8628)
  t568 = extract<15:8>(v8628)
  t569 = extract<63:56>(v8857)
  t570 = extract<55:48>(v8857)
  t571 = extract<47:40>(v8857)
  t572 = extract<39:32>(v8857)
  t573 = extract<31:24>(v8857)
  t574 = extract<23:16>(v8857)
  t575 = extract<15:8>(v8857)
  t576 = extract<63:56>(v9045)
  t577 = extract<55:48>(v9045)
  t578 = extract<47:40>(v9045)
  t579 = extract<39:32>(v9045)
  t580 = extract<31:24>(v9045)
  t581 = extract<23:16>(v9045)
  t582 = extract<15:8>(v9045)
  t583 = extract<63:56>(v9090)
  t584 = extract<55:48>(v9090)
  t585 = extract<47:40>(v9090)
  t586 = extract<39:32>(v9090)
  t587 = extract<31:24>(v9090)
  t588 = extract<23:16>(v9090)
  t589 = extract<15:8>(v9090)
  t590 = extract<63:56>(v9155)
  t591 = extract<55:48>(v9155)
  t592 = extract<47:40>(v9155)
  t593 = extract<39:32>(v9155)
  t594 = extract<31:24>(v9155)
  t595 = extract<23:16>(v9155)
  t596 = extract<15:8>(v9155)
  t597 = extract<63:56>(v9316)
  t598 = extract<55:48>(v9316)
  t599 = extract<47:40>(v9316)
  t600 = extract<39:32>(v9316)
  t601 = extract<31:24>(v9316)
  t602 = extract<23:16>(v9316)
  t603 = extract<15:8>(v9316)
  t604 = extract<63:56>(v9519)
  t605 = extract<55:48>(v9519)
  t606 = extract<47:40>(v9519)
  t607 = extract<39:32>(v9519)
  t608 = extract<31:24>(v9519)
  t609 = extract<23:16>(v9519)
  t610 = extract<15:8>(v9519)
  t611 = extract<63:56>(v9812)
  t612 = extract<55:48>(v9812)
  t613 = extract<47:40>(v9812)
  t614 = extract<39:32>(v9812)
  t615 = extract<31:24>(v9812)
  t616 = extract<23:16>(v9812)
  t617 = extract<15:8>(v9812)
  t618 = extract<63:56>(v9788)
  t619 = extract<55:48>(v9788)
  t620 = extract<47:40>(v9788)
  t621 = extract<39:32>(v9788)
  t622 = extract<31:24>(v9788)
  t623 = extract<23:16>(v9788)
  t624 = extract<15:8>(v9788)
  t625 = extract<63:56>(v9810)
  t626 = extract<55:48>(v9810)
  t627 = extract<47:40>(v9810)
  t628 = extract<39:32>(v9810)
  t629 = extract<31:24>(v9810)
  t630 = extract<23:16>(v9810)
  t631 = extract<15:8>(v9810)
  t632 = extract<63:56>(v9796)
  t633 = extract<55:48>(v9796)
  t634 = extract<47:40>(v9796)
  t635 = extract<39:32>(v9796)
  t636 = extract<31:24>(v9796)
  t637 = extract<23:16>(v9796)
  t638 = extract<15:8>(v9796)
  t639 = extract<63:56>(v9828)
  t640 = extract<55:48>(v9828)
  t641 = extract<47:40>(v9828)
  t642 = extract<39:32>(v9828)
  t643 = extract<31:24>(v9828)
  t644 = extract<23:16>(v9828)
  t645 = extract<15:8>(v9828)
  t646 = extract<63:56>(v9818)
  t647 = extract<55:48>(v9818)
  t648 = extract<47:40>(v9818)
  t649 = extract<39:32>(v9818)
  t650 = extract<31:24>(v9818)
  t651 = extract<23:16>(v9818)
  t652 = extract<15:8>(v9818)
  t653 = extract<63:56>(v9826)
  t654 = extract<55:48>(v9826)
  t655 = extract<47:40>(v9826)
  t656 = extract<39:32>(v9826)
  t657 = extract<31:24>(v9826)
  t658 = extract<23:16>(v9826)
  t659 = extract<15:8>(v9826)
  t660 = (extract<31:0>(v10020) * 0x3f7e)
  t661 = extract<15:0>(v10029)
  t662 = zext<?>(v10043)
  t663 = (v10044 - 0x9f12)
  t664 = (extract<31:0>(v10020) * 0xffffeb8d)
  t665 = extract<15:0>(v10056)
  t666 = zext<?>(v10070)
  t667 = (v10071 - 0xe37d)
  t668 = zext<?>(v10114)
  t669 = (v10115 - 0xe37d)
  t670 = extract<7:0>(v10155)
  t671 = (0x2 * extract<7:0>(v10155))
  t672 = (0x3 * extract<7:0>(v10155))
  t673 = (0x4 * extract<7:0>(v10155))
  t674 = (0x5 * extract<7:0>(v10155))
  t675 = (0x6 * extract<7:0>(v10155))
  t676 = (0x7 * extract<7:0>(v10155))
  t677 = (0x8 * extract<7:0>(v10155))
  t678 = (0x9 * extract<7:0>(v10155))
  t679 = (0xa * extract<7:0>(v10155))
  t680 = (0xb * extract<7:0>(v10155))
  t681 = (0xc * extract<7:0>(v10155))
  t682 = (0xd * extract<7:0>(v10155))
  t683 = (0xe * extract<7:0>(v10155))
  t684 = (0xf * extract<7:0>(v10155))
  t685 = (0x10 * extract<7:0>(v10155))
  t686 = (0x11 * extract<7:0>(v10155))
  t687 = (0x12 * extract<7:0>(v10155))
  t688 = (0x13 * extract<7:0>(v10155))
  t689 = (0x14 * extract<7:0>(v10155))
  t690 = (0x15 * extract<7:0>(v10155))
  t691 = (0x16 * extract<7:0>(v10155))
  t692 = (0x17 * extract<7:0>(v10155))
  t693 = (0x18 * extract<7:0>(v10155))
  t694 = (0x19 * extract<7:0>(v10155))
  t695 = (0x1a * extract<7:0>(v10155))
  t696 = (0x1b * extract<7:0>(v10155))
  t697 = (0x1c * extract<7:0>(v10155))
  t698 = (0x1d * extract<7:0>(v10155))
  t699 = (0x1e * extract<7:0>(v10155))
  t700 = (0x1f * extract<7:0>(v10155))
  t701 = (0x20 * extract<7:0>(v10155))
  t702 = (0x21 * extract<7:0>(v10155))
  t703 = (0x22 * extract<7:0>(v10155))
  t704 = (0x23 * extract<7:0>(v10155))
  t705 = (0x24 * extract<7:0>(v10155))
  t706 = (0x25 * extract<7:0>(v10155))
  t707 = (0x26 * extract<7:0>(v10155))
  t708 = (0x27 * extract<7:0>(v10155))
  t709 = (0x28 * extract<7:0>(v10155))
  t710 = (0x29 * extract<7:0>(v10155))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a5cd16: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14225094e: mov rbp, rsp
    rbp = v2770;

    // 0x142250958: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142250963: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14225096c: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14225097b: mov rcx, rax
    rcx = v2820;

    // 0x14225097e: mov r15, rax
    r15 = v2820;

    // 0x142250981: sub rcx, r9
    rcx = t1;

    // 0x142250984: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14225099e: mov r8, rdx
    r8 = v2853;

    // 0x1422509cd: mov rdi, rdx
    rdi = v2915;

    // 0x1422509e4: mov rax, rcx
    rax = v2826;

    // 0x1422509e7: sub rax, rsi
    rax = t2;

    // 0x1422509f4: add rdx, rax
    rdx = t3;

    // 0x1422509f7: mov rax, rdi
    rax = v2917;

    // 0x1422509fa: or rax, r8
    rax = v2855;

    // 0x1422509fd: imul rdx, rax
    rdx = v2951;

    // 0x142250a01: add rsi, r9
    rsi = t4;

    // 0x142250a04: add rsi, rdx
    rsi = t5;

    // 0x142250a07: mov rdx, rax
    rdx = v2961;

    // 0x142250a0a: imul rdx, rcx
    rdx = v2826;

    // 0x142250a26: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x142250a3e: mov edi, dword ptr [r12 + 0x50]
    rdi = t6;

    // 0x142250a62: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x142250a71: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x142250a79: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142250a88: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x142250a97: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142250aa3: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x142250aab: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142250aba: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142250ae7: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142250b35: mov rdi, rcx
    rdi = v2826;

    // 0x142250b38: sub rdi, rsi
    rdi = t7;

    // 0x142250b45: add r8, rdi
    r8 = t8;

    // 0x142250b48: imul r8, rax
    r8 = v3260;

    // 0x142250b4c: add rsi, r9
    rsi = t9;

    // 0x142250b4f: add rsi, r8
    rsi = t10;

    // 0x142250b6e: mov rdi, rcx
    rdi = v2826;

    // 0x142250b71: sub rdi, rsi
    rdi = t11;

    // 0x142250b7e: add r8, rdi
    r8 = t12;

    // 0x142250b81: imul r8, rax
    r8 = v3313;

    // 0x142250b85: add rsi, r9
    rsi = t13;

    // 0x142250b88: add rsi, r8
    rsi = t14;

    // 0x142250baa: mov rdi, r15
    rdi = v3354;

    // 0x142250bbd: imul r8, rax
    r8 = v3374;

    // 0x142250be3: mov rdi, r15
    rdi = v3354;

    // 0x142250bf6: imul r8, rax
    r8 = v3444;

    // 0x142250c1c: mov rdi, r15
    rdi = v3354;

    // 0x142250c2f: imul r8, rax
    r8 = v3514;

    // 0x142250c55: mov rdi, r15
    rdi = v3354;

    // 0x142250c68: imul r8, rax
    r8 = v3584;

    // 0x142250c99: sub rcx, rdx
    rcx = t15;

    // 0x142250ca6: add rsi, rcx
    rsi = t16;

    // 0x142250ca9: imul rsi, rax
    rsi = v3668;

    // 0x142250cad: add rdx, r9
    rdx = t17;

    // 0x142250cb0: add rdx, rsi
    rdx = t18;

    // 0x142250ccf: mov rdx, r15
    rdx = v3354;

    // 0x142250cd6: mov rcx, r15
    rcx = v3354;

    // 0x142250ce9: imul rsi, rax
    rsi = v3737;

    // 0x142250d3d: mov rdi, rdx
    rdi = v3712;

    // 0x142250d4d: mov r9, rbx
    r9 = v3140;

    // 0x142250d50: mov r10, rbx
    r10 = v3140;

    // 0x142250d53: xor r10, r8
    r10 = t19;

    // 0x142250d56: imul r10, r8
    r10 = t20;

    // 0x142250d5a: mov rcx, r10
    rcx = v3886;

    // 0x142250d5d: shr rcx, 0x3c
    rcx = t21;

    // 0x142250d61: mov rbx, r10
    rbx = v3886;

    // 0x142250d64: shr rbx, 0x20
    rbx = t22;

    // 0x142250d68: shr rbx, cl
    rbx = t23;

    // 0x142250d78: imul rsi, rax
    rsi = v3917;

    // 0x142250d7c: xor rbx, r10
    rbx = t24;

    // 0x142250d7f: imul rbx, r8
    rbx = t25;

    // 0x142250d8d: mov r8, r9
    r8 = v3875;

    // 0x142250d90: xor r8, rdi
    r8 = t26;

    // 0x142250d93: imul r8, rdi
    r8 = t27;

    // 0x142250d97: mov rcx, r8
    rcx = v3951;

    // 0x142250d9a: shr rcx, 0x3c
    rcx = t28;

    // 0x142250d9e: mov rax, r8
    rax = v3951;

    // 0x142250da1: shr rax, 0x20
    rax = t29;

    // 0x142250da5: shr rax, cl
    rax = t30;

    // 0x142250da8: xor rax, r8
    rax = t31;

    // 0x142250dab: imul rax, rdi
    rax = t32;

    // 0x142250daf: xor rax, rbx
    rax = t33;

    // 0x142250dbc: mov r8, r9
    r8 = v3875;

    // 0x142250dc6: xor r8, rdi
    r8 = t34;

    // 0x142250dc9: imul r8, rdi
    r8 = t35;

    // 0x142250dcd: mov rcx, r8
    rcx = v4020;

    // 0x142250dd0: shr rcx, 0x3c
    rcx = t36;

    // 0x142250dd4: mov r10, r8
    r10 = v4020;

    // 0x142250dd7: shr r10, 0x20
    r10 = t37;

    // 0x142250ddb: shr r10, cl
    r10 = t38;

    // 0x142250de8: xor rcx, rax
    rcx = t39;

    // 0x142250deb: xor r10, r8
    r10 = t40;

    // 0x142250dee: imul r10, rdi
    r10 = t41;

    // 0x142250df2: xor r10, rbx
    r10 = t42;

    // 0x142250e03: xor rdx, r10
    rdx = t43;

    // 0x142250e06: or rdx, rcx
    rdx = t44;

    // 0x142250e13: mov r8, r9
    r8 = v3875;

    // 0x142250e16: xor r8, rdi
    r8 = t45;

    // 0x142250e19: imul r8, rdi
    r8 = t46;

    // 0x142250e1d: mov rcx, r8
    rcx = v4114;

    // 0x142250e20: shr rcx, 0x3c
    rcx = t47;

    // 0x142250e24: mov r10, r8
    r10 = v4114;

    // 0x142250e27: shr r10, 0x20
    r10 = t48;

    // 0x142250e2b: shr r10, cl
    r10 = t49;

    // 0x142250e2e: xor r10, r8
    r10 = t50;

    // 0x142250e31: imul r10, rdi
    r10 = t51;

    // 0x142250e35: xor r10, rbx
    r10 = t52;

    // 0x142250e42: xor rdi, r10
    rdi = t53;

    // 0x142250e4f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3142;

    // 0x142250e56: mov r10, r9
    r10 = v4172;

    // 0x142250e59: xor r10, r8
    r10 = t54;

    // 0x142250e5c: imul r10, r8
    r10 = t55;

    // 0x142250e60: mov rcx, r10
    rcx = v4183;

    // 0x142250e63: shr rcx, 0x3c
    rcx = t56;

    // 0x142250e67: mov rax, r10
    rax = v4183;

    // 0x142250e6a: shr rax, 0x20
    rax = t57;

    // 0x142250e6e: shr rax, cl
    rax = t58;

    // 0x142250e7b: mov rbx, r9
    rbx = v4172;

    // 0x142250e7e: xor rbx, r11
    rbx = t59;

    // 0x142250e81: imul rbx, r11
    rbx = t60;

    // 0x142250e85: mov rcx, rbx
    rcx = v4223;

    // 0x142250e88: shr rcx, 0x3c
    rcx = t61;

    // 0x142250e8c: mov r14, rbx
    r14 = v4223;

    // 0x142250e8f: shr r14, 0x20
    r14 = t62;

    // 0x142250e93: shr r14, cl
    r14 = t63;

    // 0x142250e96: xor rax, r10
    rax = t64;

    // 0x142250e99: imul rax, r8
    rax = t65;

    // 0x142250e9d: xor r14, rbx
    r14 = t66;

    // 0x142250ea0: imul r14, r11
    r14 = t67;

    // 0x142250ea4: xor r14, rax
    r14 = t68;

    // 0x142250eb1: xor r8, r14
    r8 = t69;

    // 0x142250eb4: or r8, rdi
    r8 = t70;

    // 0x142250ec1: mov r10, r9
    r10 = v4172;

    // 0x142250ec4: xor r10, rdi
    r10 = t71;

    // 0x142250ec7: imul r10, rdi
    r10 = t72;

    // 0x142250ecb: mov rcx, r10
    rcx = v4308;

    // 0x142250ece: shr rcx, 0x3c
    rcx = t73;

    // 0x142250ed2: mov r11, r10
    r11 = v4308;

    // 0x142250ed5: shr r11, 0x20
    r11 = t74;

    // 0x142250ed9: shr r11, cl
    r11 = t75;

    // 0x142250edc: or r8, rdx
    r8 = t76;

    // 0x142250edf: xor r11, r10
    r11 = t77;

    // 0x142250ee2: imul r11, rdi
    r11 = t78;

    // 0x142250ee6: xor r11, rax
    r11 = t79;

    // 0x142250ee9: mov rdx, rax
    rdx = v4259;

    // 0x142250efa: xor rcx, r11
    rcx = t80;

    // 0x142250f29: mov r15, qword ptr [rbp - 0x68]
    r15 = v2834;

    // 0x142250f50: or rcx, r8
    rcx = t81;

    // 0x142250f66: sete bl
    rbx = t82;

    // 0x142250f73: mov r10, r9
    r10 = v4172;

    // 0x142250f76: xor r10, r8
    r10 = t83;

    // 0x142250f79: imul r10, r8
    r10 = t84;

    // 0x142250f7d: mov rcx, r10
    rcx = v4518;

    // 0x142250f80: shr rcx, 0x3c
    rcx = t85;

    // 0x142250f84: mov r14, r10
    r14 = v4518;

    // 0x142250f87: shr r14, 0x20
    r14 = t86;

    // 0x142250f8b: shr r14, cl
    r14 = t87;

    // 0x142250f98: mov r9, qword ptr [rbp - 0x20]
    r9 = v3757;

    // 0x142250fa1: xor r14, r10
    r14 = t88;

    // 0x142250fa4: imul r14, r8
    r14 = t89;

    // 0x142250fa8: xor r14, rdx
    r14 = t90;

    // 0x142250fc1: sete cl
    rcx = t91;

    // 0x142250fc4: and ecx, ebx
    rcx = t92;

    // 0x142250fca: imul rax, rcx
    rax = t93;

    // 0x142250fe0: mov rdi, rdx
    rdi = v4661;

    // 0x142250fe7: lea rdx, [r11 + rax]
    rdx = t94;

    // 0x142250feb: mov r10, qword ptr [rbp - 0x30]
    r10 = v3354;

    // 0x142250fef: mov rcx, r10
    rcx = v4678;

    // 0x142250ff2: sub rcx, rdx
    rcx = t95;

    // 0x142250ff5: add rcx, r13
    rcx = t96;

    // 0x142251005: sub rsi, rdx
    rsi = t97;

    // 0x142251008: mov rdx, rcx
    rdx = v4690;

    // 0x14225100b: imul rdx, rdi
    rdx = v4715;

    // 0x14225100f: sub rsi, rdx
    rsi = t98;

    // 0x14225101c: add rdi, rsi
    rdi = t99;

    // 0x14225101f: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3099;

    // 0x142251029: add r11, rax
    r11 = t100;

    // 0x14225102c: sub rcx, rdx
    rcx = t101;

    // 0x14225102f: add r11, rdx
    r11 = t102;

    // 0x142251032: imul rdi, qword ptr [rbp - 0x18]
    rdi = v4731;

    // 0x142251037: sub rcx, rdi
    rcx = t103;

    // 0x14225103a: add r11, rdi
    r11 = t104;

    // 0x14225103d: mov r13, qword ptr [rbp - 8]
    r13 = v2853;

    // 0x142251041: imul rcx, r13
    rcx = v4777;

    // 0x142251045: add r11, rcx
    r11 = t105;

    // 0x142251056: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3086;

    // 0x14225105d: and rcx, rsi
    rcx = t106;

    // 0x142251060: add rcx, rcx
    rcx = t107;

    // 0x14225106d: add rax, rsi
    rax = t108;

    // 0x142251070: mov rdx, rax
    rdx = v4839;

    // 0x142251073: sub rax, rcx
    rax = t109;

    // 0x142251080: and rdx, rcx
    rdx = t110;

    // 0x142251083: mov r9, rsi
    r9 = v4820;

    // 0x142251086: shr r9, 0x28
    r9 = t111;

    // 0x14225108a: shr rsi, 0x27
    rsi = t112;

    // 0x14225108e: and esi, 0xa524fd
    rsi = t113;

    // 0x1422510a1: adc r9d, 0
    r9 = t114;

    // 0x1422510a5: and rax, rcx
    rax = t115;

    // 0x1422510ab: sbb r9d, esi
    r9 = t116;

    // 0x1422510ae: add r9d, 0xffd2927e
    r9 = t117;

    // 0x1422510b5: shl r9, 0x28
    r9 = t118;

    // 0x1422510b9: or r9, rax
    r9 = t119;

    // 0x1422510d7: sub rax, r9
    rax = t120;

    // 0x1422510e4: add r14, rax
    r14 = t121;

    // 0x1422510f4: mov rcx, rbx
    rcx = v4739;

    // 0x142251122: mov rdi, r15
    rdi = v4437;

    // 0x142251132: mov r11, qword ptr [rbp - 0x28]
    r11 = v4448;

    // 0x14225113d: mov r8, qword ptr [rbp - 0x20]
    r8 = v4622;

    // 0x142251141: imul r15, r8
    r15 = t122;

    // 0x142251145: sub rax, r15
    rax = t123;

    // 0x142251148: add r15, rcx
    r15 = t124;

    // 0x14225114b: mov r10, qword ptr [rbp - 0x38]
    r10 = v4661;

    // 0x14225114f: imul rax, r10
    rax = v5091;

    // 0x142251160: sub rcx, r15
    rcx = t125;

    // 0x142251163: sub rcx, rax
    rcx = t126;

    // 0x142251170: add rdx, rcx
    rdx = t127;

    // 0x142251173: add r15, rbx
    r15 = t128;

    // 0x142251176: add r15, rax
    r15 = t129;

    // 0x142251179: imul rdx, r13
    rdx = v5140;

    // 0x14225117d: add r15, rdx
    r15 = t130;

    // 0x14225118d: mov rdx, r11
    rdx = v5073;

    // 0x1422511a0: imul rax, r8
    rax = t131;

    // 0x1422511b1: mov r11, rdi
    r11 = v5061;

    // 0x1422511b4: lea rsi, [r9 + rax]
    rsi = t132;

    // 0x1422511b8: sub rdx, rsi
    rdx = t133;

    // 0x1422511c5: add rcx, rdx
    rcx = t134;

    // 0x1422511c8: imul rcx, r10
    rcx = v5232;

    // 0x1422511d9: sub rdx, rsi
    rdx = t135;

    // 0x1422511dc: sub rdx, rcx
    rdx = t136;

    // 0x1422511e9: add rdi, rdx
    rdi = t137;

    // 0x1422511f9: sub rdx, rsi
    rdx = t138;

    // 0x1422511fc: mov r8, qword ptr [rbp - 0x18]
    r8 = v2885;

    // 0x142251200: imul rdi, r8
    rdi = v5271;

    // 0x142251204: sub rdx, rcx
    rdx = t139;

    // 0x142251207: sub rdx, rdi
    rdx = t140;

    // 0x142251214: add rsi, rdx
    rsi = t141;

    // 0x14225121a: add r9, rax
    r9 = t142;

    // 0x14225121d: add r9, rcx
    r9 = t143;

    // 0x142251220: add r9, rdi
    r9 = t144;

    // 0x142251223: imul rsi, r13
    rsi = v5320;

    // 0x142251227: add r9, rsi
    r9 = t145;

    // 0x142251236: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3127;

    // 0x14225123a: mov r10, rsi
    r10 = v5385;

    // 0x142251247: imul r14, r8
    r14 = v4994;

    // 0x14225124b: add r14, qword ptr [rbp - 0xc0]
    r14 = t146;

    // 0x142251256: mov rax, qword ptr [rbp - 0x10]
    rax = v5033;

    // 0x14225125a: imul rax, r13
    rax = v5433;

    // 0x142251281: mov r12, r11
    r12 = v5470;

    // 0x142251296: add r12, rax
    r12 = v5494;

    // 0x1422512a0: mov rax, rdx
    rax = v5517;

    // 0x1422512a7: add rax, r12
    rax = v5509;

    // 0x1422512bb: mov r13, rax
    r13 = v5530;

    // 0x142251339: mov r10, qword ptr [rbp - 0x70]
    r10 = v3127;

    // 0x142251364: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5540;

    // 0x14225137c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4799;

    // 0x142251380: mov r10, qword ptr [rbp - 0x30]
    r10 = v5414;

    // 0x1422513c2: mov r10, qword ptr [rbp - 0x10]
    r10 = v5435;

    // 0x14225141b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3101;

    // 0x142251422: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5452;

    // 0x14225143a: mov r13, qword ptr [rbp - 0x38]
    r13 = v4661;

    // 0x14225143e: imul rax, r13
    rax = v6089;

    // 0x142251442: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4395;

    // 0x14225144f: mov rsi, rdx
    rsi = v6121;

    // 0x142251469: mov r8, qword ptr [rbp - 0x68]
    r8 = v2834;

    // 0x142251476: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2885;

    // 0x14225147a: imul rdx, rbx
    rdx = v6133;

    // 0x1422514a1: imul rdi, qword ptr [rbp - 8]
    rdi = v6184;

    // 0x1422514b3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3142;

    // 0x1422514ba: xor rdi, rsi
    rdi = t147;

    // 0x1422514bd: imul rdi, rsi
    rdi = t148;

    // 0x1422514c1: mov rcx, rdi
    rcx = v6241;

    // 0x1422514c4: shr rcx, 0x3c
    rcx = t149;

    // 0x1422514c8: mov rax, rdi
    rax = v6241;

    // 0x1422514cb: shr rax, 0x20
    rax = t150;

    // 0x1422514cf: shr rax, cl
    rax = t151;

    // 0x1422514dc: mov r9, qword ptr [rbp - 0x88]
    r9 = v5364;

    // 0x1422514e7: xor rax, rdi
    rax = t152;

    // 0x1422514ea: imul rax, rsi
    rax = t153;

    // 0x1422514f8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3875;

    // 0x1422514ff: xor rsi, rdx
    rsi = t154;

    // 0x142251502: imul rsi, rdx
    rsi = t155;

    // 0x142251506: mov rcx, rsi
    rcx = v6307;

    // 0x142251509: shr rcx, 0x3c
    rcx = t156;

    // 0x14225150d: mov rdi, rsi
    rdi = v6307;

    // 0x142251510: shr rdi, 0x20
    rdi = t157;

    // 0x142251514: shr rdi, cl
    rdi = t158;

    // 0x142251517: xor rax, qword ptr [rbp - 0x50]
    rax = t159;

    // 0x14225151b: xor rdi, rsi
    rdi = t160;

    // 0x14225151e: imul rdi, rdx
    rdi = t161;

    // 0x142251522: xor rdi, qword ptr [rbp - 0x58]
    rdi = t162;

    // 0x142251529: mov r15, r8
    r15 = v6143;

    // 0x142251538: add rdi, rax
    rdi = t163;

    // 0x14225153b: mov r10, rdi
    r10 = v6384;

    // 0x14225154c: mov r9, qword ptr [rbp - 0x70]
    r9 = v3127;

    // 0x142251550: mov rsi, r9
    rsi = v6407;

    // 0x142251553: xor rsi, rdx
    rsi = v6405;

    // 0x14225155a: mov rcx, rsi
    rcx = v6418;

    // 0x142251561: mov rax, rsi
    rax = v6418;

    // 0x142251575: mov r8, r9
    r8 = v6407;

    // 0x142251578: mov r14, r9
    r14 = v6407;

    // 0x14225157b: xor r8, rdi
    r8 = v6447;

    // 0x142251582: mov rcx, r8
    rcx = v6460;

    // 0x142251589: mov r9, r8
    r9 = v6460;

    // 0x1422515bb: mov rdi, r14
    rdi = v6451;

    // 0x1422515be: xor rdi, rsi
    rdi = v6527;

    // 0x1422515c5: mov rcx, rdi
    rcx = v6538;

    // 0x1422515cc: mov r8, rdi
    r8 = v6538;

    // 0x1422515f7: mov r8, r14
    r8 = v6451;

    // 0x1422515fa: xor r8, rdi
    r8 = v6594;

    // 0x142251601: mov rcx, r8
    rcx = v6605;

    // 0x142251608: mov r9, r8
    r9 = v6605;

    // 0x142251636: add rdi, r10
    rdi = t164;

    // 0x142251639: imul rdi, qword ptr [rbp - 0x20]
    rdi = t165;

    // 0x14225163e: mov r9, r13
    r9 = v6097;

    // 0x142251651: sub rdx, rdi
    rdx = t166;

    // 0x14225165c: imul rdx, r8
    rdx = v6695;

    // 0x14225166e: mov r10, rcx
    r10 = v6731;

    // 0x14225167f: mov r8, r14
    r8 = v6451;

    // 0x142251682: xor r8, rsi
    r8 = v6751;

    // 0x142251689: mov rcx, r8
    rcx = v6762;

    // 0x142251690: mov r9, r8
    r9 = v6762;

    // 0x1422516a4: add rdx, rdi
    rdx = t167;

    // 0x1422516a7: sub r9, rdx
    r9 = t168;

    // 0x1422516b4: add r8, r9
    r8 = t169;

    // 0x1422516bb: add r8, rdx
    r8 = v6809;

    // 0x1422516c8: mov rsi, r14
    rsi = v6451;

    // 0x1422516cb: xor rsi, rdx
    rsi = v6847;

    // 0x1422516d2: mov rcx, rsi
    rcx = v6858;

    // 0x1422516d9: mov rax, rsi
    rax = v6858;

    // 0x1422516ed: mov r9, r14
    r9 = v6451;

    // 0x1422516f0: xor r9, rdi
    r9 = v6887;

    // 0x1422516f7: mov rcx, r9
    rcx = v6898;

    // 0x1422516fe: mov r10, r9
    r10 = v6898;

    // 0x142251726: mov r13, rcx
    r13 = v6958;

    // 0x14225173a: mov rsi, r14
    rsi = v6451;

    // 0x14225173d: xor rsi, rdx
    rsi = v6978;

    // 0x142251744: mov rcx, rsi
    rcx = v6989;

    // 0x14225174b: mov rdi, rsi
    rdi = v6989;

    // 0x14225177d: mov rsi, r14
    rsi = v6451;

    // 0x142251780: mov r10, r14
    r10 = v6451;

    // 0x142251783: xor rsi, rdx
    rsi = v7056;

    // 0x14225178a: mov rcx, rsi
    rcx = v7069;

    // 0x142251791: mov r9, rsi
    r9 = v7069;

    // 0x1422517b2: mov r9, rcx
    r9 = v7118;

    // 0x1422517bc: mov rdx, r15
    rdx = v6363;

    // 0x1422517c7: mov rdi, rbx
    rdi = v6168;

    // 0x1422517ce: mov rbx, r15
    rbx = v6363;

    // 0x1422517d1: mov rsi, r8
    rsi = v6839;

    // 0x1422517d4: neg rsi
    rsi = t170;

    // 0x1422517e1: sub r15, r8
    r15 = t171;

    // 0x1422517eb: imul r15, rcx
    r15 = v7178;

    // 0x1422517fa: mov r9, rdx
    r9 = v7224;

    // 0x142251807: xor r10, rdx
    r10 = v7228;

    // 0x14225180e: mov rcx, r10
    rcx = v7237;

    // 0x142251815: mov r14, r10
    r14 = v7237;

    // 0x142251837: mov r10, rsi
    r10 = v7168;

    // 0x14225183a: sub r10, r15
    r10 = t172;

    // 0x14225184a: add rax, r10
    rax = t173;

    // 0x142251851: add r15, rax
    r15 = v7199;

    // 0x142251854: sub rsi, r15
    rsi = t174;

    // 0x142251861: mov r9, r11
    r9 = v5948;

    // 0x142251864: mov r12, r11
    r12 = v5948;

    // 0x142251867: xor r12, r14
    r12 = v7361;

    // 0x14225186e: mov rcx, r12
    rcx = v7374;

    // 0x142251875: mov r11, r12
    r11 = v7374;

    // 0x142251889: add rdx, rsi
    rdx = t175;

    // 0x14225189d: mov r12, r9
    r12 = v7363;

    // 0x1422518a0: xor r12, rsi
    r12 = v7424;

    // 0x1422518a7: mov rcx, r12
    rcx = v7435;

    // 0x1422518ae: mov r14, r12
    r14 = v7435;

    // 0x1422518cc: mov r12, r9
    r12 = v7363;

    // 0x1422518cf: mov rdi, r9
    rdi = v7363;

    // 0x1422518d2: xor r12, rsi
    r12 = v7482;

    // 0x1422518d9: mov rcx, r12
    rcx = v7495;

    // 0x1422518e0: mov r13, r12
    r13 = v7495;

    // 0x142251911: mov r9, qword ptr [rbp - 8]
    r9 = v2853;

    // 0x14225191c: imul rdx, rbx
    rdx = v7405;

    // 0x142251935: mov r11, rdi
    r11 = v7486;

    // 0x142251938: xor r11, rsi
    r11 = v7597;

    // 0x14225193f: mov rcx, r11
    rcx = v7608;

    // 0x142251946: mov r13, r11
    r13 = v7608;

    // 0x14225197b: mov rsi, rdi
    rsi = v7486;

    // 0x14225197e: mov r11, rdi
    r11 = v7486;

    // 0x142251988: xor rsi, r13
    rsi = v7681;

    // 0x14225198f: mov rcx, rsi
    rcx = v7705;

    // 0x142251996: mov rdi, rsi
    rdi = v7705;

    // 0x1422519b8: add r10, rdi
    r10 = t176;

    // 0x1422519bb: sub r10, rax
    r10 = v7772;

    // 0x1422519be: sub r10, rdx
    r10 = t177;

    // 0x1422519cb: add rax, r10
    rax = t178;

    // 0x1422519ce: add r8, qword ptr [rbp - 0xf8]
    r8 = t179;

    // 0x1422519d5: add r8, r15
    r8 = t180;

    // 0x1422519d8: add r8, rdx
    r8 = t181;

    // 0x1422519e5: add rcx, r8
    rcx = t182;

    // 0x1422519ec: add rcx, rax
    rcx = v7832;

    // 0x1422519ef: mov r8, rcx
    r8 = v7844;

    // 0x1422519f6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x1422519fa: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5954;

    // 0x1422519fe: sub rcx, rdx
    rcx = v7865;

    // 0x142251a01: mov rax, rcx
    rax = v7869;

    // 0x142251a04: mov rsi, rcx
    rsi = v7869;

    // 0x142251a07: mov r10, qword ptr [rbp - 0x20]
    r10 = v4622;

    // 0x142251a0b: imul rax, r10
    rax = t183;

    // 0x142251a0f: mov r15, qword ptr [rbp - 0x38]
    r15 = v6731;

    // 0x142251a13: or r15, qword ptr [rbp - 0x10]
    r15 = v6703;

    // 0x142251a17: lea rcx, [rax + rdx]
    rcx = v7883;

    // 0x142251a1b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3033;

    // 0x142251a22: sub rdx, rcx
    rdx = t184;

    // 0x142251a25: imul rdx, r15
    rdx = v7900;

    // 0x142251a30: add rax, rdx
    rax = t185;

    // 0x142251a33: sub rsi, rax
    rsi = t186;

    // 0x142251a36: mov rax, r11
    rax = v7685;

    // 0x142251a39: sub rax, rcx
    rax = t187;

    // 0x142251a3c: add rcx, rdx
    rcx = t188;

    // 0x142251a3f: sub rax, rdx
    rax = t189;

    // 0x142251a42: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7266;

    // 0x142251a46: or rdx, qword ptr [rbp - 0x50]
    rdx = v7186;

    // 0x142251a51: imul rsi, rdx
    rsi = v7931;

    // 0x142251a55: add rcx, rsi
    rcx = t190;

    // 0x142251a58: sub rax, rsi
    rax = t191;

    // 0x142251a5b: mov rdx, r9
    rdx = v7736;

    // 0x142251a5e: or rdx, rbx
    rdx = v7571;

    // 0x142251a65: imul rax, rdx
    rax = v7997;

    // 0x142251a69: add rax, rcx
    rax = t192;

    // 0x142251a76: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3007;

    // 0x142251a7d: sub rdi, r14
    rdi = v8041;

    // 0x142251a85: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2994;

    // 0x142251a8c: sbb rsi, r12
    rsi = v8053;

    // 0x142251a8f: mov r11, qword ptr [rbp - 0x118]
    r11 = v7118;

    // 0x142251a9d: mov r13, qword ptr [rbp - 0x68]
    r13 = v2834;

    // 0x142251aa1: mov rdx, qword ptr [rbp - 8]
    rdx = v2853;

    // 0x142251aa8: mov cl, byte ptr [rbp - 0x58]
    rcx = t193;

    // 0x142251aab: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2915;

    // 0x142251ab2: or cl, bl
    rcx = t193;

    // 0x142251abb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x142251ac9: setne al
    rax = t194;

    // 0x142251acc: or al, bl
    rax = t194;

    // 0x142251ace: and al, cl
    rax = t195;

    // 0x142251ad3: or rax, rdx
    rax = v8076;

    // 0x142251ad6: or rax, r9
    rax = v8143;

    // 0x142251add: mov rcx, rsi
    rcx = v8055;

    // 0x142251ae7: or rdx, rcx
    rdx = v8170;

    // 0x142251aea: add rax, r14
    rax = v8039;

    // 0x142251b02: mov rsi, r13
    rsi = v8072;

    // 0x142251b08: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3020;

    // 0x142251b0f: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3099;

    // 0x142251b16: sub rcx, r13
    rcx = t196;

    // 0x142251b19: sub rcx, rax
    rcx = t197;

    // 0x142251b26: add rdx, rcx
    rdx = t198;

    // 0x142251b29: mov rdi, qword ptr [rbp - 0x100]
    rdi = v7967;

    // 0x142251b33: mov rcx, r10
    rcx = v7881;

    // 0x142251b36: or rcx, rdi
    rcx = t199;

    // 0x142251b39: mov r15, rdi
    r15 = v8267;

    // 0x142251b43: imul rdx, rcx
    rdx = t200;

    // 0x142251b54: mov rsi, r13
    rsi = v8237;

    // 0x142251b57: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3033;

    // 0x142251b64: lea r14, [rax + rdx]
    r14 = t201;

    // 0x142251b68: sub rdi, r14
    rdi = t202;

    // 0x142251b75: add r12, rdi
    r12 = t203;

    // 0x142251b86: sub rdi, r14
    rdi = t204;

    // 0x142251b89: mov r8, qword ptr [rbp - 0x48]
    r8 = v7571;

    // 0x142251b8d: imul r12, r8
    r12 = v8341;

    // 0x142251b91: sub rdi, r12
    rdi = t205;

    // 0x142251b9e: add r14, rdi
    r14 = t206;

    // 0x142251ba4: add rax, rdx
    rax = t207;

    // 0x142251ba7: add rax, r12
    rax = t208;

    // 0x142251bb4: add rdx, rax
    rdx = t209;

    // 0x142251bbf: add rdx, r14
    rdx = v8413;

    // 0x142251bd3: imul rax, r8
    rax = v8457;

    // 0x142251be5: mov r14, r13
    r14 = v8237;

    // 0x142251c03: add rax, rsi
    rax = v8485;

    // 0x142251c14: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3073;

    // 0x142251c1b: sub rdx, rsi
    rdx = v8532;

    // 0x142251c23: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3060;

    // 0x142251c2a: sbb rcx, rdi
    rcx = v8544;

    // 0x142251c2d: mov rax, qword ptr [rbp - 8]
    rax = v8150;

    // 0x142251c38: or rdx, rcx
    rdx = v8556;

    // 0x142251c3b: add rax, rsi
    rax = v8530;

    // 0x142251c49: mov rax, qword ptr [rbp - 0xc8]
    rax = v3086;

    // 0x142251c50: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7486;

    // 0x142251c57: sub rcx, rax
    rcx = t210;

    // 0x142251c5a: mov r9, qword ptr [rbp - 0x40]
    r9 = v8007;

    // 0x142251c5e: imul rcx, r9
    rcx = v8614;

    // 0x142251c62: add rcx, rax
    rcx = t211;

    // 0x142251c6c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3875;

    // 0x142251c73: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3142;

    // 0x142251c7a: or r11, r12
    r11 = t212;

    // 0x142251c7d: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3114;

    // 0x142251c84: sub rdx, r11
    rdx = t213;

    // 0x142251c87: mov r13, r10
    r13 = v7881;

    // 0x142251c8a: mov rax, r10
    rax = v7881;

    // 0x142251c8d: mov r10, qword ptr [rbp - 0x108]
    r10 = v7889;

    // 0x142251c94: or rax, r10
    rax = t214;

    // 0x142251c97: imul rax, rdx
    rax = t215;

    // 0x142251ca9: lea rdi, [r11 + rax]
    rdi = t216;

    // 0x142251cad: sub rsi, rdi
    rsi = t217;

    // 0x142251cba: add rdx, rsi
    rdx = t218;

    // 0x142251cbd: mov r14, r13
    r14 = v8668;

    // 0x142251cc0: mov r8, r13
    r8 = v8668;

    // 0x142251cc3: imul r14, r11
    r14 = t219;

    // 0x142251cc7: mov rsi, r12
    rsi = v8649;

    // 0x142251cca: sub rsi, r11
    rsi = t220;

    // 0x142251cd7: imul r12, r14
    r12 = t221;

    // 0x142251cdb: add rsi, r12
    rsi = t222;

    // 0x142251cde: imul rsi, r15
    rsi = v8735;

    // 0x142251ce2: mov r15, rsi
    r15 = v8743;

    // 0x142251ce5: mov r13, qword ptr [rbp - 0x50]
    r13 = v7186;

    // 0x142251ce9: imul rdx, r13
    rdx = v8703;

    // 0x142251ced: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4416;

    // 0x142251cf4: sub rcx, r11
    rcx = t223;

    // 0x142251cf7: sub rcx, rdx
    rcx = t224;

    // 0x142251cfa: sub rcx, rax
    rcx = t225;

    // 0x142251cfd: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7266;

    // 0x142251d05: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5954;

    // 0x142251d09: sub rsi, r11
    rsi = t226;

    // 0x142251d0c: add rax, rdx
    rax = t227;

    // 0x142251d0f: add rax, rcx
    rax = v8797;

    // 0x142251d12: sub r12, r15
    r12 = t228;

    // 0x142251d15: add r12, rsi
    r12 = t229;

    // 0x142251d18: sub rsi, rax
    rsi = t230;

    // 0x142251d1b: add rdx, rdi
    rdx = t231;

    // 0x142251d1e: add rdx, rcx
    rdx = v8837;

    // 0x142251d21: imul rsi, r9
    rsi = v8829;

    // 0x142251d25: add rdx, rsi
    rdx = t232;

    // 0x142251d28: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2673;

    // 0x142251d36: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3127;

    // 0x142251d3a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4949;

    // 0x142251d41: sub rcx, rsi
    rcx = t233;

    // 0x142251d44: mov rax, r8
    rax = v8713;

    // 0x142251d47: imul rax, rcx
    rax = t234;

    // 0x142251d4b: mov r8, rcx
    r8 = v8882;

    // 0x142251d4e: add rsi, rax
    rsi = t235;

    // 0x142251d51: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6055;

    // 0x142251d55: sub rcx, rsi
    rcx = t236;

    // 0x142251d58: imul rcx, r10
    rcx = v8908;

    // 0x142251d6a: sub rdx, rsi
    rdx = t237;

    // 0x142251d6d: add rsi, rcx
    rsi = t238;

    // 0x142251d7a: sub rdi, rsi
    rdi = t239;

    // 0x142251d7d: imul rdi, r13
    rdi = v8947;

    // 0x142251d81: sub rdx, rcx
    rdx = t240;

    // 0x142251d84: sub rdx, rdi
    rdx = t241;

    // 0x142251d91: add r10, rdx
    r10 = t242;

    // 0x142251d94: add rcx, rax
    rcx = t243;

    // 0x142251d97: mov rax, r8
    rax = v8896;

    // 0x142251d9a: sub rax, rcx
    rax = t244;

    // 0x142251d9d: add rsi, rdi
    rsi = t245;

    // 0x142251da0: sub rax, rdi
    rax = t246;

    // 0x142251da7: add rsi, r10
    rsi = v9003;

    // 0x142251daa: sub rax, r10
    rax = v9011;

    // 0x142251dad: mov r8, qword ptr [rbp - 0x40]
    r8 = v8007;

    // 0x142251db1: imul rax, r8
    rax = v9031;

    // 0x142251db5: add rax, rsi
    rax = t247;

    // 0x142251dc9: imul rax, r14
    rax = t248;

    // 0x142251dcd: add rax, r11
    rax = t249;

    // 0x142251dd0: add rax, r15
    rax = t250;

    // 0x142251dd3: imul r12, r8
    r12 = v8821;

    // 0x142251dd7: add r12, rax
    r12 = t251;

    // 0x142251de8: or rax, qword ptr [rbp - 0xe0]
    rax = v2915;

    // 0x142251def: or rax, rbx
    rax = v8781;

    // 0x142251df2: or rax, r8
    rax = v9039;

    // 0x142251dff: imul rdx, rax
    rdx = v9139;

    // 0x142251e10: imul rax, qword ptr [rbp - 0x168]
    rax = v3155;

    // 0x142251e1f: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3181;

    // 0x142251e37: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3168;

    // 0x142251e51: mov rcx, qword ptr [rbp - 8]
    rcx = v8150;

    // 0x142251e59: mov rax, rcx
    rax = v9210;

    // 0x142251e5c: mul rdx
    rax = v9194;

    // 0x142251e5f: or rdx, rsi
    rdx = v9212;

    // 0x142251e7e: mov r12, r9
    r12 = v8865;

    // 0x142251e81: mov rax, qword ptr [rbp - 0x190]
    rax = v3047;

    // 0x142251e88: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3194;

    // 0x142251e8f: sub rsi, rax
    rsi = t252;

    // 0x142251e92: imul rsi, qword ptr [rbp - 0x98]
    rsi = t253;

    // 0x142251e9a: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2818;

    // 0x142251ea1: sub rdx, rax
    rdx = t254;

    // 0x142251ea4: add rax, rsi
    rax = t255;

    // 0x142251ea7: sub rdx, rsi
    rdx = t256;

    // 0x142251eaa: imul rdx, r8
    rdx = v9304;

    // 0x142251eae: add rdx, rax
    rdx = t257;

    // 0x142251ec2: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3220;

    // 0x142251ec9: sub rdx, rsi
    rdx = v9339;

    // 0x142251ed1: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3207;

    // 0x142251ed8: sbb rax, rdi
    rax = v9351;

    // 0x142251edf: mov r8, rax
    r8 = v9361;

    // 0x142251ee2: mov rax, rcx
    rax = v9210;

    // 0x142251ee8: or rdx, r8
    rdx = v9365;

    // 0x142251eeb: add rax, rsi
    rax = v9337;

    // 0x142251f09: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6384;

    // 0x142251f0d: sub rax, rcx
    rax = t258;

    // 0x142251f10: imul rax, r13
    rax = v9423;

    // 0x142251f14: add rax, rcx
    rax = t259;

    // 0x142251f17: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7295;

    // 0x142251f1e: sub rdx, rax
    rdx = t260;

    // 0x142251f2b: add rcx, rdx
    rcx = t261;

    // 0x142251f32: add rcx, rax
    rcx = v9435;

    // 0x142251f35: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7754;

    // 0x142251f3c: sub rdx, rcx
    rdx = t262;

    // 0x142251f49: add rax, rdx
    rax = t263;

    // 0x142251f4c: add rcx, qword ptr [rbp - 0xf8]
    rcx = t264;

    // 0x142251f5d: add rdx, rcx
    rdx = t265;

    // 0x142251f60: mov r11, qword ptr [rbp - 0x78]
    r11 = v7736;

    // 0x142251f68: add rdx, rax
    rdx = v9505;

    // 0x142251f7c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4622;

    // 0x142251f80: imul rax, rcx
    rax = t266;

    // 0x142251f8e: imul rdx, rcx
    rdx = t267;

    // 0x142251f9c: add rcx, rdx
    rcx = t268;

    // 0x142251f9f: imul rcx, qword ptr [rbp - 0x10]
    rcx = v9554;

    // 0x142251fa4: sub rdx, rcx
    rdx = t269;

    // 0x142251fb1: add rsi, rdx
    rsi = t270;

    // 0x142251fb9: sub rdx, rsi
    rdx = v9566;

    // 0x142251fc6: add rdi, rdx
    rdi = t271;

    // 0x142251fc9: imul rdi, r13
    rdi = v9598;

    // 0x142251fcd: sub rdx, rdi
    rdx = t272;

    // 0x142251fda: add r8, rdx
    r8 = t273;

    // 0x142251fe1: sub rdx, r8
    rdx = v9610;

    // 0x142251fee: add r9, rdx
    r9 = t274;

    // 0x142251ff1: imul r9, qword ptr [rbp - 0x48]
    r9 = v9642;

    // 0x142251ff6: sub rdx, r9
    rdx = t275;

    // 0x142252003: add r10, rdx
    r10 = t276;

    // 0x14225200a: add rax, qword ptr [rbp - 0xa0]
    rax = t277;

    // 0x142252011: add rax, rcx
    rax = t278;

    // 0x142252014: add rax, rsi
    rax = v9684;

    // 0x142252017: add rax, rdi
    rax = t279;

    // 0x14225201a: add rax, r8
    rax = v9700;

    // 0x14225201d: add rax, r9
    rax = t280;

    // 0x142252020: add rax, r10
    rax = v9716;

    // 0x14225202d: add rcx, rax
    rcx = t281;

    // 0x142252030: add rcx, qword ptr [rbp - 0x80]
    rcx = t282;

    // 0x14225203b: pop rbp
    rbp = v2057;

    // 0x14047f3e2: mov rsp, r12
    rsp = v9268;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8029;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8436;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8509;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8628;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8857;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9045;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9090;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9155;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9316;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146684: mov rsi, r8
    rsi = v9782;

    // 0x140146687: mov rdi, rdx
    rdi = v9832;

    // 0x14014668a: shl r9, 2
    r9 = t283;

    // 0x14014668e: or r9, rcx
    r9 = t284;

    // 0x14014669b: mov rdx, r9
    rdx = v9969;

    // 0x14014669e: imul rdx, rax
    rdx = t285;

    // 0x1401466a2: mov r15, rdx
    r15 = v9980;

    // 0x1401466a5: shr r15, 0x20
    r15 = t286;

    // 0x1401466a9: mov rcx, rdx
    rcx = v9980;

    // 0x1401466ac: shr rcx, 0x3c
    rcx = t287;

    // 0x1401466b0: shr r15, cl
    r15 = t288;

    // 0x1401466b3: xor r15, rdx
    r15 = t289;

    // 0x1401466b6: imul r15, rax
    r15 = t290;

    // 0x1401466ba: xor r15, r9
    r15 = t291;

    // 0x1401466bd: movzx ebx, word ptr [rdi + 0x3e]
    rbx = 0x0;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    rbp = t292;

    // 0x1401466c8: mov eax, ebp
    rax = t292;

    // 0x1401466ca: xor eax, ebx
    rax = t292;

    // 0x1401466cc: movzx eax, ax
    rax = t293;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    rbp = t294;

    // 0x140146746: mov eax, ebp
    rax = t294;

    // 0x140146748: xor eax, ebx
    rax = t294;

    // 0x14014674a: movzx eax, ax
    rax = t295;

    // 0x140146779: mov r12, rax
    r12 = v10083;

    // 0x14014677c: mov ecx, ebp
    rcx = t294;

    // 0x14014677e: xor ecx, eax
    rcx = t294;

    // 0x140146780: movzx eax, cx
    rax = t296;

    // 0x140146783: mov r13, rsi
    r13 = v9958;

    // 0x140146791: lea r14, [rbx + r12]
    r14 = 0x0;

    // 0x14014679f: imul rax, r15
    rax = t297;

    // 0x1401467ad: xor r9, rcx
    r9 = t298;

    // 0x1401467b0: xor r9, rax
    r9 = t299;

    // 0x1401467bd: imul rax, r15
    rax = t300;

    // 0x1401467c8: sub r10, rax
    r10 = t301;

    // 0x1401467cb: mov rcx, rsi
    rcx = v9958;

    // 0x1401467ce: mov rdx, r9
    rdx = v10146;

    // 0x1401467d1: mov r8, r14
    r8 = v10129;

    // 0x1401467d4: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t302;
    *(uint8_t*)0x7fff001fee4e = t303;
    *(uint8_t*)0x7fff001fee4d = t304;
    *(uint8_t*)0x7fff001fee4c = t305;
    *(uint8_t*)0x7fff001fee4b = t306;
    *(uint8_t*)0x7fff001fee4a = t307;
    *(uint8_t*)0x7fff001fee49 = t308;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t309;
    *(uint8_t*)0x7fff001fee76 = t310;
    *(uint8_t*)0x7fff001fee75 = t311;
    *(uint8_t*)0x7fff001fee74 = t312;
    *(uint8_t*)0x7fff001fee73 = t313;
    *(uint8_t*)0x7fff001fee72 = t314;
    *(uint8_t*)0x7fff001fee71 = t315;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t316;
    *(uint8_t*)0x7fff001fee96 = t317;
    *(uint8_t*)0x7fff001fee95 = t318;
    *(uint8_t*)0x7fff001fee94 = t319;
    *(uint8_t*)0x7fff001fee93 = t320;
    *(uint8_t*)0x7fff001fee92 = t321;
    *(uint8_t*)0x7fff001fee91 = t322;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t323;
    *(uint8_t*)0x7fff001feece = t324;
    *(uint8_t*)0x7fff001feecd = t325;
    *(uint8_t*)0x7fff001feecc = t326;
    *(uint8_t*)0x7fff001feecb = t327;
    *(uint8_t*)0x7fff001feeca = t328;
    *(uint8_t*)0x7fff001feec9 = t329;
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
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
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
    *(uint8_t*)0x7fff001fef2f = t337;
    *(uint8_t*)0x7fff001fef2e = t338;
    *(uint8_t*)0x7fff001fef2d = t339;
    *(uint8_t*)0x7fff001fef2c = t340;
    *(uint8_t*)0x7fff001fef2b = t341;
    *(uint8_t*)0x7fff001fef2a = t342;
    *(uint8_t*)0x7fff001fef29 = t343;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t344;
    *(uint8_t*)0x7fff001fef3e = t345;
    *(uint8_t*)0x7fff001fef3d = t346;
    *(uint8_t*)0x7fff001fef3c = t347;
    *(uint8_t*)0x7fff001fef3b = t348;
    *(uint8_t*)0x7fff001fef3a = t349;
    *(uint8_t*)0x7fff001fef39 = t350;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t351;
    *(uint8_t*)0x7fff001fef46 = t352;
    *(uint8_t*)0x7fff001fef45 = t353;
    *(uint8_t*)0x7fff001fef44 = t354;
    *(uint8_t*)0x7fff001fef43 = t355;
    *(uint8_t*)0x7fff001fef42 = t356;
    *(uint8_t*)0x7fff001fef41 = t357;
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
    *(uint8_t*)0x7fff001fef67 = t358;
    *(uint8_t*)0x7fff001fef66 = t359;
    *(uint8_t*)0x7fff001fef65 = t360;
    *(uint8_t*)0x7fff001fef64 = t361;
    *(uint8_t*)0x7fff001fef63 = t362;
    *(uint8_t*)0x7fff001fef62 = t363;
    *(uint8_t*)0x7fff001fef61 = t364;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t365;
    *(uint8_t*)0x7fff001fef96 = t366;
    *(uint8_t*)0x7fff001fef95 = t367;
    *(uint8_t*)0x7fff001fef94 = t368;
    *(uint8_t*)0x7fff001fef93 = t369;
    *(uint8_t*)0x7fff001fef92 = t370;
    *(uint8_t*)0x7fff001fef91 = t371;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t372;
    *(uint8_t*)0x7fff001fef9e = t373;
    *(uint8_t*)0x7fff001fef9d = t374;
    *(uint8_t*)0x7fff001fef9c = t375;
    *(uint8_t*)0x7fff001fef9b = t376;
    *(uint8_t*)0x7fff001fef9a = t377;
    *(uint8_t*)0x7fff001fef99 = t378;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t379;
    *(uint8_t*)0x7fff001fefb6 = t380;
    *(uint8_t*)0x7fff001fefb5 = t381;
    *(uint8_t*)0x7fff001fefb4 = t382;
    *(uint8_t*)0x7fff001fefb3 = t383;
    *(uint8_t*)0x7fff001fefb2 = t384;
    *(uint8_t*)0x7fff001fefb1 = t385;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040a018: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a5cd27: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a5cd38: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14225094d: push rbp
    *(uint8_t*)0x7fff001fee37 = t358;
    *(uint8_t*)0x7fff001fee36 = t359;
    *(uint8_t*)0x7fff001fee35 = t360;
    *(uint8_t*)0x7fff001fee34 = t361;
    *(uint8_t*)0x7fff001fee33 = t362;
    *(uint8_t*)0x7fff001fee32 = t363;
    *(uint8_t*)0x7fff001fee31 = t364;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14225095c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x2b;
    *(uint8_t*)0x7fff001fed3e = 0x29;
    *(uint8_t*)0x7fff001fed3d = 0x3a;
    *(uint8_t*)0x7fff001fed3c = 0xd5;
    *(uint8_t*)0x7fff001fed3b = 0x4d;
    *(uint8_t*)0x7fff001fed3a = 0x8a;
    *(uint8_t*)0x7fff001fed39 = 0xa8;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x142250968: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t386;
    *(uint8_t*)0x7fff001fedf6 = t387;
    *(uint8_t*)0x7fff001fedf5 = t388;
    *(uint8_t*)0x7fff001fedf4 = t389;
    *(uint8_t*)0x7fff001fedf3 = t390;
    *(uint8_t*)0x7fff001fedf2 = t391;
    *(uint8_t*)0x7fff001fedf1 = t392;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x142250998: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1282c10aa1fdcbd6;

    // 0x1422509a1: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2853;

    // 0x1422509b1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x38f5696934d6ebc4;

    // 0x1422509b7: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2885;

    // 0x1422509c7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x38f5696934d6ebc3;

    // 0x1422509d0: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2915;

    // 0x142250a13: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2994;

    // 0x142250a1f: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3007;

    // 0x142250a2b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t393;
    *(uint8_t*)0x7fff001fed9e = t394;
    *(uint8_t*)0x7fff001fed9d = t395;
    *(uint8_t*)0x7fff001fed9c = t396;
    *(uint8_t*)0x7fff001fed9b = t397;
    *(uint8_t*)0x7fff001fed9a = t398;
    *(uint8_t*)0x7fff001fed99 = t399;
    *(uint64_t*)0x7fff001fed98 = v3020;

    // 0x142250a37: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3033;

    // 0x142250a3e: mov edi, dword ptr [r12 + 0x50]
    *(bytes<0>*)<sym> = t400;

    // 0x142250a43: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t401;
    *(uint8_t*)0x7fff001feca6 = t402;
    *(uint8_t*)0x7fff001feca5 = t403;
    *(uint8_t*)0x7fff001feca4 = t404;
    *(uint8_t*)0x7fff001feca3 = t320;
    *(uint8_t*)0x7fff001feca2 = t321;
    *(uint8_t*)0x7fff001feca1 = t322;
    *(uint64_t*)0x7fff001feca0 = v3047;

    // 0x142250a4f: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3060;

    // 0x142250a5b: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3073;

    // 0x142250a6a: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t405;
    *(uint8_t*)0x7fff001fed6e = t406;
    *(uint8_t*)0x7fff001fed6d = t407;
    *(uint8_t*)0x7fff001fed6c = t408;
    *(uint8_t*)0x7fff001fed6b = t409;
    *(uint8_t*)0x7fff001fed6a = t410;
    *(uint8_t*)0x7fff001fed69 = t411;
    *(uint64_t*)0x7fff001fed68 = v3086;

    // 0x142250a81: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3101;

    // 0x142250a90: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t412;
    *(uint8_t*)0x7fff001fecde = t413;
    *(uint8_t*)0x7fff001fecdd = t414;
    *(uint8_t*)0x7fff001fecdc = t415;
    *(uint8_t*)0x7fff001fecdb = t416;
    *(uint8_t*)0x7fff001fecda = t417;
    *(uint8_t*)0x7fff001fecd9 = t418;
    *(uint64_t*)0x7fff001fecd8 = v3114;

    // 0x142250a9f: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3127;

    // 0x142250ab3: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t419;
    *(uint8_t*)0x7fff001fed8e = t420;
    *(uint8_t*)0x7fff001fed8d = t421;
    *(uint8_t*)0x7fff001fed8c = t422;
    *(uint8_t*)0x7fff001fed8b = t423;
    *(uint8_t*)0x7fff001fed8a = t424;
    *(uint8_t*)0x7fff001fed89 = t425;
    *(uint64_t*)0x7fff001fed88 = v3142;

    // 0x142250ac2: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t426;
    *(uint8_t*)0x7fff001fecce = t427;
    *(uint8_t*)0x7fff001feccd = t428;
    *(uint8_t*)0x7fff001feccc = t429;
    *(uint8_t*)0x7fff001feccb = t430;
    *(uint8_t*)0x7fff001fecca = t431;
    *(uint8_t*)0x7fff001fecc9 = t432;
    *(uint64_t*)0x7fff001fecc8 = v3155;

    // 0x142250ad1: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3168;

    // 0x142250ae0: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3181;

    // 0x142250aef: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t433;
    *(uint8_t*)0x7fff001fecae = t434;
    *(uint8_t*)0x7fff001fecad = t435;
    *(uint8_t*)0x7fff001fecac = t436;
    *(uint8_t*)0x7fff001fecab = t437;
    *(uint8_t*)0x7fff001fecaa = t438;
    *(uint8_t*)0x7fff001feca9 = t439;
    *(uint64_t*)0x7fff001feca8 = v3194;

    // 0x142250afe: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3207;

    // 0x142250b0d: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3220;

    // 0x142250c80: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t440;
    *(uint8_t*)0x7fff001fecc6 = t441;
    *(uint8_t*)0x7fff001fecc5 = t442;
    *(uint8_t*)0x7fff001fecc4 = t443;
    *(uint8_t*)0x7fff001fecc3 = t444;
    *(uint8_t*)0x7fff001fecc2 = t445;
    *(uint8_t*)0x7fff001fecc1 = t446;
    *(uint64_t*)0x7fff001fecc0 = v2818;

    // 0x142250c87: mov word ptr [rdx + r9], r10w
    *(uint8_t*)0x7fff001fec81 = t432;
    *(uint16_t*)0x7fff001fec80 = t447;

    // 0x142250cbd: mov word ptr [rcx + rdx], r11w
    *(uint8_t*)0x7fff001fec81 = t411;
    *(uint16_t*)0x7fff001fec80 = t448;

    // 0x142250cd2: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3354;

    // 0x142250cf3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3757;

    // 0x142250d04: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0xea;
    *(uint8_t*)0x7fff001fedce = 0xcb;
    *(uint8_t*)0x7fff001fedcd = 0x53;
    *(uint8_t*)0x7fff001fedcc = 0xea;
    *(uint8_t*)0x7fff001fedcb = 0x81;
    *(uint8_t*)0x7fff001fedca = 0x8e;
    *(uint8_t*)0x7fff001fedc9 = 0xc7;
    *(uint64_t*)0x7fff001fedc8 = v2834;

    // 0x142250d08: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x43;
    *(uint8_t*)0x7fff001fecd6 = 0xb2;
    *(uint8_t*)0x7fff001fecd5 = 0x6c;
    *(uint8_t*)0x7fff001fecd4 = 0xb9;
    *(uint8_t*)0x7fff001fecd3 = 0xe2;
    *(uint8_t*)0x7fff001fecd2 = 0x64;
    *(uint8_t*)0x7fff001fecd1 = 0xd0;
    *(uint64_t*)0x7fff001fecd0 = v3778;

    // 0x142250d1e: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xde;
    *(uint8_t*)0x7fff001fed4e = 0xd4;
    *(uint8_t*)0x7fff001fed4d = 0xce;
    *(uint8_t*)0x7fff001fed4c = 0x4e;
    *(uint8_t*)0x7fff001fed4b = 0x95;
    *(uint8_t*)0x7fff001fed4a = 0x3d;
    *(uint8_t*)0x7fff001fed49 = 0x3e;
    *(uint64_t*)0x7fff001fed48 = v3816;

    // 0x142250d29: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v3835;

    // 0x142250dbf: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t449;
    *(uint8_t*)0x7fff001fed66 = t450;
    *(uint8_t*)0x7fff001fed65 = t451;
    *(uint8_t*)0x7fff001fed64 = t452;
    *(uint8_t*)0x7fff001fed63 = t453;
    *(uint8_t*)0x7fff001fed62 = t454;
    *(uint8_t*)0x7fff001fed61 = t455;
    *(uint64_t*)0x7fff001fed60 = v3875;

    // 0x142250df5: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t456;
    *(uint8_t*)0x7fff001fedde = t457;
    *(uint8_t*)0x7fff001feddd = t458;
    *(uint8_t*)0x7fff001feddc = t459;
    *(uint8_t*)0x7fff001feddb = t460;
    *(uint8_t*)0x7fff001fedda = t461;
    *(uint8_t*)0x7fff001fedd9 = t462;
    *(uint64_t*)0x7fff001fedd8 = v3936;

    // 0x142250eec: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t463;
    *(uint8_t*)0x7fff001fede6 = t464;
    *(uint8_t*)0x7fff001fede5 = t465;
    *(uint8_t*)0x7fff001fede4 = t466;
    *(uint8_t*)0x7fff001fede3 = t467;
    *(uint8_t*)0x7fff001fede2 = t468;
    *(uint8_t*)0x7fff001fede1 = t469;
    *(uint64_t*)0x7fff001fede0 = v4259;

    // 0x142250efd: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3099;

    // 0x142250f07: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v4395;

    // 0x142250f18: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xdc;
    *(uint8_t*)0x7fff001fed06 = 0x94;
    *(uint8_t*)0x7fff001fed05 = 0xb1;
    *(uint8_t*)0x7fff001fed04 = 0xd1;
    *(uint8_t*)0x7fff001fed03 = 0x92;
    *(uint8_t*)0x7fff001fed02 = 0xe1;
    *(uint8_t*)0x7fff001fed01 = 0x34;
    *(uint64_t*)0x7fff001fed00 = v4416;

    // 0x142250f3a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4448;

    // 0x142250fb5: cmp r14, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x142250fb8: movups xmmword ptr [rsi + rdi], xmm3
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffffded4ce4e953d3e16;

    // 0x142250fc4: and ecx, ebx
    *(bytes<0>*)<sym> = t471;

    // 0x142250fc6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t472;
    *(uint8_t*)0x7fff001fee16 = t473;
    *(uint8_t*)0x7fff001fee15 = t474;
    *(uint8_t*)0x7fff001fee14 = t475;
    *(uint8_t*)0x7fff001fee13 = t476;
    *(uint8_t*)0x7fff001fee12 = t477;
    *(uint8_t*)0x7fff001fee11 = t478;
    *(uint64_t*)0x7fff001fee10 = v4622;

    // 0x142250fda: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb0371a659a47e5b6;

    // 0x142250fe3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4661;

    // 0x142251048: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t479;
    *(uint8_t*)0x7fff001fedd6 = t480;
    *(uint8_t*)0x7fff001fedd5 = t481;
    *(uint8_t*)0x7fff001fedd4 = t482;
    *(uint8_t*)0x7fff001fedd3 = t483;
    *(uint8_t*)0x7fff001fedd2 = t484;
    *(uint8_t*)0x7fff001fedd1 = t485;
    *(uint64_t*)0x7fff001fedd0 = v4799;

    // 0x14225108e: and esi, 0xa524fd
    *(bytes<0>*)<sym> = t486;

    // 0x14225109e: cmp rdx, rdi
    *(bytes<0>*)<sym> = t487;

    // 0x1422510a1: adc r9d, 0
    *(bytes<0>*)<sym> = t488;

    // 0x1422510a8: cmp rdx, rax
    *(bytes<0>*)<sym> = t489;

    // 0x1422510ab: sbb r9d, esi
    *(bytes<0>*)<sym> = t490;

    // 0x1422510ae: add r9d, 0xffd2927e
    *(bytes<0>*)<sym> = t491;

    // 0x1422510bc: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t492;
    *(uint8_t*)0x7fff001fed76 = t493;
    *(uint8_t*)0x7fff001fed75 = t494;
    *(uint8_t*)0x7fff001fed74 = t495;
    *(uint8_t*)0x7fff001fed73 = t496;
    *(uint8_t*)0x7fff001fed72 = t497;
    *(uint8_t*)0x7fff001fed71 = t498;
    *(uint64_t*)0x7fff001fed70 = v4949;

    // 0x142251111: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5033;

    // 0x14225122a: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t499;
    *(uint8_t*)0x7fff001fedae = t500;
    *(uint8_t*)0x7fff001fedad = t501;
    *(uint8_t*)0x7fff001fedac = t502;
    *(uint8_t*)0x7fff001fedab = t503;
    *(uint8_t*)0x7fff001fedaa = t504;
    *(uint8_t*)0x7fff001feda9 = t505;
    *(uint64_t*)0x7fff001feda8 = v5364;

    // 0x142251252: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t506;
    *(uint8_t*)0x7fff001fee06 = t507;
    *(uint8_t*)0x7fff001fee05 = t508;
    *(uint8_t*)0x7fff001fee04 = t509;
    *(uint8_t*)0x7fff001fee03 = t510;
    *(uint8_t*)0x7fff001fee02 = t511;
    *(uint8_t*)0x7fff001fee01 = t512;
    *(uint64_t*)0x7fff001fee00 = v5414;

    // 0x14225125e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5435;

    // 0x14225126f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5452;

    // 0x14225127a: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14225128f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5494;

    // 0x1422512b7: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v5540;

    // 0x1422512c1: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v5560;

    // 0x142251302: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14225130c: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142251368: cmp qword ptr [rbp - 0x90], rcx
    *(bytes<0>*)<sym> = v5494;

    // 0x142251384: mov qword ptr [rdx + rsi], r10
    *(uint8_t*)0x7fff001fec87 = t513;
    *(uint8_t*)0x7fff001fec86 = t514;
    *(uint8_t*)0x7fff001fec85 = t515;
    *(uint8_t*)0x7fff001fec84 = t516;
    *(uint8_t*)0x7fff001fec83 = t517;
    *(uint8_t*)0x7fff001fec82 = t518;
    *(uint8_t*)0x7fff001fec81 = t519;
    *(uint64_t*)0x7fff001fec80 = v5842;

    // 0x142251388: cmp qword ptr [rbp - 0x78], rcx
    *(bytes<0>*)<sym> = v5560;

    // 0x142251391: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422513a6: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422513b8: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422513dc: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5954;

    // 0x1422513e7: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142251417: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x8c;
    *(uint8_t*)0x7fff001fee06 = 0x6;
    *(uint8_t*)0x7fff001fee05 = 0x26;
    *(uint8_t*)0x7fff001fee04 = 0xd6;
    *(uint8_t*)0x7fff001fee03 = 0x46;
    *(uint8_t*)0x7fff001fee02 = 0x2b;
    *(uint8_t*)0x7fff001fee01 = 0xe5;
    *(uint64_t*)0x7fff001fee00 = v6055;

    // 0x1422514e3: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x66;
    *(uint64_t*)0x7fff001ff008 = v6222;

    // 0x14225153e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t520;
    *(uint8_t*)0x7fff001fee0e = t521;
    *(uint8_t*)0x7fff001fee0d = t522;
    *(uint8_t*)0x7fff001fee0c = t523;
    *(uint8_t*)0x7fff001fee0b = t524;
    *(uint8_t*)0x7fff001fee0a = t525;
    *(uint8_t*)0x7fff001fee09 = t526;
    *(uint64_t*)0x7fff001fee08 = v6384;

    // 0x142251658: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6703;

    // 0x142251671: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6731;

    // 0x142251729: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xed;
    *(uint8_t*)0x7fff001fed0e = 0x88;
    *(uint8_t*)0x7fff001fed0d = 0xad;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x88;
    *(uint8_t*)0x7fff001fed0a = 0x2e;
    *(uint8_t*)0x7fff001fed09 = 0xe1;
    *(uint64_t*)0x7fff001fed08 = v6958;

    // 0x14225176c: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x66;
    *(uint8_t*)0x7fff001fed16 = 0x3a;
    *(uint8_t*)0x7fff001fed15 = 0x1e;
    *(uint8_t*)0x7fff001fed14 = 0x86;
    *(uint8_t*)0x7fff001fed13 = 0x24;
    *(uint8_t*)0x7fff001fed12 = 0x9a;
    *(uint8_t*)0x7fff001fed11 = 0xca;
    *(uint64_t*)0x7fff001fed10 = v7038;

    // 0x1422517b5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x1b;
    *(uint8_t*)0x7fff001fed1e = 0x13;
    *(uint8_t*)0x7fff001fed1d = 0xa;
    *(uint8_t*)0x7fff001fed1c = 0xa0;
    *(uint8_t*)0x7fff001fed1b = 0xae;
    *(uint8_t*)0x7fff001fed1a = 0x75;
    *(uint8_t*)0x7fff001fed19 = 0xd4;
    *(uint64_t*)0x7fff001fed18 = v7118;

    // 0x1422517e7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7186;

    // 0x142251822: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7266;

    // 0x142251830: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x63;
    *(uint8_t*)0x7fff001feda6 = 0x2d;
    *(uint8_t*)0x7fff001feda5 = 0x49;
    *(uint8_t*)0x7fff001feda4 = 0x2e;
    *(uint8_t*)0x7fff001feda3 = 0x83;
    *(uint8_t*)0x7fff001feda2 = 0x5a;
    *(uint8_t*)0x7fff001feda1 = 0x85;
    *(uint64_t*)0x7fff001feda0 = v7295;

    // 0x142251920: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7571;

    // 0x14225196a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa89bf54ab0e5fb0a;

    // 0x142251981: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7486;

    // 0x1422519b1: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xa5;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0x39;
    *(uint8_t*)0x7fff001fedac = 0x98;
    *(uint8_t*)0x7fff001fedab = 0xfd;
    *(uint8_t*)0x7fff001fedaa = 0xd3;
    *(uint8_t*)0x7fff001feda9 = 0x73;
    *(uint64_t*)0x7fff001feda8 = v7754;

    // 0x1422519f2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t527;
    *(uint8_t*)0x7fff001fedb6 = t528;
    *(uint8_t*)0x7fff001fedb5 = t529;
    *(uint8_t*)0x7fff001fedb4 = t530;
    *(uint8_t*)0x7fff001fedb3 = t531;
    *(uint8_t*)0x7fff001fedb2 = t532;
    *(uint8_t*)0x7fff001fedb1 = t533;
    *(uint64_t*)0x7fff001fedb0 = v7844;

    // 0x142251a29: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7889;

    // 0x142251a4a: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7967;

    // 0x142251a61: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8007;

    // 0x142251ac2: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001fee47 = t534;
    *(uint8_t*)0x7fff001fee46 = t535;
    *(uint8_t*)0x7fff001fee45 = t536;
    *(uint8_t*)0x7fff001fee44 = t537;
    *(uint8_t*)0x7fff001fee43 = t538;
    *(uint8_t*)0x7fff001fee42 = t539;
    *(uint8_t*)0x7fff001fee41 = t540;
    *(uint64_t*)0x7fff001fee40 = v7852;

    // 0x142251ac5: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t541;
    *(uint8_t*)0x7fff001fee4e = t542;
    *(uint8_t*)0x7fff001fee4d = t543;
    *(uint8_t*)0x7fff001fee4c = t544;
    *(uint8_t*)0x7fff001fee4b = t545;
    *(uint8_t*)0x7fff001fee4a = t546;
    *(uint8_t*)0x7fff001fee49 = t547;
    *(uint64_t*)0x7fff001fee48 = v8029;

    // 0x142251ad9: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8150;

    // 0x142251af0: mov qword ptr [r11 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8186;

    // 0x142251af4: mov qword ptr [r11 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8194;

    // 0x142251b3c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t548;
    *(uint8_t*)0x7fff001fed9e = t549;
    *(uint8_t*)0x7fff001fed9d = t550;
    *(uint8_t*)0x7fff001fed9c = t551;
    *(uint8_t*)0x7fff001fed9b = t552;
    *(uint8_t*)0x7fff001fed9a = t553;
    *(uint8_t*)0x7fff001fed99 = t554;
    *(uint64_t*)0x7fff001fed98 = v8276;

    // 0x142251bb7: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7736;

    // 0x142251bc2: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t555;
    *(uint8_t*)0x7fff001fee76 = t556;
    *(uint8_t*)0x7fff001fee75 = t557;
    *(uint8_t*)0x7fff001fee74 = t558;
    *(uint8_t*)0x7fff001fee73 = t559;
    *(uint8_t*)0x7fff001fee72 = t560;
    *(uint8_t*)0x7fff001fee71 = t561;
    *(uint64_t*)0x7fff001fee70 = v8436;

    // 0x142251c06: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v8509;

    // 0x142251c41: mov qword ptr [r11 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8572;

    // 0x142251c45: mov qword ptr [r11 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v8580;

    // 0x142251c65: mov qword ptr [r11 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t562;
    *(uint8_t*)0x7fff001feece = t563;
    *(uint8_t*)0x7fff001feecd = t564;
    *(uint8_t*)0x7fff001feecc = t565;
    *(uint8_t*)0x7fff001feecb = t566;
    *(uint8_t*)0x7fff001feeca = t567;
    *(uint8_t*)0x7fff001feec9 = t568;
    *(uint64_t*)0x7fff001feec8 = v8628;

    // 0x142251d2f: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t569;
    *(uint8_t*)0x7fff001fef2e = t570;
    *(uint8_t*)0x7fff001fef2d = t571;
    *(uint8_t*)0x7fff001fef2c = t572;
    *(uint8_t*)0x7fff001fef2b = t573;
    *(uint8_t*)0x7fff001fef2a = t574;
    *(uint8_t*)0x7fff001fef29 = t575;
    *(uint64_t*)0x7fff001fef28 = v8857;

    // 0x142251db8: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t576;
    *(uint8_t*)0x7fff001fef36 = t577;
    *(uint8_t*)0x7fff001fef35 = t578;
    *(uint8_t*)0x7fff001fef34 = t579;
    *(uint8_t*)0x7fff001fef33 = t580;
    *(uint8_t*)0x7fff001fef32 = t581;
    *(uint8_t*)0x7fff001fef31 = t582;
    *(uint64_t*)0x7fff001fef30 = v9045;

    // 0x142251dda: mov qword ptr [r9 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t583;
    *(uint8_t*)0x7fff001fef66 = t584;
    *(uint8_t*)0x7fff001fef65 = t585;
    *(uint8_t*)0x7fff001fef64 = t586;
    *(uint8_t*)0x7fff001fef63 = t587;
    *(uint8_t*)0x7fff001fef62 = t588;
    *(uint8_t*)0x7fff001fef61 = t589;
    *(uint64_t*)0x7fff001fef60 = v9090;

    // 0x142251e18: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t590;
    *(uint8_t*)0x7fff001fef9e = t591;
    *(uint8_t*)0x7fff001fef9d = t592;
    *(uint8_t*)0x7fff001fef9c = t593;
    *(uint8_t*)0x7fff001fef9b = t594;
    *(uint8_t*)0x7fff001fef9a = t595;
    *(uint8_t*)0x7fff001fef99 = t596;
    *(uint64_t*)0x7fff001fef98 = v9155;

    // 0x142251e70: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9230;

    // 0x142251e77: mov qword ptr [r9 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9238;

    // 0x142251eb1: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t597;
    *(uint8_t*)0x7fff001fefb6 = t598;
    *(uint8_t*)0x7fff001fefb5 = t599;
    *(uint8_t*)0x7fff001fefb4 = t600;
    *(uint8_t*)0x7fff001fefb3 = t601;
    *(uint8_t*)0x7fff001fefb2 = t602;
    *(uint8_t*)0x7fff001fefb1 = t603;
    *(uint64_t*)0x7fff001fefb0 = v9316;

    // 0x142251ef1: mov qword ptr [r9 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v9381;

    // 0x142251ef8: mov qword ptr [r9 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v9389;

    // 0x142251f6b: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t604;
    *(uint8_t*)0x7fff001fefde = t605;
    *(uint8_t*)0x7fff001fefdd = t606;
    *(uint8_t*)0x7fff001fefdc = t607;
    *(uint8_t*)0x7fff001fefdb = t608;
    *(uint8_t*)0x7fff001fefda = t609;
    *(uint8_t*)0x7fff001fefd9 = t610;
    *(uint64_t*)0x7fff001fefd8 = v9519;

    // 0x14047f3e5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x14047f3ea;

    // 0x14047f3f2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x14047f3f6;

    // 0x140146674: push r15
    *(uint8_t*)0x7fff001feff7 = t611;
    *(uint8_t*)0x7fff001feff6 = t612;
    *(uint8_t*)0x7fff001feff5 = t613;
    *(uint8_t*)0x7fff001feff4 = t614;
    *(uint8_t*)0x7fff001feff3 = t615;
    *(uint8_t*)0x7fff001feff2 = t616;
    *(uint8_t*)0x7fff001feff1 = t617;
    *(uint64_t*)0x7fff001feff0 = v9812;

    // 0x140146676: push r14
    *(uint8_t*)0x7fff001fefef = t618;
    *(uint8_t*)0x7fff001fefee = t619;
    *(uint8_t*)0x7fff001fefed = t620;
    *(uint8_t*)0x7fff001fefec = t621;
    *(uint8_t*)0x7fff001fefeb = t622;
    *(uint8_t*)0x7fff001fefea = t623;
    *(uint8_t*)0x7fff001fefe9 = t624;
    *(uint64_t*)0x7fff001fefe8 = v9788;

    // 0x140146678: push r13
    *(uint8_t*)0x7fff001fefe7 = t625;
    *(uint8_t*)0x7fff001fefe6 = t626;
    *(uint8_t*)0x7fff001fefe5 = t627;
    *(uint8_t*)0x7fff001fefe4 = t628;
    *(uint8_t*)0x7fff001fefe3 = t629;
    *(uint8_t*)0x7fff001fefe2 = t630;
    *(uint8_t*)0x7fff001fefe1 = t631;
    *(uint64_t*)0x7fff001fefe0 = v9810;

    // 0x14014667a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v9786;

    // 0x14014667c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t632;
    *(uint8_t*)0x7fff001fefd6 = t633;
    *(uint8_t*)0x7fff001fefd5 = t634;
    *(uint8_t*)0x7fff001fefd4 = t635;
    *(uint8_t*)0x7fff001fefd3 = t636;
    *(uint8_t*)0x7fff001fefd2 = t637;
    *(uint8_t*)0x7fff001fefd1 = t638;
    *(uint64_t*)0x7fff001fefd0 = v9796;

    // 0x14014667d: push rdi
    *(uint8_t*)0x7fff001fefcf = t639;
    *(uint8_t*)0x7fff001fefce = t640;
    *(uint8_t*)0x7fff001fefcd = t641;
    *(uint8_t*)0x7fff001fefcc = t642;
    *(uint8_t*)0x7fff001fefcb = t643;
    *(uint8_t*)0x7fff001fefca = t644;
    *(uint8_t*)0x7fff001fefc9 = t645;
    *(uint64_t*)0x7fff001fefc8 = v9828;

    // 0x14014667e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t646;
    *(uint8_t*)0x7fff001fefc6 = t647;
    *(uint8_t*)0x7fff001fefc5 = t648;
    *(uint8_t*)0x7fff001fefc4 = t649;
    *(uint8_t*)0x7fff001fefc3 = t650;
    *(uint8_t*)0x7fff001fefc2 = t651;
    *(uint8_t*)0x7fff001fefc1 = t652;
    *(uint64_t*)0x7fff001fefc0 = v9818;

    // 0x14014667f: push rbx
    *(uint8_t*)0x7fff001fefbf = t653;
    *(uint8_t*)0x7fff001fefbe = t654;
    *(uint8_t*)0x7fff001fefbd = t655;
    *(uint8_t*)0x7fff001fefbc = t656;
    *(uint8_t*)0x7fff001fefbb = t657;
    *(uint8_t*)0x7fff001fefba = t658;
    *(uint8_t*)0x7fff001fefb9 = t659;
    *(uint64_t*)0x7fff001fefb8 = v9826;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    *(bytes<0>*)<sym> = t660;

    // 0x1401466cc: movzx eax, ax
    *(bytes<0>*)<sym> = t661;
    *(bytes<0>*)<sym> = t662;

    // 0x1401466cf: cmp eax, 0x9f12
    *(bytes<0>*)<sym> = t663;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    *(bytes<0>*)<sym> = t664;

    // 0x14014674a: movzx eax, ax
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x14014674d: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t667;

    // 0x140146760: cmp eax, 0xfffe
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140146767: cmp eax, 0xffff
    *(bytes<0>*)<sym> = 0xffff0001;

    // 0x140146780: movzx eax, cx
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t668;

    // 0x140146786: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t669;

    // 0x1401467d4: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x67;
    *(uint64_t*)0x7fff001fef88 = 0x1401467d7;

    // 0xacb141101a6bb9d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xacb141101a6bb9d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xacb141101a6bb9d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xacb141101a6bb9da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xacb141101a6bb9dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xacb141101a6bb9de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xacb141101a6bb9e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0xacb141101a6bb9e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0xacb141101a6bb9e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0xacb141101a6bb9e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0xacb141101a6bb9e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0xacb141101a6bb9ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0xacb141101a6bb9ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xacb141101a6bb9ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xacb141101a6bb9f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xacb141101a6bb9f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xacb141101a6bb9f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xacb141101a6bb9f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xacb141101a6bb9f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xacb141101a6bb9fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0xacb141101a6bb9fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xacb141101a6bb9fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xacb141101a6bba00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xacb141101a6bba02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xacb141101a6bba04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xacb141101a6bba06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xacb141101a6bba08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xacb141101a6bba0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xacb141101a6bba0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xacb141101a6bba0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xacb141101a6bba10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xacb141101a6bba12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xacb141101a6bba14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xacb141101a6bba16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xacb141101a6bba18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xacb141101a6bba1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xacb141101a6bba1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xacb141101a6bba1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xacb141101a6bba20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xacb141101a6bba22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xacb141101a6bba24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;
```
