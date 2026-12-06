# Devirtualized pseudocode — chain bdll_180400c2b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180400c2b` |
| seed | `0x6c9930adaf6807f4` |
| insns_emulated | `4000` |
| expected_insns | `1830` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db6816c5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1788 |
| raw mem_writes | 5588 |
| stmts after lifting | 3382 |
| constant-only writes before fold | 1644 |
| constant-only writes after fold  | 1644 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 1093 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.78 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db6816c7
```

## CSE common sub-expressions

```
    t1 = (v3640 ^ v3638)
    t2 = (v3642 * v3638)
    t3 = (v3653 >> 0x3c)
    t4 = (v3662 >> 0x20)
    t5 = (v3664 >> (zext<64>(extract<7:0>(v3655)) & 0x3f))
    t6 = (v3671 ^ v3649)
    t7 = (v3686 * v3638)
    t8 = (v3699 ^ v3697)
    t9 = (v3701 * v3697)
   t10 = (v3712 >> 0x3c)
   t11 = (v3721 >> 0x20)
   t12 = (v3723 >> (zext<64>(extract<7:0>(v3714)) & 0x3f))
   t13 = (v3730 ^ v3708)
   t14 = (v3737 * v3697)
   t15 = (v3693 ^ v3744)
   t16 = (v3755 ^ v3748)
   t17 = (v3766 ^ v3764)
   t18 = (v3768 * v3764)
   t19 = (v3779 >> 0x3c)
   t20 = (v3788 >> 0x20)
   t21 = (v3790 >> (zext<64>(extract<7:0>(v3781)) & 0x3f))
   t22 = (v3797 ^ v3775)
   t23 = (v3817 * v3764)
   t24 = (v3834 ^ v3744)
   t25 = (v3845 ^ v3838)
   t26 = (v3847 | v3757)
   t27 = concat(0x0, ((v3865 == 1) ? 0x1 : 0x0))
   t28 = (v3871 ^ v3869)
   t29 = (v3873 * v3869)
   t30 = (v3884 >> 0x3c)
   t31 = (v3893 >> 0x20)
   t32 = (v3895 >> (zext<64>(extract<7:0>(v3886)) & 0x3f))
   t33 = (v3902 ^ v3880)
   t34 = (v3909 * v3869)
   t35 = (v3923 ^ v3744)
   t36 = concat(0x0, ((v3942 == 1) ? 0x1 : 0x0))
   t37 = (v3101 ^ v3970)
   t38 = (v3972 * v3970)
   t39 = (v3983 >> 0x3c)
   t40 = (v3992 >> 0x20)
   t41 = (v3994 >> (zext<64>(extract<7:0>(v3985)) & 0x3f))
   t42 = (v4001 ^ v3979)
   t43 = (v4008 * v3970)
   t44 = (v4017 ^ v3744)
   t45 = (v4021 - v3678)
   t46 = (v4044 + v4036)
   t47 = concat(extract<63:8>(v3775), 0x0)
   t48 = (v4085 ^ v4083)
   t49 = (v4087 * v4083)
   t50 = (v4098 >> 0x3c)
   t51 = (v4107 >> 0x20)
   t52 = (v4109 >> (zext<64>(extract<7:0>(v4100)) & 0x3f))
   t53 = (v4125 ^ v4123)
   t54 = (v4127 * v4123)
   t55 = (v4138 >> 0x3c)
   t56 = (v4147 >> 0x20)
   t57 = (v4149 >> (zext<64>(extract<7:0>(v4140)) & 0x3f))
   t58 = (v4116 ^ v4094)
   t59 = (v4163 * v4083)
   t60 = (v4156 ^ v4134)
   t61 = (v4174 * v4123)
   t62 = (v4170 ^ v4181)
   t63 = (v4192 ^ v4185)
   t64 = (v4203 ^ v4201)
   t65 = (v4205 * v4201)
   t66 = (v4216 >> 0x3c)
   t67 = (v4225 >> 0x20)
   t68 = (v4227 >> (zext<64>(extract<7:0>(v4218)) & 0x3f))
   t69 = (v4234 ^ v4212)
   t70 = (v4241 * v4201)
   t71 = (v4248 ^ v4181)
   t72 = (v4259 ^ v4252)
   t73 = (v4261 | v4194)
   t74 = concat(extract<63:8>(v4212), ((v4317 == 1) ? 0x1 : 0x0))
   t75 = (v4323 ^ v4321)
   t76 = (v4325 * v4321)
   t77 = (v4336 >> 0x3c)
   t78 = (v4345 >> 0x20)
   t79 = (v4347 >> (zext<64>(extract<7:0>(v4338)) & 0x3f))
   t80 = (v4354 ^ v4332)
   t81 = (v4361 * v4321)
   t82 = concat(extract<63:8>(v4212), 0x0)
   t83 = (v4368 ^ v4181)
   t84 = concat(0x0, ((v4401 == 1) ? 0x1 : 0x0))
   t85 = (v4015 ^ v4405)
   t86 = (v4407 * v4405)
   t87 = (v4418 >> 0x3c)
   t88 = (v4427 >> 0x20)
   t89 = (v4429 >> (zext<64>(extract<7:0>(v4420)) & 0x3f))
   t90 = (v4436 ^ v4414)
   t91 = (v4452 * v4405)
   t92 = (v4459 ^ v4181)
   t93 = (v4502 + v4463)
   t94 = (v4463 - v3678)
   t95 = (v4571 + v4563)
   t96 = (v4654 * v4652)
   t97 = (v4696 * v4672)
   t98 = (v4702 + v4698)
   t99 = (v4714 - v4723)
  t100 = (v4735 + v4727)
  t101 = (v4877 * v4672)
  t102 = (v4672 + v4751)
  t103 = (v4879 - v4751)
  t104 = -(v4751)
  t105 = (v4981 + v4971)
  t106 = (v5187 - v5237)
  t107 = (v5239 + v5230)
  t108 = (v5255 + v5247)
  t109 = (v5267 * v5202)
  t110 = zext<?>(v5275)
  t111 = zext<?>(v5278)
  t112 = zext<?>(v5281)
  t113 = zext<?>(v5298)
  t114 = zext<?>(v5317)
  t115 = (v5325 >> 0x17)
  t116 = zext<?>(v5334)
  t117 = zext<?>(v5337)
  t118 = concat(0x0, (((~(v5383) & ~(v5387)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v5399)
  t120 = zext<?>(v5402)
  t121 = zext<?>(v5411)
  t122 = (v5412 << 0x17)
  t123 = (v5318 | v5422)
  t124 = zext<?>(v5446)
  t125 = (v5465 >> 0x2e)
  t126 = concat(0x0, (((~(v5529) & ~(v5533)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v5539)
  t128 = zext<?>(v5542)
  t129 = concat(0x0, ((v5563 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5567)
  t131 = zext<?>(v5575)
  t132 = zext<?>(v5591)
  t133 = zext<?>(v5600)
  t134 = (v5601 << 0x2e)
  t135 = (v5429 & v5616)
  t136 = (v5618 | v5609)
  t137 = (v5634 ^ v5632)
  t138 = (v5636 * v5632)
  t139 = (v5647 >> 0x3c)
  t140 = (v5656 >> 0x20)
  t141 = (v5658 >> (zext<64>(extract<7:0>(v5649)) & 0x3f))
  t142 = (v5665 ^ v5643)
  t143 = (v5672 * v5632)
  t144 = (v5687 ^ v5685)
  t145 = (v5689 * v5685)
  t146 = (v5700 >> 0x3c)
  t147 = (v5709 >> 0x20)
  t148 = (v5711 >> (zext<64>(extract<7:0>(v5702)) & 0x3f))
  t149 = (v5718 ^ v5696)
  t150 = (v5725 * v5685)
  t151 = (v5732 ^ v5683)
  t152 = concat(0x0, ((v5760 == 0) ? 0x1 : 0x0))
  t153 = concat(extract<63:8>(v5447), ((v5760 == 1) ? 0x1 : 0x0))
  t154 = (v5783 ^ v5781)
  t155 = (v5796 * v5781)
  t156 = (v5807 >> 0x3c)
  t157 = (v5816 >> 0x20)
  t158 = (v5818 >> (zext<64>(extract<7:0>(v5809)) & 0x3f))
  t159 = (v5825 ^ v5803)
  t160 = (v5832 * v5781)
  t161 = (v5839 ^ v5736)
  t162 = concat(0x0, ((v5878 == 0) ? 0x1 : 0x0))
  t163 = concat(extract<63:8>(v5843), ((v5878 == 1) ? 0x1 : 0x0))
  t164 = (v5901 ^ v5899)
  t165 = (v5903 * v5899)
  t166 = (v5914 >> 0x3c)
  t167 = (v5923 >> 0x20)
  t168 = (v5925 >> (zext<64>(extract<7:0>(v5916)) & 0x3f))
  t169 = (v5932 ^ v5910)
  t170 = (v5939 * v5899)
  t171 = zext<?>(v5950)
  t172 = concat(extract<63:8>(v5951), (((v5878 == 1) ? 0x1 : 0x0) & ((v5760 == 1) ? 0x1 : 0x0)))
  t173 = (v5946 ^ v5850)
  t174 = concat(0x0, ((v5982 == 0) ? 0x1 : 0x0))
  t175 = concat(0x0, ((v5982 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v6009)
  t177 = zext<?>(v6012)
  t178 = (v5257 * v6013)
  t179 = zext<?>(v6096)
  t180 = (v6151 - v6020)
  t181 = zext<?>(v6182)
  t182 = zext<?>(v6198)
  t183 = (v6199 << 0x17)
  t184 = (v6183 | v6209)
  t185 = zext<?>(v6223)
  t186 = (v6020 + v6149)
  t187 = zext<?>(v6390)
  t188 = (v6391 << 0x2e)
  t189 = (v6216 & v6406)
  t190 = (v6408 | v6399)
  t191 = (v6424 + v5187)
  t192 = (v6431 - v6415)
  t193 = (v6447 + v6439)
  t194 = (v6469 + v6415)
  t195 = (v6449 * v6013)
  t196 = (v6477 + v6485)
  t197 = (v6511 - v6497)
  t198 = (v6540 + v6497)
  t199 = concat(0x0, -(v6266))
  t200 = concat(0x0, zext<?>(-(v6266)))
  t201 = zext<?>(v7232)
  t202 = concat(extract<63:8>(v7233), (((v5982 == 1) ? 0x1 : 0x0) & ((v5760 == 1) ? 0x1 : 0x0)))
  t203 = concat(extract<63:8>(v7233), ((((v5982 == 1) ? 0x1 : 0x0) & ((v5760 == 1) ? 0x1 : 0x0)) & ((v5878 == 1) ? 0x1 : 0x0)))
  t204 = concat(0x0, -(extract<7:0>(v7791)))
  t205 = concat(0x0, zext<16>(-(extract<7:0>(v7791))))
  t206 = concat(extract<63:8>(v8085), (-(extract<7:0>(v7791)) - -(v6266)))
  t207 = concat(0x0, (zext<16>((-(extract<7:0>(v7791)) - -(v6266))) * zext<?>(v7253)))
  t208 = zext<?>(v8103)
  t209 = concat(extract<63:8>(v8099), (extract<7:0>((zext<16>((-(extract<7:0>(v7791)) - -(v6266))) * zext<?>(v7253))) + extract<7:0>(v8103)))
  t210 = (v8128 & v8124)
  t211 = (v8137 + v8126)
  t212 = (v8139 & v8124)
  t213 = (v8154 >> 0x29)
  t214 = zext<?>(v8173)
  t215 = zext<?>(v8176)
  t216 = (v8177 << 0x29)
  t217 = (v8185 | v8147)
  t218 = (v8199 - v8192)
  t219 = (v8258 & v8220)
  t220 = zext<?>(v8277)
  t221 = zext<?>(v8280)
  t222 = zext<?>(v8297)
  t223 = (v8248 + v8314)
  t224 = (v8316 & v8267)
  t225 = zext<?>(v8341)
  t226 = zext<?>(v8350)
  t227 = zext<?>(v8358)
  t228 = -(v8366)
  t229 = (v8368 & v8267)
  t230 = -(v8156)
  t231 = (v8404 & v8267)
  t232 = concat(0x0, (((~(v8433) & ~(v8437)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v8460)
  t234 = zext<?>(v8469)
  t235 = zext<?>(v8489)
  t236 = zext<?>(v8505)
  t237 = zext<?>(v8513)
  t238 = concat(extract<63:8>(v8521), (extract<7:0>(v8513) & extract<7:0>(v8358)))
  t239 = concat(extract<63:8>(v8521), ((extract<7:0>(v8513) & extract<7:0>(v8358)) ^ extract<7:0>(v8358)))
  t240 = (v8306 << 0x29)
  t241 = (v8537 | v8260)
  t242 = (v8553 ^ v8551)
  t243 = (v8555 * v8551)
  t244 = (v8566 >> 0x3c)
  t245 = (v8575 >> 0x20)
  t246 = (v8577 >> (zext<64>(extract<7:0>(v8568)) & 0x3f))
  t247 = (v8593 ^ v8591)
  t248 = (v8595 * v8591)
  t249 = (v8606 >> 0x3c)
  t250 = (v8615 >> 0x20)
  t251 = (v8617 >> (zext<64>(extract<7:0>(v8608)) & 0x3f))
  t252 = (v8584 ^ v8562)
  t253 = (v8631 * v8551)
  t254 = (v8624 ^ v8602)
  t255 = (v8642 * v8591)
  t256 = (v8649 ^ v8638)
  t257 = (v8660 ^ v8653)
  t258 = (v8671 ^ v8669)
  t259 = (v8673 * v8669)
  t260 = (v8684 >> 0x3c)
  t261 = (v8693 >> 0x20)
  t262 = (v8695 >> (zext<64>(extract<7:0>(v8686)) & 0x3f))
  t263 = (v8702 ^ v8680)
  t264 = (v8709 * v8669)
  t265 = (v8716 ^ v8638)
  t266 = (v8727 ^ v8720)
  t267 = (v8729 | v8662)
  t268 = (v8544 ^ v8743)
  t269 = (v8745 * v8743)
  t270 = (v8756 >> 0x3c)
  t271 = (v8765 >> 0x20)
  t272 = (v8767 >> (zext<64>(extract<7:0>(v8758)) & 0x3f))
  t273 = (v8774 ^ v8752)
  t274 = (v8781 * v8743)
  t275 = (v8788 ^ v8638)
  t276 = (v8799 ^ v8792)
  t277 = (v8801 | v8736)
  t278 = concat(extract<63:8>(v8521), ~(((extract<7:0>(v8513) & extract<7:0>(v8358)) ^ extract<7:0>(v8358))))
  t279 = concat(extract<63:8>(v8808), ((v8813 == 0) ? 0x1 : 0x0))
  t280 = concat(extract<63:8>(v8808), (((v8813 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8513) & extract<7:0>(v8358)) ^ extract<7:0>(v8358)))))
  t281 = concat(extract<63:8>(v8514), (extract<7:0>(v8513) & (((v8813 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8513) & extract<7:0>(v8358)) ^ extract<7:0>(v8358))))))
  t282 = concat(extract<63:8>(v8514), ((extract<7:0>(v8513) & (((v8813 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8513) & extract<7:0>(v8358)) ^ extract<7:0>(v8358))))) ^ (((v8813 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8513) & extract<7:0>(v8358)) ^ extract<7:0>(v8358))))))
  t283 = zext<?>(v8841)
  t284 = (v8844 * v8842)
  t285 = (v8846 + v8192)
  t286 = (v8911 - v8863)
  t287 = (v8884 + v8921)
  t288 = (v8943 - v8863)
  t289 = (v8945 - v8939)
  t290 = (v8939 + v8863)
  t291 = concat(0x0, (extract<7:0>((zext<16>((-(extract<7:0>(v7791)) - -(v6266))) * zext<?>(v7253))) + extract<7:0>(v8103)))
  t292 = concat(extract<63:8>(v9397), (v8840 | 0x1))
  t293 = zext<?>(v9407)
  t294 = (v9368 * v9408)
  t295 = (v9427 ^ v9425)
  t296 = (v9429 * v9425)
  t297 = (v9440 >> 0x3c)
  t298 = (v9449 >> 0x20)
  t299 = (v9451 >> (zext<64>(extract<7:0>(v9442)) & 0x3f))
  t300 = (v9421 + v9339)
  t301 = (v9458 ^ v9436)
  t302 = (v9473 * v9425)
  t303 = (v9480 ^ v5736)
  t304 = (v9502 - v9465)
  t305 = (v9484 - v9465)
  t306 = (v9529 - v9525)
  t307 = (v9585 + v9537)
  t308 = zext<?>(v9746)
  t309 = (v9587 * v9747)
  t310 = (v9948 - v9465)
  t311 = (v9950 - v9525)
  t312 = (v9958 - v9765)
  t313 = (v9978 ^ v9974)
  t314 = (v9980 * v9974)
  t315 = (v9991 >> 0x3c)
  t316 = (v10000 >> 0x20)
  t317 = (v10002 >> (zext<64>(extract<7:0>(v9993)) & 0x3f))
  t318 = (v10016 + v9966)
  t319 = (v10009 ^ v9987)
  t320 = (v10026 * v9974)
  t321 = (v10039 ^ v10037)
  t322 = (v10043 * v10037)
  t323 = (v10054 >> 0x3c)
  t324 = (v10063 >> 0x20)
  t325 = (v10065 >> (zext<64>(extract<7:0>(v10056)) & 0x3f))
  t326 = (v10072 ^ v10050)
  t327 = (v10079 * v10037)
  t328 = (v10033 ^ v10086)
  t329 = (v10097 ^ v10090)
  t330 = (v10108 ^ v10106)
  t331 = (v10110 * v10106)
  t332 = (v10121 >> 0x3c)
  t333 = (v10130 >> 0x20)
  t334 = (v10132 >> (zext<64>(extract<7:0>(v10123)) & 0x3f))
  t335 = (v10139 ^ v10117)
  t336 = (v10146 * v10106)
  t337 = (v10153 ^ v10086)
  t338 = (v10166 ^ v10164)
  t339 = (v10170 * v10164)
  t340 = (v10181 >> 0x3c)
  t341 = (v10190 >> 0x20)
  t342 = (v10192 >> (zext<64>(extract<7:0>(v10183)) & 0x3f))
  t343 = (v10206 ^ v10157)
  t344 = (v10208 | v10099)
  t345 = (v10199 ^ v10177)
  t346 = (v10222 * v10164)
  t347 = (v10229 ^ v10086)
  t348 = (v10240 ^ v10233)
  t349 = (v9525 + v9765)
  t350 = (v10277 + v9465)
  t351 = (v10295 - v10287)
  t352 = (v10242 | v10215)
  t353 = concat(0x0, ((v10334 == 1) ? 0x1 : 0x0))
  t354 = (v10342 ^ v10340)
  t355 = (v10344 * v10340)
  t356 = (v10355 >> 0x3c)
  t357 = (v10364 >> 0x20)
  t358 = (v10366 >> (zext<64>(extract<7:0>(v10357)) & 0x3f))
  t359 = (v10373 ^ v10351)
  t360 = (v10387 * v10340)
  t361 = (v10394 ^ v10086)
  t362 = (v10405 - v9465)
  t363 = (v10407 - v9525)
  t364 = (v10415 - v9765)
  t365 = (v10447 + v10439)
  t366 = (v10287 + v6243)
  t367 = (v10473 + v10465)
  t368 = zext<?>(v10637)
  t369 = (v10640 | v10521)
  t370 = -(v10642)
  t371 = (v10649 + v10638)
  t372 = (v10657 + 0x1ff)
  t373 = (v10638 + v10521)
  t374 = concat(0x0, ((v10690 == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v10706)
  t376 = (v10707 << 0x29)
  t377 = (v10665 & v10621)
  t378 = (v10722 | v10715)
  t379 = (v10736 * v10744)
  t380 = (v10758 - v10750)
  t381 = (v10768 | v9512)
  t382 = (v10760 * v10770)
  t383 = (v10792 - v10750)
  t384 = (v10794 - v10788)
  t385 = (v10788 + v10750)
  t386 = (v10861 & v10863)
  t387 = (v10865 + v10865)
  t388 = (v10859 + v10863)
  t389 = (v10880 - v10872)
  t390 = (v10892 >> 0x28)
  t391 = (v10863 >> 0x28)
  t392 = zext<?>(v10912)
  t393 = (v10901 & v10621)
  t394 = (v10882 & v10621)
  t395 = (v10859 >> 0x29)
  t396 = (v10903 >> 0x29)
  t397 = zext<?>(v10956)
  t398 = (v10884 & v10621)
  t399 = zext<?>(v10980)
  t400 = (v10981 << 0x29)
  t401 = (v11015 | v10965)
  t402 = -(v11022)
  t403 = (v11033 * v11041)
  t404 = (v11047 - v11022)
  t405 = (v11022 + v11043)
  t406 = (v11049 - v11043)
  t407 = (v11085 + 0x27)
  t408 = (v11087 & v10621)
  t409 = zext<?>(v11112)
  t410 = (v11113 << 0x29)
  t411 = (v11132 | v11095)
  t412 = (v11146 << 0x29)
  t413 = (v11148 + v8406)
  t414 = (v11155 - v11139)
  t415 = (v11163 * v10744)
  t416 = (v11171 + v11139)
  t417 = (v11183 - v11175)
  t418 = (v11185 * v11041)
  t419 = (v11197 * v11199)
  t420 = (v11205 * v11199)
  t421 = (v11199 - v11175)
  t422 = (v11211 - v11193)
  t423 = (v11201 - v11175)
  t424 = (v11227 - v11193)
  t425 = (v11207 - v11175)
  t426 = (v11243 - v11193)
  t427 = (v11193 + v11175)
  t428 = (v11358 >> 0x11)
  t429 = (v11388 * v10744)
  t430 = (v11408 - v11400)
  t431 = (v11410 * v11041)
  t432 = (v11422 - v11400)
  t433 = (v11424 - v11418)
  t434 = (v11444 + v11418)
  t435 = zext<?>(v11475)
  t436 = zext<?>(v11490)
  t437 = (v11491 - v11400)
  t438 = (v11515 - v11400)
  t439 = (v11400 + v11511)
  t440 = (v11517 - v11511)
  t441 = (v11533 * v11543)
  t442 = (v11550 + v11525)
  t443 = zext<?>(v11575)
  t444 = zext<?>(v11590)
  t445 = (v11599 * v11601)
  t446 = (v11607 + v11603)
  t447 = (v11629 * v11625)
  t448 = (v11635 - v11623)
  t449 = (v11591 + v11637)
  t450 = (v11625 * v11653)
  t451 = (v11645 * v11541)
  t452 = (v11653 * v11623)
  t453 = (v11631 - v11659)
  t454 = (v11663 + v11667)
  t455 = (v11687 * v11623)
  t456 = (v11689 + v11667)
  t457 = (v11711 + v11701)
  t458 = (v11655 + v11623)
  t459 = (v11729 * v11623)
  t460 = (v11731 + v11667)
  t461 = (v11659 + v11721)
  t462 = (v11814 | v5880)
  t463 = (v11821 | v5762)
  t464 = (v11835 * v11854)
  t465 = (v11866 - v11856)
  t466 = (v11856 + v11319)
  t467 = (v11890 + v11882)
  t468 = (v10398 - v11925)
  t469 = (v11955 + v11947)
  t470 = (v12014 * v11601)
  t471 = (v12016 + v6282)
  t472 = (v11603 - v11619)
  t473 = (v12036 + v12028)
  t474 = (v12038 * v9747)
  t475 = (v12028 - v12046)
  t476 = (v12058 + v12050)
  t477 = (v12080 + v12072)
  t478 = (v12102 + v12094)
  t479 = (v11619 + v12020)
  t480 = (v12116 + v12046)
  t481 = (v12148 + v10500)
  t482 = (v12164 + v12156)
  t483 = (v12394 * v12392)
  t484 = (v12400 >> 0x20)
  t485 = (v12409 >> 0x3c)
  t486 = (v12402 >> (zext<64>(extract<7:0>(v12411)) & 0x3f))
  t487 = (v12396 ^ v12418)
  t488 = (v12456 * v12392)
  t489 = (v12463 ^ v12230)
  t490 = (v12518 * v12467)
  t491 = (v12524 ^ v12520)
  t492 = zext<?>(v12546)
  t493 = (v12556 * v12467)
  t494 = (v12562 ^ v12558)
  t495 = (((~(v12611) & ~(v12615)) == 1) ? v12564 : v12607)
  t496 = (v12619 * v12467)
  t497 = (v12625 ^ v12230)
  t498 = (v12638 ^ v12621)
  t499 = (v12652 * v12467)
  t500 = (v12658 - v12654)
  t501 = extract<63:56>(v2059)
  t502 = extract<55:48>(v2059)
  t503 = extract<47:40>(v2059)
  t504 = extract<39:32>(v2059)
  t505 = extract<31:24>(v2059)
  t506 = extract<23:16>(v2059)
  t507 = extract<15:8>(v2059)
  t508 = extract<63:56>(v2050)
  t509 = extract<55:48>(v2050)
  t510 = extract<47:40>(v2050)
  t511 = extract<39:32>(v2050)
  t512 = extract<31:24>(v2050)
  t513 = extract<23:16>(v2050)
  t514 = extract<15:8>(v2050)
  t515 = extract<63:56>(v2056)
  t516 = extract<55:48>(v2056)
  t517 = extract<47:40>(v2056)
  t518 = extract<39:32>(v2056)
  t519 = extract<31:24>(v2056)
  t520 = extract<23:16>(v2056)
  t521 = extract<15:8>(v2056)
  t522 = extract<63:56>(v2048)
  t523 = extract<55:48>(v2048)
  t524 = extract<47:40>(v2048)
  t525 = extract<39:32>(v2048)
  t526 = extract<31:24>(v2048)
  t527 = extract<23:16>(v2048)
  t528 = extract<15:8>(v2048)
  t529 = extract<63:56>(v2049)
  t530 = extract<55:48>(v2049)
  t531 = extract<47:40>(v2049)
  t532 = extract<39:32>(v2049)
  t533 = extract<31:24>(v2049)
  t534 = extract<23:16>(v2049)
  t535 = extract<15:8>(v2049)
  t536 = extract<63:56>(v2055)
  t537 = extract<55:48>(v2055)
  t538 = extract<47:40>(v2055)
  t539 = extract<39:32>(v2055)
  t540 = extract<31:24>(v2055)
  t541 = extract<23:16>(v2055)
  t542 = extract<15:8>(v2055)
  t543 = extract<63:56>(v2054)
  t544 = extract<55:48>(v2054)
  t545 = extract<47:40>(v2054)
  t546 = extract<39:32>(v2054)
  t547 = extract<31:24>(v2054)
  t548 = extract<23:16>(v2054)
  t549 = extract<15:8>(v2054)
  t550 = extract<63:56>(v2051)
  t551 = extract<55:48>(v2051)
  t552 = extract<47:40>(v2051)
  t553 = extract<39:32>(v2051)
  t554 = extract<31:24>(v2051)
  t555 = extract<23:16>(v2051)
  t556 = extract<15:8>(v2051)
  t557 = extract<63:56>(v2247)
  t558 = extract<55:48>(v2247)
  t559 = extract<47:40>(v2247)
  t560 = extract<39:32>(v2247)
  t561 = extract<31:24>(v2247)
  t562 = extract<23:16>(v2247)
  t563 = extract<15:8>(v2247)
  t564 = extract<63:56>(v2058)
  t565 = extract<55:48>(v2058)
  t566 = extract<47:40>(v2058)
  t567 = extract<39:32>(v2058)
  t568 = extract<31:24>(v2058)
  t569 = extract<23:16>(v2058)
  t570 = extract<15:8>(v2058)
  t571 = extract<63:56>(v2053)
  t572 = extract<55:48>(v2053)
  t573 = extract<47:40>(v2053)
  t574 = extract<39:32>(v2053)
  t575 = extract<31:24>(v2053)
  t576 = extract<23:16>(v2053)
  t577 = extract<15:8>(v2053)
  t578 = extract<63:56>(v2057)
  t579 = extract<55:48>(v2057)
  t580 = extract<47:40>(v2057)
  t581 = extract<39:32>(v2057)
  t582 = extract<31:24>(v2057)
  t583 = extract<23:16>(v2057)
  t584 = extract<15:8>(v2057)
  t585 = (v3927 - v3934)
  t586 = (v4379 - v4386)
  t587 = extract<63:56>(v4664)
  t588 = extract<55:48>(v4664)
  t589 = extract<47:40>(v4664)
  t590 = extract<39:32>(v4664)
  t591 = extract<31:24>(v4664)
  t592 = extract<23:16>(v4664)
  t593 = extract<15:8>(v4664)
  t594 = extract<63:56>(v4938)
  t595 = extract<55:48>(v4938)
  t596 = extract<47:40>(v4938)
  t597 = extract<39:32>(v4938)
  t598 = extract<31:24>(v4938)
  t599 = extract<23:16>(v4938)
  t600 = extract<15:8>(v4938)
  t601 = extract<63:56>(v5160)
  t602 = extract<55:48>(v5160)
  t603 = extract<47:40>(v5160)
  t604 = extract<39:32>(v5160)
  t605 = extract<31:24>(v5160)
  t606 = extract<23:16>(v5160)
  t607 = extract<15:8>(v5160)
  t608 = extract<63:56>(v5187)
  t609 = extract<55:48>(v5187)
  t610 = extract<47:40>(v5187)
  t611 = extract<39:32>(v5187)
  t612 = extract<31:24>(v5187)
  t613 = extract<23:16>(v5187)
  t614 = extract<15:8>(v5187)
  t615 = extract<63:56>(v5202)
  t616 = extract<55:48>(v5202)
  t617 = extract<47:40>(v5202)
  t618 = extract<39:32>(v5202)
  t619 = extract<31:24>(v5202)
  t620 = extract<23:16>(v5202)
  t621 = extract<15:8>(v5202)
  t622 = extract<31:0>(v5269)
  t623 = (v5278 & 0x7fffff)
  t624 = extract<31:24>(v5281)
  t625 = extract<23:16>(v5281)
  t626 = extract<15:8>(v5281)
  t627 = (v5275 - 0x400)
  t628 = (v5298 & 0x7fffff)
  t629 = extract<31:0>(v5327)
  t630 = (v5334 & 0x7fffff)
  t631 = (v5281 - v5317)
  t632 = (v5399 - 0xc00001)
  t633 = (v5402 + extract<31:0>(v5389))
  t634 = (v5411 & 0x7fffff)
  t635 = (v5337 - v5446)
  t636 = extract<31:0>(v5389)
  t637 = (v5539 - 0xc00001)
  t638 = (v5542 & 0x7fffff)
  t639 = (extract<31:0>(v5565) & extract<31:0>(v5389))
  t640 = (v5567 | extract<31:0>(v5537))
  t641 = (v5575 + extract<31:0>(v5467))
  t642 = (v5591 - 0x2)
  t643 = (v5738 - v5745)
  t644 = ((v5760 == 1) ? 0x1 : 0x0)
  t645 = extract<63:56>(v5625)
  t646 = extract<55:48>(v5625)
  t647 = extract<47:40>(v5625)
  t648 = extract<39:32>(v5625)
  t649 = extract<31:24>(v5625)
  t650 = extract<23:16>(v5625)
  t651 = extract<15:8>(v5625)
  t652 = extract<63:56>(v5736)
  t653 = extract<55:48>(v5736)
  t654 = extract<47:40>(v5736)
  t655 = extract<39:32>(v5736)
  t656 = extract<31:24>(v5736)
  t657 = extract<23:16>(v5736)
  t658 = extract<15:8>(v5736)
  t659 = (v5843 - v5863)
  t660 = extract<31:0>(v5893)
  t661 = (v5960 - v5967)
  t662 = extract<31:0>(v5999)
  t663 = (((v5878 == 1) ? 0x1 : 0x0) & ((v5760 == 1) ? 0x1 : 0x0))
  t664 = zext<?>(v6008)
  t665 = (v6009 & extract<31:0>(v5999))
  t666 = extract<63:56>(v6013)
  t667 = extract<55:48>(v6013)
  t668 = extract<47:40>(v6013)
  t669 = extract<39:32>(v6013)
  t670 = extract<31:24>(v6012)
  t671 = extract<23:16>(v6012)
  t672 = extract<15:8>(v6012)
  t673 = extract<31:0>((0x10 + v5269))
  t674 = (v6096 & 0x7fffff)
  t675 = (v6182 - v5281)
  t676 = (extract<31:0>(v5327) + zext<?>(v6192))
  t677 = (v6198 & 0x7fffff)
  t678 = (v6223 - v5337)
  t679 = extract<63:56>(v6256)
  t680 = extract<55:48>(v6256)
  t681 = extract<47:40>(v6256)
  t682 = extract<39:32>(v6256)
  t683 = extract<31:24>(v6256)
  t684 = extract<23:16>(v6256)
  t685 = extract<15:8>(v6256)
  t686 = extract<63:56>(v6269)
  t687 = extract<55:48>(v6269)
  t688 = extract<47:40>(v6269)
  t689 = extract<39:32>(v6269)
  t690 = extract<31:24>(v6269)
  t691 = extract<23:16>(v6269)
  t692 = extract<15:8>(v6269)
  t693 = extract<63:56>(v6295)
  t694 = extract<55:48>(v6295)
  t695 = extract<47:40>(v6295)
  t696 = extract<39:32>(v6295)
  t697 = extract<31:24>(v6295)
  t698 = extract<23:16>(v6295)
  t699 = extract<15:8>(v6295)
  t700 = extract<63:56>(v6308)
  t701 = extract<55:48>(v6308)
  t702 = extract<47:40>(v6308)
  t703 = extract<39:32>(v6308)
  t704 = extract<31:24>(v6308)
  t705 = extract<23:16>(v6308)
  t706 = extract<15:8>(v6308)
  t707 = extract<63:56>(v6321)
  t708 = extract<55:48>(v6321)
  t709 = extract<47:40>(v6321)
  t710 = extract<39:32>(v6321)
  t711 = extract<31:24>(v6321)
  t712 = extract<23:16>(v6321)
  t713 = extract<15:8>(v6321)
  t714 = extract<63:56>(v6336)
  t715 = extract<55:48>(v6336)
  t716 = extract<47:40>(v6336)
  t717 = extract<39:32>(v6336)
  t718 = extract<31:24>(v6336)
  t719 = extract<23:16>(v6336)
  t720 = extract<15:8>(v6336)
  t721 = extract<63:56>(v6349)
  t722 = extract<55:48>(v6349)
  t723 = extract<47:40>(v6349)
  t724 = extract<39:32>(v6349)
  t725 = extract<31:24>(v6349)
  t726 = extract<23:16>(v6349)
  t727 = extract<15:8>(v6349)
  t728 = extract<63:56>(v6375)
  t729 = extract<55:48>(v6375)
  t730 = extract<47:40>(v6375)
  t731 = extract<39:32>(v6375)
  t732 = extract<31:24>(v6375)
  t733 = extract<23:16>(v6375)
  t734 = extract<15:8>(v6375)
  t735 = (extract<31:0>(v5467) + zext<?>(v6233))
  t736 = extract<15:8>(zext<?>(-(v6266)))
  t737 = extract<31:0>(v7242)
  t738 = (extract<31:0>(v8089) + extract<31:0>(v7791))
  t739 = (v8147 - v8130)
  t740 = extract<31:0>(v8158)
  t741 = ((v8173 + 0xffffffff) + zext<?>(v8167))
  t742 = (v8277 + zext<?>(v8271))
  t743 = ((v8280 + 0xffffffff) + 0x1)
  t744 = (v8324 - v8314)
  t745 = (v8297 + zext<?>(v8333))
  t746 = (v8341 >> 0x16)
  t747 = (v8350 & 0x1)
  t748 = extract<63:56>(v8385)
  t749 = extract<55:48>(v8385)
  t750 = extract<47:40>(v8385)
  t751 = extract<39:32>(v8385)
  t752 = extract<31:24>(v8385)
  t753 = extract<23:16>(v8385)
  t754 = extract<15:8>(v8385)
  t755 = extract<63:56>(v8406)
  t756 = extract<55:48>(v8406)
  t757 = extract<47:40>(v8406)
  t758 = extract<39:32>(v8406)
  t759 = extract<31:24>(v8406)
  t760 = extract<23:16>(v8406)
  t761 = extract<15:8>(v8406)
  t762 = -(v8406)
  t763 = (v8376 - 0x1)
  t764 = (0xffffffff + zext<?>(v8454))
  t765 = (v8460 - extract<31:0>(v8158))
  t766 = extract<63:56>(v8470)
  t767 = extract<55:48>(v8470)
  t768 = extract<47:40>(v8470)
  t769 = extract<39:32>(v8470)
  t770 = extract<31:24>(v8469)
  t771 = extract<23:16>(v8469)
  t772 = extract<15:8>(v8469)
  t773 = extract<31:0>((v8470 + v8439))
  t774 = extract<63:56>(v8490)
  t775 = extract<55:48>(v8490)
  t776 = extract<47:40>(v8490)
  t777 = extract<39:32>(v8490)
  t778 = extract<31:24>((v8470 + v8439))
  t779 = extract<23:16>((v8470 + v8439))
  t780 = extract<15:8>((v8470 + v8439))
  t781 = (v8489 >> 0x16)
  t782 = (v8505 & 0x1)
  t783 = ((extract<7:0>(v8513) & (((v8813 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8513) & extract<7:0>(v8358)) ^ extract<7:0>(v8358))))) ^ (((v8813 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8513) & extract<7:0>(v8358)) ^ extract<7:0>(v8358)))))
  t784 = zext<?>(v8840)
  t785 = extract<63:56>(v8842)
  t786 = extract<55:48>(v8842)
  t787 = extract<47:40>(v8842)
  t788 = extract<39:32>(v8842)
  t789 = extract<31:24>(v8841)
  t790 = extract<23:16>(v8841)
  t791 = extract<15:8>(v8841)
  t792 = (extract<7:0>((zext<16>((-(extract<7:0>(v7791)) - -(v6266))) * zext<?>(v7253))) + extract<7:0>(v8103))
  t793 = (v8840 | 0x1)
  t794 = zext<?>(v9406)
  t795 = extract<63:56>(v9408)
  t796 = extract<55:48>(v9408)
  t797 = extract<47:40>(v9408)
  t798 = extract<39:32>(v9408)
  t799 = extract<31:24>(v9407)
  t800 = extract<23:16>(v9407)
  t801 = extract<15:8>(v9407)
  t802 = (v6012 & 0x1)
  t803 = extract<63:56>(v9747)
  t804 = extract<55:48>(v9747)
  t805 = extract<47:40>(v9747)
  t806 = extract<39:32>(v9747)
  t807 = extract<31:24>(v9746)
  t808 = extract<23:16>(v9746)
  t809 = extract<15:8>(v9746)
  t810 = extract<63:56>(v10500)
  t811 = extract<55:48>(v10500)
  t812 = extract<47:40>(v10500)
  t813 = extract<39:32>(v10500)
  t814 = extract<31:24>(v10500)
  t815 = extract<23:16>(v10500)
  t816 = extract<15:8>(v10500)
  t817 = extract<31:0>(v6349)
  t818 = (v10673 - v10521)
  t819 = (v10673 - v10665)
  t820 = (extract<31:0>(v10696) - zext<?>(v10700))
  t821 = extract<63:56>(v10770)
  t822 = extract<55:48>(v10770)
  t823 = extract<47:40>(v10770)
  t824 = extract<39:32>(v10770)
  t825 = extract<31:24>(v10770)
  t826 = extract<23:16>(v10770)
  t827 = extract<15:8>(v10770)
  t828 = (extract<31:0>(v10894) & extract<31:0>(v10905))
  t829 = (v10927 - v10920)
  t830 = ((extract<31:0>(v10941) + extract<31:0>(v10934)) + zext<?>(v10950))
  t831 = (v10927 - v10965)
  t832 = (v10956 - (v10912 + zext<?>(v10974)))
  t833 = extract<63:56>(v10991)
  t834 = extract<55:48>(v10991)
  t835 = extract<47:40>(v10991)
  t836 = extract<39:32>(v10991)
  t837 = extract<31:24>(v10991)
  t838 = extract<23:16>(v10991)
  t839 = extract<15:8>(v10991)
  t840 = extract<63:56>(v10851)
  t841 = extract<55:48>(v10851)
  t842 = extract<47:40>(v10851)
  t843 = extract<39:32>(v10851)
  t844 = extract<31:24>(v10851)
  t845 = extract<23:16>(v10851)
  t846 = extract<15:8>(v10851)
  t847 = (v11095 - 0x27)
  t848 = ((v8469 + concat(v8446, v8447, v8448, v8449)) + zext<?>(v11104))
  t849 = extract<63:56>(v11077)
  t850 = extract<55:48>(v11077)
  t851 = extract<47:40>(v11077)
  t852 = extract<39:32>(v11077)
  t853 = extract<31:24>(v11077)
  t854 = extract<23:16>(v11077)
  t855 = extract<15:8>(v11077)
  t856 = extract<63:56>(v11367)
  t857 = extract<55:48>(v11367)
  t858 = extract<47:40>(v11367)
  t859 = extract<39:32>(v11367)
  t860 = extract<31:24>(v11367)
  t861 = extract<23:16>(v11367)
  t862 = extract<15:8>(v11367)
  t863 = extract<63:56>(v11452)
  t864 = extract<55:48>(v11452)
  t865 = extract<47:40>(v11452)
  t866 = extract<39:32>(v11452)
  t867 = extract<31:24>(v11452)
  t868 = extract<23:16>(v11452)
  t869 = extract<15:8>(v11452)
  t870 = -(extract<31:0>(v11471))
  t871 = (v11475 + extract<31:0>(v11471))
  t872 = extract<63:56>(v11554)
  t873 = extract<55:48>(v11554)
  t874 = extract<47:40>(v11554)
  t875 = extract<39:32>(v11554)
  t876 = extract<31:24>(v11554)
  t877 = extract<23:16>(v11554)
  t878 = extract<15:8>(v11554)
  t879 = -(extract<31:0>(v11499))
  t880 = (v11575 + extract<31:0>(v11499))
  t881 = extract<63:56>(v11793)
  t882 = extract<55:48>(v11793)
  t883 = extract<47:40>(v11793)
  t884 = extract<39:32>(v11793)
  t885 = extract<31:24>(v11793)
  t886 = extract<23:16>(v11793)
  t887 = extract<15:8>(v11793)
  t888 = extract<63:56>(v11904)
  t889 = extract<55:48>(v11904)
  t890 = extract<47:40>(v11904)
  t891 = extract<39:32>(v11904)
  t892 = extract<31:24>(v11904)
  t893 = extract<23:16>(v11904)
  t894 = extract<15:8>(v11904)
  t895 = extract<63:56>(v12224)
  t896 = extract<55:48>(v12224)
  t897 = extract<47:40>(v12224)
  t898 = extract<39:32>(v12224)
  t899 = extract<31:24>(v12224)
  t900 = extract<23:16>(v12224)
  t901 = extract<15:8>(v12224)
  t902 = extract<63:56>(v12228)
  t903 = extract<55:48>(v12228)
  t904 = extract<47:40>(v12228)
  t905 = extract<39:32>(v12228)
  t906 = extract<31:24>(v12228)
  t907 = extract<23:16>(v12228)
  t908 = extract<15:8>(v12228)
  t909 = extract<63:56>(v12248)
  t910 = extract<55:48>(v12248)
  t911 = extract<47:40>(v12248)
  t912 = extract<39:32>(v12248)
  t913 = extract<31:24>(v12248)
  t914 = extract<23:16>(v12248)
  t915 = extract<15:8>(v12248)
  t916 = extract<63:56>(v12244)
  t917 = extract<55:48>(v12244)
  t918 = extract<47:40>(v12244)
  t919 = extract<39:32>(v12244)
  t920 = extract<31:24>(v12244)
  t921 = extract<23:16>(v12244)
  t922 = extract<15:8>(v12244)
  t923 = extract<63:56>(v12202)
  t924 = extract<55:48>(v12202)
  t925 = extract<47:40>(v12202)
  t926 = extract<39:32>(v12202)
  t927 = extract<31:24>(v12202)
  t928 = extract<23:16>(v12202)
  t929 = extract<15:8>(v12202)
  t930 = extract<63:56>(v12258)
  t931 = extract<55:48>(v12258)
  t932 = extract<47:40>(v12258)
  t933 = extract<39:32>(v12258)
  t934 = extract<31:24>(v12258)
  t935 = extract<23:16>(v12258)
  t936 = extract<15:8>(v12258)
  t937 = extract<63:56>(v12236)
  t938 = extract<55:48>(v12236)
  t939 = extract<47:40>(v12236)
  t940 = extract<39:32>(v12236)
  t941 = extract<31:24>(v12236)
  t942 = extract<23:16>(v12236)
  t943 = extract<15:8>(v12236)
  t944 = extract<63:56>(v12384)
  t945 = extract<55:48>(v12384)
  t946 = extract<47:40>(v12384)
  t947 = extract<39:32>(v12384)
  t948 = extract<31:24>(v12384)
  t949 = extract<23:16>(v12384)
  t950 = extract<15:8>(v12384)
  t951 = extract<63:56>(v12386)
  t952 = extract<55:48>(v12386)
  t953 = extract<47:40>(v12386)
  t954 = extract<39:32>(v12386)
  t955 = extract<31:24>(v12386)
  t956 = extract<23:16>(v12386)
  t957 = extract<15:8>(v12386)
  t958 = extract<31:0>(v12526)
  t959 = -(v12573)
  t960 = extract<63:56>(v12230)
  t961 = extract<55:48>(v12230)
  t962 = extract<47:40>(v12230)
  t963 = extract<39:32>(v12230)
  t964 = extract<31:24>(v12230)
  t965 = extract<23:16>(v12230)
  t966 = extract<15:8>(v12230)
  t967 = extract<7:0>(v12654)
  t968 = (0x2 * extract<7:0>(v12654))
  t969 = (0x3 * extract<7:0>(v12654))
  t970 = (0x4 * extract<7:0>(v12654))
  t971 = (0x5 * extract<7:0>(v12654))
  t972 = (0x6 * extract<7:0>(v12654))
  t973 = (0x7 * extract<7:0>(v12654))
  t974 = (0x8 * extract<7:0>(v12654))
  t975 = (0x9 * extract<7:0>(v12654))
  t976 = (0xa * extract<7:0>(v12654))
  t977 = (0xb * extract<7:0>(v12654))
  t978 = (0xc * extract<7:0>(v12654))
  t979 = (0xd * extract<7:0>(v12654))
  t980 = (0xe * extract<7:0>(v12654))
  t981 = (0xf * extract<7:0>(v12654))
  t982 = (0x10 * extract<7:0>(v12654))
  t983 = (0x11 * extract<7:0>(v12654))
  t984 = (0x12 * extract<7:0>(v12654))
  t985 = (0x13 * extract<7:0>(v12654))
  t986 = (0x14 * extract<7:0>(v12654))
  t987 = (0x15 * extract<7:0>(v12654))
  t988 = (0x16 * extract<7:0>(v12654))
  t989 = (0x17 * extract<7:0>(v12654))
  t990 = (0x18 * extract<7:0>(v12654))
  t991 = (0x19 * extract<7:0>(v12654))
  t992 = (0x1a * extract<7:0>(v12654))
  t993 = (0x1b * extract<7:0>(v12654))
  t994 = (0x1c * extract<7:0>(v12654))
  t995 = (0x1d * extract<7:0>(v12654))
  t996 = (0x1e * extract<7:0>(v12654))
  t997 = (0x1f * extract<7:0>(v12654))
  t998 = (0x20 * extract<7:0>(v12654))
  t999 = (0x21 * extract<7:0>(v12654))
  t1000 = (0x22 * extract<7:0>(v12654))
  t1001 = (0x23 * extract<7:0>(v12654))
  t1002 = (0x24 * extract<7:0>(v12654))
  t1003 = (0x25 * extract<7:0>(v12654))
  t1004 = (0x26 * extract<7:0>(v12654))
  t1005 = (0x27 * extract<7:0>(v12654))
  t1006 = (0x28 * extract<7:0>(v12654))
  t1007 = (0x29 * extract<7:0>(v12654))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180aaa10a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813988ad: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x1813988bf: mov rdi, r8
    rdi = v2790;

    // 0x1813988c2: xor rdi, rsi
    rdi = v2792;

    // 0x1813988c9: mov rcx, rdi
    rcx = v2803;

    // 0x1813988d0: mov rdx, rdi
    rdx = v2803;

    // 0x1813988e4: mov r10, r8
    r10 = v2790;

    // 0x1813988e7: xor r10, r9
    r10 = v2832;

    // 0x1813988ee: mov rcx, r10
    rcx = v2843;

    // 0x1813988f5: mov rax, r10
    rax = v2843;

    // 0x181398927: mov rsi, r8
    rsi = v2790;

    // 0x18139892a: xor rsi, rdx
    rsi = v2911;

    // 0x181398931: mov rcx, rsi
    rcx = v2922;

    // 0x181398938: mov rdi, rsi
    rdi = v2922;

    // 0x181398963: mov rdi, r8
    rdi = v2790;

    // 0x181398966: xor rdi, rdx
    rdi = v2978;

    // 0x18139896d: mov rcx, rdi
    rcx = v2989;

    // 0x181398974: mov r10, rdi
    r10 = v2989;

    // 0x1813989a7: mov rdi, r8
    rdi = v2790;

    // 0x1813989aa: xor rdi, rsi
    rdi = v3061;

    // 0x1813989b1: mov rcx, rdi
    rcx = v3072;

    // 0x1813989b8: mov r10, rdi
    r10 = v3072;

    // 0x1813989c2: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x1813989c7: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x181398a2d: mov rdi, r8
    rdi = v2790;

    // 0x181398a30: xor rdi, rsi
    rdi = v3202;

    // 0x181398a37: mov rcx, rdi
    rcx = v3213;

    // 0x181398a3e: mov rax, rdi
    rax = v3213;

    // 0x181398a48: sub r11, r9
    r11 = v3200;

    // 0x181398a4b: imul r11, r10
    r11 = v3242;

    // 0x181398a60: mov rdi, r8
    rdi = v2790;

    // 0x181398a63: xor rdi, rsi
    rdi = v3265;

    // 0x181398a6a: mov rcx, rdi
    rcx = v3276;

    // 0x181398a71: mov r10, rdi
    r10 = v3276;

    // 0x181398a8f: mov rdi, r8
    rdi = v2790;

    // 0x181398a92: xor rdi, rsi
    rdi = v3323;

    // 0x181398a99: mov rcx, rdi
    rcx = v3334;

    // 0x181398aa0: mov rbx, rdi
    rbx = v3334;

    // 0x181398ade: mov rdi, r8
    rdi = v2790;

    // 0x181398ae1: xor rdi, rsi
    rdi = v3408;

    // 0x181398ae8: mov rcx, rdi
    rcx = v3419;

    // 0x181398aef: mov r10, rdi
    r10 = v3419;

    // 0x181398b18: mov rdi, rsi
    rdi = v3490;

    // 0x181398b28: xor r8, rsi
    r8 = v3496;

    // 0x181398b2f: mov rcx, r8
    rcx = v3505;

    // 0x181398b36: mov r10, r12
    r10 = v2673;

    // 0x181398b3e: mov r12, r8
    r12 = v3505;

    // 0x181398b58: add r11, r9
    r11 = v3250;

    // 0x181398b5b: mov rax, r12
    rax = v3576;

    // 0x181398b85: mov rbp, r13
    rbp = v3103;

    // 0x181398b94: mov r8, r15
    r8 = v3101;

    // 0x181398b97: xor r8, rsi
    r8 = t1;

    // 0x181398b9a: imul r8, rsi
    r8 = t2;

    // 0x181398b9e: mov rcx, r8
    rcx = v3649;

    // 0x181398ba1: shr rcx, 0x3c
    rcx = t3;

    // 0x181398ba5: mov rdi, r8
    rdi = v3649;

    // 0x181398ba8: shr rdi, 0x20
    rdi = t4;

    // 0x181398bac: shr rdi, cl
    rdi = t5;

    // 0x181398baf: add r9, r11
    r9 = v3583;

    // 0x181398bb2: xor rdi, r8
    rdi = t6;

    // 0x181398bb5: imul rdi, rsi
    rdi = t7;

    // 0x181398bc3: mov r11, r15
    r11 = v3101;

    // 0x181398bc6: xor r11, r8
    r11 = t8;

    // 0x181398bc9: imul r11, r8
    r11 = t9;

    // 0x181398bcd: mov rcx, r11
    rcx = v3708;

    // 0x181398bd0: shr rcx, 0x3c
    rcx = t10;

    // 0x181398bd4: mov rsi, r11
    rsi = v3708;

    // 0x181398bd7: shr rsi, 0x20
    rsi = t11;

    // 0x181398bdb: shr rsi, cl
    rsi = t12;

    // 0x181398bde: xor rsi, r11
    rsi = t13;

    // 0x181398be1: imul rsi, r8
    rsi = t14;

    // 0x181398be5: xor rdi, rsi
    rdi = t15;

    // 0x181398bf2: xor r8, rdi
    r8 = t16;

    // 0x181398bff: mov r11, r15
    r11 = v3101;

    // 0x181398c02: xor r11, rdi
    r11 = t17;

    // 0x181398c05: imul r11, rdi
    r11 = t18;

    // 0x181398c09: mov rcx, r11
    rcx = v3775;

    // 0x181398c0c: shr rcx, 0x3c
    rcx = t19;

    // 0x181398c10: mov r14, r11
    r14 = v3775;

    // 0x181398c13: shr r14, 0x20
    r14 = t20;

    // 0x181398c17: shr r14, cl
    r14 = t21;

    // 0x181398c22: xor r14, r11
    r14 = t22;

    // 0x181398c32: imul r14, rdi
    r14 = t23;

    // 0x181398c36: xor r14, rsi
    r14 = t24;

    // 0x181398c43: xor rcx, r14
    rcx = t25;

    // 0x181398c46: mov r14, rbx
    r14 = v3826;

    // 0x181398c4d: or rcx, r8
    rcx = t26;

    // 0x181398c50: sete dl
    rdx = t27;

    // 0x181398c5d: mov r8, r15
    r8 = v3101;

    // 0x181398c60: xor r8, rdi
    r8 = t28;

    // 0x181398c63: imul r8, rdi
    r8 = t29;

    // 0x181398c67: mov rcx, r8
    rcx = v3880;

    // 0x181398c6a: shr rcx, 0x3c
    rcx = t30;

    // 0x181398c6e: mov r13, r8
    r13 = v3880;

    // 0x181398c71: shr r13, 0x20
    r13 = t31;

    // 0x181398c75: shr r13, cl
    r13 = t32;

    // 0x181398c78: xor r13, r8
    r13 = t33;

    // 0x181398c7d: imul r13, rdi
    r13 = t34;

    // 0x181398c81: xor r13, rsi
    r13 = t35;

    // 0x181398c96: sete cl
    rcx = t36;

    // 0x181398c9e: mov r8, rcx
    r8 = v3950;

    // 0x181398cb0: xor r15, rax
    r15 = t37;

    // 0x181398cb3: imul r15, rax
    r15 = t38;

    // 0x181398cb7: mov rcx, r15
    rcx = v3979;

    // 0x181398cba: shr rcx, 0x3c
    rcx = t39;

    // 0x181398cbe: mov rdi, r15
    rdi = v3979;

    // 0x181398cc1: shr rdi, 0x20
    rdi = t40;

    // 0x181398cc5: shr rdi, cl
    rdi = t41;

    // 0x181398cc8: xor rdi, r15
    rdi = t42;

    // 0x181398ccb: mov rdx, qword ptr [r10 + 0x178]
    rdx = v2057;

    // 0x181398cd2: imul rdi, rax
    rdi = t43;

    // 0x181398cd6: xor rdi, rsi
    rdi = t44;

    // 0x181398cd9: sub rdi, r9
    rdi = t45;

    // 0x181398cdc: sub rdi, r14
    rdi = v4028;

    // 0x181398ce9: add r13, rdi
    r13 = t46;

    // 0x181398cfa: mov r10, rbp
    r10 = v3629;

    // 0x181398d05: seta r11b
    r11 = t47;

    // 0x181398d13: mov r15, rdx
    r15 = v4015;

    // 0x181398d16: xor r15, r8
    r15 = t48;

    // 0x181398d19: imul r15, r8
    r15 = t49;

    // 0x181398d1d: mov rcx, r15
    rcx = v4094;

    // 0x181398d20: shr rcx, 0x3c
    rcx = t50;

    // 0x181398d24: mov rdi, r15
    rdi = v4094;

    // 0x181398d27: shr rdi, 0x20
    rdi = t51;

    // 0x181398d2b: shr rdi, cl
    rdi = t52;

    // 0x181398d38: mov rsi, rdx
    rsi = v4015;

    // 0x181398d3b: xor rsi, rbp
    rsi = t53;

    // 0x181398d3e: imul rsi, rbp
    rsi = t54;

    // 0x181398d42: mov rcx, rsi
    rcx = v4134;

    // 0x181398d45: shr rcx, 0x3c
    rcx = t55;

    // 0x181398d49: mov rax, rsi
    rax = v4134;

    // 0x181398d4c: shr rax, 0x20
    rax = t56;

    // 0x181398d50: shr rax, cl
    rax = t57;

    // 0x181398d53: xor rdi, r15
    rdi = t58;

    // 0x181398d56: imul rdi, r8
    rdi = t59;

    // 0x181398d5a: xor rax, rsi
    rax = t60;

    // 0x181398d5d: imul rax, rbp
    rax = t61;

    // 0x181398d61: xor rdi, rax
    rdi = t62;

    // 0x181398d6e: xor r8, rdi
    r8 = t63;

    // 0x181398d7b: mov rdi, rdx
    rdi = v4015;

    // 0x181398d7e: xor rdi, rsi
    rdi = t64;

    // 0x181398d81: imul rdi, rsi
    rdi = t65;

    // 0x181398d85: mov rcx, rdi
    rcx = v4212;

    // 0x181398d88: shr rcx, 0x3c
    rcx = t66;

    // 0x181398d8c: mov r15, rdi
    r15 = v4212;

    // 0x181398d8f: shr r15, 0x20
    r15 = t67;

    // 0x181398d93: shr r15, cl
    r15 = t68;

    // 0x181398d96: xor r15, rdi
    r15 = t69;

    // 0x181398d99: imul r15, rsi
    r15 = t70;

    // 0x181398d9d: xor r15, rax
    r15 = t71;

    // 0x181398daa: xor rcx, r15
    rcx = t72;

    // 0x181398db3: sub rbx, r14
    rbx = v3826;

    // 0x181398db6: sub rbx, r13
    rbx = v4277;

    // 0x181398dc6: mov r10, rbx
    r10 = v4306;

    // 0x181398dc9: or rcx, r8
    rcx = t73;

    // 0x181398dcc: sete dil
    rdi = t74;

    // 0x181398dda: mov r8, rdx
    r8 = v4015;

    // 0x181398ddd: xor r8, rsi
    r8 = t75;

    // 0x181398de0: imul r8, rsi
    r8 = t76;

    // 0x181398de4: mov rcx, r8
    rcx = v4332;

    // 0x181398de7: shr rcx, 0x3c
    rcx = t77;

    // 0x181398deb: mov rbp, r8
    rbp = v4332;

    // 0x181398dee: shr rbp, 0x20
    rbp = t78;

    // 0x181398df2: shr rbp, cl
    rbp = t79;

    // 0x181398df5: xor rbp, r8
    rbp = t80;

    // 0x181398df8: imul rbp, rsi
    rbp = t81;

    // 0x181398dfc: and dil, r11b
    rdi = t82;

    // 0x181398dff: xor rbp, rax
    rbp = t83;

    // 0x181398e12: sete r11b
    r11 = t84;

    // 0x181398e20: xor rdx, rsi
    rdx = t85;

    // 0x181398e23: imul rdx, rsi
    rdx = t86;

    // 0x181398e27: mov rcx, rdx
    rcx = v4414;

    // 0x181398e2a: shr rcx, 0x3c
    rcx = t87;

    // 0x181398e2e: mov r8, rdx
    r8 = v4414;

    // 0x181398e31: shr r8, 0x20
    r8 = t88;

    // 0x181398e35: shr r8, cl
    r8 = t89;

    // 0x181398e3f: xor r8, rdx
    r8 = t90;

    // 0x181398e42: imul r8, rsi
    r8 = t91;

    // 0x181398e46: xor r8, rax
    r8 = t92;

    // 0x181398e53: mov rsi, qword ptr [rsp + 0x10]
    rsi = v3187;

    // 0x181398e58: imul rdi, rsi
    rdi = v4470;

    // 0x181398e6c: mov r12, qword ptr [rsp]
    r12 = v3547;

    // 0x181398e74: sub rdi, rbx
    rdi = v4474;

    // 0x181398e89: add rdi, r8
    rdi = t93;

    // 0x181398e8c: sub r8, r9
    r8 = t94;

    // 0x181398e8f: sub r8, r14
    r8 = v4539;

    // 0x181398e92: sub r8, r13
    r8 = v4547;

    // 0x181398e95: sub r8, r10
    r8 = v4555;

    // 0x181398ea2: add rax, r8
    rax = t95;

    // 0x181398ea5: mov rdx, qword ptr [rsp + 8]
    rdx = v2673;

    // 0x181398eaa: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x181398eb5: add r9, r14
    r9 = v4596;

    // 0x181398eb8: add r9, r13
    r9 = v4604;

    // 0x181398ebb: add r9, r10
    r9 = v4612;

    // 0x181398ecb: mov r10, r11
    r10 = v4445;

    // 0x181398ed2: add r15, rax
    r15 = v4630;

    // 0x181398ed5: mov rax, qword ptr [rdx + 0x80]
    rax = v2049;

    // 0x181398ee6: imul rcx, rax
    rcx = t96;

    // 0x181398eee: add rcx, rax
    rcx = v4652;

    // 0x181398ef1: mov r8, qword ptr [rdx + 0x120]
    r8 = v2058;

    // 0x181398f0c: imul rax, r8
    rax = t97;

    // 0x181398f1a: add rcx, rax
    rcx = t98;

    // 0x181398f2c: mov rax, rsi
    rax = v4472;

    // 0x181398f2f: imul rcx, rsi
    rcx = v4704;

    // 0x181398f33: sub r9, rcx
    r9 = t99;

    // 0x181398f40: add rdx, r9
    rdx = t100;

    // 0x181398f47: mov rsi, r12
    rsi = v4496;

    // 0x181398f4a: add rdx, rcx
    rdx = v4723;

    // 0x181398f57: mov r12, qword ptr [rsp + 0x48]
    r12 = v3137;

    // 0x181398f6a: add r9, r14
    r9 = v4767;

    // 0x181398f6d: imul r9, rax
    r9 = v4769;

    // 0x181398f74: mov rax, rsi
    rax = v4749;

    // 0x181398f7f: sub r14, rax
    r14 = v4781;

    // 0x181398f90: mov rax, qword ptr [rsp + 0x40]
    rax = v3804;

    // 0x181398f99: sub r14, rbp
    r14 = v4806;

    // 0x181398fa9: mov rcx, qword ptr [rsp + 0x38]
    rcx = v3950;

    // 0x181398fb2: sub r14, rsi
    r14 = v4824;

    // 0x181398fb8: mov r11, qword ptr [rsp + 0x30]
    r11 = v4293;

    // 0x181398fc1: or r11, rax
    r11 = v4818;

    // 0x181398fce: imul rax, r8
    rax = t101;

    // 0x181398fd2: add r8, rdx
    r8 = t102;

    // 0x181398fd5: or rcx, r11
    rcx = v4870;

    // 0x181398fd8: sub rax, rdx
    rax = t103;

    // 0x181398fdb: neg rdx
    rdx = t104;

    // 0x181398fe2: add r8, rdx
    r8 = v4883;

    // 0x181398fe5: sub rax, rdx
    rax = v4898;

    // 0x181398fec: add rax, r8
    rax = v4918;

    // 0x181398fef: mov r8, qword ptr [rsp + 8]
    r8 = v2673;

    // 0x181399005: imul rax, qword ptr [rsp + 0x10]
    rax = v4959;

    // 0x18139900b: mov rcx, qword ptr [rsp + 0x18]
    rcx = v4512;

    // 0x181399014: sub rdi, rcx
    rdi = v4531;

    // 0x181399017: mov rdx, rcx
    rdx = v4967;

    // 0x181399024: add rcx, rdi
    rcx = t105;

    // 0x18139902c: add rax, rbx
    rax = v4991;

    // 0x18139902f: add rax, rdx
    rax = v4999;

    // 0x181399043: add rdx, rcx
    rdx = v5017;

    // 0x18139905b: sub r14, r13
    r14 = v4848;

    // 0x18139906f: add r9, rax
    r9 = v4777;

    // 0x181399072: add r9, qword ptr [rsp]
    r9 = v5076;

    // 0x181399076: add r9, rbp
    r9 = v5084;

    // 0x181399079: add r9, rsi
    r9 = v5092;

    // 0x18139907c: add r9, r13
    r9 = v5100;

    // 0x18139907f: add r9, rcx
    r9 = v5108;

    // 0x18139908f: mov r12, r8
    r12 = v4946;

    // 0x18139909d: pop rbp
    rbp = v2057;

    // 0x180d6d84e: mov rbp, rsp
    rbp = v5165;

    // 0x180d6d858: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180d6d86f: mov rdx, qword ptr [r12 + 0x120]
    rdx = v4938;

    // 0x180d6d87e: mov rsi, qword ptr [r12 + 0x198]
    rsi = v5029;

    // 0x180d6d89e: sub rcx, rsi
    rcx = t106;

    // 0x180d6d8a1: add rcx, rax
    rcx = t107;

    // 0x180d6d8ae: add r11, rcx
    r11 = t108;

    // 0x180d6d8bf: imul r14, rdx
    r14 = t109;

    // 0x180d6d8c8: mov r15d, r14d
    r15 = t110;

    // 0x180d6d8cb: mov eax, r14d
    rax = t111;

    // 0x180d6d8ce: and eax, ecx
    rax = t112;

    // 0x180d6d8d0: mov ebx, eax
    rbx = t112;

    // 0x180d6d8d5: sub r15d, r8d
    r15 = t113;

    // 0x180d6d8dd: and r15d, ecx
    r15 = t114;

    // 0x180d6d8e0: mov r10, r14
    r10 = v5269;

    // 0x180d6d8e3: shr r10, 0x17
    r10 = t115;

    // 0x180d6d8e7: mov edx, r10d
    rdx = t116;

    // 0x180d6d8ea: and edx, ecx
    rdx = t117;

    // 0x180d6d8ec: mov r13d, edx
    r13 = t117;

    // 0x180d6d8f4: mov rdi, r8
    rdi = v5200;

    // 0x180d6d90c: seta sil
    rsi = t118;

    // 0x180d6d913: mov eax, r10d
    rax = t119;

    // 0x180d6d916: sub eax, edi
    rax = t120;

    // 0x180d6d918: add eax, esi
    rax = t121;

    // 0x180d6d91a: mov ebx, eax
    rbx = t121;

    // 0x180d6d91c: shl rax, 0x17
    rax = t122;

    // 0x180d6d920: or r15, rax
    r15 = t123;

    // 0x180d6d927: and ebx, edx
    rbx = t124;

    // 0x180d6d930: mov r12, r14
    r12 = v5269;

    // 0x180d6d933: shr r12, 0x2e
    r12 = t125;

    // 0x180d6d955: mov r9d, r13d
    r9 = t117;

    // 0x180d6d958: seta cl
    rcx = t126;

    // 0x180d6d95b: mov edx, esi
    rdx = t127;

    // 0x180d6d95d: sub edx, edi
    rdx = t128;

    // 0x180d6d967: sete dil
    rdi = t129;

    // 0x180d6d96b: and edi, esi
    rdi = t130;

    // 0x180d6d96d: or edi, ecx
    rdi = t131;

    // 0x180d6d972: add edi, r12d
    rdi = t132;

    // 0x180d6d975: sub edi, eax
    rdi = t133;

    // 0x180d6d977: shl rdi, 0x2e
    rdi = t134;

    // 0x180d6d985: and r15, rax
    r15 = t135;

    // 0x180d6d988: or r15, rdi
    r15 = t136;

    // 0x180d6d995: mov rdx, r15
    rdx = v5625;

    // 0x180d6d998: xor rdx, rax
    rdx = t137;

    // 0x180d6d99b: imul rdx, rax
    rdx = t138;

    // 0x180d6d99f: mov rcx, rdx
    rcx = v5643;

    // 0x180d6d9a2: shr rcx, 0x3c
    rcx = t139;

    // 0x180d6d9a6: mov rsi, rdx
    rsi = v5643;

    // 0x180d6d9a9: shr rsi, 0x20
    rsi = t140;

    // 0x180d6d9ad: shr rsi, cl
    rsi = t141;

    // 0x180d6d9b0: xor rsi, rdx
    rsi = t142;

    // 0x180d6d9b3: imul rsi, rax
    rsi = t143;

    // 0x180d6d9b7: mov rdi, rsi
    rdi = v5679;

    // 0x180d6d9c4: mov rdx, r15
    rdx = v5625;

    // 0x180d6d9c7: xor rdx, rax
    rdx = t144;

    // 0x180d6d9ca: imul rdx, rax
    rdx = t145;

    // 0x180d6d9ce: mov rcx, rdx
    rcx = v5696;

    // 0x180d6d9d1: shr rcx, 0x3c
    rcx = t146;

    // 0x180d6d9d5: mov rsi, rdx
    rsi = v5696;

    // 0x180d6d9d8: shr rsi, 0x20
    rsi = t147;

    // 0x180d6d9dc: shr rsi, cl
    rsi = t148;

    // 0x180d6d9df: xor rsi, rdx
    rsi = t149;

    // 0x180d6d9e2: imul rsi, rax
    rsi = t150;

    // 0x180d6d9e6: mov r8, rdi
    r8 = v5683;

    // 0x180d6d9e9: xor rsi, rdi
    rsi = t151;

    // 0x180d6d9fb: setne cl
    rcx = t152;

    // 0x180d6da05: sete bl
    rbx = t153;

    // 0x180d6da15: mov rsi, r15
    rsi = v5625;

    // 0x180d6da1c: xor rsi, rax
    rsi = t154;

    // 0x180d6da1f: imul rsi, rax
    rsi = t155;

    // 0x180d6da23: mov rcx, rsi
    rcx = v5803;

    // 0x180d6da26: shr rcx, 0x3c
    rcx = t156;

    // 0x180d6da2a: mov rdi, rsi
    rdi = v5803;

    // 0x180d6da2d: shr rdi, 0x20
    rdi = t157;

    // 0x180d6da31: shr rdi, cl
    rdi = t158;

    // 0x180d6da34: xor rdi, rsi
    rdi = t159;

    // 0x180d6da37: imul rdi, rax
    rdi = t160;

    // 0x180d6da3b: xor rdi, r8
    rdi = t161;

    // 0x180d6da3e: mov rdx, r8
    rdx = v5736;

    // 0x180d6da54: setne cl
    rcx = t162;

    // 0x180d6da5e: sete dil
    rdi = t163;

    // 0x180d6da70: mov rsi, r15
    rsi = v5625;

    // 0x180d6da73: xor rsi, rax
    rsi = t164;

    // 0x180d6da76: imul rsi, rax
    rsi = t165;

    // 0x180d6da7a: mov rcx, rsi
    rcx = v5910;

    // 0x180d6da7d: shr rcx, 0x3c
    rcx = t166;

    // 0x180d6da81: mov r8, rsi
    r8 = v5910;

    // 0x180d6da84: shr r8, 0x20
    r8 = t167;

    // 0x180d6da88: shr r8, cl
    r8 = t168;

    // 0x180d6da8b: xor r8, rsi
    r8 = t169;

    // 0x180d6da8e: imul r8, rax
    r8 = t170;

    // 0x180d6da92: mov eax, edi
    rax = t171;

    // 0x180d6da94: and al, bl
    rax = t172;

    // 0x180d6da96: xor r8, rdx
    r8 = t173;

    // 0x180d6daa8: setne sil
    rsi = t174;

    // 0x180d6dab8: sete cl
    rcx = t175;

    // 0x180d6dabe: movzx r13d, al
    r13 = t176;

    // 0x180d6dac2: and r13d, ecx
    r13 = t177;

    // 0x180d6dac5: imul r11, r13
    r11 = t178;

    // 0x180d6dad9: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5215;

    // 0x180d6db09: lea r8d, [r14 + 0x10]
    r8 = t179;

    // 0x180d6db1c: mov rcx, rax
    rcx = v6101;

    // 0x180d6db1f: or rcx, rsi
    rcx = v6054;

    // 0x180d6db26: mov r14, rsi
    r14 = v6054;

    // 0x180d6db3e: sub rax, r11
    rax = t180;

    // 0x180d6db57: and r8d, edx
    r8 = t181;

    // 0x180d6db5e: adc r10d, 0
    r10 = t182;

    // 0x180d6db62: mov esi, r10d
    rsi = t182;

    // 0x180d6db65: shl r10, 0x17
    r10 = t183;

    // 0x180d6db69: or r8, r10
    r8 = t184;

    // 0x180d6db6c: and esi, edx
    rsi = t185;

    // 0x180d6db71: lea rsi, [r11 + rdi]
    rsi = t186;

    // 0x180d6db75: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5134;

    // 0x180d6db7c: mov r11, qword ptr [r10]
    r11 = v4644;

    // 0x180d6db86: mov rdi, qword ptr [r10 + 8]
    rdi = v2059;

    // 0x180d6db91: mov rdi, qword ptr [r10 + 0x38]
    rdi = v2050;

    // 0x180d6db9c: mov r11, qword ptr [r10 + 0x50]
    r11 = v2234;

    // 0x180d6dba7: mov rdi, qword ptr [r10 + 0x78]
    rdi = v2048;

    // 0x180d6dbb2: mov rdi, qword ptr [r10 + 0x80]
    rdi = v4664;

    // 0x180d6dbc0: mov rdi, qword ptr [r10 + 0xb8]
    rdi = v2054;

    // 0x180d6dbcb: mov r9, qword ptr [r10 + 0xc0]
    r9 = v2398;

    // 0x180d6dbd2: mov r11, qword ptr [r10 + 0xc8]
    r11 = v2051;

    // 0x180d6dbe0: mov rdi, qword ptr [r10 + 0xf0]
    rdi = v2247;

    // 0x180d6dbee: mov r11, qword ptr [r10 + 0x170]
    r11 = v2411;

    // 0x180d6dbfc: mov rdi, qword ptr [r10 + 0x178]
    rdi = v2057;

    // 0x180d6dc0b: adc r12d, 0
    r12 = t187;

    // 0x180d6dc0f: shl r12, 0x2e
    r12 = t188;

    // 0x180d6dc1d: and r8, rax
    r8 = t189;

    // 0x180d6dc20: or r8, r12
    r8 = t190;

    // 0x180d6dc30: add rax, qword ptr [rbp - 0xb0]
    rax = t191;

    // 0x180d6dc37: sub rax, r8
    rax = t192;

    // 0x180d6dc44: add rsi, rax
    rsi = t193;

    // 0x180d6dc54: mov r11, rax
    r11 = v6459;

    // 0x180d6dc5a: add r11, r8
    r11 = t194;

    // 0x180d6dc5d: imul rsi, r13
    rsi = t195;

    // 0x180d6dc61: add r11, rsi
    r11 = t196;

    // 0x180d6dc64: imul r11, r15
    r11 = v6489;

    // 0x180d6dc75: mov r8, rsi
    r8 = v6503;

    // 0x180d6dc7c: sub rax, r11
    rax = t197;

    // 0x180d6dc86: add rcx, r11
    rcx = t198;

    // 0x180d6dc8d: add rcx, rax
    rcx = v6559;

    // 0x180d6dcab: mov rax, r8
    rax = v6519;

    // 0x180d6dcbe: mov rdx, rcx
    rdx = v6604;

    // 0x180d6dccb: mov r11, rdi
    r11 = v6581;

    // 0x180d6dcce: xor r11, r8
    r11 = v6614;

    // 0x180d6dcd5: mov rcx, r11
    rcx = v6625;

    // 0x180d6dcdc: mov rax, r11
    rax = v6625;

    // 0x180d6dd0e: mov r11, rdi
    r11 = v6581;

    // 0x180d6dd11: xor r11, r8
    r11 = v6694;

    // 0x180d6dd18: mov rcx, r11
    rcx = v6705;

    // 0x180d6dd1f: mov rsi, r11
    rsi = v6705;

    // 0x180d6dd3d: mov r11, rdi
    r11 = v6581;

    // 0x180d6dd40: xor r11, r8
    r11 = v6752;

    // 0x180d6dd47: mov rcx, r11
    rcx = v6763;

    // 0x180d6dd4e: mov rbx, r11
    rbx = v6763;

    // 0x180d6dd89: mov r11, rdi
    r11 = v6581;

    // 0x180d6dd8c: xor r11, r8
    r11 = v6835;

    // 0x180d6dd93: mov rcx, r11
    rcx = v6846;

    // 0x180d6dd9a: mov rbx, r11
    rbx = v6846;

    // 0x180d6dda1: shr rbx, cl
    rbx = v6861;

    // 0x180d6ddc6: sub cl, byte ptr [rbp - 0x98]
    rcx = t199;

    // 0x180d6ddd2: mov r11, rdi
    r11 = v6581;

    // 0x180d6ddd9: mov r8, rdi
    r8 = v6581;

    // 0x180d6de3e: mov r11, rdi
    r11 = v6581;

    // 0x180d6de63: mul cl
    rax = t200;

    // 0x180d6de69: mov eax, dword ptr [rbp - 8]
    rax = t201;

    // 0x180d6de6c: and al, byte ptr [rbp - 0xc]
    rax = t202;

    // 0x180d6de6f: and al, byte ptr [rbp - 0x78]
    rax = t203;

    // 0x180d6de86: mov rsi, r10
    rsi = v6388;

    // 0x180d6deac: or rcx, rsi
    rcx = v7341;

    // 0x180d6dee5: or rcx, r10
    rcx = v7441;

    // 0x180d6df03: mov rax, rcx
    rax = v7464;

    // 0x180d6df09: mov r10, rax
    r10 = v7475;

    // 0x180d6df1d: mov rax, r9
    rax = v7457;

    // 0x180d6df2e: add rax, r10
    rax = v7480;

    // 0x180d6df3e: mov rsi, rax
    rsi = v7507;

    // 0x180d6df41: xor rsi, rdx
    rsi = v7523;

    // 0x180d6df48: mov rcx, rsi
    rcx = v7534;

    // 0x180d6df4f: mov r8, rsi
    r8 = v7534;

    // 0x180d6df6a: mov r9, rax
    r9 = v7507;

    // 0x180d6df6d: xor r9, rsi
    r9 = v7574;

    // 0x180d6df74: mov rcx, r9
    rcx = v7585;

    // 0x180d6df7b: mov rdx, r9
    rdx = v7585;

    // 0x180d6df99: mov r9, rax
    r9 = v7507;

    // 0x180d6df9c: xor r9, rsi
    r9 = v7632;

    // 0x180d6dfa3: mov rcx, r9
    rcx = v7643;

    // 0x180d6dfaa: mov r10, r9
    r10 = v7643;

    // 0x180d6dfe5: mov r9, rax
    r9 = v7507;

    // 0x180d6dfe8: xor r9, r8
    r9 = v7715;

    // 0x180d6dfef: mov rcx, r9
    rcx = v7726;

    // 0x180d6dff6: mov r10, r9
    r10 = v7726;

    // 0x180d6e01d: mov r14, qword ptr [rbp - 0x98]
    r14 = v6256;

    // 0x180d6e024: sub cl, r14b
    rcx = t204;

    // 0x180d6e02d: mov r8, rax
    r8 = v7507;

    // 0x180d6e034: mov r9, rax
    r9 = v7507;

    // 0x180d6e08e: mov rsi, rax
    rsi = v7507;

    // 0x180d6e0b9: mul cl
    rax = t205;

    // 0x180d6e0bb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7217;

    // 0x180d6e0bf: sub al, cl
    rax = t206;

    // 0x180d6e0c1: mul byte ptr [rbp - 8]
    rax = t207;

    // 0x180d6e0c4: add ecx, r14d
    rcx = t208;

    // 0x180d6e0c7: add al, cl
    rax = t209;

    // 0x180d6e0d6: mov rax, qword ptr [rbp - 0x90]
    rax = v6349;

    // 0x180d6e0dd: mov rdx, rax
    rdx = v8126;

    // 0x180d6e0e0: and rdx, r10
    rdx = t210;

    // 0x180d6e0ed: add rsi, rax
    rsi = t211;

    // 0x180d6e0f0: and rsi, r10
    rsi = t212;

    // 0x180d6e0f3: mov rcx, rax
    rcx = v8126;

    // 0x180d6e0f6: mov r8, rax
    r8 = v8126;

    // 0x180d6e0f9: shr rcx, 0x29
    rcx = t213;

    // 0x180d6e100: mov edx, ecx
    rdx = t214;

    // 0x180d6e102: adc edx, -1
    rdx = t215;

    // 0x180d6e105: shl rdx, 0x29
    rdx = t216;

    // 0x180d6e109: or rdx, rsi
    rdx = t217;

    // 0x180d6e113: sub r13, rdx
    r13 = t218;

    // 0x180d6e116: mov r14, rdi
    r14 = v6581;

    // 0x180d6e11d: mov r9, rdi
    r9 = v6581;

    // 0x180d6e120: mov rax, r10
    rax = v8124;

    // 0x180d6e126: mov rsi, rdi
    rsi = v6581;

    // 0x180d6e12f: mov r10, r8
    r10 = v8156;

    // 0x180d6e132: sub r10, rdi
    r10 = v8246;

    // 0x180d6e135: mov rbx, rdi
    rbx = v6581;

    // 0x180d6e138: mov rdi, r10
    rdi = v8248;

    // 0x180d6e13b: and rdi, rax
    rdi = t219;

    // 0x180d6e13e: mov r15, rax
    r15 = v8220;

    // 0x180d6e144: mov eax, ecx
    rax = t220;

    // 0x180d6e146: adc eax, 0
    rax = t221;

    // 0x180d6e14d: adc eax, -1
    rax = t222;

    // 0x180d6e150: sub eax, r14d
    rax = t222;

    // 0x180d6e158: add r10, rsi
    r10 = t223;

    // 0x180d6e15b: and r10, r15
    r10 = t224;

    // 0x180d6e161: mov r11d, eax
    r11 = t222;

    // 0x180d6e164: adc r11d, 0
    r11 = t225;

    // 0x180d6e168: shr r11d, 0x16
    r11 = t226;

    // 0x180d6e16c: and r11d, 1
    r11 = t227;

    // 0x180d6e170: mov rsi, r8
    rsi = v8156;

    // 0x180d6e173: neg rsi
    rsi = t228;

    // 0x180d6e176: and rsi, r15
    rsi = t229;

    // 0x180d6e179: mov r10, rbx
    r10 = v8256;

    // 0x180d6e17c: sub r10, r8
    r10 = t230;

    // 0x180d6e186: mov r8, r10
    r8 = v8385;

    // 0x180d6e189: and r8, r15
    r8 = t231;

    // 0x180d6e196: seta r10b
    r10 = t232;

    // 0x180d6e1a5: adc r14d, -1
    r14 = t233;

    // 0x180d6e1a9: sub r14d, ecx
    r14 = t234;

    // 0x180d6e1b3: lea ecx, [r14 + r10]
    rcx = t235;

    // 0x180d6e1be: mov r9d, ecx
    r9 = t235;

    // 0x180d6e1c1: shr r9d, 0x16
    r9 = t236;

    // 0x180d6e1c5: and r9d, 1
    r9 = t237;

    // 0x180d6e1c9: mov r10d, r9d
    r10 = t237;

    // 0x180d6e1cc: and r10b, r11b
    r10 = t238;

    // 0x180d6e1cf: xor r10b, r11b
    r10 = t239;

    // 0x180d6e1d2: shl rax, 0x29
    rax = t240;

    // 0x180d6e1d6: or rax, rdi
    rax = t241;

    // 0x180d6e1e3: mov r11, rax
    r11 = v8544;

    // 0x180d6e1e6: xor r11, rsi
    r11 = t242;

    // 0x180d6e1e9: imul r11, rsi
    r11 = t243;

    // 0x180d6e1ed: mov rcx, r11
    rcx = v8562;

    // 0x180d6e1f0: shr rcx, 0x3c
    rcx = t244;

    // 0x180d6e1f4: mov rdi, r11
    rdi = v8562;

    // 0x180d6e1f7: shr rdi, 0x20
    rdi = t245;

    // 0x180d6e1fb: shr rdi, cl
    rdi = t246;

    // 0x180d6e208: mov r8, rax
    r8 = v8544;

    // 0x180d6e20b: xor r8, r14
    r8 = t247;

    // 0x180d6e20e: imul r8, r14
    r8 = t248;

    // 0x180d6e212: mov rcx, r8
    rcx = v8602;

    // 0x180d6e215: shr rcx, 0x3c
    rcx = t249;

    // 0x180d6e219: mov r12, r8
    r12 = v8602;

    // 0x180d6e21c: shr r12, 0x20
    r12 = t250;

    // 0x180d6e220: shr r12, cl
    r12 = t251;

    // 0x180d6e223: xor rdi, r11
    rdi = t252;

    // 0x180d6e226: imul rdi, rsi
    rdi = t253;

    // 0x180d6e22a: xor r12, r8
    r12 = t254;

    // 0x180d6e22d: imul r12, r14
    r12 = t255;

    // 0x180d6e231: xor r12, rdi
    r12 = t256;

    // 0x180d6e23e: xor rsi, r12
    rsi = t257;

    // 0x180d6e24b: mov r11, rax
    r11 = v8544;

    // 0x180d6e24e: xor r11, r8
    r11 = t258;

    // 0x180d6e251: imul r11, r8
    r11 = t259;

    // 0x180d6e255: mov rcx, r11
    rcx = v8680;

    // 0x180d6e258: shr rcx, 0x3c
    rcx = t260;

    // 0x180d6e25c: mov r14, r11
    r14 = v8680;

    // 0x180d6e25f: shr r14, 0x20
    r14 = t261;

    // 0x180d6e263: shr r14, cl
    r14 = t262;

    // 0x180d6e266: xor r14, r11
    r14 = t263;

    // 0x180d6e269: imul r14, r8
    r14 = t264;

    // 0x180d6e26d: xor r14, rdi
    r14 = t265;

    // 0x180d6e27a: xor r8, r14
    r8 = t266;

    // 0x180d6e27d: or r8, rsi
    r8 = t267;

    // 0x180d6e28a: xor rax, rsi
    rax = t268;

    // 0x180d6e28d: imul rax, rsi
    rax = t269;

    // 0x180d6e291: mov rcx, rax
    rcx = v8752;

    // 0x180d6e294: shr rcx, 0x3c
    rcx = t270;

    // 0x180d6e298: mov r11, rax
    r11 = v8752;

    // 0x180d6e29b: shr r11, 0x20
    r11 = t271;

    // 0x180d6e29f: shr r11, cl
    r11 = t272;

    // 0x180d6e2a2: xor r11, rax
    r11 = t273;

    // 0x180d6e2a5: imul r11, rsi
    r11 = t274;

    // 0x180d6e2a9: xor r11, rdi
    r11 = t275;

    // 0x180d6e2b6: xor rax, r11
    rax = t276;

    // 0x180d6e2b9: or rax, r8
    rax = t277;

    // 0x180d6e2bc: not r10b
    r10 = t278;

    // 0x180d6e2bf: setne al
    rax = t279;

    // 0x180d6e2c2: and al, r10b
    rax = t280;

    // 0x180d6e2c5: and r9b, al
    r9 = t281;

    // 0x180d6e2c8: xor r9b, al
    r9 = t282;

    // 0x180d6e2cb: movzx eax, r9b
    rax = t283;

    // 0x180d6e2cf: mov rsi, r13
    rsi = v8201;

    // 0x180d6e2d2: imul rsi, rax
    rsi = t284;

    // 0x180d6e2d6: mov r15, rax
    r15 = v8842;

    // 0x180d6e2e0: add rsi, rdx
    rsi = t285;

    // 0x180d6e2ed: mov r12, qword ptr [rbp - 0x48]
    r12 = v5215;

    // 0x180d6e30e: mov r8, qword ptr [rbp - 0x68]
    r8 = v6503;

    // 0x180d6e315: mov rax, qword ptr [rbp - 0x50]
    rax = v6334;

    // 0x180d6e31c: sub rax, rsi
    rax = t286;

    // 0x180d6e31f: add rdx, rax
    rdx = t287;

    // 0x180d6e322: mov r14, qword ptr [rbp - 0x58]
    r14 = v6073;

    // 0x180d6e326: imul rdx, r14
    rdx = v8929;

    // 0x180d6e331: sub r11, rsi
    r11 = t288;

    // 0x180d6e334: sub r11, rdx
    r11 = t289;

    // 0x180d6e337: mov r13, r11
    r13 = v8953;

    // 0x180d6e33a: add rdx, rsi
    rdx = t290;

    // 0x180d6e34f: add r9, rax
    r9 = v8913;

    // 0x180d6e36d: mov rdi, rbx
    rdi = v8256;

    // 0x180d6e370: xor rdi, rsi
    rdi = v9013;

    // 0x180d6e377: mov rcx, rdi
    rcx = v9024;

    // 0x180d6e37e: mov r10, rdi
    r10 = v9024;

    // 0x180d6e3ad: mov rax, rbx
    rax = v8256;

    // 0x180d6e3b0: xor rax, rdi
    rax = v9085;

    // 0x180d6e3b7: mov rcx, rax
    rcx = v9096;

    // 0x180d6e3be: mov r8, rax
    r8 = v9096;

    // 0x180d6e3d5: mov r9, rbx
    r9 = v8256;

    // 0x180d6e3d8: xor r9, rax
    r9 = v9132;

    // 0x180d6e3df: mov rcx, r9
    rcx = v9143;

    // 0x180d6e3e6: mov rsi, r9
    rsi = v9143;

    // 0x180d6e408: mov rdi, rbx
    rdi = v8256;

    // 0x180d6e412: xor rdi, rax
    rdi = v9194;

    // 0x180d6e419: mov rcx, rdi
    rcx = v9216;

    // 0x180d6e420: mov r9, rdi
    r9 = v9216;

    // 0x180d6e45b: mov rdi, rbx
    rdi = v8256;

    // 0x180d6e45e: xor rdi, rax
    rdi = v9288;

    // 0x180d6e465: mov rcx, rdi
    rcx = v9299;

    // 0x180d6e46c: mov r9, rdi
    r9 = v9299;

    // 0x180d6e4a5: mov rax, qword ptr [rbp - 0xa8]
    rax = v6664;

    // 0x180d6e4ac: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6902;

    // 0x180d6e4b0: mov bl, byte ptr [rbp - 8]
    rbx = t291;

    // 0x180d6e4be: mov ecx, r15d
    rcx = t283;

    // 0x180d6e4c1: or cl, al
    rcx = t292;

    // 0x180d6e4c3: movzx eax, cl
    rax = t293;

    // 0x180d6e4ca: imul r11, rax
    r11 = t294;

    // 0x180d6e4d8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5625;

    // 0x180d6e4dc: xor rsi, rdx
    rsi = t295;

    // 0x180d6e4df: imul rsi, rdx
    rsi = t296;

    // 0x180d6e4e3: mov rcx, rsi
    rcx = v9436;

    // 0x180d6e4e6: shr rcx, 0x3c
    rcx = t297;

    // 0x180d6e4ea: mov rax, rsi
    rax = v9436;

    // 0x180d6e4ed: shr rax, 0x20
    rax = t298;

    // 0x180d6e4f1: shr rax, cl
    rax = t299;

    // 0x180d6e4f4: add r11, r8
    r11 = t300;

    // 0x180d6e4f7: xor rax, rsi
    rax = t301;

    // 0x180d6e4fa: imul rax, rdx
    rax = t302;

    // 0x180d6e4fe: xor rax, qword ptr [rbp - 0x38]
    rax = t303;

    // 0x180d6e502: mov r9, r14
    r9 = v8937;

    // 0x180d6e515: sub rbx, r11
    rbx = t304;

    // 0x180d6e51f: imul rbx, rcx
    rbx = v9504;

    // 0x180d6e523: sub rax, r11
    rax = t305;

    // 0x180d6e526: sub rax, rbx
    rax = t306;

    // 0x180d6e533: mov r8, rdi
    r8 = v9393;

    // 0x180d6e536: xor rdi, rsi
    rdi = v9545;

    // 0x180d6e53d: mov rcx, rdi
    rcx = v9556;

    // 0x180d6e544: mov rdx, rdi
    rdx = v9556;

    // 0x180d6e558: add r14, rax
    r14 = t307;

    // 0x180d6e56c: mov rdi, r8
    rdi = v9547;

    // 0x180d6e56f: xor rdi, rsi
    rdi = v9606;

    // 0x180d6e576: mov rcx, rdi
    rcx = v9617;

    // 0x180d6e57d: mov rax, rdi
    rax = v9617;

    // 0x180d6e59b: mov rdi, r8
    rdi = v9547;

    // 0x180d6e59e: mov r15, r8
    r15 = v9547;

    // 0x180d6e5a1: xor rdi, rsi
    rdi = v9664;

    // 0x180d6e5a8: mov rcx, rdi
    rcx = v9677;

    // 0x180d6e5af: mov r8, rdi
    r8 = v9677;

    // 0x180d6e5dd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6013;

    // 0x180d6e5e1: mov rdi, r9
    rdi = v9491;

    // 0x180d6e5e4: and esi, edi
    rsi = t308;

    // 0x180d6e5ea: imul r14, rsi
    r14 = t309;

    // 0x180d6e601: mov rdi, r15
    rdi = v9668;

    // 0x180d6e608: xor rdi, rsi
    rdi = v9785;

    // 0x180d6e60f: mov rcx, rdi
    rcx = v9807;

    // 0x180d6e616: mov r8, rdi
    r8 = v9807;

    // 0x180d6e645: mov r12, rsi
    r12 = v9870;

    // 0x180d6e652: mov rsi, r15
    rsi = v9668;

    // 0x180d6e655: xor rsi, rdx
    rsi = v9879;

    // 0x180d6e65c: mov rcx, rsi
    rcx = v9890;

    // 0x180d6e663: mov rdi, rsi
    rdi = v9890;

    // 0x180d6e67b: mov rax, rdi
    rax = v9930;

    // 0x180d6e67e: sub rax, r11
    rax = t310;

    // 0x180d6e681: sub rax, rbx
    rax = t311;

    // 0x180d6e684: sub rax, r14
    rax = t312;

    // 0x180d6e691: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6321;

    // 0x180d6e695: mov r8, rdi
    r8 = v9976;

    // 0x180d6e698: xor r8, rdx
    r8 = t313;

    // 0x180d6e69b: imul r8, rdx
    r8 = t314;

    // 0x180d6e69f: mov rcx, r8
    rcx = v9987;

    // 0x180d6e6a2: shr rcx, 0x3c
    rcx = t315;

    // 0x180d6e6a6: mov rsi, r8
    rsi = v9987;

    // 0x180d6e6a9: shr rsi, 0x20
    rsi = t316;

    // 0x180d6e6ad: shr rsi, cl
    rsi = t317;

    // 0x180d6e6ba: add r10, rax
    r10 = t318;

    // 0x180d6e6bd: xor rsi, r8
    rsi = t319;

    // 0x180d6e6c0: imul rsi, rdx
    rsi = t320;

    // 0x180d6e6ce: mov r8, rdi
    r8 = v9976;

    // 0x180d6e6d1: mov r9, rdi
    r9 = v9976;

    // 0x180d6e6d4: xor r8, rax
    r8 = t321;

    // 0x180d6e6d7: imul r8, rax
    r8 = t322;

    // 0x180d6e6db: mov rcx, r8
    rcx = v10050;

    // 0x180d6e6de: shr rcx, 0x3c
    rcx = t323;

    // 0x180d6e6e2: mov rdx, r8
    rdx = v10050;

    // 0x180d6e6e5: shr rdx, 0x20
    rdx = t324;

    // 0x180d6e6e9: shr rdx, cl
    rdx = t325;

    // 0x180d6e6ec: xor rdx, r8
    rdx = t326;

    // 0x180d6e6ef: imul rdx, rax
    rdx = t327;

    // 0x180d6e6f3: xor rsi, rdx
    rsi = t328;

    // 0x180d6e700: xor rdi, rsi
    rdi = t329;

    // 0x180d6e70d: mov r13, r9
    r13 = v10041;

    // 0x180d6e710: xor r13, r8
    r13 = t330;

    // 0x180d6e713: imul r13, r8
    r13 = t331;

    // 0x180d6e717: mov rcx, r13
    rcx = v10117;

    // 0x180d6e71a: shr rcx, 0x3c
    rcx = t332;

    // 0x180d6e71e: mov rsi, r13
    rsi = v10117;

    // 0x180d6e721: shr rsi, 0x20
    rsi = t333;

    // 0x180d6e725: shr rsi, cl
    rsi = t334;

    // 0x180d6e728: xor rsi, r13
    rsi = t335;

    // 0x180d6e72b: imul rsi, r8
    rsi = t336;

    // 0x180d6e72f: xor rsi, rdx
    rsi = t337;

    // 0x180d6e73c: mov rax, r9
    rax = v10041;

    // 0x180d6e73f: mov r15, r9
    r15 = v10041;

    // 0x180d6e742: xor rax, r8
    rax = t338;

    // 0x180d6e745: imul rax, r8
    rax = t339;

    // 0x180d6e749: mov rcx, rax
    rcx = v10177;

    // 0x180d6e74c: shr rcx, 0x3c
    rcx = t340;

    // 0x180d6e750: mov r13, rax
    r13 = v10177;

    // 0x180d6e753: shr r13, 0x20
    r13 = t341;

    // 0x180d6e757: shr r13, cl
    r13 = t342;

    // 0x180d6e764: xor rcx, rsi
    rcx = t343;

    // 0x180d6e767: or rcx, rdi
    rcx = t344;

    // 0x180d6e76a: xor r13, rax
    r13 = t345;

    // 0x180d6e76d: imul r13, r8
    r13 = t346;

    // 0x180d6e771: xor r13, rdx
    r13 = t347;

    // 0x180d6e77e: xor rdi, r13
    rdi = t348;

    // 0x180d6e781: mov r13, r12
    r13 = v9877;

    // 0x180d6e78c: mov r12, qword ptr [rbp - 0x20]
    r12 = v6054;

    // 0x180d6e797: lea rax, [rbx + r14]
    rax = t349;

    // 0x180d6e79b: add rax, r11
    rax = t350;

    // 0x180d6e79e: add rax, r10
    rax = v10279;

    // 0x180d6e7ab: sub rsi, rax
    rsi = t351;

    // 0x180d6e7bd: or rdi, rcx
    rdi = t352;

    // 0x180d6e7c0: sete r8b
    r8 = t353;

    // 0x180d6e7c4: mov rdi, r8
    rdi = v10336;

    // 0x180d6e7d1: mov r8, r15
    r8 = v10168;

    // 0x180d6e7d4: xor r8, r9
    r8 = t354;

    // 0x180d6e7d7: imul r8, r9
    r8 = t355;

    // 0x180d6e7db: mov rcx, r8
    rcx = v10351;

    // 0x180d6e7de: shr rcx, 0x3c
    rcx = t356;

    // 0x180d6e7e2: mov r15, r8
    r15 = v10351;

    // 0x180d6e7e5: shr r15, 0x20
    r15 = t357;

    // 0x180d6e7e9: shr r15, cl
    r15 = t358;

    // 0x180d6e7ef: xor r15, r8
    r15 = t359;

    // 0x180d6e7f2: imul r15, r9
    r15 = t360;

    // 0x180d6e7f6: xor r15, rdx
    r15 = t361;

    // 0x180d6e7f9: mov rcx, r15
    rcx = v10398;

    // 0x180d6e7fc: sub rcx, r11
    rcx = t362;

    // 0x180d6e7ff: sub rcx, rbx
    rcx = t363;

    // 0x180d6e802: sub rcx, r14
    rcx = t364;

    // 0x180d6e805: sub rcx, r10
    rcx = v10423;

    // 0x180d6e808: sub rcx, rsi
    rcx = v10431;

    // 0x180d6e815: add rdx, rcx
    rdx = t365;

    // 0x180d6e818: add rax, qword ptr [rbp - 0xb8]
    rax = t366;

    // 0x180d6e81f: add rax, rsi
    rax = v10457;

    // 0x180d6e82c: add rcx, rax
    rcx = t367;

    // 0x180d6e833: mov r8, rdi
    r8 = v10380;

    // 0x180d6e83a: add rcx, rdx
    rcx = v10475;

    // 0x180d6e849: mov rax, rcx
    rax = v10519;

    // 0x180d6e84c: or rax, rdx
    rax = v10521;

    // 0x180d6e852: add rax, rcx
    rax = v10532;

    // 0x180d6e85b: add rcx, rdx
    rcx = v10521;

    // 0x180d6e877: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8985;

    // 0x180d6e87b: mov r9, qword ptr [rbp - 0xd8]
    r9 = v9055;

    // 0x180d6e897: or rax, rsi
    rax = v10614;

    // 0x180d6e89a: mov esi, dword ptr [rbp - 0x90]
    rsi = t368;

    // 0x180d6e8a0: mov rcx, rsi
    rcx = v10638;

    // 0x180d6e8a3: or rcx, rdx
    rcx = t369;

    // 0x180d6e8a6: neg rcx
    rcx = t370;

    // 0x180d6e8a9: add rcx, rsi
    rcx = t371;

    // 0x180d6e8ac: add rcx, 0x1ff
    rcx = t372;

    // 0x180d6e8b3: add rsi, rdx
    rsi = t373;

    // 0x180d6e8bb: setb dil
    rdi = t374;

    // 0x180d6e8c2: sbb edi, 0
    rdi = t375;

    // 0x180d6e8c5: shl rdi, 0x29
    rdi = t376;

    // 0x180d6e8c9: and rcx, r11
    rcx = t377;

    // 0x180d6e8cc: or rcx, rdi
    rcx = t378;

    // 0x180d6e8cf: sub rcx, rax
    rcx = v10729;

    // 0x180d6e8d2: mov r12, qword ptr [rbp - 0xd0]
    r12 = v8842;

    // 0x180d6e8d9: imul rcx, r12
    rcx = t379;

    // 0x180d6e8dd: add rcx, rax
    rcx = v10746;

    // 0x180d6e8e0: mov rax, qword ptr [rbp - 0x80]
    rax = v6375;

    // 0x180d6e8e4: sub rax, rcx
    rax = t380;

    // 0x180d6e8e7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9747;

    // 0x180d6e8eb: or rdx, qword ptr [rbp - 0x18]
    rdx = t381;

    // 0x180d6e8f3: imul rax, rdx
    rax = t382;

    // 0x180d6e8f7: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6269;

    // 0x180d6e8fe: sub rdx, rcx
    rdx = t383;

    // 0x180d6e901: sub rdx, rax
    rdx = t384;

    // 0x180d6e904: add rax, rcx
    rax = t385;

    // 0x180d6e907: mov rsi, r13
    rsi = v10249;

    // 0x180d6e90a: mov r13, qword ptr [rbp - 0x38]
    r13 = v10305;

    // 0x180d6e90e: or rsi, r13
    rsi = v10820;

    // 0x180d6e918: or rsi, r8
    rsi = v10487;

    // 0x180d6e91f: add rax, rdx
    rax = v10810;

    // 0x180d6e922: mov r14, qword ptr [rbp - 0x28]
    r14 = v6321;

    // 0x180d6e926: mov rdx, r14
    rdx = v10859;

    // 0x180d6e929: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5187;

    // 0x180d6e930: and rdx, r10
    rdx = t386;

    // 0x180d6e933: add rdx, rdx
    rdx = t387;

    // 0x180d6e936: lea rcx, [r14 + r10]
    rcx = t388;

    // 0x180d6e93a: mov rdi, rcx
    rdi = v10880;

    // 0x180d6e93d: sub rcx, rdx
    rcx = t389;

    // 0x180d6e940: mov r8, r14
    r8 = v10859;

    // 0x180d6e943: shr r8, 0x28
    r8 = t390;

    // 0x180d6e947: mov r9, r10
    r9 = v10863;

    // 0x180d6e94a: mov rdx, r10
    rdx = v10863;

    // 0x180d6e94d: shr r10, 0x28
    r10 = t391;

    // 0x180d6e951: and r8d, r10d
    r8 = t392;

    // 0x180d6e954: and r9, r11
    r9 = t393;

    // 0x180d6e957: and rdi, r11
    rdi = t394;

    // 0x180d6e95a: shr r14, 0x29
    r14 = t395;

    // 0x180d6e95e: shr rdx, 0x29
    rdx = t396;

    // 0x180d6e965: adc edx, r14d
    rdx = t397;

    // 0x180d6e968: and rcx, r11
    rcx = t398;

    // 0x180d6e96e: sbb edx, r8d
    rdx = t399;

    // 0x180d6e971: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5134;

    // 0x180d6e978: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10500;

    // 0x180d6e983: shl rdx, 0x29
    rdx = t400;

    // 0x180d6e987: or rdx, rcx
    rdx = t401;

    // 0x180d6e98a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9668;

    // 0x180d6e98e: mov rcx, rbx
    rcx = v11029;

    // 0x180d6e991: sub rcx, rdx
    rcx = t402;

    // 0x180d6e994: mov r14, qword ptr [rbp - 0x80]
    r14 = v10770;

    // 0x180d6e998: imul rcx, r14
    rcx = t403;

    // 0x180d6e99c: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6295;

    // 0x180d6e9a3: sub rdi, rdx
    rdi = t404;

    // 0x180d6e9a6: add rdx, rcx
    rdx = t405;

    // 0x180d6e9a9: sub rdi, rcx
    rdi = t406;

    // 0x180d6e9b0: add rdi, rdx
    rdi = v11057;

    // 0x180d6e9b3: mov rax, qword ptr [rbp - 0x100]
    rax = v8385;

    // 0x180d6e9ba: add rax, 0x27
    rax = t407;

    // 0x180d6e9be: and rax, r11
    rax = t408;

    // 0x180d6e9c5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8470;

    // 0x180d6e9cc: adc ecx, dword ptr [rbp - 0xf0]
    rcx = t409;

    // 0x180d6e9d6: shl rcx, 0x29
    rcx = t410;

    // 0x180d6e9da: or rcx, rax
    rcx = t411;

    // 0x180d6e9dd: mov rax, qword ptr [rbp - 0xf8]
    rax = v8490;

    // 0x180d6e9e4: shl rax, 0x29
    rax = t412;

    // 0x180d6e9e8: add rax, qword ptr [rbp - 0x70]
    rax = t413;

    // 0x180d6e9ec: sub rax, rcx
    rax = t414;

    // 0x180d6e9ef: imul rax, r12
    rax = t415;

    // 0x180d6e9f3: add rax, rcx
    rax = t416;

    // 0x180d6e9f6: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6664;

    // 0x180d6e9fd: sub r8, rax
    r8 = t417;

    // 0x180d6ea00: imul r8, r14
    r8 = t418;

    // 0x180d6ea0e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6308;

    // 0x180d6ea15: imul rcx, rdx
    rcx = t419;

    // 0x180d6ea23: imul r9, rdx
    r9 = t420;

    // 0x180d6ea27: sub rdx, rax
    rdx = t421;

    // 0x180d6ea2a: sub rdx, r8
    rdx = t422;

    // 0x180d6ea2d: sub rcx, rax
    rcx = t423;

    // 0x180d6ea30: sub rcx, r8
    rcx = t424;

    // 0x180d6ea33: sub r9, rax
    r9 = t425;

    // 0x180d6ea36: sub r9, r8
    r9 = t426;

    // 0x180d6ea39: add r8, rax
    r8 = t427;

    // 0x180d6ea41: sub rcx, rdx
    rcx = v11235;

    // 0x180d6ea44: sub r9, rdx
    r9 = v11251;

    // 0x180d6ea47: add r8, rdx
    r8 = v11259;

    // 0x180d6ea4e: sub r9, rcx
    r9 = v11279;

    // 0x180d6ea51: add r8, rcx
    r8 = v11287;

    // 0x180d6ea5e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5215;

    // 0x180d6ea65: mov r11, qword ptr [rbp - 0x58]
    r11 = v10380;

    // 0x180d6ea73: mov rax, rbx
    rax = v11029;

    // 0x180d6ea79: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6349;

    // 0x180d6ea80: mov rdi, rbx
    rdi = v11356;

    // 0x180d6ea83: shr rdi, cl
    rdi = t428;

    // 0x180d6ea86: add r8, r9
    r8 = v11307;

    // 0x180d6ea89: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5134;

    // 0x180d6ea97: sub rdi, rax
    rdi = v11360;

    // 0x180d6ea9a: imul rdi, r12
    rdi = t429;

    // 0x180d6ea9e: add rdi, rax
    rdi = v11396;

    // 0x180d6eaa1: mov r8, qword ptr [rbp - 0x28]
    r8 = v6321;

    // 0x180d6eaa5: sub r8, rdi
    r8 = t430;

    // 0x180d6eaa8: imul r8, r14
    r8 = t431;

    // 0x180d6eaac: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6336;

    // 0x180d6eab3: sub rcx, rdi
    rcx = t432;

    // 0x180d6eab6: sub rcx, r8
    rcx = t433;

    // 0x180d6eabd: add rcx, rdi
    rcx = v11400;

    // 0x180d6eac0: add rcx, r8
    rcx = t434;

    // 0x180d6eaca: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6256;

    // 0x180d6ead1: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8256;

    // 0x180d6ead8: sub r8d, ecx
    r8 = t435;

    // 0x180d6eae2: imul eax, r8d
    rax = t435;

    // 0x180d6eae6: add eax, ecx
    rax = t436;

    // 0x180d6eae8: mov r8, rcx
    r8 = v11471;

    // 0x180d6eaeb: sub rax, rdi
    rax = t437;

    // 0x180d6eaee: mov r9, qword ptr [rbp - 0x18]
    r9 = v9512;

    // 0x180d6eaf2: imul rax, r9
    rax = v11501;

    // 0x180d6eaf6: mov rcx, rbx
    rcx = v11356;

    // 0x180d6eaf9: sub rcx, rdi
    rcx = t438;

    // 0x180d6eafc: add rdi, rax
    rdi = t439;

    // 0x180d6eaff: sub rcx, rax
    rcx = t440;

    // 0x180d6eb02: mov r12, qword ptr [rbp - 0x30]
    r12 = v9747;

    // 0x180d6eb06: or rsi, r12
    rsi = v11541;

    // 0x180d6eb09: imul rcx, rsi
    rcx = t441;

    // 0x180d6eb0d: add rcx, rdi
    rcx = t442;

    // 0x180d6eb17: mov rax, qword ptr [rbp - 0x78]
    rax = v7507;

    // 0x180d6eb1b: sub eax, r8d
    rax = t443;

    // 0x180d6eb22: imul ecx, eax
    rcx = t443;

    // 0x180d6eb25: add ecx, r8d
    rcx = t444;

    // 0x180d6eb32: mov r10, qword ptr [rbp - 0x68]
    r10 = v9408;

    // 0x180d6eb36: imul rdi, r10
    rdi = t445;

    // 0x180d6eb44: add rax, rdi
    rax = t446;

    // 0x180d6eb47: mov rsi, r9
    rsi = v11509;

    // 0x180d6eb4a: imul rax, r9
    rax = v11609;

    // 0x180d6eb4e: mov r14, qword ptr [rbp - 0x158]
    r14 = v5202;

    // 0x180d6eb55: imul rsi, r14
    rsi = v11623;

    // 0x180d6eb63: imul r8, rsi
    r8 = t447;

    // 0x180d6eb67: mov r9, r8
    r9 = v11631;

    // 0x180d6eb6a: sub r9, r14
    r9 = t448;

    // 0x180d6eb6d: add rcx, r9
    rcx = t449;

    // 0x180d6eb7a: imul rsi, rbx
    rsi = t450;

    // 0x180d6eb7e: imul rcx, r12
    rcx = t451;

    // 0x180d6eb82: imul rbx, r14
    rbx = t452;

    // 0x180d6eb86: sub r8, rcx
    r8 = t453;

    // 0x180d6eb89: add rbx, r8
    rbx = t454;

    // 0x180d6eb9b: imul r9, r14
    r9 = t455;

    // 0x180d6eb9f: add r9, r8
    r9 = t456;

    // 0x180d6eba2: sub r9, rbx
    r9 = v11693;

    // 0x180d6eba5: mov r12, rbx
    r12 = v11683;

    // 0x180d6ebb2: add rbx, r9
    rbx = t457;

    // 0x180d6ebb5: add rsi, r14
    rsi = t458;

    // 0x180d6ebc2: imul r9, r14
    r9 = t459;

    // 0x180d6ebc6: add r9, r8
    r9 = t460;

    // 0x180d6ebc9: add rcx, rsi
    rcx = t461;

    // 0x180d6ebcc: sub r9, r12
    r9 = v11735;

    // 0x180d6ebcf: add rcx, r12
    rcx = v11743;

    // 0x180d6ebd2: mov r14, qword ptr [rbp - 0x38]
    r14 = v10305;

    // 0x180d6ebda: sub r9, rbx
    r9 = v11751;

    // 0x180d6ebdd: add rcx, rbx
    rcx = v11759;

    // 0x180d6ebe4: add rcx, r9
    rcx = v11781;

    // 0x180d6ebee: mov r8, qword ptr [rbp - 0x140]
    r8 = v5984;

    // 0x180d6ebf5: or r8, qword ptr [rbp - 0x130]
    r8 = v11812;

    // 0x180d6ebfc: or r8, qword ptr [rbp - 0x148]
    r8 = t462;

    // 0x180d6ec03: or r8, qword ptr [rbp - 0x150]
    r8 = t463;

    // 0x180d6ec0a: or r8, qword ptr [rbp - 0x88]
    r8 = v11828;

    // 0x180d6ec1e: mov r9, qword ptr [rbp - 0x128]
    r9 = v6362;

    // 0x180d6ec25: lea rsi, [rcx + r9]
    rsi = v11844;

    // 0x180d6ec29: imul r8, rsi
    r8 = t464;

    // 0x180d6ec3b: add rsi, rcx
    rsi = v11844;

    // 0x180d6ec3e: sub rsi, r8
    rsi = t465;

    // 0x180d6ec41: add r8, rdx
    r8 = t466;

    // 0x180d6ec4e: add rcx, r8
    rcx = t467;

    // 0x180d6ec55: add rcx, rsi
    rcx = v11892;

    // 0x180d6ec69: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9930;

    // 0x180d6ec74: sub r15, rsi
    r15 = t468;

    // 0x180d6ec77: sub r15, rcx
    r15 = v11939;

    // 0x180d6ec84: add rdx, r15
    rdx = t469;

    // 0x180d6ec8e: add rsi, rcx
    rsi = v11965;

    // 0x180d6eca2: add rcx, rdx
    rcx = v11983;

    // 0x180d6ecb6: imul rcx, r10
    rcx = t470;

    // 0x180d6ecba: add rcx, qword ptr [rbp - 0x138]
    rcx = t471;

    // 0x180d6ecc1: sub rdi, rax
    rdi = t472;

    // 0x180d6ecce: add rdx, rdi
    rdx = t473;

    // 0x180d6ecd1: imul rdx, qword ptr [rbp - 0x30]
    rdx = t474;

    // 0x180d6ecd6: sub rdi, rdx
    rdi = t475;

    // 0x180d6ece3: add rsi, rdi
    rsi = t476;

    // 0x180d6eceb: sub rdi, rsi
    rdi = v12050;

    // 0x180d6ecf8: add r8, rdi
    r8 = t477;

    // 0x180d6ecff: sub rdi, r8
    rdi = v12072;

    // 0x180d6ed0c: add r9, rdi
    r9 = t478;

    // 0x180d6ed13: add rax, rcx
    rax = t479;

    // 0x180d6ed16: add rax, rdx
    rax = t480;

    // 0x180d6ed19: add rax, rsi
    rax = v12124;

    // 0x180d6ed1c: add rax, r8
    rax = v12132;

    // 0x180d6ed1f: add rax, r9
    rax = v12140;

    // 0x180d6ed22: add rax, qword ptr [rbp - 0x20]
    rax = t481;

    // 0x180d6ed30: add rcx, rax
    rcx = t482;

    // 0x180d6ed33: mov r12, r13
    r12 = v11375;

    // 0x180d6ed3d: pop rbp
    rbp = v5160;

    // 0x1803da687: mov rsp, r12
    rsp = v12174;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10851;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11077;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11367;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11452;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11554;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11793;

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
    rax = v11904;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v12208;

    // 0x180019c53: mov rbp, rdx
    rbp = v12218;

    // 0x180019c56: mov rsi, rcx
    rsi = v12216;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v10601;

    // 0x180019c6b: mov rdi, r9
    rdi = v12230;

    // 0x180019c6e: imul rdi, rdx
    rdi = t483;

    // 0x180019c72: mov r8, rdi
    r8 = v12396;

    // 0x180019c75: shr r8, 0x20
    r8 = t484;

    // 0x180019c79: mov rcx, rdi
    rcx = v12396;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t485;

    // 0x180019c80: shr r8, cl
    r8 = t486;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v12435;

    // 0x180019c97: sub rcx, r12
    rcx = v12437;

    // 0x180019ca3: xor rdi, r8
    rdi = t487;

    // 0x180019ca6: imul rdi, rdx
    rdi = t488;

    // 0x180019caa: xor rdi, r9
    rdi = t489;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v12433;

    // 0x180019cb8: sub rcx, r13
    rcx = v12487;

    // 0x180019cc4: sub rax, r13
    rax = v12435;

    // 0x180019cd1: imul rcx, rdi
    rcx = t490;

    // 0x180019cdf: xor r15, rcx
    r15 = t491;

    // 0x180019ce7: mov rbp, rax
    rbp = v12510;

    // 0x180019cea: mov ecx, r15d
    rcx = t492;

    // 0x180019cfa: imul rcx, rdi
    rcx = t493;

    // 0x180019d08: xor rdx, rcx
    rdx = t494;

    // 0x180019d0b: mov rcx, rdx
    rcx = v12564;

    // 0x180019d0e: xor rcx, rbp
    rcx = v12571;

    // 0x180019d11: add rbp, rax
    rbp = v12510;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v12508;

    // 0x180019d23: cmova rbp, rdx
    rbp = t495;

    // 0x180019d31: imul rax, rdi
    rax = t496;

    // 0x180019d44: xor rcx, r9
    rcx = t497;

    // 0x180019d47: xor rcx, rax
    rcx = t498;

    // 0x180019d54: imul rax, rdi
    rax = t499;

    // 0x180019d5f: sub r8, rax
    r8 = t500;

    // 0x180019d62: mov rdx, rbp
    rdx = v12617;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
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
    *(uint8_t*)0x7fff001fee7f = t508;
    *(uint8_t*)0x7fff001fee7e = t509;
    *(uint8_t*)0x7fff001fee7d = t510;
    *(uint8_t*)0x7fff001fee7c = t511;
    *(uint8_t*)0x7fff001fee7b = t512;
    *(uint8_t*)0x7fff001fee7a = t513;
    *(uint8_t*)0x7fff001fee79 = t514;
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
    *(uint8_t*)0x7fff001fee27 = t515;
    *(uint8_t*)0x7fff001fee26 = t516;
    *(uint8_t*)0x7fff001fee25 = t517;
    *(uint8_t*)0x7fff001fee24 = t518;
    *(uint8_t*)0x7fff001fee23 = t519;
    *(uint8_t*)0x7fff001fee22 = t520;
    *(uint8_t*)0x7fff001fee21 = t521;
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
    *(uint8_t*)0x7fff001feebf = t522;
    *(uint8_t*)0x7fff001feebe = t523;
    *(uint8_t*)0x7fff001feebd = t524;
    *(uint8_t*)0x7fff001feebc = t525;
    *(uint8_t*)0x7fff001feebb = t526;
    *(uint8_t*)0x7fff001feeba = t527;
    *(uint8_t*)0x7fff001feeb9 = t528;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t529;
    *(uint8_t*)0x7fff001feec6 = t530;
    *(uint8_t*)0x7fff001feec5 = t531;
    *(uint8_t*)0x7fff001feec4 = t532;
    *(uint8_t*)0x7fff001feec3 = t533;
    *(uint8_t*)0x7fff001feec2 = t534;
    *(uint8_t*)0x7fff001feec1 = t535;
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
    *(uint8_t*)0x7fff001feee7 = t536;
    *(uint8_t*)0x7fff001feee6 = t537;
    *(uint8_t*)0x7fff001feee5 = t538;
    *(uint8_t*)0x7fff001feee4 = t539;
    *(uint8_t*)0x7fff001feee3 = t540;
    *(uint8_t*)0x7fff001feee2 = t541;
    *(uint8_t*)0x7fff001feee1 = t542;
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
    *(uint8_t*)0x7fff001feeff = t543;
    *(uint8_t*)0x7fff001feefe = t544;
    *(uint8_t*)0x7fff001feefd = t545;
    *(uint8_t*)0x7fff001feefc = t546;
    *(uint8_t*)0x7fff001feefb = t547;
    *(uint8_t*)0x7fff001feefa = t548;
    *(uint8_t*)0x7fff001feef9 = t549;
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
    *(uint8_t*)0x7fff001fef0f = t550;
    *(uint8_t*)0x7fff001fef0e = t551;
    *(uint8_t*)0x7fff001fef0d = t552;
    *(uint8_t*)0x7fff001fef0c = t553;
    *(uint8_t*)0x7fff001fef0b = t554;
    *(uint8_t*)0x7fff001fef0a = t555;
    *(uint8_t*)0x7fff001fef09 = t556;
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
    *(uint8_t*)0x7fff001fef37 = t557;
    *(uint8_t*)0x7fff001fef36 = t558;
    *(uint8_t*)0x7fff001fef35 = t559;
    *(uint8_t*)0x7fff001fef34 = t560;
    *(uint8_t*)0x7fff001fef33 = t561;
    *(uint8_t*)0x7fff001fef32 = t562;
    *(uint8_t*)0x7fff001fef31 = t563;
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
    *(uint8_t*)0x7fff001fef67 = t564;
    *(uint8_t*)0x7fff001fef66 = t565;
    *(uint8_t*)0x7fff001fef65 = t566;
    *(uint8_t*)0x7fff001fef64 = t567;
    *(uint8_t*)0x7fff001fef63 = t568;
    *(uint8_t*)0x7fff001fef62 = t569;
    *(uint8_t*)0x7fff001fef61 = t570;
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
    *(uint8_t*)0x7fff001fef7f = t571;
    *(uint8_t*)0x7fff001fef7e = t572;
    *(uint8_t*)0x7fff001fef7d = t573;
    *(uint8_t*)0x7fff001fef7c = t574;
    *(uint8_t*)0x7fff001fef7b = t575;
    *(uint8_t*)0x7fff001fef7a = t576;
    *(uint8_t*)0x7fff001fef79 = t577;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t578;
    *(uint8_t*)0x7fff001fefbe = t579;
    *(uint8_t*)0x7fff001fefbd = t580;
    *(uint8_t*)0x7fff001fefbc = t581;
    *(uint8_t*)0x7fff001fefbb = t582;
    *(uint8_t*)0x7fff001fefba = t583;
    *(uint8_t*)0x7fff001fefb9 = t584;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180400c42: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180aaa11b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180aaa12c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813988a8: push rbp
    *(uint8_t*)0x7fff001fee37 = t578;
    *(uint8_t*)0x7fff001fee36 = t579;
    *(uint8_t*)0x7fff001fee35 = t580;
    *(uint8_t*)0x7fff001fee34 = t581;
    *(uint8_t*)0x7fff001fee33 = t582;
    *(uint8_t*)0x7fff001fee32 = t583;
    *(uint8_t*)0x7fff001fee31 = t584;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813989e3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4a323a0d04c8a0e5;

    // 0x1813989f0: mov qword ptr [rsp + 0x48], rax
    *(uint64_t*)0x7fff001fee28 = v3137;

    // 0x181398a05: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4114e0553cfd5356;

    // 0x181398a14: mov qword ptr [rsp + 0x10], r10
    *(uint64_t*)0x7fff001fedf0 = v3187;

    // 0x181398b11: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x16856ea11629cdea;

    // 0x181398b39: mov qword ptr [rsp + 8], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x181398b4a: mov qword ptr [rsp], rdi
    *(uint64_t*)0x7fff001fede0 = v3547;

    // 0x181398b7c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe994ab18002be59c;

    // 0x181398c1d: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3804;

    // 0x181398c8e: cmp r13, rax
    *(bytes<0>*)<sym> = t585;

    // 0x181398ca1: mov qword ptr [rsp + 0x38], rcx
    *(uint64_t*)0x7fff001fee18 = v3950;

    // 0x181398cfd: mov qword ptr [rsp + 0x28], rbp
    *(uint64_t*)0x7fff001fee08 = v3629;

    // 0x181398d02: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xccd0684ddf2ab786;

    // 0x181398dbd: mov qword ptr [rsp + 0x30], rsi
    *(uint64_t*)0x7fff001fee10 = v4293;

    // 0x181398e0f: cmp rbp, rcx
    *(bytes<0>*)<sym> = t586;

    // 0x181398e84: mov qword ptr [rsp + 0x18], rax
    *(uint64_t*)0x7fff001fedf8 = v4512;

    // 0x181398ead: mov qword ptr [rsp + 0x20], rcx
    *(uint64_t*)0x7fff001fee00 = v4583;

    // 0x181398ef8: mov qword ptr [rdx], r15
    *(uint64_t*)0x7fff001fee40 = v4644;

    // 0x181398efb: mov qword ptr [rdx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t587;
    *(uint8_t*)0x7fff001feec6 = t588;
    *(uint8_t*)0x7fff001feec5 = t589;
    *(uint8_t*)0x7fff001feec4 = t590;
    *(uint8_t*)0x7fff001feec3 = t591;
    *(uint8_t*)0x7fff001feec2 = t592;
    *(uint8_t*)0x7fff001feec1 = t593;
    *(uint64_t*)0x7fff001feec0 = v4664;

    // 0x181398f7b: mov qword ptr [rsp], rax
    *(uint64_t*)0x7fff001fede0 = v4791;

    // 0x181398ff4: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t594;
    *(uint8_t*)0x7fff001fef66 = t595;
    *(uint8_t*)0x7fff001fef65 = t596;
    *(uint8_t*)0x7fff001fef64 = t597;
    *(uint8_t*)0x7fff001fef63 = t598;
    *(uint8_t*)0x7fff001fef62 = t599;
    *(uint8_t*)0x7fff001fef61 = t600;
    *(uint64_t*)0x7fff001fef60 = v4938;

    // 0x181399046: mov qword ptr [r8 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5029;

    // 0x180d6d84d: push rbp
    *(uint8_t*)0x7fff001fee37 = t601;
    *(uint8_t*)0x7fff001fee36 = t602;
    *(uint8_t*)0x7fff001fee35 = t603;
    *(uint8_t*)0x7fff001fee34 = t604;
    *(uint8_t*)0x7fff001fee33 = t605;
    *(uint8_t*)0x7fff001fee32 = t606;
    *(uint8_t*)0x7fff001fee31 = t607;
    *(uint64_t*)0x7fff001fee30 = v5160;

    // 0x180d6d860: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t608;
    *(uint8_t*)0x7fff001fed86 = t609;
    *(uint8_t*)0x7fff001fed85 = t610;
    *(uint8_t*)0x7fff001fed84 = t611;
    *(uint8_t*)0x7fff001fed83 = t612;
    *(uint8_t*)0x7fff001fed82 = t613;
    *(uint8_t*)0x7fff001fed81 = t614;
    *(uint64_t*)0x7fff001fed80 = v5187;

    // 0x180d6d877: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t615;
    *(uint8_t*)0x7fff001fecde = t616;
    *(uint8_t*)0x7fff001fecdd = t617;
    *(uint8_t*)0x7fff001fecdc = t618;
    *(uint8_t*)0x7fff001fecdb = t619;
    *(uint8_t*)0x7fff001fecda = t620;
    *(uint8_t*)0x7fff001fecd9 = t621;
    *(uint64_t*)0x7fff001fecd8 = v5202;

    // 0x180d6d886: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x76;
    *(uint8_t*)0x7fff001fedee = 0x56;
    *(uint8_t*)0x7fff001feded = 0xde;
    *(uint8_t*)0x7fff001fedec = 0xe2;
    *(uint8_t*)0x7fff001fedeb = 0xd3;
    *(uint8_t*)0x7fff001fedea = 0x5e;
    *(uint8_t*)0x7fff001fede9 = 0xd0;
    *(uint64_t*)0x7fff001fede8 = v5215;

    // 0x180d6d8c8: mov r15d, r14d
    *(bytes<0>*)<sym> = t622;

    // 0x180d6d8cb: mov eax, r14d
    *(bytes<0>*)<sym> = t622;

    // 0x180d6d8ce: and eax, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x180d6d8d2: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t624;
    *(uint8_t*)0x7fff001fee0a = t625;
    *(uint8_t*)0x7fff001fee09 = t626;
    *(uint32_t*)0x7fff001fee08 = v5281;

    // 0x180d6d8d5: sub r15d, r8d
    *(bytes<0>*)<sym> = t627;

    // 0x180d6d8dd: and r15d, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x180d6d8e7: mov edx, r10d
    *(bytes<0>*)<sym> = t629;

    // 0x180d6d8ea: and edx, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x180d6d8fe: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffc00;

    // 0x180d6d909: cmp ebx, r15d
    *(bytes<0>*)<sym> = t631;

    // 0x180d6d913: mov eax, r10d
    *(bytes<0>*)<sym> = t629;

    // 0x180d6d916: sub eax, edi
    *(bytes<0>*)<sym> = t632;

    // 0x180d6d918: add eax, esi
    *(bytes<0>*)<sym> = t633;

    // 0x180d6d927: and ebx, edx
    *(bytes<0>*)<sym> = t634;

    // 0x180d6d929: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v5134;

    // 0x180d6d93f: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x180d6d952: cmp r13d, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x180d6d95b: mov edx, esi
    *(bytes<0>*)<sym> = t636;

    // 0x180d6d95d: sub edx, edi
    *(bytes<0>*)<sym> = t637;

    // 0x180d6d961: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t638;

    // 0x180d6d96b: and edi, esi
    *(bytes<0>*)<sym> = t639;

    // 0x180d6d96d: or edi, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x180d6d972: add edi, r12d
    *(bytes<0>*)<sym> = t641;

    // 0x180d6d975: sub edi, eax
    *(bytes<0>*)<sym> = t642;

    // 0x180d6d9f8: cmp rsi, rax
    *(bytes<0>*)<sym> = t643;

    // 0x180d6d9fe: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5762;

    // 0x180d6da08: mov byte ptr [rbp - 0xc], bl
    *(uint8_t*)0x7fff001fee24 = t644;
    *(uint8_t*)0x7fff001fee24 = t644;

    // 0x180d6da18: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t645;
    *(uint8_t*)0x7fff001fedd6 = t646;
    *(uint8_t*)0x7fff001fedd5 = t647;
    *(uint8_t*)0x7fff001fedd4 = t648;
    *(uint8_t*)0x7fff001fedd3 = t649;
    *(uint8_t*)0x7fff001fedd2 = t650;
    *(uint8_t*)0x7fff001fedd1 = t651;
    *(uint64_t*)0x7fff001fedd0 = v5625;

    // 0x180d6da41: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t652;
    *(uint8_t*)0x7fff001fedfe = t653;
    *(uint8_t*)0x7fff001fedfd = t654;
    *(uint8_t*)0x7fff001fedfc = t655;
    *(uint8_t*)0x7fff001fedfb = t656;
    *(uint8_t*)0x7fff001fedfa = t657;
    *(uint8_t*)0x7fff001fedf9 = t658;
    *(uint64_t*)0x7fff001fedf8 = v5736;

    // 0x180d6da51: cmp rdi, rax
    *(bytes<0>*)<sym> = t659;

    // 0x180d6da57: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5880;

    // 0x180d6da92: mov eax, edi
    *(bytes<0>*)<sym> = t660;

    // 0x180d6daa5: cmp r8, rcx
    *(bytes<0>*)<sym> = t661;

    // 0x180d6daac: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5984;

    // 0x180d6dabb: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = t662;

    // 0x180d6dabe: movzx r13d, al
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x180d6dac2: and r13d, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x180d6dac9: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t666;
    *(uint8_t*)0x7fff001fee06 = t667;
    *(uint8_t*)0x7fff001fee05 = t668;
    *(uint8_t*)0x7fff001fee04 = t669;
    *(uint8_t*)0x7fff001fee03 = t670;
    *(uint8_t*)0x7fff001fee02 = t671;
    *(uint8_t*)0x7fff001fee01 = t672;
    *(uint64_t*)0x7fff001fee00 = v6013;

    // 0x180d6dadd: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe9a73754ed1a4758;

    // 0x180d6daf1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb581ad3000fe364;

    // 0x180d6daf8: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v6073;

    // 0x180d6db06: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb581ad3000fe363;

    // 0x180d6db09: lea r8d, [r14 + 0x10]
    *(bytes<0>*)<sym> = t673;

    // 0x180d6db15: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6101;

    // 0x180d6db22: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6116;

    // 0x180d6db29: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6054;

    // 0x180d6db57: and r8d, edx
    *(bytes<0>*)<sym> = t674;

    // 0x180d6db5a: cmp r8d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t675;

    // 0x180d6db5e: adc r10d, 0
    *(bytes<0>*)<sym> = t676;

    // 0x180d6db6c: and esi, edx
    *(bytes<0>*)<sym> = t677;

    // 0x180d6db6e: cmp esi, r9d
    *(bytes<0>*)<sym> = t678;

    // 0x180d6db7f: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x31;
    *(uint8_t*)0x7fff001fed7e = 0xfc;
    *(uint8_t*)0x7fff001fed7d = 0xa2;
    *(uint8_t*)0x7fff001fed7c = 0xac;
    *(uint8_t*)0x7fff001fed7b = 0x1;
    *(uint8_t*)0x7fff001fed7a = 0x28;
    *(uint8_t*)0x7fff001fed79 = 0x82;
    *(uint64_t*)0x7fff001fed78 = v6243;

    // 0x180d6db8a: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t679;
    *(uint8_t*)0x7fff001fed9e = t680;
    *(uint8_t*)0x7fff001fed9d = t681;
    *(uint8_t*)0x7fff001fed9c = t682;
    *(uint8_t*)0x7fff001fed9b = t683;
    *(uint8_t*)0x7fff001fed9a = t684;
    *(uint8_t*)0x7fff001fed99 = t685;
    *(uint64_t*)0x7fff001fed98 = v6256;

    // 0x180d6db95: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t686;
    *(uint8_t*)0x7fff001fedae = t687;
    *(uint8_t*)0x7fff001fedad = t688;
    *(uint8_t*)0x7fff001fedac = t689;
    *(uint8_t*)0x7fff001fedab = t690;
    *(uint8_t*)0x7fff001fedaa = t691;
    *(uint8_t*)0x7fff001feda9 = t692;
    *(uint64_t*)0x7fff001feda8 = v6269;

    // 0x180d6dba0: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v6282;

    // 0x180d6dbab: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t693;
    *(uint8_t*)0x7fff001fed26 = t694;
    *(uint8_t*)0x7fff001fed25 = t695;
    *(uint8_t*)0x7fff001fed24 = t696;
    *(uint8_t*)0x7fff001fed23 = t697;
    *(uint8_t*)0x7fff001fed22 = t698;
    *(uint8_t*)0x7fff001fed21 = t699;
    *(uint64_t*)0x7fff001fed20 = v6295;

    // 0x180d6dbb9: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t700;
    *(uint8_t*)0x7fff001fed1e = t701;
    *(uint8_t*)0x7fff001fed1d = t702;
    *(uint8_t*)0x7fff001fed1c = t703;
    *(uint8_t*)0x7fff001fed1b = t704;
    *(uint8_t*)0x7fff001fed1a = t705;
    *(uint8_t*)0x7fff001fed19 = t706;
    *(uint64_t*)0x7fff001fed18 = v6308;

    // 0x180d6dbc7: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t707;
    *(uint8_t*)0x7fff001fee0e = t708;
    *(uint8_t*)0x7fff001fee0d = t709;
    *(uint8_t*)0x7fff001fee0c = t710;
    *(uint8_t*)0x7fff001fee0b = t711;
    *(uint8_t*)0x7fff001fee0a = t712;
    *(uint8_t*)0x7fff001fee09 = t713;
    *(uint64_t*)0x7fff001fee08 = v6321;

    // 0x180d6dbd9: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t714;
    *(uint8_t*)0x7fff001fed16 = t715;
    *(uint8_t*)0x7fff001fed15 = t716;
    *(uint8_t*)0x7fff001fed14 = t717;
    *(uint8_t*)0x7fff001fed13 = t718;
    *(uint8_t*)0x7fff001fed12 = t719;
    *(uint8_t*)0x7fff001fed11 = t720;
    *(uint64_t*)0x7fff001fed10 = v6336;

    // 0x180d6dbe7: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t721;
    *(uint8_t*)0x7fff001feda6 = t722;
    *(uint8_t*)0x7fff001feda5 = t723;
    *(uint8_t*)0x7fff001feda4 = t724;
    *(uint8_t*)0x7fff001feda3 = t725;
    *(uint8_t*)0x7fff001feda2 = t726;
    *(uint8_t*)0x7fff001feda1 = t727;
    *(uint64_t*)0x7fff001feda0 = v6349;

    // 0x180d6dbf5: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6362;

    // 0x180d6dc03: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t728;
    *(uint8_t*)0x7fff001fedb6 = t729;
    *(uint8_t*)0x7fff001fedb5 = t730;
    *(uint8_t*)0x7fff001fedb4 = t731;
    *(uint8_t*)0x7fff001fedb3 = t732;
    *(uint8_t*)0x7fff001fedb2 = t733;
    *(uint8_t*)0x7fff001fedb1 = t734;
    *(uint64_t*)0x7fff001fedb0 = v6375;

    // 0x180d6dc0b: adc r12d, 0
    *(bytes<0>*)<sym> = t735;

    // 0x180d6dc78: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6503;

    // 0x180d6dc82: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v6334;

    // 0x180d6dcf6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v6664;

    // 0x180d6ddc0: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6902;

    // 0x180d6ddf7: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6de09: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x100;

    // 0x180d6de1a: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6de2d: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6de59: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7197;

    // 0x180d6de65: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc1 = t736;
    *(uint64_t*)0x7fff001fedc0 = v7217;

    // 0x180d6de69: mov eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t662;

    // 0x180d6de72: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = t737;

    // 0x180d6de99: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6deb8: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6dec1: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6e05d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7507;

    // 0x180d6e064: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x100;

    // 0x180d6e076: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6e088: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6e0b6: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint32_t*)0x7fff001fee24 = 0x1;

    // 0x180d6e0c4: add ecx, r14d
    *(bytes<0>*)<sym> = t738;

    // 0x180d6e0fd: cmp rsi, rdx
    *(bytes<0>*)<sym> = t739;

    // 0x180d6e100: mov edx, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x180d6e102: adc edx, -1
    *(bytes<0>*)<sym> = t741;

    // 0x180d6e141: cmp rdi, rsi
    *(bytes<0>*)<sym> = v8260;

    // 0x180d6e144: mov eax, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x180d6e146: adc eax, 0
    *(bytes<0>*)<sym> = t742;

    // 0x180d6e149: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d6e14d: adc eax, -1
    *(bytes<0>*)<sym> = t743;

    // 0x180d6e15e: cmp r10, rsi
    *(bytes<0>*)<sym> = t744;

    // 0x180d6e164: adc r11d, 0
    *(bytes<0>*)<sym> = t745;

    // 0x180d6e168: shr r11d, 0x16
    *(bytes<0>*)<sym> = t746;

    // 0x180d6e16c: and r11d, 1
    *(bytes<0>*)<sym> = t747;

    // 0x180d6e17f: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t748;
    *(uint8_t*)0x7fff001fed36 = t749;
    *(uint8_t*)0x7fff001fed35 = t750;
    *(uint8_t*)0x7fff001fed34 = t751;
    *(uint8_t*)0x7fff001fed33 = t752;
    *(uint8_t*)0x7fff001fed32 = t753;
    *(uint8_t*)0x7fff001fed31 = t754;
    *(uint64_t*)0x7fff001fed30 = v8385;

    // 0x180d6e18c: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t755;
    *(uint8_t*)0x7fff001fedc6 = t756;
    *(uint8_t*)0x7fff001fedc5 = t757;
    *(uint8_t*)0x7fff001fedc4 = t758;
    *(uint8_t*)0x7fff001fedc3 = t759;
    *(uint8_t*)0x7fff001fedc2 = t760;
    *(uint8_t*)0x7fff001fedc1 = t761;
    *(uint64_t*)0x7fff001fedc0 = v8406;

    // 0x180d6e193: cmp r9, r8
    *(bytes<0>*)<sym> = t762;

    // 0x180d6e19a: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8439;

    // 0x180d6e1a1: cmp rsi, 1
    *(bytes<0>*)<sym> = t763;

    // 0x180d6e1a5: adc r14d, -1
    *(bytes<0>*)<sym> = t764;

    // 0x180d6e1a9: sub r14d, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x180d6e1ac: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t766;
    *(uint8_t*)0x7fff001fed4e = t767;
    *(uint8_t*)0x7fff001fed4d = t768;
    *(uint8_t*)0x7fff001fed4c = t769;
    *(uint8_t*)0x7fff001fed4b = t770;
    *(uint8_t*)0x7fff001fed4a = t771;
    *(uint8_t*)0x7fff001fed49 = t772;
    *(uint64_t*)0x7fff001fed48 = v8470;

    // 0x180d6e1b3: lea ecx, [r14 + r10]
    *(bytes<0>*)<sym> = t773;

    // 0x180d6e1b7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t774;
    *(uint8_t*)0x7fff001fed3e = t775;
    *(uint8_t*)0x7fff001fed3d = t776;
    *(uint8_t*)0x7fff001fed3c = t777;
    *(uint8_t*)0x7fff001fed3b = t778;
    *(uint8_t*)0x7fff001fed3a = t779;
    *(uint8_t*)0x7fff001fed39 = t780;
    *(uint64_t*)0x7fff001fed38 = v8490;

    // 0x180d6e1c1: shr r9d, 0x16
    *(bytes<0>*)<sym> = t781;

    // 0x180d6e1c5: and r9d, 1
    *(bytes<0>*)<sym> = t782;

    // 0x180d6e2cb: movzx eax, r9b
    *(bytes<0>*)<sym> = t783;
    *(bytes<0>*)<sym> = t784;

    // 0x180d6e2d9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t785;
    *(uint8_t*)0x7fff001fed66 = t786;
    *(uint8_t*)0x7fff001fed65 = t787;
    *(uint8_t*)0x7fff001fed64 = t788;
    *(uint8_t*)0x7fff001fed63 = t789;
    *(uint8_t*)0x7fff001fed62 = t790;
    *(uint8_t*)0x7fff001fed61 = t791;
    *(uint64_t*)0x7fff001fed60 = v8842;

    // 0x180d6e352: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xfb;
    *(uint8_t*)0x7fff001fede6 = 0xad;
    *(uint8_t*)0x7fff001fede5 = 0x10;
    *(uint8_t*)0x7fff001fede4 = 0xc;
    *(uint8_t*)0x7fff001fede3 = 0x1f;
    *(uint8_t*)0x7fff001fede2 = 0xd;
    *(uint8_t*)0x7fff001fede1 = 0x2a;
    *(uint64_t*)0x7fff001fede0 = v8985;

    // 0x180d6e395: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9055;

    // 0x180d6e40b: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8256;

    // 0x180d6e4b3: mov byte ptr [rcx + rax], bl
    *(uint8_t*)0x7fff001ff0e0 = t792;
    *(uint8_t*)0x7fff001ff0e0 = t792;

    // 0x180d6e4c3: movzx eax, cl
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t794;

    // 0x180d6e4c6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t795;
    *(uint8_t*)0x7fff001fedce = t796;
    *(uint8_t*)0x7fff001fedcd = t797;
    *(uint8_t*)0x7fff001fedcc = t798;
    *(uint8_t*)0x7fff001fedcb = t799;
    *(uint8_t*)0x7fff001fedca = t800;
    *(uint8_t*)0x7fff001fedc9 = t801;
    *(uint64_t*)0x7fff001fedc8 = v9408;

    // 0x180d6e51b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9512;

    // 0x180d6e5e4: and esi, edi
    *(bytes<0>*)<sym> = t802;

    // 0x180d6e5e6: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t803;
    *(uint8_t*)0x7fff001fee06 = t804;
    *(uint8_t*)0x7fff001fee05 = t805;
    *(uint8_t*)0x7fff001fee04 = t806;
    *(uint8_t*)0x7fff001fee03 = t807;
    *(uint8_t*)0x7fff001fee02 = t808;
    *(uint8_t*)0x7fff001fee01 = t809;
    *(uint64_t*)0x7fff001fee00 = v9747;

    // 0x180d6e604: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9668;

    // 0x180d6e634: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x55961c8c3a73518b;

    // 0x180d6e677: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x29;
    *(uint8_t*)0x7fff001fedd6 = 0xa9;
    *(uint8_t*)0x7fff001fedd5 = 0x3;
    *(uint8_t*)0x7fff001fedd4 = 0xe6;
    *(uint8_t*)0x7fff001fedd3 = 0x75;
    *(uint8_t*)0x7fff001fedd2 = 0x77;
    *(uint8_t*)0x7fff001fedd1 = 0xb;
    *(uint64_t*)0x7fff001fedd0 = v9930;

    // 0x180d6e784: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9877;

    // 0x180d6e7b2: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10305;

    // 0x180d6e836: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10380;

    // 0x180d6e83d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t810;
    *(uint8_t*)0x7fff001fee16 = t811;
    *(uint8_t*)0x7fff001fee15 = t812;
    *(uint8_t*)0x7fff001fee14 = t813;
    *(uint8_t*)0x7fff001fee13 = t814;
    *(uint8_t*)0x7fff001fee12 = t815;
    *(uint8_t*)0x7fff001fee11 = t816;
    *(uint64_t*)0x7fff001fee10 = v10500;

    // 0x180d6e860: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d6e867: cmp rcx, rax
    *(bytes<0>*)<sym> = v10556;

    // 0x180d6e882: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v10601;

    // 0x180d6e89a: mov esi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t817;

    // 0x180d6e8b8: cmp rsi, rdx
    *(bytes<0>*)<sym> = t818;

    // 0x180d6e8bf: cmp rsi, rcx
    *(bytes<0>*)<sym> = t819;

    // 0x180d6e8c2: sbb edi, 0
    *(bytes<0>*)<sym> = t820;

    // 0x180d6e8ef: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t821;
    *(uint8_t*)0x7fff001fedb6 = t822;
    *(uint8_t*)0x7fff001fedb5 = t823;
    *(uint8_t*)0x7fff001fedb4 = t824;
    *(uint8_t*)0x7fff001fedb3 = t825;
    *(uint8_t*)0x7fff001fedb2 = t826;
    *(uint8_t*)0x7fff001fedb1 = t827;
    *(uint64_t*)0x7fff001fedb0 = v10770;

    // 0x180d6e911: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10822;

    // 0x180d6e951: and r8d, r10d
    *(bytes<0>*)<sym> = t828;

    // 0x180d6e962: cmp rdi, r9
    *(bytes<0>*)<sym> = t829;

    // 0x180d6e965: adc edx, r14d
    *(bytes<0>*)<sym> = t830;

    // 0x180d6e96b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t831;

    // 0x180d6e96e: sbb edx, r8d
    *(bytes<0>*)<sym> = t832;

    // 0x180d6e97c: mov qword ptr [r10], rdi
    *(uint8_t*)0x7fff001fee47 = t833;
    *(uint8_t*)0x7fff001fee46 = t834;
    *(uint8_t*)0x7fff001fee45 = t835;
    *(uint8_t*)0x7fff001fee44 = t836;
    *(uint8_t*)0x7fff001fee43 = t837;
    *(uint8_t*)0x7fff001fee42 = t838;
    *(uint8_t*)0x7fff001fee41 = t839;
    *(uint64_t*)0x7fff001fee40 = v10991;

    // 0x180d6e97f: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t840;
    *(uint8_t*)0x7fff001fee7e = t841;
    *(uint8_t*)0x7fff001fee7d = t842;
    *(uint8_t*)0x7fff001fee7c = t843;
    *(uint8_t*)0x7fff001fee7b = t844;
    *(uint8_t*)0x7fff001fee7a = t845;
    *(uint8_t*)0x7fff001fee79 = t846;
    *(uint64_t*)0x7fff001fee78 = v10851;

    // 0x180d6e9c1: cmp rax, 0x27
    *(bytes<0>*)<sym> = t847;

    // 0x180d6e9cc: adc ecx, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t848;

    // 0x180d6e9d2: mov qword ptr [r10 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t849;
    *(uint8_t*)0x7fff001feebe = t850;
    *(uint8_t*)0x7fff001feebd = t851;
    *(uint8_t*)0x7fff001feebc = t852;
    *(uint8_t*)0x7fff001feebb = t853;
    *(uint8_t*)0x7fff001feeba = t854;
    *(uint8_t*)0x7fff001feeb9 = t855;
    *(uint64_t*)0x7fff001feeb8 = v11077;

    // 0x180d6ea90: mov qword ptr [r13 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t856;
    *(uint8_t*)0x7fff001feec6 = t857;
    *(uint8_t*)0x7fff001feec5 = t858;
    *(uint8_t*)0x7fff001feec4 = t859;
    *(uint8_t*)0x7fff001feec3 = t860;
    *(uint8_t*)0x7fff001feec2 = t861;
    *(uint8_t*)0x7fff001feec1 = t862;
    *(uint64_t*)0x7fff001feec0 = v11367;

    // 0x180d6eac3: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t863;
    *(uint8_t*)0x7fff001fef0e = t864;
    *(uint8_t*)0x7fff001fef0d = t865;
    *(uint8_t*)0x7fff001fef0c = t866;
    *(uint8_t*)0x7fff001fef0b = t867;
    *(uint8_t*)0x7fff001fef0a = t868;
    *(uint8_t*)0x7fff001fef09 = t869;
    *(uint64_t*)0x7fff001fef08 = v11452;

    // 0x180d6ead8: sub r8d, ecx
    *(bytes<0>*)<sym> = t870;

    // 0x180d6eae6: add eax, ecx
    *(bytes<0>*)<sym> = t871;

    // 0x180d6eb10: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t872;
    *(uint8_t*)0x7fff001fef36 = t873;
    *(uint8_t*)0x7fff001fef35 = t874;
    *(uint8_t*)0x7fff001fef34 = t875;
    *(uint8_t*)0x7fff001fef33 = t876;
    *(uint8_t*)0x7fff001fef32 = t877;
    *(uint8_t*)0x7fff001fef31 = t878;
    *(uint64_t*)0x7fff001fef30 = v11554;

    // 0x180d6eb1b: sub eax, r8d
    *(bytes<0>*)<sym> = t879;

    // 0x180d6eb25: add ecx, r8d
    *(bytes<0>*)<sym> = t880;

    // 0x180d6ebe7: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t881;
    *(uint8_t*)0x7fff001fef66 = t882;
    *(uint8_t*)0x7fff001fef65 = t883;
    *(uint8_t*)0x7fff001fef64 = t884;
    *(uint8_t*)0x7fff001fef63 = t885;
    *(uint8_t*)0x7fff001fef62 = t886;
    *(uint8_t*)0x7fff001fef61 = t887;
    *(uint64_t*)0x7fff001fef60 = v11793;

    // 0x180d6ec58: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t888;
    *(uint8_t*)0x7fff001fefb6 = t889;
    *(uint8_t*)0x7fff001fefb5 = t890;
    *(uint8_t*)0x7fff001fefb4 = t891;
    *(uint8_t*)0x7fff001fefb3 = t892;
    *(uint8_t*)0x7fff001fefb2 = t893;
    *(uint8_t*)0x7fff001fefb1 = t894;
    *(uint64_t*)0x7fff001fefb0 = v11904;

    // 0x180d6eca5: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11995;

    // 0x1803da68a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1803da68f;

    // 0x1803da697: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x1803da69c;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t895;
    *(uint8_t*)0x7fff001feff6 = t896;
    *(uint8_t*)0x7fff001feff5 = t897;
    *(uint8_t*)0x7fff001feff4 = t898;
    *(uint8_t*)0x7fff001feff3 = t899;
    *(uint8_t*)0x7fff001feff2 = t900;
    *(uint8_t*)0x7fff001feff1 = t901;
    *(uint64_t*)0x7fff001feff0 = v12224;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t902;
    *(uint8_t*)0x7fff001fefee = t903;
    *(uint8_t*)0x7fff001fefed = t904;
    *(uint8_t*)0x7fff001fefec = t905;
    *(uint8_t*)0x7fff001fefeb = t906;
    *(uint8_t*)0x7fff001fefea = t907;
    *(uint8_t*)0x7fff001fefe9 = t908;
    *(uint64_t*)0x7fff001fefe8 = v12228;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t909;
    *(uint8_t*)0x7fff001fefe6 = t910;
    *(uint8_t*)0x7fff001fefe5 = t911;
    *(uint8_t*)0x7fff001fefe4 = t912;
    *(uint8_t*)0x7fff001fefe3 = t913;
    *(uint8_t*)0x7fff001fefe2 = t914;
    *(uint8_t*)0x7fff001fefe1 = t915;
    *(uint64_t*)0x7fff001fefe0 = v12248;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12238;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t916;
    *(uint8_t*)0x7fff001fefd6 = t917;
    *(uint8_t*)0x7fff001fefd5 = t918;
    *(uint8_t*)0x7fff001fefd4 = t919;
    *(uint8_t*)0x7fff001fefd3 = t920;
    *(uint8_t*)0x7fff001fefd2 = t921;
    *(uint8_t*)0x7fff001fefd1 = t922;
    *(uint64_t*)0x7fff001fefd0 = v12244;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t923;
    *(uint8_t*)0x7fff001fefce = t924;
    *(uint8_t*)0x7fff001fefcd = t925;
    *(uint8_t*)0x7fff001fefcc = t926;
    *(uint8_t*)0x7fff001fefcb = t927;
    *(uint8_t*)0x7fff001fefca = t928;
    *(uint8_t*)0x7fff001fefc9 = t929;
    *(uint64_t*)0x7fff001fefc8 = v12202;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t930;
    *(uint8_t*)0x7fff001fefc6 = t931;
    *(uint8_t*)0x7fff001fefc5 = t932;
    *(uint8_t*)0x7fff001fefc4 = t933;
    *(uint8_t*)0x7fff001fefc3 = t934;
    *(uint8_t*)0x7fff001fefc2 = t935;
    *(uint8_t*)0x7fff001fefc1 = t936;
    *(uint64_t*)0x7fff001fefc0 = v12258;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t937;
    *(uint8_t*)0x7fff001fefbe = t938;
    *(uint8_t*)0x7fff001fefbd = t939;
    *(uint8_t*)0x7fff001fefbc = t940;
    *(uint8_t*)0x7fff001fefbb = t941;
    *(uint8_t*)0x7fff001fefba = t942;
    *(uint8_t*)0x7fff001fefb9 = t943;
    *(uint64_t*)0x7fff001fefb8 = v12236;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v12390;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v12390;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t944;
    *(uint8_t*)0x7fff001fefb6 = t945;
    *(uint8_t*)0x7fff001fefb5 = t946;
    *(uint8_t*)0x7fff001fefb4 = t947;
    *(uint8_t*)0x7fff001fefb3 = t948;
    *(uint8_t*)0x7fff001fefb2 = t949;
    *(uint8_t*)0x7fff001fefb1 = t950;
    *(uint64_t*)0x7fff001fefb0 = v12384;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12489;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t951;
    *(uint8_t*)0x7fff001fef86 = t952;
    *(uint8_t*)0x7fff001fef85 = t953;
    *(uint8_t*)0x7fff001fef84 = t954;
    *(uint8_t*)0x7fff001fef83 = t955;
    *(uint8_t*)0x7fff001fef82 = t956;
    *(uint8_t*)0x7fff001fef81 = t957;
    *(uint64_t*)0x7fff001fef80 = v12386;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t958;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v12508;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t959;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t960;
    *(uint8_t*)0x7fff001fefa6 = t961;
    *(uint8_t*)0x7fff001fefa5 = t962;
    *(uint8_t*)0x7fff001fefa4 = t963;
    *(uint8_t*)0x7fff001fefa3 = t964;
    *(uint8_t*)0x7fff001fefa2 = t965;
    *(uint8_t*)0x7fff001fefa1 = t966;
    *(uint64_t*)0x7fff001fefa0 = v12230;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;
```
