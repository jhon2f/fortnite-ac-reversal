# Devirtualized pseudocode — chain driver_14048eb4c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048eb4c` |
| seed | `0x479c2c30c14afdcd` |
| insns_emulated | `4000` |
| expected_insns | `1761` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256ca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1676 |
| raw mem_writes | 5945 |
| stmts after lifting | 3421 |
| constant-only writes before fold | 1940 |
| constant-only writes after fold  | 1940 |
| byte-stores coalesced | 170 |
| stmts killed by DCE | 1268 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256cc
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v4113 ^ v4111)
    t3 = (v4115 * v4111)
    t4 = (v4126 >> 0x3c)
    t5 = (v4135 >> 0x20)
    t6 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
    t7 = (v4144 ^ v4122)
    t8 = (v4160 ^ v4158)
    t9 = (v4164 * v4158)
   t10 = (v4175 >> 0x3c)
   t11 = (v4184 >> 0x20)
   t12 = (v4186 >> (zext<64>(extract<7:0>(v4177)) & 0x3f))
   t13 = (v4151 * v4111)
   t14 = (v4193 ^ v4171)
   t15 = (v4204 * v4158)
   t16 = (v4200 ^ v4211)
   t17 = (v4224 ^ v4222)
   t18 = (v4226 * v4222)
   t19 = (v4237 >> 0x3c)
   t20 = (v4246 >> 0x20)
   t21 = (v4248 >> (zext<64>(extract<7:0>(v4239)) & 0x3f))
   t22 = (v4262 + v4215)
   t23 = (v4255 ^ v4233)
   t24 = (v4272 * v4222)
   t25 = (v4279 ^ v4211)
   t26 = (v4290 ^ v4283)
   t27 = (v4301 ^ v4299)
   t28 = (v4303 * v4299)
   t29 = (v4314 >> 0x3c)
   t30 = (v4323 >> 0x20)
   t31 = (v4325 >> (zext<64>(extract<7:0>(v4316)) & 0x3f))
   t32 = (v4332 ^ v4310)
   t33 = (v4339 * v4299)
   t34 = (v4346 ^ v4211)
   t35 = (v4357 ^ v4350)
   t36 = (v4359 | v4292)
   t37 = concat(0x0, ((v4378 == 1) ? 0x1 : 0x0))
   t38 = (v4384 ^ v4382)
   t39 = (v4386 * v4382)
   t40 = (v4397 >> 0x3c)
   t41 = (v4406 >> 0x20)
   t42 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t43 = (v4415 ^ v4393)
   t44 = (v4422 * v4382)
   t45 = (v4429 ^ v4211)
   t46 = concat(0x0, ((v4448 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4473)
   t48 = (v4264 * v4481)
   t49 = (v4731 - v4703)
   t50 = (v4962 - v4954)
   t51 = (v4972 + v4964)
   t52 = (v4996 ^ v4994)
   t53 = (v4998 * v4994)
   t54 = (v5009 >> 0x3c)
   t55 = (v5018 >> 0x20)
   t56 = (v5020 >> (zext<64>(extract<7:0>(v5011)) & 0x3f))
   t57 = (v5036 ^ v5034)
   t58 = (v5038 * v5034)
   t59 = (v5049 >> 0x3c)
   t60 = (v5058 >> 0x20)
   t61 = (v5060 >> (zext<64>(extract<7:0>(v5051)) & 0x3f))
   t62 = (v5027 ^ v5005)
   t63 = (v5074 * v4994)
   t64 = (v5067 ^ v5045)
   t65 = (v5085 * v5034)
   t66 = (v5081 ^ v5092)
   t67 = (v5103 ^ v5096)
   t68 = (v5129 ^ v5125)
   t69 = (v5131 * v5125)
   t70 = (v5142 >> 0x3c)
   t71 = (v5151 >> 0x20)
   t72 = (v5153 >> (zext<64>(extract<7:0>(v5144)) & 0x3f))
   t73 = (v5160 ^ v5138)
   t74 = (v5167 * v5125)
   t75 = (v5174 ^ v5092)
   t76 = (v5185 ^ v5178)
   t77 = concat(extract<63:8>(v5178), 0x0)
   t78 = (v5231 - v4986)
   t79 = (v5247 | v5187)
   t80 = concat(0x1c718f47105bc8, ((v5254 == 1) ? 0x1 : 0x0))
   t81 = (v5260 ^ v5258)
   t82 = (v5275 * v5258)
   t83 = (v5286 >> 0x3c)
   t84 = (v5295 >> 0x20)
   t85 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
   t86 = (v5304 ^ v5282)
   t87 = (v5311 * v5258)
   t88 = (v5318 ^ v5092)
   t89 = (v5336 ^ v5329)
   t90 = concat(0x0, ((v5350 == 1) ? 0x1 : 0x0))
   t91 = (v5367 ^ v5365)
   t92 = (v5369 * v5365)
   t93 = (v5380 >> 0x3c)
   t94 = (v5389 >> 0x20)
   t95 = (v5391 >> (zext<64>(extract<7:0>(v5382)) & 0x3f))
   t96 = (v5398 ^ v5376)
   t97 = (v5414 * v5365)
   t98 = (v5421 ^ v5092)
   t99 = (v5425 - v4986)
  t100 = (v5448 + v5440)
  t101 = (v5462 ^ v5458)
  t102 = (v5464 * v5458)
  t103 = (v5475 >> 0x3c)
  t104 = (v5484 >> 0x20)
  t105 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
  t106 = (v5502 ^ v5500)
  t107 = (v5504 * v5500)
  t108 = (v5515 >> 0x3c)
  t109 = (v5524 >> 0x20)
  t110 = (v5526 >> (zext<64>(extract<7:0>(v5517)) & 0x3f))
  t111 = (v5493 ^ v5471)
  t112 = (v5540 * v5458)
  t113 = (v5533 ^ v5511)
  t114 = (v5551 * v5500)
  t115 = (v5547 ^ v5558)
  t116 = (v5569 ^ v5562)
  t117 = (v5580 ^ v5578)
  t118 = (v5582 * v5578)
  t119 = (v5593 >> 0x3c)
  t120 = (v5602 >> 0x20)
  t121 = (v5604 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
  t122 = (v5611 ^ v5589)
  t123 = (v5618 * v5578)
  t124 = (v5625 ^ v5558)
  t125 = (v5636 ^ v5629)
  t126 = (v5647 ^ v5645)
  t127 = (v5649 * v5645)
  t128 = (v5660 >> 0x3c)
  t129 = (v5669 >> 0x20)
  t130 = (v5671 >> (zext<64>(extract<7:0>(v5662)) & 0x3f))
  t131 = (v5638 | v5571)
  t132 = (v5678 ^ v5656)
  t133 = (v5692 * v5645)
  t134 = (v5699 ^ v5558)
  t135 = (v5710 ^ v5703)
  t136 = (v5755 - v5747)
  t137 = (v5712 | v5685)
  t138 = concat(0x0, ((v5787 == 1) ? 0x1 : 0x0))
  t139 = (v5460 ^ v5802)
  t140 = (v5804 * v5802)
  t141 = (v5815 >> 0x3c)
  t142 = (v5824 >> 0x20)
  t143 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
  t144 = (v5833 ^ v5811)
  t145 = (v5840 * v5802)
  t146 = (v5847 ^ v5558)
  t147 = (v5858 - v4986)
  t148 = (v5892 + v5884)
  t149 = (v5747 + v3770)
  t150 = (v5941 * v5943)
  t151 = concat(extract<63:8>(v5884), 0x1)
  t152 = zext<?>(v5971)
  t153 = concat(extract<63:8>(v5972), 0x3b)
  t154 = (v6034 * v6028)
  t155 = (v6036 + v5945)
  t156 = (v5943 * v6032)
  t157 = (v6028 * v5939)
  t158 = (v6052 + v6048)
  t159 = (v6064 * v6066)
  t160 = (v6068 + v6056)
  t161 = (v6056 + v6066)
  t162 = (v6129 | v5105)
  t163 = (v6066 - v6138)
  t164 = (v6131 | v5187)
  t165 = (0x85bb7 + (v6196 + v5922))
  t166 = concat(extract<63:8>(v6121), ((v6171 == 0) ? 0x1 : 0x0))
  t167 = concat(extract<63:8>(v6121), (((v6171 == 0) ? 0x1 : 0x0) | 0x1))
  t168 = concat(extract<63:8>(v6121), ((((v6171 == 0) ? 0x1 : 0x0) | 0x1) & 0x3b))
  t169 = zext<?>(v6252)
  t170 = (v6255 * v6140)
  t171 = (v6262 + v6138)
  t172 = (v6306 - v6177)
  t173 = (v6327 + v6177)
  t174 = (v6526 - v6528)
  t175 = (v6538 + v6528)
  t176 = (v6561 - v6563)
  t177 = (v6573 + v6563)
  t178 = (v6598 * v6600)
  t179 = (v6612 * v6606)
  t180 = (v6614 + v6602)
  t181 = (v6600 * v6610)
  t182 = (v6606 * v6596)
  t183 = (v6630 + v6626)
  t184 = (v6663 + v6634)
  t185 = (v6673 + v6634)
  t186 = (v6705 + v6697)
  t187 = (v5851 + v6746)
  t188 = (v6843 - v6836)
  t189 = (v6859 + v6851)
  t190 = (v6955 * v6957)
  t191 = (v6963 * v6957)
  t192 = (v6969 + v6965)
  t193 = (v6991 + v6983)
  t194 = (v7013 + v7005)
  t195 = (v7027 + v7035)
  t196 = (v6959 + v6916)
  t197 = (v7089 + v7081)
  t198 = (v7091 + v6198)
  t199 = (v9741 + v8392)
  t200 = (v9994 + v10019)
  t201 = (v10050 - v10052)
  t202 = (v10072 & v10068)
  t203 = (v10083 & v10068)
  t204 = (v10070 >> 0x24)
  t205 = zext<?>(v10113)
  t206 = (v10114 << 0x24)
  t207 = (v10091 - v10129)
  t208 = (v10131 + v10122)
  t209 = (v10054 - v10151)
  t210 = (v10195 * v10048)
  t211 = -(v10129)
  t212 = (v10197 - v10129)
  t213 = (v10129 + v10147)
  t214 = (v10201 - v10147)
  t215 = (v10209 - v10147)
  t216 = (v10241 + v10274)
  t217 = (v10257 - v10274)
  t218 = (v10332 & v10330)
  t219 = (v10334 + v10334)
  t220 = (v10052 + v10330)
  t221 = (v10349 - v10341)
  t222 = (v10351 & v10068)
  t223 = (v10353 & v10068)
  t224 = (v10375 >> 0x24)
  t225 = (v10384 >> 0x23)
  t226 = zext<?>(v10393)
  t227 = concat(0x0, (((~(v10410) & ~(v10414)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v10418)
  t229 = zext<?>(v10434)
  t230 = zext<?>(v10443)
  t231 = zext<?>(v10452)
  t232 = (v10453 << 0x24)
  t233 = (v10461 | v10368)
  t234 = concat(extract<63:8>(v10419), 0xb8)
  t235 = zext<?>(v10477)
  t236 = concat(extract<63:8>(v10478), 0xb8)
  t237 = (v10503 - v10468)
  t238 = (v10517 - v10468)
  t239 = (v10527 + v10551)
  t240 = (v10543 - v10551)
  t241 = zext<?>(v10727)
  t242 = zext<?>(v10735)
  t243 = zext<?>(v10767)
  t244 = (v10725 >> 0x1e)
  t245 = zext<?>(v10807)
  t246 = zext<?>(v10810)
  t247 = concat(0x0, (((~(v10827) & ~(v10831)) == 1) ? 0x1 : 0x0))
  t248 = concat(0x0, (((~(v10844) & ~(v10848)) == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v10852)
  t250 = zext<?>(v10863)
  t251 = zext<?>(v10871)
  t252 = zext<?>(v10880)
  t253 = zext<?>(v10889)
  t254 = (v10881 << 0x1e)
  t255 = (v10918 >> 0x3c)
  t256 = concat(0x0, extract<7:0>(v10920))
  t257 = concat(0x0, (((~(v10938) & ~(v10942)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v10946)
  t259 = concat(extract<63:8>(v10947), ((v10960 == 1) ? 0x1 : 0x0))
  t260 = concat(0x0, ((((~(v10827) & ~(v10831)) == 1) ? 0x1 : 0x0) & ((v10960 == 1) ? 0x1 : 0x0)))
  t261 = concat(0x0, (((((~(v10827) & ~(v10831)) == 1) ? 0x1 : 0x0) & ((v10960 == 1) ? 0x1 : 0x0)) | (((~(v10938) & ~(v10942)) == 1) ? 0x1 : 0x0)))
  t262 = concat(extract<63:8>(v10947), (((~(v10980) & ~(v10984)) == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v11005)
  t264 = zext<?>(v11014)
  t265 = concat(0xb55babc30d0dab, ((v11028 == 1) ? 0x1 : 0x0))
  t266 = concat(0x0, (extract<7:0>(v10920) + (((((~(v10827) & ~(v10831)) == 1) ? 0x1 : 0x0) & ((v10960 == 1) ? 0x1 : 0x0)) | (((~(v10938) & ~(v10942)) == 1) ? 0x1 : 0x0))))
  t267 = concat(0x0, ((((~(v10844) & ~(v10848)) == 1) ? 0x1 : 0x0) & ((v11028 == 1) ? 0x1 : 0x0)))
  t268 = concat(0x0, (((((~(v10844) & ~(v10848)) == 1) ? 0x1 : 0x0) & ((v11028 == 1) ? 0x1 : 0x0)) | (((~(v10980) & ~(v10984)) == 1) ? 0x1 : 0x0)))
  t269 = concat(0x0, ((((((~(v10844) & ~(v10848)) == 1) ? 0x1 : 0x0) & ((v11028 == 1) ? 0x1 : 0x0)) | (((~(v10980) & ~(v10984)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10920)))
  t270 = concat(0x0, ((extract<7:0>(v10920) + (((((~(v10827) & ~(v10831)) == 1) ? 0x1 : 0x0) & ((v10960 == 1) ? 0x1 : 0x0)) | (((~(v10938) & ~(v10942)) == 1) ? 0x1 : 0x0))) - ((((((~(v10844) & ~(v10848)) == 1) ? 0x1 : 0x0) & ((v11028 == 1) ? 0x1 : 0x0)) | (((~(v10980) & ~(v10984)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10920))))
  t271 = (v11078 & v10904)
  t272 = zext<?>(v11088)
  t273 = (v11089 << 0x3c)
  t274 = (v11080 | v11091)
  t275 = (v11194 - v11098)
  t276 = (v11210 - v11098)
  t277 = -(v11253)
  t278 = concat(extract<63:8>(v11242), 0x1)
  t279 = (v11397 * v11253)
  t280 = (v11253 + v11393)
  t281 = (v11399 - v11393)
  t282 = (v11444 + v11442)
  t283 = (v11454 - v11446)
  t284 = (v11476 - v11468)
  t285 = (v11486 + v11468)
  t286 = (v11521 + v11442)
  t287 = (v11585 + v11577)
  t288 = (v11770 + v10029)
  t289 = (v11954 * v11952)
  t290 = (v11960 >> 0x20)
  t291 = (v11969 >> 0x3c)
  t292 = (v11962 >> (zext<64>(extract<7:0>(v11971)) & 0x3f))
  t293 = (v11978 ^ v11956)
  t294 = (v11987 * v11952)
  t295 = (v11994 ^ v11948)
  t296 = (v11950 << 0x30)
  t297 = (v12005 | v11844)
  t298 = (v12019 * v11998)
  t299 = -(v12021)
  t300 = (v12037 * v11998)
  t301 = (v12043 ^ v11948)
  t302 = (v12045 ^ v12039)
  t303 = (v12059 * v11998)
  t304 = (v12065 - v12061)
  t305 = extract<63:56>(v2048)
  t306 = extract<55:48>(v2048)
  t307 = extract<47:40>(v2048)
  t308 = extract<39:32>(v2048)
  t309 = extract<31:24>(v2048)
  t310 = extract<23:16>(v2048)
  t311 = extract<15:8>(v2048)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2054)
  t320 = extract<55:48>(v2054)
  t321 = extract<47:40>(v2054)
  t322 = extract<39:32>(v2054)
  t323 = extract<31:24>(v2054)
  t324 = extract<23:16>(v2054)
  t325 = extract<15:8>(v2054)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2051)
  t341 = extract<55:48>(v2051)
  t342 = extract<47:40>(v2051)
  t343 = extract<39:32>(v2051)
  t344 = extract<31:24>(v2051)
  t345 = extract<23:16>(v2051)
  t346 = extract<15:8>(v2051)
  t347 = extract<63:56>(v2053)
  t348 = extract<55:48>(v2053)
  t349 = extract<47:40>(v2053)
  t350 = extract<39:32>(v2053)
  t351 = extract<31:24>(v2053)
  t352 = extract<23:16>(v2053)
  t353 = extract<15:8>(v2053)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2057)
  t362 = extract<55:48>(v2057)
  t363 = extract<47:40>(v2057)
  t364 = extract<39:32>(v2057)
  t365 = extract<31:24>(v2057)
  t366 = extract<23:16>(v2057)
  t367 = extract<15:8>(v2057)
  t368 = extract<63:56>(v2403)
  t369 = extract<55:48>(v2403)
  t370 = extract<47:40>(v2403)
  t371 = extract<39:32>(v2403)
  t372 = extract<31:24>(v2403)
  t373 = extract<23:16>(v2403)
  t374 = extract<15:8>(v2403)
  t375 = extract<63:56>(v2059)
  t376 = extract<55:48>(v2059)
  t377 = extract<47:40>(v2059)
  t378 = extract<39:32>(v2059)
  t379 = extract<31:24>(v2059)
  t380 = extract<23:16>(v2059)
  t381 = extract<15:8>(v2059)
  t382 = extract<63:56>(v2049)
  t383 = extract<55:48>(v2049)
  t384 = extract<47:40>(v2049)
  t385 = extract<39:32>(v2049)
  t386 = extract<31:24>(v2049)
  t387 = extract<23:16>(v2049)
  t388 = extract<15:8>(v2049)
  t389 = extract<63:56>(v3783)
  t390 = extract<55:48>(v3783)
  t391 = extract<47:40>(v3783)
  t392 = extract<39:32>(v3783)
  t393 = extract<31:24>(v3783)
  t394 = extract<23:16>(v3783)
  t395 = extract<15:8>(v3783)
  t396 = extract<63:56>(v3796)
  t397 = extract<55:48>(v3796)
  t398 = extract<47:40>(v3796)
  t399 = extract<39:32>(v3796)
  t400 = extract<31:24>(v3796)
  t401 = extract<23:16>(v3796)
  t402 = extract<15:8>(v3796)
  t403 = extract<63:56>(v3809)
  t404 = extract<55:48>(v3809)
  t405 = extract<47:40>(v3809)
  t406 = extract<39:32>(v3809)
  t407 = extract<31:24>(v3809)
  t408 = extract<23:16>(v3809)
  t409 = extract<15:8>(v3809)
  t410 = extract<63:56>(v3835)
  t411 = extract<55:48>(v3835)
  t412 = extract<47:40>(v3835)
  t413 = extract<39:32>(v3835)
  t414 = extract<31:24>(v3835)
  t415 = extract<23:16>(v3835)
  t416 = extract<15:8>(v3835)
  t417 = extract<63:56>(v3850)
  t418 = extract<55:48>(v3850)
  t419 = extract<47:40>(v3850)
  t420 = extract<39:32>(v3850)
  t421 = extract<31:24>(v3850)
  t422 = extract<23:16>(v3850)
  t423 = extract<15:8>(v3850)
  t424 = (v4433 - v4440)
  t425 = (extract<31:0>(v4471) & extract<31:0>(v4380))
  t426 = extract<63:56>(v4474)
  t427 = extract<55:48>(v4474)
  t428 = extract<47:40>(v4474)
  t429 = extract<39:32>(v4474)
  t430 = extract<31:24>(v4473)
  t431 = extract<23:16>(v4473)
  t432 = extract<15:8>(v4473)
  t433 = extract<63:56>(v5105)
  t434 = extract<55:48>(v5105)
  t435 = extract<47:40>(v5105)
  t436 = extract<39:32>(v5105)
  t437 = extract<31:24>(v5105)
  t438 = extract<23:16>(v5105)
  t439 = extract<15:8>(v5105)
  t440 = extract<63:56>(v5187)
  t441 = extract<55:48>(v5187)
  t442 = extract<47:40>(v5187)
  t443 = extract<39:32>(v5187)
  t444 = extract<31:24>(v5187)
  t445 = extract<23:16>(v5187)
  t446 = extract<15:8>(v5187)
  t447 = extract<63:56>(v5127)
  t448 = extract<55:48>(v5127)
  t449 = extract<47:40>(v5127)
  t450 = extract<39:32>(v5127)
  t451 = extract<31:24>(v5127)
  t452 = extract<23:16>(v5127)
  t453 = extract<15:8>(v5127)
  t454 = extract<63:56>(v5345)
  t455 = extract<55:48>(v5345)
  t456 = extract<47:40>(v5345)
  t457 = extract<39:32>(v5345)
  t458 = extract<31:24>(v5345)
  t459 = extract<23:16>(v5345)
  t460 = extract<15:8>(v5345)
  t461 = extract<31:0>(v5969)
  t462 = extract<63:56>(v6198)
  t463 = extract<55:48>(v6198)
  t464 = extract<47:40>(v6198)
  t465 = extract<39:32>(v6198)
  t466 = extract<31:24>(v6198)
  t467 = extract<23:16>(v6198)
  t468 = extract<15:8>(v6198)
  t469 = extract<63:56>(v6121)
  t470 = extract<55:48>(v6121)
  t471 = extract<47:40>(v6121)
  t472 = extract<39:32>(v6121)
  t473 = extract<31:24>(v6121)
  t474 = extract<23:16>(v6121)
  t475 = extract<15:8>(v6121)
  t476 = ((((v6171 == 0) ? 0x1 : 0x0) | 0x1) & 0x3b)
  t477 = zext<?>(v6251)
  t478 = extract<63:56>(v6266)
  t479 = extract<55:48>(v6266)
  t480 = extract<47:40>(v6266)
  t481 = extract<39:32>(v6266)
  t482 = extract<31:24>(v6266)
  t483 = extract<23:16>(v6266)
  t484 = extract<15:8>(v6266)
  t485 = extract<63:56>(v6331)
  t486 = extract<55:48>(v6331)
  t487 = extract<47:40>(v6331)
  t488 = extract<39:32>(v6331)
  t489 = extract<31:24>(v6331)
  t490 = extract<23:16>(v6331)
  t491 = extract<15:8>(v6331)
  t492 = extract<63:56>(v6542)
  t493 = extract<55:48>(v6542)
  t494 = extract<47:40>(v6542)
  t495 = extract<39:32>(v6542)
  t496 = extract<31:24>(v6542)
  t497 = extract<23:16>(v6542)
  t498 = extract<15:8>(v6542)
  t499 = extract<63:56>(v6577)
  t500 = extract<55:48>(v6577)
  t501 = extract<47:40>(v6577)
  t502 = extract<39:32>(v6577)
  t503 = extract<31:24>(v6577)
  t504 = extract<23:16>(v6577)
  t505 = extract<15:8>(v6577)
  t506 = extract<63:56>(v6727)
  t507 = extract<55:48>(v6727)
  t508 = extract<47:40>(v6727)
  t509 = extract<39:32>(v6727)
  t510 = extract<31:24>(v6727)
  t511 = extract<23:16>(v6727)
  t512 = extract<15:8>(v6727)
  t513 = extract<63:56>(v7117)
  t514 = extract<55:48>(v7117)
  t515 = extract<47:40>(v7117)
  t516 = extract<39:32>(v7117)
  t517 = extract<31:24>(v7117)
  t518 = extract<23:16>(v7117)
  t519 = extract<15:8>(v7117)
  t520 = extract<63:56>(v8392)
  t521 = extract<55:48>(v8392)
  t522 = extract<47:40>(v8392)
  t523 = extract<39:32>(v8392)
  t524 = extract<31:24>(v8392)
  t525 = extract<23:16>(v8392)
  t526 = extract<15:8>(v8392)
  t527 = extract<63:56>(v8405)
  t528 = extract<55:48>(v8405)
  t529 = extract<47:40>(v8405)
  t530 = extract<39:32>(v8405)
  t531 = extract<31:24>(v8405)
  t532 = extract<23:16>(v8405)
  t533 = extract<15:8>(v8405)
  t534 = extract<63:56>(v8418)
  t535 = extract<55:48>(v8418)
  t536 = extract<47:40>(v8418)
  t537 = extract<39:32>(v8418)
  t538 = extract<31:24>(v8418)
  t539 = extract<23:16>(v8418)
  t540 = extract<15:8>(v8418)
  t541 = extract<63:56>(v8431)
  t542 = extract<55:48>(v8431)
  t543 = extract<47:40>(v8431)
  t544 = extract<39:32>(v8431)
  t545 = extract<31:24>(v8431)
  t546 = extract<23:16>(v8431)
  t547 = extract<15:8>(v8431)
  t548 = extract<63:56>(v8444)
  t549 = extract<55:48>(v8444)
  t550 = extract<47:40>(v8444)
  t551 = extract<39:32>(v8444)
  t552 = extract<31:24>(v8444)
  t553 = extract<23:16>(v8444)
  t554 = extract<15:8>(v8444)
  t555 = extract<63:56>(v8457)
  t556 = extract<55:48>(v8457)
  t557 = extract<47:40>(v8457)
  t558 = extract<39:32>(v8457)
  t559 = extract<31:24>(v8457)
  t560 = extract<23:16>(v8457)
  t561 = extract<15:8>(v8457)
  t562 = extract<63:56>(v8470)
  t563 = extract<55:48>(v8470)
  t564 = extract<47:40>(v8470)
  t565 = extract<39:32>(v8470)
  t566 = extract<31:24>(v8470)
  t567 = extract<23:16>(v8470)
  t568 = extract<15:8>(v8470)
  t569 = extract<63:56>(v8483)
  t570 = extract<55:48>(v8483)
  t571 = extract<47:40>(v8483)
  t572 = extract<39:32>(v8483)
  t573 = extract<31:24>(v8483)
  t574 = extract<23:16>(v8483)
  t575 = extract<15:8>(v8483)
  t576 = extract<63:56>(v8496)
  t577 = extract<55:48>(v8496)
  t578 = extract<47:40>(v8496)
  t579 = extract<39:32>(v8496)
  t580 = extract<31:24>(v8496)
  t581 = extract<23:16>(v8496)
  t582 = extract<15:8>(v8496)
  t583 = extract<63:56>(v10029)
  t584 = extract<55:48>(v10029)
  t585 = extract<47:40>(v10029)
  t586 = extract<39:32>(v10029)
  t587 = extract<31:24>(v10029)
  t588 = extract<23:16>(v10029)
  t589 = extract<15:8>(v10029)
  t590 = extract<31:0>(v10098)
  t591 = (extract<31:0>(v10386) & 0x59e518a)
  t592 = (v10368 - v10361)
  t593 = (extract<31:0>(v10416) | v10393)
  t594 = (v10361 - v10330)
  t595 = (extract<31:0>(v10377) + zext<?>(v10428))
  t596 = (v10434 - v10418)
  t597 = (v10443 + 0xacf28c5)
  t598 = extract<31:0>(v10475)
  t599 = extract<63:56>(v10575)
  t600 = extract<55:48>(v10575)
  t601 = extract<47:40>(v10575)
  t602 = extract<39:32>(v10575)
  t603 = extract<31:24>(v10575)
  t604 = extract<23:16>(v10575)
  t605 = extract<15:8>(v10575)
  t606 = extract<31:0>(v10725)
  t607 = (v10735 & 0x3fffffff)
  t608 = extract<31:0>(v10800)
  t609 = -(v10767)
  t610 = (v10807 + extract<31:0>(v10833))
  t611 = (v10852 & 0x3fffffff)
  t612 = (v10852 - v10810)
  t613 = (v10871 - extract<31:0>(v10850))
  t614 = (0x3fffffff & v10880)
  t615 = -(v10863)
  t616 = (extract<31:0>(v10800) + extract<31:0>(v10833))
  t617 = (v10946 & 0x3fffffff)
  t618 = (v10889 - v10863)
  t619 = (v10810 + extract<31:0>(v10850))
  t620 = -(v11005)
  t621 = (v11014 & 0x3fffffff)
  t622 = ((extract<7:0>(v10920) + (((((~(v10827) & ~(v10831)) == 1) ? 0x1 : 0x0) & ((v10960 == 1) ? 0x1 : 0x0)) | (((~(v10938) & ~(v10942)) == 1) ? 0x1 : 0x0))) - ((((((~(v10844) & ~(v10848)) == 1) ? 0x1 : 0x0) & ((v11028 == 1) ? 0x1 : 0x0)) | (((~(v10980) & ~(v10984)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10920)))
  t623 = zext<?>(v11087)
  t624 = extract<63:56>(v11274)
  t625 = extract<55:48>(v11274)
  t626 = extract<47:40>(v11274)
  t627 = extract<39:32>(v11274)
  t628 = extract<31:24>(v11274)
  t629 = extract<23:16>(v11274)
  t630 = extract<15:8>(v11274)
  t631 = extract<63:56>(v10322)
  t632 = extract<55:48>(v10322)
  t633 = extract<47:40>(v10322)
  t634 = extract<39:32>(v10322)
  t635 = extract<31:24>(v10322)
  t636 = extract<23:16>(v10322)
  t637 = extract<15:8>(v10322)
  t638 = extract<63:56>(v11298)
  t639 = extract<55:48>(v11298)
  t640 = extract<47:40>(v11298)
  t641 = extract<39:32>(v11298)
  t642 = extract<31:24>(v11298)
  t643 = extract<23:16>(v11298)
  t644 = extract<15:8>(v11298)
  t645 = extract<63:56>(v11232)
  t646 = extract<55:48>(v11232)
  t647 = extract<47:40>(v11232)
  t648 = extract<39:32>(v11232)
  t649 = extract<31:24>(v11232)
  t650 = extract<23:16>(v11232)
  t651 = extract<15:8>(v11232)
  t652 = extract<63:56>(v11242)
  t653 = extract<55:48>(v11242)
  t654 = extract<47:40>(v11242)
  t655 = extract<39:32>(v11242)
  t656 = extract<31:24>(v11242)
  t657 = extract<23:16>(v11242)
  t658 = extract<15:8>(v11242)
  t659 = extract<63:56>(v11423)
  t660 = extract<55:48>(v11423)
  t661 = extract<47:40>(v11423)
  t662 = extract<39:32>(v11423)
  t663 = extract<31:24>(v11423)
  t664 = extract<23:16>(v11423)
  t665 = extract<15:8>(v11423)
  t666 = extract<63:56>(v11500)
  t667 = extract<55:48>(v11500)
  t668 = extract<47:40>(v11500)
  t669 = extract<39:32>(v11500)
  t670 = extract<31:24>(v11500)
  t671 = extract<23:16>(v11500)
  t672 = extract<15:8>(v11500)
  t673 = extract<63:56>(v11595)
  t674 = extract<55:48>(v11595)
  t675 = extract<47:40>(v11595)
  t676 = extract<39:32>(v11595)
  t677 = extract<31:24>(v11595)
  t678 = extract<23:16>(v11595)
  t679 = extract<15:8>(v11595)
  t680 = extract<63:56>(v11826)
  t681 = extract<55:48>(v11826)
  t682 = extract<47:40>(v11826)
  t683 = extract<39:32>(v11826)
  t684 = extract<31:24>(v11826)
  t685 = extract<23:16>(v11826)
  t686 = extract<15:8>(v11826)
  t687 = extract<63:56>(v11866)
  t688 = extract<55:48>(v11866)
  t689 = extract<47:40>(v11866)
  t690 = extract<39:32>(v11866)
  t691 = extract<31:24>(v11866)
  t692 = extract<23:16>(v11866)
  t693 = extract<15:8>(v11866)
  t694 = extract<63:56>(v11864)
  t695 = extract<55:48>(v11864)
  t696 = extract<47:40>(v11864)
  t697 = extract<39:32>(v11864)
  t698 = extract<31:24>(v11864)
  t699 = extract<23:16>(v11864)
  t700 = extract<15:8>(v11864)
  t701 = extract<7:0>(v12012)
  t702 = (0x2 * extract<7:0>(v12012))
  t703 = (0x3 * extract<7:0>(v12012))
  t704 = (0x4 * extract<7:0>(v12012))
  t705 = (0x5 * extract<7:0>(v12012))
  t706 = (0x6 * extract<7:0>(v12012))
  t707 = (0x7 * extract<7:0>(v12012))
  t708 = (0x8 * extract<7:0>(v12012))
  t709 = (0x9 * extract<7:0>(v12012))
  t710 = (0xa * extract<7:0>(v12012))
  t711 = (0xb * extract<7:0>(v12012))
  t712 = (0xc * extract<7:0>(v12012))
  t713 = (0xd * extract<7:0>(v12012))
  t714 = (0xe * extract<7:0>(v12012))
  t715 = (0xf * extract<7:0>(v12012))
  t716 = (0x10 * extract<7:0>(v12012))
  t717 = (0x11 * extract<7:0>(v12012))
  t718 = (0x12 * extract<7:0>(v12012))
  t719 = (0x13 * extract<7:0>(v12012))
  t720 = (0x14 * extract<7:0>(v12012))
  t721 = (0x15 * extract<7:0>(v12012))
  t722 = (0x16 * extract<7:0>(v12012))
  t723 = (0x17 * extract<7:0>(v12012))
  t724 = (0x18 * extract<7:0>(v12012))
  t725 = (0x19 * extract<7:0>(v12012))
  t726 = (0x1a * extract<7:0>(v12012))
  t727 = (0x1b * extract<7:0>(v12012))
  t728 = (0x1c * extract<7:0>(v12012))
  t729 = (0x1d * extract<7:0>(v12012))
  t730 = (0x1e * extract<7:0>(v12012))
  t731 = (0x1f * extract<7:0>(v12012))
  t732 = (0x20 * extract<7:0>(v12012))
  t733 = (0x21 * extract<7:0>(v12012))
  t734 = (0x22 * extract<7:0>(v12012))
  t735 = (0x23 * extract<7:0>(v12012))
  t736 = (0x24 * extract<7:0>(v12012))
  t737 = (0x25 * extract<7:0>(v12012))
  t738 = (0x26 * extract<7:0>(v12012))
  t739 = (0x27 * extract<7:0>(v12012))
  t740 = (0x28 * extract<7:0>(v12012))
  t741 = (0x29 * extract<7:0>(v12012))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14011b004: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14098ed6d: mov rbp, rsp
    rbp = v2783;

    // 0x14098ed77: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14098ed7f: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x14098eda5: mov r9, rcx
    r9 = v2827;

    // 0x14098edcf: mov rcx, r15
    rcx = v2865;

    // 0x14098ee00: seta bl
    rbx = t1;

    // 0x14098ee38: imul rax, rcx
    rax = v2885;

    // 0x14098ee88: add r10, rcx
    r10 = v3085;

    // 0x14098ee8b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14098ee9c: mov rcx, rax
    rcx = v3105;

    // 0x14098eeb0: mov rsi, r11
    rsi = v3143;

    // 0x14098eebe: mov r9, r14
    r9 = v3156;

    // 0x14098eed0: add r9, r12
    r9 = v3180;

    // 0x14098eed3: mov r13, r9
    r13 = v3184;

    // 0x14098eed6: add r9, rsi
    r9 = v3149;

    // 0x14098ef43: mov rax, qword ptr [rbp - 0x70]
    rax = v3105;

    // 0x14098ef5b: mov rax, r8
    rax = v3220;

    // 0x14098f022: mov rax, rcx
    rax = v3708;

    // 0x14098f047: add rax, rcx
    rax = v3748;

    // 0x14098f04a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x14098f04e: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x14098f055: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x14098f060: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x14098f068: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x14098f073: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x14098f081: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x14098f08f: mov r11, qword ptr [rcx + 0x158]
    r11 = v2059;

    // 0x14098f096: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x14098f0a4: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x14098f0ca: mov r12, qword ptr [rbp - 0x48]
    r12 = v2807;

    // 0x14098f0d1: mov rax, r15
    rax = v2865;

    // 0x14098f0e4: mov r9, qword ptr [rbp - 0x30]
    r9 = v2972;

    // 0x14098f0e8: imul rcx, r9
    rcx = v3912;

    // 0x14098f0ec: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2827;

    // 0x14098f103: mov rax, r15
    rax = v2865;

    // 0x14098f116: imul rcx, r9
    rcx = v3965;

    // 0x14098f12d: mov rax, r15
    rax = v2865;

    // 0x14098f140: imul rcx, r9
    rcx = v4014;

    // 0x14098f16e: imul rax, r9
    rax = v4072;

    // 0x14098f189: mov rdi, r11
    rdi = v3848;

    // 0x14098f18c: xor rdi, rax
    rdi = t2;

    // 0x14098f18f: imul rdi, rax
    rdi = t3;

    // 0x14098f193: mov rcx, rdi
    rcx = v4122;

    // 0x14098f196: shr rcx, 0x3c
    rcx = t4;

    // 0x14098f19a: mov r8, rdi
    r8 = v4122;

    // 0x14098f19d: shr r8, 0x20
    r8 = t5;

    // 0x14098f1a1: shr r8, cl
    r8 = t6;

    // 0x14098f1a4: xor r8, rdi
    r8 = t7;

    // 0x14098f1b1: mov r10, r11
    r10 = v3848;

    // 0x14098f1b4: mov r14, r11
    r14 = v3848;

    // 0x14098f1b7: xor r10, r9
    r10 = t8;

    // 0x14098f1ba: imul r10, r9
    r10 = t9;

    // 0x14098f1be: mov rcx, r10
    rcx = v4171;

    // 0x14098f1c1: shr rcx, 0x3c
    rcx = t10;

    // 0x14098f1c5: mov rdi, r10
    rdi = v4171;

    // 0x14098f1c8: shr rdi, 0x20
    rdi = t11;

    // 0x14098f1cc: shr rdi, cl
    rdi = t12;

    // 0x14098f1cf: imul r8, rax
    r8 = t13;

    // 0x14098f1d3: xor rdi, r10
    rdi = t14;

    // 0x14098f1d6: imul rdi, r9
    rdi = t15;

    // 0x14098f1da: xor r8, rdi
    r8 = t16;

    // 0x14098f1e7: mov r10, r11
    r10 = v3848;

    // 0x14098f1ea: xor r10, r9
    r10 = t17;

    // 0x14098f1ed: imul r10, r9
    r10 = t18;

    // 0x14098f1f1: mov rcx, r10
    rcx = v4233;

    // 0x14098f1f4: shr rcx, 0x3c
    rcx = t19;

    // 0x14098f1f8: mov r11, r10
    r11 = v4233;

    // 0x14098f1fb: shr r11, 0x20
    r11 = t20;

    // 0x14098f1ff: shr r11, cl
    r11 = t21;

    // 0x14098f20c: add rax, r8
    rax = t22;

    // 0x14098f20f: xor r11, r10
    r11 = t23;

    // 0x14098f212: imul r11, r9
    r11 = t24;

    // 0x14098f216: xor r11, rdi
    r11 = t25;

    // 0x14098f223: xor r8, r11
    r8 = t26;

    // 0x14098f230: mov r10, r14
    r10 = v4162;

    // 0x14098f233: xor r10, r9
    r10 = t27;

    // 0x14098f236: imul r10, r9
    r10 = t28;

    // 0x14098f23a: mov rcx, r10
    rcx = v4310;

    // 0x14098f23d: shr rcx, 0x3c
    rcx = t29;

    // 0x14098f241: mov r11, r10
    r11 = v4310;

    // 0x14098f244: shr r11, 0x20
    r11 = t30;

    // 0x14098f248: shr r11, cl
    r11 = t31;

    // 0x14098f24b: xor r11, r10
    r11 = t32;

    // 0x14098f24e: imul r11, r9
    r11 = t33;

    // 0x14098f252: xor r11, rdi
    r11 = t34;

    // 0x14098f25f: xor rcx, r11
    rcx = t35;

    // 0x14098f264: or rcx, r8
    rcx = t36;

    // 0x14098f267: sete bl
    rbx = t37;

    // 0x14098f274: mov r9, r14
    r9 = v4162;

    // 0x14098f277: xor r9, r8
    r9 = t38;

    // 0x14098f27a: imul r9, r8
    r9 = t39;

    // 0x14098f27e: mov rcx, r9
    rcx = v4393;

    // 0x14098f281: shr rcx, 0x3c
    rcx = t40;

    // 0x14098f285: mov r10, r9
    r10 = v4393;

    // 0x14098f288: shr r10, 0x20
    r10 = t41;

    // 0x14098f28c: shr r10, cl
    r10 = t42;

    // 0x14098f28f: xor r10, r9
    r10 = t43;

    // 0x14098f292: imul r10, r8
    r10 = t44;

    // 0x14098f296: xor r10, rdi
    r10 = t45;

    // 0x14098f2b0: mov rcx, qword ptr [rcx + rdx]
    rcx = v3760;

    // 0x14098f2c5: mov r11, qword ptr [rcx + rsi]
    r11 = v3760;

    // 0x14098f2ce: sete cl
    rcx = t46;

    // 0x14098f2d1: and ecx, ebx
    rcx = t47;

    // 0x14098f2d3: mov r10, rcx
    r10 = v4474;

    // 0x14098f2e4: mov rdx, r11
    rdx = v4467;

    // 0x14098f2ee: mov rcx, rdx
    rcx = v4505;

    // 0x14098f2f5: mov rsi, rdx
    rsi = v4505;

    // 0x14098f30c: mov r9, r11
    r9 = v4467;

    // 0x14098f316: mov rcx, r9
    rcx = v4552;

    // 0x14098f31d: mov rdx, r9
    rdx = v4552;

    // 0x14098f324: shr rdx, cl
    rdx = v4567;

    // 0x14098f33f: mov r8, r11
    r8 = v4467;

    // 0x14098f349: mov rcx, r8
    rcx = v4614;

    // 0x14098f350: mov r9, r8
    r9 = v4614;

    // 0x14098f367: mov rbx, rcx
    rbx = v4645;

    // 0x14098f38c: imul rax, r10
    rax = t48;

    // 0x14098f390: mov r15, r12
    r15 = v3891;

    // 0x14098f3ae: sub rsi, rax
    rsi = t49;

    // 0x14098f3b5: mov rcx, rbx
    rcx = v4652;

    // 0x14098f3c8: mov r8, r11
    r8 = v4467;

    // 0x14098f3d9: mov rcx, r8
    rcx = v4778;

    // 0x14098f3e0: mov r9, r8
    r9 = v4778;

    // 0x14098f413: mov r9, rcx
    r9 = v4861;

    // 0x14098f420: mov r8, r11
    r8 = v4467;

    // 0x14098f42a: mov rcx, r8
    rcx = v4876;

    // 0x14098f431: mov r10, r8
    r10 = v4876;

    // 0x14098f456: add rsi, rax
    rsi = v4703;

    // 0x14098f459: mov rax, r10
    rax = v4936;

    // 0x14098f45c: sub rax, rsi
    rax = t50;

    // 0x14098f469: add r12, rax
    r12 = t51;

    // 0x14098f470: add r12, rsi
    r12 = v4954;

    // 0x14098f47d: mov rdi, r14
    rdi = v4162;

    // 0x14098f480: xor rdi, rsi
    rdi = t52;

    // 0x14098f483: imul rdi, rsi
    rdi = t53;

    // 0x14098f487: mov rcx, rdi
    rcx = v5005;

    // 0x14098f48a: shr rcx, 0x3c
    rcx = t54;

    // 0x14098f48e: mov rdx, rdi
    rdx = v5005;

    // 0x14098f491: shr rdx, 0x20
    rdx = t55;

    // 0x14098f495: shr rdx, cl
    rdx = t56;

    // 0x14098f4a2: mov r9, r14
    r9 = v4162;

    // 0x14098f4a5: xor r9, r8
    r9 = t57;

    // 0x14098f4a8: imul r9, r8
    r9 = t58;

    // 0x14098f4ac: mov rcx, r9
    rcx = v5045;

    // 0x14098f4af: shr rcx, 0x3c
    rcx = t59;

    // 0x14098f4b3: mov rax, r9
    rax = v5045;

    // 0x14098f4b6: shr rax, 0x20
    rax = t60;

    // 0x14098f4ba: shr rax, cl
    rax = t61;

    // 0x14098f4bd: xor rdx, rdi
    rdx = t62;

    // 0x14098f4c0: imul rdx, rsi
    rdx = t63;

    // 0x14098f4c4: xor rax, r9
    rax = t64;

    // 0x14098f4c7: imul rax, r8
    rax = t65;

    // 0x14098f4cb: xor rdx, rax
    rdx = t66;

    // 0x14098f4d8: xor rcx, rdx
    rcx = t67;

    // 0x14098f4db: mov r8, rcx
    r8 = v5105;

    // 0x14098f4ef: mov r9, r14
    r9 = v4162;

    // 0x14098f4f2: mov rsi, r14
    rsi = v4162;

    // 0x14098f4f5: xor rsi, rdx
    rsi = t68;

    // 0x14098f4f8: imul rsi, rdx
    rsi = t69;

    // 0x14098f4fc: mov rcx, rsi
    rcx = v5138;

    // 0x14098f4ff: shr rcx, 0x3c
    rcx = t70;

    // 0x14098f503: mov rdi, rsi
    rdi = v5138;

    // 0x14098f506: shr rdi, 0x20
    rdi = t71;

    // 0x14098f50a: shr rdi, cl
    rdi = t72;

    // 0x14098f50d: xor rdi, rsi
    rdi = t73;

    // 0x14098f510: imul rdi, rdx
    rdi = t74;

    // 0x14098f514: xor rdi, rax
    rdi = t75;

    // 0x14098f521: xor rsi, rdi
    rsi = t76;

    // 0x14098f52b: mov rdx, r15
    rdx = v4707;

    // 0x14098f538: mov dil, byte ptr [rbp - 0x28]
    rdi = t77;

    // 0x14098f549: sub r14, r12
    r14 = t78;

    // 0x14098f554: mov rcx, r8
    rcx = v5112;

    // 0x14098f557: or rcx, rsi
    rcx = t79;

    // 0x14098f55a: sete dl
    rdx = t80;

    // 0x14098f567: mov r8, r9
    r8 = v5127;

    // 0x14098f56a: mov r10, r9
    r10 = v5127;

    // 0x14098f574: xor r8, rsi
    r8 = t81;

    // 0x14098f577: imul r8, rsi
    r8 = t82;

    // 0x14098f57b: mov rcx, r8
    rcx = v5282;

    // 0x14098f57e: shr rcx, 0x3c
    rcx = t83;

    // 0x14098f582: mov r9, r8
    r9 = v5282;

    // 0x14098f585: shr r9, 0x20
    r9 = t84;

    // 0x14098f589: shr r9, cl
    r9 = t85;

    // 0x14098f58c: xor r9, r8
    r9 = t86;

    // 0x14098f58f: imul r9, rsi
    r9 = t87;

    // 0x14098f596: xor r9, rax
    r9 = t88;

    // 0x14098f5a6: xor rsi, r9
    rsi = t89;

    // 0x14098f5ad: sete r13b
    r13 = t90;

    // 0x14098f5bb: mov r8, r10
    r8 = v5262;

    // 0x14098f5be: xor r8, rsi
    r8 = t91;

    // 0x14098f5c1: imul r8, rsi
    r8 = t92;

    // 0x14098f5c5: mov rcx, r8
    rcx = v5376;

    // 0x14098f5c8: shr rcx, 0x3c
    rcx = t93;

    // 0x14098f5cc: mov r15, r8
    r15 = v5376;

    // 0x14098f5cf: shr r15, 0x20
    r15 = t94;

    // 0x14098f5d3: shr r15, cl
    r15 = t95;

    // 0x14098f5dc: xor r15, r8
    r15 = t96;

    // 0x14098f5df: imul r15, rsi
    r15 = t97;

    // 0x14098f5e3: xor r15, rax
    r15 = t98;

    // 0x14098f5e6: sub r15, r12
    r15 = t99;

    // 0x14098f5e9: sub r15, r14
    r15 = v5432;

    // 0x14098f5f6: add rbx, r15
    rbx = t100;

    // 0x14098f603: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3809;

    // 0x14098f607: mov r8, rdi
    r8 = v5460;

    // 0x14098f60a: xor r8, r10
    r8 = t101;

    // 0x14098f60d: imul r8, r10
    r8 = t102;

    // 0x14098f611: mov rcx, r8
    rcx = v5471;

    // 0x14098f614: shr rcx, 0x3c
    rcx = t103;

    // 0x14098f618: mov rsi, r8
    rsi = v5471;

    // 0x14098f61b: shr rsi, 0x20
    rsi = t104;

    // 0x14098f61f: shr rsi, cl
    rsi = t105;

    // 0x14098f62c: mov rax, rdi
    rax = v5460;

    // 0x14098f62f: xor rax, r15
    rax = t106;

    // 0x14098f632: imul rax, r15
    rax = t107;

    // 0x14098f636: mov rcx, rax
    rcx = v5511;

    // 0x14098f639: shr rcx, 0x3c
    rcx = t108;

    // 0x14098f63d: mov rdx, rax
    rdx = v5511;

    // 0x14098f640: shr rdx, 0x20
    rdx = t109;

    // 0x14098f644: shr rdx, cl
    rdx = t110;

    // 0x14098f647: xor rsi, r8
    rsi = t111;

    // 0x14098f64a: imul rsi, r10
    rsi = t112;

    // 0x14098f64e: xor rdx, rax
    rdx = t113;

    // 0x14098f651: imul rdx, r15
    rdx = t114;

    // 0x14098f655: xor rsi, rdx
    rsi = t115;

    // 0x14098f662: xor rax, rsi
    rax = t116;

    // 0x14098f66f: mov r8, rdi
    r8 = v5460;

    // 0x14098f672: xor r8, rsi
    r8 = t117;

    // 0x14098f675: imul r8, rsi
    r8 = t118;

    // 0x14098f679: mov rcx, r8
    rcx = v5589;

    // 0x14098f67c: shr rcx, 0x3c
    rcx = t119;

    // 0x14098f680: mov r10, r8
    r10 = v5589;

    // 0x14098f683: shr r10, 0x20
    r10 = t120;

    // 0x14098f687: shr r10, cl
    r10 = t121;

    // 0x14098f68a: xor r10, r8
    r10 = t122;

    // 0x14098f68d: imul r10, rsi
    r10 = t123;

    // 0x14098f691: xor r10, rdx
    r10 = t124;

    // 0x14098f69e: xor r8, r10
    r8 = t125;

    // 0x14098f6ab: mov r10, rdi
    r10 = v5460;

    // 0x14098f6ae: xor r10, rsi
    r10 = t126;

    // 0x14098f6b1: imul r10, rsi
    r10 = t127;

    // 0x14098f6b5: mov rcx, r10
    rcx = v5656;

    // 0x14098f6b8: shr rcx, 0x3c
    rcx = t128;

    // 0x14098f6bc: mov r15, r10
    r15 = v5656;

    // 0x14098f6bf: shr r15, 0x20
    r15 = t129;

    // 0x14098f6c3: shr r15, cl
    r15 = t130;

    // 0x14098f6c6: or r8, rax
    r8 = t131;

    // 0x14098f6c9: xor r15, r10
    r15 = t132;

    // 0x14098f6cc: imul r15, rsi
    r15 = t133;

    // 0x14098f6d0: xor r15, rdx
    r15 = t134;

    // 0x14098f6dd: xor rcx, r15
    rcx = t135;

    // 0x14098f6e8: mov r9, qword ptr [rbp - 0x10]
    r9 = v3006;

    // 0x14098f6f7: add rsi, r12
    rsi = v4986;

    // 0x14098f704: sub rax, rsi
    rax = t136;

    // 0x14098f716: or rcx, r8
    rcx = t137;

    // 0x14098f71e: sete cl
    rcx = t138;

    // 0x14098f724: mov r9, rcx
    r9 = v5793;

    // 0x14098f731: xor rdi, r10
    rdi = t139;

    // 0x14098f734: imul rdi, r10
    rdi = t140;

    // 0x14098f738: mov rcx, rdi
    rcx = v5811;

    // 0x14098f73b: shr rcx, 0x3c
    rcx = t141;

    // 0x14098f73f: mov r15, rdi
    r15 = v5811;

    // 0x14098f742: shr r15, 0x20
    r15 = t142;

    // 0x14098f746: shr r15, cl
    r15 = t143;

    // 0x14098f749: xor r15, rdi
    r15 = t144;

    // 0x14098f74c: imul r15, r10
    r15 = t145;

    // 0x14098f750: xor r15, rdx
    r15 = t146;

    // 0x14098f753: mov rcx, r15
    rcx = v5851;

    // 0x14098f756: sub rcx, r12
    rcx = t147;

    // 0x14098f759: sub rcx, r14
    rcx = v5860;

    // 0x14098f75c: sub rcx, rbx
    rcx = v5868;

    // 0x14098f75f: sub rcx, rax
    rcx = v5876;

    // 0x14098f76c: add rdx, rcx
    rdx = t148;

    // 0x14098f76f: add rsi, qword ptr [rbp - 0x68]
    rsi = t149;

    // 0x14098f773: add rsi, rax
    rsi = v5902;

    // 0x14098f77a: add rsi, rdx
    rsi = v5910;

    // 0x14098f77d: mov r8, qword ptr [rbp - 0x90]
    r8 = v4843;

    // 0x14098f799: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3783;

    // 0x14098f7a0: imul rdx, rdi
    rdx = t150;

    // 0x14098f7a4: or r13, r11
    r13 = v5241;

    // 0x14098f7a7: mov r14, r13
    r14 = v5949;

    // 0x14098f7ae: mov cl, byte ptr [rbp - 0x40]
    rcx = t151;

    // 0x14098f7b1: mov ebx, ecx
    rbx = t152;

    // 0x14098f7b7: or bl, r10b
    rbx = t153;

    // 0x14098f7d0: or r13, r14
    r13 = v6006;

    // 0x14098f7d3: mov r8, r13
    r8 = v6019;

    // 0x14098f7d6: imul r8, rdi
    r8 = v5943;

    // 0x14098f7e8: imul rbx, r8
    rbx = t154;

    // 0x14098f7ec: add rbx, rdx
    rbx = t155;

    // 0x14098f7ef: imul rdi, rcx
    rdi = t156;

    // 0x14098f7f3: imul r8, rax
    r8 = t157;

    // 0x14098f7f7: add r8, rdi
    r8 = t158;

    // 0x14098f804: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3796;

    // 0x14098f808: imul rax, rdi
    rax = t159;

    // 0x14098f80c: add rax, r8
    rax = t160;

    // 0x14098f80f: lea rdx, [r8 + rdi]
    rdx = t161;

    // 0x14098f813: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5765;

    // 0x14098f81e: sub rax, rdx
    rax = v6072;

    // 0x14098f821: add rdx, rbx
    rdx = v6040;

    // 0x14098f824: mov r14, r9
    r14 = v5800;

    // 0x14098f82f: add rdx, rax
    rdx = v6096;

    // 0x14098f832: mov rax, qword ptr [rbp - 0x28]
    rax = v5345;

    // 0x14098f836: or rax, qword ptr [rbp - 0x98]
    rax = t162;

    // 0x14098f83d: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3863;

    // 0x14098f844: sub rdi, r9
    rdi = t163;

    // 0x14098f847: or r14, rcx
    r14 = v6082;

    // 0x14098f84a: mov rbx, rcx
    rbx = v6082;

    // 0x14098f853: or rax, qword ptr [rbp - 0xa0]
    rax = t164;

    // 0x14098f864: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4034;

    // 0x14098f86b: mov r12, qword ptr [rax + r8]
    r12 = v3760;

    // 0x14098f879: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4092;

    // 0x14098f880: mov rax, qword ptr [rax + r8]
    rax = v3760;

    // 0x14098f892: lea rax, [rax + rsi + 0x85bb7]
    rax = t165;

    // 0x14098f89e: mov r8, qword ptr [rbp - 0x60]
    r8 = v2673;

    // 0x14098f8a9: setne dl
    rdx = t166;

    // 0x14098f8ac: or dl, cl
    rdx = t167;

    // 0x14098f8ae: and dl, r10b
    rdx = t168;

    // 0x14098f8b1: movzx edx, dl
    rdx = t169;

    // 0x14098f8b4: or rdx, r14
    rdx = v6253;

    // 0x14098f8b7: imul rdx, rdi
    rdx = t170;

    // 0x14098f8bb: add rdx, r9
    rdx = t171;

    // 0x14098f8c2: or r11, rbx
    r11 = v6155;

    // 0x14098f8c5: or r11, qword ptr [rbp - 0x80]
    r11 = v5407;

    // 0x14098f8c9: or r11, qword ptr [rbp - 0x18]
    r11 = v6006;

    // 0x14098f8cd: mov rax, qword ptr [rbp - 0x50]
    rax = v3809;

    // 0x14098f8d1: sub rax, r12
    rax = t172;

    // 0x14098f8d4: mov rdx, r11
    rdx = v6299;

    // 0x14098f8d7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5800;

    // 0x14098f8db: or rdx, rcx
    rdx = v6316;

    // 0x14098f8de: imul rax, rdx
    rax = v6308;

    // 0x14098f8e2: add rax, r12
    rax = t173;

    // 0x14098f8ec: mov r9, qword ptr [rbp - 0x118]
    r9 = v2805;

    // 0x14098f8f3: imul r11, r9
    r11 = v6350;

    // 0x14098f909: mov r10, rsi
    r10 = v6362;

    // 0x14098f92f: mov r12, rcx
    r12 = v6318;

    // 0x14098f932: add r11, r10
    r11 = v6370;

    // 0x14098f94a: mov rax, qword ptr [rbp - 0x70]
    rax = v3105;

    // 0x14098f952: mov r11, r13
    r11 = v6019;

    // 0x14098f96b: add rsi, r10
    rsi = v6423;

    // 0x14098f976: add r11, rax
    r11 = v6449;

    // 0x14098f983: mov rax, qword ptr [rbp - 0x100]
    rax = v3708;

    // 0x14098f98e: lea r10, [rax + r11]
    r10 = v6467;

    // 0x14098f992: add rdi, r11
    rdi = v6469;

    // 0x14098f999: add rsi, r10
    rsi = v6483;

    // 0x14098f99c: sub rdi, r10
    rdi = v6475;

    // 0x14098f9a3: add rdi, rsi
    rdi = v6487;

    // 0x14098f9ad: mov rax, qword ptr [rbp - 0xf8]
    rax = v3835;

    // 0x14098f9b4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4452;

    // 0x14098f9bb: sub rax, rcx
    rax = t174;

    // 0x14098f9be: imul rax, rdx
    rax = v6530;

    // 0x14098f9c2: add rax, rcx
    rax = t175;

    // 0x14098f9cc: mov rax, qword ptr [rbp - 0xa8]
    rax = v5127;

    // 0x14098f9d3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4467;

    // 0x14098f9da: sub rax, rcx
    rax = t176;

    // 0x14098f9dd: imul rax, rdx
    rax = v6565;

    // 0x14098f9e1: add rax, rcx
    rax = t177;

    // 0x14098f9f9: mov rax, qword ptr [rbp - 0x108]
    rax = v3850;

    // 0x14098fa00: imul rdi, rax
    rdi = t178;

    // 0x14098fa04: imul r13, rax
    r13 = v6600;

    // 0x14098fa16: imul rdx, r13
    rdx = t179;

    // 0x14098fa1a: add rdx, rdi
    rdx = t180;

    // 0x14098fa1d: imul rax, r10
    rax = t181;

    // 0x14098fa21: imul r13, rsi
    r13 = t182;

    // 0x14098fa25: add r13, rax
    r13 = t183;

    // 0x14098fa32: mov r11, qword ptr [rbp - 0x48]
    r11 = v2807;

    // 0x14098fa57: add rdi, r13
    rdi = t184;

    // 0x14098fa5a: add rsi, r13
    rsi = t185;

    // 0x14098fa61: sub rsi, rdi
    rsi = v6685;

    // 0x14098fa6e: add r10, rsi
    r10 = t186;

    // 0x14098fa71: add rdi, rdx
    rdi = v6618;

    // 0x14098fa78: add rdi, r10
    rdi = v6715;

    // 0x14098fa82: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3770;

    // 0x14098fa86: mov rax, qword ptr [rbp - 0x38]
    rax = v6183;

    // 0x14098fa9a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4713;

    // 0x14098faa1: mov rax, qword ptr [rbp - 0xc0]
    rax = v4907;

    // 0x14098faa8: or r9, rax
    r9 = v6770;

    // 0x14098faaf: add rdx, rcx
    rdx = v6746;

    // 0x14098fad0: add rdi, rsi
    rdi = v6803;

    // 0x14098fae7: add r15, rcx
    r15 = t187;

    // 0x14098faea: sub r15, rdx
    r15 = t188;

    // 0x14098faf7: add rsi, r15
    rsi = t189;

    // 0x14098fb0b: add rdi, rsi
    rdi = v6871;

    // 0x14098fb27: mov rax, qword ptr [rbp - 0x110]
    rax = v3822;

    // 0x14098fb3e: add rsi, rdx
    rsi = v6928;

    // 0x14098fb52: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4474;

    // 0x14098fb56: imul rdx, rcx
    rdx = t190;

    // 0x14098fb64: imul rsi, rcx
    rsi = t191;

    // 0x14098fb72: add rdi, rsi
    rdi = t192;

    // 0x14098fb79: sub rsi, rdi
    rsi = v6965;

    // 0x14098fb86: add r9, rsi
    r9 = t193;

    // 0x14098fb8e: sub rsi, r9
    rsi = v6983;

    // 0x14098fb9b: add rcx, rsi
    rcx = t194;

    // 0x14098fba2: sub rsi, rcx
    rsi = v7005;

    // 0x14098fbaf: add rsi, r11
    rsi = t195;

    // 0x14098fbb6: add rdx, rax
    rdx = t196;

    // 0x14098fbb9: add rdx, rdi
    rdx = v7049;

    // 0x14098fbbc: add rdx, r9
    rdx = v7057;

    // 0x14098fbbf: add rdx, rcx
    rdx = v7065;

    // 0x14098fbc2: add rdx, rsi
    rdx = v7073;

    // 0x14098fbcf: add rcx, rdx
    rcx = t197;

    // 0x14098fbd2: add rcx, qword ptr [rbp - 0x40]
    rcx = t198;

    // 0x14098fbd6: mov r12, r8
    r12 = v6211;

    // 0x14098fbe0: pop rbp
    rbp = v2057;

    // 0x141cc5ad0: mov rbp, rsp
    rbp = v7122;

    // 0x141cc5ade: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v6398;

    // 0x141cc5ae6: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141cc5aee: mov r9, qword ptr [r12 + 0x198]
    r9 = v6815;

    // 0x141cc5b0a: mov rax, rcx
    rax = v7170;

    // 0x141cc5b10: mov rdx, rax
    rdx = v7174;

    // 0x141cc5b6b: add r10, rsi
    r10 = v7269;

    // 0x141cc5b7e: mov r8, rdi
    r8 = v7157;

    // 0x141cc5b81: mov rdi, rcx
    rdi = v7170;

    // 0x141cc5b98: add r15, rsi
    r15 = v7294;

    // 0x141cc5bcd: mov rsi, rbx
    rsi = v7155;

    // 0x141cc5bea: mov rdi, r8
    rdi = v7302;

    // 0x141cc5bed: mov r13, r8
    r13 = v7302;

    // 0x141cc5c0a: imul rdx, r11
    rdx = v7409;

    // 0x141cc5c1e: imul rsi, r12
    rsi = v7471;

    // 0x141cc5c4f: imul rdi, r11
    rdi = v7519;

    // 0x141cc5c73: imul rdx, r12
    rdx = v7558;

    // 0x141cc5c9c: add rdi, rcx
    rdi = v7615;

    // 0x141cc5cbb: mov rax, qword ptr [rbp - 0x40]
    rax = v7107;

    // 0x141cc5cbf: mov rax, qword ptr [rax + 0xf0]
    rax = v6507;

    // 0x141cc5cd4: mov rcx, rax
    rcx = v7692;

    // 0x141cc5ceb: mov rdi, rax
    rdi = v7725;

    // 0x141cc5cee: mov r8, rdx
    r8 = v7726;

    // 0x141cc5cfb: mov rax, rcx
    rax = v7709;

    // 0x141cc5d01: add rax, rdi
    rax = v7730;

    // 0x141cc5d11: add r8, r8
    r8 = v7761;

    // 0x141cc5d19: lea rcx, [rax + rdi]
    rcx = v7776;

    // 0x141cc5d1d: mov r14, rcx
    r14 = v7778;

    // 0x141cc5d20: sub rcx, r8
    rcx = v7778;

    // 0x141cc5d26: mov r8, rax
    r8 = v7743;

    // 0x141cc5d7b: mov rax, r13
    rax = v7419;

    // 0x141cc5d9b: imul rcx, r11
    rcx = v7951;

    // 0x141cc5daf: imul rdi, r12
    rdi = v7990;

    // 0x141cc5dca: mov r12, qword ptr [rbp - 0x58]
    r12 = v7692;

    // 0x141cc5dce: mov rdx, r12
    rdx = v8031;

    // 0x141cc5dd1: xor rdx, rax
    rdx = v8029;

    // 0x141cc5dd8: mov rcx, rdx
    rcx = v8042;

    // 0x141cc5ddf: mov rdi, rdx
    rdi = v8042;

    // 0x141cc5dec: mov r14, rdi
    r14 = v8071;

    // 0x141cc5df9: mov r8, r12
    r8 = v8031;

    // 0x141cc5dfc: mov r13, r12
    r13 = v8031;

    // 0x141cc5dff: xor r8, rdi
    r8 = v8080;

    // 0x141cc5e06: mov rcx, r8
    rcx = v8093;

    // 0x141cc5e0d: mov rdx, r8
    rdx = v8093;

    // 0x141cc5e2c: mov rdi, r12
    rdi = v8031;

    // 0x141cc5e2f: xor rdi, rax
    rdi = v8137;

    // 0x141cc5e36: mov rcx, rdi
    rcx = v8148;

    // 0x141cc5e3d: mov rbx, rdi
    rbx = v8148;

    // 0x141cc5e68: mov rdi, r12
    rdi = v8031;

    // 0x141cc5e6b: xor rdi, rax
    rdi = v8204;

    // 0x141cc5e72: mov rcx, rdi
    rcx = v8215;

    // 0x141cc5e79: mov rbx, rdi
    rbx = v8215;

    // 0x141cc5ec4: mov rbx, r12
    rbx = v8031;

    // 0x141cc5ec7: xor rbx, r8
    rbx = v8315;

    // 0x141cc5ece: mov rcx, rbx
    rcx = v8326;

    // 0x141cc5ed5: mov r14, rbx
    r14 = v8326;

    // 0x141cc5ef8: mov r8, qword ptr [rbp - 0x40]
    r8 = v7107;

    // 0x141cc5efc: mov rcx, qword ptr [r8]
    rcx = v6198;

    // 0x141cc5f06: mov rcx, qword ptr [r8 + 8]
    rcx = v6121;

    // 0x141cc5f0e: mov rcx, qword ptr [r8 + 0x30]
    rcx = v2050;

    // 0x141cc5f16: mov rcx, qword ptr [r8 + 0x50]
    rcx = v6266;

    // 0x141cc5f1e: mov rcx, qword ptr [r8 + 0x88]
    rcx = v6331;

    // 0x141cc5f29: mov rcx, qword ptr [r8 + 0xe8]
    rcx = v2051;

    // 0x141cc5f37: mov rcx, qword ptr [r8 + 0x150]
    rcx = v6542;

    // 0x141cc5f45: mov rcx, qword ptr [r8 + 0x158]
    rcx = v6577;

    // 0x141cc5f50: mov rcx, qword ptr [r8 + 0x170]
    rcx = v6727;

    // 0x141cc5f88: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7659;

    // 0x141cc5f93: mov r10, rdx
    r10 = v8543;

    // 0x141cc5fa0: mov r8, r14
    r8 = v8541;

    // 0x141cc5fa3: xor r8, rdx
    r8 = v8547;

    // 0x141cc5faa: mov rcx, r8
    rcx = v8558;

    // 0x141cc5fb1: mov rsi, r8
    rsi = v8558;

    // 0x141cc5fd3: mov r8, r14
    r8 = v8541;

    // 0x141cc5fd6: mov r15, r14
    r15 = v8541;

    // 0x141cc5fd9: xor r8, rdi
    r8 = v8616;

    // 0x141cc5fe0: mov rcx, r8
    rcx = v8629;

    // 0x141cc5fe7: mov rdx, r8
    rdx = v8629;

    // 0x141cc6008: mov r14, rcx
    r14 = v8678;

    // 0x141cc601c: mov rdi, r15
    rdi = v8620;

    // 0x141cc601f: xor rdi, rsi
    rdi = v8698;

    // 0x141cc6026: mov rcx, rdi
    rcx = v8709;

    // 0x141cc602d: mov r8, rdi
    r8 = v8709;

    // 0x141cc6059: mov rsi, r9
    rsi = v7159;

    // 0x141cc6066: mov rbx, r9
    rbx = v7159;

    // 0x141cc607a: sub rsi, rax
    rsi = v8817;

    // 0x141cc607d: imul rsi, rcx
    rsi = v8819;

    // 0x141cc6081: mov rcx, r14
    rcx = v8685;

    // 0x141cc6095: mov r10, r15
    r10 = v8620;

    // 0x141cc6098: xor r10, r8
    r10 = v8842;

    // 0x141cc609f: mov rcx, r10
    rcx = v8853;

    // 0x141cc60a6: mov r14, r10
    r14 = v8853;

    // 0x141cc60e0: mov r10, rdi
    r10 = v8933;

    // 0x141cc60f1: mov r8, r15
    r8 = v8620;

    // 0x141cc60f4: xor r8, rdi
    r8 = v8953;

    // 0x141cc60fb: mov rcx, r8
    rcx = v8964;

    // 0x141cc6102: mov r11, r8
    r11 = v8964;

    // 0x141cc611d: add rsi, rax
    rsi = v8827;

    // 0x141cc6120: mov rax, r11
    rax = v9004;

    // 0x141cc6141: mov r8, r15
    r8 = v8620;

    // 0x141cc6144: xor r8, rdx
    r8 = v9054;

    // 0x141cc614b: mov rcx, r8
    rcx = v9065;

    // 0x141cc6152: mov rax, r8
    rax = v9065;

    // 0x141cc615c: add r9, rsi
    r9 = v9022;

    // 0x141cc6170: mov rsi, r15
    rsi = v8620;

    // 0x141cc6173: xor rsi, rdx
    rsi = v9113;

    // 0x141cc617a: mov rcx, rsi
    rcx = v9124;

    // 0x141cc6181: mov r8, rsi
    r8 = v9124;

    // 0x141cc61a2: mov rdi, rcx
    rdi = v9173;

    // 0x141cc61b6: mov rsi, r15
    rsi = v8620;

    // 0x141cc61b9: xor rsi, rdx
    rsi = v9193;

    // 0x141cc61c0: mov rcx, rsi
    rcx = v9204;

    // 0x141cc61c7: mov r8, rsi
    r8 = v9204;

    // 0x141cc61ce: shr r8, cl
    r8 = v9219;

    // 0x141cc61f1: mov r12, rbx
    r12 = v8797;

    // 0x141cc61fb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7238;

    // 0x141cc6216: imul r8, rcx
    r8 = v9297;

    // 0x141cc621a: mov rcx, rdi
    rcx = v9180;

    // 0x141cc6230: mov r10, r15
    r10 = v8620;

    // 0x141cc623a: xor r10, rsi
    r10 = v9340;

    // 0x141cc6241: mov rcx, r10
    rcx = v9362;

    // 0x141cc6248: mov r11, r10
    r11 = v9362;

    // 0x141cc628c: mov r10, r15
    r10 = v8620;

    // 0x141cc628f: xor r10, rdx
    r10 = v9453;

    // 0x141cc6296: mov rcx, r10
    rcx = v9464;

    // 0x141cc629d: mov r11, r10
    r11 = v9464;

    // 0x141cc62ce: mov rbx, r13
    rbx = v8084;

    // 0x141cc62d1: mov r11, r13
    r11 = v8084;

    // 0x141cc62d4: xor r11, r10
    r11 = v9537;

    // 0x141cc62db: mov rcx, r11
    rcx = v9550;

    // 0x141cc62e2: mov rax, r11
    rax = v9550;

    // 0x141cc62f9: mov r14, r13
    r14 = v8084;

    // 0x141cc62fc: xor r14, r11
    r14 = v9586;

    // 0x141cc6303: mov rcx, r14
    rcx = v9597;

    // 0x141cc630a: mov r13, r14
    r13 = v9597;

    // 0x141cc632c: mov r11, rbx
    r11 = v9539;

    // 0x141cc632f: xor r11, r10
    r11 = v9648;

    // 0x141cc6336: mov rcx, r11
    rcx = v9659;

    // 0x141cc633d: mov r14, r11
    r14 = v9659;

    // 0x141cc6372: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7219;

    // 0x141cc6379: lea rdi, [r8 + rdx]
    rdi = v9318;

    // 0x141cc63ad: mov r14, rbx
    r14 = v9539;

    // 0x141cc63b0: xor r14, r11
    r14 = v9792;

    // 0x141cc63b7: mov rcx, r14
    rcx = v9803;

    // 0x141cc63be: mov r15, r14
    r15 = v9803;

    // 0x141cc63f8: mov r11, rbx
    r11 = v9539;

    // 0x141cc63fb: xor r11, r10
    r11 = v9873;

    // 0x141cc6402: mov rcx, r11
    rcx = v9884;

    // 0x141cc6409: mov r14, r11
    r14 = v9884;

    // 0x141cc6410: shr r14, cl
    r14 = v9899;

    // 0x141cc6424: mov rcx, r14
    rcx = v9924;

    // 0x141cc642d: sub rcx, rdx
    rcx = v9952;

    // 0x141cc6430: sub rcx, rax
    rcx = v9960;

    // 0x141cc6440: add rdi, qword ptr [rbp - 0x88]
    rdi = t199;

    // 0x141cc6447: add rdi, rax
    rdi = v9986;

    // 0x141cc644e: mov r15, rsi
    r15 = v9866;

    // 0x141cc6462: add rdi, r12
    rdi = t200;

    // 0x141cc6465: add rdi, rdx
    rdi = v10021;

    // 0x141cc646c: mov r9, qword ptr [rbp - 0x30]
    r9 = v8405;

    // 0x141cc6470: mov rdx, r9
    rdx = v10048;

    // 0x141cc6473: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8444;

    // 0x141cc6477: sub rdx, rsi
    rdx = t201;

    // 0x141cc647a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8587;

    // 0x141cc648c: mov r10, qword ptr [rbp - 0x28]
    r10 = v8431;

    // 0x141cc6490: mov r8, r10
    r8 = v10070;

    // 0x141cc6493: and r8, rdi
    r8 = t202;

    // 0x141cc6498: add rax, r10
    rax = v10070;

    // 0x141cc649b: and rax, rdi
    rax = t203;

    // 0x141cc649e: shr r10, 0x24
    r10 = t204;

    // 0x141cc64a5: adc r10d, 0
    r10 = t205;

    // 0x141cc64a9: shl r10, 0x24
    r10 = t206;

    // 0x141cc64ad: lea r8, [rcx + rsi]
    r8 = v10052;

    // 0x141cc64b1: sub rax, r8
    rax = t207;

    // 0x141cc64b4: add rax, r10
    rax = t208;

    // 0x141cc64b7: imul rax, qword ptr [rbp - 0x80]
    rax = v10139;

    // 0x141cc64bc: add rcx, rax
    rcx = v10147;

    // 0x141cc64bf: sub rdx, rcx
    rdx = t209;

    // 0x141cc64c2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8797;

    // 0x141cc64cf: mov r11, qword ptr [rbp - 0xc0]
    r11 = v8526;

    // 0x141cc64d6: mov r10, r11
    r10 = v10184;

    // 0x141cc64e6: imul r14, r9
    r14 = t210;

    // 0x141cc64ea: sub r10, r8
    r10 = t211;

    // 0x141cc64ed: sub r14, r8
    r14 = t212;

    // 0x141cc64f0: lea rcx, [r8 + rax]
    rcx = t213;

    // 0x141cc64f4: sub r10, rax
    r10 = t214;

    // 0x141cc64f7: sub r14, rax
    r14 = t215;

    // 0x141cc64fa: mov r9, qword ptr [rbp - 0x60]
    r9 = v8933;

    // 0x141cc6502: add rcx, rdx
    rcx = v10217;

    // 0x141cc6505: sub r10, rdx
    r10 = v10219;

    // 0x141cc6508: sub r14, rdx
    r14 = v10227;

    // 0x141cc650b: mov rax, qword ptr [rbp - 0x20]
    rax = v9435;

    // 0x141cc650f: or rax, qword ptr [rbp - 0x78]
    rax = v9305;

    // 0x141cc6513: imul r10, rax
    r10 = v10249;

    // 0x141cc6517: mov r13, rax
    r13 = v10267;

    // 0x141cc651e: add rcx, r10
    rcx = t216;

    // 0x141cc6521: sub r14, r10
    r14 = t217;

    // 0x141cc6524: mov rax, r15
    rax = v10006;

    // 0x141cc6527: or rax, qword ptr [rbp - 0x68]
    rax = v9759;

    // 0x141cc652f: mov r10, rax
    r10 = v10309;

    // 0x141cc6532: add r14, rcx
    r14 = v10291;

    // 0x141cc653f: mov rax, rsi
    rax = v10052;

    // 0x141cc6542: and rax, rdx
    rax = t218;

    // 0x141cc6545: add rax, rax
    rax = t219;

    // 0x141cc6548: lea rcx, [rsi + rdx]
    rcx = t220;

    // 0x141cc654c: mov r8, rcx
    r8 = v10349;

    // 0x141cc654f: sub rcx, rax
    rcx = t221;

    // 0x141cc6552: and r8, rdi
    r8 = t222;

    // 0x141cc6555: and rcx, rdi
    rcx = t223;

    // 0x141cc6558: mov rax, rsi
    rax = v10052;

    // 0x141cc655b: shr rax, 0x24
    rax = t224;

    // 0x141cc655f: mov rdi, rsi
    rdi = v10052;

    // 0x141cc6562: shr rdi, 0x23
    rdi = t225;

    // 0x141cc6566: and edi, 0x59e518a
    rdi = t226;

    // 0x141cc6571: seta bl
    rbx = t227;

    // 0x141cc6574: or ebx, edi
    rbx = t228;

    // 0x141cc6579: adc eax, 0
    rax = t229;

    // 0x141cc657c: sub eax, ebx
    rax = t230;

    // 0x141cc657e: add eax, 0xacf28c5
    rax = t231;

    // 0x141cc6583: shl rax, 0x24
    rax = t232;

    // 0x141cc6587: or rax, rcx
    rax = t233;

    // 0x141cc658a: mov bl, byte ptr [rbp - 2]
    rbx = t234;

    // 0x141cc658d: mov ecx, ebx
    rcx = t235;

    // 0x141cc658f: or cl, byte ptr [rbp - 1]
    rcx = t236;

    // 0x141cc6598: or rcx, r9
    rcx = v10235;

    // 0x141cc659b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8418;

    // 0x141cc659f: sub rdx, rax
    rdx = t237;

    // 0x141cc65a6: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v8470;

    // 0x141cc65ad: sub rdi, rax
    rdi = t238;

    // 0x141cc65b0: add rax, rcx
    rax = v10468;

    // 0x141cc65b3: sub rdi, rcx
    rdi = v10519;

    // 0x141cc65b6: sub rdx, rcx
    rdx = v10505;

    // 0x141cc65b9: imul rdi, r13
    rdi = v10535;

    // 0x141cc65bd: add rax, rdi
    rax = t239;

    // 0x141cc65c0: sub rdx, rdi
    rdx = t240;

    // 0x141cc65c7: add rdx, rax
    rdx = v10555;

    // 0x141cc65ce: mov rax, qword ptr [rbp - 0xa0]
    rax = v9411;

    // 0x141cc65dc: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8511;

    // 0x141cc65e3: sub rsi, rdx
    rsi = v10052;

    // 0x141cc65e9: or bl, cl
    rbx = t234;

    // 0x141cc6600: or rcx, r10
    rcx = v10320;

    // 0x141cc6607: mov rax, rsi
    rax = v10605;

    // 0x141cc660e: add rax, rdx
    rax = v10603;

    // 0x141cc661f: mov rax, qword ptr [rbp - 0x120]
    rax = v7155;

    // 0x141cc662e: add r15, rax
    r15 = v10703;

    // 0x141cc6631: mov r9, r11
    r9 = v10184;

    // 0x141cc6637: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8483;

    // 0x141cc663b: or eax, ecx
    rax = t241;

    // 0x141cc663d: add r11d, ecx
    r11 = t242;

    // 0x141cc6640: mov rbx, rcx
    rbx = v10725;

    // 0x141cc6643: mov esi, r11d
    rsi = t242;

    // 0x141cc6653: and esi, edx
    rsi = t243;

    // 0x141cc6658: mov r8, r9
    r8 = v10721;

    // 0x141cc6665: shr rcx, 0x1e
    rcx = t244;

    // 0x141cc6669: lea edi, [r8 + rcx]
    rdi = t245;

    // 0x141cc666d: or r8d, ecx
    r8 = t246;

    // 0x141cc6675: seta r13b
    r13 = t247;

    // 0x141cc667e: seta al
    rax = t248;

    // 0x141cc6681: add edi, r13d
    rdi = t249;

    // 0x141cc6684: mov esi, edi
    rsi = t249;

    // 0x141cc6686: and esi, edx
    rsi = t250;

    // 0x141cc6688: sub edi, r8d
    rdi = t251;

    // 0x141cc668b: sub edi, eax
    rdi = t252;

    // 0x141cc668d: and edx, edi
    rdx = t253;

    // 0x141cc668f: shl rdi, 0x1e
    rdi = t254;

    // 0x141cc6693: or r11, rdi
    r11 = v10897;

    // 0x141cc669a: mov rdi, rbx
    rdi = v10744;

    // 0x141cc669d: shr rdi, 0x3c
    rdi = t255;

    // 0x141cc66a4: or bl, dil
    rbx = t256;

    // 0x141cc66aa: seta r10b
    r10 = t257;

    // 0x141cc66ae: add ecx, r13d
    rcx = t258;

    // 0x141cc66b7: sete cl
    rcx = t259;

    // 0x141cc66ba: and r13b, cl
    r13 = t260;

    // 0x141cc66bd: or r13b, r10b
    r13 = t261;

    // 0x141cc66c2: seta cl
    rcx = t262;

    // 0x141cc66cf: mov rsi, qword ptr [rbp - 0x130]
    rsi = v7638;

    // 0x141cc66d6: mov r10, qword ptr [rbp - 0x110]
    r10 = v8010;

    // 0x141cc66e1: add r8d, eax
    r8 = t263;

    // 0x141cc66e4: neg r8d
    r8 = t264;

    // 0x141cc66ee: sete dl
    rdx = t265;

    // 0x141cc66f1: add r9b, dil
    r9 = t256;

    // 0x141cc66f4: add r9b, r13b
    r9 = t266;

    // 0x141cc66f7: and al, dl
    rax = t267;

    // 0x141cc66f9: or al, cl
    rax = t268;

    // 0x141cc66fb: add al, bl
    rax = t269;

    // 0x141cc66fd: sub r9b, al
    r9 = t270;

    // 0x141cc670a: and rax, r11
    rax = t271;

    // 0x141cc670d: movzx ecx, r9b
    rcx = t272;

    // 0x141cc6711: shl rcx, 0x3c
    rcx = t273;

    // 0x141cc6715: or rax, rcx
    rax = t274;

    // 0x141cc6718: mov r8, qword ptr [rbp - 0x80]
    r8 = v8799;

    // 0x141cc671c: mov rdx, r8
    rdx = v11105;

    // 0x141cc671f: or rdx, qword ptr [rbp - 0x10]
    rdx = v11107;

    // 0x141cc6723: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8933;

    // 0x141cc6727: or rdx, rbx
    rdx = v11109;

    // 0x141cc672a: mov r13, qword ptr [rbp - 0x30]
    r13 = v10267;

    // 0x141cc673b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7692;

    // 0x141cc6743: mov rdi, qword ptr [rbp - 0x128]
    rdi = v7904;

    // 0x141cc674d: imul rsi, rdx
    rsi = v11144;

    // 0x141cc6757: mov r9, qword ptr [rbp - 0x28]
    r9 = v10320;

    // 0x141cc675f: add rcx, rsi
    rcx = v11152;

    // 0x141cc6765: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8457;

    // 0x141cc676c: sub rdx, rax
    rdx = t275;

    // 0x141cc676f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10658;

    // 0x141cc6777: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8483;

    // 0x141cc677b: sub rsi, rax
    rsi = t276;

    // 0x141cc6782: add rdx, rax
    rdx = v11098;

    // 0x141cc6785: mov rdi, rdx
    rdi = v11224;

    // 0x141cc6788: add rsi, rax
    rsi = v11098;

    // 0x141cc678b: mov rax, rsi
    rax = v11234;

    // 0x141cc678e: mov r10, qword ptr [rbp - 0xe0]
    r10 = v8909;

    // 0x141cc679c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8496;

    // 0x141cc67a3: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8620;

    // 0x141cc67aa: sub rsi, rdx
    rsi = t277;

    // 0x141cc67b4: mov r10, qword ptr [rbp - 0x40]
    r10 = v7107;

    // 0x141cc67b8: mov r11, qword ptr [rbp - 0x18]
    r11 = v10029;

    // 0x141cc67c3: mov r14, qword ptr [rbp - 0x50]
    r14 = v10575;

    // 0x141cc67cb: mov r11, qword ptr [rbp - 0x48]
    r11 = v10682;

    // 0x141cc67f2: setne al
    rax = t278;

    // 0x141cc67f5: or al, byte ptr [rbp - 1]
    rax = t278;

    // 0x141cc6801: imul rax, rsi
    rax = v11257;

    // 0x141cc680f: imul rcx, rdx
    rcx = t279;

    // 0x141cc6813: add rdx, rax
    rdx = t280;

    // 0x141cc6816: sub rcx, rax
    rcx = t281;

    // 0x141cc681d: add rcx, rdx
    rcx = v11403;

    // 0x141cc6827: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8392;

    // 0x141cc682e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8271;

    // 0x141cc6835: add rcx, rsi
    rcx = t282;

    // 0x141cc6842: sub rax, rcx
    rax = t283;

    // 0x141cc6849: add rax, rcx
    rax = v11446;

    // 0x141cc6856: sub rcx, rax
    rcx = t284;

    // 0x141cc6863: add rdx, rax
    rdx = t285;

    // 0x141cc686a: add rdx, rcx
    rdx = v11488;

    // 0x141cc687e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9004;

    // 0x141cc688d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9924;

    // 0x141cc6897: sub rcx, rax
    rcx = v11537;

    // 0x141cc689a: mov rdi, rcx
    rdi = v11545;

    // 0x141cc68b2: add rdx, rsi
    rdx = t286;

    // 0x141cc68b5: add rdx, rax
    rdx = v11569;

    // 0x141cc68c2: add rax, rdx
    rax = t287;

    // 0x141cc68c5: add rax, rcx
    rax = v11587;

    // 0x141cc68d6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8587;

    // 0x141cc68f6: add rcx, rax
    rcx = v11634;

    // 0x141cc68f9: imul rcx, r8
    rcx = v11636;

    // 0x141cc6912: sub rax, rsi
    rax = v11648;

    // 0x141cc6922: imul rdi, qword ptr [rbp - 0x78]
    rdi = v11674;

    // 0x141cc692a: mov r8, qword ptr [rbp - 0x20]
    r8 = v9435;

    // 0x141cc6932: sub rax, r8
    rax = v11686;

    // 0x141cc693c: add r12, qword ptr [rbp - 0x138]
    r12 = v7302;

    // 0x141cc6946: add r12, rsi
    r12 = v11728;

    // 0x141cc694c: add r12, r8
    r12 = v11744;

    // 0x141cc694f: add r12, rax
    r12 = v11752;

    // 0x141cc695f: add rax, qword ptr [rbp - 0x18]
    rax = t288;

    // 0x141cc6963: mov r12, r10
    r12 = v11272;

    // 0x141cc696d: pop rbp
    rbp = v7117;

    // 0x14038ffa9: mov rsp, r12
    rsp = v11786;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10322;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11298;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6266;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11311;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11232;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11186;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6542;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11242;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11423;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11820;

    // 0x14014ff7b: mov rax, rcx
    rax = v11814;

    // 0x14014ff88: mov r10, rsi
    r10 = v11948;

    // 0x14014ff8b: imul r10, r8
    r10 = t289;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11956;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t290;

    // 0x14014ff96: mov rcx, r10
    rcx = v11956;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t291;

    // 0x14014ff9d: shr rbx, cl
    rbx = t292;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11870;

    // 0x14014ffa3: xor rbx, r10
    rbx = t293;

    // 0x14014ffa6: imul rbx, r8
    rbx = t294;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t295;

    // 0x14014ffad: shl rax, 0x30
    rax = t296;

    // 0x14014ffb1: or rax, r9
    rax = t297;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t298;

    // 0x14014ffc9: neg rcx
    rcx = t299;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t300;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t301;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t302;

    // 0x14014fff8: imul rdx, rbx
    rdx = t303;

    // 0x140150003: sub r9, rdx
    r9 = t304;

    // 0x140150006: mov rdx, rax
    rdx = v12012;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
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
    *(uint8_t*)0x7fff001fee77 = t312;
    *(uint8_t*)0x7fff001fee76 = t313;
    *(uint8_t*)0x7fff001fee75 = t314;
    *(uint8_t*)0x7fff001fee74 = t315;
    *(uint8_t*)0x7fff001fee73 = t316;
    *(uint8_t*)0x7fff001fee72 = t317;
    *(uint8_t*)0x7fff001fee71 = t318;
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
    *(uint8_t*)0x7fff001fee97 = t319;
    *(uint8_t*)0x7fff001fee96 = t320;
    *(uint8_t*)0x7fff001fee95 = t321;
    *(uint8_t*)0x7fff001fee94 = t322;
    *(uint8_t*)0x7fff001fee93 = t323;
    *(uint8_t*)0x7fff001fee92 = t324;
    *(uint8_t*)0x7fff001fee91 = t325;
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
    *(uint8_t*)0x7fff001feecf = t326;
    *(uint8_t*)0x7fff001feece = t327;
    *(uint8_t*)0x7fff001feecd = t328;
    *(uint8_t*)0x7fff001feecc = t329;
    *(uint8_t*)0x7fff001feecb = t330;
    *(uint8_t*)0x7fff001feeca = t331;
    *(uint8_t*)0x7fff001feec9 = t332;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001fef2f = t340;
    *(uint8_t*)0x7fff001fef2e = t341;
    *(uint8_t*)0x7fff001fef2d = t342;
    *(uint8_t*)0x7fff001fef2c = t343;
    *(uint8_t*)0x7fff001fef2b = t344;
    *(uint8_t*)0x7fff001fef2a = t345;
    *(uint8_t*)0x7fff001fef29 = t346;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t347;
    *(uint8_t*)0x7fff001fef3e = t348;
    *(uint8_t*)0x7fff001fef3d = t349;
    *(uint8_t*)0x7fff001fef3c = t350;
    *(uint8_t*)0x7fff001fef3b = t351;
    *(uint8_t*)0x7fff001fef3a = t352;
    *(uint8_t*)0x7fff001fef39 = t353;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t354;
    *(uint8_t*)0x7fff001fef46 = t355;
    *(uint8_t*)0x7fff001fef45 = t356;
    *(uint8_t*)0x7fff001fef44 = t357;
    *(uint8_t*)0x7fff001fef43 = t358;
    *(uint8_t*)0x7fff001fef42 = t359;
    *(uint8_t*)0x7fff001fef41 = t360;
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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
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
    *(uint8_t*)0x7fff001fef97 = t368;
    *(uint8_t*)0x7fff001fef96 = t369;
    *(uint8_t*)0x7fff001fef95 = t370;
    *(uint8_t*)0x7fff001fef94 = t371;
    *(uint8_t*)0x7fff001fef93 = t372;
    *(uint8_t*)0x7fff001fef92 = t373;
    *(uint8_t*)0x7fff001fef91 = t374;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t375;
    *(uint8_t*)0x7fff001fef9e = t376;
    *(uint8_t*)0x7fff001fef9d = t377;
    *(uint8_t*)0x7fff001fef9c = t378;
    *(uint8_t*)0x7fff001fef9b = t379;
    *(uint8_t*)0x7fff001fef9a = t380;
    *(uint8_t*)0x7fff001fef99 = t381;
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
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t386;
    *(uint8_t*)0x7fff001fefb2 = t387;
    *(uint8_t*)0x7fff001fefb1 = t388;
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

    // 0x14048eb63: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14011b015: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14011b023: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14011b038: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14098ed6c: push rbp
    *(uint8_t*)0x7fff001fee37 = t361;
    *(uint8_t*)0x7fff001fee36 = t362;
    *(uint8_t*)0x7fff001fee35 = t363;
    *(uint8_t*)0x7fff001fee34 = t364;
    *(uint8_t*)0x7fff001fee33 = t365;
    *(uint8_t*)0x7fff001fee32 = t366;
    *(uint8_t*)0x7fff001fee31 = t367;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14098eda8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2827;

    // 0x14098edbe: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x14098edec: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xca8c357c9ec9b07b;

    // 0x14098edfd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xca8c357c9ec9b07c;

    // 0x14098ee12: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfe7e8d425b88231a;

    // 0x14098ee19: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x14098ee26: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfe7e8d425b882319;

    // 0x14098ee34: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2972;

    // 0x14098ee48: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x79ef7403f0f69314;

    // 0x14098ee4f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3006;

    // 0x14098ee60: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x14098ee93: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3105;

    // 0x14098eec5: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x14098ef20: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098ef28: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098ef65: cmp r12, r13
    *(bytes<0>*)<sym> = v3180;

    // 0x14098ef6c: cmp r8, r13
    *(bytes<0>*)<sym> = v3220;

    // 0x14098efd1: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098efd8: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098efe5: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098efeb: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098f01b: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3708;

    // 0x14098f051: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3770;

    // 0x14098f059: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t389;
    *(uint8_t*)0x7fff001fed5e = t390;
    *(uint8_t*)0x7fff001fed5d = t391;
    *(uint8_t*)0x7fff001fed5c = t392;
    *(uint8_t*)0x7fff001fed5b = t393;
    *(uint8_t*)0x7fff001fed5a = t394;
    *(uint8_t*)0x7fff001fed59 = t395;
    *(uint64_t*)0x7fff001fed58 = v3783;

    // 0x14098f064: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t396;
    *(uint8_t*)0x7fff001fedfe = t397;
    *(uint8_t*)0x7fff001fedfd = t398;
    *(uint8_t*)0x7fff001fedfc = t399;
    *(uint8_t*)0x7fff001fedfb = t400;
    *(uint8_t*)0x7fff001fedfa = t401;
    *(uint8_t*)0x7fff001fedf9 = t402;
    *(uint64_t*)0x7fff001fedf8 = v3796;

    // 0x14098f06f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t403;
    *(uint8_t*)0x7fff001fede6 = t404;
    *(uint8_t*)0x7fff001fede5 = t405;
    *(uint8_t*)0x7fff001fede4 = t406;
    *(uint8_t*)0x7fff001fede3 = t407;
    *(uint8_t*)0x7fff001fede2 = t408;
    *(uint8_t*)0x7fff001fede1 = t409;
    *(uint64_t*)0x7fff001fede0 = v3809;

    // 0x14098f07a: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3822;

    // 0x14098f088: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t410;
    *(uint8_t*)0x7fff001fed3e = t411;
    *(uint8_t*)0x7fff001fed3d = t412;
    *(uint8_t*)0x7fff001fed3c = t413;
    *(uint8_t*)0x7fff001fed3b = t414;
    *(uint8_t*)0x7fff001fed3a = t415;
    *(uint8_t*)0x7fff001fed39 = t416;
    *(uint64_t*)0x7fff001fed38 = v3835;

    // 0x14098f09d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t417;
    *(uint8_t*)0x7fff001fed2e = t418;
    *(uint8_t*)0x7fff001fed2d = t419;
    *(uint8_t*)0x7fff001fed2c = t420;
    *(uint8_t*)0x7fff001fed2b = t421;
    *(uint8_t*)0x7fff001fed2a = t422;
    *(uint8_t*)0x7fff001fed29 = t423;
    *(uint64_t*)0x7fff001fed28 = v3850;

    // 0x14098f0ab: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3863;

    // 0x14098f0bc: mov qword ptr [rcx + r10], rax
    *(uint64_t*)0x7fff001fed10 = v3760;

    // 0x14098f14a: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v4034;

    // 0x14098f178: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4092;

    // 0x14098f2a3: cmp r10, rcx
    *(bytes<0>*)<sym> = t424;

    // 0x14098f2b4: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4452;

    // 0x14098f2d1: and ecx, ebx
    *(bytes<0>*)<sym> = t425;

    // 0x14098f2d6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t426;
    *(uint8_t*)0x7fff001fee06 = t427;
    *(uint8_t*)0x7fff001fee05 = t428;
    *(uint8_t*)0x7fff001fee04 = t429;
    *(uint8_t*)0x7fff001fee03 = t430;
    *(uint8_t*)0x7fff001fee02 = t431;
    *(uint8_t*)0x7fff001fee01 = t432;
    *(uint64_t*)0x7fff001fee00 = v4474;

    // 0x14098f36a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4645;

    // 0x14098f385: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4685;

    // 0x14098f39d: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4713;

    // 0x14098f3cb: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v4467;

    // 0x14098f409: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4843;

    // 0x14098f441: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v4907;

    // 0x14098f452: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4936;

    // 0x14098f4de: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t433;
    *(uint8_t*)0x7fff001fed9e = t434;
    *(uint8_t*)0x7fff001fed9d = t435;
    *(uint8_t*)0x7fff001fed9c = t436;
    *(uint8_t*)0x7fff001fed9b = t437;
    *(uint8_t*)0x7fff001fed9a = t438;
    *(uint8_t*)0x7fff001fed99 = t439;
    *(uint64_t*)0x7fff001fed98 = v5105;

    // 0x14098f524: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t440;
    *(uint8_t*)0x7fff001fed96 = t441;
    *(uint8_t*)0x7fff001fed95 = t442;
    *(uint8_t*)0x7fff001fed94 = t443;
    *(uint8_t*)0x7fff001fed93 = t444;
    *(uint8_t*)0x7fff001fed92 = t445;
    *(uint8_t*)0x7fff001fed91 = t446;
    *(uint64_t*)0x7fff001fed90 = v5187;

    // 0x14098f56d: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t447;
    *(uint8_t*)0x7fff001fed8e = t448;
    *(uint8_t*)0x7fff001fed8d = t449;
    *(uint8_t*)0x7fff001fed8c = t450;
    *(uint8_t*)0x7fff001fed8b = t451;
    *(uint8_t*)0x7fff001fed8a = t452;
    *(uint8_t*)0x7fff001fed89 = t453;
    *(uint64_t*)0x7fff001fed88 = v5127;

    // 0x14098f5a9: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t454;
    *(uint8_t*)0x7fff001fee0e = t455;
    *(uint8_t*)0x7fff001fee0d = t456;
    *(uint8_t*)0x7fff001fee0c = t457;
    *(uint8_t*)0x7fff001fee0b = t458;
    *(uint8_t*)0x7fff001fee0a = t459;
    *(uint8_t*)0x7fff001fee09 = t460;
    *(uint64_t*)0x7fff001fee08 = v5345;

    // 0x14098f6e4: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v5407;

    // 0x14098f70b: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v5765;

    // 0x14098f7aa: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v5949;

    // 0x14098f7b1: mov ebx, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x14098f7cc: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v6006;

    // 0x14098f827: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v5800;

    // 0x14098f884: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6183;

    // 0x14098f89a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t462;
    *(uint8_t*)0x7fff001fedf6 = t463;
    *(uint8_t*)0x7fff001fedf5 = t464;
    *(uint8_t*)0x7fff001fedf4 = t465;
    *(uint8_t*)0x7fff001fedf3 = t466;
    *(uint8_t*)0x7fff001fedf2 = t467;
    *(uint8_t*)0x7fff001fedf1 = t468;
    *(uint64_t*)0x7fff001fedf0 = v6198;

    // 0x14098f8a2: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t462;
    *(uint8_t*)0x7fff001fee46 = t463;
    *(uint8_t*)0x7fff001fee45 = t464;
    *(uint8_t*)0x7fff001fee44 = t465;
    *(uint8_t*)0x7fff001fee43 = t466;
    *(uint8_t*)0x7fff001fee42 = t467;
    *(uint8_t*)0x7fff001fee41 = t468;
    *(uint64_t*)0x7fff001fee40 = v6198;

    // 0x14098f8a5: mov qword ptr [r8 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t469;
    *(uint8_t*)0x7fff001fee4e = t470;
    *(uint8_t*)0x7fff001fee4d = t471;
    *(uint8_t*)0x7fff001fee4c = t472;
    *(uint8_t*)0x7fff001fee4b = t473;
    *(uint8_t*)0x7fff001fee4a = t474;
    *(uint8_t*)0x7fff001fee49 = t475;
    *(uint64_t*)0x7fff001fee48 = v6121;

    // 0x14098f8b1: movzx edx, dl
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x14098f8be: mov qword ptr [r8 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t478;
    *(uint8_t*)0x7fff001fee96 = t479;
    *(uint8_t*)0x7fff001fee95 = t480;
    *(uint8_t*)0x7fff001fee94 = t481;
    *(uint8_t*)0x7fff001fee93 = t482;
    *(uint8_t*)0x7fff001fee92 = t483;
    *(uint8_t*)0x7fff001fee91 = t484;
    *(uint64_t*)0x7fff001fee90 = v6266;

    // 0x14098f8e5: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t485;
    *(uint8_t*)0x7fff001feece = t486;
    *(uint8_t*)0x7fff001feecd = t487;
    *(uint8_t*)0x7fff001feecc = t488;
    *(uint8_t*)0x7fff001feecb = t489;
    *(uint8_t*)0x7fff001feeca = t490;
    *(uint8_t*)0x7fff001feec9 = t491;
    *(uint64_t*)0x7fff001feec8 = v6331;

    // 0x14098f935: mov qword ptr [r8 + 0xa8], r11
    *(uint64_t*)0x7fff001feee8 = v6398;

    // 0x14098f9a6: mov qword ptr [r8 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v6507;

    // 0x14098f9c5: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t492;
    *(uint8_t*)0x7fff001fef96 = t493;
    *(uint8_t*)0x7fff001fef95 = t494;
    *(uint8_t*)0x7fff001fef94 = t495;
    *(uint8_t*)0x7fff001fef93 = t496;
    *(uint8_t*)0x7fff001fef92 = t497;
    *(uint8_t*)0x7fff001fef91 = t498;
    *(uint64_t*)0x7fff001fef90 = v6542;

    // 0x14098f9e4: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t499;
    *(uint8_t*)0x7fff001fef9e = t500;
    *(uint8_t*)0x7fff001fef9d = t501;
    *(uint8_t*)0x7fff001fef9c = t502;
    *(uint8_t*)0x7fff001fef9b = t503;
    *(uint8_t*)0x7fff001fef9a = t504;
    *(uint8_t*)0x7fff001fef99 = t505;
    *(uint64_t*)0x7fff001fef98 = v6577;

    // 0x14098fa7b: mov qword ptr [r8 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t506;
    *(uint8_t*)0x7fff001fefb6 = t507;
    *(uint8_t*)0x7fff001fefb5 = t508;
    *(uint8_t*)0x7fff001fefb4 = t509;
    *(uint8_t*)0x7fff001fefb3 = t510;
    *(uint8_t*)0x7fff001fefb2 = t511;
    *(uint8_t*)0x7fff001fefb1 = t512;
    *(uint64_t*)0x7fff001fefb0 = v6727;

    // 0x14098fad3: mov qword ptr [r8 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6815;

    // 0x14098fb0e: mov qword ptr [r8 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v6883;

    // 0x14098fb41: mov qword ptr [r8 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v6936;

    // 0x141cc5acf: push rbp
    *(uint8_t*)0x7fff001fee37 = t513;
    *(uint8_t*)0x7fff001fee36 = t514;
    *(uint8_t*)0x7fff001fee35 = t515;
    *(uint8_t*)0x7fff001fee34 = t516;
    *(uint8_t*)0x7fff001fee33 = t517;
    *(uint8_t*)0x7fff001fee32 = t518;
    *(uint8_t*)0x7fff001fee31 = t519;
    *(uint64_t*)0x7fff001fee30 = v7117;

    // 0x141cc5ada: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v7107;

    // 0x141cc5b30: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xb11fa63f6e083930;

    // 0x141cc5b44: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x982efb8549bf016;

    // 0x141cc5b55: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x982efb8549bf015;

    // 0x141cc5ba5: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xd07b2b5b0c34a47;

    // 0x141cc5ba8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141cc5bb9: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xd07b2b5b0c34a48;

    // 0x141cc5bd0: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v7155;

    // 0x141cc5bf0: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v7302;

    // 0x141cc5c77: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v7238;

    // 0x141cc5c94: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v7219;

    // 0x141cc5c9f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x4a;
    *(uint8_t*)0x7fff001fed06 = 0xa4;
    *(uint8_t*)0x7fff001fed05 = 0xd4;
    *(uint8_t*)0x7fff001fed04 = 0x3b;
    *(uint8_t*)0x7fff001fed03 = 0xf3;
    *(uint8_t*)0x7fff001fed02 = 0x12;
    *(uint8_t*)0x7fff001fed01 = 0x45;
    *(uint64_t*)0x7fff001fed00 = v7638;

    // 0x141cc5cb0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7659;

    // 0x141cc5cc6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7692;

    // 0x141cc5d41: cmp rcx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc5d49: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc5d81: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xb4;
    *(uint8_t*)0x7fff001fed0e = 0x73;
    *(uint8_t*)0x7fff001fed0d = 0xee;
    *(uint8_t*)0x7fff001fed0c = 0x7a;
    *(uint8_t*)0x7fff001fed0b = 0xc7;
    *(uint8_t*)0x7fff001fed0a = 0xc8;
    *(uint8_t*)0x7fff001fed09 = 0xba;
    *(uint64_t*)0x7fff001fed08 = v7904;

    // 0x141cc5db9: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v8010;

    // 0x141cc5e9d: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x15;
    *(uint8_t*)0x7fff001fed1e = 0xc3;
    *(uint8_t*)0x7fff001fed1d = 0x27;
    *(uint8_t*)0x7fff001fed1c = 0xb7;
    *(uint8_t*)0x7fff001fed1b = 0x60;
    *(uint8_t*)0x7fff001fed1a = 0x62;
    *(uint8_t*)0x7fff001fed19 = 0xda;
    *(uint64_t*)0x7fff001fed18 = v8271;

    // 0x141cc5ef5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6d776637f68c47b;

    // 0x141cc5eff: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t520;
    *(uint8_t*)0x7fff001fedae = t521;
    *(uint8_t*)0x7fff001fedad = t522;
    *(uint8_t*)0x7fff001fedac = t523;
    *(uint8_t*)0x7fff001fedab = t524;
    *(uint8_t*)0x7fff001fedaa = t525;
    *(uint8_t*)0x7fff001feda9 = t526;
    *(uint64_t*)0x7fff001feda8 = v8392;

    // 0x141cc5f0a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t527;
    *(uint8_t*)0x7fff001fee06 = t528;
    *(uint8_t*)0x7fff001fee05 = t529;
    *(uint8_t*)0x7fff001fee04 = t530;
    *(uint8_t*)0x7fff001fee03 = t531;
    *(uint8_t*)0x7fff001fee02 = t532;
    *(uint8_t*)0x7fff001fee01 = t533;
    *(uint64_t*)0x7fff001fee00 = v8405;

    // 0x141cc5f12: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t534;
    *(uint8_t*)0x7fff001fede6 = t535;
    *(uint8_t*)0x7fff001fede5 = t536;
    *(uint8_t*)0x7fff001fede4 = t537;
    *(uint8_t*)0x7fff001fede3 = t538;
    *(uint8_t*)0x7fff001fede2 = t539;
    *(uint8_t*)0x7fff001fede1 = t540;
    *(uint64_t*)0x7fff001fede0 = v8418;

    // 0x141cc5f1a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t541;
    *(uint8_t*)0x7fff001fee0e = t542;
    *(uint8_t*)0x7fff001fee0d = t543;
    *(uint8_t*)0x7fff001fee0c = t544;
    *(uint8_t*)0x7fff001fee0b = t545;
    *(uint8_t*)0x7fff001fee0a = t546;
    *(uint8_t*)0x7fff001fee09 = t547;
    *(uint64_t*)0x7fff001fee08 = v8431;

    // 0x141cc5f25: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t548;
    *(uint8_t*)0x7fff001fedee = t549;
    *(uint8_t*)0x7fff001feded = t550;
    *(uint8_t*)0x7fff001fedec = t551;
    *(uint8_t*)0x7fff001fedeb = t552;
    *(uint8_t*)0x7fff001fedea = t553;
    *(uint8_t*)0x7fff001fede9 = t554;
    *(uint64_t*)0x7fff001fede8 = v8444;

    // 0x141cc5f30: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t555;
    *(uint8_t*)0x7fff001fed36 = t556;
    *(uint8_t*)0x7fff001fed35 = t557;
    *(uint8_t*)0x7fff001fed34 = t558;
    *(uint8_t*)0x7fff001fed33 = t559;
    *(uint8_t*)0x7fff001fed32 = t560;
    *(uint8_t*)0x7fff001fed31 = t561;
    *(uint64_t*)0x7fff001fed30 = v8457;

    // 0x141cc5f3e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t562;
    *(uint8_t*)0x7fff001fed66 = t563;
    *(uint8_t*)0x7fff001fed65 = t564;
    *(uint8_t*)0x7fff001fed64 = t565;
    *(uint8_t*)0x7fff001fed63 = t566;
    *(uint8_t*)0x7fff001fed62 = t567;
    *(uint8_t*)0x7fff001fed61 = t568;
    *(uint64_t*)0x7fff001fed60 = v8470;

    // 0x141cc5f4c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t569;
    *(uint8_t*)0x7fff001fedc6 = t570;
    *(uint8_t*)0x7fff001fedc5 = t571;
    *(uint8_t*)0x7fff001fedc4 = t572;
    *(uint8_t*)0x7fff001fedc3 = t573;
    *(uint8_t*)0x7fff001fedc2 = t574;
    *(uint8_t*)0x7fff001fedc1 = t575;
    *(uint64_t*)0x7fff001fedc0 = v8483;

    // 0x141cc5f57: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t576;
    *(uint8_t*)0x7fff001fed2e = t577;
    *(uint8_t*)0x7fff001fed2d = t578;
    *(uint8_t*)0x7fff001fed2c = t579;
    *(uint8_t*)0x7fff001fed2b = t580;
    *(uint8_t*)0x7fff001fed2a = t581;
    *(uint8_t*)0x7fff001fed29 = t582;
    *(uint64_t*)0x7fff001fed28 = v8496;

    // 0x141cc5f6c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8511;

    // 0x141cc5f81: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8526;

    // 0x141cc5fbe: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8587;

    // 0x141cc600b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x22;
    *(uint8_t*)0x7fff001fed46 = 0x4;
    *(uint8_t*)0x7fff001fed45 = 0x8b;
    *(uint8_t*)0x7fff001fed44 = 0x2a;
    *(uint8_t*)0x7fff001fed43 = 0x10;
    *(uint8_t*)0x7fff001fed42 = 0x53;
    *(uint8_t*)0x7fff001fed41 = 0x5a;
    *(uint64_t*)0x7fff001fed40 = v8678;

    // 0x141cc604e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x2f;
    *(uint8_t*)0x7fff001fed3e = 0xed;
    *(uint8_t*)0x7fff001fed3d = 0xf0;
    *(uint8_t*)0x7fff001fed3c = 0x2;
    *(uint8_t*)0x7fff001fed3b = 0x9c;
    *(uint8_t*)0x7fff001fed3a = 0xed;
    *(uint8_t*)0x7fff001fed39 = 0x1a;
    *(uint64_t*)0x7fff001fed38 = v8758;

    // 0x141cc6061: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xb8;

    // 0x141cc606c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8799;

    // 0x141cc60ca: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xac;
    *(uint8_t*)0x7fff001fed56 = 0x8e;
    *(uint8_t*)0x7fff001fed55 = 0x2b;
    *(uint8_t*)0x7fff001fed54 = 0x82;
    *(uint8_t*)0x7fff001fed53 = 0xac;
    *(uint8_t*)0x7fff001fed52 = 0xa;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v8909;

    // 0x141cc60e3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8933;

    // 0x141cc6116: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x6f;
    *(uint8_t*)0x7fff001fed4e = 0x7c;
    *(uint8_t*)0x7fff001fed4d = 0xf9;
    *(uint8_t*)0x7fff001fed4c = 0xc2;
    *(uint8_t*)0x7fff001fed4b = 0x93;
    *(uint8_t*)0x7fff001fed4a = 0x42;
    *(uint8_t*)0x7fff001fed49 = 0xc7;
    *(uint64_t*)0x7fff001fed48 = v9004;

    // 0x141cc61a5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xe7;
    *(uint8_t*)0x7fff001fed8e = 0xe3;
    *(uint8_t*)0x7fff001fed8d = 0xb4;
    *(uint8_t*)0x7fff001fed8c = 0xc4;
    *(uint8_t*)0x7fff001fed8b = 0x66;
    *(uint8_t*)0x7fff001fed8a = 0x9e;
    *(uint8_t*)0x7fff001fed89 = 0x56;
    *(uint64_t*)0x7fff001fed88 = v9173;

    // 0x141cc61e8: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xae;
    *(uint8_t*)0x7fff001fed86 = 0x66;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xe8;
    *(uint8_t*)0x7fff001fed83 = 0xb3;
    *(uint8_t*)0x7fff001fed82 = 0xc1;
    *(uint8_t*)0x7fff001fed81 = 0xf1;
    *(uint64_t*)0x7fff001fed80 = v9253;

    // 0x141cc61f4: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x46;
    *(uint8_t*)0x7fff001feda6 = 0x3e;
    *(uint8_t*)0x7fff001feda5 = 0x6b;
    *(uint8_t*)0x7fff001feda4 = 0x7e;
    *(uint8_t*)0x7fff001feda3 = 0x5e;
    *(uint8_t*)0x7fff001feda2 = 0xe1;
    *(uint8_t*)0x7fff001feda1 = 0x29;
    *(uint64_t*)0x7fff001feda0 = v8797;

    // 0x141cc6212: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9305;

    // 0x141cc6233: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8620;

    // 0x141cc6269: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xad;
    *(uint8_t*)0x7fff001fed96 = 0x95;
    *(uint8_t*)0x7fff001fed95 = 0x44;
    *(uint8_t*)0x7fff001fed94 = 0x6;
    *(uint8_t*)0x7fff001fed93 = 0x8;
    *(uint8_t*)0x7fff001fed92 = 0xc0;
    *(uint8_t*)0x7fff001fed91 = 0xe7;
    *(uint64_t*)0x7fff001fed90 = v9411;

    // 0x141cc627e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9435;

    // 0x141cc6391: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9759;

    // 0x141cc63dc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3ccacbb7aa9b4ca5;

    // 0x141cc641d: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x5e;
    *(uint8_t*)0x7fff001fed7e = 0xe9;
    *(uint8_t*)0x7fff001fed7d = 0x44;
    *(uint8_t*)0x7fff001fed7c = 0x57;
    *(uint8_t*)0x7fff001fed7b = 0xba;
    *(uint8_t*)0x7fff001fed7a = 0x8e;
    *(uint8_t*)0x7fff001fed79 = 0x61;
    *(uint64_t*)0x7fff001fed78 = v9924;

    // 0x141cc6451: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9866;

    // 0x141cc6468: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t583;
    *(uint8_t*)0x7fff001fee1e = t584;
    *(uint8_t*)0x7fff001fee1d = t585;
    *(uint8_t*)0x7fff001fee1c = t586;
    *(uint8_t*)0x7fff001fee1b = t587;
    *(uint8_t*)0x7fff001fee1a = t588;
    *(uint8_t*)0x7fff001fee19 = t589;
    *(uint64_t*)0x7fff001fee18 = v10029;

    // 0x141cc64a2: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc64a5: adc r10d, 0
    *(bytes<0>*)<sym> = t590;

    // 0x141cc651a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10267;

    // 0x141cc6566: and edi, 0x59e518a
    *(bytes<0>*)<sym> = t591;

    // 0x141cc656e: cmp rcx, r8
    *(bytes<0>*)<sym> = t592;

    // 0x141cc6574: or ebx, edi
    *(bytes<0>*)<sym> = t593;

    // 0x141cc6576: cmp r8, rdx
    *(bytes<0>*)<sym> = t594;

    // 0x141cc6579: adc eax, 0
    *(bytes<0>*)<sym> = t595;

    // 0x141cc657c: sub eax, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x141cc657e: add eax, 0xacf28c5
    *(bytes<0>*)<sym> = t597;

    // 0x141cc658d: mov ecx, ebx
    *(bytes<0>*)<sym> = t598;

    // 0x141cc65ca: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t599;
    *(uint8_t*)0x7fff001fede6 = t600;
    *(uint8_t*)0x7fff001fede5 = t601;
    *(uint8_t*)0x7fff001fede4 = t602;
    *(uint8_t*)0x7fff001fede3 = t603;
    *(uint8_t*)0x7fff001fede2 = t604;
    *(uint8_t*)0x7fff001fede1 = t605;
    *(uint64_t*)0x7fff001fede0 = v10575;

    // 0x141cc65fc: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10320;

    // 0x141cc6603: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10658;

    // 0x141cc6611: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10682;

    // 0x141cc663b: or eax, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x141cc663d: add r11d, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x141cc6653: and esi, edx
    *(bytes<0>*)<sym> = t607;

    // 0x141cc6669: lea edi, [r8 + rcx]
    *(bytes<0>*)<sym> = t608;

    // 0x141cc666d: or r8d, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x141cc6673: cmp eax, esi
    *(bytes<0>*)<sym> = t609;

    // 0x141cc667b: cmp r11d, esi
    *(bytes<0>*)<sym> = t609;

    // 0x141cc6681: add edi, r13d
    *(bytes<0>*)<sym> = t610;

    // 0x141cc6686: and esi, edx
    *(bytes<0>*)<sym> = t611;

    // 0x141cc6688: sub edi, r8d
    *(bytes<0>*)<sym> = t612;

    // 0x141cc668b: sub edi, eax
    *(bytes<0>*)<sym> = t613;

    // 0x141cc668d: and edx, edi
    *(bytes<0>*)<sym> = t614;

    // 0x141cc66a7: cmp r10d, esi
    *(bytes<0>*)<sym> = t615;

    // 0x141cc66ae: add ecx, r13d
    *(bytes<0>*)<sym> = t616;

    // 0x141cc66b1: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t617;

    // 0x141cc66c0: cmp edx, esi
    *(bytes<0>*)<sym> = t618;

    // 0x141cc66dd: mov qword ptr [rdx + rsi], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10992;

    // 0x141cc66e1: add r8d, eax
    *(bytes<0>*)<sym> = t619;

    // 0x141cc66e4: neg r8d
    *(bytes<0>*)<sym> = t620;

    // 0x141cc66e7: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t621;

    // 0x141cc670d: movzx ecx, r9b
    *(bytes<0>*)<sym> = t622;
    *(bytes<0>*)<sym> = t623;

    // 0x141cc67bc: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = t624;
    *(uint8_t*)0x7fff001fee46 = t625;
    *(uint8_t*)0x7fff001fee45 = t626;
    *(uint8_t*)0x7fff001fee44 = t627;
    *(uint8_t*)0x7fff001fee43 = t628;
    *(uint8_t*)0x7fff001fee42 = t629;
    *(uint8_t*)0x7fff001fee41 = t630;
    *(uint64_t*)0x7fff001fee40 = v11274;

    // 0x141cc67bf: mov qword ptr [r10 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t631;
    *(uint8_t*)0x7fff001fee4e = t632;
    *(uint8_t*)0x7fff001fee4d = t633;
    *(uint8_t*)0x7fff001fee4c = t634;
    *(uint8_t*)0x7fff001fee4b = t635;
    *(uint8_t*)0x7fff001fee4a = t636;
    *(uint8_t*)0x7fff001fee49 = t637;
    *(uint64_t*)0x7fff001fee48 = v10322;

    // 0x141cc67c7: mov qword ptr [r10 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t638;
    *(uint8_t*)0x7fff001fee76 = t639;
    *(uint8_t*)0x7fff001fee75 = t640;
    *(uint8_t*)0x7fff001fee74 = t641;
    *(uint8_t*)0x7fff001fee73 = t642;
    *(uint8_t*)0x7fff001fee72 = t643;
    *(uint8_t*)0x7fff001fee71 = t644;
    *(uint64_t*)0x7fff001fee70 = v11298;

    // 0x141cc67cf: mov qword ptr [r10 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11311;

    // 0x141cc67d6: mov qword ptr [r10 + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v10713;

    // 0x141cc67dd: mov qword ptr [r10 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t645;
    *(uint8_t*)0x7fff001fef2e = t646;
    *(uint8_t*)0x7fff001fef2d = t647;
    *(uint8_t*)0x7fff001fef2c = t648;
    *(uint8_t*)0x7fff001fef2b = t649;
    *(uint8_t*)0x7fff001fef2a = t650;
    *(uint8_t*)0x7fff001fef29 = t651;
    *(uint64_t*)0x7fff001fef28 = v11232;

    // 0x141cc67e4: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11186;

    // 0x141cc67eb: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t652;
    *(uint8_t*)0x7fff001fef9e = t653;
    *(uint8_t*)0x7fff001fef9d = t654;
    *(uint8_t*)0x7fff001fef9c = t655;
    *(uint8_t*)0x7fff001fef9b = t656;
    *(uint8_t*)0x7fff001fef9a = t657;
    *(uint8_t*)0x7fff001fef99 = t658;
    *(uint64_t*)0x7fff001fef98 = v11242;

    // 0x141cc6820: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t659;
    *(uint8_t*)0x7fff001fefb6 = t660;
    *(uint8_t*)0x7fff001fefb5 = t661;
    *(uint8_t*)0x7fff001fefb4 = t662;
    *(uint8_t*)0x7fff001fefb3 = t663;
    *(uint8_t*)0x7fff001fefb2 = t664;
    *(uint8_t*)0x7fff001fefb1 = t665;
    *(uint64_t*)0x7fff001fefb0 = v11423;

    // 0x141cc686d: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t666;
    *(uint8_t*)0x7fff001fefde = t667;
    *(uint8_t*)0x7fff001fefdd = t668;
    *(uint8_t*)0x7fff001fefdc = t669;
    *(uint8_t*)0x7fff001fefdb = t670;
    *(uint8_t*)0x7fff001fefda = t671;
    *(uint8_t*)0x7fff001fefd9 = t672;
    *(uint64_t*)0x7fff001fefd8 = v11500;

    // 0x141cc68c8: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t673;
    *(uint8_t*)0x7fff001fefe6 = t674;
    *(uint8_t*)0x7fff001fefe5 = t675;
    *(uint8_t*)0x7fff001fefe4 = t676;
    *(uint8_t*)0x7fff001fefe3 = t677;
    *(uint8_t*)0x7fff001fefe2 = t678;
    *(uint8_t*)0x7fff001fefe1 = t679;
    *(uint64_t*)0x7fff001fefe0 = v11595;

    // 0x14038ffac: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xff;
    *(uint64_t*)0x7fff001fee38 = 0x14038ffb1;

    // 0x14038ffb9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x14038ffbd;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t680;
    *(uint8_t*)0x7fff001feff6 = t681;
    *(uint8_t*)0x7fff001feff5 = t682;
    *(uint8_t*)0x7fff001feff4 = t683;
    *(uint8_t*)0x7fff001feff3 = t684;
    *(uint8_t*)0x7fff001feff2 = t685;
    *(uint8_t*)0x7fff001feff1 = t686;
    *(uint64_t*)0x7fff001feff0 = v11826;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v11834;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t687;
    *(uint8_t*)0x7fff001fefe6 = t688;
    *(uint8_t*)0x7fff001fefe5 = t689;
    *(uint8_t*)0x7fff001fefe4 = t690;
    *(uint8_t*)0x7fff001fefe3 = t691;
    *(uint8_t*)0x7fff001fefe2 = t692;
    *(uint8_t*)0x7fff001fefe1 = t693;
    *(uint64_t*)0x7fff001fefe0 = v11866;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t694;
    *(uint8_t*)0x7fff001fefde = t695;
    *(uint8_t*)0x7fff001fefdd = t696;
    *(uint8_t*)0x7fff001fefdc = t697;
    *(uint8_t*)0x7fff001fefdb = t698;
    *(uint8_t*)0x7fff001fefda = t699;
    *(uint8_t*)0x7fff001fefd9 = t700;
    *(uint64_t*)0x7fff001fefd8 = v11864;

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
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;
```
