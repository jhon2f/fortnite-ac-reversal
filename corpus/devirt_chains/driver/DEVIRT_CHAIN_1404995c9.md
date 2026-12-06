# Devirtualized pseudocode — chain driver_1404995c9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404995c9` |
| seed | `0xd10bb2bfbf0e2b6c` |
| insns_emulated | `4000` |
| expected_insns | `1377` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ceef4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1293 |
| raw mem_writes | 6728 |
| stmts after lifting | 3042 |
| constant-only writes before fold | 1436 |
| constant-only writes after fold  | 1436 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 768 |
| CSE duplicate RHS avoided | 99 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.88 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ceef6
```

## CSE common sub-expressions

```
    t1 = (v3889 ^ v3885)
    t2 = (v3891 * v3885)
    t3 = (v3902 >> 0x3c)
    t4 = (v3911 >> 0x20)
    t5 = (v3913 >> (zext<64>(extract<7:0>(v3904)) & 0x3f))
    t6 = (v3929 ^ v3927)
    t7 = (v3931 * v3927)
    t8 = (v3942 >> 0x3c)
    t9 = (v3951 >> 0x20)
   t10 = (v3953 >> (zext<64>(extract<7:0>(v3944)) & 0x3f))
   t11 = (v3920 ^ v3898)
   t12 = (v3967 * v3885)
   t13 = (v3960 ^ v3938)
   t14 = (v3978 * v3927)
   t15 = (v3974 ^ v3985)
   t16 = (v3996 ^ v3989)
   t17 = (v4007 ^ v4005)
   t18 = (v4009 * v4005)
   t19 = (v4020 >> 0x3c)
   t20 = (v4029 >> 0x20)
   t21 = (v4031 >> (zext<64>(extract<7:0>(v4022)) & 0x3f))
   t22 = (v4038 ^ v4016)
   t23 = (v4045 * v4005)
   t24 = (v4052 ^ v3985)
   t25 = (v4074 ^ v4056)
   t26 = (v4085 ^ v4083)
   t27 = (v4087 * v4083)
   t28 = (v4098 >> 0x3c)
   t29 = (v4107 >> 0x20)
   t30 = (v4109 >> (zext<64>(extract<7:0>(v4100)) & 0x3f))
   t31 = (v4076 | v3998)
   t32 = (v4116 ^ v4094)
   t33 = (v4130 * v4083)
   t34 = (v4137 ^ v3985)
   t35 = (v4148 ^ v4141)
   t36 = (v4150 | v4123)
   t37 = zext<?>(v4235)
   t38 = zext<?>(v4238)
   t39 = zext<?>(v4246)
   t40 = zext<?>(v4256)
   t41 = zext<?>(v4259)
   t42 = zext<?>(v4267)
   t43 = (v4270 >> 0x1c)
   t44 = zext<?>(v4279)
   t45 = zext<?>(v4287)
   t46 = zext<?>(v4295)
   t47 = zext<?>(v4303)
   t48 = zext<?>(v4306)
   t49 = zext<?>(v4314)
   t50 = concat(0x0, (((~(v4337) & ~(v4341)) == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4365)
   t52 = zext<?>(v4368)
   t53 = zext<?>(v4373)
   t54 = zext<?>(v4397)
   t55 = (v4414 << 0x1c)
   t56 = zext<?>(v4423)
   t57 = zext<?>(v4431)
   t58 = (v4439 >> 0x38)
   t59 = concat(0x0, (((~(v4468) & ~(v4472)) == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4476)
   t61 = zext<?>(v4487)
   t62 = (v4268 + v4416)
   t63 = (v4526 & v4524)
   t64 = (v4535 << 0x38)
   t65 = (v4528 | v4537)
   t66 = (v4553 ^ v4551)
   t67 = (v4555 * v4551)
   t68 = (v4566 >> 0x3c)
   t69 = (v4575 >> 0x20)
   t70 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
   t71 = (v4584 ^ v4562)
   t72 = (v4600 ^ v4598)
   t73 = (v4602 * v4598)
   t74 = (v4613 >> 0x3c)
   t75 = (v4622 >> 0x20)
   t76 = (v4624 >> (zext<64>(extract<7:0>(v4615)) & 0x3f))
   t77 = (v4591 * v4551)
   t78 = (v4631 ^ v4609)
   t79 = (v4642 * v4598)
   t80 = (v4638 ^ v4649)
   t81 = (v4660 ^ v4653)
   t82 = (v4662 | v4157)
   t83 = (v4678 ^ v4676)
   t84 = (v4680 * v4676)
   t85 = (v4691 >> 0x3c)
   t86 = (v4700 >> 0x20)
   t87 = (v4702 >> (zext<64>(extract<7:0>(v4693)) & 0x3f))
   t88 = (v4709 ^ v4687)
   t89 = (v4716 * v4676)
   t90 = (v4723 ^ v4649)
   t91 = (v4734 ^ v4727)
   t92 = (v4736 | v4669)
   t93 = concat(0x0, ((v4755 == 1) ? 0x1 : 0x0))
   t94 = (v4761 ^ v4759)
   t95 = (v4763 * v4759)
   t96 = (v4774 >> 0x3c)
   t97 = (v4783 >> 0x20)
   t98 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
   t99 = (v4792 ^ v4770)
  t100 = (v4814 * v4759)
  t101 = (v4821 ^ v4649)
  t102 = concat(0x0, ((v4840 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v4846)
  t104 = (v4854 * v4847)
  t105 = (v4864 - v4856)
  t106 = (v4884 + v4856)
  t107 = (v4892 + v4902)
  t108 = (v4946 * v4860)
  t109 = (v4954 - v4962)
  t110 = (v4991 + v4962)
  t111 = (v5001 + v4987)
  t112 = zext<?>(v5030)
  t113 = zext<?>(v5033)
  t114 = (v5074 * v5041)
  t115 = (v5080 * v4966)
  t116 = (v5092 - v5076)
  t117 = (v5094 + v5088)
  t118 = (v5102 + 0xffffffffffffff40)
  t119 = (v5118 - v5076)
  t120 = (v5134 + v5076)
  t121 = (v5672 - v5654)
  t122 = (v5674 + v5693)
  t123 = (v5695 * v5621)
  t124 = (v5693 - v5703)
  t125 = (v5718 - v5654)
  t126 = (v5615 + v5737)
  t127 = (v5028 - v5775)
  t128 = (v5962 ^ v5960)
  t129 = (v5964 * v5960)
  t130 = (v5975 >> 0x3c)
  t131 = (v5984 >> 0x20)
  t132 = (v5986 >> (zext<64>(extract<7:0>(v5977)) & 0x3f))
  t133 = (v5952 * v5617)
  t134 = (v5993 ^ v5971)
  t135 = (v6012 * v5960)
  t136 = (v6019 ^ v3985)
  t137 = (v4544 ^ v6043)
  t138 = (v6045 * v6043)
  t139 = (v6056 >> 0x3c)
  t140 = (v6065 >> 0x20)
  t141 = (v6067 >> (zext<64>(extract<7:0>(v6058)) & 0x3f))
  t142 = (v6074 ^ v6052)
  t143 = (v6081 * v6043)
  t144 = (v6088 ^ v4649)
  t145 = (v6125 - v6004)
  t146 = (v6175 - v6004)
  t147 = (v6193 + v6160)
  t148 = (v6207 ^ v6203)
  t149 = (v6209 * v6203)
  t150 = (v6220 >> 0x3c)
  t151 = (v6229 >> 0x20)
  t152 = (v6231 >> (zext<64>(extract<7:0>(v6222)) & 0x3f))
  t153 = (v6195 + v6185)
  t154 = (v6238 ^ v6216)
  t155 = (v6253 * v6203)
  t156 = (v6266 ^ v6264)
  t157 = (v6268 * v6264)
  t158 = (v6279 >> 0x3c)
  t159 = (v6288 >> 0x20)
  t160 = (v6290 >> (zext<64>(extract<7:0>(v6281)) & 0x3f))
  t161 = (v6297 ^ v6275)
  t162 = (v6304 * v6264)
  t163 = (v6311 ^ v6260)
  t164 = (v6322 ^ v6315)
  t165 = (v6333 ^ v6331)
  t166 = (v6335 * v6331)
  t167 = (v6346 >> 0x3c)
  t168 = (v6355 >> 0x20)
  t169 = (v6357 >> (zext<64>(extract<7:0>(v6348)) & 0x3f))
  t170 = (v6364 ^ v6342)
  t171 = (v6371 * v6331)
  t172 = (v6378 ^ v6260)
  t173 = (v6391 ^ v6389)
  t174 = (v6393 * v6389)
  t175 = (v6404 >> 0x3c)
  t176 = (v6413 >> 0x20)
  t177 = (v6415 >> (zext<64>(extract<7:0>(v6406)) & 0x3f))
  t178 = (v6429 ^ v6382)
  t179 = (v6431 | v6324)
  t180 = (v6422 ^ v6400)
  t181 = (v6445 * v6389)
  t182 = (v6452 ^ v6260)
  t183 = (v6463 ^ v6456)
  t184 = (v6465 | v6438)
  t185 = concat(0x0, ((v6508 == 1) ? 0x1 : 0x0))
  t186 = (v6516 ^ v6514)
  t187 = (v6518 * v6514)
  t188 = (v6529 >> 0x3c)
  t189 = (v6538 >> 0x20)
  t190 = (v6540 >> (zext<64>(extract<7:0>(v6531)) & 0x3f))
  t191 = (v6547 ^ v6525)
  t192 = (v6572 * v6514)
  t193 = (v6579 ^ v6260)
  t194 = (v6601 - v6004)
  t195 = (v6638 + v6630)
  t196 = (v6785 - v6777)
  t197 = (v7060 - v6004)
  t198 = (v7109 + v7101)
  t199 = (v6777 + v3038)
  t200 = (v7135 + v7127)
  t201 = (v7234 - v7236)
  t202 = (v7246 * v7238)
  t203 = (v7236 + v7248)
  t204 = (v7225 - v7252)
  t205 = (v7274 * v7232)
  t206 = (v7276 - v7252)
  t207 = (v7238 - v7304)
  t208 = zext<?>(v7407)
  t209 = zext<?>(v7410)
  t210 = zext<?>(v7418)
  t211 = zext<?>(v7427)
  t212 = zext<?>(v7432)
  t213 = zext<?>(v7440)
  t214 = zext<?>(v7449)
  t215 = zext<?>(v7458)
  t216 = zext<?>(v7467)
  t217 = (v7475 >> 0x1c)
  t218 = (v7484 >> 0x1b)
  t219 = zext<?>(v7493)
  t220 = concat(0x0, ((v7510 == 1) ? 0x1 : 0x0))
  t221 = concat(0x0, (((~(v7527) & ~(v7531)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v7535)
  t223 = zext<?>(v7546)
  t224 = zext<?>(v7551)
  t225 = zext<?>(v7560)
  t226 = (v7561 << 0x1c)
  t227 = (v7468 | v7571)
  t228 = zext<?>(v7587)
  t229 = zext<?>(v7595)
  t230 = (v7605 >> 0x38)
  t231 = (v7614 >> 0x37)
  t232 = concat(extract<63:8>(v7616), (extract<7:0>(v7616) & 0x3c))
  t233 = concat(0x542a4, ((v7632 == 1) ? 0x1 : 0x0))
  t234 = concat(extract<63:8>(v7536), ((v7645 == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (((v7510 == 1) ? 0x1 : 0x0) & ((v7645 == 1) ? 0x1 : 0x0)))
  t236 = concat(0x0, ((((v7510 == 1) ? 0x1 : 0x0) & ((v7645 == 1) ? 0x1 : 0x0)) | ((v7632 == 1) ? 0x1 : 0x0)))
  t237 = zext<?>(v7663)
  t238 = zext<?>(v7671)
  t239 = concat(extract<63:8>(v7672), ((v7685 == 1) ? 0x1 : 0x0))
  t240 = concat(0x0, ((((~(v7527) & ~(v7531)) == 1) ? 0x1 : 0x0) & ((v7685 == 1) ? 0x1 : 0x0)))
  t241 = concat(extract<63:8>(v7596), (((~(v7698) & ~(v7702)) == 1) ? 0x1 : 0x0))
  t242 = concat(extract<63:8>(v7596), ((((~(v7698) & ~(v7702)) == 1) ? 0x1 : 0x0) | ((((~(v7527) & ~(v7531)) == 1) ? 0x1 : 0x0) & ((v7685 == 1) ? 0x1 : 0x0))))
  t243 = concat(extract<63:8>(v7596), (((((~(v7698) & ~(v7702)) == 1) ? 0x1 : 0x0) | ((((~(v7527) & ~(v7531)) == 1) ? 0x1 : 0x0) & ((v7685 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7616) & 0x3c)))
  t244 = concat(0x0, (((((v7510 == 1) ? 0x1 : 0x0) & ((v7645 == 1) ? 0x1 : 0x0)) | ((v7632 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7607)))
  t245 = concat(0x0, ((((((v7510 == 1) ? 0x1 : 0x0) & ((v7645 == 1) ? 0x1 : 0x0)) | ((v7632 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7607)) - (((((~(v7698) & ~(v7702)) == 1) ? 0x1 : 0x0) | ((((~(v7527) & ~(v7531)) == 1) ? 0x1 : 0x0) & ((v7685 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7616) & 0x3c))))
  t246 = concat(0x0, (((((((v7510 == 1) ? 0x1 : 0x0) & ((v7645 == 1) ? 0x1 : 0x0)) | ((v7632 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7607)) - (((((~(v7698) & ~(v7702)) == 1) ? 0x1 : 0x0) | ((((~(v7527) & ~(v7531)) == 1) ? 0x1 : 0x0) & ((v7685 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7616) & 0x3c))) + 0x1e))
  t247 = zext<?>(v7745)
  t248 = (v7746 << 0x38)
  t249 = (v7578 & v7755)
  t250 = (v7757 | v7748)
  t251 = (v7782 - v7405)
  t252 = (v7796 * v7405)
  t253 = zext<?>(v7850)
  t254 = zext<?>(v7858)
  t255 = zext<?>(v7863)
  t256 = zext<?>(v7872)
  t257 = zext<?>(v7880)
  t258 = (v7888 >> 0x1c)
  t259 = concat(0x0, (((~(v7906) & ~(v7910)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v7916)
  t261 = zext<?>(v7925)
  t262 = zext<?>(v7934)
  t263 = zext<?>(v7943)
  t264 = zext<?>(v7954)
  t265 = zext<?>(v7964)
  t266 = concat(0x0, (((~(v7981) & ~(v7985)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v7989)
  t268 = zext<?>(v7998)
  t269 = (v7999 << 0x1c)
  t270 = (v7881 | v8009)
  t271 = zext<?>(v8023)
  t272 = (v8031 >> 0x38)
  t273 = zext<?>(v8040)
  t274 = concat(extract<63:8>(v8041), ((v8054 == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, ((((~(v7906) & ~(v7910)) == 1) ? 0x1 : 0x0) & ((v8054 == 1) ? 0x1 : 0x0)))
  t276 = concat(extract<63:8>(v8041), (((~(v8067) & ~(v8071)) == 1) ? 0x1 : 0x0))
  t277 = concat(extract<63:8>(v8041), ((((~(v8067) & ~(v8071)) == 1) ? 0x1 : 0x0) | ((((~(v7906) & ~(v7910)) == 1) ? 0x1 : 0x0) & ((v8054 == 1) ? 0x1 : 0x0))))
  t278 = concat(extract<63:8>(v8113), (extract<7:0>(v4487) & extract<7:0>(v8033)))
  t279 = concat(0x0, ((v8127 == 1) ? 0x1 : 0x0))
  t280 = concat(0x0, ((((~(v7981) & ~(v7985)) == 1) ? 0x1 : 0x0) & ((v8127 == 1) ? 0x1 : 0x0)))
  t281 = concat(extract<63:8>(v7955), (((~(v8140) & ~(v8144)) == 1) ? 0x1 : 0x0))
  t282 = concat(extract<63:8>(v7955), ((((~(v8140) & ~(v8144)) == 1) ? 0x1 : 0x0) | ((((~(v7981) & ~(v7985)) == 1) ? 0x1 : 0x0) & ((v8127 == 1) ? 0x1 : 0x0))))
  t283 = concat(extract<63:8>(v8033), (extract<7:0>(v8033) + extract<7:0>(v4487)))
  t284 = concat(extract<63:8>(v7955), (((((~(v8140) & ~(v8144)) == 1) ? 0x1 : 0x0) | ((((~(v7981) & ~(v7985)) == 1) ? 0x1 : 0x0) & ((v8127 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v4487) & extract<7:0>(v8033))))
  t285 = concat(extract<63:8>(v8033), ((extract<7:0>(v8033) + extract<7:0>(v4487)) + ((((~(v8067) & ~(v8071)) == 1) ? 0x1 : 0x0) | ((((~(v7906) & ~(v7910)) == 1) ? 0x1 : 0x0) & ((v8054 == 1) ? 0x1 : 0x0)))))
  t286 = concat(extract<63:8>(v8033), (((extract<7:0>(v8033) + extract<7:0>(v4487)) + ((((~(v8067) & ~(v8071)) == 1) ? 0x1 : 0x0) | ((((~(v7906) & ~(v7910)) == 1) ? 0x1 : 0x0) & ((v8054 == 1) ? 0x1 : 0x0)))) - (((((~(v8140) & ~(v8144)) == 1) ? 0x1 : 0x0) | ((((~(v7981) & ~(v7985)) == 1) ? 0x1 : 0x0) & ((v8127 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v4487) & extract<7:0>(v8033)))))
  t287 = zext<?>(v8188)
  t288 = (v8189 << 0x38)
  t289 = (v8016 & v8198)
  t290 = (v8200 | v8191)
  t291 = (v8252 - v8207)
  t292 = (v8289 + v8207)
  t293 = (v8323 - v8314)
  t294 = (v8333 + v8325)
  t295 = (v8345 + v8353)
  t296 = (v7848 - v8701)
  t297 = (v8716 + v8701)
  t298 = (v8757 - v8750)
  t299 = (v8767 + v8759)
  t300 = concat(extract<63:8>(v8898), ~(extract<7:0>(v5033)))
  t301 = zext<?>(v8905)
  t302 = zext<?>(v8908)
  t303 = (v8918 * v8769)
  t304 = (v8750 + v8925)
  t305 = (v8933 - v8940)
  t306 = (v8956 + v8948)
  t307 = (v8983 - v8940)
  t308 = (v9006 + v8998)
  t309 = (v8769 - v8925)
  t310 = (v9062 + v9054)
  t311 = (v9099 - v9106)
  t312 = (v9116 + v9108)
  t313 = (v9134 - v9132)
  t314 = (v9136 * v8896)
  t315 = (v9132 + v9144)
  t316 = (v9166 * v9106)
  t317 = (v9168 - v9158)
  t318 = -(v9158)
  t319 = (v9270 - v9272)
  t320 = (v9282 + v9272)
  t321 = (v9305 - v9307)
  t322 = (v9317 + v9307)
  t323 = (v9340 - v9342)
  t324 = (v9352 + v9342)
  t325 = (v9511 * v3233)
  t326 = (v9513 + v5737)
  t327 = (v9525 + v5674)
  t328 = (v9575 + v5654)
  t329 = (v9601 + v9593)
  t330 = (v9636 * v9148)
  t331 = (v9646 + v9634)
  t332 = (v9658 - v9650)
  t333 = (v9668 + v9660)
  t334 = (v9670 + v6160)
  t335 = -(v9698)
  t336 = (v9708 - v9710)
  t337 = (v9720 + v9712)
  t338 = (v9736 + v9630)
  t339 = (v9690 + v9710)
  t340 = (v9768 + v9760)
  t341 = (v9803 + v6583)
  t342 = (v9844 * v9644)
  t343 = -(v9846)
  t344 = (v9858 + v9850)
  t345 = (v9880 + v9872)
  t346 = (v9902 + v9894)
  t347 = (v9842 + v9916)
  t348 = (v9944 + v9936)
  t349 = (v9958 + v9846)
  t350 = (v10006 + v7185)
  t351 = (v10022 + v10014)
  t352 = (v10186 * v10184)
  t353 = (v10192 >> 0x20)
  t354 = (v10201 >> 0x3c)
  t355 = (v10194 >> (zext<64>(extract<7:0>(v10203)) & 0x3f))
  t356 = (v10210 ^ v10188)
  t357 = (v10217 * v10184)
  t358 = (v10224 ^ v10182)
  t359 = (v10235 * v10228)
  t360 = (v10241 ^ v10182)
  t361 = (v10243 ^ v10237)
  t362 = (v10257 * v10228)
  t363 = (v10263 ^ v10259)
  t364 = (v10272 * v10228)
  t365 = (v10278 - v10274)
  t366 = extract<63:56>(v2048)
  t367 = extract<55:48>(v2048)
  t368 = extract<47:40>(v2048)
  t369 = extract<39:32>(v2048)
  t370 = extract<31:24>(v2048)
  t371 = extract<23:16>(v2048)
  t372 = extract<15:8>(v2048)
  t373 = extract<63:56>(v2050)
  t374 = extract<55:48>(v2050)
  t375 = extract<47:40>(v2050)
  t376 = extract<39:32>(v2050)
  t377 = extract<31:24>(v2050)
  t378 = extract<23:16>(v2050)
  t379 = extract<15:8>(v2050)
  t380 = extract<63:56>(v2054)
  t381 = extract<55:48>(v2054)
  t382 = extract<47:40>(v2054)
  t383 = extract<39:32>(v2054)
  t384 = extract<31:24>(v2054)
  t385 = extract<23:16>(v2054)
  t386 = extract<15:8>(v2054)
  t387 = extract<63:56>(v2058)
  t388 = extract<55:48>(v2058)
  t389 = extract<47:40>(v2058)
  t390 = extract<39:32>(v2058)
  t391 = extract<31:24>(v2058)
  t392 = extract<23:16>(v2058)
  t393 = extract<15:8>(v2058)
  t394 = extract<63:56>(v2056)
  t395 = extract<55:48>(v2056)
  t396 = extract<47:40>(v2056)
  t397 = extract<39:32>(v2056)
  t398 = extract<31:24>(v2056)
  t399 = extract<23:16>(v2056)
  t400 = extract<15:8>(v2056)
  t401 = extract<63:56>(v2051)
  t402 = extract<55:48>(v2051)
  t403 = extract<47:40>(v2051)
  t404 = extract<39:32>(v2051)
  t405 = extract<31:24>(v2051)
  t406 = extract<23:16>(v2051)
  t407 = extract<15:8>(v2051)
  t408 = extract<63:56>(v2053)
  t409 = extract<55:48>(v2053)
  t410 = extract<47:40>(v2053)
  t411 = extract<39:32>(v2053)
  t412 = extract<31:24>(v2053)
  t413 = extract<23:16>(v2053)
  t414 = extract<15:8>(v2053)
  t415 = extract<63:56>(v2055)
  t416 = extract<55:48>(v2055)
  t417 = extract<47:40>(v2055)
  t418 = extract<39:32>(v2055)
  t419 = extract<31:24>(v2055)
  t420 = extract<23:16>(v2055)
  t421 = extract<15:8>(v2055)
  t422 = extract<63:56>(v2057)
  t423 = extract<55:48>(v2057)
  t424 = extract<47:40>(v2057)
  t425 = extract<39:32>(v2057)
  t426 = extract<31:24>(v2057)
  t427 = extract<23:16>(v2057)
  t428 = extract<15:8>(v2057)
  t429 = extract<63:56>(v2403)
  t430 = extract<55:48>(v2403)
  t431 = extract<47:40>(v2403)
  t432 = extract<39:32>(v2403)
  t433 = extract<31:24>(v2403)
  t434 = extract<23:16>(v2403)
  t435 = extract<15:8>(v2403)
  t436 = extract<63:56>(v2059)
  t437 = extract<55:48>(v2059)
  t438 = extract<47:40>(v2059)
  t439 = extract<39:32>(v2059)
  t440 = extract<31:24>(v2059)
  t441 = extract<23:16>(v2059)
  t442 = extract<15:8>(v2059)
  t443 = extract<63:56>(v2049)
  t444 = extract<55:48>(v2049)
  t445 = extract<47:40>(v2049)
  t446 = extract<39:32>(v2049)
  t447 = extract<31:24>(v2049)
  t448 = extract<23:16>(v2049)
  t449 = extract<15:8>(v2049)
  t450 = extract<63:56>(v3051)
  t451 = extract<55:48>(v3051)
  t452 = extract<47:40>(v3051)
  t453 = extract<39:32>(v3051)
  t454 = extract<31:24>(v3051)
  t455 = extract<23:16>(v3051)
  t456 = extract<15:8>(v3051)
  t457 = extract<63:56>(v3064)
  t458 = extract<55:48>(v3064)
  t459 = extract<47:40>(v3064)
  t460 = extract<39:32>(v3064)
  t461 = extract<31:24>(v3064)
  t462 = extract<23:16>(v3064)
  t463 = extract<15:8>(v3064)
  t464 = extract<63:56>(v3090)
  t465 = extract<55:48>(v3090)
  t466 = extract<47:40>(v3090)
  t467 = extract<39:32>(v3090)
  t468 = extract<31:24>(v3090)
  t469 = extract<23:16>(v3090)
  t470 = extract<15:8>(v3090)
  t471 = extract<63:56>(v3103)
  t472 = extract<55:48>(v3103)
  t473 = extract<47:40>(v3103)
  t474 = extract<39:32>(v3103)
  t475 = extract<31:24>(v3103)
  t476 = extract<23:16>(v3103)
  t477 = extract<15:8>(v3103)
  t478 = extract<63:56>(v3129)
  t479 = extract<55:48>(v3129)
  t480 = extract<47:40>(v3129)
  t481 = extract<39:32>(v3129)
  t482 = extract<31:24>(v3129)
  t483 = extract<23:16>(v3129)
  t484 = extract<15:8>(v3129)
  t485 = extract<63:56>(v3142)
  t486 = extract<55:48>(v3142)
  t487 = extract<47:40>(v3142)
  t488 = extract<39:32>(v3142)
  t489 = extract<31:24>(v3142)
  t490 = extract<23:16>(v3142)
  t491 = extract<15:8>(v3142)
  t492 = extract<63:56>(v3155)
  t493 = extract<55:48>(v3155)
  t494 = extract<47:40>(v3155)
  t495 = extract<39:32>(v3155)
  t496 = extract<31:24>(v3155)
  t497 = extract<23:16>(v3155)
  t498 = extract<15:8>(v3155)
  t499 = extract<63:56>(v3168)
  t500 = extract<55:48>(v3168)
  t501 = extract<47:40>(v3168)
  t502 = extract<39:32>(v3168)
  t503 = extract<31:24>(v3168)
  t504 = extract<23:16>(v3168)
  t505 = extract<15:8>(v3168)
  t506 = extract<63:56>(v3181)
  t507 = extract<55:48>(v3181)
  t508 = extract<47:40>(v3181)
  t509 = extract<39:32>(v3181)
  t510 = extract<31:24>(v3181)
  t511 = extract<23:16>(v3181)
  t512 = extract<15:8>(v3181)
  t513 = extract<63:56>(v3194)
  t514 = extract<55:48>(v3194)
  t515 = extract<47:40>(v3194)
  t516 = extract<39:32>(v3194)
  t517 = extract<31:24>(v3194)
  t518 = extract<23:16>(v3194)
  t519 = extract<15:8>(v3194)
  t520 = extract<63:56>(v3233)
  t521 = extract<55:48>(v3233)
  t522 = extract<47:40>(v3233)
  t523 = extract<39:32>(v3233)
  t524 = extract<31:24>(v3233)
  t525 = extract<23:16>(v3233)
  t526 = extract<15:8>(v3233)
  t527 = extract<63:56>(v3620)
  t528 = extract<55:48>(v3620)
  t529 = extract<47:40>(v3620)
  t530 = extract<39:32>(v3620)
  t531 = extract<31:24>(v3620)
  t532 = extract<23:16>(v3620)
  t533 = extract<15:8>(v3620)
  t534 = extract<63:56>(v3708)
  t535 = extract<55:48>(v3708)
  t536 = extract<47:40>(v3708)
  t537 = extract<39:32>(v3708)
  t538 = extract<31:24>(v3708)
  t539 = extract<23:16>(v3708)
  t540 = extract<15:8>(v3708)
  t541 = extract<63:56>(v3985)
  t542 = extract<55:48>(v3985)
  t543 = extract<47:40>(v3985)
  t544 = extract<39:32>(v3985)
  t545 = extract<31:24>(v3985)
  t546 = extract<23:16>(v3985)
  t547 = extract<15:8>(v3985)
  t548 = extract<31:0>(v4233)
  t549 = (v4235 & 0x3fff)
  t550 = (v4238 << 0x3)
  t551 = (v4256 & 0x1ffc000)
  t552 = extract<31:0>((v4247 + (v4260 * 0x8)))
  t553 = (0x3fff & extract<31:0>(v4272))
  t554 = (v4279 << 0x3)
  t555 = (0x1ffc000 & extract<31:0>(v4272))
  t556 = (v4303 >> 0x19)
  t557 = (v4306 & 0x7)
  t558 = extract<63:56>(v4315)
  t559 = extract<55:48>(v4315)
  t560 = extract<47:40>(v4315)
  t561 = extract<39:32>(v4315)
  t562 = extract<31:24>(v4314)
  t563 = extract<23:16>(v4314)
  t564 = extract<15:8>(v4314)
  t565 = (v4246 - v4267)
  t566 = extract<63:56>(v4268)
  t567 = extract<55:48>(v4268)
  t568 = extract<47:40>(v4268)
  t569 = extract<39:32>(v4268)
  t570 = extract<31:24>((v4247 + (v4260 * 0x8)))
  t571 = extract<23:16>((v4247 + (v4260 * 0x8)))
  t572 = extract<15:8>((v4247 + (v4260 * 0x8)))
  t573 = (((~(v4337) & ~(v4341)) == 1) ? 0x1 : 0x0)
  t574 = extract<31:0>(v4356)
  t575 = extract<31:0>((v4288 + (v4296 * 0x8)))
  t576 = extract<31:0>((v4322 + v4366))
  t577 = (v4368 + extract<31:0>(v4356))
  t578 = extract<63:56>(v4374)
  t579 = extract<55:48>(v4374)
  t580 = extract<47:40>(v4374)
  t581 = extract<39:32>(v4374)
  t582 = extract<31:24>(v4373)
  t583 = extract<23:16>(v4373)
  t584 = extract<15:8>(v4373)
  t585 = (v4373 & 0xfffffff)
  t586 = extract<31:24>(v4397)
  t587 = extract<23:16>(v4397)
  t588 = extract<15:8>(v4397)
  t589 = (extract<31:0>(v4272) >> 0x19)
  t590 = (v4423 & 0x7)
  t591 = extract<63:56>(v4371)
  t592 = extract<55:48>(v4371)
  t593 = extract<47:40>(v4371)
  t594 = extract<39:32>(v4371)
  t595 = extract<31:24>((v4288 + (v4296 * 0x8)))
  t596 = extract<23:16>((v4288 + (v4296 * 0x8)))
  t597 = extract<15:8>((v4288 + (v4296 * 0x8)))
  t598 = (v4287 - v4365)
  t599 = extract<31:0>((v4432 + (v4441 * 0x8)))
  t600 = (v4397 - v4365)
  t601 = ((extract<31:0>(v4474) + v4476) + zext<?>(v4481))
  t602 = extract<63:56>(v4488)
  t603 = extract<55:48>(v4488)
  t604 = extract<47:40>(v4488)
  t605 = extract<39:32>(v4488)
  t606 = extract<31:24>(v4487)
  t607 = extract<23:16>(v4487)
  t608 = extract<15:8>(v4487)
  t609 = (v4825 - v4832)
  t610 = (extract<31:0>(v4844) & extract<31:0>(v4757))
  t611 = extract<63:56>(v4906)
  t612 = extract<55:48>(v4906)
  t613 = extract<47:40>(v4906)
  t614 = extract<39:32>(v4906)
  t615 = extract<31:24>(v4906)
  t616 = extract<23:16>(v4906)
  t617 = extract<15:8>(v4906)
  t618 = extract<63:56>(v4860)
  t619 = extract<55:48>(v4860)
  t620 = extract<47:40>(v4860)
  t621 = extract<39:32>(v4860)
  t622 = extract<31:24>(v4846)
  t623 = extract<23:16>(v4846)
  t624 = extract<15:8>(v4846)
  t625 = extract<31:0>(v5028)
  t626 = (v5030 >> 0x1f)
  t627 = extract<63:56>(v5034)
  t628 = extract<55:48>(v5034)
  t629 = extract<47:40>(v5034)
  t630 = extract<39:32>(v5034)
  t631 = extract<31:24>(v5033)
  t632 = extract<23:16>(v5033)
  t633 = extract<15:8>(v5033)
  t634 = extract<63:56>(v5178)
  t635 = extract<55:48>(v5178)
  t636 = extract<47:40>(v5178)
  t637 = extract<39:32>(v5178)
  t638 = extract<31:24>(v5178)
  t639 = extract<23:16>(v5178)
  t640 = extract<15:8>(v5178)
  t641 = extract<63:56>(v5621)
  t642 = extract<55:48>(v5621)
  t643 = extract<47:40>(v5621)
  t644 = extract<39:32>(v5621)
  t645 = extract<63:56>(v5674)
  t646 = extract<55:48>(v5674)
  t647 = extract<47:40>(v5674)
  t648 = extract<39:32>(v5674)
  t649 = extract<31:24>(v5674)
  t650 = extract<23:16>(v5674)
  t651 = extract<15:8>(v5674)
  t652 = extract<63:56>(v5703)
  t653 = extract<55:48>(v5703)
  t654 = extract<47:40>(v5703)
  t655 = extract<39:32>(v5703)
  t656 = extract<31:24>(v5703)
  t657 = extract<23:16>(v5703)
  t658 = extract<15:8>(v5703)
  t659 = extract<63:56>(v5718)
  t660 = extract<55:48>(v5718)
  t661 = extract<47:40>(v5718)
  t662 = extract<39:32>(v5718)
  t663 = extract<31:24>(v5718)
  t664 = extract<23:16>(v5718)
  t665 = extract<15:8>(v5718)
  t666 = extract<63:56>(v5737)
  t667 = extract<55:48>(v5737)
  t668 = extract<47:40>(v5737)
  t669 = extract<39:32>(v5737)
  t670 = extract<31:24>(v5737)
  t671 = extract<23:16>(v5737)
  t672 = extract<15:8>(v5737)
  t673 = extract<63:56>(v5756)
  t674 = extract<55:48>(v5756)
  t675 = extract<47:40>(v5756)
  t676 = extract<39:32>(v5756)
  t677 = extract<31:24>(v5756)
  t678 = extract<23:16>(v5756)
  t679 = extract<15:8>(v5756)
  t680 = extract<63:56>(v6023)
  t681 = extract<55:48>(v6023)
  t682 = extract<47:40>(v6023)
  t683 = extract<39:32>(v6023)
  t684 = extract<31:24>(v6023)
  t685 = extract<23:16>(v6023)
  t686 = extract<15:8>(v6023)
  t687 = extract<63:56>(v6160)
  t688 = extract<55:48>(v6160)
  t689 = extract<47:40>(v6160)
  t690 = extract<39:32>(v6160)
  t691 = extract<31:24>(v6160)
  t692 = extract<23:16>(v6160)
  t693 = extract<15:8>(v6160)
  t694 = extract<63:56>(v6583)
  t695 = extract<55:48>(v6583)
  t696 = extract<47:40>(v6583)
  t697 = extract<39:32>(v6583)
  t698 = extract<31:24>(v6583)
  t699 = extract<23:16>(v6583)
  t700 = extract<15:8>(v6583)
  t701 = extract<63:56>(v7185)
  t702 = extract<55:48>(v7185)
  t703 = extract<47:40>(v7185)
  t704 = extract<39:32>(v7185)
  t705 = extract<31:24>(v7185)
  t706 = extract<23:16>(v7185)
  t707 = extract<15:8>(v7185)
  t708 = extract<63:56>(v7384)
  t709 = extract<55:48>(v7384)
  t710 = extract<47:40>(v7384)
  t711 = extract<39:32>(v7384)
  t712 = extract<31:24>(v7384)
  t713 = extract<23:16>(v7384)
  t714 = extract<15:8>(v7384)
  t715 = extract<31:0>(v7405)
  t716 = (v7407 & 0x6019197)
  t717 = (v7410 + v7410)
  t718 = extract<31:0>((v7405 + v7403))
  t719 = (v7427 & 0xfffffff)
  t720 = -(v7418)
  t721 = (v7440 + extract<31:0>(v7405))
  t722 = (v7449 + 0x6019197)
  t723 = (v7458 & 0xfffffff)
  t724 = (extract<31:0>(v7486) & 0xa8548b6)
  t725 = (v7432 - 0x6019197)
  t726 = (v7467 - v7432)
  t727 = (extract<31:0>(v7477) + extract<31:0>(v7516))
  t728 = extract<31:0>((v7536 + v7544))
  t729 = (v7546 - v7493)
  t730 = (v7551 - extract<31:0>(v7533))
  t731 = (v7546 & 0xfffffff)
  t732 = (v7560 & 0xfffffff)
  t733 = (v7587 - 0x542a45b)
  t734 = (v7535 & 0xfffffff)
  t735 = (v7493 | extract<31:0>(v7533))
  t736 = -(v7663)
  t737 = (v7671 & 0xfffffff)
  t738 = (v7595 - v7587)
  t739 = (((((((v7510 == 1) ? 0x1 : 0x0) & ((v7645 == 1) ? 0x1 : 0x0)) | ((v7632 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7607)) - (((((~(v7698) & ~(v7702)) == 1) ? 0x1 : 0x0) | ((((~(v7527) & ~(v7531)) == 1) ? 0x1 : 0x0) & ((v7685 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7616) & 0x3c))) + 0x1e)
  t740 = zext<?>(v7744)
  t741 = extract<63:56>(v7764)
  t742 = extract<55:48>(v7764)
  t743 = extract<47:40>(v7764)
  t744 = extract<39:32>(v7764)
  t745 = extract<31:24>(v7764)
  t746 = extract<23:16>(v7764)
  t747 = extract<15:8>(v7764)
  t748 = (v4267 & extract<31:0>(v7848))
  t749 = extract<31:0>((v7844 + v7848))
  t750 = (v7858 - v7850)
  t751 = (v7858 & 0xfffffff)
  t752 = (v7863 & 0xfffffff)
  t753 = (v4267 - v7872)
  t754 = (v4314 + extract<31:0>(v7890))
  t755 = (v7916 + extract<31:0>((v4288 + (v4296 * 0x8))))
  t756 = (v7925 + extract<31:0>(v4356))
  t757 = (v7934 + extract<31:0>(v7912))
  t758 = (v7943 & 0xfffffff)
  t759 = (v4373 & extract<31:0>(v7890))
  t760 = (v7880 - v7872)
  t761 = (v7964 + extract<31:0>(v7987))
  t762 = (v7943 - v7989)
  t763 = (v7998 & 0xfffffff)
  t764 = (extract<31:0>(v7890) + extract<31:0>(v7912))
  t765 = (v8040 & 0xfffffff)
  t766 = (v4397 - v7954)
  t767 = (v7989 & 0xfffffff)
  t768 = (v8023 - v7954)
  t769 = (((extract<7:0>(v8033) + extract<7:0>(v4487)) + ((((~(v8067) & ~(v8071)) == 1) ? 0x1 : 0x0) | ((((~(v7906) & ~(v7910)) == 1) ? 0x1 : 0x0) & ((v8054 == 1) ? 0x1 : 0x0)))) - (((((~(v8140) & ~(v8144)) == 1) ? 0x1 : 0x0) | ((((~(v7981) & ~(v7985)) == 1) ? 0x1 : 0x0) & ((v8127 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v4487) & extract<7:0>(v8033))))
  t770 = zext<?>(v8187)
  t771 = extract<63:56>(v8293)
  t772 = extract<55:48>(v8293)
  t773 = extract<47:40>(v8293)
  t774 = extract<39:32>(v8293)
  t775 = extract<31:24>(v8293)
  t776 = extract<23:16>(v8293)
  t777 = extract<15:8>(v8293)
  t778 = extract<63:56>(v8802)
  t779 = extract<55:48>(v8802)
  t780 = extract<47:40>(v8802)
  t781 = extract<39:32>(v8802)
  t782 = extract<31:24>(v8802)
  t783 = extract<23:16>(v8802)
  t784 = extract<15:8>(v8802)
  t785 = extract<63:56>(v8815)
  t786 = extract<55:48>(v8815)
  t787 = extract<47:40>(v8815)
  t788 = extract<39:32>(v8815)
  t789 = extract<31:24>(v8815)
  t790 = extract<23:16>(v8815)
  t791 = extract<15:8>(v8815)
  t792 = extract<63:56>(v7836)
  t793 = extract<55:48>(v7836)
  t794 = extract<47:40>(v7836)
  t795 = extract<39:32>(v7836)
  t796 = extract<31:24>(v7836)
  t797 = extract<23:16>(v7836)
  t798 = extract<15:8>(v7836)
  t799 = extract<63:56>(v8839)
  t800 = extract<55:48>(v8839)
  t801 = extract<47:40>(v8839)
  t802 = extract<39:32>(v8839)
  t803 = extract<31:24>(v8839)
  t804 = extract<23:16>(v8839)
  t805 = extract<15:8>(v8839)
  t806 = extract<63:56>(v8357)
  t807 = extract<55:48>(v8357)
  t808 = extract<47:40>(v8357)
  t809 = extract<39:32>(v8357)
  t810 = extract<31:24>(v8357)
  t811 = extract<23:16>(v8357)
  t812 = extract<15:8>(v8357)
  t813 = extract<63:56>(v8728)
  t814 = extract<55:48>(v8728)
  t815 = extract<47:40>(v8728)
  t816 = extract<39:32>(v8728)
  t817 = extract<31:24>(v8728)
  t818 = extract<23:16>(v8728)
  t819 = extract<15:8>(v8728)
  t820 = ~(extract<7:0>(v5033))
  t821 = zext<?>(v8904)
  t822 = (v8905 & 0x1)
  t823 = extract<63:56>(v9078)
  t824 = extract<55:48>(v9078)
  t825 = extract<47:40>(v9078)
  t826 = extract<39:32>(v9078)
  t827 = extract<31:24>(v9078)
  t828 = extract<23:16>(v9078)
  t829 = extract<15:8>(v9078)
  t830 = extract<63:56>(v9251)
  t831 = extract<55:48>(v9251)
  t832 = extract<47:40>(v9251)
  t833 = extract<39:32>(v9251)
  t834 = extract<31:24>(v9251)
  t835 = extract<23:16>(v9251)
  t836 = extract<15:8>(v9251)
  t837 = extract<63:56>(v9286)
  t838 = extract<55:48>(v9286)
  t839 = extract<47:40>(v9286)
  t840 = extract<39:32>(v9286)
  t841 = extract<31:24>(v9286)
  t842 = extract<23:16>(v9286)
  t843 = extract<15:8>(v9286)
  t844 = extract<63:56>(v9321)
  t845 = extract<55:48>(v9321)
  t846 = extract<47:40>(v9321)
  t847 = extract<39:32>(v9321)
  t848 = extract<31:24>(v9321)
  t849 = extract<23:16>(v9321)
  t850 = extract<15:8>(v9321)
  t851 = extract<63:56>(v9356)
  t852 = extract<55:48>(v9356)
  t853 = extract<47:40>(v9356)
  t854 = extract<39:32>(v9356)
  t855 = extract<31:24>(v9356)
  t856 = extract<23:16>(v9356)
  t857 = extract<15:8>(v9356)
  t858 = extract<63:56>(v9611)
  t859 = extract<55:48>(v9611)
  t860 = extract<47:40>(v9611)
  t861 = extract<39:32>(v9611)
  t862 = extract<31:24>(v9611)
  t863 = extract<23:16>(v9611)
  t864 = extract<15:8>(v9611)
  t865 = extract<63:56>(v9782)
  t866 = extract<55:48>(v9782)
  t867 = extract<47:40>(v9782)
  t868 = extract<39:32>(v9782)
  t869 = extract<31:24>(v9782)
  t870 = extract<23:16>(v9782)
  t871 = extract<15:8>(v9782)
  t872 = extract<63:56>(v9811)
  t873 = extract<55:48>(v9811)
  t874 = extract<47:40>(v9811)
  t875 = extract<39:32>(v9811)
  t876 = extract<31:24>(v9811)
  t877 = extract<23:16>(v9811)
  t878 = extract<15:8>(v9811)
  t879 = extract<63:56>(v10078)
  t880 = extract<55:48>(v10078)
  t881 = extract<47:40>(v10078)
  t882 = extract<39:32>(v10078)
  t883 = extract<31:24>(v10078)
  t884 = extract<23:16>(v10078)
  t885 = extract<15:8>(v10078)
  t886 = extract<63:56>(v10110)
  t887 = extract<55:48>(v10110)
  t888 = extract<47:40>(v10110)
  t889 = extract<39:32>(v10110)
  t890 = extract<31:24>(v10110)
  t891 = extract<23:16>(v10110)
  t892 = extract<15:8>(v10110)
  t893 = extract<63:56>(v10108)
  t894 = extract<55:48>(v10108)
  t895 = extract<47:40>(v10108)
  t896 = extract<39:32>(v10108)
  t897 = extract<31:24>(v10108)
  t898 = extract<23:16>(v10108)
  t899 = extract<15:8>(v10108)
  t900 = extract<7:0>(v10274)
  t901 = (0x2 * extract<7:0>(v10274))
  t902 = (0x3 * extract<7:0>(v10274))
  t903 = (0x4 * extract<7:0>(v10274))
  t904 = (0x5 * extract<7:0>(v10274))
  t905 = (0x6 * extract<7:0>(v10274))
  t906 = (0x7 * extract<7:0>(v10274))
  t907 = (0x8 * extract<7:0>(v10274))
  t908 = (0x9 * extract<7:0>(v10274))
  t909 = (0xa * extract<7:0>(v10274))
  t910 = (0xb * extract<7:0>(v10274))
  t911 = (0xc * extract<7:0>(v10274))
  t912 = (0xd * extract<7:0>(v10274))
  t913 = (0xe * extract<7:0>(v10274))
  t914 = (0xf * extract<7:0>(v10274))
  t915 = (0x10 * extract<7:0>(v10274))
  t916 = (0x11 * extract<7:0>(v10274))
  t917 = (0x12 * extract<7:0>(v10274))
  t918 = (0x13 * extract<7:0>(v10274))
  t919 = (0x14 * extract<7:0>(v10274))
  t920 = (0x15 * extract<7:0>(v10274))
  t921 = (0x16 * extract<7:0>(v10274))
  t922 = (0x17 * extract<7:0>(v10274))
  t923 = (0x18 * extract<7:0>(v10274))
  t924 = (0x19 * extract<7:0>(v10274))
  t925 = (0x1a * extract<7:0>(v10274))
  t926 = (0x1b * extract<7:0>(v10274))
  t927 = (0x1c * extract<7:0>(v10274))
  t928 = (0x1d * extract<7:0>(v10274))
  t929 = (0x1e * extract<7:0>(v10274))
  t930 = (0x1f * extract<7:0>(v10274))
  t931 = (0x20 * extract<7:0>(v10274))
  t932 = (0x21 * extract<7:0>(v10274))
  t933 = (0x22 * extract<7:0>(v10274))
  t934 = (0x23 * extract<7:0>(v10274))
  t935 = (0x24 * extract<7:0>(v10274))
  t936 = (0x25 * extract<7:0>(v10274))
  t937 = (0x26 * extract<7:0>(v10274))
  t938 = (0x27 * extract<7:0>(v10274))
  t939 = (0x28 * extract<7:0>(v10274))
  t940 = (0x29 * extract<7:0>(v10274))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fdd69d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425c134b: mov rbp, rsp
    rbp = v2770;

    // 0x1425c1355: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1425c13b1: mov rdi, rcx
    rdi = v2885;

    // 0x1425c13bb: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1425c13da: mov rax, r9
    rax = v2913;

    // 0x1425c13ed: mov rsi, r12
    rsi = v2673;

    // 0x1425c13f0: or r8, rdi
    r8 = v2855;

    // 0x1425c13f3: imul rdx, r8
    rdx = v2933;

    // 0x1425c1425: add rdx, qword ptr [r12 + 0xf0]
    rdx = v3000;

    // 0x1425c1434: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1425c143f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1425c144b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1425c1463: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1425c146f: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x1425c147e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1425c148d: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1425c149c: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1425c14ab: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x1425c14ba: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1425c14c9: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1425c14d8: mov r12, qword ptr [r12 + 0x158]
    r12 = v2059;

    // 0x1425c1503: mov rdx, qword ptr [rsi + 0x170]
    rdx = v2049;

    // 0x1425c152c: mov rdx, r9
    rdx = v2913;

    // 0x1425c153f: imul rsi, r8
    rsi = v3280;

    // 0x1425c1564: mov rdx, r9
    rdx = v2913;

    // 0x1425c1577: imul rsi, r8
    rsi = v3342;

    // 0x1425c159c: mov rdx, r9
    rdx = v2913;

    // 0x1425c15af: imul rsi, r8
    rsi = v3404;

    // 0x1425c15d4: mov rdx, r9
    rdx = v2913;

    // 0x1425c15e7: imul rsi, r8
    rsi = v3466;

    // 0x1425c160c: mov rdx, r9
    rdx = v2913;

    // 0x1425c161f: imul rsi, r8
    rsi = v3528;

    // 0x1425c1644: mov rdx, r9
    rdx = v2913;

    // 0x1425c1657: imul rsi, r8
    rsi = v3590;

    // 0x1425c166b: mov rax, qword ptr [rbp - 0xa8]
    rax = v3168;

    // 0x1425c1683: mov rdx, r9
    rdx = v2913;

    // 0x1425c1686: mov r12, r9
    r12 = v2913;

    // 0x1425c169d: imul rsi, r8
    rsi = v3667;

    // 0x1425c16b8: mov rax, qword ptr [rbp - 0xf8]
    rax = v3181;

    // 0x1425c1710: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3116;

    // 0x1425c172e: imul rcx, r8
    rcx = v3833;

    // 0x1425c1732: mov r11, r8
    r11 = v2943;

    // 0x1425c174d: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3129;

    // 0x1425c1754: mov rsi, r10
    rsi = v3887;

    // 0x1425c1757: xor rsi, rax
    rsi = t1;

    // 0x1425c175a: imul rsi, rax
    rsi = t2;

    // 0x1425c175e: mov rcx, rsi
    rcx = v3898;

    // 0x1425c1761: shr rcx, 0x3c
    rcx = t3;

    // 0x1425c1765: mov rdx, rsi
    rdx = v3898;

    // 0x1425c1768: shr rdx, 0x20
    rdx = t4;

    // 0x1425c176c: shr rdx, cl
    rdx = t5;

    // 0x1425c1779: mov r8, r10
    r8 = v3887;

    // 0x1425c177c: xor r8, rdi
    r8 = t6;

    // 0x1425c177f: imul r8, rdi
    r8 = t7;

    // 0x1425c1783: mov rcx, r8
    rcx = v3938;

    // 0x1425c1786: shr rcx, 0x3c
    rcx = t8;

    // 0x1425c178a: mov r9, r8
    r9 = v3938;

    // 0x1425c178d: shr r9, 0x20
    r9 = t9;

    // 0x1425c1791: shr r9, cl
    r9 = t10;

    // 0x1425c1794: xor rdx, rsi
    rdx = t11;

    // 0x1425c1797: imul rdx, rax
    rdx = t12;

    // 0x1425c179b: xor r9, r8
    r9 = t13;

    // 0x1425c179e: imul r9, rdi
    r9 = t14;

    // 0x1425c17a2: xor rdx, r9
    rdx = t15;

    // 0x1425c17af: xor rax, rdx
    rax = t16;

    // 0x1425c17bc: mov rsi, r10
    rsi = v3887;

    // 0x1425c17bf: xor rsi, rdx
    rsi = t17;

    // 0x1425c17c2: imul rsi, rdx
    rsi = t18;

    // 0x1425c17c6: mov rcx, rsi
    rcx = v4016;

    // 0x1425c17c9: shr rcx, 0x3c
    rcx = t19;

    // 0x1425c17cd: mov rdi, rsi
    rdi = v4016;

    // 0x1425c17d0: shr rdi, 0x20
    rdi = t20;

    // 0x1425c17d4: shr rdi, cl
    rdi = t21;

    // 0x1425c17d7: xor rdi, rsi
    rdi = t22;

    // 0x1425c17da: imul rdi, rdx
    rdi = t23;

    // 0x1425c17de: xor rdi, r9
    rdi = t24;

    // 0x1425c17ef: xor rdx, rdi
    rdx = t25;

    // 0x1425c17fc: mov rdi, r10
    rdi = v3887;

    // 0x1425c17ff: xor rdi, rsi
    rdi = t26;

    // 0x1425c1802: imul rdi, rsi
    rdi = t27;

    // 0x1425c1806: mov rcx, rdi
    rcx = v4094;

    // 0x1425c1809: shr rcx, 0x3c
    rcx = t28;

    // 0x1425c180d: mov r8, rdi
    r8 = v4094;

    // 0x1425c1810: shr r8, 0x20
    r8 = t29;

    // 0x1425c1814: shr r8, cl
    r8 = t30;

    // 0x1425c1817: or rdx, rax
    rdx = t31;

    // 0x1425c181a: xor r8, rdi
    r8 = t32;

    // 0x1425c181d: imul r8, rsi
    r8 = t33;

    // 0x1425c1821: xor r8, r9
    r8 = t34;

    // 0x1425c182e: xor rbx, r8
    rbx = t35;

    // 0x1425c1831: or rbx, rdx
    rbx = t36;

    // 0x1425c1834: mov rax, qword ptr [rbp - 0x10]
    rax = v2981;

    // 0x1425c183b: imul rax, r11
    rax = v4166;

    // 0x1425c185b: mov r12, r13
    r12 = v4209;

    // 0x1425c1873: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3233;

    // 0x1425c187a: mov r10d, r15d
    r10 = t37;

    // 0x1425c187d: and r10d, edx
    r10 = t38;

    // 0x1425c1880: shl r10d, 3
    r10 = t39;

    // 0x1425c1889: mov eax, r15d
    rax = t40;

    // 0x1425c188c: and eax, ecx
    rax = t41;

    // 0x1425c188e: lea r11d, [r10 + rax*8]
    r11 = t42;

    // 0x1425c1892: mov rax, r15
    rax = v4233;

    // 0x1425c1895: shr rax, 0x1c
    rax = t43;

    // 0x1425c1899: and edx, eax
    rdx = t44;

    // 0x1425c189b: shl edx, 3
    rdx = t45;

    // 0x1425c189e: and ecx, eax
    rcx = t46;

    // 0x1425c18a0: mov r9d, r15d
    r9 = t47;

    // 0x1425c18a3: shr r9d, 0x19
    r9 = t48;

    // 0x1425c18a7: and r9d, 7
    r9 = t49;

    // 0x1425c18ab: mov rdi, r9
    rdi = v4315;

    // 0x1425c18c5: seta r9b
    r9 = t50;

    // 0x1425c18d0: lea ecx, [rdx + rcx*8]
    rcx = t51;

    // 0x1425c18d3: lea esi, [rdi + rcx]
    rsi = t52;

    // 0x1425c18d6: mov rdi, rcx
    rdi = v4366;

    // 0x1425c18d9: add esi, r9d
    rsi = t53;

    // 0x1425c18e9: mov ecx, esi
    rcx = t53;

    // 0x1425c18eb: and ecx, r9d
    rcx = t54;

    // 0x1425c18ee: mov r14d, ecx
    r14 = t54;

    // 0x1425c18f7: mov rcx, rsi
    rcx = v4374;

    // 0x1425c18fa: shl rcx, 0x1c
    rcx = t55;

    // 0x1425c18fe: shr eax, 0x19
    rax = t56;

    // 0x1425c1901: and eax, 7
    rax = t57;

    // 0x1425c1904: mov r10, r15
    r10 = v4233;

    // 0x1425c1907: shr r10, 0x38
    r10 = t58;

    // 0x1425c1917: seta r9b
    r9 = t59;

    // 0x1425c191b: lea eax, [rax + r10*8]
    rax = t60;

    // 0x1425c1922: adc r9d, eax
    r9 = t61;

    // 0x1425c192c: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3731;

    // 0x1425c1933: mov rax, qword ptr [rbp - 0x40]
    rax = v3761;

    // 0x1425c1937: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4174;

    // 0x1425c193f: lea rax, [r11 + rcx]
    rax = t62;

    // 0x1425c194d: and r15, rax
    r15 = t63;

    // 0x1425c1950: mov rax, r9
    rax = v4488;

    // 0x1425c1953: shl rax, 0x38
    rax = t64;

    // 0x1425c1957: or r15, rax
    r15 = t65;

    // 0x1425c1964: mov rdx, r15
    rdx = v4544;

    // 0x1425c1967: xor rdx, r9
    rdx = t66;

    // 0x1425c196a: imul rdx, r9
    rdx = t67;

    // 0x1425c196e: mov rcx, rdx
    rcx = v4562;

    // 0x1425c1971: shr rcx, 0x3c
    rcx = t68;

    // 0x1425c1975: mov rax, rdx
    rax = v4562;

    // 0x1425c1978: shr rax, 0x20
    rax = t69;

    // 0x1425c197c: shr rax, cl
    rax = t70;

    // 0x1425c197f: xor rax, rdx
    rax = t71;

    // 0x1425c198c: mov r10, r15
    r10 = v4544;

    // 0x1425c198f: xor r10, rdx
    r10 = t72;

    // 0x1425c1992: imul r10, rdx
    r10 = t73;

    // 0x1425c1996: mov rcx, r10
    rcx = v4609;

    // 0x1425c1999: shr rcx, 0x3c
    rcx = t74;

    // 0x1425c199d: mov r11, r10
    r11 = v4609;

    // 0x1425c19a0: shr r11, 0x20
    r11 = t75;

    // 0x1425c19a4: shr r11, cl
    r11 = t76;

    // 0x1425c19a7: imul rax, r9
    rax = t77;

    // 0x1425c19ab: xor r11, r10
    r11 = t78;

    // 0x1425c19ae: imul r11, rdx
    r11 = t79;

    // 0x1425c19b2: xor rax, r11
    rax = t80;

    // 0x1425c19bf: xor r9, rax
    r9 = t81;

    // 0x1425c19c2: or r9, rbx
    r9 = t82;

    // 0x1425c19cf: mov rdx, r15
    rdx = v4544;

    // 0x1425c19d2: xor rdx, rax
    rdx = t83;

    // 0x1425c19d5: imul rdx, rax
    rdx = t84;

    // 0x1425c19d9: mov rcx, rdx
    rcx = v4687;

    // 0x1425c19dc: shr rcx, 0x3c
    rcx = t85;

    // 0x1425c19e0: mov rdi, rdx
    rdi = v4687;

    // 0x1425c19e3: shr rdi, 0x20
    rdi = t86;

    // 0x1425c19e7: shr rdi, cl
    rdi = t87;

    // 0x1425c19ea: xor rdi, rdx
    rdi = t88;

    // 0x1425c19ed: imul rdi, rax
    rdi = t89;

    // 0x1425c19f1: xor rdi, r11
    rdi = t90;

    // 0x1425c19fe: xor rcx, rdi
    rcx = t91;

    // 0x1425c1a03: or rcx, r9
    rcx = t92;

    // 0x1425c1a06: sete al
    rax = t93;

    // 0x1425c1a13: mov rdi, r15
    rdi = v4544;

    // 0x1425c1a16: xor rdi, rdx
    rdi = t94;

    // 0x1425c1a19: imul rdi, rdx
    rdi = t95;

    // 0x1425c1a1d: mov rcx, rdi
    rcx = v4770;

    // 0x1425c1a20: shr rcx, 0x3c
    rcx = t96;

    // 0x1425c1a24: mov r9, rdi
    r9 = v4770;

    // 0x1425c1a27: shr r9, 0x20
    r9 = t97;

    // 0x1425c1a2b: shr r9, cl
    r9 = t98;

    // 0x1425c1a38: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3866;

    // 0x1425c1a40: xor r9, rdi
    r9 = t99;

    // 0x1425c1a43: imul r9, rdx
    r9 = t100;

    // 0x1425c1a47: xor r9, r11
    r9 = t101;

    // 0x1425c1a5c: sete cl
    rcx = t102;

    // 0x1425c1a5f: and ecx, eax
    rcx = t103;

    // 0x1425c1a65: imul rax, rcx
    rax = t104;

    // 0x1425c1a69: mov rdx, rcx
    rdx = v4847;

    // 0x1425c1a6c: mov r9, qword ptr [rbp - 0x60]
    r9 = v3804;

    // 0x1425c1a73: sub r8, rax
    r8 = t105;

    // 0x1425c1a76: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3116;

    // 0x1425c1a7d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4191;

    // 0x1425c1a84: add rsi, rax
    rsi = t106;

    // 0x1425c1a87: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2943;

    // 0x1425c1a8b: imul r8, rdi
    r8 = v4872;

    // 0x1425c1a8f: add rsi, r8
    rsi = t107;

    // 0x1425c1aa0: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x1425c1aba: imul r12, rdx
    r12 = t108;

    // 0x1425c1abe: mov r9, rdx
    r9 = v4860;

    // 0x1425c1ac5: sub rax, r12
    rax = t109;

    // 0x1425c1ac8: imul rax, rdi
    rax = v4979;

    // 0x1425c1acf: mov rdi, rcx
    rdi = v4880;

    // 0x1425c1ad2: add r14, r12
    r14 = t110;

    // 0x1425c1ad5: add r14, rax
    r14 = t111;

    // 0x1425c1ae5: mov r12, rsi
    r12 = v4927;

    // 0x1425c1ae8: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3168;

    // 0x1425c1aef: mov eax, r10d
    rax = t112;

    // 0x1425c1af2: shr eax, 0x1f
    rax = t113;

    // 0x1425c1af5: mov rdx, rax
    rdx = v5034;

    // 0x1425c1afc: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2900;

    // 0x1425c1b17: imul rcx, rdx
    rcx = t114;

    // 0x1425c1b22: imul r13, r9
    r13 = t115;

    // 0x1425c1b26: mov rdx, rax
    rdx = v5066;

    // 0x1425c1b29: sub rdx, rcx
    rdx = t116;

    // 0x1425c1b2c: add rdx, r13
    rdx = t117;

    // 0x1425c1b2f: add rdx, -0xc0
    rdx = t118;

    // 0x1425c1b3a: sub rax, rcx
    rax = t119;

    // 0x1425c1b40: add r8, rcx
    r8 = t120;

    // 0x1425c1b43: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2825;

    // 0x1425c1b4b: sub rax, rdx
    rax = v5126;

    // 0x1425c1b4e: add r8, rdx
    r8 = v5142;

    // 0x1425c1b51: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2885;

    // 0x1425c1b5c: add r8, rax
    r8 = v5164;

    // 0x1425c1b7d: mov r13, r12
    r13 = v5026;

    // 0x1425c1ba4: add rcx, rdx
    rcx = v5245;

    // 0x1425c1bb5: mov r9, qword ptr [rbp - 0x88]
    r9 = v3077;

    // 0x1425c1bbc: mov rsi, r9
    rsi = v5278;

    // 0x1425c1bc6: mov rcx, rsi
    rcx = v5289;

    // 0x1425c1bcd: mov rax, rsi
    rax = v5289;

    // 0x1425c1be1: mov r8, r9
    r8 = v5278;

    // 0x1425c1be4: mov r12, r9
    r12 = v5278;

    // 0x1425c1bee: mov rcx, r8
    rcx = v5331;

    // 0x1425c1bf5: mov r9, r8
    r9 = v5331;

    // 0x1425c1c1d: mov r8, rcx
    r8 = v5391;

    // 0x1425c1c31: mov rsi, r12
    rsi = v5322;

    // 0x1425c1c3b: mov rcx, rsi
    rcx = v5422;

    // 0x1425c1c42: mov rdi, rsi
    rdi = v5422;

    // 0x1425c1c7c: mov rdi, r12
    rdi = v5322;

    // 0x1425c1c86: mov rcx, rdi
    rcx = v5516;

    // 0x1425c1c8d: mov r8, rdi
    r8 = v5516;

    // 0x1425c1ca1: mov r9, qword ptr [rbp - 0x18]
    r9 = v4906;

    // 0x1425c1ca5: mov rcx, qword ptr [rcx + r9]
    rcx = v4507;

    // 0x1425c1cd5: mov rdx, rcx
    rdx = v5604;

    // 0x1425c1ce2: mov rsi, qword ptr [rcx + r14]
    rsi = v4507;

    // 0x1425c1ce6: mov r9, qword ptr [rbp - 0x48]
    r9 = v5034;

    // 0x1425c1cea: mov r14, r9
    r14 = v5617;

    // 0x1425c1ced: or r14, rdx
    r14 = v5619;

    // 0x1425c1cf4: mov rdi, rdx
    rdi = v5611;

    // 0x1425c1d12: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3233;

    // 0x1425c1d19: sub rdx, rcx
    rdx = t121;

    // 0x1425c1d2d: add rdx, r8
    rdx = t122;

    // 0x1425c1d30: imul rdx, r14
    rdx = t123;

    // 0x1425c1d3b: sub r8, rdx
    r8 = t124;

    // 0x1425c1d45: sub r8, rcx
    r8 = t125;

    // 0x1425c1d4f: add rsi, r8
    rsi = t126;

    // 0x1425c1d60: sub r10, rcx
    r10 = t127;

    // 0x1425c1da7: mov rsi, r12
    rsi = v5322;

    // 0x1425c1db1: mov rcx, rsi
    rcx = v5878;

    // 0x1425c1db8: mov r8, rsi
    r8 = v5878;

    // 0x1425c1dee: sub r14, rax
    r14 = v5950;

    // 0x1425c1dfb: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3129;

    // 0x1425c1e02: xor rdi, rdx
    rdi = t128;

    // 0x1425c1e05: imul rdi, rdx
    rdi = t129;

    // 0x1425c1e09: mov rcx, rdi
    rcx = v5971;

    // 0x1425c1e0c: shr rcx, 0x3c
    rcx = t130;

    // 0x1425c1e10: mov r8, rdi
    r8 = v5971;

    // 0x1425c1e13: shr r8, 0x20
    r8 = t131;

    // 0x1425c1e17: shr r8, cl
    r8 = t132;

    // 0x1425c1e1a: imul r14, r9
    r14 = t133;

    // 0x1425c1e1e: add r14, rax
    r14 = v6000;

    // 0x1425c1e21: xor r8, rdi
    r8 = t134;

    // 0x1425c1e24: imul r8, rdx
    r8 = t135;

    // 0x1425c1e28: xor r8, qword ptr [rbp - 0x28]
    r8 = t136;

    // 0x1425c1e2c: mov rdi, r8
    rdi = v6023;

    // 0x1425c1e40: xor r15, rax
    r15 = t137;

    // 0x1425c1e43: imul r15, rax
    r15 = t138;

    // 0x1425c1e47: mov rcx, r15
    rcx = v6052;

    // 0x1425c1e4a: shr rcx, 0x3c
    rcx = t139;

    // 0x1425c1e4e: mov rdx, r15
    rdx = v6052;

    // 0x1425c1e51: shr rdx, 0x20
    rdx = t140;

    // 0x1425c1e55: shr rdx, cl
    rdx = t141;

    // 0x1425c1e58: xor rdx, r15
    rdx = t142;

    // 0x1425c1e5b: imul rdx, rax
    rdx = t143;

    // 0x1425c1e5f: xor rdx, r11
    rdx = t144;

    // 0x1425c1e62: mov r8, rdx
    r8 = v6092;

    // 0x1425c1e65: mov r11, r13
    r11 = v5215;

    // 0x1425c1e6b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2825;

    // 0x1425c1e7f: sub r10, r14
    r10 = t145;

    // 0x1425c1e89: mov rsi, r13
    rsi = v5215;

    // 0x1425c1e95: mov r9, r8
    r9 = v6099;

    // 0x1425c1ea2: mov r8, rdi
    r8 = v6030;

    // 0x1425c1ea5: sub r8, r14
    r8 = t146;

    // 0x1425c1ea8: sub r8, r10
    r8 = v6177;

    // 0x1425c1eb5: add rax, r9
    rax = t147;

    // 0x1425c1ec2: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3064;

    // 0x1425c1ec9: mov r11, r13
    r11 = v6205;

    // 0x1425c1ecc: xor r11, r9
    r11 = t148;

    // 0x1425c1ecf: imul r11, r9
    r11 = t149;

    // 0x1425c1ed3: mov rcx, r11
    rcx = v6216;

    // 0x1425c1ed6: shr rcx, 0x3c
    rcx = t150;

    // 0x1425c1eda: mov rdi, r11
    rdi = v6216;

    // 0x1425c1edd: shr rdi, 0x20
    rdi = t151;

    // 0x1425c1ee1: shr rdi, cl
    rdi = t152;

    // 0x1425c1ee4: add rax, r8
    rax = t153;

    // 0x1425c1ee7: xor rdi, r11
    rdi = t154;

    // 0x1425c1eea: imul rdi, r9
    rdi = t155;

    // 0x1425c1ef8: mov r9, r13
    r9 = v6205;

    // 0x1425c1efb: xor r9, r8
    r9 = t156;

    // 0x1425c1efe: imul r9, r8
    r9 = t157;

    // 0x1425c1f02: mov rcx, r9
    rcx = v6275;

    // 0x1425c1f05: shr rcx, 0x3c
    rcx = t158;

    // 0x1425c1f09: mov r11, r9
    r11 = v6275;

    // 0x1425c1f0c: shr r11, 0x20
    r11 = t159;

    // 0x1425c1f10: shr r11, cl
    r11 = t160;

    // 0x1425c1f13: xor r11, r9
    r11 = t161;

    // 0x1425c1f16: imul r11, r8
    r11 = t162;

    // 0x1425c1f1a: xor r11, rdi
    r11 = t163;

    // 0x1425c1f27: xor r8, r11
    r8 = t164;

    // 0x1425c1f34: mov rbx, r13
    rbx = v6205;

    // 0x1425c1f37: xor rbx, r11
    rbx = t165;

    // 0x1425c1f3a: imul rbx, r11
    rbx = t166;

    // 0x1425c1f3e: mov rcx, rbx
    rcx = v6342;

    // 0x1425c1f41: shr rcx, 0x3c
    rcx = t167;

    // 0x1425c1f45: mov r9, rbx
    r9 = v6342;

    // 0x1425c1f48: shr r9, 0x20
    r9 = t168;

    // 0x1425c1f4c: shr r9, cl
    r9 = t169;

    // 0x1425c1f4f: xor r9, rbx
    r9 = t170;

    // 0x1425c1f52: imul r9, r11
    r9 = t171;

    // 0x1425c1f56: xor r9, rdi
    r9 = t172;

    // 0x1425c1f63: mov rbx, r13
    rbx = v6205;

    // 0x1425c1f66: xor rbx, r11
    rbx = t173;

    // 0x1425c1f69: imul rbx, r11
    rbx = t174;

    // 0x1425c1f6d: mov rcx, rbx
    rcx = v6400;

    // 0x1425c1f70: shr rcx, 0x3c
    rcx = t175;

    // 0x1425c1f74: mov r15, rbx
    r15 = v6400;

    // 0x1425c1f77: shr r15, 0x20
    r15 = t176;

    // 0x1425c1f7b: shr r15, cl
    r15 = t177;

    // 0x1425c1f88: xor rcx, r9
    rcx = t178;

    // 0x1425c1f8b: or rcx, r8
    rcx = t179;

    // 0x1425c1f8e: xor r15, rbx
    r15 = t180;

    // 0x1425c1f91: imul r15, r11
    r15 = t181;

    // 0x1425c1f95: xor r15, rdi
    r15 = t182;

    // 0x1425c1fa2: xor r8, r15
    r8 = t183;

    // 0x1425c1fa5: mov r9, qword ptr [rbp - 0x10]
    r9 = v4860;

    // 0x1425c1fb7: or r8, rcx
    r8 = t184;

    // 0x1425c1fba: sete r9b
    r9 = t185;

    // 0x1425c1fbe: mov r11, r9
    r11 = v6510;

    // 0x1425c1fcb: mov r9, r13
    r9 = v6205;

    // 0x1425c1fce: xor r9, r8
    r9 = t186;

    // 0x1425c1fd1: imul r9, r8
    r9 = t187;

    // 0x1425c1fd5: mov rcx, r9
    rcx = v6525;

    // 0x1425c1fd8: shr rcx, 0x3c
    rcx = t188;

    // 0x1425c1fdc: mov rbx, r9
    rbx = v6525;

    // 0x1425c1fdf: shr rbx, 0x20
    rbx = t189;

    // 0x1425c1fe3: shr rbx, cl
    rbx = t190;

    // 0x1425c1fed: xor rbx, r9
    rbx = t191;

    // 0x1425c1ff0: imul rbx, r8
    rbx = t192;

    // 0x1425c1ff4: xor rbx, rdi
    rbx = t193;

    // 0x1425c1ffe: mov rcx, rbx
    rcx = v6583;

    // 0x1425c2001: sub rcx, r14
    rcx = t194;

    // 0x1425c2008: sub rcx, r10
    rcx = v6603;

    // 0x1425c200b: sub rcx, rax
    rcx = v6622;

    // 0x1425c2018: add rdi, rcx
    rdi = t195;

    // 0x1425c2025: mov rbx, r12
    rbx = v5322;

    // 0x1425c202f: mov rcx, rbx
    rcx = v6659;

    // 0x1425c2036: mov r8, rbx
    r8 = v6659;

    // 0x1425c204d: mov r15, r12
    r15 = v5322;

    // 0x1425c2050: mov rdx, r12
    rdx = v5322;

    // 0x1425c205a: mov rcx, r15
    rcx = v6708;

    // 0x1425c2061: mov r12, r15
    r12 = v6708;

    // 0x1425c207a: mov r11, qword ptr [rbp - 0x98]
    r11 = v2885;

    // 0x1425c208b: add rbx, r14
    rbx = v6004;

    // 0x1425c208e: add rbx, rdi
    rbx = v6769;

    // 0x1425c209b: sub rsi, rbx
    rsi = t196;

    // 0x1425c20cb: mov r15, rdx
    r15 = v6699;

    // 0x1425c20d5: mov rcx, r15
    rcx = v6855;

    // 0x1425c20dc: mov r12, r15
    r12 = v6855;

    // 0x1425c210f: mov r15, rdx
    r15 = v6699;

    // 0x1425c2119: mov rcx, r15
    rcx = v6929;

    // 0x1425c2120: mov r12, r15
    r12 = v6929;

    // 0x1425c2153: mov r12, rdx
    r12 = v6699;

    // 0x1425c215d: mov rcx, r12
    rcx = v7003;

    // 0x1425c2164: mov r15, r12
    r15 = v7003;

    // 0x1425c2178: mov r13, qword ptr [rbp - 0x38]
    r13 = v5178;

    // 0x1425c217c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5257;

    // 0x1425c218e: sub r15, r14
    r15 = t197;

    // 0x1425c2191: sub r15, qword ptr [rbp - 0x70]
    r15 = v7067;

    // 0x1425c2195: sub r15, rax
    r15 = v7075;

    // 0x1425c2198: sub r15, rdi
    r15 = v7083;

    // 0x1425c219b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6808;

    // 0x1425c219f: sub r15, rcx
    r15 = v7091;

    // 0x1425c21ac: add rax, r15
    rax = t198;

    // 0x1425c21af: add rbx, qword ptr [rbp - 0x100]
    rbx = t199;

    // 0x1425c21b6: add rbx, rcx
    rbx = v7119;

    // 0x1425c21c3: add rdx, rbx
    rdx = t200;

    // 0x1425c21d8: mov rdi, rcx
    rdi = v7161;

    // 0x1425c21e2: add rdx, rax
    rdx = v7137;

    // 0x1425c21e9: mov rax, qword ptr [rbp - 0x68]
    rax = v2792;

    // 0x1425c21f5: mov rax, qword ptr [rbp - 0x50]
    rax = v5549;

    // 0x1425c21fc: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3051;

    // 0x1425c2203: mov r9, rdx
    r9 = v7232;

    // 0x1425c2206: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3142;

    // 0x1425c220d: sub r9, rcx
    r9 = t201;

    // 0x1425c2210: mov r8, qword ptr [rbp - 0x80]
    r8 = v5621;

    // 0x1425c2214: imul r8, r9
    r8 = t202;

    // 0x1425c2218: add rcx, r8
    rcx = t203;

    // 0x1425c221b: sub rax, rcx
    rax = t204;

    // 0x1425c221e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6107;

    // 0x1425c2230: imul rsi, rdx
    rsi = t205;

    // 0x1425c2234: sub rsi, rcx
    rsi = t206;

    // 0x1425c2237: add rcx, rax
    rcx = v7252;

    // 0x1425c223a: sub rsi, rax
    rsi = v7280;

    // 0x1425c223d: add rax, r8
    rax = v7248;

    // 0x1425c2240: sub r9, rax
    r9 = t207;

    // 0x1425c2243: mov r13, qword ptr [rbp - 0x10]
    r13 = v6474;

    // 0x1425c224b: add rcx, rsi
    rcx = v7288;

    // 0x1425c224e: sub r9, rsi
    r9 = v7312;

    // 0x1425c2251: mov rdx, rdi
    rdx = v7172;

    // 0x1425c2254: or rdx, qword ptr [rbp - 0x40]
    rdx = v6795;

    // 0x1425c225c: or rdx, qword ptr [rbp - 0x18]
    rdx = v6554;

    // 0x1425c2268: add r9, rcx
    r9 = v7326;

    // 0x1425c2274: mov rax, qword ptr [rbp - 0xa0]
    rax = v3064;

    // 0x1425c227b: mov esi, eax
    rsi = t208;

    // 0x1425c227d: and esi, ecx
    rsi = t209;

    // 0x1425c227f: add esi, esi
    rsi = t210;

    // 0x1425c2281: lea r10d, [rax + rcx]
    r10 = t211;

    // 0x1425c228a: and r10d, edi
    r10 = t212;

    // 0x1425c228d: neg esi
    rsi = t213;

    // 0x1425c228f: add esi, eax
    rsi = t214;

    // 0x1425c2291: add esi, 0x6019197
    rsi = t215;

    // 0x1425c2297: and esi, edi
    rsi = t216;

    // 0x1425c2299: mov r9, rax
    r9 = v7405;

    // 0x1425c229c: shr r9, 0x1c
    r9 = t217;

    // 0x1425c22a0: mov r8, rax
    r8 = v7405;

    // 0x1425c22a3: shr r8, 0x1b
    r8 = t218;

    // 0x1425c22a7: and r8d, 0xa8548b6
    r8 = t219;

    // 0x1425c22b3: setb dil
    rdi = t220;

    // 0x1425c22bc: seta bl
    rbx = t221;

    // 0x1425c22bf: add r9d, edi
    r9 = t222;

    // 0x1425c22c8: lea r14d, [r9 + r15]
    r14 = t223;

    // 0x1425c22cc: mov r10d, r14d
    r10 = t223;

    // 0x1425c22cf: sub r14d, r8d
    r14 = t224;

    // 0x1425c22d2: sub r14d, ebx
    r14 = t225;

    // 0x1425c22d5: mov ecx, r14d
    rcx = t225;

    // 0x1425c22d8: shl r14, 0x1c
    r14 = t226;

    // 0x1425c22dc: or rsi, r14
    rsi = t227;

    // 0x1425c22e4: and r10d, edx
    r10 = t228;

    // 0x1425c22e7: and ecx, edx
    rcx = t229;

    // 0x1425c22ef: mov r14, rax
    r14 = v7405;

    // 0x1425c22f2: shr r14, 0x38
    r14 = t230;

    // 0x1425c22f6: mov r12, rax
    r12 = v7405;

    // 0x1425c22f9: shr r12, 0x37
    r12 = t231;

    // 0x1425c22fd: and r12b, 0x3c
    r12 = t232;

    // 0x1425c2304: setb r15b
    r15 = t233;

    // 0x1425c230f: sete r9b
    r9 = t234;

    // 0x1425c2313: and dil, r9b
    rdi = t235;

    // 0x1425c2316: or dil, r15b
    rdi = t236;

    // 0x1425c2319: or r8d, ebx
    r8 = t237;

    // 0x1425c231c: neg r8d
    r8 = t238;

    // 0x1425c2326: sete r8b
    r8 = t239;

    // 0x1425c232a: and bl, r8b
    rbx = t240;

    // 0x1425c2330: seta cl
    rcx = t241;

    // 0x1425c2333: or cl, bl
    rcx = t242;

    // 0x1425c2335: or cl, r12b
    rcx = t243;

    // 0x1425c2338: add dil, r14b
    rdi = t244;

    // 0x1425c233b: sub dil, cl
    rdi = t245;

    // 0x1425c233e: add dil, 0x1e
    rdi = t246;

    // 0x1425c2342: movzx ecx, dil
    rcx = t247;

    // 0x1425c2346: shl rcx, 0x38
    rcx = t248;

    // 0x1425c2354: and rsi, rdx
    rsi = t249;

    // 0x1425c2357: or rsi, rcx
    rsi = t250;

    // 0x1425c235e: mov rcx, rsi
    rcx = v7764;

    // 0x1425c2361: sub rcx, rax
    rcx = t251;

    // 0x1425c2373: imul r14, rax
    r14 = t252;

    // 0x1425c2377: sub r14, rcx
    r14 = v7798;

    // 0x1425c237e: add r14, rcx
    r14 = v7792;

    // 0x1425c2381: lea rcx, [r14 + rax]
    rcx = v7405;

    // 0x1425c238d: add r14, rcx
    r14 = v7822;

    // 0x1425c2390: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4268;

    // 0x1425c2397: mov ecx, edx
    rcx = t42;

    // 0x1425c2399: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3129;

    // 0x1425c23a0: and ecx, r15d
    rcx = t253;

    // 0x1425c23a3: lea r8d, [rdx + r15]
    r8 = t254;

    // 0x1425c23a7: mov r12d, r8d
    r12 = t254;

    // 0x1425c23aa: sub r8d, ecx
    r8 = t255;

    // 0x1425c23ad: and r12d, r11d
    r12 = t256;

    // 0x1425c23b0: and r8d, r11d
    r8 = t257;

    // 0x1425c23b3: mov r10, r15
    r10 = v7848;

    // 0x1425c23b6: shr r10, 0x1c
    r10 = t258;

    // 0x1425c23bf: seta dil
    rdi = t259;

    // 0x1425c23c3: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4315;

    // 0x1425c23ca: add ecx, r10d
    rcx = t260;

    // 0x1425c23cd: add ecx, dword ptr [rbp - 0x150]
    rcx = t261;

    // 0x1425c23d3: add ecx, dword ptr [rbp - 0xcc]
    rcx = t262;

    // 0x1425c23d9: add ecx, edi
    rcx = t263;

    // 0x1425c23db: mov ebx, ecx
    rbx = t263;

    // 0x1425c23dd: and ebx, r11d
    rbx = t264;

    // 0x1425c23e0: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4374;

    // 0x1425c23e7: and edx, r10d
    rdx = t265;

    // 0x1425c23f0: seta r9b
    r9 = t266;

    // 0x1425c23f4: add edx, r9d
    rdx = t267;

    // 0x1425c23f7: sub ecx, edx
    rcx = t268;

    // 0x1425c23f9: mov r12d, ecx
    r12 = t268;

    // 0x1425c23fc: shl rcx, 0x1c
    rcx = t269;

    // 0x1425c2400: or r8, rcx
    r8 = t270;

    // 0x1425c2403: and r12d, r11d
    r12 = t271;

    // 0x1425c2406: mov rcx, r15
    rcx = v7848;

    // 0x1425c2409: shr rcx, 0x38
    rcx = t272;

    // 0x1425c240d: add r10d, edi
    r10 = t273;

    // 0x1425c2417: sete r10b
    r10 = t274;

    // 0x1425c241b: and dil, r10b
    rdi = t275;

    // 0x1425c2431: seta r10b
    r10 = t276;

    // 0x1425c243c: mov r13, qword ptr [rbp - 0x118]
    r13 = v5785;

    // 0x1425c2449: or r10b, dil
    r10 = t277;

    // 0x1425c244c: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4488;

    // 0x1425c2453: mov edi, esi
    rdi = t61;

    // 0x1425c2455: and dil, cl
    rdi = t278;

    // 0x1425c245e: sete r13b
    r13 = t279;

    // 0x1425c2462: and r9b, r13b
    r9 = t280;

    // 0x1425c2468: seta bl
    rbx = t281;

    // 0x1425c246b: or bl, r9b
    rbx = t282;

    // 0x1425c246e: add cl, sil
    rcx = t283;

    // 0x1425c2471: add bl, dil
    rbx = t284;

    // 0x1425c2474: add cl, r10b
    rcx = t285;

    // 0x1425c2477: sub cl, bl
    rcx = t286;

    // 0x1425c2479: movzx ecx, cl
    rcx = t287;

    // 0x1425c247c: shl rcx, 0x38
    rcx = t288;

    // 0x1425c248a: and r8, rax
    r8 = t289;

    // 0x1425c248d: or r8, rcx
    r8 = t290;

    // 0x1425c2490: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2792;

    // 0x1425c24a8: or r9, qword ptr [rbp - 0x1c8]
    r9 = v2855;

    // 0x1425c24af: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3090;

    // 0x1425c24b6: sub rcx, r8
    rcx = t291;

    // 0x1425c24b9: mov rax, qword ptr [rbp - 0x18]
    rax = v6554;

    // 0x1425c24bd: or r9, rax
    r9 = v8245;

    // 0x1425c24c0: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7344;

    // 0x1425c24c4: or r9, rdi
    r9 = v8264;

    // 0x1425c24c7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6474;

    // 0x1425c24cb: or r9, rsi
    r9 = v8273;

    // 0x1425c24ce: imul rcx, r9
    rcx = v8254;

    // 0x1425c24d2: add rcx, r8
    rcx = t292;

    // 0x1425c24e9: mov rbx, rdx
    rbx = v8214;

    // 0x1425c24ec: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v3103;

    // 0x1425c24f3: sub rdx, rcx
    rdx = t293;

    // 0x1425c2500: add r10, rdx
    r10 = t294;

    // 0x1425c2510: imul r10, r9
    r10 = v8335;

    // 0x1425c2514: add r8, r10
    r8 = t295;

    // 0x1425c2521: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2900;

    // 0x1425c254a: sub rcx, r10
    rcx = v8389;

    // 0x1425c255e: add rbx, r10
    rbx = v8383;

    // 0x1425c2561: mov rcx, rdx
    rcx = v8367;

    // 0x1425c2564: add rcx, rbx
    rcx = v8426;

    // 0x1425c256e: add rbx, rcx
    rbx = v8428;

    // 0x1425c2571: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5549;

    // 0x1425c257a: mov r13, rdi
    r13 = v8456;

    // 0x1425c260a: or rdi, rax
    rdi = v8685;

    // 0x1425c260d: sub r15, rdi
    r15 = t296;

    // 0x1425c2610: imul r15, r9
    r15 = v8708;

    // 0x1425c2614: add r15, rdi
    r15 = t297;

    // 0x1425c2617: mov rdx, r15
    rdx = v8720;

    // 0x1425c261a: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3019;

    // 0x1425c2621: imul rax, r9
    rax = v8730;

    // 0x1425c262c: mov rcx, rax
    rcx = v8736;

    // 0x1425c2639: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2792;

    // 0x1425c2640: mov rax, qword ptr [rbp - 0xe0]
    rax = v3142;

    // 0x1425c2647: sub rax, r15
    rax = t298;

    // 0x1425c2654: add r10, rax
    r10 = t299;

    // 0x1425c2657: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5582;

    // 0x1425c266e: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v2673;

    // 0x1425c2675: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7185;

    // 0x1425c267d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7384;

    // 0x1425c268b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8293;

    // 0x1425c26b7: mov r11, qword ptr [rbp - 0x48]
    r11 = v5034;

    // 0x1425c26bb: mov ecx, r11d
    rcx = t113;

    // 0x1425c26be: not cl
    rcx = t300;

    // 0x1425c26c3: movzx ecx, cl
    rcx = t301;

    // 0x1425c26c6: and ecx, eax
    rcx = t302;

    // 0x1425c26c8: mov r14, qword ptr [rbp - 0x28]
    r14 = v6107;

    // 0x1425c26cc: or ecx, r14d
    rcx = t302;

    // 0x1425c26cf: imul rcx, r10
    rcx = t303;

    // 0x1425c26dd: mov rbx, rdi
    rbx = v8748;

    // 0x1425c26e3: add r15, rcx
    r15 = t304;

    // 0x1425c26e6: sub rax, r15
    rax = t305;

    // 0x1425c26f3: add rdx, rax
    rdx = t306;

    // 0x1425c26f6: mov r13, qword ptr [rbp - 0x10]
    r13 = v6474;

    // 0x1425c26fa: mov rax, r13
    rax = v8966;

    // 0x1425c26fd: or rax, qword ptr [rbp - 0x18]
    rax = v6554;

    // 0x1425c2712: sub rsi, r15
    rsi = t307;

    // 0x1425c2715: sub rsi, rdx
    rsi = v8990;

    // 0x1425c2722: add r8, rsi
    r8 = t308;

    // 0x1425c2725: sub r10, rcx
    r10 = t309;

    // 0x1425c2728: sub r10, rdx
    r10 = v9016;

    // 0x1425c272b: add rdx, r15
    rdx = v8940;

    // 0x1425c272e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6795;

    // 0x1425c2736: sub r10, r8
    r10 = v9024;

    // 0x1425c2739: add rdx, r8
    rdx = v9032;

    // 0x1425c2746: add rcx, rdx
    rcx = t310;

    // 0x1425c2749: mov r15, qword ptr [rbp - 0x88]
    r15 = v7161;

    // 0x1425c2754: add rcx, r10
    rcx = v9064;

    // 0x1425c276c: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v3155;

    // 0x1425c2773: sub rcx, r8
    rcx = t311;

    // 0x1425c2780: add rdx, rcx
    rdx = t312;

    // 0x1425c2783: mov rbx, qword ptr [rbp - 0x128]
    rbx = v5611;

    // 0x1425c278e: lea rcx, [rdx + r8]
    rcx = v9106;

    // 0x1425c279c: sub rsi, rcx
    rsi = t313;

    // 0x1425c279f: imul rsi, r11
    rsi = t314;

    // 0x1425c27a3: mov r10, r11
    r10 = v8896;

    // 0x1425c27a6: add rcx, rsi
    rcx = t315;

    // 0x1425c27a9: add rsi, rdx
    rsi = v9144;

    // 0x1425c27b6: imul rdx, r8
    rdx = t316;

    // 0x1425c27ba: sub rdx, rsi
    rdx = t317;

    // 0x1425c27bd: neg rsi
    rsi = t318;

    // 0x1425c27c0: or rax, r14
    rax = v8916;

    // 0x1425c27c3: mov r11, r14
    r11 = v8916;

    // 0x1425c27ca: add rcx, rax
    rcx = v9150;

    // 0x1425c27cd: sub rdx, rax
    rdx = v9172;

    // 0x1425c27d0: sub rsi, rax
    rsi = v9180;

    // 0x1425c27d7: mov r14, rdi
    r14 = v9040;

    // 0x1425c27da: add rcx, rdx
    rcx = v9201;

    // 0x1425c27dd: sub rsi, rdx
    rsi = v9217;

    // 0x1425c27e4: add rsi, rcx
    rsi = v9231;

    // 0x1425c27ef: mov rax, qword ptr [rbp - 0xa8]
    rax = v3168;

    // 0x1425c27f6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3051;

    // 0x1425c27fd: sub rax, rcx
    rax = t319;

    // 0x1425c2800: imul rax, r9
    rax = v9274;

    // 0x1425c2804: add rax, rcx
    rax = t320;

    // 0x1425c280f: mov rax, qword ptr [rbp - 0xf8]
    rax = v3181;

    // 0x1425c2816: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3064;

    // 0x1425c281d: sub rax, rcx
    rax = t321;

    // 0x1425c2820: imul rax, r9
    rax = v9309;

    // 0x1425c2824: add rax, rcx
    rax = t322;

    // 0x1425c282f: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v3194;

    // 0x1425c2836: mov rax, qword ptr [rbp - 0x80]
    rax = v7764;

    // 0x1425c283a: sub rsi, rax
    rsi = t323;

    // 0x1425c283d: imul rsi, r9
    rsi = v9344;

    // 0x1425c2841: add rsi, rax
    rsi = t324;

    // 0x1425c2844: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3220;

    // 0x1425c285c: mov r8, qword ptr [rbp - 0x1f8]
    r8 = v3207;

    // 0x1425c2888: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8225;

    // 0x1425c2898: or rcx, rdx
    rcx = v9440;

    // 0x1425c289b: imul r8, rcx
    r8 = v9396;

    // 0x1425c289f: imul rcx, rax
    rcx = v9388;

    // 0x1425c28cd: imul rax, qword ptr [rbp - 0xc8]
    rax = t325;

    // 0x1425c28d5: add rax, qword ptr [rbp - 0x190]
    rax = t326;

    // 0x1425c28dc: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v5718;

    // 0x1425c28e3: add rdx, qword ptr [rbp - 0x1a8]
    rdx = t327;

    // 0x1425c28ea: mov rcx, qword ptr [rbp - 0x198]
    rcx = v5756;

    // 0x1425c28f5: sub rax, rcx
    rax = v9517;

    // 0x1425c28f8: mov r9, r13
    r9 = v8966;

    // 0x1425c28ff: sub rdx, rcx
    rdx = v9527;

    // 0x1425c2902: sub rdx, rax
    rdx = v9555;

    // 0x1425c290a: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v5703;

    // 0x1425c2911: add rsi, qword ptr [rbp - 0x1b0]
    rsi = t328;

    // 0x1425c2918: add rsi, rcx
    rsi = v9577;

    // 0x1425c291b: add rsi, rax
    rsi = v9585;

    // 0x1425c2928: add rax, rsi
    rax = t329;

    // 0x1425c292b: add rax, rdx
    rax = v9603;

    // 0x1425c2940: mov rdx, rax
    rdx = v9630;

    // 0x1425c2943: mov rcx, qword ptr [rbp - 0x188]
    rcx = v5918;

    // 0x1425c294d: mov r13, r10
    r13 = v9148;

    // 0x1425c2950: imul rdx, r10
    rdx = t330;

    // 0x1425c2954: add rdx, rcx
    rdx = t331;

    // 0x1425c2957: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6023;

    // 0x1425c295e: sub rsi, rdx
    rsi = t332;

    // 0x1425c296b: add rcx, rsi
    rcx = t333;

    // 0x1425c296e: add rcx, qword ptr [rbp - 0x158]
    rcx = t334;

    // 0x1425c2979: add rcx, rdx
    rcx = v9650;

    // 0x1425c297c: mov rdx, rcx
    rdx = v9690;

    // 0x1425c297f: neg rdx
    rdx = t335;

    // 0x1425c2982: mov rsi, rdx
    rsi = v9700;

    // 0x1425c2985: mov r8, qword ptr [rbp - 0x100]
    r8 = v3038;

    // 0x1425c298c: sub rsi, r8
    rsi = t336;

    // 0x1425c2999: add rdi, rsi
    rdi = t337;

    // 0x1425c299c: mov r10, qword ptr [rbp - 0x18]
    r10 = v6554;

    // 0x1425c29a4: sub rdx, rdi
    rdx = v9700;

    // 0x1425c29a7: add rdx, rax
    rdx = t338;

    // 0x1425c29aa: add rcx, r8
    rcx = t339;

    // 0x1425c29ad: add rcx, rdi
    rcx = v9752;

    // 0x1425c29ba: add rax, rcx
    rax = t340;

    // 0x1425c29c1: add rax, rdx
    rax = v9770;

    // 0x1425c29d9: add rax, qword ptr [rbp - 0x120]
    rax = t341;

    // 0x1425c2a0e: lea rsi, [rdx + rcx]
    rsi = v9842;

    // 0x1425c2a12: imul rsi, r13
    rsi = t342;

    // 0x1425c2a16: sub rdx, rsi
    rdx = t343;

    // 0x1425c2a23: add rdi, rdx
    rdi = t344;

    // 0x1425c2a2a: sub rdx, rdi
    rdx = v9850;

    // 0x1425c2a37: add r8, rdx
    r8 = t345;

    // 0x1425c2a3e: sub rdx, r8
    rdx = v9872;

    // 0x1425c2a4b: add r9, rdx
    r9 = t346;

    // 0x1425c2a52: sub rdx, r9
    rdx = v9894;

    // 0x1425c2a55: add rcx, rdx
    rcx = t347;

    // 0x1425c2a5c: sub rdx, rcx
    rdx = v9916;

    // 0x1425c2a69: add r10, rdx
    r10 = t348;

    // 0x1425c2a70: add rax, qword ptr [rbp - 0xb8]
    rax = v3116;

    // 0x1425c2a77: add rax, rsi
    rax = t349;

    // 0x1425c2a7a: add rax, rdi
    rax = v9966;

    // 0x1425c2a7d: add rax, r8
    rax = v9974;

    // 0x1425c2a80: add rax, r9
    rax = v9982;

    // 0x1425c2a83: add rax, rcx
    rax = v9990;

    // 0x1425c2a86: add rax, r10
    rax = v9998;

    // 0x1425c2a89: add rax, qword ptr [rbp - 0x30]
    rax = t350;

    // 0x1425c2a97: add rcx, rax
    rcx = t351;

    // 0x1425c2aa1: pop rbp
    rbp = v2057;

    // 0x140472849: mov rsp, r12
    rsp = v8800;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8815;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7836;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8839;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8357;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8728;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8744;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9078;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9251;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9286;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9321;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9356;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9611;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10114;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10058;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10058;

    // 0x1401b0898: imul rdx, rax
    rdx = t352;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10188;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t353;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10188;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t354;

    // 0x1401b08aa: shr rbx, cl
    rbx = t355;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t356;

    // 0x1401b08b0: imul rbx, rax
    rbx = t357;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t358;

    // 0x1401b08c1: imul rax, rbx
    rax = t359;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t360;

    // 0x1401b08d2: xor rcx, rax
    rcx = t361;

    // 0x1401b08df: imul rax, rbx
    rax = t362;

    // 0x1401b08ed: xor r8, rax
    r8 = t363;

    // 0x1401b08fa: imul rax, rbx
    rax = t364;

    // 0x1401b0905: sub r9, rax
    r9 = t365;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t366;
    *(uint8_t*)0x7fff001fee4e = t367;
    *(uint8_t*)0x7fff001fee4d = t368;
    *(uint8_t*)0x7fff001fee4c = t369;
    *(uint8_t*)0x7fff001fee4b = t370;
    *(uint8_t*)0x7fff001fee4a = t371;
    *(uint8_t*)0x7fff001fee49 = t372;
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
    *(uint8_t*)0x7fff001fee77 = t373;
    *(uint8_t*)0x7fff001fee76 = t374;
    *(uint8_t*)0x7fff001fee75 = t375;
    *(uint8_t*)0x7fff001fee74 = t376;
    *(uint8_t*)0x7fff001fee73 = t377;
    *(uint8_t*)0x7fff001fee72 = t378;
    *(uint8_t*)0x7fff001fee71 = t379;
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
    *(uint8_t*)0x7fff001fee97 = t380;
    *(uint8_t*)0x7fff001fee96 = t381;
    *(uint8_t*)0x7fff001fee95 = t382;
    *(uint8_t*)0x7fff001fee94 = t383;
    *(uint8_t*)0x7fff001fee93 = t384;
    *(uint8_t*)0x7fff001fee92 = t385;
    *(uint8_t*)0x7fff001fee91 = t386;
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
    *(uint8_t*)0x7fff001feecf = t387;
    *(uint8_t*)0x7fff001feece = t388;
    *(uint8_t*)0x7fff001feecd = t389;
    *(uint8_t*)0x7fff001feecc = t390;
    *(uint8_t*)0x7fff001feecb = t391;
    *(uint8_t*)0x7fff001feeca = t392;
    *(uint8_t*)0x7fff001feec9 = t393;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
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
    *(uint8_t*)0x7fff001fef2f = t401;
    *(uint8_t*)0x7fff001fef2e = t402;
    *(uint8_t*)0x7fff001fef2d = t403;
    *(uint8_t*)0x7fff001fef2c = t404;
    *(uint8_t*)0x7fff001fef2b = t405;
    *(uint8_t*)0x7fff001fef2a = t406;
    *(uint8_t*)0x7fff001fef29 = t407;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t408;
    *(uint8_t*)0x7fff001fef3e = t409;
    *(uint8_t*)0x7fff001fef3d = t410;
    *(uint8_t*)0x7fff001fef3c = t411;
    *(uint8_t*)0x7fff001fef3b = t412;
    *(uint8_t*)0x7fff001fef3a = t413;
    *(uint8_t*)0x7fff001fef39 = t414;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t415;
    *(uint8_t*)0x7fff001fef46 = t416;
    *(uint8_t*)0x7fff001fef45 = t417;
    *(uint8_t*)0x7fff001fef44 = t418;
    *(uint8_t*)0x7fff001fef43 = t419;
    *(uint8_t*)0x7fff001fef42 = t420;
    *(uint8_t*)0x7fff001fef41 = t421;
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
    *(uint8_t*)0x7fff001fef67 = t422;
    *(uint8_t*)0x7fff001fef66 = t423;
    *(uint8_t*)0x7fff001fef65 = t424;
    *(uint8_t*)0x7fff001fef64 = t425;
    *(uint8_t*)0x7fff001fef63 = t426;
    *(uint8_t*)0x7fff001fef62 = t427;
    *(uint8_t*)0x7fff001fef61 = t428;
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
    *(uint8_t*)0x7fff001fef97 = t429;
    *(uint8_t*)0x7fff001fef96 = t430;
    *(uint8_t*)0x7fff001fef95 = t431;
    *(uint8_t*)0x7fff001fef94 = t432;
    *(uint8_t*)0x7fff001fef93 = t433;
    *(uint8_t*)0x7fff001fef92 = t434;
    *(uint8_t*)0x7fff001fef91 = t435;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t436;
    *(uint8_t*)0x7fff001fef9e = t437;
    *(uint8_t*)0x7fff001fef9d = t438;
    *(uint8_t*)0x7fff001fef9c = t439;
    *(uint8_t*)0x7fff001fef9b = t440;
    *(uint8_t*)0x7fff001fef9a = t441;
    *(uint8_t*)0x7fff001fef99 = t442;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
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

    // 0x1404995e0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fdd6ae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fdd6bf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425c134a: push rbp
    *(uint8_t*)0x7fff001fee37 = t422;
    *(uint8_t*)0x7fff001fee36 = t423;
    *(uint8_t*)0x7fff001fee35 = t424;
    *(uint8_t*)0x7fff001fee34 = t425;
    *(uint8_t*)0x7fff001fee33 = t426;
    *(uint8_t*)0x7fff001fee32 = t427;
    *(uint8_t*)0x7fff001fee31 = t428;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425c1367: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcd70044f98b7894d;

    // 0x1425c136a: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1425c137a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf0f0ea81e39d29f4;

    // 0x1425c1380: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2825;

    // 0x1425c1391: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf0f0ea81e39d29f3;

    // 0x1425c1398: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v2855;

    // 0x1425c13ab: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcd70044f98b7894e;

    // 0x1425c13b4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2885;

    // 0x1425c1417: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2981;

    // 0x1425c141e: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xee;
    *(uint64_t*)0x7fff001fec58 = v2673;

    // 0x1425c142d: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x51;
    *(uint8_t*)0x7fff001fec66 = 0x97;
    *(uint8_t*)0x7fff001fec65 = 0x64;
    *(uint8_t*)0x7fff001fec64 = 0xe1;
    *(uint8_t*)0x7fff001fec63 = 0x39;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x99;
    *(uint64_t*)0x7fff001fec60 = v3019;

    // 0x1425c1438: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x4c;
    *(uint8_t*)0x7fff001fed36 = 0xf2;
    *(uint8_t*)0x7fff001fed35 = 0xf7;
    *(uint8_t*)0x7fff001fed34 = 0xc0;
    *(uint8_t*)0x7fff001fed33 = 0x1f;
    *(uint8_t*)0x7fff001fed32 = 0x72;
    *(uint8_t*)0x7fff001fed31 = 0x35;
    *(uint64_t*)0x7fff001fed30 = v3038;

    // 0x1425c1444: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t450;
    *(uint8_t*)0x7fff001fed46 = t451;
    *(uint8_t*)0x7fff001fed45 = t452;
    *(uint8_t*)0x7fff001fed44 = t453;
    *(uint8_t*)0x7fff001fed43 = t454;
    *(uint8_t*)0x7fff001fed42 = t455;
    *(uint8_t*)0x7fff001fed41 = t456;
    *(uint64_t*)0x7fff001fed40 = v3051;

    // 0x1425c1450: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t457;
    *(uint8_t*)0x7fff001fed96 = t458;
    *(uint8_t*)0x7fff001fed95 = t459;
    *(uint8_t*)0x7fff001fed94 = t460;
    *(uint8_t*)0x7fff001fed93 = t461;
    *(uint8_t*)0x7fff001fed92 = t462;
    *(uint8_t*)0x7fff001fed91 = t463;
    *(uint64_t*)0x7fff001fed90 = v3064;

    // 0x1425c145c: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3077;

    // 0x1425c1468: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t464;
    *(uint8_t*)0x7fff001fed76 = t465;
    *(uint8_t*)0x7fff001fed75 = t466;
    *(uint8_t*)0x7fff001fed74 = t467;
    *(uint8_t*)0x7fff001fed73 = t468;
    *(uint8_t*)0x7fff001fed72 = t469;
    *(uint8_t*)0x7fff001fed71 = t470;
    *(uint64_t*)0x7fff001fed70 = v3090;

    // 0x1425c1477: mov qword ptr [rbp - 0x1c0], r13
    *(uint8_t*)0x7fff001fec77 = t471;
    *(uint8_t*)0x7fff001fec76 = t472;
    *(uint8_t*)0x7fff001fec75 = t473;
    *(uint8_t*)0x7fff001fec74 = t474;
    *(uint8_t*)0x7fff001fec73 = t475;
    *(uint8_t*)0x7fff001fec72 = t476;
    *(uint8_t*)0x7fff001fec71 = t477;
    *(uint64_t*)0x7fff001fec70 = v3103;

    // 0x1425c1486: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3116;

    // 0x1425c1495: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t478;
    *(uint8_t*)0x7fff001fed86 = t479;
    *(uint8_t*)0x7fff001fed85 = t480;
    *(uint8_t*)0x7fff001fed84 = t481;
    *(uint8_t*)0x7fff001fed83 = t482;
    *(uint8_t*)0x7fff001fed82 = t483;
    *(uint8_t*)0x7fff001fed81 = t484;
    *(uint64_t*)0x7fff001fed80 = v3129;

    // 0x1425c14a4: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t485;
    *(uint8_t*)0x7fff001fed56 = t486;
    *(uint8_t*)0x7fff001fed55 = t487;
    *(uint8_t*)0x7fff001fed54 = t488;
    *(uint8_t*)0x7fff001fed53 = t489;
    *(uint8_t*)0x7fff001fed52 = t490;
    *(uint8_t*)0x7fff001fed51 = t491;
    *(uint64_t*)0x7fff001fed50 = v3142;

    // 0x1425c14b3: mov qword ptr [rbp - 0x1e8], rbx
    *(uint8_t*)0x7fff001fec4f = t492;
    *(uint8_t*)0x7fff001fec4e = t493;
    *(uint8_t*)0x7fff001fec4d = t494;
    *(uint8_t*)0x7fff001fec4c = t495;
    *(uint8_t*)0x7fff001fec4b = t496;
    *(uint8_t*)0x7fff001fec4a = t497;
    *(uint8_t*)0x7fff001fec49 = t498;
    *(uint64_t*)0x7fff001fec48 = v3155;

    // 0x1425c14c2: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t499;
    *(uint8_t*)0x7fff001fed8e = t500;
    *(uint8_t*)0x7fff001fed8d = t501;
    *(uint8_t*)0x7fff001fed8c = t502;
    *(uint8_t*)0x7fff001fed8b = t503;
    *(uint8_t*)0x7fff001fed8a = t504;
    *(uint8_t*)0x7fff001fed89 = t505;
    *(uint64_t*)0x7fff001fed88 = v3168;

    // 0x1425c14d1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t506;
    *(uint8_t*)0x7fff001fed3e = t507;
    *(uint8_t*)0x7fff001fed3d = t508;
    *(uint8_t*)0x7fff001fed3c = t509;
    *(uint8_t*)0x7fff001fed3b = t510;
    *(uint8_t*)0x7fff001fed3a = t511;
    *(uint8_t*)0x7fff001fed39 = t512;
    *(uint64_t*)0x7fff001fed38 = v3181;

    // 0x1425c14e0: mov qword ptr [rbp - 0x1e0], r12
    *(uint8_t*)0x7fff001fec57 = t513;
    *(uint8_t*)0x7fff001fec56 = t514;
    *(uint8_t*)0x7fff001fec55 = t515;
    *(uint8_t*)0x7fff001fec54 = t516;
    *(uint8_t*)0x7fff001fec53 = t517;
    *(uint8_t*)0x7fff001fec52 = t518;
    *(uint8_t*)0x7fff001fec51 = t519;
    *(uint64_t*)0x7fff001fec50 = v3194;

    // 0x1425c14ee: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3207;

    // 0x1425c14fc: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3220;

    // 0x1425c150a: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t520;
    *(uint8_t*)0x7fff001fed6e = t521;
    *(uint8_t*)0x7fff001fed6d = t522;
    *(uint8_t*)0x7fff001fed6c = t523;
    *(uint8_t*)0x7fff001fed6b = t524;
    *(uint8_t*)0x7fff001fed6a = t525;
    *(uint8_t*)0x7fff001fed69 = t526;
    *(uint64_t*)0x7fff001fed68 = v3233;

    // 0x1425c151b: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fed27 = t492;
    *(uint8_t*)0x7fff001fed26 = t493;
    *(uint8_t*)0x7fff001fed25 = t494;
    *(uint8_t*)0x7fff001fed24 = t495;
    *(uint8_t*)0x7fff001fed23 = t496;
    *(uint8_t*)0x7fff001fed22 = t497;
    *(uint8_t*)0x7fff001fed21 = t498;
    *(uint64_t*)0x7fff001fed20 = v3155;

    // 0x1425c1553: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed27 = t464;
    *(uint8_t*)0x7fff001fed26 = t465;
    *(uint8_t*)0x7fff001fed25 = t466;
    *(uint8_t*)0x7fff001fed24 = t467;
    *(uint8_t*)0x7fff001fed23 = t468;
    *(uint8_t*)0x7fff001fed22 = t469;
    *(uint8_t*)0x7fff001fed21 = t470;
    *(uint64_t*)0x7fff001fed20 = v3090;

    // 0x1425c158b: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fed27 = t485;
    *(uint8_t*)0x7fff001fed26 = t486;
    *(uint8_t*)0x7fff001fed25 = t487;
    *(uint8_t*)0x7fff001fed24 = t488;
    *(uint8_t*)0x7fff001fed23 = t489;
    *(uint8_t*)0x7fff001fed22 = t490;
    *(uint8_t*)0x7fff001fed21 = t491;
    *(uint64_t*)0x7fff001fed20 = v3142;

    // 0x1425c15c3: mov qword ptr [rdx + rcx], r10
    *(uint64_t*)0x7fff001fed20 = v3077;

    // 0x1425c15fb: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fed27 = t471;
    *(uint8_t*)0x7fff001fed26 = t472;
    *(uint8_t*)0x7fff001fed25 = t473;
    *(uint8_t*)0x7fff001fed24 = t474;
    *(uint8_t*)0x7fff001fed23 = t475;
    *(uint8_t*)0x7fff001fed22 = t476;
    *(uint8_t*)0x7fff001fed21 = t477;
    *(uint64_t*)0x7fff001fed20 = v3103;

    // 0x1425c1633: mov qword ptr [rdx + rcx], r12
    *(uint8_t*)0x7fff001fed27 = t513;
    *(uint8_t*)0x7fff001fed26 = t514;
    *(uint8_t*)0x7fff001fed25 = t515;
    *(uint8_t*)0x7fff001fed24 = t516;
    *(uint8_t*)0x7fff001fed23 = t517;
    *(uint8_t*)0x7fff001fed22 = t518;
    *(uint8_t*)0x7fff001fed21 = t519;
    *(uint64_t*)0x7fff001fed20 = v3194;

    // 0x1425c1672: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed27 = t527;
    *(uint8_t*)0x7fff001fed26 = t528;
    *(uint8_t*)0x7fff001fed25 = t529;
    *(uint8_t*)0x7fff001fed24 = t530;
    *(uint8_t*)0x7fff001fed23 = t531;
    *(uint8_t*)0x7fff001fed22 = t532;
    *(uint8_t*)0x7fff001fed21 = t533;
    *(uint64_t*)0x7fff001fed20 = v3620;

    // 0x1425c1689: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2913;

    // 0x1425c16a1: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2900;

    // 0x1425c16bf: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed27 = t534;
    *(uint8_t*)0x7fff001fed26 = t535;
    *(uint8_t*)0x7fff001fed25 = t536;
    *(uint8_t*)0x7fff001fed24 = t537;
    *(uint8_t*)0x7fff001fed23 = t538;
    *(uint8_t*)0x7fff001fed22 = t539;
    *(uint8_t*)0x7fff001fed21 = t540;
    *(uint64_t*)0x7fff001fed20 = v3708;

    // 0x1425c16d3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xae;
    *(uint8_t*)0x7fff001fed4e = 0x68;
    *(uint8_t*)0x7fff001fed4d = 0x9b;
    *(uint8_t*)0x7fff001fed4c = 0x1e;
    *(uint8_t*)0x7fff001fed4b = 0xc6;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0x66;
    *(uint64_t*)0x7fff001fed48 = v3731;

    // 0x1425c16f4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3761;

    // 0x1425c1705: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x16;
    *(uint8_t*)0x7fff001fedce = 0x22;
    *(uint8_t*)0x7fff001fedcd = 0xb6;
    *(uint8_t*)0x7fff001fedcc = 0x4b;
    *(uint8_t*)0x7fff001fedcb = 0xa9;
    *(uint8_t*)0x7fff001fedca = 0x4;
    *(uint8_t*)0x7fff001fedc9 = 0x85;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1425c171a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3804;

    // 0x1425c1735: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2943;

    // 0x1425c173f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3866;

    // 0x1425c17e1: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t541;
    *(uint8_t*)0x7fff001fee0e = t542;
    *(uint8_t*)0x7fff001fee0d = t543;
    *(uint8_t*)0x7fff001fee0c = t544;
    *(uint8_t*)0x7fff001fee0b = t545;
    *(uint8_t*)0x7fff001fee0a = t546;
    *(uint8_t*)0x7fff001fee09 = t547;
    *(uint64_t*)0x7fff001fee08 = v3985;

    // 0x1425c183f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4174;

    // 0x1425c1850: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4191;

    // 0x1425c187a: mov r10d, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x1425c187d: and r10d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x1425c1880: shl r10d, 3
    *(bytes<0>*)<sym> = t550;

    // 0x1425c1889: mov eax, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x1425c188c: and eax, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x1425c188e: lea r11d, [r10 + rax*8]
    *(bytes<0>*)<sym> = t552;

    // 0x1425c1899: and edx, eax
    *(bytes<0>*)<sym> = t553;

    // 0x1425c189b: shl edx, 3
    *(bytes<0>*)<sym> = t554;

    // 0x1425c189e: and ecx, eax
    *(bytes<0>*)<sym> = t555;

    // 0x1425c18a0: mov r9d, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x1425c18a3: shr r9d, 0x19
    *(bytes<0>*)<sym> = t556;

    // 0x1425c18a7: and r9d, 7
    *(bytes<0>*)<sym> = t557;

    // 0x1425c18ae: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t558;
    *(uint8_t*)0x7fff001fecce = t559;
    *(uint8_t*)0x7fff001feccd = t560;
    *(uint8_t*)0x7fff001feccc = t561;
    *(uint8_t*)0x7fff001feccb = t562;
    *(uint8_t*)0x7fff001fecca = t563;
    *(uint8_t*)0x7fff001fecc9 = t564;
    *(uint64_t*)0x7fff001fecc8 = v4315;

    // 0x1425c18b5: cmp r10d, r11d
    *(bytes<0>*)<sym> = t565;

    // 0x1425c18b8: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t566;
    *(uint8_t*)0x7fff001fecee = t567;
    *(uint8_t*)0x7fff001feced = t568;
    *(uint8_t*)0x7fff001fecec = t569;
    *(uint8_t*)0x7fff001feceb = t570;
    *(uint8_t*)0x7fff001fecea = t571;
    *(uint8_t*)0x7fff001fece9 = t572;
    *(uint64_t*)0x7fff001fece8 = v4268;

    // 0x1425c18c9: mov dword ptr [rbp - 0xcc], r9d
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t573;
    *(uint32_t*)0x7fff001fed64 = t574;

    // 0x1425c18d0: lea ecx, [rdx + rcx*8]
    *(bytes<0>*)<sym> = t575;

    // 0x1425c18d3: lea esi, [rdi + rcx]
    *(bytes<0>*)<sym> = t576;

    // 0x1425c18d9: add esi, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x1425c18dc: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t578;
    *(uint8_t*)0x7fff001fecbe = t579;
    *(uint8_t*)0x7fff001fecbd = t580;
    *(uint8_t*)0x7fff001fecbc = t581;
    *(uint8_t*)0x7fff001fecbb = t582;
    *(uint8_t*)0x7fff001fecba = t583;
    *(uint8_t*)0x7fff001fecb9 = t584;
    *(uint64_t*)0x7fff001fecb8 = v4374;

    // 0x1425c18eb: and ecx, r9d
    *(bytes<0>*)<sym> = t585;

    // 0x1425c18f1: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = t586;
    *(uint8_t*)0x7fff001feda2 = t587;
    *(uint8_t*)0x7fff001feda1 = t588;
    *(uint32_t*)0x7fff001feda0 = v4397;

    // 0x1425c18fe: shr eax, 0x19
    *(bytes<0>*)<sym> = t589;

    // 0x1425c1901: and eax, 7
    *(bytes<0>*)<sym> = t590;

    // 0x1425c190e: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t591;
    *(uint8_t*)0x7fff001fece6 = t592;
    *(uint8_t*)0x7fff001fece5 = t593;
    *(uint8_t*)0x7fff001fece4 = t594;
    *(uint8_t*)0x7fff001fece3 = t595;
    *(uint8_t*)0x7fff001fece2 = t596;
    *(uint8_t*)0x7fff001fece1 = t597;
    *(uint64_t*)0x7fff001fece0 = v4371;

    // 0x1425c1915: cmp edx, edi
    *(bytes<0>*)<sym> = t598;

    // 0x1425c191b: lea eax, [rax + r10*8]
    *(bytes<0>*)<sym> = t599;

    // 0x1425c191f: cmp r14d, edi
    *(bytes<0>*)<sym> = t600;

    // 0x1425c1922: adc r9d, eax
    *(bytes<0>*)<sym> = t601;

    // 0x1425c1925: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t602;
    *(uint8_t*)0x7fff001fecb6 = t603;
    *(uint8_t*)0x7fff001fecb5 = t604;
    *(uint8_t*)0x7fff001fecb4 = t605;
    *(uint8_t*)0x7fff001fecb3 = t606;
    *(uint8_t*)0x7fff001fecb2 = t607;
    *(uint8_t*)0x7fff001fecb1 = t608;
    *(uint64_t*)0x7fff001fecb0 = v4488;

    // 0x1425c193b: mov qword ptr [rdx + r14], rax
    *(uint64_t*)0x7fff001fed20 = v4509;

    // 0x1425c1a3c: mov qword ptr [rcx + rsi], r14
    *(uint64_t*)0x7fff001fed20 = v4507;

    // 0x1425c1a54: cmp r9, rcx
    *(bytes<0>*)<sym> = t609;

    // 0x1425c1a5f: and ecx, eax
    *(bytes<0>*)<sym> = t610;

    // 0x1425c1a92: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t611;
    *(uint8_t*)0x7fff001fee1e = t612;
    *(uint8_t*)0x7fff001fee1d = t613;
    *(uint8_t*)0x7fff001fee1c = t614;
    *(uint8_t*)0x7fff001fee1b = t615;
    *(uint8_t*)0x7fff001fee1a = t616;
    *(uint8_t*)0x7fff001fee19 = t617;
    *(uint64_t*)0x7fff001fee18 = v4906;

    // 0x1425c1ac1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t618;
    *(uint8_t*)0x7fff001fee26 = t619;
    *(uint8_t*)0x7fff001fee25 = t620;
    *(uint8_t*)0x7fff001fee24 = t621;
    *(uint8_t*)0x7fff001fee23 = t622;
    *(uint8_t*)0x7fff001fee22 = t623;
    *(uint8_t*)0x7fff001fee21 = t624;
    *(uint64_t*)0x7fff001fee20 = v4860;

    // 0x1425c1aef: mov eax, r10d
    *(bytes<0>*)<sym> = t625;

    // 0x1425c1af2: shr eax, 0x1f
    *(bytes<0>*)<sym> = t626;

    // 0x1425c1af8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t627;
    *(uint8_t*)0x7fff001fedee = t628;
    *(uint8_t*)0x7fff001feded = t629;
    *(uint8_t*)0x7fff001fedec = t630;
    *(uint8_t*)0x7fff001fedeb = t631;
    *(uint8_t*)0x7fff001fedea = t632;
    *(uint8_t*)0x7fff001fede9 = t633;
    *(uint64_t*)0x7fff001fede8 = v5034;

    // 0x1425c1b5f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t634;
    *(uint8_t*)0x7fff001fedfe = t635;
    *(uint8_t*)0x7fff001fedfd = t636;
    *(uint8_t*)0x7fff001fedfc = t637;
    *(uint8_t*)0x7fff001fedfb = t638;
    *(uint8_t*)0x7fff001fedfa = t639;
    *(uint8_t*)0x7fff001fedf9 = t640;
    *(uint64_t*)0x7fff001fedf8 = v5178;

    // 0x1425c1ba7: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5257;

    // 0x1425c1c20: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x1d;
    *(uint8_t*)0x7fff001fecfe = 0x63;
    *(uint8_t*)0x7fff001fecfd = 0xc3;
    *(uint8_t*)0x7fff001fecfc = 0x30;
    *(uint8_t*)0x7fff001fecfb = 0x60;
    *(uint8_t*)0x7fff001fecfa = 0x90;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v5391;

    // 0x1425c1c63: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x2d;
    *(uint8_t*)0x7fff001fecf6 = 0x5d;
    *(uint8_t*)0x7fff001fecf5 = 0xfd;
    *(uint8_t*)0x7fff001fecf4 = 0xd9;
    *(uint8_t*)0x7fff001fecf3 = 0xc1;
    *(uint8_t*)0x7fff001fecf2 = 0x35;
    *(uint8_t*)0x7fff001fecf1 = 0xdb;
    *(uint64_t*)0x7fff001fecf0 = v5471;

    // 0x1425c1ca9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xae;
    *(uint8_t*)0x7fff001fede6 = 0x68;
    *(uint8_t*)0x7fff001fede5 = 0x9b;
    *(uint8_t*)0x7fff001fede4 = 0x1e;
    *(uint8_t*)0x7fff001fede3 = 0xc6;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0x66;
    *(uint64_t*)0x7fff001fede0 = v5549;

    // 0x1425c1cc4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x48;
    *(uint8_t*)0x7fff001fed06 = 0x3b;
    *(uint8_t*)0x7fff001fed05 = 0xcb;
    *(uint8_t*)0x7fff001fed04 = 0x7;
    *(uint8_t*)0x7fff001fed03 = 0x89;
    *(uint8_t*)0x7fff001fed02 = 0x33;
    *(uint8_t*)0x7fff001fed01 = 0xc5;
    *(uint64_t*)0x7fff001fed00 = v5582;

    // 0x1425c1cf0: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t641;
    *(uint8_t*)0x7fff001fedb6 = t642;
    *(uint8_t*)0x7fff001fedb5 = t643;
    *(uint8_t*)0x7fff001fedb4 = t644;
    *(uint8_t*)0x7fff001fedb3 = t631;
    *(uint8_t*)0x7fff001fedb2 = t632;
    *(uint8_t*)0x7fff001fedb1 = t633;
    *(uint64_t*)0x7fff001fedb0 = v5621;

    // 0x1425c1cf7: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5611;

    // 0x1425c1d0b: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0xcd;
    *(uint8_t*)0x7fff001fec86 = 0x8e;
    *(uint8_t*)0x7fff001fec85 = 0xbc;
    *(uint8_t*)0x7fff001fec84 = 0xa7;
    *(uint8_t*)0x7fff001fec83 = 0x24;
    *(uint8_t*)0x7fff001fec82 = 0x19;
    *(uint8_t*)0x7fff001fec81 = 0x94;
    *(uint64_t*)0x7fff001fec80 = v5654;

    // 0x1425c1d1c: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t645;
    *(uint8_t*)0x7fff001fec8e = t646;
    *(uint8_t*)0x7fff001fec8d = t647;
    *(uint8_t*)0x7fff001fec8c = t648;
    *(uint8_t*)0x7fff001fec8b = t649;
    *(uint8_t*)0x7fff001fec8a = t650;
    *(uint8_t*)0x7fff001fec89 = t651;
    *(uint64_t*)0x7fff001fec88 = v5674;

    // 0x1425c1d34: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t652;
    *(uint8_t*)0x7fff001fec7e = t653;
    *(uint8_t*)0x7fff001fec7d = t654;
    *(uint8_t*)0x7fff001fec7c = t655;
    *(uint8_t*)0x7fff001fec7b = t656;
    *(uint8_t*)0x7fff001fec7a = t657;
    *(uint8_t*)0x7fff001fec79 = t658;
    *(uint64_t*)0x7fff001fec78 = v5703;

    // 0x1425c1d3e: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t659;
    *(uint8_t*)0x7fff001fec96 = t660;
    *(uint8_t*)0x7fff001fec95 = t661;
    *(uint8_t*)0x7fff001fec94 = t662;
    *(uint8_t*)0x7fff001fec93 = t663;
    *(uint8_t*)0x7fff001fec92 = t664;
    *(uint8_t*)0x7fff001fec91 = t665;
    *(uint64_t*)0x7fff001fec90 = v5718;

    // 0x1425c1d48: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t666;
    *(uint8_t*)0x7fff001feca6 = t667;
    *(uint8_t*)0x7fff001feca5 = t668;
    *(uint8_t*)0x7fff001feca4 = t669;
    *(uint8_t*)0x7fff001feca3 = t670;
    *(uint8_t*)0x7fff001feca2 = t671;
    *(uint8_t*)0x7fff001feca1 = t672;
    *(uint64_t*)0x7fff001feca0 = v5737;

    // 0x1425c1d52: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t673;
    *(uint8_t*)0x7fff001fec9e = t674;
    *(uint8_t*)0x7fff001fec9d = t675;
    *(uint8_t*)0x7fff001fec9c = t676;
    *(uint8_t*)0x7fff001fec9b = t677;
    *(uint8_t*)0x7fff001fec9a = t678;
    *(uint8_t*)0x7fff001fec99 = t679;
    *(uint64_t*)0x7fff001fec98 = v5756;

    // 0x1425c1d67: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5785;

    // 0x1425c1d7b: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xb0;
    *(uint8_t*)0x7fff001fecc6 = 0x3c;
    *(uint8_t*)0x7fff001fecc5 = 0x1e;
    *(uint8_t*)0x7fff001fecc4 = 0xdc;
    *(uint8_t*)0x7fff001fecc3 = 0xfc;
    *(uint8_t*)0x7fff001fecc2 = 0x9b;
    *(uint8_t*)0x7fff001fecc1 = 0xbf;
    *(uint64_t*)0x7fff001fecc0 = v5802;

    // 0x1425c1d91: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x8f;
    *(uint8_t*)0x7fff001fedd6 = 0x70;
    *(uint8_t*)0x7fff001fedd5 = 0x8c;
    *(uint8_t*)0x7fff001fedd4 = 0xad;
    *(uint8_t*)0x7fff001fedd3 = 0x28;
    *(uint8_t*)0x7fff001fedd2 = 0x55;
    *(uint8_t*)0x7fff001fedd1 = 0x8c;
    *(uint64_t*)0x7fff001fedd0 = v5829;

    // 0x1425c1d99: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5848;

    // 0x1425c1dcc: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0xa9;
    *(uint8_t*)0x7fff001fecae = 0xf4;
    *(uint8_t*)0x7fff001fecad = 0x96;
    *(uint8_t*)0x7fff001fecac = 0x18;
    *(uint8_t*)0x7fff001fecab = 0x98;
    *(uint8_t*)0x7fff001fecaa = 0x59;
    *(uint8_t*)0x7fff001feca9 = 0x3a;
    *(uint64_t*)0x7fff001feca8 = v5918;

    // 0x1425c1e2f: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t680;
    *(uint8_t*)0x7fff001fecd6 = t681;
    *(uint8_t*)0x7fff001fecd5 = t682;
    *(uint8_t*)0x7fff001fecd4 = t683;
    *(uint8_t*)0x7fff001fecd3 = t684;
    *(uint8_t*)0x7fff001fecd2 = t685;
    *(uint8_t*)0x7fff001fecd1 = t686;
    *(uint64_t*)0x7fff001fecd0 = v6023;

    // 0x1425c1e71: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6107;

    // 0x1425c1e9b: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t687;
    *(uint8_t*)0x7fff001fecde = t688;
    *(uint8_t*)0x7fff001fecdd = t689;
    *(uint8_t*)0x7fff001fecdc = t690;
    *(uint8_t*)0x7fff001fecdb = t691;
    *(uint8_t*)0x7fff001fecda = t692;
    *(uint8_t*)0x7fff001fecd9 = t693;
    *(uint64_t*)0x7fff001fecd8 = v6160;

    // 0x1425c1fac: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6474;

    // 0x1425c1fe9: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6554;

    // 0x1425c1ff7: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t694;
    *(uint8_t*)0x7fff001fed16 = t695;
    *(uint8_t*)0x7fff001fed15 = t696;
    *(uint8_t*)0x7fff001fed14 = t697;
    *(uint8_t*)0x7fff001fed13 = t698;
    *(uint8_t*)0x7fff001fed12 = t699;
    *(uint8_t*)0x7fff001fed11 = t700;
    *(uint64_t*)0x7fff001fed10 = v6583;

    // 0x1425c2004: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v6135;

    // 0x1425c20a1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6795;

    // 0x1425c20a9: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v6808;

    // 0x1425c20ba: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x750d18de4b10335f;

    // 0x1425c20fa: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x678d4abe7f566b73;

    // 0x1425c2101: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1425c213e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x64f8da9d748faaf5;

    // 0x1425c2145: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1425c2180: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v7036;

    // 0x1425c21db: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7161;

    // 0x1425c21e5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t701;
    *(uint8_t*)0x7fff001fee06 = t702;
    *(uint8_t*)0x7fff001fee05 = t703;
    *(uint8_t*)0x7fff001fee04 = t704;
    *(uint8_t*)0x7fff001fee03 = t705;
    *(uint8_t*)0x7fff001fee02 = t706;
    *(uint8_t*)0x7fff001fee01 = t707;
    *(uint64_t*)0x7fff001fee00 = v7185;

    // 0x1425c2258: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7344;

    // 0x1425c2260: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7362;

    // 0x1425c226b: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t708;
    *(uint8_t*)0x7fff001fedbe = t709;
    *(uint8_t*)0x7fff001fedbd = t710;
    *(uint8_t*)0x7fff001fedbc = t711;
    *(uint8_t*)0x7fff001fedbb = t712;
    *(uint8_t*)0x7fff001fedba = t713;
    *(uint8_t*)0x7fff001fedb9 = t714;
    *(uint64_t*)0x7fff001fedb8 = v7384;

    // 0x1425c227b: mov esi, eax
    *(bytes<0>*)<sym> = t715;

    // 0x1425c227d: and esi, ecx
    *(bytes<0>*)<sym> = t716;

    // 0x1425c227f: add esi, esi
    *(bytes<0>*)<sym> = t717;

    // 0x1425c2281: lea r10d, [rax + rcx]
    *(bytes<0>*)<sym> = t718;

    // 0x1425c228a: and r10d, edi
    *(bytes<0>*)<sym> = t719;

    // 0x1425c228d: neg esi
    *(bytes<0>*)<sym> = t720;

    // 0x1425c228f: add esi, eax
    *(bytes<0>*)<sym> = t721;

    // 0x1425c2291: add esi, 0x6019197
    *(bytes<0>*)<sym> = t722;

    // 0x1425c2297: and esi, edi
    *(bytes<0>*)<sym> = t723;

    // 0x1425c22a7: and r8d, 0xa8548b6
    *(bytes<0>*)<sym> = t724;

    // 0x1425c22b0: cmp r10d, ecx
    *(bytes<0>*)<sym> = t725;

    // 0x1425c22b9: cmp esi, r10d
    *(bytes<0>*)<sym> = t726;

    // 0x1425c22bf: add r9d, edi
    *(bytes<0>*)<sym> = t727;

    // 0x1425c22c8: lea r14d, [r9 + r15]
    *(bytes<0>*)<sym> = t728;

    // 0x1425c22cf: sub r14d, r8d
    *(bytes<0>*)<sym> = t729;

    // 0x1425c22d2: sub r14d, ebx
    *(bytes<0>*)<sym> = t730;

    // 0x1425c22e4: and r10d, edx
    *(bytes<0>*)<sym> = t731;

    // 0x1425c22e7: and ecx, edx
    *(bytes<0>*)<sym> = t732;

    // 0x1425c2301: cmp r10d, r15d
    *(bytes<0>*)<sym> = t733;

    // 0x1425c2308: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t734;

    // 0x1425c2319: or r8d, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x1425c231c: neg r8d
    *(bytes<0>*)<sym> = t736;

    // 0x1425c231f: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t737;

    // 0x1425c232d: cmp ecx, r10d
    *(bytes<0>*)<sym> = t738;

    // 0x1425c2342: movzx ecx, dil
    *(bytes<0>*)<sym> = t739;
    *(bytes<0>*)<sym> = t740;

    // 0x1425c235a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t741;
    *(uint8_t*)0x7fff001fedb6 = t742;
    *(uint8_t*)0x7fff001fedb5 = t743;
    *(uint8_t*)0x7fff001fedb4 = t744;
    *(uint8_t*)0x7fff001fedb3 = t745;
    *(uint8_t*)0x7fff001fedb2 = t746;
    *(uint8_t*)0x7fff001fedb1 = t747;
    *(uint64_t*)0x7fff001fedb0 = v7764;

    // 0x1425c23a0: and ecx, r15d
    *(bytes<0>*)<sym> = t748;

    // 0x1425c23a3: lea r8d, [rdx + r15]
    *(bytes<0>*)<sym> = t749;

    // 0x1425c23aa: sub r8d, ecx
    *(bytes<0>*)<sym> = t750;

    // 0x1425c23ad: and r12d, r11d
    *(bytes<0>*)<sym> = t751;

    // 0x1425c23b0: and r8d, r11d
    *(bytes<0>*)<sym> = t752;

    // 0x1425c23bc: cmp edx, r12d
    *(bytes<0>*)<sym> = t753;

    // 0x1425c23ca: add ecx, r10d
    *(bytes<0>*)<sym> = t754;

    // 0x1425c23cd: add ecx, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t755;

    // 0x1425c23d3: add ecx, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t756;

    // 0x1425c23d9: add ecx, edi
    *(bytes<0>*)<sym> = t757;

    // 0x1425c23dd: and ebx, r11d
    *(bytes<0>*)<sym> = t758;

    // 0x1425c23e7: and edx, r10d
    *(bytes<0>*)<sym> = t759;

    // 0x1425c23ed: cmp r8d, r12d
    *(bytes<0>*)<sym> = t760;

    // 0x1425c23f4: add edx, r9d
    *(bytes<0>*)<sym> = t761;

    // 0x1425c23f7: sub ecx, edx
    *(bytes<0>*)<sym> = t762;

    // 0x1425c2403: and r12d, r11d
    *(bytes<0>*)<sym> = t763;

    // 0x1425c240d: add r10d, edi
    *(bytes<0>*)<sym> = t764;

    // 0x1425c2410: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t765;

    // 0x1425c241e: cmp dword ptr [rbp - 0x90], ebx
    *(bytes<0>*)<sym> = t766;

    // 0x1425c2443: movups xmmword ptr [r13 + rsi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x8f;
    *(uint8_t*)0x7fff001fed26 = 0x70;
    *(uint8_t*)0x7fff001fed25 = 0x8c;
    *(uint8_t*)0x7fff001fed24 = 0xad;
    *(uint8_t*)0x7fff001fed23 = 0x28;
    *(uint8_t*)0x7fff001fed22 = 0x55;
    *(uint8_t*)0x7fff001fed21 = 0x8c;
    *(uint128_t*)0x7fff001fed20 = 0x8f708cad28558ce8;

    // 0x1425c2458: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t767;

    // 0x1425c2465: cmp r12d, ebx
    *(bytes<0>*)<sym> = t768;

    // 0x1425c2479: movzx ecx, cl
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x1425c249d: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8225;

    // 0x1425c24d5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t771;
    *(uint8_t*)0x7fff001fed76 = t772;
    *(uint8_t*)0x7fff001fed75 = t773;
    *(uint8_t*)0x7fff001fed74 = t774;
    *(uint8_t*)0x7fff001fed73 = t775;
    *(uint8_t*)0x7fff001fed72 = t776;
    *(uint8_t*)0x7fff001fed71 = t777;
    *(uint64_t*)0x7fff001fed70 = v8293;

    // 0x1425c2595: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xf6ff666a;

    // 0x1425c259e: cmp esi, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1425c25c5: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x689b1ed;

    // 0x1425c25d1: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x689b1ed;

    // 0x1425c25d9: cmp r11d, esi
    *(bytes<0>*)<sym> = 0xf9700000;

    // 0x1425c25e4: test ecx, 0xff00001
    *(bytes<0>*)<sym> = 0x9700000;

    // 0x1425c2679: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t778;
    *(uint8_t*)0x7fff001fee46 = t779;
    *(uint8_t*)0x7fff001fee45 = t780;
    *(uint8_t*)0x7fff001fee44 = t781;
    *(uint8_t*)0x7fff001fee43 = t782;
    *(uint8_t*)0x7fff001fee42 = t783;
    *(uint8_t*)0x7fff001fee41 = t784;
    *(uint64_t*)0x7fff001fee40 = v8802;

    // 0x1425c2681: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t785;
    *(uint8_t*)0x7fff001fee4e = t786;
    *(uint8_t*)0x7fff001fee4d = t787;
    *(uint8_t*)0x7fff001fee4c = t788;
    *(uint8_t*)0x7fff001fee4b = t789;
    *(uint8_t*)0x7fff001fee4a = t790;
    *(uint8_t*)0x7fff001fee49 = t791;
    *(uint64_t*)0x7fff001fee48 = v8815;

    // 0x1425c2686: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t792;
    *(uint8_t*)0x7fff001fee76 = t793;
    *(uint8_t*)0x7fff001fee75 = t794;
    *(uint8_t*)0x7fff001fee74 = t795;
    *(uint8_t*)0x7fff001fee73 = t796;
    *(uint8_t*)0x7fff001fee72 = t797;
    *(uint8_t*)0x7fff001fee71 = t798;
    *(uint64_t*)0x7fff001fee70 = v7836;

    // 0x1425c2692: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t799;
    *(uint8_t*)0x7fff001fee96 = t800;
    *(uint8_t*)0x7fff001fee95 = t801;
    *(uint8_t*)0x7fff001fee94 = t802;
    *(uint8_t*)0x7fff001fee93 = t803;
    *(uint8_t*)0x7fff001fee92 = t804;
    *(uint8_t*)0x7fff001fee91 = t805;
    *(uint64_t*)0x7fff001fee90 = v8839;

    // 0x1425c2697: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t806;
    *(uint8_t*)0x7fff001feece = t807;
    *(uint8_t*)0x7fff001feecd = t808;
    *(uint8_t*)0x7fff001feecc = t809;
    *(uint8_t*)0x7fff001feecb = t810;
    *(uint8_t*)0x7fff001feeca = t811;
    *(uint8_t*)0x7fff001feec9 = t812;
    *(uint64_t*)0x7fff001feec8 = v8357;

    // 0x1425c269f: mov qword ptr [r12 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8448;

    // 0x1425c26a7: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t813;
    *(uint8_t*)0x7fff001fef2e = t814;
    *(uint8_t*)0x7fff001fef2d = t815;
    *(uint8_t*)0x7fff001fef2c = t816;
    *(uint8_t*)0x7fff001fef2b = t817;
    *(uint8_t*)0x7fff001fef2a = t818;
    *(uint8_t*)0x7fff001fef29 = t819;
    *(uint64_t*)0x7fff001fef28 = v8728;

    // 0x1425c26af: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8744;

    // 0x1425c26c3: movzx ecx, cl
    *(bytes<0>*)<sym> = t820;
    *(bytes<0>*)<sym> = t821;

    // 0x1425c26c6: and ecx, eax
    *(bytes<0>*)<sym> = t822;

    // 0x1425c2757: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t823;
    *(uint8_t*)0x7fff001fef3e = t824;
    *(uint8_t*)0x7fff001fef3d = t825;
    *(uint8_t*)0x7fff001fef3c = t826;
    *(uint8_t*)0x7fff001fef3b = t827;
    *(uint8_t*)0x7fff001fef3a = t828;
    *(uint8_t*)0x7fff001fef39 = t829;
    *(uint64_t*)0x7fff001fef38 = v9078;

    // 0x1425c27e7: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t830;
    *(uint8_t*)0x7fff001fef46 = t831;
    *(uint8_t*)0x7fff001fef45 = t832;
    *(uint8_t*)0x7fff001fef44 = t833;
    *(uint8_t*)0x7fff001fef43 = t834;
    *(uint8_t*)0x7fff001fef42 = t835;
    *(uint8_t*)0x7fff001fef41 = t836;
    *(uint64_t*)0x7fff001fef40 = v9251;

    // 0x1425c2807: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t837;
    *(uint8_t*)0x7fff001fef66 = t838;
    *(uint8_t*)0x7fff001fef65 = t839;
    *(uint8_t*)0x7fff001fef64 = t840;
    *(uint8_t*)0x7fff001fef63 = t841;
    *(uint8_t*)0x7fff001fef62 = t842;
    *(uint8_t*)0x7fff001fef61 = t843;
    *(uint64_t*)0x7fff001fef60 = v9286;

    // 0x1425c2827: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t844;
    *(uint8_t*)0x7fff001fef96 = t845;
    *(uint8_t*)0x7fff001fef95 = t846;
    *(uint8_t*)0x7fff001fef94 = t847;
    *(uint8_t*)0x7fff001fef93 = t848;
    *(uint8_t*)0x7fff001fef92 = t849;
    *(uint8_t*)0x7fff001fef91 = t850;
    *(uint64_t*)0x7fff001fef90 = v9321;

    // 0x1425c28ab: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t851;
    *(uint8_t*)0x7fff001fef9e = t852;
    *(uint8_t*)0x7fff001fef9d = t853;
    *(uint8_t*)0x7fff001fef9c = t854;
    *(uint8_t*)0x7fff001fef9b = t855;
    *(uint8_t*)0x7fff001fef9a = t856;
    *(uint8_t*)0x7fff001fef99 = t857;
    *(uint64_t*)0x7fff001fef98 = v9356;

    // 0x1425c28b3: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9470;

    // 0x1425c28bb: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9462;

    // 0x1425c292e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t858;
    *(uint8_t*)0x7fff001fefb6 = t859;
    *(uint8_t*)0x7fff001fefb5 = t860;
    *(uint8_t*)0x7fff001fefb4 = t861;
    *(uint8_t*)0x7fff001fefb3 = t862;
    *(uint8_t*)0x7fff001fefb2 = t863;
    *(uint8_t*)0x7fff001fefb1 = t864;
    *(uint64_t*)0x7fff001fefb0 = v9611;

    // 0x1425c29c4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t865;
    *(uint8_t*)0x7fff001fefde = t866;
    *(uint8_t*)0x7fff001fefdd = t867;
    *(uint8_t*)0x7fff001fefdc = t868;
    *(uint8_t*)0x7fff001fefdb = t869;
    *(uint8_t*)0x7fff001fefda = t870;
    *(uint8_t*)0x7fff001fefd9 = t871;
    *(uint64_t*)0x7fff001fefd8 = v9782;

    // 0x1425c29e0: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t872;
    *(uint8_t*)0x7fff001fefe6 = t873;
    *(uint8_t*)0x7fff001fefe5 = t874;
    *(uint8_t*)0x7fff001fefe4 = t875;
    *(uint8_t*)0x7fff001fefe3 = t876;
    *(uint8_t*)0x7fff001fefe2 = t877;
    *(uint8_t*)0x7fff001fefe1 = t878;
    *(uint64_t*)0x7fff001fefe0 = v9811;

    // 0x14047284c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x140472851;

    // 0x140472859: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x14047285d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t879;
    *(uint8_t*)0x7fff001feff6 = t880;
    *(uint8_t*)0x7fff001feff5 = t881;
    *(uint8_t*)0x7fff001feff4 = t882;
    *(uint8_t*)0x7fff001feff3 = t883;
    *(uint8_t*)0x7fff001feff2 = t884;
    *(uint8_t*)0x7fff001feff1 = t885;
    *(uint64_t*)0x7fff001feff0 = v10078;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t886;
    *(uint8_t*)0x7fff001fefee = t887;
    *(uint8_t*)0x7fff001fefed = t888;
    *(uint8_t*)0x7fff001fefec = t889;
    *(uint8_t*)0x7fff001fefeb = t890;
    *(uint8_t*)0x7fff001fefea = t891;
    *(uint8_t*)0x7fff001fefe9 = t892;
    *(uint64_t*)0x7fff001fefe8 = v10110;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t893;
    *(uint8_t*)0x7fff001fefe6 = t894;
    *(uint8_t*)0x7fff001fefe5 = t895;
    *(uint8_t*)0x7fff001fefe4 = t896;
    *(uint8_t*)0x7fff001fefe3 = t897;
    *(uint8_t*)0x7fff001fefe2 = t898;
    *(uint8_t*)0x7fff001fefe1 = t899;
    *(uint64_t*)0x7fff001fefe0 = v10108;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;
```
