# Devirtualized pseudocode — chain driver_1403b8184

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b8184` |
| seed | `0x3920ecfa3115af8f` |
| insns_emulated | `4000` |
| expected_insns | `2394` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd251d8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2245 |
| raw mem_writes | 5170 |
| stmts after lifting | 4481 |
| constant-only writes before fold | 2296 |
| constant-only writes after fold  | 2296 |
| byte-stores coalesced | 216 |
| stmts killed by DCE | 1652 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.65 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd251da
```

## CSE common sub-expressions

```
    t1 = -(v3537)
    t2 = (v3614 + v3595)
    t3 = (v3639 * v3637)
    t4 = (v3652 + v2729)
    t5 = (v3732 - v3635)
    t6 = (v3747 + v3739)
    t7 = concat(v4440, v4441, v4442, v4443, v4444, v4445, v4446, v4521)
    t8 = (v4552 - v4539)
    t9 = (v4653 ^ v4651)
   t10 = (v4655 * v4651)
   t11 = (v4666 >> 0x3c)
   t12 = (v4675 >> 0x20)
   t13 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
   t14 = (v4684 ^ v4662)
   t15 = (v4711 * v4651)
   t16 = (v4724 ^ v4722)
   t17 = (v4726 * v4722)
   t18 = (v4737 >> 0x3c)
   t19 = (v4746 >> 0x20)
   t20 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t21 = (v4755 ^ v4733)
   t22 = (v4762 * v4722)
   t23 = (v4769 ^ v4718)
   t24 = (v4780 ^ v4773)
   t25 = (v4804 ^ v4802)
   t26 = (v4806 * v4802)
   t27 = (v4817 >> 0x3c)
   t28 = (v4826 >> 0x20)
   t29 = (v4828 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
   t30 = (v4835 ^ v4813)
   t31 = (v4842 * v4802)
   t32 = (v4849 ^ v4718)
   t33 = (v4860 ^ v4853)
   t34 = (v4934 | v4869)
   t35 = concat(0x0, ((v4941 == 1) ? 0x1 : 0x0))
   t36 = (v4947 ^ v4945)
   t37 = (v4949 * v4945)
   t38 = (v4960 >> 0x3c)
   t39 = (v4969 >> 0x20)
   t40 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t41 = (v4978 ^ v4956)
   t42 = (v4985 * v4945)
   t43 = (v4992 ^ v4718)
   t44 = (v5012 ^ v5005)
   t45 = concat(0x0, ((v5026 == 1) ? 0x1 : 0x0))
   t46 = (v4387 ^ v5045)
   t47 = (v5047 * v5045)
   t48 = (v5058 >> 0x3c)
   t49 = (v5067 >> 0x20)
   t50 = (v5069 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
   t51 = (v5076 ^ v5054)
   t52 = (v5090 * v5045)
   t53 = (v5097 ^ v4718)
   t54 = (v5137 + v5129)
   t55 = (v5161 ^ v5159)
   t56 = (v5163 * v5159)
   t57 = (v5174 >> 0x3c)
   t58 = (v5183 >> 0x20)
   t59 = (v5185 >> (zext<64>(extract<7:0>(v5176)) & 0x3f))
   t60 = (v5192 ^ v5170)
   t61 = (v5208 ^ v5206)
   t62 = (v5210 * v5206)
   t63 = (v5221 >> 0x3c)
   t64 = (v5230 >> 0x20)
   t65 = (v5232 >> (zext<64>(extract<7:0>(v5223)) & 0x3f))
   t66 = (v5199 * v5159)
   t67 = (v5239 ^ v5217)
   t68 = (v5250 * v5206)
   t69 = (v5257 ^ v5246)
   t70 = (v5270 ^ v5268)
   t71 = (v5272 * v5268)
   t72 = (v5283 >> 0x3c)
   t73 = (v5292 >> 0x20)
   t74 = (v5294 >> (zext<64>(extract<7:0>(v5285)) & 0x3f))
   t75 = (v5308 ^ v5261)
   t76 = (v5301 ^ v5279)
   t77 = (v5317 * v5268)
   t78 = (v5324 ^ v5246)
   t79 = (v5335 ^ v5328)
   t80 = (v5337 | v5310)
   t81 = concat(0xa26ebe, ((v5389 == 1) ? 0x1 : 0x0))
   t82 = (v5402 ^ v5400)
   t83 = (v5404 * v5400)
   t84 = (v5415 >> 0x3c)
   t85 = (v5424 >> 0x20)
   t86 = (v5426 >> (zext<64>(extract<7:0>(v5417)) & 0x3f))
   t87 = (v5433 ^ v5411)
   t88 = (v5440 * v5400)
   t89 = (v5447 ^ v5246)
   t90 = concat(0x0, ((v5466 == 1) ? 0x1 : 0x0))
   t91 = (v4550 ^ v5483)
   t92 = (v5485 * v5483)
   t93 = (v5496 >> 0x3c)
   t94 = (v5505 >> 0x20)
   t95 = (v5507 >> (zext<64>(extract<7:0>(v5498)) & 0x3f))
   t96 = (v5514 ^ v5492)
   t97 = (v5521 * v5483)
   t98 = (v5528 ^ v5246)
   t99 = (v5555 + v5547)
  t100 = (v5569 ^ v5565)
  t101 = (v5571 * v5565)
  t102 = (v5582 >> 0x3c)
  t103 = (v5591 >> 0x20)
  t104 = (v5593 >> (zext<64>(extract<7:0>(v5584)) & 0x3f))
  t105 = (v5600 ^ v5578)
  t106 = (v5616 ^ v5614)
  t107 = (v5618 * v5614)
  t108 = (v5629 >> 0x3c)
  t109 = (v5638 >> 0x20)
  t110 = (v5640 >> (zext<64>(extract<7:0>(v5631)) & 0x3f))
  t111 = (v5607 * v5565)
  t112 = (v5647 ^ v5625)
  t113 = (v5658 * v5614)
  t114 = (v5665 ^ v5654)
  t115 = (v5678 ^ v5676)
  t116 = (v5682 * v5676)
  t117 = (v5693 >> 0x3c)
  t118 = (v5702 >> 0x20)
  t119 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
  t120 = (v5718 ^ v5669)
  t121 = (v5711 ^ v5689)
  t122 = (v5727 * v5676)
  t123 = (v5734 ^ v5654)
  t124 = (v5745 ^ v5738)
  t125 = (v5747 | v5720)
  t126 = concat(0xa26ebe, ((v5824 == 1) ? 0x1 : 0x0))
  t127 = (v5837 ^ v5835)
  t128 = (v5839 * v5835)
  t129 = (v5850 >> 0x3c)
  t130 = (v5859 >> 0x20)
  t131 = (v5861 >> (zext<64>(extract<7:0>(v5852)) & 0x3f))
  t132 = (v5868 ^ v5846)
  t133 = (v5875 * v5835)
  t134 = (v5882 ^ v5654)
  t135 = concat(0x0, ((v5901 == 1) ? 0x1 : 0x0))
  t136 = (v5920 ^ v5918)
  t137 = (v5922 * v5918)
  t138 = (v5933 >> 0x3c)
  t139 = (v5942 >> 0x20)
  t140 = (v5944 >> (zext<64>(extract<7:0>(v5935)) & 0x3f))
  t141 = (v5951 ^ v5929)
  t142 = (v5958 * v5918)
  t143 = (v5965 ^ v5654)
  t144 = (v6008 + v6000)
  t145 = (v6092 + v4348)
  t146 = (v6257 - v6259)
  t147 = (v6324 - v6259)
  t148 = (v6417 | v4862)
  t149 = (v6419 | v4782)
  t150 = concat(extract<63:8>(v6468), ((v6473 == 0) ? 0x1 : 0x0))
  t151 = concat(0x0, (0x1 | ((v6473 == 0) ? 0x1 : 0x0)))
  t152 = zext<?>(v6524)
  t153 = zext<?>(v6531)
  t154 = (v6539 * v6409)
  t155 = (v6546 + v6249)
  t156 = (v6569 - v6306)
  t157 = (v6571 - v6295)
  t158 = (v6589 + v6587)
  t159 = (v6622 + v6316)
  t160 = (v6649 - v6656)
  t161 = (v6666 + v6658)
  t162 = (v6682 - v6656)
  t163 = (v6705 + v6697)
  t164 = (v6724 - v6717)
  t165 = (v6747 + v6726)
  t166 = (v6792 - v6777)
  t167 = (v6808 + v6800)
  t168 = (v7241 * v4374)
  t169 = (v7266 * v7268)
  t170 = (v7291 * v7285)
  t171 = (v7298 + v7270)
  t172 = (v7285 * v7264)
  t173 = (v7319 + v3656)
  t174 = (v6749 - v7354)
  t175 = (v7354 + v6717)
  t176 = (v7396 + v7394)
  t177 = (v7435 + v7427)
  t178 = (v7627 - v7642)
  t179 = (v9860 ^ v9856)
  t180 = (v9862 * v9856)
  t181 = (v9873 >> 0x3c)
  t182 = (v9882 >> 0x20)
  t183 = (v9884 >> (zext<64>(extract<7:0>(v9875)) & 0x3f))
  t184 = (v9900 ^ v9898)
  t185 = (v9904 * v9898)
  t186 = (v9915 >> 0x3c)
  t187 = (v9924 >> 0x20)
  t188 = (v9926 >> (zext<64>(extract<7:0>(v9917)) & 0x3f))
  t189 = (v9891 ^ v9869)
  t190 = (v9940 * v9856)
  t191 = (v9933 ^ v9911)
  t192 = (v9951 * v9898)
  t193 = (v9964 ^ v9962)
  t194 = (v9966 * v9962)
  t195 = (v9977 >> 0x3c)
  t196 = (v9986 >> 0x20)
  t197 = (v9988 >> (zext<64>(extract<7:0>(v9979)) & 0x3f))
  t198 = (v9995 ^ v9973)
  t199 = (v10002 * v9962)
  t200 = (v10009 ^ v9947)
  t201 = (v10022 ^ v10020)
  t202 = (v10024 * v10020)
  t203 = (v10035 >> 0x3c)
  t204 = (v10044 >> 0x20)
  t205 = (v10046 >> (zext<64>(extract<7:0>(v10037)) & 0x3f))
  t206 = (v10060 ^ v10013)
  t207 = (v10053 ^ v10031)
  t208 = (v10069 * v10020)
  t209 = (v10076 ^ v9947)
  t210 = (v10087 ^ v10080)
  t211 = (v9958 ^ v9947)
  t212 = (v10114 + v10096)
  t213 = (v10089 | v10062)
  t214 = concat(0x0, ((v10136 == 1) ? 0x1 : 0x0))
  t215 = (v10142 ^ v10140)
  t216 = (v10144 * v10140)
  t217 = (v10155 >> 0x3c)
  t218 = (v10164 >> 0x20)
  t219 = (v10166 >> (zext<64>(extract<7:0>(v10157)) & 0x3f))
  t220 = (v10173 ^ v10151)
  t221 = (v10180 * v10140)
  t222 = (v10187 ^ v9947)
  t223 = concat(0x0, ((v10206 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v10218)
  t225 = (v10116 * v10226)
  t226 = (v10450 - v10424)
  t227 = concat(extract<63:8>(v10226), 0x0)
  t228 = (v10460 + v10424)
  t229 = (v10648 - v10655)
  t230 = (v10671 + v10663)
  t231 = (v10915 - v10727)
  t232 = (v11122 - v10727)
  t233 = (v11124 - v10938)
  t234 = (v11140 + v11132)
  t235 = (v11154 ^ v11150)
  t236 = (v11156 * v11150)
  t237 = (v11167 >> 0x3c)
  t238 = (v11176 >> 0x20)
  t239 = (v11178 >> (zext<64>(extract<7:0>(v11169)) & 0x3f))
  t240 = (v11194 ^ v11192)
  t241 = (v11196 * v11192)
  t242 = (v11207 >> 0x3c)
  t243 = (v11216 >> 0x20)
  t244 = (v11218 >> (zext<64>(extract<7:0>(v11209)) & 0x3f))
  t245 = (v11185 ^ v11163)
  t246 = (v11232 * v11150)
  t247 = (v11225 ^ v11203)
  t248 = (v11243 * v11192)
  t249 = (v11239 ^ v11250)
  t250 = (v11261 ^ v11254)
  t251 = (v11272 ^ v11270)
  t252 = (v11274 * v11270)
  t253 = (v11285 >> 0x3c)
  t254 = (v11294 >> 0x20)
  t255 = (v11296 >> (zext<64>(extract<7:0>(v11287)) & 0x3f))
  t256 = (v11303 ^ v11281)
  t257 = (v11310 * v11270)
  t258 = (v11317 ^ v11250)
  t259 = (v11328 ^ v11321)
  t260 = (v11339 ^ v11337)
  t261 = (v11341 * v11337)
  t262 = (v11352 >> 0x3c)
  t263 = (v11361 >> 0x20)
  t264 = (v11363 >> (zext<64>(extract<7:0>(v11354)) & 0x3f))
  t265 = (v11330 | v11263)
  t266 = (v11370 ^ v11348)
  t267 = (v11384 * v11337)
  t268 = (v11391 ^ v11250)
  t269 = (v11402 ^ v11395)
  t270 = (v10727 + v10938)
  t271 = (v11436 - v11428)
  t272 = (v11404 | v11377)
  t273 = concat(extract<63:8>(v11463), ((v11468 == 1) ? 0x1 : 0x0))
  t274 = concat(0x0, ((v11468 == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v11482)
  t276 = (v11502 - v11494)
  t277 = (v10727 + v8311)
  t278 = (v11512 + v10938)
  t279 = (v11544 + v11536)
  t280 = (v11628 * v10219)
  t281 = -(v11634)
  t282 = (v11630 + v11709)
  t283 = (v11620 - v11713)
  t284 = (v11634 + v11709)
  t285 = (v11766 - v11709)
  t286 = (v11798 - v11709)
  t287 = (v11806 + v11832)
  t288 = (v11721 - v11832)
  t289 = (v11822 - v11832)
  t290 = zext<?>(v11946)
  t291 = zext<?>(v11949)
  t292 = zext<?>(v11957)
  t293 = zext<?>(v11968)
  t294 = zext<?>(v11973)
  t295 = zext<?>(v11981)
  t296 = zext<?>(v11990)
  t297 = zext<?>(v11993)
  t298 = zext<?>(v12002)
  t299 = (v12010 >> 0x19)
  t300 = (v12019 >> 0x18)
  t301 = zext<?>(v12030)
  t302 = concat(0x0, ((v12047 == 1) ? 0x1 : 0x0))
  t303 = concat(0x0, (((~(v12064) & ~(v12068)) == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v12072)
  t305 = zext<?>(v12083)
  t306 = zext<?>(v12088)
  t307 = zext<?>(v12097)
  t308 = (v12098 << 0x19)
  t309 = (v12003 | v12108)
  t310 = zext<?>(v12122)
  t311 = zext<?>(v12130)
  t312 = (v12140 >> 0x32)
  t313 = (v12138 >> 0x31)
  t314 = zext<?>(v12156)
  t315 = concat(0x0, ((v12173 == 1) ? 0x1 : 0x0))
  t316 = concat(0x0, ((v12193 == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v12197)
  t318 = zext<?>(v12205)
  t319 = zext<?>(v12213)
  t320 = zext<?>(v12222)
  t321 = concat(0x0, ((v12243 == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v12247)
  t323 = concat(0x0, (((~(v12264) & ~(v12268)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v12272)
  t325 = zext<?>(v12280)
  t326 = zext<?>(v12288)
  t327 = zext<?>(v12297)
  t328 = zext<?>(v12306)
  t329 = (v12307 << 0x32)
  t330 = (v12115 & v12322)
  t331 = (v12324 | v12315)
  t332 = (v12338 - v12331)
  t333 = (v12361 * v10219)
  t334 = (v12369 - v12348)
  t335 = (v12371 - v12365)
  t336 = (v12363 - v12365)
  t337 = (v12365 + v12348)
  t338 = (v12406 + v12432)
  t339 = (v12398 - v12432)
  t340 = (v12390 - v12432)
  t341 = zext<?>(v12735)
  t342 = zext<?>(v12738)
  t343 = zext<?>(v12747)
  t344 = zext<?>(v12758)
  t345 = zext<?>(v12761)
  t346 = zext<?>(v12876)
  t347 = zext<?>(v12881)
  t348 = zext<?>(v12884)
  t349 = (v12893 * v12885)
  t350 = (v12885 - v12899)
  t351 = (v12895 - v12899)
  t352 = (v12962 - v12960)
  t353 = (v12978 | v12416)
  t354 = (v12994 * v12964)
  t355 = -(v12960)
  t356 = (v13007 - v13001)
  t357 = (v13001 + v12960)
  t358 = (v13083 - v13076)
  t359 = (v13093 + v13085)
  t360 = (v13134 | v12976)
  t361 = (v13095 * v13147)
  t362 = (v13105 + v13165)
  t363 = zext<?>(v13491)
  t364 = zext<?>(v13499)
  t365 = (v13514 * v12976)
  t366 = zext<?>(v13556)
  t367 = (v13489 >> 0x1d)
  t368 = zext<?>(v13600)
  t369 = zext<?>(v13603)
  t370 = concat(0x0, (((~(v13620) & ~(v13624)) == 1) ? 0x1 : 0x0))
  t371 = concat(0x0, (((~(v13637) & ~(v13641)) == 1) ? 0x1 : 0x0))
  t372 = zext<?>(v13645)
  t373 = zext<?>(v13656)
  t374 = zext<?>(v13664)
  t375 = zext<?>(v13673)
  t376 = zext<?>(v13682)
  t377 = (v13674 << 0x1d)
  t378 = (v13704 >> 0x3a)
  t379 = concat(0x0, extract<7:0>(v13706))
  t380 = concat(0x0, (((~(v13733) & ~(v13737)) == 1) ? 0x1 : 0x0))
  t381 = zext<?>(v13741)
  t382 = concat(extract<63:8>(v13742), ((v13755 == 1) ? 0x1 : 0x0))
  t383 = concat(0x0, ((((~(v13620) & ~(v13624)) == 1) ? 0x1 : 0x0) & ((v13755 == 1) ? 0x1 : 0x0)))
  t384 = concat(0x0, (((((~(v13620) & ~(v13624)) == 1) ? 0x1 : 0x0) & ((v13755 == 1) ? 0x1 : 0x0)) | (((~(v13733) & ~(v13737)) == 1) ? 0x1 : 0x0)))
  t385 = concat(extract<63:8>(v13742), (((~(v13775) & ~(v13779)) == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v13800)
  t387 = zext<?>(v13809)
  t388 = concat(extract<63:8>(v13810), ((v13823 == 1) ? 0x1 : 0x0))
  t389 = concat(0x0, (extract<7:0>(v13706) + (((((~(v13620) & ~(v13624)) == 1) ? 0x1 : 0x0) & ((v13755 == 1) ? 0x1 : 0x0)) | (((~(v13733) & ~(v13737)) == 1) ? 0x1 : 0x0))))
  t390 = concat(0x0, ((((~(v13637) & ~(v13641)) == 1) ? 0x1 : 0x0) & ((v13823 == 1) ? 0x1 : 0x0)))
  t391 = concat(0x0, (((((~(v13637) & ~(v13641)) == 1) ? 0x1 : 0x0) & ((v13823 == 1) ? 0x1 : 0x0)) | (((~(v13775) & ~(v13779)) == 1) ? 0x1 : 0x0)))
  t392 = concat(0x0, ((((((~(v13637) & ~(v13641)) == 1) ? 0x1 : 0x0) & ((v13823 == 1) ? 0x1 : 0x0)) | (((~(v13775) & ~(v13779)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13706)))
  t393 = concat(0x0, ((extract<7:0>(v13706) + (((((~(v13620) & ~(v13624)) == 1) ? 0x1 : 0x0) & ((v13755 == 1) ? 0x1 : 0x0)) | (((~(v13733) & ~(v13737)) == 1) ? 0x1 : 0x0))) - ((((((~(v13637) & ~(v13641)) == 1) ? 0x1 : 0x0) & ((v13823 == 1) ? 0x1 : 0x0)) | (((~(v13775) & ~(v13779)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13706))))
  t394 = (v13697 & v13873)
  t395 = zext<?>(v13883)
  t396 = (v13884 << 0x3a)
  t397 = (v13875 - v13537)
  t398 = (v13893 + v13886)
  t399 = (v13924 - v13915)
  t400 = (v13949 & v13938)
  t401 = (v13958 >> 0x29)
  t402 = zext<?>(v13978)
  t403 = zext<?>(v13994)
  t404 = (v13938 & v13926)
  t405 = zext<?>(v14018)
  t406 = (v14019 << 0x29)
  t407 = (v14003 - v13537)
  t408 = (v14034 + v14027)
  t409 = (v13533 + v13934)
  t410 = (v14058 - v14050)
  t411 = (v14042 - v13934)
  t412 = (v13537 + v13934)
  t413 = (v14082 + v14078)
  t414 = (v14060 - v14078)
  t415 = (v13922 & v14116)
  t416 = (v13913 >> 0x23)
  t417 = zext<?>(v14148)
  t418 = zext<?>(v14164)
  t419 = (v13926 & v14116)
  t420 = zext<?>(v14188)
  t421 = (v14173 - v13537)
  t422 = (v14189 << 0x23)
  t423 = (v14214 + v14222)
  t424 = (v14229 - v13934)
  t425 = (v14237 - v14078)
  t426 = zext<?>(v14381)
  t427 = (v14384 * v14382)
  t428 = (v14382 + v14370)
  t429 = (v14386 + v14370)
  t430 = (v14390 - v14417)
  t431 = (v14398 - v14417)
  t432 = concat(extract<63:8>(v13537), 0x70)
  t433 = zext<?>(v14488)
  t434 = concat(extract<63:8>(v14149), 0x0)
  t435 = concat(extract<63:8>(v14489), 0x70)
  t436 = concat(extract<63:8>(v14489), 0x1)
  t437 = (v14571 * v14378)
  t438 = (v14622 - v14585)
  t439 = (v14624 + v14632)
  t440 = (v14642 * v10219)
  t441 = -(v14644)
  t442 = (v14656 - v14585)
  t443 = (v14664 + v14632)
  t444 = (v14634 - v14644)
  t445 = (v14691 - v14680)
  t446 = (v14644 + v14585)
  t447 = (v14711 + v14680)
  t448 = (v14727 + v14719)
  t449 = (v14729 + v14707)
  t450 = (v14745 - v14747)
  t451 = (v14749 * v14757)
  t452 = (v14759 + v14747)
  t453 = (v14757 * v12371)
  t454 = (v14771 + v12331)
  t455 = concat(extract<63:8>(v14707), 0x1)
  t456 = zext<?>(v14799)
  t457 = concat(extract<63:8>(v14707), 0x71)
  t458 = concat(extract<63:8>(v14800), 0x70)
  t459 = (v15085 + v15087)
  t460 = (v15091 - v15089)
  t461 = (v15115 - v15113)
  t462 = (v15133 + v15125)
  t463 = (v15197 * v15017)
  t464 = (v15209 + v15205)
  t465 = (v15205 - v15219)
  t466 = (v15231 + v15223)
  t467 = (v15253 + v15245)
  t468 = (v15245 - v15263)
  t469 = (v15275 + v15267)
  t470 = (v15297 + v15289)
  t471 = (v15017 * v15311)
  t472 = (v15317 + v15311)
  t473 = (v15313 + v8376)
  t474 = (v15337 + v15219)
  t475 = (v15353 + v15263)
  t476 = (v15385 + v14829)
  t477 = (v15401 + v15393)
  t478 = (v15577 * v15575)
  t479 = (v15583 >> 0x20)
  t480 = (v15592 >> 0x3c)
  t481 = (v15585 >> (zext<64>(extract<7:0>(v15594)) & 0x3f))
  t482 = (v15601 ^ v15579)
  t483 = (v15610 * v15575)
  t484 = (v15617 ^ v15571)
  t485 = (v15573 << 0x30)
  t486 = (v15628 | v15467)
  t487 = (v15642 * v15621)
  t488 = -(v15644)
  t489 = (v15660 * v15621)
  t490 = (v15666 ^ v15571)
  t491 = (v15668 ^ v15662)
  t492 = (v15682 * v15621)
  t493 = (v15688 - v15684)
  t494 = extract<63:56>(v2048)
  t495 = extract<55:48>(v2048)
  t496 = extract<47:40>(v2048)
  t497 = extract<39:32>(v2048)
  t498 = extract<31:24>(v2048)
  t499 = extract<23:16>(v2048)
  t500 = extract<15:8>(v2048)
  t501 = extract<63:56>(v2050)
  t502 = extract<55:48>(v2050)
  t503 = extract<47:40>(v2050)
  t504 = extract<39:32>(v2050)
  t505 = extract<31:24>(v2050)
  t506 = extract<23:16>(v2050)
  t507 = extract<15:8>(v2050)
  t508 = extract<63:56>(v2054)
  t509 = extract<55:48>(v2054)
  t510 = extract<47:40>(v2054)
  t511 = extract<39:32>(v2054)
  t512 = extract<31:24>(v2054)
  t513 = extract<23:16>(v2054)
  t514 = extract<15:8>(v2054)
  t515 = extract<63:56>(v2058)
  t516 = extract<55:48>(v2058)
  t517 = extract<47:40>(v2058)
  t518 = extract<39:32>(v2058)
  t519 = extract<31:24>(v2058)
  t520 = extract<23:16>(v2058)
  t521 = extract<15:8>(v2058)
  t522 = extract<63:56>(v2056)
  t523 = extract<55:48>(v2056)
  t524 = extract<47:40>(v2056)
  t525 = extract<39:32>(v2056)
  t526 = extract<31:24>(v2056)
  t527 = extract<23:16>(v2056)
  t528 = extract<15:8>(v2056)
  t529 = extract<63:56>(v2051)
  t530 = extract<55:48>(v2051)
  t531 = extract<47:40>(v2051)
  t532 = extract<39:32>(v2051)
  t533 = extract<31:24>(v2051)
  t534 = extract<23:16>(v2051)
  t535 = extract<15:8>(v2051)
  t536 = extract<63:56>(v2053)
  t537 = extract<55:48>(v2053)
  t538 = extract<47:40>(v2053)
  t539 = extract<39:32>(v2053)
  t540 = extract<31:24>(v2053)
  t541 = extract<23:16>(v2053)
  t542 = extract<15:8>(v2053)
  t543 = extract<63:56>(v2055)
  t544 = extract<55:48>(v2055)
  t545 = extract<47:40>(v2055)
  t546 = extract<39:32>(v2055)
  t547 = extract<31:24>(v2055)
  t548 = extract<23:16>(v2055)
  t549 = extract<15:8>(v2055)
  t550 = extract<63:56>(v2057)
  t551 = extract<55:48>(v2057)
  t552 = extract<47:40>(v2057)
  t553 = extract<39:32>(v2057)
  t554 = extract<31:24>(v2057)
  t555 = extract<23:16>(v2057)
  t556 = extract<15:8>(v2057)
  t557 = extract<63:56>(v2403)
  t558 = extract<55:48>(v2403)
  t559 = extract<47:40>(v2403)
  t560 = extract<39:32>(v2403)
  t561 = extract<31:24>(v2403)
  t562 = extract<23:16>(v2403)
  t563 = extract<15:8>(v2403)
  t564 = extract<63:56>(v2059)
  t565 = extract<55:48>(v2059)
  t566 = extract<47:40>(v2059)
  t567 = extract<39:32>(v2059)
  t568 = extract<31:24>(v2059)
  t569 = extract<23:16>(v2059)
  t570 = extract<15:8>(v2059)
  t571 = extract<63:56>(v2049)
  t572 = extract<55:48>(v2049)
  t573 = extract<47:40>(v2049)
  t574 = extract<39:32>(v2049)
  t575 = extract<31:24>(v2049)
  t576 = extract<23:16>(v2049)
  t577 = extract<15:8>(v2049)
  t578 = extract<63:56>(v3537)
  t579 = extract<55:48>(v3537)
  t580 = extract<47:40>(v3537)
  t581 = extract<39:32>(v3537)
  t582 = extract<31:24>(v3537)
  t583 = extract<23:16>(v3537)
  t584 = extract<15:8>(v3537)
  t585 = extract<63:56>(v3595)
  t586 = extract<55:48>(v3595)
  t587 = extract<47:40>(v3595)
  t588 = extract<39:32>(v3595)
  t589 = extract<31:24>(v3595)
  t590 = extract<23:16>(v3595)
  t591 = extract<15:8>(v3595)
  t592 = extract<63:56>(v3616)
  t593 = extract<55:48>(v3616)
  t594 = extract<47:40>(v3616)
  t595 = extract<39:32>(v3616)
  t596 = extract<31:24>(v3616)
  t597 = extract<23:16>(v3616)
  t598 = extract<15:8>(v3616)
  t599 = extract<63:56>(v3635)
  t600 = extract<55:48>(v3635)
  t601 = extract<47:40>(v3635)
  t602 = extract<39:32>(v3635)
  t603 = extract<31:24>(v3635)
  t604 = extract<23:16>(v3635)
  t605 = extract<15:8>(v3635)
  t606 = extract<63:56>(v3656)
  t607 = extract<55:48>(v3656)
  t608 = extract<47:40>(v3656)
  t609 = extract<39:32>(v3656)
  t610 = extract<31:24>(v3656)
  t611 = extract<23:16>(v3656)
  t612 = extract<15:8>(v3656)
  t613 = extract<63:56>(v4189)
  t614 = extract<55:48>(v4189)
  t615 = extract<47:40>(v4189)
  t616 = extract<39:32>(v4189)
  t617 = extract<31:24>(v4189)
  t618 = extract<23:16>(v4189)
  t619 = extract<15:8>(v4189)
  t620 = extract<63:56>(v4335)
  t621 = extract<55:48>(v4335)
  t622 = extract<47:40>(v4335)
  t623 = extract<39:32>(v4335)
  t624 = extract<31:24>(v4335)
  t625 = extract<23:16>(v4335)
  t626 = extract<15:8>(v4335)
  t627 = extract<63:56>(v4348)
  t628 = extract<55:48>(v4348)
  t629 = extract<47:40>(v4348)
  t630 = extract<39:32>(v4348)
  t631 = extract<31:24>(v4348)
  t632 = extract<23:16>(v4348)
  t633 = extract<15:8>(v4348)
  t634 = extract<63:56>(v4361)
  t635 = extract<55:48>(v4361)
  t636 = extract<47:40>(v4361)
  t637 = extract<39:32>(v4361)
  t638 = extract<31:24>(v4361)
  t639 = extract<23:16>(v4361)
  t640 = extract<15:8>(v4361)
  t641 = extract<63:56>(v4374)
  t642 = extract<55:48>(v4374)
  t643 = extract<47:40>(v4374)
  t644 = extract<39:32>(v4374)
  t645 = extract<31:24>(v4374)
  t646 = extract<23:16>(v4374)
  t647 = extract<15:8>(v4374)
  t648 = extract<63:56>(v4389)
  t649 = extract<55:48>(v4389)
  t650 = extract<47:40>(v4389)
  t651 = extract<39:32>(v4389)
  t652 = extract<31:24>(v4389)
  t653 = extract<23:16>(v4389)
  t654 = extract<15:8>(v4389)
  t655 = extract<63:56>(v4437)
  t656 = extract<55:48>(v4437)
  t657 = extract<47:40>(v4437)
  t658 = extract<39:32>(v4437)
  t659 = extract<31:24>(v4437)
  t660 = extract<23:16>(v4437)
  t661 = extract<15:8>(v4437)
  t662 = extract<63:56>(v4782)
  t663 = extract<55:48>(v4782)
  t664 = extract<47:40>(v4782)
  t665 = extract<39:32>(v4782)
  t666 = extract<31:24>(v4782)
  t667 = extract<23:16>(v4782)
  t668 = extract<15:8>(v4782)
  t669 = extract<63:56>(v4862)
  t670 = extract<55:48>(v4862)
  t671 = extract<47:40>(v4862)
  t672 = extract<39:32>(v4862)
  t673 = extract<31:24>(v4862)
  t674 = extract<23:16>(v4862)
  t675 = extract<15:8>(v4862)
  t676 = extract<63:56>(v5021)
  t677 = extract<55:48>(v5021)
  t678 = extract<47:40>(v5021)
  t679 = extract<39:32>(v5021)
  t680 = extract<31:24>(v5021)
  t681 = extract<23:16>(v5021)
  t682 = extract<15:8>(v5021)
  t683 = extract<63:56>(v5101)
  t684 = extract<55:48>(v5101)
  t685 = extract<47:40>(v5101)
  t686 = extract<39:32>(v5101)
  t687 = extract<31:24>(v5101)
  t688 = extract<23:16>(v5101)
  t689 = extract<15:8>(v5101)
  t690 = (v5451 - v5458)
  t691 = (v5886 - v5893)
  t692 = extract<63:56>(v6228)
  t693 = extract<55:48>(v6228)
  t694 = extract<47:40>(v6228)
  t695 = extract<39:32>(v6228)
  t696 = extract<31:24>(v6228)
  t697 = extract<23:16>(v6228)
  t698 = extract<15:8>(v6228)
  t699 = extract<63:56>(v6389)
  t700 = extract<55:48>(v6389)
  t701 = extract<47:40>(v6389)
  t702 = extract<39:32>(v6389)
  t703 = extract<31:24>(v6389)
  t704 = extract<23:16>(v6389)
  t705 = extract<15:8>(v6389)
  t706 = (0x1 | ((v6473 == 0) ? 0x1 : 0x0))
  t707 = zext<?>(v6523)
  t708 = (0x1 & v6524)
  t709 = extract<63:56>(v6550)
  t710 = extract<55:48>(v6550)
  t711 = extract<47:40>(v6550)
  t712 = extract<39:32>(v6550)
  t713 = extract<31:24>(v6550)
  t714 = extract<23:16>(v6550)
  t715 = extract<15:8>(v6550)
  t716 = extract<63:56>(v6626)
  t717 = extract<55:48>(v6626)
  t718 = extract<47:40>(v6626)
  t719 = extract<39:32>(v6626)
  t720 = extract<31:24>(v6626)
  t721 = extract<23:16>(v6626)
  t722 = extract<15:8>(v6626)
  t723 = extract<63:56>(v6777)
  t724 = extract<55:48>(v6777)
  t725 = extract<47:40>(v6777)
  t726 = extract<39:32>(v6777)
  t727 = extract<31:24>(v6777)
  t728 = extract<23:16>(v6777)
  t729 = extract<15:8>(v6777)
  t730 = extract<63:56>(v7064)
  t731 = extract<55:48>(v7064)
  t732 = extract<47:40>(v7064)
  t733 = extract<39:32>(v7064)
  t734 = extract<31:24>(v7064)
  t735 = extract<23:16>(v7064)
  t736 = extract<15:8>(v7064)
  t737 = extract<63:56>(v7249)
  t738 = extract<55:48>(v7249)
  t739 = extract<47:40>(v7249)
  t740 = extract<39:32>(v7249)
  t741 = extract<31:24>(v7249)
  t742 = extract<23:16>(v7249)
  t743 = extract<15:8>(v7249)
  t744 = extract<63:56>(v7335)
  t745 = extract<55:48>(v7335)
  t746 = extract<47:40>(v7335)
  t747 = extract<39:32>(v7335)
  t748 = extract<31:24>(v7335)
  t749 = extract<23:16>(v7335)
  t750 = extract<15:8>(v7335)
  t751 = extract<63:56>(v7406)
  t752 = extract<55:48>(v7406)
  t753 = extract<47:40>(v7406)
  t754 = extract<39:32>(v7406)
  t755 = extract<31:24>(v7406)
  t756 = extract<23:16>(v7406)
  t757 = extract<15:8>(v7406)
  t758 = extract<63:56>(v7598)
  t759 = extract<55:48>(v7598)
  t760 = extract<47:40>(v7598)
  t761 = extract<39:32>(v7598)
  t762 = extract<31:24>(v7598)
  t763 = extract<23:16>(v7598)
  t764 = extract<15:8>(v7598)
  t765 = extract<63:56>(v7627)
  t766 = extract<55:48>(v7627)
  t767 = extract<47:40>(v7627)
  t768 = extract<39:32>(v7627)
  t769 = extract<31:24>(v7627)
  t770 = extract<23:16>(v7627)
  t771 = extract<15:8>(v7627)
  t772 = extract<63:56>(v8324)
  t773 = extract<55:48>(v8324)
  t774 = extract<47:40>(v8324)
  t775 = extract<39:32>(v8324)
  t776 = extract<31:24>(v8324)
  t777 = extract<23:16>(v8324)
  t778 = extract<15:8>(v8324)
  t779 = extract<63:56>(v8337)
  t780 = extract<55:48>(v8337)
  t781 = extract<47:40>(v8337)
  t782 = extract<39:32>(v8337)
  t783 = extract<31:24>(v8337)
  t784 = extract<23:16>(v8337)
  t785 = extract<15:8>(v8337)
  t786 = extract<63:56>(v8350)
  t787 = extract<55:48>(v8350)
  t788 = extract<47:40>(v8350)
  t789 = extract<39:32>(v8350)
  t790 = extract<31:24>(v8350)
  t791 = extract<23:16>(v8350)
  t792 = extract<15:8>(v8350)
  t793 = extract<63:56>(v8363)
  t794 = extract<55:48>(v8363)
  t795 = extract<47:40>(v8363)
  t796 = extract<39:32>(v8363)
  t797 = extract<31:24>(v8363)
  t798 = extract<23:16>(v8363)
  t799 = extract<15:8>(v8363)
  t800 = extract<63:56>(v8389)
  t801 = extract<55:48>(v8389)
  t802 = extract<47:40>(v8389)
  t803 = extract<39:32>(v8389)
  t804 = extract<31:24>(v8389)
  t805 = extract<23:16>(v8389)
  t806 = extract<15:8>(v8389)
  t807 = extract<63:56>(v8402)
  t808 = extract<55:48>(v8402)
  t809 = extract<47:40>(v8402)
  t810 = extract<39:32>(v8402)
  t811 = extract<31:24>(v8402)
  t812 = extract<23:16>(v8402)
  t813 = extract<15:8>(v8402)
  t814 = extract<63:56>(v8415)
  t815 = extract<55:48>(v8415)
  t816 = extract<47:40>(v8415)
  t817 = extract<39:32>(v8415)
  t818 = extract<31:24>(v8415)
  t819 = extract<23:16>(v8415)
  t820 = extract<15:8>(v8415)
  t821 = extract<63:56>(v8428)
  t822 = extract<55:48>(v8428)
  t823 = extract<47:40>(v8428)
  t824 = extract<39:32>(v8428)
  t825 = extract<31:24>(v8428)
  t826 = extract<23:16>(v8428)
  t827 = extract<15:8>(v8428)
  t828 = extract<63:56>(v8441)
  t829 = extract<55:48>(v8441)
  t830 = extract<47:40>(v8441)
  t831 = extract<39:32>(v8441)
  t832 = extract<31:24>(v8441)
  t833 = extract<23:16>(v8441)
  t834 = extract<15:8>(v8441)
  t835 = extract<63:56>(v8454)
  t836 = extract<55:48>(v8454)
  t837 = extract<47:40>(v8454)
  t838 = extract<39:32>(v8454)
  t839 = extract<31:24>(v8454)
  t840 = extract<23:16>(v8454)
  t841 = extract<15:8>(v8454)
  t842 = extract<63:56>(v8467)
  t843 = extract<55:48>(v8467)
  t844 = extract<47:40>(v8467)
  t845 = extract<39:32>(v8467)
  t846 = extract<31:24>(v8467)
  t847 = extract<23:16>(v8467)
  t848 = extract<15:8>(v8467)
  t849 = extract<63:56>(v10096)
  t850 = extract<55:48>(v10096)
  t851 = extract<47:40>(v10096)
  t852 = extract<39:32>(v10096)
  t853 = extract<31:24>(v10096)
  t854 = extract<23:16>(v10096)
  t855 = extract<15:8>(v10096)
  t856 = (v10191 - v10198)
  t857 = (extract<31:0>(v10216) & extract<31:0>(v10138))
  t858 = extract<63:56>(v10219)
  t859 = extract<55:48>(v10219)
  t860 = extract<47:40>(v10219)
  t861 = extract<39:32>(v10219)
  t862 = extract<31:24>(v10218)
  t863 = extract<23:16>(v10218)
  t864 = extract<15:8>(v10218)
  t865 = ((v11468 == 1) ? 0x1 : 0x0)
  t866 = zext<?>(v11481)
  t867 = extract<63:56>(v11571)
  t868 = extract<55:48>(v11571)
  t869 = extract<47:40>(v11571)
  t870 = extract<39:32>(v11571)
  t871 = extract<31:24>(v11571)
  t872 = extract<23:16>(v11571)
  t873 = extract<15:8>(v11571)
  t874 = extract<63:56>(v11925)
  t875 = extract<55:48>(v11925)
  t876 = extract<47:40>(v11925)
  t877 = extract<39:32>(v11925)
  t878 = extract<31:24>(v11925)
  t879 = extract<23:16>(v11925)
  t880 = extract<15:8>(v11925)
  t881 = extract<31:0>(v11944)
  t882 = (v11946 & 0xebab89)
  t883 = (v11949 + v11949)
  t884 = extract<31:0>((v11616 + v11966))
  t885 = (v11968 & 0x1ffffff)
  t886 = -(v11957)
  t887 = extract<31:0>((v11616 + v11982))
  t888 = (v11990 + 0x1ebab89)
  t889 = (v11993 & 0x1ffffff)
  t890 = (extract<31:0>(v12023) & 0xa5b06d)
  t891 = (v11973 - 0x1ebab89)
  t892 = (v12002 - v11973)
  t893 = (extract<31:0>(v12012) + extract<31:0>(v12053))
  t894 = extract<31:0>((v12073 + v12081))
  t895 = (v12083 - v12030)
  t896 = (v12088 - extract<31:0>(v12070))
  t897 = (v12083 & 0x1ffffff)
  t898 = (v12097 & 0x1ffffff)
  t899 = (extract<31:0>(v12149) & 0x3630)
  t900 = (v12122 - 0x52d836)
  t901 = (v12072 & 0x1ffffff)
  t902 = (extract<31:0>(v12195) & extract<31:0>(v12053))
  t903 = (v12197 | extract<31:0>(v12179))
  t904 = (v12030 + extract<31:0>(v12070))
  t905 = -(v12213)
  t906 = (v12222 & 0x1ffffff)
  t907 = (extract<31:0>(v12245) & extract<31:0>(v12070))
  t908 = (v12130 - v12122)
  t909 = (extract<31:0>(v12270) | v12247)
  t910 = (v12272 | v12156)
  t911 = (v12205 + extract<31:0>(v12142))
  t912 = (v12288 - v12280)
  t913 = (v12297 + 0x1b18)
  t914 = extract<63:56>(v12331)
  t915 = extract<55:48>(v12331)
  t916 = extract<47:40>(v12331)
  t917 = extract<39:32>(v12331)
  t918 = extract<31:24>(v12331)
  t919 = extract<23:16>(v12331)
  t920 = extract<15:8>(v12331)
  t921 = extract<63:56>(v12371)
  t922 = extract<55:48>(v12371)
  t923 = extract<47:40>(v12371)
  t924 = extract<39:32>(v12371)
  t925 = extract<31:24>(v12371)
  t926 = extract<23:16>(v12371)
  t927 = extract<15:8>(v12371)
  t928 = extract<63:56>(v12560)
  t929 = extract<55:48>(v12560)
  t930 = extract<47:40>(v12560)
  t931 = extract<39:32>(v12560)
  t932 = extract<31:24>(v12560)
  t933 = extract<23:16>(v12560)
  t934 = extract<15:8>(v12560)
  t935 = zext<?>(v8412)
  t936 = (v12735 - 0xdbba009a)
  t937 = (v12738 + 0x8b9db40f)
  t938 = extract<31:0>(v12756)
  t939 = (v12758 >> 0x1f)
  t940 = (v12761 * v12747)
  t941 = extract<31:0>((v12728 + v12877))
  t942 = (v12881 + 0x74624bf1)
  t943 = extract<63:56>(v12941)
  t944 = extract<55:48>(v12941)
  t945 = extract<47:40>(v12941)
  t946 = extract<39:32>(v12941)
  t947 = extract<31:24>(v12941)
  t948 = extract<23:16>(v12941)
  t949 = extract<15:8>(v12941)
  t950 = extract<63:56>(v13055)
  t951 = extract<55:48>(v13055)
  t952 = extract<47:40>(v13055)
  t953 = extract<39:32>(v13055)
  t954 = extract<31:24>(v13055)
  t955 = extract<23:16>(v13055)
  t956 = extract<15:8>(v13055)
  t957 = extract<63:56>(v13147)
  t958 = extract<55:48>(v13147)
  t959 = extract<47:40>(v13147)
  t960 = extract<39:32>(v13147)
  t961 = extract<31:24>(v13147)
  t962 = extract<23:16>(v13147)
  t963 = extract<15:8>(v13147)
  t964 = extract<63:56>(v13169)
  t965 = extract<55:48>(v13169)
  t966 = extract<47:40>(v13169)
  t967 = extract<39:32>(v13169)
  t968 = extract<31:24>(v13169)
  t969 = extract<23:16>(v13169)
  t970 = extract<15:8>(v13169)
  t971 = extract<31:0>(v13489)
  t972 = extract<63:56>(v13514)
  t973 = extract<55:48>(v13514)
  t974 = extract<47:40>(v13514)
  t975 = extract<39:32>(v13514)
  t976 = extract<31:24>(v13514)
  t977 = extract<23:16>(v13514)
  t978 = extract<15:8>(v13514)
  t979 = (v13499 & 0x1fffffff)
  t980 = extract<31:0>(v13575)
  t981 = -(v13556)
  t982 = (v13600 + extract<31:0>(v13626))
  t983 = (v13645 & 0x1fffffff)
  t984 = (v13645 - v13603)
  t985 = (v13664 - extract<31:0>(v13643))
  t986 = (0x1fffffff & v13673)
  t987 = -(v13656)
  t988 = (extract<31:0>(v13575) + extract<31:0>(v13626))
  t989 = (v13741 & 0x1fffffff)
  t990 = (v13682 - v13656)
  t991 = (v13603 + extract<31:0>(v13643))
  t992 = -(v13800)
  t993 = (v13809 & 0x1fffffff)
  t994 = ((extract<7:0>(v13706) + (((((~(v13620) & ~(v13624)) == 1) ? 0x1 : 0x0) & ((v13755 == 1) ? 0x1 : 0x0)) | (((~(v13733) & ~(v13737)) == 1) ? 0x1 : 0x0))) - ((((((~(v13637) & ~(v13641)) == 1) ? 0x1 : 0x0) & ((v13823 == 1) ? 0x1 : 0x0)) | (((~(v13775) & ~(v13779)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13706)))
  t995 = zext<?>(v13882)
  t996 = extract<31:0>(v13960)
  t997 = (extract<31:0>(v13960) + zext<?>(v13988))
  t998 = (v13951 - v14003)
  t999 = (v13994 - (v13978 + zext<?>(v14012)))
  t1000 = extract<31:0>(v14139)
  t1001 = (extract<31:0>(v14139) + zext<?>(v14158))
  t1002 = (v14125 - v14173)
  t1003 = (v14164 - (v14148 + zext<?>(v14182)))
  t1004 = extract<63:56>(v14299)
  t1005 = extract<55:48>(v14299)
  t1006 = extract<47:40>(v14299)
  t1007 = extract<39:32>(v14299)
  t1008 = extract<31:24>(v14299)
  t1009 = extract<23:16>(v14299)
  t1010 = extract<15:8>(v14299)
  t1011 = extract<7:0>(v14378)
  t1012 = zext<?>(v14380)
  t1013 = extract<31:0>(v14486)
  t1014 = extract<63:56>(v14829)
  t1015 = extract<55:48>(v14829)
  t1016 = extract<47:40>(v14829)
  t1017 = extract<39:32>(v14829)
  t1018 = extract<31:24>(v14829)
  t1019 = extract<23:16>(v14829)
  t1020 = extract<15:8>(v14829)
  t1021 = extract<63:56>(v14842)
  t1022 = extract<55:48>(v14842)
  t1023 = extract<47:40>(v14842)
  t1024 = extract<39:32>(v14842)
  t1025 = extract<31:24>(v14842)
  t1026 = extract<23:16>(v14842)
  t1027 = extract<15:8>(v14842)
  t1028 = extract<63:56>(v14855)
  t1029 = extract<55:48>(v14855)
  t1030 = extract<47:40>(v14855)
  t1031 = extract<39:32>(v14855)
  t1032 = extract<31:24>(v14855)
  t1033 = extract<23:16>(v14855)
  t1034 = extract<15:8>(v14855)
  t1035 = extract<63:56>(v14868)
  t1036 = extract<55:48>(v14868)
  t1037 = extract<47:40>(v14868)
  t1038 = extract<39:32>(v14868)
  t1039 = extract<31:24>(v14868)
  t1040 = extract<23:16>(v14868)
  t1041 = extract<15:8>(v14868)
  t1042 = extract<63:56>(v14881)
  t1043 = extract<55:48>(v14881)
  t1044 = extract<47:40>(v14881)
  t1045 = extract<39:32>(v14881)
  t1046 = extract<31:24>(v14881)
  t1047 = extract<23:16>(v14881)
  t1048 = extract<15:8>(v14881)
  t1049 = extract<63:56>(v14894)
  t1050 = extract<55:48>(v14894)
  t1051 = extract<47:40>(v14894)
  t1052 = extract<39:32>(v14894)
  t1053 = extract<31:24>(v14894)
  t1054 = extract<23:16>(v14894)
  t1055 = extract<15:8>(v14894)
  t1056 = extract<63:56>(v14920)
  t1057 = extract<55:48>(v14920)
  t1058 = extract<47:40>(v14920)
  t1059 = extract<39:32>(v14920)
  t1060 = extract<31:24>(v14920)
  t1061 = extract<23:16>(v14920)
  t1062 = extract<15:8>(v14920)
  t1063 = extract<63:56>(v14579)
  t1064 = extract<55:48>(v14579)
  t1065 = extract<47:40>(v14579)
  t1066 = extract<39:32>(v14579)
  t1067 = extract<31:24>(v14579)
  t1068 = extract<23:16>(v14579)
  t1069 = extract<15:8>(v14579)
  t1070 = extract<63:56>(v14737)
  t1071 = extract<55:48>(v14737)
  t1072 = extract<47:40>(v14737)
  t1073 = extract<39:32>(v14737)
  t1074 = extract<31:24>(v14737)
  t1075 = extract<23:16>(v14737)
  t1076 = extract<15:8>(v14737)
  t1077 = extract<63:56>(v14763)
  t1078 = extract<55:48>(v14763)
  t1079 = extract<47:40>(v14763)
  t1080 = extract<39:32>(v14763)
  t1081 = extract<31:24>(v14763)
  t1082 = extract<23:16>(v14763)
  t1083 = extract<15:8>(v14763)
  t1084 = extract<63:56>(v14783)
  t1085 = extract<55:48>(v14783)
  t1086 = extract<47:40>(v14783)
  t1087 = extract<39:32>(v14783)
  t1088 = extract<31:24>(v14783)
  t1089 = extract<23:16>(v14783)
  t1090 = extract<15:8>(v14783)
  t1091 = extract<63:56>(v15147)
  t1092 = extract<55:48>(v15147)
  t1093 = extract<47:40>(v15147)
  t1094 = extract<39:32>(v15147)
  t1095 = extract<31:24>(v15147)
  t1096 = extract<23:16>(v15147)
  t1097 = extract<15:8>(v15147)
  t1098 = extract<63:56>(v15449)
  t1099 = extract<55:48>(v15449)
  t1100 = extract<47:40>(v15449)
  t1101 = extract<39:32>(v15449)
  t1102 = extract<31:24>(v15449)
  t1103 = extract<23:16>(v15449)
  t1104 = extract<15:8>(v15449)
  t1105 = extract<63:56>(v15457)
  t1106 = extract<55:48>(v15457)
  t1107 = extract<47:40>(v15457)
  t1108 = extract<39:32>(v15457)
  t1109 = extract<31:24>(v15457)
  t1110 = extract<23:16>(v15457)
  t1111 = extract<15:8>(v15457)
  t1112 = extract<63:56>(v15489)
  t1113 = extract<55:48>(v15489)
  t1114 = extract<47:40>(v15489)
  t1115 = extract<39:32>(v15489)
  t1116 = extract<31:24>(v15489)
  t1117 = extract<23:16>(v15489)
  t1118 = extract<15:8>(v15489)
  t1119 = extract<63:56>(v15487)
  t1120 = extract<55:48>(v15487)
  t1121 = extract<47:40>(v15487)
  t1122 = extract<39:32>(v15487)
  t1123 = extract<31:24>(v15487)
  t1124 = extract<23:16>(v15487)
  t1125 = extract<15:8>(v15487)
  t1126 = extract<7:0>(v15635)
  t1127 = (0x2 * extract<7:0>(v15635))
  t1128 = (0x3 * extract<7:0>(v15635))
  t1129 = (0x4 * extract<7:0>(v15635))
  t1130 = (0x5 * extract<7:0>(v15635))
  t1131 = (0x6 * extract<7:0>(v15635))
  t1132 = (0x7 * extract<7:0>(v15635))
  t1133 = (0x8 * extract<7:0>(v15635))
  t1134 = (0x9 * extract<7:0>(v15635))
  t1135 = (0xa * extract<7:0>(v15635))
  t1136 = (0xb * extract<7:0>(v15635))
  t1137 = (0xc * extract<7:0>(v15635))
  t1138 = (0xd * extract<7:0>(v15635))
  t1139 = (0xe * extract<7:0>(v15635))
  t1140 = (0xf * extract<7:0>(v15635))
  t1141 = (0x10 * extract<7:0>(v15635))
  t1142 = (0x11 * extract<7:0>(v15635))
  t1143 = (0x12 * extract<7:0>(v15635))
  t1144 = (0x13 * extract<7:0>(v15635))
  t1145 = (0x14 * extract<7:0>(v15635))
  t1146 = (0x15 * extract<7:0>(v15635))
  t1147 = (0x16 * extract<7:0>(v15635))
  t1148 = (0x17 * extract<7:0>(v15635))
  t1149 = (0x18 * extract<7:0>(v15635))
  t1150 = (0x19 * extract<7:0>(v15635))
  t1151 = (0x1a * extract<7:0>(v15635))
  t1152 = (0x1b * extract<7:0>(v15635))
  t1153 = (0x1c * extract<7:0>(v15635))
  t1154 = (0x1d * extract<7:0>(v15635))
  t1155 = (0x1e * extract<7:0>(v15635))
  t1156 = (0x1f * extract<7:0>(v15635))
  t1157 = (0x20 * extract<7:0>(v15635))
  t1158 = (0x21 * extract<7:0>(v15635))
  t1159 = (0x22 * extract<7:0>(v15635))
  t1160 = (0x23 * extract<7:0>(v15635))
  t1161 = (0x24 * extract<7:0>(v15635))
  t1162 = (0x25 * extract<7:0>(v15635))
  t1163 = (0x26 * extract<7:0>(v15635))
  t1164 = (0x27 * extract<7:0>(v15635))
  t1165 = (0x28 * extract<7:0>(v15635))
  t1166 = (0x29 * extract<7:0>(v15635))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416f4c4f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fcd614: mov rbp, rsp
    rbp = v2783;

    // 0x140fcd61e: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140fcd626: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x140fcd665: mov rdi, rsi
    rdi = v2865;

    // 0x140fcd683: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140fcd69e: mov r14, rsi
    r14 = v2929;

    // 0x140fcd6af: mov r15, r11
    r15 = v2944;

    // 0x140fcd6b5: mov rax, r15
    rax = v2948;

    // 0x140fcd6c8: or r14, rdi
    r14 = v2931;

    // 0x140fcd6cf: imul rcx, r14
    rcx = v2968;

    // 0x140fcd6d6: mov rdi, rdx
    rdi = v2805;

    // 0x140fcd6f7: mov rsi, r13
    rsi = v2910;

    // 0x140fcd6fa: xor rsi, rdx
    rsi = v3036;

    // 0x140fcd701: mov rcx, rsi
    rcx = v3047;

    // 0x140fcd708: mov r14, rsi
    r14 = v3047;

    // 0x140fcd71f: mov rbx, rdi
    rbx = v3006;

    // 0x140fcd73a: mov rdi, r13
    rdi = v2910;

    // 0x140fcd73d: xor rdi, rsi
    rdi = v3118;

    // 0x140fcd744: mov rcx, rdi
    rcx = v3129;

    // 0x140fcd74b: mov rax, rdi
    rax = v3129;

    // 0x140fcd75f: mov r9, r13
    r9 = v2910;

    // 0x140fcd769: xor r9, r8
    r9 = v3158;

    // 0x140fcd770: mov rcx, r9
    rcx = v3180;

    // 0x140fcd777: mov rdx, r9
    rdx = v3180;

    // 0x140fcd799: mov rdi, r13
    rdi = v2910;

    // 0x140fcd79c: xor rdi, rsi
    rdi = v3231;

    // 0x140fcd7a3: mov rcx, rdi
    rcx = v3242;

    // 0x140fcd7aa: mov r8, rdi
    r8 = v3242;

    // 0x140fcd826: mov rdi, rbx
    rdi = v3086;

    // 0x140fcd850: mov r8, qword ptr [rbp - 8]
    r8 = v2897;

    // 0x140fcd868: sub rax, rcx
    rax = v3497;

    // 0x140fcd878: mov r9, qword ptr [rbp - 0x28]
    r9 = v2865;

    // 0x140fcd880: add r14, rcx
    r14 = v3484;

    // 0x140fcd883: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140fcd896: mov rdx, rsi
    rdx = v3427;

    // 0x140fcd8b6: sub rcx, rax
    rcx = t1;

    // 0x140fcd8c0: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140fcd8c8: add rax, rcx
    rax = t2;

    // 0x140fcd8cf: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140fcd8e1: mov rax, rcx
    rax = v3635;

    // 0x140fcd8eb: imul rax, rdx
    rax = t3;

    // 0x140fcd8ef: add rax, qword ptr [r12 + 0x198]
    rax = t4;

    // 0x140fcd90c: add rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140fcd93e: sub rax, rcx
    rax = t5;

    // 0x140fcd94b: add r13, rax
    r13 = t6;

    // 0x140fcd976: imul rax, qword ptr [rbp - 0x10]
    rax = v3798;

    // 0x140fcd994: mov rax, qword ptr [rbp - 0x68]
    rax = v2835;

    // 0x140fcd998: or rax, rdx
    rax = v3858;

    // 0x140fcd99b: imul rax, r11
    rax = v3850;

    // 0x140fcd9d7: sub rax, rcx
    rax = v3918;

    // 0x140fcd9eb: mov r12, r9
    r12 = v3523;

    // 0x140fcd9ee: add r15, rcx
    r15 = v3926;

    // 0x140fcd9f6: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2910;

    // 0x140fcd9fd: mov rax, r11
    rax = v3964;

    // 0x140fcda03: mov rcx, r11
    rcx = v3964;

    // 0x140fcda14: mov rsi, rdx
    rsi = v3991;

    // 0x140fcda26: add rsi, rdi
    rsi = v4004;

    // 0x140fcda30: mov rdi, r10
    rdi = v4027;

    // 0x140fcda37: add rdi, rsi
    rdi = v4019;

    // 0x140fcda42: add rbx, rbx
    rbx = v4050;

    // 0x140fcda4f: lea r9, [rdi + r8]
    r9 = v4065;

    // 0x140fcda53: mov r8, r9
    r8 = v4067;

    // 0x140fcda56: sub r9, rbx
    r9 = v4067;

    // 0x140fcda80: lea rax, [r14 + rbp]
    rax = v2795;

    // 0x140fcda91: mov rax, qword ptr [rbp - 0x18]
    rax = v3717;

    // 0x140fcda9d: add r13, qword ptr [rbp - 0xd0]
    r13 = v3635;

    // 0x140fcdaa8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x140fcdab2: lea rdx, [r15 + rbp]
    rdx = v2795;

    // 0x140fcdaec: mov r8, rbx
    r8 = v4267;

    // 0x140fcdafc: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x140fcdb03: mov r11, qword ptr [rdx]
    r11 = v2710;

    // 0x140fcdb0a: mov r11, qword ptr [rdx + 0x30]
    r11 = v2050;

    // 0x140fcdb15: mov r11, qword ptr [rdx + 0x50]
    r11 = v2054;

    // 0x140fcdb1d: mov r11, qword ptr [rdx + 0xe8]
    r11 = v2051;

    // 0x140fcdb2b: mov r11, qword ptr [rdx + 0xf8]
    r11 = v2053;

    // 0x140fcdb39: mov r11, qword ptr [rdx + 0x158]
    r11 = v2059;

    // 0x140fcdb40: mov rdx, qword ptr [rdx + 0x170]
    rdx = v2049;

    // 0x140fcdb58: mov r13, qword ptr [rbp - 0x30]
    r13 = v3008;

    // 0x140fcdb5c: mov r12, qword ptr [rbp - 0x38]
    r12 = v3088;

    // 0x140fcdb6a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4152;

    // 0x140fcdb6e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4189;

    // 0x140fcdb83: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4276;

    // 0x140fcdbb4: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3818;

    // 0x140fcdbcc: mov rax, qword ptr [rbp - 0x60]
    rax = v3837;

    // 0x140fcdbd0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3867;

    // 0x140fcdbd7: mov r13, qword ptr [rcx + rax]
    r13 = t7;

    // 0x140fcdbdb: mov rax, r13
    rax = v4550;

    // 0x140fcdbde: sub rax, r8
    rax = t8;

    // 0x140fcdbe8: mov r12, qword ptr [rbp - 0x28]
    r12 = v2865;

    // 0x140fcdbfa: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2910;

    // 0x140fcdc01: xor rsi, rdx
    rsi = v4579;

    // 0x140fcdc08: mov rcx, rsi
    rcx = v4590;

    // 0x140fcdc0f: mov rdi, rsi
    rdi = v4590;

    // 0x140fcdc19: add rax, r8
    rax = v4539;

    // 0x140fcdc1c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4227;

    // 0x140fcdc38: mov rsi, r11
    rsi = v4387;

    // 0x140fcdc3b: xor rsi, rdx
    rsi = t9;

    // 0x140fcdc3e: imul rsi, rdx
    rsi = t10;

    // 0x140fcdc42: mov rcx, rsi
    rcx = v4662;

    // 0x140fcdc45: shr rcx, 0x3c
    rcx = t11;

    // 0x140fcdc49: mov rax, rsi
    rax = v4662;

    // 0x140fcdc4c: shr rax, 0x20
    rax = t12;

    // 0x140fcdc50: shr rax, cl
    rax = t13;

    // 0x140fcdc57: mov r8, rdi
    r8 = v4691;

    // 0x140fcdc61: xor rax, rsi
    rax = t14;

    // 0x140fcdc64: imul rax, rdx
    rax = t15;

    // 0x140fcdc72: mov rsi, r11
    rsi = v4387;

    // 0x140fcdc75: xor rsi, rdx
    rsi = t16;

    // 0x140fcdc78: imul rsi, rdx
    rsi = t17;

    // 0x140fcdc7c: mov rcx, rsi
    rcx = v4733;

    // 0x140fcdc7f: shr rcx, 0x3c
    rcx = t18;

    // 0x140fcdc83: mov rdi, rsi
    rdi = v4733;

    // 0x140fcdc86: shr rdi, 0x20
    rdi = t19;

    // 0x140fcdc8a: shr rdi, cl
    rdi = t20;

    // 0x140fcdc8d: xor rdi, rsi
    rdi = t21;

    // 0x140fcdc90: imul rdi, rdx
    rdi = t22;

    // 0x140fcdc94: xor rdi, rax
    rdi = t23;

    // 0x140fcdca1: xor rcx, rdi
    rcx = t24;

    // 0x140fcdca4: mov r9, rcx
    r9 = v4782;

    // 0x140fcdcb5: mov rsi, r11
    rsi = v4387;

    // 0x140fcdcb8: xor rsi, rdx
    rsi = t25;

    // 0x140fcdcbb: imul rsi, rdx
    rsi = t26;

    // 0x140fcdcbf: mov rcx, rsi
    rcx = v4813;

    // 0x140fcdcc2: shr rcx, 0x3c
    rcx = t27;

    // 0x140fcdcc6: mov rdi, rsi
    rdi = v4813;

    // 0x140fcdcc9: shr rdi, 0x20
    rdi = t28;

    // 0x140fcdccd: shr rdi, cl
    rdi = t29;

    // 0x140fcdcd0: xor rdi, rsi
    rdi = t30;

    // 0x140fcdcd3: imul rdi, rdx
    rdi = t31;

    // 0x140fcdcd7: xor rdi, rax
    rdi = t32;

    // 0x140fcdce4: xor rcx, rdi
    rcx = t33;

    // 0x140fcdce7: mov rdi, rcx
    rdi = v4862;

    // 0x140fcdd03: mov r10, qword ptr [rbp - 0x20]
    r10 = v2807;

    // 0x140fcdd0a: mov r14, qword ptr [rbp - 8]
    r14 = v2897;

    // 0x140fcdd1f: sub rdx, rsi
    rdx = v4920;

    // 0x140fcdd26: mov rcx, r9
    rcx = v4789;

    // 0x140fcdd29: or rcx, rdi
    rcx = t34;

    // 0x140fcdd2c: sete bl
    rbx = t35;

    // 0x140fcdd39: mov r8, r11
    r8 = v4387;

    // 0x140fcdd3c: xor r8, rdi
    r8 = t36;

    // 0x140fcdd3f: imul r8, rdi
    r8 = t37;

    // 0x140fcdd43: mov rcx, r8
    rcx = v4956;

    // 0x140fcdd46: shr rcx, 0x3c
    rcx = t38;

    // 0x140fcdd4a: mov r9, r8
    r9 = v4956;

    // 0x140fcdd4d: shr r9, 0x20
    r9 = t39;

    // 0x140fcdd51: shr r9, cl
    r9 = t40;

    // 0x140fcdd54: xor r9, r8
    r9 = t41;

    // 0x140fcdd57: imul r9, rdi
    r9 = t42;

    // 0x140fcdd5b: mov rdi, r14
    rdi = v4900;

    // 0x140fcdd61: xor r9, rax
    r9 = t43;

    // 0x140fcdd70: xor r8, r9
    r8 = t44;

    // 0x140fcdd77: sete cl
    rcx = t45;

    // 0x140fcdd7a: mov r15, rcx
    r15 = v5039;

    // 0x140fcdd8b: xor r11, r8
    r11 = t46;

    // 0x140fcdd8e: imul r11, r8
    r11 = t47;

    // 0x140fcdd92: mov rcx, r11
    rcx = v5054;

    // 0x140fcdd95: shr rcx, 0x3c
    rcx = t48;

    // 0x140fcdd99: mov r9, r11
    r9 = v5054;

    // 0x140fcdd9c: shr r9, 0x20
    r9 = t49;

    // 0x140fcdda0: shr r9, cl
    r9 = t50;

    // 0x140fcdda6: xor r9, r11
    r9 = t51;

    // 0x140fcdda9: imul r9, r8
    r9 = t52;

    // 0x140fcddad: xor r9, rax
    r9 = t53;

    // 0x140fcddb7: add rdx, rsi
    rdx = v4892;

    // 0x140fcddba: mov rcx, r9
    rcx = v5101;

    // 0x140fcddbd: sub rcx, rdx
    rcx = v5127;

    // 0x140fcddca: add rax, rcx
    rax = t54;

    // 0x140fcddd1: add rax, rdx
    rax = v5119;

    // 0x140fcddde: mov rdi, r13
    rdi = v4550;

    // 0x140fcdde1: xor rdi, rdx
    rdi = t55;

    // 0x140fcdde4: imul rdi, rdx
    rdi = t56;

    // 0x140fcdde8: mov rcx, rdi
    rcx = v5170;

    // 0x140fcddeb: shr rcx, 0x3c
    rcx = t57;

    // 0x140fcddef: mov rsi, rdi
    rsi = v5170;

    // 0x140fcddf2: shr rsi, 0x20
    rsi = t58;

    // 0x140fcddf6: shr rsi, cl
    rsi = t59;

    // 0x140fcddf9: xor rsi, rdi
    rsi = t60;

    // 0x140fcde06: mov r9, r13
    r9 = v4550;

    // 0x140fcde09: xor r9, r8
    r9 = t61;

    // 0x140fcde0c: imul r9, r8
    r9 = t62;

    // 0x140fcde10: mov rcx, r9
    rcx = v5217;

    // 0x140fcde13: shr rcx, 0x3c
    rcx = t63;

    // 0x140fcde17: mov rdi, r9
    rdi = v5217;

    // 0x140fcde1a: shr rdi, 0x20
    rdi = t64;

    // 0x140fcde1e: shr rdi, cl
    rdi = t65;

    // 0x140fcde21: imul rsi, rdx
    rsi = t66;

    // 0x140fcde25: xor rdi, r9
    rdi = t67;

    // 0x140fcde28: imul rdi, r8
    rdi = t68;

    // 0x140fcde2c: xor rdi, rsi
    rdi = t69;

    // 0x140fcde39: mov r8, r13
    r8 = v4550;

    // 0x140fcde3c: xor r8, rdx
    r8 = t70;

    // 0x140fcde3f: imul r8, rdx
    r8 = t71;

    // 0x140fcde43: mov rcx, r8
    rcx = v5279;

    // 0x140fcde46: shr rcx, 0x3c
    rcx = t72;

    // 0x140fcde4a: mov r9, r8
    r9 = v5279;

    // 0x140fcde4d: shr r9, 0x20
    r9 = t73;

    // 0x140fcde51: shr r9, cl
    r9 = t74;

    // 0x140fcde5e: xor rcx, rdi
    rcx = t75;

    // 0x140fcde61: xor r9, r8
    r9 = t76;

    // 0x140fcde64: imul r9, rdx
    r9 = t77;

    // 0x140fcde68: xor r9, rsi
    r9 = t78;

    // 0x140fcde75: xor rdi, r9
    rdi = t79;

    // 0x140fcde7b: mov r14, r10
    r14 = v4896;

    // 0x140fcde7e: mov r8, r12
    r8 = v4573;

    // 0x140fcde8e: sub rdx, rax
    rdx = v5357;

    // 0x140fcde9d: or rdi, rcx
    rdi = t80;

    // 0x140fcdea0: sete bl
    rbx = t81;

    // 0x140fcdeb0: mov r8, r13
    r8 = v4550;

    // 0x140fcdeb3: xor r8, rdi
    r8 = t82;

    // 0x140fcdeb6: imul r8, rdi
    r8 = t83;

    // 0x140fcdeba: mov rcx, r8
    rcx = v5411;

    // 0x140fcdebd: shr rcx, 0x3c
    rcx = t84;

    // 0x140fcdec1: mov r9, r8
    r9 = v5411;

    // 0x140fcdec4: shr r9, 0x20
    r9 = t85;

    // 0x140fcdec8: shr r9, cl
    r9 = t86;

    // 0x140fcdecb: xor r9, r8
    r9 = t87;

    // 0x140fcdece: imul r9, rdi
    r9 = t88;

    // 0x140fcded2: xor r9, rsi
    r9 = t89;

    // 0x140fcdee7: sete dil
    rdi = t90;

    // 0x140fcdef0: mov rbx, rdi
    rbx = v5474;

    // 0x140fcdefd: xor r13, rdi
    r13 = t91;

    // 0x140fcdf00: imul r13, rdi
    r13 = t92;

    // 0x140fcdf04: mov rcx, r13
    rcx = v5492;

    // 0x140fcdf07: shr rcx, 0x3c
    rcx = t93;

    // 0x140fcdf0b: mov r8, r13
    r8 = v5492;

    // 0x140fcdf0e: shr r8, 0x20
    r8 = t94;

    // 0x140fcdf12: shr r8, cl
    r8 = t95;

    // 0x140fcdf15: xor r8, r13
    r8 = t96;

    // 0x140fcdf18: imul r8, rdi
    r8 = t97;

    // 0x140fcdf1c: xor r8, rsi
    r8 = t98;

    // 0x140fcdf1f: sub r8, rax
    r8 = v5532;

    // 0x140fcdf22: sub r8, rdx
    r8 = v5539;

    // 0x140fcdf2f: add rsi, r8
    rsi = t99;

    // 0x140fcdf3c: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4389;

    // 0x140fcdf43: mov r9, r13
    r9 = v5567;

    // 0x140fcdf46: xor r9, rdi
    r9 = t100;

    // 0x140fcdf49: imul r9, rdi
    r9 = t101;

    // 0x140fcdf4d: mov rcx, r9
    rcx = v5578;

    // 0x140fcdf50: shr rcx, 0x3c
    rcx = t102;

    // 0x140fcdf54: mov r8, r9
    r8 = v5578;

    // 0x140fcdf57: shr r8, 0x20
    r8 = t103;

    // 0x140fcdf5b: shr r8, cl
    r8 = t104;

    // 0x140fcdf5e: xor r8, r9
    r8 = t105;

    // 0x140fcdf6b: mov r11, r13
    r11 = v5567;

    // 0x140fcdf6e: xor r11, r10
    r11 = t106;

    // 0x140fcdf71: imul r11, r10
    r11 = t107;

    // 0x140fcdf75: mov rcx, r11
    rcx = v5625;

    // 0x140fcdf78: shr rcx, 0x3c
    rcx = t108;

    // 0x140fcdf7c: mov r9, r11
    r9 = v5625;

    // 0x140fcdf7f: shr r9, 0x20
    r9 = t109;

    // 0x140fcdf83: shr r9, cl
    r9 = t110;

    // 0x140fcdf86: imul r8, rdi
    r8 = t111;

    // 0x140fcdf8a: xor r9, r11
    r9 = t112;

    // 0x140fcdf8d: imul r9, r10
    r9 = t113;

    // 0x140fcdf91: xor r9, r8
    r9 = t114;

    // 0x140fcdf9e: mov r10, r13
    r10 = v5567;

    // 0x140fcdfa1: mov r12, r13
    r12 = v5567;

    // 0x140fcdfa4: xor r10, rdi
    r10 = t115;

    // 0x140fcdfa7: imul r10, rdi
    r10 = t116;

    // 0x140fcdfab: mov rcx, r10
    rcx = v5689;

    // 0x140fcdfae: shr rcx, 0x3c
    rcx = t117;

    // 0x140fcdfb2: mov r11, r10
    r11 = v5689;

    // 0x140fcdfb5: shr r11, 0x20
    r11 = t118;

    // 0x140fcdfb9: shr r11, cl
    r11 = t119;

    // 0x140fcdfc6: xor rcx, r9
    rcx = t120;

    // 0x140fcdfc9: xor r11, r10
    r11 = t121;

    // 0x140fcdfcc: imul r11, rdi
    r11 = t122;

    // 0x140fcdfd0: xor r11, r8
    r11 = t123;

    // 0x140fcdfdd: xor r10, r11
    r10 = t124;

    // 0x140fcdfe4: mov r13, rbx
    r13 = v5481;

    // 0x140fcdff1: mov r14, qword ptr [rbp - 0x18]
    r14 = v3717;

    // 0x140fcdffc: add rdi, rax
    rdi = v5151;

    // 0x140fce009: sub r9, rdi
    r9 = v5792;

    // 0x140fce018: or r10, rcx
    r10 = t125;

    // 0x140fce01b: sete bl
    rbx = t126;

    // 0x140fce02b: mov r11, r12
    r11 = v5680;

    // 0x140fce02e: xor r11, r10
    r11 = t127;

    // 0x140fce031: imul r11, r10
    r11 = t128;

    // 0x140fce035: mov rcx, r11
    rcx = v5846;

    // 0x140fce038: shr rcx, 0x3c
    rcx = t129;

    // 0x140fce03c: mov r14, r11
    r14 = v5846;

    // 0x140fce03f: shr r14, 0x20
    r14 = t130;

    // 0x140fce043: shr r14, cl
    r14 = t131;

    // 0x140fce046: xor r14, r11
    r14 = t132;

    // 0x140fce049: imul r14, r10
    r14 = t133;

    // 0x140fce04d: xor r14, r8
    r14 = t134;

    // 0x140fce063: sete r10b
    r10 = t135;

    // 0x140fce06d: mov r14, r10
    r14 = v5909;

    // 0x140fce07a: mov r11, r12
    r11 = v5680;

    // 0x140fce07d: xor r11, r10
    r11 = t136;

    // 0x140fce080: imul r11, r10
    r11 = t137;

    // 0x140fce084: mov rcx, r11
    rcx = v5929;

    // 0x140fce087: shr rcx, 0x3c
    rcx = t138;

    // 0x140fce08b: mov rbx, r11
    rbx = v5929;

    // 0x140fce08e: shr rbx, 0x20
    rbx = t139;

    // 0x140fce092: shr rbx, cl
    rbx = t140;

    // 0x140fce095: xor rbx, r11
    rbx = t141;

    // 0x140fce098: imul rbx, r10
    rbx = t142;

    // 0x140fce09c: xor rbx, r8
    rbx = t143;

    // 0x140fce09f: sub rbx, rax
    rbx = v5969;

    // 0x140fce0a2: sub rbx, rdx
    rbx = v5976;

    // 0x140fce0a5: sub rbx, rsi
    rbx = v5984;

    // 0x140fce0a8: sub rbx, r9
    rbx = v5992;

    // 0x140fce0b5: add rax, rbx
    rax = t144;

    // 0x140fce0b8: add rdi, qword ptr [rbp - 0x10]
    rdi = v4322;

    // 0x140fce0bc: add rdi, r9
    rdi = v6018;

    // 0x140fce0d7: add rcx, rax
    rcx = v6036;

    // 0x140fce0f0: add r8, qword ptr [rbp - 0x110]
    r8 = v3537;

    // 0x140fce0f7: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3595;

    // 0x140fce0fe: add rcx, qword ptr [rbp - 0x58]
    rcx = t145;

    // 0x140fce102: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4902;

    // 0x140fce10a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3580;

    // 0x140fce10e: sub rdx, rcx
    rdx = v6108;

    // 0x140fce111: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3616;

    // 0x140fce115: sub rsi, rcx
    rsi = v6118;

    // 0x140fce118: add r8, rcx
    r8 = v6084;

    // 0x140fce11f: mov rcx, r15
    rcx = v5083;

    // 0x140fce126: sub rsi, rcx
    rsi = v6120;

    // 0x140fce129: sub rdx, rcx
    rdx = v6110;

    // 0x140fce12c: add r8, rcx
    r8 = v6128;

    // 0x140fce134: sub rdx, rsi
    rdx = v6161;

    // 0x140fce137: add r8, rsi
    r8 = v6169;

    // 0x140fce13a: or r13, r14
    r13 = v5916;

    // 0x140fce141: or r13, qword ptr [rbp - 8]
    r13 = v5802;

    // 0x140fce149: mov rbx, r13
    rbx = v6215;

    // 0x140fce14c: add r8, rdx
    r8 = v6189;

    // 0x140fce159: mov r14, qword ptr [rbp - 0x20]
    r14 = v2807;

    // 0x140fce16d: mov r9, r13
    r9 = v6249;

    // 0x140fce170: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4335;

    // 0x140fce177: sub r9, r10
    r9 = t146;

    // 0x140fce17a: mov rcx, r15
    rcx = v5083;

    // 0x140fce17d: or rcx, rdi
    rcx = v6102;

    // 0x140fce195: mov rcx, r14
    rcx = v6238;

    // 0x140fce1a2: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3086;

    // 0x140fce1af: mov rdi, rsi
    rdi = v6316;

    // 0x140fce1b2: sub rdi, r10
    rdi = t147;

    // 0x140fce1b5: sub rdi, r9
    rdi = v6326;

    // 0x140fce1b8: mov r15, qword ptr [rbp - 0x30]
    r15 = v5367;

    // 0x140fce1c0: add rdi, r9
    rdi = v6289;

    // 0x140fce1c3: add r10, rdi
    r10 = v6259;

    // 0x140fce1cd: mov rdx, rbx
    rdx = v6226;

    // 0x140fce1d4: add rdi, r10
    rdi = v6356;

    // 0x140fce1d7: mov r9, qword ptr [rbp - 0x60]
    r9 = v3837;

    // 0x140fce1eb: mov rax, qword ptr [rbp - 0x70]
    rax = v5021;

    // 0x140fce1ef: or rax, qword ptr [rbp - 0x78]
    rax = t148;

    // 0x140fce1f7: or rdx, r15
    rdx = v6342;

    // 0x140fce206: mov r9, qword ptr [rbp - 0x120]
    r9 = v2929;

    // 0x140fce20d: mov rcx, r9
    rcx = v6457;

    // 0x140fce210: or rcx, r10
    rcx = v6459;

    // 0x140fce213: or rax, qword ptr [rbp - 0x80]
    rax = t149;

    // 0x140fce217: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2673;

    // 0x140fce21e: mov r15, qword ptr [rbp - 0x28]
    r15 = v6059;

    // 0x140fce22d: setne al
    rax = t150;

    // 0x140fce230: mov rdi, r9
    rdi = v6457;

    // 0x140fce233: or dil, al
    rdi = t151;

    // 0x140fce236: movzx eax, dil
    rax = t152;

    // 0x140fce23c: mov r8, rcx
    r8 = v6461;

    // 0x140fce23f: and edi, eax
    rdi = t153;

    // 0x140fce241: or rdi, rdx
    rdi = v6532;

    // 0x140fce244: imul rdi, r11
    rdi = t154;

    // 0x140fce248: add rdi, r13
    rdi = t155;

    // 0x140fce24f: mov rax, qword ptr [rbp - 0x58]
    rax = v4348;

    // 0x140fce253: sub rax, r14
    rax = t156;

    // 0x140fce256: sub rax, r12
    rax = t157;

    // 0x140fce259: mov rdx, rax
    rdx = v6579;

    // 0x140fce266: add rax, rdx
    rax = t158;

    // 0x140fce269: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2835;

    // 0x140fce26d: or rdx, r10
    rdx = v6599;

    // 0x140fce270: or rdx, qword ptr [rbp - 8]
    rdx = v6601;

    // 0x140fce274: or rdx, qword ptr [rbp - 0x18]
    rdx = v6608;

    // 0x140fce278: imul rdx, rax
    rdx = v6591;

    // 0x140fce27c: add rdx, rsi
    rdx = t159;

    // 0x140fce28d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x140fce294: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4361;

    // 0x140fce29b: sub rax, rbx
    rax = t160;

    // 0x140fce2a8: add r15, rax
    r15 = t161;

    // 0x140fce2bd: sub rax, rbx
    rax = t162;

    // 0x140fce2c0: sub rax, r15
    rax = v6689;

    // 0x140fce2cd: add rsi, rax
    rsi = t163;

    // 0x140fce2dd: mov rax, qword ptr [rbp - 0xb8]
    rax = v4389;

    // 0x140fce2e4: sub rax, rdx
    rax = t164;

    // 0x140fce2e7: mov r9, rdx
    r9 = v6717;

    // 0x140fce2f8: add rdi, rax
    rdi = t165;

    // 0x140fce308: mov rcx, r8
    rcx = v6529;

    // 0x140fce30b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5083;

    // 0x140fce30f: or rcx, rdx
    rcx = v6766;

    // 0x140fce312: imul rcx, rdi
    rcx = v6749;

    // 0x140fce31d: sub rax, rcx
    rax = t166;

    // 0x140fce32a: add rcx, rax
    rcx = t167;

    // 0x140fce32d: mov r14, qword ptr [rbp - 0x30]
    r14 = v5367;

    // 0x140fce347: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3427;

    // 0x140fce35c: add r10, r9
    r10 = v6847;

    // 0x140fce35f: mov rax, qword ptr [rbp - 0x50]
    rax = v4902;

    // 0x140fce367: sub r9, r10
    r9 = v6843;

    // 0x140fce374: add r13, r9
    r13 = v6871;

    // 0x140fce37b: sub r9, r13
    r9 = v6863;

    // 0x140fce388: add r11, r9
    r11 = v6893;

    // 0x140fce38f: or r14, rax
    r14 = v6857;

    // 0x140fce392: mov rax, qword ptr [rbp - 0xb0]
    rax = v3398;

    // 0x140fce399: mov r12, rax
    r12 = v6914;

    // 0x140fce39c: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3369;

    // 0x140fce3a6: or rax, rdx
    rax = v6914;

    // 0x140fce3ac: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3338;

    // 0x140fce3b9: or rax, r14
    rax = v6950;

    // 0x140fce3c3: or r14, qword ptr [rbp - 8]
    r14 = v5802;

    // 0x140fce3c7: or r12, r14
    r12 = v6943;

    // 0x140fce3ca: or r12, rdx
    r12 = v6982;

    // 0x140fce3cd: or r12, qword ptr [rbp - 0x18]
    r12 = v6989;

    // 0x140fce3db: imul rax, r12
    rax = v7003;

    // 0x140fce3ec: imul r12, qword ptr [rbp - 0xc0]
    r12 = v3086;

    // 0x140fce3f4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x140fce402: add rsi, r15
    rsi = v6676;

    // 0x140fce405: add rbx, rsi
    rbx = v6656;

    // 0x140fce410: add rsi, rbx
    rsi = v7044;

    // 0x140fce439: mov rax, qword ptr [rbp - 0xa8]
    rax = v2910;

    // 0x140fce444: or r14, r8
    r14 = v6841;

    // 0x140fce44b: mov r12, r8
    r12 = v6841;

    // 0x140fce45c: mov rcx, r12
    rcx = v7116;

    // 0x140fce463: add rcx, r15
    rcx = v7099;

    // 0x140fce472: add rbx, qword ptr [rbp - 0x98]
    rbx = v4539;

    // 0x140fce479: add rbx, r12
    rbx = v7146;

    // 0x140fce485: add rax, r12
    rax = v7136;

    // 0x140fce488: add rcx, rbx
    rcx = v7162;

    // 0x140fce48b: sub rax, rbx
    rax = v7170;

    // 0x140fce493: add rax, rcx
    rax = v7178;

    // 0x140fce49d: mov r15, qword ptr [rbp - 0x38]
    r15 = v5083;

    // 0x140fce4a1: or r14, r15
    r14 = v7217;

    // 0x140fce4a4: or r14, qword ptr [rbp - 0x18]
    r14 = v6197;

    // 0x140fce4c0: add r8, rax
    r8 = v7239;

    // 0x140fce4c3: imul r8, qword ptr [rbp - 0x118]
    r8 = t168;

    // 0x140fce4e0: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3635;

    // 0x140fce4e7: imul r8, rbx
    r8 = t169;

    // 0x140fce4eb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6957;

    // 0x140fce4f2: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5481;

    // 0x140fce4f9: or rcx, r14
    rcx = v7274;

    // 0x140fce4fc: imul rcx, rbx
    rcx = v7268;

    // 0x140fce50d: imul rbx, rcx
    rbx = t170;

    // 0x140fce511: add rbx, r8
    rbx = t171;

    // 0x140fce514: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5916;

    // 0x140fce51b: or r8, qword ptr [rbp - 8]
    r8 = v5802;

    // 0x140fce51f: imul rcx, rax
    rcx = t172;

    // 0x140fce523: add rcx, qword ptr [rbp - 0x128]
    rcx = t173;

    // 0x140fce52e: add rcx, rbx
    rcx = v7302;

    // 0x140fce538: mov rax, qword ptr [rbp - 0x20]
    rax = v6777;

    // 0x140fce53c: sub rdi, rax
    rdi = t174;

    // 0x140fce53f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6824;

    // 0x140fce543: sub rdi, rcx
    rdi = v7356;

    // 0x140fce54b: add rax, qword ptr [rbp - 0x68]
    rax = t175;

    // 0x140fce54f: add rax, rcx
    rax = v7378;

    // 0x140fce552: mov rcx, rax
    rcx = v7386;

    // 0x140fce55f: add rax, rcx
    rax = t176;

    // 0x140fce562: add rax, rdi
    rax = v7398;

    // 0x140fce56c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5101;

    // 0x140fce573: sub rcx, rsi
    rcx = v7425;

    // 0x140fce580: add rax, rcx
    rax = t177;

    // 0x140fce587: add rsi, qword ptr [rbp - 0x10]
    rsi = v4322;

    // 0x140fce598: add rdi, rax
    rdi = v7459;

    // 0x140fce5a2: sub r9, r11
    r9 = v6885;

    // 0x140fce5af: add rax, r9
    rax = v7494;

    // 0x140fce5b6: sub r9, rax
    r9 = v7486;

    // 0x140fce5c3: add rsi, r9
    rsi = v7516;

    // 0x140fce5ca: add r10, qword ptr [rbp - 0x140]
    r10 = v3681;

    // 0x140fce5d1: add r10, r13
    r10 = v7530;

    // 0x140fce5d4: add r10, r11
    r10 = v7538;

    // 0x140fce5d7: add r10, rax
    r10 = v7546;

    // 0x140fce5da: add r10, rsi
    r10 = v7554;

    // 0x140fce5ee: mov r12, rdx
    r12 = v7023;

    // 0x140fce5f8: pop rbp
    rbp = v2057;

    // 0x140a6c91e: mov rbp, rsp
    rbp = v7603;

    // 0x140a6c928: mov r13, r12
    r13 = v7588;

    // 0x140a6c92b: mov r15, qword ptr [r12 + 0x50]
    r15 = v6626;

    // 0x140a6c934: mov r11, qword ptr [r12 + 0x198]
    r11 = v7467;

    // 0x140a6c943: sub r15, rax
    r15 = t178;

    // 0x140a6c998: mov r10, qword ptr [r12 + 0xf0]
    r10 = v7198;

    // 0x140a6c9b1: mov rsi, r10
    rsi = v7744;

    // 0x140a6c9c2: mov rax, rsi
    rax = v7761;

    // 0x140a6c9c8: mov rdi, rax
    rdi = v7772;

    // 0x140a6c9cb: mov r8, rdx
    r8 = v7773;

    // 0x140a6c9e1: mov rax, rcx
    rax = v7781;

    // 0x140a6c9ea: add rax, rdi
    rax = v7777;

    // 0x140a6ca1a: mov r8, rax
    r8 = v7809;

    // 0x140a6ca21: mov rcx, rax
    rcx = v7809;

    // 0x140a6ca5e: mov r10, rax
    r10 = v7809;

    // 0x140a6cae3: mov r8, qword ptr [rbp - 0x20]
    r8 = v7731;

    // 0x140a6cae7: imul r12, r8
    r12 = v8189;

    // 0x140a6cb0e: mov rdi, rdx
    rdi = v8234;

    // 0x140a6cb1e: mov rsi, qword ptr [r13 + 0xa8]
    rsi = v7019;

    // 0x140a6cb4f: mov rsi, qword ptr [r13]
    rsi = v6477;

    // 0x140a6cb5a: mov rsi, qword ptr [r13 + 8]
    rsi = v6228;

    // 0x140a6cb65: mov rsi, qword ptr [r13 + 0x30]
    rsi = v6389;

    // 0x140a6cb70: mov rsi, qword ptr [r13 + 0x48]
    rsi = v6550;

    // 0x140a6cb78: mov rsi, qword ptr [r13 + 0x88]
    rsi = v2058;

    // 0x140a6cb83: mov rbx, qword ptr [r13 + 0xc0]
    rbx = v2390;

    // 0x140a6cb91: mov rsi, qword ptr [r13 + 0xe8]
    rsi = v7064;

    // 0x140a6cb9c: mov rsi, qword ptr [r13 + 0xf8]
    rsi = v7249;

    // 0x140a6cbaa: mov rsi, qword ptr [r13 + 0x100]
    rsi = v7335;

    // 0x140a6cbb8: mov rsi, qword ptr [r13 + 0x120]
    rsi = v2057;

    // 0x140a6cbc6: mov rsi, qword ptr [r13 + 0x150]
    rsi = v2403;

    // 0x140a6cbd4: mov rsi, qword ptr [r13 + 0x158]
    rsi = v2059;

    // 0x140a6cbdf: mov rsi, qword ptr [r13 + 0x170]
    rsi = v7406;

    // 0x140a6cbfc: imul rcx, rdi
    rcx = v8286;

    // 0x140a6cc00: mov r10, rdi
    r10 = v8236;

    // 0x140a6cc4d: imul rsi, r8
    rsi = v8580;

    // 0x140a6cca0: imul r8, r10
    r8 = v8630;

    // 0x140a6cca4: mov rcx, rdx
    rcx = v8550;

    // 0x140a6cca7: mov r10, rdx
    r10 = v8550;

    // 0x140a6cccf: mov r15, rcx
    r15 = v8690;

    // 0x140a6ccf8: mov r12, rcx
    r12 = v8690;

    // 0x140a6ccfb: mov rax, rcx
    rax = v8690;

    // 0x140a6ccfe: xor r12, rbx
    r12 = v8780;

    // 0x140a6cd05: mov rcx, r12
    rcx = v8804;

    // 0x140a6cd0c: mov r14, r12
    r14 = v8804;

    // 0x140a6cd2a: mov r12, rax
    r12 = v8795;

    // 0x140a6cd2d: xor r12, rbx
    r12 = v8851;

    // 0x140a6cd34: mov rcx, r12
    rcx = v8862;

    // 0x140a6cd3b: mov r10, r12
    r10 = v8862;

    // 0x140a6cd66: mov r13, rax
    r13 = v8795;

    // 0x140a6cd70: xor rax, r12
    rax = v8918;

    // 0x140a6cd77: mov rcx, rax
    rcx = v8940;

    // 0x140a6cd7e: mov r14, rax
    r14 = v8940;

    // 0x140a6cd9c: mov rax, r13
    rax = v8920;

    // 0x140a6cd9f: xor rax, rsi
    rax = v8987;

    // 0x140a6cda6: mov rcx, rax
    rcx = v8998;

    // 0x140a6cdad: mov r12, rax
    r12 = v8998;

    // 0x140a6cdf0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8592;

    // 0x140a6ce1b: mov r9, rax
    r9 = v9155;

    // 0x140a6ce1e: add rcx, rdi
    rcx = v9119;

    // 0x140a6ce21: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8376;

    // 0x140a6ce28: mov rax, rsi
    rax = v9099;

    // 0x140a6ce31: mov r13, qword ptr [rbp - 0x18]
    r13 = v7683;

    // 0x140a6ce39: add rax, rcx
    rax = v9183;

    // 0x140a6ce6a: mov r15, qword ptr [rbp - 0x20]
    r15 = v7731;

    // 0x140a6ce6e: imul rdx, r15
    rdx = v9244;

    // 0x140a6ce85: mov r8, rdx
    r8 = v9258;

    // 0x140a6cea2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8649;

    // 0x140a6ceb6: mov r10, qword ptr [rbp - 0x30]
    r10 = v8236;

    // 0x140a6ceba: imul rax, r10
    rax = v9287;

    // 0x140a6ced9: add rsi, rdx
    rsi = v9348;

    // 0x140a6cee6: add r8, rsi
    r8 = v9387;

    // 0x140a6cf1e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8247;

    // 0x140a6cf30: imul rax, r15
    rax = v9473;

    // 0x140a6cf62: mov r14, rdx
    r14 = v9522;

    // 0x140a6cf99: imul rcx, r10
    rcx = v9512;

    // 0x140a6cfb4: add rsi, r8
    rsi = v9620;

    // 0x140a6cfc0: mov rdi, r13
    rdi = v9191;

    // 0x140a6cfc7: add rbx, rsi
    rbx = v9656;

    // 0x140a6cfeb: mov r13, r11
    r13 = v7640;

    // 0x140a6cffe: imul rax, r15
    rax = v9719;

    // 0x140a6d022: imul rdx, r10
    rdx = v9758;

    // 0x140a6d026: mov r14, r10
    r14 = v9324;

    // 0x140a6d064: add rcx, rsi
    rcx = v9825;

    // 0x140a6d078: mov r10, qword ptr [rbp - 0x90]
    r10 = v8324;

    // 0x140a6d07f: mov rdi, r10
    rdi = v9858;

    // 0x140a6d082: xor rdi, rsi
    rdi = t179;

    // 0x140a6d085: imul rdi, rsi
    rdi = t180;

    // 0x140a6d089: mov rcx, rdi
    rcx = v9869;

    // 0x140a6d08c: shr rcx, 0x3c
    rcx = t181;

    // 0x140a6d090: mov rax, rdi
    rax = v9869;

    // 0x140a6d093: shr rax, 0x20
    rax = t182;

    // 0x140a6d097: shr rax, cl
    rax = t183;

    // 0x140a6d0a4: mov r8, r10
    r8 = v9858;

    // 0x140a6d0a7: mov r9, r10
    r9 = v9858;

    // 0x140a6d0aa: xor r8, rdx
    r8 = t184;

    // 0x140a6d0ad: imul r8, rdx
    r8 = t185;

    // 0x140a6d0b1: mov rcx, r8
    rcx = v9911;

    // 0x140a6d0b4: shr rcx, 0x3c
    rcx = t186;

    // 0x140a6d0b8: mov r10, r8
    r10 = v9911;

    // 0x140a6d0bb: shr r10, 0x20
    r10 = t187;

    // 0x140a6d0bf: shr r10, cl
    r10 = t188;

    // 0x140a6d0c2: xor rax, rdi
    rax = t189;

    // 0x140a6d0c5: imul rax, rsi
    rax = t190;

    // 0x140a6d0c9: xor r10, r8
    r10 = t191;

    // 0x140a6d0cc: imul r10, rdx
    r10 = t192;

    // 0x140a6d0da: mov rdi, r9
    rdi = v9902;

    // 0x140a6d0dd: xor rdi, rdx
    rdi = t193;

    // 0x140a6d0e0: imul rdi, rdx
    rdi = t194;

    // 0x140a6d0e4: mov rcx, rdi
    rcx = v9973;

    // 0x140a6d0e7: shr rcx, 0x3c
    rcx = t195;

    // 0x140a6d0eb: mov rsi, rdi
    rsi = v9973;

    // 0x140a6d0ee: shr rsi, 0x20
    rsi = t196;

    // 0x140a6d0f2: shr rsi, cl
    rsi = t197;

    // 0x140a6d0f5: xor rsi, rdi
    rsi = t198;

    // 0x140a6d0f8: imul rsi, rdx
    rsi = t199;

    // 0x140a6d0fc: xor rsi, rax
    rsi = t200;

    // 0x140a6d109: mov rdi, r9
    rdi = v9902;

    // 0x140a6d10c: xor rdi, rdx
    rdi = t201;

    // 0x140a6d10f: imul rdi, rdx
    rdi = t202;

    // 0x140a6d113: mov rcx, rdi
    rcx = v10031;

    // 0x140a6d116: shr rcx, 0x3c
    rcx = t203;

    // 0x140a6d11a: mov r8, rdi
    r8 = v10031;

    // 0x140a6d11d: shr r8, 0x20
    r8 = t204;

    // 0x140a6d121: shr r8, cl
    r8 = t205;

    // 0x140a6d12e: xor rcx, rsi
    rcx = t206;

    // 0x140a6d131: xor r8, rdi
    r8 = t207;

    // 0x140a6d134: imul r8, rdx
    r8 = t208;

    // 0x140a6d138: xor r8, rax
    r8 = t209;

    // 0x140a6d145: xor rdx, r8
    rdx = t210;

    // 0x140a6d148: xor r10, rax
    r10 = t211;

    // 0x140a6d15c: add rsi, r10
    rsi = t212;

    // 0x140a6d161: or rdx, rcx
    rdx = t213;

    // 0x140a6d164: sete dil
    rdi = t214;

    // 0x140a6d172: mov r8, r9
    r8 = v9902;

    // 0x140a6d175: xor r8, rdx
    r8 = t215;

    // 0x140a6d178: imul r8, rdx
    r8 = t216;

    // 0x140a6d17c: mov rcx, r8
    rcx = v10151;

    // 0x140a6d17f: shr rcx, 0x3c
    rcx = t217;

    // 0x140a6d183: mov r10, r8
    r10 = v10151;

    // 0x140a6d186: shr r10, 0x20
    r10 = t218;

    // 0x140a6d18a: shr r10, cl
    r10 = t219;

    // 0x140a6d18d: xor r10, r8
    r10 = t220;

    // 0x140a6d190: imul r10, rdx
    r10 = t221;

    // 0x140a6d194: xor r10, rax
    r10 = t222;

    // 0x140a6d1ae: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9197;

    // 0x140a6d1bb: sete al
    rax = t223;

    // 0x140a6d1be: and eax, edi
    rax = t224;

    // 0x140a6d1c0: mov rbx, rax
    rbx = v10219;

    // 0x140a6d1d1: mov rdi, r9
    rdi = v10212;

    // 0x140a6d1d4: xor rdi, rdx
    rdi = v10239;

    // 0x140a6d1db: mov rcx, rdi
    rcx = v10250;

    // 0x140a6d1e2: mov rax, rdi
    rax = v10250;

    // 0x140a6d1f6: mov r10, r9
    r10 = v10212;

    // 0x140a6d1f9: xor r10, r8
    r10 = v10279;

    // 0x140a6d200: mov rcx, r10
    rcx = v10290;

    // 0x140a6d207: mov r11, r10
    r11 = v10290;

    // 0x140a6d239: mov r8, r9
    r8 = v10212;

    // 0x140a6d23c: xor r8, rdx
    r8 = v10357;

    // 0x140a6d243: mov rcx, r8
    rcx = v10368;

    // 0x140a6d24a: mov r10, r8
    r10 = v10368;

    // 0x140a6d26b: imul rsi, rbx
    rsi = t225;

    // 0x140a6d272: mov r11, r15
    r11 = v9252;

    // 0x140a6d286: sub rdx, rsi
    rdx = t226;

    // 0x140a6d289: imul rdx, rcx
    rdx = v10452;

    // 0x140a6d297: sete bl
    rbx = t227;

    // 0x140a6d2a4: mov r8, r9
    r8 = v10212;

    // 0x140a6d2a7: xor r8, rdi
    r8 = v10484;

    // 0x140a6d2ae: mov rcx, r8
    rcx = v10495;

    // 0x140a6d2b5: mov r10, r8
    r10 = v10495;

    // 0x140a6d2c6: mov r8, r15
    r8 = v9252;

    // 0x140a6d2f2: mov r11, rdi
    r11 = v10577;

    // 0x140a6d303: mov r8, r9
    r8 = v10212;

    // 0x140a6d306: xor r8, rdi
    r8 = v10597;

    // 0x140a6d30d: mov rcx, r8
    rcx = v10608;

    // 0x140a6d314: mov r10, r8
    r10 = v10608;

    // 0x140a6d328: add rdx, rsi
    rdx = t228;

    // 0x140a6d32b: sub r10, rdx
    r10 = t229;

    // 0x140a6d338: add rdi, r10
    rdi = t230;

    // 0x140a6d349: mov r10, qword ptr [rbp - 0x98]
    r10 = v8795;

    // 0x140a6d350: mov r8, r10
    r8 = v10687;

    // 0x140a6d353: xor r8, rax
    r8 = v10685;

    // 0x140a6d35a: mov rcx, r8
    rcx = v10698;

    // 0x140a6d361: mov rsi, r8
    rsi = v10698;

    // 0x140a6d36b: add rdi, rdx
    rdi = v10655;

    // 0x140a6d37f: mov r8, r10
    r8 = v10687;

    // 0x140a6d382: xor r8, rdx
    r8 = v10746;

    // 0x140a6d389: mov rcx, r8
    rcx = v10757;

    // 0x140a6d390: mov rax, r8
    rax = v10757;

    // 0x140a6d3b1: mov r11, rcx
    r11 = v10806;

    // 0x140a6d3c5: mov rsi, r10
    rsi = v10687;

    // 0x140a6d3c8: xor rsi, rdx
    rsi = v10826;

    // 0x140a6d3cf: mov rcx, rsi
    rcx = v10837;

    // 0x140a6d3d6: mov r8, rsi
    r8 = v10837;

    // 0x140a6d401: mov r8, r14
    r8 = v9770;

    // 0x140a6d411: sub rdx, rdi
    rdx = t231;

    // 0x140a6d41e: imul rdx, rcx
    rdx = v10917;

    // 0x140a6d422: mov rcx, r11
    rcx = v10813;

    // 0x140a6d428: sete bl
    rbx = t227;

    // 0x140a6d42b: and bl, r8b
    rbx = t227;

    // 0x140a6d438: mov r8, r10
    r8 = v10687;

    // 0x140a6d43b: mov r11, r10
    r11 = v10687;

    // 0x140a6d43e: xor r8, rsi
    r8 = v10960;

    // 0x140a6d445: mov rcx, r8
    rcx = v10973;

    // 0x140a6d44c: mov r10, r8
    r10 = v10973;

    // 0x140a6d48e: mov r8, r11
    r8 = v10964;

    // 0x140a6d491: xor r8, rsi
    r8 = v11053;

    // 0x140a6d498: mov rcx, r8
    rcx = v11064;

    // 0x140a6d49f: mov r10, r8
    r10 = v11064;

    // 0x140a6d4ba: mov rcx, r10
    rcx = v11104;

    // 0x140a6d4bd: sub rcx, rdi
    rcx = t232;

    // 0x140a6d4c0: sub rcx, rdx
    rcx = t233;

    // 0x140a6d4cd: add rax, rcx
    rax = t234;

    // 0x140a6d4da: mov r15, qword ptr [rbp - 0x60]
    r15 = v8454;

    // 0x140a6d4de: mov r11, r15
    r11 = v11152;

    // 0x140a6d4e1: xor r11, r8
    r11 = t235;

    // 0x140a6d4e4: imul r11, r8
    r11 = t236;

    // 0x140a6d4e8: mov rcx, r11
    rcx = v11163;

    // 0x140a6d4eb: shr rcx, 0x3c
    rcx = t237;

    // 0x140a6d4ef: mov r10, r11
    r10 = v11163;

    // 0x140a6d4f2: shr r10, 0x20
    r10 = t238;

    // 0x140a6d4f6: shr r10, cl
    r10 = t239;

    // 0x140a6d503: mov r14, r15
    r14 = v11152;

    // 0x140a6d506: xor r14, rbx
    r14 = t240;

    // 0x140a6d509: imul r14, rbx
    r14 = t241;

    // 0x140a6d50d: mov rcx, r14
    rcx = v11203;

    // 0x140a6d510: shr rcx, 0x3c
    rcx = t242;

    // 0x140a6d514: mov rsi, r14
    rsi = v11203;

    // 0x140a6d517: shr rsi, 0x20
    rsi = t243;

    // 0x140a6d51b: shr rsi, cl
    rsi = t244;

    // 0x140a6d51e: xor r10, r11
    r10 = t245;

    // 0x140a6d521: imul r10, r8
    r10 = t246;

    // 0x140a6d525: xor rsi, r14
    rsi = t247;

    // 0x140a6d528: imul rsi, rbx
    rsi = t248;

    // 0x140a6d52c: xor r10, rsi
    r10 = t249;

    // 0x140a6d539: xor r8, r10
    r8 = t250;

    // 0x140a6d546: mov r11, r15
    r11 = v11152;

    // 0x140a6d549: xor r11, r10
    r11 = t251;

    // 0x140a6d54c: imul r11, r10
    r11 = t252;

    // 0x140a6d550: mov rcx, r11
    rcx = v11281;

    // 0x140a6d553: shr rcx, 0x3c
    rcx = t253;

    // 0x140a6d557: mov rbx, r11
    rbx = v11281;

    // 0x140a6d55a: shr rbx, 0x20
    rbx = t254;

    // 0x140a6d55e: shr rbx, cl
    rbx = t255;

    // 0x140a6d561: xor rbx, r11
    rbx = t256;

    // 0x140a6d564: imul rbx, r10
    rbx = t257;

    // 0x140a6d568: xor rbx, rsi
    rbx = t258;

    // 0x140a6d575: xor r10, rbx
    r10 = t259;

    // 0x140a6d582: mov rbx, r15
    rbx = v11152;

    // 0x140a6d585: xor rbx, r11
    rbx = t260;

    // 0x140a6d588: imul rbx, r11
    rbx = t261;

    // 0x140a6d58c: mov rcx, rbx
    rcx = v11348;

    // 0x140a6d58f: shr rcx, 0x3c
    rcx = t262;

    // 0x140a6d593: mov r14, rbx
    r14 = v11348;

    // 0x140a6d596: shr r14, 0x20
    r14 = t263;

    // 0x140a6d59a: shr r14, cl
    r14 = t264;

    // 0x140a6d59d: or r10, r8
    r10 = t265;

    // 0x140a6d5a0: xor r14, rbx
    r14 = t266;

    // 0x140a6d5a3: imul r14, r11
    r14 = t267;

    // 0x140a6d5a7: xor r14, rsi
    r14 = t268;

    // 0x140a6d5b4: xor rcx, r14
    rcx = t269;

    // 0x140a6d5bb: mov r11, qword ptr [rbp - 0x18]
    r11 = v7683;

    // 0x140a6d5c5: lea rsi, [rdi + rdx]
    rsi = t270;

    // 0x140a6d5c9: add rsi, rax
    rsi = v11426;

    // 0x140a6d5d6: sub r8, rsi
    r8 = t271;

    // 0x140a6d5e4: or rcx, r10
    rcx = t272;

    // 0x140a6d5e7: sete cl
    rcx = t273;

    // 0x140a6d5ea: mov r10, qword ptr [rbp - 0x58]
    r10 = v9161;

    // 0x140a6d5ee: or r10b, cl
    r10 = t274;

    // 0x140a6d5f1: movzx ecx, r10b
    rcx = t275;

    // 0x140a6d5f8: mov r10, rcx
    r10 = v11485;

    // 0x140a6d5fb: add rsi, r8
    rsi = v11428;

    // 0x140a6d608: sub rcx, rsi
    rcx = t276;

    // 0x140a6d60b: add rdi, qword ptr [rbp - 0xd0]
    rdi = t277;

    // 0x140a6d612: add rdi, rdx
    rdi = t278;

    // 0x140a6d615: add rdi, rax
    rdi = v11520;

    // 0x140a6d618: add rdi, r8
    rdi = v11528;

    // 0x140a6d625: add rax, rdi
    rax = t279;

    // 0x140a6d62c: mov r11, r10
    r11 = v11492;

    // 0x140a6d633: add rax, rcx
    rax = v11546;

    // 0x140a6d646: mov rax, r9
    rax = v10212;

    // 0x140a6d64c: mov r10, qword ptr [rbp - 0x90]
    r10 = v8324;

    // 0x140a6d653: mov r8, r10
    r8 = v11616;

    // 0x140a6d656: sub r8, rax
    r8 = v11618;

    // 0x140a6d659: mov rsi, r8
    rsi = v11620;

    // 0x140a6d65c: imul rsi, qword ptr [rbp - 0x10]
    rsi = t280;

    // 0x140a6d661: add rax, rsi
    rax = v11630;

    // 0x140a6d664: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10577;

    // 0x140a6d668: or rcx, qword ptr [rbp - 0x38]
    rcx = v10432;

    // 0x140a6d66c: mov rdi, rcx
    rdi = v11644;

    // 0x140a6d67c: mov rdx, r9
    rdx = v10212;

    // 0x140a6d689: sub rdx, rax
    rdx = t281;

    // 0x140a6d68c: imul rdx, rdi
    rdx = v11701;

    // 0x140a6d690: add rsi, rdx
    rsi = t282;

    // 0x140a6d693: sub r8, rsi
    r8 = t283;

    // 0x140a6d6a6: mov rsi, r9
    rsi = v10212;

    // 0x140a6d6ac: sub rsi, rax
    rsi = t281;

    // 0x140a6d6bb: sub r9, rax
    r9 = t281;

    // 0x140a6d6be: add rax, rdx
    rax = t284;

    // 0x140a6d6c1: sub rsi, rdx
    rsi = t285;

    // 0x140a6d6c4: sub r9, rdx
    r9 = t286;

    // 0x140a6d6c7: mov r15, qword ptr [rbp - 0x88]
    r15 = v10925;

    // 0x140a6d6ce: imul rsi, r15
    rsi = v11814;

    // 0x140a6d6d2: add rax, rsi
    rax = t287;

    // 0x140a6d6d5: sub r8, rsi
    r8 = t288;

    // 0x140a6d6d8: sub r9, rsi
    r9 = t289;

    // 0x140a6d6db: mov rcx, r8
    rcx = v11844;

    // 0x140a6d6e6: add rax, rcx
    rax = v11836;

    // 0x140a6d6e9: sub r9, rcx
    r9 = v11852;

    // 0x140a6d6ec: sub r8, rcx
    r8 = v11844;

    // 0x140a6d6f3: add rax, r9
    rax = v11877;

    // 0x140a6d6f6: sub r8, r9
    r8 = v11893;

    // 0x140a6d6fd: add r8, rax
    r8 = v11905;

    // 0x140a6d707: mov rdi, r10
    rdi = v11616;

    // 0x140a6d70a: mov ecx, edi
    rcx = t290;

    // 0x140a6d70c: and ecx, 0xebab89
    rcx = t291;

    // 0x140a6d712: add ecx, ecx
    rcx = t292;

    // 0x140a6d719: lea ebx, [r10 + rdx]
    rbx = t293;

    // 0x140a6d723: and ebx, r13d
    rbx = t294;

    // 0x140a6d726: neg ecx
    rcx = t295;

    // 0x140a6d728: lea eax, [r10 + rcx]
    rax = t296;

    // 0x140a6d72c: add eax, 0x1ebab89
    rax = t297;

    // 0x140a6d731: and eax, r13d
    rax = t298;

    // 0x140a6d734: mov rsi, r10
    rsi = v11616;

    // 0x140a6d737: shr rsi, 0x19
    rsi = t299;

    // 0x140a6d73b: mov rcx, r10
    rcx = v11616;

    // 0x140a6d73e: mov r14, r10
    r14 = v11616;

    // 0x140a6d741: shr rcx, 0x18
    rcx = t300;

    // 0x140a6d745: and ecx, 0xa5b06d
    rcx = t301;

    // 0x140a6d74f: setb dil
    rdi = t302;

    // 0x140a6d757: seta dl
    rdx = t303;

    // 0x140a6d75a: add esi, edi
    rsi = t304;

    // 0x140a6d762: lea r10d, [rsi + r11]
    r10 = t305;

    // 0x140a6d766: mov r8d, r10d
    r8 = t305;

    // 0x140a6d769: sub r10d, ecx
    r10 = t306;

    // 0x140a6d76c: sub r10d, edx
    r10 = t307;

    // 0x140a6d76f: mov r9d, r10d
    r9 = t307;

    // 0x140a6d772: shl r10, 0x19
    r10 = t308;

    // 0x140a6d776: or rax, r10
    rax = t309;

    // 0x140a6d779: and r8d, r13d
    r8 = t310;

    // 0x140a6d77c: and r9d, r13d
    r9 = t311;

    // 0x140a6d77f: mov rbx, r14
    rbx = v12021;

    // 0x140a6d782: mov r10, r14
    r10 = v12021;

    // 0x140a6d785: shr r10, 0x32
    r10 = t312;

    // 0x140a6d789: shr rbx, 0x31
    rbx = t313;

    // 0x140a6d78d: and ebx, 0x3630
    rbx = t314;

    // 0x140a6d799: setb r14b
    r14 = t315;

    // 0x140a6d7a6: sete r11b
    r11 = t316;

    // 0x140a6d7aa: and r11d, edi
    r11 = t317;

    // 0x140a6d7ad: or r11d, r14d
    r11 = t318;

    // 0x140a6d7b0: add ecx, edx
    rcx = t319;

    // 0x140a6d7b2: neg ecx
    rcx = t320;

    // 0x140a6d7bc: sete sil
    rsi = t321;

    // 0x140a6d7c0: and esi, edx
    rsi = t322;

    // 0x140a6d7c7: seta cl
    rcx = t323;

    // 0x140a6d7ca: or ecx, esi
    rcx = t324;

    // 0x140a6d7cc: or ecx, ebx
    rcx = t325;

    // 0x140a6d7ce: add r11d, r10d
    r11 = t326;

    // 0x140a6d7d1: sub r11d, ecx
    r11 = t327;

    // 0x140a6d7d4: add r11d, 0x1b18
    r11 = t328;

    // 0x140a6d7db: shl r11, 0x32
    r11 = t329;

    // 0x140a6d7e9: and rax, rcx
    rax = t330;

    // 0x140a6d7ec: or rax, r11
    rax = t331;

    // 0x140a6d7ef: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8337;

    // 0x140a6d7f6: sub rcx, rax
    rcx = t332;

    // 0x140a6d7f9: mov rsi, rax
    rsi = v12331;

    // 0x140a6d803: mov rdx, rcx
    rdx = v12340;

    // 0x140a6d806: mov rax, rcx
    rax = v12340;

    // 0x140a6d809: imul rdx, qword ptr [rbp - 0x10]
    rdx = t333;

    // 0x140a6d80e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8454;

    // 0x140a6d812: sub rcx, rsi
    rcx = t334;

    // 0x140a6d819: sub rcx, rdx
    rcx = t335;

    // 0x140a6d81c: sub rax, rdx
    rax = t336;

    // 0x140a6d81f: add rdx, rsi
    rdx = t337;

    // 0x140a6d822: mov r14, qword ptr [rbp - 0x38]
    r14 = v10432;

    // 0x140a6d826: or r14, r15
    r14 = v12414;

    // 0x140a6d829: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10577;

    // 0x140a6d82d: or rsi, r14
    rsi = v12416;

    // 0x140a6d830: imul rsi, rcx
    rsi = v12390;

    // 0x140a6d834: add rdx, rsi
    rdx = t338;

    // 0x140a6d837: sub rax, rsi
    rax = t339;

    // 0x140a6d83a: sub rcx, rsi
    rcx = t340;

    // 0x140a6d83d: mov rsi, rax
    rsi = v12444;

    // 0x140a6d844: add rdx, rsi
    rdx = v12436;

    // 0x140a6d847: sub rcx, rsi
    rcx = v12452;

    // 0x140a6d84a: sub rax, rsi
    rax = v12444;

    // 0x140a6d84d: mov r12, qword ptr [rbp - 0x30]
    r12 = v11446;

    // 0x140a6d855: add rdx, rcx
    rdx = v12466;

    // 0x140a6d858: sub rax, rcx
    rax = v12482;

    // 0x140a6d865: mov r11, qword ptr [rbp - 0x68]
    r11 = v8480;

    // 0x140a6d869: mov r8, r11
    r8 = v12514;

    // 0x140a6d86c: xor r8, rdi
    r8 = v12512;

    // 0x140a6d873: mov rcx, r8
    rcx = v12525;

    // 0x140a6d87a: mov rsi, r8
    rsi = v12525;

    // 0x140a6d884: mov r15, qword ptr [rbp - 0x18]
    r15 = v11492;

    // 0x140a6d88c: add rax, rdx
    rax = v12496;

    // 0x140a6d8a7: mov r8, r11
    r8 = v12514;

    // 0x140a6d8aa: xor r8, rdi
    r8 = v12590;

    // 0x140a6d8b1: mov rcx, r8
    rcx = v12601;

    // 0x140a6d8b8: mov rdx, r8
    rdx = v12601;

    // 0x140a6d8d6: mov r8, r11
    r8 = v12514;

    // 0x140a6d8d9: xor r8, rdi
    r8 = v12648;

    // 0x140a6d8e0: mov rcx, r8
    rcx = v12659;

    // 0x140a6d8e7: mov r9, r8
    r9 = v12659;

    // 0x140a6d915: mov rax, qword ptr [rbp - 0xb0]
    rax = v9707;

    // 0x140a6d924: movzx edi, byte ptr [rbp - 0xc0]
    rdi = t341;

    // 0x140a6d92b: sub edi, esi
    rdi = t342;

    // 0x140a6d92d: add edi, 0x8b9db40f
    rdi = t343;

    // 0x140a6d933: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8428;

    // 0x140a6d93a: mov ebx, r8d
    rbx = t344;

    // 0x140a6d93d: shr ebx, 0x1f
    rbx = t345;

    // 0x140a6d954: mov r10, r11
    r10 = v12514;

    // 0x140a6d957: xor r10, r9
    r10 = v12785;

    // 0x140a6d95e: mov rcx, r10
    rcx = v12796;

    // 0x140a6d961: mov r11, r10
    r11 = v12796;

    // 0x140a6d96c: shr r10, cl
    r10 = v12811;

    // 0x140a6d98e: or edx, ebx
    rdx = t345;

    // 0x140a6d990: imul edx, edi
    rdx = t346;

    // 0x140a6d993: lea ecx, [rsi + rdx]
    rcx = t347;

    // 0x140a6d996: add ecx, 0x74624bf1
    rcx = t348;

    // 0x140a6d9a6: imul rsi, rcx
    rsi = t349;

    // 0x140a6d9aa: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8350;

    // 0x140a6d9ae: sub rcx, rdx
    rcx = t350;

    // 0x140a6d9b5: sub rsi, rdx
    rsi = t351;

    // 0x140a6d9b8: add rdx, rcx
    rdx = v12899;

    // 0x140a6d9bb: sub rsi, rcx
    rsi = v12913;

    // 0x140a6d9c2: add rsi, rdx
    rsi = v12921;

    // 0x140a6d9c9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8467;

    // 0x140a6d9d0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7627;

    // 0x140a6d9d4: sub rsi, rdx
    rsi = t352;

    // 0x140a6d9d7: mov r8, qword ptr [rbp - 0x28]
    r8 = v11046;

    // 0x140a6d9db: mov rcx, r8
    rcx = v12972;

    // 0x140a6d9de: mov r11, qword ptr [rbp - 0x10]
    r11 = v10219;

    // 0x140a6d9e2: or rcx, r11
    rcx = v12976;

    // 0x140a6d9e5: or rcx, r14
    rcx = t353;

    // 0x140a6d9e8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10577;

    // 0x140a6d9ec: or rcx, rdi
    rcx = v12985;

    // 0x140a6d9ef: imul rcx, rsi
    rcx = t354;

    // 0x140a6d9f3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8795;

    // 0x140a6d9fa: sub rsi, rdx
    rsi = t355;

    // 0x140a6d9fd: sub rsi, rcx
    rsi = t356;

    // 0x140a6da00: add rcx, rdx
    rcx = t357;

    // 0x140a6da03: mov rdx, r15
    rdx = v12554;

    // 0x140a6da06: or rdx, r12
    rdx = v12490;

    // 0x140a6da14: add rsi, rcx
    rsi = v13023;

    // 0x140a6da28: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8363;

    // 0x140a6da2c: sub rdx, rcx
    rdx = t358;

    // 0x140a6da39: add rsi, rdx
    rsi = t359;

    // 0x140a6da49: or r14, r12
    r14 = v12416;

    // 0x140a6da4c: or r14, r8
    r14 = v13113;

    // 0x140a6da4f: or r14, r15
    r14 = v13120;

    // 0x140a6da52: or r14, rdi
    r14 = v13127;

    // 0x140a6da55: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9450;

    // 0x140a6da59: imul rcx, r14
    rcx = v13141;

    // 0x140a6da5d: or r14, r11
    r14 = t360;

    // 0x140a6da67: imul rsi, r14
    rsi = t361;

    // 0x140a6da6b: add rax, rsi
    rax = t362;

    // 0x140a6da7d: mov r15, qword ptr [rbp - 0xd8]
    r15 = v10212;

    // 0x140a6da8a: mov r8, r15
    r8 = v13207;

    // 0x140a6dad7: or r12, r10
    r12 = v13323;

    // 0x140a6db25: or r12, r8
    r12 = v13473;

    // 0x140a6db2b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8363;

    // 0x140a6db2f: or eax, ecx
    rax = t363;

    // 0x140a6db31: lea r8d, [r15 + rcx]
    r8 = t364;

    // 0x140a6db35: mov edi, r8d
    rdi = t364;

    // 0x140a6db3b: mov r13, qword ptr [rbp - 0x50]
    r13 = v8389;

    // 0x140a6db3f: sub r13, r12
    r13 = v13512;

    // 0x140a6db46: imul r13, r11
    r13 = t365;

    // 0x140a6db4a: add r12, r13
    r12 = v13533;

    // 0x140a6db57: and edi, eax
    rdi = t366;

    // 0x140a6db61: mov r10, rcx
    r10 = v13489;

    // 0x140a6db64: shr rcx, 0x1d
    rcx = t367;

    // 0x140a6db68: mov rsi, r15
    rsi = v13207;

    // 0x140a6db75: lea r9d, [rsi + rcx]
    r9 = t368;

    // 0x140a6db79: or esi, ecx
    rsi = t369;

    // 0x140a6db7f: seta al
    rax = t370;

    // 0x140a6db87: seta dl
    rdx = t371;

    // 0x140a6db8a: add r9d, eax
    r9 = t372;

    // 0x140a6db8d: mov edi, r9d
    rdi = t372;

    // 0x140a6db90: and edi, ebx
    rdi = t373;

    // 0x140a6db92: sub r9d, esi
    r9 = t374;

    // 0x140a6db95: sub r9d, edx
    r9 = t375;

    // 0x140a6db98: and ebx, r9d
    rbx = t376;

    // 0x140a6db9b: shl r9, 0x1d
    r9 = t377;

    // 0x140a6db9f: or r8, r9
    r8 = v13690;

    // 0x140a6dba2: mov r9, r10
    r9 = v13573;

    // 0x140a6dba5: shr r9, 0x3a
    r9 = t378;

    // 0x140a6dba9: mov r11, r15
    r11 = v13207;

    // 0x140a6dbb3: or r10b, r9b
    r10 = t379;

    // 0x140a6dbb9: seta r14b
    r14 = t380;

    // 0x140a6dbbd: add ecx, eax
    rcx = t381;

    // 0x140a6dbc5: sete cl
    rcx = t382;

    // 0x140a6dbc8: and al, cl
    rax = t383;

    // 0x140a6dbca: or al, r14b
    rax = t384;

    // 0x140a6dbcf: seta cl
    rcx = t385;

    // 0x140a6dbdc: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9399;

    // 0x140a6dbe8: add esi, edx
    rsi = t386;

    // 0x140a6dbea: neg esi
    rsi = t387;

    // 0x140a6dbf2: sete sil
    rsi = t388;

    // 0x140a6dbf6: add r11b, r9b
    r11 = t379;

    // 0x140a6dbf9: add r11b, al
    r11 = t389;

    // 0x140a6dbfc: and dl, sil
    rdx = t390;

    // 0x140a6dbff: or dl, cl
    rdx = t391;

    // 0x140a6dc01: add dl, r10b
    rdx = t392;

    // 0x140a6dc04: sub r11b, dl
    r11 = t393;

    // 0x140a6dc11: and r8, rax
    r8 = t394;

    // 0x140a6dc14: movzx eax, r11b
    rax = t395;

    // 0x140a6dc18: shl rax, 0x3a
    rax = t396;

    // 0x140a6dc1c: sub r8, r12
    r8 = t397;

    // 0x140a6dc1f: add r8, rax
    r8 = t398;

    // 0x140a6dc22: mov rcx, r15
    rcx = v13207;

    // 0x140a6dc25: mov rax, r15
    rax = v13207;

    // 0x140a6dc28: mov r15, qword ptr [rbp - 0x48]
    r15 = v8363;

    // 0x140a6dc2c: or rax, r15
    rax = v13913;

    // 0x140a6dc2f: lea rdx, [rcx + r15]
    rdx = v13913;

    // 0x140a6dc33: mov rsi, rdx
    rsi = v13922;

    // 0x140a6dc36: sub rsi, rax
    rsi = t399;

    // 0x140a6dc39: imul r8, qword ptr [rbp - 0x58]
    r8 = v13901;

    // 0x140a6dc48: mov r11, rcx
    r11 = v13909;

    // 0x140a6dc4e: mov rdi, rdx
    rdi = v13922;

    // 0x140a6dc51: and rdi, rax
    rdi = t400;

    // 0x140a6dc54: mov r9, r15
    r9 = v13913;

    // 0x140a6dc57: shr r9, 0x29
    r9 = t401;

    // 0x140a6dc5b: mov r10, rcx
    r10 = v13909;

    // 0x140a6dc65: or ebx, r9d
    rbx = t402;

    // 0x140a6dc6b: adc r10d, r9d
    r10 = t403;

    // 0x140a6dc6e: and rax, rsi
    rax = t404;

    // 0x140a6dc74: sbb r10d, ebx
    r10 = t405;

    // 0x140a6dc77: shl r10, 0x29
    r10 = t406;

    // 0x140a6dc7b: sub rax, r12
    rax = t407;

    // 0x140a6dc7e: add rax, r10
    rax = t408;

    // 0x140a6dc81: add r13, r8
    r13 = t409;

    // 0x140a6dc84: mov r14, qword ptr [rbp - 0x50]
    r14 = v13514;

    // 0x140a6dc88: sub r14, r13
    r14 = t410;

    // 0x140a6dc8b: sub rax, r8
    rax = t411;

    // 0x140a6dc8e: mov r13, qword ptr [rbp - 0x88]
    r13 = v10925;

    // 0x140a6dc95: imul rax, r13
    rax = v14068;

    // 0x140a6dc99: lea rdi, [r12 + r8]
    rdi = t412;

    // 0x140a6dc9d: add rdi, rax
    rdi = t413;

    // 0x140a6dca0: sub r14, rax
    r14 = t414;

    // 0x140a6dca3: mov r11, r14
    r11 = v14092;

    // 0x140a6dcab: add rdi, r11
    rdi = v14084;

    // 0x140a6dcae: mov r9, rcx
    r9 = v13909;

    // 0x140a6dcbe: and rdx, r10
    rdx = t415;

    // 0x140a6dcc5: shr r15, 0x23
    r15 = t416;

    // 0x140a6dccb: or ebx, r15d
    rbx = t417;

    // 0x140a6dcd1: adc ecx, r15d
    rcx = t418;

    // 0x140a6dcd4: and rsi, r10
    rsi = t419;

    // 0x140a6dcda: sbb ecx, ebx
    rcx = t420;

    // 0x140a6dce6: mov r9, qword ptr [rbp - 0x148]
    r9 = v9670;

    // 0x140a6dced: mov r10, qword ptr [rbp - 0x138]
    r10 = v9837;

    // 0x140a6dcf8: sub rsi, r12
    rsi = t421;

    // 0x140a6dcfb: shl rcx, 0x23
    rcx = t422;

    // 0x140a6dcff: add rsi, rcx
    rsi = t423;

    // 0x140a6dd02: sub rsi, r8
    rsi = t424;

    // 0x140a6dd05: sub rsi, rax
    rsi = t425;

    // 0x140a6dd08: sub rsi, r11
    rsi = v14245;

    // 0x140a6dd0b: mov rax, r14
    rax = v14092;

    // 0x140a6dd0e: sub rax, r11
    rax = v14261;

    // 0x140a6dd11: mov r10, qword ptr [rbp - 0x30]
    r10 = v11446;

    // 0x140a6dd19: add rdi, rsi
    rdi = v14106;

    // 0x140a6dd1c: sub rax, rsi
    rax = v14263;

    // 0x140a6dd1f: mov r11, qword ptr [rbp - 0x18]
    r11 = v11492;

    // 0x140a6dd27: add rax, rdi
    rax = v14277;

    // 0x140a6dd38: mov rax, qword ptr [rbp - 0x178]
    rax = v7744;

    // 0x140a6dd5f: mov rax, qword ptr [rbp - 0x158]
    rax = v8169;

    // 0x140a6dd66: add rax, rdx
    rax = v14338;

    // 0x140a6dd69: mov r15, qword ptr [rbp - 0x58]
    r15 = v11644;

    // 0x140a6dd6d: imul rax, r15
    rax = v14340;

    // 0x140a6dd71: add rcx, rax
    rcx = v14350;

    // 0x140a6dd7a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8402;

    // 0x140a6dd81: movzx edi, r9b
    rdi = t426;

    // 0x140a6dd8f: imul rax, rdi
    rax = t427;

    // 0x140a6dd93: add rdi, rdx
    rdi = t428;

    // 0x140a6dd96: add rax, rdx
    rax = t429;

    // 0x140a6dd99: mov r14, qword ptr [rbp - 0x28]
    r14 = v11046;

    // 0x140a6dd9d: mov r8, r14
    r8 = v14406;

    // 0x140a6dda0: or r8, r13
    r8 = v14076;

    // 0x140a6dda3: imul rsi, r8
    rsi = v14362;

    // 0x140a6ddaa: sub rdi, rsi
    rdi = t430;

    // 0x140a6ddad: sub rax, rsi
    rax = t431;

    // 0x140a6ddb4: add rcx, rdi
    rcx = v14445;

    // 0x140a6ddb7: sub rax, rdi
    rax = v14437;

    // 0x140a6ddbe: add rax, rcx
    rax = v14449;

    // 0x140a6ddc1: mov rdi, qword ptr [rbp - 0x108]
    rdi = v11022;

    // 0x140a6ddcf: mov r12b, byte ptr [rbp - 1]
    r12 = t432;

    // 0x140a6ddd3: mov ecx, r12d
    rcx = t433;

    // 0x140a6ddd6: mov bl, byte ptr [rbp - 2]
    rbx = t434;

    // 0x140a6ddd9: or cl, bl
    rcx = t435;

    // 0x140a6ddea: setne cl
    rcx = t436;

    // 0x140a6dded: or cl, bl
    rcx = t436;

    // 0x140a6ddfb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v13033;

    // 0x140a6de02: or rcx, rsi
    rcx = v14554;

    // 0x140a6de1d: add rcx, rdi
    rcx = v14569;

    // 0x140a6de20: imul rcx, r9
    rcx = t437;

    // 0x140a6de35: mov r9, qword ptr [rbp - 0xc8]
    r9 = v8428;

    // 0x140a6de3c: mov r11, qword ptr [rbp - 0x98]
    r11 = v8795;

    // 0x140a6de43: sub r9, r11
    r9 = v14592;

    // 0x140a6de46: or rdx, r14
    rdx = v14406;

    // 0x140a6de49: or rdx, rsi
    rdx = v14554;

    // 0x140a6de50: mov rbx, qword ptr [rbp - 0x168]
    rbx = v8415;

    // 0x140a6de57: sub rbx, rdi
    rbx = t438;

    // 0x140a6de64: add rbx, r9
    rbx = t439;

    // 0x140a6de67: mov r10, rbx
    r10 = v14634;

    // 0x140a6de6a: imul r10, qword ptr [rbp - 0x10]
    r10 = t440;

    // 0x140a6de6f: add rdx, r11
    rdx = v14594;

    // 0x140a6de72: sub r11, r10
    r11 = t441;

    // 0x140a6de75: sub r11, rdi
    r11 = t442;

    // 0x140a6de78: add r11, r9
    r11 = t443;

    // 0x140a6de7b: imul r11, r15
    r11 = v14672;

    // 0x140a6de7f: or r8, rsi
    r8 = v14410;

    // 0x140a6de82: sub rbx, r10
    rbx = t444;

    // 0x140a6de85: sub rbx, r11
    rbx = t445;

    // 0x140a6de88: imul rbx, r8
    rbx = v14699;

    // 0x140a6de8c: add r10, rdi
    r10 = t446;

    // 0x140a6de8f: add r10, r11
    r10 = t447;

    // 0x140a6de9c: add rdi, r10
    rdi = t448;

    // 0x140a6de9f: add rdi, rbx
    rdi = t449;

    // 0x140a6dea2: mov r13, qword ptr [rbp - 0x170]
    r13 = v8441;

    // 0x140a6dea9: mov r9, qword ptr [rbp - 0x90]
    r9 = v8324;

    // 0x140a6deb0: sub r13, r9
    r13 = t450;

    // 0x140a6deb3: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v13147;

    // 0x140a6deba: imul r13, rsi
    r13 = t451;

    // 0x140a6debe: add r13, r9
    r13 = t452;

    // 0x140a6dec1: imul rsi, qword ptr [rbp - 0x60]
    rsi = t453;

    // 0x140a6dec6: add rsi, qword ptr [rbp - 0xf0]
    rsi = t454;

    // 0x140a6decd: mov r9, rsi
    r9 = v14775;

    // 0x140a6ded0: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8467;

    // 0x140a6ded7: mov r14, qword ptr [rbp - 0x70]
    r14 = v13787;

    // 0x140a6dedb: sub rsi, r14
    rsi = v14785;

    // 0x140a6dede: mov bl, byte ptr [rbp - 4]
    rbx = t455;

    // 0x140a6dee1: mov r10d, r12d
    r10 = t456;

    // 0x140a6dee4: or bl, r12b
    rbx = t457;

    // 0x140a6deeb: or r10b, r8b
    r10 = t458;

    // 0x140a6deee: mov r11, qword ptr [rbp - 0x130]
    r11 = v10553;

    // 0x140a6defc: mov r12, qword ptr [rbp - 0x160]
    r12 = v7625;

    // 0x140a6df03: mov r11, qword ptr [rbp - 0x100]
    r11 = v11571;

    // 0x140a6df0e: mov r15, qword ptr [rbp - 0xf8]
    r15 = v11925;

    // 0x140a6df1a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v12560;

    // 0x140a6df26: mov r15, qword ptr [rbp - 0x78]
    r15 = v12941;

    // 0x140a6df2f: mov r15, qword ptr [rbp - 0x80]
    r15 = v13055;

    // 0x140a6df38: mov r15, qword ptr [rbp - 0x68]
    r15 = v13169;

    // 0x140a6df44: mov r15, qword ptr [rbp - 0x40]
    r15 = v13188;

    // 0x140a6df50: mov r15, qword ptr [rbp - 0x50]
    r15 = v14299;

    // 0x140a6df99: mov r9, qword ptr [rbp - 0x10]
    r9 = v10219;

    // 0x140a6dfa5: mov r8, qword ptr [rbp - 0x28]
    r8 = v11046;

    // 0x140a6dfb1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11492;

    // 0x140a6dfbb: add rcx, r14
    rcx = v14787;

    // 0x140a6dfc6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v8311;

    // 0x140a6dfcd: mov rdx, qword ptr [rbp - 0x150]
    rdx = v10096;

    // 0x140a6dfd4: lea rax, [rsi + rdx]
    rax = t459;

    // 0x140a6dfe2: sub rcx, rax
    rcx = t460;

    // 0x140a6dfe9: add rdx, rcx
    rdx = v15087;

    // 0x140a6dfec: mov rdi, rdx
    rdi = v15105;

    // 0x140a6dff9: sub rdx, rdi
    rdx = t461;

    // 0x140a6dffc: add rcx, rax
    rcx = v15089;

    // 0x140a6e009: add rax, rcx
    rax = t462;

    // 0x140a6e010: add rax, rdx
    rax = v15135;

    // 0x140a6e048: imul r10, r9
    r10 = t463;

    // 0x140a6e056: add rax, r10
    rax = t464;

    // 0x140a6e059: imul rax, qword ptr [rbp - 0x38]
    rax = v15211;

    // 0x140a6e05e: sub r10, rax
    r10 = t465;

    // 0x140a6e06b: add rcx, r10
    rcx = t466;

    // 0x140a6e073: sub r10, rcx
    r10 = v15223;

    // 0x140a6e080: add rdx, r10
    rdx = t467;

    // 0x140a6e083: imul rdx, qword ptr [rbp - 0x88]
    rdx = v15255;

    // 0x140a6e08b: sub r10, rdx
    r10 = t468;

    // 0x140a6e098: add rsi, r10
    rsi = t469;

    // 0x140a6e09f: sub r10, rsi
    r10 = v15267;

    // 0x140a6e0ac: add rdi, r10
    rdi = t470;

    // 0x140a6e0be: imul r9, r8
    r9 = t471;

    // 0x140a6e0c2: sub r10, rdi
    r10 = v15289;

    // 0x140a6e0c5: add r10, r8
    r10 = t472;

    // 0x140a6e0cc: add r9, qword ptr [rbp - 0xa8]
    r9 = t473;

    // 0x140a6e0d3: add r9, rax
    r9 = t474;

    // 0x140a6e0d6: add r9, rcx
    r9 = v15345;

    // 0x140a6e0d9: add r9, rdx
    r9 = t475;

    // 0x140a6e0dc: add r9, rsi
    r9 = v15361;

    // 0x140a6e0df: add r9, rdi
    r9 = v15369;

    // 0x140a6e0e2: add r9, r10
    r9 = v15377;

    // 0x140a6e0e5: add r9, r11
    r9 = t476;

    // 0x140a6e0f2: add rax, r9
    rax = t477;

    // 0x140a6e0fc: pop rbp
    rbp = v7598;

    // 0x1403c7a94: mov rsp, r12
    rsp = v14827;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14842;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14855;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14868;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14881;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14894;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14920;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14469;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14579;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14737;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14648;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14763;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14783;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15066;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v15443;

    // 0x14014ff7b: mov rax, rcx
    rax = v15437;

    // 0x14014ff88: mov r10, rsi
    r10 = v15571;

    // 0x14014ff8b: imul r10, r8
    r10 = t478;

    // 0x14014ff8f: mov rbx, r10
    rbx = v15579;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t479;

    // 0x14014ff96: mov rcx, r10
    rcx = v15579;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t480;

    // 0x14014ff9d: shr rbx, cl
    rbx = t481;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v15493;

    // 0x14014ffa3: xor rbx, r10
    rbx = t482;

    // 0x14014ffa6: imul rbx, r8
    rbx = t483;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t484;

    // 0x14014ffad: shl rax, 0x30
    rax = t485;

    // 0x14014ffb1: or rax, r9
    rax = t486;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t487;

    // 0x14014ffc9: neg rcx
    rcx = t488;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t489;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t490;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t491;

    // 0x14014fff8: imul rdx, rbx
    rdx = t492;

    // 0x140150003: sub r9, rdx
    r9 = t493;

    // 0x140150006: mov rdx, rax
    rdx = v15635;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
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
    *(uint8_t*)0x7fff001fee77 = t501;
    *(uint8_t*)0x7fff001fee76 = t502;
    *(uint8_t*)0x7fff001fee75 = t503;
    *(uint8_t*)0x7fff001fee74 = t504;
    *(uint8_t*)0x7fff001fee73 = t505;
    *(uint8_t*)0x7fff001fee72 = t506;
    *(uint8_t*)0x7fff001fee71 = t507;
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
    *(uint8_t*)0x7fff001fee97 = t508;
    *(uint8_t*)0x7fff001fee96 = t509;
    *(uint8_t*)0x7fff001fee95 = t510;
    *(uint8_t*)0x7fff001fee94 = t511;
    *(uint8_t*)0x7fff001fee93 = t512;
    *(uint8_t*)0x7fff001fee92 = t513;
    *(uint8_t*)0x7fff001fee91 = t514;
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
    *(uint8_t*)0x7fff001feecf = t515;
    *(uint8_t*)0x7fff001feece = t516;
    *(uint8_t*)0x7fff001feecd = t517;
    *(uint8_t*)0x7fff001feecc = t518;
    *(uint8_t*)0x7fff001feecb = t519;
    *(uint8_t*)0x7fff001feeca = t520;
    *(uint8_t*)0x7fff001feec9 = t521;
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
    *(uint8_t*)0x7fff001fee27 = t522;
    *(uint8_t*)0x7fff001fee26 = t523;
    *(uint8_t*)0x7fff001fee25 = t524;
    *(uint8_t*)0x7fff001fee24 = t525;
    *(uint8_t*)0x7fff001fee23 = t526;
    *(uint8_t*)0x7fff001fee22 = t527;
    *(uint8_t*)0x7fff001fee21 = t528;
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
    *(uint8_t*)0x7fff001fef2f = t529;
    *(uint8_t*)0x7fff001fef2e = t530;
    *(uint8_t*)0x7fff001fef2d = t531;
    *(uint8_t*)0x7fff001fef2c = t532;
    *(uint8_t*)0x7fff001fef2b = t533;
    *(uint8_t*)0x7fff001fef2a = t534;
    *(uint8_t*)0x7fff001fef29 = t535;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t536;
    *(uint8_t*)0x7fff001fef3e = t537;
    *(uint8_t*)0x7fff001fef3d = t538;
    *(uint8_t*)0x7fff001fef3c = t539;
    *(uint8_t*)0x7fff001fef3b = t540;
    *(uint8_t*)0x7fff001fef3a = t541;
    *(uint8_t*)0x7fff001fef39 = t542;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t543;
    *(uint8_t*)0x7fff001fef46 = t544;
    *(uint8_t*)0x7fff001fef45 = t545;
    *(uint8_t*)0x7fff001fef44 = t546;
    *(uint8_t*)0x7fff001fef43 = t547;
    *(uint8_t*)0x7fff001fef42 = t548;
    *(uint8_t*)0x7fff001fef41 = t549;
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
    *(uint8_t*)0x7fff001fef67 = t550;
    *(uint8_t*)0x7fff001fef66 = t551;
    *(uint8_t*)0x7fff001fef65 = t552;
    *(uint8_t*)0x7fff001fef64 = t553;
    *(uint8_t*)0x7fff001fef63 = t554;
    *(uint8_t*)0x7fff001fef62 = t555;
    *(uint8_t*)0x7fff001fef61 = t556;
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
    *(uint8_t*)0x7fff001fef97 = t557;
    *(uint8_t*)0x7fff001fef96 = t558;
    *(uint8_t*)0x7fff001fef95 = t559;
    *(uint8_t*)0x7fff001fef94 = t560;
    *(uint8_t*)0x7fff001fef93 = t561;
    *(uint8_t*)0x7fff001fef92 = t562;
    *(uint8_t*)0x7fff001fef91 = t563;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t564;
    *(uint8_t*)0x7fff001fef9e = t565;
    *(uint8_t*)0x7fff001fef9d = t566;
    *(uint8_t*)0x7fff001fef9c = t567;
    *(uint8_t*)0x7fff001fef9b = t568;
    *(uint8_t*)0x7fff001fef9a = t569;
    *(uint8_t*)0x7fff001fef99 = t570;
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
    *(uint8_t*)0x7fff001fefb7 = t571;
    *(uint8_t*)0x7fff001fefb6 = t572;
    *(uint8_t*)0x7fff001fefb5 = t573;
    *(uint8_t*)0x7fff001fefb4 = t574;
    *(uint8_t*)0x7fff001fefb3 = t575;
    *(uint8_t*)0x7fff001fefb2 = t576;
    *(uint8_t*)0x7fff001fefb1 = t577;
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

    // 0x1403b819b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416f4c60: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416f4c6e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1416f4c83: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140fcd613: push rbp
    *(uint8_t*)0x7fff001fee37 = t550;
    *(uint8_t*)0x7fff001fee36 = t551;
    *(uint8_t*)0x7fff001fee35 = t552;
    *(uint8_t*)0x7fff001fee34 = t553;
    *(uint8_t*)0x7fff001fee33 = t554;
    *(uint8_t*)0x7fff001fee32 = t555;
    *(uint8_t*)0x7fff001fee31 = t556;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fcd647: cmp r10, rax
    *(bytes<0>*)<sym> = 0xba1c519d109f9431;

    // 0x140fcd64e: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2835;

    // 0x140fcd65e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xba1c519d109f9432;

    // 0x140fcd668: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2865;

    // 0x140fcd678: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdaf389c72e045cde;

    // 0x140fcd67f: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2897;

    // 0x140fcd697: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdaf389c72e045cdd;

    // 0x140fcd6a1: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v2929;

    // 0x140fcd6cb: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2976;

    // 0x140fcd6dc: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3008;

    // 0x140fcd725: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3088;

    // 0x140fcd762: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v2910;

    // 0x140fcd7bb: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3114;

    // 0x140fcd7d6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd10280c29b84b621;

    // 0x140fcd7dd: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v3338;

    // 0x140fcd7fb: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3369;

    // 0x140fcd815: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3398;

    // 0x140fcd829: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v3086;

    // 0x140fcd888: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t578;
    *(uint8_t*)0x7fff001fed26 = t579;
    *(uint8_t*)0x7fff001fed25 = t580;
    *(uint8_t*)0x7fff001fed24 = t581;
    *(uint8_t*)0x7fff001fed23 = t582;
    *(uint8_t*)0x7fff001fed22 = t583;
    *(uint8_t*)0x7fff001fed21 = t584;
    *(uint64_t*)0x7fff001fed20 = v3537;

    // 0x140fcd88f: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3427;

    // 0x140fcd89d: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3563;

    // 0x140fcd8b2: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3580;

    // 0x140fcd8b9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t585;
    *(uint8_t*)0x7fff001fed2e = t586;
    *(uint8_t*)0x7fff001fed2d = t587;
    *(uint8_t*)0x7fff001fed2c = t588;
    *(uint8_t*)0x7fff001fed2b = t589;
    *(uint8_t*)0x7fff001fed2a = t590;
    *(uint8_t*)0x7fff001fed29 = t591;
    *(uint64_t*)0x7fff001fed28 = v3595;

    // 0x140fcd8cb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t592;
    *(uint8_t*)0x7fff001fedf6 = t593;
    *(uint8_t*)0x7fff001fedf5 = t594;
    *(uint8_t*)0x7fff001fedf4 = t595;
    *(uint8_t*)0x7fff001fedf3 = t596;
    *(uint8_t*)0x7fff001fedf2 = t597;
    *(uint8_t*)0x7fff001fedf1 = t598;
    *(uint64_t*)0x7fff001fedf0 = v3616;

    // 0x140fcd8e4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t599;
    *(uint8_t*)0x7fff001fed66 = t600;
    *(uint8_t*)0x7fff001fed65 = t601;
    *(uint8_t*)0x7fff001fed64 = t602;
    *(uint8_t*)0x7fff001fed63 = t603;
    *(uint8_t*)0x7fff001fed62 = t604;
    *(uint8_t*)0x7fff001fed61 = t605;
    *(uint64_t*)0x7fff001fed60 = v3635;

    // 0x140fcd8f7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t606;
    *(uint8_t*)0x7fff001fed0e = t607;
    *(uint8_t*)0x7fff001fed0d = t608;
    *(uint8_t*)0x7fff001fed0c = t609;
    *(uint8_t*)0x7fff001fed0b = t610;
    *(uint8_t*)0x7fff001fed0a = t611;
    *(uint8_t*)0x7fff001fed09 = t612;
    *(uint64_t*)0x7fff001fed08 = v3656;

    // 0x140fcd914: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3681;

    // 0x140fcd927: cmp r10, rax
    *(bytes<0>*)<sym> = 0x64c36cf5b4b35c92;

    // 0x140fcd92d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3717;

    // 0x140fcd94e: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140fcd962: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x140fcd981: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3818;

    // 0x140fcd98d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3837;

    // 0x140fcd99f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3867;

    // 0x140fcda22: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4004;

    // 0x140fcda8a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4152;

    // 0x140fcdaa4: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t613;
    *(uint8_t*)0x7fff001fedbe = t614;
    *(uint8_t*)0x7fff001fedbd = t615;
    *(uint8_t*)0x7fff001fedbc = t616;
    *(uint8_t*)0x7fff001fedbb = t617;
    *(uint8_t*)0x7fff001fedba = t618;
    *(uint8_t*)0x7fff001fedb9 = t619;
    *(uint64_t*)0x7fff001fedb8 = v4189;

    // 0x140fcdabd: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4227;

    // 0x140fcdae8: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4276;

    // 0x140fcdaf5: cmp qword ptr [rbp - 0x10], rsi
    *(bytes<0>*)<sym> = v4004;

    // 0x140fcdb06: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4322;

    // 0x140fcdb0e: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t620;
    *(uint8_t*)0x7fff001fed46 = t621;
    *(uint8_t*)0x7fff001fed45 = t622;
    *(uint8_t*)0x7fff001fed44 = t623;
    *(uint8_t*)0x7fff001fed43 = t624;
    *(uint8_t*)0x7fff001fed42 = t625;
    *(uint8_t*)0x7fff001fed41 = t626;
    *(uint64_t*)0x7fff001fed40 = v4335;

    // 0x140fcdb19: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t627;
    *(uint8_t*)0x7fff001fedde = t628;
    *(uint8_t*)0x7fff001feddd = t629;
    *(uint8_t*)0x7fff001feddc = t630;
    *(uint8_t*)0x7fff001feddb = t631;
    *(uint8_t*)0x7fff001fedda = t632;
    *(uint8_t*)0x7fff001fedd9 = t633;
    *(uint64_t*)0x7fff001fedd8 = v4348;

    // 0x140fcdb24: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t634;
    *(uint8_t*)0x7fff001fed3e = t635;
    *(uint8_t*)0x7fff001fed3d = t636;
    *(uint8_t*)0x7fff001fed3c = t637;
    *(uint8_t*)0x7fff001fed3b = t638;
    *(uint8_t*)0x7fff001fed3a = t639;
    *(uint8_t*)0x7fff001fed39 = t640;
    *(uint64_t*)0x7fff001fed38 = v4361;

    // 0x140fcdb32: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t641;
    *(uint8_t*)0x7fff001fed1e = t642;
    *(uint8_t*)0x7fff001fed1d = t643;
    *(uint8_t*)0x7fff001fed1c = t644;
    *(uint8_t*)0x7fff001fed1b = t645;
    *(uint8_t*)0x7fff001fed1a = t646;
    *(uint8_t*)0x7fff001fed19 = t647;
    *(uint64_t*)0x7fff001fed18 = v4374;

    // 0x140fcdb47: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t648;
    *(uint8_t*)0x7fff001fed7e = t649;
    *(uint8_t*)0x7fff001fed7d = t650;
    *(uint8_t*)0x7fff001fed7c = t651;
    *(uint8_t*)0x7fff001fed7b = t652;
    *(uint8_t*)0x7fff001fed7a = t653;
    *(uint8_t*)0x7fff001fed79 = t654;
    *(uint64_t*)0x7fff001fed78 = v4389;

    // 0x140fcdb60: mov qword ptr [rdx + r13], r12
    *(uint64_t*)0x7fff001fed58 = v4406;

    // 0x140fcdb64: cmp rbx, rsi
    *(bytes<0>*)<sym> = v4267;

    // 0x140fcdb72: mov qword ptr [r14 + rdx], rsi
    *(uint8_t*)0x7fff001fed5f = t655;
    *(uint8_t*)0x7fff001fed5e = t656;
    *(uint8_t*)0x7fff001fed5d = t657;
    *(uint8_t*)0x7fff001fed5c = t658;
    *(uint8_t*)0x7fff001fed5b = t659;
    *(uint8_t*)0x7fff001fed5a = t660;
    *(uint8_t*)0x7fff001fed59 = t661;
    *(uint64_t*)0x7fff001fed58 = v4437;

    // 0x140fcdb91: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fcdba4: cmp rdx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fcdbe1: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4539;

    // 0x140fcdc23: mov qword ptr [r15 + rcx], rax
    *(uint64_t*)0x7fff001fed58 = v4619;

    // 0x140fcdc5a: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4691;

    // 0x140fcdca7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t662;
    *(uint8_t*)0x7fff001fedb6 = t663;
    *(uint8_t*)0x7fff001fedb5 = t664;
    *(uint8_t*)0x7fff001fedb4 = t665;
    *(uint8_t*)0x7fff001fedb3 = t666;
    *(uint8_t*)0x7fff001fedb2 = t667;
    *(uint8_t*)0x7fff001fedb1 = t668;
    *(uint64_t*)0x7fff001fedb0 = v4782;

    // 0x140fcdcea: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t669;
    *(uint8_t*)0x7fff001fedbe = t670;
    *(uint8_t*)0x7fff001fedbd = t671;
    *(uint8_t*)0x7fff001fedbc = t672;
    *(uint8_t*)0x7fff001fedbb = t673;
    *(uint8_t*)0x7fff001fedba = t674;
    *(uint8_t*)0x7fff001fedb9 = t675;
    *(uint64_t*)0x7fff001fedb8 = v4862;

    // 0x140fcdd11: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4902;

    // 0x140fcdd73: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t676;
    *(uint8_t*)0x7fff001fedc6 = t677;
    *(uint8_t*)0x7fff001fedc5 = t678;
    *(uint8_t*)0x7fff001fedc4 = t679;
    *(uint8_t*)0x7fff001fedc3 = t680;
    *(uint8_t*)0x7fff001fedc2 = t681;
    *(uint8_t*)0x7fff001fedc1 = t682;
    *(uint64_t*)0x7fff001fedc0 = v5021;

    // 0x140fcddb0: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t683;
    *(uint8_t*)0x7fff001fedae = t684;
    *(uint8_t*)0x7fff001fedad = t685;
    *(uint8_t*)0x7fff001fedac = t686;
    *(uint8_t*)0x7fff001fedab = t687;
    *(uint8_t*)0x7fff001fedaa = t688;
    *(uint8_t*)0x7fff001feda9 = t689;
    *(uint64_t*)0x7fff001feda8 = v5101;

    // 0x140fcde95: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5367;

    // 0x140fcdedf: cmp r9, rcx
    *(bytes<0>*)<sym> = t690;

    // 0x140fcdfe7: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v5481;

    // 0x140fce010: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5802;

    // 0x140fce05a: cmp r14, rcx
    *(bytes<0>*)<sym> = t691;

    // 0x140fce0cc: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v5916;

    // 0x140fce0da: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6059;

    // 0x140fce11b: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v5083;

    // 0x140fce13d: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v6197;

    // 0x140fce180: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6271;

    // 0x140fce1d0: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v6226;

    // 0x140fce1fa: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6430;

    // 0x140fce222: mov qword ptr [rbx], r15
    *(uint64_t*)0x7fff001fee40 = v6477;

    // 0x140fce225: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t692;
    *(uint8_t*)0x7fff001fee4e = t693;
    *(uint8_t*)0x7fff001fee4d = t694;
    *(uint8_t*)0x7fff001fee4c = t695;
    *(uint8_t*)0x7fff001fee4b = t696;
    *(uint8_t*)0x7fff001fee4a = t697;
    *(uint8_t*)0x7fff001fee49 = t698;
    *(uint64_t*)0x7fff001fee48 = v6228;

    // 0x140fce229: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t699;
    *(uint8_t*)0x7fff001fee76 = t700;
    *(uint8_t*)0x7fff001fee75 = t701;
    *(uint8_t*)0x7fff001fee74 = t702;
    *(uint8_t*)0x7fff001fee73 = t703;
    *(uint8_t*)0x7fff001fee72 = t704;
    *(uint8_t*)0x7fff001fee71 = t705;
    *(uint64_t*)0x7fff001fee70 = v6389;

    // 0x140fce236: movzx eax, dil
    *(bytes<0>*)<sym> = t706;
    *(bytes<0>*)<sym> = t707;

    // 0x140fce23f: and edi, eax
    *(bytes<0>*)<sym> = t708;

    // 0x140fce24b: mov qword ptr [rbx + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t709;
    *(uint8_t*)0x7fff001fee8e = t710;
    *(uint8_t*)0x7fff001fee8d = t711;
    *(uint8_t*)0x7fff001fee8c = t712;
    *(uint8_t*)0x7fff001fee8b = t713;
    *(uint8_t*)0x7fff001fee8a = t714;
    *(uint8_t*)0x7fff001fee89 = t715;
    *(uint64_t*)0x7fff001fee88 = v6550;

    // 0x140fce27f: mov qword ptr [rbx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t716;
    *(uint8_t*)0x7fff001fee96 = t717;
    *(uint8_t*)0x7fff001fee95 = t718;
    *(uint8_t*)0x7fff001fee94 = t719;
    *(uint8_t*)0x7fff001fee93 = t720;
    *(uint8_t*)0x7fff001fee92 = t721;
    *(uint8_t*)0x7fff001fee91 = t722;
    *(uint64_t*)0x7fff001fee90 = v6626;

    // 0x140fce2ea: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v6717;

    // 0x140fce316: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t723;
    *(uint8_t*)0x7fff001fee16 = t724;
    *(uint8_t*)0x7fff001fee15 = t725;
    *(uint8_t*)0x7fff001fee14 = t726;
    *(uint8_t*)0x7fff001fee13 = t727;
    *(uint8_t*)0x7fff001fee12 = t728;
    *(uint8_t*)0x7fff001fee11 = t729;
    *(uint64_t*)0x7fff001fee10 = v6777;

    // 0x140fce339: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6824;

    // 0x140fce3bc: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6957;

    // 0x140fce3fb: mov qword ptr [rdx + 0xa8], r12
    *(uint64_t*)0x7fff001feee8 = v7019;

    // 0x140fce413: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t730;
    *(uint8_t*)0x7fff001fef2e = t731;
    *(uint8_t*)0x7fff001fef2d = t732;
    *(uint8_t*)0x7fff001fef2c = t733;
    *(uint8_t*)0x7fff001fef2b = t734;
    *(uint8_t*)0x7fff001fef2a = t735;
    *(uint8_t*)0x7fff001fef29 = t736;
    *(uint64_t*)0x7fff001fef28 = v7064;

    // 0x140fce496: mov qword ptr [rdx + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7198;

    // 0x140fce4cb: mov qword ptr [rdx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t737;
    *(uint8_t*)0x7fff001fef3e = t738;
    *(uint8_t*)0x7fff001fef3d = t739;
    *(uint8_t*)0x7fff001fef3c = t740;
    *(uint8_t*)0x7fff001fef3b = t741;
    *(uint8_t*)0x7fff001fef3a = t742;
    *(uint8_t*)0x7fff001fef39 = t743;
    *(uint64_t*)0x7fff001fef38 = v7249;

    // 0x140fce531: mov qword ptr [rdx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t744;
    *(uint8_t*)0x7fff001fef46 = t745;
    *(uint8_t*)0x7fff001fef45 = t746;
    *(uint8_t*)0x7fff001fef44 = t747;
    *(uint8_t*)0x7fff001fef43 = t748;
    *(uint8_t*)0x7fff001fef42 = t749;
    *(uint8_t*)0x7fff001fef41 = t750;
    *(uint64_t*)0x7fff001fef40 = v7335;

    // 0x140fce565: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t751;
    *(uint8_t*)0x7fff001fefb6 = t752;
    *(uint8_t*)0x7fff001fefb5 = t753;
    *(uint8_t*)0x7fff001fefb4 = t754;
    *(uint8_t*)0x7fff001fefb3 = t755;
    *(uint8_t*)0x7fff001fefb2 = t756;
    *(uint8_t*)0x7fff001fefb1 = t757;
    *(uint64_t*)0x7fff001fefb0 = v7406;

    // 0x140fce59b: mov qword ptr [rdx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7467;

    // 0x140a6c91d: push rbp
    *(uint8_t*)0x7fff001fee37 = t758;
    *(uint8_t*)0x7fff001fee36 = t759;
    *(uint8_t*)0x7fff001fee35 = t760;
    *(uint8_t*)0x7fff001fee34 = t761;
    *(uint8_t*)0x7fff001fee33 = t762;
    *(uint8_t*)0x7fff001fee32 = t763;
    *(uint8_t*)0x7fff001fee31 = t764;
    *(uint64_t*)0x7fff001fee30 = v7598;

    // 0x140a6c930: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t765;
    *(uint8_t*)0x7fff001fedb6 = t766;
    *(uint8_t*)0x7fff001fedb5 = t767;
    *(uint8_t*)0x7fff001fedb4 = t768;
    *(uint8_t*)0x7fff001fedb3 = t769;
    *(uint8_t*)0x7fff001fedb2 = t770;
    *(uint8_t*)0x7fff001fedb1 = t771;
    *(uint64_t*)0x7fff001fedb0 = v7627;

    // 0x140a6c950: cmp r11, rax
    *(bytes<0>*)<sym> = 0xda9716ba87e90385;

    // 0x140a6c953: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140a6c963: cmp r11, rax
    *(bytes<0>*)<sym> = 0xda9716ba87e90386;

    // 0x140a6c969: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7683;

    // 0x140a6c97b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x664c82b3c2a8347d;

    // 0x140a6c97e: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140a6c98e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x664c82b3c2a8347e;

    // 0x140a6c994: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7731;

    // 0x140a6c9a0: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7744;

    // 0x140a6ca30: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ca38: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ca77: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ca8b: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ca99: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6caa5: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6cad2: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0xad;
    *(uint8_t*)0x7fff001fecde = 0xb2;
    *(uint8_t*)0x7fff001fecdd = 0x35;
    *(uint8_t*)0x7fff001fecdc = 0xed;
    *(uint8_t*)0x7fff001fecdb = 0x1a;
    *(uint8_t*)0x7fff001fecda = 0x76;
    *(uint8_t*)0x7fff001fecd9 = 0x57;
    *(uint64_t*)0x7fff001fecd8 = v8169;

    // 0x140a6caf5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x46ff5657d3108743;

    // 0x140a6caf8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140a6cb08: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x46ff5657d3108744;

    // 0x140a6cb25: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8247;

    // 0x140a6cb53: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x89;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x6a;
    *(uint8_t*)0x7fff001fed63 = 0xe;
    *(uint8_t*)0x7fff001fed62 = 0xd8;
    *(uint8_t*)0x7fff001fed61 = 0x48;
    *(uint64_t*)0x7fff001fed60 = v8311;

    // 0x140a6cb5e: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t772;
    *(uint8_t*)0x7fff001feda6 = t773;
    *(uint8_t*)0x7fff001feda5 = t774;
    *(uint8_t*)0x7fff001feda4 = t775;
    *(uint8_t*)0x7fff001feda3 = t776;
    *(uint8_t*)0x7fff001feda2 = t777;
    *(uint8_t*)0x7fff001feda1 = t778;
    *(uint64_t*)0x7fff001feda0 = v8324;

    // 0x140a6cb69: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t779;
    *(uint8_t*)0x7fff001fed96 = t780;
    *(uint8_t*)0x7fff001fed95 = t781;
    *(uint8_t*)0x7fff001fed94 = t782;
    *(uint8_t*)0x7fff001fed93 = t783;
    *(uint8_t*)0x7fff001fed92 = t784;
    *(uint8_t*)0x7fff001fed91 = t785;
    *(uint64_t*)0x7fff001fed90 = v8337;

    // 0x140a6cb74: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t786;
    *(uint8_t*)0x7fff001fedbe = t787;
    *(uint8_t*)0x7fff001fedbd = t788;
    *(uint8_t*)0x7fff001fedbc = t789;
    *(uint8_t*)0x7fff001fedbb = t790;
    *(uint8_t*)0x7fff001fedba = t791;
    *(uint8_t*)0x7fff001fedb9 = t792;
    *(uint64_t*)0x7fff001fedb8 = v8350;

    // 0x140a6cb7f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t793;
    *(uint8_t*)0x7fff001fedee = t794;
    *(uint8_t*)0x7fff001feded = t795;
    *(uint8_t*)0x7fff001fedec = t796;
    *(uint8_t*)0x7fff001fedeb = t797;
    *(uint8_t*)0x7fff001fedea = t798;
    *(uint8_t*)0x7fff001fede9 = t799;
    *(uint64_t*)0x7fff001fede8 = v8363;

    // 0x140a6cb8a: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v8376;

    // 0x140a6cb98: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t800;
    *(uint8_t*)0x7fff001fede6 = t801;
    *(uint8_t*)0x7fff001fede5 = t802;
    *(uint8_t*)0x7fff001fede4 = t803;
    *(uint8_t*)0x7fff001fede3 = t804;
    *(uint8_t*)0x7fff001fede2 = t805;
    *(uint8_t*)0x7fff001fede1 = t806;
    *(uint64_t*)0x7fff001fede0 = v8389;

    // 0x140a6cba3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t807;
    *(uint8_t*)0x7fff001fed76 = t808;
    *(uint8_t*)0x7fff001fed75 = t809;
    *(uint8_t*)0x7fff001fed74 = t810;
    *(uint8_t*)0x7fff001fed73 = t811;
    *(uint8_t*)0x7fff001fed72 = t812;
    *(uint8_t*)0x7fff001fed71 = t813;
    *(uint64_t*)0x7fff001fed70 = v8402;

    // 0x140a6cbb1: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t814;
    *(uint8_t*)0x7fff001fecce = t815;
    *(uint8_t*)0x7fff001feccd = t816;
    *(uint8_t*)0x7fff001feccc = t817;
    *(uint8_t*)0x7fff001feccb = t818;
    *(uint8_t*)0x7fff001fecca = t819;
    *(uint8_t*)0x7fff001fecc9 = t820;
    *(uint64_t*)0x7fff001fecc8 = v8415;

    // 0x140a6cbbf: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t821;
    *(uint8_t*)0x7fff001fed6e = t822;
    *(uint8_t*)0x7fff001fed6d = t823;
    *(uint8_t*)0x7fff001fed6c = t824;
    *(uint8_t*)0x7fff001fed6b = t825;
    *(uint8_t*)0x7fff001fed6a = t826;
    *(uint8_t*)0x7fff001fed69 = t827;
    *(uint64_t*)0x7fff001fed68 = v8428;

    // 0x140a6cbcd: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t828;
    *(uint8_t*)0x7fff001fecc6 = t829;
    *(uint8_t*)0x7fff001fecc5 = t830;
    *(uint8_t*)0x7fff001fecc4 = t831;
    *(uint8_t*)0x7fff001fecc3 = t832;
    *(uint8_t*)0x7fff001fecc2 = t833;
    *(uint8_t*)0x7fff001fecc1 = t834;
    *(uint64_t*)0x7fff001fecc0 = v8441;

    // 0x140a6cbdb: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t835;
    *(uint8_t*)0x7fff001fedd6 = t836;
    *(uint8_t*)0x7fff001fedd5 = t837;
    *(uint8_t*)0x7fff001fedd4 = t838;
    *(uint8_t*)0x7fff001fedd3 = t839;
    *(uint8_t*)0x7fff001fedd2 = t840;
    *(uint8_t*)0x7fff001fedd1 = t841;
    *(uint64_t*)0x7fff001fedd0 = v8454;

    // 0x140a6cbe6: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t842;
    *(uint8_t*)0x7fff001fed7e = t843;
    *(uint8_t*)0x7fff001fed7d = t844;
    *(uint8_t*)0x7fff001fed7c = t845;
    *(uint8_t*)0x7fff001fed7b = t846;
    *(uint8_t*)0x7fff001fed7a = t847;
    *(uint8_t*)0x7fff001fed79 = t848;
    *(uint64_t*)0x7fff001fed78 = v8467;

    // 0x140a6cbf1: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v8480;

    // 0x140a6cc03: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v8236;

    // 0x140a6cc54: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8592;

    // 0x140a6cc8c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8649;

    // 0x140a6ccbf: cmp rax, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ccf1: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v7625;

    // 0x140a6cd69: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8795;

    // 0x140a6cde4: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x70;

    // 0x140a6ce3c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9197;

    // 0x140a6ced5: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v9161;

    // 0x140a6cee9: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v9399;

    // 0x140a6cf26: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v9450;

    // 0x140a6cf65: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x30;
    *(uint8_t*)0x7fff001fed16 = 0x87;
    *(uint8_t*)0x7fff001fed15 = 0xda;
    *(uint8_t*)0x7fff001fed14 = 0x91;
    *(uint8_t*)0x7fff001fed13 = 0xe8;
    *(uint8_t*)0x7fff001fed12 = 0x30;
    *(uint8_t*)0x7fff001fed11 = 0xb0;
    *(uint64_t*)0x7fff001fed10 = v9522;

    // 0x140a6cfca: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0xd1;
    *(uint8_t*)0x7fff001fecee = 0xde;
    *(uint8_t*)0x7fff001feced = 0xb0;
    *(uint8_t*)0x7fff001fecec = 0x25;
    *(uint8_t*)0x7fff001feceb = 0x4a;
    *(uint8_t*)0x7fff001fecea = 0xc3;
    *(uint8_t*)0x7fff001fece9 = 0xe9;
    *(uint64_t*)0x7fff001fece8 = v9670;

    // 0x140a6d067: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x14;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v9837;

    // 0x140a6d14b: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t849;
    *(uint8_t*)0x7fff001fece6 = t850;
    *(uint8_t*)0x7fff001fece5 = t851;
    *(uint8_t*)0x7fff001fece4 = t852;
    *(uint8_t*)0x7fff001fece3 = t853;
    *(uint8_t*)0x7fff001fece2 = t854;
    *(uint8_t*)0x7fff001fece1 = t855;
    *(uint64_t*)0x7fff001fece0 = v10096;

    // 0x140a6d1a1: cmp r10, rax
    *(bytes<0>*)<sym> = t856;

    // 0x140a6d1be: and eax, edi
    *(bytes<0>*)<sym> = t857;

    // 0x140a6d1c3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t858;
    *(uint8_t*)0x7fff001fee26 = t859;
    *(uint8_t*)0x7fff001fee25 = t860;
    *(uint8_t*)0x7fff001fee24 = t861;
    *(uint8_t*)0x7fff001fee23 = t862;
    *(uint8_t*)0x7fff001fee22 = t863;
    *(uint8_t*)0x7fff001fee21 = t864;
    *(uint64_t*)0x7fff001fee20 = v10219;

    // 0x140a6d278: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10432;

    // 0x140a6d290: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xf9;
    *(uint8_t*)0x7fff001fecf6 = 0xe9;
    *(uint8_t*)0x7fff001fecf5 = 0x2f;
    *(uint8_t*)0x7fff001fecf4 = 0x77;
    *(uint8_t*)0x7fff001fecf3 = 0xff;
    *(uint8_t*)0x7fff001fecf2 = 0xf3;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v10464;

    // 0x140a6d2dc: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xb3;
    *(uint8_t*)0x7fff001fed06 = 0xa6;
    *(uint8_t*)0x7fff001fed05 = 0xe5;
    *(uint8_t*)0x7fff001fed04 = 0xd0;
    *(uint8_t*)0x7fff001fed03 = 0xf6;
    *(uint8_t*)0x7fff001fed02 = 0x78;
    *(uint8_t*)0x7fff001fed01 = 0x8d;
    *(uint64_t*)0x7fff001fed00 = v10553;

    // 0x140a6d2f5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10577;

    // 0x140a6d3b4: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x14;
    *(uint8_t*)0x7fff001fed1e = 0x2e;
    *(uint8_t*)0x7fff001fed1d = 0xc5;
    *(uint8_t*)0x7fff001fed1c = 0x10;
    *(uint8_t*)0x7fff001fed1b = 0x9;
    *(uint8_t*)0x7fff001fed1a = 0xf0;
    *(uint8_t*)0x7fff001fed19 = 0xcc;
    *(uint64_t*)0x7fff001fed18 = v10806;

    // 0x140a6d3f7: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x75;
    *(uint8_t*)0x7fff001fed26 = 0x6f;
    *(uint8_t*)0x7fff001fed25 = 0xe;
    *(uint8_t*)0x7fff001fed24 = 0xcf;
    *(uint8_t*)0x7fff001fed23 = 0x16;
    *(uint8_t*)0x7fff001fed22 = 0x58;
    *(uint8_t*)0x7fff001fed21 = 0xb5;
    *(uint64_t*)0x7fff001fed20 = v10886;

    // 0x140a6d417: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10925;

    // 0x140a6d46d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x7c;
    *(uint8_t*)0x7fff001fed2e = 0x2a;
    *(uint8_t*)0x7fff001fed2d = 0x96;
    *(uint8_t*)0x7fff001fed2c = 0xe1;
    *(uint8_t*)0x7fff001fed2b = 0xba;
    *(uint8_t*)0x7fff001fed2a = 0xfd;
    *(uint8_t*)0x7fff001fed29 = 0x7e;
    *(uint64_t*)0x7fff001fed28 = v11022;

    // 0x140a6d4b3: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x4;
    *(uint8_t*)0x7fff001fed0e = 0x8;
    *(uint8_t*)0x7fff001fed0d = 0xa;
    *(uint8_t*)0x7fff001fed0c = 0xd1;
    *(uint8_t*)0x7fff001fed0b = 0x52;
    *(uint8_t*)0x7fff001fed0a = 0xbc;
    *(uint8_t*)0x7fff001fed09 = 0x6e;
    *(uint64_t*)0x7fff001fed08 = v11104;

    // 0x140a6d5e0: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11446;

    // 0x140a6d5f1: movzx ecx, r10b
    *(bytes<0>*)<sym> = t865;
    *(bytes<0>*)<sym> = t866;

    // 0x140a6d62f: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11492;

    // 0x140a6d636: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t867;
    *(uint8_t*)0x7fff001fed36 = t868;
    *(uint8_t*)0x7fff001fed35 = t869;
    *(uint8_t*)0x7fff001fed34 = t870;
    *(uint8_t*)0x7fff001fed33 = t871;
    *(uint8_t*)0x7fff001fed32 = t872;
    *(uint8_t*)0x7fff001fed31 = t873;
    *(uint64_t*)0x7fff001fed30 = v11571;

    // 0x140a6d66f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11644;

    // 0x140a6d67f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10212;

    // 0x140a6d696: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xa4;
    *(uint8_t*)0x7fff001fed86 = 0x7c;
    *(uint8_t*)0x7fff001fed85 = 0x25;
    *(uint8_t*)0x7fff001fed84 = 0x52;
    *(uint8_t*)0x7fff001fed83 = 0xb2;
    *(uint8_t*)0x7fff001fed82 = 0x91;
    *(uint8_t*)0x7fff001fed81 = 0x8e;
    *(uint64_t*)0x7fff001fed80 = v9707;

    // 0x140a6d6e2: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11046;

    // 0x140a6d700: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t874;
    *(uint8_t*)0x7fff001fed3e = t875;
    *(uint8_t*)0x7fff001fed3d = t876;
    *(uint8_t*)0x7fff001fed3c = t877;
    *(uint8_t*)0x7fff001fed3b = t878;
    *(uint8_t*)0x7fff001fed3a = t879;
    *(uint8_t*)0x7fff001fed39 = t880;
    *(uint64_t*)0x7fff001fed38 = v11925;

    // 0x140a6d70a: mov ecx, edi
    *(bytes<0>*)<sym> = t881;

    // 0x140a6d70c: and ecx, 0xebab89
    *(bytes<0>*)<sym> = t882;

    // 0x140a6d712: add ecx, ecx
    *(bytes<0>*)<sym> = t883;

    // 0x140a6d719: lea ebx, [r10 + rdx]
    *(bytes<0>*)<sym> = t884;

    // 0x140a6d723: and ebx, r13d
    *(bytes<0>*)<sym> = t885;

    // 0x140a6d726: neg ecx
    *(bytes<0>*)<sym> = t886;

    // 0x140a6d728: lea eax, [r10 + rcx]
    *(bytes<0>*)<sym> = t887;

    // 0x140a6d72c: add eax, 0x1ebab89
    *(bytes<0>*)<sym> = t888;

    // 0x140a6d731: and eax, r13d
    *(bytes<0>*)<sym> = t889;

    // 0x140a6d745: and ecx, 0xa5b06d
    *(bytes<0>*)<sym> = t890;

    // 0x140a6d74d: cmp ebx, edx
    *(bytes<0>*)<sym> = t891;

    // 0x140a6d755: cmp eax, ebx
    *(bytes<0>*)<sym> = t892;

    // 0x140a6d75a: add esi, edi
    *(bytes<0>*)<sym> = t893;

    // 0x140a6d762: lea r10d, [rsi + r11]
    *(bytes<0>*)<sym> = t894;

    // 0x140a6d769: sub r10d, ecx
    *(bytes<0>*)<sym> = t895;

    // 0x140a6d76c: sub r10d, edx
    *(bytes<0>*)<sym> = t896;

    // 0x140a6d779: and r8d, r13d
    *(bytes<0>*)<sym> = t897;

    // 0x140a6d77c: and r9d, r13d
    *(bytes<0>*)<sym> = t898;

    // 0x140a6d78d: and ebx, 0x3630
    *(bytes<0>*)<sym> = t899;

    // 0x140a6d796: cmp r8d, r11d
    *(bytes<0>*)<sym> = t900;

    // 0x140a6d7a0: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t901;

    // 0x140a6d7aa: and r11d, edi
    *(bytes<0>*)<sym> = t902;

    // 0x140a6d7ad: or r11d, r14d
    *(bytes<0>*)<sym> = t903;

    // 0x140a6d7b0: add ecx, edx
    *(bytes<0>*)<sym> = t904;

    // 0x140a6d7b2: neg ecx
    *(bytes<0>*)<sym> = t905;

    // 0x140a6d7b6: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t906;

    // 0x140a6d7c0: and esi, edx
    *(bytes<0>*)<sym> = t907;

    // 0x140a6d7c4: cmp r9d, r8d
    *(bytes<0>*)<sym> = t908;

    // 0x140a6d7ca: or ecx, esi
    *(bytes<0>*)<sym> = t909;

    // 0x140a6d7cc: or ecx, ebx
    *(bytes<0>*)<sym> = t910;

    // 0x140a6d7ce: add r11d, r10d
    *(bytes<0>*)<sym> = t911;

    // 0x140a6d7d1: sub r11d, ecx
    *(bytes<0>*)<sym> = t912;

    // 0x140a6d7d4: add r11d, 0x1b18
    *(bytes<0>*)<sym> = t913;

    // 0x140a6d7fc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t914;
    *(uint8_t*)0x7fff001fed46 = t915;
    *(uint8_t*)0x7fff001fed45 = t916;
    *(uint8_t*)0x7fff001fed44 = t917;
    *(uint8_t*)0x7fff001fed43 = t918;
    *(uint8_t*)0x7fff001fed42 = t919;
    *(uint8_t*)0x7fff001fed41 = t920;
    *(uint64_t*)0x7fff001fed40 = v12331;

    // 0x140a6d815: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t921;
    *(uint8_t*)0x7fff001fedd6 = t922;
    *(uint8_t*)0x7fff001fedd5 = t923;
    *(uint8_t*)0x7fff001fedd4 = t924;
    *(uint8_t*)0x7fff001fedd3 = t925;
    *(uint8_t*)0x7fff001fedd2 = t926;
    *(uint8_t*)0x7fff001fedd1 = t927;
    *(uint64_t*)0x7fff001fedd0 = v12371;

    // 0x140a6d88f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t928;
    *(uint8_t*)0x7fff001fed96 = t929;
    *(uint8_t*)0x7fff001fed95 = t930;
    *(uint8_t*)0x7fff001fed94 = t931;
    *(uint8_t*)0x7fff001fed93 = t932;
    *(uint8_t*)0x7fff001fed92 = t933;
    *(uint8_t*)0x7fff001fed91 = t934;
    *(uint64_t*)0x7fff001fed90 = v12560;

    // 0x140a6d924: movzx edi, byte ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t935;

    // 0x140a6d92b: sub edi, esi
    *(bytes<0>*)<sym> = t936;

    // 0x140a6d92d: add edi, 0x8b9db40f
    *(bytes<0>*)<sym> = t937;

    // 0x140a6d93a: mov ebx, r8d
    *(bytes<0>*)<sym> = t938;

    // 0x140a6d93d: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t939;

    // 0x140a6d985: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde551e73d6b70121;

    // 0x140a6d990: imul edx, edi
    *(bytes<0>*)<sym> = t940;

    // 0x140a6d993: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t941;

    // 0x140a6d996: add ecx, 0x74624bf1
    *(bytes<0>*)<sym> = t942;

    // 0x140a6d9c5: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t943;
    *(uint8_t*)0x7fff001fedbe = t944;
    *(uint8_t*)0x7fff001fedbd = t945;
    *(uint8_t*)0x7fff001fedbc = t946;
    *(uint8_t*)0x7fff001fedbb = t947;
    *(uint8_t*)0x7fff001fedba = t948;
    *(uint8_t*)0x7fff001fedb9 = t949;
    *(uint64_t*)0x7fff001fedb8 = v12941;

    // 0x140a6da09: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13033;

    // 0x140a6da17: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t950;
    *(uint8_t*)0x7fff001fedb6 = t951;
    *(uint8_t*)0x7fff001fedb5 = t952;
    *(uint8_t*)0x7fff001fedb4 = t953;
    *(uint8_t*)0x7fff001fedb3 = t954;
    *(uint8_t*)0x7fff001fedb2 = t955;
    *(uint8_t*)0x7fff001fedb1 = t956;
    *(uint64_t*)0x7fff001fedb0 = v13055;

    // 0x140a6da60: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t957;
    *(uint8_t*)0x7fff001fed4e = t958;
    *(uint8_t*)0x7fff001fed4d = t959;
    *(uint8_t*)0x7fff001fed4c = t960;
    *(uint8_t*)0x7fff001fed4b = t961;
    *(uint8_t*)0x7fff001fed4a = t962;
    *(uint8_t*)0x7fff001fed49 = t963;
    *(uint64_t*)0x7fff001fed48 = v13147;

    // 0x140a6da6e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t964;
    *(uint8_t*)0x7fff001fedce = t965;
    *(uint8_t*)0x7fff001fedcd = t966;
    *(uint8_t*)0x7fff001fedcc = t967;
    *(uint8_t*)0x7fff001fedcb = t968;
    *(uint8_t*)0x7fff001fedca = t969;
    *(uint8_t*)0x7fff001fedc9 = t970;
    *(uint64_t*)0x7fff001fedc8 = v13169;

    // 0x140a6da79: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v13188;

    // 0x140a6daa5: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6daae: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x140a6dadc: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6daec: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6dafb: test ecx, 0x1800001
    *(bytes<0>*)<sym> = 0x1800001;

    // 0x140a6db09: cmp r13d, edi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x140a6db2f: or eax, ecx
    *(bytes<0>*)<sym> = t971;

    // 0x140a6db31: lea r8d, [r15 + rcx]
    *(bytes<0>*)<sym> = t971;

    // 0x140a6db42: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t972;
    *(uint8_t*)0x7fff001fede6 = t973;
    *(uint8_t*)0x7fff001fede5 = t974;
    *(uint8_t*)0x7fff001fede4 = t975;
    *(uint8_t*)0x7fff001fede3 = t976;
    *(uint8_t*)0x7fff001fede2 = t977;
    *(uint8_t*)0x7fff001fede1 = t978;
    *(uint64_t*)0x7fff001fede0 = v13514;

    // 0x140a6db57: and edi, eax
    *(bytes<0>*)<sym> = t979;

    // 0x140a6db75: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t980;

    // 0x140a6db79: or esi, ecx
    *(bytes<0>*)<sym> = t980;

    // 0x140a6db7d: cmp edx, edi
    *(bytes<0>*)<sym> = t981;

    // 0x140a6db84: cmp r8d, edi
    *(bytes<0>*)<sym> = t981;

    // 0x140a6db8a: add r9d, eax
    *(bytes<0>*)<sym> = t982;

    // 0x140a6db90: and edi, ebx
    *(bytes<0>*)<sym> = t983;

    // 0x140a6db92: sub r9d, esi
    *(bytes<0>*)<sym> = t984;

    // 0x140a6db95: sub r9d, edx
    *(bytes<0>*)<sym> = t985;

    // 0x140a6db98: and ebx, r9d
    *(bytes<0>*)<sym> = t986;

    // 0x140a6dbb6: cmp r14d, edi
    *(bytes<0>*)<sym> = t987;

    // 0x140a6dbbd: add ecx, eax
    *(bytes<0>*)<sym> = t988;

    // 0x140a6dbbf: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t989;

    // 0x140a6dbcd: cmp ebx, edi
    *(bytes<0>*)<sym> = t990;

    // 0x140a6dbe4: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13787;

    // 0x140a6dbe8: add esi, edx
    *(bytes<0>*)<sym> = t991;

    // 0x140a6dbea: neg esi
    *(bytes<0>*)<sym> = t992;

    // 0x140a6dbec: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t993;

    // 0x140a6dc14: movzx eax, r11b
    *(bytes<0>*)<sym> = t994;
    *(bytes<0>*)<sym> = t995;

    // 0x140a6dc65: or ebx, r9d
    *(bytes<0>*)<sym> = t996;

    // 0x140a6dc68: cmp rdi, r11
    *(bytes<0>*)<sym> = v13951;

    // 0x140a6dc6b: adc r10d, r9d
    *(bytes<0>*)<sym> = t997;

    // 0x140a6dc71: cmp rdi, rax
    *(bytes<0>*)<sym> = t998;

    // 0x140a6dc74: sbb r10d, ebx
    *(bytes<0>*)<sym> = t999;

    // 0x140a6dccb: or ebx, r15d
    *(bytes<0>*)<sym> = t1000;

    // 0x140a6dcce: cmp rdx, r9
    *(bytes<0>*)<sym> = v14125;

    // 0x140a6dcd1: adc ecx, r15d
    *(bytes<0>*)<sym> = t1001;

    // 0x140a6dcd7: cmp rdx, rsi
    *(bytes<0>*)<sym> = t1002;

    // 0x140a6dcda: sbb ecx, ebx
    *(bytes<0>*)<sym> = t1003;

    // 0x140a6dcf4: mov qword ptr [rdx + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v14201;

    // 0x140a6dd2a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1004;
    *(uint8_t*)0x7fff001fede6 = t1005;
    *(uint8_t*)0x7fff001fede5 = t1006;
    *(uint8_t*)0x7fff001fede4 = t1007;
    *(uint8_t*)0x7fff001fede3 = t1008;
    *(uint8_t*)0x7fff001fede2 = t1009;
    *(uint8_t*)0x7fff001fede1 = t1010;
    *(uint64_t*)0x7fff001fede0 = v14299;

    // 0x140a6dd81: movzx edi, r9b
    *(bytes<0>*)<sym> = t1011;
    *(bytes<0>*)<sym> = t1012;

    // 0x140a6ddd3: mov ecx, r12d
    *(bytes<0>*)<sym> = t1013;

    // 0x140a6ddf2: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14527;

    // 0x140a6dee1: mov r10d, r12d
    *(bytes<0>*)<sym> = t1013;

    // 0x140a6df0a: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t1014;
    *(uint8_t*)0x7fff001fee46 = t1015;
    *(uint8_t*)0x7fff001fee45 = t1016;
    *(uint8_t*)0x7fff001fee44 = t1017;
    *(uint8_t*)0x7fff001fee43 = t1018;
    *(uint8_t*)0x7fff001fee42 = t1019;
    *(uint8_t*)0x7fff001fee41 = t1020;
    *(uint64_t*)0x7fff001fee40 = v14829;

    // 0x140a6df15: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t1021;
    *(uint8_t*)0x7fff001fee4e = t1022;
    *(uint8_t*)0x7fff001fee4d = t1023;
    *(uint8_t*)0x7fff001fee4c = t1024;
    *(uint8_t*)0x7fff001fee4b = t1025;
    *(uint8_t*)0x7fff001fee4a = t1026;
    *(uint8_t*)0x7fff001fee49 = t1027;
    *(uint64_t*)0x7fff001fee48 = v14842;

    // 0x140a6df21: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t1028;
    *(uint8_t*)0x7fff001fee76 = t1029;
    *(uint8_t*)0x7fff001fee75 = t1030;
    *(uint8_t*)0x7fff001fee74 = t1031;
    *(uint8_t*)0x7fff001fee73 = t1032;
    *(uint8_t*)0x7fff001fee72 = t1033;
    *(uint8_t*)0x7fff001fee71 = t1034;
    *(uint64_t*)0x7fff001fee70 = v14855;

    // 0x140a6df2a: mov qword ptr [r12 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t1035;
    *(uint8_t*)0x7fff001fee8e = t1036;
    *(uint8_t*)0x7fff001fee8d = t1037;
    *(uint8_t*)0x7fff001fee8c = t1038;
    *(uint8_t*)0x7fff001fee8b = t1039;
    *(uint8_t*)0x7fff001fee8a = t1040;
    *(uint8_t*)0x7fff001fee89 = t1041;
    *(uint64_t*)0x7fff001fee88 = v14868;

    // 0x140a6df33: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t1042;
    *(uint8_t*)0x7fff001fee96 = t1043;
    *(uint8_t*)0x7fff001fee95 = t1044;
    *(uint8_t*)0x7fff001fee94 = t1045;
    *(uint8_t*)0x7fff001fee93 = t1046;
    *(uint8_t*)0x7fff001fee92 = t1047;
    *(uint8_t*)0x7fff001fee91 = t1048;
    *(uint64_t*)0x7fff001fee90 = v14881;

    // 0x140a6df3c: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t1049;
    *(uint8_t*)0x7fff001feece = t1050;
    *(uint8_t*)0x7fff001feecd = t1051;
    *(uint8_t*)0x7fff001feecc = t1052;
    *(uint8_t*)0x7fff001feecb = t1053;
    *(uint8_t*)0x7fff001feeca = t1054;
    *(uint8_t*)0x7fff001feec9 = t1055;
    *(uint64_t*)0x7fff001feec8 = v14894;

    // 0x140a6df48: mov qword ptr [r12 + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v14907;

    // 0x140a6df54: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t1056;
    *(uint8_t*)0x7fff001fef2e = t1057;
    *(uint8_t*)0x7fff001fef2d = t1058;
    *(uint8_t*)0x7fff001fef2c = t1059;
    *(uint8_t*)0x7fff001fef2b = t1060;
    *(uint8_t*)0x7fff001fef2a = t1061;
    *(uint8_t*)0x7fff001fef29 = t1062;
    *(uint64_t*)0x7fff001fef28 = v14920;

    // 0x140a6df5c: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14469;

    // 0x140a6df64: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t1063;
    *(uint8_t*)0x7fff001fef3e = t1064;
    *(uint8_t*)0x7fff001fef3d = t1065;
    *(uint8_t*)0x7fff001fef3c = t1066;
    *(uint8_t*)0x7fff001fef3b = t1067;
    *(uint8_t*)0x7fff001fef3a = t1068;
    *(uint8_t*)0x7fff001fef39 = t1069;
    *(uint64_t*)0x7fff001fef38 = v14579;

    // 0x140a6df6c: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t1070;
    *(uint8_t*)0x7fff001fef46 = t1071;
    *(uint8_t*)0x7fff001fef45 = t1072;
    *(uint8_t*)0x7fff001fef44 = t1073;
    *(uint8_t*)0x7fff001fef43 = t1074;
    *(uint8_t*)0x7fff001fef42 = t1075;
    *(uint8_t*)0x7fff001fef41 = t1076;
    *(uint64_t*)0x7fff001fef40 = v14737;

    // 0x140a6df74: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v14648;

    // 0x140a6df7c: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t1077;
    *(uint8_t*)0x7fff001fef96 = t1078;
    *(uint8_t*)0x7fff001fef95 = t1079;
    *(uint8_t*)0x7fff001fef94 = t1080;
    *(uint8_t*)0x7fff001fef93 = t1081;
    *(uint8_t*)0x7fff001fef92 = t1082;
    *(uint8_t*)0x7fff001fef91 = t1083;
    *(uint64_t*)0x7fff001fef90 = v14763;

    // 0x140a6df84: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t1084;
    *(uint8_t*)0x7fff001fef9e = t1085;
    *(uint8_t*)0x7fff001fef9d = t1086;
    *(uint8_t*)0x7fff001fef9c = t1087;
    *(uint8_t*)0x7fff001fef9b = t1088;
    *(uint8_t*)0x7fff001fef9a = t1089;
    *(uint8_t*)0x7fff001fef99 = t1090;
    *(uint64_t*)0x7fff001fef98 = v14783;

    // 0x140a6dfbe: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15066;

    // 0x140a6e013: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1091;
    *(uint8_t*)0x7fff001fefde = t1092;
    *(uint8_t*)0x7fff001fefdd = t1093;
    *(uint8_t*)0x7fff001fefdc = t1094;
    *(uint8_t*)0x7fff001fefdb = t1095;
    *(uint8_t*)0x7fff001fefda = t1096;
    *(uint8_t*)0x7fff001fefd9 = t1097;
    *(uint64_t*)0x7fff001fefd8 = v15147;

    // 0x140a6e02f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v15176;

    // 0x1403c7a97: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x7a;
    *(uint64_t*)0x7fff001fee38 = 0x1403c7a9c;

    // 0x1403c7aa4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x7a;
    *(uint64_t*)0x7fff001feff8 = 0x1403c7aa8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1098;
    *(uint8_t*)0x7fff001feff6 = t1099;
    *(uint8_t*)0x7fff001feff5 = t1100;
    *(uint8_t*)0x7fff001feff4 = t1101;
    *(uint8_t*)0x7fff001feff3 = t1102;
    *(uint8_t*)0x7fff001feff2 = t1103;
    *(uint8_t*)0x7fff001feff1 = t1104;
    *(uint64_t*)0x7fff001feff0 = v15449;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1105;
    *(uint8_t*)0x7fff001fefee = t1106;
    *(uint8_t*)0x7fff001fefed = t1107;
    *(uint8_t*)0x7fff001fefec = t1108;
    *(uint8_t*)0x7fff001fefeb = t1109;
    *(uint8_t*)0x7fff001fefea = t1110;
    *(uint8_t*)0x7fff001fefe9 = t1111;
    *(uint64_t*)0x7fff001fefe8 = v15457;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1112;
    *(uint8_t*)0x7fff001fefe6 = t1113;
    *(uint8_t*)0x7fff001fefe5 = t1114;
    *(uint8_t*)0x7fff001fefe4 = t1115;
    *(uint8_t*)0x7fff001fefe3 = t1116;
    *(uint8_t*)0x7fff001fefe2 = t1117;
    *(uint8_t*)0x7fff001fefe1 = t1118;
    *(uint64_t*)0x7fff001fefe0 = v15489;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1119;
    *(uint8_t*)0x7fff001fefde = t1120;
    *(uint8_t*)0x7fff001fefdd = t1121;
    *(uint8_t*)0x7fff001fefdc = t1122;
    *(uint8_t*)0x7fff001fefdb = t1123;
    *(uint8_t*)0x7fff001fefda = t1124;
    *(uint8_t*)0x7fff001fefd9 = t1125;
    *(uint64_t*)0x7fff001fefd8 = v15487;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;
```
