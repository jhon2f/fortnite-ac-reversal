# Devirtualized pseudocode — chain bdll_1803d8572

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d8572` |
| seed | `0x942d4a8707a53836` |
| insns_emulated | `4000` |
| expected_insns | `1879` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfa543acb8be4d6c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1777 |
| raw mem_writes | 5883 |
| stmts after lifting | 7660 |
| constant-only writes before fold | 5999 |
| constant-only writes after fold  | 5999 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 5119 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xd5ceabe855fa479
   rcx = 0xd5ceabe855fa479
   rdx = 0x40
   r12 = 0x600000000400
   r13 = 0x40
   rsp = 0x7fff001feff8
   rip = 0xfa543acb8be4d6c2
```

## CSE common sub-expressions

```
    t1 = (v3166 - v3127)
    t2 = (v3178 - v3159)
    t3 = (v3188 + v3180)
    t4 = (v3159 + v3168)
    t5 = (v3170 - v3235)
    t6 = (v3263 + v3255)
    t7 = (v3235 + v3168)
    t8 = (v3330 + v3168)
    t9 = (v3338 - v3321)
   t10 = (v3851 - v3853)
   t11 = (v3863 >> 0x21)
   t12 = (v3900 - v3142)
   t13 = (v3913 & v3891)
   t14 = zext<?>(v3936)
   t15 = zext<?>(v3953)
   t16 = zext<?>(v3962)
   t17 = (v3971 >> 0x3f)
   t18 = zext<?>(v3987)
   t19 = zext<?>(v3990)
   t20 = zext<?>(v4000)
   t21 = zext<?>(v4008)
   t22 = concat(extract<63:8>(v3973), (extract<7:0>(v3973) ^ extract<7:0>(v4008)))
   t23 = concat(extract<63:8>(v3973), ((extract<7:0>(v3973) ^ extract<7:0>(v4008)) & extract<7:0>(v3990)))
   t24 = (v3963 << 0x21)
   t25 = (v4030 | v3921)
   t26 = (v4046 ^ v4044)
   t27 = (v4048 * v4044)
   t28 = (v4059 >> 0x3c)
   t29 = (v4068 >> 0x20)
   t30 = (v4070 >> (zext<64>(extract<7:0>(v4061)) & 0x3f))
   t31 = concat(extract<63:8>(v3973), (((extract<7:0>(v3973) ^ extract<7:0>(v4008)) & extract<7:0>(v3990)) ^ extract<7:0>(v4008)))
   t32 = (v4077 ^ v4055)
   t33 = (v4091 * v4044)
   t34 = (v4104 ^ v4102)
   t35 = (v4106 * v4102)
   t36 = (v4117 >> 0x3c)
   t37 = (v4126 >> 0x20)
   t38 = (v4128 >> (zext<64>(extract<7:0>(v4119)) & 0x3f))
   t39 = (v4135 ^ v4113)
   t40 = (v4142 * v4102)
   t41 = (v4149 ^ v4098)
   t42 = (v4160 ^ v4153)
   t43 = (v4182 ^ v4180)
   t44 = (v4184 * v4180)
   t45 = (v4195 >> 0x3c)
   t46 = (v4204 >> 0x20)
   t47 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t48 = (v4213 ^ v4191)
   t49 = (v4220 * v4180)
   t50 = (v4227 ^ v4098)
   t51 = (v4238 ^ v4231)
   t52 = (v4240 | v4162)
   t53 = concat(0x0, ((v4270 == 1) ? 0x1 : 0x0))
   t54 = (v4037 ^ v4274)
   t55 = (v4276 * v4274)
   t56 = (v4287 >> 0x3c)
   t57 = (v4296 >> 0x20)
   t58 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t59 = (v4305 ^ v4283)
   t60 = (v4312 * v4274)
   t61 = (v4319 ^ v4098)
   t62 = (v4330 ^ v4323)
   t63 = concat(0x0, ((v4337 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v4354)
   t65 = zext<?>(v4363)
   t66 = (v4355 | v4364)
   t67 = (v3855 * v4377)
   t68 = (v3330 + v3853)
   t69 = (v4390 - v3321)
   t70 = (v4398 + v4384)
   t71 = (v4406 - v3847)
   t72 = (v4422 + v3847)
   t73 = (v5000 | v4991)
   t74 = (v5002 * v4468)
   t75 = (v5011 + v4458)
   t76 = (v5149 * v4998)
   t77 = (v5157 + v5141)
   t78 = (v5361 * v4998)
   t79 = (v5380 + v5353)
   t80 = -(v5409)
   t81 = (v5411 & v5242)
   t82 = -(v5205)
   t83 = (v5205 >> 0x21)
   t84 = zext<?>(v5453)
   t85 = zext<?>(v5462)
   t86 = (v5428 & v5242)
   t87 = zext<?>(v5488)
   t88 = (v5489 << 0x21)
   t89 = (v5499 | v5471)
   t90 = zext<?>(v5562)
   t91 = zext<?>(v5570)
   t92 = (v5506 - v5585)
   t93 = (v5595 + v5585)
   t94 = (v5718 * v4998)
   t95 = (v5742 + v5750)
   t96 = (v5754 - v5618)
   t97 = (v5770 + v5762)
   t98 = (v6171 >>a 0x37)
   t99 = (v6192 >> 0x21)
  t100 = (0x1 + v6173)
  t101 = (v6201 & v6216)
  t102 = zext<?>(v6244)
  t103 = zext<?>(v6247)
  t104 = (v6248 << 0x21)
  t105 = (v6267 | v6218)
  t106 = (v6274 - v6180)
  t107 = (v6300 + v6184)
  t108 = (v6304 - v6150)
  t109 = (v6441 * v6406)
  t110 = (v6452 + v6448)
  t111 = (v6460 - v6468)
  t112 = (v6480 + v6472)
  t113 = (v7215 >> 0x22)
  t114 = zext<?>(v7224)
  t115 = (v7246 >> 0x1)
  t116 = (v7255 & v7257)
  t117 = (v7248 + v6203)
  t118 = (v7266 & v7257)
  t119 = concat(0x0, (((~(v7321) & ~(v7325)) == 1) ? 0x1 : 0x0))
  t120 = (v7248 + v7290)
  t121 = (v7359 + 0x1)
  t122 = (v7361 & v7310)
  t123 = zext<?>(v7396)
  t124 = zext<?>(v7410)
  t125 = zext<?>(v7434)
  t126 = zext<?>(v7443)
  t127 = zext<?>(v7451)
  t128 = concat(extract<63:8>(v7461), (extract<7:0>(v5570) ^ extract<7:0>(v7451)))
  t129 = concat(0x0, ((v7482 == 0) ? 0x1 : 0x0))
  t130 = zext<?>(v7486)
  t131 = zext<?>(v7489)
  t132 = zext<?>(v7498)
  t133 = zext<?>(v7507)
  t134 = zext<?>(v7516)
  t135 = zext<?>(v7524)
  t136 = zext<?>(v7532)
  t137 = concat(extract<63:8>(v7461), ((extract<7:0>(v5570) ^ extract<7:0>(v7451)) & extract<7:0>(v7532)))
  t138 = concat(extract<63:8>(v7461), (((extract<7:0>(v5570) ^ extract<7:0>(v7451)) & extract<7:0>(v7532)) ^ extract<7:0>(v7451)))
  t139 = (v7554 << 0x21)
  t140 = (v7556 | v7383)
  t141 = (v7572 ^ v7570)
  t142 = (v7576 * v7570)
  t143 = (v7587 >> 0x3c)
  t144 = (v7596 >> 0x20)
  t145 = (v7598 >> (zext<64>(extract<7:0>(v7589)) & 0x3f))
  t146 = (v7614 ^ v7612)
  t147 = (v7616 * v7612)
  t148 = (v7627 >> 0x3c)
  t149 = (v7636 >> 0x20)
  t150 = (v7638 >> (zext<64>(extract<7:0>(v7629)) & 0x3f))
  t151 = (v7605 ^ v7583)
  t152 = (v7652 * v7570)
  t153 = (v7645 ^ v7623)
  t154 = (v7663 * v7612)
  t155 = (v7670 ^ v7659)
  t156 = (v7681 ^ v7674)
  t157 = (v7703 ^ v7690)
  t158 = (v7705 * v7690)
  t159 = (v7716 >> 0x3c)
  t160 = (v7725 >> 0x20)
  t161 = (v7727 >> (zext<64>(extract<7:0>(v7718)) & 0x3f))
  t162 = (v7734 ^ v7712)
  t163 = (v7741 * v7690)
  t164 = (v7748 ^ v7659)
  t165 = (v7759 ^ v7752)
  t166 = (v7770 ^ v7768)
  t167 = (v7772 * v7768)
  t168 = (v7783 >> 0x3c)
  t169 = (v7792 >> 0x20)
  t170 = (v7794 >> (zext<64>(extract<7:0>(v7785)) & 0x3f))
  t171 = (v7761 | v7683)
  t172 = (v7801 ^ v7779)
  t173 = (v7815 * v7768)
  t174 = (v7822 ^ v7659)
  t175 = (v7833 ^ v7826)
  t176 = (v7835 | v7808)
  t177 = concat(extract<63:8>(v7461), ~((((extract<7:0>(v5570) ^ extract<7:0>(v7451)) & extract<7:0>(v7532)) ^ extract<7:0>(v7451))))
  t178 = concat(extract<63:8>(v7659), ((v7847 == 0) ? 0x1 : 0x0))
  t179 = concat(extract<63:8>(v7659), (((v7847 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5570) ^ extract<7:0>(v7451)) & extract<7:0>(v7532)) ^ extract<7:0>(v7451)))))
  t180 = concat(extract<63:8>(v7459), (extract<7:0>(v5570) ^ (((v7847 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5570) ^ extract<7:0>(v7451)) & extract<7:0>(v7532)) ^ extract<7:0>(v7451))))))
  t181 = concat(extract<63:8>(v7459), ((extract<7:0>(v5570) ^ (((v7847 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5570) ^ extract<7:0>(v7451)) & extract<7:0>(v7532)) ^ extract<7:0>(v7451))))) & extract<7:0>(v7532)))
  t182 = (v7878 ^ v7874)
  t183 = (v7880 * v7874)
  t184 = (v7891 >> 0x3c)
  t185 = (v7900 >> 0x20)
  t186 = (v7902 >> (zext<64>(extract<7:0>(v7893)) & 0x3f))
  t187 = (v7918 ^ v7916)
  t188 = (v7920 * v7916)
  t189 = (v7931 >> 0x3c)
  t190 = (v7940 >> 0x20)
  t191 = (v7942 >> (zext<64>(extract<7:0>(v7933)) & 0x3f))
  t192 = (v7909 ^ v7887)
  t193 = (v7956 * v7874)
  t194 = (v7949 ^ v7927)
  t195 = (v7967 * v7916)
  t196 = (v7963 ^ v7974)
  t197 = (v7985 ^ v7978)
  t198 = (v7996 ^ v7994)
  t199 = (v7998 * v7994)
  t200 = (v8009 >> 0x3c)
  t201 = (v8018 >> 0x20)
  t202 = (v8020 >> (zext<64>(extract<7:0>(v8011)) & 0x3f))
  t203 = (v8027 ^ v8005)
  t204 = (v8034 * v7994)
  t205 = (v8041 ^ v7974)
  t206 = (v8052 ^ v8045)
  t207 = (v8063 ^ v8061)
  t208 = (v8065 * v8061)
  t209 = (v8076 >> 0x3c)
  t210 = (v8085 >> 0x20)
  t211 = (v8087 >> (zext<64>(extract<7:0>(v8078)) & 0x3f))
  t212 = (v8054 | v7987)
  t213 = (v8094 ^ v8072)
  t214 = (v8108 * v8061)
  t215 = (v8115 ^ v7974)
  t216 = (v8126 ^ v8119)
  t217 = concat(extract<63:8>(v7459), (((extract<7:0>(v5570) ^ (((v7847 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5570) ^ extract<7:0>(v7451)) & extract<7:0>(v7532)) ^ extract<7:0>(v7451))))) & extract<7:0>(v7532)) ^ (((v7847 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5570) ^ extract<7:0>(v7451)) & extract<7:0>(v7532)) ^ extract<7:0>(v7451))))))
  t218 = zext<?>(v8143)
  t219 = (v8128 | v8101)
  t220 = concat(0x0, ((v8222 == 1) ? 0x1 : 0x0))
  t221 = (v7876 ^ v8252)
  t222 = (v8254 * v8252)
  t223 = (v8265 >> 0x3c)
  t224 = (v8274 >> 0x20)
  t225 = (v8276 >> (zext<64>(extract<7:0>(v8267)) & 0x3f))
  t226 = (v8283 ^ v8261)
  t227 = (v8290 * v8252)
  t228 = (v8297 ^ v7974)
  t229 = (v8301 - v7096)
  t230 = (v8340 + v8332)
  t231 = (v8418 - v8411)
  t232 = (v8428 + v8420)
  t233 = (v8591 * v8593)
  t234 = (v8593 + v8583)
  t235 = (v8595 + v8583)
  t236 = (v8583 + v8652)
  t237 = (v8654 - v8640)
  t238 = (v8644 - v8640)
  t239 = (v8599 - v8640)
  t240 = (v8640 + v8573)
  t241 = (v8753 + v8745)
  t242 = (v8838 * v8840)
  t243 = (v8917 - v8905)
  t244 = (v9044 * v3008)
  t245 = (v10328 - v10322)
  t246 = zext<?>(v10361)
  t247 = (v10381 - 0x1)
  t248 = (v10383 & v10390)
  t249 = zext<?>(v10409)
  t250 = zext<?>(v10418)
  t251 = zext<?>(v10426)
  t252 = zext<?>(v10436)
  t253 = zext<?>(v10444)
  t254 = zext<?>(v10456)
  t255 = zext<?>(v10464)
  t256 = zext<?>(v10472)
  t257 = concat(extract<63:8>(v10480), (extract<7:0>(v10426) ^ extract<7:0>(v10444)))
  t258 = (v10506 >> 0x33)
  t259 = (v10517 ^ v10515)
  t260 = (v10519 * v10515)
  t261 = (v10530 >> 0x3c)
  t262 = (v10539 >> 0x20)
  t263 = (v10541 >> (zext<64>(extract<7:0>(v10532)) & 0x3f))
  t264 = concat(extract<63:8>(v10480), ((extract<7:0>(v10426) ^ extract<7:0>(v10444)) & extract<7:0>(v10472)))
  t265 = concat(extract<63:8>(v10480), (((extract<7:0>(v10426) ^ extract<7:0>(v10444)) & extract<7:0>(v10472)) ^ extract<7:0>(v10426)))
  t266 = (v10548 ^ v10526)
  t267 = (v10569 * v10515)
  t268 = (v10582 ^ v10580)
  t269 = (v10584 * v10580)
  t270 = (v10595 >> 0x3c)
  t271 = (v10604 >> 0x20)
  t272 = (v10606 >> (zext<64>(extract<7:0>(v10597)) & 0x3f))
  t273 = (v10613 ^ v10591)
  t274 = (v10620 * v10580)
  t275 = (v10576 ^ v10627)
  t276 = (v10640 ^ v10638)
  t277 = (v10642 * v10638)
  t278 = (v10653 >> 0x3c)
  t279 = (v10662 >> 0x20)
  t280 = (v10664 >> (zext<64>(extract<7:0>(v10655)) & 0x3f))
  t281 = (v10678 ^ v10631)
  t282 = (v10671 ^ v10649)
  t283 = (v10687 * v10638)
  t284 = (v10694 ^ v10627)
  t285 = (v10707 ^ v10705)
  t286 = (v10709 * v10705)
  t287 = (v10720 >> 0x3c)
  t288 = (v10729 >> 0x20)
  t289 = (v10731 >> (zext<64>(extract<7:0>(v10722)) & 0x3f))
  t290 = (v10745 ^ v10698)
  t291 = (v10747 | v10680)
  t292 = (v10738 ^ v10716)
  t293 = (v10761 * v10705)
  t294 = (v10768 ^ v10627)
  t295 = (v10779 ^ v10772)
  t296 = concat(extract<63:8>(v10480), ((((extract<7:0>(v10426) ^ extract<7:0>(v10444)) & extract<7:0>(v10472)) ^ extract<7:0>(v10426)) ^ 0x1))
  t297 = (v10781 | v10754)
  t298 = concat(extract<63:8>(v10754), ((v10800 == 0) ? 0x1 : 0x0))
  t299 = concat(extract<63:8>(v10754), (((v10800 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v10426) ^ extract<7:0>(v10444)) & extract<7:0>(v10472)) ^ extract<7:0>(v10426)) ^ 0x1)))
  t300 = concat(extract<63:8>(v10445), (extract<7:0>(v10444) ^ (((v10800 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v10426) ^ extract<7:0>(v10444)) & extract<7:0>(v10472)) ^ extract<7:0>(v10426)) ^ 0x1))))
  t301 = concat(extract<63:8>(v10445), ((extract<7:0>(v10444) ^ (((v10800 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v10426) ^ extract<7:0>(v10444)) & extract<7:0>(v10472)) ^ extract<7:0>(v10426)) ^ 0x1))) & extract<7:0>(v10472)))
  t302 = concat(extract<63:8>(v10445), (((extract<7:0>(v10444) ^ (((v10800 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v10426) ^ extract<7:0>(v10444)) & extract<7:0>(v10472)) ^ extract<7:0>(v10426)) ^ 0x1))) & extract<7:0>(v10472)) ^ (((v10800 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v10426) ^ extract<7:0>(v10444)) & extract<7:0>(v10472)) ^ extract<7:0>(v10426)) ^ 0x1))))
  t303 = zext<?>(v10833)
  t304 = zext<?>(v10838)
  t305 = zext<?>(v10843)
  t306 = zext<?>(v10856)
  t307 = zext<?>(v10864)
  t308 = zext<?>(v10876)
  t309 = zext<?>(v10886)
  t310 = zext<?>(v10894)
  t311 = (v10902 >> 0x20)
  t312 = zext<?>(v10913)
  t313 = (v10916 >> 0x20)
  t314 = zext<?>(v10927)
  t315 = zext<?>(v10930)
  t316 = zext<?>(v10939)
  t317 = zext<?>(v10944)
  t318 = zext<?>(v10953)
  t319 = zext<?>(v10961)
  t320 = zext<?>(v10969)
  t321 = zext<?>(v10977)
  t322 = zext<?>(v10985)
  t323 = zext<?>(v10993)
  t324 = zext<?>(v11001)
  t325 = (v11002 << 0x20)
  t326 = (v10895 | v11009)
  t327 = (v11035 - v11027)
  t328 = -(v11286)
  t329 = (v11298 + v11332)
  t330 = -(v11332)
  t331 = (v11582 * v11584)
  t332 = (v11611 - v11607)
  t333 = (v11590 - v11607)
  t334 = (v11677 | v4162)
  t335 = (v11679 | v4240)
  t336 = concat(extract<63:8>(v11824), ~(v4362))
  t337 = concat(0x0, ((v11700 == 0) ? 0x1 : 0x0))
  t338 = concat(0x0, (((v11700 == 0) ? 0x1 : 0x0) & ~(v4362)))
  t339 = zext<?>(v11838)
  t340 = (v11839 | v11688)
  t341 = (v11848 * v11841)
  t342 = (v11854 + v11850)
  t343 = (v11856 * v3073)
  t344 = (v11966 - v10303)
  t345 = (v11016 - v11988)
  t346 = (v12099 - v12097)
  t347 = (v10834 * v12101)
  t348 = (v12109 + v12097)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2050)
  t357 = extract<55:48>(v2050)
  t358 = extract<47:40>(v2050)
  t359 = extract<39:32>(v2050)
  t360 = extract<31:24>(v2050)
  t361 = extract<23:16>(v2050)
  t362 = extract<15:8>(v2050)
  t363 = extract<63:56>(v2056)
  t364 = extract<55:48>(v2056)
  t365 = extract<47:40>(v2056)
  t366 = extract<39:32>(v2056)
  t367 = extract<31:24>(v2056)
  t368 = extract<23:16>(v2056)
  t369 = extract<15:8>(v2056)
  t370 = extract<63:56>(v2048)
  t371 = extract<55:48>(v2048)
  t372 = extract<47:40>(v2048)
  t373 = extract<39:32>(v2048)
  t374 = extract<31:24>(v2048)
  t375 = extract<23:16>(v2048)
  t376 = extract<15:8>(v2048)
  t377 = extract<63:56>(v2049)
  t378 = extract<55:48>(v2049)
  t379 = extract<47:40>(v2049)
  t380 = extract<39:32>(v2049)
  t381 = extract<31:24>(v2049)
  t382 = extract<23:16>(v2049)
  t383 = extract<15:8>(v2049)
  t384 = extract<63:56>(v2055)
  t385 = extract<55:48>(v2055)
  t386 = extract<47:40>(v2055)
  t387 = extract<39:32>(v2055)
  t388 = extract<31:24>(v2055)
  t389 = extract<23:16>(v2055)
  t390 = extract<15:8>(v2055)
  t391 = extract<63:56>(v2054)
  t392 = extract<55:48>(v2054)
  t393 = extract<47:40>(v2054)
  t394 = extract<39:32>(v2054)
  t395 = extract<31:24>(v2054)
  t396 = extract<23:16>(v2054)
  t397 = extract<15:8>(v2054)
  t398 = extract<63:56>(v2051)
  t399 = extract<55:48>(v2051)
  t400 = extract<47:40>(v2051)
  t401 = extract<39:32>(v2051)
  t402 = extract<31:24>(v2051)
  t403 = extract<23:16>(v2051)
  t404 = extract<15:8>(v2051)
  t405 = extract<63:56>(v2247)
  t406 = extract<55:48>(v2247)
  t407 = extract<47:40>(v2247)
  t408 = extract<39:32>(v2247)
  t409 = extract<31:24>(v2247)
  t410 = extract<23:16>(v2247)
  t411 = extract<15:8>(v2247)
  t412 = extract<63:56>(v2058)
  t413 = extract<55:48>(v2058)
  t414 = extract<47:40>(v2058)
  t415 = extract<39:32>(v2058)
  t416 = extract<31:24>(v2058)
  t417 = extract<23:16>(v2058)
  t418 = extract<15:8>(v2058)
  t419 = extract<63:56>(v2053)
  t420 = extract<55:48>(v2053)
  t421 = extract<47:40>(v2053)
  t422 = extract<39:32>(v2053)
  t423 = extract<31:24>(v2053)
  t424 = extract<23:16>(v2053)
  t425 = extract<15:8>(v2053)
  t426 = extract<63:56>(v2057)
  t427 = extract<55:48>(v2057)
  t428 = extract<47:40>(v2057)
  t429 = extract<39:32>(v2057)
  t430 = extract<31:24>(v2057)
  t431 = extract<23:16>(v2057)
  t432 = extract<15:8>(v2057)
  t433 = extract<63:56>(v2818)
  t434 = extract<55:48>(v2818)
  t435 = extract<47:40>(v2818)
  t436 = extract<39:32>(v2818)
  t437 = extract<31:24>(v2818)
  t438 = extract<23:16>(v2818)
  t439 = extract<15:8>(v2818)
  t440 = extract<63:56>(v2831)
  t441 = extract<55:48>(v2831)
  t442 = extract<47:40>(v2831)
  t443 = extract<39:32>(v2831)
  t444 = extract<31:24>(v2831)
  t445 = extract<23:16>(v2831)
  t446 = extract<15:8>(v2831)
  t447 = extract<63:56>(v2953)
  t448 = extract<55:48>(v2953)
  t449 = extract<47:40>(v2953)
  t450 = extract<39:32>(v2953)
  t451 = extract<31:24>(v2953)
  t452 = extract<23:16>(v2953)
  t453 = extract<15:8>(v2953)
  t454 = extract<63:56>(v3008)
  t455 = extract<55:48>(v3008)
  t456 = extract<47:40>(v3008)
  t457 = extract<39:32>(v3008)
  t458 = extract<31:24>(v3008)
  t459 = extract<23:16>(v3008)
  t460 = extract<15:8>(v3008)
  t461 = extract<63:56>(v3034)
  t462 = extract<55:48>(v3034)
  t463 = extract<47:40>(v3034)
  t464 = extract<39:32>(v3034)
  t465 = extract<31:24>(v3034)
  t466 = extract<23:16>(v3034)
  t467 = extract<15:8>(v3034)
  t468 = extract<63:56>(v3047)
  t469 = extract<55:48>(v3047)
  t470 = extract<47:40>(v3047)
  t471 = extract<39:32>(v3047)
  t472 = extract<31:24>(v3047)
  t473 = extract<23:16>(v3047)
  t474 = extract<15:8>(v3047)
  t475 = extract<63:56>(v3060)
  t476 = extract<55:48>(v3060)
  t477 = extract<47:40>(v3060)
  t478 = extract<39:32>(v3060)
  t479 = extract<31:24>(v3060)
  t480 = extract<23:16>(v3060)
  t481 = extract<15:8>(v3060)
  t482 = extract<63:56>(v3088)
  t483 = extract<55:48>(v3088)
  t484 = extract<47:40>(v3088)
  t485 = extract<39:32>(v3088)
  t486 = extract<31:24>(v3088)
  t487 = extract<23:16>(v3088)
  t488 = extract<15:8>(v3088)
  t489 = extract<63:56>(v3101)
  t490 = extract<55:48>(v3101)
  t491 = extract<47:40>(v3101)
  t492 = extract<39:32>(v3101)
  t493 = extract<31:24>(v3101)
  t494 = extract<23:16>(v3101)
  t495 = extract<15:8>(v3101)
  t496 = extract<63:56>(v3168)
  t497 = extract<55:48>(v3168)
  t498 = extract<47:40>(v3168)
  t499 = extract<39:32>(v3168)
  t500 = extract<31:24>(v3168)
  t501 = extract<23:16>(v3168)
  t502 = extract<15:8>(v3168)
  t503 = extract<63:56>(v3073)
  t504 = extract<55:48>(v3073)
  t505 = extract<47:40>(v3073)
  t506 = extract<39:32>(v3073)
  t507 = extract<31:24>(v3073)
  t508 = extract<23:16>(v3073)
  t509 = extract<15:8>(v3073)
  t510 = (v3921 - v3893)
  t511 = (extract<31:0>(v3865) + zext<?>(v3930))
  t512 = (v3936 + 0xffffffff)
  t513 = (v3953 - 0x760ced3b)
  t514 = extract<31:0>(v3973)
  t515 = (v3987 ^ 0x1)
  t516 = (v3962 >> 0x1e)
  t517 = (v4000 & 0x1)
  t518 = extract<63:56>(v4162)
  t519 = extract<55:48>(v4162)
  t520 = extract<47:40>(v4162)
  t521 = extract<39:32>(v4162)
  t522 = extract<31:24>(v4162)
  t523 = extract<23:16>(v4162)
  t524 = extract<15:8>(v4162)
  t525 = extract<63:56>(v4240)
  t526 = extract<55:48>(v4240)
  t527 = extract<47:40>(v4240)
  t528 = extract<39:32>(v4240)
  t529 = extract<31:24>(v4240)
  t530 = extract<23:16>(v4240)
  t531 = extract<15:8>(v4240)
  t532 = extract<63:56>(v4332)
  t533 = extract<55:48>(v4332)
  t534 = extract<47:40>(v4332)
  t535 = extract<39:32>(v4332)
  t536 = extract<31:24>(v4332)
  t537 = extract<23:16>(v4332)
  t538 = extract<15:8>(v4332)
  t539 = (extract<31:0>(v4352) & extract<31:0>(v4272))
  t540 = (((extract<7:0>(v3973) ^ extract<7:0>(v4008)) & extract<7:0>(v3990)) ^ extract<7:0>(v4008))
  t541 = zext<?>(v4362)
  t542 = extract<63:56>(v4364)
  t543 = extract<55:48>(v4364)
  t544 = extract<47:40>(v4364)
  t545 = extract<39:32>(v4364)
  t546 = extract<31:24>(v4363)
  t547 = extract<23:16>(v4363)
  t548 = extract<15:8>(v4363)
  t549 = extract<63:56>(v5221)
  t550 = extract<55:48>(v5221)
  t551 = extract<47:40>(v5221)
  t552 = extract<39:32>(v5221)
  t553 = extract<31:24>(v5221)
  t554 = extract<23:16>(v5221)
  t555 = extract<15:8>(v5221)
  t556 = extract<63:56>(v4998)
  t557 = extract<55:48>(v4998)
  t558 = extract<47:40>(v4998)
  t559 = extract<39:32>(v4998)
  t560 = extract<31:24>(v4998)
  t561 = extract<23:16>(v4998)
  t562 = extract<15:8>(v4998)
  t563 = (v5419 - 0x1)
  t564 = (0xffffffff + zext<?>(v5445))
  t565 = (v5453 - extract<31:0>(v5436))
  t566 = (v5471 - v5419)
  t567 = (v5462 + zext<?>(v5482))
  t568 = extract<63:56>(v5506)
  t569 = extract<55:48>(v5506)
  t570 = extract<47:40>(v5506)
  t571 = extract<39:32>(v5506)
  t572 = extract<31:24>(v5506)
  t573 = extract<23:16>(v5506)
  t574 = extract<15:8>(v5506)
  t575 = (v5488 >> 0x1e)
  t576 = (v5562 & 0x1)
  t577 = extract<31:24>(v5570)
  t578 = extract<23:16>(v5570)
  t579 = extract<15:8>(v5570)
  t580 = extract<63:56>(v5599)
  t581 = extract<55:48>(v5599)
  t582 = extract<47:40>(v5599)
  t583 = extract<39:32>(v5599)
  t584 = extract<31:24>(v5599)
  t585 = extract<23:16>(v5599)
  t586 = extract<15:8>(v5599)
  t587 = extract<31:24>(v5917)
  t588 = extract<23:16>(v5917)
  t589 = extract<15:8>(v5917)
  t590 = extract<31:0>(v5917)
  t591 = extract<63:56>(v5944)
  t592 = extract<55:48>(v5944)
  t593 = extract<47:40>(v5944)
  t594 = extract<39:32>(v5944)
  t595 = extract<31:24>(v5944)
  t596 = extract<23:16>(v5944)
  t597 = extract<15:8>(v5944)
  t598 = extract<63:56>(v6201)
  t599 = extract<55:48>(v6201)
  t600 = extract<47:40>(v6201)
  t601 = extract<39:32>(v6201)
  t602 = extract<31:24>(v6201)
  t603 = extract<23:16>(v6201)
  t604 = extract<15:8>(v6201)
  t605 = extract<63:56>(v6218)
  t606 = extract<55:48>(v6218)
  t607 = extract<47:40>(v6218)
  t608 = extract<39:32>(v6218)
  t609 = extract<31:24>(v6218)
  t610 = extract<23:16>(v6218)
  t611 = extract<15:8>(v6218)
  t612 = (v6218 - 0x1)
  t613 = extract<31:0>(v6194)
  t614 = (v6244 + zext<?>(v6238))
  t615 = extract<63:56>(v6248)
  t616 = extract<55:48>(v6248)
  t617 = extract<47:40>(v6248)
  t618 = extract<39:32>(v6248)
  t619 = extract<31:24>(v6247)
  t620 = extract<23:16>(v6247)
  t621 = extract<15:8>(v6247)
  t622 = extract<63:56>(v6274)
  t623 = extract<55:48>(v6274)
  t624 = extract<47:40>(v6274)
  t625 = extract<39:32>(v6274)
  t626 = extract<31:24>(v6274)
  t627 = extract<23:16>(v6274)
  t628 = extract<15:8>(v6274)
  t629 = (extract<31:0>(v6194) + extract<31:0>(v7217))
  t630 = extract<63:56>(v7217)
  t631 = extract<55:48>(v7217)
  t632 = extract<47:40>(v7217)
  t633 = extract<39:32>(v7217)
  t634 = extract<31:24>(v7217)
  t635 = extract<23:16>(v7217)
  t636 = extract<15:8>(v7217)
  t637 = extract<63:56>(v7248)
  t638 = extract<55:48>(v7248)
  t639 = extract<47:40>(v7248)
  t640 = extract<39:32>(v7248)
  t641 = extract<31:24>(v7248)
  t642 = extract<23:16>(v7248)
  t643 = extract<15:8>(v7248)
  t644 = extract<63:56>(v7266)
  t645 = extract<55:48>(v7266)
  t646 = extract<47:40>(v7266)
  t647 = extract<39:32>(v7266)
  t648 = extract<31:24>(v7266)
  t649 = extract<23:16>(v7266)
  t650 = extract<15:8>(v7266)
  t651 = extract<63:56>(v6203)
  t652 = extract<55:48>(v6203)
  t653 = extract<47:40>(v6203)
  t654 = extract<39:32>(v6203)
  t655 = extract<31:24>(v6203)
  t656 = extract<23:16>(v6203)
  t657 = extract<15:8>(v6203)
  t658 = (v7259 - v7303)
  t659 = extract<63:56>(v7259)
  t660 = extract<55:48>(v7259)
  t661 = extract<47:40>(v7259)
  t662 = extract<39:32>(v7259)
  t663 = extract<31:24>(v7259)
  t664 = extract<23:16>(v7259)
  t665 = extract<15:8>(v7259)
  t666 = extract<63:56>(v7344)
  t667 = extract<55:48>(v7344)
  t668 = extract<47:40>(v7344)
  t669 = extract<39:32>(v7344)
  t670 = extract<31:24>(v7344)
  t671 = extract<23:16>(v7344)
  t672 = extract<15:8>(v7344)
  t673 = (v7368 - v7338)
  t674 = extract<63:56>(v7338)
  t675 = extract<55:48>(v7338)
  t676 = extract<47:40>(v7338)
  t677 = extract<39:32>(v7338)
  t678 = extract<31:24>(v7338)
  t679 = extract<23:16>(v7338)
  t680 = extract<15:8>(v7338)
  t681 = extract<31:0>((v7225 + v7340))
  t682 = extract<63:56>(v7397)
  t683 = extract<55:48>(v7397)
  t684 = extract<47:40>(v7397)
  t685 = extract<39:32>(v7397)
  t686 = extract<31:24>((v7225 + v7340))
  t687 = extract<23:16>((v7225 + v7340))
  t688 = extract<15:8>((v7225 + v7340))
  t689 = ((v7224 + extract<31:0>(v7340)) + zext<?>(v7377))
  t690 = (v7410 + 0x7c000000)
  t691 = (v7434 >> 0x1e)
  t692 = (v7443 & 0x1)
  t693 = extract<31:0>((v7484 + v7233))
  t694 = -(v7486)
  t695 = (v7489 + extract<31:0>(v7484))
  t696 = (v7498 + 0x3ffffff)
  t697 = (v7507 >> 0x1e)
  t698 = (v7516 & 0x1)
  t699 = (v7524 ^ v5570)
  t700 = extract<63:56>(v7574)
  t701 = extract<55:48>(v7574)
  t702 = extract<47:40>(v7574)
  t703 = extract<39:32>(v7574)
  t704 = extract<31:24>(v7574)
  t705 = extract<23:16>(v7574)
  t706 = extract<15:8>(v7574)
  t707 = (((extract<7:0>(v5570) ^ (((v7847 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5570) ^ extract<7:0>(v7451)) & extract<7:0>(v7532)) ^ extract<7:0>(v7451))))) & extract<7:0>(v7532)) ^ (((v7847 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5570) ^ extract<7:0>(v7451)) & extract<7:0>(v7532)) ^ extract<7:0>(v7451)))))
  t708 = zext<?>(v8142)
  t709 = extract<63:56>(v8819)
  t710 = extract<55:48>(v8819)
  t711 = extract<47:40>(v8819)
  t712 = extract<39:32>(v8819)
  t713 = extract<31:24>(v8819)
  t714 = extract<23:16>(v8819)
  t715 = extract<15:8>(v8819)
  t716 = extract<63:56>(v10336)
  t717 = extract<55:48>(v10336)
  t718 = extract<47:40>(v10336)
  t719 = extract<39:32>(v10336)
  t720 = extract<31:24>(v10336)
  t721 = extract<23:16>(v10336)
  t722 = extract<15:8>(v10336)
  t723 = (extract<31:0>(v10359) - extract<31:0>(v6201))
  t724 = extract<63:56>(v10362)
  t725 = extract<55:48>(v10362)
  t726 = extract<47:40>(v10362)
  t727 = extract<39:32>(v10362)
  t728 = extract<31:24>(v10361)
  t729 = extract<23:16>(v10361)
  t730 = extract<15:8>(v10361)
  t731 = (v10392 - v7259)
  t732 = ((extract<31:0>(v10407) + 0xffffffff) + zext<?>(v10401))
  t733 = (v10409 >> 0x1e)
  t734 = (v10418 & 0x1)
  t735 = (v7396 >> 0x1e)
  t736 = (v10436 & 0x1)
  t737 = (v6247 >> 0x1e)
  t738 = (v10456 & 0x1)
  t739 = (v10464 ^ v10444)
  t740 = (((extract<7:0>(v10444) ^ (((v10800 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v10426) ^ extract<7:0>(v10444)) & extract<7:0>(v10472)) ^ extract<7:0>(v10426)) ^ 0x1))) & extract<7:0>(v10472)) ^ (((v10800 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v10426) ^ extract<7:0>(v10444)) & extract<7:0>(v10472)) ^ extract<7:0>(v10426)) ^ 0x1)))
  t741 = zext<?>(v10832)
  t742 = (v10361 * v10833)
  t743 = (v10838 + extract<31:0>(v6201))
  t744 = (v10843 & 0xffff)
  t745 = (v10856 << 0x5)
  t746 = (v10843 << 0x5)
  t747 = (v10876 & 0xffe00000)
  t748 = (v10886 | v10864)
  t749 = extract<31:0>((v10904 + (v10911 * 0x2)))
  t750 = extract<31:0>((v10918 + (v10925 * 0x2)))
  t751 = (v10927 - v10913)
  t752 = (v10930 * v10833)
  t753 = (v10939 + v10913)
  t754 = (0xffff & v10944)
  t755 = (v10944 << 0x5)
  t756 = (v10961 & 0xffe00000)
  t757 = (v10953 << 0x5)
  t758 = (v10969 | v10977)
  t759 = (v10843 >> 0x1b)
  t760 = (v10993 | v10985)
  t761 = extract<63:56>(v11730)
  t762 = extract<55:48>(v11730)
  t763 = extract<47:40>(v11730)
  t764 = extract<39:32>(v11730)
  t765 = extract<31:24>(v11730)
  t766 = extract<23:16>(v11730)
  t767 = extract<15:8>(v11730)
  t768 = extract<63:56>(v11356)
  t769 = extract<55:48>(v11356)
  t770 = extract<47:40>(v11356)
  t771 = extract<39:32>(v11356)
  t772 = extract<31:24>(v11356)
  t773 = extract<23:16>(v11356)
  t774 = extract<15:8>(v11356)
  t775 = extract<63:56>(v11669)
  t776 = extract<55:48>(v11669)
  t777 = extract<47:40>(v11669)
  t778 = extract<39:32>(v11669)
  t779 = extract<31:24>(v11669)
  t780 = extract<23:16>(v11669)
  t781 = extract<15:8>(v11669)
  t782 = (((v11700 == 0) ? 0x1 : 0x0) & ~(v4362))
  t783 = zext<?>(v11837)
  t784 = extract<63:56>(v11864)
  t785 = extract<55:48>(v11864)
  t786 = extract<47:40>(v11864)
  t787 = extract<39:32>(v11864)
  t788 = extract<31:24>(v11864)
  t789 = extract<23:16>(v11864)
  t790 = extract<15:8>(v11864)
  t791 = extract<63:56>(v11920)
  t792 = extract<55:48>(v11920)
  t793 = extract<47:40>(v11920)
  t794 = extract<39:32>(v11920)
  t795 = extract<31:24>(v11920)
  t796 = extract<23:16>(v11920)
  t797 = extract<15:8>(v11920)
  t798 = extract<63:56>(v12359)
  t799 = extract<55:48>(v12359)
  t800 = extract<47:40>(v12359)
  t801 = extract<39:32>(v12359)
  t802 = extract<31:24>(v12359)
  t803 = extract<23:16>(v12359)
  t804 = extract<15:8>(v12359)
  t805 = extract<63:56>(v12828)
  t806 = extract<55:48>(v12828)
  t807 = extract<47:40>(v12828)
  t808 = extract<39:32>(v12828)
  t809 = extract<31:24>(v12828)
  t810 = extract<23:16>(v12828)
  t811 = extract<15:8>(v12828)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801fb84a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815d2413: mov rbp, rsp
    rbp = v2783;

    // 0x1815d241d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1815d2428: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1815d2434: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1815d2440: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1815d244c: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1815d2454: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x1815d2494: mov r8, rdx
    r8 = v2917;

    // 0x1815d249b: mov rcx, rdx
    rcx = v2921;

    // 0x1815d249e: mov rdi, rdx
    rdi = v2921;

    // 0x1815d24b4: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1815d24cb: add rax, rdx
    rax = v2970;

    // 0x1815d24d5: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1815d24f0: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1815d24ff: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1815d250e: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1815d251d: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2247;

    // 0x1815d2531: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1815d2540: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1815d254f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1815d255e: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1815d2575: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x1815d2598: mov rcx, rdi
    rcx = v2925;

    // 0x1815d259b: mov rdi, rdx
    rdi = v3127;

    // 0x1815d259e: sub rcx, rdx
    rcx = t1;

    // 0x1815d25a1: mov rdx, rcx
    rdx = v3170;

    // 0x1815d25a4: sub rdx, rax
    rdx = t2;

    // 0x1815d25b1: add rsi, rdx
    rsi = t3;

    // 0x1815d25bc: add rax, rdi
    rax = t4;

    // 0x1815d25bf: add rax, rsi
    rax = v3213;

    // 0x1815d25dd: mov rbx, r10
    rbx = v2859;

    // 0x1815d25e4: sub rcx, rax
    rcx = t5;

    // 0x1815d25f1: add rdx, rcx
    rdx = t6;

    // 0x1815d25ff: add rax, rdi
    rax = t7;

    // 0x1815d2602: add rax, rdx
    rax = v3288;

    // 0x1815d2631: lea r8, [rdx + rdi]
    r8 = t8;

    // 0x1815d2635: sub r8, r15
    r8 = t9;

    // 0x1815d2638: mov rcx, r10
    rcx = v3306;

    // 0x1815d2652: mov rdi, r13
    rdi = v3231;

    // 0x1815d2655: sub rdi, r10
    rdi = v3378;

    // 0x1815d2680: or r13, rdi
    r13 = v3413;

    // 0x1815d268d: mov r10, r13
    r10 = v3467;

    // 0x1815d2690: xor r10, rdi
    r10 = v3474;

    // 0x1815d2697: mov rcx, r10
    rcx = v3485;

    // 0x1815d269e: mov rax, r10
    rax = v3485;

    // 0x1815d26b5: mov r11, r13
    r11 = v3467;

    // 0x1815d26b8: xor r11, r10
    r11 = v3521;

    // 0x1815d26bf: mov rcx, r11
    rcx = v3532;

    // 0x1815d26c6: mov rbx, r11
    rbx = v3532;

    // 0x1815d2705: mov r11, r13
    r11 = v3467;

    // 0x1815d2708: xor r11, rdi
    r11 = v3612;

    // 0x1815d270f: mov rcx, r11
    rcx = v3634;

    // 0x1815d2716: mov rbx, r11
    rbx = v3634;

    // 0x1815d271d: shr rbx, cl
    rbx = v3649;

    // 0x1815d274a: or rcx, r10
    rcx = v3592;

    // 0x1815d275b: mov r11, r13
    r11 = v3467;

    // 0x1815d275e: xor r11, r10
    r11 = v3737;

    // 0x1815d2765: mov rcx, r11
    rcx = v3748;

    // 0x1815d276c: mov rbx, r11
    rbx = v3748;

    // 0x1815d27a8: imul r8, rax
    r8 = v3340;

    // 0x1815d27b0: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3034;

    // 0x1815d27b7: sub r10, rsi
    r10 = t10;

    // 0x1815d27ba: mov r11, r14
    r11 = v3073;

    // 0x1815d27bd: shr r11, 0x21
    r11 = t11;

    // 0x1815d27c1: mov rdi, r9
    rdi = v3142;

    // 0x1815d27c8: mov rbx, r9
    rbx = v3142;

    // 0x1815d27db: mov rcx, r14
    rcx = v3073;

    // 0x1815d27e5: sub rcx, r9
    rcx = t12;

    // 0x1815d27e8: and rcx, r13
    rcx = t13;

    // 0x1815d27ee: adc r11d, 0
    r11 = t14;

    // 0x1815d27f6: adc r11d, -1
    r11 = t15;

    // 0x1815d27fa: sub r11d, edi
    r11 = t16;

    // 0x1815d27fd: mov rdi, r14
    rdi = v3073;

    // 0x1815d2800: shr rdi, 0x3f
    rdi = t17;

    // 0x1815d2808: mov r14d, edi
    r14 = t18;

    // 0x1815d280b: xor r14d, r9d
    r14 = t19;

    // 0x1815d280e: mov ebx, r11d
    rbx = t16;

    // 0x1815d2811: shr ebx, 0x1e
    rbx = t20;

    // 0x1815d2814: and ebx, 1
    rbx = t21;

    // 0x1815d2817: xor dil, bl
    rdi = t22;

    // 0x1815d281a: and dil, r14b
    rdi = t23;

    // 0x1815d281d: shl r11, 0x21
    r11 = t24;

    // 0x1815d2821: or r11, rcx
    r11 = t25;

    // 0x1815d282e: mov r12, r11
    r12 = v4037;

    // 0x1815d2831: xor r12, r14
    r12 = t26;

    // 0x1815d2834: imul r12, r14
    r12 = t27;

    // 0x1815d2838: mov rcx, r12
    rcx = v4055;

    // 0x1815d283b: shr rcx, 0x3c
    rcx = t28;

    // 0x1815d283f: mov r9, r12
    r9 = v4055;

    // 0x1815d2842: shr r9, 0x20
    r9 = t29;

    // 0x1815d2846: shr r9, cl
    r9 = t30;

    // 0x1815d2849: xor dil, bl
    rdi = t31;

    // 0x1815d284c: xor r9, r12
    r9 = t32;

    // 0x1815d284f: imul r9, r14
    r9 = t33;

    // 0x1815d285d: mov r14, r11
    r14 = v4037;

    // 0x1815d2860: xor r14, rbx
    r14 = t34;

    // 0x1815d2863: imul r14, rbx
    r14 = t35;

    // 0x1815d2867: mov rcx, r14
    rcx = v4113;

    // 0x1815d286a: shr rcx, 0x3c
    rcx = t36;

    // 0x1815d286e: mov r12, r14
    r12 = v4113;

    // 0x1815d2871: shr r12, 0x20
    r12 = t37;

    // 0x1815d2875: shr r12, cl
    r12 = t38;

    // 0x1815d2878: xor r12, r14
    r12 = t39;

    // 0x1815d287b: imul r12, rbx
    r12 = t40;

    // 0x1815d287f: xor r12, r9
    r12 = t41;

    // 0x1815d288c: xor rax, r12
    rax = t42;

    // 0x1815d28a0: mov r14, r11
    r14 = v4037;

    // 0x1815d28a3: xor r14, rbx
    r14 = t43;

    // 0x1815d28a6: imul r14, rbx
    r14 = t44;

    // 0x1815d28aa: mov rcx, r14
    rcx = v4191;

    // 0x1815d28ad: shr rcx, 0x3c
    rcx = t45;

    // 0x1815d28b1: mov r12, r14
    r12 = v4191;

    // 0x1815d28b4: shr r12, 0x20
    r12 = t46;

    // 0x1815d28b8: shr r12, cl
    r12 = t47;

    // 0x1815d28bb: xor r12, r14
    r12 = t48;

    // 0x1815d28be: imul r12, rbx
    r12 = t49;

    // 0x1815d28c2: xor r12, r9
    r12 = t50;

    // 0x1815d28cf: xor rcx, r12
    rcx = t51;

    // 0x1815d28db: or rcx, rax
    rcx = t52;

    // 0x1815d28de: sete bl
    rbx = t53;

    // 0x1815d28eb: xor r11, r14
    r11 = t54;

    // 0x1815d28ee: imul r11, r14
    r11 = t55;

    // 0x1815d28f2: mov rcx, r11
    rcx = v4283;

    // 0x1815d28f5: shr rcx, 0x3c
    rcx = t56;

    // 0x1815d28f9: mov r12, r11
    r12 = v4283;

    // 0x1815d28fc: shr r12, 0x20
    r12 = t57;

    // 0x1815d2900: shr r12, cl
    r12 = t58;

    // 0x1815d2903: xor r12, r11
    r12 = t59;

    // 0x1815d2906: imul r12, r14
    r12 = t60;

    // 0x1815d290a: xor r12, r9
    r12 = t61;

    // 0x1815d2917: xor rax, r12
    rax = t62;

    // 0x1815d2926: sete cl
    rcx = t63;

    // 0x1815d2929: and ecx, ebx
    rcx = t64;

    // 0x1815d292b: movzx eax, dil
    rax = t65;

    // 0x1815d2936: or rcx, rax
    rcx = t66;

    // 0x1815d2939: imul r10, rcx
    r10 = t67;

    // 0x1815d293d: mov rbx, rcx
    rbx = v4377;

    // 0x1815d2940: add rdx, rsi
    rdx = t68;

    // 0x1815d2943: sub rdx, r15
    rdx = t69;

    // 0x1815d2946: add rdx, r10
    rdx = t70;

    // 0x1815d2949: sub rdx, r8
    rdx = t71;

    // 0x1815d2950: add r15, r8
    r15 = t72;

    // 0x1815d2953: mov r9, qword ptr [rbp - 0x10]
    r9 = v2919;

    // 0x1815d295b: add r15, rdx
    r15 = v4430;

    // 0x1815d295e: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3021;

    // 0x1815d2965: mov rdx, r8
    rdx = v4452;

    // 0x1815d2973: sub r10, r8
    r10 = v4466;

    // 0x1815d2976: mov rax, r8
    rax = v4452;

    // 0x1815d297c: mov r11, rax
    r11 = v4478;

    // 0x1815d2983: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3129;

    // 0x1815d298a: mov rcx, rsi
    rcx = v4498;

    // 0x1815d2993: mov rdi, r8
    rdi = v4452;

    // 0x1815d2996: sub rdi, rsi
    rdi = v4517;

    // 0x1815d2999: mov rax, r8
    rax = v4452;

    // 0x1815d299c: mov r14, r8
    r14 = v4452;

    // 0x1815d29ae: mov r8, rsi
    r8 = v4549;

    // 0x1815d29d1: or rsi, rdi
    rsi = v4569;

    // 0x1815d29de: mov r8, rsi
    r8 = v4625;

    // 0x1815d29e1: xor r8, rdi
    r8 = v4632;

    // 0x1815d29e8: mov rcx, r8
    rcx = v4643;

    // 0x1815d29ef: mov rax, r8
    rax = v4643;

    // 0x1815d2a06: mov r11, rsi
    r11 = v4625;

    // 0x1815d2a09: xor r11, r8
    r11 = v4679;

    // 0x1815d2a10: mov rcx, r11
    rcx = v4690;

    // 0x1815d2a17: mov r12, r11
    r12 = v4690;

    // 0x1815d2a52: mov r8, rsi
    r8 = v4625;

    // 0x1815d2a5c: xor r8, rdi
    r8 = v4770;

    // 0x1815d2a63: mov rcx, r8
    rcx = v4792;

    // 0x1815d2a6a: mov r12, r8
    r12 = v4792;

    // 0x1815d2aa1: or rcx, r11
    rcx = v4750;

    // 0x1815d2ab2: mov r11, rsi
    r11 = v4625;

    // 0x1815d2ab5: xor r11, r8
    r11 = v4895;

    // 0x1815d2abc: mov rcx, r11
    rcx = v4906;

    // 0x1815d2ac3: mov r12, r11
    r12 = v4906;

    // 0x1815d2b08: mov r15, rbx
    r15 = v4388;

    // 0x1815d2b0b: mov r13, rbx
    r13 = v4388;

    // 0x1815d2b0e: or r13, rcx
    r13 = t73;

    // 0x1815d2b11: mov r12, rcx
    r12 = v4991;

    // 0x1815d2b14: imul r13, r10
    r13 = t74;

    // 0x1815d2b18: add r13, rdx
    r13 = t75;

    // 0x1815d2b1b: mov rax, r9
    rax = v4438;

    // 0x1815d2b37: mov r8, qword ptr [rbp - 0x130]
    r8 = v4531;

    // 0x1815d2b48: or rdx, rcx
    rdx = v5033;

    // 0x1815d2b55: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2859;

    // 0x1815d2b69: mov r9, qword ptr [rbp - 0x40]
    r9 = v2857;

    // 0x1815d2b6d: mov rcx, r9
    rcx = v5095;

    // 0x1815d2b84: imul rdi, r12
    rdi = v5107;

    // 0x1815d2b88: mov r10, r12
    r10 = v5009;

    // 0x1815d2b91: imul r11, r15
    r11 = t76;

    // 0x1815d2b95: add r11, rdx
    r11 = t77;

    // 0x1815d2ba3: mov rax, rsi
    rax = v4972;

    // 0x1815d2bb0: mov r12, qword ptr [rbp - 0x158]
    r12 = v3101;

    // 0x1815d2bb7: mov rax, r12
    rax = v5205;

    // 0x1815d2bba: sub rax, rsi
    rax = v5207;

    // 0x1815d2bbd: imul rax, r10
    rax = v5209;

    // 0x1815d2bc1: add rax, rsi
    rax = v5217;

    // 0x1815d2be7: or rdx, rcx
    rdx = v5244;

    // 0x1815d2c18: imul rdi, r10
    rdi = v5310;

    // 0x1815d2c2a: imul rcx, r15
    rcx = t78;

    // 0x1815d2c2e: add rcx, rdx
    rcx = t79;

    // 0x1815d2c31: mov rax, qword ptr [rbp - 0x10]
    rax = v2919;

    // 0x1815d2c40: mov rcx, r12
    rcx = v5205;

    // 0x1815d2c43: neg rcx
    rcx = t80;

    // 0x1815d2c46: and rcx, r14
    rcx = t81;

    // 0x1815d2c49: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3129;

    // 0x1815d2c50: sub rdx, r12
    rdx = t82;

    // 0x1815d2c53: shr r12, 0x21
    r12 = t83;

    // 0x1815d2c5b: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4549;

    // 0x1815d2c62: adc ebx, -1
    rbx = t84;

    // 0x1815d2c65: sub ebx, r12d
    rbx = t85;

    // 0x1815d2c68: and rdx, r14
    rdx = t86;

    // 0x1815d2c6b: mov r9, r14
    r9 = v5242;

    // 0x1815d2c71: adc ebx, 0
    rbx = t87;

    // 0x1815d2c74: mov esi, ebx
    rsi = t87;

    // 0x1815d2c76: shl rbx, 0x21
    rbx = t88;

    // 0x1815d2c7a: or rbx, rdx
    rbx = t89;

    // 0x1815d2c8e: mov r14, qword ptr [rbp - 0x30]
    r14 = v2859;

    // 0x1815d2cb2: shr esi, 0x1e
    rsi = t90;

    // 0x1815d2cb5: and esi, 1
    rsi = t91;

    // 0x1815d2cbb: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3073;

    // 0x1815d2cc2: sub rbx, rdx
    rbx = t92;

    // 0x1815d2cc5: imul rbx, r10
    rbx = v5587;

    // 0x1815d2cc9: add rbx, rdx
    rbx = t93;

    // 0x1815d2cd3: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5554;

    // 0x1815d2cd8: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3021;

    // 0x1815d2cf4: or rdx, rdi
    rdx = v5626;

    // 0x1815d2d11: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2857;

    // 0x1815d2d15: mov rdi, rsi
    rdi = v5684;

    // 0x1815d2d1e: imul rbx, r10
    rbx = v5696;

    // 0x1815d2d35: imul rdi, r15
    rdi = t94;

    // 0x1815d2d39: add rdx, rdi
    rdx = t95;

    // 0x1815d2d3c: sub rdx, rcx
    rdx = t96;

    // 0x1815d2d49: add rdi, rdx
    rdi = t97;

    // 0x1815d2d56: add r12, rdi
    r12 = v5788;

    // 0x1815d2d69: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5186;

    // 0x1815d2d7d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3231;

    // 0x1815d2d84: mov rdi, rsi
    rdi = v5847;

    // 0x1815d2d87: mov r15, qword ptr [rbp - 0x138]
    r15 = v4972;

    // 0x1815d2d8e: sub rdi, r15
    rdi = v5849;

    // 0x1815d2d91: mov rbx, r15
    rbx = v5851;

    // 0x1815d2d9b: mov r8, rsi
    r8 = v5847;

    // 0x1815d2dab: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3388;

    // 0x1815d2db9: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3168;

    // 0x1815d2dd1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5221;

    // 0x1815d2de3: or r8, rdi
    r8 = v5870;

    // 0x1815d2df9: mov rdx, r8
    rdx = v5974;

    // 0x1815d2e03: mov rsi, rdx
    rsi = v6015;

    // 0x1815d2e17: mov rdi, rdx
    rdi = v6015;

    // 0x1815d2e3e: mov rcx, rdx
    rcx = v6110;

    // 0x1815d2e45: sub rax, r15
    rax = v6055;

    // 0x1815d2e48: add rax, rcx
    rax = v6132;

    // 0x1815d2e4b: mov r13, qword ptr [rbp - 0x38]
    r13 = v3829;

    // 0x1815d2e4f: imul rax, r13
    rax = v6148;

    // 0x1815d2e5c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5506;

    // 0x1815d2e63: sar rsi, cl
    rsi = t98;

    // 0x1815d2e66: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3047;

    // 0x1815d2e6d: mov rcx, r9
    rcx = v6180;

    // 0x1815d2e70: sub rcx, r15
    rcx = v6182;

    // 0x1815d2e73: mov r12, rsi
    r12 = v6173;

    // 0x1815d2e76: shr r12, 0x21
    r12 = t99;

    // 0x1815d2e7a: lea rdx, [rsi + 1]
    rdx = t100;

    // 0x1815d2e7e: mov rbx, rsi
    rbx = v6173;

    // 0x1815d2e92: and rdx, rsi
    rdx = t101;

    // 0x1815d2ea0: mov r8d, r12d
    r8 = t102;

    // 0x1815d2ea3: adc r8d, 0
    r8 = t103;

    // 0x1815d2eae: shl r8, 0x21
    r8 = t104;

    // 0x1815d2eb2: or r8, rdx
    r8 = t105;

    // 0x1815d2ebc: sub r8, r9
    r8 = t106;

    // 0x1815d2ebf: imul r8, qword ptr [rbp - 8]
    r8 = v6292;

    // 0x1815d2ec4: add r8, rcx
    r8 = t107;

    // 0x1815d2ec7: sub r8, rax
    r8 = t108;

    // 0x1815d2eca: add rax, r15
    rax = v6150;

    // 0x1815d2ecd: mov r9, qword ptr [rbp - 0x10]
    r9 = v2919;

    // 0x1815d2ed5: add r8, rax
    r8 = v6320;

    // 0x1815d2ee2: mov rdx, r14
    rdx = v5526;

    // 0x1815d2ee8: mov r14, qword ptr [rbp - 0x40]
    r14 = v2857;

    // 0x1815d2ef3: mov rcx, rax
    rcx = v6357;

    // 0x1815d2ef6: mov rsi, rax
    rsi = v6357;

    // 0x1815d2f26: mov r11, qword ptr [rbp - 0x100]
    r11 = v4866;

    // 0x1815d2f2d: or r11, qword ptr [rbp - 0xd8]
    r11 = v4757;

    // 0x1815d2f3b: or r11, qword ptr [rbp - 0x168]
    r11 = v4974;

    // 0x1815d2f42: or r11, qword ptr [rbp - 0x70]
    r11 = v4998;

    // 0x1815d2f46: imul r11, rdx
    r11 = t109;

    // 0x1815d2f4d: add rcx, r11
    rcx = t110;

    // 0x1815d2f50: imul rax, r13
    rax = v6379;

    // 0x1815d2f54: sub rcx, rax
    rcx = t111;

    // 0x1815d2f61: add rdx, rcx
    rdx = t112;

    // 0x1815d2f6e: mov r14, r9
    r14 = v6328;

    // 0x1815d2f7b: mov r9, qword ptr [rbp - 0x28]
    r9 = v3306;

    // 0x1815d2f7f: mov r11, r9
    r11 = v6514;

    // 0x1815d2f82: xor r11, rax
    r11 = v6512;

    // 0x1815d2f89: mov rcx, r11
    rcx = v6525;

    // 0x1815d2f90: mov rsi, r11
    rsi = v6525;

    // 0x1815d2f9a: add r10, rdx
    r10 = v6498;

    // 0x1815d2fab: mov rdi, rsi
    rdi = v6580;

    // 0x1815d2fb8: mov rdx, r9
    rdx = v6514;

    // 0x1815d2fbb: xor rdx, rsi
    rdx = v6586;

    // 0x1815d2fc2: mov rcx, rdx
    rcx = v6597;

    // 0x1815d2fc9: mov r15, rdx
    r15 = v6597;

    // 0x1815d2fe0: mov rax, r9
    rax = v6514;

    // 0x1815d2fe3: xor rax, rdx
    rax = v6633;

    // 0x1815d2fea: mov rcx, rax
    rcx = v6644;

    // 0x1815d2ff1: mov r11, rax
    r11 = v6644;

    // 0x1815d3006: mov rax, rdi
    rax = v6584;

    // 0x1815d3046: mov rax, r9
    rax = v6514;

    // 0x1815d3049: xor rax, rsi
    rax = v6754;

    // 0x1815d3050: mov rcx, rax
    rcx = v6765;

    // 0x1815d3057: mov r11, rax
    r11 = v6765;

    // 0x1815d3098: mov rdx, r9
    rdx = v6514;

    // 0x1815d309b: xor rdx, rax
    rdx = v6857;

    // 0x1815d30a2: mov rcx, rdx
    rcx = v6868;

    // 0x1815d30a5: mov rsi, rdx
    rsi = v6868;

    // 0x1815d30e6: mov r9, qword ptr [rbp - 0x58]
    r9 = v3467;

    // 0x1815d30ea: xor r9, rax
    r9 = v6954;

    // 0x1815d30f1: mov rcx, r9
    rcx = v6965;

    // 0x1815d30f8: mov rdx, r9
    rdx = v6965;

    // 0x1815d3118: sub rdx, rdi
    rdx = v7023;

    // 0x1815d3128: imul r10, r13
    r10 = v7044;

    // 0x1815d3136: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4625;

    // 0x1815d313d: xor rsi, rax
    rsi = v7056;

    // 0x1815d3144: mov rcx, rsi
    rcx = v7067;

    // 0x1815d314b: mov rdx, rsi
    rdx = v7067;

    // 0x1815d3155: add r10, rdi
    r10 = v7052;

    // 0x1815d3166: mov rax, qword ptr [rbp - 0x30]
    rax = v2859;

    // 0x1815d316a: mov rcx, r14
    rcx = v6510;

    // 0x1815d318b: sub rdx, rsi
    rdx = v7169;

    // 0x1815d319b: mov rax, qword ptr [rbp - 8]
    rax = v5139;

    // 0x1815d31a5: mov rax, rbx
    rax = v6203;

    // 0x1815d31a8: shr rax, 0x22
    rax = t113;

    // 0x1815d31ac: add r12d, eax
    r12 = t114;

    // 0x1815d31af: mov r14, rax
    r14 = v7217;

    // 0x1815d31b9: mov rsi, rbx
    rsi = v6203;

    // 0x1815d31bc: shr rsi, 1
    rsi = t115;

    // 0x1815d31bf: mov r15, rsi
    r15 = v7248;

    // 0x1815d31cc: and r15, rax
    r15 = t116;

    // 0x1815d31cf: lea rcx, [rsi + rbx]
    rcx = t117;

    // 0x1815d31de: mov r9, rbx
    r9 = v6203;

    // 0x1815d31e8: and rcx, rax
    rcx = t118;

    // 0x1815d31eb: mov rdx, rax
    rdx = v7257;

    // 0x1815d31fa: mov rdi, rcx
    rdi = v7303;

    // 0x1815d31fd: seta al
    rax = t119;

    // 0x1815d3200: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5394;

    // 0x1815d3207: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5599;

    // 0x1815d3216: lea rcx, [rsi + r9]
    rcx = t120;

    // 0x1815d321a: inc rcx
    rcx = t121;

    // 0x1815d321d: and rcx, rdx
    rcx = t122;

    // 0x1815d3223: mov r9, rdi
    r9 = v7338;

    // 0x1815d322d: lea edi, [r12 + rax]
    rdi = t123;

    // 0x1815d3238: adc r12d, eax
    r12 = t124;

    // 0x1815d3245: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5800;

    // 0x1815d3250: add r12d, 0x7c000000
    r12 = t125;

    // 0x1815d3257: shr r12d, 0x1e
    r12 = t126;

    // 0x1815d325b: and r12d, 1
    r12 = t127;

    // 0x1815d325f: mov esi, dword ptr [rbp - 0x20]
    rsi = t91;

    // 0x1815d3262: mov eax, esi
    rax = t91;

    // 0x1815d3264: xor al, r12b
    rax = t128;

    // 0x1815d326c: setne cl
    rcx = t129;

    // 0x1815d326f: lea edx, [rcx + r14]
    rdx = t130;

    // 0x1815d3273: neg edx
    rdx = t131;

    // 0x1815d3275: add edx, ecx
    rdx = t132;

    // 0x1815d3277: add edx, 0x3ffffff
    rdx = t133;

    // 0x1815d327d: shr edx, 0x1e
    rdx = t134;

    // 0x1815d3280: and edx, 1
    rdx = t135;

    // 0x1815d3283: xor edx, esi
    rdx = t136;

    // 0x1815d3285: and al, dl
    rax = t137;

    // 0x1815d3287: xor al, r12b
    rax = t138;

    // 0x1815d328a: mov rcx, rdi
    rcx = v7397;

    // 0x1815d328d: shl rcx, 0x21
    rcx = t139;

    // 0x1815d3291: or rcx, r9
    rcx = t140;

    // 0x1815d329e: mov r9, rcx
    r9 = v7563;

    // 0x1815d32a1: mov r13, rcx
    r13 = v7563;

    // 0x1815d32a4: xor r9, r8
    r9 = t141;

    // 0x1815d32a7: imul r9, r8
    r9 = t142;

    // 0x1815d32ab: mov rcx, r9
    rcx = v7583;

    // 0x1815d32ae: shr rcx, 0x3c
    rcx = t143;

    // 0x1815d32b2: mov rdi, r9
    rdi = v7583;

    // 0x1815d32b5: shr rdi, 0x20
    rdi = t144;

    // 0x1815d32b9: shr rdi, cl
    rdi = t145;

    // 0x1815d32c6: mov r15, r13
    r15 = v7574;

    // 0x1815d32c9: xor r15, r14
    r15 = t146;

    // 0x1815d32cc: imul r15, r14
    r15 = t147;

    // 0x1815d32d0: mov rcx, r15
    rcx = v7623;

    // 0x1815d32d3: shr rcx, 0x3c
    rcx = t148;

    // 0x1815d32d7: mov r12, r15
    r12 = v7623;

    // 0x1815d32da: shr r12, 0x20
    r12 = t149;

    // 0x1815d32de: shr r12, cl
    r12 = t150;

    // 0x1815d32e1: xor rdi, r9
    rdi = t151;

    // 0x1815d32e4: imul rdi, r8
    rdi = t152;

    // 0x1815d32e8: xor r12, r15
    r12 = t153;

    // 0x1815d32eb: imul r12, r14
    r12 = t154;

    // 0x1815d32ef: xor r12, rdi
    r12 = t155;

    // 0x1815d32fc: xor r9, r12
    r9 = t156;

    // 0x1815d3310: mov r14, r13
    r14 = v7574;

    // 0x1815d3313: xor r14, r8
    r14 = t157;

    // 0x1815d3316: imul r14, r8
    r14 = t158;

    // 0x1815d331a: mov rcx, r14
    rcx = v7712;

    // 0x1815d331d: shr rcx, 0x3c
    rcx = t159;

    // 0x1815d3321: mov r15, r14
    r15 = v7712;

    // 0x1815d3324: shr r15, 0x20
    r15 = t160;

    // 0x1815d3328: shr r15, cl
    r15 = t161;

    // 0x1815d332b: xor r15, r14
    r15 = t162;

    // 0x1815d332e: imul r15, r8
    r15 = t163;

    // 0x1815d3332: xor r15, rdi
    r15 = t164;

    // 0x1815d333f: xor r8, r15
    r8 = t165;

    // 0x1815d334c: mov r15, r13
    r15 = v7574;

    // 0x1815d334f: xor r15, r14
    r15 = t166;

    // 0x1815d3352: imul r15, r14
    r15 = t167;

    // 0x1815d3356: mov rcx, r15
    rcx = v7779;

    // 0x1815d3359: shr rcx, 0x3c
    rcx = t168;

    // 0x1815d335d: mov r12, r15
    r12 = v7779;

    // 0x1815d3360: shr r12, 0x20
    r12 = t169;

    // 0x1815d3364: shr r12, cl
    r12 = t170;

    // 0x1815d3367: or r8, r9
    r8 = t171;

    // 0x1815d336a: xor r12, r15
    r12 = t172;

    // 0x1815d336d: imul r12, r14
    r12 = t173;

    // 0x1815d3371: xor r12, rdi
    r12 = t174;

    // 0x1815d337e: xor rcx, r12
    rcx = t175;

    // 0x1815d3381: or rcx, r8
    rcx = t176;

    // 0x1815d3384: not al
    rax = t177;

    // 0x1815d3386: setne dil
    rdi = t178;

    // 0x1815d338a: and dil, al
    rdi = t179;

    // 0x1815d338d: xor sil, dil
    rsi = t180;

    // 0x1815d3390: and sil, dl
    rsi = t181;

    // 0x1815d339d: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3047;

    // 0x1815d33a4: mov r8, r12
    r8 = v7876;

    // 0x1815d33a7: xor r8, rdx
    r8 = t182;

    // 0x1815d33aa: imul r8, rdx
    r8 = t183;

    // 0x1815d33ae: mov rcx, r8
    rcx = v7887;

    // 0x1815d33b1: shr rcx, 0x3c
    rcx = t184;

    // 0x1815d33b5: mov r9, r8
    r9 = v7887;

    // 0x1815d33b8: shr r9, 0x20
    r9 = t185;

    // 0x1815d33bc: shr r9, cl
    r9 = t186;

    // 0x1815d33c9: mov r15, r12
    r15 = v7876;

    // 0x1815d33cc: xor r15, r14
    r15 = t187;

    // 0x1815d33cf: imul r15, r14
    r15 = t188;

    // 0x1815d33d3: mov rcx, r15
    rcx = v7927;

    // 0x1815d33d6: shr rcx, 0x3c
    rcx = t189;

    // 0x1815d33da: mov rax, r15
    rax = v7927;

    // 0x1815d33dd: shr rax, 0x20
    rax = t190;

    // 0x1815d33e1: shr rax, cl
    rax = t191;

    // 0x1815d33e4: xor r9, r8
    r9 = t192;

    // 0x1815d33e7: imul r9, rdx
    r9 = t193;

    // 0x1815d33eb: xor rax, r15
    rax = t194;

    // 0x1815d33ee: imul rax, r14
    rax = t195;

    // 0x1815d33f2: xor r9, rax
    r9 = t196;

    // 0x1815d33ff: xor rdx, r9
    rdx = t197;

    // 0x1815d340c: mov r9, r12
    r9 = v7876;

    // 0x1815d340f: xor r9, r8
    r9 = t198;

    // 0x1815d3412: imul r9, r8
    r9 = t199;

    // 0x1815d3416: mov rcx, r9
    rcx = v8005;

    // 0x1815d3419: shr rcx, 0x3c
    rcx = t200;

    // 0x1815d341d: mov r14, r9
    r14 = v8005;

    // 0x1815d3420: shr r14, 0x20
    r14 = t201;

    // 0x1815d3424: shr r14, cl
    r14 = t202;

    // 0x1815d3427: xor r14, r9
    r14 = t203;

    // 0x1815d342a: imul r14, r8
    r14 = t204;

    // 0x1815d342e: xor r14, rax
    r14 = t205;

    // 0x1815d343b: xor r9, r14
    r9 = t206;

    // 0x1815d3448: mov r14, r12
    r14 = v7876;

    // 0x1815d344b: xor r14, r8
    r14 = t207;

    // 0x1815d344e: imul r14, r8
    r14 = t208;

    // 0x1815d3452: mov rcx, r14
    rcx = v8072;

    // 0x1815d3455: shr rcx, 0x3c
    rcx = t209;

    // 0x1815d3459: mov r15, r14
    r15 = v8072;

    // 0x1815d345c: shr r15, 0x20
    r15 = t210;

    // 0x1815d3460: shr r15, cl
    r15 = t211;

    // 0x1815d3463: or r9, rdx
    r9 = t212;

    // 0x1815d3466: xor r15, r14
    r15 = t213;

    // 0x1815d3469: imul r15, r8
    r15 = t214;

    // 0x1815d346d: xor r15, rax
    r15 = t215;

    // 0x1815d347a: xor rcx, r15
    rcx = t216;

    // 0x1815d347d: xor sil, dil
    rsi = t217;

    // 0x1815d3480: movzx edi, sil
    rdi = t218;

    // 0x1815d3484: mov rdx, qword ptr [rbp - 8]
    rdx = v7197;

    // 0x1815d3495: mov r13, qword ptr [rbp - 0x70]
    r13 = v4998;

    // 0x1815d3499: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2919;

    // 0x1815d34a0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7154;

    // 0x1815d34a8: lea rdi, [r15 + r10]
    rdi = v7096;

    // 0x1815d34c7: or rcx, r9
    rcx = t219;

    // 0x1815d34d4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6554;

    // 0x1815d34e9: sete r9b
    r9 = t220;

    // 0x1815d34fa: xor r12, r8
    r12 = t221;

    // 0x1815d34fd: imul r12, r8
    r12 = t222;

    // 0x1815d3501: mov rcx, r12
    rcx = v8261;

    // 0x1815d3504: shr rcx, 0x3c
    rcx = t223;

    // 0x1815d3508: mov r14, r12
    r14 = v8261;

    // 0x1815d350b: shr r14, 0x20
    r14 = t224;

    // 0x1815d350f: shr r14, cl
    r14 = t225;

    // 0x1815d3512: xor r14, r12
    r14 = t226;

    // 0x1815d3515: imul r14, r8
    r14 = t227;

    // 0x1815d3519: xor r14, rax
    r14 = t228;

    // 0x1815d351c: sub r14, r10
    r14 = t229;

    // 0x1815d351f: sub r14, rdx
    r14 = v8308;

    // 0x1815d3522: sub r14, r11
    r14 = v8316;

    // 0x1815d3525: sub r14, rdi
    r14 = v8324;

    // 0x1815d3532: add rax, r14
    rax = t230;

    // 0x1815d353c: add r10, r15
    r10 = v8350;

    // 0x1815d353f: add r10, rdi
    r10 = v8358;

    // 0x1815d3553: add rcx, rax
    rcx = v8376;

    // 0x1815d3564: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2859;

    // 0x1815d356b: mov rcx, qword ptr [rbp - 0x198]
    rcx = v2818;

    // 0x1815d3572: sub rcx, rax
    rcx = t231;

    // 0x1815d357f: add rdx, rcx
    rdx = t232;

    // 0x1815d3582: mov rcx, r9
    rcx = v8245;

    // 0x1815d3585: mov r12, r9
    r12 = v8245;

    // 0x1815d3588: mov r8, qword ptr [rbp - 0x18]
    r8 = v7126;

    // 0x1815d358c: or rcx, r8
    rcx = v8442;

    // 0x1815d3596: mov r15, r13
    r15 = v8174;

    // 0x1815d3599: mov rsi, r13
    rsi = v8174;

    // 0x1815d359c: mov r13, qword ptr [rbp - 8]
    r13 = v7197;

    // 0x1815d35a0: or rsi, r13
    rsi = v8466;

    // 0x1815d35aa: or rsi, rcx
    rsi = v8444;

    // 0x1815d35b4: mov rcx, rsi
    rcx = v8486;

    // 0x1815d35b7: or rcx, qword ptr [rbp - 0x188]
    rcx = v3708;

    // 0x1815d35be: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3599;

    // 0x1815d35c5: or rsi, qword ptr [rbp - 0x170]
    rsi = v3812;

    // 0x1815d35cc: or rsi, rcx
    rsi = v8506;

    // 0x1815d35e0: add rcx, rsi
    rcx = v8535;

    // 0x1815d35f7: mov r9, rdi
    r9 = v8409;

    // 0x1815d3615: mov rax, qword ptr [rbp - 0x88]
    rax = v2831;

    // 0x1815d361c: imul rdx, rax
    rdx = t233;

    // 0x1815d3620: add rax, rdi
    rax = t234;

    // 0x1815d3623: mov rsi, r8
    rsi = v8442;

    // 0x1815d3626: mov r11, r8
    r11 = v8442;

    // 0x1815d3629: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6994;

    // 0x1815d362d: or rsi, rbx
    rsi = v8611;

    // 0x1815d3630: mov r8, qword ptr [rbp - 0x38]
    r8 = v3829;

    // 0x1815d3634: or rsi, r8
    rsi = v8620;

    // 0x1815d363e: imul rsi, rax
    rsi = v8599;

    // 0x1815d3642: add rdx, rdi
    rdx = t235;

    // 0x1815d3645: mov r10, qword ptr [rbp - 0x140]
    r10 = v6274;

    // 0x1815d364c: add rdi, r10
    rdi = t236;

    // 0x1815d364f: sub rdi, rsi
    rdi = t237;

    // 0x1815d3652: sub rdx, rsi
    rdx = t238;

    // 0x1815d3655: sub rax, rsi
    rax = t239;

    // 0x1815d3658: add rsi, rcx
    rsi = t240;

    // 0x1815d365f: sub rdx, rdi
    rdx = v8670;

    // 0x1815d3662: sub rax, rdi
    rax = v8678;

    // 0x1815d3665: add rsi, rdi
    rsi = v8686;

    // 0x1815d3670: sub rax, rdx
    rax = v8706;

    // 0x1815d3673: add rsi, rdx
    rsi = v8714;

    // 0x1815d3680: add rcx, rsi
    rcx = t241;

    // 0x1815d3683: mov rdx, rcx
    rdx = v8755;

    // 0x1815d3689: mov r14, r9
    r14 = v8571;

    // 0x1815d3692: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3231;

    // 0x1815d36ab: add rdx, rax
    rdx = v8763;

    // 0x1815d36bf: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2953;

    // 0x1815d36c6: imul rax, rsi
    rax = t242;

    // 0x1815d36ca: mov rcx, r9
    rcx = v8786;

    // 0x1815d36d7: sub rax, r9
    rax = v8842;

    // 0x1815d36de: sub rcx, rax
    rcx = v8848;

    // 0x1815d36e1: add rax, r9
    rax = v8786;

    // 0x1815d36e4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3075;

    // 0x1815d36e8: add rdx, rcx
    rdx = v8895;

    // 0x1815d36eb: imul rdx, r8
    rdx = v8897;

    // 0x1815d36ef: add rax, rdx
    rax = v8905;

    // 0x1815d36f2: add rsi, rcx
    rsi = v8840;

    // 0x1815d36f5: sub rsi, rdx
    rsi = t243;

    // 0x1815d36f8: mov r8, qword ptr [rbp - 0x20]
    r8 = v8228;

    // 0x1815d36fc: add rcx, r8
    rcx = v8933;

    // 0x1815d3702: mov rdx, rsi
    rdx = v8925;

    // 0x1815d3709: add rax, rdx
    rax = v8909;

    // 0x1815d370c: sub rcx, rdx
    rcx = v8943;

    // 0x1815d370f: sub rsi, rdx
    rsi = v8925;

    // 0x1815d3716: add rax, rcx
    rax = v8957;

    // 0x1815d3719: mov rdx, rsi
    rdx = v8973;

    // 0x1815d371c: sub rdx, rcx
    rdx = v8993;

    // 0x1815d371f: or r15, r12
    r15 = v8440;

    // 0x1815d372d: add rdx, rax
    rdx = v8985;

    // 0x1815d3741: imul rax, qword ptr [rbp - 0x48]
    rax = t244;

    // 0x1815d3746: sub rax, r8
    rax = v9046;

    // 0x1815d374d: add rax, r8
    rax = v8933;

    // 0x1815d3754: mov r8, qword ptr [rbp - 0x60]
    r8 = v6015;

    // 0x1815d3758: mov r10, r8
    r10 = v9081;

    // 0x1815d375e: mov rsi, r10
    rsi = v9085;

    // 0x1815d3775: lea rax, [r10 + rdi]
    rax = v9094;

    // 0x1815d3780: mov r12, r8
    r12 = v9081;

    // 0x1815d3796: mov rax, qword ptr [rbp - 0x118]
    rax = v6110;

    // 0x1815d37a3: add r10, r8
    r10 = v9081;

    // 0x1815d37bc: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6064;

    // 0x1815d37f3: mov rdi, r8
    rdi = v9292;

    // 0x1815d37f6: xor rdi, rax
    rdi = v9299;

    // 0x1815d37fd: mov rcx, rdi
    rcx = v9310;

    // 0x1815d3804: mov r9, rdi
    r9 = v9310;

    // 0x1815d3825: mov rdi, r8
    rdi = v9292;

    // 0x1815d3828: xor rdi, rsi
    rdi = v9364;

    // 0x1815d382f: mov rcx, rdi
    rcx = v9375;

    // 0x1815d3836: mov rax, rdi
    rax = v9375;

    // 0x1815d3854: mov rdx, r8
    rdx = v9292;

    // 0x1815d3857: xor rdx, r14
    rdx = v9422;

    // 0x1815d385e: mov rcx, rdx
    rcx = v9433;

    // 0x1815d3865: mov rsi, rdx
    rsi = v9433;

    // 0x1815d3890: xor r8, rax
    r8 = v9489;

    // 0x1815d3897: mov rcx, r8
    rcx = v9498;

    // 0x1815d389e: mov rdx, r8
    rdx = v9498;

    // 0x1815d38ee: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9114;

    // 0x1815d38fa: mov r13, qword ptr [rbp - 0x60]
    r13 = v6015;

    // 0x1815d3908: sub rsi, rcx
    rsi = v9646;

    // 0x1815d390b: sub rsi, r13
    rsi = v9648;

    // 0x1815d3953: or r15, r10
    r15 = v9199;

    // 0x1815d3972: mov r9, r15
    r9 = v9758;

    // 0x1815d3975: xor r9, r8
    r9 = v9803;

    // 0x1815d397c: mov rcx, r9
    rcx = v9814;

    // 0x1815d3983: mov rdi, r9
    rdi = v9814;

    // 0x1815d39a0: mov r9, r15
    r9 = v9758;

    // 0x1815d39a3: xor r9, r8
    r9 = v9861;

    // 0x1815d39aa: mov rcx, r9
    rcx = v9872;

    // 0x1815d39b1: mov r10, r9
    r10 = v9872;

    // 0x1815d39dc: mov r10, r15
    r10 = v9758;

    // 0x1815d39df: xor r10, r9
    r10 = v9928;

    // 0x1815d39e6: mov rcx, r10
    rcx = v9939;

    // 0x1815d39ed: mov r11, r10
    r11 = v9939;

    // 0x1815d3a18: xor r15, r10
    r15 = v9995;

    // 0x1815d3a1f: mov rcx, r15
    rcx = v10004;

    // 0x1815d3a26: mov r11, r15
    r11 = v10004;

    // 0x1815d3a64: mov rax, qword ptr [rbp - 0x50]
    rax = v9629;

    // 0x1815d3a68: add rax, r13
    rax = v9644;

    // 0x1815d3a6e: add rax, rsi
    rax = v10124;

    // 0x1815d3acf: or rsi, rdx
    rsi = v10252;

    // 0x1815d3add: or r9, rsi
    r9 = v10273;

    // 0x1815d3ae0: mov r11, r9
    r11 = v10303;

    // 0x1815d3ae3: mov rax, qword ptr [rbp - 0x20]
    rax = v9062;

    // 0x1815d3ae7: sub r11, rax
    r11 = v10310;

    // 0x1815d3aea: imul r11, qword ptr [rbp - 0x38]
    r11 = v10314;

    // 0x1815d3aef: mov r12, qword ptr [rbp - 0x48]
    r12 = v3008;

    // 0x1815d3af3: sub r12, rax
    r12 = v10326;

    // 0x1815d3af6: sub r12, r11
    r12 = t245;

    // 0x1815d3b02: mov rax, qword ptr [rbp - 0x68]
    rax = v7266;

    // 0x1815d3b06: sub eax, dword ptr [rbp - 0x120]
    rax = t246;

    // 0x1815d3b10: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v7248;

    // 0x1815d3b17: dec rcx
    rcx = t247;

    // 0x1815d3b24: and rcx, rax
    rcx = t248;

    // 0x1815d3b2e: mov r10, qword ptr [rbp - 0x1d0]
    r10 = v7217;

    // 0x1815d3b35: adc r10d, -1
    r10 = t249;

    // 0x1815d3b39: shr r10d, 0x1e
    r10 = t250;

    // 0x1815d3b3d: and r10d, 1
    r10 = t251;

    // 0x1815d3b41: mov rax, qword ptr [rbp - 0x90]
    rax = v7397;

    // 0x1815d3b48: shr eax, 0x1e
    rax = t252;

    // 0x1815d3b4b: and eax, 1
    rax = t253;

    // 0x1815d3b4e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6248;

    // 0x1815d3b55: mov edx, ecx
    rdx = t103;

    // 0x1815d3b57: shr edx, 0x1e
    rdx = t254;

    // 0x1815d3b5a: and edx, 1
    rdx = t255;

    // 0x1815d3b5d: xor edx, eax
    rdx = t256;

    // 0x1815d3b5f: mov ebx, r10d
    rbx = t251;

    // 0x1815d3b62: xor bl, al
    rbx = t257;

    // 0x1815d3b64: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2859;

    // 0x1815d3b6e: mov r13, qword ptr [rbp - 0x1f8]
    r13 = v6203;

    // 0x1815d3b75: shr r13, cl
    r13 = t258;

    // 0x1815d3b82: mov r8, r13
    r8 = v10508;

    // 0x1815d3b85: xor r8, rsi
    r8 = t259;

    // 0x1815d3b88: imul r8, rsi
    r8 = t260;

    // 0x1815d3b8c: mov rcx, r8
    rcx = v10526;

    // 0x1815d3b8f: shr rcx, 0x3c
    rcx = t261;

    // 0x1815d3b93: mov rdi, r8
    rdi = v10526;

    // 0x1815d3b96: shr rdi, 0x20
    rdi = t262;

    // 0x1815d3b9a: shr rdi, cl
    rdi = t263;

    // 0x1815d3b9d: and bl, dl
    rbx = t264;

    // 0x1815d3b9f: xor bl, r10b
    rbx = t265;

    // 0x1815d3ba2: xor rdi, r8
    rdi = t266;

    // 0x1815d3ba5: imul rdi, rsi
    rdi = t267;

    // 0x1815d3bb3: mov r10, r13
    r10 = v10508;

    // 0x1815d3bb6: xor r10, r8
    r10 = t268;

    // 0x1815d3bb9: imul r10, r8
    r10 = t269;

    // 0x1815d3bbd: mov rcx, r10
    rcx = v10591;

    // 0x1815d3bc0: shr rcx, 0x3c
    rcx = t270;

    // 0x1815d3bc4: mov rsi, r10
    rsi = v10591;

    // 0x1815d3bc7: shr rsi, 0x20
    rsi = t271;

    // 0x1815d3bcb: shr rsi, cl
    rsi = t272;

    // 0x1815d3bce: xor rsi, r10
    rsi = t273;

    // 0x1815d3bd1: imul rsi, r8
    rsi = t274;

    // 0x1815d3bd5: xor rdi, rsi
    rdi = t275;

    // 0x1815d3be2: mov r14, r13
    r14 = v10508;

    // 0x1815d3be5: xor r14, r10
    r14 = t276;

    // 0x1815d3be8: imul r14, r10
    r14 = t277;

    // 0x1815d3bec: mov rcx, r14
    rcx = v10649;

    // 0x1815d3bef: shr rcx, 0x3c
    rcx = t278;

    // 0x1815d3bf3: mov r8, r14
    r8 = v10649;

    // 0x1815d3bf6: shr r8, 0x20
    r8 = t279;

    // 0x1815d3bfa: shr r8, cl
    r8 = t280;

    // 0x1815d3c07: xor r15, rdi
    r15 = t281;

    // 0x1815d3c0a: xor r8, r14
    r8 = t282;

    // 0x1815d3c0d: imul r8, r10
    r8 = t283;

    // 0x1815d3c11: xor r8, rsi
    r8 = t284;

    // 0x1815d3c1e: mov r14, r13
    r14 = v10508;

    // 0x1815d3c21: xor r14, rdi
    r14 = t285;

    // 0x1815d3c24: imul r14, rdi
    r14 = t286;

    // 0x1815d3c28: mov rcx, r14
    rcx = v10716;

    // 0x1815d3c2b: shr rcx, 0x3c
    rcx = t287;

    // 0x1815d3c2f: mov r10, r14
    r10 = v10716;

    // 0x1815d3c32: shr r10, 0x20
    r10 = t288;

    // 0x1815d3c36: shr r10, cl
    r10 = t289;

    // 0x1815d3c43: xor rcx, r8
    rcx = t290;

    // 0x1815d3c46: or rcx, r15
    rcx = t291;

    // 0x1815d3c49: xor r10, r14
    r10 = t292;

    // 0x1815d3c4c: imul r10, rdi
    r10 = t293;

    // 0x1815d3c50: xor r10, rsi
    r10 = t294;

    // 0x1815d3c5d: xor rsi, r10
    rsi = t295;

    // 0x1815d3c60: xor bl, 1
    rbx = t296;

    // 0x1815d3c63: or rsi, rcx
    rsi = t297;

    // 0x1815d3c66: setne cl
    rcx = t298;

    // 0x1815d3c69: and cl, bl
    rcx = t299;

    // 0x1815d3c6b: xor al, cl
    rax = t300;

    // 0x1815d3c6d: and al, dl
    rax = t301;

    // 0x1815d3c6f: xor al, cl
    rax = t302;

    // 0x1815d3c71: movzx r13d, al
    r13 = t303;

    // 0x1815d3c75: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10362;

    // 0x1815d3c79: imul ecx, r13d
    rcx = t304;

    // 0x1815d3c7d: add ecx, dword ptr [rbp - 0x120]
    rcx = t305;

    // 0x1815d3c88: mov edx, ecx
    rdx = t305;

    // 0x1815d3c8a: and edx, eax
    rdx = t306;

    // 0x1815d3c8c: shl edx, 5
    rdx = t307;

    // 0x1815d3c8f: mov ebx, ecx
    rbx = t305;

    // 0x1815d3c91: mov r8, rcx
    r8 = v10844;

    // 0x1815d3c94: shl ebx, 5
    rbx = t308;

    // 0x1815d3c9c: and ebx, esi
    rbx = t309;

    // 0x1815d3c9e: or ebx, edx
    rbx = t310;

    // 0x1815d3ca0: mov rdx, qword ptr [rbp - 0x210]
    rdx = v6218;

    // 0x1815d3ca7: shr rdx, 0x20
    rdx = t311;

    // 0x1815d3cab: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6248;

    // 0x1815d3cb2: lea edx, [rdx + rcx*2]
    rdx = t312;

    // 0x1815d3cb5: mov rcx, qword ptr [rbp - 0x200]
    rcx = v7338;

    // 0x1815d3cbc: shr rcx, 0x20
    rcx = t313;

    // 0x1815d3cc0: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7397;

    // 0x1815d3cc7: lea edi, [rcx + rdi*2]
    rdi = t314;

    // 0x1815d3cca: sub edi, edx
    rdi = t315;

    // 0x1815d3ccc: imul edi, r13d
    rdi = t316;

    // 0x1815d3cd0: add edi, edx
    rdi = t317;

    // 0x1815d3cd2: and eax, edi
    rax = t318;

    // 0x1815d3cd4: shl edi, 5
    rdi = t319;

    // 0x1815d3cd7: and edi, esi
    rdi = t320;

    // 0x1815d3cd9: shl eax, 5
    rax = t321;

    // 0x1815d3cdc: or edi, eax
    rdi = t322;

    // 0x1815d3cde: shr r8d, 0x1b
    r8 = t323;

    // 0x1815d3ce2: or r8d, edi
    r8 = t324;

    // 0x1815d3ce5: shl r8, 0x20
    r8 = t325;

    // 0x1815d3ce9: or rbx, r8
    rbx = t326;

    // 0x1815d3cec: lea rax, [r11 + r12]
    rax = v10322;

    // 0x1815d3cf0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9062;

    // 0x1815d3cf4: add rax, rcx
    rax = v11023;

    // 0x1815d3cf7: mov rdx, rbx
    rdx = v11016;

    // 0x1815d3cfa: sub rdx, rax
    rdx = t327;

    // 0x1815d3d07: mov r8, qword ptr [rbp - 0x30]
    r8 = v2859;

    // 0x1815d3d0e: mov rax, r10
    rax = v11049;

    // 0x1815d3d11: sub rax, rcx
    rax = v11056;

    // 0x1815d3d14: lea rsi, [rcx + r11]
    rsi = v10322;

    // 0x1815d3d20: sub rax, r12
    rax = v11068;

    // 0x1815d3d27: sub rax, rdx
    rax = v11080;

    // 0x1815d3d2a: add rsi, rdi
    rsi = v11066;

    // 0x1815d3d2d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10336;

    // 0x1815d3d31: sub rcx, rdi
    rcx = v11106;

    // 0x1815d3d49: add rsi, rax
    rsi = v11098;

    // 0x1815d3d4c: sub rcx, rax
    rcx = v11108;

    // 0x1815d3d4f: mov r12, qword ptr [rbp - 0x88]
    r12 = v9003;

    // 0x1815d3d5a: add rcx, rsi
    rcx = v11130;

    // 0x1815d3d61: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3021;

    // 0x1815d3d7d: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4531;

    // 0x1815d3d8b: or rsi, rax
    rsi = v11177;

    // 0x1815d3daa: add rdi, rcx
    rdi = v11224;

    // 0x1815d3dad: mov rcx, r8
    rcx = v11047;

    // 0x1815d3db8: or rsi, qword ptr [rbp - 0x180]
    rsi = v2887;

    // 0x1815d3dbf: or rsi, qword ptr [rbp - 0x10]
    rsi = v11249;

    // 0x1815d3dc3: or rsi, qword ptr [rbp - 0xa0]
    rsi = v11256;

    // 0x1815d3dca: imul rdi, rsi
    rdi = v11228;

    // 0x1815d3dd1: mov r14, qword ptr [rbp - 0x58]
    r14 = v6994;

    // 0x1815d3dd5: mov r8, r14
    r8 = v11282;

    // 0x1815d3dd8: mov rax, qword ptr [rbp - 0x160]
    rax = v3034;

    // 0x1815d3df1: add r11, rax
    r11 = v11286;

    // 0x1815d3df4: mov rcx, qword ptr [rbp - 0x218]
    rcx = v5974;

    // 0x1815d3dfb: sub rcx, rax
    rcx = t328;

    // 0x1815d3e0c: add rcx, rdx
    rcx = v11308;

    // 0x1815d3e0f: mov r15, qword ptr [rbp - 0x38]
    r15 = v3829;

    // 0x1815d3e13: imul rcx, r15
    rcx = v11322;

    // 0x1815d3e17: add r11, rcx
    r11 = t329;

    // 0x1815d3e1a: sub rdx, rcx
    rdx = t330;

    // 0x1815d3e25: add rdx, r11
    rdx = v11336;

    // 0x1815d3e28: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3047;

    // 0x1815d3e2f: mov rax, qword ptr [rbp - 0x1b8]
    rax = v8786;

    // 0x1815d3e36: sub r11, rax
    r11 = v11364;

    // 0x1815d3e39: mov r8, r14
    r8 = v11282;

    // 0x1815d3e40: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v8848;

    // 0x1815d3e47: sub rcx, r8
    rcx = v11382;

    // 0x1815d3e4a: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3231;

    // 0x1815d3e51: add r14, rcx
    r14 = v11384;

    // 0x1815d3e54: add rcx, qword ptr [rbp - 0x198]
    rcx = v2818;

    // 0x1815d3e5f: add r8, r14
    r8 = v11410;

    // 0x1815d3e62: sub rcx, r14
    rcx = v11402;

    // 0x1815d3e65: add rax, r8
    rax = v11414;

    // 0x1815d3e68: sub r11, r8
    r11 = v11368;

    // 0x1815d3e6b: mov r8, rcx
    r8 = v11422;

    // 0x1815d3e73: add rax, r8
    rax = v11448;

    // 0x1815d3e76: mov r14, rax
    r14 = v11452;

    // 0x1815d3e79: sub r11, r8
    r11 = v11438;

    // 0x1815d3e7c: sub rcx, r8
    rcx = v11422;

    // 0x1815d3e7f: mov r8, r11
    r8 = v11462;

    // 0x1815d3e82: mov rax, qword ptr [rbp - 8]
    rax = v7197;

    // 0x1815d3e8a: add r14, r8
    r14 = v11482;

    // 0x1815d3e8d: sub rcx, r8
    rcx = v11470;

    // 0x1815d3e94: add rcx, r14
    rcx = v11486;

    // 0x1815d3e97: mov r15, rcx
    r15 = v11506;

    // 0x1815d3ea4: imul r8, rsi
    r8 = v11516;

    // 0x1815d3eb5: imul rsi, qword ptr [rbp - 0x40]
    rsi = v2857;

    // 0x1815d3eba: mov r11, qword ptr [rbp - 0x178]
    r11 = v3388;

    // 0x1815d3ed6: add r11, qword ptr [rbp - 0x230]
    r11 = v5879;

    // 0x1815d3edd: mov r14, r11
    r14 = v11572;

    // 0x1815d3eea: mov r8, qword ptr [rbp - 0x260]
    r8 = v3060;

    // 0x1815d3ef1: imul r11, r8
    r11 = t331;

    // 0x1815d3ef5: sub r8, r14
    r8 = v11584;

    // 0x1815d3ef8: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v8622;

    // 0x1815d3eff: or rcx, rax
    rcx = v11598;

    // 0x1815d3f02: imul rcx, r8
    rcx = v11590;

    // 0x1815d3f06: sub r11, r14
    r11 = v11586;

    // 0x1815d3f09: add r14, rcx
    r14 = v11607;

    // 0x1815d3f0c: sub r11, rcx
    r11 = t332;

    // 0x1815d3f0f: sub r8, rcx
    r8 = t333;

    // 0x1815d3f17: add r14, r11
    r14 = v11619;

    // 0x1815d3f1a: sub r8, r11
    r8 = v11635;

    // 0x1815d3f1d: mov r11, qword ptr [rbp - 0x10]
    r11 = v8440;

    // 0x1815d3f25: add r8, r14
    r8 = v11647;

    // 0x1815d3f28: mov rax, qword ptr [rbp - 0x240]
    rax = v4332;

    // 0x1815d3f2f: or rax, qword ptr [rbp - 0x250]
    rax = t334;

    // 0x1815d3f36: mov r14, qword ptr [rbp - 0x180]
    r14 = v2887;

    // 0x1815d3f3d: or r11, r14
    r11 = v11686;

    // 0x1815d3f40: or rax, qword ptr [rbp - 0x258]
    rax = t335;

    // 0x1815d3f47: mov r12, qword ptr [rbp - 0x268]
    r12 = v2673;

    // 0x1815d3f4e: mov rax, qword ptr [rbp - 0x28]
    rax = v8388;

    // 0x1815d3f56: mov rax, qword ptr [rbp - 0xc0]
    rax = v8543;

    // 0x1815d3f62: mov rax, qword ptr [rbp - 0x1e0]
    rax = v8819;

    // 0x1815d3f6e: mov rax, qword ptr [rbp - 0xe8]
    rax = v9025;

    // 0x1815d3f7a: mov rax, qword ptr [rbp - 0x48]
    rax = v11152;

    // 0x1815d3fae: mov rsi, qword ptr [rbp - 0x248]
    rsi = v4364;

    // 0x1815d3fb5: not sil
    rsi = t336;

    // 0x1815d3fb8: setne al
    rax = t337;

    // 0x1815d3fbb: and al, sil
    rax = t338;

    // 0x1815d3fbe: movzx eax, al
    rax = t339;

    // 0x1815d3fc1: or rax, r11
    rax = t340;

    // 0x1815d3fce: imul rsi, rax
    rsi = t341;

    // 0x1815d3fdc: add rax, rsi
    rax = t342;

    // 0x1815d3fdf: imul rax, qword ptr [rbp - 0x148]
    rax = t343;

    // 0x1815d3fef: mov rax, r14
    rax = v11686;

    // 0x1815d3ff2: or rax, qword ptr [rbp - 0x168]
    rax = v11879;

    // 0x1815d3ff9: or rax, qword ptr [rbp - 0x100]
    rax = v11881;

    // 0x1815d4000: mov rsi, qword ptr [rbp - 0x270]
    rsi = v3088;

    // 0x1815d4007: mov r8, qword ptr [rbp - 0x138]
    r8 = v4972;

    // 0x1815d400e: sub rsi, r8
    rsi = v11895;

    // 0x1815d4011: mov r15, qword ptr [rbp - 0x88]
    r15 = v9003;

    // 0x1815d4018: or rax, r15
    rax = v11888;

    // 0x1815d401b: imul rax, rsi
    rax = v11899;

    // 0x1815d401f: add rax, r8
    rax = v11916;

    // 0x1815d402a: mov rax, qword ptr [rbp - 0x190]
    rax = v3599;

    // 0x1815d4031: or rax, qword ptr [rbp - 0x188]
    rax = v3708;

    // 0x1815d4038: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3812;

    // 0x1815d403f: mov r11, qword ptr [rbp - 0x18]
    r11 = v7126;

    // 0x1815d4043: or rdi, r11
    rdi = v11950;

    // 0x1815d4046: or rdi, rax
    rdi = v11941;

    // 0x1815d4049: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3101;

    // 0x1815d4050: sub rsi, r9
    rsi = t344;

    // 0x1815d405a: lea rax, [rdi + r9]
    rax = v10303;

    // 0x1815d405e: sub rbx, rax
    rbx = t345;

    // 0x1815d4061: mov r14, qword ptr [rbp - 8]
    r14 = v7197;

    // 0x1815d4069: sub r10, rdi
    r10 = v11980;

    // 0x1815d406c: sub r10, rbx
    r10 = v12004;

    // 0x1815d4084: add rax, rbx
    rax = v11988;

    // 0x1815d4087: add rbx, rdi
    rbx = v11976;

    // 0x1815d408a: sub rsi, rbx
    rsi = v11968;

    // 0x1815d408d: add rax, r10
    rax = v12034;

    // 0x1815d4090: sub rsi, r10
    rsi = v12050;

    // 0x1815d4097: add rsi, rax
    rsi = v12058;

    // 0x1815d40a2: mov rax, qword ptr [rbp - 0x140]
    rax = v6274;

    // 0x1815d40a9: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7574;

    // 0x1815d40b0: sub rcx, rax
    rcx = t346;

    // 0x1815d40b3: imul r13, rcx
    r13 = t347;

    // 0x1815d40b7: add r13, rax
    r13 = t348;

    // 0x1815d40c4: mov rax, qword ptr [rbp - 0x278]
    rax = v3114;

    // 0x1815d40cf: sub rax, r8
    rax = v12123;

    // 0x1815d40d2: mov r10, qword ptr [rbp - 0x58]
    r10 = v6994;

    // 0x1815d40d6: mov rsi, r10
    rsi = v12137;

    // 0x1815d40dd: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5186;

    // 0x1815d40e4: sub rcx, rsi
    rcx = v12145;

    // 0x1815d40e7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6015;

    // 0x1815d40eb: add rdi, rcx
    rdi = v12147;

    // 0x1815d40ee: add rdx, rcx
    rdx = v12147;

    // 0x1815d40f1: add r13, rcx
    r13 = v12113;

    // 0x1815d40f4: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3829;

    // 0x1815d40fc: add rsi, rdi
    rsi = v12183;

    // 0x1815d40ff: sub rdx, rdi
    rdx = v12165;

    // 0x1815d4102: sub r13, rdi
    r13 = v12173;

    // 0x1815d4105: add r8, rsi
    r8 = v12187;

    // 0x1815d4108: sub rax, rsi
    rax = v12129;

    // 0x1815d410f: mov r9, r11
    r9 = v11950;

    // 0x1815d4112: mov rcx, r8
    rcx = v12211;

    // 0x1815d4115: add rcx, rdx
    rcx = v12227;

    // 0x1815d4118: sub r13, rdx
    r13 = v12203;

    // 0x1815d411b: sub rax, rdx
    rax = v12219;

    // 0x1815d4122: add rcx, r13
    rcx = v12259;

    // 0x1815d4125: sub rax, r13
    rax = v12251;

    // 0x1815d412c: mov r13, r15
    r13 = v11907;

    // 0x1815d412f: add rax, rcx
    rax = v12263;

    // 0x1815d413a: mov rax, qword ptr [rbp - 0x228]
    rax = v6828;

    // 0x1815d4141: or rax, qword ptr [rbp - 0xc8]
    rax = v12304;

    // 0x1815d414f: or rax, qword ptr [rbp - 0xa0]
    rax = v12313;

    // 0x1815d4160: mov rcx, rax
    rcx = v12334;

    // 0x1815d416d: imul rax, rcx
    rax = v12343;

    // 0x1815d417e: imul rcx, qword ptr [rbp - 0x1a0]
    rcx = v3168;

    // 0x1815d418e: mov r8, r10
    r8 = v12137;

    // 0x1815d4191: mov rcx, r10
    rcx = v12137;

    // 0x1815d41ac: add rax, r8
    rax = v12384;

    // 0x1815d41af: imul rax, rbx
    rax = v12386;

    // 0x1815d41b3: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v2805;

    // 0x1815d41ba: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6690;

    // 0x1815d41e6: mov r15, r8
    r15 = v12418;

    // 0x1815d41ed: mov r8, r9
    r8 = v12231;

    // 0x1815d41f0: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3129;

    // 0x1815d4217: add r9, rbx
    r9 = v12444;

    // 0x1815d421a: mov r8, r10
    r8 = v12458;

    // 0x1815d421d: sub r8, rbx
    r8 = v12470;

    // 0x1815d4220: add r8, qword ptr [rbp - 0xa8]
    r8 = v5506;

    // 0x1815d4227: mov rbx, qword ptr [rbp - 8]
    rbx = v7197;

    // 0x1815d422f: add r9, r8
    r9 = v12490;

    // 0x1815d4232: sub r10, r8
    r10 = v12458;

    // 0x1815d4239: add r10, r9
    r10 = v12494;

    // 0x1815d4244: mov r9, r14
    r9 = v12400;

    // 0x1815d4247: add r9, rsi
    r9 = v12533;

    // 0x1815d4257: add rsi, rdi
    rsi = v12402;

    // 0x1815d4267: mov r10, qword ptr [rbp - 0x70]
    r10 = v8462;

    // 0x1815d426f: add rdi, r8
    rdi = v12563;

    // 0x1815d42af: add rcx, qword ptr [rbp - 0x280]
    rcx = v2844;

    // 0x1815d42b6: mov r9, r15
    r9 = v12436;

    // 0x1815d42b9: sub r9, rdx
    r9 = v12644;

    // 0x1815d42ce: sub r9, r8
    r9 = v12646;

    // 0x1815d42d8: sub r9, rsi
    r9 = v12662;

    // 0x1815d42e6: add rax, rdx
    rax = v12702;

    // 0x1815d42e9: add rax, r8
    rax = v12710;

    // 0x1815d42ec: add rax, rsi
    rax = v12718;

    // 0x1815d42ef: add rax, r9
    rax = v12726;

    // 0x1815d430a: pop rbp
    rbp = v2057;

    // 0x1803fba46: mov rsp, r12
    rsp = v11702;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11717;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11730;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11743;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11756;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v11274;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11356;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11514;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11669;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11864;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11920;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12078;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12285;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12359;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v12514;

    // 0x180005711: mov rax, rcx
    rax = v12800;

    // 0x18000571e: mov rsi, rcx
    rsi = v12800;

    // 0x180005725: mov r9, rsi
    r9 = v12902;

    // 0x18000572c: mov rcx, rsi
    rcx = v12902;

    // 0x180005749: movabs r9, 0xfeed422b32105bbe
    r9 = 0xfeed422b32105bbe;

    // 0x180005771: imul r10, rsi
    r10 = 0xc1724b43aec1405d;

    // 0x18000577f: xor r11, r10
    r11 = 0xca209cecc9566585;

    // 0x1800057fd: xor rax, r8
    rax = 0xd5ceabe855fa479;

    // 0x18000580b: sub r8, rcx
    r8 = 0xfa543acb8be4c6f4;

    // 0x18000580e: mov rcx, rax
    rcx = v12998;

    // 0x180005815: pop rdi
    rdi = v12786;

    // 0x180005816: pop rsi
    rsi = v12828;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t349;
    *(uint8_t*)0x7fff001fee4e = t350;
    *(uint8_t*)0x7fff001fee4d = t351;
    *(uint8_t*)0x7fff001fee4c = t352;
    *(uint8_t*)0x7fff001fee4b = t353;
    *(uint8_t*)0x7fff001fee4a = t354;
    *(uint8_t*)0x7fff001fee49 = t355;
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
    *(uint8_t*)0x7fff001fee7f = t356;
    *(uint8_t*)0x7fff001fee7e = t357;
    *(uint8_t*)0x7fff001fee7d = t358;
    *(uint8_t*)0x7fff001fee7c = t359;
    *(uint8_t*)0x7fff001fee7b = t360;
    *(uint8_t*)0x7fff001fee7a = t361;
    *(uint8_t*)0x7fff001fee79 = t362;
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
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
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
    *(uint8_t*)0x7fff001feebf = t370;
    *(uint8_t*)0x7fff001feebe = t371;
    *(uint8_t*)0x7fff001feebd = t372;
    *(uint8_t*)0x7fff001feebc = t373;
    *(uint8_t*)0x7fff001feebb = t374;
    *(uint8_t*)0x7fff001feeba = t375;
    *(uint8_t*)0x7fff001feeb9 = t376;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t377;
    *(uint8_t*)0x7fff001feec6 = t378;
    *(uint8_t*)0x7fff001feec5 = t379;
    *(uint8_t*)0x7fff001feec4 = t380;
    *(uint8_t*)0x7fff001feec3 = t381;
    *(uint8_t*)0x7fff001feec2 = t382;
    *(uint8_t*)0x7fff001feec1 = t383;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t384;
    *(uint8_t*)0x7fff001feee6 = t385;
    *(uint8_t*)0x7fff001feee5 = t386;
    *(uint8_t*)0x7fff001feee4 = t387;
    *(uint8_t*)0x7fff001feee3 = t388;
    *(uint8_t*)0x7fff001feee2 = t389;
    *(uint8_t*)0x7fff001feee1 = t390;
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
    *(uint8_t*)0x7fff001feeff = t391;
    *(uint8_t*)0x7fff001feefe = t392;
    *(uint8_t*)0x7fff001feefd = t393;
    *(uint8_t*)0x7fff001feefc = t394;
    *(uint8_t*)0x7fff001feefb = t395;
    *(uint8_t*)0x7fff001feefa = t396;
    *(uint8_t*)0x7fff001feef9 = t397;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t398;
    *(uint8_t*)0x7fff001fef0e = t399;
    *(uint8_t*)0x7fff001fef0d = t400;
    *(uint8_t*)0x7fff001fef0c = t401;
    *(uint8_t*)0x7fff001fef0b = t402;
    *(uint8_t*)0x7fff001fef0a = t403;
    *(uint8_t*)0x7fff001fef09 = t404;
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
    *(uint8_t*)0x7fff001fef37 = t405;
    *(uint8_t*)0x7fff001fef36 = t406;
    *(uint8_t*)0x7fff001fef35 = t407;
    *(uint8_t*)0x7fff001fef34 = t408;
    *(uint8_t*)0x7fff001fef33 = t409;
    *(uint8_t*)0x7fff001fef32 = t410;
    *(uint8_t*)0x7fff001fef31 = t411;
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
    *(uint8_t*)0x7fff001fef67 = t412;
    *(uint8_t*)0x7fff001fef66 = t413;
    *(uint8_t*)0x7fff001fef65 = t414;
    *(uint8_t*)0x7fff001fef64 = t415;
    *(uint8_t*)0x7fff001fef63 = t416;
    *(uint8_t*)0x7fff001fef62 = t417;
    *(uint8_t*)0x7fff001fef61 = t418;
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
    *(uint8_t*)0x7fff001fef7f = t419;
    *(uint8_t*)0x7fff001fef7e = t420;
    *(uint8_t*)0x7fff001fef7d = t421;
    *(uint8_t*)0x7fff001fef7c = t422;
    *(uint8_t*)0x7fff001fef7b = t423;
    *(uint8_t*)0x7fff001fef7a = t424;
    *(uint8_t*)0x7fff001fef79 = t425;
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
    *(uint8_t*)0x7fff001fefbf = t426;
    *(uint8_t*)0x7fff001fefbe = t427;
    *(uint8_t*)0x7fff001fefbd = t428;
    *(uint8_t*)0x7fff001fefbc = t429;
    *(uint8_t*)0x7fff001fefbb = t430;
    *(uint8_t*)0x7fff001fefba = t431;
    *(uint8_t*)0x7fff001fefb9 = t432;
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

    // 0x1803d8589: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801fb85b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801fb869: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801fb87e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1815d2412: push rbp
    *(uint8_t*)0x7fff001fee37 = t426;
    *(uint8_t*)0x7fff001fee36 = t427;
    *(uint8_t*)0x7fff001fee35 = t428;
    *(uint8_t*)0x7fff001fee34 = t429;
    *(uint8_t*)0x7fff001fee33 = t430;
    *(uint8_t*)0x7fff001fee32 = t431;
    *(uint8_t*)0x7fff001fee31 = t432;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815d2421: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0xeb;
    *(uint8_t*)0x7fff001fec8e = 0xf5;
    *(uint8_t*)0x7fff001fec8d = 0x54;
    *(uint8_t*)0x7fff001fec8c = 0x62;
    *(uint8_t*)0x7fff001fec8b = 0xa2;
    *(uint8_t*)0x7fff001fec8a = 0xce;
    *(uint8_t*)0x7fff001fec89 = 0x64;
    *(uint64_t*)0x7fff001fec88 = v2805;

    // 0x1815d242d: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t433;
    *(uint8_t*)0x7fff001fec9e = t434;
    *(uint8_t*)0x7fff001fec9d = t435;
    *(uint8_t*)0x7fff001fec9c = t436;
    *(uint8_t*)0x7fff001fec9b = t437;
    *(uint8_t*)0x7fff001fec9a = t438;
    *(uint8_t*)0x7fff001fec99 = t439;
    *(uint64_t*)0x7fff001fec98 = v2818;

    // 0x1815d2439: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t440;
    *(uint8_t*)0x7fff001fedae = t441;
    *(uint8_t*)0x7fff001fedad = t442;
    *(uint8_t*)0x7fff001fedac = t443;
    *(uint8_t*)0x7fff001fedab = t444;
    *(uint8_t*)0x7fff001fedaa = t445;
    *(uint8_t*)0x7fff001feda9 = t446;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x1815d2445: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x1;
    *(uint8_t*)0x7fff001febb3 = 0x7f;
    *(uint8_t*)0x7fff001febb2 = 0xff;
    *(uint8_t*)0x7fff001febb1 = 0xb6;
    *(uint64_t*)0x7fff001febb0 = v2844;

    // 0x1815d2475: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdd435fdb4b1c49d1;

    // 0x1815d247b: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v2887;

    // 0x1815d248e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdd435fdb4b1c49d2;

    // 0x1815d24b9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t447;
    *(uint8_t*)0x7fff001fed4e = t448;
    *(uint8_t*)0x7fff001fed4d = t449;
    *(uint8_t*)0x7fff001fed4c = t450;
    *(uint8_t*)0x7fff001fed4b = t451;
    *(uint8_t*)0x7fff001fed4a = t452;
    *(uint8_t*)0x7fff001fed49 = t453;
    *(uint64_t*)0x7fff001fed48 = v2953;

    // 0x1815d24c7: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2857;

    // 0x1815d24ce: mov qword ptr [rbp - 0x268], r12
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x7f;
    *(uint8_t*)0x7fff001febcc = 0xff;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x1f;
    *(uint8_t*)0x7fff001febc9 = 0xee;
    *(uint64_t*)0x7fff001febc8 = v2673;

    // 0x1815d24dd: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t454;
    *(uint8_t*)0x7fff001fedee = t455;
    *(uint8_t*)0x7fff001feded = t456;
    *(uint8_t*)0x7fff001fedec = t457;
    *(uint8_t*)0x7fff001fedeb = t458;
    *(uint8_t*)0x7fff001fedea = t459;
    *(uint8_t*)0x7fff001fede9 = t460;
    *(uint64_t*)0x7fff001fede8 = v3008;

    // 0x1815d24e9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3021;

    // 0x1815d24f8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t461;
    *(uint8_t*)0x7fff001fecd6 = t462;
    *(uint8_t*)0x7fff001fecd5 = t463;
    *(uint8_t*)0x7fff001fecd4 = t464;
    *(uint8_t*)0x7fff001fecd3 = t465;
    *(uint8_t*)0x7fff001fecd2 = t466;
    *(uint8_t*)0x7fff001fecd1 = t467;
    *(uint64_t*)0x7fff001fecd0 = v3034;

    // 0x1815d2507: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t468;
    *(uint8_t*)0x7fff001fed56 = t469;
    *(uint8_t*)0x7fff001fed55 = t470;
    *(uint8_t*)0x7fff001fed54 = t471;
    *(uint8_t*)0x7fff001fed53 = t472;
    *(uint8_t*)0x7fff001fed52 = t473;
    *(uint8_t*)0x7fff001fed51 = t474;
    *(uint64_t*)0x7fff001fed50 = v3047;

    // 0x1815d2516: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t475;
    *(uint8_t*)0x7fff001febd6 = t476;
    *(uint8_t*)0x7fff001febd5 = t477;
    *(uint8_t*)0x7fff001febd4 = t478;
    *(uint8_t*)0x7fff001febd3 = t479;
    *(uint8_t*)0x7fff001febd2 = t480;
    *(uint8_t*)0x7fff001febd1 = t481;
    *(uint64_t*)0x7fff001febd0 = v3060;

    // 0x1815d252d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3075;

    // 0x1815d2539: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = t482;
    *(uint8_t*)0x7fff001febc6 = t483;
    *(uint8_t*)0x7fff001febc5 = t484;
    *(uint8_t*)0x7fff001febc4 = t485;
    *(uint8_t*)0x7fff001febc3 = t486;
    *(uint8_t*)0x7fff001febc2 = t487;
    *(uint8_t*)0x7fff001febc1 = t488;
    *(uint64_t*)0x7fff001febc0 = v3088;

    // 0x1815d2548: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t489;
    *(uint8_t*)0x7fff001fecde = t490;
    *(uint8_t*)0x7fff001fecdd = t491;
    *(uint8_t*)0x7fff001fecdc = t492;
    *(uint8_t*)0x7fff001fecdb = t493;
    *(uint8_t*)0x7fff001fecda = t494;
    *(uint8_t*)0x7fff001fecd9 = t495;
    *(uint64_t*)0x7fff001fecd8 = v3101;

    // 0x1815d2557: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3114;

    // 0x1815d256e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3129;

    // 0x1815d2587: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff167 = t482;
    *(uint8_t*)0x7fff001ff166 = t483;
    *(uint8_t*)0x7fff001ff165 = t484;
    *(uint8_t*)0x7fff001ff164 = t485;
    *(uint8_t*)0x7fff001ff163 = t486;
    *(uint8_t*)0x7fff001ff162 = t487;
    *(uint8_t*)0x7fff001ff161 = t488;
    *(uint64_t*)0x7fff001ff160 = v3088;

    // 0x1815d25b4: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2919;

    // 0x1815d25e0: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xb6;
    *(uint8_t*)0x7fff001fee06 = 0xda;
    *(uint8_t*)0x7fff001fee05 = 0xec;
    *(uint8_t*)0x7fff001fee04 = 0x62;
    *(uint8_t*)0x7fff001fee03 = 0x62;
    *(uint8_t*)0x7fff001fee02 = 0x7a;
    *(uint8_t*)0x7fff001fee01 = 0xf9;
    *(uint64_t*)0x7fff001fee00 = v2859;

    // 0x1815d25f8: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t496;
    *(uint8_t*)0x7fff001fec96 = t497;
    *(uint8_t*)0x7fff001fec95 = t498;
    *(uint8_t*)0x7fff001fec94 = t499;
    *(uint8_t*)0x7fff001fec93 = t500;
    *(uint8_t*)0x7fff001fec92 = t501;
    *(uint8_t*)0x7fff001fec91 = t502;
    *(uint64_t*)0x7fff001fec90 = v3168;

    // 0x1815d2613: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3306;

    // 0x1815d264b: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3231;

    // 0x1815d265c: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3388;

    // 0x1815d266a: cmp rdi, rcx
    *(bytes<0>*)<sym> = v3413;

    // 0x1815d2671: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1815d26f0: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3599;

    // 0x1815d2701: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3467;

    // 0x1815d272a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3561;

    // 0x1815d2741: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3708;

    // 0x1815d278c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d2793: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3812;

    // 0x1815d27a4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3829;

    // 0x1815d27de: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t503;
    *(uint8_t*)0x7fff001fecee = t504;
    *(uint8_t*)0x7fff001feced = t505;
    *(uint8_t*)0x7fff001fecec = t506;
    *(uint8_t*)0x7fff001feceb = t507;
    *(uint8_t*)0x7fff001fecea = t508;
    *(uint8_t*)0x7fff001fece9 = t509;
    *(uint64_t*)0x7fff001fece8 = v3073;

    // 0x1815d27eb: cmp rcx, rbx
    *(bytes<0>*)<sym> = t510;

    // 0x1815d27ee: adc r11d, 0
    *(bytes<0>*)<sym> = t511;

    // 0x1815d27f2: cmp rbx, 1
    *(bytes<0>*)<sym> = 0x177d8f053;

    // 0x1815d27f6: adc r11d, -1
    *(bytes<0>*)<sym> = t512;

    // 0x1815d27fa: sub r11d, edi
    *(bytes<0>*)<sym> = t513;

    // 0x1815d2808: mov r14d, edi
    *(bytes<0>*)<sym> = t514;

    // 0x1815d280b: xor r14d, r9d
    *(bytes<0>*)<sym> = t515;

    // 0x1815d2811: shr ebx, 0x1e
    *(bytes<0>*)<sym> = t516;

    // 0x1815d2814: and ebx, 1
    *(bytes<0>*)<sym> = t517;

    // 0x1815d288f: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = t518;
    *(uint8_t*)0x7fff001febe6 = t519;
    *(uint8_t*)0x7fff001febe5 = t520;
    *(uint8_t*)0x7fff001febe4 = t521;
    *(uint8_t*)0x7fff001febe3 = t522;
    *(uint8_t*)0x7fff001febe2 = t523;
    *(uint8_t*)0x7fff001febe1 = t524;
    *(uint64_t*)0x7fff001febe0 = v4162;

    // 0x1815d28d2: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t525;
    *(uint8_t*)0x7fff001febde = t526;
    *(uint8_t*)0x7fff001febdd = t527;
    *(uint8_t*)0x7fff001febdc = t528;
    *(uint8_t*)0x7fff001febdb = t529;
    *(uint8_t*)0x7fff001febda = t530;
    *(uint8_t*)0x7fff001febd9 = t531;
    *(uint64_t*)0x7fff001febd8 = v4240;

    // 0x1815d291a: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = t532;
    *(uint8_t*)0x7fff001febf6 = t533;
    *(uint8_t*)0x7fff001febf5 = t534;
    *(uint8_t*)0x7fff001febf4 = t535;
    *(uint8_t*)0x7fff001febf3 = t536;
    *(uint8_t*)0x7fff001febf2 = t537;
    *(uint8_t*)0x7fff001febf1 = t538;
    *(uint64_t*)0x7fff001febf0 = v4332;

    // 0x1815d2929: and ecx, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x1815d292b: movzx eax, dil
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x1815d292f: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = t542;
    *(uint8_t*)0x7fff001febee = t543;
    *(uint8_t*)0x7fff001febed = t544;
    *(uint8_t*)0x7fff001febec = t545;
    *(uint8_t*)0x7fff001febeb = t546;
    *(uint8_t*)0x7fff001febea = t547;
    *(uint8_t*)0x7fff001febe9 = t548;
    *(uint64_t*)0x7fff001febe8 = v4364;

    // 0x1815d297f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4478;

    // 0x1815d29a3: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4531;

    // 0x1815d29b1: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4549;

    // 0x1815d29bb: cmp rdi, r11
    *(bytes<0>*)<sym> = v4569;

    // 0x1815d29c3: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1815d2a41: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4757;

    // 0x1815d2a55: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4625;

    // 0x1815d2a7e: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4719;

    // 0x1815d2a98: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v4866;

    // 0x1815d2ae3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d2af7: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4974;

    // 0x1815d2b33: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d2b9c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4972;

    // 0x1815d2ba9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5186;

    // 0x1815d2bc4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t549;
    *(uint8_t*)0x7fff001fedd6 = t550;
    *(uint8_t*)0x7fff001fedd5 = t551;
    *(uint8_t*)0x7fff001fedd4 = t552;
    *(uint8_t*)0x7fff001fedd3 = t553;
    *(uint8_t*)0x7fff001fedd2 = t554;
    *(uint8_t*)0x7fff001fedd1 = t555;
    *(uint64_t*)0x7fff001fedd0 = v5221;

    // 0x1815d2bd9: cmp rcx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v5244;

    // 0x1815d2c1c: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5139;

    // 0x1815d2c26: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t556;
    *(uint8_t*)0x7fff001fedc6 = t557;
    *(uint8_t*)0x7fff001fedc5 = t558;
    *(uint8_t*)0x7fff001fedc4 = t559;
    *(uint8_t*)0x7fff001fedc3 = t560;
    *(uint8_t*)0x7fff001fedc2 = t561;
    *(uint8_t*)0x7fff001fedc1 = t562;
    *(uint64_t*)0x7fff001fedc0 = v4998;

    // 0x1815d2c39: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5394;

    // 0x1815d2c57: cmp rcx, 1
    *(bytes<0>*)<sym> = t563;

    // 0x1815d2c62: adc ebx, -1
    *(bytes<0>*)<sym> = t564;

    // 0x1815d2c65: sub ebx, r12d
    *(bytes<0>*)<sym> = t565;

    // 0x1815d2c6e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t566;

    // 0x1815d2c71: adc ebx, 0
    *(bytes<0>*)<sym> = t567;

    // 0x1815d2c7d: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t568;
    *(uint8_t*)0x7fff001fed8e = t569;
    *(uint8_t*)0x7fff001fed8d = t570;
    *(uint8_t*)0x7fff001fed8c = t571;
    *(uint8_t*)0x7fff001fed8b = t572;
    *(uint8_t*)0x7fff001fed8a = t573;
    *(uint8_t*)0x7fff001fed89 = t574;
    *(uint64_t*)0x7fff001fed88 = v5506;

    // 0x1815d2cb2: shr esi, 0x1e
    *(bytes<0>*)<sym> = t575;

    // 0x1815d2cb5: and esi, 1
    *(bytes<0>*)<sym> = t576;

    // 0x1815d2cb8: mov dword ptr [rbp - 0x20], esi
    *(uint8_t*)0x7fff001fee13 = t577;
    *(uint8_t*)0x7fff001fee12 = t578;
    *(uint8_t*)0x7fff001fee11 = t579;
    *(uint32_t*)0x7fff001fee10 = v5570;

    // 0x1815d2ccc: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t580;
    *(uint8_t*)0x7fff001fed66 = t581;
    *(uint8_t*)0x7fff001fed65 = t582;
    *(uint8_t*)0x7fff001fed64 = t583;
    *(uint8_t*)0x7fff001fed63 = t584;
    *(uint8_t*)0x7fff001fed62 = t585;
    *(uint8_t*)0x7fff001fed61 = t586;
    *(uint64_t*)0x7fff001fed60 = v5599;

    // 0x1815d2ce6: cmp rdi, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v5626;

    // 0x1815d2d59: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v5800;

    // 0x1815d2da1: mov qword ptr [rbp - 0x230], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v5879;

    // 0x1815d2da8: cmp rdi, r8
    *(bytes<0>*)<sym> = v5870;

    // 0x1815d2dc4: mov dword ptr [r13 + rax], esi
    *(uint8_t*)0x7fff001fedb3 = t587;
    *(uint8_t*)0x7fff001fedb2 = t588;
    *(uint8_t*)0x7fff001fedb1 = t589;
    *(uint32_t*)0x7fff001fedb0 = t590;

    // 0x1815d2dc9: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1815d2dd5: mov qword ptr [r11 + rax], rdx
    *(uint8_t*)0x7fff001fedb7 = t591;
    *(uint8_t*)0x7fff001fedb6 = t592;
    *(uint8_t*)0x7fff001fedb5 = t593;
    *(uint8_t*)0x7fff001fedb4 = t594;
    *(uint8_t*)0x7fff001fedb3 = t595;
    *(uint8_t*)0x7fff001fedb2 = t596;
    *(uint8_t*)0x7fff001fedb1 = t597;
    *(uint64_t*)0x7fff001fedb0 = v5944;

    // 0x1815d2de6: mov qword ptr [rbp - 0x218], r8
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v5974;

    // 0x1815d2df3: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x1815d2dff: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6015;

    // 0x1815d2e09: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6035;

    // 0x1815d2e1e: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v6064;

    // 0x1815d2e27: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1815d2e2d: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v6097;

    // 0x1815d2e37: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6110;

    // 0x1815d2e81: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t598;
    *(uint8_t*)0x7fff001fed16 = t599;
    *(uint8_t*)0x7fff001fed15 = t600;
    *(uint8_t*)0x7fff001fed14 = t601;
    *(uint8_t*)0x7fff001fed13 = t602;
    *(uint8_t*)0x7fff001fed12 = t603;
    *(uint8_t*)0x7fff001fed11 = t604;
    *(uint64_t*)0x7fff001fed10 = v6201;

    // 0x1815d2e95: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t605;
    *(uint8_t*)0x7fff001fec26 = t606;
    *(uint8_t*)0x7fff001fec25 = t607;
    *(uint8_t*)0x7fff001fec24 = t608;
    *(uint8_t*)0x7fff001fec23 = t609;
    *(uint8_t*)0x7fff001fec22 = t610;
    *(uint8_t*)0x7fff001fec21 = t611;
    *(uint64_t*)0x7fff001fec20 = v6218;

    // 0x1815d2e9c: cmp rdx, 1
    *(bytes<0>*)<sym> = t612;

    // 0x1815d2ea0: mov r8d, r12d
    *(bytes<0>*)<sym> = t613;

    // 0x1815d2ea3: adc r8d, 0
    *(bytes<0>*)<sym> = t614;

    // 0x1815d2ea7: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t615;
    *(uint8_t*)0x7fff001fed0e = t616;
    *(uint8_t*)0x7fff001fed0d = t617;
    *(uint8_t*)0x7fff001fed0c = t618;
    *(uint8_t*)0x7fff001fed0b = t619;
    *(uint8_t*)0x7fff001fed0a = t620;
    *(uint8_t*)0x7fff001fed09 = t621;
    *(uint64_t*)0x7fff001fed08 = v6248;

    // 0x1815d2eb5: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t622;
    *(uint8_t*)0x7fff001fecf6 = t623;
    *(uint8_t*)0x7fff001fecf5 = t624;
    *(uint8_t*)0x7fff001fecf4 = t625;
    *(uint8_t*)0x7fff001fecf3 = t626;
    *(uint8_t*)0x7fff001fecf2 = t627;
    *(uint8_t*)0x7fff001fecf1 = t628;
    *(uint64_t*)0x7fff001fecf0 = v6274;

    // 0x1815d2f34: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6416;

    // 0x1815d2f9d: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v6554;

    // 0x1815d300c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x25;
    *(uint8_t*)0x7fff001fed5e = 0xb8;
    *(uint8_t*)0x7fff001fed5d = 0x37;
    *(uint8_t*)0x7fff001fed5c = 0xbb;
    *(uint8_t*)0x7fff001fed5b = 0xb;
    *(uint8_t*)0x7fff001fed5a = 0x56;
    *(uint8_t*)0x7fff001fed59 = 0xb1;
    *(uint64_t*)0x7fff001fed58 = v6690;

    // 0x1815d3035: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v6741;

    // 0x1815d307d: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v6828;

    // 0x1815d30cb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x65454b83ebe17692;

    // 0x1815d30d1: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v6939;

    // 0x1815d3105: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6994;

    // 0x1815d316f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7126;

    // 0x1815d3184: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7154;

    // 0x1815d31a1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7197;

    // 0x1815d31ac: add r12d, eax
    *(bytes<0>*)<sym> = t629;

    // 0x1815d31b2: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t630;
    *(uint8_t*)0x7fff001fec66 = t631;
    *(uint8_t*)0x7fff001fec65 = t632;
    *(uint8_t*)0x7fff001fec64 = t633;
    *(uint8_t*)0x7fff001fec63 = t634;
    *(uint8_t*)0x7fff001fec62 = t635;
    *(uint8_t*)0x7fff001fec61 = t636;
    *(uint64_t*)0x7fff001fec60 = v7217;

    // 0x1815d31d3: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t637;
    *(uint8_t*)0x7fff001fec46 = t638;
    *(uint8_t*)0x7fff001fec45 = t639;
    *(uint8_t*)0x7fff001fec44 = t640;
    *(uint8_t*)0x7fff001fec43 = t641;
    *(uint8_t*)0x7fff001fec42 = t642;
    *(uint8_t*)0x7fff001fec41 = t643;
    *(uint64_t*)0x7fff001fec40 = v7248;

    // 0x1815d31da: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t644;
    *(uint8_t*)0x7fff001fedce = t645;
    *(uint8_t*)0x7fff001fedcd = t646;
    *(uint8_t*)0x7fff001fedcc = t647;
    *(uint8_t*)0x7fff001fedcb = t648;
    *(uint8_t*)0x7fff001fedca = t649;
    *(uint8_t*)0x7fff001fedc9 = t650;
    *(uint64_t*)0x7fff001fedc8 = v7266;

    // 0x1815d31e1: mov qword ptr [rbp - 0x1f8], rbx
    *(uint8_t*)0x7fff001fec3f = t651;
    *(uint8_t*)0x7fff001fec3e = t652;
    *(uint8_t*)0x7fff001fec3d = t653;
    *(uint8_t*)0x7fff001fec3c = t654;
    *(uint8_t*)0x7fff001fec3b = t655;
    *(uint8_t*)0x7fff001fec3a = t656;
    *(uint8_t*)0x7fff001fec39 = t657;
    *(uint64_t*)0x7fff001fec38 = v6203;

    // 0x1815d31f0: cmp r15, rcx
    *(bytes<0>*)<sym> = t658;

    // 0x1815d31f3: mov qword ptr [rbp - 0x1d8], r15
    *(uint8_t*)0x7fff001fec5f = t659;
    *(uint8_t*)0x7fff001fec5e = t660;
    *(uint8_t*)0x7fff001fec5d = t661;
    *(uint8_t*)0x7fff001fec5c = t662;
    *(uint8_t*)0x7fff001fec5b = t663;
    *(uint8_t*)0x7fff001fec5a = t664;
    *(uint8_t*)0x7fff001fec59 = t665;
    *(uint64_t*)0x7fff001fec58 = v7259;

    // 0x1815d3212: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001fedb7 = t666;
    *(uint8_t*)0x7fff001fedb6 = t667;
    *(uint8_t*)0x7fff001fedb5 = t668;
    *(uint8_t*)0x7fff001fedb4 = t669;
    *(uint8_t*)0x7fff001fedb3 = t670;
    *(uint8_t*)0x7fff001fedb2 = t671;
    *(uint8_t*)0x7fff001fedb1 = t672;
    *(uint64_t*)0x7fff001fedb0 = v7344;

    // 0x1815d3220: cmp rcx, rdi
    *(bytes<0>*)<sym> = t673;

    // 0x1815d3226: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = t674;
    *(uint8_t*)0x7fff001fec36 = t675;
    *(uint8_t*)0x7fff001fec35 = t676;
    *(uint8_t*)0x7fff001fec34 = t677;
    *(uint8_t*)0x7fff001fec33 = t678;
    *(uint8_t*)0x7fff001fec32 = t679;
    *(uint8_t*)0x7fff001fec31 = t680;
    *(uint64_t*)0x7fff001fec30 = v7338;

    // 0x1815d322d: lea edi, [r12 + rax]
    *(bytes<0>*)<sym> = t681;

    // 0x1815d3231: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t682;
    *(uint8_t*)0x7fff001feda6 = t683;
    *(uint8_t*)0x7fff001feda5 = t684;
    *(uint8_t*)0x7fff001feda4 = t685;
    *(uint8_t*)0x7fff001feda3 = t686;
    *(uint8_t*)0x7fff001feda2 = t687;
    *(uint8_t*)0x7fff001feda1 = t688;
    *(uint64_t*)0x7fff001feda0 = v7397;

    // 0x1815d3238: adc r12d, eax
    *(bytes<0>*)<sym> = t689;

    // 0x1815d324c: mov qword ptr [rax + rcx], r8
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v6334;

    // 0x1815d3250: add r12d, 0x7c000000
    *(bytes<0>*)<sym> = t690;

    // 0x1815d3257: shr r12d, 0x1e
    *(bytes<0>*)<sym> = t691;

    // 0x1815d325b: and r12d, 1
    *(bytes<0>*)<sym> = t692;

    // 0x1815d3269: test r15, r15
    *(bytes<0>*)<sym> = v7259;

    // 0x1815d326f: lea edx, [rcx + r14]
    *(bytes<0>*)<sym> = t693;

    // 0x1815d3273: neg edx
    *(bytes<0>*)<sym> = t694;

    // 0x1815d3275: add edx, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x1815d3277: add edx, 0x3ffffff
    *(bytes<0>*)<sym> = t696;

    // 0x1815d327d: shr edx, 0x1e
    *(bytes<0>*)<sym> = t697;

    // 0x1815d3280: and edx, 1
    *(bytes<0>*)<sym> = t698;

    // 0x1815d3283: xor edx, esi
    *(bytes<0>*)<sym> = t699;

    // 0x1815d3309: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t700;
    *(uint8_t*)0x7fff001fed66 = t701;
    *(uint8_t*)0x7fff001fed65 = t702;
    *(uint8_t*)0x7fff001fed64 = t703;
    *(uint8_t*)0x7fff001fed63 = t704;
    *(uint8_t*)0x7fff001fed62 = t705;
    *(uint8_t*)0x7fff001fed61 = t706;
    *(uint64_t*)0x7fff001fed60 = v7574;

    // 0x1815d3480: movzx edi, sil
    *(bytes<0>*)<sym> = t707;
    *(bytes<0>*)<sym> = t708;

    // 0x1815d348a: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8148;

    // 0x1815d34df: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8228;

    // 0x1815d3556: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xdd;
    *(uint8_t*)0x7fff001fee0e = 0x54;
    *(uint8_t*)0x7fff001fee0d = 0x87;
    *(uint8_t*)0x7fff001fee0c = 0x43;
    *(uint8_t*)0x7fff001fee0b = 0x20;
    *(uint8_t*)0x7fff001fee0a = 0xe7;
    *(uint8_t*)0x7fff001fee09 = 0x42;
    *(uint64_t*)0x7fff001fee08 = v8388;

    // 0x1815d358f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8444;

    // 0x1815d35a3: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8468;

    // 0x1815d35ad: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v8486;

    // 0x1815d35e3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x3;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v8543;

    // 0x1815d3637: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v8622;

    // 0x1815d3668: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8462;

    // 0x1815d369c: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8786;

    // 0x1815d36a3: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8440;

    // 0x1815d36ae: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t709;
    *(uint8_t*)0x7fff001fec56 = t710;
    *(uint8_t*)0x7fff001fec55 = t711;
    *(uint8_t*)0x7fff001fec54 = t712;
    *(uint8_t*)0x7fff001fec53 = t713;
    *(uint8_t*)0x7fff001fec52 = t714;
    *(uint8_t*)0x7fff001fec51 = t715;
    *(uint64_t*)0x7fff001fec50 = v8819;

    // 0x1815d36d0: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8848;

    // 0x1815d3722: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9003;

    // 0x1815d3730: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v9025;

    // 0x1815d3750: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9062;

    // 0x1815d376e: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9096;

    // 0x1815d3779: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9114;

    // 0x1815d3787: cmp rax, rsi
    *(bytes<0>*)<sym> = v9127;

    // 0x1815d37a9: cmp r10, qword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = v9199;

    // 0x1815d37b6: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1815d38e7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9614;

    // 0x1815d38f6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9629;

    // 0x1815d391a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfffffff000000001;

    // 0x1815d393e: cmp qword ptr [rbp - 0x1b0], 0
    *(bytes<0>*)<sym> = v9096;

    // 0x1815d3ad2: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d3af9: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t716;
    *(uint8_t*)0x7fff001fedee = t717;
    *(uint8_t*)0x7fff001feded = t718;
    *(uint8_t*)0x7fff001fedec = t719;
    *(uint8_t*)0x7fff001fedeb = t720;
    *(uint8_t*)0x7fff001fedea = t721;
    *(uint8_t*)0x7fff001fede9 = t722;
    *(uint64_t*)0x7fff001fede8 = v10336;

    // 0x1815d3b06: sub eax, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t723;

    // 0x1815d3b0c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t724;
    *(uint8_t*)0x7fff001fedce = t725;
    *(uint8_t*)0x7fff001fedcd = t726;
    *(uint8_t*)0x7fff001fedcc = t727;
    *(uint8_t*)0x7fff001fedcb = t728;
    *(uint8_t*)0x7fff001fedca = t729;
    *(uint8_t*)0x7fff001fedc9 = t730;
    *(uint64_t*)0x7fff001fedc8 = v10362;

    // 0x1815d3b27: cmp rcx, qword ptr [rbp - 0x1d8]
    *(bytes<0>*)<sym> = t731;

    // 0x1815d3b35: adc r10d, -1
    *(bytes<0>*)<sym> = t732;

    // 0x1815d3b39: shr r10d, 0x1e
    *(bytes<0>*)<sym> = t733;

    // 0x1815d3b3d: and r10d, 1
    *(bytes<0>*)<sym> = t734;

    // 0x1815d3b48: shr eax, 0x1e
    *(bytes<0>*)<sym> = t735;

    // 0x1815d3b4b: and eax, 1
    *(bytes<0>*)<sym> = t736;

    // 0x1815d3b57: shr edx, 0x1e
    *(bytes<0>*)<sym> = t737;

    // 0x1815d3b5a: and edx, 1
    *(bytes<0>*)<sym> = t738;

    // 0x1815d3b5d: xor edx, eax
    *(bytes<0>*)<sym> = t739;

    // 0x1815d3c71: movzx r13d, al
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x1815d3c79: imul ecx, r13d
    *(bytes<0>*)<sym> = t742;

    // 0x1815d3c7d: add ecx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t743;

    // 0x1815d3c8a: and edx, eax
    *(bytes<0>*)<sym> = t744;

    // 0x1815d3c8c: shl edx, 5
    *(bytes<0>*)<sym> = t745;

    // 0x1815d3c94: shl ebx, 5
    *(bytes<0>*)<sym> = t746;

    // 0x1815d3c9c: and ebx, esi
    *(bytes<0>*)<sym> = t747;

    // 0x1815d3c9e: or ebx, edx
    *(bytes<0>*)<sym> = t748;

    // 0x1815d3cb2: lea edx, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t749;

    // 0x1815d3cc7: lea edi, [rcx + rdi*2]
    *(bytes<0>*)<sym> = t750;

    // 0x1815d3cca: sub edi, edx
    *(bytes<0>*)<sym> = t751;

    // 0x1815d3ccc: imul edi, r13d
    *(bytes<0>*)<sym> = t752;

    // 0x1815d3cd0: add edi, edx
    *(bytes<0>*)<sym> = t753;

    // 0x1815d3cd2: and eax, edi
    *(bytes<0>*)<sym> = t754;

    // 0x1815d3cd4: shl edi, 5
    *(bytes<0>*)<sym> = t755;

    // 0x1815d3cd7: and edi, esi
    *(bytes<0>*)<sym> = t756;

    // 0x1815d3cd9: shl eax, 5
    *(bytes<0>*)<sym> = t757;

    // 0x1815d3cdc: or edi, eax
    *(bytes<0>*)<sym> = t758;

    // 0x1815d3cde: shr r8d, 0x1b
    *(bytes<0>*)<sym> = t759;

    // 0x1815d3ce2: or r8d, edi
    *(bytes<0>*)<sym> = t760;

    // 0x1815d3d5d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11152;

    // 0x1815d3d79: cmp rax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d3f52: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xdd;
    *(uint8_t*)0x7fff001fee46 = 0x54;
    *(uint8_t*)0x7fff001fee45 = 0x87;
    *(uint8_t*)0x7fff001fee44 = 0x43;
    *(uint8_t*)0x7fff001fee43 = 0x20;
    *(uint8_t*)0x7fff001fee42 = 0xe7;
    *(uint8_t*)0x7fff001fee41 = 0x42;
    *(uint64_t*)0x7fff001fee40 = v11704;

    // 0x1815d3f5d: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x3;
    *(uint8_t*)0x7fff001fee4e = 0xff;
    *(uint8_t*)0x7fff001fee4d = 0xff;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0xff;
    *(uint8_t*)0x7fff001fee4a = 0xff;
    *(uint8_t*)0x7fff001fee49 = 0xff;
    *(uint64_t*)0x7fff001fee48 = v11717;

    // 0x1815d3f69: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t761;
    *(uint8_t*)0x7fff001fee7e = t762;
    *(uint8_t*)0x7fff001fee7d = t763;
    *(uint8_t*)0x7fff001fee7c = t764;
    *(uint8_t*)0x7fff001fee7b = t765;
    *(uint8_t*)0x7fff001fee7a = t766;
    *(uint8_t*)0x7fff001fee79 = t767;
    *(uint64_t*)0x7fff001fee78 = v11730;

    // 0x1815d3f75: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x60;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x4;
    *(uint64_t*)0x7fff001feeb8 = v11743;

    // 0x1815d3f7e: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v11756;

    // 0x1815d3f86: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11274;

    // 0x1815d3f8e: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t768;
    *(uint8_t*)0x7fff001feee6 = t769;
    *(uint8_t*)0x7fff001feee5 = t770;
    *(uint8_t*)0x7fff001feee4 = t771;
    *(uint8_t*)0x7fff001feee3 = t772;
    *(uint8_t*)0x7fff001feee2 = t773;
    *(uint8_t*)0x7fff001feee1 = t774;
    *(uint64_t*)0x7fff001feee0 = v11356;

    // 0x1815d3f96: mov qword ptr [r12 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v11514;

    // 0x1815d3f9e: mov qword ptr [r12 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v11532;

    // 0x1815d3fa6: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t775;
    *(uint8_t*)0x7fff001fef0e = t776;
    *(uint8_t*)0x7fff001fef0d = t777;
    *(uint8_t*)0x7fff001fef0c = t778;
    *(uint8_t*)0x7fff001fef0b = t779;
    *(uint8_t*)0x7fff001fef0a = t780;
    *(uint8_t*)0x7fff001fef09 = t781;
    *(uint64_t*)0x7fff001fef08 = v11669;

    // 0x1815d3fbe: movzx eax, al
    *(bytes<0>*)<sym> = t782;
    *(bytes<0>*)<sym> = t783;

    // 0x1815d3fe7: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t784;
    *(uint8_t*)0x7fff001fef36 = t785;
    *(uint8_t*)0x7fff001fef35 = t786;
    *(uint8_t*)0x7fff001fef34 = t787;
    *(uint8_t*)0x7fff001fef33 = t788;
    *(uint8_t*)0x7fff001fef32 = t789;
    *(uint8_t*)0x7fff001fef31 = t790;
    *(uint64_t*)0x7fff001fef30 = v11864;

    // 0x1815d4022: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t791;
    *(uint8_t*)0x7fff001fef66 = t792;
    *(uint8_t*)0x7fff001fef65 = t793;
    *(uint8_t*)0x7fff001fef64 = t794;
    *(uint8_t*)0x7fff001fef63 = t795;
    *(uint8_t*)0x7fff001fef62 = t796;
    *(uint8_t*)0x7fff001fef61 = t797;
    *(uint64_t*)0x7fff001fef60 = v11920;

    // 0x1815d409a: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v12078;

    // 0x1815d4132: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12285;

    // 0x1815d4186: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t798;
    *(uint8_t*)0x7fff001fefbe = t799;
    *(uint8_t*)0x7fff001fefbd = t800;
    *(uint8_t*)0x7fff001fefbc = t801;
    *(uint8_t*)0x7fff001fefbb = t802;
    *(uint8_t*)0x7fff001fefba = t803;
    *(uint8_t*)0x7fff001fefb9 = t804;
    *(uint64_t*)0x7fff001fefb8 = v12359;

    // 0x1815d423c: mov qword ptr [r12 + 0x190], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v12514;

    // 0x1815d4272: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x73;
    *(uint8_t*)0x7fff001fefde = 0x63;
    *(uint8_t*)0x7fff001fefdd = 0xb2;
    *(uint8_t*)0x7fff001fefdc = 0xce;
    *(uint8_t*)0x7fff001fefdb = 0xbf;
    *(uint8_t*)0x7fff001fefda = 0xfe;
    *(uint8_t*)0x7fff001fefd9 = 0xac;
    *(uint64_t*)0x7fff001fefd8 = v12577;

    // 0x1815d4284: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0xf5;
    *(uint8_t*)0x7fff001fefe6 = 0xfd;
    *(uint8_t*)0x7fff001fefe5 = 0x53;
    *(uint8_t*)0x7fff001fefe4 = 0x3d;
    *(uint8_t*)0x7fff001fefe3 = 0x31;
    *(uint8_t*)0x7fff001fefe2 = 0xe0;
    *(uint8_t*)0x7fff001fefe1 = 0x10;
    *(uint64_t*)0x7fff001fefe0 = v12596;

    // 0x1815d4299: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v12611;

    // 0x1803fba49: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x1803fba4e;

    // 0x1803fba56: call 0x18000570b
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x1803fba5b;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001feff7 = t805;
    *(uint8_t*)0x7fff001feff6 = t806;
    *(uint8_t*)0x7fff001feff5 = t807;
    *(uint8_t*)0x7fff001feff4 = t808;
    *(uint8_t*)0x7fff001feff3 = t809;
    *(uint8_t*)0x7fff001feff2 = t810;
    *(uint8_t*)0x7fff001feff1 = t811;
    *(uint64_t*)0x7fff001feff0 = v12828;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fefef = 0x3;
    *(uint8_t*)0x7fff001fefee = 0xff;
    *(uint8_t*)0x7fff001fefed = 0xff;
    *(uint8_t*)0x7fff001fefec = 0xff;
    *(uint8_t*)0x7fff001fefeb = 0xff;
    *(uint8_t*)0x7fff001fefea = 0xff;
    *(uint8_t*)0x7fff001fefe9 = 0xff;
    *(uint64_t*)0x7fff001fefe8 = v12786;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v12802;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x35df631336a99abb;

    // 0xfa543acb8be4d6c0: add byte ptr [rax], al
    *(uint8_t*)0xd5ceabe855fa479 = 0x2f;
```
