# Devirtualized pseudocode — chain driver_14039a607

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039a607` |
| seed | `0x34787f41ad47aba3` |
| insns_emulated | `4115` |
| expected_insns | `1671` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8ff9bcbc0dbf1d7e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1597 |
| raw mem_writes | 6417 |
| stmts after lifting | 3434 |
| constant-only writes before fold | 1692 |
| constant-only writes after fold  | 1692 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 963 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.79 |

## Final register state (meta.final_regs)

```
   rax = 0x400000000000
   rcx = 0x189ce2863aee03f1
   rdx = 0xa856036cf7d1f601
   r12 = 0x7fff001ff290
   r13 = 0xfffe
   rsp = 0x7fff001fef88
   rip = 0x8ff9bcbc0dbf1d80
```

## CSE common sub-expressions

```
    t1 = (v2843 * v2792)
    t2 = (v2851 ^ v2849)
    t3 = (v2866 * v2849)
    t4 = (v2877 >> 0x3c)
    t5 = (v2886 >> 0x20)
    t6 = (v2888 >> (zext<64>(extract<7:0>(v2879)) & 0x3f))
    t7 = zext<?>(v2902)
    t8 = zext<?>(v2910)
    t9 = (v2853 ^ v2915)
   t10 = (v2917 * v2915)
   t11 = (v2928 >> 0x3c)
   t12 = (v2937 >> 0x20)
   t13 = (v2939 >> (zext<64>(extract<7:0>(v2930)) & 0x3f))
   t14 = zext<?>(v2955)
   t15 = (v2963 * v2828)
   t16 = zext<?>(v2969)
   t17 = zext<?>(v2974)
   t18 = concat(extract<63:8>(v2982), (extract<7:0>(v2974) ^ 0xdb))
   t19 = concat(extract<63:8>(v2982), ((extract<7:0>(v2974) ^ 0xdb) + 0xdc))
   t20 = zext<?>(v3010)
   t21 = zext<?>(v3013)
   t22 = concat(extract<63:8>(v2975), (extract<7:0>(v2974) ^ 0x39))
   t23 = concat(extract<63:8>(v2975), ((extract<7:0>(v2974) ^ 0x39) + 0x3e))
   t24 = zext<?>(v3036)
   t25 = zext<?>(v3046)
   t26 = zext<?>(v3049)
   t27 = zext<?>(v3065)
   t28 = (v3133 * v3066)
   t29 = zext<?>(v3402)
   t30 = zext<?>(v3407)
   t31 = zext<?>(v3461)
   t32 = zext<?>(v3515)
   t33 = (v4292 * v2792)
   t34 = zext<?>(v4298)
   t35 = zext<?>(v4301)
   t36 = zext<?>(v4311)
   t37 = zext<?>(v4316)
   t38 = (v4355 >> 0x1f)
   t39 = zext<?>(v4364)
   t40 = zext<?>(v4367)
   t41 = concat(0x0, (((~(v4384) & ~(v4388)) == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4392)
   t43 = zext<?>(v4401)
   t44 = (v4402 << 0x1f)
   t45 = (v4317 | v4406)
   t46 = zext<?>(v4420)
   t47 = (v4435 >> 0x3e)
   t48 = concat(0x0, extract<7:0>(v4437))
   t49 = concat(extract<63:8>(v4421), (((~(v4454) & ~(v4458)) == 1) ? 0x1 : 0x0))
   t50 = concat(extract<63:8>(v4368), ((v4467 == 1) ? 0x1 : 0x0))
   t51 = concat(0x0, ((((~(v4384) & ~(v4388)) == 1) ? 0x1 : 0x0) & ((v4467 == 1) ? 0x1 : 0x0)))
   t52 = concat(0x0, (((((~(v4384) & ~(v4388)) == 1) ? 0x1 : 0x0) & ((v4467 == 1) ? 0x1 : 0x0)) | (((~(v4454) & ~(v4458)) == 1) ? 0x1 : 0x0)))
   t53 = concat(0x0, ((((((~(v4384) & ~(v4388)) == 1) ? 0x1 : 0x0) & ((v4467 == 1) ? 0x1 : 0x0)) | (((~(v4454) & ~(v4458)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4437)))
   t54 = zext<?>(v4494)
   t55 = (v4495 << 0x3e)
   t56 = (v4413 & v4504)
   t57 = (v4506 - v4269)
   t58 = (v4513 + v4497)
   t59 = zext<?>(v4648)
   t60 = zext<?>(v4651)
   t61 = concat(0x0, (((~(v4686) & ~(v4690)) == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4694)
   t63 = zext<?>(v4711)
   t64 = (v4703 << 0x1f)
   t65 = (v4652 | v4719)
   t66 = concat(0x0, (((~(v4750) & ~(v4754)) == 1) ? 0x1 : 0x0))
   t67 = concat(extract<63:8>(v4719), ((v4763 == 1) ? 0x1 : 0x0))
   t68 = concat(0x0, ((((~(v4686) & ~(v4690)) == 1) ? 0x1 : 0x0) & ((v4763 == 1) ? 0x1 : 0x0)))
   t69 = concat(0x0, (((((~(v4686) & ~(v4690)) == 1) ? 0x1 : 0x0) & ((v4763 == 1) ? 0x1 : 0x0)) | (((~(v4750) & ~(v4754)) == 1) ? 0x1 : 0x0)))
   t70 = concat(0x0, ((((((~(v4686) & ~(v4690)) == 1) ? 0x1 : 0x0) & ((v4763 == 1) ? 0x1 : 0x0)) | (((~(v4750) & ~(v4754)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4437)))
   t71 = (v4726 & v4504)
   t72 = zext<?>(v4797)
   t73 = (v4798 << 0x3e)
   t74 = (v4789 | v4800)
   t75 = (v4825 - v4807)
   t76 = zext<?>(v4863)
   t77 = zext<?>(v4897)
   t78 = zext<?>(v4905)
   t79 = zext<?>(v4942)
   t80 = zext<?>(v4947)
   t81 = concat(0x0, (((~(v4981) & ~(v4985)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v5006)
   t83 = zext<?>(v5017)
   t84 = zext<?>(v5041)
   t85 = zext<?>(v5049)
   t86 = zext<?>(v5057)
   t87 = zext<?>(v5081)
   t88 = zext<?>(v5084)
   t89 = concat(extract<63:8>(v4898), (((~(v5101) & ~(v5105)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5109)
   t91 = concat(0x0, ((v5123 == 1) ? 0x1 : 0x0))
   t92 = concat(0x0, ((((~(v4981) & ~(v4985)) == 1) ? 0x1 : 0x0) & ((v5123 == 1) ? 0x1 : 0x0)))
   t93 = concat(0x0, (((((~(v4981) & ~(v4985)) == 1) ? 0x1 : 0x0) & ((v5123 == 1) ? 0x1 : 0x0)) | (((~(v5101) & ~(v5105)) == 1) ? 0x1 : 0x0)))
   t94 = concat(extract<63:8>(v4898), 0x0)
   t95 = concat(extract<63:8>(v5018), 0x1)
   t96 = concat(extract<63:8>(v5085), extract<7:0>(v5084))
   t97 = concat(extract<63:8>(v5085), (extract<7:0>(v5084) + (((((~(v4981) & ~(v4985)) == 1) ? 0x1 : 0x0) & ((v5123 == 1) ? 0x1 : 0x0)) | (((~(v5101) & ~(v5105)) == 1) ? 0x1 : 0x0))))
   t98 = zext<?>(v5223)
   t99 = zext<?>(v5226)
  t100 = zext<?>(v5236)
  t101 = zext<?>(v5244)
  t102 = (v5307 ^ v5303)
  t103 = (v5309 * v5303)
  t104 = (v5320 >> 0x3c)
  t105 = (v5329 >> 0x20)
  t106 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
  t107 = (v5338 ^ v5316)
  t108 = (v5355 * v5303)
  t109 = (v5368 ^ v5366)
  t110 = (v5372 * v5366)
  t111 = (v5383 >> 0x3c)
  t112 = (v5392 >> 0x20)
  t113 = (v5394 >> (zext<64>(extract<7:0>(v5385)) & 0x3f))
  t114 = (v5401 ^ v5379)
  t115 = (v5408 * v5366)
  t116 = (v5415 ^ v5362)
  t117 = concat(0x0, ((v5486 == 0) ? 0x1 : 0x0))
  t118 = concat(0x0, ((v5486 == 1) ? 0x1 : 0x0))
  t119 = (v5509 ^ v5507)
  t120 = (v5513 * v5507)
  t121 = (v5524 >> 0x3c)
  t122 = (v5533 >> 0x20)
  t123 = (v5535 >> (zext<64>(extract<7:0>(v5526)) & 0x3f))
  t124 = (v5542 ^ v5520)
  t125 = (v5549 * v5507)
  t126 = (v5556 ^ v5362)
  t127 = concat(0x0, ((v5582 == 0) ? 0x1 : 0x0))
  t128 = concat(extract<63:8>(v5370), ((v5582 == 1) ? 0x1 : 0x0))
  t129 = (v5511 ^ v5603)
  t130 = (v5605 * v5603)
  t131 = (v5616 >> 0x3c)
  t132 = (v5625 >> 0x20)
  t133 = (v5627 >> (zext<64>(extract<7:0>(v5618)) & 0x3f))
  t134 = (v5634 ^ v5612)
  t135 = (v5641 * v5603)
  t136 = zext<?>(v5652)
  t137 = concat(extract<63:8>(v5653), (((v5582 == 1) ? 0x1 : 0x0) & ((v5486 == 1) ? 0x1 : 0x0)))
  t138 = (v5648 ^ v5362)
  t139 = concat(0x0, ((v5691 == 0) ? 0x1 : 0x0))
  t140 = concat(0x0, ((v5691 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5744)
  t142 = zext<?>(v5747)
  t143 = (v5347 * v5748)
  t144 = (v5735 + v5755)
  t145 = zext<?>(v5851)
  t146 = zext<?>(v5854)
  t147 = (v5855 + v5855)
  t148 = (v5870 + v5849)
  t149 = (v5872 - v5862)
  t150 = (v5890 & v5892)
  t151 = (v5880 & v5892)
  t152 = (v5882 & v5892)
  t153 = (v5915 >> 0x22)
  t154 = (v5924 >> 0x21)
  t155 = zext<?>(v5933)
  t156 = concat(0x0, (((~(v5950) & ~(v5954)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5958)
  t158 = zext<?>(v5974)
  t159 = zext<?>(v5983)
  t160 = zext<?>(v5992)
  t161 = (v5993 << 0x22)
  t162 = (v6001 | v5908)
  t163 = (v6074 * v5759)
  t164 = (v6106 + v6114)
  t165 = (v6252 * v3285)
  t166 = (v6254 - v6269)
  t167 = (v6273 - v6271)
  t168 = (v6289 + v6281)
  t169 = -(v6015)
  t170 = concat(extract<63:8>(v6015), 0x0)
  t171 = (v7296 ^ v7294)
  t172 = (v7298 * v7294)
  t173 = (v7309 >> 0x3c)
  t174 = (v7318 >> 0x20)
  t175 = (v7320 >> (zext<64>(extract<7:0>(v7311)) & 0x3f))
  t176 = (v7327 ^ v7305)
  t177 = (v7334 * v7294)
  t178 = (v7341 ^ v5362)
  t179 = (v7423 ^ v7419)
  t180 = (v7425 * v7419)
  t181 = (v7436 >> 0x3c)
  t182 = (v7445 >> 0x20)
  t183 = (v7447 >> (zext<64>(extract<7:0>(v7438)) & 0x3f))
  t184 = (v7461 + v7411)
  t185 = (v7454 ^ v7432)
  t186 = (v7471 * v7419)
  t187 = (v7484 ^ v7482)
  t188 = (v7486 * v7482)
  t189 = (v7497 >> 0x3c)
  t190 = (v7506 >> 0x20)
  t191 = (v7508 >> (zext<64>(extract<7:0>(v7499)) & 0x3f))
  t192 = (v7515 ^ v7493)
  t193 = (v7522 * v7482)
  t194 = (v7529 ^ v7478)
  t195 = (v7542 ^ v7540)
  t196 = (v7544 * v7540)
  t197 = (v7555 >> 0x3c)
  t198 = (v7564 >> 0x20)
  t199 = (v7566 >> (zext<64>(extract<7:0>(v7557)) & 0x3f))
  t200 = (v7580 ^ v7533)
  t201 = (v7573 ^ v7551)
  t202 = (v7589 * v7540)
  t203 = (v7596 ^ v7478)
  t204 = (v7607 ^ v7600)
  t205 = (v7609 | v7582)
  t206 = (v7625 ^ v7623)
  t207 = (v7627 * v7623)
  t208 = (v7638 >> 0x3c)
  t209 = (v7647 >> 0x20)
  t210 = (v7649 >> (zext<64>(extract<7:0>(v7640)) & 0x3f))
  t211 = (v7656 ^ v7634)
  t212 = (v7663 * v7623)
  t213 = (v7670 ^ v7478)
  t214 = (v7681 ^ v7674)
  t215 = (v7683 | v7616)
  t216 = concat(0x0, ((v7776 == 1) ? 0x1 : 0x0))
  t217 = (v7782 ^ v7780)
  t218 = (v7784 * v7780)
  t219 = (v7795 >> 0x3c)
  t220 = (v7804 >> 0x20)
  t221 = (v7806 >> (zext<64>(extract<7:0>(v7797)) & 0x3f))
  t222 = (v7813 ^ v7791)
  t223 = (v7820 * v7780)
  t224 = (v7827 ^ v7478)
  t225 = (v7870 + v7862)
  t226 = (v8022 - v7986)
  t227 = (v8158 + v8150)
  t228 = zext<?>(v8260)
  t229 = zext<?>(v8263)
  t230 = zext<?>(v8271)
  t231 = zext<?>(v8274)
  t232 = zext<?>(v8282)
  t233 = zext<?>(v8291)
  t234 = zext<?>(v8294)
  t235 = zext<?>(v8302)
  t236 = zext<?>(v8311)
  t237 = zext<?>(v8320)
  t238 = zext<?>(v8329)
  t239 = (v8337 >> 0x1c)
  t240 = zext<?>(v8346)
  t241 = zext<?>(v8349)
  t242 = (v8258 >> 0x1b)
  t243 = zext<?>(v8364)
  t244 = concat(0x0, (((~(v8381) & ~(v8385)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v8410)
  t246 = zext<?>(v8421)
  t247 = zext<?>(v8430)
  t248 = (v8431 << 0x1c)
  t249 = (v8330 | v8441)
  t250 = zext<?>(v8457)
  t251 = (v8467 >> 0x38)
  t252 = (v8465 >> 0x37)
  t253 = zext<?>(v8483)
  t254 = concat(extract<63:8>(v8458), (((~(v8493) & ~(v8497)) == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v8501)
  t256 = concat(extract<63:8>(v8502), ((v8508 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, ((((~(v8381) & ~(v8385)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)))
  t258 = concat(0x0, (((((~(v8381) & ~(v8385)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8493) & ~(v8497)) == 1) ? 0x1 : 0x0)))
  t259 = concat(0x0, ((((((~(v8381) & ~(v8385)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8493) & ~(v8497)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8476)))
  t260 = concat(extract<63:8>(v8469), (extract<7:0>(v8469) + zext<?>(v8536)))
  t261 = concat(0x0, ~(((((((~(v8381) & ~(v8385)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8493) & ~(v8497)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8476))))
  t262 = concat(0x0, (~(((((((~(v8381) & ~(v8385)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8493) & ~(v8497)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8476))) + (extract<7:0>(v8469) + zext<?>(v8536))))
  t263 = zext<?>(v8561)
  t264 = (v8562 << 0x38)
  t265 = (v8448 & v8571)
  t266 = (v8573 - v8058)
  t267 = (v8580 + v8564)
  t268 = zext<?>(v8685)
  t269 = extract<63:0>(v3461)
  t270 = -(v8688)
  t271 = extract<63:0>(v8685)
  t272 = -((v8700 + zext<?>(v8694)))
  t273 = zext<?>(v8712)
  t274 = concat(extract<63:8>(v8713), (((v5691 == 1) ? 0x1 : 0x0) & ((v5486 == 1) ? 0x1 : 0x0)))
  t275 = concat(extract<63:8>(v8713), ((((v5691 == 1) ? 0x1 : 0x0) & ((v5486 == 1) ? 0x1 : 0x0)) & ((v5582 == 1) ? 0x1 : 0x0)))
  t276 = zext<?>(v8730)
  t277 = concat(extract<63:8>(v8713), 0x0)
  t278 = (v8700 + zext<?>(v8854))
  t279 = (v9018 & v3257)
  t280 = (v9027 - v9020)
  t281 = (v9328 - v9052)
  t282 = (v9337 - v9353)
  t283 = (v9802 - v9353)
  t284 = (v9809 + v9827)
  t285 = zext<?>(v10027)
  t286 = extract<63:0>(v3515)
  t287 = -(v10030)
  t288 = extract<63:0>(v10027)
  t289 = -((v10042 + zext<?>(v10036)))
  t290 = (v10042 + zext<?>(v10075))
  t291 = (v10122 - v10124)
  t292 = (v10140 - v10124)
  t293 = (v10304 & 0xffffffffffff0000)
  t294 = (v10313 | v10306)
  t295 = (v10302 - v10315)
  t296 = (v10374 - v9885)
  t297 = (v10376 - v10384)
  t298 = (v10386 + v10394)
  t299 = (v10524 * v3066)
  t300 = (v10530 | v5488)
  t301 = (v10539 | v4031)
  t302 = (v10541 | v10548)
  t303 = (v10555 * v3139)
  t304 = (v10562 + v10526)
  t305 = (v10596 - v10589)
  t306 = (v10606 + v10598)
  t307 = zext<?>(v10638)
  t308 = extract<63:0>(v3402)
  t309 = -(v10641)
  t310 = extract<63:0>(v10638)
  t311 = -((v10653 + zext<?>(v10647)))
  t312 = (v10653 + zext<?>(v10699))
  t313 = (v10724 & v10726)
  t314 = (v10728 + v10728)
  t315 = (v10743 + v10726)
  t316 = (v10745 - v10735)
  t317 = (v10779 & v10781)
  t318 = (v10753 & v10781)
  t319 = (v10797 >> 0x2a)
  t320 = (v10726 >> 0x29)
  t321 = zext<?>(v10813)
  t322 = zext<?>(v10829)
  t323 = (v10755 & v10781)
  t324 = zext<?>(v10853)
  t325 = zext<?>(v10881)
  t326 = zext<?>(v10884)
  t327 = zext<?>(v10892)
  t328 = zext<?>(v10919)
  t329 = zext<?>(v10938)
  t330 = zext<?>(v10946)
  t331 = (v10947 << 0x2a)
  t332 = zext<?>(v10981)
  t333 = (v10955 | v10838)
  t334 = zext<?>(v11004)
  t335 = zext<?>(v11014)
  t336 = zext<?>(v11039)
  t337 = zext<?>(v11047)
  t338 = (v11055 * v11048)
  t339 = (v11081 * v10989)
  t340 = zext<?>(v11292)
  t341 = extract<63:0>(v3407)
  t342 = -(v11295)
  t343 = extract<63:0>(v11292)
  t344 = -((v11307 + zext<?>(v11301)))
  t345 = (v11307 + zext<?>(v11342))
  t346 = (v11426 - v11404)
  t347 = (v11446 + v11444)
  t348 = zext<?>(v11753)
  t349 = zext<?>(v11766)
  t350 = zext<?>(v11807)
  t351 = zext<?>(v11812)
  t352 = (v11783 * v11931)
  t353 = (v11937 >> 0x20)
  t354 = (v11946 >> 0x3c)
  t355 = (v11939 >> (zext<64>(extract<7:0>(v11948)) & 0x3f))
  t356 = (v11955 ^ v11933)
  t357 = (v11966 * v11931)
  t358 = (v11973 ^ v11925)
  t359 = (v11984 | v11758)
  t360 = (v12015 * v11977)
  t361 = (v12021 ^ v11925)
  t362 = (v12023 ^ v12017)
  t363 = (v12045 * v11977)
  t364 = (v12051 ^ v12047)
  t365 = zext<?>(v12060)
  t366 = zext<?>(v12065)
  t367 = (v11964 & v11991)
  t368 = (v11991 >> 0x3a)
  t369 = zext<?>(v12087)
  t370 = zext<?>(v12090)
  t371 = (v12030 >> 0x2)
  t372 = (v11962 * v11977)
  t373 = (v12109 - v12105)
  t374 = extract<63:56>(v2048)
  t375 = extract<55:48>(v2048)
  t376 = extract<47:40>(v2048)
  t377 = extract<39:32>(v2048)
  t378 = extract<31:24>(v2048)
  t379 = extract<23:16>(v2048)
  t380 = extract<15:8>(v2048)
  t381 = extract<63:56>(v2050)
  t382 = extract<55:48>(v2050)
  t383 = extract<47:40>(v2050)
  t384 = extract<39:32>(v2050)
  t385 = extract<31:24>(v2050)
  t386 = extract<23:16>(v2050)
  t387 = extract<15:8>(v2050)
  t388 = extract<63:56>(v2054)
  t389 = extract<55:48>(v2054)
  t390 = extract<47:40>(v2054)
  t391 = extract<39:32>(v2054)
  t392 = extract<31:24>(v2054)
  t393 = extract<23:16>(v2054)
  t394 = extract<15:8>(v2054)
  t395 = extract<63:56>(v2058)
  t396 = extract<55:48>(v2058)
  t397 = extract<47:40>(v2058)
  t398 = extract<39:32>(v2058)
  t399 = extract<31:24>(v2058)
  t400 = extract<23:16>(v2058)
  t401 = extract<15:8>(v2058)
  t402 = extract<63:56>(v2056)
  t403 = extract<55:48>(v2056)
  t404 = extract<47:40>(v2056)
  t405 = extract<39:32>(v2056)
  t406 = extract<31:24>(v2056)
  t407 = extract<23:16>(v2056)
  t408 = extract<15:8>(v2056)
  t409 = extract<63:56>(v2051)
  t410 = extract<55:48>(v2051)
  t411 = extract<47:40>(v2051)
  t412 = extract<39:32>(v2051)
  t413 = extract<31:24>(v2051)
  t414 = extract<23:16>(v2051)
  t415 = extract<15:8>(v2051)
  t416 = extract<63:56>(v2053)
  t417 = extract<55:48>(v2053)
  t418 = extract<47:40>(v2053)
  t419 = extract<39:32>(v2053)
  t420 = extract<31:24>(v2053)
  t421 = extract<23:16>(v2053)
  t422 = extract<15:8>(v2053)
  t423 = extract<63:56>(v2055)
  t424 = extract<55:48>(v2055)
  t425 = extract<47:40>(v2055)
  t426 = extract<39:32>(v2055)
  t427 = extract<31:24>(v2055)
  t428 = extract<23:16>(v2055)
  t429 = extract<15:8>(v2055)
  t430 = extract<63:56>(v2057)
  t431 = extract<55:48>(v2057)
  t432 = extract<47:40>(v2057)
  t433 = extract<39:32>(v2057)
  t434 = extract<31:24>(v2057)
  t435 = extract<23:16>(v2057)
  t436 = extract<15:8>(v2057)
  t437 = extract<63:56>(v2403)
  t438 = extract<55:48>(v2403)
  t439 = extract<47:40>(v2403)
  t440 = extract<39:32>(v2403)
  t441 = extract<31:24>(v2403)
  t442 = extract<23:16>(v2403)
  t443 = extract<15:8>(v2403)
  t444 = extract<63:56>(v2059)
  t445 = extract<55:48>(v2059)
  t446 = extract<47:40>(v2059)
  t447 = extract<39:32>(v2059)
  t448 = extract<31:24>(v2059)
  t449 = extract<23:16>(v2059)
  t450 = extract<15:8>(v2059)
  t451 = extract<63:56>(v2049)
  t452 = extract<55:48>(v2049)
  t453 = extract<47:40>(v2049)
  t454 = extract<39:32>(v2049)
  t455 = extract<31:24>(v2049)
  t456 = extract<23:16>(v2049)
  t457 = extract<15:8>(v2049)
  t458 = extract<63:56>(v2792)
  t459 = extract<55:48>(v2792)
  t460 = extract<47:40>(v2792)
  t461 = extract<39:32>(v2792)
  t462 = extract<31:24>(v2792)
  t463 = extract<23:16>(v2792)
  t464 = extract<15:8>(v2792)
  t465 = extract<63:56>(v2828)
  t466 = extract<55:48>(v2828)
  t467 = extract<47:40>(v2828)
  t468 = extract<39:32>(v2828)
  t469 = extract<31:24>(v2828)
  t470 = extract<23:16>(v2828)
  t471 = extract<15:8>(v2828)
  t472 = extract<63:56>(v2845)
  t473 = extract<55:48>(v2845)
  t474 = extract<47:40>(v2845)
  t475 = extract<39:32>(v2845)
  t476 = extract<31:24>(v2845)
  t477 = extract<23:16>(v2845)
  t478 = extract<15:8>(v2845)
  t479 = (extract<31:0>(v2873) ^ extract<31:0>(v2895))
  t480 = (0x44db28b9 * v2902)
  t481 = (extract<31:0>(v2924) ^ extract<31:0>(v2948))
  t482 = (0x9746232b * v2955)
  t483 = (v2969 ^ v2910)
  t484 = extract<63:56>(v2965)
  t485 = extract<55:48>(v2965)
  t486 = extract<47:40>(v2965)
  t487 = extract<39:32>(v2965)
  t488 = extract<31:24>(v2965)
  t489 = extract<23:16>(v2965)
  t490 = extract<15:8>(v2965)
  t491 = extract<31:0>(v2965)
  t492 = (v3010 << (zext<32>(((extract<7:0>(v2974) ^ 0xdb) + 0xdc)) & 0x1f))
  t493 = (v3013 ^ extract<31:0>(v2965))
  t494 = extract<31:0>(v3028)
  t495 = (v3036 >> (zext<32>(((extract<7:0>(v2974) ^ 0x39) + 0x3e)) & 0x1f))
  t496 = (v3049 ^ v3036)
  t497 = extract<63:56>(v3066)
  t498 = extract<55:48>(v3066)
  t499 = extract<47:40>(v3066)
  t500 = extract<39:32>(v3066)
  t501 = extract<31:24>(v3065)
  t502 = extract<23:16>(v3065)
  t503 = extract<15:8>(v3065)
  t504 = extract<63:56>(v3139)
  t505 = extract<55:48>(v3139)
  t506 = extract<47:40>(v3139)
  t507 = extract<39:32>(v3139)
  t508 = extract<31:24>(v3139)
  t509 = extract<23:16>(v3139)
  t510 = extract<15:8>(v3139)
  t511 = extract<63:56>(v3205)
  t512 = extract<55:48>(v3205)
  t513 = extract<47:40>(v3205)
  t514 = extract<39:32>(v3205)
  t515 = extract<31:24>(v3205)
  t516 = extract<23:16>(v3205)
  t517 = extract<15:8>(v3205)
  t518 = extract<63:56>(v3218)
  t519 = extract<55:48>(v3218)
  t520 = extract<47:40>(v3218)
  t521 = extract<39:32>(v3218)
  t522 = extract<31:24>(v3218)
  t523 = extract<23:16>(v3218)
  t524 = extract<15:8>(v3218)
  t525 = extract<63:56>(v3257)
  t526 = extract<55:48>(v3257)
  t527 = extract<47:40>(v3257)
  t528 = extract<39:32>(v3257)
  t529 = extract<31:24>(v3257)
  t530 = extract<23:16>(v3257)
  t531 = extract<15:8>(v3257)
  t532 = extract<63:56>(v3285)
  t533 = extract<55:48>(v3285)
  t534 = extract<47:40>(v3285)
  t535 = extract<39:32>(v3285)
  t536 = extract<31:24>(v3285)
  t537 = extract<23:16>(v3285)
  t538 = extract<15:8>(v3285)
  t539 = extract<63:56>(v3311)
  t540 = extract<55:48>(v3311)
  t541 = extract<47:40>(v3311)
  t542 = extract<39:32>(v3311)
  t543 = extract<31:24>(v3311)
  t544 = extract<23:16>(v3311)
  t545 = extract<15:8>(v3311)
  t546 = extract<63:56>(v3324)
  t547 = extract<55:48>(v3324)
  t548 = extract<47:40>(v3324)
  t549 = extract<39:32>(v3324)
  t550 = extract<31:24>(v3324)
  t551 = extract<23:16>(v3324)
  t552 = extract<15:8>(v3324)
  t553 = extract<63:56>(v3337)
  t554 = extract<55:48>(v3337)
  t555 = extract<47:40>(v3337)
  t556 = extract<39:32>(v3337)
  t557 = extract<31:24>(v3337)
  t558 = extract<23:16>(v3337)
  t559 = extract<15:8>(v3337)
  t560 = concat(v1055, v1053, v1051, v1049, v1047, v1045, v1043, v1041, v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t561 = concat(v1087, v1085, v1083, v1081, v1079, v1077, v1075, v1073, v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
  t562 = concat(v1119, v1117, v1115, v1113, v1111, v1109, v1107, v1105, v1103, v1101, v1099, v1097, v1095, v1093, v1091, v1089)
  t563 = concat(v1151, v1149, v1147, v1145, v1143, v1141, v1139, v1137, v1135, v1133, v1131, v1129, v1127, v1125, v1123, v1121)
  t564 = extract<31:0>(v4294)
  t565 = (v4298 & 0x7ffffffc)
  t566 = (v4311 & 0x7fffffff)
  t567 = extract<31:0>(v4357)
  t568 = (v4364 & 0x7fffffff)
  t569 = (v4301 - v4316)
  t570 = extract<31:0>(v4390)
  t571 = extract<31:0>((v4393 + v4357))
  t572 = (v4401 & 0x7fffffff)
  t573 = (v4367 - v4420)
  t574 = (v4392 & 0x7fffffff)
  t575 = ((((((~(v4384) & ~(v4388)) == 1) ? 0x1 : 0x0) & ((v4467 == 1) ? 0x1 : 0x0)) | (((~(v4454) & ~(v4458)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4437))
  t576 = zext<?>(v4493)
  t577 = (v4648 & 0x7fffffff)
  t578 = -(v4651)
  t579 = (extract<31:0>(v4357) + extract<31:0>(v4692))
  t580 = (0x7fffffff & v4694)
  t581 = -(v4711)
  t582 = (v4694 & 0x7fffffff)
  t583 = ((((((~(v4686) & ~(v4690)) == 1) ? 0x1 : 0x0) & ((v4763 == 1) ? 0x1 : 0x0)) | (((~(v4750) & ~(v4754)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4437))
  t584 = zext<?>(v4796)
  t585 = extract<63:56>(v4807)
  t586 = extract<55:48>(v4807)
  t587 = extract<47:40>(v4807)
  t588 = extract<39:32>(v4807)
  t589 = extract<31:24>(v4807)
  t590 = extract<23:16>(v4807)
  t591 = extract<15:8>(v4807)
  t592 = extract<63:56>(v4835)
  t593 = extract<55:48>(v4835)
  t594 = extract<47:40>(v4835)
  t595 = extract<39:32>(v4835)
  t596 = extract<31:24>(v4835)
  t597 = extract<23:16>(v4835)
  t598 = extract<15:8>(v4835)
  t599 = extract<31:0>(v4854)
  t600 = (v4863 & 0x7fff)
  t601 = extract<31:0>(v4866)
  t602 = (v4942 >> 0xf)
  t603 = -(extract<15:0>(v4897))
  t604 = (v4947 + extract<31:0>(v4987))
  t605 = (v5006 & 0x7fff)
  t606 = (0x7fff & v5006)
  t607 = (v5006 << 0xf)
  t608 = (v5049 | v4905)
  t609 = extract<31:24>(v5057)
  t610 = extract<23:16>(v5057)
  t611 = extract<15:8>(v5057)
  t612 = extract<31:0>(v4945)
  t613 = (v5081 >> 0x1e)
  t614 = -(extract<15:0>(v5017))
  t615 = (v5109 & 0x7fff)
  t616 = (extract<7:0>(v5084) + (((((~(v4981) & ~(v4985)) == 1) ? 0x1 : 0x0) & ((v5123 == 1) ? 0x1 : 0x0)) | (((~(v5101) & ~(v5105)) == 1) ? 0x1 : 0x0)))
  t617 = zext<?>(v5222)
  t618 = (v5223 << 0x1e)
  t619 = (v5057 & 0x3fffffff)
  t620 = (v5236 | v5226)
  t621 = extract<31:24>(v5244)
  t622 = extract<23:16>(v5244)
  t623 = extract<15:8>(v5244)
  t624 = (v5464 - v5471)
  t625 = ((v5486 == 1) ? 0x1 : 0x0)
  t626 = (v5560 - v5567)
  t627 = ((v5582 == 1) ? 0x1 : 0x0)
  t628 = extract<31:0>(v5597)
  t629 = (v5662 - v5669)
  t630 = ((v5691 == 1) ? 0x1 : 0x0)
  t631 = extract<31:0>(v5706)
  t632 = (((v5582 == 1) ? 0x1 : 0x0) & ((v5486 == 1) ? 0x1 : 0x0))
  t633 = zext<?>(v5743)
  t634 = (v5744 & extract<31:0>(v5706))
  t635 = extract<63:56>(v5748)
  t636 = extract<55:48>(v5748)
  t637 = extract<47:40>(v5748)
  t638 = extract<39:32>(v5748)
  t639 = extract<31:24>(v5747)
  t640 = extract<23:16>(v5747)
  t641 = extract<15:8>(v5747)
  t642 = extract<31:0>(v5849)
  t643 = (v5851 & 0xc1191b38)
  t644 = (extract<31:0>(v5926) & 0x39b58ba)
  t645 = (v5908 - v5901)
  t646 = (extract<31:0>(v5956) | v5933)
  t647 = (v5901 - v5894)
  t648 = (extract<31:0>(v5917) + zext<?>(v5968))
  t649 = (v5974 - v5958)
  t650 = (v5983 + 0x21cdac5d)
  t651 = extract<63:56>(v6254)
  t652 = extract<55:48>(v6254)
  t653 = extract<47:40>(v6254)
  t654 = extract<39:32>(v6254)
  t655 = extract<31:24>(v6254)
  t656 = extract<23:16>(v6254)
  t657 = extract<15:8>(v6254)
  t658 = extract<63:56>(v6015)
  t659 = extract<55:48>(v6015)
  t660 = extract<47:40>(v6015)
  t661 = extract<39:32>(v6015)
  t662 = extract<31:24>(v6015)
  t663 = extract<23:16>(v6015)
  t664 = extract<15:8>(v6015)
  t665 = extract<63:56>(v6674)
  t666 = extract<55:48>(v6674)
  t667 = extract<47:40>(v6674)
  t668 = extract<39:32>(v6674)
  t669 = extract<31:24>(v6674)
  t670 = extract<23:16>(v6674)
  t671 = extract<15:8>(v6674)
  t672 = extract<63:56>(v7345)
  t673 = extract<55:48>(v7345)
  t674 = extract<47:40>(v7345)
  t675 = extract<39:32>(v7345)
  t676 = extract<31:24>(v7345)
  t677 = extract<23:16>(v7345)
  t678 = extract<15:8>(v7345)
  t679 = extract<31:0>(v8258)
  t680 = (v8260 & 0xfffffff)
  t681 = (v8271 & 0x7f812a4)
  t682 = (v8274 + v8274)
  t683 = extract<31:0>((0xff812a4 + v8258))
  t684 = (v8291 & 0xfffffff)
  t685 = -(v8282)
  t686 = (v8302 + extract<31:0>(v8258))
  t687 = (v8311 + 0xff812a4)
  t688 = (v8320 & 0xfffffff)
  t689 = extract<31:0>(v8339)
  t690 = (v8346 & 0xfffffff)
  t691 = (extract<31:0>(v8357) & 0x1291aaf)
  t692 = (v8329 - v8294)
  t693 = extract<7:0>(v5244)
  t694 = (v8294 - v8263)
  t695 = ((extract<31:0>(v8339) + 0x8948d57) + zext<?>(v8404))
  t696 = (v8410 - v8364)
  t697 = (v8421 - extract<31:0>(v8387))
  t698 = (v8430 & 0xfffffff)
  t699 = (v8410 & 0xfffffff)
  t700 = (v8457 - v8483)
  t701 = (v8364 + extract<31:0>(v8387))
  t702 = (v8483 - v8349)
  t703 = (~(((((((~(v8381) & ~(v8385)) == 1) ? 0x1 : 0x0) & ((v8508 == 1) ? 0x1 : 0x0)) | (((~(v8493) & ~(v8497)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8476))) + (extract<7:0>(v8469) + zext<?>(v8536)))
  t704 = zext<?>(v8560)
  t705 = concat(extract<31:0>((v3461 >> 0x60)), extract<31:0>((v3461 >> 0x40)), extract<31:0>((v3461 >> 0x60)), extract<31:0>((v3461 >> 0x40)))
  t706 = ((((v5691 == 1) ? 0x1 : 0x0) & ((v5486 == 1) ? 0x1 : 0x0)) & ((v5582 == 1) ? 0x1 : 0x0))
  t707 = zext<?>(v8729)
  t708 = extract<63:56>(v8871)
  t709 = extract<55:48>(v8871)
  t710 = extract<47:40>(v8871)
  t711 = extract<39:32>(v8871)
  t712 = extract<31:24>(v8871)
  t713 = extract<23:16>(v8871)
  t714 = extract<15:8>(v8871)
  t715 = extract<63:56>(v9029)
  t716 = extract<55:48>(v9029)
  t717 = extract<47:40>(v9029)
  t718 = extract<39:32>(v9029)
  t719 = extract<31:24>(v9029)
  t720 = extract<23:16>(v9029)
  t721 = extract<15:8>(v9029)
  t722 = extract<63:56>(v9215)
  t723 = extract<55:48>(v9215)
  t724 = extract<47:40>(v9215)
  t725 = extract<39:32>(v9215)
  t726 = extract<31:24>(v9215)
  t727 = extract<23:16>(v9215)
  t728 = extract<15:8>(v9215)
  t729 = extract<63:56>(v9758)
  t730 = extract<55:48>(v9758)
  t731 = extract<47:40>(v9758)
  t732 = extract<39:32>(v9758)
  t733 = extract<31:24>(v9758)
  t734 = extract<23:16>(v9758)
  t735 = extract<15:8>(v9758)
  t736 = extract<63:56>(v9864)
  t737 = extract<55:48>(v9864)
  t738 = extract<47:40>(v9864)
  t739 = extract<39:32>(v9864)
  t740 = extract<31:24>(v9864)
  t741 = extract<23:16>(v9864)
  t742 = extract<15:8>(v9864)
  t743 = concat(extract<31:0>((v3515 >> 0x60)), extract<31:0>((v3515 >> 0x40)), extract<31:0>((v3515 >> 0x60)), extract<31:0>((v3515 >> 0x40)))
  t744 = extract<63:56>(v10081)
  t745 = extract<55:48>(v10081)
  t746 = extract<47:40>(v10081)
  t747 = extract<39:32>(v10081)
  t748 = extract<31:24>(v10081)
  t749 = extract<23:16>(v10081)
  t750 = extract<15:8>(v10081)
  t751 = extract<63:56>(v10198)
  t752 = extract<55:48>(v10198)
  t753 = extract<47:40>(v10198)
  t754 = extract<39:32>(v10198)
  t755 = extract<31:24>(v10198)
  t756 = extract<23:16>(v10198)
  t757 = extract<15:8>(v10198)
  t758 = extract<63:56>(v10355)
  t759 = extract<55:48>(v10355)
  t760 = extract<47:40>(v10355)
  t761 = extract<39:32>(v10355)
  t762 = extract<31:24>(v10355)
  t763 = extract<23:16>(v10355)
  t764 = extract<15:8>(v10355)
  t765 = extract<63:56>(v10566)
  t766 = extract<55:48>(v10566)
  t767 = extract<47:40>(v10566)
  t768 = extract<39:32>(v10566)
  t769 = extract<31:24>(v10566)
  t770 = extract<23:16>(v10566)
  t771 = extract<15:8>(v10566)
  t772 = concat(extract<31:0>((v3402 >> 0x60)), extract<31:0>((v3402 >> 0x40)), extract<31:0>((v3402 >> 0x60)), extract<31:0>((v3402 >> 0x40)))
  t773 = extract<63:56>(v10705)
  t774 = extract<55:48>(v10705)
  t775 = extract<47:40>(v10705)
  t776 = extract<39:32>(v10705)
  t777 = extract<31:24>(v10705)
  t778 = extract<23:16>(v10705)
  t779 = extract<15:8>(v10705)
  t780 = (extract<31:0>(v10806) & 0x29228b)
  t781 = (v10790 - v10783)
  t782 = (extract<31:0>(v10799) + zext<?>(v10823))
  t783 = (v10790 - v10838)
  t784 = (v10829 - (v10813 + zext<?>(v10847)))
  t785 = extract<31:0>(v10879)
  t786 = (v10881 << 0x1d)
  t787 = (v10884 ^ extract<31:0>(v10879))
  t788 = (v10892 >> 0x1)
  t789 = (v10919 ^ v10892)
  t790 = (v10853 + 0x149145)
  t791 = (v10938 << 0x15)
  t792 = (v10981 ^ v10938)
  t793 = (v11004 >> 0x1e)
  t794 = (v11004 << 0x12)
  t795 = (v11039 | v11014)
  t796 = concat(extract<31:0>((v3407 >> 0x60)), extract<31:0>((v3407 >> 0x40)), extract<31:0>((v3407 >> 0x60)), extract<31:0>((v3407 >> 0x40)))
  t797 = extract<63:56>(v11348)
  t798 = extract<55:48>(v11348)
  t799 = extract<47:40>(v11348)
  t800 = extract<39:32>(v11348)
  t801 = extract<31:24>(v11348)
  t802 = extract<23:16>(v11348)
  t803 = extract<15:8>(v11348)
  t804 = concat(v9761, v9762, v9763, v9764, v9765, v9766, v9767, v9768, v9774, v9775, v9776, v9777, v9778, v9779, v9780, v9781)
  t805 = concat(v10101, v10102, v10103, v10104, v10105, v10106, v10107, v10108, v10112, v10113, v10114, v10115, v10116, v10117, v10118, v10119)
  t806 = concat(v10714, v10715, v10716, v10717, v10718, v10719, v10720, v10721, v10928, v10929, v10930, v10931, v10932, v10933, v10934, v10935)
  t807 = concat(v11357, v11358, v11359, v11360, v11361, v11362, v11363, v11364, v11368, v11369, v11370, v11371, v11372, v11373, v11374, v11375)
  t808 = extract<63:56>(v11764)
  t809 = extract<55:48>(v11764)
  t810 = extract<47:40>(v11764)
  t811 = extract<39:32>(v11764)
  t812 = extract<31:24>(v11764)
  t813 = extract<23:16>(v11764)
  t814 = extract<15:8>(v11764)
  t815 = extract<63:56>(v11773)
  t816 = extract<55:48>(v11773)
  t817 = extract<47:40>(v11773)
  t818 = extract<39:32>(v11773)
  t819 = extract<31:24>(v11773)
  t820 = extract<23:16>(v11773)
  t821 = extract<15:8>(v11773)
  t822 = extract<63:56>(v11795)
  t823 = extract<55:48>(v11795)
  t824 = extract<47:40>(v11795)
  t825 = extract<39:32>(v11795)
  t826 = extract<31:24>(v11795)
  t827 = extract<23:16>(v11795)
  t828 = extract<15:8>(v11795)
  t829 = extract<63:56>(v11803)
  t830 = extract<55:48>(v11803)
  t831 = extract<47:40>(v11803)
  t832 = extract<39:32>(v11803)
  t833 = extract<31:24>(v11803)
  t834 = extract<23:16>(v11803)
  t835 = extract<15:8>(v11803)
  t836 = (extract<31:0>(v11977) * 0xffffddd3)
  t837 = (v12060 ^ 0xec73)
  t838 = extract<31:0>(v12030)
  t839 = (v12087 & 0x3)
  t840 = extract<63:56>(v12073)
  t841 = extract<55:48>(v12073)
  t842 = extract<47:40>(v12073)
  t843 = extract<39:32>(v12073)
  t844 = extract<31:24>(v12073)
  t845 = extract<23:16>(v12073)
  t846 = extract<15:8>(v12073)
  t847 = extract<63:56>(v12080)
  t848 = extract<55:48>(v12080)
  t849 = extract<47:40>(v12080)
  t850 = extract<39:32>(v12080)
  t851 = extract<31:24>(v12080)
  t852 = extract<23:16>(v12080)
  t853 = extract<15:8>(v12080)
  t854 = extract<7:0>(v12073)
  t855 = (0x2 * extract<7:0>(v12073))
  t856 = (0x3 * extract<7:0>(v12073))
  t857 = (0x4 * extract<7:0>(v12073))
  t858 = (0x5 * extract<7:0>(v12073))
  t859 = (0x6 * extract<7:0>(v12073))
  t860 = (0x7 * extract<7:0>(v12073))
  t861 = (0x8 * extract<7:0>(v12073))
  t862 = (0x9 * extract<7:0>(v12073))
  t863 = (0xa * extract<7:0>(v12073))
  t864 = (0xb * extract<7:0>(v12073))
  t865 = (0xc * extract<7:0>(v12073))
  t866 = (0xd * extract<7:0>(v12073))
  t867 = (0xe * extract<7:0>(v12073))
  t868 = (0xf * extract<7:0>(v12073))
  t869 = (0x10 * extract<7:0>(v12073))
  t870 = (0x11 * extract<7:0>(v12073))
  t871 = (0x12 * extract<7:0>(v12073))
  t872 = (0x13 * extract<7:0>(v12073))
  t873 = (0x14 * extract<7:0>(v12073))
  t874 = (0x15 * extract<7:0>(v12073))
  t875 = (0x16 * extract<7:0>(v12073))
  t876 = (0x17 * extract<7:0>(v12073))
  t877 = (0x18 * extract<7:0>(v12073))
  t878 = (0x19 * extract<7:0>(v12073))
  t879 = (0x1a * extract<7:0>(v12073))
  t880 = (0x1b * extract<7:0>(v12073))
  t881 = (0x1c * extract<7:0>(v12073))
  t882 = (0x1d * extract<7:0>(v12073))
  t883 = (0x1e * extract<7:0>(v12073))
  t884 = (0x1f * extract<7:0>(v12073))
  t885 = (0x20 * extract<7:0>(v12073))
  t886 = (0x21 * extract<7:0>(v12073))
  t887 = (0x22 * extract<7:0>(v12073))
  t888 = (0x23 * extract<7:0>(v12073))
  t889 = (0x24 * extract<7:0>(v12073))
  t890 = (0x25 * extract<7:0>(v12073))
  t891 = (0x26 * extract<7:0>(v12073))
  t892 = (0x27 * extract<7:0>(v12073))
  t893 = (0x28 * extract<7:0>(v12073))
  t894 = (0x29 * extract<7:0>(v12073))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ec5e4a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425a8c62: mov rbp, rsp
    rbp = v2770;

    // 0x1425a8c6c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1425a8c7a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1425a8c96: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1425a8cb6: imul rdx, rcx
    rdx = t1;

    // 0x1425a8cc4: mov rax, rdx
    rax = v2845;

    // 0x1425a8cc7: mov rdi, rdx
    rdi = v2845;

    // 0x1425a8cce: xor rax, rsi
    rax = t2;

    // 0x1425a8cd1: imul rax, rsi
    rax = t3;

    // 0x1425a8cd5: mov rcx, rax
    rcx = v2873;

    // 0x1425a8cd8: shr rcx, 0x3c
    rcx = t4;

    // 0x1425a8cdc: mov rdx, rax
    rdx = v2873;

    // 0x1425a8cdf: shr rdx, 0x20
    rdx = t5;

    // 0x1425a8ce3: shr rdx, cl
    rdx = t6;

    // 0x1425a8ce6: xor eax, edx
    rax = t7;

    // 0x1425a8ce8: imul esi, eax
    rsi = t8;

    // 0x1425a8cf5: xor rdi, rax
    rdi = t9;

    // 0x1425a8cf8: imul rdi, rax
    rdi = t10;

    // 0x1425a8cfc: mov rcx, rdi
    rcx = v2924;

    // 0x1425a8cff: shr rcx, 0x3c
    rcx = t11;

    // 0x1425a8d03: mov r8, rdi
    r8 = v2924;

    // 0x1425a8d06: shr r8, 0x20
    r8 = t12;

    // 0x1425a8d0a: mov rdx, r14
    rdx = v2841;

    // 0x1425a8d0d: shr r8, cl
    r8 = t13;

    // 0x1425a8d10: xor edi, r8d
    rdi = t14;

    // 0x1425a8d1d: imul r8, r9
    r8 = t15;

    // 0x1425a8d21: imul eax, edi
    rax = t16;

    // 0x1425a8d24: xor eax, esi
    rax = t17;

    // 0x1425a8d26: mov ecx, eax
    rcx = t17;

    // 0x1425a8d28: xor cl, 0xdb
    rcx = t18;

    // 0x1425a8d2b: add cl, 0xdc
    rcx = t19;

    // 0x1425a8d35: mov esi, r8d
    rsi = t20;

    // 0x1425a8d38: shl esi, cl
    rsi = t21;

    // 0x1425a8d3a: xor al, 0x39
    rax = t22;

    // 0x1425a8d3c: add al, 0x3e
    rax = t23;

    // 0x1425a8d3e: xor esi, r8d
    rsi = t24;

    // 0x1425a8d41: mov edi, esi
    rdi = t24;

    // 0x1425a8d43: mov ecx, eax
    rcx = t25;

    // 0x1425a8d45: shr edi, cl
    rdi = t26;

    // 0x1425a8d4a: xor edi, esi
    rdi = t27;

    // 0x1425a8d60: mov rax, rdx
    rax = v3057;

    // 0x1425a8d7a: add rsi, rcx
    rsi = v3117;

    // 0x1425a8d87: imul rax, rdi
    rax = t28;

    // 0x1425a8d8b: add rax, qword ptr [r12 + 0x128]
    rax = v3135;

    // 0x1425a8d9a: mov rcx, r11
    rcx = v2826;

    // 0x1425a8d9d: mov r9, r11
    r9 = v2826;

    // 0x1425a8da4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1425a8dc7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1425a8dd3: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1425a8df4: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1425a8e00: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1425a8e08: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1425a8e17: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1425a8e26: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1425a8e32: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1425a8e41: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1425a8e50: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1425a8e9b: movdqu xmm1, xmmword ptr [rcx + r10]
    zmm1 = t29;

    // 0x1425a8eab: movdqu xmm0, xmmword ptr [rax + rsi]
    zmm0 = t30;

    // 0x1425a8ebd: mov rsi, rdx
    rsi = v3057;

    // 0x1425a8ed7: add rax, rdi
    rax = v3443;

    // 0x1425a8ee4: movdqu xmm3, xmmword ptr [rsi + rax]
    zmm3 = t31;

    // 0x1425a8ef6: mov rsi, rdx
    rsi = v3057;

    // 0x1425a8f10: add rax, rdi
    rax = v3497;

    // 0x1425a8f1d: movdqu xmm2, xmmword ptr [rsi + rax]
    zmm2 = t32;

    // 0x1425a8f2f: mov rdi, r14
    rdi = v2841;

    // 0x1425a8f32: mov r13, r14
    r13 = v2841;

    // 0x1425a8f38: mov rsi, rdi
    rsi = v3531;

    // 0x1425a8f3b: mov r11, rdi
    r11 = v3531;

    // 0x1425a8f55: add rax, rdi
    rax = v3565;

    // 0x1425a8f74: mov rsi, r11
    rsi = v3541;

    // 0x1425a8f8e: add rax, rdi
    rax = v3635;

    // 0x1425a8fad: mov rsi, r11
    rsi = v3541;

    // 0x1425a8fc7: add rax, rdi
    rax = v3705;

    // 0x1425a8fe6: mov rax, r11
    rax = v3541;

    // 0x1425a8ff0: mov rdi, rsi
    rdi = v3744;

    // 0x1425a9018: mov r14, r8
    r14 = v3270;

    // 0x1425a906a: add rcx, rax
    rcx = v3924;

    // 0x1425a907a: mov rax, r11
    rax = v3541;

    // 0x1425a90a2: mov rdi, rsi
    rdi = v3961;

    // 0x1425a90a9: mov r11, r9
    r11 = v3160;

    // 0x1425a90f3: sub rax, rdi
    rax = v4083;

    // 0x1425a9132: sub rsi, rdi
    rsi = v3961;

    // 0x1425a9138: add rdx, rdi
    rdx = v4169;

    // 0x1425a913b: sub rsi, r9
    rsi = v4161;

    // 0x1425a913e: add rdx, r9
    rdx = v4177;

    // 0x1425a9145: add rdx, rsi
    rdx = v4193;

    // 0x1425a9160: mov rax, rdx
    rax = v4215;

    // 0x1425a9170: mov r15, rdx
    r15 = v4215;

    // 0x1425a9182: or r15, rcx
    r15 = v4230;

    // 0x1425a9185: mov r14, r13
    r14 = v3529;

    // 0x1425a918b: mov r13, r14
    r13 = v4278;

    // 0x1425a919c: imul rdi, qword ptr [rbp - 0x30]
    rdi = t33;

    // 0x1425a91a1: mov r10d, edi
    r10 = t34;

    // 0x1425a91a4: and r10d, 0x7ffffffc
    r10 = t35;

    // 0x1425a91ab: mov rax, rdx
    rax = v4215;

    // 0x1425a91ae: lea r9d, [rdx + rdi]
    r9 = t36;

    // 0x1425a91b7: and r9d, esi
    r9 = t37;

    // 0x1425a91c1: mov r12, rdx
    r12 = v4215;

    // 0x1425a91cf: mov r8, rdi
    r8 = v4294;

    // 0x1425a91d2: shr r8, 0x1f
    r8 = t38;

    // 0x1425a91d6: mov edx, r8d
    rdx = t39;

    // 0x1425a91d9: and edx, esi
    rdx = t40;

    // 0x1425a91e1: seta r11b
    r11 = t41;

    // 0x1425a91e5: add r12d, r11d
    r12 = t42;

    // 0x1425a91e8: lea r10d, [r12 + r8]
    r10 = t43;

    // 0x1425a91ec: mov ecx, r10d
    rcx = t43;

    // 0x1425a91ef: shl r10, 0x1f
    r10 = t44;

    // 0x1425a91f3: or r9, r10
    r9 = t45;

    // 0x1425a91f6: and ecx, esi
    rcx = t46;

    // 0x1425a91fc: mov r10, rdi
    r10 = v4294;

    // 0x1425a91ff: shr r10, 0x3e
    r10 = t47;

    // 0x1425a9203: add al, r10b
    rax = t48;

    // 0x1425a9208: seta cl
    rcx = t49;

    // 0x1425a9212: sete dl
    rdx = t50;

    // 0x1425a9215: and r11b, dl
    r11 = t51;

    // 0x1425a9218: or r11b, cl
    r11 = t52;

    // 0x1425a921b: add r11b, al
    r11 = t53;

    // 0x1425a921e: movzx eax, r11b
    rax = t54;

    // 0x1425a9222: shl rax, 0x3e
    rax = t55;

    // 0x1425a9230: and r9, r11
    r9 = t56;

    // 0x1425a9233: sub r9, r15
    r9 = t57;

    // 0x1425a9236: add r9, rax
    r9 = t58;

    // 0x1425a9239: lea rax, [r15 + r13]
    rax = v4269;

    // 0x1425a923d: sub r9, r13
    r9 = v4521;

    // 0x1425a9240: sub r14, r13
    r14 = v4278;

    // 0x1425a9248: add rax, r9
    rax = v4529;

    // 0x1425a924b: sub r14, r9
    r14 = v4539;

    // 0x1425a924e: mov r12, qword ptr [rbp - 0x18]
    r12 = v4141;

    // 0x1425a9267: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3541;

    // 0x1425a927b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4031;

    // 0x1425a9282: or r9, r12
    r9 = v4604;

    // 0x1425a9285: imul rdx, r9
    rdx = v4596;

    // 0x1425a9289: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3270;

    // 0x1425a92a6: lea r12d, [r14 + rdi]
    r12 = t59;

    // 0x1425a92aa: and r12d, esi
    r12 = t60;

    // 0x1425a92ad: mov rcx, r14
    rcx = v4637;

    // 0x1425a92bd: seta dil
    rdi = t61;

    // 0x1425a92c1: add r8d, edi
    r8 = t62;

    // 0x1425a92c4: add ecx, r8d
    rcx = t62;

    // 0x1425a92c7: and esi, ecx
    rsi = t63;

    // 0x1425a92c9: shl rcx, 0x1f
    rcx = t64;

    // 0x1425a92cd: or r12, rcx
    r12 = t65;

    // 0x1425a92d4: add r14b, r10b
    r14 = t48;

    // 0x1425a92d9: seta al
    rax = t66;

    // 0x1425a92e3: sete cl
    rcx = t67;

    // 0x1425a92e6: and dil, cl
    rdi = t68;

    // 0x1425a92e9: or dil, al
    rdi = t69;

    // 0x1425a92ec: add dil, r14b
    rdi = t70;

    // 0x1425a92ef: and r12, r11
    r12 = t71;

    // 0x1425a92f2: movzx eax, dil
    rax = t72;

    // 0x1425a92f6: shl rax, 0x3e
    rax = t73;

    // 0x1425a92fa: or r12, rax
    r12 = t74;

    // 0x1425a930b: sub rax, r12
    rax = t75;

    // 0x1425a930e: imul rax, r9
    rax = v4827;

    // 0x1425a9319: mov rsi, r15
    rsi = v4573;

    // 0x1425a931e: mov rax, qword ptr [rbp - 0xc8]
    rax = v2965;

    // 0x1425a9327: lea r14d, [r15 + rax]
    r14 = t76;

    // 0x1425a932b: mov rdi, rax
    rdi = v4854;

    // 0x1425a932e: mov eax, r14d
    rax = t76;

    // 0x1425a9331: sub r14d, ecx
    r14 = t76;

    // 0x1425a9334: sub r14d, ecx
    r14 = t76;

    // 0x1425a9342: and eax, r9d
    rax = t77;

    // 0x1425a9345: and r14d, r9d
    r14 = t78;

    // 0x1425a935c: mov r15d, edi
    r15 = t79;

    // 0x1425a935f: mov r8, rdi
    r8 = v4866;

    // 0x1425a9362: shr r15d, 0xf
    r15 = t80;

    // 0x1425a9366: add r13d, r15d
    r13 = t80;

    // 0x1425a9375: seta dil
    rdi = t81;

    // 0x1425a9384: add r13d, edi
    r13 = t82;

    // 0x1425a9387: mov edx, r13d
    rdx = t82;

    // 0x1425a938a: and edx, r9d
    rdx = t83;

    // 0x1425a938d: sub r13d, r11d
    r13 = t82;

    // 0x1425a9390: sub r13d, r10d
    r13 = t82;

    // 0x1425a9393: and r9d, r13d
    r9 = t84;

    // 0x1425a9396: shl r13d, 0xf
    r13 = t85;

    // 0x1425a939a: or r13d, r14d
    r13 = t86;

    // 0x1425a93a8: mov r14d, r8d
    r14 = t87;

    // 0x1425a93ab: shr r14d, 0x1e
    r14 = t88;

    // 0x1425a93b6: seta al
    rax = t89;

    // 0x1425a93b9: add r15d, edi
    r15 = t90;

    // 0x1425a93c3: sete sil
    rsi = t91;

    // 0x1425a93c7: and dil, sil
    rdi = t92;

    // 0x1425a93ca: or dil, al
    rdi = t93;

    // 0x1425a93d1: seta al
    rax = t94;

    // 0x1425a93e1: sete dl
    rdx = t95;

    // 0x1425a93ed: add r14b, r13b
    r14 = t96;

    // 0x1425a93f0: add r14b, dil
    r14 = t97;

    // 0x1425a93f3: sub r14b, r10b
    r14 = t97;

    // 0x1425a93f6: movzx eax, r14b
    rax = t98;

    // 0x1425a93fa: shl eax, 0x1e
    rax = t99;

    // 0x1425a93fd: mov ecx, dword ptr [rbp - 0x58]
    rcx = t86;

    // 0x1425a9400: and ecx, 0x3fffffff
    rcx = t100;

    // 0x1425a9406: or ecx, eax
    rcx = t101;

    // 0x1425a9412: mov r8, rbx
    r8 = v4617;

    // 0x1425a9415: mov rcx, rbx
    rcx = v4617;

    // 0x1425a9429: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2807;

    // 0x1425a943d: mov r12, qword ptr [rbp - 0x28]
    r12 = v2845;

    // 0x1425a9441: mov rsi, r12
    rsi = v5305;

    // 0x1425a9444: xor rsi, rdx
    rsi = t102;

    // 0x1425a9447: imul rsi, rdx
    rsi = t103;

    // 0x1425a944b: mov rcx, rsi
    rcx = v5316;

    // 0x1425a944e: shr rcx, 0x3c
    rcx = t104;

    // 0x1425a9452: mov r13, rsi
    r13 = v5316;

    // 0x1425a9455: shr r13, 0x20
    r13 = t105;

    // 0x1425a9459: shr r13, cl
    r13 = t106;

    // 0x1425a9469: xor r13, rsi
    r13 = t107;

    // 0x1425a946c: imul r13, rdx
    r13 = t108;

    // 0x1425a947a: mov rdx, r12
    rdx = v5305;

    // 0x1425a947d: mov rbx, r12
    rbx = v5305;

    // 0x1425a9480: xor rdx, rax
    rdx = t109;

    // 0x1425a9483: imul rdx, rax
    rdx = t110;

    // 0x1425a9487: mov rcx, rdx
    rcx = v5379;

    // 0x1425a948a: shr rcx, 0x3c
    rcx = t111;

    // 0x1425a948e: mov rsi, rdx
    rsi = v5379;

    // 0x1425a9491: shr rsi, 0x20
    rsi = t112;

    // 0x1425a9495: shr rsi, cl
    rsi = t113;

    // 0x1425a9498: xor rsi, rdx
    rsi = t114;

    // 0x1425a949b: imul rsi, rax
    rsi = t115;

    // 0x1425a94ac: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3541;

    // 0x1425a94c0: mov r15, rdi
    r15 = v5440;

    // 0x1425a94cb: mov r12, r8
    r12 = v5261;

    // 0x1425a94ce: xor rsi, r13
    rsi = t116;

    // 0x1425a94e0: setne cl
    rcx = t117;

    // 0x1425a94ea: sete r10b
    r10 = t118;

    // 0x1425a94fc: mov rdx, rbx
    rdx = v5370;

    // 0x1425a94ff: mov rax, rbx
    rax = v5370;

    // 0x1425a9502: xor rdx, r8
    rdx = t119;

    // 0x1425a9505: imul rdx, r8
    rdx = t120;

    // 0x1425a9509: mov rcx, rdx
    rcx = v5520;

    // 0x1425a950c: shr rcx, 0x3c
    rcx = t121;

    // 0x1425a9510: mov rsi, rdx
    rsi = v5520;

    // 0x1425a9513: shr rsi, 0x20
    rsi = t122;

    // 0x1425a9517: shr rsi, cl
    rsi = t123;

    // 0x1425a951a: xor rsi, rdx
    rsi = t124;

    // 0x1425a951d: imul rsi, r8
    rsi = t125;

    // 0x1425a9521: xor rsi, r13
    rsi = t126;

    // 0x1425a9533: setne cl
    rcx = t127;

    // 0x1425a953d: sete bl
    rbx = t128;

    // 0x1425a954d: xor rax, r8
    rax = t129;

    // 0x1425a9550: imul rax, r8
    rax = t130;

    // 0x1425a9554: mov rcx, rax
    rcx = v5612;

    // 0x1425a9557: shr rcx, 0x3c
    rcx = t131;

    // 0x1425a955b: mov rsi, rax
    rsi = v5612;

    // 0x1425a955e: shr rsi, 0x20
    rsi = t132;

    // 0x1425a9562: shr rsi, cl
    rsi = t133;

    // 0x1425a9565: xor rsi, rax
    rsi = t134;

    // 0x1425a9568: imul rsi, r8
    rsi = t135;

    // 0x1425a956c: mov eax, ebx
    rax = t136;

    // 0x1425a956e: and al, r10b
    rax = t137;

    // 0x1425a9571: xor rsi, r13
    rsi = t138;

    // 0x1425a9585: setne dl
    rdx = t139;

    // 0x1425a958f: sete bl
    rbx = t140;

    // 0x1425a9598: mov rcx, r11
    rcx = v5454;

    // 0x1425a959b: sub rcx, r15
    rcx = v5715;

    // 0x1425a95ae: movzx eax, al
    rax = t141;

    // 0x1425a95b1: and eax, ebx
    rax = t142;

    // 0x1425a95b3: imul r14, rax
    r14 = t143;

    // 0x1425a95b7: mov r10, rax
    r10 = v5748;

    // 0x1425a95be: add rcx, r14
    rcx = t144;

    // 0x1425a95c1: sub rdi, r15
    rdi = v5440;

    // 0x1425a95c7: add r9, r15
    r9 = v5788;

    // 0x1425a95ca: mov r15, qword ptr [rbp - 0x10]
    r15 = v4061;

    // 0x1425a95d2: sub rdi, rcx
    rdi = v5780;

    // 0x1425a95d5: add r9, rcx
    r9 = v5796;

    // 0x1425a95dd: add r9, rdi
    r9 = v5818;

    // 0x1425a95e7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3218;

    // 0x1425a95eb: mov edx, edi
    rdx = t145;

    // 0x1425a95ed: and edx, 0xc1191b38
    rdx = t146;

    // 0x1425a95f3: add rdx, rdx
    rdx = t147;

    // 0x1425a95fb: add rcx, rdi
    rcx = t148;

    // 0x1425a95fe: mov rax, rcx
    rax = v5872;

    // 0x1425a9601: sub rcx, rdx
    rcx = t149;

    // 0x1425a9604: mov rdx, rdi
    rdx = v5849;

    // 0x1425a9611: and rdx, rsi
    rdx = t150;

    // 0x1425a9614: and rax, rsi
    rax = t151;

    // 0x1425a9617: and rcx, rsi
    rcx = t152;

    // 0x1425a961a: mov r9, rdi
    r9 = v5849;

    // 0x1425a961d: shr r9, 0x22
    r9 = t153;

    // 0x1425a9621: mov rsi, rdi
    rsi = v5849;

    // 0x1425a9624: shr rsi, 0x21
    rsi = t154;

    // 0x1425a9628: and esi, 0x39b58ba
    rsi = t155;

    // 0x1425a9633: seta bl
    rbx = t156;

    // 0x1425a9636: or ebx, esi
    rbx = t157;

    // 0x1425a963b: adc r9d, 0
    r9 = t158;

    // 0x1425a963f: sub r9d, ebx
    r9 = t159;

    // 0x1425a9642: add r9d, 0x21cdac5d
    r9 = t160;

    // 0x1425a9649: shl r9, 0x22
    r9 = t161;

    // 0x1425a964d: or r9, rcx
    r9 = t162;

    // 0x1425a9650: mov rbx, r9
    rbx = v6008;

    // 0x1425a965d: mov r8, qword ptr [rbp - 0x40]
    r8 = v2807;

    // 0x1425a969f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3160;

    // 0x1425a96a7: add r14, rax
    r14 = v6021;

    // 0x1425a96ba: imul rdx, r10
    rdx = t163;

    // 0x1425a96be: add rax, rdx
    rax = t164;

    // 0x1425a96c1: mov r9, r15
    r9 = v5804;

    // 0x1425a96d8: sub rcx, rax
    rcx = v6141;

    // 0x1425a96eb: add r14, rax
    r14 = v6167;

    // 0x1425a96ee: mov r11, qword ptr [rbp - 0x18]
    r11 = v4141;

    // 0x1425a96f6: add r14, rdx
    r14 = v6175;

    // 0x1425a971a: mov r14, r8
    r14 = v6019;

    // 0x1425a9731: mov r10, rsi
    r10 = v6082;

    // 0x1425a973e: imul rdi, qword ptr [rbp - 0xd8]
    rdi = t165;

    // 0x1425a974d: lea rax, [rcx + rdx]
    rax = v6210;

    // 0x1425a9751: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3272;

    // 0x1425a9758: sub rdi, rax
    rdi = t166;

    // 0x1425a975b: sub rdi, r8
    rdi = t167;

    // 0x1425a9768: add rsi, rdi
    rsi = t168;

    // 0x1425a9778: mov r15, r14
    r15 = v6226;

    // 0x1425a9782: mov r12, r9
    r12 = v6126;

    // 0x1425a9785: sub rdi, rsi
    rdi = v6310;

    // 0x1425a9798: add rcx, rdx
    rcx = v6342;

    // 0x1425a979b: add rcx, rsi
    rcx = v6350;

    // 0x1425a97af: add rdx, rax
    rdx = v6368;

    // 0x1425a97c3: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4215;

    // 0x1425a97ca: mov rax, rsi
    rax = v6401;

    // 0x1425a97cd: xor rax, rdx
    rax = v6399;

    // 0x1425a97d4: mov rcx, rax
    rcx = v6412;

    // 0x1425a97db: mov rdi, rax
    rdi = v6412;

    // 0x1425a97e8: mov r9, rdi
    r9 = v6441;

    // 0x1425a97f5: mov rdi, rsi
    rdi = v6401;

    // 0x1425a97f8: mov r8, rsi
    r8 = v6401;

    // 0x1425a97fb: xor rdi, rax
    rdi = v6450;

    // 0x1425a9802: mov rcx, rdi
    rcx = v6463;

    // 0x1425a9809: mov rsi, rdi
    rsi = v6463;

    // 0x1425a9828: mov rdx, r8
    rdx = v6454;

    // 0x1425a982b: mov r11, r8
    r11 = v6454;

    // 0x1425a982e: xor rdx, rax
    rdx = v6507;

    // 0x1425a9835: mov rcx, rdx
    rcx = v6520;

    // 0x1425a983c: mov rdi, rdx
    rdi = v6520;

    // 0x1425a9867: mov rdx, r11
    rdx = v6511;

    // 0x1425a986a: mov r14, r11
    r14 = v6511;

    // 0x1425a986d: xor rdx, rax
    rdx = v6576;

    // 0x1425a9874: mov rcx, rdx
    rcx = v6589;

    // 0x1425a987b: mov rdi, rdx
    rdi = v6589;

    // 0x1425a9882: shr rdi, cl
    rdi = v6604;

    // 0x1425a98b2: sub rcx, rbx
    rcx = t169;

    // 0x1425a98b9: add rcx, rbx
    rcx = v6015;

    // 0x1425a98ed: mov rdx, r14
    rdx = v6580;

    // 0x1425a98f0: xor rdx, rax
    rdx = v6737;

    // 0x1425a98f7: mov rcx, rdx
    rcx = v6748;

    // 0x1425a98fe: mov r8, rdx
    r8 = v6748;

    // 0x1425a9924: mov r9, rcx
    r9 = v6812;

    // 0x1425a9931: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2805;

    // 0x1425a9938: mov rdx, r8
    rdx = v6818;

    // 0x1425a9942: mov rcx, rdx
    rcx = v6829;

    // 0x1425a9949: mov rsi, rdx
    rsi = v6829;

    // 0x1425a996b: mov rdx, r8
    rdx = v6818;

    // 0x1425a9975: mov rcx, rdx
    rcx = v6898;

    // 0x1425a997c: mov rdi, rdx
    rdi = v6898;

    // 0x1425a99a1: sub r15, r11
    r15 = v6951;

    // 0x1425a99d1: mov rdx, r8
    rdx = v6818;

    // 0x1425a99db: mov rcx, rdx
    rcx = v7012;

    // 0x1425a99e2: mov rdi, rdx
    rdi = v7012;

    // 0x1425a9a15: mov rdx, r8
    rdx = v6818;

    // 0x1425a9a1f: mov rcx, rdx
    rcx = v7086;

    // 0x1425a9a26: mov rdi, rdx
    rdi = v7086;

    // 0x1425a9a47: sete bl
    rbx = t170;

    // 0x1425a9a57: mov rdx, r8
    rdx = v6818;

    // 0x1425a9a61: mov rcx, rdx
    rcx = v7160;

    // 0x1425a9a68: mov rdi, rdx
    rdi = v7160;

    // 0x1425a9a83: add r15, r11
    r15 = v6938;

    // 0x1425a9a86: mov rax, rdi
    rax = v7200;

    // 0x1425a9a89: sub rax, r15
    rax = v7226;

    // 0x1425a9aaf: add r14, r15
    r14 = v7218;

    // 0x1425a9abc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2845;

    // 0x1425a9ac0: xor rdx, rax
    rdx = t171;

    // 0x1425a9ac3: imul rdx, rax
    rdx = t172;

    // 0x1425a9ac7: mov rcx, rdx
    rcx = v7305;

    // 0x1425a9aca: shr rcx, 0x3c
    rcx = t173;

    // 0x1425a9ace: mov rsi, rdx
    rsi = v7305;

    // 0x1425a9ad1: shr rsi, 0x20
    rsi = t174;

    // 0x1425a9ad5: shr rsi, cl
    rsi = t175;

    // 0x1425a9ad8: xor rsi, rdx
    rsi = t176;

    // 0x1425a9adb: imul rsi, rax
    rsi = t177;

    // 0x1425a9adf: xor rsi, r13
    rsi = t178;

    // 0x1425a9ae9: mov r8, qword ptr [rbp - 0x10]
    r8 = v4061;

    // 0x1425a9af0: mov r11, qword ptr [rbp - 0x40]
    r11 = v2807;

    // 0x1425a9b01: sub r10, r14
    r10 = v7376;

    // 0x1425a9b0f: sub rsi, r14
    rsi = v7345;

    // 0x1425a9b12: sub rsi, r10
    rsi = v7403;

    // 0x1425a9b1f: mov r13, qword ptr [rbp - 0x48]
    r13 = v3218;

    // 0x1425a9b23: mov rdx, r13
    rdx = v7421;

    // 0x1425a9b26: xor rdx, rax
    rdx = t179;

    // 0x1425a9b29: imul rdx, rax
    rdx = t180;

    // 0x1425a9b2d: mov rcx, rdx
    rcx = v7432;

    // 0x1425a9b30: shr rcx, 0x3c
    rcx = t181;

    // 0x1425a9b34: mov r15, rdx
    r15 = v7432;

    // 0x1425a9b37: shr r15, 0x20
    r15 = t182;

    // 0x1425a9b3b: shr r15, cl
    r15 = t183;

    // 0x1425a9b48: add rbx, rsi
    rbx = t184;

    // 0x1425a9b4b: xor r15, rdx
    r15 = t185;

    // 0x1425a9b4e: imul r15, rax
    r15 = t186;

    // 0x1425a9b5c: mov rsi, r13
    rsi = v7421;

    // 0x1425a9b5f: xor rsi, rdx
    rsi = t187;

    // 0x1425a9b62: imul rsi, rdx
    rsi = t188;

    // 0x1425a9b66: mov rcx, rsi
    rcx = v7493;

    // 0x1425a9b69: shr rcx, 0x3c
    rcx = t189;

    // 0x1425a9b6d: mov rax, rsi
    rax = v7493;

    // 0x1425a9b70: shr rax, 0x20
    rax = t190;

    // 0x1425a9b74: shr rax, cl
    rax = t191;

    // 0x1425a9b77: xor rax, rsi
    rax = t192;

    // 0x1425a9b7a: imul rax, rdx
    rax = t193;

    // 0x1425a9b7e: xor rax, r15
    rax = t194;

    // 0x1425a9b8b: mov rsi, r13
    rsi = v7421;

    // 0x1425a9b8e: xor rsi, rdx
    rsi = t195;

    // 0x1425a9b91: imul rsi, rdx
    rsi = t196;

    // 0x1425a9b95: mov rcx, rsi
    rcx = v7551;

    // 0x1425a9b98: shr rcx, 0x3c
    rcx = t197;

    // 0x1425a9b9c: mov r9, rsi
    r9 = v7551;

    // 0x1425a9b9f: shr r9, 0x20
    r9 = t198;

    // 0x1425a9ba3: shr r9, cl
    r9 = t199;

    // 0x1425a9bb0: xor rcx, rax
    rcx = t200;

    // 0x1425a9bb3: xor r9, rsi
    r9 = t201;

    // 0x1425a9bb6: imul r9, rdx
    r9 = t202;

    // 0x1425a9bba: xor r9, r15
    r9 = t203;

    // 0x1425a9bc7: xor rdi, r9
    rdi = t204;

    // 0x1425a9bca: or rdi, rcx
    rdi = t205;

    // 0x1425a9bd7: mov rdx, r13
    rdx = v7421;

    // 0x1425a9bda: xor rdx, rax
    rdx = t206;

    // 0x1425a9bdd: imul rdx, rax
    rdx = t207;

    // 0x1425a9be1: mov rcx, rdx
    rcx = v7634;

    // 0x1425a9be4: shr rcx, 0x3c
    rcx = t208;

    // 0x1425a9be8: mov rsi, rdx
    rsi = v7634;

    // 0x1425a9beb: shr rsi, 0x20
    rsi = t209;

    // 0x1425a9bef: shr rsi, cl
    rsi = t210;

    // 0x1425a9bf2: xor rsi, rdx
    rsi = t211;

    // 0x1425a9bf5: imul rsi, rax
    rsi = t212;

    // 0x1425a9bf9: xor rsi, r15
    rsi = t213;

    // 0x1425a9c06: xor rax, rsi
    rax = t214;

    // 0x1425a9c09: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5748;

    // 0x1425a9c1b: mov r8, r11
    r8 = v7367;

    // 0x1425a9c1e: mov r12, qword ptr [rbp - 0x18]
    r12 = v4141;

    // 0x1425a9c29: add r9, r14
    r9 = v7286;

    // 0x1425a9c36: sub rsi, r9
    rsi = v7737;

    // 0x1425a9c4a: or rax, rdi
    rax = t215;

    // 0x1425a9c4d: sete r11b
    r11 = t216;

    // 0x1425a9c5b: mov rdi, r13
    rdi = v7421;

    // 0x1425a9c5e: xor rdi, rax
    rdi = t217;

    // 0x1425a9c61: imul rdi, rax
    rdi = t218;

    // 0x1425a9c65: mov rcx, rdi
    rcx = v7791;

    // 0x1425a9c68: shr rcx, 0x3c
    rcx = t219;

    // 0x1425a9c6c: mov rdx, rdi
    rdx = v7791;

    // 0x1425a9c6f: shr rdx, 0x20
    rdx = t220;

    // 0x1425a9c73: shr rdx, cl
    rdx = t221;

    // 0x1425a9c76: xor rdx, rdi
    rdx = t222;

    // 0x1425a9c79: imul rdx, rax
    rdx = t223;

    // 0x1425a9c7d: xor rdx, r15
    rdx = t224;

    // 0x1425a9c80: sub rdx, r14
    rdx = v7831;

    // 0x1425a9c83: sub rdx, r10
    rdx = v7838;

    // 0x1425a9c86: sub rdx, rbx
    rdx = v7846;

    // 0x1425a9c89: sub rdx, rsi
    rdx = v7854;

    // 0x1425a9c96: add rax, rdx
    rax = t225;

    // 0x1425a9c99: add r9, qword ptr [rbp - 0xe0]
    r9 = v3166;

    // 0x1425a9ca0: add r9, rsi
    r9 = v7880;

    // 0x1425a9cd8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3270;

    // 0x1425a9cf9: add r9, rax
    r9 = v7995;

    // 0x1425a9d00: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2792;

    // 0x1425a9d04: sub rsi, r15
    rsi = t226;

    // 0x1425a9d07: mov rax, qword ptr [rbp - 0x68]
    rax = v6858;

    // 0x1425a9d23: add r15, rax
    r15 = v7986;

    // 0x1425a9d26: mov rcx, rdx
    rcx = v7957;

    // 0x1425a9d52: sub rcx, rdi
    rcx = v8104;

    // 0x1425a9d62: add rax, rdi
    rax = v8094;

    // 0x1425a9d65: sub rsi, rax
    rsi = v8024;

    // 0x1425a9d6d: sub rsi, r14
    rsi = v8138;

    // 0x1425a9d7a: add r13, rsi
    r13 = t227;

    // 0x1425a9d92: sub rax, rdi
    rax = v8181;

    // 0x1425a9d95: sub rax, r14
    rax = v8189;

    // 0x1425a9d98: sub rax, r13
    rax = v8197;

    // 0x1425a9db4: or r11, qword ptr [rbp - 0xa8]
    r11 = v7747;

    // 0x1425a9dc5: mov r9, qword ptr [rbp - 0x78]
    r9 = v3257;

    // 0x1425a9dc9: mov edx, r9d
    rdx = t228;

    // 0x1425a9dcc: and edx, r8d
    rdx = t229;

    // 0x1425a9dcf: mov eax, r9d
    rax = t230;

    // 0x1425a9dd2: and eax, 0x7f812a4
    rax = t231;

    // 0x1425a9dd7: add eax, eax
    rax = t232;

    // 0x1425a9dd9: lea r11d, [r9 + 0xff812a4]
    r11 = t233;

    // 0x1425a9de0: and r11d, r8d
    r11 = t234;

    // 0x1425a9de3: neg eax
    rax = t235;

    // 0x1425a9de5: add eax, r9d
    rax = t236;

    // 0x1425a9de8: add eax, 0xff812a4
    rax = t237;

    // 0x1425a9ded: and eax, r8d
    rax = t238;

    // 0x1425a9df0: mov rsi, r9
    rsi = v8258;

    // 0x1425a9df3: shr rsi, 0x1c
    rsi = t239;

    // 0x1425a9df7: mov ecx, esi
    rcx = t240;

    // 0x1425a9df9: and ecx, r8d
    rcx = t241;

    // 0x1425a9dfc: shr r9, 0x1b
    r9 = t242;

    // 0x1425a9e00: and r9d, 0x1291aaf
    r9 = t243;

    // 0x1425a9e0c: seta bl
    rbx = t244;

    // 0x1425a9e0f: mov r12, qword ptr [rbp - 0x130]
    r12 = v4807;

    // 0x1425a9e16: mov r8, qword ptr [rbp - 0x128]
    r8 = v4835;

    // 0x1425a9e1d: mov r10d, dword ptr [rbp - 0x58]
    r10 = t101;

    // 0x1425a9e28: adc esi, 0x8948d57
    rsi = t245;

    // 0x1425a9e2e: mov edx, esi
    rdx = t245;

    // 0x1425a9e30: sub edx, r9d
    rdx = t246;

    // 0x1425a9e33: sub edx, ebx
    rdx = t247;

    // 0x1425a9e35: mov r11d, edx
    r11 = t247;

    // 0x1425a9e38: shl rdx, 0x1c
    rdx = t248;

    // 0x1425a9e3c: or rax, rdx
    rax = t249;

    // 0x1425a9e45: and r11d, r8d
    r11 = t250;

    // 0x1425a9e48: mov r12, qword ptr [rbp - 0x78]
    r12 = v3257;

    // 0x1425a9e4c: mov rdx, r12
    rdx = v8465;

    // 0x1425a9e4f: shr rdx, 0x38
    rdx = t251;

    // 0x1425a9e53: shr r12, 0x37
    r12 = t252;

    // 0x1425a9e57: and esi, r8d
    rsi = t253;

    // 0x1425a9e5d: seta r11b
    r11 = t254;

    // 0x1425a9e61: add r9d, ebx
    r9 = t255;

    // 0x1425a9e64: sete r9b
    r9 = t256;

    // 0x1425a9e68: and bl, r9b
    rbx = t257;

    // 0x1425a9e6b: or bl, r11b
    rbx = t258;

    // 0x1425a9e6e: add bl, r12b
    rbx = t259;

    // 0x1425a9e73: adc dl, 0
    rdx = t260;

    // 0x1425a9e76: not bl
    rbx = t261;

    // 0x1425a9e78: add bl, dl
    rbx = t262;

    // 0x1425a9e7a: movzx edx, bl
    rdx = t263;

    // 0x1425a9e7d: shl rdx, 0x38
    rdx = t264;

    // 0x1425a9e8b: and rax, rcx
    rax = t265;

    // 0x1425a9e8e: sub rax, r15
    rax = t266;

    // 0x1425a9e91: add rax, rdx
    rax = t267;

    // 0x1425a9e94: sub rax, rdi
    rax = v8588;

    // 0x1425a9e97: add rdi, r15
    rdi = v8058;

    // 0x1425a9e9a: sub rax, r14
    rax = v8596;

    // 0x1425a9e9d: add rdi, r14
    rdi = v8604;

    // 0x1425a9ea0: sub rax, r13
    rax = v8612;

    // 0x1425a9ea3: add rdi, r13
    rdi = v8620;

    // 0x1425a9ea6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8223;

    // 0x1425a9ead: sub rax, rcx
    rax = v8628;

    // 0x1425a9eb0: add rdi, rcx
    rdi = v8636;

    // 0x1425a9eb8: add rdi, rax
    rdi = v8654;

    // 0x1425a9ebf: pshufd xmm4, xmm3, 0xee
    zmm4 = t268;

    // 0x1425a9ec4: movq rcx, xmm3
    rcx = t269;

    // 0x1425a9ec9: mov r9, qword ptr [rbp - 0x170]
    r9 = v3192;

    // 0x1425a9ed0: sub r9, rcx
    r9 = t270;

    // 0x1425a9ed3: movq rsi, xmm4
    rsi = t271;

    // 0x1425a9ed8: mov r11, qword ptr [rbp - 0x178]
    r11 = v3179;

    // 0x1425a9edf: sbb r11, rsi
    r11 = t272;

    // 0x1425a9ee2: mov eax, dword ptr [rbp - 0x8c]
    rax = t273;

    // 0x1425a9ee8: and al, byte ptr [rbp - 4]
    rax = t274;

    // 0x1425a9eeb: and al, byte ptr [rbp - 5]
    rax = t275;

    // 0x1425a9eee: movzx r8d, al
    r8 = t276;

    // 0x1425a9ef2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4061;

    // 0x1425a9ef9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3160;

    // 0x1425a9f02: mov al, byte ptr [rbp - 1]
    rax = t277;

    // 0x1425a9f05: and al, byte ptr [rbp - 2]
    rax = t277;

    // 0x1425a9f08: and al, byte ptr [rbp - 3]
    rax = t277;

    // 0x1425a9f21: mov r12, qword ptr [rbp - 0x68]
    r12 = v6858;

    // 0x1425a9f2c: mov rdi, r11
    rdi = v8704;

    // 0x1425a9f36: add rdx, rdi
    rdx = v8835;

    // 0x1425a9f39: add rax, rcx
    rax = v8688;

    // 0x1425a9f40: adc rdx, rsi
    rdx = t278;

    // 0x1425a9f4c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3298;

    // 0x1425a9f50: mov rsi, rcx
    rsi = v8892;

    // 0x1425a9f64: mov r8, rdi
    r8 = v8917;

    // 0x1425a9f72: add r8, r13
    r8 = v8930;

    // 0x1425a9f7c: mov rax, rdx
    rax = v8942;

    // 0x1425a9f83: add rax, r8
    rax = v8934;

    // 0x1425a9fa0: mov rbx, rax
    rbx = v8955;

    // 0x1425a9fa6: mov r11, rax
    r11 = v8955;

    // 0x1425a9fa9: add rax, r9
    rax = v8979;

    // 0x1425a9fac: add rbx, rbx
    rbx = v8983;

    // 0x1425a9faf: mov r9, rax
    r9 = v8992;

    // 0x1425a9fb2: sub rax, rbx
    rax = v8992;

    // 0x1425a9fb5: mov r14, qword ptr [rbp - 0x98]
    r14 = v7967;

    // 0x1425a9fbc: and r14, qword ptr [rbp - 0x78]
    r14 = t279;

    // 0x1425a9fc0: mov r10, qword ptr [rbp - 0x88]
    r10 = v3205;

    // 0x1425a9fc7: sub r10, r14
    r10 = t280;

    // 0x1425a9fd5: add r14, r12
    r14 = v9020;

    // 0x1425aa005: mov r10, qword ptr [rbp - 0x80]
    r10 = v3298;

    // 0x1425aa009: mov rcx, r10
    rcx = v9123;

    // 0x1425aa020: mov rcx, r15
    rcx = v8972;

    // 0x1425aa03f: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5830;

    // 0x1425aa046: mov r8, qword ptr [rbp - 0x100]
    r8 = v6674;

    // 0x1425aa079: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6189;

    // 0x1425aa080: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6380;

    // 0x1425aa0a9: sub rcx, r14
    rcx = t281;

    // 0x1425aa0b1: lea rax, [r14 + rcx]
    rax = v9052;

    // 0x1425aa0b5: sub r8, rax
    r8 = t282;

    // 0x1425aa0bd: add rcx, r8
    rcx = v9363;

    // 0x1425aa0c0: add r14, rcx
    r14 = v9052;

    // 0x1425aa0c3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9029;

    // 0x1425aa0ca: sub rdx, rcx
    rdx = v9383;

    // 0x1425aa0cd: sub rdx, r12
    rdx = v9385;

    // 0x1425aa0d0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7692;

    // 0x1425aa0d4: mov r13, qword ptr [rbp - 0x28]
    r13 = v7386;

    // 0x1425aa0d8: or rcx, r13
    rcx = v9403;

    // 0x1425aa0df: mov rdi, rdx
    rdi = v9412;

    // 0x1425aa0e2: mov rcx, r10
    rcx = v9123;

    // 0x1425aa112: add r15, rdx
    r15 = v9429;

    // 0x1425aa115: add r14, rdi
    r14 = v9375;

    // 0x1425aa118: mov r10, rdi
    r10 = v9416;

    // 0x1425aa146: mov rdx, r15
    rdx = v9448;

    // 0x1425aa157: mov r9, r15
    r9 = v9448;

    // 0x1425aa190: mov r11, r15
    r11 = v9448;

    // 0x1425aa1b6: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x1425aa1bd: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8003;

    // 0x1425aa1c5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8666;

    // 0x1425aa1ce: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8871;

    // 0x1425aa1d7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8852;

    // 0x1425aa1f4: sub rcx, rax
    rcx = t283;

    // 0x1425aa203: add rcx, rax
    rcx = t284;

    // 0x1425aa206: sub rcx, r8
    rcx = v9834;

    // 0x1425aa209: sub rcx, r10
    rcx = v9842;

    // 0x1425aa20c: mov r8, qword ptr [rbp - 0x30]
    r8 = v8238;

    // 0x1425aa214: add rcx, r14
    rcx = v9456;

    // 0x1425aa21c: mov rax, qword ptr [rbp - 0xa0]
    rax = v2805;

    // 0x1425aa223: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3270;

    // 0x1425aa22a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7937;

    // 0x1425aa234: mov rcx, rax
    rcx = v9897;

    // 0x1425aa244: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6961;

    // 0x1425aa248: or rcx, r13
    rcx = v9403;

    // 0x1425aa24b: mov r13, qword ptr [rbp - 0x38]
    r13 = v7264;

    // 0x1425aa24f: or rcx, r13
    rcx = v9926;

    // 0x1425aa252: mov rsi, rcx
    rsi = v9928;

    // 0x1425aa255: mov r14, qword ptr [rbp - 0x68]
    r14 = v6858;

    // 0x1425aa259: or rsi, r14
    rsi = v9937;

    // 0x1425aa25c: mov rdi, rsi
    rdi = v9939;

    // 0x1425aa25f: mov r15, qword ptr [rbp - 0x60]
    r15 = v7692;

    // 0x1425aa263: or rdi, r15
    rdi = v9948;

    // 0x1425aa27f: sub rax, rdi
    rax = v9981;

    // 0x1425aa28f: add rdi, qword ptr [rbp - 0x98]
    rdi = v7967;

    // 0x1425aa29a: add rdi, rdx
    rdi = v10007;

    // 0x1425aa29d: pshufd xmm3, xmm2, 0xee
    zmm3 = t285;

    // 0x1425aa2a2: movq r9, xmm2
    r9 = t286;

    // 0x1425aa2a7: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3244;

    // 0x1425aa2ae: sub rdx, r9
    rdx = t287;

    // 0x1425aa2b1: movq r10, xmm3
    r10 = t288;

    // 0x1425aa2b6: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3231;

    // 0x1425aa2bd: sbb r11, r10
    r11 = t289;

    // 0x1425aa2c0: mov rax, qword ptr [rbp - 0x18]
    rax = v8815;

    // 0x1425aa2cb: add rdx, r11
    rdx = v10056;

    // 0x1425aa2ce: add rax, r9
    rax = v10030;

    // 0x1425aa2d1: adc rdx, r10
    rdx = t290;

    // 0x1425aa2e3: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3285;

    // 0x1425aa2ea: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6015;

    // 0x1425aa2f1: sub rdi, rdx
    rdi = t291;

    // 0x1425aa2f4: mov rax, rsi
    rax = v9939;

    // 0x1425aa2fb: mov r9, qword ptr [rbp - 0x138]
    r9 = v6254;

    // 0x1425aa302: sub r9, rdx
    r9 = t292;

    // 0x1425aa305: add rdx, rax
    rdx = v10124;

    // 0x1425aa308: sub r9, rax
    r9 = v10142;

    // 0x1425aa30b: sub rdi, rax
    rdi = v10126;

    // 0x1425aa312: add rdx, r9
    rdx = v10150;

    // 0x1425aa315: sub rdi, r9
    rdi = v10166;

    // 0x1425aa31c: add rdi, rdx
    rdi = v10178;

    // 0x1425aa327: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3298;

    // 0x1425aa32b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4215;

    // 0x1425aa332: sub rdx, rdi
    rdx = v10217;

    // 0x1425aa339: add rdi, rsi
    rdi = v10229;

    // 0x1425aa33c: sub rdx, rsi
    rdx = v10221;

    // 0x1425aa349: sub rax, rdi
    rax = v10249;

    // 0x1425aa350: add rdi, rax
    rdi = v10259;

    // 0x1425aa353: sub rdx, rax
    rdx = v10241;

    // 0x1425aa35a: add rdx, rdi
    rdx = v10263;

    // 0x1425aa365: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3311;

    // 0x1425aa36c: mov rax, rsi
    rax = v10302;

    // 0x1425aa36f: and rax, 0xffffffffffff0000
    rax = t293;

    // 0x1425aa37c: or rdx, rax
    rdx = t294;

    // 0x1425aa37f: sub rsi, rdx
    rsi = t295;

    // 0x1425aa382: or rcx, r8
    rcx = v9858;

    // 0x1425aa385: or rcx, r15
    rcx = v9948;

    // 0x1425aa388: or rcx, r14
    rcx = v9937;

    // 0x1425aa38f: add rsi, rdx
    rsi = v10315;

    // 0x1425aa39a: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3324;

    // 0x1425aa3a1: sub rdi, rbx
    rdi = t296;

    // 0x1425aa3a4: mov rax, qword ptr [rbp - 0x190]
    rax = v3744;

    // 0x1425aa3ab: sub rdi, rax
    rdi = t297;

    // 0x1425aa3b8: add rdi, rdx
    rdi = t298;

    // 0x1425aa3bb: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8040;

    // 0x1425aa3c5: mov rax, r14
    rax = v9937;

    // 0x1425aa3cc: sub rdx, rax
    rdx = v10406;

    // 0x1425aa3cf: mov rsi, rdx
    rsi = v10420;

    // 0x1425aa3e4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7386;

    // 0x1425aa3e8: or rsi, r13
    rsi = v9926;

    // 0x1425aa3eb: or rsi, r8
    rsi = v9858;

    // 0x1425aa3ee: or rsi, r15
    rsi = v9948;

    // 0x1425aa3f1: mov r13, r15
    r13 = v9948;

    // 0x1425aa3f4: sub rdi, rax
    rdi = v10396;

    // 0x1425aa3f7: sub rdi, rdx
    rdi = v10469;

    // 0x1425aa3fe: add rax, qword ptr [rbp - 0x1a0]
    rax = v3822;

    // 0x1425aa405: add rax, rdx
    rax = v10489;

    // 0x1425aa408: add rax, rdi
    rax = v10497;

    // 0x1425aa41d: imul rax, qword ptr [rbp - 0x1c0]
    rax = t299;

    // 0x1425aa425: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5584;

    // 0x1425aa42c: or rdx, qword ptr [rbp - 0x168]
    rdx = t300;

    // 0x1425aa433: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5693;

    // 0x1425aa43a: or rsi, qword ptr [rbp - 0xd0]
    rsi = t301;

    // 0x1425aa441: or rdx, r8
    rdx = v10532;

    // 0x1425aa444: or rsi, rdx
    rsi = t302;

    // 0x1425aa447: imul rsi, qword ptr [rbp - 0x1d0]
    rsi = t303;

    // 0x1425aa44f: add rsi, rax
    rsi = t304;

    // 0x1425aa464: mov r8, qword ptr [rbp - 0x40]
    r8 = v2807;

    // 0x1425aa46b: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3337;

    // 0x1425aa472: sub rsi, rax
    rsi = t305;

    // 0x1425aa47f: add rdx, rsi
    rdx = t306;

    // 0x1425aa493: add rcx, rdx
    rcx = v10616;

    // 0x1425aa496: pshufd xmm2, xmm1, 0xee
    zmm2 = t307;

    // 0x1425aa49b: movq rsi, xmm1
    rsi = t308;

    // 0x1425aa4a0: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3363;

    // 0x1425aa4a7: sub rdx, rsi
    rdx = t309;

    // 0x1425aa4aa: movq rdi, xmm2
    rdi = t310;

    // 0x1425aa4af: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v3350;

    // 0x1425aa4b6: sbb r9, rdi
    r9 = t311;

    // 0x1425aa4c1: mov r15, qword ptr [rbp - 0x18]
    r15 = v8815;

    // 0x1425aa4c5: mov rax, r15
    rax = v10676;

    // 0x1425aa4cf: add rdx, r9
    rdx = v10685;

    // 0x1425aa4d2: add rax, rsi
    rax = v10641;

    // 0x1425aa4d5: adc rdx, rdi
    rdx = t312;

    // 0x1425aa4ea: mov r10, qword ptr [rbp - 0x78]
    r10 = v3257;

    // 0x1425aa4ee: and rcx, r10
    rcx = t313;

    // 0x1425aa4f1: add rcx, rcx
    rcx = t314;

    // 0x1425aa4fe: add rsi, r10
    rsi = t315;

    // 0x1425aa501: mov rdi, rsi
    rdi = v10745;

    // 0x1425aa504: sub rsi, rcx
    rsi = t316;

    // 0x1425aa507: mov r9, qword ptr [rbp - 0x1e8]
    r9 = v2828;

    // 0x1425aa50e: mov r11, qword ptr [rbp - 0x188]
    r11 = v4573;

    // 0x1425aa515: sub r9, r11
    r9 = v10763;

    // 0x1425aa51c: mov rcx, r10
    rcx = v10726;

    // 0x1425aa529: and rcx, rbx
    rcx = t317;

    // 0x1425aa52c: and rdi, rbx
    rdi = t318;

    // 0x1425aa52f: mov rdx, r10
    rdx = v10726;

    // 0x1425aa532: shr rdx, 0x2a
    rdx = t319;

    // 0x1425aa536: shr r10, 0x29
    r10 = t320;

    // 0x1425aa53a: and r10d, 0x29228b
    r10 = t321;

    // 0x1425aa544: adc edx, 0
    rdx = t322;

    // 0x1425aa547: and rsi, rbx
    rsi = t323;

    // 0x1425aa54d: sbb edx, r10d
    rdx = t324;

    // 0x1425aa559: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2965;

    // 0x1425aa560: mov edi, r14d
    rdi = t325;

    // 0x1425aa563: shl edi, cl
    rdi = t326;

    // 0x1425aa565: xor edi, r14d
    rdi = t327;

    // 0x1425aa571: mov ebx, edi
    rbx = t327;

    // 0x1425aa573: shr ebx, cl
    rbx = t328;

    // 0x1425aa57d: xor ebx, edi
    rbx = t329;

    // 0x1425aa57f: add edx, 0x149145
    rdx = t330;

    // 0x1425aa585: shl rdx, 0x2a
    rdx = t331;

    // 0x1425aa592: mov edi, ebx
    rdi = t329;

    // 0x1425aa594: shl edi, cl
    rdi = t332;

    // 0x1425aa596: or rdx, rsi
    rdx = t333;

    // 0x1425aa599: add r9, r11
    r9 = v10765;

    // 0x1425aa59c: xor edi, ebx
    rdi = t334;

    // 0x1425aa59e: mov eax, edi
    rax = t334;

    // 0x1425aa5a0: shr eax, 0x1e
    rax = t335;

    // 0x1425aa5a3: mov rcx, r8
    rcx = v10587;

    // 0x1425aa5ac: shl edi, cl
    rdi = t336;

    // 0x1425aa5ae: or edi, eax
    rdi = t337;

    // 0x1425aa5ba: imul rax, rdi
    rax = t338;

    // 0x1425aa5be: mov rsi, r9
    rsi = v10996;

    // 0x1425aa5c1: mov r9, qword ptr [rbp - 0x70]
    r9 = v3270;

    // 0x1425aa5c5: sub r9, rsi
    r9 = v11063;

    // 0x1425aa5d6: imul rcx, rdx
    rcx = t339;

    // 0x1425aa5da: sub rdx, rsi
    rdx = v10989;

    // 0x1425aa5dd: mov r10, qword ptr [rbp - 0x20]
    r10 = v6961;

    // 0x1425aa5e5: sub rcx, rsi
    rcx = v11083;

    // 0x1425aa5e8: sub rcx, rdx
    rcx = v11101;

    // 0x1425aa5eb: mov r11, qword ptr [rbp - 0x38]
    r11 = v7264;

    // 0x1425aa5f3: sub rax, rsi
    rax = v11057;

    // 0x1425aa5f6: sub rax, rdx
    rax = v11123;

    // 0x1425aa5f9: sub rax, rcx
    rax = v11131;

    // 0x1425aa5fc: mov r8, qword ptr [rbp - 0x28]
    r8 = v7386;

    // 0x1425aa604: sub r14, rsi
    r14 = v10879;

    // 0x1425aa607: mov rdi, rsi
    rdi = v11061;

    // 0x1425aa60a: sub r14, rdx
    r14 = v11153;

    // 0x1425aa60d: sub r14, rcx
    r14 = v11163;

    // 0x1425aa610: sub r14, rax
    r14 = v11171;

    // 0x1425aa617: mov rsi, r9
    rsi = v11073;

    // 0x1425aa61a: sub rsi, rdx
    rsi = v11191;

    // 0x1425aa61d: sub rsi, rcx
    rsi = v11193;

    // 0x1425aa620: sub rsi, rax
    rsi = v11201;

    // 0x1425aa623: sub rsi, r14
    rsi = v11209;

    // 0x1425aa626: mov r9, rsi
    r9 = v11217;

    // 0x1425aa63b: add rdx, rdi
    rdx = v11161;

    // 0x1425aa63e: add rdx, rcx
    rdx = v11119;

    // 0x1425aa641: add rdx, rax
    rdx = v11149;

    // 0x1425aa644: add rdx, r14
    rdx = v11187;

    // 0x1425aa647: add rdx, rsi
    rdx = v11237;

    // 0x1425aa652: pshufd xmm1, xmm0, 0xee
    zmm1 = t340;

    // 0x1425aa657: movq rcx, xmm0
    rcx = t341;

    // 0x1425aa65c: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3389;

    // 0x1425aa663: sub rdx, rcx
    rdx = t342;

    // 0x1425aa666: movq rsi, xmm1
    rsi = t343;

    // 0x1425aa66b: mov rax, qword ptr [rbp - 0x1f8]
    rax = v3376;

    // 0x1425aa672: sbb rax, rsi
    rax = t344;

    // 0x1425aa679: mov rdi, rax
    rdi = v11319;

    // 0x1425aa67c: mov rax, r15
    rax = v10676;

    // 0x1425aa682: add rdx, rdi
    rdx = v11323;

    // 0x1425aa685: add rax, rcx
    rax = v11295;

    // 0x1425aa688: adc rdx, rsi
    rdx = t345;

    // 0x1425aa69b: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6693;

    // 0x1425aa6a2: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7200;

    // 0x1425aa6bd: add rax, rcx
    rax = v11378;

    // 0x1425aa6d1: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7345;

    // 0x1425aa6d8: sub rdx, rax
    rdx = t346;

    // 0x1425aa6db: sub rdx, rcx
    rdx = v11428;

    // 0x1425aa6de: mov rsi, rdx
    rsi = v11436;

    // 0x1425aa6eb: add rdx, rsi
    rdx = t347;

    // 0x1425aa6f5: add rax, rcx
    rax = v11456;

    // 0x1425aa709: add rcx, rdx
    rcx = v11474;

    // 0x1425aa71e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6858;

    // 0x1425aa73e: add rcx, rdx
    rcx = v11519;

    // 0x1425aa745: sub rdx, rcx
    rdx = v11515;

    // 0x1425aa752: add rsi, rdx
    rsi = v11541;

    // 0x1425aa759: sub rdx, rsi
    rdx = v11533;

    // 0x1425aa766: add rdi, rdx
    rdi = v11563;

    // 0x1425aa774: sub rdx, rdi
    rdx = v11555;

    // 0x1425aa781: add r8, rdx
    r8 = v11593;

    // 0x1425aa788: sub rdx, r8
    rdx = v11585;

    // 0x1425aa795: add r9, rdx
    r9 = v11615;

    // 0x1425aa7a0: sub rdx, r9
    rdx = v11607;

    // 0x1425aa7ad: add r10, rdx
    r10 = v11637;

    // 0x1425aa7b8: add rax, qword ptr [rbp - 0xc0]
    rax = v3272;

    // 0x1425aa7bf: add rax, rcx
    rax = v11651;

    // 0x1425aa7c2: add rax, rsi
    rax = v11659;

    // 0x1425aa7c5: add rax, rdi
    rax = v11667;

    // 0x1425aa7c8: add rax, r8
    rax = v11675;

    // 0x1425aa7cb: add rax, r9
    rax = v11683;

    // 0x1425aa7ce: add rax, r10
    rax = v11691;

    // 0x1425aa7e9: pop rbp
    rbp = v2057;

    // 0x140425d92: mov rsp, r12
    rsp = v9730;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9745;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = t348;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9864;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10019;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = t349;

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
    r9 = v10198;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10283;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10355;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10505;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10566;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10630;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t350;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11273;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = t351;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146888: mov rdi, r9
    rdi = v11783;

    // 0x14014688b: mov ebx, edx
    rbx = 0x0;

    // 0x14014688d: mov rsi, rcx
    rsi = v11751;

    // 0x14014689a: imul r9, rdx
    r9 = t352;

    // 0x14014689e: mov r14, r9
    r14 = v11933;

    // 0x1401468a1: shr r14, 0x20
    r14 = t353;

    // 0x1401468a5: mov rcx, r9
    rcx = v11933;

    // 0x1401468a8: shr rcx, 0x3c
    rcx = t354;

    // 0x1401468ac: shr r14, cl
    r14 = t355;

    // 0x1401468c3: xor r14, r9
    r14 = t356;

    // 0x1401468c6: imul r14, rdx
    r14 = t357;

    // 0x1401468ca: xor r14, rdi
    r14 = t358;

    // 0x1401468d1: or rsi, r8
    rsi = t359;

    // 0x1401468e7: imul rdx, r14
    rdx = t360;

    // 0x1401468f5: xor rcx, rdi
    rcx = t361;

    // 0x1401468f8: xor rcx, rdx
    rcx = t362;

    // 0x140146975: imul r8, r14
    r8 = t363;

    // 0x140146983: xor rdx, r8
    rdx = t364;

    // 0x140146986: imul r9d, r14d, 0xffffddd3
    r9 = t365;

    // 0x14014698d: xor r9d, 0xec73
    r9 = t366;

    // 0x140146994: and rax, rsi
    rax = t367;

    // 0x140146997: shr rsi, 0x3a
    rsi = t368;

    // 0x14014699b: mov r8d, ecx
    r8 = t369;

    // 0x14014699e: and r8d, 3
    r8 = t370;

    // 0x1401469a2: shr rcx, 2
    rcx = t371;

    // 0x1401469a6: imul r10, r14
    r10 = t372;

    // 0x1401469b1: sub r11, r10
    r11 = t373;

    // 0x1401469be: call r11
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t374;
    *(uint8_t*)0x7fff001fee4e = t375;
    *(uint8_t*)0x7fff001fee4d = t376;
    *(uint8_t*)0x7fff001fee4c = t377;
    *(uint8_t*)0x7fff001fee4b = t378;
    *(uint8_t*)0x7fff001fee4a = t379;
    *(uint8_t*)0x7fff001fee49 = t380;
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
    *(uint8_t*)0x7fff001fee77 = t381;
    *(uint8_t*)0x7fff001fee76 = t382;
    *(uint8_t*)0x7fff001fee75 = t383;
    *(uint8_t*)0x7fff001fee74 = t384;
    *(uint8_t*)0x7fff001fee73 = t385;
    *(uint8_t*)0x7fff001fee72 = t386;
    *(uint8_t*)0x7fff001fee71 = t387;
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
    *(uint8_t*)0x7fff001fee97 = t388;
    *(uint8_t*)0x7fff001fee96 = t389;
    *(uint8_t*)0x7fff001fee95 = t390;
    *(uint8_t*)0x7fff001fee94 = t391;
    *(uint8_t*)0x7fff001fee93 = t392;
    *(uint8_t*)0x7fff001fee92 = t393;
    *(uint8_t*)0x7fff001fee91 = t394;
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
    *(uint8_t*)0x7fff001feecf = t395;
    *(uint8_t*)0x7fff001feece = t396;
    *(uint8_t*)0x7fff001feecd = t397;
    *(uint8_t*)0x7fff001feecc = t398;
    *(uint8_t*)0x7fff001feecb = t399;
    *(uint8_t*)0x7fff001feeca = t400;
    *(uint8_t*)0x7fff001feec9 = t401;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t402;
    *(uint8_t*)0x7fff001fee26 = t403;
    *(uint8_t*)0x7fff001fee25 = t404;
    *(uint8_t*)0x7fff001fee24 = t405;
    *(uint8_t*)0x7fff001fee23 = t406;
    *(uint8_t*)0x7fff001fee22 = t407;
    *(uint8_t*)0x7fff001fee21 = t408;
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
    *(uint8_t*)0x7fff001fef2f = t409;
    *(uint8_t*)0x7fff001fef2e = t410;
    *(uint8_t*)0x7fff001fef2d = t411;
    *(uint8_t*)0x7fff001fef2c = t412;
    *(uint8_t*)0x7fff001fef2b = t413;
    *(uint8_t*)0x7fff001fef2a = t414;
    *(uint8_t*)0x7fff001fef29 = t415;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t416;
    *(uint8_t*)0x7fff001fef3e = t417;
    *(uint8_t*)0x7fff001fef3d = t418;
    *(uint8_t*)0x7fff001fef3c = t419;
    *(uint8_t*)0x7fff001fef3b = t420;
    *(uint8_t*)0x7fff001fef3a = t421;
    *(uint8_t*)0x7fff001fef39 = t422;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t423;
    *(uint8_t*)0x7fff001fef46 = t424;
    *(uint8_t*)0x7fff001fef45 = t425;
    *(uint8_t*)0x7fff001fef44 = t426;
    *(uint8_t*)0x7fff001fef43 = t427;
    *(uint8_t*)0x7fff001fef42 = t428;
    *(uint8_t*)0x7fff001fef41 = t429;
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
    *(uint8_t*)0x7fff001fef67 = t430;
    *(uint8_t*)0x7fff001fef66 = t431;
    *(uint8_t*)0x7fff001fef65 = t432;
    *(uint8_t*)0x7fff001fef64 = t433;
    *(uint8_t*)0x7fff001fef63 = t434;
    *(uint8_t*)0x7fff001fef62 = t435;
    *(uint8_t*)0x7fff001fef61 = t436;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t437;
    *(uint8_t*)0x7fff001fef96 = t438;
    *(uint8_t*)0x7fff001fef95 = t439;
    *(uint8_t*)0x7fff001fef94 = t440;
    *(uint8_t*)0x7fff001fef93 = t441;
    *(uint8_t*)0x7fff001fef92 = t442;
    *(uint8_t*)0x7fff001fef91 = t443;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t444;
    *(uint8_t*)0x7fff001fef9e = t445;
    *(uint8_t*)0x7fff001fef9d = t446;
    *(uint8_t*)0x7fff001fef9c = t447;
    *(uint8_t*)0x7fff001fef9b = t448;
    *(uint8_t*)0x7fff001fef9a = t449;
    *(uint8_t*)0x7fff001fef99 = t450;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t451;
    *(uint8_t*)0x7fff001fefb6 = t452;
    *(uint8_t*)0x7fff001fefb5 = t453;
    *(uint8_t*)0x7fff001fefb4 = t454;
    *(uint8_t*)0x7fff001fefb3 = t455;
    *(uint8_t*)0x7fff001fefb2 = t456;
    *(uint8_t*)0x7fff001fefb1 = t457;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14039a61e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ec5e5b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ec5e6c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425a8c61: push rbp
    *(uint8_t*)0x7fff001fee37 = t430;
    *(uint8_t*)0x7fff001fee36 = t431;
    *(uint8_t*)0x7fff001fee35 = t432;
    *(uint8_t*)0x7fff001fee34 = t433;
    *(uint8_t*)0x7fff001fee33 = t434;
    *(uint8_t*)0x7fff001fee32 = t435;
    *(uint8_t*)0x7fff001fee31 = t436;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425a8c71: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t458;
    *(uint8_t*)0x7fff001fee06 = t459;
    *(uint8_t*)0x7fff001fee05 = t460;
    *(uint8_t*)0x7fff001fee04 = t461;
    *(uint8_t*)0x7fff001fee03 = t462;
    *(uint8_t*)0x7fff001fee02 = t463;
    *(uint8_t*)0x7fff001fee01 = t464;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1425a8c8f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xffac87d85b903606;

    // 0x1425a8c9e: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t465;
    *(uint8_t*)0x7fff001fec4e = t466;
    *(uint8_t*)0x7fff001fec4d = t467;
    *(uint8_t*)0x7fff001fec4c = t468;
    *(uint8_t*)0x7fff001fec4b = t469;
    *(uint8_t*)0x7fff001fec4a = t470;
    *(uint8_t*)0x7fff001fec49 = t471;
    *(uint64_t*)0x7fff001fec48 = v2828;

    // 0x1425a8cca: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t472;
    *(uint8_t*)0x7fff001fee0e = t473;
    *(uint8_t*)0x7fff001fee0d = t474;
    *(uint8_t*)0x7fff001fee0c = t475;
    *(uint8_t*)0x7fff001fee0b = t476;
    *(uint8_t*)0x7fff001fee0a = t477;
    *(uint8_t*)0x7fff001fee09 = t478;
    *(uint64_t*)0x7fff001fee08 = v2845;

    // 0x1425a8ce6: xor eax, edx
    *(bytes<0>*)<sym> = t479;

    // 0x1425a8ce8: imul esi, eax
    *(bytes<0>*)<sym> = t480;

    // 0x1425a8d10: xor edi, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x1425a8d21: imul eax, edi
    *(bytes<0>*)<sym> = t482;

    // 0x1425a8d24: xor eax, esi
    *(bytes<0>*)<sym> = t483;

    // 0x1425a8d2e: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t484;
    *(uint8_t*)0x7fff001fed6e = t485;
    *(uint8_t*)0x7fff001fed6d = t486;
    *(uint8_t*)0x7fff001fed6c = t487;
    *(uint8_t*)0x7fff001fed6b = t488;
    *(uint8_t*)0x7fff001fed6a = t489;
    *(uint8_t*)0x7fff001fed69 = t490;
    *(uint64_t*)0x7fff001fed68 = v2965;

    // 0x1425a8d35: mov esi, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x1425a8d38: shl esi, cl
    *(bytes<0>*)<sym> = t492;

    // 0x1425a8d3e: xor esi, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x1425a8d43: mov ecx, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1425a8d45: shr edi, cl
    *(bytes<0>*)<sym> = t495;

    // 0x1425a8d4a: xor edi, esi
    *(bytes<0>*)<sym> = t496;

    // 0x1425a8d4c: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = t497;
    *(uint8_t*)0x7fff001fec76 = t498;
    *(uint8_t*)0x7fff001fec75 = t499;
    *(uint8_t*)0x7fff001fec74 = t500;
    *(uint8_t*)0x7fff001fec73 = t501;
    *(uint8_t*)0x7fff001fec72 = t502;
    *(uint8_t*)0x7fff001fec71 = t503;
    *(uint64_t*)0x7fff001fec70 = v3066;

    // 0x1425a8d93: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t504;
    *(uint8_t*)0x7fff001fec66 = t505;
    *(uint8_t*)0x7fff001fec65 = t506;
    *(uint8_t*)0x7fff001fec64 = t507;
    *(uint8_t*)0x7fff001fec63 = t508;
    *(uint8_t*)0x7fff001fec62 = t509;
    *(uint8_t*)0x7fff001fec61 = t510;
    *(uint64_t*)0x7fff001fec60 = v3139;

    // 0x1425a8da8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x75;
    *(uint8_t*)0x7fff001fed56 = 0x1b;
    *(uint8_t*)0x7fff001fed55 = 0x2a;
    *(uint8_t*)0x7fff001fed54 = 0x6d;
    *(uint8_t*)0x7fff001fed53 = 0x69;
    *(uint8_t*)0x7fff001fed52 = 0x7a;
    *(uint8_t*)0x7fff001fed51 = 0xe3;
    *(uint64_t*)0x7fff001fed50 = v3166;

    // 0x1425a8db4: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3179;

    // 0x1425a8dc0: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3192;

    // 0x1425a8dcc: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t511;
    *(uint8_t*)0x7fff001fedae = t512;
    *(uint8_t*)0x7fff001fedad = t513;
    *(uint8_t*)0x7fff001fedac = t514;
    *(uint8_t*)0x7fff001fedab = t515;
    *(uint8_t*)0x7fff001fedaa = t516;
    *(uint8_t*)0x7fff001feda9 = t517;
    *(uint64_t*)0x7fff001feda8 = v3205;

    // 0x1425a8dd8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t518;
    *(uint8_t*)0x7fff001fedee = t519;
    *(uint8_t*)0x7fff001feded = t520;
    *(uint8_t*)0x7fff001fedec = t521;
    *(uint8_t*)0x7fff001fedeb = t522;
    *(uint8_t*)0x7fff001fedea = t523;
    *(uint8_t*)0x7fff001fede9 = t524;
    *(uint64_t*)0x7fff001fede8 = v3218;

    // 0x1425a8de1: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3231;

    // 0x1425a8ded: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3244;

    // 0x1425a8dfc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t525;
    *(uint8_t*)0x7fff001fedbe = t526;
    *(uint8_t*)0x7fff001fedbd = t527;
    *(uint8_t*)0x7fff001fedbc = t528;
    *(uint8_t*)0x7fff001fedbb = t529;
    *(uint8_t*)0x7fff001fedba = t530;
    *(uint8_t*)0x7fff001fedb9 = t531;
    *(uint64_t*)0x7fff001fedb8 = v3257;

    // 0x1425a8e10: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3272;

    // 0x1425a8e1f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t532;
    *(uint8_t*)0x7fff001fed5e = t533;
    *(uint8_t*)0x7fff001fed5d = t534;
    *(uint8_t*)0x7fff001fed5c = t535;
    *(uint8_t*)0x7fff001fed5b = t536;
    *(uint8_t*)0x7fff001fed5a = t537;
    *(uint8_t*)0x7fff001fed59 = t538;
    *(uint64_t*)0x7fff001fed58 = v3285;

    // 0x1425a8e2e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3298;

    // 0x1425a8e3a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t539;
    *(uint8_t*)0x7fff001fec86 = t540;
    *(uint8_t*)0x7fff001fec85 = t541;
    *(uint8_t*)0x7fff001fec84 = t542;
    *(uint8_t*)0x7fff001fec83 = t543;
    *(uint8_t*)0x7fff001fec82 = t544;
    *(uint8_t*)0x7fff001fec81 = t545;
    *(uint64_t*)0x7fff001fec80 = v3311;

    // 0x1425a8e49: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t546;
    *(uint8_t*)0x7fff001fec7e = t547;
    *(uint8_t*)0x7fff001fec7d = t548;
    *(uint8_t*)0x7fff001fec7c = t549;
    *(uint8_t*)0x7fff001fec7b = t550;
    *(uint8_t*)0x7fff001fec7a = t551;
    *(uint8_t*)0x7fff001fec79 = t552;
    *(uint64_t*)0x7fff001fec78 = v3324;

    // 0x1425a8e58: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t553;
    *(uint8_t*)0x7fff001fec6e = t554;
    *(uint8_t*)0x7fff001fec6d = t555;
    *(uint8_t*)0x7fff001fec6c = t556;
    *(uint8_t*)0x7fff001fec6b = t557;
    *(uint8_t*)0x7fff001fec6a = t558;
    *(uint8_t*)0x7fff001fec69 = t559;
    *(uint64_t*)0x7fff001fec68 = v3337;

    // 0x1425a8e67: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3350;

    // 0x1425a8e76: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3363;

    // 0x1425a8e85: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3376;

    // 0x1425a8e94: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3389;

    // 0x1425a8e9b: movdqu xmm1, xmmword ptr [rcx + r10]
    *(bytes<0>*)<sym> = t560;

    // 0x1425a8eab: movdqu xmm0, xmmword ptr [rax + rsi]
    *(bytes<0>*)<sym> = t561;

    // 0x1425a8ee4: movdqu xmm3, xmmword ptr [rsi + rax]
    *(bytes<0>*)<sym> = t562;

    // 0x1425a8f1d: movdqu xmm2, xmmword ptr [rsi + rax]
    *(bytes<0>*)<sym> = t563;

    // 0x1425a8f62: movdqu xmmword ptr [rsi + rax], xmm2
    *(uint8_t*)0x7fff001ff0cf = v1151;
    *(uint8_t*)0x7fff001ff0ce = v1149;
    *(uint8_t*)0x7fff001ff0cd = v1147;
    *(uint8_t*)0x7fff001ff0cc = v1145;
    *(uint8_t*)0x7fff001ff0cb = v1143;
    *(uint8_t*)0x7fff001ff0ca = v1141;
    *(uint8_t*)0x7fff001ff0c9 = v1139;
    *(uint8_t*)0x7fff001ff0c8 = v1137;
    *(uint8_t*)0x7fff001ff0c7 = v1135;
    *(uint8_t*)0x7fff001ff0c6 = v1133;
    *(uint8_t*)0x7fff001ff0c5 = v1131;
    *(uint8_t*)0x7fff001ff0c4 = v1129;
    *(uint8_t*)0x7fff001ff0c3 = v1127;
    *(uint8_t*)0x7fff001ff0c2 = v1125;
    *(uint8_t*)0x7fff001ff0c1 = v1123;
    *(uint128_t*)0x7fff001ff0c0 = v3515;

    // 0x1425a8f9b: movdqu xmmword ptr [rsi + rax], xmm3
    *(uint8_t*)0x7fff001ff0bf = v1119;
    *(uint8_t*)0x7fff001ff0be = v1117;
    *(uint8_t*)0x7fff001ff0bd = v1115;
    *(uint8_t*)0x7fff001ff0bc = v1113;
    *(uint8_t*)0x7fff001ff0bb = v1111;
    *(uint8_t*)0x7fff001ff0ba = v1109;
    *(uint8_t*)0x7fff001ff0b9 = v1107;
    *(uint8_t*)0x7fff001ff0b8 = v1105;
    *(uint8_t*)0x7fff001ff0b7 = v1103;
    *(uint8_t*)0x7fff001ff0b6 = v1101;
    *(uint8_t*)0x7fff001ff0b5 = v1099;
    *(uint8_t*)0x7fff001ff0b4 = v1097;
    *(uint8_t*)0x7fff001ff0b3 = v1095;
    *(uint8_t*)0x7fff001ff0b2 = v1093;
    *(uint8_t*)0x7fff001ff0b1 = v1091;
    *(uint128_t*)0x7fff001ff0b0 = v3461;

    // 0x1425a8fd4: movdqu xmmword ptr [rsi + rax], xmm0
    *(uint8_t*)0x7fff001ff0af = v1087;
    *(uint8_t*)0x7fff001ff0ae = v1085;
    *(uint8_t*)0x7fff001ff0ad = v1083;
    *(uint8_t*)0x7fff001ff0ac = v1081;
    *(uint8_t*)0x7fff001ff0ab = v1079;
    *(uint8_t*)0x7fff001ff0aa = v1077;
    *(uint8_t*)0x7fff001ff0a9 = v1075;
    *(uint8_t*)0x7fff001ff0a8 = v1073;
    *(uint8_t*)0x7fff001ff0a7 = v1071;
    *(uint8_t*)0x7fff001ff0a6 = v1069;
    *(uint8_t*)0x7fff001ff0a5 = v1067;
    *(uint8_t*)0x7fff001ff0a4 = v1065;
    *(uint8_t*)0x7fff001ff0a3 = v1063;
    *(uint8_t*)0x7fff001ff0a2 = v1061;
    *(uint8_t*)0x7fff001ff0a1 = v1059;
    *(uint128_t*)0x7fff001ff0a0 = v3407;

    // 0x1425a8fe9: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3541;

    // 0x1425a8ff3: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x9a;
    *(uint8_t*)0x7fff001feca6 = 0xbf;
    *(uint8_t*)0x7fff001feca5 = 0x47;
    *(uint8_t*)0x7fff001feca4 = 0xcc;
    *(uint8_t*)0x7fff001feca3 = 0x68;
    *(uint8_t*)0x7fff001feca2 = 0xc0;
    *(uint8_t*)0x7fff001feca1 = 0x51;
    *(uint64_t*)0x7fff001feca0 = v3744;

    // 0x1425a901b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3270;

    // 0x1425a9022: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xf0;
    *(uint64_t*)0x7fff001fec90 = v3822;

    // 0x1425a9029: movdqu xmmword ptr [rax + rsi], xmm1
    *(uint8_t*)0x7fff001ff09f = v1055;
    *(uint8_t*)0x7fff001ff09e = v1053;
    *(uint8_t*)0x7fff001ff09d = v1051;
    *(uint8_t*)0x7fff001ff09c = v1049;
    *(uint8_t*)0x7fff001ff09b = v1047;
    *(uint8_t*)0x7fff001ff09a = v1045;
    *(uint8_t*)0x7fff001ff099 = v1043;
    *(uint8_t*)0x7fff001ff098 = v1041;
    *(uint8_t*)0x7fff001ff097 = v1039;
    *(uint8_t*)0x7fff001ff096 = v1037;
    *(uint8_t*)0x7fff001ff095 = v1035;
    *(uint8_t*)0x7fff001ff094 = v1033;
    *(uint8_t*)0x7fff001ff093 = v1031;
    *(uint8_t*)0x7fff001ff092 = v1029;
    *(uint8_t*)0x7fff001ff091 = v1027;
    *(uint128_t*)0x7fff001ff090 = v3402;

    // 0x1425a903a: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1425a9041: mov word ptr [rcx + r10], ax
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint8_t*)0x600000000400 = 0x0;
    *(uint16_t*)0x600000000400 = 0x0;

    // 0x1425a909c: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x6;
    *(uint8_t*)0x7fff001feda2 = 0xb7;
    *(uint8_t*)0x7fff001feda1 = 0xff;
    *(uint8_t*)0x7fff001feda0 = 0xfe;
    *(uint32_t*)0x7fff001feda0 = 0x6b7fffe;

    // 0x1425a90ac: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3160;

    // 0x1425a90bd: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe945dfb882991445;

    // 0x1425a90c4: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4031;

    // 0x1425a90d8: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe945dfb882991446;

    // 0x1425a90df: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4061;

    // 0x1425a9114: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb5f21473f5ce3f30;

    // 0x1425a9117: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x18;
    *(uint8_t*)0x7fff001fedf6 = 0x14;
    *(uint8_t*)0x7fff001fedf5 = 0xae;
    *(uint8_t*)0x7fff001fedf4 = 0x2f;
    *(uint8_t*)0x7fff001fedf3 = 0xf9;
    *(uint8_t*)0x7fff001fedf2 = 0x47;
    *(uint8_t*)0x7fff001fedf1 = 0xac;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1425a911f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4141;

    // 0x1425a912d: mov word ptr [rax + rcx], r10w
    *(uint8_t*)0x60000000043f = 0xff;
    *(uint8_t*)0x60000000043e = 0xfe;
    *(uint16_t*)0x60000000043e = 0xfffe;

    // 0x1425a9177: cmp rcx, rax
    *(bytes<0>*)<sym> = v4230;

    // 0x1425a91a1: mov r10d, edi
    *(bytes<0>*)<sym> = t564;

    // 0x1425a91a4: and r10d, 0x7ffffffc
    *(bytes<0>*)<sym> = t565;

    // 0x1425a91ae: lea r9d, [rdx + rdi]
    *(bytes<0>*)<sym> = t564;

    // 0x1425a91b7: and r9d, esi
    *(bytes<0>*)<sym> = t566;

    // 0x1425a91ba: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x1425a91c4: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4215;

    // 0x1425a91d6: mov edx, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x1425a91d9: and edx, esi
    *(bytes<0>*)<sym> = t568;

    // 0x1425a91de: cmp r10d, r9d
    *(bytes<0>*)<sym> = t569;

    // 0x1425a91e5: add r12d, r11d
    *(bytes<0>*)<sym> = t570;

    // 0x1425a91e8: lea r10d, [r12 + r8]
    *(bytes<0>*)<sym> = t571;

    // 0x1425a91f6: and ecx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x1425a9206: cmp edx, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x1425a920b: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = t574;

    // 0x1425a921e: movzx eax, r11b
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x1425a92a6: lea r12d, [r14 + rdi]
    *(bytes<0>*)<sym> = t564;

    // 0x1425a92aa: and r12d, esi
    *(bytes<0>*)<sym> = t577;

    // 0x1425a92ba: cmp eax, r12d
    *(bytes<0>*)<sym> = t578;

    // 0x1425a92c1: add r8d, edi
    *(bytes<0>*)<sym> = t579;

    // 0x1425a92c7: and esi, ecx
    *(bytes<0>*)<sym> = t580;

    // 0x1425a92d7: cmp edx, esi
    *(bytes<0>*)<sym> = t581;

    // 0x1425a92dc: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t582;

    // 0x1425a92f2: movzx eax, dil
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x1425a92fd: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t585;
    *(uint8_t*)0x7fff001fed06 = t586;
    *(uint8_t*)0x7fff001fed05 = t587;
    *(uint8_t*)0x7fff001fed04 = t588;
    *(uint8_t*)0x7fff001fed03 = t589;
    *(uint8_t*)0x7fff001fed02 = t590;
    *(uint8_t*)0x7fff001fed01 = t591;
    *(uint64_t*)0x7fff001fed00 = v4807;

    // 0x1425a9312: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t592;
    *(uint8_t*)0x7fff001fed0e = t593;
    *(uint8_t*)0x7fff001fed0d = t594;
    *(uint8_t*)0x7fff001fed0c = t595;
    *(uint8_t*)0x7fff001fed0b = t596;
    *(uint8_t*)0x7fff001fed0a = t597;
    *(uint8_t*)0x7fff001fed09 = t598;
    *(uint64_t*)0x7fff001fed08 = v4835;

    // 0x1425a9327: lea r14d, [r15 + rax]
    *(bytes<0>*)<sym> = t599;

    // 0x1425a9342: and eax, r9d
    *(bytes<0>*)<sym> = t600;

    // 0x1425a9345: and r14d, r9d
    *(bytes<0>*)<sym> = t600;

    // 0x1425a934b: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4573;

    // 0x1425a935c: mov r15d, edi
    *(bytes<0>*)<sym> = t601;

    // 0x1425a9362: shr r15d, 0xf
    *(bytes<0>*)<sym> = t602;

    // 0x1425a9372: cmp dx, ax
    *(bytes<0>*)<sym> = t603;

    // 0x1425a937c: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425a9384: add r13d, edi
    *(bytes<0>*)<sym> = t604;

    // 0x1425a938a: and edx, r9d
    *(bytes<0>*)<sym> = t605;

    // 0x1425a9393: and r9d, r13d
    *(bytes<0>*)<sym> = t606;

    // 0x1425a9396: shl r13d, 0xf
    *(bytes<0>*)<sym> = t607;

    // 0x1425a939a: or r13d, r14d
    *(bytes<0>*)<sym> = t608;

    // 0x1425a939d: mov dword ptr [rbp - 0x58], r13d
    *(uint8_t*)0x7fff001feddb = t609;
    *(uint8_t*)0x7fff001fedda = t610;
    *(uint8_t*)0x7fff001fedd9 = t611;
    *(uint32_t*)0x7fff001fedd8 = v5057;

    // 0x1425a93a8: mov r14d, r8d
    *(bytes<0>*)<sym> = t612;

    // 0x1425a93ab: shr r14d, 0x1e
    *(bytes<0>*)<sym> = t613;

    // 0x1425a93b2: cmp r12w, dx
    *(bytes<0>*)<sym> = t614;

    // 0x1425a93b9: add r15d, edi
    *(bytes<0>*)<sym> = t604;

    // 0x1425a93bc: test r15d, 0x7fff
    *(bytes<0>*)<sym> = t615;

    // 0x1425a93cd: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425a93da: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425a93f6: movzx eax, r14b
    *(bytes<0>*)<sym> = t616;
    *(bytes<0>*)<sym> = t617;

    // 0x1425a93fa: shl eax, 0x1e
    *(bytes<0>*)<sym> = t618;

    // 0x1425a9400: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t619;

    // 0x1425a9406: or ecx, eax
    *(bytes<0>*)<sym> = t620;

    // 0x1425a9408: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t621;
    *(uint8_t*)0x7fff001fedda = t622;
    *(uint8_t*)0x7fff001fedd9 = t623;
    *(uint32_t*)0x7fff001fedd8 = v5244;

    // 0x1425a941b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5265;

    // 0x1425a94dd: cmp rsi, rax
    *(bytes<0>*)<sym> = t624;

    // 0x1425a94e3: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5488;

    // 0x1425a94ee: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t625;
    *(uint8_t*)0x7fff001fee2c = t625;

    // 0x1425a9530: cmp rsi, rdx
    *(bytes<0>*)<sym> = t626;

    // 0x1425a9536: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5584;

    // 0x1425a9540: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t627;
    *(uint8_t*)0x7fff001fee2b = t627;

    // 0x1425a956c: mov eax, ebx
    *(bytes<0>*)<sym> = t628;

    // 0x1425a9582: cmp rsi, rcx
    *(bytes<0>*)<sym> = t629;

    // 0x1425a9588: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5693;

    // 0x1425a9592: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t630;
    *(uint32_t*)0x7fff001feda4 = t631;

    // 0x1425a95ae: movzx eax, al
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x1425a95b1: and eax, ebx
    *(bytes<0>*)<sym> = t634;

    // 0x1425a95ba: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t635;
    *(uint8_t*)0x7fff001fedd6 = t636;
    *(uint8_t*)0x7fff001fedd5 = t637;
    *(uint8_t*)0x7fff001fedd4 = t638;
    *(uint8_t*)0x7fff001fedd3 = t639;
    *(uint8_t*)0x7fff001fedd2 = t640;
    *(uint8_t*)0x7fff001fedd1 = t641;
    *(uint64_t*)0x7fff001fedd0 = v5748;

    // 0x1425a95e0: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x48;
    *(uint8_t*)0x7fff001fed16 = 0xbc;
    *(uint8_t*)0x7fff001fed15 = 0x98;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xda;
    *(uint8_t*)0x7fff001fed12 = 0x48;
    *(uint8_t*)0x7fff001fed11 = 0x98;
    *(uint64_t*)0x7fff001fed10 = v5830;

    // 0x1425a95eb: mov edx, edi
    *(bytes<0>*)<sym> = t642;

    // 0x1425a95ed: and edx, 0xc1191b38
    *(bytes<0>*)<sym> = t643;

    // 0x1425a9628: and esi, 0x39b58ba
    *(bytes<0>*)<sym> = t644;

    // 0x1425a9630: cmp rcx, rax
    *(bytes<0>*)<sym> = t645;

    // 0x1425a9636: or ebx, esi
    *(bytes<0>*)<sym> = t646;

    // 0x1425a9638: cmp rax, rdx
    *(bytes<0>*)<sym> = t647;

    // 0x1425a963b: adc r9d, 0
    *(bytes<0>*)<sym> = t648;

    // 0x1425a963f: sub r9d, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x1425a9642: add r9d, 0x21cdac5d
    *(bytes<0>*)<sym> = t650;

    // 0x1425a96f9: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x4f;
    *(uint8_t*)0x7fff001fed26 = 0xc4;
    *(uint8_t*)0x7fff001fed25 = 0x62;
    *(uint8_t*)0x7fff001fed24 = 0xe2;
    *(uint8_t*)0x7fff001fed23 = 0xa;
    *(uint8_t*)0x7fff001fed22 = 0x19;
    *(uint8_t*)0x7fff001fed21 = 0x9c;
    *(uint64_t*)0x7fff001fed20 = v6189;

    // 0x1425a9746: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t651;
    *(uint8_t*)0x7fff001fecfe = t652;
    *(uint8_t*)0x7fff001fecfd = t653;
    *(uint8_t*)0x7fff001fecfc = t654;
    *(uint8_t*)0x7fff001fecfb = t655;
    *(uint8_t*)0x7fff001fecfa = t656;
    *(uint8_t*)0x7fff001fecf9 = t657;
    *(uint64_t*)0x7fff001fecf8 = v6254;

    // 0x1425a97b2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0x68;
    *(uint64_t*)0x7fff001fed28 = v6380;

    // 0x1425a98ab: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t658;
    *(uint8_t*)0x7fff001fed1e = t659;
    *(uint8_t*)0x7fff001fed1d = t660;
    *(uint8_t*)0x7fff001fed1c = t661;
    *(uint8_t*)0x7fff001fed1b = t662;
    *(uint8_t*)0x7fff001fed1a = t663;
    *(uint8_t*)0x7fff001fed19 = t664;
    *(uint64_t*)0x7fff001fed18 = v6015;

    // 0x1425a98bc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t665;
    *(uint8_t*)0x7fff001fed36 = t666;
    *(uint8_t*)0x7fff001fed35 = t667;
    *(uint8_t*)0x7fff001fed34 = t668;
    *(uint8_t*)0x7fff001fed33 = t669;
    *(uint8_t*)0x7fff001fed32 = t670;
    *(uint8_t*)0x7fff001fed31 = t671;
    *(uint64_t*)0x7fff001fed30 = v6674;

    // 0x1425a98c6: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xff;
    *(uint8_t*)0x7fff001fece6 = 0x5c;
    *(uint8_t*)0x7fff001fece5 = 0x3a;
    *(uint8_t*)0x7fff001fece4 = 0xe0;
    *(uint8_t*)0x7fff001fece3 = 0x43;
    *(uint8_t*)0x7fff001fece2 = 0xf0;
    *(uint8_t*)0x7fff001fece1 = 0x3f;
    *(uint64_t*)0x7fff001fece0 = v6693;

    // 0x1425a991e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x941f12355ac19037;

    // 0x1425a9956: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6858;

    // 0x1425a99a7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6961;

    // 0x1425a99bc: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa7dc035b73a8e29e;

    // 0x1425a99c3: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1425a9a00: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9f7cd2c2331c2f6e;

    // 0x1425a9a07: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1425a9a44: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xaad457fdb7ecfaf9;

    // 0x1425a9a4a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1425a9a7c: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0xe5;
    *(uint8_t*)0x7fff001fecee = 0x28;
    *(uint8_t*)0x7fff001feced = 0xdd;
    *(uint8_t*)0x7fff001fecec = 0x66;
    *(uint8_t*)0x7fff001feceb = 0x5a;
    *(uint8_t*)0x7fff001fecea = 0xa2;
    *(uint8_t*)0x7fff001fece9 = 0xec;
    *(uint64_t*)0x7fff001fece8 = v7200;

    // 0x1425a9aa7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7264;

    // 0x1425a9ae2: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t672;
    *(uint8_t*)0x7fff001fecf6 = t673;
    *(uint8_t*)0x7fff001fecf5 = t674;
    *(uint8_t*)0x7fff001fecf4 = t675;
    *(uint8_t*)0x7fff001fecf3 = t676;
    *(uint8_t*)0x7fff001fecf2 = t677;
    *(uint8_t*)0x7fff001fecf1 = t678;
    *(uint64_t*)0x7fff001fecf0 = v7345;

    // 0x1425a9b07: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7386;

    // 0x1425a9c10: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7692;

    // 0x1425a9c3c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7747;

    // 0x1425a9caa: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7896;

    // 0x1425a9cc7: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x25;
    *(uint8_t*)0x7fff001fed46 = 0x24;
    *(uint8_t*)0x7fff001fed45 = 0x49;
    *(uint8_t*)0x7fff001fed44 = 0xe3;
    *(uint8_t*)0x7fff001fed43 = 0x5e;
    *(uint8_t*)0x7fff001fed42 = 0xe9;
    *(uint8_t*)0x7fff001fed41 = 0x14;
    *(uint64_t*)0x7fff001fed40 = v7937;

    // 0x1425a9ce2: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf2;
    *(uint64_t*)0x7fff001fed98 = v7967;

    // 0x1425a9cfc: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x92;
    *(uint8_t*)0x7fff001fedee = 0xad;
    *(uint8_t*)0x7fff001feded = 0xb4;
    *(uint8_t*)0x7fff001fedec = 0x8c;
    *(uint8_t*)0x7fff001fedeb = 0x9e;
    *(uint8_t*)0x7fff001fedea = 0x5;
    *(uint8_t*)0x7fff001fede9 = 0x47;
    *(uint64_t*)0x7fff001fede8 = v8003;

    // 0x1425a9d1c: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x33;
    *(uint8_t*)0x7fff001fed3e = 0xb8;
    *(uint8_t*)0x7fff001fed3d = 0xe4;
    *(uint8_t*)0x7fff001fed3c = 0x9b;
    *(uint8_t*)0x7fff001fed3b = 0x92;
    *(uint8_t*)0x7fff001fed3a = 0x4d;
    *(uint8_t*)0x7fff001fed39 = 0xb1;
    *(uint64_t*)0x7fff001fed38 = v8040;

    // 0x1425a9dad: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8223;

    // 0x1425a9dbb: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8238;

    // 0x1425a9dc9: mov edx, r9d
    *(bytes<0>*)<sym> = t679;

    // 0x1425a9dcc: and edx, r8d
    *(bytes<0>*)<sym> = t680;

    // 0x1425a9dcf: mov eax, r9d
    *(bytes<0>*)<sym> = t679;

    // 0x1425a9dd2: and eax, 0x7f812a4
    *(bytes<0>*)<sym> = t681;

    // 0x1425a9dd7: add eax, eax
    *(bytes<0>*)<sym> = t682;

    // 0x1425a9dd9: lea r11d, [r9 + 0xff812a4]
    *(bytes<0>*)<sym> = t683;

    // 0x1425a9de0: and r11d, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x1425a9de3: neg eax
    *(bytes<0>*)<sym> = t685;

    // 0x1425a9de5: add eax, r9d
    *(bytes<0>*)<sym> = t686;

    // 0x1425a9de8: add eax, 0xff812a4
    *(bytes<0>*)<sym> = t687;

    // 0x1425a9ded: and eax, r8d
    *(bytes<0>*)<sym> = t688;

    // 0x1425a9df7: mov ecx, esi
    *(bytes<0>*)<sym> = t689;

    // 0x1425a9df9: and ecx, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x1425a9e00: and r9d, 0x1291aaf
    *(bytes<0>*)<sym> = t691;

    // 0x1425a9e09: cmp eax, r11d
    *(bytes<0>*)<sym> = t692;

    // 0x1425a9e21: mov dword ptr [r8 + r12], r10d
    *(uint8_t*)0x7fff001fec23 = t621;
    *(uint8_t*)0x7fff001fec22 = t622;
    *(uint8_t*)0x7fff001fec21 = t623;
    *(uint8_t*)0x7fff001fec20 = t693;
    *(uint32_t*)0x7fff001fec20 = v5244;

    // 0x1425a9e25: cmp r11d, edx
    *(bytes<0>*)<sym> = t694;

    // 0x1425a9e28: adc esi, 0x8948d57
    *(bytes<0>*)<sym> = t695;

    // 0x1425a9e30: sub edx, r9d
    *(bytes<0>*)<sym> = t696;

    // 0x1425a9e33: sub edx, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x1425a9e45: and r11d, r8d
    *(bytes<0>*)<sym> = t698;

    // 0x1425a9e57: and esi, r8d
    *(bytes<0>*)<sym> = t699;

    // 0x1425a9e5a: cmp r11d, esi
    *(bytes<0>*)<sym> = t700;

    // 0x1425a9e61: add r9d, ebx
    *(bytes<0>*)<sym> = t701;

    // 0x1425a9e71: cmp esi, ecx
    *(bytes<0>*)<sym> = t702;

    // 0x1425a9e7a: movzx edx, bl
    *(bytes<0>*)<sym> = t703;
    *(bytes<0>*)<sym> = t704;

    // 0x1425a9ebb: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8666;

    // 0x1425a9ebf: pshufd xmm4, xmm3, 0xee
    *(bytes<0>*)<sym> = t705;

    // 0x1425a9ee2: mov eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t631;

    // 0x1425a9eee: movzx r8d, al
    *(bytes<0>*)<sym> = t706;
    *(bytes<0>*)<sym> = t707;

    // 0x1425a9f28: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8815;

    // 0x1425a9f3c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = v1103;
    *(uint8_t*)0x7fff001fee26 = v1101;
    *(uint8_t*)0x7fff001fee25 = v1099;
    *(uint8_t*)0x7fff001fee24 = v1097;
    *(uint8_t*)0x7fff001fee23 = v1095;
    *(uint8_t*)0x7fff001fee22 = v1093;
    *(uint8_t*)0x7fff001fee21 = v1091;
    *(uint64_t*)0x7fff001fee20 = v8852;

    // 0x1425a9f43: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t708;
    *(uint8_t*)0x7fff001fede6 = t709;
    *(uint8_t*)0x7fff001fede5 = t710;
    *(uint8_t*)0x7fff001fede4 = t711;
    *(uint8_t*)0x7fff001fede3 = t712;
    *(uint8_t*)0x7fff001fede2 = t713;
    *(uint8_t*)0x7fff001fede1 = t714;
    *(uint64_t*)0x7fff001fede0 = v8871;

    // 0x1425a9fca: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t715;
    *(uint8_t*)0x7fff001fedae = t716;
    *(uint8_t*)0x7fff001fedad = t717;
    *(uint8_t*)0x7fff001fedac = t718;
    *(uint8_t*)0x7fff001fedab = t719;
    *(uint8_t*)0x7fff001fedaa = t720;
    *(uint8_t*)0x7fff001feda9 = t721;
    *(uint64_t*)0x7fff001feda8 = v9029;

    // 0x1425a9fed: cmp rax, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425aa029: cmp r13, r8
    *(bytes<0>*)<sym> = v8930;

    // 0x1425aa030: cmp r15, r8
    *(bytes<0>*)<sym> = v8972;

    // 0x1425aa04d: mov qword ptr [rdx + rdi], r8
    *(uint8_t*)0x7fff001ff277 = t722;
    *(uint8_t*)0x7fff001ff276 = t723;
    *(uint8_t*)0x7fff001ff275 = t724;
    *(uint8_t*)0x7fff001ff274 = t725;
    *(uint8_t*)0x7fff001ff273 = t726;
    *(uint8_t*)0x7fff001ff272 = t727;
    *(uint8_t*)0x7fff001ff271 = t728;
    *(uint64_t*)0x7fff001ff270 = v9215;

    // 0x1425aa06a: cmp r9, r11
    *(bytes<0>*)<sym> = v9069;

    // 0x1425aa087: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x68;
    *(uint64_t*)0x7fff001ff008 = v9292;

    // 0x1425aa167: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425aa16e: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x7a7568d;

    // 0x1425aa19f: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425aa1b4: cmp edx, edi
    *(bytes<0>*)<sym> = 0x19a84ba;

    // 0x1425aa1c1: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x92;
    *(uint8_t*)0x7fff001fee46 = 0xad;
    *(uint8_t*)0x7fff001fee45 = 0xb4;
    *(uint8_t*)0x7fff001fee44 = 0x8c;
    *(uint8_t*)0x7fff001fee43 = 0x9e;
    *(uint8_t*)0x7fff001fee42 = 0x5;
    *(uint8_t*)0x7fff001fee41 = 0x47;
    *(uint64_t*)0x7fff001fee40 = v9732;

    // 0x1425aa1c9: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9745;

    // 0x1425aa1d2: mov qword ptr [r12 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = t729;
    *(uint8_t*)0x7fff001fee5e = t730;
    *(uint8_t*)0x7fff001fee5d = t731;
    *(uint8_t*)0x7fff001fee5c = t732;
    *(uint8_t*)0x7fff001fee5b = t733;
    *(uint8_t*)0x7fff001fee5a = t734;
    *(uint8_t*)0x7fff001fee59 = t735;
    *(uint64_t*)0x7fff001fee58 = v9758;

    // 0x1425aa1db: mov qword ptr [r12 + 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = v1103;
    *(uint8_t*)0x7fff001fee56 = v1101;
    *(uint8_t*)0x7fff001fee55 = v1099;
    *(uint8_t*)0x7fff001fee54 = v1097;
    *(uint8_t*)0x7fff001fee53 = v1095;
    *(uint8_t*)0x7fff001fee52 = v1093;
    *(uint8_t*)0x7fff001fee51 = v1091;
    *(uint64_t*)0x7fff001fee50 = v9771;

    // 0x1425aa217: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t736;
    *(uint8_t*)0x7fff001fee76 = t737;
    *(uint8_t*)0x7fff001fee75 = t738;
    *(uint8_t*)0x7fff001fee74 = t739;
    *(uint8_t*)0x7fff001fee73 = t740;
    *(uint8_t*)0x7fff001fee72 = t741;
    *(uint8_t*)0x7fff001fee71 = t742;
    *(uint64_t*)0x7fff001fee70 = v9864;

    // 0x1425aa278: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x3d;
    *(uint8_t*)0x7fff001fee26 = 0x3a;
    *(uint8_t*)0x7fff001fee25 = 0xe;
    *(uint8_t*)0x7fff001fee24 = 0xe3;
    *(uint8_t*)0x7fff001fee23 = 0x3f;
    *(uint8_t*)0x7fff001fee22 = 0xfa;
    *(uint8_t*)0x7fff001fee21 = 0x66;
    *(uint64_t*)0x7fff001fee20 = v9963;

    // 0x1425aa29d: pshufd xmm3, xmm2, 0xee
    *(bytes<0>*)<sym> = t743;

    // 0x1425aa2d4: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf2;
    *(uint64_t*)0x7fff001fee88 = v10019;

    // 0x1425aa2d9: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = t744;
    *(uint8_t*)0x7fff001feea6 = t745;
    *(uint8_t*)0x7fff001feea5 = t746;
    *(uint8_t*)0x7fff001feea4 = t747;
    *(uint8_t*)0x7fff001feea3 = t748;
    *(uint8_t*)0x7fff001feea2 = t749;
    *(uint8_t*)0x7fff001feea1 = t750;
    *(uint64_t*)0x7fff001feea0 = v10081;

    // 0x1425aa2de: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = v1135;
    *(uint8_t*)0x7fff001fee9e = v1133;
    *(uint8_t*)0x7fff001fee9d = v1131;
    *(uint8_t*)0x7fff001fee9c = v1129;
    *(uint8_t*)0x7fff001fee9b = v1127;
    *(uint8_t*)0x7fff001fee9a = v1125;
    *(uint8_t*)0x7fff001fee99 = v1123;
    *(uint64_t*)0x7fff001fee98 = v10073;

    // 0x1425aa31f: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t751;
    *(uint8_t*)0x7fff001fef2e = t752;
    *(uint8_t*)0x7fff001fef2d = t753;
    *(uint8_t*)0x7fff001fef2c = t754;
    *(uint8_t*)0x7fff001fef2b = t755;
    *(uint8_t*)0x7fff001fef2a = t756;
    *(uint8_t*)0x7fff001fef29 = t757;
    *(uint64_t*)0x7fff001fef28 = v10198;

    // 0x1425aa35d: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10283;

    // 0x1425aa392: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t758;
    *(uint8_t*)0x7fff001fef3e = t759;
    *(uint8_t*)0x7fff001fef3d = t760;
    *(uint8_t*)0x7fff001fef3c = t761;
    *(uint8_t*)0x7fff001fef3b = t762;
    *(uint8_t*)0x7fff001fef3a = t763;
    *(uint8_t*)0x7fff001fef39 = t764;
    *(uint64_t*)0x7fff001fef38 = v10355;

    // 0x1425aa40b: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v10505;

    // 0x1425aa452: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = t765;
    *(uint8_t*)0x7fff001fef6e = t766;
    *(uint8_t*)0x7fff001fef6d = t767;
    *(uint8_t*)0x7fff001fef6c = t768;
    *(uint8_t*)0x7fff001fef6b = t769;
    *(uint8_t*)0x7fff001fef6a = t770;
    *(uint8_t*)0x7fff001fef69 = t771;
    *(uint64_t*)0x7fff001fef68 = v10566;

    // 0x1425aa496: pshufd xmm2, xmm1, 0xee
    *(bytes<0>*)<sym> = t772;

    // 0x1425aa4b9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10630;

    // 0x1425aa4d8: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t773;
    *(uint8_t*)0x7fff001fefae = t774;
    *(uint8_t*)0x7fff001fefad = t775;
    *(uint8_t*)0x7fff001fefac = t776;
    *(uint8_t*)0x7fff001fefab = t777;
    *(uint8_t*)0x7fff001fefaa = t778;
    *(uint8_t*)0x7fff001fefa9 = t779;
    *(uint64_t*)0x7fff001fefa8 = v10705;

    // 0x1425aa53a: and r10d, 0x29228b
    *(bytes<0>*)<sym> = t780;

    // 0x1425aa541: cmp rdi, rcx
    *(bytes<0>*)<sym> = t781;

    // 0x1425aa544: adc edx, 0
    *(bytes<0>*)<sym> = t782;

    // 0x1425aa54a: cmp rdi, rsi
    *(bytes<0>*)<sym> = t783;

    // 0x1425aa54d: sbb edx, r10d
    *(bytes<0>*)<sym> = t784;

    // 0x1425aa560: mov edi, r14d
    *(bytes<0>*)<sym> = t785;

    // 0x1425aa563: shl edi, cl
    *(bytes<0>*)<sym> = t786;

    // 0x1425aa565: xor edi, r14d
    *(bytes<0>*)<sym> = t787;

    // 0x1425aa573: shr ebx, cl
    *(bytes<0>*)<sym> = t788;

    // 0x1425aa575: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = v1039;
    *(uint8_t*)0x7fff001fefa6 = v1037;
    *(uint8_t*)0x7fff001fefa5 = v1035;
    *(uint8_t*)0x7fff001fefa4 = v1033;
    *(uint8_t*)0x7fff001fefa3 = v1031;
    *(uint8_t*)0x7fff001fefa2 = v1029;
    *(uint8_t*)0x7fff001fefa1 = v1027;
    *(uint64_t*)0x7fff001fefa0 = v10697;

    // 0x1425aa57d: xor ebx, edi
    *(bytes<0>*)<sym> = t789;

    // 0x1425aa57f: add edx, 0x149145
    *(bytes<0>*)<sym> = t790;

    // 0x1425aa594: shl edi, cl
    *(bytes<0>*)<sym> = t791;

    // 0x1425aa59c: xor edi, ebx
    *(bytes<0>*)<sym> = t792;

    // 0x1425aa5a0: shr eax, 0x1e
    *(bytes<0>*)<sym> = t793;

    // 0x1425aa5ac: shl edi, cl
    *(bytes<0>*)<sym> = t794;

    // 0x1425aa5ae: or edi, eax
    *(bytes<0>*)<sym> = t795;

    // 0x1425aa64a: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v11273;

    // 0x1425aa652: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t796;

    // 0x1425aa68b: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t797;
    *(uint8_t*)0x7fff001fefc6 = t798;
    *(uint8_t*)0x7fff001fefc5 = t799;
    *(uint8_t*)0x7fff001fefc4 = t800;
    *(uint8_t*)0x7fff001fefc3 = t801;
    *(uint8_t*)0x7fff001fefc2 = t802;
    *(uint8_t*)0x7fff001fefc1 = t803;
    *(uint64_t*)0x7fff001fefc0 = v11348;

    // 0x1425aa693: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = v1071;
    *(uint8_t*)0x7fff001fefbe = v1069;
    *(uint8_t*)0x7fff001fefbd = v1067;
    *(uint8_t*)0x7fff001fefbc = v1065;
    *(uint8_t*)0x7fff001fefbb = v1063;
    *(uint8_t*)0x7fff001fefba = v1061;
    *(uint8_t*)0x7fff001fefb9 = v1059;
    *(uint64_t*)0x7fff001fefb8 = v11340;

    // 0x1425aa70c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11486;

    // 0x140425d95: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x140425d9a;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    *(bytes<0>*)<sym> = t804;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    *(bytes<0>*)<sym> = t805;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t806;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    *(bytes<0>*)<sym> = t807;

    // 0x140425da2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x140425da6;

    // 0x14014687a: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v11789;

    // 0x14014687c: push r14
    *(uint8_t*)0x7fff001fefef = t808;
    *(uint8_t*)0x7fff001fefee = t809;
    *(uint8_t*)0x7fff001fefed = t810;
    *(uint8_t*)0x7fff001fefec = t811;
    *(uint8_t*)0x7fff001fefeb = t812;
    *(uint8_t*)0x7fff001fefea = t813;
    *(uint8_t*)0x7fff001fefe9 = t814;
    *(uint64_t*)0x7fff001fefe8 = v11764;

    // 0x14014687e: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x7f;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xf2;
    *(uint64_t*)0x7fff001fefe0 = v11762;

    // 0x140146880: push rsi
    *(uint8_t*)0x7fff001fefdf = t815;
    *(uint8_t*)0x7fff001fefde = t816;
    *(uint8_t*)0x7fff001fefdd = t817;
    *(uint8_t*)0x7fff001fefdc = t818;
    *(uint8_t*)0x7fff001fefdb = t819;
    *(uint8_t*)0x7fff001fefda = t820;
    *(uint8_t*)0x7fff001fefd9 = t821;
    *(uint64_t*)0x7fff001fefd8 = v11773;

    // 0x140146881: push rdi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v11805;

    // 0x140146882: push rbp
    *(uint8_t*)0x7fff001fefcf = t822;
    *(uint8_t*)0x7fff001fefce = t823;
    *(uint8_t*)0x7fff001fefcd = t824;
    *(uint8_t*)0x7fff001fefcc = t825;
    *(uint8_t*)0x7fff001fefcb = t826;
    *(uint8_t*)0x7fff001fefca = t827;
    *(uint8_t*)0x7fff001fefc9 = t828;
    *(uint64_t*)0x7fff001fefc8 = v11795;

    // 0x140146883: push rbx
    *(uint8_t*)0x7fff001fefc7 = t829;
    *(uint8_t*)0x7fff001fefc6 = t830;
    *(uint8_t*)0x7fff001fefc5 = t831;
    *(uint8_t*)0x7fff001fefc4 = t832;
    *(uint8_t*)0x7fff001fefc3 = t833;
    *(uint8_t*)0x7fff001fefc2 = t834;
    *(uint8_t*)0x7fff001fefc1 = t835;
    *(uint64_t*)0x7fff001fefc0 = v11803;

    // 0x1401468d6: mov word ptr [rsi], cx
    *(uint8_t*)0x400000000001 = 0x0;
    *(uint16_t*)0x400000000000 = 0x0;

    // 0x1401468d9: mov word ptr [rsi + 0x3e], cx
    *(uint8_t*)0x40000000003f = 0x0;
    *(uint8_t*)0x40000000003e = 0x0;
    *(uint16_t*)0x40000000003e = 0x0;

    // 0x1401468fb: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140146986: imul r9d, r14d, 0xffffddd3
    *(bytes<0>*)<sym> = t836;

    // 0x14014698d: xor r9d, 0xec73
    *(bytes<0>*)<sym> = t837;

    // 0x14014699b: mov r8d, ecx
    *(bytes<0>*)<sym> = t838;

    // 0x14014699e: and r8d, 3
    *(bytes<0>*)<sym> = t839;

    // 0x1401469b4: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fefbf = t840;
    *(uint8_t*)0x7fff001fefbe = t841;
    *(uint8_t*)0x7fff001fefbd = t842;
    *(uint8_t*)0x7fff001fefbc = t843;
    *(uint8_t*)0x7fff001fefbb = t844;
    *(uint8_t*)0x7fff001fefba = t845;
    *(uint8_t*)0x7fff001fefb9 = t846;
    *(uint64_t*)0x7fff001fefb8 = v12073;

    // 0x1401469b9: mov qword ptr [rsp + 0x20], rsi
    *(uint8_t*)0x7fff001fefb7 = t847;
    *(uint8_t*)0x7fff001fefb6 = t848;
    *(uint8_t*)0x7fff001fefb5 = t849;
    *(uint8_t*)0x7fff001fefb4 = t850;
    *(uint8_t*)0x7fff001fefb3 = t851;
    *(uint8_t*)0x7fff001fefb2 = t852;
    *(uint8_t*)0x7fff001fefb1 = t853;
    *(uint64_t*)0x7fff001fefb0 = v12080;

    // 0x1401469be: call r11
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x69;
    *(uint64_t*)0x7fff001fef88 = 0x1401469c1;

    // 0x8ff9bcbc0dbf0b4a: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t854;
    *(uint8_t*)0x400000000000 = t854;

    // 0x8ff9bcbc0dbf0b4c: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t855;
    *(uint8_t*)0x400000000000 = t855;

    // 0x8ff9bcbc0dbf0b4e: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t856;
    *(uint8_t*)0x400000000000 = t856;

    // 0x8ff9bcbc0dbf0b50: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t857;
    *(uint8_t*)0x400000000000 = t857;

    // 0x8ff9bcbc0dbf0b52: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t858;
    *(uint8_t*)0x400000000000 = t858;

    // 0x8ff9bcbc0dbf0b54: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t859;
    *(uint8_t*)0x400000000000 = t859;

    // 0x8ff9bcbc0dbf0b56: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t860;
    *(uint8_t*)0x400000000000 = t860;

    // 0x8ff9bcbc0dbf0b58: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t861;
    *(uint8_t*)0x400000000000 = t861;

    // 0x8ff9bcbc0dbf0b5a: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t862;
    *(uint8_t*)0x400000000000 = t862;

    // 0x8ff9bcbc0dbf0b5c: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t863;
    *(uint8_t*)0x400000000000 = t863;

    // 0x8ff9bcbc0dbf0b5e: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t864;
    *(uint8_t*)0x400000000000 = t864;

    // 0x8ff9bcbc0dbf0b60: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t865;
    *(uint8_t*)0x400000000000 = t865;

    // 0x8ff9bcbc0dbf0b62: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t866;
    *(uint8_t*)0x400000000000 = t866;

    // 0x8ff9bcbc0dbf0b64: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t867;
    *(uint8_t*)0x400000000000 = t867;

    // 0x8ff9bcbc0dbf0b66: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t868;
    *(uint8_t*)0x400000000000 = t868;

    // 0x8ff9bcbc0dbf0b68: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t869;
    *(uint8_t*)0x400000000000 = t869;

    // 0x8ff9bcbc0dbf0b6a: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t870;
    *(uint8_t*)0x400000000000 = t870;

    // 0x8ff9bcbc0dbf0b6c: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t871;
    *(uint8_t*)0x400000000000 = t871;

    // 0x8ff9bcbc0dbf0b6e: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t872;
    *(uint8_t*)0x400000000000 = t872;

    // 0x8ff9bcbc0dbf0b70: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t873;
    *(uint8_t*)0x400000000000 = t873;

    // 0x8ff9bcbc0dbf0b72: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t874;
    *(uint8_t*)0x400000000000 = t874;

    // 0x8ff9bcbc0dbf0b74: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t875;
    *(uint8_t*)0x400000000000 = t875;

    // 0x8ff9bcbc0dbf0b76: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t876;
    *(uint8_t*)0x400000000000 = t876;

    // 0x8ff9bcbc0dbf0b78: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t877;
    *(uint8_t*)0x400000000000 = t877;

    // 0x8ff9bcbc0dbf0b7a: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t878;
    *(uint8_t*)0x400000000000 = t878;

    // 0x8ff9bcbc0dbf0b7c: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t879;
    *(uint8_t*)0x400000000000 = t879;

    // 0x8ff9bcbc0dbf0b7e: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t880;
    *(uint8_t*)0x400000000000 = t880;

    // 0x8ff9bcbc0dbf0b80: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t881;
    *(uint8_t*)0x400000000000 = t881;

    // 0x8ff9bcbc0dbf0b82: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t882;
    *(uint8_t*)0x400000000000 = t882;

    // 0x8ff9bcbc0dbf0b84: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t883;
    *(uint8_t*)0x400000000000 = t883;

    // 0x8ff9bcbc0dbf0b86: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t884;
    *(uint8_t*)0x400000000000 = t884;

    // 0x8ff9bcbc0dbf0b88: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t885;
    *(uint8_t*)0x400000000000 = t885;

    // 0x8ff9bcbc0dbf0b8a: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t886;
    *(uint8_t*)0x400000000000 = t886;

    // 0x8ff9bcbc0dbf0b8c: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t887;
    *(uint8_t*)0x400000000000 = t887;

    // 0x8ff9bcbc0dbf0b8e: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t888;
    *(uint8_t*)0x400000000000 = t888;

    // 0x8ff9bcbc0dbf0b90: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t889;
    *(uint8_t*)0x400000000000 = t889;

    // 0x8ff9bcbc0dbf0b92: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t890;
    *(uint8_t*)0x400000000000 = t890;

    // 0x8ff9bcbc0dbf0b94: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t891;
    *(uint8_t*)0x400000000000 = t891;

    // 0x8ff9bcbc0dbf0b96: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t892;
    *(uint8_t*)0x400000000000 = t892;

    // 0x8ff9bcbc0dbf0b98: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t893;
    *(uint8_t*)0x400000000000 = t893;

    // 0x8ff9bcbc0dbf0b9a: add byte ptr [rax], al
    *(uint8_t*)0x400000000000 = t894;
    *(uint8_t*)0x400000000000 = t894;
```
