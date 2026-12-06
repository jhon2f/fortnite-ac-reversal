# Devirtualized pseudocode — chain driver_1403a1bf6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a1bf6` |
| seed | `0xfc49d0077bcea2ea` |
| insns_emulated | `4133` |
| expected_insns | `1159` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7ef24d32e412f66e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1446 |
| raw mem_writes | 8355 |
| stmts after lifting | 5331 |
| constant-only writes before fold | 3227 |
| constant-only writes after fold  | 3227 |
| byte-stores coalesced | 407 |
| stmts killed by DCE | 2337 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0x107df725c1f9f68a
   rcx = 0xcfa930bc9245252e
   rdx = 0x0
   r12 = 0x7fff001feec4
   r13 = 0x2000000
   rsp = 0x7fff001fedf8
   rip = 0x7ef24d32e412f670
```

## CSE common sub-expressions

```
    t1 = (v4208 - v4210)
    t2 = (v4220 - v4199)
    t3 = (v4230 + v4222)
    t4 = (v4199 + v4210)
    t5 = (v4343 - v4336)
    t6 = (v4353 + v4345)
    t7 = (v4336 + v4210)
    t8 = (v4212 - v4459)
    t9 = (v4474 + v4466)
   t10 = (v4459 + v4210)
   t11 = (v4821 ^ v4817)
   t12 = (v4823 * v4817)
   t13 = (v4834 >> 0x3c)
   t14 = (v4843 >> 0x20)
   t15 = (v4845 >> (zext<64>(extract<7:0>(v4836)) & 0x3f))
   t16 = (v4861 ^ v4859)
   t17 = (v4865 * v4859)
   t18 = (v4876 >> 0x3c)
   t19 = (v4885 >> 0x20)
   t20 = (v4887 >> (zext<64>(extract<7:0>(v4878)) & 0x3f))
   t21 = (v4852 ^ v4830)
   t22 = (v4901 * v4817)
   t23 = (v4894 ^ v4872)
   t24 = (v4912 * v4859)
   t25 = (v4925 ^ v4923)
   t26 = (v4927 * v4923)
   t27 = (v4938 >> 0x3c)
   t28 = (v4947 >> 0x20)
   t29 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t30 = (v4956 ^ v4934)
   t31 = (v4963 * v4923)
   t32 = (v4970 ^ v4908)
   t33 = (v4983 ^ v4981)
   t34 = (v4985 * v4981)
   t35 = (v4996 >> 0x3c)
   t36 = (v5005 >> 0x20)
   t37 = (v5007 >> (zext<64>(extract<7:0>(v4998)) & 0x3f))
   t38 = (v5021 ^ v4974)
   t39 = (v5014 ^ v4992)
   t40 = (v5030 * v4981)
   t41 = (v5037 ^ v4908)
   t42 = (v5048 ^ v5041)
   t43 = (v5057 - v5059)
   t44 = (v4919 ^ v4908)
   t45 = (v5133 + v5115)
   t46 = (v5050 | v5023)
   t47 = concat(0x0, ((v5163 == 1) ? 0x1 : 0x0))
   t48 = (v5184 ^ v5182)
   t49 = (v5186 * v5182)
   t50 = (v5197 >> 0x3c)
   t51 = (v5206 >> 0x20)
   t52 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
   t53 = (v5215 ^ v5193)
   t54 = (v5237 * v5182)
   t55 = (v5244 ^ v4908)
   t56 = concat(0x0, ((v5270 == 1) ? 0x1 : 0x0))
   t57 = (v5280 ^ v5276)
   t58 = (v5282 * v5276)
   t59 = (v5293 >> 0x3c)
   t60 = (v5302 >> 0x20)
   t61 = (v5304 >> (zext<64>(extract<7:0>(v5295)) & 0x3f))
   t62 = zext<?>(v5318)
   t63 = (v5311 ^ v5289)
   t64 = (v5337 * v5276)
   t65 = (v5350 ^ v5348)
   t66 = (v5354 * v5348)
   t67 = (v5365 >> 0x3c)
   t68 = (v5374 >> 0x20)
   t69 = (v5376 >> (zext<64>(extract<7:0>(v5367)) & 0x3f))
   t70 = (v5383 ^ v5361)
   t71 = (v5390 * v5348)
   t72 = (v5143 * v5319)
   t73 = -(v5401)
   t74 = (v5463 + v5455)
   t75 = (v5344 ^ v5397)
   t76 = (v5486 ^ v5479)
   t77 = concat(0x0, ((v5500 == 0) ? 0x1 : 0x0))
   t78 = (v5517 ^ v5515)
   t79 = (v5519 * v5515)
   t80 = (v5530 >> 0x3c)
   t81 = (v5539 >> 0x20)
   t82 = (v5541 >> (zext<64>(extract<7:0>(v5532)) & 0x3f))
   t83 = (v5548 ^ v5526)
   t84 = (v5568 * v5515)
   t85 = (v5575 ^ v5397)
   t86 = (v5586 ^ v5579)
   t87 = concat(0x0, ((v5600 == 0) ? 0x1 : 0x0))
   t88 = (v5617 ^ v5615)
   t89 = (v5619 * v5615)
   t90 = (v5630 >> 0x3c)
   t91 = (v5639 >> 0x20)
   t92 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t93 = (v5648 ^ v5626)
   t94 = (v5655 * v5615)
   t95 = (v5662 ^ v5397)
   t96 = (v5673 ^ v5666)
   t97 = concat(0x0, ((v5687 == 0) ? 0x1 : 0x0))
   t98 = (v5595 | v5495)
   t99 = (v5702 | v5682)
  t100 = concat(0x0, ((v5721 == 1) ? 0x1 : 0x0))
  t101 = (v5735 ^ v5733)
  t102 = (v5737 * v5733)
  t103 = (v5748 >> 0x3c)
  t104 = (v5757 >> 0x20)
  t105 = (v5759 >> (zext<64>(extract<7:0>(v5750)) & 0x3f))
  t106 = zext<?>(v5773)
  t107 = (v5766 ^ v5744)
  t108 = (v5792 * v5733)
  t109 = (v5799 ^ v5397)
  t110 = (v5473 + v5803)
  t111 = (v5832 - v5475)
  t112 = (v5853 + v5845)
  t113 = (v5884 * v5774)
  t114 = (v5475 + v5886)
  t115 = (v5927 - v5914)
  t116 = (v5937 + v5929)
  t117 = (v5876 * v5352)
  t118 = (v5970 - 0x1)
  t119 = (v5987 >> 0x27)
  t120 = (v5985 & v5996)
  t121 = (v5968 & v5996)
  t122 = (v5978 & v5996)
  t123 = zext<?>(v6044)
  t124 = zext<?>(v6047)
  t125 = zext<?>(v6086)
  t126 = zext<?>(v6094)
  t127 = zext<?>(v6102)
  t128 = (v6067 + v5352)
  t129 = (v6110 >> 0x3f)
  t130 = zext<?>(v6119)
  t131 = concat(extract<63:8>(v6120), (extract<7:0>(v6112) & extract<7:0>(v6102)))
  t132 = concat(extract<63:8>(v6120), ((extract<7:0>(v6112) & extract<7:0>(v6102)) ^ extract<7:0>(v6102)))
  t133 = (v6045 << 0x27)
  t134 = (v6136 | v6005)
  t135 = (v6152 ^ v6150)
  t136 = (v6154 * v6150)
  t137 = (v6165 >> 0x3c)
  t138 = (v6174 >> 0x20)
  t139 = (v6176 >> (zext<64>(extract<7:0>(v6167)) & 0x3f))
  t140 = (v6183 ^ v6161)
  t141 = (v6199 ^ v6197)
  t142 = (v6201 * v6197)
  t143 = (v6212 >> 0x3c)
  t144 = (v6221 >> 0x20)
  t145 = (v6223 >> (zext<64>(extract<7:0>(v6214)) & 0x3f))
  t146 = (v6190 * v6150)
  t147 = (v6230 ^ v6208)
  t148 = (v6241 * v6197)
  t149 = (v6237 ^ v6248)
  t150 = (v6261 ^ v6259)
  t151 = (v6263 * v6259)
  t152 = (v6274 >> 0x3c)
  t153 = (v6283 >> 0x20)
  t154 = (v6285 >> (zext<64>(extract<7:0>(v6276)) & 0x3f))
  t155 = (v6299 ^ v6252)
  t156 = (v6292 ^ v6270)
  t157 = (v6308 * v6259)
  t158 = (v6315 ^ v6248)
  t159 = (v6326 ^ v6319)
  t160 = (v6328 | v6301)
  t161 = (v6143 ^ v6342)
  t162 = (v6344 * v6342)
  t163 = (v6355 >> 0x3c)
  t164 = (v6364 >> 0x20)
  t165 = (v6366 >> (zext<64>(extract<7:0>(v6357)) & 0x3f))
  t166 = (v6373 ^ v6351)
  t167 = (v6380 * v6342)
  t168 = (v6387 ^ v6248)
  t169 = (v6398 ^ v6391)
  t170 = (v6400 | v6335)
  t171 = concat(extract<63:8>(v6351), ((v6412 == 0) ? 0x1 : 0x0))
  t172 = (v6466 + v6416)
  t173 = concat(extract<63:8>(v6120), ~(((extract<7:0>(v6112) & extract<7:0>(v6102)) ^ extract<7:0>(v6102))))
  t174 = concat(extract<63:8>(v6351), (((v6412 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6112) & extract<7:0>(v6102)) ^ extract<7:0>(v6102)))))
  t175 = concat(extract<63:8>(v6112), (extract<7:0>(v6112) & (((v6412 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6112) & extract<7:0>(v6102)) ^ extract<7:0>(v6102))))))
  t176 = concat(extract<63:8>(v6112), ((extract<7:0>(v6112) & (((v6412 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6112) & extract<7:0>(v6102)) ^ extract<7:0>(v6102))))) ^ (((v6412 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6112) & extract<7:0>(v6102)) ^ extract<7:0>(v6102))))))
  t177 = zext<?>(v6719)
  t178 = (v6961 + v5473)
  t179 = (v6968 - v5475)
  t180 = (v6976 - v5886)
  t181 = (v7008 + v7000)
  t182 = (v7020 + v5401)
  t183 = (v7028 + v5914)
  t184 = (v7060 + v7052)
  t185 = (v7158 * v7148)
  t186 = (v7171 - v7165)
  t187 = (v7148 - v7165)
  t188 = (v7179 + v7199)
  t189 = (v7189 - v7199)
  t190 = (v7259 * v7267)
  t191 = (v7269 + v7231)
  t192 = (v7289 - v7287)
  t193 = (v7283 - v7287)
  t194 = (v7305 - v7299)
  t195 = (v7321 + v7313)
  t196 = (v7323 * v7267)
  t197 = (v7333 + v7299)
  t198 = (v7374 * v7287)
  t199 = (v7380 * v7287)
  t200 = (v7221 + v7273)
  t201 = -(v7273)
  t202 = (v7427 * v7331)
  t203 = (v7443 - v7435)
  t204 = (v7386 + v7337)
  t205 = -(v7337)
  t206 = (v7507 * v7219)
  t207 = (v7516 + v7203)
  t208 = (v7578 - v7570)
  t209 = (v7580 * v7439)
  t210 = (v7376 - v7570)
  t211 = (v7382 - v7570)
  t212 = (v7474 - v7570)
  t213 = (v7570 + v7588)
  t214 = (v7592 - v7588)
  t215 = (v7600 - v7588)
  t216 = (v7608 - v7588)
  t217 = (v7766 * v7746)
  t218 = (v7831 * v7833)
  t219 = (v7514 | v5437)
  t220 = (v7839 * v7833)
  t221 = (v7852 * v7850)
  t222 = (v7854 + v7835)
  t223 = (v7846 * v7829)
  t224 = (v7870 * v7833)
  t225 = (v7876 + v7872)
  t226 = (v7886 * v7833)
  t227 = (v7892 + v7888)
  t228 = (v7833 * v7850)
  t229 = (v7902 + v6067)
  t230 = (v7878 + v7866)
  t231 = (v7906 + v7866)
  t232 = (v7894 + v7936)
  t233 = (v8011 + v7435)
  t234 = (v8027 + v8019)
  t235 = (v8077 | v8079)
  t236 = (v8090 | v8081)
  t237 = (v8126 * v8119)
  t238 = (v8132 + v8128)
  t239 = (v8134 * v3052)
  t240 = concat(0x0, (((v5500 == 0) ? 0x1 : 0x0) | ((v5600 == 0) ? 0x1 : 0x0)))
  t241 = concat(0x0, (((v5687 == 0) ? 0x1 : 0x0) | (((v5500 == 0) ? 0x1 : 0x0) | ((v5600 == 0) ? 0x1 : 0x0))))
  t242 = concat(0x0, ((((v5687 == 0) ? 0x1 : 0x0) | (((v5500 == 0) ? 0x1 : 0x0) | ((v5600 == 0) ? 0x1 : 0x0))) & 0x4))
  t243 = zext<?>(v8245)
  t244 = (v8164 * v8257)
  t245 = (v8257 * v8152)
  t246 = extract<127:64>((zext<?>(v8257) * 0xffffffffffffffff))
  t247 = (v8269 | v8264)
  t248 = (v8268 + v8148)
  t249 = ((v8273 + v8160) + zext<?>(v8282))
  t250 = (v8354 - v8352)
  t251 = (v8345 * v8356)
  t252 = (v8364 + v8352)
  t253 = (v8387 + v5115)
  t254 = (v8389 * v8397)
  t255 = (v8403 - v8399)
  t256 = (v8413 + v8405)
  t257 = (v8415 * v8336)
  t258 = (v8423 + v8399)
  t259 = (v8435 - v8427)
  t260 = (v8459 - v8451)
  t261 = (v8451 + v2792)
  t262 = (v8477 + v8469)
  t263 = (v8538 * v8397)
  t264 = -(v8540)
  t265 = (v8552 + v8544)
  t266 = (v8544 - v8562)
  t267 = (v8566 + v8536)
  t268 = (v8574 * v8336)
  t269 = (v8566 - v8576)
  t270 = (v8588 + v8580)
  t271 = (v8536 + v8602)
  t272 = (v8632 + v8630)
  t273 = (v8648 + v8540)
  t274 = (v8656 + v8562)
  t275 = (v8664 + v8576)
  t276 = (v8696 + v7096)
  t277 = (v8712 + v8704)
  t278 = zext<?>(v8802)
  t279 = zext<?>(v9529)
  t280 = zext<?>(v9606)
  t281 = zext<?>(v9683)
  t282 = zext<?>(v9836)
  t283 = zext<?>(v10065)
  t284 = zext<?>(v10104)
  t285 = zext<?>(v10181)
  t286 = zext<?>(v10296)
  t287 = zext<?>(v10335)
  t288 = zext<?>(v10374)
  t289 = (v10729 ^ v10715)
  t290 = zext<?>(v10956)
  t291 = zext<?>(v11835)
  t292 = zext<?>(v11988)
  t293 = zext<?>(v12217)
  t294 = zext<?>(v12256)
  t295 = zext<?>(v12447)
  t296 = zext<?>(v12486)
  t297 = zext<?>(v12525)
  t298 = (v12835 ^ v12683)
  t299 = (v12901 ^ v12683)
  t300 = (v12940 ^ v12683)
  t301 = zext<?>(v13090)
  t302 = (v13165 * v13163)
  t303 = (v13171 >> 0x20)
  t304 = (v13180 >> 0x3c)
  t305 = (v13173 >> (zext<64>(extract<7:0>(v13182)) & 0x3f))
  t306 = (v13189 ^ v13167)
  t307 = (v13196 * v13163)
  t308 = (v13203 ^ v13161)
  t309 = (v13214 * v13207)
  t310 = (v13220 ^ v13161)
  t311 = (v13222 ^ v13216)
  t312 = (v13236 * v13207)
  t313 = (v13242 ^ v13238)
  t314 = (v13251 * v13207)
  t315 = (v13257 - v13253)
  t316 = extract<63:56>(v2048)
  t317 = extract<55:48>(v2048)
  t318 = extract<47:40>(v2048)
  t319 = extract<39:32>(v2048)
  t320 = extract<31:24>(v2048)
  t321 = extract<23:16>(v2048)
  t322 = extract<15:8>(v2048)
  t323 = extract<63:56>(v2050)
  t324 = extract<55:48>(v2050)
  t325 = extract<47:40>(v2050)
  t326 = extract<39:32>(v2050)
  t327 = extract<31:24>(v2050)
  t328 = extract<23:16>(v2050)
  t329 = extract<15:8>(v2050)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2058)
  t338 = extract<55:48>(v2058)
  t339 = extract<47:40>(v2058)
  t340 = extract<39:32>(v2058)
  t341 = extract<31:24>(v2058)
  t342 = extract<23:16>(v2058)
  t343 = extract<15:8>(v2058)
  t344 = extract<63:56>(v2056)
  t345 = extract<55:48>(v2056)
  t346 = extract<47:40>(v2056)
  t347 = extract<39:32>(v2056)
  t348 = extract<31:24>(v2056)
  t349 = extract<23:16>(v2056)
  t350 = extract<15:8>(v2056)
  t351 = extract<63:56>(v2051)
  t352 = extract<55:48>(v2051)
  t353 = extract<47:40>(v2051)
  t354 = extract<39:32>(v2051)
  t355 = extract<31:24>(v2051)
  t356 = extract<23:16>(v2051)
  t357 = extract<15:8>(v2051)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2055)
  t366 = extract<55:48>(v2055)
  t367 = extract<47:40>(v2055)
  t368 = extract<39:32>(v2055)
  t369 = extract<31:24>(v2055)
  t370 = extract<23:16>(v2055)
  t371 = extract<15:8>(v2055)
  t372 = extract<63:56>(v2057)
  t373 = extract<55:48>(v2057)
  t374 = extract<47:40>(v2057)
  t375 = extract<39:32>(v2057)
  t376 = extract<31:24>(v2057)
  t377 = extract<23:16>(v2057)
  t378 = extract<15:8>(v2057)
  t379 = extract<63:56>(v2403)
  t380 = extract<55:48>(v2403)
  t381 = extract<47:40>(v2403)
  t382 = extract<39:32>(v2403)
  t383 = extract<31:24>(v2403)
  t384 = extract<23:16>(v2403)
  t385 = extract<15:8>(v2403)
  t386 = extract<63:56>(v2059)
  t387 = extract<55:48>(v2059)
  t388 = extract<47:40>(v2059)
  t389 = extract<39:32>(v2059)
  t390 = extract<31:24>(v2059)
  t391 = extract<23:16>(v2059)
  t392 = extract<15:8>(v2059)
  t393 = extract<63:56>(v2049)
  t394 = extract<55:48>(v2049)
  t395 = extract<47:40>(v2049)
  t396 = extract<39:32>(v2049)
  t397 = extract<31:24>(v2049)
  t398 = extract<23:16>(v2049)
  t399 = extract<15:8>(v2049)
  t400 = extract<63:56>(v2805)
  t401 = extract<55:48>(v2805)
  t402 = extract<47:40>(v2805)
  t403 = extract<39:32>(v2805)
  t404 = extract<31:24>(v2805)
  t405 = extract<23:16>(v2805)
  t406 = extract<15:8>(v2805)
  t407 = extract<63:56>(v2818)
  t408 = extract<55:48>(v2818)
  t409 = extract<47:40>(v2818)
  t410 = extract<39:32>(v2818)
  t411 = extract<31:24>(v2818)
  t412 = extract<23:16>(v2818)
  t413 = extract<15:8>(v2818)
  t414 = extract<63:56>(v2968)
  t415 = extract<55:48>(v2968)
  t416 = extract<47:40>(v2968)
  t417 = extract<39:32>(v2968)
  t418 = extract<31:24>(v2968)
  t419 = extract<23:16>(v2968)
  t420 = extract<15:8>(v2968)
  t421 = extract<63:56>(v2983)
  t422 = extract<55:48>(v2983)
  t423 = extract<47:40>(v2983)
  t424 = extract<39:32>(v2983)
  t425 = extract<31:24>(v2983)
  t426 = extract<23:16>(v2983)
  t427 = extract<15:8>(v2983)
  t428 = extract<63:56>(v3000)
  t429 = extract<55:48>(v3000)
  t430 = extract<47:40>(v3000)
  t431 = extract<39:32>(v3000)
  t432 = extract<31:24>(v3000)
  t433 = extract<23:16>(v3000)
  t434 = extract<15:8>(v3000)
  t435 = extract<63:56>(v3013)
  t436 = extract<55:48>(v3013)
  t437 = extract<47:40>(v3013)
  t438 = extract<39:32>(v3013)
  t439 = extract<31:24>(v3013)
  t440 = extract<23:16>(v3013)
  t441 = extract<15:8>(v3013)
  t442 = extract<63:56>(v3026)
  t443 = extract<55:48>(v3026)
  t444 = extract<47:40>(v3026)
  t445 = extract<39:32>(v3026)
  t446 = extract<31:24>(v3026)
  t447 = extract<23:16>(v3026)
  t448 = extract<15:8>(v3026)
  t449 = extract<63:56>(v3039)
  t450 = extract<55:48>(v3039)
  t451 = extract<47:40>(v3039)
  t452 = extract<39:32>(v3039)
  t453 = extract<31:24>(v3039)
  t454 = extract<23:16>(v3039)
  t455 = extract<15:8>(v3039)
  t456 = extract<63:56>(v3052)
  t457 = extract<55:48>(v3052)
  t458 = extract<47:40>(v3052)
  t459 = extract<39:32>(v3052)
  t460 = extract<31:24>(v3052)
  t461 = extract<23:16>(v3052)
  t462 = extract<15:8>(v3052)
  t463 = extract<63:56>(v3091)
  t464 = extract<55:48>(v3091)
  t465 = extract<47:40>(v3091)
  t466 = extract<39:32>(v3091)
  t467 = extract<31:24>(v3091)
  t468 = extract<23:16>(v3091)
  t469 = extract<15:8>(v3091)
  t470 = extract<31:24>(v4131)
  t471 = extract<23:16>(v4131)
  t472 = extract<15:8>(v4131)
  t473 = extract<7:0>(v4131)
  t474 = extract<31:0>(v4131)
  t475 = extract<63:56>(v5115)
  t476 = extract<55:48>(v5115)
  t477 = extract<47:40>(v5115)
  t478 = extract<39:32>(v5115)
  t479 = extract<31:24>(v5115)
  t480 = extract<23:16>(v5115)
  t481 = extract<15:8>(v5115)
  t482 = extract<63:56>(v5165)
  t483 = extract<55:48>(v5165)
  t484 = extract<47:40>(v5165)
  t485 = extract<39:32>(v5165)
  t486 = extract<31:24>(v5165)
  t487 = extract<23:16>(v5165)
  t488 = extract<15:8>(v5165)
  t489 = (v5248 - v5255)
  t490 = (extract<31:0>(v5274) & extract<31:0>(v5180))
  t491 = extract<63:56>(v5319)
  t492 = extract<55:48>(v5319)
  t493 = extract<47:40>(v5319)
  t494 = extract<39:32>(v5319)
  t495 = extract<31:24>(v5318)
  t496 = extract<23:16>(v5318)
  t497 = extract<15:8>(v5318)
  t498 = extract<63:56>(v5401)
  t499 = extract<55:48>(v5401)
  t500 = extract<47:40>(v5401)
  t501 = extract<39:32>(v5401)
  t502 = extract<31:24>(v5401)
  t503 = extract<23:16>(v5401)
  t504 = extract<15:8>(v5401)
  t505 = (extract<31:0>(v5731) & 0x1)
  t506 = extract<63:56>(v5774)
  t507 = extract<55:48>(v5774)
  t508 = extract<47:40>(v5774)
  t509 = extract<39:32>(v5774)
  t510 = extract<31:24>(v5773)
  t511 = extract<23:16>(v5773)
  t512 = extract<15:8>(v5773)
  t513 = extract<63:56>(v5803)
  t514 = extract<55:48>(v5803)
  t515 = extract<47:40>(v5803)
  t516 = extract<39:32>(v5803)
  t517 = extract<31:24>(v5803)
  t518 = extract<23:16>(v5803)
  t519 = extract<15:8>(v5803)
  t520 = extract<63:56>(v5473)
  t521 = extract<55:48>(v5473)
  t522 = extract<47:40>(v5473)
  t523 = extract<39:32>(v5473)
  t524 = extract<31:24>(v5473)
  t525 = extract<23:16>(v5473)
  t526 = extract<15:8>(v5473)
  t527 = extract<63:56>(v5475)
  t528 = extract<55:48>(v5475)
  t529 = extract<47:40>(v5475)
  t530 = extract<39:32>(v5475)
  t531 = extract<31:24>(v5475)
  t532 = extract<23:16>(v5475)
  t533 = extract<15:8>(v5475)
  t534 = extract<63:56>(v5886)
  t535 = extract<55:48>(v5886)
  t536 = extract<47:40>(v5886)
  t537 = extract<39:32>(v5886)
  t538 = extract<31:24>(v5886)
  t539 = extract<23:16>(v5886)
  t540 = extract<15:8>(v5886)
  t541 = extract<63:56>(v5914)
  t542 = extract<55:48>(v5914)
  t543 = extract<47:40>(v5914)
  t544 = extract<39:32>(v5914)
  t545 = extract<31:24>(v5914)
  t546 = extract<23:16>(v5914)
  t547 = extract<15:8>(v5914)
  t548 = (v6029 - v6005)
  t549 = extract<31:0>(v5989)
  t550 = (extract<31:0>(v5989) + zext<?>(v6038))
  t551 = (v6047 - 0x1)
  t552 = (v6086 >> 0x18)
  t553 = (v6094 & 0x1)
  t554 = extract<31:0>(v6112)
  t555 = ((extract<7:0>(v6112) & (((v6412 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6112) & extract<7:0>(v6102)) ^ extract<7:0>(v6102))))) ^ (((v6412 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6112) & extract<7:0>(v6102)) ^ extract<7:0>(v6102)))))
  t556 = zext<?>(v6718)
  t557 = extract<63:56>(v7096)
  t558 = extract<55:48>(v7096)
  t559 = extract<47:40>(v7096)
  t560 = extract<39:32>(v7096)
  t561 = extract<31:24>(v7096)
  t562 = extract<23:16>(v7096)
  t563 = extract<15:8>(v7096)
  t564 = extract<63:56>(v7388)
  t565 = extract<55:48>(v7388)
  t566 = extract<47:40>(v7388)
  t567 = extract<39:32>(v7388)
  t568 = extract<31:24>(v7388)
  t569 = extract<23:16>(v7388)
  t570 = extract<15:8>(v7388)
  t571 = extract<63:56>(v7476)
  t572 = extract<55:48>(v7476)
  t573 = extract<47:40>(v7476)
  t574 = extract<39:32>(v7476)
  t575 = extract<31:24>(v7476)
  t576 = extract<23:16>(v7476)
  t577 = extract<15:8>(v7476)
  t578 = extract<63:56>(v7530)
  t579 = extract<55:48>(v7530)
  t580 = extract<47:40>(v7530)
  t581 = extract<39:32>(v7530)
  t582 = extract<31:24>(v7530)
  t583 = extract<23:16>(v7530)
  t584 = extract<15:8>(v7530)
  t585 = extract<63:56>(v7520)
  t586 = extract<55:48>(v7520)
  t587 = extract<47:40>(v7520)
  t588 = extract<39:32>(v7520)
  t589 = extract<31:24>(v7520)
  t590 = extract<23:16>(v7520)
  t591 = extract<15:8>(v7520)
  t592 = extract<63:56>(v7706)
  t593 = extract<55:48>(v7706)
  t594 = extract<47:40>(v7706)
  t595 = extract<39:32>(v7706)
  t596 = extract<31:24>(v7706)
  t597 = extract<23:16>(v7706)
  t598 = extract<15:8>(v7706)
  t599 = extract<63:56>(v7725)
  t600 = extract<55:48>(v7725)
  t601 = extract<47:40>(v7725)
  t602 = extract<39:32>(v7725)
  t603 = extract<31:24>(v7725)
  t604 = extract<23:16>(v7725)
  t605 = extract<15:8>(v7725)
  t606 = extract<63:56>(v7810)
  t607 = extract<55:48>(v7810)
  t608 = extract<47:40>(v7810)
  t609 = extract<39:32>(v7810)
  t610 = extract<31:24>(v7810)
  t611 = extract<23:16>(v7810)
  t612 = extract<15:8>(v7810)
  t613 = extract<63:56>(v7992)
  t614 = extract<55:48>(v7992)
  t615 = extract<47:40>(v7992)
  t616 = extract<39:32>(v7992)
  t617 = extract<31:24>(v7992)
  t618 = extract<23:16>(v7992)
  t619 = extract<15:8>(v7992)
  t620 = extract<63:56>(v8037)
  t621 = extract<55:48>(v8037)
  t622 = extract<47:40>(v8037)
  t623 = extract<39:32>(v8037)
  t624 = extract<31:24>(v8037)
  t625 = extract<23:16>(v8037)
  t626 = extract<15:8>(v8037)
  t627 = extract<63:56>(v8056)
  t628 = extract<55:48>(v8056)
  t629 = extract<47:40>(v8056)
  t630 = extract<39:32>(v8056)
  t631 = extract<31:24>(v8056)
  t632 = extract<23:16>(v8056)
  t633 = extract<15:8>(v8056)
  t634 = extract<63:56>(v8142)
  t635 = extract<55:48>(v8142)
  t636 = extract<47:40>(v8142)
  t637 = extract<39:32>(v8142)
  t638 = extract<31:24>(v8142)
  t639 = extract<23:16>(v8142)
  t640 = extract<15:8>(v8142)
  t641 = ((((v5687 == 0) ? 0x1 : 0x0) | (((v5500 == 0) ? 0x1 : 0x0) | ((v5600 == 0) ? 0x1 : 0x0))) & 0x4)
  t642 = zext<?>(v8244)
  t643 = extract<63:56>(v8280)
  t644 = extract<55:48>(v8280)
  t645 = extract<47:40>(v8280)
  t646 = extract<39:32>(v8280)
  t647 = extract<31:24>(v8280)
  t648 = extract<23:16>(v8280)
  t649 = extract<15:8>(v8280)
  t650 = extract<63:56>(v8288)
  t651 = extract<55:48>(v8288)
  t652 = extract<47:40>(v8288)
  t653 = extract<39:32>(v8288)
  t654 = extract<31:24>(v8288)
  t655 = extract<23:16>(v8288)
  t656 = extract<15:8>(v8288)
  t657 = extract<63:56>(v8368)
  t658 = extract<55:48>(v8368)
  t659 = extract<47:40>(v8368)
  t660 = extract<39:32>(v8368)
  t661 = extract<31:24>(v8368)
  t662 = extract<23:16>(v8368)
  t663 = extract<15:8>(v8368)
  t664 = extract<63:56>(v8493)
  t665 = extract<55:48>(v8493)
  t666 = extract<47:40>(v8493)
  t667 = extract<39:32>(v8493)
  t668 = extract<31:24>(v8493)
  t669 = extract<23:16>(v8493)
  t670 = extract<15:8>(v8493)
  t671 = concat(v8308, v8309, v8310, v8311, v8312, v8313, v8314, v8315, v8297, v8298, v8299, v8300, v8301, v8302, v8303, v8304)
  t672 = extract<63:56>(v8748)
  t673 = extract<55:48>(v8748)
  t674 = extract<47:40>(v8748)
  t675 = extract<39:32>(v8748)
  t676 = extract<31:24>(v8748)
  t677 = extract<23:16>(v8748)
  t678 = extract<15:8>(v8748)
  t679 = extract<63:56>(v8754)
  t680 = extract<55:48>(v8754)
  t681 = extract<47:40>(v8754)
  t682 = extract<39:32>(v8754)
  t683 = extract<31:24>(v8754)
  t684 = extract<23:16>(v8754)
  t685 = extract<15:8>(v8754)
  t686 = extract<63:56>(v8758)
  t687 = extract<55:48>(v8758)
  t688 = extract<47:40>(v8758)
  t689 = extract<39:32>(v8758)
  t690 = extract<31:24>(v8758)
  t691 = extract<23:16>(v8758)
  t692 = extract<15:8>(v8758)
  t693 = extract<63:56>(v8760)
  t694 = extract<55:48>(v8760)
  t695 = extract<47:40>(v8760)
  t696 = extract<39:32>(v8760)
  t697 = extract<31:24>(v8760)
  t698 = extract<23:16>(v8760)
  t699 = extract<15:8>(v8760)
  t700 = extract<63:56>(v8768)
  t701 = extract<55:48>(v8768)
  t702 = extract<47:40>(v8768)
  t703 = extract<39:32>(v8768)
  t704 = extract<31:24>(v8768)
  t705 = extract<23:16>(v8768)
  t706 = extract<15:8>(v8768)
  t707 = extract<63:56>(v8780)
  t708 = extract<55:48>(v8780)
  t709 = extract<47:40>(v8780)
  t710 = extract<39:32>(v8780)
  t711 = extract<31:24>(v8780)
  t712 = extract<23:16>(v8780)
  t713 = extract<15:8>(v8780)
  t714 = extract<63:56>(v9049)
  t715 = extract<55:48>(v9049)
  t716 = extract<47:40>(v9049)
  t717 = extract<39:32>(v9049)
  t718 = extract<31:24>(v9049)
  t719 = extract<23:16>(v9049)
  t720 = extract<15:8>(v9049)
  t721 = extract<63:56>(v9096)
  t722 = extract<55:48>(v9096)
  t723 = extract<47:40>(v9096)
  t724 = extract<39:32>(v9096)
  t725 = extract<31:24>(v9096)
  t726 = extract<23:16>(v9096)
  t727 = extract<15:8>(v9096)
  t728 = extract<63:56>(v8798)
  t729 = extract<55:48>(v8798)
  t730 = extract<47:40>(v8798)
  t731 = extract<39:32>(v8798)
  t732 = extract<31:24>(v8798)
  t733 = extract<23:16>(v8798)
  t734 = extract<15:8>(v8798)
  t735 = extract<63:56>(v8778)
  t736 = extract<55:48>(v8778)
  t737 = extract<47:40>(v8778)
  t738 = extract<39:32>(v8778)
  t739 = extract<31:24>(v8778)
  t740 = extract<23:16>(v8778)
  t741 = extract<15:8>(v8778)
  t742 = extract<63:56>(v9174)
  t743 = extract<55:48>(v9174)
  t744 = extract<47:40>(v9174)
  t745 = extract<39:32>(v9174)
  t746 = extract<31:24>(v9174)
  t747 = extract<23:16>(v9174)
  t748 = extract<15:8>(v9174)
  t749 = extract<63:56>(v8782)
  t750 = extract<55:48>(v8782)
  t751 = extract<47:40>(v8782)
  t752 = extract<39:32>(v8782)
  t753 = extract<31:24>(v8782)
  t754 = extract<23:16>(v8782)
  t755 = extract<15:8>(v8782)
  t756 = extract<63:56>(v8784)
  t757 = extract<55:48>(v8784)
  t758 = extract<47:40>(v8784)
  t759 = extract<39:32>(v8784)
  t760 = extract<31:24>(v8784)
  t761 = extract<23:16>(v8784)
  t762 = extract<15:8>(v8784)
  t763 = extract<63:56>(v8790)
  t764 = extract<55:48>(v8790)
  t765 = extract<47:40>(v8790)
  t766 = extract<39:32>(v8790)
  t767 = extract<31:24>(v8790)
  t768 = extract<23:16>(v8790)
  t769 = extract<15:8>(v8790)
  t770 = extract<63:56>(v9171)
  t771 = extract<55:48>(v9171)
  t772 = extract<47:40>(v9171)
  t773 = extract<39:32>(v9171)
  t774 = extract<31:24>(v9171)
  t775 = extract<23:16>(v9171)
  t776 = extract<15:8>(v9171)
  t777 = extract<63:56>(v8800)
  t778 = extract<55:48>(v8800)
  t779 = extract<47:40>(v8800)
  t780 = extract<39:32>(v8800)
  t781 = extract<31:24>(v8800)
  t782 = extract<23:16>(v8800)
  t783 = extract<15:8>(v8800)
  t784 = extract<63:56>(v8805)
  t785 = extract<55:48>(v8805)
  t786 = extract<47:40>(v8805)
  t787 = extract<39:32>(v8805)
  t788 = extract<31:24>(v8805)
  t789 = extract<23:16>(v8805)
  t790 = extract<15:8>(v8805)
  t791 = concat(v8862, v8863, v8864, v8865, v8866, v8867, v8868, v8869, v8843, v8844, v8845, v8846, v8847, v8848, v8849, v8850)
  t792 = concat(v8892, v8893, v8894, v8895, v8896, v8897, v8898, v8899, v8873, v8874, v8875, v8876, v8877, v8878, v8879, v8880)
  t793 = concat(v8933, v8934, v8935, v8936, v8937, v8938, v8939, v8940, v8922, v8923, v8924, v8925, v8926, v8927, v8928, v8929)
  t794 = concat(v9039, v9040, v9041, v9042, v9043, v9044, v9045, v9046, v9001, v9002, v9003, v9004, v9005, v9006, v9007, v9008)
  t795 = concat(v9229, v9230, v9231, v9232, v9233, v9234, v9235, v9236, v9218, v9219, v9220, v9221, v9222, v9223, v9224, v9225)
  t796 = concat(v9251, v9252, v9253, v9254, v9255, v9256, v9257, v9258, v9240, v9241, v9242, v9243, v9244, v9245, v9246, v9247)
  t797 = concat(v9292, v9293, v9294, v9295, v9296, v9297, v9298, v9299, v9273, v9274, v9275, v9276, v9277, v9278, v9279, v9280)
  t798 = concat(v9352, v9353, v9354, v9355, v9356, v9357, v9358, v9359, v9333, v9334, v9335, v9336, v9337, v9338, v9339, v9340)
  t799 = concat(v9382, v9383, v9384, v9385, v9386, v9387, v9388, v9389, v9363, v9364, v9365, v9366, v9367, v9368, v9369, v9370)
  t800 = concat(v9393, v9394, v9395, v9396, v9397, v9398, v9399, v9400, v9374, v9375, v9376, v9377, v9378, v9379, v9380, v9381)
  t801 = extract<63:56>(v10518)
  t802 = extract<55:48>(v10518)
  t803 = extract<47:40>(v10518)
  t804 = extract<39:32>(v10518)
  t805 = extract<31:24>(v10518)
  t806 = extract<23:16>(v10518)
  t807 = extract<15:8>(v10518)
  t808 = extract<63:56>(v10510)
  t809 = extract<55:48>(v10510)
  t810 = extract<47:40>(v10510)
  t811 = extract<39:32>(v10510)
  t812 = extract<31:24>(v10510)
  t813 = extract<23:16>(v10510)
  t814 = extract<15:8>(v10510)
  t815 = extract<63:56>(v10512)
  t816 = extract<55:48>(v10512)
  t817 = extract<47:40>(v10512)
  t818 = extract<39:32>(v10512)
  t819 = extract<31:24>(v10512)
  t820 = extract<23:16>(v10512)
  t821 = extract<15:8>(v10512)
  t822 = extract<63:56>(v10522)
  t823 = extract<55:48>(v10522)
  t824 = extract<47:40>(v10522)
  t825 = extract<39:32>(v10522)
  t826 = extract<31:24>(v10522)
  t827 = extract<23:16>(v10522)
  t828 = extract<15:8>(v10522)
  t829 = extract<63:56>(v10520)
  t830 = extract<55:48>(v10520)
  t831 = extract<47:40>(v10520)
  t832 = extract<39:32>(v10520)
  t833 = extract<31:24>(v10520)
  t834 = extract<23:16>(v10520)
  t835 = extract<15:8>(v10520)
  t836 = extract<63:56>(v10508)
  t837 = extract<55:48>(v10508)
  t838 = extract<47:40>(v10508)
  t839 = extract<39:32>(v10508)
  t840 = extract<31:24>(v10508)
  t841 = extract<23:16>(v10508)
  t842 = extract<15:8>(v10508)
  t843 = extract<63:56>(v10772)
  t844 = extract<55:48>(v10772)
  t845 = extract<47:40>(v10772)
  t846 = extract<39:32>(v10772)
  t847 = extract<31:24>(v10772)
  t848 = extract<23:16>(v10772)
  t849 = extract<15:8>(v10772)
  t850 = extract<63:56>(v10778)
  t851 = extract<55:48>(v10778)
  t852 = extract<47:40>(v10778)
  t853 = extract<39:32>(v10778)
  t854 = extract<31:24>(v10778)
  t855 = extract<23:16>(v10778)
  t856 = extract<15:8>(v10778)
  t857 = extract<63:56>(v10861)
  t858 = extract<55:48>(v10861)
  t859 = extract<47:40>(v10861)
  t860 = extract<39:32>(v10861)
  t861 = extract<31:24>(v10861)
  t862 = extract<23:16>(v10861)
  t863 = extract<15:8>(v10861)
  t864 = concat(v10386, v10387, v10388, v10389, v10390, v10391, v10392, v10393, v10339, v10340, v10341, v10342, v10343, v10344, v10345, v10346)
  t865 = extract<63:56>(v10912)
  t866 = extract<55:48>(v10912)
  t867 = extract<47:40>(v10912)
  t868 = extract<39:32>(v10912)
  t869 = extract<31:24>(v10912)
  t870 = extract<23:16>(v10912)
  t871 = extract<15:8>(v10912)
  t872 = extract<63:56>(v10914)
  t873 = extract<55:48>(v10914)
  t874 = extract<47:40>(v10914)
  t875 = extract<39:32>(v10914)
  t876 = extract<31:24>(v10914)
  t877 = extract<23:16>(v10914)
  t878 = extract<15:8>(v10914)
  t879 = extract<63:56>(v10922)
  t880 = extract<55:48>(v10922)
  t881 = extract<47:40>(v10922)
  t882 = extract<39:32>(v10922)
  t883 = extract<31:24>(v10922)
  t884 = extract<23:16>(v10922)
  t885 = extract<15:8>(v10922)
  t886 = extract<63:56>(v10952)
  t887 = extract<55:48>(v10952)
  t888 = extract<47:40>(v10952)
  t889 = extract<39:32>(v10952)
  t890 = extract<31:24>(v10952)
  t891 = extract<23:16>(v10952)
  t892 = extract<15:8>(v10952)
  t893 = extract<63:56>(v10932)
  t894 = extract<55:48>(v10932)
  t895 = extract<47:40>(v10932)
  t896 = extract<39:32>(v10932)
  t897 = extract<31:24>(v10932)
  t898 = extract<23:16>(v10932)
  t899 = extract<15:8>(v10932)
  t900 = extract<63:56>(v10936)
  t901 = extract<55:48>(v10936)
  t902 = extract<47:40>(v10936)
  t903 = extract<39:32>(v10936)
  t904 = extract<31:24>(v10936)
  t905 = extract<23:16>(v10936)
  t906 = extract<15:8>(v10936)
  t907 = extract<63:56>(v10938)
  t908 = extract<55:48>(v10938)
  t909 = extract<47:40>(v10938)
  t910 = extract<39:32>(v10938)
  t911 = extract<31:24>(v10938)
  t912 = extract<23:16>(v10938)
  t913 = extract<15:8>(v10938)
  t914 = extract<63:56>(v11325)
  t915 = extract<55:48>(v11325)
  t916 = extract<47:40>(v11325)
  t917 = extract<39:32>(v11325)
  t918 = extract<31:24>(v11325)
  t919 = extract<23:16>(v11325)
  t920 = extract<15:8>(v11325)
  t921 = extract<63:56>(v10959)
  t922 = extract<55:48>(v10959)
  t923 = extract<47:40>(v10959)
  t924 = extract<39:32>(v10959)
  t925 = extract<31:24>(v10959)
  t926 = extract<23:16>(v10959)
  t927 = extract<15:8>(v10959)
  t928 = concat(v11087, v11088, v11089, v11090, v11091, v11092, v11093, v11094, v11076, v11077, v11078, v11079, v11080, v11081, v11082, v11083)
  t929 = concat(v11193, v11194, v11195, v11196, v11197, v11198, v11199, v11200, v11155, v11156, v11157, v11158, v11159, v11160, v11161, v11162)
  t930 = concat(v11383, v11384, v11385, v11386, v11387, v11388, v11389, v11390, v11372, v11373, v11374, v11375, v11376, v11377, v11378, v11379)
  t931 = concat(v11405, v11406, v11407, v11408, v11409, v11410, v11411, v11412, v11394, v11395, v11396, v11397, v11398, v11399, v11400, v11401)
  t932 = concat(v11506, v11507, v11508, v11509, v11510, v11511, v11512, v11513, v11487, v11488, v11489, v11490, v11491, v11492, v11493, v11494)
  t933 = concat(v11536, v11537, v11538, v11539, v11540, v11541, v11542, v11543, v11517, v11518, v11519, v11520, v11521, v11522, v11523, v11524)
  t934 = concat(v11547, v11548, v11549, v11550, v11551, v11552, v11553, v11554, v11528, v11529, v11530, v11531, v11532, v11533, v11534, v11535)
  t935 = extract<63:56>(v12675)
  t936 = extract<55:48>(v12675)
  t937 = extract<47:40>(v12675)
  t938 = extract<39:32>(v12675)
  t939 = extract<31:24>(v12675)
  t940 = extract<23:16>(v12675)
  t941 = extract<15:8>(v12675)
  t942 = extract<63:56>(v12665)
  t943 = extract<55:48>(v12665)
  t944 = extract<47:40>(v12665)
  t945 = extract<39:32>(v12665)
  t946 = extract<31:24>(v12665)
  t947 = extract<23:16>(v12665)
  t948 = extract<15:8>(v12665)
  t949 = extract<63:56>(v12673)
  t950 = extract<55:48>(v12673)
  t951 = extract<47:40>(v12673)
  t952 = extract<39:32>(v12673)
  t953 = extract<31:24>(v12673)
  t954 = extract<23:16>(v12673)
  t955 = extract<15:8>(v12673)
  t956 = extract<63:56>(v12663)
  t957 = extract<55:48>(v12663)
  t958 = extract<47:40>(v12663)
  t959 = extract<39:32>(v12663)
  t960 = extract<31:24>(v12663)
  t961 = extract<23:16>(v12663)
  t962 = extract<15:8>(v12663)
  t963 = extract<63:56>(v12667)
  t964 = extract<55:48>(v12667)
  t965 = extract<47:40>(v12667)
  t966 = extract<39:32>(v12667)
  t967 = extract<31:24>(v12667)
  t968 = extract<23:16>(v12667)
  t969 = extract<15:8>(v12667)
  t970 = extract<63:56>(v12679)
  t971 = extract<55:48>(v12679)
  t972 = extract<47:40>(v12679)
  t973 = extract<39:32>(v12679)
  t974 = extract<31:24>(v12679)
  t975 = extract<23:16>(v12679)
  t976 = extract<15:8>(v12679)
  t977 = extract<63:56>(v12837)
  t978 = extract<55:48>(v12837)
  t979 = extract<47:40>(v12837)
  t980 = extract<39:32>(v12837)
  t981 = extract<31:24>(v12837)
  t982 = extract<23:16>(v12837)
  t983 = extract<15:8>(v12837)
  t984 = extract<63:56>(v12903)
  t985 = extract<55:48>(v12903)
  t986 = extract<47:40>(v12903)
  t987 = extract<39:32>(v12903)
  t988 = extract<31:24>(v12903)
  t989 = extract<23:16>(v12903)
  t990 = extract<15:8>(v12903)
  t991 = extract<63:56>(v12942)
  t992 = extract<55:48>(v12942)
  t993 = extract<47:40>(v12942)
  t994 = extract<39:32>(v12942)
  t995 = extract<31:24>(v12942)
  t996 = extract<23:16>(v12942)
  t997 = extract<15:8>(v12942)
  t998 = extract<63:56>(v12976)
  t999 = extract<55:48>(v12976)
  t1000 = extract<47:40>(v12976)
  t1001 = extract<39:32>(v12976)
  t1002 = extract<31:24>(v12976)
  t1003 = extract<23:16>(v12976)
  t1004 = extract<15:8>(v12976)
  t1005 = concat(v12537, v12538, v12539, v12540, v12541, v12542, v12543, v12544, v12490, v12491, v12492, v12493, v12494, v12495, v12496, v12497)
  t1006 = extract<63:56>(v13086)
  t1007 = extract<55:48>(v13086)
  t1008 = extract<47:40>(v13086)
  t1009 = extract<39:32>(v13086)
  t1010 = extract<31:24>(v13086)
  t1011 = extract<23:16>(v13086)
  t1012 = extract<15:8>(v13086)
  t1013 = extract<7:0>(v13253)
  t1014 = (0x2 * extract<7:0>(v13253))
  t1015 = (0x3 * extract<7:0>(v13253))
  t1016 = (0x4 * extract<7:0>(v13253))
  t1017 = (0x5 * extract<7:0>(v13253))
  t1018 = (0x6 * extract<7:0>(v13253))
  t1019 = (0x7 * extract<7:0>(v13253))
  t1020 = (0x8 * extract<7:0>(v13253))
  t1021 = (0x9 * extract<7:0>(v13253))
  t1022 = (0xa * extract<7:0>(v13253))
  t1023 = (0xb * extract<7:0>(v13253))
  t1024 = (0xc * extract<7:0>(v13253))
  t1025 = (0xd * extract<7:0>(v13253))
  t1026 = (0xe * extract<7:0>(v13253))
  t1027 = (0xf * extract<7:0>(v13253))
  t1028 = (0x10 * extract<7:0>(v13253))
  t1029 = (0x11 * extract<7:0>(v13253))
  t1030 = (0x12 * extract<7:0>(v13253))
  t1031 = (0x13 * extract<7:0>(v13253))
  t1032 = (0x14 * extract<7:0>(v13253))
  t1033 = (0x15 * extract<7:0>(v13253))
  t1034 = (0x16 * extract<7:0>(v13253))
  t1035 = (0x17 * extract<7:0>(v13253))
  t1036 = (0x18 * extract<7:0>(v13253))
  t1037 = (0x19 * extract<7:0>(v13253))
  t1038 = (0x1a * extract<7:0>(v13253))
  t1039 = (0x1b * extract<7:0>(v13253))
  t1040 = (0x1c * extract<7:0>(v13253))
  t1041 = (0x1d * extract<7:0>(v13253))
  t1042 = (0x1e * extract<7:0>(v13253))
  t1043 = (0x1f * extract<7:0>(v13253))
  t1044 = (0x20 * extract<7:0>(v13253))
  t1045 = (0x21 * extract<7:0>(v13253))
  t1046 = (0x22 * extract<7:0>(v13253))
  t1047 = (0x23 * extract<7:0>(v13253))
  t1048 = (0x24 * extract<7:0>(v13253))
  t1049 = (0x25 * extract<7:0>(v13253))
  t1050 = (0x26 * extract<7:0>(v13253))
  t1051 = (0x27 * extract<7:0>(v13253))
  t1052 = (0x28 * extract<7:0>(v13253))
  t1053 = (0x29 * extract<7:0>(v13253))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426ee471: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421cf7fe: mov rbp, rsp
    rbp = v2770;

    // 0x1421cf808: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1421cf813: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1421cf81f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1421cf82b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1421cf852: mov r8, rdx
    r8 = v2859;

    // 0x1421cf86e: mov rsi, rdx
    rsi = v2891;

    // 0x1421cf871: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1421cf880: mov rdx, rcx
    rdx = v2897;

    // 0x1421cf883: mov r14, rcx
    r14 = v2897;

    // 0x1421cf889: mov rcx, rdx
    rcx = v2903;

    // 0x1421cf88c: mov r10, rdx
    r10 = v2903;

    // 0x1421cf8a8: imul rdx, rsi
    rdx = v2925;

    // 0x1421cf8ac: mov r9, rsi
    r9 = v2893;

    // 0x1421cf8b5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1421cf8ca: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1421cf8d9: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1421cf8e1: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1421cf8e9: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1421cf8f5: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1421cf904: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1421cf910: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1421cf91c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1421cf949: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1421cf97a: mov rcx, r10
    rcx = v2913;

    // 0x1421cf97d: mov r15, r10
    r15 = v2913;

    // 0x1421cf994: imul rdx, r9
    rdx = v3153;

    // 0x1421cf998: mov r10, r9
    r10 = v2950;

    // 0x1421cf9f3: sub rax, rcx
    rax = v3279;

    // 0x1421cf9f9: add r9, rcx
    r9 = v3295;

    // 0x1421cf9fc: imul rax, r10
    rax = v3287;

    // 0x1421cfa26: mov rdx, rcx
    rdx = v3360;

    // 0x1421cfa34: mov rax, r14
    rax = v2901;

    // 0x1421cfa55: or r8, rdx
    r8 = v3362;

    // 0x1421cfa63: add r10, rcx
    r10 = v3458;

    // 0x1421cfa6c: mov rdi, r11
    rdi = v2998;

    // 0x1421cfa92: mov rcx, rdi
    rcx = v3476;

    // 0x1421cfa9f: mov rdx, rdi
    rdx = v3476;

    // 0x1421cfafb: mov r11, rdi
    r11 = v3476;

    // 0x1421cfbb1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2831;

    // 0x1421cfbb8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2913;

    // 0x1421cfbbc: mov rcx, rsi
    rcx = v4000;

    // 0x1421cfbd9: mov r14, qword ptr [rbp - 0x90]
    r14 = v2895;

    // 0x1421cfbed: mov r15, qword ptr [rbp - 0x70]
    r15 = v3436;

    // 0x1421cfc06: mov rcx, rsi
    rcx = v4000;

    // 0x1421cfc09: mov r9, rsi
    r9 = v4000;

    // 0x1421cfc23: add rax, rdx
    rax = v4113;

    // 0x1421cfc30: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3052;

    // 0x1421cfc47: mov r11, qword ptr [rbp - 0x58]
    r11 = v3399;

    // 0x1421cfc4b: mov rcx, r11
    rcx = v4149;

    // 0x1421cfc62: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2996;

    // 0x1421cfc6c: add rax, rdx
    rax = v4177;

    // 0x1421cfc91: mov rax, r8
    rax = v4206;

    // 0x1421cfc94: mov r10, qword ptr [rbp - 0x18]
    r10 = v3026;

    // 0x1421cfc98: sub rax, r10
    rax = t1;

    // 0x1421cfc9b: mov rdx, rax
    rdx = v4212;

    // 0x1421cfc9e: sub rdx, rcx
    rdx = t2;

    // 0x1421cfcab: add rsi, rdx
    rsi = t3;

    // 0x1421cfcb2: add rcx, r10
    rcx = t4;

    // 0x1421cfcb5: add rcx, rsi
    rcx = v4244;

    // 0x1421cfcd3: mov rdx, r11
    rdx = v4149;

    // 0x1421cfced: add rcx, rsi
    rcx = v4314;

    // 0x1421cfd0b: mov rdx, rax
    rdx = v4212;

    // 0x1421cfd0e: sub rdx, rcx
    rdx = t5;

    // 0x1421cfd1b: add rsi, rdx
    rsi = t6;

    // 0x1421cfd22: add rcx, r10
    rcx = t7;

    // 0x1421cfd25: add rcx, rsi
    rcx = v4367;

    // 0x1421cfd43: mov rsi, r11
    rsi = v4149;

    // 0x1421cfd5d: add rcx, rdx
    rcx = v4437;

    // 0x1421cfd7c: sub rax, rcx
    rax = t8;

    // 0x1421cfd89: add rdx, rax
    rdx = t9;

    // 0x1421cfd8c: add rcx, r10
    rcx = t10;

    // 0x1421cfd93: add rcx, rdx
    rcx = v4484;

    // 0x1421cfdbf: mov r11, qword ptr [rbp - 0x30]
    r11 = v3238;

    // 0x1421cfdc9: mov rcx, r8
    rcx = v4206;

    // 0x1421cfdcc: mov r8, qword ptr [rbp - 0x38]
    r8 = v2933;

    // 0x1421cfdd3: mov r13, r15
    r13 = v4053;

    // 0x1421cfdfb: add rsi, r8
    rsi = v4564;

    // 0x1421cfe22: mov rcx, r11
    rcx = v4546;

    // 0x1421cfe2a: add r10, rcx
    r10 = v4527;

    // 0x1421cfe2d: mov r8, rcx
    r8 = v4667;

    // 0x1421cfe40: sub rax, r8
    rax = v4554;

    // 0x1421cfe43: mov r8, qword ptr [rbp - 0x20]
    r8 = v2950;

    // 0x1421cfe47: imul rcx, r8
    rcx = v4691;

    // 0x1421cfe54: mov r14, qword ptr [rbp - 0x78]
    r14 = v3360;

    // 0x1421cfe5c: add r10, rax
    r10 = v4729;

    // 0x1421cfe99: imul rdx, r8
    rdx = v4779;

    // 0x1421cfeaa: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3013;

    // 0x1421cfeb1: mov r8, rbx
    r8 = v4819;

    // 0x1421cfeb4: xor r8, rdx
    r8 = t11;

    // 0x1421cfeb7: imul r8, rdx
    r8 = t12;

    // 0x1421cfebb: mov rcx, r8
    rcx = v4830;

    // 0x1421cfebe: shr rcx, 0x3c
    rcx = t13;

    // 0x1421cfec2: mov rdi, r8
    rdi = v4830;

    // 0x1421cfec5: shr rdi, 0x20
    rdi = t14;

    // 0x1421cfec9: shr rdi, cl
    rdi = t15;

    // 0x1421cfed6: mov r11, rbx
    r11 = v4819;

    // 0x1421cfed9: mov r12, rbx
    r12 = v4819;

    // 0x1421cfedc: xor r11, r9
    r11 = t16;

    // 0x1421cfedf: imul r11, r9
    r11 = t17;

    // 0x1421cfee3: mov rcx, r11
    rcx = v4872;

    // 0x1421cfee6: shr rcx, 0x3c
    rcx = t18;

    // 0x1421cfeea: mov rbx, r11
    rbx = v4872;

    // 0x1421cfeed: shr rbx, 0x20
    rbx = t19;

    // 0x1421cfef1: shr rbx, cl
    rbx = t20;

    // 0x1421cfef4: xor rdi, r8
    rdi = t21;

    // 0x1421cfef7: imul rdi, rdx
    rdi = t22;

    // 0x1421cfefb: xor rbx, r11
    rbx = t23;

    // 0x1421cfefe: imul rbx, r9
    rbx = t24;

    // 0x1421cff0c: mov r9, r12
    r9 = v4863;

    // 0x1421cff0f: xor r9, r8
    r9 = t25;

    // 0x1421cff12: imul r9, r8
    r9 = t26;

    // 0x1421cff16: mov rcx, r9
    rcx = v4934;

    // 0x1421cff19: shr rcx, 0x3c
    rcx = t27;

    // 0x1421cff1d: mov rdx, r9
    rdx = v4934;

    // 0x1421cff20: shr rdx, 0x20
    rdx = t28;

    // 0x1421cff24: shr rdx, cl
    rdx = t29;

    // 0x1421cff27: xor rdx, r9
    rdx = t30;

    // 0x1421cff2a: imul rdx, r8
    rdx = t31;

    // 0x1421cff2e: xor rdx, rdi
    rdx = t32;

    // 0x1421cff3b: mov r9, r12
    r9 = v4863;

    // 0x1421cff3e: xor r9, r8
    r9 = t33;

    // 0x1421cff41: imul r9, r8
    r9 = t34;

    // 0x1421cff45: mov rcx, r9
    rcx = v4992;

    // 0x1421cff48: shr rcx, 0x3c
    rcx = t35;

    // 0x1421cff4c: mov r11, r9
    r11 = v4992;

    // 0x1421cff4f: shr r11, 0x20
    r11 = t36;

    // 0x1421cff53: shr r11, cl
    r11 = t37;

    // 0x1421cff60: xor rcx, rdx
    rcx = t38;

    // 0x1421cff63: xor r11, r9
    r11 = t39;

    // 0x1421cff66: imul r11, r8
    r11 = t40;

    // 0x1421cff6a: xor r11, rdi
    r11 = t41;

    // 0x1421cff77: xor r9, r11
    r9 = t42;

    // 0x1421cff7a: mov rax, qword ptr [rbp - 0x10]
    rax = v3039;

    // 0x1421cff85: sub rax, rdx
    rax = t43;

    // 0x1421cff9a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3207;

    // 0x1421cff9e: mov r8, rdx
    r8 = v5086;

    // 0x1421cffc4: xor rbx, rdi
    rbx = t44;

    // 0x1421cffd5: add r8, rbx
    r8 = t45;

    // 0x1421cffd8: add r8, rax
    r8 = v5135;

    // 0x1421cffdd: or r9, rcx
    r9 = t46;

    // 0x1421cffe0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2968;

    // 0x1421cffe7: mov r9, qword ptr [rbp - 0x38]
    r9 = v2933;

    // 0x1421cfff0: sete dl
    rdx = t47;

    // 0x1421cfffd: mov r11, r12
    r11 = v4863;

    // 0x1421d0000: xor r11, r9
    r11 = t48;

    // 0x1421d0003: imul r11, r9
    r11 = t49;

    // 0x1421d0007: mov rcx, r11
    rcx = v5193;

    // 0x1421d000a: shr rcx, 0x3c
    rcx = t50;

    // 0x1421d000e: mov r14, r11
    r14 = v5193;

    // 0x1421d0011: shr r14, 0x20
    r14 = t51;

    // 0x1421d0015: shr r14, cl
    r14 = t52;

    // 0x1421d0022: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4646;

    // 0x1421d002a: xor r14, r11
    r14 = t53;

    // 0x1421d002d: imul r14, r9
    r14 = t54;

    // 0x1421d0031: xor r14, rdi
    r14 = t55;

    // 0x1421d0043: sete sil
    rsi = t56;

    // 0x1421d0047: mov rbx, rsi
    rbx = v5272;

    // 0x1421d0054: mov r11, qword ptr [rbp - 0x88]
    r11 = v2983;

    // 0x1421d005b: mov r9, r11
    r9 = v5278;

    // 0x1421d005e: xor r9, rsi
    r9 = t57;

    // 0x1421d0061: imul r9, rsi
    r9 = t58;

    // 0x1421d0065: mov rcx, r9
    rcx = v5289;

    // 0x1421d0068: shr rcx, 0x3c
    rcx = t59;

    // 0x1421d006c: mov rdi, r9
    rdi = v5289;

    // 0x1421d006f: shr rdi, 0x20
    rdi = t60;

    // 0x1421d0073: shr rdi, cl
    rdi = t61;

    // 0x1421d0076: and ebx, edx
    rbx = t62;

    // 0x1421d007c: xor rdi, r9
    rdi = t63;

    // 0x1421d007f: imul rdi, rsi
    rdi = t64;

    // 0x1421d008d: mov r9, r11
    r9 = v5278;

    // 0x1421d0090: mov r14, r11
    r14 = v5278;

    // 0x1421d0093: xor r9, rdx
    r9 = t65;

    // 0x1421d0096: imul r9, rdx
    r9 = t66;

    // 0x1421d009a: mov rcx, r9
    rcx = v5361;

    // 0x1421d009d: shr rcx, 0x3c
    rcx = t67;

    // 0x1421d00a1: mov rsi, r9
    rsi = v5361;

    // 0x1421d00a4: shr rsi, 0x20
    rsi = t68;

    // 0x1421d00a8: shr rsi, cl
    rsi = t69;

    // 0x1421d00ab: xor rsi, r9
    rsi = t70;

    // 0x1421d00ae: imul rsi, rdx
    rsi = t71;

    // 0x1421d00b2: imul r8, rbx
    r8 = t72;

    // 0x1421d00bd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2831;

    // 0x1421d00cb: mov rbx, rcx
    rbx = v5416;

    // 0x1421d00ce: mov r13, qword ptr [rbp - 0x20]
    r13 = v2950;

    // 0x1421d00d9: sub rax, r8
    rax = t73;

    // 0x1421d00e6: add r8, rax
    r8 = t74;

    // 0x1421d00e9: mov r12, rax
    r12 = v5455;

    // 0x1421d00ec: imul r8, rdx
    r8 = v5465;

    // 0x1421d00f0: xor rdi, rsi
    rdi = t75;

    // 0x1421d00ff: xor rdx, rdi
    rdx = t76;

    // 0x1421d0102: setne cl
    rcx = t77;

    // 0x1421d0116: mov r9, r11
    r9 = v5278;

    // 0x1421d0119: xor r9, rdi
    r9 = t78;

    // 0x1421d011c: imul r9, rdi
    r9 = t79;

    // 0x1421d0120: mov rcx, r9
    rcx = v5526;

    // 0x1421d0123: shr rcx, 0x3c
    rcx = t80;

    // 0x1421d0127: mov r11, r9
    r11 = v5526;

    // 0x1421d012a: shr r11, 0x20
    r11 = t81;

    // 0x1421d012e: shr r11, cl
    r11 = t82;

    // 0x1421d013f: xor r11, r9
    r11 = t83;

    // 0x1421d0142: imul r11, rdi
    r11 = t84;

    // 0x1421d0146: xor r11, rsi
    r11 = t85;

    // 0x1421d0155: xor rax, r11
    rax = t86;

    // 0x1421d0158: setne cl
    rcx = t87;

    // 0x1421d016c: mov r9, r14
    r9 = v5352;

    // 0x1421d016f: xor r9, rdi
    r9 = t88;

    // 0x1421d0172: imul r9, rdi
    r9 = t89;

    // 0x1421d0176: mov rcx, r9
    rcx = v5626;

    // 0x1421d0179: shr rcx, 0x3c
    rcx = t90;

    // 0x1421d017d: mov r10, r9
    r10 = v5626;

    // 0x1421d0180: shr r10, 0x20
    r10 = t91;

    // 0x1421d0184: shr r10, cl
    r10 = t92;

    // 0x1421d0187: xor r10, r9
    r10 = t93;

    // 0x1421d018a: imul r10, rdi
    r10 = t94;

    // 0x1421d018e: xor r10, rsi
    r10 = t95;

    // 0x1421d019d: xor rcx, r10
    rcx = t96;

    // 0x1421d01a0: setne dil
    rdi = t97;

    // 0x1421d01ab: or rax, rdx
    rax = t98;

    // 0x1421d01b0: or rax, rcx
    rax = t99;

    // 0x1421d01ba: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5069;

    // 0x1421d01c1: sete dil
    rdi = t100;

    // 0x1421d01c5: mov r10, rdi
    r10 = v5729;

    // 0x1421d01d2: mov rdi, r14
    rdi = v5352;

    // 0x1421d01d5: xor rdi, rax
    rdi = t101;

    // 0x1421d01d8: imul rdi, rax
    rdi = t102;

    // 0x1421d01dc: mov rcx, rdi
    rcx = v5744;

    // 0x1421d01df: shr rcx, 0x3c
    rcx = t103;

    // 0x1421d01e3: mov r9, rdi
    r9 = v5744;

    // 0x1421d01e6: shr r9, 0x20
    r9 = t104;

    // 0x1421d01ea: shr r9, cl
    r9 = t105;

    // 0x1421d01ed: and r10d, r13d
    r10 = t106;

    // 0x1421d01f4: xor r9, rdi
    r9 = t107;

    // 0x1421d01f7: imul r9, rax
    r9 = t108;

    // 0x1421d01fb: xor r9, rsi
    r9 = t109;

    // 0x1421d020c: lea rax, [r12 + r9]
    rax = t110;

    // 0x1421d0217: sub rax, r8
    rax = t111;

    // 0x1421d0224: add rcx, rax
    rcx = t112;

    // 0x1421d0231: mov rdi, rbx
    rdi = v5433;

    // 0x1421d0244: mov rax, rcx
    rax = v5855;

    // 0x1421d0247: imul rax, r10
    rax = t113;

    // 0x1421d0252: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3360;

    // 0x1421d025b: mov r11, rdi
    r11 = v5865;

    // 0x1421d025e: lea rdi, [r8 + rax]
    rdi = t114;

    // 0x1421d0269: mov rax, r12
    rax = v5473;

    // 0x1421d026c: sub rax, rdi
    rax = t115;

    // 0x1421d0279: add r8, rax
    r8 = t116;

    // 0x1421d0287: imul rsi, r14
    rsi = t117;

    // 0x1421d028b: lea rcx, [rdx + rsi]
    rcx = v5964;

    // 0x1421d028f: add rdx, rsi
    rdx = v5964;

    // 0x1421d0292: dec rdx
    rdx = t118;

    // 0x1421d0295: mov rdi, rsi
    rdi = v5964;

    // 0x1421d0298: mov r9, rsi
    r9 = v5964;

    // 0x1421d029b: shr r9, 0x27
    r9 = t119;

    // 0x1421d02a9: and rdi, r10
    rdi = t120;

    // 0x1421d02ac: and rcx, r10
    rcx = t121;

    // 0x1421d02b8: and rdx, r10
    rdx = t122;

    // 0x1421d02be: lea edx, [rsi + r9]
    rdx = t123;

    // 0x1421d02c2: adc esi, r9d
    rsi = t124;

    // 0x1421d02e6: dec esi
    rsi = t125;

    // 0x1421d02e8: shr esi, 0x18
    rsi = t126;

    // 0x1421d02eb: and esi, 1
    rsi = t127;

    // 0x1421d02ee: lea r10, [r9 + r14]
    r10 = t128;

    // 0x1421d02f2: shr r10, 0x3f
    r10 = t129;

    // 0x1421d02f6: mov r11d, r10d
    r11 = t130;

    // 0x1421d02f9: and r11b, sil
    r11 = t131;

    // 0x1421d02fc: xor r11b, sil
    r11 = t132;

    // 0x1421d02ff: shl rdx, 0x27
    rdx = t133;

    // 0x1421d0303: or rdx, rcx
    rdx = t134;

    // 0x1421d0310: mov rsi, rdx
    rsi = v6143;

    // 0x1421d0313: xor rsi, r9
    rsi = t135;

    // 0x1421d0316: imul rsi, r9
    rsi = t136;

    // 0x1421d031a: mov rcx, rsi
    rcx = v6161;

    // 0x1421d031d: shr rcx, 0x3c
    rcx = t137;

    // 0x1421d0321: mov rdi, rsi
    rdi = v6161;

    // 0x1421d0324: shr rdi, 0x20
    rdi = t138;

    // 0x1421d0328: shr rdi, cl
    rdi = t139;

    // 0x1421d032b: xor rdi, rsi
    rdi = t140;

    // 0x1421d0338: mov r15, rdx
    r15 = v6143;

    // 0x1421d033b: xor r15, r14
    r15 = t141;

    // 0x1421d033e: imul r15, r14
    r15 = t142;

    // 0x1421d0342: mov rcx, r15
    rcx = v6208;

    // 0x1421d0345: shr rcx, 0x3c
    rcx = t143;

    // 0x1421d0349: mov rsi, r15
    rsi = v6208;

    // 0x1421d034c: shr rsi, 0x20
    rsi = t144;

    // 0x1421d0350: shr rsi, cl
    rsi = t145;

    // 0x1421d0353: imul rdi, r9
    rdi = t146;

    // 0x1421d0357: xor rsi, r15
    rsi = t147;

    // 0x1421d035a: imul rsi, r14
    rsi = t148;

    // 0x1421d035e: xor rdi, rsi
    rdi = t149;

    // 0x1421d036b: mov r14, rdx
    r14 = v6143;

    // 0x1421d036e: xor r14, r9
    r14 = t150;

    // 0x1421d0371: imul r14, r9
    r14 = t151;

    // 0x1421d0375: mov rcx, r14
    rcx = v6270;

    // 0x1421d0378: shr rcx, 0x3c
    rcx = t152;

    // 0x1421d037c: mov r15, r14
    r15 = v6270;

    // 0x1421d037f: shr r15, 0x20
    r15 = t153;

    // 0x1421d0383: shr r15, cl
    r15 = t154;

    // 0x1421d0390: xor rcx, rdi
    rcx = t155;

    // 0x1421d0393: xor r15, r14
    r15 = t156;

    // 0x1421d0396: imul r15, r9
    r15 = t157;

    // 0x1421d039a: xor r15, rsi
    r15 = t158;

    // 0x1421d03a7: xor rdi, r15
    rdi = t159;

    // 0x1421d03aa: or rdi, rcx
    rdi = t160;

    // 0x1421d03b7: xor rdx, r9
    rdx = t161;

    // 0x1421d03ba: imul rdx, r9
    rdx = t162;

    // 0x1421d03be: mov rcx, rdx
    rcx = v6351;

    // 0x1421d03c1: shr rcx, 0x3c
    rcx = t163;

    // 0x1421d03c5: mov r14, rdx
    r14 = v6351;

    // 0x1421d03c8: shr r14, 0x20
    r14 = t164;

    // 0x1421d03cc: shr r14, cl
    r14 = t165;

    // 0x1421d03cf: xor r14, rdx
    r14 = t166;

    // 0x1421d03d2: imul r14, r9
    r14 = t167;

    // 0x1421d03d6: xor r14, rsi
    r14 = t168;

    // 0x1421d03e3: xor rcx, r14
    rcx = t169;

    // 0x1421d03e6: or rcx, rdi
    rcx = t170;

    // 0x1421d03e9: setne dl
    rdx = t171;

    // 0x1421d03ec: sub rax, r8
    rax = v5929;

    // 0x1421d03f9: mov r13, qword ptr [rbp - 0x128]
    r13 = v3476;

    // 0x1421d0400: mov r9, r13
    r9 = v6426;

    // 0x1421d0403: xor r9, rsi
    r9 = v6424;

    // 0x1421d040a: mov rcx, r9
    rcx = v6437;

    // 0x1421d0411: mov rdi, r9
    rdi = v6437;

    // 0x1421d0425: add r15, rax
    r15 = t172;

    // 0x1421d0439: mov r9, r13
    r9 = v6426;

    // 0x1421d043c: xor r9, rsi
    r9 = v6487;

    // 0x1421d0443: mov rcx, r9
    rcx = v6498;

    // 0x1421d044a: mov rax, r9
    rax = v6498;

    // 0x1421d0475: mov r14, r13
    r14 = v6426;

    // 0x1421d0478: xor r14, r9
    r14 = v6554;

    // 0x1421d047f: mov rcx, r14
    rcx = v6565;

    // 0x1421d0486: mov rdi, r14
    rdi = v6565;

    // 0x1421d04a4: mov r14, r13
    r14 = v6426;

    // 0x1421d04a7: xor r14, r9
    r14 = v6612;

    // 0x1421d04ae: mov rcx, r14
    rcx = v6623;

    // 0x1421d04b5: mov r12, r14
    r12 = v6623;

    // 0x1421d04e6: not r11b
    r11 = t173;

    // 0x1421d04e9: and dl, r11b
    rdx = t174;

    // 0x1421d04ec: and r10b, dl
    r10 = t175;

    // 0x1421d04ef: xor r10b, dl
    r10 = t176;

    // 0x1421d04f2: movzx edx, r10b
    rdx = t177;

    // 0x1421d0508: mov rdi, rdx
    rdi = v6758;

    // 0x1421d0512: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3827;

    // 0x1421d051a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3633;

    // 0x1421d052e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3916;

    // 0x1421d0549: mov r14, r13
    r14 = v6426;

    // 0x1421d054c: xor r14, r10
    r14 = v6826;

    // 0x1421d0553: mov rcx, r14
    rcx = v6837;

    // 0x1421d055a: mov r9, r14
    r9 = v6837;

    // 0x1421d0561: shr r9, cl
    r9 = v6852;

    // 0x1421d056e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2831;

    // 0x1421d05a4: add rsi, r13
    rsi = v6890;

    // 0x1421d05b5: add r9, qword ptr [rbp - 0xf0]
    r9 = t178;

    // 0x1421d05bc: sub r9, qword ptr [rbp - 0xf8]
    r9 = t179;

    // 0x1421d05c3: sub r9, qword ptr [rbp - 0x100]
    r9 = t180;

    // 0x1421d05ca: sub r9, r8
    r9 = v6984;

    // 0x1421d05cd: sub r9, r15
    r9 = v6992;

    // 0x1421d05da: add rax, r9
    rax = t181;

    // 0x1421d05dd: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5090;

    // 0x1421d05e4: add rdx, qword ptr [rbp - 0xb8]
    rdx = v2792;

    // 0x1421d05eb: add rdx, qword ptr [rbp - 0x118]
    rdx = t182;

    // 0x1421d05f2: add rdx, qword ptr [rbp - 0x108]
    rdx = t183;

    // 0x1421d05f9: add rdx, r8
    rdx = v7036;

    // 0x1421d05fc: add rdx, r15
    rdx = v7044;

    // 0x1421d0609: add r8, rdx
    r8 = t184;

    // 0x1421d0614: mov r12, rdx
    r12 = v7072;

    // 0x1421d061b: add r8, rax
    r8 = v7062;

    // 0x1421d0639: mov r14, qword ptr [rbp - 0x90]
    r14 = v2895;

    // 0x1421d0646: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2805;

    // 0x1421d064d: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3865;

    // 0x1421d0654: sub rdx, rdi
    rdx = v7144;

    // 0x1421d0657: mov rax, qword ptr [rbp - 0x58]
    rax = v5319;

    // 0x1421d065b: or rax, qword ptr [rbp - 0x68]
    rax = v7156;

    // 0x1421d065f: imul rax, rdx
    rax = t185;

    // 0x1421d0663: mov rcx, r10
    rcx = v7136;

    // 0x1421d0666: sub rcx, rdi
    rcx = v7169;

    // 0x1421d0669: lea r8, [rax + rdi]
    r8 = v7165;

    // 0x1421d066d: sub rcx, rax
    rcx = t186;

    // 0x1421d0670: sub rdx, rax
    rdx = t187;

    // 0x1421d0673: mov r15, qword ptr [rbp - 0x30]
    r15 = v5437;

    // 0x1421d0677: imul rcx, r15
    rcx = v7181;

    // 0x1421d067b: add r8, rcx
    r8 = t188;

    // 0x1421d067e: sub rdx, rcx
    rdx = t189;

    // 0x1421d0681: mov r9, rdx
    r9 = v7211;

    // 0x1421d0684: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2933;

    // 0x1421d068b: imul r10, r15
    r10 = v7223;

    // 0x1421d06b0: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5774;

    // 0x1421d06b4: imul rcx, rbx
    rcx = t190;

    // 0x1421d06b8: add rcx, r10
    rcx = t191;

    // 0x1421d06c9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3000;

    // 0x1421d06cd: mov r10, qword ptr [rbp - 0x18]
    r10 = v4646;

    // 0x1421d06d1: sub r10, rdi
    r10 = t192;

    // 0x1421d06d4: imul r10, r15
    r10 = v7291;

    // 0x1421d06d8: mov rdx, r15
    rdx = v7197;

    // 0x1421d06db: sub rax, rdi
    rax = t193;

    // 0x1421d06de: sub rax, r10
    rax = t194;

    // 0x1421d06eb: add r15, rax
    r15 = t195;

    // 0x1421d06ee: mov rax, rbx
    rax = v7267;

    // 0x1421d06f1: imul r15, rbx
    r15 = t196;

    // 0x1421d06f5: add r15, r10
    r15 = t197;

    // 0x1421d06f8: mov r10, qword ptr [rbp - 0x20]
    r10 = v6722;

    // 0x1421d06fc: or r10, r12
    r10 = v7083;

    // 0x1421d0703: mov r14, qword ptr [rbp - 0x10]
    r14 = v5947;

    // 0x1421d0707: or r10, r14
    r10 = v7365;

    // 0x1421d0714: imul r13, rdi
    r13 = t198;

    // 0x1421d0722: imul r12, rdi
    r12 = t199;

    // 0x1421d0726: mov rbx, rdi
    rbx = v7287;

    // 0x1421d0729: add rsi, rcx
    rsi = t200;

    // 0x1421d0730: neg rcx
    rcx = t201;

    // 0x1421d0737: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6904;

    // 0x1421d073e: imul rdi, rdx
    rdi = v7419;

    // 0x1421d0742: mov rsi, rdx
    rsi = v7303;

    // 0x1421d0748: imul r11, rax
    r11 = t202;

    // 0x1421d074c: mov rdx, rax
    rdx = v7331;

    // 0x1421d074f: mov rax, qword ptr [rbp - 0x28]
    rax = v6931;

    // 0x1421d0756: sub rax, r11
    rax = t203;

    // 0x1421d0761: mov rax, rbx
    rax = v7386;

    // 0x1421d0764: add rbx, r15
    rbx = t204;

    // 0x1421d076b: neg r15
    r15 = t205;

    // 0x1421d0772: or r10, rdx
    r10 = v7439;

    // 0x1421d0775: mov rbx, rdx
    rbx = v7439;

    // 0x1421d0778: imul r10, r9
    r10 = t206;

    // 0x1421d077c: add r10, r8
    r10 = t207;

    // 0x1421d077f: mov r9, qword ptr [rbp - 0x160]
    r9 = v2673;

    // 0x1421d0786: mov r8, qword ptr [rbp - 0x48]
    r8 = v7096;

    // 0x1421d0791: mov r10, qword ptr [rbp - 0x170]
    r10 = v3106;

    // 0x1421d0798: mov r8, qword ptr [rbp - 0x158]
    r8 = v4034;

    // 0x1421d079f: sub r8, r10
    r8 = v7556;

    // 0x1421d07a2: imul r8, rsi
    r8 = v7558;

    // 0x1421d07a6: add r8, r10
    r8 = v7566;

    // 0x1421d07a9: mov r10, qword ptr [rbp - 0x180]
    r10 = v2818;

    // 0x1421d07b0: sub r10, r8
    r10 = t208;

    // 0x1421d07b3: imul r10, rdx
    r10 = t209;

    // 0x1421d07b7: sub r13, r8
    r13 = t210;

    // 0x1421d07ba: sub r12, r8
    r12 = t211;

    // 0x1421d07bd: sub rax, r8
    rax = t212;

    // 0x1421d07c0: add r8, r10
    r8 = t213;

    // 0x1421d07c3: sub r13, r10
    r13 = t214;

    // 0x1421d07c6: sub r12, r10
    r12 = t215;

    // 0x1421d07c9: sub rax, r10
    rax = t216;

    // 0x1421d07cc: mov rdx, r14
    rdx = v7365;

    // 0x1421d07d3: add r8, r13
    r8 = v7616;

    // 0x1421d07d6: sub r12, r13
    r12 = v7632;

    // 0x1421d07d9: sub rax, r13
    rax = v7640;

    // 0x1421d07dc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6722;

    // 0x1421d07e4: add r8, r12
    r8 = v7654;

    // 0x1421d07e7: sub rax, r12
    rax = v7670;

    // 0x1421d07ea: mov r14, qword ptr [rbp - 0x40]
    r14 = v7072;

    // 0x1421d07f2: add rax, r8
    rax = v7684;

    // 0x1421d07f9: add rcx, qword ptr [rbp - 0x38]
    rcx = v7388;

    // 0x1421d0801: mov rax, rdx
    rax = v7648;

    // 0x1421d0804: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2968;

    // 0x1421d081d: add rcx, rdx
    rcx = v7746;

    // 0x1421d082a: imul r8, rdx
    r8 = t217;

    // 0x1421d083c: add r8, r10
    r8 = v7768;

    // 0x1421d0843: add rcx, r8
    rcx = v7758;

    // 0x1421d0846: sub r10, r8
    r10 = v7774;

    // 0x1421d084d: add r10, rcx
    r10 = v7790;

    // 0x1421d0862: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2983;

    // 0x1421d0869: imul rcx, rdx
    rcx = t218;

    // 0x1421d086d: or rbx, qword ptr [rbp - 0x30]
    rbx = t219;

    // 0x1421d0871: imul rbx, rdx
    rbx = t220;

    // 0x1421d087f: mov r12, rbx
    r12 = v7846;

    // 0x1421d0882: imul r12, r10
    r12 = t221;

    // 0x1421d0886: add r12, rcx
    r12 = t222;

    // 0x1421d0889: imul rbx, rax
    rbx = t223;

    // 0x1421d0897: imul rax, rdx
    rax = t224;

    // 0x1421d08a5: add rcx, rax
    rcx = t225;

    // 0x1421d08b2: imul rax, rdx
    rax = t226;

    // 0x1421d08c0: add r13, rax
    r13 = t227;

    // 0x1421d08c3: imul rdx, r10
    rdx = t228;

    // 0x1421d08c7: add rdx, qword ptr [rbp - 0x110]
    rdx = t229;

    // 0x1421d08ce: add rcx, rbx
    rcx = t230;

    // 0x1421d08d1: mov r10, qword ptr [rbp - 0x10]
    r10 = v5947;

    // 0x1421d08d9: add rdx, rbx
    rdx = t231;

    // 0x1421d08dc: sub rbx, rcx
    rbx = v7866;

    // 0x1421d08df: add r13, rbx
    r13 = t232;

    // 0x1421d08e2: add r12, rcx
    r12 = v7858;

    // 0x1421d08e5: sub rdx, rcx
    rdx = v7928;

    // 0x1421d08ec: add r12, r13
    r12 = v7952;

    // 0x1421d08ef: sub rdx, r13
    rdx = v7960;

    // 0x1421d08f6: add rdx, r12
    rdx = v7972;

    // 0x1421d0907: add rdi, r11
    rdi = t233;

    // 0x1421d0914: add rax, rdi
    rax = t234;

    // 0x1421d0917: add rax, qword ptr [rbp - 0x28]
    rax = v8029;

    // 0x1421d0922: add r15, qword ptr [rbp - 0x80]
    r15 = v7476;

    // 0x1421d092d: mov r12, qword ptr [rbp - 0x130]
    r12 = v5689;

    // 0x1421d0934: mov rax, r12
    rax = v8075;

    // 0x1421d0937: mov rbx, qword ptr [rbp - 0x138]
    rbx = v5602;

    // 0x1421d093e: or rax, rbx
    rax = t235;

    // 0x1421d0941: mov r11, qword ptr [rbp - 0x140]
    r11 = v5502;

    // 0x1421d0948: mov rdx, r11
    rdx = v8088;

    // 0x1421d094b: or rdx, rax
    rdx = t236;

    // 0x1421d094e: mov rcx, r10
    rcx = v7922;

    // 0x1421d0951: mov r8, qword ptr [rbp - 0x178]
    r8 = v2859;

    // 0x1421d0958: or rcx, r8
    rcx = v8101;

    // 0x1421d095b: or rdx, rcx
    rdx = v8092;

    // 0x1421d095e: mov r14, qword ptr [rbp - 0x18]
    r14 = v7347;

    // 0x1421d0962: or rdx, r14
    rdx = v8110;

    // 0x1421d096f: imul rax, rdx
    rax = t237;

    // 0x1421d097d: add rdx, rax
    rdx = t238;

    // 0x1421d0980: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t239;

    // 0x1421d0992: mov r15, qword ptr [rbp - 0x188]
    r15 = v3078;

    // 0x1421d09a1: mov r10, qword ptr [rbp - 0x190]
    r10 = v3065;

    // 0x1421d09b2: mov rax, qword ptr [rbp - 0xe8]
    rax = v6758;

    // 0x1421d09bf: mov r13, rax
    r13 = v8192;

    // 0x1421d09c2: or r11b, bl
    r11 = t240;

    // 0x1421d09ca: mov rdx, r8
    rdx = v8101;

    // 0x1421d09cf: mov r8, r12
    r8 = v8075;

    // 0x1421d09d2: or r8b, dl
    r8 = t97;

    // 0x1421d09d5: or r8b, r11b
    r8 = t241;

    // 0x1421d09d8: and r8b, al
    r8 = t242;

    // 0x1421d09db: movzx eax, r8b
    rax = t243;

    // 0x1421d09df: or rax, r13
    rax = v8246;

    // 0x1421d09e2: mov r8, qword ptr [rbp - 0x20]
    r8 = v6722;

    // 0x1421d09e6: or rax, r8
    rax = v8248;

    // 0x1421d09e9: imul r10, rax
    r10 = t244;

    // 0x1421d09ed: mul r15
    rax = t245;
    rdx = t246;

    // 0x1421d09f0: or rdx, r10
    rdx = t247;

    // 0x1421d09f3: add rax, rsi
    rax = t248;

    // 0x1421d09f6: adc rdx, rdi
    rdx = t249;

    // 0x1421d0a07: mov r12, r9
    r12 = v7528;

    // 0x1421d0a10: or rax, rcx
    rax = v8103;

    // 0x1421d0a13: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5774;

    // 0x1421d0a17: or rax, rdi
    rax = v8336;

    // 0x1421d0a1a: or rax, r14
    rax = v8338;

    // 0x1421d0a1d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3013;

    // 0x1421d0a24: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3091;

    // 0x1421d0a2b: sub rdx, rcx
    rdx = t250;

    // 0x1421d0a2e: imul rax, rdx
    rax = t251;

    // 0x1421d0a32: add rax, rcx
    rax = t252;

    // 0x1421d0a46: add rax, qword ptr [rbp - 0x70]
    rax = t253;

    // 0x1421d0a4a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5319;

    // 0x1421d0a4e: imul rax, rsi
    rax = t254;

    // 0x1421d0a52: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5803;

    // 0x1421d0a59: sub rdx, rax
    rdx = t255;

    // 0x1421d0a66: add rcx, rdx
    rcx = t256;

    // 0x1421d0a69: imul rcx, rdi
    rcx = t257;

    // 0x1421d0a6d: add rcx, rax
    rcx = t258;

    // 0x1421d0a7a: sub rax, rcx
    rax = t259;

    // 0x1421d0a7d: mov r9, qword ptr [rbp - 0x10]
    r9 = v5947;

    // 0x1421d0a85: add rax, rcx
    rax = v8427;

    // 0x1421d0a92: sub rcx, rax
    rcx = t260;

    // 0x1421d0a95: add rax, qword ptr [rbp - 0xb8]
    rax = t261;

    // 0x1421d0aa6: add rdx, rax
    rdx = t262;

    // 0x1421d0aa9: mov r10, r8
    r10 = v8255;

    // 0x1421d0ab0: add rdx, rcx
    rdx = v8479;

    // 0x1421d0ac5: mov rax, qword ptr [rbp - 0x68]
    rax = v3207;

    // 0x1421d0aed: lea rcx, [r8 + rax]
    rcx = v8536;

    // 0x1421d0af1: imul rcx, rsi
    rcx = t263;

    // 0x1421d0af5: sub r8, rcx
    r8 = t264;

    // 0x1421d0b02: add rdx, r8
    rdx = t265;

    // 0x1421d0b05: imul rdx, qword ptr [rbp - 0x30]
    rdx = v8554;

    // 0x1421d0b0a: sub r8, rdx
    r8 = t266;

    // 0x1421d0b0d: lea rsi, [r8 + rax]
    rsi = t267;

    // 0x1421d0b11: imul rsi, rdi
    rsi = t268;

    // 0x1421d0b15: sub r8, rsi
    r8 = t269;

    // 0x1421d0b22: add rdi, r8
    rdi = t270;

    // 0x1421d0b29: sub r8, rdi
    r8 = v8580;

    // 0x1421d0b2c: add rax, r8
    rax = t271;

    // 0x1421d0b33: sub r8, rax
    r8 = v8602;

    // 0x1421d0b36: mov r10, r8
    r10 = v8622;

    // 0x1421d0b43: add r8, r10
    r8 = t272;

    // 0x1421d0b4b: mov r10, r11
    r10 = v8516;

    // 0x1421d0b4e: add r10, qword ptr [rbp - 0xa0]
    r10 = v2996;

    // 0x1421d0b55: add r10, rcx
    r10 = t273;

    // 0x1421d0b58: add r10, rdx
    r10 = t274;

    // 0x1421d0b5b: add r10, rsi
    r10 = t275;

    // 0x1421d0b5e: add r10, rdi
    r10 = v8672;

    // 0x1421d0b61: add r10, rax
    r10 = v8680;

    // 0x1421d0b64: add r10, r8
    r10 = v8688;

    // 0x1421d0b67: add r10, qword ptr [rbp - 0x48]
    r10 = t276;

    // 0x1421d0b75: add rax, r10
    rax = t277;

    // 0x1421d0b7f: pop rbp
    rbp = v2057;

    // 0x14046f41b: mov rsp, r12
    rsp = v8318;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7520;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7706;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7725;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7810;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7992;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8037;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8056;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8142;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t278;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8368;

    // 0x14038d2f8: pop rax
    rax = v8780;

    // 0x14038d313: pop rax
    rax = v9049;

    // 0x14038d3d5: pop rbx
    rbx = v8798;

    // 0x14038d3d6: pop rax
    rax = v9096;

    // 0x14021fee5: mov rax, qword ptr [r12 + 0xb8]
    rax = v9158;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9474;

    // 0x14038efcd: mov rsp, r12
    rsp = v9441;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t279;
    zmm0 = t280;
    zmm0 = t281;
    zmm0 = t282;
    zmm0 = t283;
    zmm0 = t284;
    zmm0 = t285;
    zmm0 = t286;
    zmm0 = t287;
    zmm0 = t288;

    // 0x14038f004: mov r12, rsp
    r12 = v9514;

    // 0x140ed4edd: mov rcx, qword ptr [r12]
    rcx = v8748;

    // 0x140ed4ee1: mov rdx, qword ptr [r12 + 0x48]
    rdx = v8760;

    // 0x140ed4ee6: mov rsi, qword ptr [r12 + 0x80]
    rsi = v8768;

    // 0x140ed4efe: mov r8, qword ptr [r12 + 0x118]
    r8 = v8790;

    // 0x140ed4f06: mov r9, qword ptr [r12 + 0x148]
    r9 = v9171;

    // 0x140ed4f0e: mov r10, qword ptr [r12 + 0x150]
    r10 = v8800;

    // 0x14042d442: mov rbp, qword ptr [r12 + 0x190]
    rbp = v10646;

    // 0x140080a06: mov rbp, rsp
    rbp = v10685;

    // 0x140080a0a: mov r8, qword ptr [r12 + 0xa0]
    r8 = v10616;

    // 0x140080a1a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v8805;

    // 0x140080a22: mov rdx, qword ptr [r12 + 0x190]
    rdx = v10670;

    // 0x140080a3f: xor rsi, rcx
    rsi = t289;

    // 0x140080a59: cmove r11, r8
    r11 = v10719;

    // 0x140080a5d: cmovne r10, qword ptr [r12]
    r10 = v10748;

    // 0x140080a62: mov r8, qword ptr [r12 + 0x28]
    r8 = v8754;

    // 0x140080a67: mov rbx, qword ptr [r12 + 0x80]
    rbx = v8768;

    // 0x140080a6f: cmove rbx, r8
    rbx = v10768;

    // 0x140080a73: cmovne rdx, qword ptr [r12 + 0xe8]
    rdx = v10717;

    // 0x140080a7c: mov r14, qword ptr [r12 + 0x148]
    r14 = v9171;

    // 0x140080a84: cmove r14, rcx
    r14 = v10715;

    // 0x140080a91: cmovne r9, r8
    r9 = v10791;

    // 0x140080ac2: cmovne rsi, rcx
    rsi = v10731;

    // 0x140080ace: cmovne rax, rdi
    rax = v10740;

    // 0x140080ad6: pop rbp
    rbp = v10668;

    // 0x1403fe230: mov rsp, r12
    rsp = v10489;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10766;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10793;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v8758;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8760;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10772;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8778;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10774;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8782;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8784;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v10579;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10778;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t290;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10861;

    // 0x14038d2f8: pop rax
    rax = v10934;

    // 0x14038d313: pop rax
    rax = v11203;

    // 0x14038d3d5: pop rbx
    rbx = v10952;

    // 0x14038d3d6: pop rax
    rax = v11250;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v11312;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11628;

    // 0x14038efcd: mov rsp, r12
    rsp = v11595;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t291;
    zmm0 = t292;
    zmm0 = t293;
    zmm0 = t294;
    zmm0 = t295;
    zmm0 = t296;
    zmm0 = t297;

    // 0x14038f004: mov r12, rsp
    r12 = v11668;

    // 0x141d0f858: mov r8, qword ptr [r12 + 0x40]
    r8 = v10912;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v10914;

    // 0x141d0f862: mov r10, qword ptr [r12 + 0x80]
    r10 = v10922;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v10936;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v10938;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v11325;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v10959;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t298;

    // 0x141d0f943: xor rsi, rdx
    rsi = t299;

    // 0x141d0f964: xor rcx, rdx
    rcx = t300;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v12866;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v12942;

    // 0x14045d391: mov rsp, r12
    rsp = v12640;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v12976;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v12822;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v12837;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10932;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v12903;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v12921;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v12942;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t301;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v12974;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v13093;

    // 0x1401b0888: mov rdi, rcx
    rdi = v13036;

    // 0x1401b0895: mov rdx, rcx
    rdx = v13036;

    // 0x1401b0898: imul rdx, rax
    rdx = t302;

    // 0x1401b089c: mov rbx, rdx
    rbx = v13167;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t303;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v13167;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t304;

    // 0x1401b08aa: shr rbx, cl
    rbx = t305;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t306;

    // 0x1401b08b0: imul rbx, rax
    rbx = t307;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t308;

    // 0x1401b08c1: imul rax, rbx
    rax = t309;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t310;

    // 0x1401b08d2: xor rcx, rax
    rcx = t311;

    // 0x1401b08df: imul rax, rbx
    rax = t312;

    // 0x1401b08ed: xor r8, rax
    r8 = t313;

    // 0x1401b08fa: imul rax, rbx
    rax = t314;

    // 0x1401b0905: sub r9, rax
    r9 = t315;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedf8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t323;
    *(uint8_t*)0x7fff001fee76 = t324;
    *(uint8_t*)0x7fff001fee75 = t325;
    *(uint8_t*)0x7fff001fee74 = t326;
    *(uint8_t*)0x7fff001fee73 = t327;
    *(uint8_t*)0x7fff001fee72 = t328;
    *(uint8_t*)0x7fff001fee71 = t329;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t330;
    *(uint8_t*)0x7fff001fee96 = t331;
    *(uint8_t*)0x7fff001fee95 = t332;
    *(uint8_t*)0x7fff001fee94 = t333;
    *(uint8_t*)0x7fff001fee93 = t334;
    *(uint8_t*)0x7fff001fee92 = t335;
    *(uint8_t*)0x7fff001fee91 = t336;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t337;
    *(uint8_t*)0x7fff001feece = t338;
    *(uint8_t*)0x7fff001feecd = t339;
    *(uint8_t*)0x7fff001feecc = t340;
    *(uint8_t*)0x7fff001feecb = t341;
    *(uint8_t*)0x7fff001feeca = t342;
    *(uint8_t*)0x7fff001feec9 = t343;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t358;
    *(uint8_t*)0x7fff001fef3e = t359;
    *(uint8_t*)0x7fff001fef3d = t360;
    *(uint8_t*)0x7fff001fef3c = t361;
    *(uint8_t*)0x7fff001fef3b = t362;
    *(uint8_t*)0x7fff001fef3a = t363;
    *(uint8_t*)0x7fff001fef39 = t364;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t365;
    *(uint8_t*)0x7fff001fef46 = t366;
    *(uint8_t*)0x7fff001fef45 = t367;
    *(uint8_t*)0x7fff001fef44 = t368;
    *(uint8_t*)0x7fff001fef43 = t369;
    *(uint8_t*)0x7fff001fef42 = t370;
    *(uint8_t*)0x7fff001fef41 = t371;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t379;
    *(uint8_t*)0x7fff001fef96 = t380;
    *(uint8_t*)0x7fff001fef95 = t381;
    *(uint8_t*)0x7fff001fef94 = t382;
    *(uint8_t*)0x7fff001fef93 = t383;
    *(uint8_t*)0x7fff001fef92 = t384;
    *(uint8_t*)0x7fff001fef91 = t385;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t386;
    *(uint8_t*)0x7fff001fef9e = t387;
    *(uint8_t*)0x7fff001fef9d = t388;
    *(uint8_t*)0x7fff001fef9c = t389;
    *(uint8_t*)0x7fff001fef9b = t390;
    *(uint8_t*)0x7fff001fef9a = t391;
    *(uint8_t*)0x7fff001fef99 = t392;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403a1c0d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426ee482: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426ee493: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421cf7fd: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421cf80c: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1421cf818: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t400;
    *(uint8_t*)0x7fff001fecce = t401;
    *(uint8_t*)0x7fff001feccd = t402;
    *(uint8_t*)0x7fff001feccc = t403;
    *(uint8_t*)0x7fff001feccb = t404;
    *(uint8_t*)0x7fff001fecca = t405;
    *(uint8_t*)0x7fff001fecc9 = t406;
    *(uint64_t*)0x7fff001fecc8 = v2805;

    // 0x1421cf824: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t407;
    *(uint8_t*)0x7fff001fecb6 = t408;
    *(uint8_t*)0x7fff001fecb5 = t409;
    *(uint8_t*)0x7fff001fecb4 = t410;
    *(uint8_t*)0x7fff001fecb3 = t411;
    *(uint8_t*)0x7fff001fecb2 = t412;
    *(uint8_t*)0x7fff001fecb1 = t413;
    *(uint64_t*)0x7fff001fecb0 = v2818;

    // 0x1421cf84c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdf81b64c146bd;

    // 0x1421cf855: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v2859;

    // 0x1421cf868: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdf81b64c146be;

    // 0x1421cf8a4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2933;

    // 0x1421cf8ba: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t414;
    *(uint8_t*)0x7fff001fed8e = t415;
    *(uint8_t*)0x7fff001fed8d = t416;
    *(uint8_t*)0x7fff001fed8c = t417;
    *(uint8_t*)0x7fff001fed8b = t418;
    *(uint8_t*)0x7fff001fed8a = t419;
    *(uint8_t*)0x7fff001fed89 = t420;
    *(uint64_t*)0x7fff001fed88 = v2968;

    // 0x1421cf8d2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t421;
    *(uint8_t*)0x7fff001fedae = t422;
    *(uint8_t*)0x7fff001fedad = t423;
    *(uint8_t*)0x7fff001fedac = t424;
    *(uint8_t*)0x7fff001fedab = t425;
    *(uint8_t*)0x7fff001fedaa = t426;
    *(uint8_t*)0x7fff001feda9 = t427;
    *(uint64_t*)0x7fff001feda8 = v2983;

    // 0x1421cf8f1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t428;
    *(uint8_t*)0x7fff001fedb6 = t429;
    *(uint8_t*)0x7fff001fedb5 = t430;
    *(uint8_t*)0x7fff001fedb4 = t431;
    *(uint8_t*)0x7fff001fedb3 = t432;
    *(uint8_t*)0x7fff001fedb2 = t433;
    *(uint8_t*)0x7fff001fedb1 = t434;
    *(uint64_t*)0x7fff001fedb0 = v3000;

    // 0x1421cf8fd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t435;
    *(uint8_t*)0x7fff001fed9e = t436;
    *(uint8_t*)0x7fff001fed9d = t437;
    *(uint8_t*)0x7fff001fed9c = t438;
    *(uint8_t*)0x7fff001fed9b = t439;
    *(uint8_t*)0x7fff001fed9a = t440;
    *(uint8_t*)0x7fff001fed99 = t441;
    *(uint64_t*)0x7fff001fed98 = v3013;

    // 0x1421cf90c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t442;
    *(uint8_t*)0x7fff001fee1e = t443;
    *(uint8_t*)0x7fff001fee1d = t444;
    *(uint8_t*)0x7fff001fee1c = t445;
    *(uint8_t*)0x7fff001fee1b = t446;
    *(uint8_t*)0x7fff001fee1a = t447;
    *(uint8_t*)0x7fff001fee19 = t448;
    *(uint64_t*)0x7fff001fee18 = v3026;

    // 0x1421cf918: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t449;
    *(uint8_t*)0x7fff001fee26 = t450;
    *(uint8_t*)0x7fff001fee25 = t451;
    *(uint8_t*)0x7fff001fee24 = t452;
    *(uint8_t*)0x7fff001fee23 = t453;
    *(uint8_t*)0x7fff001fee22 = t454;
    *(uint8_t*)0x7fff001fee21 = t455;
    *(uint64_t*)0x7fff001fee20 = v3039;

    // 0x1421cf924: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t456;
    *(uint8_t*)0x7fff001fed86 = t457;
    *(uint8_t*)0x7fff001fed85 = t458;
    *(uint8_t*)0x7fff001fed84 = t459;
    *(uint8_t*)0x7fff001fed83 = t460;
    *(uint8_t*)0x7fff001fed82 = t461;
    *(uint8_t*)0x7fff001fed81 = t462;
    *(uint64_t*)0x7fff001fed80 = v3052;

    // 0x1421cf933: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v3065;

    // 0x1421cf942: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3078;

    // 0x1421cf951: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t463;
    *(uint8_t*)0x7fff001fec9e = t464;
    *(uint8_t*)0x7fff001fec9d = t465;
    *(uint8_t*)0x7fff001fec9c = t466;
    *(uint8_t*)0x7fff001fec9b = t467;
    *(uint8_t*)0x7fff001fec9a = t468;
    *(uint8_t*)0x7fff001fec99 = t469;
    *(uint64_t*)0x7fff001fec98 = v3091;

    // 0x1421cf966: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3106;

    // 0x1421cf980: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2913;

    // 0x1421cf99b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2950;

    // 0x1421cf9c3: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3207;

    // 0x1421cf9ce: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2895;

    // 0x1421cf9d8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3238;

    // 0x1421cfa0d: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1421cfa20: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfafabee811778df4;

    // 0x1421cfa29: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3360;

    // 0x1421cfa2d: mov qword ptr [rbp - 0x160], r12
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x1421cfa37: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2996;

    // 0x1421cfa41: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3399;

    // 0x1421cfa58: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3436;

    // 0x1421cfab3: cmp r13d, esi
    *(bytes<0>*)<sym> = 0xb288830;

    // 0x1421cfac1: cmp r14d, 0x12f618d0
    *(bytes<0>*)<sym> = 0xb288830;

    // 0x1421cfad2: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3633;

    // 0x1421cfad8: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421cfaf4: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v3476;

    // 0x1421cfb21: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x158ff0bd;

    // 0x1421cfb28: cmp eax, 0xa700f43
    *(bytes<0>*)<sym> = 0xf58ff0bd;

    // 0x1421cfb33: cmp r13d, 0x1447f9e5
    *(bytes<0>*)<sym> = 0xf58ff0bd;

    // 0x1421cfb43: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3827;

    // 0x1421cfb4a: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421cfb5e: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v3865;

    // 0x1421cfb69: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421cfb79: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3916;

    // 0x1421cfba3: mov qword ptr [rax + r10], r14
    *(uint8_t*)0x14032915f = 0x91;
    *(uint8_t*)0x14032915e = 0x3a;
    *(uint8_t*)0x14032915d = 0xfd;
    *(uint8_t*)0x14032915c = 0x54;
    *(uint8_t*)0x14032915b = 0x5e;
    *(uint8_t*)0x14032915a = 0x1e;
    *(uint8_t*)0x140329159 = 0xa1;
    *(uint64_t*)0x140329158 = v3969;

    // 0x1421cfbe6: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v4034;

    // 0x1421cfbf5: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint8_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint128_t*)0x7fff001ff140 = 0x0;

    // 0x1421cfc37: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001ff153 = t470;
    *(uint8_t*)0x7fff001ff152 = t471;
    *(uint8_t*)0x7fff001ff151 = t472;
    *(uint8_t*)0x7fff001ff150 = t473;
    *(uint32_t*)0x7fff001ff150 = t474;

    // 0x1421cfcc2: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0xffffffffffffffa7 = 0x0;
    *(uint8_t*)0xffffffffffffffa6 = 0x0;
    *(uint8_t*)0xffffffffffffffa5 = 0xff;
    *(uint8_t*)0xffffffffffffffa4 = 0xff;
    *(uint8_t*)0xffffffffffffffa3 = 0xff;
    *(uint8_t*)0xffffffffffffffa2 = 0xff;
    *(uint8_t*)0xffffffffffffffa1 = 0xff;
    *(uint8_t*)0xffffffffffffffa0 = 0xff;
    *(uint8_t*)0xffffffffffffff9f = 0x0;
    *(uint8_t*)0xffffffffffffff9e = 0xff;
    *(uint8_t*)0xffffffffffffff9d = 0xff;
    *(uint8_t*)0xffffffffffffff9c = 0xff;
    *(uint8_t*)0xffffffffffffff9b = 0xff;
    *(uint8_t*)0xffffffffffffff9a = 0x15;
    *(uint8_t*)0xffffffffffffff99 = 0x8d;
    *(uint128_t*)0xffffffffffffff98 = 0xffffffffffff00ffffffff158d48;

    // 0x1421cfd32: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0xffffffffffffff97 = 0xcb;
    *(uint8_t*)0xffffffffffffff96 = 0x8b;
    *(uint8_t*)0xffffffffffffff95 = 0x48;
    *(uint8_t*)0xffffffffffffff94 = 0x0;
    *(uint8_t*)0xffffffffffffff93 = 0x24;
    *(uint8_t*)0xffffffffffffff92 = 0x44;
    *(uint8_t*)0xffffffffffffff91 = 0x8d;
    *(uint8_t*)0xffffffffffffff90 = 0x4c;
    *(uint8_t*)0xffffffffffffff8f = 0x80;
    *(uint8_t*)0xffffffffffffff8e = 0x0;
    *(uint8_t*)0xffffffffffffff8d = 0x0;
    *(uint8_t*)0xffffffffffffff8c = 0x0;
    *(uint8_t*)0xffffffffffffff8b = 0x0;
    *(uint8_t*)0xffffffffffffff8a = 0x0;
    *(uint8_t*)0xffffffffffffff89 = 0x0;
    *(uint128_t*)0xffffffffffffff88 = 0xcb8b480024448d4c800000000000000b;

    // 0x1421cfda0: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0xffffffffffffff87 = 0x0;
    *(uint8_t*)0xffffffffffffff86 = 0x0;
    *(uint8_t*)0xffffffffffffff85 = 0x0;
    *(uint8_t*)0xffffffffffffff84 = 0x0;
    *(uint8_t*)0xffffffffffffff83 = 0x45;
    *(uint8_t*)0xffffffffffffff82 = 0x47;
    *(uint8_t*)0xffffffffffffff81 = 0x41;
    *(uint8_t*)0xffffffffffffff80 = 0x50;
    *(uint8_t*)0xffffffffffffff7f = 0x0;
    *(uint8_t*)0xffffffffffffff7e = 0x0;
    *(uint8_t*)0xffffffffffffff7d = 0x0;
    *(uint8_t*)0xffffffffffffff7c = 0x0;
    *(uint8_t*)0xffffffffffffff7b = 0x0;
    *(uint8_t*)0xffffffffffffff7a = 0x0;
    *(uint8_t*)0xffffffffffffff79 = 0x0;
    *(uint128_t*)0xffffffffffffff78 = 0x454741500000000000000001;

    // 0x1421cfe1e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4646;

    // 0x1421cff8c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5069;

    // 0x1421cffa5: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v5090;

    // 0x1421cffc7: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t475;
    *(uint8_t*)0x7fff001fedc6 = t476;
    *(uint8_t*)0x7fff001fedc5 = t477;
    *(uint8_t*)0x7fff001fedc4 = t478;
    *(uint8_t*)0x7fff001fedc3 = t479;
    *(uint8_t*)0x7fff001fedc2 = t480;
    *(uint8_t*)0x7fff001fedc1 = t481;
    *(uint64_t*)0x7fff001fedc0 = v5115;

    // 0x1421cffeb: mov qword ptr [r13 + r9], rcx
    *(uint8_t*)0x600000000407 = t482;
    *(uint8_t*)0x600000000406 = t483;
    *(uint8_t*)0x600000000405 = t484;
    *(uint8_t*)0x600000000404 = t485;
    *(uint8_t*)0x600000000403 = t486;
    *(uint8_t*)0x600000000402 = t487;
    *(uint8_t*)0x600000000401 = t488;
    *(uint64_t*)0x600000000400 = v5165;

    // 0x1421d0026: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x60000000040f = 0x0;
    *(uint8_t*)0x60000000040e = 0x0;
    *(uint8_t*)0x60000000040d = 0x7f;
    *(uint8_t*)0x60000000040c = 0xff;
    *(uint8_t*)0x60000000040b = 0x0;
    *(uint8_t*)0x60000000040a = 0x1f;
    *(uint8_t*)0x600000000409 = 0xf0;
    *(uint64_t*)0x600000000408 = v5224;

    // 0x1421d0040: cmp r14, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x1421d0076: and ebx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x1421d0078: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t491;
    *(uint8_t*)0x7fff001fedde = t492;
    *(uint8_t*)0x7fff001feddd = t493;
    *(uint8_t*)0x7fff001feddc = t494;
    *(uint8_t*)0x7fff001feddb = t495;
    *(uint8_t*)0x7fff001fedda = t496;
    *(uint8_t*)0x7fff001fedd9 = t497;
    *(uint64_t*)0x7fff001fedd8 = v5319;

    // 0x1421d00b6: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t498;
    *(uint8_t*)0x7fff001fed1e = t499;
    *(uint8_t*)0x7fff001fed1d = t500;
    *(uint8_t*)0x7fff001fed1c = t501;
    *(uint8_t*)0x7fff001fed1b = t502;
    *(uint8_t*)0x7fff001fed1a = t503;
    *(uint8_t*)0x7fff001fed19 = t504;
    *(uint64_t*)0x7fff001fed18 = v5401;

    // 0x1421d00d5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5437;

    // 0x1421d0105: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v5502;

    // 0x1421d013b: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x94;
    *(uint64_t*)0x7fff001ff008 = v4809;

    // 0x1421d015b: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v5602;

    // 0x1421d01a4: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v5689;

    // 0x1421d01ed: and r10d, r13d
    *(bytes<0>*)<sym> = t505;

    // 0x1421d01f0: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t506;
    *(uint8_t*)0x7fff001fede6 = t507;
    *(uint8_t*)0x7fff001fede5 = t508;
    *(uint8_t*)0x7fff001fede4 = t509;
    *(uint8_t*)0x7fff001fede3 = t510;
    *(uint8_t*)0x7fff001fede2 = t511;
    *(uint8_t*)0x7fff001fede1 = t512;
    *(uint64_t*)0x7fff001fede0 = v5774;

    // 0x1421d01fe: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t513;
    *(uint8_t*)0x7fff001fecee = t514;
    *(uint8_t*)0x7fff001feced = t515;
    *(uint8_t*)0x7fff001fecec = t516;
    *(uint8_t*)0x7fff001feceb = t517;
    *(uint8_t*)0x7fff001fecea = t518;
    *(uint8_t*)0x7fff001fece9 = t519;
    *(uint64_t*)0x7fff001fece8 = v5803;

    // 0x1421d0205: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t520;
    *(uint8_t*)0x7fff001fed46 = t521;
    *(uint8_t*)0x7fff001fed45 = t522;
    *(uint8_t*)0x7fff001fed44 = t523;
    *(uint8_t*)0x7fff001fed43 = t524;
    *(uint8_t*)0x7fff001fed42 = t525;
    *(uint8_t*)0x7fff001fed41 = t526;
    *(uint64_t*)0x7fff001fed40 = v5473;

    // 0x1421d0210: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t527;
    *(uint8_t*)0x7fff001fed3e = t528;
    *(uint8_t*)0x7fff001fed3d = t529;
    *(uint8_t*)0x7fff001fed3c = t530;
    *(uint8_t*)0x7fff001fed3b = t531;
    *(uint8_t*)0x7fff001fed3a = t532;
    *(uint8_t*)0x7fff001fed39 = t533;
    *(uint64_t*)0x7fff001fed38 = v5475;

    // 0x1421d024b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t534;
    *(uint8_t*)0x7fff001fed36 = t535;
    *(uint8_t*)0x7fff001fed35 = t536;
    *(uint8_t*)0x7fff001fed34 = t537;
    *(uint8_t*)0x7fff001fed33 = t538;
    *(uint8_t*)0x7fff001fed32 = t539;
    *(uint8_t*)0x7fff001fed31 = t540;
    *(uint64_t*)0x7fff001fed30 = v5886;

    // 0x1421d0262: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t541;
    *(uint8_t*)0x7fff001fed2e = t542;
    *(uint8_t*)0x7fff001fed2d = t543;
    *(uint8_t*)0x7fff001fed2c = t544;
    *(uint8_t*)0x7fff001fed2b = t545;
    *(uint8_t*)0x7fff001fed2a = t546;
    *(uint8_t*)0x7fff001fed29 = t547;
    *(uint64_t*)0x7fff001fed28 = v5914;

    // 0x1421d027f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5947;

    // 0x1421d02b1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d02bb: cmp rdx, rcx
    *(bytes<0>*)<sym> = t548;

    // 0x1421d02be: lea edx, [rsi + r9]
    *(bytes<0>*)<sym> = t549;

    // 0x1421d02c2: adc esi, r9d
    *(bytes<0>*)<sym> = t550;

    // 0x1421d02df: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v6067;

    // 0x1421d02e6: dec esi
    *(bytes<0>*)<sym> = t551;

    // 0x1421d02e8: shr esi, 0x18
    *(bytes<0>*)<sym> = t552;

    // 0x1421d02eb: and esi, 1
    *(bytes<0>*)<sym> = t553;

    // 0x1421d02f6: mov r11d, r10d
    *(bytes<0>*)<sym> = t554;

    // 0x1421d04f2: movzx edx, r10b
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x1421d04f8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6722;

    // 0x1421d050b: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v6758;

    // 0x1421d0575: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v6870;

    // 0x1421d059a: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v6904;

    // 0x1421d05a7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6931;

    // 0x1421d0617: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7072;

    // 0x1421d061e: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t557;
    *(uint8_t*)0x7fff001fedee = t558;
    *(uint8_t*)0x7fff001feded = t559;
    *(uint8_t*)0x7fff001fedec = t560;
    *(uint8_t*)0x7fff001fedeb = t561;
    *(uint8_t*)0x7fff001fedea = t562;
    *(uint8_t*)0x7fff001fede9 = t563;
    *(uint64_t*)0x7fff001fede8 = v7096;

    // 0x1421d06ff: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7347;

    // 0x1421d072c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t564;
    *(uint8_t*)0x7fff001fedfe = t565;
    *(uint8_t*)0x7fff001fedfd = t566;
    *(uint8_t*)0x7fff001fedfc = t567;
    *(uint8_t*)0x7fff001fedfb = t568;
    *(uint8_t*)0x7fff001fedfa = t569;
    *(uint8_t*)0x7fff001fedf9 = t570;
    *(uint64_t*)0x7fff001fedf8 = v7388;

    // 0x1421d075d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7459;

    // 0x1421d0767: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t571;
    *(uint8_t*)0x7fff001fedb6 = t572;
    *(uint8_t*)0x7fff001fedb5 = t573;
    *(uint8_t*)0x7fff001fedb4 = t574;
    *(uint8_t*)0x7fff001fedb3 = t575;
    *(uint8_t*)0x7fff001fedb2 = t576;
    *(uint8_t*)0x7fff001fedb1 = t577;
    *(uint64_t*)0x7fff001fedb0 = v7476;

    // 0x1421d078a: mov qword ptr [r9], r8
    *(uint8_t*)0x7fff001fee47 = t578;
    *(uint8_t*)0x7fff001fee46 = t579;
    *(uint8_t*)0x7fff001fee45 = t580;
    *(uint8_t*)0x7fff001fee44 = t581;
    *(uint8_t*)0x7fff001fee43 = t582;
    *(uint8_t*)0x7fff001fee42 = t583;
    *(uint8_t*)0x7fff001fee41 = t584;
    *(uint64_t*)0x7fff001fee40 = v7530;

    // 0x1421d078d: mov qword ptr [r9 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t585;
    *(uint8_t*)0x7fff001fee4e = t586;
    *(uint8_t*)0x7fff001fee4d = t587;
    *(uint8_t*)0x7fff001fee4c = t588;
    *(uint8_t*)0x7fff001fee4b = t589;
    *(uint8_t*)0x7fff001fee4a = t590;
    *(uint8_t*)0x7fff001fee49 = t591;
    *(uint64_t*)0x7fff001fee48 = v7520;

    // 0x1421d07f5: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t592;
    *(uint8_t*)0x7fff001fee76 = t593;
    *(uint8_t*)0x7fff001fee75 = t594;
    *(uint8_t*)0x7fff001fee74 = t595;
    *(uint8_t*)0x7fff001fee73 = t596;
    *(uint8_t*)0x7fff001fee72 = t597;
    *(uint8_t*)0x7fff001fee71 = t598;
    *(uint64_t*)0x7fff001fee70 = v7706;

    // 0x1421d07fd: mov qword ptr [r9 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t599;
    *(uint8_t*)0x7fff001fee8e = t600;
    *(uint8_t*)0x7fff001fee8d = t601;
    *(uint8_t*)0x7fff001fee8c = t602;
    *(uint8_t*)0x7fff001fee8b = t603;
    *(uint8_t*)0x7fff001fee8a = t604;
    *(uint8_t*)0x7fff001fee89 = t605;
    *(uint64_t*)0x7fff001fee88 = v7725;

    // 0x1421d0850: mov qword ptr [r9 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t606;
    *(uint8_t*)0x7fff001fee96 = t607;
    *(uint8_t*)0x7fff001fee95 = t608;
    *(uint8_t*)0x7fff001fee94 = t609;
    *(uint8_t*)0x7fff001fee93 = t610;
    *(uint8_t*)0x7fff001fee92 = t611;
    *(uint8_t*)0x7fff001fee91 = t612;
    *(uint64_t*)0x7fff001fee90 = v7810;

    // 0x1421d08f9: mov qword ptr [r9 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t613;
    *(uint8_t*)0x7fff001feece = t614;
    *(uint8_t*)0x7fff001feecd = t615;
    *(uint8_t*)0x7fff001feecc = t616;
    *(uint8_t*)0x7fff001feecb = t617;
    *(uint8_t*)0x7fff001feeca = t618;
    *(uint8_t*)0x7fff001feec9 = t619;
    *(uint64_t*)0x7fff001feec8 = v7992;

    // 0x1421d091b: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t620;
    *(uint8_t*)0x7fff001fef36 = t621;
    *(uint8_t*)0x7fff001fef35 = t622;
    *(uint8_t*)0x7fff001fef34 = t623;
    *(uint8_t*)0x7fff001fef33 = t624;
    *(uint8_t*)0x7fff001fef32 = t625;
    *(uint8_t*)0x7fff001fef31 = t626;
    *(uint64_t*)0x7fff001fef30 = v8037;

    // 0x1421d0926: mov qword ptr [r9 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t627;
    *(uint8_t*)0x7fff001fef3e = t628;
    *(uint8_t*)0x7fff001fef3d = t629;
    *(uint8_t*)0x7fff001fef3c = t630;
    *(uint8_t*)0x7fff001fef3b = t631;
    *(uint8_t*)0x7fff001fef3a = t632;
    *(uint8_t*)0x7fff001fef39 = t633;
    *(uint64_t*)0x7fff001fef38 = v8056;

    // 0x1421d09ab: mov qword ptr [r9 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t634;
    *(uint8_t*)0x7fff001fef9e = t635;
    *(uint8_t*)0x7fff001fef9d = t636;
    *(uint8_t*)0x7fff001fef9c = t637;
    *(uint8_t*)0x7fff001fef9b = t638;
    *(uint8_t*)0x7fff001fef9a = t639;
    *(uint8_t*)0x7fff001fef99 = t640;
    *(uint64_t*)0x7fff001fef98 = v8142;

    // 0x1421d09db: movzx eax, r8b
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x1421d09f9: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t643;
    *(uint8_t*)0x7fff001fefa6 = t644;
    *(uint8_t*)0x7fff001fefa5 = t645;
    *(uint8_t*)0x7fff001fefa4 = t646;
    *(uint8_t*)0x7fff001fefa3 = t647;
    *(uint8_t*)0x7fff001fefa2 = t648;
    *(uint8_t*)0x7fff001fefa1 = t649;
    *(uint64_t*)0x7fff001fefa0 = v8280;

    // 0x1421d0a00: mov qword ptr [r9 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t650;
    *(uint8_t*)0x7fff001fefae = t651;
    *(uint8_t*)0x7fff001fefad = t652;
    *(uint8_t*)0x7fff001fefac = t653;
    *(uint8_t*)0x7fff001fefab = t654;
    *(uint8_t*)0x7fff001fefaa = t655;
    *(uint8_t*)0x7fff001fefa9 = t656;
    *(uint64_t*)0x7fff001fefa8 = v8288;

    // 0x1421d0a35: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t657;
    *(uint8_t*)0x7fff001fefb6 = t658;
    *(uint8_t*)0x7fff001fefb5 = t659;
    *(uint8_t*)0x7fff001fefb4 = t660;
    *(uint8_t*)0x7fff001fefb3 = t661;
    *(uint8_t*)0x7fff001fefb2 = t662;
    *(uint8_t*)0x7fff001fefb1 = t663;
    *(uint64_t*)0x7fff001fefb0 = v8368;

    // 0x1421d0ab3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t664;
    *(uint8_t*)0x7fff001fefde = t665;
    *(uint8_t*)0x7fff001fefdd = t666;
    *(uint8_t*)0x7fff001fefdc = t667;
    *(uint8_t*)0x7fff001fefdb = t668;
    *(uint8_t*)0x7fff001fefda = t669;
    *(uint8_t*)0x7fff001fefd9 = t670;
    *(uint64_t*)0x7fff001fefd8 = v8493;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t671;

    // 0x14046f42b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xf4;
    *(uint64_t*)0x7fff001feff8 = 0x14046f42f;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t672;
    *(uint8_t*)0x7fff001fee3e = t673;
    *(uint8_t*)0x7fff001fee3d = t674;
    *(uint8_t*)0x7fff001fee3c = t675;
    *(uint8_t*)0x7fff001fee3b = t676;
    *(uint8_t*)0x7fff001fee3a = t677;
    *(uint8_t*)0x7fff001fee39 = t678;
    *(uint64_t*)0x7fff001fee38 = v8748;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t679;
    *(uint8_t*)0x7fff001fee66 = t680;
    *(uint8_t*)0x7fff001fee65 = t681;
    *(uint8_t*)0x7fff001fee64 = t682;
    *(uint8_t*)0x7fff001fee63 = t683;
    *(uint8_t*)0x7fff001fee62 = t684;
    *(uint8_t*)0x7fff001fee61 = t685;
    *(uint64_t*)0x7fff001fee60 = v8754;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t686;
    *(uint8_t*)0x7fff001fee7e = t687;
    *(uint8_t*)0x7fff001fee7d = t688;
    *(uint8_t*)0x7fff001fee7c = t689;
    *(uint8_t*)0x7fff001fee7b = t690;
    *(uint8_t*)0x7fff001fee7a = t691;
    *(uint8_t*)0x7fff001fee79 = t692;
    *(uint64_t*)0x7fff001fee78 = v8758;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t693;
    *(uint8_t*)0x7fff001fee86 = t694;
    *(uint8_t*)0x7fff001fee85 = t695;
    *(uint8_t*)0x7fff001fee84 = t696;
    *(uint8_t*)0x7fff001fee83 = t697;
    *(uint8_t*)0x7fff001fee82 = t698;
    *(uint8_t*)0x7fff001fee81 = t699;
    *(uint64_t*)0x7fff001fee80 = v8760;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t700;
    *(uint8_t*)0x7fff001feebe = t701;
    *(uint8_t*)0x7fff001feebd = t702;
    *(uint8_t*)0x7fff001feebc = t703;
    *(uint8_t*)0x7fff001feebb = t704;
    *(uint8_t*)0x7fff001feeba = t705;
    *(uint8_t*)0x7fff001feeb9 = t706;
    *(uint64_t*)0x7fff001feeb8 = v8768;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t707;
    *(uint8_t*)0x7fff001fee2e = t708;
    *(uint8_t*)0x7fff001fee2d = t709;
    *(uint8_t*)0x7fff001fee2c = t710;
    *(uint8_t*)0x7fff001fee2b = t711;
    *(uint8_t*)0x7fff001fee2a = t712;
    *(uint8_t*)0x7fff001fee29 = t713;
    *(uint64_t*)0x7fff001fee28 = v8780;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9035;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t714;
    *(uint8_t*)0x7fff001fee2e = t715;
    *(uint8_t*)0x7fff001fee2d = t716;
    *(uint8_t*)0x7fff001fee2c = t717;
    *(uint8_t*)0x7fff001fee2b = t718;
    *(uint8_t*)0x7fff001fee2a = t719;
    *(uint8_t*)0x7fff001fee29 = t720;
    *(uint64_t*)0x7fff001fee28 = v9049;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9083;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t721;
    *(uint8_t*)0x7fff001fee26 = t722;
    *(uint8_t*)0x7fff001fee25 = t723;
    *(uint8_t*)0x7fff001fee24 = t724;
    *(uint8_t*)0x7fff001fee23 = t725;
    *(uint8_t*)0x7fff001fee22 = t726;
    *(uint8_t*)0x7fff001fee21 = t727;
    *(uint64_t*)0x7fff001fee20 = v9096;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t728;
    *(uint8_t*)0x7fff001fee1e = t729;
    *(uint8_t*)0x7fff001fee1d = t730;
    *(uint8_t*)0x7fff001fee1c = t731;
    *(uint8_t*)0x7fff001fee1b = t732;
    *(uint8_t*)0x7fff001fee1a = t733;
    *(uint8_t*)0x7fff001fee19 = t734;
    *(uint64_t*)0x7fff001fee18 = v8798;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9158;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t735;
    *(uint8_t*)0x7fff001fef1e = t736;
    *(uint8_t*)0x7fff001fef1d = t737;
    *(uint8_t*)0x7fff001fef1c = t738;
    *(uint8_t*)0x7fff001fef1b = t739;
    *(uint8_t*)0x7fff001fef1a = t740;
    *(uint8_t*)0x7fff001fef19 = t741;
    *(uint64_t*)0x7fff001fef18 = v8778;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t742;
    *(uint8_t*)0x7fff001fef26 = t743;
    *(uint8_t*)0x7fff001fef25 = t744;
    *(uint8_t*)0x7fff001fef24 = t745;
    *(uint8_t*)0x7fff001fef23 = t746;
    *(uint8_t*)0x7fff001fef22 = t747;
    *(uint8_t*)0x7fff001fef21 = t748;
    *(uint64_t*)0x7fff001fef20 = v9174;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t749;
    *(uint8_t*)0x7fff001fef2e = t750;
    *(uint8_t*)0x7fff001fef2d = t751;
    *(uint8_t*)0x7fff001fef2c = t752;
    *(uint8_t*)0x7fff001fef2b = t753;
    *(uint8_t*)0x7fff001fef2a = t754;
    *(uint8_t*)0x7fff001fef29 = t755;
    *(uint64_t*)0x7fff001fef28 = v8782;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t756;
    *(uint8_t*)0x7fff001fef36 = t757;
    *(uint8_t*)0x7fff001fef35 = t758;
    *(uint8_t*)0x7fff001fef34 = t759;
    *(uint8_t*)0x7fff001fef33 = t760;
    *(uint8_t*)0x7fff001fef32 = t761;
    *(uint8_t*)0x7fff001fef31 = t762;
    *(uint64_t*)0x7fff001fef30 = v8784;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8786;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t763;
    *(uint8_t*)0x7fff001fef56 = t764;
    *(uint8_t*)0x7fff001fef55 = t765;
    *(uint8_t*)0x7fff001fef54 = t766;
    *(uint8_t*)0x7fff001fef53 = t767;
    *(uint8_t*)0x7fff001fef52 = t768;
    *(uint8_t*)0x7fff001fef51 = t769;
    *(uint64_t*)0x7fff001fef50 = v8790;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8792;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t770;
    *(uint8_t*)0x7fff001fef86 = t771;
    *(uint8_t*)0x7fff001fef85 = t772;
    *(uint8_t*)0x7fff001fef84 = t773;
    *(uint8_t*)0x7fff001fef83 = t774;
    *(uint8_t*)0x7fff001fef82 = t775;
    *(uint8_t*)0x7fff001fef81 = t776;
    *(uint64_t*)0x7fff001fef80 = v9171;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t777;
    *(uint8_t*)0x7fff001fef8e = t778;
    *(uint8_t*)0x7fff001fef8d = t779;
    *(uint8_t*)0x7fff001fef8c = t780;
    *(uint8_t*)0x7fff001fef8b = t781;
    *(uint8_t*)0x7fff001fef8a = t782;
    *(uint8_t*)0x7fff001fef89 = t783;
    *(uint64_t*)0x7fff001fef88 = v8800;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = v8308;
    *(uint8_t*)0x7fff001fef9e = v8309;
    *(uint8_t*)0x7fff001fef9d = v8310;
    *(uint8_t*)0x7fff001fef9c = v8311;
    *(uint8_t*)0x7fff001fef9b = v8312;
    *(uint8_t*)0x7fff001fef9a = v8313;
    *(uint8_t*)0x7fff001fef99 = v8314;
    *(uint8_t*)0x7fff001fef97 = v8297;
    *(uint8_t*)0x7fff001fef96 = v8298;
    *(uint8_t*)0x7fff001fef95 = v8299;
    *(uint8_t*)0x7fff001fef94 = v8300;
    *(uint8_t*)0x7fff001fef93 = v8301;
    *(uint8_t*)0x7fff001fef92 = v8302;
    *(uint8_t*)0x7fff001fef91 = v8303;
    *(uint128_t*)0x7fff001fef90 = v8802;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t784;
    *(uint8_t*)0x7fff001fefa6 = t785;
    *(uint8_t*)0x7fff001fefa5 = t786;
    *(uint8_t*)0x7fff001fefa4 = t787;
    *(uint8_t*)0x7fff001fefa3 = t788;
    *(uint8_t*)0x7fff001fefa2 = t789;
    *(uint8_t*)0x7fff001fefa1 = t790;
    *(uint64_t*)0x7fff001fefa0 = v8805;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14021feed: mov qword ptr [r12 + 0x190], 0xffffffffffffff18
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff18;

    // 0x14021ff00: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9474;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9496;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t791;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v8862;
    *(uint8_t*)0x7fff001fed5e = v8863;
    *(uint8_t*)0x7fff001fed5d = v8864;
    *(uint8_t*)0x7fff001fed5c = v8865;
    *(uint8_t*)0x7fff001fed5b = v8866;
    *(uint8_t*)0x7fff001fed5a = v8867;
    *(uint8_t*)0x7fff001fed59 = v8868;
    *(uint8_t*)0x7fff001fed57 = v8843;
    *(uint8_t*)0x7fff001fed56 = v8844;
    *(uint8_t*)0x7fff001fed55 = v8845;
    *(uint8_t*)0x7fff001fed54 = v8846;
    *(uint8_t*)0x7fff001fed53 = v8847;
    *(uint8_t*)0x7fff001fed52 = v8848;
    *(uint8_t*)0x7fff001fed51 = v8849;
    *(uint128_t*)0x7fff001fed50 = v9529;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t792;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v8892;
    *(uint8_t*)0x7fff001fed7e = v8893;
    *(uint8_t*)0x7fff001fed7d = v8894;
    *(uint8_t*)0x7fff001fed7c = v8895;
    *(uint8_t*)0x7fff001fed7b = v8896;
    *(uint8_t*)0x7fff001fed7a = v8897;
    *(uint8_t*)0x7fff001fed79 = v8898;
    *(uint8_t*)0x7fff001fed77 = v8873;
    *(uint8_t*)0x7fff001fed76 = v8874;
    *(uint8_t*)0x7fff001fed75 = v8875;
    *(uint8_t*)0x7fff001fed74 = v8876;
    *(uint8_t*)0x7fff001fed73 = v8877;
    *(uint8_t*)0x7fff001fed72 = v8878;
    *(uint8_t*)0x7fff001fed71 = v8879;
    *(uint128_t*)0x7fff001fed70 = v9606;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t793;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v8933;
    *(uint8_t*)0x7fff001fed9e = v8934;
    *(uint8_t*)0x7fff001fed9d = v8935;
    *(uint8_t*)0x7fff001fed9c = v8936;
    *(uint8_t*)0x7fff001fed9b = v8937;
    *(uint8_t*)0x7fff001fed9a = v8938;
    *(uint8_t*)0x7fff001fed99 = v8939;
    *(uint8_t*)0x7fff001fed97 = v8922;
    *(uint8_t*)0x7fff001fed96 = v8923;
    *(uint8_t*)0x7fff001fed95 = v8924;
    *(uint8_t*)0x7fff001fed94 = v8925;
    *(uint8_t*)0x7fff001fed93 = v8926;
    *(uint8_t*)0x7fff001fed92 = v8927;
    *(uint8_t*)0x7fff001fed91 = v8928;
    *(uint128_t*)0x7fff001fed90 = v9683;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t794;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9039;
    *(uint8_t*)0x7fff001fedde = v9040;
    *(uint8_t*)0x7fff001feddd = v9041;
    *(uint8_t*)0x7fff001feddc = v9042;
    *(uint8_t*)0x7fff001feddb = v9043;
    *(uint8_t*)0x7fff001fedda = v9044;
    *(uint8_t*)0x7fff001fedd9 = v9045;
    *(uint8_t*)0x7fff001fedd7 = v9001;
    *(uint8_t*)0x7fff001fedd6 = v9002;
    *(uint8_t*)0x7fff001fedd5 = v9003;
    *(uint8_t*)0x7fff001fedd4 = v9004;
    *(uint8_t*)0x7fff001fedd3 = v9005;
    *(uint8_t*)0x7fff001fedd2 = v9006;
    *(uint8_t*)0x7fff001fedd1 = v9007;
    *(uint128_t*)0x7fff001fedd0 = v9836;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t795;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v9229;
    *(uint8_t*)0x7fff001fee3e = v9230;
    *(uint8_t*)0x7fff001fee3d = v9231;
    *(uint8_t*)0x7fff001fee3c = v9232;
    *(uint8_t*)0x7fff001fee3b = v9233;
    *(uint8_t*)0x7fff001fee3a = v9234;
    *(uint8_t*)0x7fff001fee39 = v9235;
    *(uint8_t*)0x7fff001fee37 = v9218;
    *(uint8_t*)0x7fff001fee36 = v9219;
    *(uint8_t*)0x7fff001fee35 = v9220;
    *(uint8_t*)0x7fff001fee34 = v9221;
    *(uint8_t*)0x7fff001fee33 = v9222;
    *(uint8_t*)0x7fff001fee32 = v9223;
    *(uint8_t*)0x7fff001fee31 = v9224;
    *(uint128_t*)0x7fff001fee30 = v10065;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t796;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v9251;
    *(uint8_t*)0x7fff001fee4e = v9252;
    *(uint8_t*)0x7fff001fee4d = v9253;
    *(uint8_t*)0x7fff001fee4c = v9254;
    *(uint8_t*)0x7fff001fee4b = v9255;
    *(uint8_t*)0x7fff001fee4a = v9256;
    *(uint8_t*)0x7fff001fee49 = v9257;
    *(uint8_t*)0x7fff001fee47 = v9240;
    *(uint8_t*)0x7fff001fee46 = v9241;
    *(uint8_t*)0x7fff001fee45 = v9242;
    *(uint8_t*)0x7fff001fee44 = v9243;
    *(uint8_t*)0x7fff001fee43 = v9244;
    *(uint8_t*)0x7fff001fee42 = v9245;
    *(uint8_t*)0x7fff001fee41 = v9246;
    *(uint128_t*)0x7fff001fee40 = v10104;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t797;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v9292;
    *(uint8_t*)0x7fff001fee6e = v9293;
    *(uint8_t*)0x7fff001fee6d = v9294;
    *(uint8_t*)0x7fff001fee6c = v9295;
    *(uint8_t*)0x7fff001fee6b = v9296;
    *(uint8_t*)0x7fff001fee6a = v9297;
    *(uint8_t*)0x7fff001fee69 = v9298;
    *(uint8_t*)0x7fff001fee67 = v9273;
    *(uint8_t*)0x7fff001fee66 = v9274;
    *(uint8_t*)0x7fff001fee65 = v9275;
    *(uint8_t*)0x7fff001fee64 = v9276;
    *(uint8_t*)0x7fff001fee63 = v9277;
    *(uint8_t*)0x7fff001fee62 = v9278;
    *(uint8_t*)0x7fff001fee61 = v9279;
    *(uint128_t*)0x7fff001fee60 = v10181;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t798;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v9352;
    *(uint8_t*)0x7fff001fee9e = v9353;
    *(uint8_t*)0x7fff001fee9d = v9354;
    *(uint8_t*)0x7fff001fee9c = v9355;
    *(uint8_t*)0x7fff001fee9b = v9356;
    *(uint8_t*)0x7fff001fee9a = v9357;
    *(uint8_t*)0x7fff001fee99 = v9358;
    *(uint8_t*)0x7fff001fee97 = v9333;
    *(uint8_t*)0x7fff001fee96 = v9334;
    *(uint8_t*)0x7fff001fee95 = v9335;
    *(uint8_t*)0x7fff001fee94 = v9336;
    *(uint8_t*)0x7fff001fee93 = v9337;
    *(uint8_t*)0x7fff001fee92 = v9338;
    *(uint8_t*)0x7fff001fee91 = v9339;
    *(uint128_t*)0x7fff001fee90 = v10296;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t799;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v9382;
    *(uint8_t*)0x7fff001feeae = v9383;
    *(uint8_t*)0x7fff001feead = v9384;
    *(uint8_t*)0x7fff001feeac = v9385;
    *(uint8_t*)0x7fff001feeab = v9386;
    *(uint8_t*)0x7fff001feeaa = v9387;
    *(uint8_t*)0x7fff001feea9 = v9388;
    *(uint8_t*)0x7fff001feea7 = v9363;
    *(uint8_t*)0x7fff001feea6 = v9364;
    *(uint8_t*)0x7fff001feea5 = v9365;
    *(uint8_t*)0x7fff001feea4 = v9366;
    *(uint8_t*)0x7fff001feea3 = v9367;
    *(uint8_t*)0x7fff001feea2 = v9368;
    *(uint8_t*)0x7fff001feea1 = v9369;
    *(uint128_t*)0x7fff001feea0 = v10335;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t800;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9393;
    *(uint8_t*)0x7fff001feebe = v9394;
    *(uint8_t*)0x7fff001feebd = v9395;
    *(uint8_t*)0x7fff001feebc = v9396;
    *(uint8_t*)0x7fff001feebb = v9397;
    *(uint8_t*)0x7fff001feeba = v9398;
    *(uint8_t*)0x7fff001feeb9 = v9399;
    *(uint8_t*)0x7fff001feeb7 = v9374;
    *(uint8_t*)0x7fff001feeb6 = v9375;
    *(uint8_t*)0x7fff001feeb5 = v9376;
    *(uint8_t*)0x7fff001feeb4 = v9377;
    *(uint8_t*)0x7fff001feeb3 = v9378;
    *(uint8_t*)0x7fff001feeb2 = v9379;
    *(uint8_t*)0x7fff001feeb1 = v9380;
    *(uint128_t*)0x7fff001feeb0 = v10374;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed4f16: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t801;
    *(uint8_t*)0x7fff001feff6 = t802;
    *(uint8_t*)0x7fff001feff5 = t803;
    *(uint8_t*)0x7fff001feff4 = t804;
    *(uint8_t*)0x7fff001feff3 = t805;
    *(uint8_t*)0x7fff001feff2 = t806;
    *(uint8_t*)0x7fff001feff1 = t807;
    *(uint64_t*)0x7fff001feff0 = v10518;

    // 0x140ed4f1a: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t808;
    *(uint8_t*)0x7fff001fefee = t809;
    *(uint8_t*)0x7fff001fefed = t810;
    *(uint8_t*)0x7fff001fefec = t811;
    *(uint8_t*)0x7fff001fefeb = t812;
    *(uint8_t*)0x7fff001fefea = t813;
    *(uint8_t*)0x7fff001fefe9 = t814;
    *(uint64_t*)0x7fff001fefe8 = v10510;

    // 0x140ed4f1e: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t815;
    *(uint8_t*)0x7fff001fefe6 = t816;
    *(uint8_t*)0x7fff001fefe5 = t817;
    *(uint8_t*)0x7fff001fefe4 = t818;
    *(uint8_t*)0x7fff001fefe3 = t819;
    *(uint8_t*)0x7fff001fefe2 = t820;
    *(uint8_t*)0x7fff001fefe1 = t821;
    *(uint64_t*)0x7fff001fefe0 = v10512;

    // 0x140ed4f22: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t822;
    *(uint8_t*)0x7fff001fefde = t823;
    *(uint8_t*)0x7fff001fefdd = t824;
    *(uint8_t*)0x7fff001fefdc = t825;
    *(uint8_t*)0x7fff001fefdb = t826;
    *(uint8_t*)0x7fff001fefda = t827;
    *(uint8_t*)0x7fff001fefd9 = t828;
    *(uint64_t*)0x7fff001fefd8 = v10522;

    // 0x140ed4f26: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t829;
    *(uint8_t*)0x7fff001fefd6 = t830;
    *(uint8_t*)0x7fff001fefd5 = t831;
    *(uint8_t*)0x7fff001fefd4 = t832;
    *(uint8_t*)0x7fff001fefd3 = t833;
    *(uint8_t*)0x7fff001fefd2 = t834;
    *(uint8_t*)0x7fff001fefd1 = t835;
    *(uint64_t*)0x7fff001fefd0 = v10520;

    // 0x140ed4f2e: mov qword ptr [rdi - 0x68], rcx
    *(uint8_t*)0x7fff001fef97 = t836;
    *(uint8_t*)0x7fff001fef96 = t837;
    *(uint8_t*)0x7fff001fef95 = t838;
    *(uint8_t*)0x7fff001fef94 = t839;
    *(uint8_t*)0x7fff001fef93 = t840;
    *(uint8_t*)0x7fff001fef92 = t841;
    *(uint8_t*)0x7fff001fef91 = t842;
    *(uint64_t*)0x7fff001fef90 = v10508;

    // 0x140ed4f36: mov qword ptr [rdi - 0x70], 0xeacc227
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xc2;
    *(uint64_t*)0x7fff001fef88 = 0xeacc227;

    // 0x140ed4f3e: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v10592;

    // 0x140ed4f4c: mov qword ptr [r12 + 0xa0], rdi
    *(uint64_t*)0x7fff001fedf0 = v10616;

    // 0x140ed4f54: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fee68 = v10579;

    // 0x140ed4f63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001feee0 = v10646;

    // 0x14042d44e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001feee0 = v10670;

    // 0x140080a05: push rbp
    *(uint64_t*)0x7fff001fed40 = v10668;

    // 0x140080a09: push rax
    *(uint64_t*)0x7fff001fed38 = v10670;

    // 0x140080a52: test dl, 0xfe
    *(bytes<0>*)<sym> = 0x0;

    // 0x140080a88: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0xf7;
    *(uint64_t*)0x7fff001fef18 = v10727;

    // 0x140080a95: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fed50 = v10766;

    // 0x140080a99: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed78 = v10793;

    // 0x140080a9e: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001fedd7 = t843;
    *(uint8_t*)0x7fff001fedd6 = t844;
    *(uint8_t*)0x7fff001fedd5 = t845;
    *(uint8_t*)0x7fff001fedd4 = t846;
    *(uint8_t*)0x7fff001fedd3 = t847;
    *(uint8_t*)0x7fff001fedd2 = t848;
    *(uint8_t*)0x7fff001fedd1 = t849;
    *(uint64_t*)0x7fff001fedd0 = v10772;

    // 0x140080aa6: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v10774;

    // 0x140080aae: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fee9f = t850;
    *(uint8_t*)0x7fff001fee9e = t851;
    *(uint8_t*)0x7fff001fee9d = t852;
    *(uint8_t*)0x7fff001fee9c = t853;
    *(uint8_t*)0x7fff001fee9b = t854;
    *(uint8_t*)0x7fff001fee9a = t855;
    *(uint8_t*)0x7fff001fee99 = t856;
    *(uint64_t*)0x7fff001fee98 = v10778;

    // 0x140080ac6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t857;
    *(uint8_t*)0x7fff001feebe = t858;
    *(uint8_t*)0x7fff001feebd = t859;
    *(uint8_t*)0x7fff001feebc = t860;
    *(uint8_t*)0x7fff001feebb = t861;
    *(uint8_t*)0x7fff001feeba = t862;
    *(uint8_t*)0x7fff001feeb9 = t863;
    *(uint64_t*)0x7fff001feeb8 = v10861;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t864;

    // 0x1403fe240: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0xe2;
    *(uint64_t*)0x7fff001fef08 = 0x1403fe244;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed40 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed48 = v10902;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v10908;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fed8f = t865;
    *(uint8_t*)0x7fff001fed8e = t866;
    *(uint8_t*)0x7fff001fed8d = t867;
    *(uint8_t*)0x7fff001fed8c = t868;
    *(uint8_t*)0x7fff001fed8b = t869;
    *(uint8_t*)0x7fff001fed8a = t870;
    *(uint8_t*)0x7fff001fed89 = t871;
    *(uint64_t*)0x7fff001fed88 = v10912;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed97 = t872;
    *(uint8_t*)0x7fff001fed96 = t873;
    *(uint8_t*)0x7fff001fed95 = t874;
    *(uint8_t*)0x7fff001fed94 = t875;
    *(uint8_t*)0x7fff001fed93 = t876;
    *(uint8_t*)0x7fff001fed92 = t877;
    *(uint8_t*)0x7fff001fed91 = t878;
    *(uint64_t*)0x7fff001fed90 = v10914;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedcf = t879;
    *(uint8_t*)0x7fff001fedce = t880;
    *(uint8_t*)0x7fff001fedcd = t881;
    *(uint8_t*)0x7fff001fedcc = t882;
    *(uint8_t*)0x7fff001fedcb = t883;
    *(uint8_t*)0x7fff001fedca = t884;
    *(uint8_t*)0x7fff001fedc9 = t885;
    *(uint64_t*)0x7fff001fedc8 = v10922;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v10934;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v11189;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v11203;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v11237;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed38 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v11250;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t886;
    *(uint8_t*)0x7fff001fed2e = t887;
    *(uint8_t*)0x7fff001fed2d = t888;
    *(uint8_t*)0x7fff001fed2c = t889;
    *(uint8_t*)0x7fff001fed2b = t890;
    *(uint8_t*)0x7fff001fed2a = t891;
    *(uint8_t*)0x7fff001fed29 = t892;
    *(uint64_t*)0x7fff001fed28 = v10952;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v11312;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee2f = t893;
    *(uint8_t*)0x7fff001fee2e = t894;
    *(uint8_t*)0x7fff001fee2d = t895;
    *(uint8_t*)0x7fff001fee2c = t896;
    *(uint8_t*)0x7fff001fee2b = t897;
    *(uint8_t*)0x7fff001fee2a = t898;
    *(uint8_t*)0x7fff001fee29 = t899;
    *(uint64_t*)0x7fff001fee28 = v10932;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v11328;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t900;
    *(uint8_t*)0x7fff001fee3e = t901;
    *(uint8_t*)0x7fff001fee3d = t902;
    *(uint8_t*)0x7fff001fee3c = t903;
    *(uint8_t*)0x7fff001fee3b = t904;
    *(uint8_t*)0x7fff001fee3a = t905;
    *(uint8_t*)0x7fff001fee39 = t906;
    *(uint64_t*)0x7fff001fee38 = v10936;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t907;
    *(uint8_t*)0x7fff001fee46 = t908;
    *(uint8_t*)0x7fff001fee45 = t909;
    *(uint8_t*)0x7fff001fee44 = t910;
    *(uint8_t*)0x7fff001fee43 = t911;
    *(uint8_t*)0x7fff001fee42 = t912;
    *(uint8_t*)0x7fff001fee41 = t913;
    *(uint64_t*)0x7fff001fee40 = v10938;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v10940;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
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

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint64_t*)0x7fff001fee60 = v10944;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v10946;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee97 = t914;
    *(uint8_t*)0x7fff001fee96 = t915;
    *(uint8_t*)0x7fff001fee95 = t916;
    *(uint8_t*)0x7fff001fee94 = t917;
    *(uint8_t*)0x7fff001fee93 = t918;
    *(uint8_t*)0x7fff001fee92 = t919;
    *(uint8_t*)0x7fff001fee91 = t920;
    *(uint64_t*)0x7fff001fee90 = v11325;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee98 = v10954;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeaf = v10386;
    *(uint8_t*)0x7fff001feeae = v10387;
    *(uint8_t*)0x7fff001feead = v10388;
    *(uint8_t*)0x7fff001feeac = v10389;
    *(uint8_t*)0x7fff001feeab = v10390;
    *(uint8_t*)0x7fff001feeaa = v10391;
    *(uint8_t*)0x7fff001feea9 = v10392;
    *(uint8_t*)0x7fff001feea7 = v10339;
    *(uint8_t*)0x7fff001feea6 = v10340;
    *(uint8_t*)0x7fff001feea5 = v10341;
    *(uint8_t*)0x7fff001feea4 = v10342;
    *(uint8_t*)0x7fff001feea3 = v10343;
    *(uint8_t*)0x7fff001feea2 = v10344;
    *(uint8_t*)0x7fff001feea1 = v10345;
    *(uint128_t*)0x7fff001feea0 = v10956;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t921;
    *(uint8_t*)0x7fff001feeb6 = t922;
    *(uint8_t*)0x7fff001feeb5 = t923;
    *(uint8_t*)0x7fff001feeb4 = t924;
    *(uint8_t*)0x7fff001feeb3 = t925;
    *(uint8_t*)0x7fff001feeb2 = t926;
    *(uint8_t*)0x7fff001feeb1 = t927;
    *(uint64_t*)0x7fff001feeb0 = v10959;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feee0 = v11628;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11650;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0xb0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t928;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = v11087;
    *(uint8_t*)0x7fff001fecce = v11088;
    *(uint8_t*)0x7fff001feccd = v11089;
    *(uint8_t*)0x7fff001feccc = v11090;
    *(uint8_t*)0x7fff001feccb = v11091;
    *(uint8_t*)0x7fff001fecca = v11092;
    *(uint8_t*)0x7fff001fecc9 = v11093;
    *(uint8_t*)0x7fff001fecc7 = v11076;
    *(uint8_t*)0x7fff001fecc6 = v11077;
    *(uint8_t*)0x7fff001fecc5 = v11078;
    *(uint8_t*)0x7fff001fecc4 = v11079;
    *(uint8_t*)0x7fff001fecc3 = v11080;
    *(uint8_t*)0x7fff001fecc2 = v11081;
    *(uint8_t*)0x7fff001fecc1 = v11082;
    *(uint128_t*)0x7fff001fecc0 = v11835;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t929;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v11193;
    *(uint8_t*)0x7fff001fed0e = v11194;
    *(uint8_t*)0x7fff001fed0d = v11195;
    *(uint8_t*)0x7fff001fed0c = v11196;
    *(uint8_t*)0x7fff001fed0b = v11197;
    *(uint8_t*)0x7fff001fed0a = v11198;
    *(uint8_t*)0x7fff001fed09 = v11199;
    *(uint8_t*)0x7fff001fed07 = v11155;
    *(uint8_t*)0x7fff001fed06 = v11156;
    *(uint8_t*)0x7fff001fed05 = v11157;
    *(uint8_t*)0x7fff001fed04 = v11158;
    *(uint8_t*)0x7fff001fed03 = v11159;
    *(uint8_t*)0x7fff001fed02 = v11160;
    *(uint8_t*)0x7fff001fed01 = v11161;
    *(uint128_t*)0x7fff001fed00 = v11988;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x7fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t930;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v11383;
    *(uint8_t*)0x7fff001fed6e = v11384;
    *(uint8_t*)0x7fff001fed6d = v11385;
    *(uint8_t*)0x7fff001fed6c = v11386;
    *(uint8_t*)0x7fff001fed6b = v11387;
    *(uint8_t*)0x7fff001fed6a = v11388;
    *(uint8_t*)0x7fff001fed69 = v11389;
    *(uint8_t*)0x7fff001fed67 = v11372;
    *(uint8_t*)0x7fff001fed66 = v11373;
    *(uint8_t*)0x7fff001fed65 = v11374;
    *(uint8_t*)0x7fff001fed64 = v11375;
    *(uint8_t*)0x7fff001fed63 = v11376;
    *(uint8_t*)0x7fff001fed62 = v11377;
    *(uint8_t*)0x7fff001fed61 = v11378;
    *(uint128_t*)0x7fff001fed60 = v12217;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t931;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v11405;
    *(uint8_t*)0x7fff001fed7e = v11406;
    *(uint8_t*)0x7fff001fed7d = v11407;
    *(uint8_t*)0x7fff001fed7c = v11408;
    *(uint8_t*)0x7fff001fed7b = v11409;
    *(uint8_t*)0x7fff001fed7a = v11410;
    *(uint8_t*)0x7fff001fed79 = v11411;
    *(uint8_t*)0x7fff001fed77 = v11394;
    *(uint8_t*)0x7fff001fed76 = v11395;
    *(uint8_t*)0x7fff001fed75 = v11396;
    *(uint8_t*)0x7fff001fed74 = v11397;
    *(uint8_t*)0x7fff001fed73 = v11398;
    *(uint8_t*)0x7fff001fed72 = v11399;
    *(uint8_t*)0x7fff001fed71 = v11400;
    *(uint128_t*)0x7fff001fed70 = v12256;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef900000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t932;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v11506;
    *(uint8_t*)0x7fff001fedce = v11507;
    *(uint8_t*)0x7fff001fedcd = v11508;
    *(uint8_t*)0x7fff001fedcc = v11509;
    *(uint8_t*)0x7fff001fedcb = v11510;
    *(uint8_t*)0x7fff001fedca = v11511;
    *(uint8_t*)0x7fff001fedc9 = v11512;
    *(uint8_t*)0x7fff001fedc7 = v11487;
    *(uint8_t*)0x7fff001fedc6 = v11488;
    *(uint8_t*)0x7fff001fedc5 = v11489;
    *(uint8_t*)0x7fff001fedc4 = v11490;
    *(uint8_t*)0x7fff001fedc3 = v11491;
    *(uint8_t*)0x7fff001fedc2 = v11492;
    *(uint8_t*)0x7fff001fedc1 = v11493;
    *(uint128_t*)0x7fff001fedc0 = v12447;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t933;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v11536;
    *(uint8_t*)0x7fff001fedde = v11537;
    *(uint8_t*)0x7fff001feddd = v11538;
    *(uint8_t*)0x7fff001feddc = v11539;
    *(uint8_t*)0x7fff001feddb = v11540;
    *(uint8_t*)0x7fff001fedda = v11541;
    *(uint8_t*)0x7fff001fedd9 = v11542;
    *(uint8_t*)0x7fff001fedd7 = v11517;
    *(uint8_t*)0x7fff001fedd6 = v11518;
    *(uint8_t*)0x7fff001fedd5 = v11519;
    *(uint8_t*)0x7fff001fedd4 = v11520;
    *(uint8_t*)0x7fff001fedd3 = v11521;
    *(uint8_t*)0x7fff001fedd2 = v11522;
    *(uint8_t*)0x7fff001fedd1 = v11523;
    *(uint128_t*)0x7fff001fedd0 = v12486;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t934;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v11547;
    *(uint8_t*)0x7fff001fedee = v11548;
    *(uint8_t*)0x7fff001feded = v11549;
    *(uint8_t*)0x7fff001fedec = v11550;
    *(uint8_t*)0x7fff001fedeb = v11551;
    *(uint8_t*)0x7fff001fedea = v11552;
    *(uint8_t*)0x7fff001fede9 = v11553;
    *(uint8_t*)0x7fff001fede7 = v11528;
    *(uint8_t*)0x7fff001fede6 = v11529;
    *(uint8_t*)0x7fff001fede5 = v11530;
    *(uint8_t*)0x7fff001fede4 = v11531;
    *(uint8_t*)0x7fff001fede3 = v11532;
    *(uint8_t*)0x7fff001fede2 = v11533;
    *(uint8_t*)0x7fff001fede1 = v11534;
    *(uint128_t*)0x7fff001fede0 = v12525;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v12677;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001feeff = t935;
    *(uint8_t*)0x7fff001feefe = t936;
    *(uint8_t*)0x7fff001feefd = t937;
    *(uint8_t*)0x7fff001feefc = t938;
    *(uint8_t*)0x7fff001feefb = t939;
    *(uint8_t*)0x7fff001feefa = t940;
    *(uint8_t*)0x7fff001feef9 = t941;
    *(uint64_t*)0x7fff001feef8 = v12675;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feef7 = t942;
    *(uint8_t*)0x7fff001feef6 = t943;
    *(uint8_t*)0x7fff001feef5 = t944;
    *(uint8_t*)0x7fff001feef4 = t945;
    *(uint8_t*)0x7fff001feef3 = t946;
    *(uint8_t*)0x7fff001feef2 = t947;
    *(uint8_t*)0x7fff001feef1 = t948;
    *(uint64_t*)0x7fff001feef0 = v12665;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001feeef = t949;
    *(uint8_t*)0x7fff001feeee = t950;
    *(uint8_t*)0x7fff001feeed = t951;
    *(uint8_t*)0x7fff001feeec = t952;
    *(uint8_t*)0x7fff001feeeb = t953;
    *(uint8_t*)0x7fff001feeea = t954;
    *(uint8_t*)0x7fff001feee9 = t955;
    *(uint64_t*)0x7fff001feee8 = v12673;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feee7 = t956;
    *(uint8_t*)0x7fff001feee6 = t957;
    *(uint8_t*)0x7fff001feee5 = t958;
    *(uint8_t*)0x7fff001feee4 = t959;
    *(uint8_t*)0x7fff001feee3 = t960;
    *(uint8_t*)0x7fff001feee2 = t961;
    *(uint8_t*)0x7fff001feee1 = t962;
    *(uint64_t*)0x7fff001feee0 = v12663;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001feedf = t963;
    *(uint8_t*)0x7fff001feede = t964;
    *(uint8_t*)0x7fff001feedd = t965;
    *(uint8_t*)0x7fff001feedc = t966;
    *(uint8_t*)0x7fff001feedb = t967;
    *(uint8_t*)0x7fff001feeda = t968;
    *(uint8_t*)0x7fff001feed9 = t969;
    *(uint64_t*)0x7fff001feed8 = v12667;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v12681;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feecf = t970;
    *(uint8_t*)0x7fff001feece = t971;
    *(uint8_t*)0x7fff001feecd = t972;
    *(uint8_t*)0x7fff001feecc = t973;
    *(uint8_t*)0x7fff001feecb = t974;
    *(uint8_t*)0x7fff001feeca = t975;
    *(uint8_t*)0x7fff001feec9 = t976;
    *(uint64_t*)0x7fff001feec8 = v12679;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v12659;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint32_t*)0x7fff001feea8 = 0xb;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0xe;
    *(uint8_t*)0x7fff001fee9a = 0xac;
    *(uint8_t*)0x7fff001fee99 = 0xde;
    *(uint64_t*)0x7fff001fee98 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v12791;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x10;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint32_t*)0x7fff001feebc = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v12822;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001feccf = t977;
    *(uint8_t*)0x7fff001fecce = t978;
    *(uint8_t*)0x7fff001feccd = t979;
    *(uint8_t*)0x7fff001feccc = t980;
    *(uint8_t*)0x7fff001feccb = t981;
    *(uint8_t*)0x7fff001fecca = t982;
    *(uint8_t*)0x7fff001fecc9 = t983;
    *(uint64_t*)0x7fff001fecc8 = v12837;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v12866;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x2;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fed7f = t984;
    *(uint8_t*)0x7fff001fed7e = t985;
    *(uint8_t*)0x7fff001fed7d = t986;
    *(uint8_t*)0x7fff001fed7c = t987;
    *(uint8_t*)0x7fff001fed7b = t988;
    *(uint8_t*)0x7fff001fed7a = t989;
    *(uint8_t*)0x7fff001fed79 = t990;
    *(uint64_t*)0x7fff001fed78 = v12903;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v12921;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t991;
    *(uint8_t*)0x7fff001fedce = t992;
    *(uint8_t*)0x7fff001fedcd = t993;
    *(uint8_t*)0x7fff001fedcc = t994;
    *(uint8_t*)0x7fff001fedcb = t995;
    *(uint8_t*)0x7fff001fedca = t996;
    *(uint8_t*)0x7fff001fedc9 = t997;
    *(uint64_t*)0x7fff001fedc8 = v12942;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1b;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v12978;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fec87 = t998;
    *(uint8_t*)0x7fff001fec86 = t999;
    *(uint8_t*)0x7fff001fec85 = t1000;
    *(uint8_t*)0x7fff001fec84 = t1001;
    *(uint8_t*)0x7fff001fec83 = t1002;
    *(uint8_t*)0x7fff001fec82 = t1003;
    *(uint8_t*)0x7fff001fec81 = t1004;
    *(uint64_t*)0x7fff001fec80 = v12976;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v12974;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x45;
    *(uint8_t*)0x7fff001fec79 = 0xd3;
    *(uint64_t*)0x7fff001fec78 = 0x14045d399;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t1005;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v13056;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13088;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee27 = t1006;
    *(uint8_t*)0x7fff001fee26 = t1007;
    *(uint8_t*)0x7fff001fee25 = t1008;
    *(uint8_t*)0x7fff001fee24 = t1009;
    *(uint8_t*)0x7fff001fee23 = t1010;
    *(uint8_t*)0x7fff001fee22 = t1011;
    *(uint8_t*)0x7fff001fee21 = t1012;
    *(uint64_t*)0x7fff001fee20 = v13086;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = 0x1401b090d;

    // 0x7ef24d32e412e4a8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1013;
    *(uint8_t*)0x107df725c1f9f68a = t1013;

    // 0x7ef24d32e412e4aa: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1014;
    *(uint8_t*)0x107df725c1f9f68a = t1014;

    // 0x7ef24d32e412e4ac: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1015;
    *(uint8_t*)0x107df725c1f9f68a = t1015;

    // 0x7ef24d32e412e4ae: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1016;
    *(uint8_t*)0x107df725c1f9f68a = t1016;

    // 0x7ef24d32e412e4b0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1017;
    *(uint8_t*)0x107df725c1f9f68a = t1017;

    // 0x7ef24d32e412e4b2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1018;
    *(uint8_t*)0x107df725c1f9f68a = t1018;

    // 0x7ef24d32e412e4b4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1019;
    *(uint8_t*)0x107df725c1f9f68a = t1019;

    // 0x7ef24d32e412e4b6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1020;
    *(uint8_t*)0x107df725c1f9f68a = t1020;

    // 0x7ef24d32e412e4b8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1021;
    *(uint8_t*)0x107df725c1f9f68a = t1021;

    // 0x7ef24d32e412e4ba: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1022;
    *(uint8_t*)0x107df725c1f9f68a = t1022;

    // 0x7ef24d32e412e4bc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1023;
    *(uint8_t*)0x107df725c1f9f68a = t1023;

    // 0x7ef24d32e412e4be: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1024;
    *(uint8_t*)0x107df725c1f9f68a = t1024;

    // 0x7ef24d32e412e4c0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1025;
    *(uint8_t*)0x107df725c1f9f68a = t1025;

    // 0x7ef24d32e412e4c2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1026;
    *(uint8_t*)0x107df725c1f9f68a = t1026;

    // 0x7ef24d32e412e4c4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1027;
    *(uint8_t*)0x107df725c1f9f68a = t1027;

    // 0x7ef24d32e412e4c6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1028;
    *(uint8_t*)0x107df725c1f9f68a = t1028;

    // 0x7ef24d32e412e4c8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1029;
    *(uint8_t*)0x107df725c1f9f68a = t1029;

    // 0x7ef24d32e412e4ca: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1030;
    *(uint8_t*)0x107df725c1f9f68a = t1030;

    // 0x7ef24d32e412e4cc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1031;
    *(uint8_t*)0x107df725c1f9f68a = t1031;

    // 0x7ef24d32e412e4ce: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1032;
    *(uint8_t*)0x107df725c1f9f68a = t1032;

    // 0x7ef24d32e412e4d0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1033;
    *(uint8_t*)0x107df725c1f9f68a = t1033;

    // 0x7ef24d32e412e4d2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1034;
    *(uint8_t*)0x107df725c1f9f68a = t1034;

    // 0x7ef24d32e412e4d4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1035;
    *(uint8_t*)0x107df725c1f9f68a = t1035;

    // 0x7ef24d32e412e4d6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1036;
    *(uint8_t*)0x107df725c1f9f68a = t1036;

    // 0x7ef24d32e412e4d8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1037;
    *(uint8_t*)0x107df725c1f9f68a = t1037;

    // 0x7ef24d32e412e4da: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1038;
    *(uint8_t*)0x107df725c1f9f68a = t1038;

    // 0x7ef24d32e412e4dc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1039;
    *(uint8_t*)0x107df725c1f9f68a = t1039;

    // 0x7ef24d32e412e4de: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1040;
    *(uint8_t*)0x107df725c1f9f68a = t1040;

    // 0x7ef24d32e412e4e0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1041;
    *(uint8_t*)0x107df725c1f9f68a = t1041;

    // 0x7ef24d32e412e4e2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1042;
    *(uint8_t*)0x107df725c1f9f68a = t1042;

    // 0x7ef24d32e412e4e4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1043;
    *(uint8_t*)0x107df725c1f9f68a = t1043;

    // 0x7ef24d32e412e4e6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1044;
    *(uint8_t*)0x107df725c1f9f68a = t1044;

    // 0x7ef24d32e412e4e8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1045;
    *(uint8_t*)0x107df725c1f9f68a = t1045;

    // 0x7ef24d32e412e4ea: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1046;
    *(uint8_t*)0x107df725c1f9f68a = t1046;

    // 0x7ef24d32e412e4ec: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1047;
    *(uint8_t*)0x107df725c1f9f68a = t1047;

    // 0x7ef24d32e412e4ee: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1048;
    *(uint8_t*)0x107df725c1f9f68a = t1048;

    // 0x7ef24d32e412e4f0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1049;
    *(uint8_t*)0x107df725c1f9f68a = t1049;

    // 0x7ef24d32e412e4f2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1050;
    *(uint8_t*)0x107df725c1f9f68a = t1050;

    // 0x7ef24d32e412e4f4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1051;
    *(uint8_t*)0x107df725c1f9f68a = t1051;

    // 0x7ef24d32e412e4f6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1052;
    *(uint8_t*)0x107df725c1f9f68a = t1052;

    // 0x7ef24d32e412e4f8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1053;
    *(uint8_t*)0x107df725c1f9f68a = t1053;
```
