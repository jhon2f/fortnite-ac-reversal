# Devirtualized pseudocode — chain bdll_1803a6d3f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a6d3f` |
| seed | `0x357df4b3d47e3503` |
| insns_emulated | `1062` |
| expected_insns | `968` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 929 |
| raw mem_writes | 1307 |
| stmts after lifting | 2236 |
| constant-only writes before fold | 1106 |
| constant-only writes after fold  | 1106 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 579 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2807)
    t2 = (v3578 ^ v3576)
    t3 = (v3580 * v3576)
    t4 = (v3591 >> 0x3c)
    t5 = (v3600 >> 0x20)
    t6 = (v3602 >> (zext<64>(extract<7:0>(v3593)) & 0x3f))
    t7 = (v3618 ^ v3616)
    t8 = (v3620 * v3616)
    t9 = (v3631 >> 0x3c)
   t10 = (v3640 >> 0x20)
   t11 = (v3642 >> (zext<64>(extract<7:0>(v3633)) & 0x3f))
   t12 = (v3609 ^ v3587)
   t13 = (v3656 * v3576)
   t14 = (v3649 ^ v3627)
   t15 = (v3667 * v3616)
   t16 = (v3674 ^ v3663)
   t17 = (v3685 ^ v3678)
   t18 = (v3722 ^ v3709)
   t19 = (v3724 * v3709)
   t20 = (v3735 >> 0x3c)
   t21 = (v3744 >> 0x20)
   t22 = (v3746 >> (zext<64>(extract<7:0>(v3737)) & 0x3f))
   t23 = (v3753 ^ v3731)
   t24 = (v3760 * v3709)
   t25 = (v3767 ^ v3663)
   t26 = (v3778 ^ v3771)
   t27 = concat(0x0, ((v3792 == 1) ? 0x1 : 0x0))
   t28 = (v3574 ^ v3814)
   t29 = (v3816 * v3814)
   t30 = (v3827 >> 0x3c)
   t31 = (v3836 >> 0x20)
   t32 = (v3838 >> (zext<64>(extract<7:0>(v3829)) & 0x3f))
   t33 = (v3845 ^ v3823)
   t34 = (v3852 * v3814)
   t35 = (v3859 ^ v3663)
   t36 = (v3870 ^ v3863)
   t37 = concat(0x0, ((v3884 == 1) ? 0x1 : 0x0))
   t38 = (v3914 ^ v3910)
   t39 = (v3916 * v3910)
   t40 = (v3927 >> 0x3c)
   t41 = (v3936 >> 0x20)
   t42 = (v3938 >> (zext<64>(extract<7:0>(v3929)) & 0x3f))
   t43 = (v3954 ^ v3952)
   t44 = (v3956 * v3952)
   t45 = (v3967 >> 0x3c)
   t46 = (v3976 >> 0x20)
   t47 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
   t48 = (v3945 ^ v3923)
   t49 = (v3992 * v3910)
   t50 = (v3985 ^ v3963)
   t51 = (v4003 * v3952)
   t52 = (v3999 ^ v4010)
   t53 = concat(extract<63:8>(v4010), ((v4031 == 1) ? 0x1 : 0x0))
   t54 = (v4041 ^ v4039)
   t55 = (v4043 * v4039)
   t56 = (v4054 >> 0x3c)
   t57 = (v4063 >> 0x20)
   t58 = (v4065 >> (zext<64>(extract<7:0>(v4056)) & 0x3f))
   t59 = (v4072 ^ v4050)
   t60 = (v4079 * v4039)
   t61 = (v4086 ^ v4021)
   t62 = concat(extract<63:8>(v4021), ((v4118 == 1) ? 0x1 : 0x0))
   t63 = (v4128 ^ v4126)
   t64 = (v4130 * v4126)
   t65 = (v4141 >> 0x3c)
   t66 = (v4150 >> 0x20)
   t67 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t68 = (v4159 ^ v4137)
   t69 = (v4166 * v4126)
   t70 = (v4173 ^ v4097)
   t71 = concat(extract<63:8>(v4177), ((v4192 == 1) ? 0x1 : 0x0))
   t72 = concat(extract<63:8>(v4137), 0x1)
   t73 = zext<?>(v4202)
   t74 = concat(extract<63:8>(v4203), 0x1)
   t75 = zext<?>(v4239)
   t76 = concat(extract<63:8>(v4240), (((v4118 == 1) ? 0x1 : 0x0) & ((v4192 == 1) ? 0x1 : 0x0)))
   t77 = concat(extract<63:8>(v4240), ((((v4118 == 1) ? 0x1 : 0x0) & ((v4192 == 1) ? 0x1 : 0x0)) & ((v4031 == 1) ? 0x1 : 0x0)))
   t78 = zext<?>(v4257)
   t79 = zext<?>(v4260)
   t80 = zext<?>(v4268)
   t81 = concat(0x0, ((v3692 == 1) ? 0x1 : 0x0))
   t82 = concat(0x0, (((v3692 == 1) ? 0x1 : 0x0) & ((v3884 == 1) ? 0x1 : 0x0)))
   t83 = concat(0x0, ((((v3692 == 1) ? 0x1 : 0x0) & ((v3884 == 1) ? 0x1 : 0x0)) & 0x1))
   t84 = zext<?>(v4313)
   t85 = zext<?>(v4316)
   t86 = zext<?>(v4331)
   t87 = (v4341 * v4339)
   t88 = extract<127:64>((zext<?>(v4341) * 0x37b12f3a629bced4))
   t89 = (v4352 * v4332)
   t90 = (v4350 + v4354)
   t91 = (v4366 * v4332)
   t92 = (v4374 * v4372)
   t93 = extract<127:64>((zext<?>(v4374) * 0xeaa3a5c410de984))
   t94 = (v4377 + v4368)
   t95 = (v4376 + v4389)
   t96 = ((v4410 + v4381) + zext<?>(v4393))
   t97 = (v4431 + v4348)
   t98 = ((v4452 + v4358) + zext<?>(v4435))
   t99 = (v4507 >> 0x26)
  t100 = (0x8 + v3912)
  t101 = (v4516 & v4518)
  t102 = zext<?>(v4535)
  t103 = (v4536 << 0x26)
  t104 = (v4520 - v4551)
  t105 = (v4553 + v4544)
  t106 = zext<?>(v4747)
  t107 = zext<?>(v5308)
  t108 = concat(extract<63:8>(v5309), (((v3792 == 1) ? 0x1 : 0x0) & ((v3692 == 1) ? 0x1 : 0x0)))
  t109 = concat(extract<63:8>(v5309), ((((v3792 == 1) ? 0x1 : 0x0) & ((v3692 == 1) ? 0x1 : 0x0)) & 0x1))
  t110 = zext<?>(v5328)
  t111 = zext<?>(v5333)
  t112 = (v5343 ^ v5341)
  t113 = (v5345 * v5341)
  t114 = (v5356 >> 0x3c)
  t115 = (v5365 >> 0x20)
  t116 = (v5367 >> (zext<64>(extract<7:0>(v5358)) & 0x3f))
  t117 = (v5374 ^ v5352)
  t118 = (v5381 * v5341)
  t119 = (v5388 ^ v3663)
  t120 = (v5399 - v5300)
  t121 = (v5437 - v5433)
  t122 = (v5457 ^ v5453)
  t123 = (v5459 * v5453)
  t124 = (v5470 >> 0x3c)
  t125 = (v5479 >> 0x20)
  t126 = (v5481 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
  t127 = (v5495 + v5445)
  t128 = (v5488 ^ v5466)
  t129 = (v5505 * v5453)
  t130 = (v5512 ^ v4021)
  t131 = (v5497 * v5334)
  t132 = (v5433 + v5534)
  t133 = (v5549 + v5300)
  t134 = (v5559 - v5300)
  t135 = (v5561 - v5433)
  t136 = (v5569 - v5534)
  t137 = concat(0xb467127717644a, ((v4118 == 1) ? 0x1 : 0x0))
  t138 = concat(0xb467127717644a, (((v4118 == 1) ? 0x1 : 0x0) & ((v4031 == 1) ? 0x1 : 0x0)))
  t139 = concat(0xb467127717644a, ((((v4118 == 1) ? 0x1 : 0x0) & ((v4031 == 1) ? 0x1 : 0x0)) & ((v4192 == 1) ? 0x1 : 0x0)))
  t140 = zext<?>(v5602)
  t141 = zext<?>(v5607)
  t142 = (v5622 - v5551)
  t143 = (v5577 - v5634)
  t144 = (v5648 + v5640)
  t145 = (v5551 + v4617)
  t146 = (v5658 + v5634)
  t147 = (v5674 + v5666)
  t148 = (v5650 * v5608)
  t149 = (v5676 + v5684)
  t150 = (v5709 - v5711)
  t151 = (v5431 | v5334)
  t152 = (v5713 * v5721)
  t153 = (v5732 - v5711)
  t154 = (v5734 - v5728)
  t155 = (v5750 + v5728)
  t156 = (v5711 + v5754)
  t157 = -(v5754)
  t158 = (v5770 * v5608)
  t159 = (v5780 + v5762)
  t160 = -(v5805)
  t161 = (v5815 | v5638)
  t162 = (v5807 * v5830)
  t163 = (v5859 + v5805)
  t164 = (v5882 - v5886)
  t165 = (v5886 + v5916)
  t166 = (v5922 - v5931)
  t167 = (v5947 + v5939)
  t168 = (v5949 * v5721)
  t169 = -(v5931)
  t170 = (v5961 - v5957)
  t171 = (v5916 + v5957)
  t172 = (v5957 + v5931)
  t173 = (v5977 + v5993)
  t174 = (v5985 + v5993)
  t175 = -(v5997)
  t176 = (v6013 * v5817)
  t177 = (v6005 + v6021)
  t178 = -(v6143)
  t179 = (v6170 - v5884)
  t180 = (v6172 + v6163)
  t181 = (v6188 + v6180)
  t182 = (v6190 * v5721)
  t183 = (v6211 + v5884)
  t184 = (v6153 * v6252)
  t185 = (v6254 + v6143)
  t186 = (v6352 - v6215)
  t187 = (v6408 + v6401)
  t188 = (v6416 * v6252)
  t189 = (v6424 + v6215)
  t190 = (v6438 | v6198)
  t191 = (v6454 | v6445)
  t192 = (v6468 * v6461)
  t193 = (v6474 + v6470)
  t194 = (v6476 * v4578)
  t195 = (v6499 - v6492)
  t196 = (v6509 + v6501)
  t197 = (v6519 | v3787)
  t198 = concat(extract<63:8>(v6470), 0x0)
  t199 = (v6521 | v3687)
  t200 = concat(extract<63:8>(v6428), ((v6546 == 0) ? 0x1 : 0x0))
  t201 = concat(extract<63:8>(v6428), (((v6546 == 0) ? 0x1 : 0x0) & 0xd2))
  t202 = zext<?>(v6648)
  t203 = (v6649 | v6651)
  t204 = (v6653 * v6511)
  t205 = (v6666 + v6660)
  t206 = (v6724 * v6714)
  t207 = (v6735 - v6731)
  t208 = (v6731 + v6695)
  t209 = (v6759 + v6751)
  t210 = (v6743 * v6651)
  t211 = (v6761 + v6769)
  t212 = concat(extract<63:8>(v6775), 0x0)
  t213 = concat(extract<63:8>(v6775), 0xd2)
  t214 = (v6826 * v6798)
  t215 = zext<?>(v6947)
  t216 = (v6948 ^ v6920)
  t217 = -(v6952)
  t218 = zext<?>(v7067)
  t219 = (v7068 ^ v7015)
  t220 = (v7072 - v6996)
  t221 = (v7079 * v7087)
  t222 = (v7025 - v6996)
  t223 = (v6996 + v7089)
  t224 = (v7093 - v7089)
  t225 = (v7117 + v7109)
  t226 = (v7119 * v6773)
  t227 = (v7127 + v7101)
  t228 = (v7229 - v7223)
  t229 = (v7237 * v7087)
  t230 = (v7245 + v7223)
  t231 = -(v7249)
  t232 = (v7265 * v6773)
  t233 = (v7273 + v7257)
  t234 = (v7358 * v7087)
  t235 = (v7368 - v7376)
  t236 = (v7390 + v7388)
  t237 = (v7410 + v7376)
  t238 = (v7426 + v7418)
  t239 = (v7392 * v6824)
  t240 = (v7428 + v7436)
  t241 = (v7459 + v5392)
  t242 = (v7461 * v5334)
  t243 = (v7487 + v7469)
  t244 = (v7572 * v7087)
  t245 = (v7562 - v7580)
  t246 = (v7592 + v7584)
  t247 = (v7584 - v7602)
  t248 = (v7614 + v7606)
  t249 = (v7616 * v6824)
  t250 = (v7644 + v7580)
  t251 = (v7652 + v7602)
  t252 = (v7660 + v7624)
  t253 = (v7676 + v7668)
  t254 = (v7678 + v5688)
  t255 = (v7840 * v7838)
  t256 = (v7846 >> 0x20)
  t257 = (v7855 >> 0x3c)
  t258 = (v7848 >> (zext<64>(extract<7:0>(v7857)) & 0x3f))
  t259 = (v7864 ^ v7842)
  t260 = (v7871 * v7838)
  t261 = (v7878 ^ v7726)
  t262 = (v7889 * v7882)
  t263 = (v7895 ^ v7891)
  t264 = (v7904 * v7882)
  t265 = (v7910 ^ v7906)
  t266 = (v7919 * v7882)
  t267 = (v7925 ^ v7921)
  t268 = (v7944 * v7836)
  t269 = extract<127:64>((zext<?>(v7944) * zext<?>(v7836)))
  t270 = extract<63:0>(bvudiv(concat(v7947, v7946), zext<?>(v7834)))
  t271 = extract<63:0>(bvurem(concat(v7947, v7946), zext<?>(v7834)))
  t272 = extract<63:56>(v2059)
  t273 = extract<55:48>(v2059)
  t274 = extract<47:40>(v2059)
  t275 = extract<39:32>(v2059)
  t276 = extract<31:24>(v2059)
  t277 = extract<23:16>(v2059)
  t278 = extract<15:8>(v2059)
  t279 = extract<63:56>(v2050)
  t280 = extract<55:48>(v2050)
  t281 = extract<47:40>(v2050)
  t282 = extract<39:32>(v2050)
  t283 = extract<31:24>(v2050)
  t284 = extract<23:16>(v2050)
  t285 = extract<15:8>(v2050)
  t286 = extract<63:56>(v2056)
  t287 = extract<55:48>(v2056)
  t288 = extract<47:40>(v2056)
  t289 = extract<39:32>(v2056)
  t290 = extract<31:24>(v2056)
  t291 = extract<23:16>(v2056)
  t292 = extract<15:8>(v2056)
  t293 = extract<63:56>(v2048)
  t294 = extract<55:48>(v2048)
  t295 = extract<47:40>(v2048)
  t296 = extract<39:32>(v2048)
  t297 = extract<31:24>(v2048)
  t298 = extract<23:16>(v2048)
  t299 = extract<15:8>(v2048)
  t300 = extract<63:56>(v2049)
  t301 = extract<55:48>(v2049)
  t302 = extract<47:40>(v2049)
  t303 = extract<39:32>(v2049)
  t304 = extract<31:24>(v2049)
  t305 = extract<23:16>(v2049)
  t306 = extract<15:8>(v2049)
  t307 = extract<63:56>(v2055)
  t308 = extract<55:48>(v2055)
  t309 = extract<47:40>(v2055)
  t310 = extract<39:32>(v2055)
  t311 = extract<31:24>(v2055)
  t312 = extract<23:16>(v2055)
  t313 = extract<15:8>(v2055)
  t314 = extract<63:56>(v2054)
  t315 = extract<55:48>(v2054)
  t316 = extract<47:40>(v2054)
  t317 = extract<39:32>(v2054)
  t318 = extract<31:24>(v2054)
  t319 = extract<23:16>(v2054)
  t320 = extract<15:8>(v2054)
  t321 = extract<63:56>(v2051)
  t322 = extract<55:48>(v2051)
  t323 = extract<47:40>(v2051)
  t324 = extract<39:32>(v2051)
  t325 = extract<31:24>(v2051)
  t326 = extract<23:16>(v2051)
  t327 = extract<15:8>(v2051)
  t328 = extract<63:56>(v2247)
  t329 = extract<55:48>(v2247)
  t330 = extract<47:40>(v2247)
  t331 = extract<39:32>(v2247)
  t332 = extract<31:24>(v2247)
  t333 = extract<23:16>(v2247)
  t334 = extract<15:8>(v2247)
  t335 = extract<63:56>(v2058)
  t336 = extract<55:48>(v2058)
  t337 = extract<47:40>(v2058)
  t338 = extract<39:32>(v2058)
  t339 = extract<31:24>(v2058)
  t340 = extract<23:16>(v2058)
  t341 = extract<15:8>(v2058)
  t342 = extract<63:56>(v2053)
  t343 = extract<55:48>(v2053)
  t344 = extract<47:40>(v2053)
  t345 = extract<39:32>(v2053)
  t346 = extract<31:24>(v2053)
  t347 = extract<23:16>(v2053)
  t348 = extract<15:8>(v2053)
  t349 = extract<63:56>(v2057)
  t350 = extract<55:48>(v2057)
  t351 = extract<47:40>(v2057)
  t352 = extract<39:32>(v2057)
  t353 = extract<31:24>(v2057)
  t354 = extract<23:16>(v2057)
  t355 = extract<15:8>(v2057)
  t356 = extract<63:56>(v2792)
  t357 = extract<55:48>(v2792)
  t358 = extract<47:40>(v2792)
  t359 = extract<39:32>(v2792)
  t360 = extract<31:24>(v2792)
  t361 = extract<23:16>(v2792)
  t362 = extract<15:8>(v2792)
  t363 = extract<63:56>(v2907)
  t364 = extract<55:48>(v2907)
  t365 = extract<47:40>(v2907)
  t366 = extract<39:32>(v2907)
  t367 = extract<31:24>(v2907)
  t368 = extract<23:16>(v2907)
  t369 = extract<15:8>(v2907)
  t370 = extract<63:56>(v3687)
  t371 = extract<55:48>(v3687)
  t372 = extract<47:40>(v3687)
  t373 = extract<39:32>(v3687)
  t374 = extract<31:24>(v3687)
  t375 = extract<23:16>(v3687)
  t376 = extract<15:8>(v3687)
  t377 = extract<63:56>(v3574)
  t378 = extract<55:48>(v3574)
  t379 = extract<47:40>(v3574)
  t380 = extract<39:32>(v3574)
  t381 = extract<31:24>(v3574)
  t382 = extract<23:16>(v3574)
  t383 = extract<15:8>(v3574)
  t384 = extract<63:56>(v3787)
  t385 = extract<55:48>(v3787)
  t386 = extract<47:40>(v3787)
  t387 = extract<39:32>(v3787)
  t388 = extract<31:24>(v3787)
  t389 = extract<23:16>(v3787)
  t390 = extract<15:8>(v3787)
  t391 = extract<31:0>(v3805)
  t392 = extract<63:56>(v3879)
  t393 = extract<55:48>(v3879)
  t394 = extract<47:40>(v3879)
  t395 = extract<39:32>(v3879)
  t396 = extract<31:24>(v3879)
  t397 = extract<23:16>(v3879)
  t398 = extract<15:8>(v3879)
  t399 = (v4014 - v4023)
  t400 = ((v4031 == 1) ? 0x1 : 0x0)
  t401 = extract<63:56>(v4021)
  t402 = extract<55:48>(v4021)
  t403 = extract<47:40>(v4021)
  t404 = extract<39:32>(v4021)
  t405 = extract<31:24>(v4021)
  t406 = extract<23:16>(v4021)
  t407 = extract<15:8>(v4021)
  t408 = (v4090 - v4110)
  t409 = (v4177 - v4184)
  t410 = extract<31:0>(v4200)
  t411 = extract<31:0>(v4120)
  t412 = ((((v4118 == 1) ? 0x1 : 0x0) & ((v4192 == 1) ? 0x1 : 0x0)) & ((v4031 == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v4256)
  t414 = (v4257 & 0x1)
  t415 = (v4260 | 0x1)
  t416 = ((((v3692 == 1) ? 0x1 : 0x0) & ((v3884 == 1) ? 0x1 : 0x0)) & 0x1)
  t417 = zext<?>(v4312)
  t418 = (v4313 & extract<31:0>(v3805))
  t419 = (v4316 | v4268)
  t420 = extract<63:56>(v4391)
  t421 = extract<55:48>(v4391)
  t422 = extract<47:40>(v4391)
  t423 = extract<39:32>(v4391)
  t424 = extract<31:24>(v4391)
  t425 = extract<23:16>(v4391)
  t426 = extract<15:8>(v4391)
  t427 = extract<63:56>(v4412)
  t428 = extract<55:48>(v4412)
  t429 = extract<47:40>(v4412)
  t430 = extract<39:32>(v4412)
  t431 = extract<31:24>(v4412)
  t432 = extract<23:16>(v4412)
  t433 = extract<15:8>(v4412)
  t434 = extract<63:56>(v4433)
  t435 = extract<55:48>(v4433)
  t436 = extract<47:40>(v4433)
  t437 = extract<39:32>(v4433)
  t438 = extract<31:24>(v4433)
  t439 = extract<23:16>(v4433)
  t440 = extract<15:8>(v4433)
  t441 = extract<63:56>(v4454)
  t442 = extract<55:48>(v4454)
  t443 = extract<47:40>(v4454)
  t444 = extract<39:32>(v4454)
  t445 = extract<31:24>(v4454)
  t446 = extract<23:16>(v4454)
  t447 = extract<15:8>(v4454)
  t448 = (v4520 - 0x8)
  t449 = (extract<31:0>(v4509) + zext<?>(v4529))
  t450 = extract<63:56>(v4630)
  t451 = extract<55:48>(v4630)
  t452 = extract<47:40>(v4630)
  t453 = extract<39:32>(v4630)
  t454 = extract<31:24>(v4630)
  t455 = extract<23:16>(v4630)
  t456 = extract<15:8>(v4630)
  t457 = extract<63:56>(v4643)
  t458 = extract<55:48>(v4643)
  t459 = extract<47:40>(v4643)
  t460 = extract<39:32>(v4643)
  t461 = extract<31:24>(v4643)
  t462 = extract<23:16>(v4643)
  t463 = extract<15:8>(v4643)
  t464 = extract<63:56>(v4669)
  t465 = extract<55:48>(v4669)
  t466 = extract<47:40>(v4669)
  t467 = extract<39:32>(v4669)
  t468 = extract<31:24>(v4669)
  t469 = extract<23:16>(v4669)
  t470 = extract<15:8>(v4669)
  t471 = extract<63:56>(v4682)
  t472 = extract<55:48>(v4682)
  t473 = extract<47:40>(v4682)
  t474 = extract<39:32>(v4682)
  t475 = extract<31:24>(v4682)
  t476 = extract<23:16>(v4682)
  t477 = extract<15:8>(v4682)
  t478 = extract<63:56>(v4695)
  t479 = extract<55:48>(v4695)
  t480 = extract<47:40>(v4695)
  t481 = extract<39:32>(v4695)
  t482 = extract<31:24>(v4695)
  t483 = extract<23:16>(v4695)
  t484 = extract<15:8>(v4695)
  t485 = extract<63:56>(v4708)
  t486 = extract<55:48>(v4708)
  t487 = extract<47:40>(v4708)
  t488 = extract<39:32>(v4708)
  t489 = extract<31:24>(v4708)
  t490 = extract<23:16>(v4708)
  t491 = extract<15:8>(v4708)
  t492 = extract<63:56>(v4721)
  t493 = extract<55:48>(v4721)
  t494 = extract<47:40>(v4721)
  t495 = extract<39:32>(v4721)
  t496 = extract<31:24>(v4721)
  t497 = extract<23:16>(v4721)
  t498 = extract<15:8>(v4721)
  t499 = extract<31:0>(v2057)
  t500 = extract<7:0>(v2057)
  t501 = ((((v3792 == 1) ? 0x1 : 0x0) & ((v3692 == 1) ? 0x1 : 0x0)) & 0x1)
  t502 = zext<?>(v5327)
  t503 = (extract<31:0>(v5331) & v5328)
  t504 = extract<63:56>(v5392)
  t505 = extract<55:48>(v5392)
  t506 = extract<47:40>(v5392)
  t507 = extract<39:32>(v5392)
  t508 = extract<31:24>(v5392)
  t509 = extract<23:16>(v5392)
  t510 = extract<15:8>(v5392)
  t511 = extract<63:56>(v5516)
  t512 = extract<55:48>(v5516)
  t513 = extract<47:40>(v5516)
  t514 = extract<39:32>(v5516)
  t515 = extract<31:24>(v5516)
  t516 = extract<23:16>(v5516)
  t517 = extract<15:8>(v5516)
  t518 = extract<63:56>(v5334)
  t519 = extract<55:48>(v5334)
  t520 = extract<47:40>(v5334)
  t521 = extract<39:32>(v5334)
  t522 = extract<31:24>(v5333)
  t523 = extract<23:16>(v5333)
  t524 = extract<15:8>(v5333)
  t525 = ((((v4118 == 1) ? 0x1 : 0x0) & ((v4031 == 1) ? 0x1 : 0x0)) & ((v4192 == 1) ? 0x1 : 0x0))
  t526 = zext<?>(v5601)
  t527 = (v5602 & 0x1)
  t528 = extract<63:56>(v5688)
  t529 = extract<55:48>(v5688)
  t530 = extract<47:40>(v5688)
  t531 = extract<39:32>(v5688)
  t532 = extract<31:24>(v5688)
  t533 = extract<23:16>(v5688)
  t534 = extract<15:8>(v5688)
  t535 = extract<63:56>(v5784)
  t536 = extract<55:48>(v5784)
  t537 = extract<47:40>(v5784)
  t538 = extract<39:32>(v5784)
  t539 = extract<31:24>(v5784)
  t540 = extract<23:16>(v5784)
  t541 = extract<15:8>(v5784)
  t542 = extract<63:56>(v5778)
  t543 = extract<55:48>(v5778)
  t544 = extract<47:40>(v5778)
  t545 = extract<39:32>(v5778)
  t546 = extract<31:24>(v5607)
  t547 = extract<23:16>(v5607)
  t548 = extract<15:8>(v5607)
  t549 = extract<63:56>(v5830)
  t550 = extract<55:48>(v5830)
  t551 = extract<47:40>(v5830)
  t552 = extract<39:32>(v5830)
  t553 = extract<31:24>(v5830)
  t554 = extract<23:16>(v5830)
  t555 = extract<15:8>(v5830)
  t556 = extract<63:56>(v5863)
  t557 = extract<55:48>(v5863)
  t558 = extract<47:40>(v5863)
  t559 = extract<39:32>(v5863)
  t560 = extract<31:24>(v5863)
  t561 = extract<23:16>(v5863)
  t562 = extract<15:8>(v5863)
  t563 = extract<63:56>(v5721)
  t564 = extract<55:48>(v5721)
  t565 = extract<47:40>(v5721)
  t566 = extract<39:32>(v5721)
  t567 = extract<31:24>(v5721)
  t568 = extract<23:16>(v5721)
  t569 = extract<15:8>(v5721)
  t570 = extract<63:56>(v6548)
  t571 = extract<55:48>(v6548)
  t572 = extract<47:40>(v6548)
  t573 = extract<39:32>(v6548)
  t574 = extract<31:24>(v6548)
  t575 = extract<23:16>(v6548)
  t576 = extract<15:8>(v6548)
  t577 = extract<63:56>(v6561)
  t578 = extract<55:48>(v6561)
  t579 = extract<47:40>(v6561)
  t580 = extract<39:32>(v6561)
  t581 = extract<31:24>(v6561)
  t582 = extract<23:16>(v6561)
  t583 = extract<15:8>(v6561)
  t584 = extract<63:56>(v6574)
  t585 = extract<55:48>(v6574)
  t586 = extract<47:40>(v6574)
  t587 = extract<39:32>(v6574)
  t588 = extract<31:24>(v6574)
  t589 = extract<23:16>(v6574)
  t590 = extract<15:8>(v6574)
  t591 = extract<63:56>(v6025)
  t592 = extract<55:48>(v6025)
  t593 = extract<47:40>(v6025)
  t594 = extract<39:32>(v6025)
  t595 = extract<31:24>(v6025)
  t596 = extract<23:16>(v6025)
  t597 = extract<15:8>(v6025)
  t598 = extract<63:56>(v6258)
  t599 = extract<55:48>(v6258)
  t600 = extract<47:40>(v6258)
  t601 = extract<39:32>(v6258)
  t602 = extract<31:24>(v6258)
  t603 = extract<23:16>(v6258)
  t604 = extract<15:8>(v6258)
  t605 = extract<63:56>(v6428)
  t606 = extract<55:48>(v6428)
  t607 = extract<47:40>(v6428)
  t608 = extract<39:32>(v6428)
  t609 = extract<31:24>(v6428)
  t610 = extract<23:16>(v6428)
  t611 = extract<15:8>(v6428)
  t612 = extract<63:56>(v6484)
  t613 = extract<55:48>(v6484)
  t614 = extract<47:40>(v6484)
  t615 = extract<39:32>(v6484)
  t616 = extract<31:24>(v6484)
  t617 = extract<23:16>(v6484)
  t618 = extract<15:8>(v6484)
  t619 = (((v6546 == 0) ? 0x1 : 0x0) & 0xd2)
  t620 = zext<?>(v6647)
  t621 = extract<63:56>(v6674)
  t622 = extract<55:48>(v6674)
  t623 = extract<47:40>(v6674)
  t624 = extract<39:32>(v6674)
  t625 = extract<31:24>(v6674)
  t626 = extract<23:16>(v6674)
  t627 = extract<15:8>(v6674)
  t628 = extract<63:56>(v6775)
  t629 = extract<55:48>(v6775)
  t630 = extract<47:40>(v6775)
  t631 = extract<39:32>(v6775)
  t632 = extract<31:24>(v6775)
  t633 = extract<23:16>(v6775)
  t634 = extract<15:8>(v6775)
  t635 = extract<63:56>(v6837)
  t636 = extract<55:48>(v6837)
  t637 = extract<47:40>(v6837)
  t638 = extract<39:32>(v6837)
  t639 = extract<31:24>(v6837)
  t640 = extract<23:16>(v6837)
  t641 = extract<15:8>(v6837)
  t642 = (0x5dd3adfb * v4747)
  t643 = (0x1ddd378b * v4747)
  t644 = extract<63:56>(v7131)
  t645 = extract<55:48>(v7131)
  t646 = extract<47:40>(v7131)
  t647 = extract<39:32>(v7131)
  t648 = extract<31:24>(v7131)
  t649 = extract<23:16>(v7131)
  t650 = extract<15:8>(v7131)
  t651 = extract<63:56>(v7277)
  t652 = extract<55:48>(v7277)
  t653 = extract<47:40>(v7277)
  t654 = extract<39:32>(v7277)
  t655 = extract<31:24>(v7277)
  t656 = extract<23:16>(v7277)
  t657 = extract<15:8>(v7277)
  t658 = extract<63:56>(v7440)
  t659 = extract<55:48>(v7440)
  t660 = extract<47:40>(v7440)
  t661 = extract<39:32>(v7440)
  t662 = extract<31:24>(v7440)
  t663 = extract<23:16>(v7440)
  t664 = extract<15:8>(v7440)
  t665 = extract<63:56>(v7495)
  t666 = extract<55:48>(v7495)
  t667 = extract<47:40>(v7495)
  t668 = extract<39:32>(v7495)
  t669 = extract<31:24>(v7495)
  t670 = extract<23:16>(v7495)
  t671 = extract<15:8>(v7495)
  t672 = extract<63:56>(v7762)
  t673 = extract<55:48>(v7762)
  t674 = extract<47:40>(v7762)
  t675 = extract<39:32>(v7762)
  t676 = extract<31:24>(v7762)
  t677 = extract<23:16>(v7762)
  t678 = extract<15:8>(v7762)
  t679 = extract<63:56>(v7720)
  t680 = extract<55:48>(v7720)
  t681 = extract<47:40>(v7720)
  t682 = extract<39:32>(v7720)
  t683 = extract<31:24>(v7720)
  t684 = extract<23:16>(v7720)
  t685 = extract<15:8>(v7720)
  t686 = extract<63:56>(v7754)
  t687 = extract<55:48>(v7754)
  t688 = extract<47:40>(v7754)
  t689 = extract<39:32>(v7754)
  t690 = extract<31:24>(v7754)
  t691 = extract<23:16>(v7754)
  t692 = extract<15:8>(v7754)
  t693 = (v7912 & v7897)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18105ba71: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816c8f1f: mov rbp, rsp
    rbp = v2770;

    // 0x1816c8f29: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1816c8f47: sub rcx, rax
    rcx = t1;

    // 0x1816c8f4a: mov r8, rcx
    r8 = v2809;

    // 0x1816c8f4d: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1816c8f78: mov r9, rdx
    r9 = v2852;

    // 0x1816c8f89: mov rdx, rsi
    rdx = v2805;

    // 0x1816c8f93: mov rcx, rdx
    rcx = v2878;

    // 0x1816c8f9a: mov rdi, rdx
    rdi = v2878;

    // 0x1816c8fa4: imul r8, r9
    r8 = v2817;

    // 0x1816c8fb3: mov r8, rdi
    r8 = v2929;

    // 0x1816c8fc0: mov rdx, rsi
    rdx = v2805;

    // 0x1816c8fc3: mov rdi, rsi
    rdi = v2805;

    // 0x1816c8fcd: mov rcx, rdx
    rcx = v2948;

    // 0x1816c8fd4: mov rsi, rdx
    rsi = v2948;

    // 0x1816c8fe8: mov r9, r8
    r9 = v2933;

    // 0x1816c9002: mov rsi, rdi
    rsi = v2939;

    // 0x1816c9005: mov r8, rdi
    r8 = v2939;

    // 0x1816c9016: mov rcx, rsi
    rcx = v3030;

    // 0x1816c901d: mov rdi, rsi
    rdi = v3030;

    // 0x1816c9054: mov rsi, r8
    rsi = v3010;

    // 0x1816c905e: mov rcx, rsi
    rcx = v3124;

    // 0x1816c9065: mov rdi, rsi
    rdi = v3124;

    // 0x1816c9086: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1816c90b5: mov r9, rcx
    r9 = v3233;

    // 0x1816c90c6: mov rdx, rsi
    rdx = v3181;

    // 0x1816c90c9: xor rdx, rax
    rdx = v3248;

    // 0x1816c90d0: mov rcx, rdx
    rcx = v3259;

    // 0x1816c90d7: mov rdi, rdx
    rdi = v3259;

    // 0x1816c90e8: mov r8, rdi
    r8 = v3295;

    // 0x1816c90f5: mov rdx, rsi
    rdx = v3181;

    // 0x1816c90f8: mov rdi, rsi
    rdi = v3181;

    // 0x1816c90fb: xor rdx, rax
    rdx = v3301;

    // 0x1816c9102: mov rcx, rdx
    rcx = v3314;

    // 0x1816c9109: mov rsi, rdx
    rsi = v3314;

    // 0x1816c911d: mov r11, r8
    r11 = v3299;

    // 0x1816c9137: mov rsi, rdi
    rsi = v3305;

    // 0x1816c913a: mov r8, rdi
    r8 = v3305;

    // 0x1816c9144: xor rsi, rdx
    rsi = v3372;

    // 0x1816c914b: mov rcx, rsi
    rcx = v3396;

    // 0x1816c9152: mov rdi, rsi
    rdi = v3396;

    // 0x1816c9187: mov rsi, r8
    rsi = v3376;

    // 0x1816c918a: xor rsi, rdx
    rsi = v3472;

    // 0x1816c9191: mov rcx, rsi
    rcx = v3483;

    // 0x1816c9198: mov rdi, rsi
    rdi = v3483;

    // 0x1816c91d5: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1816c91e7: mov rsi, rax
    rsi = v3574;

    // 0x1816c91ea: xor rsi, rdx
    rsi = t2;

    // 0x1816c91ed: imul rsi, rdx
    rsi = t3;

    // 0x1816c91f1: mov rcx, rsi
    rcx = v3587;

    // 0x1816c91f4: shr rcx, 0x3c
    rcx = t4;

    // 0x1816c91f8: mov r15, rsi
    r15 = v3587;

    // 0x1816c91fb: shr r15, 0x20
    r15 = t5;

    // 0x1816c91ff: shr r15, cl
    r15 = t6;

    // 0x1816c920c: mov r8, rax
    r8 = v3574;

    // 0x1816c920f: xor r8, rdi
    r8 = t7;

    // 0x1816c9212: imul r8, rdi
    r8 = t8;

    // 0x1816c9216: mov rcx, r8
    rcx = v3627;

    // 0x1816c9219: shr rcx, 0x3c
    rcx = t9;

    // 0x1816c921d: mov r9, r8
    r9 = v3627;

    // 0x1816c9220: shr r9, 0x20
    r9 = t10;

    // 0x1816c9224: shr r9, cl
    r9 = t11;

    // 0x1816c9227: xor r15, rsi
    r15 = t12;

    // 0x1816c922a: imul r15, rdx
    r15 = t13;

    // 0x1816c922e: xor r9, r8
    r9 = t14;

    // 0x1816c9231: imul r9, rdi
    r9 = t15;

    // 0x1816c9235: xor r9, r15
    r9 = t16;

    // 0x1816c9242: xor rcx, r9
    rcx = t17;

    // 0x1816c925e: mov rsi, rax
    rsi = v3574;

    // 0x1816c9261: xor rsi, rdx
    rsi = t18;

    // 0x1816c9264: imul rsi, rdx
    rsi = t19;

    // 0x1816c9268: mov rcx, rsi
    rcx = v3731;

    // 0x1816c926b: shr rcx, 0x3c
    rcx = t20;

    // 0x1816c926f: mov rdi, rsi
    rdi = v3731;

    // 0x1816c9272: shr rdi, 0x20
    rdi = t21;

    // 0x1816c9276: shr rdi, cl
    rdi = t22;

    // 0x1816c9279: xor rdi, rsi
    rdi = t23;

    // 0x1816c927c: imul rdi, rdx
    rdi = t24;

    // 0x1816c9280: xor rdi, r15
    rdi = t25;

    // 0x1816c9290: xor rcx, rdi
    rcx = t26;

    // 0x1816c929a: sete r13b
    r13 = t27;

    // 0x1816c92ac: xor rax, rdx
    rax = t28;

    // 0x1816c92af: imul rax, rdx
    rax = t29;

    // 0x1816c92b3: mov rcx, rax
    rcx = v3823;

    // 0x1816c92b6: shr rcx, 0x3c
    rcx = t30;

    // 0x1816c92ba: mov rdi, rax
    rdi = v3823;

    // 0x1816c92bd: shr rdi, 0x20
    rdi = t31;

    // 0x1816c92c1: shr rdi, cl
    rdi = t32;

    // 0x1816c92c4: xor rdi, rax
    rdi = t33;

    // 0x1816c92c7: imul rdi, rdx
    rdi = t34;

    // 0x1816c92cb: xor rdi, r15
    rdi = t35;

    // 0x1816c92db: xor rdx, rdi
    rdx = t36;

    // 0x1816c92e5: sete r14b
    r14 = t37;

    // 0x1816c92fa: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2792;

    // 0x1816c9301: mov rdi, r11
    rdi = v3912;

    // 0x1816c9304: xor rdi, rsi
    rdi = t38;

    // 0x1816c9307: imul rdi, rsi
    rdi = t39;

    // 0x1816c930b: mov rcx, rdi
    rcx = v3923;

    // 0x1816c930e: shr rcx, 0x3c
    rcx = t40;

    // 0x1816c9312: mov rdx, rdi
    rdx = v3923;

    // 0x1816c9315: shr rdx, 0x20
    rdx = t41;

    // 0x1816c9319: shr rdx, cl
    rdx = t42;

    // 0x1816c9326: mov r9, r11
    r9 = v3912;

    // 0x1816c9329: xor r9, r8
    r9 = t43;

    // 0x1816c932c: imul r9, r8
    r9 = t44;

    // 0x1816c9330: mov rcx, r9
    rcx = v3963;

    // 0x1816c9333: shr rcx, 0x3c
    rcx = t45;

    // 0x1816c9337: mov rax, r9
    rax = v3963;

    // 0x1816c933a: shr rax, 0x20
    rax = t46;

    // 0x1816c933e: shr rax, cl
    rax = t47;

    // 0x1816c9341: xor rdx, rdi
    rdx = t48;

    // 0x1816c9344: imul rdx, rsi
    rdx = t49;

    // 0x1816c9348: xor rax, r9
    rax = t50;

    // 0x1816c934b: imul rax, r8
    rax = t51;

    // 0x1816c934f: xor rdx, rax
    rdx = t52;

    // 0x1816c9352: mov r8, rax
    r8 = v4010;

    // 0x1816c9362: sete al
    rax = t53;

    // 0x1816c9372: mov rsi, r11
    rsi = v3912;

    // 0x1816c9375: xor rsi, rdx
    rsi = t54;

    // 0x1816c9378: imul rsi, rdx
    rsi = t55;

    // 0x1816c937c: mov rcx, rsi
    rcx = v4050;

    // 0x1816c937f: shr rcx, 0x3c
    rcx = t56;

    // 0x1816c9383: mov rdi, rsi
    rdi = v4050;

    // 0x1816c9386: shr rdi, 0x20
    rdi = t57;

    // 0x1816c938a: shr rdi, cl
    rdi = t58;

    // 0x1816c938d: xor rdi, rsi
    rdi = t59;

    // 0x1816c9390: imul rdi, rdx
    rdi = t60;

    // 0x1816c9394: xor rdi, r8
    rdi = t61;

    // 0x1816c9397: mov r9, r8
    r9 = v4021;

    // 0x1816c93ab: sete r8b
    r8 = t62;

    // 0x1816c93bd: mov rsi, r11
    rsi = v3912;

    // 0x1816c93c0: xor rsi, rdx
    rsi = t63;

    // 0x1816c93c3: imul rsi, rdx
    rsi = t64;

    // 0x1816c93c7: mov rcx, rsi
    rcx = v4137;

    // 0x1816c93ca: shr rcx, 0x3c
    rcx = t65;

    // 0x1816c93ce: mov rdi, rsi
    rdi = v4137;

    // 0x1816c93d1: shr rdi, 0x20
    rdi = t66;

    // 0x1816c93d5: shr rdi, cl
    rdi = t67;

    // 0x1816c93d8: xor rdi, rsi
    rdi = t68;

    // 0x1816c93db: imul rdi, rdx
    rdi = t69;

    // 0x1816c93df: xor rdi, r9
    rdi = t70;

    // 0x1816c93ef: sete dil
    rdi = t71;

    // 0x1816c93f7: mov sil, byte ptr [rbp - 0x38]
    rsi = t72;

    // 0x1816c93fb: mov ecx, esi
    rcx = t73;

    // 0x1816c93fd: mov r9, qword ptr [rbp - 0x18]
    r9 = v2852;

    // 0x1816c9401: or cl, r9b
    rcx = t74;

    // 0x1816c9404: or cl, byte ptr [rbp - 0x10]
    rcx = t74;

    // 0x1816c940a: mov r10, qword ptr [rbp - 0x98]
    r10 = v2819;

    // 0x1816c9417: mov edx, r8d
    rdx = t75;

    // 0x1816c941a: and dl, dil
    rdx = t76;

    // 0x1816c941d: and dl, al
    rdx = t77;

    // 0x1816c941f: movzx edx, dl
    rdx = t78;

    // 0x1816c9422: and edx, r9d
    rdx = t79;

    // 0x1816c9425: or edx, ecx
    rdx = t80;

    // 0x1816c9431: mov al, byte ptr [rbp - 0x20]
    rax = t81;

    // 0x1816c9434: and al, r14b
    rax = t82;

    // 0x1816c9437: and al, sil
    rax = t83;

    // 0x1816c943a: movzx esi, al
    rsi = t84;

    // 0x1816c943d: and esi, r13d
    rsi = t85;

    // 0x1816c9440: or esi, ebx
    rsi = t85;

    // 0x1816c9442: or esi, edx
    rsi = t86;

    // 0x1816c944e: mov rax, rsi
    rax = v4332;

    // 0x1816c9451: mul rcx
    rax = t87;
    rdx = t88;

    // 0x1816c9454: mov rdi, rax
    rdi = v4343;

    // 0x1816c9457: mov rcx, rdx
    rcx = v4344;

    // 0x1816c9464: imul rax, rsi
    rax = t89;

    // 0x1816c9468: add rcx, rax
    rcx = t90;

    // 0x1816c9475: imul r8, rsi
    r8 = t91;

    // 0x1816c9483: mov rax, rsi
    rax = v4332;

    // 0x1816c9486: mul rdx
    rax = t92;
    rdx = t93;

    // 0x1816c9489: add rdx, r8
    rdx = t94;

    // 0x1816c9496: add rax, rsi
    rax = t95;

    // 0x1816c94aa: adc rsi, rdx
    rsi = t96;

    // 0x1816c94be: add rsi, rdi
    rsi = t97;

    // 0x1816c94d2: adc rdx, rcx
    rdx = t98;

    // 0x1816c9502: mov rcx, r11
    rcx = v3912;

    // 0x1816c9505: shr rcx, 0x26
    rcx = t99;

    // 0x1816c9509: lea rax, [r11 + 8]
    rax = t100;

    // 0x1816c9517: and rax, rdi
    rax = t101;

    // 0x1816c951e: adc ecx, 0
    rcx = t102;

    // 0x1816c9521: shl rcx, 0x26
    rcx = t103;

    // 0x1816c952c: sub rax, r11
    rax = t104;

    // 0x1816c952f: add rax, rcx
    rax = t105;

    // 0x1816c953f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1816c9561: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1816c956c: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1816c9575: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1816c9581: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1816c958d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1816c9599: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1816c95a8: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1816c95b7: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1816c95c6: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1816c95e4: mov edx, dword ptr [r12 + 0x178]
    rdx = t106;

    // 0x1816c9610: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2907;

    // 0x1816c961c: imul rax, r9
    rax = v4561;

    // 0x1816c962b: imul rcx, r9
    rcx = v4609;

    // 0x1816c962f: mov r13, r9
    r13 = v4205;

    // 0x1816c9636: mov rdx, rcx
    rdx = v4821;

    // 0x1816c9639: mov rax, rdi
    rax = v4518;

    // 0x1816c965a: add rdi, rcx
    rdi = v4873;

    // 0x1816c965d: mov rcx, rsi
    rcx = v4656;

    // 0x1816c968d: mov r14, r10
    r14 = v4223;

    // 0x1816c96ba: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2939;

    // 0x1816c96c8: mov rcx, rdx
    rcx = v4983;

    // 0x1816c96cf: mov rax, rdx
    rax = v4983;

    // 0x1816c96f8: imul rdi, r13
    rdi = v4881;

    // 0x1816c96fc: imul rbx, r13
    rbx = v4918;

    // 0x1816c9700: imul r10, r13
    r10 = v4947;

    // 0x1816c9704: imul r8, r13
    r8 = v5014;

    // 0x1816c9748: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3305;

    // 0x1816c974f: xor r9, rsi
    r9 = v5121;

    // 0x1816c9756: mov rcx, r9
    rcx = v5132;

    // 0x1816c975d: mov rdi, r9
    rdi = v5132;

    // 0x1816c9785: mov rax, qword ptr [rbp - 0x10]
    rax = v3233;

    // 0x1816c979a: sub rcx, rdx
    rcx = v5225;

    // 0x1816c979d: imul rcx, rax
    rcx = v5227;

    // 0x1816c97a1: add rcx, rdx
    rcx = v5235;

    // 0x1816c97a4: mov rdx, rdi
    rdx = v5187;

    // 0x1816c97b7: mov rdi, r14
    rdi = v4935;

    // 0x1816c97d8: add r11, rcx
    r11 = v5239;

    // 0x1816c97db: mov ecx, dword ptr [rbp - 0x60]
    rcx = t107;

    // 0x1816c97de: and cl, byte ptr [rbp - 0x20]
    rcx = t108;

    // 0x1816c97e4: and cl, al
    rcx = t109;

    // 0x1816c97e6: movzx ecx, cl
    rcx = t110;

    // 0x1816c97e9: mov r10, qword ptr [rbp - 0x88]
    r10 = v3897;

    // 0x1816c97f0: and r10d, ecx
    r10 = t111;

    // 0x1816c97fd: mov r8, qword ptr [rbp - 0x70]
    r8 = v3574;

    // 0x1816c9801: xor r8, rdx
    r8 = t112;

    // 0x1816c9804: imul r8, rdx
    r8 = t113;

    // 0x1816c9808: mov rcx, r8
    rcx = v5352;

    // 0x1816c980b: shr rcx, 0x3c
    rcx = t114;

    // 0x1816c980f: mov rsi, r8
    rsi = v5352;

    // 0x1816c9812: shr rsi, 0x20
    rsi = t115;

    // 0x1816c9816: shr rsi, cl
    rsi = t116;

    // 0x1816c9819: xor rsi, r8
    rsi = t117;

    // 0x1816c981c: imul rsi, rdx
    rsi = t118;

    // 0x1816c9820: xor rsi, r15
    rsi = t119;

    // 0x1816c9823: mov rdx, rsi
    rdx = v5392;

    // 0x1816c983f: imul r15, r14
    r15 = v5423;

    // 0x1816c9843: sub rdx, r11
    rdx = t120;

    // 0x1816c9846: sub rdx, r15
    rdx = t121;

    // 0x1816c9853: mov rax, qword ptr [rbp - 0xa0]
    rax = v2792;

    // 0x1816c985a: mov r8, rax
    r8 = v5455;

    // 0x1816c985d: xor r8, rsi
    r8 = t122;

    // 0x1816c9860: imul r8, rsi
    r8 = t123;

    // 0x1816c9864: mov rcx, r8
    rcx = v5466;

    // 0x1816c9867: shr rcx, 0x3c
    rcx = t124;

    // 0x1816c986b: mov rbx, r8
    rbx = v5466;

    // 0x1816c986e: shr rbx, 0x20
    rbx = t125;

    // 0x1816c9872: shr rbx, cl
    rbx = t126;

    // 0x1816c987f: add r9, rdx
    r9 = t127;

    // 0x1816c9882: xor rbx, r8
    rbx = t128;

    // 0x1816c9885: imul rbx, rsi
    rbx = t129;

    // 0x1816c9889: xor rbx, qword ptr [rbp - 0x68]
    rbx = t130;

    // 0x1816c9891: imul r9, r10
    r9 = t131;

    // 0x1816c989c: lea rcx, [r15 + r9]
    rcx = t132;

    // 0x1816c98a0: add rcx, r11
    rcx = t133;

    // 0x1816c98a3: mov rdx, rbx
    rdx = v5516;

    // 0x1816c98a6: sub rdx, r11
    rdx = t134;

    // 0x1816c98a9: sub rdx, r15
    rdx = t135;

    // 0x1816c98ac: sub rdx, r9
    rdx = t136;

    // 0x1816c98af: mov sil, byte ptr [rbp - 0x50]
    rsi = t137;

    // 0x1816c98b3: and sil, byte ptr [rbp - 3]
    rsi = t138;

    // 0x1816c98b7: and sil, byte ptr [rbp - 0x58]
    rsi = t139;

    // 0x1816c98bb: movzx r9d, sil
    r9 = t140;

    // 0x1816c98bf: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2852;

    // 0x1816c98c3: and r9d, esi
    r9 = t141;

    // 0x1816c98d3: sub r8, rcx
    r8 = t142;

    // 0x1816c98da: imul r8, rsi
    r8 = v5624;

    // 0x1816c98de: mov r11, rsi
    r11 = v5632;

    // 0x1816c98e1: sub rdx, r8
    rdx = t143;

    // 0x1816c98ee: add rsi, rdx
    rsi = t144;

    // 0x1816c98f1: add rcx, qword ptr [rbp - 0xb8]
    rcx = t145;

    // 0x1816c98f8: add rcx, r8
    rcx = t146;

    // 0x1816c9905: add rdx, rcx
    rdx = t147;

    // 0x1816c9908: imul rsi, r9
    rsi = t148;

    // 0x1816c990c: add rdx, rsi
    rdx = t149;

    // 0x1816c9913: mov r8, rax
    r8 = v5455;

    // 0x1816c9916: mov rcx, rax
    rcx = v5455;

    // 0x1816c9919: mov rax, qword ptr [rbp - 0xd0]
    rax = v4643;

    // 0x1816c9920: sub rcx, rax
    rcx = t150;

    // 0x1816c9923: or r14, r10
    r14 = t151;

    // 0x1816c9926: imul rcx, r14
    rcx = t152;

    // 0x1816c992a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4630;

    // 0x1816c992e: sub rdx, rax
    rdx = t153;

    // 0x1816c9931: sub rdx, rcx
    rdx = t154;

    // 0x1816c9934: imul rdx, r11
    rdx = v5742;

    // 0x1816c9938: add rdx, rcx
    rdx = t155;

    // 0x1816c993b: add rax, rdx
    rax = t156;

    // 0x1816c993e: neg rdx
    rdx = t157;

    // 0x1816c9941: mov rcx, r9
    rcx = v5608;

    // 0x1816c9944: imul rdx, r9
    rdx = t158;

    // 0x1816c9948: add rdx, rax
    rdx = t159;

    // 0x1816c994f: mov r9, qword ptr [rbp - 0x28]
    r9 = v5104;

    // 0x1816c9953: mov rax, qword ptr [rbp - 0xe0]
    rax = v4669;

    // 0x1816c995a: sub r9, rax
    r9 = t160;

    // 0x1816c995d: mov rdx, rcx
    rdx = v5778;

    // 0x1816c9960: mov rsi, rcx
    rsi = v5778;

    // 0x1816c9967: or rdx, r11
    rdx = t161;

    // 0x1816c9972: imul r9, rdx
    r9 = t162;

    // 0x1816c9976: add r9, rax
    r9 = t163;

    // 0x1816c997d: mov rcx, r8
    rcx = v5707;

    // 0x1816c9980: mov r9, r8
    r9 = v5707;

    // 0x1816c9983: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4682;

    // 0x1816c998a: sub rcx, r8
    rcx = t164;

    // 0x1816c998d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4278;

    // 0x1816c9991: or rdx, qword ptr [rbp - 0x10]
    rdx = v5207;

    // 0x1816c9999: imul rcx, rdx
    rcx = v5888;

    // 0x1816c99aa: mov rbx, rdi
    rbx = v5267;

    // 0x1816c99ad: add r8, rcx
    r8 = t165;

    // 0x1816c99b0: sub rdx, r8
    rdx = t166;

    // 0x1816c99bd: add r15, rdx
    r15 = t167;

    // 0x1816c99c0: imul r15, r14
    r15 = t168;

    // 0x1816c99c4: sub r13, r8
    r13 = t169;

    // 0x1816c99c7: sub r13, r15
    r13 = t170;

    // 0x1816c99ca: add rcx, r15
    rcx = t171;

    // 0x1816c99cd: add r15, r8
    r15 = t172;

    // 0x1816c99d0: imul r13, r11
    r13 = v5969;

    // 0x1816c99d4: add rcx, r13
    rcx = t173;

    // 0x1816c99d7: add r15, r13
    r15 = t174;

    // 0x1816c99da: neg rcx
    rcx = t175;

    // 0x1816c99dd: imul rcx, rsi
    rcx = t176;

    // 0x1816c99e1: add r15, rcx
    r15 = t177;

    // 0x1816c99e4: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4802;

    // 0x1816c99eb: mov rax, rdi
    rax = v6033;

    // 0x1816c99fb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4785;

    // 0x1816c99ff: mov rdx, rsi
    rdx = v6046;

    // 0x1816c9a08: mov r10, rdi
    r10 = v6033;

    // 0x1816c9a0b: sub r10, rsi
    r10 = v6065;

    // 0x1816c9a2c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4695;

    // 0x1816c9a33: sub r10, r8
    r10 = t178;

    // 0x1816c9a36: add r10, rdi
    r10 = v6145;

    // 0x1816c9a46: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4578;

    // 0x1816c9a4d: sub rdx, r9
    rdx = t179;

    // 0x1816c9a50: add rdx, rax
    rdx = t180;

    // 0x1816c9a5d: add rcx, rdx
    rcx = t181;

    // 0x1816c9a60: mov r13, r14
    r13 = v5721;

    // 0x1816c9a67: imul rcx, r14
    rcx = t182;

    // 0x1816c9a6b: add rcx, r9
    rcx = t183;

    // 0x1816c9a78: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5091;

    // 0x1816c9a82: add rdx, rdx
    rdx = v6227;

    // 0x1816c9a85: mov rsi, rbx
    rsi = v6225;

    // 0x1816c9a88: sub rsi, rdx
    rsi = v6242;

    // 0x1816c9a8b: mov r11, qword ptr [rbp - 0x18]
    r11 = v5830;

    // 0x1816c9a8f: imul r10, r11
    r10 = t184;

    // 0x1816c9a93: add r10, r8
    r10 = t185;

    // 0x1816c9aa0: add rdx, rsi
    rdx = v6266;

    // 0x1816c9aa3: mov r8, rbx
    r8 = v6225;

    // 0x1816c9aaa: mov r9, rbx
    r9 = v6225;

    // 0x1816c9ac2: add rbx, r14
    rbx = v6301;

    // 0x1816c9ada: add rsi, r14
    rsi = v6301;

    // 0x1816c9b02: sub rdx, rcx
    rdx = t186;

    // 0x1816c9b05: add rdx, rax
    rdx = t187;

    // 0x1816c9b08: imul rdx, r11
    rdx = t188;

    // 0x1816c9b0c: add rdx, rcx
    rdx = t189;

    // 0x1816c9b0f: mov r8, qword ptr [rbp - 0x10]
    r8 = v5207;

    // 0x1816c9b13: or r8, qword ptr [rbp - 0x48]
    r8 = v6436;

    // 0x1816c9b17: or r8, r13
    r8 = t190;

    // 0x1816c9b1a: mov r13, qword ptr [rbp - 0x80]
    r13 = v4278;

    // 0x1816c9b1e: or r11, r13
    r11 = v6252;

    // 0x1816c9b21: or r11, r8
    r11 = t191;

    // 0x1816c9b2e: imul rcx, r11
    rcx = t192;

    // 0x1816c9b3c: add rsi, rcx
    rsi = t193;

    // 0x1816c9b3f: imul rsi, qword ptr [rbp - 0xb0]
    rsi = t194;

    // 0x1816c9b51: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2819;

    // 0x1816c9b5b: mov rax, qword ptr [rbp - 0x100]
    rax = v4708;

    // 0x1816c9b62: sub rax, rdi
    rax = t195;

    // 0x1816c9b6f: add r11, rax
    r11 = t196;

    // 0x1816c9b72: mov rax, qword ptr [rbp - 0x138]
    rax = v3879;

    // 0x1816c9b79: or rax, qword ptr [rbp - 0x150]
    rax = t197;

    // 0x1816c9b87: mov cl, byte ptr [rbp - 1]
    rcx = t198;

    // 0x1816c9b8d: or rax, qword ptr [rbp - 0x168]
    rax = t199;

    // 0x1816c9b94: mov rax, qword ptr [rbp - 0x20]
    rax = v5688;

    // 0x1816c9b9c: mov rax, qword ptr [rbp - 0x30]
    rax = v5784;

    // 0x1816c9ba5: mov rax, qword ptr [rbp - 0x28]
    rax = v5863;

    // 0x1816c9bce: setne dl
    rdx = t200;

    // 0x1816c9bd1: or dl, cl
    rdx = t200;

    // 0x1816c9bd3: and dl, r9b
    rdx = t201;

    // 0x1816c9bd6: movzx edx, dl
    rdx = t202;

    // 0x1816c9bd9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5830;

    // 0x1816c9bdd: or rdx, rsi
    rdx = t203;

    // 0x1816c9be0: imul rdx, r11
    rdx = t204;

    // 0x1816c9bf1: add rcx, rdx
    rcx = t205;

    // 0x1816c9c16: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2939;

    // 0x1816c9c20: mov r10, r13
    r10 = v6452;

    // 0x1816c9c23: or r8, r13
    r8 = v6445;

    // 0x1816c9c26: imul r8, rdx
    r8 = t206;

    // 0x1816c9c2a: add rcx, qword ptr [rbp - 0x40]
    rcx = v6704;

    // 0x1816c9c2e: sub rcx, r8
    rcx = t207;

    // 0x1816c9c31: add r8, rax
    r8 = t208;

    // 0x1816c9c3e: add rax, r8
    rax = t209;

    // 0x1816c9c41: imul rcx, rsi
    rcx = t210;

    // 0x1816c9c45: mov r11, rsi
    r11 = v6651;

    // 0x1816c9c48: add rax, rcx
    rax = t211;

    // 0x1816c9c53: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4721;

    // 0x1816c9c5a: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5161;

    // 0x1816c9c61: sub rcx, rdx
    rcx = v6794;

    // 0x1816c9c64: mov al, byte ptr [rbp - 5]
    rax = t212;

    // 0x1816c9c67: or al, r14b
    rax = t213;

    // 0x1816c9c70: mov r13, qword ptr [rbp - 0x50]
    r13 = v5778;

    // 0x1816c9c74: or rax, r13
    rax = v6824;

    // 0x1816c9c77: imul rax, rcx
    rax = t214;

    // 0x1816c9c7b: add rax, rdx
    rax = v6833;

    // 0x1816c9c86: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4454;

    // 0x1816c9c8d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4734;

    // 0x1816c9c98: mov rax, qword ptr [rbp - 0x118]
    rax = v4433;

    // 0x1816c9ca2: add rdx, rcx
    rdx = v6860;

    // 0x1816c9ca5: add rdx, qword ptr [rbp - 0x128]
    rdx = v4475;

    // 0x1816c9ce4: mov edi, dword ptr [rbp - 0x8c]
    rdi = t106;

    // 0x1816c9cea: imul edx, edi
    rdx = t215;

    // 0x1816c9ced: xor rdx, rcx
    rdx = t216;

    // 0x1816c9cf4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3305;

    // 0x1816c9cfb: sub rcx, rdx
    rcx = t217;

    // 0x1816c9d05: or rax, r10
    rax = v6722;

    // 0x1816c9d0c: add rax, rdx
    rax = v6952;

    // 0x1816c9d61: imul r9d, edi
    r9 = t218;

    // 0x1816c9d65: xor r9, rdx
    r9 = t219;

    // 0x1816c9d68: sub r9, rax
    r9 = t220;

    // 0x1816c9d6b: mov r15, qword ptr [rbp - 0x58]
    r15 = v5721;

    // 0x1816c9d6f: imul r9, r15
    r9 = t221;

    // 0x1816c9d73: sub rsi, rax
    rsi = t222;

    // 0x1816c9d76: add rax, r9
    rax = t223;

    // 0x1816c9d79: sub rsi, r9
    rsi = t224;

    // 0x1816c9d86: add rdx, rsi
    rdx = t225;

    // 0x1816c9d89: imul rdx, r11
    rdx = t226;

    // 0x1816c9d8d: add rdx, rax
    rdx = t227;

    // 0x1816c9d98: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4412;

    // 0x1816c9d9f: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4757;

    // 0x1816c9daa: mov rax, qword ptr [rbp - 0x160]
    rax = v4391;

    // 0x1816c9db4: add rdx, rsi
    rdx = v7154;

    // 0x1816c9db7: add rdx, qword ptr [rbp - 0x170]
    rdx = v4492;

    // 0x1816c9dce: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4770;

    // 0x1816c9dd5: sub r8, rsi
    r8 = v7034;

    // 0x1816c9de5: imul rax, qword ptr [rbp - 0x68]
    rax = v7215;

    // 0x1816c9dea: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4695;

    // 0x1816c9df1: sub rdx, rsi
    rdx = v7227;

    // 0x1816c9df4: sub rdx, rax
    rdx = t228;

    // 0x1816c9df7: imul rdx, r15
    rdx = t229;

    // 0x1816c9dfb: add rdx, rax
    rdx = t230;

    // 0x1816c9dfe: add rsi, rdx
    rsi = v7249;

    // 0x1816c9e01: neg rdx
    rdx = t231;

    // 0x1816c9e04: imul rdx, r11
    rdx = t232;

    // 0x1816c9e08: add rdx, rsi
    rdx = t233;

    // 0x1816c9e24: mov r9, qword ptr [rbp - 0x48]
    r9 = v3187;

    // 0x1816c9e2c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5187;

    // 0x1816c9e30: sub rsi, rax
    rsi = v7312;

    // 0x1816c9e48: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4617;

    // 0x1816c9e4f: sub rcx, rsi
    rcx = v7043;

    // 0x1816c9e62: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5516;

    // 0x1816c9e66: sub rcx, rsi
    rcx = v7366;

    // 0x1816c9e69: imul r8, r15
    r8 = t234;

    // 0x1816c9e6d: sub rcx, r8
    rcx = t235;

    // 0x1816c9e70: mov rsi, rcx
    rsi = v7380;

    // 0x1816c9e7d: add rcx, rsi
    rcx = t236;

    // 0x1816c9e80: add rax, r11
    rax = v7338;

    // 0x1816c9e83: mov rsi, r11
    rsi = v7338;

    // 0x1816c9e86: add rax, rdx
    rax = v7400;

    // 0x1816c9e89: add rax, r8
    rax = t237;

    // 0x1816c9e96: add rdx, rax
    rdx = t238;

    // 0x1816c9e99: imul rcx, r13
    rcx = t239;

    // 0x1816c9e9d: add rdx, rcx
    rdx = t240;

    // 0x1816c9eb2: add rax, qword ptr [rbp - 0x70]
    rax = t241;

    // 0x1816c9eb6: imul rax, qword ptr [rbp - 0x88]
    rax = t242;

    // 0x1816c9ebe: mov r11, qword ptr [rbp - 0x158]
    r11 = v4656;

    // 0x1816c9ec5: mov rdx, rsi
    rdx = v7408;

    // 0x1816c9ed8: add rcx, rax
    rcx = t243;

    // 0x1816c9f09: add rcx, rdx
    rcx = v7526;

    // 0x1816c9f0c: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7528;

    // 0x1816c9f25: sub rdx, rsi
    rdx = v7540;

    // 0x1816c9f35: imul rdi, r15
    rdi = t244;

    // 0x1816c9f39: sub rdx, rdi
    rdx = t245;

    // 0x1816c9f46: add r8, rdx
    r8 = t246;

    // 0x1816c9f49: imul r8, qword ptr [rbp - 0x38]
    r8 = v7594;

    // 0x1816c9f4e: sub rdx, r8
    rdx = t247;

    // 0x1816c9f5b: add r9, rdx
    r9 = t248;

    // 0x1816c9f5e: imul r9, r13
    r9 = t249;

    // 0x1816c9f62: add rax, r11
    rax = v7473;

    // 0x1816c9f68: add rax, rsi
    rax = v7636;

    // 0x1816c9f6b: add rax, rdi
    rax = t250;

    // 0x1816c9f6e: add rax, r8
    rax = t251;

    // 0x1816c9f71: add rax, r9
    rax = t252;

    // 0x1816c9f7e: add rcx, rax
    rcx = t253;

    // 0x1816c9f81: add rcx, qword ptr [rbp - 0x20]
    rcx = t254;

    // 0x1816c9f8c: pop rbp
    rbp = v2057;

    // 0x1803d7325: mov rsp, r12
    rsp = v2673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6561;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6574;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6025;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6258;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6428;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6674;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6775;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6837;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7131;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7277;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v7736;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7734;

    // 0x18000fb89: mov rdx, r8
    rdx = v7726;

    // 0x18000fb8c: imul rdx, rax
    rdx = t255;

    // 0x18000fb90: mov r10, rdx
    r10 = v7842;

    // 0x18000fb93: shr r10, 0x20
    r10 = t256;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7842;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t257;

    // 0x18000fb9e: shr r10, cl
    r10 = t258;

    // 0x18000fba1: xor r10, rdx
    r10 = t259;

    // 0x18000fba4: imul r10, rax
    r10 = t260;

    // 0x18000fba8: xor r10, r8
    r10 = t261;

    // 0x18000fbb5: imul rax, r10
    rax = t262;

    // 0x18000fbc3: xor rcx, rax
    rcx = t263;

    // 0x18000fbd0: imul rax, r10
    rax = t264;

    // 0x18000fbde: xor r8, rax
    r8 = t265;

    // 0x18000fbeb: imul rax, r10
    rax = t266;

    // 0x18000fbf9: xor rsi, rax
    rsi = t267;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7897;

    // 0x18000fc04: mov rax, r10
    rax = v7934;

    // 0x18000fc07: mul r9
    rax = t268;
    rdx = t269;

    // 0x18000fc0a: div r11
    rax = t270;
    rdx = t271;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t272;
    *(uint8_t*)0x7fff001fee4e = t273;
    *(uint8_t*)0x7fff001fee4d = t274;
    *(uint8_t*)0x7fff001fee4c = t275;
    *(uint8_t*)0x7fff001fee4b = t276;
    *(uint8_t*)0x7fff001fee4a = t277;
    *(uint8_t*)0x7fff001fee49 = t278;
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
    *(uint8_t*)0x7fff001fee7f = t279;
    *(uint8_t*)0x7fff001fee7e = t280;
    *(uint8_t*)0x7fff001fee7d = t281;
    *(uint8_t*)0x7fff001fee7c = t282;
    *(uint8_t*)0x7fff001fee7b = t283;
    *(uint8_t*)0x7fff001fee7a = t284;
    *(uint8_t*)0x7fff001fee79 = t285;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t286;
    *(uint8_t*)0x7fff001fee26 = t287;
    *(uint8_t*)0x7fff001fee25 = t288;
    *(uint8_t*)0x7fff001fee24 = t289;
    *(uint8_t*)0x7fff001fee23 = t290;
    *(uint8_t*)0x7fff001fee22 = t291;
    *(uint8_t*)0x7fff001fee21 = t292;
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
    *(uint8_t*)0x7fff001feebf = t293;
    *(uint8_t*)0x7fff001feebe = t294;
    *(uint8_t*)0x7fff001feebd = t295;
    *(uint8_t*)0x7fff001feebc = t296;
    *(uint8_t*)0x7fff001feebb = t297;
    *(uint8_t*)0x7fff001feeba = t298;
    *(uint8_t*)0x7fff001feeb9 = t299;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t300;
    *(uint8_t*)0x7fff001feec6 = t301;
    *(uint8_t*)0x7fff001feec5 = t302;
    *(uint8_t*)0x7fff001feec4 = t303;
    *(uint8_t*)0x7fff001feec3 = t304;
    *(uint8_t*)0x7fff001feec2 = t305;
    *(uint8_t*)0x7fff001feec1 = t306;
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
    *(uint8_t*)0x7fff001feee7 = t307;
    *(uint8_t*)0x7fff001feee6 = t308;
    *(uint8_t*)0x7fff001feee5 = t309;
    *(uint8_t*)0x7fff001feee4 = t310;
    *(uint8_t*)0x7fff001feee3 = t311;
    *(uint8_t*)0x7fff001feee2 = t312;
    *(uint8_t*)0x7fff001feee1 = t313;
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
    *(uint8_t*)0x7fff001feeff = t314;
    *(uint8_t*)0x7fff001feefe = t315;
    *(uint8_t*)0x7fff001feefd = t316;
    *(uint8_t*)0x7fff001feefc = t317;
    *(uint8_t*)0x7fff001feefb = t318;
    *(uint8_t*)0x7fff001feefa = t319;
    *(uint8_t*)0x7fff001feef9 = t320;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t321;
    *(uint8_t*)0x7fff001fef0e = t322;
    *(uint8_t*)0x7fff001fef0d = t323;
    *(uint8_t*)0x7fff001fef0c = t324;
    *(uint8_t*)0x7fff001fef0b = t325;
    *(uint8_t*)0x7fff001fef0a = t326;
    *(uint8_t*)0x7fff001fef09 = t327;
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
    *(uint8_t*)0x7fff001fef37 = t328;
    *(uint8_t*)0x7fff001fef36 = t329;
    *(uint8_t*)0x7fff001fef35 = t330;
    *(uint8_t*)0x7fff001fef34 = t331;
    *(uint8_t*)0x7fff001fef33 = t332;
    *(uint8_t*)0x7fff001fef32 = t333;
    *(uint8_t*)0x7fff001fef31 = t334;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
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
    *(uint8_t*)0x7fff001fef7f = t342;
    *(uint8_t*)0x7fff001fef7e = t343;
    *(uint8_t*)0x7fff001fef7d = t344;
    *(uint8_t*)0x7fff001fef7c = t345;
    *(uint8_t*)0x7fff001fef7b = t346;
    *(uint8_t*)0x7fff001fef7a = t347;
    *(uint8_t*)0x7fff001fef79 = t348;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t349;
    *(uint8_t*)0x7fff001fefbe = t350;
    *(uint8_t*)0x7fff001fefbd = t351;
    *(uint8_t*)0x7fff001fefbc = t352;
    *(uint8_t*)0x7fff001fefbb = t353;
    *(uint8_t*)0x7fff001fefba = t354;
    *(uint8_t*)0x7fff001fefb9 = t355;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a6d56: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18105ba82: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18105ba93: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816c8f1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t349;
    *(uint8_t*)0x7fff001fee36 = t350;
    *(uint8_t*)0x7fff001fee35 = t351;
    *(uint8_t*)0x7fff001fee34 = t352;
    *(uint8_t*)0x7fff001fee33 = t353;
    *(uint8_t*)0x7fff001fee32 = t354;
    *(uint8_t*)0x7fff001fee31 = t355;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816c8f31: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t356;
    *(uint8_t*)0x7fff001fed96 = t357;
    *(uint8_t*)0x7fff001fed95 = t358;
    *(uint8_t*)0x7fff001fed94 = t359;
    *(uint8_t*)0x7fff001fed93 = t360;
    *(uint8_t*)0x7fff001fed92 = t361;
    *(uint8_t*)0x7fff001fed91 = t362;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1816c8f5f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2330b1e53a6ee7b3;

    // 0x1816c8f62: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1816c8f72: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2330b1e53a6ee7b4;

    // 0x1816c8f7b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2852;

    // 0x1816c8fa8: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t363;
    *(uint8_t*)0x7fff001fedf6 = t364;
    *(uint8_t*)0x7fff001fedf5 = t365;
    *(uint8_t*)0x7fff001fedf4 = t366;
    *(uint8_t*)0x7fff001fedf3 = t367;
    *(uint8_t*)0x7fff001fedf2 = t368;
    *(uint8_t*)0x7fff001fedf1 = t369;
    *(uint64_t*)0x7fff001fedf0 = v2907;

    // 0x1816c9008: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v2939;

    // 0x1816c9031: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2995;

    // 0x1816c9083: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x208da7cd2c898ca5;

    // 0x1816c9098: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3187;

    // 0x1816c90a8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xcc3ecff522a45738;

    // 0x1816c90ab: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0xee;
    *(uint8_t*)0x7fff001fed9e = 0x4;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0x53;
    *(uint8_t*)0x7fff001fed9b = 0xae;
    *(uint8_t*)0x7fff001fed9a = 0xcb;
    *(uint8_t*)0x7fff001fed99 = 0xe5;
    *(uint64_t*)0x7fff001fed98 = v2819;

    // 0x1816c90b8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3233;

    // 0x1816c913d: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3305;

    // 0x1816c9166: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3361;

    // 0x1816c91be: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x97296cdc36dd4295;

    // 0x1816c91ce: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x511504c986eeae02;

    // 0x1816c9245: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t370;
    *(uint8_t*)0x7fff001fecce = t371;
    *(uint8_t*)0x7fff001feccd = t372;
    *(uint8_t*)0x7fff001feccc = t373;
    *(uint8_t*)0x7fff001feccb = t374;
    *(uint8_t*)0x7fff001fecca = t375;
    *(uint8_t*)0x7fff001fecc9 = t376;
    *(uint64_t*)0x7fff001fecc8 = v3687;

    // 0x1816c925a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t377;
    *(uint8_t*)0x7fff001fedc6 = t378;
    *(uint8_t*)0x7fff001fedc5 = t379;
    *(uint8_t*)0x7fff001fedc4 = t380;
    *(uint8_t*)0x7fff001fedc3 = t381;
    *(uint8_t*)0x7fff001fedc2 = t382;
    *(uint8_t*)0x7fff001fedc1 = t383;
    *(uint64_t*)0x7fff001fedc0 = v3574;

    // 0x1816c9293: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t384;
    *(uint8_t*)0x7fff001fece6 = t385;
    *(uint8_t*)0x7fff001fece5 = t386;
    *(uint8_t*)0x7fff001fece4 = t387;
    *(uint8_t*)0x7fff001fece3 = t388;
    *(uint8_t*)0x7fff001fece2 = t389;
    *(uint8_t*)0x7fff001fece1 = t390;
    *(uint64_t*)0x7fff001fece0 = v3787;

    // 0x1816c929e: mov dword ptr [rbp - 0x60], r13d
    *(uint32_t*)0x7fff001fedd0 = t391;

    // 0x1816c92de: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t392;
    *(uint8_t*)0x7fff001fecfe = t393;
    *(uint8_t*)0x7fff001fecfd = t394;
    *(uint8_t*)0x7fff001fecfc = t395;
    *(uint8_t*)0x7fff001fecfb = t396;
    *(uint8_t*)0x7fff001fecfa = t397;
    *(uint8_t*)0x7fff001fecf9 = t398;
    *(uint64_t*)0x7fff001fecf8 = v3879;

    // 0x1816c92e9: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3897;

    // 0x1816c935f: cmp rdx, rcx
    *(bytes<0>*)<sym> = t399;

    // 0x1816c9365: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = t400;
    *(uint8_t*)0x7fff001fee2d = t400;

    // 0x1816c939a: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t401;
    *(uint8_t*)0x7fff001fedce = t402;
    *(uint8_t*)0x7fff001fedcd = t403;
    *(uint8_t*)0x7fff001fedcc = t404;
    *(uint8_t*)0x7fff001fedcb = t405;
    *(uint8_t*)0x7fff001fedca = t406;
    *(uint8_t*)0x7fff001fedc9 = t407;
    *(uint64_t*)0x7fff001fedc8 = v4021;

    // 0x1816c93a8: cmp rdi, rcx
    *(bytes<0>*)<sym> = t408;

    // 0x1816c93ec: cmp rdi, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x1816c93fb: mov ecx, esi
    *(bytes<0>*)<sym> = t410;

    // 0x1816c9417: mov edx, r8d
    *(bytes<0>*)<sym> = t411;

    // 0x1816c941f: movzx edx, dl
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x1816c9422: and edx, r9d
    *(bytes<0>*)<sym> = t414;

    // 0x1816c9425: or edx, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x1816c942d: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4278;

    // 0x1816c943a: movzx esi, al
    *(bytes<0>*)<sym> = t416;
    *(bytes<0>*)<sym> = t417;

    // 0x1816c943d: and esi, r13d
    *(bytes<0>*)<sym> = t418;

    // 0x1816c9442: or esi, edx
    *(bytes<0>*)<sym> = t419;

    // 0x1816c9499: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t420;
    *(uint8_t*)0x7fff001fecd6 = t421;
    *(uint8_t*)0x7fff001fecd5 = t422;
    *(uint8_t*)0x7fff001fecd4 = t423;
    *(uint8_t*)0x7fff001fecd3 = t424;
    *(uint8_t*)0x7fff001fecd2 = t425;
    *(uint8_t*)0x7fff001fecd1 = t426;
    *(uint64_t*)0x7fff001fecd0 = v4391;

    // 0x1816c94ad: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t427;
    *(uint8_t*)0x7fff001fecbe = t428;
    *(uint8_t*)0x7fff001fecbd = t429;
    *(uint8_t*)0x7fff001fecbc = t430;
    *(uint8_t*)0x7fff001fecbb = t431;
    *(uint8_t*)0x7fff001fecba = t432;
    *(uint8_t*)0x7fff001fecb9 = t433;
    *(uint64_t*)0x7fff001fecb8 = v4412;

    // 0x1816c94c1: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t434;
    *(uint8_t*)0x7fff001fed1e = t435;
    *(uint8_t*)0x7fff001fed1d = t436;
    *(uint8_t*)0x7fff001fed1c = t437;
    *(uint8_t*)0x7fff001fed1b = t438;
    *(uint8_t*)0x7fff001fed1a = t439;
    *(uint8_t*)0x7fff001fed19 = t440;
    *(uint64_t*)0x7fff001fed18 = v4433;

    // 0x1816c94d5: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t441;
    *(uint8_t*)0x7fff001fed16 = t442;
    *(uint8_t*)0x7fff001fed15 = t443;
    *(uint8_t*)0x7fff001fed14 = t444;
    *(uint8_t*)0x7fff001fed13 = t445;
    *(uint8_t*)0x7fff001fed12 = t446;
    *(uint8_t*)0x7fff001fed11 = t447;
    *(uint64_t*)0x7fff001fed10 = v4454;

    // 0x1816c94e8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4475;

    // 0x1816c94fb: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4492;

    // 0x1816c951a: cmp rax, 8
    *(bytes<0>*)<sym> = t448;

    // 0x1816c951e: adc ecx, 0
    *(bytes<0>*)<sym> = t449;

    // 0x1816c9547: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v4578;

    // 0x1816c9565: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x92;
    *(uint8_t*)0x7fff001fed7e = 0xf2;
    *(uint8_t*)0x7fff001fed7d = 0x38;
    *(uint8_t*)0x7fff001fed7c = 0x8;
    *(uint8_t*)0x7fff001fed7b = 0x12;
    *(uint8_t*)0x7fff001fed7a = 0xc7;
    *(uint8_t*)0x7fff001fed79 = 0x7a;
    *(uint64_t*)0x7fff001fed78 = v4617;

    // 0x1816c9571: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t450;
    *(uint8_t*)0x7fff001fee06 = t451;
    *(uint8_t*)0x7fff001fee05 = t452;
    *(uint8_t*)0x7fff001fee04 = t453;
    *(uint8_t*)0x7fff001fee03 = t454;
    *(uint8_t*)0x7fff001fee02 = t455;
    *(uint8_t*)0x7fff001fee01 = t456;
    *(uint64_t*)0x7fff001fee00 = v4630;

    // 0x1816c957a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t457;
    *(uint8_t*)0x7fff001fed66 = t458;
    *(uint8_t*)0x7fff001fed65 = t459;
    *(uint8_t*)0x7fff001fed64 = t460;
    *(uint8_t*)0x7fff001fed63 = t461;
    *(uint8_t*)0x7fff001fed62 = t462;
    *(uint8_t*)0x7fff001fed61 = t463;
    *(uint64_t*)0x7fff001fed60 = v4643;

    // 0x1816c9586: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v4656;

    // 0x1816c9592: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t464;
    *(uint8_t*)0x7fff001fed56 = t465;
    *(uint8_t*)0x7fff001fed55 = t466;
    *(uint8_t*)0x7fff001fed54 = t467;
    *(uint8_t*)0x7fff001fed53 = t468;
    *(uint8_t*)0x7fff001fed52 = t469;
    *(uint8_t*)0x7fff001fed51 = t470;
    *(uint64_t*)0x7fff001fed50 = v4669;

    // 0x1816c95a1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t471;
    *(uint8_t*)0x7fff001fed4e = t472;
    *(uint8_t*)0x7fff001fed4d = t473;
    *(uint8_t*)0x7fff001fed4c = t474;
    *(uint8_t*)0x7fff001fed4b = t475;
    *(uint8_t*)0x7fff001fed4a = t476;
    *(uint8_t*)0x7fff001fed49 = t477;
    *(uint64_t*)0x7fff001fed48 = v4682;

    // 0x1816c95b0: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t478;
    *(uint8_t*)0x7fff001fed8e = t479;
    *(uint8_t*)0x7fff001fed8d = t480;
    *(uint8_t*)0x7fff001fed8c = t481;
    *(uint8_t*)0x7fff001fed8b = t482;
    *(uint8_t*)0x7fff001fed8a = t483;
    *(uint8_t*)0x7fff001fed89 = t484;
    *(uint64_t*)0x7fff001fed88 = v4695;

    // 0x1816c95bf: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t485;
    *(uint8_t*)0x7fff001fed36 = t486;
    *(uint8_t*)0x7fff001fed35 = t487;
    *(uint8_t*)0x7fff001fed34 = t488;
    *(uint8_t*)0x7fff001fed33 = t489;
    *(uint8_t*)0x7fff001fed32 = t490;
    *(uint8_t*)0x7fff001fed31 = t491;
    *(uint64_t*)0x7fff001fed30 = v4708;

    // 0x1816c95ce: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t492;
    *(uint8_t*)0x7fff001fed2e = t493;
    *(uint8_t*)0x7fff001fed2d = t494;
    *(uint8_t*)0x7fff001fed2c = t495;
    *(uint8_t*)0x7fff001fed2b = t496;
    *(uint8_t*)0x7fff001fed2a = t497;
    *(uint8_t*)0x7fff001fed29 = t498;
    *(uint64_t*)0x7fff001fed28 = v4721;

    // 0x1816c95dd: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4734;

    // 0x1816c95e4: mov edx, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t499;

    // 0x1816c95ec: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda7 = t353;
    *(uint8_t*)0x7fff001feda6 = t354;
    *(uint8_t*)0x7fff001feda5 = t355;
    *(uint8_t*)0x7fff001feda4 = t500;
    *(uint32_t*)0x7fff001feda4 = v4747;

    // 0x1816c95fa: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4757;

    // 0x1816c9609: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4770;

    // 0x1816c9618: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4785;

    // 0x1816c9624: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4802;

    // 0x1816c964d: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4836;

    // 0x1816c96f1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xb;
    *(uint8_t*)0x7fff001fed06 = 0x19;
    *(uint8_t*)0x7fff001fed05 = 0x9a;
    *(uint8_t*)0x7fff001fed04 = 0x65;
    *(uint8_t*)0x7fff001fed03 = 0xf7;
    *(uint8_t*)0x7fff001fed02 = 0x8d;
    *(uint8_t*)0x7fff001fed01 = 0xac;
    *(uint64_t*)0x7fff001fed00 = v5033;

    // 0x1816c9724: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcc3ecff522a45737;

    // 0x1816c972b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5091;

    // 0x1816c9736: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5104;

    // 0x1816c973a: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1816c976b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5161;

    // 0x1816c9781: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x26;
    *(uint8_t*)0x7fff001fedbe = 0x41;
    *(uint8_t*)0x7fff001fedbd = 0x42;
    *(uint8_t*)0x7fff001fedbc = 0x3c;
    *(uint8_t*)0x7fff001fedbb = 0x3;
    *(uint8_t*)0x7fff001fedba = 0x14;
    *(uint8_t*)0x7fff001fedb9 = 0x7b;
    *(uint64_t*)0x7fff001fedb8 = v5187;

    // 0x1816c978c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5207;

    // 0x1816c97bf: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0xd2;

    // 0x1816c97d1: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x511504c986eeae01;

    // 0x1816c97d4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816c97db: mov ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t391;

    // 0x1816c97e6: movzx ecx, cl
    *(bytes<0>*)<sym> = t501;
    *(bytes<0>*)<sym> = t502;

    // 0x1816c97f0: and r10d, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x1816c9826: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t504;
    *(uint8_t*)0x7fff001fedc6 = t505;
    *(uint8_t*)0x7fff001fedc5 = t506;
    *(uint8_t*)0x7fff001fedc4 = t507;
    *(uint8_t*)0x7fff001fedc3 = t508;
    *(uint8_t*)0x7fff001fedc2 = t509;
    *(uint8_t*)0x7fff001fedc1 = t510;
    *(uint64_t*)0x7fff001fedc0 = v5392;

    // 0x1816c988d: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t511;
    *(uint8_t*)0x7fff001fedd6 = t512;
    *(uint8_t*)0x7fff001fedd5 = t513;
    *(uint8_t*)0x7fff001fedd4 = t514;
    *(uint8_t*)0x7fff001fedd3 = t515;
    *(uint8_t*)0x7fff001fedd2 = t516;
    *(uint8_t*)0x7fff001fedd1 = t517;
    *(uint64_t*)0x7fff001fedd0 = v5516;

    // 0x1816c9895: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t518;
    *(uint8_t*)0x7fff001fedae = t519;
    *(uint8_t*)0x7fff001fedad = t520;
    *(uint8_t*)0x7fff001fedac = t521;
    *(uint8_t*)0x7fff001fedab = t522;
    *(uint8_t*)0x7fff001fedaa = t523;
    *(uint8_t*)0x7fff001feda9 = t524;
    *(uint64_t*)0x7fff001feda8 = v5334;

    // 0x1816c98bb: movzx r9d, sil
    *(bytes<0>*)<sym> = t525;
    *(bytes<0>*)<sym> = t526;

    // 0x1816c98c3: and r9d, esi
    *(bytes<0>*)<sym> = t527;

    // 0x1816c990f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t528;
    *(uint8_t*)0x7fff001fee16 = t529;
    *(uint8_t*)0x7fff001fee15 = t530;
    *(uint8_t*)0x7fff001fee14 = t531;
    *(uint8_t*)0x7fff001fee13 = t532;
    *(uint8_t*)0x7fff001fee12 = t533;
    *(uint8_t*)0x7fff001fee11 = t534;
    *(uint64_t*)0x7fff001fee10 = v5688;

    // 0x1816c994b: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t535;
    *(uint8_t*)0x7fff001fee06 = t536;
    *(uint8_t*)0x7fff001fee05 = t537;
    *(uint8_t*)0x7fff001fee04 = t538;
    *(uint8_t*)0x7fff001fee03 = t539;
    *(uint8_t*)0x7fff001fee02 = t540;
    *(uint8_t*)0x7fff001fee01 = t541;
    *(uint64_t*)0x7fff001fee00 = v5784;

    // 0x1816c9963: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t542;
    *(uint8_t*)0x7fff001fede6 = t543;
    *(uint8_t*)0x7fff001fede5 = t544;
    *(uint8_t*)0x7fff001fede4 = t545;
    *(uint8_t*)0x7fff001fede3 = t546;
    *(uint8_t*)0x7fff001fede2 = t547;
    *(uint8_t*)0x7fff001fede1 = t548;
    *(uint64_t*)0x7fff001fede0 = v5778;

    // 0x1816c996a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t549;
    *(uint8_t*)0x7fff001fee1e = t550;
    *(uint8_t*)0x7fff001fee1d = t551;
    *(uint8_t*)0x7fff001fee1c = t552;
    *(uint8_t*)0x7fff001fee1b = t553;
    *(uint8_t*)0x7fff001fee1a = t554;
    *(uint8_t*)0x7fff001fee19 = t555;
    *(uint64_t*)0x7fff001fee18 = v5830;

    // 0x1816c996e: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5638;

    // 0x1816c9979: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t556;
    *(uint8_t*)0x7fff001fee0e = t557;
    *(uint8_t*)0x7fff001fee0d = t558;
    *(uint8_t*)0x7fff001fee0c = t559;
    *(uint8_t*)0x7fff001fee0b = t560;
    *(uint8_t*)0x7fff001fee0a = t561;
    *(uint8_t*)0x7fff001fee09 = t562;
    *(uint64_t*)0x7fff001fee08 = v5863;

    // 0x1816c9995: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5898;

    // 0x1816c9a19: cmp r10, rax
    *(bytes<0>*)<sym> = v6089;

    // 0x1816c9a1f: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1816c9a63: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t563;
    *(uint8_t*)0x7fff001fedde = t564;
    *(uint8_t*)0x7fff001feddd = t565;
    *(uint8_t*)0x7fff001feddc = t566;
    *(uint8_t*)0x7fff001feddb = t567;
    *(uint8_t*)0x7fff001fedda = t568;
    *(uint8_t*)0x7fff001fedd9 = t569;
    *(uint64_t*)0x7fff001fedd8 = v5721;

    // 0x1816c9ad4: cmp rbx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816c9aed: cmp rdx, r14
    *(bytes<0>*)<sym> = 0xfffffff81cf24942;

    // 0x1816c9af3: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816c9b98: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t570;
    *(uint8_t*)0x7fff001fee46 = t571;
    *(uint8_t*)0x7fff001fee45 = t572;
    *(uint8_t*)0x7fff001fee44 = t573;
    *(uint8_t*)0x7fff001fee43 = t574;
    *(uint8_t*)0x7fff001fee42 = t575;
    *(uint8_t*)0x7fff001fee41 = t576;
    *(uint64_t*)0x7fff001fee40 = v6548;

    // 0x1816c9ba0: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t577;
    *(uint8_t*)0x7fff001fee7e = t578;
    *(uint8_t*)0x7fff001fee7d = t579;
    *(uint8_t*)0x7fff001fee7c = t580;
    *(uint8_t*)0x7fff001fee7b = t581;
    *(uint8_t*)0x7fff001fee7a = t582;
    *(uint8_t*)0x7fff001fee79 = t583;
    *(uint64_t*)0x7fff001fee78 = v6561;

    // 0x1816c9ba9: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t584;
    *(uint8_t*)0x7fff001feebe = t585;
    *(uint8_t*)0x7fff001feebd = t586;
    *(uint8_t*)0x7fff001feebc = t587;
    *(uint8_t*)0x7fff001feebb = t588;
    *(uint8_t*)0x7fff001feeba = t589;
    *(uint8_t*)0x7fff001feeb9 = t590;
    *(uint64_t*)0x7fff001feeb8 = v6574;

    // 0x1816c9bae: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t591;
    *(uint8_t*)0x7fff001feec6 = t592;
    *(uint8_t*)0x7fff001feec5 = t593;
    *(uint8_t*)0x7fff001feec4 = t594;
    *(uint8_t*)0x7fff001feec3 = t595;
    *(uint8_t*)0x7fff001feec2 = t596;
    *(uint8_t*)0x7fff001feec1 = t597;
    *(uint64_t*)0x7fff001feec0 = v6025;

    // 0x1816c9bb6: mov qword ptr [r12 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t598;
    *(uint8_t*)0x7fff001feee6 = t599;
    *(uint8_t*)0x7fff001feee5 = t600;
    *(uint8_t*)0x7fff001feee4 = t601;
    *(uint8_t*)0x7fff001feee3 = t602;
    *(uint8_t*)0x7fff001feee2 = t603;
    *(uint8_t*)0x7fff001feee1 = t604;
    *(uint64_t*)0x7fff001feee0 = v6258;

    // 0x1816c9bbe: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t605;
    *(uint8_t*)0x7fff001feefe = t606;
    *(uint8_t*)0x7fff001feefd = t607;
    *(uint8_t*)0x7fff001feefc = t608;
    *(uint8_t*)0x7fff001feefb = t609;
    *(uint8_t*)0x7fff001feefa = t610;
    *(uint8_t*)0x7fff001feef9 = t611;
    *(uint64_t*)0x7fff001feef8 = v6428;

    // 0x1816c9bc6: mov qword ptr [r12 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = t612;
    *(uint8_t*)0x7fff001fef06 = t613;
    *(uint8_t*)0x7fff001fef05 = t614;
    *(uint8_t*)0x7fff001fef04 = t615;
    *(uint8_t*)0x7fff001fef03 = t616;
    *(uint8_t*)0x7fff001fef02 = t617;
    *(uint8_t*)0x7fff001fef01 = t618;
    *(uint64_t*)0x7fff001fef00 = v6484;

    // 0x1816c9bd6: movzx edx, dl
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x1816c9bf4: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t621;
    *(uint8_t*)0x7fff001fef0e = t622;
    *(uint8_t*)0x7fff001fef0d = t623;
    *(uint8_t*)0x7fff001fef0c = t624;
    *(uint8_t*)0x7fff001fef0b = t625;
    *(uint8_t*)0x7fff001fef0a = t626;
    *(uint8_t*)0x7fff001fef09 = t627;
    *(uint64_t*)0x7fff001fef08 = v6674;

    // 0x1816c9c4b: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t628;
    *(uint8_t*)0x7fff001fef3e = t629;
    *(uint8_t*)0x7fff001fef3d = t630;
    *(uint8_t*)0x7fff001fef3c = t631;
    *(uint8_t*)0x7fff001fef3b = t632;
    *(uint8_t*)0x7fff001fef3a = t633;
    *(uint8_t*)0x7fff001fef39 = t634;
    *(uint64_t*)0x7fff001fef38 = v6775;

    // 0x1816c9c7e: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t635;
    *(uint8_t*)0x7fff001fef7e = t636;
    *(uint8_t*)0x7fff001fef7d = t637;
    *(uint8_t*)0x7fff001fef7c = t638;
    *(uint8_t*)0x7fff001fef7b = t639;
    *(uint8_t*)0x7fff001fef7a = t640;
    *(uint8_t*)0x7fff001fef79 = t641;
    *(uint64_t*)0x7fff001fef78 = v6837;

    // 0x1816c9cac: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v6879;

    // 0x1816c9cb4: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v6866;

    // 0x1816c9cea: imul edx, edi
    *(bytes<0>*)<sym> = t642;

    // 0x1816c9d61: imul r9d, edi
    *(bytes<0>*)<sym> = t643;

    // 0x1816c9d90: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t644;
    *(uint8_t*)0x7fff001fefb6 = t645;
    *(uint8_t*)0x7fff001fefb5 = t646;
    *(uint8_t*)0x7fff001fefb4 = t647;
    *(uint8_t*)0x7fff001fefb3 = t648;
    *(uint8_t*)0x7fff001fefb2 = t649;
    *(uint8_t*)0x7fff001fefb1 = t650;
    *(uint64_t*)0x7fff001fefb0 = v7131;

    // 0x1816c9dbe: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7173;

    // 0x1816c9dc6: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7160;

    // 0x1816c9e0b: mov qword ptr [r12 + 0x190], rdx
    *(uint8_t*)0x7fff001fefd7 = t651;
    *(uint8_t*)0x7fff001fefd6 = t652;
    *(uint8_t*)0x7fff001fefd5 = t653;
    *(uint8_t*)0x7fff001fefd4 = t654;
    *(uint8_t*)0x7fff001fefd3 = t655;
    *(uint8_t*)0x7fff001fefd2 = t656;
    *(uint8_t*)0x7fff001fefd1 = t657;
    *(uint64_t*)0x7fff001fefd0 = v7277;

    // 0x1816c9ea0: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t658;
    *(uint8_t*)0x7fff001fefde = t659;
    *(uint8_t*)0x7fff001fefdd = t660;
    *(uint8_t*)0x7fff001fefdc = t661;
    *(uint8_t*)0x7fff001fefdb = t662;
    *(uint8_t*)0x7fff001fefda = t663;
    *(uint8_t*)0x7fff001fefd9 = t664;
    *(uint64_t*)0x7fff001fefd8 = v7440;

    // 0x1816c9edb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t665;
    *(uint8_t*)0x7fff001fefe6 = t666;
    *(uint8_t*)0x7fff001fefe5 = t667;
    *(uint8_t*)0x7fff001fefe4 = t668;
    *(uint8_t*)0x7fff001fefe3 = t669;
    *(uint8_t*)0x7fff001fefe2 = t670;
    *(uint8_t*)0x7fff001fefe1 = t671;
    *(uint64_t*)0x7fff001fefe0 = v7495;

    // 0x1803d7328: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x1803d732d;

    // 0x1803d7335: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x1803d733a;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t672;
    *(uint8_t*)0x7fff001feff6 = t673;
    *(uint8_t*)0x7fff001feff5 = t674;
    *(uint8_t*)0x7fff001feff4 = t675;
    *(uint8_t*)0x7fff001feff3 = t676;
    *(uint8_t*)0x7fff001feff2 = t677;
    *(uint8_t*)0x7fff001feff1 = t678;
    *(uint64_t*)0x7fff001feff0 = v7762;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t679;
    *(uint8_t*)0x7fff001fefee = t680;
    *(uint8_t*)0x7fff001fefed = t681;
    *(uint8_t*)0x7fff001fefec = t682;
    *(uint8_t*)0x7fff001fefeb = t683;
    *(uint8_t*)0x7fff001fefea = t684;
    *(uint8_t*)0x7fff001fefe9 = t685;
    *(uint64_t*)0x7fff001fefe8 = v7720;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t686;
    *(uint8_t*)0x7fff001fefe6 = t687;
    *(uint8_t*)0x7fff001fefe5 = t688;
    *(uint8_t*)0x7fff001fefe4 = t689;
    *(uint8_t*)0x7fff001fefe3 = t690;
    *(uint8_t*)0x7fff001fefe2 = t691;
    *(uint8_t*)0x7fff001fefe1 = t692;
    *(uint64_t*)0x7fff001fefe0 = v7754;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t693;
```
