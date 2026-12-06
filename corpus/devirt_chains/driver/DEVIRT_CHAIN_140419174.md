# Devirtualized pseudocode — chain driver_140419174

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140419174` |
| seed | `0x364c848d9fed5d6` |
| insns_emulated | `1159` |
| expected_insns | `1015` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 996 |
| raw mem_writes | 1662 |
| stmts after lifting | 2658 |
| constant-only writes before fold | 1450 |
| constant-only writes after fold  | 1450 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 872 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3787 - v3379)
    t2 = (v4037 ^ v4035)
    t3 = (v4039 * v4035)
    t4 = (v4050 >> 0x3c)
    t5 = (v4059 >> 0x20)
    t6 = (v4061 >> (zext<64>(extract<7:0>(v4052)) & 0x3f))
    t7 = (v4088 ^ v4086)
    t8 = (v4090 * v4086)
    t9 = (v4101 >> 0x3c)
   t10 = (v4110 >> 0x20)
   t11 = (v4112 >> (zext<64>(extract<7:0>(v4103)) & 0x3f))
   t12 = (v4068 ^ v4046)
   t13 = (v4126 * v4035)
   t14 = (v4119 ^ v4097)
   t15 = (v4137 * v4086)
   t16 = (v4133 ^ v4144)
   t17 = (v4155 ^ v4148)
   t18 = (v4177 ^ v4164)
   t19 = (v4179 * v4164)
   t20 = (v4190 >> 0x3c)
   t21 = (v4199 >> 0x20)
   t22 = (v4201 >> (zext<64>(extract<7:0>(v4192)) & 0x3f))
   t23 = (v4208 ^ v4186)
   t24 = (v4215 * v4164)
   t25 = (v4222 ^ v4144)
   t26 = (v4233 ^ v4226)
   t27 = (v3891 ^ v4242)
   t28 = (v4244 * v4242)
   t29 = (v4255 >> 0x3c)
   t30 = (v4264 >> 0x20)
   t31 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t32 = (v4235 | v4157)
   t33 = (v4273 ^ v4251)
   t34 = (v4287 * v4242)
   t35 = (v4294 ^ v4144)
   t36 = (v4305 ^ v4298)
   t37 = (v4307 | v4280)
   t38 = concat(0x0, ((v4355 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4361)
   t40 = (v4369 | v4343)
   t41 = (v4464 * v4482)
   t42 = (v4499 * v4482)
   t43 = (v4507 * v4505)
   t44 = (v4501 + v4509)
   t45 = (v4570 * v4482)
   t46 = (v4577 + v4549)
   t47 = (v4616 ^ v4612)
   t48 = (v4618 * v4612)
   t49 = (v4629 >> 0x3c)
   t50 = (v4638 >> 0x20)
   t51 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
   t52 = (v4647 ^ v4625)
   t53 = (v4654 * v4612)
   t54 = (v4667 ^ v4665)
   t55 = (v4671 * v4665)
   t56 = (v4682 >> 0x3c)
   t57 = (v4691 >> 0x20)
   t58 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t59 = (v4700 ^ v4678)
   t60 = (v4707 * v4665)
   t61 = (v4661 ^ v4714)
   t62 = (v4725 + v4718)
   t63 = (v4737 ^ v4735)
   t64 = (v4739 * v4735)
   t65 = (v4750 >> 0x3c)
   t66 = (v4759 >> 0x20)
   t67 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
   t68 = (v4768 ^ v4746)
   t69 = (v4775 * v4735)
   t70 = (v4782 ^ v4714)
   t71 = (v4795 ^ v4793)
   t72 = (v4799 * v4793)
   t73 = (v4810 >> 0x3c)
   t74 = (v4819 >> 0x20)
   t75 = (v4821 >> (zext<64>(extract<7:0>(v4812)) & 0x3f))
   t76 = (v4835 ^ v4786)
   t77 = (v4828 ^ v4806)
   t78 = (v4844 * v4793)
   t79 = (v4851 ^ v4714)
   t80 = (v4862 ^ v4855)
   t81 = (v4864 | v4837)
   t82 = concat(0x0, ((v4951 == 1) ? 0x1 : 0x0))
   t83 = (v4957 ^ v4955)
   t84 = (v4959 * v4955)
   t85 = (v4970 >> 0x3c)
   t86 = (v4979 >> 0x20)
   t87 = (v4981 >> (zext<64>(extract<7:0>(v4972)) & 0x3f))
   t88 = (v4988 ^ v4966)
   t89 = (v4995 * v4955)
   t90 = (v5002 ^ v4714)
   t91 = concat(0x0, ((v5021 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5027)
   t93 = (v4482 ^ v5048)
   t94 = (v5050 * v5048)
   t95 = (v5061 >> 0x3c)
   t96 = (v5070 >> 0x20)
   t97 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t98 = (v5079 ^ v5057)
   t99 = (v5086 * v5048)
  t100 = (v5093 ^ v4144)
  t101 = (v4727 * v5035)
  t102 = (v5121 - v5117)
  t103 = (v5131 + v5117)
  t104 = (v5104 - v5135)
  t105 = (v5151 + v5143)
  t106 = (v5153 * v4362)
  t107 = (v5161 + v5135)
  t108 = -(v5362)
  t109 = (v5372 - v5207)
  t110 = (v5556 + v5566)
  t111 = (v5602 + v5594)
  t112 = (v5566 + v6005)
  t113 = (v6047 + v6039)
  t114 = (v5207 + v3839)
  t115 = (v6081 + v6073)
  t116 = (v6124 + v3787)
  t117 = (v6174 * v6126)
  t118 = (v6198 - v6194)
  t119 = (v6194 + v6116)
  t120 = (v6116 - v6227)
  t121 = (v6243 - v6227)
  t122 = (v6245 - v6239)
  t123 = (v6239 + v6227)
  t124 = (v6253 * v6298)
  t125 = (v6305 + v6261)
  t126 = (v6332 * v6339)
  t127 = zext<?>(v6387)
  t128 = (v6345 - v6388)
  t129 = (v6404 - v6388)
  t130 = (v6388 + v6398)
  t131 = (v6406 - v6398)
  t132 = (v6422 * v6309)
  t133 = (v6430 + v6414)
  t134 = (v6468 * v6466)
  t135 = (v6470 + v6341)
  t136 = (v6490 * v6466)
  t137 = (v6492 + v4549)
  t138 = (v6582 - v6580)
  t139 = (v6434 | v6402)
  t140 = (v6592 * v6584)
  t141 = zext<?>(v6649)
  t142 = (v6599 + v6580)
  t143 = -(v6647)
  t144 = -(v6810)
  t145 = -(v6227)
  t146 = -(v6889)
  t147 = zext<?>(v6924)
  t148 = zext<?>(v6927)
  t149 = zext<?>(v6935)
  t150 = zext<?>(v6946)
  t151 = zext<?>(v6951)
  t152 = zext<?>(v6959)
  t153 = zext<?>(v6968)
  t154 = zext<?>(v6971)
  t155 = zext<?>(v6980)
  t156 = (v6988 >> 0x1b)
  t157 = (v6997 >> 0x1a)
  t158 = zext<?>(v7006)
  t159 = concat(0x0, ((v7023 == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, (((~(v7040) & ~(v7044)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v7048)
  t162 = zext<?>(v7059)
  t163 = zext<?>(v7064)
  t164 = zext<?>(v7072)
  t165 = zext<?>(v7081)
  t166 = zext<?>(v7090)
  t167 = (v7082 << 0x1b)
  t168 = (v6981 | v7098)
  t169 = (v7112 >> 0x36)
  t170 = (v7121 >> 0x35)
  t171 = zext<?>(v7130)
  t172 = concat(0x0, ((v7147 == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, ((v7167 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7171)
  t175 = zext<?>(v7179)
  t176 = concat(0x0, (((~(v7196) & ~(v7200)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v7393)
  t178 = concat(0x0, ((v7400 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v7404)
  t180 = zext<?>(v7412)
  t181 = zext<?>(v7420)
  t182 = zext<?>(v7429)
  t183 = zext<?>(v7438)
  t184 = (v7447 & v7105)
  t185 = zext<?>(v7456)
  t186 = (v7457 << 0x36)
  t187 = (v7449 | v7465)
  t188 = (v7479 & v6889)
  t189 = (v7481 + v7481)
  t190 = (v7496 + v6889)
  t191 = (v7498 - v7488)
  t192 = (v7518 & v7516)
  t193 = (v7506 & v7516)
  t194 = (v7534 >> 0x29)
  t195 = (v6889 >> 0x28)
  t196 = zext<?>(v7550)
  t197 = zext<?>(v7566)
  t198 = (v7508 & v7516)
  t199 = zext<?>(v7590)
  t200 = zext<?>(v7599)
  t201 = (v7600 << 0x29)
  t202 = (v7608 | v7575)
  t203 = (v7615 - v7472)
  t204 = (v7636 - v7472)
  t205 = (v7638 - v7632)
  t206 = (v7646 * v6309)
  t207 = (v7654 + v7632)
  t208 = (v7658 + v7472)
  t209 = (v7752 - v7754)
  t210 = (v7770 - v7754)
  t211 = (v7787 - v7785)
  t212 = (v7803 + v7795)
  t213 = (v7813 + v7785)
  t214 = (v7831 + v7823)
  t215 = (v7917 * v7919)
  t216 = (v7925 * v7919)
  t217 = (v7931 + v7927)
  t218 = (v7927 - v7941)
  t219 = (v7953 + v7945)
  t220 = (v7955 * v6140)
  t221 = (v7945 - v7963)
  t222 = (v7991 + v7981)
  t223 = (v7921 + v7878)
  t224 = (v8005 + v7941)
  t225 = (v8013 + v7963)
  t226 = (v8045 + v8037)
  t227 = (v8047 + v7204)
  t228 = (v8147 * v8362)
  t229 = (v8368 >> 0x20)
  t230 = (v8377 >> 0x3c)
  t231 = (v8370 >> (zext<64>(extract<7:0>(v8379)) & 0x3f))
  t232 = (v8386 ^ v8364)
  t233 = (v8395 * v8362)
  t234 = (v8402 ^ v8358)
  t235 = (v8413 * v8406)
  t236 = (v8419 ^ v8415)
  t237 = concat(extract<63:8>(v8421), 0x0)
  t238 = concat(extract<63:8>(v8421), 0x8)
  t239 = extract<63:56>(v2048)
  t240 = extract<55:48>(v2048)
  t241 = extract<47:40>(v2048)
  t242 = extract<39:32>(v2048)
  t243 = extract<31:24>(v2048)
  t244 = extract<23:16>(v2048)
  t245 = extract<15:8>(v2048)
  t246 = extract<63:56>(v2050)
  t247 = extract<55:48>(v2050)
  t248 = extract<47:40>(v2050)
  t249 = extract<39:32>(v2050)
  t250 = extract<31:24>(v2050)
  t251 = extract<23:16>(v2050)
  t252 = extract<15:8>(v2050)
  t253 = extract<63:56>(v2054)
  t254 = extract<55:48>(v2054)
  t255 = extract<47:40>(v2054)
  t256 = extract<39:32>(v2054)
  t257 = extract<31:24>(v2054)
  t258 = extract<23:16>(v2054)
  t259 = extract<15:8>(v2054)
  t260 = extract<63:56>(v2058)
  t261 = extract<55:48>(v2058)
  t262 = extract<47:40>(v2058)
  t263 = extract<39:32>(v2058)
  t264 = extract<31:24>(v2058)
  t265 = extract<23:16>(v2058)
  t266 = extract<15:8>(v2058)
  t267 = extract<63:56>(v2056)
  t268 = extract<55:48>(v2056)
  t269 = extract<47:40>(v2056)
  t270 = extract<39:32>(v2056)
  t271 = extract<31:24>(v2056)
  t272 = extract<23:16>(v2056)
  t273 = extract<15:8>(v2056)
  t274 = extract<63:56>(v2051)
  t275 = extract<55:48>(v2051)
  t276 = extract<47:40>(v2051)
  t277 = extract<39:32>(v2051)
  t278 = extract<31:24>(v2051)
  t279 = extract<23:16>(v2051)
  t280 = extract<15:8>(v2051)
  t281 = extract<63:56>(v2053)
  t282 = extract<55:48>(v2053)
  t283 = extract<47:40>(v2053)
  t284 = extract<39:32>(v2053)
  t285 = extract<31:24>(v2053)
  t286 = extract<23:16>(v2053)
  t287 = extract<15:8>(v2053)
  t288 = extract<63:56>(v2055)
  t289 = extract<55:48>(v2055)
  t290 = extract<47:40>(v2055)
  t291 = extract<39:32>(v2055)
  t292 = extract<31:24>(v2055)
  t293 = extract<23:16>(v2055)
  t294 = extract<15:8>(v2055)
  t295 = extract<63:56>(v2057)
  t296 = extract<55:48>(v2057)
  t297 = extract<47:40>(v2057)
  t298 = extract<39:32>(v2057)
  t299 = extract<31:24>(v2057)
  t300 = extract<23:16>(v2057)
  t301 = extract<15:8>(v2057)
  t302 = extract<63:56>(v2403)
  t303 = extract<55:48>(v2403)
  t304 = extract<47:40>(v2403)
  t305 = extract<39:32>(v2403)
  t306 = extract<31:24>(v2403)
  t307 = extract<23:16>(v2403)
  t308 = extract<15:8>(v2403)
  t309 = extract<63:56>(v2059)
  t310 = extract<55:48>(v2059)
  t311 = extract<47:40>(v2059)
  t312 = extract<39:32>(v2059)
  t313 = extract<31:24>(v2059)
  t314 = extract<23:16>(v2059)
  t315 = extract<15:8>(v2059)
  t316 = extract<63:56>(v2049)
  t317 = extract<55:48>(v2049)
  t318 = extract<47:40>(v2049)
  t319 = extract<39:32>(v2049)
  t320 = extract<31:24>(v2049)
  t321 = extract<23:16>(v2049)
  t322 = extract<15:8>(v2049)
  t323 = extract<63:56>(v3787)
  t324 = extract<55:48>(v3787)
  t325 = extract<47:40>(v3787)
  t326 = extract<39:32>(v3787)
  t327 = extract<31:24>(v3787)
  t328 = extract<23:16>(v3787)
  t329 = extract<15:8>(v3787)
  t330 = extract<63:56>(v3852)
  t331 = extract<55:48>(v3852)
  t332 = extract<47:40>(v3852)
  t333 = extract<39:32>(v3852)
  t334 = extract<31:24>(v3852)
  t335 = extract<23:16>(v3852)
  t336 = extract<15:8>(v3852)
  t337 = extract<63:56>(v3865)
  t338 = extract<55:48>(v3865)
  t339 = extract<47:40>(v3865)
  t340 = extract<39:32>(v3865)
  t341 = extract<31:24>(v3865)
  t342 = extract<23:16>(v3865)
  t343 = extract<15:8>(v3865)
  t344 = extract<63:56>(v3893)
  t345 = extract<55:48>(v3893)
  t346 = extract<47:40>(v3893)
  t347 = extract<39:32>(v3893)
  t348 = extract<31:24>(v3893)
  t349 = extract<23:16>(v3893)
  t350 = extract<15:8>(v3893)
  t351 = extract<63:56>(v3906)
  t352 = extract<55:48>(v3906)
  t353 = extract<47:40>(v3906)
  t354 = extract<39:32>(v3906)
  t355 = extract<31:24>(v3906)
  t356 = extract<23:16>(v3906)
  t357 = extract<15:8>(v3906)
  t358 = extract<63:56>(v3932)
  t359 = extract<55:48>(v3932)
  t360 = extract<47:40>(v3932)
  t361 = extract<39:32>(v3932)
  t362 = extract<31:24>(v3932)
  t363 = extract<23:16>(v3932)
  t364 = extract<15:8>(v3932)
  t365 = extract<63:56>(v3945)
  t366 = extract<55:48>(v3945)
  t367 = extract<47:40>(v3945)
  t368 = extract<39:32>(v3945)
  t369 = extract<31:24>(v3945)
  t370 = extract<23:16>(v3945)
  t371 = extract<15:8>(v3945)
  t372 = extract<63:56>(v3958)
  t373 = extract<55:48>(v3958)
  t374 = extract<47:40>(v3958)
  t375 = extract<39:32>(v3958)
  t376 = extract<31:24>(v3958)
  t377 = extract<23:16>(v3958)
  t378 = extract<15:8>(v3958)
  t379 = extract<63:56>(v3971)
  t380 = extract<55:48>(v3971)
  t381 = extract<47:40>(v3971)
  t382 = extract<39:32>(v3971)
  t383 = extract<31:24>(v3971)
  t384 = extract<23:16>(v3971)
  t385 = extract<15:8>(v3971)
  t386 = extract<63:56>(v3984)
  t387 = extract<55:48>(v3984)
  t388 = extract<47:40>(v3984)
  t389 = extract<39:32>(v3984)
  t390 = extract<31:24>(v3984)
  t391 = extract<23:16>(v3984)
  t392 = extract<15:8>(v3984)
  t393 = extract<63:56>(v3891)
  t394 = extract<55:48>(v3891)
  t395 = extract<47:40>(v3891)
  t396 = extract<39:32>(v3891)
  t397 = extract<31:24>(v3891)
  t398 = extract<23:16>(v3891)
  t399 = extract<15:8>(v3891)
  t400 = (extract<31:0>(v4359) & 0x1)
  t401 = extract<63:56>(v4362)
  t402 = extract<55:48>(v4362)
  t403 = extract<47:40>(v4362)
  t404 = extract<39:32>(v4362)
  t405 = extract<31:24>(v4361)
  t406 = extract<23:16>(v4361)
  t407 = extract<15:8>(v4361)
  t408 = extract<63:56>(v4484)
  t409 = extract<55:48>(v4484)
  t410 = extract<47:40>(v4484)
  t411 = extract<39:32>(v4484)
  t412 = extract<31:24>(v4484)
  t413 = extract<23:16>(v4484)
  t414 = extract<15:8>(v4484)
  t415 = extract<63:56>(v4549)
  t416 = extract<55:48>(v4549)
  t417 = extract<47:40>(v4549)
  t418 = extract<39:32>(v4549)
  t419 = extract<31:24>(v4549)
  t420 = extract<23:16>(v4549)
  t421 = extract<15:8>(v4549)
  t422 = extract<63:56>(v4593)
  t423 = extract<55:48>(v4593)
  t424 = extract<47:40>(v4593)
  t425 = extract<39:32>(v4593)
  t426 = extract<31:24>(v4593)
  t427 = extract<23:16>(v4593)
  t428 = extract<15:8>(v4593)
  t429 = (v5006 - v5013)
  t430 = (extract<31:0>(v5025) & extract<31:0>(v4953))
  t431 = extract<63:56>(v5028)
  t432 = extract<55:48>(v5028)
  t433 = extract<47:40>(v5028)
  t434 = extract<39:32>(v5028)
  t435 = extract<31:24>(v5027)
  t436 = extract<23:16>(v5027)
  t437 = extract<15:8>(v5027)
  t438 = extract<63:56>(v5097)
  t439 = extract<55:48>(v5097)
  t440 = extract<47:40>(v5097)
  t441 = extract<39:32>(v5097)
  t442 = extract<31:24>(v5097)
  t443 = extract<23:16>(v5097)
  t444 = extract<15:8>(v5097)
  t445 = extract<63:56>(v6095)
  t446 = extract<55:48>(v6095)
  t447 = extract<47:40>(v6095)
  t448 = extract<39:32>(v6095)
  t449 = extract<31:24>(v6095)
  t450 = extract<23:16>(v6095)
  t451 = extract<15:8>(v6095)
  t452 = extract<63:56>(v6140)
  t453 = extract<55:48>(v6140)
  t454 = extract<47:40>(v6140)
  t455 = extract<39:32>(v6140)
  t456 = extract<63:56>(v6208)
  t457 = extract<55:48>(v6208)
  t458 = extract<47:40>(v6208)
  t459 = extract<39:32>(v6208)
  t460 = extract<31:24>(v6208)
  t461 = extract<23:16>(v6208)
  t462 = extract<15:8>(v6208)
  t463 = extract<63:56>(v6311)
  t464 = extract<55:48>(v6311)
  t465 = extract<47:40>(v6311)
  t466 = extract<39:32>(v6311)
  t467 = extract<31:24>(v6311)
  t468 = extract<23:16>(v6311)
  t469 = extract<15:8>(v6311)
  t470 = extract<31:0>(v6341)
  t471 = extract<63:56>(v6309)
  t472 = extract<55:48>(v6309)
  t473 = extract<47:40>(v6309)
  t474 = extract<39:32>(v6309)
  t475 = extract<63:56>(v6447)
  t476 = extract<55:48>(v6447)
  t477 = extract<47:40>(v6447)
  t478 = extract<39:32>(v6447)
  t479 = extract<31:24>(v6447)
  t480 = extract<23:16>(v6447)
  t481 = extract<15:8>(v6447)
  t482 = extract<63:56>(v6530)
  t483 = extract<55:48>(v6530)
  t484 = extract<47:40>(v6530)
  t485 = extract<39:32>(v6530)
  t486 = extract<31:24>(v6530)
  t487 = extract<23:16>(v6530)
  t488 = extract<15:8>(v6530)
  t489 = (extract<31:0>(v6647) * 0x1ec08995)
  t490 = extract<63:56>(v6762)
  t491 = extract<55:48>(v6762)
  t492 = extract<47:40>(v6762)
  t493 = extract<39:32>(v6762)
  t494 = extract<31:24>(v6762)
  t495 = extract<23:16>(v6762)
  t496 = extract<15:8>(v6762)
  t497 = extract<63:56>(v6791)
  t498 = extract<55:48>(v6791)
  t499 = extract<47:40>(v6791)
  t500 = extract<39:32>(v6791)
  t501 = extract<31:24>(v6791)
  t502 = extract<23:16>(v6791)
  t503 = extract<15:8>(v6791)
  t504 = extract<63:56>(v6826)
  t505 = extract<55:48>(v6826)
  t506 = extract<47:40>(v6826)
  t507 = extract<39:32>(v6826)
  t508 = extract<31:24>(v6826)
  t509 = extract<23:16>(v6826)
  t510 = extract<15:8>(v6826)
  t511 = extract<63:56>(v6870)
  t512 = extract<55:48>(v6870)
  t513 = extract<47:40>(v6870)
  t514 = extract<39:32>(v6870)
  t515 = extract<31:24>(v6870)
  t516 = extract<23:16>(v6870)
  t517 = extract<15:8>(v6870)
  t518 = extract<63:56>(v6905)
  t519 = extract<55:48>(v6905)
  t520 = extract<47:40>(v6905)
  t521 = extract<39:32>(v6905)
  t522 = extract<31:24>(v6905)
  t523 = extract<23:16>(v6905)
  t524 = extract<15:8>(v6905)
  t525 = extract<31:0>(v6889)
  t526 = (v6924 & 0x2d49bca)
  t527 = (v6927 + v6927)
  t528 = extract<31:0>((v6889 + v6944))
  t529 = (v6946 & 0x7ffffff)
  t530 = -(v6935)
  t531 = extract<31:0>((v6889 + v6960))
  t532 = (v6968 + 0x6d49bca)
  t533 = (v6971 & 0x7ffffff)
  t534 = (extract<31:0>(v6999) & 0x2dc9d5)
  t535 = (v6951 - 0x6d49bca)
  t536 = (v6980 - v6951)
  t537 = (extract<31:0>(v6990) + extract<31:0>(v7029))
  t538 = extract<31:0>((v7049 + v7057))
  t539 = (v7059 & 0x7ffffff)
  t540 = (v7059 - v7006)
  t541 = (v7072 - extract<31:0>(v7046))
  t542 = (0x7ffffff & v7081)
  t543 = (extract<31:0>(v7123) & 0x1b1)
  t544 = (v7064 - 0x416e4ea)
  t545 = (v7048 & 0x7ffffff)
  t546 = (extract<31:0>(v7169) & extract<31:0>(v7029))
  t547 = (v7171 | extract<31:0>(v7153))
  t548 = (v7090 - v7064)
  t549 = extract<63:56>(v7204)
  t550 = extract<55:48>(v7204)
  t551 = extract<47:40>(v7204)
  t552 = extract<39:32>(v7204)
  t553 = extract<31:24>(v7204)
  t554 = extract<23:16>(v7204)
  t555 = extract<15:8>(v7204)
  t556 = extract<63:56>(v7217)
  t557 = extract<55:48>(v7217)
  t558 = extract<47:40>(v7217)
  t559 = extract<39:32>(v7217)
  t560 = extract<31:24>(v7217)
  t561 = extract<23:16>(v7217)
  t562 = extract<15:8>(v7217)
  t563 = extract<63:56>(v7230)
  t564 = extract<55:48>(v7230)
  t565 = extract<47:40>(v7230)
  t566 = extract<39:32>(v7230)
  t567 = extract<31:24>(v7230)
  t568 = extract<23:16>(v7230)
  t569 = extract<15:8>(v7230)
  t570 = extract<63:56>(v7256)
  t571 = extract<55:48>(v7256)
  t572 = extract<47:40>(v7256)
  t573 = extract<39:32>(v7256)
  t574 = extract<31:24>(v7256)
  t575 = extract<23:16>(v7256)
  t576 = extract<15:8>(v7256)
  t577 = extract<63:56>(v7269)
  t578 = extract<55:48>(v7269)
  t579 = extract<47:40>(v7269)
  t580 = extract<39:32>(v7269)
  t581 = extract<31:24>(v7269)
  t582 = extract<23:16>(v7269)
  t583 = extract<15:8>(v7269)
  t584 = extract<63:56>(v6754)
  t585 = extract<55:48>(v6754)
  t586 = extract<47:40>(v6754)
  t587 = extract<39:32>(v6754)
  t588 = extract<31:24>(v6754)
  t589 = extract<23:16>(v6754)
  t590 = extract<15:8>(v6754)
  t591 = extract<63:56>(v7317)
  t592 = extract<55:48>(v7317)
  t593 = extract<47:40>(v7317)
  t594 = extract<39:32>(v7317)
  t595 = extract<31:24>(v7317)
  t596 = extract<23:16>(v7317)
  t597 = extract<15:8>(v7317)
  t598 = extract<63:56>(v7330)
  t599 = extract<55:48>(v7330)
  t600 = extract<47:40>(v7330)
  t601 = extract<39:32>(v7330)
  t602 = extract<31:24>(v7330)
  t603 = extract<23:16>(v7330)
  t604 = extract<15:8>(v7330)
  t605 = extract<63:56>(v7343)
  t606 = extract<55:48>(v7343)
  t607 = extract<47:40>(v7343)
  t608 = extract<39:32>(v7343)
  t609 = extract<31:24>(v7343)
  t610 = extract<23:16>(v7343)
  t611 = extract<15:8>(v7343)
  t612 = extract<63:56>(v7356)
  t613 = extract<55:48>(v7356)
  t614 = extract<47:40>(v7356)
  t615 = extract<39:32>(v7356)
  t616 = extract<31:24>(v7356)
  t617 = extract<23:16>(v7356)
  t618 = extract<15:8>(v7356)
  t619 = extract<63:56>(v7369)
  t620 = extract<55:48>(v7369)
  t621 = extract<47:40>(v7369)
  t622 = extract<39:32>(v7369)
  t623 = extract<31:24>(v7369)
  t624 = extract<23:16>(v7369)
  t625 = extract<15:8>(v7369)
  t626 = (v7006 + extract<31:0>(v7046))
  t627 = (extract<31:0>(v7402) & extract<31:0>(v7046))
  t628 = (v7404 | extract<31:0>(v7384))
  t629 = (v7412 + v7130)
  t630 = (v7179 + extract<31:0>(v7114))
  t631 = (v7429 - v7420)
  t632 = (v7438 + 0xd8)
  t633 = (extract<31:0>(v7543) & 0x32f7d5)
  t634 = (v7527 - v7520)
  t635 = (extract<31:0>(v7536) + zext<?>(v7560))
  t636 = (v7527 - v7575)
  t637 = (v7566 - (v7550 + zext<?>(v7584)))
  t638 = (v7590 + 0x597bea)
  t639 = extract<63:56>(v7666)
  t640 = extract<55:48>(v7666)
  t641 = extract<47:40>(v7666)
  t642 = extract<39:32>(v7666)
  t643 = extract<31:24>(v7666)
  t644 = extract<23:16>(v7666)
  t645 = extract<15:8>(v7666)
  t646 = extract<63:56>(v7845)
  t647 = extract<55:48>(v7845)
  t648 = extract<47:40>(v7845)
  t649 = extract<39:32>(v7845)
  t650 = extract<31:24>(v7845)
  t651 = extract<23:16>(v7845)
  t652 = extract<15:8>(v7845)
  t653 = extract<63:56>(v8127)
  t654 = extract<55:48>(v8127)
  t655 = extract<47:40>(v8127)
  t656 = extract<39:32>(v8127)
  t657 = extract<31:24>(v8127)
  t658 = extract<23:16>(v8127)
  t659 = extract<15:8>(v8127)
  t660 = extract<63:56>(v8103)
  t661 = extract<55:48>(v8103)
  t662 = extract<47:40>(v8103)
  t663 = extract<39:32>(v8103)
  t664 = extract<31:24>(v8103)
  t665 = extract<23:16>(v8103)
  t666 = extract<15:8>(v8103)
  t667 = extract<63:56>(v8125)
  t668 = extract<55:48>(v8125)
  t669 = extract<47:40>(v8125)
  t670 = extract<39:32>(v8125)
  t671 = extract<31:24>(v8125)
  t672 = extract<23:16>(v8125)
  t673 = extract<15:8>(v8125)
  t674 = extract<63:56>(v8111)
  t675 = extract<55:48>(v8111)
  t676 = extract<47:40>(v8111)
  t677 = extract<39:32>(v8111)
  t678 = extract<31:24>(v8111)
  t679 = extract<23:16>(v8111)
  t680 = extract<15:8>(v8111)
  t681 = extract<63:56>(v8143)
  t682 = extract<55:48>(v8143)
  t683 = extract<47:40>(v8143)
  t684 = extract<39:32>(v8143)
  t685 = extract<31:24>(v8143)
  t686 = extract<23:16>(v8143)
  t687 = extract<15:8>(v8143)
  t688 = extract<63:56>(v8141)
  t689 = extract<55:48>(v8141)
  t690 = extract<47:40>(v8141)
  t691 = extract<39:32>(v8141)
  t692 = extract<31:24>(v8141)
  t693 = extract<23:16>(v8141)
  t694 = extract<15:8>(v8141)
  t695 = (v8421 - 0x40)
  t696 = (v8421 - 0x320)
  t697 = extract<63:56>(v8360)
  t698 = extract<55:48>(v8360)
  t699 = extract<47:40>(v8360)
  t700 = extract<39:32>(v8360)
  t701 = extract<31:24>(v8360)
  t702 = extract<23:16>(v8360)
  t703 = extract<15:8>(v8360)
  t704 = extract<63:56>(v8421)
  t705 = extract<55:48>(v8421)
  t706 = extract<47:40>(v8421)
  t707 = extract<39:32>(v8421)
  t708 = extract<31:24>(v8421)
  t709 = extract<23:16>(v8421)
  t710 = extract<15:8>(v8421)
  t711 = extract<63:56>(v8358)
  t712 = extract<55:48>(v8358)
  t713 = extract<47:40>(v8358)
  t714 = extract<39:32>(v8358)
  t715 = extract<31:24>(v8358)
  t716 = extract<23:16>(v8358)
  t717 = extract<15:8>(v8358)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140231beb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141182c90: mov rbp, rsp
    rbp = v2770;

    // 0x141182c9a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141182ca2: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141182cfc: imul rdx, rbx
    rdx = v2873;

    // 0x141182d33: mov rcx, r8
    rcx = v2943;

    // 0x141182d44: mov rsi, rdi
    rsi = v2792;

    // 0x141182d72: mov r15, r9
    r15 = v3017;

    // 0x141182d87: mov r14, rsi
    r14 = v2960;

    // 0x141182d98: mov rsi, r13
    rsi = v3025;

    // 0x141182da2: mov rsi, rcx
    rsi = v3042;

    // 0x141182da5: mov rcx, r13
    rcx = v3025;

    // 0x141182dd4: sub r9, rdi
    r9 = v3133;

    // 0x141182dd7: add rax, rdi
    rax = v3149;

    // 0x141182dde: add rax, r9
    rax = v3165;

    // 0x141182e0f: imul r8, rbx
    r8 = v3224;

    // 0x141182e23: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141182e5c: add rdi, r11
    rdi = v3310;

    // 0x141182e6a: mov rbx, rsi
    rbx = v3064;

    // 0x141182e70: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3046;

    // 0x141182f41: mov r8, r15
    r8 = v3019;

    // 0x141182f79: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141182f85: sub r8, r9
    r8 = t1;

    // 0x141182f97: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x141182fa2: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x141182fae: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x141182fc3: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141182fc8: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141182fd7: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141182fe6: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141182ff5: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141183004: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141183013: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141183022: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141183031: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x14118304a: mov r8, qword ptr [rbp - 0x30]
    r8 = v3322;

    // 0x141183066: mov r15, r11
    r15 = v3891;

    // 0x141183069: xor r15, r9
    r15 = t2;

    // 0x14118306c: imul r15, r9
    r15 = t3;

    // 0x141183070: mov rcx, r15
    rcx = v4046;

    // 0x141183073: shr rcx, 0x3c
    rcx = t4;

    // 0x141183077: mov rbx, r15
    rbx = v4046;

    // 0x14118307a: shr rbx, 0x20
    rbx = t5;

    // 0x14118307e: shr rbx, cl
    rbx = t6;

    // 0x141183092: mov rax, r11
    rax = v3891;

    // 0x141183095: xor rax, r12
    rax = t7;

    // 0x141183098: imul rax, r12
    rax = t8;

    // 0x14118309c: mov rcx, rax
    rcx = v4097;

    // 0x14118309f: shr rcx, 0x3c
    rcx = t9;

    // 0x1411830a3: mov r8, rax
    r8 = v4097;

    // 0x1411830a6: shr r8, 0x20
    r8 = t10;

    // 0x1411830aa: shr r8, cl
    r8 = t11;

    // 0x1411830ad: xor rbx, r15
    rbx = t12;

    // 0x1411830b0: imul rbx, r9
    rbx = t13;

    // 0x1411830b4: xor r8, rax
    r8 = t14;

    // 0x1411830b7: imul r8, r12
    r8 = t15;

    // 0x1411830bb: xor rbx, r8
    rbx = t16;

    // 0x1411830c8: xor r9, rbx
    r9 = t17;

    // 0x1411830d9: mov rbx, r11
    rbx = v3891;

    // 0x1411830dc: xor rbx, rax
    rbx = t18;

    // 0x1411830df: imul rbx, rax
    rbx = t19;

    // 0x1411830e3: mov rcx, rbx
    rcx = v4186;

    // 0x1411830e6: shr rcx, 0x3c
    rcx = t20;

    // 0x1411830ea: mov r15, rbx
    r15 = v4186;

    // 0x1411830ed: shr r15, 0x20
    r15 = t21;

    // 0x1411830f1: shr r15, cl
    r15 = t22;

    // 0x1411830f4: xor r15, rbx
    r15 = t23;

    // 0x1411830f7: imul r15, rax
    r15 = t24;

    // 0x1411830fb: xor r15, r8
    r15 = t25;

    // 0x141183108: xor rbx, r15
    rbx = t26;

    // 0x141183115: xor r11, rax
    r11 = t27;

    // 0x141183118: imul r11, rax
    r11 = t28;

    // 0x14118311c: mov rcx, r11
    rcx = v4251;

    // 0x14118311f: shr rcx, 0x3c
    rcx = t29;

    // 0x141183123: mov r12, r11
    r12 = v4251;

    // 0x141183126: shr r12, 0x20
    r12 = t30;

    // 0x14118312a: shr r12, cl
    r12 = t31;

    // 0x14118312d: or rbx, r9
    rbx = t32;

    // 0x141183130: xor r12, r11
    r12 = t33;

    // 0x141183133: imul r12, rax
    r12 = t34;

    // 0x141183137: xor r12, r8
    r12 = t35;

    // 0x141183144: xor rax, r12
    rax = t36;

    // 0x141183147: sub r13, qword ptr [rbp - 0x20]
    r13 = v4027;

    // 0x141183154: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2794;

    // 0x14118315b: mov r12, qword ptr [rbp - 0x18]
    r12 = v2852;

    // 0x141183162: or rax, rbx
    rax = t37;

    // 0x14118316a: sete al
    rax = t38;

    // 0x14118316d: and eax, r12d
    rax = t39;

    // 0x141183170: mov r12, rax
    r12 = v4362;

    // 0x14118317e: mov r9, qword ptr [rbp - 0x10]
    r9 = v3397;

    // 0x14118318d: mov r9, qword ptr [rbp - 0x28]
    r9 = v3464;

    // 0x1411831b6: mov rbx, rcx
    rbx = v4337;

    // 0x1411831bc: or r12, r13
    r12 = t40;

    // 0x1411831c6: mov r14, qword ptr [rbp - 0x40]
    r14 = v3891;

    // 0x1411831ca: imul r12, r14
    r12 = t41;

    // 0x1411831df: imul rdx, r14
    rdx = t42;

    // 0x1411831ed: mov rcx, r12
    rcx = v4484;

    // 0x1411831f0: imul rcx, r9
    rcx = t43;

    // 0x1411831f4: add rdx, rcx
    rdx = t44;

    // 0x141183209: sub rcx, rdx
    rcx = v4509;

    // 0x141183220: imul rax, r14
    rax = t45;

    // 0x141183224: add rax, rcx
    rax = t46;

    // 0x141183227: mov rcx, r11
    rcx = v4382;

    // 0x14118322e: add rax, qword ptr [rsi + rcx]
    rax = v4581;

    // 0x141183240: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3893;

    // 0x141183247: mov rdx, rsi
    rdx = v4614;

    // 0x14118324a: xor rdx, rax
    rdx = t47;

    // 0x14118324d: imul rdx, rax
    rdx = t48;

    // 0x141183251: mov rcx, rdx
    rcx = v4625;

    // 0x141183254: shr rcx, 0x3c
    rcx = t49;

    // 0x141183258: mov rdi, rdx
    rdi = v4625;

    // 0x14118325b: shr rdi, 0x20
    rdi = t50;

    // 0x14118325f: shr rdi, cl
    rdi = t51;

    // 0x141183262: xor rdi, rdx
    rdi = t52;

    // 0x141183265: imul rdi, rax
    rdi = t53;

    // 0x141183273: mov rdx, rsi
    rdx = v4614;

    // 0x141183276: mov r10, rsi
    r10 = v4614;

    // 0x141183279: xor rdx, rax
    rdx = t54;

    // 0x14118327c: imul rdx, rax
    rdx = t55;

    // 0x141183280: mov rcx, rdx
    rcx = v4678;

    // 0x141183283: shr rcx, 0x3c
    rcx = t56;

    // 0x141183287: mov rsi, rdx
    rsi = v4678;

    // 0x14118328a: shr rsi, 0x20
    rsi = t57;

    // 0x14118328e: shr rsi, cl
    rsi = t58;

    // 0x141183291: xor rsi, rdx
    rsi = t59;

    // 0x141183294: imul rsi, rax
    rsi = t60;

    // 0x141183298: xor rdi, rsi
    rdi = t61;

    // 0x1411832a5: add rdx, rdi
    rdx = t62;

    // 0x1411832b2: mov r9, r10
    r9 = v4669;

    // 0x1411832b5: xor r9, rax
    r9 = t63;

    // 0x1411832b8: imul r9, rax
    r9 = t64;

    // 0x1411832bc: mov rcx, r9
    rcx = v4746;

    // 0x1411832bf: shr rcx, 0x3c
    rcx = t65;

    // 0x1411832c3: mov rdi, r9
    rdi = v4746;

    // 0x1411832c6: shr rdi, 0x20
    rdi = t66;

    // 0x1411832ca: shr rdi, cl
    rdi = t67;

    // 0x1411832cd: xor rdi, r9
    rdi = t68;

    // 0x1411832d0: imul rdi, rax
    rdi = t69;

    // 0x1411832d4: xor rdi, rsi
    rdi = t70;

    // 0x1411832e1: mov r9, r10
    r9 = v4669;

    // 0x1411832e4: mov r15, r10
    r15 = v4669;

    // 0x1411832e7: xor r9, rax
    r9 = t71;

    // 0x1411832ea: imul r9, rax
    r9 = t72;

    // 0x1411832ee: mov rcx, r9
    rcx = v4806;

    // 0x1411832f1: shr rcx, 0x3c
    rcx = t73;

    // 0x1411832f5: mov r10, r9
    r10 = v4806;

    // 0x1411832f8: shr r10, 0x20
    r10 = t74;

    // 0x1411832fc: shr r10, cl
    r10 = t75;

    // 0x141183309: xor rcx, rdi
    rcx = t76;

    // 0x14118330c: xor r10, r9
    r10 = t77;

    // 0x14118330f: imul r10, rax
    r10 = t78;

    // 0x141183313: xor r10, rsi
    r10 = t79;

    // 0x141183320: xor rax, r10
    rax = t80;

    // 0x14118334f: add r11, rdi
    r11 = v4901;

    // 0x14118335b: or rax, rcx
    rax = t81;

    // 0x14118335e: sete dil
    rdi = t82;

    // 0x14118336c: mov r9, r15
    r9 = v4797;

    // 0x14118336f: xor r9, rax
    r9 = t83;

    // 0x141183372: imul r9, rax
    r9 = t84;

    // 0x141183376: mov rcx, r9
    rcx = v4966;

    // 0x141183379: shr rcx, 0x3c
    rcx = t85;

    // 0x14118337d: mov r10, r9
    r10 = v4966;

    // 0x141183380: shr r10, 0x20
    r10 = t86;

    // 0x141183384: shr r10, cl
    r10 = t87;

    // 0x141183387: xor r10, r9
    r10 = t88;

    // 0x14118338a: imul r10, rax
    r10 = t89;

    // 0x14118338e: xor r10, rsi
    r10 = t90;

    // 0x1411833a3: sete al
    rax = t91;

    // 0x1411833a6: and eax, edi
    rax = t92;

    // 0x1411833a8: mov rdi, rax
    rdi = v5028;

    // 0x1411833bc: xor r14, rax
    r14 = t93;

    // 0x1411833bf: imul r14, rax
    r14 = t94;

    // 0x1411833c3: mov rcx, r14
    rcx = v5057;

    // 0x1411833c6: shr rcx, 0x3c
    rcx = t95;

    // 0x1411833ca: mov r9, r14
    r9 = v5057;

    // 0x1411833cd: shr r9, 0x20
    r9 = t96;

    // 0x1411833d1: shr r9, cl
    r9 = t97;

    // 0x1411833d4: xor r9, r14
    r9 = t98;

    // 0x1411833d7: imul r9, rax
    r9 = t99;

    // 0x1411833db: xor r9, r8
    r9 = t100;

    // 0x1411833de: mov rax, r9
    rax = v5097;

    // 0x1411833e8: imul rdx, rdi
    rdx = t101;

    // 0x1411833f6: sub rdi, rdx
    rdi = t102;

    // 0x1411833f9: imul rdi, r13
    rdi = v5123;

    // 0x1411833fd: add rdi, rdx
    rdi = t103;

    // 0x141183400: sub rax, rdi
    rax = t104;

    // 0x14118340d: add r14, rax
    r14 = t105;

    // 0x141183410: imul r14, qword ptr [rbp - 0x18]
    r14 = t106;

    // 0x14118341f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3919;

    // 0x141183426: mov r8, r9
    r8 = v5167;

    // 0x141183429: xor r8, rdx
    r8 = v5165;

    // 0x141183430: mov rcx, r8
    rcx = v5178;

    // 0x141183437: mov rax, r8
    rax = v5178;

    // 0x141183441: add r14, rdi
    r14 = t107;

    // 0x141183455: mov rdi, r9
    rdi = v5167;

    // 0x141183458: xor rdi, rdx
    rdi = v5226;

    // 0x14118345f: mov rcx, rdi
    rcx = v5237;

    // 0x141183466: mov r8, rdi
    r8 = v5237;

    // 0x141183491: mov r8, r9
    r8 = v5167;

    // 0x141183494: mov rsi, r9
    rsi = v5167;

    // 0x141183497: xor r8, rdi
    r8 = v5293;

    // 0x14118349e: mov rcx, r8
    rcx = v5306;

    // 0x1411834a5: mov r9, r8
    r9 = v5306;

    // 0x1411834c6: mov r11, r14
    r11 = v5207;

    // 0x1411834c9: neg r11
    r11 = t108;

    // 0x1411834d6: sub r9, r14
    r9 = t109;

    // 0x1411834ee: mov r8, rsi
    r8 = v5297;

    // 0x1411834f1: xor r8, rdi
    r8 = v5395;

    // 0x1411834f8: mov rcx, r8
    rcx = v5406;

    // 0x1411834ff: mov r10, r8
    r10 = v5406;

    // 0x141183531: mov r10, rdi
    r10 = v5476;

    // 0x141183545: mov rdi, rsi
    rdi = v5297;

    // 0x141183548: xor rdi, rdx
    rdi = v5496;

    // 0x14118354f: mov rcx, rdi
    rcx = v5507;

    // 0x141183556: mov r8, rdi
    r8 = v5507;

    // 0x141183577: mov r8, r11
    r8 = v5364;

    // 0x14118357a: sub r8, r9
    r8 = v5564;

    // 0x14118357d: add rsi, r8
    rsi = t110;

    // 0x141183584: add r9, rsi
    r9 = v5582;

    // 0x141183587: sub r11, r9
    r11 = v5364;

    // 0x141183594: add rdi, r11
    rdi = t111;

    // 0x1411835a1: mov r13, qword ptr [rbp - 0x78]
    r13 = v4440;

    // 0x1411835a5: mov rbx, r13
    rbx = v5614;

    // 0x1411835a8: xor rbx, r11
    rbx = v5612;

    // 0x1411835af: mov rcx, rbx
    rcx = v5625;

    // 0x1411835b6: mov rdx, rbx
    rdx = v5625;

    // 0x1411835ca: mov r15, r13
    r15 = v5614;

    // 0x1411835cd: xor r15, r10
    r15 = v5654;

    // 0x1411835d4: mov rcx, r15
    rcx = v5665;

    // 0x1411835db: mov r12, r15
    r12 = v5665;

    // 0x14118360d: mov rbx, r13
    rbx = v5614;

    // 0x141183610: xor rbx, r10
    rbx = v5732;

    // 0x141183617: mov rcx, rbx
    rcx = v5743;

    // 0x14118361e: mov r15, rbx
    r15 = v5743;

    // 0x141183625: shr r15, cl
    r15 = v5758;

    // 0x14118363f: mov r12, qword ptr [rbp - 0x70]
    r12 = v2794;

    // 0x141183646: mov r10, qword ptr [rbp - 0x48]
    r10 = v3019;

    // 0x14118366b: mov r11, r13
    r11 = v5614;

    // 0x14118366e: xor r11, r10
    r11 = v5845;

    // 0x141183675: mov rcx, r11
    rcx = v5856;

    // 0x14118367c: mov r15, r11
    r15 = v5856;

    // 0x1411836a0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3808;

    // 0x1411836ab: lea rcx, [rcx + rax]
    rcx = v5922;

    // 0x1411836af: mov rax, qword ptr [rbp - 0x60]
    rax = v4322;

    // 0x1411836bf: mov r15, r10
    r15 = v5941;

    // 0x1411836cc: mov rax, r13
    rax = v5614;

    // 0x1411836cf: xor rax, r10
    rax = v5945;

    // 0x1411836d6: mov rcx, rax
    rcx = v5956;

    // 0x1411836dd: mov r11, rax
    r11 = v5956;

    // 0x1411836fb: add r8, r11
    r8 = t112;

    // 0x1411836fe: sub r8, rsi
    r8 = v6023;

    // 0x141183701: sub r8, rdi
    r8 = v6031;

    // 0x14118370e: add rax, r8
    rax = t113;

    // 0x141183711: add r14, qword ptr [rbp - 0xc8]
    r14 = t114;

    // 0x141183718: add r14, r9
    r14 = v6057;

    // 0x14118371b: add r14, rdi
    r14 = v6065;

    // 0x141183728: add rcx, r14
    rcx = t115;

    // 0x14118372f: add rcx, rax
    rcx = v6083;

    // 0x141183747: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4901;

    // 0x14118374e: add r8, qword ptr [rbp - 0x68]
    r8 = t116;

    // 0x141183757: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4362;

    // 0x14118375b: or rsi, qword ptr [rbp - 0x10]
    rsi = v6138;

    // 0x141183765: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2822;

    // 0x141183769: or rcx, rdi
    rcx = v6149;

    // 0x14118376c: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5476;

    // 0x141183773: or rcx, rbx
    rcx = v6165;

    // 0x141183776: or rcx, rsi
    rcx = v6140;

    // 0x141183779: mov r10, rsi
    r10 = v6140;

    // 0x141183780: imul rcx, r8
    rcx = t117;

    // 0x141183784: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4920;

    // 0x14118378b: sub r11, rcx
    r11 = t118;

    // 0x14118378e: add rcx, rax
    rcx = t119;

    // 0x141183795: mov r8, qword ptr [rbp - 0x110]
    r8 = v3971;

    // 0x14118379c: sub rax, r8
    rax = t120;

    // 0x14118379f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4343;

    // 0x1411837a6: imul rax, rsi
    rax = v6229;

    // 0x1411837aa: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3852;

    // 0x1411837b1: sub rdx, r8
    rdx = t121;

    // 0x1411837b4: sub rdx, rax
    rdx = t122;

    // 0x1411837b7: add rax, r8
    rax = t123;

    // 0x1411837ba: mov rcx, qword ptr [rbp - 8]
    rcx = v5812;

    // 0x1411837be: mov r14, rcx
    r14 = v6269;

    // 0x1411837c1: or r14, rbx
    r14 = v6165;

    // 0x1411837c4: or r14, r10
    r14 = v6181;

    // 0x1411837ce: or r14, r15
    r14 = v6280;

    // 0x1411837d1: imul rdx, r14
    rdx = t124;

    // 0x1411837d5: mov r12, r14
    r12 = v6298;

    // 0x1411837d8: add rdx, rax
    rdx = t125;

    // 0x1411837ef: mov r10, qword ptr [rbp - 0x40]
    r10 = v3891;

    // 0x1411837f3: imul r9, r10
    r9 = t126;

    // 0x1411837f7: mov rax, qword ptr [rbp - 0x118]
    rax = v3878;

    // 0x141183801: or rcx, r15
    rcx = v5987;

    // 0x141183808: mov r14, rcx
    r14 = v6355;

    // 0x14118380b: add r13, rax
    r13 = v6345;

    // 0x141183812: mov edx, r9d
    rdx = t127;

    // 0x141183815: sub rax, rdx
    rax = t128;

    // 0x141183818: imul rax, rsi
    rax = v6390;

    // 0x14118381c: mov rcx, rsi
    rcx = v6237;

    // 0x14118381f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3865;

    // 0x141183823: sub rsi, rdx
    rsi = t129;

    // 0x141183826: add rdx, rax
    rdx = t130;

    // 0x141183829: sub rsi, rax
    rsi = t131;

    // 0x14118382c: imul rsi, r12
    rsi = t132;

    // 0x141183830: mov r13, r12
    r13 = v6309;

    // 0x141183837: add rsi, rdx
    rsi = t133;

    // 0x141183848: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4484;

    // 0x14118384f: imul rsi, rdx
    rsi = t134;

    // 0x141183853: add rsi, r9
    rsi = t135;

    // 0x141183856: add rsi, qword ptr [rbp - 0x100]
    rsi = v6474;

    // 0x14118385d: mov rax, r10
    rax = v6339;

    // 0x141183860: imul rax, rdx
    rax = t136;

    // 0x141183864: add rax, qword ptr [rbp - 0xf8]
    rax = t137;

    // 0x14118386f: add rsi, rax
    rsi = v6482;

    // 0x141183872: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4593;

    // 0x141183876: sub rdx, rax
    rdx = v6516;

    // 0x14118387d: add rdx, rsi
    rdx = v6508;

    // 0x14118388e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2960;

    // 0x14118389a: add rax, rdx
    rax = v6551;

    // 0x1411838a1: mov r9, qword ptr [rbp - 0x128]
    r9 = v3932;

    // 0x1411838a8: mov rax, qword ptr [rbp - 0x130]
    rax = v3906;

    // 0x1411838af: sub rax, r9
    rax = t138;

    // 0x1411838b2: or r13, rcx
    r13 = t139;

    // 0x1411838b5: imul r13, rax
    r13 = t140;

    // 0x1411838c3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5928;

    // 0x1411838cb: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3919;

    // 0x1411838d2: sub rax, rdx
    rax = v6607;

    // 0x1411838da: add rax, rdx
    rax = v6611;

    // 0x1411838dd: mov rdx, rcx
    rdx = v6605;

    // 0x1411838e0: sub rdx, rax
    rdx = v6633;

    // 0x1411838e7: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3945;

    // 0x1411838ee: imul r10d, esi, 0x1ec08995
    r10 = t141;

    // 0x1411838f5: sub r10, rax
    r10 = v6650;

    // 0x1411838f8: add rax, rdx
    rax = v6643;

    // 0x1411838fb: sub r10, rdx
    r10 = v6654;

    // 0x141183902: add r10, rax
    r10 = v6662;

    // 0x141183905: mov rax, r11
    rax = v6200;

    // 0x141183910: mov rax, qword ptr [rbp - 0x158]
    rax = v2913;

    // 0x141183917: or rax, rdi
    rax = v6713;

    // 0x14118391a: or rax, rbx
    rax = v6715;

    // 0x14118391d: or rax, r14
    rax = v6722;

    // 0x141183920: mov rcx, rax
    rcx = v6729;

    // 0x14118392d: imul rax, rcx
    rax = v6738;

    // 0x14118393e: add r13, r9
    r13 = t142;

    // 0x141183941: imul rcx, r9
    rcx = v6580;

    // 0x141183949: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4401;

    // 0x141183950: sub rcx, rsi
    rcx = t143;

    // 0x141183957: add rcx, rsi
    rcx = v6647;

    // 0x141183961: mov rax, qword ptr [rbp - 0x140]
    rax = v3958;

    // 0x141183968: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4386;

    // 0x14118396f: sub rcx, rax
    rcx = t144;

    // 0x141183976: add rcx, rax
    rcx = v6810;

    // 0x141183980: mov rax, qword ptr [rbp - 0x28]
    rax = v4414;

    // 0x141183984: sub rax, r8
    rax = t145;

    // 0x14118398f: add rax, r8
    rax = v6227;

    // 0x141183996: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3893;

    // 0x14118399d: mov rax, qword ptr [rbp - 0x30]
    rax = v4427;

    // 0x1411839a1: sub rax, r15
    rax = t146;

    // 0x1411839a8: add rax, r15
    rax = v6889;

    // 0x1411839af: mov eax, r15d
    rax = t147;

    // 0x1411839b2: and eax, 0x2d49bca
    rax = t148;

    // 0x1411839b7: add eax, eax
    rax = t149;

    // 0x1411839be: lea esi, [r15 + rdx]
    rsi = t150;

    // 0x1411839c7: and esi, ebx
    rsi = t151;

    // 0x1411839c9: neg eax
    rax = t152;

    // 0x1411839cb: lea r11d, [r15 + rax]
    r11 = t153;

    // 0x1411839cf: add r11d, 0x6d49bca
    r11 = t154;

    // 0x1411839d6: and r11d, ebx
    r11 = t155;

    // 0x1411839d9: mov rdi, r15
    rdi = v6889;

    // 0x1411839dc: shr rdi, 0x1b
    rdi = t156;

    // 0x1411839e0: mov r9, r15
    r9 = v6889;

    // 0x1411839e3: shr r9, 0x1a
    r9 = t157;

    // 0x1411839e7: and r9d, 0x2dc9d5
    r9 = t158;

    // 0x1411839f3: setb r8b
    r8 = t159;

    // 0x1411839fd: seta r14b
    r14 = t160;

    // 0x141183a01: add edi, r8d
    rdi = t161;

    // 0x141183a09: lea edx, [rdi + rax]
    rdx = t162;

    // 0x141183a0c: mov esi, edx
    rsi = t162;

    // 0x141183a0e: and esi, ebx
    rsi = t163;

    // 0x141183a10: sub edx, r9d
    rdx = t164;

    // 0x141183a13: sub edx, r14d
    rdx = t165;

    // 0x141183a16: and ebx, edx
    rbx = t166;

    // 0x141183a18: shl rdx, 0x1b
    rdx = t167;

    // 0x141183a1c: or r11, rdx
    r11 = t168;

    // 0x141183a1f: mov r12, r15
    r12 = v6889;

    // 0x141183a22: shr r12, 0x36
    r12 = t169;

    // 0x141183a26: mov rdx, r15
    rdx = v6889;

    // 0x141183a29: shr rdx, 0x35
    rdx = t170;

    // 0x141183a2d: and edx, 0x1b1
    rdx = t171;

    // 0x141183a37: setb cl
    rcx = t172;

    // 0x141183a42: sete al
    rax = t173;

    // 0x141183a45: and eax, r8d
    rax = t174;

    // 0x141183a48: or eax, ecx
    rax = t175;

    // 0x141183a4e: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2673;

    // 0x141183a55: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6095;

    // 0x141183a5c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6311;

    // 0x141183a67: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6447;

    // 0x141183a6f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6368;

    // 0x141183a77: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6530;

    // 0x141183a7f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6905;

    // 0x141183a8a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6561;

    // 0x141183aa3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6208;

    // 0x141183aae: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6762;

    // 0x141183ab9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6791;

    // 0x141183ac7: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6826;

    // 0x141183ad5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6870;

    // 0x141183ae0: mov r10, rsi
    r10 = v7202;

    // 0x141183ae3: seta cl
    rcx = t176;

    // 0x141183ae8: add r9d, r14d
    r9 = t177;

    // 0x141183aeb: sete sil
    rsi = t178;

    // 0x141183aef: and esi, r14d
    rsi = t179;

    // 0x141183af2: or esi, ecx
    rsi = t180;

    // 0x141183af4: add esi, edx
    rsi = t181;

    // 0x141183af6: add eax, r12d
    rax = t182;

    // 0x141183af9: sub eax, esi
    rax = t183;

    // 0x141183b05: and rcx, r11
    rcx = t184;

    // 0x141183b08: add eax, 0xd8
    rax = t185;

    // 0x141183b0d: shl rax, 0x36
    rax = t186;

    // 0x141183b11: or rcx, rax
    rcx = t187;

    // 0x141183b1e: and rdx, r15
    rdx = t188;

    // 0x141183b21: add rdx, rdx
    rdx = t189;

    // 0x141183b2e: add rax, r15
    rax = t190;

    // 0x141183b31: mov rsi, rax
    rsi = v7498;

    // 0x141183b34: sub rax, rdx
    rax = t191;

    // 0x141183b41: mov r8, r15
    r8 = v6889;

    // 0x141183b44: and r8, rdi
    r8 = t192;

    // 0x141183b47: and rsi, rdi
    rsi = t193;

    // 0x141183b4a: mov rdx, r15
    rdx = v6889;

    // 0x141183b4d: shr rdx, 0x29
    rdx = t194;

    // 0x141183b51: shr r15, 0x28
    r15 = t195;

    // 0x141183b55: and r15d, 0x32f7d5
    r15 = t196;

    // 0x141183b5f: adc edx, 0
    rdx = t197;

    // 0x141183b62: and rax, rdi
    rax = t198;

    // 0x141183b68: sbb edx, r15d
    rdx = t199;

    // 0x141183b6b: add edx, 0x597bea
    rdx = t200;

    // 0x141183b71: shl rdx, 0x29
    rdx = t201;

    // 0x141183b75: or rdx, rax
    rdx = t202;

    // 0x141183b78: sub rdx, rcx
    rdx = t203;

    // 0x141183b7b: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4343;

    // 0x141183b82: imul rdx, r9
    rdx = v7622;

    // 0x141183b86: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3984;

    // 0x141183b8d: sub rsi, rcx
    rsi = t204;

    // 0x141183b90: sub rsi, rdx
    rsi = t205;

    // 0x141183b93: imul rsi, qword ptr [rbp - 0x68]
    rsi = t206;

    // 0x141183b98: add rsi, rdx
    rsi = t207;

    // 0x141183b9b: add rsi, rcx
    rsi = t208;

    // 0x141183baf: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4521;

    // 0x141183bc1: add rcx, rax
    rcx = v7693;

    // 0x141183bc4: add rcx, qword ptr [rbp - 0x20]
    rcx = v7695;

    // 0x141183be0: add rdx, rax
    rdx = v7717;

    // 0x141183be3: mov r11, qword ptr [rbp - 8]
    r11 = v6366;

    // 0x141183beb: add rdx, rcx
    rdx = v7719;

    // 0x141183bff: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5097;

    // 0x141183c06: sub rax, rdi
    rax = t209;

    // 0x141183c1b: sub rcx, rdi
    rcx = t210;

    // 0x141183c1e: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3839;

    // 0x141183c25: sub rcx, rax
    rcx = v7777;

    // 0x141183c28: sub rcx, rsi
    rcx = t211;

    // 0x141183c35: add rdx, rcx
    rdx = t212;

    // 0x141183c38: mov rcx, rdi
    rcx = v7754;

    // 0x141183c3b: add rcx, rsi
    rcx = t213;

    // 0x141183c3e: add rcx, rax
    rcx = v7815;

    // 0x141183c4b: add rax, rcx
    rax = t214;

    // 0x141183c52: add rax, rdx
    rax = v7833;

    // 0x141183c72: mov r8, qword ptr [rbp - 0x160]
    r8 = v3253;

    // 0x141183c89: add rcx, rax
    rcx = v7890;

    // 0x141183c9d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5028;

    // 0x141183ca4: imul rax, rdx
    rax = t215;

    // 0x141183cb2: imul rcx, rdx
    rcx = t216;

    // 0x141183cc0: add rdx, rcx
    rdx = t217;

    // 0x141183cc3: imul rdx, r9
    rdx = v7933;

    // 0x141183cc7: sub rcx, rdx
    rcx = t218;

    // 0x141183cd4: add rsi, rcx
    rsi = t219;

    // 0x141183cd7: imul rsi, qword ptr [rbp - 0x18]
    rsi = t220;

    // 0x141183cdc: sub rcx, rsi
    rcx = t221;

    // 0x141183cdf: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5476;

    // 0x141183cea: sub rcx, rdi
    rcx = v7967;

    // 0x141183ced: mov r9, rdi
    r9 = v7977;

    // 0x141183cfa: add rdi, rcx
    rdi = t222;

    // 0x141183d01: add rax, r8
    rax = t223;

    // 0x141183d04: add rax, rdx
    rax = t224;

    // 0x141183d07: add rax, rsi
    rax = t225;

    // 0x141183d0a: add rax, r9
    rax = v8021;

    // 0x141183d0d: add rax, rdi
    rax = v8029;

    // 0x141183d1a: add rcx, rax
    rcx = t226;

    // 0x141183d1d: add rcx, rbx
    rcx = t227;

    // 0x141183d20: mov r12, r10
    r12 = v7382;

    // 0x141183d2a: pop rbp
    rbp = v2057;

    // 0x14039d4fc: mov rsp, r12
    rsp = v8063;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7217;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7230;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7243;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7256;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7269;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6754;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6682;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7317;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7330;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7343;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7356;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7369;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7666;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v8097;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v8147;

    // 0x14001ac30: mov rdi, rcx
    rdi = v8091;

    // 0x14001ac3d: imul rdx, rax
    rdx = t228;

    // 0x14001ac41: mov r15, rdx
    r15 = v8364;

    // 0x14001ac44: shr r15, 0x20
    r15 = t229;

    // 0x14001ac48: mov rcx, rdx
    rcx = v8364;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t230;

    // 0x14001ac4f: shr r15, cl
    r15 = t231;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t232;

    // 0x14001ac5f: imul r15, rax
    r15 = t233;

    // 0x14001ac63: xor r15, rbx
    r15 = t234;

    // 0x14001ac70: imul rax, r15
    rax = t235;

    // 0x14001ac7e: xor r8, rax
    r8 = t236;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v8435;

    // 0x14027c200: mov rax, rcx
    rax = v8437;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t237;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t238;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t239;
    *(uint8_t*)0x7fff001fee4e = t240;
    *(uint8_t*)0x7fff001fee4d = t241;
    *(uint8_t*)0x7fff001fee4c = t242;
    *(uint8_t*)0x7fff001fee4b = t243;
    *(uint8_t*)0x7fff001fee4a = t244;
    *(uint8_t*)0x7fff001fee49 = t245;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t246;
    *(uint8_t*)0x7fff001fee76 = t247;
    *(uint8_t*)0x7fff001fee75 = t248;
    *(uint8_t*)0x7fff001fee74 = t249;
    *(uint8_t*)0x7fff001fee73 = t250;
    *(uint8_t*)0x7fff001fee72 = t251;
    *(uint8_t*)0x7fff001fee71 = t252;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t253;
    *(uint8_t*)0x7fff001fee96 = t254;
    *(uint8_t*)0x7fff001fee95 = t255;
    *(uint8_t*)0x7fff001fee94 = t256;
    *(uint8_t*)0x7fff001fee93 = t257;
    *(uint8_t*)0x7fff001fee92 = t258;
    *(uint8_t*)0x7fff001fee91 = t259;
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
    *(uint8_t*)0x7fff001feecf = t260;
    *(uint8_t*)0x7fff001feece = t261;
    *(uint8_t*)0x7fff001feecd = t262;
    *(uint8_t*)0x7fff001feecc = t263;
    *(uint8_t*)0x7fff001feecb = t264;
    *(uint8_t*)0x7fff001feeca = t265;
    *(uint8_t*)0x7fff001feec9 = t266;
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
    *(uint8_t*)0x7fff001fee27 = t267;
    *(uint8_t*)0x7fff001fee26 = t268;
    *(uint8_t*)0x7fff001fee25 = t269;
    *(uint8_t*)0x7fff001fee24 = t270;
    *(uint8_t*)0x7fff001fee23 = t271;
    *(uint8_t*)0x7fff001fee22 = t272;
    *(uint8_t*)0x7fff001fee21 = t273;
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
    *(uint8_t*)0x7fff001fef2f = t274;
    *(uint8_t*)0x7fff001fef2e = t275;
    *(uint8_t*)0x7fff001fef2d = t276;
    *(uint8_t*)0x7fff001fef2c = t277;
    *(uint8_t*)0x7fff001fef2b = t278;
    *(uint8_t*)0x7fff001fef2a = t279;
    *(uint8_t*)0x7fff001fef29 = t280;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t281;
    *(uint8_t*)0x7fff001fef3e = t282;
    *(uint8_t*)0x7fff001fef3d = t283;
    *(uint8_t*)0x7fff001fef3c = t284;
    *(uint8_t*)0x7fff001fef3b = t285;
    *(uint8_t*)0x7fff001fef3a = t286;
    *(uint8_t*)0x7fff001fef39 = t287;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t288;
    *(uint8_t*)0x7fff001fef46 = t289;
    *(uint8_t*)0x7fff001fef45 = t290;
    *(uint8_t*)0x7fff001fef44 = t291;
    *(uint8_t*)0x7fff001fef43 = t292;
    *(uint8_t*)0x7fff001fef42 = t293;
    *(uint8_t*)0x7fff001fef41 = t294;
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
    *(uint8_t*)0x7fff001fef67 = t295;
    *(uint8_t*)0x7fff001fef66 = t296;
    *(uint8_t*)0x7fff001fef65 = t297;
    *(uint8_t*)0x7fff001fef64 = t298;
    *(uint8_t*)0x7fff001fef63 = t299;
    *(uint8_t*)0x7fff001fef62 = t300;
    *(uint8_t*)0x7fff001fef61 = t301;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t302;
    *(uint8_t*)0x7fff001fef96 = t303;
    *(uint8_t*)0x7fff001fef95 = t304;
    *(uint8_t*)0x7fff001fef94 = t305;
    *(uint8_t*)0x7fff001fef93 = t306;
    *(uint8_t*)0x7fff001fef92 = t307;
    *(uint8_t*)0x7fff001fef91 = t308;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t309;
    *(uint8_t*)0x7fff001fef9e = t310;
    *(uint8_t*)0x7fff001fef9d = t311;
    *(uint8_t*)0x7fff001fef9c = t312;
    *(uint8_t*)0x7fff001fef9b = t313;
    *(uint8_t*)0x7fff001fef9a = t314;
    *(uint8_t*)0x7fff001fef99 = t315;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t316;
    *(uint8_t*)0x7fff001fefb6 = t317;
    *(uint8_t*)0x7fff001fefb5 = t318;
    *(uint8_t*)0x7fff001fefb4 = t319;
    *(uint8_t*)0x7fff001fefb3 = t320;
    *(uint8_t*)0x7fff001fefb2 = t321;
    *(uint8_t*)0x7fff001fefb1 = t322;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041918b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140231bfc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140231c0d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141182c8f: push rbp
    *(uint8_t*)0x7fff001fee37 = t295;
    *(uint8_t*)0x7fff001fee36 = t296;
    *(uint8_t*)0x7fff001fee35 = t297;
    *(uint8_t*)0x7fff001fee34 = t298;
    *(uint8_t*)0x7fff001fee33 = t299;
    *(uint8_t*)0x7fff001fee32 = t300;
    *(uint8_t*)0x7fff001fee31 = t301;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141182cc3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1e1934776c554fcd;

    // 0x141182cc9: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2822;

    // 0x141182cd9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1e1934776c554fce;

    // 0x141182d00: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2852;

    // 0x141182d11: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xffef7b44f40fa8bb;

    // 0x141182d18: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2913;

    // 0x141182d2c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xffef7b44f40fa8bc;

    // 0x141182d36: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2943;

    // 0x141182d6b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa190c684e3269d5a;

    // 0x141182d8a: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2960;

    // 0x141182d9e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3046;

    // 0x141182db3: cmp r9, 0x60
    *(bytes<0>*)<sym> = 0x4ffef1000;

    // 0x141182dfb: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x74;
    *(uint8_t*)0x7fff001fedc6 = 0xf8;
    *(uint8_t*)0x7fff001fedc5 = 0xa5;
    *(uint8_t*)0x7fff001fedc4 = 0x54;
    *(uint8_t*)0x7fff001fedc3 = 0x97;
    *(uint8_t*)0x7fff001fedc2 = 0x90;
    *(uint8_t*)0x7fff001fedc1 = 0x65;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x141182e2b: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3d;
    *(uint64_t*)0x7fff001fecd0 = v3253;

    // 0x141182e5f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3322;

    // 0x141182e74: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xe8;

    // 0x141182e91: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3397;

    // 0x141182ea1: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4ffef1000;

    // 0x141182eb7: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3464;

    // 0x141182ec7: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x4ffef1000;

    // 0x141182ee9: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x4ffef1000;

    // 0x141182f09: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x108;

    // 0x141182f2b: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x4ffef1000;

    // 0x141182f44: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3019;

    // 0x141182f55: cmp rsi, r15
    *(bytes<0>*)<sym> = 0x4ffef1000;

    // 0x141182f81: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t323;
    *(uint8_t*)0x7fff001fedce = t324;
    *(uint8_t*)0x7fff001fedcd = t325;
    *(uint8_t*)0x7fff001fedcc = t326;
    *(uint8_t*)0x7fff001fedcb = t327;
    *(uint8_t*)0x7fff001fedca = t328;
    *(uint8_t*)0x7fff001fedc9 = t329;
    *(uint64_t*)0x7fff001fedc8 = v3787;

    // 0x141182f8d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3808;

    // 0x141182f91: cmp r13, r15
    *(bytes<0>*)<sym> = 0x4ffef1000;

    // 0x141182f9b: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x28;
    *(uint8_t*)0x7fff001fed6e = 0xf7;
    *(uint8_t*)0x7fff001fed6d = 0x44;
    *(uint8_t*)0x7fff001fed6c = 0xaf;
    *(uint8_t*)0x7fff001fed6b = 0xcc;
    *(uint8_t*)0x7fff001fed6a = 0x2c;
    *(uint8_t*)0x7fff001fed69 = 0xaa;
    *(uint64_t*)0x7fff001fed68 = v3839;

    // 0x141182fa7: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t330;
    *(uint8_t*)0x7fff001fed9e = t331;
    *(uint8_t*)0x7fff001fed9d = t332;
    *(uint8_t*)0x7fff001fed9c = t333;
    *(uint8_t*)0x7fff001fed9b = t334;
    *(uint8_t*)0x7fff001fed9a = t335;
    *(uint8_t*)0x7fff001fed99 = t336;
    *(uint64_t*)0x7fff001fed98 = v3852;

    // 0x141182fb3: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t337;
    *(uint8_t*)0x7fff001fedfe = t338;
    *(uint8_t*)0x7fff001fedfd = t339;
    *(uint8_t*)0x7fff001fedfc = t340;
    *(uint8_t*)0x7fff001fedfb = t341;
    *(uint8_t*)0x7fff001fedfa = t342;
    *(uint8_t*)0x7fff001fedf9 = t343;
    *(uint64_t*)0x7fff001fedf8 = v3865;

    // 0x141182fbc: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3878;

    // 0x141182fd0: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t344;
    *(uint8_t*)0x7fff001fed76 = t345;
    *(uint8_t*)0x7fff001fed75 = t346;
    *(uint8_t*)0x7fff001fed74 = t347;
    *(uint8_t*)0x7fff001fed73 = t348;
    *(uint8_t*)0x7fff001fed72 = t349;
    *(uint8_t*)0x7fff001fed71 = t350;
    *(uint64_t*)0x7fff001fed70 = v3893;

    // 0x141182fdf: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t351;
    *(uint8_t*)0x7fff001fed06 = t352;
    *(uint8_t*)0x7fff001fed05 = t353;
    *(uint8_t*)0x7fff001fed04 = t354;
    *(uint8_t*)0x7fff001fed03 = t355;
    *(uint8_t*)0x7fff001fed02 = t356;
    *(uint8_t*)0x7fff001fed01 = t357;
    *(uint64_t*)0x7fff001fed00 = v3906;

    // 0x141182fee: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3919;

    // 0x141182ffd: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t358;
    *(uint8_t*)0x7fff001fed0e = t359;
    *(uint8_t*)0x7fff001fed0d = t360;
    *(uint8_t*)0x7fff001fed0c = t361;
    *(uint8_t*)0x7fff001fed0b = t362;
    *(uint8_t*)0x7fff001fed0a = t363;
    *(uint8_t*)0x7fff001fed09 = t364;
    *(uint64_t*)0x7fff001fed08 = v3932;

    // 0x14118300c: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t365;
    *(uint8_t*)0x7fff001fecfe = t366;
    *(uint8_t*)0x7fff001fecfd = t367;
    *(uint8_t*)0x7fff001fecfc = t368;
    *(uint8_t*)0x7fff001fecfb = t369;
    *(uint8_t*)0x7fff001fecfa = t370;
    *(uint8_t*)0x7fff001fecf9 = t371;
    *(uint64_t*)0x7fff001fecf8 = v3945;

    // 0x14118301b: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t372;
    *(uint8_t*)0x7fff001fecf6 = t373;
    *(uint8_t*)0x7fff001fecf5 = t374;
    *(uint8_t*)0x7fff001fecf4 = t375;
    *(uint8_t*)0x7fff001fecf3 = t376;
    *(uint8_t*)0x7fff001fecf2 = t377;
    *(uint8_t*)0x7fff001fecf1 = t378;
    *(uint64_t*)0x7fff001fecf0 = v3958;

    // 0x14118302a: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t379;
    *(uint8_t*)0x7fff001fed26 = t380;
    *(uint8_t*)0x7fff001fed25 = t381;
    *(uint8_t*)0x7fff001fed24 = t382;
    *(uint8_t*)0x7fff001fed23 = t383;
    *(uint8_t*)0x7fff001fed22 = t384;
    *(uint8_t*)0x7fff001fed21 = t385;
    *(uint64_t*)0x7fff001fed20 = v3971;

    // 0x141183039: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t386;
    *(uint8_t*)0x7fff001fece6 = t387;
    *(uint8_t*)0x7fff001fece5 = t388;
    *(uint8_t*)0x7fff001fece4 = t389;
    *(uint8_t*)0x7fff001fece3 = t390;
    *(uint8_t*)0x7fff001fece2 = t391;
    *(uint8_t*)0x7fff001fece1 = t392;
    *(uint64_t*)0x7fff001fece0 = v3984;

    // 0x14118304e: mov qword ptr [rbx + rax], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v3999;

    // 0x141183081: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1411830d5: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t393;
    *(uint8_t*)0x7fff001fedf6 = t394;
    *(uint8_t*)0x7fff001fedf5 = t395;
    *(uint8_t*)0x7fff001fedf4 = t396;
    *(uint8_t*)0x7fff001fedf3 = t397;
    *(uint8_t*)0x7fff001fedf2 = t398;
    *(uint8_t*)0x7fff001fedf1 = t399;
    *(uint64_t*)0x7fff001fedf0 = v3891;

    // 0x141183150: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v4322;

    // 0x14118316d: and eax, r12d
    *(bytes<0>*)<sym> = t400;

    // 0x141183173: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t401;
    *(uint8_t*)0x7fff001fee1e = t402;
    *(uint8_t*)0x7fff001fee1d = t403;
    *(uint8_t*)0x7fff001fee1c = t404;
    *(uint8_t*)0x7fff001fee1b = t405;
    *(uint8_t*)0x7fff001fee1a = t406;
    *(uint8_t*)0x7fff001fee19 = t407;
    *(uint64_t*)0x7fff001fee18 = v4362;

    // 0x141183186: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4386;

    // 0x141183195: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4401;

    // 0x1411831a0: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4414;

    // 0x1411831a8: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4427;

    // 0x1411831b0: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4440;

    // 0x1411831bf: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4343;

    // 0x1411831ce: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t408;
    *(uint8_t*)0x7fff001fed46 = t409;
    *(uint8_t*)0x7fff001fed45 = t410;
    *(uint8_t*)0x7fff001fed44 = t411;
    *(uint8_t*)0x7fff001fed43 = t412;
    *(uint8_t*)0x7fff001fed42 = t413;
    *(uint8_t*)0x7fff001fed41 = t414;
    *(uint64_t*)0x7fff001fed40 = v4484;

    // 0x1411831fa: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4521;

    // 0x141183202: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4534;

    // 0x14118320c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t415;
    *(uint8_t*)0x7fff001fed3e = t416;
    *(uint8_t*)0x7fff001fed3d = t417;
    *(uint8_t*)0x7fff001fed3c = t418;
    *(uint8_t*)0x7fff001fed3b = t419;
    *(uint8_t*)0x7fff001fed3a = t420;
    *(uint8_t*)0x7fff001fed39 = t421;
    *(uint64_t*)0x7fff001fed38 = v4549;

    // 0x141183232: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t422;
    *(uint8_t*)0x7fff001fedb6 = t423;
    *(uint8_t*)0x7fff001fedb5 = t424;
    *(uint8_t*)0x7fff001fedb4 = t425;
    *(uint8_t*)0x7fff001fedb3 = t426;
    *(uint8_t*)0x7fff001fedb2 = t427;
    *(uint8_t*)0x7fff001fedb1 = t428;
    *(uint64_t*)0x7fff001fedb0 = v4593;

    // 0x141183334: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x65;
    *(uint8_t*)0x7fff001fed5e = 0x31;
    *(uint8_t*)0x7fff001fed5d = 0x97;
    *(uint8_t*)0x7fff001fed5c = 0x2f;
    *(uint8_t*)0x7fff001fed5b = 0x7a;
    *(uint8_t*)0x7fff001fed5a = 0x4a;
    *(uint8_t*)0x7fff001fed59 = 0xcf;
    *(uint64_t*)0x7fff001fed58 = v4880;

    // 0x141183348: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0x80;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xe0;
    *(uint8_t*)0x7fff001fed51 = 0xf;
    *(uint64_t*)0x7fff001fed50 = v4901;

    // 0x141183352: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0x80;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xe0;
    *(uint8_t*)0x7fff001fed49 = 0xf;
    *(uint64_t*)0x7fff001fed48 = v4920;

    // 0x14118339b: cmp r10, rax
    *(bytes<0>*)<sym> = t429;

    // 0x1411833a6: and eax, edi
    *(bytes<0>*)<sym> = t430;

    // 0x1411833ab: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t431;
    *(uint8_t*)0x7fff001fed16 = t432;
    *(uint8_t*)0x7fff001fed15 = t433;
    *(uint8_t*)0x7fff001fed14 = t434;
    *(uint8_t*)0x7fff001fed13 = t435;
    *(uint8_t*)0x7fff001fed12 = t436;
    *(uint8_t*)0x7fff001fed11 = t437;
    *(uint64_t*)0x7fff001fed10 = v5028;

    // 0x1411833e1: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t438;
    *(uint8_t*)0x7fff001fed2e = t439;
    *(uint8_t*)0x7fff001fed2d = t440;
    *(uint8_t*)0x7fff001fed2c = t441;
    *(uint8_t*)0x7fff001fed2b = t442;
    *(uint8_t*)0x7fff001fed2a = t443;
    *(uint8_t*)0x7fff001fed29 = t444;
    *(uint64_t*)0x7fff001fed28 = v5097;

    // 0x141183520: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbaea357c78f32ade;

    // 0x141183534: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5476;

    // 0x141183650: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5812;

    // 0x14118369d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x875c5096d3b502a;

    // 0x1411836b7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5928;

    // 0x1411836f7: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x58;
    *(uint8_t*)0x7fff001fedee = 0x63;
    *(uint8_t*)0x7fff001feded = 0xdd;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x2b;
    *(uint8_t*)0x7fff001fedea = 0xa2;
    *(uint8_t*)0x7fff001fede9 = 0xf3;
    *(uint64_t*)0x7fff001fede8 = v6005;

    // 0x141183732: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t445;
    *(uint8_t*)0x7fff001fedd6 = t446;
    *(uint8_t*)0x7fff001fedd5 = t447;
    *(uint8_t*)0x7fff001fedd4 = t448;
    *(uint8_t*)0x7fff001fedd3 = t449;
    *(uint8_t*)0x7fff001fedd2 = t450;
    *(uint8_t*)0x7fff001fedd1 = t451;
    *(uint64_t*)0x7fff001fedd0 = v6095;

    // 0x14118377c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t452;
    *(uint8_t*)0x7fff001fee1e = t453;
    *(uint8_t*)0x7fff001fee1d = t454;
    *(uint8_t*)0x7fff001fee1c = t455;
    *(uint8_t*)0x7fff001fee1b = t405;
    *(uint8_t*)0x7fff001fee1a = t406;
    *(uint8_t*)0x7fff001fee19 = t407;
    *(uint64_t*)0x7fff001fee18 = v6140;

    // 0x141183791: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t456;
    *(uint8_t*)0x7fff001fedde = t457;
    *(uint8_t*)0x7fff001feddd = t458;
    *(uint8_t*)0x7fff001feddc = t459;
    *(uint8_t*)0x7fff001feddb = t460;
    *(uint8_t*)0x7fff001fedda = t461;
    *(uint8_t*)0x7fff001fedd9 = t462;
    *(uint64_t*)0x7fff001fedd8 = v6208;

    // 0x1411837c7: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5987;

    // 0x1411837db: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t463;
    *(uint8_t*)0x7fff001fed9e = t464;
    *(uint8_t*)0x7fff001fed9d = t465;
    *(uint8_t*)0x7fff001fed9c = t466;
    *(uint8_t*)0x7fff001fed9b = t467;
    *(uint8_t*)0x7fff001fed9a = t468;
    *(uint8_t*)0x7fff001fed99 = t469;
    *(uint64_t*)0x7fff001fed98 = v6311;

    // 0x14118380e: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v6368;

    // 0x141183812: mov edx, r9d
    *(bytes<0>*)<sym> = t470;

    // 0x141183833: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t471;
    *(uint8_t*)0x7fff001fedce = t472;
    *(uint8_t*)0x7fff001fedcd = t473;
    *(uint8_t*)0x7fff001fedcc = t474;
    *(uint8_t*)0x7fff001fedcb = t405;
    *(uint8_t*)0x7fff001fedca = t406;
    *(uint8_t*)0x7fff001fedc9 = t407;
    *(uint64_t*)0x7fff001fedc8 = v6309;

    // 0x14118383a: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t475;
    *(uint8_t*)0x7fff001fedfe = t476;
    *(uint8_t*)0x7fff001fedfd = t477;
    *(uint8_t*)0x7fff001fedfc = t478;
    *(uint8_t*)0x7fff001fedfb = t479;
    *(uint8_t*)0x7fff001fedfa = t480;
    *(uint8_t*)0x7fff001fedf9 = t481;
    *(uint64_t*)0x7fff001fedf8 = v6447;

    // 0x141183880: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t482;
    *(uint8_t*)0x7fff001fedb6 = t483;
    *(uint8_t*)0x7fff001fedb5 = t484;
    *(uint8_t*)0x7fff001fedb4 = t485;
    *(uint8_t*)0x7fff001fedb3 = t486;
    *(uint8_t*)0x7fff001fedb2 = t487;
    *(uint8_t*)0x7fff001fedb1 = t488;
    *(uint64_t*)0x7fff001fedb0 = v6530;

    // 0x14118389d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v6561;

    // 0x1411838ee: imul r10d, esi, 0x1ec08995
    *(bytes<0>*)<sym> = t489;

    // 0x14118390c: add qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t456;
    *(uint8_t*)0x7fff001fedde = t457;
    *(uint8_t*)0x7fff001feddd = t458;
    *(uint8_t*)0x7fff001feddc = t459;
    *(uint8_t*)0x7fff001feddb = t460;
    *(uint8_t*)0x7fff001fedda = t461;
    *(uint8_t*)0x7fff001fedd9 = t462;
    *(uint64_t*)0x7fff001fedd8 = v6208;

    // 0x141183945: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t490;
    *(uint8_t*)0x7fff001fedf6 = t491;
    *(uint8_t*)0x7fff001fedf5 = t492;
    *(uint8_t*)0x7fff001fedf4 = t493;
    *(uint8_t*)0x7fff001fedf3 = t494;
    *(uint8_t*)0x7fff001fedf2 = t495;
    *(uint8_t*)0x7fff001fedf1 = t496;
    *(uint64_t*)0x7fff001fedf0 = v6762;

    // 0x14118395a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t497;
    *(uint8_t*)0x7fff001fedae = t498;
    *(uint8_t*)0x7fff001fedad = t499;
    *(uint8_t*)0x7fff001fedac = t500;
    *(uint8_t*)0x7fff001fedab = t501;
    *(uint8_t*)0x7fff001fedaa = t502;
    *(uint8_t*)0x7fff001feda9 = t503;
    *(uint64_t*)0x7fff001feda8 = v6791;

    // 0x141183979: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t504;
    *(uint8_t*)0x7fff001feda6 = t505;
    *(uint8_t*)0x7fff001feda5 = t506;
    *(uint8_t*)0x7fff001feda4 = t507;
    *(uint8_t*)0x7fff001feda3 = t508;
    *(uint8_t*)0x7fff001feda2 = t509;
    *(uint8_t*)0x7fff001feda1 = t510;
    *(uint64_t*)0x7fff001feda0 = v6826;

    // 0x141183987: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v6366;

    // 0x141183992: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t511;
    *(uint8_t*)0x7fff001fee0e = t512;
    *(uint8_t*)0x7fff001fee0d = t513;
    *(uint8_t*)0x7fff001fee0c = t514;
    *(uint8_t*)0x7fff001fee0b = t515;
    *(uint8_t*)0x7fff001fee0a = t516;
    *(uint8_t*)0x7fff001fee09 = t517;
    *(uint64_t*)0x7fff001fee08 = v6870;

    // 0x1411839ab: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t518;
    *(uint8_t*)0x7fff001fee06 = t519;
    *(uint8_t*)0x7fff001fee05 = t520;
    *(uint8_t*)0x7fff001fee04 = t521;
    *(uint8_t*)0x7fff001fee03 = t522;
    *(uint8_t*)0x7fff001fee02 = t523;
    *(uint8_t*)0x7fff001fee01 = t524;
    *(uint64_t*)0x7fff001fee00 = v6905;

    // 0x1411839af: mov eax, r15d
    *(bytes<0>*)<sym> = t525;

    // 0x1411839b2: and eax, 0x2d49bca
    *(bytes<0>*)<sym> = t526;

    // 0x1411839b7: add eax, eax
    *(bytes<0>*)<sym> = t527;

    // 0x1411839be: lea esi, [r15 + rdx]
    *(bytes<0>*)<sym> = t528;

    // 0x1411839c7: and esi, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x1411839c9: neg eax
    *(bytes<0>*)<sym> = t530;

    // 0x1411839cb: lea r11d, [r15 + rax]
    *(bytes<0>*)<sym> = t531;

    // 0x1411839cf: add r11d, 0x6d49bca
    *(bytes<0>*)<sym> = t532;

    // 0x1411839d6: and r11d, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x1411839e7: and r9d, 0x2dc9d5
    *(bytes<0>*)<sym> = t534;

    // 0x1411839f1: cmp esi, edx
    *(bytes<0>*)<sym> = t535;

    // 0x1411839fa: cmp r11d, esi
    *(bytes<0>*)<sym> = t536;

    // 0x141183a01: add edi, r8d
    *(bytes<0>*)<sym> = t537;

    // 0x141183a09: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t538;

    // 0x141183a0e: and esi, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x141183a10: sub edx, r9d
    *(bytes<0>*)<sym> = t540;

    // 0x141183a13: sub edx, r14d
    *(bytes<0>*)<sym> = t541;

    // 0x141183a16: and ebx, edx
    *(bytes<0>*)<sym> = t542;

    // 0x141183a2d: and edx, 0x1b1
    *(bytes<0>*)<sym> = t543;

    // 0x141183a35: cmp esi, eax
    *(bytes<0>*)<sym> = t544;

    // 0x141183a3c: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t545;

    // 0x141183a45: and eax, r8d
    *(bytes<0>*)<sym> = t546;

    // 0x141183a48: or eax, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x141183a4c: cmp ebx, esi
    *(bytes<0>*)<sym> = t548;

    // 0x141183a59: mov qword ptr [rsi], rbx
    *(uint8_t*)0x7fff001fee47 = t549;
    *(uint8_t*)0x7fff001fee46 = t550;
    *(uint8_t*)0x7fff001fee45 = t551;
    *(uint8_t*)0x7fff001fee44 = t552;
    *(uint8_t*)0x7fff001fee43 = t553;
    *(uint8_t*)0x7fff001fee42 = t554;
    *(uint8_t*)0x7fff001fee41 = t555;
    *(uint64_t*)0x7fff001fee40 = v7204;

    // 0x141183a63: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t556;
    *(uint8_t*)0x7fff001fee4e = t557;
    *(uint8_t*)0x7fff001fee4d = t558;
    *(uint8_t*)0x7fff001fee4c = t559;
    *(uint8_t*)0x7fff001fee4b = t560;
    *(uint8_t*)0x7fff001fee4a = t561;
    *(uint8_t*)0x7fff001fee49 = t562;
    *(uint64_t*)0x7fff001fee48 = v7217;

    // 0x141183a6b: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t563;
    *(uint8_t*)0x7fff001fee76 = t564;
    *(uint8_t*)0x7fff001fee75 = t565;
    *(uint8_t*)0x7fff001fee74 = t566;
    *(uint8_t*)0x7fff001fee73 = t567;
    *(uint8_t*)0x7fff001fee72 = t568;
    *(uint8_t*)0x7fff001fee71 = t569;
    *(uint64_t*)0x7fff001fee70 = v7230;

    // 0x141183a73: mov qword ptr [rsi + 0x48], rdi
    *(uint64_t*)0x7fff001fee88 = v7243;

    // 0x141183a7b: mov qword ptr [rsi + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t570;
    *(uint8_t*)0x7fff001fee96 = t571;
    *(uint8_t*)0x7fff001fee95 = t572;
    *(uint8_t*)0x7fff001fee94 = t573;
    *(uint8_t*)0x7fff001fee93 = t574;
    *(uint8_t*)0x7fff001fee92 = t575;
    *(uint8_t*)0x7fff001fee91 = t576;
    *(uint64_t*)0x7fff001fee90 = v7256;

    // 0x141183a83: mov qword ptr [rsi + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t577;
    *(uint8_t*)0x7fff001feece = t578;
    *(uint8_t*)0x7fff001feecd = t579;
    *(uint8_t*)0x7fff001feecc = t580;
    *(uint8_t*)0x7fff001feecb = t581;
    *(uint8_t*)0x7fff001feeca = t582;
    *(uint8_t*)0x7fff001feec9 = t583;
    *(uint64_t*)0x7fff001feec8 = v7269;

    // 0x141183a8e: mov qword ptr [rsi + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7282;

    // 0x141183a95: mov qword ptr [rsi + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t584;
    *(uint8_t*)0x7fff001fef2e = t585;
    *(uint8_t*)0x7fff001fef2d = t586;
    *(uint8_t*)0x7fff001fef2c = t587;
    *(uint8_t*)0x7fff001fef2b = t588;
    *(uint8_t*)0x7fff001fef2a = t589;
    *(uint8_t*)0x7fff001fef29 = t590;
    *(uint64_t*)0x7fff001fef28 = v6754;

    // 0x141183a9c: mov qword ptr [rsi + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6682;

    // 0x141183aa7: mov qword ptr [rsi + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t591;
    *(uint8_t*)0x7fff001fef3e = t592;
    *(uint8_t*)0x7fff001fef3d = t593;
    *(uint8_t*)0x7fff001fef3c = t594;
    *(uint8_t*)0x7fff001fef3b = t595;
    *(uint8_t*)0x7fff001fef3a = t596;
    *(uint8_t*)0x7fff001fef39 = t597;
    *(uint64_t*)0x7fff001fef38 = v7317;

    // 0x141183ab2: mov qword ptr [rsi + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t598;
    *(uint8_t*)0x7fff001fef46 = t599;
    *(uint8_t*)0x7fff001fef45 = t600;
    *(uint8_t*)0x7fff001fef44 = t601;
    *(uint8_t*)0x7fff001fef43 = t602;
    *(uint8_t*)0x7fff001fef42 = t603;
    *(uint8_t*)0x7fff001fef41 = t604;
    *(uint64_t*)0x7fff001fef40 = v7330;

    // 0x141183ac0: mov qword ptr [rsi + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t605;
    *(uint8_t*)0x7fff001fef66 = t606;
    *(uint8_t*)0x7fff001fef65 = t607;
    *(uint8_t*)0x7fff001fef64 = t608;
    *(uint8_t*)0x7fff001fef63 = t609;
    *(uint8_t*)0x7fff001fef62 = t610;
    *(uint8_t*)0x7fff001fef61 = t611;
    *(uint64_t*)0x7fff001fef60 = v7343;

    // 0x141183ace: mov qword ptr [rsi + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t612;
    *(uint8_t*)0x7fff001fef96 = t613;
    *(uint8_t*)0x7fff001fef95 = t614;
    *(uint8_t*)0x7fff001fef94 = t615;
    *(uint8_t*)0x7fff001fef93 = t616;
    *(uint8_t*)0x7fff001fef92 = t617;
    *(uint8_t*)0x7fff001fef91 = t618;
    *(uint64_t*)0x7fff001fef90 = v7356;

    // 0x141183ad9: mov qword ptr [rsi + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t619;
    *(uint8_t*)0x7fff001fef9e = t620;
    *(uint8_t*)0x7fff001fef9d = t621;
    *(uint8_t*)0x7fff001fef9c = t622;
    *(uint8_t*)0x7fff001fef9b = t623;
    *(uint8_t*)0x7fff001fef9a = t624;
    *(uint8_t*)0x7fff001fef99 = t625;
    *(uint64_t*)0x7fff001fef98 = v7369;

    // 0x141183ae8: add r9d, r14d
    *(bytes<0>*)<sym> = t626;

    // 0x141183aef: and esi, r14d
    *(bytes<0>*)<sym> = t627;

    // 0x141183af2: or esi, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x141183af4: add esi, edx
    *(bytes<0>*)<sym> = t629;

    // 0x141183af6: add eax, r12d
    *(bytes<0>*)<sym> = t630;

    // 0x141183af9: sub eax, esi
    *(bytes<0>*)<sym> = t631;

    // 0x141183b08: add eax, 0xd8
    *(bytes<0>*)<sym> = t632;

    // 0x141183b55: and r15d, 0x32f7d5
    *(bytes<0>*)<sym> = t633;

    // 0x141183b5c: cmp rsi, r8
    *(bytes<0>*)<sym> = t634;

    // 0x141183b5f: adc edx, 0
    *(bytes<0>*)<sym> = t635;

    // 0x141183b65: cmp rsi, rax
    *(bytes<0>*)<sym> = t636;

    // 0x141183b68: sbb edx, r15d
    *(bytes<0>*)<sym> = t637;

    // 0x141183b6b: add edx, 0x597bea
    *(bytes<0>*)<sym> = t638;

    // 0x141183b9e: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t639;
    *(uint8_t*)0x7fff001fefb6 = t640;
    *(uint8_t*)0x7fff001fefb5 = t641;
    *(uint8_t*)0x7fff001fefb4 = t642;
    *(uint8_t*)0x7fff001fefb3 = t643;
    *(uint8_t*)0x7fff001fefb2 = t644;
    *(uint8_t*)0x7fff001fefb1 = t645;
    *(uint64_t*)0x7fff001fefb0 = v7666;

    // 0x141183bee: mov qword ptr [r10 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7733;

    // 0x141183c55: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t646;
    *(uint8_t*)0x7fff001fefe6 = t647;
    *(uint8_t*)0x7fff001fefe5 = t648;
    *(uint8_t*)0x7fff001fefe4 = t649;
    *(uint8_t*)0x7fff001fefe3 = t650;
    *(uint8_t*)0x7fff001fefe2 = t651;
    *(uint8_t*)0x7fff001fefe1 = t652;
    *(uint64_t*)0x7fff001fefe0 = v7845;

    // 0x141183c8c: mov qword ptr [r10 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7898;

    // 0x14039d4ff: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x14039d504;

    // 0x14039d50c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x14039d510;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t653;
    *(uint8_t*)0x7fff001feff6 = t654;
    *(uint8_t*)0x7fff001feff5 = t655;
    *(uint8_t*)0x7fff001feff4 = t656;
    *(uint8_t*)0x7fff001feff3 = t657;
    *(uint8_t*)0x7fff001feff2 = t658;
    *(uint8_t*)0x7fff001feff1 = t659;
    *(uint64_t*)0x7fff001feff0 = v8127;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t660;
    *(uint8_t*)0x7fff001fefee = t661;
    *(uint8_t*)0x7fff001fefed = t662;
    *(uint8_t*)0x7fff001fefec = t663;
    *(uint8_t*)0x7fff001fefeb = t664;
    *(uint8_t*)0x7fff001fefea = t665;
    *(uint8_t*)0x7fff001fefe9 = t666;
    *(uint64_t*)0x7fff001fefe8 = v8103;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t667;
    *(uint8_t*)0x7fff001fefe6 = t668;
    *(uint8_t*)0x7fff001fefe5 = t669;
    *(uint8_t*)0x7fff001fefe4 = t670;
    *(uint8_t*)0x7fff001fefe3 = t671;
    *(uint8_t*)0x7fff001fefe2 = t672;
    *(uint8_t*)0x7fff001fefe1 = t673;
    *(uint64_t*)0x7fff001fefe0 = v8125;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8101;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t674;
    *(uint8_t*)0x7fff001fefd6 = t675;
    *(uint8_t*)0x7fff001fefd5 = t676;
    *(uint8_t*)0x7fff001fefd4 = t677;
    *(uint8_t*)0x7fff001fefd3 = t678;
    *(uint8_t*)0x7fff001fefd2 = t679;
    *(uint8_t*)0x7fff001fefd1 = t680;
    *(uint64_t*)0x7fff001fefd0 = v8111;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t681;
    *(uint8_t*)0x7fff001fefce = t682;
    *(uint8_t*)0x7fff001fefcd = t683;
    *(uint8_t*)0x7fff001fefcc = t684;
    *(uint8_t*)0x7fff001fefcb = t685;
    *(uint8_t*)0x7fff001fefca = t686;
    *(uint8_t*)0x7fff001fefc9 = t687;
    *(uint64_t*)0x7fff001fefc8 = v8143;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t688;
    *(uint8_t*)0x7fff001fefc6 = t689;
    *(uint8_t*)0x7fff001fefc5 = t690;
    *(uint8_t*)0x7fff001fefc4 = t691;
    *(uint8_t*)0x7fff001fefc3 = t692;
    *(uint8_t*)0x7fff001fefc2 = t693;
    *(uint8_t*)0x7fff001fefc1 = t694;
    *(uint64_t*)0x7fff001fefc0 = v8141;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t695;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t696;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t697;
    *(uint8_t*)0x7fff001fee96 = t698;
    *(uint8_t*)0x7fff001fee95 = t699;
    *(uint8_t*)0x7fff001fee94 = t700;
    *(uint8_t*)0x7fff001fee93 = t701;
    *(uint8_t*)0x7fff001fee92 = t702;
    *(uint8_t*)0x7fff001fee91 = t703;
    *(uint64_t*)0x7fff001fee90 = v8360;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v8462;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t704;
    *(uint8_t*)0x7fff001fee7e = t705;
    *(uint8_t*)0x7fff001fee7d = t706;
    *(uint8_t*)0x7fff001fee7c = t707;
    *(uint8_t*)0x7fff001fee7b = t708;
    *(uint8_t*)0x7fff001fee7a = t709;
    *(uint8_t*)0x7fff001fee79 = t710;
    *(uint64_t*)0x7fff001fee78 = v8421;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8464;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v8437;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v8458;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t711;
    *(uint8_t*)0x7fff001fee26 = t712;
    *(uint8_t*)0x7fff001fee25 = t713;
    *(uint8_t*)0x7fff001fee24 = t714;
    *(uint8_t*)0x7fff001fee23 = t715;
    *(uint8_t*)0x7fff001fee22 = t716;
    *(uint8_t*)0x7fff001fee21 = t717;
    *(uint64_t*)0x7fff001fee20 = v8358;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
