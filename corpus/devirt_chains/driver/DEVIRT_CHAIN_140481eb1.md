# Devirtualized pseudocode — chain driver_140481eb1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140481eb1` |
| seed | `0x4b03b5db0dc8b97a` |
| insns_emulated | `4000` |
| expected_insns | `1294` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a70` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1235 |
| raw mem_writes | 6754 |
| stmts after lifting | 7989 |
| constant-only writes before fold | 6622 |
| constant-only writes after fold  | 6622 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 5966 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a72
```

## CSE common sub-expressions

```
    t1 = (v2986 * v2984)
    t2 = (v2988 + v2053)
    t3 = (v3520 * v3203)
    t4 = (v3526 >> 0x1b)
    t5 = zext<?>(v3535)
    t6 = zext<?>(v3542)
    t7 = concat(0x0, ((v3559 == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3567)
    t9 = concat(0x0, ((v3582 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3586)
   t11 = zext<?>(v3594)
   t12 = zext<?>(v3610)
   t13 = concat(0x0, ((v3629 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3637)
   t15 = concat(0x0, ((v3663 == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3667)
   t17 = zext<?>(v3675)
   t18 = zext<?>(v3684)
   t19 = zext<?>(v3692)
   t20 = concat(0x0, ((v3713 == 0) ? 0x1 : 0x0))
   t21 = zext<?>(v3717)
   t22 = zext<?>(v3736)
   t23 = zext<?>(v3739)
   t24 = zext<?>(v3755)
   t25 = concat(0x0, ((v3761 == 0) ? 0x1 : 0x0))
   t26 = zext<?>(v3765)
   t27 = zext<?>(v3774)
   t28 = zext<?>(v3797)
   t29 = concat(0x0, ((v3803 == 0) ? 0x1 : 0x0))
   t30 = concat(0x0, ((v3803 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3809)
   t32 = zext<?>(v3817)
   t33 = zext<?>(v3825)
   t34 = zext<?>(v3834)
   t35 = zext<?>(v3845)
   t36 = zext<?>(v3855)
   t37 = zext<?>(v3864)
   t38 = zext<?>(v3868)
   t39 = concat(0x0, (((~(v3880) & ~(v3884)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3888)
   t41 = zext<?>(v3897)
   t42 = concat(0x0, (((~(v3925) & ~(v3929)) == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3933)
   t44 = zext<?>(v3944)
   t45 = concat(0x0, (((~(v3961) & ~(v3965)) == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3971)
   t47 = zext<?>(v3991)
   t48 = zext<?>(v3999)
   t49 = concat(0x0, ((v4020 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4024)
   t51 = zext<?>(v4032)
   t52 = concat(extract<63:8>(v4000), (((~(v4042) & ~(v4046)) == 1) ? 0x1 : 0x0))
   t53 = concat(0x0, ((((~(v3925) & ~(v3929)) == 1) ? 0x1 : 0x0) | (((~(v4042) & ~(v4046)) == 1) ? 0x1 : 0x0)))
   t54 = zext<?>(v4058)
   t55 = zext<?>(v4061)
   t56 = zext<?>(v4081)
   t57 = zext<?>(v4084)
   t58 = zext<?>(v4093)
   t59 = (v3522 >> 0x36)
   t60 = zext<?>(v4111)
   t61 = (v3934 << 0x1b)
   t62 = (v3869 | v4131)
   t63 = (v4145 & v4138)
   t64 = (v4094 << 0x36)
   t65 = (v4147 | v4156)
   t66 = zext<?>(v4170)
   t67 = zext<?>(v4178)
   t68 = (v4102 >> 0x3f)
   t69 = zext<?>(v4195)
   t70 = zext<?>(v4203)
   t71 = concat(extract<63:8>(v4186), (extract<7:0>(v4186) ^ extract<7:0>(v4203)))
   t72 = concat(extract<63:8>(v4218), (extract<7:0>(v4203) ^ extract<7:0>(v4178)))
   t73 = concat(extract<63:8>(v4218), ((extract<7:0>(v4203) ^ extract<7:0>(v4178)) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))))
   t74 = (v4236 ^ v4234)
   t75 = (v4238 * v4234)
   t76 = (v4249 >> 0x3c)
   t77 = (v4258 >> 0x20)
   t78 = (v4260 >> (zext<64>(extract<7:0>(v4251)) & 0x3f))
   t79 = concat(extract<63:8>(v4218), (((extract<7:0>(v4203) ^ extract<7:0>(v4178)) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))) ^ extract<7:0>(v4178)))
   t80 = (v4267 ^ v4245)
   t81 = (v4281 * v4234)
   t82 = (v4294 ^ v4292)
   t83 = (v4296 * v4292)
   t84 = (v4307 >> 0x3c)
   t85 = (v4316 >> 0x20)
   t86 = (v4318 >> (zext<64>(extract<7:0>(v4309)) & 0x3f))
   t87 = (v4325 ^ v4303)
   t88 = (v4332 * v4292)
   t89 = (v4339 ^ v4288)
   t90 = (v4350 ^ v4343)
   t91 = (v4361 ^ v4359)
   t92 = (v4363 * v4359)
   t93 = (v4374 >> 0x3c)
   t94 = (v4383 >> 0x20)
   t95 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t96 = (v4392 ^ v4370)
   t97 = (v4399 * v4359)
   t98 = (v4406 ^ v4288)
   t99 = (v4417 ^ v4410)
  t100 = (v4163 ^ v4426)
  t101 = (v4428 * v4426)
  t102 = (v4439 >> 0x3c)
  t103 = (v4448 >> 0x20)
  t104 = (v4450 >> (zext<64>(extract<7:0>(v4441)) & 0x3f))
  t105 = (v4419 | v4352)
  t106 = (v4457 ^ v4435)
  t107 = (v4471 * v4426)
  t108 = (v4478 ^ v4288)
  t109 = (v4489 ^ v4482)
  t110 = (v4491 | v4464)
  t111 = concat(extract<63:8>(v4218), ~((((extract<7:0>(v4203) ^ extract<7:0>(v4178)) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))) ^ extract<7:0>(v4178))))
  t112 = concat(extract<63:8>(v4352), ((v4503 == 0) ? 0x1 : 0x0))
  t113 = concat(extract<63:8>(v4352), (((v4503 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4203) ^ extract<7:0>(v4178)) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))) ^ extract<7:0>(v4178)))))
  t114 = concat(extract<63:8>(v4204), (extract<7:0>(v4203) ^ (((v4503 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4203) ^ extract<7:0>(v4178)) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))) ^ extract<7:0>(v4178))))))
  t115 = concat(extract<63:8>(v4204), ((extract<7:0>(v4203) ^ (((v4503 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4203) ^ extract<7:0>(v4178)) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))) ^ extract<7:0>(v4178))))) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))))
  t116 = concat(extract<63:8>(v4204), (((extract<7:0>(v4203) ^ (((v4503 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4203) ^ extract<7:0>(v4178)) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))) ^ extract<7:0>(v4178))))) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))) ^ (((v4503 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4203) ^ extract<7:0>(v4178)) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))) ^ extract<7:0>(v4178))))))
  t117 = zext<?>(v4727)
  t118 = (v4732 * v4730)
  t119 = (v5040 * v4734)
  t120 = (v5048 + v5042)
  t121 = (v5100 + v5092)
  t122 = (v5092 + v5456)
  t123 = (v5474 - v5127)
  t124 = (v5495 + v5487)
  t125 = (v5567 - v5554)
  t126 = (v5577 + v5569)
  t127 = (v5520 * v5617)
  t128 = (v5638 - 0x1)
  t129 = (v5647 >> 0x21)
  t130 = (v5636 & v5656)
  t131 = concat(0x0, (((~(v5674) & ~(v5678)) == 1) ? 0x1 : 0x0))
  t132 = (v5640 & v5656)
  t133 = zext<?>(v5697)
  t134 = zext<?>(v5700)
  t135 = (v5718 + v5617)
  t136 = (v5720 + v5711)
  t137 = (v5698 << 0x21)
  t138 = (v5736 | v5658)
  t139 = zext<?>(v5750)
  t140 = zext<?>(v5758)
  t141 = zext<?>(v5766)
  t142 = (v5728 >> 0x3f)
  t143 = (v5783 ^ v5781)
  t144 = (v5785 * v5781)
  t145 = (v5796 >> 0x3c)
  t146 = (v5805 >> 0x20)
  t147 = (v5807 >> (zext<64>(extract<7:0>(v5798)) & 0x3f))
  t148 = zext<?>(v5821)
  t149 = concat(extract<63:8>(v5822), (extract<7:0>(v5774) & extract<7:0>(v5766)))
  t150 = concat(extract<63:8>(v5822), ((extract<7:0>(v5774) & extract<7:0>(v5766)) ^ extract<7:0>(v5766)))
  t151 = (v5814 ^ v5792)
  t152 = (v5838 * v5781)
  t153 = (v5851 ^ v5849)
  t154 = (v5853 * v5849)
  t155 = (v5864 >> 0x3c)
  t156 = (v5873 >> 0x20)
  t157 = (v5875 >> (zext<64>(extract<7:0>(v5866)) & 0x3f))
  t158 = (v5882 ^ v5860)
  t159 = (v5889 * v5849)
  t160 = (v5845 ^ v5896)
  t161 = (v5909 ^ v5907)
  t162 = (v5911 * v5907)
  t163 = (v5922 >> 0x3c)
  t164 = (v5931 >> 0x20)
  t165 = (v5933 >> (zext<64>(extract<7:0>(v5924)) & 0x3f))
  t166 = (v5947 ^ v5900)
  t167 = (v5940 ^ v5918)
  t168 = (v5956 * v5907)
  t169 = (v5963 ^ v5896)
  t170 = (v5743 ^ v5974)
  t171 = (v5976 * v5974)
  t172 = (v5987 >> 0x3c)
  t173 = (v5996 >> 0x20)
  t174 = (v5998 >> (zext<64>(extract<7:0>(v5989)) & 0x3f))
  t175 = (v6012 ^ v5967)
  t176 = (v6014 | v5949)
  t177 = (v6005 ^ v5983)
  t178 = (v6028 * v5974)
  t179 = (v6035 ^ v5896)
  t180 = (v6046 ^ v6039)
  t181 = (v6048 | v6021)
  t182 = concat(extract<63:8>(v5896), ((v6060 == 0) ? 0x1 : 0x0))
  t183 = (v6072 + v6064)
  t184 = (v6086 ^ v6082)
  t185 = (v6088 * v6082)
  t186 = (v6099 >> 0x3c)
  t187 = (v6108 >> 0x20)
  t188 = (v6110 >> (zext<64>(extract<7:0>(v6101)) & 0x3f))
  t189 = (v6126 ^ v6124)
  t190 = (v6128 * v6124)
  t191 = (v6139 >> 0x3c)
  t192 = (v6148 >> 0x20)
  t193 = (v6150 >> (zext<64>(extract<7:0>(v6141)) & 0x3f))
  t194 = (v6117 ^ v6095)
  t195 = (v6164 * v6082)
  t196 = (v6157 ^ v6135)
  t197 = (v6175 * v6124)
  t198 = concat(extract<63:8>(v5822), ~(((extract<7:0>(v5774) & extract<7:0>(v5766)) ^ extract<7:0>(v5766))))
  t199 = concat(extract<63:8>(v5896), (((v6060 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5774) & extract<7:0>(v5766)) ^ extract<7:0>(v5766)))))
  t200 = concat(extract<63:8>(v5774), (extract<7:0>(v5774) & (((v6060 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5774) & extract<7:0>(v5766)) ^ extract<7:0>(v5766))))))
  t201 = concat(extract<63:8>(v5774), ((extract<7:0>(v5774) & (((v6060 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5774) & extract<7:0>(v5766)) ^ extract<7:0>(v5766))))) ^ (((v6060 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5774) & extract<7:0>(v5766)) ^ extract<7:0>(v5766))))))
  t202 = zext<?>(v6210)
  t203 = (v6171 ^ v6182)
  t204 = concat(extract<63:8>(v6244), ((v6259 == 1) ? 0x1 : 0x0))
  t205 = (v6265 ^ v6263)
  t206 = (v6267 * v6263)
  t207 = (v6278 >> 0x3c)
  t208 = (v6287 >> 0x20)
  t209 = (v6289 >> (zext<64>(extract<7:0>(v6280)) & 0x3f))
  t210 = (v6296 ^ v6274)
  t211 = (v6303 * v6263)
  t212 = (v6310 ^ v6182)
  t213 = concat(extract<63:8>(v5896), ((v6329 == 1) ? 0x1 : 0x0))
  t214 = (v6339 ^ v6337)
  t215 = (v6341 * v6337)
  t216 = (v6352 >> 0x3c)
  t217 = (v6361 >> 0x20)
  t218 = (v6363 >> (zext<64>(extract<7:0>(v6354)) & 0x3f))
  t219 = (v6370 ^ v6348)
  t220 = (v6377 * v6337)
  t221 = (v6384 ^ v6182)
  t222 = concat(0xe2226ee5b36274, ((v6403 == 1) ? 0x1 : 0x0))
  t223 = (v6413 ^ v6411)
  t224 = (v6415 * v6411)
  t225 = (v6426 >> 0x3c)
  t226 = (v6435 >> 0x20)
  t227 = (v6437 >> (zext<64>(extract<7:0>(v6428)) & 0x3f))
  t228 = (v6444 ^ v6422)
  t229 = (v6451 * v6411)
  t230 = (v6458 ^ v6182)
  t231 = (v5092 + v6462)
  t232 = (v6480 - v5127)
  t233 = (v6522 + v6514)
  t234 = (v4747 + v3019)
  t235 = (v6540 + v5554)
  t236 = (v6572 + v6564)
  t237 = zext<?>(v6582)
  t238 = concat(extract<63:8>(v6583), (((v6329 == 1) ? 0x1 : 0x0) & ((v6259 == 1) ? 0x1 : 0x0)))
  t239 = concat(extract<63:8>(v6583), ((((v6329 == 1) ? 0x1 : 0x0) & ((v6259 == 1) ? 0x1 : 0x0)) & ((v6403 == 1) ? 0x1 : 0x0)))
  t240 = zext<?>(v6600)
  t241 = (v6648 * v6084)
  t242 = (v6783 * v6785)
  t243 = (v6793 * v6785)
  t244 = (v6787 + v6808)
  t245 = (v6800 - v6808)
  t246 = (v7000 * v7002)
  t247 = (v7008 * v7002)
  t248 = (v7014 + v7010)
  t249 = concat(extract<63:8>(v7033), ~(v6209))
  t250 = zext<?>(v7038)
  t251 = zext<?>(v7041)
  t252 = (v7026 | v7042)
  t253 = (v7049 * v7016)
  t254 = (v7060 + v7004)
  t255 = (v7062 + v7056)
  t256 = concat(extract<63:8>(v6244), (((v6259 == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0)))
  t257 = concat(extract<63:8>(v6244), ((((v6259 == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0)) & ((v6329 == 1) ? 0x1 : 0x0)))
  t258 = zext<?>(v7174)
  t259 = (v7184 | v7042)
  t260 = (v7198 * v7191)
  t261 = (v7204 * v7191)
  t262 = (v7229 + v7206)
  t263 = ((v7239 + v7200) + zext<?>(v7233))
  t264 = (v7994 * v7803)
  t265 = (v8002 - v3019)
  t266 = (v8012 + v8004)
  t267 = (v8036 * v7996)
  t268 = (v8050 * v8052)
  t269 = (v8024 + v8073)
  t270 = (v8104 + v8044)
  t271 = (v8137 + v8129)
  t272 = (v8129 - v8149)
  t273 = (v8183 + v8164)
  t274 = (v8225 * v8223)
  t275 = (v8227 + v8054)
  t276 = (v8219 * v8048)
  t277 = (v8243 * v8052)
  t278 = (v8245 + v8239)
  t279 = (v8277 * v8052)
  t280 = (v8052 * v8223)
  t281 = (v8279 + v8269)
  t282 = (v8283 + v8269)
  t283 = (v8354 | v7996)
  t284 = (v8455 * v8457)
  t285 = (v8457 - v8448)
  t286 = (v8471 + v8463)
  t287 = (v8459 - v8448)
  t288 = (v8489 - v8485)
  t289 = (v8505 + v8497)
  t290 = (v8473 - v8485)
  t291 = (v8485 + v8448)
  t292 = (v8551 + v8543)
  t293 = (v8586 << 0x1b)
  t294 = (v8595 | v8588)
  t295 = zext<?>(v8606)
  t296 = (v8615 & v8597)
  t297 = (v8607 << 0x36)
  t298 = (v8617 | v8624)
  t299 = (v8638 * v8631)
  t300 = (v7996 * v8631)
  t301 = (v8648 * v8644)
  t302 = (v8650 + v8640)
  t303 = (v8662 * v8644)
  t304 = (v8670 * v8631)
  t305 = (v8631 * v8668)
  t306 = (v8672 + v8664)
  t307 = (v8676 + v8664)
  t308 = (v8741 + v8723)
  t309 = (v8749 - v8723)
  t310 = (v8798 * v8800)
  t311 = (v8812 * v8806)
  t312 = (v8814 + v8802)
  t313 = (v8800 * v8810)
  t314 = (v8806 * v8796)
  t315 = (v8830 + v8836)
  t316 = (v8884 * v8886)
  t317 = (v8892 * v8886)
  t318 = concat(extract<63:8>(v8898), ~(v4726))
  t319 = zext<?>(v8903)
  t320 = zext<?>(v8906)
  t321 = (v8921 * v8923)
  t322 = (v8914 * v8923)
  t323 = (v8933 * v8929)
  t324 = (v8935 + v8925)
  t325 = (v8949 * v8947)
  t326 = (v8965 * v8929)
  t327 = (v8957 + v8967)
  t328 = (v8983 * v8951)
  t329 = (v8990 + v8967)
  t330 = (v8939 + v8979)
  t331 = (v8994 - v8979)
  t332 = (v9051 + v9043)
  t333 = (v9077 + v9069)
  t334 = (v9043 + v6462)
  t335 = (v9115 + v9107)
  t336 = (v8888 + v9125)
  t337 = (v9167 + v9159)
  t338 = (v9269 + v9261)
  t339 = (v9291 + v9283)
  t340 = (v9315 + v9313)
  t341 = (v8894 + v2954)
  t342 = (v9337 + v8149)
  t343 = (v9385 + v9377)
  t344 = (v9387 + v6614)
  t345 = (v9569 * v9567)
  t346 = (v9575 >> 0x20)
  t347 = (v9584 >> 0x3c)
  t348 = (v9577 >> (zext<64>(extract<7:0>(v9586)) & 0x3f))
  t349 = (v9593 ^ v9571)
  t350 = (v9602 * v9567)
  t351 = (v9609 ^ v9563)
  t352 = (v9634 * v9613)
  t353 = -(v9636)
  t354 = (v9652 * v9613)
  t355 = (v9658 ^ v9563)
  t356 = (v9660 ^ v9654)
  t357 = (v9674 * v9613)
  t358 = (v9680 - v9676)
  t359 = extract<63:56>(v2048)
  t360 = extract<55:48>(v2048)
  t361 = extract<47:40>(v2048)
  t362 = extract<39:32>(v2048)
  t363 = extract<31:24>(v2048)
  t364 = extract<23:16>(v2048)
  t365 = extract<15:8>(v2048)
  t366 = extract<63:56>(v2050)
  t367 = extract<55:48>(v2050)
  t368 = extract<47:40>(v2050)
  t369 = extract<39:32>(v2050)
  t370 = extract<31:24>(v2050)
  t371 = extract<23:16>(v2050)
  t372 = extract<15:8>(v2050)
  t373 = extract<63:56>(v2054)
  t374 = extract<55:48>(v2054)
  t375 = extract<47:40>(v2054)
  t376 = extract<39:32>(v2054)
  t377 = extract<31:24>(v2054)
  t378 = extract<23:16>(v2054)
  t379 = extract<15:8>(v2054)
  t380 = extract<63:56>(v2058)
  t381 = extract<55:48>(v2058)
  t382 = extract<47:40>(v2058)
  t383 = extract<39:32>(v2058)
  t384 = extract<31:24>(v2058)
  t385 = extract<23:16>(v2058)
  t386 = extract<15:8>(v2058)
  t387 = extract<63:56>(v2056)
  t388 = extract<55:48>(v2056)
  t389 = extract<47:40>(v2056)
  t390 = extract<39:32>(v2056)
  t391 = extract<31:24>(v2056)
  t392 = extract<23:16>(v2056)
  t393 = extract<15:8>(v2056)
  t394 = extract<63:56>(v2051)
  t395 = extract<55:48>(v2051)
  t396 = extract<47:40>(v2051)
  t397 = extract<39:32>(v2051)
  t398 = extract<31:24>(v2051)
  t399 = extract<23:16>(v2051)
  t400 = extract<15:8>(v2051)
  t401 = extract<63:56>(v2053)
  t402 = extract<55:48>(v2053)
  t403 = extract<47:40>(v2053)
  t404 = extract<39:32>(v2053)
  t405 = extract<31:24>(v2053)
  t406 = extract<23:16>(v2053)
  t407 = extract<15:8>(v2053)
  t408 = extract<63:56>(v2055)
  t409 = extract<55:48>(v2055)
  t410 = extract<47:40>(v2055)
  t411 = extract<39:32>(v2055)
  t412 = extract<31:24>(v2055)
  t413 = extract<23:16>(v2055)
  t414 = extract<15:8>(v2055)
  t415 = extract<63:56>(v2057)
  t416 = extract<55:48>(v2057)
  t417 = extract<47:40>(v2057)
  t418 = extract<39:32>(v2057)
  t419 = extract<31:24>(v2057)
  t420 = extract<23:16>(v2057)
  t421 = extract<15:8>(v2057)
  t422 = extract<63:56>(v2403)
  t423 = extract<55:48>(v2403)
  t424 = extract<47:40>(v2403)
  t425 = extract<39:32>(v2403)
  t426 = extract<31:24>(v2403)
  t427 = extract<23:16>(v2403)
  t428 = extract<15:8>(v2403)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2049)
  t437 = extract<55:48>(v2049)
  t438 = extract<47:40>(v2049)
  t439 = extract<39:32>(v2049)
  t440 = extract<31:24>(v2049)
  t441 = extract<23:16>(v2049)
  t442 = extract<15:8>(v2049)
  t443 = extract<63:56>(v2792)
  t444 = extract<55:48>(v2792)
  t445 = extract<47:40>(v2792)
  t446 = extract<39:32>(v2792)
  t447 = extract<31:24>(v2792)
  t448 = extract<23:16>(v2792)
  t449 = extract<15:8>(v2792)
  t450 = extract<63:56>(v2992)
  t451 = extract<55:48>(v2992)
  t452 = extract<47:40>(v2992)
  t453 = extract<39:32>(v2992)
  t454 = extract<31:24>(v2992)
  t455 = extract<23:16>(v2992)
  t456 = extract<15:8>(v2992)
  t457 = extract<63:56>(v3032)
  t458 = extract<55:48>(v3032)
  t459 = extract<47:40>(v3032)
  t460 = extract<39:32>(v3032)
  t461 = extract<31:24>(v3032)
  t462 = extract<23:16>(v3032)
  t463 = extract<15:8>(v3032)
  t464 = extract<63:56>(v3058)
  t465 = extract<55:48>(v3058)
  t466 = extract<47:40>(v3058)
  t467 = extract<39:32>(v3058)
  t468 = extract<31:24>(v3058)
  t469 = extract<23:16>(v3058)
  t470 = extract<15:8>(v3058)
  t471 = extract<63:56>(v3071)
  t472 = extract<55:48>(v3071)
  t473 = extract<47:40>(v3071)
  t474 = extract<39:32>(v3071)
  t475 = extract<31:24>(v3071)
  t476 = extract<23:16>(v3071)
  t477 = extract<15:8>(v3071)
  t478 = extract<63:56>(v3112)
  t479 = extract<55:48>(v3112)
  t480 = extract<47:40>(v3112)
  t481 = extract<39:32>(v3112)
  t482 = extract<31:24>(v3112)
  t483 = extract<23:16>(v3112)
  t484 = extract<15:8>(v3112)
  t485 = extract<63:56>(v3138)
  t486 = extract<55:48>(v3138)
  t487 = extract<47:40>(v3138)
  t488 = extract<39:32>(v3138)
  t489 = extract<31:24>(v3138)
  t490 = extract<23:16>(v3138)
  t491 = extract<15:8>(v3138)
  t492 = extract<63:56>(v3164)
  t493 = extract<55:48>(v3164)
  t494 = extract<47:40>(v3164)
  t495 = extract<39:32>(v3164)
  t496 = extract<31:24>(v3164)
  t497 = extract<23:16>(v3164)
  t498 = extract<15:8>(v3164)
  t499 = extract<63:56>(v3190)
  t500 = extract<55:48>(v3190)
  t501 = extract<47:40>(v3190)
  t502 = extract<39:32>(v3190)
  t503 = extract<31:24>(v3190)
  t504 = extract<23:16>(v3190)
  t505 = extract<15:8>(v3190)
  t506 = extract<63:56>(v3203)
  t507 = extract<55:48>(v3203)
  t508 = extract<47:40>(v3203)
  t509 = extract<39:32>(v3203)
  t510 = extract<31:24>(v3203)
  t511 = extract<23:16>(v3203)
  t512 = extract<15:8>(v3203)
  t513 = extract<31:0>((0x3f + v3522))
  t514 = (v3535 & 0x7ffffff)
  t515 = (v3542 - 0x3f)
  t516 = extract<31:0>((v3565 + v3528))
  t517 = (v3567 & 0x7ffffff)
  t518 = (extract<31:0>(v3584) & extract<31:0>(v3565))
  t519 = extract<31:0>((v3522 + v3538))
  t520 = extract<63:56>(v3595)
  t521 = extract<55:48>(v3595)
  t522 = extract<47:40>(v3595)
  t523 = extract<39:32>(v3595)
  t524 = extract<31:24>((v3522 + v3538))
  t525 = extract<23:16>((v3522 + v3538))
  t526 = extract<15:8>((v3522 + v3538))
  t527 = (v3594 & 0x7ffffff)
  t528 = (v3610 - 0x7ffffc0)
  t529 = extract<31:0>((v3568 + v3635))
  t530 = extract<63:56>(v3638)
  t531 = extract<55:48>(v3638)
  t532 = extract<47:40>(v3638)
  t533 = extract<39:32>(v3638)
  t534 = extract<31:24>((v3568 + v3635))
  t535 = extract<23:16>((v3568 + v3635))
  t536 = extract<15:8>((v3568 + v3635))
  t537 = (v3637 & 0x7ffffff)
  t538 = (extract<31:0>(v3665) & extract<31:0>(v3635))
  t539 = (v3567 + extract<31:0>(v3635))
  t540 = (v3675 - 0x1)
  t541 = (v3684 & 0x7ffffff)
  t542 = (v3692 - 0x7ffffff)
  t543 = (extract<31:0>(v3715) | v3667)
  t544 = extract<31:0>(v3522)
  t545 = -(v3736)
  t546 = (v3739 & 0x7ffffff)
  t547 = (extract<31:0>(v3528) + extract<31:0>(v3763))
  t548 = -(v3765)
  t549 = (v3774 & 0x7ffffff)
  t550 = (extract<31:0>(v3807) & extract<31:0>(v3763))
  t551 = (v3809 | extract<31:0>(v3805))
  t552 = (extract<31:0>(v3565) + extract<31:0>(v3635))
  t553 = (v3825 - extract<31:0>(v3763))
  t554 = (v3535 | 0x7ffffc0)
  t555 = (v3594 - v3845)
  t556 = ~(v3845)
  t557 = extract<15:0>(v3864)
  t558 = zext<?>(v3867)
  t559 = (v3755 - v3868)
  t560 = (v3834 + extract<31:0>(v3886))
  t561 = (v3855 & 0x7ffffff)
  t562 = extract<63:56>(v3898)
  t563 = extract<55:48>(v3898)
  t564 = extract<47:40>(v3898)
  t565 = extract<39:32>(v3898)
  t566 = extract<31:24>(v3897)
  t567 = extract<23:16>(v3897)
  t568 = extract<15:8>(v3897)
  t569 = (v3897 - v3610)
  t570 = (v3888 - extract<31:0>(v3931))
  t571 = (v3933 & 0x7ffffff)
  t572 = (v3797 - v3944)
  t573 = (v3637 - extract<31:0>(v3931))
  t574 = extract<63:56>(v3972)
  t575 = extract<55:48>(v3972)
  t576 = extract<47:40>(v3972)
  t577 = extract<39:32>(v3972)
  t578 = extract<31:24>(v3971)
  t579 = extract<23:16>(v3971)
  t580 = extract<15:8>(v3971)
  t581 = (0x7ffffff & v3971)
  t582 = (v3971 + extract<31:0>(v3886))
  t583 = (v3999 & 0x7ffffff)
  t584 = (extract<31:0>(v4022) & extract<31:0>(v3886))
  t585 = (v4024 | extract<31:0>(v3967))
  t586 = (v3991 - v3692)
  t587 = ((((~(v3925) & ~(v3929)) == 1) ? 0x1 : 0x0) | (((~(v4042) & ~(v4046)) == 1) ? 0x1 : 0x0))
  t588 = zext<?>(v4057)
  t589 = (v3717 - v4058)
  t590 = extract<63:56>(v4062)
  t591 = extract<55:48>(v4062)
  t592 = extract<47:40>(v4062)
  t593 = extract<39:32>(v4062)
  t594 = extract<31:24>(v4061)
  t595 = extract<23:16>(v4061)
  t596 = extract<15:8>(v4061)
  t597 = extract<31:0>((v4062 + v3587))
  t598 = (v4081 - v3817)
  t599 = (v4084 + v4032)
  t600 = (extract<31:0>(v4104) + v3586)
  t601 = extract<63:56>(v4112)
  t602 = extract<55:48>(v4112)
  t603 = extract<47:40>(v4112)
  t604 = extract<39:32>(v4112)
  t605 = extract<31:24>(v4111)
  t606 = extract<23:16>(v4111)
  t607 = extract<15:8>(v4111)
  t608 = (v4093 >> 0x9)
  t609 = (v4170 & 0x1)
  t610 = (v4111 >> 0x9)
  t611 = (v4195 & 0x1)
  t612 = (((extract<7:0>(v4203) ^ (((v4503 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4203) ^ extract<7:0>(v4178)) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))) ^ extract<7:0>(v4178))))) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))) ^ (((v4503 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4203) ^ extract<7:0>(v4178)) & (extract<7:0>(v4186) ^ extract<7:0>(v4203))) ^ extract<7:0>(v4178)))))
  t613 = zext<?>(v4726)
  t614 = extract<63:56>(v4728)
  t615 = extract<55:48>(v4728)
  t616 = extract<47:40>(v4728)
  t617 = extract<39:32>(v4728)
  t618 = extract<31:24>(v4727)
  t619 = extract<23:16>(v4727)
  t620 = extract<15:8>(v4727)
  t621 = extract<63:56>(v5127)
  t622 = extract<55:48>(v5127)
  t623 = extract<47:40>(v5127)
  t624 = extract<39:32>(v5127)
  t625 = extract<31:24>(v5127)
  t626 = extract<23:16>(v5127)
  t627 = extract<15:8>(v5127)
  t628 = extract<63:56>(v5554)
  t629 = extract<55:48>(v5554)
  t630 = extract<47:40>(v5554)
  t631 = extract<39:32>(v5554)
  t632 = extract<31:24>(v5554)
  t633 = extract<23:16>(v5554)
  t634 = extract<15:8>(v5554)
  t635 = -(v5658)
  t636 = (v5682 - v5658)
  t637 = extract<31:0>((v5680 + v5649))
  t638 = ((extract<31:0>(v5680) + extract<31:0>(v5649)) + zext<?>(v5691))
  t639 = (v5700 - 0x1)
  t640 = (v5750 >> 0x1e)
  t641 = (v5758 & 0x1)
  t642 = extract<31:0>(v5774)
  t643 = ((extract<7:0>(v5774) & (((v6060 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5774) & extract<7:0>(v5766)) ^ extract<7:0>(v5766))))) ^ (((v6060 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5774) & extract<7:0>(v5766)) ^ extract<7:0>(v5766)))))
  t644 = zext<?>(v6209)
  t645 = extract<31:24>(v6210)
  t646 = extract<23:16>(v6210)
  t647 = extract<15:8>(v6210)
  t648 = (v6244 - v6251)
  t649 = (v6314 - v6321)
  t650 = ((v6329 == 1) ? 0x1 : 0x0)
  t651 = (v6388 - v6395)
  t652 = ((v6403 == 1) ? 0x1 : 0x0)
  t653 = extract<63:56>(v6462)
  t654 = extract<55:48>(v6462)
  t655 = extract<47:40>(v6462)
  t656 = extract<39:32>(v6462)
  t657 = extract<31:24>(v6462)
  t658 = extract<23:16>(v6462)
  t659 = extract<15:8>(v6462)
  t660 = extract<31:0>(v6331)
  t661 = ((((v6329 == 1) ? 0x1 : 0x0) & ((v6259 == 1) ? 0x1 : 0x0)) & ((v6403 == 1) ? 0x1 : 0x0))
  t662 = zext<?>(v6599)
  t663 = extract<63:56>(v6614)
  t664 = extract<55:48>(v6614)
  t665 = extract<47:40>(v6614)
  t666 = extract<39:32>(v6614)
  t667 = extract<31:24>(v6614)
  t668 = extract<23:16>(v6614)
  t669 = extract<15:8>(v6614)
  t670 = extract<63:56>(v6903)
  t671 = extract<55:48>(v6903)
  t672 = extract<47:40>(v6903)
  t673 = extract<39:32>(v6903)
  t674 = extract<31:24>(v6903)
  t675 = extract<23:16>(v6903)
  t676 = extract<15:8>(v6903)
  t677 = ~(v6209)
  t678 = zext<?>(v7037)
  t679 = (v7038 & 0x1)
  t680 = extract<63:56>(v7070)
  t681 = extract<55:48>(v7070)
  t682 = extract<47:40>(v7070)
  t683 = extract<39:32>(v7070)
  t684 = extract<31:24>(v7070)
  t685 = extract<23:16>(v7070)
  t686 = extract<15:8>(v7070)
  t687 = extract<63:56>(v7144)
  t688 = extract<55:48>(v7144)
  t689 = extract<47:40>(v7144)
  t690 = extract<39:32>(v7144)
  t691 = extract<31:24>(v7144)
  t692 = extract<23:16>(v7144)
  t693 = extract<15:8>(v7144)
  t694 = ((((v6259 == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0)) & ((v6329 == 1) ? 0x1 : 0x0))
  t695 = zext<?>(v7173)
  t696 = extract<63:56>(v7541)
  t697 = extract<55:48>(v7541)
  t698 = extract<47:40>(v7541)
  t699 = extract<39:32>(v7541)
  t700 = extract<31:24>(v7541)
  t701 = extract<23:16>(v7541)
  t702 = extract<15:8>(v7541)
  t703 = extract<63:56>(v7565)
  t704 = extract<55:48>(v7565)
  t705 = extract<47:40>(v7565)
  t706 = extract<39:32>(v7565)
  t707 = extract<31:24>(v7565)
  t708 = extract<23:16>(v7565)
  t709 = extract<15:8>(v7565)
  t710 = extract<63:56>(v7591)
  t711 = extract<55:48>(v7591)
  t712 = extract<47:40>(v7591)
  t713 = extract<39:32>(v7591)
  t714 = extract<31:24>(v7591)
  t715 = extract<23:16>(v7591)
  t716 = extract<15:8>(v7591)
  t717 = extract<63:56>(v7604)
  t718 = extract<55:48>(v7604)
  t719 = extract<47:40>(v7604)
  t720 = extract<39:32>(v7604)
  t721 = extract<31:24>(v7604)
  t722 = extract<23:16>(v7604)
  t723 = extract<15:8>(v7604)
  t724 = extract<63:56>(v8149)
  t725 = extract<55:48>(v8149)
  t726 = extract<47:40>(v8149)
  t727 = extract<39:32>(v8149)
  t728 = extract<31:24>(v8149)
  t729 = extract<23:16>(v8149)
  t730 = extract<15:8>(v8149)
  t731 = extract<63:56>(v8164)
  t732 = extract<55:48>(v8164)
  t733 = extract<47:40>(v8164)
  t734 = extract<39:32>(v8164)
  t735 = extract<31:24>(v8164)
  t736 = extract<23:16>(v8164)
  t737 = extract<15:8>(v8164)
  t738 = extract<63:56>(v8331)
  t739 = extract<55:48>(v8331)
  t740 = extract<47:40>(v8331)
  t741 = extract<39:32>(v8331)
  t742 = extract<31:24>(v8331)
  t743 = extract<23:16>(v8331)
  t744 = extract<15:8>(v8331)
  t745 = extract<63:56>(v8567)
  t746 = extract<55:48>(v8567)
  t747 = extract<47:40>(v8567)
  t748 = extract<39:32>(v8567)
  t749 = extract<31:24>(v8567)
  t750 = extract<23:16>(v8567)
  t751 = extract<15:8>(v8567)
  t752 = (v4111 + v4061)
  t753 = extract<63:56>(v8777)
  t754 = extract<55:48>(v8777)
  t755 = extract<47:40>(v8777)
  t756 = extract<39:32>(v8777)
  t757 = extract<31:24>(v8777)
  t758 = extract<23:16>(v8777)
  t759 = extract<15:8>(v8777)
  t760 = extract<63:56>(v8865)
  t761 = extract<55:48>(v8865)
  t762 = extract<47:40>(v8865)
  t763 = extract<39:32>(v8865)
  t764 = extract<31:24>(v8865)
  t765 = extract<23:16>(v8865)
  t766 = extract<15:8>(v8865)
  t767 = ~(v4726)
  t768 = zext<?>(v8902)
  t769 = (v8903 & 0x1)
  t770 = extract<63:56>(v9022)
  t771 = extract<55:48>(v9022)
  t772 = extract<47:40>(v9022)
  t773 = extract<39:32>(v9022)
  t774 = extract<31:24>(v9022)
  t775 = extract<23:16>(v9022)
  t776 = extract<15:8>(v9022)
  t777 = extract<63:56>(v9183)
  t778 = extract<55:48>(v9183)
  t779 = extract<47:40>(v9183)
  t780 = extract<39:32>(v9183)
  t781 = extract<31:24>(v9183)
  t782 = extract<23:16>(v9183)
  t783 = extract<15:8>(v9183)
  t784 = extract<63:56>(v9441)
  t785 = extract<55:48>(v9441)
  t786 = extract<47:40>(v9441)
  t787 = extract<39:32>(v9441)
  t788 = extract<31:24>(v9441)
  t789 = extract<23:16>(v9441)
  t790 = extract<15:8>(v9441)
  t791 = extract<63:56>(v9449)
  t792 = extract<55:48>(v9449)
  t793 = extract<47:40>(v9449)
  t794 = extract<39:32>(v9449)
  t795 = extract<31:24>(v9449)
  t796 = extract<23:16>(v9449)
  t797 = extract<15:8>(v9449)
  t798 = extract<63:56>(v9481)
  t799 = extract<55:48>(v9481)
  t800 = extract<47:40>(v9481)
  t801 = extract<39:32>(v9481)
  t802 = extract<31:24>(v9481)
  t803 = extract<23:16>(v9481)
  t804 = extract<15:8>(v9481)
  t805 = extract<63:56>(v9479)
  t806 = extract<55:48>(v9479)
  t807 = extract<47:40>(v9479)
  t808 = extract<39:32>(v9479)
  t809 = extract<31:24>(v9479)
  t810 = extract<23:16>(v9479)
  t811 = extract<15:8>(v9479)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424fedcb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141068edd: mov rbp, rsp
    rbp = v2770;

    // 0x141068ee7: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x141068ef0: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141068f30: mov rdi, rdx
    rdi = v2863;

    // 0x141068f33: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141068f4f: mov r15, r9
    r15 = v2886;

    // 0x141068f6f: or rax, rdi
    rax = v2865;

    // 0x141068f72: mov r10, rdi
    r10 = v2865;

    // 0x141068f7c: mov rdi, rdx
    rdi = v2867;

    // 0x141068f86: mov rsi, rdx
    rsi = v2956;

    // 0x141068f89: mov r14, rdx
    r14 = v2956;

    // 0x141068faa: mov rsi, r8
    rsi = v2792;

    // 0x141068fad: imul rsi, r9
    rsi = t1;

    // 0x141068fb1: add rsi, qword ptr [r12 + 0xf8]
    rsi = t2;

    // 0x141068fbd: add rdx, rcx
    rdx = v2946;

    // 0x141068fc0: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141068fcb: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141068fe0: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141068fe9: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141068ff8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14106901b: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14106902a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141069039: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141069057: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141069075: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141069084: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x1410690b2: mov rsi, rdi
    rsi = v2954;

    // 0x1410690b5: mov r9, rdi
    r9 = v2954;

    // 0x1410690e2: imul rdi, r15
    rdi = v3290;

    // 0x141069110: add rdx, r8
    rdx = v3345;

    // 0x14106913c: mov rsi, r14
    rsi = v2960;

    // 0x141069159: add r8, rdi
    r8 = v3432;

    // 0x141069196: imul r9, r11
    r9 = t3;

    // 0x14106919a: mov r8, r9
    r8 = v3522;

    // 0x14106919d: shr r8, 0x1b
    r8 = t4;

    // 0x1410691a1: lea ebx, [r9 + 0x3f]
    rbx = t5;

    // 0x1410691aa: mov ecx, ebx
    rcx = t5;

    // 0x1410691ac: and ecx, esi
    rcx = t6;

    // 0x1410691b3: setb dl
    rdx = t7;

    // 0x1410691b6: lea r11d, [rdx + r8]
    r11 = t8;

    // 0x1410691c4: sete r10b
    r10 = t9;

    // 0x1410691c8: and r10d, edx
    r10 = t10;

    // 0x1410691cb: lea eax, [r9 + rsi]
    rax = t11;

    // 0x1410691d6: mov r14d, eax
    r14 = t11;

    // 0x1410691d9: and r14d, esi
    r14 = t12;

    // 0x1410691e7: setb r13b
    r13 = t13;

    // 0x1410691eb: lea eax, [r11 + r13]
    rax = t14;

    // 0x1410691fe: sete r15b
    r15 = t15;

    // 0x141069202: and r15d, r13d
    r15 = t16;

    // 0x141069205: add r11d, r13d
    r11 = t17;

    // 0x141069208: dec r11d
    r11 = t18;

    // 0x14106920b: and r11d, esi
    r11 = t19;

    // 0x141069213: setne dil
    rdi = t20;

    // 0x141069217: or edi, r15d
    rdi = t21;

    // 0x141069221: mov r12d, r9d
    r12 = t22;

    // 0x141069224: neg r12d
    r12 = t23;

    // 0x141069229: and r12d, esi
    r12 = t24;

    // 0x14106922c: setne al
    rax = t25;

    // 0x14106922f: add r8d, eax
    r8 = t26;

    // 0x141069232: neg r8d
    r8 = t27;

    // 0x14106923a: and r8d, esi
    r8 = t28;

    // 0x14106923d: setne cl
    rcx = t29;

    // 0x141069240: sete r15b
    r15 = t30;

    // 0x141069244: and r15d, eax
    r15 = t31;

    // 0x141069247: or r15d, ecx
    r15 = t32;

    // 0x14106924a: add edx, r13d
    rdx = t33;

    // 0x14106924d: sub edx, eax
    rdx = t34;

    // 0x141069254: or ebx, eax
    rbx = t35;

    // 0x141069256: mov rax, qword ptr [rbp - 0xb0]
    rax = v3595;

    // 0x14106925d: sub eax, ebx
    rax = t36;

    // 0x14106925f: not ebx
    rbx = t37;

    // 0x141069261: movzx r13d, bx
    r13 = t38;

    // 0x14106926a: seta bl
    rbx = t39;

    // 0x14106926d: add edx, ebx
    rdx = t40;

    // 0x14106926f: and eax, esi
    rax = t41;

    // 0x14106927e: seta r12b
    r12 = t42;

    // 0x141069282: sub edx, r12d
    rdx = t43;

    // 0x141069285: mov eax, edx
    rax = t43;

    // 0x141069287: and eax, esi
    rax = t44;

    // 0x14106928e: seta cl
    rcx = t45;

    // 0x141069291: mov rax, qword ptr [rbp - 0xa8]
    rax = v3638;

    // 0x141069298: sub eax, r12d
    rax = t46;

    // 0x1410692a2: and esi, eax
    rsi = t47;

    // 0x1410692a4: add eax, ebx
    rax = t48;

    // 0x1410692ae: sete r8b
    r8 = t49;

    // 0x1410692b2: and r8d, ebx
    r8 = t50;

    // 0x1410692b5: or r8d, ecx
    r8 = t51;

    // 0x1410692bb: seta al
    rax = t52;

    // 0x1410692be: or r12b, al
    r12 = t53;

    // 0x1410692c1: movzx eax, r12b
    rax = t54;

    // 0x1410692c5: sub edi, eax
    rdi = t55;

    // 0x1410692ce: lea r11d, [rdi + r10]
    r11 = t56;

    // 0x1410692d2: sub r11d, r15d
    r11 = t57;

    // 0x1410692d5: add r11d, r8d
    r11 = t58;

    // 0x1410692d8: mov rsi, r9
    rsi = v3522;

    // 0x1410692db: shr r9, 0x36
    r9 = t59;

    // 0x1410692df: add r9d, r10d
    r9 = t60;

    // 0x1410692e9: shl rdx, 0x1b
    rdx = t61;

    // 0x1410692ed: or r13, rdx
    r13 = t62;

    // 0x1410692fa: and r8, r13
    r8 = t63;

    // 0x1410692fd: mov edx, r11d
    rdx = t58;

    // 0x141069300: shl r11, 0x36
    r11 = t64;

    // 0x141069304: or r8, r11
    r8 = t65;

    // 0x141069307: shr edx, 9
    rdx = t66;

    // 0x14106930a: and edx, 1
    rdx = t67;

    // 0x14106930d: shr rsi, 0x3f
    rsi = t68;

    // 0x141069311: mov eax, r9d
    rax = t60;

    // 0x141069314: shr eax, 9
    rax = t69;

    // 0x141069317: and eax, 1
    rax = t70;

    // 0x14106931a: xor sil, al
    rsi = t71;

    // 0x14106931d: mov r9d, eax
    r9 = t70;

    // 0x141069320: xor r9b, dl
    r9 = t72;

    // 0x141069323: and r9b, sil
    r9 = t73;

    // 0x141069330: mov rbx, r8
    rbx = v4163;

    // 0x141069333: xor rbx, rdi
    rbx = t74;

    // 0x141069336: imul rbx, rdi
    rbx = t75;

    // 0x14106933a: mov rcx, rbx
    rcx = v4245;

    // 0x14106933d: shr rcx, 0x3c
    rcx = t76;

    // 0x141069341: mov r11, rbx
    r11 = v4245;

    // 0x141069344: shr r11, 0x20
    r11 = t77;

    // 0x141069348: shr r11, cl
    r11 = t78;

    // 0x14106934b: xor r9b, dl
    r9 = t79;

    // 0x14106934e: xor r11, rbx
    r11 = t80;

    // 0x141069351: imul r11, rdi
    r11 = t81;

    // 0x14106935f: mov rdi, r8
    rdi = v4163;

    // 0x141069362: xor rdi, rdx
    rdi = t82;

    // 0x141069365: imul rdi, rdx
    rdi = t83;

    // 0x141069369: mov rcx, rdi
    rcx = v4303;

    // 0x14106936c: shr rcx, 0x3c
    rcx = t84;

    // 0x141069370: mov r14, rdi
    r14 = v4303;

    // 0x141069373: shr r14, 0x20
    r14 = t85;

    // 0x141069377: shr r14, cl
    r14 = t86;

    // 0x14106937a: xor r14, rdi
    r14 = t87;

    // 0x14106937d: imul r14, rdx
    r14 = t88;

    // 0x141069381: xor r14, r11
    r14 = t89;

    // 0x14106938e: xor rbx, r14
    rbx = t90;

    // 0x14106939b: mov rdi, r8
    rdi = v4163;

    // 0x14106939e: xor rdi, rdx
    rdi = t91;

    // 0x1410693a1: imul rdi, rdx
    rdi = t92;

    // 0x1410693a5: mov rcx, rdi
    rcx = v4370;

    // 0x1410693a8: shr rcx, 0x3c
    rcx = t93;

    // 0x1410693ac: mov r15, rdi
    r15 = v4370;

    // 0x1410693af: shr r15, 0x20
    r15 = t94;

    // 0x1410693b3: shr r15, cl
    r15 = t95;

    // 0x1410693b6: xor r15, rdi
    r15 = t96;

    // 0x1410693b9: imul r15, rdx
    r15 = t97;

    // 0x1410693bd: xor r15, r11
    r15 = t98;

    // 0x1410693ca: xor r14, r15
    r14 = t99;

    // 0x1410693d7: xor r8, rdx
    r8 = t100;

    // 0x1410693da: imul r8, rdx
    r8 = t101;

    // 0x1410693de: mov rcx, r8
    rcx = v4435;

    // 0x1410693e1: shr rcx, 0x3c
    rcx = t102;

    // 0x1410693e5: mov rdi, r8
    rdi = v4435;

    // 0x1410693e8: shr rdi, 0x20
    rdi = t103;

    // 0x1410693ec: shr rdi, cl
    rdi = t104;

    // 0x1410693ef: or r14, rbx
    r14 = t105;

    // 0x1410693f2: xor rdi, r8
    rdi = t106;

    // 0x1410693f5: imul rdi, rdx
    rdi = t107;

    // 0x1410693f9: xor rdi, r11
    rdi = t108;

    // 0x141069406: xor rcx, rdi
    rcx = t109;

    // 0x141069409: or rcx, r14
    rcx = t110;

    // 0x14106940c: not r9b
    r9 = t111;

    // 0x14106940f: setne bl
    rbx = t112;

    // 0x141069412: and bl, r9b
    rbx = t113;

    // 0x141069415: xor al, bl
    rax = t114;

    // 0x141069417: and al, sil
    rax = t115;

    // 0x141069424: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3177;

    // 0x14106942b: mov r9, r11
    r9 = v4532;

    // 0x14106942e: xor r9, r8
    r9 = v4530;

    // 0x141069435: mov rcx, r9
    rcx = v4543;

    // 0x14106943c: mov rsi, r9
    rsi = v4543;

    // 0x141069450: mov rdi, r11
    rdi = v4532;

    // 0x141069453: mov r10, r11
    r10 = v4532;

    // 0x141069456: xor rdi, rdx
    rdi = v4572;

    // 0x14106945d: mov rcx, rdi
    rcx = v4585;

    // 0x141069464: mov r11, rdi
    r11 = v4585;

    // 0x14106946b: shr r11, cl
    r11 = v4600;

    // 0x141069496: mov rdi, r10
    rdi = v4576;

    // 0x141069499: xor rdi, rdx
    rdi = v4652;

    // 0x1410694a0: mov rcx, rdi
    rcx = v4663;

    // 0x1410694a7: mov r9, rdi
    r9 = v4663;

    // 0x1410694c8: xor al, bl
    rax = t116;

    // 0x1410694ca: movzx eax, al
    rax = t117;

    // 0x1410694d7: mov r13, rax
    r13 = v4728;

    // 0x1410694da: mov r14, rax
    r14 = v4728;

    // 0x1410694e4: imul r13, rdx
    r13 = t118;

    // 0x1410694fa: mov rdi, r10
    rdi = v4576;

    // 0x1410694fd: xor rdi, rdx
    rdi = v4767;

    // 0x141069504: mov rcx, rdi
    rcx = v4778;

    // 0x14106950b: mov r8, rdi
    r8 = v4778;

    // 0x141069536: mov r11, rcx
    r11 = v4839;

    // 0x14106954a: mov rdx, r10
    rdx = v4576;

    // 0x14106954d: xor rdx, rax
    rdx = v4859;

    // 0x141069554: mov rcx, rdx
    rcx = v4870;

    // 0x14106955b: mov rdi, rdx
    rdi = v4870;

    // 0x14106956f: mov r9, rdi
    r9 = v4910;

    // 0x141069583: mov r8, qword ptr [rbp - 0x40]
    r8 = v3218;

    // 0x141069587: mov rdx, r8
    rdx = v4932;

    // 0x14106958a: xor rdx, rax
    rdx = v4930;

    // 0x141069591: mov rcx, rdx
    rcx = v4943;

    // 0x141069598: mov rsi, rdx
    rsi = v4943;

    // 0x1410695af: mov rdi, r8
    rdi = v4932;

    // 0x1410695b2: mov r10, r8
    r10 = v4932;

    // 0x1410695b5: xor rdi, rdx
    rdi = v4979;

    // 0x1410695bc: mov rcx, rdi
    rcx = v4992;

    // 0x1410695c3: mov r8, rdi
    r8 = v4992;

    // 0x1410695eb: imul rbx, r14
    rbx = t119;

    // 0x1410695fc: add rcx, rbx
    rcx = t120;

    // 0x141069607: mov r9, qword ptr [rbp - 0x48]
    r9 = v2886;

    // 0x14106960e: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2805;

    // 0x141069618: sub rbx, rcx
    rbx = v5042;

    // 0x141069625: add rcx, rbx
    rcx = t121;

    // 0x141069632: imul rcx, rax
    rcx = v5102;

    // 0x141069636: mov r12, rcx
    r12 = v5123;

    // 0x14106965f: mov rdi, r10
    rdi = v4983;

    // 0x141069662: xor rdi, rdx
    rdi = v5165;

    // 0x141069669: mov rcx, rdi
    rcx = v5176;

    // 0x141069670: mov r8, rdi
    r8 = v5176;

    // 0x141069684: mov r14, qword ptr [rbp - 0x10]
    r14 = v3440;

    // 0x141069688: mov r15, qword ptr [rbp - 0x20]
    r15 = v3478;

    // 0x1410696c6: mov rdi, r10
    rdi = v4983;

    // 0x1410696c9: xor rdi, rdx
    rdi = v5285;

    // 0x1410696d0: mov rcx, rdi
    rcx = v5296;

    // 0x1410696d7: mov r8, rdi
    r8 = v5296;

    // 0x141069701: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3505;

    // 0x141069721: mov r9, rcx
    r9 = v5385;

    // 0x141069735: mov rdx, r10
    rdx = v4983;

    // 0x141069738: xor rdx, rax
    rdx = v5405;

    // 0x14106973f: mov rcx, rdx
    rcx = v5416;

    // 0x141069746: mov rdi, rdx
    rdi = v5416;

    // 0x141069761: lea rax, [rbx + rdi]
    rax = t122;

    // 0x141069769: sub rax, r12
    rax = t123;

    // 0x141069776: add rcx, rax
    rcx = t124;

    // 0x141069779: mov rdi, rcx
    rdi = v5497;

    // 0x141069786: mov rsi, r11
    rsi = v5083;

    // 0x1410697a1: mov rax, qword ptr [rbp - 0x18]
    rax = v2865;

    // 0x1410697aa: lea rax, [r12 + rdi]
    rax = v5127;

    // 0x1410697b2: mov r14, rbx
    r14 = v5092;

    // 0x1410697b5: sub r14, rax
    r14 = t125;

    // 0x1410697c2: add rsi, r14
    rsi = t126;

    // 0x1410697d0: mov r15, rsi
    r15 = v5600;

    // 0x1410697d7: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3164;

    // 0x1410697de: imul rdx, rdi
    rdx = t127;

    // 0x1410697e2: mov rax, r8
    rax = v5364;

    // 0x1410697ec: lea rcx, [r8 + rdx]
    rcx = v5619;

    // 0x1410697f0: lea rsi, [r8 + rdx]
    rsi = v5619;

    // 0x1410697f4: dec rsi
    rsi = t128;

    // 0x1410697f7: mov r8, rdx
    r8 = v5619;

    // 0x1410697fa: shr r8, 0x21
    r8 = t129;

    // 0x141069808: and rcx, rdx
    rcx = t130;

    // 0x141069811: seta r10b
    r10 = t131;

    // 0x141069815: and rsi, rdx
    rsi = t132;

    // 0x14106981b: lea eax, [r10 + r8]
    rax = t133;

    // 0x14106981f: adc r10d, r8d
    r10 = t134;

    // 0x141069839: add r8, rdi
    r8 = t135;

    // 0x14106983c: add r8, rsi
    r8 = t136;

    // 0x14106983f: shl rax, 0x21
    rax = t137;

    // 0x141069843: or rax, rcx
    rax = t138;

    // 0x141069846: dec r10d
    r10 = t139;

    // 0x141069849: shr r10d, 0x1e
    r10 = t140;

    // 0x14106984d: and r10d, 1
    r10 = t141;

    // 0x141069851: shr r8, 0x3f
    r8 = t142;

    // 0x14106985f: mov r12, rax
    r12 = v5743;

    // 0x141069862: xor r12, rsi
    r12 = t143;

    // 0x141069865: imul r12, rsi
    r12 = t144;

    // 0x141069869: mov rcx, r12
    rcx = v5792;

    // 0x14106986c: shr rcx, 0x3c
    rcx = t145;

    // 0x141069870: mov r11, r12
    r11 = v5792;

    // 0x141069873: shr r11, 0x20
    r11 = t146;

    // 0x141069877: shr r11, cl
    r11 = t147;

    // 0x14106987a: mov r9d, r8d
    r9 = t148;

    // 0x14106987d: and r9b, r10b
    r9 = t149;

    // 0x141069880: xor r9b, r10b
    r9 = t150;

    // 0x141069883: xor r11, r12
    r11 = t151;

    // 0x141069886: imul r11, rsi
    r11 = t152;

    // 0x141069894: mov r12, rax
    r12 = v5743;

    // 0x141069897: xor r12, rsi
    r12 = t153;

    // 0x14106989a: imul r12, rsi
    r12 = t154;

    // 0x14106989e: mov rcx, r12
    rcx = v5860;

    // 0x1410698a1: shr rcx, 0x3c
    rcx = t155;

    // 0x1410698a5: mov r10, r12
    r10 = v5860;

    // 0x1410698a8: shr r10, 0x20
    r10 = t156;

    // 0x1410698ac: shr r10, cl
    r10 = t157;

    // 0x1410698af: xor r10, r12
    r10 = t158;

    // 0x1410698b2: imul r10, rsi
    r10 = t159;

    // 0x1410698b6: xor r11, r10
    r11 = t160;

    // 0x1410698c3: mov rdx, rax
    rdx = v5743;

    // 0x1410698c6: xor rdx, rdi
    rdx = t161;

    // 0x1410698c9: imul rdx, rdi
    rdx = t162;

    // 0x1410698cd: mov rcx, rdx
    rcx = v5918;

    // 0x1410698d0: shr rcx, 0x3c
    rcx = t163;

    // 0x1410698d4: mov r12, rdx
    r12 = v5918;

    // 0x1410698d7: shr r12, 0x20
    r12 = t164;

    // 0x1410698db: shr r12, cl
    r12 = t165;

    // 0x1410698e8: xor rsi, r11
    rsi = t166;

    // 0x1410698eb: xor r12, rdx
    r12 = t167;

    // 0x1410698ee: imul r12, rdi
    r12 = t168;

    // 0x1410698f2: xor r12, r10
    r12 = t169;

    // 0x1410698ff: xor rax, rdx
    rax = t170;

    // 0x141069902: imul rax, rdx
    rax = t171;

    // 0x141069906: mov rcx, rax
    rcx = v5983;

    // 0x141069909: shr rcx, 0x3c
    rcx = t172;

    // 0x14106990d: mov rdi, rax
    rdi = v5983;

    // 0x141069910: shr rdi, 0x20
    rdi = t173;

    // 0x141069914: shr rdi, cl
    rdi = t174;

    // 0x141069921: xor rcx, r12
    rcx = t175;

    // 0x141069924: or rcx, rsi
    rcx = t176;

    // 0x141069927: xor rdi, rax
    rdi = t177;

    // 0x14106992a: imul rdi, rdx
    rdi = t178;

    // 0x14106992e: xor rdi, r10
    rdi = t179;

    // 0x14106993b: xor rax, rdi
    rax = t180;

    // 0x14106993e: or rax, rcx
    rax = t181;

    // 0x141069941: setne r10b
    r10 = t182;

    // 0x141069945: sub r14, r15
    r14 = v5569;

    // 0x141069952: add rsi, r14
    rsi = t183;

    // 0x14106995f: mov r15, qword ptr [rbp - 0x70]
    r15 = v3032;

    // 0x141069963: mov rax, r15
    rax = v6084;

    // 0x141069966: xor rax, r11
    rax = t184;

    // 0x141069969: imul rax, r11
    rax = t185;

    // 0x14106996d: mov rcx, rax
    rcx = v6095;

    // 0x141069970: shr rcx, 0x3c
    rcx = t186;

    // 0x141069974: mov r12, rax
    r12 = v6095;

    // 0x141069977: shr r12, 0x20
    r12 = t187;

    // 0x14106997b: shr r12, cl
    r12 = t188;

    // 0x141069988: mov r14, r15
    r14 = v6084;

    // 0x14106998b: xor r14, rdi
    r14 = t189;

    // 0x14106998e: imul r14, rdi
    r14 = t190;

    // 0x141069992: mov rcx, r14
    rcx = v6135;

    // 0x141069995: shr rcx, 0x3c
    rcx = t191;

    // 0x141069999: mov rdx, r14
    rdx = v6135;

    // 0x14106999c: shr rdx, 0x20
    rdx = t192;

    // 0x1410699a0: shr rdx, cl
    rdx = t193;

    // 0x1410699a3: xor r12, rax
    r12 = t194;

    // 0x1410699a6: imul r12, r11
    r12 = t195;

    // 0x1410699aa: xor rdx, r14
    rdx = t196;

    // 0x1410699ad: imul rdx, rdi
    rdx = t197;

    // 0x1410699b1: not r9b
    r9 = t198;

    // 0x1410699b4: and r10b, r9b
    r10 = t199;

    // 0x1410699b7: and r8b, r10b
    r8 = t200;

    // 0x1410699ba: xor r8b, r10b
    r8 = t201;

    // 0x1410699bd: movzx eax, r8b
    rax = t202;

    // 0x1410699c7: mov r9, qword ptr [rbp - 0x18]
    r9 = v2865;

    // 0x1410699d6: xor r12, rdx
    r12 = t203;

    // 0x1410699e6: sete r12b
    r12 = t204;

    // 0x1410699f4: mov rdi, r15
    rdi = v6084;

    // 0x1410699f7: xor rdi, rax
    rdi = t205;

    // 0x1410699fa: imul rdi, rax
    rdi = t206;

    // 0x1410699fe: mov rcx, rdi
    rcx = v6274;

    // 0x141069a01: shr rcx, 0x3c
    rcx = t207;

    // 0x141069a05: mov r8, rdi
    r8 = v6274;

    // 0x141069a08: shr r8, 0x20
    r8 = t208;

    // 0x141069a0c: shr r8, cl
    r8 = t209;

    // 0x141069a0f: xor r8, rdi
    r8 = t210;

    // 0x141069a12: imul r8, rax
    r8 = t211;

    // 0x141069a16: xor r8, rdx
    r8 = t212;

    // 0x141069a26: sete r10b
    r10 = t213;

    // 0x141069a38: mov rdi, r15
    rdi = v6084;

    // 0x141069a3b: xor rdi, rax
    rdi = t214;

    // 0x141069a3e: imul rdi, rax
    rdi = t215;

    // 0x141069a42: mov rcx, rdi
    rcx = v6348;

    // 0x141069a45: shr rcx, 0x3c
    rcx = t216;

    // 0x141069a49: mov r8, rdi
    r8 = v6348;

    // 0x141069a4c: shr r8, 0x20
    r8 = t217;

    // 0x141069a50: shr r8, cl
    r8 = t218;

    // 0x141069a53: xor r8, rdi
    r8 = t219;

    // 0x141069a56: imul r8, rax
    r8 = t220;

    // 0x141069a5a: xor r8, rdx
    r8 = t221;

    // 0x141069a6a: sete r11b
    r11 = t222;

    // 0x141069a7c: mov rdi, r15
    rdi = v6084;

    // 0x141069a7f: xor rdi, rax
    rdi = t223;

    // 0x141069a82: imul rdi, rax
    rdi = t224;

    // 0x141069a86: mov rcx, rdi
    rcx = v6422;

    // 0x141069a89: shr rcx, 0x3c
    rcx = t225;

    // 0x141069a8d: mov r8, rdi
    r8 = v6422;

    // 0x141069a90: shr r8, 0x20
    r8 = t226;

    // 0x141069a94: shr r8, cl
    r8 = t227;

    // 0x141069a97: xor r8, rdi
    r8 = t228;

    // 0x141069a9a: imul r8, rax
    r8 = t229;

    // 0x141069a9e: xor r8, rdx
    r8 = t230;

    // 0x141069aa8: add rbx, r8
    rbx = t231;

    // 0x141069aab: sub rbx, qword ptr [rbp - 0x60]
    rbx = t232;

    // 0x141069aaf: sub rbx, qword ptr [rbp - 0x20]
    rbx = v6488;

    // 0x141069ab3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5600;

    // 0x141069ab7: sub rbx, rcx
    rbx = v6496;

    // 0x141069aba: sub rbx, rsi
    rbx = v6506;

    // 0x141069ac7: add rax, rbx
    rax = t233;

    // 0x141069aca: add r13, qword ptr [rbp - 0xb8]
    r13 = t234;

    // 0x141069ad1: add r13, qword ptr [rbp - 0x68]
    r13 = v6532;

    // 0x141069ad5: add r13, qword ptr [rbp - 0x10]
    r13 = t235;

    // 0x141069ad9: add r13, rcx
    r13 = v6548;

    // 0x141069adc: add r13, rsi
    r13 = v6556;

    // 0x141069ae9: add rdx, r13
    rdx = t236;

    // 0x141069aec: mov ecx, r10d
    rcx = t237;

    // 0x141069aef: and cl, r12b
    rcx = t238;

    // 0x141069af2: and cl, r11b
    rcx = t239;

    // 0x141069af5: movzx r11d, cl
    r11 = t240;

    // 0x141069b00: add rdx, rax
    rdx = v6574;

    // 0x141069b07: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2805;

    // 0x141069b12: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2913;

    // 0x141069b22: imul rax, r15
    rax = t241;

    // 0x141069b26: mov r14, r15
    r14 = v6084;

    // 0x141069b2f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3218;

    // 0x141069b36: sub r14, rsi
    r14 = v6654;

    // 0x141069b41: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5385;

    // 0x141069b48: mov rcx, r10
    rcx = v6697;

    // 0x141069b4b: or rcx, r15
    rcx = v6690;

    // 0x141069b52: sub rax, rsi
    rax = v6650;

    // 0x141069b59: sub rax, rcx
    rax = v6712;

    // 0x141069b5c: sub r14, rcx
    r14 = v6680;

    // 0x141069b5f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5587;

    // 0x141069b67: add rdx, rax
    rdx = v6740;

    // 0x141069b6a: sub r14, rax
    r14 = v6730;

    // 0x141069b6d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6222;

    // 0x141069b71: mov rbx, rdi
    rbx = v6760;

    // 0x141069b74: or rbx, r11
    rbx = v6603;

    // 0x141069b7b: add r14, rdx
    r14 = v6744;

    // 0x141069b88: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2792;

    // 0x141069b8c: imul rax, rdx
    rax = t242;

    // 0x141069b9d: imul rcx, rdx
    rcx = t243;

    // 0x141069ba1: mov r9, qword ptr [rbp - 0x98]
    r9 = v5110;

    // 0x141069ba8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2992;

    // 0x141069bac: imul rdx, r9
    rdx = v6806;

    // 0x141069bb0: add rax, rdx
    rax = t244;

    // 0x141069bb3: sub rcx, rdx
    rcx = t245;

    // 0x141069bb6: mov r8, r11
    r8 = v6603;

    // 0x141069bbd: or r8, rsi
    r8 = v6738;

    // 0x141069bc4: mov r13, rdi
    r13 = v6760;

    // 0x141069bc7: or r13, r10
    r13 = v6697;

    // 0x141069bce: mov rdi, r13
    rdi = v6861;

    // 0x141069bd1: or rdi, r8
    rdi = v6841;

    // 0x141069bdc: add rcx, rax
    rcx = v6812;

    // 0x141069be3: mov r8, qword ptr [rbp - 0x138]
    r8 = v3045;

    // 0x141069bea: mov rax, r8
    rax = v6922;

    // 0x141069bed: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3367;

    // 0x141069bf4: sub rax, rdi
    rax = v6924;

    // 0x141069bf7: mov rcx, rsi
    rcx = v6738;

    // 0x141069bfa: or rcx, r9
    rcx = v6804;

    // 0x141069c01: or rcx, r10
    rcx = v6938;

    // 0x141069c0f: mov rdx, rbx
    rdx = v6764;

    // 0x141069c12: or rdx, rcx
    rdx = v6956;

    // 0x141069c15: imul rdx, rax
    rdx = v6928;

    // 0x141069c19: mov r10, rdx
    r10 = v6994;

    // 0x141069c26: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3058;

    // 0x141069c2a: imul rcx, rdx
    rcx = t246;

    // 0x141069c38: imul rax, rdx
    rax = t247;

    // 0x141069c46: add rdx, rax
    rdx = t248;

    // 0x141069c49: mov r9, qword ptr [rbp - 0x140]
    r9 = v2833;

    // 0x141069c50: or r11, r9
    r11 = v7024;

    // 0x141069c53: mov eax, dword ptr [rbp - 0xbc]
    rax = t202;

    // 0x141069c59: not al
    rax = t249;

    // 0x141069c5b: movzx eax, al
    rax = t250;

    // 0x141069c5e: and eax, 1
    rax = t251;

    // 0x141069c61: or r11, rax
    r11 = t252;

    // 0x141069c64: imul r11, rdx
    r11 = t253;

    // 0x141069c72: add rdx, rcx
    rdx = t254;

    // 0x141069c75: add rdx, r11
    rdx = t255;

    // 0x141069c7c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2913;

    // 0x141069c80: or rcx, rsi
    rcx = v6738;

    // 0x141069c83: or rcx, qword ptr [rbp - 0x100]
    rcx = v5366;

    // 0x141069c91: or rcx, qword ptr [rbp - 0x108]
    rcx = v7105;

    // 0x141069c98: or rcx, rbx
    rcx = v7112;

    // 0x141069c9b: mov rdx, rcx
    rdx = v7119;

    // 0x141069ca8: imul rcx, rdx
    rcx = v7128;

    // 0x141069cb9: imul rdx, qword ptr [rbp - 0x148]
    rdx = v3071;

    // 0x141069cc5: and r12b, byte ptr [rbp - 1]
    r12 = t256;

    // 0x141069cc9: and r12b, byte ptr [rbp - 2]
    r12 = t257;

    // 0x141069ccd: movzx ecx, r12b
    rcx = t258;

    // 0x141069cd4: or rcx, r9
    rcx = v7024;

    // 0x141069cd7: or rcx, rax
    rcx = t259;

    // 0x141069ce4: imul rdx, rcx
    rdx = t260;

    // 0x141069cf2: imul rsi, rcx
    rsi = t261;

    // 0x141069cf6: add r10, rdi
    r10 = v6998;

    // 0x141069d07: add rax, rsi
    rax = t262;

    // 0x141069d14: adc rcx, rdx
    rcx = t263;

    // 0x141069d17: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3099;

    // 0x141069d22: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3086;

    // 0x141069d31: mov r9, rdx
    r9 = v7262;

    // 0x141069d34: add r9, rsi
    r9 = v7257;

    // 0x141069d37: add r9, rcx
    r9 = v7251;

    // 0x141069d3a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3218;

    // 0x141069d5f: mov rcx, r8
    rcx = v6922;

    // 0x141069d66: mov rax, rdi
    rax = v7295;

    // 0x141069d9f: or r10, rbx
    r10 = v7453;

    // 0x141069dca: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x141069dd1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6614;

    // 0x141069dde: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6903;

    // 0x141069de7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7210;

    // 0x141069df0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7070;

    // 0x141069df9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7144;

    // 0x141069e05: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7261;

    // 0x141069e50: or rax, rcx
    rax = v7725;

    // 0x141069e53: or r15, qword ptr [rbp - 0x30]
    r15 = v5587;

    // 0x141069e57: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5385;

    // 0x141069e5e: or r15, rbx
    r15 = v7746;

    // 0x141069e61: or r15, qword ptr [rbp - 0xf8]
    r15 = v6764;

    // 0x141069e68: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3112;

    // 0x141069e6f: sub rcx, rax
    rcx = v7762;

    // 0x141069e76: add r15, rax
    r15 = v7732;

    // 0x141069e8b: mov r8, qword ptr [rbp - 0x90]
    r8 = v3125;

    // 0x141069e96: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4728;

    // 0x141069e9d: mov rdx, r9
    rdx = v7803;

    // 0x141069eb2: add rax, rcx
    rax = v7799;

    // 0x141069ed1: add rdx, rcx
    rdx = v7827;

    // 0x141069ed4: mov r13, qword ptr [rbp - 0x120]
    r13 = v4839;

    // 0x141069edf: add rax, rdx
    rax = v7847;

    // 0x141069ee2: sub rcx, rdx
    rcx = v7827;

    // 0x141069f09: add rdx, rsi
    rdx = v7877;

    // 0x141069f1e: add rdi, rcx
    rdi = v7859;

    // 0x141069f21: add rdx, rcx
    rdx = v7859;

    // 0x141069f24: add rsi, rcx
    rsi = v7859;

    // 0x141069f2c: add rax, rdi
    rax = v7923;

    // 0x141069f2f: sub rdx, rdi
    rdx = v7907;

    // 0x141069f32: sub rsi, rdi
    rsi = v7915;

    // 0x141069f3a: add rax, rdx
    rax = v7951;

    // 0x141069f3d: sub rsi, rdx
    rsi = v7943;

    // 0x141069f45: add rsi, rax
    rsi = v7955;

    // 0x141069f5a: mov r8, r9
    r8 = v7803;

    // 0x141069f5d: imul rax, r9
    rax = t264;

    // 0x141069f61: mov rdx, rax
    rdx = v7998;

    // 0x141069f64: sub rdx, qword ptr [rbp - 0xb8]
    rdx = t265;

    // 0x141069f75: add r15, rdx
    r15 = t266;

    // 0x141069f9b: imul r9, r8
    r9 = t267;

    // 0x141069fad: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3138;

    // 0x141069fb4: imul r11, rcx
    r11 = t268;

    // 0x141069fc0: sub rax, r15
    rax = v7998;

    // 0x141069fc3: add rdx, rax
    rdx = t269;

    // 0x141069fd8: add rdx, r9
    rdx = t270;

    // 0x141069fe3: sub r9, rdx
    r9 = v8044;

    // 0x141069ff0: add rdx, r9
    rdx = t271;

    // 0x141069ff3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5110;

    // 0x141069ffa: imul rdx, rsi
    rdx = v8139;

    // 0x14106a002: sub r9, rdx
    r9 = t272;

    // 0x14106a016: add rdx, r9
    rdx = t273;

    // 0x14106a019: mov r9, rbx
    r9 = v7746;

    // 0x14106a027: or r9, rsi
    r9 = v8147;

    // 0x14106a02a: mov rbx, r9
    rbx = v8210;

    // 0x14106a02d: imul rbx, rcx
    rbx = v8052;

    // 0x14106a03b: mov r15, rbx
    r15 = v8219;

    // 0x14106a03e: imul r15, r14
    r15 = t274;

    // 0x14106a042: add r15, r11
    r15 = t275;

    // 0x14106a045: imul rbx, r10
    rbx = t276;

    // 0x14106a053: imul r10, rcx
    r10 = t277;

    // 0x14106a057: add r10, rbx
    r10 = t278;

    // 0x14106a05f: add r15, r10
    r15 = v8231;

    // 0x14106a062: sub rbx, r10
    rbx = v8239;

    // 0x14106a06f: imul r10, rcx
    r10 = t279;

    // 0x14106a073: imul rcx, r14
    rcx = t280;

    // 0x14106a077: add r10, rbx
    r10 = t281;

    // 0x14106a07a: add rcx, rbx
    rcx = t282;

    // 0x14106a07d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6222;

    // 0x14106a085: add r15, r10
    r15 = v8261;

    // 0x14106a088: sub rcx, r10
    rcx = v8295;

    // 0x14106a08b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6603;

    // 0x14106a093: add rcx, r15
    rcx = v8309;

    // 0x14106a096: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x14106a0a5: mov r14, qword ptr [rbp - 0x60]
    r14 = v6938;

    // 0x14106a0a9: or r14, r13
    r14 = v8352;

    // 0x14106a0ac: or r14, r8
    r14 = t283;

    // 0x14106a0af: or r14, qword ptr [rbp - 0x68]
    r14 = v8361;

    // 0x14106a0c1: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3151;

    // 0x14106a0de: add rbx, r11
    rbx = v8381;

    // 0x14106a0f3: add r14, r11
    r14 = v8405;

    // 0x14106a0fa: mov rcx, rsi
    rcx = v8325;

    // 0x14106a0fd: add r14, rbx
    r14 = v8395;

    // 0x14106a123: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3164;

    // 0x14106a12a: imul r11, rbx
    r11 = t284;

    // 0x14106a12e: sub rbx, r10
    rbx = t285;

    // 0x14106a13b: add r14, rbx
    r14 = t286;

    // 0x14106a13e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6956;

    // 0x14106a142: mov rbx, rsi
    rbx = v8481;

    // 0x14106a145: imul rbx, r14
    rbx = v8473;

    // 0x14106a149: sub r11, r10
    r11 = t287;

    // 0x14106a14c: sub r11, rbx
    r11 = t288;

    // 0x14106a159: add r15, r11
    r15 = t289;

    // 0x14106a15c: sub r14, rbx
    r14 = t290;

    // 0x14106a15f: add rbx, r10
    rbx = t291;

    // 0x14106a166: sub r14, r15
    r14 = v8515;

    // 0x14106a169: add rbx, r15
    rbx = v8523;

    // 0x14106a176: add r10, rbx
    r10 = t292;

    // 0x14106a17d: mov rdx, rcx
    rdx = v8425;

    // 0x14106a180: add r10, r14
    r10 = v8553;

    // 0x14106a18b: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3972;

    // 0x14106a192: shl r10, 0x1b
    r10 = t293;

    // 0x14106a196: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3898;

    // 0x14106a19d: or rcx, r10
    rcx = t294;

    // 0x14106a1a0: mov r11, qword ptr [rbp - 0x160]
    r11 = v4112;

    // 0x14106a1a7: add r11d, dword ptr [rbp - 0x168]
    r11 = t295;

    // 0x14106a1b8: and r10, rcx
    r10 = t296;

    // 0x14106a1bb: shl r11, 0x36
    r11 = t297;

    // 0x14106a1bf: or r10, r11
    r10 = t298;

    // 0x14106a1cc: imul r11, r10
    r11 = t299;

    // 0x14106a1d0: imul r8, r10
    r8 = t300;

    // 0x14106a1de: imul r14, r8
    r14 = t301;

    // 0x14106a1e2: add r14, r11
    r14 = t302;

    // 0x14106a1ef: imul r11, r8
    r11 = t303;

    // 0x14106a201: imul r15, r10
    r15 = t304;

    // 0x14106a205: imul r10, rbx
    r10 = t305;

    // 0x14106a209: add r15, r11
    r15 = t306;

    // 0x14106a20c: add r10, r11
    r10 = t307;

    // 0x14106a20f: mov r8, r13
    r8 = v7845;

    // 0x14106a216: mov rcx, rsi
    rcx = v8481;

    // 0x14106a219: or rcx, rdi
    rcx = v8702;

    // 0x14106a21c: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3177;

    // 0x14106a223: lea r11, [r10 + r13]
    r11 = v8688;

    // 0x14106a227: sub r11, r15
    r11 = v8713;

    // 0x14106a22a: imul r11, rcx
    r11 = v8715;

    // 0x14106a23c: add rbx, r10
    rbx = v8688;

    // 0x14106a23f: add r14, r15
    r14 = v8654;

    // 0x14106a242: sub rbx, r15
    rbx = v8733;

    // 0x14106a245: add r14, r11
    r14 = t308;

    // 0x14106a248: sub rbx, r11
    rbx = t309;

    // 0x14106a24f: add rbx, r14
    rbx = v8757;

    // 0x14106a268: mov r15, qword ptr [rbp - 0x188]
    r15 = v3190;

    // 0x14106a26f: imul r11, r15
    r11 = t310;

    // 0x14106a273: imul r9, r15
    r9 = v8800;

    // 0x14106a285: imul r14, r9
    r14 = t311;

    // 0x14106a289: add r14, r11
    r14 = t312;

    // 0x14106a28c: imul r15, rbx
    r15 = t313;

    // 0x14106a290: imul r9, r10
    r9 = t314;

    // 0x14106a294: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3367;

    // 0x14106a29b: add r15, rcx
    r15 = v8826;

    // 0x14106a29e: add r9, r15
    r9 = t315;

    // 0x14106a2a1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6841;

    // 0x14106a2a5: or rsi, rdi
    rsi = v8303;

    // 0x14106a2ac: add rsi, r14
    rsi = v8818;

    // 0x14106a2c1: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4728;

    // 0x14106a2c8: imul r9, r10
    r9 = t316;

    // 0x14106a2d6: imul rsi, r10
    rsi = t317;

    // 0x14106a2da: mov ebx, r10d
    rbx = t117;

    // 0x14106a2dd: not bl
    rbx = t318;

    // 0x14106a2df: movzx r10d, bl
    r10 = t319;

    // 0x14106a2e3: and r10d, 1
    r10 = t320;

    // 0x14106a2e7: or r10, r8
    r10 = v8907;

    // 0x14106a2f4: mov r15, qword ptr [rbp - 0x180]
    r15 = v3203;

    // 0x14106a2fb: imul r11, r15
    r11 = t321;

    // 0x14106a2ff: imul r10, r15
    r10 = t322;

    // 0x14106a30d: imul rbx, r10
    rbx = t323;

    // 0x14106a311: add rbx, r11
    rbx = t324;

    // 0x14106a31e: mov r14, r15
    r14 = v8923;

    // 0x14106a321: mov r13, r15
    r13 = v8923;

    // 0x14106a324: imul r14, r11
    r14 = t325;

    // 0x14106a328: add r14, rcx
    r14 = v8953;

    // 0x14106a335: imul r15, r10
    r15 = t326;

    // 0x14106a339: add r14, r15
    r14 = t327;

    // 0x14106a33c: imul r14, qword ptr [rbp - 0x98]
    r14 = v8971;

    // 0x14106a347: imul r11, r13
    r11 = t328;

    // 0x14106a34b: add r11, r15
    r11 = t329;

    // 0x14106a34e: add rbx, r14
    rbx = t330;

    // 0x14106a351: sub r11, r14
    r11 = t331;

    // 0x14106a359: add r11, rbx
    r11 = v9002;

    // 0x14106a364: mov r8, qword ptr [rbp - 0x38]
    r8 = v8089;

    // 0x14106a368: sub rax, r8
    rax = v8073;

    // 0x14106a375: add r10, rax
    r10 = t332;

    // 0x14106a378: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5587;

    // 0x14106a380: mov r11, rax
    r11 = v9043;

    // 0x14106a383: sub r11, r10
    r11 = v9067;

    // 0x14106a390: add rbx, r11
    rbx = t333;

    // 0x14106a393: add rax, qword ptr [rbp - 0x128]
    rax = t334;

    // 0x14106a39e: sub rax, r10
    rax = v9087;

    // 0x14106a3a1: sub rax, rbx
    rax = v9099;

    // 0x14106a3ae: add r11, rax
    r11 = t335;

    // 0x14106a3b1: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3019;

    // 0x14106a3b8: add r9, r14
    r9 = t336;

    // 0x14106a3bb: add r9, qword ptr [rbp - 0x28]
    r9 = v9127;

    // 0x14106a3bf: add r9, r8
    r9 = v9135;

    // 0x14106a3c2: add r9, r10
    r9 = v9143;

    // 0x14106a3c5: add r9, rbx
    r9 = v9151;

    // 0x14106a3d2: add rax, r9
    rax = t337;

    // 0x14106a3d5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6603;

    // 0x14106a3dd: add rax, r11
    rax = v9169;

    // 0x14106a428: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8164;

    // 0x14106a42f: mov r8, qword ptr [rbp - 0x88]
    r8 = v8195;

    // 0x14106a436: sub rdx, r8
    rdx = v9257;

    // 0x14106a443: add rax, rdx
    rax = t338;

    // 0x14106a44a: sub rdx, rax
    rdx = v9261;

    // 0x14106a457: add rcx, rdx
    rcx = t339;

    // 0x14106a45e: sub rdx, rcx
    rdx = v9283;

    // 0x14106a461: mov r9, rdx
    r9 = v9305;

    // 0x14106a46e: add rdx, r9
    rdx = t340;

    // 0x14106a475: add rsi, qword ptr [rbp - 0x190]
    rsi = t341;

    // 0x14106a47c: add rsi, qword ptr [rbp - 0x18]
    rsi = v9329;

    // 0x14106a480: add rsi, qword ptr [rbp - 0x40]
    rsi = t342;

    // 0x14106a484: add rsi, r8
    rsi = v9345;

    // 0x14106a487: add rsi, rax
    rsi = v9353;

    // 0x14106a48a: add rsi, rcx
    rsi = v9361;

    // 0x14106a48d: add rsi, rdx
    rsi = v9369;

    // 0x14106a49a: add rax, rsi
    rax = t343;

    // 0x14106a49d: add rax, qword ptr [rbp - 0x20]
    rax = t344;

    // 0x14106a4a8: pop rbp
    rbp = v2057;

    // 0x140401f7e: mov rsp, r12
    rsp = v8339;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6775;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7565;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7578;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7591;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7604;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7776;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7975;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8331;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8427;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8567;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8777;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8865;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9022;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9435;

    // 0x14014ff7b: mov rax, rcx
    rax = v9429;

    // 0x14014ff88: mov r10, rsi
    r10 = v9563;

    // 0x14014ff8b: imul r10, r8
    r10 = t345;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9571;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t346;

    // 0x14014ff96: mov rcx, r10
    rcx = v9571;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t347;

    // 0x14014ff9d: shr rbx, cl
    rbx = t348;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9485;

    // 0x14014ffa3: xor rbx, r10
    rbx = t349;

    // 0x14014ffa6: imul rbx, r8
    rbx = t350;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t351;

    // 0x14014ffb1: or rax, r9
    rax = v9459;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t352;

    // 0x14014ffc9: neg rcx
    rcx = t353;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t354;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t355;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t356;

    // 0x14014fff8: imul rdx, rbx
    rdx = t357;

    // 0x140150003: sub r9, rdx
    r9 = t358;

    // 0x140150006: mov rdx, rax
    rdx = v9627;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t359;
    *(uint8_t*)0x7fff001fee4e = t360;
    *(uint8_t*)0x7fff001fee4d = t361;
    *(uint8_t*)0x7fff001fee4c = t362;
    *(uint8_t*)0x7fff001fee4b = t363;
    *(uint8_t*)0x7fff001fee4a = t364;
    *(uint8_t*)0x7fff001fee49 = t365;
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
    *(uint8_t*)0x7fff001fee77 = t366;
    *(uint8_t*)0x7fff001fee76 = t367;
    *(uint8_t*)0x7fff001fee75 = t368;
    *(uint8_t*)0x7fff001fee74 = t369;
    *(uint8_t*)0x7fff001fee73 = t370;
    *(uint8_t*)0x7fff001fee72 = t371;
    *(uint8_t*)0x7fff001fee71 = t372;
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
    *(uint8_t*)0x7fff001fee97 = t373;
    *(uint8_t*)0x7fff001fee96 = t374;
    *(uint8_t*)0x7fff001fee95 = t375;
    *(uint8_t*)0x7fff001fee94 = t376;
    *(uint8_t*)0x7fff001fee93 = t377;
    *(uint8_t*)0x7fff001fee92 = t378;
    *(uint8_t*)0x7fff001fee91 = t379;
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
    *(uint8_t*)0x7fff001feecf = t380;
    *(uint8_t*)0x7fff001feece = t381;
    *(uint8_t*)0x7fff001feecd = t382;
    *(uint8_t*)0x7fff001feecc = t383;
    *(uint8_t*)0x7fff001feecb = t384;
    *(uint8_t*)0x7fff001feeca = t385;
    *(uint8_t*)0x7fff001feec9 = t386;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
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
    *(uint8_t*)0x7fff001fef2f = t394;
    *(uint8_t*)0x7fff001fef2e = t395;
    *(uint8_t*)0x7fff001fef2d = t396;
    *(uint8_t*)0x7fff001fef2c = t397;
    *(uint8_t*)0x7fff001fef2b = t398;
    *(uint8_t*)0x7fff001fef2a = t399;
    *(uint8_t*)0x7fff001fef29 = t400;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t401;
    *(uint8_t*)0x7fff001fef3e = t402;
    *(uint8_t*)0x7fff001fef3d = t403;
    *(uint8_t*)0x7fff001fef3c = t404;
    *(uint8_t*)0x7fff001fef3b = t405;
    *(uint8_t*)0x7fff001fef3a = t406;
    *(uint8_t*)0x7fff001fef39 = t407;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t408;
    *(uint8_t*)0x7fff001fef46 = t409;
    *(uint8_t*)0x7fff001fef45 = t410;
    *(uint8_t*)0x7fff001fef44 = t411;
    *(uint8_t*)0x7fff001fef43 = t412;
    *(uint8_t*)0x7fff001fef42 = t413;
    *(uint8_t*)0x7fff001fef41 = t414;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t415;
    *(uint8_t*)0x7fff001fef66 = t416;
    *(uint8_t*)0x7fff001fef65 = t417;
    *(uint8_t*)0x7fff001fef64 = t418;
    *(uint8_t*)0x7fff001fef63 = t419;
    *(uint8_t*)0x7fff001fef62 = t420;
    *(uint8_t*)0x7fff001fef61 = t421;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t422;
    *(uint8_t*)0x7fff001fef96 = t423;
    *(uint8_t*)0x7fff001fef95 = t424;
    *(uint8_t*)0x7fff001fef94 = t425;
    *(uint8_t*)0x7fff001fef93 = t426;
    *(uint8_t*)0x7fff001fef92 = t427;
    *(uint8_t*)0x7fff001fef91 = t428;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t429;
    *(uint8_t*)0x7fff001fef9e = t430;
    *(uint8_t*)0x7fff001fef9d = t431;
    *(uint8_t*)0x7fff001fef9c = t432;
    *(uint8_t*)0x7fff001fef9b = t433;
    *(uint8_t*)0x7fff001fef9a = t434;
    *(uint8_t*)0x7fff001fef99 = t435;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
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

    // 0x140481ec8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424feddc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424feded: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141068edc: push rbp
    *(uint8_t*)0x7fff001fee37 = t415;
    *(uint8_t*)0x7fff001fee36 = t416;
    *(uint8_t*)0x7fff001fee35 = t417;
    *(uint8_t*)0x7fff001fee34 = t418;
    *(uint8_t*)0x7fff001fee33 = t419;
    *(uint8_t*)0x7fff001fee32 = t420;
    *(uint8_t*)0x7fff001fee31 = t421;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141068eec: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t443;
    *(uint8_t*)0x7fff001fedbe = t444;
    *(uint8_t*)0x7fff001fedbd = t445;
    *(uint8_t*)0x7fff001fedbc = t446;
    *(uint8_t*)0x7fff001fedbb = t447;
    *(uint8_t*)0x7fff001fedba = t448;
    *(uint8_t*)0x7fff001fedb9 = t449;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141068f11: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf53d37da859eb141;

    // 0x141068f17: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2833;

    // 0x141068f2a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf53d37da859eb142;

    // 0x141068f48: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2dd94b9021ccb202;

    // 0x141068f52: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2886;

    // 0x141068f60: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2dd94b9021ccb201;

    // 0x141068f6b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2913;

    // 0x141068f75: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x141068fb9: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t450;
    *(uint8_t*)0x7fff001fede6 = t451;
    *(uint8_t*)0x7fff001fede5 = t452;
    *(uint8_t*)0x7fff001fede4 = t453;
    *(uint8_t*)0x7fff001fede3 = t454;
    *(uint8_t*)0x7fff001fede2 = t455;
    *(uint8_t*)0x7fff001fede1 = t456;
    *(uint64_t*)0x7fff001fede0 = v2992;

    // 0x141068fc4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xb8;
    *(uint8_t*)0x7fff001fed7e = 0xe;
    *(uint8_t*)0x7fff001fed7d = 0x95;
    *(uint8_t*)0x7fff001fed7c = 0x46;
    *(uint8_t*)0x7fff001fed7b = 0x51;
    *(uint8_t*)0x7fff001fed7a = 0xc7;
    *(uint8_t*)0x7fff001fed79 = 0xcf;
    *(uint64_t*)0x7fff001fed78 = v3019;

    // 0x141068fd0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t457;
    *(uint8_t*)0x7fff001fedc6 = t458;
    *(uint8_t*)0x7fff001fedc5 = t459;
    *(uint8_t*)0x7fff001fedc4 = t460;
    *(uint8_t*)0x7fff001fedc3 = t461;
    *(uint8_t*)0x7fff001fedc2 = t462;
    *(uint8_t*)0x7fff001fedc1 = t463;
    *(uint64_t*)0x7fff001fedc0 = v3032;

    // 0x141068fd9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3045;

    // 0x141068fe5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t464;
    *(uint8_t*)0x7fff001fedb6 = t465;
    *(uint8_t*)0x7fff001fedb5 = t466;
    *(uint8_t*)0x7fff001fedb4 = t467;
    *(uint8_t*)0x7fff001fedb3 = t468;
    *(uint8_t*)0x7fff001fedb2 = t469;
    *(uint8_t*)0x7fff001fedb1 = t470;
    *(uint64_t*)0x7fff001fedb0 = v3058;

    // 0x141068ff1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t471;
    *(uint8_t*)0x7fff001fecee = t472;
    *(uint8_t*)0x7fff001feced = t473;
    *(uint8_t*)0x7fff001fecec = t474;
    *(uint8_t*)0x7fff001feceb = t475;
    *(uint8_t*)0x7fff001fecea = t476;
    *(uint8_t*)0x7fff001fece9 = t477;
    *(uint64_t*)0x7fff001fece8 = v3071;

    // 0x141069008: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3086;

    // 0x141069014: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3099;

    // 0x141069023: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t478;
    *(uint8_t*)0x7fff001fedae = t479;
    *(uint8_t*)0x7fff001fedad = t480;
    *(uint8_t*)0x7fff001fedac = t481;
    *(uint8_t*)0x7fff001fedab = t482;
    *(uint8_t*)0x7fff001fedaa = t483;
    *(uint8_t*)0x7fff001feda9 = t484;
    *(uint64_t*)0x7fff001feda8 = v3112;

    // 0x141069032: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3125;

    // 0x141069041: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t485;
    *(uint8_t*)0x7fff001fecc6 = t486;
    *(uint8_t*)0x7fff001fecc5 = t487;
    *(uint8_t*)0x7fff001fecc4 = t488;
    *(uint8_t*)0x7fff001fecc3 = t489;
    *(uint8_t*)0x7fff001fecc2 = t490;
    *(uint8_t*)0x7fff001fecc1 = t491;
    *(uint64_t*)0x7fff001fecc0 = v3138;

    // 0x141069050: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3151;

    // 0x14106905f: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t492;
    *(uint8_t*)0x7fff001fed56 = t493;
    *(uint8_t*)0x7fff001fed55 = t494;
    *(uint8_t*)0x7fff001fed54 = t495;
    *(uint8_t*)0x7fff001fed53 = t496;
    *(uint8_t*)0x7fff001fed52 = t497;
    *(uint8_t*)0x7fff001fed51 = t498;
    *(uint64_t*)0x7fff001fed50 = v3164;

    // 0x14106906e: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3177;

    // 0x14106907d: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t499;
    *(uint8_t*)0x7fff001fecae = t500;
    *(uint8_t*)0x7fff001fecad = t501;
    *(uint8_t*)0x7fff001fecac = t502;
    *(uint8_t*)0x7fff001fecab = t503;
    *(uint8_t*)0x7fff001fecaa = t504;
    *(uint8_t*)0x7fff001feca9 = t505;
    *(uint64_t*)0x7fff001feca8 = v3190;

    // 0x14106908c: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t506;
    *(uint8_t*)0x7fff001fecb6 = t507;
    *(uint8_t*)0x7fff001fecb5 = t508;
    *(uint8_t*)0x7fff001fecb4 = t509;
    *(uint8_t*)0x7fff001fecb3 = t510;
    *(uint8_t*)0x7fff001fecb2 = t511;
    *(uint8_t*)0x7fff001fecb1 = t512;
    *(uint64_t*)0x7fff001fecb0 = v3203;

    // 0x1410690a1: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3218;

    // 0x1410690b8: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x3d;
    *(uint64_t*)0x7fff001feca0 = v2954;

    // 0x141069121: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3367;

    // 0x141069132: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xdf;
    *(uint8_t*)0x7fff001fed96 = 0xc7;
    *(uint8_t*)0x7fff001fed95 = 0x94;
    *(uint8_t*)0x7fff001fed94 = 0x57;
    *(uint8_t*)0x7fff001fed93 = 0x1d;
    *(uint8_t*)0x7fff001fed92 = 0x4;
    *(uint8_t*)0x7fff001fed91 = 0x80;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x14106915c: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3440;

    // 0x14106917d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3478;

    // 0x141069188: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3505;

    // 0x1410691a1: lea ebx, [r9 + 0x3f]
    *(bytes<0>*)<sym> = t513;

    // 0x1410691ac: and ecx, esi
    *(bytes<0>*)<sym> = t514;

    // 0x1410691b0: cmp ecx, 0x3f
    *(bytes<0>*)<sym> = t515;

    // 0x1410691b6: lea r11d, [rdx + r8]
    *(bytes<0>*)<sym> = t516;

    // 0x1410691bd: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = t517;

    // 0x1410691c8: and r10d, edx
    *(bytes<0>*)<sym> = t518;

    // 0x1410691cb: lea eax, [r9 + rsi]
    *(bytes<0>*)<sym> = t519;

    // 0x1410691cf: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t520;
    *(uint8_t*)0x7fff001fed86 = t521;
    *(uint8_t*)0x7fff001fed85 = t522;
    *(uint8_t*)0x7fff001fed84 = t523;
    *(uint8_t*)0x7fff001fed83 = t524;
    *(uint8_t*)0x7fff001fed82 = t525;
    *(uint8_t*)0x7fff001fed81 = t526;
    *(uint64_t*)0x7fff001fed80 = v3595;

    // 0x1410691d9: and r14d, esi
    *(bytes<0>*)<sym> = t527;

    // 0x1410691e4: cmp r14d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x1410691eb: lea eax, [r11 + r13]
    *(bytes<0>*)<sym> = t529;

    // 0x1410691ef: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t530;
    *(uint8_t*)0x7fff001fed8e = t531;
    *(uint8_t*)0x7fff001fed8d = t532;
    *(uint8_t*)0x7fff001fed8c = t533;
    *(uint8_t*)0x7fff001fed8b = t534;
    *(uint8_t*)0x7fff001fed8a = t535;
    *(uint8_t*)0x7fff001fed89 = t536;
    *(uint64_t*)0x7fff001fed88 = v3638;

    // 0x1410691f9: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t537;

    // 0x141069202: and r15d, r13d
    *(bytes<0>*)<sym> = t538;

    // 0x141069205: add r11d, r13d
    *(bytes<0>*)<sym> = t539;

    // 0x141069208: dec r11d
    *(bytes<0>*)<sym> = t540;

    // 0x14106920b: and r11d, esi
    *(bytes<0>*)<sym> = t541;

    // 0x141069210: cmp r11d, esi
    *(bytes<0>*)<sym> = t542;

    // 0x141069217: or edi, r15d
    *(bytes<0>*)<sym> = t543;

    // 0x14106921a: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141069221: mov r12d, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x141069224: neg r12d
    *(bytes<0>*)<sym> = t545;

    // 0x141069229: and r12d, esi
    *(bytes<0>*)<sym> = t546;

    // 0x14106922f: add r8d, eax
    *(bytes<0>*)<sym> = t547;

    // 0x141069232: neg r8d
    *(bytes<0>*)<sym> = t548;

    // 0x14106923a: and r8d, esi
    *(bytes<0>*)<sym> = t549;

    // 0x141069244: and r15d, eax
    *(bytes<0>*)<sym> = t550;

    // 0x141069247: or r15d, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x14106924a: add edx, r13d
    *(bytes<0>*)<sym> = t552;

    // 0x14106924d: sub edx, eax
    *(bytes<0>*)<sym> = t553;

    // 0x141069254: or ebx, eax
    *(bytes<0>*)<sym> = t554;

    // 0x14106925d: sub eax, ebx
    *(bytes<0>*)<sym> = t555;

    // 0x14106925f: not ebx
    *(bytes<0>*)<sym> = t556;

    // 0x141069261: movzx r13d, bx
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x141069267: cmp r12d, r13d
    *(bytes<0>*)<sym> = t559;

    // 0x14106926d: add edx, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x14106926f: and eax, esi
    *(bytes<0>*)<sym> = t561;

    // 0x141069271: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t562;
    *(uint8_t*)0x7fff001fed86 = t563;
    *(uint8_t*)0x7fff001fed85 = t564;
    *(uint8_t*)0x7fff001fed84 = t565;
    *(uint8_t*)0x7fff001fed83 = t566;
    *(uint8_t*)0x7fff001fed82 = t567;
    *(uint8_t*)0x7fff001fed81 = t568;
    *(uint64_t*)0x7fff001fed80 = v3898;

    // 0x14106927b: cmp eax, r14d
    *(bytes<0>*)<sym> = t569;

    // 0x141069282: sub edx, r12d
    *(bytes<0>*)<sym> = t570;

    // 0x141069287: and eax, esi
    *(bytes<0>*)<sym> = t571;

    // 0x14106928b: cmp r8d, eax
    *(bytes<0>*)<sym> = t572;

    // 0x141069298: sub eax, r12d
    *(bytes<0>*)<sym> = t573;

    // 0x14106929b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t574;
    *(uint8_t*)0x7fff001fed8e = t575;
    *(uint8_t*)0x7fff001fed8d = t576;
    *(uint8_t*)0x7fff001fed8c = t577;
    *(uint8_t*)0x7fff001fed8b = t578;
    *(uint8_t*)0x7fff001fed8a = t579;
    *(uint8_t*)0x7fff001fed89 = t580;
    *(uint64_t*)0x7fff001fed88 = v3972;

    // 0x1410692a2: and esi, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1410692a4: add eax, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x1410692a9: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t583;

    // 0x1410692b2: and r8d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x1410692b5: or r8d, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x1410692b8: cmp esi, r11d
    *(bytes<0>*)<sym> = t586;

    // 0x1410692c1: movzx eax, r12b
    *(bytes<0>*)<sym> = t587;
    *(bytes<0>*)<sym> = t588;

    // 0x1410692c5: sub edi, eax
    *(bytes<0>*)<sym> = t589;

    // 0x1410692c7: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t590;
    *(uint8_t*)0x7fff001fecce = t591;
    *(uint8_t*)0x7fff001feccd = t592;
    *(uint8_t*)0x7fff001feccc = t593;
    *(uint8_t*)0x7fff001feccb = t594;
    *(uint8_t*)0x7fff001fecca = t595;
    *(uint8_t*)0x7fff001fecc9 = t596;
    *(uint64_t*)0x7fff001fecc8 = v4062;

    // 0x1410692ce: lea r11d, [rdi + r10]
    *(bytes<0>*)<sym> = t597;

    // 0x1410692d2: sub r11d, r15d
    *(bytes<0>*)<sym> = t598;

    // 0x1410692d5: add r11d, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x1410692df: add r9d, r10d
    *(bytes<0>*)<sym> = t600;

    // 0x1410692e2: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t601;
    *(uint8_t*)0x7fff001fecd6 = t602;
    *(uint8_t*)0x7fff001fecd5 = t603;
    *(uint8_t*)0x7fff001fecd4 = t604;
    *(uint8_t*)0x7fff001fecd3 = t605;
    *(uint8_t*)0x7fff001fecd2 = t606;
    *(uint8_t*)0x7fff001fecd1 = t607;
    *(uint64_t*)0x7fff001fecd0 = v4112;

    // 0x141069307: shr edx, 9
    *(bytes<0>*)<sym> = t608;

    // 0x14106930a: and edx, 1
    *(bytes<0>*)<sym> = t609;

    // 0x141069314: shr eax, 9
    *(bytes<0>*)<sym> = t610;

    // 0x141069317: and eax, 1
    *(bytes<0>*)<sym> = t611;

    // 0x1410694ca: movzx eax, al
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x1410694dd: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t614;
    *(uint8_t*)0x7fff001fed66 = t615;
    *(uint8_t*)0x7fff001fed65 = t616;
    *(uint8_t*)0x7fff001fed64 = t617;
    *(uint8_t*)0x7fff001fed63 = t618;
    *(uint8_t*)0x7fff001fed62 = t619;
    *(uint8_t*)0x7fff001fed61 = t620;
    *(uint64_t*)0x7fff001fed60 = v4728;

    // 0x141069529: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x36e122f3775185c0;

    // 0x141069539: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4839;

    // 0x141069572: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x94;
    *(uint8_t*)0x7fff001fecde = 0xb8;
    *(uint8_t*)0x7fff001fecdd = 0x4d;
    *(uint8_t*)0x7fff001fecdc = 0xb3;
    *(uint8_t*)0x7fff001fecdb = 0x13;
    *(uint8_t*)0x7fff001fecda = 0x24;
    *(uint8_t*)0x7fff001fecd9 = 0x17;
    *(uint64_t*)0x7fff001fecd8 = v4910;

    // 0x141069603: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5064;

    // 0x14106962b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5110;

    // 0x14106964e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5152;

    // 0x14106968c: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5209;

    // 0x1410696ac: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5256;

    // 0x1410696f7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb9db13757b05154;

    // 0x14106970d: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5366;

    // 0x141069724: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5385;

    // 0x14106975a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x14;
    *(uint8_t*)0x7fff001fed06 = 0x21;
    *(uint8_t*)0x7fff001fed05 = 0xec;
    *(uint8_t*)0x7fff001fed04 = 0x4f;
    *(uint8_t*)0x7fff001fed03 = 0xd4;
    *(uint8_t*)0x7fff001fed02 = 0x99;
    *(uint8_t*)0x7fff001fed01 = 0x3c;
    *(uint64_t*)0x7fff001fed00 = v5456;

    // 0x141069765: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t621;
    *(uint8_t*)0x7fff001fedd6 = t622;
    *(uint8_t*)0x7fff001fedd5 = t623;
    *(uint8_t*)0x7fff001fedd4 = t624;
    *(uint8_t*)0x7fff001fedd3 = t625;
    *(uint8_t*)0x7fff001fedd2 = t626;
    *(uint8_t*)0x7fff001fedd1 = t627;
    *(uint64_t*)0x7fff001fedd0 = v5127;

    // 0x14106979d: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5528;

    // 0x1410697ae: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t628;
    *(uint8_t*)0x7fff001fee26 = t629;
    *(uint8_t*)0x7fff001fee25 = t630;
    *(uint8_t*)0x7fff001fee24 = t631;
    *(uint8_t*)0x7fff001fee23 = t632;
    *(uint8_t*)0x7fff001fee22 = t633;
    *(uint8_t*)0x7fff001fee21 = t634;
    *(uint64_t*)0x7fff001fee20 = v5554;

    // 0x1410697c8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5587;

    // 0x1410697d3: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5600;

    // 0x1410697e5: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5364;

    // 0x14106980e: cmp rax, rcx
    *(bytes<0>*)<sym> = t635;

    // 0x141069818: cmp rsi, rcx
    *(bytes<0>*)<sym> = t636;

    // 0x14106981b: lea eax, [r10 + r8]
    *(bytes<0>*)<sym> = t637;

    // 0x14106981f: adc r10d, r8d
    *(bytes<0>*)<sym> = t638;

    // 0x141069846: dec r10d
    *(bytes<0>*)<sym> = t639;

    // 0x141069849: shr r10d, 0x1e
    *(bytes<0>*)<sym> = t640;

    // 0x14106984d: and r10d, 1
    *(bytes<0>*)<sym> = t641;

    // 0x14106987a: mov r9d, r8d
    *(bytes<0>*)<sym> = t642;

    // 0x1410699bd: movzx eax, r8b
    *(bytes<0>*)<sym> = t643;
    *(bytes<0>*)<sym> = t644;

    // 0x1410699c1: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = t645;
    *(uint8_t*)0x7fff001fed76 = t646;
    *(uint8_t*)0x7fff001fed75 = t647;
    *(uint8_t*)0x7fff001fed74 = v6209;
    *(uint32_t*)0x7fff001fed74 = v6210;

    // 0x1410699ce: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6222;

    // 0x1410699e3: cmp r12, rax
    *(bytes<0>*)<sym> = t648;

    // 0x141069a23: cmp r8, rax
    *(bytes<0>*)<sym> = t649;

    // 0x141069a2a: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = t650;
    *(uint8_t*)0x7fff001fee2e = t650;

    // 0x141069a67: cmp r8, rax
    *(bytes<0>*)<sym> = t651;

    // 0x141069a6e: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = t652;
    *(uint8_t*)0x7fff001fee2f = t652;

    // 0x141069aa1: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t653;
    *(uint8_t*)0x7fff001fed0e = t654;
    *(uint8_t*)0x7fff001fed0d = t655;
    *(uint8_t*)0x7fff001fed0c = t656;
    *(uint8_t*)0x7fff001fed0b = t657;
    *(uint8_t*)0x7fff001fed0a = t658;
    *(uint8_t*)0x7fff001fed09 = t659;
    *(uint64_t*)0x7fff001fed08 = v6462;

    // 0x141069aec: mov ecx, r10d
    *(bytes<0>*)<sym> = t660;

    // 0x141069af5: movzx r11d, cl
    *(bytes<0>*)<sym> = t661;
    *(bytes<0>*)<sym> = t662;

    // 0x141069b03: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t663;
    *(uint8_t*)0x7fff001fee16 = t664;
    *(uint8_t*)0x7fff001fee15 = t665;
    *(uint8_t*)0x7fff001fee14 = t666;
    *(uint8_t*)0x7fff001fee13 = t667;
    *(uint8_t*)0x7fff001fee12 = t668;
    *(uint8_t*)0x7fff001fee11 = t669;
    *(uint64_t*)0x7fff001fee10 = v6614;

    // 0x141069bb9: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6603;

    // 0x141069bc0: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6841;

    // 0x141069bca: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6861;

    // 0x141069bd4: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6881;

    // 0x141069bdf: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t670;
    *(uint8_t*)0x7fff001fedde = t671;
    *(uint8_t*)0x7fff001feddd = t672;
    *(uint8_t*)0x7fff001feddc = t673;
    *(uint8_t*)0x7fff001feddb = t674;
    *(uint8_t*)0x7fff001fedda = t675;
    *(uint8_t*)0x7fff001fedd9 = t676;
    *(uint64_t*)0x7fff001fedd8 = v6903;

    // 0x141069bfd: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6938;

    // 0x141069c04: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6956;

    // 0x141069c08: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6764;

    // 0x141069c5b: movzx eax, al
    *(bytes<0>*)<sym> = t677;
    *(bytes<0>*)<sym> = t678;

    // 0x141069c5e: and eax, 1
    *(bytes<0>*)<sym> = t679;

    // 0x141069c78: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t680;
    *(uint8_t*)0x7fff001fedb6 = t681;
    *(uint8_t*)0x7fff001fedb5 = t682;
    *(uint8_t*)0x7fff001fedb4 = t683;
    *(uint8_t*)0x7fff001fedb3 = t684;
    *(uint8_t*)0x7fff001fedb2 = t685;
    *(uint8_t*)0x7fff001fedb1 = t686;
    *(uint64_t*)0x7fff001fedb0 = v7070;

    // 0x141069cc1: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t687;
    *(uint8_t*)0x7fff001fee0e = t688;
    *(uint8_t*)0x7fff001fee0d = t689;
    *(uint8_t*)0x7fff001fee0c = t690;
    *(uint8_t*)0x7fff001fee0b = t691;
    *(uint8_t*)0x7fff001fee0a = t692;
    *(uint8_t*)0x7fff001fee09 = t693;
    *(uint64_t*)0x7fff001fee08 = v7144;

    // 0x141069ccd: movzx ecx, r12b
    *(bytes<0>*)<sym> = t694;
    *(bytes<0>*)<sym> = t695;

    // 0x141069cf9: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7210;

    // 0x141069d2d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7261;

    // 0x141069d7a: cmp r13d, edx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141069d84: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141069daf: cmp esi, edx
    *(bytes<0>*)<sym> = 0xffff4000;

    // 0x141069db8: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xc000;

    // 0x141069dc7: cmp r12d, edx
    *(bytes<0>*)<sym> = 0xffff4000;

    // 0x141069dd5: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t696;
    *(uint8_t*)0x7fff001fee46 = t697;
    *(uint8_t*)0x7fff001fee45 = t698;
    *(uint8_t*)0x7fff001fee44 = t699;
    *(uint8_t*)0x7fff001fee43 = t700;
    *(uint8_t*)0x7fff001fee42 = t701;
    *(uint8_t*)0x7fff001fee41 = t702;
    *(uint64_t*)0x7fff001fee40 = v7541;

    // 0x141069dd9: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6775;

    // 0x141069de2: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t703;
    *(uint8_t*)0x7fff001fee76 = t704;
    *(uint8_t*)0x7fff001fee75 = t705;
    *(uint8_t*)0x7fff001fee74 = t706;
    *(uint8_t*)0x7fff001fee73 = t707;
    *(uint8_t*)0x7fff001fee72 = t708;
    *(uint8_t*)0x7fff001fee71 = t709;
    *(uint64_t*)0x7fff001fee70 = v7565;

    // 0x141069deb: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7578;

    // 0x141069df4: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t710;
    *(uint8_t*)0x7fff001fee96 = t711;
    *(uint8_t*)0x7fff001fee95 = t712;
    *(uint8_t*)0x7fff001fee94 = t713;
    *(uint8_t*)0x7fff001fee93 = t714;
    *(uint8_t*)0x7fff001fee92 = t715;
    *(uint8_t*)0x7fff001fee91 = t716;
    *(uint64_t*)0x7fff001fee90 = v7591;

    // 0x141069dfd: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t717;
    *(uint8_t*)0x7fff001feece = t718;
    *(uint8_t*)0x7fff001feecd = t719;
    *(uint8_t*)0x7fff001feecc = t720;
    *(uint8_t*)0x7fff001feecb = t721;
    *(uint8_t*)0x7fff001feeca = t722;
    *(uint8_t*)0x7fff001feec9 = t723;
    *(uint64_t*)0x7fff001feec8 = v7604;

    // 0x141069e09: mov qword ptr [r12 + 0xb0], rcx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v7617;

    // 0x141069e11: mov qword ptr [r12 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7287;

    // 0x141069e21: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fff4000;

    // 0x141069e79: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7776;

    // 0x141069f48: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7975;

    // 0x141069fbc: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8058;

    // 0x141069fca: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8089;

    // 0x141069fdf: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8114;

    // 0x141069ffe: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t724;
    *(uint8_t*)0x7fff001fedf6 = t725;
    *(uint8_t*)0x7fff001fedf5 = t726;
    *(uint8_t*)0x7fff001fedf4 = t727;
    *(uint8_t*)0x7fff001fedf3 = t728;
    *(uint8_t*)0x7fff001fedf2 = t729;
    *(uint8_t*)0x7fff001fedf1 = t730;
    *(uint64_t*)0x7fff001fedf0 = v8149;

    // 0x14106a005: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t731;
    *(uint8_t*)0x7fff001feda6 = t732;
    *(uint8_t*)0x7fff001feda5 = t733;
    *(uint8_t*)0x7fff001feda4 = t734;
    *(uint8_t*)0x7fff001feda3 = t735;
    *(uint8_t*)0x7fff001feda2 = t736;
    *(uint8_t*)0x7fff001feda1 = t737;
    *(uint64_t*)0x7fff001feda0 = v8164;

    // 0x14106a020: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8195;

    // 0x14106a09d: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t738;
    *(uint8_t*)0x7fff001fef46 = t739;
    *(uint8_t*)0x7fff001fef45 = t740;
    *(uint8_t*)0x7fff001fef44 = t741;
    *(uint8_t*)0x7fff001fef43 = t742;
    *(uint8_t*)0x7fff001fef42 = t743;
    *(uint8_t*)0x7fff001fef41 = t744;
    *(uint64_t*)0x7fff001fef40 = v8331;

    // 0x14106a100: mov qword ptr [r12 + 0x108], r14
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8427;

    // 0x14106a183: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t745;
    *(uint8_t*)0x7fff001fef66 = t746;
    *(uint8_t*)0x7fff001fef65 = t747;
    *(uint8_t*)0x7fff001fef64 = t748;
    *(uint8_t*)0x7fff001fef63 = t749;
    *(uint8_t*)0x7fff001fef62 = t750;
    *(uint8_t*)0x7fff001fef61 = t751;
    *(uint64_t*)0x7fff001fef60 = v8567;

    // 0x14106a1a7: add r11d, dword ptr [rbp - 0x168]
    *(bytes<0>*)<sym> = t752;

    // 0x14106a252: mov qword ptr [r12 + 0x128], rbx
    *(uint8_t*)0x7fff001fef6f = t753;
    *(uint8_t*)0x7fff001fef6e = t754;
    *(uint8_t*)0x7fff001fef6d = t755;
    *(uint8_t*)0x7fff001fef6c = t756;
    *(uint8_t*)0x7fff001fef6b = t757;
    *(uint8_t*)0x7fff001fef6a = t758;
    *(uint8_t*)0x7fff001fef69 = t759;
    *(uint64_t*)0x7fff001fef68 = v8777;

    // 0x14106a2af: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t760;
    *(uint8_t*)0x7fff001fef96 = t761;
    *(uint8_t*)0x7fff001fef95 = t762;
    *(uint8_t*)0x7fff001fef94 = t763;
    *(uint8_t*)0x7fff001fef93 = t764;
    *(uint8_t*)0x7fff001fef92 = t765;
    *(uint8_t*)0x7fff001fef91 = t766;
    *(uint64_t*)0x7fff001fef90 = v8865;

    // 0x14106a2df: movzx r10d, bl
    *(bytes<0>*)<sym> = t767;
    *(bytes<0>*)<sym> = t768;

    // 0x14106a2e3: and r10d, 1
    *(bytes<0>*)<sym> = t769;

    // 0x14106a35c: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t770;
    *(uint8_t*)0x7fff001fefb6 = t771;
    *(uint8_t*)0x7fff001fefb5 = t772;
    *(uint8_t*)0x7fff001fefb4 = t773;
    *(uint8_t*)0x7fff001fefb3 = t774;
    *(uint8_t*)0x7fff001fefb2 = t775;
    *(uint8_t*)0x7fff001fefb1 = t776;
    *(uint64_t*)0x7fff001fefb0 = v9022;

    // 0x14106a3e0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t777;
    *(uint8_t*)0x7fff001fefde = t778;
    *(uint8_t*)0x7fff001fefdd = t779;
    *(uint8_t*)0x7fff001fefdc = t780;
    *(uint8_t*)0x7fff001fefdb = t781;
    *(uint8_t*)0x7fff001fefda = t782;
    *(uint8_t*)0x7fff001fefd9 = t783;
    *(uint64_t*)0x7fff001fefd8 = v9183;

    // 0x14106a3f2: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9202;

    // 0x14106a404: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9215;

    // 0x14106a420: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v9238;

    // 0x140401f81: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x1f;
    *(uint64_t*)0x7fff001fee38 = 0x140401f86;

    // 0x140401f8e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x1f;
    *(uint64_t*)0x7fff001feff8 = 0x140401f92;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t784;
    *(uint8_t*)0x7fff001feff6 = t785;
    *(uint8_t*)0x7fff001feff5 = t786;
    *(uint8_t*)0x7fff001feff4 = t787;
    *(uint8_t*)0x7fff001feff3 = t788;
    *(uint8_t*)0x7fff001feff2 = t789;
    *(uint8_t*)0x7fff001feff1 = t790;
    *(uint64_t*)0x7fff001feff0 = v9441;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t791;
    *(uint8_t*)0x7fff001fefee = t792;
    *(uint8_t*)0x7fff001fefed = t793;
    *(uint8_t*)0x7fff001fefec = t794;
    *(uint8_t*)0x7fff001fefeb = t795;
    *(uint8_t*)0x7fff001fefea = t796;
    *(uint8_t*)0x7fff001fefe9 = t797;
    *(uint64_t*)0x7fff001fefe8 = v9449;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t798;
    *(uint8_t*)0x7fff001fefe6 = t799;
    *(uint8_t*)0x7fff001fefe5 = t800;
    *(uint8_t*)0x7fff001fefe4 = t801;
    *(uint8_t*)0x7fff001fefe3 = t802;
    *(uint8_t*)0x7fff001fefe2 = t803;
    *(uint8_t*)0x7fff001fefe1 = t804;
    *(uint64_t*)0x7fff001fefe0 = v9481;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t805;
    *(uint8_t*)0x7fff001fefde = t806;
    *(uint8_t*)0x7fff001fefdd = t807;
    *(uint8_t*)0x7fff001fefdc = t808;
    *(uint8_t*)0x7fff001fefdb = t809;
    *(uint8_t*)0x7fff001fefda = t810;
    *(uint8_t*)0x7fff001fefd9 = t811;
    *(uint64_t*)0x7fff001fefd8 = v9479;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25a70: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
