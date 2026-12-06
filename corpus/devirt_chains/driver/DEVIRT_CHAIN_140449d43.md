# Devirtualized pseudocode — chain driver_140449d43

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140449d43` |
| seed | `0x37a8b952905e0465` |
| insns_emulated | `3714` |
| expected_insns | `1022` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cef7e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 999 |
| raw mem_writes | 6346 |
| stmts after lifting | 2233 |
| constant-only writes before fold | 1160 |
| constant-only writes after fold  | 1160 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 594 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cef80
```

## CSE common sub-expressions

```
    t1 = (v3898 ^ v3896)
    t2 = (v3902 * v3896)
    t3 = (v3913 >> 0x3c)
    t4 = (v3922 >> 0x20)
    t5 = (v3924 >> (zext<64>(extract<7:0>(v3915)) & 0x3f))
    t6 = (v3931 ^ v3909)
    t7 = (v3947 ^ v3945)
    t8 = (v3951 * v3945)
    t9 = (v3962 >> 0x3c)
   t10 = (v3971 >> 0x20)
   t11 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
   t12 = (v3938 * v3896)
   t13 = (v3980 ^ v3958)
   t14 = (v3991 * v3945)
   t15 = (v3987 ^ v3998)
   t16 = (v4011 ^ v4009)
   t17 = (v4024 * v4009)
   t18 = (v4035 >> 0x3c)
   t19 = (v4044 >> 0x20)
   t20 = (v4046 >> (zext<64>(extract<7:0>(v4037)) & 0x3f))
   t21 = (v4060 ^ v4002)
   t22 = (v4053 ^ v4031)
   t23 = (v4069 * v4009)
   t24 = (v4076 ^ v3998)
   t25 = (v4098 ^ v4080)
   t26 = (v4100 | v4062)
   t27 = (v4116 ^ v4114)
   t28 = (v4118 * v4114)
   t29 = (v4129 >> 0x3c)
   t30 = (v4138 >> 0x20)
   t31 = (v4140 >> (zext<64>(extract<7:0>(v4131)) & 0x3f))
   t32 = (v4147 ^ v4125)
   t33 = (v4154 * v4114)
   t34 = (v4161 ^ v3998)
   t35 = (v4172 ^ v4165)
   t36 = (v4174 | v4107)
   t37 = concat(0x0, ((v4195 == 1) ? 0x1 : 0x0))
   t38 = (v4538 >> 0x36)
   t39 = zext<?>(v4556)
   t40 = zext<?>(v4586)
   t41 = concat(0x0, (((~(v4603) & ~(v4607)) == 1) ? 0x1 : 0x0))
   t42 = (v4611 >> 0x1b)
   t43 = zext<?>(v4631)
   t44 = concat(0x0, ((v4652 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4656)
   t46 = zext<?>(v4709)
   t47 = concat(0x0, (((~(v4749) & ~(v4753)) == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4757)
   t49 = zext<?>(v4812)
   t50 = (v4506 >> 0x3f)
   t51 = zext<?>(v4843)
   t52 = (v4697 << 0x1b)
   t53 = (v4853 | v4587)
   t54 = (v4821 << 0x36)
   t55 = (v4860 & v4876)
   t56 = (v4878 | v4869)
   t57 = zext<?>(v4892)
   t58 = zext<?>(v4900)
   t59 = zext<?>(v4908)
   t60 = concat(extract<63:8>(v4909), (extract<7:0>(v4829) ^ extract<7:0>(v4900)))
   t61 = concat(extract<63:8>(v4909), ((extract<7:0>(v4829) ^ extract<7:0>(v4900)) & extract<7:0>(v4829)))
   t62 = (v4927 ^ v4925)
   t63 = (v4929 * v4925)
   t64 = (v4940 >> 0x3c)
   t65 = (v4949 >> 0x20)
   t66 = (v4951 >> (zext<64>(extract<7:0>(v4942)) & 0x3f))
   t67 = concat(extract<63:8>(v4909), (((extract<7:0>(v4829) ^ extract<7:0>(v4900)) & extract<7:0>(v4829)) ^ extract<7:0>(v4900)))
   t68 = (v4958 ^ v4936)
   t69 = (v4972 * v4925)
   t70 = (v4985 ^ v4983)
   t71 = (v4987 * v4983)
   t72 = (v4998 >> 0x3c)
   t73 = (v5007 >> 0x20)
   t74 = (v5009 >> (zext<64>(extract<7:0>(v5000)) & 0x3f))
   t75 = (v5016 ^ v4994)
   t76 = (v5023 * v4983)
   t77 = (v4979 ^ v5030)
   t78 = (v5041 ^ v5034)
   t79 = (v5052 ^ v5050)
   t80 = (v5054 * v5050)
   t81 = (v5065 >> 0x3c)
   t82 = (v5074 >> 0x20)
   t83 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
   t84 = (v5083 ^ v5061)
   t85 = (v5090 * v5050)
   t86 = (v5097 ^ v5030)
   t87 = (v5108 ^ v5101)
   t88 = (v4885 ^ v5117)
   t89 = (v5119 * v5117)
   t90 = (v5130 >> 0x3c)
   t91 = (v5139 >> 0x20)
   t92 = (v5141 >> (zext<64>(extract<7:0>(v5132)) & 0x3f))
   t93 = (v5110 | v5043)
   t94 = (v5148 ^ v5126)
   t95 = (v5162 * v5117)
   t96 = (v5169 ^ v5030)
   t97 = (v5180 ^ v5173)
   t98 = (v5182 | v5155)
   t99 = concat(extract<63:8>(v4909), ~((((extract<7:0>(v4829) ^ extract<7:0>(v4900)) & extract<7:0>(v4829)) ^ extract<7:0>(v4900))))
  t100 = concat(extract<63:8>(v5189), ((v5194 == 0) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v5189), (((v5194 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4829) ^ extract<7:0>(v4900)) & extract<7:0>(v4829)) ^ extract<7:0>(v4900)))))
  t102 = concat(extract<63:8>(v4829), (extract<7:0>(v4829) ^ (((v5194 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4829) ^ extract<7:0>(v4900)) & extract<7:0>(v4829)) ^ extract<7:0>(v4900))))))
  t103 = concat(extract<63:8>(v4829), ((extract<7:0>(v4829) ^ (((v5194 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4829) ^ extract<7:0>(v4900)) & extract<7:0>(v4829)) ^ extract<7:0>(v4900))))) & extract<7:0>(v4829)))
  t104 = concat(extract<63:8>(v4829), (((extract<7:0>(v4829) ^ (((v5194 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4829) ^ extract<7:0>(v4900)) & extract<7:0>(v4829)) ^ extract<7:0>(v4900))))) & extract<7:0>(v4829)) ^ (((v5194 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4829) ^ extract<7:0>(v4900)) & extract<7:0>(v4829)) ^ extract<7:0>(v4900))))))
  t105 = zext<?>(v5229)
  t106 = (v4405 * v5230)
  t107 = (v5242 - v5232)
  t108 = (v5232 + v4374)
  t109 = (v5306 * v5236)
  t110 = (v5333 + v5341)
  t111 = (v5349 + v5325)
  t112 = (v5463 * v5337)
  t113 = (v5505 + v5480)
  t114 = (v5639 ^ v5637)
  t115 = (v5641 * v5637)
  t116 = (v5652 >> 0x3c)
  t117 = (v5661 >> 0x20)
  t118 = (v5663 >> (zext<64>(extract<7:0>(v5654)) & 0x3f))
  t119 = (v5670 ^ v5648)
  t120 = (v5690 * v5637)
  t121 = (v5703 ^ v5701)
  t122 = (v5705 * v5701)
  t123 = (v5716 >> 0x3c)
  t124 = (v5725 >> 0x20)
  t125 = (v5727 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
  t126 = (v5734 ^ v5712)
  t127 = (v5741 * v5701)
  t128 = (v5748 ^ v5697)
  t129 = (v5759 + v5752)
  t130 = (v5771 ^ v5769)
  t131 = (v5773 * v5769)
  t132 = (v5784 >> 0x3c)
  t133 = (v5793 >> 0x20)
  t134 = (v5795 >> (zext<64>(extract<7:0>(v5786)) & 0x3f))
  t135 = (v5802 ^ v5780)
  t136 = (v5809 * v5769)
  t137 = (v5816 ^ v5697)
  t138 = (v5829 ^ v5827)
  t139 = (v5831 * v5827)
  t140 = (v5842 >> 0x3c)
  t141 = (v5851 >> 0x20)
  t142 = (v5853 >> (zext<64>(extract<7:0>(v5844)) & 0x3f))
  t143 = (v5867 ^ v5820)
  t144 = (v5860 ^ v5838)
  t145 = (v5876 * v5827)
  t146 = (v5883 ^ v5697)
  t147 = (v5894 ^ v5887)
  t148 = (v5896 | v5869)
  t149 = concat(0x0, ((v5915 == 1) ? 0x1 : 0x0))
  t150 = (v4508 ^ v5919)
  t151 = (v5921 * v5919)
  t152 = (v5932 >> 0x3c)
  t153 = (v5941 >> 0x20)
  t154 = (v5943 >> (zext<64>(extract<7:0>(v5934)) & 0x3f))
  t155 = (v5950 ^ v5928)
  t156 = (v5957 * v5919)
  t157 = (v5964 ^ v5697)
  t158 = concat(0x0, ((v5983 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v5989)
  t160 = (v5761 * v5990)
  t161 = (v6034 - v6008)
  t162 = (v6060 ^ v6056)
  t163 = (v6062 * v6056)
  t164 = (v6073 >> 0x3c)
  t165 = (v6082 >> 0x20)
  t166 = (v6084 >> (zext<64>(extract<7:0>(v6075)) & 0x3f))
  t167 = (v6091 ^ v6069)
  t168 = (v6107 ^ v6105)
  t169 = (v6109 * v6105)
  t170 = (v6120 >> 0x3c)
  t171 = (v6129 >> 0x20)
  t172 = (v6131 >> (zext<64>(extract<7:0>(v6122)) & 0x3f))
  t173 = (v6098 * v6056)
  t174 = (v6138 ^ v6116)
  t175 = (v6149 * v6105)
  t176 = (v6145 ^ v6156)
  t177 = (v6169 ^ v6167)
  t178 = (v6171 * v6167)
  t179 = (v6182 >> 0x3c)
  t180 = (v6191 >> 0x20)
  t181 = (v6193 >> (zext<64>(extract<7:0>(v6184)) & 0x3f))
  t182 = (v6207 ^ v6160)
  t183 = (v6200 ^ v6178)
  t184 = (v6216 * v6167)
  t185 = (v6223 ^ v6156)
  t186 = (v6234 ^ v6227)
  t187 = (v6236 | v6209)
  t188 = (v6252 ^ v6250)
  t189 = (v6254 * v6250)
  t190 = (v6265 >> 0x3c)
  t191 = (v6274 >> 0x20)
  t192 = (v6276 >> (zext<64>(extract<7:0>(v6267)) & 0x3f))
  t193 = (v6283 ^ v6261)
  t194 = (v6290 * v6250)
  t195 = (v6297 ^ v6156)
  t196 = (v6308 - v6048)
  t197 = (v6318 ^ v6301)
  t198 = concat(0x0, ((v6332 == 1) ? 0x1 : 0x0))
  t199 = (v6327 | v6243)
  t200 = concat(extract<63:8>(v6336), ((v6341 == 0) ? 0x1 : 0x0))
  t201 = (v6391 - v6389)
  t202 = -(v6389)
  t203 = (v6512 - v6048)
  t204 = (v6538 + v6530)
  t205 = (v6575 ^ v6573)
  t206 = (v6577 * v6573)
  t207 = (v6588 >> 0x3c)
  t208 = (v6597 >> 0x20)
  t209 = (v6599 >> (zext<64>(extract<7:0>(v6590)) & 0x3f))
  t210 = (v6613 + v6565)
  t211 = (v6606 ^ v6584)
  t212 = (v6627 * v6573)
  t213 = (v6634 ^ v3998)
  t214 = (v6638 - v6048)
  t215 = (v6685 + v6677)
  t216 = (v6048 + v4428)
  t217 = (v6731 + v6723)
  t218 = concat(0x0, ((v6828 == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v6832)
  t220 = zext<?>(v6844)
  t221 = concat(extract<63:8>(v6852), (v5228 ^ 0x1))
  t222 = zext<?>(v6862)
  t223 = zext<?>(v6865)
  t224 = zext<?>(v6875)
  t225 = (v6883 * v6764)
  t226 = (v6833 | v6842)
  t227 = (v6935 | v6863)
  t228 = (v6944 * v6918)
  t229 = (v6926 | v6863)
  t230 = (v7052 * v7061)
  t231 = (v7083 - v7069)
  t232 = (v7132 - v4506)
  t233 = (v7147 + v7139)
  t234 = zext<?>(v7163)
  t235 = zext<?>(v7168)
  t236 = zext<?>(v7176)
  t237 = zext<?>(v7179)
  t238 = zext<?>(v7187)
  t239 = zext<?>(v7196)
  t240 = zext<?>(v7199)
  t241 = zext<?>(v7207)
  t242 = zext<?>(v7216)
  t243 = zext<?>(v7225)
  t244 = zext<?>(v7234)
  t245 = (v7242 >> 0x1b)
  t246 = zext<?>(v7251)
  t247 = zext<?>(v7254)
  t248 = (v7262 >> 0x1a)
  t249 = zext<?>(v7271)
  t250 = concat(0x0, (((~(v7288) & ~(v7292)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v7304)
  t252 = zext<?>(v7315)
  t253 = zext<?>(v7324)
  t254 = (v7325 << 0x1b)
  t255 = (v7235 | v7335)
  t256 = zext<?>(v7349)
  t257 = zext<?>(v7357)
  t258 = (v7365 >> 0x36)
  t259 = (v7161 >> 0x35)
  t260 = zext<?>(v7381)
  t261 = concat(0x0, (((~(v7398) & ~(v7402)) == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v7406)
  t263 = zext<?>(v7415)
  t264 = concat(0x0, ((v7436 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v7440)
  t266 = zext<?>(v7448)
  t267 = zext<?>(v7456)
  t268 = concat(extract<63:16>(v7367), (extract<15:0>(v7367) + zext<?>(v7467)))
  t269 = zext<?>(v7557)
  t270 = (v7342 & v7566)
  t271 = zext<?>(v7575)
  t272 = (v7576 << 0x36)
  t273 = (v7568 | v7584)
  t274 = (v7598 * v7600)
  t275 = (v7614 - v7606)
  t276 = (v7718 - v7711)
  t277 = (v7720 + v7728)
  t278 = (v6809 * v7730)
  t279 = (v7711 + v7738)
  t280 = (v7591 - v7742)
  t281 = (v7750 + v7728)
  t282 = (v7730 - v7738)
  t283 = (v7798 + v7790)
  t284 = (v7900 * v7902)
  t285 = (v7908 * v7902)
  t286 = (v7914 + v7910)
  t287 = (v7936 + v7928)
  t288 = (v7958 + v7950)
  t289 = (v7980 + v7972)
  t290 = (v7904 + v4480)
  t291 = (v8034 + v8026)
  t292 = (v8036 + v7475)
  t293 = (v8208 * v8206)
  t294 = (v8214 >> 0x20)
  t295 = (v8223 >> 0x3c)
  t296 = (v8216 >> (zext<64>(extract<7:0>(v8225)) & 0x3f))
  t297 = (v8232 ^ v8210)
  t298 = (v8239 * v8206)
  t299 = (v8246 ^ v8204)
  t300 = (v8257 * v8250)
  t301 = (v8263 ^ v8204)
  t302 = (v8265 ^ v8259)
  t303 = (v8279 * v8250)
  t304 = (v8285 ^ v8281)
  t305 = (v8294 * v8250)
  t306 = (v8300 - v8296)
  t307 = extract<63:56>(v2048)
  t308 = extract<55:48>(v2048)
  t309 = extract<47:40>(v2048)
  t310 = extract<39:32>(v2048)
  t311 = extract<31:24>(v2048)
  t312 = extract<23:16>(v2048)
  t313 = extract<15:8>(v2048)
  t314 = extract<63:56>(v2050)
  t315 = extract<55:48>(v2050)
  t316 = extract<47:40>(v2050)
  t317 = extract<39:32>(v2050)
  t318 = extract<31:24>(v2050)
  t319 = extract<23:16>(v2050)
  t320 = extract<15:8>(v2050)
  t321 = extract<63:56>(v2054)
  t322 = extract<55:48>(v2054)
  t323 = extract<47:40>(v2054)
  t324 = extract<39:32>(v2054)
  t325 = extract<31:24>(v2054)
  t326 = extract<23:16>(v2054)
  t327 = extract<15:8>(v2054)
  t328 = extract<63:56>(v2058)
  t329 = extract<55:48>(v2058)
  t330 = extract<47:40>(v2058)
  t331 = extract<39:32>(v2058)
  t332 = extract<31:24>(v2058)
  t333 = extract<23:16>(v2058)
  t334 = extract<15:8>(v2058)
  t335 = extract<63:56>(v2056)
  t336 = extract<55:48>(v2056)
  t337 = extract<47:40>(v2056)
  t338 = extract<39:32>(v2056)
  t339 = extract<31:24>(v2056)
  t340 = extract<23:16>(v2056)
  t341 = extract<15:8>(v2056)
  t342 = extract<63:56>(v2051)
  t343 = extract<55:48>(v2051)
  t344 = extract<47:40>(v2051)
  t345 = extract<39:32>(v2051)
  t346 = extract<31:24>(v2051)
  t347 = extract<23:16>(v2051)
  t348 = extract<15:8>(v2051)
  t349 = extract<63:56>(v2053)
  t350 = extract<55:48>(v2053)
  t351 = extract<47:40>(v2053)
  t352 = extract<39:32>(v2053)
  t353 = extract<31:24>(v2053)
  t354 = extract<23:16>(v2053)
  t355 = extract<15:8>(v2053)
  t356 = extract<63:56>(v2055)
  t357 = extract<55:48>(v2055)
  t358 = extract<47:40>(v2055)
  t359 = extract<39:32>(v2055)
  t360 = extract<31:24>(v2055)
  t361 = extract<23:16>(v2055)
  t362 = extract<15:8>(v2055)
  t363 = extract<63:56>(v2057)
  t364 = extract<55:48>(v2057)
  t365 = extract<47:40>(v2057)
  t366 = extract<39:32>(v2057)
  t367 = extract<31:24>(v2057)
  t368 = extract<23:16>(v2057)
  t369 = extract<15:8>(v2057)
  t370 = extract<63:56>(v2403)
  t371 = extract<55:48>(v2403)
  t372 = extract<47:40>(v2403)
  t373 = extract<39:32>(v2403)
  t374 = extract<31:24>(v2403)
  t375 = extract<23:16>(v2403)
  t376 = extract<15:8>(v2403)
  t377 = extract<63:56>(v2059)
  t378 = extract<55:48>(v2059)
  t379 = extract<47:40>(v2059)
  t380 = extract<39:32>(v2059)
  t381 = extract<31:24>(v2059)
  t382 = extract<23:16>(v2059)
  t383 = extract<15:8>(v2059)
  t384 = extract<63:56>(v2049)
  t385 = extract<55:48>(v2049)
  t386 = extract<47:40>(v2049)
  t387 = extract<39:32>(v2049)
  t388 = extract<31:24>(v2049)
  t389 = extract<23:16>(v2049)
  t390 = extract<15:8>(v2049)
  t391 = extract<63:56>(v3949)
  t392 = extract<55:48>(v3949)
  t393 = extract<47:40>(v3949)
  t394 = extract<39:32>(v3949)
  t395 = extract<31:24>(v3949)
  t396 = extract<23:16>(v3949)
  t397 = extract<15:8>(v3949)
  t398 = extract<63:56>(v3998)
  t399 = extract<55:48>(v3998)
  t400 = extract<47:40>(v3998)
  t401 = extract<39:32>(v3998)
  t402 = extract<31:24>(v3998)
  t403 = extract<23:16>(v3998)
  t404 = extract<15:8>(v3998)
  t405 = extract<63:56>(v4441)
  t406 = extract<55:48>(v4441)
  t407 = extract<47:40>(v4441)
  t408 = extract<39:32>(v4441)
  t409 = extract<31:24>(v4441)
  t410 = extract<23:16>(v4441)
  t411 = extract<15:8>(v4441)
  t412 = extract<63:56>(v4454)
  t413 = extract<55:48>(v4454)
  t414 = extract<47:40>(v4454)
  t415 = extract<39:32>(v4454)
  t416 = extract<31:24>(v4454)
  t417 = extract<23:16>(v4454)
  t418 = extract<15:8>(v4454)
  t419 = extract<63:56>(v4467)
  t420 = extract<55:48>(v4467)
  t421 = extract<47:40>(v4467)
  t422 = extract<39:32>(v4467)
  t423 = extract<31:24>(v4467)
  t424 = extract<23:16>(v4467)
  t425 = extract<15:8>(v4467)
  t426 = extract<63:56>(v4493)
  t427 = extract<55:48>(v4493)
  t428 = extract<47:40>(v4493)
  t429 = extract<39:32>(v4493)
  t430 = extract<31:24>(v4493)
  t431 = extract<23:16>(v4493)
  t432 = extract<15:8>(v4493)
  t433 = extract<63:56>(v4510)
  t434 = extract<55:48>(v4510)
  t435 = extract<47:40>(v4510)
  t436 = extract<39:32>(v4510)
  t437 = extract<31:24>(v4510)
  t438 = extract<23:16>(v4510)
  t439 = extract<15:8>(v4510)
  t440 = extract<31:0>(v4506)
  t441 = (v4556 & 0x7ffffff)
  t442 = -(v4586)
  t443 = extract<63:56>(v4506)
  t444 = extract<55:48>(v4506)
  t445 = extract<47:40>(v4506)
  t446 = extract<39:32>(v4506)
  t447 = extract<31:24>(v4506)
  t448 = extract<23:16>(v4506)
  t449 = extract<15:8>(v4506)
  t450 = (extract<31:0>(v4624) + extract<31:0>(v4609))
  t451 = (v4631 & 0x7ffffff)
  t452 = (extract<31:0>(v4654) & extract<31:0>(v4609))
  t453 = -(v4709)
  t454 = (extract<31:0>(v4755) | v4656)
  t455 = (v4757 + extract<31:0>(v4540))
  t456 = extract<31:0>(v4829)
  t457 = (v4812 >> 0x9)
  t458 = (v4892 & 0x1)
  t459 = (((extract<7:0>(v4829) ^ (((v5194 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4829) ^ extract<7:0>(v4900)) & extract<7:0>(v4829)) ^ extract<7:0>(v4900))))) & extract<7:0>(v4829)) ^ (((v5194 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4829) ^ extract<7:0>(v4900)) & extract<7:0>(v4829)) ^ extract<7:0>(v4900)))))
  t460 = zext<?>(v5228)
  t461 = extract<63:56>(v5337)
  t462 = extract<55:48>(v5337)
  t463 = extract<47:40>(v5337)
  t464 = extract<39:32>(v5337)
  t465 = extract<31:24>(v5229)
  t466 = extract<23:16>(v5229)
  t467 = extract<15:8>(v5229)
  t468 = (v5968 - v5975)
  t469 = (extract<31:0>(v5987) & extract<31:0>(v5917))
  t470 = extract<63:56>(v5990)
  t471 = extract<55:48>(v5990)
  t472 = extract<47:40>(v5990)
  t473 = extract<39:32>(v5990)
  t474 = extract<31:24>(v5989)
  t475 = extract<23:16>(v5989)
  t476 = extract<15:8>(v5989)
  t477 = extract<63:56>(v6741)
  t478 = extract<55:48>(v6741)
  t479 = extract<47:40>(v6741)
  t480 = extract<39:32>(v6741)
  t481 = extract<31:24>(v6741)
  t482 = extract<23:16>(v6741)
  t483 = extract<15:8>(v6741)
  t484 = (extract<31:0>(v6334) & extract<31:0>(v6830))
  t485 = (v6832 | 0x1)
  t486 = (v5228 ^ 0x1)
  t487 = zext<?>(v6861)
  t488 = (v6844 | v6862)
  t489 = (v5989 & v6865)
  t490 = extract<63:56>(v7111)
  t491 = extract<55:48>(v7111)
  t492 = extract<47:40>(v7111)
  t493 = extract<39:32>(v7111)
  t494 = extract<31:24>(v7111)
  t495 = extract<23:16>(v7111)
  t496 = extract<15:8>(v7111)
  t497 = extract<31:0>(v7161)
  t498 = (v7163 & 0x7ffffff)
  t499 = (v7176 & 0x26734b8)
  t500 = (v7179 + v7179)
  t501 = extract<31:0>((0x66734b8 + v7161))
  t502 = (v7196 & 0x7ffffff)
  t503 = -(v7187)
  t504 = (v7207 + extract<31:0>(v7161))
  t505 = (v7216 + 0x66734b8)
  t506 = (v7225 & 0x7ffffff)
  t507 = extract<31:0>(v7244)
  t508 = (v7251 & 0x7ffffff)
  t509 = (extract<31:0>(v7264) & 0x59d7e1b)
  t510 = (v7234 - v7199)
  t511 = (v7199 - v7168)
  t512 = ((extract<31:0>(v7244) + 0x6cebf0d) + zext<?>(v7298))
  t513 = (v7304 - v7271)
  t514 = (v7315 - extract<31:0>(v7294))
  t515 = (v7324 & 0x7ffffff)
  t516 = (v7304 & 0x7ffffff)
  t517 = (extract<31:0>(v7374) & 0x31)
  t518 = (v7349 - v7357)
  t519 = (v7271 + extract<31:0>(v7294))
  t520 = -(v7406)
  t521 = (v7415 & 0x7ffffff)
  t522 = (extract<31:0>(v7438) & extract<31:0>(v7294))
  t523 = (v7440 | extract<31:0>(v7404))
  t524 = (v7448 + v7381)
  t525 = (v7357 - v7254)
  t526 = extract<63:56>(v7475)
  t527 = extract<55:48>(v7475)
  t528 = extract<47:40>(v7475)
  t529 = extract<39:32>(v7475)
  t530 = extract<31:24>(v7475)
  t531 = extract<23:16>(v7475)
  t532 = extract<15:8>(v7475)
  t533 = extract<63:56>(v7073)
  t534 = extract<55:48>(v7073)
  t535 = extract<47:40>(v7073)
  t536 = extract<39:32>(v7073)
  t537 = extract<31:24>(v7073)
  t538 = extract<23:16>(v7073)
  t539 = extract<15:8>(v7073)
  t540 = extract<63:56>(v6955)
  t541 = extract<55:48>(v6955)
  t542 = extract<47:40>(v6955)
  t543 = extract<39:32>(v6955)
  t544 = extract<31:24>(v6955)
  t545 = extract<23:16>(v6955)
  t546 = extract<15:8>(v6955)
  t547 = extract<63:56>(v7523)
  t548 = extract<55:48>(v7523)
  t549 = extract<47:40>(v7523)
  t550 = extract<39:32>(v7523)
  t551 = extract<31:24>(v7523)
  t552 = extract<23:16>(v7523)
  t553 = extract<15:8>(v7523)
  t554 = (extract<31:0>(v7549) - v7456)
  t555 = (v7557 + 0x18)
  t556 = extract<63:56>(v7690)
  t557 = extract<55:48>(v7690)
  t558 = extract<47:40>(v7690)
  t559 = extract<39:32>(v7690)
  t560 = extract<31:24>(v7690)
  t561 = extract<23:16>(v7690)
  t562 = extract<15:8>(v7690)
  t563 = extract<63:56>(v7808)
  t564 = extract<55:48>(v7808)
  t565 = extract<47:40>(v7808)
  t566 = extract<39:32>(v7808)
  t567 = extract<31:24>(v7808)
  t568 = extract<23:16>(v7808)
  t569 = extract<15:8>(v7808)
  t570 = extract<63:56>(v8100)
  t571 = extract<55:48>(v8100)
  t572 = extract<47:40>(v8100)
  t573 = extract<39:32>(v8100)
  t574 = extract<31:24>(v8100)
  t575 = extract<23:16>(v8100)
  t576 = extract<15:8>(v8100)
  t577 = extract<63:56>(v8132)
  t578 = extract<55:48>(v8132)
  t579 = extract<47:40>(v8132)
  t580 = extract<39:32>(v8132)
  t581 = extract<31:24>(v8132)
  t582 = extract<23:16>(v8132)
  t583 = extract<15:8>(v8132)
  t584 = extract<63:56>(v8130)
  t585 = extract<55:48>(v8130)
  t586 = extract<47:40>(v8130)
  t587 = extract<39:32>(v8130)
  t588 = extract<31:24>(v8130)
  t589 = extract<23:16>(v8130)
  t590 = extract<15:8>(v8130)
  t591 = extract<7:0>(v8296)
  t592 = (0x2 * extract<7:0>(v8296))
  t593 = (0x3 * extract<7:0>(v8296))
  t594 = (0x4 * extract<7:0>(v8296))
  t595 = (0x5 * extract<7:0>(v8296))
  t596 = (0x6 * extract<7:0>(v8296))
  t597 = (0x7 * extract<7:0>(v8296))
  t598 = (0x8 * extract<7:0>(v8296))
  t599 = (0x9 * extract<7:0>(v8296))
  t600 = (0xa * extract<7:0>(v8296))
  t601 = (0xb * extract<7:0>(v8296))
  t602 = (0xc * extract<7:0>(v8296))
  t603 = (0xd * extract<7:0>(v8296))
  t604 = (0xe * extract<7:0>(v8296))
  t605 = (0xf * extract<7:0>(v8296))
  t606 = (0x10 * extract<7:0>(v8296))
  t607 = (0x11 * extract<7:0>(v8296))
  t608 = (0x12 * extract<7:0>(v8296))
  t609 = (0x13 * extract<7:0>(v8296))
  t610 = (0x14 * extract<7:0>(v8296))
  t611 = (0x15 * extract<7:0>(v8296))
  t612 = (0x16 * extract<7:0>(v8296))
  t613 = (0x17 * extract<7:0>(v8296))
  t614 = (0x18 * extract<7:0>(v8296))
  t615 = (0x19 * extract<7:0>(v8296))
  t616 = (0x1a * extract<7:0>(v8296))
  t617 = (0x1b * extract<7:0>(v8296))
  t618 = (0x1c * extract<7:0>(v8296))
  t619 = (0x1d * extract<7:0>(v8296))
  t620 = (0x1e * extract<7:0>(v8296))
  t621 = (0x1f * extract<7:0>(v8296))
  t622 = (0x20 * extract<7:0>(v8296))
  t623 = (0x21 * extract<7:0>(v8296))
  t624 = (0x22 * extract<7:0>(v8296))
  t625 = (0x23 * extract<7:0>(v8296))
  t626 = (0x24 * extract<7:0>(v8296))
  t627 = (0x25 * extract<7:0>(v8296))
  t628 = (0x26 * extract<7:0>(v8296))
  t629 = (0x27 * extract<7:0>(v8296))
  t630 = (0x28 * extract<7:0>(v8296))
  t631 = (0x29 * extract<7:0>(v8296))
  t632 = (0x2a * extract<7:0>(v8296))
  t633 = (0x2b * extract<7:0>(v8296))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018269b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14058a71c: mov rbp, rsp
    rbp = v2783;

    // 0x14058a726: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14058a737: mov r11, r9
    r11 = v2805;

    // 0x14058a74f: mov r10, rsi
    r10 = v2844;

    // 0x14058a764: mov rcx, r8
    rcx = v2871;

    // 0x14058a76b: add rcx, rdx
    rcx = v2829;

    // 0x14058a778: mov rax, rcx
    rax = v2884;

    // 0x14058a782: add rcx, r10
    rcx = v2850;

    // 0x14058a7b3: mov r10, rdx
    r10 = v2922;

    // 0x14058a824: mov r12, qword ptr [rbp - 0x68]
    r12 = v2805;

    // 0x14058a828: mov r10, r12
    r10 = v3165;

    // 0x14058a851: mov r8, rdx
    r8 = v2922;

    // 0x14058a85b: mov rax, qword ptr [rbp - 0x10]
    rax = v2896;

    // 0x14058a886: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2673;

    // 0x14058a88a: mov r9, qword ptr [rdi + 0x1a0]
    r9 = v2744;

    // 0x14058a8ef: mov r15, rdx
    r15 = v3470;

    // 0x14058a91e: mov rax, r9
    rax = v3328;

    // 0x14058a924: mov r11, rdx
    r11 = v3534;

    // 0x14058a938: mov rdi, r12
    rdi = v3165;

    // 0x14058a93b: xor rdi, rdx
    rdi = v3549;

    // 0x14058a942: mov rcx, rdi
    rcx = v3560;

    // 0x14058a949: mov rsi, rdi
    rsi = v3560;

    // 0x14058a95d: mov r9, r12
    r9 = v3165;

    // 0x14058a960: xor r9, r8
    r9 = v3589;

    // 0x14058a967: mov rcx, r9
    rcx = v3600;

    // 0x14058a96e: mov rbx, r9
    rbx = v3600;

    // 0x14058a975: shr rbx, cl
    rbx = v3615;

    // 0x14058a9a0: mov rdi, r12
    rdi = v3165;

    // 0x14058a9a3: xor rdi, rsi
    rdi = v3667;

    // 0x14058a9aa: mov rcx, rdi
    rcx = v3678;

    // 0x14058a9b1: mov r8, rdi
    r8 = v3678;

    // 0x14058a9e0: xor r12, rsi
    r12 = v3745;

    // 0x14058a9e7: mov rcx, r12
    rcx = v3754;

    // 0x14058a9ee: mov r8, r12
    r8 = v3754;

    // 0x14058a9ff: or r11, r15
    r11 = v3536;

    // 0x14058aa14: imul r15, r11
    r15 = v3814;

    // 0x14058aa44: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x14058aa48: mov rcx, qword ptr [rcx + 0x88]
    rcx = v2058;

    // 0x14058aa59: mov r10, rcx
    r10 = v3894;

    // 0x14058aa5c: mov rbx, rcx
    rbx = v3894;

    // 0x14058aa5f: xor r10, r9
    r10 = t1;

    // 0x14058aa62: imul r10, r9
    r10 = t2;

    // 0x14058aa66: mov rcx, r10
    rcx = v3909;

    // 0x14058aa69: shr rcx, 0x3c
    rcx = t3;

    // 0x14058aa6d: mov r8, r10
    r8 = v3909;

    // 0x14058aa70: shr r8, 0x20
    r8 = t4;

    // 0x14058aa74: shr r8, cl
    r8 = t5;

    // 0x14058aa77: xor r8, r10
    r8 = t6;

    // 0x14058aa84: mov r11, rbx
    r11 = v3900;

    // 0x14058aa87: mov r12, rbx
    r12 = v3900;

    // 0x14058aa8a: xor r11, r10
    r11 = t7;

    // 0x14058aa8d: imul r11, r10
    r11 = t8;

    // 0x14058aa91: mov rcx, r11
    rcx = v3958;

    // 0x14058aa94: shr rcx, 0x3c
    rcx = t9;

    // 0x14058aa98: mov rbx, r11
    rbx = v3958;

    // 0x14058aa9b: shr rbx, 0x20
    rbx = t10;

    // 0x14058aa9f: shr rbx, cl
    rbx = t11;

    // 0x14058aaa2: imul r8, r9
    r8 = t12;

    // 0x14058aaa6: xor rbx, r11
    rbx = t13;

    // 0x14058aaa9: imul rbx, r10
    rbx = t14;

    // 0x14058aaad: xor r8, rbx
    r8 = t15;

    // 0x14058aaba: mov r10, r12
    r10 = v3949;

    // 0x14058aac1: xor r10, r9
    r10 = t16;

    // 0x14058aac4: imul r10, r9
    r10 = t17;

    // 0x14058aac8: mov rcx, r10
    rcx = v4031;

    // 0x14058aacb: shr rcx, 0x3c
    rcx = t18;

    // 0x14058aacf: mov r11, r10
    r11 = v4031;

    // 0x14058aad2: shr r11, 0x20
    r11 = t19;

    // 0x14058aad6: shr r11, cl
    r11 = t20;

    // 0x14058aae3: xor rcx, r8
    rcx = t21;

    // 0x14058aae6: xor r11, r10
    r11 = t22;

    // 0x14058aae9: imul r11, r9
    r11 = t23;

    // 0x14058aaed: xor r11, rbx
    r11 = t24;

    // 0x14058aafe: xor r8, r11
    r8 = t25;

    // 0x14058ab01: or r8, rcx
    r8 = t26;

    // 0x14058ab0e: mov r10, r12
    r10 = v3949;

    // 0x14058ab11: xor r10, r9
    r10 = t27;

    // 0x14058ab14: imul r10, r9
    r10 = t28;

    // 0x14058ab18: mov rcx, r10
    rcx = v4125;

    // 0x14058ab1b: shr rcx, 0x3c
    rcx = t29;

    // 0x14058ab1f: mov r11, r10
    r11 = v4125;

    // 0x14058ab22: shr r11, 0x20
    r11 = t30;

    // 0x14058ab26: shr r11, cl
    r11 = t31;

    // 0x14058ab29: xor r11, r10
    r11 = t32;

    // 0x14058ab2c: imul r11, r9
    r11 = t33;

    // 0x14058ab30: xor r11, rbx
    r11 = t34;

    // 0x14058ab3d: xor rcx, r11
    rcx = t35;

    // 0x14058ab44: or rcx, r8
    rcx = t36;

    // 0x14058ab4c: sete cl
    rcx = t37;

    // 0x14058ab51: mov rsi, rcx
    rsi = v4201;

    // 0x14058ab67: mov r9, rax
    r9 = v3532;

    // 0x14058ab7b: mov rdx, rsi
    rdx = v4208;

    // 0x14058ab7e: or rdx, r8
    rdx = v4256;

    // 0x14058ab81: mov rsi, rdx
    rsi = v4271;

    // 0x14058ab9a: or rax, rsi
    rax = v4323;

    // 0x14058aba7: imul rcx, rax
    rcx = v4332;

    // 0x14058abb8: mov rcx, rax
    rcx = v4340;

    // 0x14058abc8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x14058abcc: mov rsi, qword ptr [rdx + 0xa8]
    rsi = v2315;

    // 0x14058ac04: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x14058ac0e: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x14058ac19: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x14058ac24: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2054;

    // 0x14058ac2c: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2390;

    // 0x14058ac3a: mov rcx, qword ptr [rdx + 0x100]
    rcx = v2055;

    // 0x14058ac48: mov r8, qword ptr [rdx + 0x120]
    r8 = v2057;

    // 0x14058ac4f: mov r11, qword ptr [rdx + 0x158]
    r11 = v2059;

    // 0x14058ac56: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x14058ac64: mov rax, qword ptr [rdx + 0x198]
    rax = v2729;

    // 0x14058ac73: mov rbx, r8
    rbx = v4506;

    // 0x14058ac76: shr rbx, 0x36
    rbx = t38;

    // 0x14058ac7a: mov r13, rdx
    r13 = v4536;

    // 0x14058ac81: mov esi, r8d
    rsi = t39;

    // 0x14058ac84: sub esi, edx
    rsi = t39;

    // 0x14058ac94: and esi, eax
    rsi = t40;

    // 0x14058ac9b: seta al
    rax = t41;

    // 0x14058ac9e: mov r15, r8
    r15 = v4506;

    // 0x14058aca5: shr r15, 0x1b
    r15 = t42;

    // 0x14058aca9: add r15d, eax
    r15 = t43;

    // 0x14058acb6: sete r14b
    r14 = t44;

    // 0x14058acba: and r14d, eax
    r14 = t45;

    // 0x14058acbd: mov rax, rdx
    rax = v4536;

    // 0x14058acce: sub r15d, eax
    r15 = t43;

    // 0x14058acd1: sub r15d, r10d
    r15 = t43;

    // 0x14058acd4: mov ecx, r15d
    rcx = t43;

    // 0x14058acdd: and ecx, r12d
    rcx = t46;

    // 0x14058aced: seta r12b
    r12 = t47;

    // 0x14058acf1: or r12d, r14d
    r12 = t48;

    // 0x14058ad0b: add r12d, ebx
    r12 = t49;

    // 0x14058ad0e: sub r12d, r14d
    r12 = t49;

    // 0x14058ad11: shr r8, 0x3f
    r8 = t50;

    // 0x14058ad19: mov ebx, r8d
    rbx = t51;

    // 0x14058ad1c: xor ebx, edx
    rbx = t51;

    // 0x14058ad1e: shl r15, 0x1b
    r15 = t52;

    // 0x14058ad22: or r15, rsi
    r15 = t53;

    // 0x14058ad25: mov edx, r12d
    rdx = t49;

    // 0x14058ad28: shl r12, 0x36
    r12 = t54;

    // 0x14058ad36: and r15, rax
    r15 = t55;

    // 0x14058ad39: or r15, r12
    r15 = t56;

    // 0x14058ad3c: shr edx, 9
    rdx = t57;

    // 0x14058ad3f: and edx, 1
    rdx = t58;

    // 0x14058ad42: mov eax, r8d
    rax = t59;

    // 0x14058ad45: xor al, dl
    rax = t60;

    // 0x14058ad47: and al, bl
    rax = t61;

    // 0x14058ad53: mov r10, r15
    r10 = v4885;

    // 0x14058ad56: xor r10, rsi
    r10 = t62;

    // 0x14058ad59: imul r10, rsi
    r10 = t63;

    // 0x14058ad5d: mov rcx, r10
    rcx = v4936;

    // 0x14058ad60: shr rcx, 0x3c
    rcx = t64;

    // 0x14058ad64: mov r14, r10
    r14 = v4936;

    // 0x14058ad67: shr r14, 0x20
    r14 = t65;

    // 0x14058ad6b: shr r14, cl
    r14 = t66;

    // 0x14058ad6e: xor al, dl
    rax = t67;

    // 0x14058ad70: xor r14, r10
    r14 = t68;

    // 0x14058ad73: imul r14, rsi
    r14 = t69;

    // 0x14058ad81: mov rsi, r15
    rsi = v4885;

    // 0x14058ad84: xor rsi, rdx
    rsi = t70;

    // 0x14058ad87: imul rsi, rdx
    rsi = t71;

    // 0x14058ad8b: mov rcx, rsi
    rcx = v4994;

    // 0x14058ad8e: shr rcx, 0x3c
    rcx = t72;

    // 0x14058ad92: mov r12, rsi
    r12 = v4994;

    // 0x14058ad95: shr r12, 0x20
    r12 = t73;

    // 0x14058ad99: shr r12, cl
    r12 = t74;

    // 0x14058ad9c: xor r12, rsi
    r12 = t75;

    // 0x14058ad9f: imul r12, rdx
    r12 = t76;

    // 0x14058ada3: xor r14, r12
    r14 = t77;

    // 0x14058adb0: xor r10, r14
    r10 = t78;

    // 0x14058adbd: mov rsi, r15
    rsi = v4885;

    // 0x14058adc0: xor rsi, rdx
    rsi = t79;

    // 0x14058adc3: imul rsi, rdx
    rsi = t80;

    // 0x14058adc7: mov rcx, rsi
    rcx = v5061;

    // 0x14058adca: shr rcx, 0x3c
    rcx = t81;

    // 0x14058adce: mov r14, rsi
    r14 = v5061;

    // 0x14058add1: shr r14, 0x20
    r14 = t82;

    // 0x14058add5: shr r14, cl
    r14 = t83;

    // 0x14058add8: xor r14, rsi
    r14 = t84;

    // 0x14058addb: imul r14, rdx
    r14 = t85;

    // 0x14058addf: xor r14, r12
    r14 = t86;

    // 0x14058adec: xor rdx, r14
    rdx = t87;

    // 0x14058adf9: xor r15, rsi
    r15 = t88;

    // 0x14058adfc: imul r15, rsi
    r15 = t89;

    // 0x14058ae00: mov rcx, r15
    rcx = v5126;

    // 0x14058ae03: shr rcx, 0x3c
    rcx = t90;

    // 0x14058ae07: mov r14, r15
    r14 = v5126;

    // 0x14058ae0a: shr r14, 0x20
    r14 = t91;

    // 0x14058ae0e: shr r14, cl
    r14 = t92;

    // 0x14058ae11: or rdx, r10
    rdx = t93;

    // 0x14058ae14: xor r14, r15
    r14 = t94;

    // 0x14058ae17: imul r14, rsi
    r14 = t95;

    // 0x14058ae1b: xor r14, r12
    r14 = t96;

    // 0x14058ae28: xor rcx, r14
    rcx = t97;

    // 0x14058ae2b: or rcx, rdx
    rcx = t98;

    // 0x14058ae2e: not al
    rax = t99;

    // 0x14058ae30: setne cl
    rcx = t100;

    // 0x14058ae33: and cl, al
    rcx = t101;

    // 0x14058ae35: xor r8b, cl
    r8 = t102;

    // 0x14058ae38: and r8b, bl
    r8 = t103;

    // 0x14058ae3b: xor r8b, cl
    r8 = t104;

    // 0x14058ae3e: movzx eax, r8b
    rax = t105;

    // 0x14058ae42: imul r9, rax
    r9 = t106;

    // 0x14058ae46: mov rsi, rax
    rsi = v5230;

    // 0x14058ae50: mov rax, r10
    rax = v5238;

    // 0x14058ae56: sub rax, r9
    rax = t107;

    // 0x14058ae59: imul rax, qword ptr [rbp - 0x30]
    rax = v5250;

    // 0x14058ae5e: add r9, rdi
    r9 = t108;

    // 0x14058ae76: mov r8, qword ptr [rbp - 0x58]
    r8 = v3532;

    // 0x14058ae7d: mov r12, qword ptr [rbp - 0x18]
    r12 = v4376;

    // 0x14058ae9e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4361;

    // 0x14058aea5: imul rcx, rsi
    rcx = t109;

    // 0x14058aea9: mov r15, rsi
    r15 = v5236;

    // 0x14058aeb9: add rcx, rdx
    rcx = t110;

    // 0x14058aebc: add rcx, rdi
    rcx = t111;

    // 0x14058aebf: mov r14, qword ptr [rbp - 0x28]
    r14 = v3502;

    // 0x14058aec7: mov r9, r10
    r9 = v5238;

    // 0x14058aeca: mov r10, rbx
    r10 = v5323;

    // 0x14058aed3: sub rdx, rcx
    rdx = v5383;

    // 0x14058aed9: add rax, rcx
    rax = v5399;

    // 0x14058aedc: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3470;

    // 0x14058aee7: add rax, rdx
    rax = v5407;

    // 0x14058af29: imul rcx, r15
    rcx = t112;

    // 0x14058af44: add rdi, rcx
    rdi = t113;

    // 0x14058af51: sub rax, rdi
    rax = v5521;

    // 0x14058af54: add rsi, rdi
    rsi = v5529;

    // 0x14058af5b: add rsi, rax
    rsi = v5549;

    // 0x14058af78: mov r9, r8
    r9 = v5285;

    // 0x14058afa3: add rdi, rdx
    rdi = v5617;

    // 0x14058afb0: mov r8, r11
    r8 = v4508;

    // 0x14058afb3: xor r8, rdx
    r8 = t114;

    // 0x14058afb6: imul r8, rdx
    r8 = t115;

    // 0x14058afba: mov rcx, r8
    rcx = v5648;

    // 0x14058afbd: shr rcx, 0x3c
    rcx = t116;

    // 0x14058afc1: mov rax, r8
    rax = v5648;

    // 0x14058afc4: shr rax, 0x20
    rax = t117;

    // 0x14058afc8: shr rax, cl
    rax = t118;

    // 0x14058afd9: xor rax, r8
    rax = t119;

    // 0x14058afdc: imul rax, rdx
    rax = t120;

    // 0x14058afea: mov rsi, r11
    rsi = v4508;

    // 0x14058afed: xor rsi, rdx
    rsi = t121;

    // 0x14058aff0: imul rsi, rdx
    rsi = t122;

    // 0x14058aff4: mov rcx, rsi
    rcx = v5712;

    // 0x14058aff7: shr rcx, 0x3c
    rcx = t123;

    // 0x14058affb: mov rdi, rsi
    rdi = v5712;

    // 0x14058affe: shr rdi, 0x20
    rdi = t124;

    // 0x14058b002: shr rdi, cl
    rdi = t125;

    // 0x14058b005: xor rdi, rsi
    rdi = t126;

    // 0x14058b008: imul rdi, rdx
    rdi = t127;

    // 0x14058b00c: xor rdi, rax
    rdi = t128;

    // 0x14058b019: add rdx, rdi
    rdx = t129;

    // 0x14058b026: mov rdi, r11
    rdi = v4508;

    // 0x14058b029: xor rdi, rsi
    rdi = t130;

    // 0x14058b02c: imul rdi, rsi
    rdi = t131;

    // 0x14058b030: mov rcx, rdi
    rcx = v5780;

    // 0x14058b033: shr rcx, 0x3c
    rcx = t132;

    // 0x14058b037: mov r8, rdi
    r8 = v5780;

    // 0x14058b03a: shr r8, 0x20
    r8 = t133;

    // 0x14058b03e: shr r8, cl
    r8 = t134;

    // 0x14058b041: xor r8, rdi
    r8 = t135;

    // 0x14058b044: imul r8, rsi
    r8 = t136;

    // 0x14058b048: xor r8, rax
    r8 = t137;

    // 0x14058b055: mov rdi, r11
    rdi = v4508;

    // 0x14058b058: xor rdi, rsi
    rdi = t138;

    // 0x14058b05b: imul rdi, rsi
    rdi = t139;

    // 0x14058b05f: mov rcx, rdi
    rcx = v5838;

    // 0x14058b062: shr rcx, 0x3c
    rcx = t140;

    // 0x14058b066: mov r10, rdi
    r10 = v5838;

    // 0x14058b069: shr r10, 0x20
    r10 = t141;

    // 0x14058b06d: shr r10, cl
    r10 = t142;

    // 0x14058b07a: xor rcx, r8
    rcx = t143;

    // 0x14058b07d: xor r10, rdi
    r10 = t144;

    // 0x14058b080: imul r10, rsi
    r10 = t145;

    // 0x14058b084: xor r10, rax
    r10 = t146;

    // 0x14058b091: xor rdi, r10
    rdi = t147;

    // 0x14058b096: or rdi, rcx
    rdi = t148;

    // 0x14058b099: sete sil
    rsi = t149;

    // 0x14058b0a7: xor r11, rdi
    r11 = t150;

    // 0x14058b0aa: imul r11, rdi
    r11 = t151;

    // 0x14058b0ae: mov rcx, r11
    rcx = v5928;

    // 0x14058b0b1: shr rcx, 0x3c
    rcx = t152;

    // 0x14058b0b5: mov r8, r11
    r8 = v5928;

    // 0x14058b0b8: shr r8, 0x20
    r8 = t153;

    // 0x14058b0bc: shr r8, cl
    r8 = t154;

    // 0x14058b0bf: xor r8, r11
    r8 = t155;

    // 0x14058b0c2: imul r8, rdi
    r8 = t156;

    // 0x14058b0c6: xor r8, rax
    r8 = t157;

    // 0x14058b0db: sete al
    rax = t158;

    // 0x14058b0de: and eax, esi
    rax = t159;

    // 0x14058b0e4: imul rdx, rax
    rdx = t160;

    // 0x14058b0e8: mov r11, r9
    r11 = v5587;

    // 0x14058b0ff: sub r8, rdx
    r8 = t161;

    // 0x14058b106: add r8, rdx
    r8 = v6008;

    // 0x14058b113: mov r10, qword ptr [rbp - 0x70]
    r10 = v4467;

    // 0x14058b117: mov rax, r10
    rax = v6058;

    // 0x14058b11a: xor rax, rsi
    rax = t162;

    // 0x14058b11d: imul rax, rsi
    rax = t163;

    // 0x14058b121: mov rcx, rax
    rcx = v6069;

    // 0x14058b124: shr rcx, 0x3c
    rcx = t164;

    // 0x14058b128: mov rdx, rax
    rdx = v6069;

    // 0x14058b12b: shr rdx, 0x20
    rdx = t165;

    // 0x14058b12f: shr rdx, cl
    rdx = t166;

    // 0x14058b132: xor rdx, rax
    rdx = t167;

    // 0x14058b13f: mov r9, r10
    r9 = v6058;

    // 0x14058b142: xor r9, rdi
    r9 = t168;

    // 0x14058b145: imul r9, rdi
    r9 = t169;

    // 0x14058b149: mov rcx, r9
    rcx = v6116;

    // 0x14058b14c: shr rcx, 0x3c
    rcx = t170;

    // 0x14058b150: mov rax, r9
    rax = v6116;

    // 0x14058b153: shr rax, 0x20
    rax = t171;

    // 0x14058b157: shr rax, cl
    rax = t172;

    // 0x14058b15a: imul rdx, rsi
    rdx = t173;

    // 0x14058b15e: xor rax, r9
    rax = t174;

    // 0x14058b161: imul rax, rdi
    rax = t175;

    // 0x14058b165: xor rdx, rax
    rdx = t176;

    // 0x14058b172: mov rdi, r10
    rdi = v6058;

    // 0x14058b175: xor rdi, rsi
    rdi = t177;

    // 0x14058b178: imul rdi, rsi
    rdi = t178;

    // 0x14058b17c: mov rcx, rdi
    rcx = v6178;

    // 0x14058b17f: shr rcx, 0x3c
    rcx = t179;

    // 0x14058b183: mov r9, rdi
    r9 = v6178;

    // 0x14058b186: shr r9, 0x20
    r9 = t180;

    // 0x14058b18a: shr r9, cl
    r9 = t181;

    // 0x14058b197: xor rcx, rdx
    rcx = t182;

    // 0x14058b19a: xor r9, rdi
    r9 = t183;

    // 0x14058b19d: imul r9, rsi
    r9 = t184;

    // 0x14058b1a1: xor r9, rax
    r9 = t185;

    // 0x14058b1ae: xor rdx, r9
    rdx = t186;

    // 0x14058b1b1: or rdx, rcx
    rdx = t187;

    // 0x14058b1be: mov rdi, r10
    rdi = v6058;

    // 0x14058b1c1: xor rdi, rsi
    rdi = t188;

    // 0x14058b1c4: imul rdi, rsi
    rdi = t189;

    // 0x14058b1c8: mov rcx, rdi
    rcx = v6261;

    // 0x14058b1cb: shr rcx, 0x3c
    rcx = t190;

    // 0x14058b1cf: mov r10, rdi
    r10 = v6261;

    // 0x14058b1d2: shr r10, 0x20
    r10 = t191;

    // 0x14058b1d6: shr r10, cl
    r10 = t192;

    // 0x14058b1d9: xor r10, rdi
    r10 = t193;

    // 0x14058b1dc: imul r10, rsi
    r10 = t194;

    // 0x14058b1e0: xor r10, rax
    r10 = t195;

    // 0x14058b1ed: sub rsi, r8
    rsi = t196;

    // 0x14058b1fd: xor rax, r10
    rax = t197;

    // 0x14058b200: sete r9b
    r9 = t198;

    // 0x14058b204: or rax, rdx
    rax = t199;

    // 0x14058b207: setne al
    rax = t200;

    // 0x14058b20a: mov rcx, r14
    rcx = v5365;

    // 0x14058b21d: mov rdi, rbx
    rdi = v5415;

    // 0x14058b225: lea rax, [r8 + rsi]
    rax = v6048;

    // 0x14058b233: sub rbx, rax
    rbx = t201;

    // 0x14058b236: neg rax
    rax = t202;

    // 0x14058b255: mov r15, qword ptr [rbp - 0x10]
    r15 = v3860;

    // 0x14058b266: mov r11, qword ptr [rbp - 0x68]
    r11 = v2805;

    // 0x14058b26a: xor r11, rdi
    r11 = v6454;

    // 0x14058b271: mov rcx, r11
    rcx = v6465;

    // 0x14058b278: mov r13, r11
    r13 = v6465;

    // 0x14058b28d: mov rcx, r13
    rcx = v6505;

    // 0x14058b290: sub rcx, r8
    rcx = t203;

    // 0x14058b293: sub rcx, rsi
    rcx = v6514;

    // 0x14058b296: sub rcx, rbx
    rcx = v6522;

    // 0x14058b2a3: add rdi, rcx
    rdi = t204;

    // 0x14058b2b2: sub rax, r12
    rax = v6401;

    // 0x14058b2bf: mov r10, qword ptr [rbp - 0x40]
    r10 = v3949;

    // 0x14058b2c3: xor r10, r11
    r10 = t205;

    // 0x14058b2c6: imul r10, r11
    r10 = t206;

    // 0x14058b2ca: mov rcx, r10
    rcx = v6584;

    // 0x14058b2cd: shr rcx, 0x3c
    rcx = t207;

    // 0x14058b2d1: mov r14, r10
    r14 = v6584;

    // 0x14058b2d4: shr r14, 0x20
    r14 = t208;

    // 0x14058b2d8: shr r14, cl
    r14 = t209;

    // 0x14058b2e5: add rcx, rax
    rcx = t210;

    // 0x14058b2f0: xor r14, r10
    r14 = t211;

    // 0x14058b2f3: imul r14, r11
    r14 = t212;

    // 0x14058b2f7: xor r14, qword ptr [rbp - 0x48]
    r14 = t213;

    // 0x14058b2fb: sub r14, r8
    r14 = t214;

    // 0x14058b2fe: sub r14, rsi
    r14 = v6645;

    // 0x14058b301: sub r14, rbx
    r14 = v6653;

    // 0x14058b304: sub r14, rdi
    r14 = v6661;

    // 0x14058b307: sub r14, rcx
    r14 = v6669;

    // 0x14058b314: add rax, r14
    rax = t215;

    // 0x14058b31f: add r8, qword ptr [rbp - 0x88]
    r8 = t216;

    // 0x14058b326: add r8, rsi
    r8 = v6699;

    // 0x14058b329: add r8, r12
    r8 = v6707;

    // 0x14058b32c: add r8, rcx
    r8 = v6715;

    // 0x14058b339: add rcx, r8
    rcx = t217;

    // 0x14058b33c: add rcx, rax
    rcx = v6733;

    // 0x14058b343: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4441;

    // 0x14058b34a: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5431;

    // 0x14058b351: sub rdi, r8
    rdi = v6760;

    // 0x14058b354: or r15, qword ptr [rbp - 0x28]
    r15 = v6409;

    // 0x14058b358: mov rcx, r15
    rcx = v6772;

    // 0x14058b35b: mov r10, r15
    r10 = v6772;

    // 0x14058b362: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4271;

    // 0x14058b366: or rcx, rsi
    rcx = v6794;

    // 0x14058b369: mov r11, rcx
    r11 = v6796;

    // 0x14058b36c: mov r12, qword ptr [rbp - 0x30]
    r12 = v5990;

    // 0x14058b370: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6016;

    // 0x14058b374: or r12, rbx
    r12 = v6805;

    // 0x14058b37c: sete al
    rax = t218;

    // 0x14058b37f: and r9d, eax
    r9 = t219;

    // 0x14058b382: mov ecx, r9d
    rcx = t219;

    // 0x14058b385: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3534;

    // 0x14058b38c: or ecx, edx
    rcx = t220;

    // 0x14058b38e: mov rax, qword ptr [rbp - 0x98]
    rax = v5337;

    // 0x14058b395: xor al, 1
    rax = t221;

    // 0x14058b397: movzx eax, al
    rax = t222;

    // 0x14058b39a: or ecx, eax
    rcx = t223;

    // 0x14058b39c: mov r15d, r12d
    r15 = t159;

    // 0x14058b39f: and r15d, ecx
    r15 = t224;

    // 0x14058b3a2: or r15, r11
    r15 = v6876;

    // 0x14058b3a5: mov r14, r11
    r14 = v6803;

    // 0x14058b3ac: imul r15, rdi
    r15 = t225;

    // 0x14058b3b0: or r9, rdx
    r9 = t226;

    // 0x14058b3b3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4454;

    // 0x14058b3ba: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5270;

    // 0x14058b3c1: sub rcx, rdx
    rcx = v6914;

    // 0x14058b3c4: or r9, r10
    r9 = v6907;

    // 0x14058b3c7: mov r11, r9
    r11 = v6926;

    // 0x14058b3ca: or r11, rsi
    r11 = v6933;

    // 0x14058b3cd: mov r10, rsi
    r10 = v6794;

    // 0x14058b3d0: or r11, rax
    r11 = t227;

    // 0x14058b3d3: imul r11, rcx
    r11 = t228;

    // 0x14058b3d7: add r11, rdx
    r11 = v6951;

    // 0x14058b3e4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3432;

    // 0x14058b3ec: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2805;

    // 0x14058b3f0: sub rcx, rsi
    rcx = v6967;

    // 0x14058b3f7: sub rdx, rsi
    rdx = v6965;

    // 0x14058b3fa: sub rdx, rcx
    rdx = v6985;

    // 0x14058b402: add rdx, rcx
    rdx = v6981;

    // 0x14058b405: add rsi, rdx
    rsi = v7005;

    // 0x14058b40f: add rdx, rsi
    rdx = v7013;

    // 0x14058b416: or r9, rax
    r9 = t229;

    // 0x14058b419: mov rax, qword ptr [rbp - 0xe0]
    rax = v4493;

    // 0x14058b420: sub rax, r8
    rax = v7059;

    // 0x14058b423: imul r9, rax
    r9 = t230;

    // 0x14058b427: add r15, r8
    r15 = v6903;

    // 0x14058b42a: mov rcx, qword ptr [rbp - 8]
    rcx = v4523;

    // 0x14058b42e: sub rcx, r8
    rcx = v7081;

    // 0x14058b431: sub rcx, r9
    rcx = t231;

    // 0x14058b438: add rcx, r9
    rcx = v7069;

    // 0x14058b43b: add rcx, r8
    rcx = v7103;

    // 0x14058b450: sub rax, qword ptr [rbp - 0x80]
    rax = t232;

    // 0x14058b45e: add r9, rax
    r9 = t233;

    // 0x14058b465: mov r8, qword ptr [rbp - 0x70]
    r8 = v4467;

    // 0x14058b469: mov edi, r8d
    rdi = t234;

    // 0x14058b471: and edi, esi
    rdi = t235;

    // 0x14058b473: mov ecx, r8d
    rcx = t236;

    // 0x14058b476: and ecx, 0x26734b8
    rcx = t237;

    // 0x14058b47c: add ecx, ecx
    rcx = t238;

    // 0x14058b47e: lea eax, [r8 + 0x66734b8]
    rax = t239;

    // 0x14058b485: and eax, esi
    rax = t240;

    // 0x14058b487: neg ecx
    rcx = t241;

    // 0x14058b489: add ecx, r8d
    rcx = t242;

    // 0x14058b48c: add ecx, 0x66734b8
    rcx = t243;

    // 0x14058b492: and ecx, esi
    rcx = t244;

    // 0x14058b494: mov rdx, r8
    rdx = v7161;

    // 0x14058b497: shr rdx, 0x1b
    rdx = t245;

    // 0x14058b49b: mov r10d, edx
    r10 = t246;

    // 0x14058b49e: and r10d, esi
    r10 = t247;

    // 0x14058b4a1: mov r14, r8
    r14 = v7161;

    // 0x14058b4a4: shr r14, 0x1a
    r14 = t248;

    // 0x14058b4a8: and r14d, 0x59d7e1b
    r14 = t249;

    // 0x14058b4b3: seta bl
    rbx = t250;

    // 0x14058b4b8: adc edx, 0x6cebf0d
    rdx = t251;

    // 0x14058b4be: mov eax, edx
    rax = t251;

    // 0x14058b4c0: sub eax, r14d
    rax = t252;

    // 0x14058b4c3: sub eax, ebx
    rax = t253;

    // 0x14058b4c5: mov edi, eax
    rdi = t253;

    // 0x14058b4c7: shl rax, 0x1b
    rax = t254;

    // 0x14058b4cb: or rcx, rax
    rcx = t255;

    // 0x14058b4ce: and edi, esi
    rdi = t256;

    // 0x14058b4d0: and edx, esi
    rdx = t257;

    // 0x14058b4d2: mov rax, r8
    rax = v7161;

    // 0x14058b4d5: shr rax, 0x36
    rax = t258;

    // 0x14058b4d9: shr r8, 0x35
    r8 = t259;

    // 0x14058b4dd: and r8d, 0x31
    r8 = t260;

    // 0x14058b4e5: seta sil
    rsi = t261;

    // 0x14058b4e9: add r14d, ebx
    r14 = t262;

    // 0x14058b4ec: neg r14d
    r14 = t263;

    // 0x14058b4f8: sete dil
    rdi = t264;

    // 0x14058b4fc: and edi, ebx
    rdi = t265;

    // 0x14058b4fe: or edi, esi
    rdi = t266;

    // 0x14058b500: add edi, r8d
    rdi = t267;

    // 0x14058b506: mov r10, qword ptr [rbp - 0x38]
    r10 = v2673;

    // 0x14058b50a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6741;

    // 0x14058b519: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7033;

    // 0x14058b524: mov rdx, qword ptr [rbp - 8]
    rdx = v7111;

    // 0x14058b52f: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4413;

    // 0x14058b53d: adc ax, 0
    rax = t268;

    // 0x14058b541: sub eax, edi
    rax = t269;

    // 0x14058b54d: and rcx, rdx
    rcx = t270;

    // 0x14058b550: add eax, 0x18
    rax = t271;

    // 0x14058b553: shl rax, 0x36
    rax = t272;

    // 0x14058b557: or rcx, rax
    rcx = t273;

    // 0x14058b564: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4506;

    // 0x14058b568: imul rax, rdx
    rax = t274;

    // 0x14058b56c: add rdx, r9
    rdx = v7600;

    // 0x14058b56f: mov rsi, rcx
    rsi = v7591;

    // 0x14058b572: sub rsi, rdx
    rsi = t275;

    // 0x14058b575: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6356;

    // 0x14058b57d: add r9, rsi
    r9 = v7626;

    // 0x14058b580: add rsi, rdx
    rsi = v7606;

    // 0x14058b583: sub rax, r9
    rax = v7602;

    // 0x14058b586: mov r8, qword ptr [rbp - 0x48]
    r8 = v6772;

    // 0x14058b58e: add r9, rax
    r9 = v7656;

    // 0x14058b591: add rsi, rax
    rsi = v7638;

    // 0x14058b597: mov r11, qword ptr [rbp - 0x78]
    r11 = v4271;

    // 0x14058b59f: add rsi, r9
    rsi = v7668;

    // 0x14058b5b7: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4510;

    // 0x14058b5be: sub rsi, rax
    rsi = t276;

    // 0x14058b5cb: add rsi, rdx
    rsi = t277;

    // 0x14058b5ce: imul r12, rsi
    r12 = t278;

    // 0x14058b5d2: add rax, r12
    rax = t279;

    // 0x14058b5d5: sub rcx, rax
    rcx = t280;

    // 0x14058b5d8: add rcx, rdx
    rcx = t281;

    // 0x14058b5db: sub rsi, r12
    rsi = t282;

    // 0x14058b5e2: sub rsi, rcx
    rsi = v7766;

    // 0x14058b5ea: add rcx, rax
    rcx = v7742;

    // 0x14058b5f7: add rax, rcx
    rax = t283;

    // 0x14058b5fa: add rax, rsi
    rax = v7800;

    // 0x14058b60e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6409;

    // 0x14058b62e: add rdx, rcx
    rdx = v7841;

    // 0x14058b639: add rax, qword ptr [rbp - 0x88]
    rax = v4428;

    // 0x14058b64d: add rcx, rdx
    rcx = v7873;

    // 0x14058b661: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5990;

    // 0x14058b665: imul rax, rcx
    rax = t284;

    // 0x14058b673: imul rdx, rcx
    rdx = t285;

    // 0x14058b681: add rcx, rdx
    rcx = t286;

    // 0x14058b689: sub rdx, rcx
    rdx = v7910;

    // 0x14058b696: add rsi, rdx
    rsi = t287;

    // 0x14058b69d: sub rdx, rsi
    rdx = v7928;

    // 0x14058b6aa: add rdi, rdx
    rdi = t288;

    // 0x14058b6b1: sub rdx, rdi
    rdx = v7950;

    // 0x14058b6be: add r8, rdx
    r8 = t289;

    // 0x14058b6c5: add rax, qword ptr [rbp - 0x90]
    rax = t290;

    // 0x14058b6cc: add rax, rcx
    rax = v7994;

    // 0x14058b6cf: add rax, rsi
    rax = v8002;

    // 0x14058b6d2: add rax, rdi
    rax = v8010;

    // 0x14058b6d5: add rax, r8
    rax = v8018;

    // 0x14058b6e2: add rcx, rax
    rcx = t291;

    // 0x14058b6e5: add rcx, rbx
    rcx = t292;

    // 0x14058b6e8: mov r12, r10
    r12 = v7473;

    // 0x14058b6f2: pop rbp
    rbp = v2057;

    // 0x140483b41: mov rsp, r12
    rsp = v8052;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7073;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6955;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7510;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7523;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7536;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7690;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7808;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8136;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8080;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8080;

    // 0x1401b0898: imul rdx, rax
    rdx = t293;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8210;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t294;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8210;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t295;

    // 0x1401b08aa: shr rbx, cl
    rbx = t296;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t297;

    // 0x1401b08b0: imul rbx, rax
    rbx = t298;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t299;

    // 0x1401b08c1: imul rax, rbx
    rax = t300;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t301;

    // 0x1401b08d2: xor rcx, rax
    rcx = t302;

    // 0x1401b08df: imul rax, rbx
    rax = t303;

    // 0x1401b08ed: xor r8, rax
    r8 = t304;

    // 0x1401b08fa: imul rax, rbx
    rax = t305;

    // 0x1401b0905: sub r9, rax
    r9 = t306;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t307;
    *(uint8_t*)0x7fff001fee4e = t308;
    *(uint8_t*)0x7fff001fee4d = t309;
    *(uint8_t*)0x7fff001fee4c = t310;
    *(uint8_t*)0x7fff001fee4b = t311;
    *(uint8_t*)0x7fff001fee4a = t312;
    *(uint8_t*)0x7fff001fee49 = t313;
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
    *(uint8_t*)0x7fff001fee77 = t314;
    *(uint8_t*)0x7fff001fee76 = t315;
    *(uint8_t*)0x7fff001fee75 = t316;
    *(uint8_t*)0x7fff001fee74 = t317;
    *(uint8_t*)0x7fff001fee73 = t318;
    *(uint8_t*)0x7fff001fee72 = t319;
    *(uint8_t*)0x7fff001fee71 = t320;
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
    *(uint8_t*)0x7fff001fee97 = t321;
    *(uint8_t*)0x7fff001fee96 = t322;
    *(uint8_t*)0x7fff001fee95 = t323;
    *(uint8_t*)0x7fff001fee94 = t324;
    *(uint8_t*)0x7fff001fee93 = t325;
    *(uint8_t*)0x7fff001fee92 = t326;
    *(uint8_t*)0x7fff001fee91 = t327;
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
    *(uint8_t*)0x7fff001feecf = t328;
    *(uint8_t*)0x7fff001feece = t329;
    *(uint8_t*)0x7fff001feecd = t330;
    *(uint8_t*)0x7fff001feecc = t331;
    *(uint8_t*)0x7fff001feecb = t332;
    *(uint8_t*)0x7fff001feeca = t333;
    *(uint8_t*)0x7fff001feec9 = t334;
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
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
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
    *(uint8_t*)0x7fff001fef2f = t342;
    *(uint8_t*)0x7fff001fef2e = t343;
    *(uint8_t*)0x7fff001fef2d = t344;
    *(uint8_t*)0x7fff001fef2c = t345;
    *(uint8_t*)0x7fff001fef2b = t346;
    *(uint8_t*)0x7fff001fef2a = t347;
    *(uint8_t*)0x7fff001fef29 = t348;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t349;
    *(uint8_t*)0x7fff001fef3e = t350;
    *(uint8_t*)0x7fff001fef3d = t351;
    *(uint8_t*)0x7fff001fef3c = t352;
    *(uint8_t*)0x7fff001fef3b = t353;
    *(uint8_t*)0x7fff001fef3a = t354;
    *(uint8_t*)0x7fff001fef39 = t355;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t356;
    *(uint8_t*)0x7fff001fef46 = t357;
    *(uint8_t*)0x7fff001fef45 = t358;
    *(uint8_t*)0x7fff001fef44 = t359;
    *(uint8_t*)0x7fff001fef43 = t360;
    *(uint8_t*)0x7fff001fef42 = t361;
    *(uint8_t*)0x7fff001fef41 = t362;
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
    *(uint8_t*)0x7fff001fef67 = t363;
    *(uint8_t*)0x7fff001fef66 = t364;
    *(uint8_t*)0x7fff001fef65 = t365;
    *(uint8_t*)0x7fff001fef64 = t366;
    *(uint8_t*)0x7fff001fef63 = t367;
    *(uint8_t*)0x7fff001fef62 = t368;
    *(uint8_t*)0x7fff001fef61 = t369;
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
    *(uint8_t*)0x7fff001fef97 = t370;
    *(uint8_t*)0x7fff001fef96 = t371;
    *(uint8_t*)0x7fff001fef95 = t372;
    *(uint8_t*)0x7fff001fef94 = t373;
    *(uint8_t*)0x7fff001fef93 = t374;
    *(uint8_t*)0x7fff001fef92 = t375;
    *(uint8_t*)0x7fff001fef91 = t376;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t377;
    *(uint8_t*)0x7fff001fef9e = t378;
    *(uint8_t*)0x7fff001fef9d = t379;
    *(uint8_t*)0x7fff001fef9c = t380;
    *(uint8_t*)0x7fff001fef9b = t381;
    *(uint8_t*)0x7fff001fef9a = t382;
    *(uint8_t*)0x7fff001fef99 = t383;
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
    *(uint8_t*)0x7fff001fefb7 = t384;
    *(uint8_t*)0x7fff001fefb6 = t385;
    *(uint8_t*)0x7fff001fefb5 = t386;
    *(uint8_t*)0x7fff001fefb4 = t387;
    *(uint8_t*)0x7fff001fefb3 = t388;
    *(uint8_t*)0x7fff001fefb2 = t389;
    *(uint8_t*)0x7fff001fefb1 = t390;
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

    // 0x140449d5a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401826ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401826ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401826cf: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14058a71b: push rbp
    *(uint8_t*)0x7fff001fee37 = t363;
    *(uint8_t*)0x7fff001fee36 = t364;
    *(uint8_t*)0x7fff001fee35 = t365;
    *(uint8_t*)0x7fff001fee34 = t366;
    *(uint8_t*)0x7fff001fee33 = t367;
    *(uint8_t*)0x7fff001fee32 = t368;
    *(uint8_t*)0x7fff001fee31 = t369;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14058a72e: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x14058a744: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2829;

    // 0x14058a77e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2896;

    // 0x14058a7c4: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x14058a7cb: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14058a7d4: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14058a803: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14058a80c: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14058a85f: cmp qword ptr [rbp - 8], rax
    *(bytes<0>*)<sym> = v2829;

    // 0x14058a867: cmp rdx, rax
    *(bytes<0>*)<sym> = v2922;

    // 0x14058a883: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14058a89b: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14058a8d6: cmp r9, rax
    *(bytes<0>*)<sym> = 0xebb847b54c27601d;

    // 0x14058a8e9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xebb847b54c27601e;

    // 0x14058a8f2: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3470;

    // 0x14058a905: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf96ebc16b443f3a0;

    // 0x14058a90b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3502;

    // 0x14058a91b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf96ebc16b443f39f;

    // 0x14058a927: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3534;

    // 0x14058a9c5: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3647;

    // 0x14058aa02: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3794;

    // 0x14058aa10: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v3432;

    // 0x14058aa2d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3860;

    // 0x14058aa3d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x99abd4971a034a9c;

    // 0x14058aabd: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t391;
    *(uint8_t*)0x7fff001fedf6 = t392;
    *(uint8_t*)0x7fff001fedf5 = t393;
    *(uint8_t*)0x7fff001fedf4 = t394;
    *(uint8_t*)0x7fff001fedf3 = t395;
    *(uint8_t*)0x7fff001fedf2 = t396;
    *(uint8_t*)0x7fff001fedf1 = t397;
    *(uint64_t*)0x7fff001fedf0 = v3949;

    // 0x14058aaf0: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t398;
    *(uint8_t*)0x7fff001fedee = t399;
    *(uint8_t*)0x7fff001feded = t400;
    *(uint8_t*)0x7fff001fedec = t401;
    *(uint8_t*)0x7fff001fedeb = t402;
    *(uint8_t*)0x7fff001fedea = t403;
    *(uint8_t*)0x7fff001fede9 = t404;
    *(uint64_t*)0x7fff001fede8 = v3998;

    // 0x14058ab54: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4201;

    // 0x14058ab5e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0xf7;
    *(uint8_t*)0x7fff001fed7e = 0xeb;
    *(uint8_t*)0x7fff001fed7d = 0xee;
    *(uint8_t*)0x7fff001fed7c = 0xf6;
    *(uint8_t*)0x7fff001fed7b = 0xf2;
    *(uint8_t*)0x7fff001fed7a = 0xf4;
    *(uint8_t*)0x7fff001fed79 = 0x9b;
    *(uint64_t*)0x7fff001fed78 = v4221;

    // 0x14058ab6a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x80;
    *(uint8_t*)0x7fff001fedde = 0x3;
    *(uint8_t*)0x7fff001feddd = 0xfd;
    *(uint8_t*)0x7fff001feddc = 0x37;
    *(uint8_t*)0x7fff001feddb = 0x8b;
    *(uint8_t*)0x7fff001fedda = 0x64;
    *(uint8_t*)0x7fff001fedd9 = 0x9f;
    *(uint64_t*)0x7fff001fedd8 = v3532;

    // 0x14058ab74: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4256;

    // 0x14058ab84: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4271;

    // 0x14058abd3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4361;

    // 0x14058abe1: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4376;

    // 0x14058abfd: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4413;

    // 0x14058ac07: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x94;
    *(uint8_t*)0x7fff001fedae = 0x2e;
    *(uint8_t*)0x7fff001fedad = 0x7e;
    *(uint8_t*)0x7fff001fedac = 0x82;
    *(uint8_t*)0x7fff001fedab = 0xfc;
    *(uint8_t*)0x7fff001fedaa = 0xeb;
    *(uint8_t*)0x7fff001feda9 = 0x57;
    *(uint64_t*)0x7fff001feda8 = v4428;

    // 0x14058ac12: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t405;
    *(uint8_t*)0x7fff001fed6e = t406;
    *(uint8_t*)0x7fff001fed6d = t407;
    *(uint8_t*)0x7fff001fed6c = t408;
    *(uint8_t*)0x7fff001fed6b = t409;
    *(uint8_t*)0x7fff001fed6a = t410;
    *(uint8_t*)0x7fff001fed69 = t411;
    *(uint64_t*)0x7fff001fed68 = v4441;

    // 0x14058ac1d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t412;
    *(uint8_t*)0x7fff001fed5e = t413;
    *(uint8_t*)0x7fff001fed5d = t414;
    *(uint8_t*)0x7fff001fed5c = t415;
    *(uint8_t*)0x7fff001fed5b = t416;
    *(uint8_t*)0x7fff001fed5a = t417;
    *(uint8_t*)0x7fff001fed59 = t418;
    *(uint64_t*)0x7fff001fed58 = v4454;

    // 0x14058ac28: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t419;
    *(uint8_t*)0x7fff001fedc6 = t420;
    *(uint8_t*)0x7fff001fedc5 = t421;
    *(uint8_t*)0x7fff001fedc4 = t422;
    *(uint8_t*)0x7fff001fedc3 = t423;
    *(uint8_t*)0x7fff001fedc2 = t424;
    *(uint8_t*)0x7fff001fedc1 = t425;
    *(uint64_t*)0x7fff001fedc0 = v4467;

    // 0x14058ac33: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v4480;

    // 0x14058ac41: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t426;
    *(uint8_t*)0x7fff001fed56 = t427;
    *(uint8_t*)0x7fff001fed55 = t428;
    *(uint8_t*)0x7fff001fed54 = t429;
    *(uint8_t*)0x7fff001fed53 = t430;
    *(uint8_t*)0x7fff001fed52 = t431;
    *(uint8_t*)0x7fff001fed51 = t432;
    *(uint64_t*)0x7fff001fed50 = v4493;

    // 0x14058ac5d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t433;
    *(uint8_t*)0x7fff001fed3e = t434;
    *(uint8_t*)0x7fff001fed3d = t435;
    *(uint8_t*)0x7fff001fed3c = t436;
    *(uint8_t*)0x7fff001fed3b = t437;
    *(uint8_t*)0x7fff001fed3a = t438;
    *(uint8_t*)0x7fff001fed39 = t439;
    *(uint64_t*)0x7fff001fed38 = v4510;

    // 0x14058ac6b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4523;

    // 0x14058ac81: mov esi, r8d
    *(bytes<0>*)<sym> = t440;

    // 0x14058ac94: and esi, eax
    *(bytes<0>*)<sym> = t441;

    // 0x14058ac98: cmp r12d, esi
    *(bytes<0>*)<sym> = t442;

    // 0x14058aca1: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t443;
    *(uint8_t*)0x7fff001fedb6 = t444;
    *(uint8_t*)0x7fff001fedb5 = t445;
    *(uint8_t*)0x7fff001fedb4 = t446;
    *(uint8_t*)0x7fff001fedb3 = t447;
    *(uint8_t*)0x7fff001fedb2 = t448;
    *(uint8_t*)0x7fff001fedb1 = t449;
    *(uint64_t*)0x7fff001fedb0 = v4506;

    // 0x14058aca9: add r15d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x14058acaf: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t451;

    // 0x14058acba: and r14d, eax
    *(bytes<0>*)<sym> = t452;

    // 0x14058acc7: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14058acdd: and ecx, r12d
    *(bytes<0>*)<sym> = t451;

    // 0x14058aceb: cmp eax, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x14058acf1: or r12d, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x14058acf9: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14058ad0b: add r12d, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x14058ad19: mov ebx, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x14058ad3c: shr edx, 9
    *(bytes<0>*)<sym> = t457;

    // 0x14058ad3f: and edx, 1
    *(bytes<0>*)<sym> = t458;

    // 0x14058ad42: mov eax, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x14058ae3e: movzx eax, r8b
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x14058ae65: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5270;

    // 0x14058aef8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5431;

    // 0x14058af2d: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t461;
    *(uint8_t*)0x7fff001fed9e = t462;
    *(uint8_t*)0x7fff001fed9d = t463;
    *(uint8_t*)0x7fff001fed9c = t464;
    *(uint8_t*)0x7fff001fed9b = t465;
    *(uint8_t*)0x7fff001fed9a = t466;
    *(uint8_t*)0x7fff001fed99 = t467;
    *(uint64_t*)0x7fff001fed98 = v5337;

    // 0x14058afd5: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5629;

    // 0x14058b0d3: cmp r8, rax
    *(bytes<0>*)<sym> = t468;

    // 0x14058b0de: and eax, esi
    *(bytes<0>*)<sym> = t469;

    // 0x14058b0e0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t470;
    *(uint8_t*)0x7fff001fee06 = t471;
    *(uint8_t*)0x7fff001fee05 = t472;
    *(uint8_t*)0x7fff001fee04 = t473;
    *(uint8_t*)0x7fff001fee03 = t474;
    *(uint8_t*)0x7fff001fee02 = t475;
    *(uint8_t*)0x7fff001fee01 = t476;
    *(uint64_t*)0x7fff001fee00 = v5990;

    // 0x14058b0f1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6016;

    // 0x14058b215: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6356;

    // 0x14058b23c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6409;

    // 0x14058b244: cmp qword ptr [rbp - 0xb8], 0
    *(bytes<0>*)<sym> = v4221;

    // 0x14058b2aa: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6447;

    // 0x14058b33f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t477;
    *(uint8_t*)0x7fff001fedf6 = t478;
    *(uint8_t*)0x7fff001fedf5 = t479;
    *(uint8_t*)0x7fff001fedf4 = t480;
    *(uint8_t*)0x7fff001fedf3 = t481;
    *(uint8_t*)0x7fff001fedf2 = t482;
    *(uint8_t*)0x7fff001fedf1 = t483;
    *(uint64_t*)0x7fff001fedf0 = v6741;

    // 0x14058b35e: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6772;

    // 0x14058b379: test rdx, rdx
    *(bytes<0>*)<sym> = v6243;

    // 0x14058b37f: and r9d, eax
    *(bytes<0>*)<sym> = t484;

    // 0x14058b38c: or ecx, edx
    *(bytes<0>*)<sym> = t485;

    // 0x14058b397: movzx eax, al
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x14058b39a: or ecx, eax
    *(bytes<0>*)<sym> = t488;

    // 0x14058b39f: and r15d, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x14058b3a8: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6803;

    // 0x14058b412: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7033;

    // 0x14058b43e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t490;
    *(uint8_t*)0x7fff001fee2e = t491;
    *(uint8_t*)0x7fff001fee2d = t492;
    *(uint8_t*)0x7fff001fee2c = t493;
    *(uint8_t*)0x7fff001fee2b = t494;
    *(uint8_t*)0x7fff001fee2a = t495;
    *(uint8_t*)0x7fff001fee29 = t496;
    *(uint64_t*)0x7fff001fee28 = v7111;

    // 0x14058b469: mov edi, r8d
    *(bytes<0>*)<sym> = t497;

    // 0x14058b471: and edi, esi
    *(bytes<0>*)<sym> = t498;

    // 0x14058b473: mov ecx, r8d
    *(bytes<0>*)<sym> = t497;

    // 0x14058b476: and ecx, 0x26734b8
    *(bytes<0>*)<sym> = t499;

    // 0x14058b47c: add ecx, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x14058b47e: lea eax, [r8 + 0x66734b8]
    *(bytes<0>*)<sym> = t501;

    // 0x14058b485: and eax, esi
    *(bytes<0>*)<sym> = t502;

    // 0x14058b487: neg ecx
    *(bytes<0>*)<sym> = t503;

    // 0x14058b489: add ecx, r8d
    *(bytes<0>*)<sym> = t504;

    // 0x14058b48c: add ecx, 0x66734b8
    *(bytes<0>*)<sym> = t505;

    // 0x14058b492: and ecx, esi
    *(bytes<0>*)<sym> = t506;

    // 0x14058b49b: mov r10d, edx
    *(bytes<0>*)<sym> = t507;

    // 0x14058b49e: and r10d, esi
    *(bytes<0>*)<sym> = t508;

    // 0x14058b4a8: and r14d, 0x59d7e1b
    *(bytes<0>*)<sym> = t509;

    // 0x14058b4b1: cmp ecx, eax
    *(bytes<0>*)<sym> = t510;

    // 0x14058b4b6: cmp eax, edi
    *(bytes<0>*)<sym> = t511;

    // 0x14058b4b8: adc edx, 0x6cebf0d
    *(bytes<0>*)<sym> = t512;

    // 0x14058b4c0: sub eax, r14d
    *(bytes<0>*)<sym> = t513;

    // 0x14058b4c3: sub eax, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x14058b4ce: and edi, esi
    *(bytes<0>*)<sym> = t515;

    // 0x14058b4d0: and edx, esi
    *(bytes<0>*)<sym> = t516;

    // 0x14058b4dd: and r8d, 0x31
    *(bytes<0>*)<sym> = t517;

    // 0x14058b4e3: cmp edi, edx
    *(bytes<0>*)<sym> = t518;

    // 0x14058b4e9: add r14d, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x14058b4ec: neg r14d
    *(bytes<0>*)<sym> = t520;

    // 0x14058b4f1: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t521;

    // 0x14058b4fc: and edi, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x14058b4fe: or edi, esi
    *(bytes<0>*)<sym> = t523;

    // 0x14058b500: add edi, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x14058b503: cmp edx, r10d
    *(bytes<0>*)<sym> = t525;

    // 0x14058b50e: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = t526;
    *(uint8_t*)0x7fff001fee46 = t527;
    *(uint8_t*)0x7fff001fee45 = t528;
    *(uint8_t*)0x7fff001fee44 = t529;
    *(uint8_t*)0x7fff001fee43 = t530;
    *(uint8_t*)0x7fff001fee42 = t531;
    *(uint8_t*)0x7fff001fee41 = t532;
    *(uint64_t*)0x7fff001fee40 = v7475;

    // 0x14058b511: mov qword ptr [r10 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t533;
    *(uint8_t*)0x7fff001fee4e = t534;
    *(uint8_t*)0x7fff001fee4d = t535;
    *(uint8_t*)0x7fff001fee4c = t536;
    *(uint8_t*)0x7fff001fee4b = t537;
    *(uint8_t*)0x7fff001fee4a = t538;
    *(uint8_t*)0x7fff001fee49 = t539;
    *(uint64_t*)0x7fff001fee48 = v7073;

    // 0x14058b515: mov qword ptr [r10 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t540;
    *(uint8_t*)0x7fff001fee76 = t541;
    *(uint8_t*)0x7fff001fee75 = t542;
    *(uint8_t*)0x7fff001fee74 = t543;
    *(uint8_t*)0x7fff001fee73 = t544;
    *(uint8_t*)0x7fff001fee72 = t545;
    *(uint8_t*)0x7fff001fee71 = t546;
    *(uint64_t*)0x7fff001fee70 = v6955;

    // 0x14058b51d: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7510;

    // 0x14058b528: mov qword ptr [r10 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t547;
    *(uint8_t*)0x7fff001fef46 = t548;
    *(uint8_t*)0x7fff001fef45 = t549;
    *(uint8_t*)0x7fff001fef44 = t550;
    *(uint8_t*)0x7fff001fef43 = t551;
    *(uint8_t*)0x7fff001fef42 = t552;
    *(uint8_t*)0x7fff001fef41 = t553;
    *(uint64_t*)0x7fff001fef40 = v7523;

    // 0x14058b536: mov qword ptr [r10 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7536;

    // 0x14058b541: sub eax, edi
    *(bytes<0>*)<sym> = t554;

    // 0x14058b550: add eax, 0x18
    *(bytes<0>*)<sym> = t555;

    // 0x14058b5a2: mov qword ptr [r10 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t556;
    *(uint8_t*)0x7fff001fef66 = t557;
    *(uint8_t*)0x7fff001fef65 = t558;
    *(uint8_t*)0x7fff001fef64 = t559;
    *(uint8_t*)0x7fff001fef63 = t560;
    *(uint8_t*)0x7fff001fef62 = t561;
    *(uint8_t*)0x7fff001fef61 = t562;
    *(uint64_t*)0x7fff001fef60 = v7690;

    // 0x14058b5fd: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t563;
    *(uint8_t*)0x7fff001fefb6 = t564;
    *(uint8_t*)0x7fff001fefb5 = t565;
    *(uint8_t*)0x7fff001fefb4 = t566;
    *(uint8_t*)0x7fff001fefb3 = t567;
    *(uint8_t*)0x7fff001fefb2 = t568;
    *(uint8_t*)0x7fff001fefb1 = t569;
    *(uint64_t*)0x7fff001fefb0 = v7808;

    // 0x14058b650: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf3;
    *(uint8_t*)0x7fff001fefde = 0x78;
    *(uint8_t*)0x7fff001fefdd = 0xf4;
    *(uint8_t*)0x7fff001fefdc = 0x66;
    *(uint8_t*)0x7fff001fefdb = 0x4f;
    *(uint8_t*)0x7fff001fefda = 0x45;
    *(uint8_t*)0x7fff001fefd9 = 0x93;
    *(uint64_t*)0x7fff001fefd8 = v7881;

    // 0x140483b44: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x140483b49;

    // 0x140483b51: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x140483b55;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t570;
    *(uint8_t*)0x7fff001feff6 = t571;
    *(uint8_t*)0x7fff001feff5 = t572;
    *(uint8_t*)0x7fff001feff4 = t573;
    *(uint8_t*)0x7fff001feff3 = t574;
    *(uint8_t*)0x7fff001feff2 = t575;
    *(uint8_t*)0x7fff001feff1 = t576;
    *(uint64_t*)0x7fff001feff0 = v8100;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t577;
    *(uint8_t*)0x7fff001fefee = t578;
    *(uint8_t*)0x7fff001fefed = t579;
    *(uint8_t*)0x7fff001fefec = t580;
    *(uint8_t*)0x7fff001fefeb = t581;
    *(uint8_t*)0x7fff001fefea = t582;
    *(uint8_t*)0x7fff001fefe9 = t583;
    *(uint64_t*)0x7fff001fefe8 = v8132;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t584;
    *(uint8_t*)0x7fff001fefe6 = t585;
    *(uint8_t*)0x7fff001fefe5 = t586;
    *(uint8_t*)0x7fff001fefe4 = t587;
    *(uint8_t*)0x7fff001fefe3 = t588;
    *(uint8_t*)0x7fff001fefe2 = t589;
    *(uint8_t*)0x7fff001fefe1 = t590;
    *(uint64_t*)0x7fff001fefe0 = v8130;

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
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;
```
